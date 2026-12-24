"""A treasure map whose X keeps walking."""
import math

import numpy as np
import skia

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .props import at, phone

RED, PAPER = "#FF5A4D", "#F0DDB0"


def dial(k, x, y, r, ang, a=1.0):
    k.circle(x + 10, y + 14, r * 1.12, "#000000", .3 * a)
    k.circle(x, y, r * 1.12, "#B98A2F", a)
    k.circle(x, y, r * 1.03, "#E6BE5A", a)
    k.circle(x, y, r * .95, "#FBF3DF", a)
    for i in range(36):
        q = i / 36 * math.tau
        L = .86 if i % 9 == 0 else .9
        k.line([(x + math.cos(q) * r * L, y + math.sin(q) * r * L), (x + math.cos(q) * r * .94, y + math.sin(q) * r * .94)], "#2B3A3D", 9 if i % 9 == 0 else 4, a, cap=False)
    k.text("N", x, y - r * .72, r * .26, RED, a)
    k.text("S", x, y + r * .72, r * .22, "#2B3A3D", a)
    with at(k, x, y, 1, ang):
        k.poly([(-r * .11, 0), (r * .11, 0), (0, -r * .66)], RED, a)
        k.poly([(-r * .11, 0), (r * .11, 0), (0, r * .66)], "#8FA3A6", a)
        k.poly([(0, 0), (r * .11, 0), (0, -r * .66)], "#C93A30", a)
    k.circle(x, y, r * .08, "#B98A2F", a)


def parchment(k):
    k.sky("#0B2D33", "#123E45")
    k.box(40, 190, 1000, 1080, "#B99A5C", r=18)
    k.box(54, 200, 972, 1056, PAPER, r=14)
    for x, y, r in np.random.default_rng(28).random((26, 3)):
        k.circle(70 + x * 940, 215 + y * 1020, 6 + 40 * r * r, "#C9AC6C", .22)


# A map of the Arctic seen from above the pole. Longitude 0 points down, distances are true to scale (px per degree).
PX, CX, CY = 15.5, W / 2, 700


def spot(lat, lon):
    r, a = (90 - lat) * PX, math.radians(lon)
    return CX + r * math.sin(a), CY + r * math.cos(a)


COASTS = [
    ("#C8A668", [(83, -70), (82, -90), (80, -97), (76, -96), (74, -100), (71, -118), (69, -133), (66, -141), (58, -137), (50, -128), (48, -112), (50, -97), (57, -93), (61, -94), (66, -84), (69, -70), (74, -80), (78, -76)]),   # Canada
    ("#C8A668", [(83, -32), (81, -14), (76, -20), (70, -23), (65, -38), (60, -44), (65, -53), (71, -55), (76, -68), (80, -66)]),       # Greenland
    ("#C8A668", [(70, -141), (71, -156), (66, -165), (59, -163), (59, -150), (58, -138)]),                                                           # Alaska
    ("#C8A668", [(71, 26), (67, 41), (68, 54), (69, 67), (73, 71), (73, 80), (77, 104), (74, 113), (72, 130), (71, 150), (70, 170), (67, -171), (62, 178), (56, 162), (50, 142), (47, 120), (47, 95), (47, 70), (47, 45), (48, 25), (54, 12), (58, 6), (62, 5), (67, 14), (70, 20)]),   # Eurasia
]
# Where the dip pole was, in degrees (1831 Ross, then drifting north-west, 2025 from NOAA).
TRACK = [(70.1, -96.8), (70.5, -96.2), (73.9, -100.9), (76.9, -102.7), (81.3, -110.8), (84.9, -132.2), (86.5, 163.0), (85.8, 139.3)]


def arctic(k, a=1.0):
    parchment(k)
    k.c.save()
    k.c.clipRect(skia.Rect.MakeXYWH(54, 200, 972, 1056))
    for r in (10, 20, 30, 40):
        k.ring(CX, CY, r * PX, "#A98B4F", 4, .5, dash=(4, 16))
    for i in range(12):
        q = i * math.pi / 6
        k.line([(CX, CY), (CX + 900 * math.sin(q), CY + 900 * math.cos(q))], "#A98B4F", 3, .35)
    for c, pts in COASTS:
        path = k.curve([spot(*p) for p in pts], True)
        k.c.drawPath(path, k.fill(c))
        k.c.drawPath(path, k.pen("#7E5F2C", 6))
    k.c.restore()


def cross_mark(k, x, y, s, c=RED):
    k.line([(x - s, y - s), (x + s, y + s)], c, s * .55)
    k.line([(x - s, y + s), (x + s, y - s)], c, s * .55)


