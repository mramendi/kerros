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

- `fox2` (this dir): shared root. Batch 000_heads (identical in all forks).
- `fox2-a`, `fox2-b`, `fox2-c`: forks at 000, painting batch 001 under three
  construction grammars (see each FORK.md `why`). Winner becomes the canon;
  its 001 continues to washes as a phase relay. Losers archived with
  verdicts in their FORK.md (decision memory).
- `PILOT.md`: the workers' brief (shared spec for the farm).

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

## Gate record (2026-11-25)

- A (raw polylines, v1 grammar): anatomy right, lines lumpy — archived.
- B (mass rings + catmull): rings boxy (orchestrator's ring authoring, not
  the idea) — archived.
- C (contour-first): winner — one continuous silhouette matching the
  reference's near-frontal 3/4 read. Became this project's log (adopted by
  file copy; verify 3/3 bit-exact after adoption).
- Post-mortem correction: the photo is NOT a side profile — the back is ONE
  arc (shoulder crest apex); "rump as second high point" was a v1 misread.
