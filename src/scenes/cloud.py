"""How a cloud can weigh 500 tons and still float."""
import math

import skia

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene

PUFFS = [(-190, 20, 105), (-90, -50, 135), (40, -80, 150), (165, -20, 118), (235, 35, 80), (-250, 50, 70), (0, 30, 130)]


def cloud(k, x, y, s, t=0.0, face=0.0, a=1.0):
    k.c.saveLayerAlpha(None, int(255 * clamp(a)))
    k.c.save()
    k.c.translate(x, y)
    k.c.scale(s, s)
    for dy, c in ((18, "#A9C7E8"), (0, "#FFFFFF")):
        for i, (px, py, r) in enumerate(PUFFS):
            k.circle(px, py + dy + 5 * math.sin(t * 1.3 + i), r, c)
        k.box(-300, 30 + dy, 600, 88, c, r=44)
    if face:
        blink = .12 if (t % 3.1) < .12 else 1
        for sx in (-1, 1):
            k.c.save()
            k.c.translate(sx * 62 + 10, 5)
            k.c.scale(1, blink)
            k.circle(0, 0, 15, "#1B3A5C", face)
            k.c.restore()
            k.circle(sx * 108 + 10, 38, 20, "#FFB3A7", .7 * face)
        k.arc(10, 28, 26, 20, 140, "#1B3A5C", 8, face)
    k.c.restore()
    k.c.restore()


def sky(k, t):
    k.sky("#2F7FC8", "#6DB4EE", "#CDE9FB", stops=[0, .55, 1])
    for i in range(3):
        x = (200 + i * 520 + t * (14 + i * 6)) % (W + 700) - 350
        cloud(k, x, 190 + i * 160, .3 + .08 * i, t, a=.35)
    k.poly([(-10, 1240)] + [(x, 1215 + 30 * math.sin(x * .005 + 1)) for x in range(0, W + 40, 40)] + [(W + 10, H), (-10, H)], "#2D7D5A")
    k.poly([(-10, 1330)] + [(x, 1310 + 24 * math.sin(x * .007 + 3)) for x in range(0, W + 40, 40)] + [(W + 10, H), (-10, H)], "#1F6248")


@scene(lambda s: [(.05, "whoosh", .7), (.35, "hit", 1), (s.at("500000"), "tick", 1), (s.at("kilograms"), "ding", .6)])
def cloud_hook(k, t, s):
    sky(k, t)
    # A bathroom scale big enough for weather.
    drop = out(t, 0, .35)
    squash = 1 + .1 * math.sin(max(0, t - .35) * 18) * math.exp(-max(0, t - .35) * 5) * (t > .35)
    k.box(170, 850, 740, 250, "#23364D", r=44)
    k.box(200, 836, 680, 60, "#E8EEF5", r=26)
    k.c.save()
    k.c.translate(W / 2, 822)
    k.c.scale(2 - squash, squash)
    k.c.translate(-W / 2, -822)
    cloud(k, W / 2 - 5, lerp(560, 708, drop), 1.12, t, 1)
    k.c.restore()
    k.box(300, 925, 480, 140, "#0E1B2A", r=22)
    v = 500000 * smooth(t, .4, s.at("kilograms"))
    k.text(f"{int(v / 1000):,},000" if v >= 1000 else "0", W / 2 - 40, 995, 88, k.accent, f="SpaceMono-Bold", fit=350)
    k.text("kg", 728, 1002, 46, k.accent, f="SpaceMono-Bold")
    k.tag("500 TONS", W / 2, 280, 112, k.accent, k.bg, scale=pop(t, s.at("kilograms")), rot=-3, r=28)


def _iso(x, y, z, cx, cy, u):
    return cx + (x - y) * u * .866, cy + (x + y) * u * .5 - z * u


