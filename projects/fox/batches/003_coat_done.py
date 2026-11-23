"""003_coat_done — ears, neck bridge, belly contact. Layer: coat."""

from geometry import fox_masks, reach
from kerros import api

LAYER = "coat"


def commands(ctx):
    m = fox_masks()
    # 1) the ears (missed in the block-in): orange outer, dark inner
    for i, (outer, inner) in enumerate((("ear_l", "ear_inner_l"),
                                        ("ear_r", "ear_inner_r"))):
        ctx.set_reach(reach(m[outer]))
        api.glaze(cv, m[outer], (0.72, 0.34, 0.16), a=0.30, seed=211 + i)
        ctx.set_reach(None)
        api.glaze(cv, m[inner], (0.28, 0.19, 0.15), a=0.55, seed=213 + i,
                  gran=0.4)
    # 2) neck bridge: weld the head disc to the shoulder mass
    ctx.set_reach(reach(m["neck_bridge"]))
    api.glaze(cv, m["neck_bridge"], (0.70, 0.32, 0.16), a=0.32, seed=215)
    ctx.set_reach(None)
    # 3) throat pooling: the dark where chin fur meets shoulder
    api.glaze(cv, m["neck_bridge"] * m["bib"], (0.50, 0.30, 0.22), a=0.25,
              seed=216)
    # 4) belly contact: deepen the underside where body meets snow
    ctx.set_reach(reach(m["belly_line"]))
    api.glaze(cv, m["belly_line"], (0.45, 0.28, 0.18), a=0.30, seed=217,
              gran=0.45)
    ctx.set_reach(None)
    ctx.log("coat done: ears glazed (dark inners), neck bridge welded, "
            "throat pooled, belly contact deepened")
