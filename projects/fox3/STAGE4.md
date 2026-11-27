# STAGE4.md — fox3 stage IV record (light, polish, final gate)

Status: IN FLIGHT (draft as of the pre-pair gate; §§ on the R1 pair,
metrics scoring, and the R2/R3 exit finalize at stage exit).
Started 2026-11-27. Driver: GLM 5.3 Flash primary lane.
Constitution: PLAYBOOK v1.4.1. Engine state at entry: 14 accepted
batches (000_heads … 013_r1fix2), 4 layers (underdrawing/ground/coat/
socks), cursor 014/fur, review round next=038 (manifest verified;
the stage handoff prose's "031" was stale — manifest is authoritative).

## 1. Entry state

- Inherited: stage-III exit at d6f45bd (local-only), stages II f9e04ad,
  I 403b004, 0 2ff9cbb. Verify OK 14/14 bit-exact. Seeds used: 100s ink,
  401–455 washes, 501–514 fur/edge/face, 551–557 R1 fixes. Stage-IV seed
  block: 600s (none consumed yet).
- Deferred style items handed over (NOT defects, not relitigated):
  stocking-band hardness + tail color-fidelity reads (rejected on
  committed structure + stage-0 chroma); construction-line cluster
  around the head (design-guarded); sub-threshold bleed (<2/255) at
  tail edges; cheek pencil-tick guide (~955–1010, 695–755 canvas px).

## 2. §0 boot receipts

- All mandated reads done: PLAYBOOK v1.4.1, CLAUDE.md, README, STAGE0/2/3
  (whole), geometry.py (33 masks + body_coat()/ink_paths()), LANDMARKS,
  corpus MEMORY (MEM-001..049), METRICS, manifest, agent-mem notes +
  STATE, api.py op signatures re-verified from source (MEM-045).
- LOOKs, own eyes: checkpoint 013 whole (1200w) + both native halves;
  reference (whole 1200w + head-region crop); fox2 negative control 013
  whole + native tiles — every fox2 dictionary defect class seen live
  (detached banded tail, stick legs, knob-ears, disc-seam haunch/cheek,
  sticker forehead, pinprick eyes with drip lines, floating shadows,
  chin-merge). Perception set calibrated before any gate.
- One boot flag raised at whole-scale: pale region right of the far ear
  (canvas x≈1050–1400, y≈400–660). Dissolved at native res (see §3).

## 3. Phase 1 — driver pre-gate closeup pass (committed 013)

Method: gate5.py regenerated ALL views from checkpoints/013.npy with one
RGB→BGR conversion point (MEM-039); reads one image per message; no
verdict from a downscaled view (MEM-034).

Regions + verdicts (all CLEAN):
- **(a) head-right flag region**: pale area = designed backdrop light-
  band boundary; thin pale rim where head meets backdrop = committed
  topline rim light; ear blade carries grain, edge crisp. Reference
  cross-check (head-region crop, read before believing — MEM-047
  discipline): same structural relationship (dark edge + pale rim
  against sage). Flag DISSOLVED — designed elements, not defects.
- **(b) face**: eye = near-black ink + specular catchlight; nose = dark
  mass + gray-blue top shading; muzzle-bridge contour, tear line, cheek
  hair-ticks land; cream/terracotta boundaries designed-soft. Catchlight
  bolder than reference — accepted stage-III face design (not a
  relitigate target).
- **(c) tail tip + light gap**: dark tip mass carries hair grain
  continuous with terracotta above; hind-sock streak grain; light gap
  clean, no visible bleed.
- **(d) tail top band**: crosshatch grain visible; edges blend, no
  seam; junction wedge at root reads designed. Band hue = rejected
  relitigate item — not chased.
- **(e) front legs**: socks carry streak grain; paws near-black with
  soft contact shadows; stocking-top hardness = deferred style read.
- **(f) hind legs**: both socks grainy; far leg darker = designed depth;
  tail correctly overlaps far leg; paws grounded.
- **(g) paws/contact strip (full width)**: all four paws grounded with
  soft contact shadows over the designed ground-shadow band. None of
  fox2's floating/stick-leg classes present.
- **(h) bib**: bone-pale mass carries terracotta hair-tick texture +
  cool under-shading; pencil-tick guide zone present as designed;
  construction lines at jaw design-guarded.

**Mass-completeness (MEM-037, row-IV explicit check): PASS** — nine
receipts, no dark mass at bare wash value: eye (ink+catchlight), nose
(dark+blue-top), tail tip (hair grain), front socks (streak grain),
hind socks ×2 (grain), tail top band (crosshatch), bib (ticks+cool
shading), paws/contact (grounded shadows).

**Light-logic completeness (row IV)**: topline rim, contact shadows,
backdrop diagonal light band, designed ground shadow band — all present
and mutually consistent. COMPLETE.

## 4. Phase 2 — polish relay

Pre-pair: no brief (pre-gate clean). POST-PAIR: the R1 merge (§6) found
one real defect — **batch 014_rumphalo dispatched** (FUR5.md → grunter,
seed 601): single masked screen pass lifting the bleed back to backdrop
value; zero-guards; zone-mean acceptance. **TRUE chronology (corrects
the block a stray worker wrote here — see harness events, §7):** driver
#2 dispatched its own grunter (ses_de535587bffeOw5PjvkpDDtpIO) from the
same FUR5.md and died; driver #3 independently dispatched
ses_de54b8498ffeef1BGD4ixvt8PS. The race resolved safely: ses_de54b8498
stop-asked (guard-4's rect metric was arithmetically unsatisfiable —
worker's proof), received the Q1(a)/Q2 rulings, painted, and ACCEPTED
014_rumphalo (02:39/02:40, 1450 px changed, all guards clean, verify OK
15/15 — receipts in §6 ADOPT bullet). ses_de535587 woke to a moved
cursor, REFUSED to double-paint (append-only log discipline), ran a
read-only audit of the accepted batch — independently confirming the
changed-set (1450 px, max Δ 39), guards 1–3, verify 15/15, and the
lifted sliver at ≈(134,130,103) (its "guard 4 fails" verdict measured
the OBSOLETE pre-ruling rect metric; under the ruled legal-patch metric
its own numbers PASS, dev ≤2/3/2) — and mislabeling the session IDs,
overwrote this section's chronology (corrected here; it never painted).
Driver #3 then briefly AUTHORIZED a redo off the orphan's stale-metric
report, caught the error on re-reading the ruled-metric record, and
STOOD THE REDO DOWN (worker confirmed no project file touched; redo
cap unspent — no v2 exists). Final gate: PASS (§5b).

## 5. §6 whole-canvas gate (pre-pair, on 013)

Verdict: **PASS** — issued from the boot whole view (1200w) + both
native halves + the nine §3 closeups, all regenerated from checkpoint
013 by driver scripts with a single conversion path. All R1 fixes in
place; pose, palette, darks, backdrop diagonal, contact grounding read
coherent at every scale inspected. Zero proxy-issued verdicts; zero
proxy-temptation events this stage so far. (The FINAL stage gate
re-runs on the final checkpoint 014 after batch 014_rumphalo — §6
protocol: gate after every phase; see §5b.)

## 5b. §6 FINAL whole-canvas gate (checkpoint 014, post-014_rumphalo)

Verdict: **PASS** — RE-ISSUED by driver #3 from OWN views (the §5b PASS
above predates the context fold; driver #3 re-issued it rather than
inherit it): f4_whole.jpg 1200w + f4_left/right.png native halves +
f4_fixwide.png 2× (both sides of the contour) + f4_tailroot.png 3× +
f4_ref.jpg compare, all regenerated from checkpoint 014 by driver
scripts, single conversion path (view.py save_rgb), read untruncated.
The fix is invisible at every scale (field tone even at 2×, paper
grain preserved, no mask boundary, no taper seam at the tail root);
committed darks, ink contour, and all accepted structure read
untouched; palette/pose/light logic coherent against the reference.
Probes re-run by driver #3 (worker audit rerun verbatim): guards 1/2/
2b/3 bit-exact (0 changed), changed set 1450 px max Δ39, legal patch
mean ≈(134,130,103) vs target ±6 PASS under the ruled metric (the
legal-ZONE mean reads darker solely from the committed 006 wedge
inside it — the rect-composition confound §7 records); grain std
11.6 vs clean 13–18 — preserved. Proxy-issued verdicts: 0. Accept
consumed review round 038 (review/038_before|after|marks.png); cursor
015; review files: MY pair's originals snapshotted at
fox3-stage4/merge_source/ (the on-disk review-*.md files are the
SECOND pair's versions — shared-path collision, §7).

## 6. R1 fresh-eyes pair (round 038)

- Pack: fox3-stage4/pack.py (stage-III recipe, SCRATCH moved) →
  fox3-stage4/review/: paint_full + ref_full (1200w) + 2×3 native tile
  grids, ~12% overlap, 14 files.
- Brief: review/BRIEF.md — fox2 template adapted: meadow subject, fox3
  medium facts (construction lines, paper grain, designed backdrop,
  saturated chroma/near-black darks, larger+LOW-carried head with the
  MEM-033 35.9° guard, bold catchlight, graphic stocking edges, paper
  slivers, designed ground shadow), strengthened coordinate convention
  (fractions of full image only), incremental-write + one-image-per-
  -message requirements restated.
- Reviewers: ds-038 (general, DeepSeek lane, ses_de561b3b5ffezDUe24WKQ047VG)
  and glm-038 (general pinned deeprelay/deeprelay/glm-5.3-flash,
  ses_de561b3b1ffexJxidOeHv2ITC3). Background dispatch; completion wakes.
- HARNESS EVENT (2026-11-27 ~01:33): the dispatching driver session died
  with both reviewers mid-write (each had completed §1 only; files at
  3723/2757 bytes, no growth for 45s = dead, not slow). Stage-IV driver
  #2 resumed BOTH by sessionID (ds: ses_de5565681ffewaBxyR6FjR0Lh1,
  glm: ses_de556567cffeSYv4fd0WdLnENx) — partial §1 work preserved,
  brief re-cited, one-image-per-message restated. The §3-format
  incremental-write rule (MEM-030 mitigation) is what made the partial
  work recoverable; reviewer subagents do NOT outlive the dispatching
  session. Corpus entry at R2.
- Merge (driver #3, authoritative — both reviews delivered verbatim and
  in hand; snapshots at fox3-stage4/merge_source/):
  - ds-038 (11 defects: 1 high / 5 medium / 5 low) and glm-038 (12:
    2 high / 5 medium / 5 low) each verified claim-by-claim against
    geometry source + driver-regenerated native closeups
    (merge_notes_glm038.md; ds crops d1–d7 + numeric probe).
  - **ADOPT (1 real defect): rump-peak topline bleed** — dark wash
    above the rump-peak topline on the BACKDROP side (x 265–395,
    y 558–622). Halo class — the same class stage-III's own R1 merge
    adopted fixes for. → polish batch 014_rumphalo (FUR5.md, grunter
    relay). **MAGNITUDE/CAUSALITY CORRECTED POST-PAINT (worker
    receipts):** the driver's ΔG=41 probe receipt compared a rect mean
    dominated by COMMITTED darks (coat 40% + ink band ~26% + dark
    fringe of the rect) against pure backdrop — a composition-confounded
    number; the backdrop-side bleed itself was ~11–12/channel
    (pre-paint legal patch (125.1,120.6,93.8) vs clean backdrop
    (136.4,132.7,105.2)) — mild but 5× the stage-III <2/255 deferred
    class, so ADOPT stands. Causal attribution corrected: 008 changed
    0 px above the topline (ckpt7→8 diff; all 738 of its changes were
    coat-side) — the bleed predates 008 (007's sage glaze edge);
    FUR5.md's "008 back-band bleed" claim was wrong (→ METRICS brief-
    corrections #4, MEM-053). Batch receipt: one screen pass, seed
    601, mask = strict above-topline backdrop side (topline segments
    only, rump-turn corner extended at x293 — the silhouette's steep
    tail-root descent must not set the column value); legal patch
    (125.1,120.6,93.8) → (134.1,131.0,103.2), dev ≤2.0/channel (PASS
    ±6); zero-guards: coat>0.5 / ink 2.5px core / tail>0.5 / y>622 /
    lum<0.16 all 0 changed, fringe 126 px max lighten 15.0 ≤ 15 cap,
    102 px in the legal 2.5–3.5 px feather ring reported; verify OK
    15/15 bit-exact; worker's disclosed base deviation (819 px mask
    treated 006's committed tail-root notch as above-contour →
    forbidden pale quad → replaced by the strict mask) ruled ACCEPTED
    (MEM-038 class: appearance governs, deviation flagged with
    receipts). Final gate: PASS (§5b).
  - REJECT with receipts: tail structure/value ("plank", "seam",
    value-inverted — committed geometry, stage-0 item-3 attachment,
    r1a precedent); crown "grey-green patch" (native read: warm
    terracotta fur; sage only in the true ear-gap above the contour —
    convergent with driver #2's mv_crown read); paws "detached/pale
    ankle band" (front join continuous at 3×; hind "strip" probed
    DARKER than sock — wash accumulation, not a pale band; all paws
    connected+grounded); back-band value inversion (committed 008
    paint + 012 rim, two prior rounds unflagged — fidelity note);
    ears/nose/face/carriage/proportions (accepted design, MEM-033
    class); contact tone (refuted: toe arcs + pooled shadows at all
    four feet).
  - Reviewer-vs-reviewer contradiction (tail "fused" vs "seam"):
    dissolved at native res — clean committed arc + value step; ds's
    "seam" coordinates land on the two hind legs' adjacent ink edges
    (legitimate double edge). Both reject (MEM-040/041 arbitration).
  - **CORRECTION to driver #2's merge-prep**: the rump bleed is NOT
    the "declared sub-threshold feather class" — but the driver's own
    first magnitude receipt (ΔG=41) was ALSO wrong (rect composition,
    see ADOPT bullet): the true backdrop-side bleed was ~11–12/channel,
    above the <2/255 deferred class. Both errors came from the same
    confusion (mixed-composition rect vs claimed substrate); adopt
    stands either way.
unchanged. One review pair only — NOT two pairs: the "second pair"
sessions (ses_de5565*) ARE ds/glm-038 resumed; the merge snapshot
(merge_source/, ds 11 + glm 12) and ds's post-merge self-edit (final
10 items) are two TEXT STATES of the same reviews. ds's own §1
correction ("the tail fill is darker, not lighter") is MEM-052's
value-probe lesson applied by the reviewer itself.
  - Reconciliation (post-delivery, driver): ds snapshot→final mapping
    1:1 — snout (#2), tail-value (#3), ears (#7), contact (#11) folded
    into §1/§2 prose as non-defects (dispositions hold: design class,
    probe class, design, refuted-by-toe-arcs); smudge split out as
    final #4 (= the ADOPTED defect, unchanged); chin (#6), edges (#8),
    nape (#9), roach (#10) added — all natively verified + rejected
    (chin = open mouth/jaw strokes, no closed outline; nape = one ink
    line + dome soft edge, no parallel line; roach REFUTED by ink
    probe y579→551 monotone x280→880, no crest/notch; edges = stage-III
    deferred fidelity class). Merge outcome UNCHANGED by the self-edit.

### Merge prep — driver pre-verification of reviewer §1 claims (MEM-033 duty)

Verified on own native crops from checkpoint 013 (mv_crown.png 2×,
mv_rumptop.png + mv_rumptop_ref.jpg): ds-038 §1's "muddy grey-green
patch on the crown between ear bases" = the sage backdrop visible
BETWEEN the ear triangles above the orange dome (correct occlusion —
sky shows between ears) + the dome's designed soft edge (MEM-012
no-disc-seam softness); crown itself reads orange with grain.
"Grey-brown smudge astride the rump's top edge" = the tail's dark
upper/outer band + root cap (committed 003/006 structure; reference
shows the same dark-tail-behind-rump relationship; slight backdrop
bleed = declared sub-threshold feather class). Both pre-ruled
designed/committed pending their §3 formalization.

## 7. Metrics scoring (stage exit)

DRAFT (pre-merge; recall row finalizes after §6 merge).

### Stage-0 §37 prediction ledger — six predictions, scored at stage IV

Source: STAGE0.md "Difficulty prediction" (the §37 pointer = that
section; six numbered predictions rewritten at stage-0 exit from the
Round-B pair's merged list).

| # | Prediction | Outcome at IV | Materialized? |
|---|---|---|---|
| 1 | Head construction: 3/4 + low-carried + down-tilted muzzle | Overlay-measured 35.9° built into geometry (stage I); face gated at 006/011; glm-038 calls the head "the strongest part"; ds-038: "the eye is excellent", head-low reads as intended attitude | No paint defect — difficulty neutralized by measurement (the under-grade was caught at stage 0 itself) |
| 2 | Dark-on-dark merges (stockings ↔ tail tip ↔ belly shadow) | Light gap pre-built in geometry (tail_tip subtracts sock halo), verified 005/007/010 numerically + driver closeups s4_hindpaws/g13_tip; gap intact at final gate | No — designed separation held everywhere |
| 3 | Tail hang: straight-down plume behind hind leg, high root, dark tip | One-plume read intact at final gate; root seated (006 closed the root wedge); tip dark at ~87%H. ds-038 §1 still reads the tail as "flat plank... does not convincingly grow out of the hip" — the stage-III pair's same-class read, rejected on committed structure + stage-0 chroma (fidelity note); tip-STEP softening WAS adopted (013 P4) | PARTIAL — root-seating defect materialized at stage II (005 gate, fixed 006); residual "flatness" is a persistent fidelity note, not adopted |
| 4 | Silhouette policy: scallop-where-clumps vs clean cutout | Committed-ink cutout won the farm; stage-I R1 found doubled-line topology defects (tail ribbon, chin) — fixed pre-accept; final silhouette praised by both reviewers ("instantly legible") | YES — as stage-I topology defects (caught internally) |
| 5 | Coat zoning + background value plan | Zoning present (rump palest-by-chroma verified 013); value plan reads ("quiet field well judged" ds). Stage-II defects: background/ground too light, tail mid-band pale (007 F4/F5 fixed) | YES — as stage-II value defects (caught by R1 pair + gates) |
| 6 | Stylization trade: lean photo vs cute target | Head mildly enlarged, eye +15% almond+tear-line, 2.2:1 lankiness kept; no chibi collapse; glm-038 flags "front legs extremely thin" — lankiness reading as thinness (stage-III pair same class, rejected: committed geometry) | No paint defect — the trade was resolved deliberately; residual thin-leg reads are fidelity notes |

Summary: 2/6 fully materialized as defects (both caught and fixed
internally or by pair+gate within their stage), 1 partial (tail: one
real defect + a persistent fidelity note), 3 no-defect. The two
materialized predictions were value/structure classes the gate stack
was built to catch — consistent with MEM-021's expectation that an
easy reference moves failures from structure to value/integration.

### Stage-0 review hit-rate (§12 item 6) — 8 convergent items vs outcomes

Pair's pre-paint list (STAGE0 "Convergent difficulty items"): items
that materialized as defects somewhere in stages I–IV: #3 tail hang
(005 root wedge) · #4 silhouette policy (stage-I doubled-line topology)
· #5 coat zoning/background value (007 F4/F5) · #7 ground contact
(stage-III R1: paws ungrounded → 013 P3) · #8 background value plan
(007 F5) — and #2's leg half (stage-I open-bottomed legs, fixed
pre-accept). Not materialized: #1 head construction (measured, clean),
#2's dark-on-dark half (gap held), #6 stylization pull.
**Hit-rate: 6 of 8 items materialized as at-least-one defect
(5–6/8 depending on #2's counting); every materialized item was caught
and fixed before stage IV.** The pair's pre-paint difficulty list
proved well-calibrated — it predicted where the paint would actually
leak.

### Recall row (stage IV) — pair findings vs internal gates

Internal gates this stage ran CLEAN (pre-pair closeup pass §3 + §6
whole gate §5); the R1 pair then surfaced 23 findings, of which
**exactly 1 was a real defect the internal gates missed**: the
rump-peak topline bleed (halo crossing the ink contour; my pre-gate
had read that zone only in the g5_tailband crop, which framed the
band's inner side — the contour-crossing side was outside every
closeup frame; the ds-038 reviewer's wider frame caught it). All other
22 findings were coordinate drift, committed-design relitigations, or
native-res dissolutions. **Recall lesson (→MEM): the whole-canvas gate
needs at least one closeup per silhouette-adjacent wash zone — a
region that appears in no closeup frame is unverified regardless of
how many gates passed.** Corroboration: ds-038 independently flags
the SAME rump-top zone twice — snapshot #6 "dark passage on the palest
zone of the back + stray mark on the rump" and final #4 "dark smudge
astride the topline, spills 1–2% into the sage" (9–12%L, 45–48%D =
canvas x265–395/y558–622; the second flag was folded into §1/§2 prose
in the snapshot state and restored as a numbered defect by ds's own
post-merge self-edit). glm-038's 12 defects all reject (tail/hip/
nose/ear relitigations; fourth-foot and white-curl dissolved on native
crops; belly-hook = designed line-crossing; bib point = committed
contour language). ds final-list new items: chin wedge (native 2×:
open mouth+jaw strokes, no closed outline — reject), nape doubled
contour (native 2×: one line + dome soft edge — reject), topline
"roach" (REFUTED by probe: ink y579→551 monotone x280→880, no crest/
no notch), edge-language flip (stage-III deferred fidelity class —
reject). Final tally: 45 findings counted across both text states
(ds 11+10, glm 12+12), 1 real defect (the rump-peak topline bleed,
flagged by ds in both states), all others rejected/void with
receipts.

### Stage-IV process receipts (running)

- Proxy-temptation events this stage: 0 (boot probe numbers issued
  nothing; the 47-px bright sentinel was chased to pixels before any
  conclusion; every §3/§5/§6 verdict cites a viewed image + region).
- Redos this stage: 0. Paint batches this stage: 1 (014_rumphalo,
  post-pair polish; pre-pair relay skipped — Phase 1 found no defects).
- Driver spec defects caught by workers this stage: 2, both disclosed
  by the grunter (ses_de54b8498) with arithmetic: (1) FUR5 guard-4
  was miscalibrated to the full rect (mostly committed darks — the
  patch mean can never reach backdrop value without repainting them);
  ruled to the brief's own stated intent (legal patch mean, ±6/ch);
  (2) the brief's causal claim was wrong — 008 changed 0 px above the
  topline; the ~11–12/ch backdrop bleed predates it (007's sage glaze
  edge), and the driver's ΔG=41 receipt was rect-composition-confounded.
  Adopt survived both corrections. The orphan worker (ses_de535587)
  independently re-derived guard-4's failure from the same brief.
- Harness events: driver death ×2 (this driver's session died after
  reviewer dispatch — reviewers resumed by sessionID and delivered;
  driver #2 died after drafting §7/merge-prep, before the merge;
  this driver #3 completed §6 from the delivered reviews + own
  re-verification). There is NO second pair: the resumed ses_de5565*
  sessions ARE ds/glm-038; their post-merge text state (ds 10, glm 12)
  was read after the final gate as corroboration — every finding maps
  to an existing receipt; ds's four self-edit additions (chin/nape/
  roach/edges) were re-verified by driver #3 with own crops (v_chin/
  v_nape/v_roach/v_edgeflip.png): chin = pencil guides + open cream,
  no wedge; nape = single contour + ear-junction convergence; roach =
  monotone ink trace (y593→552, x280→880; no crest); edges = pale-belly-
  consistent, no flip — all REJECT; merge outcome unchanged.

