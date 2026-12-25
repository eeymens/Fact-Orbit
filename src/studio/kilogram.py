"""021: the kilogram lost weight. Twelve shots on miniature sets."""
import math

from .kit3d import *            # noqa: F403
from . import kit3d as K


def plan(at, s):
    a1, a2, a3 = at("decided", 0) + .35, at("opening", 1) + .25, at("came", 2) + .2
    a4, a5, a6 = at("if", 3), at("now", 4), at("and", 4)
    k = [at(w, 1) for w in ("three", "different", "keys")]
    copy, fifty, light = at("copies", 2), at("50", 2), at("lighter", 2)
    never, every, heavy = at("never", 3) + .05, at("everything", 3), at("heavier", 3)
    const, floor = at("constant", 4), at("floor", 4)
    cuts = {
        "a": (0, a1, {}), "b": (a1, s[0][1], {}),
        "c": (s[1][0], a2, {}), "d": (a2, s[1][1], dict(k1=k[0], k2=k[1], k3=k[2])),
        "e": (s[2][0], a3, dict(copy=copy)), "f": (a3, s[2][1], dict(fifty=fifty, lighter=light)),
        "g": (s[3][0], a4, dict(hit=never)), "h": (a4, s[3][1], dict(every=every, heavy=heavy)),
        "i": (s[4][0], a5, {}), "j": (a5, a6, dict(on=const)), "k": (a6, s[4][1], dict(hit=floor)),
        "l": (s[5][0], s[5][1], dict(q=at("give", 5))),
    }
    heard = [(.05, "glass", .5), (a1 + .3, "glass", .25), (s[1][0] - .05, "boom", .7)]
    heard += [(t - .12, "key", .9) for t in k] + [(t + .02, "clunk", .8) for t in k]
    heard += [(copy, "clink", .9), (copy + .06, "creak", .4), (fifty - .1, "creak", .5), (fifty + .15, "tick", .7), (light, "tick", .5)]
    heard += [(never, "stamp", 1.2), (never + .16, "paper", .5), (every - .3, "swish", .5), (heavy, "creak", .8), (heavy + .04, "boom", .5)]
    heard += [(s[4][0], "sea", .7), (const - .26, "zap", .5), (const - .1, "zap", .4), (const, "hum", .5)]
    heard += [(floor, "crash", 1.3), (floor + .22, "clink", .35), (s[5][0], "paper", .5)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .35) for i in range(3) for j in range(5)]
    return cuts, heard


# ---------- the star ----------
def kilo(at=(0, 0, 0), s=1.0, parent=None, rot=(0, 0, 0), mat=None):
    """39 mm tall and 39 mm wide in real life; 1 unit here."""
    o = cyl(.5, 1, mat or platinum(), at, rot, parent, bevel=.022, n=128)
    o.scale = (s, s, s)
    return o


def bell(r, h, mat, at=(0, 0, 0)):
    """A glass bell jar with a knob."""
    p = [(r * 1.06, 0), (r * 1.06, .03), (r, .06), (r, h - r * .75)]
    p += [(r * math.cos(a), h - r * .75 + r * .75 * math.sin(a)) for a in [i / 14 * math.pi / 2 for i in range(1, 14)]]
    p += [(r * .06, h + .005), (r * .05, h + .06)]
    for o in (lathe(p, mat, at), ball(r * .11, mat, (at[0], at[1], at[2] + h + .06 + r * .09))):
        o.visible_shadow = o.visible_diffuse = False           # clean glass, and four times faster


def jar_set():
    cyl(6, .3, wood(), (0, 0, -.62), bevel=.05)
    cyl(1.95, .16, wood("#160b06", "#3a1d0f"), (0, 0, -.32), bevel=.05)
    cyl(1.72, .12, brass(), (0, 0, -.16), bevel=.03)
    cyl(.8, .04, plain("#d8dde0", .08), (0, 0, -.04), bevel=.01)
    kilo()
    g = glass()
    bell(.86, 1.75, g)
    bell(1.18, 2.25, g)
    bell(1.52, 2.8, g)
    box(30, .1, 20, plain("#10161b", .9), (0, 9, -3))
    # plaque on the front of the base
    plate = box(1.5, .05, .52, brass("#b98a35", .3), (0, -2.02, -.32), (-14, 0, 0), bevel=.012)
    card = strip((-.6, -6.2, 2.6), (0, -2, 0), 2.6, 1.6, 60, "#ffe6c4")
    only(card, plate)
    text("1 kg", .4, plain("#150d06", .6), (0, -2.06, -.055), (76, 0, 0), .006, "DMSerifDisplay-Regular")


def jar(d):
    jar_set()
    room(.9)
    lamp((-4.5, -1.5, 5), (0, 0, .4), 1.6, 700, "#ffe2b8").visible_glossy = False
    lamp((4.5, 2.5, 3), (0, 0, .6), 2.2, 450, "#8fb8ff").visible_glossy = False
    s = strip((-3, -4, .4), (0, 0, .5), .35, 3.4, 130)
    move(s, "at", (0, (-5.5, -2.2, .4)), (d, (-1.2, -5.8, .4)), ease="LINEAR")
    c, aim = camera((.7, -7.2, 1.7), (0, 0, .75), 62, 1.6, (0, -.45, .6))
    move(c, "at", (0, (1.5, -5.4, 1.15)), (d + .4, (-.3, -6.6, 1.7)), ease="SINE", way="EASE_OUT")
    move(aim, "at", (0, (0, 0, .62)), (d + .4, (0, 0, .7)))
    handheld(c)


