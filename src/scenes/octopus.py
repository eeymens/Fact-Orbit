"""Octopus: one drawn character that hangs, jets, crawls and gives up on a treadmill."""
import math

import numpy as np
import skia

from ..kit import H, TAU, W, clamp, lerp, mix, out, pop, ramp, smooth
from . import scene

SKIN, SKIN2, DARK = "#FF7A59", "#FFB199", "#B33E2B"
BLUE, PALE = "#2EC4FF", "#8FA9C4"


def water(k, t, floor=False):
    k.sky("#0C6E7D", "#07424E", "#03222A", stops=[0, .5, 1])
    for i in range(6):                              # light from the surface
        x = 80 + i * 200 + 50 * math.sin(t * .5 + i * 1.8)
        k.poly([(x, -20), (x + 90, -20), (x + 330 + 40 * math.sin(t * .4 + i), 1400), (x + 60, 1400)], "#BFFBFF", .05, blur=22)
    rng = np.random.default_rng(6)
    for x, y, r, s in rng.random((34, 4)):
        yy = (y * 2000 - t * (30 + s * 70)) % 2000 - 40
        xx = x * W + math.sin(t * 1.3 + s * 30) * 14
        k.ring(xx, yy, 3 + r * r * 14, "#DFFFFF", 2.5, .16 + .2 * s)
    if floor:
        pts = [(x, 1175 + 16 * math.sin(x * .012) + 9 * math.sin(x * .031)) for x in range(-40, W + 80, 40)]
        k.poly(pts + [(W + 60, H + 10), (-60, H + 10)], "#0B4A4B")
        for x, y, r, s in rng.random((16, 4)):
            k.circle(x * W, 1225 + y * 560, 7 + r * 22, "#083C3E")


def beat(t, rate=1.25, phase=0.0):
    """Lub-dub, 0..1."""
    u = (t * rate + phase) % 1
    return math.exp(-u * 9) + .6 * math.exp(-abs(u - .22) * 22)


def arm(k, pts, w0, a=1.0, c=SKIN, suckers=True):
    """Tapered limb along a smooth spine."""
    n = 22
    P = np.array(pts, float)
    u = np.linspace(0, len(P) - 1, n)
    i = np.clip(u.astype(int), 0, len(P) - 2)
    f = (u - i)[:, None]
    g = lambda j: P[np.clip(j, 0, len(P) - 1)]
    p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
    S = .5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
    d = np.gradient(S, axis=0)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(*d.T)[:, None] + 1e-6)
    w = (w0 * (1 - np.linspace(0, 1, n)) ** .8 + w0 * .1)[:, None]
    L, R = S + nrm * w, S - nrm * w
    k.c.drawPath(k.curve([tuple(p) for p in L] + [tuple(p) for p in R[::-1]], True), k.fill(c, a))
    if suckers:
        for j in range(3, n - 2, 2):
            q = S[j] + nrm[j] * w[j] * .38
            k.circle(q[0], q[1], w[j, 0] * .24, SKIN2, a * .85)


