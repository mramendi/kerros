"""006_socks — leg darks (continuous, inside the leg masks), paw tips, tail
saddle, ear tips, grizzled rump. Layer: socks."""

import numpy as np

from geometry import body_minus_bib, fox_masks, ink_paths, reach
from kerros import api

LAYER = "socks"


def commands(ctx):
    m = fox_masks()
    coat = body_minus_bib()
    # whites stay paper (rule 4): the bib ellipse reaches down over the two
    # front legs' tops, so the sock darks are cut by it -- the legs emerge
    # from under the white chest instead of crossing it.
    off_bib = 1.0 - m["bib"]
    legs = np.maximum(np.maximum(m["leg_fl"], m["leg_fr"]),
                      np.maximum(m["leg_hn"], m["leg_hf"]))
    # 1) one continuous tone per leg: fades in below the knee, darkest at the
    #    paws, always inside the leg path (v1's lesson: no free-floating blobs).
    #    v1's band was Y 630-800 for sock tops at y~836 (start = top-206,
    #    span 170). fox2's socks sit at y 888-1095 (tops 888..975, mean 929),
    #    so the same relation gives start = 929-206 = 723, span 170.
    dark = np.clip((Y - 723.0) / 170.0, 0.0, 1.0) ** 1.4
    ctx.set_reach(reach(legs))
    api.glaze(cv, legs * dark * off_bib, (0.22, 0.15, 0.12), a=0.48,
              seed=231, gran=0.35)
    ctx.set_reach(None)
    # paw tips sink into the snow: v1 hand-built three paw ellipses; fox2 HAS
    # the four sock masks, so they ARE the paw tips, kept inside the legs.
    paws = np.maximum(np.maximum(m["sock_fn"], m["sock_ff"]),
                      np.maximum(m["sock_hn"], m["sock_hf"]))
    api.glaze(cv, paws * legs * off_bib, (0.13, 0.10, 0.09), a=0.5, seed=232)
    # 2) tail saddle (kept from v1): grizzled band along the brush. v1 had a
    #    tail_saddle mask; fox2 does not, so it is derived from the measured
    #    tail edges -- the midline between the spine (tail_top) and the true
    #    upper edge (tail_upper), thickened as v1 built its band.
    a = np.array(ink_paths()["tail_top"], np.float32)
    b = np.array(ink_paths()["tail_upper"], np.float32)
    mid = (a + b) / 2.0
    saddle = api.poly_mask(
        api.thick_path_poly([tuple(p) for p in mid], w0=110, w1=60), blur=10.0
    )
    saddle = saddle * m["tail"] * (1.0 - m["tail_tip"])
    ctx.set_reach(reach(m["tail"]))
    api.glaze(cv, saddle, (0.42, 0.34, 0.28), a=0.40, seed=223, gran=0.5)
    ctx.set_reach(None)
    # 3) ear tips (kept from v1). v1 had ear_tips/ear_tips_r masks; fox2 does
    #    not, so the tip zones are the top halves of the drawn ears, built as
    #    smaller ellipses and clipped to ear_l/ear_r so they cannot spill.
    tips = np.maximum(
        api.ellipse_mask(1790, 250, 52, 60, ang=-0.1, blur=8) * m["ear_l"],
        api.ellipse_mask(2060, 245, 56, 62, ang=0.12, blur=8) * m["ear_r"],
    )
    api.glaze(cv, tips, (0.20, 0.15, 0.13), a=0.42, seed=224)
    # 4) grizzled rump (kept from v1). v1's rump_zone has no fox2 twin; the
    #    haunch mass is the rump in this near-frontal pose, kept on the coat.
    rump = np.minimum(m["haunch"], coat)
    api.glaze(cv, rump, (0.45, 0.35, 0.28), a=0.30, seed=225, gran=0.5)
    ctx.log("socks: continuous leg darks inside the leg paths (fade 723-893, "
            "cut by the bib so the white chest stays paper), sock masks as "
            "paw tips, tail saddle on the derived midline, derived ear-tip "
            "zones, grizzled haunch")
