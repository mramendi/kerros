"""002_tail_edges — gate fix: true tail upper edge + tip cap. Layer: underdrawing."""

from geometry import ink_paths

LAYER = "underdrawing"


def commands(ctx):
    p = ink_paths()
    pen = ctx.new_pencil()
    # gate finding (2026-11-25): tail_top is the tail's SPINE, so the drawn
    # band read ~half the measured width (~90-62 px vs ~215-130 px). This
    # batch adds the true upper edge and a tip cap; the silhouette stays.
    pen.stroke("tail_upper", p["tail_upper"], w=1.2)
    pen.stroke("tail_cap", p["tail_cap"], w=1.0)
    ctx.log("gate fix: tail_upper (true upper edge, root clamped on the "
            "topline corner) + tail_cap closing the tip; band now reads at "
            "measured width")