def cube(k, cx, cy, u, c, a=1.0, fill=.3, w=7):
    """Isometric cube of edge u centred on (cx, cy)."""
    P = lambda x, y, z: _iso(x - .5, y - .5, z - .5, cx, cy, u)
    k.poly([P(0, 0, 1), P(1, 0, 1), P(1, 1, 1), P(0, 1, 1)], mix(c, "#FFF", .35), a * fill)
    k.poly([P(0, 1, 1), P(1, 1, 1), P(1, 1, 0), P(0, 1, 0)], c, a * fill)
    k.poly([P(1, 0, 1), P(1, 1, 1), P(1, 1, 0), P(1, 0, 0)], mix(c, "#000", .18), a * fill)
    for e in ((P(0, 0, 1), P(1, 0, 1), P(1, 1, 1), P(0, 1, 1), P(0, 0, 1)), (P(0, 1, 1), P(0, 1, 0), P(1, 1, 0), P(1, 0, 0), P(1, 0, 1)), (P(1, 1, 1), P(1, 1, 0))):
        k.line(e, "#FFFFFF", w, a)
    return P


@scene(lambda s: [(.1, "pop", .8), (s.at("side"), "tick", 1), (s.at("each") - .1, "whoosh", .8), (s.at("half"), "bubble", 1)])
def cloud_cube(k, t, s):
    sky(k, t)
    z = smooth(t, s.at("each") - .25, s.at("each") + .35)
    if z < 1:
        q = pop(t, .05)
        cx, cy, u = W / 2, 700, 400 * q * (1 + z * 2.5)
        k.c.save()
        cloud(k, cx, cy + 20, .95 * q * (1 + z * 2.5), t, a=.95 * (1 - z))
        k.c.restore()
        P = cube(k, cx, cy, u, "#CFE6FA", 1 - z, .3)
        a = smooth(t, s.at("one"), s.at("one") + .3) * (1 - z)
        for p0, p1 in ((P(0, 1, 0), P(1, 1, 0)), (P(1, 1, 0), P(1, 0, 0)), (P(1, 0, 0), P(1, 0, 1))):
            k.tag("1 km", (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 48, k.accent, k.bg, a=a)
        k.box(cx - 17, cy - 12, 34, 34, k.accent2, z * (1 - z) * 4)
    if z > 0:
        cx, cy = W / 2, 690
        cube(k, cx, cy, 420 * z, "#BFE0FA", z, .5)
        k.tag("1 cubic meter", cx, 1120, 62, k.bg, k.ink, a=z)
        d = pop(t, s.at("half") - .15)
        r = 46 * d * (1 + .05 * math.sin(t * 6))
        k.glow(cx, cy, 200 * d, "#2F9BFF", .5)
        k.c.drawPath(k.curve([(cx, cy - r * 1.7), (cx + r * .6, cy - r * .6), (cx + r, cy + r * .25), (cx, cy + r * 1.05), (cx - r, cy + r * .25), (cx - r * .6, cy - r * .6)], True), k.fill("#1E7FE0"))
        k.circle(cx - r * .35, cy + r * .2, r * .2, "#FFFFFF", .8)
        k.tag("0.5 g", cx + 210, cy - 40, 78, k.accent, k.bg, scale=d)


@scene(lambda s: [*[(s.at("billion") + i * .09, "tick", .6) for i in range(8)], (s.at("500"), "hit", 1)])
def cloud_sum(k, t, s):
    k.sky("#0E3157", "#1C5B98")
    b, r = s.at("billion"), s.at("500")
    # one cube, then ten, then too many to draw
    n = int(lerp(1, 20, smooth(t, .1, b + .8)))
    u = lerp(300, 30, smooth(t, .1, b + .8))
    for gz in range(min(n, 9)):
        for gx in range(min(n, 17)):
            for gy in (0,):
                x = W / 2 + (gx - (min(n, 17) - 1) / 2) * u * 1.85
                y = 520 + (gz - (min(n, 9) - 1) / 2) * u * 2.05
                if u > 60:
                    cube(k, x, y, u, "#9CCBF5", .95, .4, 5)
                else:
                    k.box(x - u * .7, y - u * .7, u * 1.4, u * 1.4, mix("#9CCBF5", "#FFFFFF", .3 + .3 * math.sin(gx * 2.1 + gz * 3.7 + t * 3)), .85, r=6)
    k.tag("× 1,000,000,000", W / 2, 520, 82, k.bg, k.ink, scale=pop(t, b), r=20)
    k.text("0.5 g × 1,000,000,000", W / 2, 965, 66, k.ink, smooth(t, s.at("half") - .1, s.at("half") + .2), fit=900)
    q = pop(t, r)
    k.text("= 500 TONS", W / 2, 1110, 140, k.accent, clamp(q), scale=max(.01, q), fit=940)


@scene(lambda s: [(s.at("fall"), "pop", .7), (s.at("more"), "hit", .9), (s.at("oil"), "bubble", 1), (s.at("oil") + .3, "bubble", .8)])
def cloud_float(k, t, s):
    sky(k, t)
    o = smooth(t, s.at("like") - .3, s.at("like") + .15)
    m = s.at("more")
    if o < 1:
        a = 1 - o
        tilt = 13 * smooth(t, m - .5, m + .25) + math.sin(t * 5) * 1.2 * math.exp(-max(0, t - m - .2) * 2)
        k.c.saveLayerAlpha(None, int(255 * a))
        k.poly([(W / 2, 560), (W / 2 + 74, 1190), (W / 2 - 74, 1190)], "#23364D")
        k.c.save()
        k.c.translate(W / 2, 560)
        k.c.rotate(tilt)
        k.line([(-330, 0), (330, 0)], "#23364D", 26)
        k.c.restore()
        an = math.radians(tilt)
        for sx, name, c in ((-1, "CLOUD", "#FFFFFF"), (1, "DRY AIR", "#8EC5F2")):
            x, y = W / 2 + sx * 330 * math.cos(an), 560 + sx * 330 * math.sin(an)
            k.line([(x, y), (x - 110, y + 210)], "#23364D", 7)
            k.line([(x, y), (x + 110, y + 210)], "#23364D", 7)
            cube(k, x, y + 118, 125, c, 1, .85, 5)
            k.box(x - 135, y + 206, 270, 26, "#23364D", r=13)
            k.tag(name, x, y + 292, 50, k.accent if sx < 0 else k.accent2, k.bg if sx < 0 else k.ink)
        k.c.restore()
        k.text("SAME SIZE", W / 2, 300, 96, k.ink, smooth(t, s.at("same") - .1, s.at("same") + .15), stroke=22, stroke_c=k.bg)
    if o > 0:                                            # a glass: oil sits on water
        k.c.saveLayerAlpha(None, int(255 * o))
        gx, gy, gw, gh = 320, 420, 440, 700
        wob = lambda x: 9 * math.sin(x * .02 + t * 4)
        k.box(gx, gy + 330, gw, gh - 330, "#2F8FE0", r=20)
        k.poly([(gx, gy + 340 + wob(0))] + [(gx + x, gy + 330 + wob(x)) for x in range(0, gw + 1, 20)] + [(gx + gw, gy + 150)] + [(gx + x, gy + 150 + wob(x + 90) * .7) for x in range(gw, -1, -20)], "#FFC93C")
        k.frame(gx - 10, gy, gw + 20, gh + 10, "#FFFFFF", 14, .95, r=30)
        k.tag("OIL", W / 2, gy + 235, 72, k.bg, k.accent, scale=pop(t, s.at("oil")))
        k.tag("WATER", W / 2, gy + 530, 72, k.bg, k.ink, scale=pop(t, s.at("water")))
        cloud(k, W / 2, gy + 60, .5, t, 1)
        k.c.restore()


@scene(lambda s: [(s.at("nothing"), "pop", .8)])
def cloud_end(k, t, s):
    sky(k, t)
    y = 640 + 16 * math.sin(t * 1.7)
    k.poly([(310, y + 130), (790, y + 130), (860, 1230), (240, 1230)], "#0B2A48", .16)
    cloud(k, W / 2, y, 1.35, t, 1)
    x = 540
    k.circle(x, 1096, 27, "#2B1B17")                     # someone who has just done the maths
    k.line([(x, 1125), (x, 1188)], "#E4572E", 34)
    k.line([(x - 10, 1200), (x - 16, 1250)], "#22303F", 15)
    k.line([(x + 10, 1200), (x + 16, 1250)], "#22303F", 15)
    k.line([(x + 14, 1140), (x + 62, 1108), (x + 62, 1000)], "#2B1B17", 9)
    k.c.drawArc(skia.Rect.MakeLTRB(x - 64, 930, x + 188, 1100), 180, 180, True, k.fill("#FFD23F"))
    k.tag("500 TONS", W / 2, 262, 104, k.accent, k.bg, scale=pop(t, .1), rot=-3, r=28)
