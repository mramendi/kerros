# PILOT.md — fox2 underdrawing fork farm — WORKER BRIEF (read fully, then work)

You are a worker hand painting ONE underdrawing-construction batch in your
own kerros fork project. You cannot see the orchestrator's conversation;
this file + your dispatch prompt are your complete spec. Kerros mechanics
live in `/srv/ssd/repos/kerros/CLAUDE.md` (loop protocol + pitfalls §9) and
`/srv/ssd/repos/kerros/README.md` §"agent guide" — read both before writing
code. Your project root is given in the dispatch prompt (one of
`projects/fox2-a`, `projects/fox2-b`, `projects/fox2-c` — paths relative to
`/srv/ssd/repos/kerros`, CLI `.venv/bin/paint`, run everything from the repo
root).

## What already exists (do not redo)
- The project has ONE accepted batch: `000_heads` (layer `underdrawing`) —
  the shared head block (skull outline, cheek, ear triangles, eye/nose
  guides). It is identical in all forks. Do NOT stroke any head/ear/eye/nose
  path again.
- `geometry.py` (project-local) is FROZEN where it matters: entries
  referenced by the accepted batch must never move. You may APPEND new
  entries (points lists) if your variant needs them — appended entries only,
  never edit existing ones.

## Reference facts (measured 2026-11-25; full landmark table in the
geometry.py docstring — it is your ground truth)
- Pose: NEAR-FRONTAL 3/4 portrait. Head huge (~1/3 frame), nearly frontal;
  body angled away to the LEFT; chest/front legs under the head; haunch
  mass far left; hind paws placed FORWARD under the belly, not behind.
- Back: ONE arc, apex = shoulder crest (canvas ~1230,95). No second high
  point, no dip. Tail root leaves the arc's LEFT SLOPE at ~(1027,177).
- Tail: S-curve down-left, thick base (~215 px) tapering to ~130, tip ends
  low (~(426,1060), the lowest fox point). Top edge = `tail_top`, bottom
  edge = `tail_bottom` (stops short of the tip).
- Belly: slight sag (~y 905) between hind leg and chest.
- Four legs, tops INSIDE body masses, paws at measured socks: front-near
  (1813,1010), front-far (1987,945) — far paw HIGHER in snow; hind-near
  (1651,1045); hind-far (1143,970) — highest.
- Optional visual aid (max ONE image read): `/srv/ssd/tmp/opencode/fox2-ref/landmark_check.png`
  (reference photo scaled to canvas with red landmark dots + candidate
  gesture paths). Reference photo itself: `projects/fox2/reference/` (do not
  read the 6.8 MB original; gitignored, stays local, CC BY-SA 4.0).

## Your batch
- Create it with: `.venv/bin/paint batch new body --project <your root>`
  → `batches/001_body.py` (prefills LAYER="underdrawing" from the cursor).
  If the file already exists the command REFUSES — never re-run it over a
  draft you are editing.
- `LAYER = "underdrawing"` (keep the prefill). One region, one intent:
  the BODY CONSTRUCTION. 6–20 `pen.stroke(...)` calls, no washes, no ink,
  no gouache. Pencil only (`ctx.new_pencil()`), zero seeds needed —
  `Pencil.stroke` has no randomness (do not put seed args anywhere; never
  use `hash()`).
- Stroke grammar: `pen.stroke(key, pts, w=1.0)` where `pts` is a list of
  (x, y) canvas points from `geometry.ink_paths()` (or your appended
  entries). `w` is canvas px. Keys are named pencil sub-layers; give each
  stroke its own key (= the ink_paths entry name).
- Straight vs smooth: stroke() draws straight segments between points.
  For a smooth curve pass it `api.catmull(pts, closed=False, n=14)` —
  allowed import. (closed=True only for closed rings.)
- Audit allowlist (static, runs at accept): imports may be only `kerros.api`,
  `kerros.geometry`, project-local `geometry`, `numpy`, `math`. Module
  docstring first line starts with the slug. `LAYER` a single string literal.
  `print()` only warns (use `ctx.log`). `ctx.canvas` access = audit ERROR
  (don't touch the canvas; there is nothing to read — fresh pencil work).
- Mechanics traps (from CLAUDE.md §9 + code-verified corrections): masks
  combine with `np.maximum` never `|`; `thick_path_poly` returns points not
  masks; `hatch(density=...)` is array-or-None (you shouldn't need hatch at
  all). You do NOT need: washes, reach fields, canvas reading, fork tools.

## The look-decide loop (your judgment, in your context)
1. Write the batch (your variant's spec is in the dispatch prompt).
2. `.venv/bin/paint audit <file>` — fix ERRORs.
3. `.venv/bin/paint accept <file>` — READ the three printed review PNGs
   (`review/001_before/after/marks.png`; `marks` overlays what the batch
   added). If your model cannot render images, say so in your report
   instead of pretending.
4. Self-judge construction against the reference facts above. If you find
   a real construction defect (line in the wrong place): `paint undo 1
   --project <root>`, fix coordinates (append NEW geometry entries or fix
   your OWN batch), re-accept. Max ONE such redo cycle.
5. `.venv/bin/paint verify --project <root>` — must be OK.
6. Do NOT write FORK.md verdicts, do NOT touch other projects, do NOT
   create more batches, do NOT git-commit.

## Report back (final message, first line STATUS)
- STATUS: done | questions | blocked
- The three review image paths (absolute).
- Stroke inventory: key / w / straight-or-catmull, one line each.
- Self-assessment: what the marks show, any defect you caught + the redo.
- QUESTIONS/ASSUMPTIONS if any.
Do not paste file bodies; the orchestrator reads review images itself at
the gate.
