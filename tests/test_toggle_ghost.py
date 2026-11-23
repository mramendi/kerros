"""§12.3 — toggle/ghost: trailing-layer replay equals the checkpoint before it."""

from __future__ import annotations

import numpy as np

from helpers import add_batch

from kerros.session import Session


def _two_layer_project(workdir):
    s = Session.create(workdir / "p")
    # L1 "base": two washes.
    add_batch(s, "sky", "base",
              "m = api.poly_mask([(0, 0), (2400, 0), (2400, 700), (0, 700)], blur=2.0)\n"
              "ctx.set_reach(m)\n"
              "api.glaze(cv, m, (0.80, 0.86, 0.94), a=0.5, seed=101)")
    add_batch(s, "ground", "base",
              "m = api.poly_mask([(0, 700), (2400, 700), (2400, 1350), (0, 1350)], blur=2.0)\n"
              "ctx.set_reach(m)\n"
              "api.glaze(cv, m, (0.65, 0.60, 0.50), a=0.5, seed=201)")
    base = np.load(s.checkpoint_path(1))
    # L2 "top": last in the log, no canvas-reading batches anywhere.
    add_batch(s, "wash", "top",
              "m = api.ellipse_mask(800, 500, 420, 260, blur=6.0)\n"
              "ctx.set_reach(m)\n"
              "api.glaze(cv, m, (0.55, 0.65, 0.45), a=0.5, seed=301)")
    add_batch(s, "body", "top",
              "m = api.ellipse_mask(1500, 800, 300, 200, blur=4.0)\n"
              "api.gouache(cv, m, (0.45, 0.35, 0.25), op=0.8, seed=401)")
    add_batch(s, "line", "top",
              "ink = ctx.new_ink()\n"
              "ink.line([(600, 600), (900, 620), (1200, 600)], w0=3.0)\n"
              "ink.dot(1000, 700, 5)")
    return s, base


def test_hidden_trailing_layer_equals_previous_checkpoint(workdir):
    s, base = _two_layer_project(workdir)
    s.layer_toggle("top")  # flips visible -> False
    assert np.array_equal(s.replay(), base)


def test_ghost_zero_equals_hidden(workdir):
    s, base = _two_layer_project(workdir)
    s.layer_toggle("top")
    hidden = s.replay()
    s.layer_toggle("top", ghost=0.0)  # visible=True, ghost=0.0
    ghost_zero = s.replay()
    assert np.array_equal(ghost_zero, hidden)
    assert np.array_equal(ghost_zero, base)


def test_ghost_half_differs_and_view_is_not_state(workdir):
    s, base = _two_layer_project(workdir)
    full_view = s.replay()
    checkpoint = np.load(s.checkpoint_path(len(s.batches) - 1))

    s.layer_toggle("top", ghost=0.0)
    ghost_zero = s.replay()
    s.layer_toggle("top", ghost=0.5)
    ghost_half = s.replay()
    assert not np.array_equal(ghost_half, ghost_zero)
    assert not np.array_equal(ghost_half, base)

    # Checkpoints are untouched by view changes; resetting the view restores
    # the full painting exactly.
    assert np.array_equal(np.load(s.checkpoint_path(len(s.batches) - 1)), checkpoint)
    s.layer_toggle("top", ghost=1.0)
    assert np.array_equal(s.replay(), full_view)
