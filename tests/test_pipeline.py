import copy

import pytest

from src import captions, config, episode, render, scenes, tts, verify, writer, youtube


def queue():
    return [episode.load(p) for p in sorted(config.QUEUE_DIR.glob("*.json"))]


def needs_download(e):
    return any(k in s.get("params", {}) for s in e["scenes"] for k in ("nasa_id", "ai_prompt"))


@pytest.fixture
def ep():
    return copy.deepcopy(queue()[0])


def test_queue_passes_its_own_rules():
    for e in queue():
        assert episode.problems(e, episode.everything()) == []


@pytest.mark.parametrize("e", [e for e in queue() if not needs_download(e)], ids=lambda e: e["id"])
def test_every_scene_draws(e):
    """Scenes are timed to spoken words; this catches a script edit that broke a cue."""
    import skia
    _, spans, words = tts.fake(e)
    film = render.Film(e, spans, words)
    film.hits()
    surf = skia.Surface(render.W, render.H)
    for a, b in spans:
        film.frame(surf.getCanvas(), (a + b) / 2)


def test_repeat_topic_is_refused(ep):
    twin = copy.deepcopy(ep)
    twin["id"], twin["number"] = "999-twin", 999
    assert any("too close" in p for p in episode.problems(twin, [ep]))


def test_neighbours_must_differ(ep):
    twin = copy.deepcopy(ep)
    twin["id"], twin["number"] = "x", ep["number"] + 1
    assert any("same format" in p for p in episode.problems(twin, [ep]))


def test_untrusted_or_missing_source_is_refused(ep):
    ep["claims"][0]["url"] = "https://nasa.gov.example.com/x"
    ep["claims"][1]["quote"] = ""
    text = " ".join(episode.problems(ep))
    assert "trusted" in text and "without full source" in text


class Page:
    def __init__(self, text, status_code=200):
        self.text, self.status_code = text, status_code


def test_quote_check(ep):
    ep["claims"] = [{"text": "a", "url": "u1", "publisher": "p", "quote": "it's 243 Earth days"},
                    {"text": "b", "url": "u1", "publisher": "p", "quote": "never said"},
                    {"text": "c", "url": "u2", "publisher": "p", "quote": "x"}]
    pages = {"u1": Page("<p>And it\u2019s <b>243</b>&nbsp;Earth\n days.</p>"), "u2": Page("", 404)}
    assert [r[0] for r in verify.check(ep, get=lambda u, **k: pages[u])] == [True, False, False]


def test_upload_needs_switch_and_approval(ep, monkeypatch):
    ep["approved"] = True
    with pytest.raises(PermissionError, match="Uploads are off"):
        youtube.guard(ep)
    monkeypatch.setattr(config, "UPLOAD_ENABLED", True)
    for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        monkeypatch.setattr(config, k, "x")
    youtube.guard(ep)
    for v in (False, None, "true", 1):
        ep["approved"] = v
        with pytest.raises(PermissionError, match="not approved"):
            youtube.guard(ep)



def test_privacy_is_always_sent(ep):
    m = youtube.metadata(ep)
    assert m["status"]["privacyStatus"] == "private"
    assert m["status"]["containsSyntheticMedia"] is True
    assert ep["claims"][0]["url"] in m["snippet"]["description"]


def test_secret_with_newline(monkeypatch):
    monkeypatch.setenv("CF_API_TOKEN", "abc\n")
    assert config.env("CF_API_TOKEN") == "abc"


def test_captions_never_overlap(ep):
    _, _, words = tts.fake(ep)
    g = captions.group(words)
    assert all(a["end"] <= b["start"] + 1e-6 for a, b in zip(g, g[1:]))
    assert sum(len(x["words"]) for x in g) == len(words)


def test_draft_numbers_must_come_from_the_page(ep):
    bad = writer.faults(ep, {c["url"]: "nothing here" for c in ep["claims"]})
    assert any("numbers that are not" in b for b in bad) and any("quote is not" in b for b in bad)


def test_unknown_cue_fails_loudly(ep):
    _, spans, words = tts.fake(ep)
    s = scenes.Scene(ep["scenes"][0], spans[0], words, 0, ep)
    with pytest.raises(KeyError, match="not in the narration"):
        s.at("banana")
