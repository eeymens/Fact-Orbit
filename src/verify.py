"""Opens every source and checks that the quoted words are really on the page."""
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


def check(ep, get=requests.get):
    """Returns [(ok, claim text, detail)]. A page that will not open counts as not ok."""
    pages, res = {}, []
    for c in ep["claims"]:
        url = c["url"]
        if url not in pages:
            pages[url] = fetch(url, get)
        page, note = pages[url]
        if page is None:
            res.append((False, c["text"], f"page did not open ({note}): {url}"))
        elif plain(c["quote"]) in page:
            res.append((True, c["text"], url))
        else:
            res.append((False, c["text"], f"quote not found on {url}: \"{c['quote']}\""))
    return res
