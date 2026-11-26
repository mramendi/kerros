"""Project-local geometry for fox3 (2400x1350).

Measured from the reference photo (projects/fox3/reference/red_fox_profile_een_vos.jpg,
"Een vos", Maarten Nijman, CC BY-SA 2.0) via the stage-0 landmark working sheet
(projects/fox3/LANDMARKS.md) in ORIGINAL photo pixels (4288x2848), verified by the
stage-I landmark-overlay check on 2026-11-26 (/srv/ssd/tmp/opencode/fox3-stage1/
overlay_full.jpg + overlay_head.jpg -- near-ear-tip x settled to ds's 41%W
[refined 41.5%W], driver's 45%W rejected; muzzle axis measured 35.9 deg below
horizontal; head turn mild 3/4 ~10-20 deg toward camera; low carriage confirmed).
Leg slant cross-checked on the legs tile (fox3-stage1/legs_tile.jpg): near front
leg's upper half slants back ~11 deg under the chest fluff, lower half near-vertical.

R1 PAIR-REVIEW FIX ROUND (2026-11-26, ds + glm fresh-eyes reviews of the first
underdrawing): silhouette restructured to SINGLE coverage -- one open path from
the jaw corner to the crown (the head block fills the gap); the belly fur
curtain hangs OVER the leg tops (ref belly crop: legs emerge BELOW the belly
line -- no wrap, no belly-through-leg read); leg INK edges are SLICED from the
mask spines at their emergence lines by _slice_spine() (single source of truth,
fox2 002 lesson); tail brush: the silhouette draws the leading edge only BELOW
the haunch occlusion (~y925); the rump contour is the haunch bottom sag into
the tail (no doubled brush line, no line through the brush mass); throat
junction connects jaw -> chest (was an open gap); face+ears inked in C over
the pencil block; paw-arc toes span the full leg width (outer->inner edge
bottoms); haunch guide added. Reviewers' "reference is high-carried / raise
the head / muzzle ~27 deg" findings REJECTED with prejudice: three independent
pixel measurements (stage-0 pair x2, stage-I overlay 35.9 deg) all confirm low
carriage -- recorded as contradiction entries. Head size kept MEASURED
(reviewers' "too small" read defended by the overlay-confirmed head square;
stop added at the brow instead; contradiction entry).

Mapping: fit-height scale 1350/2848 = 0.474; canvas = (orig_x*0.474 + 90, orig_y*0.474).
In percent-of-frame terms: x_c = %W*20.326 + 90, y_c = %H*13.5. Offset +90 puts the
fox (frame x 2-53%W) at canvas x ~131-1167 -- left-of-center, looking room right
(ds: do NOT center the fox).

POSE READING (strict side profile, mild 3/4 head turn ~10-20 deg toward camera):
- Back: ONE shallow asymmetric arc, shoulder apex (822,559), rump end (293,581)
  lower than the shoulder. Skull top (974,520) only ~40 px above the back line --
  the head is carried FORWARD at back level (low-carried). DO NOT LEVEL THE MUZZLE:
  eye (1045,662) -> nose (1157,743) drops 35.9 deg.
- Head SQUARE in profile before the ears: occiput x 907 -> nose x 1157 = 250 wide;
  skull top y 520 -> chin y 776 = 256 tall (536x541 px measured -- confirmed).
  Crown line passes BEHIND the near ear (skull top sits inside the ear triangle):
  head_back stops on the ear's leading edge, head_front resumes on its trailing
  edge. Stop (brow dip) added at (1056,617) per R1 muzzle-shape finding.
- ONE visible eye (47%W, 49%H), small dark almond with dark tear-line toward the
  muzzle (fox-specific -- keep). Cartoon push: eye enlarged ~15% (54 px wide),
  round-dark with catchlight; catchlight is PAINT-stage, geometry gives the almond.
- Tail: root centre (293,662) HIGH ON THE RUMP (upper edge clamps ON the back
  contour at the rump corner (293,585) -- MEM-009 class, verified on overlay).
  Hangs nearly straight down BEHIND the hind legs; fat teardrop widest
  ~195 px (~8.1%W, x ~87-282) at y ~960; tip DARK, tail end ~(206,1172) (photo's
  tip is black, not pale). The tip and the near hind stocking are ADJACENT in the
  photo with no daylight -- cartoon decision: thin light gap, tail_tip mask
  SUBTRACTS the sock's blurred halo so the dark masses cannot fuse (pair
  difficulty #2/#3). OCCLUSION (ref rump crop, R1 fix): the tail TUCKS against
  the rump -- no daylight; its leading (inner) edge is occluded by the haunch
  from the root down to ~y925, where the haunch's bottom sag meets it; BELOW
  that crossing the leading edge IS the body contour (silhouette draws it down
  to the tip); ABOVE it the leading edge is an interior fur boundary (pencil
  guide only -- paint resolves the tail/haunch value edge). The buttock contour
  between root and y~790 is INSIDE the tail mass and is NOT drawn (drawing it
  was the "line through the brush" defect the R1 closeup caught).
- Legs: thin, black stockings on the lower ~40-45% (front tops y ~1080-1090,
  hind ~1070-1075). Front paws (622,1268)/(790,1268) sit LOWER than hind
  (285,1238)/(330,1238) -- grass stagger, keep. Far front leg ~7%W forward of
  the near one (fox faces right). Far legs' INK edges start at their emergence
  under the belly/haunch line (R1: no dangling tops); near front leg is wrapped
  by the silhouette; near hind leg edges stay full (tail weave).
- Stage-II aids (coat zoning, backdrop bands, ground contact) included as soft
  masks; boundaries are the pair's flagged difficulty items -- decide at wash time.

CARTOON PUSH POLICY (STAGE0 design notes, style wins over reference per SS2):
the skeleton stays MEASURED (head borderline-large already; structure is never
style). Applied pushes: eye +15% kept almond+tear-line; ears kept at measured
height (~7%H) so the silhouette stays this fox; stop added (muzzle-shape fix,
not a size push). No chibi collapse. Fur scallops, cheek fluff, catchlight =
later-stage decisions, not geometry.

TAIL GEOMETRY NOTE (fox2 002 lesson): tail edges are DERIVED from the same
spine+width arrays as the tail mask via _edges() -- hand-copied edge paths
drifted from the mask in fox2 and the drawn tail read half its measured width.
Do not hand-copy edge coordinates; regenerate with _edges().
"""

