import copy
import json
from datetime import datetime, timezone

import pytest
import skia

from src import release, captions, config, dub, episode, instagram, main, render, scenes, tts, tts_tr, turkish, verify, writer, youtube


def queue():
    """Waiting and already posted episodes: the queue alone is empty at the end of a good week."""
    return [e for e in sorted(episode.everything(), key=lambda e: e["number"])]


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


def test_closed_page_passes_only_with_a_valid_stamp(ep, monkeypatch):
    monkeypatch.setattr(verify.time, "sleep", lambda s: None)
    class Down:
        status_code, text = 503, ""
    c = dict(ep["claims"][0])
    down = lambda *a, **k: Down()
    look = lambda c: verify.check({"claims": [c]}, get=down)[0][0]
    c["checked"] = verify.stamp(c, "2026-12-22")
    assert look(c)
    assert not look({**c, "quote": "other words"}) and not look({k: v for k, v in c.items() if k != "checked"})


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


def test_draft_that_cannot_be_drawn_goes_back(ep):
    ep["scenes"][0].update(visual="bars", params={"title": "x", "items": [["a", 1, "1"], ["b", 2, "2"]]})
    assert writer.undrawable(ep) == []
    ep["scenes"][0]["params"]["items"][0][1] = "one"
    assert "scene 1 (bars)" in writer.undrawable(ep)[0]


def test_draft_values_become_numbers():
    s = writer.tidy({"say": "x", "visual": "sizes", "params": {"small": ["a", "1,380.5 nm"], "big": ["b", 740]}})
    assert s["params"] == {"small": ["a", 1380.5], "big": ["b", 740]}
    assert writer.tidy({"say": "x", "visual": "bars", "params": {"items": [["a", "7", "7 m"]]}})["params"]["items"] == [["a", 7.0, "7 m"]]


def test_unknown_cue_fails_loudly(ep):
    _, spans, words = tts.fake(ep)
    s = scenes.Scene(ep["scenes"][0], spans[0], words, 0, ep)
    with pytest.raises(KeyError, match="not in the narration"):
        s.at("banana")


def test_ends_with_its_own_question(ep):
    twin = copy.deepcopy(ep)
    twin["id"], twin["number"] = "x", 999
    assert any("same closing question" in p for p in episode.problems(twin, [ep]))
    assert ep["scenes"][-1]["say"] in youtube.metadata(ep)["snippet"]["description"]
    ep["scenes"].pop()
    assert any("next topic" in p for p in episode.problems(ep))


# ---------- Turkish ----------
def test_dub_keeps_order_and_stays_inside_the_scene():
    assert dub.place([0, 1, 9], [1, 1, 1], 0, 10) == [0, 1.1, 9]
    late = dub.place([9, 9, 9], [1, 1, 1], 0, 4)
    assert late == pytest.approx([.8, 1.9, 3.0])
    assert dub.place([-5], [1], 2, 4) == [2]


TURKISH = [e for e in queue() if "tr" in e]


@pytest.mark.parametrize("e", [e for e in TURKISH if not needs_download(e)], ids=lambda e: e["id"])
def test_turkish_draws_and_leaves_no_english_on_screen(e):
    t = turkish.episode(e)
    _, spans, words = tts.fake(t)
    film, surf = render.Film(t, spans, words), skia.Surface(1080, 1920)
    for a, b in spans:
        for x in (.02, .35, .6, .85, .99):
            film.frame(surf.getCanvas(), a + (b - a) * x)
    assert t["look"]["labels"].missing == set()
    from src.kit import typeface
    text = "".join(e["tr"]["say"]) + "".join(e["tr"]["labels"].values())
    for name in {t["look"]["font"], t["look"]["display"]}:
        lost = {c for c in text + turkish.upper(text) if not c.isspace() and c not in "{}|=" and not typeface(name).unicharToGlyph(ord(c))}
        assert not lost, f"{name} cannot draw {lost}"


