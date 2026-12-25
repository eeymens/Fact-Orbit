"""The prop shop: things more than one episode needs. Everything stands on z = 0 unless said otherwise."""
import json
import math
import random

from . import kit3d as K
from .kit3d import *            # noqa: F403


# ---------- paper, signs, numbers ----------
def typed(lines, parent, at=(0, 0, 0), size=.34, gap=.52, t=.35, every=.72, c="#16202c", flat=True, font="SpaceMono-Bold", per=.055):
    """Types lines letter by letter, left-aligned from `at`."""
    ink, rot = plain(c, .85), (0, 0, 0) if flat else (90, 0, 0)
    for i, s in enumerate(lines):
        t0 = t + i * every
        p = (at[0], at[1] - i * gap, at[2]) if flat else (at[0], at[1], at[2] - i * gap)
        for j in range(1, len(s) + 1):
            if s[j - 1] == " ":
                continue
            o = text(s[:j], size, ink, p, rot, .0006, font, parent, align="LEFT")
            end = next((q for q in range(j + 1, len(s) + 1) if s[q - 1] != " "), None)
            show(o, t0 + (j - 1) * per, None if end is None else t0 + (end - 1) * per)


def card(title, lines, at, rot=(0, 0, 0), w=3.7, h=2.75, c="#a8261c", paper_c="#f4ecd8", **k):
    """An index card lying flat, with a heading and typed ideas."""
    g = group(at, rot)
    box(w, h, .014, paper(paper_c), parent=g, bevel=0)
    for i in range(7):
        box(w - .2, .008, .0006, plain("#9db4c0", .9), (0, h * .5 - .65 - i * .3, .015), parent=g, bevel=0)
    text(title, .37, plain(c, .8), (0, h * .5 - .36, .015), depth=.0006, font="DMSerifDisplay-Regular", parent=g, spacing=1.05)
    typed(lines, g, (-w / 2 + .35, h * .5 - .86, .015), **k)
    return g


def board(s, at, rot=(0, 0, 0), w=1.9, h=.6, size=.36, dark="#8a5c34", light="#d2a26c", ink="#3a1a10", posts=True, high=1.0, parent=None,
          font="LilitaOne-Regular"):
    """A wooden sign, one line of paint per entry in s."""
    g, m = group(at, rot, parent), wood(dark, light, .7)
    s = [s] if isinstance(s, str) else s
    if posts:
        for x in (-w * .32, w * .32) if w > 1.6 else (0,):
            box(.09, .09, high + h * .7, m, (x, .07, 0), parent=g, bevel=.01)
    box(w, .08, h, m, (0, 0, high), parent=g, bevel=.018)
    for i, q in enumerate(s):
        text(q, size, plain(ink, .8), (0, -.05, high + h - h * (i + .5) / len(s)), (90, 0, 0), .003, font, g)
    return g


def counter(at, keys, digits=3, s=1.0, rot=(0, 0, 0), c="#efe6cf", ink="#17130f", case=None, parent=None):
    """A mechanical counter with turning number wheels. keys: [(seconds, value)]."""
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    m, k, w = case or paint("#26323a", .4), plain(ink, .7), .56
    W = digits * w
    for x in (-W / 2 - .12, W / 2 + .12):
        box(.24, .9, 1.16, m, (x, 0, 0), parent=g, bevel=.05)
    for z in (0, .93):
        box(W + .1, .9, .23, m, (0, 0, z), parent=g, bevel=.04)
    drum = plain(c, .55)
    for d in range(digits):
        h = group((-W / 2 + w * (d + .5), .12, .58), parent=g)
        cyl(.42, w - .03, drum, (-(w - .03) / 2, 0, 0), (0, 90, 0), h, bevel=.01, n=60)
        for n in range(10):
            a = n * 36
            q = group((0, 0, 0), (a, 0, 0), h)
            text(str(n), .4, k, (0, -.425, 0), (90, 0, 0), .003, "Anton-Regular", q)
        p = 10 ** (digits - 1 - d)
        for t, v in keys:
            low = v % p / p if p > 1 else 0
            turn = v // p + (max(0, low - .9) * 10 if p > 1 else v % 1)
            key(h, "rot", t, (-36 * turn, 0, 0), "SINE", "EASE_IN_OUT")
    return g


# ---------- planets ----------
def globe_mat(sea="#1f5f8f", land="#7c9a4e", land2="#c3a468", snow=False):
    m = K.Mat("globe", sea, .32)
    im = m.node("ShaderNodeTexImage")
    im.image = bpy.data.images.load(str(K.ASSETS / "land.png"), check_existing=True)
    im.image.colorspace_settings.name = "Non-Color"
    im.extension = "REPEAT"
    c = m.node("ShaderNodeTexCoord")
    m.link(c.outputs["UV"], im.inputs[0])
    mask = m.ramp(im.outputs[0], (.45, 0.0), (.55, 1.0))
    ground = m.ramp(m.noise(2.6, 4), (.35, land), (.7, land2))
    mix = m.node("ShaderNodeMix")
    mix.data_type = "RGBA"
    m.link(mask, mix.inputs["Factor"])
    mix.inputs[6].default_value = (*rgb(sea), 1)
    m.link(ground, mix.inputs[7])
    out = mix.outputs[2]
    if snow:                                                    # white caps by height
        x = m.node("ShaderNodeSeparateXYZ")
        m.link(m.coords(), x.inputs[0])
        cap = m.node("ShaderNodeMath")
        cap.operation = "ABSOLUTE"
        m.link(x.outputs["Z"], cap.inputs[0])
        m2 = m.node("ShaderNodeMix")
        m2.data_type = "RGBA"
        m.link(m.ramp(cap.outputs[0], (.88, 0.0), (.93, 1.0)), m2.inputs["Factor"])
        m.link(out, m2.inputs[6])
        m2.inputs[7].default_value = (.85, .9, .95, 1)
        out = m2.outputs[2]
    m.color(out)
    m.link(m.ramp(mask, (0, .25), (1, .75)), m.b.inputs["Roughness"])
    return m.bump(mask, .6, .03).m


def globe(r, at=(0, 0, 0), parent=None, lon=0.0, **k):
    """Real coastlines. `at` is the centre, lon the longitude that faces the camera (-y)."""
    return ball(r, globe_mat(**k), at, parent=parent, rot=(0, 0, 90 - lon - 180))


def saturn_model(R=1.0, parent=None, rings=True, at=(0, 0, 0)):
    """Centred on `at`. Returns (group, ring objects)."""
    g = group(at, parent=parent)
    m = K.Mat("saturn", "#d8b77a", .55)
    n = m.noise(1.1 / R, 4, .5, (.04, .04, 3.2), .3)
    m.color(m.ramp(n, (.28, "#8f6238"), (.42, "#cfa668"), (.55, "#e8cf98"), (.72, "#b98a52")))
    ball(R, m.m, scale=(1, 1, .92), parent=g)
    rs = []
    if rings:
        r = K.Mat("ring", "#cdb68c", .7)
        x = r.node("ShaderNodeVectorMath")
        x.operation = "LENGTH"
        r.link(r.coords((1 / R, 1 / R, 0)), x.inputs[0])
        w = r.node("ShaderNodeTexNoise")
        w.noise_dimensions = "1D"
        w.inputs["Scale"].default_value = 11
        r.link(x.outputs["Value"], w.inputs["W"])
        r.color(r.ramp(w.outputs[0], (.32, "#7a6444"), (.5, "#c9ae80"), (.68, "#f0e0b8")))
        for a, b in ((1.24, 1.5), (1.53, 1.95), (2.03, 2.27)):
            rs.append(lathe([(a * R, 0), (b * R, 0)], r.m, parent=g, thick=.012 * R, n=160))
    return g, rs


# ---------- nature ----------
def ground(c1, c2, r=9, z=0.0, bump=.6, scale=1.1, at=(0, 0)):
    m = K.Mat("ground", c1, .95)
    n = m.noise(scale, 4, .62)
    m.color(m.ramp(n, (.3, c1), (.7, c2))).bump(m.noise(scale * 3.4, 4, .72), bump, .09)
    return cyl(r, .5, m.m, (at[0], at[1], z - .5), bevel=.12)


def snow_mat(c="#e9f0f8"):
    m = K.Mat("snow", c, .7)
    m.set("Subsurface Weight", .25)
    m.b.inputs["Subsurface Radius"].default_value = (.08, .12, .18)
    return m.bump(m.noise(2.2, 4, .6), .35, .08).m


