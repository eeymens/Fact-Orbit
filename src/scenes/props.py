"""Small drawings that several episodes share. No scenes in here."""
import math
from functools import lru_cache

import numpy as np
import skia

from ..kit import H, W, clamp, mix, sphere


def oval(k, x, y, rx, ry, c, a=1.0, **kw):
    k.c.drawOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), k.fill(c, a, **kw))


def oval_ring(k, x, y, rx, ry, c, w=6, a=1.0, **kw):
    k.c.drawOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), k.pen(c, w, a, **kw))


class at:
    """with at(k, x, y, scale, rotation): draw around 0, 0"""

    def __init__(self, k, x, y, s=1.0, rot=0.0, sy=None):
        self.k, self.v = k, (x, y, s, rot, s if sy is None else sy)

    def __enter__(self):
        x, y, s, rot, sy = self.v
        self.k.c.save()
        self.k.c.translate(x, y)
        if rot:
            self.k.c.rotate(rot)
        self.k.c.scale(s or .0001, sy or .0001)

    def __exit__(self, *_):
        self.k.c.restore()


@lru_cache(8)
def _earth(spin, lit):
    return sphere("earth", 260, spin / 60, light=(-.6, -.35, .7) if lit else (0, 0, 1), ambient=.2, rim=(150, 200, 255))


def earth(k, x, y, r, t=0.0, lit=True):
    k.image(_earth(int(t * 3) % 60, lit), x, y, r * 2)


@lru_cache(None)
def moon_image(R=300):
    """A cratered grey ball, shaded from the upper left."""
    from ..kit import fbm
    yy, xx = np.mgrid[-R:R + 1, -R:R + 1].astype(np.float32) / R
    r2 = xx * xx + yy * yy
    z = np.sqrt(np.clip(1 - r2, 0, 1))
    n = fbm(2 * R + 1, 2 * R + 1, 7, 4, 6)
    v = .62 + .38 * np.clip((n - .35) * 2.4, 0, 1)
    rng = np.random.default_rng(4)
    for a, b, q in rng.random((46, 3)):
        cx, cy, cr = a * 1.8 - .9, b * 1.8 - .9, .02 + .11 * q ** 3
        d = np.hypot((xx - cx) / np.maximum(z, .3), yy - cy) / cr
        v = np.where(d < 1, v * .84, v) + np.exp(-((d - 1.05) / .16) ** 2) * .10
    lum = .10 + np.clip(-.45 * xx - .35 * yy + .8 * z, 0, 1)
    im = np.clip(v * lum * 245, 0, 255)[..., None] * np.array([1, .985, .95])
    al = np.clip((1 - np.sqrt(r2)) * R, 0, 1)
    im = im * al[..., None]
    return skia.Image.fromarray(np.ascontiguousarray(np.dstack([im.astype(np.uint8), (al * 255).astype(np.uint8)])),
                                colorType=skia.kRGBA_8888_ColorType)


def person(k, x, y, s=1.0, shirt="#E4572E", skin="#E8B48C", hair="#3B2417", step=0.0, arms=(35, 35), legs="#2B3A55", hat=None):
    """Stands on y, about 300 px tall. arms = angles from hanging straight down, left and right."""
    with at(k, x, y, s):
        sw = 30 * math.sin(step)
        for d in (-1, 1):
            k.line([(d * 16, -120), (d * 16 + d * sw, -12)], legs, 30)
            k.line([(d * 16 + d * sw - 3, -8), (d * 16 + d * sw + 16, -8)], "#1B1B22", 18)
        for d, an in zip((-1, 1), arms):
            r = math.radians(an)
            hx, hy = d * 38 + d * math.sin(r) * 92, -205 + math.cos(r) * 92
            k.line([(d * 38, -205), (hx, hy)], mix(shirt, "#000000", .15), 26)
            k.circle(hx, hy, 14, skin)
        k.box(-46, -232, 92, 128, shirt, r=30)
        k.circle(0, -276, 44, skin)
        k.c.drawArc(skia.Rect.MakeLTRB(-47, -324, 47, -230), 180, 180, True, k.fill(hair))
        for d in (-1, 1):
            k.circle(d * 15, -268, 5, "#1B1B22")
        k.arc(0, -262, 14, 25, 130, "#1B1B22", 4)
        if hat:
            k.box(-52, -330, 104, 34, hat, r=16)
            k.circle(0, -342, 17, "#FFFFFF")


