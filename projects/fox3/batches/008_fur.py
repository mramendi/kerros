"""008_fur — stage-III directional fur grain, six hatch passes. Layer: fur.

One fresh ink instance per pass: (1) warm dark back grain sweeping head→tail
over the coat above the mid-body, head and ears cut out; (2) vertical
flank/belly hang below the ribcage; (3) tail hairs running along the brush,
also seating the tail-root junction; (4) pale bone strokes on the bib
boundary that break the clean ellipse read without leaving the bib; (5)
taupe re-grain that re-integrates the haunch disc while keeping the rump the
palest body zone (MEM-038: appearance governs); (6) short crown strokes that
re-grain the accepted dome-right heal patch into temple fur shading — the
cream wedge is cut, and the Y ramp keeps the eye/nose masses clean. Seeds
501-506 literal. The committed ink contour and wash masses stay visible
through all strokes (line-and-wash).
"""

import numpy as np

from kerros import api
from kerros.geometry import distance_field

from geometry import body_coat, fox_masks

LAYER = "fur"

FUR_BACK = (0.52, 0.26, 0.14)
FUR_FLANK = (0.62, 0.38, 0.22)
FUR_TAIL = (0.45, 0.28, 0.18)
FUR_BIB = (0.74, 0.68, 0.60)
FUR_RUMP = (0.70, 0.55, 0.45)
FUR_CROWN = (0.55, 0.28, 0.15)


def commands(ctx):
    m = fox_masks()
    coat = body_coat()

    # 1) BACK grain: head->tail sweep down the warm back; head and ears cut,
    #    fading out below the topline band (region > 0.5 -> y < 735)
    back = (coat * (1.0 - m["head"])
            * (1.0 - np.maximum(m["ear_near"], m["ear_far"]))
            * np.clip((850.0 - Y) / 230.0, 0.0, 1.0))
    ink = ctx.new_ink()
    api.hatch(ink, back, angle=153, spacing=6, length=48, w=1.1,
              jitter=0.5, seed=501, breaks=0.3)
    ctx.apply_ink(ink, col=FUR_BACK, op=0.45)

    # 2) FLANK/BELLY hang: short vertical strokes below the ribcage
    #    (region > 0.5 -> y > 750)
    flank = (np.maximum(np.maximum(m["torso"], m["chest"]), m["neck"])
             * np.clip((Y - 620.0) / 260.0, 0.0, 1.0))
    ink = ctx.new_ink()
    api.hatch(ink, flank, angle=100, spacing=7, length=40, w=1.0,
              jitter=0.6, seed=502, breaks=0.4)
    ctx.apply_ink(ink, col=FUR_FLANK, op=0.40)

    # 3) TAIL brush: hairs run along the brush; unifies the root junction
    tail = m["tail"] * (1.0 - m["tail_tip"])
    ink = ctx.new_ink()
    api.hatch(ink, tail, angle=127, spacing=6, length=58, w=1.2,
              jitter=0.5, seed=503, breaks=0.35)
    ctx.apply_ink(ink, col=FUR_TAIL, op=0.45)

    # 4) BIB edge break: pale strokes 6.5-19.5 px inside the bib boundary
    #    (distance_field is inside-only), breaking the ellipse read
    bib_band = np.clip(1.0 - np.abs(distance_field(m["bib"]) - 13.0) / 13.0,
                       0.0, 1.0)
    ink = ctx.new_ink()
    api.hatch(ink, bib_band, angle=110, spacing=5, length=26, w=0.9,
              jitter=0.7, seed=504, breaks=0.5)
    ctx.apply_ink(ink, col=FUR_BIB, op=0.35)

    # 5) RUMP/HAUNCH re-grain: taupe grain inside the haunch disc only, so the
    #    rump stays the palest zone (if it darkens, lower op next round)
    rump = m["haunch"] * coat
    ink = ctx.new_ink()
    api.hatch(ink, rump, angle=100, spacing=6, length=40, w=1.0,
              jitter=0.6, seed=505, breaks=0.4)
    ctx.apply_ink(ink, col=FUR_RUMP, op=0.30)

    # 6) HEAD CROWN grain: short strokes re-grain the dome-right heal patch
    #    into temple fur shading (region > 0.5 -> y < 600, above the eye)
    crown = (m["head"]
             * (1.0 - np.maximum(m["face_cream"], m["muzzle_white"]))
             * np.clip((680.0 - Y) / 160.0, 0.0, 1.0))
    ink = ctx.new_ink()
    api.hatch(ink, crown, angle=150, spacing=6, length=30, w=0.9,
              jitter=0.6, seed=506, breaks=0.4)
    ctx.apply_ink(ink, col=FUR_CROWN, op=0.28)

    ctx.log("fur: 6 hatch passes (seeds 501-506) — back 153deg/op.45, "
            "flank 100deg/.40, tail 127deg/.45, bib-edge 110deg/.35, "
            "rump/haunch 100deg/.30, crown 150deg/.28")