import numpy as np

from kerros import api
from kerros.geometry import distance_field


def _e(cx, cy, rx, ry, ang=0.0, blur=0.0):
    return api.ellipse_mask(cx, cy, rx, ry, ang=ang, blur=blur)


def _path_mask(center, w0, w1=None, blur=2.0):
    """thick_path_poly returns polygon POINTS; rasterize to a mask."""
    return api.poly_mask(api.thick_path_poly(center, w0, w1=w1), blur=blur)


def _poly(pts, blur=1.5):
    return api.poly_mask(np.asarray(pts, np.float64), blur=blur)


def _ring(cx, cy, rx, ry, n=20):
    """Closed ring of n points around an ellipse (variant-B mass rings)."""
    t = np.linspace(0.0, 2.0 * np.pi, n, endpoint=False)
    return [(cx + rx * np.cos(a), cy + ry * np.sin(a)) for a in t]


def _edges(spine, widths):
    """Offset a spine polyline by per-point half-widths along its normals.

    Returns (outer, inner) point lists -- the two edges of a tapering band.
    Same math as engine.thick_path_poly but with per-point widths, so ink
    edges and masks share ONE source of truth (fox2 002 lesson).
    """
    c = np.asarray(spine, np.float64)
    w = np.asarray(widths, np.float64) / 2.0
    d = np.gradient(c, axis=0)
    d /= (np.linalg.norm(d, axis=1, keepdims=True) + 1e-9)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    outer = c + nrm * w[:, None]
    inner = c - nrm * w[:, None]
    return [tuple(p) for p in outer], [tuple(p) for p in inner]