@scene(lambda s: [(.05, "whoosh", .7), (s.at("used") - .1, "tick", 1.2), (s.at("be") - .05, "hit", .8)])
def com_hook(k, t, s):
    k.sky("#0B2D33", "#1D5A5F")
    u = s.at("isnt") - .1
    a = 0 if t < u else 26 * (1 - math.exp(-(t - u) * 3) * math.cos((t - u) * 11))
    dial(k, W / 2, 740, 400 * pop(t, -.25, .5), a)
    k.tag("NORTH?", W / 2, 285 - 55, 130, RED, "#FFFFFF", scale=pop(t, s.at("used") - .1), rot=-4, r=14)


@scene(lambda s: [(s.at("points"), "tick", 1), (s.at("magnetic") - .1, "ding", .8), (s.at("wanders") - .1, "bubble", 1.1)])
def com_pole(k, t, s):
    arctic(k)
    m, w = s.at("magnetic") - .15, s.at("wanders") - .25
    v = smooth(t, w, s.d)
    # the pole as a small red walker
    wx, wy = lerp(380, 690, v) + 26 * math.sin(v * 14), lerp(660, 560, v)
    ang = math.degrees(math.atan2(wx - 300, 1050 - wy))
    dial(k, 300, 1050, 175, ang + 2 * math.sin(t * 9))
    k.line([(300 + 130 * math.sin(math.radians(ang)), 1050 - 130 * math.cos(math.radians(ang))), (wx, wy + 40)], RED, 7, .5 * smooth(t, m, m + .2), dash=(4, 18))
    q = pop(t, m)
    hop = 22 * abs(math.sin(t * 9)) * (t > w)
    with at(k, wx, wy - hop, q):
        for d in (-1, 1):
            k.line([(d * 16, 40), (d * 16 + 12 * math.sin(t * 9 + d) * (t > w), 78)], "#2B3A3D", 11)
        k.circle(0, 0, 58, RED)
        k.text("N", 0, -8, 62, "#FFFFFF")
        for d in (-1, 1):
            k.circle(d * 17, 32, 6, "#2B3A3D")
    k.tag("MAGNETIC NORTH", W / 2, 262, 92, RED, "#FFFFFF", scale=q, r=14)


@scene(lambda s: [(s.at("1831") - .1, "tick", 1.2), (s.at("canada"), "hit", .8), (s.at("15") - .1, "pop", .9), (s.at("sped") - .1, "whoosh", 1.1), (s.at("50") - .1, "hit", 1)])
def com_track(k, t, s):
    arctic(k)
    a, c, m, sp, f = s.at("1831") - .15, s.at("canada") - .1, s.at("15") - .4, s.at("sped") - .1, s.at("50") - .15
    k.text("CANADA", *spot(68, -119), 62, "#5B4015", rot=0)
    k.text("GREENLAND", *spot(71, -40), 40, "#5B4015", fit=210)
    k.text("SIBERIA", *spot(66, 128), 62, "#5B4015")
    pts = [spot(*p) for p in TRACK]
    # slow until "sped", then nearly the whole track in a second
    u = 0 if t < c + .2 else lerp(0, 2.2, clamp((t - c - .2) / max(.2, sp - c - .2))) if t < sp else lerp(2.2, 7, smooth(t, sp, s.d - .2))
    n = int(min(u, 6.999))
    x, y = lerp(pts[n][0], pts[n + 1][0], u - n), lerp(pts[n][1], pts[n + 1][1], u - n)
    if u > 0:
        k.line(pts[:n + 1] + [(x, y)], RED, 13, 1, dash=(26, 20))
    if t > a:
        cross_mark(k, *pts[0], 26 * pop(t, c))
        k.tag("1831", pts[0][0] - 20, pts[0][1] + 82, 60, "#5B4015", PAPER, scale=pop(t, a), r=10)
    if t > c:
        k.circle(x, y, 30 * pop(t, c), RED)
        k.text("N", x, y, 36, "#FFFFFF", scale=clamp(pop(t, c)))
    if t > m:
        sp_ = int(lerp(15, 50, smooth(t, sp, f + .1)))
        k.tag(f"{sp_} km A YEAR", W / 2, 1185, 104, RED if t > sp else "#2B3A3D", "#FFFFFF", scale=pop(t, m), r=14)


