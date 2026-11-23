"""000_foundation — pencil construction: horizon, canopy, trunk. Layer: underdrawing."""

from kerros import api
from kerros.geometry import demo_ink_paths

LAYER = "underdrawing"


def commands(ctx):
    horizon, canopy, trunk_left, trunk_right, _branch = demo_ink_paths()
    pen = ctx.new_pencil()
    pen.stroke("horizon", horizon[0], w=1.2)
    pen.stroke("canopy", canopy[0], w=1.0)
    pen.stroke("trunk", trunk_left[0], w=1.0)
    pen.stroke("trunk", trunk_right[0], w=1.0)
    ctx.log("construction: horizon + canopy + trunk")
