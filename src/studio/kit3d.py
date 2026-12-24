"""A small film studio on top of Blender: materials, lights, a camera and things to put in front of it.

Everything is a physical object on a miniature set. No floating labels: words are engraved, printed, stamped or lit.
"""
import math
import random
from pathlib import Path

try:
    import bpy
    from mathutils import Matrix, Vector
except ImportError:                     # the planning step only reads the cuts, on a machine without Blender
    bpy = Matrix = Vector = None

from .plan import FPS

ASSETS = Path(__file__).resolve().parents[2] / "assets"
FONTS = ASSETS / "fonts"


# ---------- set ----------
def clear(w, h, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.render.fps = FPS
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
    c = s.cycles
    c.device, c.samples, c.use_adaptive_sampling, c.adaptive_threshold = "CPU", samples, True, .08
    c.use_denoising, c.denoiser = True, "OPENIMAGEDENOISE"
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 4, 1, 3
    c.transmission_bounces, c.transparent_max_bounces = 2, 14
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 4
    s.render.use_persistent_data = True
    s.render.use_motion_blur, s.render.motion_blur_shutter = True, .45
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Punchy"
    s.view_settings.exposure = 1.15
    s.world = bpy.data.worlds.new("w")
    world(.02)
    return s


def world(strength, color=(.6, .7, 1)):
    n = bpy.context.scene.world.node_tree.nodes if bpy.context.scene.world.node_tree else None
    if n is None:
        bpy.context.scene.world.use_nodes = True
        n = bpy.context.scene.world.node_tree.nodes
    b = n.get("Background") or n.new("ShaderNodeBackground")
    if "World Output" not in n:
        o = n.new("ShaderNodeOutputWorld")
        bpy.context.scene.world.node_tree.links.new(b.outputs[0], o.inputs[0])
    b.inputs[0].default_value, b.inputs[1].default_value = (*color, 1), strength


def room(strength=1.0, warm="#ffd9ae", cool="#6f8fc4"):
    """Soft surroundings for metal and glass to reflect: a warm window left, a cool one right. The backdrop hides them."""
    w = bpy.context.scene.world
    world(1)
    t = w.node_tree
    b = t.nodes["Background"]
    c, x = t.nodes.new("ShaderNodeTexCoord"), t.nodes.new("ShaderNodeSeparateXYZ")
    t.links.new(c.outputs["Generated"], x.inputs[0])
    r = t.nodes.new("ShaderNodeValToRGB")
    e = r.color_ramp.elements
    for _ in range(4):
        e.new(.5)
    dark = (.012, .014, .018)
    for q, (p, v) in zip(e, ((0, dark), (.12, tuple(i * .55 for i in rgb(warm))), (.3, dark), (.72, dark),
                             (.9, tuple(i * .4 for i in rgb(cool))), (1, dark))):
        q.position, q.color = p, (*v, 1)
    m = t.nodes.new("ShaderNodeMapRange")
    m.inputs["From Min"].default_value, m.inputs["From Max"].default_value = -1, 1
    t.links.new(x.outputs["X"], m.inputs["Value"])
    t.links.new(m.outputs[0], r.inputs[0])
    t.links.new(r.outputs[0], b.inputs[0])
    b.inputs[1].default_value = strength


def rgb(c):
    """'#rrggbb' to linear."""
    c = c.lstrip("#")
    v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v)


