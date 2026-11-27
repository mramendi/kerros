# FUR4.md — fox3 stage-III relay D (R1 fixes): coat unify + paper-fill + contact + tip bridge — WORKER BRIEF

You are the stage-III detail painter for fox3 (kerros), relay D. Fresh
context: this file + `/srv/ssd/repos/kerros/CLAUDE.md` (loop protocol +
§9 pitfalls) are your whole spec. Run paint from `/srv/ssd/repos/kerros`
with `/srv/ssd/repos/kerros/.venv/bin/paint --project projects/fox3 ...`.
Before-pictures (read ONE image per message, absolute paths):
`/srv/ssd/tmp/opencode/fox3-stage3/v_withers2.png` (coat step + withers
halo), `/srv/ssd/tmp/opencode/fox3-stage3/v_seam.png` (thigh paper seam +
tail-left halo + tail-tip step), `/srv/ssd/tmp/opencode/fox3-stage3/v_belly.png`
(belly line + ground).

## Taste target (verbatim, judges every choice)

- **Recognizable at a glance**: red fox = orange body, white bib/chin/tail
  tip, dark socks/ears. The palette reads before any detail.
- **Cartoonish**: simplified masses over realism; clean shapes; a silhouette
  a child could cut out of paper; exaggeration welcome; NO realistic fur
  rendering required — flat or lightly textured masses are correct; hatch-
  texture is optional garnish.
- **Cute/appealing**: rounded where roundness flatters, alert but friendly
  face, nothing gaunt or snarly.
- Test: *"would it look at home as a children's picture-book character?"*
- Canvas vs reference vs taste target at every judgment: reference supplies
  structure/color truth, taste target supplies style; style wins on conflict
  but structure failures are never style.

## State (do not redo)

13 accepted batches (000–012), verify OK 13/13. Layers:
underdrawing/ground/coat/socks/fur. Next batch index **013**. Canvas
2400×1350. This batch repairs four R1-review findings: head/body coat
value step, paper holes at the haunch seam and line/fill halos, missing
ground contact, hard tail-tip boundary.

## The batch: `013_r1fix2` (LAYER = "fur", seven glaze passes, in order)

This batch READS THE CANVAS: call `ctx.canvas_reading()` BARE as the
FIRST statement of `commands(ctx)` (order-dependency marker; api.py
returns None), then take content from the injected canvas:
`canvas = np.array(cv, dtype=np.float32, copy=True)` (float RGB, H×W×3,
0..1 — the 007_r1fixes.py pattern). Then `lum = canvas.mean(axis=2)`.
Masks: `from geometry import fox_masks`; `m = fox_masks()`; `X`, `Y`
injected grids (use bare); unions via `np.maximum`, cuts via
`* (1.0 - m)`.

Define once, reuse:
```
creams = np.maximum(np.maximum(m["bib"], m["face_cream"]),
                    np.maximum(m["muzzle_white"], m["chin_cheek"]))
body = np.maximum(np.maximum(m["torso"], m["tail"]), m["haunch"])
```
NOTE: `fox_masks()` has NO `tail_brush` key (that name exists only in
`ink_paths()`); use `m["tail"]`. Deliberately EXCLUDED from `body`:
`head`, `neck` (already terracotta — glazing them would widen the step
P1 closes).

1. **P1 coat unify** (glaze, col (0.72, 0.38, 0.22), a 0.10, seed 551):
   region = `body * (1.0 - m["rump_pale"]) * (1.0 - creams) * (1.0 - m["head"])`.
   Warms/deepens the barrel toward the neck's terracotta so head and body
   read as one paint (the reference's russet→sandy gradient, stylized).
2. **P2a withers band-tint** (glaze, col (0.80, 0.62, 0.47), a 0.22,
   seed 552): region =
   `m["torso"] * np.clip((X - 480.0)/40.0, 0, 1) * np.clip((920.0 - X)/40.0, 0, 1) * np.clip((Y - 545.0)/30.0, 0, 1) * np.clip((665.0 - Y)/30.0, 0, 1)`.
   The pale grey-green halo where coat fill stops short of the back
   line (measured band x≈560–860, y≈550–650, mean lum 0.495) — tint it
   warm so it reads as coat, not paper. The band dies where the topline
   dips below it; rump excluded by the x-window.
3. **P2b thigh seam-tint** (glaze, col (0.80, 0.62, 0.47), a 0.22,
   seed 553): region =
   `m["haunch"] * np.clip((X - 340.0)/30.0, 0, 1) * np.clip((480.0 - X)/30.0, 0, 1) * np.clip((Y - 660.0)/30.0, 0, 1) * np.clip((930.0 - Y)/30.0, 0, 1)`.
   The pale strip between the dark haunch panel and the torso fill
   (measured window x≈360–470, y≈680–920, mean lum 0.512) — kill the
   green-grey cast; the panel's darks barely move under multiply.
4. **P2c tail-left band-tint** (glaze, col (0.80, 0.62, 0.47), a 0.18,
   seed 554): region =
   `m["tail"] * np.clip((X - 100.0)/30.0, 0, 1) * np.clip((235.0 - X)/30.0, 0, 1) * np.clip((Y - 760.0)/30.0, 0, 1) * np.clip((1030.0 - Y)/30.0, 0, 1)`.
   The tail-left halo band (measured x≈120–220, y≈780–1020).
5. **P3a belly occlusion** (glaze, col (0.62, 0.58, 0.50), a 0.15,
   seed 555): region = `m["contact_shadow"] * (1.0 - creams)`. Soft
   falloff under the belly — quiet, no hard cast-shadow shape.
6. **P3b paw contact** (glaze, col (0.55, 0.50, 0.42), a 0.20, seed 556):
   region = `np.maximum(m["contact_shadow"],
   np.maximum(np.maximum(m["paw_fn"], m["paw_ff"]),
   np.maximum(m["paw_hn"], m["paw_hf"])))`. Grounds the paws (the
   paw-mask part is dark-on-dark Δ≈0.01 — the grounding work is the
   contact_shadow footprint; that is intended).
7. **P4 tip bridge** (glaze, col (0.45, 0.27, 0.18), a 0.22, seed 557):
   region = `np.maximum(m["tail_tip"], np.roll(m["tail_tip"], -18,
   axis=0) * m["tail"])`. The roll is NEGATIVE (up): the hard boundary
   is the tip's TOP edge (measured y≈1048–1072; −18 leaves only ~31 px
   outside `tail`). A value gradient across the tip's top boundary
   instead of a hard step.

