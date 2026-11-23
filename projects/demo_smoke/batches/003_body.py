"""003_body — canopy body and the trunk's opaque body. Layer: body."""

from kerros import api
from kerros.geometry import demo_masks, distance_field

LAYER = "body"


def commands(ctx):
    masks = demo_masks()
    tree = masks["tree"]
    ctx.set_reach(distance_field(tree))
    api.glaze(cv, tree, (0.42, 0.50, 0.34), a=0.45, seed=301)
    ctx.set_reach(None)
    api.gouache(cv, masks["trunk"], (0.38, 0.28, 0.20), op=0.85, seed=302)
    core = api.ellipse_mask(1195, 640, 220, 150, blur=18.0) * tree
    api.gouache(cv, core, (0.34, 0.44, 0.29), op=0.30, seed=303)
    ctx.log("body: canopy glaze, trunk gouache, canopy core")
