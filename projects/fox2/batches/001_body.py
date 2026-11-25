"""001_body — contour-first: one continuous body silhouette + four legs. Layer: underdrawing."""

from kerros import api

from geometry import ink_paths

LAYER = "underdrawing"


def commands(ctx):
    p = ink_paths()
    pen = ctx.new_pencil()
    # the single master line: the whole body contour as one catmull curve,
    # tail tip around the body and back down to the tail tip
    pen.stroke("silhouette", api.catmull(p["silhouette"], closed=False, n=14), w=1.3)
    # interior, minimal: only the four legs, raw straight strokes
    pen.stroke("leg_front_near", p["leg_front_near"], w=1.0)
    pen.stroke("leg_front_far", p["leg_front_far"], w=1.0)
    pen.stroke("leg_hind_near", p["leg_hind_near"], w=1.0)
    pen.stroke("leg_hind_far", p["leg_hind_far"], w=1.0)
    ctx.log("contour-first: one catmull silhouette (tail tip -> tail top -> "
            "back arc -> chest slope -> chest front -> belly -> rump edge -> "
            "tail bottom) + the four legs; no other interior marks")
