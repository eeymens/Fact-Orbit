"""Draws every frame in parallel, then joins picture and sound into a 1080x1920 MP4."""
import math
import multiprocessing as mp
import os
import subprocess
from pathlib import Path

import numpy as np
import skia

from . import audio, captions, config, scenes, tts
from .kit import H, W, Kit, out, sprite

MASTER = "loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.6:level=disabled"      # YouTube's loudness
CUT = .22  # seconds a scene change takes


def _ffmpeg(args, **k):
    p = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, args)], capture_output=True, text=True, **k)
    if p.returncode:
        raise RuntimeError(f"ffmpeg failed: {p.stderr[-1500:]}")


class Film:
    def __init__(self, episode, spans, words):
        self.reg = scenes.load()
        self.e, self.look = episode, episode["look"]
        self.scenes = [scenes.Scene(sp, spans[i], words, i, episode) for i, sp in enumerate(episode["scenes"])]
        self.duration = spans[-1][1]
        self.groups = captions.group(words)

    def hits(self):
        res = []
        for s in self.scenes:
            fx = self.reg[s.name][1]
            res += [(s.start + a, kind, g) for a, kind, g in (fx(s) if fx else [])]
            if s.i:
                res.append((s.start - .12, "whoosh", .35))
        return sorted(res)

    def _paint(self, c, s, t):
        c.save()
        k = Kit(c, self.look)
        k.seed = self.e["number"]
        self.reg[s.name][0](k, t, s)
        c.restore()

    def frame(self, c, t):
        s = next((s for s in self.scenes if t < s.end), self.scenes[-1])
        c.clear(skia.Color(*Kit(c, self.look).bg))
        lt = t - s.start
        if s.i and lt < CUT:
            self._cut(c, s, lt)
        else:
            self._paint(c, s, lt)
        k = Kit(c, self.look)
        k.cover(sprite("vignette", .55))
        k.cover(sprite("grain", int(t * 12) % 6))
        captions.draw(k, self.groups, t)

    def _cut(self, c, s, lt):
        """Each format has its own way of changing scene."""
        prev = self.scenes[s.i - 1]
        x = out(lt, 0, CUT)
        style = self.look.get("cut", "slide")
        if style == "flash":
            self._paint(c, s, lt)
            c.drawPaint(skia.Paint(Color=skia.Color(255, 255, 255, int(190 * (1 - x)))))
            return
        self._paint(c, prev, prev.d + lt)
        c.save()
        if style == "iris":
            p = skia.Path()
            p.addCircle(W / 2, H * .4, x * 1500)
            c.clipPath(p, skia.ClipOp.kIntersect, True)
        else:
            c.clipRect(skia.Rect.MakeLTRB(W * (1 - x), 0, W, H))
            c.translate(W * (1 - x) * .35, 0)
        self._paint(c, s, lt)
        c.restore()


def _work(job):
    ep, spans, words, a, b, path = job
    film = Film(ep, spans, words)
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                          "-r", str(config.FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                          "-threads", "2", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                          "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709:out_range=tv", str(path)],
                         stdin=subprocess.PIPE)
    for n in range(a, b):
        c.resetMatrix()
        film.frame(c, n / config.FPS)
        p.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("encoder failed")
    return path


def still(ep, spans, words, t, path):
    surf = skia.Surface(W, H)
    Film(ep, spans, words).frame(surf.getCanvas(), t)
    surf.makeImageSnapshot().save(str(path), skia.kPNG)


def cover(ep, spans, words, path):
    """The hook at its fullest, without captions."""
    film, surf = Film(ep, spans, words), skia.Surface(W, H)
    c, s = surf.getCanvas(), film.scenes[0]
    film._paint(c, s, s.d - .05)
    Kit(c, film.look).cover(sprite("vignette", .55))
    surf.makeImageSnapshot().save(str(path), skia.kJPEG, 92)


def sheet(ep, spans, words, path, n=18, cols=6, times=None):
    """Contact sheet, for checking a video at a glance."""
    film = Film(ep, spans, words)
    times = times or [film.duration * (i + .5) / n for i in range(n)]
    times[0] = 0.0 if times[0] < .9 else times[0]
    tw, th = W // 3, H // 3
    rows = math.ceil(len(times) / cols)
    big = skia.Surface(tw * cols, th * rows)
    for i, t in enumerate(times):
        s = skia.Surface(W, H)
        film.frame(s.getCanvas(), t)
        big.getCanvas().drawImageRect(s.makeImageSnapshot(), skia.Rect.MakeXYWH(i % cols * tw, i // cols * th, tw, th),
                                      skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    big.makeImageSnapshot().save(str(path), skia.kJPEG, 88)


def render(ep, voice, spans, words, work: Path) -> Path:
    """`ep` must already hold its pictures (pictures.prepare)."""
    film = Film(ep, spans, words)
    total = int(math.ceil(film.duration * config.FPS))
    n = max(1, os.cpu_count() or 1)
    edges = np.linspace(0, total, n * 2 + 1).astype(int)
    jobs = [(ep, spans, words, int(a), int(b), work / f"part{i:02d}.mp4")
            for i, (a, b) in enumerate(zip(edges, edges[1:])) if b > a]
    with mp.get_context("spawn").Pool(n) as pool:
        parts = pool.map(_work, jobs, chunksize=1)
    (work / "parts.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))

    import soundfile as sf
    m = ep["music"]
    sf.write(work / "mix.wav", audio.mix(voice, film.duration, m["mood"], m["seed"], film.hits()), audio.SR)
    final = work / "final.mp4"
    _ffmpeg(["-f", "concat", "-safe", "0", "-i", "parts.txt", "-i", "mix.wav", "-map", "0:v", "-map", "1:a",
             "-c:v", "copy", "-af", MASTER, "-ar", "48000", "-c:a", "aac", "-b:a", "256k",
             "-shortest", "-movflags", "+faststart", final.name], cwd=work)
    for p in parts:
        p.unlink()
    return final
