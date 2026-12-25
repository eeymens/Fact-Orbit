"""Makes assets/land.png and assets/arctic.json from Natural Earth's public-domain coastlines (world-atlas 2.0.2, land-110m.json).

    python tools/land_mask.py land-110m.json
"""
import json
import sys

import numpy as np
import skia


def rings(path):
    t = json.load(open(path))
    (sx, sy), (tx, ty), arcs = t["transform"]["scale"], t["transform"]["translate"], []
    for a in t["arcs"]:
        x = y = 0
        p = []
        for dx, dy in a:
            x, y = x + dx, y + dy
            p.append((x * sx + tx, y * sy + ty))
        arcs.append(p)

    def ring(ids):
        o = []
        for i in ids:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            o += a[1:] if o else a
        q = [o[0]]
        for x, y in o[1:]:                      # follow the coast across the date line instead of jumping back
            while x - q[-1][0] > 180:
                x -= 360
            while x - q[-1][0] < -180:
                x += 360
            q.append((x, y))
        return q

    def walk(g):
        if g["type"] == "GeometryCollection":
            for x in g["geometries"]:
                yield from walk(x)
        else:
            for p in [g["arcs"]] if g["type"] == "Polygon" else g["arcs"]:
                yield [ring(r) for r in p]
    return list(walk(t["objects"]["land"]))


def main(path):
    land, W, H = rings(path), 2048, 1024
    s = skia.Surface(W, H)
    c = s.getCanvas()
    c.clear(skia.ColorBLACK)
    for p in land:
        for shift in (-360, 0, 360):
            q = skia.Path()
            q.setFillType(skia.PathFillType.kEvenOdd)
            for r in p:
                q.addPoly([skia.Point((x + shift + 180) / 360 * W, (90 - y) / 180 * H) for x, y in r], True)
            c.drawPath(q, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True))
    c.drawRect(skia.Rect.MakeLTRB(0, 172 / 180 * H, W, H), skia.Paint(Color=skia.ColorWHITE))
    s.makeImageSnapshot().save("assets/land.png", skia.kPNG)
    out = []
    for p in land:
        r = p[0]
        if max(y for _, y in r) < 52 or min(y for _, y in r) < -60:
            continue
        pts = []
        for x, y in r:                          # seen from above the pole, 45 degrees = 1 unit, Greenwich down
            d, a = (90 - max(y, 36)) / 45, np.radians(x)
            pts.append([round(float(d * np.sin(a)), 4), round(float(-d * np.cos(a)), 4)])
        out.append(pts)
    json.dump(out, open("assets/arctic.json", "w"))


if __name__ == "__main__":
    main(sys.argv[1])
