"""020: the Greenland shark, older than the United States."""
import math

from .props3d import *          # noqa: F403
from . import props3d as P


def plan(at, s):
    a1, b1, c1 = at("the", 0) - .05, at("the", 1, 0), at("how", 2)
    big, old, tested = at("biggest", 1), at("392", 1), at("272", 1)
    eye, prot, date = at("eye", 2), at("some", 2), at("carbon", 2)
    grow_, swims = at("grows", 3), at("and", 3)
    b150, aunt = at("150", 4), at("so", 4)
    cuts = {"a": (0, s[0][1], dict(usa=at("united", 0))), "b": (s[1][0], at("the", 1, 1) - .05, {}),
            "c": (at("the", 1, 1) - .05, s[1][1], dict(n392=old, least=tested)),
            "d": (c1, prot - .1, dict(eye=eye)), "e": (prot - .1, s[2][1], dict(birth=at("birth", 2), date=date)),
            "f": (s[3][0], swims, dict(g=grow_)), "g": (swims, s[3][1], dict(v=at("3", 3))),
            "h": (s[4][0], s[4][1], dict(n=b150, aunt=aunt)), "i": (s[5][0], s[5][1], {})}
    heard = [(0, "deep", .8), (s[1][0], "deep", .5), (old - .1, "swish", .5), (old + .1, "ding", .4), (c1, "deep", .5), (eye, "glass", .4),
             (at("birth", 2), "hum", .3), (date, "geiger", .5), (grow_, "creak", .3), (swims + .5, "swish", .6), (b150 - .8, "ratchet", .5),
             (b150, "ding", .5), (aunt, "bubbles", .5), (s[5][0], "bubbles", .6)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def older(d, usa):
    water(d)
    g = P.shark(5.4, (-3.4, .6, 2.9), (0, -3, -16), d, deg=20)
    move(g, "at", (0, (-3.9, 1.3, 2.75)), (d, (.7, -.5, 3.0)), ease="LINEAR")
    st = clay("#5a6a66", .9)
    stone = group((.75, -1.3, -.1), (-9, 0, -8))
    box(2.5, .5, 1.75, st, parent=stone, bevel=.14)
    text("USA", .74, plain("#d9e2d8", .8), (0, -.26, 1.22), (90, 0, 0), .01, "Anton-Regular", stone, spacing=1.12)
    text("EST. 1776", .37, plain("#d9e2d8", .8), (0, -.26, .62), (90, 0, 0), .01, "Anton-Regular", stone, spacing=1.12)
    for i, (x, h) in enumerate(((-1.7, 1.3), (-2.1, .9), (2.3, 1.6), (2.65, 1.1))):
        o = tube([(x, -.9, 0), (x + .12, -.9, h * .4), (x - .1, -.9, h * .7), (x + .1, -.9, h)], .035, clay("#2f6a4a", .6))
    lamp((-1.5, -5, 2.6), (.75, -1.3, .9), 1.0, 190, "#e8f6ee")
    c, aim = camera((.6, -9.6, 1.7), (.1, 0, 2.05), 40, 2.2, (.2, -.9, 1.8))
    move(c, "at", (0, (1.4, -9.8, 1.5)), (d, (-.1, -8.9, 1.9)), ease="LINEAR")
    handheld(c, .03, 2)


def face(d):
    water(d, -1.5, seed=4)
    g = P.shark(6.4, (-1.1, .6, 1.6), (0, 0, -52), d, deg=9, period=3)
    move(g, "at", (0, (-1.5, 1.3, 1.5)), (d, (-.9, .3, 1.62)), ease="LINEAR")
    lamp((3, -5, 4), (.5, -1, 1.6), 1.4, 330, "#dff7f4")
    c, aim = camera((.9, -8.2, 1.4), (.35, -1, 1.65), 48, 2.0, (.55, -1.6, 1.7))
    move(c, "at", (0, (1.6, -8.4, 1.2)), (d, (.4, -7.8, 1.6)), ease="LINEAR")
    handheld(c, .025, 3)


def cake(d, n392, least):
    water(d, seed=6, n=50)
    cream, pink = clay("#f3e6d4", .5), clay("#d98a96", .5)
    k = group((.15, -.6, 0))
    cyl(1.75, .1, plain("#cfd8d8", .2, 1), parent=k)
    cyl(1.5, .85, pink, (0, 0, .1), parent=k, bevel=.12)
    cyl(1.1, .7, cream, (0, 0, .93), parent=k, bevel=.12)
    for r, z, n in ((1.5, .16, 22), (1.1, .98, 16)):
        a = ball(.13, cream, (0, 0, -30), (1, 1, .8))
        for i in range(n):
            copy(a, (r * math.cos(i / n * math.tau), r * math.sin(i / n * math.tau), z), scale=(1, 1, .8), parent=k)
    wax = paint("#e2b13c", .35)
    for i, ch in enumerate("392"):
        g = group(((i - 1) * .62, -.15, 1.62), parent=k)
        text(ch, 1.05, wax, (0, 0, .42), (90, 0, 0), .07, "LilitaOne-Regular", g, .02)
        tube([(0, 0, .75), (0, 0, .98)], .018, plain("#222222"), parent=g, smooth=False)
        f = ball(.075, light_mat("#ffb63d", 9), (0, 0, 1.08), (.7, .7, 1.7), g)
        move(g, "scale", (0, (.001,) * 3), (max(.01, n392 - .25 + i * .1), (.001,) * 3), (n392 + .02 + i * .1, (1, 1, 1)), ease="CUBIC", way="EASE_OUT")
    lp = lamp((.15, -.9, 3.0), (.15, -.5, 1.5), .6, 0, "#ffc46a", seen=False)
    P.K.power_key(lp, (0, 0), (max(.01, n392 - .1), 0), (n392 + .3, 60), (d, 60))
    tag = group((.15, -2.2, .02), (-14, 0, 0))
    box(2.3, .03, .5, paper(), parent=tag, bevel=0)
    text("AT LEAST 272", .3, plain("#8e1f16", .8), (0, -.02, .25), (90, 0, 0), .002, "Anton-Regular", tag, spacing=1.05)
    move(tag, "at", (0, (.15, -2.2, -.9)), (max(.01, least - .4), (.15, -2.2, -.9)), (least, (.15, -2.2, .1)), ease="CUBIC", way="EASE_OUT")
    g = P.shark(4.6, (-3.2, 2.0, 2.6), (0, 4, -18), d, deg=13)
    move(g, "at", (0, (-4.6, 2.9, 2.7)), (n392 + .4, (-2.0, 1.7, 2.55)), (d, (-1.6, 1.4, 2.5)), ease="SINE", way="EASE_OUT")
    lamp((-3, -5, 5), (0, -.5, 1.4), 1.6, 420, "#ffe9cf")
    c, aim = camera((.3, -9, 2.1), (.1, -.3, 1.85), 42, 2.0, (.1, -.9, 1.7))
    move(c, "at", (0, (-.9, -9.6, 2.5)), (d, (.7, -8.6, 1.9)), ease="SINE", way="EASE_OUT")
    handheld(c, .02, 5)


def eye(d, eye):
    """Straight up to the eye."""
    water(d, -1.5, seed=8, n=40)
    m = K.Mat("skin", "#5b6166", .5)
    n = m.noise(1.3, 4, .65)
    m.color(m.ramp(n, (.3, "#33393c"), (.55, "#5d6568"), (.8, "#858a88"))).bump(m.noise(8, 4, .72), .5, .05)
    ball(5, m.m, (0, 3.9, 0), (1.3, 1, .9))
    torus(.6, .17, m.m, (0, -1.06, 0), (90, 0, 0))
    iris = K.Mat("iris", "#4f7f86", .15)
    iris.color(iris.ramp(iris.noise(5, 4, .7, (1, 1, 1), 1.5), (.3, "#1d3d45"), (.55, "#4c8a90"), (.8, "#b9d8cf")))
    ball(.58, iris.m, (0, -.86, 0), (1, .55, 1))
    ball(.27, plain("#030505", .04), (0, -1.13, 0), (1, .3, 1.15))
    lens = ball(.62, glass((.95, 1, 1), 1), (0, -.92, 0), (1, .62, 1))
    lens.visible_shadow = False
    lamp((-2.2, -4.5, 2.6), (0, -1, 0), .5, 170, "#ffffff")
    lamp((3.2, -4, -1.5), (0, -1, 0), 1.2, 120, "#8fe0dc")
    mag = group((2.6, -2.6, -1.8), (0, 0, 0))
    torus(.95, .09, brass(), (0, 0, 0), (90, 0, 0), mag)
    cyl(.93, .02, glass((1, 1, 1), 1.2), (0, .01, 0), (90, 0, 0), mag, bevel=0).visible_shadow = False
    tube([(.68, 0, -.68), (2.2, 0, -2.2)], .13, wood("#2a150b", "#7a4522", .3), parent=mag, smooth=False)
    move(mag, "at", (0, (3.6, -2.9, -3.4)), (max(.05, eye - .7), (2.4, -2.8, -1.7)), (eye + .1, (.05, -2.7, 0)), (d, (0, -2.7, .02)), ease="SINE", way="EASE_IN_OUT")
    c, aim = camera((.4, -11, .5), (.1, -1, 0), 48, 2.2, (0, -1.1, 0))
    move(c, "at", (0, (1.0, -12, .8)), (eye + .1, (.2, -8.0, .2)), (d, (0, -6.9, .1)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .015, 6)


def lens(d, birth, date):
    """The lens grows like an onion: the middle was there before birth."""
    cyl(7, .3, plain("#1a2529", .3), (0, 0, -.3), bevel=.05)
    box(30, .1, 20, plain("#1d3b42", .9), (0, 7, -3), bevel=0)
    lamp((0, 3.5, 5), (0, 7, 2.4), 2, 420, "#4fa5a5").visible_glossy = False
    g = group((0, 0, 1.75))
    cols = ["#c9b78e", "#d3b06a", "#d79c42", "#cf7f26"]
    for i, c in enumerate(cols):
        r = 1.4 - i * .3
        pts = [(r * math.cos(a), r * math.sin(a)) for a in [(-90 + j * 6) / 180 * math.pi for j in range(31)]]
        o = lathe([(max(.0001, x), z) for x, z in pts], K.Mat("layer", c, .2, coat_weight=.5).m if False else plain(c, .22), parent=g, n=96)
        bm = o.modifiers.new("cut", "BOOLEAN")
        cu = box(4, 3, 4, None, (g.location[0], g.location[1] - 1.5, g.location[2] - 2), bevel=0)
        cu.hide_render = True
        cu.display_type = "WIRE"
        bm.object, bm.operation, bm.solver = cu, "DIFFERENCE", "EXACT"
    core = light_mat("#ffca5a", 0)
    ball(.3, core, parent=g)
    P.K.glow_key(core, (0, .25), (max(.02, birth - .3), .25), (birth, 6), (d, 5))
    lp = lamp((0, -1.0, 1.75), (0, 0, 1.75), .3, 0, "#ffc46a")
    P.K.power_key(lp, (0, 0), (max(.02, birth - .3), 0), (birth, 26), (d, 22))
    st = steel("#b8c0c4", .2)
    for x in (-1, 1):
        tube([(x * 2.9, .4, .1), (x * 1.42, .1, 1.75)], .035, st, smooth=False)
    cyl(.9, .06, st, (0, 0, 0))
    cyl(.05, .32, st, (0, 0, .05))
    tg = group((1.35, -1.35, 0), (-12, 0, -10))
    box(1.75, .03, .82, paper(), parent=tg, bevel=0)
    text("CARBON", .27, plain("#8e1f16", .8), (0, -.02, .57), (90, 0, 0), .002, "SpaceMono-Bold", tg)
    text("DATED", .27, plain("#8e1f16", .8), (0, -.02, .26), (90, 0, 0), .002, "SpaceMono-Bold", tg)
    move(tg, "at", (0, (1.35, -1.35, -1.2)), (max(.02, date - .3), (1.35, -1.35, -1.2)), (date + .05, (1.35, -1.35, .02)), ease="CUBIC", way="EASE_OUT")
    room(.7)
    lamp((-3.5, -5, 5), (0, 0, 1.6), 1.2, 420, "#ffe8c8")
    lamp((4.5, 1, 3), (0, 0, 1.6), 1.6, 260, "#7fd0d6")
    c, aim = camera((-.5, -8, 2.4), (.05, 0, 1.45), 42, 1.8, (0, -.2, 1.7))
    move(c, "at", (0, (-1.7, -8.6, 2.7)), (d, (.7, -7.3, 2.0)), ease="LINEAR")
    handheld(c, .012, 7)


def ruler(d, g):
    """One year of growing."""
    water(d, seed=9, n=40)
    w = wood("#b98a4e", "#e6c48c", .5)
    r = group((0, -.7, .9))
    box(5.4, .12, .95, w, (0, 0, 0), parent=r, bevel=.02)
    k = plain("#17130f", .7)
    for i in range(51):
        b = i % 10 == 0
        box(.014 if b else .008, .004, .4 if b else (.28 if i % 5 == 0 else .18), k, (-2.5 + i * .1, -.063, .95 - (.4 if b else (.28 if i % 5 == 0 else .18))), parent=r, bevel=0)
        if b:
            text(str(i // 10), .27, k, (-2.5 + i * .1 + .13, -.063, .32), (90, 0, 0), .002, "SpaceMono-Bold", r)
    text("cm", .2, k, (2.35, -.063, .15), (90, 0, 0), .002, "SpaceMono-Bold", r)
    s = P.shark(15, (-7.45, 1.1, 2.7), (0, 0, 0), d, deg=0, res=.05)
    move(s, "at", (0, (-7.6, 1.0, 3.0)), (g, (-7.6, 1.0, 3.0)), (d, (-6.95, 1.0, 3.0)), ease="SINE", way="EASE_IN_OUT")
    a = group((-.5, -.85, 1.95), parent=None)
    red = paint("#c23b2a", .4)
    slab([(0, 0), (-.16, .3), (.16, .3)], .06, red, (0, 0, 0), (90, 0, 0), a)
    move(a, "at", (0, (-.5, -.85, 1.95)), (g, (-.5, -.85, 1.95)), (d - .1, (.38, -.85, 1.95)), ease="SINE", way="EASE_IN_OUT")
    t = board("1 YEAR", (0, 0, .28), w=1.5, h=.5, size=.3, posts=False, high=0, parent=a)
    lamp((-3, -5, 5), (0, -.7, 1.4), 1.4, 420, "#fff0dc")
    c, aim = camera((.6, -7.6, 1.9), (0, -.4, 1.95), 40, 2.4, (0, -.8, 1.5))
    move(c, "at", (0, (-.6, -7.9, 1.7)), (d, (.7, -7.3, 2.0)), ease="LINEAR")
    handheld(c, .015, 8)


def slow(d, v):
    water(d, seed=11)
    g = P.shark(4.8, (-2.4, .9, 2.35), (0, 0, -8), d, deg=22, period=3.0)
    move(g, "at", (0, (-2.2, .9, 2.3)), (d, (-.6, .6, 2.35)), ease="LINEAR")
    p = group((1.35, -1.0, 0), (0, 0, -12))
    cyl(.05, 2.6, steel("#8d949c", .4), parent=p, bevel=0)
    cyl(.8, .06, paint("#c4281c", .35), (0, -.05, 2.9), (90, 0, 0), p)
    cyl(.62, .02, paint("#f2efe6", .4), (0, -.105, 2.9), (90, 0, 0), p, bevel=0)
    text("3", .82, plain("#111111", .6), (0, -.13, 3.0), (90, 0, 0), .004, "Anton-Regular", p)
    text("km/h", .23, plain("#111111", .6), (0, -.13, 2.5), (90, 0, 0), .004, "Anton-Regular", p)
    r, sil = random.Random(4), plain("#c9d6d8", .18, .7)
    f = join([ball(.2, sil, (0, 0, -9), (1.5, .35, .7)), slab([(0, 0), (-.24, .17), (-.24, -.17)], .03, sil, (-.24, 0, -9), (90, 0, 0))])
    for i in range(26):                                          # everybody overtakes
        x, y, z = r.uniform(-9, -4.5), r.uniform(-.5, .6), 1.0 + r.random() * 2.8
        q = copy(f, (x, y, z), scale=.7 + .5 * r.random())
        q.data.transform(Matrix.Translation((0, 0, 9))) if i == 0 else None
        move(q, "at", (0, (x, y, z)), (d, (x + 13, y + r.uniform(-.3, .3), z + r.uniform(-.4, .4))), ease="LINEAR")
    lamp((-1, -6, 4), (1, -1, 2.6), 1.4, 330, "#eafaf6")
    c, aim = camera((0, -9.4, 2.0), (.1, 0, 2.3), 40, 2.4, (.9, -1, 2.6))
    move(c, "at", (0, (-.7, -9.6, 1.8)), (d, (.6, -9.2, 2.1)), ease="LINEAR")
    handheld(c, .025, 9)


def mother(d, n, aunt):
    water(d, seed=13)
    P.counter((0, -1.2, .02), [(0, 20), (.5, 20), (n, 150), (d, 150)], 3, 1.15, case=paint("#2f5a5f", .4, True))
    b = board("AGE", (0, -1.2, 1.38), w=1.5, h=.44, size=.32, posts=False, high=0)
    g = P.shark(5.0, (-1.4, 2.0, 3.0), (0, 0, -10), d, deg=16, period=3)
    move(g, "at", (0, (-2.6, 2.3, 3.4)), (d, (-.2, 1.5, 3.3)), ease="LINEAR")
    for i, (x, y, z) in enumerate(((-1.7, .3, 2.45), (-.9, -.4, 2.15), (-2.3, -.3, 1.95))):
        q = P.shark(1.0, (-6, y, z), (0, 0, -6), d, deg=26, period=1.1, res=.06)
        move(q, "at", (0, (-7, y, z)), (max(.05, n - .3), (-6 + x, y, z)), (n + 1.4 + i * .2, (x + 1.2, y, z)), (d, (x + 2.3, y, z + .1)), ease="SINE", way="EASE_OUT")
    lamp((-2, -6, 4), (0, -1, 1.2), 1.4, 380, "#fff0dc")
    c, aim = camera((.5, -9, 2.0), (0, 0, 2.05), 42, 2.4, (0, -1.4, 1.2))
    move(c, "at", (0, (-.9, -8.2, 1.6)), (n + .4, (0, -8.8, 1.8)), (d, (.8, -9.4, 2.2)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .02, 10)


def bottle(d):
    water(d, seed=15, n=40)
    m = group((.1, -1.1, .55), (0, 0, 0))
    q = card("WHO'S NEXT?", ["giant squid?", "anglerfish?", "blobfish?"], (.1, -1.0, .95), (64, 0, -4), 3.1, 2.5, t=.3)
    gl = glass((.8, .95, .88), 1)
    b = group((-1.0, .5, .55), (0, 82, 14))
    lathe([(0, -1.5), (.55, -1.5), (.6, -1.4), (.6, .5), (.5, .85), (.22, 1.15), (.2, 1.75), (.26, 1.78), (.26, 1.9)], gl, parent=b).visible_shadow = False
    cyl(.2, .4, wood("#8a5c34", "#c79a63", .9), (0, 0, 1.75), parent=b)
    g = P.shark(4.2, (-3.5, 4.4, 3.6), (0, 0, -6), d, deg=18, period=3)
    move(g, "at", (0, (-4.5, 4.4, 3.5)), (d, (.4, 4.2, 3.7)), ease="LINEAR")
    lamp((-3, -5, 5), (0, -1, 1), 1.4, 420, "#fff0dc")
    c, aim = camera((0, -8.6, 2.6), (.05, -.4, 1.55), 42, 2.6, (0, -1.3, 1.1), up=.05)
    move(c, "at", (0, (-.8, -8.9, 2.9)), (d, (.6, -8.2, 2.5)), ease="SINE", way="EASE_OUT")
    handheld(c, .02, 11)


SETS = {"a": older, "b": face, "c": cake, "d": eye, "e": lens, "f": ruler, "g": slow, "h": mother, "i": bottle}
