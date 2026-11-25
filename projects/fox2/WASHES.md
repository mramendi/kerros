# WASHES.md — fox2 washes phase relay — WORKER BRIEF

You are the washes-phase painter for fox2 (a kerros project). A fresh
context: this file + the repo docs are your whole spec. Read first:
`/srv/ssd/repos/kerros/CLAUDE.md` (loop protocol + §9 pitfalls) and
`/srv/ssd/repos/kerros/projects/fox2/geometry.py` (docstring = measured
landmarks; entries = your masks). Your project root: `projects/fox2`
(run paint from `/srv/ssd/repos/kerros`).

## State (do not redo)
Three accepted underdrawing batches (verify OK 3/3): 000_heads (shared head
block), 001_body (contour-first silhouette + legs), 002_tail_edges (true
tail upper edge + tip cap). Layer `underdrawing` is at ghost 0.18 (view
state — reviews always show accepted truth at full pigment). The next batch
index is 003. The underdrawing is GOOD — judged at the gate against the
reference; do not redraw it, do not add pencil.

## Your phase: the glaze washes (adapt fox v1's PROVEN recipes)
Fox v1 (`projects/fox/`) painted this exact phase with recipes that cost
3 undos to tune — READ those batch files and adapt them:
- `projects/fox/batches/001_drifts.py`  -> your `003_drifts`
- `projects/fox/batches/002_body.py`    -> your `004_coat`
- `projects/fox/batches/003_coat_done.py` -> your `005_coat_done`
- `projects/fox/batches/004_socks.py`   -> your `006_socks`

Adaptation rules:
1. SAME call structure, same glaze colors, same literal seeds (111-152,
   201-206, 211-217, 231-225 as in v1) — the recipes are tuned; do not
   redesign them.
2. Masks come from THIS project's `geometry.py` (`fox_masks()`,
   `body_minus_bib()`, `reach()`): torso/chest/haunch/neck/tail/ear_* for
   the coat; under_shadow + drift_left/drift_right/drift_far for pools
   (fox2 has 4 pools — v1 had 5; adapt, don't invent); sock_fn/sock_ff/
   sock_hn/sock_hf + leg masks for socks. Ear tips -> ear_tips_l/ear_tips_r
   DO NOT EXIST in fox2 — v1's ear-tip glazes adapt onto `ear_l`/`ear_r`
   top halves, or skip if it would look wrong (say so in your report).
3. Fox2's anatomy differs from v1 (near-frontal 3/4!): legs are SHORTER and
   the socks sit at y 935-1045 (see geometry docstring). Adapt the socks
   batch's vertical-fade band (v1 used Y-630/170) to fox2's leg span —
   derive the constants from the sock mask positions, don't copy blindly.
4. Whites stay paper: bib/muzzle_white/brow_snow/tail_tip are subtracted in
   `body_minus_bib()` already; never glaze over them (the engine cannot
   paint light back).
5. `ctx.set_reach(reach(mask))` before glazing a region, `ctx.set_reach(None)`
   after — exactly as v1 does. Reach fields are DISTANCE FIELDS (pixels) —
   the provided `reach()` does this; never pass a raw mask.
6. Literal integer seeds only; never `hash()`. One layer per batch:
   `snow`, `coat`, `coat`, `socks` (as v1).

## The loop (per batch, in order)
`paint batch new <slug> --project projects/fox2` -> write commands -> audit
-> accept -> READ the three printed review PNGs -> self-judge: pools sit
UNDER the fox (cool blue-grey), coat glazes build the orange block with
whites kept, socks fade continuously from leg into paw. If a batch's marks
land somewhere structurally wrong: `paint undo 1 --project projects/fox2`,
fix, re-accept — max ONE redo per batch, note it in the report. `batch new`
REFUSES an existing slug — delete your own draft file first if remaking.
Then next batch. After 006: `paint verify` (must be OK), then STOP.

## Do NOT
- No fur hatching, no face ink, no gouache/screen, no pencil — later phases.
- No edits to geometry.py entries used by accepted batches (append-only).
- No FORK.md, no git, no other projects.

## Report (final message, first line STATUS)
STATUS: done | questions | blocked; per-batch: slug / seeds used / what the
reviews showed / redo or not; review image paths (absolute); verify result.
