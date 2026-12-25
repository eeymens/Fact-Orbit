"""017: you have only seen half of a rainbow."""
from .props3d import *          # noqa: F403

BOW = ("#c8261e", "#e3722a", "#efc02e", "#3f9a46", "#2f74c0", "#3e3f9c", "#7b3f98")
CAPTION = {"e": 1250, "i": 1560}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    red, every, plane = at("red", 2) - .05, at("every", 3) - .05, at("from", 4) - .05
    full, back_, enters, bounce, out = at("full", 1), at("ground", 1), at("enters", 2), at("bounces", 2), at("comes", 2)
    lit, ring = at("lights", 3), at("together", 3)
    cuts = {"a": (0, s[0][1], {}), "b": (s[1][0], s[1][1], dict(full=full, back=back_)),
            "c": (s[2][0], red, dict(enters=enters, bounce=bounce, out=out)), "d": (red, s[2][1], dict(deg=at("42", 2))),
            "e": (s[3][0], every, {}), "f": (every, s[3][1], dict(lit=lit, ring=ring)),
            "g": (s[4][0], plane, {}), "h": (plane, s[4][1], {}), "i": (s[5][0], s[5][1], {})}
    heard = [(0, "rain", .8), (s[1][0], "rain", .5), (full - .5, "roll", .6), (full + .3, "ding", .4), (back_ + .1, "roll", .5), (back_ + .8, "thud", .5),
             (enters, "laser", .5), (enters + .4, "glass", .6), (bounce, "glass", .5), (out, "glass", .7), (out + .1, "laser", .4), (at("42", 2), "ding", .5),
             (s[3][0], "rain", .8), (s[3][0] + 2.2, "rain", .7), (lit, "ding", .5), (ring, "swish", .5), (s[4][0], "rain", .6), (s[4][0] + .6, "plane", .7),
             (plane, "plane", .9), (at("full", 4), "ding", .4), (s[5][0], "rain", .4)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def rain(d, n=150, seed=1, y0=-4, y1=7, power=.5, top=9.0):
    r, m = random.Random(seed), light_mat("#cfe0ea", power)
    a = cyl(.007, .3, m, (0, 0, -60), bevel=0, n=6)
    for i in range(n):
        x, y, z, v = r.uniform(-5, 5), r.uniform(y0, y1), r.uniform(0, top), r.uniform(7, 9)
        t, k = 0.0, 0
        o = copy(a, (x, y, z))
        while t < d + .3 and k < 20:
            t1 = t + (z + .4) / v
            key(o, "at", t, (x, y, z), "LINEAR")
            key(o, "at", t1, (x, y, -.4), "CONSTANT")
            t, z, k = t1 + .02, top, k + 1


def meadow(parent=None):
    ground("#5b7a35", "#93a84f", 9, 0, .7)
    g = clay("#64863a", .9)
    for x, y, r in ((-4.2, 6, 2.6), (3.6, 7, 3.0), (.4, 8.5, 2.6)):
        ball(r, g, (x, y, -r * .55), (1.5, 1, .9), lump=.06)
    n = clay("#2f5a34", .9)
    for i, (x, y, h) in enumerate(((-2.2, 1.6, 1.5), (-2.7, 2.6, 1.9), (2.3, 2.2, 1.7), (2.9, 3.2, 2.0), (-1.7, 3.6, 1.4))):
        pine(h, n, at=(x, y, 0), seed=i)
    return house(1.05, (.75, .7, 0), (0, 0, -16))


def day(back=("#e9efe9", "#a9c6d8", "#6f9cc4", "#4a76a8")):
    sky(15, (-1, back[0]), (3, back[1]), (8, back[2]), (15, back[3]), power=.7)
    world(.35, (.8, .9, 1))
    lamp((-5, -6, 6), (0, 0, 1.5), 1.2, 950, "#ffe6bf")
    lamp((5, -4, 4), (0, 0, 1.5), 2.6, 260, "#cfe2ff")


def half(d):
    meadow()
    day()
    rainbow(2.55, (0, 4.4, .1), w=.095)
    for i, (x, y, z, s) in enumerate(((-2.1, 4.0, 4.6, 1.0), (1.9, 4.8, 5.1, 1.2), (0, 5.5, 6.2, .9))):
        q = cloud(s, (x, y, z), i, "#c9cfd6")
        move(q, "at", (0, (x, y, z)), (d, (x + .25, y, z)), ease="LINEAR")
    rain(d, 110)
    figure(.62, (-.75, -1.2, 0), (0, 0, 165))
    c, aim = camera((-.4, -9.2, 1.4), (0, 0, 2.0), 40, 2.8, (-.4, -.8, 1.0))
    move(c, "at", (0, (-1.0, -9.6, 1.2)), (d, (.4, -8.8, 1.6)), ease="LINEAR")
    handheld(c, .02, 1)


def whole(d, full, back):
    """The meadow is a stage floor: it sinks, and the hoop is whole."""
    sky(15, (-6, "#dfe8e6"), (0, "#b9d0dc"), (7, "#6f9cc4"), (15, "#4a76a8"), power=.7)
    rainbow(1.78, (0, 1.2, 2.55), w=.085)
    g = group()
    grass = K.Mat("grass", "#5b7a35", .95)
    grass.color(grass.ramp(grass.noise(1.4, 4), (.3, "#55722f"), (.7, "#93a84f"))).bump(grass.noise(8, 4, .7), .7, .06)
    box(5.4, 5, .28, grass.m, (0, 1, 2.2), parent=g, bevel=.08)
    box(5.4, 5, 1.9, wood("#4a3020", "#7a5636", .8), (0, 1, .3), parent=g, bevel=.05)
    house(.72, (1.5, .1, 2.48), (0, 0, -14), parent=g)
    figure(.42, (-1.1, -.7, 2.48), (0, 0, 170), g)
    n = clay("#2f5a34", .9)
    for i, (x, y, h) in enumerate(((-1.9, .6, 1.0), (-2.2, 1.4, 1.25), (2.2, 1.0, 1.1))):
        pine(h, n, at=(x, y, 2.48), seed=i).parent = g
    move(g, "at", (0, (0, 0, 0)), (full - .55, (0, 0, 0)), (full + .25, (0, 0, -3.1)), (back + .1, (0, 0, -3.1)), (back + .8, (0, 0, 0)), ease="SINE", way="EASE_IN_OUT")
    world(.35, (.8, .9, 1))
    lamp((-5, -6, 6), (0, 0, 2.2), 1.2, 950, "#ffe6bf")
    lamp((5, -4, 4), (0, 0, 2.2), 2.6, 260, "#cfe2ff")
    c, aim = camera((.4, -9.6, 2.9), (0, 0, 2.45), 42, 3, (0, .6, 2.6))
    move(c, "at", (0, (1.0, -9.8, 3.2)), (d, (-.6, -9.2, 2.8)), ease="LINEAR")
    handheld(c, .015, 2)


def path(R, b, n, s=1):
    """Where a ray goes in a drop: in, back wall, out, and far away. Light comes from the left, height b."""
    i = math.asin(b)
    r = math.asin(b / n)
    a = math.pi - i                                               # where it enters, as an angle on the circle
    p = [Vector((-4.5, 0, b * R)), Vector((R * math.cos(a), 0, R * math.sin(a)))]
    turn = -(math.pi - 2 * r)
    for _ in range(2):
        a += turn
        p.append(Vector((R * math.cos(a), 0, R * math.sin(a))))
    out = -(4 * r - 2 * i)
    d_ = Vector((-math.cos(out), 0, math.sin(out)))
    return p, p[-1] + d_ * 5


def drop(enters, bounce, out, colors, spread, width=.028):
    R, z = 1.35, 2.75
    g = group((.35, 0, z))
    q = ball(R, bubble(), parent=g)
    q.visible_shadow = False
    p, _ = path(R, .82, 1.333)
    tube([p[0], p[1]], .05, light_mat("#fff6e0", 6), parent=g, smooth=False)
    draw(g.children[-1], max(.02, enters - .4), enters + .1)
    for i, c in enumerate(colors):
        n = 1.333 + spread * (i - 0)
        k, far = path(R, .82, n)
        m = light_mat(c, 5)
        y = -.02 * i
        for (u, v), (t0, t1) in zip(((p[1], k[2]), (k[2], k[3]), (k[3], far)), ((enters + .1, bounce), (bounce, out), (out, out + .5))):
            t = tube([u + Vector((0, y, 0)), v + Vector((0, y, 0))], width, m, parent=g, smooth=False)
            draw(t, t0, t1)
    return g, p


def dark():
    sky(8, (-2, "#101c24"), (3, "#27485a"), (10, "#101c24"), power=.6)
    cyl(9, .3, plain("#11191f", .25), (0, 0, -.3))
    room(.5)
    lamp((-3, -4, 6), (.3, 0, 2.7), 1.2, 200, "#dff0ff")


def inside(d, enters, bounce, out):
    dark()
    drop(max(.45, enters), bounce, out, BOW, .0085)
    lp = lamp((-1.5, -2, .6), (-1.5, 0, 0), 1, 0, "#ff9a7a", seen=False)
    power_key(lp, (0, 0), (out, 0), (out + .4, 60), (d, 60))
    c, aim = camera((.3, -8.8, 2.8), (0, 0, 2.35), 42, 3.2, (.3, -.6, 2.75))
    move(c, "at", (0, (.9, -9.2, 3.0)), (d, (-.5, -8.0, 2.5)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .012, 3)


def angle(d, deg):
    """The same drop, red light only, measured with a brass arc."""
    dark()
    g, p = drop(-1, -.9, -.8, BOW[:1], 0, .045)
    k, far = path(1.35, .82, 1.333)
    e, a0 = k[3], math.radians(180)
    tube([e, e + Vector((-3.6, 0, 0))], .014, plain("#d8dde0", .5), parent=g, smooth=False)
    arc = [e + Vector((1.45 * math.cos(math.radians(180 + a)), -.02, 1.45 * math.sin(math.radians(180 + a)))) for a in range(0, 43, 3)]
    draw(tube(arc, .035, brass(), parent=g, smooth=False), max(.02, deg - .45), deg + .1)
    b = group((-1.35, -1.0, .1), (0, 0, 6))
    q = board("42°", (0, 0, 0), w=1.2, h=.7, size=.56, posts=False, high=0, parent=b, ink="#a8261c")
    move(b, "scale", (0, (.001,) * 3), (max(.01, deg - .05), (.001,) * 3), (deg + .25, (1, 1, 1)), ease="CUBIC", way="EASE_OUT")
    lamp((-3, -6, 2), (-1.0, -1.4, .9), .8, 120, "#fff0dc")
    c, aim = camera((-.6, -8.2, 2.3), (-.1, 0, 2.05), 38, 3.2, (-.4, -.4, 1.7))
    move(c, "at", (0, (-1.3, -8.4, 2.0)), (d, (.2, -7.8, 2.5)), ease="LINEAR")
    handheld(c, .012, 4)


def away(d):
    """Sun at the back, face the other way."""
    ground("#5b7a35", "#93a84f", 11, 0, .7)
    sky(15, (-1, "#8a98a4"), (4, "#6d7d8c"), (14, "#4a5866"), power=.55)
    s = ball(.5, light_mat("#ffd08a", 4), (-1.6, -.35, 2.63))
    tube([(-1.6, -.35, 3.1), (-1.6, -.35, 10)], .012, steel(), smooth=False)
    g, a, b = figure(1.15, (-.35, -.4, 0), (0, 0, 72))
    eye = Vector((.0, -.4, 1.75))
    m = plain("#f1ead8", .6)
    t = tube([eye, eye + Vector((3.2, -.15, -1.75))], .02, m, smooth=False)
    draw(t, .5, 1.5)
    rain(d, 90, 2, 1.5, 7)
    lamp((-4.5, -2, 5.5), (0, 0, 1), .7, 850, "#ffdc9a")
    lamp((3, -7, 3), (0, 0, 1), 2.5, 160, "#cfe0ff")
    world(.25, (.8, .9, 1))
    c, aim = camera((.6, -8.6, 2.0), (0, 0, 2.2), 40, 2.8, (-.2, -.5, 1.6))
    move(c, "at", (0, (1.2, -8.8, 1.7)), (d, (-.3, -8.6, 2.2)), ease="LINEAR")
    handheld(c, .02, 5)


def ring(d, lit, ring):
    """Drops hang in front of the watcher. The ones at 42 degrees light up."""
    ground("#4a662f", "#7d9147", 11, 0, .7)
    sky(14, (-1, "#56626e"), (4, "#414c58"), (14, "#262e38"), power=.5)
    figure(.72, (0, -2.7, 0), (0, 0, 180))
    C, r = Vector((0, 1.6, 3.0)), random.Random(3)
    dim = glass((.85, .93, .97), .9)
    a = ball(.05, dim, (0, 0, -60), (1, 1, 1.15))
    a.visible_shadow = False
    for i in range(190):
        x, z = r.uniform(-3.3, 3.3), r.uniform(.4, 6.8)
        q = math.hypot(x, z - C.z)
        if abs(q - 1.75) > .17:
            copy(a, (x, C.y + r.uniform(-.5, .5), z), scale=.7 + .7 * r.random()).visible_shadow = False
    N = 46
    b = ball(.075, light_mat("#ff1406", 1.5), (0, 0, -60), (1, 1, 1.15))
    for i in range(N):
        n = math.radians(90 + (i // 2 + 1 if i % 2 else -(i // 2)) * 360 / N)
        o = copy(b, C + Vector((1.75 * math.cos(n), 0, 1.75 * math.sin(n))))
        t = lit + (i / N) * max(.5, ring + .5 - lit)
        move(o, "scale", (0, (.001,) * 3), (t, (.001,) * 3), (t + .18, (1.25,) * 3), (t + .5, (1, 1, 1)), ease="SINE", way="EASE_OUT")
    x = plain("#e9e2d0", .6)
    for k in (45, -45):
        box(.34, .02, .045, x, (C.x, C.y - .1, C.z), (0, k, 0), bevel=0)
    lp = lamp((0, .2, 2.75), (0, 1.6, 2.7), 2.4, 0, "#ff5a40", seen=False)
    power_key(lp, (0, 0), (lit, 0), (ring + .6, 90), (d, 90))
    lamp((-3.5, -8, 5), (0, 0, 1), .8, 520, "#ffdc9a")
    world(.2, (.8, .9, 1))
    c, aim = camera((.4, -10.2, 2.1), (0, 0, 2.5), 42, 3.4, (0, .8, 2.7))
    move(c, "at", (0, (1.0, -10.4, 1.9)), (d, (-.4, -9.4, 2.3)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .015, 6)


def climb(d):
    sky(15, (-1, "#7d8d9c"), (3, "#9fb6c8"), (7, "#e8d2b0"), (14, "#5f93c8"), power=.7)
    for i, (x, y, z, s) in enumerate(((-1.7, 1.2, 2.3, 1.2), (1.6, 1.6, 2.1, 1.3), (0, 2.6, 2.6, 1.4), (-2.6, 3.4, 2.7, 1.4), (2.8, 3.6, 2.8, 1.5), (.2, .4, 1.85, .95))):
        cloud(s, (x, y, z), i, "#dfe3e8")
    rain(d, 130, 4, -1, 2.5, top=1.9)
    ground("#4a662f", "#7d9147", 11, 0, .7)
    p = airplane(.85, (-2.6, .2, 2.3), (0, -24, 14))
    move(p, "at", (0, (-2.6, .3, 2.5)), (d, (1.1, -.6, 5.0)), ease="SINE", way="EASE_OUT")
    move(p, "rot", (0, (0, -30, 16)), (d, (0, -12, 10)), ease="SINE", way="EASE_OUT")
    world(.35, (.85, .92, 1))
    lamp((-5, -4, 8), (0, 0, 3.4), 1, 1000, "#ffe2b4")
    lamp((5, -5, 3), (0, 0, 3), 2.6, 260, "#cfe2ff")
    c, aim = camera((.4, -9.6, 2.6), (0, 0, 2.7), 40, 2.8, (0, -.3, 3.4))
    move(aim, "at", (0, (0, 0, 2.2)), (d, (.1, 0, 3.2)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .025, 7)


def circle(d):
    """Above the weather: the whole ring, with the plane's shadow in the middle."""
    cloud_floor()
    g = rainbow(1.75, (0, 2.6, 2.75), w=.07, glow=1.1)
    s = airplane(.42, (0, 3.6, 2.75), (0, 0, 0))
    sh = plain("#5c6b7a", .9)
    for o in s.children:
        o.data.materials.clear()
        o.data.materials.append(sh)
    p = airplane(.92, (-1.0, -1.0, 4.2), (-12, -8, 12))
    move(p, "at", (0, (-1.9, -1.0, 4.35)), (d, (.5, -1.1, 4.75)), ease="LINEAR")
    move(s, "at", (0, (-.35, 3.6, 2.7)), (d, (.25, 3.6, 2.8)), ease="LINEAR")
    world(.45, (.85, .92, 1))
    lamp((-4, -8, 8), (0, 2, 2.8), 1.4, 1500, "#ffe9c8")
    c, aim = camera((.3, -9.2, 2.9), (0, 0, 2.6), 40, 3.4, (0, 1.6, 3))
    move(c, "at", (0, (1.0, -9.6, 3.2)), (d, (-.5, -8.6, 2.7)), ease="LINEAR")
    handheld(c, .025, 8)


def ask(d):
    meadow()
    day()
    rainbow(2.0, (0, 3.6, 1.2), w=.08)
    card("NEXT MYSTERY?", ["echoes?", "mirrors?", "static shock?"], (.05, -1.5, 1.2), (66, 0, 2), 3.2, 2.45)
    for x in (-1.15, 1.15):
        cyl(.05, 1.6, wood(), (x, -1.2, 0))
    c, aim = camera((0, -9.2, 2.3), (0, 0, 1.75), 42, 3, (0, -1.7, 1.2), up=.03)
    move(c, "at", (0, (-.8, -9.4, 2.5)), (d, (.6, -8.9, 2.1)), ease="SINE", way="EASE_OUT")
    handheld(c, .015, 9)


SETS = {"a": half, "b": whole, "c": inside, "d": angle, "e": away, "f": ring, "g": climb, "h": circle, "i": ask}
