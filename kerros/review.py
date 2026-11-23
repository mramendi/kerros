"""Review check images (SPEC §8) — the loop's decision input.

Everything here renders from *checkpoints* (the accepted-state canvases), so
a review always shows accepted truth, never a ghosted view.  Review images
are numbered by the manifest's ``review_round`` and every generation
increments that counter.

Scopes (exactly one):

* a layer name — the layer's batches in log order; ``before`` is the
  checkpoint preceding the layer's first batch, ``after`` the layer's last
  batch's checkpoint; the crop is the union of the batches' recorded
  ``bbox`` fields, padded by 8% of its larger dimension;
* an explicit region ``x,y,w,h`` — the crop is exact and the batch pair is
  the last accepted batch (before/after it);
* ``full`` — the whole canvas, again for the last accepted batch.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from . import engine

_LUMA = np.array([0.2126, 0.7152, 0.0722], np.float32)
_CYAN = np.array([0.0, 1.0, 1.0], np.float32)


class ReviewError(Exception):
    """A review could not be generated (bad scope, missing checkpoint, …)."""


def _save_png(img, path):
    engine.save(img, str(path))  # a non-.jpg path is written as PNG by the engine


def _clamp_crop(x0, y0, x1, y1, w, h):
    x0 = int(max(0, min(w, x0)))
    y0 = int(max(0, min(h, y0)))
    x1 = int(max(0, min(w, x1)))
    y1 = int(max(0, min(h, y1)))
    if x1 <= x0 or y1 <= y0:
        raise ReviewError("empty review crop: %r" % ((x0, y0, x1, y1),))
    return x0, y0, x1, y1


def _layer_crop(bboxes, w, h):
    """Union of recorded bboxes (already padded 8 px at accept) + 8% margin."""
    valid = [b for b in bboxes if len(b) == 4 and b[2] > b[0] and b[3] > b[1]]
    if not valid:
        return 0, 0, w, h
    x0 = min(b[0] for b in valid)
    y0 = min(b[1] for b in valid)
    x1 = max(b[2] for b in valid)
    y1 = max(b[3] for b in valid)
    margin = 0.08 * max(x1 - x0, y1 - y0)
    return _clamp_crop(math.floor(x0 - margin), math.floor(y0 - margin),
                       math.ceil(x1 + margin), math.ceil(y1 + margin), w, h)


def _region_crop(region, w, h):
    x, y, rw, rh = region
    return _clamp_crop(x, y, x + rw, y + rh, w, h)


def last_review_images(session):
    """The highest-numbered review round on disk and its image paths."""
    files = sorted(session.review_dir.glob("[0-9][0-9][0-9]_*.png")) \
        if session.review_dir.is_dir() else []
    if not files:
        return None, []
    rounds = sorted({int(p.name[:3]) for p in files})
    r = rounds[-1]
    return r, [p for p in files if p.name.startswith("%03d_" % r)]


def generate(session, *, layer=None, region=None, full=False):
    """Render one review round; increments the manifest's review_round.

    Returns ``{"round": r, "images": [...], "scope": ..., "crop": [x0,y0,x1,y1]}``.
    The caller persists the manifest (the increment is in-memory here).
    """
    manifest = session.manifest
    batches = manifest["batches"]
    w = int(manifest["canvas"]["w"])
    h = int(manifest["canvas"]["h"])
    if not batches:
        raise ReviewError("nothing accepted yet — no review can be generated")

    if layer is None and region is None and not full:
        layer = batches[-1]["layer"]  # default scope: last accepted batch's layer

    if layer is not None:
        idxs = [i for i, b in enumerate(batches) if b["layer"] == layer]
        if not idxs:
            raise ReviewError("layer %r has no accepted batches" % (layer,))
        first, last = idxs[0], idxs[-1]
        crop = _layer_crop([batches[i].get("bbox", [0, 0, 0, 0]) for i in idxs], w, h)
        scope = "layer:%s" % layer
    else:
        first = last = len(batches) - 1  # the last accepted batch
        if full:
            crop = (0, 0, w, h)
            scope = "full"
        else:
            crop = _region_crop(region, w, h)
            scope = "region:%d,%d,%d,%d" % tuple(region)

    before = session.canvas_before(first)
    after = session.canvas_at(last)

    x0, y0, x1, y1 = crop
    before_crop = np.ascontiguousarray(before[y0:y1, x0:x1])
    after_crop = np.ascontiguousarray(after[y0:y1, x0:x1])

    # "what this batch added": signed luminance delta (paint darkens), x3,
    # clipped to [0,1], overlaid in cyan at 50% on the before-crop.
    lum_before = before_crop @ _LUMA
    lum_after = after_crop @ _LUMA
    intensity = np.clip((lum_before - lum_after) * 3.0, 0.0, 1.0)[..., None]
    marks = before_crop * (1.0 - 0.5 * intensity) + _CYAN[None, None, :] * (0.5 * intensity)

    r = int(manifest["review_round"])
    session.review_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for suffix, img in (("before", before_crop), ("after", after_crop), ("marks", marks)):
        p = session.review_dir / ("%03d_%s.png" % (r, suffix))
        _save_png(img, p)
        paths.append(p)

    manifest["review_round"] = r + 1
    return {"round": r, "images": [str(p) for p in paths], "scope": scope,
            "crop": [x0, y0, x1, y1]}
