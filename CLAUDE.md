# CLAUDE.md — the loop protocol at the canvas

Kerros is an incremental painting loop. You write small batch files, the
runner replays them deterministically, and review images tell you what
actually changed. Work the loop; do not rewrite the painting.

## 1. The ritual

1. `paint batch new <slug>` — copies `templates/batch_template.py` to
   `batches/NNN_<slug>.py` (NNN = the log's next position) and pre-fills
   `LAYER` from the manifest cursor.
2. Write `def commands(ctx):` — one region, one intent, typically 3–20 engine
   calls, **explicit seeds** on every stochastic call.
3. `paint accept batches/NNN_<slug>.py` — audit, execute at full pigment,
   checkpoint, append the manifest, auto-generate review images.
4. **READ the 2–3 review PNGs it prints** (before / after / marks). Compare
   shapes; do not proceed on vibes.
5. Decide: continue (next batch), undo, or toggle/ghost a layer and look
   again.

`paint status` shows the log, layers, view state and the last review round.
`paint log` lists accepted batches with their notes.

## 2. Never rewrite accepted batches

An accepted batch file is immutable history. Fix forward: add a new batch on
top, or `paint undo N` to return to an earlier state (the files move to
`batches/_undone/`; drafts are untouched). The only edit allowed is renaming
or retitling before the first accept.

## 3. Stage order (a convention, not a mechanical rule)

construction → pencil outline (ghosted ~0.2 under washes) → wide washes →
body → coloured pencil → ink → light last. Log order IS the stacking: the
canvas is flat and batches replay in the order accepted, so stage discipline
is how you keep the physics believable. Layer `layers` order in the manifest
is documentation only.

## 4. Look before you paint

The kettu author's postmortem (their blog post accompanying the repo,
paraphrased): the biggest mistake was painting version after version without
comparing against the reference — so check images on every run. Upstream's
in-repo lesson: **"light must not cover the paint surface"**
(`den/pesa.html:322`).

## 5. White is paper; light never covers paint

Glazes multiply and darken; you cannot paint light back ONTO paint. Reserve
white paper, and put light in via `screen` (or a thin gouache highlight) as
the last stage. Pigment loads stay ≤ 1.0 (the engine's glaze density clips at
1.6, and the protocol avoids it).

## 6. Undo beats re-roll

The medium cannot erase. `paint undo` is cheap and honest; re-rolling the
whole painting because one batch went wrong is the wrong instinct. Undo drops
the tail, restores the previous checkpoint, and re-renders.

## 7. Canvas-reading batches are a last resort

No engine command reads the canvas. A batch may do so only by calling
`ctx.canvas_reading()` as its first statement, using `ctx.canvas` (or the
injected `cv`) for content decisions, and documenting why. Such a batch is
honestly order-dependent: ghosting/toggling an earlier layer changes where
its marks land. The audit rejects canvas-reading style code without the
marker; the manifest records `reads_canvas: true`.

## 8. Layer hygiene

- One layer per batch (soft rule); name layers after media/stages:
  `underdrawing`, `sky`, `ground`, `body`, `ink`, `light`.
- Revisit any layer by tag; log order is the stacking, so expect a one-line
  revisit NOTE from `accept` — purely informational.
- Ghost the pencil instead of erasing it: `paint layer toggle <name>
  --ghost 0.2` commits view state and re-renders.
- Review always shows accepted truth (from checkpoints), never a ghosted
  view. `render.png` is where views live.

## Mechanics you must respect

- Batch imports: `kerros.api` (any form), `kerros.geometry`, project-local
  `geometry`, `math`, `numpy`. Nothing else — the audit rejects the rest.
- `LAYER = "<name>"` is a module-level string literal in every batch.
- Use `ctx.log("...")` for notes (they land in `review/NNN_notes.txt`);
  `print()` only warns and is discouraged.
- Paint through `cv`, the injected canvas handle. `ctx.canvas` access without
  the marker is treated as reading.
- Within one batch, ink-under-gouache requires `ctx.apply_ink(ink, ...)`
  before the gouache call; otherwise let the runner auto-composite at batch
  end. Never apply the same instance or pencil key twice.
- `ctx.set_reach(F)`, `set_ink_reach`, `set_vignette`, `set_rim` are scoped to
  the current batch (the runner snapshots/restores engine globals).
- Reach fields are DISTANCE FIELDS IN PIXELS (`kerros.geometry.distance_field(mask)`),
  not 0..1 masks; a mask passed as reach makes washes silently paint ~nothing
  (the api warns).
- Seeds: `gouache`/`screen` REQUIRE `seed=`; `glaze`/`hatch` should carry one;
  `ink.line` is exempt (each batch has a fresh instance).

## 9. Pitfalls (each cost a failed batch, an undo, or a rebuild)

Engine-call mechanics:

- Float masks combine with **`np.maximum`**, never `|` (floats: TypeError).
- `api.thick_path_poly` returns polygon **points**, not a mask — rasterize
  with `api.poly_mask(...)` first.
- `hatch(density=…)` is a **per-pixel array field or `None`**; a scalar
  float crashes inside the engine (`'float' object is not subscriptable`).
- Seeds are **literal integer literals**. Never `hash()` or any
  process-randomized value — replay draws different wobble and `paint
  verify` fails the whole log (cost: one full rebuild, fox drifts
  2026-11-23).
- Read the actual signature in `kerros/api.py` before any call you have not
  used this session; the engine's parameter semantics are not guessable
  from names alone.

Session mechanics:

- `paint batch new <slug>` **overwrites** `batches/NNN_<slug>.py` if it
  exists — never re-run it over a draft you are editing.
- Batch exec failures print ONE line (traceback suppressed;
  `KERROS_DEBUG=1` does not reach `BatchError`). Reproduce by exec'ing the
  batch under `runpy` with a real `Ctx` and the injected globals
  (`api`, `np`, `ctx`), then calling `commands(ctx)`.
- The project-local geometry module must be named **`geometry.py`** (audit
  allowlist: `kerros.api`, `kerros.geometry`, project `geometry`, `math`,
  `numpy`). Entries referenced by accepted batches are **frozen** — add new
  entries, never move/blur/re-position used ones.
- Review images are full-canvas PNGs (~1–3 MB each, base64 in every
  request). Read a few per turn and **end the turn after big image reads**;
  provider failures mid-painting (413 "Request Entity Too Large", or a
  sudden "content-filter" at the day's largest payload) are almost always
  request-size overflow, not censorship. Smaller review crops shrink the
  risk at the source.
