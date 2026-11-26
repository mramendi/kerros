# WASHES.md — fox3 stage-II wash relay — WORKER BRIEF

You are the stage-II wash painter for fox3 (kerros). Fresh context: this
file + `/srv/ssd/repos/kerros/CLAUDE.md` (loop protocol + §9 pitfalls) are
your whole spec. Run paint from `/srv/ssd/repos/kerros` using
`/srv/ssd/repos/kerros/.venv/bin/paint --project projects/fox3 ...`.
Reference crops for your looks (read ONE image per message, absolute paths):
`/srv/ssd/tmp/opencode/fox3-stage2/ref_head.jpg` (head/muzzle/ear),
`ref_coat.jpg` (flank/shoulder/rump zoning), `ref_tail.jpg` (brush + hind
legs + tip), `ref_ground.jpg` (stockings, paws, contact).

## Taste target (verbatim, judges every choice)

- **Recognizable at a glance**: red fox = orange body, white bib/chin/tail
  tip, dark socks/ears. The palette reads before any detail.
- **Cartoonish**: simplified masses over realism; clean shapes; a silhouette
  a child could cut out of paper; exaggeration welcome; NO realistic fur
  rendering required — flat or lightly textured masses are correct.
- **Cute/appealing**: rounded where roundness flatters, alert but friendly
  face, nothing gaunt or snarly.
- Test: *"would it look at home as a children's picture-book character?"*
- Canvas vs reference vs taste target at every judgment: reference supplies
  structure/color truth, taste target supplies style; style wins on conflict
  but structure failures are never style. Anti-tracing: the photo is for
  structure and color truth, not rendering.

## State (do not redo)

2 accepted batches, 000/001, layer `underdrawing` — a COMMITTED ink contour
underdrawing (single-coverage silhouette + face). Next batch index 002.
Canvas 2400×1350. The ink lines are already IN the canvas: your washes paint
OVER them in log order as TRANSPARENT glazes — the dark line reads straight
through a glaze (watercolor line-and-wash). Never hide/cover the ink with
opaque paint; never draw new ink/pencil (this stage is washes only — no
hatch, fur is stage III). Layers need no setup: each batch declares a
module-level `LAYER` string and accept auto-creates it. Accept review crops
are region-scoped and numbered by review ROUND (next=23), not batch index —
regenerate your own whole views (below).

## Palette (float32 RGB; photo-sampled where noted, design-pushed where noted)

