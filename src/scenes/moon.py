"""A very slow goodbye, measured with lasers."""
import math

import numpy as np

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .props import at, earth, moon_image, oval, oval_ring


def night(k, t, seed=181):
    k.sky("#080A14", k.bg, "#1C2036")
    k.stars(seed, 130, .8, t)


def moon(k, x, y, r, a=1.0):
    k.glow(x, y, r * 1.7, "#CFD6EA", .22 * a)
    k.image(moon_image(), x, y, r * 2, a)


@scene(lambda s: [(s.at("leaving") - .1, "whoosh", .8), (s.at("slowly") - .05, "ding", .7)])
def moon_hook(k, t, s):
    night(k, t)
    l, sl = s.at("leaving") - .15, s.at("slowly") - .1
    earth(k, 90, 1230, 300, t)
    d = 60 * smooth(t, l, s.d)
    mx, my, r = 700 + d, 520 - d * .6, 270
    moon(k, mx, my, r)
    k.circle(mx - 85, my - 30, 17, "#20222C")              # a sad little face
    k.circle(mx + 55, my - 30, 17, "#20222C")
    k.arc(mx - 15, my + 95, 48, 200, 140, "#20222C", 11)
    bag = pop(t, l)
    with at(k, mx - 210, my + 265, bag, -6):               # packed and ready
        k.arc(0, -72, 40, 180, 180, "#6B3E1E", 14)
        k.box(-105, -72, 210, 150, "#B5652B", r=18)
        k.box(-70, -72, 22, 150, "#7C4218")
        k.box(48, -72, 22, 150, "#7C4218")
        k.box(-16, -84, 32, 26, "#FFD23F", r=6)
    if t > sl:
        q = pop(t, sl)
        with at(k, 420, 1080, q, 4):
            k.box(-10, -150, 580, 330, "#FFFBEF", r=12)
            k.text("IT'S NOT YOU.", 280, -78, 74, "#26232E", fit=520)
            k.text("IT'S GRAVITY.", 280, 20, 74, "#26232E", fit=520)
            k.text("- the Moon", 520, 118, 58, "#7A6F88", align="r")


def lander_ground(k, y=1010):
    pts = [(-60 + i * 130, y + 22 * math.sin(i * 1.9)) for i in range(11)]
    p = k.curve(pts)
    p.lineTo(W + 80, H)
    p.lineTo(-80, H)
    p.close()
    k.c.drawPath(p, k.fill("#A8A8AE"))
    for x, yy, rx in ((180, 1120, 90), (820, 1180, 120), (520, 1260, 80), (960, 1070, 50), (380, 1085, 40)):
        oval(k, x, yy, rx, rx * .28, "#85858C")
        oval(k, x, yy + 5, rx * .86, rx * .2, "#93939A")


def reflector(k, x, y, s=1.0, shine=0.0):
    """A tilted tray of 10 x 10 corner prisms."""
    with at(k, x, y, s):
        k.line([(-90, 90), (-60, 10)], "#6B6F7A", 14)
        k.line([(90, 90), (70, -10)], "#6B6F7A", 14)
        k.poly([(-190, 40), (150, 60), (200, -110), (-120, -140)], "#C9CED8")
        for i in range(7):
            for j in range(5):
                u, v = (i + .6) / 7.3, (j + .6) / 5.3
                px = lerp(lerp(-190, -120, 1 - v), lerp(150, 200, 1 - v), u)
                py = lerp(lerp(40, -140, 1 - v), lerp(60, -110, 1 - v), u)
                k.circle(px, py, 15, mix("#5A7EA8", "#FFFFFF", clamp(shine + .25 * math.sin(i * 2 + j * 3))))


def astronaut(k, x, y, s, wave=0.0):
    with at(k, x, y, s):
        k.box(-74, -262, 40, 120, "#B9BEC9", r=12)
        for d in (-1, 1):
            k.line([(d * 24, -110), (d * 34, -20)], "#E8EAF0", 46)
            k.box(d * 34 - 34, -26, 70, 32, "#7C8089", r=12)
        k.box(-58, -270, 116, 172, "#F5F6FA", r=34)
        k.line([(-50, -230), (-104, -160)], "#E3E6ED", 38)
        r = math.radians(140 + 18 * math.sin(wave))
        k.line([(50, -230), (50 + math.sin(r) * 100, -230 + math.cos(r) * 100)], "#E3E6ED", 38)
        k.circle(0, -326, 72, "#F5F6FA")
        oval(k, 12, -326, 54, 46, "#23283A")
        oval(k, 30, -342, 18, 13, "#FFC27A", .9)
        k.box(-20, -210, 44, 28, "#D8443C", r=4)


@scene(lambda s: [(s.at("astronauts"), "pop", .8), (s.at("mirrors") - .1, "ding", .8), (s.at("lasers") - .1, "zap", .9)])
def moon_mirror(k, t, s):
    night(k, t, 182)
    m, l = s.at("mirrors") - .15, s.at("lasers") - .1
    earth(k, 830, 360, 120, t)
    lander_ground(k)
    astronaut(k, 270, 1100, 1.15, t * 5)
    q = pop(t, m)
    if t > l:
        a = .75 + .25 * math.sin(t * 40)
        u = out(t, l, l + .25)
        for w, al in ((34, .25), (12, a)):
            k.line([(830, 400), (lerp(830, 700, u), lerp(400, 975, u))], k.accent, w, al, blur=8 if w > 20 else 0)
        k.glow(700, 985, 180 * u, k.accent, .8)
    reflector(k, 700, 1040, 1.0 * q, smooth(t, l + .1, l + .3))
    k.tag("MIRROR", 700, 1210, 76, k.accent, k.bg, scale=pop(t, m + .1), r=18)


