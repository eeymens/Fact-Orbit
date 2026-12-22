"""How long light is stuck before its eight minute trip."""
import math

import numpy as np
import skia

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth, sphere
from . import scene


def walk(n, step, seed, drift=(0, 0)):
    a = np.random.default_rng(seed).random(n) * math.tau
    d = np.stack([np.cos(a), np.sin(a)], 1) * step + np.array(drift)
    return np.vstack([[0, 0], np.cumsum(d, 0)])


def spark(k, x, y, r):
    k.glow(x, y, r * 5, "#FFE9A0", .9)
    k.circle(x, y, r, "#FFFFFF")


def clockface(k, x, y, r, u, c):
    k.circle(x, y, r, "#FFF3D6")
    k.ring(x, y, r, c, r * .12)
    k.c.drawArc(skia.Rect.MakeLTRB(x - r * .8, y - r * .8, x + r * .8, y + r * .8), -90, 360 * u, True, k.fill(c, .75))
    k.line([(x, y), (x + math.sin(u * math.tau) * r * .72, y - math.cos(u * math.tau) * r * .72)], "#2A0E05", r * .1)
    k.circle(x, y, r * .1, "#2A0E05")


@scene(lambda s: [(.05, "whoosh", .9), (s.at("minutes"), "ding", .7), (s.at("thousands"), "hit", 1)])
def sun_hook(k, t, s):
    k.sky("#12060A", k.bg)
    k.stars(81, 130, .7, t)
    m, th = s.at("minutes"), s.at("its") - .05
    z = smooth(t, th - .1, th + .55)
    sx, sy, R = lerp(-40, W / 2, z), lerp(700, 690, z), lerp(330, 400, z)
    k.glow(sx, sy, R * 1.8, "#FF9A2E", .6)
    k.image(sphere("sun", 400, t * .02, flat=True), sx, sy, R * 2)
    ex = lerp(880, W + 300, z)
    u = smooth(t, .05, m + .1)
    if z < 1:
        hx = lerp(300, ex - 100, u)
        k.line([(300, 700), (hx, 700)], k.accent, 14, 1 - z, dash=(2, 30))
        k.image(sphere("earth", 110, .15 + t * .04, light=(-1, 0, .4), ambient=.12, rim=(150, 200, 255)), ex, 700)
        if z < .2:
            spark(k, hx, 700, 17)
        k.tag("8 MINUTES", W / 2 + 60, 460, 116, k.accent, k.bg, a=1 - z, scale=pop(t, m - .15), r=24)
    if z:
        # trapped inside
        P = walk(260, 62, 5)
        P = P * min(1, 290 / np.hypot(*P.T).max())
        n = int(clamp((t - th) * 46, 0, 259))
        if n > 1:
            k.line([(sx + a, sy + b) for a, b in P[:n + 1]], "#7A1E00", 8, .85 * z)
            spark(k, sx + P[n][0], sy + P[n][1], 17)
    k.tag("THOUSANDS OF YEARS", W / 2, 262, 100, k.accent2, "#FFFFFF", scale=pop(t, s.at("thousands") - .05), r=24)


@scene(lambda s: [(s.at("core"), "pop", 1), (s.at("hits"), "zap", .7), (s.at("random"), "tick", 1.2), (s.at("again"), "tick", 1.2), (s.at("again", 1), "tick", 1.2)])
def sun_walk(k, t, s):
    k.sky("#FF8A1F", "#E0520F", "#7A1E00")
    c, h, r0 = s.at("core"), s.at("hits"), s.at("random") - .2
    rng = np.random.default_rng(2)
    for a, b, q in rng.random((150, 3)):                 # crowded plasma
        x = a * 1240 - 80 + 10 * math.sin(t * 5 + a * 40)
        y = 180 + b * 1130 + 10 * math.cos(t * 6 + b * 40)
        k.circle(x, y, 17 + 24 * q, mix("#FFD35A", "#FF6A12", q), .65)
    P = walk(60, 185, 12)
    # keep the walk on screen by folding it at the edges
    F = lambda v, lo, hi: lo + abs((v - lo) % (2 * (hi - lo)) - 0) if (v - lo) % (2 * (hi - lo)) <= hi - lo else 2 * hi - lo - (v - lo) % (2 * (hi - lo))
    pts = [(F(W / 2 + a, 120, 960), F(720 + b, 390, 1180)) for a, b in P]
    if t < h:
        u = smooth(t, c, h)
        x, y = lerp(pts[0][0], pts[1][0], u), lerp(pts[0][1], pts[1][1], u)
        n = 0
    else:
        v = 1 + (t - h) * 2.2 + max(0, t - r0) ** 2 * 1.3
        n = min(int(v), 58)
        x, y = lerp(pts[n][0], pts[n + 1][0], v - int(v)), lerp(pts[n][1], pts[n + 1][1], v - int(v))
    trail = pts[:n + 1] + [(x, y)]
    if t > c:
        k.line(trail, "#7A1E00", 20, .8)
        k.line(trail, "#FFFFFF", 9)
        for q in pts[1:n + 1]:
            k.circle(*q, 24, "#7A1E00")
            k.circle(*q, 15, k.accent)
        if n and t > h:
            since = (v - int(v)) / 2.2
            k.ring(*pts[n], 26 + 300 * since, "#FFFFFF", 9, clamp(1 - since * 3.2))
    spark(k, x, y, 30 * clamp(pop(t, .05), .4, 1.2))
    k.tag("THE SUN'S CORE", W / 2, 272, 96, k.bg, k.accent, scale=pop(t, c - .1) * (1 - smooth(t, h - .15, h)), r=24)
    k.tag(f"BUMP #{max(1, n)}", W / 2, 272, 110, k.bg, "#FFFFFF", scale=pop(t, h), r=24)


