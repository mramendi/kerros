"""005_coat_done — ears (outer + dark inners), neck bridge, throat pooling, belly contact. Layer: coat."""

import numpy as np

from geometry import body_minus_bib, fox_masks, ink_paths, reach
from kerros import api

LAYER = "coat"


def _tri_inner(pts, k=0.55, blur=6.0):
    """Inner-ear wedge: the drawn outer triangle shrunk toward its centroid."""
    c = np.array(pts, dtype=np.float32).mean(axis=0)
    shrunk = [tuple(c + k * (np.array(p, dtype=np.float32) - c)) for p in pts]
    return api.poly_mask(shrunk, blur=blur)


def commands(ctx):
    m = fox_masks()
    ink = ink_paths()
    # 1) the ears (only reached by the coat block-in): orange outer, dark inner.
    #    v1 glazed ear_l/ear_r + its ear_inner_l/ear_inner_r masks; fox2 has no
    #    inner-ear masks, so the inners are DERIVED from the drawn outer
    #    triangles in ink_paths() (shrunk toward the centroid, 0.55).
    for i, (outer, tri) in enumerate((("ear_l", ink["ear_outer_l"]),
                                      ("ear_r", ink["ear_outer_r"]))):
        ctx.set_reach(reach(m[outer]))
        api.glaze(cv, m[outer], (0.72, 0.34, 0.16), a=0.30, seed=211 + i)
        ctx.set_reach(None)
        api.glaze(cv, _tri_inner(tri), (0.28, 0.19, 0.15), a=0.55,
                  seed=213 + i, gran=0.4)
    # 2) neck bridge: weld the head disc to the shoulder mass. v1 used its
    #    own neck_bridge mask; fox2's neck ellipse is the same junction, kept
    #    off the bib (whites stay paper).
    neck = m["neck"] * (1.0 - m["bib"])
    ctx.set_reach(reach(m["neck"]))
    api.glaze(cv, neck, (0.70, 0.32, 0.16), a=0.32, seed=215)
    ctx.set_reach(None)
    # 3) throat pooling: v1 pooled on neck_bridge*bib — impossible here, the
    #    bib is paper. The dark instead pools at the BASE of the neck (lower
    #    45% by a vertical ramp) on the coat side of the bib: the same
    #    structural shade, kept out of the white.
    ys = np.nonzero(m["neck"] > 0.5)[0]
    y0, y1 = float(ys.min()), float(ys.max())
    span = max(1.0, y1 - y0)
    Y = np.arange(api.H, dtype=np.float32)[:, None]
    ramp = np.clip((Y - (y0 + 0.55 * span)) / (0.45 * span), 0.0, 1.0)
    api.glaze(cv, neck * ramp, (0.50, 0.30, 0.22), a=0.25, seed=216)
    # 4) belly contact: deepen the underside where body meets snow. fox2 has
    #    no belly_line mask; the measured belly path from ink_paths() is
    #    thickened exactly as v1 built its mask (w 62->40, blur 8), scaled a
    #    touch for the wider frontal belly (w 62->44, blur 10).
    belly = api.poly_mask(
        api.thick_path_poly(ink["belly"], w0=62, w1=44), blur=10.0
    ) * (1.0 - m["bib"])
    ctx.set_reach(reach(belly))
    api.glaze(cv, belly, (0.45, 0.28, 0.18), a=0.30, seed=217, gran=0.45)
    ctx.set_reach(None)
    ctx.log("coat done: ear backs + derived dark inners, neck bridge welded "
            "(off the bib), throat pooled at the neck base, belly contact "
            "deepened along the measured belly line; whites untouched")