@scene(lambda s: [(.1, "zap", .8), (s.at("back"), "tick", 1.4), (s.at("seconds") - .1, "ding", .8), (s.at("millimeters") - .1, "hit", .8)])
def moon_laser(k, t, s):
    night(k, t, 183)
    b, mm = s.at("2.5") - .15, s.at("millimeters") - .15
    ex, ey, mx, my = 190, 1070, 870, 420
    earth(k, ex, ey, 180, t)
    moon(k, mx, my, 120)
    T = 2.5                                               # real time: 2.5 s there and back
    u = (t % T) / T
    x0, y0, x1, y1 = 320, 945, 780, 500
    f = u * 2 if u < .5 else 2 - u * 2
    k.line([(x0, y0), (x1, y1)], k.accent, 5, .25, dash=(6, 20))
    x, y = lerp(x0, x1, f), lerp(y0, y1, f)
    d = -1 if u < .5 else 1
    L = 90
    ux, uy = (x1 - x0) / 640, (y1 - y0) / 640
    k.line([(x + ux * L * d, y + uy * L * d), (x, y)], k.accent, 16)
    k.glow(x, y, 110, k.accent, .9)
    k.circle(x, y, 15, "#FFFFFF")
    k.box(610, 850, 390, 190, "#0A0D18", r=26)            # stopwatch
    k.frame(610, 850, 390, 190, k.accent, 7, r=26)
    k.text(f"{t % T if t < T else T:.1f} s", 805, 945, 116, k.accent, f="SpaceMono-Bold", fit=330)
    if t > mm:
        k.tag("± mm", W / 2, 1190, 100, k.accent2, k.bg, scale=pop(t, mm), r=18)
    k.text("EARTH", ex + 10, 830, 58, k.ink, .9)
    k.text("MOON", mx, 262, 58, k.ink, .9)


@scene(lambda s: [(s.at("year"), "tick", 1), (s.at("3.8") - .1, "ding", .9), (s.at("fingernails") - .1, "pop", 1)])
def moon_nail(k, t, s):
    a, f = s.at("3.8") - .15, s.at("fingernails") - .45
    z = smooth(t, f, f + .3)
    night(k, t, 184)
    if z < 1:
        off = 110 * out(t, a, a + .5)
        k.ring(620, 640, 215, k.ink, 6, .5 * (1 - z), dash=(8, 20))
        moon(k, 620 + off, 640 - off * .4, 215, 1 - z)
        k.arrow(620, 930, 620 + off + 60, 930, k.accent, 18, (1 - z) * smooth(t, a, a + .2))
        k.tag("+3.8 cm", W / 2, 1090, 140, k.accent, k.bg, a=1 - z, scale=pop(t, a), r=20)
        k.tag("EVERY YEAR", W / 2, 285, 96, k.accent2, k.bg, a=1 - z, scale=pop(t, s.at("year") - .1), r=20)
    if z > 0:
        k.c.save()                                        # a fingertip and a ruler
        k.c.translate(0, 900 * (1 - z))
        g = smooth(t, f + .2, s.d)
        skin, dark = "#EBB690", "#C98D66"
        k.box(330, 640, 420, 900, skin, r=200)
        k.box(395, 700, 290, 330, "#F9D9CB", r=130)
        tip = 700 - 150 * g
        k.box(395, tip, 290, 260, "#FFF7F0", r=120)
        k.box(395, 800, 290, 230, "#F9D9CB", r=90)
        k.arc(540, 1010, 90, 190, 160, "#FFFFFF", 14, .7)
        for i in range(3):
            k.arc(540, 1190 + i * 34, 130, 215, 110, dark, 7, .6)
        k.box(800, 450, 120, 640, k.accent2, r=10)
        for i in range(17):
            k.line([(800, 480 + i * 36), (800 + (62 if i % 4 == 0 else 36), 480 + i * 36)], k.bg, 6, cap=False)
        k.line([(690, tip + 8), (800, tip + 8)], k.accent, 9, dash=(6, 16))
        k.c.restore()
        k.tag("+3.8 cm", 480, 300, 120, k.accent, k.bg, a=z, r=20)


@scene(lambda s: [(s.at("wave"), "whoosh", .6), (s.at("1969") - .1, "tick", 1), (s.at("2") - .1, "ding", 1)])
def moon_end(k, t, s):
    night(k, t, 185)
    y, m = s.at("1969") - .15, s.at("2") - .15
    lander_ground(k, 1090)
    earth(k, 850, 400, 150, t)
    astronaut(k, 230, 1180, .95, t * 7)
    k.text("BYE?", 260, 640, 100, k.ink, scale=pop(t, .15) * (1 - smooth(t, y - .2, y)), rot=-6)
    k.tag("SINCE 1969", 420, 285, 88, k.accent2, k.bg, scale=pop(t, y), r=20)
    if t > m - .4:
        q = out(t, m - .4, m + .1)
        x0, x1 = 400, 1000
        yy = 960
        k.line([(x0, yy), (lerp(x0, x1, q), yy)], k.accent, 16)
        for x in (x0, lerp(x0, x1, q)):
            k.line([(x, yy - 45), (x, yy + 45)], k.accent, 16)
        k.tag("2 m", (x0 + x1) / 2, yy - 130, 150, k.accent, k.bg, scale=pop(t, m), r=20)