# -- tail: ONE spine, per-point widths; mask AND ink edges derive from it ---
# widths MEASURED (163px = 6.8%W widest, overlay-verified; ds1's "2-3%W" claim
# rejected -- measured pixels beat reviewer eyeballs, see contradiction log)
TAIL_SPINE = [(293, 640), (255, 730), (205, 850), (185, 960), (185, 1060),
              (200, 1145), (206, 1172)]
TAIL_WIDTHS = [105, 135, 160, 163, 150, 110, 60]
TAIL_OUTER, TAIL_INNER = _edges(TAIL_SPINE, TAIL_WIDTHS)
# dark tip: bottom ~20-25% of the tail (same spine, sliced from idx4:
# y 1060-1165 of the 640-1165 tail = 21% from the tip end)
TIP_SPINE = TAIL_SPINE[4:]
TIP_WIDTHS = TAIL_WIDTHS[4:]
TIP_OUTER, TIP_INNER = _edges(TIP_SPINE, TIP_WIDTHS)
# the tail's leading (inner) edge crosses the rump contour at ~y825 (R1 fix):
# above the crossing the leading edge IS the body contour (silhouette owns it);
# below it the near hind leg weaves in front (paint-stage resolution)
# the tail's leading (inner) edge is occluded by the haunch down to ~y925
# (ref rump crop, R1 fix): BELOW the crossing the leading edge IS the body
# contour (silhouette draws it to the tip); ABOVE it, interior pencil guide
TAIL_CROSS_Y = 960   # haunch bottom sag meets the tail's leading edge (ref rump crop)


def _cross_pt(pts, y_cut):
    """First interpolated point where a polyline crosses y_cut."""
    for k in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        if (y0 < y_cut) != (y1 < y_cut):
            t = (y_cut - y0) / (y1 - y0)
            return (x0 + t * (x1 - x0), y_cut)
    return pts[-1]


TAIL_CROSS = _cross_pt(TAIL_INNER, TAIL_CROSS_Y)
# occlusion verdict (ref hn/tail crop, R1 round 2): the near hind leg is IN
# FRONT of the tail -- the lead edge below the leg crossing (y~1130) is
# HIDDEN; the silhouette owns lead-edge contours only ABOVE it (sag->root)
LEG_CROSS = _cross_pt(TAIL_INNER, 1130)
# silhouette's tail section: sag -> UP the derived lead edge to the root
# inner corner (attachment read), then the rump-side root cap is drawn by
# the back arc's corner vertex; the lead edge BELOW LEG_CROSS is uninked
TAIL_LEAD_SIL = [TAIL_CROSS] + [pt for pt in TAIL_INNER if TAIL_CROSS_Y >= pt[1] > 588][::-1]
# interior guide above the crossing (root -> the occlusion point), DERIVED
TAIL_LEAD_GUIDE = [pt for pt in TAIL_INNER if pt[1] <= TAIL_CROSS_Y] + [TAIL_CROSS]
# committed-ink brush contour: root outer corner -> outer edge -> tip cap ->
# lead-edge stub poking left of the leg (tuft read). Starts AT the outer
# corner (not the shared root vertex): the root cap is the silhouette's job;
# three stroke-ends on one vertex = catmull knot.
TAIL_BRUSH = [TAIL_OUTER[0], TAIL_OUTER[0]] + TAIL_OUTER[1:] + [(206, 1172), (206, 1172)] \
    + [pt for pt in TAIL_INNER[::-1] if pt[1] >= 1130][:2]

