"""001_c_inkline — contour-first + COMMITTED ink outline. Layer: underdrawing.

MEM-002 hypothesis (storybook storybook evidence): a cartoon target wants a
committed line -- the ink contour structurally holds the silhouette in a way
ghosted pencil does not. Geometry is IDENTICAL to A; only the outline policy
differs: silhouette + legs get wobbly ink (the storybook pen), while the
measured construction stays pencil.
"""

from kerros import api

from geometry import ink_paths

LAYER = "underdrawing"


def commands(ctx):
    p = ink_paths()
    # 1) committed ink contour: the one continuous body silhouette + four
    #    legs, in wobbly ink (auto-composites at batch end, op 0.9 default)
    ink = ctx.new_ink()
    ink.line(api.catmull(p["silhouette"], closed=False, n=14),
             w0=2.4, w1=2.0, jitter=0.8, pressure=0.25, seed=41)
    ink.line(p["leg_hn_outer"], w0=1.8, w1=1.4, seed=42)
    ink.line(p["leg_hn_inner"], w0=1.6, w1=1.3, seed=43)
    ink.line(p["leg_hf_outer"], w0=1.6, w1=1.2, seed=44)
    ink.line(p["leg_hf_inner"], w0=1.4, w1=1.1, seed=45)
    ink.line(p["leg_fn_outer"], w0=1.8, w1=1.4, seed=46)
    ink.line(p["leg_fn_inner"], w0=1.6, w1=1.3, seed=47)
    ink.line(p["leg_ff_outer"], w0=1.6, w1=1.2, seed=48)
    ink.line(p["leg_ff_inner"], w0=1.4, w1=1.1, seed=49)
    # toe lines close the legs (gate round 1: no open-bottomed sticks)
    ink.line(p["toe_hn"], w0=1.6, w1=1.6, seed=50)
    ink.line(p["toe_hf"], w0=1.4, w1=1.4, seed=51)
    ink.line(p["toe_fn"], w0=1.6, w1=1.6, seed=52)
    ink.line(p["toe_ff"], w0=1.4, w1=1.4, seed=53)
    # 2) measured construction stays pencil (head block is in 000): light
    #    belly + chest front guides, pencil, NOT inked (interior, soft)
    pen = ctx.new_pencil()
    pen.stroke("belly", api.catmull(p["belly"], closed=False, n=12), w=0.9)
    pen.stroke("chest_front", api.catmull(p["chest_front"], closed=False, n=12), w=0.9)
    pen.stroke("rump_edge", api.catmull(p["rump_edge"], closed=False, n=12), w=0.9)
    ctx.log("contour-first + committed ink: silhouette + four legs in wobbly "
            "ink lines (committed, op 0.9), interior guides (belly, chest "
            "front, rump edge) stay pencil; MEM-002 hypothesis test")
