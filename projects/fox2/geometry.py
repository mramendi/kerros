"""Project-local geometry for fox2 (2400x1350).

Measured from the reference photo (projects/fox2/reference/red_fox_rautas.jpg,
Wikimedia Commons, "Portrait of a red fox in Rautas fjallurskog (cropped)",
ClaudiaTen, CC BY-SA 4.0) on 2026-11-25: HSV-mask profile measurement in
ORIGINAL photo pixels (3459x2292), landmark-overlay check
(/srv/ssd/tmp/opencode/fox2-ref/landmark_check.png), then mapped to canvas at
fit-height scale 0.589 with left offset 232: canvas = (orig_x*0.589+232, orig_y*0.589).

POSE READING (this is a NEAR-FRONTAL 3/4 portrait, head toward the viewer,
body angled away left; NOT a side profile):
- ONE back arc, apex = shoulder crest orig (1694,161); no second high point.
  The tail leaves from the arc's LEFT SLOPE at orig ~(1350,300), not a rump
  crest. (Corrects the v1 post-mortem claim, which read a side profile.)
- Head is huge in frame (~1/3), nearly frontal: eyes orig (2738,846)/(2973,848),
  nose (2880,1037), chin (2870,1120), crown (2867,514), cheeks (2560,1090)/
  (3195,1074), ear tips (2610,350)/(3148,374), ear bases (2509,670)/(2712,646)/
  (3078,631)/(3296,654).
- Body hangs from the arc: chest/front legs under the head, barrel left of
  center, haunch mass far left (orig x 1300..2000, y 950..1500).
- Four socks (dark blobs, orig): front-near (2685,1742), front-far (2980,1623)
  paw HIGHER in snow; hind-near (2409,1807); hind-far (1546,1678) highest.
- Tail: S-curve down-left, spine orig ~(1350,300),(1000,600),(700,950),
  (450,1400),(330,1800); base width ~370 px tapering to ~250; white tip below
  y~1700, tip end orig (315,1877) = the lowest fox point.
- Belly line sags slightly at orig y~1430-1500 between hind leg and chest.
- Snow: cool shadow pools under belly/feet; snow surface stays near-white paper.
"""

import numpy as np

from kerros import api
from kerros.geometry import distance_field


def _e(cx, cy, rx, ry, ang=0.0, blur=0.0):
    return api.ellipse_mask(cx, cy, rx, ry, ang=ang, blur=blur)


def _path_mask(center, w0, w1=None, blur=2.0):
    """thick_path_poly returns polygon POINTS; rasterize to a mask."""
    return api.poly_mask(api.thick_path_poly(center, w0, w1=w1), blur=blur)


