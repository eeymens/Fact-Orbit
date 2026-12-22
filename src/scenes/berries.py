"""Which fruits are berries? The answer is rude to strawberries."""
import math

import numpy as np
import skia

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene

RED, LEAF = "#E63946", "#3FA45B"


def put(k, x, y, s, rot=0.0):
    k.c.save()
    k.c.translate(x, y)
    k.c.rotate(rot)
    k.c.scale(s, s)


def face(k, x, y, s=1.0, t=0.0, mood=1):
    blink = .12 if (t * .7) % 1 > .94 else 1
    for sx in (-1, 1):
        k.c.drawOval(skia.Rect.MakeLTRB(x + sx * 34 * s - 9 * s, y - 13 * s * blink, x + sx * 34 * s + 9 * s, y + 13 * s * blink), k.fill("#3B1F2B"))
    if mood > 0:
        k.arc(x, y + 14 * s, 18 * s, 20, 140, "#3B1F2B", 7 * s)
    else:
        k.arc(x, y + 44 * s, 18 * s, 200, 140, "#3B1F2B", 7 * s)


def banana(k, x, y, s, rot=0.0, t=0.0, happy=True):
    put(k, x, y, s, rot)
    out_ = [(-190, -110), (-170, 10), (-90, 110), (30, 140), (140, 90), (196, -10), (150, -16), (80, 30), (0, 36), (-80, -10), (-130, -80), (-148, -130)]
    k.c.drawPath(k.curve(out_, True), k.fill("#FFD23F"))
    k.c.drawPath(k.curve([(-168, -70), (-120, 40), (-30, 96), (70, 88), (160, 26)]), k.pen("#E8AE1C", 12))
    k.poly([(-196, -112), (-146, -132), (-156, -176), (-184, -170)], "#8A6A2A")
    k.circle(182, -8, 17, "#6B4F1E")
    if happy:
        face(k, -30, 62, .8, t)
    k.c.restore()


def strawberry(k, x, y, s, t=0.0, mood=None, dots=1.0, a=1.0):
    put(k, x, y, s)
    body = [(0, 210), (-95, 130), (-160, 10), (-150, -90), (-70, -130), (0, -112), (70, -130), (150, -90), (160, 10), (95, 130)]
    k.c.drawPath(k.curve(body, True), k.fill(RED, a))
    k.c.drawPath(k.curve([(-120, -60), (-126, 0), (-100, 60)]), k.pen("#FF8088", 16, .8 * a))
    for px, py in SEEDS:
        k.c.save()
        k.c.translate(px, py)
        k.c.rotate(px * .14)
        k.c.drawOval(skia.Rect.MakeLTRB(-7, -12, 7, 12), k.fill("#FFE08A", dots * a))
        k.c.restore()
    for i in range(7):
        an = math.radians(-180 + i * 30)
        k.poly([(-26, -118), (26, -118), (math.cos(an) * 118, -112 + math.sin(an) * 62 + 22 * (abs(i - 3) < 3))], LEAF, a)
    k.line([(0, -120), (14, -178)], LEAF, 18, a)
    if mood is not None:
        face(k, 0, 0, 1.1, t, mood)
    k.c.restore()


SEEDS = [(-104, -60), (-52, -78), (52, -78), (104, -60), (-118, 0), (118, 0), (-80, 48), (80, 48), (-26, 78), (26, 78), (-54, 112), (54, 112), (0, 134), (0, -66), (-24, 165), (24, 165)]


def tomato(k, x, y, s, t=0.0):
    put(k, x, y, s)
    k.c.drawOval(skia.Rect.MakeLTRB(-130, -105, 130, 115), k.fill("#EF4B32"))
    k.c.drawOval(skia.Rect.MakeLTRB(-98, -72, -52, -30), k.fill("#FF9A84", .8))
    for i in range(5):
        a = math.radians(-162 + i * 36)
        k.poly([(-16, -96), (16, -96), (math.cos(a) * 86, -92 + math.sin(a) * 26 + 20)], LEAF)
    k.line([(0, -98), (6, -134)], LEAF, 14)
    face(k, 0, 10, .9, t)
    k.c.restore()