def flurry(n, seed, d, size=.02, area=(5, 4, 7), fall=.7, center=(0, 0, 3), mat=None):
    """Snow, dust or sea snow, drifting down past the camera."""
    r, m = random.Random(seed), mat or light_mat("#ffffff", .8)
    a = ball(size, m, (0, 0, -50))
    for i in range(n):
        x, y, z = (center[j] + (r.random() - .5) * 2 * area[j] / (1 if j < 2 else 2) for j in range(3))
        q = copy(a, (x, y, z), scale=.5 + r.random())
        dr = r.uniform(-.3, .3)
        move(q, "at", (0, (x, y, z)), (d, (x + dr * d, y, z - fall * d * (.6 + .8 * r.random()))), ease="LINEAR")


def pine(h, m_needle, trunk=None, at=(0, 0, 0), seed=0, snow=None):
    r, objs = random.Random(seed), []
    objs.append(cyl(h * .035, h * .3, trunk or wood("#24140b", "#5a3b22"), at, bevel=0, n=10))
    for i in range(5):
        f = i / 5
        rr, z = h * .24 * (1 - f * .82), h * (.16 + f * .66)
        for m, dz, k in ((m_needle, 0, 1),) + (((snow, h * .035, .82),) if snow else ()):
            o = cyl(rr * k, h * .26, m, (at[0], at[1], at[2] + z + dz), bevel=0, n=9, r2=h * .012)
            o.rotation_euler[2] = r.random() * 6
            for v in o.data.vertices:
                v.co.x *= 1 + r.uniform(-.13, .13)
                v.co.y *= 1 + r.uniform(-.13, .13)
            objs.append(o)
    bpy.context.view_layer.update()
    return join(objs)


def germ(c="#7fb241", s=.5, face=True, at=(0, 0, 0), parent=None):
    """A clay germ. Returns (group, body)."""
    g = group(at, parent=parent)
    r = random.Random(5)
    parts = [(0, 0, 0, s)]
    for i in range(14):
        a, b = r.random() * math.tau, math.asin(r.uniform(-.9, .9))
        for q, k in ((1.0, .2), (1.28, .13), (1.42, .15)):
            parts.append((s * q * math.cos(a) * math.cos(b), s * q * math.sin(a) * math.cos(b), s * q * math.sin(b), s * k))
    b = blob(parts, clay(c, .4), s * .09, parent=g)
    if face:
        w, k = plain("#f7f4ea", .2), plain("#0c0c0c", .1)
        for x in (-1, 1):
            ball(s * .24, w, (x * s * .34, -s * .86, s * .2), parent=g)
            ball(s * .12, k, (x * s * .3, -s * 1.05, s * .2), parent=g)
    return g, b


# ---------- animals ----------
def swim(o, d, deg=16, period=2.6, axis="Z"):
    """Bends the body from side to side."""
    m = o.modifiers.new("swim", "SIMPLE_DEFORM")
    m.deform_method, m.deform_axis = "BEND", axis
    n = int(d / period * 2) + 3
    for i in range(n):
        m.angle = math.radians(deg if i % 2 else -deg)
        m.keyframe_insert("angle", frame=i * period / 2 * FPS)
    return m


def shark(L=5.0, at=(0, 0, 0), rot=(0, 0, 0), d=5, parent=None, res=.05, deg=16, period=2.6):
    """A Greenland shark swimming towards +x: thick, round-nosed, small fins, dark eyes."""
    g = group(at, rot, parent)
    s = L / 5
    m = K.Mat("shark", "#5b6166", .55)
    n = m.noise(1.7 / s, 4, .65)
    m.color(m.ramp(n, (.3, "#3d4347"), (.55, "#646b6e"), (.8, "#8b8f8c"))).bump(m.noise(14 / s, 4, .7), .25, .02)
    p = [(1.9, 0, -.02, .36, 1.2, 1, .85), (1.45, 0, 0, .47, 1.3, 1, .95), (.8, 0, .02, .58, 1.4, 1, 1), (0, 0, .02, .6, 1.5, 1, 1.02),
         (-.8, 0, .02, .48, 1.5, .95, 1), (-1.45, 0, .03, .32, 1.5, .85, 1), (-2.0, 0, .05, .2, 1.7, .7, 1), (2.2, 0, .02, .24, 1.1, 1, .8)]
    parts = [blob([(x * s, y * s, z * s, r * s, *q) for x, y, z, r, *q in p], m.m, res * s)]

    def fin(pts, at_, rot_, th=.09):
        parts.append(slab([(x * s, y * s) for x, y in pts], th * s, m.m, [q * s for q in at_], rot_, bevel=th * .42 * s))
    fin([(.32, 0), (.1, .34), (-.2, .46), (-.3, .4), (-.22, 0)], (-.15, 0, .52), (90, 0, 0))                 # back
    fin([(.2, 0), (.02, .22), (-.2, .28), (-.16, 0)], (-1.45, 0, .25), (90, 0, 0), .07)
    fin([(.35, -.12), (.1, .28), (-.42, .98), (-.6, 1.02), (-.42, .35), (-.32, .05), (-.4, -.35), (-.56, -.62), (-.34, -.6), (.02, -.24)],
        (-2.38, 0, .04), (90, 0, 0), .09)                                                                    # tail
    for y in (-1, 1):
        q = [(.26, 0), (.12, .42), (-.22, .86), (-.42, .84), (-.3, 0)]
        fin(q if y > 0 else [(a_, -b_) for a_, b_ in q], (.72, y * .4, -.3), (y * -24, 0, 0), .1)
        fin([(a_ * .6, y * b_ * .5) for a_, b_ in q], (-1.1, y * .2, -.28), (y * -30, 0, 0), .07)
    dark = plain("#1b1d1f", .5)
    for y in (-1, 1):
        parts.append(ball(.07 * s, plain("#0d1210", .06), (1.98 * s, y * .335 * s, .1 * s)))
        for i in range(5):                                             # gill slits
            parts.append(tube([((1.12 - i * .1) * s, y * (.475 + i * .008) * s, .16 * s), ((1.09 - i * .1) * s, y * (.51 + i * .008) * s, 0),
                               ((1.12 - i * .1) * s, y * (.465 + i * .008) * s, -.18 * s)], .013 * s, dark))
    parts.append(tube([(2.05 * s, -.29 * s, -.17 * s), (2.27 * s, -.12 * s, -.19 * s), (2.3 * s, 0, -.19 * s), (2.27 * s, .12 * s, -.19 * s),
                       (2.05 * s, .29 * s, -.17 * s)], .013 * s, dark))
    bpy.context.view_layer.update()
    body = join(parts)
    body.parent = g
    if deg:
        swim(body, d, deg, period)
    return g


def frog(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None, c1="#6b4a2a", c2="#b58a55", eyes=True, frost=0.0, skin=None):
    """A wood frog sitting, looking towards -y. Brown, with the dark mask behind the eyes."""
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    m = K.Mat("frog", c1, .42)
    n = m.noise(2.4, 4, .6)
    col = m.ramp(n, (.35, c1), (.7, c2))
    m.color(col).bump(m.noise(16, 3, .6), .3, .02)
    if frost:
        mix = m.node("ShaderNodeMix")
        mix.data_type = "RGBA"
        k = m.node("ShaderNodeMath")
        k.operation, k.name = "MULTIPLY", "frost"
        k.inputs[1].default_value = 1
        m.link(m.ramp(m.noise(3.2, 4, .75), (.62 - frost * .45, 0.0), (.78 - frost * .35, 1.0)), k.inputs[0])
        m.link(k.outputs[0], mix.inputs["Factor"])
        m.link(col, mix.inputs[6])
        mix.inputs[7].default_value = (.72, .82, .92, 1)
        m.color(mix.outputs[2])
    p = [(0, .25, .42, .5, 1, 1.2, .8), (0, -.3, .58, .42, 1.1, 1, .75), (0, -.62, .56, .26, 1.35, 1, .7), (0, .62, .32, .34, 1, 1, .8)]
    for x in (-1, 1):
        p += [(x * .27, -.45, .84, .15)]
        if True:
            p += [(x * .56, .45, .3, .27, .75, 1.35, .8), (x * .72, .1, .14, .15, .9, 1.4, .8), (x * .74, .3, .06, .12, 1, 2, .5),
                  (x * .8, -.12, .04, .09, 1.2, 1.7, .5), (x * .42, -.45, .28, .13, .8, .9, 1.6), (x * .5, -.6, .06, .1, 1.1, 1.4, .5)]
            for q in (-1, 0, 1):
                p += [(x * .5 + q * .09, -.75, .03, .045, .8, 2, .6), (x * .82 + q * .1, -.32, .03, .045, .8, 2.2, .6)]
    body = blob(p, skin or m.m, .045, parent=g)
    if frost:                                              # the frost node can be keyed: melt(g, ...)
        body["frost"] = 1
    if eyes:
        for x in (-1, 1):
            ball(.115, plain("#c9962e", .1), (x * .33, -.5, .87), parent=g)
            ball(.075, plain("#050505", .05), (x * .375, -.555, .88), (.7, .8, .8), parent=g)
        for x in (-1, 1):
            ball(.12, plain("#24170e", .5), (x * .43, -.33, .68), (.25, 1.5, .55), parent=g, rot=(0, 0, x * -14))
    return g


