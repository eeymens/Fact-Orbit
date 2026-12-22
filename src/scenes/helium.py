"""A detective story with a prism."""
import math

import skia

from ..kit import W, clamp, lerp, mix, out, pop, smooth, sphere
from . import scene

RAINBOW = [(400, "#5B1FB8"), (440, "#3030E8"), (490, "#18B4E8"), (530, "#27D34A"), (580, "#F5E51B"), (610, "#FF8A1A"), (650, "#F0201C"), (700, "#8E0D0D")]
HYDROGEN, SODIUM, MYSTERY = (410, 434, 486, 656), (589.0, 589.6), (587.6,)


def hue(nm):
    for (a, ca), (b, cb) in zip(RAINBOW, RAINBOW[1:]):
        if nm <= b:
            return mix(ca, cb, (nm - a) / (b - a))
    return RAINBOW[-1][1]


def strip(k, x, y, w, h, lines=(), a=1.0, full=0.0, lw=9):
    """A spectrum. full = brightness of the rainbow behind the bright lines."""
    k.box(x, y, w, h, "#050505", a, r=10)
    if full:
        cols = [skia.Color(*[int(v) for v in mix(c, c, 0)], int(255 * full * a)) for _, c in RAINBOW]
        sh = skia.GradientShader.MakeLinear([(x, 0), (x + w, 0)], cols, [(n - 400) / 300 for n, _ in RAINBOW])
        k.c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), 10, 10, skia.Paint(AntiAlias=True, Shader=sh))
    for nm in lines:
        xx = x + w * (nm - 400) / 300
        k.line([(xx, y + 6), (xx, y + h - 6)], hue(nm), lw * 2.6, .45 * a, blur=lw, cap=False)
        k.line([(xx, y + 4), (xx, y + h - 4)], mix(hue(nm), "#FFFFFF", .35), lw, a, cap=False)
    k.frame(x, y, w, h, "#4A4A4A", 4, a, r=10)


def desk(k):
    k.sky("#232323", k.bg, "#0A0A0A")
    k.glow(W / 2, 560, 760, "#7A5A20", .28)


def stamp(k, s, x, y, size, t, t0, c, rot=-8):
    q = smooth(t, t0, t0 + .12)
    if q <= 0:
        return
    sc = lerp(1.9, 1, q)
    w = k.width(s, size) + size * .7
    k.c.save()
    k.c.translate(x, y)
    k.c.rotate(rot)
    k.c.scale(sc, sc)
    k.box(-w / 2, -size * .8, w, size * 1.6, k.bg, .82 * q, r=14)
    k.frame(-w / 2, -size * .8, w, size * 1.6, c, 11, q, r=14)
    k.c.restore()
    k.text(s, x, y, size, c, q, scale=sc, rot=rot)


@scene(lambda s: [(.04, "whoosh", .6), (s.at("sun") - .05, "ding", .8), (s.at("earth"), "hit", .8)])
def hel_hook(k, t, s):
    desk(k)
    k.stars(51, 90, .5, t)
    su, e = s.at("sun"), s.at("earth")
    z = smooth(t, e - .45, e)
    x, y = lerp(W / 2, 370, z), lerp(700, 560, z)
    R = lerp(350, 235, z)
    k.glow(x, y, R * 1.9, "#FFB03C", .5)
    k.image(sphere("sun", 350, t * .03, flat=True), x, y, R * 2)
    # the magnifying glass finds it
    q = smooth(t, .1, su)
    gx, gy = lerp(W + 120, x + R * .18, q) + 14 * math.sin(t * 2), lerp(1150, y - R * .1, q) + 12 * math.cos(t * 1.6)
    gr = R * .52
    k.line([(gx + gr * .74, gy + gr * .74), (gx + gr * 1.75, gy + gr * 1.75)], "#8A5A2B", gr * .24)
    k.circle(gx, gy, gr, "#FFE9A8", .55)
    k.ring(gx, gy, gr, "#E9EDF2", gr * .13)
    k.text("He", gx, gy, gr * 1.0, k.bg, scale=pop(t, su - .1))
    k.tag("FOUND HERE FIRST", W / 2, 262, 92, k.accent, k.bg, scale=pop(t, su + .1), r=14)
    if z:
        k.image(sphere("earth", 170, .1 + t * .03, ambient=.2, rim=(150, 200, 255)), lerp(W + 260, 790, z), 1010)
        k.tag("NOT HERE YET", lerp(W + 190, k.keep("NOT HERE YET", 720, 70), z), 1190, 70, "#FFFFFF", k.bg, scale=pop(t, e), r=14)


