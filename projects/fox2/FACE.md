# FACE.md — fox2 face phase relay — WORKER BRIEF

You are the face-phase painter for fox2 (kerros). Fresh context: this file +
repo docs are your whole spec. Read first: `/srv/ssd/repos/kerros/CLAUDE.md`
(loop protocol + §9 pitfalls), then `/srv/ssd/repos/kerros/projects/fox/batches/006_face.py`
(v1's tuned face recipe — your source recipe; it carries two undos of
tuning: its first attempt had ring-eyes and a floating nose). Your project
root: `projects/fox2` (run paint from `/srv/ssd/repos/kerros`).

## State (do not redo)
9 accepted batches, verify OK 9/9: underdrawing 000-002, snow 003, coat
004/005/007, socks 006, fur 008. Next batch index is 009. Reviews show
accepted truth at full pigment. The fox2 head sits at canvas ~(1740-2115,
300-680) — see `projects/fox2/geometry.py` (docstring = measured landmarks;
`eye_l/eye_r/nose/muzzle/head/ear_l/ear_r/muzzle_white/bib` masks exist).

## Your batch: `009_face` (ONE batch, layer `face`)
Adapt v1's 006_face.py — SAME structure and recipe logic (amber iris
glazes under ink, pupil fills offset toward the nose, FILLED nose blob,
lid-arc eyes with corners open, converging tear marks, nose rim, anchored
W mouth, OUTER ear rims, whisker follicle dots, cheek ticks, one `dark`
ink + one `brown` ink with set_ink_reach scoped to the head zone). Keep
v1's colors/ops/widths and its literal-seed SCHEME (271-279 glazes, 280+
ink lines — renumber only where you add/remove lines; keep them literal,
never `hash()`). Do not redesign the recipe.

Port EVERY coordinate from v1's head frame to fox2's head frame (v1 head:
center ~(1815,315), eyes y~308-312, nose ~(1850,428); fox2 head: center
~(1927,470), eye masks at (1845,498)/(1983,500), nose mask at (1929,611)).
The clean way: compute the v1->fox2 affine offset ONCE (fox2 head center
minus v1 head center) and apply it to every v1 coordinate, THEN nudge to
match fox2's measured masks (eye/nose/muzzle masks win over blind offsets —
the eye/nose fills must sit inside fox2's eye_l/eye_r/nose masks).
fox2-specific geometry facts: the face is nearly FRONTAL (v1's was 3/4) —
keep both eyes the same size, mirror the lid-arc tilts symmetrically
(fox2: tilt ~ +-0.15), tear marks converge toward the nose junction
(~(1929,590)), the muzzle is short and frontal (whisker dots on the
muzzle_white area around (1929,560-620)), the mouth anchors at the nose
bottom (~(1929,640)) with a soft W, ear rims run the OUTER edges of
fox2's ear triangles (outer_l corner ~(1710,395), apex ~(1769,206),
inner base ~(1829,381); outer_r corner ~(2045,372), apex ~(2085,220),
inner base ~(2172,385) — v1 lesson: NO slits through the ear middle).

Mechanics:
- `ctx.set_ink_reach(zone)` before ink work, `ctx.set_ink_reach(None)`
  after; zone = union of head/neck/bib/muzzle_white/ear masks exactly as
  v1 does.
- `arc()` helper: copy v1's verbatim (open arc on a rotated ellipse).
- Glazes: literal seeds; hatch/ink lines as v1 (ink.line seed optional —
  v1 passes literal ones; keep that).
- One ink instance per group (dark, brown), ONE apply per instance.
- `paint batch new face` refuses an existing slug (delete your own draft
  first). Never re-run it over a draft you are editing.
- Imports: kerros.api, kerros.geometry, project geometry, numpy, math.

## The loop
audit -> accept -> READ the three printed review PNGs -> self-judge: eyes
read as alert lid-arc eyes with amber (NOT ring-eyes), nose is a filled
dark blob seated on the muzzle (NOT floating), tear marks converge,
ear rims on outer edges only, whisker/cheek ticks on the white, nothing
outside the ink-reach zone. Structurally wrong -> `paint undo 1 --project
projects/fox2`, fix, re-accept — max ONE redo. `paint verify` OK -> STOP.

## Do NOT
No gouache/screen (light phases), no pencil, no fur, no geometry edits to
entries used by accepted batches (append-only), no FORK.md, no git, no
other projects.

## Report (final message, first line STATUS)
STATUS: done | questions | blocked; element inventory (element/coords/
seed one line each); what the reviews showed; redo or not; review image
paths (absolute); verify result.