def bee(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None, flap=5.0):
    """A felt bee facing -x, wings beating."""
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    m = K.Mat("bee", "#e8a817", .85)
    x = m.node("ShaderNodeSeparateXYZ")
    m.link(m.coords((1, 1, 1)), x.inputs[0])
    w = m.node("ShaderNodeMath")
    w.operation, w.inputs[1].default_value = "SINE", 0
    k = m.node("ShaderNodeMath")
    k.operation, k.inputs[1].default_value = "MULTIPLY", 13
    m.link(x.outputs["X"], k.inputs[0])
    m.link(k.outputs[0], w.inputs[0])
    m.color(m.ramp(w.outputs[0], (.45, "#e8a817"), (.55, "#1d140b"))).bump(m.noise(26, 3, .7), .6, .03)
    blob([(.45, 0, 0, .42, 1.35, 1, 1), (.95, 0, -.05, .22, 1.3, 1, 1)], m.m, .05, parent=g)
    f = clay("#c98f1c", .9)
    ball(.32, f, (-.12, 0, .05), parent=g, lump=.15)
    ball(.24, clay("#2b1d10", .7), (-.48, 0, .02), parent=g)
    for y in (-1, 1):
        ball(.11, plain("#0a0a0a", .08), (-.56, y * .16, .08), (.7, .7, 1.1), g)
        tube([(-.6, y * .08, .18), (-.75, y * .14, .36), (-.92, y * .16, .38)], .017, plain("#17100a"), parent=g)
        for i in range(3):
            tube([(-.2 + i * .2, y * .2, -.2), (-.25 + i * .22, y * .36, -.36), (-.28 + i * .26, y * .3, -.58)], .02, plain("#17100a"), parent=g)
        h = group((-.05, y * .1, .3), parent=g)
        gl = glass((.86, .92, .95), .8)
        o = ball(.5, gl, (.18, y * .5, .06), (.55, 1, .02), h, rot=(0, 0, y * -20))
        o.visible_shadow = False
        n = int(flap * 12)
        for i in range(n):
            key(h, "rot", i / 12, (y * (35 if i % 2 else -12), 0, 0), "LINEAR")
    return g


FUR = [(0, 0, .95, 1, 1.35, .9, .85), (.75, 0, 1.0, .8, 1, .95, .95), (-.85, 0, .95, .85, 1, 1, .95), (1.55, 0, 1.12, .62, 1, 1, .9),
       (1.95, 0, .98, .36, 1, 1.05, .8)] + [
    q for y in (-1, 1) for q in ((.85, y * .42, .35, .3, 1, 1, 1.3), (-.95, y * .45, .35, .33, 1, 1, 1.3), (1.0, y * .44, .08, .26, 1.3, 1, .6),
                                 (-.8, y * .47, .08, .27, 1.3, 1, .6), (1.35, y * .33, 1.62, .2, .7, .8, 1.2))]


def wombat(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None):
    """A clay wombat facing +x."""
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    f = K.Mat("fur", "#6b4b36", .8)
    f.color(f.ramp(f.noise(3, 4), (.3, "#4f3626"), (.7, "#8a6549"))).set("Subsurface Weight", .12)
    f.bump(f.noise(9, 4, .6, (1, 3.5, 3.5)), .55, .06)
    nose = plain("#1c1412", .32)
    blob(FUR, f.m, .05, parent=g)
    ball(.16, nose, (2.27, 0, 1.08), (.6, 1.15, .8), g)
    for y in (-1, 1):
        ball(.09, plain("#050505", .05), (1.9, y * .37, 1.3), parent=g)
        ball(.018, light_mat("#ffffff", 3), (1.96, y * .43, 1.345), parent=g)
        for i in range(3):
            ball(.035, nose, (1.36, y * (.36 + .08 * i), .05), (1.6, .7, .7), g)
    return g


def poop_mat():
    m = K.Mat("poop", "#5a3a22", .75)
    return m.bump(m.noise(7, 4, .7), .7, .05).m


# ---------- machines and tools ----------
def voyager(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None):
    """The probe. Its dish looks along +z."""
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    white, dark, gold, st = plain("#e9e6df", .45), plain("#1b1d21", .5), brass("#d9a23c", .22), steel("#aeb4ba", .3)
    lathe([(.0001, .0), (.35, .02), (.7, .1), (1.0, .22), (1.25, .37)], white, parent=g, thick=.035)
    torus(1.25, .025, white, (0, 0, .37), parent=g)
    for i in range(3):
        a = i / 3 * math.tau
        tube([(.75 * math.cos(a), .75 * math.sin(a), .12), (0, 0, .95)], .016, dark, parent=g, smooth=False)
    cyl(.2, .1, white, (0, 0, .9), parent=g)
    cyl(.09, .3, dark, (0, 0, .02), parent=g)
    cyl(.55, .34, gold, (0, 0, -.42), parent=g, bevel=.02, n=10)
    cyl(.58, .04, dark, (0, 0, -.1), parent=g, n=10)
    cyl(.16, .02, brass("#ffca5c", .12), (0, -.545, -.25), (90, 0, 0), g)           # the golden record
    for x, y, L in ((1, .25, 2.1), (-1, .2, 1.7)):
        for k in (-.05, .05):
            tube([(x * .4, y + k, -.25), (x * L, y + k, -.3)], .014, st, parent=g, smooth=False)
        for j in range(9):
            q = .4 + (L - .4) * j / 8
            tube([(x * q, y - .05, -.27), (x * min(L, q + .18), y + .05, -.28)], .009, st, parent=g, smooth=False)
    for i in range(3):
        cyl(.13, .3, dark, (1.4 + i * .33, .25, -.3), (0, 90, 0), g, n=12)
    box(.34, .3, .3, white, (-1.75, .2, -.5), parent=g)
    cyl(.08, .22, dark, (-1.75, .05, -.35), (90, 0, 0), g)
    tube([(0, .4, -.3), (.35, 3.1, -.5)], .02, st, parent=g, smooth=False)
    for y in (-1, 1):
        tube([(-.3, -.4, -.4), (-.9 * y - .2, -1.7, -1.0)], .012, st, parent=g, smooth=False)
    return g


def rocket(h=3.2, at=(0, 0, 0), parent=None, word="", c="#ece8de", trim="#b9382c"):
    g = group(at, parent=parent)
    r, w, t = h * .09, plain(c, .4), paint(trim, .35)
    lathe([(.0001, h), (r * .45, h * .93), (r * .8, h * .85), (r, h * .77), (r, h * .06), (r * .8, h * .04), (r * .8, h * .03)], w, parent=g, n=64)
    for z in (.3, .62):
        cyl(r * 1.02, h * .03, t, (0, 0, h * z), parent=g, bevel=0)
    for x in (-1, 1):
        lathe([(.0001, h * .62), (r * .4, h * .57), (r * .62, h * .5), (r * .62, h * .05), (r * .5, h * .03)], w, (x * r * 1.6, 0, 0), g, n=48)
        cyl(r * .65, h * .03, t, (x * r * 1.6, 0, h * .45), parent=g, bevel=0)
    for i, ch in enumerate(word):
        text(ch, r * 1.1, plain("#20242a", .7), (0, -r * 1.01, h * (.73 - i * .055)), (90, 0, 0), .003, "Anton-Regular", g)
    return g


def smoke(at, t, d, n=34, seed=1, spread=2.4, s=.5, c="#d9d3cb"):
    """Cotton-wool smoke rolling outwards from `at`, from second t on."""
    r, m = random.Random(seed), clay(c, .95)
    a = ball(1, m, (0, 0, -60), lump=.35, seed=seed)
    for i in range(n):
        an, q = r.random() * math.tau, .2 + r.random()
        x, y = spread * q * math.cos(an), .7 * spread * q * math.sin(an)
        t0, k = t + r.random() * .9, s * (.55 + .8 * r.random())
        o = copy(a, at, (r.random() * 360, r.random() * 360, 0))
        move(o, "scale", (0, (.001,) * 3), (t0, (.001,) * 3), (t0 + .9, (k,) * 3), (d + .5, (k * 1.25,) * 3), ease="SINE", way="EASE_OUT")
        move(o, "at", (0, at), (t0, at), (t0 + 1.2, (at[0] + x, at[1] + y, at[2] + k * (.3 + r.random()))),
             (d + 1, (at[0] + x * 1.3, at[1] + y * 1.3, at[2] + k * (.6 + 1.2 * r.random()))), ease="SINE", way="EASE_OUT")


