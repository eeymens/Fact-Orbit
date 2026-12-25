"""The cut-paper series: finished films with a fixed day and the exact words their owner approved.

releases/*.json holds one video each. Nothing goes up unless its own file says "approved": true. The films sit on the
branch paper-films as 016.mp4 and so on.
"""
import json
import shutil
import subprocess
from datetime import datetime, timedelta

from . import config, youtube

DIR = config.ROOT / "releases"


def every():
    """[(path, release)] in publishing order."""
    return sorted(((p, json.loads(p.read_text(encoding="utf-8"))) for p in DIR.glob("*.json")), key=lambda x: x[1]["publish_at"])


def save(r):
    path = next(p for p, x in every() if x["id"] == r["id"])
    path.write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def waiting(now):
    """Approved, not up yet, and its hour is still at least 45 minutes away: a late one waits for a new day from the owner."""
    return [r for _, r in every() if r.get("approved") is True and not r.get("youtube_id")
            and datetime.fromisoformat(r["publish_at"]) >= now + timedelta(minutes=45)]


def ready(now):
    if not config.UPLOAD_ENABLED or youtube.missing_keys():
        return False, "Nothing to do: uploads are off or a key is missing."
    w = waiting(now)
    return bool(w), f"{len(w)} approved video(s) to upload." if w else "Nothing to do: no approved video is waiting."


def film(r):
    """(video, release) with the cover moment beside the video."""
    src = config.FILM_DIR / f"{r['film']}.mp4"
    if not src.is_file():
        raise SystemExit(f"{src.name} is not here. Take it from the branch paper-films.")
    work = config.WORK_DIR / "release" / r["film"]
    work.mkdir(parents=True, exist_ok=True)
    out = work / "final.mp4"
    shutil.copy(src, out)
    at = r.get("cover_at", 2.0)
    (work / "timing.json").write_text(json.dumps({"spans": [[0, at + .05]]}))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(at), "-i", out, "-frames:v", "1", "-q:v", "2", work / "cover.jpg"], check=True)
    return out, r


def body(r):
    when = datetime.fromisoformat(r["publish_at"]).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {"snippet": {"title": r["title"], "description": r["description"], "tags": r["tags"], "categoryId": config.YT_CATEGORY,
                        "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "status": {"privacyStatus": "private", "publishAt": when, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}


def run(now):
    """Uploads what is approved. Each video stays private until YouTube opens it at its own hour."""
    yt = youtube.connect()
    for r in waiting(now):
        video, _ = film(r)
        try:
            r["youtube_id"] = youtube.upload(yt, video, r, cover=video.with_name("cover.jpg"), body=body(r))
        except youtube.Full as e:
            print(e)
            break
        save(r)
        print(f"{r['id']}: uploaded, opens {r['publish_at']}")
    return 0
