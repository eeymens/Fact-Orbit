"""015: saying hi to Voyager 1 takes a whole day."""
import math

from .props3d import *          # noqa: F403

CAPTION = {"c": 1505, "f": 1560, "i": 1540}        # shots with a sign or counter where the words usually stand


def plan(at, s):
    fly, light, hours = at("it", 1) - .05, s[2][0], at("and", 2) - .05
    lday, km, mon, wed = at("light-day", 3), at("that's", 3) - .1, at("monday", 4), at("lands", 4)
    cuts = {"a": (0, s[0][1], {}), "b": (s[1][0], fly, dict(go=at("left", 1))), "c": (fly, s[1][1], dict(v=at("61,000", 1))),
            "d": (light, hours, {}), "e": (hours, s[2][1], {}), "f": (s[3][0], km, dict(cross=lday)),
            "g": (km, s[3][1], dict(n=at("26", 3))), "h": (s[4][0], s[4][1], dict(mon=mon, wed=wed)), "i": (s[5][0], s[5][1], {})}
    heard = [(0, "deep", .8), (.4, "creak", .3), (at("left", 1), "rocket", .9), (fly, "deep", .7), (at("61,000", 1) - .5, "ratchet", .4),
             (light, "deep", .5), (hours, "tick", .4), (s[3][0], "deep", .6), (lday, "swish", .7), (lday + .1, "ding", .4), (at("26", 3) - .3, "ratchet", .4),
             (at("26", 3) + .3, "clunk", .4), (mon, "paper", .8), (wed, "thud", .5), (wed + .1, "paper", .8), (s[5][0], "deep", .5)]
    heard += [(light + .3 + i * .55, "beep", .5) for i in range(7)] + [(hours + i * .25, "tick", .35) for i in range(1, 11)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .3) for i in range(3) for j in range(5)]
    return cuts, heard


def sun(x=-5, y=-5, z=6, p=900):
    lamp((x, y, z), (0, 0, 2.4), .7, p, "#fff0dc")
    lamp((-x, 2, 1), (0, 0, 2.4), 1.6, p * .22, "#7fa0ff")


