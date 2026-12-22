"""The last scene: what should the next video be about? Four drawings, so neighbouring videos never end alike.

params: ideas = 3 short examples of what a viewer could write
"""
import math

import skia

from ..kit import W, lerp, mix, out, pop, typeface
from . import scene


def beats(s):
    """When each idea shows up: spread over the first two thirds of the scene."""
    n = len(s.p["ideas"])
    return [.25 + s.d * .55 * i / n for i in range(n)]


def pops(s):
    return [(b, "pop", .8) for b in beats(s)] + [(s.d * .72, "ding", .5)]


def back(k):
    k.sky(mix(k.bg, k.accent2, .26), k.bg, mix(k.bg, k.accent, .10))


def on(k, c):
    """Black or white, whichever reads better on colour c."""
    return "#121212" if .3 * c[0] + .59 * c[1] + .11 * c[2] > 140 else "#FFFFFF"


def bubble(k, x, y, w, h, c, a=1.0, side=-1):
    """Speech bubble centred on x, y with its tail at the lower left (-1) or lower right (1)."""
    k.poly([(x + side * (w / 2 - 95), y + h / 2 - 6), (x + side * (w / 2 - 35), y + h / 2 - 6), (x + side * (w / 2 - 25), y + h / 2 + 46)], c, a)
    k.box(x - w / 2, y - h / 2, w, h, c, a, r=min(h / 2, 48))


@scene(pops)
def ask_typing(k, t, s):
    """A comment being typed, wiped and typed again."""
    back(k)
    ideas, bs = s.p["ideas"], beats(s)
    q = pop(t, 0, .4)
    k.text("NEXT VIDEO?", W / 2, 380, 150, k.accent, scale=q, fit=900)
    k.c.save()
    k.c.translate(W / 2, 760)
    k.c.scale(.9 + .1 * q, .9 + .1 * q)
    paper = mix(k.ink, "#FFFFFF", .8) if sum(k.ink) > 380 else (255, 255, 255)
    bubble(k, 0, 0, 900, 330, paper)
    i = max((n for n, b in enumerate(bs) if t >= b), default=0)
    idea = k.tr(ideas[i])
    stop = bs[i + 1] if i + 1 < len(bs) else s.d + 9
    step = min(.055, (stop - bs[i]) * .5 / len(idea))
    n = int(max(0, t - bs[i]) / step)
    if t > stop - .16:
        n = int(len(idea) * (stop - t) / .16)            # wiped before the next idea
    txt = idea[:max(0, n)]
    size = min(112, 112 * 760 / max(1, k.width(ideas[i], 112)))
    w = skia.Font(typeface(k.look["display"]), size).measureText(txt)
    k.text(txt, -390, 0, size, "#1A1A1A", align="l", own=True)
    if math.sin(t * 9) > -.2:
        k.box(-380 + w, -size * .5, 9, size, k.accent2, r=4)
    k.c.restore()
    k.tag("COMMENT IT", W / 2, 1080, 84, k.accent2, on(k, k.accent2), scale=pop(t, s.d * .72), rot=-3, r=24)


@scene(pops)
def ask_bubbles(k, t, s):
    """Ideas arrive as a pile of comments, the last one is still empty."""
    back(k)
    bs = beats(s)
    cs = [k.accent2, mix(k.accent, k.ink, .55), k.accent2]
    k.text("WHAT'S NEXT?", W / 2, 300, 140, k.accent, scale=pop(t, 0, .4), fit=900)
    lift = 0
    for b in bs[1:] + [s.d * .72]:
        lift += out(t, b - .05, b + .25)
    rows = [(idea, b, cs[i % 3]) for i, (idea, b) in enumerate(zip(s.p["ideas"], bs))]
    for i, (idea, b, c) in enumerate(rows):
        g = pop(t, b, .32)
        if g <= 0:
            continue
        side = -1 if i % 2 == 0 else 1
        w = min(820, k.width(idea, 88) + 130)
        x, y = W / 2 + side * (W / 2 - 80 - w / 2), 1130 - (lift - i) * 205
        k.c.save()
        k.c.translate(x + side * w / 2, y + 80)
        k.c.scale(g, g)
        k.c.translate(-x - side * w / 2, -y - 80)
        bubble(k, x, y, w, 150, c, side=side)
        k.text(idea, x, y, 88, on(k, c), fit=w - 90)
        k.c.restore()
    g, side = pop(t, s.d * .72, .35), -1 if len(rows) % 2 == 0 else 1
    if g > 0:
        x = W / 2 + side * 250
        k.c.save()
        k.c.translate(x, 1130)
        k.c.scale(g, g)
        bubble(k, 0, 0, 400, 160, k.accent, side=side)
        k.text("YOU?", 0, 0, 96, on(k, k.accent), fit=330)
        k.c.restore()


