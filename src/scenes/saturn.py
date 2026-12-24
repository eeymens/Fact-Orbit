"""A planet with a leak."""
import math
from functools import lru_cache

import numpy as np
import skia

from ..kit import H, W, clamp, fbm, lerp, mix, out, pop, smooth
from . import scene
from .props import at, land, oval, pine


@lru_cache(None)
def globe(R=300):
    """Butter-coloured bands, lit from the upper left."""
    yy, xx = np.mgrid[-R:R + 1, -R:R + 1].astype(np.float32) / R
    r2 = xx * xx + yy * yy
    z = np.sqrt(np.clip(1 - r2, 0, 1))
    n = fbm(2 * R + 1, 2 * R + 1, 27, 3, 4)
    v = .5 + .5 * np.sin((yy + (n - .5) * .07 + .05 * z) * 17) * .55 + (n - .5) * .3
    v = np.clip(v, 0, 1)[..., None]
    im = (1 - v) * np.array([196, 148, 92]) + v * np.array([250, 224, 168])
    im = im * (.14 + np.clip(-.5 * xx - .35 * yy + .85 * z, 0, 1.05))[..., None]
    al = np.clip((1 - np.sqrt(r2)) * R, 0, 1)
    im = np.clip(im, 0, 255) * al[..., None]
    return skia.Image.fromarray(np.ascontiguousarray(np.dstack([im.astype(np.uint8), (al * 255).astype(np.uint8)])), colorType=skia.kRGBA_8888_ColorType)


BANDS = ((1.28, 1.52, "#8C7A66", .55), (1.54, 1.96, "#EAD3A6", .95), (2.03, 2.27, "#C9B08A", .85))


def rings(k, r, front, a=1.0, seed=0.0):
    """Half of the ring system. a below 1 breaks it up into crumbs."""
    for r0, r1, c, al in BANDS:
        n = 7
        for i in range(n):
            rr = r * lerp(r0, r1, (i + .5) / n)
            w = r * (r1 - r0) / n + 1.5
            col = mix(c, "#FFFFFF" if i % 2 else "#6E5A44", .14)
            dash = None if a > .97 else (max(1, 60 * a * a), 6 + 60 * (1 - a))
            k.c.drawArc(skia.Rect.MakeLTRB(-rr, -rr * .30, rr, rr * .30), 0 if front else 180, 180, False, k.pen(col, w, al * clamp(a * 1.6), cap=False, dash=dash))


def saturn(k, x, y, r, a=1.0, tilt=-14):
    with at(k, x, y, 1, tilt):
        if a > .02:
            rings(k, r, False, a)
        k.image(globe(), 0, 0, r * 2)
        if a > .02:
            rings(k, r, True, a)


def space(k, t, seed):
    k.sky("#0B0714", k.bg, "#2A1D40")
    k.stars(seed, 140, .8, t)


@scene(lambda s: [(.05, "whoosh", .8), (s.at("losing") - .1, "hit", .9), (s.at("rings"), "bubble", 1)])
def sat_hook(k, t, s):
    space(k, t, 271)
    l = s.at("losing") - .1
    z = out(t, 0, .8)
    r = lerp(150, 212, z)
    f = smooth(t, l, s.d)
    saturn(k, W / 2, 690, r, 1 - .5 * f)
    rng = np.random.default_rng(3)
    for i, (a, b, c) in enumerate(rng.random((90, 3))):     # crumbs drifting off
        if t < l + a * .6:
            continue
        v = t - l - a * .6
        an = b * math.tau
        rr = r * (1.4 + .8 * c)
        px, py = math.cos(an) * rr, math.sin(an) * rr * .3
        q = math.radians(-14)
        k.circle(W / 2 + px * math.cos(q) - py * math.sin(q) + math.cos(an) * v * 40, 690 + px * math.sin(q) + py * math.cos(q) + v * v * 130, 3 + 6 * a, "#F6E4C2", clamp(1.6 - v * .8))
    k.tag("GOING...", W / 2, 285, 116, k.accent, k.bg, scale=pop(t, l), r=18)


def chunk(k, x, y, r, seed, rot, dirty=.0):
    rng = np.random.default_rng(seed)
    n = 9
    pts = [(math.cos(i / n * math.tau) * r * rng.uniform(.74, 1.1), math.sin(i / n * math.tau) * r * rng.uniform(.74, 1.1)) for i in range(n)]
    with at(k, x, y, 1, rot):
        k.poly(pts, mix("#CFE6F5", "#B79F7F", dirty))
        k.poly([pts[0], pts[1], pts[2], (0, 0)], "#FFFFFF", .75)
        k.poly([pts[5], pts[6], pts[7], (0, 0)], "#7FA6C4", .6)


