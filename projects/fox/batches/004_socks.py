"""004_socks — leg darks (v2: continuous, inside the leg masks), tail saddle,
ear tips, grizzled rump. Layer: socks."""

import numpy as np

from geometry import body_minus_bib, fox_masks, reach
from kerros import api

LAYER = "socks"


def commands(ctx):
    m = fox_masks()
    legs = np.maximum(m["leg_fl"], np.maximum(m["leg_fr"], m["leg_bl"]))
    # 1) one continuous tone per leg: fades in below the knee, darkest at the
    #    paws, always inside the leg path (v1's lesson: no free-floating blobs)
    dark = np.clip((Y - 630.0) / 170.0, 0.0, 1.0) ** 1.4
    ctx.set_reach(reach(legs))
    api.glaze(cv, legs * dark, (0.22, 0.15, 0.12), a=0.48, seed=231,
              gran=0.35)
    ctx.set_reach(None)
    # paw tips sink into the snow: deepen just the ends
    paws = api.ellipse_mask(1692, 895, 38, 44, blur=8)
    paws = np.maximum(paws, api.ellipse_mask(1798, 878, 36, 42, blur=8))
    paws = np.maximum(paws, api.ellipse_mask(1182, 898, 40, 46, blur=8))
    api.glaze(cv, paws * legs, (0.13, 0.10, 0.09), a=0.5, seed=232)
    # 2) tail saddle (kept from v1): grizzled band along the brush's upper side
    saddle = np.minimum(m["tail_saddle"], m["tail"] * (1.0 - m["tail_tip"]))
    ctx.set_reach(reach(m["tail"]))
    api.glaze(cv, saddle, (0.42, 0.34, 0.28), a=0.40, seed=223, gran=0.5)
    ctx.set_reach(None)
    # 3) ear tips (kept from v1)
    api.glaze(cv, np.maximum(m["ear_tips"] * m["ear_l"],
                             m["ear_tips_r"] * m["ear_r"]),
              (0.20, 0.15, 0.13), a=0.42, seed=224)
    # 4) grizzled rump (kept from v1)
    rump = np.minimum(m["rump_zone"], body_minus_bib())
    api.glaze(cv, rump, (0.45, 0.35, 0.28), a=0.30, seed=225, gran=0.5)
    ctx.log("socks v2: continuous leg darks inside the leg paths, paw tips "
            "deepened; saddle/tips/rump re-run with identical seeds")
