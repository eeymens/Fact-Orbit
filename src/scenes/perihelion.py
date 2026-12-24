"""Closest to the Sun, with a scarf on."""
import math

import numpy as np
import skia

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth, sphere
from . import scene
from .props import at, cross, earth, land, oval, oval_ring, person, pine, snowfall


def sun(k, x, y, r, t):
    k.glow(x, y, r * 2, "#FFB03C", .55)
    k.image(sphere("sun", 260, round(t * .03, 3), flat=True), x, y, r * 2)


@scene(lambda s: [(.05, "whoosh", .8), (s.at("closest") - .1, "whoosh", 1), (s.at("sun") - .05, "hit", .9)])
def per_hook(k, t, s):
    c, su = s.at("closest") - .2, s.at("sun") - .05
    k.sky("#5F7FC0", "#A9C2E8", "#E6EEF9")
    g = out(t, c, su + .1)
    if g > 0:                                             # the Sun barges in
        x, y = lerp(1300, 760, g), lerp(60, 430, g)
        k.glow(x, y, 640 * g, "#FFC34A", .55)
        sun(k, x, y, 330 * g, t)
    land(k, 1000, "#DDE7F4", 18, 2)
    land(k, 1090, "#F7FAFF", 16, 5)
    for x, y, q in ((110, 1050, .9), (250, 1085, .65), (980, 1070, 1.0)):
        pine(k, x, y, q, "#2C5B57", "#FFFFFF")
    sh = 4 * math.sin(t * 45)
    person(k, 470 + sh, 1240, 1.25, shirt="#D8443C", hat="#5CC8FF", arms=(-28, -28))
    k.box(410 + sh, 962, 122, 38, "#FFD23F", r=16)          # scarf
    k.box(494 + sh, 975, 34, 100, "#FFD23F", r=12)
    snowfall(k, t, 90, 24, .95)
    k.tag("JANUARY", 330, 262, 110, k.bg, "#FFFFFF", scale=pop(t, .12), r=16)
    if t > su:
        k.tag("WHY?!", 300, 760, 110, k.accent, k.bg, scale=pop(t, su), rot=-7, r=16)


@scene(lambda s: [(s.at("circle"), "tick", 1), (s.at("147") - .1, "ding", .8), (s.at("152") - .1, "ding", .8)])
def per_orbit(k, t, s):
    k.sky("#0E0A2C", k.bg)
    k.stars(241, 110, .7, t)
    a, b = s.at("147") - .1, s.at("152") - .1
    ja, ju = s.at("january") - .15, s.at("july") - .15
    cx, cy, rx, ry = W / 2, 700, 430, 270
    k.c.drawOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), k.pen("#8E84D8", 7, 1, dash=(6, 20)))
    sx = cx - 95                                          # off-centre, stretched so the eye can see it
    sun(k, sx, cy, 112, t)
    # Earth waits at the near end in January, then swings to the far end
    u = 0 if t < ju - .7 else smooth(t, ju - .7, ju + .1)
    an = math.pi + (0 if t > ja else -1.2 * (1 - smooth(t, 0, ja))) + math.pi * u
    ex, ey = cx + rx * math.cos(an), cy + ry * math.sin(an)
    if t > ja:
        near = cx - rx
        q = out(t, ja, a)
        k.line([(sx - 112, cy), (lerp(sx - 112, near + 62, q), cy)], k.accent2, 12)
        k.tag("JANUARY", 235, 1050, 74, k.accent2, k.bg, scale=pop(t, ja), r=14)
        k.text("147 MILLION km", 60, 1160, 62, k.accent2, smooth(t, a, a + .15), align="l", fit=430)
    if t > ju:
        q = out(t, ju, b)
        k.line([(sx + 112, cy), (lerp(sx + 112, cx + rx - 62, q), cy)], k.accent, 12)
        k.tag("JULY", 830, 1050, 74, k.accent, k.bg, scale=pop(t, ju), r=14)
        k.text("152 MILLION km", 1020, 1160, 62, k.accent, smooth(t, b, b + .15), align="r", fit=430)
    earth(k, ex, ey, 62, t)
    k.text("shape exaggerated", cx, 385, 46, k.ink, .7, f="Poppins-SemiBold")


