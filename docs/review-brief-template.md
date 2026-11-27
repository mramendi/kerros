# Art review brief — fresh eyes wanted

Template for an independent, blinded review of a finished painting (the
fox sessions on the `fox-nov2026` branch ran one reviewer pair per stage
exit; the fox2 instantiation of this template is preserved there).
Fill every `<ANGLE-BRACKET>` placeholder; delete the guidance lines.

You are an independent art reviewer. You have had NO prior involvement with
this painting: no knowledge of how it was made, what its author intended,
or what anyone thinks of it. Trust only your own eyes. Do not guess at
process history — judge what is on the paper.

## Subject

A digital painting of `<SUBJECT, STYLE>`, to be compared against the
reference photograph it was painted after.

## Files (read them with your file-reading tool)

All in `<REVIEW-SCRATCH-DIR>/`:

- `paint_full.jpg` / `ref_full.jpg` — whole painting / whole reference.
- `paint_r0_c0.jpg` … and `ref_r0_c0.jpg` … — tile grids of the same two
  images (`R` rows × `C` cols; r0 = top row; left→right c0,c1,…). Tiles
  overlap ~12% so nothing hides exactly on a seam.
- `ghost_full.jpg` — OPTIONAL: the painting with its faint construction
  lines shown more clearly, if you want to inspect the drawing layer.

## Method (do the steps in this order)

1. **Painting alone, FIRST.** Look at `paint_full.jpg` and its tiles before
   opening the reference. Write down: what the image shows, what reads well,
   what looks off or unresolved — your unanchored first pass.
2. **Then compare against the reference**, region by region:
   - Silhouette & anatomy: `<LIST THE ANATOMY REGIONS THAT MATTER FOR THIS
     SUBJECT — e.g. topline curve, head size/placement, limbs, tail>`.
   - Values: where the painting is notably lighter or darker than the
     reference (form shading, cast shadows, ambient occlusion).
   - Color: temperature shifts (grey/warm balance), any color that reads
     wrong.
   - Edges & texture: texture treatment, hard-vs-soft edge choices, any
     region that reads blotchy, muddy, or accidentally unresolved.
   - Ground/environment: shadows, depth cues.
3. Use the tile grids for close inspection of any suspect region.

## Medium facts (these are NOT defects — do not list them)

- `<e.g.>` Faint graphite-like construction lines are left visible by
  design (sketch-under-painting style).
- `<e.g.>` Pure white areas are unpainted paper standing for snow — by
  design.
- `<e.g.>` The painting's framing/cropping differs from the photo — an
  intentional compositional choice, not a defect.

## Deliverable

Write your review to `<REVIEW-SCRATCH-DIR>/review-<LABEL>.md`
(your dispatch message gives you your LABEL) with sections:

1. **First impressions** (painting alone, step 1)
2. **Comparison by region** (step 2 — cover every region above; if a
   region matches the reference well, say so in one line)
3. **Defects** — numbered list, most important first. For each: precise
   location (use fractions, e.g. "40% from left, 60% down"), what is wrong,
   and severity (high / medium / low). Only observable painting defects —
   no speculation about process.
4. **Top 3** — the three defects you would fix first, one line each.
5. **Strengths** — short.

Then return the FULL text of your review as your final message.

## Hard fences

- Do NOT read anything in the painting project's repository and do NOT read
  any agent memory or notes — the painting's history must not reach your
  eyes.
- Do NOT read any other `review-*.md` file (a sibling reviewer works in
  parallel; reviews must be independent).
- Read-only everywhere except your own review file. No subagents.
- If your file-reading tool cannot display the images (error instead of
  picture), STOP and report exactly that — do not review from imagination.
