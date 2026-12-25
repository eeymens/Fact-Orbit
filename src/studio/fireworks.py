"""019: every firework colour is a metal."""
from . import props3d as P
from .props3d import *          # noqa: F403

RED, ORANGE, YELLOW, LIME, BLUE = "#ff1c0c", "#ff5a08", "#ffbe14", "#22d83c", "#1c3cff"
VIEW, GLOW = ("Standard", .25), .55         # pure colours, and light that spills a little

def core(c):
    """The brighter, paler heart of a coloured flame."""
    return "#" + "".join(f"{int(int(c[i:i + 2], 16) * .55 + 255 * .45):02x}" for i in (1, 3, 5))
CAPTION = {"b": 1500, "e": 1195, "g": 1500, "i": 1520}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    fall_, copper, eve = at("when", 2) - .05, at("it", 3) - .05, at("somebody", 4) - .05
    metals = {k: at(k, 1) for k in ("strontium", "calcium", "sodium", "barium")}
    up, down, light, right, miss = at("extra", 2), at("back", 2), at("light", 2), at("right", 3), at("miss", 3)
    cuts = {"a": (0, s[0][1], {}), "b": (s[1][0], s[1][1], metals), "c": (s[2][0], fall_, dict(up=up)), "d": (fall_, s[2][1], dict(down=down, light=light)),
            "e": (s[3][0], copper, {}), "f": (copper, s[3][1], dict(right=right, miss=miss)), "g": (s[4][0], eve, dict(boom=at("deep", 4))),
            "h": (eve, s[4][1], dict(boom=at("nailed", 4))), "i": (s[5][0], s[5][1], {})}
    heard = [(.25, "firework", .9), (1.35, "firework", .7), (2.5, "firework", .9), (s[2][0], "hum", .3), (up, "swish", .5), (up + .1, "zap", .5),
             (down, "swish", .5), (light, "ding", .6), (s[3][0] + .4, "flame", .7), (copper + .2, "flame", .7), (right, "ding", .5), (miss + .3, "flame", .8),
             (at("deep", 4), "firework", 1.0), (at("nailed", 4), "firework", 1.0), (s[5][0], "crackle", .3)]
    heard += [(t, "flame", .8) for t in metals.values()] + [(t - .1, "clink", .3) for t in metals.values()]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def night(d, seed=2):
    space(d, seed, 160, back=("#05060e", "#0b1230", "#141438"))


def town(snow=True, seed=5):
    ground("#aebdd6" if snow else "#23303a", "#e6eef8" if snow else "#3a4a52", 12, 0, .5)
    r = random.Random(seed)
    walls = ("#7d5a48", "#8a7a5e", "#5a6a74", "#94624a", "#6e5a6a")
    spots = [(-1.9, .2, .95), (-.65, .7, 1.15), (.75, .4, 1.0), (1.95, .8, 1.15), (-2.7, 2.2, 1.2), (-1.3, 2.6, 1.3), (.1, 2.4, 1.2), (1.4, 2.7, 1.35), (2.9, 2.6, 1.2)]
    for i, (x, y, s) in enumerate(spots):
        house(s, (x, y, 0), (0, 0, r.uniform(-12, 12)), walls[i % 5], "#4a2a24", lit=5 if r.random() < .85 else 0, snow=snow, h=r.uniform(.7, 1.15))
    n, sn = clay("#1c3a2c", .9), snow_mat()
    for i, (x, y, h) in enumerate(((-1.3, -.1, .95), (1.4, -.1, .85), (-2.6, .9, 1.4), (2.7, .3, 1.2), (.05, 1.5, 1.4))):
        pine(h, n, at=(x, y, 0), seed=i, snow=sn if snow else None)
    lamp((-5, -5, 6), (0, 0, .5), 2.5, 150, "#8fa8ff")


def show_(d):
    night(d)
    town(False)
    burst((-.9, 3.4, 4.5), .25, d, RED, 1.35, 90, 1, 2.2)
    burst((1.05, 3.8, 5.3), 1.35, d, LIME, 1.3, 90, 2, 2.2)
    burst((-.1, 3.6, 4.2), 2.5, d, YELLOW, 1.5, 100, 3, 2.2)
    c, aim = camera((.4, -8.8, 1.3), (0, 0, 2.55), 40, 3.2, (0, 1, 2.0))
    move(c, "at", (0, (.9, -9.2, 1.2)), (d, (-.4, -8.4, 1.5)), ease="LINEAR")
    handheld(c, .025, 1)