@scene(lambda s: [(s.at("eclipse") - .1, "hit", .7), (s.at("split"), "whoosh", .9), (s.at("colors") - .1, "ding", .8)])
def hel_eclipse(k, t, s):
    e, sp, c = s.at("eclipse"), s.at("split"), s.at("colors")
    cover = smooth(t, .1, e)
    k.sky(mix("#2B4E7A", "#07070C", cover), mix("#6E93BF", k.bg, cover))
    k.stars(52, 110, .8 * cover, t)
    z = smooth(t, sp - .35, sp + .15)
    x, y, r = lerp(W / 2, 250, z), lerp(640, 440, z), lerp(260, 130, z)
    for i in range(26):                                  # corona
        a = i / 26 * math.tau + .3 * math.sin(i)
        L = r * (1.5 + .5 * math.sin(i * 2.7 + t * .8))
        k.poly([(x + math.cos(a - .1) * r, y + math.sin(a - .1) * r), (x + math.cos(a + .1) * r, y + math.sin(a + .1) * r), (x + math.cos(a) * L, y + math.sin(a) * L)], "#FFF6DC", .32 * cover, blur=10)
    k.glow(x, y, r * 2.1, "#FFE9B0", .7)
    k.circle(x, y, r, "#FFD35A")
    k.circle(x + lerp(r * 2.3, 0, cover), y - lerp(r * .6, 0, cover), r * .985, mix("#3B5F8C", "#0A0A0E", cover))
    k.tag("AUGUST 18, 1868", W / 2, 262, 92, k.accent, k.bg, scale=pop(t, s.at("1868")), r=14)
    if z > .2:
        a = smooth(z, .2, 1)
        px, py = 560, 720
        b = out(t, sp - .1, sp + .2)
        k.line([(x + 90, y + 70), (lerp(x + 90, px - 60, b), lerp(y + 70, py + 10, b))], "#FFFFFF", 20, a)
        fan = out(t, sp + .15, c)
        if fan > 0:
            for i, (nm, col) in enumerate(RAINBOW):
                y1 = 760 + i * 52
                k.poly([(px + 40, py + 10), (lerp(px + 40, 1090, fan), lerp(py + 10, y1, fan)), (lerp(px + 40, 1090, fan), lerp(py + 10, y1 + 54, fan))], col, .95)
        k.poly([(px, py - 165), (px + 160, py + 130), (px - 160, py + 130)], "#DCEBF5", .5 * a)
        k.line([(px, py - 165), (px + 160, py + 130), (px - 160, py + 130), (px, py - 165)], "#FFFFFF", 9, a)
        k.text("PRISM", px - 80, py + 195, 64, k.ink, a)


@scene(lambda s: [(s.at("element"), "tick", 1), (s.at("own"), "tick", 1), (s.at("bright") - .15, "whoosh", .9), (s.at("yellow"), "ding", .8), (s.at("nothing"), "hit", 1.1)])
def hel_lines(k, t, s):
    desk(k)
    b, n = s.at("bright") - .15, s.at("nothing")
    up = smooth(t, b - .1, b + .3)
    cards = [("HYDROGEN", HYDROGEN, s.at("element") - .25, -2.5), ("SODIUM", SODIUM, s.at("own") - .15, 2)]
    for i, (name, ln, t0, rot) in enumerate(cards):
        q = out(t, t0, t0 + .3)
        if q <= 0:
            continue
        cy = lerp(520 + i * 380, 345 + i * 270, up)
        k.c.save()
        k.c.translate(W / 2 + (1 - q) * 1100 * (1 if i else -1), cy)
        k.c.rotate(rot)
        sc = lerp(1, .76, up)
        k.c.scale(sc, sc)
        k.box(-450, -165, 900, 330, "#EFE4C8", r=16)
        k.box(-450, -165, 900, 330, "#C9B78E", .25, r=16)
        k.text(name, -410, -112, 66, k.bg, align="l")
        strip(k, -410, -58, 820, 186, ln, lw=11 if i == 0 else 6)
        k.c.restore()
    if up:
        y = lerp(1500, 930, up)
        strip(k, 80, y - 95, 920, 210, MYSTERY, lw=17)
        xx = 80 + 920 * (587.6 - 400) / 300
        p = 1 + .12 * math.sin(t * 9)
        k.ring(xx, y + 10, 92 * p, k.accent, 10, smooth(t, b + .2, b + .4))
        k.text("???", 170, y + 10, 110, k.ink)
        k.text("FROM THE SUN", W / 2, y + 185, 80, k.accent, smooth(up, .8, 1) * (1 - smooth(t, n - .1, n)))
    stamp(k, "NO MATCH", W / 2, 1140, 140, t, n, "#FF4B3E")


