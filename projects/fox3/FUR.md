# FUR.md — fox3 stage-III fur/edge relay — WORKER BRIEF (dispatch A)

You are the stage-III fur/edge painter for fox3 (kerros). Fresh context:
this file + `/srv/ssd/repos/kerros/CLAUDE.md` (loop protocol + §9 pitfalls)
are your whole spec. Run paint from `/srv/ssd/repos/kerros` with
`/srv/ssd/repos/kerros/.venv/bin/paint --project projects/fox3 ...`.
Reference crops (read ONE image per message, absolute paths; LOOK before
each batch and after each accept):
`/srv/ssd/tmp/opencode/fox3-stage2/ref_coat.jpg` (coat zoning/fur feel),
`/srv/ssd/tmp/opencode/fox3-stage2/ref_tail.jpg` (brush + hind legs),
`/srv/ssd/tmp/opencode/fox3-stage2/ref_ground.jpg` (stockings, paws),
`/srv/ssd/tmp/opencode/fox3-stage2/ref_head.jpg` (head).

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

8 accepted batches (000–007), verify OK 8/8 bit-exact. Layers:
underdrawing/ground/coat/socks. Next batch index **008**. Canvas 2400×1350.
The COMMITTED ink contour + all wash masses are IN the canvas. Your fur
paints OVER everything in log order as ink hatch strokes + transparent
glazes — the dark line reads through (watercolor line-and-wash; this is the
ruled multiply route, MEM-036). **No gouache, no screen in this dispatch**
(light/catchlights are a later brief). Accept review crops are region-
scoped and numbered by review ROUND (manifest review_round 31, it moves) —
regenerate your own whole views (snippet below).

## Palette (float32 RGB; hatch cols + glaze cols for YOUR passes)

| name | RGB | use |
|---|---|---|
| fur_back | (0.52, 0.26, 0.14) | dark red-brown grain on the warm back |
| fur_flank | (0.62, 0.38, 0.22) | flank/belly hanging fur |
| fur_tail | (0.45, 0.28, 0.18) | tail brush grain (over dark-top + rust mid) |
| fur_bib | (0.74, 0.68, 0.60) | pale bone strokes breaking the bib edge |
| fur_rump | (0.70, 0.55, 0.45) | taupe re-grain of rump/haunch |
| fur_crown | (0.55, 0.28, 0.15) | head crown grain + temple-shade re-integration |
| fur_sock | (0.60, 0.38, 0.24) | rust hairs feathering the sock tops |
| shadow_warm | (0.480, 0.390, 0.300) | leg articulation ticks (from WASHES.md) |

## Measured facts (use these; never re-measure, never guess)

- `import geometry` works in batches. Masks (33): bib, chest, chin_cheek,
  contact_shadow, ear_far, ear_near, eye, face_cream, grass_light, haunch,
  head, leg_ff, leg_fn, leg_hf, leg_hn, muzzle, muzzle_white, neck, nose,
  paw_ff, paw_fn, paw_hf, paw_hn, rump_pale, scrub_dark, shoulder_warm,
  sock_ff, sock_fn, sock_hf, sock_hn, tail, tail_tip, torso. Plus
  `geometry.body_coat()` (coat base, whites already subtracted — INCLUDES
  head, ears, tail, legs) and `geometry.fox_masks()`.
- `geometry.SOCK_Y = {hn:1070, hf:1075, fn:1085, ff:1090}`; paws y≈1215–1296.
- Topline: y≈555–585 (neck end 555 → shoulder apex 559 → rump 581); torso
  y≈560–910; belly floor y≈895–925; neck/chest column x≈770–1060.
- Head mass x≈895–1165, y≈513–783; crown line descends (978,522)→stop
  (1056,620)→muzzle; face_cream wedge below the eye is PAINTED CREAM — keep
  your strokes off it.
- Tail: root y≈640, tip (206,1172), widest 163px at y≈880–1010; zoning:
  dark top band y<830, warm rust mid y≈830–1010, near-black tip = tail_tip.
- `X`, `Y` are injected grids (use bare, do not import). Float masks union
  with np.maximum, NEVER `|`. Subtract with `* (1.0 - mask)`.
