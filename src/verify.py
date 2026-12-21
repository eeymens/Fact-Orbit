"""Opens every source and checks that the quoted words are really on the page."""
import html
import re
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


def check(ep, get=requests.get):
    """Returns [(ok, claim text, detail)]. A page that will not open counts as not ok."""
    pages, res = {}, []
    for c in ep["claims"]:
        url = c["url"]
        if url not in pages:
            try:
                r = get(url, headers=UA, timeout=40)
                pages[url] = plain(r.text) if r.status_code == 200 else None
                note = f"HTTP {r.status_code}"
            except requests.RequestException as e:
                pages[url], note = None, type(e).__name__
            if pages[url] is None:
                pages[url] = ("", note)
        page = pages[url]
        if isinstance(page, tuple):
            res.append((False, c["text"], f"page did not open ({page[1]}): {url}"))
        elif plain(c["quote"]) in page:
            res.append((True, c["text"], url))
        else:
            res.append((False, c["text"], f"quote not found on {url}: \"{c['quote']}\""))
    return res
