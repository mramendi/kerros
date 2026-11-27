# fox3 — STAGE III record (fur/detail) — IN PROGRESS

Driver: fox3 stage-III session (GLM 5.3 Flash primary lane; workers on
free lane via grunter). Playbook v1.4. Stage II exit state per
`STAGE2.md` §9–§10; this file continues from there.

## 1. §0 boot (this session, 2026-11-26)

Read whole: PLAYBOOK v1.4, CLAUDE.md, STAGE0/1/2, geometry.py,
LANDMARKS.md, corpus/MEMORY.md (all 42; MEM-027..042 in focus), METRICS,
manifest, WASHES.md + R1FIX.md (brief formats + deviation precedent),
docs/review-brief-template.md, fox2/FUR.md. Own-eyes looks through one
RGB→BGR path (`/srv/ssd/tmp/opencode/fox3-stage3/view.py`, MEM-039):
regenerated `stages/007.png`, whole canvas + reference, and 11 native
closeups (s3_face/head/backrim/tailmid/hindpaws/socktops/bibjaw/
pawfn/eye/ears/nose). Manifest at boot: 8 accepted batches, cursor 008,
layer socks, review next 030 (round counter read 31 by status; manifest
authoritative at exit).

## 2. Pre-paint rulings (stage-III owner judgments)

1. **Forehead "stray line" (ds2) — NO PAINT.** Lines near the ears are
   owned committed ink: `head_back`, `head_front` crown→brow run, ear
   triangles in `batches/001_c_inkline.py` (grepped, this session). The
   true strays died in 007 F1 (STAGE2 §8). Paint would corrupt anatomy.
2. **Contact-pool bloom ring — acceptable as-is.** Reads as shadow
   falloff at native res (s3_pawfn). Carried to the §7 pair: if both
   reviewers flag it, it becomes an R1 item; otherwise closed.
3. **Angle-units ruling (relay A ASSUMPTION 1) — ACCEPTED AS-IS.**
   FUR.md's angles were ported verbatim from fox2's ACCEPTED fur batch;
   fox2's brief states the quirk explicitly: "The angles look like
   degrees but the engine reads radians — that quirk is part of the
   tuned look; keep them verbatim and do not 'fix' them"
   (projects/fox2/FUR.md). The flank's "hangs down" label was
   aspirational in fox2 too; resulting near-parallel grain is
   taste-conformant. No conversion pass.

## 3. Dispatch A — `FUR.md` → batches 008_fur, 009_edgeres

Brief `projects/fox3/FUR.md` (driver-written; WASHES.md format). Worker:
grunter, fresh session, spec-only. Result per worker report: done,
10/10 verify, no redos. Two ASSUMPTIONS (angle units; rump op held per
MEM-038) — both ruled above.

### §6 gate on 008+009 (driver, own views from checkpoints)

Views via `gate.py` from checkpoints 008/009: whole (g9_whole) + native
closeups (g9_flank, g9_bibedge, g9_temple, g9_tailroot, g9_rump,
g9_sockh, g9_sockf, g9_back).

- **008_fur — PASS.** Coherent directional grain; ink reads through
  everywhere; fox correct at glance. Temple heal patch re-integrated
  under crown hatch (g9_temple) — MEM-042 dictionary item CLOSED. Bib
  edge broken with pale ticks; the 714px cream-overlap boundary reads
  bone-on-bone invisible (g9_bibedge). Tail root seated, grain over
  both bands (g9_tailroot). Rump remains palest — worker receipt L
  0.466→0.466 with chroma lowered (g9_rump); MEM-038 guard held.
- **009_edgeres — CONDITIONAL PASS.** Hock/elbow ticks good; the light
  gap between tail tip and near hind sock survives (g9_sockh). Sock-top
  feathering landed but under-powered (worker self-flagged): cuts read
  less mechanical but still near-straight at 1:1 (g9_sockf). Ruled:
  fix FORWARD with a stronger pass in relay B (010), not a redo.

## 4. Dispatch B — `FUR2.md` → batches 010_sockfeather2, 011_facedetail

Brief `projects/fox3/FUR2.md` (driver-written; spec-only, one
authoritative region expression per pass; `np.maximum` unions; seeds
521–524, 531–537; no cv2). Worker: grunter, fresh session
(ses_de5f54bf9ffeZGJtsWwb8IkJHF). Result: done, **12/12 verify**, 010
after ONE redo, 011 clean.

