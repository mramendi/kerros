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

## Redos

| # | batch/slug | one-line cause | justified? |
|---|------------|----------------|------------|
| 1 | 000_heads (parent) | far-ear base corners floated ~118px above the crown line (seated at overlay y 540; crown there ~570-635) — detached-read at thumbnail | yes — caught in my own gate before any fork painted |
| 2 | 001×3 (a,b,c) | shared-geometry gate defects: silhouette throat crossed the face, legs open-bottomed (no toe lines), back_arc/neck_back double-lined the crown rise | yes — one redo fixed all three forks (shared geometry), caught pre-pair |
| 3–10 | parent 000+001 ×4 redo cycles (fix7–fix10) | R1-merge topology restructure + occlusion order flip (MEM-031: hn leg IN FRONT of tail) + catmull corner fixes (MEM-035) + nose-arc spur | yes — each redo issued from a cited view; the alternative (painting on a doubled ribbon/phantom edge) is fox2's failure |

## Brief corrections (worker-caught spec/doc defects)

| # | what the worker caught | fixed where |
|---|------------------------|-------------|
| | | |

## Stage-0 prediction vs outcome (scored at stage IV)

Prediction (pre-paint, STAGE0.md, rewritten at stage-0 exit from the
Round-B pair's merged list): 1 head construction (3/4 + low-carried +
down-tilted muzzle) · 2 dark-on-dark merges (stockings ↔ tail tip ↔
belly shadow) · 3 tail hang (straight-down plume behind hind leg, high
root) · 4 silhouette policy (fluffy vs clean, scallop-where-clumps) ·
5 coat zoning + background value plan · 6 stylization trade (lean photo
vs cute target).
Outcome: (at stage IV)

## Proxy-temptation events (times a number almost stood in for a look)

| # | what almost substituted | what was done instead |
|---|-------------------------|-----------------------|
| 1 | HSV-mask bbox/probe numbers for fox body landmarks (stage-0 prep; warm background bracken flooded the mask — bbox spanned the whole frame) | probe declared VOID; landmark sheet built from gridded eyeball + closeup views; truth deferred to the §9 landmark-overlay check |
| 2 | `verify: OK — 2 checkpoints bit-exact` after adopting fork C almost stood as the adoption gate | bit-exact proves determinism, not quality — the verdict issued from the regenerated whole-canvas view (adopt_whole.png) LOOKED at, verify recorded as support only |
| 3 | fix5 whole-canvas "pre-R1 ghost" PANIC almost triggered a blind re-author | pixel-stat probe + geometry introspection proved the checkpoint held the R1-fixed state — the downscale read was wrong; lesson recorded MEM-034 (a verdict needs a cited look, and thin 2px lines vanish at thumbnail scale — closeups at native res are the instrument for line-level verdicts) |

## Stage-0 review hit-rate (scored at stage IV)

Pair's pre-paint "what will be hard" list (stage-0 blind reviews,
merged at stage-0 exit — 8 convergent items in STAGE0.md): (merged
2026-11-26) → items materialized as defects: __/__ (at IV)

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

Driver-under-grade events (the pair mechanism catching the rubric):
Round A — d1 near-frontal head graded "mild 3/4" by driver, "~70–90°
off body axis" by both reviewers → reference REJECTED, re-pick
(mechanism WIN, no paint spent). Round B — p2 head graded "strict
profile" by driver, "mild 3/4" by both → reference KEPT (inside the
allowed class), under-grade recorded, head promoted to most-scrutinized
region. Pattern: this driver under-grades head turn; stage-I overlay
must measure head angle explicitly, not eyeball it.
