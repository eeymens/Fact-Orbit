"""Publishes a Reel with Meta's own API, for the owner's own account.

Meta hands out two kinds of key. Its new apps use Unified Login: the key starts with EA, works on graph.facebook.com and has no
end date. Older apps use Instagram Login: that key works on graph.instagram.com and lives 60 days. Both are understood here.

A video goes to Instagram only after it is public on YouTube. Meta fetches the file from a public address, so it sits
in a temporary GitHub release for those minutes. Nothing here can touch the YouTube run.
"""
import base64
import hashlib
import json
import os
import subprocess
import time
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from . import config

UNIFIED, DIRECT = "https://graph.facebook.com", "https://graph.instagram.com"
VERSION = "v27.0"
RENEW = f"{DIRECT}/refresh_access_token"
LIFE, EVERY, ALARM = timedelta(days=60), timedelta(days=7), timedelta(days=21)     # a key's life, renewal rhythm, days left that turn a failed renewal red
HELP = {
    190: "Instagram anahtarının süresi dolmuş ya da geçersiz. README'deki 'Instagram'ı bağlamak' bölümünün 4. ve 5. adımıyla yenisini üret.",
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


def seconds_to_wait(episodes, now, most=5 * 3600):
    """GitHub starts scheduled runs hours late, so the run starts early and sleeps until 45 minutes after the next video goes public.
    0 when a video is already due, when none is near, or when it is too far for this run."""
    if due(episodes, now - timedelta(minutes=45)):
        return 0
    left = [(datetime.fromisoformat(e["publish_at"]) + timedelta(minutes=45) - now).total_seconds() for e in episodes
            if e.get("youtube_id") and not e.get("instagram_id") and e.get("publish_at")]
    left = [s for s in left if 0 < s <= most]
    return int(min(left, default=0)) + 5 if left else 0


def caption(ep):
    """Links do not work in captions, so sources are named and the links stay on YouTube."""
    if ep.get("caption"):                     # a release brings the exact text its owner approved
        return ep["caption"]
    who = ", ".join(dict.fromkeys(c["publisher"] for c in ep["claims"]))
    tags = list(dict.fromkeys(ep["tags"] + config.THEME_TAGS[ep["theme"]] + ["science"]))[:5]         # Instagram's limit
    credits = "".join(f"\n{c}" for c in ep.get("credits", []))
    return (f"{ep['title']}\n\n{ep['description']}\n\n{ep['scenes'][-1]['say']}\n\nSources: {who}. Animated from scratch, the voice is "
            f"synthetic.{credits}\n\n" + " ".join("#" + t.replace(" ", "") for t in tags))[:2200]


def _box():
    """Only someone who already has the secret IG_ACCESS_TOKEN can open what this closes."""
    from cryptography.fernet import Fernet
    return Fernet(base64.urlsafe_b64encode(hashlib.sha256(b"instagram key file\n" + config.IG_ACCESS_TOKEN.encode()).digest()))


def _stored():
    """The renewed key, or None. A new secret cannot open the old file, so it simply takes over."""
    from cryptography.fernet import InvalidToken
    if not config.IG_KEY_FILE.exists():
        return None
    d = json.loads(config.IG_KEY_FILE.read_text())
    try:
        key = _box().decrypt(d["key"].encode()).decode()
    except InvalidToken:
        return None
    return {"key": key, "got": datetime.fromisoformat(d["got"]), "until": datetime.fromisoformat(d["until"])}


def _hide(key):
    """GitHub hides its own secrets in logs, a renewed key has to be named first."""
    if os.getenv("GITHUB_ACTIONS"):
        print(f"::add-mask::{key}", flush=True)


def _keep(key, got, until):
    config.IG_KEY_FILE.parent.mkdir(exist_ok=True)
    config.IG_KEY_FILE.write_text(json.dumps({"key": _box().encrypt(key.encode()).decode(), "got": got.isoformat(timespec="seconds"),
                                              "until": until.isoformat(timespec="seconds")}, indent=2) + "\n")


def token():
    t = _stored()
    if not t:
        return config.IG_ACCESS_TOKEN
    _hide(t["key"])
    return t["key"]


def unified(key):
    return key.startswith("EA")


def _days_left():
    """Days until a Unified Login key ends, None when it has no end date."""
    try:
        app = call("GET", "app", fields="id")["id"]
        r = requests.get(f"{UNIFIED}/oauth/access_token_info", params={"client_id": app, "access_token": token()}, timeout=60)
        status, body = r.status_code, r.json()
    except (requests.RequestException, ValueError) as e:       # its text may hold the address, and the address holds the key
        status, body = type(e).__name__, {}
    if status != 200:
        raise SystemExit(f"HATA: Instagram anahtarının bitiş günü öğrenilemedi. (Meta: {status})")
    return body["expires_in"] / 86400 if body.get("expires_in") else None


def renew(now):
    """Keeps the key alive: a 60-day key is swapped for a fresh one every week, one without an end is only checked."""
    if not config.IG_ACCESS_TOKEN:
        return "Instagram anahtarı henüz yok."
    if unified(token()):
        _, name = account()
        left = _days_left()
        if left is None:
            return f"Instagram anahtarı çalışıyor ({name}). Bitiş tarihi yok, yenilemek gerekmiyor."
        if left > ALARM.days:
            return f"Instagram anahtarı çalışıyor ({name}), {left:.0f} gün daha geçerli."
        raise SystemExit(f"HATA: Instagram anahtarının bitmesine {left:.0f} gün kaldı ve bu tür anahtar kendini yenileyemiyor. README'deki "
                         "'Instagram'ı bağlamak' bölümünün 4. ve 5. adımıyla yenisini üret.")
    t = _stored()
    if t and now - t["got"] < EVERY:
        return f"Instagram anahtarı taze, {t['until']:%d.%m.%Y} gününe kadar geçerli."
    try:
        r = requests.get(RENEW, params={"grant_type": "ig_refresh_token", "access_token": t["key"] if t else config.IG_ACCESS_TOKEN}, timeout=60)
        status, body = r.status_code, r.json()
    except (requests.RequestException, ValueError) as e:       # its text may hold the address, and the address holds the key
        status, body = type(e).__name__, {}
    if body.get("access_token"):
        _hide(body["access_token"])
        until = now + timedelta(seconds=int(body.get("expires_in", LIFE.total_seconds())))
        _keep(body["access_token"], now, until)
        return f"Instagram anahtarı yenilendi, {until:%d.%m.%Y} gününe kadar geçerli."
    why = f"(Meta: {status} {str((body.get('error') or {}).get('message', ''))[:200]})"
    if not t:                                                  # Meta renews a key only after its first 24 hours
        account()                                              # a dead key stops here with its own message
        _keep(config.IG_ACCESS_TOKEN, now - EVERY + timedelta(hours=20), now + LIFE)
        return f"Yeni Instagram anahtarı çalışıyor, ilk yenileme yarın denenecek. {why}"
    if t["until"] - now > ALARM:
        return f"Instagram anahtarı bugün yenilenemedi, yarın yine denenecek. {why}"
    raise SystemExit(f"HATA: Instagram anahtarı {t['until']:%d.%m.%Y} günü bitiyor ve yenilenemiyor. README'deki 'Instagram'ı bağlamak' "
                     f"bölümünün 4. ve 5. adımıyla yenisini üret. {why}")


def call(method, path, **params):
    """One request. The token travels in a header, so it can never end up in a logged address."""
    key = token()
    r = requests.request(method, f"{UNIFIED if unified(key) else DIRECT}/{VERSION}/{path}", timeout=60, headers={"Authorization": f"Bearer {key}"},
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
    """(id, name) of the channel's own account. Another channel's key stops here."""
    if unified(token()):
        found = [(a["id"], a["username"]) for a in call("GET", "me/assigned_instagram_accounts", fields="id,username").get("data", [])]
    else:
        a = call("GET", "me", fields="user_id,username,account_type")
        found = [(a["user_id"], a["username"])]
    for me, name in found:
        if name == config.IG_ACCOUNT:
            return me, name
    raise SystemExit(f"HATA: Bu Instagram anahtarı {config.IG_ACCOUNT} hesabının değil. Anahtarın hesabı: {', '.join(n for _, n in found) or 'yok'}.")


def already_up(me, ep):
    """A run that published but could not save it must not publish twice."""
    for m in call("GET", f"{me}/media", fields="id,caption", limit=25).get("data", []):
        if (m.get("caption") or "").split("\n")[0] == ep["title"]:
            return m["id"]
    return None


def numbers():
    """The newest Reels with their public link, time and counts. Reads only."""
    me, name = account()
    keep = ("permalink", "timestamp", "like_count", "comments_count")
    rows = [{**{k: m.get(k) for k in keep}, "title": (m.get("caption") or "").split("\n")[0], "id": m["id"]}
            for m in call("GET", f"{me}/media", fields="id,caption," + ",".join(keep), limit=25).get("data", [])]
    for r in rows:
        try:                                  # views need one more permission, the rest works without it
            r["views"] = call("GET", f"{r['id']}/insights", metric="views")["data"][0]["values"][0]["value"]
        except (SystemExit, LookupError):
            r["views"] = None
    return name, rows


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
