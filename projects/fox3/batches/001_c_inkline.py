"""001_c_inkline — contour-first + COMMITTED ink outline. Layer: underdrawing.

MEM-002 hypothesis (storybook evidence): a cartoon target wants a committed
line -- the ink contour structurally holds the silhouette in a way ghosted
pencil does not.

R1 fix round: single-coverage silhouette (open path jaw->crown; belly fur
curtain owns the leg tops -- leg edges sliced from the spines at emergence),
tail = silhouette's lead-edge climb (sag->root) + tail_brush ink contour
(root->outer->tip cap->lead stub; near hind leg IN FRONT of the brush per
ref hn/tail crop, so the lead edge below y1130 is uninked), face+ears INKED
over the pencil block (ds#8), paw-arc toes derived from the leg spines.
"""

from kerros import api

from geometry import ink_paths

LAYER = "underdrawing"


def commands(ctx):
    p = ink_paths()
    # 1) committed ink contour: ONE open path jaw->crown in wobbly ink
    #    (auto-composites at batch end, op 0.9 default)
    ink = ctx.new_ink()
    ink.line(api.catmull(p["silhouette"], closed=False, n=14),
             w0=2.4, w1=2.0, jitter=0.8, pressure=0.25, seed=41)
    # 2) the brush: committed ink contour root->outer->tip cap->lead stub
    #    (the near hind leg is IN FRONT -- lead edge below its crossing is
    #    uninked; hn edges emerge full at the belly and own the boundary)
    ink.line(api.catmull(p["tail_brush"], closed=False, n=12),
             w0=2.2, w1=1.8, jitter=0.8, seed=41)
    # 2b) legs in wobbly ink, edges sliced at their emergence lines (the fur
    #     curtain hides the tops -- ref belly crop); toe arcs close the feet
    ink.line(p["leg_hn_outer"], w0=1.8, w1=1.4, seed=42)
    ink.line(p["leg_hn_inner"], w0=1.6, w1=1.3, seed=43)
    ink.line(p["leg_hf_outer"], w0=1.6, w1=1.2, seed=44)
    ink.line(p["leg_hf_inner"], w0=1.4, w1=1.1, seed=45)
    ink.line(p["leg_fn_outer"], w0=1.8, w1=1.4, seed=46)
    ink.line(p["leg_fn_inner"], w0=1.6, w1=1.3, seed=47)
    ink.line(p["leg_ff_outer"], w0=1.6, w1=1.2, seed=48)
    ink.line(p["leg_ff_inner"], w0=1.4, w1=1.1, seed=49)
    for k, seed in (("hn", 50), ("hf", 51), ("fn", 52), ("ff", 53)):
        ink.line(api.catmull(p["toe_" + k], closed=False, n=8),
                 w0=1.5, w1=1.5, seed=seed)
    # 3) the FACE: committed ink over the pencil block (R1 ds#8 -- the focal
    #    feature cannot be the faintest thing on a committed-line drawing)
    ink.line(api.catmull(p["head_back"], closed=False, n=8),
             w0=2.0, w1=1.8, jitter=0.8, seed=55)
    ink.line(api.catmull(p["head_front"], closed=False, n=10),
             w0=2.0, w1=1.8, jitter=0.8, seed=56)
    ink.line(api.catmull(p["ear_near"], closed=False, n=8),
             w0=2.0, w1=1.8, jitter=0.8, seed=57)
    ink.line(api.catmull(p["ear_far"], closed=False, n=8),
             w0=2.0, w1=1.8, jitter=0.8, seed=58)
    ink.line(p["mouth"], w0=1.6, w1=1.4, seed=59)
    # 4) interior guides stay PENCIL (soft, wash decisions): haunch contour,
    #    belly, tail leading edge above the haunch-sag occlusion, jaw/bib
    #    boundary behind the chin
    pen = ctx.new_pencil()
    pen.stroke("haunch_line", api.catmull(p["haunch_line"], closed=False, n=10), w=0.9)
    pen.stroke("belly", api.catmull(p["belly"], closed=False, n=12), w=0.9)
    pen.stroke("tail_lead_guide", api.catmull(p["tail_lead_guide"], closed=False, n=10),
               w=0.8)  # lead edge root->sag (occlusion boundary vs haunch)
    pen.stroke("jaw_guide", api.catmull(p["jaw_guide"], closed=False, n=8), w=0.8)
    ctx.log("contour-first + committed ink (R1-fixed): single-coverage "
            "silhouette (chin->crown) + face/ears in wobbly ink; legs sliced "
            "from spines at emergence, derived deep toe arcs; haunch/belly/"
            "tail-lead/jaw stay pencil guides; MEM-002 hypothesis test")
