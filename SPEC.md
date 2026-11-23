# Kerros — an incremental, layered painting loop for agents

**Version:** 1.1 (post-review stabilization; v1.0-draft reviewed by two
independent lineages — council-challenger + general buildability audit — with
all accepted findings integrated; see §15 CHANGELOG)
**Status:** SPEC, stabilized — ready for spec-only implementation. This
document is the complete
source of truth. The implementer must build exactly what is written here and ask
(STRUCTURED OUTPUT, see §14) about anything it cannot reconcile with the files.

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
   hazards (§3.2). The runner neutralizes each one mechanically, so that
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
├── pyproject.toml         ← project metadata; deps: numpy, opencv-python(-headless)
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
  at commit `5c41190` (HEAD of the clone at spec time), with ONLY the changes
  listed in §13.2 (if any prove necessary). Any other difference from upstream
  is a spec violation.
- Batch files may import ONLY `kerros.api` (plus stdlib `math`/`random`-free
  numpy usage — see §6.3). They must NOT import `akvarelli`, `engine`, `cv2`,
  or session internals. The runner enforces this (§6.5, audit).

---

## 2. The engine substrate — facts the design is built on

Verified verbatim from `akvarelli.py` (HEAD, 2 commits, 22 Nov 2026). The
implementer MUST verify these against the vendored copy; if any fact below is
not true of `engine.py`, stop and report (STRUCTURED OUTPUT) — the spec's
correctness depends on them.

### 2.1 Commands and their compositing algebra

Canvas `cv` is a float32 `(H, W, 3)` array in 0..1, RGB. Paper: `new_canvas()`
fills `PAPER = (0.965, 0.935, 0.86)` modulated by paper grain fields
(`PAPER_HF`, `PAPER_MF`, fixed seeds 101–103, stable across processes).

| command | update | density/alpha depends on canvas? | commutes with |
|---|---|---|---|
| `glaze(cv, m, col, a, …, seed)` | `cv ← cv·(1 − D·(1−col))` | No — D from mask, seed, reach fields, paper, optional `light` arg | other glazes, pencil-multiply, screen* |
| `gouache(cv, m, col, op, seed=None)` | `cv ← cv(1−a) + col·a` | No — `a = clip(m·op)` | nothing (opaque lerp) |
| `screen(cv, m, col, op, seed=None)` | `cv ← cv + a·col·(1−cv)` | No | glazes, pencil-multiply |
| `Ink.apply(cv, col, op, mask)` | `cv ← cv(1−a) + col·a` | No — `a` from the Ink instance's supersampled stroke buffer | nothing |
| `Pencil.apply(cv, key, col, op, mode, grain)` | multiply or lerp | No — grain-gated by paper tooth | glazes, screen, pencil-multiply |

*glaze and screen commute exactly only outside the saturation clips
(`np.clip(dens,0,1.6)`, `np.clip(cv,0,1)`); in unsaturated regions the glaze
stack is an exact product `cv_final = paper · Π(1 − D_i(1−col_i))`.

**Key property:** every alpha/density field is computed from masks, seeds, and
engine globals only — never from prior canvas state. Therefore **scaling a
command's alpha scales its visual effect exactly proportionally** — this is
what a ghost factor is (§4.4), and why layer toggling by replay works.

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
   through the Kerros API (no default).**
3. **Process-global fields:** `REACH`, `INK_REACH`, `VIGNETTE`, `DRY`, `SOFT`,
   `STREAK`, `RIM_K`, `RIM_W` — set by `set_reach`/`set_ink_reach`/
   `set_vignette`/`init_edges`, no save/restore/reset API, shared across
   everything in a process.
   → **Runner rule R3 (§4.3): the runner snapshots ALL of them before each
   batch and restores them after; batch files set them ONLY through the
   Kerros API's scoped context (§5.2).**
4. **`Ink`/`Pencil` have no `clear()`.** Re-applying the same instance
   double-composites.
   → Same rule as R1: fresh instances per batch; the runner never reuses one.

### 2.3 The canvas-reading exception

