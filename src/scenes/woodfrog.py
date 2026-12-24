"""Pause, freeze, play."""
import math

import numpy as np
import skia

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .props import at, land, oval, pine, snowfall

SKIN, DARK, BELLY = "#B98049", "#5E3A20", "#EBD3A6"


def frog(k, x, y, s, t=0.0, ice=0.0, jump=0.0, eyes=1.0, face=-1):
    """Wood frog from the side, sitting on y. Black mask over the eye, as in life."""
    sk, dk, be = (mix(c, "#A9D8F2", ice * .75) for c in (SKIN, DARK, BELLY))
    with at(k, x, y, -s if face > 0 else s, -26 * jump, s):
        if jump > .1:
            k.line([(110, -70), (230, -10), (330, 70)], sk, 44)
            k.line([(330, 70), (400, 60)], dk, 20)
        else:
            k.c.drawPath(k.curve([(20, -40), (60, -160), (170, -150), (200, -50), (150, -6), (50, -6)], True), k.fill(mix(sk, "#000000", .12)))
            k.line([(70, -10), (190, -8)], dk, 20)
        k.c.drawPath(k.curve([(-230, -150), (-190, -226), (-90, -246), (40, -214), (160, -120), (170, -50), (60, -16), (-90, -20), (-190, -80)], True), k.fill(sk))
        k.c.drawPath(k.curve([(-222, -132), (-130, -110), (-20, -40), (-90, -20), (-190, -80)], True), k.fill(be))
        k.line([(-100, -60), (-120, -4)], sk, 36)
        k.line([(-160, -4), (-90, -4)], dk, 18)
        k.c.drawPath(k.curve([(-226, -170), (-170, -196), (-90, -186), (-60, -150), (-120, -140), (-190, -150)], True), k.fill(dk))
        k.line([(-222, -136), (-150, -118), (-90, -128)], dk, 8)
        k.circle(-160, -206, 44, sk)
        if eyes > .5:
            k.circle(-164, -208, 30, "#FFD86B")
            oval(k, -166, -208, 20, 13, "#1A120A")
            k.circle(-174, -214, 6, "#FFFFFF")
        else:
            k.arc(-164, -204, 26, 20, 140, dk, 9)
        for a, b in ((-20, -180), (40, -160), (90, -110), (20, -120)):
            oval(k, a, b, 15, 9, dk, .5)
        if ice > .05:
            for a, b, L in ((-140, -236, 40), (-40, -236, 56), (40, -206, 46), (110, -156, 50), (-210, -176, 34)):
                for d in (-.5, 0, .5):
                    k.line([(a, b), (a + math.sin(d) * L * ice, b - math.cos(d) * L * ice)], "#FFFFFF", 7, ice)
            k.c.drawPath(k.curve([(-200, -200), (-90, -232), (40, -196), (120, -130), (30, -150), (-90, -190)], True), k.fill("#FFFFFF", .35 * ice))


def winter(k, t, y=1090, snow=.9):
    k.sky("#0C2430", "#24566B", "#7FB4C9", stops=[0, .42, .64])
    for i in range(9):
        pine(k, 40 + i * 130, y - 60 + 14 * (i % 3), .75 + .12 * (i % 3), "#1B4650", "#D8ECF5")
    land(k, y, "#CFE5F0", 14, 1)
    land(k, y + 90, "#EEF7FC", 12, 4)
    snowfall(k, t, 70, 26, snow)


def spring(k, t, y=1090):
    k.sky("#6EC6E6", "#BFEAF0", "#E9F6CF", stops=[0, .4, .62])
    k.circle(860, 340, 92, "#FFF0A8")
    for i in range(9):
        pine(k, 40 + i * 130, y - 60 + 14 * (i % 3), .75 + .12 * (i % 3), "#3E8E5C")
    land(k, y, "#8CCB5E", 14, 1)
    land(k, y + 90, "#74B84B", 12, 4)
    for i in range(12):
        x, yy = 40 + i * 95, y + 60 + (i * 67) % 130
        k.circle(x, yy, 10, ("#FFFFFF", "#FFD23F", "#FF8FB1")[i % 3])
        k.circle(x, yy, 4, "#E58A1F")


@scene(lambda s: [(s.at("freezes") - .1, "zap", .5), (s.at("solid") - .05, "hit", 1), (s.at("spring") - .1, "whoosh", .8), (s.at("hops") - .05, "bubble", 1.2)])
def frog_hook(k, t, s):
    f, so, sp, h = s.at("freezes") - .1, s.at("solid") - .1, s.at("spring") - .15, s.at("hops") - .1
    if t < sp:
        winter(k, t)
        ice = smooth(t, f, so + .1)
        frog(k, 600, 1150, 1.75, t, ice, eyes=1 - ice)
        if ice > 0:
            k.box(130, 640, 830, 540, "#BFE6FA", .33 * ice, r=40)
            k.frame(130, 640, 830, 540, "#FFFFFF", 10, .8 * ice, r=40)
            k.line([(190, 720), (300, 690)], "#FFFFFF", 16, .8 * ice)
        k.tag("FROZEN", W / 2, 285, 140, k.accent2, k.bg, scale=pop(t, so), r=22)
        return
    spring(k, t)
    u = clamp((t - h) / 1.1)
    j = math.sin(min(1, u) * math.pi)
    frog(k, 600 - 800 * u * u, 1150 - 430 * j, 1.75, t, 0, jump=clamp(j * 1.6) if t > h else 0)
    k.tag("HI :)", W / 2, 285, 130, k.accent, k.bg, scale=pop(t, sp + .1), r=22)


