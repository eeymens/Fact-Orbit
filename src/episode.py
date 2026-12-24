"""Loads episode files and refuses anything that would make a weak, wrong or repeated video."""
import json
import re
from pathlib import Path
from urllib.parse import urlparse

from . import config, scenes

NEED = ("id", "number", "theme", "format", "title", "voice", "look", "music", "scenes", "claims", "description", "tags")
STOP = set("a an the of on in is are was it its to and or for with than that this one two you your how why what from by at as "
           "be so has have not no does".split())
# Sites whose words we accept as evidence. Subdomains count.
TRUSTED = ("nasa.gov", "esa.int", "noaa.gov", "weather.gov", "usgs.gov", "nist.gov", "nih.gov", "si.edu", "nhm.ac.uk",
           "smithsonianmag.com", "britannica.com", "cern.ch", "rsc.org", "acs.org", "aps.org", "nature.com", "science.org",
           "royalsocietypublishing.org", "metoffice.gov.uk", "nobelprize.org", "amnh.org", "kew.org", "energy.gov",
           "montereybayaquarium.org", "nationalgeographic.com", "scientificamerican.com", "eso.org", "stsci.edu", "nps.gov", "scijinks.gov")


def trusted(url):
    host = (urlparse(url).hostname or "").lower()
    return url.startswith("https://") and (host.endswith(".edu") or any(host == d or host.endswith("." + d) for d in TRUSTED))


def script(ep):
    return " ".join(s["say"].strip() for s in ep["scenes"])


def key_words(text):
    return {re.sub(r"(ies|es|s)$", "", w) for w in re.findall(r"[a-z]{3,}", text.lower()) if w not in STOP}


def similarity(a, b):
    """Share of the shorter text's key words that also appear in the other."""
    x, y = key_words(a), key_words(b)
    return len(x & y) / max(1, min(len(x), len(y)))


def load(path: Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def problems(ep: dict, others=()) -> list[str]:
    """Everything wrong with an episode. An empty list means it may be rendered."""
    miss = [k for k in NEED if k not in ep]
    if miss:
        return [f"missing: {', '.join(miss)}"]
    bad, text = [], script(ep)
    n = len(text.split())
    if not 45 <= n <= 110:
        bad.append(f"script has {n} words, wanted 45-110")
    first = re.split(r"(?<=[.!?])\s", ep["scenes"][0]["say"])[0]
    if len(first.split()) > 16:
        bad.append("the first sentence is too long to hook anyone (max 16 words)")
    if len(ep["title"]) > 70:
        bad.append("title is over 70 characters")
    if ep["theme"] not in config.THEME_TAGS:
        bad.append(f"unknown theme {ep['theme']}")
    reg = scenes.load()
    names = [s["visual"] for s in ep["scenes"]]
    bad += [f"unknown scene '{v}'" for v in names if v not in reg]
    if len(names) < 4:
        bad.append("needs at least 4 scenes")
    last = ep["scenes"][-1]
    if not last["visual"].startswith("ask_") or "?" not in last["say"] and "comment" not in last["say"].lower():
        bad.append("must end by asking for the next topic (a scene from scenes/ask.py)")
    if len(ep["claims"]) < 2:
        bad.append("needs at least 2 sourced claims")
    for c in ep["claims"]:
        if not all(c.get(k) for k in ("text", "url", "publisher", "quote")):
            bad.append(f"claim without full source: {c.get('text', '?')}")
        elif not trusted(c["url"]):
            bad.append(f"source is not on the trusted list: {c['url']}")
    for o in others:
        if o["id"] == ep["id"]:
            continue
        if o.get("number") == ep["number"]:
            bad.append(f"number {ep['number']} is already used by {o['id']}")
        s = similarity(ep["title"] + " " + text, o["title"] + " " + script(o))
        if s > .5:
            bad.append(f"too close to {o['id']} ({s:.0%} shared key words)")
        if o["scenes"][-1]["say"] == last["say"]:
            bad.append(f"asks the same closing question as {o['id']}")
    # Neighbours must not look or sound alike.
    prev = [o for o in others if o.get("number") == ep["number"] - 1]
    for o in prev:
        same = [k for k in ("format", "voice") if o[k] == ep[k]] + (["ending"] if o["scenes"][-1]["visual"] == last["visual"] else []) + (["palette"] if o["look"]["bg"] == ep["look"]["bg"] else [])
        if len(same) >= 2:
            bad.append(f"same {' and '.join(same)} as the previous video ({o['id']})")
    if "tr" in ep and not bad:
        from . import turkish
        bad += turkish.problems(ep)
    return bad


def everything():
    """All queued and posted episodes in the current format."""
    eps = [load(p) for d in (config.DONE_DIR, config.QUEUE_DIR) for p in sorted(d.glob("*.json"))]
    return [e for e in eps if "scenes" in e]
