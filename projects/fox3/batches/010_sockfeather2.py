"""010_sockfeather2 — sock-top feather, stronger pass concentrated at the cut.
Layer: fur.

Relay A's feather (seeds 511/512, op .35, length 22, band +-40 px) softened
the stocking cuts but they still read near-straight at 1:1. Fix forward with a
stronger pass concentrated at the boundary and crossing it steeply: longer
fur_sock hairs (length 34, band +-20 px, angle 85) that START on the leg above
the cut and tail across it, front pair then hind pair. Then two thin
shadow_warm glazes (a .08) just above each cut -- a band on the leg side only,
fading to zero at both its edges -- so the fur darkens toward the boot and the
value step knocks back. Seeds 521-524 literal. Leg masks only: socks, paws
and tail_tip are untouched. Redo note: the raw hn/hf band overlaps the tail
tip's dark corner (tail_tip ∩ band, x ~226-265); a 5 px dilation of tail_tip
is subtracted from both hind regions so no hair or glaze reaches the tail --
the tail/sock light gap must survive at 0 changed px.
"""

import numpy as np

from kerros import api

import geometry

LAYER = "fur"

FUR_SOCK = (0.60, 0.38, 0.24)
SHADOW_WARM = (0.480, 0.390, 0.300)


def commands(ctx):
    m = geometry.fox_masks()

    # 1) FRONT sock tops (SOCK_Y fn=1085, ff=1090): rust hairs across y ~1087
    front = (np.maximum(m["leg_fn"], m["leg_ff"])
             * np.clip(1.0 - np.abs(Y - 1087.0) / 20.0, 0.0, 1.0))
    ink = ctx.new_ink()
    api.hatch(ink, front, angle=85, spacing=4, length=34, w=1.1,
              jitter=0.75, breaks=0.55, seed=521)
    ctx.apply_ink(ink, col=FUR_SOCK, op=0.45)

    # 2) HIND sock tops (SOCK_Y hn=1070, hf=1075): same pass, cut at y ~1072.
    #    The near hind leg mask overlaps the tail tip's dark corner, so both
    #    hind regions subtract a 5 px dilation of tail_tip (keeps the light
    #    gap between tail and sock: 0 changed px on tail_tip).
    tail_guard = np.clip(5.0 * np.maximum.reduce(
        [np.roll(np.roll(m["tail_tip"], dy, 0), dx, 1)
         for dy in (-5, 0, 5) for dx in (-5, 0, 5)]), 0.0, 1.0)
    off_tail = 1.0 - tail_guard
    hind = (np.maximum(m["leg_hn"], m["leg_hf"]) * off_tail
            * np.clip(1.0 - np.abs(Y - 1072.0) / 20.0, 0.0, 1.0))
    ink_hind = ctx.new_ink()
    api.hatch(ink_hind, hind, angle=85, spacing=4, length=34, w=1.1,
              jitter=0.75, breaks=0.55, seed=522)
    ctx.apply_ink(ink_hind, col=FUR_SOCK, op=0.45)

    # 3) FRONT pre-shadow above the cut: thin warm band y 1042-1085 on the
    #    leg side only, ramping up from y 1042 and fading out at the cut
    front_sh = (np.maximum(m["leg_fn"], m["leg_ff"])
                * np.clip((1085.0 - Y) / 14.0, 0.0, 1.0)
                * np.clip((Y - 1042.0) / 14.0, 0.0, 1.0))
    api.glaze(cv, front_sh, SHADOW_WARM, a=0.08, seed=523)

    # 4) HIND pre-shadow above the cut: same band shape, y 1028-1070,
    #    off the tail tip as well
    hind_sh = (np.maximum(m["leg_hn"], m["leg_hf"]) * off_tail
               * np.clip((1070.0 - Y) / 14.0, 0.0, 1.0)
               * np.clip((Y - 1028.0) / 14.0, 0.0, 1.0))
    api.glaze(cv, hind_sh, SHADOW_WARM, a=0.08, seed=524)

    ctx.log("sockfeather2: front sock-top feather (85 deg/len 34/seed 521) + "
            "hind (seed 522), fur_sock .45; pre-shadow glazes .08 above the "
            "cuts (seed 523 front / seed 524 hind); hind regions carry a 5 px "
            "tail_tip guard (redo: raw band touched the tail's dark corner)")
