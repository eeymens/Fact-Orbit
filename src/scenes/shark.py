"""A birthday party that started in the 1700s."""
import math

import numpy as np
import skia

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .props import at, land, oval, person


def deep(k, t, light=.5):
    k.sky(mix("#062630", "#1D6F82", light), "#0A3A47", "#03141B")
    for i in range(4):
        x = 160 + i * 270 + 30 * math.sin(t * .4 + i)
        k.poly([(x - 30, -20), (x + 40, -20), (x + 330, H), (x - 230, H)], "#BFF3EE", .045)
    for x, y, r in np.random.default_rng(20).random((60, 3)):
        k.circle((x * W + 20 * math.sin(t * .5 + y * 9)) % W, (y * 1400 - t * 18 * (1 + r)) % 1400, 2 + 3 * r, "#CFF5F0", .35)


def shark(k, x, y, s, t=0.0, face=1, hat=False, sleepy=True, old=True):
    """Greenland shark: a grey tube with tiny fins. Nose to the left when face is 1."""
    with at(k, x, y, s * face, 3 * math.sin(t * 1.2), s):
        w = math.sin(t * 2.2)
        k.poly([(330, -20), (480 + 14 * w, -170), (520 + 14 * w, -160), (450, 0), (505 + 14 * w, 120), (470 + 14 * w, 130), (330, 30)], "#4F6166")
        k.poly([(20, -118), (110, -190), (130, -106)], "#4F6166")
        k.poly([(230, -72), (290, -120), (300, -54)], "#4F6166")
        k.c.drawPath(k.curve([(-460, 6), (-420, -72), (-260, -128), (0, -142), (240, -86), (390, -22), (390, 26), (220, 88), (-60, 134), (-300, 112), (-430, 62)], True), k.fill("#6E8388"))
        k.c.drawPath(k.curve([(-430, 50), (-300, 74), (-60, 88), (240, 52), (220, 88), (-60, 134), (-300, 112)], True), k.fill("#93A6A9"))
        k.poly([(-160, 84), (-60, 210), (-10, 200), (-60, 84)], "#5B6E73")
        for i in range(5):
            k.line([(-215 + i * 22, -40), (-222 + i * 22, 30)], "#50636A", 6)
        if old:
            for a, b in ((60, -70), (120, -30), (-20, -90), (190, -44), (40, 10), (150, 30)):
                k.line([(a, b), (a + 26, b + 7)], "#8FA3A7", 5, .7)
        k.circle(-352, -30, 21, "#E9F4F2")
        k.circle(-356, -28, 12, "#13242A")
        if sleepy:
            k.c.drawArc(skia.Rect.MakeLTRB(-375, -53, -329, -7), 180, 180, True, k.fill("#5E7278"))
        k.arc(-392, 34, 40, 20, 110, "#3E5055", 7)
        if hat:
            k.poly([(-330, -112), (-222, -128), (-300, -262)], k.accent2)
            k.line([(-318, -160), (-244, -168)], "#FFFFFF", 12)
            k.circle(-300, -264, 20, "#FFFFFF")


@scene(lambda s: [(s.at("shark"), "bubble", .8), (s.at("older") - .1, "pop", 1), (s.at("states") - .1, "ding", .9)])
def shark_hook(k, t, s):
    deep(k, t, .8)
    o, u = s.at("older") - .1, s.at("states") - .15
    shark(k, lerp(900, 560, out(t, 0, 1.2)), 640, 1.0, t, hat=t > o)
    # two bars on one ruler: 272+ years against 250
    x0, px = 90, 3.05
    if t > o:
        q = out(t, o, o + .5)
        k.box(x0, 930, max(1, 272 * px * q), 118, k.accent, r=16)
        k.text("SHARK: 272+", x0 + 34, 990, 70, k.bg, smooth(q, .6, 1), align="l", fit=640)
    if t > u:
        q = out(t, u, u + .4)
        k.box(x0, 1080, max(1, 250 * px * q), 118, k.accent2, r=16)
        k.text("USA: 250", x0 + 34, 1140, 70, k.bg, smooth(q, .6, 1), align="l", fit=600)


def cake(k, x, y, s, t):
    with at(k, x, y, s):
        k.box(-240, -10, 480, 150, "#F2E2C4", r=18)
        k.box(-190, -140, 380, 140, "#F6B8C4", r=18)
        for i in range(12):
            k.circle(-220 + i * 40, 0, 22, "#FFFFFF")
        rng = np.random.default_rng(3)
        for i in range(24):                               # rather a lot of candles
            cx = -174 + i * 15
            h = 60 + 20 * (i % 3)
            k.box(cx - 4, -140 - h, 8, h, ("#7CF5D3", "#F2A65A", "#FFFFFF")[i % 3])
            f = 1 + .25 * math.sin(t * 17 + rng.uniform(0, 9))
            oval(k, cx, -152 - h, 8, 15 * f, "#FFD23F")


@scene(lambda s: [(s.at("greenland"), "pop", .8), (s.at("392") - .4, "whoosh", .7), (s.at("392"), "hit", 1), (s.at("272"), "ding", .8)])
def shark_age(k, t, s):
    deep(k, t, .6)
    a, b = s.at("392") - .5, s.at("272") - .1
    shark(k, 560, 470, .86, t, hat=True)
    cake(k, 270, 1090, .9, t)
    if t > a:
        n = int(392 * out(t, a, s.at("392") + .1))
        k.text(f"{n}", 760, 850, 250, k.accent, scale=pop(t, a), stroke=22, stroke_c=k.bg)
        k.text("YEARS OLD", 760, 1000, 70, k.ink, clamp(pop(t, a)), fit=480)
    k.tag("AT LEAST 272", 780, 1115, 56, k.accent2, k.bg, scale=pop(t, b), r=16)


