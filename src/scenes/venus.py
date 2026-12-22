"""Venus: every position here is computed from the real periods, nothing is eyeballed."""
import math

from ..kit import H, TAU, W, clamp, col, fbm, lerp, mix, out, pop, ramp, smooth, sphere
from . import scene

YEAR, SPIN = 224.7, 243.0
SOLAR = 1 / (1 / YEAR + 1 / SPIN)  # sunrise to sunrise, 116.7 days


def _space(k, t, top="#2A1420", bottom="#120910"):
    k.sky(top, k.bg, bottom)
    k.stars(7, 150, .75, t)


def _dir(turns):
    """Unit vector; 0 points up, positive turns run counter-clockwise (as seen from above north)."""
    a = -TAU * turns - math.pi / 2
    return math.cos(a), math.sin(a)


def _from_above(k, x, y, r, sun, spin, arrow=True):
    """Venus seen from above its north pole, lit from the direction of `sun`."""
    d = math.hypot(sun[0] - x, sun[1] - y) or 1
    ux, uy = (sun[0] - x) / d, (sun[1] - y) / d
    k.glow(x, y, r * 1.9, k.accent, .22)
    k.circle(x, y, r, "#E9B265")
    c = k.c
    import skia
    c.save()
    p = skia.Path()
    p.addCircle(x, y, r)
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    # cloud bands turn with the planet
    c.save()
    c.translate(x, y)
    c.rotate(-360 * spin)
    for i, (rr, cc) in enumerate(((.86, "#F6D08C"), (.62, "#D99548"), (.36, "#F3C67C"))):
        c.drawArc(skia.Rect.MakeLTRB(-r * rr, -r * rr, r * rr, r * rr), i * 70, 250, False, k.pen(cc, r * .13, .75))
    c.restore()
    nx, ny = -uy, ux
    k.poly([(x + nx * r * 2, y + ny * r * 2), (x - nx * r * 2, y - ny * r * 2),
            (x - nx * r * 2 - ux * r * 2, y - ny * r * 2 - uy * r * 2),
            (x + nx * r * 2 - ux * r * 2, y + ny * r * 2 - uy * r * 2)], "#1A0B14", .72, blur=r * .05)
    c.restore()
    if arrow:
        dx, dy = _dir(spin)
        k.arrow(x - dx * r * .55, y - dy * r * .55, x + dx * r * 1.42, y + dy * r * 1.42, k.ink, max(8, r * .11))


def _sun(k, x, y, r, t):
    k.glow(x, y, r * 3.1, "#FF9A3C", .55)
    for i in range(16):
        a = TAU * i / 16 + t * .12
        l = r * (1.32 + .1 * math.sin(t * 3 + i * 1.7))
        k.line([(x + math.cos(a) * r * 1.14, y + math.sin(a) * r * 1.14), (x + math.cos(a) * l, y + math.sin(a) * l)],
               "#FFC45C", 9)
    k.circle(x, y, r, "#FFC445")
    k.circle(x, y, r * .8, "#FFE08A", .7, blur=r * .15)


def _days(k, day, y=212, label="EARTH DAYS"):
    k.text(f"{int(round(day))}", W / 2, y, 190, k.ink)
    k.text(label, W / 2, y + 118, 40, k.accent, f="Poppins-ExtraBold")


@scene(lambda s: [(0, "hit", .5), (s.at("year"), "ding", .5), (s.at("spin", end=True), "pop", .8)])
def venus_hook(k, t, s):
    _space(k, t)
    y = 740
    done = s.at("year", end=True)
    year = lerp(.45, 1, smooth(t, 0, done))
    spin = year * YEAR / SPIN
    z = 1.06 - .06 * out(t, 0, 1.2)
    R = 300 * z
    k.glow(W / 2 - 200, y - 160, 760, "#FF9A3C", .3)
    k.image(sphere("venus", 300, -spin, tilt=.1), W / 2, y, R * 2)
    # outer track: the year. inner arrow: the spin.
    r = 402 * z
    k.ring(W / 2, y, r, k.dim, 26, .45)
    k.arc(W / 2, y, r, -90, -360 * year, k.accent, 26)
    hx, hy = _dir(year)
    k.circle(W / 2 + hx * r, y + hy * r, 27, k.ink)
    q = pop(t, done - .15)
    k.tag("1 YEAR: DONE", W / 2, y - r - 6, 58, k.accent, k.bg, scale=lerp(.0, 1, q), f="Poppins-ExtraBold", rot=-3)
    pr = pop(t, s.at("spin") - .1)
    k.text(f"{int(spin * 100)}%", W / 2, y - 14, 230, "#FFF8EA", scale=1, stroke=26, stroke_c="#3A1A12")
    k.text("of one spin", W / 2, y + 128, 66, "#FFF8EA", stroke=16, stroke_c="#3A1A12", scale=1 + .12 * math.sin(math.pi * clamp(pr)))


