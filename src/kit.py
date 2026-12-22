"""Small drawing kit on top of Skia: colours, easing, text, glows, planets."""
import math
from functools import lru_cache

import numpy as np
import skia

from . import config

W, H = config.WIDTH, config.HEIGHT
TAU = math.tau


# ---------- numbers ----------
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def ramp(t, a, b):
    """0 before a, 1 after b, linear between."""
    return clamp((t - a) / (b - a)) if b != a else float(t >= a)


def smooth(t, a=0.0, b=1.0):
    x = ramp(t, a, b)
    return x * x * (3 - 2 * x)


def out(t, a=0.0, b=1.0):
    return 1 - (1 - ramp(t, a, b)) ** 3


def pop(t, a, d=0.38):
    """Overshooting 0 -> 1, for things that appear on a word."""
    x = ramp(t, a, a + d)
    if x <= 0:
        return 0.0
    s = 1.9
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


def wobble(t, seed=0.0, f=1.0):
    return math.sin(t * f * 2.1 + seed) * .6 + math.sin(t * f * 3.7 + seed * 2.3) * .4


# ---------- colour ----------
def rgb(c):
    if isinstance(c, str):
        c = c.lstrip("#")
        c = c if len(c) == 6 else "".join(x * 2 for x in c)
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    return c


def mix(a, b, t):
    return tuple(int(lerp(x, y, clamp(t))) for x, y in zip(rgb(a), rgb(b)))


def col(c, a=1.0):
    r, g, b = rgb(c)
    return skia.Color(int(r), int(g), int(b), int(clamp(a) * 255))


@lru_cache(None)
def typeface(name):
    tf = skia.Typeface.MakeFromFile(str(config.FONT_DIR / f"{name}.ttf"))
    if tf is None:
        raise RuntimeError(f"Font missing: {name}")
    return tf


