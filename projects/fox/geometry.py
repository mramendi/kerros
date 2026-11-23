"""Project-local geometry for the fox painting (2400x1350).

Transcribed from the reference photo (see reference/red_fox_rautas.jpg,
Wikimedia Commons, "Portrait of a red fox in Rautas fjallurskog").

Proportion notes from measuring the photo:
- Body runs as a diagonal mass: shoulder top ~(1450,290) down to rump ~(950,430).
- The fox occupies roughly x 260..1960, y 100..910; feet sink into snow ~y 900.
- Head is a 3/4 turn toward the viewer at ~(1815,315); muzzle points down-left.
- Tail sweeps down-left to a white tip at ~(280,1130).
- Snow = bare paper (negative space); only drift shadows are painted.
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
    """Named region masks (all float32 0..1, canvas-shaped)."""
    return {
        # -- body masses -----------------------------------------------
        "body": np.maximum(_path_mask(
            [(1480, 350), (1330, 330), (1170, 370), (1030, 420), (950, 460)],
            w0=210, w1=250,
        ), np.maximum(_e(1560, 430, 200, 160, ang=0.35),
                      _e(1050, 470, 190, 150, ang=-0.25))),
        # shoulder/chest + rump masses united
        "neck": _e(1640, 480, 130, 150, ang=0.5),
        "head": _e(1815, 315, 118, 92, ang=0.45),
        "muzzle": _e(1832, 392, 58, 40, ang=0.55),
        "ear_l": _e(1745, 178, 46, 68, ang=-0.30),
        "ear_r": _e(1905, 168, 50, 72, ang=0.22),
        # -- white bib: cheeks + chest (stays paper under body glazes) --
        # (blurred hard: the fur boundary must fade gradually into the coat)
        "bib": np.maximum(_e(1700, 520, 155, 135, ang=0.25, blur=14),
                          _e(1775, 445, 90, 70, ang=0.35, blur=10)),
        "muzzle_white": _e(1818, 400, 48, 34, ang=0.55, blur=8),
        # -- tail: brush along a curve, white tip at the end -----------
        "tail": _path_mask(
            [(900, 490), (740, 620), (560, 800), (420, 990), (300, 1120)],
            w0=175, w1=95,
        ),
        "tail_tip": _path_mask(
            [(400, 995), (345, 1065), (295, 1125)], w0=95, w1=70, blur=10,
        ),
        # -- legs (black socks) -----------------------------------------
        "leg_fl": _path_mask([(1668, 640), (1682, 770), (1692, 905)], w0=68, w1=54),
        "leg_fr": _path_mask([(1768, 620), (1786, 750), (1798, 885)], w0=66, w1=52),
        "leg_bl": _path_mask([(1215, 730), (1198, 820), (1182, 905)], w0=74, w1=58),
        "socks": np.maximum(_e(1695, 855, 62, 90, blur=6),
                            np.maximum(_e(1800, 840, 60, 88, blur=6),
                                       _e(1188, 860, 66, 92, blur=6))),
        # -- features ----------------------------------------------------
        "eye_l": _e(1768, 308, 17, 14, blur=2.0),
        "eye_r": _e(1898, 303, 17, 14, blur=2.0),
        "nose": _e(1850, 428, 18, 15, blur=1.5),
        # -- snow drifts (soft shadows; snow itself stays paper) --------
        "under_shadow": _e(1290, 945, 430, 62, blur=30),
        "drift_left": _e(880, 1195, 560, 85, blur=42),
        "drift_mid": _e(1500, 1130, 420, 80, blur=40),
        "drift_right": _e(1900, 1060, 330, 75, blur=38),
        "drift_far": _e(430, 1000, 290, 70, blur=36),
        # -- snow crust on the forehead (from the photo) -----------------
        "forehead_snow": _e(1866, 292, 56, 22, ang=0.30, blur=9),
        # -- added at coat-completion stage (batch 003) ------------------
        "neck_bridge": _e(1738, 398, 74, 58, ang=0.55, blur=6),
        # -- 009 polish: bib softening + head seating (new entries; none of
        #    these names are referenced by earlier accepted batches) --
        "bib_ring": _e(1700, 520, 165, 145, ang=0.25, blur=26),
        "throat_seat": _e(1762, 425, 52, 34, ang=0.75, blur=10),
        "ear_inner_l": _e(1748, 192, 26, 40, ang=-0.30, blur=4),
        "ear_inner_r": _e(1908, 184, 28, 42, ang=0.22, blur=4),
        "belly_line": _path_mask(
            [(1000, 690), (1120, 762), (1188, 750)], w0=62, w1=40, blur=8,
        ),
        # -- added at socks stage (batch 004) ----------------------------
        "tail_saddle": _path_mask(
            [(930, 460), (770, 590), (590, 770), (450, 960), (330, 1090)],
            w0=120, w1=60, blur=6,
        ),
        "ear_tips": _e(1746, 142, 38, 32, ang=-0.30, blur=5),
        "ear_tips_r": _e(1908, 134, 40, 34, ang=0.22, blur=5),
        "rump_zone": _e(1035, 470, 175, 145, ang=-0.25, blur=12),
    }


def body_minus_bib():
    """The orange coat region: body + neck + head + tail, minus whites/socks."""
    m = fox_masks()
    whites = np.maximum(m["bib"], np.maximum(m["muzzle_white"], m["tail_tip"]))
    body = np.maximum(np.maximum(m["body"], np.maximum(m["neck"], m["head"])),
                      m["tail"]) * (1.0 - whites)
    return np.clip(body, 0.0, 1.0)


def reach(mask):
    """Distance field for set_reach (wet-edge pooling inside a region)."""
    return distance_field(mask)


def ink_paths():
    """Named pencil/ink paths (points lists), from the same measuring pass."""
    return {
        "back": [(1470, 292), (1330, 308), (1195, 345), (1060, 398), (952, 432)],
        # rump round -> belly -> hind leg: one connected gesture
        "rump_belly": [(952, 432), (920, 560), (990, 680), (1120, 760),
                       (1185, 745)],
        "hind_leg": [(1185, 745), (1188, 830), (1180, 905)],
        "tail_top": [(935, 448), (760, 585), (565, 775), (415, 975), (305, 1128)],
        # bottom edge stops before the white tip (no crossing)
        "tail_bottom": [(872, 580), (718, 712), (575, 862), (492, 1000)],
        "chest": [(1638, 455), (1652, 555), (1670, 648)],
        # head mass: crown -> brow -> cheek -> jaw (a closed-ish block)
        "head_outline": [(1755, 262), (1812, 238), (1876, 250), (1922, 292),
                         (1906, 352), (1856, 396), (1800, 408), (1742, 370),
                         (1718, 318), (1755, 262)],
        "head_cheek": [(1722, 330), (1762, 412), (1820, 452)],
        "ear_outer": [(1692, 238), (1748, 112), (1802, 240)],
        "ear_inner": [(1858, 240), (1912, 96), (1958, 236)],
        "leg_fl": [(1668, 642), (1682, 770), (1692, 902)],
        "leg_fr": [(1768, 622), (1786, 752), (1798, 886)],
        "leg_bl": [(1212, 738), (1196, 822), (1182, 902)],
        "eye_cross_l": [(1750, 308), (1786, 308)],
        "eye_cross_r": [(1880, 303), (1916, 303)],
        "nose_arc": [(1832, 428), (1850, 414), (1868, 428)],
        "drift_a": [(180, 1030), (420, 1062), (700, 1080)],
        "drift_b": [(1500, 1120), (1780, 1090), (2020, 1058)],
    }
