"""Before filming: writes the timings. After filming: puts captions, film grain and sound on the frames.

    python -m src.studio.finish plan .github/film.json    -> work/<episode>.json for each film, and the pieces to film
    python -m src.studio.finish join 021 kilogram FRAMES_DIR [film.mp4]
"""
import importlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import skia

from .. import audio, captions, config, episode, render, tts
from ..kit import H, W, font, out
from . import foley, plan

FONT, SIZE, Y = "ArchivoBlack-Regular", 82, 1400


def _episode(key):
    for d in (config.QUEUE_DIR, config.DONE_DIR, config.DRAFT_DIR):
        for p in d.glob(f"{key}*.json"):
            return episode.load(p)
    raise SystemExit(f"No episode starts with {key}")


def _timing(key, film):
    ep = _episode(key)
    voice, spans, words = tts.narrate(ep)
    return ep, voice, {"film": film, "id": ep["id"], "spans": [list(map(float, s)) for s in spans], "words": words}


def place(groups, cuts, special):
    """Each group stands where its shot leaves room, and never jumps at a cut: the shot its middle falls in decides."""
    for g in groups:
        mid = (g["start"] + g["end"]) / 2
        g["y"] = next((special.get(n, Y) for n, (a, b, _) in cuts.items() if a <= mid < b), Y)
    return groups


def caption(c, groups, t):
    """Plain white words that arrive as they are spoken, like a subtitle someone cut by hand."""
    g = next((g for g in groups if g["start"] - .02 <= t < g["end"]), None)
    if g is None:
        return
    words = [captions.clean(w["word"]) for w in g["words"]]
    ft = font(FONT, SIZE)
    gap = SIZE * .3
    ws = [ft.measureText(w) for w in words]
    total = sum(ws) + gap * (len(ws) - 1)
    k = min(1, 900 / total)
    x = W / 2 - total * k / 2
    c.save()
    c.translate(x, g.get("y", Y))
    c.scale(k, k)
    x = 0
    for w, ww, word in zip(words, ws, g["words"]):
        a = out(t, word["start"] - .06, word["start"] + .06)
        if a > 0:
            dy = 10 * (1 - a)
            for blur, al in ((16, .75), (4, .55)):
                p = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(255 * al * a)),
                               MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
                c.drawString(w, x, dy + 3, ft, p)
            c.drawString(w, x, dy, ft, skia.Paint(AntiAlias=True, Color=skia.Color(250, 246, 236, int(255 * a))))
        x += ww + gap
    c.restore()


def glow(rgba, amount):
    """Bright light spills into the air around it, as in a lens."""
    from scipy.ndimage import gaussian_filter, zoom
    x = rgba[..., :3].astype(np.float32) / 255
    small = x[::6, ::6]
    top = small * np.clip((small.max(2, keepdims=True) - .72) / .28, 0, 1)
    soft = sum(gaussian_filter(top, (r, r, 0)) * k for r, k in ((3, .9), (11, 1.4)))
    soft = np.stack([zoom(soft[..., i], 6, order=1)[:H, :W] for i in range(3)], 2) * amount
    rgba[..., :3] = ((1 - (1 - x) * (1 - np.clip(soft, 0, 1))) * 255).astype(np.uint8)
    return rgba


def join(key, film, frames, dest=None):
    ep, voice, job = _timing(key, film)
    work = config.WORK_DIR / f"{ep['id']}-film"
    work.mkdir(parents=True, exist_ok=True)
    dur = job["spans"][-1][1]
    n, groups = round(dur * plan.FPS), captions.group(job["words"])
    mod = importlib.import_module(f"src.studio.{film}")
    place(groups, plan.cuts(job), getattr(mod, "CAPTION", {}))
    files = {int(p.stem): p for p in Path(frames).rglob("*.jpg")}
    gone = [i for i in range(n) if i not in files]
    if gone:
        raise SystemExit(f"{len(gone)} frames are missing, first {gone[:5]}")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r",
                          str(plan.FPS), "-i", "-", "-vf",
                          "eq=gamma=1.13:saturation=1.05,vignette=PI/9,noise=alls=4:allf=t,scale=out_color_matrix=bt709:out_range=tv",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "16M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-color_primaries", "bt709",
                          "-color_trc", "bt709", "-colorspace", "bt709", str(work / "picture.mp4")], stdin=subprocess.PIPE)
    amount = getattr(mod, "GLOW", 0)
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    for i in range(n):
        im = skia.Image.open(str(files[i]))
        c.drawImageRect(im, skia.Rect.MakeWH(W, H), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        if amount:
            lit = glow(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType), amount)
            c.drawImage(skia.Image.fromarray(lit, colorType=skia.kRGBA_8888_ColorType), 0, 0)
        caption(c, groups, i / plan.FPS)
        p.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("encoder failed")
    import soundfile as sf
    m = ep["music"]
    track = audio.mix(voice, dur, m["mood"], m["seed"], [])
    sf.write(work / "mix.wav", foley.lay(np.asarray(track), plan.heard(job), m["seed"]), audio.SR)
    final = Path(dest) if dest else work / "final.mp4"
    render._ffmpeg(["-i", work / "picture.mp4", "-i", work / "mix.wav", "-c:v", "copy", "-af", render.MASTER, "-ar", "48000",
                    "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", final])
    print(final)


def main(args):
    if args[0] == "plan":
        job = json.loads(Path(args[1]).read_text())
        Path("work").mkdir(exist_ok=True)
        pieces = []
        for f in job["films"]:
            _, _, timing = _timing(f["episode"], f["film"])
            Path(f"work/{f['episode']}.json").write_text(json.dumps(timing, default=float))
            pieces += [{"episode": f["episode"], **p} for p in plan.chunks(timing) if p["shot"] in f.get("only", p["shot"])]
        print(json.dumps(pieces))
    else:
        join(*args[1:])


if __name__ == "__main__":
    main(sys.argv[1:])