def test_turkish_numbers_and_letters():
    assert turkish.spoken("1868'de") == "bin sekiz yüz altmış sekizde"
    assert turkish.spoken("0,01") == "sıfır virgül sıfır bir" and turkish.spoken("10.000.") == "on bin."
    assert turkish.upper("ışık için") == "IŞIK İÇİN"
    lab = turkish.Labels({"BUMP #{}": "ÇARPMA #{}"})
    assert [lab(x) for x in ("BUMP #4", "20,000 km", "0.5 g", "92%")] == ["ÇARPMA #4", "20.000 km", "0,5 g", "%92"]
    assert not lab.missing and lab("HELLO") == "HELLO" and lab.missing == {"HELLO"}


def test_turkish_cues_follow_their_marks(ep):
    e = {**ep, "scenes": [{"say": "One lap takes 225 days. One more.", "visual": "statement"}],
         "tr": {"title": "t", "description": "d", "voice": "0", "labels": {}, "say": ["Güneş'in çevresinde {bir|one} tur 225 gün. Bir {daha|one.2}."]}}
    t = turkish.episode(e)
    _, spans, words = tts.fake(t)
    s = scenes.Scene(t["scenes"][0], spans[0], words, 0, t)
    order = [w["word"] for w in words]
    at = lambda i: words[i]["start"]
    assert s.at("one") == at(order.index("bir")) and s.at("one", 1) == at(order.index("daha.")) and s.at("225") == at(order.index("225"))


def test_turkish_may_not_add_numbers(ep):
    e = json.loads(json.dumps(TURKISH[0]))
    e["tr"]["say"][0] += " Tam 99 kez."
    assert any("99" in p for p in turkish.problems(e))


def test_word_times_come_from_what_was_heard():
    ws = [{"word": w, "cues": [], "say": w} for w in ("Oka", "bak,", "şimdi.")]
    heard = [(c, i * .1) for i, c in enumerate("okaşimdi")]           # one word was not heard at all
    assert tts_tr.align(ws, heard, 1.0) > .8
    assert ws[0]["start"] == 0 and ws[0]["end"] <= ws[1]["start"] < ws[1]["end"] <= ws[2]["start"] < ws[2]["end"]


# ---------- the daily run ----------
NOW = datetime(2026, 12, 22, 11, 30, tzinfo=timezone.utc)


def test_slots_fill_in_order_and_survive_late_runs():
    a = youtube.next_slot(NOW, [])
    b = youtube.next_slot(NOW, [a.isoformat()])
    c = youtube.next_slot(NOW.replace(hour=22, minute=40), [a.isoformat()])
    assert (a.day, a.hour) == (22, 18) and (b.day, b.hour) == (22, 23) and (c.day, c.hour) == (23, 18)


def test_public_videos_wait_for_their_slot(ep, monkeypatch):
    monkeypatch.setattr(config, "YT_PRIVACY", "public")
    st = youtube.metadata(ep, youtube.next_slot(NOW, []))["status"]
    assert st["privacyStatus"] == "private" and st["publishAt"] == "2026-12-22T18:00:00Z"
    monkeypatch.setattr(config, "YT_PRIVACY", "private")
    assert "publishAt" not in youtube.metadata(ep, NOW)["status"]


@pytest.fixture
def desk(tmp_path, monkeypatch, ep):
    """A queue of three where only the second and third are approved, with every lock open and no network."""
    for k in ("queue", "done"):
        (tmp_path / k).mkdir()
    monkeypatch.setattr(config, "QUEUE_DIR", tmp_path / "queue")
    monkeypatch.setattr(config, "DONE_DIR", tmp_path / "done")
    monkeypatch.setattr(config, "UPLOAD_ENABLED", True)
    monkeypatch.setattr(config, "YT_PRIVACY", "public")
    for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        monkeypatch.setattr(config, k, "x")
    sent = []
    monkeypatch.setattr(main, "_verify", lambda e: True)
    monkeypatch.setattr(main, "make", lambda e: ("v.mp4", {**e, "credits": ["Photo: NASA"]}))
    monkeypatch.setattr(youtube, "connect", lambda: None)
    monkeypatch.setattr(youtube, "upload", lambda yt, v, e, at, cover: sent.append((e["id"], at, youtube.metadata(e, at))) or "abc")
    monkeypatch.setattr(episode, "problems", lambda *a: [])
    for n, ok in ((1, False), (2, True), (3, True)):
        e = {**ep, "id": f"{n:03d}-x", "number": n, "approved": ok}
        (tmp_path / "queue" / f"{n:03d}-x.json").write_text(json.dumps(e))
    return tmp_path, sent


