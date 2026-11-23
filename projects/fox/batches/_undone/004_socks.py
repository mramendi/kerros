"""004_socks — black stockings, tail saddle, ear tips, grizzled rump. Layer: socks."""

import numpy as np

from geometry import body_minus_bib, fox_masks, reach
from kerros import api

LAYER = "socks"


def commands(ctx):
    m = fox_masks()
    legs = np.maximum(m["leg_fl"], np.maximum(m["leg_fr"], m["leg_bl"]))
    # 1) warm dark up the upper legs, fading in from mid-leg downward
    fade = np.clip((Y - 640.0) / 130.0, 0.0, 1.0) ** 1.2
    api.glaze(cv, legs * fade, (0.35, 0.22, 0.15), a=0.32, seed=221)
    # 2) the socks themselves: pooled near-black, wet edges
    ctx.set_reach(reach(m["socks"]))
    api.glaze(cv, m["socks"], (0.16, 0.12, 0.11), a=0.55, seed=222, gran=0.35)
    ctx.set_reach(None)
    # 3) tail saddle: the grizzled dark band along the brush's upper side
    saddle = np.minimum(m["tail_saddle"], m["tail"] * (1.0 - m["tail_tip"]))
    ctx.set_reach(reach(m["tail"]))
    api.glaze(cv, saddle, (0.42, 0.34, 0.28), a=0.40, seed=223, gran=0.5)
    ctx.set_reach(None)
    # 4) ear tips: dark rims at the tops
    api.glaze(cv, np.maximum(m["ear_tips"] * m["ear_l"],
                             m["ear_tips_r"] * m["ear_r"]),
              (0.20, 0.15, 0.13), a=0.42, seed=224)
    # 5) rump: the photo's rear is grizzled grey-brown, darker than the shoulder
    rump = np.minimum(m["rump_zone"], body_minus_bib())
    api.glaze(cv, rump, (0.45, 0.35, 0.28), a=0.30, seed=225, gran=0.5)
    ctx.log("socks: leg darks fade in, pooled stockings, tail saddle, "
            "ear tips, grizzled rump")
