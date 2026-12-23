"""Publishes a Reel with Meta's own API (Instagram API with Instagram Login), for the owner's own account.

A video goes to Instagram only after it is public on YouTube. Meta fetches the file from a public address, so it sits
in a temporary GitHub release for those minutes. Nothing here can touch the YouTube run.
"""
import json
import os
import subprocess
import time
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

import requests

from . import config

API = "https://graph.instagram.com/v27.0"
HELP = {
    190: "Instagram anahtarının süresi dolmuş ya da geçersiz (60 gün sürer). README'deki 'Instagram'ı bağlamak' bölümünün 4. adımıyla yenisini üret, IG_ACCESS_TOKEN'ı güncelle.",
    10: "Uygulamanın paylaşım izni yok. README'deki 'Instagram'ı bağlamak' adımlarını kontrol et.",
    200: "Uygulamanın paylaşım izni yok. README'deki 'Instagram'ı bağlamak' adımlarını kontrol et.",
    9: "Instagram bugünkü paylaşım sınırına ulaştı, sonraki çalışmada yeniden denenir.",
    9004: "Instagram videoyu geçici adresten alamadı.",
}


def guard():
    """Its own lock, apart from YouTube's."""
    if not config.INSTAGRAM_ENABLED:
        raise PermissionError("Instagram is off (INSTAGRAM_ENABLED is not 'yes')")
    if not config.IG_ACCESS_TOKEN:
        raise PermissionError("missing secret: IG_ACCESS_TOKEN")


def due(episodes, now):
    """The oldest episode that is already public on YouTube and not yet on Instagram."""
    ok = [e for e in episodes if e.get("youtube_id") and not e.get("instagram_id") and e.get("publish_at")
          and datetime.fromisoformat(e["publish_at"]) <= now]
    return min(ok, key=lambda e: e["publish_at"], default=None)


def caption(ep):
    """Links do not work in captions, so sources are named and the links stay on YouTube."""
    who = ", ".join(dict.fromkeys(c["publisher"] for c in ep["claims"]))
    tags = list(dict.fromkeys(ep["tags"] + config.THEME_TAGS[ep["theme"]] + ["science"]))[:5]         # Instagram's limit
    credits = "".join(f"\n{c}" for c in ep.get("credits", []))
    return (f"{ep['title']}\n\n{ep['description']}\n\n{ep['scenes'][-1]['say']}\n\nSources: {who}. Animated from scratch, the voice is "
            f"synthetic.{credits}\n\n" + " ".join("#" + t.replace(" ", "") for t in tags))[:2200]


def call(method, path, **params):
    """One request. The token travels in a header, so it can never end up in a logged address."""
    r = requests.request(method, f"{API}/{path}", timeout=60, headers={"Authorization": f"Bearer {config.IG_ACCESS_TOKEN}"},
                         **({"params": params} if method == "GET" else {"data": params}))
    try:
        body = r.json()
    except ValueError:
        body = {}
    if r.status_code != 200 or "error" in body:
        e = body.get("error", {})
        raise SystemExit(f"HATA: {HELP.get(e.get('code'), 'Instagram isteği kabul etmedi.')} (Meta: {r.status_code} {str(e.get('message', ''))[:300]})")
    return body


def suited(video):
    """The same picture with the audio settings Instagram asks for."""
    out = Path(video).with_name("instagram.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
                    "-af", "adelay=67:all=1",          # without an edit list the picture starts two frames later
                    "-use_editlist", "0", "-movflags", "+faststart", str(out)], check=True)
    return out


@contextmanager
def public_address(video):
    """Puts the file in a temporary GitHub release and removes it again, whatever happens."""
    repo, tag = os.environ["GITHUB_REPOSITORY"], f"temp-{os.environ['GITHUB_RUN_ID']}-{os.environ.get('GITHUB_RUN_ATTEMPT', '1')}"
    head = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"}
    base = f"https://api.github.com/repos/{repo}"
    r = requests.post(f"{base}/releases", headers=head, timeout=60,
                      json={"tag_name": tag, "name": "Temporary file", "prerelease": True, "body": "Deleted within minutes."})
    r.raise_for_status()
    rel = r.json()["id"]
    try:
        with open(video, "rb") as f:
            up = requests.post(f"https://uploads.github.com/repos/{repo}/releases/{rel}/assets", params={"name": "video.mp4"},
                               headers={**head, "Content-Type": "video/mp4"}, data=f, timeout=600)
        up.raise_for_status()
        yield up.json()["browser_download_url"]
    finally:
        for path in (f"releases/{rel}", f"git/refs/tags/{tag}"):
            requests.delete(f"{base}/{path}", headers=head, timeout=60)


def prepare(me, url, ep, thumb):
    """Hands the video to Instagram and waits until it is ready. Nobody can see it until publish()."""
    box = call("POST", f"{me}/media", media_type="REELS", video_url=url, caption=caption(ep), share_to_feed="true",
               thumb_offset=int(thumb * 1000), is_ai_generated="true")["id"]
    for _ in range(60):
        st = call("GET", box, fields="status_code,status")
        if st["status_code"] == "FINISHED":
            return box
        if st["status_code"] in ("ERROR", "EXPIRED"):
            raise SystemExit(f"HATA: Instagram videoyu işleyemedi. (Meta: {st.get('status', '')[:300]})")
        time.sleep(10)
    raise SystemExit("HATA: Instagram videoyu 10 dakikada işlemedi. Sonraki çalışmada yeniden denenir.")


def account():
    a = call("GET", "me", fields="user_id,username,account_type")
    return a["user_id"], a["username"]


def already_up(me, ep):
    """A run that published but could not save it must not publish twice."""
    for m in call("GET", f"{me}/media", fields="id,caption", limit=25).get("data", []):
        if (m.get("caption") or "").split("\n")[0] == ep["title"]:
            return m["id"]
    return None


def cover_time(video):
    """The hook at its fullest, the same moment as the YouTube cover."""
    a, b = json.loads(Path(video).with_name("timing.json").read_text())["spans"][0]
    return b - .05


def send(video, ep, trial=False):
    """Returns (account name, media id). A trial stops right before publishing."""
    me, name = account()
    if not trial and (old := already_up(me, ep)):
        return name, old
    with public_address(suited(video)) as url:
        box = prepare(me, url, ep, cover_time(video))
    return name, None if trial else call("POST", f"{me}/media_publish", creation_id=box)["id"]