def octopus(k, x, y, s, t, mode="hang", rot=0.0, body=1.0, mood="ok", look=(0, 0), hearts=None):
    """body < 1 makes the skin see-through so the organs show."""
    k.c.save()
    k.c.translate(x, y)
    k.c.rotate(rot)
    k.c.scale(s, s)
    order = [0, 7, 1, 6, 2, 5, 3, 4]
    for idx in order:
        u = (idx - 3.5) / 3.5
        back = idx % 2
        pts = []
        for j in range(6):
            v = j / 5
            if mode == "swim":                       # arms trail behind, opening and closing with each jet
                sq = .5 + .5 * math.sin(t * 5.2)
                px = u * lerp(70, 40 + 120 * sq, v) + math.sin(t * 5.2 - v * 3 + idx) * 12 * v
                py = 120 + v * 330
            elif mode == "crawl":
                ph = t * 3.4 + idx * 1.9
                px = u * (80 + 260 * v) + math.sin(ph) * 34 * v
                py = 120 + 120 * math.sin(v * math.pi * .75) + 45 * v - max(0, math.cos(ph)) * 30 * v
            elif mode == "flop":
                px = u * (85 + 230 * v)
                py = 110 + 175 * v ** 1.5 + math.sin(t * 1.5 + idx) * 4 * v
            else:
                px = u * (75 + 215 * v ** .8) + math.sin(t * 1.7 - v * 3.2 + idx * 1.3) * 42 * v
                py = 115 + v * 285 - 90 * abs(u) * v + math.cos(t * 1.4 + idx) * 24 * v
            pts.append((px, py))
        arm(k, pts, 40, 1.0 if body == 1 else .35 + .65 * body, mix(SKIN, DARK, .28 if back else 0))
    sq = 1 + (.05 * math.sin(t * 5.2) if mode == "swim" else .018 * math.sin(t * 2.4))
    k.c.save()
    k.c.scale(1 / sq, sq)
    outline = k.curve([(0, -330), (150, -262), (196, -110), (150, 40), (128, 130), (0, 172), (-128, 130), (-150, 40), (-196, -110), (-150, -262)], True)
    if body < 1:
        k.c.drawPath(outline, k.fill("#0A3A46", .35))
    k.c.drawPath(outline, k.fill(SKIN, body))
    if body < 1:
        k.c.drawPath(outline, k.pen(SKIN, 9))
    k.c.save()
    k.c.clipPath(outline, skia.ClipOp.kIntersect, True)
    k.circle(-70, -230, 120, SKIN2, .35 * body, blur=36)
    for sx, sy, r in ((110, -190, 20), (70, -262, 13), (-120, -60, 16), (140, -90, 11), (-30, -286, 12)):
        k.circle(sx, sy, r, DARK, .35 * body)
    k.c.restore()
    if hearts:
        hearts(k)
    k.c.restore()
    for sx in (-1, 1):                                # eyes
        ex, ey = sx * 84, 66
        k.circle(ex, ey, 47, SKIN2 if body == 1 else SKIN)
        if mood == "tired":
            k.arc(ex, ey - 6, 26, 20, 140, "#3B1210", 9)
        else:
            k.circle(ex, ey, 36, "#FFFDF4")
            k.box(ex - 24 + look[0], ey - 9 + look[1], 48, 18, "#2A0D0D", r=9)
    if mood == "tired":
        k.arc(0, 138, 17, 200, 140, "#3B1210", 8)
    k.c.restore()


def three_hearts(k, t, off=0.0, s=1.0, labels=0.0, y0=-110):
    """Two gill hearts and the body heart; `off` greys out the body heart."""
    for sx in (-1, 1):
        b = beat(t, phase=.45)
        k.glow(sx * 92, y0 + 10, 90, BLUE, .5 * b)
        k.heart(sx * 92, y0 + 10, 33 * s * (1 + .2 * b), BLUE)
    b = beat(t) * (1 - off)
    c = mix("#FFFFFF", "#5C6B75", off)
    k.glow(0, y0 - 40, 150, "#FFFFFF", .5 * b)
    k.heart(0, y0 - 40, 56 * s * (1 + .2 * b), c)


@scene(lambda s: [(.05, "bubble", .8), *[(s.at("three") + i * .16, "heart", 1.2) for i in range(3)], (s.at("quits"), "hit", .9)])
def octo_hook(k, t, s):
    water(k, t)
    q = s.at("quits")
    off = smooth(t, q - .05, q + .15)
    z = 1.22 + .1 * out(t, 0, .8)
    y = 760 + 16 * math.sin(t * 1.9)
    octopus(k, W / 2, y, z, t, body=.55, look=(8 * math.sin(t * 1.4), 0), hearts=lambda kk: three_hearts(kk, t, off))
    pos = [(-92, -100), (0, -150), (92, -100)]
    for i, (px, py) in enumerate(pos):
        a = pop(t, s.at("three") + i * .16) * (1 - smooth(t, q - .35, q - .1))
        if a > 0:
            k.text(str(i + 1), W / 2 + px * z * 1.0, y + py * z - 104, 96, k.ink, stroke=18, stroke_c=k.bg, scale=a)
    p = pop(t, q)
    if p > 0:
        hx, hy = W / 2, y - 152 * z
        k.line([(hx - 70 * p, hy - 70 * p), (hx + 70 * p, hy + 70 * p)], k.accent, 20)
        k.line([(hx + 70 * p, hy - 70 * p), (hx - 70 * p, hy + 70 * p)], k.accent, 20)
        k.tag("QUITS", W / 2, 262, 130, k.accent, "#2A0D0D", scale=p, rot=-5, r=34)


