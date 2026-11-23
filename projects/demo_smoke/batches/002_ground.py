"""002_ground — warm ground wash and a darker field band. Layer: ground."""

from kerros import api
from kerros.geometry import demo_masks, distance_field

LAYER = "ground"


def commands(ctx):
    ground = demo_masks()["ground"]
    ctx.set_reach(distance_field(ground))
    api.glaze(cv, ground, (0.72, 0.70, 0.54), a=0.62, seed=201)
    ctx.set_reach(None)
    band = api.poly_mask([(-20, 900), (2420, 880), (2420, 980), (-20, 1000)], blur=30.0)
    api.glaze(cv, band * ground, (0.56, 0.58, 0.40), a=0.48, seed=202)
    ctx.log("ground: ochre wash plus a soft far-field band")