@scene(lambda s: [(s.at("coat"), "pop", .9), (s.at("distance") - .05, "tick", 1), (s.at("seasons") - .1, "hit", .8), (s.at("tilt") - .05, "ding", 1)])
def per_tilt(k, t, s):
    k.sky("#0E0A2C", k.bg)
    k.stars(242, 110, .7, t)
    c, d, se, ti = s.at("coat") - .1, s.at("distance") - .1, s.at("seasons") - .1, s.at("tilt") - .1
    if t < d:
        q = pop(t, .05)
        with at(k, W / 2, 700, 1.5 * q):                    # one very warm coat
            k.poly([(-150, -190), (150, -190), (200, 230), (-200, 230)], "#D8443C")
            k.poly([(-150, -190), (-270, 130), (-190, 160), (-130, -40)], "#B5352E")
            k.poly([(150, -190), (270, 130), (190, 160), (130, -40)], "#B5352E")
            k.box(-160, -230, 320, 80, "#F3E3C4", r=40)
            k.line([(0, -160), (0, 228)], "#8E241F", 9)
            for i in range(4):
                k.circle(26, -90 + i * 86, 14, "#FFD23F")
        return
    k.text("DISTANCE", W / 2, 430, 190, "#8E84D8", scale=pop(t, d), fit=860)
    if t > se:
        cross(k, W / 2, 430, 120, "#FF5A4D", smooth(t, se, se + .1))
    if t > ti - .15:
        q = pop(t, ti - .1)
        a = 23.5 * out(t, ti, ti + .5)
        with at(k, W / 2, 840, q, a):
            k.line([(0, -265), (0, 265)], k.accent, 14)
            earth(k, 0, 0, 200, t, lit=False)
        k.tag("TILT", W / 2, 1185, 150, k.accent, k.bg, scale=q, r=18)


@scene(lambda s: [(s.at("23.5") - .1, "tick", 1.2), (s.at("away"), "whoosh", .7), (s.at("low") - .1, "bubble", .9), (s.at("spreads"), "ding", .7)])
def per_light(k, t, s):
    k.sky("#0E0A2C", k.bg)
    k.stars(243, 90, .6, t)
    a, n, l, sp = s.at("23.5") - .15, s.at("north") - .1, s.at("low") - .2, s.at("spreads") - .1
    z = smooth(t, l - .1, l + .3)
    if z < 1:                                             # the Sun is off to the left, the north pole leans right
        x, y, R = 620, 700, 290
        for i in range(7):
            yy = y - 240 + i * 80
            v = (t * 1.5 + i * .3) % 1
            k.line([(-20, yy), (240, yy)], k.accent, 12, .8 * (1 - z))
            k.poly([(290, yy), (245, yy - 24), (245, yy + 24)], k.accent, .8 * (1 - z))
        with at(k, x, y, 1 - .3 * z, 23.5):
            k.line([(0, -R - 90), (0, R + 90)], "#FFFFFF", 11, 1 - z)
            k.image(sphere("earth", 290, .1 + round(t * .02, 2), light=(-1, .42, .25), ambient=.12, rim=(150, 200, 255)), 0, 0, 2 * R, 1 - z)
            k.c.drawArc(skia.Rect.MakeLTRB(-R, -R * .12, R, R * .12), 0, 180, False, k.pen("#FFFFFF", 6, .7 * (1 - z)))
        k.line([(x, y - R - 90), (x, y - R - 170)], "#8E84D8", 7, 1 - z, dash=(4, 18))
        k.tag("23.5°", 890, 300, 100, k.accent2, k.bg, a=1 - z, scale=pop(t, a), r=16)
        k.tag("NORTH", 890, 440, 64, "#FFFFFF", k.bg, a=1 - z, scale=pop(t, n), r=14)
    if z > 0:                                             # the same torch, straight and slanted
        gy = 1040
        k.box(0, gy, W, H, "#2C5B57", z)
        for side, x, slant in ((0, 270, 0), (1, 690, 1)):
            w = 120
            if slant:
                g = smooth(t, sp, sp + .4)
                k.poly([(x - 170, 330), (x - 90, 280), (x + 330, gy), (lerp(x + 180, x - 40, g), gy)], k.accent, .55 * z)
                k.box(lerp(x + 180, x - 40, g), gy - 6, lerp(150, 370, g), 26, k.accent, z * .85, r=10)
            else:
                k.poly([(x - 60, 300), (x + 60, 300), (x + 60, gy), (x - 60, gy)], k.accent, .85 * z)
                k.box(x - 66, gy - 6, 132, 26, "#FFFFFF", z, r=10)
        k.tag("JULY", 270, 1150, 84, k.accent, k.bg, a=z, r=14)
        k.tag("JANUARY", 760, 1150, 84, k.accent2, k.bg, a=z, r=14)
        k.tag("SPREAD THIN", 700, 262, 86, "#FFFFFF", k.bg, scale=pop(t, sp), r=14)