No engine function reads `cv` to decide its output. Exactly one place in the
upstream score does: `pesa_satu.py:749-757` derives an ink-reach mask by
diffing the canvas against a fresh `new_canvas()` (rel. channel deviation
> 0.05, keep components > 4000 px, dilate 7, blur σ3) and `set_ink_reach`s it
before `ink.apply`. **In Kerros this pattern is allowed in exactly one form:**
as a batch command that (a) declares `reads_canvas: true` in its COMMANDS
list, (b) uses `ctx.canvas` (§5.3), and (c) is documented to make its batch
order-dependent (a later ghost/toggle of an earlier color layer changes where
this batch's ink lands). The demo project shows it once, the CLAUDE.md warns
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
│   └── …                     ← NNN_slug.py, NNN = log position, zero-padded 3
├── checkpoints/
│   ├── 000.npz               ← canvas float32 (H,W,3) after batch 000
│   └── …
├── render.png                ← current full render (float32 .npy alongside:
│   └── render.npy               render.npy is the working canvas; PNG for eyes)
└── review/                   ← check images from §8, numbered by review round
```

`manifest.json` schema:

```json
{
  "version": 1,
  "name": "demo_smoke",
  "canvas": {"w": 2400, "h": 1350},
  "layers": [
    {"name": "underdrawing", "visible": true, "ghost": 1.0},
    {"name": "sky",          "visible": true, "ghost": 1.0}
  ],
  "batches": [
    {"file": "000_foundation.py", "layer": "underdrawing", "note": "masks + horizon",
     "accepted_at": "2026-11-23T12:00:00Z", "checkpoint": "checkpoints/000.npz"},
    {"file": "001_sky_wash.py",   "layer": "sky",          "note": "first wash, cold top",
     "accepted_at": "2026-11-23T12:05:00Z", "checkpoint": "checkpoints/001.npz"}
  ],
  "cursor": {"next_batch": 2, "layer": "sky"}
}
```

- `layers` is created on first mention (`layer new` or first batch tagged with
  a new layer name). The `layers` list order is display/documentation only
  (§4.4); **the canvas is flat — log order is the physical stacking.**
- `batches` is append-only in normal flow. `undo` truncates the tail.
- `checkpoint` paths are informational; the runner validates presence.

### 4.2 Batch execution contract (determinism mechanics)

The runner replays the log as: `for batch in manifest.batches: exec(batch)`,
where `exec(batch)` is:

```
1. Load checkpoint (or new_canvas() for the first batch).
2. Snapshot engine globals: REACH, INK_REACH, VIGNETTE, DRY, SOFT, STREAK,
   RIM_K, RIM_W, _count[0]  (import engine module, save refs, set DRY/SOFT/
   STREAK to engine-module state, not copies — see 4.3).
3. Ghost/visibility pre-pass: read manifest state for THIS batch's layer.
   If layer invisible → skip steps 4–6 entirely; if ghost g < 1 → set
   g_current = g for the command wrappers (5.1).
4. Provide `kerros.api` globals to the batch file's namespace:
   canvas handle `cv`, `ctx`, command wrappers, mask/geometry helpers.
5. Run the batch file with `runpy.run_path(path, init_globals=ns)`.
6. If the batch declared Ink/Pencil objects (via ctx), the runner composites
   each UNCOMPOSITED instance onto the canvas at batch end, in declaration
   order (see 5.1 for the applied-marking rule and why). Apply the ghost
   factor at this composite step. An instance already applied mid-body is
   skipped here; applying the same instance (or pencil key) twice is a
   runner error, never a silent double-composite.
7. Restore engine globals from the snapshot (step 2), ALWAYS.
8. Save checkpoint `checkpoints/NNN.npz` (np.save of the float32 canvas).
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
`seed` a REQUIRED argument (TypeError if missing). `glaze` keeps its
engine-default `seed=0` but the protocol (CLAUDE.md) requires an explicit
seed anyway; the wrapper warns (stderr) if seed is not provided for glaze.

### 4.3 Snapshot/restore of engine globals — precise semantics

The global fields are numpy arrays, None, or floats. Snapshot = keep the
reference; restore = put the reference back. The tricky one: `set_reach(F)`
lazily calls `init_edges()` when `DRY is None`, which allocates `DRY/SOFT/
STREAK` from seed 500. If batch A triggers lazy init and we restore "None",
batch B would re-init with the same seed → identical values, so lazy-init is
deterministic; but to be exact the runner snapshots all five fields as
*values after each batch* and restores them, so at most the FIRST batch pays
init, and every replay pays it identically. `_count[0]` is snapshotted and
restored as an int. `RIM_K`/`RIM_W` snapshot/restore as floats.

The Kerros API additionally provides a scoped setter (§5.2) that the batch
uses instead of touching engine globals directly — batch files MUST NOT
import `engine` (§6.5). The scoped setter writes the same globals; the
snapshot/restore in the runner brackets whatever a batch does through it.

### 4.4 Layer semantics — visibility, ghost, z-order

- A layer is a name bound to a set of batches (by tag). The manifest's
  `layers` list declares `visible: bool` and `ghost: float` (0.0–1.0, default
  1.0) per layer.
- **Replay is the toggle mechanism.** Rendering with a layer hidden = replay
  the whole log, skipping every command of that layer's batches; with ghost
  g = replay with the layer's commands' alpha scaled by g (exact proportionality,
  §2.1). Cost: a full re-render (seconds per the author's own numbers; the
  2400×1350 demo target is seconds). Checkpoints exist only for the accepted
  history — a toggled state is deliberately NOT checkpointed (it is a view,
  not a painting state).
- **Ghost factor placement (engine facts → rules):**
  - `glaze`: scale `a` (the density argument) by g BEFORE the call — the wet
    edge, bloom and granulation all scale with `a` multiplicatively (lines
    195–204 are all proportional to `a`), so this is exactly "paint the same
    wash with g× the pigment". Implement as wrapper: `a_eff = a * g`.
  - `gouache`/`screen`/`Ink.apply`/`Pencil.apply`: scale `op` by g
    (linear in alpha — exact).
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

- After every accepted batch: `np.save` the canvas (float32, ~38 MB for
  2400×1350×3 — fine on /srv/ssd).
- `undo` restores the checkpoint of the new last batch (or `new_canvas()`
  fresh if the log empties) and deletes the orphaned checkpoints/batches.
- Replay from scratch (fresh clone of the project dir, `paint verify --full`)
  must reproduce every checkpoint **bit-exactly** — this is the §12.3 test.

---

## 5. The Kerros Canvas API (`kerros/api.py`) — the ONLY import a batch may use

Design: the API mirrors the engine 1:1 (same names, same parameters, same
semantics) so that every kettu idiom transfers directly, plus the Kerros
additions (explicit seeds, ghost transparency, ctx). The wrappers are thin;
the engine does the painting.

```python
# --- canvas & masks (engine-identical) ---------------------------------
new_canvas()                       # (in batches, use ctx.canvas instead)
catmull(points, closed=True, n=14) -> np.ndarray
poly_mask(pts, blur=0.0) -> np.ndarray
ellipse_mask(cx, cy, rx, ry, ang=0.0, blur=0.0) -> np.ndarray
thick_path_poly(center, w0, w1=None) -> np.ndarray
noise(scale, seed, octaves=1) -> np.ndarray
wobble(m, amp, scale, seed) -> np.ndarray
X, Y                               # coordinate meshgrids (engine's)
PAPER_HF                           # paper grain field (engine's)

# --- painting commands (engine-identical EXCEPT: seed required) --------
glaze(cv, m, col, a=0.5, edge=0.6, edge_w=4.0, gran=0.35, bloom=0.25,
      bloom_scale=70, seed=…, wob=3.0, wob_scale=40, light=None, light_k=0.0)
gouache(cv, m, col, op=1.0, seed=…)           # seed REQUIRED (R2)
screen(cv, m, col, op=1.0, seed=…)            # seed REQUIRED (R2)
hatch(ink, region, angle, spacing, length=None, w=1.0, jitter=0.6,
      seed=…, density=None, breaks=0.4)

# --- stroke tools (constructed via ctx, engine-identical methods) ------
# ctx.new_ink() -> Ink-like: .line(pts, w0, w1, jitter, taper, breaks,
#                                  pressure, seed=None), .dot(x, y, r)
# ctx.new_pencil() -> Pencil-like: .stroke(key, pts, w)
# Both composite via ctx.apply_* below (or auto-composite at batch end,
# in declaration order — §4.2 step 6).

# --- kerros additions --------------------------------------------------
class Ctx:                        # provided to every batch as `ctx`
    canvas          # the float32 canvas (mutated in place by commands)
    project         # name, paths
    layer           # this batch's layer name
    batch_index     # this batch's log position
    new_ink() / new_pencil()                  # fresh instances (R1)
    apply_ink(ink, col=…, op=…, mask=None)    # composite now (optional)
    apply_pencil(pen, key, col, op, mode='multiply', grain=0.15)
    set_reach(F) / set_ink_reach(m) / set_vignette(v)   # scoped (R3)
    set_rim(k=0.55, w=4.5)                          # scoped RIM_K/RIM_W
    canvas_reading()                    # mark batch reads_canvas: true (§2.3)
```

Wrapper transparency rule: each wrapper validates arguments (seed presence
where required; layer-tag consistency is the runner's job, not the wrapper's),
applies the ghost factor for its layer (§4.4), then calls the engine function
with the SAME positional/keyword signature. If the engine adds a parameter in
a future upstream sync, wrappers pass `**kw` through — never filter silently.

**Pencil keys:** `Pencil.stroke(key, …)` names a sub-layer within one batch's
pencil instance (e.g. 'construction', 'contour'). Keys are batch-local;
cross-batch persistence is what the layer system itself is for.

### 5.1 Ink/Pencil composite timing — one application, marked

Upstream scores call `ink.apply(cv, …)`/`pen.apply(cv, key, …)` explicitly.
Kerros allows both: explicit `ctx.apply_*` calls inside the batch body, OR
auto-composite at batch end in declaration order (`new_ink()` order, and for
pencils: key-creation order) — **never both for the same instance.** The
rule: an instance has an internal `applied` flag; `ctx.apply_ink(ink, …)`/
`ctx.apply_pencil(pen, key, …)` mark the instance (or, for pencils, the key)
applied and composite immediately (this is the interleaved case: gouache OVER
ink within one batch — apply the ink, then paint the gouache). At batch end,
the runner auto-composites only unmarked instances; encountering an already-
applied instance/key is skipped by design. A second `ctx.apply_*` call on the
same instance is a runner error (audit + accept failure) — the engine has no
clear() (hazard #4), so double-application cannot be made harmless. Review
crops make any double-apply immediately visible anyway (§8): the marks overlay
would show double-darkened strokes.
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

### 5.3 Canvas-reading batches

`ctx.canvas` gives the in-progress canvas (mutations by earlier commands of
the SAME batch, plus everything below in the log). Batches using it MUST
call `ctx.canvas_reading()` first (runner records `reads_canvas: true` in the
manifest batch entry; §2.3 semantics). The audit (§6.5) flags any batch that
touches `ctx.canvas` outside trivially-safe patterns without the marker —
v1 heuristic: flag if `ctx.canvas` is referenced at all and marker missing.

---

## 6. Batch files

### 6.1 Format

```python
"""000_foundation — masks and horizon for the demo. Layer: underdrawing."""
# (docstring: batch slug + one-line intent; runner surfaces it in `paint log`)

LAYER = "underdrawing"      # REQUIRED: layer tag (manifest cross-check)

def commands(ctx):
    from kerros import api
    cv = ctx.canvas

    # geometry: horizon + ground region (kept as named masks for later batches)
    F_SKY = api.poly_mask([(0, 640), (2400, 640), (2400, 500), (0, 500)])
    ctx.set_reach(F_SKY)
    api.glaze(cv, F_SKY, (0.78, 0.84, 0.93), a=0.6, seed=101)
    …
```

### 6.2 Required structure (runner-enforced)

- Module docstring present (first line = slug, rest = intent).
- `LAYER = "<name>"` at module level. Must match the manifest's tag for this
  batch; mismatch = accept-time error.
- Exactly one `def commands(ctx)`. The runner calls it once with the batch's
  `ctx`. Everything else in the file is helper definitions.
- No imports outside `kerros.api` (§6.5), no `print` (runner captures stdout;
  use `ctx.log(msg)` — runner timestamps it into `review/NNN_notes.txt`).
- Seeds: every stochastic call carries an explicit integer seed. The audit
  (§6.5) warns on any wrapper call lacking `seed=` (glaze's default exists
  for upstream parity but the protocol wants explicit).

### 6.3 What batch code may NOT do

- Import `engine`/`akvarelli`/`session`/`cv2` (cv2 usage inside geometry.py is
  fine; batch files do geometry via `api` helpers or `kerros.geometry`).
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
slug/LAYER/one-command-example/seed-explainer. The CLAUDE.md instructs the
agent to start each new batch by copying this file.

### 6.5 Batch audit (`paint audit`, run automatically at accept)

Static + AST checks, run on every batch file at accept time:
1. Imports limited to `kerros.api`, `kerros.geometry`, stdlib `math`.
2. `LAYER` present and matches manifest.
3. Stochastic wrapper calls have `seed=` (warn).
4. `ctx.canvas` referenced ⇒ `ctx.canvas_reading()` marker present (error).
5. `print(` absent (warn).
6. `set_reach` called without later clearing in the same batch (warn —
   upstream habit is to leave it set; in Kerros it's scoped so harmless,
   but the warning teaches the habit).
Fail = reject accept (exit nonzero, human-readable reason). Warnings print but
do not block.

---

## 7. CLI (`paint`) — the agent's command surface

Entry point `paint` (pyproject `[project.scripts]`). All commands operate on
`--project <dir>` (default: `./` if it contains manifest.json, else error).

```
paint init <name> [--canvas WxH]          # scaffold project dir + manifest
paint status                              # manifest summary + last review refs
paint layer new <name>                    # register layer (visible, ghost 1.0)
paint layer use <name>                    # set manifest cursor.layer
paint layer list                          # name, batches, z, visible, ghost
paint layer toggle <name> [--ghost 0.2]   # flip visible / set ghost, re-render
paint batch new <slug>                    # copy template to batches/NNN_slug.py,
                                          #   print path; LAYER = cursor.layer
paint accept <file> [--json]              # audit (§6.5) + execute + checkpoint
                                          #   + append manifest + auto-review;
                                          #   prints revisit NOTE per §4.4
paint undo [n]                            # drop last n batches (default 1),
                                          #   restore checkpoint, re-render
paint render [--ghost-layer name=0.2 …]   # re-render to render.png (view only)
paint review <layer|region-spec>          # §8 check images for the given scope
paint log [n]                             # manifest as readable list (slugs,
                                          #   layers, notes, reads_canvas flags)
paint verify [--full]                     # re-render from log, compare vs
                                          #   checkpoints; --full rebuilds all
```

Exit codes: 0 ok; 1 usage; 2 audit/verify failure; 3 manifest/IO error.
Machine-readable output: every command supports `--json` (spec of the printed
structure; agents prefer --json, humans read the default).

Behavior details that matter:

- `accept` is the ONLY command that mutates the log (undo truncates it; batch
  new only creates the file). Accept runs the audit, executes the batch,
  saves the checkpoint, appends the manifest, then runs `review` for the
  batch's layer and prints the check-image paths.
- `undo` refuses if the working tree has un-accepted batch files newer than
  the last accepted one? — NO: un-accepted files are drafts; undo only touches
  the manifest/log. Drafts stay on disk (the agent may re-edit one).
- `render --ghost-layer` is a THROWAWAY view (not written to manifest) —
  "what would this look like with the sky at 0.3" before committing a toggle.
- `layer toggle` DOES write the manifest (it is a committed painting-state
  change) and re-renders.

---

## 8. Review images (`kerros/review.py`)

The loop's decision input. `paint review <scope>` renders into `review/`:

- `NNN_before.png` / `NNN_after.png` — crops (the scope's bbox + 8% margin)
  of the canvas before/after the scoped batches. Scope resolution:
  - a layer name → that layer's batches' union bbox (from mask extents
    recorded at accept time — the runner records each batch's painted-region
    bbox, cheap: nonzero-density pixels of the batch's masks),
  - `--region x,y,w,h` → explicit crop,
  - `--full` → full canvas.
- `NNN_marks.png` — "what this batch added": a visualization where the batch's
  marks are highlighted. Implementation: render the canvas WITH the batch and
  WITHOUT it (checkpoint before vs after) and produce a signed difference map
  (per-pixel luminance delta, amplified ×3, overlaid in cyan at 50% on the
  before-crop). Deterministic, cheap (two canvases already in hand at accept
  time), and shows exactly what changed — the kettu lesson ("check images on
  every run") made structural.
- Numbers stamped into the filenames are review-round numbers
  (`review/NNN_*`), not batch numbers; `paint status` prints the round so the
  agent can reference "the review I just looked at".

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
```

…built only from `api` helpers (`poly_mask`, `catmull`, `ellipse_mask`,
`thick_path_poly`, `noise`) with explicit seeds — the seed-explicit procedural
idiom from `hahmot.tail_poly(seed=7)`. Project-specific geometry lives in the
project (a `geometry.py` next to the batches, same import rules as api) —
the runner adds the project dir to `sys.path` for batch execution, so
`import geometry` works inside a project and stays per-project.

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
4. **Look before you paint:** the kettu author's own postmortem is the
   teaching text — "my biggest mistake with this picture was not looking."
   Review crops before/after each batch; compare shapes, not vibes.
5. **White is paper; light never covers paint:** glazes darken; you cannot
   paint light back ONTO paint — reserve white, put light in via screen at
   the end. (Upstream: "light must not cover the paint surface".)
6. **Undo beats re-roll:** the medium cannot erase (glaze multiplies); the
   loop's honesty is that undo is cheap and re-roll is the wrong instinct.
7. **Canvas-reading batches are a last resort** (§2.3/§5.3).
8. **Layer hygiene:** one layer per batch (soft rule); name layers after
   media/stages (`underdrawing`, `sky`, `body`, `ink`, `light`), revisit any
   layer by tag; ghost the pencil instead of erasing it.

---

## 11. Dependencies & environment

- Python ≥ 3.10 (engine uses only numpy/cv2; the runner uses stdlib +
  numpy). numpy ≥ 1.24, opencv-python-headless (NOT the full package — no
  GUI deps; the box's python3.9 has no cv2, so the venv is part of the build).
- venv at `kerros/.venv` created by the implementer (`python3 -m venv`,
  install deps, `pip install -e .`). The venv is NOT committed (gitignore).
- `paint` on PATH: document `kerros/.venv/bin/paint` usage in README; no
  shell profile changes.
- All rendering headless; no network access needed by any component.

---

## 12. Acceptance tests (`pytest`, in `tests/`, plus the demo)

1. **Determinism:** run the demo project's log twice from scratch into two
   temp dirs → every checkpoint bit-exact (`np.array_equal`).
2. **Undo:** accept 3 batches, undo 1 → canvas equals checkpoint 2 exactly.
3. **Toggle/ghost:** with 2+ layers, render with layer L hidden and ghosted —
   assert (a) hidden: canvas equals the checkpoint just before L's first
   batch IF L contains no reads_canvas batches and no later batch depends on
   its composite (z-note in §4.4); (b) ghost 0.0 output == hidden output;
   (c) ghost 0.5 differs from both.
4. **Double-composite protection (§5.1):** a batch applying ink explicitly
   then auto-composited produces the single-apply canvas (np.array_equal);
   a second explicit apply on the same instance fails the audit; batch-end
   auto-composite skips already-applied instances/keys.
5. **Ghost proportionality:** for gouache/screen/ink/pencil, rendering layer
   L at ghost g == a hand-written batch whose op values are pre-multiplied
   by g (np.array_equal — identical alpha math, not approximations); for
   glaze, equality wherever the 1.6 density clip is not hit, clipped region
   reported.
6. **Seedless rejection:** a batch calling `gouache` without seed fails the
   audit with a clear message.
7. **Audit cases:** canvas-without-marker rejected; stray import rejected;
   missing LAYER rejected.
8. **CLI contract:** `--json` output parses for every command; exit codes
   match §7.
9. **Ink-order safety (R1):** a project with ink batches A, B: replaying
   [A, B] vs [B, A] (fresh logs, same command seeds) → both render; ink
   strokes in A are bit-identical across the two logs (the whole point of
   per-batch instances).
10. **Demo smoke (§10 of the build task):** `paint init demo_smoke` → 4–6
   batches following CLAUDE.md → final render saved; kept in-repo as the
   worked example.

### 12.1 Bit-exactness caveat (documented, not tested-away)

`save()` quantizes to uint8; checkpoint equality is checked on the float32
canvases. JPEG output is deterministic for identical inputs; PNG review
images likewise.

---

## 13. Provenance, attribution, license

### 13.1 Source

- Engine: `akvarelli.py` from `kettu-paintings` (clone at
  `/srv/ssd/repos/kettu-paintings`, HEAD `5c41190`, 2 commits, 22 Nov 2026;
  upstream README: "Code and paintings by Kettu (Claude, made by Anthropic)
  together with Johannes Koski, 2026. Shared under the MIT License").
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
- Known upstream quirk kept as-is: `Ink`/`Pencil` lack `clear()` — R1 makes
  fresh instances instead. `glaze`'s 1.6 density clip kept as-is (it is the
  saturation physics).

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
  rendered, then `git init` is DONE (repo exists) — commit on branch `main`,
  summary of deviations (aim: none) in STRUCTURED OUTPUT.

---

## 15. CHANGELOG

**v1.0-draft → v1.1 (2026-11-23, post-review stabilization).** Reviews: two
independent lineages (model-council challenger; buildability audit on the
free lane) + the primary's verbatim engine extraction.

Accepted from council-challenger:
- **GAP, double-composite (§4.2 step 6, §5.1, test 4):** explicit
  `ctx.apply_ink()` mid-body + batch-end auto-composite would apply the same
  Ink instance twice (resurrecting engine hazard #4). Now: `applied` flag,
  auto-composite skips applied instances, double explicit apply = audit
  failure. Challenger's Alternative 1 (opt-in auto-composite) rejected: the
  default should protect the forgetful author, and the flag gives
  interleaving without losing that.
- **DISAGREE, z-violation machinery dropped (§4.4, §7, CLAUDE.md §10.3):
  ** manifest z-order was never consulted at composite time, so the check
  provided false safety and would false-positive on the legitimate
  revisit-an-earlier-layer workflow. Now: log order is the stated physical
  stacking; layers order is display-only; accept prints an informational
  revisit NOTE. `--force` removed from `accept` (no remaining use).
- Alternative 3 (ephemeral toggle/ghost + separate `paint commit`) — already
  the spec's design (§7: `render --ghost-layer` is a throwaway view; `layer
  toggle` is the committed write), no change needed.
- BENCH criteria (§12): folded into tests 1–10 (double-composite test added;
  ghost test upgraded to exact-equality; revisit NOTE asserted in test 8;
  cross-process determinism folded into test 1; <30 s re-render target from
  BENCH 6 recorded in §11).

Rejected from council-challenger:
- Alternative 2 (per-command `z=` hint, runner sorts commands): reorders
  commands against the author's physical paint order and breaks interleaved
  in-batch semantics (ink-under-gouache) — the flat-canvas + convention
  model is more honest.

Buildability audit: dispatched (free lane), pending at v1.1; its findings will
be integrated and the version bumped again before the build dispatch.

