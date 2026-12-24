"""A forest of one."""
import math

import numpy as np

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .kilogram import oval_ring
from .props import at, land, oval

BARK, LEAF = "#EFEBDD", ["#FFC93C", "#F7B52C", "#FFD968", "#EDA31F"]


def aspen(k, x, y, s, seed=0, t=0.0, grow=1.0, c=None):
    """White trunk, black knots, trembling golden leaves. Stands on y."""
    if grow <= 0:
        return
    rng = np.random.default_rng(seed)
    with at(k, x, y, s * (.25 + .75 * grow), 0, s * grow):
        k.poly([(-17, 0), (17, 0), (9, -520), (-9, -520)], BARK)
        for _ in range(7):
            yy = -rng.uniform(40, 420)
            k.line([(rng.uniform(-13, -4), yy), (rng.uniform(2, 11), yy + 3)], "#3A3A34", 6)
        for i in range(15):
            a, r = rng.uniform(0, math.tau), rng.uniform(0, 1) ** .5
            lx, ly = math.cos(a) * 92 * r, -520 + math.sin(a) * 165 * r
            k.circle(lx + 3 * math.sin(t * 5 + i * 2 + seed), ly, rng.uniform(34, 54), c or LEAF[(i + seed) % 4])


def meadow(k, y=1000):
    k.sky("#7FC3DE", "#BFE3DC", "#F6E9C0", stops=[0, .35, .55])
    k.poly([(-40, y), (160, y - 330), (330, y - 180), (560, y - 420), (820, y - 160), (980, y - 280), (1120, y)], "#6E9AA8", .7)
    k.poly([(505, y - 370), (560, y - 420), (620, y - 362), (585, y - 372), (560, y - 350), (535, y - 374)], "#FFFFFF", .9)


def ground(k, y, c="#4F7D3B"):
    land(k, y, c, 10, 1)


@scene(lambda s: [(.1, "whoosh", .7), (s.at("one") - .05, "hit", 1), (s.at("tree"), "ding", .8)])
def pan_hook(k, t, s):
    meadow(k, 900)
    o = s.at("one") - .05
    ground(k, 850, "#6F9B4B")
    n = 34
    pos = [((i * 197) % 1120 - 20, 860 + (i / n) ** 1.3 * 330, .5 + .62 * i / n) for i in range(n)]
    for i, (x, y, sc) in enumerate(pos):
        aspen(k, x, y, sc, i, t)
    ground(k, 1200)
    if t < o:
        k.tag(f"TREES: {int(lerp(1, 34, clamp(t / max(.1, o - .3))))}", W / 2, 262, 110, "#FFFFFF", k.bg, scale=pop(t, .1), r=22)
    else:
        k.tag("TREES: 1", W / 2, 262, 150, k.accent2, "#FFFFFF", scale=pop(t, o), r=22)


def roots(k, y, g, seed=2, glow=0.0):
    """One tangled net under the whole width."""
    rng = np.random.default_rng(seed)
    knots = [(60 + i * 160, y + 150 + 70 * math.sin(i * 2.1)) for i in range(7)]
    for (a, b) in zip(knots, knots[1:]):
        u = clamp(g * 7 - knots.index(a))
        if u > 0:
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 36 * math.sin(a[0]))
            p = k.curve([a, (lerp(a[0], mid[0], min(1, u * 2)), lerp(a[1], mid[1], min(1, u * 2))), (lerp(a[0], b[0], u), lerp(a[1], b[1], u))])
            k.c.drawPath(p, k.pen(mix("#C79A5B", k.accent, glow), 30))
    for i, (x, yy) in enumerate(knots):
        u = clamp(g * 7 - i)
        if u <= 0:
            continue
        k.line([(x, yy), (x + 20, y - 10)], mix("#C79A5B", k.accent, glow), 24)
        for j in range(5):
            dx, dy = rng.uniform(-110, 110), rng.uniform(70, 260)
            k.c.drawPath(k.curve([(x, yy), (x + dx * .6 * u, yy + dy * .4 * u), (x + dx * u, yy + dy * u)]), k.pen(mix("#A87B42", k.accent, glow * .7), 11))


