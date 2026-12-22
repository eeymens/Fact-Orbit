"""A drawn tardigrade: floats, orbits, dries into a tun, survives, walks off."""
import math

import numpy as np

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth, sphere
from . import scene

BODY, BODY2, DARK = "#E9B98A", "#F6D6B2", "#8A5A3C"


def bear(k, x, y, s, t, walk=0.0, curl=0.0, rot=0.0, wet=1.0, happy=True):
    """curl 0 = awake, 1 = tun. wet 0 turns it dull and dry."""
    b, b2 = mix("#A08B78", BODY, wet), mix("#B8A693", BODY2, wet)
    k.c.save()
    k.c.translate(x, y)
    k.c.rotate(rot)
    k.c.scale(s, s)
    L = 1 - curl
    segs = [(-150 * L - 0, 92), (-62 * L, 116), (34 * L, 122), (126 * L, 108)]
    for i, (sx, r) in enumerate(segs):                       # eight stubby legs, four in view plus four behind
        for back in (1, 0):
            ph = t * 7 * walk + i * 1.5 + back * math.pi
            lx = sx + back * 26 + math.sin(ph) * 22 * walk
            ly = 88 * L + 34 - max(0, math.cos(ph)) * 20 * walk
            if L > .15:
                k.line([(sx + back * 20, 50), (lx, ly + 30 * L)], mix(b, "#000", .16 if back else .04), 46 * L + 4)
                for c in (-1, 0, 1):
                    k.line([(lx + c * 9, ly + 46 * L), (lx + c * 14, ly + 64 * L)], DARK, 5, L)
    for i, (sx, r) in enumerate(segs):
        k.circle(sx, 8 * math.sin(t * 2 + i) * L, lerp(r, 128, curl), b)
    for i, (sx, r) in enumerate(segs):
        k.arc(sx, 8 * math.sin(t * 2 + i) * L, lerp(r, 128, curl) * .74, 200, 100, b2, 16, .8)
    if curl > .4:
        for i in range(5):
            k.arc(0, 0, 128 - i * 24, 30 + i * 40, 150, DARK, 6, (curl - .4) * .9)
    if L > .3:                                               # head with its round snout
        hx = 218 * L
        k.circle(hx, -6, 84, b)
        k.circle(hx + 66, 14, 34, b2)
        k.circle(hx + 84, 16, 13, DARK)
        for ey in (-1,):
            k.circle(hx + 18, -34, 14, "#2A1710")
            k.circle(hx + 23, -39, 5, "#FFFFFF")
        if happy:
            k.arc(hx + 30, 22, 24, 40, 90, DARK, 6)
    k.c.restore()


def space(k, t):
    k.sky("#050B1A", "#0A1C2E", "#081A1A")
    k.stars(21, 170, .9, t)


@scene(lambda s: [(.05, "whoosh", .8), (s.at("no"), "hit", .7), (s.at("lived"), "ding", .7)])
def tardi_hook(k, t, s):
    space(k, t)
    k.glow(W / 2, 1720, 900, "#3E8BD8", .5)
    k.image(sphere("earth", 560, t * .02, light=(-.4, -.8, .5), rim=(140, 200, 255)), W / 2, 1640, 1320)
    n, l = s.at("no"), s.at("lived")
    bear(k, W / 2 - 20 + 14 * math.sin(t), 690 + 20 * math.sin(t * 1.6), 1.32 + .1 * out(t, 0, .6), t, .25, rot=-14 + 9 * math.sin(t * .9))
    # the spacesuit it does not have
    q = pop(t, n)
    if q > 0:
        k.tag("NO SPACESUIT", W / 2, 290, 104, k.accent2, "#2A1005", scale=q * (1 - smooth(t, l - .15, l)), rot=-3, r=28)
    k.tag("STILL ALIVE", W / 2, 290, 110, k.accent, k.bg, scale=pop(t, l), rot=3, r=28)


