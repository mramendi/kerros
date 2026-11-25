# fox2 — red fox in snow, second version (fork-farm pilot)

Second version of the fox. Painted by the composite-painter pilot
(2026-11-25): underdrawing as a 3-way fork farm, washes as a phase relay.
Method + post-mortem that shaped v2: agent-mem `notes/drawing-fox.md`
(v1 defects: no haunch, one unattached hind leg, tail root in a back dip)
and `notes/drawing-kerros.md` (process).

## Reference

"Portrait of a red fox in Rautas fjällurskog (cropped)" by ClaudiaTen,
Wikimedia Commons, CC BY-SA 4.0 —
https://commons.wikimedia.org/wiki/File:Portrait_of_a_red_fox_in_Rautas_fj%C3%A4llurskog_(cropped).jpg
Local copy: `reference/red_fox_rautas.jpg` (3459x2292, 6.8 MB) —
**git-ignored (`projects/*/reference/`), kept local only; attributed here by
URL.** Re-download from the Commons URL if missing.

Measured landmarks (original photo px) live in the `geometry.py` docstring:
one back arc, apex = shoulder crest (1694,161); tail root on the arc's left
slope ~(1350,300); socks (2409,1807)/(2685,1742)/(2980,1623)/(1546,1678);
eyes (2738,846)/(2973,848); nose (2880,1037). Pose is a NEAR-FRONTAL 3/4 —
the v1 post-mortem's "rump is the second high point" claim was a side-profile
misread and is corrected here.

## Pilot structure

- `fox2` (this dir): the CANON painting (14 batches, verify 14/14 after the
  final gate). Structure: shared 000_heads → fork farm decided the body
  construction → phase relays painted washes/fur/face/tail phases, each
  phase a fresh worker context adapting fox v1's tuned recipes from a
  written brief (WASHES.md / FUR.md / FACE.md / TAIL.md), each phase
  gated by the orchestrator against the reference.
- `studies/`: the fork farm's decision memory (FORK verdicts + loser
  after-images).
- Final state: 14 accepted batches, `paint verify` OK 14/14 bit-exact,
  underdrawing ghosted 0.18 in view. imperfections left honestly: slightly
  droopy eye read, literal throat-shadow oval, faint haunch disc edge —
  the "trying to learn" character the controller asked to keep.

## Batches

| # | batch | layer | what / decision |
|---|-------|-------|-----------------|
| 000 | heads | underdrawing | shared head block (skull, cheeks, ears, eye/nose guides). First attempt had eye/nose coords from a mislabeled dark-blob pass (ear rims read as eyes) — caught by landmark overlay before forking; undone, re-measured, re-accepted. |
| 001 | body | underdrawing | WINNER of the 3-way fork farm (contour-first silhouette, from fork fox2-c; runners-up A/B in `studies/` with FORK verdicts). |
| 002 | tail_edges | underdrawing | gate fix-forward: `tail_top` was the tail's SPINE (worker A's catch), so the band read ~half measured width; added true upper edge + tip cap. |
| 003 | drifts | snow | 4 cool pools (3 drifts + under_shadow), warm reflection on drift_right; snow stays paper. |
| 004 | coat | coat | sienna base + pooled body darks + red head/neck + grey-brown tail (v1 recipe, seeds 201–206). |
| 005 | coat_done | coat | ears + dark inners, neck bridge, throat pooling, belly contact (seeds 211–217). |
| 006 | socks | socks | leg darks/paw tips cut with (1−bib) after redo #1 (first accept crossed the white bib); saddle, ear tips, grizzled haunch. |
| 007 | saddle_bridge | coat | washes-gate fix: the photo's grizzle is ONE mass withers→back→tail-top; also seats the tail root (19k px of paper gap filled) — v1's unseated-tail defect class caught at this gate. |
| 008 | fur | fur | 5 hatch passes (v1's 4 tuned passes, seeds 241–244, radian-angle quirk kept + haunch-softening 5th pass seed 245 breaking the disc edge). |
| 009 | face | face | lid-arc eyes + amber/pupils, filled nose, converging tear marks, outer ear rims, W mouth, whisker/cheek ticks. Worker used TWO redos (rim placement: painted mask wins over pencil guide). |
| 010 | tone_whites | coat | face-gate fix: face whites were stark paper (washes-gate misjudgment — gate values change as layers stack); light cream glaze, pre-light. |
| 011 | sparkle | sparkle | brow crust, eye/nose glints, 5 back flecks. Redo #1: 4/5 flecks sat on bare paper at guide coords — reseated on the painted edge. |
| 012 | light | light | 3 screen passes (warm back, cool belly, tail rim); verified 0 px darkened. |
| 013 | polish | polish | throat shadow (measured throat_seat2) + two low-op hatches dissolving the bib edge. |

## Known traps this project surfaced (beyond kerros CLAUDE.md §9)

1. **Stale v1-copied masks**: `throat_seat`/`bib_ring`/`neck_bridge`/
   `tail_saddle`/`rump_zone`/`ear_inner_*`/`belly_line` in fox2's geometry
   still carry v1 COORDINATES (copied for structure, never re-measured).
   They are frozen (append-only law) and must not be referenced — fox2
   entries derived at need: `saddle`, `root_bridge`, `throat_seat2`.
2. **An "edge" stroke path must be offset ~half the band width from its
   spine** — `tail_top` (a spine) drawn as an edge made the tail read
   half-width (caught by worker A, fixed in 002).
3. **Wash masks must overlap at appendage roots** — contour lines can share
   a point while their WASH masks leave a paper gap (007's 19k px).
4. **Review image numbering = manifest review_round, not batch index** —
   it diverges from batch numbers after any undo (batches 006-013 review as
   rounds 008-018 here). Use the paths `accept` prints.
5. **`marks` review images only show DARKENING** — gouache/screen batches
   show byte-identical before/marks; judge lighten-only batches from
   `_after` (or measure ΔL as the 012 worker did).
6. **Gate AFTER dependent phases when values are in question**: the face
   whites passed the washes gate as "correct paper" and failed the face
   gate as "stark, fragmenting" once features gave them context.
7. **Fresh `paint init` creates no `stages/`; `cv2.imwrite` fails silently
   on missing dirs** — mkdir before writing gallery images.
8. **`__pycache__` staleness bites probes too**: geometry edits + a warm
   pycache served old masks to an inline probe (KeyError confusion);
   `rm -rf projects/*/‥pycache__` before importing geometry in probes.

## Gate record (2026-11-25)

- A (raw polylines, v1 grammar): anatomy right, lines lumpy — archived.
- B (mass rings + catmull): rings boxy (orchestrator's ring authoring, not
  the idea) — archived.
- C (contour-first): winner — one continuous silhouette matching the
  reference's near-frontal 3/4 read. Became this project's log (adopted by
  file copy; verify 3/3 bit-exact after adoption).
- Post-mortem correction: the photo is NOT a side profile — the back is ONE
  arc (shoulder crest apex); "rump as second high point" was a v1 misread.
