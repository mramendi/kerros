"""012_backrim — back-rim light-catch along the coat topline. Layer: fur.

ONE screen pass riding the gate-approved back band of accepted 008_fur: the
pale warm rim the reference shows where light catches the top edge of the
coat — narrow, brightest over the rump/hip, narrowing forward, gone under
the neck. Head, ears and creams are cut; the strip narrows with the Y ramp
and the X ramp fades it out by x=1050. Seed 541 literal (screen). Quiet by
design: a value bridge at whole-view scale, not a stripe.
"""

import numpy as np

from kerros import api

from geometry import body_coat, fox_masks

LAYER = "fur"

RIM = (0.86, 0.78, 0.64)


def commands(ctx):
    m = fox_masks()

    # warm pale rim: 008's back band (strongest y < 735) narrowed to a
    # topline strip (strongest y < 630), brightest toward the rump/hip
    rim = (body_coat()
           * (1.0 - m["head"])
           * (1.0 - np.maximum(m["ear_near"], m["ear_far"]))
           * (1.0 - np.maximum(np.maximum(m["bib"], m["face_cream"]),
                               m["muzzle_white"]))
           * np.clip((850.0 - Y) / 230.0, 0.0, 1.0)
           * np.clip((770.0 - Y) / 140.0, 0.0, 1.0)
           * np.clip((1050.0 - X) / 250.0, 0.0, 1.0))
    api.screen(cv, rim, col=RIM, op=0.32, seed=541)

    ctx.log("backrim: screen (0.86,0.78,0.64) op.32 seed 541 over 008 back "
            "band narrowed to topline; brightest rump/hip, fades by x=1050")
