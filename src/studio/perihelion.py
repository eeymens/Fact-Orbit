"""024: Earth is closest to the Sun in January."""
from . import props3d as P
from .props3d import *          # noqa: F403

CAPTION = {"c": 1210, "i": 1520, "j": 1560}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    jan, jul, why, tilt, north, low, beach = (at("in", 1) - .05, at("in", 1, 1) - .05, s[2][0], at("tilt", 2) - .05, at("in", 3) - .05, at("so", 3) - .05, s[4][0])
    cuts = {"a": (0, s[0][1], dict(sun=at("closest", 0))), "b": (s[1][0], jan, {}), "c": (jan, jul, dict(n=at("147", 1))), "d": (jul, s[1][1], dict(n=at("152", 1))),
            "e": (why, tilt, dict(fall_=at("doesn't", 2))), "f": (tilt, north, dict(deg=at("23.5", 3))), "g": (north, low, {}),
            "h": (low, s[3][1], dict(thin=at("spreads", 3))), "i": (beach, s[4][1], dict(sun=at("closest", 4))), "j": (s[5][0], s[5][1], {})}
    heard = [(0, "wind", .9), (at("closest", 0) - .2, "swish", .5), (s[1][0], "deep", .5), (jan, "creak", .3), (at("147", 1), "clunk", .5), (jul, "creak", .3),
             (at("152", 1), "clunk", .5), (why, "wind", .6), (at("doesn't", 2) + .3, "crash", .35), (tilt + .1, "creak", .6), (at("23.5", 3), "ding", .5),
             (north, "deep", .4), (low, "clunk", .3), (at("spreads", 3), "swish", .5), (beach, "sea", .8), (beach + 2.2, "sea", .7), (at("closest", 4), "ding", .3),
             (s[5][0], "sea", .4)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def snowman(at=(0, 0, 0), s=1.0, rot=(0, 0, 0)):
    g = group(at, rot)
    g.scale = (s, s, s)
    m, k = snow_mat(), plain("#17181a", .5)
    for z, r in ((.62, .78), (1.62, .56), (2.42, .4)):
        ball(r, m, (0, 0, z), parent=g, lump=.05)
    o = cyl(.075, .5, clay("#e2701c", .6), (0, -.36, 2.42), (90, 0, 0), g, bevel=0, r2=.01)
    for x in (-.14, .14):
        ball(.045, k, (x, -.37, 2.55), parent=g)
    for z in (1.4, 1.65, 1.9):
        ball(.05, k, (0, -.55 + (z - 1.65) ** 2, z), parent=g)
    sc = clay("#b3281c", .85)
    torus(.38, .1, sc, (0, 0, 2.08), (6, 0, 0), g)
    box(.2, .1, .7, sc, (.24, -.4, 1.4), (6, -8, 0), g, .04)
    t = wood("#24140b", "#5a3b22")
    for x in (-1, 1):
        tube([(x * .45, 0, 1.75), (x * .95, -.1, 2.1), (x * 1.25, -.1, 2.45)], .03, t, parent=g)
        tube([(x * .95, -.1, 2.1), (x * 1.2, -.15, 2.1)], .02, t, parent=g)
    cyl(.5, .06, k, (0, 0, 2.74), parent=g)
    cyl(.34, .5, k, (0, 0, 2.78), parent=g)
    cyl(.35, .1, sc, (0, 0, 2.8), parent=g, bevel=0)
    return g


def freezing(d, sun):
    """A snowman, and a sun that comes in very close."""
    ground("#c6d4e6", "#eef4fb", 12, 0, .5)
    n, sn = clay("#1f3f30", .9), snow_mat()
    for i, (x, y, h) in enumerate(((-2.3, 2.2, 2.4), (-3.1, 3.4, 3.0), (2.5, 3.2, 2.6), (3.3, 2.2, 2.2), (-1.2, 5, 2.4), (1.4, 5.4, 2.8))):
        pine(h, n, at=(x, y, 0), seed=i, snow=sn)
    sky(15, (-1, "#dfe7ef"), (4, "#a9c0d8"), (9, "#6f94bc"), (16, "#4a70a0"), power=.6)
    snowman((-.55, -.3, 0), .95, (0, 0, 8))
    P.thermometer((1.25, -.7, .1), 2.1, ((0, .34), (1.6, .1), (d, .07)), (0, 0, -8), c="#2f6fc0")
    o = sunball(1.25, (1.1, 9, 8.6))
    move(o, "at", (0, (1.4, 9.5, 9.6)), (max(.05, sun - .3), (1.4, 9.5, 9.4)), (sun + .7, (.75, 6, 5.55)), (d, (.7, 5.8, 5.5)), ease="SINE", way="EASE_IN_OUT")
    move(o, "scale", (0, (1, 1, 1)), (max(.05, sun - .3), (1, 1, 1)), (sun + .7, (1.15,) * 3), ease="SINE", way="EASE_IN_OUT")
    flurry(110, 3, d, .028, (4, 4, 7), .9, (0, -1, 3), light_mat("#ffffff", .9))
    world(.35, (.75, .85, 1))
    lamp((-5, -6, 6), (0, 0, 1.2), 1.4, 700, "#ffe9cf")
    lamp((5, -4, 4), (0, 0, 1.2), 2.6, 260, "#a9c6ff")
    c, aim = camera((.4, -9.6, 1.6), (.1, 0, 2.25), 40, 2.8, (-.3, -.7, 1.8))
    move(c, "at", (0, (.9, -9.0, 1.4)), (d, (-.3, -9.8, 1.8)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .025, 1)


SUN = (.42, 0, 0)


def orrery(z=1.5, tilt=0):
    """Sun off centre, Earth on a brass loop. The real orbit is far rounder than this; the shift of the Sun is what matters."""
    g = group((0, .4, z), (tilt, 0, 0))
    b = brass()
    tube([(1.95 * math.cos(a), 1.8 * math.sin(a), 0) for a in [i / 40 * math.tau for i in range(40)]], .028, b, parent=g, closed=True)
    s = sunball(.5, SUN, g)
    cyl(.05, z + .3, b, (SUN[0], 0, -z), parent=g)
    lamp((SUN[0], .4, z + .05), (0, .4, 5), .4, 160, "#ffb75a", seen=False)
    return g


def earth_on(g, a, d, r=.24):
    """a = [(t, angle)]; 0 degrees is January, nearest the Sun."""
    e = globe(r, parent=g)
    for i in range(int(d * 12) + 2):
        t = i / 12
        q = a[-1][1]
        for (t0, a0), (t1, a1) in zip(a, a[1:]):
            if t0 <= t <= t1:
                k = (t - t0) / (t1 - t0)
                q = a0 + (a1 - a0) * k * k * (3 - 2 * k)
                break
        w = math.radians(q)
        key(e, "at", t, (1.95 * math.cos(w), 1.8 * math.sin(w), 0), "LINEAR")
        key(e, "rot", t, (0, 23, t * 160), "LINEAR")
    return e


def wall():
    table("#2a1a12", "#54382a", ("#10182a", "#33476e"))


def orbit(d):
    wall()
    g = orrery(1.6, 24)
    earth_on(g, [(0, -150), (d, -20)], d)
    lamp((-4, -4, 6), (0, 0, 1.5), 1, 420, "#ffe2bd")
    c, aim = camera((0, -7.8, 5.2), (0, .3, 1.55), 40, 2.8, (0, 0, 1.6))
    move(c, "at", (0, (-.8, -8.4, 4.4)), (d, (.4, -7.4, 5.4)), ease="LINEAR")
    handheld(c, .015, 2)


def distance(d, n, near):
    wall()
    g = orrery(1.9, 0)
    earth_on(g, [(0, -40 if near else 140), (max(.4, n - .5), 0 if near else 180), (d, 0 if near else 180)], d, .3)
    x = 1.95 if near else -1.95
    p = [(SUN[0] + (.5 if near else -.5), .1, 1.9), (x - (.3 if near else -.3), .1, 1.9)]
    draw(tube(p, .022, light_mat("#ffe2a0", 1.6), smooth=False), max(.05, n - .5), n)
    b = board(["JANUARY" if near else "JULY", "147 million km" if near else "152 million km"], (0, -1.6, .02), w=2.9, h=1.05, size=.42, posts=False, high=0)
    move(b, "at", (0, (0, -4.6, -1.6)), (max(.02, n - .25), (0, -4.6, -1.6)), (n + .15, (0, -1.6, .02)), ease="CUBIC", way="EASE_OUT")
    lamp((-4, -5, 6), (0, 0, 1.5), 1, 460, "#ffe2bd")
    lamp((4, -2, 4), (0, 0, 1.5), 1.6, 160, "#8fb0e6")
    s = 1 if near else -1
    c, aim = camera((.5 * s, -8.6, 3.3), (.12 * s, 0, 1.75), 42, 2.8, (.3 * s, -.2, 1.8))
    move(c, "at", (0, (-.8 * s, -8.8, 3.7)), (d, (.8 * s, -8.0, 3.0)), ease="LINEAR")
    handheld(c, .015, 3 + near)


def coat(d, fall_):
    """If the Sun is so close, why the coat? The easy answer falls over."""
    ground("#c6d4e6", "#eef4fb", 12, 0, .5)
    n, sn = clay("#1f3f30", .9), snow_mat()
    for i, (x, y, h) in enumerate(((-2.3, 2.6, 2.4), (2.6, 3.0, 2.8), (.6, 4.4, 2.6))):
        pine(h, n, at=(x, y, 0), seed=i, snow=sn)
    sky(15, (-1, "#dfe7ef"), (4, "#a9c0d8"), (9, "#6f94bc"), (16, "#4a70a0"), power=.6)
    g, a, b = figure(1.35, (-.75, -.2, 0), (0, 0, 14), coat="#8a3f6a")
    torus(.42, .12, clay("#e9b23c", .9), (-.75, -.2, 1.72), (4, 0, 0))
    for arm, s in ((a, -1), (b, 1)):
        ks = [(0, (0, s * 40, 0))] + [(i / 7, (0, s * (62 + (5 if i % 2 else -5)), 0)) for i in range(2, int(d * 7))]
        move(arm, "rot", *ks, ease="SINE", way="EASE_IN_OUT")
    for i in range(int(d * 14)):
        key(g, "at", i / 14, (-.75 + (.018 if i % 2 else -.018), -.2, 0), "LINEAR")
    q = board("DISTANCE?", (.85, -1.1, 0), (0, 0, -6), 1.75, .56, .37, high=1.0)
    move(q, "rot", (0, (0, 0, -6)), (fall_, (0, 0, -6)), (fall_ + .55, (-88, 0, -6)), (fall_ + .68, (-80, 0, -6)), (fall_ + .8, (-88, 0, -6)), ease="QUAD", way="EASE_IN")
    flurry(110, 5, d, .028, (4, 4, 7), .9, (0, -1, 3), light_mat("#ffffff", .9))
    world(.35, (.75, .85, 1))
    lamp((-5, -6, 6), (0, 0, 1.2), 1.4, 700, "#ffe9cf")
    lamp((5, -4, 4), (0, 0, 1.2), 2.6, 260, "#a9c6ff")
    c, aim = camera((.3, -9.0, 1.7), (.05, 0, 1.7), 42, 2.6, (0, -.7, 1.5))
    move(c, "at", (0, (-.7, -9.2, 1.5)), (d, (.7, -8.6, 1.8)), ease="LINEAR")
    handheld(c, .02, 5)


def lean(d, deg):
    """The desk globe tips over by 23.5 degrees and stays there."""
    wall()
    b = brass()
    cyl(.85, .12, b, (0, 0, 0), bevel=.04)
    cyl(.09, .75, b, (0, 0, .1))
    g = group((0, 0, 2.25))
    move(g, "rot", (0, (0, 0, 0)), (.12, (0, 0, 0)), (.75, (0, 25.5, 0)), (1.05, (0, 23.5, 0)), ease="SINE", way="EASE_IN_OUT")
    tube([(1.5 * math.sin(math.radians(a)), 0, -1.5 * math.cos(math.radians(a))) for a in range(0, 181, 10)], .055, b, parent=g, smooth=False)
    tube([(0, 0, -1.5), (0, 0, 2.45)], .03, steel(), parent=g, smooth=False)
    ball(.075, b, (0, 0, 2.45), parent=g)
    s = group(parent=g)
    globe(1.28, parent=s, lon=20)
    move(s, "rot", (0, (0, 0, 0)), (d, (0, 0, 70)), ease="LINEAR")
    tube([(0, -.05, 3.7), (0, -.05, 4.85)], .014, plain("#e9e2d0", .5), smooth=False)
    draw(tube([(2.4 * math.sin(math.radians(a)), -.05, 2.25 + 2.4 * math.cos(math.radians(a))) for a in range(0, 24, 2)], .03, paint("#d8402f", .3), smooth=False), max(.1, deg - .3), deg + .1)
    q = board("23.5°", (1.25, -1.3, .02), (0, 0, -6), 1.45, .66, .52, high=0, posts=False, ink="#a8261c")
    move(q, "at", (0, (1.25, -4, -1.3)), (max(.02, deg - .2), (1.25, -4, -1.3)), (deg + .2, (1.05, -1.4, .02)), ease="CUBIC", way="EASE_OUT")
    lamp((-4, -4.5, 6), (0, 0, 2.2), .9, 760, "#ffe2bd")
    lamp((4, -1, 3), (0, 0, 2.2), 1.6, 240, "#8fb0e6")
    c, aim = camera((.3, -8.8, 2.6), (.1, 0, 2.25), 42, 2.8, (0, -1.2, 2.3))
    move(c, "at", (0, (-.7, -9.0, 2.9)), (d, (.8, -8.4, 2.4)), ease="LINEAR")
    handheld(c, .012, 6)


def away(d):
    """January: the lamp shines from the right, the north leans left, into the dark."""
    space(d, 5, 300)
    g = group((-.35, 0, 2.55), (0, -23.5, 0))
    s = group(parent=g)
    globe(1.55, parent=s, lon=10, snow=True)
    move(s, "rot", (0, (0, 0, 0)), (d, (0, 0, 60)), ease="LINEAR")
    tube([(0, 0, -2.05), (0, 0, 2.05)], .03, steel(), parent=g, smooth=False)
    f = group((0, 0, 1.95), parent=g)
    box(.8, .02, .42, paint("#d8402f", .4), (.42, 0, 0), parent=f, bevel=0)
    text("NORTH", .23, plain("#ffffff", .7), (.42, -.014, .21), (90, 0, 0), .002, "Anton-Regular", f)
    sunball(.62, (2.35, -1.2, 2.55))
    lamp((5.5, -2.6, 2.55), (-.35, 0, 2.55), .5, 900, "#ffe6b8", seen=False)
    lamp((-5, -4, 3), (-.35, 0, 2.55), 2, 28, "#6f8fff")
    c, aim = camera((.2, -9.0, 2.7), (0, 0, 2.35), 42, 2.8, (-.3, -1.4, 2.6))
    move(c, "at", (0, (-.8, -9.3, 2.9)), (d, (.6, -8.6, 2.6)), ease="LINEAR")
    handheld(c, .015, 7)


def spread(d, thin):
    """The same torch, straight down and then from low down: the light smears out."""
    m = K.Mat("tile", "#5b6c86", .85)
    box(14, 12, .3, plain("#3c4a62", .9), (0, 2, -.3))
    t = plain("#74879f", .85)
    a = box(.56, .56, .05, t, (0, 0, -40), bevel=.015)
    for i in range(-10, 11):
        for j in range(-4, 12):
            copy(a, (i * .6, j * .6 - .6, 0))
    sky(9, (-1, "#0c1220"), (5, "#22304c"), (12, "#0c1220"), power=.4)
    world(.14, (.6, .7, 1))
    P0, piv = 78, Vector((-.4, .3, .05))
    g = group(piv, (0, 0, 0))
    h = group((0, 0, 2.45), (180, 0, 0), g)
    st = paint("#c23b2a", .3)
    cyl(.2, 1.1, st, (0, 0, -1.35), parent=h)
    cyl(.2, .35, st, (0, 0, -.3), parent=h, r2=.36)
    cyl(.33, .02, light_mat("#ffe2a0", 3), (0, 0, .04), parent=h, bevel=0)
    l_ = bpy.data.lights.new("torch", "SPOT")
    l_.energy, l_.spot_size, l_.spot_blend, l_.shadow_soft_size, l_.color = 700, math.radians(26), .12, .05, rgb("#ffdc9a")
    o = bpy.data.objects.new("torch", l_)
    bpy.context.collection.objects.link(o)
    o.parent, o.location = g, (0, 0, 2.35)
    move(g, "rot", (0, (0, 8, 0)), (max(.1, thin - .5), (0, 12, 0)), (thin + .7, (0, 62, 0)), (d, (0, 65, 0)), ease="SINE", way="EASE_IN_OUT")
    lamp((-3, -6, 5), (0, 0, .5), 1.8, 90, "#a9c0ff")
    c, aim = camera((.1, -8.6, 4.6), (.35, .2, 1.2), 40, 3.2, (0, 0, .5))
    move(c, "at", (0, (-.6, -8.8, 4.9)), (d, (.7, -8.2, 4.4)), ease="LINEAR")
    handheld(c, .012, 8)


def kangaroo(s=1.0, at=(0, 0, 0), rot=(0, 0, 0)):
    """Sitting up, looking towards -y, in sunglasses."""
    g = group(at, rot)
    g.scale = (s, s, s)
    m = K.Mat("roo", "#a5693c", .75)
    m.color(m.ramp(m.noise(2.4, 4), (.3, "#87512c"), (.7, "#b97c4a"))).bump(m.noise(12, 4, .6), .3, .02)
    p = [(0, .15, .75, .52, .95, .95, 1.1), (0, .02, 1.35, .36, .95, .9, 1.25), (0, -.05, 1.85, .2, 1, 1, 1.2), (0, -.12, 2.2, .26, .95, 1.05, .95), (0, -.42, 2.12, .15, .9, 1.25, .8)]
    for x in (-1, 1):
        p += [(x * .42, .1, .5, .3, .7, 1.2, 1.1), (x * .44, -.25, .12, .2, .8, 2.4, .6), (x * .34, -.12, 1.4, .1, .9, .9, 1.7), (x * .32, -.32, 1.15, .075, .9, 1.4, 1), (x * .15, -.02, 2.52, .085, .8, .5, 2.4), (x * .17, 0, 2.72, .06, .8, .5, 2.2)]
    for i in range(6):
        p.append((.1 * i, .55 + .24 * i, .28 - .02 * i, .24 - .028 * i, 1, 1.3, .9))
    blob(p, m.m, .045, parent=g)
    ball(.36, clay("#dcb98a", .8), (0, -.24, .95), (.8, .5, 1.25), g)
    ball(.07, plain("#17110d", .3), (0, -.62, 2.16), (1.1, .7, .8), g)
    k = plain("#0c0d10", .04)
    for x in (-1, 1):
        cyl(.13, .04, k, (x * .145, -.36, 2.28), (90, 0, x * 8), g, bevel=.012)
    box(.1, .03, .035, k, (0, -.385, 2.28), parent=g, bevel=0)
    return g


def beach(d, sun):
    sand = K.Mat("sand", "#e3c48c", .95)
    sand.color(sand.ramp(sand.noise(1.2, 4), (.3, "#d3b078"), (.7, "#efd6a4"))).bump(sand.noise(3, 4, .7), .5, .05)
    cyl(9, .5, sand.m, (0, -3.2, -.5), bevel=.1)
    sea = K.Mat("sea", "#1f8fa3", .08)
    sea.bump(sea.noise(1.3, 3, .5, (.5, 1.6, 1)), .5, .12)
    w = box(40, 14, .3, sea.m, (0, 11, -.42), bevel=0)
    f = box(40, .5, .05, plain("#f3f7f7", .8), (0, 4.1, -.14), bevel=.02)
    for i in range(int(d * 1.2) + 2):
        key(f, "at", i / 1.2, (0, 4.1 - (.45 if i % 2 else 0), -.13), "SINE", "EASE_IN_OUT")
    sky(18, (-1, "#d8eef0"), (3, "#8fcbe0"), (9, "#3f93cc"), (17, "#1f63a8"), power=.8)
    kangaroo(1.0, (-.55, -.2, 0), (0, 0, 10))
    u = group((.85, .7, 0), (0, 10, 0))
    cyl(.045, 3.1, plain("#efe9da", .5), parent=u)
    r, wht = plain("#d8402f", .7), plain("#f3ede0", .7)
    n = 12
    for i in range(n):
        me = bpy.data.meshes.new("u")
        a, b = i / n * math.tau, (i + 1) / n * math.tau
        me.from_pydata([(0, 0, 3.25), (1.35 * math.cos(a), 1.35 * math.sin(a), 2.65), (1.35 * math.cos(b), 1.35 * math.sin(b), 2.65)], [], [(0, 1, 2)])
        o = bpy.data.objects.new("u", me)
        bpy.context.collection.objects.link(o)
        K._done(o, r if i % 2 else wht, parent=u, smooth=False)
    box(1.1, 1.9, .03, plain("#2f7f8c", .9), (1.05, -.9, .0), (0, 0, -14), bevel=.01)
    b = P.soccer(.01, (0, 0, -9))
    q = ball(.27, paint("#efb52a", .3), (-1.5, -1.3, .27))
    board("JANUARY", (1.0, -1.6, .02), (0, 0, -8), 1.55, .5, .36, high=.3)
    s = sunball(.85, (-1.5, 14, 8.2), power=1.9)
    move(s, "scale", (0, (.75,) * 3), (max(.1, sun - .2), (.75,) * 3), (sun + .8, (1.25,) * 3), ease="SINE", way="EASE_IN_OUT")
    world(.45, (.85, .95, 1))
    lamp((-5, -5, 8), (0, 0, 1), .9, 1700, "#fff0d0")
    lamp((5, -6, 3), (0, 0, 1), 2.6, 220, "#cfe6ff")
    c, aim = camera((.4, -9.4, 1.8), (.1, 0, 1.95), 40, 3, (-.3, -.6, 1.7))
    move(c, "at", (0, (1.0, -9.6, 1.6)), (d, (-.5, -9.0, 2.0)), ease="LINEAR")
    handheld(c, .02, 9)


def ask(d):
    wall()
    card("PLANET EARTH", ["tides?", "deserts?", "earthquakes?"], (.05, -.95, .02), (0, 0, 3), 3.4, 2.55)
    cyl(.4, .1, brass(), (.1, 1.55, 0))
    cyl(.06, .4, brass(), (.1, 1.55, .1))
    g = group((.1, 1.55, 1.2), (0, 23.5, 0))
    s = group(parent=g)
    globe(.78, parent=s, lon=20)
    move(s, "rot", (0, (0, 0, 0)), (d, (0, 0, 90)), ease="LINEAR")
    lamp((-4, -3, 6), (0, 0, .5), .9, 620, "#ffe2bd")
    lamp((4, 1, 4), (0, 0, .5), 1.4, 240, "#8fb0e6")
    c, aim = camera((-.3, -6.8, 5.4), (0, .15, .5), 42, 3.2, (0, -.9, 0), up=.04)
    move(c, "at", (0, (-.8, -7.0, 5.6)), (d, (.6, -6.5, 5.2)), ease="SINE", way="EASE_OUT")
    handheld(c, .012, 10)


SETS = {"a": freezing, "b": orbit, "c": lambda d, n: distance(d, n, True), "d": lambda d, n: distance(d, n, False), "e": coat, "f": lean, "g": away,
        "h": spread, "i": beach, "j": ask}