@scene(lambda s: [(s.at("225", end=True), "ding", .7), (s.at("243", end=True), "hit", .7)])
def venus_race(k, t, s):
    _space(k, t)
    a0, a1, b1 = s.at("one"), s.at("225", end=True), s.at("243", end=True)
    day = YEAR * smooth(t, a0, a1) if t < a1 else lerp(YEAR, SPIN, smooth(t, s.at("one", 1), b1))
    cx, cy, R = W / 2, 885, 325
    k.ring(cx, cy, R, k.dim, 5, .8, dash=(4, 18))
    lap = min(day / YEAR, 1)
    k.arc(cx, cy, R, -90, -360 * lap, k.accent, 12)
    k.line([(cx, cy - R - 62), (cx, cy - R + 62)], k.accent2, 8, dash=(2, 16))
    _sun(k, cx, cy, 92, t)
    ux, uy = _dir(day / YEAR)
    x, y = cx + ux * R, cy + uy * R
    # ghost of the starting arrow, so the missing slice is visible
    if t > a1 - .1:
        dx, dy = _dir(0)
        k.arrow(x, y, x + dx * 172, y + dy * 172, k.accent2, 7, .8)
    _from_above(k, x, y, 100, (cx, cy), -day / SPIN)
    _days(k, day)
    k.tag("YEAR DONE", 290, 1275, 50, k.accent, k.bg, scale=pop(t, a1 - .05), f="Poppins-ExtraBold", rot=-2)
    k.tag("SPIN DONE", W - 290, 1275, 50, k.accent2, k.ink, scale=pop(t, b1 - .05), f="Poppins-ExtraBold", rot=2)


@scene(lambda s: [(s.at("backwards"), "whoosh", .8), (s.at("rises"), "ding", .5)])
def venus_backwards(k, t, s):
    go = s.at("so")
    m = smooth(t, go - .1, go + .45)
    _space(k, t)
    if m < 1:
        off = -m * 1300
        for i, (kind, name, sgn, x) in enumerate((("earth", "EARTH", 1, 290), ("venus", "VENUS", -1, 790))):
            q = 1 if i == 0 else pop(t, .05, .5)
            y = 720 + off
            k.glow(x, y, 380, k.accent2 if i else "#4A90D9", .25)
            k.image(sphere(kind, 205, sgn * t * .16, light=(-.3, -.35, .9), tilt=.1,
                           rim=(255, 200, 140) if i else (140, 200, 255)), x, y, 410 * q)
            k.text(name, x, y - 290, 62, k.ink)
            w = smooth(t, .1 if i == 0 else s.at("backwards") - .25, .6 if i == 0 else s.at("backwards") + .3)
            cc = k.accent if i else "#9CC8F0"
            if w > 0:
                k.arrow(x - sgn * 170, y + 285, x - sgn * 170 + sgn * 340 * w, y + 285, cc, 22)
    if m > 0:
        base = (1 - m) * 1500
        horizon = 1010 + base
        import skia
        r0 = s.at("rises") - .2
        up = smooth(t, r0, s.d + .2)
        sh = skia.GradientShader.MakeLinear([(0, base), (0, horizon)], [col(mix("#2A1420", "#7A3A1E", up)), col(mix("#5A2A22", "#F0A24A", up))])
        k.c.drawRect(skia.Rect.MakeXYWH(0, base, W, H), k.fill("#fff", shader=sh))
        sx, sy = 285, horizon + 130 - up * 400
        k.glow(sx, sy, 620, "#FFD27A", .5 + .4 * up)
        k.circle(sx, sy, 118, "#FFF0C4")
        for i in range(5):
            yy = base + 260 + i * 150
            k.box(-200 + 90 * math.sin(t * .4 + i * 2) + i * 60, yy, 1500, 46 + i * 7, "#FFD9A0", .10 + .05 * up, r=40, blur=16)
        hills = [(x, horizon - 34 * math.sin(x * .006 + 1) - 22 * math.sin(x * .017)) for x in range(-40, W + 80, 40)]
        k.poly(hills + [(W + 60, H + 20), (-60, H + 20)], "#2B120F")
        k.poly([(x, y + 120 + 20 * math.sin(x * .011)) for x, y in hills] + [(W + 60, H + 20), (-60, H + 20)], "#1C0B0C")
        q = pop(t, s.at("west") - .1)
        k.tag("WEST", 285, horizon + 108, 76, k.accent, k.bg, scale=1 + .22 * math.sin(math.pi * clamp(q)) if q else 1)
        k.text("EAST", W - 240, horizon + 108, 60, k.ink, .55)