def clock(r=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None, marks=12, words=(), face="#f1ead8", rim=None):
    """A wall clock facing the camera. Returns (group, long hand, short hand); turn the hands with rot (0, deg, 0)."""
    g = group(at, rot, parent)
    k = plain("#17191c", .6)
    cyl(r, .12, plain(face, .6), (0, 0, 0), (90, 0, 0), g)
    torus(r, r * .07, rim or paint("#2f6f73", .3), (0, -.1, 0), (90, 0, 0), g)
    for i in range(marks):
        a = i / marks * math.tau
        big = i % (marks // 4) == 0
        q = group((r * .84 * math.sin(a), -.13, r * .84 * math.cos(a)), (0, math.degrees(a), 0), g)
        box(r * (.05 if big else .025), .01, r * (.16 if big else .1), k, (0, 0, -r * .06), parent=q, bevel=0)
    for w, z, s in words:
        text(w, r * s, k, (0, -.13, r * z), (90, 0, 0), .003, "Anton-Regular", g)
    hs = []
    for L, w, y, c in ((.72, .035, -.2, k), (.48, .06, -.17, k)):
        h = group((0, y, 0), parent=g)
        box(r * w * 1.6, .02, r * L, c, (0, 0, -r * .08), parent=h, bevel=.004)
        hs.append(h)
    cyl(r * .07, .12, paint("#c23b2a", .3), (0, -.12, 0), (90, 0, 0), g)
    return g, hs[0], hs[1]


def antenna(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None, tilt=35):
    """A ground station: a white dish on a small building."""
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    w, st = plain("#e8e6e0", .45), steel("#9aa1a8", .4)
    box(1.1, .9, .5, plain("#c9c2b4", .8), parent=g, bevel=.03)
    box(.24, .02, .32, plain("#3a4c55", .4), (-.25, -.46, .02), parent=g, bevel=0)
    cyl(.22, .7, w, (0, 0, .5), parent=g, r2=.15)
    h = group((0, 0, 1.3), (tilt, 0, 0), g)
    lathe([(.0001, .0), (.4, .04), (.8, .16), (1.15, .36)], w, parent=h, thick=.04)
    for i in range(4):
        a = i / 4 * math.tau + .5
        tube([(.8 * math.cos(a), .8 * math.sin(a), .16), (0, 0, .95)], .018, st, parent=h, smooth=False)
    cyl(.12, .12, st, (0, 0, .88), parent=h)
    return g


# ---------- whole places ----------
def table(c1="#3a1f10", c2="#7a4a28", back=("#1a2830", "#3f5f66"), y=5.5):
    """A wooden desk with a painted wall behind it, for close, quiet shots."""
    box(16, 11, .3, wood(c1, c2, .38), (0, 1, -.3), bevel=.03)
    sky(y, (-1, back[0]), (6, back[1]), (14, back[0]), power=.3)
    room(.6)


def space(d, seed=1, n=420, back=("#03040a", "#0a1024", "#1b1838"), y=22, drift=0.0):
    """Stars on a dark painted wall. drift moves them sideways, in units a second."""
    sky(y, (-14, back[0]), (0, back[1]), (9, back[2]), (22, back[0]), power=1)
    r = random.Random(seed)
    ms = [light_mat(c, p) for c, p in (("#ffffff", 5), ("#ffd9a8", 4), ("#a9c8ff", 4))]
    bs = [ball(.03, m, (0, 0, -90)) for m in ms]
    g = group()
    for i in range(n):
        z = r.uniform(-13, 20)
        copy(r.choice(bs), (r.uniform(-14, 14 + abs(drift) * d), r.uniform(12, 20), z), scale=.4 + 1.6 * r.random() ** 4, parent=g)
    if drift:
        move(g, "at", (0, (0, 0, 0)), (d, (drift * d, 0, 0)), ease="LINEAR")
    world(.06, (.5, .6, 1))


def outback(d, n=230, sun=(-5, 3, 4.5), clear_at=2.0):
    """Red earth, dry grass and an evening sky."""
    ground("#7d4526", "#c98a55", bump=.7, scale=1.2)
    r, straw = random.Random(1), plain("#c9a65a", .8)
    tufts = []
    for k in range(4):
        tufts.append(join([tube([(0, 0, 0), (r.uniform(-.06, .06), 0, .25), (r.uniform(-.25, .25), r.uniform(-.2, .2), r.uniform(.4, .8))], .009, straw) for _ in range(4)]))
        tufts[-1].location.z = -60
    for i in range(n):
        a, q = r.random() * math.tau, 2.4 + r.random() ** .6 * 5
        x, y = q * math.cos(a), q * math.sin(a)
        if y > -clear_at or abs(x) > 2.6:
            copy(tufts[i % 4], (x, y, 0), (0, 0, r.random() * 360), .7 + .6 * r.random())
    sky(14, (-1, "#ffb36b"), (3, "#f58a62"), (8, "#8a6a93"), (15, "#3a4a80"), power=.6)
    world(.2, (.8, .8, 1))
    lamp(sun, (0, 0, 1), .8, 900, "#ffb070")
    lamp((4, -6, 5), (0, 0, 1), 2.5, 420, "#ffe6d0")


def water(d, floor=0.0, seed=1, y=16, n=70, power=.5, deep="#04161c", mid="#0b3f49", top="#3d9aa0"):
    """Cold green water with light coming down through the ice. floor: height of the sea bed."""
    sky(y, (-3, deep), (3, mid), (10, top), power=power)
    ground("#1d3230", "#46605a", 15, floor, .8, .8)
    r, st = random.Random(seed), clay("#2c3f3d", .9)
    a = ball(.5, st, (0, 0, -20), lump=.5, seed=2)
    for i in range(26):
        copy(a, (r.uniform(-8, 8), r.uniform(1.5, 11), floor + .02), (0, 0, r.random() * 360), (.3 + r.random(), .4 + r.random(), .25 + .6 * r.random()))
    flurry(n, seed, d, .014, (4.5, 4, 6), .1, (0, -1.5, 2.6), light_mat("#a9d6d4", .7))
    world(.1, (.35, .75, .8))
    for i, x in enumerate((-4.2, -1.4, 1.5, 4.4)):
        q = ray((x + 1.5, 7 + i, 5.4), (0, 9 + 3 * i, 0), 2.6 + .5 * (i % 2), 14)
        move(q, "at", (0, (x + 1.5, 7 + i, 5.4)), (d, (x + 1.9, 7 + i, 5.4)), ease="LINEAR")
    lamp((-2, 2, 9), (0, 0, 1.5), 2.6, 900, "#9fe8e2")
    lamp((3.5, -6, 3), (0, 0, 1.5), 2.4, 240, "#bfe6ea")


def ray(at, rot, w, h, c="#6fe0dc", power=.9):
    """A soft shaft of light: bright in the middle, gone at the edges and at the bottom."""
    m = bpy.data.materials.new("ray")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    o, mx, tr, e, co, x = (t.nodes.new(k) for k in ("ShaderNodeOutputMaterial", "ShaderNodeMixShader", "ShaderNodeBsdfTransparent",
                                                    "ShaderNodeEmission", "ShaderNodeTexCoord", "ShaderNodeSeparateXYZ"))
    e.inputs[0].default_value, e.inputs[1].default_value = (*rgb(c), 1), power

    def math_(op, a, b=0.0):
        q = t.nodes.new("ShaderNodeMath")
        q.operation = op
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)):
                q.inputs[i].default_value = v
            else:
                t.links.new(v, q.inputs[i])
        return q.outputs[0]
    t.links.new(co.outputs["Generated"], x.inputs[0])
    across = math_("POWER", math_("SINE", math_("MULTIPLY", x.outputs["X"], math.pi)), 2)
    alpha = math_("MULTIPLY", math_("MULTIPLY", across, math_("POWER", x.outputs["Z"], 1.6)), .32)
    t.links.new(alpha, mx.inputs[0])
    t.links.new(tr.outputs[0], mx.inputs[1])
    t.links.new(e.outputs[0], mx.inputs[2])
    t.links.new(mx.outputs[0], o.inputs[0])
    q = box(w, .002, h, m, at, rot, bevel=0)
    q.data.transform(Matrix.Translation((0, 0, -h / 2)))
    q.visible_shadow = False
    return q


