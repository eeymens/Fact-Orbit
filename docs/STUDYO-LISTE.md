# Set kütüphanesi: hazır parçalar

Bu liste koddan üretilir (`python -m src.studio.catalog`). Nasıl kullanılacağı [STUDYO.md](STUDYO.md) içinde.

## Temel: malzeme, şekil, ışık, kamera, hareket (`src/studio/kit3d.py`)

**set**

- `clear(w, h, samples)`
- `world(strength, color)`
- `room(strength, warm, cool)`: Soft surroundings for metal and glass to reflect: a warm window left, a cool one right. The backdrop hides them.
- `rgb(c)`: '#rrggbb' to linear.

**materials**

- `platinum()`
- `steel(c, r, scratch)`
- `brass(c, r)`
- `wood(dark, light, rough, grain)`
- `paper(c)`
- `paint(c, r, chips)`
- `plain(c, r, metal)`
- `clay(c, r)`: Hand-shaped modelling clay: soft light inside, thumb marks outside.
- `glass(tint, strength)`: Thin glass: clear in the middle, bright on the edge. Clean at few samples.
- `light_mat(c, power)`

**things**

- `cyl(r, h, mat, at, rot, parent, bevel, n, r2)`: Stands on `at`.
- `box(x, y, z, mat, at, rot, parent, bevel)`
- `ball(r, mat, at, scale, parent, rot, lump, seed)`
- `torus(R, r, mat, at, rot, parent)`
- `lathe(profile, mat, at, parent, thick, n)`: Turn a list of (radius, height) around the vertical axis.
- `tube(points, r, mat, at, rot, parent, closed, smooth)`: Wire, rope or neon through points.
- `text(s, size, mat, at, rot, depth, font, parent, bevel, align, spacing)`: Solid letters lying flat, facing up; rot=(90, 0, 0) stands them up facing the camera.
- `group(at, rot, parent)`

**light and camera**

- `lamp(at, target, size, power, color, spread, seen)`
- `sky(y)`: A painted, lit backdrop. stops: (height, colour) from low to high.
- `only(light)`: This light falls on these things and nothing else.
- `strip(at, target, w, h, power, color)`: A tall narrow softbox: draws the long highlight on metal.
- `camera(at, look, mm, f, focus, up)`: Returns (camera, look-at point). Animate either one with `move`. up: slides the picture up, away from the captions.
- `handheld(cam, amount, seed)`: The camera is held by somebody.

**movement**

- `key(o, path, t, v, ease, way)`: One keyframe at t seconds. ease applies to the movement that starts here.
- `show(o, start, end)`: Only in the picture between two moments.
- `curves(o)`
- `move(o, path)`
- `fall(o, t0, t1, a, b, bounce)`: Drops from a to b, landing at t1, with a small heavy bounce.

**hand-shaped things**

- `blob(parts, mat, res, at, rot, parent)`: Lumps of clay pressed into one body. parts: (x, y, z, radius[, sx, sy, sz]).
- `slab(points, h, mat, at, rot, parent, bevel)`: A flat shape cut out of a board: outline (x, y), thickness h.
- `copy(o, at, rot, scale, parent)`: The same thing again, sharing its shape: a thousand trees cost one.
- `join(objs)`: Several solids become one, so they can be copied.
- `grow(o, t, d, s, start)`: Appears by growing out of the ground, once, without a rubbery bounce.
- `glow_key(m)`: Dims or lights a light_mat: (seconds, power).
- `power_key(o)`

## Eşyalar, canlılar, mekânlar (`src/studio/props3d.py`)

**paper, signs, numbers**

- `typed(lines, parent, at, size, gap, t, every, c, flat, font, per)`: Types lines letter by letter, left-aligned from `at`.
- `card(title, lines, at, rot, w, h, c, paper_c)`: An index card lying flat, with a heading and typed ideas.
- `board(s, at, rot, w, h, size, dark, light, ink, posts, high, parent, font)`: A wooden sign, one line of paint per entry in s.
- `counter(at, keys, digits, s, rot, c, ink, case, parent)`: A mechanical counter with turning number wheels. keys: [(seconds, value)].

**planets**

- `globe_mat(sea, land, land2, snow)`
- `globe(r, at, parent, lon)`: Real coastlines. `at` is the centre, lon the longitude that faces the camera (-y).
- `saturn_model(R, parent, rings, at)`: Centred on `at`. Returns (group, ring objects).

**nature**

- `ground(c1, c2, r, z, bump, scale, at)`
- `snow_mat(c)`
- `flurry(n, seed, d, size, area, fall, center, mat)`: Snow, dust or sea snow, drifting down past the camera.
- `pine(h, m_needle, trunk, at, seed, snow)`
- `germ(c, s, face, at, parent)`: A clay germ. Returns (group, body).

**animals**

- `swim(o, d, deg, period, axis)`: Bends the body from side to side.
- `shark(L, at, rot, d, parent, res, deg, period)`: A Greenland shark swimming towards +x: thick, round-nosed, small fins, dark eyes.
- `frog(s, at, rot, parent, c1, c2, eyes, frost, skin)`: A wood frog sitting, looking towards -y. Brown, with the dark mask behind the eyes.
- `bee(s, at, rot, parent, flap)`: A felt bee facing -x, wings beating.
- `wombat(s, at, rot, parent)`: A clay wombat facing +x.
- `poop_mat()`

