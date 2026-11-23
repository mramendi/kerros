"""006_face — ink features v2: lid arcs, filled nose, converging tear marks,
ear-edge rims, anchored mouth. Layer: face."""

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

    # warm iris glaze under the ink (amber hint in each eye)
    api.glaze(cv, api.ellipse_mask(1766, 312, 11, 9, blur=3),
              (0.48, 0.26, 0.10), a=0.55, seed=271)
    api.glaze(cv, api.ellipse_mask(1896, 307, 11, 9, blur=3),
              (0.48, 0.26, 0.10), a=0.55, seed=272)
    # pupils: small dark fills, offset toward the nose (the downward gaze)
    api.glaze(cv, api.ellipse_mask(1774, 315, 7, 6, blur=2),
              (0.08, 0.06, 0.06), a=0.8, seed=273)
    api.glaze(cv, api.ellipse_mask(1890, 310, 7, 6, blur=2),
              (0.08, 0.06, 0.06), a=0.8, seed=274)
    # nose: FILLED dark blob in the nose mask, not an outline
    api.glaze(cv, m["nose"], (0.10, 0.08, 0.08), a=0.85, seed=275)

    dark = ctx.new_ink()
    # left eye: heavy upper lid, lighter lower lid, corners open
    dark.line(arc(1768, 310, 18, 12, np.pi * 1.05, np.pi * 1.95, -0.22),
              w0=3.4, seed=280)
    dark.line(arc(1768, 310, 18, 12, np.pi * 0.10, np.pi * 0.90, -0.22),
              w0=2.0, seed=281)
    # right eye, mirrored tilt
    dark.line(arc(1898, 305, 18, 12, np.pi * 1.05, np.pi * 1.95, 0.18),
              w0=3.4, seed=282)
    dark.line(arc(1898, 305, 18, 12, np.pi * 0.10, np.pi * 0.90, 0.18),
              w0=2.0, seed=283)
    # tear marks: inner corners converge toward the muzzle/nose junction
    dark.line([(1784, 318), (1796, 342), (1806, 366)], w0=2.4, seed=284)
    dark.line([(1882, 320), (1874, 344), (1866, 368)], w0=2.4, seed=285)
    # nose rim: just the top edge highlight boundary
    dark.line([(1836, 424), (1844, 413), (1858, 412), (1866, 420)],
              w0=2.0, seed=286)
    # mouth: anchored at the nose bottom, soft W on the chin fur
    dark.line([(1848, 440), (1842, 458)], w0=2.4, seed=287)
    dark.line([(1842, 458), (1828, 464)], w0=1.9, seed=288)
    dark.line([(1842, 458), (1854, 465)], w0=1.9, seed=289)
    # ear rims on the OUTER edges (v1 lesson: no slits through the middle)
    dark.line([(1712, 228), (1728, 162), (1742, 126)], w0=2.0, seed=290)
    dark.line([(1948, 232), (1932, 158), (1916, 106)], w0=2.0, seed=291)
    ctx.apply_ink(dark, col=(0.10, 0.08, 0.08), op=0.85)

    brown = ctx.new_ink()
    # whisker follicle dots on the white muzzle
    for (x0, y0), seed in (((1806, 416), 292), ((1798, 430), 293),
                           ((1868, 408), 294), ((1876, 422), 295),
                           ((1820, 450), 296)):
        brown.line([(x0, y0), (x0 + 4, y0 + 3)], w0=1.4, seed=seed)
    # cheek fur ticks down from the cheekbone
    for (x0, y0), seed in (((1734, 350), 297), ((1746, 372), 298),
                           ((1762, 394), 299)):
        brown.line([(x0, y0), (x0 - 8, y0 + 16)], w0=1.5, seed=seed)
    ctx.apply_ink(brown, col=(0.35, 0.22, 0.16), op=0.55)
    ctx.set_ink_reach(None)
    ctx.log("face v2: lid-arc eyes with amber iris + pupil fills, filled "
            "nose, converging tear marks, outer ear rims, anchored mouth")