@scene(lambda s: [(s.at("pando"), "ding", .7), (s.at("47,000") - .1, "whoosh", .8), (s.at("root") - .1, "hit", .9)])
def pan_roots(k, t, s):
    p, n, r = s.at("pando") - .1, s.at("47,000") - .15, s.at("root") - .3
    meadow(k, 700)
    gy = 760
    for i in range(7):
        aspen(k, 80 + i * 160, gy + 10, .78, i + 3, t)
    k.box(0, gy, W, H, "#4A2F1B")
    k.box(0, gy, W, 34, "#4F7D3B")
    for x, y, q in np.random.default_rng(9).random((40, 3)):
        oval(k, x * W, gy + 70 + y * 1000, 8 + 14 * q, 6 + 8 * q, "#5E3D25")
    roots(k, gy + 20, out(t, r, r + .8), 2, .5 + .5 * math.sin(t * 4))
    if t < n:
        k.tag("PANDO", W / 2, 262, 150, k.accent2, "#FFFFFF", scale=pop(t, p), r=22)
    else:
        k.tag(f"{int(47000 * out(t, n, n + .8)):,} TRUNKS", W / 2, 262, 110, k.accent2, "#FFFFFF", scale=pop(t, n), r=22)
    k.tag("1 ROOT SYSTEM", W / 2, 1215, 100, k.accent, k.bg, scale=pop(t, r + .3), r=22)


@scene(lambda s: [(s.at("clone") - .1, "pop", 1), (s.at("pushing"), "bubble", 1), (s.at("pushing") + .3, "bubble", 1), (s.at("genes") - .1, "ding", .8)])
def pan_clone(k, t, s):
    c, p, g = s.at("clone") - .1, s.at("pushing") - .2, s.at("genes") - .15
    meadow(k, 800)
    gy = 880
    for i, x in enumerate((180, 540, 900)):
        q = 1 if i == 0 else out(t, p + (i - 1) * .35, p + .6 + (i - 1) * .35)
        aspen(k, x, gy + 8, 1.02, 5, t, q)               # the same seed: really the same tree
    k.box(0, gy, W, H, "#4A2F1B")
    k.box(0, gy, W, 34, "#4F7D3B")
    u = out(t, p - .3, p + .7)
    k.c.drawPath(k.curve([(180, gy + 20), (260, gy + 130), (lerp(260, 540, u), gy + 150), (lerp(262, 900, u), gy + 130)]), k.pen("#C79A5B", 28))
    for x, a in ((180, 0), (540, .45), (900, .95)):
        if u > a:
            k.line([(x, gy + 135), (x, gy + 6)], "#C79A5B", 24)
    for i, x in enumerate((180, 540, 900)):               # identical DNA under each trunk
        q = pop(t, g + i * .1)
        if q > 0:
            with at(k, x, gy + 275, q):
                for j in range(11):
                    a = j * .62
                    yy = -90 + j * 18
                    x1 = 40 * math.sin(a)
                    k.line([(-x1, yy), (x1, yy)], ("#FFC93C", "#FF8A5B", "#8FE0C0", "#8AB6FF")[j % 4], 8)
                    k.circle(-x1, yy, 8, "#FFFFFF")
                    k.circle(x1, yy, 8, "#FFFFFF")
    k.tag("CLONE", 540, 262, 124, k.accent, k.bg, scale=pop(t, c), r=22)
    k.tag("SAME GENES", W / 2, 1325, 78, k.accent2, "#FFFFFF", scale=0, r=22)


