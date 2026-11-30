"""Background images via Cloudflare Workers AI (FLUX schnell, free daily allowance)."""
import base64
import time
from pathlib import Path

import requests

from . import config


def _prompt(raw: str, theme: str) -> str:
    style = config.THEME_STYLE.get(theme, config.THEME_STYLE["physics"])
    return f"{raw}, {style}, {config.STYLE_SUFFIX}"


def generate(raw_prompt: str, theme: str, out: Path, seed: int) -> Path:
    if config.FAKE:
        return _fake(out, seed)

    if not (config.CF_ACCOUNT_ID and config.CF_API_TOKEN):
        raise RuntimeError("CF_ACCOUNT_ID / CF_API_TOKEN missing")

    url = (f"https://api.cloudflare.com/client/v4/accounts/"
           f"{config.CF_ACCOUNT_ID}/ai/run/{config.CF_MODEL}")
    payload = {"prompt": _prompt(raw_prompt, theme), "steps": 6, "seed": seed}
    headers = {"Authorization": f"Bearer {config.CF_API_TOKEN}"}

    last = None
    for attempt in range(4):
        try:
            r = requests.post(url, json=payload, headers=headers, timeout=120)
            if r.status_code == 200:
                data = r.json()
                img = (data.get("result") or {}).get("image")
                if img:
                    out.write_bytes(base64.b64decode(img))
                    return out
                last = f"no image in response: {str(data)[:300]}"
            else:
                last = f"HTTP {r.status_code}: {r.text[:300]}"
        except requests.RequestException as e:
            last = str(e)
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"Image generation failed: {last}")


def _fake(out: Path, seed: int) -> Path:
    from PIL import Image, ImageDraw
    import random

    rnd = random.Random(seed)
    img = Image.new("RGB", (1024, 1024))
    d = ImageDraw.Draw(img)
    c1 = [rnd.randint(0, 80) for _ in range(3)]
    c2 = [rnd.randint(80, 255) for _ in range(3)]
    for y in range(1024):
        t = y / 1023
        d.line([(0, y), (1024, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(c1, c2)))
    for _ in range(150):
        x, y, r = rnd.randint(0, 1023), rnd.randint(0, 1023), rnd.randint(1, 4)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    d.ellipse([312, 312, 712, 712], outline=(255, 220, 120), width=12)
    img.save(out, "JPEG", quality=92)
    return out
