"""Episodes that were filmed on miniature sets. Their finished video is fetched, never drawn again."""
import json
import shutil
import subprocess
from pathlib import Path

from .. import config

FILMS = json.loads(Path(__file__).with_name("films.json").read_text())        # "015": "voyager"


def key(ep):
    return f"{ep['number']:03d}"


def is_filmed(ep):
    return key(ep) in FILMS


def here(ep):
    return (config.FILM_DIR / f"{key(ep)}.mp4").is_file()


def fetch(ep, spans, work):
    """Copies the film into the work folder with a cover and a contact sheet. The old drawn version is never a fallback."""
    src = config.FILM_DIR / f"{key(ep)}.mp4"
    if not here(ep):
        raise SystemExit(f"{ep['id']} is a filmed episode and {src.name} is not here. Take it from the branch film-out.")
    sec = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                               capture_output=True, text=True, check=True).stdout)
    if abs(sec - spans[-1][1]) > .25:
        raise SystemExit(f"{src.name} lasts {sec:.1f}s but the script now takes {spans[-1][1]:.1f}s: film it again")
    final = work / "final.mp4"
    shutil.copy(src, final)
    ff = ["ffmpeg", "-y", "-loglevel", "error"]
    subprocess.run([*ff, "-ss", str(spans[0][1] * .6), "-i", final, "-frames:v", "1", "-q:v", "2", work / "cover.jpg"], check=True)
    subprocess.run([*ff, "-i", final, "-vf", f"fps=12/{sec},scale=270:-1,tile=6x2", "-frames:v", "1", work / "sheet.jpg"], check=True)
    return final
