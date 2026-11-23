"""§12.2 — undo: drop the tail, restore the previous checkpoint."""

from __future__ import annotations

import numpy as np

from helpers import add_batch

from kerros import engine
from kerros.session import Session


def _sky_glaze(seed, col):
    return ("m = api.poly_mask([(0, 0), (2400, 0), (2400, 700), (0, 700)], blur=2.0)\n"
            "ctx.set_reach(m)\n"
            "api.glaze(cv, m, %r, a=0.5, seed=%d)" % (col, seed))


def test_undo_restores_previous_checkpoint(workdir):
    s = Session.create(workdir / "p")
    add_batch(s, "sky", "sky", _sky_glaze(101, (0.80, 0.86, 0.94)))
    add_batch(s, "ground", "ground",
              "m = api.poly_mask([(0, 700), (2400, 700), (2400, 1350), (0, 1350)], blur=2.0)\n"
              "ctx.set_reach(m)\n"
              "api.glaze(cv, m, (0.65, 0.60, 0.50), a=0.5, seed=201)")
    add_batch(s, "body", "body",
              "m = api.ellipse_mask(1200, 800, 300, 200, blur=4.0)\n"
              "api.gouache(cv, m, (0.45, 0.35, 0.25), op=0.8, seed=301)")

    before = np.load(s.checkpoint_path(1))

    s2 = Session(s.root)
    s2.load()
    info = s2.undo(1)

    assert info["undone"] == ["002_body.py"]
    assert not s2.checkpoint_path(2).exists(), "orphaned checkpoint not deleted"
    assert (s2.undone_dir / "002_body.py").is_file(), "batch file not moved to _undone/"
    assert not (s2.batches_dir / "002_body.py").exists()
    assert len(s2.batches) == 2
    assert np.array_equal(s2.current_canvas(), before)
    assert np.array_equal(s2.replay(), before)
    assert np.array_equal(before, np.load(s2.checkpoint_path(1)))


def test_undo_all_leaves_fresh_paper(workdir):
    s = Session.create(workdir / "p")
    add_batch(s, "sky", "sky", _sky_glaze(101, (0.80, 0.86, 0.94)))
    s.undo(1)
    assert np.array_equal(s.current_canvas(), engine.new_canvas())
    assert s.manifest["cursor"]["next_batch"] == 0


def test_undo_more_than_log_is_an_error(workdir):
    import pytest
    from kerros.session import BatchError
    s = Session.create(workdir / "p")
    add_batch(s, "sky", "sky", _sky_glaze(101, (0.80, 0.86, 0.94)))
    with pytest.raises(BatchError):
        s.undo(2)
