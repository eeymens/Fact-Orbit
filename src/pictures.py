"""Real NASA photographs and, if wanted, AI pictures. Every picture's licence and credit is kept.

NASA material is generally free of copyright, but some items on NASA sites belong to others.
Anything whose record hints at that is refused rather than guessed about.
"""
import base64
import copy
import hashlib
import re
import time

import requests

from . import config

NASA = "https://images-api.nasa.gov"
FOREIGN = re.compile(r"copyright|©|\(c\)|all rights|courtesy of (?!nasa)|used with permission|getty|\bAP\b photo|reuters|spacex|\besa\b|jaxa|eso\b", re.I)


def _get(url, **k):
    for n in range(4):
        try:
            r = requests.get(url, timeout=60, **k)
            if r.status_code == 200:
                return r
        except requests.RequestException:
            pass
        time.sleep(2 * (n + 1))
    raise RuntimeError(f"Could not fetch {url}")


def nasa(nasa_id, out):
    items = _get(f"{NASA}/search", params={"nasa_id": nasa_id}).json()["collection"]["items"]
    if not items:
        raise RuntimeError(f"NASA has no picture {nasa_id}")
    d = items[0]["data"][0]
    record = " ".join(str(d.get(k, "")) for k in ("title", "description", "secondary_creator", "photographer"))
    hit = FOREIGN.search(record)
    if hit:
        raise RuntimeError(f"{nasa_id} may not be NASA's own work ('{hit.group(0)}' in its record)")
    files = [h.replace("http://", "https://").replace(" ", "%20") for h in _get(items[0]["href"].replace("http://", "https://").replace(" ", "%20")).json()]
    jpgs = [f for f in files if f.lower().endswith((".jpg", ".jpeg", ".png"))]
    best = next((f for tag in ("~large", "~orig", "~medium") for f in jpgs if tag in f), None)
    if not best:
        raise RuntimeError(f"{nasa_id} has no usable file")
    out.write_bytes(_get(best).content)
    who = d.get("secondary_creator") or f"NASA/{d.get('center', '')}".rstrip("/")
    return who, f"Photo: {who}, https://images.nasa.gov/details/{nasa_id}"


def ai(prompt, seed, out):
    """FLUX.1 schnell on Cloudflare Workers AI, free daily allowance."""
    if not (config.CF_ACCOUNT_ID and config.CF_API_TOKEN):
        raise RuntimeError("CF_ACCOUNT_ID / CF_API_TOKEN missing")
    url = f"https://api.cloudflare.com/client/v4/accounts/{config.CF_ACCOUNT_ID}/ai/run/{config.CF_IMAGE_MODEL}"
    last = ""
    for n in range(4):
        r = requests.post(url, json={"prompt": prompt + ", vertical composition, no text, no letters, no watermark", "steps": 6, "seed": seed},
                          headers={"Authorization": f"Bearer {config.CF_API_TOKEN}"}, timeout=120)
        img = (r.json().get("result") or {}).get("image") if r.status_code == 200 else None
        if img:
            out.write_bytes(base64.b64decode(img))
            return "AI illustration", "Some pictures are AI illustrations."
        last = f"HTTP {r.status_code}: {r.text[:200]}"
        time.sleep(4 * (n + 1))
    raise RuntimeError(f"Picture failed: {last}")


def prepare(ep):
    """Downloads what the scenes ask for. Returns a copy of the episode with file paths and credits."""
    ep = copy.deepcopy(ep)
    credits = []
    for i, sc in enumerate(ep["scenes"]):
        p = sc.setdefault("params", {})
        key = p.get("nasa_id") or p.get("ai_prompt")
        if not key:
            continue
        folder = config.WORK_DIR / "pictures"
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / (hashlib.sha1(key.encode()).hexdigest()[:14] + ".img")
        note = path.with_suffix(".txt")
        if not (path.exists() and note.exists()):
            who, credit = nasa(p["nasa_id"], path) if p.get("nasa_id") else ai(p["ai_prompt"], ep["number"] * 10 + i, path)
            note.write_text(f"{who}\n{credit}", encoding="utf-8")
        p["credit"], line = note.read_text(encoding="utf-8").split("\n", 1)
        p["file"] = str(path)
        if line not in credits:
            credits.append(line)
    ep["credits"] = credits
    return ep