# ---------- little people, houses, planes ----------
def figure(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None, coat="#e0a92c", hood=True, skin="#d9a27a", legs="#2c3b52"):
    """A peg-doll person looking towards -y. Returns (group, right arm, left arm); arms swing with rot."""
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    c, k, b = clay(coat, .5), clay(skin, .5), clay(legs, .6)
    lathe([(.0001, 1.32), (.17, 1.3), (.22, 1.2), (.3, .85), (.4, .42), (.38, .4), (.0001, .42)], c, parent=g, n=48)
    for x in (-1, 1):
        cyl(.1, .4, b, (x * .15, 0, .06), parent=g)
        ball(.14, plain("#7c2f22" if hood else "#d8dade", .35), (x * .15, -.05, .08), (.9, 1.35, .7), g)
    ball(.29, k, (0, 0, 1.55), parent=g)
    if hood:
        o = ball(.335, c, (0, .05, 1.58), parent=g)
        ball(.27, k, (0, -.1, 1.55), (.95, .95, 1), g)
    for x in (-1, 1):
        ball(.03, plain("#141414", .2), (x * .1, -.36 if hood else -.28, 1.58), parent=g)
    arms = []
    for x in (1, -1):
        h = group((x * .2, 0, 1.16), (0, x * -28, 0), g)
        cyl(.085, .5, c, (0, 0, -.5), parent=h, bevel=.03)
        ball(.09, k, (0, 0, -.55), parent=h)
        arms.append(h)
    return g, arms[0], arms[1]


def astronaut(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None):
    g, r, l = figure(s, at, rot, parent, coat="#e9e8e4", hood=False, skin="#e9e8e4", legs="#e9e8e4")
    ball(.39, plain("#efeeea", .25), (0, .02, 1.6), parent=g)
    ball(.31, plain("#c98f2c", .06, 1), (0, -.13, 1.6), (1, .9, .82), g)
    box(.52, .26, .66, plain("#d9d8d3", .5), (0, .3, .72), parent=g, bevel=.05)
    box(.22, .06, .15, plain("#3a4b5c", .5), (0, -.31, .95), parent=g, bevel=.02)
    return g, r, l


def cloud(s=1.0, at=(0, 0, 0), seed=0, c="#eef0f2", parent=None):
    r = random.Random(seed)
    p = [(0, 0, 0, .5, 1.3, .9, .9)] + [(x * .5 + r.uniform(-.1, .1), r.uniform(-.15, .15), r.uniform(-.08, .16) - abs(x) * .06, .42 - abs(x) * .06 + r.uniform(0, .08), 1, .9, .9) for x in (-2, -1, 1, 2)]
    m = K.Mat("cotton", c, .95)
    m.set("Subsurface Weight", .3)
    m.b.inputs["Subsurface Radius"].default_value = (.1, .1, .1)
    m.bump(m.noise(5, 4, .75), .55, .06)
    o = blob(p, m.m, .07, at, parent=parent)
    o.scale = (s, s, s)
    return o


def house(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), wall="#d8c8a8", roof="#8e3b2c", lit=0.0, snow=False, parent=None, w=1.0, h=.8):
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    box(w, .8, h, clay(wall, .8), parent=g, bevel=.02)
    r = slab([(-w * .62, 0), (w * .62, 0), (0, w * .52)], .98, clay(roof, .7), (0, 0, h), (90, 0, 0), g)
    if snow:
        slab([(-w * .6, .06), (0, w * .58), (w * .6, .06), (w * .66, .1), (0, w * .7), (-w * .66, .1)], 1.02, snow_mat(), (0, 0, h), (90, 0, 0), g)
    win = light_mat("#ffc56b", lit) if lit else plain("#2a3a48", .2)
    for x in (-w * .24, w * .24):
        box(.2, .02, .26, win, (x, -.405, h * .42), parent=g, bevel=0)
        box(.02, .03, .26, plain("#efe6d2", .7), (x, -.41, h * .42), parent=g, bevel=0)
    return g


def airplane(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None, trim="#c23b2a"):
    """A toy airliner flying towards +x."""
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    w, t, k = paint("#eceae4", .25), paint(trim, .3), plain("#1d2a36", .15)
    f = lathe([(.0001, -1.5), (.1, -1.4), (.26, -.8), (.3, -.3), (.3, .8), (.25, 1.15), (.14, 1.36), (.0001, 1.45)], w, parent=g, n=48)
    f.rotation_euler = (0, math.pi / 2, 0)
    for y in (-1, 1):
        slab([(.35, 0), (-.1, y * 1.6), (-.34, y * 1.6), (-.35, 0)], .05, w, (.15, y * .15, -.06), (y * 5, 0, 0), g, .015)
        slab([(.2, 0), (-.12, y * .6), (-.26, y * .6), (-.2, 0)], .04, w, (-1.22, 0, .08), parent=g, bevel=.012)
        cyl(.1, .36, t, (.02, y * .72, -.2), (0, 90, 0), g)
        for i in range(9):
            box(.07, .02, .08, k, (-.75 + i * .2, y * .295, .05), parent=g, bevel=0)
    slab([(.25, 0), (-.2, .62), (-.42, .62), (-.25, 0)], .05, t, (-1.2, 0, .18), (90, 0, 0), g, .015)
    return g


# ---------- sky things ----------
def moon_mat():
    m = K.Mat("moon", "#a9a59d", .95)
    v = m.node("ShaderNodeTexVoronoi")
    v.feature = "SMOOTH_F1"
    v.inputs["Scale"].default_value = 3.2
    v.inputs["Smoothness"].default_value = .25
    m.link(m.coords(), v.inputs["Vector"])
    pit = m.ramp(v.outputs[0], (.0, .25), (.2, .3), (.27, 1.0), (.36, .55), (1.0, .55))
    m.color(m.ramp(m.noise(1.5, 4, .6), (.35, "#6f6d69"), (.55, "#a8a49b"), (.75, "#cfcac0")))
    m.bump(pit, .75, .06)
    b2 = m.node("ShaderNodeBump")
    b2.inputs["Strength"].default_value, b2.inputs["Distance"].default_value = .4, .03
    m.link(m.noise(7, 4, .7), b2.inputs["Height"])
    old = m.b.inputs["Normal"].links[0].from_socket
    m.link(old, b2.inputs["Normal"])
    m.link(b2.outputs[0], m.b.inputs["Normal"])
    return m.m


def moon(r=1.0, at=(0, 0, 0), parent=None, rot=(0, 0, 0)):
    return ball(r, moon_mat(), at, parent=parent, rot=rot, lump=.0)


def rainbow(R, at=(0, 0, 0), rot=(90, 0, 0), w=.085, parent=None, colors=("#c8261e", "#e3722a", "#efc02e", "#3f9a46", "#2f74c0", "#3e3f9c", "#7b3f98"), glow=0.0):
    """Painted hoops, red outside. Stands up facing the camera; bury the lower half for the usual bow."""
    g = group(at, rot, parent)
    for i, c in enumerate(colors):
        torus(R - i * w * 1.75, w, light_mat(c, glow) if glow else clay(c, .45), parent=g)
    return g


def draw(o, t0, t1):
    """A tube is drawn from its first point to its last."""
    c = o.data
    if t1 <= 0:
        return o
    for t, v in ((0, 0.0), (t0, 0.0), (t1, 1.0)):
        c.bevel_factor_end = v
        c.keyframe_insert("bevel_factor_end", frame=t * FPS)
    show(o, max(.001, t0))
    return o


def flame_mat(c, power=6.0, edge=1.7, veil=0.0):
    """Bright inside, soft at the edges. veil: how much shows through even in the middle."""
    m = bpy.data.materials.new("flame")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    o, mx, tr, e, w, p = (t.nodes.new(k) for k in ("ShaderNodeOutputMaterial", "ShaderNodeMixShader", "ShaderNodeBsdfTransparent",
                                                   "ShaderNodeEmission", "ShaderNodeLayerWeight", "ShaderNodeMath"))
    e.name = "lit"
    e.inputs[0].default_value, e.inputs[1].default_value = (*rgb(c), 1), power
    p.operation, p.inputs[1].default_value = "POWER", edge
    w.inputs[0].default_value = .35
    t.links.new(w.outputs["Facing"], p.inputs[0])
    r = t.nodes.new("ShaderNodeMapRange")
    r.inputs["To Min"].default_value = veil
    t.links.new(p.outputs[0], r.inputs["Value"])
    t.links.new(r.outputs[0], mx.inputs[0])
    t.links.new(e.outputs[0], mx.inputs[1])
    t.links.new(tr.outputs[0], mx.inputs[2])
    t.links.new(mx.outputs[0], o.inputs[0])
    return m


