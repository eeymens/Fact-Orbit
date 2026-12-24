"""A recipe book for the night sky."""
import math

import numpy as np

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .props import at, oval

RED, ORANGE, YELLOW, GREEN, BLUE = "#FF3B4E", "#FF8C2E", "#FFE14A", "#4BE07A", "#3F7BFF"


def burst(k, x, y, r, c, u, seed=1, n=26, w=7):
    """A shell opening: u runs from 0 (bang) to 1 (gone)."""
    if not 0 < u < 1:
        return
    g, fade = 1 - (1 - u) ** 3, 1 - smooth(u, .55, 1)
    rng = np.random.default_rng(seed)
    k.glow(x, y, r * 1.2, c, .35 * fade)
    if u < .16:
        k.circle(x, y, r * .3 * (1 - u / .16), "#FFFFFF")
    for i in range(n):
        a = i / n * math.tau + rng.uniform(-.08, .08)
        L = r * rng.uniform(.75, 1.05)
        fall = 90 * u * u
        p = [(x + math.cos(a) * L * v, y + math.sin(a) * L * v + fall * v) for v in (g * .45, g * .75, g)]
        k.line(p, c, w, .75 * fade)
        k.circle(*p[-1], w * 1.1, mix(c, "#FFFFFF", .6), fade * (.6 + .4 * math.sin(u * 60 + i)))
        if i % 2 == 0:
            q = (x + math.cos(a + .1) * L * .55 * g, y + math.sin(a + .1) * L * .55 * g + fall * .5)
            k.circle(*q, w * .8, c, fade)


def city(k, y=1170, seed=8):
    rng = np.random.default_rng(seed)
    x = -20
    while x < W + 20:
        w, h = int(rng.integers(70, 140)), int(rng.integers(60, 230))
        k.box(x, y - h, w, H, "#120A22")
        for i in range(int(h / 44)):
            for j in range(int(w / 36)):
                if rng.random() < .45:
                    k.box(x + 14 + j * 34, y - h + 18 + i * 42, 13, 18, "#FFD98A", .55)
        x += w + 4
    k.box(0, y, W, H, "#120A22")


def night(k, t):
    k.sky("#05030F", k.bg, "#22103C")
    k.stars(191, 90, .6, t)


@scene(lambda s: [(.05, "thunder", .5), (s.at("color") - .1, "pop", .9), (s.at("metal") - .05, "hit", 1.1)])
def fw_hook(k, t, s):
    night(k, t)
    m = s.at("metal") - .05
    for i, (x, y, r, c, t0) in enumerate(((300, 560, 300, RED, -.12), (790, 440, 270, GREEN, .3), (520, 800, 280, YELLOW, .75), (860, 830, 230, BLUE, 1.15), (220, 880, 220, ORANGE, 1.5), (620, 480, 320, RED, 1.95))):
        burst(k, x, y, r, c, (t - t0) / 1.7, i)
    city(k)
    if t > m:
        q = pop(t, m)
        with at(k, W / 2, 660, q, -4):
            k.box(-330, -140, 660, 280, "#8E97A8", r=20)
            k.box(-330, -140, 660, 40, "#C7CEDA", r=20)
            k.box(-330, 100, 660, 40, "#5D6576", r=20)
            for sx in (-1, 1):
                for sy in (-1, 1):
                    k.circle(sx * 285, sy * 95, 19, "#5D6576")
            k.text("METAL", 0, 4, 210, "#20242E", fit=560)


@scene(lambda s: [(s.at(w) - .05, "pop", 1.1) for w in ("red", "orange", "yellow", "green")])
def fw_colors(k, t, s):
    night(k, t)
    rows = [("STRONTIUM", "Sr", RED, "strontium", "red"), ("CALCIUM", "Ca", ORANGE, "calcium", "orange"),
            ("SODIUM", "Na", YELLOW, "sodium", "yellow"), ("BARIUM", "Ba", GREEN, "barium", "green")]
    for i, (name, sym, c, w, cw) in enumerate(rows):
        a, b = s.at(w) - .15, s.at(cw) - .05
        q = pop(t, a)
        if q <= 0:
            continue
        y = 330 + i * 250
        on = smooth(t, b, b + .12)
        with at(k, 165, y, q):
            k.box(-95, -95, 190, 190, mix("#4A4458", c, on), r=22)
            k.text(sym, 0, 4, 120, "#FFFFFF" if not on else "#120A22", own=True)
        k.text(name, 300, y, 88, mix("#A79FBC", c, on), clamp(q), align="l", fit=430)
        if t > b:
            u = (t - b) / 1.3
            burst(k, 880, y, 165, c, clamp(u, .01, .52) if u > .52 else max(u, .01), i + 20, 20, 7)


