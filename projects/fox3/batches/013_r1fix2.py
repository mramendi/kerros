"""013_r1fix2 — R1 fixes: coat unify, three band tints, contact shadow, tip bridge. Layer: fur."""

import numpy as np

from kerros import api
from geometry import fox_masks

LAYER = "fur"


def _wmean(field, w):
    s = float(w.sum())
    return float((field * w).sum() / s) if s > 1e-6 else float("nan")


def _wrgb(img, w):
    s = float(w.sum())
    return tuple(float((img[..., i] * w).sum() / s) for i in range(3))


def commands(ctx):
    ctx.canvas_reading()  # order-dependency marker (api.py returns None)
    canvas = np.array(cv, dtype=np.float32, copy=True)
    lum = canvas.mean(axis=2)

    m = fox_masks()
    creams = np.maximum(np.maximum(m["bib"], m["face_cream"]),
                        np.maximum(m["muzzle_white"], m["chin_cheek"]))
    body = np.maximum(np.maximum(m["torso"], m["tail"]), m["haunch"])

    rump = m["rump_pale"]
    ctx.log("rump wedge before: RGB=(%.3f,%.3f,%.3f) lum=%.4f" % (
        _wrgb(canvas, rump) + (_wmean(lum, rump),)))

    # ---- P1 coat unify (seed 551)
    r1 = body * (1.0 - m["rump_pale"]) * (1.0 - creams) * (1.0 - m["head"])
    ctx.log("P1 region px=%d" % int(r1.sum()))
    api.glaze(cv, r1, (0.72, 0.38, 0.22), a=0.10, seed=551)

    # ---- P2a withers band tint (seed 552)
    r2a = (m["torso"]
           * np.clip((X - 480.0) / 40.0, 0.0, 1.0)
           * np.clip((920.0 - X) / 40.0, 0.0, 1.0)
           * np.clip((Y - 545.0) / 30.0, 0.0, 1.0)
           * np.clip((665.0 - Y) / 30.0, 0.0, 1.0))
    l2a_pre = _wmean(lum, r2a)
    l2a_mid = _wmean(cv.mean(axis=2), r2a)
    api.glaze(cv, r2a, (0.80, 0.62, 0.47), a=0.22, seed=552)
    ctx.log("P2a region px=%d  lum batch-before=%.4f  pass-before=%.4f  after=%.4f" % (
        int(r2a.sum()), l2a_pre, l2a_mid, _wmean(cv.mean(axis=2), r2a)))

    # ---- P2b thigh seam tint (seed 553)
    r2b = (m["haunch"]
           * np.clip((X - 340.0) / 30.0, 0.0, 1.0)
           * np.clip((480.0 - X) / 30.0, 0.0, 1.0)
           * np.clip((Y - 660.0) / 30.0, 0.0, 1.0)
           * np.clip((930.0 - Y) / 30.0, 0.0, 1.0))
    l2b_pre = _wmean(lum, r2b)
    l2b_mid = _wmean(cv.mean(axis=2), r2b)
    api.glaze(cv, r2b, (0.80, 0.62, 0.47), a=0.22, seed=553)
    ctx.log("P2b region px=%d  lum batch-before=%.4f  pass-before=%.4f  after=%.4f" % (
        int(r2b.sum()), l2b_pre, l2b_mid, _wmean(cv.mean(axis=2), r2b)))

    # ---- P2c tail-left band tint (seed 554)
    r2c = (m["tail"]
           * np.clip((X - 100.0) / 30.0, 0.0, 1.0)
           * np.clip((235.0 - X) / 30.0, 0.0, 1.0)
           * np.clip((Y - 760.0) / 30.0, 0.0, 1.0)
           * np.clip((1030.0 - Y) / 30.0, 0.0, 1.0))
    l2c_pre = _wmean(lum, r2c)
    l2c_mid = _wmean(cv.mean(axis=2), r2c)
    api.glaze(cv, r2c, (0.80, 0.62, 0.47), a=0.18, seed=554)
    ctx.log("P2c region px=%d  lum batch-before=%.4f  pass-before=%.4f  after=%.4f" % (
        int(r2c.sum()), l2c_pre, l2c_mid, _wmean(cv.mean(axis=2), r2c)))

    # ---- P3a belly occlusion (seed 555)
    r3a = m["contact_shadow"] * (1.0 - creams)
    ctx.log("P3a region px=%d" % int(r3a.sum()))
    api.glaze(cv, r3a, (0.62, 0.58, 0.50), a=0.15, seed=555)

    # ---- P3b paw contact (seed 556)
    r3b = np.maximum(m["contact_shadow"],
                     np.maximum(np.maximum(m["paw_fn"], m["paw_ff"]),
                                np.maximum(m["paw_hn"], m["paw_hf"])))
    ctx.log("P3b region px=%d" % int(r3b.sum()))
    api.glaze(cv, r3b, (0.55, 0.50, 0.42), a=0.20, seed=556)

    # ---- P4 tip bridge (seed 557)
    r4 = np.maximum(m["tail_tip"], np.roll(m["tail_tip"], -18, axis=0) * m["tail"])
    ctx.log("P4 region px=%d" % int(r4.sum()))
    api.glaze(cv, r4, (0.45, 0.27, 0.18), a=0.22, seed=557)

    ctx.log("rump wedge after: RGB=(%.3f,%.3f,%.3f) lum=%.4f" % (
        _wrgb(cv, rump) + (_wmean(cv.mean(axis=2), rump),)))
