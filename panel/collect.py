"""Numbers for the private Sunday panel. Reads only: it uploads, publishes and schedules nothing.

  python -m panel.collect OUT.json [PREVIOUS.json]

YouTube: the key here may only upload, so if the API refuses to read, the public video page is read instead.
Instagram: likes, comments and followers; views need a permission the key does not have, they stay empty.
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

from src import config

ROOT = Path(__file__).resolve().parent.parent
NOW = datetime.now(timezone.utc)


def safe(e):
    """A short reason that never carries a key: long token-like runs are cut out."""
    return re.sub(r"[A-Za-z0-9_\-\.]{32,}", "…", str(e))[:160]


def plan():
    rows = []
    for p in sorted((ROOT / "releases").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        rows.append({"n": p.stem.split("-")[0], "title": d.get("title"), "publish_at": d.get("publish_at"),
                     "approved": bool(d.get("approved")), "youtube_id": d.get("youtube_id"), "instagram_id": d.get("instagram_id")})
    return rows


def out_now(rows):
    return [r for r in rows if r["youtube_id"] and r["publish_at"] and datetime.fromisoformat(r["publish_at"]) <= NOW]


def num(s):
    s = (s or "").replace(",", "").strip()
    return int(s) if s.isdigit() else None


HEAD = {"Accept-Language": "en-US,en;q=0.9", "User-Agent": "Mozilla/5.0"}
COOKIE = {"CONSENT": "YES+1", "SOCS": "CAI"}
SUBS = re.compile(r'"((?:\d[\d.,]*[KMB]?|No)) subscribers?"')


def from_page(vid):
    """The public watch page, the way a visitor sees it."""
    r = requests.get(f"https://www.youtube.com/watch?v={vid}", timeout=30, headers=HEAD, cookies=COOKIE)
    h = r.text
    m = re.search(r'"viewCount":"(\d+)"', h) or re.search(r'"(\d[\d,]*) views"', h)
    if not m:                                        # the Shorts page is built a little differently
        h += requests.get(f"https://www.youtube.com/shorts/{vid}", timeout=30, headers=HEAD, cookies=COOKIE).text
        m = re.search(r'"viewCount":"(\d+)"', h) or re.search(r'"(\d[\d,]*) views"', h)
    likes = re.search(r"along with ([\d,]+) other (?:people|person)", h)
    subs = SUBS.search(h)
    if not subs and (ch := re.search(r'"channelId":"(UC[\w-]{22})"', h)):
        subs = SUBS.search(requests.get(f"https://www.youtube.com/channel/{ch.group(1)}", timeout=30, headers=HEAD, cookies=COOKIE).text)
    return {"views": num(m.group(1)) if m else None, "likes": num(likes.group(1)) if likes else None}, (subs.group(1) if subs else None)


def youtube(rows):
    vids = out_now(rows)
    res = {"ok": False, "source": None, "subscribers": None, "subscribers_text": None, "videos": [], "note": None}
    stats = {}
    try:
        from src.youtube import connect
        yt = connect()
        if vids:
            for v in yt.videos().list(part="statistics", id=",".join(r["youtube_id"] for r in vids)).execute().get("items", []):
                s = v.get("statistics", {})
                stats[v["id"]] = {"views": int(s.get("viewCount", 0)), "likes": int(s["likeCount"]) if "likeCount" in s else None,
                                  "comments": int(s["commentCount"]) if "commentCount" in s else None}
        try:
            for c in yt.channels().list(part="statistics", mine=True).execute().get("items", []):
                res["subscribers"] = int(c["statistics"].get("subscriberCount", 0))
        except Exception:
            pass
        res["source"] = "api"
    except BaseException as e:                       # SystemExit too: a refusal here must not end the run
        res["note"] = "API okumaya izin vermedi, herkese açık sayfa okundu: " + safe(e)
        res["source"] = "page"
        for r in vids:
            try:
                s, subs = from_page(r["youtube_id"])
                stats[r["youtube_id"]] = s
                res["subscribers_text"] = res["subscribers_text"] or subs
            except Exception as e2:
                res["note"] += " / sayfa okunamadı: " + safe(e2)
    for r in vids:
        res["videos"].append({"id": r["youtube_id"], "title": r["title"], "publish_at": r["publish_at"], **stats.get(r["youtube_id"], {})})
    res["ok"] = any(v.get("views") is not None for v in res["videos"]) or not vids
    return res


def instagram():
    res = {"ok": False, "account": None, "followers": None, "posts": [], "note": None}
    if not config.IG_ACCESS_TOKEN:
        res["note"] = "Instagram anahtarı yok."
        return res
    try:
        from src import instagram as ig
        me, name = ig.account()
        res["account"] = name
        try:
            res["followers"] = ig.call("GET", me, fields="followers_count").get("followers_count")
        except BaseException as e:
            res["note"] = "Takipçi sayısı okunamadı: " + safe(e)
        _, rows = ig.numbers()
        res["posts"] = [{"title": r.get("title"), "likes": r.get("like_count"), "comments": r.get("comments_count"),
                         "views": r.get("views"), "at": r.get("timestamp"), "link": r.get("permalink")} for r in rows]
        if res["posts"] and all(p["views"] is None for p in res["posts"]):
            res["note"] = ((res["note"] + " ") if res["note"] else "") + "İzlenme bu anahtarla okunamıyor (istatistik izni yok)."
        res["ok"] = True
    except BaseException as e:
        res["note"] = "Instagram okunamadı: " + safe(e)
    return res


def history(prev, yt, ig):
    old = []
    if prev and Path(prev).exists():
        try:
            old = json.loads(Path(prev).read_text(encoding="utf-8")).get("history", [])
        except ValueError:
            old = []
    point = {"t": NOW.isoformat(timespec="minutes"), "yt_views": sum(v.get("views") or 0 for v in yt["videos"]) if yt["ok"] else None,
             "subs": yt["subscribers"], "ig_followers": ig["followers"], "ig_likes": sum(p["likes"] or 0 for p in ig["posts"]) if ig["ok"] else None}
    return (old + [point])[-120:]


def keep_last(prev, yt):
    """A page that came back without a number keeps the last one read, marked as older."""
    try:
        last = json.loads(Path(prev).read_text(encoding="utf-8"))["youtube"]
        old = {v["id"]: v for v in last["videos"]}
    except (TypeError, ValueError, KeyError, OSError):
        return
    yt["subscribers_text"] = yt["subscribers_text"] or last.get("subscribers_text")
    for v in yt["videos"]:
        for k in ("views", "likes"):
            if v.get(k) is None and old.get(v["id"], {}).get(k) is not None:
                v[k], v["older"] = old[v["id"]][k], True
    yt["ok"] = yt["ok"] or any(v.get("views") is not None for v in yt["videos"])


def main(out, prev=None):
    rows = plan()
    yt, ig = youtube(rows), instagram()
    keep_last(prev, yt)
    data = {"channel": config.CHANNEL_NAME, "read_at": NOW.isoformat(timespec="seconds"), "youtube": yt, "instagram": ig,
            "plan": rows, "history": history(prev, yt, ig)}
    Path(out).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("YouTube:", yt["source"], len(yt["videos"]), "video,", "Instagram:", ig["ok"], len(ig["posts"]), "paylaşım")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