# -- legs: ONE spine + per-point widths each; mask AND ink edges derive ------
LEG_HN_SPINE = [(255, 790), (262, 1000), (272, 1140), (278, 1232)]
LEG_HN_W = [80, 66, 56, 54]
LEG_HF_SPINE = [(310, 810), (318, 1000), (322, 1140), (324, 1232)]
LEG_HF_W = [70, 58, 48, 46]
LEG_FN_SPINE = [(710, 830), (665, 1000), (640, 1130), (624, 1262)]
LEG_FN_W = [84, 70, 58, 56]
LEG_FF_SPINE = [(760, 830), (768, 1000), (778, 1130), (784, 1262)]
LEG_FF_W = [72, 60, 50, 50]
# per-edge ink emergence cuts (y where the edge starts; the TOP is hidden by
# the body/fur curtain -- ref belly crop). outer = front edge, inner = rear.
# hn: leg is IN FRONT of the tail (ref hn/tail crop, R1 fix round 2) -- full
# emergence at the belly line; the tail's lead edge stops at the leg instead.
EMERGE = {"hn": (940, 945), "hf": (965, 950), "fn": (926, 926), "ff": (923, 923)}
# stocking tops (band cut on the leg mask; photo: front 1080-1090, hind 1070-75)
SOCK_Y = {"hn": 1070, "hf": 1075, "fn": 1085, "ff": 1090}


def _leg(spine, widths):
    """One leg = one spine + per-point widths; mask AND edges derive from it.

    Returns dict with:
      mask    -- rasterized thick path (single source of truth)
      outer   -- LEFT edge polyline (front edge, fox faces right), root->paw
      inner   -- RIGHT edge polyline (rear edge), root->paw
      toe     -- paw-arc closing outer bottom -> inner bottom (rounded sole,
                 slight forward projection: fox faces right)
    """
    o, i = _edges(spine, widths)
    ox, oy = o[-1]
    ix, iy = i[-1]
    return {
        "mask": _path_mask(spine, w0=widths[0], w1=widths[-1]),
        "outer": o,
        "inner": i,
        "toe": [(ox, oy + 9), ((ox + ix) / 2, oy + 15), (ix + 5, iy + 13),
                (ix, iy + 9)],
    }


LEGS = {
    "hn": _leg(LEG_HN_SPINE, LEG_HN_W),
    "hf": _leg(LEG_HF_SPINE, LEG_HF_W),
    "fn": _leg(LEG_FN_SPINE, LEG_FN_W),
    "ff": _leg(LEG_FF_SPINE, LEG_FF_W),
}


def _slice_at(pts, y_cut):
    """Keep the part of a polyline BELOW y_cut (legs emerge under the fur
    curtain); interpolates the cut point exactly."""
    keep, state = [], "before"
    for k in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        if state == "before":
            if (y0 < y_cut) != (y1 < y_cut):
                t = (y_cut - y0) / (y1 - y0)
                keep.append((x0 + t * (x1 - x0), y_cut))
                state = "after"
        else:
            keep.append((x0, y0))
    if state == "after":
        keep.append(pts[-1])
    return keep


