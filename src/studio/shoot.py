"""Films one shot of an episode with Blender. Runs under the Python that has `bpy`:

    python -m src.studio.shoot work/021.../timing.json SHOT OUT_DIR [--size 720x1280] [--samples 24] [--frames a:b[:step]]
"""
import argparse
import importlib
import json
import pathlib
import sys
import time


def main():
    p = argparse.ArgumentParser()
    p.add_argument("timing"), p.add_argument("shot"), p.add_argument("out")
    p.add_argument("--size", default="720x1280"), p.add_argument("--samples", type=int, default=24)
    p.add_argument("--frames")
    a = p.parse_args()
    import bpy

    from . import kit3d, plan
    job = json.loads(pathlib.Path(a.timing).read_text())
    film = importlib.import_module(f"src.studio.{job['film']}")
    start, end, cues = plan.cuts(job)[a.shot]
    w, h = map(int, a.size.split("x"))
    sc = kit3d.clear(w, h, a.samples)
    if hasattr(film, "VIEW"):                                   # another colour response, e.g. for a film about coloured light
        sc.view_settings.view_transform, sc.view_settings.look, sc.view_settings.exposure = film.VIEW[0], "None", film.VIEW[1]
    film.SETS[a.shot](end - start, **cues)
    n0, n1 = round(start * kit3d.FPS), round(end * kit3d.FPS)
    lo, hi, step = 0, n1 - n0, 1
    if a.frames:
        q = [int(x) if x else None for x in a.frames.split(":")]
        lo, hi, step = q[0] or 0, min(q[1] or hi, hi), q[2] if len(q) > 2 else 1
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    sc.render.image_settings.file_format, sc.render.image_settings.quality = "JPEG", 96
    for f in range(lo, hi, step):
        t = time.time()
        sc.frame_set(f)
        sc.render.filepath = str(out / f"{n0 + f:05d}.jpg")
        bpy.ops.render.render(write_still=True)
        print(f"{a.shot} {f}/{hi} {time.time() - t:.1f}s", file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
