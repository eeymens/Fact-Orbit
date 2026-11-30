"""FFmpeg render: Ken Burns clips -> concat -> captions + narration -> 1080x1920 MP4."""
import subprocess
from pathlib import Path

from . import config


def _run(cmd: list[str], cwd: Path | None = None) -> None:
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if p.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{' '.join(cmd)}\n{p.stderr[-2000:]}")


def _clip(img: Path, frames: int, zoom_in: bool, out: Path) -> Path:
    W, H, fps = config.WIDTH, config.HEIGHT, config.FPS
    up_w, up_h = int(W * 1.5), int(H * 1.5)
    z = f"1+0.12*on/{frames}" if zoom_in else f"1.12-0.12*on/{frames}"
    vf = (
        f"scale={up_w}:{up_h}:force_original_aspect_ratio=increase,"
        f"crop={up_w}:{up_h},"
        f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={fps},"
        f"eq=brightness=-0.06:saturation=1.1,format=yuv420p"
    )
    _run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(img), "-vf", vf,
          "-frames:v", str(frames), "-c:v", "libx264", "-preset", "veryfast",
          "-crf", "20", "-r", str(fps), str(out)])
    return out


def render(images: list[Path], audio: Path, ass: Path, duration: float, out: Path) -> Path:
    work = out.parent
    total_frames = int(duration * config.FPS) + 1
    per = total_frames // len(images)
    clips = []
    for i, img in enumerate(images):
        frames = per if i < len(images) - 1 else total_frames - per * (len(images) - 1)
        clips.append(_clip(img, frames, zoom_in=(i % 2 == 0), out=work / f"clip_{i}.mp4"))

    concat_list = work / "clips.txt"
    concat_list.write_text("".join(f"file '{c.name}'\n" for c in clips))
    joined = work / "joined.mp4"
    _run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
          "-i", str(concat_list), "-c", "copy", str(joined)])

    # run inside work dir so the subtitles filter gets a plain relative path
    sub_filter = f"subtitles={ass.name}:fontsdir={config.FONT_DIR.as_posix()}"
    _run(["ffmpeg", "-y", "-loglevel", "error", "-i", joined.name, "-i", audio.name,
          "-vf", sub_filter, "-map", "0:v", "-map", "1:a",
          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
          "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
          "-t", f"{duration:.2f}", "-movflags", "+faststart", out.name], cwd=work)
    return out
