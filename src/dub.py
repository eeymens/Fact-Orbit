"""A second sound track for the finished English video: Turkish voice, same music and effects, same length.

YouTube plays it to viewers who use YouTube in Turkish. It is added by hand in Studio, since no API takes it,
and only on channels that have Advanced features.
"""
import re

import numpy as np

from . import audio, config, render, scenes, tts, tts_tr, turkish
from .tts import SR

FASTEST = 1.3


def place(starts, lengths, a, b, gap=.1):
    """Moves each sentence as near as possible to where it wants to start, in order, inside a..b."""
    res, t = [], a
    for i, (want, d) in enumerate(zip(starts, lengths)):
        rest = sum(lengths[i:]) + gap * (len(lengths) - i - 1)
        t = max(t, min(want, b - rest))
        res.append(t)
        t += d + gap
    return res


def _wanted(words, scene, fallback):
    """Start time that puts the marked Turkish words on the moments they have in the English picture."""
    off = []
    for w in words:
        for c in list(w["cues"]) + [re.sub(r"\D", "", d) for d in re.findall(r"\d[\d.,]*", w["word"])]:
            name, _, nth = c.partition(".")
            try:
                off.append(scene.start + scene.at(name, int(nth or 1) - 1) - w["start"])
            except KeyError:
                pass
    return float(np.median(off)) if off else fallback


def voice(ep, spans, words):
    """The Turkish narration laid over the English timing. Returns 24 kHz audio of the same length."""
    out = np.zeros(int(spans[-1][1] * SR) + 1, np.float32)
    for i, (say, (a, b)) in enumerate(zip(ep["tr"]["say"], spans)):
        scene = scenes.Scene(ep["scenes"][i], (a, b), words, i, ep)
        a, room = max(a, .08), b - max(a, .08) - .1
        sents, speed = turkish.sentences(say), float(ep["tr"].get("speed", 1.05))
        for _ in range(4):
            takes = [tts._trim(*tts_tr.say(s, ep["tr"]["voice"], speed)) for s in sents]
            need = sum(len(x) / SR for x, _ in takes) + .1 * (len(takes) - 1)
            if need <= room:
                break
            speed = speed * need / room * 1.02
            if speed > FASTEST:
                raise SystemExit(f"{ep['id']}: Turkish line {i + 1} needs {need:.1f}s but the scene has {room:.1f}s. Shorten it.")
        lengths = [len(x) / SR for x, _ in takes]
        slack, t, starts = (room - need) / len(takes), a, []
        for (_, ws), d in zip(takes, lengths):
            starts.append(_wanted(ws, scene, t))
            t += d + .1 + min(.3, slack)
        for (x, _), t in zip(takes, place(starts, lengths, a, a + room)):
            k = int(t * SR)
            out[k:k + len(x)] += x[:len(out) - k]
        print(f"  scene {i + 1}: {need:.1f} of {room:.1f}s, speed {speed:.2f}")
    return out


def file_name(ep):
    """Starts like the video's title, so the pair is easy to find in Studio."""
    return f"{ep['number']:02d} - " + re.sub(r'[\\/:*?"<>|]', "", ep["title"]) + " - TURKCE"


def make(ep):
    import soundfile as sf
    spans, words = tts.narrate(ep)[1:]
    work = config.WORK_DIR / "turkce"
    work.mkdir(parents=True, exist_ok=True)
    name, m = file_name(ep), ep["music"]
    film = render.Film(ep, spans, words)
    n = round(np.ceil(film.duration * config.FPS) / config.FPS * audio.SR)        # exactly as long as the picture
    mix = audio.mix(voice(ep, spans, words), film.duration, m["mood"], m["seed"], film.hits())
    sf.write(work / "mix.wav", np.pad(mix, ((0, max(0, n - len(mix))), (0, 0)))[:n], audio.SR)
    render._ffmpeg(["-i", "mix.wav", "-af", render.MASTER, "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "256k", f"{name}.mp3"], cwd=work)
    (work / "mix.wav").unlink()
    tr = ep["tr"]
    (work / f"{name}.txt").write_text(f"{tr['title']}\n\n{tr['description']}\n\n{turkish.MARK.sub(lambda x: x[1], tr['say'][-1])}\n",
                                      encoding="utf-8")
    print(f"  {work / name}.mp3")
    return work / f"{name}.mp3"
