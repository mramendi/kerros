"""014_rumphalo — fox3 stage-IV: lift the 008-family back-band halo above the rump-peak topline back to the sage field (screen-only, masked, seed 601). Layer: fur."""

import numpy as np

from kerros import api
from geometry import body_coat, fox_masks, ink_paths

LAYER = "fur"

TARGET = np.array([136.0, 133.0, 105.0]) / 255.0
COL = (0.90, 1.00, 0.76)
OP = 0.47
SEED = 601
BX0, BX1, BY0, BY1 = 275, 386, 570, 619   # rect diagnostic (driver receipt)
ZX0, ZX1, ZY0, ZY1 = 265, 396, 558, 623   # brief bleed zone
BOX = (266, 394, 559, 621)                # paint box, fades inside the zone


def _contour_y(paths, w):
    """Topline contour y per column.  Only TOPLINE segments count (both ends
    y <= 660) -- the silhouette's steep tail-root descent must not drag the
    column value down, or the committed 006 tail-root notch gets painted.
    Left of the first crossing the corner of the rump turn is extended."""
    hi = {}
    for path in paths:
        for i in range(len(path) - 1):
            (x0, y0), (x1, y1) = path[i], path[i + 1]
            if x1 == x0 or max(y0, y1) > 660:
                continue
            for x in range(int(np.floor(min(x0, x1))),
                           int(np.ceil(max(x0, x1))) + 1):
                if not 0 <= x < w:
                    continue
                t = (x - x0) / float(x1 - x0)
                hi[x] = min(hi.get(x, 1e9), y0 + t * (y1 - y0))
    if not hi:
        return np.full(w, np.nan, np.float32)
    xs = np.array(sorted(hi), np.float64)
    ys = np.array([hi[x] for x in xs], np.float64)
    return np.interp(np.arange(w), xs, ys, left=ys[0], right=np.nan)


def _dist_to_paths(paths, xs, ys):
    """Distance (px) from each local-grid point to the drawn stroke centrelines."""
    gx, gy = xs[None, :].astype(np.float32), ys[:, None].astype(np.float32)
    d = np.full((ys.size, xs.size), 1e9, np.float32)
    for path in paths:
        for i in range(len(path) - 1):
            ax, ay = path[i]
            vx, vy = path[i + 1][0] - ax, path[i + 1][1] - ay
            l2 = max(vx * vx + vy * vy, 1e-9)
            t = np.clip(((gx - ax) * vx + (gy - ay) * vy) / l2, 0.0, 1.0)
            dx, dy = gx - (ax + t * vx), gy - (ay + t * vy)
            d = np.minimum(d, np.sqrt(dx * dx + dy * dy))
    return d


def _boxblur(a, r):
    """Separable box blur (reflect pad) -- smooths the base for the alpha solve
    so the paper grain passes through the screen instead of being flattened."""
    k = 2 * r + 1
    p = np.pad(a, ((r, r), (r, r)), mode="reflect")
    cs = np.cumsum(np.cumsum(p, axis=0), axis=1)
    cs = np.pad(cs, ((1, 0), (1, 0)))
    return (cs[k:, k:] - cs[:-k, k:] - cs[k:, :-k] + cs[:-k, :-k]) / float(k * k)


def _rgb(m):
    return tuple(float(v) for v in m * 255.0)


