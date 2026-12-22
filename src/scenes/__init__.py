"""Registry of animated scenes. A scene draws one moment: scene(k, t, s).

k  drawing kit
t  seconds since the scene began
s  Scene: s.d (length), s.at("word") (when a word is spoken), s.p (parameters from the episode file)
"""
import importlib
import pkgutil
import re

REGISTRY = {}


def scene(sfx=None):
    """Decorator. sfx(s) returns [(second, kind, gain)] for the sound mix."""
    def deco(fn):
        REGISTRY[fn.__name__] = (fn, sfx)
        return fn
    return deco


def load():
    for m in pkgutil.iter_modules(__path__):
        importlib.import_module(f"{__name__}.{m.name}")
    return REGISTRY


class Scene:
    def __init__(self, spec, span, words, index, episode):
        self.p, self.i, self.episode = spec.get("params", {}), index, episode
        self.start, self.end = span
        self.d = span[1] - span[0]
        self.name = spec["visual"]
        self.words = [(self._names(w), w["start"] - span[0], w["end"] - span[0]) for w in words if w["scene"] == index]

    @staticmethod
    def _names(w):
        """What a word answers to: itself in English, its cues and its digits in another language."""
        if "cues" not in w:
            return {re.sub(r"[^\w]", "", w["word"].lower())}
        return set(w["cues"]) | {re.sub(r"\D", "", d) for d in re.findall(r"\d[\d.,]*", w["word"])}

    def at(self, word, nth=0, end=False):
        """Scene time at which a word starts (or ends). Fails loudly so script edits can't desync a scene."""
        key = re.sub(r"[^\w]", "", str(word).lower())
        hits = [w for w in self.words if key in w[0]]
        exact = [w for w in self.words if f"{key}.{nth + 1}" in w[0]]      # "one.2" in a Turkish text
        if exact:
            return exact[0][2 if end else 1]
        if len(hits) <= nth:
            raise KeyError(f"{self.episode['id']} / {self.name}: '{word}' (#{nth + 1}) is not in the narration")
        return hits[nth][2 if end else 1]
