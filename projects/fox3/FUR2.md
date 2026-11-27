# FUR2.md — fox3 stage-III relay B: sock-edge fix-forward + face detail — WORKER BRIEF

You are the stage-III detail painter for fox3 (kerros), relay B. Fresh
context: this file + `/srv/ssd/repos/kerros/CLAUDE.md` (loop protocol +
§9 pitfalls) are your whole spec. Run paint from `/srv/ssd/repos/kerros`
with `/srv/ssd/repos/kerros/.venv/bin/paint --project projects/fox3 ...`.
Reference crops (read ONE image per message, absolute paths; LOOK before
each batch and after each accept):
`/srv/ssd/tmp/opencode/fox3-stage2/ref_head.jpg` (eye/nose/muzzle/jaw),
`/srv/ssd/tmp/opencode/fox3-stage2/ref_ground.jpg` (sock tops, paws),
`/srv/ssd/tmp/opencode/fox3-stage3/s3_eye.png` + `s3_nose.png` +
`s3_sockf.png` (current canvas state at native res — your before-pictures).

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
  but structure failures are never style. Anti-tracing: no pixel copying.

## State (do not redo)

10 accepted batches (000–009), verify OK 10/10. Layers:
underdrawing/ground/coat/socks/fur. Next batch index **010**. Canvas
2400×1350. Relay A (008/009) put directional fur grain on the body and a
first (weak) sock-top feather pass. The eye is a dark almond (near_black
a≈.90, center (1045,662), rx27/ry16, −10°); the nose a dark button
(center (1157,743), r≈20×16, slightly enlarged in 006). Eye/nose already
carry their MASS value — you add DETAIL only. Accept review crops are
region-scoped and numbered by review ROUND — regenerate your own whole
views (snippet at the bottom).

## Palette (float32 RGB)

| name | RGB | use |
|---|---|---|
| near_black | (0.114, 0.118, 0.090) | tear-line ink; eye unifying glaze |
| cream_catch | (0.93, 0.91, 0.86) | eye catchlight (gouache dot), nose top-light |
| shadow_warm | (0.480, 0.390, 0.300) | eye-socket shade, jaw shadow, muzzle depth, sock pre-shadow |
| fur_sock | (0.60, 0.38, 0.24) | stronger sock-top feather strokes |
| rust_deep | (0.550, 0.300, 0.180) | (only if a feather stroke needs more warmth) |

## Measured facts (use these; never re-measure, never guess)

- `import geometry` works in batches; masks as in WASHES.md (33 named).
  Relevant: eye, nose, muzzle, muzzle_white, face_cream, chin_cheek, bib,
  head, leg_fn, leg_ff, leg_hn, leg_hf, sock_fn, sock_ff, sock_hn, sock_hf,
  paw_fn, paw_ff, paw_hn, paw_hf.
- `geometry.SOCK_Y = {hn:1070, hf:1075, fn:1085, ff:1090}` — the sock band
  cuts. Front pair feet at y≈1268, hind ≈1238.
- Eye mask `_e(1045,662,27,16,ang=-10)`; nose mask `_e(1157,743,20,16)`.
- `geometry.ink_paths()["tear_line"] = [(1060,675),(1085,712)]` — the
  fox-specific dark eye→muzzle line, currently a faint PENCIL guide showing
  through the washes. It is the ONLY designed owner of that edge.
- `X`, `Y` injected grids (use bare). Float-mask unions: np.maximum, never
  `|`. Subtract: `* (1.0 - m)`.

## Two batches, in order (ONE batch each; write a real docstring — it
## becomes the manifest note)

### 1. `010_sockfeather2` (LAYER = "fur") — finish the sock-top feathering

Relay A's feather (seeds 511/512, op .35, length 22, band ±40px) softened
the cuts but they still read near-straight at 1:1. Fix forward — a STRONGER
pass concentrated at the boundary, crossing it steeply:

