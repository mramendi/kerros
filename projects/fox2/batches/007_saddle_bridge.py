"""007_saddle_bridge — washes gate fix: back saddle + tail-root bridge. Layer: coat."""

from geometry import body_minus_bib, fox_masks, reach
from kerros import api
import numpy as np

LAYER = "coat"


def commands(ctx):
    m = fox_masks()
    coat = body_minus_bib()
    # the photo's grizzle: ONE grey-brown mass, withers -> back -> tail top.
    # The saddle also seats the tail wash into the torso (root was a paper
    # gap: torso ellipse edge vs tail band root -- the v1 unseated-tail
    # defect class, caught at the washes gate 2026-11-25).
    grizzle = np.maximum(m["saddle"], m["root_bridge"]) * (1.0 - m["tail_tip"])
    grizzle = np.minimum(grizzle, np.maximum(coat, m["tail"] * (1.0 - m["tail_tip"])))
    ctx.set_reach(reach(np.maximum(m["torso"], m["tail"])))
    api.glaze(cv, grizzle, (0.55, 0.42, 0.32), a=0.30, seed=207, gran=0.5)
    ctx.set_reach(None)
    ctx.log("washes gate fix: saddle+root_bridge grizzle (v1 recipe colors), "
            "one mass withers->back->tail top; seats the tail root")
