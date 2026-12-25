"""023: honey that never goes off."""
from . import props3d as P
from .props3d import *          # noqa: F403

CAPTION = {"e": 1570, "k": 1550}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    good, first, enz, wound, let = at("and", 0) - .05, at("first", 1) - .05, at("that", 3) - .05, at("people", 3) - .05, at("let", 4) - .05
    cuts = {"a": (0, good, {}), "b": (good, s[0][1], {}), "c": (s[1][0], first, {}), "d": (first, s[1][1], dict(land=at("lands", 1), dry=at("dries", 1))),
            "e": (s[2][0], s[2][1], dict(acid=at("acidic", 2), no=at("can't", 2))), "f": (s[3][0], enz, dict(add=at("add", 3))),
            "g": (enz, wound, dict(h=at("hydrogen", 3))), "h": (wound, s[3][1], dict(on=at("on", 3))), "i": (s[4][0], let, dict(lid_=at("lid", 4))),
            "j": (let, s[4][1], dict(w=at("water", 4), gone=at("gone", 4))), "k": (s[5][0], s[5][1], {})}
    heard = [(0, "wind", .6), (.6, "swish", .4), (1.5, "swish", .4), (good, "squish", .4), (s[1][0], "squish", .5), (at("lands", 1), "pop", .6), (at("dries", 1), "creak", .5),
             (at("acidic", 2) - .1, "squish", .6), (at("can't", 2), "thud", .4), (s[3][0], "buzz", .7), (s[3][0] + 1.4, "buzz", .6), (at("add", 3), "pop", .5),
             (at("hydrogen", 3), "thud", .5), (at("hydrogen", 3) + .2, "bubbles", .5), (at("on", 3), "squish", .5), (at("lid", 4), "clunk", .5), (at("lid", 4) + .3, "ratchet", .3),
             (at("water", 4), "pop", .6), (at("water", 4) + .35, "pop", .5), (at("water", 4) + .7, "pop", .5), (at("gone", 4) - .3, "bubbles", .7), (s[5][0], "buzz", .3)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def warm(back=("#3a2412", "#9a6a34")):
    table("#4a2a14", "#9a6538", back)
    lamp((-4, -4, 6), (0, 0, 1), .9, 650, "#ffd9a0")
    lamp((4, -1, 3.5), (0, 0, 1), 1.5, 240, "#ffc98a")
    lamp((1, 4, 4.5), (0, 0, 1.2), 1.2, 260, "#ffb35a")


def dig(d):
    """An old pot comes out of the sand."""
    ground("#b98a52", "#e0bd84", 12, 0, .9, 1.4)
    sky(15, (-1, "#f6ddae"), (4, "#e9c48c"), (9, "#a9c3d2"), (16, "#6f9cc4"), power=.7)
    st = clay("#c99a62", .9)
    for i, (x, y, s) in enumerate(((-2.6, 2.6, .9), (-1.6, 3.4, 1.2), (2.2, 3.0, 1.1), (3.0, 2.0, .7))):
        box(s, .7, s * .8, st, (x, y, 0), (0, 0, 10 * i - 15), bevel=.05)
    pot = K.Mat("pot", "#a9593a", .8)
    pot.color(pot.ramp(pot.noise(2.4, 4), (.3, "#8a4229"), (.7, "#c47a50"))).bump(pot.noise(9, 4, .7), .4, .02)
    g = group((.15, -.2, -.75), (6, -13, 0))
    lathe([(.0001, 0), (.5, .02), (.85, .5), (1.02, 1.05), (.92, 1.6), (.55, 2.0), (.5, 2.2), (.68, 2.36)], pot.m, parent=g, thick=.09)
    for z in (1.18, 1.34):
        torus(1.015 if z < 1.2 else .985, .025, plain("#3a1c10", .8), (0, 0, z), parent=g)
    for i in range(14):
        a = i / 14 * math.tau
        slab([(-.13, 0), (.13, 0), (0, .2)], .02, plain("#3a1c10", .8), (1.0 * math.sin(a), -1.0 * math.cos(a), .9), (90, 0, math.degrees(a)), g)
    hm = honey_mat()
    cyl(.52, .1, hm, (0, 0, 2.08), parent=g)
    move(g, "at", (0, (.15, -.2, -1.15)), (d, (.15, -.2, -.45)), ease="SINE", way="EASE_IN_OUT")
    r = random.Random(2)
    a = ball(.05, plain("#d9b377", .95), (0, 0, -30))
    for i in range(150):
        w, q = r.random() * math.tau, r.uniform(.95, 1.7)
        copy(a, (.15 + q * math.cos(w), -.2 + q * math.sin(w), .0), scale=r.uniform(.5, 2.2))
    b = group((1.5, -1.6, .5), (0, 40, 30))
    cyl(.07, 1.3, wood("#6a3f1f", "#b27a45"), (0, 0, .3), parent=b)
    cyl(.12, .1, steel(), (0, 0, .24), parent=b)
    bris = plain("#e6d3a4", .9)
    for i in range(60):
        w, q = r.random() * math.tau, r.random() ** .5 * .1
        tube([(q * math.cos(w), q * math.sin(w), .26), (q * 1.7 * math.cos(w), q * 1.7 * math.sin(w), -.18)], .008, bris, parent=b, smooth=False)
    for i in range(int(d * 2.2) + 2):
        key(b, "at", i / 2.2, (1.0 + (.42 if i % 2 else 0), -1.55, .42), "SINE", "EASE_IN_OUT")
    world(.3, (1, .92, .8))
    lamp((-5, -4, 6), (0, 0, .8), .8, 1050, "#ffe0ae")
    lamp((5, -6, 4), (0, 0, .8), 2.5, 260, "#dfe8ff")
    c, aim = camera((.5, -8.6, 2.5), (.1, 0, 1.2), 42, 2.4, (.1, -1.0, .9), up=.02)
    move(c, "at", (0, (1.2, -8.8, 2.9)), (d, (-.4, -7.8, 2.1)), ease="LINEAR")
    handheld(c, .02, 1)


def drizzle(d):
    """Still golden, still good."""
    warm()
    m = honey_mat()
    cyl(1.35, .16, plain("#e9e1cf", .3), (0, -.2, 0), bevel=.05)
    lathe([(.0001, .5), (.3, .48), (.65, .36), (.95, .2), (1.08, .1), (.0001, .1)], m, (0, -.2, .1))
    g = group((.05, -.2, 3.5), (0, 24, 0))
    w = wood("#7a4a22", "#c08a4e", .5)
    tube([(0, 0, 0), (0, 0, 2.6)], .055, w, parent=g, smooth=False)
    for i in range(6):
        cyl((.2, .3, .34, .34, .3, .2)[i], .075, w, (0, 0, -.62 + i * .115), parent=g, bevel=.02)
        cyl((.22, .31, .35, .35, .31, .22)[i], .04, m, (0, 0, -.55 + i * .115), parent=g, bevel=.01)
    n = [(-.24 + .02 * math.sin(i * 1.3), -.2 + .02 * math.cos(i), 2.95 - i * .22) for i in range(12)]
    tube(n, .05, m)
    for i in range(4):
        torus(.24 - i * .05, .05, m, (-.24, -.2, .58 + i * .06))
    c, aim = camera((.4, -7.0, 2.4), (-.1, 0, 1.85), 42, 2.2, (-.2, -.4, 1.4))
    move(c, "at", (0, (.9, -7.4, 2.6)), (d, (.1, -6.4, 2.2)), ease="SINE", way="EASE_OUT")
    handheld(c, .012, 2)


def pool(r=2.6):
    """A shallow dish of honey to stand things in."""
    cyl(r, .34, plain("#e9e1cf", .3), bevel=.12)
    torus(r - .08, .12, plain("#e9e1cf", .3), (0, 0, .34))
    m = honey_mat()
    cyl(r - .15, .08, m, (0, 0, .32), bevel=.02)
    return m


def scared(d):
    warm()
    pool()
    g, b = P.germ("#6fa83a", .72, at=(0, -.2, 1.15))
    for i in range(int(d * 9) + 2):
        key(g, "at", i / 9, (.035 if i % 2 else -.035, -.2, 1.12), "LINEAR")
    m = plain("#17110d", .4)
    torus(.13, .035, m, (0, -.88, .98), (90, 0, 0))
    for i, x in enumerate((-1.45, 1.5)):
        q, _ = P.germ(("#a85a8a", "#4f8fa8")[i], .42, at=(x, .7, .75))
        for j in range(int(d * 8) + 2):
            key(q, "at", j / 8, (x + (.03 if j % 2 else -.03), .7, .75), "LINEAR")
    c, aim = camera((.2, -7.4, 1.9), (0, 0, 1.45), 42, 2.2, (0, -.8, 1.2))
    move(c, "at", (0, (-.6, -8.0, 2.1)), (d, (.4, -6.6, 1.7)), ease="SINE", way="EASE_OUT")
    handheld(c, .015, 3)


def shrivel(d, land, dry):
    """It lands, and the honey pulls the water out of it."""
    warm()
    pool()
    g, b = P.germ("#6fa83a", .78)
    dip(g, (0, (0, -.2, 5.5)), (max(.1, land - .4), (0, -.2, 5.5)), (land, (0, -.2, 1.15)), (dry, (0, -.2, 1.12)), (d, (0, -.2, .78)))
    move(g, "scale", (0, (1, 1, 1)), (land, (1.1, 1.1, .85)), (land + .15, (1, 1, 1)), (dry, (1, 1, 1)), (dry + .9, (.52, .52, .56)), (d + .3, (.5, .5, .52)), ease="SINE", way="EASE_IN_OUT")
    for f_, v in ((0, 0), (dry, 0), (dry + .9, .5)):
        t = b.modifiers.get("d") or b.modifiers.new("d", "DISPLACE")
        if t.texture is None:
            t.texture = bpy.data.textures.new("w", "CLOUDS")
            t.texture.noise_scale = .22
        t.strength = v
        t.keyframe_insert("strength", frame=f_ * 24)
    w = plain("#cfe9f7", .03, coat_weight=1, emission_color=(.5, .75, 1, 1), emission_strength=.25)
    for i in range(12):                                             # drops leave
        a = i / 12 * math.tau
        o = ball(.09, w, (0, 0, -9), (1, 1, 1.2))
        p = [Vector((q * math.cos(a), -.2 + q * math.sin(a), z)) for q, z in ((.7, 1.2), (1.05, 1.25), (1.5, .43))]
        t = dry + (i % 5) * .1
        move(o, "at", (max(0, t - .01), p[0]), (t + .25, p[1]), (t + .6, p[2]), ease="SINE", way="EASE_IN")
        move(o, "scale", (max(0, t - .01), (.001,) * 3), (t + .1, (1, 1, 1.2)), (t + .6, (1, 1, 1)), (t + .95, (1.4, 1.4, .05)), (t + 1.2, (.001,) * 3), ease="SINE")
        show(o, t)
    j, h = jar(.8, (1.35, 2.1, 0))
    c, aim = camera((.2, -7.6, 2.0), (0, 0, 1.4), 42, 2.6, (0, -.7, 1.1))
    move(c, "at", (0, (.9, -7.9, 2.3)), (d, (-.5, -7.0, 1.8)), ease="LINEAR")
    handheld(c, .012, 4)


def sour(d, acid, no):
    warm()
    g = group((.78, .2, 1.35), (64, 0, -16))
    cyl(1.12, .3, plain("#e9c21f", .4), (0, 0, -.3), parent=g, bevel=.1)
    cyl(1.05, .03, plain("#f7efcf", .4), (0, 0, 0), parent=g, bevel=.01)
    fl = plain("#e6bd10", .15, coat_weight=1)
    for i in range(9):
        a = i / 9 * 360
        slab([(.1, 0), (.86, -.25), (.92, 0), (.86, .25)], .04, fl, (0, 0, .035), (0, 0, a), g, .015)
    b = board("ACID", (-.75, -1.6, .05), (0, 0, 6), 1.35, .52, .43, high=0, posts=False, ink="#a8261c")
    move(b, "at", (0, (-.75, -1.6, 4.5)), (max(.05, acid - .3), (-.75, -1.6, 4.5)), (acid + .05, (-.75, -1.6, .03)), ease="QUAD", way="EASE_IN")
    q, _ = P.germ("#6fa83a", .62, at=(-.85, .1, .75))
    t = max(acid + .4, no)
    move(q, "at", (0, (-.85, .1, .75)), (t, (-.85, .1, .75)), (t + .45, (-1.0, .5, .62)), ease="SINE", way="EASE_IN")
    move(q, "rot", (0, (0, 0, 0)), (t, (0, 0, 0)), (t + .5, (-82, -12, 0)), (t + .65, (-76, -12, 0)), (t + .8, (-80, -12, 0)), ease="SINE", way="EASE_IN")
    c, aim = camera((.2, -8.2, 2.2), (.05, 0, 1.35), 42, 2.6, (0, -.8, 1.0))
    move(c, "at", (0, (.9, -8.4, 2.4)), (d, (-.5, -7.6, 2.0)), ease="LINEAR")
    handheld(c, .012, 5)


def comb(cols=9, rows=8, s=.42, fill=.6, at=(0, 0, 0), rot=(90, 0, 0)):
    g, r, wx, m = group(at, rot), random.Random(4), plain("#d99a2b", .5, subsurface_weight=.4), honey_mat()
    ring = lathe([(s * .86, 0), (s, .05), (s, .42), (s * .86, .46), (s * .8, .4), (s * .8, .02)], wx, (0, 0, -40), n=6)
    cap = cyl(s * .84, .1, m, (0, 0, -40), n=6, bevel=.02)
    for i in range(cols):
        for j in range(rows):
            x, y = (i - (cols - 1) / 2) * s * 1.52, (j - (rows - 1) / 2 + (i % 2) * .5) * s * 1.76
            copy(ring, (x, y, 0), parent=g)
            if r.random() < fill:
                copy(cap, (x, y, .24), parent=g)
    box(cols * s * 1.6, rows * s * 1.85, .1, plain("#8a5514", .8), (0, 0, -.1), parent=g, bevel=0)
    return g


def worker(d, add):
    """A bee on the comb adds her enzyme."""
    sky(6, (-1, "#5a3510"), (6, "#c98a2e"), (12, "#5a3510"), power=.3)
    comb(at=(0, 1.2, 2.4))
    room(.5)
    b = P.bee(1.0, (.75, -.35, 2.95), (0, -14, 10))
    dip(b, (0, (2.6, -1.2, 4.6)), (.9, (.6, -.35, 3.05)), (add, (.45, -.3, 2.9)), (d, (.5, -.32, 3.0)))
    m = light_mat("#ffe9a0", 1.6)
    o = ball(.12, m, (0, 0, -9), (1, 1, 1.25))
    p = (-.5, -.42, 2.98)
    move(o, "at", (0, p), (add, p), (add + .3, (-.55, .1, 2.45)), (add + .6, (-.57, .85, 2.38)), ease="SINE", way="EASE_IN")
    move(o, "scale", (0, (.001,) * 3), (max(.02, add - .3), (.001,) * 3), (add, (1, 1, 1.25)), (add + .55, (1, 1, 1)), (add + .8, (2.4, .3, 2.4)), (add + 1.2, (.001,) * 3), ease="SINE")
    lamp((-3.5, -5, 5), (0, .8, 2.4), 1, 520, "#ffe2ae")
    lamp((3.5, -3, 1), (0, .8, 2.4), 1.4, 180, "#ffb35a")
    c, aim = camera((.3, -7.8, 2.6), (.1, 0, 2.5), 42, 2.4, (.3, -.3, 2.8))
    move(c, "at", (0, (1.0, -8.2, 2.8)), (d, (-.4, -7.2, 2.5)), ease="LINEAR")
    handheld(c, .015, 6)


def peroxide(d, h):
    warm()
    g = group((-.35, 0, 0))
    br = plain("#5a2a0c", .08, coat_weight=1, emission_color=(*rgb("#7a3a10"), 1), emission_strength=.15)
    lathe([(.0001, 0), (.78, 0), (.85, .08), (.85, 1.75), (.72, 2.05), (.34, 2.3), (.32, 2.6)], br, parent=g)
    cyl(.4, .36, plain("#efece4", .4), (0, 0, 2.55), parent=g, bevel=.03)
    n, a = 15, math.radians(56)
    me = bpy.data.meshes.new("l")
    w = [(.857 * math.sin(-a + 2 * a * i / n), -.857 * math.cos(-a + 2 * a * i / n)) for i in range(n + 1)]
    me.from_pydata([(x, y, z) for x, y in w for z in (.4, 1.6)], [], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)])
    o = bpy.data.objects.new("l", me)
    bpy.context.collection.objects.link(o)
    P.K._done(o, paper("#f7f3e8"), parent=g)
    for i, (ch, s, dz) in enumerate((("H", .62, 0), ("2", .36, -.16), ("O", .62, 0), ("2", .36, -.16))):
        b = math.radians((-26, -8, 11, 29)[i])
        text(ch, s, plain("#a8261c", .7), (.868 * math.sin(b), -.868 * math.cos(b), 1.02 + dz), (90, 0, math.degrees(b)), .004, "Anton-Regular", g)
    move(g, "at", (0, (-.35, 0, 4.5)), (max(.02, h - .35), (-.35, 0, 4.5)), (h, (-.35, 0, 0)), ease="QUAD", way="EASE_IN")
    r, w = random.Random(3), bubble("#ffffff", .8)
    for i in range(26):
        x, y, t = r.uniform(-1.6, 1.4), r.uniform(-1.6, -.9), h + .15 + r.random() * .9
        q = ball(r.uniform(.05, .13), w, (x, y, .1))
        move(q, "at", (0, (x, y, .08)), (t, (x, y, .08)), (t + 1.6, (x + r.uniform(-.3, .3), y, 2.6)), ease="LINEAR")
        show(q, t)
    k, _ = P.germ("#6fa83a", .48, at=(1.2, -.5, .55))
    move(k, "rot", (0, (0, 0, 0)), (h + .15, (0, 0, 0)), (h + .5, (0, 78, 0)), ease="SINE", way="EASE_IN")
    move(k, "at", (0, (1.2, -.5, .55)), (h + .15, (1.2, -.5, .55)), (h + .5, (1.4, -.5, .5)), ease="SINE", way="EASE_IN")
    c, aim = camera((.2, -8.2, 2.0), (.1, 0, 1.55), 42, 2.6, (0, -.8, 1.4))
    move(c, "at", (0, (-.5, -8.5, 2.2)), (d, (.6, -7.7, 1.9)), ease="LINEAR")
    handheld(c, .012, 7)


