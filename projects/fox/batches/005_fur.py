"""005_fur — directional hair strokes: four hatch passes, four regions.
Layer: fur."""

import numpy as np

from geometry import body_minus_bib, distance_field, fox_masks, reach
from kerros import api

LAYER = "fur"


def commands(ctx):
    m = fox_masks()
    coat = body_minus_bib()
    # back fur sweeps head -> tail (down-left), shortish and dense
    ink = ctx.new_ink()
    api.hatch(ink, coat * np.clip((560.0 - Y) / 300.0, 0.0, 1.0),
              angle=153, spacing=6, length=48, w=1.1, jitter=0.5,
              seed=241, breaks=0.3)
    ctx.apply_ink(ink, col=(0.52, 0.26, 0.14), op=0.5)
    # flank/belly fur hangs down, lighter (snow-reflected light below)
    ink = ctx.new_ink()
    api.hatch(ink, coat * np.clip((Y - 480.0) / 300.0, 0.0, 1.0),
              angle=100, spacing=7, length=40, w=1.0, jitter=0.6,
              seed=242, breaks=0.4)
    ctx.apply_ink(ink, col=(0.72, 0.45, 0.26), op=0.45)
    # tail hairs run along the brush
    ink = ctx.new_ink()
    api.hatch(ink, m["tail"] * (1.0 - m["tail_tip"]), angle=127, spacing=6,
              length=58, w=1.2, jitter=0.5, seed=243, breaks=0.35)
    ctx.apply_ink(ink, col=(0.42, 0.32, 0.25), op=0.5)
    # bib edge: pale strokes crossing the boundary, breaking the ellipse read
    band = np.clip(1.0 - np.abs(distance_field(m["bib"]) - 13.0) / 13.0,
                   0.0, 1.0)
    ink = ctx.new_ink()
    api.hatch(ink, band, angle=110, spacing=5, length=26, w=0.9,
              jitter=0.7, seed=244, breaks=0.5)
    ctx.apply_ink(ink, col=(0.76, 0.66, 0.58), op=0.4)
    ctx.log("fur: back/flank/tail/bib-edge hatching, four passes, "
            "directional per region")
