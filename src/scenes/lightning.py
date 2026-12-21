"""Lightning: a flash, a temperature scale drawn to true proportion, and the thunder trick."""
import math
from functools import lru_cache

import numpy as np
import skia

from ..kit import H, TAU, W, clamp, lerp, mix, out, pop, ramp, smooth, sphere, sprite
from . import scene


@lru_cache(64)
def bolt(seed, x0, y0, x1, y1, rough=.17, branches=5):
    """Midpoint-displaced main channel plus forks. Returns [(points, width)]."""
    rng = np.random.default_rng(seed)

    def path(a, b, n, r):
        pts = [np.array(a, float), np.array(b, float)]
        L = np.hypot(*(pts[1] - pts[0]))
        d = L * r
        for _ in range(n):
            new = [pts[0]]
            for p, q in zip(pts, pts[1:]):
                v = q - p
                nrm = np.array([-v[1], v[0]]) / (np.hypot(*v) + 1e-6)
                new += [(p + q) / 2 + nrm * rng.normal() * d * .5, q]
            pts, d = new, d * .52
        return pts

    main = path((x0, y0), (x1, y1), 6, rough)
    res = [(main, 1.0)]
    for _ in range(branches):
        i = int(rng.integers(8, 44))
        a = main[i]
        ang = math.atan2(y1 - y0, x1 - x0) + rng.choice([-1, 1]) * rng.uniform(.45, .95)
        L = rng.uniform(.16, .36) * math.hypot(x1 - x0, y1 - y0)
        res.append((path(a, a + np.array([math.cos(ang), math.sin(ang)]) * L, 5, .2), .42))
    return [([tuple(p) for p in pts], w) for pts, w in res]


def draw_bolt(k, segs, power, w=11, grow=1.0):
    if power <= 0:
        return
    for pts, s in segs:
        pts = pts[:max(2, int(len(pts) * grow))]
        k.line(pts, k.accent2, w * 5 * s, .35 * power, blur=26, add=True)
        k.line(pts, "#CFC2FF", w * 2 * s, .75 * power, blur=7, add=True)
        k.line(pts, "#FFFFFF", max(2, w * .8 * s), power)


def flicker(t, *hits):
    p = 0.0
    for h in hits:
        if t >= h:
            u = t - h
            p = max(p, math.exp(-u * 3.2) * (1 if u < .06 else .75 + .25 * math.sin(u * 70)))
    return p


def _storm(k, t, flash=0.0):
    k.sky(mix("#0B0820", "#4B3C8F", flash), mix("#171033", "#6E5BC0", flash * .9), mix("#0A0718", "#30246A", flash), stops=[0, .45, 1])
    k.c.save()
    k.c.translate(-60 + math.sin(t * .2) * 40, 0)
    k.c.scale(1.12, .55)
    im = sprite("clouds", 4, .85)
    p = skia.Paint(Alphaf=1.0, ColorFilter=skia.ColorFilters.Blend(
        skia.Color(*mix("#241A48", "#B9A8FF", flash * .8)), skia.BlendMode.kSrcIn))
    k.c.drawImageRect(im, skia.Rect.MakeWH(W, H), skia.SamplingOptions(skia.FilterMode.kLinear), p)
    k.c.restore()


def _town(k, y, flash=0.0, lights=True):
    rng = np.random.default_rng(9)
    x = -20
    c = mix("#07050F", "#1A1238", flash)
    while x < W + 20:
        w, h = rng.integers(60, 130), rng.integers(40, 190)
        k.box(x, y - h, w, h + 700, c)
        if lights:
            for wx in range(int(x) + 14, int(x + w) - 16, 26):
                for wy in range(int(y - h) + 18, int(y) + 10, 34):
                    if rng.random() < .3:
                        k.box(wx, wy, 11, 15, "#FFD98A", .8)
        x += w
    k.box(-10, y - 6, W + 20, H - y + 20, c)


