"""Narration with Kokoro-82M (Apache-2.0) on CPU, with the model's own word timings.

The public ONNX file hides the predicted duration of each phoneme. We expose it once
as a second output, so captions and animations land on the spoken word exactly.
"""
import hashlib
import json
import re
from functools import lru_cache

import numpy as np

from . import config

SR = 24000
FRAME = 600  # samples per duration unit
BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FILES = {"kokoro-v1.0.onnx": 325532387, "voices-v1.0.bin": 28214398}


def ensure_models():
    import requests

    config.MODEL_DIR.mkdir(parents=True, exist_ok=True)
    for name, size in FILES.items():
        path = config.MODEL_DIR / name
        for _ in range(6):
            have = path.stat().st_size if path.exists() else 0
            if have == size:
                break
            try:
                with requests.get(BASE + name, stream=True, timeout=60,
                                  headers={"Range": f"bytes={have}-"} if have else {}) as r:
                    r.raise_for_status()
                    with open(path, "ab" if r.status_code == 206 else "wb") as f:
                        for chunk in r.iter_content(1 << 20):
                            f.write(chunk)
            except requests.RequestException as e:
                print(f"  model download interrupted, resuming: {e}")
        else:
            raise RuntimeError(f"Could not download {name}")
    timed = config.MODEL_DIR / "kokoro-timed.onnx"
    if not timed.exists():
        import onnx
        from onnx import helper

        m = onnx.load(str(config.MODEL_DIR / "kokoro-v1.0.onnx"))
        m.graph.output.append(helper.make_empty_tensor_value_info("/encoder/Clip_output_0"))
        onnx.save(m, str(timed))
    return timed


@lru_cache(1)
def _engine():
    import onnxruntime as ort
    from misaki import en, espeak

    timed = ensure_models()
    g2p = en.G2P(trf=False, british=False, fallback=espeak.EspeakFallback(british=False))
    sess = ort.InferenceSession(str(timed), providers=["CPUExecutionProvider"])
    return g2p, sess, np.load(config.MODEL_DIR / "voices-v1.0.bin"), \
        json.loads((config.ROOT / "assets" / "kokoro_vocab.json").read_text(encoding="utf-8"))


def _voice(voices, name):
    """'af_heart' or a blend such as 'am_michael:0.7+am_fenrir:0.3'."""
    out = 0
    for part in name.split("+"):
        v, _, w = part.partition(":")
        out = out + voices[v] * float(w or 1)
    return out


def say(text: str, voice: str, speed: float):
    """One sentence. Returns (audio, [{word, start, end}])."""
    g2p, sess, voices, vocab = _engine()
    _, toks = g2p(text)
    ids, owner = [0], [None]
    for i, t in enumerate(toks):
        for ch in (t.phonemes or "") + (t.whitespace or ""):
            if ch in vocab:
                ids.append(vocab[ch])
                owner.append(i if ch != " " else None)
    ids.append(0)
    owner.append(None)
    if len(ids) > 510:
        raise ValueError(f"Sentence too long for the voice model: {text[:60]}…")
    style = _voice(voices, voice)[len(ids) - 2].astype(np.float32)
    audio, dur = sess.run(None, {"tokens": np.array([ids]), "style": style,
                                 "speed": np.array([speed], dtype=np.float32)})
    audio, dur = audio.reshape(-1), dur.reshape(-1)
    edges = np.concatenate([[0], np.cumsum(dur)]) * FRAME / SR
    words = []
    for i, t in enumerate(toks):
        pos = [k for k, o in enumerate(owner) if o == i]
        glue = words and not words[-1]["space"]
        if not re.search(r"\w", t.text):               # punctuation joins the previous word
            if words:
                words[-1]["word"] += t.text
                words[-1]["space"] = bool(t.whitespace)
            continue
        if not pos:
            continue
        s, e = float(edges[pos[0]]), float(edges[pos[-1] + 1])
        if glue:                                       # "fact-check", "don't"
            words[-1]["word"] += t.text
            words[-1]["end"] = e
            words[-1]["space"] = bool(t.whitespace)
        else:
            words.append({"word": t.text, "start": s, "end": e, "space": bool(t.whitespace)})
    return audio, words


def _trim(audio, words, keep=0.04):
    loud = np.flatnonzero(np.abs(audio) > 0.008)
    if not len(loud):
        return audio, words
    a = max(0, loud[0] - int(keep * SR))
    b = min(len(audio), loud[-1] + int(keep * 2 * SR))
    for w in words:
        w["start"], w["end"] = max(0, w["start"] - a / SR), min((b - a) / SR, w["end"] - a / SR)
    return audio[a:b], words


def narrate(episode: dict):
    """Speaks every scene. Returns (audio, scene spans, words with absolute times)."""
    if episode.get("lang") == "tr":
        from . import tts_tr, turkish
        speak, split = tts_tr.say, turkish.sentences
    else:
        speak, split = say, lambda s: re.split(r"(?<=[.!?…])\s+", s.strip())
    voice, speed = episode["voice"], float(episode.get("speed", 1.05))
    out, spans, words, t = [], [], [], 0.0

    def push(x):
        nonlocal t
        out.append(x)
        t += len(x) / SR

    push(np.zeros(int(0.08 * SR), np.float32))
    for i, sc in enumerate(episode["scenes"]):
        start = 0.0 if i == 0 else t
        for sent in split(sc["say"]):
            audio, ws = _trim(*speak(sent, voice, speed))
            for w in ws:
                words.append({**{k: v for k, v in w.items() if k in ("word", "cues")}, "start": w["start"] + t, "end": w["end"] + t, "scene": i})
            push(audio)
            push(np.zeros(int(0.17 * SR), np.float32))
        push(np.zeros(int(float(sc.get("hold", 0.12)) * SR), np.float32))
        spans.append([start, t])
    return np.concatenate(out).astype(np.float32), spans, words


def fake(episode: dict):
    """Silent stand-in for tests: 2.7 words per second."""
    spans, words, t = [], [], 0.0
    for i, sc in enumerate(episode["scenes"]):
        start = t
        if episode.get("lang") == "tr":
            from . import turkish
            said = [{"word": w["word"], "cues": w["cues"]} for w in turkish.words(sc["say"])]
        else:
            said = [{"word": w} for w in sc["say"].split()]
        for w in said:
            words.append({**w, "start": t, "end": t + 0.33, "scene": i})
            t += 0.37
        t += 0.3
        spans.append([start, t])
    return np.zeros(int(t * SR), np.float32), spans, words


def fingerprint(episode: dict) -> str:
    key = str(episode["voice"]) + str(episode.get("speed", 1.05)) + "|".join(
        s["say"] + str(s.get("hold", "")) for s in episode["scenes"])
    return hashlib.sha1(key.encode()).hexdigest()[:12]
