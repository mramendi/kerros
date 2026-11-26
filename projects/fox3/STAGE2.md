# fox3 STAGE II — wash (base masses, coat, creams, socks/darks)

Driver: fox3 Stage-II driver (GLM 5.3 Flash lane). Date: 2026-11-26.
Playbook v1.3, §4 row "II block", §6 gates, §8 worker dispatch, §7 R1, §13 R2/R3.

## 1. The "washes under ink" mechanics decision

Stage II's mandate said washes go UNDER the committed ink. Source check of
the engine (kerros/session.py `replay()` + `accept()`): there is ONE canvas;
batches execute in LOG order; "layers" are per-batch visibility/ghost tags
consulted at replay, not compositing buffers; SPEC §4.4 states log order is
the only stacking and there is no z-reorder mechanism.

Decision: **the multiply route** — washes paint AFTER the ink as transparent
`glaze`s; the dark line multiplies through and reads straight through the
wash (watercolor line-and-wash canon; MEM-002's committed line stays
load-bearing). Alternatives rejected: opaque-cover erases the ink (defect);
log-surgery (undo 000–001, paint, mv back, re-accept) rewrites the log for
zero visual gain and heavy verify risk. Layers used for ORGANIZATION only
(ground/coat/socks tags + ghost-toggling levers), never for stacking.
Fox2 precedent agrees: its accepted pipeline also painted washes after
line work in log order.

## 2. Phase relays (§8 — spec-only, free lane)

Two grunter dispatches, both spec-only from written briefs, 2/2 competent:

1. **Wash relay** (WASHES.md, this repo): batches 002–005 in one epoch.
   Report: done; 2 redos (both inside the 1/batch cap); verify OK.
2. **Gate-fix relay** (session continuation brief): batch 006 from my §6
   gate receipts. Report: done; no redo; verify OK 7/7.

Worker look-discipline held: it regenerated its own whole views
(`stages/00N_half.png`) and native crops, ran dry-run tuning before accepts,
and caught its own first-version spec deviation (see redos).

## 3. Batches accepted (cursor 002 → 007)

| # | slug | layer | does |
|---|------|-------|------|
| 002 | backdrop | ground | sage scrub (dark-behind-body) + grass (light-behind-legs) bands, fox-cut; contact pool touching paws |
| 003 | coat | coat | red-orange base build; shoulder/neck warmth; crown; taupe rump (base held back — see §6); terracotta flank; belly pool; tail dark-top + rust-mid bands; upper-leg rust strips |
| 004 | creams | coat | bone-cream family (face wedge+chin+muzzle+bib+chest) in 3 thin glazes + form shadows — bone, not paper; mouth→chest one mass |
| 005 | socks | socks | 4 stockings (SOCK_Y cuts in masks) + paw cores + ear cups/blade + near-black tail tip; tip↔stocking light gap VERIFIED (~13px, paper L .78–.83) |
| 006 | face_darks | socks | eye almond + nose button as dark MASSES (my gate defects 1–2); near-ear cup enlarged; tail-root wedge closed (defect 3) |

Seeds: 401–404 (002), 411–423 (003), 431–435 (004), 441–449 (005), 451–455
(006). All literal ints, new family (fox2 used 1xx–3xx).

## 4. My §6 gates (all verdicts from MY regenerated views; MEM-034 discipline)