@scene(lambda s: [(s.at("field"), "ding", .7), (s.at("liquid") - .1, "bubble", 1), (s.at("deep"), "whoosh", .7), (s.at("changes"), "tick", 1), (s.at("walk") - .1, "pop", 1)])
def com_core(k, t, s):
    k.sky("#081E23", "#0B2D33")
    k.stars(281, 60, .5, t)
    f, l, fl, w = s.at("field") - .1, s.at("liquid") - .2, s.at("flow") - .1, s.at("walk") - .2
    x, y, R = W / 2, 760, 330
    tilt = 11 + 16 * smooth(t, fl, w + .3)
    with at(k, x, y, 1, tilt):                             # field lines
        for i in range(4):
            q = smooth(t, f + i * .06, f + .4 + i * .06)
            for d in (-1, 1):
                rx, ry = 160 + i * 78, 390 + i * 44
                pts = [(d * rx * math.sin(j / 24 * math.pi), -ry * math.cos(j / 24 * math.pi)) for j in range(25)]
                k.c.drawPath(k.curve(pts), k.pen(k.accent2, 7, .55 * q, dash=(18, 16)))
    for r, c in ((R, "#4E8FA8"), (R * .97, "#7A5230"), (R * .9, "#A5562C"), (R * .60, "#F08A24"), (R * .26, "#FFE9A0")):
        k.circle(x, y, r, c)
    k.poly([(x - 70, y - R * .985), (x + 90, y - R * .975), (x + 60, y - R * .93), (x - 40, y - R * .93)], "#5FB36B")
    k.c.save()                                            # swirls in the outer core
    p = skia.Path()
    p.addCircle(x, y, R * .60)
    k.c.clipPath(p, doAntiAlias=True)
    rev = 1 if t < fl else -1.6
    for i in range(7):
        a = i / 7 * math.tau + t * .9 * rev
        cx, cy = x + math.cos(a) * R * .43, y + math.sin(a) * R * .43
        for j in range(3):
            k.arc(cx, cy, 14 + j * 14, t * 200 * rev + j * 90, 200, "#FFD15C" if j % 2 else "#C7461A", 8)
    k.c.restore()
    k.circle(x, y, R * .26, "#FFE9A0")
    if t > l:
        k.tag("LIQUID IRON", W / 2, 262, 110, "#F08A24", "#1A0D05", scale=pop(t, l), r=14)
    an = math.radians(tilt - 90)
    px, py = x + math.cos(an) * (R + 62), y + math.sin(an) * (R + 62)
    q = pop(t, f)
    k.circle(px, py, 48 * q, RED)
    k.text("N", px, py + 2, 56, "#FFFFFF", scale=clamp(q))


@scene(lambda s: [(s.at("siberia") - .1, "whoosh", .8), (s.at("phone") - .1, "pop", .9), (s.at("redrawn") - .1, "ding", 1)])
def com_phone(k, t, s):
    arctic(k)
    si, p, r = s.at("siberia") - .5, s.at("phone") - .35, s.at("redrawn") - .1
    k.text("SIBERIA", *spot(66, 128), 62, "#5B4015")
    k.text("CANADA", *spot(68, -119), 62, "#5B4015")
    pts = [spot(*q) for q in TRACK]
    k.line(pts, RED, 11, .7, dash=(26, 20))
    g = out(t, si, si + .7)
    x0, y0 = pts[-1]
    x1, y1 = spot(76, 126)
    k.arrow(x0, y0, lerp(x0, x1, g) + 1, lerp(y0, y1, g) + 1, RED, 20, clamp(g * 3))
    k.circle(x0, y0, 34, RED)
    k.text("N", x0, y0, 40, "#FFFFFF")
    q = out(t, p, p + .45)
    if q > 0:
        k.box(0, 0, W, H, k.bg, .45 * q)
        X, Y = W / 2, lerp(1900, 760, q)
        phone(k, X, Y, 1.42, -3, "#103A41")
        new = smooth(t, r - .1, r + .3)
        with at(k, X, Y, 1.42, -3):
            for i in range(5):                            # the old grid bends into the new one
                off = 26 * math.sin(i) * new
                k.line([(-150, -250 + i * 125), (0, -250 + i * 125 + off), (150, -250 + i * 125 - off)], k.accent2, 4, .5)
                k.line([(-140 + i * 70, -300), (-140 + i * 70 + off, 0), (-140 + i * 70 - off, 300)], k.accent2, 4, .5)
        dial(k, X, Y - 30, 165, lerp(-24, 0, new) + 2 * math.sin(t * 8) * (1 - new))
        k.tag("NEW MAP", W / 2, 1210, 116, k.accent2, k.bg, scale=pop(t, r), r=14)