def burner(at, c, d, t0, label, name, s=1.0):
    g = group(at)
    g.scale = (s, s, s)
    st = steel("#8d949c", .3)
    cyl(.34, .08, plain("#1f252b", .4), parent=g)
    cyl(.09, .7, st, (0, 0, .08), parent=g)
    cyl(.13, .16, brass(), (0, 0, .3), parent=g)
    cyl(.24, .1, st, (0, 0, .76), parent=g, r2=.3)
    ball(.2, clay("#e8e4da", .9), (0, 0, .87), (1, 1, .4), g, lump=.3)
    f, m = flame(1.25, (0, 0, .88), d, c, core(c), 1.5, t0, g, int(abs(at[0]) * 10))
    x = at
    lp = lamp((x[0], x[1] - .6, 1.7 * s), (x[0], x[1], 0), .3, 0, c, seen=False)
    power_key(lp, (0, 0), (max(.01, t0), 0), (t0 + .15, 75), (d, 55))
    p = group((0, -.62, 0), (-14, 0, 0), g)
    box(.98, .05, .62, plain("#ece4d2", .7), parent=p, bevel=.02)
    text(label, .34, plain("#1c1c1c", .7), (0, -.03, .4), (90, 0, 0), .003, "Anton-Regular", p)
    text(name, .13, plain("#8e1f16", .8), (0, -.03, .13), (90, 0, 0), .002, "SpaceMono-Bold", p)
    return m


def lab():
    box(18, 9, .3, wood("#241510", "#4a2f20", .35), (0, 1.5, -.3), bevel=.03)
    sky(6, (-1, "#0c1116"), (4, "#1a2830"), (12, "#0b0f14"), power=.4)
    room(.35)
    lamp((-3, -5, 6), (0, 0, .8), 1.4, 170, "#dfe8ff")


def metals(d, strontium, calcium, sodium, barium):
    """Four dishes, four metals: the camera moves along as they light."""
    lab()
    X = (-2.55, -.85, .85, 2.55)
    for x, c, t, l, n in zip(X, (RED, ORANGE, YELLOW, LIME), (strontium, calcium, sodium, barium), ("Sr", "Ca", "Na", "Ba"), ("strontium", "calcium", "sodium", "barium")):
        burner((x, 0, 0), c, d, max(.12, t), l, n, 1.25)
    c, aim = camera((-1.9, -7.6, 1.9), (-1.9, 0, 1.35), 42, 2.4, None)
    ks = [(0, -1.95), (max(.1, calcium - .3), -1.75), (calcium + .6, -.8), (sodium - .3, -.65), (sodium + .6, .8), (barium - .3, .95), (barium + .6, 1.75), (d, 1.85)]
    move(aim, "at", *((t, (x, 0, 1.35)) for t, x in ks), ease="SINE", way="EASE_IN_OUT")
    move(c, "at", *((t, (x * .92, -7.6, 1.9)) for t, x in ks), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .015, 2)


def atom(d):
    """A brass model: wire shells and ivory electrons."""
    cyl(9, .3, plain("#14181e", .25), (0, 0, -.3))
    sky(7, (-2, "#120d10"), (3, "#3a2024"), (10, "#120d10"), power=.5)
    room(.55)
    lamp((-3.5, -5, 5.5), (0, 0, 2.6), 1, 420, "#ffe2bd")
    lamp((4, -1, 3), (0, 0, 2.6), 1.6, 220, "#8fb0ff")
    g = group((0, 0, 2.55))
    r, a, b = random.Random(3), paint("#b8362a", .3), paint("#d8d2c4", .35)
    for i in range(26):
        q = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized() * r.uniform(.14, .3)
        ball(.15, a if i % 2 else b, q, parent=g)
    w = brass("#c9983f", .2)
    for R in (.8, 1.25, 1.75):
        torus(R, .018, w, (0, 0, 0), (74, 0, 0), g)
    cyl(.5, .1, w, (0, 0, -2.55), parent=g)
    cyl(.05, 1.0, w, (0, 0, -2.5), parent=g)
    return g


