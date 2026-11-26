# R1FIX.md — fox3 stage-II R1-merge fix relay — WORKER BRIEF

You are the R1-merge fix painter for fox3 (kerros). Your spec: this file +
`/srv/ssd/repos/kerros/CLAUDE.md`. Same mechanics as WASHES.md (read it for
the taste target, palette table, mechanics/traps, loop, report contract —
all binding here). Run paint from `/srv/ssd/repos/kerros` with
`/srv/ssd/repos/kerros/.venv/bin/paint --project projects/fox3 ...`.

State: 7 accepted batches (000–006), cursor 007, verify OK 7/7. Review
rounds next=30 (029 was 006). The 2 fresh-eyes reviewers found 5 adopted
defects (verified by the driver's native-res crops at
/srv/ssd/tmp/opencode/fox3-stage2/ — m4_headright.png, m4_gutter.png,
m5_backline.png, and the whole view view_006.jpg). ONE batch fixes them:

## `007_r1fixes` (LAYER = "socks") — six fixes, seeds 461–469
## (AMENDED pre-paint after worker's three pre-paint questions — the
##  amendments below are the operative spec for F1/F2/F4; driver-ruled.)

1. **STRAY LINES — AMENDED.** Original F1 span was a driver misread
   (worker's numeric scan: no line x1200–1560/y500–620; re-look confirms).
   Real targets (ds2 #11 + halo): (a) the thin line leaving the far-ear
   base; (b) the line crossing the forehead between the ears;
   (c) the bright paper halo ≈(1175,645) L0.88. Paint (a)+(b) OUT with
   thin colour-matched GOUCHE (sage over backdrop, op≈0.85, blurred mask);
   (c) with sage glaze a≈0.6. DEVIATION NOTE: WASHES.md's "no gouache"
   guarded the committed ink's voice, not defect marks — removing stray
   ink REQUIRES opaque cover (glaze is multiplicative and cannot delete a
   dark stroke). Leave every anatomical ear/dome edge untouched.
2. **BACK-CREST GAP** (m5_backline.png: between the ink back line and the
   paint mass top there is a pale band ~x300–940, y545–600, worst at the
   shoulder hump x360–700). Glaze coat_red a≈0.4 upward to meet the ink
   line (cut: above current paint, below the line; feather the top edge
   INTO the line so the wash meets it — no paper left between line and
   mass). Keep the zoning: this is the warm back, not the rump zone.
3. **TAIL-RIGHT GUTTER** (m4_gutter.png: pale vertical strip between the
   tail's dark upper band / rust mid and the ham mass, ~x300–360,
   y560–1000 — glaze edges stopped short). Glaze rust_deep (0.550,0.300,
   0.180) a≈0.45 into the strip, cut to `tail` ∪ `haunch` (∪ leg_hn top),
   soft edges; it must read as the tail mass continuing behind the ham —
   NOT a new hard band. The ink ham-curve line crossing this region may
   stay visible (it is anatomy), but no pale paper strip remains.
4. **TAIL MID-BAND — AMENDED.** Driver re-measure: mid band L 0.437–0.474
   ≈ dark top band L 0.42–0.45 — the defect is HUE-flatness (mid must read
   warm rust against the near-black top), not pale value. Glaze rust_deep
   a≈0.20–0.25 over y830–1010 (cut to `tail`) + a≈0.20 on the y800–845
   transition. TARGET: the mid band visibly warmer/redder than the top
   band at native res (hue separation), while total-range L stays
   ≈0.44–0.50. Worker's intent-over-number default ADOPTED.
5. **BACKGROUND/GROUND VALUE** (ds2 receipt: ground ≈76% L vs ref ≈67–69%;
   backdrop ≈46–53% vs ref ≈35–45%). Two quiet passes, canvas-wide, cut
   away from the fox (reuse the fox-cut idea; ALSO cut around the creams
   and eye/nose so they do not darken): (a) sage_scrub a≈0.25 over the
   scrub band (whole upper band incl. right of the head); (b) a deeper
   grass pass: shadow_warm (0.480,0.390,0.300) a≈0.18 over the grass band.
   These must stay SOFT and even (no new tide lines); the value plan is
   only deepened slightly — the fox must still read as the darkest darks.
6. **TAIL-LEFT SALMON SLIVER — ADDED (F6).** Both reviewers flagged it
   (glm2 #6 "stray orange sliver outside the tail's left contour";
   ds2's 66% sample likely landed here; driver q3_tailupper.png shows it:
   salmon zone x≈100–260, y≈580–780 LEFT of the tail's ink contour).
   Glaze it into the brush: rust_deep a≈0.5, cut to `tail` (it must join
   the brush mass — the sliver is the tail mask extending slightly past
   where the glaze landed; verify against ref_tail.jpg: the brush's outer
   edge IS rust-dark there, not salmon).

After accept: regenerate your own whole view (stages/007.png) + native
closeups of each fix region; self-judge per WASHES.md's loop (stray lines
gone / gap closed / gutter closed / tail reads one brush with warm-rust
mid / sliver joined / bands deepened, no new hard edges anywhere). One
redo max. Then `paint verify` (must print OK), STOP.

Do NOT: geometry.py edits, new ink/pencil/hatch, git, manifest hand-edits,
touching the creams' values (except where fix 1's sage crosses the dome),
the eye/nose masses, the ear cups.

Report: first line STATUS; per-fix one line (what/where/receipt) + looks +
redo; review paths; verify result; QUESTIONS/ASSUMPTIONS.
