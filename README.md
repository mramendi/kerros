# Kerros

Incremental, layered painting for agents: a deterministic session runner over
the unmodified watercolour engine from
[kettu-paintings](https://github.com/johanneskoski/kettu-paintings) (`akvarelli.py`,
MIT — code and paintings by Kettu (Claude, made by Anthropic) together with
Johannes Koski, 2026).

**The log is the painting.** A project is a folder of small Python "batch"
files (`batches/NNN_slug.py`) plus a manifest. The runner replays that log
from fresh paper over the vendored engine, bit-exactly, and stores one
float32 checkpoint per accepted batch. Hiding or ghosting a layer is a replay
of the same log with that layer's commands skipped or alpha-scaled — a view,
never a repaint. Every accepted batch gets review crops (before / after /
marks) so the next decision is made by looking, not by remembering.

The normative document is [`SPEC.md`](SPEC.md); [`CLAUDE.md`](CLAUDE.md) is
the loop protocol an agent follows at the canvas.

## Quickstart

Python **3.13** is required (the box's default `python3` is 3.9 and has no
OpenCV). (pyproject's floor is 3.10, but 3.13 is the only proven
environment — use it unless you enjoy debugging wheel availability.) The
venv is local and not committed. Dependencies are in
[`requirements.txt`](requirements.txt) (proven pins; `pyproject.toml` carries
the loose ranges) — **install them before first use**:

```bash
cd kerros
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install -e .
source .venv/bin/activate
.venv/bin/paint --version
```

With the venv active (or via `.venv/bin/paint` from the repo root), `paint`
is on PATH; the examples below use bare `paint` for brevity.

```bash
paint init projects/my_painting                 # canvas pinned 2400x1350
paint --project projects/my_painting batch new sky
#   edit batches/000_sky.py (one region, one intent, explicit seeds)
#   (set LAYER to your layer name — `accept` creates the layer)
paint --project projects/my_painting audit  projects/my_painting/batches/000_sky.py
paint --project projects/my_painting accept projects/my_painting/batches/000_sky.py
#   READ the 2-3 review PNGs printed by accept
paint --project projects/my_painting status
paint --project projects/my_painting layer toggle sky --ghost 0.3   # committed view
paint --project projects/my_painting render                        # render.png
paint --project projects/my_painting render --ghost-layer sky=0.0  # throwaway preview
paint --project projects/my_painting undo 1                        # drop last batch
paint --project projects/my_painting verify                        # from-scratch, bit-exact
paint --project projects/my_painting log 10                        # manifest as a list
paint --project projects/my_painting review --full                 # check images
```

Every command accepts `--json` and emits
`{"ok", "command", "data", "warnings", "errors"}`. Exit codes: `0` ok,
`1` usage, `2` audit/verify/accept failure, `3` manifest/IO error.

### First run: prove the install on the demo

The demo's checkpoints are derived state and gitignored, so a fresh clone
ships without them and `paint verify` will say so. Run
`paint rebuild --project projects/demo_smoke` (~20 s), then
`paint verify --project projects/demo_smoke` → "OK — 6 checkpoint(s)
reproduced bit-exactly" — the determinism proof.

## Using kerros end to end (agent guide)

