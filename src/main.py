"""Command line.

  python -m src.main check               every rule for every queued episode
  python -m src.main verify  [id]        open the sources and look for the quoted words
  python -m src.main stamp   [id]        the same, and notes in the file that the words were found
  python -m src.main render  [id|all] [en|tr|all]   make the video, never uploads
  python -m src.main dub     [id|all]    Turkish sound track for the English video, same length
  python -m src.main draft   [topic-id]  machine-written draft into drafts/, never posted
  python -m src.main ready               say whether `post` would do anything, never fails
  python -m src.main try-upload 001      render one episode and upload it as private, never published by itself
  python -m src.main instagram-ready     say whether `instagram` would do anything, never fails
  python -m src.main try-instagram       everything except publishing: proves the Instagram key works
  python -m src.main instagram           publish the next Reel, once its video is public on YouTube (off by default)
  python -m src.main instagram-renew     swap the 60-day Instagram key for a fresh one when a week has passed
  python -m src.main tiktok-pack FOLDER 2027-01-05   videos named after their captions plus a plan, for TikTok Studio
  python -m src.main post                render + upload the approved episodes ahead of their slots (off by default)
"""
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

from . import config, episode, turkish


def queued(key=None, posted=False):
    if posted and key == "all":
        return sorted([*config.QUEUE_DIR.glob("*.json"), *config.DONE_DIR.glob("*.json")], key=lambda p: p.name)
    paths = sorted([*config.QUEUE_DIR.glob("*.json"), *(config.DONE_DIR.glob("*.json") if posted else ())]) + sorted(config.DRAFT_DIR.glob("*.json"))
    if key and key != "all":
        paths = [p for p in paths if p.name.startswith(key)]
        if not paths:
            raise SystemExit(f"No episode starts with '{key}'")
    elif key is None:
        paths = paths[:1]
    return [p for p in paths if p.parent != config.DRAFT_DIR or (key and key != "all")]


def cmd_check(_=None):
    done, bad = episode.everything(), 0
    for p in sorted(config.QUEUE_DIR.glob("*.json")):
        probs = episode.problems(episode.load(p), done)
        bad += len(probs)
        print(("OK   " if not probs else "FAIL ") + p.name, *(f"\n     - {x}" for x in probs))
    return 1 if bad else 0


def _verify(ep):
    from . import verify
    res = verify.check(ep)
    for ok, text, info in res:
        print(f"  {'found  ' if ok else 'MISSING'} {text}\n          {info}")
    return all(ok for ok, _, _ in res)


def cmd_verify(key="all"):
    ok = True
    for p in queued(key):
        print(p.name)
        ok &= _verify(episode.load(p))
    return 0 if ok else 1


def cmd_stamp(key="all"):
    """Text edits only, so the layout of the file stays as it was written."""
    from datetime import date

    from . import verify
    for p in queued(key):
        ep, raw = episode.load(p), p.read_text(encoding="utf-8")
        for (ok, _, info), c in zip(verify.check(ep), ep["claims"]):
            if ok and "did not open" not in info and not verify.stamped(c):
                q = '"quote": ' + json.dumps(c["quote"], ensure_ascii=False)
                raw = re.sub(re.escape(q) + r'(, "checked": "[^"]*")?', lambda _: f'{q}, "checked": "{verify.stamp(c, date.today())}"', raw)
        p.write_text(raw, encoding="utf-8")
    return cmd_verify(key)


def make(ep):
    from . import pictures, render, tts
    from .studio import filmed
    work = config.WORK_DIR / ep["id"]
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    film = filmed.is_filmed(ep) and ep.get("lang", "en") == "en"
    if not film:
        ep = pictures.prepare(ep)
    voice, spans, words = tts.narrate(ep)
    print(f"{ep['id']}: {spans[-1][1]:.1f}s, {len(words)} words, {len(spans)} scenes")
    if spans[-1][1] > 59:
        raise SystemExit("Over 59 seconds")
    if film:
        video = filmed.fetch(ep, spans, work)
        print(f"  {video} (filmed)")
        return video, ep
    video = render.render(ep, voice, spans, words, work)
    render.sheet(ep, spans, words, work / "sheet.jpg")
    render.cover(ep, spans, words, work / "cover.jpg")
    (work / "timing.json").write_text(json.dumps({"spans": spans, "words": words}, indent=1))
    print(f"  {video}")
    return video, ep      # ep now carries the picture credits