def fox_masks():
    """Named region masks (float32 0..1, canvas-shaped 2400x1350)."""
    # stockings: BAND CUTS on the leg spines at SOCK_Y (derived -- no
    # hand-copied sock rectangles), photo tops front 1080-1090, hind 1070-75
    def _sock(key):
        sp = {"hn": LEG_HN_SPINE, "hf": LEG_HF_SPINE,
              "fn": LEG_FN_SPINE, "ff": LEG_FF_SPINE}[key]
        seg = [pt for pt in sp if pt[1] >= SOCK_Y[key]]
        seg.insert(0, _cross_pt(sp, SOCK_Y[key]))
        return _path_mask(seg, w0=52, w1=46)

    sock_hn_m = _sock("hn")
    sock_hf_m = _sock("hf")
    sock_fn_m = _sock("fn")
    sock_ff_m = _sock("ff")
    tip_m = _poly(TIP_OUTER + TIP_INNER[::-1], blur=3)
    sock_halo = sock_hn_m.copy()
    import cv2  # project venv always has it; blur+threshold = cheap dilate
    sock_halo = cv2.GaussianBlur(sock_halo, (0, 0), 7)
    tail_tip_m = tip_m * (1.0 - (sock_halo > 0.12).astype(np.float32))
    # tail root cap: clamp the root ellipse UNDER the back contour (MEM-009);
    # without it the root ellipse pokes above the back line (smoke check)
    tail_root_m = _e(293, 640, 40, 58, ang=-18.0, blur=6)
    back_guard = _poly([(293, 578), (255, 590), (262, 640), (293, 660),
                        (324, 640), (330, 590)])
    tail_root_m = tail_root_m * (1.0 - (back_guard > 0.5).astype(np.float32))
    tail_m = np.maximum(_poly(TAIL_OUTER + TAIL_INNER[::-1], blur=3),
                        tail_root_m)

    return {
        # -- body masses (canvas = %W*20.326+90, %H*13.5) ------------------
        # torso: the barrel UNDER the back arc (top ~560, bottom ~910)
        "torso": _e(560, 735, 360, 175, ang=0.0, blur=6),
        # chest: front column under the neck, x 770-1010, y 620-900
        "chest": _e(890, 760, 120, 140, ang=0.0, blur=6),
        # haunch: pale rounded thigh reaching the back line at the rump
        # (R1: resized -- ry 215 poked above the back arc)
        "haunch": _e(285, 795, 140, 185, ang=0.0, blur=6),
        # neck: throat column between head and chest
        "neck": _e(940, 700, 120, 140, ang=0.0, blur=8),
        # head: square profile mass, x 895-1165, y 513-783
        "head": _e(1030, 648, 135, 135, ang=0.0, blur=4),
        # muzzle wedge down to the nose, axis -36 deg
        "muzzle": _e(1090, 700, 105, 60, ang=-36.0, blur=4),
        # -- ears: triangles, bases seated INSIDE the head mass ------------
        # near ear: broadened (R1 "splayed spikes" fix), base (934,553)-
        # (1012,556), tip (933,466) [overlay-settled 41.5%W]; crown line
        # passes behind it (skull top is inside the ear triangle)
        "ear_near": _poly([(934, 553), (933, 466), (1012, 556)]),
        # far ear: broad blade leaning forward, tip (1127,469) [51%W overlay];
        # base corners seated just below the crown line (emerges from BEHIND
        # the crown -- photo occlusion); close-set against the near ear
        "ear_far": _poly([(1002, 542), (1127, 469), (1068, 596)]),
        # -- whites (bib/chin/throat stay paper under washes) ---------------
        # bib: chin -> throat -> chest floor (984,891); front edge ~984-1004,
        # boundary ~1014 behind the eye angling to ~984 at the jaw (overlay).
        # Smoke check 2026-11-26: keep INSIDE chest_front (x<=984) and the
        # floor (y<=891) -- the white must not read past the ink edge.
        "bib": np.maximum(
            _e(955, 780, 46, 85, ang=0.0, blur=10),    # throat column
            _e(920, 848, 74, 42, ang=0.0, blur=10),    # chest lobe
        ),
        "chin_cheek": _e(1010, 728, 62, 44, ang=0.0, blur=10),
        "muzzle_white": _e(1108, 748, 66, 30, ang=-36.0, blur=8),
        # face split: cream wedge below the eye, crown stays orange
        "face_cream": _e(1040, 740, 100, 55, ang=-20.0, blur=12),
        # -- tail: mask from the ONE spine + root cap (see docstring) -------
        "tail": tail_m,
        # dark tip: bottom ~25%, light gap against the near hind sock
        "tail_tip": tail_tip_m,
        # -- legs: masks from the SAME spines as the ink edges (R1 fix) -----
        "leg_hn": LEGS["hn"]["mask"],
        "leg_hf": LEGS["hf"]["mask"],
        "leg_fn": LEGS["fn"]["mask"],
        "leg_ff": LEGS["ff"]["mask"],
        # paws (small ovals at the measured paw map; front LOWER than hind)
        "paw_hn": _e(285, 1238, 30, 16, blur=3),
        "paw_hf": _e(332, 1238, 26, 15, blur=3),
        "paw_fn": _e(622, 1268, 32, 18, blur=3),
        "paw_ff": _e(788, 1268, 30, 17, blur=3),
        # stockings (black, lower ~40-45% of each leg)
        "sock_hn": sock_hn_m,
        "sock_hf": sock_hf_m,
        "sock_fn": sock_fn_m,
        "sock_ff": sock_ff_m,
        # -- features -------------------------------------------------------
        "eye": _e(1045, 662, 27, 16, ang=-10.0, blur=2.0),  # ONE eye, +15% push
        "nose": _e(1157, 743, 20, 16, blur=1.5),            # black button
        # -- stage-II aids: coat zoning (pair #6: decide boundaries) --------
        "shoulder_warm": _e(659, 635, 160, 120, ang=0.0, blur=20),
        "rump_pale": _e(330, 760, 140, 120, ang=0.0, blur=20),
        # -- stage-II aids: backdrop value plan (pair #8; keep the split) ---
        "scrub_dark": _e(700, 300, 1500, 500, ang=0.0, blur=60),  # dark-behind-body
        "grass_light": _e(1200, 1250, 1600, 300, ang=0.0, blur=60),
        # ground contact anchor (pair #7): soft shadow pool under the paws
        "contact_shadow": _e(700, 1270, 480, 40, blur=30),
    }


