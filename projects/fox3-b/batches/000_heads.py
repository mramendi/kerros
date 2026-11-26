"""000_heads — shared head block for all fox3 underdrawing variants. Layer: underdrawing."""

from geometry import ink_paths

LAYER = "underdrawing"


def commands(ctx):
    p = ink_paths()
    pen = ctx.new_pencil()
    # the head cluster is identical in all three variants: measured from the
    # landmark working sheet + overlay check (2026-11-26), NOT part of the
    # A/B/C construction question. Square profile, muzzle axis -35.9 deg --
    # the ink lines wobble by themselves; do not exaggerate the drop.
    pen.stroke("head_outline", p["head_outline"], w=1.1)
    pen.stroke("neck_back", p["neck_back"], w=1.0)
    pen.stroke("ear_near", p["ear_near"], w=1.2)
    pen.stroke("ear_far", p["ear_far"], w=1.2)
    pen.stroke("eye_cross", p["eye_cross"], w=0.8)
    pen.stroke("nose_arc", p["nose_arc"], w=0.8)
    pen.stroke("tear_line", p["tear_line"], w=0.7)
    ctx.log("shared head block (overlay-verified): square profile outline, "
            "neck back edge, near+far ear triangles, eye/nose placement "
            "guides, tear-line guide. Muzzle axis -35.9 deg -- do not lift.")
