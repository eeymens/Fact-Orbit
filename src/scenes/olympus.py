"""Olympus Mons, the volcano that never had to move."""
import math

import numpy as np

from ..kit import H, W, clamp, fbm, lerp, mix, out, pop, smooth
from . import scene

import skia

MARS = ["#E9A06A", "#D07A48", "#B8613A", "#A2502D", "#8E4425"]


def dusk(k, a="#5A2A1C", b="#C9713F"):
    k.sky(a, "#94492B", b, "#F2C08A", stops=[0, .35, .62, 1])


def everest(k, x, y, h, a=1.0):
    """h is its height in pixels, on the same ruler as Olympus Mons."""
    s = h / 270
    P = lambda pts: [(x + px * s, y + py * s) for px, py in pts]
    k.poly(P([(-250, 0), (-150, -110), (-105, -80), (-20, -270), (30, -205), (75, -235), (150, -90), (260, 0)]), "#5B6E92", a)
    k.poly(P([(-20, -270), (30, -205), (75, -235), (150, -90), (260, 0), (60, 0), (10, -120)]), "#44557A", a)
    k.poly(P([(-20, -270), (-66, -170), (-40, -178), (-22, -150), (0, -182), (26, -160), (44, -190), (30, -205)]), "#FFFFFF", a)
    k.poly(P([(75, -235), (52, -218), (62, -190), (84, -200), (100, -186)]), "#FFFFFF", a)


def shield(k, x, y, w, h, t=0.0, a=1.0, glow=0.0):
    """A shield volcano: broad, layered, with a sunken crater on top."""
    for i, c in enumerate(MARS):
        u = i / 5
        ww, hh = w * (1 - u * .62), h * (1 - u * .12)
        pts = []
        for j in range(41):
            q = j / 40 * 2 - 1
            prof = clamp((1 - abs(q) ** 1.8) * 1.05)
            pts.append((x + q * ww / 2, y - hh * prof * (1 - u * .16) + 5 * math.sin(j * 2.1 + i * 3)))
        k.poly(pts + [(x + ww / 2, y + 4), (x - ww / 2, y + 4)], c, a)
    top = y - h
    k.c.drawOval(skia.Rect.MakeLTRB(x - w * .1, top - h * .035, x + w * .1, top + h * .06), k.fill("#3E170C", a))
    if glow:
        k.c.drawOval(skia.Rect.MakeLTRB(x - w * .075, top - h * .01, x + w * .075, top + h * .05), k.fill("#FF7A1A", a * glow))


def astronaut(k, x, y, s, step=0.0, flag=None):
    k.c.save()
    k.c.translate(x, y)
    k.c.scale(s, s)
    sw = 26 * math.sin(step)
    for d in (1, -1):
        k.line([(d * 8, -52), (d * sw * .8, -4)], "#D9DEE6", 22)
        k.line([(d * sw * .8 - 4, -2), (d * sw * .8 + 14, -2)], "#7C8798", 14)
    k.box(-52, -138, 34, 74, "#AEB7C4", r=10)
    k.box(-30, -142, 62, 96, "#F4F6FA", r=22)
    k.line([(18, -118), (46 + sw * .3, -82)], "#E4E8EF", 18)
    k.circle(4, -170, 42, "#F4F6FA")
    k.c.drawOval(skia.Rect.MakeLTRB(-10, -196, 42, -146), k.fill("#1E2A3A"))
    k.c.drawOval(skia.Rect.MakeLTRB(14, -188, 32, -172), k.fill("#FFC27A", .9))
    k.c.restore()


@scene(lambda s: [(.03, "hit", .7), (s.at("everest"), "ding", .5), (s.at("small") - .35, "whoosh", 1.2), (s.at("small") + .1, "hit", 1.1)])
def oly_hook(k, t, s):
    dusk(k)
    sm = s.at("small") - .35
    z = smooth(t, sm, sm + .6)
    gy = 1160
    # zoom out until both share a ruler: 21.9 km against 8.85 km
    olh = lerp(1900, 760, z)
    evh = lerp(760, 760 * 8.85 / 21.9, z)
    ex = lerp(W / 2, 235, z)
    if z > 0:
        shield(k, lerp(2600, 660, z), gy, lerp(4200, 2300, z), olh, t, 1)
    everest(k, ex, gy, evh)
    k.box(0, gy, W, H, "#4A1D0F")
    k.box(0, gy, W, 10, "#7A3219")
    k.text("EVEREST", ex, gy - evh - lerp(70, 46, z), lerp(110, 56, z), k.ink, stroke=14, stroke_c=k.bg)
    k.tag("OLYMPUS MONS", 660, 285, 100, k.accent, k.bg, scale=pop(t, s.at("small")), r=22)