@scene(lambda s: [(s.at("millimeter"), "pop", .9), (s.at("2007"), "whoosh", .8), (s.at("12"), "ding", .5)])
def tardi_orbit(k, t, s):
    go = s.at("in") - .15
    m = smooth(t, go, go + .4)
    space(k, t)
    if m < 1:                                                # size: a real ruler, magnified
        k.c.save()
        k.c.translate(-m * 1200, 0)
        k.sky("#10372D", "#0B2A22")
        bear(k, W / 2, 600, 1.45, t, .5)
        y = 960
        x0, x1 = 200, 880
        g = smooth(t, s.at("one") - .2, s.at("one") + .3)
        k.line([(x0, y), (lerp(x0, x1, g), y)], k.accent, 14)
        for i in range(11):
            x = lerp(x0, x1, i / 10)
            if (x - x0) <= (x1 - x0) * g:
                k.line([(x, y - (40 if i % 10 == 0 else 20)), (x, y + (40 if i % 10 == 0 else 20))], k.accent, 9)
        k.text("1 mm", W / 2, y + 110, 120, k.ink, scale=pop(t, s.at("millimeter") - .1))
        k.c.restore()
    if m > 0:
        cx, cy, R = W / 2 + (1 - m) * 1200, 760, 230
        k.glow(cx, cy, 430, "#3E8BD8", .35)
        k.image(sphere("earth", R, t * .05, rim=(140, 200, 255)), cx, cy, R * 2)
        a0 = go + .2
        d = 12 * smooth(t, s.at("carried"), s.at("12") + .25)
        ang = -math.pi / 2 + (t - a0) * 2.2
        k.ring(cx, cy, 390, k.dim, 5, .9, dash=(4, 18))
        for i in range(16):
            aa = ang - i * .05
            k.circle(cx + math.cos(aa) * 390, cy + math.sin(aa) * 390, 9 - i * .5, k.accent, .6 - i * .035)
        x, y = cx + math.cos(ang) * 390, cy + math.sin(ang) * 390
        k.circle(x, y, 62, "#C9D3DA")
        k.circle(x, y, 44, "#12323A")
        bear(k, x - 4, y, .12, t, .5)
        k.box(x - 78, y - 8, 20, 16, "#C9D3DA")
        k.box(x + 58, y - 8, 20, 16, "#C9D3DA")
        k.text(f"DAY {max(1, int(round(d)))}", W / 2, 215, 150, k.ink, m, stroke=20, stroke_c=k.bg)
        k.tag("SEPTEMBER 2007", W / 2, 1262, 58, k.accent, k.bg, a=m)


@scene(lambda s: [(s.at("dries"), "whoosh", .7), (s.at("ball"), "pop", 1), (s.at("percent") - .4, "hit", .9)])
def tardi_tun(k, t, s):
    dry = smooth(t, s.at("dries") - .1, s.at("dries") + .6)
    cu = smooth(t, s.at("curls") - .1, s.at("ball") + .2)
    k.sky(mix("#0F3B47", "#4A3520", dry), mix("#0B2A22", "#2B1D10", dry))
    for i in range(24):                                      # water leaving
        u = (i * .618 + t * .35) % 1
        k.circle(120 + (i * 173) % 860, 1180 - u * 900, 10 + (i % 4) * 5, "#7FD6E8", .5 * (1 - u) * (1 - .85 * smooth(t, s.at("ball"), s.at("ball") + 1)))
    bear(k, W / 2 - 20 * (1 - cu), 560, lerp(1.35, 1.25, cu), t * (1 - cu), 0, cu, wet=1 - dry, happy=dry < .3)
    k.tag("TUN", W / 2, 268, 110, k.accent2, "#2A1005", scale=pop(t, s.at("ball")))
    q = smooth(t, s.at("its") - .1, s.at("its") + .25)
    if q > 0:                                                # metabolism gauge, linear scale
        lvl = lerp(1, .0001, smooth(t, s.at("drop") - .3, s.at("percent") + .1))
        k.text("METABOLISM", W / 2, 858, 58, k.ink, q)
        k.box(130, 915, 820, 92, "#000000", .45 * q, r=46)
        k.box(142, 927, max(8, 796 * lvl), 68, mix("#FF5A3C", k.accent, lvl), q, r=min(34, max(4, 398 * lvl)))
        v = lvl * 100
        k.text(f"{v:.0f}%" if v >= 10 else f"{v:.1f}%" if v >= .1 else "0.01%", W / 2, 1125, 150, k.accent if v > 1 else k.accent2, q, scale=1 + .1 * math.exp(-abs(t - s.at("percent") - .1) * 6))


