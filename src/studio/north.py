"""028: the magnetic north pole does not stay put."""
from . import props3d as P
from .props3d import *          # noqa: F403

try:
    import bmesh
except ImportError:                 # planning needs no Blender
    bmesh = None
CAPTION = {"d": 1575, "i": 1560}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    used, flow, phone = at("it", 2, 1) - .05, at("when", 3) - .05, at("so", 4) - .05
    cuts = {"a": (0, s[0][1], {}), "b": (s[1][0], s[1][1], dict(w=at("wanders", 1))), "c": (s[2][0], used, dict(y=at("1831", 2), found=at("found", 2))),
            "d": (used, s[2][1], dict(slow=at("15", 2), fast=at("50", 2))), "e": (s[3][0], flow, dict(core=at("ocean", 3))), "f": (flow, s[3][1], dict(walk=at("goes", 3))),
            "g": (s[4][0], phone, dict(sib=at("siberia", 4))), "h": (phone, s[4][1], dict(draw_=at("redrawn", 4), five=at("five", 4))), "i": (s[5][0], s[5][1], {})}
    heard = [(.1, "creak", .5), (.9, "creak", .5), (s[1][0], "clink", .4), (at("wanders", 1), "swish", .4), (s[2][0], "sea", .6), (at("1831", 2), "clunk", .5),
             (at("found", 2), "thud", .5), (used, "wind", .4), (at("15", 2), "ratchet", .4), (at("then", 2), "swish", .5), (at("50", 2) - .3, "ratchet", .6), (at("50", 2) + .2, "ding", .4),
             (s[3][0], "deep", .6), (at("ocean", 3), "bubbles", .5), (at("ocean", 3) + 1.2, "bubbles", .4), (flow, "deep", .5), (at("goes", 3), "swish", .5),
             (s[4][0], "wind", .5), (at("siberia", 4), "thud", .4), (phone, "beep", .4), (at("redrawn", 4), "paper", .6), (at("redrawn", 4) + .2, "beep", .4), (at("five", 4), "ding", .4),
             (s[5][0], "creak", .3)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def post(d):
    """A signpost that cannot make up its mind."""
    ground("#c6d4e6", "#eef4fb", 12, 0, .5)
    n, sn = clay("#1f3f30", .9), snow_mat()
    for i, (x, y, h) in enumerate(((-2.4, 2.4, 2.2), (2.7, 3.2, 2.6), (3.5, 2.2, 2.0), (-.6, 5, 2.4))):
        pine(h, n, at=(x, y, 0), seed=i, snow=sn)
    sky(15, (-1, "#d6e2ee"), (4, "#8fb0d0"), (9, "#4a74a8"), (16, "#2a4a80"), power=.6)
    m = wood("#5a3b22", "#9a6c42", .8)
    cyl(.1, 3.5, m, (0, 0, 0))
    g = group((0, 0, 2.75))
    slab([(-1.3, -.32), (.85, -.32), (1.35, 0), (.85, .32), (-1.3, .32)], .12, wood("#8a5c34", "#d2a26c", .6), (0, -.12, 0), (90, 0, 0), g, .02)
    text("NORTH", .46, plain("#a8261c", .7), (-.1, -.195, 0), (90, 0, 0), .005, "LilitaOne-Regular", g)
    move(g, "rot", (0, (0, 0, 14)), (.35, (0, 0, 10)), (.95, (0, 0, -58)), (1.25, (0, 0, -50)), (1.75, (0, 0, -26)), (d, (0, 0, -34)), ease="SINE", way="EASE_IN_OUT")
    P.flurry(70, 3, d, .024, (4, 4, 6), .7, (0, -1, 3), light_mat("#ffffff", .8))
    world(.32, (.75, .85, 1))
    lamp((-5, -6, 6), (0, 0, 2), 1.2, 800, "#ffe9cf")
    lamp((5, -4, 4), (0, 0, 2), 2.4, 300, "#a9c6ff")
    c, aim = camera((.4, -8.4, 2.0), (0, 0, 2.3), 42, 2.6, (0, -.2, 2.7))
    move(c, "at", (0, (.9, -8.8, 1.8)), (d, (-.2, -7.8, 2.2)), ease="LINEAR")
    handheld(c, .02, 1)


def spot(lat, lon, k, center=(0, 0)):
    """Where a place is on old_map (Greenwich points down)."""
    r, a = (90 - lat) / 45, math.radians(lon - 90)
    return (r * math.cos(a) - center[0]) * k, (r * math.sin(a) - center[1]) * k


def desk():
    box(16, 13, .3, wood("#3a1f10", "#7a4a28", .38), (0, 1, -.3), bevel=.03)
    sky(8, (-1, "#1a2830"), (6, "#3f5f66"), (14, "#1a2830"), power=.3)
    room(.6)
    lamp((-4, -3, 6), (0, 0, 0), .9, 560, "#ffdcae")
    lamp((4, 2, 4), (0, 0, 0), 1.4, 220, "#8fc0d6")


def wander(d, w):
    desk()
    polar_map((0, .6, 0), 7.5, 3.4, (0, -.1))
    g, n = P.compass(1.35, (0, -.45, .1), (0, 0, 6))
    move(n, "rot", (0, (0, 0, 30)), (.35, (0, 0, -14)), (.7, (0, 0, 7)), (1.05, (0, 0, -2)), (max(1.4, w - .3), (0, 0, 0)), (w + .15, (0, 0, -28)), (w + .55, (0, 0, -15)), (d + .2, (0, 0, -34)), ease="SINE", way="EASE_IN_OUT")
    c, aim = camera((-.3, -5.6, 6.2), (0, -.1, .1), 42, 2.6, (0, -.6, .3), up=.09)
    move(c, "at", (0, (-1.0, -6.2, 6.0)), (d, (.6, -5.0, 6.2)), ease="LINEAR")
    handheld(c, .012, 2)


def ship(s=1.0, at=(0, 0, 0), rot=(0, 0, 0)):
    """A little sailing ship heading for +x."""
    g = group(at, rot)
    g.scale = (s, s, s)
    w, dk = wood("#3a2012", "#7a4a26", .5), wood("#24140b", "#4a2f1c")
    blob([(0, 0, .16, .3, 2.0, .8, .7), (.55, 0, .22, .2, 1.8, .7, .8), (-.55, 0, .24, .24, 1.3, .8, .9)], w, .035, parent=g)
    box(1.35, .34, .05, dk, (-.05, 0, .33), parent=g, bevel=.01)
    c = clay("#efe6d0", .9)
    for x, h in ((.42, 1.15), (-.05, 1.4), (-.5, 1.05)):
        cyl(.022, h, dk, (x, 0, .33), parent=g, bevel=0)
        for z, q in ((.42, .5), (.78, .38)):
            if z < h - .15:
                o = ball(q * .62, c, (x + .07, 0, .33 + z * h / 1.2), (.22, 1.05, .62), g)
    tube([(.75, 0, .36), (1.15, 0, .55)], .018, dk, parent=g, smooth=False)
    box(.02, .3, .16, paint("#a8261c", .5), (-.05, .15, 1.7), parent=g, bevel=0)
    return g


def pin(at, c="#c4281c", s=1.0):
    g = group(at)
    g.scale = (s, s, s)
    cyl(.018, .5, steel("#c9d0d6", .2), parent=g, bevel=0)
    ball(.13, paint(c, .2), (0, 0, .58), parent=g)
    return g


CAN, KC = (-.42, -.28), 6.2                     # the map's middle in northern Canada, and its scale


def found(d, y, found):
    desk()
    polar_map((0, 0, 0), 9, KC, CAN)
    x, z = spot(70.1, -96.8, KC, CAN)
    s = ship(.8, (0, 0, .1), (0, 0, 0))
    a, b = Vector((x + 3.0, z + 1.6, .1)), Vector((x + .95, z + .45, .1))
    move(s, "at", (0, a), (max(.4, found - .1), b), (d, b), ease="SINE", way="EASE_IN_OUT")
    s.rotation_euler[2] = math.atan2(b.y - a.y, b.x - a.x)
    for i in range(int(d * 2) + 2):
        s.rotation_euler[0] = math.radians(4 if i % 2 else -4)
        s.keyframe_insert("rotation_euler", frame=i / 2 * FPS)
    p = pin((x, z, .1), s=1.25)
    move(p, "at", (0, (x, z, 3.5)), (max(.1, found - .3), (x, z, 3.5)), (found, (x, z, .08)), ease="QUAD", way="EASE_IN")
    t = board("1831", (-.55, -1.75, .1), (0, 0, 4), 1.6, .7, .58, high=0, posts=False)
    move(t, "at", (0, (-.55, -4.5, -1)), (max(.02, y - .25), (-.55, -4.5, -1)), (y + .15, (-.55, -1.75, .1)), ease="CUBIC", way="EASE_OUT")
    lamp((-1.5, -7, 3.6), (-.5, -1.75, .4), 1.2, 170, "#ffe6c4")
    q = board("CANADA", (-1.0, .05, .12), (-50, 0, 0), 1.2, .4, .28, high=0, posts=False)
    c, aim = camera((-.2, -6.4, 5.4), (0, .1, .1), 42, 2.8, (0, -.2, .3), up=.09)
    move(c, "at", (0, (.8, -6.8, 5.2)), (d, (-.5, -5.8, 5.2)), ease="LINEAR")
    handheld(c, .012, 3)


TRAIL = ((70.1, -96.8), (70.8, -98.0), (73.5, -99.5), (75.7, -101.5), (78.5, -104.5), (81.3, -110.8), (85.0, -132.8), (86.5, 164), (86.2, 143))


def speed(d, slow, fast):
    """The pin crawls, then runs. The dial counts kilometres a year."""
    desk()
    C = (-.22, -.12)
    k = 5.6
    polar_map((0, .5, 0), 9, k, C)
    ps = [Vector((*spot(a, b, k, C), .1)) + Vector((0, .5, 0)) for a, b in TRAIL]
    p = pin(ps[0], s=1.25)
    then = (slow + fast) / 2 + .15
    move(p, "at", (0, ps[0]), (slow, ps[1]), (then, ps[2]), (then + .5, ps[4]), (fast, ps[5]), (fast + .5, ps[6]), (d, ps[7]), ease="LINEAR")
    tr = tube(ps[:8], .03, paint("#c4281c", .4), smooth=False)
    c_ = tr.data
    L = [0]
    for a, b in zip(ps[:8], ps[1:8]):
        L.append(L[-1] + (b - a).length)
    for t, i in ((0, 0), (slow, 1), (then, 2), (then + .5, 4), (fast, 5), (fast + .5, 6), (d, 7)):
        c_.bevel_factor_end = max(.001, L[i] / L[-1])
        c_.keyframe_insert("bevel_factor_end", frame=t * FPS)
    for fc in curves(c_):
        for q in fc.keyframe_points:
            q.interpolation = "LINEAR"
    counter((-.45, -1.95, .05), [(0, 8), (max(.1, slow - .1), 15), (then, 15), (fast + .2, 50), (d, 50)], 2, 1.0, (-34, 0, 0), case=paint("#2f5a5f", .4, True))
    board("km a year", (-.4, -2.95, .1), (-34, 0, -2), 1.5, .42, .28, high=0, posts=False)
    c, aim = camera((-.2, -7.4, 5.6), (0, -.1, .25), 40, 3, (0, -.6, .3), up=.05)
    move(c, "at", (0, (-.9, -7.6, 5.4)), (d, (.6, -7.0, 5.6)), ease="LINEAR")
    handheld(c, .012, 4)


def cutaway(d, at=(0, 0, 0), r=1.75, spin=0.0):
    """Earth with a wedge taken out: crust, mantle, a sea of molten iron, a solid heart."""
    g = group(at)
    s = group(parent=g)
    sh = globe(r, parent=s, lon=-60)
    mt = ball(r * .985, plain("#a8452a", .8), parent=s)
    m2 = K.Mat("mantle", "#b3522c", .85)
    m2.color(m2.ramp(m2.noise(1.4, 4, .7), (.3, "#8a3418"), (.7, "#d0703a")))
    mt.data.materials[0] = m2.m
    lv = lava(d=d, scale=1.5 / r * 1.75, power=1.5)
    ou = ball(r * .56, lv, parent=s)
    inn = ball(r * .22, light_mat("#fff0c0", 1.8), parent=s)
    q = sh.rotation_euler.to_matrix()                       # the skin just loses its faces there, so the cut shows rock
    bm = bmesh.new()
    bm.from_mesh(sh.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if (lambda c: c.x > 0 and c.y < 0)(q @ f.calc_center_median())], context="FACES")
    bm.to_mesh(sh.data)
    bm.free()
    P.cut_open((mt,), (r * .75, -r * .75, -r * 1.5), (r * 1.5, r * 1.5, r * 3), s)
    P.cut_open((ou,), (r * .75, -r * .75, -r * 1.5), (r * 1.5, r * 1.5, r * 3), s)
    s.rotation_euler[2] = math.radians(48 - 90)
    return g, s