@scene(lambda s: [(s.at("australia"), "pop", .8), (s.at("closest"), "whoosh", .7), (s.at("beach") - .1, "ding", 1)])
def per_beach(k, t, s):
    b = s.at("beach") - .2
    k.sky("#29A9E0", "#8ADBF2", "#F9E6B0", stops=[0, .4, .62])
    sun(k, 800, 430, 190 + 6 * math.sin(t * 3), t)
    k.box(0, 850, W, 200, "#1B8FC4")
    for i in range(3):
        pts = [(x, 880 + i * 52 + 9 * math.sin(x * .02 + t * 2.4 + i * 2)) for x in range(-20, W + 60, 40)]
        k.line(pts, "#D9F5FF", 7, .7)
    land(k, 1030, "#F4D58D", 10, 1)
    k.tag("AUSTRALIA", 370, 262, 104, k.bg, "#FFFFFF", scale=pop(t, s.at("australia") - .1), r=16)
    # a roo with sunglasses, because it is summer there
    with at(k, 330, 1240 - 26 * abs(math.sin(t * 4)) * (t < b), 1.25):
        k.c.drawPath(k.curve([(60, -80), (190, -30), (250, 10), (190, 16), (60, -20)], True), k.fill("#B97A48"))
        k.c.drawPath(k.curve([(-20, -290), (60, -180), (86, -60), (10, -10), (-66, -60), (-70, -190)], True), k.fill("#C98A55"))
        k.c.drawPath(k.curve([(-34, -200), (20, -110), (-10, -40), (-54, -90)], True), k.fill("#EBC79A"))
        k.line([(20, -10), (-70, -2)], "#A96C3D", 26)
        k.line([(-56, -200), (-104, -150)], "#B97A48", 18)
        oval(k, -36, -318, 56, 44, "#C98A55")
        oval(k, -84, -304, 30, 22, "#B97A48")
        k.circle(-106, -308, 9, "#2A1A12")
        for d in (0, 1):
            with at(k, -20 + d * 34, -352, 1, -12 + d * 24):
                oval(k, 0, -40, 17, 48, "#C98A55")
                oval(k, 0, -38, 8, 32, "#F1B7A0")
        k.box(-84, -340, 46, 28, "#171326", r=10)
        k.line([(-40, -330), (2, -332)], "#171326", 7)
    q = pop(t, b)
    with at(k, 800, 1230, q):                             # umbrella and a ball
        k.line([(0, 0), (0, -360)], "#FFFFFF", 14)
        for i in range(6):
            a0, a1 = math.pi + i * math.pi / 6, math.pi + (i + 1) * math.pi / 6
            k.poly([(0, -330)] + [(190 * math.cos(lerp(a0, a1, j / 5)), -330 + 150 * math.sin(lerp(a0, a1, j / 5))) for j in range(6)], "#FF5A4D" if i % 2 else "#FFFFFF")
        k.circle(-130, -46, 46, "#FFFFFF")
        k.arc(-130, -46, 26, -60, 120, "#5CC8FF", 26)
