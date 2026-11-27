# Kerros — an incremental, layered painting loop for agents

**Version:** 1.3 (v1.2 + the reach-field usability fix — `set_reach` warns on
0..1 masks, `kerros.geometry.distance_field()` ships and the demo uses it;
found by the primary's live ritual, probe-measured; see §15 CHANGELOG)
**Status:** SPEC, stabilized — ready for spec-only implementation. This
document is the complete source of truth. The implementer must build exactly
what is written here and ask (STRUCTURED OUTPUT, see §14) about anything it
cannot reconcile with the files.

**License:** MIT. Derivative of `akvarelli.py` from
[github.com/…/kettu-paintings] — see §13 (attribution + provenance requirements).

---

## 0. Summary

Kerros lets an AI agent paint like a human painter: in **batches of strokes, on
named layers, with review after each batch, and undo/toggle/ghost as first-class
operations** — instead of the kettu-paintings approach of rewriting the whole
painting script every iteration.

Three design decisions carry everything else:

1. **The log is the painting.** A painting = an append-only list of accepted
   batch files (`batches/NNN_slug.py`) + a manifest. The canvas is never stored
   as truth; it is **re-rendered deterministically from the log**. Undo = drop
   the last batch. Toggle/ghost = a flag on a layer, replayed.
2. **The engine is unmodified `akvarelli.py`.** The watercolor engine from
   kettu-paintings (transparent glazes, opaque gouache, supersampled ink,
   grainy pencil, paper physics). All agent-facing semantics (layers, ghosts,
   determinism) are imposed by a **runner** that drives the engine, never by
   editing the engine.
3. **Every command is state-explicit.** The engine has four order-dependence
   hazards (§2.2). The runner neutralizes each one mechanically, so that
   replaying the same log always yields a bit-identical canvas. This is the
   property that makes undo, toggling, and checkpointing honest.

Headless throughout: Python + numpy + OpenCV only. No browser, no JS, no daemon.

---

## 1. Repository layout

```
kerros/
├── SPEC.md                ← this file (normative)
├── README.md              ← quickstart for humans + agents (short)
├── LICENSE                ← MIT, with the attribution line from §13
├── CLAUDE.md              ← the loop protocol the agent follows at the canvas
├── pyproject.toml         ← project metadata; deps: numpy, opencv-python-headless
├── kerros/
│   ├── __init__.py        ← version, re-exports
│   ├── engine.py          ← vendored copy of akvarelli.py, UNMODIFIED (see §13)
│   ├── session.py         ← Session: log load/verify, replay, checkpoints
│   ├── api.py             ← Canvas API (§5): the ONLY API batch code may import
│   ├── review.py          ← crop/overlay check-image rendering (§8)
│   ├── cli.py             ← `paint` command-line tool (§7)
│   └── geometry.py        ← example geometry/mask helpers in hahmot.py style (§9)
├── templates/
│   └── batch_template.py  ← copy-paste start for new batch files (§6.4)
└── projects/
    └── demo_smoke/        ← the smoke-test painting (§12), kept as an example
```

Rules the layout enforces:

- `engine.py` is a **verbatim copy** of `kettu-paintings/storybook/akvarelli.py`
  at commit `a55b18b` (HEAD of the clone at spec time; full hash
  `a55b18b260bc6a7771d57e3f6739d0470360fada`), with ONLY the changes
  listed in §13.2 (if any prove necessary). Any other difference from upstream
  is a spec violation.
- Batch files may import ONLY: `kerros.api` (in any import form, e.g.
  `from kerros import api` or `from kerros.api import glaze`), `kerros.geometry`,
  a project-local `geometry.py` (§9), stdlib `math`, and `numpy`. They must NOT
  import `akvarelli`, `engine`, `session` internals, or `cv2`. The runner
  enforces this (§6.5, audit). This is the single canonical import rule — §6.2,
  §6.3 and §6.5 all state subsets of it, and this paragraph wins on any
  apparent conflict.

---

## 2. The engine substrate — facts the design is built on

Verified verbatim from `akvarelli.py` (HEAD `a55b18b`, 2 commits, 22 Nov 2026;
re-verified against runtime probes of the actual engine). The implementer MUST
verify these against the vendored copy; if any fact below is not true of
`engine.py`, stop and report (STRUCTURED OUTPUT) — the spec's correctness
depends on them.

### 2.1 Commands and their compositing algebra

Canvas `cv` is a float32 `(H, W, 3)` array in 0..1, RGB. Paper: `new_canvas()`
fills `PAPER = (0.965, 0.935, 0.86)` modulated by paper grain fields
(`PAPER_HF`, `PAPER_MF`, fixed seeds 101–103, stable across processes).

| command | update | density/alpha depends on canvas? | commutes with |
|---|---|---|---|
| `glaze(cv, m, col, a, …, seed)` | `cv ← cv·(1 − D·(1−col))` | No — D from mask, seed, reach fields, paper, optional `light` arg | other glazes, pencil-multiply |
| `gouache(cv, m, col, op, seed=None)` | `cv ← cv(1−a) + col·a` | No — `a = clip(m·op)` | nothing (opaque lerp) |
| `screen(cv, m, col, op, seed=None)` | `cv ← cv + a·col·(1−cv)` | No | **nothing** — nonlinear in cv (measured: glaze→screen vs screen→glaze max Δ 0.067; pencil→screen vs screen→pencil max Δ 0.071) |
| `Ink.apply(cv, col, op, mask)` | `cv ← cv(1−a) + col·a` | No — `a` from the Ink instance's supersampled stroke buffer | nothing |
| `Pencil.apply(cv, key, col, op, mode, grain)` | multiply or lerp | No — grain-gated by paper tooth | glazes, pencil-multiply |

*The glaze stack alone is an exact product in unsaturated regions:
`cv_final = paper · Π(1 − D_i(1−col_i))`. This is the only exact-commutation
fact in the engine; everything else is order-dependent (which is fine — log
order is the physical stacking, §4.4).

**Key property (stated precisely):** every alpha/density field is computed
from masks, seeds, and engine globals only — never from prior canvas state.
Given the density fields fixed, **every composite is linear in its alpha**:
for each command, `result(g) = g·result(1) + (1−g)·(canvas before)`.
Therefore a ghost factor g produces the exact linear blend between "the
command painted at full strength" and "the command not painted at all" —
with ONE exception: `glaze` clamps its density field at 1.6
(`np.clip(dens, 0, 1.6)`, `akvarelli.py:204`) before compositing, so a
scaled `a` no longer reproduces the full-strength density field wherever
the clip is active (measured: divergence up to 1.6 in saturated pixels at
`a=1.6`; agreement to float32 ε at `a=0.6`, D_max 1.52). Ghosting a glaze
whose `a ≤ 1.0` with g ≤ 1 never hits the clip; the protocol keeps pigment
loads ≤ 1.0, and §12 test 5 concedes the clip explicitly.

### 2.2 The four order-dependence hazards (all engine-side, all runner-neutralized)

1. **`Ink.rng` — instance RNG, `default_rng(5)`.** `Ink.line(pts, …, seed=None)`
   consumes the instance RNG for wobble/jitter/breaks/pressure. `hatch()`
   generates its own offsets from its explicit `seed` but calls `ink.line()`
   seedless → consumes `Ink.rng`. Inserting or reordering any ink stroke
   changes every later stroke's geometry.
   → **Runner rule R1 (§4.2): one fresh `Ink` instance per batch.**
2. **`akvarelli._reach(seed=None)` — hidden counter (`_count[0]`).**
   `gouache`/`screen` default `seed=None`; with `REACH` active they draw
   seeds `70001, 70002, …` in call order. Reordering changes their wet-edge
   noise. (`glaze` defaults `seed=0` — safe.)
   → **Runner rule R2 (§4.2): `gouache`/`screen` require an explicit `seed`
   through the Kerros API (no default).** Under R2 the counter branch
   (`_reach` called with `seed=None`) is unreachable through the API; the
   runner still snapshots `_count[0]` (dead but harmless — exactness cheap).
3. **Process-global fields:** `REACH`, `INK_REACH`, `VIGNETTE`, `DRY`, `SOFT`,
   `STREAK` — set by `set_reach`/`set_ink_reach`/`set_vignette` (and `DRY`/
   `SOFT`/`STREAK` lazily by `init_edges` from `set_reach`), no save/restore/
   reset API, shared across everything in a process. Additionally the module
   constants `RIM_K = 0.55`, `RIM_W = 4.5` (`akvarelli.py:134-135`): nothing
   in upstream ever assigns them — they are read-only constants — but they
   are plain module globals, so Kerros's `ctx.set_rim` assigns them directly
   (a Kerros addition; no engine edit needed).
   → **Runner rule R3 (§4.3): the runner snapshots ALL of them before each
   batch and restores them after; batch files set them ONLY through the
   Kerros API's scoped context (§5.2).**
4. **`Ink`/`Pencil` have no `clear()`.** Re-applying the same instance
   double-composites.
   → Same rule as R1: fresh instances per batch; the runner never reuses one;
   §5.1's applied-flag makes double application impossible rather than merely
   discouraged.

### 2.3 The canvas-reading exception

No engine function reads `cv` to decide its output. Exactly one place in the
upstream score does: `pesa_satu.py:749-757` derives an ink-reach mask by
diffing the canvas against a fresh `new_canvas()` (rel. channel deviation
> 0.05, morphological close with a 9×9 ellipse, keep connected components
> 4000 px, dilate 7, blur σ3) and `set_ink_reach`s it before `ink.apply`.
**In Kerros this pattern is allowed in exactly one form:** a batch that
(a) calls `ctx.canvas_reading()` as its first statement, (b) uses the canvas
content (§5.3 defines what counts), and (c) is documented to make its batch
order-dependent (a later ghost/toggle of an earlier color layer changes where
this batch's ink lands). The runner records `reads_canvas: true` in the
manifest batch entry. The demo project shows it once; the CLAUDE.md warns
against casual use.

### 2.4 Engine capabilities relevant to the layer workflow

- **Pencil is already a deferred multi-key layer:** `Pencil.stroke(key, pts, w)`
  accumulates on a 2× supersampled per-key buffer; `Pencil.apply(cv, key, col,
  op, mode='multiply', grain=0.15)` composites one key, alpha gated by
  `((PAPER_HF+1)/2 + grain)^1.5 · op` — graphite catching on paper highs.
  Plain pencil = this class with a neutral gray. Stroke character is plain
  (no jitter/taper/breaks — those live on `Ink.line`).
- **Ink has the line character:** `Ink.line(pts, w0, w1, jitter=0.8, taper=0.25,
  breaks=0.0, pressure=0.25, seed=None)` on a 3× supersampled buffer,
  `Ink.dot(x, y, r)`, `hatch(ink, region, angle, spacing, length, w, jitter,
  seed, density, breaks)` for stroke families.
- **`save(cv, path, q=93)`** writes JPG (RGB→BGR conversion inside).
- **No blur/smudge primitive exists.** Wetness/bloom are procedural fields.
  Kerros v1 does not add smudging.

---

## 3. The agent's unit of work: the batch

A **batch** is one reviewable unit of painting: a small Python file that
executes a handful of engine commands with explicit seeds. This preserves the
strength the kettu repo leaned on (the agent writes code — its native mode;
`hatch` turns one line into thousands of marks), while changing the discipline
from "rewrite everything" to "append, review, continue".

Scope guidance (normative for the CLAUDE.md protocol, enforced only softly by
the runner): a batch = one region-one-intent, typically 3–20 engine commands,
typically one layer. Batch 0 is the exception in spirit (masks/geometry) but
follows the same file format.

---

## 4. Session, manifest, determinism

### 4.1 On-disk layout of a project (painting)

```
projects/<name>/
├── manifest.json
├── batches/
│   ├── 000_foundation.py
│   ├── 001_sky_wash.py
│   ├── …                     ← NNN_slug.py, NNN = log position, zero-padded 3
│   └── _undone/              ← batches removed by `undo` (kept, out of the log)
├── checkpoints/
│   ├── 000.npy               ← canvas float32 (H,W,3) after batch 000 (np.save)
│   └── …
├── render.png                ← current VIEW (see below); for eyes
└── review/                   ← check images from §8, numbered by review round
```

- `render.png` is the current **view** of the painting (accepted state, or the
  last ghost/toggle view if one was rendered). The accepted-state canvases
  live exclusively in `checkpoints/*.npy`; **accept never reads or writes
  `render.png`** and there is no separate working-canvas file — checkpoints
  are the only canvas store. (`render.npy` was dropped in v1.2: redundant
  with checkpoints, and its "working canvas" role invited view/accepted-state
  confusion.)
- Canvas size is pinned to the engine's `W, H = 2400, 1350`
  (`akvarelli.py:11` — upstream README: "Changing the size does not rescale
  the picture"; `new_canvas()` takes no size argument). The manifest records
  it and the runner validates it; there is no user-facing size option.

`manifest.json` schema:

```json
{
  "version": 1,
  "name": "demo_smoke",
  "canvas": {"w": 2400, "h": 1350},
  "review_round": 2,
  "layers": [
    {"name": "underdrawing", "visible": true, "ghost": 1.0},
    {"name": "sky",          "visible": true, "ghost": 1.0}
  ],
  "batches": [
    {"file": "000_foundation.py", "layer": "underdrawing", "note": "masks + horizon",
     "reads_canvas": false, "bbox": [0, 400, 2400, 900],
     "accepted_at": "2026-11-23T12:00:00Z", "checkpoint": "checkpoints/000.npy"},
    {"file": "001_sky_wash.py",   "layer": "sky",          "note": "first wash, cold top",
     "reads_canvas": false, "bbox": [0, 430, 2400, 720],
     "accepted_at": "2026-11-23T12:05:00Z", "checkpoint": "checkpoints/001.npy"}
  ],
  "cursor": {"next_batch": 2, "layer": "sky"}
}
```

- `layers` is created on first mention (`layer new` or first batch tagged with
  a new layer name). The `layers` list order is display/documentation only
  (§4.4); **the canvas is flat — log order is the physical stacking.**
- `batches` is append-only in normal flow. `undo` truncates the tail (file
  semantics in §4.5). Per-batch fields: `reads_canvas` (§2.3/§5.3) and `bbox`
  (painted-region extent `[x0,y0,x1,y1]`, computed at accept per §8) are
  recorded by the runner, not authored.
- `review_round` is the monotonically increasing counter used to name review
  images (§8); incremented by every review generation (auto at accept, or
  manual `paint review`).
- `checkpoint` paths are informational; the runner validates presence.
- `cursor.layer` is initialized to `"underdrawing"` by `init` (the first layer
  is auto-created with the project), so `batch new` always has a layer.

### 4.2 Batch execution contract (determinism mechanics)

The runner has one exec routine, used by `accept` (one batch on top of the
latest checkpoint) and by replay paths (`render`, `review`, `verify` — the
whole log). `exec(batch)` is:

```
1. Load checkpoint (or new_canvas() for the first batch).
2. Snapshot engine globals: REACH, INK_REACH, VIGNETTE, DRY, SOFT, STREAK,
   RIM_K, RIM_W, _count[0]  — taken BEFORE the batch, restored AFTER (§4.3
   for the precise semantics and the partial-restore trap).
3. Pigment state for the run:
   - In ACCEPT (and any replay of an accepted log for checkpoints), the batch
     ALWAYS executes at full pigment: visible, ghost = 1.0 — REGARDLESS of
     the manifest's view state. The committed canvas is the full-pigment
     painting; visible/ghost are VIEW state and are consulted ONLY by
     `render`, `review` views, and toggle replays — never by accept, never
     baked into checkpoints. (v1.2 fix: applying view state during accept
     would make toggled/ghosted layers unreproducible by verify.)
   - In VIEW replay (render/review of a ghosted or hidden layer), read the
     manifest view state for THIS batch's layer: hidden → skip steps 4–6
     entirely; ghost g < 1 → the runner sets the api module's current-view
     ghost context (§5, "ghost context") to g for the command wrappers.
4. Provide the batch namespace via runpy: the runner injects the canvas
   handle `cv` (the float32 canvas object itself), the `ctx` object, the api
   command wrappers, and mask/geometry helpers, as init_globals.
5. Run the batch file: `m = runpy.run_path(path, init_globals=ns)`.
   runpy returns a NEW dict (the executed module namespace) — the injected
   `ns` is NOT mutated. The runner reads the results from the RETURN value:
   `layer = m["LAYER"]`, `commands = m["commands"]`, then calls
   `commands(ctx)` exactly once.
6. Ink/Pencil compositing: the runner composites each UNAPPLIED instance
   onto the canvas at batch end, in declaration order (§5.1 for the
   applied-marking rule and why). The view-ghost factor is applied at this
   composite step in view replays. An instance already applied mid-body is
   skipped here; applying the same instance (or pencil key) twice is a
   runtime error (§5.1), never a silent double-composite.
7. Restore engine globals from the snapshot (step 2), ALWAYS — including on
   exceptions (try/finally).
8. Save checkpoint `checkpoints/NNN.npy` (np.save of the float32 canvas;
   .npy, NOT .npz — np.save appends .npy to a .npz name and the file would
   never load under the documented path). Accept saves the checkpoint;
   view replays never do.
```

**R1: one `Ink`/`Pencil` per batch.** `ctx` exposes `new_ink()`/`new_pencil()`
constructors only — never the engine classes. Each batch's strokes live on
that batch's instances, composited in step 6. Consequence: ink stroke
randomness (`Ink.rng`) depends only on the strokes within one batch; the log
order of *batches* cannot shift any stroke's wobble. `hatch()` called on a
batch's own ink instance is safe (its offset-RNG is explicit; its
`ink.line` calls consume only that batch's instance RNG).

**R2: no seedless gouache/screen.** The Kerros API wrappers
`gouache(cv, m, col, op, seed)` and `screen(cv, m, col, op, seed)` make
`seed` a REQUIRED argument (TypeError if missing — the wrapper raises before
touching the engine). `glaze` and `hatch` keep their engine-default
`seed=0` but the wrapper warns (stderr) when called without an explicit
`seed=`; the protocol (CLAUDE.md) requires explicit seeds everywhere.
`ink.line(..., seed=None)` is EXEMPT from all seed checking: under R1 the
instance RNG is batch-local, so the upstream seedless idiom is deterministic.

### 4.3 Snapshot/restore of engine globals — precise semantics

**Timing: snapshot BEFORE the batch, restore AFTER (try/finally).** Every
batch starts from the same clean global state (whatever the process had
before the run — the runner also normalizes once at run start: all six
mutable fields to their fresh-import values), so no batch inherits another
batch's reach/vignette state (§5.2's scoping guarantee). Consequence: lazy
`init_edges()` (triggered inside a batch by `set_reach(F)` when `DRY is
None`) is re-paid by every batch that uses reach — measured 0.160 s at
2400×1350, and the re-initialized `DRY/SOFT/STREAK` are byte-identical
(fixed seed 500), so determinism is unaffected.

Mechanics: snapshot = keep the reference; restore = put the reference back
(`engine.X = saved_ref`). Assignments through the engine MODULE are what the
engine's own functions read (verified: externally assigned `REACH` is
honoured by `_reach`). Two traps, both spec'd away:

- **Attribute-style access only.** `from .engine import REACH` in any Kerros
  module would freeze the value at import time and break restore — wrappers
  and the session MUST touch `engine.REACH` (module attribute), never
  re-export the value.
- **Never restore partially.** `REACH` non-None with `DRY None` raises
  `TypeError` inside `_reach` (`akvarelli.py:174`, verified) — restore ALL
  six mutable fields together, always, from the same snapshot.

`_count[0]` snapshotted/restored as an int (inert under R2, §2.2 note).
`RIM_K`/`RIM_W` snapshot/restore as floats (`ctx.set_rim` writes them
directly — §2.2 hazard 3).

The Kerros API additionally provides scoped setters (§5.2) that the batch
uses instead of touching engine globals directly — batch files MUST NOT
import `engine` (§1, §6.5). The scoped setters write the same module
globals; the snapshot/restore in the runner brackets whatever a batch does
through them.

### 4.4 Layer semantics — visibility, ghost, z-order

- A layer is a name bound to a set of batches (by tag). The manifest's
  `layers` list declares `visible: bool` and `ghost: float` (0.0–1.0, default
  1.0) per layer.
- **Replay is the toggle mechanism.** Rendering with a layer hidden = replay
  the whole log, skipping every command of that layer's batches; with ghost
  g = replay with the layer's commands' alpha scaled by g (exact linear
  blend, §2.1). Cost: a full re-render. Measured on this box (buildability
  audit, runtime probes): the full upstream `pesa_satu.py` render takes
  **31–38 s**; a 4–6-batch demo log replays in the same order of magnitude
  (tens of seconds). Every toggle, ghost view, and verify pays this; it is
  the price of honesty, and it is still faster than a human repainting.
  Checkpoints exist only for the accepted history — a toggled state is
  deliberately NOT checkpointed (it is a view, not a painting state).
- **Ghost factor placement (engine facts → rules):**
  - `glaze`: scale `a` (the density argument) by g BEFORE the call. Lines
    195–203 of the engine are each multiplicative in `a` (wet edge, rim,
    bloom, granulation, light), so below the 1.6 density clip (line 204) the
    scaled call reproduces the full-strength field exactly (measured
    agreement to float32 ε). At the clip, ghosting diverges from
    full-strength (§2.1) — conceded, documented, and avoided by protocol
    (pigment `a ≤ 1.0`, ghost `g ≤ 1`).
  - `gouache`/`screen`/`Ink.apply`/`Pencil.apply`: scale `op` by g — exact
    for all (linear in alpha, §2.1).
- **Ghost/visible affect only that layer's commands.** Because every command's
  density is canvas-independent (§2.1), a hidden layer's absence does not
  perturb any other stroke's randomness — EXCEPT a batch with
  `reads_canvas: true` (§2.3), which is honestly order-dependent. This is
  the one documented asymmetry; the CLAUDE.md protocol says so in one line.
- Z-order: **log order is the physical stacking and the only truth.** The
  canvas is flat; batches replay in log order; engine composite math is
  order-dependent (§2.1), so stage discipline (washes before ink before
  light) is a CLAUDE.md convention, not a mechanical rule. The manifest's
  `layers` order is display/documentation only — it is NEVER consulted at
  composite time (a mechanical z-check could not reorder anything and would
  only false-positive on the legitimate revisit-an-earlier-layer workflow;
  council review, accepted 2026-11-23). The runner keeps one cheap, honest
  signal: at accept time, if a batch's layer name appeared earlier in the
  log, was followed by batches of other layers, and is now appearing again
  (a "revisit"), the accept output prints a one-line NOTE ("layer X revisited;
  log order is the stacking") — no error, no --force, purely informational.

### 4.5 Checkpoints

- After every accepted batch: `np.save` the canvas to `checkpoints/NNN.npy`
  (float32, ~38 MB for 2400×1350×3 — fine on a scratch disk).
- `undo [n]`: truncate the last n batches from the manifest, MOVE their batch
  files to `batches/_undone/` (recoverable, out of the log — never-accepted
  drafts are unrelated to undo and stay where they are), DELETE the orphaned
  checkpoints (regenerable from the log), restore the checkpoint of the new
  last batch (or `new_canvas()` fresh if the log empties), re-render.
- `paint verify` re-renders the WHOLE log from scratch in a temporary
  directory (fresh `new_canvas()`, existing checkpoints ignored — a corrupted
  checkpoint cannot launder itself through an incremental verify) and then
  compares every computed checkpoint against the stored one, **bit-exactly**
  (`np.array_equal`), reporting the first mismatching batch index. Never
  writes to the project (non-destructive). This is the determinism test
  (§12 item 1). With no stored checkpoints at all, verify replays the log,
  reports the clean replay, and exits 0 with a warning pointing at
  `paint rebuild` — the fresh-clone state.

---

## 5. The Kerros Canvas API (`kerros/api.py`) — the ONLY import a batch may use

Design: the API mirrors the engine 1:1 (same names, same parameters, same
semantics) so that every kettu idiom transfers directly, plus the Kerros
additions (explicit seeds, ghost transparency, ctx). The wrappers are thin;
the engine does the painting.

```python
# --- canvas & masks (engine-identical) ---------------------------------
new_canvas()                       # (in batches, use the injected cv instead)
catmull(points, closed=True, n=14) -> np.ndarray
poly_mask(pts, blur=0.0) -> np.ndarray
ellipse_mask(cx, cy, rx, ry, ang=0.0, blur=0.0) -> np.ndarray
thick_path_poly(center, w0, w1=None) -> np.ndarray
noise(scale, seed, octaves=1) -> np.ndarray
wobble(m, amp, scale, seed) -> np.ndarray
X, Y                               # coordinate meshgrids (engine's)
PAPER_HF                           # paper grain field (engine's)

# --- painting commands (seed policy per R2, §4.2) ----------------------
# gouache, screen: seed REQUIRED (TypeError if missing)
# glaze, hatch:    seed optional (engine default 0), wrapper WARNS if absent
glaze(cv, m, col, a=0.5, edge=0.6, edge_w=4.0, gran=0.35, bloom=0.25,
      bloom_scale=70, seed=0, wob=3.0, wob_scale=40, light=None, light_k=0.0)
gouache(cv, m, col, op=1.0, seed=…)           # seed REQUIRED (R2)
screen(cv, m, col, op=1.0, seed=…)            # seed REQUIRED (R2)
hatch(ink, region, angle, spacing, length=None, w=1.0, jitter=0.6,
      seed=0, density=None, breaks=0.4)

# --- stroke tools (constructed via ctx, engine-identical methods) ------
# ctx.new_ink() -> Ink-like: .line(pts, w0, w1, jitter, taper, breaks,
#                                  pressure, seed=None), .dot(x, y, r)
#   (ink.line's seed=None is exempt from seed checking — R1 makes the
#    instance RNG batch-local and deterministic)
# ctx.new_pencil() -> Pencil-like: .stroke(key, pts, w)
# Both composite via ctx.apply_* below (or auto-composite at batch end,
# in declaration order — §4.2 step 6).

# --- kerros additions --------------------------------------------------
class Ctx:                        # provided to every batch as `ctx`
    canvas          # the float32 canvas (mutated in place by commands);
                    # accessing ctx.canvas ANYWHERE in a batch requires the
                    # canvas-reading marker (§5.3) — the sanctioned handle
                    # for painting is the injected `cv` name
    project         # name, paths
    layer           # this batch's layer name
    batch_index     # this batch's log position
    log(msg)        # batch note → review/NNN_notes.txt (runner timestamps;
                    # replaces print, which the audit rejects)
    new_ink() / new_pencil()                  # fresh instances (R1)
    apply_ink(ink, col=…, op=…, mask=None)    # composite now (interleaved case)
    apply_pencil(pen, key, col, op, mode='multiply', grain=0.15)
    set_reach(F) / set_ink_reach(m) / set_vignette(v)   # scoped (R3)
    set_rim(k=0.55, w=4.5)                          # scoped RIM_K/RIM_W —
                    # NOTE: the only wrapper that assigns module globals
                    # directly (engine.RIM_K = k); upstream never sets them
    canvas_reading()                    # mark batch reads_canvas: true (§2.3)
```

Wrapper transparency rule: each wrapper validates its seed policy (§4.2 R2),
applies the current view-ghost factor (below), then calls the engine function
with the SAME positional/keyword signature as the engine. Wrapper signatures
mirror the engine exactly and are updated deliberately on upstream sync —
they do NOT take `**kw` (fixed signatures are what makes the seed check and
ghost injection possible).

**Ghost context (runner-owned state):** the api module holds a single
module-level `_view_ghost` value (default 1.0). The runner sets it before
executing each batch of a VIEW replay (§4.2 step 3) and resets it after;
wrappers read it at call time (`a_eff = a * _view_ghost` for glaze,
`op_eff = op * _view_ghost` for the others, and the same factor at the
ctx.apply_*/auto-composite step). This is the same class of state as the
engine globals and is bracketed the same way; it is deliberately NOT
thread-safe — the runner is single-threaded, by design.

**Pencil keys:** `Pencil.stroke(key, …)` names a sub-layer within one batch's
pencil instance (e.g. 'construction', 'contour'). Keys are batch-local;
cross-batch persistence is what the layer system itself is for.

### 5.1 Ink/Pencil composite timing — one application, marked

Upstream scores call `ink.apply(cv, …)`/`pen.apply(cv, key, …)` explicitly.
Kerros allows both: explicit `ctx.apply_*` calls inside the batch body, OR
auto-composite at batch end in declaration order (`new_ink()` order, and for
pencils: key-creation order) — **never both for the same instance.** The
rule: the ctx tracks an `applied` flag per instance (and per pencil key);
`ctx.apply_ink(ink, …)`/`ctx.apply_pencil(pen, key, …)` mark the instance
(or key) applied and composite immediately (this is the interleaved case:
gouache OVER ink within one batch — apply the ink, then paint the gouache).
At batch end, the runner auto-composites only unmarked instances; an
already-applied instance/key is skipped by design. **A second
`ctx.apply_*` call on the same instance is a RUNTIME error** (the ctx
raises; `accept` surfaces it as a failed accept, exit 2) — the engine has
no clear() (hazard #4), so double-application cannot be made harmless. The
audit additionally warns on the statically-visible pattern of two
`ctx.apply_*` calls on the same variable name (§6.5 check 7), but the
enforcement layer is the runtime, because static analysis of aliases is
unreliable. Review crops make any double-apply immediately visible anyway
(§8): the marks overlay would show double-darkened strokes.
Auto-composite is the recommended default for the CLAUDE.md protocol
(review-crop §8 then shows the batch's marks even if the author forgot to
apply); explicit apply exists only for the interleaved case. Document in
CLAUDE.md: within one batch, ink-under-gouache requires explicit
`ctx.apply_ink()` before the gouache call.

### 5.2 Reach fields — the scoped model

Upstream: `set_reach(F)` sets a process-global "current area" that all
subsequent washes obey. In Kerros this remains the idiom (it is how washes
end by themselves), but it is scoped: `ctx.set_reach(F)` affects only the
current batch (runner snapshot/restore §4.3 guarantees it). A batch that
paints two areas with different reach calls `ctx.set_reach` between them —
exactly the upstream habit, no new concept. `F=None` clears. Same for
`set_ink_reach`, `set_vignette`, `set_rim`.

**`F` is a DISTANCE FIELD IN PIXELS**, not a 0..1 region mask: upstream's
comment is "reach field F in pixels: F > 0 where the wash reaches", and the
engine derives its rim from `dR = F - uniform(-4,14) - 6*noise`. Passing the
region mask (the obvious wrong input) makes `dR` strongly negative, so the
wash silently paints ~nothing (probe-measured: max canvas delta 0.0048 with
the mask vs 0.2117 with a proper field). `ctx.set_reach` therefore emits a
warning when `F is not None and float(np.max(F)) <= 1.5` — never an error and
never an automatic conversion (explicit state); build the field with
`kerros.geometry.distance_field(mask)` (§9).

### 5.3 Canvas-reading batches — what counts, and the sanctioned handle

The runner injects `cv` (the canvas object) into every batch's namespace.
Passing `cv` as an argument to api/ctx commands is the normal act of
painting and requires nothing. **Canvas READING** — using pixel content to
decide output (§2.3) — is:

- `cv` appearing as an OPERAND in any expression that is not a direct
  call-argument: arithmetic (`1 - cv`, `cv / paper`), comparisons,
  `np.*` calls on it, slicing that reads content, indexing;
- `ctx.canvas` attribute access ANYWHERE (the sanctioned alias exists, so
  there is no reason to touch `ctx.canvas` — accessing it is treated as
  reading by default; the one sanctioned exception is the bare assignment
  `cv = ctx.canvas`, whitelisted for template compatibility).

Any of these requires `ctx.canvas_reading()` as the batch's first statement;
the audit rejects the batch otherwise (§6.5 check 4; v1 heuristic, AST-level,
exactly the two patterns above). The runner records `reads_canvas: true` in
the manifest entry. The heuristic is deliberately conservative — it may
demand the marker from a batch whose "reading" is incidental; the marker
costs one line and the CLAUDE.md explains the semantics.

---

## 6. Batch files

### 6.1 Format

```python
"""000_foundation — masks and horizon for the demo. Layer: underdrawing."""
# (docstring: batch slug + one-line intent; runner surfaces it in `paint log`)

LAYER = "underdrawing"      # REQUIRED: layer tag (string literal; §6.2)

def commands(ctx):
    from kerros import api
    # cv is INJECTED by the runner (the canvas handle) — no ctx.canvas needed
    # geometry: horizon + ground region (kept as named masks for later batches)
    F_SKY = api.poly_mask([(0, 640), (2400, 640), (2400, 500), (0, 500)])
    ctx.set_reach(F_SKY)
    api.glaze(cv, F_SKY, (0.78, 0.84, 0.93), a=0.6, seed=101)
    …
```

### 6.2 Required structure (runner-enforced)

- Module docstring present (first line = slug, rest = intent).
- `LAYER = "<name>"` at module level, a string literal. **The file's LAYER is
  the single source of truth for the batch's layer tag**: `accept` reads it
  from the executed module (§4.2 step 5) and writes it into the manifest
  entry. `batch new` pre-fills the template's LAYER from `cursor.layer` as a
  convenience (and `paint status` shows the cursor), but there is no separate
  cross-check — a "LAYER vs manifest" comparison would compare the file to
  itself (the manifest tag is created from the file at accept). The audit
  checks only presence + string-literal-ness.
- Exactly one `def commands(ctx)`. The runner calls it once with the batch's
  `ctx`. Everything else in the file is helper definitions.
- No imports outside the canonical allowlist (§1). No `print` (error at
  audit, §6.5) — use `ctx.log(msg)`, which the runner timestamps into
  `review/NNN_notes.txt`.
- Seeds: the protocol wants an explicit integer seed on every stochastic
  call; the wrapper-enforced minimum is R2 (gouache/screen REQUIRED,
  §4.2); the audit warns on seedless glaze/hatch calls and is SILENT on
  seedless `ink.line` (deterministic under R1 — the upstream idiom).

### 6.3 What batch code may NOT do

- Import `engine`/`akvarelli`/`session` internals/`cv2` (cv2 usage inside
  `kerros/geometry.py` is fine — it is runner code; batch files do geometry
  via `api` helpers or `kerros.geometry`).
- Touch engine globals directly (use `ctx.set_reach` etc.).
- Construct `Ink`/`Pencil` directly (use `ctx.new_ink()`/`ctx.new_pencil()`).
- Rely on execution order BETWEEN commands beyond the physical layering being
  painted (that's the point of the medium: glazes then gouache then ink then
  light is the recommended stage order — CLAUDE.md).
- `import random` / module-level RNG state (all randomness = engine calls
  with explicit seeds; `kerros.geometry` helpers take seed args like upstream
  `hahmot.py` does).

### 6.4 Template (`templates/batch_template.py`)

The file above §6.1, minus the concrete body, plus TODO comments marking:
slug/LAYER/one-command-example/seed-explainer, and a comment explaining the
injected `cv` handle and the `ctx.canvas`-requires-marker rule (§5.3). The
CLAUDE.md instructs the agent to start each new batch by copying this file.

### 6.5 Batch audit (`paint audit <file>`, run automatically at accept)

Static + AST checks, run on every batch file at accept time (and available
standalone). Severities: **ERROR** rejects the accept (exit 2, human-readable
reason); **WARN** prints and does not block.

1. **ERROR — imports** limited to the canonical allowlist (§1): `kerros.api`
   (any form), `kerros.geometry`, project-local `geometry`, stdlib `math`,
   `numpy`. (The canonical example's `from kerros import api` is an import
   of kerros.api — allowed. numpy is allowed. Everything else errors.)
2. **ERROR — `LAYER`** present at module level, bound to a string literal.
3. **ERROR — seedless `gouache`/`screen`** (no `seed` keyword and no
   positional seed in the call — the wrapper would raise anyway; the audit
   catches it statically with a clearer message). **WARN** — seedless
   `glaze`/`hatch`. Calls whose seed arrives via `**kwargs` unpacking cannot
   be verified → **WARN** ("cannot verify seed"). `ink.line`: not checked.
4. **ERROR — canvas reading without the marker**: the §5.3 heuristic
   (`cv` as non-argument operand, or `ctx.canvas` accessed outside the
   whitelisted bare assignment) without `ctx.canvas_reading()` in the file.
5. **WARN — `print(`** present (use `ctx.log`).
6. **WARN — double-apply pattern**: two `ctx.apply_*` calls on the same
   variable name (the runtime is the enforcement layer, §5.1; this warning
   catches the obvious case before execution).
7. ~~set_reach clearing~~ — dropped in v1.2: reach is runner-scoped (§4.3),
   the check taught nothing the CLAUDE.md doesn't, and its semantics
   ("cleared" inside conditionals/loops?) were undefined.

Fail = reject accept (exit 2, human-readable reason). Warnings print but
do not block.

---

## 7. CLI (`paint`) — the agent's command surface

Entry point `paint` (pyproject `[project.scripts]`). All commands operate on
`--project <dir>` (default: `./` if it contains manifest.json, else error)
— EXCEPT `init`, which creates a new project and takes the target directory
positionally instead.

```
paint init <dir>                           # scaffold project at <dir> + manifest;
                                           #   first layer "underdrawing", cursor
                                           #   layer "underdrawing", review_round 0.
                                           #   Canvas pinned 2400×1350 (§4.1) —
                                           #   no size option exists (engine limit)
paint status                               # manifest summary + last review round
paint layer new <name>                     # register layer (visible, ghost 1.0)
paint layer use <name>                     # set manifest cursor.layer
paint layer list                           # name, batch count, visible, ghost
paint layer toggle <name> [--ghost 0.2]    # WITHOUT --ghost: flips visible.
                                           #   WITH --ghost g: sets ghost=g AND
                                           #   visible=true. Writes the manifest
                                           #   (committed state), re-renders
paint batch new <slug>                     # copy template to batches/NNN_slug.py
                                           #   (NNN = cursor.next_batch), pre-fill
                                           #   LAYER = cursor.layer, print path
paint audit <file>                         # §6.5 audit standalone
paint accept <file> [--json]               # audit (§6.5) + execute + checkpoint
                                           #   + append manifest + auto-review;
                                           #   prints revisit NOTE per §4.4
paint undo [n]                             # drop last n batches (default 1):
                                           #   manifest truncate, batch files →
                                           #   batches/_undone/, orphaned
                                           #   checkpoints deleted, restore,
                                           #   re-render (§4.5)
paint render [--ghost-layer name=g …]      # re-render a VIEW to render.png;
                                           #   --ghost-layer is a THROWAWAY
                                           #   preview (manifest untouched) —
                                           #   "what would sky at 0.3 look like"
paint review [<layer>] [--region x,y,w,h] [--full]
                                           # §8 check images; exactly ONE scope:
                                           #   layer name (default: the last
                                           #   accepted batch's layer), explicit
                                           #   region, or --full
paint log [n]                              # manifest as readable list (slugs,
                                           #   layers, notes, reads_canvas flags)
paint verify                               # §4.5: full from-scratch re-render in
                                           #   a temp dir, bit-exact checkpoint
                                           #   comparison, non-destructive
paint rebuild                              # replay the log and (re)generate every
                                           #   checkpoint + render.png (checkpoints
                                           #   are gitignored derived state)
```

- `accept <file>` requires the filename to match `NNN_slug.py` with
  NNN == the manifest's `next_batch`; mismatch = error naming both numbers.
- Exit codes: **0** ok; **1** usage (the CLI must override argparse's
  default `error()` exit — argparse emits 2 for usage errors, which would
  collide with the audit code); **2** audit/verify/accept failure; **3**
  manifest/IO error.
- Machine-readable output: every command supports `--json`, emitting the
  envelope `{"ok": bool, "command": "<name>", "data": {...},
  "warnings": [...], "errors": [...]}`. Documented `data` payloads:
  `status` → manifest summary (name, batch count, layers, cursor,
  review_round, last review dir); `log` → the batch list; `layer list` →
  layer objects; `accept` → `{batch, checkpoint, review_images, notes}`;
  `verify` → `{match: bool, first_mismatch: int|null, checked: int}`;
  `review` → `{round, images}`. Other commands emit `"data": {}` + envelope.

Behavior details that matter:

- `accept` is the ONLY command that mutates the log (undo truncates it; batch
  new only creates the file). Accept runs the audit, executes the batch at
  FULL pigment (§4.2 step 3 — view state is never baked into checkpoints),
  saves the checkpoint, appends the manifest, then runs `review` for the
  batch's layer and prints the check-image paths.
- `undo` touches only the manifest/log and the files it explicitly moves
  (accepted batches → `_undone/`, orphaned checkpoints → deleted); drafts
  stay on disk (the agent may re-edit one).
- `layer toggle` writes the manifest (it is a committed painting-state
  change) and re-renders `render.png` from the replay.

---

## 8. Review images (`kerros/review.py`)

The loop's decision input. `paint review <scope>` renders into `review/`,
with filenames numbered by the manifest's `review_round` (incremented by
every review generation — auto at accept, or manual; §4.1):

- `NNN_before.png` / `NNN_after.png` — crops of the canvas before/after the
  scoped batches, from **checkpoints** (the accepted-state canvases — review
  always shows accepted truth, never a ghosted view; render.png is where
  views live).
  - Scope = layer: the layer's batches, in log order; before = the checkpoint
    preceding the layer's FIRST batch, after = the layer's LAST batch's
    checkpoint. Crop = union of the batches' recorded `bbox` fields (§4.1).
  - Scope = `--region x,y,w,h`: explicit crop.
  - Scope = `--full`: full canvas.
  - **bbox recording (the mechanism):** at accept, the runner computes
    `bbox = [x0,y0,x1,y1]` as the extent of pixels where
    `max|after − before| > 1e-6` (the batch's actual effect on the canvas —
    catches EVERY mark type: masked and unmasked, glaze, gouache, ink, dot,
    pencil keys — because it diffs real canvases, not masks), padded by 8 px,
    clamped to canvas. Stored in the manifest entry (§4.1).
  - Crop margin: 8% of the LARGER bbox dimension, clamped to canvas bounds.
- `NNN_marks.png` — "what this batch added": a visualization where the batch's
  marks are highlighted. Implementation: from the two checkpoints already in
  hand at accept time (before/after), a signed difference map (per-pixel
  luminance delta, amplified ×3, clipped to [0,1], overlaid in cyan at 50%
  on the before-crop). Deterministic, cheap (no extra rendering), and shows
  exactly what changed — the kettu lesson ("check images on every run") made
  structural.
- `paint status` prints the current review round and the paths of the most
  recent review images, so the agent can reference "the review I just looked
  at".

All review images are ALSO written on `accept` (auto-review, §7), so the
agent's post-accept `read` of 2–3 small PNGs is the whole ritual.

---

## 9. Geometry module (`kerros/geometry.py`) — hahmot.py style, minimal v1

Upstream `hahmot.py` establishes the style: named control points, `P(pts)`
scaling, procedural poly generation with explicit seeds, visibility masks
combined by `* (1 - other)`, `ink_paths() -> [(points, width)]`. Kerros v1
ships a small example module (NOT a general library yet):

```python
# named example figure so the demo project reads like a real painting
def demo_masks():      -> dict[str, np.ndarray]   # sky, ground, tree, trunk
def demo_ink_paths():  -> list[(np.ndarray pts, float w)]
def distance_field(mask) -> np.ndarray  # distance-to-edge in PIXELS for
                                        # set_reach (cv2.distanceTransform L2)
```

…built only from `api` helpers (`poly_mask`, `catmull`, `ellipse_mask`,
`thick_path_poly`, `noise`) with explicit seeds — the seed-explicit procedural
idiom from `hahmot.tail_poly(seed=7)` — except `distance_field`, which uses
cv2's L2 distance transform (cv2 is runner-side only, §6.3). Project-specific
geometry lives in the
project (a `geometry.py` next to the batches) — the runner adds the project
dir to `sys.path` for batch execution, so `import geometry` works inside a
project and stays per-project. Project geometry files follow the SAME import
allowlist as batches (§1/§6.5).

---

## 10. CLAUDE.md — the loop protocol (content contract)

A short (≤ 120 lines) document that turns the mechanism into method. Required
sections (the implementer writes the prose; these are the required beats):

1. **The ritual:** new batch (`paint batch new`) → write commands (small:
   one region-one-intent, 3–20 calls, explicit seeds) → `paint accept` →
   READ the 2–3 review PNGs → decide: continue / undo / toggle / ghost.
2. **Never rewrite accepted batches.** Fix forward: new batch on top, or undo
   to before the mistake. (An accepted batch file is immutable history —
   the only edit allowed is renaming/retitling before first accept.)
3. **Stage order:** construction → pencil outline (ghost ~0.2 under washes)
   → wide washes → body → colored pencil → ink → light last (screen/gouache
   highlights). Log order IS the stacking (the canvas is flat); the stage
   order is a convention the protocol teaches, not a mechanical rule —
   a mechanical check cannot reorder strokes and would only false-positive
   on legitimate layer revisits.
4. **Look before you paint:** the kettu author's postmortem (their blog post
   accompanying the repo; paraphrased here): the biggest mistake was painting
   version after version without comparing against the reference — so check
   images on every run. Review crops before/after each batch; compare shapes,
   not vibes. (Upstream's in-repo lesson, quotable: "light must not cover
   the paint surface" — `den/pesa.html:322`, Johannes.)
5. **White is paper; light never covers paint:** glazes darken; you cannot
   paint light back ONTO paint — reserve white, put light in via screen at
   the end.
6. **Undo beats re-roll:** the medium cannot erase (glaze multiplies); the
   loop's honesty is that undo is cheap and re-roll is the wrong instinct.
7. **Canvas-reading batches are a last resort** (§2.3/§5.3).
8. **Layer hygiene:** one layer per batch (soft rule); name layers after
   media/stages (`underdrawing`, `sky`, `body`, `ink`, `light`), revisit any
   layer by tag; ghost the pencil instead of erasing it; when a layer IS
   revisited, expect the revisit NOTE and remember log order is the stacking.

---

## 11. Dependencies & environment

- **Python 3.13** — `python3.13` is present on the box (`/usr/bin/python3.13`);
  the default `python3` is 3.9 (no cv2, and below the runner's floor). The
  venv is created with `python3.13 -m venv .venv`. (Verified end-to-end by
  the buildability audit: venv + numpy + opencv-python-headless + pytest
  install and the engine renders. `requires-python >= 3.10` in pyproject.)
- numpy ≥ 1.24, opencv-python-headless (NOT the full package — no GUI deps).
- venv at `kerros/.venv` (created by the implementer; deps + `pip install -e .`).
  The venv is NOT committed (gitignore).
- `paint` on PATH: document `kerros/.venv/bin/paint` usage in README; no
  shell profile changes.
- All rendering headless; no network access needed by any component beyond
  PyPI for the venv setup.
- **Performance (measured, this box):** full upstream `pesa_satu.py` render
  31–38 s; one glaze 0.2–0.4 s; `init_edges` 0.16 s. A full-log replay
  (toggle/ghost/verify) costs the same order — tens of seconds for a
  demo-scale log. Target: the demo's full re-render < 30 s (upper anchor:
  upstream's 31–38 s).

---

## 12. Acceptance tests (`pytest`, in `tests/`, plus the demo)

1. **Determinism (cross-process):** run the demo project's log twice from
   scratch into two temp dirs (separate `paint` invocations = separate
   processes) → every checkpoint bit-exact (`np.array_equal`).
2. **Undo:** accept 3 batches, undo 1 → canvas equals checkpoint 2 exactly;
   the undone batch file is in `batches/_undone/`, its checkpoint gone.
3. **Toggle/ghost:** fixture: layers L1, L2 with L2's batches LAST in the
   log, no reads_canvas batches anywhere. (a) hidden L2: replay canvas ==
   checkpoint before L2's first batch, exactly. (b) ghost 0.0 output ==
   hidden output. (c) ghost 0.5 differs from both. (General case — hiding a
   non-trailing layer — is defined as "replay with the layer's batches
   omitted", not as "equals some checkpoint"; the trailing fixture is what
   makes the checkpoint equality assertion valid.)
4. **Double-composite protection (§5.1):** a batch applying ink explicitly
   then auto-composited produces the single-apply canvas (np.array_equal);
   a second explicit apply on the same instance raises → accept fails
   (exit 2); batch-end auto-composite skips already-applied instances/keys.
5. **Ghost proportionality:** for gouache/screen/ink/pencil, rendering layer
   L at ghost g == a hand-written batch whose op values are pre-multiplied
   by g (np.array_equal — identical alpha math, not approximations); for
   glaze, equality wherever the 1.6 density clip is not hit (clipped-pixel
   fraction printed by the test for information; no assertion on it).
6. **Seedless gouache:** a batch calling `gouache` without seed fails BOTH
   the static audit (exit 2, §6.5 check 3) and, if somehow executed, the
   wrapper raises TypeError.
7. **Audit cases:** canvas-read-without-marker rejected; stray import
   rejected; missing LAYER rejected; seedless gouache rejected (from 6).
8. **CLI contract:** `--json` output parses as the §7 envelope for every
   command; exit codes match §7 (including usage → 1, not argparse's 2);
   accept of a batch on a revisited layer prints the revisit NOTE.
9. **Ink-order safety (R1):** project with batches A (ink strokes in region
   RA) and B (glaze in a DISJOINT region RB): render log [A, B] and log
   [B, A] → both succeed, and the canvas cropped to RA is bit-identical
   between the two logs (B's position in the log cannot shift A's ink
   geometry — the whole point of per-batch instances). Observable because
   RB is disjoint, so nothing covers A's marks in either log.
10. **Demo smoke:** `paint init projects/demo_smoke` → 4–6 batches following
   CLAUDE.md → final render saved; `paint verify` exits 0; kept in-repo as
   the worked example.

### 12.A Bit-exactness caveat (documented, not tested-away)

`save()` quantizes to uint8; checkpoint equality is checked on the float32
canvases. JPEG output is deterministic for identical inputs; PNG review
images likewise.

---

## 13. Provenance, attribution, license

### 13.1 Source

- Engine: `akvarelli.py` from `kettu-paintings` (HEAD
  `a55b18b260bc6a7771d57e3f6739d0470360fada`, 2 commits, 22 Nov 2026;
  upstream README: "Code and paintings by Kettu
  (Claude, made by Anthropic) together with Johannes Koski, 2026. Shared
  under the MIT License").
- `LICENSE` = upstream MIT text; Kerros adds a line:
  "Contains `akvarelli.py` from the kettu-paintings project by Johannes Koski
  and Kettu (Claude, made by Anthropic), MIT licensed."
- README credits the same, links upstream, and states the Kerros delta
  (session/layer/review machinery; the engine itself unmodified).

### 13.2 Vendoring rules

- `kerros/engine.py` = verbatim upstream file + module-level provenance
  comment (source repo, commit, date, license) + NOTHING else. If the
  implementation discovers a genuine need to touch engine internals, STOP
  and report (STRUCTURED OUTPUT) with the exact desired change — the
  default is to achieve the effect in wrappers, not in the engine.
- Known upstream quirk kept as-is: `Ink`/`Pencil` lack `clear()` — R1 +
  §5.1's applied-flag make fresh instances instead. `glaze`'s 1.6 density
  clip kept as-is (it is the saturation physics).

---

## 14. Implementation protocol (for the builder)

- **Spec-only:** implement exactly this document. Where this spec is
  ambiguous or conflicts with the vendored engine's reality, do not guess —
  return a STRUCTURED OUTPUT block:
  `STATUS: questions` with numbered questions + your proposed default each.
  (≤ 2 Q&A rounds are budgeted; after that, implement the stated defaults.)
- **Order:** venv+deps → vendored engine + provenance → `api.py` wrappers →
  `session.py` (manifest/replay/checkpoints) → `cli.py` → `review.py` →
  `geometry.py` + templates → audit → tests → demo → README/CLAUDE.md.
  Run the test suite as you go; the tests in §12 are the definition of done.
- **Never:** sudo, network installs beyond PyPI in the venv, edits to
  `/srv/ssd/repos/kettu-paintings` (read-only source), engine modifications
  (§13.2), `git add -f`.
- **Deliverable:** the repo at `/srv/ssd/repos/kerros`, tests green, demo
  rendered, commits on branch `main` (the repo already exists with SPEC.md
  history), summary of deviations (aim: none) in STRUCTURED OUTPUT.

---

## 15. CHANGELOG

**v1.2 → v1.3 (2026-11-23, found by the primary's live ritual; probe-measured).**
The ritual exposed a silent usability trap: `set_reach(F)` takes a DISTANCE
FIELD IN PIXELS (engine comment `akvarelli.py:127`; internally
`dR = F - uniform(-4,14) - 6*noise`), but nothing said so — and the demo's
`001_sky.py` (then, surfaced by the same new warning, `002_ground.py` and
`003_body.py`) passed a 0..1 region mask, making the reach-scoped glaze a
no-op (measured max canvas delta 0.0048 vs 0.2117 with a proper field). Fixes: `ctx.set_reach`
warns (stderr, no raise, no auto-conversion) when `max(F) <= 1.5` (§5.2);
`kerros.geometry.distance_field(mask)` added (cv2 L2 distance transform;
cv2 stays runner-side, batches never import it — §6.3/§9); the demo batch uses
it; CLAUDE.md and §5.2 state the semantic; the demo project was rebuilt
through `accept` (checkpoints/render). Engine untouched (still verbatim).

**v1.1 → v1.2 (2026-11-23, post-buildability-audit).** The audit (free lane)
verified engine claims against runtime probes (throwaway 3.13 venv, actual
renders) and found 2 blockers + ~20 fixes; all accepted findings integrated:

- **BLOCKER, checkpoint extension (§4.1, §4.2 step 8, §4.5, manifest):**
  `np.save("x.npz")` writes `x.npz.npy` — checkpoints are `.npy` everywhere.
- **BLOCKER, view-state leaking into checkpoints (§4.2 step 3):** accept now
  ALWAYS executes at full pigment (visible, ghost=1.0) regardless of manifest
  view state; visible/ghost are consulted only by render/review/verify view
  paths. (As drafted, accepting onto a ghosted layer would bake half pigment
  into the checkpoint and `verify` could never reproduce it.)
- **BLOCKER-adjacent, verify circularity (§4.5, §7):** verify now always
  re-renders from scratch in a temp dir, ignoring stored checkpoints (a
  corrupted checkpoint can no longer launder itself), non-destructive;
  `--full` flag dropped (verify IS full).
- **runpy mechanics spelled out (§4.2 step 5):** runpy returns a NEW dict;
  the runner reads `LAYER`/`commands` from the return value (injected
  init_globals is not mutated).
- **Snapshot timing fixed (§4.3):** snapshot BEFORE / restore AFTER (was
  self-contradictory: "before each batch" in §2.2 vs "after each batch" in
  §4.3); partial-restore trap documented (REACH≠None + DRY=None raises);
  attribute-style engine access mandated; lazy-init re-init measured
  (0.16 s, byte-identical — deterministic).
- **Canonical example fixed (§5.3, §6.1, §6.4, §6.5):** the §6.1 example used
  `ctx.canvas` without the marker — every batch written per the spec's own
  example would have been rejected. Now the runner injects `cv` as the
  sanctioned handle; `ctx.canvas` access requires the marker; §5.3 defines
  exactly what counts as canvas reading.
- **Commutation table corrected (§2.1):** screen commutes with NOTHING
  (measured Δ up to 0.07); glaze-stack product is the only exact fact.
- **Ghost math corrected (§2.1, §4.4):** exact linear blend in alpha, with
  the glaze 1.6-clip exception (§4.4's old "lines 195–204 all proportional"
  was false at line 204); measured anchors recorded.
- **Seed policy made decidable (§4.2 R2, §5, §6.5):** gouache/screen = wrapper
  TypeError + audit ERROR; glaze/hatch = WARN; ink.line = exempt (R1). The
  old text said both "seed required" (§5 header) and "warns" (R2) for glaze.
- **LAYER cross-check made honest (§6.2):** the file is the single source of
  truth; the old "must match manifest" was circular (the manifest tag is
  created FROM the file at accept).
- **--canvas flag dropped (§7):** the engine hard-codes 2400×1350; canvas
  pinned and documented.
- **init de-magicked (§7):** `paint init <dir>` creates the project at the
  given path (the old global `--project` rule made init always error);
  cursor.layer initialized so `batch new` always works.
- **undo file semantics decided (§4.5, §7):** accepted batch files move to
  `batches/_undone/`; orphaned checkpoints deleted; drafts untouched.
- **accept filename rule + exit-code collision fixed (§7):** NNN must equal
  next_batch; argparse's usage exit overridden to 1 (2 is audit/failure).
- **--json envelope defined (§7)**; review grammar unified (§7/§8); toggle
  --ghost semantics stated; `paint audit` added to the command list.
- **bbox mechanism defined (§8):** extent of |after−before| > 1e-6 at accept
  (catches unmasked ink/pencil the old "mask extents" idea missed);
  review_round stored in the manifest; margin/amplification rules stated;
  review always renders from checkpoints (accepted truth).
- **Tests made observable (§12):** toggle test pinned to a trailing-layer
  fixture; double-apply/seedless tests assert the actual enforcement layer;
  R1 test uses a disjoint-region B so A's strokes are observable; demo-smoke
  reference fixed; caveat renamed §12.A (numbering collision).
- **Environment fixed (§11):** Python 3.13 explicit (3.9 default lacks cv2);
  measured performance numbers recorded (31–38 s full render — the old
  "seconds" claim was optimistic).
- **Provenance corrected (§13.1):** upstream HEAD is `a55b18b…` (the spec's
  `5c41190` did not exist — caught by `git cat-file`).
- **Quote sourcing fixed (§10.4):** the "not looking" postmortem is a
  paraphrase of the author's blog post (not in-repo); the "light must not
  cover the paint surface" quote is in-repo and cited (`den/pesa.html:322`).
- **§2.2 hazard 3 corrected:** RIM_K/RIM_W are never set upstream — they are
  read-only module constants; `ctx.set_rim` assigns them directly.
- **§2.3 completed:** the morphologyEx(9×9) step added to the canvas-read
  recipe; "COMMANDS list" (a mechanism that existed nowhere) replaced by
  `ctx.canvas_reading()` + manifest field.
- **Dropped:** the set_reach-clearing audit check (scoped state makes it
  noise; its semantics were undefined); the `**kw` wrapper pass-through
  promise (incompatible with fixed signatures); `render.npy` (redundant with
  checkpoints, invited view/accepted-state confusion); `ctx.log` added to
  Ctx (was required by §6.2 but absent from the API).

**v1.0-draft → v1.1 (2026-11-23, post-council-review).** Accepted from
council-challenger:
- **GAP, double-composite (§4.2 step 6, §5.1, test 4):** explicit
  `ctx.apply_ink()` mid-body + batch-end auto-composite would apply the same
  Ink instance twice (resurrecting engine hazard #4). Now: `applied` flag,
  auto-composite skips applied instances, double explicit apply = runtime
  error → accept failure. Challenger's Alternative 1 (opt-in auto-composite)
  rejected: the default should protect the forgetful author, and the flag
  gives interleaving without losing that.
- **DISAGREE, z-violation machinery dropped (§4.4, §7, CLAUDE.md §10.3):**
  manifest z-order was never consulted at composite time, so the check
  provided false safety and would false-positive on the legitimate
  revisit-an-earlier-layer workflow. Now: log order is the stated physical
  stacking; layers order is display-only; accept prints an informational
  revisit NOTE. `--force` removed from `accept` (no remaining use).
- Alternative 3 (ephemeral toggle/ghost + separate `paint commit`) — already
  the spec's design (§7: `render --ghost-layer` is a throwaway view; `layer
  toggle` is the committed write), no change needed.
- BENCH criteria folded into §12 (double-composite test added; ghost test
  upgraded to exact-equality; revisit NOTE asserted in the CLI test;
  cross-process determinism folded into test 1; the <30 s demo re-render
  target recorded in §11 with measured anchors).

Rejected from council-challenger:
- Alternative 2 (per-command `z=` hint, runner sorts commands): reorders
  commands against the author's physical paint order and breaks interleaved
  in-batch semantics (ink-under-gouache) — the flat-canvas + convention
  model is more honest.
