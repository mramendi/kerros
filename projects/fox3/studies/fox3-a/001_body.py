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
    pen.stroke("leg_hn_outer", p["leg_hn_outer"], w=1.0)
    pen.stroke("leg_hn_inner", p["leg_hn_inner"], w=1.0)
    pen.stroke("leg_hf_outer", p["leg_hf_outer"], w=1.0)
    pen.stroke("leg_hf_inner", p["leg_hf_inner"], w=1.0)
    pen.stroke("leg_fn_outer", p["leg_fn_outer"], w=1.0)
    pen.stroke("leg_fn_inner", p["leg_fn_inner"], w=1.0)
    pen.stroke("leg_ff_outer", p["leg_ff_outer"], w=1.0)
    pen.stroke("leg_ff_inner", p["leg_ff_inner"], w=1.0)
    # toe lines close the legs (gate round 1: no open-bottomed sticks)
    pen.stroke("toe_hn", p["toe_hn"], w=1.0)
    pen.stroke("toe_hf", p["toe_hf"], w=1.0)
    pen.stroke("toe_fn", p["toe_fn"], w=1.0)
    pen.stroke("toe_ff", p["toe_ff"], w=1.0)
    ctx.log("contour-first: one catmull silhouette (tail tip -> up the outer "
            "edge -> back arc -> throat/chest front -> belly -> rump -> down "
            "the inner edge -> tip) + four legs as edge pairs closed by toe "
            "lines; no other interior marks")
