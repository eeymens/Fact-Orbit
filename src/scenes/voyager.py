"""Voyager 1: a chat with a reply time of two days."""
import math

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth, sphere
from . import scene
from .props import at, earth, oval, oval_ring


def craft(k, x, y, s, rot=0.0, t=0.0):
    """Dish, boom, golden record."""
    with at(k, x, y, s, rot):
        k.line([(20, 30), (250, 150)], "#8C97A8", 9)
        for i in range(6):
            k.line([(50 + i * 36, 46 + i * 19), (76 + i * 36, 44 + i * 19)], "#8C97A8", 5)
        k.box(226, 128, 60, 44, "#3E4756", r=8)
        k.line([(-20, 40), (-190, 170)], "#8C97A8", 9)
        k.box(-226, 158, 70, 34, "#B9863B", r=8)
        k.line([(0, 40), (30, 300)], "#8C97A8", 5)
        k.poly([(-74, 22), (74, 22), (56, 96), (-56, 96)], "#C9A24A")
        k.line([(-37, 24), (-30, 94)], "#8E6D25", 4)
        k.line([(37, 24), (30, 94)], "#8E6D25", 4)
        k.circle(0, 60, 30, "#FFC857")
        k.ring(0, 60, 18, "#A67A1D", 3)
        k.circle(0, 60, 5, "#5B3F06")
        oval(k, 0, -34, 172, 62, "#AEB8C6")
        oval(k, 0, -42, 172, 58, "#EEF3F9")
        oval_ring(k, 0, -42, 110, 34, "#C3CCD8", 4)
        k.line([(-70, -42), (0, -150), (70, -42)], "#8C97A8", 6)
        k.circle(0, -150, 15, "#59606E")


def space(k, t, seed=151):
    k.sky("#050813", k.bg, "#0E1C3A")
    k.stars(seed, 150, .85, t)


def bubble(k, s, x, y, size, c, ink, q, side=-1):
    if q <= 0:
        return
    w = k.width(s, size) + size * 1.1
    with at(k, x + side * w / 2, y + size, q):
        with at(k, -side * w / 2, -size):
            k.poly([(side * (w / 2 - 80), size * .7), (side * (w / 2 - 30), size * .7), (side * (w / 2 - 10), size * 1.35)], c)
            k.box(-w / 2, -size * .85, w, size * 1.7, c, r=size * .5)
            k.text(s, 0, 0, size, ink)


@scene(lambda s: [(s.at("hi") - .1, "pop", 1), (s.at("hi") + .3, "whoosh", .8), (s.at("day") - .05, "ding", .9)])
def voy_hook(k, t, s):
    space(k, t)
    hi, d = s.at("hi") - .1, s.at("day") - .05
    earth(k, 170, 1130, 260, t)
    craft(k, 850, 430 + 14 * math.sin(t * 1.4), .85, 18 + 3 * math.sin(t), t)
    k.line([(330, 960), (760, 540)], k.dim, 7, .9, dash=(3, 26))
    u = clamp((t - hi - .3) / max(.4, s.d - hi)) * .55
    bubble(k, "HI!", lerp(360, 760, u), lerp(930, 540, u), lerp(120, 74, u), k.accent2, k.bg, pop(t, hi))
    k.tag("ARRIVES TOMORROW", W / 2, 262, 84, k.accent, k.bg, scale=pop(t, d), r=16)


@scene(lambda s: [(s.at("1977") - .1, "ding", .8), (s.at("flying"), "whoosh", 1), (s.at("61,000"), "tick", 1.4)])
def voy_launch(k, t, s):
    space(k, t, 152)
    a, f, v = s.at("1977") - .1, s.at("flying") - .1, s.at("61,000") - .1
    g = out(t, .05, f + .8)
    earth(k, lerp(540, 120, g), lerp(1240, 1330, g), lerp(520, 190, g), t)
    x, y = lerp(560, 790, g), lerp(880, 560, g)
    boost = 1 - smooth(t, f + .4, f + 1.4)
    with at(k, x - 95, y + 190, 1, 32):
        fl = 210 * (.8 + .2 * math.sin(t * 40)) * boost
        if fl > 4:
            k.poly([(-34, 0), (34, 0), (0, fl)], "#FF9E3D", .9, blur=8)
            k.poly([(-18, 0), (18, 0), (0, fl * .6)], "#FFF2B0")
    craft(k, x, y, lerp(1.15, .95, g), 30, t)
    for i in range(9):                                    # speed streaks
        p = (t * 2.2 + i * .37) % 1
        k.line([(1080 - i * 97 - p * 300, 300 + i * 100 + p * 380), (1040 - i * 97 - p * 300, 350 + i * 100 + p * 380)], "#FFFFFF", 5, .35 * math.sin(p * math.pi) * smooth(t, f, f + .3))
    k.tag("LAUNCHED 1977", 410, 262, 80, k.accent, k.bg, scale=pop(t, a), r=16)
    if t > v:
        n = int(61000 * out(t, v, v + .7))
        k.tag(f"{n:,} km/h", W / 2, 1160, 100, k.accent2, k.bg, scale=pop(t, v), r=16)