def fox_masks():
    """Named region masks (float32 0..1, canvas-shaped 2400x1350)."""
    return {
        # -- body masses (canvas coords; orig landmark * 0.589 + (232,0)) --
        "torso": _e(1420, 480, 340, 390, ang=0.0, blur=6),
        "chest": _e(1830, 600, 240, 330, ang=0.2, blur=6),
        "haunch": _e(1200, 700, 210, 180, ang=-0.25, blur=6),
        "neck": _e(1720, 420, 130, 160, ang=0.5, blur=6),
        "head": _e(1927, 470, 205, 185, ang=0.0, blur=4),
        "muzzle": _e(1929, 590, 60, 45, ang=0.1, blur=4),
        "ear_l": _e(1790, 295, 68, 105, ang=-0.1, blur=3),
        "ear_r": _e(2060, 300, 75, 112, ang=0.12, blur=3),
        # -- whites (bib/muzzle/brow/tail tip stay paper under washes) ----
        "bib": np.maximum(
            _e(1925, 765, 215, 205, ang=0.0, blur=14),
            _e(1900, 650, 120, 90, ang=0.0, blur=10),
        ),
        "muzzle_white": _e(1960, 560, 55, 75, ang=0.1, blur=8),
        "brow_snow": _e(1974, 427, 45, 20, ang=0.0, blur=9),
        # -- tail: spine from the back arc's left slope, S down-left ------
        "tail": _path_mask(
            [(1027, 177), (821, 353), (644, 559), (497, 824), (426, 1060)],
            w0=215, w1=130,
        ),
        "tail_tip": _path_mask(
            [(460, 940), (430, 1030), (415, 1095)], w0=130, w1=95, blur=10
        ),
        # -- legs: tops INSIDE body masses, both hind legs present --------
        "leg_fl": _path_mask([(1800, 850), (1810, 930), (1813, 1010)], w0=58, w1=46),
        "leg_fr": _path_mask([(1950, 820), (1972, 890), (1987, 945)], w0=50, w1=40),
        "leg_hn": _path_mask([(1560, 820), (1620, 950), (1651, 1045)], w0=66, w1=52),
        "leg_hf": _path_mask([(1150, 850), (1145, 920), (1143, 970)], w0=54, w1=42),
        # socks (dark paw fades)
        "sock_fn": _e(1813, 1000, 40, 55, blur=6),
        "sock_ff": _e(1987, 935, 35, 48, blur=6),
        "sock_hn": _e(1651, 1035, 45, 60, blur=6),
        "sock_hf": _e(1143, 960, 40, 52, blur=6),
        # -- features -----------------------------------------------------
        "eye_l": _e(1845, 498, 17, 14, blur=2.0),
        "eye_r": _e(1983, 500, 17, 14, blur=2.0),
        "nose": _e(1929, 611, 20, 16, blur=1.5),
        # -- snow shadow pools (snow surface itself stays paper) ----------
        "under_shadow": _e(1500, 1000, 420, 55, blur=30),
        "drift_left": _e(450, 1150, 280, 60, blur=40),
        "drift_right": _e(2050, 1000, 300, 65, blur=40),
        "drift_far": _e(250, 900, 250, 60, blur=36),
        # -- 007 saddle + root bridge (washes gate 2026-11-25): the photo's
        #    grey-brown grizzle runs as ONE mass from the withers along the
        #    back onto the tail's upper side; the wash masks had a paper gap
        #    at the tail root (torso ellipse edge vs tail band root) -- the
        #    same unseated-appendage defect class that killed v1's tail.
        "saddle": _e(1280, 215, 240, 95, ang=-7.0, blur=18),
        "root_bridge": _e(1050, 250, 130, 110, ang=-0.35, blur=14),
        # -- 013 polish (tail phases 2026-11-25): throat_seat/bib_ring and
        #    friends above still carry v1 coordinates (stale, frozen).
        #    throat_seat2 is the MEASURED fox2 notch: below the chin
        #    (head_outline bottom ~y672), on the bib's upper lobe.
        "throat_seat2": _e(1929, 700, 90, 45, ang=0.0, blur=10),
    }