@scene(lambda s: [(s.at("centimeter"), "tick", 1), (s.at("way") - .1, "whoosh", 1), (s.at("700,000"), "hit", .9)])
def sun_step(k, t, s):
    w = s.at("way") - .15
    z = smooth(t, w, w + .6)
    k.sky("#3A1206", k.bg)
    if z < 1:
        a = 1 - z
        x0, y = 120, 780                                 # one centimetre, drawn huge
        k.box(x0 - 60, y, 960, 250, "#FFE3A0", a, r=20)
        for i in range(11):
            xx = x0 + 84 * i
            k.line([(xx, y + 4), (xx, y + (120 if i % 5 == 0 else 72))], k.bg, 8, a)
        k.text("0", x0 + 4, y + 180, 72, k.bg, a)
        k.text("1 cm", x0 + 815, y + 180, 72, k.bg, a)
        u = (t * 1.3) % 1
        q = out(u, 0, .4)
        L = 252                                          # 0.3 cm, the longest step quoted
        k.circle(x0, y - 90, 26, k.accent, a)
        k.circle(x0 + L, y - 90, 26, k.accent, a)
        k.line([(x0, y - 90), (x0 + L * q, y - 90)], "#FFFFFF", 14, a)
        spark(k, x0 + L * q, y - 90, 24 * a)
        k.tag("ONE STEP", x0 + 160, y - 230, 84, k.accent2, "#FFFFFF", a=a, scale=pop(t, .1), r=20)
    if z > 0:
        cx, cy, R = W / 2, 1230, 960 * z
        for f, col in ((1.12, "#FFB703"), (1, "#FF8A1F"), (.72, "#F2650F"), (.27, "#FFE9A0")):
            k.circle(cx, cy, R * f, col, .3 if f > 1 else 1)
        g = out(t, w + .4, s.at("700,000") + .4)
        top = cy - 940
        k.line([(cx, cy - 40), (cx, lerp(cy - 40, top + 34, g))], k.bg, 14, z)
        if g > .02:
            k.arrow(cx, cy - 40, cx, lerp(cy - 60, top, g), k.bg, 16, z)
        P = walk(120, 13, 3)
        nn = int(clamp((t - w) * 60, 1, 119))
        k.line([(cx + a - 150, cy - 120 + b) for a, b in P[:nn + 1]], "#7A1E00", 6, z)
        spark(k, cx + P[nn][0] - 150, cy - 120 + P[nn][1], 15)
        k.tag(f"{int(700 * g):,},000 km" if int(700 * g) else "0 km", cx, 760, 118, k.bg, k.accent, scale=pop(t, w + .4), r=24)


