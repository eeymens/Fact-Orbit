"""Why the glow around a Martian sunset is blue: light meets very fine dust."""
import math

import numpy as np

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene


@scene(lambda s: [(s.at("dust"), "whoosh", .7), (s.at("blue"), "ding", .6), (s.at("red"), "pop", .8)])
def mars_scatter(k, t, s):
    dust, blue, red = s.at("dust"), s.at("blue"), s.at("red")
    k.sky("#2A1A16", "#4A2C20", "#1D1210")
    sx, sy, ex, ey = W / 2, 330, W / 2, 1130
    k.glow(sx, sy, 330, "#FFF4DA", .6)
    k.circle(sx, sy, 74, "#FFF8E8")
    k.text("SUN", sx, sy, 44, "#7A4A20")
    y0, y1 = 610, 760                                   # the dust layer
    a = smooth(t, dust - .2, dust + .3)
    rng = np.random.default_rng(8)
    k.box(0, y0 - 50, W, y1 - y0 + 100, "#C98A5A", .16 * a, r=0, blur=22)
    for x, y, r, ph in rng.random((70, 4)):
        k.circle(x * W + 12 * math.sin(t * .8 + ph * 20), lerp(y0 - 30, y1 + 30, y) + 7 * math.cos(t + ph * 30), 4 + r * 7, "#E0A878", .75 * a)
    k.tag("FINE DUST", 190, y0 - 86, 46, "#E0A878", k.bg, scale=pop(t, dust), f="Poppins-ExtraBold")

    def ray(ang, c, start, w, alpha=.9):
        g = smooth(t, start, start + .55)
        if g <= 0:
            return
        mx, my = W / 2, (y0 + y1) / 2
        L = 520
        k.line([(mx, my), (mx + math.sin(ang) * L * g, my + math.cos(ang) * L * g)], c, w, alpha)
        for i in range(5):                              # light moving along the ray
            u = ((t * .9 + i / 5) % 1) * g
            k.circle(mx + math.sin(ang) * L * u, my + math.cos(ang) * L * u, w * .8, "#FFFFFF", .55 * g)

    g0 = smooth(t, 0, .5)
    k.line([(sx, sy + 95), (sx, lerp(sy + 95, (y0 + y1) / 2, g0))], "#FFF4DA", 26, .85)
    for d in (-.95, -.62, .62, .95, -.3, .3):
        ray(d, "#FF9A4A", red - .1 + abs(d) * .15, 10)
    for d in (-.13, 0, .13):
        ray(d, "#5CB8FF", blue - .15, 18)
    if t > blue:
        k.glow(W / 2, 1050, 260, "#5CB8FF", .5 * smooth(t, blue, blue + .5))
    k.c.save()                                           # the rover watching
    k.c.translate(ex, ey)
    k.poly([(-600, 66), (-200, 40), (150, 58), (600, 36), (600, 900), (-600, 900)], "#5A2F1E")
    k.box(-64, -10, 128, 38, k.ink, r=8)
    for wx in (-50, 0, 50):
        k.circle(wx, 42, 18, "#2A1A16")
        k.ring(wx, 42, 18, k.ink, 6)
    k.line([(28, -10), (28, -62)], k.ink, 9)
    k.box(6, -88, 46, 30, k.ink, r=7)
    k.c.restore()
