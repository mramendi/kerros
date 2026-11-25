"""009_face — ink face features v2 ported to fox2's frontal head: lid-arc
eyes with amber iris glazes, filled nose blob, converging tear marks, outer
ear rims, anchored W mouth, whisker follicle dots, cheek ticks. Layer: face."""

import numpy as np

from geometry import fox_masks
from kerros import api

LAYER = "face"


def commands(ctx):
    m = fox_masks()
    zone = np.maximum(np.maximum(np.maximum(m["head"], m["neck"]), m["bib"]),
                      np.maximum(m["muzzle_white"],
                                 np.maximum(m["ear_l"], m["ear_r"])))
    ctx.set_ink_reach(zone)

    def arc(cx, cy, rx, ry, a0, a1, rot, n=9):
        """Open arc from angle a0 to a1 (radians) on a rotated ellipse."""
        pts = []
        for i in range(n + 1):
            t = a0 + (a1 - a0) * i / n
            x = rx * np.cos(t)
            y = ry * np.sin(t)
            pts.append((cx + x * np.cos(rot) - y * np.sin(rot),
                        cy + x * np.sin(rot) + y * np.cos(rot)))
        return pts

    # warm iris glaze under the ink (amber hint in each eye); fox2's measured
    # eye masks are at (1845,498)/(1983,500), same size (near-frontal face)
    api.glaze(cv, api.ellipse_mask(1845, 498, 11, 9, blur=3),
              (0.48, 0.26, 0.10), a=0.55, seed=271)
    api.glaze(cv, api.ellipse_mask(1983, 500, 11, 9, blur=3),
              (0.48, 0.26, 0.10), a=0.55, seed=272)
    # pupils: small dark fills, offset toward the nose (the downward gaze)
    api.glaze(cv, api.ellipse_mask(1850, 504, 7, 6, blur=2),
              (0.08, 0.06, 0.06), a=0.8, seed=273)
    api.glaze(cv, api.ellipse_mask(1978, 506, 7, 6, blur=2),
              (0.08, 0.06, 0.06), a=0.8, seed=274)
    # nose: FILLED dark blob in the nose mask, not an outline
    api.glaze(cv, m["nose"], (0.10, 0.08, 0.08), a=0.85, seed=275)

    dark = ctx.new_ink()
    # left eye: heavy upper lid, lighter lower lid, corners open; tilt -0.15
    dark.line(arc(1845, 498, 17, 13, np.pi * 1.05, np.pi * 1.95, -0.15),
              w0=3.4, seed=280)
    dark.line(arc(1845, 498, 17, 13, np.pi * 0.10, np.pi * 0.90, -0.15),
              w0=2.0, seed=281)
    # right eye, mirrored tilt +0.15, same size (frontality is the fox2 fact)
    dark.line(arc(1983, 500, 17, 13, np.pi * 1.05, np.pi * 1.95, 0.15),
              w0=3.4, seed=282)
    dark.line(arc(1983, 500, 17, 13, np.pi * 0.10, np.pi * 0.90, 0.15),
              w0=2.0, seed=283)
    # tear marks: inner corners converge toward the nose junction (~1929,590)
    dark.line([(1861, 506), (1877, 530), (1890, 552)], w0=2.4, seed=284)
    dark.line([(1967, 508), (1955, 532), (1944, 556)], w0=2.4, seed=285)
    # nose rim: just the top edge highlight boundary
    dark.line([(1915, 607), (1923, 596), (1937, 595), (1945, 603)],
              w0=2.0, seed=286)
    # mouth: anchored at the nose bottom, soft W on the chin fur
    dark.line([(1929, 637), (1925, 654)], w0=2.4, seed=287)
    dark.line([(1925, 654), (1911, 660)], w0=1.9, seed=288)
    dark.line([(1925, 654), (1941, 661)], w0=1.9, seed=289)
    # ear rims on the OUTER edges (v1 lesson: no slits through the middle):
    # trace the painted ear-mask contour (ear_l/ear_r ellipses), inset ~5 px,
    # lower-outer shoulder up to the tip region; masks win over the triangle
    # guides (the ellipse is the mass batch 005 actually glazed)
    dark.line([(1737, 232), (1729, 258), (1727, 286), (1729, 315),
               (1737, 343)], w0=2.0, seed=290)
    dark.line([(2109, 216), (2122, 239), (2129, 267), (2130, 298),
               (2126, 329)], w0=2.0, seed=291)
    ctx.apply_ink(dark, col=(0.10, 0.08, 0.08), op=0.85)

    brown = ctx.new_ink()
    # whisker follicle dots on the white muzzle, arced around the nose mask
    for (x0, y0), seed in (((1914, 566), 292), ((1912, 582), 293),
                           ((1954, 568), 294), ((1966, 586), 295),
                           ((1978, 604), 296)):
        brown.line([(x0, y0), (x0 + 4, y0 + 3)], w0=1.4, seed=seed)
    # cheek fur ticks down from the cheekbone, on the pale cheek white
    for (x0, y0), seed in (((1832, 588), 297), ((1846, 602), 298),
                           ((1860, 614), 299)):
        brown.line([(x0, y0), (x0 - 8, y0 + 16)], w0=1.5, seed=seed)
    ctx.apply_ink(brown, col=(0.35, 0.22, 0.16), op=0.55)
    ctx.set_ink_reach(None)
    ctx.log("face v2 (frontal fox2 port): lid-arc eyes with amber iris + "
            "pupil fills, filled nose, converging tear marks, outer ear rims, "
            "anchored mouth, whisker dots + cheek ticks")
