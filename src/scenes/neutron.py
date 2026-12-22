"""A neutron star, served by the teaspoon."""
import math

import numpy as np
import skia

from ..kit import H, TAU, W, clamp, lerp, mix, out, pop, smooth, sphere
from . import scene

STAR = "#BFF4FF"


def star(k, x, y, r, t, beams=True):
    """Small, hard and very bright."""
    k.glow(x, y, r * 4.2, "#4FC8FF", .55)
    if beams:
        k.c.save()
        k.c.translate(x, y)
        k.c.rotate(24 + t * 90)
        for sgn in (-1, 1):
            k.poly([(-r * .15, 0), (r * .15, 0), (r * .9, sgn * r * 7), (-r * .9, sgn * r * 7)], STAR, .28, blur=r * .16)
        k.c.restore()
    k.circle(x, y, r, STAR)
    k.circle(x - r * .25, y - r * .25, r * .6, "#FFFFFF", .85, blur=r * .2)


def spoon(k, x, y, s, rot=0.0, load=1.0, t=0.0):
    k.c.save()
    k.c.translate(x, y)
    k.c.rotate(rot)
    k.c.scale(s, s)
    k.line([(70, 0), (380, -34)], "#AEB9CC", 26)
    k.line([(80, -6), (375, -39)], "#E6ECF6", 8)
    k.c.drawOval(skia.Rect.MakeLTRB(-112, -44, 100, 52), k.fill("#AEB9CC"))
    k.c.drawOval(skia.Rect.MakeLTRB(-98, -36, 86, 34), k.fill("#7C889E"))
    if load:
        k.glow(-6, -24, 210, "#4FC8FF", .6 * load)
        k.c.drawOval(skia.Rect.MakeLTRB(-78, -62 * load, 66, 26), k.fill(STAR))
        k.c.drawOval(skia.Rect.MakeLTRB(-50, -52 * load, 20, -8), k.fill("#FFFFFF", .8, blur=8))
    k.c.restore()


def everest(k, x, y, s):
    m = [(-230, 0), (-150, -110), (-105, -80), (-20, -270), (30, -205), (75, -235), (150, -90), (240, 0)]
    k.poly([(x + px * s, y + py * s) for px, py in m], "#5D6B8C")
    k.poly([(x + px * s, y + py * s) for px, py in [(-20, -270), (30, -205), (75, -235), (150, -90), (240, 0), (60, 0), (10, -120)]], "#46536F")
    k.poly([(x + px * s, y + py * s) for px, py in [(-20, -270), (-66, -170), (-40, -178), (-22, -150), (0, -182), (26, -160), (44, -190), (30, -205)]], "#FFFFFF")
    k.poly([(x + px * s, y + py * s) for px, py in [(75, -235), (52, -218), (62, -190), (84, -200), (100, -186)]], "#FFFFFF")


@scene(lambda s: [(.05, "whoosh", .6), (s.at("weighs"), "hit", 1), (s.at("everest"), "ding", .6)])
def ns_hook(k, t, s):
    k.sky("#0B0520", k.bg, "#2A1450")
    k.stars(33, 120, .7, t)
    w = s.at("weighs") - .1
    # the mountain lands on the right pan and the beam ends up level
    fall = out(t, w - .1, w + .25)
    tilt = lerp(-13, 0, smooth(t, w + .15, w + .5)) + 5 * math.sin((t - w) * 11) * math.exp(-max(0, t - w - .3) * 2.6) * (t > w + .3)
    px, py = W / 2, 640
    k.poly([(px - 26, py), (px + 26, py), (px + 70, 1160), (px - 70, 1160)], "#3B2A6B")
    k.box(px - 190, 1140, 380, 46, "#3B2A6B", r=22)
    k.c.save()
    k.c.translate(px, py)
    k.c.rotate(tilt)
    k.line([(-320, 0), (320, 0)], k.accent2, 24)
    k.c.restore()
    k.circle(px, py, 34, k.accent2)
    a = math.radians(tilt)
    ends = [(px + q * 320 * math.cos(a), py + q * 320 * math.sin(a)) for q in (-1, 1)]
    for i, (x, y) in enumerate(ends):
        for d in (-150, 150):
            k.line([(x, y), (x + d, y + 260)], "#8D7CC4", 6)
        k.box(x - 170, y + 256, 340, 30, k.accent2, r=15)
        if i == 0:
            spoon(k, x - 30, y + 210, .56, 0, 1, t)
        else:
            everest(k, x, y + 256 - (1 - fall) * 900, .66)
    k.text("1 TEASPOON", ends[0][0] + 10, ends[0][1] + 336, 40, k.accent, 1)
    k.text("MT. EVEREST", ends[1][0], ends[1][1] + 336, 40, k.ink, fall)
    k.tag("SAME WEIGHT", W / 2, 300, 96, k.accent, k.bg, scale=pop(t, s.at("everest")), rot=-3, r=26)


