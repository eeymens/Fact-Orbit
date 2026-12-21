"""Central config. Everything comes from environment variables (GitHub Secrets/Variables)."""
import os
from pathlib import Path


def _secret(name: str) -> str:
    """Pasted GitHub Secrets often end with a newline, which breaks HTTP headers."""
    return os.getenv(name, "").strip()


ROOT = Path(__file__).resolve().parent.parent
QUEUE_DIR = ROOT / "queue"
DONE_DIR = ROOT / "done"
WORK_DIR = ROOT / "work"
FONT_DIR = ROOT / "assets" / "fonts"
FONT_NAME = "Anton"

CHANNEL_NAME = os.getenv("CHANNEL_NAME", "Fact Orbit")

# Video
WIDTH, HEIGHT, FPS = 1080, 1920, 30

# TTS (Kokoro)
VOICE = os.getenv("VOICE", "af_heart")
SPEECH_SPEED = float(os.getenv("SPEECH_SPEED", "1.05"))

# Images (Cloudflare Workers AI)
CF_ACCOUNT_ID = _secret("CF_ACCOUNT_ID")
CF_API_TOKEN = _secret("CF_API_TOKEN")
CF_MODEL = os.getenv("CF_MODEL", "@cf/black-forest-labs/flux-1-schnell")

# YouTube
YT_CLIENT_ID = _secret("YT_CLIENT_ID")
YT_CLIENT_SECRET = _secret("YT_CLIENT_SECRET")
YT_REFRESH_TOKEN = _secret("YT_REFRESH_TOKEN")
YT_PRIVACY = os.getenv("YT_PRIVACY", "private")  # private | unlisted | public
YT_CATEGORY = os.getenv("YT_CATEGORY", "28")  # 28 = Science & Technology

# Modes
DRY_RUN = os.getenv("DRY_RUN", "0") == "1"   # render only, no upload, queue untouched
FAKE = os.getenv("FAKE", "0") == "1"         # offline test: fake voice + fake images

# Visual style per theme (appended to every image prompt)
THEME_STYLE = {
    "space": "cinematic space art, deep cosmic colors, highly detailed, dramatic lighting",
    "physics": "cinematic scientific visualization, glowing light, dramatic contrast, clean composition",
    "biology": "cinematic abstract macro photography style, soft bokeh, artistic, dreamy lighting",
    "chemistry": "cinematic macro shot, glowing reaction, dark background, vivid colors",
}
STYLE_SUFFIX = "vertical composition, no text, no letters, no labels, no watermark"

THEME_TAGS = {
    "space": ["space", "astronomy", "universe"],
    "physics": ["physics", "science"],
    "biology": ["biology", "nature", "science"],
    "chemistry": ["chemistry", "science"],
}
