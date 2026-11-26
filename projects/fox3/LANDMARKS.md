# fox3 — landmark working sheet (stage-I prep; overlay check still pending)

Sources: `/srv/ssd/tmp/opencode/fox3_calib/p2_finegrid.jpg` (5%-step grid,
driver eyeball) CROSS-CHECKED against the Round-B pair's measured
cheat-sheets (`/srv/ssd/tmp/opencode/fox3-review/review-ds0.md` §3 —
measured off full frame + tiles + self-made enlargements; review-glm0.md
§3 — eyeballed, converges within ~1–2%). Where driver eyeball and reviewer
measurement disagreed, the REVIEWERS' numbers stand (driver errors found:
tail root placed mid-rump instead of on the back contour; paw y-values
beyond frame height; fore paws merged into one). Original photo pixels,
4288×2848. Percentages are of full frame (W×H = 4288×2848).

**Still to do at stage I:** the §9 landmark-overlay check (draw planned
coords ON the reference, LOOK, correct) — this sheet is input to that
check, not a substitute. Near-ear-tip x has a known open discrepancy
(driver 45%W vs ds 41%W) — settle it on the overlay.

Conversion to canvas when authored: canvas 2400×1350, photo 4288×2848 →
fit-height scale 1350/2848 = 0.474; canvas = (orig_x × 0.474 + offset,
orig_y × 0.474); horizontal offset chosen at geometry time so the fox
sits left-of-center with looking room right (ds: do NOT center the fox).

## Frame placement (ds, cross-checked glm)

- Fox spans x ≈ 2–53% W, y ≈ 34–96% H. Right ~47% is empty background —
  the looking room; keep it (do not center the fox).
- Standing height (back top → lowest front paw) ≈ 54% H; body length
  (rump rear → bib front) ≈ 39% W; body depth ≈ 26.5% H → length:depth
  ≈ 2.2:1 (lanky, poised — a design constraint on "cute" stylization,
  see design notes).

## Landmarks (orig px from %; estimates carry ±)

- Back line: level at y ≈ 42% H (1196) from rump (x ≈ 10% W, 429) to
  withers (x ≈ 33% W, 1415), high point at the shoulder (~41.5% H);
  rump drops ~2–3% H below shoulder. One shallow arc, no sharp withers.
  Skull top only ~3% H below... above back? ds: skull top ~38.5% H —
  the head is carried FORWARD at back level, not up (low-carried head).
- Ears: near ear base ~(42–44.5% W, 41% H), tip ~(41% W, 34.5% H) [DRIVER
  DISCREPANCY: my grid read near tip at 45% W — settle on overlay],
  near-vertical, dark inner cup, pale front rim. Far ear: base ~(47–50%
  W, 40% H), tip ~(51% W, 35% H) — forward-leaning ~20–30°, narrow black
  back (a blade, not a second full ear). Tips ~10% W apart, level.
  Ear height ≈ 7% H ≈ 37% of head length.
- Eye (ONE visible): (47% W, 49% H) = (2015, 1396) — small dark almond,
  ~2.5% W across (≈1/5–1/6 of head length; glm reads 1/6–1/7), dark
  tear-line toward the muzzle (fox-specific — keep in any stylization).
- Muzzle: long, narrow, tapering; axis drops ~35–40° below horizontal
  (eye→nose: 6% H over 5% W); nose (52.5% W, 55% H) = (2251, 1566),
  small compact black button; mouth corner line back from nose; chin
  ~57.5% H. DO NOT LEVEL THE MUZZLE (cartoon instinct lifts it — both
  reviewers flag this).
- Head square: head length (occiput 40% W → nose 52.5% W) ≈ 12.5% W =
  536 px; head height without ears (skull 38.5% H → chin 57.5% H) ≈
  541 px — the head is SQUARE in profile before the ears.
- Face split: cream wedge starts just under the eye, widens down jaw and
  throat; orange/cream boundary passes just below the eye; lower half of
  head cream, crown orange. One continuous pale mass mouth → chest.
