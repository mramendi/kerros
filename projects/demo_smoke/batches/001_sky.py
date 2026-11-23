"""001_sky — cold graded sky wash, warm near the horizon. Layer: sky."""

import numpy as np

from kerros import api
from kerros.geometry import demo_masks, distance_field

LAYER = "sky"


def commands(ctx):
    sky = demo_masks()["sky"]
    xx = np.linspace(0.0, 1.0, api.W, dtype=np.float32)[None, :]
    light = np.repeat(xx, api.H, axis=0)
    ctx.set_reach(distance_field(sky))
    api.glaze(cv, sky, (0.78, 0.85, 0.94), a=0.55, seed=101, wob=4.0)
    ctx.set_reach(None)
    api.glaze(cv, sky, (0.70, 0.80, 0.90), a=0.30, seed=102,
              light=light, light_k=0.35)
    ctx.log("sky: two cold glazes; the first dries inside the sky's distance field")