@scene(lambda s: [(s.at("solid"), "tick", 1), (s.at("chunks") - .1, "whoosh", 1), (s.at("dust") - .1, "tick", 1), (s.at("boulders") - .1, "hit", 1)])
def sat_chunks(k, t, s):
    c, i_, d, b = s.at("chunks") - .3, s.at("ice") - .1, s.at("dust") - .1, s.at("boulders") - .15
    space(k, t, 272)
    z = smooth(t, c, c + .5)
    if z < 1:
        g = 1 + 9 * z * z
        saturn(k, lerp(W / 2, -900, z * z), lerp(690, 500, z * z), 200 * g, 1)
    if z > .3:
        a = smooth(z, .3, 1)
        rng = np.random.default_rng(8)
        for j, (u, v, w, q) in enumerate(rng.random((46, 4))):
            r = 14 + 74 * w ** 3
            x = (u * 1400 - t * (30 + 60 * w)) % 1400 - 160
            y = 330 + v * 880 + .12 * x
            chunk(k, x, y, r * a, j, t * 30 * (q - .5) + j * 40, q * .3)
        for u, v, w in rng.random((120, 3)):
            k.circle((u * 1300 - t * 60) % 1300 - 100, 260 + v * 1000, 2 + 4 * w, "#E9F4FC", .7 * a)
    k.tag("WATER ICE", W / 2, 262, 104, k.accent2, k.bg, scale=pop(t, i_), r=18)
    if t > d:
        q = pop(t, d)
        k.circle(250, 960, 84 * q, k.bg)
        k.ring(250, 960, 84 * q, k.accent, 12)
        k.circle(250, 960, 9 * q, "#FFFFFF")
        k.tag("DUST", 250, 1115, 72, k.accent, k.bg, scale=q, r=16)
    if t > b:
        q = pop(t, b)
        chunk(k, 720, 880, 205 * q, 99, t * 8)
        k.tag("BOULDER", 720, 1140, 84, k.accent, k.bg, scale=q, r=16)


@scene(lambda s: [(s.at("pulls") - .1, "whoosh", .9), (s.at("rain") - .1, "bubble", 1), (s.at("pool") - .1, "ding", .9), (s.at("hour") - .1, "tick", 1.2)])
def sat_rain(k, t, s):
    space(k, t, 273)
    p, r_, o, h = s.at("pulls") - .1, s.at("rain") - .15, s.at("olympic") - .3, s.at("half") - .3
    k.image(globe(), W / 2, 1880, 1900)
    for i in range(16):                                   # the ring, edge on, right above the clouds
        k.line([(-40, 450 + i * 5), (W + 40, 420 + i * 5)], mix("#EAD3A6", "#8C7A66", (i % 4) / 4), 5, .9)
    fl = smooth(t, p, p + .3)
    rng = np.random.default_rng(5)
    pool = smooth(t, o, o + .4)
    for u, v, w in rng.random((110, 3)):
        yy = 520 + ((v * 560 + t * 420 * (.7 + .6 * w)) % 560)
        x = u * W
        if pool and not 150 < x < 930:
            continue
        k.line([(x, yy - 34), (x, yy)], "#CFE6F5", 4 + 3 * w, .95 * fl * (1 - smooth(yy, 980, 1080)))
    if pool:
        y = 900 + 500 * (1 - pool)
        lv = smooth(t, o + .3, h + .5)
        k.box(110, y, 860, 330, "#EDF3F8", r=24)
        k.box(140, y + 26, 800, 278, "#1B3B55", r=12)
        k.box(140, y + 304 - 278 * lv, 800, 278 * lv, "#46AEE8", r=12)
        for i in range(1, 6):
            for j in range(13):
                k.circle(180 + j * 60, y + 26 + i * 46, 8, "#FF5C5C" if j % 2 else "#FFFFFF", clamp(lv * 6 - (5 - i)))
        k.text("1 OLYMPIC POOL", W / 2, y - 60, 66, "#FFFFFF", pool, stroke=16, stroke_c=k.bg)
    if t < o + .2:
        k.tag("RING RAIN", W / 2, 285, 116, k.accent2, k.bg, scale=pop(t, r_), r=18)
    else:
        mins = int(30 * smooth(t, o + .3, h + .5))
        k.tag(f"{mins} MIN", W / 2, 285, 130, k.accent, k.bg, scale=pop(t, o + .2), r=18)


