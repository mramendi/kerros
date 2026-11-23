"""005_light — reserved-light screens on canopy and ground. Layer: light."""

from kerros import api
from kerros.geometry import CANOPY, demo_masks

LAYER = "light"


def commands(ctx):
    masks = demo_masks()
    cx, cy, rx, ry = CANOPY
    hi = api.ellipse_mask(cx - rx * 0.30, cy - ry * 0.50,
                          rx * 0.46, ry * 0.34, blur=32.0)
    api.screen(cv, hi * masks["tree"], (1.0, 0.97, 0.84), op=0.36, seed=501)
    glint = api.poly_mask([(120, 980), (520, 960), (560, 1010), (150, 1030)], blur=26.0)
    api.screen(cv, glint, (1.0, 0.95, 0.78), op=0.26, seed=502)
    ctx.log("light: screen highlights (white is paper; light never covers paint)")