@scene(lambda s: [(s.at("signal"), "bubble", 1), (s.at("nothing"), "hit", .7), (s.at("24") - .1, "ding", .9)])
def voy_signal(k, t, s):
    space(k, t, 153)
    sg, l, h = s.at("signal") - .15, s.at("light") - .1, s.at("24") - .15
    craft(k, 880, 400, .7, 200, t)
    earth(k, 200, 1090, 170, t)
    end = s.at("us") + .2
    u = clamp((t - sg) / (end - sg))
    for i in range(7):                                    # wave fronts, rolling home
        v = u - i * .055
        if v > 0:
            x, y = lerp(800, 300, v), lerp(480, 990, v)
            with at(k, x, y, 1, 134):
                k.arc(-60, 0, lerp(50, 105, v), -38, 76, k.accent2, 13, (1 - i * .13) * smooth(v, 0, .06))
    k.tag("SPEED OF LIGHT", 420, 262, 76, k.accent2, k.bg, scale=pop(t, l), r=16)
    hrs = int(24 * u)
    cx, cy, r = 790, 1010, 175                            # a clock that needs the full day
    k.circle(cx, cy, r, "#F4F7FC")
    k.ring(cx, cy, r, k.accent, 16)
    for i in range(12):
        a = i * math.pi / 6
        k.line([(cx + math.cos(a) * 140, cy + math.sin(a) * 140), (cx + math.cos(a) * 158, cy + math.sin(a) * 158)], "#26324A", 8)
    m, hh = u * math.tau * 12, u * math.tau * 2
    k.line([(cx, cy), (cx + math.sin(m) * 125, cy - math.cos(m) * 125)], "#26324A", 9)
    k.line([(cx, cy), (cx + math.sin(hh) * 85, cy - math.cos(hh) * 85)], "#26324A", 15)
    k.circle(cx, cy, 14, k.accent)
    k.text(f"{hrs} h", cx, 760, 110 * (1 + .12 * (t > h) * (1 - smooth(t, h, h + .3))), k.accent if t > h else k.ink)


@scene(lambda s: [(s.at("lightday"), "whoosh", 1), (s.at("26"), "hit", 1), (s.at("billion"), "ding", .7)])
def voy_distance(k, t, s):
    space(k, t, 154)
    l, b = s.at("lightday") - .1, s.at("26") - .1
    y, x0, x1 = 760, 130, 950
    u = out(t, .15, l + .35)
    k.line([(x0, y), (x1, y)], k.dim, 8, dash=(4, 24))
    k.line([(x0, y), (lerp(x0, x1, u), y)], k.accent, 12)
    earth(k, x0, y, 84, t)
    k.text("EARTH", x0 + 20, y + 140, 56, k.ink)
    fl = x1 - 40
    k.line([(fl, y), (fl, y - 230)], "#FFFFFF", 10)
    wv = [(fl - i * 17, y - 225 + 8 * math.sin(t * 6 - i * .8) * i / 10) for i in range(13)]
    k.poly(wv + [(a, c + 108) for a, c in wv[::-1]], k.accent2, smooth(t, l - .1, l + .1))
    craft(k, lerp(x0 + 70, x1 + 10, u), y - lerp(20, 330, smooth(u, .6, 1)), .5, 20, t)
    k.tag("1 LIGHT-DAY", W / 2, 262, 104, k.accent2, k.bg, scale=pop(t, l), r=16)
    if t > b:
        k.tag(f"{int(26 * out(t, b, b + .5))} BILLION km", W / 2, 1080, 104, k.accent, k.bg, scale=pop(t, b), r=16)


@scene(lambda s: [(s.at("monday"), "pop", 1), (s.at("monday") + .7, "whoosh", .7), (s.at("wednesday") - .05, "ding", 1)])
def voy_reply(k, t, s):
    space(k, t, 155)
    m, w = s.at("monday") - .2, s.at("wednesday") - .1
    days = ["MONDAY", "TUESDAY", "WEDNESDAY"]
    cur = 0 if t < lerp(m, w, .55) else 1 if t < w else 2
    for i, d in enumerate(days):
        on = i == cur
        c = k.accent if on else "#1C2A4A"
        k.box(60 + i * 325, 215, 310, 118, c, r=20)
        k.text(d, 215 + i * 325, 274, 48, k.bg if on else "#8FA0C0", fit=275)
    k.box(70, 400, 940, 830, "#0D1730", r=44)
    k.frame(70, 400, 940, 830, k.dim, 5, r=44)
    earth(k, 170, 1110, 62, t)
    craft(k, 890, 520, .34, 12, t)
    bubble(k, "HOW ARE YOU?", 640, 960, 84, k.accent2, k.bg, pop(t, m), -1)
    if m + .5 < t < w:                                    # waiting for the answer
        for i in range(3):
            k.circle(640 + i * 60, 720 + 12 * math.sin(t * 7 - i * .9), 17, "#8FA0C0")
    bubble(k, "COLD.", 560, 700, 104, k.accent, k.bg, pop(t, w), 1)