@scene(lambda s: [(s.at("mars"), "ding", .7), (s.at("22"), "pop", 1), (s.at("9"), "tick", 1.3)])
def oly_bars(k, t, s):
    dusk(k)
    gy, px = 1160, 32.0                                  # 32 px per km
    m, a22, a9 = s.at("mars"), s.at("22") - .1, s.at("9") - .1
    k.image(sphere_mars(), 905, 300, 190, smooth(t, m - .2, m + .1))
    shield(k, 640, gy, 2300, 21.9 * px, t)
    k.box(0, gy, W, H, "#4A1D0F")
    k.text("heights to scale, width squeezed", W / 2, gy + 60, 44, k.ink, .75)
    for km in range(0, 25, 5):                           # the ruler
        y = gy - km * px
        k.line([(60, y), (112 if km % 10 else 134, y)], k.ink, 7)
        k.text(f"{km}", 150, y, 46, k.ink, align="l", stroke=10, stroke_c=k.bg)
    k.line([(60, gy), (60, gy - 24 * px)], k.ink, 7)
    k.text("km", 60, gy - 24 * px - 44, 46, k.ink, stroke=10, stroke_c=k.bg)
    q = smooth(t, a9 - .1, a9 + .2)
    if q:
        everest(k, 640, gy, 8.85 * px * q)
        y = gy - 9 * px
        k.line([(120, y), (1020, y)], k.accent2, 7, q, dash=(24, 20))
        k.tag("EVEREST: UNDER 9", 700, y - 66, 72, k.accent2, k.bg, scale=pop(t, a9), r=16)
    y = gy - 21.9 * px
    if t > a22:
        g = out(t, a22, a22 + .3)
        k.line([(120, y), (120 + 900 * g, y)], k.accent, 8, 1, dash=(24, 20))
        k.tag("22 km HIGH", 450, y - 78, 108, k.accent, k.bg, scale=pop(t, a22), r=22)


def sphere_mars(_c={}):
    """Our own rusty ball, built from noise."""
    if not _c:
        R = 220
        yy, xx = np.mgrid[-R:R + 1, -R:R + 1].astype(np.float32) / R
        r2 = xx * xx + yy * yy
        z = np.sqrt(np.clip(1 - r2, 0, 1))
        n = fbm(2 * R + 1, 2 * R + 1, 41, 5, 5)
        v = np.clip((n - .3) * 2.2, 0, 1)[..., None]
        im = (1 - v) * np.array([128, 52, 28]) + v * np.array([232, 140, 84])
        im = im * (.18 + np.clip(-.5 * xx - .4 * yy + .75 * z, 0, 1))[..., None]
        al = np.clip((1 - np.sqrt(r2)) * R, 0, 1)
        im = np.clip(im, 0, 255) * al[..., None]
        _c["im"] = skia.Image.fromarray(np.ascontiguousarray(np.dstack([im.astype(np.uint8), (al * 255).astype(np.uint8)])),
                                        colorType=skia.kRGBA_8888_ColorType)
    return _c["im"]


ISLES = [(300, 520, 62, 46), (420, 585, 70, 44), (520, 640, 62, 30), (585, 690, 66, 44), (720, 790, 128, 128)]


