"""000_heads — shared head block for all fox3 underdrawing variants. Layer: underdrawing.

R1 fix: head block split at the near ear (crown passes behind it), stop added
at the brow, ears broadened close-set. Face guides unchanged (eye/nose/tear).
"""

from geometry import ink_paths

LAYER = "underdrawing"


def commands(ctx):
    p = ink_paths()
    pen = ctx.new_pencil()
    # the head cluster is identical in all three variants: measured from the
    # landmark working sheet + overlay check (2026-11-26), NOT part of the
    # A/B/C construction question. Square profile, muzzle axis -35.9 deg --
    # the ink lines wobble by themselves; do not exaggerate the drop.
    pen.stroke("head_back", p["head_back"], w=1.1)
    pen.stroke("head_front", p["head_front"], w=1.1)
    pen.stroke("ear_near", p["ear_near"], w=1.2)
    pen.stroke("ear_far", p["ear_far"], w=1.2)
    pen.stroke("eye_cross", p["eye_cross"], w=0.8)
    pen.stroke("nose_arc", p["nose_arc"], w=0.8)
    pen.stroke("tear_line", p["tear_line"], w=0.7)
    ctx.log("shared head block (overlay-verified): split profile outline "
            "(head_back/head_front around the near ear), near+far ear "
            "triangles (broadened per R1), brow stop, eye/nose placement "
            "guides, tear-line guide. Muzzle axis -35.9 deg -- do not lift.")
