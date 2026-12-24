"""Six, all the way down."""
import math

import numpy as np

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .props import at, flake, land, pine, snowfall, twigs


def cold(k, t, a=.5):
    k.sky("#0A2444", k.bg, "#2F6BA3")
    snowfall(k, t, 60, 25, a, 60)


@scene(lambda s: [(.05, "whoosh", .7), (s.at("six") - .1, "ding", 1)] + [(s.at("sides") - .1 + i * .13, "tick", 1.1) for i in range(6)])
def snow_hook(k, t, s):
    cold(k, t)
    c = s.at("sides") - .15
    x, y, R = W / 2, 720, 400
    flake(k, x, y, R, 3, out(t, -.35, .9), "#FFFFFF", 20, 0)
    for i in range(6):
        q = pop(t, c + i * .13)
        if q > 0:
            a = i * math.pi / 3 - math.pi / 2
            px, py = x + math.cos(a) * (R + 44), y + math.sin(a) * (R + 44)
            k.circle(px, py, 50 * q, k.accent2)
            k.text(str(i + 1), px, py + 2, 62, k.bg, scale=q)


def molecule(k, x, y, s, rot, a=1.0):
    with at(k, x, y, s, rot):
        for d in (-1, 1):
            k.line([(0, 0), (d * 40, 34)], "#CFE3F5", 13, a)
            k.circle(d * 40, 34, 19, "#FFFFFF", a)
        k.circle(0, 0, 32, "#FF5C5C", a)
        k.circle(-9, -10, 9, "#FFFFFF", .4 * a)


def lattice(rows=7, cols=5, r=105):
    """Corner points of a honeycomb and the bonds between them."""
    pts, bonds, dy = {}, set(), r * 1.5
    for j in range(-rows, rows + 1):
        for i in range(-cols, cols + 1):
            cx, cy = (i + (j % 2) / 2) * r * math.sqrt(3), j * dy
            ring = []
            for q in range(6):
                a = q * math.pi / 3 + math.pi / 6
                p = (round(cx + r * math.cos(a), 1), round(cy + r * math.sin(a), 1))
                key = next((o for o in pts if abs(o[0] - p[0]) < 3 and abs(o[1] - p[1]) < 3), p)
                pts[key] = 1
                ring.append(key)
            bonds |= {tuple(sorted((ring[q], ring[(q + 1) % 6]))) for q in range(6)}
    return list(pts), list(bonds)


LAT = {}


@scene(lambda s: [(s.at("freezes") - .1, "whoosh", .8), (s.at("lock") - .05, "hit", .9), (s.at("rings") - .1, "ding", .8), (s.at("copying"), "whoosh", .8), (s.at("see") - .05, "pop", 1)])
def snow_lattice(k, t, s):
    k.sky("#0A2444", "#123A68")
    if not LAT:
        LAT["v"] = lattice()
    pts, bonds = LAT["v"]
    f, l, c, e = s.at("freezes") - .1, s.at("lock") - .05, s.at("copying") - .1, s.at("see") - .1
    rng = np.random.default_rng(6)
    q = smooth(t, f, l + .15)
    z = smooth(t, c, e + .1)
    sc = lerp(1.25, .17, z)
    cx, cy = W / 2, 700
    k.c.save()
    k.c.translate(cx, cy)
    k.c.scale(sc, sc)
    lim = lerp(560, 900, z)
    rnd = rng.random((len(pts), 3))
    for a, b in bonds:
        d = max(math.hypot(*a), math.hypot(*b))
        g = smooth(t, l + d / 2600, l + .2 + d / 2600)
        if g > 0 and d < lim:
            k.line([a, b], k.accent, 9 / max(.45, sc), .8 * g * (1 - .8 * smooth(z, .7, 1)))
    for (x, y), (u, v, w) in zip(pts, rnd):
        d = math.hypot(x, y)
        if d > lim:
            continue
        jx, jy = (u - .5) * 260 + 40 * math.sin(t * 3 + u * 40), (v - .5) * 260 + 40 * math.cos(t * 2.6 + v * 40)
        if z < .6:
            molecule(k, x + jx * (1 - q), y + jy * (1 - q), .9, lerp(360 * w + t * 120, 0 if y % 2 else 180, q), 1 - z * 1.6)
        elif d < lim:
            k.circle(x, y, 22, "#FFFFFF", .8 * (1 - .8 * smooth(z, .7, 1)))
    k.c.restore()
    if z > .5:                                            # the pattern becomes a flake you can hold
        flake(k, cx, cy, 440, 3, smooth(z, .5, 1), "#FFFFFF", 22)
    elif t > s.at("rings") - .1:
        p = pop(t, s.at("rings") - .1)
        hx = [(cx + 105 * sc * 1.0 * math.cos(i * math.pi / 3 + math.pi / 6), cy + 105 * sc * math.sin(i * math.pi / 3 + math.pi / 6)) for i in range(7)]
        k.line(hx, k.accent2, 20, clamp(p) * (1 - z * 2))
    k.tag("SIX SIDES", W / 2, 262, 100, k.accent2, k.bg, scale=pop(t, s.at("rings") - .05), r=22)