def grapes(k, x, y, s, t=0.0):
    put(k, x, y, s)
    k.line([(0, -120), (8, -166)], "#8A6A2A", 14)
    for row, n in enumerate((4, 3, 2, 1)):
        for i in range(n):
            px, py = (i - (n - 1) / 2) * 66, -80 + row * 58
            k.circle(px, py, 38, mix("#7B4BB3", "#9A66D6", (i + row) % 2))
            k.circle(px - 12, py - 12, 9, "#D9C2F5", .8)
    k.c.restore()


def pumpkin(k, x, y, s, t=0.0, smile=True):
    put(k, x, y, s)
    for sx, w, c in ((-1, 110, "#E8771A"), (1, 110, "#E8771A"), (-.55, 100, "#F58A25"), (.55, 100, "#F58A25"), (0, 84, "#FF9C38")):
        k.c.drawOval(skia.Rect.MakeLTRB(sx * 100 - w, -112, sx * 100 + w, 118), k.fill(c))
    k.poly([(-20, -104), (20, -104), (30, -160), (0, -154)], "#5E7F35")
    if smile:
        face(k, 0, 6, 1.1, t)
    k.c.restore()


def blossom(k, x, y, s, a=1.0, open_=1.0):
    put(k, x, y, s)
    for i in range(5):
        k.c.save()
        k.c.rotate(-90 + (i - 2) * 40 * open_)
        k.c.drawOval(skia.Rect.MakeLTRB(20, -58, 220, 58), k.fill(mix("#FF9EB8", "#FFD0DC", (i % 2) * .7), a))
        k.c.restore()
    k.c.restore()


@scene(lambda s: [(s.at("banana"), "pop", 1), (s.at("berry"), "ding", .7), (s.at("strawberry"), "pop", 1), (s.at("not"), "zap", .8)])
def berry_hook(k, t, s):
    k.sky("#FFFBEF", k.bg, "#FFE2B0")
    st, n = s.at("strawberry") - .1, s.at("not")
    up = smooth(t, st - .15, st + .2)
    y = lerp(690, 440, up)
    q = .86 + .14 * pop(t, 0)
    k.circle(W / 2, y, 330 * q, "#FFF0B8")
    banana(k, W / 2, y, lerp(1.7, 1.25, up) * q, 5 * math.sin(t * 3), t)
    size = lerp(130, 96, up)
    k.tag("BERRY", k.keep("BERRY", W / 2 + 230, size), y - lerp(330, 170, up), size, k.accent2, "#FFFFFF", scale=pop(t, s.at("berry")), rot=6, r=26)
    if up:
        yy = lerp(1500, 930, out(t, st - .1, st + .3))
        shake = 14 * math.sin(t * 60) * math.exp(-max(0, t - n) * 6) * (t > n)
        k.circle(W / 2, yy, 290, "#FFD9D4", up)
        strawberry(k, W / 2 + shake, yy, 1.15, t, 1 if t < n else -1)
        k.tag("NOT A BERRY", W / 2, yy + 205, 108, k.accent, "#FFFFFF", scale=pop(t, n), rot=-6, r=26)