def wound(d, on):
    warm()
    sk = P.K.Mat("skin", "#c98a62", .5)
    sk.set("Subsurface Weight", .25)
    g = group((0, .1, 0), (0, 0, 0))
    blob([(0, 0, -.5, .82, 1, .95, 1.6), (0, 0, .7, .78, 1, .95, 1.3), (0, .02, 1.6, .74, 1, .9, 1.2), (0, .05, 2.3, .66, .98, .85, 1.1)], sk.m, .05, parent=g)
    m = honey_mat()
    o = ball(.34, m, (0, -.68, 1.5), (1, .35, 1), g)
    move(o, "scale", (0, (.001,) * 3), (max(.02, on - .15), (.001,) * 3), (on + .25, (1, .35, 1)), (d + .5, (1.08, .35, 1.15)), ease="SINE", way="EASE_OUT")
    s = tube([(-.28, -.71, 1.62), (.0, -.75, 1.5), (.26, -.71, 1.42)], .03, plain("#a8261c", .3), parent=g)
    k = group((0, .1, 0))
    cl = K.Mat("gauze", "#efe6d2", .9)
    cl.bump(cl.noise(30, 2, .6), .4, .01)
    for i, z in enumerate((.15, .42, .69)):
        q = lathe([(.86, 0), (.88, .05), (.88, .25), (.86, .3)], cl.m, (0, .1, z + .02), thick=.02)
        q.rotation_euler = (math.radians(4 - 4 * i), math.radians(5 * (-1) ** i), 0)
    dp = group((.95, -1.0, 3.4), (0, 42, 0))
    w = wood("#7a4a22", "#c08a4e", .5)
    tube([(0, 0, 0), (0, 0, 2.4)], .05, w, parent=dp, smooth=False)
    ball(.2, m, (0, 0, -.1), (1, .8, 1.4), dp)
    dip(dp, (0, (1.7, -1.2, 4.0)), (on, (.25, -1.05, 1.75)), (on + .3, (.25, -1.05, 1.75)), (d, (1.5, -1.2, 3.4)))
    c, aim = camera((.2, -7.8, 2.3), (.1, 0, 1.75), 42, 2.4, (0, -.6, 1.6))
    move(c, "at", (0, (-.6, -8.1, 2.1)), (d, (.7, -7.3, 2.4)), ease="LINEAR")
    handheld(c, .012, 8)


