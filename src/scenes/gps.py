"""Why the blue dot on your map needs relativity."""
import math

import skia

from ..kit import H, TAU, W, clamp, lerp, mix, out, pop, smooth, sphere
from . import scene

LAND, ROAD, PARK, WATER = "#E9EEF2", "#FFFFFF", "#BFE3B4", "#8CC8F2"
ROUTE = [(300, 1080), (300, 860), (560, 860), (560, 620), (800, 620), (800, 470)]


def city(k, x=0, y=0, a=1.0):
    """A street map, 1080 wide, drawn around the current origin."""
    k.box(-200, -200, 1500, 2300, LAND, a)
    k.box(40, 980, 220, 240, PARK, a, r=26)
    k.box(610, 680, 150, 260, PARK, a, r=26)
    k.box(350, 330, 160, 230, PARK, a, r=26)
    k.c.drawPath(k.curve([(-150, 620), (120, 560), (250, 700), (430, 720), (640, 1010), (880, 1060), (1250, 1220)]), k.pen(WATER, 96, a))
    for yy in (300, 470, 620, 860, 1080, 1260):
        k.line([(-150, yy), (1230, yy)], "#C9D3DC", 40, a)
        k.line([(-150, yy), (1230, yy)], ROAD, 32, a)
    for xx in (90, 300, 560, 800, 990):
        k.line([(xx, -150), (xx, 1900)], "#C9D3DC", 40, a)
        k.line([(xx, -150), (xx, 1900)], ROAD, 32, a)


def dot(k, x, y, t, c="#2F7BFF", s=1.0):
    u = (t * .9) % 1
    k.circle(x, y, (40 + 60 * u) * s, c, .3 * (1 - u))
    k.circle(x, y, 32 * s, "#FFFFFF")
    k.circle(x, y, 23 * s, c)


def along(path, u):
    seg = [math.dist(a, b) for a, b in zip(path, path[1:])]
    d = clamp(u) * sum(seg)
    pts = [path[0]]
    for (a, b), l in zip(zip(path, path[1:]), seg):
        if d <= l:
            pts.append((lerp(a[0], b[0], d / l), lerp(a[1], b[1], d / l)))
            return pts
        d -= l
        pts.append(b)
    return pts


def phone(k, draw, y0=190, y1=1235, x0=150, x1=930):
    k.box(x0 - 26, y0 - 26, x1 - x0 + 52, y1 - y0 + 52, "#05101C", r=86)
    k.frame(x0 - 26, y0 - 26, x1 - x0 + 52, y1 - y0 + 52, "#5C7894", 6, r=86)
    k.c.save()
    k.c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 62, 62), True)
    draw()
    k.c.restore()
    k.box(W / 2 - 90, y0 + 18, 180, 40, "#05101C", r=20)


def satellite(k, x, y, s, rot=0.0):
    k.c.save()
    k.c.translate(x, y)
    k.c.rotate(rot)
    k.c.scale(s, s)
    for sx in (-1, 1):
        k.box(sx * 105 - 65, -34, 130, 68, "#2F6FD0", r=6)
        for i in (-1, 0, 1):
            k.line([(sx * 105 + i * 33, -34), (sx * 105 + i * 33, 34)], "#8FBEFF", 4)
        k.line([(sx * 30, 0), (sx * 44, 0)], "#DDE7EE", 12)
    k.box(-36, -44, 72, 88, "#E8EEF3", r=12)
    k.circle(0, 0, 24, "#10243A")
    k.c.restore()


def clock(k, x, y, r, turn, c, ghost=None):
    """turn in turns of the hand. ghost shows where the hand should be."""
    k.circle(x, y + r * .06, r * 1.04, "#05101C", .5)
    k.circle(x, y, r, "#FFFFFF")
    k.ring(x, y, r, c, r * .11)
    for i in range(12):
        a = i * TAU / 12
        q = .74 if i % 3 else .66
        k.line([(x + math.sin(a) * r * q, y - math.cos(a) * r * q), (x + math.sin(a) * r * .84, y - math.cos(a) * r * .84)], "#10243A", r * .045)
    if ghost is not None:
        g = ghost * TAU
        k.arc(x, y, r * .5, math.degrees(g) - 90, math.degrees((turn - ghost) * TAU), c, r * .2, .45, cap=False)
        k.line([(x, y), (x + math.sin(g) * r * .7, y - math.cos(g) * r * .7)], "#9AAABA", r * .06)
    a = turn * TAU
    k.line([(x, y), (x + math.sin(a) * r * .72, y - math.cos(a) * r * .72)], c, r * .1)
    k.circle(x, y, r * .1, "#10243A")


