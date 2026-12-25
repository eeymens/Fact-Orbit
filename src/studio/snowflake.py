"""025: why every snowflake has six sides."""
from . import props3d as P
from .props3d import *          # noqa: F403

CAPTION = {"i": 1530, "j": 1560}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    when, copyy, temp, trip, so = at("when", 1) - .05, at("the", 1) - .05, at("every", 2) - .05, s[4][0], at("so", 4) - .05
    cuts = {"a": (0, s[0][1], dict(six=at("six", 0))), "b": (s[1][0], when, {}), "c": (when, copyy, dict(lock=at("lock", 1))), "d": (copyy, s[1][1], dict(see=at("see", 1))),
            "e": (s[2][0], temp, {}), "f": (temp, s[2][1], dict(t=at("temperature", 2), m=at("moisture", 2))), "g": (s[3][0], s[3][1], dict(same=at("same", 3))),
            "h": (trip, so, {}), "i": (so, s[4][1], dict(twin=at("twin", 4))), "j": (s[5][0], s[5][1], {})}
    heard = [(0, "wind", .6), (when + .2, "swish", .4), (at("lock", 1), "clink", .6), (copyy, "wind", .3), (at("see", 1), "ding", .4), (s[2][0], "wind", .9),
             (at("temperature", 2), "creak", .4), (at("moisture", 2), "bubbles", .4), (s[3][0], "wind", .6), (at("same", 3), "ding", .4), (trip, "wind", .8), (so, "paper", .3),
             (at("twin", 4), "clunk", .4), (s[5][0], "wind", .5)]
    heard += [(.35 + i * .33, "glass", .3) for i in range(6)] + [(copyy + .2 + i * .3, "glass", .18) for i in range(7)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def velvet(back=("#0a1020", "#24406e")):
    m = K.Mat("velvet", "#101c3c", .95, sheen_weight=.6)
    m.bump(m.noise(1.1, 3), .5, .15)
    cyl(9, .4, m.m, (0, 1, -.4), bevel=.05)
    sky(7, (-1, back[0]), (4, back[1]), (12, back[0]), power=.5)
    room(.7, "#ffe2c0", "#8fb8ff")
    lamp((-3.5, -4.5, 5.5), (0, 0, 2.2), .8, 460, "#ffe9cf")
    lamp((4, -1, 3.5), (0, 0, 2.2), 1.4, 420, "#7fb0ff")
    lamp((0, 4, 5), (0, 0, 2.4), 1.2, 380, "#bcd6ff")


def count(d, six):
    velvet()
    g = P.flake(1.35, 4, at=(0, 0, 2.7), th=.1)
    g.rotation_euler[1] = math.radians(0)
    r = group((0, 0, 2.7))
    g.parent, g.location = r, (0, 0, 0)
    move(r, "rot", (0, (0, 0, 24)), (d, (0, 0, -10)), ease="SINE", way="EASE_OUT")
    k = paint("#d8402f", .35)
    for i in range(6):
        a = math.radians(90 - i * 60 - 30 + 30)
        p = Vector((1.68 * math.cos(math.radians(60 - i * 60)), -.12, 1.68 * math.sin(math.radians(60 - i * 60))))
        q = group(p, parent=r)
        cyl(.2, .06, k, (0, .03, 0), (90, 0, 0), q)
        text(str(i + 1), .28, plain("#fff6e6", .6), (0, -.045, 0), (90, 0, 0), .004, "Anton-Regular", q)
        t = .35 + i * .33
        move(q, "scale", (0, (.001,) * 3), (t, (.001,) * 3), (t + .16, (1.15,) * 3), (t + .28, (1, 1, 1)), (six, (1, 1, 1)), (six + .15, (1.35,) * 3), (six + .45, (1, 1, 1)), ease="SINE", way="EASE_OUT")
    c, aim = camera((.3, -8.6, 2.6), (0, 0, 2.35), 42, 2.8, (0, -.1, 2.7))
    move(c, "at", (0, (.9, -9.0, 2.9)), (d, (-.3, -8.0, 2.5)), ease="LINEAR")
    handheld(c, .012, 1)


def ornament(d):
    """Not decoration: a glass-shop window of flakes on strings."""
    velvet(("#1a1210", "#5a3226"))
    for i, (x, y, z, R, s) in enumerate(((0, -.6, 2.6, 1.0, 7), (-1.45, .6, 3.6, .62, 2), (1.45, .4, 3.7, .7, 9), (-1.3, 1.2, 1.5, .5, 5), (1.35, 1.0, 1.6, .55, 12))):
        g = P.flake(R, s, at=(0, 0, 0), th=.07)
        q = group((x, y, z))
        g.parent = q
        tube([(0, 0, R), (0, 0, 9)], .008, steel("#c9ced4"), parent=q, smooth=False)
        move(q, "rot", (0, (0, 0, -25 + i * 9)), (d, (0, 0, 20 + i * 9)), ease="LINEAR")
    c, aim = camera((.2, -8.2, 2.4), (0, 0, 2.4), 42, 2.0, (0, -.6, 2.6))
    move(c, "at", (0, (-.5, -8.4, 2.6)), (d, (.4, -7.8, 2.4)), ease="LINEAR")
    handheld(c, .012, 2)


def water(parent, s=1.0):
    """One molecule: red oxygen, two white hydrogens."""
    g = group(parent=parent)
    g.scale = (s, s, s)
    ball(.34, paint("#c4281c", .22), parent=g)
    for a in (-52, 52):
        v = Vector((math.sin(math.radians(a)), 0, math.cos(math.radians(a))))
        ball(.21, paint("#f1ede2", .25), v * .42, parent=g)
    return g


def ring(d, lock):
    """Six loose molecules lock into a ring."""
    velvet()
    r = random.Random(3)
    root = group((0, 0, 2.6))
    move(root, "rot", (0, (0, 0, 0)), (lock, (0, 0, 0)), (d, (0, 0, 16)), ease="SINE", way="EASE_IN_OUT")
    st = steel("#c9d3dc", .2)
    for i in range(6):
        a = math.radians(i * 60 + 30)
        p = Vector((1.25 * math.cos(a), 0, 1.25 * math.sin(a)))
        g = water(root, 1.05)
        e = (0, 90 - math.degrees(a) + 60, 0)
        ks, rs = [], []
        for j in range(int(lock * 4) + 1):
            t = j / 4
            k = max(0, 1 - t / max(.3, lock)) ** 1.2
            ks.append((t, p * (1 + .55 * k) + Vector((r.uniform(-.4, .4), r.uniform(-.5, .5), r.uniform(-.4, .4))) * k))
            rs.append((t, (r.uniform(-60, 60) * k, e[1] + r.uniform(-90, 90) * k, r.uniform(-60, 60) * k)))
        ks.append((lock + .05, p))
        rs.append((lock + .05, e))
        move(g, "at", *ks, ease="SINE", way="EASE_IN_OUT")
        move(g, "rot", *rs, ease="SINE", way="EASE_IN_OUT")
        b = math.radians(i * 60 + 90)
        q = Vector((1.25 * math.cos(b), 0, 1.25 * math.sin(b)))
        o = tube([p, q], .05, st, parent=root, smooth=False)
        draw(o, lock, lock + .25)
    lp = lamp((0, -1.5, 2.6), (0, 0, 2.6), .6, 0, "#bfe0ff", seen=False)
    power_key(lp, (0, 0), (lock, 0), (lock + .1, 130), (d, 40))
    c, aim = camera((.4, -8.2, 2.9), (0, 0, 2.35), 42, 2.6, (0, -.5, 2.6))
    move(c, "at", (0, (1.1, -8.6, 3.2)), (d, (-.4, -7.6, 2.6)), ease="LINEAR")
    handheld(c, .012, 3)


def lattice(d, see):
    """The ring copies itself until there is a crystal."""
    velvet()
    root = group((0, 0, 2.6))
    m = ice("#a9d2f2")
    cell = join([tube([(.3 * math.cos(math.radians(a)), .3 * math.sin(math.radians(a)), 0), (.3 * math.cos(math.radians(a + 60)), .3 * math.sin(math.radians(a + 60)), 0)], .034, m, smooth=False) for a in range(30, 390, 60)]
                + [ball(.062, paint("#c4281c", .25), (.3 * math.cos(math.radians(a)), .3 * math.sin(math.radians(a)), 0)) for a in range(30, 390, 60)])
    cell.location = (0, 0, -40)
    w = .3 * math.sqrt(3)
    for q in range(-4, 5):
        for r_ in range(-4, 5):
            n = max(abs(q), abs(r_), abs(q + r_))
            if n > 4 or (n == 4 and (q == 0 or r_ == 0 or q + r_ == 0) is False):
                continue
            x, y = w * (q + r_ / 2), .45 * r_
            t = .05 + n * (see * .2) + .04 * ((q * 3 + r_ * 5) % 7)
            o = copy(cell, (x, 0, y), (90, 0, 0), parent=root)
            if n:
                move(o, "scale", (0, (.001,) * 3), (t, (.001,) * 3), (t + .25, (1, 1, 1)), ease="SINE", way="EASE_OUT")
    move(root, "rot", (0, (0, 0, -22)), (d, (0, 0, 14)), ease="SINE", way="EASE_IN_OUT")
    f = P.flake(2.0, 4, at=(0, .35, 0), parent=root, th=.05)
    move(f, "scale", (0, (.001,) * 3), (max(.1, see - .5), (.001,) * 3), (see + .1, (1, 1, 1)), ease="SINE", way="EASE_OUT")
    c, aim = camera((.2, -6.0, 2.7), (0, 0, 2.45), 42, 2.8, (0, 0, 2.6))
    move(c, "at", (0, (.6, -5.2, 2.8)), (see, (-.1, -9.2, 2.6)), (d, (-.3, -9.5, 2.6)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .01, 4)


def winter(d, n=120, seed=3):
    ground("#c6d4e6", "#eef4fb", 12, 0, .5)
    m, sn = clay("#1f3f30", .9), snow_mat()
    for i, (x, y, h) in enumerate(((-2.4, 2.4, 2.2), (-3.2, 3.6, 3.0), (2.6, 3.2, 2.6), (3.4, 2.2, 2.0), (.3, 5, 2.4))):
        pine(h, m, at=(x, y, 0), seed=i, snow=sn)
    sky(15, (-1, "#c9d6e6"), (4, "#7f9cc0"), (9, "#3f6090"), (16, "#243f6c"), power=.55)
    flurry(n, seed, d, .026, (4, 4, 7), .9, (0, -1, 3), light_mat("#ffffff", .8))
    world(.3, (.75, .85, 1))
    lamp((-5, -6, 6), (0, 0, 2), 1.4, 700, "#ffe9cf")
    lamp((5, -4, 4), (0, 0, 2), 2.4, 320, "#9fc0ff")


def falling(d):
    winter(d)
    house(1.2, (1.35, .9, 0), (0, 0, -18), "#8a5a44", "#5a2c24", lit=5, snow=True)
    q = group((-.3, -1.6, 4.6))
    P.flake(.85, 4, parent=q, th=.07)
    move(q, "at", (0, (-.7, -1.6, 5.0)), (d, (.2, -1.6, 2.9)), ease="LINEAR")
    move(q, "rot", (0, (12, -20, -40)), (d, (-10, 25, 30)), ease="LINEAR")
    c, aim = camera((.2, -8.6, 2.0), (0, 0, 2.9), 40, 2.2, (0, -1.6, 3.4))
    move(aim, "at", (0, (0, 0, 3.3)), (d, (0, 0, 2.3)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .025, 5)


def grows(d, t, m):
    """Colder, wetter: the arms answer."""
    velvet(("#0d1626", "#36557e"))
    P.thermometer((-1.45, -.3, .1), 2.4, ((0, .75), (t, .7), (t + .7, .3), (d, .25)), (0, 0, 10))
    g = group((1.4, -.2, 0))
    j = lathe([(.0001, 0), (.4, .02), (.52, .3), (.52, 1.5), (.46, 1.7)], glass((.93, .98, 1), .8), parent=g)
    j.visible_shadow = False
    w = cyl(.47, 1.3, plain("#4f9fd8", .04, coat_weight=1, emission_color=(.2, .5, .9, 1), emission_strength=.15), (0, 0, .08), parent=g, bevel=.03)
    move(w, "scale", (0, (1, 1, .3)), (m, (1, 1, .3)), (m + .7, (1, 1, 1)), ease="SINE", way="EASE_IN_OUT")
    arms = []
    f = group((0, .2, 3.55))
    P.flake(1.2, 9, parent=f, th=.08, arms=arms)
    move(f, "rot", (0, (0, 0, -24)), (d, (0, 0, 22)), ease="LINEAR")
    for h in arms:
        move(h, "scale", (0, (.35, .35, 1)), (t, (.4, .4, 1)), (t + .7, (.72, .45, 1)), (m, (.75, .5, 1)), (m + .8, (1, 1, 1)), ease="SINE", way="EASE_IN_OUT")
    c, aim = camera((.2, -9.0, 2.7), (0, 0, 2.35), 42, 2.8, (0, 0, 3.0))
    move(c, "at", (0, (-.8, -9.2, 2.9)), (d, (.7, -8.6, 2.5)), ease="LINEAR")
    handheld(c, .012, 6)


def together(d, same):
    """Six arms, one ride: they grow at the same moment."""
    winter(d, 90, 8)
    arms = []
    f = group((0, -1.4, 2.9))
    P.flake(1.6, 15, parent=f, th=.1, arms=arms)
    for h in arms:
        move(h, "scale", (0, (.3, .3, 1)), (d * .85, (1, 1, 1)), ease="SINE", way="EASE_IN_OUT")
    move(f, "rot", (0, (10, 0, -26)), (d, (-6, 0, 22)), ease="LINEAR")
    m = light_mat("#ffd27a", 2)
    for h in arms:                                                    # a light runs out along all six at once
        o = ball(.07, m, (0, 0, .1), parent=h)
        move(o, "at", (0, (.25, 0, .08)), (same, (.25, 0, .08)), (same + 1.0, (1.6, 0, .08)), ease="SINE", way="EASE_IN_OUT")
        show(o, same, same + 1.0)
    c, aim = camera((.3, -9.0, 2.6), (0, 0, 2.6), 42, 2.0, (0, -1.4, 2.9))
    move(c, "at", (0, (.9, -8.4, 2.4)), (d, (-.4, -8.8, 2.8)), ease="LINEAR")
    handheld(c, .02, 7)


def trips(d):
    """Two flakes, two roads down."""
    winter(d, 70, 9)
    rib = (light_mat("#ffb14a", 1.0), light_mat("#6fc0ff", 1.0))
    for k, (s, x0) in enumerate(((4, -.95), (11, .95))):
        pts = []
        for i in range(30):
            u = i / 29
            pts.append((x0 + (.5 if k else .35) * math.sin(u * (9 if k else 6) + k * 2), -.9 + .3 * math.cos(u * (7 if k else 5)), 6.2 - 5.4 * u))
        t0 = tube(pts, .018, rib[k])
        draw(t0, .001, d * 1.1)
        q = group(pts[0])
        P.flake(.55, s, parent=q, th=.06)
        for i in range(30):
            key(q, "at", i / 29 * d * 1.1, pts[i], "LINEAR")
        move(q, "rot", (0, (15, 0, -40)), (d, (-15, 60 if k else -60, 40)), ease="LINEAR")
    c, aim = camera((.2, -9.4, 2.8), (0, 0, 2.9), 40, 2.6, (0, -.9, 3))
    handheld(c, .025, 8)


def twins(d, twin):
    """Under the magnifier they never match."""
    velvet(("#1a1210", "#5a3226"))
    for x, s in ((-.95, 4), (.95, 11)):
        g = P.flake(.8, s, at=(x, -.1, 3.05), th=.07)
        box(1.8, .06, 1.8, plain("#13213f", .9), (x, .15, 2.15), bevel=.03)
        box(1.9, .05, 1.9, wood("#5a3216", "#9a6538", .4), (x, .2, 2.1), bevel=.03)
    b = board("NOT TWINS", (0, -1.0, .75), w=2.3, h=.6, size=.44, posts=False, high=0)
    move(b, "rot", (0, (88, 0, 0)), (max(.05, twin - .15), (88, 0, 0)), (twin + .2, (0, 0, 0)), ease="CUBIC", way="EASE_OUT")
    show(b.children[0], max(.02, twin - .15)), [show(o, max(.02, twin - .15)) for o in b.children]
    m = group((-2.4, -1.4, 3.0))
    torus(.78, .07, brass(), (0, 0, 0), (90, 0, 0), m)
    cyl(.76, .02, glass((1, 1, 1), 1.2), (0, .01, 0), (90, 0, 0), m, bevel=0).visible_shadow = False
    tube([(.55, 0, -.55), (1.5, 0, -1.6)], .1, wood("#2a150b", "#7a4522", .3), parent=m, smooth=False)
    move(m, "at", (0, (-2.2, -1.4, 2.7)), (.6, (-.95, -1.4, 3.0)), (1.1, (-.9, -1.4, 3.02)), (1.75, (.9, -1.4, 3.02)), (d, (1.1, -1.4, 2.95)), ease="SINE", way="EASE_IN_OUT")
    c, aim = camera((.1, -8.6, 2.7), (0, 0, 2.3), 42, 2.8, (0, -.1, 3.0))
    move(c, "at", (0, (-.6, -8.8, 2.8)), (d, (.5, -8.2, 2.6)), ease="LINEAR")
    handheld(c, .012, 9)


def ask(d):
    winter(d, 110, 11)
    card("NEXT WINTER?", ["icicles?", "black ice?", "foggy breath?"], (.05, -1.5, 1.2), (66, 0, 2), 3.2, 2.45)
    for x in (-1.15, 1.15):
        cyl(.05, 1.6, wood(), (x, -1.2, 0))
    q = group((1.0, -.7, 3.4))
    P.flake(.55, 4, parent=q, th=.06)
    move(q, "rot", (0, (0, 0, -40)), (d, (0, 0, 40)), ease="LINEAR")
    c, aim = camera((0, -9.2, 2.3), (0, 0, 1.75), 42, 3, (0, -1.7, 1.2), up=.03)
    move(c, "at", (0, (-.8, -9.4, 2.5)), (d, (.6, -8.9, 2.1)), ease="SINE", way="EASE_OUT")
    handheld(c, .015, 10)


SETS = {"a": count, "b": ornament, "c": ring, "d": lattice, "e": falling, "f": grows, "g": together, "h": trips, "i": twins, "j": ask}
