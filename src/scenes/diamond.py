"""Burning a diamond, one carbon atom at a time."""
import math

import skia

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene

ICE = ["#E9FCFF", "#B9F1FA", "#8ADDEE", "#5CC3DB", "#D2F7FD", "#A2E8F4"]


def gem(k, x, y, s, a=1.0, t=0.0):
    """Side view of a brilliant cut."""
    top = [(-150, -90), (-60, -90), (60, -90), (150, -90)]
    gir = [(-250, 0), (-125, 0), (0, 0), (125, 0), (250, 0)]
    tip = (0, 250)
    P = lambda p: (x + p[0] * s, y + p[1] * s)
    tri = [(top[0], gir[0], gir[1]), (top[0], top[1], gir[1]), (top[1], gir[1], gir[2]), (top[1], top[2], gir[2]), (top[2], gir[2], gir[3]),
           (top[2], top[3], gir[3]), (top[3], gir[3], gir[4]), (gir[0], gir[1], tip), (gir[1], gir[2], tip), (gir[2], gir[3], tip), (gir[3], gir[4], tip)]
    for i, tr in enumerate(tri):
        gl = .5 + .5 * math.sin(t * 2.2 + i * 1.9)
        k.poly([P(p) for p in tr], mix(ICE[i % 6], "#FFFFFF", gl * .6), a)
    for tr in tri:
        k.line([P(tr[0]), P(tr[1]), P(tr[2]), P(tr[0])], "#FFFFFF", 3 * s, .55 * a)
    tw = max(0, math.sin(t * 2.7)) ** 8
    for ang in (0, math.pi / 2):
        dx, dy = math.cos(ang) * 70 * tw * s, math.sin(ang) * 70 * tw * s
        gx, gy = P((-95, -60))
        k.line([(gx - dx, gy - dy), (gx + dx, gy + dy)], "#FFFFFF", 7 * s, a * tw)


def flames(k, x, y, w, h, t, seed=0, a=1.0):
    """Layered tongues of fire growing up from (x, y)."""
    for layer, (c, ws, hs) in enumerate((("#E8391C", 1, 1), ("#FF8A1F", .72, .74), ("#FFD75A", .42, .48), ("#FFF6D0", .2, .26))):
        n = 7
        pts = [(x - w / 2 * ws, y)]
        for i in range(n):
            u = (i + .5) / n
            px = x + (u - .5) * w * ws
            env = math.sin(math.pi * u) ** .7
            peak = h * hs * env * (.72 + .28 * math.sin(t * (7 + i % 3) + i * 2.4 + seed + layer))
            pts.append((px + 16 * math.sin(t * 6 + i + layer), y - peak))
            pts.append((x + ((i + 1) / n - .5) * w * ws, y - peak * .52 if i < n - 1 else y))
        pts.append((x, y + h * .06))
        k.c.drawPath(k.curve(pts, True), k.fill(c, a * .92))


def bench(k, t):
    k.sky("#1A2733", "#0D141C", "#080C11")
    k.box(0, 1130, W, H, "#1E2A35")
    k.box(0, 1130, W, 12, "#3A4D5C")


@scene(lambda s: [(.02, "ding", .6), (s.at("not"), "hit", .8), (s.at("burn") - .1, "whoosh", 1.2)])
def dia_hook(k, t, s):
    bench(k, t)
    b = s.at("burn") - .12
    f = smooth(t, b, b + .4)
    y = 760
    k.glow(W / 2, y, 620, mix("#74E4F5", "#FF7A1A", f), .4)
    if f:
        flames(k, W / 2, 1120, 760 * f, 900 * f, t, a=.95)
    gem(k, W / 2, y, 1.2 + .06 * math.sin(t * 2), 1, t)
    if f:
        flames(k, W / 2, 1140, 620 * f, 430 * f, t, 3, .72)
    n = s.at("not")
    k.tag("FOREVER", W / 2, 275, 140, k.accent2, k.bg, scale=1 - smooth(t, b, b + .15), r=28)
    if t > n and t < b + .15:
        g = out(t, n, n + .2)
        k.line([(W / 2 - 330, 285), (W / 2 - 330 + 660 * g, 262)], "#FF3B30", 22, 1 - smooth(t, b, b + .15))
    k.tag("FLAMMABLE", W / 2, 275, 140, k.accent, k.bg, scale=pop(t, b + .1), rot=-3, r=28)


def atom(k, x, y, r, sym, c, ink="#FFFFFF", a=1.0):
    k.circle(x, y, r, c, a)
    k.circle(x - r * .3, y - r * .32, r * .28, "#FFFFFF", .3 * a, blur=r * .12)
    k.text(sym, x, y + r * .04, r * 1.05, ink, a)


