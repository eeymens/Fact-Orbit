"""Upload to YouTube with the Data API v3.

Two ways in: the daily run is locked by guard(); a trial needs only the keys and can never leave private.
"""
import json
from datetime import datetime, timedelta
from pathlib import Path

from . import config

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


# What the viewer reads under the video, by language of the narration.
WORDS = {
    "en": ("Sources", "Animated from scratch for this video. The voice is synthetic."),
    "tr": ("Kaynaklar", "Animasyon bu video için sıfırdan çizildi. Ses yapaydır."),
}

# Google's reason -> what to do about it. Shown in the run's log, so it is in Turkish.
HELP = {
    "invalid_grant": "YouTube izni geçersiz ya da düşmüş. scripts/get_youtube_token.py betiğini yeniden çalıştır.",
    "invalid_client": "YT_CLIENT_ID ya da YT_CLIENT_SECRET yanlış. Betiği yeniden çalıştır.",
    "unauthorized_client": "İzin başka bir anahtarla alınmış. Betiği yeniden çalıştır.",
    "accessNotConfigured": "Projede YouTube Data API v3 açık değil. README'deki 3. adım: Enable.",
    "SERVICE_DISABLED": "Projede YouTube Data API v3 açık değil. README'deki 3. adım: Enable.",
    "youtubeSignupRequired": "Bu Google hesabının YouTube kanalı yok. Kanalın hesabıyla izin ver.",
    "uploadLimitExceeded": "Kanal bugünkü yükleme sınırına ulaştı. Bölüm kuyrukta kaldı, sonraki çalışmada denenir.",
    "quotaExceeded": "Google'ın günlük kotası doldu. Bölüm kuyrukta kaldı, sonraki çalışmada denenir.",
    "rateLimitExceeded": "Google çok sık istek diyor. Bölüm kuyrukta kaldı, sonraki çalışmada denenir.",
    "forbidden": "Kanal bu işleme izin vermiyor. YouTube Studio'da uyarı var mı bak.",
}


def explain(error):
    """A sentence a person can act on, followed by Google's own words."""
    text = str(error)
    try:
        body = json.loads(error.content)["error"]
        text = body.get("message", text)
        reasons = [e.get("reason", "") for e in body.get("errors", [])] + [d.get("reason", "") for d in body.get("details", [])]
    except (AttributeError, ValueError, KeyError, TypeError):
        reasons = [r for r in HELP if r in text]
    return next((HELP[r] for r in reasons if r in HELP), "YouTube yüklemeyi kabul etmedi.") + f" (Google: {text[:300]})"


class Full(Exception):
    """YouTube takes no more today. The rest waits in the queue, which is no failure."""