def hi(d):
    """A HI sign crawls along a wire to the probe."""
    space(d, 1)
    globe(1.4, (-1.45, .5, .5), lon=20)
    v = voyager(.62, (1.05, .5, 4.35), (62, -24, 20))
    move(v, "rot", (0, (62, -24, 20)), (d, (66, -20, 30)), ease="LINEAR")
    a, b = Vector((-.95, -.5, 1.75)), Vector((.75, -.1, 4.0))
    tube([a, b], .012, steel("#c9ced4", .3), smooth=False)
    g = group(a.lerp(b, .1))
    tube([(0, 0, 0), (0, 0, -.22)], .012, steel(), parent=g, smooth=False)
    torus(.05, .012, steel(), (0, 0, 0), (90, 0, 0), g)
    board("HI!", (0, 0, -.88), w=1.1, h=.66, size=.52, posts=False, high=0, parent=g)
    move(g, "at", (0, a.lerp(b, .3) + Vector((0, -.12, 0))), (d, a.lerp(b, .5) + Vector((0, -.12, 0))), ease="LINEAR")
    for i in range(int(d * 2) + 1):
        key(g, "rot", i / 2, (0, 5 if i % 2 else -5, 0), "SINE", "EASE_IN_OUT")
    sun()
    c, aim = camera((.5, -9.6, 2.2), (0, 0, 2.55), 40, 2.4, (-.2, -.5, 2.2))
    move(c, "at", (0, (-.8, -8.6, 1.8)), (d, (.7, -10, 2.6)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .02, 1)


def launch(d, go):
    ground("#6f7a4a", "#a89a63", 11, 0, .5)
    sky(15, (-1, "#ffd3a0"), (4, "#f2a27a"), (9, "#7f9cc0"), (16, "#3f6ea8"), power=.65)
    cyl(1.5, .22, plain("#b9b5ab", .85), (0, 0, 0), bevel=.03)
    st = paint("#a8362a", .5)
    for x in (.75, 1.15):
        for y in (.15, .55):
            box(.05, .05, 3.7, st, (x, y, .2), bevel=0)
    for i in range(9):
        z = .4 + i * .4
        for q in ([(.75, .15, z), (1.15, .15, z + .4)], [(1.15, .15, z), (.75, .15, z + .4)], [(.75, .15, z), (1.15, .15, z)]):
            tube(q, .017, st, smooth=False)
    g = rocket(3.9, (0, 0, .25), word="VOYAGER")
    fl = light_mat("#ffb347", 0)
    f = cyl(.2, 1.3, fl, (0, 0, -1.2), parent=g, bevel=0, r2=.02)
    f.rotation_euler[0], f.location.z = math.pi, .05
    glow_key(fl, (0, 0), (go - .25, 0), (go - .1, 14), (d, 16))
    p = (0, 0, .25)
    move(g, "at", (0, p), (go, p), (go + .5, (0, 0, .5)), (d + .3, (0, 0, .4 + 3.2 * (d + .3 - go))), ease="SINE", way="EASE_IN")
    smoke((0, 0, .2), max(0, go - .2), d, 46, 3, 2.7, .55)
    lp = lamp((0, -1.2, .8), (0, 0, 1.5), .5, 0, "#ff9a3d", seen=False)
    power_key(lp, (0, 0), (go - .25, 0), (go, 260), (d, 340))
    board("1977", (-1.35, -2.0, .35), (0, 0, 8), 1.5, .72, .58, high=.45)
    world(.25, (.8, .85, 1))
    lamp((-5, -3, 5), (0, 0, 1.5), .9, 900, "#ffd2a0")
    lamp((5, -6, 4), (0, 0, 1.5), 2.5, 380, "#dfe8ff")
    c, aim = camera((-.6, -10.2, 1.0), (0, 0, 2.3), 40, 2.6, (-.4, -.6, 1.5))
    move(aim, "at", (0, (0, 0, 2.1)), (go, (0, 0, 2.2)), (d, (0, 0, 3.0)), ease="SINE", way="EASE_IN")
    handheld(c, .02, 2)


def fast(d, v):
    space(d, 3, 520, drift=-3.4)
    g = voyager(.98, (.2, .4, 3.35), (68, -38, 24))
    move(g, "at", (0, (-.5, .8, 3.2)), (d, (.35, .2, 3.45)), ease="SINE", way="EASE_OUT")
    move(g, "rot", (0, (68, -38, 14)), (d, (72, -34, 30)), ease="LINEAR")
    counter((0, -1.6, .35), [(0, 60962), (max(.1, v - .6), 60974), (v + .5, 61000), (d, 61000)], 5, .82, (-8, 0, 0), case=paint("#23303c", .35, True))
    board("km/h", (0, -2.3, -.32), (-8, 0, 0), 1.3, .4, .29, posts=False, high=0)
    sun(-4, -6, 6, 1000)
    c, aim = camera((.3, -9.6, 2.3), (0, 0, 2.15), 40, 2.6, (0, -1.0, 2.2))
    move(c, "at", (0, (-1.0, -9.9, 2.0)), (d, (.7, -9.2, 2.4)), ease="LINEAR")
    handheld(c, .03, 3)


def signal(d):
    """Rings of radio light run from the dish down to Earth."""
    space(d, 5)
    globe(2.1, (-.35, .8, -.35), lon=-95)
    v = voyager(.8, (.75, .6, 5.3), (0, 0, 0))
    a, b = Vector((.55, .55, 4.9)), Vector((-.25, .2, 1.85))
    q = (a - b).to_track_quat("Z", "Y").to_euler()
    v.rotation_euler = ((b - a).to_track_quat("Z", "Y")).to_euler()
    m = light_mat("#ffd27a", 7)
    base = torus(1, .035, m, (0, 0, -80))
    for i in range(8):
        t0 = -1.6 + i * .55
        o = copy(base, a, scale=.3)
        o.rotation_euler = q
        for j in range(13):
            k = j / 12
            t = t0 + k * 2.2
            if t < 0 and t0 + (j + 1) / 12 * 2.2 < 0:
                continue
            key(o, "at", max(0, t), a.lerp(b, k), "LINEAR")
            key(o, "scale", max(0, t), (.3 + .62 * k,) * 3, "LINEAR")
        show(o, max(0, t0), t0 + 2.2)
    sun(-5, -5, 5, 900)
    lamp((.4, -2.4, 3.4), (.2, .4, 3.4), .8, 60, "#ffcf85")
    c, aim = camera((.5, -9.8, 3.0), (.1, .4, 2.65), 38, 2.8, (.1, .2, 3))
    move(c, "at", (0, (-.9, -9.4, 3.8)), (d, (.8, -9.8, 2.6)), ease="LINEAR")
    handheld(c, .02, 4)


def day(d):
    """One full turn of a 24 hour clock beside a listening dish."""
    ground("#8a6a44", "#c9a672", 11, 0, .5, .8)
    sky(15, (-1, "#e8a06a"), (3, "#8a5f86"), (8, "#2c2f63"), (15, "#0d1230"), power=.6)
    antenna(1.25, (-.75, 1.2, 0), (0, 0, -18), tilt=38)
    p = group((.62, -1.1, 0), (0, 0, -8))
    cyl(.06, 1.6, steel("#6d747c", .4), (0, .1, 0), parent=p, bevel=0)
    g, a, b = clock(1.02, (0, 0, 2.05), parent=p, marks=24)
    board("24 HOURS", (0, -.12, .5), w=1.5, h=.42, size=.32, posts=False, high=0, parent=p)
    move(a, "rot", (0, (0, 0, 0)), (d, (0, 360 * d * .9, 0)), ease="LINEAR")
    move(b, "rot", (0, (0, 0, 0)), (d - .15, (0, 360, 0)), (d + 1, (0, 360, 0)), ease="LINEAR")
    s = lamp((-6, -4, 3), (0, 0, 1.5), .8, 900, "#ffb878")                       # the light of a whole day goes by
    move(s, "at", (0, (-6, -4, 2.5)), (d / 2, (0, -5, 7)), (d, (6, -4, 2.5)), ease="SINE", way="EASE_IN_OUT")
    lamp((3, -6, 4), (0, 0, 1.5), 2.4, 260, "#a8bcff")
    world(.25, (.7, .75, 1))
    c, aim = camera((.3, -9, 1.5), (.05, 0, 1.75), 42, 2.6, (.7, -1.2, 2))
    move(c, "at", (0, (-.5, -9.2, 1.3)), (d, (.8, -8.6, 1.8)), ease="LINEAR")
    handheld(c, .015, 5)


def finish(d, cross):
    """The probe flies through a finish ribbon one light-day out."""
    space(d, 7)
    globe(.42, (-1.75, 3, 1.2), lon=20)
    st = steel("#b8bec6", .3)
    for x in (-1.95, 1.95):
        cyl(.05, 4.4, st, (x, -.2, .1), bevel=0)
        ball(.11, paint("#c23b2a", .3), (x, -.2, 4.55))
    b = group((0, -.2, 3.95))
    box(3.9, .05, .82, paper("#f1e8d2"), parent=b, bevel=0)
    text("1 LIGHT-DAY", .56, plain("#8e1f16", .8), (0, -.03, .41), (90, 0, 0), .004, "Anton-Regular", b, spacing=1.06)
    v = voyager(.8, (0, 6, 2.4), (100, 0, 25))
    move(v, "at", (0, (-1.0, 7.5, 2.9)), (cross, (.05, .15, 2.25)), (d, (.3, -2.0, 1.95)), ease="LINEAR")
    red = paint("#d8402f", .4)
    for s in (-1, 1):                                                       # the ribbon parts in the middle
        h = group((s * 1.93, -.2, 2.2))
        n = 7
        prev = h
        for i in range(n):
            q = group((0 if i == 0 else -s * 1.93 / n, 0, 0), parent=prev)
            box(1.93 / n + .01, .02, .17, red, (-s * 1.93 / n / 2, 0, -.08), parent=q, bevel=0)
            move(q, "rot", (0, (0, 0, 0)), (cross - .05, (0, 0, 0)), (cross + .45, (0, s * -4, s * (15 + 2 * i))), (d + .6, (0, s * -16, s * (6 + 3 * i))), ease="SINE", way="EASE_OUT")
            prev = q
    k = group((-1.0, -1.9, .3), (-10, 0, 7))
    box(1.55, .06, 1.35, paper(), parent=k, bevel=.01)
    box(1.55, .07, .36, paint("#b3281c", .5), (0, -.005, 1.0), parent=k, bevel=.01)
    text("NOV", .29, plain("#f7efe0", .7), (0, -.05, 1.18), (90, 0, 0), .003, "Anton-Regular", k)
    text("2026", .62, plain("#1c1c1c", .7), (0, -.04, .5), (90, 0, 0), .003, "Anton-Regular", k)
    sun(-4, -6, 6, 1000)
    c, aim = camera((.4, -9.8, 2.1), (0, 0, 2.35), 40, 3.2, (0, -.4, 2.6))
    move(c, "at", (0, (-.8, -10, 1.9)), (d, (.6, -9.4, 2.3)), ease="LINEAR")
    handheld(c, .02, 6)


def billions(d, n):
    space(d, 9)
    counter((0, -1, 1.05), [(0, 25), (n - .1, 25), (n + .4, 26), (d, 26)], 2, 1.95, case=paint("#8e2f22", .35, True))
    board("BILLION KM", (0, -2.6, .1), (-6, 0, 0), 2.6, .62, .43, posts=False, high=0)
    v = voyager(.42, (1.1, 2, 5.0), (68, -30, 24))
    move(v, "at", (0, (.6, 2, 4.8)), (d, (1.5, 2, 5.1)), ease="LINEAR")
    globe(.34, (-1.5, 1.5, 4.0), lon=20)
    sun(-4, -6, 6, 1000)
    c, aim = camera((.3, -9.4, 2.5), (0, 0, 2.3), 40, 2.6, (0, -1.8, 2.2))
    move(c, "at", (0, (.9, -9.8, 2.7)), (d, (-.4, -9.0, 2.4)), ease="LINEAR")
    handheld(c, .02, 7)


def envelope(ch, at, rot, c="#efe3c8"):
    g = group(at, rot)
    p, k = paper(c), plain("#a88f62", .9)
    box(1.05, .74, .035, p, parent=g, bevel=.006)
    for x in (-1, 1):
        tube([(x * .52, .36, .037), (0, -.02, .042)], .006, k, parent=g, smooth=False)
    cyl(.24, .025, paint("#a8261c", .35), (0, -.03, .035), parent=g)
    text(ch, .34, plain("#f7e6c8", .6), (0, -.03, .063), depth=.003, font="Anton-Regular", parent=g)
    return g


def week(d, mon, wed):
    table()
    cs = ("#b3281c", "#3b6d73", "#3d6b3a")
    for i, w in enumerate(("MON", "TUE", "WED")):
        g = group(((i - 1) * 1.38, .35, 0), (0, 0, (4, -2, 3)[i]))
        box(1.2, .8, 1.35, wood("#a8763f", "#dcb67c", .5), parent=g, bevel=.05)
        box(1.02, .03, .95, paper(), (0, -.41, .2), parent=g, bevel=0)
        text(w, .56, plain(cs[i], .7), (0, -.43, .67), (90, 0, 0), .004, "Anton-Regular", g)
    q = envelope("?", (-1.32, -1.1, 0), (0, 0, 8))
    move(q, "at", (0, (-1.6, -5.5, .5)), (max(.02, mon - .4), (-1.6, -5.5, .5)), (mon + .1, (-1.38, -1.0, .01)), ease="CUBIC", way="EASE_OUT")
    v = voyager(.33, (0, 2.8, 2.7), (70, -20, 20))
    move(v, "rot", (0, (70, -30, 10)), (d, (70, -10, 40)), ease="LINEAR")
    tube([(0, 2.8, 2.8), (0, 2.8, 9)], .008, steel("#c9ced4"), smooth=False)
    a = envelope("!", (1.38, -1.0, 6), (0, 0, -9), "#f6e8b4")
    move(a, "at", (0, (.4, 1.6, 7)), (wed - .75, (.4, 1.6, 7)), (wed - .3, (.95, -.4, 2.6)), (wed + .05, (1.38, -1.0, .01)), ease="SINE", way="EASE_IN")
    move(a, "rot", (0, (40, -30, 30)), (wed - .75, (40, -30, 30)), (wed - .3, (-25, 20, 0)), (wed + .05, (0, 0, -9)), ease="SINE", way="EASE_IN_OUT")
    lamp((-4, -4, 6), (0, 0, .6), .9, 560, "#ffd9a8")
    lamp((4, 1, 4), (0, 0, .6), 1.6, 220, "#8fb6d6")
    c, aim = camera((-.2, -9.6, 3.6), (0, 0, 1.05), 42, 2.8, (0, -.6, .7), up=.07)
    move(c, "at", (0, (-1.0, -9.7, 3.3)), (d, (.8, -9.4, 3.7)), ease="SINE", way="EASE_IN_OUT")
    handheld(c, .012, 8)


def ask(d):
    table(back=("#0c1220", "#2a3050"))
    card("NEXT MISSION?", ["James Webb?", "Juno?", "Hubble?"], (.1, -.55, .01), (0, 0, 4), 3.5, 2.6)
    v = voyager(.55, (-.85, 1.75, .95), (38, -16, 30))
    tube([(-.85, 1.85, .7), (-.85, 1.85, 0)], .03, steel(), smooth=False)
    cyl(.35, .06, steel(), (-.85, 1.85, 0))
    globe(.42, (1.15, 1.6, .62), lon=20)
    cyl(.25, .22, brass(), (1.15, 1.6, 0), r2=.12)
    lamp((-4, -3, 5), (0, 0, .3), .9, 480, "#ffd9a8")
    lamp((4, 2, 3), (0, 0, .3), 1.4, 200, "#8fa6ff")
    c, aim = camera((-.3, -6.2, 6.0), (0, .25, .25), 42, 3.2, (0, -.6, 0), up=.04)
    move(c, "at", (0, (-.8, -6.4, 6.2)), (d, (.6, -5.8, 5.8)), ease="SINE", way="EASE_OUT")
    handheld(c, .012, 9)


SETS = {"a": hi, "b": launch, "c": fast, "d": signal, "e": day, "f": finish, "g": billions, "h": week, "i": ask}
