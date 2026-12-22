"""Two metres of thread in something you cannot see."""
import math

import numpy as np
import skia

from ..kit import H, W, clamp, lerp, mix, pop, smooth
from . import scene


def helix(k, p0, p1, t, amp=26, pitch=120, w=9, a=1.0, c1=None, c2=None, rungs=True):
    """A double strand between two points."""
    L = math.dist(p0, p1)
    if L < 4:
        return
    ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
    n = max(3, int(L / 7))
    s1, s2 = [], []
    for i in range(n + 1):
        d = L * i / n
        ph = d / pitch * math.tau + t * 2.2
        o = amp * math.sin(ph)
        bx, by = p0[0] + ux * d, p0[1] + uy * d
        s1.append((bx - uy * o, by + ux * o))
        s2.append((bx + uy * o, by - ux * o))
        if rungs and i % 4 == 0 and abs(o) > amp * .25:
            k.line([s1[-1], s2[-1]], "#FFFFFF", w * .45, .55 * a)
    k.line(s1, c1 or k.accent, w, a)
    k.line(s2, c2 or k.accent2, w, a)


def cell(k, x, y, r, t, nuc=.42, a=1.0):
    pts = [(x + math.cos(i / 14 * math.tau) * r * (1 + .035 * math.sin(t * 2 + i * 2)), y + math.sin(i / 14 * math.tau) * r * (1 + .035 * math.cos(t * 1.7 + i * 3))) for i in range(14)]
    k.c.drawPath(k.curve(pts, True), k.fill("#4A2E9E", a))
    k.c.drawPath(k.curve(pts, True), k.pen("#8E6BFF", r * .04, a))
    rng = np.random.default_rng(3)
    for i, (u, v) in enumerate(rng.random((16, 2))):
        an, rr = u * math.tau, r * (.55 + .32 * v)
        k.circle(x + math.cos(an) * rr, y + math.sin(an) * rr, r * (.02 + .03 * v), "#8E6BFF", .6 * a)
    k.circle(x, y, r * nuc, "#2A1766", a)
    k.ring(x, y, r * nuc, k.accent, r * .035, a)


def tangle(k, x, y, r, t, n=5, w=6, a=1.0, seed=0):
    """Thread wound every which way inside a circle."""
    for j in range(n):
        q = [(x + r * .82 * math.sin(i * .37 + j * 1.3 + seed) * math.cos(i * .113 * (j + 1) + t * .3), y + r * .82 * math.cos(i * .29 + j * 2.1) * math.sin(i * .171 + j + t * .24)) for i in range(90)]
        k.c.drawPath(k.curve(q), k.pen(k.accent if j % 2 else k.accent2, w, a))


@scene(lambda s: [(.05, "bubble", 1), (s.at("hides"), "whoosh", 1), (s.at("two"), "ding", .7)])
def dna_hook(k, t, s):
    k.sky("#241760", k.bg)
    h, m = s.at("hides") - .1, s.at("two")
    u = smooth(t, h, m + .5)
    z = smooth(t, h - .1, h + .5)
    x, y, r = lerp(W / 2, 300, z), lerp(700, 1080, z), lerp(370, 135, z)
    floor = 1215
    if z:
        k.box(0, floor, W, H, "#120A30", z)
        # a two metre door for scale, 880 px high
        k.box(640, floor - 880, 330, 880, "#6B4AD8", z, r=10)
        k.box(664, floor - 856, 282, 856, "#8261EE", z, r=6)
        for by, bh in ((-820, 330), (-440, 380)):
            k.frame(700, floor + by, 210, bh, "#6B4AD8", 9, z, r=8)
        k.circle(690, floor - 420, 17, "#FFD166", z)
    cell(k, x, y, r, t)
    tangle(k, x, y, r * .4, t, 4, max(4, r * .022))
    if u:
        top = lerp(y, floor - 880, u)
        helix(k, (x, y - r * .1), (x, top), t, 34, 150, 11)
        k.line([(520, floor), (520, floor - 880 * u)], k.ink, 7)
        for i in range(int(20 * u) + 1):
            yy = floor - i * 44
            k.line([(520, yy), (520 + (44 if i % 5 == 0 else 24), yy)], k.ink, 6)
    k.tag("2 METERS", 370 if z else W / 2, 262, 104, k.accent, k.bg, scale=pop(t, m), rot=-3, r=24)


