"""Example geometry/mask helpers in ``hahmot.py`` style (SPEC §9).

This is a small, project-specific-shaped example module, not a general
library: named control points, procedural masks with explicit seeds, and
mask combination by multiplication / maximum.  Project-specific geometry
belongs next to the project's batches in a project-local ``geometry.py``
(the runner puts the project dir on ``sys.path`` for batch execution);
this module is the shipped example the demo project uses.

Only the Canvas API helpers do the mask work — plus numpy for combining the
resulting float masks, exactly as upstream ``hahmot.py`` does, and OpenCV's
L2 distance transform for ``distance_field`` (cv2 is allowed in this runner
module, never in batch code — SPEC §6.3).
"""

from __future__ import annotations

import cv2
import numpy as np

from . import api

W, H = api.W, api.H
HORIZON = 790.0
TRUNK_CENTER = np.array([(1185.0, 1005.0), (1195.0, 875.0), (1205.0, 735.0)])
CANOPY = (1195.0, 620.0, 330.0, 235.0)


def distance_field(mask):
    """Distance-to-edge in PIXELS — the field ``ctx.set_reach`` expects.

    The engine's reach is a distance field in pixels (``akvarelli.py:127``),
    NOT a 0..1 region mask: a mask passed as reach makes the wash paint
    ~nothing.  This is the L2 distance transform of ``mask > 0.5``, the
    recipe the API warning prints.  Returns float32, same shape as ``mask``.
    """
    m = (np.asarray(mask) > 0.5).astype(np.uint8)
    return cv2.distanceTransform(m, cv2.DIST_L2, 3).astype(np.float32)


def _ellipse_outline(cx, cy, rx, ry, n=24):
    a = np.linspace(0.0, 2.0 * np.pi, n, endpoint=False)
    return np.stack([cx + rx * np.cos(a), cy + ry * np.sin(a)], axis=1)


def _offset_path(center, w0, w1=None, sign=1.0):
    """One side of a tapering path, offset along its normal by half the width."""
    c = np.asarray(center, np.float64)
    if w1 is None:
        w1 = w0
    d = np.gradient(c, axis=0)
    d /= (np.linalg.norm(d, axis=1, keepdims=True) + 1e-9)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    t = np.linspace(0.0, 1.0, len(c))[:, None]
    w = (w0 * (1.0 - t) + w1 * t) / 2.0
    return c + sign * nrm * w


def demo_masks():
    """The demo painting's masks: sky, ground, tree, trunk (float32, 0..1)."""
    sky_poly = [(-40, -40), (W + 40, -40), (W + 40, HORIZON - 26),
                (1200, HORIZON + 4), (-40, HORIZON + 16)]
    sky = api.poly_mask(sky_poly, blur=6.0)
    sky = api.wobble(sky, 9.0, 120.0, seed=11)
    sky = np.clip(sky, 0.0, 1.0)
    ground = np.clip(1.0 - sky, 0.0, 1.0)

    trunk = api.poly_mask(api.thick_path_poly(TRUNK_CENTER, 96.0, 44.0), blur=2.5)

    cx, cy, rx, ry = CANOPY
    canopy = api.ellipse_mask(cx, cy, rx, ry, blur=8.0)
    canopy = np.maximum(canopy, api.ellipse_mask(930, 700, 160, 125, blur=10.0))
    canopy = np.maximum(canopy, api.ellipse_mask(1460, 690, 150, 115, blur=10.0))
    canopy = api.wobble(canopy, 4.0, 60.0, seed=13)

    tree = np.clip(np.maximum(canopy, trunk), 0.0, 1.0)
    return {
        "sky": sky.astype(np.float32),
        "ground": ground.astype(np.float32),
        "tree": tree.astype(np.float32),
        "trunk": trunk.astype(np.float32),
    }


def demo_ink_paths():
    """The demo's ink paths: ``[(points (N,2) float64, width), ...]``."""
    horizon = api.catmull(
        [(-30, HORIZON + 10), (350, HORIZON + 3), (800, HORIZON - 5),
         (1200, HORIZON - 3), (1700, HORIZON + 2), (W + 30, HORIZON + 10)],
        closed=False, n=8)
    cx, cy, rx, ry = CANOPY
    canopy = api.catmull(_ellipse_outline(cx, cy, rx, ry, n=18), closed=True, n=8)
    branch = api.catmull([(1195, 800), (1300, 760), (1390, 690)], closed=False, n=8)
    return [
        (horizon, 1.6),
        (canopy, 2.4),
        (_offset_path(TRUNK_CENTER, 96.0, 44.0, sign=+1.0), 2.0),
        (_offset_path(TRUNK_CENTER, 96.0, 44.0, sign=-1.0), 2.0),
        (branch, 1.8),
    ]
