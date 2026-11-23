"""002_body — the orange coat: glaze-built, whites kept as paper. Layer: coat."""

from geometry import body_minus_bib, fox_masks, reach
from kerros import api

LAYER = "coat"


def commands(ctx):
    m = fox_masks()
    coat = body_minus_bib()
    # 1) flat toning of the whole coat: light sienna base
    api.glaze(cv, coat, (0.82, 0.52, 0.28), a=0.35, seed=201, wob=4.0)
    # 2) structural darks first: belly/shadow-side pooling, wide and cool
    ctx.set_reach(reach(m["body"]))
    api.glaze(cv, coat, (0.62, 0.36, 0.20), a=0.30, seed=202, gran=0.45)
    ctx.set_reach(None)
    # 3) saturation body: richer orange through the shoulder and rump
    ctx.set_reach(reach(m["body"]))
    api.glaze(cv, coat, (0.72, 0.34, 0.16), a=0.32, seed=203, gran=0.4)
    ctx.set_reach(None)
    # 4) neck/head warmth, slightly redder (photo: the head is the most red)
    ctx.set_reach(reach(m["neck"]))
    api.glaze(cv, m["neck"], (0.75, 0.30, 0.18), a=0.28, seed=204)
    ctx.set_reach(None)
    api.glaze(cv, m["head"], (0.75, 0.30, 0.18), a=0.30, seed=205)
    # 5) tail: cooler grey-brown upper side (photo: grizzled), tip stays paper
    ctx.set_reach(reach(m["tail"]))
    api.glaze(cv, m["tail"] * (1.0 - m["tail_tip"]), (0.55, 0.42, 0.32),
              a=0.35, seed=206, gran=0.5)
    ctx.set_reach(None)
    ctx.log("coat: flat sienna base + two pooled body darks + red head/neck "
            "+ grey-brown tail; bib/muzzle/tip untouched (paper)")