@scene(lambda s: [(s.at("back"), "ding", .4), (s.at("117", end=True), "hit", .7)])
def venus_sunrise(k, t, s):
    _space(k, t)
    a, b = s.at("because"), s.at("117") + .25
    day = SOLAR * smooth(t, a, b)
    cx, cy, R, r = W / 2, 760, 318, 100
    k.ring(cx, cy, R, k.dim, 5, .8, dash=(4, 18))
    k.arc(cx, cy, R, -90 - 0, -360 * day / YEAR, k.accent, 12)
    _sun(k, cx, cy, 64, t)
    ux, uy = _dir(day / YEAR)
    x, y = cx + ux * R, cy + uy * R
    spin = -day / SPIN
    _from_above(k, x, y, r, (cx, cy), spin, arrow=False)
    # A lander parked where the Sun is just coming up on day 0. At that spot the angle to the Sun is a quarter turn.
    px, py = _dir(spin + .25 + .5)
    lx, ly = x + px * r, y + py * r
    k.c.save()
    k.c.translate(lx, ly)
    k.c.rotate(math.degrees(math.atan2(py, px)) + 90)
    k.c.scale(.82, .82)
    lit = (px * (cx - x) + py * (cy - y)) / R
    body = mix("#8E7A86", k.ink, clamp(lit * 3 + .5))
    k.line([(-26, 0), (-14, -34)], body, 8)
    k.line([(26, 0), (14, -34)], body, 8)
    k.box(-30, -78, 60, 46, body, r=12)
    k.line([(0, -78), (0, -128)], body, 6)
    k.poly([(0, -130), (56, -112), (0, -94)], k.accent2)
    k.c.restore()
    _days(k, day)
    q1, q2 = smooth(t, a - .5, a - .2) - smooth(t, a + .9, a + 1.2), pop(t, b - .05)
    k.tag("SUNRISE", W / 2, 1262, 56, k.accent, k.bg, a=q1, f="Poppins-ExtraBold")
    k.tag("SUNRISE AGAIN", W / 2, 1262, 56, k.accent, k.bg, scale=q2, f="Poppins-ExtraBold", rot=-2)


@scene(lambda s: [(s.at("two"), "pop", .8), (s.at("one"), "hit", .5)])
def venus_calendar(k, t, s):
    _space(k, t)
    q = out(t, 0, .45)
    k.glow(W / 2, 760, 800, k.accent2, .22)
    k.c.save()
    k.c.translate(W / 2, 760 + (1 - q) * 500)
    k.c.rotate(-2.5 + 1.2 * math.sin(t * 1.4))
    k.box(-400, -400, 830, 830, "#000", .35, r=34, blur=26)
    k.box(-410, -420, 820, 820, "#FFF3DC", r=30)
    k.box(-410, -420, 820, 190, k.accent2, r=30)
    k.box(-410, -290, 820, 60, k.accent2)
    k.text("VENUS CALENDAR", 0, -322, 82, "#FFF3DC", fit=700)
    for x in (-250, 250):
        k.box(x - 15, -470, 30, 100, "#3A1A12", r=15)
    for i in range(2):
        a = pop(t, .35 if i == 0 else s.at("two") - .1)
        x = -200 + i * 400
        if a > 0:
            k.box(x - 178 * a, 40 - 230 * a, 356 * a, 460 * a, "#FBE0B0", r=22)
            k.text("DAY", x, -105, 48, "#A0603A", clamp(a), "Poppins-ExtraBold")
            k.text(str(i + 1), x, 70, 280, "#3A1A12", clamp(a))
    # The year ends 92% of the way through day 2, so the new year cuts it off.
    w = smooth(t, s.at("two") + .35, s.at("two") + .8)
    if w > 0:
        cut = 22 + 356 * (YEAR - SOLAR) / SOLAR
        k.line([(cut, -215), (cut, -215 + 510 * w)], k.accent2, 12)
        k.tag("NEW YEAR", cut - 40, 318, 52, k.accent2, "#FFF3DC", scale=pop(t, s.at("two") + .7), f="Poppins-ExtraBold", rot=-6)
    k.c.restore()
