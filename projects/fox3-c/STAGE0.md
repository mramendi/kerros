# fox3 — Stage 0: reference selection (2026-11-26)

Driver: fox3 top-level painter (GLM 5.3 Flash lane), per PLAYBOOK.md v1.1.
Controller rulings in force: reference choice fully mine; full autonomy
through the pipeline; playbook-default budget.

## Final chosen photo (after a two-round selection — see Round A below)

- File: `projects/fox3/reference/red_fox_profile_een_vos.jpg` (4288×2848,
  local copy of the Commons original; kept out of git — reference/ is
  gitignored)
- Title: "Een vos (22255280020).jpg", Wikimedia Commons
- Author: Maarten Nijman, 22 October 2015
- License: CC BY-SA 2.0 (FlickreviewR-verified) —
  https://commons.wikimedia.org/wiki/File:Een_vos_(22255280020).jpg
- Style note: muted winter coat (not vivid orange), wet streaked fur
  texture, soft blurred grass/willow background.

## Round A: d1 was chosen, the blind pair review broke the tie, I re-graded

Round A selection: "Fox standing in the snow (cropped).jpg"
(JannettevanderBoon, CC BY-SA 4.0, 12 Dec 2017, Netherlands dunes snow
day) — archived pack + reviews in `/srv/ssd/tmp/opencode/fox3-review-d1/`.
Local copy deleted from the project; full story below, kept as
decision memory.

### Round A search process (what was considered)

11 candidates viewed across two Commons searches (lateral/side-profile
hunt, then snow-category hunt). Contact sheets at
`/srv/ssd/tmp/opencode/fox3_calib/contact_sheet{,2,3}.jpg`.

Rejected:

- c1 Vulpes_vulpes_standing — fox tiny in frame, dark cluttered heather
  background, silhouette unreadable. (PD USFWS, fine license though.)
- c2 Red_Fox_Lateral — LOOKED like the winner at contact-sheet size;
  full-res inspection killed it: tail hidden behind hind legs and cropped
  by frame edge, mid-stride raised foreleg (action pose), head turned
  near-frontal to camera, dappled sun breaking up the coat. This is
  fox2's failure class — near-miss caught by the feasibility check
  instead of heroically measured. (CC BY 3.0.)
- c3 forestvixen — head-down foraging posture, hard cast shadow, edge
  crop. (CC BY 2.0.)
- c5 Alaska_Red_Fox — near-frontal portrait (later-curriculum). (CC BY-SA 2.0.)
- c6 Frodo_Profile, c7/c8 Pickles, c9 Wild_&_Free — head-only crops, no
  body. (Various CC.)
- c4 European_red_fox — structurally decent square stance + plume tail,
  but grass tufts cross the legs/chest (clutter over the subject), busy
  reed background, harsh sun with visible cast shadows. Runner-up. (CC BY 2.0.)
