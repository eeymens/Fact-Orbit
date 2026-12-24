"""A tour of the only square factory in nature."""
import math

import numpy as np

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .props import at, land, oval

POOP, DARK, LIGHT = "#7A4B25", "#56321A", "#A06A38"


def cube(k, x, y, s, rot=0.0, a=1.0, face=False, edge=False):
    """An isometric brown cube, s = edge."""
    with at(k, x, y, s / 100, rot):
        k.poly([(0, -100), (88, -54), (0, -8), (-88, -54)], LIGHT, a)
        k.poly([(-88, -54), (0, -8), (0, 92), (-88, 46)], POOP, a)
        k.poly([(88, -54), (0, -8), (0, 92), (88, 46)], DARK, a)
        for px, py in ((-60, 0), (-30, 40), (-52, 28), (40, 30), (62, -6), (24, 50)):
            k.circle(px, py, 6, "#C69355", .7 * a)
        if edge:                                          # a seam, so a wall still reads as single cubes
            k.line([(-88, -54), (0, -100), (88, -54), (88, 46), (0, 92), (-88, 46), (-88, -54), (0, -8), (88, -54)], "#3B2110", 9)
        if face:
            for d in (-1, 1):
                k.circle(-44 + d * 17, 8, 9, "#FFFFFF", a)
                k.circle(-43 + d * 17, 10, 5, "#1B1B1B", a)


def wombat(k, x, y, s, t=0.0, blink=0.0, face=1):
    """Seen from the side, nose to the right when face is 1. Stands on y."""
    with at(k, x, y, s * face, 0, s):
        b = 5 * math.sin(t * 3)
        for lx in (-165, -95, 85, 150):
            k.box(lx - 30, -86, 62, 88, "#6E5443", r=24)
            k.box(lx - 30, -22, 74, 24, "#4A372B", r=12)
        k.c.drawPath(k.curve([(-265, -190 + b), (-190, -320 + b), (0, -352 + b), (160, -318 + b), (235, -200 + b), (150, -70), (-60, -52), (-220, -84)], True), k.fill("#8B6B55"))
        k.c.drawPath(k.curve([(-190, -118), (-60, -84), (120, -92), (60, -54), (-90, -46)], True), k.fill("#A58570"))
        hx, hy = 262, -238 + b * 1.4
        k.c.drawPath(k.curve([(hx - 82, hy - 70), (hx - 70, hy - 132), (hx - 40, hy - 138), (hx - 12, hy - 92)], True), k.fill("#6E5443"))
        k.c.drawPath(k.curve([(hx + 8, hy - 94), (hx + 26, hy - 138), (hx + 54, hy - 130), (hx + 64, hy - 72)], True), k.fill("#6E5443"))
        oval(k, hx, hy, 122, 104, "#967560")
        oval(k, hx + 78, hy + 26, 62, 52, "#B0917B")
        oval(k, hx + 104, hy + 4, 32, 24, "#2A1C16")
        k.arc(hx + 72, hy + 38, 26, 20, 110, "#2A1C16", 6)
        k.c.save()
        k.c.translate(hx + 14, hy - 22)
        k.c.scale(1, max(.1, 1 - blink))
        k.circle(0, 0, 17, "#1B120D")
        k.circle(5, -6, 6, "#FFFFFF")
        k.c.restore()


def outback(k, t, y=1130):
    k.sky("#8FD3E8", "#CFEBDD", "#F6DDA6", stops=[0, .4, .62])
    k.circle(880, 330, 92, "#FFF3C4")
    k.poly([(-40, y - 60), (180, y - 250), (560, y - 270), (720, y - 60)], "#D9774B", .8)
    k.poly([(-40, y - 60), (180, y - 250), (240, y - 250), (120, y - 60)], "#C2613A", .8)
    land(k, y - 40, "#E3A95F", 16, 2)
    land(k, y + 40, "#D08F45", 14, 5)


@scene(lambda s: [(s.at("animal"), "pop", .8), (s.at("shaped") - .25, "bubble", 1), (s.at("shaped"), "bubble", 1), (s.at("cubes") - .05, "hit", 1)])
def wom_hook(k, t, s):
    outback(k, t)
    c = s.at("cubes") - .05
    wombat(k, 545, 1120, 1.32, t, blink=clamp(1 - abs(t - .9) * 14), face=1)
    q = s.at("poop") - .1
    for i in range(3):
        d = q + i * .28
        if t > d:
            u = clamp((t - d) / .3)
            cube(k, 118 + i * 12 - 30 * (i == 1), lerp(860, 1180 - i * 128, u * u), 92, (1 - u) * 50, face=t > c and i == 2)
    k.tag("100% REAL", 700, 290, 110, k.accent, "#FFFFFF", scale=pop(t, c), rot=5, r=22)