Self-judge at native res AND whole view: head/body step closed at the
neck junction (no visible cliff at 1×); the three tinted bands read as
warm coat (no green-grey cast, no hard band edges — the 30/40-px ramps
must not show); rump wedge STILL palest of body zones — by chroma (its
lum 0.4420 vs torso 0.4987 at 012; the wedge is palest by SATURATION,
not luminance — judge accordingly, report before/after wedge RGB);
creams and head untouched (0 changed px on `head`, `bib`, `face_cream`);
belly shadow quiet; paws grounded; tip boundary reads as fur gradient;
outside the body only the sanctioned contact_shadow footprint changes
(background otherwise Δ=0 except ≤2px contour feather ~.01; sock
BODIES not repainted).

## Mechanics (paid-for traps — each cost someone a failure)

- Batch file: module-level `LAYER` string + `commands(ctx)`. Imports:
  `kerros.api`, `kerros.geometry`, project `geometry`, `numpy`, `math` —
  nothing else (no cv2, no scipy).
- `ctx.canvas_reading()` MUST be called BARE as the first statement of
  `commands(ctx)` (order-dependency marker; api.py returns None) — the
  content is the injected `cv` array (pattern per 007_r1fixes.py).
- `paint batch new r1fix2` — slug WITHOUT index prefix (the runner adds
  it). REFUSES duplicate slugs; never re-run over a draft you are
  editing.
- `np.roll` wraps at edges — the tip mask is mid-canvas, safe here; do
  not roll anything that touches an image border.
- Seeds 551–557: LITERAL integer literals; glaze REQUIRES literal
  `seed=`.
- Redo loop: `paint undo 1 --project projects/fox3` MOVES the batch file
  to `batches/_undone/` — `mv` it back before re-accept. Accept does NOT
  move batch files. Max ONE redo — over the cap, STOP and report.
- Run paint with FULL output visible — never `>/dev/null 2>&1` a
  state-changing chain.
- Whole-view snippet (after accept; stages/ exists):
  ```python
  import numpy as np, cv2
  ck = np.load("projects/fox3/checkpoints/013.npy")
  img = (np.clip(ck,0,1)*255+0.5).astype(np.uint8)
  cv2.imwrite("projects/fox3/stages/013.png",
              cv2.cvtColor(img, cv2.COLOR_RGB2BGR))   # RGB->BGR, ALWAYS (MEM-039)
  ```
  Plus native closeups: neck junction, haunch seam, tail tip, paws. A
  truncated image read is NOT a look (re-read); if image display fails,
  STOP and report.

## The loop (in order)

Before-pictures FIRST, then: `paint audit` → `paint accept` → READ printed
review PNGs + your whole view + native closeups → self-judge per the
criteria above. Structurally wrong → undo 1, mv back, fix, re-accept.
Then `paint verify` (must print OK), STOP.

## Do NOT

No pencil, no ink lines, no screen, no gouache (all five passes are
glaze), no hatching. No geometry.py edits (if a mask is genuinely
insufficient — e.g. `haunch` does not cover the visible paper strip,
which you will SEE in your canvas read — STOP and report in QUESTIONS).
No touching: head, ears, creams, background, socks. No git. No manifest
hand-edits. No paint outside projects/fox3.

## Report (final message, first line STATUS)

STATUS: done | questions | blocked. Pass inventory (region/col/a/seed,
one line each); per-band mean-lum before/after receipts (P2a/P2b/P2c,
from your canvas read + post-accept review crops); rump-wedge RGB
before/after; per-pass region px counts; what your looks showed; redo
or not; review image paths (absolute) + verify result. QUESTIONS /
ASSUMPTIONS at the end, verbatim receipts.
