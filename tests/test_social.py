"""Keeping the Instagram key alive, and the folder for TikTok Studio. Needs no drawing libraries."""
from datetime import date, datetime, timedelta, timezone

import pytest

from src import config, episode, instagram, tiktok

NOW = datetime(2027, 1, 10, 12, tzinfo=timezone.utc)


@pytest.fixture
def meta(monkeypatch, tmp_path):
    """Stands in for Meta. answers is what the renewal address says next."""
    monkeypatch.setattr(config, "IG_KEY_FILE", tmp_path / "state" / "key.json")
    monkeypatch.setattr(config, "IG_ACCESS_TOKEN", "first-key")
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    m = type("M", (), {"answers": [], "asked": [], "used": [], "alive": True})()

    def reply(status, body):
        return type("R", (), {"status_code": status, "json": lambda s: body})()

    def get(url, params, timeout):
        assert url == instagram.RENEW and params["grant_type"] == "ig_refresh_token"
        m.asked.append(params["access_token"])
        a = m.answers.pop(0)
        if isinstance(a, Exception):
            raise a
        return reply(200, {"access_token": a, "expires_in": 5184000}) if a else reply(400, {"error": {"code": 100, "message": "too young"}})

    def request(method, url, headers, **k):
        m.used.append(headers["Authorization"])
        return reply(200, {"user_id": "1", "username": config.IG_ACCOUNT}) if m.alive else reply(400, {"error": {"code": 190, "message": "expired"}})
    monkeypatch.setattr(instagram.requests, "get", get)
    monkeypatch.setattr(instagram.requests, "request", request)
    return m


def test_key_is_renewed_weekly_and_used(meta):
    meta.answers = ["second-key", "third-key"]
    instagram.renew(NOW)
    assert instagram.token() == "second-key"
    instagram.renew(NOW + timedelta(days=6))
    assert meta.asked == ["first-key"]                                   # still fresh
    instagram.renew(NOW + timedelta(days=8))
    assert meta.asked == ["first-key", "second-key"]
    instagram.account()
    assert meta.used == ["Bearer third-key"]


def test_key_file_shows_no_key(meta):
    meta.answers = ["second-key"]
    line = instagram.renew(NOW)
    assert "key" not in line and "second-key" not in config.IG_KEY_FILE.read_text() and "first-key" not in config.IG_KEY_FILE.read_text()


def test_new_secret_replaces_the_stored_key(meta, monkeypatch):
    meta.answers = ["second-key", "fresh-second"]
    instagram.renew(NOW)
    monkeypatch.setattr(config, "IG_ACCESS_TOKEN", "fresh-key")
    assert instagram.token() == "fresh-key"
    instagram.renew(NOW + timedelta(days=1))
    assert meta.asked[-1] == "fresh-key" and instagram.token() == "fresh-second"


def test_first_day_is_not_an_error(meta):
    meta.answers = [None, "second-key"]
    assert "yarın" in instagram.renew(NOW) and instagram.token() == "first-key"
    instagram.renew(NOW + timedelta(hours=5))
    assert len(meta.asked) == 1                                          # not again the same day
    instagram.renew(NOW + timedelta(days=1))
    assert instagram.token() == "second-key"


def test_dead_key_is_said_at_once(meta):
    meta.answers, meta.alive = [None], False
    with pytest.raises(SystemExit, match="geçersiz"):
        instagram.renew(NOW)
    assert not config.IG_KEY_FILE.exists()


def test_failed_renewal_turns_red_only_near_the_end(meta):
    secret = "https://graph.instagram.com/refresh_access_token?access_token=second-key"
    meta.answers = ["second-key", instagram.requests.ConnectionError(secret), instagram.requests.ConnectionError(secret)]
    instagram.renew(NOW)
    assert "second-key" not in instagram.renew(NOW + timedelta(days=10)) and instagram.token() == "second-key"
    with pytest.raises(SystemExit) as e:
        instagram.renew(NOW + timedelta(days=45))
    assert "second-key" not in str(e.value) and "README" in str(e.value)


