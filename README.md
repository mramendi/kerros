# Kerros

Incremental, layered painting for agents: a deterministic session runner over
the unmodified watercolour engine from
[kettu-paintings](https://github.com/mramendi/kettu-paintings) (`akvarelli.py`,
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
OpenCV). The venv is local and not committed.

```bash
cd kerros
python3.13 -m venv .venv
.venv/bin/pip install -e .
.venv/bin/paint --version
```

`paint` lives at `kerros/.venv/bin/paint`; no shell-profile changes are made.

```bash
paint init projects/my_painting                 # canvas pinned 2400x1350
paint --project projects/my_painting batch new sky
#   edit batches/000_sky.py (one region, one intent, explicit seeds)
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
├── projects/demo_smoke/    worked example (six batches, one canvas-reading ink)
└── tests/                  acceptance tests (§12)
```

A project contains `manifest.json`, `batches/`, `checkpoints/` (float32
`.npy`, ~38 MB each, regenerable and gitignored), `review/` (check images,
gitignored) and `render.png` (the current view).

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

The suite implements SPEC §12 items 1–10 (cross-process determinism, undo,
toggle/ghost, double-composite protection, ghost proportionality, seedless
audit, audit cases, CLI contract, ink-order safety, demo smoke). Test
projects are created under `/srv/ssd/tmp/opencode/kerros-tests` so the ~38 MB
checkpoints stay off the small root disk.