def pine(k, x, y, s, c="#1E4D38", snow=None):
    with at(k, x, y, s):
        k.box(-10, -30, 20, 34, "#4B3322")
        for i in range(3):
            w, yy = 92 - i * 22, -24 - i * 52
            k.poly([(-w, yy), (w, yy), (0, yy - 92)], mix(c, "#FFFFFF", i * .05))
            if snow:
                k.poly([(-w * .5, yy - 46), (w * .5, yy - 46), (0, yy - 92)], snow)


def snowfall(k, t, n=70, seed=3, a=.8, speed=90, y1=1330):
    for x, y, r, p in np.random.default_rng(seed).random((n, 4)):
        yy = (y * y1 + t * speed * (.5 + r)) % y1
        k.circle((x * W + 26 * math.sin(t * .9 + p * 9)) % W, yy, 3 + 6 * r, "#FFFFFF", a * (.4 + .6 * p))


def land(k, y, c, amp=30, seed=0.0, n=9, y1=None):
    """Rolling ground, filled down to the bottom."""
    pts = [(-80 + i * (W + 160) / (n - 1), y + amp * math.sin(i * 1.7 + seed)) for i in range(n)]
    p = k.curve(pts)
    p.lineTo(W + 90, y1 or H + 60)
    p.lineTo(-90, y1 or H + 60)
    p.close()
    k.c.drawPath(p, k.fill(c))


def twigs(seed):
    """(where along the arm, how long) for the side branches of one flake."""
    rng = np.random.default_rng(seed)
    n = int(rng.integers(3, 6))
    return [(.32 + .56 * (i + rng.uniform(0, .5)) / n, rng.uniform(.14, .50) * (1.2 - i / n) * .8) for i in range(n)]


def flake(k, x, y, r, seed=1, g=1.0, c="#FFFFFF", w=None, rot=0.0, a=1.0):
    """A six-armed ice crystal. g grows it from a small hexagon to its full arms."""
    if r * g <= 1:
        return
    side = twigs(seed)
    w = w or max(3, r * .05)
    with at(k, x, y, 1, rot):
        core = r * .22 * clamp(g * 3)
        for i in range(6):
            an = i * math.pi / 3 - math.pi / 2
            ca, sa = math.cos(an), math.sin(an)
            tip = r * clamp(g, .18, 1)
            k.line([(0, 0), (ca * tip, sa * tip)], c, w, a)
            for u, L in side:
                q = clamp((g - u) * 4)
                if q > 0:
                    for d in (-1, 1):
                        b = an + d * math.pi / 3
                        k.line([(ca * r * u, sa * r * u), (ca * r * u + math.cos(b) * r * L * q, sa * r * u + math.sin(b) * r * L * q)], c, w * .8, a)
        hexa = [(core * math.cos(i * math.pi / 3 - math.pi / 2), core * math.sin(i * math.pi / 3 - math.pi / 2)) for i in range(6)]
        k.poly(hexa, c, .35 * a)
        k.line(hexa + hexa[:1], c, w * .8, a)


def phone(k, x, y, s=1.0, rot=0.0, screen="#10243A"):
    """Leaves its screen (-150..150, -300..300) to be drawn on: use inside at()."""
    with at(k, x, y, s, rot):
        k.box(-172, -330, 344, 660, "#1B1F27", r=52)
        k.frame(-172, -330, 344, 660, "#59606E", 6, r=52)
        k.box(-152, -308, 304, 616, screen, r=34)


def check(k, x, y, s, c, a=1.0):
    k.line([(x - s, y), (x - s * .25, y + s * .7), (x + s, y - s * .8)], c, s * .36, a)


def cross(k, x, y, s, c, a=1.0):
    k.line([(x - s, y - s), (x + s, y + s)], c, s * .4, a)
    k.line([(x - s, y + s), (x + s, y - s)], c, s * .4, a)
