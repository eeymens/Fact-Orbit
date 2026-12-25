"""Central config. Everything comes from environment variables (GitHub Secrets/Variables)."""
import os
from pathlib import Path


def env(name: str, default: str = "") -> str:
    """Secrets pasted into GitHub often carry a trailing newline, which breaks HTTP headers."""
    return (os.getenv(name) or default).strip()


ROOT = Path(__file__).resolve().parent.parent
QUEUE_DIR = ROOT / "queue"      # approved or waiting for approval, posted in file-name order
DRAFT_DIR = ROOT / "drafts"     # machine-written, never posted from here
DONE_DIR = ROOT / "done"        # posted
TOPICS = ROOT / "topics.json"
WORK_DIR = ROOT / "work"
FONT_DIR = ROOT / "assets" / "fonts"
FILM_DIR = Path(env("FILM_DIR", str(ROOT / "films")))      # finished films, from the branch film-out
MODEL_DIR = Path(env("MODEL_DIR", str(Path.home() / ".cache" / "fact-orbit")))

CHANNEL_NAME = env("CHANNEL_NAME", "Desk Lamp Sun")

WIDTH, HEIGHT, FPS = 1080, 1920, 30

# Cloudflare Workers AI (free daily allowance): optional AI pictures and topic drafts
CF_ACCOUNT_ID = env("CF_ACCOUNT_ID")
CF_API_TOKEN = env("CF_API_TOKEN")
CF_IMAGE_MODEL = env("CF_MODEL", "@cf/black-forest-labs/flux-1-schnell")  # Apache-2.0 weights
CF_TEXT_MODEL = env("CF_TEXT_MODEL", "@cf/meta/llama-3.3-70b-instruct-fp8-fast")

# YouTube
YT_CLIENT_ID = env("YT_CLIENT_ID")
YT_CLIENT_SECRET = env("YT_CLIENT_SECRET")
YT_REFRESH_TOKEN = env("YT_REFRESH_TOKEN")
YT_PRIVACY = env("YT_PRIVACY", "private")   # private | unlisted | public
YT_CATEGORY = env("YT_CATEGORY", "28")      # 28 = Science & Technology

# The upload step does nothing unless this is exactly "yes".
UPLOAD_ENABLED = env("UPLOAD_ENABLED") == "yes"

# Instagram: a lock and a key of its own
INSTAGRAM_ENABLED = env("INSTAGRAM_ENABLED") == "yes"
IG_ACCESS_TOKEN = env("IG_ACCESS_TOKEN")
IG_ACCOUNT = "desk.lampsun"                              # the only account this repo may post to
IG_KEY_FILE = ROOT / "state" / "instagram-key.json"     # the renewed key, encrypted with the secret above

# Two public slots a day, UTC: 21:00 and 02:00 in Türkiye, 1 pm and 6 pm in New York (winter time).
# GitHub starts scheduled jobs hours late at times, so YouTube itself releases the video at the slot.
SLOTS = (18, 23)
# Approved episodes go up ahead of time and wait as private for their slot. New channels have a daily upload
# limit that YouTube does not publish, so a run stops here; two runs a day clear a week of 14.
UPLOAD_BATCH = 7

# Weekly rhythm, Monday first
WEEK = ["space", "physics", "biology", "space", "physics", "biology", "chemistry"]
THEME_TAGS = {
    "space": ["space", "astronomy", "universe"],
    "physics": ["physics", "science"],
    "biology": ["biology", "nature", "animals"],
    "chemistry": ["chemistry", "science"],
}
