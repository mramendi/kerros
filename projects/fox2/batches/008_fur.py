"""008_fur — directional hair strokes: four hatch passes from v1's tuned
recipe + a fox2 haunch-softening fifth pass. Layer: fur."""

import numpy as np

from geometry import body_minus_bib, fox_masks
from kerros import api
from kerros.geometry import distance_field

LAYER = "fur"


def commands(ctx):
    m = fox_masks()
    coat = body_minus_bib()
    # back fur sweeps head -> tail (down-left), shortish and dense.
    # v1's band assumed v1's topline (y 292-432); fox2's topline is HIGHER
    # (crest y~95, arc down to y~215), so the band is re-anchored.
    ink = ctx.new_ink()
    api.hatch(ink, coat * np.clip((430.0 - Y) / 280.0, 0.0, 1.0),
              angle=153, spacing=6, length=48, w=1.1, jitter=0.5,
              seed=241, breaks=0.3)
    ctx.apply_ink(ink, col=(0.52, 0.26, 0.14), op=0.5)
    # flank/belly fur hangs down, lighter (snow-reflected light below)
    ink = ctx.new_ink()
    api.hatch(ink, coat * np.clip((Y - 500.0) / 280.0, 0.0, 1.0),
              angle=100, spacing=7, length=40, w=1.0, jitter=0.6,
              seed=242, breaks=0.4)
    ctx.apply_ink(ink, col=(0.72, 0.45, 0.26), op=0.45)
    # tail hairs run along the brush; also unifies the tail-root junction
    ink = ctx.new_ink()
    api.hatch(ink, m["tail"] * (1.0 - m["tail_tip"]), angle=127, spacing=6,
              length=58, w=1.2, jitter=0.5, seed=243, breaks=0.35)
    ctx.apply_ink(ink, col=(0.42, 0.32, 0.25), op=0.5)
    # bib edge: pale strokes inside the boundary, breaking the ellipse read
    band = np.clip(1.0 - np.abs(distance_field(m["bib"]) - 13.0) / 13.0,
                   0.0, 1.0)
    ink = ctx.new_ink()
    api.hatch(ink, band, angle=110, spacing=5, length=26, w=0.9,
              jitter=0.7, seed=244, breaks=0.5)
    ctx.apply_ink(ink, col=(0.76, 0.66, 0.58), op=0.4)
    # fox2-specific: haunch-softening pass, breaks the haunch disc's edge
    # into the flank (washes gate finding 2026-11-25: too-distinct dark disc)
    ink = ctx.new_ink()
    api.hatch(ink, m["haunch"] * coat, angle=100, spacing=6, length=40,
              w=1.0, jitter=0.6, seed=245, breaks=0.4)
    ctx.apply_ink(ink, col=(0.72, 0.45, 0.26), op=0.35)
    ctx.log("fur: back/flank/tail/bib-edge hatching (v1 recipe, literal "
            "seeds 241-244) + haunch-softening pass (seed 245)")
