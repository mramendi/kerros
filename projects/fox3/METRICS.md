# fox3 METRICS ledger (PLAYBOOK §12)

Baselines to beat (fox2, 2026-11-25): gate defect recall **0/12** vs the
fresh-eyes pair's ground truth; 4 redos; 1 self-caught geometry defect
pre-paint; final PASS overruled. fox3 targets: recall ≥ 8/12-equivalent
caught by internal gates pre-pair; zero crop/numeric-proxy verdicts.

Cumulative; updated at every stage exit. Do not round up honestly-failed
numbers.

## Recall table (pair findings not already logged by internal gates)

| Exit | Pair findings | Not already logged by internal gates | Running recall |
|------|---------------|--------------------------------------|----------------|
| I | 13 (ds1) + 8 (glm1, overlapping) | 2 (head-reads-small with no stop; nose/jaw orphan dash) — the other convergent defects were already caught/being fixed in the R1 gate round in progress when the reviews landed | 11/13-class caught internally (2 missed by gates, caught by pair) |
| II | 13 (glm2) + 13 (ds2) | 5 adopted-class items my gates had not logged: stray ink line into empty green right of the head (both reviewers); tail-right pale gutter; back-crest line-to-paint gap; tail mid-band too pale (ds2 luminance receipt); background/ground ~8–10% L too light (ds2 receipt) | stage-II internal gates caught 3 blocking defects pre-pair (eye/nose paper holes, near-ear cup, tail-root wedge) but missed the 5 above — recall this stage ≈ 3/8-class; the pair remains load-bearing |
| IV | 23 (ds 038: 11 + glm 038: 12, snapshot state; ds's post-merge self-edit → 10 final items, see STAGE4 §6) | 1 (rump-peak topline bleed — dark warm wash crossing the committed ink contour onto the backdrop, ΔG=41 probed; halo class) | 0/1-class: the stage's only real defect was found by the pair, not the internal gates — the zone sat outside every pre-gate closeup frame (framing gap, → MEM-050). 22/23 findings rejected on receipts (coordinate drift, committed-design relitigations, native-res dissolutions). ds self-edit items (chin/nape/roach/edges) natively verified + rejected; roach refuted by ink probe. One pair, two text states — no second pair |

## Redos

| # | batch/slug | one-line cause | justified? |
|---|------------|----------------|------------|
| 1 | 000_heads (parent) | far-ear base corners floated ~118px above the crown line (seated at overlay y 540; crown there ~570-635) — detached-read at thumbnail | yes — caught in my own gate before any fork painted |
| 2 | 001×3 (a,b,c) | shared-geometry gate defects: silhouette throat crossed the face, legs open-bottomed (no toe lines), back_arc/neck_back double-lined the crown rise | yes — one redo fixed all three forks (shared geometry), caught pre-pair |
| 3–10 | parent 000+001 ×4 redo cycles (fix7–fix10) | R1-merge topology restructure + occlusion order flip (MEM-031: hn leg IN FRONT of tail) + catmull corner fixes (MEM-035) + nose-arc spur | yes — each redo issued from a cited view; the alternative (painting on a doubled ribbon/phantom edge) is fox2's failure |
| 11 | 002_backdrop v1 | brief's 9-mask fox-cut missed nose/ear tips — sage washed onto them (worker's own numeric audit caught it; extended the cut) | yes — worker-caught, inside cap |
| 12 | 003_coat v1 | worker improvised a 3-value rust scheme instead of the brief's zoning list (no rump taupe/flank/belly/tail bands/leg strips) — caught by its own look against the brief | yes — spec deviation self-caught; same cycle also fixed union-over-bib, tail paper hole, rump falloff direction |
| 13 | 006_face_darks | (near-redo) worker dry-run previews caught soft-smudge eye / pale crescent nose / warm-lens wedge BEFORE accept — no accepted redo needed | n/a — dry-run discipline avoided the redo |

## Brief corrections (worker-caught spec/doc defects)