def cmd_render(key=None, lang="en"):
    from .studio import filmed
    for p in queued(key):
        ep = episode.load(p)
        probs = episode.problems(ep, episode.everything()) if p.parent == config.QUEUE_DIR else []
        if probs:
            raise SystemExit(f"{p.name}: " + "; ".join(probs))
        if lang in ("en", "all"):
            if filmed.is_filmed(ep) and not filmed.here(ep):
                print(f"{ep['id']}: its film is not finished yet, nothing to show")      # only a preview: `post` stops instead
                continue
            make(ep)
        if lang in ("tr", "all") and "tr" in ep:
            make(turkish.episode(ep))
    return 0


def cmd_dub(key=None):
    from . import dub
    for p in queued(key or "all", posted=True):
        ep = episode.load(p)
        print(ep["id"])
        dub.make(ep)
    return 0


def next_approved():
    for p in sorted(config.QUEUE_DIR.glob("*.json")):
        ep = episode.load(p)
        if ep.get("approved") is True:
            return p, ep
    return None, None


def cmd_ready(_=None):
    """Is there anything to post? Always succeeds, so a closed lock or an empty queue sends no failure mail."""
    from . import youtube
    p, ep = next_approved()
    why = ""
    if not ep:
        why = "no approved episode in the queue"
    else:
        try:
            youtube.guard(ep)
        except PermissionError as e:
            why = str(e)
    left = sum(episode.load(x).get("approved") is True for x in config.QUEUE_DIR.glob("*.json"))
    line = f"Nothing to do: {why}." if why else f"Next: {p.stem}. Approved episodes left: {left}."
    return _tell(not why, line)


