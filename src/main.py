"""Takes the next job from queue/, makes the video, uploads it, moves the job to done/."""
import json
import shutil
import sys
from datetime import datetime, timezone

from . import config, images, render, subs, tts


def next_job():
    jobs = sorted(config.QUEUE_DIR.glob("*.json"))
    return jobs[0] if jobs else None


def build_title(job: dict) -> str:
    return f"{job['title']} #shorts"


def build_description(job: dict) -> str:
    theme_tags = " ".join(f"#{t}" for t in config.THEME_TAGS.get(job["theme"], ["science"]))
    return (
        f"{job.get('description', job['title'])}\n\n"
        f"{config.CHANNEL_NAME} — Fact #{job['number']}. Two science facts every day.\n\n"
        f"Visuals and narration are AI-generated. Facts are checked before publishing.\n\n"
        f"#shorts #science #facts {theme_tags}"
    )


def main() -> int:
    path = next_job()
    if path is None:
        print("Queue is empty — nothing to post.")
        return 0

    job = json.loads(path.read_text(encoding="utf-8"))
    print(f"Job: {path.name} — {job['title']}")

    work = config.WORK_DIR / job["id"]
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)

    duration, words = tts.synthesize(job["script"], work / "voice.wav")
    print(f"Voice: {duration:.1f}s, {len(words)} words")

    imgs = []
    for i, prompt in enumerate(job["image_prompts"]):
        imgs.append(images.generate(prompt, job["theme"], work / f"img_{i}.jpg", seed=job["number"] * 10 + i))
    print(f"Images: {len(imgs)}")

    ass = subs.build(words, duration, job["number"], work / "captions.ass")
    video = render.render(imgs, work / "voice.wav", ass, duration, work / "final.mp4")
    print(f"Rendered: {video}")

    if config.DRY_RUN or config.FAKE:
        print("DRY RUN — not uploading, queue unchanged.")
        return 0

    tags = ["science", "facts", "shorts"] + config.THEME_TAGS.get(job["theme"], []) + job.get("tags", [])
    vid = youtube_upload(video, job, tags)
    print(f"Uploaded: https://youtube.com/shorts/{vid}")

    job["youtube_id"] = vid
    job["posted_at"] = datetime.now(timezone.utc).isoformat()
    (config.DONE_DIR / path.name).write_text(json.dumps(job, indent=2, ensure_ascii=False), encoding="utf-8")
    path.unlink()
    return 0


def youtube_upload(video, job, tags):
    from . import youtube  # imported lazily so FAKE mode needs no Google libs
    return youtube.upload(video, build_title(job), build_description(job), list(dict.fromkeys(tags)))


if __name__ == "__main__":
    sys.exit(main())
