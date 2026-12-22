"""Machine drafts with a free Cloudflare text model, built only from the text of trusted pages.

A draft is raw material. It goes to drafts/, never to queue/, and `post` never looks there:
someone reads it, fixes it, draws a scene for it and moves it. That human step is also what
separates this channel from the mass-produced videos YouTube refuses to pay for.
"""
import json
import re
from datetime import date

import requests

from . import config, episode, verify

LOOKS = {
    "space": {"font": "Poppins-ExtraBold", "display": "DMSerifDisplay-Regular", "bg": "#101426", "ink": "#F5F1FF", "accent": "#FFC857", "accent2": "#6C7BFF", "dim": "#565D86", "caption": "box", "size": 86, "cut": "slide"},
    "physics": {"font": "Anton-Regular", "display": "Anton-Regular", "case": "upper", "bg": "#0F0D14", "ink": "#FFFFFF", "accent": "#FFE14D", "accent2": "#FF5C7A", "dim": "#5C5668", "size": 120, "cut": "flash"},
    "biology": {"font": "LilitaOne-Regular", "display": "LilitaOne-Regular", "bg": "#10261A", "ink": "#F7FFE8", "accent": "#B6F04A", "accent2": "#3FA66B", "dim": "#47684F", "size": 106, "cut": "iris"},
    "chemistry": {"font": "ArchivoBlack-Regular", "display": "ArchivoBlack-Regular", "bg": "#1B1226", "ink": "#FFF5FA", "accent": "#4DF0D0", "accent2": "#F0569B", "dim": "#64506F", "size": 84, "cut": "flash"},
}
VOICES = {"space": "af_heart", "physics": "am_michael", "biology": "af_bella", "chemistry": "am_fenrir"}
ENDINGS = ("ask_reel", "ask_orbit", "ask_typing", "ask_bubbles")
MOODS = {"space": "wonder", "physics": "tense", "biology": "playful", "chemistry": "curious"}

PROMPT = """You write one 25-30 second vertical science video for curious adults, in plain spoken English.
Use ONLY facts stated in the SOURCE pages. Never add a number, date or claim that is not there.

Reply with one JSON object and nothing else:
{"title": "under 60 characters, specific, no clickbait",
 "description": "one factual sentence",
 "tags": ["3 short tags"],
 "scenes": [ exactly 5 of {"say": "1-2 short spoken sentences", "visual": "...", "params": {...}} ],
 "question": "one short question that invites viewers to comment the topic of the next video, tied to this subject",
 "ideas": ["3 example answers of 1 or 2 words"],
 "claims": [ 2-4 of {"text": "the fact", "url": "source url", "quote": "6 to 20 words copied EXACTLY from that page"} ]}

Total narration without the question 60-85 words. The first sentence is the surprise itself, at most 14 words, no "did you know".
Explain WHY it is true in the middle. End the scenes on a dry, specific line, never "follow for more".

Allowed visuals:
- "big_number": {"value": number, "unit": "text", "label": "text", "prefix": ""}
- "bars": {"title": "text", "items": [["name", number, "shown text"], ... 2 to 4]}
- "sizes": {"small": ["name", number], "big": ["name", number]}
- "statement": {"lines": ["1 to 3 lines of at most 14 characters"]}
- "photo": {"ai_prompt": "a clearly illustrated, non-photorealistic scene, no people, no text", "label": "short text"}
Use at least 3 different visuals. Every number shown must be in the sources."""


def ask(messages):
    if not (config.CF_ACCOUNT_ID and config.CF_API_TOKEN):
        raise SystemExit("CF_ACCOUNT_ID / CF_API_TOKEN missing")
    r = requests.post(f"https://api.cloudflare.com/client/v4/accounts/{config.CF_ACCOUNT_ID}/ai/run/{config.CF_TEXT_MODEL}",
                      headers={"Authorization": f"Bearer {config.CF_API_TOKEN}"}, timeout=180,
                      json={"messages": messages, "max_tokens": 1800, "temperature": 0.6})
    if r.status_code != 200:
        raise SystemExit(f"Cloudflare text model: HTTP {r.status_code} {r.text[:300]}")
    out = r.json()["result"]["response"]
    return out if isinstance(out, str) else json.dumps(out)


def numbers(text):
    return {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,]*\.?\d*", text)}


def faults(ep, pages):
    bad = [p for p in episode.problems(ep, episode.everything()) if "previous video" not in p]
    alltext = " ".join(pages.values())
    for c in ep["claims"]:
        if verify.plain(c.get("quote", "")) not in pages.get(c.get("url"), ""):
            bad.append(f"this quote is not on {c.get('url')}: {c.get('quote')}")
    loose = numbers(json.dumps([[s["say"], s.get("params", {})] for s in ep["scenes"]])) - numbers(alltext)
    if loose:
        bad.append(f"numbers that are not in the sources: {', '.join(sorted(loose))}")
    if any(not re.search(r"[.!?]$", s["say"].strip()) for s in ep["scenes"]):
        bad.append("end every spoken sentence with . ! or ?")
    if len(ep["title"].split()) < 4:
        bad.append("the title must state the surprise in at least 4 words")
    if len({s["visual"] for s in ep["scenes"][:-1]}) < 3:
        bad.append("use at least 3 different visuals")
    return bad or undrawable(ep)


