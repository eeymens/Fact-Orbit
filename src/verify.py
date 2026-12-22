"""Opens every source and checks that the quoted words are really on the page.

A site can be down on the day of a check. A claim whose words were found before carries a stamp ("checked"), and then
a closed page is only a note. A page that opens without the words always fails, and so does a claim never checked.
"""
import hashlib
import html
import re
import time
import unicodedata

import requests

UA = {"User-Agent": "Mozilla/5.0 (compatible; fact-orbit source check)"}


def plain(s):
    s = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", s)
    s = html.unescape(re.sub(r"(?s)<[^>]+>", " ", s))
    s = unicodedata.normalize("NFKC", s).lower()
    s = s.translate(str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\u00ad": None}))
    s = re.sub(r"\s+", " ", s)
    return re.sub(r"\s+([.,;:)])", r"\1", s)


def fetch(url, get=requests.get, tries=4):
    """Returns (text, note). text is None when the page will not open."""
    note = ""
    for n in range(tries):
        try:
            r = get(url, headers=UA, timeout=40)
            if r.status_code == 200:
                return plain(r.text), "HTTP 200"
            note = f"HTTP {r.status_code}"
            if r.status_code in (404, 410):
                break
        except requests.RequestException as e:
            note = type(e).__name__
        time.sleep(3 * (n + 1))
    return None, note


def stamp(c, day):
    """Proof that this very quote was found at this very address. Editing either one voids it."""
    return f"{day} {hashlib.sha1((c['url'] + c['quote']).encode()).hexdigest()[:8]}"


def stamped(c):
    day = c.get("checked", "").split(" ")[0]
    return bool(day) and c["checked"] == stamp(c, day)


def check(ep, get=requests.get):
    """Returns [(ok, claim text, detail)]."""
    pages, res = {}, []
    for c in ep["claims"]:
        url = c["url"]
        if url not in pages:
            pages[url] = fetch(url, get)
        page, note = pages[url]
        if page is None:
            ok = stamped(c) and note not in ("HTTP 404", "HTTP 410")
            res.append((ok, c["text"], f"page did not open ({note}){', found there on ' + c['checked'][:10] if ok else ''}: {url}"))
        elif plain(c["quote"]) in page:
            res.append((True, c["text"], url))
        else:
            res.append((False, c["text"], f"quote not found on {url}: \"{c['quote']}\""))
    return res
