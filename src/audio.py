"""Music and sound effects, synthesised here from scratch: nothing to license, nothing to claim.

Each episode names a mood and a seed, so chords, tempo and melody differ between videos.
"""
import numpy as np

SR = 48000


def _env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(t / max(a, 1e-4), 1) * np.exp(-np.maximum(t - a, 0) / d)


def _tone(f, dur, kind, rng):
    n = int(dur * SR)
    t = np.arange(n) / SR
    w = 2 * np.pi * f * t
    if kind == "pad":
        x = sum(np.sin(w * (1 + dt) + p) + 0.35 * np.sin(2 * w * (1 + dt) + p) + 0.12 * np.sin(3 * w * (1 - dt))
                for dt, p in zip((-0.003, 0.0, 0.0035), rng.uniform(0, 6, 3))) / 3
        k = min(n // 2, int(0.9 * SR))
        e = np.ones(n)
        e[:k] = np.sin(np.linspace(0, np.pi / 2, k)) ** 2
        e[-k:] *= np.cos(np.linspace(0, np.pi / 2, k)) ** 2
        return x * e
    if kind == "pluck":
        return (np.sin(w + 1.6 * np.exp(-t * 9) * np.sin(2 * w)) + 0.2 * np.sin(4 * w) * np.exp(-t * 14)) * _env(n, .004, .38)
    if kind == "marimba":
        return (np.sin(w) + 0.5 * np.sin(4 * w) * np.exp(-t * 22) + 0.15 * np.sin(9.2 * w) * np.exp(-t * 45)) * _env(n, .002, .2)
    if kind == "bass":
        return np.tanh(1.5 * np.sin(w) + 0.4 * np.sin(2 * w)) * _env(n, .008, .45)
    raise ValueError(kind)


def _lowpass(x, fc):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, fc, fs=SR, output="sos"), x, axis=0)


def _highpass(x, fc):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, fc, "high", fs=SR, output="sos"), x, axis=0)


def _reverb(x, rng, secs=1.8, wet=0.28):
    from scipy.signal import fftconvolve
    n = int(secs * SR)
    ir = rng.normal(size=(n, 2)) * np.exp(-np.arange(n) / SR * 3.6)[:, None]
    ir = _lowpass(ir, 5200)
    ir /= np.sqrt((ir ** 2).sum(0))
    out = np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
    return x * (1 - wet) + out * wet


MOODS = {
    # scale degrees in semitones, chord roots, tempo range, lead instrument
    "wonder": dict(scale=[0, 2, 4, 7, 9, 11], prog=[[0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17]],
                   bpm=(84, 96), lead="pluck", root=(50, 55), hat=False),
    "tense": dict(scale=[0, 2, 3, 5, 7, 10], prog=[[0, 3, 7, 10], [0, 3, 7, 10], [8, 12, 15, 19], [5, 8, 12, 15]],
                  bpm=(100, 112), lead="pluck", root=(45, 50), hat=True),
    "playful": dict(scale=[0, 2, 4, 5, 7, 9], prog=[[0, 4, 7, 9], [5, 9, 12, 16], [2, 5, 9, 12], [7, 11, 14, 17]],
                    bpm=(108, 122), lead="marimba", root=(52, 57), hat=True),
    "curious": dict(scale=[0, 2, 3, 5, 7, 9], prog=[[0, 3, 7, 9], [5, 9, 12, 14], [0, 3, 7, 9], [10, 14, 17, 21]],
                    bpm=(92, 104), lead="marimba", root=(48, 54), hat=False),
}


