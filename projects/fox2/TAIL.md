# TAIL.md — fox2 sparkle/light/polish relay — WORKER BRIEF

You are the final-phase painter for fox2 (kerros). Fresh context: this
file + repo docs are your whole spec. Read first:
`/srv/ssd/repos/kerros/CLAUDE.md` (loop protocol + §9 pitfalls), then the
three source recipes: `/srv/ssd/repos/kerros/projects/fox/batches/007_sparkle.py`,
`008_light.py`, `009_polish.py` (v1's tuned tail phases). Your project
root: `projects/fox2` (run paint from `/srv/ssd/repos/kerros`).

## State (do not redo)
11 accepted batches, verify OK 11/11: underdrawing 000-002, snow 003, coat
004/005/007/010, socks 006, fur 008, face 009. Next batch index is 011.
Reviews show accepted truth at full pigment. The painting currently reads:
fox blocked in with coat/fur/face; tail seated; whites warmed.

## Three batches, in order (ONE batch each: sparkle, light, polish)

### 1. `011_sparkle` (layer `sparkle`) — gouache whites, LAST light-in
Adapt v1's 007_sparkle.py: same gouache structure, same colors/ops, same
literal seed scheme (301+). Port coordinates to fox2:
- forehead snow crust: fox2's `brow_snow` mask EXISTS (measured) — use it
  instead of v1's `forehead_snow`.
- eye glints: tiny dots upper-left of each PUPIL — fox2 pupils sit at
  (1850,504)/(1978,506); glints at ~(1846,500)/(1974,502), 3.0x2.5 blur 0.8.
- nose glint: fox2 nose center (1929,611) -> glint ~(1927,606), 2.5x2.0.
- back flecks: fox2's topline runs (1407,127)->(1230,95)->(1027,177);
  place 4-5 flecks ALONG it (sample those points, r 8-11, op 0.55, snow
  color (0.93,0.94,0.96) as v1).
- gouache REQUIRES literal seed= (audit ERROR otherwise).

### 2. `012_light` (layer `light`) — screen passes ONLY, nothing darkens
Adapt v1's 008_light.py: same three-pass structure/colors/ops/seed scheme
(311+). Port regions to fox2:
- warm back band: `coat * np.clip((420.0 - Y) / 240.0, 0, 1)` — fox2's
  topline is higher: use (360.0 - Y) / 260.0.
- cool belly lift: v1 (Y-560)/260 -> fox2 (Y-560)/280 (fox2 belly ~y900).
- tail rim: v1 used `tail_saddle` — STALE in fox2 (v1 coordinates, do NOT
  use). Use `m["saddle"] * m["tail"]` (fox2's measured saddle mask).
- `Y` is an injected global (v1's accepted batch uses it bare). `screen`
  REQUIRES literal seed=.

### 3. `013_polish` (layer `polish`) — dissolve the bib circle, seat the head
Adapt v1's 009_polish.py: same two-move logic (soft cool throat shadow +
two low-op hatch passes crossing the bib boundary). Port to fox2:
- throat shadow: use fox2's MEASURED `throat_seat2` mask (v1's
  `throat_seat` is STALE in fox2's geometry — never reference it), same
  glaze color/op/edge_w, seed 131.
- bib boundary hatches: v1 used `bib_ring` (stale in fox2). fox2's bib is
  bigger/frontal: build the band the distance-field way IN THE BATCH:
  `band = np.clip(1.0 - np.abs(distance_field(m["bib"]) - 16.0) / 16.0, 0, 1)`
  (import distance_field from kerros.geometry), two hatch passes with v1's
  angles/spacing/widths/seeds 132/133 and colors/ops (0.62,0.48,0.44) 0.28
  and (0.70,0.58,0.52) 0.22.
- If v1's 009_polish.py has more moves after the two inks, port them only
  if their masks exist in fox2's geometry with fox2-appropriate placement;
  otherwise SKIP them and say so in your report.

Mechanics: gouache/screen REQUIRE literal seeds; hatch density NEVER
passed (scalar crashes); one ink instance per group, ONE apply per
instance; `paint batch new <slug>` refuses existing slugs; imports
kerros.api / kerros.geometry / project geometry / numpy / math only.

## The loop (per batch, in order)
audit -> accept -> READ the three printed review PNGs -> self-judge:
sparkle = crisp glints ON pupils/nose, flecks on the topline, crust on
the brow; light = warm upper / cool lower lift visible but subtle, NO new
dark marks anywhere; polish = bib edge dissolves into fur, head seated by
the throat shadow. Structurally wrong -> `paint undo 1 --project
projects/fox2`, fix, re-accept — max ONE redo per batch. After 013:
`paint verify` (must be OK), STOP.

## Do NOT
No pencil/stroke work, no geometry edits to entries used by accepted
batches (append-only if you must), no FORK.md, no git, no other projects.

## Report (final message, first line STATUS)
STATUS: done | questions | blocked; per batch: element inventory (one line
each) / what the reviews showed / redo or not; review image paths
(absolute); verify result.