def missing_keys():
    return [k for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN") if not getattr(config, k)]


def guard(ep):
    """Raises unless the owner has switched uploads on AND approved this very episode."""
    if not config.UPLOAD_ENABLED:
        raise PermissionError("Uploads are off (repository variable UPLOAD_ENABLED is not 'yes')")
    if ep.get("approved") is not True:
        raise PermissionError(f"{ep['id']} is not approved ('approved' must be true in its file)")
    if config.YT_PRIVACY not in ("private", "unlisted", "public"):
        raise PermissionError(f"Unknown YT_PRIVACY: {config.YT_PRIVACY!r}")
    if missing_keys():
        raise PermissionError(f"missing secrets: {', '.join(missing_keys())}")


def next_slot(now, taken):
    """The first free publishing slot at least 45 minutes away. `taken` holds ISO times already used."""
    used = {datetime.fromisoformat(t) for t in taken if t}
    day = now.replace(hour=0, minute=0, second=0, microsecond=0)
    for d in range(60):
        for h in config.SLOTS:
            t = day + timedelta(days=d, hours=h)
            if t >= now + timedelta(minutes=45) and t not in used:
                return t
    raise RuntimeError("No free slot in the next 60 days")


def metadata(ep, publish_at=None, trial=False):
    """publish_at only matters when YT_PRIVACY is public: the video waits as private until then.
    A trial is always private, has no publishing time and says so in its title."""
    lang = ep.get("lang", "en")
    label, note = WORDS[lang]
    privacy = "private" if trial else config.YT_PRIVACY
    seen, src = set(), []
    for c in ep["claims"]:
        if c["url"] not in seen:
            seen.add(c["url"])
            src.append(f"• {c['publisher']}: {c['url']}")
    tags = list(dict.fromkeys(["science"] + config.THEME_TAGS[ep["theme"]] + ep["tags"]))
    hashes = " ".join("#" + t.replace(" ", "") for t in tags[:4])
    credits = "".join(f"\n{c}" for c in ep.get("credits", []))
    status = {
        # Always sent: since November 2026 YouTube publishes an upload that names no privacy status.
        "privacyStatus": privacy,
        "selfDeclaredMadeForKids": False,
        # Drawn animation needs no AI label by YouTube's rules; a synthetic voice and AI-assisted
        # script are disclosed anyway. The label does not affect reach or monetisation.
        "containsSyntheticMedia": True,
    }
    if privacy == "public" and publish_at:
        status.update(privacyStatus="private", publishAt=publish_at.strftime("%Y-%m-%dT%H:%M:%SZ"))
    return {
        "snippet": {
            "title": (("TEST: " if trial else "") + ep["title"])[:100],
            "description": (f"{ep['description']}\n\n{ep['scenes'][-1]['say']}\n\n{label}:\n" + "\n".join(src) + f"\n\n{note}{credits}\n\n#shorts {hashes}")[:4900],
            "tags": tags[:15],
            "categoryId": config.YT_CATEGORY,
            "defaultLanguage": lang,
            "defaultAudioLanguage": lang,
        },
        "status": status,
    }


def connect():
    """Signs in and proves the keys work, before minutes are spent on a render."""
    if missing_keys():
        raise SystemExit(f"Eksik secret: {', '.join(missing_keys())}. README'deki 'YouTube'u bağlamak' bölümüne bak.")
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build

    creds = Credentials(None, refresh_token=config.YT_REFRESH_TOKEN, token_uri="https://oauth2.googleapis.com/token",
                        client_id=config.YT_CLIENT_ID, client_secret=config.YT_CLIENT_SECRET, scopes=SCOPES)
    try:
        creds.refresh(Request())
    except RefreshError as e:
        raise SystemExit("HATA: " + explain(e)) from None
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def upload(yt, video: Path, ep: dict, publish_at=None, cover: Path | None = None, trial=False, body=None) -> str:
    if not trial:
        guard(ep)
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload

    media = MediaFileUpload(str(video), mimetype="video/mp4", resumable=True, chunksize=8 * 1024 * 1024)
    req = yt.videos().insert(part="snippet,status", body=body or metadata(ep, publish_at, trial), media_body=media)
    resp = None
    try:
        while resp is None:
            _, resp = req.next_chunk(num_retries=5)      # waits and retries when Google or the network hiccups
    except HttpError as e:
        full = ("uploadLimitExceeded", "quotaExceeded", "rateLimitExceeded")
        raise (Full(explain(e)) if any(r in str(getattr(e, "content", "")) for r in full) else SystemExit("HATA: " + explain(e))) from None
    st = resp.get("status", {})
    print(f"YouTube'un cevabı: video {resp['id']}, gizlilik {st.get('privacyStatus', '?')}, yayın saati {st.get('publishAt', 'yok')}")
    if cover and Path(cover).is_file():
        # The video is already up, so a cover that is refused must never fail the run and cause a second upload.
        try:
            yt.thumbnails().set(videoId=resp["id"], media_body=MediaFileUpload(str(cover), mimetype="image/jpeg")).execute(num_retries=3)
        except Exception as e:
            print("Kapak eklenemedi, YouTube videodan bir kare seçer. Telefonla doğrulanmış kanal gerekir: "
                  f"youtube.com/verify (Google: {explain(e)[-200:]})")
    return resp["id"]
