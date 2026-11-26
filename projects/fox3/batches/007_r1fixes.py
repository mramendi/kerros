"""007_r1fixes — R1 fresh-eyes merge: six defect fixes in one batch. Layer: socks.

The two stage-II reviewers (ds2 #11, glm2 #6) found defects verified on the
driver's native-res crops. This batch is the single fix pass (amended brief
R1FIX.md, driver-ruled after the worker's pre-paint questions):

F1 stray ink lines: the two "unattached" lines are the CLOSING BASE EDGES of
   the closed ear triangles (ear_near base (1012,556)->(934,553); ear_far base
   (1062,600)->(1005,552)); ink.line draws the full closed path, so the base
   edge reads as a line across the crown/ear base. They are painted out with a
   thin colour-matched gouache heal brush: the colour field is an 11-px median
   of the canvas (thin lines vanish, local tone and the cup edge survive),
   op .90, 9-px blurred corridor. DEVIATION (driver-approved): WASHES.md's
   "no gouache" guards the committed ink's voice, not defect marks -- a glaze
   is multiplicative and cannot delete a dark stroke. All anatomical ear and
   dome edges stay untouched. F1c: the bright paper halo hugging the head's
   lower-right edge (x1152-1183, y635-699, L up to .92) gets sage_scrub a .6,
   cut to the backdrop side of the head mask.

F2 back-crest gap: between the ink back line (silhouette back segment) and the
   coat mass top a pale band survived (shoulder hump x700-880: warm .01-.04 =
   paper; x400-600 pale but warm). coat_red a .40 in a band from just under the
   line down 80 px, top edge clipped hard to the line (no red halo above it),
   bottom tapered into the existing coat, lateral ramps to spare the dark rump
   (x<388) and the neck end.

F3 tail-right gutter: the pale vertical strip between the brush and the ham
   (x336-370, y624-986) gets rust_deep a .45, cut to tail|haunch|leg_hn with a
   soft boundary -- no new hard band.

F4 tail mid band (amended): the defect is hue-flatness, not value. rust_deep
   a .20 over tail y830-1010 plus .18 on the y800-845 transition (composited
   as one alpha field), so the mid reads warmer than the near-black top while
   total L stays ~.44-.48.

F5 background/ground value: two quiet canvas-wide passes, fox/cream/eye/nose
   cut: sage_scrub a .25 on the scrub band, shadow_warm a .18 on the grass band.

F6 tail-left salmon sliver: rust_deep a .5 into the salmon band left of the
   brush's ink contour (corridor 4 px inside to 34 px outside the contour,
   y598-800), cut to haunch|tail -- the brush's outer edge IS rust-dark in the
   reference; the sliver must join the tail mass.
"""

import numpy as np

from kerros import api

from geometry import fox_masks, ink_paths

LAYER = "socks"

COAT_RED = (0.776, 0.353, 0.180)
RUST_DEEP = (0.550, 0.300, 0.180)
SAGE_SCRUB = (0.529, 0.545, 0.447)
SHADOW_WARM = (0.480, 0.390, 0.300)


def _trim(a, b, dist):
    """Point `dist` px from a toward b (a corner is trimmed off a corridor)."""
    a = np.asarray(a, np.float64)
    v = np.asarray(b, np.float64) - a
    return tuple(a + v * (dist / (np.hypot(*v) + 1e-9)))


