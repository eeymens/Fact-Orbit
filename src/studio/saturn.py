"""027: Saturn is losing its rings."""
from . import props3d as P
from .props3d import *          # noqa: F403

CAPTION = {"f": 1340, "g": 1270, "j": 1560}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    dust, pool, maybe, dino = at("some", 1) - .05, at("it", 2) - .05, at("maybe", 3) - .05, at("when", 4) - .05
    cuts = {"a": (0, s[0][1], {}), "b": (s[1][0], dust, dict(near=at("chunks", 1))), "c": (dust, s[1][1], dict(big=at("some", 1, 1))),
            "d": (s[2][0], pool, dict(rain=at("pulls", 2))), "e": (pool, s[2][1], dict(half=at("half", 2))), "f": (s[3][0], maybe, dict(n=at("300", 3))),
            "g": (maybe, s[3][1], dict(n=at("less", 3))), "h": (s[4][0], dino, dict(new=at("new", 4))), "i": (dino, s[4][1], {}), "j": (s[5][0], s[5][1], {})}
    heard = [(0, "deep", .8), (.7, "sugar", .4), (s[1][0], "deep", .4), (at("chunks", 1), "ice", .7), (dust, "sugar", .35), (at("some", 1, 1), "thud", .8),
             (s[2][0], "deep", .4), (at("pulls", 2), "rain", .9), (pool, "rain", .7), (pool + .3, "bubbles", .5), (pool + 1.6, "bubbles", .5), (at("half", 2), "ding", .5),
             (s[3][0] + .1, "clunk", .5), (s[3][0] + .5, "sugar", .5), (at("300", 3), "clunk", .5), (maybe + .1, "clunk", .5), (at("less", 3), "clunk", .4),
             (at("new", 4), "ding", .5), (dino + .3, "boom", .5), (dino + 1.3, "boom", .4), (s[5][0], "deep", .4)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def sun(p=950):
    lamp((-5.5, -5, 5), (0, 0, 2.6), .7, p, "#fff0dc")
    lamp((5, 1, 1), (0, 0, 2.6), 1.6, p * .16, "#7f8fff")


def losing(d):
    space(d, 1)
    s = group((0, .3, 2.8), (20, -20, 0))
    P.saturn_model(1.15, s)
    m, r = ice("#e6d3a8"), random.Random(4)
    a = ball(.05, m, (0, 0, -60), lump=.5, seed=2)
    for i in range(130):                                             # crumbs leave the rings
        w, q = r.random() * math.tau, r.uniform(1.45, 2.6)
        p = Vector((q * math.cos(w), q * math.sin(w), 0))
        t = r.random() * d * .9 - .4
        o = copy(a, p, scale=r.uniform(.5, 1.9), parent=s)
        v = Vector((r.uniform(-.3, .3), r.uniform(-.8, .1), -r.uniform(.6, 1.6)))
        move(o, "at", (0, p), (max(.01, t), p), (d + .4, p + v * (d + .4 - max(0, t)) * .8), ease="SINE", way="EASE_IN")
    move(s, "rot", (0, (20, -22, 0)), (d, (16, -16, 0)), ease="LINEAR")
    sun()
    c, aim = camera((.4, -10.0, 3.0), (0, 0, 2.5), 40, 3, (0, -.8, 2.8))
    move(c, "at", (0, (1.0, -10.8, 3.3)), (d, (-.3, -9.0, 2.8)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .02, 1)


def rocks(n, seed, lo, hi, m, y=(-1, 7), drift=.25, d=5, x=4, z=(1.6, 3.6)):
    r = random.Random(seed)
    bs = [ball(1, m, (0, 0, -60), lump=.38, seed=i + 3) for i in range(4)]
    for i in range(n):
        s = lo + (hi - lo) * r.random() ** 4
        p = (r.uniform(-x, x), r.uniform(*y), r.uniform(*z))
        o = copy(bs[i % 4], p, scale=s)
        e = [r.random() * 360 for _ in range(3)]
        move(o, "at", (0, p), (d, (p[0] + drift * d, p[1], p[2])), ease="LINEAR")
        move(o, "rot", (0, e), (d, (e[0] + r.uniform(-60, 60), e[1] + r.uniform(-60, 60), e[2])), ease="LINEAR")


def chunks(d, near):
    """From far away a solid band. From close by, a crowd of ice."""
    space(d, 3, 200)
    m = ice("#dbe6ef")
    m2 = ice("#d9c39a")
    rocks(110, 2, .05, .42, m, d=d, z=(1.2, 3.9))
    rocks(110, 7, .04, .3, m2, d=d, z=(1.2, 3.9))
    P.saturn_model(4.2, rings=False, at=(3.4, 15, 6.6))
    sun(1100)
    c, aim = camera((0, -3, 6), (0, 0, 2.5), 34, 2.4, None)
    move(c, "at", (0, (0, -10.5, 3.3)), (near, (.1, -7.2, 3.2)), (d, (.2, -6.4, 2.7)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .02, 2)


def sizes(d, big):
    """A pinch of dust, then a boulder."""
    space(d, 5, 240)
    m = ice("#dbe6ef")
    r = random.Random(2)
    a = ball(.018, light_mat("#f3e6c4", 1.6), (0, 0, -60))
    for i in range(420):
        w, q = r.random() * math.tau, r.random() ** .6 * 1.1
        p = (-.95 + q * math.cos(w), -.6 + r.uniform(-.5, .5), 3.75 + .6 * q * math.sin(w))
        o = copy(a, p, scale=.5 + r.random())
        move(o, "at", (0, p), (d, (p[0] + .3, p[1], p[2] + r.uniform(-.1, .1))), ease="LINEAR")
    board("DUST", (-1.1, -.8, 2.45), w=1.2, h=.48, size=.36, posts=False, high=0)
    b = ball(1.3, m, (0, 0, 0), lump=.42, seed=11)
    move(b, "at", (0, (3.6, .4, 5.6)), (max(.05, big - .4), (3.6, .4, 5.6)), (big + .25, (.75, .2, 1.95)), (d, (.65, .2, 1.95)), ease="SINE", way="EASE_OUT")
    move(b, "rot", (0, (0, 0, 0)), (d, (20, 50, 10)), ease="LINEAR")
    p, x, y = figure(.42, (0, 0, 0), (0, 0, 10), coat="#d8402f")
    move(p, "at", (0, (3.6, .4, 7)), (max(.05, big - .4), (3.6, .4, 7)), (big + .25, (.72, .15, 3.02)), (d, (.62, .15, 3.02)), ease="SINE", way="EASE_OUT")
    q = board("BOULDER", (.75, -1.7, .05), w=1.75, h=.5, size=.37, posts=False, high=0)
    move(q, "scale", (0, (.001,) * 3), (big + .1, (.001,) * 3), (big + .4, (1, 1, 1)), ease="CUBIC", way="EASE_OUT")
    sun(1000)
    c, aim = camera((.2, -9.2, 2.6), (0, 0, 2.45), 40, 3, (0, -.5, 2.8))
    move(c, "at", (0, (-.7, -9.4, 2.8)), (d, (.7, -8.9, 2.4)), ease="LINEAR")
    handheld(c, .02, 3)


def ringrain(d, rain):
    space(d, 7, 240)
    s = group((0, 1.6, .55), (10, 0, 0))
    P.saturn_model(2.35, s)
    m, r = light_mat("#bfe2ff", 2.0), random.Random(3)
    a = cyl(.012, .34, m, (0, 0, -60), bevel=0, n=6)
    b = ball(.045, m, (0, 0, -60), (1, 1, 1.4))
    for i in range(170):                                             # it rains from the rings onto the cloud tops
        w = math.radians(r.uniform(200, 340))
        p = Vector((3.2 * math.cos(w), 3.2 * math.sin(w), .02))
        th = r.choice((-1, 1)) * r.uniform(.45, .95)
        e = Vector((2.35 * math.cos(th) * math.cos(w), 2.35 * math.cos(th) * math.sin(w), 2.16 * math.sin(th)))
        t = rain + r.random() * max(.3, d - rain)
        o = copy(b if i % 3 else a, p, parent=s)
        for j in range(7):
            k = j / 6
            q = p.lerp(e, k)
            q += q.normalized() * .5 * math.sin(math.pi * k)
            key(o, "at", t + k * .8, q, "LINEAR")
        show(o, t, min(d + 1, t + .8))
    sun(1100)
    c, aim = camera((.2, -9.4, 3.2), (0, 0, 2.2), 40, 3.4, (0, -.8, 1.8))
    move(c, "at", (0, (-.8, -9.8, 3.6)), (d, (.7, -8.8, 3.0)), ease="LINEAR")
    handheld(c, .02, 4)


def filling(d, half):
    """A swimming pool on a table, filled by ring rain, against the clock."""
    table("#5a6f78", "#8aa0a6", ("#0f1c30", "#2c4a78"))
    t_ = plain("#dfe9ec", .3)
    g = group((0, -.35, 0), (0, 0, 0))
    for x in (-1.75, 1.75):
        box(.25, 3.0, .62, t_, (x, 0, 0), parent=g, bevel=.03)
    for y in (-1.5, 1.5):
        box(3.75, .25, .62, t_, (0, y, 0), parent=g, bevel=.03)
    box(3.4, 2.9, .04, plain("#2f9fc0", .4), (0, 0, .01), parent=g, bevel=0)
    for i in range(5):
        box(.05, 2.7, .012, plain("#123a5c", .5), (-1.2 + i * .6, 0, .052), parent=g, bevel=0)
    w = K.Mat("water", "#2fa8d0", .04, transmission_weight=.0, coat_weight=1)
    w.set("Alpha", .55)
    w.bump(w.noise(3, 3, .5), .5, .04)
    q = box(3.36, 2.86, .5, w.m, (0, 0, .05), parent=g, bevel=0)
    q.visible_shadow = False
    move(q, "scale", (0, (1, 1, .08)), (half, (1, 1, .85)), (half + .3, (1, 1, 1)), ease="LINEAR")
    for i in range(4):
        for j, y in enumerate((-1.62,)):
            box(.42, .34, .3, plain(("#c4281c", "#e6b02a", "#2f7a3a", "#2f5fa8")[i], .5), (-.9 + i * .6, y - .02, .4), (0, 0, 0), g, .03)
    m, r = light_mat("#bfe2ff", 1.6), random.Random(5)
    a = cyl(.012, .3, m, (0, 0, -60), bevel=0, n=6)
    for i in range(110):
        x, y, t = r.uniform(-1.5, 1.5), r.uniform(-1.6, .9), r.random() * (half + .1) - .3
        k = 0
        while t < half + .1 and k < 6:
            if t + .45 > 0:
                o = copy(a, (x, y, 6))
                move(o, "at", (max(0, t), (x, y, 6 - 5.6 * max(0, -t) / .45)), (t + .45, (x, y, .3)), ease="LINEAR")
                show(o, max(0, t), t + .45)
            t, k = t + .9, k + 1
    s = group((-.6, 3.6, 5.2), (18, -16, 0))
    P.saturn_model(.6, s)
    tube([(-.6, 3.6, 5.7), (-.6, 3.6, 10)], .01, steel("#c9ced4"), smooth=False)
    h = group((1.05, 1.75, 0))
    cyl(.06, 1.3, steel(), parent=h)
    c_, l_, s_ = clock(.78, (0, 0, 2.0), parent=h, rim=brass())
    s_.scale = (.001,) * 3
    slab([(0, 0)] + [(.62 * math.sin(math.radians(v)), .62 * math.cos(math.radians(v))) for v in range(0, 181, 9)], .006, plain("#e6b7a0", .7), (0, -.125, 0), (90, 0, 0), c_)
    move(l_, "rot", (0, (0, 0, 0)), (half + .2, (0, 180, 0)), (d + 1, (0, 180, 0)), ease="LINEAR")
    lamp((-4, -4.5, 6), (0, 0, .8), 1.0, 620, "#fff0dc")
    lamp((4, -2, 4), (0, 0, .8), 1.6, 220, "#8fb0ff")
    c, aim = camera((.3, -8.4, 4.2), (.05, 0, 1.6), 40, 3, (.2, .2, 1.2))
    move(c, "at", (0, (-.7, -8.8, 3.8)), (d, (.7, -8.2, 4.4)), ease="LINEAR")
    handheld(c, .012, 5)


def hourglass(d, start, end, s=1.0, at=(0, 0, 0)):
    """Runs from `start` to `end` (share of sand left on top)."""
    g = group(at)
    g.scale = (s, s, s)
    b, sand = brass(), K.Mat("sand", "#dcbf86", .9)
    sand.bump(sand.noise(30, 2, .7), .4, .01)
    w = wood("#4a2614", "#8a5230", .35)
    for z in (0, 3.3):
        cyl(1.05, .18, w, (0, 0, z), parent=g, bevel=.05)
    for i in range(3):
        a = i / 3 * math.tau + .5
        cyl(.05, 3.2, b, (.92 * math.cos(a), .92 * math.sin(a), .15), parent=g)
    prof = [(.0001, .2), (.55, .2), (.72, .4), (.76, .75), (.62, 1.2), (.3, 1.55), (.09, 1.74), (.3, 1.93), (.62, 2.28), (.76, 2.73), (.72, 3.08), (.55, 3.28)]
    o = lathe(prof, glass((.96, .98, 1), .8), parent=g)
    o.visible_shadow = False
    top = lathe([(.0001, 1.78), (.06, 1.78), (.27, 1.96), (.58, 2.31), (.7, 2.68), (.0001, 2.62)], sand.m, parent=g)
    bot = lathe([(.0001, .24), (.52, .24), (.68, .42), (.7, .6), (.0001, 1.15)], sand.m, parent=g)
    for q, z0, f0, f1 in ((top, 1.78, start, end), (bot, .24, 1 - start, 1 - end)):
        for t, v in ((0, f0), (d, f1)):
            v = max(.03, v) ** .5
            q.scale = (min(1, v ** .8), min(1, v ** .8), v)
            q.location = (0, 0, z0 * (1 - v))
            q.keyframe_insert("scale", frame=t * FPS)
            q.keyframe_insert("location", frame=t * FPS)
    cyl(.022, 1.5, sand.m, (0, 0, .3), parent=g, bevel=0)
    return g


def shelf():
    table(back=("#141c30", "#3a466e"))
    lamp((-4, -4.5, 6), (0, 0, 2), .9, 680, "#ffe2bd")
    lamp((4, -1, 4), (0, 0, 2), 1.5, 260, "#8fa6ff")
    lamp((0, 4, 5), (0, 0, 2), 1.2, 260, "#bcc6ff")


def countdown(d, n):
    shelf()
    hourglass(d, .95, .5, 1.05, (0, .1, 0))
    s = group((0, .1, 4.35), (16, -18, 0))
    P.saturn_model(.42, s)
    b = board(["300 MILLION", "YEARS LEFT"], (0, -1.7, .02), w=2.7, h=.95, size=.4, posts=False, high=0)
    move(b, "at", (0, (0, -4.5, -1.6)), (max(.02, n - .3), (0, -4.5, -1.6)), (n + .15, (0, -1.7, .02)), ease="CUBIC", way="EASE_OUT")
    c, aim = camera((.3, -9.0, 2.8), (0, 0, 2.15), 42, 2.8, (0, -.6, 2))
    move(c, "at", (0, (-.8, -9.2, 3.0)), (d, (.7, -8.6, 2.6)), ease="LINEAR")
    handheld(c, .012, 6)


def sooner(d, n):
    shelf()
    hourglass(d, .4, .08, 1.05, (0, .1, 0))
    s = group((0, .1, 4.35), (16, -18, 0))
    P.saturn_model(.42, s)
    b = group((0, -1.7, .5), (0, 0, 0))
    board(["300 MILLION", "YEARS LEFT"], (0, 0, -.48), w=2.7, h=.95, size=.4, posts=False, high=0, parent=b)
    k = group((0, 0, 0), (180, 0, 0), b)
    board(["MAYBE LESS", "THAN 100"], (0, 0, -.48), w=2.7, h=.95, size=.4, posts=False, high=0, parent=k, ink="#a8261c").location.y = -.09
    move(b, "rot", (0, (0, 0, 0)), (max(.02, n - .3), (0, 0, 0)), (n + .15, (180, 0, 0)), (n + .28, (172, 0, 0)), (n + .4, (180, 0, 0)), ease="SINE", way="EASE_IN_OUT")
    c, aim = camera((-.3, -7.8, 2.5), (0, 0, 1.75), 42, 2.8, (0, -1.5, 1))
    move(c, "at", (0, (.5, -8.2, 2.7)), (d, (-.4, -7.4, 2.3)), ease="LINEAR")
    handheld(c, .012, 7)


def brandnew(d, new):
    """The price tag is still on."""
    space(d, 9)
    s = group((0, .3, 2.8), (22, -14, 0))
    P.saturn_model(1.1, s)
    t = group((1.05, -1.9, 2.55), (0, 10, 0))
    tube([(-.05, .3, .35), (-.02, .1, .15), (0, 0, 0)], .012, plain("#e9e2d0", .8), parent=t)
    g = group((0, 0, 0), parent=t)
    slab([(-.45, -1.25), (.45, -1.25), (.45, -.25), (.2, 0), (-.2, 0), (-.45, -.25)], .03, paper("#f4e7c4"), (0, 0, 0), (90, 0, 0), g)
    torus(.06, .02, brass(), (0, -.02, -.16), (90, 0, 0), g)
    text("NEW?", .42, plain("#a8261c", .7), (0, -.02, -.72), (90, 0, 0), .003, "Anton-Regular", g)
    lamp((-1.5, -7, 3.5), (1.05, -1.9, 1.9), .7, 130, "#fff0dc")
    ks = [(0, (0, 0, 0))] + [(new + i * .3, (0, (-1) ** i * 22 * .7 ** i, 0)) for i in range(6)]
    move(t, "rot", *[(q, (0, v[1] + 6, 0)) for q, v in ks], ease="SINE", way="EASE_IN_OUT")
    sun(1050)
    c, aim = camera((.2, -9.6, 3.0), (.1, 0, 2.5), 42, 3, (.4, -.9, 2.4))
    move(c, "at", (0, (-.6, -9.9, 3.2)), (d, (.7, -9.0, 2.8)), ease="LINEAR")
    handheld(c, .02, 8)


def dinosaur(s=1.0, at=(0, 0, 0), rot=(0, 0, 0)):
    """A small early dinosaur on two legs, facing +x and looking up."""
    g = group(at, rot)
    g.scale = (s, s, s)
    m = K.Mat("dino", "#5f7d3a", .6)
    m.color(m.ramp(m.noise(2.2, 4), (.3, "#46632c"), (.7, "#8fa34e"))).bump(m.noise(14, 3, .6), .35, .02)
    p = chain([(-2.5, 0, 1.75, .05), (-2.0, 0, 1.5, .1), (-1.4, 0, 1.3, .18), (-.8, 0, 1.24, .28), (-.2, 0, 1.25, .4), (.3, 0, 1.36, .36), (.62, 0, 1.62, .23),
               (.8, 0, 1.98, .17), (.95, 0, 2.32, .17), (1.08, 0, 2.5, .2)], 5)
    p += chain([(1.08, 0, 2.52, .2), (1.3, 0, 2.56, .16), (1.55, 0, 2.54, .1)], 4)
    for y in (-1, 1):
        p += chain([(-.1, y * .24, 1.1, .26), (.14, y * .3, .8, .17), (.0, y * .3, .5, .1), (-.06, y * .3, .22, .08), (.06, y * .3, .07, .09), (.28, y * .3, .05, .07)], 5)
        p += chain([(.46, y * .22, 1.3, .1), (.66, y * .27, 1.12, .07), (.84, y * .25, 1.06, .05)], 4)
    blob(p, m.m, .045, parent=g)
    for y in (-1, 1):
        ball(.075, plain("#d9a21f", .1), (1.1, y * .155, 2.6), (1, .6, 1), g)
        ball(.045, plain("#0a0a0a", .05), (1.13, y * .19, 2.61), (1, .5, 1), g)
    return g


def dinosaurs(d):
    """They looked up at a Saturn with nothing around it."""
    ground("#6a4a2c", "#a87d48", 12, 0, .8)
    sky(15, (-1, "#f0a565"), (3, "#a8607a"), (7, "#3a2f62"), (15, "#0c0d26"), power=.55)
    r = random.Random(3)
    st = ball(.03, light_mat("#ffffff", 4), (0, 0, -60))
    for i in range(110):
        copy(st, (r.uniform(-9, 9), 14, r.uniform(4.5, 14)), scale=.4 + r.random())
    g = P.saturn_model(1.05, rings=False, at=(1.55, 9, 7.2))[0]
    sp = plain("#3f6a34", .7)
    for i, (x, y, h) in enumerate(((-2.4, 1.8, 2.2), (2.7, 2.4, 2.7), (3.6, 1.2, 1.7))):             # tree ferns
        tube([(x, y, 0), (x + .1, y, h)], .11, wood("#2a1a10", "#5a3b22", .9))
        for j in range(11):
            a = j / 11 * math.tau
            tube([(x + .1, y, h), (x + .1 + .6 * math.cos(a), y + .6 * math.sin(a), h + .4), (x + .1 + 1.2 * math.cos(a), y + 1.2 * math.sin(a), h - .1)], .045, sp)
    a = dinosaur(1.05, (-.35, -.2, 0), (0, 0, -24))
    b = dinosaur(.5, (-1.2, -1.6, 0), (0, 0, -14))
    for o, k, t0 in ((a, 1, .3), (b, .6, .7)):
        z = o.location.copy()
        for i in range(int(d * 2.4) + 2):
            key(o, "at", i / 2.4, (z.x + i * .05 * k, z.y, .05 * k * (i % 2)), "SINE", "EASE_IN_OUT")
    lamp((-6, 2, 3), (0, 0, 1.2), .9, 900, "#ffa565")
    lamp((3, -7, 5), (0, 0, 1.2), 2.2, 420, "#cfc6ff")
    lamp((-3, 0, 9), (1.55, 9, 7.2), .8, 1500, "#ffe6c0")
    world(.2, (.8, .75, 1))
    c, aim = camera((.3, -9.6, 1.4), (0, 0, 2.35), 38, 3, (0, -.4, 1.8))
    move(c, "at", (0, (-.8, -9.8, 1.2)), (d, (.7, -9.2, 1.7)), ease="LINEAR")
    handheld(c, .02, 9)


def ask(d):
    table(back=("#0c1220", "#2a3050"))
    card("NEXT STORY?", ["Jupiter's storm?", "Pluto's heart?", "dark matter?"], (.05, -.95, .02), (0, 0, 3), 3.4, 2.55)
    s = group((.1, 1.6, 1.05), (20, -18, 0))
    P.saturn_model(.52, s)
    cyl(.035, 1.0, brass(), (.1, 1.6, 0))
    cyl(.35, .07, brass(), (.1, 1.6, 0))
    move(s, "rot", (0, (20, -20, 0)), (d, (16, -14, 0)), ease="LINEAR")
    lamp((-4, -3, 6), (0, 0, .5), .9, 620, "#ffe2bd")
    lamp((4, 1, 4), (0, 0, .5), 1.4, 240, "#8fa6ff")
    c, aim = camera((-.3, -6.8, 5.4), (0, .15, .45), 42, 3.2, (0, -.9, 0), up=.04)
    move(c, "at", (0, (-.8, -7.0, 5.6)), (d, (.6, -6.5, 5.2)), ease="SINE", way="EASE_OUT")
    handheld(c, .012, 10)


SETS = {"a": losing, "b": chunks, "c": sizes, "d": ringrain, "e": filling, "f": countdown, "g": sooner, "h": brandnew, "i": dinosaurs, "j": ask}