def spin(e, R0, d, w, ph, changes=(), glow=None):
    """An electron runs around its ring; changes = [(t0, t1, new radius)]."""
    n = int(d * 12) + 2
    for i in range(n):
        t, R = i / 12, R0
        for t0, t1, R1 in changes:
            k = min(1, max(0, (t - t0) / (t1 - t0)))
            R += (R1 - R) * k * k * (3 - 2 * k)
        a = ph + w * t
        key(e, "at", t, (R * math.cos(a), 0, 0) if False else (R * math.cos(a), R * math.sin(a) * math.cos(math.radians(74)), R * math.sin(a) * math.sin(math.radians(74))), "LINEAR")


def heat(d, up):
    g = atom(d)
    m = paint("#efe9da", .2)
    for R, ph, w in ((.8, 0, 2.4), (.8, math.pi, 2.4), (1.25, .5, 1.7), (1.25, .5 + math.pi, 1.7)):
        e = ball(.11, m, parent=g)
        spin(e, R, d, w, ph)
    hot = light_mat("#ffb14a", 1.2)
    e = ball(.15, hot, parent=g)
    spin(e, .8, d, 2.0, 1.6, ((up, up + .4, 1.25), (up + .75, up + 1.15, 1.75)))
    glow_key(hot, (0, .6), (up, .6), (up + .4, 1.3), (d, 1.8))
    for i, x in enumerate((-.55, 0, .55)):
        flame(1.0 + .25 * (i == 1), (x, -.35, 0), d, "#ff6a14", "#ffd98a", 1.4, .05 + i * .06, None, i)
    lp = lamp((0, -1, .5), (0, 0, 2), .6, 90, "#ff8a30", seen=False)
    c, aim = camera((.5, -8.6, 2.7), (0, 0, 2.25), 42, 2.8, (0, -.4, 2.5))
    move(c, "at", (0, (1.4, -8.8, 3.0)), (d, (-.4, -7.9, 2.4)), ease="LINEAR")
    handheld(c, .015, 3)


def release(d, down, light):
    g = atom(d)
    m = paint("#efe9da", .2)
    for R, ph, w in ((.8, 0, 2.4), (.8, math.pi, 2.4), (1.25, .5, 1.7), (1.25, .5 + math.pi, 1.7)):
        spin(ball(.11, m, parent=g), R, d, w, ph)
    hot = light_mat("#ffb14a", 1.6)
    e = ball(.15, hot, parent=g)
    spin(e, 1.75, d, 1.6, -2.0, ((down, max(down + .4, light), .8),))
    glow_key(hot, (0, 1.6), (down, 1.6), (light, .7), (d, .6))
    w = light_mat(LIME, 2)                                                     # the light that leaves
    for k in range(3):
        a = math.radians((28, 62, 118)[k])
        pts = []
        for i in range(60):
            u = .9 + i * .055
            v = .13 * math.sin(i * .62) * min(1, i / 8)
            pts.append((u * math.cos(a) - v * math.sin(a), -.3, u * math.sin(a) + v * math.cos(a)))
        draw(tube(pts, .03, w, parent=g), light - .05 + k * .06, light + .5 + k * .06)
    lp = lamp((0, -1.4, 2.7), (0, 0, 2.6), .5, 0, LIME, seen=False)
    power_key(lp, (0, 0), (light - .1, 0), (light + .1, 170), (d, 90))
    c, aim = camera((-.5, -7.4, 2.9), (0, 0, 2.4), 42, 2.8, (0, -.4, 2.6))
    move(c, "at", (0, (-1.1, -7.9, 2.6)), (d, (.6, -7.6, 3.0)), ease="LINEAR")
    handheld(c, .015, 4)