@scene(lambda s: [(s.at("collapses") - .15, "whoosh", 1), (s.at("collapses") + .25, "hit", 1.1)])
def ns_collapse(k, t, s):
    k.sky("#0B0520", k.bg, "#0B0520")
    k.stars(34, 150, .8, t)
    c = s.at("collapses") + .1
    x, y = W / 2, 690
    q = smooth(t, c - .15, c + .15)
    if q < 1:
        r = lerp(390 + 8 * math.sin(t * 5), 20, q)
        k.glow(x, y, r * 1.9, "#FF6A3C", .6)
        k.image(sphere("sun", 390, t * .05, flat=True), x, y, r * 2)
        a = smooth(t, s.at("core") - .1, s.at("core") + .2) * (1 - q)
        if a > 0:
            k.circle(x, y, 74, k.bg, .35 * a)
            k.ring(x, y, 74, k.accent, 9, a, dash=(14, 16))
            k.tag("CORE", x, y + 140, 52, k.accent, k.bg, a=a)
    u = t - c - .12
    if u > 0:                                          # shell blown outwards
        rng = np.random.default_rng(4)
        for i, (ph, sp, sz) in enumerate(rng.random((90, 3))):
            rr = 1100 * (1 - math.exp(-u * (1.0 + sp)))
            a = ph * TAU
            k.circle(x + math.cos(a) * rr, y + math.sin(a) * rr, 6 + 20 * sz, mix("#FF4FA3", "#FFC35C", sp), .8 * math.exp(-u * .7))
        k.ring(x, y, 60 + u * 760, "#FFD9A0", 26, .8 * math.exp(-u * 1.5), blur=8)
        star(k, x, y, 40, t)
        if u < .16:
            k.c.drawPaint(k.fill("#FFFFFF", .8 * (1 - u / .16)))
        k.tag("NEUTRON STAR", x, 300, 88, k.accent, k.bg, scale=pop(t, c + .2), r=24)


@scene(lambda s: [(s.at("protons"), "pop", 1), (s.at("electrons"), "tick", 1), (s.at("together"), "hit", .9), (s.at("neutrons"), "ding", .6)])
def ns_crush(k, t, s):
    k.sky("#1A0E3A", k.bg)
    j = smooth(t, s.at("squeezed") - .1, s.at("together") + .2)
    n = smooth(t, s.at("together"), s.at("together") + .35)
    # rows of pairs being pressed closer and closer
    gap = lerp(210, 116, j)
    for gy in range(-4, 5):
        for gx in range(-4, 5):
            x = W / 2 + (gx + (gy % 2) * .5 - .25) * gap
            y = 690 + gy * gap * .87
            if not (-90 < x < W + 90 and 190 < y < 1230):
                continue
            jig = lerp(8, 1.5, n)
            x += math.sin(t * 13 + gx * 5 + gy) * jig
            y += math.cos(t * 12 + gy * 7 + gx) * jig
            if n < 1:
                k.circle(x, y, 50, mix("#FF4FA3", STAR, n))
                k.text("+", x, y, 56, "#FFFFFF", 1 - n)
                r = lerp(86, 20, j)
                a = t * 5 + gx * 1.3 + gy * 2.1
                k.circle(x + math.cos(a) * r, y + math.sin(a) * r, 20 * (1 - n) + .01, k.accent)
            if n > 0:
                k.circle(x, y, 55, mix("#4B7FA8", "#8FD6EE", .5 + .5 * math.sin(gx * 3 + gy * 5)), n)
                k.text("n", x, y + 2, 50, k.bg, n)
    if j > 0:
        for sx in (-1, 1):
            xx = W / 2 + sx * lerp(620, 505, j)
            k.arrow(xx + sx * 40, 690, xx - sx * 70, 690, k.ink, 26, 1 - n)
    k.tag("PROTONS + ELECTRONS", W / 2, 262, 60, k.accent2, "#FFFFFF", a=(1 - n) * smooth(t, s.at("protons"), s.at("protons") + .2))
    k.tag("NEUTRONS", W / 2, 262, 92, k.accent, k.bg, scale=pop(t, s.at("neutrons") - .1), r=24)