@scene(lambda s: [(0, "zap", 1), (0.05, "thunder", .9), (s.at("five"), "hit", .9), (s.at("hotter"), "zap", .5)])
def bolt_hook(k, t, s):
    five = s.at("five") - .06
    p = max(.42, flicker(t, 0, .13, .42, five, s.at("hotter"), s.at("sun")))
    _storm(k, t, p * .8)
    seed = 31 if t < five else 58
    draw_bolt(k, bolt(seed, 560, -20, 470, 1150, .15, 7), p, 15)
    k.glow(470, 1160, 620, "#BBA8FF", .6 * p)
    _town(k, 1190, p)
    q = pop(t, five)
    if q > 0:
        k.text("5x", W / 2, 640, 560, k.accent, stroke=44, stroke_c=k.bg, scale=lerp(1.7, 1, clamp(q)) if q < 1 else q,
               a=clamp(q * 2), rot=-4)
        k.text("THE SUN'S SURFACE", W / 2, 960, 104, k.ink, clamp(q * 2), stroke=24, stroke_c=k.bg)
    if t < .1:
        k.c.drawPaint(k.fill("#FFFFFF", .75 * (1 - t / .1)))


STOPS = [(0, "#1B1030"), (1200, "#7A1E12"), (5500, "#D9701A"), (12000, "#E9C24A"), (20000, "#B9C4FF"), (28000, "#8E7BFF")]


def _heat(v):
    for (a, ca), (b, cb) in zip(STOPS, STOPS[1:]):
        if v <= b:
            return mix(ca, cb, (v - a) / (b - a))
    return mix(STOPS[-1][1], STOPS[-1][1], 0)


@scene(lambda s: [(s.at("1200") + .1, "pop", 1), (s.at("5500") + .3, "pop", 1), (s.at("bolt") - .5, "whoosh", 1),
                  (s.at("28000") + .4, "hit", 1), (s.at("28000") + .4, "zap", .7)])
def bolt_climb(k, t, s):
    PX = .24  # pixels per degree: one ruler for everything
    a1, a2, a3 = s.at("1200") + .1, s.at("5500") + .1, s.at("28000") + .45
    v = 20 + 1180 * smooth(t, .15, a1 + .15) + 4300 * smooth(t, a2 - .9, a2 + .2) + 22260 * smooth(t, s.at("air") - .1, a3) ** 1.15
    z = smooth(t, a3 + .3, a3 + .75)          # then pull back to see all of it at once
    k.sky(mix(_heat(v), "#000", .25), mix(_heat(v * .6), "#000", .55), stops=[0, 1])
    px = lerp(PX, 930 / 28000, z)
    base = lerp(780 + v * PX, 1235, z)
    if z == 0 and v < 800:
        base = min(base, 1000)
    Y = lambda deg: base - deg * px
    # ruler
    step = 1000 if z < .5 else 5000
    for d in range(0, 30001, step):
        y = Y(d)
        if -40 < y < 1290:
            big = d % 5000 == 0
            k.line([(70, y), (70 + (74 if big else 40), y)], k.ink, 7 if big else 4, .75 if big else .4)
            if big and (z > .5 or y > 400):
                k.text(f"{d:,}°", 164, y, 40, k.ink, .8, "SpaceMono-Bold", "l")
    # column
    x = 640
    cw = lerp(210, 150, z)

    def column(x, deg, name, w, a=1.0, label=True):
        top = Y(deg)
        sh = skia.GradientShader.MakeLinear([(0, max(top, -3000)), (0, base)], [skia.Color(*_heat(deg)), skia.Color(*mix(_heat(0), "#5A1A10", .8))])
        k.box(x - w / 2, top, w, max(4, base - top), "#FFF", a, r=12, shader=sh)
        k.line([(x - w / 2, top), (x + w / 2, top)], "#FFFFFF", 9, a)
        if label:
            k.text(name, x, top - 40, 50, k.ink, a, stroke=14, stroke_c="#000")

    if z < 1:
        column(x, v, "", cw, 1 - z, False)
        if v > 5600:                                 # speed lines on the long climb
            rng = np.random.default_rng(3)
            sp = clamp((v - 5600) / 3000) * (1 - smooth(t, a3 - .35, a3))
            for lx, ph, ln in rng.random((26, 3)):
                yy = ((ph * 1500 + t * 3800) % 1700) - 200
                k.line([(lx * W, yy), (lx * W, yy + 120 + ln * 260)], "#FFFFFF", 4, .28 * sp)
        for deg, name, q in ((1200, "LAVA", pop(t, a1 - .1)), (5500, "SUN'S SURFACE", pop(t, a2 - .05)), (27760, "AIR IN THE BOLT", pop(t, a3 - .1))):
            y = Y(deg)
            if q > 0 and -300 < y < 1400:
                k.line([(x - cw / 2 - 40, y), (W - 60, y)], "#FFFFFF", 5, .9 * (1 - z), dash=(14, 16))
                k.tag(name, 720, y - 74, 66, "#FFFFFF", "#120A1E", a=1 - z, scale=q)
                if deg == 5500:
                    k.image(sphere("sun", 95, t * .05, flat=True), 900, y + 150, a=1 - z)
        k.text(f"{int(round(v, -2)):,}°C", W / 2 + 60, 262, 170, k.accent, 1 - z, stroke=30, stroke_c="#120A1E")
    if z > 0:
        for x_, deg, name in ((420, 1200, "LAVA"), (640, 5500, "SUN"), (880, 27760, "BOLT")):
            column(x_, deg, name, 150, z)
        draw_bolt(k, bolt(77, 880, Y(27760) + 20, 880, base, .1, 2), z * (.6 + .4 * math.sin(t * 40)), 9)


