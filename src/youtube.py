"""Upload to YouTube with the Data API v3. Locked: see guard()."""
from datetime import datetime, timedelta
from pathlib import Path

from . import config

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def guard(ep):
    """Raises unless the owner has switched uploads on AND approved this very episode."""
    if not config.UPLOAD_ENABLED:
        raise PermissionError("Uploads are off (repository variable UPLOAD_ENABLED is not 'yes')")
    if ep.get("approved") is not True:
        raise PermissionError(f"{ep['id']} is not approved ('approved' must be true in its file)")
    if config.YT_PRIVACY not in ("private", "unlisted", "public"):
        raise PermissionError(f"Unknown YT_PRIVACY: {config.YT_PRIVACY!r}")
    if not (config.YT_CLIENT_ID and config.YT_CLIENT_SECRET and config.YT_REFRESH_TOKEN):
        raise PermissionError("YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN missing")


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


def metadata(ep, publish_at=None):
    """publish_at only matters when YT_PRIVACY is public: the video waits as private until then."""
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
        "privacyStatus": config.YT_PRIVACY,
        "selfDeclaredMadeForKids": False,
        # Drawn animation needs no AI label by YouTube's rules; a synthetic voice and AI-assisted
        # script are disclosed anyway. The label does not affect reach or monetisation.
        "containsSyntheticMedia": True,
    }
    if config.YT_PRIVACY == "public" and publish_at:
        status.update(privacyStatus="private", publishAt=publish_at.strftime("%Y-%m-%dT%H:%M:%SZ"))
    return {
        "snippet": {
            "title": ep["title"][:100],
            "description": (f"{ep['description']}\n\nSources:\n" + "\n".join(src) +
                            f"\n\nAnimated from scratch for this video. The voice is synthetic.{credits}\n\n#shorts {hashes}")[:4900],
            "tags": tags[:15],
            "categoryId": config.YT_CATEGORY,
            "defaultLanguage": "en",
            "defaultAudioLanguage": "en",
        },
        "status": status,
    }


def upload(video: Path, ep: dict, publish_at=None) -> str:
    guard(ep)
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    creds = Credentials(None, refresh_token=config.YT_REFRESH_TOKEN, token_uri="https://oauth2.googleapis.com/token",
                        client_id=config.YT_CLIENT_ID, client_secret=config.YT_CLIENT_SECRET, scopes=SCOPES)
    yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
    media = MediaFileUpload(str(video), mimetype="video/mp4", resumable=True, chunksize=8 * 1024 * 1024)
    req = yt.videos().insert(part="snippet,status", body=metadata(ep, publish_at), media_body=media)
    resp = None
    while resp is None:
        _, resp = req.next_chunk()
    return resp["id"]
