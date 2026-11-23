"""007_sparkle — gouache whites: forehead snow crust, eye glints, back flecks.
Layer: sparkle."""

import numpy as np

from geometry import fox_masks
from kerros import api

LAYER = "sparkle"


def commands(ctx):
    m = fox_masks()
    snow = (0.93, 0.94, 0.96)
    # the photo's snow crust sits on the forehead between the ears
    api.gouache(cv, m["forehead_snow"], snow, op=0.75, seed=301)
    # eye glints: tiny crisp dots upper-left of each pupil
    api.gouache(cv, api.ellipse_mask(1770, 309, 3.0, 2.5, blur=0.8),
                (0.97, 0.97, 0.98), op=0.9, seed=302)
    api.gouache(cv, api.ellipse_mask(1892, 304, 3.0, 2.5, blur=0.8),
                (0.97, 0.97, 0.98), op=0.9, seed=303)
    # nose glint
    api.gouache(cv, api.ellipse_mask(1850, 419, 2.5, 2.0, blur=0.6),
                (0.9, 0.92, 0.95), op=0.85, seed=304)
    # snow flecks along the back topline (photo detail)
    for (x, y, r), seed in (((1455, 296, 11), 305), ((1332, 314, 9), 306),
                            ((1204, 348, 10), 307), ((1108, 388, 8), 308),
                            ((1010, 424, 8), 309)):
        api.gouache(cv, api.ellipse_mask(x, y, r, r * 0.7, blur=2.0),
                    snow, op=0.55, seed=seed)
    ctx.log("sparkle: forehead snow crust, eye/nose glints, back flecks")
