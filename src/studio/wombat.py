"""016: the only animal that makes cubes."""
from . import props3d as P
from .props3d import *          # noqa: F403

CAPTION = {"c": 1520, "e": 1290, "f": 1510, "i": 1560}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    can, sq, rock = at("it", 1) - .05, at("they", 2) - .05, at("on", 4) - .05
    stiff, stretch, corner = at("stiff", 2), at("stretchy", 2), at("corners", 2)
    hundred, forty, ten = at("100", 1), at("40,000", 3), at("10", 3)
    cuts = {"a": (0, s[0][1], {}), "b": (s[1][0], can, {}), "c": (can, s[1][1], dict(n=hundred)),
            "d": (s[2][0], sq, dict(stiff=stiff, stretch=stretch)), "e": (sq, s[2][1], dict(corner=corner)),
            "f": (s[3][0], s[3][1], dict(n=forty, m=ten)), "g": (s[4][0], rock, {}),
            "h": (rock, s[4][1], dict(cube=at("cube", 4), ball_=at("rolls", 4))), "i": (s[5][0], s[5][1], {})}
    heard = [(.55, "thud", .6), (1.0, "thud", .55), (1.55, "thud", .6), (2.2, "thud", .7), (s[1][0], "wind", .5)]
    heard += [(can + .3 + i * .28, "thud", .3) for i in range(9)] + [(hundred - .6, "ratchet", .5), (hundred + .1, "ding", .4)]
    heard += [(s[2][0], "squish", .3), (stiff, "clunk", .5), (stretch, "squish", .7)] + [(sq + i * .55, "squish", .6) for i in range(5)] + [(corner + .1, "pop", .8)]
    heard += [(forty - .7, "ratchet", .5), (ten, "swish", .4), (s[4][0], "wind", .5), (at("cube", 4), "thud", .7), (at("rolls", 4) - .1, "roll", .8), (s[5][0], "wind", .3)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def drop(o, t, to, h=4.0, turn=(20, 30, 40), end=(0, 0, 0)):
    """Falls, gives a small hop and lies still."""
    a = (to[0], to[1], to[2] + h)
    move(o, "at", (0, a), (max(.001, t - .5), a), (t, to), ease="QUAD", way="EASE_IN")
    move(o, "at", (t, to), (t + .09, (to[0], to[1], to[2] + .12)), ease="SINE", way="EASE_OUT")
    move(o, "at", (t + .18, to), ease="LINEAR")
    move(o, "rot", (0, turn), (max(.001, t - .5), turn), (t, end), ease="LINEAR")


def cubes(d):
    outback(d)
    P.wombat(1.05, (.35, 2.6, 0), (0, 0, 152))
    m = P.poop_mat()
    for i, (x, y, z, r, t) in enumerate(((-.75, -1.6, 0, 12, .55), (.72, -1.9, 0, -20, 1.0), (.0, -1.25, 0, 34, 1.55), (-.02, -1.75, .82, 8, 2.2))):
        drop(box(.82, .82, .82, m, (x, y, z), bevel=.12), t, (x, y, z), end=(0, 0, r))
    lamp((-3, -6, 3), (0, -1.5, .5), 1, 260, "#ffd9b0")
    c, aim = camera((.8, -8.2, 1.3), (0, -.6, 1.05), 46, 2.0, (0, -1.9, .6), up=.04)
    move(c, "at", (0, (1.2, -8.6, 1.6)), (d, (-.3, -7.2, 1.1)), ease="SINE", way="EASE_OUT")
    handheld(c, .02, 1)


def hero(d):
    outback(d)
    g = P.wombat(1.12, (-.45, .2, 0), (0, 0, -52))
    move(g, "rot", (0, (0, 0, -60)), (d, (0, 0, -50)), ease="SINE", way="EASE_IN_OUT")
    board("AUSTRALIA", (.35, 1.9, 0), (0, 0, -4), 2.9, .66, .5, high=2.55)
    c, aim = camera((.6, -9.4, 1.5), (0, 0, 1.75), 42, 2.0, (.7, -1.3, 1.4))
    move(c, "at", (0, (1.2, -10, 1.3)), (d, (.3, -8.6, 1.6)), ease="SINE", way="EASE_OUT")
    handheld(c, .02, 2)


def hundred(d, n):
    outback(d)
    P.wombat(.8, (-1.0, 2.8, 0), (0, 0, -30))
    m, r = P.poop_mat(), random.Random(3)
    a = box(.36, .36, .36, m, (0, 0, -40), bevel=.05)
    k, spots = 0, []
    for z in range(6):                                              # a pyramid of cubes: 36+25+16+9+4+1 = 91, and 9 beside it
        w = 6 - z
        spots += [((x - (w - 1) / 2) * .38, (y - (w - 1) / 2) * .38 + .2, z * .36) for x in range(w) for y in range(w)]
    spots += [(-1.55 + .1 * r.random(), -.9 + .4 * i, 0) for i in range(4)] + [(1.5, -.8 + .42 * i, 0) for i in range(5)]
    for i, p in enumerate(spots):
        t = .1 + (n + .25) * (i / len(spots)) ** .8
        o = copy(a, p)
        rz = r.uniform(-7, 7)
        move(o, "at", (0, (p[0], p[1], p[2] + 5)), (max(.001, t - .35), (p[0], p[1], p[2] + 5)), (t, p), ease="QUAD", way="EASE_IN")
        o.rotation_euler[2] = math.radians(rz)
        show(o, max(.001, t - .35))
    counter((0, -1.75, .02), [(0, 0), (.1, 0), (n + .3, 100), (d, 100)], 3, .8, (-6, 0, 0), case=paint("#8a3a22", .4, True))
    lamp((-2, -6, 4), (0, -1, 1), 1.2, 260, "#ffe0bd")
    c, aim = camera((.5, -9, 2.2), (0, 0, 1.45), 44, 2.6, (0, -1.4, .9), up=.02)
    move(c, "at", (0, (-.9, -8.8, 1.7)), (d, (.8, -9.0, 2.5)), ease="LINEAR")
    handheld(c, .02, 3)


def pipe(n, R=.95, gap=.31, soft="#d77f80", hard="#5f7f92", stiff_every=4, x0=None):
    """A cut-open gut: rings of rubber and rings of hard plastic. Returns [(ring group, is_stiff)]."""
    a, b, out = clay(soft, .3), paint(hard, .3), []
    x0 = -(n - 1) * gap / 2 if x0 is None else x0
    for i in range(n):
        hard_ = i % stiff_every in (2, 3)
        g = group((x0 + i * gap, 0, 0))
        q = [math.radians(-118 + 236 * j / 16) for j in range(17)]
        tube([(0, R * math.cos(v), R * math.sin(v)) for v in q], .2 if not hard_ else .175, b if hard_ else a, parent=g)
        out.append((g, hard_))
    return out


def stage(d):
    cyl(9, .4, plain("#3a2320", .55), (0, 1, -.4), bevel=.05)
    sky(6.5, (-1, "#3a1f22"), (4, "#7d4540"), (12, "#2a1518"), power=.4)
    room(.6)
    lamp((-3.5, -5, 5.5), (0, 0, 1.6), 1.0, 480, "#ffe0c4")
    lamp((4.5, -1, 3.5), (0, 0, 1.6), 1.6, 240, "#8fc6d8")


def rock_ball(m, r=.62):
    o = ball(r, m, (0, 0, 0))
    c = o.modifiers.new("c", "CAST")
    c.cast_type, c.factor, c.size = "CUBOID", 0, 0
    return o, c


def gut(d, stiff, stretch):
    stage(d)
    g = group((0, .2, 1.95))
    rs = pipe(17)
    for i, (q, h) in enumerate(rs):
        q.parent = g
        for j in range(int(d * 2) + 2):
            t = j * .5
            s = 1 if h else 1 - .16 * (.5 + .5 * math.sin(t * 2.6 + i * .7)) * (1 if t > stretch - .2 else .35)
            key(q, "scale", t, (1, s, s), "SINE", "EASE_IN_OUT")
    o, _ = rock_ball(P.poop_mat(), .55)
    o.parent = g
    move(o, "at", (0, (-2.6, 0, -.1)), (d, (1.2, 0, -.1)), ease="LINEAR")
    for w, x, t, c in (("STIFF", -.95, stiff, "#2f5468"), ("STRETCHY", .8, stretch, "#a2403f")):
        b = board(w, (x, -1.5, 0), (0, 0, 0), 1.2 if w == "STIFF" else 1.65, .48, .33, high=0, posts=False, ink=c)
        move(b, "at", (0, (x, -1.5, -1)), (max(.01, t - .25), (x, -1.5, -1)), (t + .05, (x, -1.5, .06)), ease="CUBIC", way="EASE_OUT")
    c, aim = camera((-.6, -8.8, 2.3), (0, 0, 1.75), 42, 2.8, (0, -.7, 1.7))
    move(c, "at", (0, (-1.6, -8.4, 2.5)), (d, (1.0, -8.8, 2.2)), ease="LINEAR")
    handheld(c, .012, 4)


def squeeze(d, corner):
    stage(d)
    g = group((0, .1, 1.9), (0, 0, -16))
    rs = pipe(11, 1.05, .33)
    for i, (q, h) in enumerate(rs):
        q.parent = g
        f, a = (3.3, .1) if h else (6.4, .26)
        for j in range(int(d * 8) + 2):
            t = j / 8
            s = 1 - a * max(0, math.sin(t * f - i * .8))
            key(q, "scale", t, (1, s, s), "LINEAR")
    o, c_ = rock_ball(P.poop_mat(), .6)
    o.parent = g
    move(o, "at", (0, (-1.0, 0, -.05)), (corner, (.6, 0, 0)), (d, (1.05, -.3, .05)), ease="SINE", way="EASE_IN_OUT")
    move(o, "rot", (0, (0, 0, 0)), (d, (14, 0, 6)), ease="LINEAR")
    for t, v in ((0, 0), (.6, .12), (1.2, .4), (1.7, .5), (corner - .1, .72), (corner + .2, .92)):
        c_.factor = v
        c_.keyframe_insert("factor", frame=t * 24)
    c, aim = camera((.4, -7.4, 2.7), (.1, 0, 1.85), 44, 2.6, (.3, -.6, 1.9))
    move(c, "at", (0, (-.6, -7.8, 2.9)), (d, (.9, -6.7, 2.5)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .012, 5)


def length(d, n, m):
    stage(d)
    pts, p = [], clay("#d77f80", .3)
    for i in range(150):                                            # ten metres of hose, coiled up
        a, k = i * .26, i / 149
        r = 1.45 - .5 * (i % 48) / 48
        pts.append((r * math.cos(a), r * math.sin(a) + .5, .2 + 1.55 * k))
    o = tube(pts, .16, p)
    draw(o, 0, max(.6, m))
    counter((0, -1.55, .02), [(0, 39940), (max(.1, n - .7), 39960), (n + .5, 40000), (d, 40000)], 5, .74, (-6, 0, 0), case=paint("#2f5a5f", .4, True))
    b = board("10 METERS", (0, .4, 2.05), w=2.3, h=.56, size=.42, posts=False, high=0)
    move(b, "at", (0, (0, .4, 6)), (max(.02, m - .35), (0, .4, 6)), (m + .1, (0, .1, 2.0)), ease="CUBIC", way="EASE_OUT")
    c, aim = camera((.5, -8.6, 3.4), (0, 0, 1.35), 42, 2.8, (0, -1.4, .7), up=.03)
    move(c, "at", (0, (1.3, -8.6, 3.1)), (d, (-.8, -8.4, 3.6)), ease="LINEAR")
    handheld(c, .012, 6)


def boulder(at=(0, 0, 0), s=1.0):
    m = K.Mat("rock", "#9a6a4a", .9)
    m.color(m.ramp(m.noise(1.6, 4, .65), (.3, "#6a4230"), (.55, "#a06f4e"), (.8, "#c79a70"))).bump(m.noise(4, 4, .75), .8, .09)
    return blob([(0, 0, .3, 1.0, 1.5, 1.1, .8), (.9, .1, .2, .6, 1.2, 1, .9), (-1.0, .1, .15, .6, 1.2, 1, .8), (0, 0, .75, .7, 1.7, 1.2, .5)], m.m, .06, at)


def mark(d):
    outback(d)
    q = boulder((.75, -.2, 0))
    q.scale = (.75, .75, .85)
    m = P.poop_mat()
    for x, y, z, r in ((.5, -.3, .95, 10), (.98, -.2, .95, -14), (.74, -.25, 1.33, 24)):
        box(.38, .38, .38, m, (x, y, z), (0, 0, r), bevel=.06)
    P.wombat(.95, (-.8, 2.0, 0), (0, 0, -58))
    board("MINE", (-.85, -1.6, 0), (0, 0, 8), 1.3, .55, .44, high=.45)
    c, aim = camera((-.4, -8.6, 1.5), (.1, 0, 1.35), 44, 2.4, (.4, -.7, 1.3))
    move(c, "at", (0, (-1.0, -8.8, 1.3)), (d, (.4, -8.2, 1.7)), ease="LINEAR")
    handheld(c, .02, 7)


def stays(d, cube, ball_):
    outback(d)
    boulder((0, 0, 0), 1)
    m = P.poop_mat()
    q = box(.62, .62, .62, m, bevel=.09)
    drop(q, max(.3, cube), (-.45, -.2, 1.1), 3.2, end=(0, 0, 14))
    o = ball(.34, m, (0, 0, 0))
    a, t0 = (.55, -.2, 1.46), max(.6, cube + .55)
    move(o, "at", (0, (a[0], a[1], 5)), (t0 - .4, (a[0], a[1], 5)), (t0, a), ease="QUAD", way="EASE_IN")
    move(o, "at", (t0, a), (ball_ - .1, (.62, -.22, 1.45)), ease="SINE", way="EASE_IN")
    move(o, "at", (ball_ + .22, (1.35, -.45, 1.12)), (ball_ + .45, (1.95, -.7, .34)), (ball_ + 1.3, (4.2, -1.5, .34)), ease="LINEAR")
    move(o, "rot", (0, (0, 0, 0)), (ball_ - .1, (0, 15, 0)), (ball_ + 1.3, (0, 560, 0)), ease="SINE", way="EASE_IN")
    c, aim = camera((-.3, -8.0, 1.8), (.1, 0, 1.45), 44, 2.6, (0, -.5, 1.3))
    move(c, "at", (0, (-.9, -8.2, 1.6)), (d, (.4, -7.6, 1.9)), ease="LINEAR")
    handheld(c, .02, 8)


def ask(d):
    outback(d)
    card("WHO'S NEXT?", ["sloth?", "narwhal?", "flamingo?"], (.05, -1.5, 1.15), (66, 0, 2), 3.1, 2.4)
    for x in (-1.1, 1.1):
        cyl(.05, 1.5, wood(), (x, -1.2, 0))
    P.wombat(.9, (-.4, 1.2, 1.75), (0, 0, -62))
    boulder((-.3, 1.3, .6))
    boulder((-.1, 1.4, -.1))
    lamp((-2, -7, 5), (0, -1.5, 1.2), 1.2, 260, "#ffe9d2")
    c, aim = camera((0, -9.0, 2.4), (0, 0, 1.6), 44, 3, (0, -1.7, 1.2), up=.03)
    move(c, "at", (0, (-.8, -9.2, 2.6)), (d, (.6, -8.7, 2.2)), ease="SINE", way="EASE_OUT")
    handheld(c, .015, 9)


SETS = {"a": cubes, "b": hero, "c": hundred, "d": gut, "e": squeeze, "f": length, "g": mark, "h": stays, "i": ask}
