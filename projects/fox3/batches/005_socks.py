"""005_socks — stockings, paw cores, ear cups and the black brush tip.
Layer: socks.

The fox's darks: four stockings from their SOCK_Y cuts down, each slightly
deeper toward the paw; near-black paw cores; the inner ear cups (an ellipse
inside each ear mask, pulled toward the base) with a thin dark band along the
outer edge so the far ear reads as a dark blade while the near ear keeps a
pale front rim; and the brush tip, painted last. The thin light gap between
the tip and the near hind stocking is pre-built geometry -- it is CHECKED
numerically after the paint, because dark-on-dark merge is this pair's #2
difficulty. The eye and the nose stay untouched: they are stage-III face
work.
"""

import numpy as np

from kerros import api

from geometry import fox_masks, SOCK_Y

LAYER = "socks"

NEAR_BLACK = (0.114, 0.118, 0.090)
PAW_Y = {"ff": 1240.0, "fn": 1240.0, "hf": 1210.0, "hn": 1210.0}


def _stocking(mask, key):
    """Stocking mask, a touch deeper as it approaches the paw."""
    ramp = 0.75 + 0.25 * np.clip((Y - SOCK_Y[key]) / (PAW_Y[key] - SOCK_Y[key]),
                                 0.0, 1.0)
    return mask * ramp


def _cup(m, mask_name, cx, cy, rx, ry, ang):
    """Inner ear cup: an ellipse inside the ear mask, centroid pulled to the base."""
    return np.clip(m[mask_name], 0.0, 1.0) * api.ellipse_mask(
        cx, cy, rx, ry, ang=ang, blur=3.0)


def commands(ctx):
    m = fox_masks()

    # ---- 1-4) the four stockings, cut at their own SOCK_Y lines
    api.glaze(cv, _stocking(m["sock_hn"], "hn"), NEAR_BLACK, a=0.70,
              edge=0.25, edge_w=6.0, gran=0.2, bloom=0.06, bloom_scale=60,
              wob=3.0, wob_scale=40, seed=441)
    api.glaze(cv, _stocking(m["sock_hf"], "hf"), NEAR_BLACK, a=0.70,
              edge=0.25, edge_w=6.0, gran=0.2, bloom=0.06, bloom_scale=60,
              wob=3.0, wob_scale=40, seed=442)
    api.glaze(cv, _stocking(m["sock_fn"], "fn"), NEAR_BLACK, a=0.70,
              edge=0.25, edge_w=6.0, gran=0.2, bloom=0.06, bloom_scale=60,
              wob=3.0, wob_scale=40, seed=443)
    api.glaze(cv, _stocking(m["sock_ff"], "ff"), NEAR_BLACK, a=0.70,
              edge=0.25, edge_w=6.0, gran=0.2, bloom=0.06, bloom_scale=60,
              wob=3.0, wob_scale=40, seed=444)

    # ---- 5) paw cores, all four in one pass
    paws = np.maximum.reduce([m["paw_ff"], m["paw_fn"],
                              m["paw_hf"], m["paw_hn"]])
    api.glaze(cv, paws, NEAR_BLACK, a=0.85, edge=0.2, edge_w=4.0,
              gran=0.15, bloom=0.05, bloom_scale=40,
              wob=2.0, wob_scale=30, seed=445)

    # ---- 6) inner ear cups: ellipses inside the ear masks, pulled to the base
    #         near ear (front): bbox x933-1011 y468-556 -- a narrow upright cup
    near_cup = _cup(m, "ear_near", 972.0, 526.0, 20.0, 26.0, ang=-8.0)
    #         far ear (back): bbox x1003-1126 y470-595 -- a longer blade
    far_cup = _cup(m, "ear_far", 1066.0, 552.0, 30.0, 42.0, ang=-14.0)
    api.glaze(cv, np.maximum(near_cup, far_cup), NEAR_BLACK, a=0.70,
              edge=0.2, edge_w=5.0, gran=0.18, bloom=0.06, bloom_scale=50,
              wob=3.0, wob_scale=40, seed=446)

    # ---- 7) the far ear as a dark BLADE: a soft near_black veil over the
    #         whole ear, deepening toward the tip (the taste target's dark ear)
    far_blade = m["ear_far"] * np.clip((600.0 - Y) / 70.0, 0.0, 1.0)
    api.glaze(cv, far_blade, NEAR_BLACK, a=0.30, edge=0.25, edge_w=8.0,
              gran=0.18, bloom=0.08, bloom_scale=60,
              wob=4.0, wob_scale=50, seed=447)

    # ---- 8) outer ear edges: thin bands toward each tip; the near ear keeps
    #         its pale front rim, the far ear closes to a blade
    near_edge = (m["ear_near"] * (1.0 - near_cup)
                 * np.clip((530.0 - Y) / 40.0, 0.0, 1.0))
    far_edge = (m["ear_far"] * (1.0 - far_cup)
                * np.clip((585.0 - Y) / 45.0, 0.0, 1.0))
    api.glaze(cv, near_edge, NEAR_BLACK, a=0.45, edge=0.2, edge_w=5.0,
              gran=0.18, bloom=0.06, bloom_scale=50,
              wob=3.0, wob_scale=40, seed=448)
    api.glaze(cv, far_edge, NEAR_BLACK, a=0.55, edge=0.2, edge_w=5.0,
              gran=0.18, bloom=0.06, bloom_scale=50,
              wob=3.0, wob_scale=40, seed=449)

    # ---- 9) the brush tip, last: the black cap on the tail
    api.glaze(cv, m["tail_tip"], NEAR_BLACK, a=0.85, edge=0.12, edge_w=10.0,
              gran=0.2, bloom=0.08, bloom_scale=70,
              wob=4.0, wob_scale=50, seed=449)

    ctx.log("socks: 4 stockings near_black .70 (per-leg ramp .75->1 toward "
            "the paw), paw cores .85, inner ear cups .70, far ear blade "
            "veil .30, outer ear edge bands .45/.55, brush tip .85 last")
