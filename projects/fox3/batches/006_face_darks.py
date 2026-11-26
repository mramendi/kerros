"""006_face_darks — §6 gate fixes: eye almond, nose button, near-ear cup, tail-root wedge. Layer: socks.

The §6 gate's four bounded defects, closed in one pass on the same dark-pigment
layer as 005 (log order stacks socks above coat and creams, where the fox's dark
masses live). (1) EYE: the `eye` mask was left as bare paper by the earlier
batches and at native res reads as a stark white slit bitten out of the head --
a contrast-raised version of the mask becomes a near_black almond (a .90) with a
tight wet edge; no catchlight (stage III). (2) NOSE: the pale bulb at the muzzle
tip, centred on the `nose` mask but slightly larger than it, becomes the
near_black button (a .90); the mask is unioned with a small ellipse so no pale
crescent survives beside it. (3) NEAR-EAR CUP: 005's cup sat small and low,
leaving the ear's upper third coat-red -- an inset cup plus a soft near_black
veil ramped toward the tip bring the near ear into the far ear's dark-blade
family, while the mask inset and an inset guard keep the pale front rim and a
thin coat edge. (4) TAIL-ROOT WEDGE: the sage backdrop leaks through the notch
between the back contour's root corner and the dark brush band's soft top edge,
so the band appears to stop short of the root -- a soft ellipse along the notch
(and unioned onto the tail mask's root) closes it; rust_deep builds the warm
band, then a thin near_black pass brings it to the band's own value, which
rust_deep alone cannot reach. Eye and nose are wash masses only; catchlight and
face detail are stage III.
"""

import numpy as np

from kerros import api

from geometry import fox_masks

LAYER = "socks"

NEAR_BLACK = (0.114, 0.118, 0.090)   # eye, nose, ear cup/veil
RUST_DEEP = (0.550, 0.300, 0.180)    # tail-root wedge


def _crisp(mk, lo, span):
    """Raise a soft mask's contrast so its core paints solid and its edge stays narrow."""
    return np.clip((mk - lo) / span, 0.0, 1.0)


def commands(ctx):
    m = fox_masks()

    # ---- 1) eye: the dark almond; the mask's soft body is contrast-raised so
    #         the mass has a defined edge (a tight wet edge, no pale ring)
    eye = _crisp(m["eye"], 0.30, 0.18) * api.wobble(m["eye"], 0.8, 18, 451)
    api.glaze(cv, eye, NEAR_BLACK, a=0.90,
              edge=0.12, edge_w=2.0, gran=0.07, bloom=0.02, bloom_scale=20,
              wob=0.8, wob_scale=18, seed=451)

    # ---- 2) nose: the button at the muzzle tip; the nose mask unioned with a
    #         small ellipse so the whole pale bulb is covered (no pale crescent)
    nose = np.maximum(m["nose"], api.ellipse_mask(1157.0, 749.0, 24.0, 22.0,
                                                  ang=8.0, blur=3.0))
    nose = _crisp(np.clip(nose, 0.0, 1.0), 0.35, 0.20)
    api.glaze(cv, nose, NEAR_BLACK, a=0.90,
              edge=0.12, edge_w=3.0, gran=0.06, bloom=0.02, bloom_scale=20,
              wob=0.8, wob_scale=18, seed=452)

    # ---- 3) near ear: the cup inset from the mask edge (an inset weight keeps
    #         the pale front rim and a thin coat edge), then a soft veil ramped
    #         toward the tip -- the far ear's dark-blade family
    ear = m["ear_near"]
    guard = _crisp(ear, 0.45, 0.35)   # ~1-2 px inset inside the mask's soft edge
    cup = ear * guard * api.ellipse_mask(958.0, 512.0, 32.0, 52.0,
                                         ang=-20.0, blur=4.0)
    api.glaze(cv, cup, NEAR_BLACK, a=0.30,
              edge=0.18, edge_w=5.0, gran=0.14, bloom=0.05, bloom_scale=40,
              wob=2.0, wob_scale=30, seed=453)
    veil = ear * guard * np.clip((562.0 - Y) / 70.0, 0.0, 1.0)
    api.glaze(cv, veil, NEAR_BLACK, a=0.48,
              edge=0.22, edge_w=8.0, gran=0.14, bloom=0.05, bloom_scale=50,
              wob=3.0, wob_scale=40, seed=454)

    # ---- 4) tail-root wedge: bridge the notch between the back contour's root
    #         corner and the brush band's top edge; unioned with the tail root
    #         so the band's edge reaches the root with no seam. Built in thin
    #         rust_deep passes to the band's own value -- soft, never a disc.
    # A rotated ellipse along the notch (pale core x 300-343 y 578-609, tan
    # fringe down-left to the root corner) unioned with the tail root so the
    # band's top edge reaches the root with no seam.
    bridge = api.ellipse_mask(298.0, 602.0, 55.0, 23.0, ang=-10.0, blur=6.0)
    root = m["tail"] * np.clip((700.0 - Y) / 70.0, 0.0, 1.0)
    wedge = np.maximum(bridge, root)
    # rust_deep builds the warm band (thin passes), then a soft near_black pass
    # brings the notch to the dark upper band's own value -- rust_deep alone is
    # lighter than the band and would leave a visible warm lens.
    api.glaze(cv, wedge, RUST_DEEP, a=0.40,
              edge=0.20, edge_w=10.0, gran=0.20, bloom=0.07, bloom_scale=70,
              wob=3.0, wob_scale=45, seed=455)
    api.glaze(cv, wedge, RUST_DEEP, a=0.30,
              edge=0.18, edge_w=12.0, gran=0.18, bloom=0.06, bloom_scale=90,
              wob=4.0, wob_scale=55, seed=455)
    api.glaze(cv, wedge, NEAR_BLACK, a=0.30,
              edge=0.16, edge_w=12.0, gran=0.14, bloom=0.05, bloom_scale=110,
              wob=4.5, wob_scale=60, seed=455)

    ctx.log("face darks: eye almond near_black .90 (contrast-raised mask, no "
            "catchlight -- stage III), nose button .90 (nose mask + small "
            "ellipse); near ear inset cup .30 + tip-ramped veil .48 keeping "
            "the pale front rim (far-ear family); tail-root wedge: rust_deep "
            ".40 + .30 then near_black .30 on a notch ellipse bridged to the "
            "tail root, soft edges -- band value at the root, no disc")
