"""The Turkish side of an episode: text with cues, numbers, on-screen labels.

A Turkish sentence marks which word drives the animation, because word order differs from English:

    "Üstelik {ters|backwards} yöne dönüyor."      the word "ters" fires the cue "backwards"
    "{bir|one} tur ... {tam|one.2} bir tur"        one.2 is the second "one" of the English text
    "{CO2|dioxide|=karbondioksit}"                 shown as CO2, spoken as karbondioksit

Digits need no mark: 225 in Turkish answers to 225 in English.
"""
import re

FONTS = {"LilitaOne-Regular": "PaytoneOne-Regular"}      # Lilita One has no ğ, ş or İ
UNITS = {"km", "mm", "cm", "kg", "g", "µs", "co", "he", "spf", "n", "c", "o", "s", "fe", "cu"}
MARK = re.compile(r"\{([^{}|]*)((?:\|[^{}|]*)*)\}")


def upper(s):
    return "".join(c if c == "µ" else c.upper() for c in s.replace("i", "İ").replace("ı", "I"))


def lower(s):
    return s.replace("İ", "i").replace("I", "ı").lower()


def number(s):
    """12,500.5 -> 12.500,5"""
    if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?|\d+\.\d+", s):
        return s.translate(str.maketrans(",.", ".,"))
    return s


def _say_number(s):
    from num2words import num2words
    whole, _, part = s.replace(".", "").partition(",")
    out = _spaced(num2words(int(whole), lang="tr"))
    if part:
        zeros = len(part) - len(part.lstrip("0"))
        out += " virgül" + " sıfır" * zeros + (" " + _spaced(num2words(int(part), lang="tr")) if part.strip("0") else "")
    return out


def _spaced(w):
    """ikiyüzyirmibeş -> iki yüz yirmi beş"""
    names = "sıfır bir iki üç dört beş altı yedi sekiz dokuz on yirmi otuz kırk elli altmış yetmiş seksen doksan yüz bin milyon milyar".split()
    return " ".join(re.findall("|".join(sorted(names, key=len, reverse=True)), w))


def spoken(word):
    """How a written word is read: 1868'de -> bin sekiz yüz altmış sekizde."""
    m = re.match(r"^(\D*)(\d[\d.]*(?:,\d+)?)(.*)$", word)
    if not m:
        return word
    a, n, b = m.groups()
    dot = "." if n.endswith(".") else ""
    return a + _say_number(n.rstrip(".")) + re.sub(r"^['’]", "", b) + dot


def words(text):
    """[{word, cues, say}] in reading order. A marked phrase of several words puts its cue on the first one."""
    res, pos = [], 0

    def plain(s, cues=(), say=None):
        parts = s.split()
        for i, w in enumerate(parts):
            if not re.search(r"\w", w) and res:          # stray punctuation belongs to the previous word
                res[-1]["word"] += w
                res[-1]["say"] += w
                continue
            res.append({"word": w, "cues": list(cues) if i == 0 else [], "say": (say if i == 0 else "") if say else spoken(w)})

    glue = False
    for m in list(MARK.finditer(text)) + [None]:
        chunk = text[pos:m.start()] if m else text[pos:]
        if glue and chunk and not chunk[0].isspace():     # "{turu|spin}." keeps its full stop
            tail = re.match(r"\S+", chunk)[0]
            res[-1]["word"] += tail
            res[-1]["say"] += tail
            chunk = chunk[len(tail):]
        plain(chunk)
        if not m:
            break
        opts = [o for o in m[2].split("|") if o]
        plain(m[1], [o for o in opts if not o.startswith("=")], next((o[1:] for o in opts if o.startswith("=")), None))
        pos, glue = m.end(), True
    return res


def sentences(text, least=40):
    """Splits after . ! ? but keeps very short sentences with a neighbour: alone they sound clipped."""
    out = [[]]
    for w in words(text):
        out[-1].append(w)
        if re.search(r"[.!?…]$", w["word"]):
            out.append([])
    res = []
    for s in filter(None, out):
        if res and min(len(" ".join(w["say"] for w in x)) for x in (res[-1], s)) < least:
            res[-1] += s
        else:
            res.append(s)
    return res


def digits(text):
    return {re.sub(r"\D", "", d) for d in re.findall(r"\d[\d.,]*", text)}


class Labels:
    """Swaps the English words drawn on screen for Turkish ones and remembers what had no translation."""

    def __init__(self, table):
        self.table, self.done, self.missing = dict(table), set(table.values()), set()

    def __call__(self, s):
        if s in self.done or not s:
            return s
        if s in self.table:
            return self.table[s]
        s = re.sub(r"^(\d[\d.,]*)%$", r"%\1", s)              # 92% -> %92
        nums = [number(n.rstrip(".,")) + n[len(n.rstrip(".,")):] for n in re.findall(r"\d[\d.,]*", s)]
        key = re.sub(r"\d[\d.,]*", "{}", s)
        if key in self.table and key != "{}":
            r = self.table[key].format(*(n.rstrip(".,") for n in nums))
        else:
            r = key.replace("{}", "\0")
            for n in nums:
                r = r.replace("\0", n, 1)
            left = [w for w in re.findall(r"[^\W\d_]+", s) if w.lower() not in UNITS]
            if left:
                self.missing.add(s)
        self.done.add(r)
        return r


def episode(ep):
    """The same episode, narrated and labelled in Turkish."""
    tr = ep["tr"]
    look = {**ep["look"], "lang": "tr", "labels": Labels(tr.get("labels", {}))}
    for k in ("font", "display"):
        look[k] = FONTS.get(look[k], look[k])
    return {**ep, "lang": "tr", "id": ep["id"] + "-tr", "title": tr["title"], "description": tr["description"],
            "tags": tr.get("tags", ep["tags"]), "voice": tr["voice"], "speed": tr.get("speed", 1.05), "look": look,
            "scenes": [{**s, "say": say} for s, say in zip(ep["scenes"], tr["say"])]}


def problems(ep):
    """What is wrong with the Turkish version. Digits must match the English text, which is the checked one."""
    from . import scenes, tts
    tr, bad = ep["tr"], []
    for k in ("title", "description", "voice", "say", "labels"):
        if not tr.get(k):
            bad.append(f"tr: missing {k}")
    if bad:
        return bad
    if len(tr["say"]) != len(ep["scenes"]):
        return [f"tr: {len(tr['say'])} scenes, English has {len(ep['scenes'])}"]
    if len(tr["title"]) > 70:
        bad.append("tr: title is over 70 characters")
    for i, (a, b) in enumerate(zip(ep["scenes"], tr["say"])):
        extra = digits(MARK.sub(lambda m: m[1], b)) - digits(a["say"])
        if extra:
            bad.append(f"tr: scene {i + 1} has numbers that the English text does not: {', '.join(sorted(extra))}")
    t = episode(ep)
    _, spans, ws = tts.fake(t)
    reg = scenes.load()
    for i, sp in enumerate(t["scenes"]):
        s = scenes.Scene(sp, spans[i], ws, i, t)
        try:
            (reg[s.name][1] or (lambda _: 0))(s)
        except KeyError as e:
            bad.append(f"tr: {e.args[0]}")
    return bad