def test_a_run_uploads_the_approved_ones_and_stops_at_its_limit(desk, monkeypatch):
    root, sent = desk
    monkeypatch.setattr(config, "UPLOAD_BATCH", 1)
    main.cmd_post()
    assert [s[0] for s in sent] == ["002-x"]
    monkeypatch.setattr(config, "UPLOAD_BATCH", 7)
    main.cmd_post()
    main.cmd_post()                                   # nothing approved is left
    assert [s[0] for s in sent] == ["002-x", "003-x"]
    assert sent[0][1] < sent[1][1]                    # two different slots
    assert "Photo: NASA" in sent[0][2]["snippet"]["description"]
    assert [p.name for p in (root / "queue").iterdir()] == ["001-x.json"]


def test_full_channel_keeps_the_rest_for_the_next_run(desk, monkeypatch):
    root, sent = desk
    ok = youtube.upload

    def upload(yt, v, e, at, cover):
        if sent:
            raise youtube.Full("limit")
        return ok(yt, v, e, at, cover)
    monkeypatch.setattr(youtube, "upload", upload)
    assert main.cmd_post() == 0
    assert [p.name for p in (root / "done").iterdir()] == ["002-x.json"]
    assert sorted(p.name for p in (root / "queue").iterdir()) == ["001-x.json", "003-x.json"]


@pytest.mark.parametrize("name,value", [("UPLOAD_ENABLED", False), ("YT_REFRESH_TOKEN", "")])
def test_closed_lock_is_quiet(desk, monkeypatch, tmp_path, name, value):
    monkeypatch.setattr(config, name, value)
    out = tmp_path / "out"
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    assert main.cmd_ready() == 0 and out.read_text() == "go=false\n"
    with pytest.raises(PermissionError):
        main.cmd_post()
    assert desk[1] == []


def test_ready_says_go(desk, monkeypatch, tmp_path):
    out = tmp_path / "out"
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    assert main.cmd_ready() == 0 and out.read_text() == "go=true\n"


class FakeYouTube:
    """Stands in for the API client and remembers what it was sent."""
    def __init__(self, cover_error=None):
        self.body, self.cover_error, self.covers = None, cover_error, 0

    def videos(self):
        return self

    def insert(self, part, body, media_body):
        self.body = body
        return self

    def next_chunk(self, num_retries=0):
        return None, {"id": "abc"}

    def thumbnails(self):
        return self

    def set(self, videoId, media_body):
        return self

    def execute(self, num_retries=0):
        self.covers += 1
        if self.cover_error:
            raise self.cover_error


@pytest.fixture
def clip(tmp_path):
    for n in ("final.mp4", "cover.jpg"):
        (tmp_path / n).write_bytes(b"x")
    return tmp_path / "final.mp4"


def test_trial_is_private_whatever_the_settings_say(ep, clip, monkeypatch, tmp_path):
    monkeypatch.setattr(config, "YT_PRIVACY", "public")
    monkeypatch.setattr(config, "UPLOAD_ENABLED", False)          # the daily lock stays shut
    yt, before = FakeYouTube(), sorted(config.QUEUE_DIR.iterdir())
    monkeypatch.setattr(youtube, "connect", lambda: yt)
    monkeypatch.setattr(main, "make", lambda e: (clip, e))
    main.cmd_try("001")
    assert yt.body["status"]["privacyStatus"] == "private" and "publishAt" not in yt.body["status"]
    assert yt.body["snippet"]["title"].startswith("TEST: ") and yt.covers == 1
    assert sorted(config.QUEUE_DIR.iterdir()) == before
    with pytest.raises(PermissionError):                          # a normal upload of the same episode is still refused
        youtube.upload(yt, clip, ep)
    assert "publishAt" not in youtube.metadata(ep, NOW, trial=True)["status"]