**machines and tools**

- `voyager(s, at, rot, parent)`: The probe. Its dish looks along +z.
- `rocket(h, at, parent, word, c, trim)`
- `smoke(at, t, d, n, seed, spread, s, c)`: Cotton-wool smoke rolling outwards from `at`, from second t on.
- `clock(r, at, rot, parent, marks, words, face, rim)`: A wall clock facing the camera. Returns (group, long hand, short hand); turn the hands with rot (0, deg, 0).
- `antenna(s, at, rot, parent, tilt)`: A ground station: a white dish on a small building.

**whole places**

- `table(c1, c2, back, y)`: A wooden desk with a painted wall behind it, for close, quiet shots.
- `space(d, seed, n, back, y, drift)`: Stars on a dark painted wall. drift moves them sideways, in units a second.
- `outback(d, n, sun, clear_at)`: Red earth, dry grass and an evening sky.
- `water(d, floor, seed, y, n, power, deep, mid, top)`: Cold green water with light coming down through the ice. floor: height of the sea bed.
- `ray(at, rot, w, h, c, power)`: A soft shaft of light: bright in the middle, gone at the edges and at the bottom.

**little people, houses, planes**

- `figure(s, at, rot, parent, coat, hood, skin, legs)`: A peg-doll person looking towards -y. Returns (group, right arm, left arm); arms swing with rot.
- `astronaut(s, at, rot, parent)`
- `cloud(s, at, seed, c, parent)`
- `house(s, at, rot, wall, roof, lit, snow, parent, w, h)`
- `airplane(s, at, rot, parent, trim)`: A toy airliner flying towards +x.

**sky things**

- `moon_mat()`
- `moon(r, at, parent, rot)`
- `rainbow(R, at, rot, w, parent, colors, glow)`: Painted hoops, red outside. Stands up facing the camera; bury the lower half for the usual bow.
- `draw(o, t0, t1)`: A tube is drawn from its first point to its last.
- `flame_mat(c, power, edge, veil)`: Bright inside, soft at the edges. veil: how much shows through even in the middle.
- `flame(h, at, d, c, core, power, t0, parent, seed)`: A flickering flame that lights at t0. Returns (group, outer material).
- `burst(at, t, d, c, R, n, seed, power, life, rise, size)`: A firework: a rising spark, then a sphere of sparks that slows down, sinks and goes out.
- `ruler(at, cm, w, h, parent)`: A standing ruler facing the camera, centred on `at`; 1 unit is a centimetre.
- `bubble(c, rim)`: See-through in the middle with a pale rim and highlights: a drop you can look into without bending what is inside.
- `cloud_floor(seed, n, y, x, z, c)`: A bank of cumulus seen from above, standing up like a wall.

**leaves, wood, soil**

- `leaves(n, size, mat, spots, seed, at, parent)`: Loose leaves filling balls: spots = [(x, y, z, r, flatness)].
- `leaf_mat(c1, c2)`
- `bark()`: White aspen bark with dark eyes and scars.
- `aspen(h, at, seed, mb, ml, n)`: A tall, thin, golden aspen as one object.
- `soil(c1, c2)`
- `deer(s, at, rot, parent)`: A clay deer facing +x with its head down. Returns (group, head group).
- `soccer(r, at, parent)`

**kitchen**

- `honey_mat()`
- `jar(s, at, fill, honey, label, parent)`: A glass jar of honey. Returns (group, honey).
- `lid(s, at, parent, c)`
- `dip(o)`: Shorthand for a position animation that eases in and out.

**ice**

- `ice(c)`
- `flake(R, seed, mat, at, rot, parent, th, arms)`: A snowflake; the seed decides how its six arms look. Stands facing the camera. arms: a list that receives the six arm groups.
- `thermometer(at, h, keys, rot, parent, c)`: A wall thermometer; keys = [(seconds, fill 0..1)].
- `sunball(r, at, parent, power)`: A sun with a surface: yellow in the middle, orange at the rim, slightly mottled.
- `melt(g)`: Fades a frosted frog's frost: (seconds, 0..1).
- `hop(o, t0, t1, a, b, h)`: One jump from a to b.
- `cut_open(objs, at, size, parent)`: Takes a box-shaped bite out of solids, for showing what is inside.
- `lava(c1, c2, power, scale, speed, d)`: Molten stuff that crawls.
- `compass(s, at, rot, parent)`: A brass compass lying flat. Returns (group, needle); turn the needle with rot (0, 0, deg).
- `chain(pts, n)`: Fills the gaps of a limb: [(x, y, z, r)] or [(x, y, z, r, sx, sy, sz)] become many overlapping balls for `blob`.
- `polar_map(at, size, k, center, land, sea)`: The Arctic seen from above the pole, land raised like thick paper. k: units for 45 degrees of latitude; Greenwich points down.
