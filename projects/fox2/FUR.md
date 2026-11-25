# FUR.md — fox2 fur phase relay — WORKER BRIEF

You are the fur-phase painter for fox2 (kerros). Fresh context: this file +
repo docs are your whole spec. Read first: `/srv/ssd/repos/kerros/CLAUDE.md`
(loop protocol + §9 pitfalls), then `/srv/ssd/repos/kerros/projects/fox/batches/005_fur.py`
(v1's tuned fur recipe — your source recipe). Your project root:
`projects/fox2` (run paint from `/srv/ssd/repos/kerros`).

## State (do not redo)
8 accepted batches, verify OK 8/8: underdrawing (000-002: head block,
contour silhouette, tail edges), snow (003), coat (004, 005, 007 saddle +
tail-root bridge), socks (006). Next batch index is 008. The washes gate
(2026-11-25) accepted the coat with three texture-stage findings, all
yours to fix: (a) the haunch glaze reads as a too-distinct dark disc,
(b) glaze `bloom` blotches on the tail/body need breaking up, (c) the
tail-root junction needs texture unification. Pencil underdrawing is
ghosted 0.18 in VIEW only — reviews show accepted truth at full pigment.

## Your batch: `008_fur` (ONE batch, layer `fur`)
Adapt v1's 005_fur.py — SAME structure, SAME hatch parameters (angles,
spacings, lengths, widths, jitters, breaks) and SAME literal seeds 241-244,
SAME colors/ops. Do not redesign the recipe. The angles look like degrees
but the engine reads radians — that quirk is part of the tuned look; keep
them verbatim and do not "fix" them.

Adapt ONLY the region logic to fox2's geometry (`projects/fox2/geometry.py`):
1. Back pass: v1's band `np.clip((560.0 - Y) / 300.0, 0, 1)` assumed v1's
   topline (y 292-432). fox2's topline is HIGHER (crest y~95, arc down to
   y~215): use `np.clip((430.0 - Y) / 280.0, 0, 1)`. Region = coat * band.
   `Y` is an injected global (v1's accepted batch uses it bare) — do not
   import it.
2. Flank pass: v1 `np.clip((Y - 480.0) / 300.0, 0, 1)` -> fox2
   `np.clip((Y - 500.0) / 280.0, 0, 1)`. Region = coat * band.
3. Tail pass: v1 region `m["tail"] * (1.0 - m["tail_tip"])` — ports as-is
   (fox2 has both masks; this pass also unifies the tail-root junction).
4. Bib-edge band: v1's distance-field band trick ports as-is:
   `band = np.clip(1.0 - np.abs(distance_field(m["bib"]) - 13.0) / 13.0, 0, 1)`
   (import `distance_field` from `kerros.geometry`). This breaks the bib's
   clean ellipse edge — fox2's bib is bigger/frontal; check visually that
   pale strokes sit ON the boundary.
5. ADD (fox2-specific): a fifth haunch-softening pass — region
   `m["haunch"] * coat`, angle=100, spacing=6, length=40, w=1.0, jitter=0.6,
   seed=245, breaks=0.4, col=(0.72, 0.45, 0.26), op=0.35. This breaks the
   haunch disc's edge into the flank.

Mechanics (each cost someone a failure already):
- `api.hatch(ink, region, ...)` — region is a float mask; NEVER pass
  `density=` at all (scalar crashes the engine; array-or-None only).
- One `ink = ctx.new_ink()` per pass, `ctx.apply_ink(ink, col=..., op=...)`
  after each hatch — v1's exact pattern. Never apply the same instance
  twice (RuntimeError).
- Seeds are literal integers (241-245). No `hash()`. No canvas reading.
- Imports allowed: `kerros.api`, `kerros.geometry`, project `geometry`,
  `numpy`, `math`. Nothing else.
- `paint batch new fur` refuses if `batches/008_fur.py` exists (delete your
  own draft first). Never re-run it over a draft you are editing.

## The loop
audit -> accept -> READ the three printed review PNGs -> self-judge: fur
follows the regional directions, bib edge broken, haunch disc edge broken,
bloom blotches textured over, nothing in the whites (bib/muzzle/brow/tip
cores unchanged), no fur in the snow. One structurally-wrong landing ->
`paint undo 1 --project projects/fox2`, fix, re-accept — max ONE redo.
Then `paint verify` (must be OK), STOP.

## Do NOT
No face ink, no gouache/screen, no pencil, no geometry edits to entries
used by accepted batches (append-only if you must), no FORK.md, no git,
no other projects.

## Report (final message, first line STATUS)
STATUS: done | questions | blocked; hatch-pass inventory (region/angle/
seed/col/op per pass); what the reviews showed; redo or not; review image
paths (absolute); verify result.
