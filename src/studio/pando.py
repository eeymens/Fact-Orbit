"""022: a forest that is one tree."""
from . import props3d as P
from .props3d import *          # noqa: F403

CAPTION = {"b": 1500, "c": 1610, "i": 1560, "j": 1560}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    n, root = at("about", 1) - .05, at("a", 1) - .05
    push, deer_, fence = at("keep", 2), at("but", 4) - .05, at("so", 4) - .05
    cuts = {"a": (0, s[0][1], {}), "b": (s[1][0], n, {}), "c": (n, root, dict(n=at("47,000", 1))), "d": (root, s[1][1], dict(glow=at("single", 1))),
            "e": (s[2][0], s[2][1], dict(push=push, same=at("exactly", 2))), "f": (s[3][0], s[3][1], dict(put=at("put", 3), kg=at("6", 3))),
            "g": (s[4][0], deer_, dict(i=at("i", 4))), "h": (deer_, fence, dict(eat=at("eating", 4))), "i": (fence, s[4][1], dict(n=at("60", 4))),
            "j": (s[5][0], s[5][1], {})}
    heard = [(0, "wind", .7), (s[1][0], "wind", .4), (at("47,000", 1) - .3, "ratchet", .5), (root, "creak", .4), (at("single", 1), "hum", .3),
             (push, "creak", .5), (push + .5, "pop", .5), (push + .9, "pop", .5), (push + 1.4, "pop", .5), (s[3][0] + .5, "thud", .8), (at("6", 3), "clunk", .5),
             (at("i", 4), "stamp", .4), (at("eating", 4), "squish", .6), (at("eating", 4) + .4, "squish", .5), (fence + .3, "thud", .4), (fence + .8, "thud", .4),
             (fence + 1.3, "thud", .4), (at("60", 4), "ding", .4), (s[5][0], "wind", .4)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def grove(n=26, seed=1, clear=1.5, y0=.6, y1=9, h=(3.4, 5.2), floor=True, sky_=True, x=5.5):
    r, mb, ml = random.Random(seed), bark(), leaf_mat()
    ts = [aspen(4.4, (0, 0, -60), i, mb, ml) for i in range(3)]
    for i in range(n):
        yy = y0 + (y1 - y0) * (i / n) ** 1.2
        copy(ts[i % 3], (r.uniform(-1, 1) * (x * .45 + yy * .4), yy, 0), (0, 0, r.random() * 360), r.uniform(*h) / 4.4)
    if floor:
        ground("#6d6a2c", "#b98f35", 13, 0, .7)
        leaves(1500, .06, ml, [(0, 2, .03, 7, .003)], 5)
    if sky_:
        sky(17, (-1, "#f3dcae"), (3, "#bcd0d6"), (8, "#6fa0c6"), (16, "#3a6ea6"), power=.7)
        world(.3, (.8, .9, 1))
        lamp((-6, -3, 7), (0, 1, 1.5), .9, 1500, "#ffd9a0")
        lamp((5, -6, 4), (0, 0, 1.5), 2.6, 320, "#d6e4ff")
    return ts, mb, ml


def forest(d):
    ts, _, _ = grove(34)
    copy(ts[0], (-1.9, -1.2, 0), (0, 0, 40), 1.15)
    copy(ts[1], (2.0, -.6, 0), (0, 0, 140), 1.25)
    c, aim = camera((.5, -9.6, 1.4), (0, 0, 2.5), 36, 2.8, (0, .5, 2))
    move(c, "at", (0, (.9, -10.4, 1.2)), (d, (-.3, -8.6, 1.7)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .02, 1)


def name(d):
    """The name, cut into the bark."""
    _, mb, ml = grove(20, 3, y0=2.5)
    o = tube([(.0, 0, -.2), (.08, 0, 2), (0, 0, 7)], .62, mb)
    k = plain("#2a1c10", .9)
    for i, ch in enumerate("PANDO"):
        text(ch, .62, k, (.03, -.63, 3.45 - i * .52), (90, 0, 0), .02, "Anton-Regular")
    board("UTAH", (1.2, -.8, 0), (0, 0, -8), 1.25, .56, .44, high=.75)
    c, aim = camera((.8, -7.6, 2.0), (.15, 0, 2.2), 42, 2.0, (0, -.6, 2.4))
    move(c, "at", (0, (1.4, -8.0, 1.5)), (d, (.0, -7.2, 2.3)), ease="LINEAR")
    handheld(c, .02, 2)


def trunks(d, n):
    grove(40, 5, y0=1.5, h=(3.0, 4.4))
    counter((0, -1.4, .02), [(0, 46930), (max(.1, n - .3), 46950), (n + .5, 47000), (d, 47000)], 5, .82, case=paint("#7a4a1c", .4, True))
    board("TRUNKS", (0, -1.4, 1.02), w=1.7, h=.46, size=.34, posts=False, high=0)
    lamp((-2, -7, 4), (0, -1.4, .6), 1.2, 200, "#fff0dc")
    c, aim = camera((.3, -8.8, 1.6), (0, 0, 1.95), 40, 2.8, (0, -1.8, .8))
    move(c, "at", (0, (-.7, -9.0, 1.4)), (d, (.7, -8.5, 1.8)), ease="LINEAR")
    handheld(c, .02, 3)


def cutaway(d, lit=None, seeds=(-1.55, -.35, .95, 1.9)):
    """A slice of ground: trees above, one root below. Returns the root's glow material."""
    _, mb, ml = grove(12, 7, y0=3.2, h=(2.6, 3.4), floor=False)
    z = 2.45
    box(9, 4, 4.6, soil(), (0, 1.1, z - 4.6), bevel=.06)
    gr = K.Mat("turf", "#6d6a2c", .95)
    gr.color(gr.ramp(gr.noise(1.4, 4), (.3, "#6d6a2c"), (.7, "#b98f35"))).bump(gr.noise(9, 4, .7), .8, .06)
    box(9, 4.05, .14, gr.m, (0, 1.1, z), bevel=.05)
    leaves(500, .05, ml, [(0, 1.0, z + .17, 3.4, .003)], 5)
    rt = plain("#d9b383", .6, emission_color=(1, .55, .15, 1), emission_strength=0)
    r = random.Random(4)
    main = [(x, -.95 + .05 * math.sin(x * 3), z - 1.15 + .16 * math.sin(x * 1.7)) for x in [-4.4 + i * .55 for i in range(17)]]
    tube(main, .11, rt)
    for i in range(24):
        x = r.uniform(-3.4, 3.4)
        q = z - 1.15 + .16 * math.sin(x * 1.7)
        a, L = r.choice((-1, 1)), r.uniform(.4, 1.0)
        tube([(x, -.94, q), (x + a * L * .5, -.97, q - L * .3), (x + a * L * .8, -.93, q - L * .9)], r.uniform(.02, .045), rt)
    for x in seeds:
        q = z - 1.15 + .16 * math.sin(x * 1.7)
        tube([(x, -.93, z + .12), (x + .04, -.93, z - .5), (x + .15, -.94, q)], .08, rt)
    if lit is not None:
        e = rt.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        for t, v in ((0, 0), (lit, 0), (lit + .5, .55), (d, .5)):
            e.default_value = v
            e.keyframe_insert("default_value", frame=t * FPS)
    lamp((-3, -7, 4.5), (0, -.9, 1.6), 1.6, 420, "#ffe9cf")
    return z, mb, ml


def roots(d, glow):
    z, mb, ml = cutaway(d, glow)
    for i, (x, h) in enumerate(((-1.55, 2.6), (-.35, 3.0), (.95, 2.7), (1.9, 2.9))):
        aspen(h, (x, -.55, z + .1), i, mb, ml, 700)
    c, aim = camera((.4, -10.0, 2.6), (0, 0, 2.35), 40, 3.2, (0, -.9, 2))
    move(c, "at", (0, (.9, -10.2, 4.0)), (d, (-.3, -9.6, 2.2)), ease="SINE", way="EASE_IN_OUT")
    move(aim, "at", (0, (0, 0, 3.2)), (d, (0, 0, 2.2)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .015, 4)


def clones(d, push, same):
    z, mb, ml = cutaway(d, .3)
    o = aspen(3.0, (-1.55, -.55, z + .1), 1, mb, ml, 700)
    a = aspen(3.0, (0, 0, -60), 1, mb, ml, 700)
    for i, (x, k) in enumerate(((-.35, .62), (.95, .75), (1.9, .55))):
        t = push + .45 + i * .45
        q = copy(a, (x, -.55, z + .1))
        move(q, "scale", (0, (.001,) * 3), (t, (.001,) * 3), (t + 1.1, (k,) * 3), (d + .5, (k * 1.12,) * 3), ease="SINE", way="EASE_OUT")
        cyl(.13, .05, soil(), (x, -.55, z + .1), r2=.05)
    for i, x in enumerate((-1.55, -.35, .95, 1.9)):                       # the same label on every one
        g = group((x - .02, -.98, z + .42), (0, -8 + 5 * i, 0))
        box(.56, .02, .26, paper("#f6eed8"), parent=g, bevel=0)
        text("PANDO", .15, plain("#a8261c", .8), (0, -.014, .13), (90, 0, 0), .002, "Anton-Regular", g)
        t = same + i * .16
        move(g, "scale", (0, (.001,) * 3), (t, (.001,) * 3), (t + .2, (1, 1, 1)), ease="SINE", way="EASE_OUT")
    c, aim = camera((-.3, -9.4, 2.9), (.1, 0, 2.55), 40, 3.2, (0, -.8, 2.4))
    move(c, "at", (0, (-1.0, -9.8, 2.6)), (d, (.7, -9.0, 3.1)), ease="LINEAR")
    handheld(c, .015, 5)


def scale(d, put, kg):
    """The forest goes on the kitchen scale."""
    table(back=("#23302c", "#58756a"))
    s = paint("#2f6f73", .3)
    box(2.5, 1.6, 1.15, s, bevel=.16)
    cyl(1.25, .1, steel("#c3c8cd", .2), (0, 0, 1.3), bevel=.03)
    cyl(.2, .2, steel(), (0, 0, 1.13))
    g, a, b = clock(.5, (0, -.72, .58), marks=20)
    b.scale = (.001,) * 3
    t0 = max(.35, put + .45)
    move(a, "rot", (0, (0, 0, 0)), (t0, (0, 0, 0)), (kg, (0, 262, 0)), (kg + .3, (0, 248, 0)), (d, (0, 252, 0)), ease="SINE", way="EASE_OUT")
    f, r, mb, ml = group((0, 0, 1.4)), random.Random(2), bark(), leaf_mat()
    cyl(1.12, .16, soil(), parent=f, bevel=.04)
    ts = [aspen(2.0, (0, 0, -60), i, mb, ml, 500) for i in range(3)]
    for i in range(20):
        q, w = r.random() ** .5 * .95, i * 2.4
        copy(ts[i % 3], (q * math.cos(w), q * math.sin(w), .14), (0, 0, r.random() * 360), r.uniform(.8, 1.15), f)
    move(f, "at", (0, (0, 0, 4.6)), (t0, (0, 0, 1.4)), (t0 + .1, (0, 0, 1.34)), (t0 + .3, (0, 0, 1.4)), ease="QUAD", way="EASE_IN")
    b = board("6 MILLION KG", (0, -1.75, .02), w=2.7, h=.56, size=.42, posts=False, high=0)
    move(b, "at", (0, (0, -4.5, -1.2)), (max(.02, kg - .3), (0, -4.5, -1.2)), (kg + .15, (0, -1.75, .02)), ease="CUBIC", way="EASE_OUT")
    lamp((-4, -5, 6), (0, 0, 1.6), 1.1, 700, "#ffdcae")
    lamp((4, -1, 4), (0, 0, 1.6), 1.6, 280, "#a9d0d6")
    c, aim = camera((.3, -8.8, 2.4), (0, 0, 1.95), 42, 2.8, (0, -.5, 1.8))
    move(c, "at", (0, (-.8, -9.0, 2.7)), (d, (.7, -8.3, 2.2)), ease="LINEAR")
    handheld(c, .012, 6)


def meaning(d, i):
    table(back=("#23302c", "#58756a"))
    g = group((0, .2, .35), (-8, 0, 3))
    box(3.0, .14, 2.3, wood("#3a2012", "#6e4326", .35), parent=g, bevel=.05)
    box(2.75, .06, 2.05, brass("#c9983f", .3), (0, -.08, .12), parent=g, bevel=.02)
    k = plain("#2a1c10", .7)
    text("PANDO", .78, k, (0, -.115, 1.6), (90, 0, 0), .006, "DMSerifDisplay-Regular", g, spacing=1.06)
    box(1.9, .01, .02, k, (0, -.115, 1.12), parent=g, bevel=0)
    text("I SPREAD", .5, plain("#8e1f16", .6), (0, -.115, .68), (90, 0, 0), .006, "DMSerifDisplay-Regular", g, spacing=1.06)
    r, ml = random.Random(3), leaf_mat()
    a = leaves(1, .12, ml, [(0, 0, 0, .01, 1)], 2, (0, 0, -30))
    for j in range(26):
        x, y = r.uniform(-2.4, 2.4), r.uniform(-2.6, -.4)
        o, t = copy(a, (x, y, 5), scale=r.uniform(.8, 1.5)), r.uniform(-.8, d * .8)
        move(o, "at", (max(0, t - 1.6), (x + r.uniform(-.8, .8), y, 4.2)), (max(.05, t + 1.0), (x, y, .03)), ease="SINE", way="EASE_IN_OUT")
        move(o, "rot", (max(0, t - 1.6), (r.random() * 360, r.random() * 360, 0)), (max(.05, t + 1.0), (r.uniform(-20, 20), r.uniform(-20, 20), r.random() * 360)), ease="LINEAR")
    lamp((-4, -4, 6), (0, 0, 1.2), .9, 620, "#ffdcae")
    lamp((4, -1, 4), (0, 0, 1.2), 1.4, 220, "#a9d0d6")
    c, aim = camera((.2, -7.6, 2.0), (0, 0, 1.45), 42, 2.4, (0, .1, 1.5))
    move(c, "at", (0, (.8, -8.0, 2.2)), (d, (-.3, -7.2, 1.9)), ease="LINEAR")
    handheld(c, .012, 7)


def bite(d, eat):
    ts, mb, ml = grove(16, 9, y0=2.6)
    g, h = P.deer(1.12, (-.8, .3, 0), (0, 0, -12))
    q = group((1.05, -.35, 0))
    aspen(1.75, (0, 0, 0), 2, mb, ml, 160).parent = q
    copy(ts[0], (2.0, .5, 0), scale=.32)
    copy(ts[1], (.4, -1.5, 0), scale=.27)
    ks = [(0, (0, 8, 0)), (max(.05, eat - .3), (0, 26, 0))]
    for i in range(6):
        ks.append((eat + i * .2, (0, 30 if i % 2 else 36, 0)))
    move(h, "rot", *ks, ease="SINE", way="EASE_IN_OUT")
    move(q, "rot", (0, (0, 0, 0)), (eat, (0, -5, 0)), (eat + .2, (0, 5, 0)), (eat + .4, (0, -6, 0)), (eat + .6, (0, 4, 0)), (d + .3, (0, 0, 0)), ease="SINE", way="EASE_IN_OUT")
    c, aim = camera((.4, -8.6, 1.3), (0, 0, 1.6), 42, 2.0, (.4, -.2, 1.5))
    move(c, "at", (0, (-.6, -8.8, 1.2)), (d, (.7, -8.0, 1.5)), ease="LINEAR")
    handheld(c, .02, 8)


def fenced(d, n):
    ts, mb, ml = grove(30, 11, y0=1.4, h=(3.2, 4.6))
    w = wood("#5a3b22", "#9a6c42", .8)
    for i in range(9):
        x, t = -3.6 + i * .9, .15 + i * .13
        o = box(.13, .13, 1.55, w, (x, -.6, 0), bevel=.02)
        move(o, "at", (0, (x, -.6, 3.2)), (t, (x, -.6, 3.2)), (t + .3, (x, -.6, 0)), ease="QUAD", way="EASE_IN")
        show(o, t)
    for k in range(5):
        draw(tube([(-3.7, -.68, .28 + k * .28), (3.7, -.68, .28 + k * .28)], .016, steel("#aab1b8", .3), smooth=False), 1.2 + k * .06, 1.9 + k * .06)
    s = soccer(.42, (0, -1.9, .42))
    move(s, "at", (0, (-4.2, -2.1, .42)), (max(.2, n - .9), (-4.2, -2.1, .42)), (n + .3, (-.95, -1.9, .42)), ease="SINE", way="EASE_OUT")
    move(s, "rot", (0, (0, -430, 0)), (max(.2, n - .9), (0, -430, 0)), (n + .3, (0, 0, 0)), ease="SINE", way="EASE_OUT")
    b = board("x 60 FIELDS", (.75, -1.9, .1), w=2.0, h=.6, size=.4, posts=False, high=0)
    move(b, "scale", (0, (.001,) * 3), (n, (.001,) * 3), (n + .3, (1, 1, 1)), ease="CUBIC", way="EASE_OUT")
    lamp((-2, -8, 4), (0, -1.9, .6), 1.2, 200, "#fff0dc")
    c, aim = camera((.4, -9.6, 1.9), (0, 0, 2.05), 40, 2.8, (0, -1.2, 1.2))
    move(c, "at", (0, (-.9, -9.4, 1.5)), (d, (.7, -9.6, 2.2)), ease="LINEAR")
    handheld(c, .02, 9)


def ask(d):
    grove(26, 13, y0=1.6)
    card("NEXT GIANT?", ["blue whale?", "sequoias?", "giant fungus?"], (.05, -1.5, 1.2), (66, 0, 2), 3.2, 2.45)
    for x in (-1.15, 1.15):
        cyl(.05, 1.6, wood(), (x, -1.2, 0))
    lamp((-2, -8, 5), (0, -1.5, 1.2), 1.2, 240, "#fff0dc")
    c, aim = camera((0, -9.2, 2.3), (0, 0, 1.75), 42, 3, (0, -1.7, 1.2), up=.03)
    move(c, "at", (0, (-.8, -9.4, 2.5)), (d, (.6, -8.9, 2.1)), ease="SINE", way="EASE_OUT")
    handheld(c, .015, 10)


SETS = {"a": forest, "b": name, "c": trunks, "d": roots, "e": clones, "f": scale, "g": meaning, "h": bite, "i": fenced, "j": ask}