def plaque(d):
    jar_set()
    room(.9)
    lamp((-3.5, -5, 3), (0, -2, 0), 1.2, 330, "#ffe2b8").visible_glossy = False
    lamp((4.5, 2.5, 3), (0, 0, .6), 2.2, 400, "#8fb8ff").visible_glossy = False
    c, aim = camera((-.9, -5.6, .55), (0, -1.6, .25), 58, 1.4, (0, -.5, .5), up=.2)
    move(c, "at", (0, (-.9, -5.4, .5)), (d, (-.35, -5.0, .42)), ease="LINEAR")
    foc = c.data.dof.focus_object
    move(foc, "at", (0, (0, -.5, .5)), (.22, (0, -.5, .5)), (.62, (0, -2.05, -.05)))
    handheld(c, .008, 3)


# ---------- the vault ----------
def door(parent=None):
    g = group(parent=parent)
    st, dk = steel("#7d868f", .34, .12), steel("#3c4349", .45, .1)
    cyl(2.3, .5, st, (0, 0, 0), (90, 0, 0), g, bevel=.08, n=128)
    cyl(1.9, .1, dk, (0, -.48, 0), (90, 0, 0), g, bevel=.03, n=128)
    for i in range(16):
        a = i / 16 * math.tau
        ball(.085, st, (2.1 * math.cos(a), -.5, 2.1 * math.sin(a)), (1, .7, 1), g)
    return g, st, dk


def wheel(g, y=-.62, z=0.0, r=.95):
    w, b = group((0, y, z), parent=g), brass()
    torus(r, .07, b, (0, -.32, 0), (90, 0, 0), w)
    for i in range(5):
        a = i / 5 * math.tau
        tube([(0, -.2, 0), (r * math.cos(a), -.32, r * math.sin(a))], .045, b, parent=w, smooth=False)
    cyl(.2, .5, b, (0, .12, 0), (90, 0, 0), w, bevel=.05)
    return w


def concrete(c="#6c6a64"):
    m = K.Mat("concrete", c, .85)
    n = m.noise(1.6, 12, .68)
    m.color(m.ramp(n, (.3, "#3d3c39"), (.72, c)))
    return m.bump(m.noise(14, 9, .7), .35, .05).m


def vault(d):
    con = concrete()
    # a wall with a round hole
    lathe([(2.45, 0), (2.7, 0), (14, 0)], con, (0, 0, 0)).rotation_euler = (math.radians(90), 0, 0)
    torus(2.5, .16, steel("#59626a", .4), (0, -.02, 0), (90, 0, 0))
    g, st, dk = door()
    g.location = (0, -.12, 0)
    w = wheel(g)
    move(w, "rot", (0, (0, 0, 0)), (d, (0, 50, 0)), ease="SINE")
    box(30, 30, .2, con, (0, -14, -3.3))
    text("PARIS", 1.05, paint("#d9cfa8", .7), (0, -.03, 3.72), (90, 0, 0), .008, "Anton-Regular", spacing=1.25)
    tube([(-3.1, -.3, -4), (-3.1, -.3, 8)], .13, paint("#7a2f24", .5, True), smooth=False)
    tube([(-3.55, -.3, -4), (-3.55, -.3, 8)], .08, paint("#3b5a57", .5, True), smooth=False)
    room(.5)
    lamp((.4, -3.2, 6.4), (0, 0, 0), .7, 620, "#ffd49a", 130)
    lamp((-6, -7, 1), (0, 0, 0), 2, 170, "#7fa6d9")
    c, aim = camera((1.6, -13, .3), (0, 0, .75), 42, 2.0, (0, -.7, 0))
    move(c, "at", (0, (2.6, -14.5, -.6)), (d + .3, (1.2, -11.2, .2)), ease="LINEAR")
    handheld(c, .02, 5)


def a_key(mat, n=3):
    """An old key pointing into the door (+y)."""
    g = group()
    torus(.24, .055, mat, (0, -1.0, 0), (0, 90, 0), g)
    cyl(.055, .95, mat, (0, -.76, 0), (-90, 0, 0), g, bevel=.01, n=32)
    cyl(.09, .09, mat, (0, -.72, 0), (-90, 0, 0), g, bevel=.02, n=32)
    for i in range(n):
        box(.05, .08, .16 + .05 * (i % 2), mat, (0, .0 + i * .1, .05), parent=g, bevel=.006)
    return g


def keys(d, k1, k2, k3):
    g, st, dk = door()
    plate, hole = steel("#a08c5a", .3), plain("#050505", .9)
    for i, (t, m) in enumerate(((k1, brass()), (k2, steel("#c9ced4", .18)), (k3, plain("#b8673f", .25, 1)))):
        x, z = (i - 1) * 1.02, (.12, -.12, .12)[i]
        cyl(.36, .06, plate, (x, -.57, z), (90, 0, 0), bevel=.02)
        cyl(.1, .02, hole, (x, -.632, z), (90, 0, 0), bevel=0, n=32)
        box(.07, .02, .24, hole, (x, -.642, z - .26), bevel=0)
        q = a_key(m)
        move(q, "at", (max(0, t - .5), (x, -2.4 - .5 * i, z)), (t - .12, (x, -.72, z)), ease="CUBIC", way="EASE_IN_OUT")
        move(q, "rot", (0, (0, 180, 0)), (t - .06, (0, 180, 0)), (t + .2, (0, 90, 0)), ease="BACK", way="EASE_OUT")
    text("1", .2, plain("#111111", .7), (-1.02, -.6, .62), (90, 0, 0), .004, "SpaceMono-Bold")
    text("2", .2, plain("#111111", .7), (0, -.6, .38), (90, 0, 0), .004, "SpaceMono-Bold")
    text("3", .2, plain("#111111", .7), (1.02, -.6, .62), (90, 0, 0), .004, "SpaceMono-Bold")
    room(1.3)
    lamp((-3.2, -5, 3.6), (0, -.5, 0), .9, 620, "#ffd49a")
    lamp((4.2, -3.5, -.5), (0, -.6, 0), 1.8, 260, "#7fa6d9")
    c, aim = camera((-3.4, -5.4, 2.0), (-.02, -.9, 0), 40, 2.4, (0, -1.0, 0))
    move(c, "at", (0, (-3.9, -4.9, 2.3)), (d, (-2.7, -5.9, 1.7)), ease="LINEAR")
    handheld(c, .012, 8)


