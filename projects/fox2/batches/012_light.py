"""012_light — screen passes: warm back light, cool belly lift, tail rim.
Layer: light."""

import numpy as np

from geometry import body_minus_bib, fox_masks
from kerros import api

LAYER = "light"


def commands(ctx):
    m = fox_masks()
    coat = body_minus_bib()
    # warm ambient on the upper back (fox2's topline is higher than v1's)
    api.screen(cv, coat * np.clip((360.0 - Y) / 260.0, 0.0, 1.0),
               (1.0, 0.96, 0.86), op=0.16, seed=311)
    # cool lift in the shadow side (snow bounces blue light upward)
    api.screen(cv, coat * np.clip((Y - 560.0) / 280.0, 0.0, 1.0),
               (0.88, 0.93, 1.0), op=0.14, seed=312)
    # faint warm rim along the tail's grizzled saddle (fox2: saddle * tail)
    api.screen(cv, m["saddle"] * m["tail"], (0.97, 0.92, 0.82),
               op=0.10, seed=313)
    ctx.log("light: warm back, cool belly lift, tail rim — screens only")
