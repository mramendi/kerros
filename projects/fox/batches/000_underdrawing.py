"""000_underdrawing — pencil construction of the fox (v2). Layer: underdrawing."""

from kerros import api
from geometry import ink_paths

LAYER = "underdrawing"


def commands(ctx):
    p = ink_paths()
    pen = ctx.new_pencil()
    # backbone/topline: the master gesture of the pose
    pen.stroke("topline", p["back"], w=1.4)
    # rump -> belly -> hind leg: one connected gesture
    pen.stroke("rump_belly", p["rump_belly"], w=1.1)
    pen.stroke("hind_leg", p["hind_leg"], w=1.0)
    # tail: top edge full length, bottom edge stops short of the tip
    pen.stroke("tail_top", p["tail_top"], w=1.2)
    pen.stroke("tail_bottom", p["tail_bottom"], w=1.0)
    # chest front line and cheek
    pen.stroke("chest", p["chest"], w=1.0)
    pen.stroke("cheek", p["head_cheek"], w=1.0)
    # head mass: the closed block the features hang on
    pen.stroke("head_outline", p["head_outline"], w=1.1)
    # ears: outer triangles
    pen.stroke("ear_outer", p["ear_outer"], w=1.2)
    pen.stroke("ear_inner", p["ear_inner"], w=1.2)
    # legs
    pen.stroke("leg_fl", p["leg_fl"], w=1.0)
    pen.stroke("leg_fr", p["leg_fr"], w=1.0)
    # eye crosses + nose arc (placement guides, inked later)
    pen.stroke("eye_cross_l", p["eye_cross_l"], w=0.8)
    pen.stroke("eye_cross_r", p["eye_cross_r"], w=0.8)
    pen.stroke("nose_arc", p["nose_arc"], w=0.8)
    # two drift edge guides
    pen.stroke("drift_a", p["drift_a"], w=0.9)
    pen.stroke("drift_b", p["drift_b"], w=0.9)
    ctx.log("underdrawing v2: connected rump-belly-hind gesture, closed head "
            "block, tail bottom trimmed before the tip")
