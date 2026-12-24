"""The case of the shrinking kilogram."""
import math

from ..kit import H, W, clamp, lerp, mix, out, pop, smooth
from . import scene
from .helium import stamp
from .props import at, oval, oval_ring


def paper(k):
    k.sky(mix(k.bg, "#FFFFFF", .35), k.bg, mix(k.bg, "#8A7B5C", .28))


def weight(k, x, y, s, crown=False, face=0, hat=None):
    """The famous cylinder, standing on y, 260 wide."""
    with at(k, x, y, s):
        oval(k, 0, 0, 130, 36, "#6F7C8C")
        k.box(-130, -290, 260, 290, "#A9B6C4")
        k.box(-130, -290, 60, 290, "#8494A6")
        k.box(40, -290, 46, 290, "#DCE4EC")
        oval(k, 0, 0, 130, 34, "#8E9CAB", .0)
        oval(k, 0, -290, 130, 36, "#E9EFF5")
        oval_ring(k, 0, -290, 108, 27, "#B4C0CC", 4)
        if face:
            for d in (-1, 1):
                k.circle(d * 42, -175, 14, "#1F2430")
            if face == 1:
                k.arc(0, -140, 40, 25, 130, "#1F2430", 9)
            else:
                k.arc(0, -70, 36, 215, 110, "#1F2430", 9)
                k.line([(-66, -212), (-24, -200)], "#1F2430", 9)
                k.line([(66, -212), (24, -200)], "#1F2430", 9)
        if crown:
            k.poly([(-92, -300), (-104, -400), (-50, -352), (0, -424), (50, -352), (104, -400), (92, -300)], "#F2B632")
            for a, b in ((-104, -404), (0, -430), (104, -404)):
                k.circle(a, b, 15, "#C8372D")


@scene(lambda s: [(s.at("lump") - .1, "hit", 1), (s.at("decided"), "tick", 1), (s.at("kilogram") - .1, "ding", .9)])
def kg_hook(k, t, s):
    paper(k)
    l, g = s.at("lump") - .15, s.at("kilogram") - .15
    k.box(290, 1010, 500, 170, "#D9CDB2", r=10)
    k.box(250, 990, 580, 46, "#C6B793", r=10)
    u = clamp((t - .05) / .25)
    weight(k, W / 2, lerp(500, 995, u * u), 1.45, crown=t > s.at("decided") - .1, face=1)
    k.tag("THE BOSS", W / 2, 1110, 92, k.ink, k.bg, scale=pop(t, l), r=10)
    k.tag("1 kg", 850, 480, 130, k.accent, "#FFFFFF", scale=pop(t, g), rot=8, r=16)


