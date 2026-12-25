"""018: the Moon is leaving us, slowly."""
from . import props3d as P
from .props3d import *          # noqa: F403

GREEN = "#36ff6a"
CAPTION = {"f": 1590, "i": 1520, "j": 1570}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    sci, time_, nail, since = at("scientists", 1) - .05, at("time", 2) - .05, at("that's", 3) - .05, at("since", 4) - .05
    mirrors, back, mm = at("mirrors", 1), at("2.5", 2), at("millimeters", 2)
    cuts = {"a": (0, s[0][1], {}), "b": (s[1][0], sci, dict(m=mirrors)), "c": (sci, s[1][1], dict(z=at("lasers", 1))),
            "d": (s[2][0], time_, dict(back=back)), "e": (time_, s[2][1], dict(mm=mm)), "f": (s[3][0], nail, dict(go=at("moves", 3), cm=at("3.8", 3))),
            "g": (nail, s[3][1], dict(nails=at("fingernails", 3))), "h": (s[4][0], since, {}), "i": (since, s[4][1], dict(m2=at("2", 4))),
            "j": (s[5][0], s[5][1], {})}
    heard = [(0, "deep", .7), (.3, "creak", .5), (1.6, "creak", .4), (s[1][0], "deep", .5), (mirrors, "glass", .5), (at("lasers", 1), "laser", .8), (sci, "hum", .25),
             (s[2][0], "laser", .6), (back, "laser", .5), (back + .05, "ding", .5), (time_, "swish", .4), (mm, "tick", .6), (at("moves", 3), "creak", .5),
             (at("3.8", 3), "ding", .4), (at("fingernails", 3), "creak", .5), (s[4][0], "swish", .3), (since + .2, "ratchet", .5), (at("2", 4), "clunk", .5),
             (s[5][0], "deep", .4)]
    heard += [(s[2][0] + i * .25, "tick", .45) for i in range(1, 10)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def sun(x=-5, y=-5, z=5, p=950):
    lamp((x, y, z), (0, 0, 2.4), .7, p, "#fff0dc")
    lamp((-x, 1, 1), (0, 0, 2.4), 1.6, p * .2, "#7fa0ff")


def suitcase(at, s=1.0, parent=None):
    g, c, k = group(at, parent=parent), paint("#8a4a2a", .45), brass()
    g.scale = (s, s, s)
    box(.9, .3, .6, c, parent=g, bevel=.06)
    for x in (-.27, .27):
        box(.08, .32, .62, plain("#5a2c18", .5), (x, 0, -.01), parent=g, bevel=.02)
        box(.1, .03, .09, k, (x, -.17, .36), parent=g, bevel=.01)
    tube([(-.15, 0, .58), (-.14, 0, .72), (.14, 0, .72), (.15, 0, .58)], .028, plain("#3a1c10", .5), parent=g, smooth=False)
    for x, z, w, r_, q in ((-.08, .32, .2, 12, "#d9b23c"), (.05, .14, .18, -14, "#3b7d8c")):
        box(w, .008, .13, plain(q, .6), (x, -.155, z), (0, r_, 0), g, 0)
    return g


def leaving(d):
    """Off it goes, luggage and all."""
    space(d, 1)
    globe(1.75, (-1.2, .2, .3), lon=-40)
    g = group((.0, -.2, 2.9))
    P.moon(.82, (0, 0, 0), g, (20, 0, 40))
    suitcase((.62, -.75, -.95), .62, g)
    for x in (-.17, .17):
        tube([(.62 + x * .55, -.75, -.55), (.62 + x * .2, -.72, -.38)], .02, plain("#8f8b83"), parent=g, smooth=False)
    tube([(0, 0, .8), (0, 0, 9)], .012, steel("#c9ced4"), parent=g, smooth=False)
    move(g, "at", (0, (-.05, -.2, 2.95)), (d, (.75, -.1, 4.1)), ease="SINE", way="EASE_IN_OUT")
    for i in range(int(d * 2) + 2):
        key(g, "rot", i / 2, (0, 3 if i % 2 else -3, 0), "SINE", "EASE_IN_OUT")
    sun()
    c, aim = camera((.6, -9.4, 2.1), (0, 0, 2.5), 40, 2.4, (.2, -.7, 3))
    move(c, "at", (0, (-.5, -8.6, 1.9)), (d, (.8, -9.8, 2.5)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .02, 1)


def lunar():
    m = K.Mat("dust", "#8d8a84", .97)
    v = m.node("ShaderNodeTexVoronoi")
    v.feature = "SMOOTH_F1"
    v.inputs["Scale"].default_value = .7
    m.link(m.coords(), v.inputs["Vector"])
    m.color(m.ramp(m.noise(1.1, 4, .6), (.3, "#6c6965"), (.7, "#a9a59d"))).bump(m.ramp(v.outputs[0], (0, 0.0), (.22, .1), (.3, 1.0), (.42, .6)), .9, .2)
    cyl(12, .5, m.m, (0, 0, -.5))
    r, st = random.Random(6), clay("#7f7c76", .95)
    a = ball(.3, st, (0, 0, -30), lump=.4, seed=4)
    for i in range(40):
        x, y = r.uniform(-7, 7), r.uniform(-1.5, 9)
        if abs(x) > 2 or y > 2.4:
            copy(a, (x, y, 0), (0, 0, r.random() * 360), .3 + r.random() ** 3 * 1.6)


def reflector(at, rot=(-32, 0, 0), s=1.0):
    """The mirror box Apollo left behind."""
    g = group(at, rot)
    g.scale = (s, s, s)
    box(1.9, .16, 1.9, plain("#d6d3cb", .4), parent=g, bevel=.03)
    for i in range(6):
        for j in range(6):
            x, z = -.75 + i * .3, .2 + j * .3
            cyl(.125, .03, steel("#8d949c", .3), (x, -.07, z), (90, 0, 0), g, bevel=0, n=24)
            cyl(.1, .04, plain("#dff2ff", .02, 1), (x, -.08, z), (90, 0, 0), g, bevel=.01, n=24)
    for x in (-.7, .7):
        tube([(x, .1, 1.3), (x, 1.0, -.2)], .035, steel(), parent=g, smooth=False)
    return g


def apollo(d, m):
    space(d, 3, 260)
    lunar()
    reflector((.75, -.3, .05), (-26, 0, -14), .95)
    g, a, b = P.astronaut(1.2, (-.85, .1, 0), (0, 0, 16))
    move(b, "rot", (0, (0, 28, 0)), (max(.05, m - .5), (0, 28, 0)), (m + .1, (-30, -62, 0)), ease="SINE", way="EASE_IN_OUT")
    e = globe(.42, (1.15, 6, 5.4), lon=-60)
    sun(-5, -4, 5, 900)
    c, aim = camera((.3, -8.6, 1.3), (0, 0, 1.75), 42, 2.4, (.2, -.5, 1.2))
    move(c, "at", (0, (-.9, -8.8, 1.1)), (d, (.7, -7.8, 1.5)), ease="LINEAR")
    handheld(c, .015, 2)


def shoot(d, z):
    """The laser goes up."""
    space(d, 5, 300)
    ground("#2b3a2c", "#46583f", 11, 0, .6)
    w = plain("#e5e3dc", .5)
    cyl(.95, 1.0, w, (-.55, 0, 0), bevel=.03)
    dome = ball(.95, plain("#cfd3d6", .3, .3), (-.55, 0, 1.0))
    box(.3, .5, 1.05, plain("#10161c", .5), (-.42, -.62, 1.15), (-34, 14, 0), bevel=0)
    cyl(.13, .9, steel(), (-.45, -.5, 1.2), (12, 14, 0))
    m = P.moon(.62, (.75, .5, 5.0), rot=(10, 0, 30))
    a, b = Vector((-.24, -.35, 2.05)), Vector((.62, .15, 4.5))
    beam = light_mat(GREEN, 6)
    draw(tube([a, b], .028, beam, smooth=False), max(.02, z), z + .22)
    lp = lamp((-.2, -1.0, 2.4), (-.4, -.3, 1.2), .3, 0, GREEN, seen=False)
    power_key(lp, (0, 0), (z, 0), (z + .1, 60), (d, 60))
    l2 = lamp((.45, -.5, 4.2), (.7, .4, 5), .2, 0, GREEN, seen=False)
    power_key(l2, (0, 0), (z + .15, 0), (z + .25, 26), (d, 26))
    n = clay("#1f3a2a", .9)
    for i, (x, y, h) in enumerate(((1.6, 1.0, 1.2), (2.1, 1.8, 1.5), (-2.3, 1.4, 1.3))):
        pine(h, n, at=(x, y, 0), seed=i)
    house(.55, (1.25, -.6, 0), (0, 0, -20), lit=5)
    sun(-5, -5, 5, 520)
    c, aim = camera((.3, -9.4, 1.3), (0, 0, 2.55), 40, 2.8, (-.3, -.5, 1.8))
    move(c, "at", (0, (.9, -9.6, 1.1)), (d, (-.5, -9.0, 1.5)), ease="LINEAR")
    handheld(c, .018, 3)


def stopwatch(d, back):
    """There and back while the hand runs 2.5 seconds."""
    space(d, 7, 300)
    e = globe(.62, (-1.45, .4, 4.45), lon=20)
    m = P.moon(.34, (1.6, .4, 4.75))
    a, b = Vector((-.85, .3, 4.57)), Vector((1.25, .3, 4.7))
    p = ball(.07, light_mat(GREEN, 9), a, (2.2, 1, 1))
    move(p, "at", (0, a), (back / 2, b), (back, a), ease="LINEAR")
    show(p, 0, back + .15)
    t = tube([a, b], .008, light_mat(GREEN, 1.2), smooth=False)
    g = group((0, -.8, 1.95))
    st = steel("#c3c8cd", .16)
    cyl(1.3, .3, st, (0, .1, 0), (90, 0, 0), g, bevel=.06)
    cyl(1.12, .02, plain("#f4efe2", .6), (0, -.2, 0), (90, 0, 0), g, bevel=0)
    cyl(.16, .3, st, (0, 0, 1.3), parent=g)
    cyl(.26, .16, st, (0, 0, 1.56), parent=g, bevel=.04)
    k = plain("#17191c", .6)
    for i in range(20):
        q = group((0, -.225, 0), (0, i * 18, 0), g)
        box(.022 if i % 4 else .045, .008, .1 if i % 4 else .18, k, (0, 0, .88), parent=q, bevel=0)
        if i % 4 == 0:
            text(str(i // 4), .27, k, (.68 * math.sin(math.radians(i * 18)), -.225, .68 * math.cos(math.radians(i * 18))), (90, 0, 0), .003, "Anton-Regular", g)
    h = group((0, -.25, 0), parent=g)
    box(.035, .015, 1.05, paint("#c4281c", .3), (0, 0, -.2), parent=h, bevel=0)
    cyl(.07, .05, k, (0, -.23, 0), (90, 0, 0), g)
    move(h, "rot", (0, (0, 0, 0)), (back, (0, 180, 0)), (d + .5, (0, 180, 0)), ease="LINEAR")
    s = board("2.5 seconds", (0, -1.5, .02), w=2.3, h=.55, size=.38, posts=False, high=0)
    move(s, "at", (0, (0, -1.5, -2)), (max(.01, back - .1), (0, -1.5, -2)), (back + .25, (0, -1.5, .0)), ease="CUBIC", way="EASE_OUT")
    sun(-4, -6, 6, 900)
    c, aim = camera((.4, -9.6, 2.6), (0, 0, 2.5), 40, 2.8, (0, -1.0, 2.2))
    move(c, "at", (0, (-.7, -9.8, 2.8)), (d, (.7, -9.2, 2.4)), ease="LINEAR")
    handheld(c, .015, 4)


def caliper(d, mm):
    """The distance, to a few millimetres."""
    table(back=("#141c2b", "#33466a"))
    P.ruler((0, -.2, .55), 5, 5.4, .95)
    red = paint("#c23b2a", .35)
    for x, w in ((-.0, .3),):
        g = group((x, -.42, 0))
        box(.3, .05, 1.0, light_mat(GREEN, .9), (0, .02, .5), parent=g, bevel=0)
        for q in (-.16, .16):
            box(.03, .1, 1.6, red, (q, 0, .3), parent=g, bevel=.008)
        move(g, "at", (0, (-1.6, -.42, 0)), (max(.2, mm - .9), (.5, -.42, 0)), (mm - .1, (.0, -.42, 0)), (d, (.0, -.42, 0)), ease="SINE", way="EASE_IN_OUT")
        s = board("a few mm", (0, -.05, 1.95), w=1.75, h=.5, size=.35, posts=False, high=0, parent=g)
    P.moon(.5, (1.6, .8, 2.75), rot=(10, 0, 30))
    globe(.62, (-1.5, .9, 2.65), lon=20)
    for x, z in ((1.6, 3.2), (-1.5, 3.25)):
        tube([(x, .85, z), (x, .85, 9)], .01, steel("#c9ced4"), smooth=False)
    lamp((-4, -4, 6), (0, 0, 1), .9, 560, "#ffe2bd")
    lamp((4, 0, 4), (0, 0, 1), 1.6, 240, "#8fb0e6")
    c, aim = camera((.3, -7.6, 2.4), (0, 0, 1.55), 42, 3, (0, -.4, 1.1), up=.04)
    move(c, "at", (0, (-1.0, -7.9, 2.6)), (d, (.4, -6.7, 2.2)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .012, 5)


def year(d, go, cm):
    space(d, 9, 300)
    P.ruler((0, -.3, .75), 5, 5.6, .95)
    g = group((-2.5, -.35, 2.3))
    P.moon(.58, (0, .3, .05), g, (0, 0, 20))
    slab([(0, 0), (-.17, .36), (.17, .36)], .05, paint("#d8402f", .35), (0, -.12, -.86), (90, 0, 0), g)
    e = max(cm + .55, go + .5)
    for x0 in (0,):
        move(g, "at", (0, (-2.5, -.35, 2.3)), (go, (-2.5, -.35, 2.3)), (e, (1.3, -.35, 2.3)), (d, (1.3, -.35, 2.3)), ease="SINE", way="EASE_IN_OUT")
    move(g.children[0], "rot", (go, (0, 0, 20)), (e, (0, 150, 20)), ease="SINE", way="EASE_IN_OUT")
    globe(1.0, (-1.3, 2.6, 4.6), lon=-40)
    b = board("1 YEAR = 3.8 cm", (0, -.9, .02), w=2.9, h=.58, size=.39, posts=False, high=0)
    move(b, "at", (0, (0, -.9, -2.5)), (max(.02, cm - .3), (0, -.9, -2.5)), (cm + .2, (0, -.9, .02)), ease="CUBIC", way="EASE_OUT")
    sun(-4, -6, 6, 950)
    c, aim = camera((-.2, -8.8, 2.2), (0, 0, 2.05), 40, 2.8, (0, -.4, 1.8))
    move(c, "at", (0, (-1.1, -8.6, 2.0)), (d, (.7, -8.8, 2.4)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .015, 6)


def finger(d, nails):
    """A clay finger whose nail keeps pace with the Moon."""
    table(back=("#141c2b", "#33466a"))
    sk = K.Mat("skin", "#c98a62", .5)
    sk.set("Subsurface Weight", .25)
    sk.bump(sk.noise(7, 4, .6, (1, 1, .4)), .22, .03)
    blob([(0, 0, -.6, .82, 1, .95, 1.6), (0, 0, .5, .78, 1, .95, 1.3), (0, .02, 1.35, .74, 1, .9, 1.2), (0, .05, 1.95, .66, .98, .85, 1.1)], sk.m, .05, (-.45, .2, 0))
    nl = plain("#f0cdb8", .18, coat_weight=1)
    tip = plain("#f7efe6", .25)
    g = group((-.45, -.5, 1.5), (7, 0, 0))
    out = [(.44 * math.cos(math.radians(a)), .42 * math.sin(math.radians(a))) for a in range(180, 361, 12)] + [(.44 * math.cos(math.radians(a)), .5 + .24 * math.sin(math.radians(a))) for a in range(0, 181, 12)]
    slab(out, .1, nl, (0, 0, 0), (90, 0, 0), g, .035)
    t = slab([(-.42, -.1)] + [(-.42 * math.cos(math.radians(a)) * (1 + .12 * math.sin(math.radians(2 * a)) ** 2), .16 + .32 * math.sin(math.radians(a)) ** .8) for a in range(0, 181, 9)] + [(.42, -.1)], .09, tip, (0, .01, .42), (90, 0, 0), g, .03)
    move(t, "at", (0, (0, .015, .36)), (d, (0, .0, .86)), ease="LINEAR")
    r = group((1.05, -.2, .0))
    k = plain("#17130f", .7)
    box(.62, .1, 3.3, wood("#b98a4e", "#e6c48c", .5), parent=r, bevel=.02)
    for i in range(31):
        w = .3 if i % 10 == 0 else (.2 if i % 5 == 0 else .13)
        box(w, .004, .012, k, (-.31 + w / 2, -.053, .1 + i * .1), parent=r, bevel=0)
        if i % 10 == 0:
            text(str(i // 10), .22, k, (.12, -.053, .12 + i * .1), (90, 0, 0), .002, "SpaceMono-Bold", r)
    m = P.moon(.46, (1.05, .3, 3.3), rot=(0, 0, 30))
    move(m, "at", (0, (1.05, .1, 3.75)), (d, (1.05, .1, 4.2)), ease="LINEAR")
    lamp((-3.5, -4.5, 5), (0, 0, 1.8), .8, 520, "#ffe2bd")
    lamp((4, -1, 4), (0, 0, 1.8), 1.6, 260, "#8fb0e6")
    c, aim = camera((.2, -7.8, 2.3), (.1, 0, 2.1), 42, 2.4, (-.3, -.5, 2.0))
    move(c, "at", (0, (-.5, -8.0, 2.1)), (d, (.7, -7.2, 2.5)), ease="LINEAR")
    handheld(c, .012, 7)


def wave(d):
    """Nobody needs to wave yet."""
    space(d, 11)
    globe(2.3, (0, .4, -.55), lon=-20)
    g, a, b = figure(.85, (-.35, .1, 1.72), (0, 0, 18), coat="#b8452f", hood=False)
    n = int(d * 5) + 1
    for i in range(n):
        key(a, "rot", i / 5, (0, -150 + (18 if i % 2 else -18), 0), "SINE", "EASE_IN_OUT")
    h = group((0, 0, -.62), parent=a)
    box(.34, .02, .3, plain("#f3efe4", .8), (.16, 0, -.2), parent=h, bevel=0)
    m = P.moon(.55, (1.05, 1.2, 4.75), rot=(10, 0, 30))
    move(m, "at", (0, (1.0, 1.2, 4.7)), (d, (1.12, 1.2, 4.82)), ease="LINEAR")
    sun(-5, -5, 5, 900)
    c, aim = camera((.4, -9.2, 2.4), (.1, 0, 2.7), 42, 2.6, (-.3, -.1, 2.8))
    move(c, "at", (0, (.9, -9.4, 2.2)), (d, (-.4, -8.8, 2.6)), ease="LINEAR")
    handheld(c, .015, 8)


def metres(d, m2):
    """Two metres of tape since 1969."""
    space(d, 13, 300)
    lunar()
    case = group((-1.45, -1.0, .1))
    box(.9, .55, .85, paint("#d9a21f", .3), parent=case, bevel=.1)
    cyl(.27, .03, plain("#1c1c1c", .5), (0, -.27, .43), (90, 0, 0), case)
    text("1969", .19, plain("#f3e6c2", .6), (0, -.31, .43), (90, 0, 0), .003, "Anton-Regular", case)
    t = group((-1.0, -1.0, .2))
    s = box(3.0, .02, .36, plain("#efc53a", .4), (1.5, 0, 0), parent=t, bevel=0)
    k = plain("#17130f", .7)
    marks = []
    for i in range(1, 21):
        x, big = i * .14, i % 10 == 0
        marks.append((x, box(.016, .006, .3 if big else (.2 if i % 5 == 0 else .12), k, (x, -.013, .02), parent=t, bevel=0)))
        if big:
            marks.append((x, text(f"{i // 10} m", .2, plain("#a8261c", .7), (x - .19, -.014, .24), (90, 0, 0), .002, "SpaceMono-Bold", t)))
    s.data.transform(Matrix.Translation((1.5, 0, 0)))
    s.location.x = 0
    e = max(1.0, m2 + .1)
    f = lambda u: .02 + .98 * u  # noqa: E731
    move(s, "scale", (0, (f(0), 1, 1)), (.15, (f(0), 1, 1)), (e, (1, 1, 1)), ease="LINEAR")
    for x, o in marks:
        show(o, .15 + (e - .15) * (x + .05) / 3.0)
    m = group((-1.0, -1.0, .1))
    P.moon(.78, (.0, .55, 1.5), m, (10, 0, 30))
    box(.06, .1, .5, steel(), (0, -.02, .05), parent=m, bevel=0)
    move(m, "at", (0, (-1.0, -1.0, .1)), (.15, (-1.0, -1.0, .1)), (e, (2.0, -1.0, .1)), ease="LINEAR")
    move(m.children[0], "rot", (.15, (10, 0, 30)), (e, (10, 80, 30)), ease="LINEAR")
    globe(.9, (-1.2, 6, 5.6), lon=-40)
    sun(-4, -6, 6, 900)
    c, aim = camera((-.8, -9.2, 1.8), (-.2, 0, 1.75), 40, 2.8, (0, -1, 1))
    move(c, "at", (0, (-1.4, -8.6, 1.6)), (d, (.5, -9.4, 2.0)), ease="SINE", way="EASE_IN_OUT")
    move(aim, "at", (0, (-.4, 0, 1.7)), (d, (.25, 0, 1.8)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .015, 9)


def ask(d):
    space(d, 15, 300)
    lunar()
    card("ASK THE MOON", ["moonquakes?", "eclipses?", "the dark side?"], (.05, -1.5, 1.25), (66, 0, 2), 3.2, 2.45)
    for x in (-1.15, 1.15):
        cyl(.05, 1.7, steel(), (x, -1.2, 0))
    P.astronaut(1.15, (-1.0, .9, 1.35), (0, 0, 20))
    box(1.4, 1.0, 1.35, plain("#8b877f", .9), (-1.0, .9, 0), bevel=.1)
    globe(.55, (1.25, 4, 5.2), lon=-60)
    sun(-4, -7, 6, 900)
    c, aim = camera((0, -9.4, 2.4), (0, 0, 1.95), 42, 3, (0, -1.7, 1.3), up=.03)
    move(c, "at", (0, (-.8, -9.6, 2.6)), (d, (.6, -9.0, 2.2)), ease="SINE", way="EASE_OUT")
    handheld(c, .015, 10)


SETS = {"a": leaving, "b": apollo, "c": shoot, "d": stopwatch, "e": caliper, "f": year, "g": finger, "h": wave, "i": metres, "j": ask}
