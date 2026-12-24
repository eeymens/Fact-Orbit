"""Where a filmed episode cuts, what each shot waits for, and what is heard. No Blender needed here."""
FPS = 24


def _finder(job):
    def at(word, scene, nth=0):
        hits = [w["start"] for w in job["words"] if w["scene"] == scene and w["word"].strip(".,!?").lower() == word]
        if len(hits) <= nth:
            raise KeyError(f"{job['film']}: '{word}' is not in line {scene + 1}")
        return hits[nth]
    return at


def kilogram(job):
    at, s = _finder(job), job["spans"]
    a1, a2, a3 = at("decided", 0) + .35, at("opening", 1) + .25, at("came", 2) + .2
    a4, a5, a6 = at("if", 3), at("now", 4), at("and", 4)
    k = [at(w, 1) for w in ("three", "different", "keys")]
    copy, fifty, light = at("copies", 2), at("50", 2), at("lighter", 2)
    never, every, heavy = at("never", 3) + .05, at("everything", 3), at("heavier", 3)
    const, floor = at("constant", 4), at("floor", 4)
    cuts = {
        "a": (0, a1, {}), "b": (a1, s[0][1], {}),
        "c": (s[1][0], a2, {}), "d": (a2, s[1][1], dict(k1=k[0], k2=k[1], k3=k[2])),
        "e": (s[2][0], a3, dict(copy=copy)), "f": (a3, s[2][1], dict(fifty=fifty, lighter=light)),
        "g": (s[3][0], a4, dict(hit=never)), "h": (a4, s[3][1], dict(every=every, heavy=heavy)),
        "i": (s[4][0], a5, {}), "j": (a5, a6, dict(on=const)), "k": (a6, s[4][1], dict(hit=floor)),
        "l": (s[5][0], s[5][1], dict(q=at("give", 5))),
    }
    heard = [(.05, "glass", .5), (a1 + .3, "glass", .25), (s[1][0] - .05, "boom", .7)]
    heard += [(t - .12, "key", .9) for t in k] + [(t + .02, "clunk", .8) for t in k]
    heard += [(copy, "clink", .9), (copy + .06, "creak", .4), (fifty - .1, "creak", .5), (fifty + .15, "tick", .7), (light, "tick", .5)]
    heard += [(never, "stamp", 1.2), (never + .16, "paper", .5), (every - .3, "swish", .5), (heavy, "creak", .8), (heavy + .04, "boom", .5)]
    heard += [(s[4][0], "sea", .7), (const - .26, "zap", .5), (const - .1, "zap", .4), (const, "hum", .5)]
    heard += [(floor, "crash", 1.3), (floor + .22, "clink", .35), (s[5][0], "paper", .5)]
    heard += [(s[5][0] + .35 + i * .72 + j * .11, "type", .35) for i in range(3) for j in range(5)]
    return cuts, heard


def _film(job):
    cuts, heard = globals()[job["film"]](job)
    return {n: (a, b, {q: t - a for q, t in cues.items()}) for n, (a, b, cues) in cuts.items()}, sorted(heard)


def cuts(job):
    return _film(job)[0]


def heard(job):
    return _film(job)[1]


def chunks(job, size=36):
    """Pieces small enough for one machine each: [{"shot": "a", "frames": "0:36"}]."""
    out = []
    for n, (a, b, _) in cuts(job).items():
        total = round(b * FPS) - round(a * FPS)
        k = max(1, round(total / size))
        e = [round(total * i / k) for i in range(k + 1)]
        out += [{"shot": n, "frames": f"{x}:{y}"} for x, y in zip(e, e[1:])]
    return out