@scene(lambda s: [(s.at("10,000"), "whoosh", 1), (s.at("170,000"), "tick", 1.2), (s.at("nobody"), "hit", .7), (s.at("word"), "bubble", .8)])
def sun_time(k, t, s):
    a, b, c = s.at("10,000") - .1, s.at("170,000") - .1, s.at("nobody") - .1
    d = s.at("back") - .1
    back = smooth(t, d, c + .1)
    k.sky(mix("#3B1E5E", "#0C1030", back), mix("#B4456B", "#2B1B3F", back), "#F28C38", stops=[0, .4, .72])
    k.stars(83, 90, .8 * (.3 + .7 * back), t)
    gy = 1140
    rng = np.random.default_rng(15)
    x = -20
    while x < W + 20:                                    # today's skyline sinks away
        w, h = rng.integers(60, 120), rng.integers(140, 460)
        y = gy - h * (1 - back)
        k.box(x, y, w + 9, H, "#1C0B1F")
        for wy in range(int(y) + 20, gy - 10, 38):
            for wx in range(int(x) + 12, int(x + w) - 16, 28):
                if rng.random() < .45:
                    k.box(wx, wy, 13, 18, "#FFD166", .9 * (1 - back))
        x += w + 8
    k.c.drawPath(k.curve([(-60, gy + 10), (200, gy - 26 * back), (540, gy + 6), (860, gy - 34 * back), (1140, gy + 8), (1140, H + 60), (-60, H + 60)], True), k.fill("#1C0B1F"))
    if back > .5:                                        # one camp fire in an empty land
        q = smooth(back, .5, 1)
        fx, fy = 540, gy - 4
        k.glow(fx, fy - 30, 330, "#FF8A1F", .7 * q)
        for w, h, col in ((70, 130, "#E8391C"), (48, 96, "#FF8A1F"), (26, 58, "#FFE08A")):
            hh = h * (1 + .12 * math.sin(t * 13 + w)) * q
            k.c.drawPath(k.curve([(fx - w / 2, fy), (fx - w * .42, fy - hh * .45), (fx + 8 * math.sin(t * 9), fy - hh), (fx + w * .42, fy - hh * .42), (fx + w / 2, fy)], True), k.fill(col, q))
        for sx in (-1, 1):
            px = fx + sx * 150
            k.box(px - 32, fy - 92, 64, 96, "#1C0B1F", q, r=26)
            k.circle(px, fy - 118, 30, "#1C0B1F", q)
            k.arc(px, fy - 60, 34, 90 - sx * 90 - 40, 80, "#FF8A1F", 6, .8 * q)
        k.poly([(790, fy + 6), (890, fy - 180), (990, fy + 6)], "#1C0B1F", q)
        k.line([(870, fy - 200), (890, fy - 180), (912, fy - 204)], "#1C0B1F", 10, q)
    if t < d:
        k.text("10,000", W / 2, 330, 190, k.accent, scale=pop(t, a), stroke=18, stroke_c="#2A0E05")
        k.text("to", W / 2, 465, 80, k.ink, scale=pop(t, b - .25))
        k.text("170,000 YEARS", W / 2, 590, 150, k.accent, scale=pop(t, b), stroke=18, stroke_c="#2A0E05", fit=960)
    else:
        k.tag(f"{int(round(10000 * back, -2)):,}+ YEARS AGO", W / 2, 285, 104, k.accent, k.bg, scale=1, r=24)


@scene(lambda s: [(s.at("8"), "whoosh", 1), (s.at("nose"), "pop", 1.2), (s.at("sunscreen"), "ding", .8)])
def sun_end(k, t, s):
    k.sky("#2F9BD8", "#8AD3F2", "#FFE7B0")
    n, sc = s.at("nose"), s.at("sunscreen")
    k.glow(140, 250, 520, "#FFE27A", .9)
    k.circle(140, 250, 130, "#FFD23F")
    k.box(0, 1130, W, H, "#F2D08A")
    x, y = 600, 850
    k.box(x - 330, 1165, 660, 1000, "#FB5607", r=150)
    # a face enjoying the beach
    k.box(x - 130, y + 170, 260, 260, "#C98A5E", r=80)
    k.c.drawOval(skia.Rect.MakeLTRB(x - 235, y - 265, x + 235, y + 285), k.fill("#DDA071"))
    k.c.drawPath(k.curve([(x - 245, y - 60), (x - 235, y - 250), (x - 60, y - 345), (x + 130, y - 330), (x + 250, y - 200), (x + 245, y - 50), (x + 190, y - 170), (x + 20, y - 215), (x - 170, y - 180)], True), k.fill("#3A2318"))
    red = smooth(t, n + .1, n + .9) * (1 - .75 * smooth(t, sc, sc + .4))
    k.circle(x, y + 40, 48, mix("#CF8D60", "#F2452E", red))
    for sx in (-1, 1):
        k.box(x + sx * 105 - 82, y - 85, 164, 100, "#1D1420", r=34)
        k.line([(x + sx * 105 - 40, y - 62), (x + sx * 105 - 6, y - 62)], "#FFFFFF", 9, .6)
    k.line([(x - 26, y - 50), (x + 26, y - 50)], "#1D1420", 16)
    k.arc(x, y + 95, 85, 25, 130, "#7A3B26", 15)
    u = smooth(t, .05, n)
    bx, by = lerp(230, x - 34, u), lerp(330, y + 10, u)
    k.line([(230, 330), (bx, by)], "#FFFFFF", 15, .9 * (1 - smooth(t, n + .3, n + .8)), dash=(2, 28))
    if t < n + .1:
        spark(k, bx, by, 22)
    q = smooth(t, sc - .1, sc + .3)
    if q:                                                 # a swipe of sunscreen
        k.line([(x - 62, y + 62), (lerp(x - 62, x + 62, q), y + 30)], "#FFFFFF", 40)
        put = lerp(W + 150, 900, q)
        k.box(put - 75, 960, 150, 260, "#FF7A2E", r=26)
        k.box(put - 45, 915, 90, 60, "#FFFFFF", r=12)
        k.text("SPF", put, 1060, 62, "#FFFFFF")
        k.text("50", put, 1140, 84, "#FFFFFF")
    k.tag("8 MINUTES LATER", 640, 285, 88, k.bg, k.accent, scale=pop(t, s.at("8")), r=24)
