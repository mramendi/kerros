"""000_heads — shared head block for all fox2 underdrawing variants. Layer: underdrawing."""

from geometry import ink_paths

LAYER = "underdrawing"


def commands(ctx):
    p = ink_paths()
    pen = ctx.new_pencil()
    # the head cluster is identical in all three variants: it matched the
    # photo in v1 and is NOT part of the A/B/C construction question
    pen.stroke("head_outline", p["head_outline"], w=1.1)
    pen.stroke("head_cheek", p["head_cheek"], w=1.0)
    pen.stroke("ear_outer_l", p["ear_outer_l"], w=1.2)
    pen.stroke("ear_outer_r", p["ear_outer_r"], w=1.2)
    pen.stroke("eye_cross_l", p["eye_cross_l"], w=0.8)
    pen.stroke("eye_cross_r", p["eye_cross_r"], w=0.8)
    pen.stroke("nose_arc", p["nose_arc"], w=0.8)
    ctx.log("shared head block (photo-matched in v1): closed head outline, "
            "cheek, both ear triangles, eye/nose placement guides")