@scene(lambda s: [(s.at("steep"), "tick", 1), (s.at("degrees"), "ding", .6), (s.at("ground"), "whoosh", .9), (s.at("hawaiian"), "pop", 1)])
def oly_slope(k, t, s):
    c = s.at("covers") - .2
    if t < c:
        dusk(k)
        k.image(sphere_mars(), 850, 380, 120, .5)
        k.c.save()
        k.c.translate(0, 900)
        k.c.rotate(-5)
        k.box(-200, 0, W + 500, 1500, "#8E3F22")
        k.box(-200, 0, W + 500, 26, "#D07A48")
        rng = np.random.default_rng(6)
        for a, b, r in rng.random((60, 3)):
            x = (a * 1500 - t * 130) % 1500 - 150
            k.c.drawOval(skia.Rect.MakeLTRB(x, 60 + b * 900, x + 30 + 60 * r, 60 + b * 900 + 12 + 18 * r), k.fill("#6E2C16", .8))
        astronaut(k, 430, 6 - 9 * abs(math.sin(t * 5)), 1.75, t * 5)
        k.c.restore()
        d = s.at("degrees") - .15
        if t > s.at("slopes") - .1:                      # angle gauge
            q = out(t, s.at("slopes") - .1, d)
            k.line([(640, 1130), (1010, 1130)], k.ink, 9)
            a = math.radians(-5 * q)
            k.line([(640, 1130), (640 + 370 * math.cos(a), 1130 + 370 * math.sin(a))], k.accent2, 11)
        k.tag("JUST A FEW DEGREES", W / 2, 285, 100, k.accent2, k.bg, scale=pop(t, d), r=22)
        return
    k.sky("#0C2B45", "#0E3A5C")                          # seen from above

    k.glow(W / 2, 700, 560, "#2F7FB5", .35)
    q = pop(t, c + .1, .5)
    x, y, r = 540, 690, 395 * q
    pts = [(x + math.cos(i / 40 * math.tau) * r * (1 + .05 * math.sin(i * 1.9)), y + math.sin(i / 40 * math.tau) * r * .96 * (1 + .04 * math.cos(i * 2.7))) for i in range(40)]
    for i, col in enumerate(MARS[::-1]):
        f = 1 - i * .17
        k.c.drawPath(k.curve([(x + (px - x) * f, y + (py - y) * f) for px, py in pts], True), k.fill(col))
    k.circle(x - 6, y + 4, 46 * q, "#3E170C")
    k.circle(x + 22, y - 18, 28 * q, "#4F1F11")
    h = s.at("hawaiian") - .2
    for i, (ix, iy, iw, ih) in enumerate(ISLES):
        p = pop(t, h + i * .07)
        if p > 0:
            k.c.drawPath(k.curve([(ix + math.cos(j / 9 * math.tau) * iw * p * .62 * (1 + .14 * math.sin(j * 2.3 + i)), iy + math.sin(j / 9 * math.tau) * ih * p * .62 * (1 + .12 * math.cos(j * 3 + i))) for j in range(9)], True), k.fill("#59C06B"))
    k.tag("HAWAII FITS INSIDE", W / 2, 262, 104, "#59C06B", "#0C2B45", scale=pop(t, h + .3), r=22)


