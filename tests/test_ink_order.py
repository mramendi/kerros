"""§12.9 — ink-order safety (R1): a disjoint later batch cannot shift ink."""

from __future__ import annotations

import numpy as np

from helpers import add_batch

from kerros import engine
from kerros.session import Session

# Region RA (ink): x in 100..1000, y in 250..650.
# Region RB (glaze): x >= 1400 — disjoint, far from RA.
A_BODY = """
ink = ctx.new_ink()
ink.line([(200, 400), (600, 380), (900, 410)], w0=7.0)
ink.dot(500, 500, 6)
"""

B_BODY = """
m = api.poly_mask([(1400, 200), (2350, 180), (2380, 1100), (1450, 1120)], blur=10.0)
ctx.set_reach(m)
api.glaze(cv, m, (0.70, 0.70, 0.60), a=0.5, seed=301)
"""

CROP = (slice(250, 650), slice(100, 1000))
B_CROP = (slice(700, 1000), slice(1500, 2300))


def _build(root, order):
    s = Session.create(root)
    for kind in order:
        if kind == "A":
            add_batch(s, "ink", "ink", A_BODY)
        else:
            add_batch(s, "wash", "sky", B_BODY)
    return np.load(s.checkpoint_path(1))


def test_batch_order_does_not_shift_ink_geometry(workdir):
    ab = _build(workdir / "ab", ["A", "B"])
    ba = _build(workdir / "ba", ["B", "A"])

    # Both succeeded (reaching here means both accepted).  In RA, nothing
    # covers A's marks in either log, so the crop must be bit-identical.
    assert np.array_equal(ab[CROP], ba[CROP])

    # Sanity: B really painted (the logs are not degenerate no-ops).
    paper = engine.new_canvas()
    assert not np.array_equal(ab[B_CROP], paper[B_CROP])
    assert np.array_equal(ab[B_CROP], ba[B_CROP])