def cmd_post(_=None):
    """Uploads the approved episodes ahead of time, each with its own slot. An episode leaves the queue as soon as it is up."""
    from . import youtube
    yt = None
    for n in range(config.UPLOAD_BATCH):
        p, ep = next_approved()
        if not ep:
            print("Nothing approved is left in the queue.")
            return 0
        youtube.guard(ep)                      # before spending minutes on a render
        probs = episode.problems(ep, episode.everything())
        if probs:
            raise SystemExit(f"{p.name} broke a rule, not posting: {probs}")
        if not _verify(ep):
            # Sources were checked before approval. A museum site being down today is no reason to skip a day.
            print("  A source did not answer today; it was verified before approval, so the post goes on.")
        yt = yt or youtube.connect()
        video, full = make(ep)
        now, slot = datetime.now(timezone.utc), None
        if config.YT_PRIVACY == "public":
            slot = youtube.next_slot(now, [episode.load(x).get("publish_at") for x in config.DONE_DIR.glob("*.json")])
        try:
            vid = youtube.upload(yt, video, full, slot, Path(video).with_name("cover.jpg"))
        except youtube.Full as e:
            print(f"Bugünlük bu kadar, {n} video yüklendi: {e}")
            return 0
        print(f"Uploaded: https://youtube.com/shorts/{vid}, " + (f"public at {slot:%Y-%m-%d %H:%M} UTC" if slot else config.YT_PRIVACY))
        ep.update(youtube_id=vid, posted_at=now.isoformat(), privacy=config.YT_PRIVACY)
        if slot:
            ep["publish_at"] = slot.isoformat()
        (config.DONE_DIR / p.name).write_text(json.dumps(ep, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        p.unlink()
    return 0


def cmd_try(key="001"):
    """Proves the YouTube connection. Needs only the keys: it opens no lock, approves nothing and moves no file."""
    from . import youtube
    p = queued(key or "001", posted=True)[0]
    yt = youtube.connect()
    video, ep = make(episode.load(p))
    vid = youtube.upload(yt, video, ep, cover=Path(video).with_name("cover.jpg"), trial=True)
    line = f"Deneme videosu gizli olarak yüklendi: https://studio.youtube.com/video/{vid}/edit (bakıp silebilirsin)"
    print(line)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(line + "\n")
    return 0


def _tell(go, line):
    print(line)
    for var, text in (("GITHUB_OUTPUT", f"go={'true' if go else 'false'}\n"), ("GITHUB_STEP_SUMMARY", line + "\n")):
        if os.getenv(var):
            with open(os.environ[var], "a", encoding="utf-8") as f:
                f.write(text)
    return 0


def _next_reel():
    from . import instagram
    from . import release
    return instagram.due([r for _, r in release.every()], datetime.now(timezone.utc))        # the first, drawn series never goes there


def cmd_ig_wait(_=None):
    import time

    from . import instagram, release
    try:
        instagram.guard()
    except PermissionError as e:
        print(f"Nothing to wait for: {e}.")
        return 0
    s = instagram.seconds_to_wait([r for _, r in release.every()], datetime.now(timezone.utc))
    print(f"Waiting {s // 60} minutes for the next video." if s else "Nothing to wait for.", flush=True)
    time.sleep(s)
    return 0


def cmd_ig_ready(_=None):
    from . import instagram
    try:
        instagram.guard()
    except PermissionError as e:
        return _tell(False, f"Nothing to do: {e}.")
    ep = _next_reel()
    return _tell(bool(ep), f"Next Reel: {ep['id']}." if ep else "Nothing to do: every public video is on Instagram.")


def cmd_ig_renew(_=None):
    from . import instagram
    print(instagram.renew(datetime.now(timezone.utc)))
    return 0


def cmd_tt_pack(folder=None, first=None):
    from . import tiktok
    if not folder or not first:
        raise SystemExit("Kullanım: python -m src.main tiktok-pack KLASÖR 2027-01-05")
    out = config.WORK_DIR / "tiktok"
    n = tiktok.pack(folder, episode.everything(), tiktok.day(first), out)
    print(f"{n} video hazır: {out}")
    return 0


def cmd_ig_try(_=None):
    """Signs in, hands over the video and lets Instagram check it. The last step, publishing, is not in this command."""
    from . import instagram, release
    if not config.IG_ACCESS_TOKEN:
        raise SystemExit("Eksik secret: IG_ACCESS_TOKEN. README'deki 'Instagram'ı bağlamak' bölümüne bak.")
    ep = _next_reel()
    if not ep:
        raise SystemExit("YouTube'da yayınlanmış, Instagram'a gitmemiş video yok.")
    instagram.account()                    # before minutes are spent on a render
    name, _ = instagram.send(*release.film(ep), trial=True)
    return _tell(True, f"Instagram bağlantısı çalışıyor: @{name} hesabı {ep['id']} videosunu kabul etti. Hiçbir şey paylaşılmadı.")


def cmd_ig_numbers(_=None):
    from . import instagram
    name, rows = instagram.numbers()
    print(f"@{name}: {len(rows)} paylaşım")
    for r in rows:
        print(f"{r['timestamp']} | {r['title']} | {r['permalink']} | izlenme {r['views']} | beğeni {r['like_count']} | yorum {r['comments_count']}")
    return 0


def cmd_ig(_=None):
    from . import instagram, release
    instagram.guard()
    ep = _next_reel()
    if not ep:
        print("Every public video is on Instagram.")
        return 0
    instagram.account()
    name, media = instagram.send(*release.film(ep))
    ep.update(instagram_id=media, instagram_at=datetime.now(timezone.utc).isoformat())
    release.save(ep)
    print(f"Published on Instagram @{name}: {ep['id']} ({media})")
    return 0


def cmd_release_ready(_=None):
    from . import release
    return _tell(*release.ready(datetime.now(timezone.utc)))


def cmd_release(_=None):
    from . import release
    return release.run(datetime.now(timezone.utc))


def cmd_draft(key=None):
    from . import writer
    return writer.run(key)


def main(argv):
    cmd = {"check": cmd_check, "verify": cmd_verify, "stamp": cmd_stamp, "render": cmd_render, "dub": cmd_dub, "draft": cmd_draft, "ready": cmd_ready, "post": cmd_post,
           "try-upload": cmd_try, "instagram": cmd_ig, "try-instagram": cmd_ig_try, "instagram-ready": cmd_ig_ready, "instagram-wait": cmd_ig_wait, "instagram-numbers": cmd_ig_numbers,
           "instagram-renew": cmd_ig_renew, "release-ready": cmd_release_ready, "release": cmd_release, "tiktok-pack": cmd_tt_pack}
    if not argv or argv[0] not in cmd:
        print(__doc__)
        return 2
    return cmd[argv[0]](*argv[1:3])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