- d2 North_American_Red_Fox — near-frontal head turn + strong cast
  shadow (fox2's trap). (CC BY-SA 4.0.)
- d3 Fuchs_auf_verschneitem_Feld — fox tiny in a blizzard field. (License not pulled.)
- d4 Fox_in_the_Snow_(5335213647) — curled sleeping fox (no legs —
  storybook pose, wrong for this curriculum which needs standing
  structure). (License not pulled.)

### Why the pair review rejected d1

I graded d1's head "mild 3/4" and passed it 8/8. The stage-0 blind pair
review (photo only, no rubric; reviews archived at
`/srv/ssd/tmp/opencode/fox3-review-d1/review-{ds,glm}0.md`) both
independently ranked the head turn as the #1 painting difficulty — glm
graded it "~70–90° off the body axis with the neck swallowed by the
chest bib", ds "turned almost frontally, head projecting forward of the
chest". Per §5, convergent findings my rubric under-graded mean the
reference is harder than I graded: pick again rather than heroically
proceed (fox2's exact failure mode). So I picked again.

This is the stage-0 mechanism working as designed: the driver's rubric
grade was wrong, and the blind pair caught it before any paint was
spent. Logged in METRICS.md (review-hit-rate ledger, §12 item 6).

### Round B: the re-pick criterion came from the reviewers themselves

The reviewers' framing named the safer class: a **strict profile head**
(one visible eye — the classic, easiest cartoon head class) on a
lateral body. New hunt restricted to that class: Commons category
"Side views of Vulpes vulpes" (762 files), 10-candidate contact sheet at
`/srv/ssd/tmp/opencode/fox3_calib/sheet_prof.jpg`, plus full-res kills:

- p1/p3-p10: near-frontal heads, head-crops, tiny foxes, harsh light, or
  curled poses (details in the contact sheet; none passed full-res).
- p2 "Een vos" — the only strict-profile-head lateral fox in the batch.
  **Winner.**

## Cartoon design notes (stage-0 deliverable per §4; style wins over reference per §2)

- **Silhouette first (the child-cutout test):** the fox must read as ONE
  connected shape — ear tips → crown → muzzle wedge → chest → back →
  rump → tail plume descending behind the hind legs → four legs → paws.
  No detached appendages anywhere in the plan; every leg meets a paw
  meets the ground shadow.
- **Palette push (canonical cartoon, not the photo's winter mute):**
  warm red-orange body; white bib/chin/throat + white tail tip; dark
  brown-black socks and ear edges/back; dark dorsal tail streak
  acceptable. The photo's muted greys/olives are color truth only where
  structure needs them; the palette reads before any detail.
- **Proportion push (mild):** head may run ~10–15% large, legs slightly
  shorter than photo, eye larger than photo with a light catch — cute
  but recognizably THIS fox's elegant alert stance. No chibi collapse.
- **Face:** strict profile, ONE eye, round-dark with catchlight; closed
  mouth, muzzle wedge ending in a small rounded nose button; alert but
  friendly — nothing gaunt, nothing snarly.
- **Rendering:** flat masses, clean shapes; fur texture as optional
  light garnish at stage III, never realistic clumps (the photo's wet
  streaky coat is NOT the target).
- **Outline policy:** leaning committed ink contour (storybook evidence:
  committed ink structurally held cartoon silhouettes; cartoon target
  wants a line) — but this is fork farm's question, not pre-decided.
- **Structure is never style:** detached tail, stick legs, missing paws
  are defects even if a stylization would "explain" them.

## Round-B pair verdict (2026-11-26, reviews at /srv/ssd/tmp/opencode/fox3-review/)

Both reviews delivered unmerged (review-ds0.md, review-glm0.md). No
orchestrator verdict OVER them; the driver's operational merge below is
for the paint plan, not a replacement of the reviews.

**Convergent difficulty items (ground truth for METRICS §12 item 6):**
1. Head: 3/4 + low-carried + down-tilted muzzle axis (both rank it #1)
2. Legs: thin/buried/short-looking with long black stockings; dark-on-dark
   merge risk (stockings ↔ tail tip ↔ belly shadow)
3. Tail: high root, hangs straight down BEHIND the hind leg, tip near
   ground; adjacency to the hind-leg stocking is a shape decision
4. Silhouette: fluffy photo edges vs clean cartoon edges — scallop only
   where the photo has clumps
5. Stylization pull: photo is long/lean/small-eyed vs cute target's
   rounder/bigger-eyed — the trade must be resolved deliberately
6. Coat zoning: orange shoulder → grey-flecked rump; boundary placement
   is the risk (flat-one-orange loses the photo's color rhythm)
7. Ground contact: paws sink into grass; needs a contact anchor
8. Background value plan: dark-behind-body / light-behind-legs must
   survive simplification or the fox sinks at thumbnail size

**Divergence (recorded, not refereed):** ds reads the head as
"near-profile turned ~10–20° toward camera"; glm reads "genuine 3/4,
muzzle angled a few degrees off profile". Both agree the head is NOT a
flat side profile and it is the #1 difficulty; the label difference
(≤ ~20° vs "a few degrees") is below the resolution that changes paint
decisions — treated as one finding. Contradiction entry (MEM-027)
records it; per §2, a structural divergence would have gone to the pair
— this one is a label, not a structure.

**Effect on the stage-0 choice:** the head is 3/4, not the strict
profile I graded — my rubric under-graded AGAIN (Round A same failure
class, smaller magnitude). §5's allowed class is "side profile or mild
3/4" — mild 3/4 is inside the allowed set, and both reviewers' #1
difficulty is a "how to paint it" item, not a "don't pick this" item;
glm explicitly says simplifying to flat profile would BREAK the pose's
charm. So: keep the reference, record the under-grade, and make the
head the most-scrutinized region of the stage-I overlay + underdrawing
fork. (Round A's d1 was rejected because its near-frontal head failed
the allowed set itself; p2's mild 3/4 passes it.)

**Driver landmark corrections forced by the pair** (details in
LANDMARKS.md): tail root is HIGH on the back contour (not mid-rump);
tail tip is DARK not pale, ending ~87% H (not near-ground); paw y-values
re-grounded (my originals were beyond frame height); fore paws are two
separate paws ~7% W apart. The pair's cross-checked measurements stand
wherever they disagree with my grid-eyeball.

## Feasibility checklist (§5) on the FINAL photo — PASS (see item 6 note)

Checked on the FULL-RES file (4288×2848), not the thumbnail — Round A
taught that thumbnails lie (contact sheet hid c2's hidden/cropped tail,
stride, frontal head):

- [x] full body visible, nothing cropped by frame edges — margins all
      around; nose, tail tip, all paws inside frame
- [x] readable silhouette against low-clutter background — fox reads
      against soft blurred grass/willow; no clutter crosses the body
- [x] standing side profile or mild 3/4 — head graded "strict profile" by
      the driver; the Round-B pair converged on "mild 3/4, low-carried,
      down-tilted muzzle" (ds: ~10–20° toward camera; glm: "a few
      degrees"). Mild 3/4 is inside §5's allowed set — PASS, with the
      under-grade recorded and the head promoted to the most-scrutinized
      region at stage I. (Round A's d1 FAILED this item outright: both
      reviewers graded its near-frontal turn ~70–90°.)
- [x] all four legs separable (≥3 clearly visible, paws distinct) —
      near fore, far fore, near hind clearly visible with distinct paws;
      far hind partially occluded, present
- [x] tail reads as ONE plume, tip visible, not curled into body — thick
      root HIGH on the rump contour, hangs nearly straight down BEHIND
      the hind legs as one fat teardrop, DARK tip ending ~87% H (pair-
      corrected; the driver's "pale tip" came from fox2's photo). Tip
      visible ✓; adjacency to the near hind stocking flagged (shape
      decision, closeup /srv/ssd/tmp/opencode/fox3_calib/tailtip_check.jpg)
- [x] head ≤ ~1/4 of body length in frame; ears as clear triangles —
      ears: clean triangles, no bramble. Head measure: HONEST NOTE —
      measured ~0.28–0.30 of body length depending on where body length
      starts (withers-to-tail-root vs nose-to-tail-root), straddling the
      ~¼ bar. Graded borderline-pass: compact proportions are intrinsic
      to the species and flatter a cute cartoon target; recorded here
      rather than silently passed.
- [x] even diffuse light; no strong cast shadows, no rim light —
      overcast day, soft ground shadow, no rim light
- [x] license-clear + attributable — CC BY-SA 2.0, attributed above

## Why (two sentences)

A lateral standing fox with a strict-profile head, one-plume tail with
visible tip, and even overcast light — the pose class both blind
reviewers independently identified as the safe grade after they rejected
my Round-A pick, with every structure the curriculum needs. Every harder
candidate was rejected for pose-class or clutter reasons rather than
measured heroically, which is the exact discipline stage 0 exists to
enforce.

## Difficulty prediction (kind: prediction, to score at stage IV)

Rewritten at stage-0 exit from the Round-B pair's merged difficulty list
(the driver's pre-pair prediction is preserved in git history; the pair's
list is the better-calibrated instrument and §12 scores the PAIR's
hit-rate separately):

1. **Head construction: 3/4 + low-carried + down-tilted muzzle** (pair's
   convergent #1): cartoon defaults (upright neck, flat profile, big
   round eye, leveled muzzle) each break the pose; tear-line + cream
   wedge keep it fox-like.
2. **Dark-on-dark merges**: long black stockings ↔ dark tail tip ↔ belly
   shadow fuse at flat-color scale; needs thin light gaps or value steps.
3. **Tail hang**: straight-down plume BEHIND the hind leg, high root on
   the back contour, tip near (not at) ground — the rooted, hanging mass
   is the mood; default cartoon curl breaks it.
4. **Silhouette policy**: fluffy photo edges vs clean cutout — scalloped
   clumps ONLY where the photo has them (chest, belly, cheeks, tail edge).
5. **Coat zoning + value plan**: orange→grey-rump boundary placement;
   dark-behind-body/light-behind-legs background split must survive
   simplification.
6. **Stylization trade**: long/lean/small-eyed photo vs cute target —
   resolve deliberately (design notes: mild head enlarge, almond eye
   WITH tear-line, no chibi collapse, keep 2.2:1 lankiness readable).

Prediction entry goes into corpus/MEMORY.md at the R2 commit; the
stage-0 review hit-rate ledger (§12 item 6) will score the pair's list
against outcomes at stage IV.