def _along(pts, u):
    """Point at 0..1 along a polyline, by length."""
    P = np.array(pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    x = (u % 1) * d[-1]
    return float(np.interp(x, d, P[:, 0])), float(np.interp(x, d, P[:, 1]))


@scene(lambda s: [(s.at("two"), "pop", 1), (s.at("gills"), "bubble", 1), (s.at("third"), "heart", 1.5), (s.at("body"), "pop", .8)])
def octo_xray(k, t, s):
    k.sky("#08414C", "#052B33", "#021A20", stops=[0, .5, 1])
    for i in range(0, W, 90):
        k.line([(i, 0), (i, H)], k.accent2, 2, .08)
    for i in range(0, H, 90):
        k.line([(0, i), (W, i)], k.accent2, 2, .08)
    cx, cy = W / 2, 700
    mantle = k.curve([(cx, 190), (cx + 330, 330), (cx + 420, 640), (cx + 330, 960), (cx + 250, 1150),
                      (cx, 1220), (cx - 250, 1150), (cx - 330, 960), (cx - 420, 640), (cx - 330, 330)], True)
    k.c.drawPath(mantle, k.fill(SKIN, .16))
    k.c.drawPath(mantle, k.pen(SKIN, 12))
    third = s.at("third")
    g_on, b_on = smooth(t, .05, .4), smooth(t, third - .15, third + .25)
    # vessels
    for sx in (-1, 1):
        up = [(cx + sx * 60, 1120), (cx + sx * 190, 1010), (cx + sx * 150, 850), (cx + sx * 170, 740)]       # body -> gill heart
        gill = [(cx + sx * 170, 740), (cx + sx * 260, 640), (cx + sx * 285, 500), (cx + sx * 215, 395), (cx + sx * 80, 410), (cx, 520)]
        k.c.drawPath(k.curve(up), k.pen(PALE, 26, .35))
        k.c.drawPath(k.curve(gill), k.pen(BLUE, 26, .35))
        for j in range(7):                                       # gill feathers
            v = j / 6
            fx, fy = cx + sx * lerp(262, 268, v), lerp(660, 420, v)
            sway = 9 * math.sin(t * 3 + j * .8)
            k.line([(fx, fy), (fx + sx * (74 - 26 * abs(v - .5)), fy - 24 + sway)], k.accent2, 15, .5 + .5 * smooth(t, s.at("gills") - .2, s.at("gills") + .2))
        for j in range(8):
            u = j / 8 + t * .42
            x, y = _along(up, u)
            k.circle(x, y, 14, PALE, g_on)
            x, y = _along(gill, u)
            uu = u % 1
            k.circle(x, y, 14, mix(PALE, BLUE, ramp(uu, .1, .5)), g_on)
            if .15 < uu < .55:
                k.circle(x + sx * 40, y - 10, 9, "#FFFFFF", .8 * g_on)
        b = beat(t, phase=.45)
        k.glow(cx + sx * 170, 745, 170, BLUE, .6 * b * g_on)
        k.heart(cx + sx * 170, 745, 62 * (1 + .16 * b), BLUE)
    down = [(cx, 520), (cx - 26, 700), (cx + 24, 880), (cx, 1130)]
    k.c.drawPath(k.curve(down), k.pen(BLUE, 34, .35))
    if b_on > 0:
        for j in range(9):
            x, y = _along(down, j / 9 + t * .5)
            k.circle(x, y, 16, BLUE, b_on)
    b = beat(t) * b_on
    k.glow(cx, 520, 260, "#FFFFFF", .55 * b)
    k.heart(cx, 520, 98 * (1 + .16 * b), mix("#7F9CA5", "#FFFFFF", b_on))
    fade = 1 - smooth(t, third - .3, third)
    k.tag("GILL HEARTS", cx, 262, 78, BLUE, k.bg, a=fade, scale=pop(t, s.at("hearts") - .1))
    k.tag("BODY HEART", cx, 262, 78, k.ink, k.bg, scale=pop(t, third))


def ecg(k, t, x, y, w, live, restart=1e9):
    """live(u) in 0..1 for the trace u seconds ago. Beats line up again after `restart`."""
    k.box(x, y - 95, w, 190, "#02161B", .86, r=28)
    k.frame(x, y - 95, w, 190, k.accent2, 5, .7, r=28)
    pts = []
    for i in range(0, w - 60, 6):
        ago = (w - 60 - i) / 260
        at = t - ago
        u = ((at - restart) * 1.6 if at > restart else at * 1.25) % 1
        amp = live(ago)
        v = (math.exp(-((u - .2) * 26) ** 2) * 1.0 - math.exp(-((u - .27) * 30) ** 2) * .45 + math.exp(-((u - .5) * 11) ** 2) * .22) * amp
        pts.append((x + 30 + i, y + 25 - v * 88))
    on = live(0)
    k.line(pts, mix(k.accent, "#7CFFB2", on), 8)
    k.circle(*pts[-1], 12, "#FFFFFF")


@scene(lambda s: [(.1, "whoosh", .9), (1.2, "whoosh", .8), (s.at("stops"), "hit", 1), (s.at("crawl"), "pop", 1), (s.at("crawl") + .2, "heart", 1.3)])
def octo_swim(k, t, s):
    stop, crawl = s.at("stops") - .05, s.at("so") + .05
    m = smooth(t, crawl, crawl + .55)
    water(k, t, floor=True)
    off = clamp(smooth(t, stop, stop + .1) - smooth(t, crawl + .1, crawl + .35))

    if m < 1:                                          # jetting, mantle first
        jet = (t * .83) % 1
        x = W / 2 - 40 + 60 * math.sin(t * 1.1)
        y = lerp(770, 860, m) - 26 * math.sin(jet * TAU)
        for i in range(9):
            u = (jet + i / 9) % 1
            k.circle(x - 170 - u * 330, y + 150 + u * 170 + math.sin(i * 9) * 34, 9 + 20 * u, "#E8FFFF", .4 * (1 - u) * (1 - m))
        tired = "tired" if stop + .7 < t else "ok"
        octopus(k, x, y, lerp(1, 1.0, m), t, "swim", 52 * (1 - m), .6, tired, hearts=lambda kk: three_hearts(kk, t, off))
    else:
        octopus(k, W / 2 + (t - crawl - .5) * 46, 905 + 6 * math.sin(t * 6.8), 1.0, t, "crawl", 0, .6, look=(12, 0),
                hearts=lambda kk: three_hearts(kk, t, off))

    def live(ago):
        u = t - ago
        return 1.0 if u < stop or u > crawl + .15 else 0.0

    ecg(k, t, 110, 275, 860, live, crawl + .15)
    k.tag("BODY HEART: OFF", W / 2, 432, 62, k.accent, "#2A0D0D", scale=pop(t, stop) * (1 - smooth(t, crawl, crawl + .2)))
    k.tag("BACK ON", W / 2, 432, 62, "#7CFFB2", k.bg, scale=pop(t, crawl + .25))


@scene(lambda s: [(0, "bubble", .8), (s.at("iron"), "pop", 1), (s.at("copper"), "ding", .6)])
def octo_blood(k, t, s):
    split = smooth(t, s.at("ours") - .3, s.at("ours") + .15)
    k.sky("#0A5C82", "#063B55")
    k.c.save()
    edge = W * .5 * split
    k.c.clipRect(skia.Rect.MakeLTRB(0, 0, edge, H))
    k.sky("#8C1D2A", "#4A0E18")
    k.c.restore()
    if split > .05:
        k.line([(edge, 0), (edge, H)], k.ink, 8, split)

    def drop(x, y, r, c, hi, a=1.0):
        p = k.curve([(x, y - r * 1.75), (x + r * .55, y - r * .75), (x + r, y + r * .15), (x + r * .72, y + r * .85), (x, y + r * 1.08),
                     (x - r * .72, y + r * .85), (x - r, y + r * .15), (x - r * .55, y - r * .75)], True)
        k.c.drawPath(p, k.fill(c, a))
        k.c.drawArc(skia.Rect.MakeLTRB(x - r * .7, y - r * .55, x + r * .5, y + r * .75), 130, 70, False, k.pen(hi, r * .1, .8 * a))

    bob = 14 * math.sin(t * 2.4)
    x = lerp(W / 2, W * .75, split)
    k.glow(x, 720, 460, BLUE, .4)
    drop(x, 720 + bob, lerp(250, 185, split), "#2A8CFF", "#D6F1FF")
    if split > 0:
        drop(W * .25, 720 - bob, 185 * split, "#E5283C", "#FFD0D0", split)
    for side, name, sym, c, at in ((.25, "IRON", "Fe", "#5E0F18", s.at("iron")), (.75, "COPPER", "Cu", "#0A2E63", s.at("copper"))):
        q = pop(t, at - .1)
        if q > 0:
            px, py = W * side, 755 + (bob if side > .5 else -bob)
            for i in range(4):                         # oxygen riding along
                a = t * 1.5 + i * TAU / 4
                ox, oy = px + math.cos(a) * 128, py + math.sin(a) * 128
                k.circle(ox - 11, oy, 17 * q, "#FFFFFF", .95)
                k.circle(ox + 11, oy, 17 * q, "#DDF3FF", .95)
            k.circle(px, py, 84 * q, c)
            k.text(sym, px, py, 96, k.ink, scale=q)
            k.text(name, px, 1060, 92, k.ink, scale=q)
    k.text("YOU", W * .25, 285, 84, k.ink, split)
    k.text("OCTOPUS", lerp(W / 2, W * .75, split), lerp(215, 285, split), lerp(120, 84, split), k.ink)


@scene(lambda s: [(s.at("three"), "heart", 1.3), (s.at("three") + .3, "heart", 1.2), (s.at("hates"), "hit", .7), (s.at("cardio", end=True), "pop", 1)])
def octo_end(k, t, s):
    water(k, t, floor=True)
    # treadmill
    k.box(150, 1090, 780, 74, "#1B2B33", r=37)
    for i in range(9):
        x = 170 + ((i * 92 - t * 190) % 760)
        k.box(x, 1101, 44, 16, "#49636E", r=8)
    k.line([(870, 1100), (930, 640)], "#33505C", 30)
    k.line([(930, 640), (800, 610)], "#33505C", 26)
    k.box(770, 470, 210, 170, "#1B2B33", r=22)
    k.text("0.0 km", 875, 555, 60, "#7CFFB2", f="SpaceMono-Bold", fit=180)
    q = smooth(t, s.at("hates") - .2, s.at("hates") + .25)
    y = lerp(780, 850, q) + (1 - q) * abs(math.sin(t * 8)) * -24
    octopus(k, 480, y, 1.02, t, "crawl" if q < .5 else "flop", -6 * q, .62, "ok" if q < .4 else "tired",
            hearts=lambda kk: three_hearts(kk, t * (1 + .8 * (1 - q)), 0))
    for i in range(3):
        u = (t * .9 + i / 3) % 1
        if q > .4:
            k.circle(330 + i * 150 + 30 * u, y - 340 + 120 * u * u, 13 * (1 - u * .5), "#DFF9FF", .9 * (1 - u))
    k.tag("NO CARDIO", W / 2, 285, 128, k.accent, "#2A0D0D", scale=pop(t, s.at("cardio") - .05), rot=-4, r=34)