| # | what the worker caught | fixed where |
|---|------------------------|-------------|
| 1 | WASHES.md "eye/nose stay UNPAINTED (stage III)" produced paper-white bite-outs — reserved ≠ unpainted (005 gate defect 1, fixed in 006) | brief wording rule MEM-037; PLAYBOOK §4/§6 corrections |
| 2 | WASHES.md "rump = palest zone" + fixed taupe alphas impossible under glaze-only paint — worker held base back, flagged in ASSUMPTIONS | ruled correct (MEM-038); PLAYBOOK §8 correction |
| 3 | WASHES.md fox-cut mask list (9 masks) missed nose/ear tips — sage on the nose at 002 v1 | worker extended the cut inline (no geometry edit); brief lesson folded into MEM-037's class (spec completeness for cuts) |

## Stage-0 prediction vs outcome (scored at stage IV)

Prediction (pre-paint, STAGE0.md, rewritten at stage-0 exit from the
Round-B pair's merged list): 1 head construction (3/4 + low-carried +
down-tilted muzzle) · 2 dark-on-dark merges (stockings ↔ tail tip ↔
belly shadow) · 3 tail hang (straight-down plume behind hind leg, high
root) · 4 silhouette policy (fluffy vs clean, scallop-where-clumps) ·
5 coat zoning + background value plan · 6 stylization trade (lean photo
vs cute target).
Outcome: (at stage IV) 2/6 fully materialized as defects (3 tail-root
wedge at stage II, fixed 006; 4 silhouette topology at stage I, fixed
pre-accept; 5 as the stage-II value defects 007 F4/F5), 1 partial
(3: one real defect — root wedge — plus a persistent "flat plank"
fidelity note rejected on committed structure at both stage-III and
stage-IV pairs), 3 not materialized (1 head construction neutralized
by the 35.9° measurement; 2 dark-on-dark separation held everywhere
via geometry light-gaps; 6 stylization trade resolved deliberately —
"thin front legs" reads are fidelity notes on committed geometry).
Plus the stage-III interim fur-grain prediction: flank grain
~top-to-bottom reads well at 1:1 — CONFIRMED at the row-IV closeups
(g5_headright, d7). Verdicts itemized in STAGE4.md §7.

## Proxy-temptation events (times a number almost stood in for a look)

| # | what almost substituted | what was done instead |
|---|-------------------------|-----------------------|
| 1 | HSV-mask bbox/probe numbers for fox body landmarks (stage-0 prep; warm background bracken flooded the mask — bbox spanned the whole frame) | probe declared VOID; landmark sheet built from gridded eyeball + closeup views; truth deferred to the §9 landmark-overlay check |
| 2 | `verify: OK — 2 checkpoints bit-exact` after adopting fork C almost stood as the adoption gate | bit-exact proves determinism, not quality — the verdict issued from the regenerated whole-canvas view (adopt_whole.png) LOOKED at, verify recorded as support only |
| 3 | fix5 whole-canvas "pre-R1 ghost" PANIC almost triggered a blind re-author | pixel-stat probe + geometry introspection proved the checkpoint held the R1-fixed state — the downscale read was wrong; lesson recorded MEM-034 (a verdict needs a cited look, and thin 2px lines vanish at thumbnail scale — closeups at native res are the instrument for line-level verdicts) |
| 4 | 006 whole view read BLUE — almost issued as a catastrophic paint defect | channel-order reasoning (closeups warm + converted, whole blue + unconverted) identified the VIEW script as the defect; re-derived through the converted path and re-looked before any verdict (MEM-039) |
| 5 | R1 merge: glm2's "topline 10%H too low / eye 43–44%W" claims almost adopted as defects | frame re-expression (canvas 43.5%W IS photo 47%W) + sheet check rejected them (MEM-040); ds2's measurements + the sheet stand |

## Stage-0 review hit-rate (scored at stage IV)

Pair's pre-paint "what will be hard" list (stage-0 blind reviews,
merged at stage-0 exit — 8 convergent items in STAGE0.md): (merged
2026-11-26) → items materialized as defects: 6/8 (5–6/8 depending on
#2's counting: #3 tail hang, #4 silhouette, #5 zoning/value, #7
ground contact, #8 background value, plus #2's leg half; #2's
dark-on-dark half held). Every materialized item was caught and fixed
before stage IV — the pair's difficulty list predicted where the
paint would actually leak.