@scene(lambda s: [(s.at("carbon"), "pop", 1), (s.at("wood"), "pop", 1)])
def dia_carbon(k, t, s):
    k.sky("#14212C", k.bg)
    sp = smooth(t, s.at("the") - .1, s.at("the") + .35)
    c, w = s.at("carbon"), s.at("wood")
    x = lerp(W / 2, W * .27, sp)
    gs = lerp(1.05, .72, sp)
    gem(k, x, 560, gs, 1 - .55 * smooth(t, c, c + .3), t)
    q = smooth(t, c - .1, c + .4)
    if q:
        for i in range(5):                               # what the stone is made of
            for j in range(4 - abs(i - 1)):
                px = x + (j - (3 - abs(i - 1)) / 2) * 92 * gs * 1.05
                py = 500 + i * 74 * gs
                atom(k, px, py, 34 * gs * 1.1 * q, "C", "#2C3B47", k.accent2)
    if sp:
        bx, by = W * .73, 560
        a = sp
        k.box(bx - 200, by - 70, 400, 150, "#8A5630", a, r=74)
        for i in range(4):
            k.line([(bx - 130 + i * 26, by - 40 + i * 34), (bx + 120, by - 40 + i * 34)], "#6A3F20", 6, a)
        k.c.save()
        k.circle(bx - 142, by + 5, 72, "#D9A871", a)
        for r in (50, 30, 12):
            k.ring(bx - 142, by + 5, r, "#A87342", 6, a)
        k.c.restore()
        flames(k, bx + 20, by - 40, 330 * smooth(t, s.at("burns") - .1, s.at("burns") + .3) + .1, 270 * smooth(t, s.at("burns") - .1, s.at("burns") + .3) + .1, t)
        qw = pop(t, w - .1)
        for i in range(3):
            atom(k, bx - 20 + i * 88, by + 5, 38 * clamp(qw), "C", "#2C3B47", k.accent)
        k.text("WOOD", bx, 820, 92, k.ink, sp)
        k.text("DIAMOND", x, 820, 92, k.ink, sp)
    k.tag("SAME ELEMENT: CARBON", W / 2, 1030, 84, k.accent, k.bg, scale=pop(t, w), r=24)


@scene(lambda s: [(s.at("more"), "whoosh", .8), (s.at("catches"), "whoosh", 1), (s.at("900") + .25, "hit", 1)])
def dia_heat(k, t, s):
    bench(k, t)
    c = s.at("900") + .25
    v = 20 + 880 * smooth(t, s.at("more") - .2, c) ** 1.2
    hot = v / 900
    gx, gy = 690, 760
    k.glow(gx, gy, 520, "#FF6A1A", .55 * hot)
    # torch from the right
    k.c.save()
    k.c.translate(1010, 1010)
    k.c.rotate(-52)
    k.box(-46, -30, 92, 330, "#C23B22", r=24)
    k.box(-26, -92, 52, 70, "#B8C4CE", r=8)
    for i, (cc, l) in enumerate((("#2F7BFF", 330), ("#7CC4FF", 250), ("#FFFFFF", 130))):
        L = l * (.94 + .06 * math.sin(t * 40 + i))
        k.poly([(-26 + i * 7, -92), (26 - i * 7, -92), (3 * math.sin(t * 30), -92 - L)], cc, .85, blur=3)
    k.c.restore()
    on = smooth(t, c - .1, c + .3)
    if on:
        flames(k, gx, gy + 190, 440 * on, 640 * on, t)
    k.c.save()
    gem(k, gx, gy, .82, 1, t)
    k.poly([(gx - 205, gy), (gx - 123, gy - 74), (gx + 123, gy - 74), (gx + 205, gy), (gx, gy + 205)], mix("#FF3A12", "#FFD27A", hot), .62 * hot)
    k.c.restore()
    # thermometer
    x, y0, y1 = 215, 1010, 380
    k.box(x - 40, y1 - 40, 80, y0 - y1 + 60, "#DDE7EE", r=40)
    k.circle(x, y0 + 40, 74, "#DDE7EE")
    k.circle(x, y0 + 40, 54, "#FF3B30")
    top = lerp(y0, y1, hot)
    k.box(x - 20, top, 40, y0 - top + 30, "#FF3B30", r=20)
    for d in range(0, 901, 300):
        yy = lerp(y0, y1, d / 900)
        k.line([(x + 52, yy), (x + 84, yy)], k.ink, 7)
        k.text(str(d), x + 100, yy, 42, k.ink, f="SpaceMono-Bold", align="l")
    k.text(f"{int(v)}°C", 640, 262, 190, mix(k.ink, k.accent, hot), stroke=24, stroke_c=k.bg, scale=1 + .1 * math.exp(-abs(t - c) * 8))