@scene(lambda s: [(s.at("named"), "tick", 1), (s.at("sun"), "ding", .7), (s.at("1895"), "whoosh", .8), (s.at("earth"), "pop", 1)])
def hel_name(k, t, s):
    desk(k)
    g, y95 = s.at("greek"), s.at("1895") - .55
    if t < y95:
        k.glow(W / 2, 560, 460, "#FFB03C", .5)
        k.image(sphere("sun", 210, t * .03, flat=True), W / 2, 560, 400)
        for i in range(12):
            a = i / 12 * math.tau + t * .3
            k.line([(W / 2 + math.cos(a) * 235, 560 + math.sin(a) * 235), (W / 2 + math.cos(a) * 295, 560 + math.sin(a) * 295)], k.accent, 14)
        q = smooth(t, s.at("sun") + .05, s.at("sun") + .4)
        # helios turns into helium letter by letter
        base = k.width("heli", 210)
        full = base + lerp(k.width("os", 210), k.width("um", 210), q)
        x0 = W / 2 - full / 2
        if t > s.at("named") - .1:
            k.text("heli", x0, 1020, 210, k.ink, align="l")
            k.text("os", x0 + base, 1020 - 130 * q, 210, k.accent, 1 - q, align="l")
            k.text("um", x0 + base, 1020 + 130 * (1 - q), 210, k.accent, q, align="l")
        k.text("Greek for the Sun", W / 2, 1180, 72, "#CFC6B2", smooth(t, g - .1, g + .1) * clamp(1 - q * 2.5))
        k.text("the element", W / 2, 1180, 72, "#CFC6B2", clamp(q * 2.5 - 1.5))
        return
    u = smooth(t, y95, s.at("1895") + .3)
    yr = int(lerp(1868, 1895, u))
    k.text(str(yr), W / 2, 330, 250, k.accent)
    k.line([(130, 500), (950, 500)], "#5A5A5A", 10)
    k.line([(130, 500), (130 + 820 * u, 500)], k.accent, 10)
    for x, l, c in ((130, "SUN", k.accent), (950, "EARTH", k.accent2)):
        k.circle(x, 500, 24, c if x == 130 or u > .98 else "#5A5A5A")
        k.text(l, x + (40 if x == 130 else -50), 575, 56, k.ink)
    e = pop(t, s.at("1895") + .1)                         # a sealed glass tube, glowing
    if e > 0:
        k.c.save()
        k.c.translate(W / 2, 900)
        k.c.scale(e, e)
        k.glow(0, 0, 330, "#FFB84A", .6)
        k.box(-260, -62, 520, 124, "#FFE3B0", .28, r=62)
        k.line([(-190 + i * 19, 14 * math.sin(i * 1.1 + t * 14)) for i in range(21)], "#FFCF6B", 26, .95, blur=5)
        k.frame(-260, -62, 520, 124, "#E8F1F7", 9, r=62)
        for sx in (-1, 1):
            k.box(sx * 262 - 30, -40, 60, 80, "#9AA3AD", r=10)
            k.line([(sx * 290, 0), (sx * 380, 0), (sx * 410, 90)], "#6B747E", 11)
        k.c.restore()
        k.text("He", W / 2, 1120, 170, k.ink, scale=clamp(e, 0, 1.1))


def balloon(k, x, y, s, c, sway):
    k.c.save()
    k.c.translate(x, y)
    k.c.rotate(sway * 6)
    k.c.scale(s, s)
    k.c.drawPath(k.curve([(0, 128), (sway * 30, 220), (-sway * 24, 320), (sway * 10, 430)]), k.pen("#CFCFCF", 5))
    k.c.drawPath(k.curve([(0, -130), (100, -92), (118, 10), (62, 96), (0, 126), (-62, 96), (-118, 10), (-100, -92)], True), k.fill(c))
    k.poly([(0, 116), (20, 144), (-20, 144)], c)
    k.c.drawOval(skia.Rect.MakeLTRB(-72, -88, -30, -22), k.fill("#FFFFFF", .5))
    k.c.restore()


@scene(lambda s: [(s.at("balloon"), "bubble", 1.2), (s.at("star"), "ding", .9)])
def hel_end(k, t, s):
    st = s.at("star")
    k.sky("#1E1636", "#3A2350", "#8A4A5A")
    k.stars(55, 90, .7, t)
    k.glow(W / 2, 270, 620, "#FFC45A", lerp(.35, .75, smooth(t, st - .2, st + .2)))
    k.image(sphere("sun", 190, t * .03, flat=True), W / 2, 280, 330)
    cs = ["#E63946", k.accent, "#3A86FF", "#2EC4B6", "#FF6FB5", "#FF8A1F", "#9B5DE5"]
    for i, (x, d, sc) in enumerate(((210, .1, .9), (870, .3, .85), (640, .55, 1.0), (360, .85, .95), (780, 1.3, .8), (150, 1.7, .75), (960, 2.1, .7))):
        y = 1500 - out(t, d - .9, d + 2.6) * (720 + 110 * math.sin(i * 2.3)) - 14 * t
        balloon(k, x + 22 * math.sin(t * 1.3 + i), y, sc, cs[i], math.sin(t * 1.5 + i * 1.7))
    balloon(k, W / 2, 830 + 16 * math.sin(t * 1.8), 1.75, "#FFD400", .5 * math.sin(t * 1.4))
    k.text("He", W / 2 - 4, 820 + 16 * math.sin(t * 1.8), 190, k.bg)
    k.tag("FIRST SEEN ON A STAR", W / 2, 520, 82, k.bg, k.accent, scale=pop(t, st), r=14)
