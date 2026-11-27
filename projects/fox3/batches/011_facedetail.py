"""011_facedetail — the face reads alive: socket/jaw/muzzle shading, the
designed tear-line, and light last. Layer: fur.

The eye and nose already carry their MASS value (batches 006/007); this batch
adds DETAIL only. Order matters: shading glazes first (a warm socket ring so
the eye sits IN the face; a near_black unifying glaze that deepens the almond
and mutes the pencil ticks inside it; a soft jaw band where the creams meet
the jaw; a faint low-muzzle warmth so the muzzle reads as volume), then the
ONE designed ink mark -- the fox tear-line from the eye's lower rim toward the
muzzle (geometry.ink_paths()["tear_line"], applied mid-body at op .75 because
the gouache must sit above it), and light LAST: a whisper of cream top-light
on the nose button's upper-left and ONE small catchlight in the almond's
upper-forward area (fox faces right). Seeds 531-537 literal. No new ink beyond
the tear-line; creams stay one connected mass; nothing on the cream edges.
"""

import numpy as np

from kerros import api

import geometry

LAYER = "fur"

NEAR_BLACK = (0.114, 0.118, 0.090)
CREAM_CATCH = (0.93, 0.91, 0.86)
SHADOW_WARM = (0.480, 0.390, 0.300)


def commands(ctx):
    m = geometry.fox_masks()

    # 1) EYE-SOCKET shade: soft warm ring around the eye, excluded from the
    #    almond itself and from the cream wedge below it
    socket = (api.ellipse_mask(1045, 662, 44, 30, ang=-10.0, blur=14.0)
              * (1.0 - m["eye"]) * m["head"] * (1.0 - m["face_cream"]))
    api.glaze(cv, socket, SHADOW_WARM, a=0.10, seed=531)

    # 2) EYE unifying glaze: deepen the almond to its final value and mute
    #    the faint pencil ticks inside it
    api.glaze(cv, m["eye"], NEAR_BLACK, a=0.30, seed=532)

    # 4) JAW shadow: soft warm band where the cream meets the jaw -- a value
    #    hint only; the creams must stay ONE connected mass
    jaw = (np.maximum(m["chin_cheek"], m["muzzle_white"])
           * np.clip(1.0 - np.abs(Y - 762.0) / 26.0, 0.0, 1.0))
    api.glaze(cv, jaw, SHADOW_WARM, a=0.12, seed=534)

    # 5) MUZZLE depth: faint warmth low on the muzzle (above the mouth ink,
    #    off the chin's paper-pale zone) so the muzzle reads as volume
    muzzle = (m["muzzle_white"]
              * np.clip(1.0 - np.abs(X - 1108.0) / 60.0, 0.0, 1.0)
              * np.clip(1.0 - np.abs(Y - 762.0) / 22.0, 0.0, 1.0))
    api.glaze(cv, muzzle, SHADOW_WARM, a=0.10, seed=535)

    # 3) TEAR-LINE ink (the designed fox mark): eye's lower rim -> muzzle,
    #    thin and dark, applied now so the gouache sits on top of it
    p = geometry.ink_paths()
    ink = ctx.new_ink()
    ink.line(api.catmull(p["tear_line"], closed=False, n=6),
             w0=1.8, w1=0.9, seed=533)
    ctx.apply_ink(ink, col=NEAR_BLACK, op=0.75)

    # 6) NOSE top-light: union of a highlight core and a slightly larger
    #    nose-side ellipse, clamped by the nose mask -- a whisper on the
    #    button's upper-left, not a white dot
    nose_hi = (np.maximum(
        api.ellipse_mask(1154, 737, 12, 7, ang=-15.0, blur=4.0),
        api.ellipse_mask(1157, 740, 16, 11, ang=-15.0, blur=5.0),
    ) * m["nose"])
    api.gouache(cv, np.clip(nose_hi, 0.0, 1.0), CREAM_CATCH, op=0.30, seed=536)

    # 7) EYE catchlight: ONE small bright dot in the almond's upper-forward
    #    area (fox faces right -- toward the nose, slightly up)
    catch = api.ellipse_mask(1052, 656, 5.0, 3.5, ang=-10.0, blur=1.2)
    api.gouache(cv, catch, CREAM_CATCH, op=0.95, seed=537)

    ctx.log("facedetail: socket glaze .10 (seed 531), eye glaze .30 (532), "
            "jaw .12 (534), muzzle .10 (535); tear-line ink (533) op .75; "
            "nose top-light .30 (536), catchlight .95 (537)")
