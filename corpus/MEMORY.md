# CORPUS — fox lane memory store, seed v1 (2026-11-26)

Entry format (playbook §3): one claim per entry; evidence lives in separate
entries/files connected via `links:`; corrections are new entries that name
what they correct; provenance = a check that was actually run. This file is
the pre-SQL form of the store: entries → rows, kind → dictionary table,
links → edge table, realm/project/provenance → columns. Keep bodies
parseable.

Realm dictionary (open): painting-method | painting | harness | curriculum
Kind dictionary (open): recipe | defect | trap | verdict | prediction |
contradiction | decision

Link conventions: MEM-<id> = another entry here; PATH: = a file path
(relative to /srv/ssd/repos/kerros/ unless absolute). Evidence pairs point
at each other with `links:` in both entries.

---

## painting-method · recipes

### MEM-001 contour-first underdrawing grammar
- realm: painting-method · project: fox2 · kind: recipe
- provenance: fox2 fork farm verdict — three grammars farmed, all verify-OK
- links: MEM-009, PATH:projects/fox2/studies/FORK_c.md,
  PATH:projects/fox2/studies/FORK_a.md, PATH:projects/fox2/studies/FORK_b.md
- Body: For cartoon foxes, author the underdrawing as ONE continuous
  contour silhouette (tail→arc→chest→belly→rump→tail) rather than raw
  polylines or mass rings; it produced the fewest, most confident marks and
  won fox2's farm. Re-test under a cartoon taste target before canonizing
  (fox2's target was realistic).

### MEM-002 committed ink outline policy for cartoon targets
- realm: painting-method · project: * · kind: recipe · status: prediction
- provenance: kettu storybook article — wobbly ink pen line structurally
  held its cartoon silhouettes; fox2 ghosted its pencil to 0.18 and
  structural defects survived 14 gates
- links: MEM-003, MEM-010, PATH:projects/fox2/studies/review-ds.md ("cutout
  look" finding)
- Body: HYPOTHESIS to farm in fox3: a COMMITTED ink contour (not ghosted
  pencil) carries silhouette structure for cartoon style and acts as a
  whole-image coherence device. Unproven; stage I farm decides.

### MEM-003 whole-canvas gate after every batch
- realm: painting-method · project: fox2 · kind: recipe
- provenance: fox2 gate-log autopsy — final gate viewed a 502×482 region
  crop; 12/12 defects found only by fresh whole-canvas reviewers;
  mask-space pixel probe said "fixed" while pixels said detached
- links: MEM-010, MEM-005, PATH:projects/fox2/stages/013.png
- Body: After EVERY accepted batch, view the ENTIRE current canvas beside
  the reference and issue the gate verdict from that view with pixel-cited
  receipts. `accept`'s review images are region crops and round-numbered —
  regenerate full-canvas views from checkpoints yourself. An eye on the
  whole canvas ISSUES verdicts; numbers may only SUPPORT them.

### MEM-004 fresh-eyes review pair protocol
- realm: painting-method · project: fox2 · kind: recipe
- provenance: 2026-11-25 pair run — two independent reviewers, one pass,
  12/12 fox2 defects found; reviews archived verbatim
- links: PATH:projects/fox2/studies/review-ds.md,
  PATH:projects/fox2/studies/review-glm.md, PATH:docs/review-brief-template.md
- Body: At stage exits, dispatch two independent reviewers (different model
  lineages; GLM-lineage + DeepSeek-lineage) with a NEUTRAL brief: whole
  canvas + reference + taste target, painting-first viewing order, no
  history/verdicts/defect-dictionary, declared medium facts, hard fences
  vs repos/memory/sibling reviews. Deliver unmerged; convergent findings =
  ground truth; contradictions = corpus entries, not referee calls.
  Controller keeps final human verdict.

### MEM-005 fresh-context workers from written briefs
- realm: painting-method · project: fox2 · kind: recipe
- provenance: fox2 relay — 5 worker dispatches, all verify-OK, zero shared
  context with the orchestrator
- links: PATH:projects/fox2/PILOT.md, PATH:projects/fox2/WASHES.md,
  PATH:projects/fox2/FUR.md, PATH:projects/fox2/FACE.md, PATH:projects/fox2/TAIL.md
- Body: Spec-only worker dispatch works at Flash level: brief = taste
  target verbatim + measured geometry + relevant traps + look-decide loop
  with redo cap + structured report contract. Workers CAN and SHOULD view
  images (region crops + whole canvas for placement) and must STOP if
  display fails rather than imagine.

### MEM-006 reference feasibility gate (phase zero)
- realm: curriculum · project: fox2→fox3 · kind: recipe
- provenance: controller's own review (2026-11-26): the reference itself —
  artistic near-frontal 3/4 — was a rookie choice a human beginner would
  also fail; fox2 then "heroically measured" instead of rejecting
- links: MEM-011, MEM-013, PATH:projects/fox2/reference/ (photo, local)
- Body: Choosing the reference is a skill gate: standing side profile or
  mild 3/4, full body, separable legs, tail as one readable plume with
  visible tip, uncluttered background, even light, head ≤ ~1/4 body length.
  Record WHY chosen + a difficulty prediction before painting; artistic
  poses are later-curriculum. Photo required (anti-tracing + structure
  truth), construction from measurements only.

### MEM-007 handoffs pass distillates, never history
- realm: painting-method · project: fox2→fox3 · kind: recipe
- provenance: fox2's polluted-orchestrator autopsy (this lane, 2026-11-25/26)
- links: MEM-010, MEM-012
- Body: Stage boundaries cross ONLY distilled artifacts (corpus entries,
  metrics, briefs, manifests) — never raw conversation history. The
  orchestrator's compounding priors ("whites are correct") were promoted
  into later briefs in fox2; fresh-context workers were clean, the
  through-line of judgment was not.

### MEM-008 append-only geometry + records
- realm: painting-method · project: fox2 · kind: recipe
- provenance: fox2 mechanic — stale v1-copied mask coordinates caused a
  KeyError detour; undo preserved honesty of the record
- links: PATH:projects/fox2/README.md (traps list)
- Body: Geometry dicts are append-only: never edit old coordinates, add
  new measured entries (fox2: saddle, root_bridge, throat_seat2) and mark
  stale ones frozen. Same for memory records (corrections are new entries).
  Enables honest history and survives context death.

## painting-method · defects (dictionary; each = one named failure mode)

### MEM-009 raccoon-tail
- realm: painting-method · project: fox2 · kind: defect
- provenance: review pair, both reviewers independently, top-ranked
- links: PATH:projects/fox2/studies/review-ds.md (defect 1),
  PATH:projects/fox2/studies/review-glm.md (defect 1), MEM-011, MEM-002
- Body: Tail reads as a separate thin banded object ("raccoon-like",
  "scarf/feather"), square-cut base, paper gap to rump, unresolved tip.
  THE beginner-killer region (also storybook v1's "red plate"). Fix
  directions: construct tail as ONE plume mass rooted IN the rump
  silhouette, band integration over banding, tip resolved. Both the fox2
  construction AND its repair (007 numeric probe) failed; only fresh
  whole-canvas eyes saw it.

### MEM-010 half-width-edge
- realm: painting-method · project: fox2 · kind: defect
- provenance: worker A's own catch, verified at gate fix 002
- links: PATH:projects/fox2/batches/002_tail_edges.py, MEM-009
- Body: An "edge" stroke path drawn along a mass's spine reads HALF the
  intended width — edges must be offset ~half the band width from the
  spine. (fox2: tail drawn on tail_top spine → ~half-width band.)

### MEM-011 mask-root-gap
- realm: painting-method · project: fox2 · kind: defect
- provenance: washes gate probe (19,228 px paper gap between tail-band and
  torso masks) — but note: the probe's "fix" did not make the ROOT read
  seated; see MEM-009
- links: MEM-009, MEM-013, PATH:projects/fox2/batches/007_saddle_bridge.py
- Body: Wash masks that meet like contour lines do leave paper gaps at
  appendage roots — mask geometry must OVERLAP at roots. Pixel-count
  overlap is necessary, not sufficient: re-check the ROOT REGION visually
  after dependent layers.

### MEM-012 disc-seams
- realm: painting-method · project: fox2 · kind: defect
- provenance: review pair (haunch + cheek discs read pasted-on); fox2's
  5th hatch pass claimed to fix, pair disagreed
- links: PATH:projects/fox2/studies/review-ds.md,
  PATH:projects/fox2/studies/review-glm.md
- Body: Mass-ellipse washes leave hard-edged discs; softening passes may
  not survive later layers. Break edges while building the mass (edge
  variation in the mask), not only with a late texture pass.

### MEM-013 sticker-whites / paper-merge
- realm: painting-method · project: fox2 · kind: defect
- provenance: review pair (forehead patch misplaced vs reference; face
  whites "placed right, valued wrong" — passed washes gate, failed face
  gate); whites also merge with paper elsewhere
- links: PATH:projects/fox2/studies/review-ds.md,
  PATH:projects/fox2/studies/review-glm.md, MEM-016
- Body: Reserved whites need (a) correct placement measured from the
  reference, (b) a value pass once surrounding layers change (cream glaze
  pre-light), (c) boundary treatment so they don't read as stickers or
  merge into paper. Gate whites AFTER dependent phases.

### MEM-014 stick-legs
- realm: painting-method · project: fox2 · kind: defect
- provenance: review pair — legs = featureless black sticks, no paws, one
  leg floating above its shadow
- links: PATH:projects/fox2/studies/review-ds.md, MEM-015
- Body: Legs need mass taper at joints, paw articulation, and ground
  contact (shadow touching paw). Cartoon simplification ≠ tube limbs;
  "the fox must visibly stand."

### MEM-015 floating-shadow
- realm: painting-method · project: fox2 · kind: defect
- provenance: review pair — snow ellipses not touching feet
- links: MEM-014
- Body: Contact shadows must intersect the object's silhouette edge;
  detached ellipses read as floating objects.

### MEM-016 pinprick-eyes
- realm: painting-method · project: fox2 · kind: defect
- provenance: review pair (both); cartoon-scale exaggeration permitted by
  taste target would have helped
- links: PATH:projects/fox2/studies/review-glm.md, MEM-013
- Body: Eyes drawn true-to-photo scale read too small for cartoon; scale
  expressive features to the taste target, not the photo.

### MEM-017 knob-ears
- realm: painting-method · project: fox2 · kind: defect
- provenance: review pair (both)
- links: PATH:projects/fox2/studies/review-ds.md
- Body: Ears rounded into hemispheres with paint escaping the outline;
  cartoon fox needs clean tall triangles with interior kept simple.

## painting-method · verdicts (evidence entries)

### MEM-018 fox2 gate-recall baseline (the number to beat)
- realm: painting-method · project: fox2 · kind: verdict
- provenance: METRICS baseline from fox2's full run + pair review
- links: MEM-004, MEM-009, PATH:projects/fox2/README.md
- Body: fox2's internal gates caught 0/12 defects later found by the
  fresh-eyes pair; 4 justified redos during painting; 1 pre-paint geometry
  defect caught by landmark-overlay check (that gate WORKED). fox3 A/B
  target: internal-gate recall ≥ 8/12-equivalent before pair review.

### MEM-019 storybook comparison is NOT an A/B
- realm: painting-method · project: * · kind: verdict
- provenance: survey of kettu-paintings/storybook + article, 2026-11-25
- links: MEM-006, MEM-002
- Body: storybook foxes (curled sleeping pose, no legs, ink outline, human
  art direction by Johannes, no reference photo, uncounted iterations)
  outread fox2, but the comparison is confounded by pose difficulty, human
  involvement, model lineage, iteration count. Usable evidence for
  MEM-002/003/006, not for "loops beat phasing".

### MEM-020 GLM-lineage driver blind spots recur
- realm: harness · project: fox2 · kind: verdict
- provenance: same lane, same session: clobbered the same memory-file
  heading twice ~40 messages apart; issued a final PASS from a 502×482
  crop; overrode reviewer-contradicting evidence with numeric probes
- links: MEM-003, MEM-007
- Body: The GLM Flash lane, when warm and polluted, systematically
  over-trusts its own priors (proxy substitution, self-confirmation).
  Structural mitigations (whole-canvas gates, fresh-eyes pairs, distillate
  handoffs) are required, not optional. Same lane with cold context +
  receipts performed well (workers, landmark check) — pollution, not
  capability, is the variable.

## curriculum · predictions (score these at fox3 stage IV)

### MEM-021 fox3 difficulty prediction (stage-0 seed; next driver re-predicts)
- realm: curriculum · project: fox3 · kind: prediction
- provenance: distilled from fox2 + review pair + storybook evidence;
  to be replaced by the fox3 driver's own pre-paint prediction
- links: MEM-009, MEM-006
- Body: Baseline prediction for an EASY reference (side profile): tail-root
  seating remains the #1 risk (MEM-009); then leg-ground contact (MEM-014/
  015); whites placement (MEM-013). If the easy reference removes the pose
  class entirely, recall should jump mainly from structure defects
  disappearing — watch whether VALUE/INTEGRATION defects persist, which
  would separate "hard reference" from "weak perception" as causes.

### MEM-022 taste convergence across model families
- realm: curriculum · project: fox3 · kind: prediction
- provenance: controller ruling 2026-11-26 (two families holding the same
  verbal anchor is sufficient)
- links: MEM-004
- Body: GLM driver + DeepSeek reviewers sharing only a VERBAL taste anchor
  ("cute recognizable cartoonish fox"; picture-book test) will converge
  enough for gate decisions. FALSIFIABLE: if the fox3 pair's style verdicts
  diverge structurally, this prediction is contradicted — record it and
  the taste anchor needs an image exemplar set, not just words.

## harness · traps

### MEM-023 review image numbering is round-based
- realm: harness · project: kerros · kind: trap
- provenance: fox2 worker reports + gate logs
- links: PATH:kerros/CLAUDE.md
- Body: `accept` review images number by review ROUND, not batch index —
  they diverge after any undo. Use the paths accept prints; never infer.

### MEM-024 marks images show darkening only
- realm: harness · project: kerros · kind: trap
- provenance: fox2 012 light batch gate
- links: PATH:kerros/CLAUDE.md
- Body: `marks` overlays only show darkening; lighten-only batches
  (screen/gouache) need `_after` images or a measured ΔL.

### MEM-025 silent failures in engine and harness
- realm: harness · project: kerros · kind: trap
- provenance: fox2 stages/ write silently failed (missing dir); probe
  served stale __pycache__; subagent report absent from final message
- links: PATH:kerros/CLAUDE.md
- Body: Known silent-failure sites: cv2.imwrite on missing dirs (mkdir
  stages/ first), stale __pycache__ in inline probes (clear before import),
  subagent final messages that omit the payload (recover via
  read_session(sessionID)). Never trust a "written/accepted" print for an
  image you haven't opened.

### MEM-026 model pin + background discipline
- realm: harness · project: * · kind: trap
- provenance: this lane, 2026-11-25/26
- links: MEM-020
- Body: Same-lane reviewer pin is `deeprelay/deeprelay/glm-5.3-flash`
  (doubled provider prefix; bare form rejected by the subagent tool).
  Subagent dispatches default `background: true`; continuations must embed
  `sessionID` as an emitted argument, not prose.

---

### MEM-027 head-grade divergence is below paint resolution
- realm: painting-method · project: fox3 · kind: contradiction
- provenance: fox3 stage-0 blind pair, 2026-11-26 — review-ds0.md
  ("near-profile turned ~10–20° toward camera") vs review-glm0.md
  ("genuine 3/4, muzzle angled a few degrees off profile"), same photo
- links: PATH:/srv/ssd/tmp/opencode/fox3-review/review-ds0.md,
  PATH:/srv/ssd/tmp/opencode/fox3-review/review-glm0.md, MEM-022
- Body: The two reviewers LABEL the same head differently (≤~20° vs "a
  few degrees" off profile) while ranking it #1 difficulty identically.
  Label-only divergences that would not change any paint decision are
  recorded, not refereed; structural divergences still go back to the
  pair per §2. Practical test: would different labels pick different
  colors/shapes? If no, it is a label.

### MEM-028 stage-0 pair review is load-bearing (two catches, one day)
- realm: curriculum · project: fox3 · kind: decision
- provenance: fox3 stage-0 exit, 2026-11-26; STAGE0.md two-round record;
  METRICS driver-under-grade events
- links: MEM-021, MEM-009, PATH:projects/fox3/STAGE0.md
- Body: The blind stage-0 pair caught the driver under-grading head turn
  TWICE in one day (d1: near-frontal graded "mild 3/4" → reference
  rejected, re-picked by the reviewers' own criterion; p2: mild 3/4
  graded "strict profile" → kept, head made the most-scrutinized region).
  Stage-0 pair review is not ceremony — it is the only instrument that
  caught these. Stage-0 head-angle items must be MEASURED in degrees, not
  labeled; this driver has a demonstrated under-grading bias on head turn.

### MEM-029 driver eyeball landmarks are provisional until overlay
- realm: painting-method · project: fox3 · kind: defect
- provenance: fox3 stage-0 prep, 2026-11-26 — driver LANDMARKS.md v1
  (grid-eyeball) vs pair cheat-sheets; tail-tip closeup
  /srv/ssd/tmp/opencode/fox3_calib/tailtip_check.jpg
- links: PATH:projects/fox3/LANDMARKS.md, MEM-028
- Body: Driver's grid-eyeball landmark sheet carried four real errors the
  pair's measured cheat-sheets caught: tail root placed mid-rump (it is
  HIGH on the back contour — MEM-009's class), "pale tip" expectation
  imported from fox2's photo (this tail tip is DARK), paw y-values beyond
  frame height, fore paws merged into one. Rule: driver eyeball sheets
  are provisional INPUT to the §9 overlay check; cross-checked reviewer
  measurements win wherever they disagree; expectations imported from
  past projects ("tails have pale tips") are not observations.

### MEM-030 same-lane image-payload blocks and the working mitigation
- realm: harness · project: * · kind: trap
- provenance: fox3 stage-0, 2026-11-26 — two consecutive
  "Provider blocked the response" failures (7-image pack, batch reads);
  Round-B retry with mitigation succeeded (7 images, review-glm0.md
  complete)
- links: MEM-025, MEM-026, PATH:PLAYBOOK.md
- Body: The pinned GLM same-lane reviewer can die on multi-image turns
  ("Provider blocked the response", deterministic-looking, not transient —
  2/2 on pack payloads). Working mitigation: instruct ONE image read per
  message + incremental writes of the review file after each image; the
  reviewer then completes the same pack. Cheapest fix at the source:
  smaller/fewer pack images (CLAUDE.md §9 payload discipline).

---
### MEM-031 occlusion beats symmetry: read WHO is in front before inking junctions
- realm: painting-method · project: fox3 · kind: defect
- provenance: fox3 stage-I R1 fix rounds 2–6, 2026-11-26 — EMERGE(1065) put
  the near hind leg BEHIND the tail; ref crop
  /srv/ssd/tmp/opencode/fox3-stage1/ref_hn_tail.jpg shows the leg IN FRONT
  (rust fur abuts the brush on both sides, tip tuft behind the leg)
- links: MEM-017, MEM-009, PATH:projects/fox3/STAGE1.md
- Body: At every limb↔tail↔body junction the driver must LOOK at the
  reference and decide occlusion ORDER before deriving edge cuts — not
  infer it from symmetry or from where lines are "tidy". The wrong order
  produces either a leg floating inside the brush mass or a phantom lead
  edge drawn through the leg. Two flips in one stage (tail-in-front, then
  leg-in-front) cost 3 fix rounds; a 10-second crop look settles it.

### MEM-032 single coverage: every visible line is owned by exactly one stroke
- realm: painting-method · project: fox3 · kind: decision
- provenance: fox3 stage-I R1 merge, 2026-11-26 — doubled tail ribbon
  (silhouette + tail_bottom double-cover), doubled chin line (jaw_guide
  retracing the ink chin), rump contour drawn through the brush mass
- links: MEM-019, PATH:projects/fox3/geometry.py, PATH:projects/fox3/STAGE1.md
- Body: The underdrawing topology that finally gated: ONE open silhouette
  path owns every exterior contour segment; interior boundaries are guides
  that START where the exterior stroke ends (jaw_guide starts at the
  notch, never retraces chin); mass interiors (tail brush) get their own
  contour only for edges the silhouette does not draw (tail_brush owns
  outer edge + tip cap + lead stub). Rule: before accepting, list each
  drawn line and its owner; any line with two owners or zero owners is a
  defect.

### MEM-033 measured pixels beat reviewer priors (contradiction class)
- realm: curriculum · project: fox3 · kind: decision
- provenance: fox3 stage-I R1 merge, 2026-11-26 — both R1 reviewers
  read the reference head as high-carried, muzzle ~27°, "raise the head";
  three independent pixel measurements (stage-0 pair ×2 + §9 overlay
  35.9°) all say low-carried 35–40°. Also ds1's tail "reads 2–3%W" vs
  measured 163px = 6.8%W (width briefly widened to 195 on the claim,
  REVERTED to measured)
- links: MEM-027, MEM-028, PATH:projects/fox3/STAGE1.md
- Body: Reviewer defect reports on PROPORTION/CARRIAGE of the reference
  are priors from a generic fox unless they cite pixels; a driver-side
  pixel measurement of the actual photo outranks them. Operational merge:
  adopt structural findings (junctions, topology, missing parts) wholesale;
  hold measurement claims to the sheet; record the divergence as a
  contradiction entry. A measurement that loses to a reviewer's eyeball
  is the driver-under-grade failure mode in reverse (MEM-028 symmetry).

### MEM-034 a truncated image read is not a look (receipt discipline)
- realm: harness · project: * · kind: trap
- provenance: fox3 stage-I, 2026-11-26 — fix4_rump verdict written from a
  truncated result without trace_read; caught when fix5's whole canvas
  contradicted the claim; also rebuild chains with swallowed output
  (>/dev/null 2>&1) left state indistinguishable from no-op
- links: MEM-030, PATH:projects/fox3/STAGE1.md §6
- Body: Two harness rules validated the hard way: (1) an image read that
  comes back truncated is NOT evidence — recover it via trace_read or
  re-read; never narrate what it "showed". (2) Pipeline rebuild chains
  must print their steps (undo/accept/verify lines); a `&&`-chain with
  all output swallowed proves nothing happened even when it did.

### MEM-035 catmull overshoot at sharp turns: double the vertex, split the turn
- realm: painting-method · project: * · kind: trap
- provenance: fox3 stage-I fix rounds 7–10, 2026-11-26 — beak/knot at the
  tail-root 150° corner and a spur at the nose tip; root fixed by
  intermediate points + doubled corner vertex, nose spur was NOT head_front
  (isolation render proved clean) but the nose_arc V's right arm crossing
  the profile line
- links: MEM-032, PATH:projects/fox3/geometry.py
- Body: Catmull through a sharp direction change overshoots into a loop/
  beak. Fix: (1) double the corner vertex (zero tangent), (2) split wide
  turns across 2–3 intermediate points. Attribution method that worked:
  render each candidate path IN ISOLATION on a scratch canvas — the path
  that reproduces the artifact is the guilty one; guides poking past ink
  edges (nose_arc) masquerade as ink defects.

### MEM-036 log order is the stacking; "washes under ink" goes via multiply
- realm: painting-method · project: fox3 · kind: decision
- provenance: fox3 stage II, 2026-11-26 — kerros/session.py replay()/accept()
  source read (ONE canvas, batches in log order, layers = visibility/ghost
  tags only, SPEC §4.4 "log order is the stacking", no z-reorder exists);
  STAGE2.md §1
- links: MEM-002, PATH:projects/fox3/STAGE2.md, PATH:kerros/SPEC.md
- Body: kerros composites NOTHING: replay executes every batch in log order
  onto one canvas; manifest layers are per-batch visibility/ghost tags, not
  buffers. "Washes UNDER the committed ink" is therefore achieved by painting
  transparent glazes OVER the ink (multiply route — the dark line multiplies
  through and reads straight through the wash; watercolor line-and-wash
  canon), never by layer/log surgery. fox2's accepted pipeline did the same
  implicitly. Layers remain useful as organization/toggle levers only.

### MEM-037 "reserved for later" regions still need their mass value at wash stage
- realm: painting-method · project: fox3 · kind: defect
- provenance: fox3 stage II 005 gate — brief said "eye/nose stay UNPAINTED
  (stage III)"; both read as paper-white bite-outs of the head mass
  (gate_head.png); fixed as dark masses in 006
- links: MEM-036, PATH:projects/fox3/STAGE2.md
- Body: At wash stage, "unpainted" reads as PAPER — a hole bitten out of the
  mass, not a reserved detail. Any region reserved for a later stage must
  still receive its MASS value now (eye = dark almond, nose = dark button);
  only the DETAIL (catchlight, rim highlights) defers. Brief wording rule:
  "paint the mass value, defer the detail", never "leave unpainted".

### MEM-038 glaze-only paint: when pigment list and appearance conflict, appearance governs
- realm: painting-method · project: * · kind: decision
- provenance: fox3 stage II 003 — brief demanded "palest body zone" (rump)
  with fixed taupe glaze alphas, but transparent glazes only darken; worker
  held 22% of the base red back under rump_pale (same pigments, same
  alphas), rump then reads L .482 vs torso .496 + cooler chroma; driver
  verified and ruled the reconciliation correct
- links: MEM-036, PATH:projects/fox3/STAGE2.md
- Body: Under glaze-only painting a zone cannot end up paler than its
  surroundings unless base pigment is HELD BACK under it. When a brief's
  pigment/alpha list and its appearance demand conflict, the appearance is
  the spec and the pigment list is the default means — reconcile by
  reserving base under pale zones, and flag the conflict (worker did, in
  ASSUMPTIONS; the driver ruled it).

### MEM-039 a view-pipeline channel bug masquerades as a painting defect
- realm: harness · project: * · kind: trap
- provenance: fox3 stage II 006 gate — first view_006.jpg read BLUE (missing
  RGB→BGR in the whole-view script) while native closeups (converted) were
  warm and correct; then both R1 reviewers reported tile hue confusion
  (glm2: "body reads blue-violet in tiles") — pack tiles() had been fed RGB
  while whole views were converted
- links: MEM-034, MEM-025, PATH:corpus/MEMORY.md
- Body: Checkpoint npys are RGB; cv2.imwrite wants BGR. A view script that
  skips the conversion shows an impossible global hue flip that looks like a
  catastrophic paint bug. Diagnostic that settles it: views derived through
  a CONVERTED path (closeups) disagree with the unconverted one in
  channel-order-shaped ways → suspect the script, re-derive through a second
  path before believing the image. Corollary: whole views and tile grids
  must share ONE conversion code path in pack generators — split paths
  poison reviewer color reads even when shape reads survive.

### MEM-040 reviewer coordinates are frame-relative; declare the frame in the brief
- realm: harness · project: * · kind: trap
- provenance: fox3 stage II R1 merge — glm2's "topline ~10%H too low, eye at
  43–44%W" measured the CANVAS frame against the sheet's PHOTO frame (canvas
  43.5%W IS photo 47%W — fox placed left-of-center by design); ds2's "far
  ear" coordinates landed on the near ear; frame-mismatch claims rejected
  after re-expression (MEM-033), structural findings needed no conversion
- links: MEM-033, MEM-027, PATH:projects/fox3/LANDMARKS.md
- Body: %W/%H defect locations are relative to a frame (canvas vs photo;
  deliberate off-center placement makes them differ by ~4%W). Review briefs
  must state which frame locations use; the merge must re-express reviewer
  fractions into the landmark sheet's frame BEFORE judging proportion/
  carriage claims — otherwise frame mismatch manufactures false defects.
  Structural findings (stray marks, junctions, coverage gaps) are
  frame-robust and can be verified directly.

### MEM-041 when reviewers contradict each other about the REFERENCE, the measured sheet arbitrates
- realm: curriculum · project: fox3 · kind: contradiction
- provenance: fox3 stage II R1 — glm2 "reference tail is pale-topped, the
  painting's dark-top band inverts it" vs ds2 "reference tail is a
  continuous dark brush with a rusty root"; LANDMARKS.md sheet (overlay-
  measured, ds0/ds1 cross-checked): dark upper/outer band 30–35% of length
  from root, middle rust, bottom 20–25% black
- links: MEM-033, MEM-029, PATH:projects/fox3/LANDMARKS.md
- Body: The two reviewers' models of the reference tail contradict each
  other; the overlay-measured sheet arbitrates — the painting's tail zoning
  structure STANDS (neither reviewer's ref model is adopted), and the real,
  convergent defect (mid-band too pale/washed vs the ref's value, ds2
  luminance 66% vs 46%) was fixed. MEM-033 applied at the meta level:
  measured pixels outrank reviewer priors about the reference — including
  when the reviewers disagree with each other.

### MEM-042 (fox3 stage-II R1 fixes)
- claim: A boundary-straddling defect heal (median filter across a
  paint/ink boundary) leaves a muddy patch on the "far" side of the
  boundary — the fix region must be re-looked at native res AFTER accept,
  and an artifact that plausibly reads as form (temple shadow) may be
  accepted with an explicit integration note instead of re-worked.
- realm: painting-method · project: fox3 · kind: defect-class
- provenance: stage-II 007 gate, g7_ears closeup, 2026-11-26; driver's
  own native-res look; stage-III fur pass owns re-integration.

---

### MEM-043 (fox3 stage-III / angle-units lineage receipt)
- claim: When porting tuned constants across projects (fox2→fox3 hatch
  angles), the binding fact is the SOURCE project's accepted semantics,
  not the apparent unit — fox2's brief stated verbatim "the engine reads
  radians; that quirk is part of the tuned look". Porting them verbatim
  (and ruling an angle-units assumption on that receipt) preserves the
  approved appearance; "correcting" them would silently change the look.
- realm: painting-method · project: fox3 · kind: recipe
- provenance: fox2 FUR.md brief (verbatim quote), stage-III relay-A
  ASSUMPTION 1, 2026-11-26.

### MEM-044 (fox3 stage-III / feathering fix-forward)
- claim: A worker-honestly-flagged under-powered pass (sock-top
  feathering round 1) is fixed FORWARD by a second stronger pass with a
  new seed, not by redoing the accepted batch — conditional-PASS gates
  name the fix-forward route explicitly and the record keeps both
  batches (009 conditional → 010 strengthens).
- realm: painting-method · project: fox3 · kind: method
- provenance: stage-III gate 009→010, g10_sockf before/after, 2026-11-26.

### MEM-045 (engine / mask-roster drift)
- claim: Geometry mask names drift between projects and grow over a
  project's life (fox3: `tail` exists, `tail_brush` does not; `torso`,
  `haunch`, `neck`, `rump_pale`, `shoulder_warm`…). A brief that cites
  masks FROM MEMORY will hand the worker a NameError batch; verify the
  roster (grep the quoted keys of geometry.py) and cite live names in
  every brief. Same for op signatures — recover from api.py, don't
  recall.
- realm: painting-method · project: fox3 · kind: trap
- provenance: relay-D stop Q2 (worker caught `tail_brush`), geometry.py
  grep, 2026-11-26.

### MEM-046 (engine / canvas_reading marker-first)
- claim: A batch that reads the canvas must call `ctx.canvas_reading()`
  BARE as the first statement of `commands(ctx)` (marker), then pull
  content from the injected `cv` (e.g. `canvas = np.array(cv,
  dtype=np.float32, copy=True)`; `lum = canvas.mean(axis=2)`) — content
  does not come from the call's return. The 007-pattern; a brief that
  writes `canvas = ctx.canvas_reading()` produces a worker stop-and-ask.
- realm: painting-method · project: fox3 · kind: trap
- provenance: relay-D stop Q1, 007_r1fixes source, FUR4.md amendment,
  2026-11-26.

### MEM-047 (fox3 stage-III / calibrate regions against the mask, not the frame)
- claim: Region formulas built from frame-relative coordinates (reviewer
  %x/%y or eyeballed fractions) land wrong when the subject occupies a
  different frame fraction — the reference fox fills ~45% of its frame,
  the canvas fox ~55%, so same-fraction crops miss. Express regions in
  canvas px anchored to geometry (mask bboxes, torso-scan y-ranges,
  accepted-batch region formulas) and verify each region with one
  native-res probe before the brief ships.
- realm: painting-method · project: fox3 · kind: trap
- provenance: back-rim reference compare (naive fraction crop hit
  foliage), relay-D stop round, verify_r1.py, 2026-11-26.

### MEM-048 (fox3 stage-III / paper-vs-wash premise check)
- claim: Before "filling" a pale band between painted regions, check the
  band's VALUES: a pale READ can be (a) bare paper (fill it) or (b)
  wash-value paint whose paleness is a green-grey cast against darker
  neighbours (tint it). Diagnose by sampling the band's RGB against its
  neighbours at native res. The rump/tail saddle bands were (b) — a
  lum-gated paper-fill pass measured 31 changed px and fixed nothing;
  three warm band-tint glazes closed them.
- realm: painting-method · project: fox3 · kind: defect-class
- provenance: relay-D stop Q4 + recalibrated P2 receipts (0.510→0.476
  withers, 0.475→0.440 thigh), 2026-11-26.

### MEM-049 (fox3 stage-III / zero-change criteria surface spec defects for free)
- claim: Writing "0 changed pixels outside region X" style acceptance
  criteria into a batch turns accidental contamination AND wrong region
  premises into loud, cheap failures: relay B's tail-tip criterion
  caught 611 px of contamination (one guarded redo fixed it), and relay
  D's 0-changed-px report on P2 exposed the paper-premise defect before
  any paint harm. Prefer measurable zero-guards over prose caution in
  every batch spec.
- realm: painting-method · project: fox3 · kind: method
- provenance: relay-B ASSUMPTION 2 (611→4 px), relay-D P2 receipt,
  2026-11-26.

### MEM-050 (fox3 stage-IV / a region in no closeup frame is unverified regardless of gate count)
- claim: The stage-IV pre-pair pass read 9 native closeups + whole
  views, all gates clean — yet the stage's ONE real defect (rump-peak
  topline bleed crossing the ink contour) sat in a zone no closeup
  framed (the tail-band crop framed the band's inner side; the
  contour-crossing side was outside every frame); the pair's wider
  reviewer frame caught it. Gate protocol: enumerate silhouette- and
  contour-ADJACENT wash zones from geometry before building the
  closeup set, and require one frame per zone — a region that appears
  in no closeup is unverified no matter how many gates passed.