## Stage-I interim notes (2026-11-26, updated at the R1 gate)

- Overlay check (§9 mandate): near-ear-tip x settled (ds 41%W confirmed,
  driver 45%W rejected, refined 41.5%W); muzzle axis MEASURED 35.9° below
  horizontal (pair band 35–40°); head turn mild 3/4 ~10–20° toward camera.
  Sheet VERIFIED; details in LANDMARKS.md header.
- Fork farm: A contour-first+ghosted pencil (RUNNER-UP — grammar fine,
  policy faint at thumbnail), B mass-rings (ARCHIVED — parametrized rings
  now round, grammar loses 2nd project running), C contour-first+COMMITTED
  ink (WINNER — MEM-002 confirmed at underdrawing scale). Adopted by
  file-level copy; `verify` bit-exact OK. Verdicts in FORK.md files,
  losers archived to studies/fox3-{a,b}/ with after-images.
- Gate rounds: 2 pre-pair + 5 R1-fix rounds (fix6–fix10); final §6 whole-
  canvas PASS with receipts (STAGE1.md §5). Zero proxy-only verdicts.
- R1 pair: 13 ds findings + 8 glm findings merged — 7 structural adopted
  (throat junction, paw arcs, tail single-coverage + tail_brush, haunch
  emergence, committed face, head enlargement + stop, ear broadening);
  proportion/carriage claims REJECTED against measured pixels (MEM-033,
  3 contradiction entries in corpus). MEM-030 mitigation held through 2
  provider blocks (review completed on-disk both times).
- Process receipts (MEM-034): fix4 verdict written from a truncated image
  read (no look) — caught by the fix5 whole-canvas contradiction; two
  rebuild chains ran with swallowed output. Both rules now in PLAYBOOK §6.3b.

## Stage-II interim notes (2026-11-26, stage exit)

- Wash mechanics settled from engine source (MEM-036): one canvas, log
  order the only stacking; multiply route adopted (glazes over committed
  ink); layers = organization tags only. 4 wash batches + 1 gate-fix batch
  + 1 R1-fix batch (007 in flight at ledger-update time; its receipt lands
  in STAGE2.md §8).
- Worker relay: 2 grunter dispatches, 2 accepted redos (both inside cap,
  both worker-caught), verify OK 7/7, 2 ASSUMPTIONS ruled by driver
  (rump hold-back MEM-038; far-ear blade — verified good).
- My gates: 005 CONDITIONAL PASS (3 blocking defects, all fixed in 006 —
  eye/nose reserved-as-paper = brief spec defect MEM-037; near-ear cup;
  tail-root wedge), 006 PASS.
- R1 pair (stage exit): ds2 13 findings + glm2 13 — merged per MEM-033/
  040/041: 5 adopted (stray line, back-crest gap, tail gutter, tail
  mid-band value, background value) → batch 007; proportion/carriage
  claims rejected on frame re-expression + sheet (topline-height, tail-
  structure-inverted, chest-keel-V, eye-position); contradictions
  recorded (MEM-041). Reviewer tile color reads were poisoned by the
  pack's channel bug (MEM-039 corollary) — noted, shape reads unaffected.
- Proxy-temptation events #4–#5 logged (blue-view panic; frame-mismatch
  adoption near-miss). Zero proxy-issued verdicts: every gate/merge verdict
  cites a viewed image + region.

Driver-under-grade events (the pair mechanism catching the rubric):
Round A — d1 near-frontal head graded "mild 3/4" by driver, "~70–90°
off body axis" by both reviewers → reference REJECTED, re-pick
(mechanism WIN, no paint spent). Round B — p2 head graded "strict
profile" by driver, "mild 3/4" by both → reference KEPT (inside the
allowed class), under-grade recorded, head promoted to most-scrutinized
region. Pattern: this driver under-grades head turn; stage-I overlay
must measure head angle explicitly, not eyeball it.

## Stage-III interim notes (2026-11-27, stage exit)

- Painting: 5 worker dispatches (A fur/edges, B sock-feather-2+face,
  C back-rim, D R1-fixes), 7 accepted batches (008–013 + redo), verify
  OK 14/14 cumulative bit-exact. All multiply-route; no gouache needed
  (the ruled-deviation path stayed unused).