@lru_cache(2048)
def font(name, size):
    f = skia.Font(typeface(name), size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    f.setSubpixel(True)
    return f


@lru_cache(None)
def sprite(kind, a, b=None):
    """Cached bitmaps that would be slow to redraw each frame."""
    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
    if kind == "vignette":
        d = np.hypot((xx / (W / 4) - .5) * 1.05, yy / (H / 4) - .5)
        al = np.clip((d - .34) * 1.5, 0, 1) ** 1.6 * 255 * a
        im = np.zeros((*al.shape, 4), np.uint8)
        im[..., 3] = al
    elif kind == "grain":
        rng = np.random.default_rng(a)
        n = rng.normal(0, 1, (H // 2, W // 2))
        im = np.zeros((*n.shape, 4), np.uint8)
        im[..., :3] = np.where(n[..., None] > 0, 255, 0)
        im[..., 3] = np.clip(np.abs(n) * 7, 0, 22)
        im[..., :3] = im[..., :3].astype(np.uint16) * im[..., 3:4] // 255
    elif kind == "clouds":
        im = np.zeros((H // 4, W // 4, 4), np.uint8)
        v = fbm(W // 4, H // 4, a, 3)
        im[..., 3] = np.clip((v - .42) * 2.4, 0, 1) * 255 * b
    return skia.Image.fromarray(np.ascontiguousarray(im), colorType=skia.kRGBA_8888_ColorType)


def fbm(w, h, seed, base=4, octaves=5, wrap=False):
    """Fractal noise in 0..1."""
    from scipy.ndimage import map_coordinates
    rng = np.random.default_rng(seed)
    out_, amp, tot = np.zeros((h, w), np.float32), 1.0, 0.0
    for o in range(octaves):
        gx, gy = base * 2 ** o, max(2, int(base * 2 ** o * h / w))
        g = rng.random((gy + 1, gx + 1)).astype(np.float32)
        if wrap:
            g[:, -1] = g[:, 0]
        yy, xx = np.meshgrid(np.linspace(0, gy, h), np.linspace(0, gx, w), indexing="ij")
        fx, fy = xx - np.floor(xx), yy - np.floor(yy)
        fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
        out_ += amp * map_coordinates(g, [np.floor(yy) + fy, np.floor(xx) + fx], order=1, mode="nearest")
        tot += amp
        amp *= .5
    return out_ / tot


# ---------- planets ----------
@lru_cache(None)
def planet_texture(kind):
    w, h = 1024, 512
    lat = np.linspace(-1, 1, h)[:, None]
    if kind == "venus":
        n = fbm(w, h, 3, 4, 6, True)
        swirl = fbm(w, h, 8, 3, 4, True)
        v = .5 + .5 * np.sin((lat * 5 + (n - .5) * 5.5 + (swirl - .5) * 3) * 2.2)
        v = v * .55 + n * .45
        stops = [(0, (150, 78, 38)), (.35, (206, 128, 58)), (.65, (238, 184, 104)), (1, (255, 232, 182))]
    elif kind == "earth":
        n = fbm(w, h, 21, 5, 6, True)
        cl = fbm(w, h, 33, 7, 5, True)
        im = np.where((n > .53)[..., None], np.array([74, 140, 84]), np.array([26, 84, 150])).astype(np.float32)
        ice = np.clip((np.abs(lat) - .82) * 12, 0, 1)[..., None]
        im = im * (1 - ice) + 240 * ice
        c = np.clip((cl - .55) * 5, 0, .9)[..., None]
        return (im * (1 - c) + 250 * c).astype(np.float32)
    elif kind == "sun":
        v = fbm(w, h, 5, 14, 5, True)
        v = np.clip((v - .3) * 2, 0, 1)
        stops = [(0, (240, 96, 20)), (.5, (255, 160, 40)), (1, (255, 236, 150))]
    else:
        raise ValueError(kind)
    xs = [s[0] for s in stops]
    return np.stack([np.interp(v, xs, [s[1][i] for s in stops]) for i in range(3)], -1).astype(np.float32)


@lru_cache(8)
def _sphere_grid(R):
    y, x = np.mgrid[-R:R + 1, -R:R + 1].astype(np.float32) / R
    r2 = x * x + y * y
    z = np.sqrt(np.clip(1 - r2, 0, 1))
    alpha = np.clip((1 - np.sqrt(r2)) * R, 0, 1)
    return x, y, z, alpha


def sphere(kind, R, spin, light=(-.6, -.35, .7), tilt=0.0, rim=(255, 200, 140), ambient=.06, flat=False):
    """A lit, rotating sphere as a Skia image. spin in turns; positive spins west to east."""
    R = int(R)
    x, y, z, al = _sphere_grid(R)
    ct, st = math.cos(tilt), math.sin(tilt)
    xr, yr = x * ct + y * st, -x * st + y * ct
    lon = (np.arctan2(xr, z) / TAU - spin) % 1.0
    lat = np.arcsin(np.clip(yr, -1, 1)) / math.pi + .5
    tex = planet_texture(kind)
    h, w, _ = tex.shape
    im = tex[(lat * (h - 1)).astype(np.int32), (lon * (w - 1)).astype(np.int32)]
    if flat:
        lum = (.72 + .28 * z)[..., None]
        im = im * lum
    else:
        L = np.array(light) / np.linalg.norm(light)
        d = np.clip(x * L[0] + y * L[1] + z * L[2] + .06, 0, 1) ** .85
        im = im * (ambient + d)[..., None]
        fres = ((1 - z) ** 3 * (.15 + d))[..., None]
        im = im + np.array(rim) * fres * .75
    a = (al * 255).astype(np.uint8)
    im = np.clip(im, 0, 255) * al[..., None]
    return skia.Image.fromarray(np.ascontiguousarray(np.dstack([im.astype(np.uint8), a])),
                                colorType=skia.kRGBA_8888_ColorType)


# ---------- canvas ----------
class Kit:
    def __init__(self, canvas, look):
        self.c, self.look = canvas, look
        for k in ("bg", "ink", "accent", "accent2", "dim"):
            setattr(self, k, rgb(look[k]))

    # paints
    def fill(self, c, a=1.0, blur=0, add=False, shader=None):
        p = skia.Paint(AntiAlias=True, Color=col(c, a))
        if blur:
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        if add:
            p.setBlendMode(skia.BlendMode.kPlus)
        if shader:
            p.setShader(shader)
        return p

    def pen(self, c, w, a=1.0, blur=0, add=False, dash=None, cap=True):
        p = self.fill(c, a, blur, add)
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        if cap:
            p.setStrokeCap(skia.Paint.kRound_Cap)
        if dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0))
        return p

    # shapes
    def sky(self, *colors, stops=None):
        sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col(c) for c in colors],
                                            stops or [i / (len(colors) - 1) for i in range(len(colors))])
        self.c.drawPaint(skia.Paint(Shader=sh))

    def circle(self, x, y, r, c, a=1.0, **k):
        if r > 0:
            self.c.drawCircle(x, y, r, self.fill(c, a, **k))

    def ring(self, x, y, r, c, w=6, a=1.0, **k):
        if r > 0:
            self.c.drawCircle(x, y, r, self.pen(c, w, a, **k))

    def glow(self, x, y, r, c, a=1.0):
        if r <= 0 or a <= 0:
            return
        sh = skia.GradientShader.MakeRadial((x, y), r, [col(c, a), col(c, a * .35), col(c, 0)], [0, .35, 1])
        self.c.drawCircle(x, y, r, skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kPlus))

    def line(self, pts, c, w=6, a=1.0, **k):
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        self.c.drawPath(p, self.pen(c, w, a, **k))

    def poly(self, pts, c, a=1.0, **k):
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        p.close()
        self.c.drawPath(p, self.fill(c, a, **k))

    def curve(self, pts, close=False):
        """Smooth path through points."""
        p = skia.Path()
        n = len(pts)
        g = (lambda i: pts[i % n]) if close else (lambda i: pts[min(max(i, 0), n - 1)])
        p.moveTo(*pts[0])
        for i in range(n if close else n - 1):
            a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
            p.cubicTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6,
                      c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, *c)
        if close:
            p.close()
        return p

    def arc(self, x, y, r, start, sweep, c, w=8, a=1.0, **k):
        self.c.drawArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), start, sweep, False, self.pen(c, w, a, **k))

    def box(self, x, y, w, h, c, a=1.0, r=0, **k):
        self.c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, self.fill(c, a, **k))

    def frame(self, x, y, w, h, c, lw=6, a=1.0, r=0, **k):
        self.c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, self.pen(c, lw, a, **k))

    def image(self, im, x, y, w=None, a=1.0, add=False):
        s = (w or im.width()) / im.width()
        p = skia.Paint(AntiAlias=True, Alphaf=clamp(a))
        if add:
            p.setBlendMode(skia.BlendMode.kPlus)
        h = im.height() * s
        self.c.drawImageRect(im, skia.Rect.MakeXYWH(x - im.width() * s / 2, y - h / 2, im.width() * s, h),
                             skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p)

    def cover(self, im, a=1.0):
        self.c.drawImageRect(im, skia.Rect.MakeWH(W, H), skia.SamplingOptions(skia.FilterMode.kLinear),
                             skia.Paint(Alphaf=clamp(a)))

    def arrow(self, x0, y0, x1, y1, c, w=12, a=1.0, head=None):
        head = head or w * 3
        ang = math.atan2(y1 - y0, x1 - x0)
        bx, by = x1 - math.cos(ang) * head * .8, y1 - math.sin(ang) * head * .8
        self.line([(x0, y0), (bx, by)], c, w, a)
        self.poly([(x1, y1)] + [(x1 - math.cos(ang + s) * head, y1 - math.sin(ang + s) * head) for s in (.5, -.5)], c, a)

    def heart(self, x, y, s, c, a=1.0, **k):
        p = skia.Path()
        p.moveTo(0, .95)
        p.cubicTo(-1.35, .05, -.95, -1.0, -.32, -.82)
        p.cubicTo(-.1, -.76, 0, -.55, 0, -.42)
        p.cubicTo(0, -.55, .1, -.76, .32, -.82)
        p.cubicTo(.95, -1.0, 1.35, .05, 0, .95)
        p.close()
        p.transform(skia.Matrix().setScale(s, s).postTranslate(x, y))
        self.c.drawPath(p, self.fill(c, a, **k))

    # text
    def tr(self, s):
        """On-screen words in the language of the narration."""
        table = self.look.get("labels")
        return table(s) if table else s

    def width(self, s, size, f=None):
        return font(f or self.look["display"], size).measureText(self.tr(s))

    def keep(self, s, x, size, f=None, gap=36):
        """x for a tag near the right edge, moved left if a longer translation would run off the screen."""
        return min(x, W - gap - (self.width(s, size, f) + size) / 2)

    def text(self, s, x, y, size, c=None, a=1.0, f=None, align="c", stroke=0, stroke_c=(0, 0, 0), scale=1.0, rot=0.0,
             fit=None, blur=0, own=False):
        """y is the vertical centre of the capitals."""
        if a <= 0 or scale <= 0:
            return
        s = s if own else self.tr(s)            # own: already in the viewer's language
        f = f or self.look["display"]
        w = font(f, size).measureText(s)
        if fit and w > fit:
            size, w = size * fit / w, fit
        ft = font(f, size)
        cap = ft.getMetrics().fCapHeight or size * .7
        ox = {"c": -w / 2, "l": 0, "r": -w}[align]
        self.c.save()
        self.c.translate(x, y)
        if rot:
            self.c.rotate(rot)
        if scale != 1:
            self.c.scale(scale, scale)
        if stroke:
            self.c.drawString(s, ox, cap / 2, ft, self.pen(stroke_c, stroke, a))
        self.c.drawString(s, ox, cap / 2, ft, self.fill(self.ink if c is None else c, a, blur))
        self.c.restore()

    def tag(self, s, x, y, size, c, ink, a=1.0, scale=1.0, f=None, rot=0.0, r=None):
        """Text in a filled pill."""
        if scale <= 0 or a <= 0:
            return
        w = self.width(s, size, f)
        if w + size > 920:
            size, w = size * 920 / (w + size), w * 920 / (w + size)
        self.c.save()
        self.c.translate(x, y)
        self.c.rotate(rot)
        self.c.scale(scale, scale)
        h = size * 1.5
        self.box(-w / 2 - size * .5, -h / 2, w + size, h, c, a, r=h / 2 if r is None else r)
        self.c.restore()
        self.text(s, x, y, size, ink, a, f, scale=scale, rot=rot)

    def stars(self, seed, n=130, a=.8, t=0.0, drift=0.0):
        rng = np.random.default_rng(seed)
        for x, y, r, ph in rng.random((n, 4)):
            tw = .55 + .45 * math.sin(t * (1 + ph * 3) + ph * 40)
            self.circle((x * W + drift * (.3 + r)) % W, y * H, .8 + r * r * 3.0, self.ink, a * tw * (.3 + .7 * r))