def flame(h, at, d, c="#ff9a3a", core="#fff2d0", power=5.0, t0=0.0, parent=None, seed=0):
    """A flickering flame that lights at t0. Returns (group, outer material)."""
    g, r, m = group(at, parent=parent), random.Random(seed), flame_mat(c, power, 1.5, .3)
    shape = [(.0001 + .47 * (i / 28) ** .5 * (1 - i / 28) ** 1.15, i / 28) for i in range(29)][::-1]
    a = lathe([(x * h, z * h) for x, z in shape], m, parent=g, n=40)
    b = lathe([(x * h * .55, z * h * .6 + .02) for x, z in shape], flame_mat(core, power * .8, 1.1, .1), parent=g, n=32)
    for o in (a, b):
        o.visible_shadow = False
    move(g, "scale", (0, (.001,) * 3 if t0 > 0 else (1, 1, 1)), (max(.001, t0), (.001,) * 3 if t0 > 0 else (1, 1, 1)), (t0 + .22, (1, 1, 1.12)), ease="SINE")
    n = int((d - t0) * 9)
    for i in range(n):
        t = t0 + .3 + i / 9
        key(g, "scale", t, (1 + r.uniform(-.07, .07), 1, 1 + r.uniform(-.12, .1)), "SINE")
        key(g, "rot", t, (0, r.uniform(-4, 4), 0), "SINE")
    return g, m


def burst(at, t, d, c, R=1.8, n=110, seed=1, power=14, life=2.4, rise=True, size=.03):
    """A firework: a rising spark, then a sphere of sparks that slows down, sinks and goes out."""
    m, r = light_mat(c, power), random.Random(seed)
    a = ball(size, m, (0, 0, -70))
    p0 = Vector(at)
    if rise:
        s = copy(a, (at[0], at[1], at[2] - 4.5), (0, 0, 0), 1.2)
        s.scale = (1, 1, 6)
        move(s, "at", (max(0, t - .7), (at[0] - .25, at[1], at[2] - 4.6)), (max(.02, t), at), ease="SINE", way="EASE_OUT")
        show(s, max(.001, t - .7), max(.04, t))
    for i in range(n):
        z = 1 - 2 * (i + .5) / n
        an = i * 2.399963 + r.uniform(-.1, .1)
        q = Vector((math.sqrt(1 - z * z) * math.cos(an), math.sqrt(1 - z * z) * math.sin(an), z)) * R * r.uniform(.88, 1.04) * (.58 if i % 4 == 0 else 1)
        o = copy(a, at)
        o.rotation_euler = q.to_track_quat("Z", "Y").to_euler()
        for f, k, dr, s in ((0, .02, 0, 1), (.14, .5, 0, 5), (.4, .8, .02, 4.5), (.9, .97, .14, 3), (1.6, 1.05, .42, 1.6), (life, 1.08, .8, .01)):
            tt = t + f
            if tt < 0:
                continue
            key(o, "at", tt, p0 + q * k + Vector((0, 0, -dr)), "LINEAR")
            key(o, "scale", tt, (min(1, s), min(1, s), s), "LINEAR")
        show(o, max(.001, t), min(d + 1, t + life))
    lp = lamp((at[0], at[1] - 1.5, at[2]), (at[0], at[1] - .5, 0), 1.2, 0, c, seen=False)
    power_key(lp, *((q, v) for q, v in ((max(0, t - .04), 0), (max(.02, t + .06), 420), (t + .7, 200), (t + life, 0))))
    return m


def ruler(at=(0, 0, 0), cm=5, w=5.4, h=.95, parent=None):
    """A standing ruler facing the camera, centred on `at`; 1 unit is a centimetre."""
    r, k = group(at, parent=parent), plain("#17130f", .7)
    box(w, .12, h, wood("#b98a4e", "#e6c48c", .5), parent=r, bevel=.02)
    for i in range(cm * 10 + 1):
        b, x = i % 10 == 0, -cm / 2 + i * .1
        q = .4 if b else (.28 if i % 5 == 0 else .18)
        box(.014 if b else .008, .004, q, k, (x, -.063, h - q), parent=r, bevel=0)
        if b:
            text(str(i // 10), .27, k, (x + .13, -.063, .32), (90, 0, 0), .002, "SpaceMono-Bold", r)
    text("cm", .2, k, (cm / 2 - .15, -.063, .15), (90, 0, 0), .002, "SpaceMono-Bold", r)
    return r


def bubble(c="#bfe4f2", rim=.9):
    """See-through in the middle with a pale rim and highlights: a drop you can look into without bending what is inside."""
    m = flame_mat(c, rim, 3.2)
    t = m.node_tree
    mx, tr, e = (next(n for n in t.nodes if n.bl_idname == k) for k in ("ShaderNodeMixShader", "ShaderNodeBsdfTransparent", "ShaderNodeEmission"))
    for q in list(t.links):
        if q.to_node == mx and q.to_socket != mx.inputs[0]:
            t.links.remove(q)
    t.links.new(tr.outputs[0], mx.inputs[1])
    t.links.new(e.outputs[0], mx.inputs[2])
    g, m2, f = (t.nodes.new(k) for k in ("ShaderNodeBsdfGlossy", "ShaderNodeMixShader", "ShaderNodeFresnel"))
    g.inputs["Roughness"].default_value, f.inputs[0].default_value = .05, 1.33
    out = next(n for n in t.nodes if n.bl_idname == "ShaderNodeOutputMaterial")
    t.links.new(f.outputs[0], m2.inputs[0])
    t.links.new(mx.outputs[0], m2.inputs[1])
    t.links.new(g.outputs[0], m2.inputs[2])
    t.links.new(m2.outputs[0], out.inputs[0])
    return m


def cloud_floor(seed=4, n=170, y=5.4, x=6.5, z=(-3.5, 9), c="#e4e9ef"):
    """A bank of cumulus seen from above, standing up like a wall."""
    r, m = random.Random(seed), K.Mat("cumulus", c, .95)
    m.set("Subsurface Weight", .3)
    m.bump(m.noise(2.2, 4, .7), .7, .12)
    bs = [ball(1, m.m, (0, 0, -60), lump=.28, seed=i) for i in range(3)]
    for i in range(n):
        q = r.uniform(.45, 1.25)
        copy(r.choice(bs), (r.uniform(-x, x), y + .5 - q * .45, r.uniform(*z)), (r.random() * 360, r.random() * 360, 0), q)


# ---------- leaves, wood, soil ----------
def leaves(n, size, mat, spots, seed=0, at=(0, 0, 0), parent=None):
    """Loose leaves filling balls: spots = [(x, y, z, r, flatness)]."""
    r, v, f = random.Random(seed), [], []
    w = [q[3] ** 2 for q in spots]
    for _ in range(n):
        x, y, z, R, k = r.choices(spots, w)[0]
        p = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized() * R * r.random() ** .3
        p = Vector((x + p.x, y + p.y, z + p.z * k))
        a = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized()
        b = a.orthogonal().normalized()
        s, i = size * r.uniform(.6, 1.3), len(v)
        v += [p - a * s, p + b * s * .7, p + a * s, p - b * s * .7]
        f.append((i, i + 1, i + 2, i + 3))
    me = bpy.data.meshes.new("leaves")
    me.from_pydata(v, [], f)
    o = bpy.data.objects.new("leaves", me)
    bpy.context.collection.objects.link(o)
    return K._done(o, mat, at, parent=parent, smooth=False)


def leaf_mat(c1="#d98a12", c2="#f2c02e"):
    m = K.Mat("leaf", c1, .6)
    m.color(m.ramp(m.noise(2.4, 3, .7), (.35, c1), (.65, c2)))
    m.set("Subsurface Weight", .15)
    return m.m


def bark():
    """White aspen bark with dark eyes and scars."""
    m = K.Mat("bark", "#e8e4d6", .75)
    n = m.noise(5, 4, .65, (.7, .7, 3.4))
    m.color(m.ramp(n, (.3, "#2b2620"), (.38, "#cfc9b8"), (.6, "#eeeade")))
    return m.bump(n, .4, .02).m


def aspen(h, at=(0, 0, 0), seed=0, mb=None, ml=None, n=900):
    """A tall, thin, golden aspen as one object."""
    r = random.Random(seed)
    k = r.uniform(-.05, .05) * h
    p = [tube([(0, 0, -.05), (k, 0, h * .4), (k * .4, 0, h * .7), (0, 0, h * .84)], h * .021, mb)]
    for i in range(6):
        z, a = h * (.42 + i * .08), r.random() * math.tau
        p.append(tube([(k * .8, 0, z), (h * .1 * math.cos(a), h * .1 * math.sin(a), z + h * .08)], h * .007, mb))
    q = [(r.uniform(-.07, .07) * h, r.uniform(-.07, .07) * h, h * (.45 + .098 * i), h * (.13 - .01 * i), 1) for i in range(6)]
    p.append(leaves(n, h * .017, ml, q, seed))
    bpy.context.view_layer.update()
    o = join(p)
    o.location = at
    return o


def soil(c1="#3a2417", c2="#6a452b"):
    m = K.Mat("soil", c1, .97)
    n = m.noise(2.2, 5, .7)
    return m.color(m.ramp(n, (.3, c1), (.7, c2))).bump(m.noise(7, 5, .8), .9, .08).m


def deer(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None):
    """A clay deer facing +x with its head down. Returns (group, head group)."""
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    m = K.Mat("deer", "#8a5a34", .75)
    m.color(m.ramp(m.noise(2.2, 4), (.3, "#6e4424"), (.7, "#9c6c3e"))).bump(m.noise(12, 4, .6, (1, 3, 3)), .3, .02)
    p = [(0, 0, 1.3, .42, 1.5, .85, .95), (.6, 0, 1.36, .36, 1.1, .85, 1), (-.62, 0, 1.36, .36, 1.1, .9, 1), (.95, 0, 1.4, .22, 1.2, .8, 1.1)]
    for x, y in ((.62, .17), (.55, -.17), (-.72, .19), (-.65, -.19)):
        p += [(x, y, .98, .17, 1, .8, 1.6), (x + .02, y, .6, .09, .9, .9, 2.2), (x, y, .25, .07, .9, .9, 2.3), (x + .03, y, .05, .075, 1.3, 1, .8)]
    blob(p, m.m, .045, parent=g)
    ball(.12, plain("#efe6d6", .8), (-1.05, 0, 1.45), (.8, .8, 1.2), g)
    h = group((.98, 0, 1.42), (0, 0, 0), g)
    blob([(.12, 0, .02, .17, 1.4, .8, 1), (.34, 0, .0, .15, 1.3, .8, .95), (.55, 0, -.02, .17, 1.2, .85, .95), (.8, 0, -.07, .1, 1.5, .85, .85)], m.m, .035, parent=h)
    ball(.055, plain("#17110d", .3), (.93, 0, -.06), parent=h)
    for y in (-1, 1):
        ball(.035, plain("#060606", .05), (.62, y * .125, .05), parent=h)
        ball(.1, m.m, (.42, y * .2, .1), (1.5, .8, .35), h, rot=(y * 30, 0, y * 60))
        tube([(.45, y * .06, .12), (.4, y * .14, .34), (.5, y * .22, .55)], .02, plain("#d9c7a2", .6), parent=h)
        tube([(.42, y * .13, .3), (.56, y * .12, .42)], .016, plain("#d9c7a2", .6), parent=h)
    return g, h


def soccer(r=.3, at=(0, 0, 0), parent=None):
    g = group(at, parent=parent)
    ball(r, plain("#f1f0ec", .35), parent=g)
    k, phi = plain("#17181a", .4), (1 + 5 ** .5) / 2
    for a in (-1, 1):
        for b in (-1, 1):
            for v in ((0, a, b * phi), (a, b * phi, 0), (b * phi, 0, a)):
                v = Vector(v).normalized()
                o = cyl(r * .33, r * .03, k, v * r * .955, parent=g, bevel=0, n=5)
                o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
    return g


# ---------- kitchen ----------
def honey_mat():
    return plain("#e39a04", .05, coat_weight=1, subsurface_weight=.2, emission_color=(*rgb("#e08a00"), 1), emission_strength=.14)


def jar(s=1.0, at=(0, 0, 0), fill=.78, honey=None, label="HONEY", parent=None):
    """A glass jar of honey. Returns (group, honey)."""
    g = group(at, parent=parent)
    g.scale = (s, s, s)
    q = cyl(.66, 1.45 * fill, honey or honey_mat(), (0, 0, .06), parent=g, bevel=.05)
    o = lathe([(.0001, 0), (.66, 0), (.72, .06), (.72, 1.25), (.66, 1.42), (.56, 1.5), (.56, 1.66)], glass((.97, .98, .95), .8), parent=g)
    o.visible_shadow = False
    torus(.56, .03, glass(), (0, 0, 1.66), parent=g).visible_shadow = False
    if label:
        n, a = 15, math.radians(48)
        w = [( .727 * math.sin(-a + 2 * a * i / n), -.727 * math.cos(-a + 2 * a * i / n)) for i in range(n + 1)]
        me = bpy.data.meshes.new("label")
        me.from_pydata([(x, y, z) for x, y in w for z in (.42, .98)], [], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)])
        l_ = bpy.data.objects.new("label", me)
        bpy.context.collection.objects.link(l_)
        K._done(l_, paper("#f4ead0"), parent=g)
        for i, ch in enumerate(label):
            b = math.radians((i - (len(label) - 1) / 2) * 15.5)
            text(ch, .27, plain("#6a2f12", .8), (.735 * math.sin(b), -.735 * math.cos(b), .7), (90, 0, math.degrees(b)), .003, "LilitaOne-Regular", g)
    return g, q