**Worker redo (accepted as correct reconciliation):** 010's verbatim
hind region provably overlapped `tail_tip` (measured x226–265,
y1041–1090); v1 failed the batch's own "0 changed px on tail_tip"
criterion (611 px >1/255, 19 px visibly lightened near-black→rust).
Ruling: the criterion governs over the spec'd region expression; fixed
forward via the one allowed redo — both hind regions subtract a 5-px
dilation of `tail_tip`. Final receipts: tail_tip 4 px >1/255, max
0.0063 (1.6/255), 0 px above 2/255; light gap intact. **This is a spec
defect of the driver found for free** (the hind sock band and the
tail-tip mask genuinely kiss); recorded for R2.

**Worker ASSUMPTION 1 — accepted:** the brief's `s3_sockf.png`
before-picture path was a driver filename slip; the real post-009
before-pictures are `g9_sockf.png`/`g9_sockh.png`, which the worker
used. No impact.

### §6 gate on 010+011 (driver, own views from checkpoints)

Views via `gate2.py` from checkpoints 009|010|011 (before|after stacks,
mask-bbox-derived crops): g10_whole, g11_whole (downscaled), g10_sockf,
g10_sockh, g11_eye (4×), g11_nose (4×), g11_tear3 (3×), g11_jaw (2×),
g11_head2x.

- **010_sockfeather2 — PASS.** Front socks: straight cuts broken by
  crossing rust hairs, soft value ramp up the leg, no separate stripe
  (g10_sockf). Hind socks: cuts broken; tail-tip dark mass isolated;
  light gap intact (g10_sockh). At whole scale socks still read as
  socks (g10_whole/g11_whole).
- **011_facedetail — PASS.** Eye: flat almond with pencil ticks →
  deepened almond (centre lum .088→.057), ticks muted, faint socket
  ring, ONE soft catchlight upper-forward inside the dark (4× g11_eye).
  Nose: subtle upper-left sheen (UL .207→.406), button still dark
  against creams, no white dot (4× g11_nose). Tear-line: thin dark
  mark from the almond's lower rim toward the muzzle, replacing the
  pencil stub (3× g11_tear3). Jaw/muzzle: soft warm form, creams one
  mass; only >.05 cream-ring change is the tear-line's own ink (2×
  g11_jaw). Head at 2×: face reads alive; forehead owned ink
  untouched (g11_head2x). Whole view: catchlight reads even
  downscaled (g11_whole).
- Fringe receipt: 124 px outside batch regions at ≤.0086 (<2.2/255) —
  glaze wobble, below visibility, accepted.

## 4b. Dispatch C — `FUR3.md` → batch 012_backrim

Grounded in fresh looks: canvas back (g11_back_canv) has the pale rump
wedge but no forward rim; reference back (g11_back_ref — the
reference's own fox, red-dominance bbox; the naive same-coords crop was
invalid, foxes occupy different frame fractions) shows a pale warm rim
along the topline, widest/brightest at rump/hip, gone under the neck.
Brief `projects/fox3/FUR3.md`: ONE screen pass (col (0.86,0.78,0.64),
op 0.32, seed 541) riding 008's gate-approved back band, narrowed to
the topline strip and tapered to zero by x=1050; cream cuts keep creams
out. Worker: grunter (ses_de5ce33d3ffey63JabcEkSTCTx). Result: done,
**13/13 verify**, no redo. Numerics: changed px bbox x150–1012 (ends
500+ px before the shoulder), max Δ 0.227 at the hip, taper
0.216→0.007, zero changed px below y900, background Δ=0.000 except a
~.005–.011 two-px contour feather (under noise floor).

### §6 gate on 012 (driver, own views from checkpoints) — PASS

Views via `gate3.py` from checkpoints 011|012: g12_ab_back, g12_ab_hip
(2×), g12_whole. Rim hugs the topline, brightest over the hip; quiet
value bridge at whole scale; taper dies before the shoulder (matches
reference); silhouette edge clean, rump stays palest. Dictionary item
"pale back-rim light-catch" CLOSED.

## 4c. Dispatch D — `FUR4.md` → batch 013_r1fix2 (stop-and-ask, recalibrated, ACCEPTED)

R1-fix batch: P1 coat unify (551), P2a/P2b/P2c band-tints (552–554),
P3a/P3b contact occlusion (555/556), P4 tip bridge (557) — all glaze.

