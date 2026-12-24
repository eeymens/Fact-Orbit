"""The other half of the rainbow."""
import math

import numpy as np
import skia

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .props import at, land, oval, person

BANDS = ["#F0302C", "#FF8A1F", "#FFE03A", "#3BCB5B", "#2F9BFF", "#6A4BE0"]


def bow(k, x, y, r, w=26, a=1.0, start=180, sweep=180):
    for i, c in enumerate(BANDS):
        rr = r - i * w
        k.c.drawArc(skia.Rect.MakeLTRB(x - rr, y - rr, x + rr, y + rr), start, sweep, False, k.pen(c, w + 1.5, a, cap=False))


def rain(k, t, a=.35, n=80, y1=1330):
    for x, y, r in np.random.default_rng(6).random((n, 3)):
        yy = (y * y1 + t * 1100 * (.7 + .5 * r)) % y1
        xx = (x * (W + 200) - yy * .12) % (W + 60)
        k.line([(xx, yy), (xx - 6, yy + 42)], "#DDEBFF", 4, a * (.4 + .6 * r))


def storm(k):
    k.sky("#2B3850", "#4C6184", "#8FA6C2", stops=[0, .4, .68])


@scene(lambda s: [(.1, "whoosh", .9), (s.at("missing") - .1, "hit", 1)])
def rb_hook(k, t, s):
    storm(k)
    rain(k, t)
    m = s.at("missing") - .15
    g = out(t, 0, .7)
    bow(k, W / 2, 960, 460, 34, .95, 180, 180 * g)
    land(k, 975, "#3E6B4A", 12, 1)
    land(k, 1060, "#2F5239", 14, 4)
    person(k, W / 2, 1180, .8, shirt=k.accent2, step=0, arms=(150, 40) if t < m else (40, 40))
    if t > m:                                             # the part under the ground
        q = pop(t, m)
        k.arc(W / 2, 960, 375, 0, 180 * clamp(q), "#FFFFFF", 12, .95, dash=(6, 30))
        k.text("?", 300, 1165, 170, "#FFFFFF", scale=q, rot=-8)
        k.text("?", 790, 1165, 170, "#FFFFFF", scale=q, rot=8)
        k.tag("MISSING", W / 2, 285, 112, k.accent2, "#FFFFFF", scale=q, r=22)


@scene(lambda s: [(s.at("full") - .1, "whoosh", 1), (s.at("circle"), "ding", .9), (s.at("ground"), "hit", .9)])
def rb_circle(k, t, s):
    storm(k)
    rain(k, t, .25)
    f, g = s.at("full") - .1, s.at("ground") - .15
    y, r = 720, 400
    bow(k, W / 2, y, r, 30, .97, 180, 180)
    u = out(t, f, s.at("circle") + .15)
    if u > 0:
        bow(k, W / 2, y, r, 30, .97, 0, 180 * u)
    k.tag("FULL CIRCLE", W / 2, 260, 100, k.accent, k.bg, scale=pop(t, s.at("circle") - .05), r=22)
    up = out(t, g - .1, g + .3)
    if up > 0:                                            # the ground slides in
        yy = lerp(1500, y + 10, up)
        land(k, yy, "#3E6B4A", 10, 1)
        land(k, yy + 120, "#2F5239", 14, 4)
        k.tag("THE GROUND", W / 2, yy + 330, 92, "#FFFFFF", "#2F5239", scale=pop(t, g + .1), r=22)


def fan(k, x0, y0, ang, L, spread, a=1.0):
    for i, c in enumerate(BANDS):
        r0 = math.radians(ang + (i - 3) * spread)
        r1 = math.radians(ang + (i - 2) * spread)
        k.poly([(x0, y0), (x0 + math.cos(r0) * L, y0 + math.sin(r0) * L), (x0 + math.cos(r1) * L, y0 + math.sin(r1) * L)], c, a)


@scene(lambda s: [(s.at("enters"), "pop", 1), (s.at("bounces"), "tick", 1.4), (s.at("colors") - .1, "whoosh", .9), (s.at("42") - .1, "ding", 1)])
def rb_drop(k, t, s):
    k.sky("#22304A", "#3C5074")
    rain(k, t, .12)
    e, b, c, d = s.at("enters") - .1, s.at("bounces") - .1, s.at("colors") - .15, s.at("42") - .15
    x, y, R = 640, 620, 300
    k.circle(x, y, R, "#A9D8FF", .28)
    k.ring(x, y, R, "#E4F4FF", 10, .9)
    k.arc(x, y, R * .82, 200, 60, "#FFFFFF", 16, .6)
    P0 = (0, y - 190)
    P1 = (x - math.sqrt(R * R - 190 * 190), y - 190)      # goes in
    P2 = (x + R * math.cos(.16), y + R * math.sin(.16))   # bounces off the back
    P3 = (x - R * math.cos(.75), y + R * math.sin(.75))   # comes out

    def ray(a, b_, t0, t1, col, w):
        u = smooth(t, t0, t1)
        if u > 0:
            k.line([a, (lerp(a[0], b_[0], u), lerp(a[1], b_[1], u))], col, w)
    ray(P0, P1, 0, e + .05, "#FFFFFF", 20)
    ray(P1, P2, e + .05, b, "#FFF6C8", 17)
    ray(P2, P3, b, c, "#FFE9A0", 15)
    if t > b:
        k.ring(*P2, 70 * out(t, b, b + .4), k.accent, 10, 1 - smooth(t, b + .1, b + .5))
    if t > c:
        fan(k, *P3, 180 - 47, 640 * out(t, c, c + .35), 4.2)
    k.text("SUNLIGHT", 40, y - 262, 58, "#FFFFFF", align="l")
    k.tag("ONE RAINDROP", 730, 245, 72, "#E4F4FF", k.bg, scale=pop(t, .1), r=18)
    if t > d:
        q = out(t, d, d + .35)
        k.line([(P3[0], P3[1]), (P3[0] - 330, P3[1])], "#FFFFFF", 8, q, dash=(6, 22))
        k.arc(*P3, 230, 180, -42 * q, "#FFFFFF", 12)
        k.tag("42°", P3[0] - 130, P3[1] - 85, 110, BANDS[0], "#FFFFFF", scale=pop(t, d), r=20)