# ---------- the balance ----------
def tag_card(word, at, rot, c="#a8261c"):
    g = group(at, rot)
    box(.95, .012, .42, paper(), (0, 0, -.21), parent=g, bevel=0)
    text(word, .165, plain(c, .8), (0, -.009, 0), (90, 0, 0), .001, "SpaceMono-Bold", g)
    return g


def pan(x, tilt=0.0):
    """One hanging pan. Returns its group; origin at the beam's end."""
    g, b = group((x, 0, 0)), brass()
    for i in range(3):
        a = i / 3 * math.tau + math.pi / 2
        tube([(0, 0, 0), (.92 * math.cos(a), .92 * math.sin(a), -2.5)], .013, b, parent=g, smooth=False)
    lathe([(0, -2.62), (.6, -2.6), (.95, -2.5), (.98, -2.47)], b, parent=g, thick=.03)
    return g


def balance(d, copy):
    b, L = brass(), 1.62
    cyl(9, .3, wood(), (0, 0, -.3), bevel=.05)
    box(4.7, 1.9, .24, wood("#1a0d07", "#4a2715"), (0, .35, 0), bevel=.06)
    cyl(.13, 3.7, b, (0, .5, .2), bevel=.02)
    lathe([(.5, .24), (.42, .34), (.2, .5), (.14, .8)], b, (0, .5, 0))
    beam = group((0, .1, 3.85))
    tube([(-L, 0, 0), (-.7, 0, .1), (0, 0, .2), (.7, 0, .1), (L, 0, 0)], .06, b, parent=beam)
    ball(.14, b, (0, 0, .2), parent=beam)
    ptr = tube([(0, -.02, .1), (0, -.02, -1.7)], .018, plain("#a8261c", .4), parent=beam, smooth=False)
    hits = [(0, 0), (copy - .1, 0), (copy + .12, 5), (copy + .4, -2.6), (copy + .7, 1.4), (copy + 1.0, -.6), (d + .3, .8)]
    move(beam, "rot", *[(max(t, 0), (0, a, 0)) for t, a in hits], ease="SINE", way="EASE_IN_OUT")
    left, right = pan(-L), pan(L)
    for g, s in ((left, 1), (right, -1)):
        move(g, "at", *[(max(t, 0), (-s * L, .1, 3.85 + s * L * math.sin(math.radians(a)))) for t, a in hits], ease="SINE", way="EASE_IN_OUT")
    kilo((0, 0, -2.6), .88, left)
    k2 = kilo((0, 0, -2.6), .88, right, mat=steel("#c4c0b8", .2))
    move(k2, "at", (0, (0, 0, 1.0)), (copy - .35, (0, 0, -1.2)), (copy, (0, 0, -2.6)), ease="QUAD", way="EASE_IN")
    tag_card("ORIGINAL", (-L + .12, -1.25, .52), (-12, 0, 0))
    tag_card("COPY", (L - .12, -1.25, .52), (-12, 0, 0), "#1d4c66")
    box(30, .1, 20, plain("#2c4646", .9), (0, 8, -3))
    lamp((0, 4, 5), (0, 8, 2.5), 2, 520, "#e8c28a").visible_glossy = False
    room(.8)
    lamp((-4.5, -4, 6), (0, 0, 2), 1.6, 620, "#ffe0b0")
    lamp((5, 3, 4), (0, 0, 2), 2, 480, "#86b0e8")
    c, aim = camera((-1.2, -10, 2.4), (0, 0, 1.75), 45, 1.8, (0, -.4, 1.6))
    move(c, "at", (0, (-1.7, -11.9, 1.4)), (d + .3, (.5, -11.1, 2.5)), ease="LINEAR")
    handheld(c, .015, 2)


def dial(d, fifty, lighter):
    cream, ink, red = paper("#f1e8d0"), plain("#17130f", .8), plain("#a8261c", .35)
    R = 2.12
    cyl(R + .28, .5, brass("#a87c33", .3), (0, .12, 0), (90, 0, 0), bevel=.08, n=128)
    cyl(R + .06, .06, cream, (0, -.36, 0), (90, 0, 0), bevel=0, n=128)
    ang = lambda v: math.radians(90 + v * .98)  # noqa: E731   0 is up, -50 is to the right
    for v in range(-100, 101, 5):
        a, big = ang(v), v % 25 == 0
        r0, r1 = 1.62, 1.36 if big else 1.5
        tube([(r0 * math.cos(a), -.425, r0 * math.sin(a)), (r1 * math.cos(a), -.425, r1 * math.sin(a))],
             .016 if big else .008, ink, smooth=False)
        if v % 50 == 0:
            text(f"{v:+d}".replace("-", "\u2212") if v else "0", .3, red if v == -50 else ink,
                 (1.86 * math.cos(a), -.425, 1.86 * math.sin(a)), (90, 0, 0), .002, "Poppins-SemiBold")
    text("\u00b5g", .42, ink, (-.62, -.425, .62), (90, 0, 0), .002, "DMSerifDisplay-Regular")
    n = group((0, -.5, 0))
    m = tube([(0, 0, -.35), (0, 0, 1.44)], .024, red, parent=n, smooth=False)
    cyl(.12, .12, brass(), (0, -.42, 0), (90, 0, 0), bevel=.03)
    deg = lambda v: (0, -v * .98, 0)  # noqa: E731
    move(n, "rot", (0, deg(0)), (max(.02, fifty - .25), deg(3)), (fifty + .15, deg(-58)), (fifty + .4, deg(-46)),
         (fifty + .62, deg(-52)), (lighter, deg(-50)), (d + .2, deg(-50.6)), ease="SINE", way="EASE_IN_OUT")
    box(30, .1, 20, wood("#160b06", "#4a2715"), (0, .4, -9))
    room(.8)
    lamp((-3.6, -4.2, 4), (0, 0, 0), 1.3, 420, "#ffe5bf").visible_glossy = False
    lamp((4.5, -2.5, -1.5), (0, 0, 0), 1.6, 110, "#86b0e8").visible_glossy = False
    c, aim = camera((-.6, -7, .4), (.15, -.4, .1), 50, 2.2, (.6, -.45, .6))
    move(c, "at", (0, (-1.6, -7.4, -.3)), (d, (.9, -6.2, .75)), ease="SINE", way="EASE_IN_OUT")
    move(aim, "at", (0, (.3, -.4, .05)), (d, (.75, -.4, .45)))
    handheld(c, .012, 4)


