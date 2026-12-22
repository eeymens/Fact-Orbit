"""Turkish narration with Supertonic 3 on CPU (code MIT, model OpenRAIL-M: free for commercial use, the maker
claims nothing in the output, and machine-made speech must be disclosed, which the description does).

The model gives no word times. A multilingual speech recogniser (Omnilingual ASR, Apache-2.0) listens to each
sentence and says when it heard every letter. The same pass is the quality check: a sentence that was not
understood is spoken again.
"""
import difflib
import re
import tarfile
import zlib
from functools import lru_cache

import numpy as np

from . import config, turkish

BASE = "https://github.com/k2-fsa/sherpa-onnx/releases/download/"
VOICE = "sherpa-onnx-supertonic-3-tts-int8-2026-05-11"
EARS = "sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12"
GOOD, TRIES = .93, 5


def _get(kind, name):
    """Downloads and unpacks one of the two models, once."""
    import requests
    folder = config.MODEL_DIR / "tr" / name
    if (folder / "ready").exists() or (folder / "README.md").exists():
        return folder
    folder.parent.mkdir(parents=True, exist_ok=True)
    tmp = folder.parent / f"{name}.tar.bz2"
    for n in range(4):
        try:
            with requests.get(f"{BASE}{kind}/{name}.tar.bz2", stream=True, timeout=60) as r:
                r.raise_for_status()
                with open(tmp, "wb") as f:
                    for chunk in r.iter_content(1 << 20):
                        f.write(chunk)
            with tarfile.open(tmp) as t:
                t.extractall(folder.parent, filter="data")
            break
        except (requests.RequestException, tarfile.TarError, EOFError) as e:
            print(f"  model download interrupted, trying again: {e}")
    else:
        raise RuntimeError(f"Could not download {name}")
    tmp.unlink()
    (folder / "ready").touch()
    return folder


@lru_cache(1)
def _engines():
    import sherpa_onnx as so
    v, e = _get("tts-models", VOICE), _get("asr-models", EARS)
    parts = {k: str(v / f"{k}.int8.onnx") for k in ("duration_predictor", "text_encoder", "vector_estimator", "vocoder")}
    model = so.OfflineTtsSupertonicModelConfig(**parts, tts_json=str(v / "tts.json"), unicode_indexer=str(v / "unicode_indexer.bin"),
                                               voice_style=str(v / "voice.bin"))
    mouth = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=model, num_threads=4)))
    ears = so.OfflineRecognizer.from_omnilingual_asr_ctc(model=str(e / "model.int8.onnx"), tokens=str(e / "tokens.txt"), num_threads=4)
    return so, mouth, ears


def letters(s):
    return re.sub(r"[^a-zçğıöşü]", "", turkish.lower(s).translate(str.maketrans("âîû", "aiu")))


def align(words, heard, length):
    """Puts a start and an end on each word. `heard` is [(letter, second)]. Returns how well it was understood, 0 to 1."""
    want = [(ch, i) for i, w in enumerate(words) for ch in letters(w["say"])]
    m = difflib.SequenceMatcher(None, "".join(c for c, _ in want), "".join(c for c, _ in heard), autojunk=False)
    times = [[] for _ in words]
    for a, b, n in m.get_matching_blocks():
        for k in range(n):
            times[want[a + k][1]].append(heard[b + k][1])
    known = [i for i, x in enumerate(times) if x]
    for i, w in enumerate(words):
        if times[i]:
            w["start"], w["end"] = times[i][0] - .05, times[i][-1] + .07
        else:                                            # not heard: sit between the neighbours that were
            a = max((k for k in known if k < i), default=None)
            b = min((k for k in known if k > i), default=None)
            t0, t1 = times[a][-1] + .05 if a is not None else 0.0, times[b][0] - .05 if b is not None else length
            gap = [k for k in range(len(words)) if (a is None or k > a) and (b is None or k < b)]
            step = max(.02, (t1 - t0) / len(gap))
            w["start"] = t0 + gap.index(i) * step
            w["end"] = w["start"] + step
    for w, nxt in zip(words, words[1:]):
        w["start"] = max(0.0, w["start"])
        w["end"] = max(w["start"] + .02, min(w["end"], nxt["start"]))
        nxt["start"] = max(nxt["start"], w["end"])
        nxt["end"] = max(nxt["end"], nxt["start"] + .02)
    return m.ratio()


def _speak(text, voice, speed, seed):
    so, mouth, _ = _engines()
    g = so.GenerationConfig()
    g.sid, g.num_steps, g.speed = int(voice), 12, float(speed)
    g.extra["lang"], g.extra["seed"] = "tr", seed
    out = mouth.generate(text, g)
    return np.array(out.samples, np.float32), out.sample_rate


@lru_cache(16)
def _lead(voice):
    """A clearly Turkish sentence played to the recogniser first. Without it a short sentence can be taken for another language."""
    from scipy.signal import resample_poly
    audio, _ = _speak("Merhaba, bu videoda sizinle Türkçe konuşuyorum.", voice, 1.05, 7)
    return np.concatenate([resample_poly(audio, 160, 441), np.zeros(4800)]).astype(np.float32)


def _hear(audio, voice):
    from scipy.signal import resample_poly
    ears, lead = _engines()[2], _lead(voice)
    st = ears.create_stream()
    st.accept_waveform(16000, np.concatenate([lead, resample_poly(audio, 160, 441)]).astype(np.float32))
    ears.decode_stream(st)
    skip = len(lead) / 16000 - .05
    toks = [(tok, t - skip - .05) for tok, t in zip(st.result.tokens, st.result.timestamps) if t >= skip]
    return [(c, t) for tok, t in toks for c in letters(tok)], "".join(tok for tok, _ in toks)


def say(sentence, voice, speed):
    """One sentence, as turkish.sentences() gives it. Returns (audio at 24 kHz, [{word, cues, start, end}])."""
    from scipy.signal import resample_poly
    text = " ".join(w["say"] for w in sentence if w["say"])
    best = None
    for n in range(TRIES):
        audio, rate = _speak(text, voice, speed, zlib.crc32(text.encode()) % 100000 + n)       # same text, same sound
        heard, script = _hear(audio, voice)
        words = [dict(w) for w in sentence]
        score = align(words, heard, len(audio) / rate)
        if best is None or score > best[0]:
            best = (score, audio, words, script)
        if score >= GOOD:
            break
    score, audio, words, heard = best
    if score < .85:
        print(f"  Check by ear ({score:.0%} understood): {text}\n    heard: {heard}")
    audio = resample_poly(audio, 80, 147).astype(np.float32)           # 44.1 -> 24 kHz, the mixer's rate
    return audio / max(1.0, np.abs(audio).max() / .95), words
