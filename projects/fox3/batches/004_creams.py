"""004_creams — the bone bib: one pale family, mouth to chest. Layer: coat.

The white markings are NOT white paper: they are a warm bone family in three
thin glazes (0.30 / 0.25 / 0.20), so they build body and read as paint on a
fox, never as sticker-white cut-outs. face_cream, muzzle_white, chin_cheek,
bib and chest are treated as ONE mask -- the pale mass must read continuous
from the mouth down the throat to the chest, and the glazes must stop dead at
the mask edges (a bleed past them is the paper-merge defect). The eye and the
nose stay bare paper for the stage-III face work. Two faint shadow_warm
passes give the family form instead of paste: one under the jaw/cheek, one
along the bib's lower points where the cream meets the red.
"""

import numpy as np

from kerros import api

from geometry import fox_masks

LAYER = "coat"

CREAM_BONE = (0.871, 0.839, 0.788)   # bone, not paper
SHADOW_WARM = (0.480, 0.390, 0.300)  # form shadow under the creams


def commands(ctx):
    m = fox_masks()

    # one pale family, mouth -> chest
    pale = np.maximum.reduce([m["face_cream"], m["muzzle_white"],
                              m["chin_cheek"], m["bib"], m["chest"]])
    # eye and nose stay bare paper
    pale = pale * (1.0 - m["eye"]) * (1.0 - m["nose"])

    # ---- 1-3) the bone, built in three thin glazes
    api.glaze(cv, pale, CREAM_BONE, a=0.30, edge=0.45, edge_w=8.0,
              gran=0.22, bloom=0.08, bloom_scale=90,
              wob=6.0, wob_scale=90, seed=431)
    api.glaze(cv, pale, CREAM_BONE, a=0.25, edge=0.45, edge_w=8.0,
              gran=0.20, bloom=0.08, bloom_scale=90,
              wob=6.0, wob_scale=90, seed=432)
    # third pass, the front face of the family (muzzle/bib/chest) only, so
    # the outer edges stay light and the mass turns toward the viewer
    front = np.maximum.reduce([m["muzzle_white"], m["bib"], m["chest"]])
    front = front * (1.0 - m["eye"]) * (1.0 - m["nose"])
    api.glaze(cv, front, CREAM_BONE, a=0.20, edge=0.45, edge_w=10.0,
              gran=0.18, bloom=0.08, bloom_scale=90,
              wob=6.0, wob_scale=90, seed=433)

    # ---- 4) under the jaw/cheek: a faint warm shadow so the cheek sits ON
    #         the head instead of pasted onto it
    under_jaw = np.maximum(m["chin_cheek"], m["bib"]) \
        * np.clip((Y - 680.0) / 90.0, 0.0, 1.0) \
        * np.clip((880.0 - Y) / 110.0, 0.0, 1.0)
    api.glaze(cv, under_jaw, SHADOW_WARM, a=0.15, edge=0.3, edge_w=14.0,
              gran=0.15, bloom=0.08, bloom_scale=80,
              wob=5.0, wob_scale=70, seed=434)

    # ---- 5) the bib's lower points, fainter still: the cream meets the red
    #         through a soft warm edge
    bib_low = m["bib"] * np.clip((Y - 830.0) / 90.0, 0.0, 1.0)
    api.glaze(cv, bib_low, SHADOW_WARM, a=0.15, edge=0.25, edge_w=12.0,
              gran=0.15, bloom=0.08, bloom_scale=80,
              wob=4.0, wob_scale=60, seed=435)

    ctx.log("creams: one bone family (face_cream+muzzle_white+chin_cheek+bib+"
            "+chest) in .30/.25/.20 glazes, third pass on the front mass only; "
            "eye/nose cut bare; shadow_warm .15 under the jaw and .15 on the "
            "bib's lower points")
