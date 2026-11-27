"""009_edgeres — sock-top feathering + leg articulation, four edge resolves.
Layer: fur.

The accepted stockings are BAND CUTS on the leg spines: straight horizontal
sock tops that read as hard boundaries. Two rust-grain hatch passes feather
them (rust hairs crossing the cut, not a new band), and two quiet shadow_warm
glazes place the articulation hints the reference shows: the hock tick on the
hind pair (a .12) and a quieter elbow/knee hint on the front pair (a .10).
Seeds 511-514 literal. No ink, no gouache, no geometry edits: rust hairs only
where the legs already are, and the paws stay untouched.
"""

import numpy as np

from kerros import api

from geometry import fox_masks

LAYER = "fur"

FUR_SOCK = (0.60, 0.38, 0.24)
SHADOW_WARM = (0.480, 0.390, 0.300)


def commands(ctx):
    m = fox_masks()

    # 1) SOCK-TOP feather, front pair: rust hairs across the fn/ff cuts
    #    (SOCK_Y fn=1085, ff=1090; feather band centred y=1087)
    front = (np.maximum(m["leg_fn"], m["leg_ff"])
             * np.clip(1.0 - np.abs(Y - 1087.0) / 40.0, 0.0, 1.0))
    ink = ctx.new_ink()
    api.hatch(ink, front, angle=95, spacing=5, length=22, w=0.9,
              jitter=0.7, seed=511, breaks=0.5)
    ctx.apply_ink(ink, col=FUR_SOCK, op=0.35)

    # 2) SOCK-TOP feather, hind pair: same on the hn/hf cuts
    #    (SOCK_Y hn=1070, hf=1075; feather band centred y=1072)
    hind = (np.maximum(m["leg_hn"], m["leg_hf"])
            * np.clip(1.0 - np.abs(Y - 1072.0) / 40.0, 0.0, 1.0))
    ink = ctx.new_ink()
    api.hatch(ink, hind, angle=95, spacing=5, length=22, w=0.9,
              jitter=0.7, seed=512, breaks=0.5)
    ctx.apply_ink(ink, col=FUR_SOCK, op=0.35)

    # 3) HOCK tick: quiet warm value tick at the hind articulation (y~1030)
    hock = (np.maximum(m["leg_hn"], m["leg_hf"])
            * np.clip(1.0 - np.abs(Y - 1030.0) / 45.0, 0.0, 1.0))
    api.glaze(cv, hock, SHADOW_WARM, a=0.12, seed=513)

    # 4) ELBOW/KNEE hint: even quieter tick on the front legs (y~1000)
    elbow = (np.maximum(m["leg_fn"], m["leg_ff"])
             * np.clip(1.0 - np.abs(Y - 1000.0) / 40.0, 0.0, 1.0))
    api.glaze(cv, elbow, SHADOW_WARM, a=0.10, seed=514)

    ctx.log("edgeres: sock-top feather front (95deg/seed511) + hind "
            "(seed512), fur_sock .35; hock ticks glaze .12 (seed513); "
            "elbow/knee hint glaze .10 (seed514)")
