"""003_coat — the warm body: red base built in two passes, shoulder push, head
crown, deliberate soft zoning (pale rump, terracotta flank), belly pool, tail
bands, upper-leg rust strips. Layer: coat.

The body is one continuous warm mass (body_coat() base, unioned with the neck
and the head so no mask-root gap opens at the shoulders), then zoned by the
photo truth rather than one flat colour: coat_red twice (0.5 then 0.3) as the
base build, coat_warm on the shoulder/neck, a reserved cream wedge kept bare
on the head, taupe_pale on the rump/haunch (palest body zone), a terracotta
flank strip knitting the two, a rust_deep belly pool where the body meets the
ground, the brush's dark upper/outer band and mid-rust band, and thin
rust_deep strips on the rear edges of the four upper legs (the near hind
leg's strip is the stage-I deferred paint decision). All boundaries soft --
no disc edges. Whites (bib/face wedge) and eye/nose stay bare paper for the
creams and the face work.
"""

import numpy as np

from kerros import api

from geometry import body_coat, fox_masks, SOCK_Y

LAYER = "coat"

COAT_RED = (0.776, 0.353, 0.180)    # body base
COAT_WARM = (0.804, 0.376, 0.157)   # shoulder/neck warmth push
TERRACOTTA = (0.682, 0.537, 0.431)  # flank strip between warm front and pale rump
TAUPE_PALE = (0.655, 0.565, 0.506)  # rump/haunch, palest body zone
NEAR_BLACK = (0.114, 0.118, 0.090)  # tail upper/outer band
RUST_DEEP = (0.550, 0.300, 0.180)   # tail middle, belly pool, leg strips


def _vert(y0, y1):
    """Soft 0->1 ramp across y0..y1 (blurred by the glaze's own edge)."""
    return np.clip((Y - y0) / float(y1 - y0), 0.0, 1.0)


def _leg_strip(mask, x0, x1, sock_y):
    """Thin strip on a leg's rear (low-x) edge, above its sock cut."""
    w = float(x1 - x0)
    band = np.clip((x0 + 0.30 * w - X) / (0.12 * w), 0.0, 1.0)
    return mask * band * np.clip((sock_y - Y) / 30.0, 0.0, 1.0)


