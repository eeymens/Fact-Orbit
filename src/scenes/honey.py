"""Three locks on a jar of honey."""
import math

import numpy as np

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .props import at, check, oval, oval_ring

GOLD, DEEP = "#FFB400", "#D97B00"


def jar(k, x, y, s, t=0.0, lid=1.0, level=1.0, c=GOLD, label=None):
    """Glass jar standing on y, 440 wide and 560 tall. lid: 1 closed, 0 lifted off."""
    with at(k, x, y, s):
        k.box(-210, -520, 420, 520, "#FFFFFF", .20, r=70)
        top = -30 - 430 * level
        k.box(-188, top, 376, -top - 22, c, r=52)
        k.box(-188, top, 376, min(60, -top - 22), mix(c, "#FFFFFF", .25), r=30)
        for i in range(6):
            yy = -60 - ((t * 26 + i * 80) % max(60, 400 * level))
            k.circle(-120 + (i * 97) % 250, yy, 7 + i % 3 * 4, "#FFFFFF", .35)
        k.box(-150, -470, 34, 390, "#FFFFFF", .35, r=17)
        k.frame(-210, -520, 420, 520, "#FFF7E0", 9, .85, r=70)
        with at(k, 0, -520 - 190 * (1 - lid), 1, 16 * (1 - lid)):
            k.box(-190, -74, 380, 84, "#8A4B1C", r=16)
            k.box(-190, -74, 380, 24, "#B8692C", r=12)
        if label:
            k.box(-140, -330, 280, 170, "#FFF6DC", r=14)
            k.text(label, 0, -245, 72, "#3B1D04", fit=240)


def germ(k, x, y, s, t, c="#7ACB5A", sad=0.0, dry=0.0):
    with at(k, x, y, s, 8 * math.sin(t * 4 + x)):
        c = mix(c, "#9A8F78", max(dry, sad * .5))
        n = 9
        R = [62 * (1 - .32 * dry) + 6 * math.sin(t * 6 + i * 2) * (1 - dry) - (14 * dry if i % 2 else 0) for i in range(n)]
        pts = [(math.cos(i / n * math.tau) * R[i], math.sin(i / n * math.tau) * R[i]) for i in range(n)]
        for i in range(n):
            k.line([pts[i], (pts[i][0] * 1.32, pts[i][1] * 1.32)], c, 9)
        k.c.drawPath(k.curve(pts, True), k.fill(c))
        for d in (-1, 1):
            if sad > .5 or dry > .5:
                k.line([(d * 21 - 9, -14), (d * 21 + 9, 2)], "#20300F", 6)
                k.line([(d * 21 + 9, -14), (d * 21 - 9, 2)], "#20300F", 6)
            else:
                k.circle(d * 21, -7, 13, "#FFFFFF")
                k.circle(d * 21, -5, 7, "#20300F")
        k.arc(0, 32 if sad > .5 or dry > .5 else 14, 17, 200 if sad > .5 or dry > .5 else 20, 140, "#20300F", 6)


def warm(k):
    k.sky("#5A2E08", k.bg, "#1F0E02")
    k.glow(W / 2, 700, 720, "#FFB400", .22)


def badge(k, n, t, t0):
    q = pop(t, t0)
    if q > 0:
        with at(k, 165, 290, q):
            k.circle(0, 0, 92, k.accent)
            k.text(n, 0, 4, 130, k.bg)


@scene(lambda s: [(.05, "whoosh", .6), (s.at("honey") - .1, "pop", 1), (s.at("thousands") - .1, "tick", 1.2), (s.at("good") - .05, "ding", 1)])
def hon_hook(k, t, s):
    h, th, g = s.at("honey") - .15, s.at("thousands") - .1, s.at("good") - .1
    k.sky("#E8A33D", "#F3C770", "#D8973C", stops=[0, .45, .7])
    k.circle(840, 330, 88, "#FFF1BF")
    k.poly([(40, 950), (400, 430), (760, 950)], "#C98A35")
    k.poly([(400, 430), (760, 950), (520, 950)], "#A86E25")
    k.poly([(620, 950), (860, 610), (1130, 950)], "#C08030")
    k.poly([(860, 610), (1130, 950), (950, 950)], "#9D6420")
    k.box(0, 940, W, H, "#B87B30")
    k.c.drawPath(k.curve([(250, 1230), (330, 1090), (540, 1060), (760, 1090), (830, 1230)]), k.fill("#7C4C18"))
    u = out(t, h - .3, h + .3)
    jar(k, W / 2, lerp(1500, 1190, u), .98, t)
    k.box(0, 1200, W, H, "#A86C28")
    if t > th:
        with at(k, 790, 300, pop(t, th), 5):
            k.box(-250, -105, 500, 210, "#FFF6DC", r=16)
            k.text("BEST BEFORE:", 0, -48, 58, "#3B1D04", fit=440)
            k.text("NEVER", 0, 38, 100, "#C8372D", scale=pop(t, g), fit=440)