@scene(lambda s: [*[(s.at("68") - .5 + i * .09, "tick", .7) for i in range(10)], (s.at("survived"), "ding", .7)])
def tardi_count(k, t, s):
    space(k, t)
    rng = np.random.default_rng(68)
    alive = set(rng.permutation(100)[:68].tolist())
    p = s.at("68")
    lit = 68 * smooth(t, p - .5, p + .75)
    order = {c: i for i, c in enumerate(sorted(alive, key=lambda c: (c // 10) * 10 + c % 10))}
    for i in range(100):
        x, y = 135 + (i % 10) * 90, 420 + (i // 10) * 78
        on = i in alive and order[i] < lit
        a = smooth(t, .004 * i, .2 + .004 * i)
        if on:
            k.glow(x, y, 56, k.accent, .4)
        k.circle(x, y + (4 * math.sin(t * 9 + i) if on else 0), 30 * a, mix("#6E6258", BODY, 1 if on else 0))
        k.arc(x, y, 18 * a, 40, 200, DARK if on else "#4A423B", 5)
    k.text(f"{int(lit)}%", W / 2, 235, 210, k.accent, stroke=24, stroke_c=k.bg, scale=1 + .08 * math.exp(-abs(t - p - .75) * 8))
    k.tag("SHIELDED FROM RADIATION", W / 2, 1238, 48, k.dim, k.ink, a=smooth(t, .1, .4))


@scene(lambda s: [(s.at("water"), "bubble", 1.2), (s.at("water") + .2, "bubble", 1), (s.at("walks"), "pop", 1), (s.at("walks") + .3, "tick", .6), (s.at("walks") + .6, "tick", .6)])
def tardi_wake(k, t, s):
    w = s.at("water") + .1
    wet = smooth(t, w, w + .5)
    un = 1 - smooth(t, w + .3, s.at("later") + .3)
    k.sky("#0F3B47", "#0B2A22")
    gy = 960
    for i in range(18):                                      # moss
        x = i * 64 + 10
        k.circle(x, gy + 70 + 14 * math.sin(i * 2.3), 74, mix("#2F6B3B", "#4E9A4B", (i % 3) / 2))
    k.box(0, gy + 90, W, H, "#27592F")
    if t < w:
        y = lerp(120, gy - 260, clamp((t - w + .55) / .55) ** 2)
        r = 62
        k.c.drawPath(k.curve([(W / 2, y - r * 1.8), (W / 2 + r * .6, y - r * .6), (W / 2 + r, y + r * .25), (W / 2, y + r), (W / 2 - r, y + r * .25), (W / 2 - r * .6, y - r * .6)], True), k.fill("#6FD3F2"))
    else:
        for i in range(10):
            u = clamp((t - w) / .6)
            a = -math.pi * (.1 + .8 * i / 9)
            k.circle(W / 2 + math.cos(a) * 330 * u, gy - 130 + math.sin(a) * 260 * u + 260 * u * u, 16 * (1 - u) + 2, "#6FD3F2", 1 - u)
    go = s.at("walks") - .1
    x = W / 2 - 20 + max(0, t - go) * 250
    bear(k, x, gy - 118 - 6 * abs(math.sin(t * 7)) * (t > go), 1.2, t, 1.0 if t > go else 0, un, wet=wet)
    k.tag("+ WATER", W / 2, 290, 120, "#6FD3F2", k.bg, scale=pop(t, w - .1) * (1 - smooth(t, go - .1, go + .1)), rot=-3, r=28)
    k.tag("BYE", W / 2, 290, 140, k.accent, k.bg, scale=pop(t, go + .1), rot=4, r=28)