# ---------- never wrong ----------
def stamp(d, hit):
    box(16, 16, .3, wood("#24120a", "#5d351c"), (0, 0, -.316), bevel=.02)
    box(3.5, 4.7, .012, paper(), (.1, -.9, 0), (0, 0, -4), bevel=0)
    box(3.5, 4.7, .012, paper("#e5d9ba"), (.2, -.8, -.012), (0, 0, 5), bevel=0)
    ink = plain("#2a241e", .9)
    page = group((.1, -.9, .0135), (0, 0, -4))
    text("DEFINITION", .3, ink, (-.3, 1.85, 0), depth=.0006, font="DMSerifDisplay-Regular", parent=page, spacing=1.15)
    for i, s in enumerate(("One kilogram is", "whatever this", "lump weighs.")):
        text(s, .27, ink, (-1.45, 1.35 - i * .36, 0), depth=.0006, font="SpaceMono-Bold", parent=page, align="LEFT")
    kilo((.95, -.72, .012), .92)
    red = plain("#b3281d", .75)
    mark = group((-.1, -2.2, .015), (0, 0, 9))
    word = [text("NEVER WRONG", .44, red, (0, 0, 0), depth=.0006, font="Anton-Regular", parent=mark, spacing=1.08)]
    for x, y, w, h in ((0, .34, 2.6, .045), (0, -.34, 2.6, .045), (-1.3, 0, .045, .72), (1.3, 0, .045, .72)):
        word.append(box(w, h, .0012, red, (x, y, 0), parent=mark, bevel=0))
    for o in word:
        for t, v in ((0, True), (hit, False)):
            o.hide_render = v
            o.keyframe_insert("hide_render", frame=round(t * FPS))
    s = group((0, 0, 0), (0, 0, 9))
    box(2.75, .85, .12, plain("#7c1a14", .8), (0, 0, 0), parent=s, bevel=.01)
    box(2.8, .9, .3, wood("#3a1d0f", "#8a5530"), (0, 0, .12), parent=s, bevel=.05)
    lathe([(.42, .4), (.2, .55), (.16, .9), (.3, 1.25), (.34, 1.5), (.2, 1.72), (0, 1.76)], wood("#3a1d0f", "#8a5530", .25), parent=s)
    p = Vector((-.1, -2.2, .02))
    move(s, "at", (0, p + Vector((-2.4, -2.6, 4))), (hit - .32, p + Vector((-.2, -.2, 2.0))), ease="SINE", way="EASE_IN_OUT")
    key(s, "at", hit - .12, p + Vector((0, 0, 1.7)), "QUAD", "EASE_IN")
    key(s, "at", hit, p, "SINE")
    key(s, "at", hit + .14, p, "CUBIC", "EASE_IN_OUT")
    key(s, "at", hit + .46, p + Vector((-2.2, -1.6, 3.4)), "SINE")
    room(.8)
    lamp((-4, 1.5, 5.5), (0, -1, 0), 1.0, 430, "#ffdca6")
    lamp((4.5, -3, 3), (0, -1, 0), 2, 110, "#9cc0f0")
    c, aim = camera((.4, -6.4, 5.2), (0, -1.05, .1), 47, 2.0, (.3, -1.5, .1), up=.09)
    move(c, "at", (0, (1.2, -6.9, 4.7)), (hit, (.3, -6.7, 5.8)), (hit + .06, (.3, -6.62, 5.7)), (hit + .16, (.3, -6.7, 5.8)),
         (d + .2, (.25, -6.6, 5.7)), ease="SINE")
    handheld(c, .014, 6)


# ---------- everything else ----------
def earth_mat():
    m = K.Mat("earth", "#1d4f86", .5)
    n = m.noise(1.25, 7, .55)
    m.color(m.ramp(n, (.48, "#17456f"), (.5, "#2f6fa3"), (.515, "#6f8f45"), (.75, "#b49a5c")))
    return m.bump(n, .5, .06).m


def moon_mat():
    m = K.Mat("moon", "#b9b4aa", .95)
    v = m.node("ShaderNodeTexVoronoi")
    v.inputs["Scale"].default_value = 3.2
    m.link(m.coords(), v.inputs["Vector"])
    m.color(m.ramp(m.noise(1.6, 9, .6), (.35, "#6f6b64"), (.7, "#cfc9bd")))
    return m.bump(m.ramp(v.outputs[0], (0, 0.0), (.22, .75), (.32, 1.0), (.42, .8)), .8, .1).m