@scene(lambda s: [(s.at("no"), "hit", .7), (s.at("terrible"), "zap", .5), (s.at("heats"), "zap", .8)])
def bolt_air(k, t, s):
    no, air, heat = s.at("no"), s.at("air"), s.at("heats")
    h = smooth(t, s.at("terrible"), heat + .5)
    k.sky(mix("#120C2B", "#3A1230", h), mix("#0A0718", "#5A1E14", h))
    rng = np.random.default_rng(12)
    in_ = smooth(t, air - .5, air + .2)
    # electrons, always falling
    el = np.random.default_rng(4).random((30, 3))
    gas = [(x, y, ph) for x, y, ph in ((90 + (i % 5) * 225 + (j % 2) * 70, 330 + j * 128, rng.random()) for j in range(8) for i in range(5))]
    if in_ > 0:
        for i, (x, y, ph) in enumerate(gas):
            j = 5 + 34 * h
            mx = x + math.sin(t * (9 + ph * 14) + ph * 50) * j
            my = y + math.cos(t * (8 + ph * 15) + ph * 90) * j
            c = mix(mix("#4B4380", "#FF7A2E", clamp(h * 1.8)), "#FFF6D8", clamp(h * 1.8 - .8))
            if h > .1:
                k.glow(mx, my, 90 + 60 * h, "#FF8A3C", .5 * h * in_)
            ang = ph * TAU + t * (.8 + h * 7)
            dx, dy = math.cos(ang) * 23, math.sin(ang) * 23
            k.circle(mx - dx, my - dy, 31 * in_, c)
            k.circle(mx + dx, my + dy, 31 * in_, mix(c, "#FFFFFF", .12))
    slow = lerp(1, .42, in_)
    for x, y, ph in el:
        yy = ((y * 1300 + t * 900 * slow * (.7 + ph * .6)) % 1300) + 40
        xx = 120 + x * 840 + (math.sin(yy * .045 + ph * 30) * 46 * in_)
        k.line([(xx, yy - 60 * slow), (xx, yy)], k.accent, 7, .35)
        k.glow(xx, yy, 46, k.accent, .55)
        k.circle(xx, yy, 13, k.accent)
        k.text("–", xx, yy - 1, 26, k.bg, f="ArchivoBlack-Regular")
    # card: no temperature
    q = pop(t, no - .35) * (1 - smooth(t, air - .35, air - .05))
    if q > 0:
        k.c.save()
        k.c.translate(W / 2, 690)
        k.c.scale(q, q)
        k.box(-360, -230, 720, 460, k.bg, .93, r=36)
        k.frame(-360, -230, 720, 460, k.accent, 8, r=36)
        k.text("LIGHTNING", 0, -140, 92, k.ink)
        k.text("TEMPERATURE", 0, -40, 54, k.accent2)
        k.text("N/A", 0, 105, 210, k.accent, scale=1 + .06 * math.sin(t * 8))
        k.c.restore()
    k.tag("HOT AIR", W / 2, 215, 88, "#FF8A3C", k.bg, scale=pop(t, heat))