def commands(ctx):
    ctx.canvas_reading()  # F1's heal brush samples the local colour field
    m = fox_masks()
    p = ink_paths()
    H, W = cv.shape[:2]
    Y = np.arange(H, dtype=np.float32)[:, None]
    X = np.arange(W, dtype=np.float32)[None, :]

    # ================================================================= F1
    # heal field: 11-px median kills the 2-3 px ink strokes, keeps local tone.
    # cv2 is not importable here (audit allowlist), so the median runs on the
    # corridor's bbox only, via a strided window view.
    heal = cv.astype(np.float32).copy()
    y0, y1, x0, x1 = 536, 612, 918, 1076
    box = heal[y0:y1, x0:x1]
    win = np.lib.stride_tricks.sliding_window_view(box, (11, 11), axis=(0, 1))
    med = np.median(win, axis=(-1, -2)).astype(np.float32)
    heal[y0 + 5:y1 - 5, x0 + 5:x1 - 5] = med

    # (a) ear_near base edge (the forehead line between the ears)
    seg_a = api.thick_path_poly(
        [_trim((1012.0, 556.0), (934.0, 553.0), 7.0), (934.0, 553.0)],
        w0=9.0, w1=7.0)
    api.gouache(cv, api.poly_mask(seg_a, blur=2.0), heal, op=0.90, seed=461)

    # (b) ear_far base edge (leaves the far ear's base, crosses cup + cheek)
    seg_b = api.thick_path_poly(
        [_trim((1005.0, 552.0), (1062.0, 600.0), 7.0), (1062.0, 600.0)],
        w0=9.0, w1=8.0)
    api.gouache(cv, api.poly_mask(seg_b, blur=2.0), heal, op=0.90, seed=462)

    # (c) bright paper halo on the backdrop side of the head's lower-right edge
    halo = api.ellipse_mask(1172.0, 668.0, 17.0, 42.0, blur=12.0)
    halo = halo * np.clip(1.0 - m["head"] * 1.5, 0.0, 1.0)
    api.glaze(cv, halo, SAGE_SCRUB, a=0.60, edge=0.10, edge_w=4.0,
              gran=0.30, bloom=0.08, bloom_scale=70, wob=0.0, seed=464)

    # ================================================================= F2
    back = np.array(p["silhouette"], np.float64)[21:]  # (330,578)->(974,520)
    back = back[np.argsort(back[:, 0])]

    def line_y(x):
        return np.interp(x, back[:, 0], back[:, 1])

    xs = np.arange(330.0, 906.0, 2.0)
    top = line_y(xs) + 1.5
    bot = line_y(xs) + 80.0
    band = api.poly_mask(list(zip(xs, top)) + list(zip(xs[::-1], bot)), blur=6.0)
    d = Y - line_y(X)
    below = np.clip((d - 1.5) / 3.0, 0.0, 1.0)      # no paint above the ink line
    taper = np.clip(1.0 - (d - 32.0) / 40.0, 0.0, 1.0)  # blend into the mass
    lat = (np.clip((X - 388.0) / 28.0, 0.0, 1.0)
           * np.clip((902.0 - X) / 22.0, 0.0, 1.0))
    api.glaze(cv, band * below * taper * lat, COAT_RED, a=0.40,
              edge=0.15, edge_w=5.0, gran=0.30, bloom=0.10, bloom_scale=90,
              wob=0.0, seed=465)

    # ================================================================= F3
    strip = api.poly_mask([(336, 624), (370, 624), (368, 900),
                           (352, 966), (336, 986)], blur=12.0)
    cut3 = np.clip(np.maximum(m["tail"], m["haunch"] * 1.05)
                   + m["leg_hn"] * 0.8, 0.0, 1.0)
    api.glaze(cv, strip * cut3, RUST_DEEP, a=0.45, edge=0.10, edge_w=5.0,
              gran=0.25, bloom=0.10, bloom_scale=60,
              wob=4.0, wob_scale=40, seed=467)

    # ================================================================= F6
    contour = np.array(api.catmull(p["tail_brush"], closed=False, n=12),
                       np.float64)
    c = contour[(contour[:, 1] >= 598.0) & (contour[:, 1] <= 800.0)]
    outer = [(x - 34.0, y) for x, y in c]
    inner = [(x + 4.0, y) for x, y in c[::-1]]
    band6 = api.poly_mask(outer + inner, blur=12.0)
    cut6 = np.clip(m["haunch"] * 1.5 + m["tail"], 0.0, 1.0)
    api.glaze(cv, band6 * cut6, RUST_DEEP, a=0.50, edge=0.10, edge_w=5.0,
              gran=0.25, bloom=0.10, bloom_scale=60,
              wob=3.0, wob_scale=35, seed=469)

    # ================================================================= F4
    # one alpha field so the mid wash and the transition share one edge
    wmain = api.poly_mask([(0, 830), (W, 830), (W, 1010), (0, 1010)], blur=14.0)
    wtrans = api.poly_mask([(0, 800), (W, 800), (W, 845), (0, 845)], blur=14.0)
    alpha = np.clip(0.20 * wmain + 0.18 * wtrans, 0.0, 0.24)
    api.glaze(cv, alpha * np.clip(m["tail"], 0.0, 1.0), RUST_DEEP, a=1.0,
              edge=0.0, edge_w=4.0, gran=0.25, bloom=0.08, bloom_scale=80,
              wob=3.0, wob_scale=40, seed=468)

    # ================================================================= F5
    # canvas-wide value plan, cut away from the fox, creams and eye/nose
    fox = np.maximum.reduce([m["torso"], m["head"], m["neck"], m["tail"],
                             m["haunch"], m["leg_ff"], m["leg_fn"],
                             m["leg_hf"], m["leg_hn"]])
    keep = np.maximum.reduce([fox, m["bib"], m["chest"], m["face_cream"],
                              m["muzzle"], m["muzzle_white"], m["chin_cheek"],
                              m["eye"], m["nose"], m["ear_near"],
                              m["ear_far"], m["tail_tip"]])
    cut5 = np.clip(1.0 - keep * 1.5, 0.0, 1.0)
    api.glaze(cv, m["scrub_dark"] * cut5, SAGE_SCRUB, a=0.25,
              edge=0.10, edge_w=4.0, gran=0.30, bloom=0.15, bloom_scale=140,
              wob=0.0, seed=465)
    api.glaze(cv, m["grass_light"] * cut5, SHADOW_WARM, a=0.18,
              edge=0.10, edge_w=4.0, gran=0.30, bloom=0.12, bloom_scale=150,
              wob=0.0, seed=466)

    ctx.log("R1fixes: (1) ear-triangle base edges painted out with a "
            "colour-matched gouache heal (op .90), paper halo sage .60; "
            "(2) back-crest gap coat_red .40 below the ink line (no halo above "
            "it); (3) tail-right gutter rust_deep .45; (6) tail-left salmon "
            "sliver rust_deep .50; (4) tail mid hue .20/.18; "
            "(5) scrub sage .25 + grass shadow_warm .18, fox/cream cut")
