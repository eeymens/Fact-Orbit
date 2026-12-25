from datetime import datetime, timedelta, timezone

import pytest

from src import config, instagram, release, youtube

ALL = [r for _, r in release.every()]


def test_every_release_is_complete_and_has_its_own_day():
    days = [r["publish_at"] for r in ALL]
    assert len(set(days)) == len(days)
    for r in ALL:
        assert len(r["title"]) <= 100 and len(r["description"]) < 4900 and len(r["caption"]) <= 2200
        assert "Sources:" in r["description"] and "synthetic" in r["description"] and "synthetic" in r["caption"]
        assert r["caption"].split("\n")[0] == r["title"]                  # already_up() finds a posted Reel by this line
        assert r["caption"].count("#") <= 5
        assert instagram.caption(r) == r["caption"]
        assert release.body(r)["status"]["privacyStatus"] == "private"


def test_only_approved_ones_in_time_are_uploaded(monkeypatch):
    a, b, c, d = [dict(r) for r in ALL[:4]]
    now = datetime.fromisoformat(a["publish_at"]) + timedelta(hours=1)
    a["approved"] = b["approved"] = d["approved"] = True
    c["approved"] = False
    d["youtube_id"] = "x"
    monkeypatch.setattr(release, "every", lambda: [(None, r) for r in (a, b, c, d)])
    assert release.waiting(now) == [b]


def test_an_unapproved_release_never_reaches_youtube(monkeypatch, tmp_path):
    monkeypatch.setattr(config, "UPLOAD_ENABLED", True)
    with pytest.raises(PermissionError, match="not approved"):
        youtube.upload(None, tmp_path / "x.mp4", {**ALL[0], "approved": False}, body=release.body(ALL[0]))


def test_instagram_takes_only_public_releases(monkeypatch):
    r = {**ALL[0], "youtube_id": "x"}
    at = datetime.fromisoformat(r["publish_at"])
    assert instagram.due([r], at + timedelta(minutes=1)) == r
    assert instagram.due([r], at - timedelta(minutes=1)) is None
    assert instagram.due([{**r, "instagram_id": "y"}], datetime.now(timezone.utc) + timedelta(days=99)) is None