- **005 gate — CONDITIONAL PASS.** Views: `view_005.jpg` + 5 native closeups
  (gate_head/tailsock/rump/bib/paws.png, `/srv/ssd/tmp/opencode/fox3-stage2/`).
  Coherent: thumbnail value plan; soft zoning; bone creams one connected
  mass; stockings/paws/contact connected; tip↔sock gap survived; ink reads
  through every wash. Blocking defects found (each with native receipt):
  (1) eye/nose = paper-white bite-outs (spec defect — my brief said "stay
  UNPAINTED"; at wash-stage reserved darks must be PAINTED as masses);
  (2) near-ear cup small/low — upper third read coat-red;
  (3) tail-root paper wedge (mask-root-gap class: brush glaze stopped short
  of the root corner ink).
- **006 gate — PASS.** Views: `view_006.jpg` (whole) + `gate2_face.png` /
  `gate2_root.png` (native). Eye almond lands on the landmark (eye→nose
  axis measures ≈35.9° below horizontal — the measured muzzle axis); nose
  button dark; near-ear cup fills interior with pale rim kept; wedge closed
  soft, no disc seam. Verify OK — 7 checkpoints bit-exact.
- Non-blocking notes handed to stage III: stocking top band-cuts read
  straight (SOCK_Y cuts are horizontal — soften/feather in fur phase);
  contact-pool bloom ring; tail mid-band zoning still reads flat at
  thumbnail (fur texture phase may resolve).

## 5. Worker assumptions — both ACCEPTED (driver-ruled)

1. **Rump glaze physics:** brief said "palest zone" + gave taupe alphas, but
   transparent glazes only darken — taupe over uniform red cannot read pale.
   Worker held 22% of base red back under `rump_pale` before the taupe
   (same pigments, same alphas); result rump L .482 vs torso .496, cooler
   chroma. Verified on my gate_rump.png. Corpus lesson: appearance governs;
   pigment list + appearance can conflict under glaze-only paint.
2. **Far-ear blade:** brief's 50–60% cup ellipse could not read as a blade;
   worker pushed to 30/42 + a .30 veil. Verified on gate2_face.png (and the
   near ear got the same family treatment in 006).
3. Also ruled: worker's mask-bbox measurements beat my gate's downscale
   eyeball coordinates (eye/nose centers) — mask authority per the brief;
   my coords were estimates from a 1200px view (same class as MEM-033:
   measured pixels beat eyeballs).

## 6. Redos (2, both worker-caught-and-fixed inside its own loop)

- 002 first accept: sage washed onto nose/ear tips — the brief's 9-mask
  fox-cut missed them (worker extended the cut; dL receipts).
- 003 first accept: worker improvised a 3-value rust scheme instead of the
  brief's zoning list (no rump taupe/flank/belly/tail bands/leg strips);
  caught by its own look against the brief, undid, rewrote to spec. Inside
  the same cycle also fixed: head/neck union re-painting the bib, a paper
  hole in the tail's lower mass (`body_coat()` covers 84% of `tail`), and
  the rump falloff direction.

## 7. Process receipts (honesty ledger)

- My whole-view script for 006 initially omitted the RGB→BGR conversion the
  stages script had — the canvas read BLUE. Closeups (converted) were warm
  and correct; the impossibility of the global hue flip identified the view
  script, not the paint, as the defect. Re-converted and re-looked before
  any verdict. Lesson: a view-pipeline bug masquerades as a painting
  defect; when closeups and whole view disagree in CHANNEL-ORDER-shaped
  ways, suspect the script. (Corpus entry at R2.)
- The 005 gate's blocking defects were found on native-res closeups, not
  the thumbnail (MEM-034 held: thin 2px features and small masses vanish
  at 1200px).
- Zero proxy-only verdicts this stage: every verdict above cites a viewed
  image path + region.

## 8. R1 fresh-eyes pair (§7) — reviews merged per MEM-033/040/041

Reviews (verbatim, unmerged, delivered to controller):
`/srv/ssd/tmp/opencode/fox3-stage2/review-ds2.md` (13 defects, luminance
receipts, self-withdrawn first impressions on measurement) +
`review-glm2.md` (13 defects, tile notes). Both completed on-disk despite
the pack's channel bug (below).

**Adopted (convergent or driver-verified structural):** stray ink line
right of the head ending in empty green (BOTH reviewers; my
m4_headright.png confirms — single-coverage miss by my gates); tail-right
pale gutter ham↔brush (m4_gutter.png confirms); back-crest line-to-paint
gap at the shoulder hump (m5_backline.png confirms); tail mid-band too
pale (ds2 luminance 66% vs ref 46% — sheet's rust band under-pigmented);
background/ground values too light (ds2: ground 76% vs ref 67–69%, backdrop
46–53% vs 35–45%). All five → batch `007_r1fixes` (R1FIX.md relay).

**Rejected with prejudice (frame/proportion priors, MEM-040):** glm2's
"topline runs 10%H too low, torso depth 60% of reference" (frame mismatch
— canvas 43.5%W IS the sheet's photo 47%W; ds2's independent measurements
+ the overlay sheet say topline/heights MATCH); glm2's "tail value
structure inverted" (sheet arbitrates — see MEM-041; the sheet's dark-top
band is the model); glm2's "chest keel V" (m4_beak.png: smooth floor turn,
no V — the chest-floor line's slight point is stage-I-gated anatomy);
glm2's "eye sits too far back" (frame mismatch — the painted eye IS the
sheet's landmark); both reviewers' "darks too near-black / chroma too
saturated" (stage-0 palette pushes are BINDING design, not defects —
recorded as fidelity notes, not adopted).

