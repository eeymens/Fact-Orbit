"""A folder for TikTok Studio's own scheduler: TikTok gives a personal app no public posting, so the upload is by hand.

Every video is named after its caption, because TikTok Studio offers the file name as the caption. All files can then be
dropped in at once, and plan.txt says which day and hour each one gets.
"""
import re
import shutil
from datetime import date, datetime, time, timedelta
from pathlib import Path

from . import config

HOURS = (21, 23)          # Türkiye time, two a day
WINDOW = 30               # days ahead that TikTok Studio accepts


def name(ep):
    """Title and tags without the signs that Windows refuses in a file name."""
    tags = list(dict.fromkeys(ep["tags"] + config.THEME_TAGS[ep["theme"]] + ["science"]))[:5]
    text = f"{ep['title']} " + " ".join("#" + t.replace(" ", "") for t in tags)
    return re.sub(r'\s+', " ", re.sub(r'[<>:"/\\|?*]', "", text))[:200].strip(" .")


def pack(folder, episodes, first, out):
    """folder holds N-anything.mp4. Copies them under their captions and writes the plan."""
    known = {e["number"]: e for e in episodes}
    found = []
    for f in Path(folder).glob("*.mp4"):
        m = re.match(r"0*(\d+)-", f.name)
        if m and int(m[1]) in known and "turkce" not in f.name:
            found.append((int(m[1]), f))
    found.sort()
    twice = {n for n, _ in found if [k for k, _ in found].count(n) > 1}
    if twice:
        raise SystemExit(f"HATA: aynı bölümden birden fazla dosya var: {sorted(twice)}")
    if not found:
        raise SystemExit("HATA: klasörde 12-konu.mp4 gibi adlandırılmış bölüm videosu yok.")
    if len(found) > WINDOW * len(HOURS):
        raise SystemExit(f"HATA: TikTok Studio en çok {WINDOW} gün ileriye zamanlıyor, videoları böl.")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    lines = ["Hepsini birden TikTok Studio'ya yükle. Her videoda 'AI-generated content' açık olsun, saatler Türkiye saati.", ""]
    for i, (n, f) in enumerate(found):
        at = datetime.combine(first + timedelta(days=i // len(HOURS)), time(HOURS[i % len(HOURS)]))
        shutil.copyfile(f, out / f"{name(known[n])}.mp4")
        lines.append(f"{at:%d.%m.%Y %H:%M}  {name(known[n])}")
    (out / "plan.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(found)


def day(text):
    return date.fromisoformat(text)