@scene(lambda s: [(s.at("away") - .1, "whoosh", .7), (s.at("every"), "pop", 1), (s.at("red"), "pop", 1), (s.at("ring") - .1, "ding", 1)])
def rb_ring(k, t, s):
    """Behind your own head: every drop 42 degrees off the centre line."""
    k.sky("#22304A", "#40567E")
    rain(k, t, .15)
    a, ev, r_, to = s.at("away") - .1, s.at("every") - .1, s.at("red") - .1, s.at("together") - .1
    cx, cy, R = W / 2, 690, 380
    q = pop(t, a)
    k.circle(cx, cy, 20 * q, "#FFFFFF")
    k.ring(cx, cy, 44 * q, "#FFFFFF", 6)
    k.text("AWAY FROM THE SUN", cx, cy + 105, 50, "#FFFFFF", clamp(q) * (1 - smooth(t, to - .1, to + .1)))
    n = 44
    for i in range(n):
        an = -math.pi / 2 + i / n * math.tau
        on = smooth(t, lerp(ev, to, i / n), lerp(ev, to, i / n) + .12)
        if on > 0:
            x, y = cx + math.cos(an) * R, cy + math.sin(an) * R
            k.glow(x, y, 60 * on, BANDS[0], .7)
            k.c.drawPath(k.curve([(x, y - 30 * on), (x + 15 * on, y + 4), (x, y + 18 * on), (x - 15 * on, y + 4)], True), k.fill(BANDS[0] if t > r_ - .1 else "#CFE6FF"))
            if i % 11 == 0 and t < to + .2:
                k.line([(cx, cy), (x, y)], "#FFFFFF", 5, .6 * on, dash=(6, 18))
    if t > to:
        bow(k, cx, cy, R - 10, 22, out(t, to, to + .4), -90, 360 * out(t, to, to + .5))
    if t > ev:
        k.tag("42°", cx + 185, cy - 60, 80, k.accent, k.bg, scale=pop(t, ev + .1) * (1 - smooth(t, to, to + .2)), r=18)
    person(k, cx, 1330, .62, shirt=k.accent)
    k.tag("YOU", cx + 170, 1200, 62, k.accent, k.bg, scale=pop(t, .1), r=16)


@scene(lambda s: [(s.at("above") - .1, "whoosh", 1), (s.at("airplane"), "pop", .8), (s.at("full") - .1, "ding", 1)])
def rb_plane(k, t, s):
    ab, f = s.at("above") - .15, s.at("full") - .2
    u = smooth(t, ab, ab + .9)
    k.sky("#6FB7EE", "#A9D8F5", "#E4F3FB")
    for i, (x, y, r) in enumerate(((160, 960, 150), (420, 1050, 190), (700, 980, 170), (930, 1060, 180), (560, 1180, 230), (180, 1200, 200), (900, 1230, 220))):
        k.circle(x + 20 * math.sin(t * .5 + i), y + lerp(420, 0, u) , r, "#FFFFFF", .95)
    k.box(0, lerp(1650, 1190, u), W, 900, "#FFFFFF")
    q = out(t, f - .3, f + .4)
    if q > 0:                                             # the full circle, with the plane's shadow inside
        bow(k, W / 2, 830, 320, 24, .95 * q, -90, 360 * q)
        with at(k, W / 2, 830, .34, -14):
            plane(k, "#7F95AE")
    with at(k, lerp(-200, 560, out(t, 0, 1.2)) + 20 * math.sin(t), lerp(620, 330, u) + 10 * math.sin(t * 1.7), 1.15, -8 + 3 * math.sin(t)):
        plane(k, "#FFFFFF", True)
    k.tag("FULL CIRCLE", W / 2, 1225, 90, k.accent, k.bg, scale=pop(t, f + .2), r=22)


def plane(k, c, detail=False):
    k.poly([(-60, 0), (70, 0), (-10, 150), (-70, 150)], mix(c, "#5C7894", .25))
    k.c.drawPath(k.curve([(-290, -10), (-240, -44), (150, -48), (250, -26), (285, 6), (230, 32), (-200, 34)], True), k.fill(c))
    k.poly([(-285, -14), (-330, -150), (-262, -150), (-190, -34)], mix(c, "#FF6B6B", .8) if detail else c)
    k.poly([(-20, -34), (60, -34), (10, -130), (-34, -130)], mix(c, "#5C7894", .15))
    if detail:
        for i in range(9):
            k.box(-170 + i * 40, -24, 20, 24, "#6FB7EE", r=8)
        k.poly([(206, -36), (250, -24), (262, -8), (214, -8)], "#33425C")