@scene(lambda s: [(s.at("expands"), "thunder", 1), (s.at("snaps"), "hit", 1), (s.at("thunder"), "thunder", 1)])
def bolt_thunder(k, t, s):
    e, sn, th = s.at("expands"), s.at("snaps"), s.at("thunder")
    _storm(k, t, .25 * flicker(t, e, th))
    cx, cy = W / 2, 690
    grow = out(t, e, e + .45)
    r = 40 + 330 * grow - 285 * smooth(t, sn, sn + .22) + 14 * math.sin(max(0, t - sn) * 30) * math.exp(-max(0, t - sn - .2) * 5) * (t > sn)
    col_ = mix("#FF8A3C", "#FFE9B0", .5 + .5 * math.sin(t * 20) * .3)
    # hot channel of air
    sh = skia.GradientShader.MakeLinear([(cx - r, 0), (cx + r, 0)], [skia.Color(255, 120, 50, 40), skia.Color(*col_, 235), skia.Color(255, 120, 50, 40)])
    k.box(cx - r, -20, 2 * r, 1230, "#FFF", 1, r=30, shader=sh)
    for sx in (-1, 1):
        k.line([(cx + sx * r, 0), (cx + sx * r, 1200)], "#FFFFFF", 9, .9)
        if e < t < sn:
            k.arrow(cx + sx * (r + 24), cy, cx + sx * (r + 134), cy, k.accent, 18)
        if sn < t < th:
            k.arrow(cx + sx * (r + 190), cy, cx + sx * (r + 60), cy, k.accent, 18)
    draw_bolt(k, bolt(91, cx + 10, -10, cx - 10, 1210, .07, 0), .6 + .4 * math.sin(t * 45), 10)
    for i in range(7):                               # the pressure wave leaving
        u = (t - sn - .08 - i * .16)
        if u > 0:
            rr = 70 + u * 900
            a = clamp(1 - rr / 1000) * .9
            for sx in (0, 180):
                k.arc(cx, cy, rr, sx - 48, 96, k.accent2, 16, a)
    q = pop(t, th - .05)
    if q > 0:
        sh_ = math.exp(-(t - th) * 3) * 14
        k.text("BOOM", cx + math.sin(t * 90) * sh_, cy + math.cos(t * 77) * sh_, 400, k.accent, stroke=44, stroke_c=k.bg, scale=q, rot=-5)
    _town(k, 1210, .2 * flicker(t, th))


TICK = .36  # one counted second, sped up


@scene(lambda s: [(s.at("flash") - .05, "zap", 1), *[(s.at("flash") + .12 + i * TICK, "tick", 1) for i in range(1, 4)],
                  (s.at("flash") + .12 + 3 * TICK, "thunder", 1), (s.at("three"), "ding", .5), (s.at("indoors"), "pop", 1)])