@scene(lambda s: [(s.at("eye") - .1, "whoosh", .9), (s.at("proteins"), "pop", .9), (s.at("birth"), "ding", .7), (s.at("carbon") - .1, "tick", 1.4)])
def shark_eye(k, t, s):
    deep(k, t, .35)
    e, p, b, n, c = (s.at(w) - .15 for w in ("eye", "proteins", "birth", "never", "carbon"))
    z = smooth(t, e - .1, e + .4)
    if z < 1:
        shark(k, lerp(560, 1450, z), lerp(700, 860, z), lerp(1, 3.2, z), t)
        k.text("?", 850, 380, 230, k.accent, 1 - z, scale=pop(t, .3))
    if z > .5:
        a = smooth(z, .5, 1)
        x, y = W / 2, 690
        k.circle(x, y, 400 * a, "#D9EAE6")
        k.circle(x, y, 300 * a, "#3F6F6A")
        for i in range(48):
            an = i / 48 * math.tau
            k.line([(x + math.cos(an) * 215 * a, y + math.sin(an) * 215 * a), (x + math.cos(an) * 290 * a, y + math.sin(an) * 290 * a)], "#6FB3A6", 6, .7)
        k.circle(x, y, 205 * a, "#081418")
        for i, r in enumerate((185, 150, 115)):           # layers added over a lifetime
            k.ring(x, y, r * a, "#8FD8C8", 7, .25 + .5 * smooth(t, p, p + .3))
        g = pop(t, p)
        k.glow(x, y, 230 * g, k.accent2, .8)
        k.circle(x, y, 74 * g, k.accent2)
        k.tag("BORN HERE", x, y - 250, 74, k.accent2, k.bg, scale=pop(t, b) * (1 - smooth(t, c - .1, c + .05)), r=16)
        if t > c:                                         # carbon atoms being counted
            for i in range(8):
                q = pop(t, c + i * .07)
                an = i / 8 * math.tau + t * .8
                X, Y = x + math.cos(an) * 330, y + math.sin(an) * 330
                k.circle(X, Y, 48 * q, "#1C2B30")
                k.ring(X, Y, 48 * q, k.accent, 6)
                k.text("C", X, Y, 56, k.accent, scale=q)
        k.text("EYE", 140, 300, 90, k.ink, a, align="l")


@scene(lambda s: [(s.at("slowly"), "tick", 1), (s.at("centimeter"), "pop", .9), (s.at("3") - .1, "whoosh", .5)])
def shark_slow(k, t, s):
    deep(k, t, .6)
    c, v = s.at("grows") - .1, s.at("swims") - .1
    if t < v:
        shark(k, 560, 640, 1.0, t * .6)
        if t > c:
            q = pop(t, c)
            k.box(110, 890, 860, 130, k.accent2, r=14)
            for i in range(21):
                k.line([(140 + i * 40, 892), (140 + i * 40, 892 + (70 if i % 5 == 0 else 40))], k.bg, 6, cap=False)
            k.box(140, 868, 40, 22, "#FFFFFF", clamp(q))
            k.tag("UNDER 1 cm A YEAR", W / 2, 1130, 84, k.accent, k.bg, scale=q, r=16)
        k.text("z", 220, 420 - 20 * ((t * .8) % 1), 90, k.ink, own=True, a=.8 * (1 - (t * .8) % 1))
        k.text("Z", 160, 340 - 20 * ((t * .8 + .5) % 1), 120, k.ink, own=True, a=.8 * (1 - (t * .8 + .5) % 1))
        return
    u = (t - v) / max(.1, s.d - v)                        # overtaken by someone out for a walk
    k.line([(0, 1010), (W, 1010)], "#2C5964", 10)
    shark(k, lerp(640, 560, u), 520, .8, t * .6)
    person(k, lerp(980, 90, u), 1010, .95, shirt=k.accent2, step=t * 8, arms=(35 * math.sin(t * 8), -35 * math.sin(t * 8)))
    k.tag("UNDER 3 km/h", W / 2, 1150, 104, k.accent, k.bg, scale=pop(t, v), r=16)


@scene(lambda s: [(s.at("150") - .1, "hit", .9), (s.at("aunt"), "bubble", .9), (s.at("time") - .1, "ding", .9)])
def shark_end(k, t, s):
    deep(k, t, .7)
    a, b, e = s.at("150") - .15, s.at("aunt") - .15, s.at("time") - .15
    shark(k, 580, 560, .95, t, hat=False)
    if t < b:
        k.tag("150?!", 380, 285, 170, k.accent, k.bg, scale=pop(t, a), rot=-5, r=22)
    for i in range(3):                                    # pups, some day
        q = pop(t, a + .3 + i * .15)
        if q > 0 and t < b:
            shark(k, 330 + i * 230, 960 + 40 * (i % 2), .27 * q, t * 1.8 + i, old=False, sleepy=False)
    if t > b:
        person(k, 250, 1250, 1.15, shirt="#C95D8A", hair="#D9D9DF", arms=(20, 120 + 8 * math.sin(t * 6)))
        q = pop(t, b)
        with at(k, 640, 900, q):
            k.box(-230, -80, 460, 160, "#FFFFFF", r=60)
            k.poly([(-200, 40), (-120, 70), (-250, 130)], "#FFFFFF")
            for i in range(3):
                k.circle(-90 + i * 90, 0, 22, "#2B4A52")
        k.tag("NO RUSH", 640, 1130, 120, k.accent, k.bg, scale=pop(t, e), r=20)