@scene(lambda s: [(s.at("packed"), "whoosh", 1), (s.at("20") + .2, "pop", 1), (s.at("city"), "ding", .6)])
def ns_city(k, t, s):
    pk = smooth(t, s.at("packed") - .1, s.at("ball"))
    k.sky("#0B0520", "#1B1140", "#43246E")
    k.stars(35, 90, .7, t)
    rng = np.random.default_rng(12)
    up = out(t, s.at("20") - .3, s.at("20") + .4)
    gy = lerp(H + 60, 1130, up)                         # the city rises into view
    x = -30
    while x < W + 30:                                   # skyline under the star
        w, h = rng.integers(44, 96), rng.integers(50, 210) * (1.0 - .35 * abs(x - W / 2) / W)
        k.box(x, gy - h * up, w, h * up + 700, "#0C0620")
        for wy in range(int(gy - h * up) + 14, int(gy) - 6, 26):
            for wx in range(int(x) + 9, int(x + w) - 12, 20):
                if rng.random() < .4:
                    k.box(wx, wy, 9, 13, "#FFD98A", .8 * up)
        x += w + 4
    k.box(0, gy, W, H, "#0C0620")
    cx, cy = W / 2, lerp(620, 610, pk)
    if pk < 1:
        r = lerp(360, 60, pk)
        k.glow(cx, cy, r * 1.8, "#FFB03C", .5 * (1 - pk))
        k.image(sphere("sun", 360, t * .05, flat=True), cx, cy, r * 2, 1 - pk)
        k.text("THE SUN", cx, cy, 74, "#5A2A00", 1 - smooth(t, s.at("packed") - .2, s.at("packed")))
    if pk > 0:
        star(k, cx, cy, lerp(20, 250, up) if up else 30, t, beams=up < .2)
        if up > 0:
            y = cy + 318
            k.arrow(cx, y, cx - 250 * up, y, k.accent2, 12)
            k.arrow(cx, y, cx + 250 * up, y, k.accent2, 12)
            k.tag("20 km", cx, y, 64, k.accent2, "#FFFFFF", scale=pop(t, s.at("20")))
    k.tag("1 CITY WIDE", W / 2, 250, 88, k.accent, k.bg, scale=pop(t, s.at("city") - .1), rot=-2, r=24)


@scene(lambda s: [(s.at("stir"), "tick", 1), (s.at("tea"), "hit", 1.2), (s.at("tea") + .25, "hit", .8), (s.at("tea") + .5, "hit", .5)])
def ns_tea(k, t, s):
    k.sky("#2A1450", k.bg)
    d = s.at("tea") + .02
    u = max(0, t - d)
    shake = 16 * math.sin(t * 80) * math.exp(-u * 4) * (u > 0)
    k.c.save()
    k.c.translate(shake, 0)
    ty = 960
    k.box(60, ty, W - 120, 46, "#7A4B2C", r=14)
    for lx in (130, W - 190):
        k.box(lx, ty + 40, 60, 330, "#5D3820")
    hole = smooth(t, d, d + .08)
    cx = 500
    for i in range(3):                                  # steam
        x = cx - 90 + i * 90
        k.line([(x + 18 * math.sin(t * 3 + i + j * .8), 600 - j * 26) for j in range(6)], "#FFFFFF", 12, .22 * (1 - hole))
    k.box(cx + 130, ty - 210, 130, 130, "#F1E9FF", r=60)
    k.box(cx + 150, ty - 188, 88, 86, k.bg, r=40)
    k.poly([(cx - 210, ty - 270), (cx + 210, ty - 270), (cx + 150, ty - 14), (cx - 150, ty - 14)], "#F1E9FF")
    k.c.drawOval(skia.Rect.MakeLTRB(cx - 210, ty - 306, cx + 210, ty - 234), k.fill("#D8CCF2"))
    k.c.drawOval(skia.Rect.MakeLTRB(cx - 188, ty - 296, cx + 188, ty - 244), k.fill("#8A4B22"))
    if hole:                                            # straight through the cup, the table, the floor
        k.poly([(cx - 78, ty - 250), (cx - 20, ty - 262), (cx + 34, ty - 246), (cx + 80, ty - 256), (cx + 66, ty + 60), (cx + 20, ty + 48), (cx - 30, ty + 62), (cx - 70, ty + 46)], k.bg)
        for i in range(12):
            a = -math.pi * (i + .5) / 12
            r = 520 * (1 - math.exp(-u * 3))
            k.box(cx + math.cos(a) * r, ty - 130 + math.sin(a) * r + 700 * u * u, 26, 20, ("#F1E9FF", "#7A4B2C", "#8A4B22")[i % 3], clamp(1.4 - u), r=5)
        for i in range(5):
            k.line([(cx - 60 + i * 30, 0), (cx - 60 + i * 30, 1400)], k.accent, 5, .5 * math.exp(-u * 4))
    fall = u * u * 5200
    y = 520 + 10 * math.sin(t * 6) + fall
    if y < H + 200:
        spoon(k, cx + 24 * math.sin(t * 6) * (u == 0), y, .95, -58, 1, t)
    k.c.restore()
    k.tag("OOPS", W / 2, 290, 150, k.accent2, "#FFFFFF", scale=pop(t, d + .15), rot=-5, r=30)