- Worker redos: 1 total (B's tail_tip guard — criterion-governed,
  611→4 px contamination). Driver spec defects caught pre-paint: 5
  (B tail-tip kiss; D's four stop-round findings — canvas_reading
  marker, mask roster, roll sign, paper-premise MEM-048). All fixed in
  briefs; none survived to a gate.
- Stop-and-ask wins: B 2 assumptions ruled; D 1 stop round (4 findings),
  recalibrated brief + same-session continuation — the Q4 recalibration
  (band-tint instead of paper-fill) is the stage's biggest pre-paint save.
- My gates: 008 PASS / 009 conditional (fix-forward 010) / 010+011 PASS
  / 012 PASS / 013 PASS — every verdict a viewed native-res image +
  region (zero proxy-issued verdicts; proxy temptations declined: 0).
- R1 pair (stage-III exit, checkpoint 012): r1a (DeepSeek lineage) 15
  defects, r1b (glm-5.3-flash) 13 — strong independent agreement on
  seams/halos/contact/tip. Merge: 5 ADOPT (all pixel-verified in native
  crops before adoption: haunch paper seam, coat value step, withers/
  tail halos, paw contact, tip boundary) / 7 REJECT (committed geometry,
  stage-0 pushes, style) / 6 DEFER (construction lines, sub-threshold
  bleed, garnish). Reviewer coordinates re-expressed by anchor before
  verification (MEM-040); sheet not needed — no contradiction escalated.
- New proxy-temptation near-miss: the naive same-fraction reference
  crop for the back-rim judged foliage as "reference" — caught by
  reading the crop before believing it (MEM-047). No verdict issued.
- Prediction ledger (stage-0 §37 items scored at stage IV, unchanged
  this stage; fur-texture prediction: grain direction ~top-to-bottom on
  flank reads well at 1:1 — row-IV final gate to score).

## Stage-IV interim notes (2026-11-27, stage exit)

- Phases 1–3 (pre-pair): driver closeup pass on committed 013 — 9
  native closeups, all clean; mass-completeness MEM-037 PASS with 9
  receipts (no dark at bare wash value); light logic COMPLETE (topline
  rim, contact shadows, backdrop diagonal, ground band all present and
  consistent); pre-pair §6 gate PASS. Polish relay skipped pre-pair.
- R1 pair (round 038, checkpoint 013): ds-038 (DeepSeek lane) 11
  findings, glm-038 (deeprelay glm-5.3-flash) 12 — merged claim-by-
  claim against geometry source + driver-regenerated native crops +
  numeric probes: 1 ADOPT (rump-peak topline bleed, ΔG=41 — halo
  class), 22 REJECT with receipts (tail plank/seam/value-inverted =
  committed structure + stage-0 item-3 attachment + r1a precedent;
  crown patch = backdrop between ears; ankle pale bands refuted
  numerically — hind strip probed DARKER than sock; back band =
  committed 008/012 paint; face/ears/proportions = accepted design
  MEM-033; contact tone refuted at all four feet). Reviewer-vs-
  reviewer contradiction (tail fused vs seam) dissolved at native res
  (MEM-040/041 arbitration).
- Harness event (novel): dispatching driver session died mid-review —
  its two reviewers were resumed by sessionID and DELIVERED to disk;
  a second driver incarnation resumed, drafted §7 + merge-prep (one
  bad pre-ruling: rump bleed called "sub-threshold" — refuted by
  probe, corrected in STAGE4.md §6), then died before the merge; a
  third incarnation (this record's author) completed §6/§7 from the
  delivered reviews + own re-verification. The resumed ses_de5565*
  sessions WERE the gate pair (ds/glm-038 themselves) — driver #3's
  first record miscounted them as a second pair; one pair, two text
  states (merge snapshot vs ds's post-merge self-edit), reconciled in
  STAGE4 §6. Lesson → MEM-050, MEM-051.
- Paint: batch 014_rumphalo (single masked screen lift, seed 601,
  zero-guards on silhouette/ink/tail) dispatched to grunter from
  FUR5.md — receipt + final §6 gate on checkpoint 014 lands in
  STAGE4.md §8/§6.