def body_minus_bib():
    """The orange coat region: body masses + tail, minus whites/socks."""
    m = fox_masks()
    whites = np.maximum(
        np.maximum(m["bib"], np.maximum(m["muzzle_white"], m["brow_snow"])),
        m["tail_tip"],
    )
    body = np.maximum(
        np.maximum(np.maximum(m["torso"], m["chest"]), np.maximum(m["haunch"], m["neck"])),
        np.maximum(np.maximum(m["head"], m["ear_l"]), np.maximum(m["ear_r"], m["tail"])),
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
        # the back: ONE arc, apex (1230,95) = shoulder crest
        "back_arc": [(1407, 127), (1330, 105), (1230, 95), (1140, 120), (1027, 177)],
        # right side: withers -> chest front edge behind the bib
        "chest_slope": [(1407, 127), (1528, 194), (1616, 295), (1676, 471), (1700, 620)],
        # left side: tail root down the rump's left edge to the belly
        "rump_edge": [(1027, 177), (990, 350), (1030, 550), (1150, 750), (1300, 860)],
        # belly: slight sag, hind leg to chest
        "belly": [(1300, 860), (1450, 900), (1560, 905), (1700, 880)],
        # tail: top edge full length from the arc's left slope
        "tail_top": [(1027, 177), (821, 353), (644, 559), (497, 824), (426, 1060)],
        # tail bottom edge, parallel, stops before the white tip
        "tail_bottom": [(1090, 240), (900, 420), (720, 640), (560, 890), (480, 1030)],
        # head block: frontal skull, closed
        "head_outline": [
            (1740, 642), (1735, 480), (1760, 360), (1830, 310), (1920, 303),
            (2010, 310), (2080, 360), (2110, 480), (2114, 633), (2020, 672),
            (1920, 680), (1820, 672), (1740, 642),
        ],
        "head_cheek": [(1740, 642), (1830, 668), (1920, 680), (2020, 672), (2114, 633)],
        # ears: outer triangles (bases on the skull arc, tips high)
        "ear_outer_l": [(1710, 395), (1769, 206), (1829, 381)],
        "ear_outer_r": [(2045, 372), (2085, 220), (2172, 385)],
        # legs (tops inside masses, paws at measured socks)
        "leg_front_near": [(1800, 850), (1810, 930), (1813, 1010)],
        "leg_front_far": [(1950, 820), (1972, 890), (1987, 945)],
        "leg_hind_near": [(1560, 820), (1620, 950), (1651, 1045)],
        "leg_hind_far": [(1150, 850), (1145, 920), (1143, 970)],
        # face guides (eyes/nose get inked later; crosses = placement only)
        "eye_cross_l": [(1828, 498), (1862, 498)],
        "eye_cross_r": [(1966, 500), (2000, 500)],
        "nose_arc": [(1911, 611), (1929, 598), (1947, 611)],
        # snow shadow pool edges (guides only; snow stays paper)
        "drift_a": [(150, 930), (700, 960), (1250, 1000)],
        "drift_b": [(1300, 1030), (1800, 1060), (2300, 1080)],
        # mass ghost rings for the ellipse-first variant (B):
        # ring outlines around the four big masses (closed, 24-pt)
        "ring_torso": [(1080, 480), (1084, 369), (1097, 265), (1118, 175),
                       (1146, 108), (1180, 74), (1420, 90), (1660, 74),
                       (1694, 108), (1722, 175), (1743, 265), (1756, 369),
                       (1760, 480), (1756, 591), (1743, 695), (1722, 785),
                       (1694, 852), (1660, 886), (1420, 870), (1180, 886),
                       (1146, 852), (1118, 785), (1097, 695), (1084, 591),
                       (1080, 480)],
        "ring_haunch": [(990, 700), (997, 636), (1017, 578), (1048, 533),
                        (1087, 507), (1200, 520), (1313, 507), (1352, 533),
                        (1383, 578), (1403, 636), (1410, 700), (1403, 764),
                        (1383, 822), (1352, 867), (1313, 893), (1200, 880),
                        (1087, 893), (1048, 867), (1017, 822), (997, 764),
                        (990, 700)],
        "ring_chest": [(1590, 600), (1595, 521), (1609, 448), (1631, 388),
                       (1659, 347), (1830, 270), (2001, 347), (2029, 388),
                       (2051, 448), (2065, 521), (2070, 600), (2065, 679),
                       (2051, 752), (2029, 812), (2001, 853), (1830, 930),
                       (1659, 853), (1631, 812), (1609, 752), (1595, 679),
                       (1590, 600)],
        "ring_head": [(1722, 470), (1726, 411), (1738, 356), (1757, 312),
                      (1782, 282), (1927, 285), (2072, 282), (2097, 312),
                      (2116, 356), (2128, 411), (2132, 470), (2128, 529),
                      (2116, 584), (2097, 628), (2072, 658), (1927, 655),
                      (1782, 658), (1757, 628), (1738, 584), (1726, 529),
                      (1722, 470)],
        # variant C -- ONE continuous body silhouette, recombined from the
        # measured edges: tail tip -> up tail_top -> back_arc -> chest_slope
        # -> chest front down -> belly (right to left) -> up rump_edge ->
        # down tail_bottom toward the tip. The head block is NOT part of it
        # (the shared batch already draws the head).
        "silhouette": [            (426, 1060), (497, 824), (644, 559), (821, 353), (1027, 177),
            (1140, 120), (1230, 95), (1330, 105), (1407, 127),
            (1528, 194), (1616, 295), (1676, 471), (1700, 620),
            (1700, 700), (1700, 780), (1700, 880),
            (1560, 905), (1450, 900), (1300, 860),
            (1150, 750), (1030, 550), (990, 350),
            (900, 420), (720, 640), (560, 890), (480, 1030),
        ],
        # -- 002 tail-edge fix (gate 2026-11-25): the drawn tail band read
        #    ~half the measured width because tail_top is the SPINE, not the
        #    upper edge. tail_upper = true upper edge, root clamped ON the
        #    topline corner (1027,177), ~90-100 px above-left of the spine,
        #    converging to the tip end; tail_cap closes the tip between
        #    tail_bottom's end and tail_upper's end.
        "tail_upper": [(1027, 177), (780, 270), (570, 500), (430, 790), (415, 1080)],
        "tail_cap": [(480, 1030), (445, 1068), (415, 1082)],
        # (007's saddle/root_bridge MASKS live in fox_masks(), not here --
        # the first draft of that batch appended them to the wrong dict.)
    }