You (an agent) are starting a painting in a fresh context. This section is
the map; [`CLAUDE.md`](CLAUDE.md) is the **canonical loop protocol** — read
it before batch 000 and follow it at the canvas; the pitfalls below are
cross-referenced, not duplicated. [`projects/demo_smoke/`](projects/demo_smoke)
is the worked example. **The fox paintings** — three full agent-painted
sessions (fox, fox2, fox3) plus the experiment playbook and defect corpus
that drove them — live on the [`fox-nov2026`](https://github.com/mramendi/kerros/tree/fox-nov2026)
branch (see *Experiments* below); main keeps only the engine and the demo.

### 1. Set up the session

1. **Study the reference first.** Get the subject's proportions from a real
   image, not from memory (the kettu author's own recorded lesson). Put the
   reference file in `projects/<name>/reference/` and **keep it out of git**
   unless its license allows redistribution — attribute it by URL in the
   project README either way.
2. `paint init projects/<name>`, then write the project's **`geometry.py`** —
   the name is forced: the audit allowlists exactly `kerros.api`,
   `kerros.geometry`, project-local `geometry`, `math`, `numpy` (a
   `masks.py` will be rejected). Transcribe the subject as named ellipse /
   path masks with proportion notes from the reference, plus a `reach(mask)`
   helper (`kerros.geometry.distance_field`).
3. Plan the **layer list and stage order** before batch 000 (CLAUDE.md §3):
   e.g. `underdrawing → snow/ground → body → socks → fur → face → sparkle →
   light`. One intent per batch; the log order is the physical stacking.

### 2. Geometry pitfalls (bit us on the fox paintings; cheap to avoid)

- Float masks are arrays, not bools: **combine with `np.maximum`**, never
  `|` (TypeError at exec time).
- `api.thick_path_poly` returns polygon **points**; rasterize with
  `api.poly_mask(...)` before using as a mask.
- Once a batch is accepted, the geometry entries it references are **frozen
  in place** — later batches add NEW entries and never move, blur, or
  re-position used ones (that would desync replay from checkpoints).

### 3. Work the loop (see CLAUDE.md §1)

`batch new` → write `commands(ctx)` → `accept` → **read the review PNGs** →
continue / undo / toggle. Batch-level mechanics and the full pitfall list
live in CLAUDE.md — including the reach-field rule (distance field in
pixels, not a 0..1 mask) and the seeds rule (**literal integers only;
`hash()` is process-randomized and `verify` will catch it as a mismatch**).

Additional hard-won mechanics:

- Read the **actual signature in `kerros/api.py`** before using a call you
  haven't used this session (e.g. `hatch`'s `density` is a per-pixel array
  field or `None` — a scalar float crashes inside the engine).
- `paint batch new <slug>` **overwrites** `batches/NNN_<slug>.py` if it
  already exists — never re-run it to "regenerate" a draft you are editing.
- Batch exec errors are reported one-line (traceback suppressed): reproduce
  by constructing a real `Ctx` and calling the batch's `commands(ctx)` under
  `runpy` with the injected globals (`api`, `np`, `ctx`) — or read
  `kerros/session.py`'s exec path first.
- Review images are full-canvas (~2400 px, up to ~3 MB each). **Read only a
  few per turn** and end the turn after big reads — providers cap request
  size (base64 images ride in every request until context folds them), and
  a 413/content-filter failure mid-painting is almost always payload, not
  censorship.

### 4. Finish honestly

- `paint verify` at milestones and at the end: **OK = every checkpoint
  reproduced bit-exactly**; MISMATCH = a batch is nondeterministic (usually
  a non-literal seed) — fix and rebuild (below), never shrug.
- Give the human the intermediaries they asked for: per-stage PNGs come
  from checkpoints (`stages/NNN.png` via `cv2.imwrite` of the loaded
  `.npy`, clipped to 0..1); the look-decide record is `review/`.
- Write the **project README**: batch table (what / layer / what the review
  showed and the decision), reference attribution, traps hit.
- **The post-mortem is part of the method.** Before any second version in a
  fresh context, study v1 against the reference and write down: what was
  wrong (with `geometry.py` line receipts), what the reference actually
  shows, and the construction plan that fixes it. A human painter does this
  between versions subconsciously; an agent must write it down or the next
  context repaints the same mistakes. (A worked example — fox v1's study and
  the v2 it produced — is on the `fox-nov2026` branch: `projects/fox2/PILOT.md`
  and `projects/fox2/README.md`.)

### 5. Rebuilding after a determinism fix

The one-command version: `paint rebuild` replays the log and regenerates
every checkpoint + render.png from scratch; the recipe below is the
preserve-the-records variant.

Accepted checkpoints are derived state. After fixing a batch's seeds (or
any content fix that can't go on top): preserve the session record
(`review/` → `review_session/`, stage gallery → `stages_session/`,
`batches/_undone/` stays), delete `checkpoints/` + `manifest.json`,
`paint init` a fresh project dir, copy in `geometry.py` + `batches/` +
preserved records, re-accept every batch in order, `paint verify` → OK,
then swap directories. Bit-exactness beats patching history.

### 6. Forking: A/B on any decision

When a decision has two plausible continuations — a construction choice,
a palette, a fur recipe — do not wrestle the dilemma on one canvas: fork,
paint both, compare the review images, keep one. Small decisions count;
forks are mid-priced by design (too many = hard to track, too few = the
agent faces avoidable dilemmas).

The law: **forks diverge, never merge.** Paint stacking is not
commutative, so there is no canvas merge — a fork farm produces studies
and a verdict, and the loser is archived, not deleted (it is decision
memory: tried, rejected, why).

A project is its log, so forking is a file-level copy with no VCS
machinery:

    python3 tools/fork.py projects/demo_smoke projects/demo-b --up-to 003 \
        --why "tail from rump crest instead of loin dip"

- `--up-to N` keeps batches 000..N; omit it to fork at the tip. The
  truncated batches move to `batches/_undone/` in the child — the
  abandoned continuation is preserved, not deleted.
- Every fork gets a `FORK.md` (from / up-to / why / verdict). Fill in
  `verdict` when the comparison is judged; an un-archived fork with an
  empty verdict is an open loop.
- Costs: checkpoints ride along (~38 MB each) — that is the honest price
  of a fork the agent can keep painting in without a rebuild. Disk is
  reclaimed by deleting the fork project wholesale once its verdict is
  recorded (in the winner's FORK.md or the project README).

The manual equivalent, if you want to see the machinery: `cp -a SRC DST`,
then `paint undo K --project DST` (K = number of batches to drop), then
write `FORK.md`. `paint undo` already implements "fork at point N" —
truncation inside a copy *is* branching. `paint status` shows the log;
`FORK.md` shows the lineage.

## How determinism is kept

The runner neutralises the engine's four order-dependence hazards:

- **R1 — one fresh `Ink`/`Pencil` per batch.** Stroke randomness never leaks
  across batches.
- **R2 — explicit seeds.** `gouache`/`screen` require `seed=` (wrapper
  `TypeError`; the audit rejects seedless calls statically). `glaze`/`hatch`
  keep the engine default but the audit warns; `ink.line` is exempt under R1.
- **R3 — scoped engine globals.** `REACH`, `INK_REACH`, `VIGNETTE`, `DRY`,
  `SOFT`, `STREAK`, `RIM_K`, `RIM_W` and the hidden seed counter are
  snapshotted before every batch and restored after it.
- **Applied-once compositing.** An `Ink` instance / pencil key is composited
  exactly once: explicit `ctx.apply_*` marks it, batch-end auto-composite
  skips it, and a second explicit apply is a runtime error.

`accept` always executes at full pigment (visible, ghost 1.0); view state
lives only in `render.png` and review replays. `paint verify` re-renders the
whole log from scratch in a temp dir and compares every stored checkpoint
bit-exactly (`np.array_equal`).

## Layout

```
kerros/
├── SPEC.md                 normative specification
├── README.md               this file
├── CLAUDE.md               the loop protocol
├── LICENSE                 MIT + kettu-paintings attribution
├── pyproject.toml
├── kerros/
│   ├── engine.py           vendored akvarelli.py (verbatim + provenance)
│   ├── api.py              the ONLY import a batch may use (plus geometry/math/numpy)
│   ├── session.py          manifest, replay, checkpoints, audit, verify, undo
│   ├── review.py           before/after/marks check images
│   ├── cli.py              `paint`
│   └── geometry.py         example geometry helpers (hahmot.py style)
├── templates/batch_template.py
├── tools/
│   └── fork.py               project fork helper (copy + truncate + FORK.md)
├── projects/demo_smoke/    worked example (six batches, one canvas-reading ink)
│                           (the fox experiment sessions live on branch fox-nov2026)
└── tests/                  acceptance tests (§12)
```

A project contains `manifest.json`, `batches/`, `checkpoints/` (float32
`.npy`, ~38 MB each, regenerable and gitignored), `review/` (check images,
gitignored) and `render.png` (the current view).

## Experiments (the fox paintings)

Main carries only the engine and the worked example. The full experiment
record — what this machine was *built to test* — lives on the
**[`fox-nov2026`](https://github.com/mramendi/kerros/tree/fox-nov2026)**
branch:

- `projects/fox/`, `projects/fox2/`, `projects/fox3/` — three complete
  agent-painted sessions (11 / 12 / 15 accepted batches), including
  per-batch stage images, project READMEs and post-mortems.
- `PLAYBOOK.md` — the stage pipeline constitution the fox sessions ran
  under (v1.5.0, grown through four stages of after-action corrections).
- `corpus/MEMORY.md` — 52 numbered lessons (MEM-001..052): painting
  recipes, defect dictionary, reviewer-merge rules, traps, each with
  receipts.
- `projects/fox3/STAGE0..STAGE4.md` — the per-stage experiment records:
  gates, pair reviews, defects found and rejected, prediction scoring.

The branch is the same code lineage as main (no code divergence, only
additions) — `git diff main fox-nov2026 -- kerros/ tests/` is empty.

```bash
git clone https://github.com/mramendi/kerros && cd kerros
git checkout fox-nov2026        # the fox experiment archive
```

## Provenance and license

`kerros/engine.py` is a verbatim copy of
`kettu-paintings/storybook/akvarelli.py` at commit
`a55b18b260bc6a7771d57e3f6739d0470360fada`, with only a module-level
provenance comment added. Kerros adds the session/layer/review machinery; the
engine itself is unmodified (upstream quirks such as the glaze 1.6 density
clip and the missing `Ink.clear()` are kept deliberately). MIT — see
[`LICENSE`](LICENSE).

## Tests

```bash
.venv/bin/pip install pytest
.venv/bin/python -m pytest
```

Run `paint rebuild --project projects/demo_smoke` first if you cloned fresh
(the demo ships without checkpoints); the suite regenerates them into a
scratch copy itself, and honors `KERROS_TMP_DIR` for scratch placement.

The suite implements SPEC §12 items 1–10 (cross-process determinism, undo,
toggle/ghost, double-composite protection, ghost proportionality, seedless
audit, audit cases, CLI contract, ink-order safety, demo smoke). Test
projects are created under `$KERROS_TMP_DIR/kerros-tests` (default:
`<system tempdir>/kerros-tests`) so the ~38 MB checkpoints stay off the repo
checkout and, on the box, off the small root disk.