@scene(lambda s: [(s.at("nucleus"), "pop", 1), (s.at("wide") - 1.2, "whoosh", 1.1), (s.at("millimeter"), "ding", .6)])
def dna_nucleus(k, t, s):
    k.sky("#241760", k.bg)
    n, m = s.at("nucleus"), s.at("millimeter")
    z = smooth(t, m - .55, m + .25)
    # the cell, then back out to a ruler where it is only a speck
    q = 1 - z
    if q > .02:
        r = 470 * q ** 2.2
        cell(k, lerp(W / 2, 372, z), 700, r, t, .52, clamp(q * 3))
        tangle(k, lerp(W / 2, 372, z), 700, r * .5, t, 7, max(2, r * .018), clamp(q * 3))
        if t > n - .1:
            k.ring(W / 2, 700, 262 * pop(t, n - .1) * q ** 2.2, "#FFFFFF", 9, q, dash=(24, 18))
    k.tag("THE NUCLEUS", W / 2, 285, 100, k.accent, k.bg, scale=pop(t, n - .1) * (1 - smooth(t, m - .5, m - .3)), r=24)
    if z > .3:
        a = smooth(z, .3, 1)
        x0, x1, y = 130, 950, 850
        k.box(x0 - 50, y - 24, x1 - x0 + 100, 210, "#F4F0FF", a, r=20)
        for i in range(11):
            xx = lerp(x0, x1, i / 10)
            k.line([(xx, y - 12), (xx, y + (92 if i % 10 == 0 else 52))], k.bg, 7, a)
        k.text("0", x0, y + 138, 60, k.bg, a)
        k.text("1 mm", x1 - 58, y + 138, 60, k.bg, a)
        xx = 372
        k.circle(xx, y - 62, 4.9 / 2, k.accent, a)        # 0.006 mm on this ruler: true to scale
        k.ring(xx, y - 62, 34 + 6 * math.sin(t * 7), k.accent, 7, a)
        k.arrow(xx, y - 330, xx, y - 116, k.accent, 14, a)
        k.tag("0.006 mm", xx + 40, y - 390, 108, k.accent, k.bg, a=a, scale=pop(t, m), r=24)


def ball(k, x, y, r, spin=0.0):
    k.circle(x, y, r, "#C8E63C")
    k.circle(x - r * .25, y - r * .3, r * .62, "#DDF25E", .55, blur=r * .16)
    k.c.save()
    k.c.clipPath(skia.Path().addCircle(x, y, r), True)
    k.c.translate(x, y)
    k.c.rotate(math.degrees(spin))
    for sx in (-1, 1):
        k.ring(sx * r * 1.28, 0, r * .92, "#FFFFFF", r * .075)
    k.c.restore()


@scene(lambda s: [(s.at("40"), "whoosh", 1), (s.at("tennis"), "pop", 1.1), (s.at("ball") + .2, "hit", .8)])
def dna_ball(k, t, s):
    k.sky("#241760", k.bg)
    f, b = s.at("40") - .1, s.at("ball") + .2
    u = smooth(t, f, b)
    x, y = W / 2, 820 + 6 * math.sin(t * 40) * (0 < u < 1)
    r = 250 * (.92 + .08 * u + .06 * math.sin(max(0, t - b) * 16) * math.exp(-max(0, t - b) * 4))
    # thread pours in from far away
    if t < b + .1:
        for j in range(6):
            pts = []
            for i in range(30):
                v = i / 29
                sx = -120 if j % 2 else W + 120
                pts.append((lerp(sx, x, v ** .8), lerp(300 + j * 60, y - r * .7, v) + 34 * math.sin(v * 9 - t * 16 + j * 2) * (1 - v)))
            k.c.drawPath(k.curve(pts), k.pen(k.accent if j % 2 else k.accent2, 7, .95 * smooth(t, .05 + j * .06, .3 + j * .06)))
    ball(k, x, y, r, t * .8)
    k.c.save()
    k.c.clipPath(skia.Path().addCircle(x, y, r * .97), True)
    tangle(k, x, y, r * .7, t, int(1 + 5 * u), 5, .5 * u)
    k.c.restore()
    k.tag(f"{int(40 * u)} km", W / 2, 285, 150, k.accent, k.bg, scale=pop(t, f), f=None, r=28)
    k.text("OF THREAD, IN HERE", W / 2, 1165, 74, k.ink, smooth(t, f + .3, f + .6))