@scene(lambda s: [(s.at("grow"), "whoosh", .8), (s.at("ovary"), "ding", .6), (s.at("one"), "pop", .9)])
def berry_rule(k, t, s):
    k.sky("#FFFBEF", k.bg, "#FFE2B0")
    o = s.at("ovary")
    gr = smooth(t, o + .1, s.d - .1)
    x, y = W / 2, 760
    k.line([(x, y + 60), (x - 10, 1235)], LEAF, 34)
    k.c.drawPath(k.curve([(x - 6, 1120), (x - 130, 1010), (x - 250, 1060), (x - 130, 1130)], True), k.fill(LEAF))
    blossom(k, x, y + 30, lerp(1.7, 1.2, gr), 1 - .85 * gr)
    k.line([(x, y - 30), (x, y - 230)], "#E7C94F", 22, 1 - gr)
    k.circle(x, y - 240, 30, "#F2B705", 1 - gr)
    for sx in (-1, 1):
        k.line([(x + sx * 40, y - 20), (x + sx * 96, y - 200)], "#F6DE86", 11, 1 - gr)
        k.circle(x + sx * 98, y - 208, 20, "#F2B705", 1 - gr)
    r = lerp(72, 240, gr)                                # the ovary itself
    k.circle(x, y + lerp(20, -20, gr), r, mix("#7CC45A", "#5B49B5", gr))
    k.circle(x - r * .3, y - 20 - r * .3, r * .2, "#FFFFFF", .35)
    for i in range(4):
        k.circle(x + (i - 1.5) * r * .3, y + lerp(24, 40, gr) + (i % 2) * r * .2, r * .09, "#FFF4DC", .9)
    hl = smooth(t, o - .15, o + .1)
    k.ring(x, y + lerp(20, -20, gr), r + 26 + 6 * math.sin(t * 8), k.accent, 12, hl, dash=(26, 22))
    k.tag("OVARY", k.keep("OVARY", x + 290, 80), y + 150, 80, k.accent, "#FFFFFF", scale=pop(t, o) * (1 - gr) if gr < 1 else 0, r=20)
    k.tag("1 FLOWER, 1 OVARY", W / 2, 290, 92, k.accent2, "#FFFFFF", scale=pop(t, s.at("one") - .05), r=24)


@scene(lambda s: [(s.at(w) - .05, "pop", 1) for w in ("bananas", "tomatoes", "grapes")] + [(s.at("pumpkin") - .05, "hit", .9), (s.at("pumpkin") + .15, "ding", .6)])
def berry_sort(k, t, s):
    k.sky("#FFFBEF", k.bg, "#FFE2B0")
    hits = [s.at("bananas"), s.at("tomatoes"), s.at("grapes"), s.at("pumpkin")]
    top = 940
    spots = [(270, top - 60, .95), (540, top - 110, 1.05), (800, top - 100, 1.1), (540, top - 330, 1.75)]
    fn = [lambda *a: banana(k, a[0], a[1], a[2], -8, t), lambda *a: tomato(k, *a, t), lambda *a: grapes(k, *a, t), lambda *a: pumpkin(k, *a, t)]
    k.box(110, top - 40, W - 220, 60, "#A86B34", r=10)
    thud = 26 * math.exp(-max(0, t - hits[3] - .1) * 7) * (t > hits[3] + .1)
    for i in (0, 1, 2, 3):
        h = hits[i] - .2
        if t > h:
            q = smooth(t, h, h + .25)
            x, y, sc = spots[i]
            fn[i](x, lerp(-260, y, q * q) + (thud if i < 3 else 0), sc)
    k.box(80, top + thud * .4, W - 160, 270, "#C98545", r=18)       # crate front
    for i in range(3):
        k.box(80, top + 12 + i * 88 + thud * .4, W - 160, 70, mix("#D99654", "#C98545", i / 3), r=10)
    k.text("BERRIES", W / 2, top + 135 + thud * .4, 150, "#FFF4DC", stroke=22, stroke_c="#8A5426")
    n = sum(t > h for h in hits)
    k.tag(f"{n} of 4", W / 2, 275, 100, k.accent2, "#FFFFFF", scale=pop(t, hits[0]) * (1 + .12 * math.exp(-min(abs(t - h) for h in hits) * 9)), r=24)


