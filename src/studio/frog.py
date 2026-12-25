"""026: the frog that freezes solid."""
from . import props3d as P
from .props3d import *          # noqa: F403

CAPTION = {"i": 1580, "k": 1570}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    spring, no, so, holds, heart = at("in", 0) - .05, at("no", 1) - .05, at("so", 2) - .05, at("that", 2) - .05, at("first", 3) - .05
    cuts = {"a": (0, spring, {}), "b": (spring, s[0][1], dict(go=at("hops", 0))), "c": (s[1][0], no, dict(n=at("eight", 1))),
            "d": (no, s[1][1], dict(breath=at("no", 1, 1))), "e": (s[2][0], so, dict(wreck=at("wreck", 2))), "f": (so, holds, dict(flood=at("floods", 2))),
            "g": (holds, s[2][1], dict(out=at("ice", 2, 1))), "h": (s[3][0], heart, dict(thaw=at("thaws", 3))),
            "i": (heart, s[3][1], dict(heart=at("heart", 3), brain=at("brain", 3), legs=at("legs", 3))), "j": (s[4][0], s[4][1], dict(date=at("date", 4))),
            "k": (s[5][0], s[5][1], {})}
    heard = [(0, "wind", .8), (.9, "ice", .5), (at("hops", 0), "pop", .5), (at("hops", 0) + .5, "swish", .4), (s[1][0], "wind", .7), (at("eight", 1) - .6, "paper", .6),
             (at("eight", 1), "clunk", .4), (no + .2, "beep", .4), (no + .7, "flat", .5), (s[2][0], "bubbles", .3), (at("wreck", 2), "crash", .4),
             (at("floods", 2), "sugar", .8), (holds, "bubbles", .3), (at("ice", 2, 1), "ice", .5), (at("thaws", 3), "bubbles", .5), (at("heart", 3), "heart", .9),
             (at("brain", 3), "ding", .4), (at("legs", 3), "pop", .5), (s[4][0], "frogs", .5), (at("a", 4, 1), "frogs", .6), (s[5][0], "frogs", .4)]
    heard += [(at("heart", 3) + i * .8, "heart", .6) for i in range(1, 4)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def floor(snow=False, seed=3, n=1700):
    """Leaf litter, with or without winter on it."""
    ground("#3a2a1a", "#6b5030", 12, 0, .8)
    m = leaf_mat("#6e4320", "#b57a35")
    leaves(n, .16, m, [(0, 1, .06, 5, .02)], seed)
    if snow:
        r, s = random.Random(seed), snow_mat()
        a = ball(1, s, (0, 0, -40), (1, 1, .3), lump=.2)
        for i in range(34):
            w, q = r.random() * math.tau, r.uniform(1.5, 6)
            if q * math.sin(w) < -.9 and abs(q * math.cos(w)) < 3:
                continue
            copy(a, (q * math.cos(w), q * math.sin(w) + .6, -.05), (0, 0, r.random() * 360), r.uniform(.3, 1.1))


def wood_(snow, d):
    r = random.Random(5)
    b = K.Mat("trunk", "#4a3524", .95)
    b.bump(b.noise(4, 4, .7, (2.2, 2.2, .5)), .9, .08)
    for i, (x, y, w) in enumerate(((-2.4, 3.2, .42), (2.6, 2.8, .5), (-.9, 5.6, .4), (1.2, 6.4, .45), (-4, 5, .5), (4.2, 5.4, .4))):
        tube([(x, y, -.2), (x + .1, y, 3), (x, y, 9)], w, b.m)
    if snow:
        sky(13, (-1, "#aebfd2"), (4, "#6f8bb0"), (12, "#2f4a74"), power=.5)
        world(.28, (.7, .82, 1))
        lamp((-5, -5, 6), (0, 0, .8), 1.2, 520, "#ffe6cf")
        lamp((4.5, -3, 3.5), (0, 0, .8), 1.8, 330, "#8fb8ff")
        flurry(60, 4, d, .022, (3.5, 3, 5), .6, (0, -1, 2.4), light_mat("#ffffff", .8))
    else:
        sky(13, (-1, "#e6edb4"), (4, "#a9cf8a"), (12, "#4f8f62"), power=.6)
        world(.35, (.9, 1, .8))
        lamp((-5, -5, 6), (0, 0, .8), 1.0, 950, "#ffe9b0")
        lamp((4.5, -3, 3.5), (0, 0, .8), 1.8, 240, "#c9f0d0")
        g = clay("#5f9a3a", .7)
        for i in range(46):
            x, y = r.uniform(-4, 4), r.uniform(.8, 5)
            tube([(x, y, 0), (x + r.uniform(-.1, .1), y, .4), (x + r.uniform(-.4, .4), y, r.uniform(.6, 1.1))], .025, g)


def solid(d):
    floor(True)
    wood_(True, d)
    g = P.frog(1.5, (0, -.2, .05), (0, 0, 24), frost=.75)
    c, aim = camera((.5, -7.6, 1.5), (0, 0, 1.0), 44, 2.0, (0, -.8, 1.0), up=.05)
    move(c, "at", (0, (1.1, -8.4, 1.8)), (d, (-.2, -6.6, 1.3)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .012, 1)


def away(d, go):
    floor()
    wood_(False, d)
    g = P.frog(1.35, (-.6, -.3, .05), (0, 0, 40))
    P.hop(g, go, go + .5, (-.6, -.3, .05), (.9, -.9, .05), 1.1)
    P.hop(g, go + .62, go + 1.15, (.9, -.9, .05), (3.4, -1.5, .05), 1.3)
    move(g, "scale", (0, (1.35,) * 3), (max(.01, go - .15), (1.35,) * 3), (go - .02, (1.45, 1.45, 1.1)), (go + .12, (1.25, 1.25, 1.55)), (go + .5, (1.4, 1.4, 1.2)), (go + .62, (1.4, 1.4, 1.15)), (go + .8, (1.25, 1.25, 1.5)), ease="SINE")
    c, aim = camera((.2, -8.4, 1.5), (.1, 0, 1.25), 42, 2.4, (0, -.6, .9), up=.03)
    move(c, "at", (0, (-.5, -8.6, 1.4)), (d, (.7, -8.2, 1.6)), ease="LINEAR")
    handheld(c, .02, 2)


def alaska(d, n):
    """Months are torn off while the frog does nothing."""
    floor(True, 7)
    wood_(True, d)
    P.frog(1.15, (-.75, -.5, .05), (0, 0, 28), frost=.75)
    board("ALASKA", (-.9, 1.3, 0), (0, 0, 4), 2.0, .62, .48, high=1.9)
    g = group((1.15, -.6, .35), (-8, 0, -10))
    box(1.5, .1, 1.75, wood("#5a3216", "#9a6538", .4), (0, .07, -.05), parent=g, bevel=.03)
    ms = ("OCT", "NOV", "DEC", "JAN", "FEB", "MAR", "APR", "MAY")
    t1 = n + .15
    for i, w in enumerate(ms):
        q = group((0, -.03 - .008 * (7 - i), 1.55), parent=g)
        box(1.3, .008, 1.45, paper("#f6efdc"), (0, 0, -1.45), parent=q, bevel=0)
        box(1.3, .01, .3, paint("#a8261c", .5), (0, -.002, -.3), parent=q, bevel=0)
        text(w, .52, plain("#1c1c1c", .7), (0, -.008, -.72), (90, 0, 0), .002, "Anton-Regular", q)
        text(str(i + 1), .26, plain("#f6efdc", .7), (0, -.012, -.15), (90, 0, 0), .002, "Anton-Regular", q)
        if i < 7:
            t = .35 + (t1 - .35) * (i + 1) / 7 - .3
            move(q, "rot", (0, (0, 0, 0)), (t, (0, 0, 0)), (t + .22, (70, 0, 12)), ease="SINE", way="EASE_IN")
            move(q, "at", (0, tuple(q.location)), (t + .12, tuple(q.location)), (t + .75, (1.6, -2.4, -1.6)), ease="SINE", way="EASE_IN")
            show(q, 0, t + .75), [show(o, 0, t + .75) for o in q.children]
    c, aim = camera((.3, -8.6, 1.9), (.1, 0, 1.45), 42, 2.6, (.2, -.7, 1.2))
    move(c, "at", (0, (-.8, -8.8, 1.7)), (d, (.8, -8.2, 2.0)), ease="LINEAR")
    handheld(c, .015, 3)


def flatline(d, breath):
    """The monitor beside the patient."""
    table("#26323a", "#46565f", ("#0d1a20", "#2a4a52"))
    P.frog(.88, (-.8, -.4, .12), (0, 0, 24), frost=.75)
    box(1.9, 1.7, .12, plain("#dfe6e8", .5), (-.8, -.3, 0), bevel=.04)
    g = group((.85, .5, 0), (0, 0, -10))
    g.scale = (.88,) * 3
    c_ = paint("#d9d4c6", .4)
    box(2.0, .9, 1.7, c_, (0, 0, .35), parent=g, bevel=.1)
    box(1.7, .02, 1.2, plain("#06120c", .12), (0, -.46, .65), parent=g, bevel=.03)
    for x in (-.7, .7):
        box(.16, .6, .36, plain("#2a2f33", .5), (x, 0, 0), parent=g, bevel=.02)
    for i, q in enumerate(("#c4281c", "#d9a21f", "#3f8f4a")):
        cyl(.055, .05, paint(q, .3), (-.6 + i * .2, -.45, .5), (90, 0, 0), g)
    m = light_mat("#4dff8a", 2.2)
    pts = [(-.78, 0), (-.5, 0), (-.42, .1), (-.36, 0), (-.3, -.08), (-.24, .42), (-.17, -.2), (-.11, 0), (.78, 0)]
    draw(tube([(x, -.485, 1.35 + z * .9) for x, z in pts], .014, m, parent=g, smooth=False), .05, .9)
    b = tube([(-.78, -.485, .95), (.78, -.485, .95)], .014, light_mat("#6fd0ff", 2.2), parent=g, smooth=False)
    draw(b, breath, breath + .5)
    tube([(.1, .1, .5), (-.1, -.6, .1), (-.5, -.5, .35), (-.78, -.7, .62)], .022, plain("#17191c", .4))
    lamp((-4, -4.5, 5.5), (0, 0, 1), 1.0, 480, "#eaf4ff")
    lamp((3.5, -4, 3), (0, 0, 1), 1.4, 160, "#8fe0c0")
    c, aim = camera((.2, -8.0, 2.0), (.05, 0, 1.3), 42, 2.8, (.4, -.4, 1.1))
    move(c, "at", (0, (-.6, -8.4, 2.2)), (d, (.6, -7.4, 1.9)), ease="LINEAR")
    handheld(c, .012, 4)


def lab():
    cyl(9, .3, plain("#1a1016", .3), (0, 1, -.3), bevel=.05)
    sky(7, (-1, "#1c0f18"), (4, "#5a2a3e"), (12, "#1c0f18"), power=.45)
    room(.6)
    lamp((-3.5, -5, 5.5), (0, 0, 2.2), .9, 420, "#ffe2cf")
    lamp((4, -1, 3), (0, 0, 2.2), 1.5, 240, "#8fb8ff")


def cell(r, at, parent=None, c="#ff9fae"):
    g = group(at, parent=parent)
    ball(r, bubble(c, 1.0), parent=g).visible_shadow = False
    ball(r * .34, clay("#b0405e", .35), (r * .12, 0, -r * .08), parent=g, lump=.1)
    for i in range(5):
        a = i * 1.9
        ball(r * .1, clay(("#e2a13a", "#5f9ad0")[i % 2], .35), (r * .62 * math.cos(a), -.1, r * .55 * math.sin(a)), (1.7, 1, .8), g, rot=(0, i * 50, 0))
    return g


def spikes(n, r0, r1, at, seed, parent=None, inward=True):
    """Needles of ice. Returns them, so they can grow."""
    r, m, out = random.Random(seed), ice("#bfe0ff"), []
    for i in range(n):
        v = Vector((r.gauss(0, 1), r.gauss(0, .5), r.gauss(0, 1))).normalized()
        p = Vector(at) + v * r0
        L = (r1 - r0) * r.uniform(.7, 1.1)
        o = cyl(.1 * r.uniform(.7, 1.3), abs(L), m, p, parent=parent, bevel=0, n=6, r2=.004)
        o.rotation_euler = (v * (1 if L > 0 else -1)).to_track_quat("Z", "Y").to_euler()
        out.append(o)
    return out


def wrecked(d, wreck):
    lab()
    g = cell(1.35, (0, 0, 2.55))
    for o in spikes(20, .15, 1.75, (0, 0, 2.55), 4):
        move(o, "scale", (0, (.3, .3, .05)), (.5, (.4, .4, .2)), (wreck, (.8, .8, .62)), (wreck + .12, (1, 1, 1.05)), ease="SINE", way="EASE_IN")
    r = random.Random(4)
    for i in range(int(d * 14)):
        t = i / 14
        k = 0 if t < wreck else max(0, .07 * (1 - (t - wreck) * 2.5))
        key(g, "at", t, (r.uniform(-k, k), 0, 2.55 + r.uniform(-k, k)), "LINEAR")
    for i in range(16):
        a, t = r.random() * math.tau, wreck + r.random() * .08
        q = ball(r.uniform(.05, .1), clay("#ff9fae", .3), (0, 0, -9))
        move(q, "at", (0, (1.3 * math.cos(a), -.3, 2.55 + 1.3 * math.sin(a))), (t, (1.3 * math.cos(a), -.3, 2.55 + 1.3 * math.sin(a))), (t + .8, (2.6 * math.cos(a), -1.2, 2.2 + 2.4 * math.sin(a) - .6)), ease="SINE", way="EASE_OUT")
        show(q, t)
    c, aim = camera((.2, -7.6, 2.8), (0, 0, 2.35), 42, 2.6, (0, -.8, 2.55))
    move(c, "at", (0, (-.6, -8.2, 3.0)), (d, (.4, -7.0, 2.7)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .015, 5)


def sugar(d, flood):
    """Sugar cubes pour out of the liver."""
    lab()
    l_ = K.Mat("liver", "#7a2a22", .25, coat_weight=.6)
    l_.bump(l_.noise(3, 3), .3, .05)
    blob([(-.5, 0, 0, .7, 1.4, .8, .9), (.5, 0, .12, .55, 1.4, .8, .8), (1.0, 0, .2, .35, 1.3, .8, .8)], l_.m, .05, (-.15, .2, 3.7))
    board("LIVER", (-.1, -.7, 4.35), w=1.25, h=.42, size=.31, posts=False, high=0)
    m = K.Mat("sugar", "#f7f4ee", .7)
    m.set("Subsurface Weight", .3)
    m.bump(m.noise(26, 3, .8), .6, .02)
    a, r = box(.3, .3, .3, m.m, (0, 0, -40), bevel=.03), random.Random(6)
    for i in range(80):
        lay, w, q = i // 26, r.random() * math.tau, r.random() ** .5 * (1.7 - .4 * (i // 26))
        e = (q * math.cos(w), q * math.sin(w) * .8 - .2, .02 + lay * .27)
        t = flood - .3 + 1.3 * i / 80
        o, x = copy(a, (0, 0, -9)), r.uniform(-.6, .6)
        move(o, "at", (0, (x, 0, 3.3)), (max(.01, t), (x, 0, 3.3)), (t + .5, e), ease="QUAD", way="EASE_IN")
        move(o, "rot", (0, (r.random() * 300, r.random() * 300, 0)), (max(.01, t), (r.random() * 300, r.random() * 300, 0)), (t + .5, (r.uniform(-14, 14), r.uniform(-14, 14), r.random() * 90)), ease="LINEAR")
        show(o, max(.01, t))
    c, aim = camera((.2, -8.4, 2.6), (0, 0, 2.3), 42, 2.6, (0, -.4, 2.0))
    move(c, "at", (0, (.8, -8.6, 3.0)), (d, (-.3, -8.0, 2.4)), ease="LINEAR")
    handheld(c, .012, 6)


def outside(d, out):
    """Sweet cells stay whole. The ice has to wait outside."""
    lab()
    s = K.Mat("sugar", "#f7f4ee", .7)
    a = box(.15, .15, .15, s.m, (0, 0, -40), bevel=.015)
    r = random.Random(8)
    for i, (x, z, q) in enumerate(((-.85, 3.25, .82), (.9, 3.35, .8), (0, 1.75, .86))):
        g = cell(q, (x, 0, z))
        for j in range(9):
            w, u = r.random() * math.tau, r.uniform(.3, .7) * q
            copy(a, (u * math.cos(w), -.3, u * math.sin(w)), (r.random() * 90, r.random() * 90, 0), parent=g)
        for j in range(int(d * 2) + 2):
            key(g, "at", j / 2, (x, 0, z + (.03 if (j + i) % 2 else -.03)), "SINE", "EASE_IN_OUT")
        for o in spikes(16, q * 1.5 + .35, q * 1.13, (x, 0, z), 20 + i):
            move(o, "scale", (0, (.001,) * 3), (max(.02, out - .3), (.001,) * 3), (out + .5, (1, 1, 1)), ease="SINE", way="EASE_OUT")
    c, aim = camera((.2, -8.6, 2.8), (0, 0, 2.35), 42, 2.6, (0, -.5, 2.6))
    move(c, "at", (0, (-.8, -8.8, 3.0)), (d, (.7, -8.1, 2.6)), ease="LINEAR")
    handheld(c, .012, 7)


def thaws(d, thaw):
    floor(False)
    wood_(False, d)
    g = P.frog(1.5, (0, -.2, .05), (0, 0, 20), frost=.75)
    P.melt(g, (0, 1), (max(.02, thaw - .1), 1), (d + .1, 0))
    m = plain("#cfe9f7", .03, coat_weight=1, emission_color=(.5, .75, 1, 1), emission_strength=.2)
    r = random.Random(3)
    for i in range(14):
        a, t = r.random() * math.tau, thaw + r.random() * .9
        q = ball(.05, m, (0, 0, -9), (1, 1, 1.4))
        p = (1.0 * math.cos(a), -.3 - abs(.8 * math.sin(a)), r.uniform(.5, 1.1))
        move(q, "at", (0, p), (t, p), (t + .5, (p[0] * 1.05, p[1] - .05, .02)), ease="QUAD", way="EASE_IN")
        show(q, t, t + .55)
    c, aim = camera((-.3, -7.4, 1.6), (0, 0, 1.05), 44, 2.0, (0, -.8, 1.0), up=.05)
    move(c, "at", (0, (-.8, -7.8, 1.8)), (d, (.4, -6.8, 1.5)), ease="LINEAR")
    handheld(c, .012, 8)


def wakes(d, heart, brain, legs):
    """A frog you can see into. Heart, then brain, then legs."""
    lab()
    g = P.frog(1.75, (0, -.1, .55), (0, 0, 38), eyes=True, skin=bubble("#a9d8b0", .9))
    red, yel, leg = light_mat("#ff2a1c", 0), light_mat("#ffb52e", 0), light_mat("#58d86a", 0)
    h = group((0, -.32, .5), parent=g)
    blob([(-.07, 0, .04, .11, 1, 1, 1), (.07, 0, .04, .11, 1, 1, 1), (0, 0, -.06, .1, 1, 1, 1.3)], red, .03, parent=h)
    for i in range(int((d - heart) / .8) + 1):
        t = heart + i * .8
        for dt, v in ((0, 1), (.1, 1.4), (.25, 1.05), (.33, 1.25), (.5, 1)):
            key(h, "scale", t + dt, (v,) * 3, "SINE", "EASE_IN_OUT")
    blob([(-.06, 0, 0, .1, .9, 1.3, .9), (.06, 0, 0, .1, .9, 1.3, .9), (0, .12, -.02, .07, 1, 1, 1)], yel, .03, (0, -.5, .74), parent=g)
    for x in (-1, 1):
        tube([(x * .4, .55, .34), (x * .74, .15, .2), (x * .6, .42, .08), (x * .82, -.2, .05)], .045, leg, parent=g)
        tube([(x * .34, -.38, .42), (x * .45, -.5, .2), (x * .5, -.66, .05)], .035, leg, parent=g)
    for m, t, v in ((red, heart, 2.2), (yel, brain, 1.8), (leg, legs, 1.5)):
        P.K.glow_key(m, (0, .08), (max(.01, t - .05), .08), (t + .25, v), (d + .2, v))
    for w, t, x, c in (("1 HEART", heart, -1.1, "#a8261c"), ("2 BRAIN", brain, 0, "#a86a10"), ("3 LEGS", legs, 1.1, "#2f7a3a")):
        b = board(w, (x, -2.0, .02), w=1.04, h=.4, size=.225, posts=False, high=0, ink=c)
        move(b, "at", (0, (x, -2.4, -.9)), (max(.01, t - .1), (x, -2.4, -.9)), (t + .2, (x, -2.0, .02)), ease="CUBIC", way="EASE_OUT")
    cyl(1.5, .5, plain("#2a1a22", .4), (0, .1, 0), bevel=.06)
    c, aim = camera((.2, -9.2, 2.7), (0, 0, 1.6), 42, 2.8, (0, -.8, 1.4))
    move(c, "at", (0, (-.7, -9.5, 3.0)), (d, (.7, -9.0, 2.5)), ease="LINEAR")
    handheld(c, .012, 9)


def lily(r, at, rot=0):
    m = K.Mat("lily", "#4f8f3a", .4)
    m.color(m.ramp(m.noise(2, 4), (.3, "#3a7030"), (.7, "#76ad4a")))
    return slab([(0, 0)] + [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(12, 349, 8)], .05, m.m, at, (0, 0, rot), bevel=.012)


def pond(d, date):
    """Two of them, one pond."""
    w = K.Mat("pond", "#0f3f46", .05)
    w.bump(w.noise(1.6, 3, .5), .25, .05)
    box(30, 22, .3, w.m, (0, 6, -.3), bevel=0)
    for i, (x, y, r) in enumerate(((-1.05, -.1, 1.05), (1.15, .25, 1.1), (-2.7, 2.4, .8), (2.6, 2.8, .9), (.1, 2.9, .7), (-.2, -2.2, .55), (1.9, -1.9, .45))):
        lily(r, (x, y, .02), i * 47)
    fl = plain("#f3c9d6", .6, subsurface_weight=.3)
    for i in range(14):
        a = i / 14 * math.tau
        ball(.2, fl, (.1 + .16 * math.cos(a), 2.9 + .16 * math.sin(a), .22), (.5, 1.4, .18), rot=(28, 0, math.degrees(a) - 90))
    a = P.frog(.95, (-1.05, -.1, .05), (0, 0, 52))
    b = P.frog(.85, (3.4, .4, .05), (0, 0, -48), c1="#7a5a34", c2="#c9a066")
    P.hop(b, max(.3, date - .9), date - .15, (3.4, .4, .05), (1.1, .2, .05), 1.2)
    re, st = clay("#4f7a34", .7), clay("#5a3a20", .8)
    r = random.Random(2)
    for i in range(16):
        x, h = r.choice((-1, 1)) * r.uniform(1.8, 4), r.uniform(1.6, 3.2)
        y = r.uniform(3.6, 6)
        tube([(x, y, -.1), (x + .1, y, h * .6), (x + r.uniform(-.3, .3), y, h)], .03, re)
        if i % 2:
            cyl(.075, .5, st, (x + .06, y, h * .8), bevel=.03)
    sky(14, (-1, "#f3c98a"), (3, "#e59a78"), (8, "#8a7fa8"), (14, "#3f5590"), power=.6)
    world(.28, (.9, .85, 1))
    lamp((-5, -2, 4.5), (0, 0, .7), .9, 800, "#ffc98a")
    lamp((4, -6, 4), (0, 0, .7), 2.2, 330, "#cfd8ff")
    c, aim = camera((.2, -8.6, 2.2), (.05, 0, 1.0), 42, 2.6, (0, -.3, .7), up=.05)
    move(c, "at", (0, (-.8, -8.4, 1.7)), (d, (.6, -8.4, 2.3)), ease="LINEAR")
    handheld(c, .015, 10)


def ask(d):
    floor(False, 9)
    wood_(False, d)
    card("NEXT POWER?", ["sticky geckos?", "bat sonar?", "electric eels?"], (.05, -1.5, 1.2), (66, 0, 2), 3.2, 2.45)
    for x in (-1.15, 1.15):
        cyl(.05, 1.6, wood(), (x, -1.2, 0))
    box(1.5, 1.0, 2.1, K.Mat("stump", "#5a3f28", .9).m, (-.7, .6, 0), bevel=.2)
    P.frog(.85, (-.7, .35, 2.1), (0, 0, 22))
    c, aim = camera((0, -9.2, 2.4), (0, 0, 1.85), 42, 3, (0, -1.7, 1.2), up=.03)
    move(c, "at", (0, (-.8, -9.4, 2.6)), (d, (.6, -8.9, 2.2)), ease="SINE", way="EASE_OUT")
    handheld(c, .015, 11)


SETS = {"a": solid, "b": away, "c": alaska, "d": flatline, "e": wrecked, "f": sugar, "g": outside, "h": thaws, "i": wakes, "j": pond, "k": ask}
