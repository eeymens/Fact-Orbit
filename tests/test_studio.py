"""The filmed episodes: every shot follows the last one, every cue falls inside its shot, every sound exists. No Blender needed."""
import json

import numpy as np
import pytest

from src import config
from src.studio import foley, plan

FILMS = json.loads((config.ROOT / "src/studio/films.json").read_text())




@pytest.mark.parametrize("key", sorted(FILMS))
def test_film_plan(key):
    job = json.loads((config.ROOT / f"tests/timings/{key}.json").read_text())
    assert job["film"] == FILMS[key]
    end = 0
    for name, (a, b, cues) in plan.cuts(job).items():
        assert abs(a - end) < .06 and b - a > .8, name
        assert all(-.01 <= t <= b - a for t in cues.values()), name
        end = b
    assert abs(end - job["spans"][-1][1]) < .01
    rng = np.random.default_rng(1)
    assert all(np.isfinite(foley.make(kind, rng)).all() for kind in {k for _, k, _ in plan.heard(job)})