- One ACCEPTED defect to re-integrate: the dome-right heal patch (x≈1040–
  1130, y≈555–650) — a median-heal artifact that currently reads as a
  plausible temple shadow (MEM-042). Your crown fur pass must re-grain it
  so it reads as fur shading, not a smudge. Do not try to erase it.

## Two batches, in order (ONE batch each; write a real docstring — it
## becomes the manifest note)

### 1. `008_fur` (LAYER = "fur") — directional fur, six hatch passes

Pattern per pass (fox2's proven 008_fur.py structure — mirror it):
`ink = ctx.new_ink()` → `api.hatch(ink, region, angle=…, spacing=…,
length=…, w=…, jitter=…, seed=…, breaks=…)` → `ctx.apply_ink(ink, col=…,
op=…)`. ONE ink instance per pass; never apply the same instance twice.
NEVER pass `density=` at all (scalar crashes).

1. BACK grain (fur_back, op 0.45): region
   `body_coat() * (1.0 - m["head"]) * (1.0 - np.maximum(m["ear_near"], m["ear_far"])) * np.clip((850.0 - Y) / 230.0, 0.0, 1.0)`;
   angle 153, spacing 6, length 48, w 1.1, jitter 0.5, breaks 0.3, seed 501.
2. FLANK/BELLY hang (fur_flank, op 0.40): region
   `np.maximum(np.maximum(m["torso"], m["chest"]), m["neck"]) * np.clip((Y - 620.0) / 260.0, 0.0, 1.0)`;
   angle 100, spacing 7, length 40, w 1.0, jitter 0.6, breaks 0.4, seed 502.
3. TAIL brush (fur_tail, op 0.45): region `m["tail"] * (1.0 - m["tail_tip"])`;
   angle 127, spacing 6, length 58, w 1.2, jitter 0.5, breaks 0.35, seed 503.
   (Also unifies the tail-root junction — verify the root reads seated.)
4. BIB edge break (fur_bib, op 0.35): region
   `np.clip(1.0 - np.abs(distance_field(m["bib"]) - 13.0) / 13.0, 0.0, 1.0)`
   (import `distance_field` from `kerros.geometry`); angle 110, spacing 5,
   length 26, w 0.9, jitter 0.7, breaks 0.5, seed 504. Pale strokes must sit
   ON the bib boundary, breaking the clean ellipse read — not inside the
   red, not on paper.
5. RUMP/HAUNCH re-grain (fur_rump, op 0.30): region `m["haunch"] * body_coat()`;
   angle 100, spacing 6, length 40, w 1.0, jitter 0.6, breaks 0.4, seed 505.
   The rump must stay the PALEST body zone (MEM-038: appearance governs —
   if these strokes darken it toward the flank, LOWER op or hold region
   back; flag in ASSUMPTIONS).
6. HEAD CROWN grain + temple re-integration (fur_crown, op 0.28): region
   `m["head"] * (1.0 - np.maximum(m["face_cream"], m["muzzle_white"])) * np.clip((680.0 - Y) / 160.0, 0.0, 1.0)`;
   angle 150, spacing 6, length 30, w 0.9, jitter 0.6, breaks 0.4, seed 506.
   Short strokes; the dome-right heal patch must end up reading as fur
   shading. Keep the cream wedge and the eye/nose masses clean.

### 2. `009_edgeres` (LAYER = "fur") — sock-top feathering + leg articulation

1. SOCK-TOP feather, front pair (fur_sock, op 0.35): region
   `np.maximum(m["leg_fn"], m["leg_ff"]) * np.clip(1.0 - np.abs(Y - 1087.0) / 40.0, 0.0, 1.0)`;
   angle 95, spacing 5, length 22, w 0.9, jitter 0.7, breaks 0.5, seed 511.
   The straight horizontal sock cuts (SOCK_Y band-cuts) must read feathered
   after this — rust hairs crossing the boundary, NOT a new band.
2. SOCK-TOP feather, hind pair (fur_sock, op 0.35): region
   `np.maximum(m["leg_hn"], m["leg_hf"]) * np.clip(1.0 - np.abs(Y - 1072.0) / 40.0, 0.0, 1.0)`;
   same angle/spacing/length/w/jitter/breaks, seed 512.
3. HOCK ticks (shadow_warm GLAZE, a 0.12): region
   `np.maximum(m["leg_hn"], m["leg_hf"]) * np.clip(1.0 - np.abs(Y - 1030.0) / 45.0, 0.0, 1.0)`;
   `glaze(cv, region, (0.480, 0.390, 0.300), a=0.12, seed=513)` — read the
   actual glaze signature in kerros/api.py first (seed param shape). Quiet
   value tick at the hock — articulation hint, not a stripe.
4. ELBOW/KNEE hints (shadow_warm GLAZE, a 0.10): region
   `np.maximum(m["leg_fn"], m["leg_ff"]) * np.clip(1.0 - np.abs(Y - 1000.0) / 40.0, 0.0, 1.0)`;
   glaze a 0.10, seed 514. Even quieter than the hock.

## Mechanics (paid-for traps — each cost someone a failure)

- Batch files: module-level `LAYER` string + `commands(ctx)`. Imports:
  `kerros.api`, `kerros.geometry`, project `geometry`, `numpy`, `math` —
  nothing else (audit rejects the rest).
- Seeds 501–506 (008) and 511–514 (009): LITERAL integer literals. No
  `hash()`. glaze/screen/gouache REQUIRE literal `seed=`; hatch warns
  without one.
- `thick_path_poly` returns POINTS not masks; `poly_mask` rasterizes.
  `hatch(density=…)` scalar crashes — never pass density.
- `paint batch new <slug>` REFUSES duplicate slugs (and overwrites an
  existing draft file — never re-run it over a draft you are editing).
- Redo loop: `paint undo 1 --project projects/fox3` MOVES the batch file to
  `batches/_undone/` — `mv` it back before re-accept. Accept does NOT move
  batch files.
- Run paint with FULL output visible — never `>/dev/null 2>&1` a
  state-changing chain (MEM-034: a swallowed chain proves nothing).
- `projects/fox3/stages/` exists. Whole-view snippet (after each accept):
  ```python
  import numpy as np, cv2
  ck = np.load("projects/fox3/checkpoints/<NNN>.npy")
  img = (np.clip(ck,0,1)*255+0.5).astype(np.uint8)
  cv2.imwrite("projects/fox3/stages/<NNN>.png",
              cv2.cvtColor(img, cv2.COLOR_RGB2BGR))   # RGB->BGR, ALWAYS (MEM-039)
  ```
  Plus native-res closeups of each pass region (a 1200px whole view hides
  thin strokes — closeups are where line-level verdicts happen).
- An image read that comes back truncated is NOT a look — re-read before
  narrating anything about it (MEM-034). If image display fails, STOP and
  report exactly that — never review from imagination.

## The loop (per batch, in order)

Look at the reference crop(s) FIRST, then write the batch: `paint audit` →
`paint accept` → READ the printed review PNGs + your regenerated whole view
+ native closeups → self-judge: fur reads as directional grain following the
form (back sweeps head→tail, flank hangs down, tail runs along the brush);
no disc seams; no fur outside the coat (backgrounds, creams, eye/nose,
paw-paper untouched); sock tops feathered not banded; tail root seated;
temple patch integrated; ink lines still read through. Structurally wrong →
undo 1, mv back, fix, re-accept. Max ONE redo per batch — over the cap,
STOP and report. After 009: `paint verify` (must print OK), STOP.

## Do NOT

No gouache, no screen, no pencil, no new ink lines (hatch passes + the two
articulation glazes are your only mark types), no catchlights (later brief).
No geometry.py edits (masks all exist; if one is genuinely insufficient,
STOP and report in QUESTIONS). No git. No manifest hand-edits. No paint
outside projects/fox3. No touching the eye/nose masses, the ear cups, or
the creams' values.

## Report (final message, first line STATUS)

STATUS: done | questions | blocked. Per batch: pass inventory (region/
angle/seed/col/op one line each) / what your looks showed / redo or not.
Review image paths (absolute) + verify result. QUESTIONS / ASSUMPTIONS at
the end, verbatim receipts.