@scene(lambda s: [(.05, "whoosh", .6), (s.at("wrong"), "zap", 1), (s.at("minutes"), "ding", .6)])
def gps_hook(k, t, s):
    k.sky("#17385A", k.bg)
    w = s.at("wrong")
    drive = along(ROUTE, .1 + .42 * smooth(t, 0, w))
    j = out(t, w, w + .35)
    x, y = drive[-1]
    bx, by = lerp(x, 745, j) + 14 * math.sin(t * 31) * j, lerp(y, 1035, j) + 10 * math.cos(t * 27) * j

    def screen():
        k.c.save()
        k.c.translate(0, 40)
        city(k)
        k.line(drive, "#2F7BFF", 20, .8)
        if j:
            k.line([(x, y), (bx, by)], k.accent2, 12, 1, dash=(8, 26))
        dot(k, bx, by, t, mix("#2F7BFF", k.accent2, j), 1.25)
        k.c.restore()
    phone(k, screen)
    k.tag("YOU ARE HERE?", 640, 960, 62, k.accent2, "#FFFFFF", scale=pop(t, w + .15), rot=-4, r=18)
    sec = int(120 * smooth(t, .1, s.at("minutes") + .2))
    k.tag(f"{sec // 60}:{sec % 60:02d}", W / 2, 330, 120, "#05101C", k.accent2 if j else k.ink, f="SpaceMono-Bold", r=26)


def sats(t):
    for i in range(4):
        a = math.radians(-157 + i * 34) + .04 * t
        yield W / 2 + math.cos(a) * 455, 1010 + math.sin(a) * 585, math.degrees(a) + 90, i


@scene(lambda s: [(s.at("clocks") + i * .12, "tick", 1) for i in range(4)] + [(s.at("satellites"), "whoosh", .7), (s.at("20,000"), "pop", 1)])
def gps_sats(k, t, s):
    k.sky("#060D18", "#0B1B30", k.bg)
    k.stars(91, 130, .8, t)
    k.glow(W / 2, 1190, 640, "#3E8BFF", .35)
    k.image(sphere("earth", 330, .1 + t * .01, light=(-.5, -.6, .6), rim=(150, 200, 255), ambient=.16), W / 2, 1190)
    px, py = W / 2 + 18, 905
    c = s.at("clocks") - .1
    for x, y, rot, i in sats(t):
        for n in range(4):                               # time signals on their way down
            u = (t * .55 + n / 4 + i * .13) % 1
            sx, sy = lerp(x, px, u), lerp(y, py, u)
            k.circle(sx, sy, 9, k.accent, math.sin(u * math.pi))
        k.line([(x, y), (px, py)], k.accent, 3, .35)
        satellite(k, x, y, .84, rot)
        q = pop(t, c + i * .12)
        if q > 0:
            clock(k, x, y, 60 * q, t * .25 + i * .013, k.accent)
    k.box(px - 32, py - 62, 64, 112, "#05101C", r=14)
    k.box(px - 25, py - 52, 50, 90, "#FFFFFF", r=8)
    dot(k, px, py - 8, t, s=.42)
    h = s.at("20,000") - .1
    if t > h:
        q = out(t, h, h + .35)
        k.arrow(W - 95, 1080, W - 95, lerp(1080, 560, q), k.ink, 10)
        k.arrow(W - 95, lerp(1080, 560, q) + 40, W - 95, 1092, k.ink, 10)
        k.tag("20,000 km UP", W / 2, 272, 92, k.accent, k.bg, scale=pop(t, h), r=24)


@scene(lambda s: [(s.at("fast"), "whoosh", .8), (s.at("7"), "tick", 1.2), (s.at("weaker"), "bubble", 1), (s.at("45"), "ding", .7)])
def gps_clocks(k, t, s):
    k.sky("#0B1B30", k.bg)
    k.stars(92, 70, .5, t)
    f, sl, g, up = s.at("fast") - .2, s.at("lose") - .1, s.at("gravity") - .2, s.at("gain") - .1
    base = .06 + t * .05
    # upper half: speed
    x = W / 2 + 26 * math.sin(t * 1.6)
    a1 = smooth(t, f, f + .25)
    for i in range(7):
        u = (t * 2.2 + i * .37) % 1
        yy = 300 + i * 48
        k.line([(1080 - 1300 * u, yy), (1080 - 1300 * u + 190, yy)], k.ink, 6, .35 * a1)
    satellite(k, 285 + (x - W / 2) * .6, 330, 1.15, -6)
    k.text("FAST", 285, 455, 66, k.ink, a1)
    d = .13 * smooth(t, sl, sl + .7)
    clock(k, 760, 430, 168, base - d, k.accent2, base)
    k.tag("-7 µs a day", 335, 590, 74, k.accent2, "#FFFFFF", scale=pop(t, s.at("7") - .05), r=20)
    # lower half: weaker gravity
    a2 = smooth(t, g, g + .25)
    if a2:
        k.line([(90, 705), (990, 705)], k.dim, 4, a2)
        ox = lerp(-420, 0, out(t, g, g + .35))
        k.image(sphere("earth", 120, .2 + t * .02, ambient=.2, rim=(150, 200, 255)), 200 + ox, 1010)
        for i in range(3):                              # gravity fades with height
            yy = 1000 - i * 82
            L = 86 - i * 26
            k.arrow(395 + ox, yy - L / 2, 395 + ox, yy + L / 2, k.accent, 16 - i * 4, 1 - i * .25)
        k.text("LESS GRAVITY", 300 + ox, 770, 58, k.ink, a2)
        e = .24 * smooth(t, up, up + .7)
        clock(k, 760 - ox, 930, 168, base + e, k.accent, base)
        k.tag("+45 µs a day", 350, 1180, 74, k.accent, k.bg, scale=pop(t, s.at("45") - .05), r=20)