1. Front pair (fur_sock, op 0.45): region
   `np.maximum(m["leg_fn"], m["leg_ff"]) * np.clip(1.0 - np.abs(Y - 1087.0) / 20.0, 0.0, 1.0)`;
   angle 85, spacing 4, length 34, w 1.1, jitter 0.75, breaks 0.55, seed 521.
   Longer strokes + tighter band = hairs that START on the leg above the
   cut and tail across it.
2. Hind pair (fur_sock, op 0.45): same params, region
   `np.maximum(m["leg_hn"], m["leg_hf"]) * np.clip(1.0 - np.abs(Y - 1072.0) / 20.0, 0.0, 1.0)`,
   seed 522.
3. Pre-shadow above the cut (shadow_warm GLAZE, a 0.08): region
   front: `np.maximum(m["leg_fn"], m["leg_ff"]) * np.clip((1085.0 - Y) / 14.0, 0.0, 1.0) * np.clip((Y - 1042.0) / 14.0, 0.0, 1.0)`
   (a thin band y≈1042–1085 ONLY on the leg side, fading up from the cut);
   glaze seed 523. Fur darkens toward the boot — this knocks the value step.
4. Hind equivalent (shadow_warm glaze, a 0.08): band y≈1028–1070 on
   `np.maximum(m["leg_hn"], m["leg_hf"])`, seed 524.

Self-judge at native 2×: the sock tops read as fur meeting boot (irregular,
hairy), NOT a straight cut and NOT a new horizontal band. The light gap
between the tail tip and the near hind sock must survive (0 changed px on
`tail_tip`).

### 2. `011_facedetail` (LAYER = "fur") — the face reads alive

Order matters within the batch: shading glazes FIRST, ink tear-line, then
catchlights LAST (light goes on top of everything).

1. EYE-SOCKET shade (shadow_warm glaze, a 0.10, seed 531): a soft ring
   around the eye so it sits IN the face, not ON it. Region (one
   expression) =
   `api.ellipse_mask(1045, 662, 44, 30, ang=-10.0, blur=14.0) * (1.0 - m["eye"]) * m["head"] * (1.0 - m["face_cream"])`.
   The eye almond itself must stay dark (the ring excludes it).
2. Eye unifying glaze (near_black glaze, a 0.30, seed 532): region
   `m["eye"]` — deepens the almond to its final value and mutes the faint
   pencil ticks inside it (eye_cross reads through).
3. TEAR-LINE ink (the designed fox mark): `p = geometry.ink_paths()`;
   `ink = ctx.new_ink()`;
   `ink.line(api.catmull(p["tear_line"], closed=False, n=6), w0=1.8, w1=0.9,
   seed=533)` — the line runs (1060,675)→(1085,712), the eye's lower edge
   toward the muzzle. Then `ctx.apply_ink(ink, col=(0.114,0.118,0.090),
   op=0.75)`. Thin, dark, fox-specific. It must START at the eye's rim,
   not float.
4. JAW shadow (shadow_warm glaze, a 0.12, seed 534): under the jaw/cheek
   on the cream side — region =
   `np.maximum(m["chin_cheek"], m["muzzle_white"]) * np.clip(1.0 - np.abs(Y - 762.0) / 26.0, 0.0, 1.0)`.
   A soft warm band where cream meets the jaw — the creams must stay ONE
   connected mass (no hard band, no separate stripe).