def test_refused_cover_never_fails_an_upload(ep, clip):
    yt = FakeYouTube(cover_error=RuntimeError("forbidden"))
    assert youtube.upload(yt, clip, ep, cover=clip.with_name("cover.jpg"), trial=True) == "abc"


def test_errors_say_what_to_do(monkeypatch):
    class E(Exception):
        content = b'{"error": {"message": "m", "errors": [{"reason": "accessNotConfigured"}]}}'
    assert "Enable" in youtube.explain(E("x"))
    assert "get_youtube_token.py" in youtube.explain(Exception("('invalid_grant: Bad Request')"))
    monkeypatch.setattr(config, "YT_REFRESH_TOKEN", "")
    with pytest.raises(SystemExit, match="YT_REFRESH_TOKEN"):
        youtube.connect()


def test_turkish_video_has_turkish_text(ep):
    s = youtube.metadata({**ep, "lang": "tr"})["snippet"]
    assert s["defaultAudioLanguage"] == "tr" and "Kaynaklar:" in s["description"] and "Sources" not in s["description"]


def token_script():
    import importlib.util
    spec = importlib.util.spec_from_file_location("tok", config.ROOT / "scripts" / "get_youtube_token.py")
    tok = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tok)
    return tok


def test_token_script_hides_the_values(monkeypatch, capsys):
    tok, calls = token_script(), []

    def run(cmd, input=None, capture_output=False):
        calls.append((cmd, input))
        return type("R", (), {"returncode": 0, "stderr": b""})()
    monkeypatch.setattr(tok.subprocess, "run", run)
    assert tok.save_to_github("gh", {"YT_CLIENT_ID": "s3cret"})
    assert calls == [(["gh", "secret", "set", "YT_CLIENT_ID", "--repo", tok.REPO], b"s3cret")]
    assert "s3cret" not in capsys.readouterr().out


def test_token_script_explains_wrong_files(tmp_path):
    tok = token_script()
    f = tmp_path / "client_secret_1.json"
    assert "bulunamadı" in tok.check(None)
    for body, word in (("{", "okunamadı"), ('{"web": {}}', "Desktop app"), ('{"x": 1}', "OAuth"), ('{"installed": {}}', None)):
        f.write_text(body)
        assert (word in tok.check(f)) if word else tok.check(f) is None
    assert tok.find(["x", f'"{f}"']) == f


# ---------- Instagram ----------
class Meta:
    """Stands in for Meta's and GitHub's servers and remembers every request."""
    def __init__(self, states=("IN_PROGRESS", "FINISHED"), feed=(), publish=200):
        self.states, self.feed, self.publish, self.log = list(states), list(feed), publish, []

    def request(self, method, url, **k):
        self.log.append((method, url, k))
        path, status, body = url.split("/", 4)[-1], 200, {}
        if "api.github.com" in url:
            status, body = 201, {"id": 7}
        elif "uploads.github.com" in url:
            status, body = 201, {"browser_download_url": "https://github.com/x/video.mp4"}
        elif path == "me":
            body = {"user_id": "42", "username": config.IG_ACCOUNT}
        elif path == "42/media" and method == "GET":
            body = {"data": [{"id": "old", "caption": c} for c in self.feed]}
        elif path == "42/media":
            body = {"id": "box"}
        elif path == "box":
            body = {"status_code": self.states.pop(0), "status": "why"}
        elif path == "42/media_publish":
            status, body = self.publish, {"id": "reel"} if self.publish == 200 else {"error": {"code": 190, "message": "expired"}}
        r = type("R", (), {"status_code": status, "json": lambda s: body, "raise_for_status": lambda s: None})
        return r()

    def did(self, end):
        return [k for m, u, k in self.log if m == "POST" and u.endswith(end)]


