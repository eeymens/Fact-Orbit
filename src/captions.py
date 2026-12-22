"""Captions: two or three words at a time, the spoken word marked. Drawn inside Shorts' safe area."""
import re

from . import turkish
from .kit import Kit, W, font, pop

Y = 1392          # Shorts covers roughly the bottom 20% with its own buttons and title
MAX_W = 900


def group(words):
    """Break on punctuation, scene change, or length."""
    out, cur = [], []
    for i, w in enumerate(words):
        if cur and (w["scene"] != cur[-1]["scene"] or len(cur) >= 3
                    or len(" ".join(x["word"] for x in cur + [w])) > 17
                    or re.search(r"[.!?,:;…]$", cur[-1]["word"])):
            out.append(cur)
            cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    res = []
    for i, g in enumerate(out):
        end = g[-1]["end"] + .35
        if i + 1 < len(out):
            end = min(end, out[i + 1][0]["start"])
        res.append({"start": g[0]["start"] if i else 0.0, "end": end, "words": g})
    return res


def clean(w):
    """Commas and full stops only add noise at this size; keep ? and !"""
    return re.sub(r"[.,;:…]+$", "", w)


def draw(k: Kit, groups, t):
    g = next((g for g in groups if g["start"] - .02 <= t < g["end"]), None)
    if g is None:
        return
    look = k.look
    f, style = look["font"], look.get("caption", "color")
    words = [clean(w["word"]) for w in g["words"]]
    if look.get("case") == "upper":
        words = [turkish.upper(w) if look.get("lang") == "tr" else w.upper() for w in words]
    size = look.get("size", 96)
    ft = font(f, size)
    space = max(ft.measureText(" ") * 1.5, size * .36)
    ws = [ft.measureText(w) for w in words]
    total = sum(ws) + space * (len(words) - 1)
    if total > MAX_W:
        size, ws, space = size * MAX_W / total, [w * MAX_W / total for w in ws], space * MAX_W / total
        total = MAX_W
    x = W / 2 - total / 2
    s0 = .9 + .1 * pop(t, g["start"] - .02, .2)
    k.c.save()
    k.c.translate(W / 2, Y)
    k.c.scale(s0, s0)
    k.c.translate(-W / 2, -Y)
    now = max((i for i, w in enumerate(g["words"]) if t >= w["start"] - .03), default=0)
    if style == "box":
        k.box(x + sum(ws[:now]) + space * now - 16, Y - size * .62, ws[now] + 32, size * 1.24, look["accent"], r=20)
    for i, (w, ww) in enumerate(zip(words, ws)):
        on = i == now
        c = (look["bg"] if style == "box" else look["accent"]) if on else look["ink"]
        grow = min(.09, .6 * space / max(ww, 1))          # never swallow the gap to the next word
        sc = 1 + (grow * pop(t, g["words"][i]["start"] - .03, .22) if on and style != "box" else 0)
        k.text(w, x + ww / 2, Y, size, c, f=f, stroke=0 if on and style == "box" else size * .2,
               stroke_c=look["bg"], scale=sc, own=True)
        x += ww + space
    k.c.restore()