- Neck→chest→bib: chest floor ~66% H; cream bib's front edge x ≈ 43–44%
  W, lowest point ~66% H (~8% W forward of the front-leg attachment);
  bib hangs in long soft points (scallop where the photo has them).
- Belly: sags to ~68.5% H at x ≈ 25–30%, rises to ~66% at the groin;
  fur clumps → scalloped edge truer than a hard curve.
- Legs: visible lower front leg ~2.5–4% W thick; black stockings start
  y ≈ 80–82% H on front legs (mid-forearm), 78–80% H on hind (below
  hock) — lower ~40–45% of each leg; a rust strip survives on the rear
  edge of each upper leg. Near front leg leans back ~5–7°; far front
  leg ~7% W forward of it.
- Paw map (ds, ground-truthed against my tail-tip closeup): hind near
  x ≈ 8.5–10.5% W, hind far x ≈ 11–12.5% W, y ≈ 90–93% H; front near
  x ≈ 25–27% W, front far x ≈ 33–35% W, y ≈ 93–96% H. FRONT PAWS SIT
  3–5% H LOWER THAN HIND (grass stagger — keep or level deliberately).
  In orig px: hind paws ≈ (365–536, 2563–2649); front near ≈ (1072–1158,
  2649–2734); front far ≈ (1415–1501, 2649–2734). [Driver's original paw
  estimates were WRONG (y>frame) — superseded.]
- Haunch: pale grey-cream thigh zone (palest body zone), rounded mass.
- Tail: root centre ~(10% W, 49% H) = (429, 1396) — HIGH ON THE RUMP,
  ON the back contour (driver's mid-rump root estimate corrected; this
  is MEM-009's defect class, caught pre-paint). Hangs nearly straight
  down BEHIND the near hind leg; visible mass ~45→87% H (≈42% H long);
  widest ~8% W at y ≈ 65–75% H, outer edge reaching ~1% W; fat teardrop,
  not a tube. Dark upper/outer band ~30–35% of length from root; middle
  rust; bottom ~20–25% BLACK. Tip DARK, at x ≈ 4–8% W, y ≈ 81–87% H =
  ~(170–340, 2307–2478) [driver's "pale tip near ground" WRONG — the
  pale-tip expectation came from fox2's photo, not this one; verified on
  /srv/ssd/tmp/opencode/fox3_calib/tailtip_check.jpg]. NO daylight
  between the black tip and the near hind leg's black stocking — that
  adjacency is a shape decision: separate by a thin light gap or a
  deliberate value change, or the two dark masses fuse (pair's #2/#3).
- Ground contact: paws sink into grass, toe line partly obscured; soft
  contact shadows only (overcast). One small contact shadow or a few
  grass blades over the paws anchors the fox (glm #7).
- Background: grey-sage scrub wall top ~60% (DARK-behind-body), paler
  yellow-green grass lower third (LIGHT-behind-legs); one tiny yellow
  flower at ~58% W / 46% H right of the muzzle (useful accent). Simplify
  to flat bands; keep the dark/light split or the fox sinks at thumbnail
  size (ds #5).

## Colour (sampled by ds; photo is muted — design notes push saturation)

- Dusty terracotta flank #ae896e · warm taupe saddle #a79081 · cream
  #ded6c9 (warm off-white, not paper) · near-black #1d1e17 · grass
  #b1b57e · sage #878b72. Hue relationships to keep: warm grey back,
  terracotta flank, bone bib, sage ground. Coat zoning: clear warm
  orange shoulder/neck → grey-flecked pale rump/thigh (palest zone) —
  the orange→grey-rump zoning is a difficulty item (pair), decide the
  boundaries deliberately.

## Proportions (re-verify on overlay)

- length:depth ≈ 2.2:1; head ≈ square (536×541 px) before ears; head
  length ≈ 1/3 of torso length (glm; definitions differ from the 0.25
  body-length check in STAGE0 — both support "head borderline large",
  which the cartoon design pushes mildly larger still).
- Eye ≈ 1/5–1/6 of head length (small — stylization enlarges per design
  notes, keep almond + tear-line).
- Tail ≈ body depth long (glm) / ≈42% H visible (ds) — a full plume to
  just above ground.