def lid(s=1.0, at=(0, 0, 0), parent=None, c="#b3281c"):
    g = group(at, parent=parent)
    g.scale = (s, s, s)
    cyl(.64, .22, paint(c, .3), parent=g, bevel=.03)
    for i in range(40):
        a = i / 40 * math.tau
        cyl(.018, .17, paint(c, .3), (.64 * math.cos(a), .64 * math.sin(a), .02), parent=g, bevel=0, n=8)
    return g


def dip(o, *keys):
    """Shorthand for a position animation that eases in and out."""
    move(o, "at", *keys, ease="SINE", way="EASE_IN_OUT")


# ---------- ice ----------
def ice(c="#cfe6f7"):
    return plain(c, .12, coat_weight=1, subsurface_weight=.35, emission_color=(*rgb("#9fc8f0"), 1), emission_strength=.1)


def flake(R=1.5, seed=1, mat=None, at=(0, 0, 0), rot=(90, 0, 0), parent=None, th=.07, arms=None):
    """A snowflake; the seed decides how its six arms look. Stands facing the camera. arms: a list that receives the six arm groups."""
    g, r, m = group(at, rot, parent), random.Random(seed), mat or ice()
    br = [(k, r.uniform(.18, .5) * (1.15 - k)) for k in sorted(r.uniform(.28, .92) for _ in range(r.choice((3, 4, 5))))]
    tip, plate = r.choice((0, 1, 2)), r.uniform(.12, .24)
    cyl(R * plate, th, m, (0, 0, -th / 2), parent=g, bevel=.012, n=6)
    cyl(R * plate * .55, th * 1.7, m, (0, 0, -th * .85), parent=g, bevel=.012, n=6)
    for i in range(6):
        h = group((0, 0, 0), (0, 0, i * 60), g)
        box(R, R * .055, th, m, (R / 2, 0, -th / 2), parent=h, bevel=.012)
        for k, L in br:
            for y in (-1, 1):
                q = group((R * k, 0, 0), (0, 0, y * 60), h)
                box(R * L, R * .04, th * .8, m, (R * L / 2, 0, -th * .4), parent=q, bevel=.01)
        if tip:
            cyl(R * (.05 + .035 * tip), th, m, (R, 0, -th / 2), parent=h, bevel=.01, n=6)
        if arms is not None:
            arms.append(h)
    return g


def thermometer(at=(0, 0, 0), h=2.6, keys=((0, .5),), rot=(0, 0, 0), parent=None, c="#c9261c"):
    """A wall thermometer; keys = [(seconds, fill 0..1)]."""
    g = group(at, rot, parent)
    box(.62, .1, h + .5, wood("#8a5c34", "#d2a26c", .5), parent=g, bevel=.05)
    box(.42, .02, h, plain("#f4efe2", .6), (0, -.055, .32), parent=g, bevel=0)
    red = plain(c, .15)
    ball(.13, red, (0, -.09, .24), parent=g)
    o = cyl(.045, h * .9, red, (0, -.09, .3), parent=g, bevel=0)
    move(o, "scale", *((t, (1, 1, max(.02, v))) for t, v in keys), ease="SINE", way="EASE_IN_OUT")
    k = plain("#1c1c1c", .7)
    for i in range(19):
        box(.12 if i % 3 else .2, .006, .012, k, (.12, -.07, .42 + i * h * .046), parent=g, bevel=0)
    return g