def saturn(parent):
    m = K.Mat("saturn", "#d8b77a", .6)
    m.color(m.ramp(m.noise(1.8, 4, .5, (.05, .05, 3)), (.3, "#a5794a"), (.5, "#dcbf88"), (.7, "#f0ddb0")))
    ball(.48, m.m, (0, 0, -.48), parent=parent)
    r = K.Mat("ring", "#cdb68c", .7)
    r.color(r.ramp(r.noise(9, 2), (.3, "#8f7750"), (.7, "#e7d4a8")))
    for a, b in ((.62, .74), (.77, .9)):
        lathe([(a, -.48), (b, -.48)], r.m, parent=parent, thick=.012)


def apple(parent):
    m = clay("#b3261c", .35)
    ball(.4, m, (0, 0, -.42), (1, 1, .92), parent, lump=.12, seed=4)
    tube([(0, 0, -.1), (.02, 0, .0)], .025, plain("#3a2413"), parent=parent, smooth=False)
    ball(.15, clay("#4f8a3a"), (.17, 0, -.03), (1.2, .55, .22), parent, (0, -20, 0))


def duck(parent):
    y, o = plain("#f2b71c", .28), plain("#e0661a", .35)
    ball(.4, y, (0, 0, -.55), (1.15, .85, .75), parent, lump=.05)
    ball(.25, y, (-.27, 0, -.17), parent=parent)
    ball(.11, o, (-.53, 0, -.2), (1.1, 1.1, .45), parent)
    ball(.13, y, (.45, 0, -.42), (1.2, .7, .8), parent, (0, -35, 0))
    for s in (-1, 1):
        ball(.035, plain("#0c0c0c", .1), (-.4, s * .19, -.1), parent=parent)