# ---------- materials ----------
class Mat:
    """Principled material with helpers to wire procedural texture into it."""

    def __init__(self, name, color="#888888", rough=.5, metal=0.0, **k):
        self.m = bpy.data.materials.new(name)
        self.m.use_nodes = True
        self.t = self.m.node_tree
        self.b = next(n for n in self.t.nodes if n.type == "BSDF_PRINCIPLED")
        self.set("Base Color", (*rgb(color), 1))
        self.set("Roughness", rough)
        self.set("Metallic", metal)
        for a, v in k.items():
            self.set(a.replace("_", " ").title().replace("Ior", "IOR"), v)

    def set(self, name, v):
        self.b.inputs[name].default_value = v
        return self

    def node(self, kind, **props):
        n = self.t.nodes.new(kind)
        for a, v in props.items():
            if a in n.inputs:
                n.inputs[a].default_value = v
            else:
                setattr(n, a, v)
        return n

    def link(self, a, b):
        self.t.links.new(a, b)

    def coords(self, scale=(1, 1, 1), kind="Object"):
        c, m = self.node("ShaderNodeTexCoord"), self.node("ShaderNodeMapping")
        m.inputs["Scale"].default_value = scale
        self.link(c.outputs[kind], m.inputs[0])
        return m.outputs[0]

    def noise(self, scale=5, detail=6, rough=.55, stretch=(1, 1, 1), distort=0):
        n = self.node("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = scale, min(detail, 4)
        n.inputs["Roughness"].default_value, n.inputs["Distortion"].default_value = rough, distort
        self.link(self.coords(stretch), n.inputs["Vector"])
        return n.outputs[0]

    def ramp(self, src, *stops):
        """stops: (position, '#colour' or number)."""
        r = self.node("ShaderNodeValToRGB")
        e = r.color_ramp.elements
        while len(e) < len(stops):
            e.new(.5)
        for x, (p, c) in zip(e, stops):
            x.position = p
            x.color = (*rgb(c), 1) if isinstance(c, str) else (c, c, c, 1)
        self.link(src, r.inputs[0])
        return r.outputs[0]

    def color(self, src):
        self.link(src, self.b.inputs["Base Color"])
        return self

    def rough(self, src, a=.3, b=.6):
        self.link(self.ramp(src, (.3, a), (.7, b)), self.b.inputs["Roughness"])
        return self

    def bump(self, src, strength=.2, dist=.02):
        n = self.node("ShaderNodeBump")
        n.inputs["Strength"].default_value, n.inputs["Distance"].default_value = strength, dist
        self.link(src, n.inputs["Height"])
        self.link(n.outputs[0], self.b.inputs["Normal"])
        return self


def platinum():
    m = Mat("platinum", "#d9d6d0", .16, 1)
    m.rough(m.noise(3, 8, .7), .1, .26)
    return m.bump(m.noise(60, 3, .6, (1, 1, 12)), .035, .01).m


def steel(c="#8d949c", r=.35, scratch=.05):
    m = Mat("steel", c, r, 1)
    m.rough(m.noise(4, 9, .7), r * .7, r * 1.5)
    return m.bump(m.noise(40, 4, .7, (1, 1, 9)), scratch, .01).m


def brass(c="#c9983f", r=.24):
    m = Mat("brass", c, r, 1)
    n = m.noise(2.4, 8, .65)
    m.color(m.ramp(n, (.3, "#8f6424"), (.55, c), (.8, "#e3bd6a"))).rough(n, r * 1.6, r * .7)
    return m.m


def wood(dark="#2a150b", light="#6d3f20", rough=.42, grain=1.0):
    m = Mat("wood", light, rough)
    n = m.noise(2.2 * grain, 9, .62, (.35, 5, 5), 1.2)
    m.color(m.ramp(n, (.3, dark), (.7, light))).rough(n, rough * 1.3, rough * .8)
    return m.bump(n, .12, .03).m


def paper(c="#efe6cf"):
    m = Mat("paper", c, .92)
    n = m.noise(7, 9, .7)
    m.color(m.ramp(n, (.25, c), (.95, "#c9b88f")))
    return m.bump(m.noise(120, 3), .12, .004).m


def paint(c, r=.38, chips=False):
    m = Mat("paint", c, r)
    n = m.noise(5, 9, .7)
    m.rough(n, r * .75, r * 1.4)
    if chips:
        m.color(m.ramp(m.noise(6, 12, .75), (.3, "#4b4a48"), (.335, c)))
    return m.bump(m.noise(90, 2), .05, .006).m


def plain(c, r=.6, metal=0.0, **k):
    return Mat("plain", c, r, metal, **k).m


def clay(c, r=.55):
    """Hand-shaped modelling clay: soft light inside, thumb marks outside."""
    m = Mat("clay", c, r)
    m.set("Subsurface Weight", .15)
    m.b.inputs["Subsurface Radius"].default_value = (.12, .07, .05)
    return m.bump(m.noise(4.5, 3, .5), .35, .05).m


def glass(tint=(.93, .97, 1), strength=1.0):
    """Thin glass: clear in the middle, bright on the edge. Clean at few samples."""
    m = bpy.data.materials.new("glass")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    o, mix = t.nodes.new("ShaderNodeOutputMaterial"), t.nodes.new("ShaderNodeMixShader")
    tr, gl, fr = (t.nodes.new(x) for x in ("ShaderNodeBsdfTransparent", "ShaderNodeBsdfGlossy", "ShaderNodeLayerWeight"))
    tr.inputs[0].default_value = (*tint, 1)
    gl.inputs["Roughness"].default_value = .02
    fr.inputs[0].default_value = .22
    mul = t.nodes.new("ShaderNodeMath")
    mul.operation, mul.inputs[1].default_value = "MULTIPLY", strength
    t.links.new(fr.outputs["Fresnel"], mul.inputs[0])
    t.links.new(mul.outputs[0], mix.inputs[0])
    t.links.new(tr.outputs[0], mix.inputs[1])
    t.links.new(gl.outputs[0], mix.inputs[2])
    t.links.new(mix.outputs[0], o.inputs[0])
    return m


def light_mat(c, power):
    m = bpy.data.materials.new("lit")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    e, o = t.nodes.new("ShaderNodeEmission"), t.nodes.new("ShaderNodeOutputMaterial")
    e.name = "lit"
    e.inputs[0].default_value, e.inputs[1].default_value = (*rgb(c), 1), power
    t.links.new(e.outputs[0], o.inputs[0])
    return m


# ---------- things ----------
def _done(o, mat, at=(0, 0, 0), rot=(0, 0, 0), parent=None, smooth=True, bevel=0.0, seg=3, sub=0):
    if mat:
        o.data.materials.append(mat)
    o.location, o.rotation_euler = at, [math.radians(a) for a in rot]
    if bevel:
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments, b.limit_method, b.angle_limit = bevel, seg, "ANGLE", math.radians(40)
    if sub:
        d = o.modifiers.new("s", "SUBSURF")
        d.levels = d.render_levels = sub
    if smooth and hasattr(o.data, "polygons"):
        o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
        if bevel:
            w = o.modifiers.new("n", "WEIGHTED_NORMAL")
            w.keep_sharp = True
    if parent:
        o.parent = parent
    return o


def cyl(r, h, mat, at=(0, 0, 0), rot=(0, 0, 0), parent=None, bevel=.02, n=96, r2=None):
    """Stands on `at`."""
    bpy.ops.mesh.primitive_cone_add(vertices=n, radius1=r, radius2=r if r2 is None else r2, depth=h)
    o = bpy.context.object
    o.data.transform(Matrix.Translation((0, 0, h / 2)))
    return _done(o, mat, at, rot, parent, bevel=bevel)


def box(x, y, z, mat, at=(0, 0, 0), rot=(0, 0, 0), parent=None, bevel=.02):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    M = Matrix
    o.data.transform(M.Translation((0, 0, z / 2)) @ M.Diagonal((x, y, z, 1)))
    return _done(o, mat, at, rot, parent, bevel=bevel)


def ball(r, mat, at=(0, 0, 0), scale=(1, 1, 1), parent=None, rot=(0, 0, 0), lump=0.0, seed=0):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=64, ring_count=40)
    o = bpy.context.object
    if lump:                                   # not a perfect ball: somebody rolled it by hand
        from mathutils import noise
        for v in o.data.vertices:
            v.co *= 1 + lump * noise.noise(v.co / r * 1.4 + Vector((seed, 0, 0)))
    o.scale = scale
    return _done(o, mat, at, rot, parent)