@scene(lambda s: [(s.at("scale"), "hit", 1), (s.at("6") - .1, "whoosh", .8), (s.at("biggest"), "ding", .9)])
def pan_weight(k, t, s):
    k.sky("#7FC3DE", "#BFE3DC", "#F6E9C0")
    sc, n = s.at("scale") - .1, s.at("6") - .15
    sink = 40 * out(t, sc, sc + .2) * (1 + .3 * math.exp(-max(0, t - sc) * 5) * math.sin(t * 25))
    y = 850 + sink
    rng = np.random.default_rng(4)
    for i in range(16):
        aspen(k, 175 + (i * 151) % 740, y - 60 + 60 * (i / 16), .72 + .2 * i / 16, i, t)
    k.c.drawPath(k.curve([(110, y), (540, y - 34), (970, y), (900, y + 90), (700, y + 130), (540, y + 105), (330, y + 135), (170, y + 85)], True), k.fill("#6B4527"))
    k.c.drawPath(k.curve([(110, y), (540, y - 34), (970, y), (540, y + 40)], True), k.fill("#4F7D3B"))
    k.box(90, y + 120, 900, 46, "#D5DCE4", r=20)
    k.box(170, y + 166, 740, 250, "#5B6878", r=34)
    k.box(290, y + 200, 500, 170, "#101A14", r=18)
    v = 6 * out(t, n, n + .8)
    k.text(f"{v:.0f} MILLION kg", W / 2, y + 285, 74, "#8CF08C", f="PaytoneOne-Regular", fit=440)


def deer(k, x, y, s, t, chew=1.0):
    with at(k, x, y, s):
        for lx in (-95, -60, 70, 105):
            k.line([(lx, -150), (lx + (6 if lx > 0 else -6), -4)], "#8A5A34", 22)
        oval(k, 0, -190, 150, 74, "#A9713F")
        oval(k, 128, -205, 30, 24, "#FFFFFF")
        nod = 10 * math.sin(t * 6) * chew
        k.line([(-110, -210), (-190, -300 + nod)], "#A9713F", 60)
        oval(k, -222, -322 + nod, 66, 42, "#A9713F")
        oval(k, -276, -306 + nod, 26, 21, "#6B4423")
        k.circle(-226, -334 + nod, 8, "#1C120B")
        for d in (0, 1):
            bx = -182 + d * 34
            k.poly([(bx, -350 + nod), (bx + 50, -404 + nod), (bx + 38, -340 + nod)], "#8A5A34")
            k.line([(bx - 10, -352 + nod), (bx - 26, -450 + nod), (bx - 62, -492 + nod)], "#6B4423", 11)
            k.line([(bx - 24, -430 + nod), (bx + 22, -482 + nod)], "#6B4423", 11)


@scene(lambda s: [(s.at("spread") - .1, "ding", .7), (s.at("deer"), "pop", .9), (s.at("eating"), "tick", 1.3), (s.at("fences") - .1, "hit", 1)])
def pan_deer(k, t, s):
    i_, d, e, f = s.at("spread") - .15, s.at("deer") - .2, s.at("eating"), s.at("fences") - .1
    meadow(k, 860)
    for i in range(9):
        aspen(k, 30 + i * 130, 900 + 14 * (i % 3), .74, i + 11, t)
    ground(k, 900, "#6F9B4B")
    if t < d:
        k.tag('"I SPREAD"', W / 2, 262, 120, k.accent, k.bg, scale=pop(t, i_), r=22)
    back = smooth(t, f - .1, f + .4)
    for i, x in enumerate((200, 330, 460)):               # baby trunks, two of them doomed
        eaten = smooth(t, e + i * .3, e + i * .3 + .2) * (1 - back)
        with at(k, x, 1190, 1):
            k.line([(0, 0), (0, -lerp(150, 40, eaten))], BARK, 13)
            if eaten < .6:
                for dx, dy in ((-20, -150), (18, -165), (0, -130), (-14, -112)):
                    k.circle(dx, dy, 21, LEAF[i])
    q = out(t, d, d + .5)
    if q > 0:
        deer(k, lerp(1400, 790, q) + 150 * back, 1220, 1.05, t, 1 - back)
        k.text("YUM", 560, 740, 90, k.accent2, scale=pop(t, e) * (1 - back), rot=-8, stroke=16, stroke_c="#FFFFFF")
    if t > f:
        for i in range(7):
            u = out(t, f + i * .04, f + .25 + i * .04)
            x = 40 + i * 98
            k.box(x - 13, 1240 - 330 * u, 26, 330 * u, "#7A4B25", r=6)
        for y in (960, 1060, 1160):
            k.line([(30, y), (30 + 610 * out(t, f, f + .4), y)], "#B8C0C8", 10)
        k.tag("KEEP OUT", 340, 1010, 78, k.accent2, "#FFFFFF", scale=pop(t, f + .3), rot=-3, r=14)