**Worker stop-and-ask (round 1, ses_de5804576ffe11p5Ib70HN0zPZ):**
blocked before ANY edit on four real spec defects, all with verbatim
receipts — D1: `canvas_reading()` is a marker returning None (content
is injected `cv`; api.py:243-245, session.py:161); D2: `fox_masks()`
has no `tail_brush` (ink_paths-only name); D3: my roll sign was
backwards (boundary is the tip's TOP edge, y≈1048–1072; −18 leaves 31
px outside `tail`, +18 leaves 2,335); D4: my lum>0.845 "paper-fill"
gate was a 31-px no-op — body max lum is 0.716, the seam/halo bands
are WASH-VALUE paint (means 0.43–0.51), not paper; their pale read is
a green-grey cast against darker neighbors. All four accepted;
FUR4.md recalibrated (seven passes, band-tint regions from the
worker's measured windows, `body` = torso∪tail∪haunch with head AND
neck excluded, roll −18); worker continuing same session. **Four more
driver spec defects found for free** — the stop-and-ask rule paying
for itself; R2 material.

### §6 gate on 013 (driver, own views from checkpoints) — PASS

Views via `gate4.py` from checkpoints 012|013: g13_neck (2×),
g13_seam, g13_tip (2×), g13_paws, g13_whole. Neck junction: barrel now
reads terracotta matching the head — the before's pink-vs-red cliff is
a gradient; withers band warmed (worker receipt 0.510→0.476). Seam:
the thigh strip reads as a warm sandy value step between panel and
body, paper-crack read gone (0.475→0.440). Tip: cap grows out of the
brush, feathered top boundary; light gap to the hind sock survives.
Paws: soft warm contact falloff grounds all four; no hard cast. Whole:
head and barrel one paint, fox grounded and richer; creams/head/socks
untouched (worker numerics: outside sanctioned support 0 px >0.01;
head core max Δ0.0049; wedge palest-by-chroma preserved 0.491→0.507
vs torso 0.553/haunch 0.537/tail 0.572). **R1 adopt-items CLOSED.**

**Stage-III painting complete: 14 accepted batches (000–013), verify
OK 14/14 bit-exact, cursor 014.** Defect dictionary: all items
CLOSED or explicitly dispositioned (§8); deferred style items handed
to stage IV (§10).

## 5. §7 fresh-eyes pair review (R1, stage-III exit)

Pack regenerated from checkpoint 012 (`pack.py 012`; 14 files, fulls
+ 2×3 native tile grids, q90, ≤ ~1MB/image). Brief
`/srv/ssd/tmp/opencode/fox3-stage3/review/REVIEW-BRIEF.md` — fox2
template + this project's medium facts (construction lines, paper
white, crop reframing, and the MEM-033 guard: low head / steep muzzle
is measured-and-deliberate) + MEM-030 mitigation (ONE image per
message, incremental writes). Reviewers dispatched background,
dictionary-blind:
- r1a: `general`, DeepSeek free lane (ses_de5a0ff8cffeW2u6dKro0a3xPG)
- r1b: `general` pinned `deeprelay/deeprelay/glm-5.3-flash`
  (ses_de5a0ff87ffe30JAbfZGrm32TY) — doubled provider prefix is the
  accepted string (PLAYBOOK §7).

Both returned 2026-11-27 (r1a 15 defects, r1b 13; strong agreement on
the saddle/seam, tail read, coat split, flat ground contact, wireframe
cluster). Full texts at
`/srv/ssd/tmp/opencode/fox3-stage3/review/review-r1a.md` and
`review-r1b.md`; merge in §6 below.

Merge on wake per MEM-033/040/041: structural findings adopt wholesale;
proportion/carriage claims need pixel citations (measured overlay
wins); sheet arbitrates reviewer-vs-reviewer; coordinates
frame-relative — re-express before adoption. R1 deliverable: both
reviews verbatim to controller, unmerged.

## 6. R1 merge (pair review of checkpoint 012) — driver arbitration

Both reviews delivered to controller VERBATIM, unmerged (r1a DeepSeek,
r1b GLM-deeprelay; full texts in
`/srv/ssd/tmp/opencode/fox3-stage3/review/review-r1a.md` /
`review-r1b.md`). Coordinates re-expressed per MEM-040 (reviewer y-frame
compressed; x-anchors sound — verified against mask data). Sheet =
driver's own native-res looks (v_seam/v_cheek/v_withers2/v_belly from
checkpoint 012) + binding records.

### ADOPT → dispatch D (`FUR4.md`, batch 013_r1fix2, all multiply-route)