@scene(lambda s: [(s.at("base"), "pop", 1), (s.at("dots"), "whoosh", .8), (s.at("fruit"), "ding", .7), (s.at("seed"), "tick", 1.2)])
def berry_parts(k, t, s):
    k.sky("#FFFBEF", k.bg, "#FFE2B0")
    b, d, f, sd = s.at("swollen"), s.at("dots") - .15, s.at("fruit") - .1, s.at("seed") - .1
    z = smooth(t, d, d + .55)
    sc = lerp(2.05, 9.5, z)
    fx, fy = SEEDS[8]                                   # zoom into this dot
    x = W / 2 - fx * sc * z
    y = lerp(640, 700 - fy * sc, z)
    k.c.save()
    k.c.clipRect(skia.Rect.MakeWH(W, H))
    sq = 1 + .05 * math.sin(max(0, t - b) * 14) * math.exp(-max(0, t - b) * 3)
    strawberry(k, x, y, sc * (sq if z == 0 else 1), t)
    k.c.restore()
    if z < 1:
        q = pop(t, b) * (1 - z)
        k.arrow(800, 1130, 690, 850, k.ink, 14, clamp(q))
        k.tag("SWOLLEN FLOWER BASE", W / 2, 1180, 80, k.accent2, "#FFFFFF", scale=q, r=22)
    if z > .8:
        a = smooth(z, .8, 1)
        cx, cy = W / 2, 700
        k.c.drawOval(skia.Rect.MakeLTRB(cx - 150, cy - 250, cx + 150, cy + 250), k.fill("#FFE08A", a))
        k.c.drawOval(skia.Rect.MakeLTRB(cx - 100, cy - 210, cx - 40, cy - 60), k.fill("#FFF6D2", .8 * a))
        op = smooth(t, sd - .1, sd + .3)
        if op:                                          # cut it open, the seed is inside
            k.c.drawOval(skia.Rect.MakeLTRB(cx - 112, cy - 200, cx + 112, cy + 210), k.fill("#C98A3A", op))
            k.c.drawOval(skia.Rect.MakeLTRB(cx - 66, cy - 120, cx + 66, cy + 150), k.fill("#7A4B22", op))
            k.arrow(cx + 330, cy + 200, cx + 80, cy + 50, "#FFFFFF", 16, op)
            k.tag("SEED", cx + 330, cy + 250, 84, "#FFFFFF", k.ink, scale=pop(t, sd), r=20)
        else:
            face(k, cx, cy + 10, 1.7, t)
        k.tag("1 DOT = 1 FRUIT", cx, 280, 112, k.accent2, "#FFFFFF", scale=pop(t, f), r=26)


@scene(lambda s: [(s.at("crowd"), "bubble", 1.2), (s.at("one"), "pop", .8)])
def berry_end(k, t, s):
    k.sky("#FFFBEF", k.bg, "#FFE2B0")
    c, o = s.at("whole") - .1, s.at("pretending")
    burst = smooth(t, c, c + .4) * (1 - smooth(t, o, o + .55))
    x, y, sc = W / 2, 700, 1.95
    strawberry(k, x, y, sc, t, None, 0 if t > c else 1, 1 - .55 * burst)
    rng = np.random.default_rng(8)
    if t > c:
        for i, (px, py) in enumerate(SEEDS):
            r1, r2, r3 = rng.random(3)
            tx, ty = 130 + (i % 4) * 273 + 50 * (r1 - .5), 330 + (i // 4) * 235 + 50 * (r2 - .5)
            xx, yy = lerp(x + px * sc, tx, burst), lerp(y + py * sc, ty, burst)
            hop = 26 * abs(math.sin(t * 7 + r3 * 6)) * burst
            q = lerp(.16, .74, burst)
            put(k, xx, yy - hop, q)
            k.c.drawOval(skia.Rect.MakeLTRB(-80, -122, 80, 122), k.fill("#FFCF4D"))
            k.c.drawOval(skia.Rect.MakeLTRB(-52, -100, -18, -40), k.fill("#FFF0B8", .9))
            if burst > .3:
                face(k, 0, 10, 1.05, t + r1)
            k.c.restore()
    if t > o:
        q = smooth(t, o + .45, o + .6)
        k.c.save()
        if q:
            put(k, x, y, sc)
            for sx in (-1, 1):                          # sunglasses, very convincing
                k.box(sx * 52 - 40, -36, 80, 52, k.ink, q, r=16)
            k.line([(-20, -22), (20, -22)], k.ink, 10, q)
            k.arc(0, 30, 34, 20, 140, k.ink, 9, q)
            k.c.restore()
        k.c.restore()
        k.tag("TOTALLY 1 BERRY", W / 2, 275, 104, k.accent, "#FFFFFF", scale=pop(t, s.at("one") - .05), rot=-3, r=26)
