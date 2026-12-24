"""Sounds of the set: metal, glass, paper, tiles. Made here, so nothing to license."""
import numpy as np

from ..audio import SR, _highpass, _lowpass


def _t(d):
    return np.arange(int(d * SR)) / SR


def _bell(f, parts, d, decay):
    t = _t(d)
    return sum(a * np.sin(2 * np.pi * f * r * t + i) * np.exp(-t * decay * (1 + .6 * i)) for i, (r, a) in enumerate(parts))


METAL = ((1, 1), (2.32, .7), (4.25, .45), (6.63, .3), (9.38, .18))


def make(kind, rng):
    noise = lambda d: rng.normal(size=int(d * SR))  # noqa: E731
    v = rng.uniform(.93, 1.07)
    if kind == "glass":
        return _bell(2350 * v, ((1, 1), (2.76, .4), (5.4, .15)), 1.4, 4) * .22
    if kind == "clink":
        return (_bell(1250 * v, METAL, .7, 11) + _bell(310 * v, ((1, 1), (2.7, .4)), .7, 20)) * .35
    if kind == "key":
        x = np.zeros(int(.24 * SR))
        for at, g in ((0, .5), (.05, .3), (.11, .7)):
            y = _highpass(noise(.03), 2500) * np.exp(-_t(.03) * 160) * g + _bell(2900 * v, METAL, .03, 60)[:int(.03 * SR)] * .3 * g
            i = int(at * SR)
            x[i:i + len(y)] += y
        return x * .5
    if kind == "clunk":
        t = _t(.4)
        return (np.sin(2 * np.pi * 105 * v * t) * np.exp(-t * 20) + _lowpass(noise(.4), 900) * np.exp(-t * 55) * 2.2) * .8
    if kind == "boom":
        t = _t(1.6)
        return (np.sin(2 * np.pi * (52 * t)) * np.exp(-t * 3.4) + _lowpass(noise(1.6), 160) * np.exp(-t * 3) * 2) * .6
    if kind == "creak":
        t = _t(.45)
        f = 330 * v + 90 * np.sin(2 * np.pi * 2.1 * t)
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (np.sin(2 * np.pi * 37 * t) > .2)
        return _lowpass(_highpass(x, 500), 2600) * np.sin(np.pi * t / .45) ** 2 * .16
    if kind == "tick":
        return _highpass(noise(.02), 3000) * np.exp(-_t(.02) * 260) * .8
    if kind == "stamp":
        t = _t(.5)
        return np.tanh(1.8 * np.sin(2 * np.pi * (70 * t + 5 * (1 - np.exp(-t * 40)))) * np.exp(-t * 15)
                       + _lowpass(noise(.5), 1800) * np.exp(-t * 60) * 2.4)
    if kind == "paper":
        t = _t(.35)
        return _highpass(noise(.35), 2200) * (np.abs(_lowpass(noise(.35), 26)) * 22).clip(0, 1) * np.sin(np.pi * t / .35) * .18
    if kind == "swish":
        t = _t(.6)
        return _highpass(_lowpass(noise(.6), 1700), 300) * np.sin(np.pi * t / .6) ** 2 * .8
    if kind == "sea":
        t = _t(2.4)
        return _lowpass(_highpass(noise(2.4), 260), 2400) * np.sin(np.pi * t / 2.4) ** 1.5 * (.5 + .5 * np.sin(2 * np.pi * .42 * t - 1)) * .5
    if kind == "zap":
        t = _t(.09)
        return _highpass(noise(.09), 1800) * (np.sin(2 * np.pi * 100 * t) > 0) * np.exp(-t * 25) * .5
    if kind == "hum":
        t = _t(1.9)
        x = sum(np.sin(2 * np.pi * 100 * k * t) / k for k in (1, 2, 3, 5, 7))
        return x * np.minimum(1, t * 30) * np.minimum(1, (1.9 - t) * 5) * .1
    if kind == "crash":
        t = _t(1.1)
        x = np.tanh(2 * np.sin(2 * np.pi * (58 * t + 6 * (1 - np.exp(-t * 35)))) * np.exp(-t * 9)) * .9
        x += _highpass(noise(1.1), 1200) * np.exp(-t * 26) * .8
        for _ in range(22):
            i = int(rng.uniform(.02, .75) ** 1.3 * SR)
            y = _bell(rng.uniform(2200, 5200), ((1, 1), (2.6, .5)), .12, 45) * rng.uniform(.03, .14)
            x[i:i + len(y)] += y[:len(x) - i]
        return x
    if kind == "type":
        return (_highpass(noise(.03), 1400) * np.exp(-_t(.03) * 190) + np.sin(2 * np.pi * 190 * v * _t(.03)) * np.exp(-_t(.03) * 120)) * .7
    if kind == "ding":
        return _bell(990 * v, ((1, 1), (2.76, .35), (5.4, .12)), 1.6, 3.2) * .25
    if kind == "deep":                                          # water or space all around
        t = _t(3.2)
        return (_lowpass(noise(3.2), 120) * 2.4 + .25 * np.sin(2 * np.pi * 46 * t)) * np.sin(np.pi * t / 3.2) ** 1.2 * .7
    if kind == "bubbles":
        x = np.zeros(int(1.1 * SR))
        for i in range(9):
            d = rng.uniform(.05, .11)
            t, f = _t(d), rng.uniform(380, 900)
            y = np.sin(2 * np.pi * (f * t + f * 3.5 * t * t)) * np.sin(np.pi * t / d) ** 2 * rng.uniform(.15, .5)
            j = int(rng.uniform(0, .95) * SR)
            x[j:j + len(y)] += y[:len(x) - j]
        return x * .5
    if kind in ("ratchet", "geiger", "crackle"):
        d, n, hi = {"ratchet": (.8, 16, 1600), "geiger": (.9, 26, 3200), "crackle": (1.4, 60, 2600)}[kind]
        x = np.zeros(int(d * SR))
        for i in range(n):
            y = _highpass(noise(.02), hi) * np.exp(-_t(.02) * 240) * rng.uniform(.3, .8)
            j = int((i / n if kind == "ratchet" else rng.uniform(0, .97) ** (1.5 if kind == "crackle" else 1)) * d * SR)
            x[j:j + len(y)] += y[:len(x) - j]
        return x * .7
    if kind == "wind":
        t = _t(3)
        return _lowpass(_highpass(noise(3), 180), 800) * np.sin(np.pi * t / 3) ** 1.4 * (.6 + .4 * np.sin(2 * np.pi * .7 * t)) * .5
    if kind == "rocket":
        t = _t(3)
        return np.tanh(_lowpass(noise(3), 420) * 3) * np.minimum(1, t * 6) * np.exp(-t * .9) * .8
    if kind == "squish":
        t = _t(.35)
        return _lowpass(_highpass(noise(.35), 250), 900 * v) * np.sin(np.pi * t / .35) ** 2 * (.5 + .5 * np.sin(2 * np.pi * 21 * t)) * 1.5
    if kind == "pop":
        t = _t(.12)
        return np.sin(2 * np.pi * (260 * v * t + 1500 * t * t)) * np.exp(-t * 34) * .7
    if kind == "thud":
        t = _t(.3)
        return (np.sin(2 * np.pi * (85 * v * t + 3 * (1 - np.exp(-t * 50)))) * np.exp(-t * 22) + _lowpass(noise(.3), 600) * np.exp(-t * 50)) * .9
    if kind == "roll":
        t = _t(1.3)
        return _lowpass(noise(1.3), 420) * (.6 + .4 * np.sin(2 * np.pi * (4 * t + 3 * t * t))) * np.sin(np.pi * t / 1.3) ** .7 * 1.6
    if kind == "beep":
        t = _t(.13)
        return np.sin(2 * np.pi * 1320 * t) * np.sin(np.pi * t / .13) ** .5 * .22
    if kind == "laser":
        t = _t(.5)
        return np.sin(2 * np.pi * (2400 * t - 1900 * t * t)) * np.exp(-t * 7) * .2
    if kind == "firework":
        t = _t(1.9)
        x = np.tanh(2.2 * np.sin(2 * np.pi * (64 * t + 5 * (1 - np.exp(-t * 30)))) * np.exp(-t * 7)) * .8 + _lowpass(noise(1.9), 500) * np.exp(-t * 5)
        y = make("crackle", rng) * .45
        x[int(.3 * SR):int(.3 * SR) + len(y)] += y[:len(x) - int(.3 * SR)]
        return x * .8
    if kind == "flame":
        t = _t(1.2)
        return _lowpass(_highpass(noise(1.2), 120), 700) * (np.minimum(1, t * 25) * np.exp(-t * 2)) * (.7 + .3 * _lowpass(noise(1.2), 18) * 9).clip(0, 1.4) * .9
    if kind == "plane":
        t = _t(3)
        return (_lowpass(noise(3), 520) + .2 * np.sin(2 * np.pi * 118 * t)) * np.sin(np.pi * t / 3) * .5
    if kind == "buzz":
        t = _t(1.3)
        f = 215 + 18 * np.sin(2 * np.pi * 3.1 * t) + 9 * np.sin(2 * np.pi * 7 * t)
        x = np.cumsum(f) / SR
        return _lowpass(2 * (x % 1) - 1, 2400) * np.sin(np.pi * t / 1.3) ** .8 * .16
    if kind == "ice":                                           # freezing over: many tiny cracks and a shimmer
        x = make("crackle", rng) * .5
        for _ in range(7):
            i = int(rng.uniform(0, .8) * SR)
            y = _bell(rng.uniform(2600, 5200), ((1, 1), (2.7, .4)), .4, 12) * rng.uniform(.03, .09)
            x[i:i + len(y)] += y[:len(x) - i]
        return x
    if kind == "flat":
        t = _t(1.1)
        return np.sin(2 * np.pi * 880 * t) * np.minimum(1, t * 60) * np.minimum(1, (1.1 - t) * 6) * .1
    if kind == "heart":
        t = _t(.55)
        f = lambda u, g: np.where(u > 0, np.sin(2 * np.pi * (58 * u + 2 * (1 - np.exp(-u * 40)))) * np.exp(-np.clip(u, 0, 9) * 20), 0) * g  # noqa: E731
        return (f(t, 1) + f(t - .22, .7)) * .95
    if kind == "sugar":
        x = np.zeros(int(1.6 * SR))
        for _ in range(60):
            i = int(rng.uniform(.05, .92) * 1.5 * SR)
            y = (_highpass(noise(.03), 1500) * np.exp(-_t(.03) * 170) + np.sin(2 * np.pi * rng.uniform(700, 1500) * _t(.03)) * np.exp(-_t(.03) * 150)) * rng.uniform(.1, .4)
            x[i:i + len(y)] += y[:len(x) - i]
        return x * .6
    if kind == "frogs":
        x = np.zeros(int(2 * SR))
        for k in range(5):
            i, f = int(rng.uniform(0, 1.7) * SR), rng.uniform(520, 760)
            t = _t(.22)
            y = np.sin(2 * np.pi * f * t) * (.5 + .5 * np.sin(2 * np.pi * 38 * t)) * np.sin(np.pi * t / .22) * .2
            x[i:i + len(y)] += y[:len(x) - i]
        return x
    if kind == "rain":
        t = _t(3)
        return _highpass(noise(3), 1800) * np.sin(np.pi * t / 3) ** .6 * .09
    raise ValueError(f"Unknown sound: {kind}")


def room(x, rng, wet=.16):
    """The set stands in a room."""
    from scipy.signal import fftconvolve
    n = int(.7 * SR)
    ir = _lowpass(rng.normal(size=(n, 2)) * np.exp(-np.arange(n) / SR * 9)[:, None], 4200)
    ir /= np.sqrt((ir ** 2).sum(0))
    return x * (1 - wet) + np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1) * wet


def lay(track, heard, seed):
    """Adds [(seconds, sound, gain)] to a 48 kHz stereo track."""
    rng = np.random.default_rng(seed)
    fx = np.zeros_like(track)
    for at, kind, gain in heard:
        i = int(max(0, at) * SR)
        x = make(kind, rng)[:max(0, len(fx) - i)] * gain
        pan = rng.uniform(-.25, .25)
        fx[i:i + len(x)] += np.stack([x * (1 - pan), x * (1 + pan)], 1) * .5
    return np.tanh((track + room(fx, rng)) * 1.0)