@scene(lambda s: [(s.at("wombat"), "ding", .6), (s.at("100") - .1, "whoosh", .8), (s.at("day"), "hit", .9), (s.at("nobody"), "tick", 1)])
def wom_count(k, t, s):
    outback(k, t, 1190)
    a, n = s.at("wombat") - .15, s.at("100") - .3
    z = smooth(t, n - .2, n + .2)
    wombat(k, lerp(500, 235, z), 1180, lerp(1.4, .68, z), t)
    k.tag("WOMBAT", W / 2, 285, 130, k.accent2, "#FFFFFF", scale=pop(t, a) * (1 - z), r=24)
    if z > 0:
        rng, tot = np.random.default_rng(9), 100
        num = int(tot * smooth(t, n, s.at("day") + .1))
        for i in range(num):                              # a neat stack of 100
            r, c = divmod(i, 10)
            x, y = 543 + c * 53, 1150 - r * 46
            cube(k, x, y, 30 * (1 + .4 * (1 - clamp((num - i) / 4))), rng.uniform(-7, 7), edge=True)
        k.tag(f"TODAY: {num}", W / 2, 285, 126, k.accent, "#FFFFFF", scale=clamp(z * 1.0, 0, 1), r=24)


@scene(lambda s: [(s.at("pipe"), "pop", .8), (s.at("stiff"), "tick", 1.2), (s.at("stretchy"), "bubble", 1), (s.at("squeeze"), "heart", 1.2), (s.at("corners"), "ding", .9)])
def wom_gut(k, t, s):
    """A slice through the gut: stiff bands squeeze late, stretchy ones early."""
    k.sky("#F2B8A0", "#E7957D", "#D97C68")
    p, st, sr, sq, co = (s.at(w) - .1 for w in ("pipe", "stiff", "stretchy", "squeeze", "corners"))
    cx, cy, q = W / 2, 740, pop(t, .05, .5)
    amt = smooth(t, sq, co)                               # circle -> rounded square
    beat = .5 + .5 * math.sin(t * 7)
    R = 345 * q
    out_, inn, slab = [], [], []
    for i in range(96):
        a = i / 96 * math.tau
        sqr = 1 / max(abs(math.cos(a)), abs(math.sin(a)))
        shape = lerp(1, min(sqr, 1.30), amt * .92)
        w = -.035 * math.cos(a * 4) * beat * smooth(t, sq - .1, sq)
        out_.append((cx + math.cos(a) * R * (1 + w), cy + math.sin(a) * R * (1 + w)))
        inn.append((cx + math.cos(a) * R * .70 * (shape * .9 + w), cy + math.sin(a) * R * .70 * (shape * .9 + w)))
        slab.append((cx + math.cos(a) * R * .60 * (shape * .92 + w), cy + math.sin(a) * R * .60 * (shape * .92 + w)))
    k.poly(out_, "#B2423F")
    for i in range(4):                                    # two stiff walls, two stretchy ones
        stiff = i % 2 == 0
        on = pop(t, st if stiff else sr)
        if on <= 0:
            continue
        c = "#5B2333" if stiff else "#FFB3A0"
        n0 = i * 24 - 8
        band = [out_[(n0 + j) % 96] for j in range(17)] + [inn[(n0 + 16 - j) % 96] for j in range(17)]
        k.poly(band, c, clamp(on))
    k.poly(inn, "#F6C9B4")
    k.poly(slab, POOP)
    for px, py in ((-90, -40), (60, -90), (20, 60), (-50, 90), (110, 40), (-110, 50), (90, 110), (-20, -120)):
        k.circle(cx + px * q, cy + py * q, 11, LIGHT)
    if t > sq:
        for i in range(4):
            a = i * math.pi / 2
            f = 60 * beat
            k.arrow(cx + math.cos(a) * (R + 130 + 10), cy + math.sin(a) * (R + 130), cx + math.cos(a) * (R + 95 - f), cy + math.sin(a) * (R + 95 - f), k.ink, 18)
    k.tag("STIFF", 275, 285, 96, "#5B2333", "#FFFFFF", scale=pop(t, st), r=22)
    k.tag("STRETCHY", 760, 285, 96, "#FFB3A0", k.ink, scale=pop(t, sr), r=22)
    if t > co:
        e = pop(t, co)
        for dx in (-1, 1):
            for dy in (-1, 1):
                k.ring(cx + dx * R * .60, cy + dy * R * .60, 46 * e, k.accent, 12)


