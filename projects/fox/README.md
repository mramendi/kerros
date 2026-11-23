# Fox — a Kerros test painting

A red fox in snow, painted with the kerros incremental loop as its first
real-session test — in honour of **kettu** (Finnish for "fox"), the repo
this engine was vendored from.

**Reference:** ["Portrait of a red fox in Rautas fjällurskog (cropped)"](https://commons.wikimedia.org/wiki/File:Portrait_of_a_red_fox_in_Rautas_fj%C3%A4llurskog_(cropped).jpg)
by **ClaudiaTen**, Wikimedia Commons, **CC BY-SA 4.0** — red fox in
Rautas fjällurskog nature reserve, Sweden, 2022-11-26. The photo itself
is NOT committed (kept in `reference/`, git-ignored; 6.8 MB); the
painting is an original watercolor-style interpretation of it.

## What the session did (the point of the demo)

Eleven accepted batches, painted the human way — look, decide, then
either undo or paint the next batch on top. **Nothing was ever rewritten
in place**; every decision is in the log.

| # | batch | layer | story |
|---|-------|-------|-------|
| 000 | underdrawing v2 | underdrawing | v1 had a lollipop canopy-head and a crossing tail — **undone** after reading the marks overlay; v2 grounded the proportions |
| 001 | drifts | snow | four snow-shadow pools + belly cast shadow. First version used `hash(name)` seeds — **`paint verify` caught the nondeterminism**, fixed with literal seeds and a full rebuild |
| 002–003 | body, coat_done | coat | glaze-built orange block-in; ears had been missed in 002, welded + bellied in 003 — additions on top, no undo |
| 004 | socks v2 | socks | v1's legs were black puddles floating off the body — **undone**; v2 painted continuous thigh→paw tone; saddle/tips/rump re-appeared bit-identically from the same seeds |
| 005 | fur | coat | ~40k hair strokes in four hatched ink passes — one line of code, thousands of marks (the kettu trick) |
| 006 | face v2 | face | v1 gave cartoon lollipop eyes and a floating heptagon nose — **undone**; v2 rebuilt with lid arcs, filled nose, converging tear marks |
| 007 | sparkle | sparkle | gouache: eye glints, snow flecks on the spine, forehead crust |
| 008 | light | light | screen-only passes; nothing new darkens |
| — | (view state) | — | `layer toggle underdrawing --ghost 0.18` — the faint-pencil trick |
| 009 | polish | polish | fur hatching across the bib boundary (dissolving its hard circle) + throat shadow seating the head |

## Directory map

- `batches/` — the accepted score, append-only truth; `_undone/` holds the
  three discarded attempts (kept deliberately — part of the record)
- `geometry.py` — named masks transcribed from the reference (with the
  frozen-entry discipline: entries used by accepted batches never move)
- `stages/` — full-canvas PNG after each accepted batch (010_… in
  `stages_session/` numbering matches review images)
- `review_session/` + `stages_session/` — the pre-rebuild session record
  (including the hash-seeded v1 of the drifts), kept for the demo story
- `checkpoints/`, `review/` — regenerable, git-ignored (the log is the truth)
- `render.png` — the final view (pencil ghosted to 0.18)

## Re-verify

```sh
.venv/bin/paint verify          # from the repo root: ~bit-exact replay of all 10 checkpoints
```

## Known engine traps this session surfaced

1. `set_reach(F)` wants a distance field in pixels, not a 0..1 mask
   (use `geometry.distance_field`; the wrapper warns on mask-shaped input).
2. `hash(str)` is process-randomized — never seed from it; verify catches it.
3. `hatch(density=…)` must be an array field or `None`, not a scalar float.