def core(d, core):
    space(d, 5, 260)
    g, s = cutaway(d, (0, 0, 2.6))
    move(s, "rot", (0, (0, 0, -78)), (core + .4, (0, 0, -45)), (d, (0, 0, -36)), ease="SINE", way="EASE_IN_OUT")
    lamp((-4, -6, 6), (0, 0, 2.6), .8, 620, "#fff0dc")
    lamp((4.5, -1, 2), (0, 0, 2.6), 1.6, 130, "#7fa0ff")
    lamp((.1, -1.6, 2.6), (0, 0, 2.6), .5, 60, "#ff8a3a", seen=False)
    p, a, b = figure(.42, (0, 0, 0), (0, 0, 14), coat="#d8402f", parent=g)
    p.location = (-.3, -.25, 1.72)
    q = board("LIQUID IRON", (0, -2.0, .15), w=2.3, h=.52, size=.38, posts=False, high=0)
    move(q, "at", (0, (0, -4.5, -1.8)), (core + .3, (0, -4.5, -1.8)), (core + .75, (0, -2.0, .15)), ease="CUBIC", way="EASE_OUT")
    c, aim = camera((.2, -9.4, 2.9), (0, 0, 2.4), 42, 3, (0, -.9, 2.6))
    move(c, "at", (0, (-.8, -9.8, 3.4)), (d, (.4, -8.4, 2.9)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .015, 5)


def drift(d, walk):
    """The molten iron swirls another way and the needle above it swings."""
    cyl(9, .3, plain("#140c0a", .25), (0, 0, -.3))
    sky(8, (-2, "#120a08"), (3, "#3a1a10"), (10, "#120a08"), power=.5)
    room(.4)
    pot = cyl(1.95, .5, plain("#2a201c", .4, .6), (0, 0, 0), bevel=.08)
    m = lava(d=d, scale=1.3, power=1.5, speed=.5)
    cyl(1.8, .06, m, (0, 0, .48), bevel=0)
    g = group((0, 0, .56))
    hot = light_mat("#ffe08a", 2.2)
    for k in range(3):                                               # three slow whirls
        h = group((1.0 * math.cos(k * 2.1 + .5), 1.0 * math.sin(k * 2.1 + .5), 0), parent=g)
        tube([(.08 * i * .55 * math.cos(i * .55), .08 * i * .55 * math.sin(i * .55), 0) for i in range(2, 17)], .035, hot, parent=h)
        w = 150 * (1 if k % 2 else -1)
        move(h, "rot", (0, (0, 0, 0)), (walk, (0, 0, w)), (d, (0, 0, w * .2)), ease="SINE", way="EASE_IN_OUT")
    move(g, "rot", (0, (0, 0, 0)), (walk, (0, 0, 20)), (d, (0, 0, -70)), ease="SINE", way="EASE_IN_OUT")
    c_, n = P.compass(1.05, (0, .2, 2.9), (48, 0, 0))
    for x in (-1.15, 1.15):
        tube([(x, .2, 2.95), (x * .9, .2, 9)], .012, steel("#c9ced4"), smooth=False)
    move(n, "rot", (0, (0, 0, 4)), (walk * .5, (0, 0, -4)), (walk, (0, 0, 2)), (walk + .45, (0, 0, -58)), (walk + .75, (0, 0, -44)), (d + .3, (0, 0, -66)), ease="SINE", way="EASE_IN_OUT")
    lamp((0, -1.2, .8), (0, 0, 2.6), 1.6, 130, "#ff8a3a", seen=False)
    lamp((-3.5, -5, 6), (0, .2, 2.9), .9, 380, "#ffe9cf")
    c, aim = camera((.2, -8.2, 3.9), (0, 0, 1.85), 42, 3, (0, -.2, 2.4))
    move(c, "at", (0, (-.8, -8.4, 4.2)), (d, (.7, -7.8, 3.7)), ease="LINEAR")
    handheld(c, .012, 6)


def siberia(d, sib):
    desk()
    C, k = (.12, .12), 4.4
    polar_map((0, .4, 0), 9, k, C)
    o = Vector((0, .4, 0))
    a, b, e = (Vector((*spot(*q, k, C), .1)) + o for q in ((86.5, 164), (85.8, 139), (76.5, 104)))
    old = [Vector((*spot(*q, k, C), .1)) + o for q in TRAIL]
    tube(old, .028, paint("#c4281c", .4), smooth=False)
    p = pin(old[-1], s=1.2)
    move(p, "at", (0, old[-3]), (max(.2, sib - .4), old[-1]), (d, old[-1].lerp(e, .3)), ease="SINE", way="EASE_IN_OUT")
    n = 9
    m = paint("#1f3f5a", .5)
    for i in range(n):                                               # dashes point the way
        q0, q1 = old[-1].lerp(e, (i + .25) / n), old[-1].lerp(e, (i + .8) / n)
        t = tube([q0 + Vector((0, 0, .02)), q1 + Vector((0, 0, .02))], .024, m, smooth=False)
        show(t, max(.05, sib - .7 + i * .08))
    board("SIBERIA", (e.x + .1, e.y + .35, .12), (-48, 0, 0), 1.35, .44, .32, high=0, posts=False)
    c, aim = camera((-.2, -6.0, 6.0), (0, .3, .1), 42, 2.8, (0, .3, .3), up=.09)
    move(c, "at", (0, (-.9, -6.4, 5.8)), (d, (.5, -5.6, 6.0)), ease="LINEAR")
    handheld(c, .012, 7)


def phone(d, draw_, five):
    """The phone's map gets a new sheet."""
    desk()
    g = group((-.1, .5, .55), (-22, 0, 5))
    box(2.0, .2, 3.5, plain("#15171b", .25, .3), parent=g, bevel=.12)
    box(1.84, .02, 3.3, light_mat("#cfe3d6", .55), (0, -.105, .1), parent=g, bevel=0)
    scr = group((0, -.12, 0), parent=g)

    def sheet(parent, seed, land, water):
        r = random.Random(seed)
        box(1.84, .006, 3.3, light_mat(water, .5), (0, 0, .1), parent=parent, bevel=0)
        for i in range(6):
            x, z = r.uniform(-.9, .9), .4 + i * .52
            pts = [(.42 * r.uniform(.7, 1.3) * math.cos(a), .34 * r.uniform(.7, 1.3) * math.sin(a)) for a in [j / 9 * math.tau for j in range(9)]]
            slab([(max(-.9 - x, min(.9 - x, u)), max(.14 - z, min(3.36 - z, v))) for u, v in pts], .004, light_mat(land, .5), (x, -.006, z), (90, 0, 0), parent)
        for i in range(4):
            z = .5 + i * .75
            tube([(-.9, -.01, z), (-.2, -.01, z + r.uniform(-.2, .2)), (.9, -.01, z + r.uniform(-.2, .2))], .018, light_mat("#f7e6b0", .7), parent=parent)
    a, b = group(parent=scr), group((0, .012, 0), parent=scr)
    sheet(b, 9, "#8fbf72", "#6fb0d6")
    sheet(a, 4, "#a9b77a", "#8aa9b8")
    n = 0
    move(a, "at", (0, (0, 0, 0)), (max(.05, draw_ - .1), (0, 0, 0)), (draw_ + .5, (-3.6, -.7, .9)), ease="SINE", way="EASE_IN")
    move(a, "rot", (0, (0, 0, 0)), (max(.05, draw_ - .1), (0, 0, 0)), (draw_ + .5, (0, -30, -30)), ease="SINE", way="EASE_IN")
    show(a, 0, draw_ + .5), [show(o, 0, draw_ + .5) for o in a.children]
    ar = group((0, -.17, 1.75), parent=g)
    slab([(0, .42), (.3, -.32), (0, -.16), (-.3, -.32)], .05, light_mat("#1f6fe0", 1.2), (0, 0, 0), (90, 0, 0), ar)
    move(ar, "rot", (0, (0, 24, 0)), (.7, (0, 10, 0)), (1.4, (0, 30, 0)), (draw_, (0, 16, 0)), (draw_ + .6, (0, -14, 0)), (d, (0, -8, 0)), ease="SINE", way="EASE_IN_OUT")
    box(.9, .9, .5, wood(), (-.1, 1.1, 0), bevel=.04)
    q = board("EVERY 5 YEARS", (0, -1.7, .02), w=2.6, h=.56, size=.4, posts=False, high=0)
    move(q, "at", (0, (0, -4.5, -1.2)), (max(.02, five - .35), (0, -4.5, -1.2)), (five + .1, (0, -1.7, .02)), ease="CUBIC", way="EASE_OUT")
    P.compass(.5, (1.4, -.6, .02), (0, 0, -14))
    lamp((-1.5, -7, 3.2), (0, -1.5, .5), 1.2, 190, "#ffe6c4")
    c, aim = camera((.2, -8.0, 4.2), (0, 0, 1.6), 42, 2.8, (-.1, .1, 1.8))
    move(c, "at", (0, (-.8, -8.3, 4.5)), (d, (.7, -7.6, 3.9)), ease="LINEAR")
    handheld(c, .012, 8)


def ask(d):
    desk()
    polar_map((0, 1.6, 0), 7.5, 3.2)
    card("NEXT FORCE?", ["gravity?", "static?", "radio waves?"], (.05, -.95, .17), (0, 0, 3), 3.4, 2.55)
    g, n = P.compass(.75, (.1, 1.55, .08), (0, 0, -8))
    move(n, "rot", (0, (0, 0, 40)), (.5, (0, 0, -20)), (1.0, (0, 0, 10)), (1.5, (0, 0, -4)), (d, (0, 0, -16)), ease="SINE", way="EASE_IN_OUT")
    c, aim = camera((-.3, -6.2, 6.0), (0, .2, .2), 42, 3.2, (0, -.6, 0), up=.04)
    move(c, "at", (0, (-.8, -6.4, 6.2)), (d, (.6, -5.8, 5.8)), ease="SINE", way="EASE_OUT")
    handheld(c, .012, 9)


SETS = {"a": post, "b": wander, "c": found, "d": speed, "e": core, "f": drift, "g": siberia, "h": phone, "i": ask}