@scene(lambda s: [(s.at("38"), "hit", 1), (s.at("ignore"), "zap", .8)] + [(s.at("drifts") + i * .3, "tick", 1.2) for i in range(3)] + [(s.at("10"), "ding", .6)])
def gps_drift(k, t, s):
    ig, dr = s.at("ignore") - .1, s.at("drifts") - .1
    if t < ig:
        k.sky("#0B1B30", k.bg)
        n = s.at("38") - .05
        r0 = .06 + t * .05
        clock(k, W / 2, 560, 235, r0 + .2 * smooth(t, .1, n + .3), k.accent, r0)
        q = smooth(t, n - .25, n)
        k.text("+45", 340, 950, 150, k.accent, 1 - q)
        k.text("-7", 730, 950, 150, k.accent2, 1 - q)
        k.text("+38 µs", W / 2, 940, 210, k.accent, scale=pop(t, n))
        k.text("EVERY DAY", W / 2, 1110, 96, k.ink, scale=pop(t, s.at("every")))
        return
    z = lerp(1.35, .62, smooth(t, dr - .2, dr + 1.0))
    k.box(0, 0, W, H, LAND)
    k.c.save()
    k.c.translate(W / 2, 700)
    k.c.scale(z, z)
    k.c.translate(-560, -860)
    for ox in (-1100, 0, 1100):
        for oy in (-1500, 0, 1500):
            k.c.save()
            k.c.translate(ox, oy)
            k.c.clipRect(skia.Rect.MakeWH(1101, 1501))
            city(k)
            k.c.restore()
    k.c.restore()
    k.box(0, 0, W, H, k.bg, .28)
    cx, cy = W / 2, 700
    for i in range(3):
        q = out(t, dr + i * .35, dr + i * .35 + .3)
        if q > 0:
            r = 150 * (i + 1) * q
            k.circle(cx, cy, r, k.accent2, .13)
            k.ring(cx, cy, r, k.accent2, 7, .95, dash=(20, 18))
            k.tag(f"DAY {i + 1}", cx, cy + r, 44, k.accent2, "#FFFFFF", a=smooth(q, .6, 1), r=12)
    u = smooth(t, dr, dr + 1.5)
    ang = -.7 + .5 * math.sin(u * 2)
    ex, ey = cx + math.cos(ang) * 430 * u, cy + math.sin(ang) * 430 * u
    k.line([(cx, cy), (ex, ey)], k.accent2, 12, 1, dash=(4, 26))
    dot(k, cx, cy, t, s=1.1)
    k.poly([(ex, ey), (ex - 46, ey - 92), (ex + 46, ey - 92)], k.accent2)
    k.circle(ex, ey - 112, 60, k.accent2)
    k.circle(ex, ey - 112, 24, "#FFFFFF")
    k.tag("10 km OFF, EVERY DAY", W / 2, 262, 78, k.accent2, "#FFFFFF", scale=pop(t, s.at("10") - .1), r=24)


def pizza(k, x, y, s, t=0.0):
    k.c.save()
    k.c.translate(x, y)
    k.c.scale(s, s)
    k.c.rotate(8 * math.sin(t * 3))
    k.poly([(-120, -90), (120, -90), (0, 170)], "#FFC94A")
    k.line([(-118, -96), (118, -96)], "#C9792B", 46)
    for px, py, r in ((-42, -30, 26), (44, -22, 24), (2, 46, 25)):
        k.circle(px, py, r, "#D8372B")
        k.circle(px - 7, py - 7, r * .3, "#F0705F")
    for px, py in ((-8, -52), (28, 28), (-34, 22), (4, 100)):
        k.box(px, py, 18, 8, "#3DA35D", r=4)
    k.c.restore()


@scene(lambda s: [(s.at("corrects"), "ding", .8), (s.at("find"), "whoosh", .6), (s.at("pizza"), "pop", 1.3)])
def gps_end(k, t, s):
    k.sky("#17385A", k.bg)
    c, z = s.at("corrects"), s.at("pizza")
    u = smooth(t, c, z)

    def screen():
        k.c.save()
        k.c.translate(0, 60)
        city(k)
        k.line(ROUTE, "#2F7BFF", 22, .3)
        p = along(ROUTE, .02 + .9 * u)
        k.line(p, "#2F7BFF", 22)
        q = pop(t, z - .35)
        if q > 0:
            k.circle(800, 440, 118 * q, "#FFFFFF")
            k.ring(800, 440, 118 * q, k.accent2, 12)
            pizza(k, 800, 432, .56 * q, t)
        dot(k, *p[-1], t, s=1.2)
        k.c.restore()
    phone(k, screen)
    k.tag("38 µs FIXED", W / 2, 330, 84, k.accent, k.bg, scale=pop(t, c), r=24)
    k.tag("THANKS, EINSTEIN", W / 2, 1130, 78, "#05101C", k.accent, scale=pop(t, z + .3), rot=-3, r=24)
