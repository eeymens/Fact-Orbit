"""The filmed episodes: every shot follows the last one, every cue falls inside its shot, every sound exists. No Blender needed."""
import importlib
import json
import subprocess

import numpy as np
import pytest

from src import config, episode, main, tts
from src.studio import filmed, foley, plan

FILMS = json.loads((config.ROOT / "src/studio/films.json").read_text())




@pytest.mark.parametrize("key", sorted(FILMS))
def test_film_plan(key):
    job = json.loads((config.ROOT / f"tests/timings/{key}.json").read_text())
    assert job["film"] == FILMS[key]
    end = 0
    for name, (a, b, cues) in plan.cuts(job).items():
        assert round(a * plan.FPS) == round(end * plan.FPS) and b - a > .8, name       # not one frame may be missing
        assert all(-.01 <= t <= b - a for t in cues.values()), name
        end = b
    assert abs(end - job["spans"][-1][1]) < .01
    special = getattr(importlib.import_module(f"src.studio.{job['film']}"), "CAPTION", {})
    assert set(special) <= set(plan.cuts(job)) and all(1000 < y < 1650 for y in special.values())
    rng = np.random.default_rng(1)
    assert all(np.isfinite(foley.make(kind, rng)).all() for kind in {k for _, k, _ in plan.heard(job)})


def _film(path, sec):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=navy:s=108x192:d={sec}:r=24", path], check=True)


def test_a_filmed_episode_uses_its_film_and_never_the_old_drawing(tmp_path, monkeypatch):
    ep = next(e for e in episode.everything() if e["number"] == 19)
    monkeypatch.setattr(config, "FILM_DIR", tmp_path / "films")
    monkeypatch.setattr(config, "WORK_DIR", tmp_path / "work")
    monkeypatch.setattr(tts, "narrate", lambda e: (None, [(0, 4), (4, 9)], []))
    with pytest.raises(SystemExit, match="film-out"):
        main.make(ep)
    (tmp_path / "films").mkdir()
    _film(tmp_path / "films/019.mp4", 9)
    video, out = main.make(ep)
    assert video.read_bytes() == (tmp_path / "films/019.mp4").read_bytes() and out["id"] == ep["id"]
    assert video.with_name("cover.jpg").is_file() and video.with_name("sheet.jpg").is_file()
    _film(tmp_path / "films/019.mp4", 6)
    with pytest.raises(SystemExit, match="film it again"):
        main.make(ep)


def test_every_film_belongs_to_an_episode():
    numbers = {f"{e['number']:03d}" for e in episode.everything()}
    assert set(FILMS) <= numbers and set(FILMS) == set(filmed.FILMS)