def test_no_secret_is_quiet(meta, monkeypatch):
    monkeypatch.setattr(config, "IG_ACCESS_TOKEN", "")
    assert "henüz yok" in instagram.renew(NOW) and meta.asked == []


@pytest.fixture
def unified(monkeypatch, tmp_path):
    """Meta's new kind of key: another host, a list of accounts, usually no end date."""
    monkeypatch.setattr(config, "IG_KEY_FILE", tmp_path / "key.json")
    monkeypatch.setattr(config, "IG_ACCESS_TOKEN", "EAsecret")
    u = type("U", (), {"names": ["deadgodsclub", config.IG_ACCOUNT], "info": {"token_type": "bearer"}, "down": None})()

    def reply(body):
        return type("R", (), {"status_code": 200, "json": lambda s: body})()

    def request(method, url, headers, **k):
        assert url.startswith("https://graph.facebook.com/v") and headers["Authorization"] == "Bearer EAsecret"
        return reply({"id": "app"} if url.endswith("/app") else {"data": [{"id": n + "-id", "username": n} for n in u.names]})

    def get(url, params, timeout):
        assert url == "https://graph.facebook.com/oauth/access_token_info"
        if u.down:
            raise u.down
        return reply(u.info)
    monkeypatch.setattr(instagram.requests, "request", request)
    monkeypatch.setattr(instagram.requests, "get", get)
    return u


def test_unified_key_finds_the_channels_own_account(unified):
    assert instagram.account() == (config.IG_ACCOUNT + "-id", config.IG_ACCOUNT)
    unified.names = ["deadgodsclub"]
    with pytest.raises(SystemExit, match="deadgodsclub"):
        instagram.account()


def test_unified_key_needs_no_renewal(unified):
    assert "Bitiş tarihi yok" in instagram.renew(NOW) and not config.IG_KEY_FILE.exists()
    unified.info = {"expires_in": 40 * 86400}
    assert "40 gün" in instagram.renew(NOW)


def test_unified_key_near_its_end_turns_red_and_stays_secret(unified):
    unified.info = {"expires_in": 5 * 86400}
    with pytest.raises(SystemExit, match="5 gün"):
        instagram.renew(NOW)
    unified.down = instagram.requests.ConnectionError("https://x?access_token=EAsecret")
    with pytest.raises(SystemExit) as e:
        instagram.renew(NOW)
    assert "EAsecret" not in str(e.value)


def test_tiktok_names_are_captions_and_valid_files():
    names = [tiktok.name(e) for e in episode.everything()]
    assert len(set(names)) == len(names)
    for n in names:
        assert not set(n) & set('<>:"/\\|?*') and 1 <= n.count("#") <= 5 and len(n.encode()) < 240


def test_tiktok_folder(tmp_path):
    for f in ("2-simsek.mp4", "10-muz.mp4", "003-x.mp4", "2-simsek-turkce.mp4", "note.mp4"):
        (tmp_path / f).write_text(f)
    eps = episode.everything()
    assert tiktok.pack(tmp_path, eps, date(2027, 1, 5), tmp_path / "out") == 3
    by = {e["number"]: tiktok.name(e) for e in eps}
    assert (tmp_path / "out" / f"{by[10]}.mp4").read_text() == "10-muz.mp4"
    plan = (tmp_path / "out" / "plan.txt").read_text().splitlines()[2:]
    assert [p[:16] for p in plan] == ["05.01.2027 21:00", "05.01.2027 23:00", "06.01.2027 21:00"] and plan[0].endswith(by[2])
    (tmp_path / "02-again.mp4").write_text("x")
    with pytest.raises(SystemExit, match="birden fazla"):
        tiktok.pack(tmp_path, eps, date(2027, 1, 5), tmp_path / "out2")