@scene(lambda s: [(s.at("first") - .1, "pop", 1), (s.at("water") - .1, "tick", 1), (s.at("lands"), "bubble", 1), (s.at("dries") - .1, "hit", .8)])
def hon_dry(k, t, s):
    warm(k)
    f, w, l, d = (s.at(x) - .1 for x in ("first", "water", "lands", "dries"))
    k.box(0, 800, W, H, GOLD)
    k.c.drawPath(k.curve([(-40, 815), (200, 790), (480, 815), (760, 788), (1120, 812), (1120, 860), (-40, 860)], True), k.fill("#FFD15C"))
    dry = smooth(t, d - .1, d + .4)
    land = smooth(t, l - .1, l + .25)
    y = lerp(500, 865, land * land)
    if t < l:
        y += 16 * math.sin(t * 5)
    germ(k, W / 2, y, 1.9, t, dry=dry)
    if t > l + .15:                                       # its water gets pulled out
        for i in range(12):
            u = ((t - l) * .9 + i / 12) % 1
            a = i / 12 * math.tau
            r = lerp(110, 330, u)
            x_, y_ = W / 2 + math.cos(a) * r, 865 + math.sin(a) * r * .75
            k.c.drawPath(k.curve([(x_, y_ - 26), (x_ + 14, y_ + 4), (x_, y_ + 18), (x_ - 14, y_ + 4)], True), k.fill("#3E8FD0", math.sin(u * math.pi) * (1 - dry * .6)))
    badge(k, "1", t, f)
    k.tag("TOO DRY", 640, 290, 108, k.accent2, k.bg, scale=pop(t, d), r=22)


@scene(lambda s: [(s.at("second"), "pop", 1), (s.at("acidic") - .1, "zap", .7), (s.at("handle") - .1, "hit", .8)])
def hon_acid(k, t, s):
    warm(k)
    a, h = s.at("acidic") - .1, s.at("handle") - .15
    badge(k, "2", t, .05)
    cols = ["#E8352B", "#F0602A", "#F79A2A", "#FBC92F", "#F4EA3D", "#B9DB3F", "#74C74B", "#3FB36B", "#2E9CA8", "#2F74C4", "#3C4FB4", "#5237A0", "#5A2A86", "#4A1F6B"]
    for i, c in enumerate(cols):                           # pH 1 to 14
        q = out(t, i * .03, .25 + i * .03)
        k.box(75 + i * 67, 560 - 110 * q, 60, 150 * q + 1, c, r=12)
        k.text(str(i + 1), 105 + i * 67, 650, 40, k.ink, q)
    if t > a:
        q = pop(t, a)
        x = 75 + 67 * 2.75 + 30                            # honey sits between 3 and 4.5
        k.frame(75 + 67 * 2 - 8, 432, 67 * 2 + 10, 184, "#FFFFFF", 11, clamp(q), r=20)
        k.poly([(x - 30, 400), (x + 30, 400), (x, 426)], "#FFFFFF", clamp(q))
        k.tag("HONEY", x + 10, 345 + 0, 0.1, k.accent, k.bg, scale=0)
    k.tag("TOO SOUR", 640, 290, 108, k.accent2, k.bg, scale=pop(t, a), r=22)
    k.box(0, 1090, W, H, GOLD)
    k.box(0, 1090, W, 26, "#FFD15C")
    for i in range(4):
        sad = smooth(t, h + i * .08, h + .1 + i * .08)
        germ(k, 170 + i * 250, 930 + 170 * sad * sad + 12 * math.sin(t * 5 + i), 1.25, t, ("#7ACB5A", "#C77BD6", "#5AC8C0", "#E8896B")[i], sad=sad)


def bee(k, x, y, s, t, face=1):
    with at(k, x, y, s * face, 6 * math.sin(t * 5), s):
        for d in (0, 1):
            with at(k, -10 + d * 46, -70, 1, -24 + d * 38 + 16 * math.sin(t * 60 + d)):
                oval(k, 0, -66, 36, 78, "#DFF4FF", .75)
        oval(k, 0, 0, 132, 82, "#FFC928")
        k.c.save()
        k.c.clipPath(_oval_path(0, 0, 132, 82), doAntiAlias=True)
        for i in range(3):
            k.box(-30 + i * 58 - 42, -90, 30, 180, "#2A1A08")
        k.c.restore()
        k.poly([(128, -14), (172, 0), (128, 14)], "#2A1A08")
        k.circle(-118, -14, 58, "#2A1A08")
        k.circle(-134, -26, 17, "#FFFFFF")
        k.circle(-137, -24, 9, "#2A1A08")
        k.line([(-130, -64), (-168, -118)], "#2A1A08", 8)
        k.line([(-104, -68), (-116, -128)], "#2A1A08", 8)


