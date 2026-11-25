"""003_drifts — snow field shadows: cool glazes, snow stays white paper. Layer: snow."""

from geometry import fox_masks, reach
from kerros import api

LAYER = "snow"


def commands(ctx):
    m = fox_masks()
    # broad cool shadow tone in each drift, pooled by its distance field.
    # fox2 has THREE drift pools (v1 had four: no drift_mid here); seeds stay
    # tied to the v1 names (111/113/114) so the tuned wobble/grain carries
    # over unchanged.
    for name, seed in (("drift_left", 111), ("drift_right", 113),
                       ("drift_far", 114)):
        ctx.set_reach(reach(m[name]))
        api.glaze(cv, m[name], (0.74, 0.78, 0.85), a=0.38, seed=seed,
                  gran=0.5, wob=5.0)
        ctx.set_reach(None)
    # cast shadow under the belly, between the legs: denser, cool
    ctx.set_reach(reach(m["under_shadow"]))
    api.glaze(cv, m["under_shadow"], (0.66, 0.71, 0.80), a=0.5, seed=151,
              gran=0.4)
    ctx.set_reach(None)
    # a warm reflection of the coat in the nearest snow (photo detail).
    # v1 put seed 152 on drift_mid, which fox2 lacks; the nearest snow pool
    # to the chest/front paws is drift_right, so the glance light lands there.
    api.glaze(cv, m["drift_right"], (0.88, 0.80, 0.72), a=0.22, seed=152,
              light=None)
    ctx.log("drifts: three cool pooled shadows (left/right/far) + belly cast "
            "shadow + warm coat reflection on drift_right; snow surface "
            "itself stays paper")