@scene(lambda s: [(s.at("alaska"), "pop", .7), (s.at("eight") - .1, "whoosh", .7), (s.at("heartbeat") - .1, "hit", .9), (s.at("breathing") - .1, "hit", .9)])
def frog_frozen(k, t, s):
    a, e, hb, br = s.at("alaska") - .1, s.at("months") - .35, s.at("heartbeat") - .15, s.at("breathing") - .15
    winter(k, t, 1130)
    frog(k, 590, 1170, 1.35, t, 1, eyes=0)
    if t < e:
        k.tag("ALASKA", W / 2, 285, 124, k.accent2, k.bg, scale=pop(t, a), r=22)
    else:
        m = int(clamp(1 + 7 * (t - e) / max(.2, hb - e - .15), 1, 8))
        k.tag(f"MONTH {m}", W / 2, 285, 130, k.accent, k.bg, scale=pop(t, e), r=22)
    if t > hb:                                            # a very flat line
        q = pop(t, hb)
        k.box(90, 420, 900, 180, "#0B1E26", .92 * clamp(q), r=26)
        k.heart(180, 508, 46 * q, "#FF5C6E")
        k.line([(160, 455), (205, 565)], "#FFFFFF", 11, clamp(q))
        k.line([(270, 510), (270 + 670 * out(t, hb, hb + .5), 510)], k.accent, 11)
    if t > br:
        q = pop(t, br)
        for i in range(3):
            k.circle(200 + i * 60, 740 - i * 26, (20 + i * 10) * q, "#FFFFFF", .85)
        k.line([(160, 790), (370, 640)], "#FF5C6E", 17, clamp(q))


@scene(lambda s: [(s.at("wreck") - .1, "hit", 1), (s.at("liver") - .1, "pop", .8), (s.at("sugar") - .1, "whoosh", .9), (s.at("outside") - .1, "ding", .9)])
def frog_sugar(k, t, s):
    k.sky("#123B4A", "#1B5566", "#0F2E3A")
    w, li, su, o = s.at("wreck") - .1, s.at("liver") - .15, s.at("sugar") - .1, s.at("outside") - .15
    x, y, R = W / 2, 740, 330
    if t < li:                                            # the bad ending
        cr = smooth(t, w, w + .15)
        g = smooth(t, .1, w)
        sh = 10 * math.sin(t * 60) * smooth(t, w - .3, w) * (1 - cr)
        for d in (-1, 1):
            with at(k, x + sh + d * 60 * cr, y + 24 * cr, 1, d * 9 * cr):
                k.c.save()
                k.c.clipRect(skia.Rect.MakeLTRB(-500 if d < 0 else 0, -500, 0 if d < 0 else 500, 500))
                k.circle(0, 0, R, "#F4A9A0")
                k.ring(0, 0, R, "#D9685F", 18)
                k.circle(-90, 100, 80, "#C75A74")
                for i in range(8):
                    a = i / 8 * math.tau + .2
                    L = (R + 30 * cr) * g
                    k.line([(0, 0), (math.cos(a) * L, math.sin(a) * L)], "#E8F7FF", 26)
                    k.line([(math.cos(a) * L * .6, math.sin(a) * L * .6), (math.cos(a + .35) * L * .85, math.sin(a + .35) * L * .85)], "#E8F7FF", 15)
                k.c.restore()
        k.tag("ICE", W / 2, 285, 120, "#E8F7FF", k.bg, scale=pop(t, .1), r=22)
        return
    k.circle(x, y, R, "#F4A9A0")
    k.ring(x, y, R, "#D9685F", 18)
    k.circle(x - 110, y + 120, 82, "#C75A74")
    rng = np.random.default_rng(12)
    for i, (a, b, c) in enumerate(rng.random((16, 3))):     # water stays put
        r = R * .78 * math.sqrt(a)
        px, py = x + r * math.cos(b * math.tau) + 6 * math.sin(t * 3 + i), y + r * math.sin(b * math.tau) + 6 * math.cos(t * 2 + i)
        k.c.drawPath(k.curve([(px, py - 28), (px + 15, py + 4), (px, py + 19), (px - 15, py + 4)], True), k.fill("#3E9BE0"))
    if t > su - .4:                                       # sugar cubes pour in
        for i in range(14):
            q = out(t, su - .4 + i * .05, su + .25 + i * .05)
            a = i * 2.4
            r = lerp(760, 90 + 200 * ((i * .37) % 1), q)
            with at(k, x + math.cos(a) * r, y + math.sin(a) * r, 1, i * 31 + 40 * (1 - q)):
                k.box(-25, -25, 50, 50, "#FFFFFF", r=8)
                k.box(-25, -25, 50, 14, "#DCE9F2", r=6)
    if t > o - .2:
        q = out(t, o - .2, o + .4)
        for i in range(22):
            a = i / 22 * math.tau
            r0 = R + 36
            for d in (-.09, 0, .09):
                k.line([(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a + d) * (r0 + 86 * q), y + math.sin(a + d) * (r0 + 86 * q))], "#E8F7FF", 11, q)
    k.tag("CELL", x, y + 10, 70, "#FFFFFF", "#A33E56", scale=pop(t, li), r=18)
    k.tag("SUGAR", W / 2, 262, 116, k.accent, k.bg, scale=pop(t, su), r=22)


