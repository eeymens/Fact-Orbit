from datetime import datetime, timedelta, timezone

import pytest

from src import config, instagram, release, youtube

PAST = ("youtube_id", "instagram_id", "instagram_at")                          # the real ones go up one by one, the rules must not notice
ALL = [{k: v for k, v in r.items() if k not in PAST} for _, r in release.every()]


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


def test_a_run_that_starts_early_waits_for_the_days_video():
    r = {**ALL[0], "youtube_id": "x"}
    at = datetime.fromisoformat(r["publish_at"])
    wait = lambda **ago: instagram.seconds_to_wait([r], at - timedelta(**ago))
    assert wait(hours=1) == 105 * 60 + 5
    assert wait(minutes=-10) == 35 * 60 + 5                              # public, but not yet 45 minutes
    assert wait(minutes=-50) == 0                                        # due now
    assert wait(hours=9) == 0                                            # too far for this run
    assert instagram.seconds_to_wait([{**r, "instagram_id": "y"}], at - timedelta(hours=1)) == 0


def test_numbers_reads_and_never_posts(monkeypatch):
    seen = []

    def call(method, path, **_):
        seen.append(method)
        if path.endswith("/insights"):
            raise SystemExit("no permission")
        return {"data": [{"id": "1", "caption": "Title\nmore", "permalink": "p", "timestamp": "t", "like_count": 2, "comments_count": 0}]}
    monkeypatch.setattr(instagram, "account", lambda: ("me", "desk.lampsun"))
    monkeypatch.setattr(instagram, "call", call)
    name, rows = instagram.numbers()
    assert (rows[0]["title"], rows[0]["like_count"], rows[0]["views"]) == ("Title", 2, None) and set(seen) == {"GET"}
