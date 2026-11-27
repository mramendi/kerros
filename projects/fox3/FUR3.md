# FUR3.md — fox3 stage-III relay C: back-rim light-catch — WORKER BRIEF

You are the stage-III detail painter for fox3 (kerros), relay C. Fresh
context: this file + `/srv/ssd/repos/kerros/CLAUDE.md` (loop protocol +
§9 pitfalls) are your whole spec. Run paint from `/srv/ssd/repos/kerros`
with `/srv/ssd/repos/kerros/.venv/bin/paint --project projects/fox3 ...`.
Before-pictures (read ONE image per message):
`/srv/ssd/tmp/opencode/fox3-stage3/g11_back_canv.png` (current back zone,
native) and `/srv/ssd/tmp/opencode/fox3-stage3/g11_back_ref.png` (the
reference's own back zone).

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

12 accepted batches (000–011), verify OK 12/12. Layers:
underdrawing/ground/coat/socks/fur. Next batch index **012**. Canvas
2400×1350. Accept review crops are region-scoped and numbered by review
ROUND — regenerate your own whole views (snippet at the bottom).

## What this batch is

The reference shows a pale warm RIM along the fox's back topline — light
catching the top edge of the coat: narrow, brightest over the rump/hip,
narrowing forward, gone under the neck. The canvas has the pale rump wedge
but no rim running forward from it. This batch adds that rim as ONE screen
(lightening) pass riding the gate-approved back-band region of accepted
batch 008 (read `projects/fox3/batches/008_fur.py` for the exact region
pattern — you lighten where 008 darkened).

## The batch: `012_backrim` (LAYER = "fur", ONE screen pass)

Region (one expression; `X`, `Y` injected grids — use bare; masks via
`from geometry import body_coat, fox_masks`; `np.maximum` for unions,
`* (1.0 - m)` for cuts):

```
body_coat()
* (1.0 - m["head"])
* (1.0 - np.maximum(m["ear_near"], m["ear_far"]))
* (1.0 - np.maximum(np.maximum(m["bib"], m["face_cream"]), m["muzzle_white"]))
* np.clip((850.0 - Y) / 230.0, 0.0, 1.0)     # 008's back band (strongest y < 735)
* np.clip((770.0 - Y) / 140.0, 0.0, 1.0)     # narrow topline strip (strongest y < 630)
* np.clip((1050.0 - X) / 250.0, 0.0, 1.0)    # brightest toward rump/hip, gone by x=1050
```

Pass: `screen` (NOT glaze, NOT gouache) — col = warm pale cream
`(0.86, 0.78, 0.64)`, op = 0.32, seed = 541 (literal integer; screen
REQUIRES literal `seed=`).

Self-judge at native res: a pale rim hugs the back topline; brightest over
rump/hip; fades out before the neck/shoulder; the rump stays the palest
body zone (MEM-038: appearance governs — if the rim over-pales the rump,
that is CORRECT here, the reference does exactly that); silhouette edge
clean (no light leaks outside the coat); head/ears/creams/tail/socks/belly
unchanged. At whole-view scale the rim must be QUIET — a value bridge, not
a stripe.

## Mechanics (paid-for traps — each cost someone a failure)

- Batch file: module-level `LAYER` string + `commands(ctx)`. Imports:
  `kerros.api`, `kerros.geometry`, project `geometry`, `numpy`, `math` —
  nothing else (no cv2).
- `paint batch new backrim` — slug WITHOUT index prefix (the runner adds
  it; `batch new 012_backrim` would produce `012_012_backrim.py`).
  REFUSES duplicate slugs; never re-run over a draft you are editing.
- Redo loop: `paint undo 1 --project projects/fox3` MOVES the batch file
  to `batches/_undone/` — `mv` it back before re-accept. Accept does NOT
  move batch files. Max ONE redo — over the cap, STOP and report.
- Run paint with FULL output visible — never `>/dev/null 2>&1` a
  state-changing chain.
- Whole-view snippet (after accept; stages/ exists):
  ```python
  import numpy as np, cv2
  ck = np.load("projects/fox3/checkpoints/012.npy")
  img = (np.clip(ck,0,1)*255+0.5).astype(np.uint8)
  cv2.imwrite("projects/fox3/stages/012.png",
              cv2.cvtColor(img, cv2.COLOR_RGB2BGR))   # RGB->BGR, ALWAYS (MEM-039)
  ```
  Plus native closeups of the back zone. A truncated image read is NOT a
  look (re-read); if image display fails, STOP and report.

## The loop (in order)

Before-pictures FIRST, then: `paint audit` → `paint accept` → READ printed
review PNGs + your whole view + native closeups → self-judge per the
criteria above. Structurally wrong → undo 1, mv back, fix, re-accept.
Then `paint verify` (must print OK), STOP.

## Do NOT

No pencil, no ink lines, no glaze/gouache (this batch is screen-only), no
hatching. No geometry.py edits (if a mask is genuinely insufficient, STOP
and report in QUESTIONS). No touching: head, ears, creams, tail, socks,
belly, background. No git. No manifest hand-edits. No paint outside
projects/fox3.

## Report (final message, first line STATUS)

STATUS: done | questions | blocked. Pass inventory (region/col/op/seed);
what your looks showed; redo or not; review image paths (absolute) + verify
result. QUESTIONS / ASSUMPTIONS at the end, verbatim receipts.