@scene(lambda s: [(s.at("thaws") - .1, "whoosh", .8), (s.at("heart") - .05, "heart", 1.6), (s.at("brain") - .05, "ding", .9), (s.at("legs") - .05, "bubble", 1.1)])
def frog_thaw(k, t, s):
    th, h, b, l = (s.at(w) - .1 for w in ("thaws", "heart", "brain", "legs"))
    m = smooth(t, th, l)
    spring(k, t, 1130)
    if m < 1:
        k.box(0, 0, W, H, "#7FB4C9", .5 * (1 - m))
    k_ = 1 if t < l else 1 + .04 * math.sin(t * 20)
    frog(k, 590, 1050, 1.7 * k_, t, 1 - m, eyes=1 if t > b else 0)
    if t > h:
        beat = 1 + .22 * max(0, math.sin(t * 9)) ** 3
        k.glow(520, 880, 190 * beat, "#FF5C6E", .8)
        k.heart(520, 880, 62 * beat * pop(t, h), "#FF3B55")
    if t > b:
        k.glow(330, 700, 170, k.accent, .8)
        for i in range(3):
            a = -2.4 + i * .5
            k.line([(330 + math.cos(a) * 120, 690 + math.sin(a) * 120), (330 + math.cos(a) * 170, 690 + math.sin(a) * 170)], k.accent, 13, clamp(pop(t, b)))
    for i, (nm, t0) in enumerate((("HEART", h), ("BRAIN", b), ("LEGS", l))):
        on = t > t0
        x = 190 + i * 350
        k.box(x - 160, 215, 320, 190, "#0B1E26", .85, r=26)
        k.text(nm, x, 268, 58, "#FFFFFF", fit=280)
        k.box(x - 62, 312, 124, 62, k.accent if on else "#47606B", r=31)
        k.circle(lerp(x - 31, x + 31, pop(t, t0) if on else 0), 343, 24, "#FFFFFF")


@scene(lambda s: [(s.at("eight"), "tick", 1), (s.at("pond") - .1, "bubble", 1.1), (s.at("date") - .1, "ding", 1)])
def frog_date(k, t, s):
    p, d = s.at("pond") - .2, s.at("date") - .15
    spring(k, t, 860)
    k.c.drawPath(k.curve([(-60, 1120), (200, 990), (560, 960), (900, 990), (1150, 1100), (1150, 1420), (-60, 1420)], True), k.fill("#3C9CC8"))
    k.c.drawPath(k.curve([(60, 1120), (260, 1050), (560, 1024), (860, 1050), (1040, 1120), (560, 1180)], True), k.fill("#7CCBE8", .5))
    for x, y in ((250, 1190), (800, 1200)):
        oval(k, x, y, 190, 48, "#4FA14E")
        k.poly([(x, y), (x + 200, y - 26), (x + 200, y + 26)], "#3C9CC8")
    for x in (60, 110, 1000):
        k.line([(x, 1120), (x + 8, 800)], "#4E8A3E", 11)
        k.box(x - 8, 780, 32, 100, "#7A4B25", r=16)
    u = clamp((t - .1) / max(.3, p - .1))
    j = math.sin(u * math.pi)
    frog(k, lerp(1250, 790, u), lerp(1130, 1195, u) - 330 * j, .95, t, 0, jump=clamp(j * 1.5) if u < 1 else 0)
    q = pop(t, p + .15)
    if q > 0:
        frog(k, 250, 1185, .95 * q, t, face=1)
        for i in range(3):                                # a croak
            v = (t * 1.2 + i / 3) % 1
            k.arc(390, 1000, 40 + 110 * v, -50, 80, "#FFFFFF", 9, (1 - v) * (t < d))
    if t > d:
        for i in range(5):
            v = clamp((t - d) * .8 - i * .12)
            if 0 < v < 1:
                k.heart(520 + 60 * math.sin(i * 2 + t * 2), 900 - 460 * v, 46 + 12 * (i % 3), "#FF4D6D", 1 - smooth(v, .75, 1))
        k.heart(520, 860, 92 * pop(t, d) * (1 + .06 * math.sin(t * 8)), "#FF4D6D")