def torus(R, r, mat, at=(0, 0, 0), rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=96, minor_segments=20)
    return _done(bpy.context.object, mat, at, rot, parent)


def lathe(profile, mat, at=(0, 0, 0), parent=None, thick=0.0, n=96):
    """Turn a list of (radius, height) around the vertical axis."""
    me = bpy.data.meshes.new("lathe")
    v, f = [], []
    for r, z in profile:
        v += [(r * math.cos(a / n * math.tau), r * math.sin(a / n * math.tau), z) for a in range(n)]
    for i in range(len(profile) - 1):
        for a in range(n):
            b = (a + 1) % n
            f.append((i * n + a, i * n + b, (i + 1) * n + b, (i + 1) * n + a))
    me.from_pydata(v, [], f)
    o = bpy.data.objects.new("lathe", me)
    bpy.context.collection.objects.link(o)
    if thick:
        s = o.modifiers.new("t", "SOLIDIFY")
        s.thickness = thick
    return _done(o, mat, at, parent=parent)


def tube(points, r, mat, at=(0, 0, 0), rot=(0, 0, 0), parent=None, closed=False, smooth=True):
    """Wire, rope or neon through points."""
    cu = bpy.data.curves.new("tube", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", r, 6, True
    sp = cu.splines.new("NURBS" if smooth else "POLY")
    sp.points.add(len(points) - 1)
    for p, q in zip(sp.points, points):
        p.co = (*q, 1)
    sp.use_cyclic_u = closed
    if smooth:
        sp.use_endpoint_u, sp.order_u, sp.resolution_u = True, 4, 12
    o = bpy.data.objects.new("tube", cu)
    bpy.context.collection.objects.link(o)
    return _done(o, mat, at, rot, parent)


def text(s, size, mat, at=(0, 0, 0), rot=(0, 0, 0), depth=.01, font="DMSerifDisplay-Regular", parent=None, bevel=0.0,
         align="CENTER", spacing=1.0):
    """Solid letters lying flat, facing up; rot=(90, 0, 0) stands them up facing the camera."""
    cu = bpy.data.curves.new("text", "FONT")
    cu.body, cu.size, cu.extrude, cu.bevel_depth, cu.space_character = s, size, depth, bevel, spacing
    cu.align_x, cu.align_y = align, "CENTER"
    path = str(FONTS / f"{font}.ttf")
    cu.font = next((f for f in bpy.data.fonts if f.filepath == path), None) or bpy.data.fonts.load(path)
    o = bpy.data.objects.new("text", cu)
    bpy.context.collection.objects.link(o)
    return _done(o, mat, at, rot, parent, smooth=False)


def group(at=(0, 0, 0), rot=(0, 0, 0), parent=None):
    o = bpy.data.objects.new("group", None)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler = at, [math.radians(a) for a in rot]
    if parent:
        o.parent = parent
    return o


# ---------- light and camera ----------
def lamp(at, target, size, power, color="#ffffff", spread=180, seen=False):
    d = bpy.data.lights.new("lamp", "AREA")
    d.shape, d.size, d.energy, d.color, d.spread = "DISK", size, power, rgb(color), math.radians(spread)
    o = bpy.data.objects.new("lamp", d)
    bpy.context.collection.objects.link(o)
    o.location = at
    o.rotation_euler = (Vector(target) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
    o.visible_camera = seen
    return o


def sky(y, *stops, power=1.0):
    """A painted, lit backdrop. stops: (height, colour) from low to high."""
    lo, hi = stops[0][0] + 20, stops[-1][0] + 20           # the board's own zero is 20 below the floor
    m = light_mat("#ffffff", power)
    t = m.node_tree
    c, x = t.nodes.new("ShaderNodeTexCoord"), t.nodes.new("ShaderNodeSeparateXYZ")
    t.links.new(c.outputs["Object"], x.inputs[0])
    r, k = t.nodes.new("ShaderNodeValToRGB"), t.nodes.new("ShaderNodeMapRange")
    k.inputs["From Min"].default_value, k.inputs["From Max"].default_value = lo, hi
    t.links.new(x.outputs["Z"], k.inputs["Value"])
    t.links.new(k.outputs[0], r.inputs[0])
    e = r.color_ramp.elements
    while len(e) < len(stops):
        e.new(.5)
    for q, (z, v) in zip(e, stops):
        q.position, q.color = (z + 20 - lo) / (hi - lo), (*rgb(v), 1)
    t.links.new(r.outputs[0], t.nodes["lit"].inputs[0])
    return box(90, .1, hi - lo + 40, m, (0, y, -20), bevel=0)


def only(light, *things):
    """This light falls on these things and nothing else."""
    c = bpy.data.collections.new("only")
    for o in things:
        c.objects.link(o)
    light.light_linking.receiver_collection = c


def strip(at, target, w, h, power, color="#ffffff"):
    """A tall narrow softbox: draws the long highlight on metal."""
    o = lamp(at, target, w, power, color)
    o.data.shape, o.data.size, o.data.size_y = "RECTANGLE", w, h
    t = o.constraints.new("TRACK_TO")
    t.target, t.track_axis, t.up_axis = group(target), "TRACK_NEGATIVE_Z", "UP_Y"
    return o


def camera(at, look, mm=50, f=2.8, focus=None, up=0.0):
    """Returns (camera, look-at point). Animate either one with `move`. up: slides the picture up, away from the captions."""
    c = bpy.data.cameras.new("cam")
    c.shift_y = -up
    c.lens, c.sensor_fit, c.sensor_height = mm, "VERTICAL", 36
    o = bpy.data.objects.new("cam", c)
    aim = group(look)
    bpy.context.collection.objects.link(o)
    o.location = at
    t = o.constraints.new("TRACK_TO")
    t.target, t.track_axis, t.up_axis = aim, "TRACK_NEGATIVE_Z", "UP_Y"
    c.dof.use_dof, c.dof.aperture_fstop, c.dof.aperture_blades = True, f, 7
    c.dof.focus_object = aim if focus is None else group(focus)
    bpy.context.scene.camera = o
    return o, aim


def handheld(cam, amount=.012, seed=0):
    """The camera is held by somebody."""
    cam.delta_location = (0, 0, 0)
    rnd = random.Random(seed)
    ph = [rnd.random() * 6 for _ in range(6)]
    for f in range(0, 24 * 14, 6):
        t = f / 24
        cam.delta_location = [amount * (math.sin(t * .9 + ph[i]) + .5 * math.sin(t * 2.3 + ph[i + 3])) for i in range(3)]
        cam.keyframe_insert("delta_location", frame=f)


# ---------- movement ----------
def key(o, path, t, v, ease="BEZIER", way=None):
    """One keyframe at t seconds. ease applies to the movement that starts here."""
    if path == "rot":
        path, v = "rotation_euler", [math.radians(a) for a in v]
    path = {"at": "location"}.get(path, path)
    setattr(o, path, v)
    o.keyframe_insert(path, frame=t * FPS)
    for fc in curves(o):
        if fc.data_path == path:
            for p in fc.keyframe_points:
                if abs(p.co.x - t * FPS) < .01:
                    p.interpolation = ease
                    if way:
                        p.easing = way


def show(o, start, end=None):
    """Only in the picture between two moments."""
    for t, hidden in ((-1, True), (start, False), (end, True)):
        if t is not None:
            o.hide_render = hidden
            o.keyframe_insert("hide_render", frame=round(t * FPS))


def curves(o):
    a = o.animation_data.action
    for layer in a.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                yield from bag.fcurves


def move(o, path, *keys, ease="BEZIER", way=None):
    for t, v in keys:
        key(o, path, t, v, ease, way)


def fall(o, t0, t1, a, b, bounce=.06):
    """Drops from a to b, landing at t1, with a small heavy bounce."""
    a, b = Vector(a), Vector(b)
    key(o, "at", t0, a, "QUAD", "EASE_IN")
    key(o, "at", t1, b, "QUAD", "EASE_OUT")
    key(o, "at", t1 + .08, b + Vector((0, 0, bounce)), "QUAD", "EASE_IN")
    key(o, "at", t1 + .16, b, "CONSTANT")


# ---------- hand-shaped things ----------
def blob(parts, mat, res=.06, at=(0, 0, 0), rot=(0, 0, 0), parent=None):
    """Lumps of clay pressed into one body. parts: (x, y, z, radius[, sx, sy, sz])."""
    mb = bpy.data.metaballs.new("m")
    mb.resolution = mb.render_resolution = res
    mb.threshold = .35
    o = bpy.data.objects.new("m", mb)
    bpy.context.collection.objects.link(o)
    for x, y, z, r, *s in parts:
        e = mb.elements.new(type="ELLIPSOID")
        e.co, e.radius = (x, y, z), r * 1.45
        e.size_x, e.size_y, e.size_z = s or (1, 1, 1)
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    q = bpy.data.objects.new("blob", me)
    bpy.context.collection.objects.link(q)
    return _done(q, mat, at, rot, parent)


def slab(points, h, mat, at=(0, 0, 0), rot=(0, 0, 0), parent=None, bevel=0.0):
    """A flat shape cut out of a board: outline (x, y), thickness h."""
    cu = bpy.data.curves.new("slab", "CURVE")
    cu.dimensions, cu.fill_mode, cu.extrude, cu.bevel_depth = "2D", "BOTH", h / 2 - bevel, bevel
    sp = cu.splines.new("POLY")
    sp.points.add(len(points) - 1)
    for p, q in zip(sp.points, points):
        p.co = (*q, 0, 1)
    sp.use_cyclic_u = True
    o = bpy.data.objects.new("slab", cu)
    bpy.context.collection.objects.link(o)
    return _done(o, mat, at, rot, parent)


def copy(o, at, rot=None, scale=1, parent=None):
    """The same thing again, sharing its shape: a thousand trees cost one."""
    q = o.copy()
    bpy.context.collection.objects.link(q)
    q.location = at
    if rot is not None:
        q.rotation_euler = [math.radians(a) for a in rot]
    q.scale = (scale,) * 3 if isinstance(scale, (int, float)) else scale
    if parent:
        q.parent = parent
    return q


def join(objs):
    """Several solids become one, so they can be copied."""
    bpy.ops.object.select_all(action="DESELECT")
    dg = bpy.context.evaluated_depsgraph_get()
    new = []
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        me.transform(o.matrix_world)
        q = bpy.data.objects.new("part", me)
        bpy.context.collection.objects.link(q)
        new.append(q)
    for o in objs:
        bpy.data.objects.remove(o)
    for q in new:
        q.select_set(True)
    bpy.context.view_layer.objects.active = new[0]
    bpy.ops.object.join()
    return bpy.context.object


def grow(o, t, d=.45, s=1.0, start=0.0):
    """Appears by growing out of the ground, once, without a rubbery bounce."""
    move(o, "scale", (max(0, t - .02), (start,) * 3), (t, (start,) * 3), (t + d, (s,) * 3), ease="CUBIC", way="EASE_OUT")


def glow_key(m, *keys):
    """Dims or lights a light_mat: (seconds, power)."""
    e = m.node_tree.nodes["lit"].inputs[1]
    for t, v in keys:
        e.default_value = v
        e.keyframe_insert("default_value", frame=t * FPS)


def power_key(o, *keys):
    for t, v in keys:
        o.data.energy = v
        o.data.keyframe_insert("energy", frame=t * FPS)
