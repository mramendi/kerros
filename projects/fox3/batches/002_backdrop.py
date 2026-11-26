"""002_backdrop — ground the fox: sage scrub above/behind, grass below, warm contact pool. Layer: ground.

Value plan only, no subject: a dark sage mass behind the upper body (deepened
on the canvas's upper third), a light grass field behind the legs, and a warm
contact pool that touches all four paw silhouettes. Both bands are cut by the
fox region (body masses + muzzle/nose/ear tips/paws/whites, so the cut is the
WHOLE fox -- the protruding muzzle and ear tips are outside the head ellipse)
so the glazes stop at the body; edges stay quiet -- the masks' own 60px blur,
a large-scale wobble, a low wet edge -- so the split reads at thumbnail
without any band edge becoming a subject. Backdrop is a TRANSPARENT glaze:
the ink contour reads through it.
"""

import numpy as np

from kerros import api

from geometry import fox_masks

LAYER = "ground"

SAGE = (0.529, 0.545, 0.447)      # sage_scrub (photo #878b72)
GRASS = (0.694, 0.710, 0.494)     # grass_light (photo #b1b57e)
SHADOW = (0.480, 0.390, 0.300)    # shadow_warm


def commands(ctx):
    m = fox_masks()
    # the whole fox region, to cut the backdrop against (float masks:
    # np.maximum). The brief's core body list, EXTENDED with the masks that
    # poke outside it -- muzzle/nose/ear tips and the paw ovals -- so no
    # backdrop glaze lands on any fox part (the nose and eye stay bare paper
    # for stage III; the creams need a clean base, not a sage one).
    fox = np.maximum.reduce([
        m["torso"], m["head"], m["neck"], m["tail"], m["haunch"],
        m["leg_ff"], m["leg_fn"], m["leg_hf"], m["leg_hn"],
        m["muzzle"], m["nose"], m["ear_near"], m["ear_far"],
        m["bib"], m["chin_cheek"], m["muzzle_white"], m["face_cream"],
        m["paw_ff"], m["paw_fn"], m["paw_hf"], m["paw_hn"],
    ])
    cut = 1.0 - fox

    # 1) sage scrub: dark-behind-body band, fox-cut, quiet wobbled edge
    scrub = m["scrub_dark"] * cut
    api.glaze(cv, scrub, SAGE, a=0.8, edge=0.25, edge_w=6.0,
              gran=0.25, bloom=0.12, bloom_scale=140,
              wob=6.0, wob_scale=90, seed=401)

    # 1b) slightly darker toward the top: one extra sage glaze on the band's
    #     upper third (soft vertical ramp so the deepening has no seam)
    top = np.clip((330.0 - Y) / 140.0, 0.0, 1.0)
    api.glaze(cv, scrub * top, SAGE, a=0.28, edge=0.2, edge_w=6.0,
              gran=0.25, bloom=0.12, bloom_scale=140,
              wob=6.0, wob_scale=90, seed=402)

    # 2) grass: light-behind-legs band, fox-cut
    grass = m["grass_light"] * cut
    api.glaze(cv, grass, GRASS, a=0.6, edge=0.25, edge_w=6.0,
              gran=0.25, bloom=0.12, bloom_scale=140,
              wob=6.0, wob_scale=90, seed=403)

    # 3) contact shadow: warm pool under the paws -- must touch all four
    #    paw silhouettes (front paws sit lower and get the deeper pool)
    api.glaze(cv, m["contact_shadow"], SHADOW, a=0.35, edge=0.2, edge_w=5.0,
              gran=0.2, bloom=0.1, bloom_scale=90,
              wob=2.0, wob_scale=40, seed=404)

    ctx.log("ground plan: sage scrub (a .8 + .28 upper third) fox-cut above/"
            "behind the body; grass .6 fox-cut behind the legs; shadow_warm .35 "
            "contact pool touching the paws; all transparent glazes over the ink")