@scene(lambda s: [(s.at("vault"), "hit", .8), (s.at("three"), "tick", 1.2), (s.at("three") + .22, "tick", 1.2), (s.at("three") + .44, "tick", 1.2), (s.at("keys") + .3, "whoosh", .8)])
def kg_vault(k, t, s):
    paper(k)
    th, op = s.at("three") - .1, s.at("keys") + .25
    x, y, r = W / 2, 690, 370
    k.box(x - 440, y - 440, 880, 880, "#5C6B7C", r=40)
    k.circle(x, y, r + 22, "#38424F")
    k.circle(x, y, r, "#1B222C")
    o = smooth(t, op, op + .5)
    k.glow(x, y, 380, "#FFE9A8", .8 * o)
    if o > 0:
        weight(k, x, y + 200, .85, face=1)
        for i in range(3):                                # three glass bells
            k.arc(x, y - 60 + i * 0, 175 + i * 32, 180, 180, "#CFE6F2", 8, .8 * o)
            for d in (-1, 1):
                k.line([(x + d * (175 + i * 32), y - 60), (x + d * (175 + i * 32), y + 215)], "#CFE6F2", 8, .8 * o)
    if o < 1:
        with at(k, x - (r + 0) * o * 1.0, y, 1 - .82 * o, 0, 1):
            k.circle(0, 0, r, "#8796A7")
            k.ring(0, 0, r - 30, "#6B7A8B", 14)
            for i in range(12):
                a = i / 12 * math.tau
                k.circle(math.cos(a) * (r - 30), math.sin(a) * (r - 30), 17, "#4C5866")
            for i in range(3):
                a = i / 3 * math.tau + t * .3 + 2 * o
                k.line([(0, 0), (math.cos(a) * 170, math.sin(a) * 170)], "#D9E0E8", 26)
            k.circle(0, 0, 56, "#D9E0E8")
    for i in range(3):
        q = pop(t, th + i * .22)
        if q > 0:
            kx, ky = 230 + i * 310, 1175
            c = ("#C8372D", "#2C6E8F", "#D99A1C")[i]
            with at(k, kx, ky, q, -8 + i * 8):
                k.ring(-62, 0, 42, c, 21)
                k.line([(-18, 0), (112, 0)], c, 21)
                k.line([(76, 0), (76, 36)], c, 19)
                k.line([(108, 0), (108, 44)], c, 19)
    k.tag("PARIS", W / 2, 262, 84, k.accent2, "#FFFFFF", scale=pop(t, s.at("paris") - .1) * (1 - 0 * o), r=12)


@scene(lambda s: [(s.at("weighed"), "tick", 1), (s.at("50") - .1, "whoosh", .7), (s.at("lighter") - .1, "hit", 1)])
def kg_scale(k, t, s):
    paper(k)
    w, m, l = s.at("weighed") - .1, s.at("50") - .15, s.at("lighter") - .1
    a = 11 * smooth(t, m, l + .1) + 2 * math.sin(t * 5) * (1 - smooth(t, m, l))
    x, y, L = W / 2, 560, 330
    k.box(x - 22, y, 44, 600, "#6B5A3A", r=12)
    k.box(x - 190, y + 590, 380, 56, "#6B5A3A", r=16)
    r = math.radians(a)
    ends = [(x - L * math.cos(r), y - L * math.sin(r)), (x + L * math.cos(r), y + L * math.sin(r))]
    k.line(ends, "#8A744B", 26)
    k.circle(x, y, 36, "#C9A24A")
    for (ex, ey), nm, c in zip(ends, ("ORIGINAL", "COPY"), (k.accent, k.accent2)):
        pan = ey + 330
        for d in (-1, 1):
            k.line([(ex, ey), (ex + d * 145, pan)], "#8A744B", 7)
        oval(k, ex, pan + 6, 165, 30, "#C9A24A")
        weight(k, ex, pan - 4, .72, crown=nm == "ORIGINAL", face=2 if nm == "ORIGINAL" and t > l else 1)
        k.tag(nm, ex, pan + 92, 58, c, "#FFFFFF", scale=pop(t, w + (.25 if nm == "COPY" else 0)), r=12)
    if t > m:
        k.tag(f"-{int(50 * smooth(t, m, l))} µg", W / 2, 285, 150, k.accent, "#FFFFFF", scale=pop(t, m), r=18)