@pytest.fixture
def reel(desk, clip, monkeypatch, ep):
    """The desk after YouTube: one public video in releases/, one that waits for its slot."""
    root = desk[0]
    (root / "releases").mkdir()
    monkeypatch.setattr(release, "DIR", root / "releases")
    for f in (root / "queue").iterdir():
        f.unlink()
    for n, at in ((1, "2026-12-01T18:00:00+00:00"), (2, "2099-01-01T18:00:00+00:00")):
        e = {**ep, "id": f"{n:03d}-x", "number": n, "youtube_id": "y", "publish_at": at}
        e.pop("instagram_id", None)
        (root / "releases" / f"{n:03d}-x.json").write_text(json.dumps(e))
    clip.with_name("timing.json").write_text(json.dumps({"spans": [[0, 4.2], [4.2, 9]]}))
    monkeypatch.setattr(release, "film", lambda e: (clip, e))
    monkeypatch.setattr(instagram, "suited", lambda v: v)
    monkeypatch.setattr(instagram.time, "sleep", lambda s: None)
    monkeypatch.setattr(config, "INSTAGRAM_ENABLED", True)
    monkeypatch.setattr(config, "IG_ACCESS_TOKEN", "sekret")
    for k, v in {"GITHUB_REPOSITORY": "a/b", "GITHUB_RUN_ID": "5", "GITHUB_TOKEN": "t"}.items():
        monkeypatch.setenv(k, v)

    def server(**k):
        m = Meta(**k)
        monkeypatch.setattr(instagram.requests, "request", m.request)
        monkeypatch.setattr(instagram.requests, "post", lambda u, **x: m.request("POST", u, **x))
        monkeypatch.setattr(instagram.requests, "delete", lambda u, **x: m.request("DELETE", u, **x))
        return m
    return root, server


def test_reel_is_published_once_and_only_after_youtube(reel):
    root, server = reel
    m = server()
    main.cmd_ig()
    sent = m.did("42/media")[0]["data"]
    assert sent["media_type"] == "REELS" and sent["is_ai_generated"] == "true" and sent["thumb_offset"] == 4150
    assert len(m.did("media_publish")) == 1 and json.loads((root / "releases" / "001-x.json").read_text())["instagram_id"] == "reel"
    assert [u for k, u, _ in m.log if k == "DELETE"]                          # the temporary file is gone
    assert not any("sekret" in u or "sekret" in str(k.get("params")) for _, u, k in m.log)
    main.cmd_ig()                                                             # the second one is not public yet
    assert len(m.did("media_publish")) == 1


def test_reel_that_is_already_up_is_only_noted(reel, ep):
    root, server = reel
    m = server(feed=[ep["title"] + "\n\ntext"])
    main.cmd_ig()
    assert not m.did("media_publish") and json.loads((root / "releases" / "001-x.json").read_text())["instagram_id"] == "old"


def test_instagram_trial_publishes_nothing(reel, monkeypatch):
    root, server = reel
    monkeypatch.setattr(config, "INSTAGRAM_ENABLED", False)
    m = server()
    assert main.cmd_ig_try() == 0
    assert m.did("42/media") and not m.did("media_publish")
    assert "instagram_id" not in json.loads((root / "releases" / "001-x.json").read_text())


@pytest.mark.parametrize("trouble,words", [({"states": ["ERROR"]}, "işleyemedi"), ({"publish": 400}, "geçersiz")])
def test_instagram_trouble_leaves_the_episode_for_later(reel, trouble, words):
    root, server = reel
    m = server(**trouble)
    with pytest.raises(SystemExit, match=words):
        main.cmd_ig()
    assert "instagram_id" not in json.loads((root / "releases" / "001-x.json").read_text())
    assert [u for k, u, _ in m.log if k == "DELETE"]


@pytest.mark.parametrize("name,value", [("INSTAGRAM_ENABLED", False), ("IG_ACCESS_TOKEN", "")])
def test_closed_instagram_is_quiet(reel, monkeypatch, tmp_path, name, value):
    root, server = reel
    m = server()
    monkeypatch.setattr(config, name, value)
    monkeypatch.setenv("GITHUB_OUTPUT", str(tmp_path / "o"))
    assert main.cmd_ig_ready() == 0 and (tmp_path / "o").read_text() == "go=false\n"
    with pytest.raises(PermissionError):
        main.cmd_ig()
    assert m.log == []


def test_captions_for_instagram():
    for e in queue():
        c = instagram.caption(e)
        assert c.startswith(e["title"]) and len(c) <= 2200 and "http" not in c and c.count("#") <= 5 and "synthetic" in c