@scene(lambda s: [(s.at("40,000") - .1, "whoosh", .8), (s.at("squeezes"), "heart", 1), (s.at("10"), "ding", .8)])
def wom_long(k, t, s):
    k.sky("#F2B8A0", "#E7957D", "#D97C68")
    a, b = s.at("40,000") - .15, s.at("10") - .15
    pts = []                                              # a long folded pipe
    rows = 5
    for r in range(rows):
        xs = [170, 910] if r % 2 == 0 else [910, 170]
        for j in range(13):
            pts.append((lerp(xs[0], xs[1], j / 12), 520 + r * 150))
        if r < rows - 1:
            sx = 1 if r % 2 == 0 else -1
            for j in range(1, 7):
                an = -math.pi / 2 + math.pi * j / 7
                pts.append((xs[1] + sx * math.cos(an) * 75, 595 + r * 150 + math.sin(an) * 75))
    k.c.drawPath(k.curve(pts), k.pen("#8E2F34", 118))
    k.c.drawPath(k.curve(pts), k.pen("#F6A48F", 94))
    n = len(pts)
    for i in range(0, n - 1, 2):                          # rings of muscle rippling along
        v = .5 + .5 * math.sin(t * 9 - i * .8)
        x, y = pts[i]
        dx, dy = pts[i + 1][0] - x, pts[i + 1][1] - y
        L = math.hypot(dx, dy) or 1
        h = 46 - 14 * v
        k.line([(x - dy / L * h, y + dx / L * h), (x + dy / L * h, y - dx / L * h)], "#D4604F", 9 + 7 * v, .8)
    for i in range(6):                                    # cargo gets squarer on the way
        u = ((t * .10 + i / 6) % 1) * (n - 2)
        j, f = int(u), u % 1
        x, y = lerp(pts[j][0], pts[j + 1][0], f), lerp(pts[j][1], pts[j + 1][1], f)
        sq = u / n
        k.box(x - 28, y - 28, 56, 56, POOP, r=lerp(28, 5, sq))
    cnt = int(40000 * smooth(t, a, s.at("squeezes") + .1))
    k.text(f"{cnt:,}", W / 2, 290, 170, k.ink, scale=pop(t, a))
    k.text("SQUEEZES", W / 2, 412, 72, k.ink, clamp(pop(t, a)))
    k.tag("10 METERS", W / 2, 1235, 96, k.accent2, "#FFFFFF", scale=pop(t, b), r=22)


@scene(lambda s: [(s.at("territory"), "ding", .6), (s.at("cube"), "hit", .9), (s.at("rolls") - .1, "whoosh", 1.1)])
def wom_rock(k, t, s):
    outback(k, t, 1230)
    tr, c, b, r = s.at("territory") - .1, s.at("cube") - .15, s.at("ball") - .15, s.at("rolls") - .1
    k.c.drawPath(k.curve([(120, 1240), (210, 960), (420, 880), (700, 900), (930, 1060), (1010, 1240)]), k.fill("#8D7F74"))
    k.c.drawPath(k.curve([(210, 960), (420, 880), (700, 900), (640, 960), (400, 965)], True), k.fill("#A99A8D"))
    k.line([(300, 1060), (420, 1010), (470, 1080)], "#75685E", 8)
    wombat(k, 200, 1262, .52, t)
    fl = pop(t, tr)
    k.tag("MY ROCK", W / 2, 285, 128, k.accent2, "#FFFFFF", scale=fl, r=24)
    if t > c:
        u = clamp((t - c) / .22)
        cube(k, 440, lerp(500, 838, u * u), 120, 0, face=True)
    if t > b:
        u = clamp((t - b) / .22)
        x, y, a = 690, lerp(500, 842, u * u), 0
        if t > r:
            v = (t - r)
            x, y, a = 690 + 330 * v + 300 * v * v, 842 + 60 * v + 420 * v * v, v * 420
        with at(k, x, y, 1, a):
            k.circle(0, 0, 66, POOP)
            k.circle(-22, -24, 13, LIGHT)
            k.circle(26, 14, 10, LIGHT)
            for d in (-1, 1):
                k.circle(d * 18, -2, 11, "#FFFFFF")
                k.circle(d * 18, 0, 6, "#1B1B1B")