def hardest(d):
    lab()
    burner((0, -.2, 0), BLUE, d, .4, "BLUE", "the hard one", 1.75)
    for x, c in ((-1.9, RED), (1.9, YELLOW)):
        burner((x, 2.2, 0), c, d, -1, "Sr" if x < 0 else "Na", "strontium" if x < 0 else "sodium", 1.1)
    c, aim = camera((.4, -7.8, 1.8), (0, 0, 1.75), 42, 2.0, (0, -.4, 1.8))
    move(c, "at", (0, (.9, -8.4, 1.7)), (d, (-.3, -7.2, 1.9)), ease="SINE", way="EASE_OUT")
    handheld(c, .015, 5)


def precise(d, right, miss):
    """Copper wire in the flame, and a gauge with one narrow blue zone."""
    lab()
    cu = P.K.Mat("copper", "#c8683a", .22, 1).m
    g = group((-.95, 0, 0))
    st = steel("#8d949c", .3)
    cyl(.42, .1, plain("#1f252b", .4), parent=g)
    cyl(.11, .85, st, (0, 0, .1), parent=g)
    cyl(.3, .12, st, (0, 0, .95), parent=g, r2=.38)
    f, m = flame(1.9, (0, 0, 1.05), d, BLUE, "#8f9cff", 1.5, -1, g, 4)
    lit = m.node_tree.nodes["lit"].inputs[0]
    pale = (.62, .72, .95, 1)
    for t, c in ((0, (*rgb("#ff8a3a"), 1)), (max(.02, right - .5), (*rgb("#ff8a3a"), 1)), (right, (*rgb(BLUE), 1)), (miss + .2, (*rgb(BLUE), 1)), (miss + .9, pale), (d + 1, pale)):
        lit.default_value = c
        lit.keyframe_insert("default_value", frame=t * FPS)
    tube([(-1.5, .15, 1.6)] + [(-1.05 + .17 * math.cos(i * .7), .0 + .17 * math.sin(i * .7), 1.55 + i * .012) for i in range(46)] + [(-1.0, .1, 2.2), (-2.4, .3, 2.6)], .03, cu)
    gg = group((.92, -.2, 1.9))
    cyl(.98, .16, brass(), (0, .1, 0), (90, 0, 0), gg, bevel=.04)
    cyl(.86, .02, plain("#f1ead8", .6), (0, -.09, 0), (90, 0, 0), gg, bevel=0)

    def arc(a0, a1, c, r0=.6, r1=.78, y=-.115):
        p = [(r1 * math.sin(math.radians(a)), r1 * math.cos(math.radians(a))) for a in range(a0, a1 + 1, 4)]
        p += [(r0 * math.sin(math.radians(a)), r0 * math.cos(math.radians(a))) for a in range(a1, a0 - 1, -4)]
        slab(p, .01, plain(c, .5), (0, y, 0), (90, 0, 0), gg)
    arc(-116, -8, "#e07a2e")
    arc(-8, 12, "#1f3fd8")
    arc(12, 116, "#b9c6dc")
    text("°C", .24, plain("#1c1c1c", .7), (0, -.11, -.42), (90, 0, 0), .003, "Anton-Regular", gg)
    h = group((0, -.14, 0), parent=gg)
    box(.05, .02, .82, plain("#1c1c1c", .4), (0, 0, -.12), parent=h, bevel=0)
    cyl(.08, .05, brass(), (0, -.12, 0), (90, 0, 0), gg)
    tube([(1.0, -.1, .95), (1.0, -.1, 0)], .05, st, smooth=False)
    cyl(.35, .06, st, (1.0, -.1, 0))
    move(h, "rot", (0, (0, -95, 0)), (max(.05, right - .1), (0, 0, 0)), (right + .2, (0, 3, 0)), (miss, (0, 0, 0)), (miss + .8, (0, 62, 0)), (d + .5, (0, 70, 0)), ease="SINE", way="EASE_IN_OUT")
    lp = lamp((-.9, -1.2, 2.2), (-.6, 0, 1), .4, 0, BLUE, seen=False)
    power_key(lp, (0, 0), (right - .1, 0), (right + .1, 120), (miss + .2, 120), (miss + .8, 20), (d, 20))
    lamp((3, -5, 4), (1, 0, 1.9), .8, 150, "#fff0dc")
    c, aim = camera((.2, -8.2, 2.1), (.05, 0, 1.75), 42, 3.2, (.2, -.3, 1.9))
    move(c, "at", (0, (-.9, -8.4, 2.0)), (d, (.8, -7.9, 2.2)), ease="LINEAR")
    handheld(c, .012, 6)