def closed(d, lid_):
    warm()
    jar(1.35, (0, 0, 0))
    l_ = lid(1.35, (0, 0, 4.4))
    move(l_, "at", (0, (.9, -.2, 4.3)), (max(.1, lid_ - .5), (0, 0, 3.4)), (lid_, (0, 0, 2.15)), (lid_ + .6, (0, 0, 2.07)), ease="SINE", way="EASE_IN_OUT")
    move(l_, "rot", (0, (20, 14, 0)), (max(.1, lid_ - .5), (0, 0, 0)), (lid_, (0, 0, 0)), (lid_ + .6, (0, 0, -230)), ease="SINE", way="EASE_IN_OUT")
    for i, x in enumerate((-1.4, 1.4)):
        q, _ = P.germ(("#6fa83a", "#a85a8a")[i], .4, at=(x, -.7, .5))
        q.rotation_euler[2] = math.radians(60 if x < 0 else -60)
        move(q, "at", (0, (x, -.7, .5)), (lid_ + .2, (x, -.7, .5)), (d + .5, (x * 1.5, -.8, .5)), ease="SINE", way="EASE_IN")
    c, aim = camera((.2, -8.2, 2.2), (0, 0, 1.6), 42, 2.6, (0, -.8, 1.4))
    move(c, "at", (0, (.8, -8.5, 2.5)), (d, (-.4, -7.7, 2.0)), ease="LINEAR")
    handheld(c, .012, 9)