@scene(lambda s: [(s.at("never") - .05, "hit", 1), (s.at("lost"), "tick", 1), (s.at("everything"), "whoosh", 1.1), (s.at("heavier") - .1, "hit", 1.1)])
def kg_universe(k, t, s):
    n, e, h = s.at("never") - .05, s.at("everything") - .1, s.at("heavier") - .1
    z = smooth(t, e - .1, e + .25)
    k.sky(mix(k.bg, "#0E1220", z), mix(k.bg, "#1A2036", z), mix(mix(k.bg, "#8A7B5C", .28), "#0E1220", z))
    if z:
        k.stars(211, 120, .9 * z, t)
    weight(k, W / 2, lerp(980, 860, z), lerp(1.5, .8, z), crown=True, face=1)
    if z < 1:
        stamp(k, "NEVER WRONG", W / 2, 1110, 104, t, n, k.accent)
    if z > 0:
        from .olympus import sphere_mars
        from .props import earth, moon_image
        f = smooth(t, h, h + .25)
        things = ((190, 470, "e"), (890, 480, "m"), (180, 960, "a"), (900, 960, "c"), (540, 1130, "p"))
        for i, (x, y, kind) in enumerate(things):
            q = pop(t, e + i * .09) * (1 + .22 * f)
            yy = y + 40 * f + 7 * math.sin(t * 2 + i)
            if q <= 0:
                continue
            if kind == "e":
                earth(k, x, yy, 125 * q, t)
            elif kind == "m":
                k.image(moon_image(), x, yy, 200 * q)
            elif kind == "a":
                k.image(sphere_mars(), x, yy, 190 * q)
            elif kind == "c":
                with at(k, x, yy, q):                      # a cat, obviously
                    k.circle(0, 20, 78, "#F0A04B")
                    k.poly([(-70, -10), (-66, -88), (-14, -48)], "#F0A04B")
                    k.poly([(70, -10), (66, -88), (14, -48)], "#F0A04B")
                    for d in (-1, 1):
                        k.circle(d * 28, 8, 9, "#1F2430")
                        k.line([(d * 30, 36), (d * 86, 26)], "#1F2430", 4)
                        k.arc(d * 13, 34, 13, 20, 140, "#1F2430", 5)
            else:
                with at(k, x, yy, q):
                    k.circle(0, 0, 70, "#D7402B")
                    k.line([(0, -66), (12, -104)], "#6B4423", 11)
                    oval(k, 44, -94, 34, 15, "#58A84B")
        k.tag("+HEAVIER", W / 2, 285, 124, k.accent, "#FFFFFF", scale=pop(t, h), r=18)


@scene(lambda s: [(s.at("2019") - .1, "ding", .8), (s.at("constant"), "whoosh", .8), (s.at("floor") - .1, "bubble", .8)])
def kg_retire(k, t, s):
    paper(k)
    a, c = s.at("2019") - .15, s.at("constant") - .5
    z = smooth(t, c, c + .4)
    k.circle(840, 400, 105, "#F2B632", 1 - z * .8)
    k.box(0, 1120, W, H, mix(k.bg, "#C9A24A", .55))
    with at(k, lerp(540, 215, z), 1085, lerp(1, .62, z)):  # deck chair and sunglasses
        k.line([(-250, 50), (120, -90)], "#8A5A2B", 22)
        k.line([(-170, 40), (-90, 110)], "#8A5A2B", 20)
        k.line([(90, -60), (190, 110)], "#8A5A2B", 20)
        k.poly([(-250, 26), (150, -90), (260, -330), (200, -350), (100, -140), (-250, -30)], k.accent2)
        with at(k, 20, -30, 1, -18):
            weight(k, 0, 0, 1.0, face=1)
            k.box(-72, -196, 62, 42, "#1F2430", r=14)
            k.box(10, -196, 62, 42, "#1F2430", r=14)
            k.line([(-74, -184), (74, -184)], "#1F2430", 9)
    k.tag("RETIRED 2019", W / 2, 285, 104, k.accent, "#FFFFFF", scale=pop(t, a), r=16)
    if z > 0:
        x, y = 740, 760 + 14 * math.sin(t * 2)
        k.glow(x, y, 330 * z, "#7FC4E8", .5)
        for i in range(3):
            with at(k, x, y, z, i * 60 + t * 25):
                oval_ring(k, 0, 0, 235, 82, k.accent2, 9)
        k.circle(x, y, 84 * z, k.ink)
        k.text("h", x + 2, y - 4, 130, "#FFFFFF", scale=z)
        k.tag("NEW BOSS", x, 1075, 84, k.accent2, "#FFFFFF", scale=pop(t, c + .3), r=14)