@scene(lambda s: [(s.at("heat"), "whoosh", .7), (s.at("extra") - .1, "bubble", 1.1), (s.at("fall") - .05, "whoosh", .9), (s.at("light") - .1, "ding", 1.1)])
def fw_electron(k, t, s):
    night(k, t)
    h, ex, fa, li = (s.at(w) - .1 for w in ("heat", "extra", "fall", "light"))
    cx, cy, r1, r2 = W / 2, 730, 215, 395
    fl = smooth(t, h, h + .3) * (1 - smooth(t, fa - .2, fa))
    for i in range(7):                                    # flames below
        x = 180 + i * 120
        hh = (210 + 60 * math.sin(t * 13 + i * 2)) * fl
        if hh > 5:
            k.poly([(x - 75, 1270), (x + 75, 1270), (x + 12 * math.sin(t * 9 + i), 1270 - hh)], ORANGE, .85, blur=6)
            k.poly([(x - 38, 1270), (x + 38, 1270), (x, 1270 - hh * .55)], YELLOW, .9, blur=4)
    for r in (r1, r2):
        k.ring(cx, cy, r, "#7E70A8", 6, .8, dash=(4, 18))
    for i in range(9):
        a = i * 2.4
        k.circle(cx + math.cos(a) * 38 * math.sqrt(i) * .72, cy + math.sin(a) * 38 * math.sqrt(i) * .72, 31, RED if i % 2 else "#B9C2D4")
    up = pop(t, ex, .45) * (1 - smooth(t, fa, li))
    r = lerp(r1, r2, up)
    a = t * 2.6 - 1
    x, y = cx + math.cos(a) * r, cy + math.sin(a) * r
    k.glow(x, y, 100, k.accent2, .8)
    k.circle(x, y, 34, k.accent2)
    k.text("-", x, y - 2, 60, "#FFFFFF")
    if t > li:                                            # the photon flies off
        v = t - li
        an = li * 2.6 - 1
        d = 150 + v * 700
        pts = [(cx + math.cos(an) * (r1 + d * q) - math.sin(an) * 26 * math.sin(q * 26 - t * 20), cy + math.sin(an) * (r1 + d * q) + math.cos(an) * 26 * math.sin(q * 26 - t * 20)) for q in np.linspace(.15, 1, 40)]
        k.line(pts, RED, 15)
        k.glow(cx, cy, 700, RED, .5 * (1 - smooth(t, li, li + .8)))
        k.tag("LIGHT!", W / 2, 262, 130, RED, "#FFFFFF", scale=pop(t, li), r=16)
    elif t > ex:
        k.tag("EXTRA ENERGY", W / 2, 262, 104, ORANGE, "#120A22", scale=pop(t, ex), r=16)


@scene(lambda s: [(s.at("blue") - .05, "ding", .9), (s.at("copper"), "pop", .8), (s.at("temperature"), "tick", 1.2), (s.at("pale"), "hit", .8)])
def fw_blue(k, t, s):
    night(k, t)
    b, c, j, p = s.at("blue") - .1, s.at("copper") - .1, s.at("just") - .1, s.at("miss") - .05
    pale = smooth(t, p, s.at("pale"))
    col = mix(BLUE, "#C9D6F2", pale)
    u = ((t - b) % 1.9) / 1.9
    burst(k, 430, 590, 330, col, max(.01, u if t < p else .3 + .25 * smooth(t, p, s.d)), 5, 30, 9)
    if t > c:
        q = pop(t, c)
        with at(k, 175, 1010, q):
            k.box(-95, -95, 190, 190, col, r=22)
            k.text("Cu", 0, 4, 120, "#FFFFFF")
        k.text("COPPER", 300, 1010, 100, col, clamp(q), align="l", fit=420)
    # thermometer with a very thin good zone
    x, y0, y1 = 900, 400, 1010
    k.box(x - 48, y0 - 50, 96, y1 - y0 + 100, "#F3EEFF", r=48)
    k.circle(x, y1 + 70, 82, "#F3EEFF")
    k.circle(x, y1 + 70, 60, RED)
    good = y0 + 235
    k.box(x - 34, good - 26, 68, 52, "#8FB2FF", r=6)
    if t < j:
        lv = lerp(y1, y1 - 140, clamp(t / max(.1, j)))
    elif t < p:
        lv = lerp(y1 - 140, good, out(t, j, j + .7)) + 5 * math.sin(t * 9)
    else:
        lv = lerp(good, y0 - 10, out(t, p, p + .5))
    k.box(x - 20, lv, 40, y1 + 70 - lv, RED, r=20)
    tag, tc = ("TOO COLD", "#8FA0C8") if t < j + .35 else ("JUST RIGHT", BLUE) if t < p + .15 else ("TOO HOT", RED)
    if t > j - .4 or t < 0:
        k.tag(tag, W / 2, 262, 100, tc, "#FFFFFF", scale=pop(t, j - .4), r=16)


@scene(lambda s: [(.1, "thunder", .4), (s.at("deep"), "ding", .8), (s.at("nailed"), "hit", 1), (s.at("chemistry"), "pop", 1)])
def fw_end(k, t, s):
    night(k, t)
    d, n = s.at("deep") - .15, s.at("nailed") - .05
    for i, (x, y, r, c, t0) in enumerate(((230, 500, 210, RED, .05), (860, 470, 220, YELLOW, .5), (250, 860, 190, GREEN, 1.0))):
        burst(k, x, y, r, c, (t - t0) / 1.6, i + 40)
    for j in range(3):
        burst(k, W / 2 + (j - 1) * 24, 650 + 20 * j, 390, BLUE, (t - d - j * .9) / 2.2, 50 + j, 34, 10)
    city(k, 1190)
    for i, x in enumerate((330, 440)):                    # two people looking up
        k.circle(x, 1085, 34, "#3A2A5E")
        k.box(x - 42, 1118, 84, 130, "#3A2A5E", r=26)
    k.tag("10/10", 760, 1085, 150, BLUE, "#FFFFFF", scale=pop(t, n), rot=-6, r=18)