def _hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def music(duration, mood, seed):
    rng = np.random.default_rng(seed)
    m = MOODS[mood]
    bpm, root = rng.uniform(*m["bpm"]), int(rng.integers(*m["root"]))
    beat = 60 / bpm
    n = int((duration + 1) * SR)
    pad, lead, low = np.zeros((n, 2)), np.zeros((n, 2)), np.zeros((n, 2))

    def add(buf, x, at, gain, pan=0.0):
        i = int(at * SR)
        if i >= n:
            return
        x = x[:n - i]
        buf[i:i + len(x), 0] += x * gain * np.sqrt((1 - pan) / 2)
        buf[i:i + len(x), 1] += x * gain * np.sqrt((1 + pan) / 2)

    order = [0, *(1 + rng.permutation(len(m["prog"]) - 1))]
    motif = [(int(rng.integers(0, 8)), bool(rng.random() < 0.62)) for _ in range(8)]
    bar, k = 0.0, 0
    while bar < duration:
        ch = m["prog"][order[k % len(order)]]
        for note in ch[:4]:
            add(pad, _tone(_hz(root + 12 + note), beat * 4 + 0.8, "pad", rng), bar, 0.09, rng.uniform(-.6, .6))
        for b in (0, 2.5) if m["hat"] else (0,):
            add(low, _tone(_hz(root - 12 + ch[0] % 12), 1.2, "bass", rng), bar + b * beat, 0.32)
        if k >= 1:
            pool = sorted({root + 24 + (c % 12) for c in ch} | {root + 24 + s for s in m["scale"][:3]})
            for s, (deg, on) in enumerate(motif):
                if on or rng.random() < 0.12:
                    add(lead, _tone(_hz(pool[(deg + k) % len(pool)]), 1.1, m["lead"], rng),
                        bar + s * beat / 2, rng.uniform(.10, .16), rng.uniform(-.5, .5))
        if m["hat"]:
            for s in range(8):
                x = rng.normal(size=int(.05 * SR)) * np.exp(-np.arange(int(.05 * SR)) / SR * 90)
                add(low, _highpass(x, 7000), bar + s * beat / 2, 0.05 if s % 2 else 0.02, 0.2)
        bar += beat * 4
        k += 1
    x = _reverb(pad + lead, rng) + _lowpass(low, 6500)
    x = x[:int(duration * SR)]
    fade = np.minimum(1, np.minimum(np.arange(len(x)) / (.25 * SR), (len(x) - np.arange(len(x))) / (.5 * SR)))
    return x / (np.abs(x).max() + 1e-9) * fade[:, None]


def sfx(kind, seed=0):
    rng = np.random.default_rng(seed)

    def noise(d):
        return rng.normal(size=int(d * SR))

    def t(d):
        return np.arange(int(d * SR)) / SR

    if kind == "whoosh":
        x, tt = _lowpass(noise(.55), 2600), t(.55)
        return _highpass(x, 250) * np.sin(np.pi * tt / .55) ** 2 * 1.6
    if kind == "tick":
        return np.sin(2 * np.pi * 1900 * t(.05)) * np.exp(-t(.05) * 90) * .6
    if kind == "pop":
        tt = t(.12)
        return np.sin(2 * np.pi * (320 * tt + 1400 * tt ** 2)) * np.exp(-tt * 34)
    if kind == "ding":
        tt = t(1.1)
        return sum(a * np.sin(2 * np.pi * f * tt) for f, a in ((988, 1), (1976, .4), (2964, .15))) * np.exp(-tt * 5) * .5
    if kind == "hit":
        tt = t(.7)
        return np.tanh(2.2 * np.sin(2 * np.pi * (48 * tt + 9 * (1 - np.exp(-tt * 28))))) * np.exp(-tt * 6)
    if kind == "heart":
        tt = t(.5)
        beat = lambda s: np.where(tt >= s, np.sin(2 * np.pi * 56 * (tt - s)) * np.exp(-np.maximum(tt - s, 0) * 22), 0)
        return beat(0) + .7 * beat(.17)
    if kind == "thunder":
        tt = t(2.6)
        crack = _highpass(noise(2.6), 700) * np.exp(-tt * 16) * .8
        roll = _lowpass(noise(2.6), 170) * (np.exp(-tt * 1.5) * (1 + .6 * np.sin(2 * np.pi * 3.1 * tt + 1))) * 7
        return np.tanh(crack + roll)
    if kind == "zap":
        tt = t(.35)
        return np.tanh(3 * _highpass(noise(.35), 1500) * (np.sin(2 * np.pi * 57 * tt) > 0)) * np.exp(-tt * 11) * .7
    if kind == "bubble":
        tt = t(.2)
        return np.sin(2 * np.pi * (240 * tt + 1100 * tt ** 2)) * np.sin(np.pi * tt / .2) * .7
    raise ValueError(f"Unknown sound effect: {kind}")


def mix(voice24, duration, mood, seed, hits):
    """voice (24 kHz mono) + ducked music + [(time, kind, gain)] -> 48 kHz stereo."""
    from scipy.signal import resample_poly

    n = int(duration * SR)
    v = resample_poly(voice24, 2, 1)
    v = np.pad(v, (0, max(0, n - len(v))))[:n]
    v = _highpass(v, 70)
    v = v / (np.abs(v).max() + 1e-9) * .82
    env = _lowpass(np.abs(v), 4)
    duck = 1 - .62 * np.clip(env / (np.percentile(env, 85) + 1e-9), 0, 1)
    bed = music(duration, mood, seed)[:n] * .225 * duck[:, None]
    fx = np.zeros((n, 2))
    for i, (at, kind, gain) in enumerate(hits):
        k = int(max(0, at) * SR)
        x = sfx(kind, seed + i)[:max(0, n - k)]
        fx[k:k + len(x)] += (x * gain)[:, None]
    out = v[:, None] + bed + fx * .5
    return np.tanh(out * 1.05) * .92