@scene(lambda s: [(s.at("falls") - .1, "whoosh", .9), (s.at("temperature"), "tick", 1.1), (s.at("moisture"), "bubble", .9), (s.at("grows") - .1, "ding", .7)])
def snow_fall(k, t, s):
    k.sky("#0A2444", "#2A5E96", "#7FB2DC")
    f, te, m = s.at("falls") - .1, s.at("temperature") - .15, s.at("moisture") - .15
    v = clamp((t - f) / max(.1, s.d - f))
    for i in range(5):                                    # cloud layers rushing up past it
        y = 1600 - ((v * 1700 + i * 420) % 2100)
        for j in range(4):
            k.circle(((i * 370) % 900) + 100 * j, y - 45 * (j in (1, 2)), 120 + 25 * (j % 2), "#FFFFFF", .22, blur=34)
    for i in range(12):
        x = (i * 211) % W
        y = 1350 - ((t * 700 + i * 173) % 1350)
        k.line([(x, y), (x, y + 70)], "#FFFFFF", 5, .3 * smooth(t, f, f + .2))
    g = lerp(.2, 1, v)
    flake(k, W / 2 + 60 * math.sin(t * 1.6), 720, 350, 8, g, "#FFFFFF", 18, 14 * math.sin(t * 1.2))
    if t > te:
        q = pop(t, te)
        with at(k, 180, 1010, q):                         # thermometer
            k.box(-30, -270, 60, 300, "#FFFFFF", r=30)
            k.circle(0, 40, 52, "#FFFFFF")
            k.circle(0, 40, 36, "#FF5C5C")
            hh = lerp(230, 80, smooth(t, te, te + .9))
            k.box(-13, 40 - hh, 26, hh, "#FF5C5C", r=13)
        k.tag("COLDER", 265, 1190, 64, k.accent, k.bg, scale=q, r=18)
    if t > m:
        q = pop(t, m)
        for i in range(3):
            x, y = 850 + (i - 1) * 78, 950 + 60 * (i % 2) + 14 * math.sin(t * 4 + i)
            k.c.drawPath(k.curve([(x, y - 62 * q), (x + 32 * q, y + 8), (x, y + 40 * q), (x - 32 * q, y + 8)], True), k.fill("#58B4F0"))
        k.tag("WETTER", 825, 1190, 64, k.accent2, k.bg, scale=q, r=18)


@scene(lambda s: [(s.at("arms") - .1, "pop", 1), (s.at("same") - .1, "whoosh", .7), (s.at("five") - .05, "ding", 1)])
def snow_arms(k, t, s):
    cold(k, t, .35)
    a, sa, f = s.at("arms") - .15, s.at("same") - .15, s.at("five") - .1
    x, y, R = W / 2, 700, 400
    flake(k, x, y, R, 12, 1, mix(k.accent, k.bg, .45), 17)
    # one arm is lit, then copied all the way round
    side = twigs(12)
    n = 1 + (5 * smooth(t, f - .5, f + .15) if t > f - .5 else 0)
    if t > a:
        q = out(t, a, a + .35)
        for i in range(6):
            on = clamp(n - i)
            if on <= 0:
                continue
            an = i * math.pi / 3 - math.pi / 2
            c = k.accent2 if i == 0 else "#FFFFFF"
            k.line([(x, y), (x + math.cos(an) * R * q, y + math.sin(an) * R * q)], c, 24, on)
            for u, L in side:
                for d in (-1, 1):
                    b = an + d * math.pi / 3
                    sx, sy = x + math.cos(an) * R * u, y + math.sin(an) * R * u
                    k.line([(sx, sy), (sx + math.cos(b) * R * L * q, sy + math.sin(b) * R * L * q)], c, 19, on)
    if t > sa:
        for i in range(5):
            v = (t * .7 + i * .2) % 1
            pts = [(-100 + v * 1300 - j * 34, 330 + i * 190 + 26 * math.sin(j * .5 + t * 3 + i)) for j in range(12)]
            k.line(pts, "#FFFFFF", 8, .35 * smooth(t, sa, sa + .2))
        k.tag("SAME AIR", W / 2, 262, 96, "#FFFFFF", k.bg, scale=pop(t, sa) * (1 - smooth(t, f - .3, f - .15)), r=22)
    k.tag("x6", W / 2, 262, 130, k.accent2, k.bg, scale=pop(t, f), r=22)


@scene(lambda s: [(s.at("two") - .05, "pop", .8), (s.at("trip"), "whoosh", .8), (s.at("never") - .1, "hit", .8), (s.at("twin") - .05, "ding", .8)])
def snow_twins(k, t, s):
    k.sky("#0A2444", "#2A5E96", "#7FB2DC")
    tw, tr, nv = s.at("two") - .1, s.at("trip") - .4, s.at("never") - .1
    land(k, 1130, "#DCEBFA", 16, 2)
    for x, q in ((90, .8), (230, .6), (1000, .9)):
        pine(k, x, 1160, q, "#2C5B57", "#FFFFFF")
    v = smooth(t, tr - .2, nv)
    for i, (x0, x1, sd, c, ph) in enumerate(((330, 300, 21, k.accent2, 0), (750, 780, 34, k.accent, 2.2))):
        pts = [(lerp(x0, x1, j / 40) + (90 + 40 * i) * math.sin(j * (.22 + .07 * i) + ph) * math.sin(j / 40 * math.pi), lerp(330, 830, j / 40)) for j in range(41)]
        n = int(v * 40)
        if n:
            k.line(pts[:n + 1], c, 9, .9, dash=(4, 20))
        px, py = pts[n]
        flake(k, px, py, lerp(120, 205, v), sd, lerp(.45, 1, v), "#FFFFFF", 12, 0 if v == 1 else t * 24 * (1 if i else -1), a=clamp(pop(t, tw)) if tw > .2 else 1)
    k.tag("TWINS?", W / 2, 262, 100, "#FFFFFF", k.bg, scale=pop(t, tr + .3) * (1 - smooth(t, nv - .1, nv)), r=22)
    k.tag("NOPE", W / 2, 262, 140, k.accent2, k.bg, scale=pop(t, nv), r=22)