- realm: harness · project: fox3 · kind: trap
- provenance: stage-IV recall row (internal 0/1), merge crop d4 vs
  g5_tailband framing, METRICS.md recall table, 2026-11-27.

### MEM-051 (fox3 stage-IV / driver death mid-review: records must re-verify predecessors, not inherit them)
- claim: A driver session died after dispatching its reviewers; the
  reviewers were resumed by sessionID and DELIVERED to disk; a second
  incarnation resumed, drafted merge-prep with one bad pre-ruling
  ("sub-threshold feather class" for a ΔG=41 bleed — refuted by the
  probe), then died before merging; a third completed the merge from
  the delivered reviews + own re-verification. A partially-ruled
  record left by a dead predecessor is INPUT, not authority — every
  pre-ruling must be re-verified against regenerated views/probes
  before it enters the merge; and reviewer files at shared paths must
  be snapshotted before any resumed session can overwrite them.
  Corollary (driver #3, same day): a worker's stale-metric "FAIL"
  report is also INPUT, not authority — the driver authorized a redo
  off it without re-reading the ruled metric of record, then stood
  the redo down on re-reading; no paint moved. Re-read the RULING,
  not just the report, before spending a redo.
- realm: harness · project: * · kind: method
- provenance: STAGE4.md §6 CORRECTION entry, merge_source/ snapshots,
  session-probe of the foreign driver's reviewers, 2026-11-27.

### MEM-052 (fox3 stage-IV / reviewer value-language claims are probed, not just looked at)
- claim: A reviewer's value claim ("pale band breaking dark
  continuity at the ankle") was refuted by sampling in the OPPOSITE
  direction — the "pale strip" probed DARKER than the sock above it
  (45 vs 65 RGB mean): natural wash accumulation, no discontinuity.
  For merge arbitration of value-language findings, the native-res
  LOOK shows what is there, but a region MEAN probe settles the
  claimed direction (paler/darker than what, by how much) — sample
  before ruling, the same discipline MEM-048 applies to premises.
- realm: harness · project: fox3 · kind: method
- provenance: ds-038 #5 refuted by probe (hind-ankle strips), merge
  probe receipts in STAGE4.md §6, 2026-11-27.

---

Seed set: 52 entries. Realm census: painting-method 33 · harness 12 ·
curriculum 6 · kind mix: trap 12 · defect-class 7 · method 12 · recipe 2
(approx). The fox3 driver extends
this file; the SQL+vector store migrates from it (entries → rows, kind →
dictionary table, links → edge table, realm/project/provenance → columns).