def tidy(scene):
    """The model likes to write "740 nm" where the drawing needs 740."""
    def num(v):
        m = re.search(r"-?\d[\d,]*\.?\d*", v) if isinstance(v, str) else None
        return float(m[0].replace(",", "")) if m else v
    p = scene.get("params") or {}
    if "value" in p:
        p["value"] = num(p["value"])
    for pair in p.get("items", []) + [p[k] for k in ("small", "big") if k in p]:
        pair[1] = num(pair[1])
    return {**scene, "params": p}


def undrawable(ep):
    """Draws one frame of each scene, so a parameter of the wrong kind goes back to the model and not to the renderer."""
    import skia

    from . import render, tts
    _, spans, words = tts.fake(ep)
    bad, c = [], skia.Surface(render.W, render.H).getCanvas()
    film = render.Film(ep, spans, words)
    for i, s in enumerate(film.scenes):
        if s.name == "photo":
            continue
        try:
            film._paint(c, s, s.d * .9)
        except Exception as e:
            bad.append(f"scene {i + 1} ({s.name}) cannot be drawn, use numbers for values: {type(e).__name__} {e}")
    return bad


def pick(key):
    bank = json.loads(config.TOPICS.read_text(encoding="utf-8"))["topics"]
    if key:
        return next((t for t in bank if t["id"] == key), None) or exit(f"No topic '{key}' in topics.json")
    done = episode.everything()
    fresh = [t for t in bank if not (config.DRAFT_DIR / f"{t['id']}.json").exists()
             and all(episode.similarity(t["idea"], d["title"] + " " + episode.script(d)) < .7 for d in done)]
    theme = config.WEEK[date.today().weekday()]
    return next((t for t in fresh if t["theme"] == theme), None) or (fresh[0] if fresh else None)


def run(key=None):
    topic = pick(key)
    if not topic:
        print("The topic bank is empty: add ideas to topics.json")
        return 1
    pages = {}
    for url in topic["sources"]:
        if not episode.trusted(url):
            raise SystemExit(f"Not a trusted source: {url}")
        text, note = verify.fetch(url)
        if text:
            pages[url] = text
        else:
            print(f"  skipped {url}: {note}")
    if not pages:
        raise SystemExit("None of the sources opened")
    print(f"Topic: {topic['id']} ({len(pages)} source pages)")
    src = "\n\n".join(f"SOURCE {u}\n{t[:9000]}" for u, t in pages.items())
    msgs = [{"role": "system", "content": PROMPT}, {"role": "user", "content": f"TOPIC: {topic['idea']}\n\n{src}"}]
    number = max([e["number"] for e in episode.everything()] or [0]) + 1
    for attempt in range(4):
        raw = ask(msgs)
        try:
            d = json.loads(re.search(r"\{.*\}", raw, re.S).group(0))
            theme = topic["theme"]
            ep = {"id": topic["id"], "number": number, "theme": theme, "format": "draft", "title": d["title"], "voice": VOICES[theme],
                  "speed": 1.06, "look": LOOKS[theme], "music": {"mood": MOODS[theme], "seed": number * 7},
                  "scenes": [tidy(s) for s in d["scenes"]] + [{"say": d["question"], "visual": ENDINGS[number % 4], "params": {"ideas": d["ideas"][:3]}, "hold": 0.8}],
                  "claims": [{**c, "publisher": c["url"].split("/")[2]} for c in d["claims"]],
                  "description": d["description"], "tags": d["tags"], "approved": False}
            bad = faults(ep, pages)
        except (AttributeError, KeyError, TypeError, ValueError, IndexError) as e:
            ep, bad = None, [f"unusable JSON: {type(e).__name__} {e}"]
        if not bad:
            config.DRAFT_DIR.mkdir(exist_ok=True)
            path = config.DRAFT_DIR / f"{ep['id']}.json"
            path.write_text(json.dumps(ep, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print(f"Draft saved: {path.relative_to(config.ROOT)}\n  {ep['title']}\n  {episode.script(ep)}")
            return 0
        print(f"  attempt {attempt + 1} rejected: " + "; ".join(bad))
        msgs = msgs[:2] + [{"role": "assistant", "content": raw}, {"role": "user", "content": "Fix these and send the whole JSON again:\n- " + "\n- ".join(bad)}]
    print("No draft passed the checks. That is the model's fault, not a broken run: try another topic.")
    return 0