def spoiled(d, w, gone):
    """Water gets in and the germs move in."""
    warm()
    m = plain("#e39a04", .06, coat_weight=1, subsurface_weight=.4)
    c_ = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    for t, v in ((0, "#e39a04"), (w + .3, "#e39a04"), (gone + .3, "#c9b27a"), (d + 1, "#c4b27e")):
        c_.default_value = (*rgb(v), 1)
        c_.keyframe_insert("default_value", frame=t * FPS)
    g, h = jar(1.35, (0, 0, 0), .72, m)
    dr = plain("#cfe9f7", .03, coat_weight=1, emission_color=(.4, .7, 1, 1), emission_strength=.35)
    for i in range(7):
        t, x = max(.25, w - .2) + i * .3, (-.2, .15, 0, -.1, .22, -.25, .08)[i]
        o = ball(.13, dr, (x, 0, 5), (1, 1, 1.35))
        move(o, "at", (0, (x, 0, 5.2)), (t, (x, 0, 5.2)), (t + .4, (x, 0, 1.55)), ease="QUAD", way="EASE_IN")
        show(o, 0, t + .4)
    for i, (x, y, s, c) in enumerate(((-.42, -.3, .3, "#6fa83a"), (.4, -.25, .32, "#a85a8a"), (0, .1, .36, "#4f8fa8"))):
        q, _ = P.germ(c, s, at=(x, y, .9))
        t = gone - .55 + i * .25
        z = 2.35 + .35 * (i == 2)
        ks = [(0, (x, y, .9)), (t, (x, y, .9)), (t + .3, (x, y, z + .18))] + [(t + .3 + j * .16, (x, y, z + (.14 if j % 2 else 0))) for j in range(1, 9)]
        move(q, "at", *ks, ease="SINE", way="EASE_IN_OUT")
        show(q, t)
    lid(1.35, (1.55, -1.1, .02))
    c, aim = camera((.2, -8.4, 2.6), (0, 0, 1.75), 42, 2.6, (0, -.6, 1.8))
    move(c, "at", (0, (-.8, -8.7, 2.8)), (d, (.6, -7.8, 2.5)), ease="LINEAR")
    handheld(c, .012, 10)


def ask(d):
    warm()
    card("OPEN NEXT?", ["popcorn?", "onions?", "bread?"], (.05, -.95, .02), (0, 0, 3), 3.4, 2.55)
    jar(.85, (-.95, 1.5, 0))
    lid(.85, (-.95, 1.5, 1.36))
    P.bee(.55, (1.0, 1.3, 1.1), (0, 0, 24))
    c, aim = camera((-.3, -6.6, 5.6), (0, .1, .4), 42, 3.2, (0, -.9, 0), up=.04)
    move(c, "at", (0, (-.8, -6.8, 5.8)), (d, (.6, -6.3, 5.4)), ease="SINE", way="EASE_OUT")
    handheld(c, .012, 11)


SETS = {"a": dig, "b": drizzle, "c": scared, "d": shrivel, "e": sour, "f": worker, "g": peroxide, "h": wound, "i": closed, "j": spoiled, "k": ask}
