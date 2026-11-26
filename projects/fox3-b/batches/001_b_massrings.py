"""001_b_massrings — mass-rings grammar: ghost ellipse rings first, then
catmull-smoothed edge gestures on top. Layer: underdrawing."""

from kerros import api

from geometry import ink_paths

LAYER = "underdrawing"


def commands(ctx):
    p = ink_paths()
    pen = ctx.new_pencil()
    # 1) ghost mass rings (drawn FIRST = under everything; the rings are the
    #    construction scaffolding, parametrized round per the fox2 B verdict
    #    -- fox2's rings were boxy because the points were hand-squared).
    #    fox2 applied rings op=0.35, grain 0.2 as 'ghost' -- same recipe here.
    for key in ("ring_torso", "ring_haunch", "ring_chest", "ring_head", "ring_tail"):
        pen.stroke(key, api.catmull(p[key], closed=True, n=12), w=0.7)
    pen.apply_all = None  # (no-op guard: strokes auto-composite at batch end)
    # ghost pass: apply the rings at low opacity immediately so the later
    # gestures read ON TOP of faint construction circles
    rings = ctx.new_pencil()
    for key in ("ring_torso", "ring_haunch", "ring_chest", "ring_head", "ring_tail"):
        rings.stroke(key + "_g", api.catmull(p[key], closed=True, n=12), w=0.7)
    for key in ("ring_torso_g", "ring_haunch_g", "ring_chest_g", "ring_head_g", "ring_tail_g"):
        ctx.apply_pencil(rings, key, col=(0.45, 0.40, 0.36), op=0.22, grain=0.25)
    # 2) the committed contour: same silhouette as variant A (grammar, not
    #    geometry, differs) drawn AFTER the rings so it sits on top
    pen2 = ctx.new_pencil()
    pen2.stroke("silhouette", api.catmull(p["silhouette"], closed=False, n=14), w=1.3)
    pen2.stroke("leg_hn_outer", p["leg_hn_outer"], w=1.0)
    pen2.stroke("leg_hn_inner", p["leg_hn_inner"], w=1.0)
    pen2.stroke("leg_hf_outer", p["leg_hf_outer"], w=1.0)
    pen2.stroke("leg_hf_inner", p["leg_hf_inner"], w=1.0)
    pen2.stroke("leg_fn_outer", p["leg_fn_outer"], w=1.0)
    pen2.stroke("leg_fn_inner", p["leg_fn_inner"], w=1.0)
    pen2.stroke("leg_ff_outer", p["leg_ff_outer"], w=1.0)
    pen2.stroke("leg_ff_inner", p["leg_ff_inner"], w=1.0)
    # toe lines close the legs (gate round 1: no open-bottomed sticks)
    pen2.stroke("toe_hn", p["toe_hn"], w=1.0)
    pen2.stroke("toe_hf", p["toe_hf"], w=1.0)
    pen2.stroke("toe_fn", p["toe_fn"], w=1.0)
    pen2.stroke("toe_ff", p["toe_ff"], w=1.0)
    ctx.log("mass-rings grammar: five parametrized ghost rings applied at "
            "op 0.22 under the contour, then the same catmull silhouette + "
            "four legs as A on top; grammar axis is rings-vs-no-rings")