5. MUZZLE depth (shadow_warm glaze, a 0.10, seed 535): region
   `m["muzzle_white"] * np.clip(1.0 - np.abs(X - 1108.0) / 60.0, 0.0, 1.0) * np.clip(1.0 - np.abs(Y - 762.0) / 22.0, 0.0, 1.0)`
   — a faint warmth low on the muzzle so it reads as volume (the mouth line
   is the lower boundary; keep the shadow ABOVE the mouth ink, off the
   chin's paper-pale zone).
6. NOSE top-light (cream_catch GOUCACHE, op 0.30, seed 536): region
   (one expression) =
   `(np.maximum(api.ellipse_mask(1154, 737, 12, 7, ang=-15.0, blur=4.0), api.ellipse_mask(1157, 740, 16, 11, ang=-15.0, blur=5.0))) * m["nose"]`
   — union of a highlight core and a slightly larger nose-side ellipse,
   clamped by the nose mask so it lands on the button's upper-left as a
   whisper of wet-nose highlight, NOT a white dot. Cap at 1.0 with
   `np.clip(region, 0.0, 1.0)` before passing.
7. EYE catchlight (cream_catch GOUCACHE, op 0.95, seed 537): region
   `api.ellipse_mask(1052, 656, 5.0, 3.5, ang=-10.0, blur=1.2)` — ONE small
   bright dot in the almond's upper-forward area (fox faces right: toward
   the nose, slightly up). This is the detail the whole face works for;
   wrong place or size = redo. If it lands outside the almond at native
   res, adjust the ellipse (not the op) — max ONE redo.

Self-judge at native res: eye reads round-dark with ONE catchlight; tear-
line connects eye→muzzle subtly; jaw/muzzle shading reads as form, creams
still one mass; nose button with faint top light; NOTHING on the creams'
edges, no hard bands anywhere.

## Mechanics (paid-for traps — each cost someone a failure)

- Batch files: module-level `LAYER` string + `commands(ctx)`. Imports:
  `kerros.api`, `kerros.geometry`, project `geometry`, `numpy`, `math` —
  nothing else. NOTE: `import cv2` is NOT in the allowlist — build blurs
  from `api.ellipse_mask(..., blur=…)` as spec'd above.
- Seeds 521–524 and 531–537: LITERAL integer literals. glaze/gouache
  REQUIRE literal `seed=`; hatch carries one.
- When a batch needs a canvas-side color field (none should here),
  canvas-reading requires `ctx.canvas_reading()` as the FIRST statement —
  avoid; these batches are pure region math.
- `paint batch new <slug>` — pass the slug WITHOUT an index prefix (relay
  A's `batch new 008_fur` produced `008_008_fur.py`); the runner adds the
  index. REFUSES duplicate slugs; never re-run over a draft you are
  editing.
- Redo loop: `paint undo 1 --project projects/fox3` MOVES the batch file to
  `batches/_undone/` — `mv` it back before re-accept. Accept does NOT move
  batch files. Max ONE redo per batch — over the cap, STOP and report.
- Run paint with FULL output visible — never `>/dev/null 2>&1` a
  state-changing chain.
- Whole-view snippet (after each accept; stages/ exists):
  ```python
  import numpy as np, cv2
  ck = np.load("projects/fox3/checkpoints/<NNN>.npy")
  img = (np.clip(ck,0,1)*255+0.5).astype(np.uint8)
  cv2.imwrite("projects/fox3/stages/<NNN>.png",
              cv2.cvtColor(img, cv2.COLOR_RGB2BGR))   # RGB->BGR, ALWAYS (MEM-039)
  ```
  Plus native-res closeups of your regions — line-level verdicts happen at
  native res; a 1200px whole view hides them. A truncated image read is NOT
  a look (re-read); if image display fails, STOP and report.

## The loop (per batch, in order)

Reference crop FIRST, then: `paint audit` → `paint accept` → READ printed
review PNGs + your whole view + native closeups → self-judge per the batch's
criteria. Structurally wrong → undo 1, mv back, fix, re-accept. After 011:
`paint verify` (must print OK), STOP.

## Do NOT

No pencil, no new ink lines beyond the tear-line, no screen, no hatching
beyond 010's two passes. No geometry.py edits (if a mask is genuinely
insufficient, STOP and report in QUESTIONS). No touching: the ear cups,
the back-rim (stage IV), the body fur grain, the background. No git. No
manifest hand-edits. No paint outside projects/fox3.

## Report (final message, first line STATUS)

STATUS: done | questions | blocked. Per batch: pass inventory (one line
each) / what your looks showed / redo or not. Review image paths (absolute)
+ verify result. QUESTIONS / ASSUMPTIONS at the end, verbatim receipts.