**Contradiction entry:** MEM-041 (reviewers' reference-models conflict;
sheet arbitrates). Reviewer-side data defect: the pack's paint tiles were
channel-swapped (my generator bug, MEM-039 corollary) — both reviewers
flagged tile hue confusion; shape/edge reads unaffected (they both said
so), color claims weighted accordingly (ds2 judged color from whole views
+ luminance samples; glm2 from paint_whole).

**Deferred to stage III (fur/detail):** pale back-rim light-catch (screen
pass), bib edge softening + jaw-shadow shading (ds2 #3's soft part + #13),
leg articulation ticks (hock/elbow hints), muzzle jaw depth, sock-top
feathering, forehead guide-line re-look (ds2's "stray line between ears"
— likely a guide, not committed ink; needs a mask-owner check before any
paint).

## 9. State at exit

- 8 accepted batches (000–006 + 007_r1fixes), 4 layers
  (underdrawing/ground/coat/socks), cursor 008, **verify OK 8/8 bit-exact
  (re-run after 007)**, review rounds consumed 023–029.
- **007 receipt:** worker session hit the empty-final-payload trap (§11;
  recovered via read_session + manifest/verify as ground truth). Audit
  forced one rewrite (heal via cv2 → pure-numpy median filter, result fed
  to gouache as explicit deviation); 2 in-cap redos; the worker's three
  pre-paint questions produced three operative spec corrections (Q1
  gouache deviation ruled legal; Q2 my F1 span was a misread — real
  targets the two stray ticks + halo; Q3 intent-over-number — mid-band
  defect is hue-flatness, alphas lowered, sliver promoted to F6).
- **Driver gate on 007: PASS** (own views from checkpoint 007 + six
  native closeups in /srv/ssd/tmp/opencode/fox3-stage2/: g7_ears, g7_back,
  g7_shoulderleft, g7_gutter, g7_tailmid, g7_ground). F1–F6 verified
  individually; two non-blocking residuals ruled: the pale far-left wedge
  in g7_back is the reference-correct daylight wedge (paint-grained,
  matches gate_rump); the F1 heal's muddy patch on the dome's right side
  reads as plausible temple shadow — stage-III integration note (fur
  retextures that region).
- Stage-0 difficulty items status: #2 dark-on-dark merges DEFENDED (light
  gap + value steps verified); #5 coat zoning + background value plan DONE
  (deliberate soft boundaries, thumbnail plan reads; values deepened in
  007 per ds2's receipt); #7 ground contact DONE (contact pool touches
  paws); #8 background split DONE.
- Known-open for stage III (fur/detail): stocking top cuts straight (see
  §4 notes); tail mid-band flatness; fur texture per taste (optional
  garnish); facial detail (catchlight, any refinement) — eye/nose are dark
  masses awaiting detail; ear inner cups done, rims soft; dome-right heal
  patch to re-integrate under fur (reads as temple shadow); PLUS the R1
  deferred list in §8 (back rim light, bib softening, leg articulation
  ticks, muzzle depth, forehead guide check).

## 10. Handoff to stage III (fur/detail)

Stage II is COMPLETE — every stage-0 difficulty item in wash scope is
verified closed, R1 pair review merged (5 adopted fixes landed as 007,
gate PASS), corpus/playbook/metrics updated (R2: MEM-036..041, playbook
v1.4, metrics rows for redos/brief-corrections/proxy-temptation #4–#5).

Stage III inherits: the multiply-route convention (washes multiply over
committed ink — fur texture goes the same way, NEVER gouache-over-ink
except as ruled deviation with receipts); the geometry is frozen where
batches reference it (edit only after `undo`, per §11); seeds used so
far: 100s (stage I ink), 401–455 (stage II washes) — pick a fresh block
(500s suggested); cursor 008, layer `socks` (switch layers per phase);
contact-pool bloom ring and the §8 deferred list are the starting defect
dictionary. The reference photo, LANDMARKS sheet, and STAGE1/STAGE2
records are the authority chain — measured pixels beat reviewer priors
(MEM-033), and frame-relative reviewer coordinates must be re-expressed
before adoption (MEM-040).
