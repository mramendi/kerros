"""004_ink — contour ink; the one canvas-reading batch (ink reach). Layer: ink."""

import numpy as np

from kerros import api
from kerros.geometry import demo_ink_paths

LAYER = "ink"


def commands(ctx):
    # Canvas-reading batch (SPEC §2.3): derive where paint already sits, so the
    # ink only takes on the painted body — the upstream pesa_satu.py idiom,
    # reduced to numpy (batches may not import cv2).
    ctx.canvas_reading()
    dev = np.abs(cv - api.new_canvas()).max(axis=2)
    k = 8
    hb, wb = api.H // k, api.W // k
    blocks = dev[:hb * k, :wb * k].reshape(hb, k, wb, k).max(axis=(1, 3))
    painted = np.repeat(np.repeat((blocks > 0.02).astype(np.float32), k, axis=0),
                        k, axis=1)
    painted = np.pad(painted, ((0, api.H - painted.shape[0]),
                               (0, api.W - painted.shape[1])), mode="edge")
    ink = ctx.new_ink()
    for pts, w in demo_ink_paths():
        ink.line(pts, w0=w)
    ctx.set_ink_reach(painted)
    ctx.apply_ink(ink)
    ctx.log("ink: contour lines, ink reach derived from the painted body")