| Item (reviewer) | Pixel verdict | Fix |
|---|---|---|
| Rump–tail junction: pale seam at haunch (r1b#1, r1a#3/appendix) | VERIFIED — paper strip inside haunch contour ~(x330–390, y640–890), hard edge vs panel; MEM-037 paper-hole read | P2 paper-fill (lum-gated glaze over haunch/torso/tail) |
| Head/body coat value split (r1b#3, r1a#8) | VERIFIED in v_withers2 — salmon shoulder vs terracotta neck, visible step | P1 body unify glaze (toward terracotta; honors stage-0 terracotta-flank push by ADDING, not desaturating) |
| Line/fill out of register: withers + tail-left halo (r1a#4) | VERIFIED in v_withers2 (pale band under back line at withers→neck) and v_seam (tail-left) | P1+P2 cover (paper tints under multiply; rump_pale excluded) |
| No ground contact (r1a#9, r1b#6) — pair overrules §2.2 | Bloom ring reads as falloff but too quiet; hind paws ungrounded | P3a/P3b occlusion glazes on contact_shadow + paws (keep falloff character; no hard cast shadow — style) |
| Tail-tip abrupt value step (r1b#2 structural part) | Seen in v_seam (hard top edge of dark tip) | P4 np.roll(tail_tip) bridge glaze |

### REJECT (with binding citations)

- **Tail recolor to charcoal / reshape (r1b#2, r1a#5):** committed
  stage-I/II structure (tail masks, TAIL_* frozen); stage-0 saturated
  chroma + near-black darks push; style = flat masses. Fidelity note,
  not defect. Tip-step softening adopted instead (P4).
- **Leg/torso restructure — posts, brisket, parallel pairs, toe detail
  (r1a#1/#2, r1b#9):** stage-I committed geometry, out of stage-III
  (fur/detail) scope; would need undo past three accepted stages.
  Stylization was accepted through rounds 023–029. Recorded as
  fidelity notes for any future rework stage.
- **Topline flattened (r1b#7, r1a#1 part):** geometry overlay-verified
  (LANDMARKS); carriage claims already rejected with prejudice
  (MEM-033 lineage).
- **Sock bands should run up the leg fronts (r1a#1):** band-sock design
  accepted stage II; tops feathered 009/010.
- **Eye black/oversized, nose oversized, muzzle blunt (r1a#7/#10,
  r1b#12):** stage-0 face design binds; nose deliberately enlarged in
  006; cute/blunt push is the style.
- **Ears solid dark (r1b#5, r1a#8 part):** near-black darks push +
  stage-I committed ear ink; far-ear-as-wedge is standard flat-style
  depth cue.
- **Background bands/temperature, right-side flatness (r1a#15,
  r1b#13 part):** stage-0 three-band design (sage ground deliberate).

### DEFER (design-guarded or sub-threshold)

- Cheek "stray stroke" (r1b#4 part): VERIFIED as pencil-weight guide
  line (v_cheek) — construction lines are by design (brief's medium
  facts); no paint.
- Doubled mouth/jaw lines, muzzle-top ink weight (r1b#4): committed
  ink (mouth, jaw_guide, nose_arc); reads as intended linework.
- Uniform hatch (r1a#13, r1b#11): garnish; more passes risk mud.
- Belly orange bloom below line (r1a#2 part): v_belly shows soft
  watercolor bleed, sub-threshold at 1×.
- Chest-ruff hook (r1b#4 part): matches stage-II gated anatomy ruling
  (slight point correct); no adopt without more.
- Throat ruff paleness (r1b#3 part): needs stage-0 face-design check;
  likely design.

## 7. Remaining stage-III plan

- ~~Back-rim light-catch~~ **DONE** (012, gate PASS §4c).
- ~~§7 fresh-eyes pair review~~ **DONE** — both reviews in, merged §6.
- ~~Back-rim light-catch~~ **DONE** (012, gate PASS §4b).
- ~~§7 fresh-eyes pair review~~ **DONE** — both reviews in, merged §6.
- ~~Dispatch D (R1 fixes)~~ **DONE** — 013 accepted 14/14, gate PASS §4c.
- **R2 learning commit** — corpus MEM-043..049, playbook v1.4.1
  amendments, METRICS fold (this exit).
- **R3 handoff** — §10 below; `handoff_session` to stage IV driver.
- Local-only commit of kerros at exit.

## 8. Defect dictionary disposition (running)

| Item | Disposition |
|---|---|
| stocking top cuts straight | 009 softened; 010 strengthened — PASS; r1a still reads bands as hard (fidelity/taste, deferred) |
| tail mid-band flatness | 008 grain over both bands; pair reads tail flat/wrong-color as fidelity note (rejected: committed structure + stage-0 chroma) |
| dome-right heal patch | CLOSED — re-integrated in 008 (g9_temple) |
| pale back-rim light-catch | CLOSED — 012_backrim, gate PASS (§4c) |
| bib edge softening + jaw shadow | 008 bib edge; 011 jaw shadow — PASS |
| leg articulation ticks | 009 hock+elbow — PASS |
| muzzle jaw depth | 011 muzzle-depth glaze — PASS |
| forehead guide-line | CLOSED — ruled owned ink, no paint (§2.1) |
| contact-pool bloom ring | pair partially overruled §2.2 — P3a/b occlusion glazes adopted (batch 013, pending gate) |
| eye/nose masses awaiting detail | 011 — PASS (catchlight, tear-line, sheen) |
| NEW from R1: haunch paper seam | VERIFIED (v_seam) — P2 paper-fill (batch 013, pending gate) |
| NEW from R1: head/body coat step | VERIFIED (v_withers2) — P1 unify glaze (batch 013, pending gate) |
| NEW from R1: withers/tail-left halo | VERIFIED — P1+P2 cover (batch 013, pending gate) |
| NEW from R1: tail-tip hard boundary | P4 bridge glaze (batch 013, pending gate) |

## 9. Metrics notes (stage III, running)

Gates run on driver-generated checkpoint views: A yes (8 views), B yes
(10 views), C yes (3 views). Worker redos: A 0, B 1 (criterion-governed
tail_tip guard), C 0. Driver spec defects found by workers: 1 (B's
tail_tip kiss — guard added in FUR4 regions). Driver filename slip: 1
(B's before-picture path). Driver-under-grade events: 0. Proxy
temptations declined: 0 so far. R1 pair: 2 reviews (r1a 15 defects,
r1b 13), merged with 5 adopt / 7 reject / 6 defer dispositions, all
cited (§6). Dispatch D stop-and-ask: 4 real spec defects caught
pre-paint (Q4 the substantive one — paper-premise wrong; band fix
recalibrated to warm-tint glazes, seeds renumbered). Gate on 013: 5
driver views, PASS. Worker redos total stage III: 1. Driver spec
defects: 5 (1 B tail-tip kiss, 4 in D's stop round — all caught
pre-paint or by criteria, none survived to a gate). Proxy temptations
declined: 0. (Fold into METRICS.md per §13 at stage exit.)

## 10. Stage-III→IV handoff (R3)

**State at exit:** 14 accepted batches (000_heads … 013_r1fix2), 4
layers (underdrawing/ground/coat/socks), cursor 014, verify OK 14/14
bit-exact. Checkpoints 000–013. Seeds used: 100s (ink), 401–455
(washes), 500s (fur/edge/face: 501–514), 551–557 (R1 fixes). Review
rounds consumed 023–029 (stages 0–II) + 030 (stage-III pair, two
reviews: /srv/ssd/tmp/opencode/fox3-stage3/review/review-r1a.md,
review-r1b.md); next round 031.

**What stage III added ( mechanics all multiply-route):** directional
hatch fur (008), sock-top feathering ×2 + articulation ticks (009,
010), face detail — eye glaze+catchlight, tear-line ink, nose sheen,
jaw shadow, muzzle depth (011), back-rim screen light-catch (012),
R1-merge glaze set — coat unify, 3 band-tints, contact shadow, tip
bridge (013).

**Stage IV (per PLAYBOOK §4 row IV): light, polish, final gate.**
Starting notes for the next driver:

- **Deferred style items (handed over, not defects):** r1a's
  stocking-band hardness and tail color-fidelity reads (rejected on
  committed structure + stage-0 chroma pushes — do NOT relitigate
  without new receipts); construction-line cluster around the head
  (design-guarded, DS review precedent); sub-threshold bleed (<2/255)
  at tail edges; cheek pencil-tick guide (~955–1010, 695–755).
- **Mass-completeness judgments remaining (row IV):** no darks sitting
  at bare mass-value anywhere observed in gates — verify explicitly at
  final gate (MEM-037).
- **No gouache was needed** stage III (all fixes multiply-route); the
  ruled-deviation path (R1FIX Q1) remains available with receipts.
- **Verified conventions:** reviewer coordinates are frame-relative —
  re-express by anchor before adoption (MEM-040); sheet arbitrates
  reviewer-vs-reviewer (MEM-041); angle literals ported from fox2 are
  RADIANS in the engine and the tuned look (fox2 brief verbatim
  receipt, STAGE3 §2).
- **Traps that bit or nearly bit stage III** (corpus MEM-043..049):
  canvas_reading marker-first (MEM-046), tail vs tail_brush roster
  (MEM-045), mask-region pixel-calibration before believing a spec'd
  region (MEM-047), paper-vs-wash premise check (MEM-048), 0-changed-px
  criteria surface spec defects for free (MEM-049).
- **Reference:** unchanged; LANDMARKS overlay-verified (head low,
  muzzle axis 35.9°). Stage-0 pushes BIND stage IV as they bound III.