def midnight(d, boom):
    night(d, 8)
    town()
    g, a, b = clock(.62, (0, -.9, 2.15), rim=brass())
    cyl(.05, 1.6, steel(), (0, -.85, 0), bevel=0)
    board("DEC 31", (0, -.95, 1.02), w=1.2, h=.4, size=.3, posts=False, high=0)
    move(a, "rot", (0, (0, 342, 0)), (max(.1, boom - .1), (0, 360, 0)), (d + 1, (0, 363, 0)), ease="LINEAR")
    move(b, "rot", (0, (0, 358.5, 0)), (max(.1, boom - .1), (0, 360, 0)), ease="LINEAR")
    burst((-.1, 3.6, 5.0), max(.4, boom), d, BLUE, 1.9, 150, 4, 2.2)
    burst((1.4, 5.2, 4.2), max(.4, boom) + .45, d, BLUE, 1.2, 80, 5, 2.2)
    lamp((-1.5, -5, 3), (0, -.9, 1.8), .5, 70, "#ffe2bd")
    flurry(60, 3, d, .02, (3.5, 3, 6), .5, (0, -1, 2.6), light_mat("#dfe8ff", .8))
    c, aim = camera((.4, -8.8, 1.6), (0, 0, 2.65), 40, 3, (0, -.9, 2.1))
    move(c, "at", (0, (.8, -8.0, 1.8)), (d, (-.3, -9.2, 1.5)), ease="LINEAR")
    handheld(c, .02, 7)


def nailed(d, boom):
    """Somebody down there is proud of it."""
    night(d, 9)
    town()
    p, a, b = figure(.95, (-.05, -2.2, 0), (0, 0, 180), coat="#3f6f8a", hood=False)
    for x, s in ((a, -1), (b, 1)):
        move(x, "rot", (0, (0, s * 28, 0)), (max(.05, boom - .05), (0, s * 28, 0)), (boom + .3, (0, s * 150, 0)), (d + .5, (0, s * 142, 0)), ease="SINE", way="EASE_OUT")
    burst((-1.0, 3.6, 4.7), .05, d, BLUE, 1.2, 90, 6, 2.2, rise=False)
    burst((.35, 3.4, 5.1), max(.3, boom), d, BLUE, 2.0, 170, 7, 2.2)
    lamp((-2.5, -6, 3), (0, -2.2, 1), .5, 60, "#ffe2bd")
    flurry(60, 4, d, .02, (3.5, 3, 6), .5, (0, -1, 2.6), light_mat("#dfe8ff", .8))
    c, aim = camera((-.4, -9.4, 1.3), (0, 0, 2.75), 40, 3, (0, -1.6, 1.8))
    move(c, "at", (0, (-.8, -9.6, 1.2)), (d, (.4, -9.0, 1.5)), ease="LINEAR")
    handheld(c, .02, 8)


def ask(d):
    lab()
    card("WHAT GLOWS?", ["glow sticks?", "matches?", "neon signs?"], (.05, -1.2, .5), (62, 0, 2), 3.2, 2.45)
    for x, c, l, n in ((-1.45, LIME, "Ba", "barium"), (0, BLUE, "Cu", "copper"), (1.45, RED, "Sr", "strontium")):
        burner((x, 1.5, .9), c, d, -1, l, n, 1.05)
    box(5, 1.4, .9, wood("#2a1a12", "#54382a", .5), (0, 1.5, 0), bevel=.04)
    lamp((-2, -6, 4), (0, -1.2, 1.2), 1.2, 240, "#fff0dc")
    c, aim = camera((0, -8.6, 2.6), (0, 0, 1.55), 42, 3, (0, -1.2, 1.3), up=.03)
    move(c, "at", (0, (-.8, -8.8, 2.8)), (d, (.6, -8.3, 2.4)), ease="SINE", way="EASE_OUT")
    handheld(c, .015, 9)


SETS = {"a": show_, "b": metals, "c": heat, "d": release, "e": hardest, "f": precise, "g": midnight, "h": nailed, "i": ask}
