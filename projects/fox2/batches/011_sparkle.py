"""011_sparkle — gouache whites: brow snow crust, eye/nose glints, back
flecks resting on fox2's painted back edge. Layer: sparkle."""

from geometry import fox_masks
from kerros import api

LAYER = "sparkle"


def commands(ctx):
    m = fox_masks()
    snow = (0.93, 0.94, 0.96)
    # the photo's snow crust sits on the brow (fox2's measured brow_snow)
    api.gouache(cv, m["brow_snow"], snow, op=0.75, seed=301)
    # eye glints: tiny crisp dots upper-left of each pupil
    api.gouache(cv, api.ellipse_mask(1846, 500, 3.0, 2.5, blur=0.8),
                (0.97, 0.97, 0.98), op=0.9, seed=302)
    api.gouache(cv, api.ellipse_mask(1974, 502, 3.0, 2.5, blur=0.8),
                (0.97, 0.97, 0.98), op=0.9, seed=303)
    # nose glint
    api.gouache(cv, api.ellipse_mask(1927, 606, 2.5, 2.0, blur=0.6),
                (0.9, 0.92, 0.95), op=0.85, seed=304)
    # snow flecks sampled along the topline (1407,127)->(1230,95)->(1027,177),
    # y seated on the PAINTED back edge: the ink guide runs above the coat's
    # soft wash edge on the left slope, so x stays on the guide and y follows
    # the measured mass edge (redo #1: 4/5 flecks had landed on bare paper).
    for (x, y, r), seed in (((1368, 92, 11), 305), ((1310, 106, 10), 306),
                            ((1250, 141, 9), 307), ((1200, 180, 8), 308),
                            ((1064, 222, 9), 309)):
        api.gouache(cv, api.ellipse_mask(x, y, r, r * 0.7, blur=2.0),
                    snow, op=0.55, seed=seed)
    ctx.log("sparkle: brow snow crust, eye/nose glints, topline flecks "
            "(y seated on the painted back edge)")
