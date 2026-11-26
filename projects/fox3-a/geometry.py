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
- ONE visible eye (47%W, 49%H), small dark almond with dark tear-line toward the
  muzzle (fox-specific -- keep). Cartoon push: eye enlarged ~15% (54 px wide),
  round-dark with catchlight; catchlight is PAINT-stage, geometry gives the almond.
- Tail: root centre (293,662) HIGH ON THE RUMP (upper edge clamps ON the back
  contour at the rump corner (293,585) -- MEM-009 class, verified on overlay).
  Hangs nearly straight down BEHIND the near hind leg; fat teardrop widest 163 px
  (x 110-273, outer edge ~1%W) at y ~877-1012; tip DARK, tail end ~(208,1165)
  (photo's tip is black, not pale). The tip and the near hind stocking are
  ADJACENT in the photo with no daylight -- cartoon decision: thin light gap,
  tail_tip mask SUBTRACTS the sock's blurred halo so the dark masses cannot fuse
  (pair difficulty #2/#3).
- Legs: thin, black stockings on the lower ~40-45% (front tops y ~1080-1090,
  hind ~1070-1075). Front paws (622,1268)/(790,1268) sit LOWER than hind
  (285,1238)/(330,1238) -- grass stagger, keep. Far front leg ~7%W forward of
  the near one (fox faces right).
- Stage-II aids (coat zoning, backdrop bands, ground contact) included as soft
  masks; boundaries are the pair's flagged difficulty items -- decide at wash time.

CARTOON PUSH POLICY (STAGE0 design notes, style wins over reference per SS2):
the skeleton stays MEASURED (head borderline-large already; structure is never
style). Applied pushes: eye +15% kept almond+tear-line; ears kept at measured
height (~7%H) so the silhouette stays this fox. No chibi collapse. Fur scallops,
cheek fluff, catchlight = later-stage decisions, not geometry.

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
TAIL_SPINE = [(293, 640), (255, 730), (205, 850), (185, 960), (185, 1060),
              (200, 1140), (208, 1165)]
TAIL_WIDTHS = [105, 135, 160, 163, 150, 110, 60]
TAIL_OUTER, TAIL_INNER = _edges(TAIL_SPINE, TAIL_WIDTHS)
# dark tip: bottom ~20-25% of the tail (same spine, sliced from idx4:
# y 1060-1165 of the 640-1165 tail = 21% from the tip end)
TIP_SPINE = TAIL_SPINE[4:]
TIP_WIDTHS = TAIL_WIDTHS[4:]
TIP_OUTER, TIP_INNER = _edges(TIP_SPINE, TIP_WIDTHS)


def fox_masks():
    """Named region masks (float32 0..1, canvas-shaped 2400x1350)."""
    # stockings first: tail_tip subtracts the near hind sock's halo (light gap)
    sock_hn_m = _path_mask([(266, 1070), (272, 1150), (279, 1230)], w0=62, w1=54)
    sock_hf_m = _path_mask([(320, 1075), (323, 1150), (325, 1230)], w0=54, w1=46)
    sock_fn_m = _path_mask([(668, 1085), (645, 1180), (624, 1258)], w0=60, w1=56)
    sock_ff_m = _path_mask([(772, 1090), (776, 1180), (782, 1258)], w0=56, w1=50)
    gap = api.ellipse_mask(0, 0, 1, 1, blur=0)  # placeholder replaced below
    tip_m = _poly(TIP_OUTER + TIP_INNER[::-1], blur=3)
    sock_halo = sock_hn_m.copy()
    import cv2  # project venv always has it; blur+threshold = cheap dilate
    sock_halo = cv2.GaussianBlur(sock_halo, (0, 0), 7)
    tail_tip_m = tip_m * (1.0 - (sock_halo > 0.12).astype(np.float32))

    return {
        # -- body masses (canvas = %W*20.326+90, %H*13.5) ------------------
        # torso: the barrel UNDER the back arc (top ~560, bottom ~910)
        "torso": _e(560, 735, 360, 175, ang=0.0, blur=6),
        # chest: front column under the neck, x 770-1010, y 620-900
        "chest": _e(890, 760, 120, 140, ang=0.0, blur=6),
        # haunch: pale rounded thigh reaching the back line at the rump
        "haunch": _e(280, 790, 150, 215, ang=0.0, blur=6),
        # neck: throat column between head and chest
        "neck": _e(940, 700, 120, 140, ang=0.0, blur=8),
        # head: square profile mass, x 895-1165, y 513-783
        "head": _e(1030, 648, 135, 135, ang=0.0, blur=4),
        # muzzle wedge down to the nose, axis -36 deg
        "muzzle": _e(1090, 700, 105, 60, ang=-36.0, blur=4),
        # -- ears: triangles, bases seated INSIDE the head mass ------------
        # near ear: base (944,553)-(994,553) [42-44.5%W], tip (933,466)
        # [overlay-settled 41.5%W]; leans back ~22 deg
        "ear_near": _poly([(944, 553), (933, 466), (994, 553)]),
        # far ear: narrow blade leaning forward, tip (1127,469) [51%W overlay];
        # base corners seated INSIDE the head mass (below the crown line) so
        # the blade reads as emerging from BEHIND the crown (photo occlusion;
        # smoke check 2026-11-26: floating base corners read detached)
        "ear_far": _poly([(1030, 570), (1127, 469), (1078, 635)]),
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
        # -- tail: from the ONE spine (edges derived, see module docstring) -
        "tail": _poly(TAIL_OUTER + TAIL_INNER[::-1], blur=3),
        # dark tip: bottom ~25%, light gap against the near hind sock
        "tail_tip": tail_tip_m,
        # -- legs: tops INSIDE body masses (MEM-011), paws at measured map --
        "leg_hn": _path_mask([(255, 790), (262, 1000), (272, 1140), (278, 1232)],
                             w0=80, w1=54),
        "leg_hf": _path_mask([(310, 810), (318, 1000), (322, 1140), (324, 1232)],
                             w0=70, w1=48),
        # near front leg: upper half slants back ~11 deg, lower near-vertical
        "leg_fn": _path_mask([(710, 830), (665, 1000), (640, 1130), (624, 1262)],
                             w0=84, w1=56),
        "leg_ff": _path_mask([(760, 830), (768, 1000), (778, 1130), (784, 1262)],
                             w0=72, w1=50),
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
    """
    return {
        # the back: ONE shallow arc, shoulder apex (822,559), rump lower;
        # ENDS at the withers (860,555) -- the crown rise belongs to the
        # head block's neck_back (000); drawing both double-lined the neck
        "back_arc": [(293, 581), (500, 568), (700, 560), (822, 559), (860, 555)],
        # head block: closed square profile (occiput -> crown -> brow ->
        # nose -> under-muzzle -> chin -> jaw -> cheek -> close)
        "head_outline": [
            (907, 594), (930, 545), (974, 520), (1000, 535), (1035, 574),
            (1090, 650), (1150, 733), (1157, 748), (1155, 758), (1105, 763),
            (1065, 776), (1004, 743), (950, 690),
        ],
        # mouth: corner line back from the nose (closed mouth -- design)
        "mouth": [(1155, 754), (1105, 760), (1065, 776)],
        # neck back edge: crown merges into the back line (starts at the
        # crown, joins back_arc's end -- single coverage of the neck line)
        "neck_back": [(974, 520), (940, 540), (900, 555), (860, 555)],
        # ears: outer triangles (bases seated on the skull, tips high);
        # far ear's base corners sit INSIDE the head mass (emerges from
        # behind the crown -- photo occlusion, smoke-check fix 2026-11-26)
        "ear_near": [(944, 553), (933, 466), (994, 553)],
        "ear_far": [(1030, 570), (1127, 469), (1078, 635)],
        # tail edges: DERIVED from TAIL_SPINE (module docstring -- fox2 002
        # lesson); upper edge clamps ON the rump corner via the spine start
        "tail_top": TAIL_OUTER,
        "tail_bottom": TAIL_INNER,
        "tail_cap": [tuple(TAIL_INNER[-1]), (208, 1165), tuple(TAIL_OUTER[-1])],
        # dark-tip boundary guide (stage-II wash decision, inked ghosted)
        "tail_tip_line": [tuple(TIP_OUTER[0]), tuple(TIP_INNER[0])],
        # rump rear edge: tail root down the rump contour to the groin
        "rump_edge": [(293, 585), (285, 650), (290, 720), (315, 790),
                      (370, 845), (450, 878), (576, 891)],
        # belly: groin -> sag (690,925) -> chest bottom (900,895)
        "belly": [(576, 891), (690, 925), (800, 918), (900, 895)],
        # chest front: chest floor (984,891) up to the THROAT notch (1004,
        # 743-758 = under-muzzle/chin corner) -- NOT up to the jaw corner
        # itself; the 750-900 segment must NOT cross the head block (the
        # gate caught the throat line slicing through the cheek). The face's
        # cream boundary (000 head block + face_cream mask) owns that zone.
        "chest_front": [(984, 891), (992, 810), (1004, 758)],
        # legs (two edge lines each; tops inside masses, paws at paw masks)
        "leg_hn_outer": [(255, 790), (262, 1000), (272, 1140), (278, 1232)],
        "leg_hn_inner": [(300, 800), (305, 1000), (305, 1140), (305, 1232)],
        "leg_hf_outer": [(310, 810), (318, 1000), (322, 1140), (324, 1232)],
        "leg_hf_inner": [(350, 820), (352, 1000), (348, 1140), (344, 1232)],
        "leg_fn_outer": [(710, 830), (665, 1000), (640, 1130), (624, 1262)],
        "leg_fn_inner": [(745, 840), (700, 1000), (675, 1130), (660, 1262)],
        "leg_ff_outer": [(760, 830), (768, 1000), (778, 1130), (784, 1262)],
        "leg_ff_inner": [(795, 840), (802, 1000), (810, 1130), (816, 1262)],
        # face guides (crosses/arcs = placement only; eye/nose inked later)
        "eye_cross": [(1022, 662), (1068, 662)],
        "nose_arc": [(1143, 743), (1157, 735), (1171, 743)],
        # tear-line guide (fox-specific dark line eye -> muzzle)
        "tear_line": [(1060, 675), (1085, 712)],
        # variant B -- mass ghost rings (closed, catmull-smoothed in batch)
        "ring_torso": _ring(560, 735, 360, 175),
        "ring_haunch": _ring(280, 790, 150, 215),
        "ring_chest": _ring(890, 760, 120, 140),
        "ring_head": _ring(1030, 648, 135, 135),
        "ring_tail": _ring(212, 900, 80, 250),
        # variant C -- ONE continuous body silhouette recombined from the
        # measured edges (fox2 pattern): tail tip -> up tail outer edge ->
        # back_arc -> neck/chest front down -> belly right-to-left -> rump
        # bottom up to the tail ROOT CORNER -> down the tail inner edge ->
        # tip. Head block NOT part of it (shared 000 already draws the head).
        # The tail-root corner (293,585) appears TWICE (once arriving along
        # the back, once leaving down the inner edge) so the junction cannot
        # open a gap (fox2 silhouette-lesson).
        "silhouette": [
            tuple(TAIL_OUTER[-1]),
            *TAIL_OUTER[::-1][1:],          # up the outer edge to the root
            (272, 570),                     # root corner arrival clamp
            (500, 568), (700, 560), (822, 559), (860, 555),   # back arc
            (905, 560), (960, 620),         # withers -> throat notch rise
            (984, 750), (984, 891),                           # throat->floor
            (900, 895), (800, 918), (690, 925), (576, 891),   # belly
            (450, 878), (370, 845), (315, 790), (290, 720),   # rump bottom
            (285, 650), (293, 585),                           # up to the root
            (282, 640),                     # root corner departure clamp
            *TAIL_INNER[1:],                # down the inner edge
        ],
        # toe lines: close each leg between its edge-pair ends (paw front);
        # shared by all variants -- no open-bottomed sticks (stick-legs class)
        "toe_hn": [(278, 1232), (305, 1232)],
        "toe_hf": [(324, 1232), (344, 1232)],
        "toe_fn": [(624, 1262), (660, 1262)],
        "toe_ff": [(784, 1262), (816, 1262)],
        "tail_cap2": [tuple(TAIL_INNER[-1]), tuple(TAIL_OUTER[-1])],
    }