def bolt_count(k, t, s):
    fl = s.at("flash") - .05
    p = flicker(t, fl, fl + .1)
    t0 = fl + .12
    secs = clamp((t - t0) / TICK, 0, 3)
    _storm(k, t, p * .7)
    gy = 1140
    k.box(0, gy, W, H, mix("#120C26", "#2A2050", p))
    sx, hx = 190, 860
    # strike on a far hill
    k.c.drawPath(k.curve([(-80, gy + 10), (60, gy - 60), (190, gy - 105), (330, gy - 50), (470, gy + 10)]), k.fill(mix("#1A1236", "#3B2E70", p)))
    draw_bolt(k, bolt(63, 300, 180, sx, gy - 104, .16, 4), max(p, .0), 11)
    # sound front crawls to the house at the counted speed
    fade = 1 - smooth(t, t0 + 3 * TICK + .15, t0 + 3 * TICK + .8)
    if t > t0 and fade > 0:
        d = (hx - 95 - sx) * secs / 3
        for i in range(4):
            rr = d - i * 34
            if rr > 0:
                k.arc(sx, gy - 104, rr, -62, 80, k.accent2, 12 - 2 * i, (.95 - i * .22) * fade)
    # house
    door = smooth(t, s.at("indoors") - .3, s.at("indoors") + .2)
    shake = 6 * math.sin(t * 70) * math.exp(-max(0, t - t0 - 3 * TICK) * 4) * (t > t0 + 3 * TICK)
    k.c.save()
    k.c.translate(shake, 0)
    k.box(hx - 100, gy - 170, 200, 172, "#3A2F66")
    k.poly([(hx - 132, gy - 162), (hx, gy - 280), (hx + 132, gy - 162)], "#57489A")
    k.box(hx - 30, gy - 104, 60, 106, mix("#221A44", "#FFD98A", .25 + door * .75), r=6)
    k.box(hx + 46, gy - 128, 38, 38, "#FFD98A", .35 + .65 * door, r=4)
    k.glow(hx, gy - 60, 260, "#FFC861", .5 * door)
    k.c.restore()
    # someone counting outside, then going in
    m = smooth(t, s.at("get") - .1, s.at("indoors") + .35)
    x = lerp(660, hx, m)
    if m < .97:
        bob = abs(math.sin(t * 14)) * 9 * (0 < m < 1)
        k.circle(x, gy - 92 - bob, 19, k.ink)
        k.line([(x, gy - 70 - bob), (x, gy - 34 - bob)], k.ink, 13)
        st = math.sin(t * 14) * 14 * (0 < m < 1) or 9
        k.line([(x, gy - 34 - bob), (x - st, gy - 2)], k.ink, 9)
        k.line([(x, gy - 34 - bob), (x + st, gy - 2)], k.ink, 9)
        k.line([(x, gy - 62 - bob), (x - 24, gy - 78 - bob)], k.ink, 8)
    dv = s.at("divide")
    if t0 < t < dv:
        n = int(secs)
        if n:
            k.text(str(n), W / 2 + 150, 520, 430, k.accent, scale=1 + .15 * math.exp(-((t - t0) - n * TICK) * 12), stroke=30, stroke_c=k.bg)
            k.text("SECOND" + "S" * (n > 1), W / 2 + 150, 760, 76, k.ink)
    q = pop(t, dv)
    end = smooth(t, s.at("if"), s.at("if") + .25)
    if q > 0 and end < 1:
        k.c.save()
        k.c.translate(W / 2, 520)
        k.c.scale(q, q)
        k.box(-450, -170, 900, 340, k.bg, .9 * (1 - end), r=40)
        k.text("3 s  ÷  3", 0, -70, 150, k.ink, 1 - end)
        kq = clamp(pop(t, s.at("three")))
        k.text("= 1 km away", 0, 82, 128, k.accent, (1 - end) * kq)
        k.c.restore()
    k.tag("GET INSIDE", W / 2, 500, 150, k.accent, k.bg, scale=pop(t, s.at("get")), rot=-3, r=28)