def mobile(d, every, heavy):
    """The universe as a mobile hanging over one small weight."""
    wire, cord = steel("#2b2b2b", .5), plain("#d8d2c4", .8)
    kilo((0, 0, 0), .9)
    cyl(.95, .5, wood("#1a0d07", "#4a2715"), (0, 0, -.5), bevel=.06)
    cyl(12, .2, plain("#0b1016", .35), (0, 0, -.7))
    top = group((0, 0, 7.4))
    move(top, "rot", (0, (0, 0, -9)), (d, (0, 0, 9)), ease="LINEAR")
    things = [(-1.35, .2, 4.3, 1.35, None), (1.55, -.1, 5.35, 1.1, None), (.25, .9, 5.7, 1.2, saturn),
              (-.3, -1.0, 3.0, 1.15, apple), (1.15, -.5, 3.75, 1.25, duck)]
    for i in range(3):
        a = i * math.pi / 3
        tube([(-2 * math.cos(a), -2 * math.sin(a), .1), (0, 0, .35), (2 * math.cos(a), 2 * math.sin(a), .1)], .025, wire, parent=top)
    for i, (x, y, z, s, f) in enumerate(things):
        g = group(parent=top)
        g.scale = (s, s, s)
        if f:
            f(g)
        elif i == 0:
            ball(.62, earth_mat(), (0, 0, -.62), parent=g, rot=(0, 0, 40))
        else:
            ball(.45, moon_mat(), (0, 0, -.45), parent=g)
        z0, t = z - 7.4, heavy - .12 + i * .035
        lift = z0 + 5.5
        a = every - .55 + i * .1
        move(g, "at", (0, (x, y, lift)), (max(.01, a), (x, y, lift)), (a + .5, (x, y, z0)), (max(a + .55, t), (x, y, z0 + .04)), ease="CUBIC", way="EASE_OUT")
        key(g, "at", t + .16, (x, y, z0 - .85), "SINE", "EASE_IN_OUT")
        key(g, "at", t + .36, (x, y, z0 - .55), "SINE", "EASE_IN_OUT")
        key(g, "at", t + .56, (x, y, z0 - .7), "SINE", "EASE_IN_OUT")
        key(g, "at", t + .8, (x, y, z0 - .64), "SINE", "EASE_IN_OUT")
        move(g, "rot", (0, (0, 0, -50 + 20 * i)), (d, (0, 0, 40 + 20 * i)), ease="LINEAR")
        cyl(.011, 9, cord, (0, 0, -.02), parent=g, bevel=0, n=8)
    box(40, .1, 30, plain("#1d3658", .9), (0, 9, -5))
    lamp((0, 4.5, .5), (0, 9, 3.5), 2, 420, "#5f8fe0").visible_glossy = False
    room(.6)
    lamp((-5, -4, 8), (0, 0, 3), 1.6, 1150, "#ffe0b0")
    lamp((6, 3, 4), (0, 0, 3), 2.4, 800, "#6f9cff")
    lamp((0, -5, 1.2), (0, 0, .4), 1, 120, "#ffffff")
    c, aim = camera((0, -14.5, 1.6), (0, 0, 2.35), 47, 2.2, (0, -.6, 2.4))
    move(c, "at", (0, (.6, -9, .9)), (every, (.3, -13.4, 1.4)), (d + .2, (-.5, -14, 1.5)), ease="SINE", way="EASE_IN_OUT")
    move(aim, "at", (0, (0, 0, .7)), (every, (0, 0, 2.4)), (d, (0, 0, 2.3)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .02, 9)


# ---------- retired ----------
def beach(d):
    sand = K.Mat("sand", "#d9b984", .95)
    n = sand.noise(1.1, 10, .62)
    sand.color(sand.ramp(n, (.3, "#b98f59"), (.7, "#ecd3a4")))
    sand.bump(sand.noise(3.2, 12, .75), .7, .09)
    cyl(7, .6, sand.m, (0, 2, -.6), bevel=.2)
    cyl(7, .58, sand.m, (0, -5, -.6), bevel=.2)
    sea = K.Mat("sea", "#1f7f96", .12)
    sea.bump(sea.noise(2.6, 6, .6, (.5, 2, 1)), .55, .1)
    box(70, 34, .3, sea.m, (0, 17, -.4), bevel=0)
    sky(34, (-1, "#ff9a4d"), (2.5, "#ff7f5c"), (7, "#c9607f"), (13, "#4d5a96"), (20, "#243a6b"), power=.55)
    ball(1.9, light_mat("#ffe2a0", 3.2), (-3.2, 32, 2.6))
    w = wood("#6a3d1f", "#c08a55", .5)
    chair = group((.1, 0, 0), (0, 0, 24))
    for s in (-1, 1):
        tube([(-1.1, s * .72, .05), (1.25, s * .72, 1.95)], .055, w, parent=chair, smooth=False)
        tube([(1.05, s * .62, .05), (-.55, s * .62, .85)], .055, w, parent=chair, smooth=False)
    for x, z in ((-1.02, .12), (1.2, 1.9)):
        tube([(x, -.8, z), (x, .8, z)], .05, w, parent=chair, smooth=False)
    import bpy
    for j in range(5):                                          # striped cloth
        pts = [(-1.0, .14), (-.6, .28), (-.15, .42), (.35, .8), (.8, 1.38), (1.18, 1.9)]
        me = bpy.data.meshes.new("cloth")
        y0, y1 = -.62 + j * .248, -.62 + (j + 1) * .248
        me.from_pydata([(x, y, z) for x, z in pts for y in (y0, y1)], [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(5)])
        o = bpy.data.objects.new("cloth", me)
        bpy.context.collection.objects.link(o)
        o.modifiers.new("t", "SOLIDIFY").thickness = .02
        K._done(o, paint("#c23b2a" if j % 2 == 0 else "#f0e6d2", .9), parent=chair, sub=2)
    star = group((-.1, 0, .44), (0, 34, 0), chair)
    kilo(parent=star)
    # sunglasses, facing the camera side of the chair
    face = group((0, 0, 0), (0, 0, -52), star)
    blk = plain("#0a0a0a", .08)
    for s in (-1, 1):
        cyl(.155, .05, blk, (s * .2, -.5, .66), (90, 0, 0), face, bevel=.015, n=48)
    box(.18, .04, .035, blk, (0, -.52, .69), parent=face, bevel=.008)
    pole = tube([(1.7, .9, -.2), (1.25, .7, 3.7)], .05, w, smooth=False)
    um = group((1.25, .7, 3.75), (6, -7, 0))
    for i in range(10):
        a, b = i / 10 * math.tau, (i + 1) / 10 * math.tau
        me = bpy.data.meshes.new("um")
        me.from_pydata([(0, 0, 0)] + [(2 * math.cos(q), 2 * math.sin(q), -.75) for q in (a, (a + b) / 2, b)], [], [(0, 1, 2), (0, 2, 3)])
        o = bpy.data.objects.new("um", me)
        bpy.context.collection.objects.link(o)
        K._done(o, paint("#c23b2a" if i % 2 else "#f0e6d2", .8), parent=um, smooth=False)
    sign = group((-1.12, -.5, 0), (0, 0, -8))
    box(.09, .09, 1.2, w, (0, .06, -.2), parent=sign, bevel=.01)
    box(1.75, .07, .85, wood("#8a5c34", "#d2a26c", .7), (0, 0, .75), (0, 2, 0), sign, .015)
    text("RETIRED", .37, plain("#8e1f16", .7), (0, -.045, 1.36), (90, 2, 0), .003, "LilitaOne-Regular", sign)
    text("2019", .37, plain("#8e1f16", .7), (0, -.045, .99), (90, 2, 0), .003, "LilitaOne-Regular", sign)
    world(.12, (.8, .75, 1))
    lamp((-7, 6, 4), (0, 0, .8), .8, 1100, "#ff9f55")
    lamp((3.5, -7, 5), (0, 0, .8), 3, 330, "#ffd9c0")
    c, aim = camera((-1, -10, 1.7), (-.12, 0, 1.5), 44, 2.2, (0, -.3, .9))
    move(c, "at", (0, (.9, -8.4, .9)), (d + .2, (-.7, -9.6, 1.35)), ease="SINE", way="EASE_OUT")
    handheld(c, .016, 1)


def neon(d, on):
    br = K.Mat("brick", "#5a2f25", .9)
    t = br.node("ShaderNodeTexBrick")
    t.inputs["Scale"].default_value = 1.5
    for n, c in (("Color1", "#4a231b"), ("Color2", "#6b382b"), ("Mortar", "#2a2623")):
        t.inputs[n].default_value = (*rgb(c), 1)
    t.inputs["Mortar Size"].default_value = .025
    cx = br.node("ShaderNodeTexCoord")
    mp = br.node("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (math.radians(90), 0, 0)
    br.link(cx.outputs["Object"], mp.inputs[0])
    br.link(mp.outputs[0], t.inputs["Vector"])
    br.color(t.outputs["Color"])
    b = br.node("ShaderNodeBump")
    b.inputs["Strength"].default_value, b.inputs["Distance"].default_value, b.invert = .8, .05, True
    br.link(t.outputs["Fac"], b.inputs["Height"])
    br.link(b.outputs[0], br.b.inputs["Normal"])
    box(20, .2, 20, br.m, (0, .1, -10), bevel=0)
    hot, warm = light_mat("#38c8ff", 0), light_mat("#ff8a3c", 0)
    h = [(-.75, 0, -1.55), (-.75, 0, 1.75), (-.75, 0, .1), (-.55, 0, .62), (0, 0, .82), (.52, 0, .6), (.7, 0, .1), (.7, 0, -1.55)]
    tube(h[:2], .075, hot, (0, -.3, .35), smooth=False)
    tube(h[2:], .075, hot, (0, -.3, .35))
    for r in (28, -28):
        tube([(1.72 * math.cos(a), 0, .62 * math.sin(a)) for a in [i / 40 * math.tau for i in range(40)]], .04, warm,
             (0, -.42 - .08 * (r > 0), .45), (0, r, 0), closed=True)
    num = light_mat("#ffc27a", 0)
    text("6.62607015", .46, num, (0, -.25, -1.95), (90, 0, 0), .02, "SpaceMono-Bold")
    text("\u00d7 10", .3, num, (-.62, -.25, -2.42), (90, 0, 0), .02, "SpaceMono-Bold")
    text("\u221234", .19, num, (-.07, -.25, -2.32), (90, 0, 0), .02, "SpaceMono-Bold")
    text("J\u00b7s", .3, num, (.5, -.25, -2.42), (90, 0, 0), .02, "SpaceMono-Bold")
    text("PLANCK'S CONSTANT", .235, paint("#e8ddc0", .7), (0, -.02, -2.95), (90, 0, 0), .004, "Poppins-SemiBold", spacing=1.15)
    for x, z in ((-.75, 1.4), (-.75, -.9), (.7, -.9)):
        cyl(.05, .3, steel(), (x, 0, z + .35), (90, 0, 0), bevel=.01, n=24)
    wire = plain("#0c0c0c", .5)
    tube([(.7, -.25, -1.25), (.9, -.1, -1.7), (2.2, -.05, -1.5), (3.5, -.05, -.4), (3.6, -.05, 6)], .03, wire)
    import bpy
    lamps = [lamp((0, -1.4, .4), (0, 0, .4), 1.5, 0, "#38c8ff"), lamp((0, -1.1, -1.2), (0, 0, -1), 1, 0, "#ff9a50")]
    flick = [(0, .04), (on - .3, .04), (on - .26, 1), (on - .2, .1), (on - .1, .9), (on - .05, .25), (on, 1), (d, 1)]
    for m, p in ((hot, 2.6), (warm, 2.4), (num, 1.6)):
        e = m.node_tree.nodes["lit"].inputs[1]
        for a, v in flick:
            e.default_value = p * v
            e.keyframe_insert("default_value", frame=max(0, a) * FPS)
    for o, p in zip(lamps, (130, 60)):
        for a, v in flick:
            o.data.energy = p * v
            o.data.keyframe_insert("energy", frame=max(0, a) * FPS)
    world(.025)
    lamp((-5, -5, 5), (0, 0, 0), 2, 90, "#6a86c8")
    c, aim = camera((-2.2, -8.6, -.9), (0, 0, -.4), 35, 2.0, (0, -.3, .3), up=.13)
    move(c, "at", (0, (-3.0, -8.3, -1.3)), (d + .2, (-.5, -8.8, -.3)), ease="SINE", way="EASE_OUT")
    handheld(c, .014, 7)


def drop(d, hit):
    """What you can do with a lump of metal, and not with a constant."""
    import random
    r = random.Random(3)
    a, b = [], []
    for i in range(3):
        a.append(paint(("#e4ddd0", "#ded5c5", "#e9e3d8")[i], .22)), b.append(paint(("#2b3a40", "#26343a", "#314047")[i], .22))
    for x in range(-5, 6):
        for y in range(-5, 8):
            if x == 0 and y == 0:
                continue
            box(1.94, 1.94, .2, r.choice(a if (x + y) % 2 else b), (x * 2, y * 2, -.2 + r.random() * .012), bevel=.02)
    box(40, 40, .1, plain("#6b655c", .9), (0, 0, -.32), bevel=0)
    box(40, .2, 14, paint("#3f6f68", .7), (0, 9, 0), bevel=0)
    box(40, .3, .7, paint("#e4ddd0", .4), (0, 8.9, 0), bevel=.05)
    lamp((-1, 3.5, 6), (0, 9, 3), 2, 700, "#ffe0b0").visible_glossy = False
    # the tile that gets it, already in pieces that only part on impact
    import bpy
    pts = [(-.97, -.97), (.1, -.97), (.97, -.97), (.97, .2), (.97, .97), (-.3, .97), (-.97, .97), (-.97, -.1)]
    m = b[0]
    for i in range(8):
        p, q = pts[i], pts[(i + 1) % 8]
        c0 = (.05, -.04)
        tri = [c0, p, q]
        me = bpy.data.meshes.new("shard")
        me.from_pydata([(x, y, z) for z in (-.2, 0) for x, y in tri], [], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)])
        o = bpy.data.objects.new("shard", me)
        bpy.context.collection.objects.link(o)
        K._done(o, m, smooth=False, bevel=.006, seg=1)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        key(o, "at", hit - .01, (0, 0, 0), "CONSTANT")
        key(o, "at", hit, (mx * .05, my * .05, .05 + .05 * r.random()), "BOUNCE", "EASE_OUT")
        key(o, "at", hit + .3, (mx * .045, my * .045, -.02 * r.random()), "CONSTANT")
        key(o, "rot", hit - .01, (0, 0, 0), "CONSTANT")
        key(o, "rot", hit, (my * 4, -mx * 4, 0), "SINE")
        key(o, "rot", hit + .3, (my * 5 * r.random(), -mx * 5 * r.random(), r.uniform(-2, 2)), "CONSTANT")
    for i in range(34):                                          # crumbs
        s = .03 + .06 * r.random() ** 2
        ang, sp = r.random() * math.tau, .5 + 2.2 * r.random()
        o = box(s, s * 1.3, s * .7, m, (0, 0, -.5), bevel=.004)
        up = 1.0 + 1.6 * r.random()
        T = .16 + .22 * up
        key(o, "at", hit - .01, (0, 0, -.6), "CONSTANT")
        for j in range(7):
            u = j / 6
            key(o, "at", hit + u * T, (math.cos(ang) * (.45 + sp * u), math.sin(ang) * (.45 + sp * u), max(.0, up * 4 * u * (1 - u) * .5)), "LINEAR")
        move(o, "rot", (hit, (0, 0, 0)), (hit + T, (r.random() * 500, r.random() * 500, 90)), ease="LINEAR")
    k = kilo()
    p = Vector((.05, -.04, -.03))
    key(k, "at", 0, p + Vector((-.25, .1, 7.5)), "QUAD", "EASE_IN")
    key(k, "at", hit, p, "QUAD", "EASE_OUT")
    key(k, "at", hit + .11, p + Vector((.04, -.02, .2)), "QUAD", "EASE_IN")
    key(k, "at", hit + .22, p + Vector((.07, -.03, .02)), "CONSTANT")
    move(k, "rot", (0, (-38, 26, 0)), (hit, (-3, 9, 40)), (hit + .11, (5, -8, 46)), (hit + .22, (2, 5, 50)), ease="LINEAR")
    room(.8)
    lamp((-4.5, 3, 6), (0, 0, 0), 1.0, 560, "#ffe0b0")
    lamp((5, 1, 3), (0, 0, 0), 2, 260, "#7fb2ff")
    c, aim = camera((.6, -6.8, 1.2), (0, 0, .75), 42, 2.0, (0, -.4, .3))
    move(c, "at", (0, (.9, -7.2, 1.0)), (hit, (.6, -6.6, 1.25)), (hit + .05, (.6, -6.55, 1.12)), (hit + .13, (.6, -6.6, 1.31)), (hit + .22, (.6, -6.6, 1.25)),
         (d + .3, (.5, -6.2, 1.3)), ease="SINE")
    handheld(c, .014, 11)