@scene(lambda s: [(s.at("grabs"), "pop", 1), (s.at("oxygen"), "bubble", 1), (s.at("gas"), "bubble", 1), (s.at("dioxide"), "ding", .5)])
def dia_react(k, t, s):
    k.sky("#241109", k.bg, "#0D141C", stops=[0, .6, 1])
    g = s.at("grabs")
    flames(k, W / 2, 1290, 900, 330, t, 2, .55)
    cells = [(i, j) for j in range(6) for i in range(7 - j)]
    order = sorted(cells, key=lambda c: (-abs(c[0] - (6 - c[1]) / 2), c[1]))      # outside in
    gone = len(cells) * smooth(t, g - .1, s.d - .1) * .92
    for n, (i, j) in enumerate(order):
        x, y = W / 2 + (i - (6 - j) / 2) * 104, 620 + j * 88
        left = gone - n
        if left <= 0:
            jig = 4 * math.sin(t * 22 + n * 3)
            for ni, nj in ((i + 1, j), (i, j + 1), (i - 1, j + 1)):
                if (ni, nj) in cells and order.index((ni, nj)) >= gone:
                    k.line([(x + jig, y), (W / 2 + (ni - (6 - nj) / 2) * 104, 620 + nj * 88)], "#5A7484", 9, .8)
        else:
            u = left * .16                              # two oxygens attach, then up and away
            side = -1 if i < (6 - j) / 2 else 1
            px, py = x + side * u * 230 + 30 * math.sin(u * 5 + n), y - u * 640 - u * 60
            if py > -120:
                q = clamp(left * 1.6)
                k.c.save()
                k.c.translate(px, py)
                k.c.rotate(20 * math.sin(t * 2 + n))
                for sx in (-1, 1):
                    k.line([(0, 0), (sx * 78, 0)], "#FFFFFF", 10, .7 * q)
                    atom(k, sx * lerp(180, 78, q), 0, 40, "O", "#E5383B", a=q)
                atom(k, 0, 0, 44, "C", "#2C3B47", k.accent2)
                k.c.restore()
    for n, (i, j) in enumerate(order):
        if gone - n <= 0:
            x, y = W / 2 + (i - (6 - j) / 2) * 104, 620 + j * 88
            atom(k, x + 4 * math.sin(t * 22 + n * 3), y, 46, "C", mix("#2C3B47", "#C2431A", smooth(t, 0, g)), k.accent2)
    k.tag("CO2", W / 2, 262, 150, k.accent, k.bg, scale=pop(t, s.at("dioxide") - .15), r=30)


@scene(lambda s: [(s.at("lavoisier"), "pop", .7), (s.at("very"), "whoosh", .7), (s.at("air"), "ding", .7)])
def dia_end(k, t, s):
    bench(k, t)
    v = s.at("very")
    z = 1 - smooth(t, v - .35, v + .1)
    cx, cy = W / 2, 770
    for i in range(14):                                  # the last of it leaving
        u = ((t * .5 + i / 14) % 1)
        k.ring(cx - 120 + (i * 97) % 240 + 40 * math.sin(u * 6 + i), 560 - u * 420, 14 + 18 * u, "#CFE9F2", 5, .35 * (1 - u))
    k.c.drawOval(skia.Rect.MakeLTRB(cx - 200, cy - 70, cx + 200, cy + 330), k.pen("#E8B93C", 40))
    k.c.drawOval(skia.Rect.MakeLTRB(cx - 200, cy - 70, cx + 200, cy + 330), k.pen("#FFE08A", 10))
    for sx in (-1, 1):
        k.line([(cx + sx * 36, cy - 66), (cx + sx * 84, cy - 170)], "#E8B93C", 18)
    k.box(cx - 60, cy - 92, 120, 40, "#E8B93C", r=12)
    if z > 0:
        flames(k, cx, cy - 90, 360 * z, 460 * z, t)
        gem(k, cx, cy - 215, .55 * z, .95, t)
        flames(k, cx, cy - 86, 260 * z, 150 * z, t, 3, .8)
    k.c.save()                                           # price tag
    k.c.translate(cx + 250, cy + 170)
    k.c.rotate(9 + 4 * math.sin(t * 2))
    k.line([(-120, -90), (-60, -36)], "#D8CBB0", 6)
    k.box(-86, -60, 270, 170, "#FFF3D6", r=20)
    k.circle(-58, -32, 11, k.bg)
    k.text("1 RING", 50, -12, 56, "#1B1B1B")
    k.text("0 DIAMONDS" if t > v else "1 DIAMOND", 50, 56, 50, "#D8301C" if t > v else "#1B1B1B", fit=220)
    k.c.restore()
    k.tag("LAVOISIER WAS HERE", W / 2, 270, 92, k.accent2, k.bg, scale=pop(t, s.at("lavoisier") - .05) * (1 - smooth(t, v - .2, v)), rot=-2, r=24)
    k.tag("AIR: $$$$$", W / 2, 270, 130, k.accent, k.bg, scale=pop(t, s.at("air") - .1), rot=-3, r=28)