def sunball(r, at=(0, 0, 0), parent=None, power=1.5):
    """A sun with a surface: yellow in the middle, orange at the rim, slightly mottled."""
    m = bpy.data.materials.new("sun")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    o, e, w, n, a, c, x = (t.nodes.new(k) for k in ("ShaderNodeOutputMaterial", "ShaderNodeEmission", "ShaderNodeLayerWeight", "ShaderNodeTexNoise",
                                                    "ShaderNodeMath", "ShaderNodeValToRGB", "ShaderNodeTexCoord"))
    n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 3.2 / r, 4
    t.links.new(x.outputs["Object"], n.inputs["Vector"])
    w.inputs[0].default_value = .4
    a.operation, a.inputs[2].default_value = "MULTIPLY_ADD", -.18
    a.inputs[1].default_value = .4
    t.links.new(n.outputs[0], a.inputs[0])
    b = t.nodes.new("ShaderNodeMath")
    b.operation = "ADD"
    t.links.new(a.outputs[0], b.inputs[0])
    t.links.new(w.outputs["Facing"], b.inputs[1])
    t.links.new(b.outputs[0], c.inputs[0])
    q = c.color_ramp.elements
    q[0].position, q[0].color = .1, (*rgb("#ffc93a"), 1)
    q[1].position, q[1].color = .95, (*rgb("#d8480a"), 1)
    k = q.new(.5)
    k.color = (*rgb("#ff9a14"), 1)
    t.links.new(c.outputs[0], e.inputs[0])
    e.inputs[1].default_value, e.name = power, "lit"
    t.links.new(e.outputs[0], o.inputs[0])
    return ball(r, m, at, parent=parent)


def melt(g, *keys):
    """Fades a frosted frog's frost: (seconds, 0..1)."""
    for o in g.children:
        for sl in o.material_slots:
            n = sl.material.node_tree.nodes.get("frost")
            if n:
                for t, v in keys:
                    n.inputs[1].default_value = v
                    n.inputs[1].keyframe_insert("default_value", frame=t * FPS)


def hop(o, t0, t1, a, b, h=1.0):
    """One jump from a to b."""
    a, b = Vector(a), Vector(b)
    for i in range(9):
        k = i / 8
        p = a.lerp(b, k)
        p.z += h * 4 * k * (1 - k)
        key(o, "at", t0 + (t1 - t0) * k, p, "LINEAR")


def cut_open(objs, at, size, parent=None):
    """Takes a box-shaped bite out of solids, for showing what is inside."""
    c = box(*size, None, at, parent=parent, bevel=0)
    c.hide_render = True
    for o in objs:
        m = o.modifiers.new("cut", "BOOLEAN")
        m.object, m.operation, m.solver = c, "DIFFERENCE", "EXACT"
    return c


def lava(c1="#ff5a0a", c2="#ffd23a", power=1.4, scale=1.6, speed=.35, d=5):
    """Molten stuff that crawls."""
    m = bpy.data.materials.new("lava")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    o, e, n, c, x = (t.nodes.new(k) for k in ("ShaderNodeOutputMaterial", "ShaderNodeEmission", "ShaderNodeTexNoise", "ShaderNodeValToRGB", "ShaderNodeTexCoord"))
    n.noise_dimensions = "4D"
    n.inputs["Scale"].default_value, n.inputs["Detail"].default_value, n.inputs["Distortion"].default_value = scale, 4, 1.6
    for s_, v in ((0, 0), (d, speed * d)):
        n.inputs["W"].default_value = v
        n.inputs["W"].keyframe_insert("default_value", frame=s_ * FPS)
    t.links.new(x.outputs["Object"], n.inputs["Vector"])
    t.links.new(n.outputs[0], c.inputs[0])
    q = c.color_ramp.elements
    q[0].position, q[0].color = .34, (*rgb("#6a1204"), 1)
    q[1].position, q[1].color = .68, (*rgb(c2), 1)
    q.new(.5).color = (*rgb(c1), 1)
    t.links.new(c.outputs[0], e.inputs[0])
    e.inputs[1].default_value, e.name = power, "lit"
    t.links.new(e.outputs[0], o.inputs[0])
    return m


def compass(s=1.0, at=(0, 0, 0), rot=(0, 0, 0), parent=None):
    """A brass compass lying flat. Returns (group, needle); turn the needle with rot (0, 0, deg)."""
    g = group(at, rot, parent)
    g.scale = (s, s, s)
    b, k = brass(), plain("#1c1c1c", .7)
    lathe([(.0001, 0), (1.1, 0), (1.18, .08), (1.18, .34), (1.1, .42), (1.0, .36)], b, parent=g)
    cyl(1.02, .02, paper("#f3ead2"), (0, 0, .16), parent=g, bevel=0)
    for i in range(36):
        q = group((0, 0, .182), (0, 0, i * 10), g)
        box(.02 if i % 9 else .035, .1 if i % 9 else .16, .002, k, (0, .9, 0), parent=q, bevel=0)
    for i, ch in enumerate("NESW"):
        a = math.radians(90 - i * 90)
        text(ch, .26, plain("#a8261c", .7) if i == 0 else k, (.66 * math.cos(a), .66 * math.sin(a), .182), depth=.002, font="DMSerifDisplay-Regular", parent=g)
    for i in range(8):
        slab([(0, .42 if i % 2 == 0 else .26), (.06, .06), (-.06, .06)], .002, plain("#c9983f" if i % 2 else "#7a4a1c", .6), (0, 0, .181), (0, 0, i * 45), g)
    n = group((0, 0, .27), parent=g)
    slab([(0, .84), (.09, 0), (-.09, 0)], .02, paint("#c4281c", .25), parent=n)
    slab([(0, -.84), (.09, 0), (-.09, 0)], .02, steel("#c9d0d6", .2), parent=n)
    cyl(.07, .05, b, (0, 0, -.01), parent=n)
    tube([(0, 1.2, .2), (0, 1.34, .2)], .1, b, parent=g, smooth=False)
    torus(.16, .03, b, (0, 1.52, .2), parent=g)
    return g, n


def chain(pts, n=4):
    """Fills the gaps of a limb: [(x, y, z, r)] or [(x, y, z, r, sx, sy, sz)] become many overlapping balls for `blob`."""
    out = []
    for a, b in zip(pts, pts[1:]):
        a, b = (*a, 1, 1, 1)[:7], (*b, 1, 1, 1)[:7]
        out += [tuple(u + (v - u) * i / n for u, v in zip(a, b)) for i in range(n)]
    return out + [(*pts[-1], 1, 1, 1)[:7]]


def polar_map(at=(0, 0, 0), size=7.0, k=2.6, center=(0, 0), land="#c9a86a", sea="#7fa6a8"):
    """The Arctic seen from above the pole, land raised like thick paper. k: units for 45 degrees of latitude; Greenwich points down."""
    n = 520
    v = [(-size / 2 + size * i / n, -size / 2 + size * j / n, 0) for j in range(n + 1) for i in range(n + 1)]
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]
    me = bpy.data.meshes.new("map")
    me.from_pydata(v, [], f)
    uv = me.uv_layers.new()
    w = [0.0] * (2 * len(me.loops))
    for i, l_ in enumerate(me.loops):
        x, y, _ = v[l_.vertex_index]
        w[2 * i], w[2 * i + 1] = ((x / k + center[0]) + 2) / 4, ((y / k + center[1]) + 2) / 4
    uv.data.foreach_set("uv", w)
    o = bpy.data.objects.new("map", me)
    bpy.context.collection.objects.link(o)
    im = bpy.data.images.load(str(K.ASSETS / "arctic.png"), check_existing=True)
    im.colorspace_settings.name = "Non-Color"
    m = K.Mat("map", sea, .9)
    t, c, mix = m.node("ShaderNodeTexImage"), m.node("ShaderNodeTexCoord"), m.node("ShaderNodeMix")
    t.image = im
    mix.data_type = "RGBA"
    m.link(c.outputs["UV"], t.inputs[0])
    m.link(t.outputs[0], mix.inputs["Factor"])
    fibre = m.noise(5, 5, .7)
    for s_, q in ((6, sea), (7, land)):
        dark = "#" + "".join(f"{int(int(q[i:i + 2], 16) * .84):02x}" for i in (1, 3, 5))
        m.link(m.ramp(fibre, (.35, dark), (.65, q)), mix.inputs[s_])
    m.color(mix.outputs[2]).bump(m.noise(40, 3, .7), .15, .01)
    at = (at[0], at[1], at[2] + .036)
    K._done(o, m.m, at)
    d, x = o.modifiers.new("d", "DISPLACE"), bpy.data.textures.new("arctic", "IMAGE")
    x.image = im
    d.texture, d.texture_coords, d.strength, d.mid_level = x, "UV", .075, 0
    box(size + .02, size + .02, .03, paper(sea), (at[0], at[1], at[2] - .032), bevel=0)
    ink = plain("#3a5a5e", .9)
    c0 = Vector((at[0] - center[0] * k, at[1] - center[1] * k, at[2] + .012))
    for r in (.222, .444, .667, .889):
        p = [(c0.x + r * k * math.cos(a), c0.y + r * k * math.sin(a), c0.z) for a in [i / 60 * math.tau for i in range(60)]]
        if all(abs(q[0] - at[0]) < size / 2 and abs(q[1] - at[1]) < size / 2 for q in p):
            tube(p, .007, ink, closed=True)
    return o