def body_coat():
    """The warm coat region: body masses + tail + upper legs, minus whites."""
    m = fox_masks()
    whites = np.maximum(
        np.maximum(m["bib"], np.maximum(m["chin_cheek"], m["muzzle_white"])),
        np.maximum(m["face_cream"], m["tail_tip"]),
    )
    legs = np.maximum(np.maximum(m["leg_hn"], m["leg_hf"]),
                      np.maximum(m["leg_fn"], m["leg_ff"]))
    body = np.maximum(
        np.maximum(
            np.maximum(m["torso"], m["chest"]),
            np.maximum(m["haunch"], m["neck"]),
        ),
        np.maximum(
            np.maximum(m["head"], np.maximum(m["ear_near"], m["ear_far"])),
            np.maximum(m["tail"], legs),
        ),
    ) * (1.0 - whites)
    return np.clip(body, 0.0, 1.0)


def reach(mask):
    """Distance field for set_reach (wet-edge pooling inside a region)."""
    return distance_field(mask)


def ink_paths():
    """Named pencil/ink paths (points lists, canvas coords).

    ALL underdrawing variants share THIS dict -- A/B/C diverge only in the
    BATCHES (which paths, what order, what smoothing/weights), never in the
    geometry, so the fork review compares like with like.

    R1 RESTRUCTURE (single coverage, ref-crop-verified): "silhouette" is ONE
    OPEN PATH jaw->crown; the head block fills the jaw..crown gap. The belly
    fur curtain hangs OVER the leg tops (ref belly crop) -- leg ink edges are
    SLICED from the leg spines at their emergence lines (single source of
    truth with the masks; fox2 002 lesson). The rump contour ends at the
    haunch-bottom sag where the tail's leading edge takes over (ref rump
    crop); the leading edge above the sag is an interior pencil guide.
    """
    # toe arcs: DEEPENED soles (R1: flat wedges -- +15..18px sag, rounded).
    # Catmull-smoothed in the batch; the fox faces right (bulge forward).
    def _toe(o_last, i_last):
        ox, oy = o_last
        ix, iy = i_last
        return [(ox, oy + 2), ((ox + ix) / 2 - 2, oy + 17),
                (ix + 4, iy + 15), (ix, iy + 2)]

    o, i = LEGS["hn"]["outer"][-1], LEGS["hn"]["inner"][-1]
    LEGS["hn"]["toe"] = _toe(o, i)
    o, i = LEGS["hf"]["outer"][-1], LEGS["hf"]["inner"][-1]
    LEGS["hf"]["toe"] = _toe(o, i)
    o, i = LEGS["fn"]["outer"][-1], LEGS["fn"]["inner"][-1]
    LEGS["fn"]["toe"] = _toe(o, i)
    o, i = LEGS["ff"]["outer"][-1], LEGS["ff"]["inner"][-1]
    LEGS["ff"]["toe"] = _toe(o, i)

    return {
        # the back: ONE shallow arc, shoulder apex (822,559), rump lower;
        # the arc's rump end (293,581) coincides with the tail root corner
        "back_arc_pts": [(293, 581), (500, 568), (700, 560), (822, 559),
                         (860, 555)],
        # head block: SPLIT at the near ear (crown line passes behind it).
        # head_back: occiput up the skull's back edge, ends ON the near ear's
        # leading edge; the gap to head_front is spanned by the EAR itself.
        "head_back": [(907, 594), (920, 560), (933, 545)],
        # head_front: resumes on the near ear's trailing edge -> crown -> brow
        # -> STOP dip (R1 muzzle-shape fix) -> muzzle top -> nose (single
        # crisp corner -- micro-points made catmull overshoot into a beak
        # hook) -> deep under-muzzle -> CHIN. Ends AT the chin: the
        # chin->jaw-notch->throat run belongs to the SILHOUETTE now (one
        # boundary head-side/bib); the jaw->cheek run is jaw_guide (pencil).
        "head_front": [
            (978, 522), (1000, 535), (1035, 574), (1056, 620), (1090, 650),
            (1161, 741), (1170, 762), (1170, 762), (1152, 778), (1108, 786),
            (1072, 796),
        ],
        # jaw guide: jaw NOTCH -> cheek -- the bib's top boundary behind the
        # jaw (wash decision, pencil; LANDMARKS bib entry). The chin->notch
        # run belongs to the SILHOUETTE (ink) -- drawing it here doubled the
        # line under the chin (fix3 closeup).
        "jaw_guide": [(1004, 748), (958, 700)],
        # mouth: corner line back from the nose (closed mouth -- design)
        "mouth": [(1158, 760), (1110, 770), (1078, 784)],
        # ears: STRAIGHT closed triangles (catmull bent the tips into
        # droops); repeated first point closes the path
        "ear_near": [(934, 553), (933, 466), (1012, 556), (934, 553)],
        "ear_far": [(1005, 552), (1127, 469), (1062, 600), (1005, 552)],
        # tail edges: DERIVED from TAIL_SPINE (module docstring -- fox2 002
        # lesson); kept as reference for A/B-style grammars
        "tail_top": TAIL_OUTER,
        "tail_bottom": TAIL_INNER,
        # tail leading edge ABOVE the haunch-sag occlusion: interior pencil
        # guide (paint draws the value edge; R1 topology fix)
        "tail_lead_guide": TAIL_LEAD_GUIDE,
        # dark-tip boundary guide (stage-II wash decision, inked ghosted)
        "tail_tip_line": [tuple(TIP_OUTER[0]), tuple(TIP_INNER[0])],
        # interior haunch guide (R1: haunch contour was missing -- the thigh's
        # front boundary, pencil in all variants; the mass comes at paint)
        "haunch_line": [(370, 650), (420, 730), (420, 820), (390, 880)],
        # belly: interior guide only (the silhouette owns the drawn line now)
        "belly": [(576, 891), (690, 925), (800, 918), (900, 895)],
        # legs: ink edges SLICED from the leg spines at EMERGE cuts (ref
        # belly crop: the fur curtain hides the tops). outer = front edge,
        # inner = rear edge. Near hind outer runs against the tail's dark
        # mass (rust strip in the photo), so it emerges higher (against the
        # tail mass); everything else emerges under the belly/haunch line.
        "leg_hn_outer": _slice_at(LEGS["hn"]["outer"], EMERGE["hn"][0]),
        "leg_hn_inner": _slice_at(LEGS["hn"]["inner"], EMERGE["hn"][1]),
        "leg_hf_outer": _slice_at(LEGS["hf"]["outer"], EMERGE["hf"][0]),
        "leg_hf_inner": _slice_at(LEGS["hf"]["inner"], EMERGE["hf"][1]),
        "leg_fn_outer": _slice_at(LEGS["fn"]["outer"], EMERGE["fn"][0]),
        "leg_fn_inner": _slice_at(LEGS["fn"]["inner"], EMERGE["fn"][1]),
        "leg_ff_outer": _slice_at(LEGS["ff"]["outer"], EMERGE["ff"][0]),
        "leg_ff_inner": _slice_at(LEGS["ff"]["inner"], EMERGE["ff"][1]),
        # face guides (crosses/arcs = placement only; eye/nose inked later)
        "eye_cross": [(1022, 662), (1068, 662)],
        # nose placement arc: LEFT arm only (1143,743)->(1157,741) -- the full
        # V's right arm crossed the profile line past the nose tip and poked
        # out as a spur (fix8 muzzle closeup); the nose's right side is the
        # head_front profile itself
        "nose_arc": [(1143, 743), (1157, 741)],
        # tear-line guide (fox-specific dark line eye -> muzzle)
        "tear_line": [(1060, 675), (1085, 712)],
        # variant B -- mass ghost rings (closed, catmull-smoothed in batch)
        "ring_torso": _ring(560, 735, 360, 175),
        "ring_haunch": _ring(285, 795, 140, 185),
        "ring_chest": _ring(890, 760, 120, 140),
        "ring_head": _ring(1030, 648, 135, 135),
        "ring_tail": _ring(212, 900, 80, 250),
        # variant C -- the body outline as ONE OPEN PATH (single coverage;
        # R1 topology, ref-crop-verified): CHIN -> jaw notch -> throat ->
        # chest floor -> belly -> buttock slope -> HAUNCH-BOTTOM SAG -> tail
        # leading edge below the occlusion crossing -> tip cap -> up the
        # tail outer edge -> root corner -> back arc -> neck rise -> crown
        # (the head block fills the crown..chin gap). Legs are NOT in the
        # outline (fur curtain); hard corners DOUBLED for catmull sharpness.
        "silhouette": [
            (1072, 796), (1072, 796),        # chin (head_front's end vertex)
            (1004, 748), (988, 812), (984, 860), (984, 891),  # jaw->throat->floor
            (900, 895), (800, 918), (697, 922),   # belly (full run)
            (576, 891), (450, 878),               # belly -> buttock slope
            (370, 845), (322, 892), (300, 940),   # haunch bottom sag
            *TAIL_LEAD_SIL,                       # sag -> up lead edge to root
            (340, 652), (312, 610), (297, 592), (297, 592),  # root cap -> corner
            (330, 578), (500, 568), (700, 560), (822, 559),  # back arc
            (860, 555), (890, 550), (925, 540), (950, 528), (974, 520),
        ],                                       # neck rise -> crown
        # the brush's outer contour: root corner -> outer edge -> tip cap ->
        # lead-edge stub left of the near hind leg (occlusion = leg in front)
        "tail_brush": TAIL_BRUSH,
        # paw-arc toes: close each leg between its sliced edge bottoms
        # (rounded sole, slight forward projection). DERIVED from LEGS so
        # they land exactly on the edge endpoints (fox2 single-source rule).
        "toe_hn": LEGS["hn"]["toe"],
        "toe_hf": LEGS["hf"]["toe"],
        "toe_fn": LEGS["fn"]["toe"],
        "toe_ff": LEGS["ff"]["toe"],
    }