@scene(lambda s: [(s.at("wraps"), "whoosh", .8), (s.at("histones"), "pop", 1), (s.at("tighter"), "tick", 1.2), (s.at("tighter", 1), "hit", .7)])
def dna_spool(k, t, s):
    k.sky("#241760", k.bg)
    w, h = s.at("wraps") - .1, s.at("histones") - .1
    c1, c2 = s.at("tighter") - .15, s.at("tighter", 1) - .1
    g = .5 * smooth(t, c1, c1 + .3) + .5 * smooth(t, c2, c2 + .3)
    wr = smooth(t, w, w + .8)
    n = 12
    zoom = lerp(1.75, .82, smooth(t, h, h + .9)) * lerp(1, 1.25, g)
    k.c.save()
    k.c.translate(W / 2, 720)
    k.c.scale(zoom, zoom)
    P = []
    for i in range(n):
        lx, ly = (i % 4 - 1.5) * 330 * (1 if (i // 4) % 2 == 0 else -1), (i // 4 - 1) * 370
        a = i * 2.4
        rr = 62 * math.sqrt(i + .3) * 1.25
        P.append((lerp(lx, rr * math.cos(a + t * .3), g), lerp(ly, rr * math.sin(a + t * .3), g)))
    order = sorted(range(n), key=lambda i: P[i][1])
    vis = smooth(t, h - .1, h + .5)                        # the middle row first, then its neighbours
    al = [1 if 4 <= i < 8 else vis for i in range(n)]
    for i in range(n - 1):
        k.line([P[i], P[i + 1]], mix(k.accent, k.accent2, i % 2), 15, .95 * min(al[i], al[i + 1]))
    for i in order:
        x, y = P[i]
        if al[i] <= 0:
            continue
        k.box(x - 78, y - 60, 156, 120, "#FFD166", al[i], r=44)
        k.c.drawOval(skia.Rect.MakeLTRB(x - 78, y - 88, x + 78, y - 34), k.fill("#FFE29A", al[i]))
        for j in range(3):
            yy = y - 28 + j * 32
            sw = 190 * wr
            k.c.drawArc(skia.Rect.MakeLTRB(x - 86, yy - 22, x + 86, yy + 26), 180, -sw, False, k.pen(k.accent if j % 2 else k.accent2, 17, al[i]))
    k.c.restore()
    k.tag("HISTONE", W / 2, 285, 116, "#FFD166", k.bg, scale=pop(t, h) * (1 - smooth(t, c1 - .2, c1)), r=24)
    k.tag("TIGHTER", W / 2, 285, 116, k.accent2, k.bg, scale=pop(t, c1) * (1 - smooth(t, c2 - .12, c2)), r=24)
    k.tag("TIGHTER!", W / 2, 285, 150, k.accent, k.bg, scale=pop(t, c2), r=24)


def sheet(k, x, y, s, t, mess):
    n = 26
    pts = []
    for i in range(n):
        a = i / n * math.tau
        r = 1 + mess * (.2 * math.sin(i * 2.7) + .15 * math.sin(i * 4.9 + 1)) + .02 * math.sin(t * 3 + i)
        pts.append((x + math.cos(a) * 300 * s * r, y + math.sin(a) * 215 * s * r))
    k.c.drawPath(k.curve(pts, True), k.fill("#F4F0FF"))
    for j in range(9):
        a = j * .7
        k.c.drawPath(k.curve([(x + math.cos(a) * 50 * s, y + math.sin(a) * 30 * s), (x + math.cos(a + .35) * 150 * s, y + math.sin(a + .35) * 105 * s), (x + math.cos(a + .1) * 235 * s, y + math.sin(a + .1) * 170 * s)]), k.pen("#BDB0E6", 10 * s))
    for a in (.6, 2.4, 3.9, 5.5):                         # elastic corners that never match
        px, py = x + math.cos(a) * 285 * s, y + math.sin(a) * 200 * s
        k.line([(px + (i - 3) * 14 * s, py + (9 if i % 2 else -9) * s) for i in range(7)], k.accent, 8 * s)


@scene(lambda s: [(s.at("fold"), "whoosh", .7), (s.at("sheet"), "bubble", 1.1), (s.at("sheet") + .3, "zap", .6)])
def dna_end(k, t, s):
    k.sky("#241760", k.bg)
    f, sh = s.at("fold"), s.at("sheet")
    k.box(70, 215, W - 140, 440, "#2A1766", r=40)
    k.circle(300, 435, 150, "#2A1766")
    k.ring(300, 435, 150, k.accent, 14)
    tangle(k, 300, 435, 130, t, 6, 7)
    k.text("YOUR DNA", 725, 385, 74, k.ink)
    k.tag("FOLDED", 725, 500, 80, k.accent2, k.bg, r=20)
    k.box(70, 690, W - 140, 520, "#35207A", r=40)
    wob = 1 + .06 * math.sin(max(0, t - f) * 18) * math.exp(-max(0, t - f) * 1.4) * (t > f)
    sheet(k, W / 2, 920, .92 * wob, t, .35 + .65 * smooth(t, f, sh))
    k.tag("NOPE", W / 2, 1140, 116, k.accent, k.bg, scale=pop(t, sh + .2), rot=-5, r=24)