def commands(ctx):
    m = fox_masks()

    # ---- the coat body: body_coat carries the whites subtraction; union the
    #      neck and head so the shoulders have no mask-root gap
    #      The union RE-introduces the whites body_coat had subtracted, so
    #      they are cut again explicitly: neck and head overlap the bib.
    base = np.maximum.reduce([body_coat(), m["neck"], m["head"], m["tail"]])
    # the head's cream wedge and the bib stay bare (creams batch owns them)
    for name in ("face_cream", "muzzle_white", "chin_cheek"):
        base = base * (1.0 - 0.92 * m[name])
    base = base * (1.0 - m["bib"])
    # eye and nose stay bare paper for the stage-III face work
    for name in ("eye", "nose"):
        base = base * (1.0 - m[name])

    # ---- 1-2) the red, built in two thin layers so the paper does not
    #         read through and the wash has body
    #      The rump holds some red back: taupe is a glaze (it can only
    #      darken), and the photo's rump is the PALEST body zone -- so the
    #      zone keeps less red, then taupe cools it without burying it.
    red_base = base * (1.0 - 0.22 * m["rump_pale"])
    api.glaze(cv, red_base, COAT_RED, a=0.50, edge=0.35, edge_w=10.0,
              gran=0.30, bloom=0.12, bloom_scale=140,
              wob=8.0, wob_scale=120, seed=411)
    api.glaze(cv, red_base, COAT_RED, a=0.30, edge=0.30, edge_w=10.0,
              gran=0.25, bloom=0.10, bloom_scale=140,
              wob=8.0, wob_scale=120, seed=412)

    # ---- 3) shoulder/neck warmth: the front of the body runs hotter
    shoulder = np.maximum(m["shoulder_warm"], m["neck"]) * base
    api.glaze(cv, shoulder, COAT_WARM, a=0.35, edge=0.4, edge_w=12.0,
              gran=0.25, bloom=0.10, bloom_scale=120,
              wob=8.0, wob_scale=100, seed=413)

    # ---- 4) head crown: its own red, cream wedge reserved
    crown = m["head"] * base
    api.glaze(cv, crown, COAT_RED, a=0.40, edge=0.35, edge_w=8.0,
              gran=0.25, bloom=0.10, bloom_scale=100,
              wob=6.0, wob_scale=90, seed=414)

    # ---- 5) rump zoning: the palest zone of the body (deliberate boundary,
    #         soft -- a hard disc edge is the disc-seams defect)
    rump = m["rump_pale"] * base * np.clip((1000.0 - Y) / 180.0, 0.0, 1.0)
    api.glaze(cv, rump, TAUPE_PALE, a=0.40, edge=0.12, edge_w=24.0,
              gran=0.18, bloom=0.08, bloom_scale=150,
              wob=9.0, wob_scale=130, seed=415)

    # ---- 6) flank strip: terracotta between the warm front and the pale rump
    flank = base * np.clip((X - 330.0) / 70.0, 0.0, 1.0) \
                 * np.clip((640.0 - X) / 90.0, 0.0, 1.0) \
                 * _vert(760.0, 880.0)
    api.glaze(cv, flank, TERRACOTTA, a=0.35, edge=0.3, edge_w=16.0,
              gran=0.20, bloom=0.15, bloom_scale=140,
              wob=8.0, wob_scale=110, seed=416)

    # ---- 7) belly pool: where the body meets the ground
    pool = base * _vert(950.0, 1120.0)
    api.glaze(cv, pool, RUST_DEEP, a=0.25, edge=0.2, edge_w=14.0,
              gran=0.20, bloom=0.12, bloom_scale=120,
              wob=6.0, wob_scale=90, seed=417)

    # ---- 8) tail: dark upper/outer band near the root (soft edge)
    tail_top = m["tail"] * np.clip((830.0 - Y) / 45.0, 0.0, 1.0)
    api.glaze(cv, tail_top, NEAR_BLACK, a=0.35, edge=0.1, edge_w=22.0,
              gran=0.25, bloom=0.12, bloom_scale=110,
              wob=6.0, wob_scale=80, seed=418)

    # ---- 9) tail: middle rust band between the dark root and the black tip
    tail_mid = m["tail"] * np.clip((Y - 830.0) / 45.0, 0.0, 1.0) \
                        * np.clip((1010.0 - Y) / 45.0, 0.0, 1.0)
    api.glaze(cv, tail_mid, RUST_DEEP, a=0.30, edge=0.1, edge_w=22.0,
              gran=0.25, bloom=0.12, bloom_scale=110,
              wob=6.0, wob_scale=80, seed=419)

    # ---- 10) upper-leg rust strips on the rear (outer) edges, above the
    #          sock cuts -- the near hind leg's abutment with the brush
    api.glaze(cv, _leg_strip(m["leg_hn"], 215, 305, SOCK_Y["hn"]),
              RUST_DEEP, a=0.30, edge=0.3, edge_w=8.0,
              gran=0.2, wob=4.0, wob_scale=60, seed=420)
    api.glaze(cv, _leg_strip(m["leg_hf"], 275, 349, SOCK_Y["hf"]),
              RUST_DEEP, a=0.30, edge=0.3, edge_w=8.0,
              gran=0.2, wob=4.0, wob_scale=60, seed=421)
    api.glaze(cv, _leg_strip(m["leg_fn"], 596, 750, SOCK_Y["fn"]),
              RUST_DEEP, a=0.30, edge=0.3, edge_w=8.0,
              gran=0.2, wob=4.0, wob_scale=60, seed=422)
    api.glaze(cv, _leg_strip(m["leg_ff"], 724, 809, SOCK_Y["ff"]),
              RUST_DEEP, a=0.30, edge=0.3, edge_w=8.0,
              gran=0.2, wob=4.0, wob_scale=60, seed=423)

    ctx.log("coat: coat_red .50+.30 body (neck/head unioned, whites+eye/nose "
            "kept bare), coat_warm .35 shoulder, red .40 crown, taupe_pale "
            ".40 rump, terracotta .35 flank strip, rust_deep .25 belly "
            "pool, near_black .35 tail top + rust_deep .30 tail mid, "
            "rust_deep .30 rear-edge strips on all four upper legs")
