"""Narration with Kokoro TTS (free, runs on CPU). Returns word timings for captions."""
import re
import wave
from pathlib import Path

import numpy as np

from . import config

SR = 24000


def _write_wav(path: Path, audio: np.ndarray) -> None:
    pcm = (np.clip(audio, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def _estimate_words(text: str, start: float, end: float) -> list[dict]:
    """Fallback: spread words over [start, end] by character length."""
    words = text.split()
    if not words:
        return []
    weights = [len(w) + 2 for w in words]
    total = sum(weights)
    out, t = [], start
    for w, wt in zip(words, weights):
        d = (end - start) * wt / total
        out.append({"word": w, "start": t, "end": t + d})
        t += d
    return out


def synthesize(text: str, out_wav: Path) -> tuple[float, list[dict]]:
    """Returns (duration_seconds, [{word, start, end}, ...])."""
    if config.FAKE:
        return _fake(text, out_wav)

    from kokoro import KPipeline  # heavy import, only when needed

    pipe = KPipeline(lang_code="a")
    chunks, words, offset = [], [], 0.0
    for result in pipe(text, voice=config.VOICE, speed=config.SPEECH_SPEED):
        audio = result.audio
        if audio is None:
            continue
        audio = audio.detach().cpu().numpy() if hasattr(audio, "detach") else np.asarray(audio)
        dur = len(audio) / SR

        tokens = getattr(result, "tokens", None) or []
        chunk_words = []
        for tok in tokens:
            st, et = getattr(tok, "start_ts", None), getattr(tok, "end_ts", None)
            txt = (tok.text or "").strip()
            if not txt or st is None or et is None:
                continue
            # punctuation tokens get glued to the previous word
            if re.fullmatch(r"[^\w]+", txt) and chunk_words:
                chunk_words[-1]["word"] += txt
                continue
            chunk_words.append({"word": txt, "start": offset + st, "end": offset + et})
        if not chunk_words:  # older kokoro without timestamps
            chunk_words = _estimate_words(result.graphemes, offset, offset + dur)

        words += chunk_words
        chunks.append(audio)
        offset += dur

    full = np.concatenate(chunks) if chunks else np.zeros(SR)
    full = np.concatenate([np.zeros(int(0.15 * SR)), full, np.zeros(int(0.5 * SR))])
    for w in words:
        w["start"] += 0.15
        w["end"] += 0.15
    _write_wav(out_wav, full)
    return len(full) / SR, words


def _fake(text: str, out_wav: Path) -> tuple[float, list[dict]]:
    """Offline test: quiet tone, ~2.6 words/second."""
    n = len(text.split())
    dur = n / 2.6 + 0.65
    t = np.linspace(0, dur, int(dur * SR), endpoint=False)
    _write_wav(out_wav, 0.03 * np.sin(2 * np.pi * 220 * t))
    return dur, _estimate_words(text, 0.15, dur - 0.5)
