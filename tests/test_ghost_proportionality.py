"""§12.5 — ghost proportionality: ghosting == pre-multiplied op values."""

from __future__ import annotations

import numpy as np

from helpers import add_batch

from kerros import engine
from kerros.session import Session

G = 0.5


def _build(root, scale):
    """One project whose layer 'g' paints every command type at op*scale."""
    s = Session.create(root)
    add_batch(s, "glaze", "g",
              "m = api.poly_mask([(200, 200), (2200, 260), (2100, 900), (300, 860)], blur=8.0)\n"
              "ctx.set_reach(m)\n"
              "api.glaze(cv, m, (0.70, 0.78, 0.88), a=%r, seed=101)" % (0.25 * scale))
    add_batch(s, "gouache", "g",
              "m = api.ellipse_mask(700, 500, 260, 180, blur=5.0)\n"
              "api.gouache(cv, m, (0.55, 0.35, 0.25), op=%r, seed=201)" % (0.8 * scale))
    add_batch(s, "screen", "g",
              "m = api.ellipse_mask(1600, 700, 300, 200, blur=8.0)\n"
              "api.screen(cv, m, (1.0, 0.95, 0.80), op=%r, seed=301)" % (0.6 * scale))
    add_batch(s, "ink", "g",
              "ink = ctx.new_ink()\n"
              "ink.line([(300, 1100), (700, 1080), (1100, 1110)], w0=3.0)\n"
              "ctx.apply_ink(ink, op=%r)" % (0.9 * scale))
    add_batch(s, "pencil", "g",
              "pen = ctx.new_pencil()\n"
              "pen.stroke('contour', [(1300, 1100), (1700, 1080), (2100, 1100)], w=1.5)\n"
              "ctx.apply_pencil(pen, 'contour', (0.30, 0.27, 0.24), op=%r,\n"
              "                 mode='multiply', grain=0.15)" % (0.7 * scale))
    return s


def test_ghost_equals_premultiplied_values(workdir):
    ghosted = _build(workdir / "ghosted", scale=1.0)
    ghosted.layer_toggle("g", ghost=G)
    ghost_view = ghosted.replay()

    twin = _build(workdir / "twin", scale=G)
    full_view = twin.replay()

    assert np.array_equal(ghost_view, full_view), (
        "ghosting must be the exact linear alpha blend, not an approximation")

    # Informational only (SPEC §12.5/§2.1): the glaze 1.6 density clip is the
    # one place where a scaled-a glaze stops being an exact linear blend.
    # With a <= 1.0 the clip never fires; the printed number is a sentinel.
    paper = engine.new_canvas()
    predicted = G * full_view.astype(np.float64) + (1.0 - G) * paper.astype(np.float64)
    drift = np.abs(ghost_view.astype(np.float64) - predicted).max(axis=2)
    clip_fraction = float(np.mean(drift > 1e-4))
    print("blend-drift pixel fraction (glaze clip indicator): %.6f" % clip_fraction)