@scene(pops)
def ask_orbit(k, t, s):
    """Ideas circle a question mark."""
    back(k)
    k.stars(s.episode["number"], 60, .6, t)
    x, y, q = W / 2, 700, pop(t, 0, .45)
    k.glow(x, y, 520, k.accent, .35 * q)
    tilt = -.16

    def place(i):
        an = .9 + i * math.tau / 3 + t * .75
        ex, ey = 350 * math.cos(an), 250 * math.sin(an)
        return x + ex * math.cos(tilt) - ey * math.sin(tilt), y + ex * math.sin(tilt) + ey * math.cos(tilt), math.sin(an)

    k.c.save()
    k.c.translate(x, y)
    k.c.rotate(math.degrees(tilt))
    k.c.drawOval(skia.Rect.MakeLTRB(-350, -250, 350, 250), k.pen(k.ink, 5, .35 * q, dash=(4, 22)))
    k.c.restore()
    ideas = [(place(i), idea, b, i) for i, (idea, b) in enumerate(zip(s.p["ideas"], beats(s)))]

    def draw(front):
        for (px, py, z), idea, b, i in ideas:
            if (z > 0) == front:
                size = 64 + 12 * z
                half = (k.width(idea, size) + size) / 2
                px = min(max(px, 40 + half), W - 40 - half)
                c = k.accent2 if i % 2 == 0 else k.ink
                k.tag(idea, px, py, size, c, on(k, c), scale=pop(t, b), r=22)

    draw(False)
    k.circle(x, y, 170 * q, k.accent)
    k.circle(x - 55 * q, y - 60 * q, 40 * q, "#FFFFFF", .3)
    k.text("?", x, y, 250, on(k, k.accent), scale=q * (1 + .05 * math.sin(t * 6)))
    draw(True)
    k.text("PICK THE NEXT ONE", W / 2, 250, 100, k.ink, scale=pop(t, .1, .4), fit=900)
    k.tag("COMMENTS", W / 2, 1140, 84, k.accent, on(k, k.accent), scale=pop(t, s.d * .72), rot=-3, r=24)


@scene(lambda s: [(b, "tick", 1) for b in beats(s)] + [(s.d * .72, "ding", .6)])
def ask_reel(k, t, s):
    """A slot machine rolls through ideas and stops on an empty line."""
    back(k)
    bs = beats(s) + [s.d * .72]
    items = s.p["ideas"] + ["_ _ _ _ _"]
    pos = sum(out(t, b - .05, b + .3) for b in bs[1:])
    q = pop(t, 0, .4)
    k.text("NEXT VIDEO:", W / 2, 400, 130, k.ink, scale=q, fit=900)
    x0, y0, w, h = 80, 560, W - 160, 400
    k.box(x0 - 22, y0 - 22, w + 44, h + 44, k.accent, r=70)
    k.box(x0, y0, w, h, mix(k.bg, "#000000", .35) if sum(k.bg) < 380 else (255, 255, 255), r=52)
    k.c.save()
    k.c.clipRect(skia.Rect.MakeXYWH(x0, y0 + 14, w, h - 28))
    for i, idea in enumerate(items):
        d = i - pos
        if abs(d) < 1.3:
            c = k.accent if i == len(items) - 1 else k.ink
            k.text(idea, W / 2, y0 + h / 2 + d * 260, lerp(130, 92, min(1, abs(d))), c, lerp(1, .25, min(1, abs(d))), fit=w - 110,
                   own=i == len(items) - 1)
    k.c.restore()
    for sx in (-1, 1):
        k.poly([(W / 2 + sx * (w / 2 + 22), y0 + h / 2 - 40), (W / 2 + sx * (w / 2 + 22), y0 + h / 2 + 40), (W / 2 + sx * (w / 2 - 30), y0 + h / 2)], k.accent2)
    k.tag("YOU DECIDE", W / 2, 1120, 92, k.accent2, on(k, k.accent2), scale=pop(t, s.d * .72), rot=-3, r=24)