@scene(lambda s: [(s.at("rate"), "tick", 1), (s.at("gone") - .1, "whoosh", 1), (s.at("300") - .1, "hit", .9), (s.at("100") - .1, "hit", .9)])
def sat_countdown(k, t, s):
    space(k, t, 274)
    g, n, m = s.at("rate") - .1, s.at("300") - .15, s.at("less") - .1
    f = smooth(t, g, s.at("years") + .3)
    saturn(k, W / 2, 640, 205, 1 - f)
    x0, x1, y = 120, 960, 1010
    k.line([(x0, y), (x1, y)], k.dim, 16)
    k.line([(x0, y), (lerp(x0, x1, f), y)], k.accent, 16)
    k.circle(lerp(x0, x1, f), y, 26, "#FFFFFF")
    k.text(f"{int(300 * f)} MILLION YEARS", W / 2, 1110, 80, k.accent, clamp(pop(t, g)), fit=880)
    if t > m:
        xm = lerp(x0, x1, 1 / 3)
        q = pop(t, m)
        k.line([(xm, y - 60), (xm, y + 60)], "#FF7A6B", 14, clamp(q))
        k.tag("OR < 100?", W / 2, 285, 112, "#FF7A6B", k.bg, scale=q, r=18)


def dino(k, x, y, s, t, c="#6FAE62"):
    """An early two-legged dinosaur, small and light."""
    with at(k, x, y, s, 0):
        w = math.sin(t * 3)
        k.c.drawPath(k.curve([(60, -150), (230, -190 + 8 * w), (420, -170 + 18 * w), (230, -150 + 8 * w), (60, -100)], True), k.fill(c))
        for d, sh in ((1, .2), (0, 0)):
            cc = mix(c, "#000000", sh)
            k.line([(30 + d * 30, -120), (60 + d * 34, -60), (20 + d * 34, -8)], cc, 30)
            k.line([(20 + d * 34, -8), (-16 + d * 34, -4)], cc, 18)
        k.c.drawPath(k.curve([(-110, -210), (-20, -220), (90, -180), (110, -120), (40, -90), (-60, -110), (-120, -160)], True), k.fill(c))
        k.line([(-90, -180), (-150, -290 + 4 * w)], c, 50)
        k.c.drawPath(k.curve([(-120, -330 + 4 * w), (-160, -350 + 4 * w), (-262, -300 + 4 * w), (-256, -278 + 4 * w), (-150, -262 + 4 * w), (-112, -290 + 4 * w)], True), k.fill(c))
        k.circle(-166, -318 + 4 * w, 13, "#FFFFFF")
        k.circle(-164, -320 + 4 * w, 7, "#15210F")
        k.line([(-250, -284 + 4 * w), (-170, -278 + 4 * w)], mix(c, "#000000", .45), 5)
        k.line([(-80, -140), (-120, -96), (-146, -108)], mix(c, "#000000", .12), 15)
        for i in range(5):
            k.line([(0 + i * 26, -206 + i * 6), (6 + i * 26, -172 + i * 6)], mix(c, "#000000", .25), 7)


@scene(lambda s: [(s.at("new") - .1, "ding", .7), (s.at("dinosaurs") - .1, "hit", .8), (s.at("might"), "whoosh", .7), (s.at("any") - .1, "pop", .9)])
def sat_dino(k, t, s):
    n, d, m = s.at("new") - .1, s.at("dinosaurs") - .5, s.at("might") - .1
    k.sky("#120B2B", "#3B2358", "#C4625A", stops=[0, .4, .66])
    k.stars(275, 120, .8, t)
    a = smooth(t, d - .4, m)
    k.glow(660, 500, 330, "#F3C677", .22)
    saturn(k, 660, 500, 140, 1 - a)
    land(k, 1010, "#3A2140", 26, 3)
    for x, q in ((70, 1.3), (190, .9), (980, 1.4)):
        pine(k, x, 1060, q, "#2A3B3A")
    land(k, 1080, "#26162C", 16, 6)
    if t > d:
        u = out(t, d, d + .5)
        dino(k, lerp(1500, 620, u), 1235, 1.12, t)
        k.tag("240 MILLION YEARS AGO", W / 2, 262, 74, k.accent, k.bg, scale=pop(t, d + .2) * (1 - smooth(t, m - .1, m)), r=16)
    k.tag("NO RINGS?", W / 2, 262, 104, k.accent2, k.bg, scale=pop(t, m), r=18)
