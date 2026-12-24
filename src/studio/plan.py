"""Where a filmed episode cuts, what each shot waits for, and what is heard. No Blender needed here."""
import importlib

FPS = 24


def finder(job):
    def at(word, scene, nth=0):
        hits = [w["start"] for w in job["words"] if w["scene"] == scene and w["word"].strip(".,!?").lower() == word]
        if len(hits) <= nth:
            raise KeyError(f"{job['film']}: '{word}' is not in line {scene + 1}")
        return hits[nth]
    return at


def _film(job):
    cuts, heard = importlib.import_module(f"src.studio.{job['film']}").plan(finder(job), job["spans"])
    return {n: (a, b, {q: t - a for q, t in cues.items()}) for n, (a, b, cues) in cuts.items()}, sorted(heard)


def cuts(job):
    return _film(job)[0]


def heard(job):
    return _film(job)[1]


def chunks(job, size=20):
    """Pieces small enough for one machine each: [{"shot": "a", "frames": "0:36"}]."""
    out = []
    for n, (a, b, _) in cuts(job).items():
        total = round(b * FPS) - round(a * FPS)
        k = max(1, round(total / size))
        e = [round(total * i / k) for i in range(k + 1)]
        out += [{"shot": n, "frames": f"{x}:{y}"} for x, y in zip(e, e[1:])]
    return out