| name | RGB | where |
|---|---|---|
| paper | (0.965, 0.935, 0.860) | value reference — creams must read darker than this |
| coat_red (design push) | (0.776, 0.353, 0.180) | body base: torso, neck, head crown, outer tail |
| coat_warm (design push) | (0.804, 0.376, 0.157) | shoulder/neck warmth push |
| terracotta (photo #ae896e) | (0.682, 0.537, 0.431) | flank/lower-side zoning |
| taupe_pale (photo #a79081) | (0.655, 0.565, 0.506) | rump/haunch — palest body zone |
| cream_bone (photo #ded6c9) | (0.871, 0.839, 0.788) | bib/chest/chin/muzzle/face wedge — BONE, not paper |
| near_black (photo #1d1e17) | (0.114, 0.118, 0.090) | socks, ear cups/edges, tail tip |
| rust_deep | (0.550, 0.300, 0.180) | tail lower band, belly pool, upper-leg rust strips |
| shadow_warm | (0.480, 0.390, 0.300) | form shadows under creams, contact pool |
| sage_scrub (photo #878b72) | (0.529, 0.545, 0.447) | dark-behind-body backdrop band |
| grass_light (photo #b1b57e) | (0.694, 0.710, 0.494) | light-behind-legs backdrop band |

## Measured facts (use these; never re-measure, never guess)

- `import geometry` works in batches (project dir is on sys.path). Mask
  names (33): bib, chest, chin_cheek, contact_shadow, ear_far, ear_near,
  eye, face_cream, grass_light, haunch, head, leg_ff, leg_fn, leg_hf,
  leg_hn, muzzle, muzzle_white, neck, nose, paw_ff, paw_fn, paw_hf, paw_hn,
  rump_pale, scrub_dark, shoulder_warm, sock_ff, sock_fn, sock_hf, sock_hn,
  tail, tail_tip, torso. Plus `geometry.body_coat()` (coat base, whites
  already subtracted) and `geometry.fox_masks()`.
- `geometry.SOCK_Y = {hn:1070, hf:1075, fn:1085, ff:1090}` — stocking
  band-cuts per leg (sock_* masks already embody them). Paws sit y≈1215–1296.
- `geometry.EMERGE = {hn:(940,945), hf:(965,950), fn:(926,926), ff:(923,923)}`
  — leg emergence points (belly fur curtain owns leg tops).
- Tail: root ~y662, visible mass y≈608–1175, widest ~163px at y≈880–1010;
  photo zoning: dark upper/outer band ~30–35% of length from root, middle
  rust, bottom ~20–25% black (the black tip = `tail_tip` mask, batch 005).
- Cream boundary (face): ~45.5%W just behind the eye angling to ~43.5%W at
  the jaw corner, then down the throat — `face_cream`/`bib`/`chest` masks
  embody it; the pale mass must read as ONE continuous family mouth→chest.
- Ground plan: dark-behind-body (scrub) above/behind the torso, light-
  behind-legs (grass) below — must survive at thumbnail or the fox sinks.
- Fox region for cutting backdrop masks: `fox = np.maximum.reduce([torso,
  head, neck, tail, haunch, leg_ff, leg_fn, leg_hf, leg_hn])` — derive
  inline, NO geometry.py edits ever. Float masks union with np.maximum,
  never `|`.

## Four batches, in order (ONE batch each; write a real docstring — it
## becomes the manifest note)

### 1. `002_backdrop` (LAYER = "ground") — ground the fox
- Sage scrub band: `scrub_dark` glaze, sage_scrub at a≈0.8, cut by the fox
  region (× (1 − fox)); slightly darker value toward the top (one extra
  deeper glaze on its upper third).
- Grass band: `grass_light` glaze, grass_light at a≈0.55–0.65, fox-cut.
- Contact shadow: `contact_shadow` glaze, shadow_warm at a≈0.35 — must
  VISUALLY TOUCH the paw silhouettes (floating-shadow is a named defect).
- Backdrop bands stay quiet/soft (wobble or blur edges); they are a value
  plan, not a subject. Soft-seam where scrub meets grass.

### 2. `003_coat` (LAYER = "coat") — the warm body
- Base: `body_coat()` glaze, coat_red a≈0.5, then a second coat_red a≈0.3
  pass (build the red in layers). Union leg upper parts with the coat if
  the base leaves leg-tops unpainted (np.maximum, overlap at roots —
  mask-root-gap is a named defect).
- Shoulder/neck push: `shoulder_warm` + `neck` glaze coat_warm a≈0.35.
- Head crown: `head` glaze coat_red a≈0.4 (cream wedge reserved for batch 3).
- Rump zoning (deliberate boundary — the pair's coat-zoning item):
  `rump_pale` + `haunch` glaze taupe_pale a≈0.45; flank strip glaze
  terracotta a≈0.35 between the warm front and pale rump. Boundaries SOFT
  (wobble/blur) — a hard disc edge is the disc-seams defect.
- Belly pool: lower torso band (y≈950–1120 ramp) glaze rust_deep a≈0.25,
  cut to the coat.
- Tail: dark upper/outer band (tail ∩ y<~830) glaze near_black a≈0.35;
  middle rust y≈830–1010 glaze rust_deep a≈0.3; soften band edges.
- Upper-leg rust strips: thin rust_deep a≈0.3 strips on the rear edge of
  each upper leg above the sock cuts (esp. the near hind leg's outer edge
  where it abuts the brush — the stage-I deferred paint decision).

### 3. `004_creams` (LAYER = "coat") — bone bib, not paper
- One pale family: `face_cream` + `muzzle_white` + `chin_cheek` + `bib` +
  `chest` — cream_bone in 2–3 thin glazes (a≈0.30/0.25/0.20) so it builds
  body and reads BONE (distinct from paper), never sticker-white.
- Form: faint shadow_warm glazes a≈0.15–0.2 under the jaw/cheek and at the
  bib's lower points so the creams sit ON the body (integration, not paste).
- The creams must NOT bleed past their masks (paper-merge defect) and must
  connect visually mouth→chest as one mass.

### 4. `005_socks` (LAYER = "socks") — darks and tips
- Stockings: `sock_ff/fn/hf/hn` glaze near_black a≈0.7, per-leg ramp
  slightly deeper toward the paw (SOCK_Y cuts are in the masks).
- Paw cores: `paw_ff/fn/hf/hn` glaze near_black a≈0.85.
- Ears: inner cup (derive: inner ellipse ~50–60% of each ear mask's size,
  centroid shifted toward the ear base; tune vs ref_head.jpg) glaze
  near_black a≈0.7; ear back/outer edges thin near_black a≈0.5; pale front
  rim stays (leave the coat/cream showing). Far ear reads as a dark blade.
- Tail tip: `tail_tip` glaze near_black a≈0.85 — the thin light gap between
  tip and the near hind stocking is pre-built; VERIFY it survived (dark-
  on-dark merge is the pair's #2 difficulty item).
- Eye and nose stay UNPAINTED (stage III face work).

## Mechanics (paid-for traps)

- Batch files: module-level `LAYER` string + `commands(ctx)`; injected
  names: cv, ctx, api, new_canvas, catmull, poly_mask, ellipse_mask,
  thick_path_poly, noise, wobble, glaze, gouache, screen, hatch, X, Y,
  PAPER_HF. Import kerros.api / kerros.geometry / geometry / numpy / math
  only.
- `glaze` takes an explicit literal int seed (warns otherwise);
  gouache/screen REQUIRE literal seed= (audit ERROR). Your seed blocks:
  002→401–408, 003→411–424, 004→431–436, 005→441–449. Seeds are literal
  integers.
- `paint batch new <slug>` REFUSES duplicate slugs. Accept requires the
  filename index to match next_batch.
- Redo loop: `paint undo 1 --project projects/fox3` MOVES the batch file to
  `batches/_undone/` — `mv` it back before re-accept. Accept does NOT move
  batch files.
- Run paint with FULL output visible — never `>/dev/null 2>&1` a
  state-changing chain.
- mkdir `projects/fox3/stages/` before any imwrite (silent failure else);
  np.maximum (not `|`) for float-mask unions.
- Whole-view snippet (after each accept, for your own judgment):
  ```python
  import numpy as np, cv2, os
  os.makedirs("projects/fox3/stages", exist_ok=True)
  ck = np.load("projects/fox3/checkpoints/<NNN>.npy")
  img = (np.clip(ck,0,1)*255+0.5).astype(np.uint8)
  cv2.imwrite("projects/fox3/stages/<NNN>.png", cv2.cvtColor(img, cv2.COLOR_RGB2BGR))
  ```
  Look at it whole, plus closeups of your regions at native res. If an
  image read comes back truncated, re-read — a truncated read is not a look.

## The loop (per batch, in order)

Look at the reference crop(s) for the region FIRST, then write the batch:
`paint audit` → `paint accept` → read the printed review PNGs + your
regenerated whole view → self-judge against the crop + taste target:
backdrop = value plan reads at thumbnail, shadow touches paws; coat = warm
red-orange body with deliberate soft zoning, no discs; creams = bone not
paper, one connected mass; socks = four stockings + cups + tip, light gap
intact. Structurally wrong → undo 1, mv back, fix, re-accept. Max ONE redo
per batch — over the cap, STOP and report. After 005:
`paint verify` (must print OK), STOP.

## Do NOT

No geometry.py edits (all masks exist; if one is genuinely insufficient,
STOP and report it in QUESTIONS). No new ink/pencil/hatch. No git. No other
projects. No manifest hand-edits. No paint outside projects/fox3.

## Report (final message, first line STATUS)

STATUS: done | questions | blocked. Per batch: element inventory (one line)
/ what your looks showed / redo or not. Review image paths (absolute) +
verify result. QUESTIONS / ASSUMPTIONS at the end, verbatim receipts.