@scene(lambda s: [(s.at("earth"), "pop", .8), (s.at("plates"), "whoosh", .8), (s.at("mars"), "pop", .8), (s.at("piling"), "bubble", 1.2)])
def oly_plate(k, t, s):
    k.sky("#0E3A5C", "#1B5C86", "#2B120C", "#2B120C", stops=[0, .36, .3645, 1])
    p, m = s.at("plates") - .1, s.at("mars") - .1
    hx = 760
    # Earth: the plate slides, the hot spot does not
    k.box(0, 560, W, 140, "#C2401C")
    k.glow(hx, 700, 210, "#FFB347", .9)
    k.poly([(hx - 40, 700), (hx + 40, 700), (hx + 16, 540), (hx - 16, 540)], "#FFC35C")
    shift = max(0, t - p) * 175
    k.box(-20, 500, W + 40, 66, "#5B4A44")
    for i in range(-2, 9):
        x = (i * 190 + 900 - shift)
        k.line([(x, 508), (x - 26, 558)], "#463833", 6)
    for i in range(7):
        x0 = hx - shift + i * 230
        if x0 < hx + 6 and x0 > -200:
            age = clamp((hx - x0) / 230) if i else 1
            hh = 60 + 120 * clamp(age * 1.6) if i else 175
            k.poly([(x0 - 105, 502), (x0 - 18, 502 - hh), (x0 + 18, 502 - hh), (x0 + 105, 502)], "#4E9E62" if x0 < hx - 60 else "#8C4A34")
    if shift % 230 < 130:
        k.glow(hx, 330, 90, "#FF9A3C", .7)
    k.arrow(500, 640, 210, 640, k.ink, 16, smooth(t, p, p + .2))
    k.text("EARTH", 60, 262, 100, "#FFFFFF", align="l", stroke=14, stroke_c="#0E3A5C")
    k.box(0, 694, W, 14, k.bg)
    # Mars: nothing slides, so it only gets taller
    a = .35 + .65 * smooth(t, m - .1, m + .15)
    g = smooth(t, m + .1, s.at("up") + .25)
    k.box(0, 1165, W, 200, "#8E3F22", a)
    k.glow(W / 2, 1240, 260, "#FFB347", .8 * a)
    k.box(W / 2 - 15, 1165 - 330 * g, 30, 330 * g + 60, "#FFC35C", a)
    shield(k, W / 2, 1168, lerp(300, 1010, g), lerp(70, 345, g), t, a, glow=a)
    k.box(W / 2 - 12, 1168 - lerp(60, 330, g), 24, lerp(60, 330, g), "#FF8C1A", .85 * a)
    for i in range(3):                                   # fresh lava on both flanks
        u = (t * .6 + i / 3) % 1
        for sx in (-1, 1):
            ww, hh = lerp(300, 1010, g), lerp(70, 345, g)
            q = .1 + .75 * u
            k.circle(W / 2 + sx * q * ww / 2, 1168 - hh * clamp((1 - q ** 1.8) * 1.05) + 4, 15 * (1 - u * .5), "#FF7A1A", a * math.sin(u * math.pi))
    k.text("MARS", 60, 775, 100, k.ink, a, align="l", stroke=14, stroke_c=k.bg)


@scene(lambda s: [(s.at("nobody"), "whoosh", .6), (s.at("footprints"), "tick", 1), (s.at("grabs"), "ding", .8)])
def oly_end(k, t, s):
    dusk(k, "#2B120C", "#B4633A")
    k.stars(71, 60, .5, t)
    gy = 960
    k.c.drawPath(k.curve([(-100, 1080), (220, 1000), (540, gy), (860, 1000), (1180, 1090), (1180, 2100), (-100, 2100)], True), k.fill("#8E3F22"))
    k.c.drawOval(skia.Rect.MakeLTRB(190, gy + 60, 890, gy + 235), k.fill("#5F2614"))
    k.c.drawOval(skia.Rect.MakeLTRB(240, gy + 95, 840, gy + 235), k.fill("#3E170C"))
    # a podium waiting for someone
    k.box(400, gy - 210, 280, 240, k.accent2, r=14)
    k.box(180, gy - 110, 220, 150, mix(k.accent2, k.bg, .25), r=14)
    k.box(680, gy - 70, 220, 110, mix(k.accent2, k.bg, .35), r=14)
    k.text("1", 540, gy - 90, 170, k.bg)
    k.text("2", 290, gy - 36, 100, k.bg)
    k.text("3", 790, gy - 14, 84, k.bg)
    f = s.at("footprints")
    k.line([(540, gy - 215), (540, gy - 560)], "#F4F6FA", 14)
    wv = [(540 + i * 24, gy - 550 + 12 * math.sin(t * 5 - i * .8) * i / 10) for i in range(11)]
    k.poly(wv + [(x, y + 150) for x, y in wv[::-1]], k.accent)
    k.text("YOU?", 662, gy - 474 + 6 * math.sin(t * 5 - 4), 92 * clamp(pop(t, s.at("grabs") - .1), .01, 1.2), k.bg)
    if t > f:                                            # a question of who goes first
        for i in range(4):
            q = pop(t, f + i * .1)
            if q > 0:
                put = (130 + i * 95, 1210 - i * 42 + (i % 2) * 34)
                k.c.drawOval(skia.Rect.MakeLTRB(put[0] - 20 * q, put[1] - 12 * q, put[0] + 34 * q, put[1] + 12 * q), k.fill("#5F2614"))
    k.tag("CLIMBED BY: NOBODY", W / 2, 285, 104, k.accent2, k.bg, scale=pop(t, .1), r=22)
