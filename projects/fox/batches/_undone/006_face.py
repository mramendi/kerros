"""006_face — ink features: eyes, nose, tear marks, ear rims, whiskers, mouth.
Layer: face."""

import numpy as np

from geometry import fox_masks
from kerros import api

LAYER = "face"


def commands(ctx):
    m = fox_masks()
    # ink may land anywhere on the head/neck/bib zone, never in open snow
    zone = np.maximum(np.maximum(np.maximum(m["head"], m["neck"]), m["bib"]),
                      np.maximum(m["muzzle_white"],
                                 np.maximum(m["ear_l"], m["ear_r"])))
    ctx.set_ink_reach(zone)

    def almond(cx, cy, rx, ry, rot):
        """Closed almond path around (cx,cy) (rot in radians)."""
        pts = []
        for i in range(10):
            t = 2 * np.pi * i / 10
            x = rx * np.cos(t)
            y = ry * np.sin(t)
            pts.append((cx + x * np.cos(rot) - y * np.sin(rot),
                        cy + x * np.sin(rot) + y * np.cos(rot)))
        pts.append(pts[0])
        return pts

    dark = ctx.new_ink()
    # eyes: closed almonds, slightly rotated to the photo's tilt
    dark.line(almond(1768, 308, 17, 13, -0.20), w0=3.2, seed=250)
    dark.line(almond(1898, 303, 17, 13, 0.15), w0=3.2, seed=251)
    # tear marks: from inner eye corners down toward the muzzle
    dark.line([(1781, 317), (1794, 340)], w0=2.6, seed=252)
    dark.line([(1888, 316), (1900, 338)], w0=2.6, seed=253)
    # nose: small closed blob
    dark.line([(1836, 424), (1842, 413), (1856, 412), (1866, 421),
               (1863, 433), (1850, 439), (1838, 434), (1836, 424)],
              w0=3.6, seed=254)
    # mouth: down from the nose, then the split
    dark.line([(1847, 441), (1838, 462)], w0=2.2, seed=255)
    dark.line([(1838, 462), (1824, 470)], w0=2.0, seed=256)
    dark.line([(1838, 462), (1850, 470)], w0=2.0, seed=257)
    # ear rims: leading edges
    dark.line([(1750, 210), (1746, 126)], w0=2.2, seed=258)
    dark.line([(1912, 226), (1910, 108)], w0=2.2, seed=259)
    ctx.apply_ink(dark, col=(0.10, 0.08, 0.08), op=0.85)

    brown = ctx.new_ink()
    # brow ticks above each eye
    for (x0, y0), seed in (((1746, 284), 260), ((1760, 278), 261),
                           ((1892, 280), 262), ((1906, 274), 263)):
        brown.line([(x0, y0), (x0 + 12, y0 - 7)], w0=1.6, seed=seed)
    # whisker follicle dots on the white muzzle
    for (x0, y0), seed in (((1806, 418), 264), ((1798, 432), 265),
                           ((1868, 410), 266), ((1876, 424), 267),
                           ((1820, 452), 268)):
        brown.line([(x0, y0), (x0 + 4, y0 + 3)], w0=1.4, seed=seed)
    # cheek fur ticks running down from the cheekbone
    for (x0, y0), seed in (((1734, 350), 269), ((1746, 372), 270),
                           ((1762, 394), 271)):
        brown.line([(x0, y0), (x0 - 8, y0 + 16)], w0=1.5, seed=seed)
    ctx.apply_ink(brown, col=(0.35, 0.22, 0.16), op=0.55)
    ctx.set_ink_reach(None)
    ctx.log("face: eyes/nose/mouth/tear marks/ear rims in near-black; "
            "brow ticks, whisker dots, cheek fur in brown")