# ---------- your turn ----------
def desk(d, q):
    box(18, 18, .3, wood("#24120a", "#5d351c"), (0, 0, -.3), bevel=.02)
    box(3.7, 2.75, .014, paper("#f4ecd8"), (0, -.6, 0), (0, 0, 3), bevel=0)
    ink = plain("#16202c", .85)
    card = group((0, -.6, .015), (0, 0, 3))
    for i in range(7):
        box(3.5, .008, .0006, plain("#9db4c0", .9), (0, .72 - i * .3, 0), parent=card, bevel=0)
    text("MEASURE NEXT", .37, plain("#a8261c", .8), (0, 1.0, 0), depth=.0006, font="DMSerifDisplay-Regular", parent=card, spacing=1.05)
    for i, s in enumerate(("a second?", "a meter?", "the wind?")):
        t0 = .35 + i * .72
        for j in range(1, len(s) + 1):                          # typed letter by letter
            o = text(s[:j], .34, ink, (-1.5, .52 - i * .52, 0), depth=.0006, font="SpaceMono-Bold", parent=card, align="LEFT")
            show(o, t0 + (j - 1) * .055, t0 + j * .055 if j < len(s) else None)
    # tape measure
    y, k = paint("#e7a91b", .3), plain("#141414", .4)
    tm = group((1.35, 1.75, 0), (0, 0, -28))
    box(1.25, .55, 1.15, y, (0, 0, 0), parent=tm, bevel=.16)
    cyl(.4, .6, k, (0, .3, .6), (90, 0, 0), tm, bevel=.03)
    blade = box(4.4, .42, .02, paint("#f4d24a", .3), (-2.7, 0, .05), parent=tm, bevel=0)
    for i in range(36):
        box(.012, .24 if i % 5 == 0 else .13, .002, k, (-.75 - i * .115, -.14 if i % 5 else -.09, .071), parent=tm, bevel=0)
    # stopwatch
    sw, st = group((-1.35, -2.75, .0), (0, 0, 14)), steel("#c9ced4", .15)
    cyl(.78, .26, st, (0, 0, 0), parent=sw, bevel=.08)
    cyl(.68, .01, paper("#f7f2e4"), (0, 0, .262), parent=sw, bevel=0)
    cyl(.1, .3, st, (0, .78, .13), (-90, 0, 0), sw, bevel=.02, n=40)
    torus(.17, .035, st, (0, 1.15, .13), parent=sw)
    for i in range(60):
        a = i / 60 * math.tau
        big = i % 5 == 0
        box(.022 if big else .009, .1 if big else .05, .001, k, (.6 * math.sin(a), .6 * math.cos(a), .273), (0, 0, -math.degrees(a)), sw, 0)
    hand = group((0, 0, .285), parent=sw)
    box(.024, .72, .008, plain("#a8261c", .4), (0, .2, 0), parent=hand, bevel=0)
    cyl(.05, .03, k, parent=hand, n=32, bevel=.005)
    move(hand, "rot", (0, (0, 0, 0)), (d, (0, 0, -6 * d * 3)), ease="LINEAR")
    # the retired boss watches
    kilo((1.05, -2.6, 0), .72, rot=(0, 0, 20))
    pc = group((.95, -1.2, .06), (0, 0, 34))
    cyl(.075, 2.4, paint("#2d6b58", .4), (0, 0, 0), (90, 0, 0), pc, bevel=0, n=6)
    cyl(.075, .28, wood("#a77b4a", "#e0bd8c", .7), (0, 0, 0), (-90, 0, 0), pc, bevel=0, n=6, r2=.012)
    pc.location = (1.55, -.1, .07)
    room(.8)
    lamp((-4.2, 3, 5.5), (0, -.6, 0), 1.1, 470, "#ffdca6")
    lamp((5, -3, 4), (0, -.6, 0), 2.4, 130, "#9cc0f0")
    c, aim = camera((0, -4.4, 8.2), (0, -.45, 0), 42, 2.4, (0, -.7, .05), up=.12)
    move(c, "at", (0, (.9, -5.6, 7.4)), (d + .2, (-.2, -4.0, 8.4)), ease="SINE", way="EASE_OUT")
    handheld(c, .016, 12)


SETS = {"a": jar, "b": plaque, "c": vault, "d": keys, "e": balance, "f": dial, "g": stamp, "h": mobile, "i": beach,
        "j": neon, "k": drop, "l": desk}
