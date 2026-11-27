# FUR5.md — fox3 stage-IV polish batch 014_rumphalo (ONE screen fix)

You are the worker for batch **014** (slug `rumphalo`), layer `fur`, in the
Kerros project at `/srv/ssd/repos/kerros/projects/fox3` (run `paint` from
that directory; binary `/srv/ssd/repos/kerros/.venv/bin/paint`).

## Context facts (medium — do not relitigate)

- Canvas 2400x1350, one canvas, batches stack in LOG order (multiply route:
  glaze darkens, screen lightens; there is NO erase). Layer `fur` is the
  current cursor layer (next_batch=014 layer=fur).
- The dark topline band and everything INSIDE the fox silhouette is
  committed, accepted paint. You are NOT repainting any of it.
- The backdrop sage at this location is the DESIGNED quiet field. The ink
  topline contour is the committed silhouette edge. The defect is ONLY the
  dark wash bleeding OUTSIDE that contour onto the backdrop.

## The one defect (driver-verified, receipts in hand)

A dark warm halo (wash bleed from accepted 008's back band) crosses the
rump-peak topline ink contour onto the backdrop:

- Bleed zone (canvas px, inclusive-ish): x 265–395, y 558–622, riding the
  topline turn above the tail root. Probed mean RGB in the zone
  (275–385 x 570–618): **(123, 92, 69)** vs clean backdrop just left
  (195–255 x 560–620): **(136, 133, 105)** and just above (275–385 x
  545–565): **(138, 136, 108)**. Target: return the zone to visually
  matching the surrounding backdrop (mean within ±6 per channel of
  ~(136,133,105) while KEEPING the paper grain — no flat patch).

## Mechanics (multiply-route legal — SCREEN lightens)

- One `api.screen` pass, color near the backdrop's own tone, masked to the
  bleed zone MINUS the fox silhouette (use the project masks: intersect the
  fix zone with the COMPLEMENT of the fox body coverage so paint lands only
  on the backdrop side of the contour; the ink line and all paint inside
  the silhouette must be untouched). If a plain screen cannot hit the
  target without a visible seam at the zone's soft edge, use a two-stage
  approach (lighter screen, soft-edged mask, second pass on the darkest
  core) — still screen-only, still one batch.
- Tune op/mask softness against your own dry-run previews (render the zone
  crop and LOOK before accepting). Seed literal 601 (screen). If you cannot
  hit the target within these rules, STOP and ask (stop-and-ask is free;
  improvising outside multiply-route is not).

## Zero-guards (verify in your acceptance run — numbers, then LOOK)

1. Pixels INSIDE the fox silhouette (fox/coat masks > 0.5) in the zone:
   bit-unchanged.
2. The topline ink contour pixels themselves: unchanged (sample the contour
   row x 270–390 at the line's y).
3. The tail mass below/left of the zone (y > 622 or inside tail mask):
   bit-unchanged.
4. Zone mean RGB after fix within ±6/channel of (136,133,105); no flat
   rectangle visible at 1:1 (grain preserved).
5. `paint verify` OK after accept (bit-exact replay).

## Ritual

- **canvas_reading marker FIRST** (corpus MEM-046): your batch opens with a
  `canvas_reading` log entry quoting the probe receipt above.
- **Mask roster from geometry.py only** (MEM-045) — never from memory or
  brief prose; if a mask name you need is absent, STOP and ask.
- Redo cap: 1 (a second cycle needs my sign-off). Stop-and-ask allowed and
  welcome for mechanics questions; the DEFECT itself is settled — do not
  re-judge it.
- Report back: STATUS / CHANGES / the zone before+after probe numbers /
  zero-guard results / your preview verdicts.