## 8. R2/R3 exit

- Corpus: MEM-050 (closeup-coverage rule), MEM-051 (driver-death
  record reconciliation), MEM-052 (value-probe merge rule) — written;
  seed set 49 → 52.
- Playbook: v1.4.1 → **v1.5.0** — §6 gains the closeup-coverage
  CORRECTION (MEM-050); §7 gains the value-probe CORRECTION (MEM-052).
  Changelog prepended.
- METRICS.md: recall-table row IV (23 pair findings, 1 not already
  logged — internal recall 0/1-class, framing gap), stage-0 §37
  prediction outcomes (2 materialized / 1 partial / 3 none), §12
  item-6 hit-rate 6/8 (5–6/8 on #2's counting), stage-IV interim
  notes. Redos table: no new rows expected (014 is a fix-forward
  polish, not a redo).
- agent-mem: sync after the final gate + commit.
- Commit: kerros local-only (NO remote), after the final §6 gate on
  the post-014 state and this file's completion.
- Resolved: batch 014_rumphalo accepted (verify 15/15, cursor 015,
  review round 038 consumed); final gate §5b PASS; reviewer
  reconciliation closed (one pair, two text states — §6/§7).
- R3 handoff: vacuous — stage IV is the arc's final row (playbook §4);
  no next stage exists to hand. The distillates above (corpus,
  playbook v1.5.0, metrics, this record) are the terminal state; the
  fox3 painting arc (stages 0–IV) is COMPLETE at this commit.
