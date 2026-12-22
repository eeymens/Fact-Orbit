"""Building blocks any topic can use: a real photo, a big number, bars, sizes, a plain statement.

Good for drafts. A finished video should also have at least one scene drawn for its own subject.
"""
import math
from functools import lru_cache

import skia

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene


def cue(s, key, default):
    """When the word given in params[key] is spoken, or a default moment."""
    try:
        return s.at(s.p[key])
    except KeyError:
        return default


@lru_cache(8)
def picture(path):
    im = skia.Image.open(path)
    m = max(im.width(), im.height())
    if m > 3000:
        im = im.resize(int(im.width() * 3000 / m), int(im.height() * 3000 / m), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    return im


@scene()
def photo(k, t, s):
    """params: nasa_id or ai_prompt; from/to = [centre x, centre y, zoom] of the camera; label; cue"""
    im = picture(s.p["file"])
    a, b = s.p.get("from", [.5, .5, 1.0]), s.p.get("to", [.5, .5, 1.14])
    u = t / s.d
    u = u * u * (3 - 2 * u) * .5 + u * .5
    fx, fy, z = (lerp(p, q, u) for p, q in zip(a, b))
    sc = max(W / im.width(), H / im.height()) * z
    w, h = im.width() * sc, im.height() * sc
    x = clamp(W / 2 - fx * w, W - w, 0)
    y = clamp(H / 2 - fy * h, H - h, 0)
    k.c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint())
    sh = skia.GradientShader.MakeLinear([(0, 1050), (0, H)], [skia.Color(*k.bg, 0), skia.Color(*k.bg, 215)])
    k.c.drawRect(skia.Rect.MakeXYWH(0, 1050, W, H - 1050), k.fill("#FFFFFF", shader=sh))
    if s.p.get("label"):
        k.tag(s.p["label"], W / 2, 270, 82, k.accent, k.bg, scale=pop(t, cue(s, "cue", .15)), rot=-2, r=22)
    k.text(s.p.get("credit", ""), W / 2, 1290, 30, k.ink, .75, "Poppins-SemiBold", fit=900, own=True)


@scene(lambda s: [(cue(s, "cue", .4) + .3, "hit", .7)])
def big_number(k, t, s):
    """params: value (number), prefix, unit, label, decimals, cue"""
    c = cue(s, "cue", .5)
    k.sky(mix(k.bg, k.accent2, .28), k.bg, mix(k.bg, "#000", .4))
    v = float(s.p["value"]) * out(t, c - .5, c + .35)
    for i in range(3):
        k.ring(W / 2, 640, 330 + i * 90 + 14 * math.sin(t * 1.3 + i), k.accent, 5, .28 - .08 * i)
    txt = f"{s.p.get('prefix', '')}{v:,.{int(s.p.get('decimals', 0))}f}"
    k.text(txt, W / 2, 610, 330, k.accent, scale=1 + .06 * math.exp(-abs(t - c - .35) * 9), fit=940)
    k.text(s.p.get("unit", ""), W / 2, 850, 110, k.ink, smooth(t, c - .2, c + .1), fit=900)
    k.text(s.p.get("label", ""), W / 2, 270, 74, k.ink, smooth(t, 0, .3), fit=940)


@scene(lambda s: [(.35 + i * .45, "pop", .8) for i in range(len(s.p["items"]))])
def bars(k, t, s):
    """params: title, items = [[name, value, shown text]], drawn to one true scale"""
    k.sky(mix(k.bg, k.accent2, .2), k.bg)
    k.text(s.p.get("title", ""), W / 2, 260, 78, k.ink, fit=940)
    top, n = max(i[1] for i in s.p["items"]), len(s.p["items"])
    w = min(230, 820 / n - 30)
    for i, (name, val, shown) in enumerate(s.p["items"]):
        q = out(t, .2 + i * .45, .85 + i * .45)
        x = W / 2 + (i - (n - 1) / 2) * (w + 56)
        h = max(6, 700 * val / top) * q
        k.box(x - w / 2, 1180 - h, w, h, k.accent if val == top else k.accent2, r=16)
        k.text(shown, x, 1180 - h - 52, 66, k.ink, q, fit=w + 50)
        k.text(name, x, 1232, 48, k.ink, q, fit=w + 44)


@scene(lambda s: [(cue(s, "cue", .8), "hit", .6)])
def sizes(k, t, s):
    """params: small, big = [name, size]; two circles drawn to one true scale"""
    k.sky(mix(k.bg, "#000", .2), k.bg)
    k.stars(k.seed, 110, .5, t)
    (sn, sv), (bn, bv) = s.p["small"], s.p["big"]
    c = cue(s, "cue", .8)
    z = lerp(330 / sv, 440 / bv, smooth(t, c - .3, c + .7))
    k.circle(W / 2, 1060 - bv * z, bv * z, k.accent2)
    k.circle(W / 2, 1060 - max(5, sv * z), max(5, sv * z), k.accent)
    k.line([(60, 1062), (W - 60, 1062)], k.dim, 5)
    k.tag(sn, W / 2, 1150, 66, k.accent, k.bg, f="Poppins-ExtraBold")
    k.tag(bn, W / 2, 200, 66, k.accent2, k.ink, scale=pop(t, c + .4), f="Poppins-ExtraBold")


@scene(lambda s: [(.05, "whoosh", .5)])
def statement(k, t, s):
    """params: lines = up to 3 short lines"""
    k.sky(k.bg, mix(k.bg, k.accent, .22), k.bg)
    for i, ln in enumerate(s.p["lines"][:3]):
        q = pop(t, .1 + i * .28)
        k.text(ln, W / 2, 700 + (i - (len(s.p["lines"][:3]) - 1) / 2) * 200, 190, k.accent if i % 2 else k.ink, clamp(q), scale=max(.01, q), fit=920)
