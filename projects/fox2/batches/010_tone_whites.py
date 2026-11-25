"""010_tone_whites — face gate fix: warm the face whites toward cream. Layer: coat."""

import numpy as np

from geometry import fox_masks, reach
from kerros import api

LAYER = "coat"


def commands(ctx):
    m = fox_masks()
    # face gate finding (2026-11-25): the face whites (muzzle_white + bib)
    # sit as stark paper and fragment the face; the reference's whites are
    # warm cream with soft fur boundaries. One light warm glaze over the
    # FACE whites only (brow_snow/tail_tip stay pure paper), pre-light.
    face_whites = np.minimum(
        np.maximum(m["muzzle_white"], m["bib"]),
        np.maximum(m["head"], m["neck"]),
    )
    ctx.set_reach(reach(np.maximum(m["head"], m["neck"])))
    api.glaze(cv, face_whites, (0.85, 0.62, 0.42), a=0.18, seed=301, gran=0.3)
    ctx.set_reach(None)
    ctx.log("face gate fix: light warm tone over the face whites (cream, "
            "not stark paper); brow_snow/tail_tip untouched")