def commands(ctx):
    ctx.canvas_reading()  # MEM-046: bare first statement; content from cv
    canvas = np.array(cv, dtype=np.float32, copy=True)
    ctx.log("canvas_reading | driver receipt: dark 008 back-band halo rides the "
            "rump-peak topline onto the backdrop; bleed zone x265-395 y558-622; "
            "rect 275-385x570-618 mean RGB=(123,92,69) vs clean left "
            "(136,133,105) and clean above (138,136,108); screen-only masked "
            "fix of the above-contour patch, seed 601")
    h, w = canvas.shape[:2]

    p = ink_paths()
    sil = api.catmull(p["silhouette"], closed=False, n=14)
    ba = np.asarray(p["back_arc_pts"], np.float64)
    yline = _contour_y([sil, ba], w)

    x0, x1, y0, y1 = BOX
    xs, ys = np.arange(x0, x1), np.arange(y0, y1)
    band = _dist_to_paths([sil, ba], xs, ys)
    gx, gy = X[y0:y1, x0:x1], Y[y0:y1, x0:x1]
    sub = canvas[y0:y1, x0:x1]

    m = fox_masks()
    coat = body_coat()[y0:y1, x0:x1]
    tail = m["tail"][y0:y1, x0:x1]

    yl = yline[x0:x1]
    # above-contour backdrop side: 2 px clearance off the drawn line, then a
    # 5 px feather; zero where no topline exists (x past its right end)
    above = np.clip((yl[None, :] - 2.0 - gy) / 5.0, 0.0, 1.0)
    above = np.where(np.isfinite(yl)[None, :], above, 0.0)
    box = (np.clip((gx - x0) / 12.0, 0.0, 1.0)
           * np.clip((x1 - gx) / 8.0, 0.0, 1.0)
           * np.clip((gy - y0) / 6.0, 0.0, 1.0)
           * np.clip((y1 - gy) / 8.0, 0.0, 1.0))
    stroke = np.clip((band - 2.5) / 1.5, 0.0, 1.0)   # 0 on the 001 stroke, 1 by 4 px
    spatial = above * box * stroke * (coat < 0.5)

    # per-pixel alpha solve on a blurred base: out = c + op*a*(1-c)*col, so
    # a = (T-c)/((1-c)*op*col) per channel; the binding channel hits T exactly
    cs = np.stack([_boxblur(sub[..., ch], 4) for ch in range(3)], axis=2)
    col = np.asarray(COL, np.float32)
    need = (TARGET[None, None, :] - cs) / np.maximum(
        (1.0 - cs) * OP * col[None, None, :], 1e-6)
    alpha = np.clip(need.max(axis=2), 0.0, 1.0)
    mask = spatial * alpha

    # guard 3: tail mass (>0.5) bit-untouched; 0.05..0.5 fringe only as a
    # proportional taper (full at 0.05 -> zero at 0.5), per-pixel capped at
    # 15/255 per channel
    taper = np.clip((0.5 - tail) / 0.45, 0.0, 1.0)
    fringe = (tail > 0.05) & (tail <= 0.5)
    delta = (1.0 - sub) * col[None, None, :]
    cap_a = np.minimum(1.0, (15.0 / 255.0)
                       / np.maximum(delta.max(axis=2), 1e-6) / OP)
    mask = np.where(fringe, np.minimum(mask * taper, cap_a), mask)
    mask = np.clip(mask, 0.0, 1.0) * (tail <= 0.5) * (gy <= 622.0)

    near = mask > 0.02
    patch = near & (tail <= 0.05)   # legal above-contour backdrop patch (metric)
    before = sub[patch].mean(axis=0)
    before_rect = sub.reshape(-1, 3).mean(axis=0)
    ctx.log("014 paint mask: patch px=%d; before patch=(%.1f,%.1f,%.1f) "
            "rect=(%.1f,%.1f,%.1f); alpha mean=%.3f max=%.3f"
            % (int(patch.sum()), *_rgb(before), *_rgb(before_rect),
               float(mask[near].mean()), float(mask.max())))

    full = np.zeros((h, w), np.float32)
    full[y0:y1, x0:x1] = mask
    api.screen(cv, full, COL, op=OP, seed=SEED)

    post = np.array(cv, dtype=np.float32, copy=False)
    after_sub = post[y0:y1, x0:x1]
    after = after_sub[patch].mean(axis=0)
    after_rect = after_sub.reshape(-1, 3).mean(axis=0)
    d = np.abs(post - canvas) * 255.0
    lighten = (post - canvas) * 255.0
    fr = lighten[y0:y1, x0:x1][fringe]
    ctx.log("014 rumphalo after: patch=(%.1f,%.1f,%.1f) dev=(%.1f,%.1f,%.1f); "
            "rect=(%.1f,%.1f,%.1f); fringe max lighten/ch=(%.1f,%.1f,%.1f); "
            "tail>0.5 max change=%.3f; y>622 max change=%.3f"
            % (*_rgb(after), *((after - TARGET) * 255.0), *_rgb(after_rect),
               *(fr.max(axis=0) if fr.size else (0.0, 0.0, 0.0)),
               float(d[m["tail"] > 0.5].max()), float(d[Y > 622.0].max())))