def _oval_path(x, y, rx, ry):
    import skia
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry))
    return p


@scene(lambda s: [(s.at("third"), "pop", 1), (s.at("bees") - .1, "zap", .4), (s.at("hydrogen") - .1, "bubble", 1), (s.at("wounds") - .1, "ding", .9)])
def hon_bee(k, t, s):
    warm(k)
    b, h, w = s.at("bees") - .2, s.at("hydrogen") - .15, s.at("wounds") - .3
    z = smooth(t, w, w + .3)
    badge(k, "3", t, .05)
    if z < 1:
        u = out(t, b, b + .6)
        jar(k, 380, 1230 + 700 * z, 1.05, t, lid=0, level=.8)
        bee(k, lerp(1300, 720, u) + 18 * math.sin(t * 3), lerp(420, 520, u) + 14 * math.cos(t * 4) - 700 * z, 1.15, t)
        if t > b + .5:
            for i in range(4):                            # enzyme drops into the nectar
                v = ((t - b) * 1.1 + i / 4) % 1
                k.circle(lerp(600, 420, v), lerp(560, 850, v * v), 13, "#FF8FB1", (1 - z) * math.sin(v * math.pi) + .1)
    if t > h:                                             # H2O2, drawn to be recognised
        q = pop(t, h) * (1 - z)
        with at(k, 820, 960, q, -14):
            k.line([(-72, 0), (72, 0)], "#FFFFFF", 22)
            k.line([(-72, 0), (-140, -84)], "#FFFFFF", 18)
            k.line([(72, 0), (140, 84)], "#FFFFFF", 18)
            for x in (-72, 72):
                k.circle(x, 0, 62, "#E5483A")
                k.text("O", x, 2, 70, "#FFFFFF")
            for x, y in ((-140, -84), (140, 84)):
                k.circle(x, y, 42, "#FFFFFF")
                k.text("H", x, y, 50, "#3B1D04")
        k.tag("PEROXIDE", 640, 290, 104, k.accent2, k.bg, scale=pop(t, h), r=22)
    if z > 0:
        with at(k, 540, 830, z, -10):                      # an arm, a wound, a dab of honey
            k.box(-620, -120, 1240, 240, "#D9A27A", r=110)
            k.box(-620, 60, 1240, 60, "#C28A62", .6, r=30)
            k.line([(-70, -20), (70, 14)], "#B23A2C", 24)
            g = pop(t, w + .35)
            k.c.drawPath(k.curve([(-140 * g, -10), (-60 * g, -80 * g), (80 * g, -70 * g), (150 * g, 10), (70 * g, 74 * g), (-90 * g, 66 * g)], True), k.fill(GOLD, .88))
            oval(k, -30 * g, -34 * g, 40 * g, 15 * g, "#FFFFFF", .5)


@scene(lambda s: [(s.at("rule"), "tick", 1), (s.at("lid") - .05, "hit", 1), (s.at("water") - .1, "bubble", 1), (s.at("gone") - .1, "hit", .8)])
def hon_lid(k, t, s):
    warm(k)
    l, w, g = s.at("lid") - .1, s.at("let") - .05, s.at("gone") - .15
    k.box(0, 1190, W, H, "#5C3208")
    op = smooth(t, w, w + .3)
    lid = (out(t, l - .35, l) if t < w else 1 - op)
    bad = smooth(t, g - .1, g + .3)
    jar(k, W / 2, 1195, 1.28, t, lid=lid, c=mix(GOLD, "#8E8A4A", bad))
    if op:
        for i in range(9):
            v = ((t - w) * 1.4 + i / 9) % 1
            x, y = 540 + 90 * math.sin(i * 2.4), lerp(230, 640, v * v)
            k.c.drawPath(k.curve([(x, y - 32), (x + 17, y + 5), (x, y + 22), (x - 17, y + 5)], True), k.fill("#58B4F0", op))
    if bad:
        for i in range(3):
            germ(k, 400 + i * 140, 930 + 60 * (i % 2), .95 * pop(t, g + i * .08), t, ("#7ACB5A", "#C77BD6", "#5AC8C0")[i])
    if t < w:
        k.tag("LID ON", W / 2, 285, 124, k.accent, k.bg, scale=pop(t, l), r=22)
    else:
        k.tag("+ WATER", 850, 330, 84, "#58B4F0", k.bg, scale=pop(t, w + .1), r=20)
