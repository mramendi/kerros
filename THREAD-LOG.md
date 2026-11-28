# THREAD-LOG.md — per-thread step summaries (the arc's overview layer)

**Purpose:** one file where every thread records what it did, so the whole
process can be seen WITHOUT reading the stage records or a post-mortem.
This is the controller's overview artifact; the STAGE*.md files remain the
deep records it points to.

**Rules:**
- **Append-only.** Entries are never edited or deleted; corrections are a
  new entry citing the old one.
- **One entry per thread tenure.** A driver death + resumption is TWO
  entries (the resuming thread backfills the dead tenure's summary at boot
  — from the session store and records, never from memory).
- **Terse.** Steps are one line each; detail lives in the pointed-to
  record. An entry over ~15 lines is a defect.
- **Who writes:** stage drivers (at stage exit and at controlled thread
  end); subagent fleets (workers/reviewers) need NO entries — the driver's
  entry lists their dispatches with session IDs.
- **When:** before the exit commit of each stage; at any planned thread
  end; backfill-after-death at boot.

**Entry format:**

```
## TL-NNN — <thread name> (<dates>)
Role/lane: <which stage, which model lane>
Steps:
- <one line per step>
Artifacts: <commits, files produced>
Details: <pointer to the deep record>
```

---

## Backfill note

TL-001..010 were backfilled on 2026-11-28 by the PLAYBOOK4 drafting thread
from the stage records, manifest, and git history — written *after* the
fact, at summary fidelity. Dates are coarse (git holds exact ones).

---

## TL-001 — Stage-0 design thread (2026-11-26/27)
Role/lane: fox3 stage-0 driver.
Steps:
- Reference selection: "Een vos" (Maarten Nijman, CC BY-SA 2.0) chosen for
  strict profile; candidate c2 REJECTED for tail-hidden-behind-legs — the
  occlusion hazard was seen then downsized (post-mortem exhibit A).
- Overlay-verified landmarks: ear 41.5%W, muzzle axis 35.9° (later the
  basis for rejecting the raise-the-head prior, MEM-033).
- geometry.py: 33 masks + SOCK_Y/EMERGE/TAIL_* constants.
- Difficulty ledger + checklist; binding design pushes (terracotta flank,
  bone bib, sage ground, near-black darks, larger head, low-carried head).
Artifacts: commit 2ff9cbb; STAGE0.md; geometry.py; LANDMARKS.md.
Details: STAGE0.md.

## TL-002 — Stage-I draw thread (2026-11-26/27)
Role/lane: fox3 stage-I driver.
Steps:
- Underdrawing, 2 ink batches (000_heads, 001); committed-ink construction.
- Stage-I gate recorded PASS — later contradicted by the five-way A/B
  (box-quadruped construction; see TL-009). Honest note, not hidden.
Artifacts: commit 403b004; STAGE1.md; stages/001.png.
Details: STAGE1.md.

## TL-003 — Stage-II wash thread (2026-11-27)
Role/lane: fox3 stage-II driver.
Steps:
- Multiply-route mechanics ruling: ONE canvas, batches stack in log order;
  layers are visibility tags (SPEC §4.4, MEM-036).
- 11 wash batches (seeds 401–455): ground + coat layers; palette-push
  ruling precedent (STAGE2 §8).
Artifacts: commit f9e04ad; STAGE2.md; stages/006.png.
Details: STAGE2.md.

## TL-004 — Stage-III fur/detail thread (2026-11-27)
Role/lane: fox3 stage-III driver.
Steps:
- Five worker dispatches (FUR briefs, seeds 501–514): coat unify, bands,
  face, contacts, tip-bridge.
- R1 fix round (seeds 551–557); merge: 5 adopt / 7 reject / 6 defer.
- Corpus MEM-043..049 added (angle lineage, fix-forward, mask-roster
  drift, canvas_reading marker, region calibration, paper-vs-wash,
  zero-guards).
- 6 fur-layer batches (007–013); 14 accepted total at exit.
Artifacts: commit d6f45bd (local-only); STAGE3.md; FUR*.md; stages/013.png.
Details: STAGE3.md.

## TL-005 — Stage-IV thread, tenure 1 (2026-11-27, died mid-flight)
Role/lane: fox3 stage-IV driver, first tenure (session died before merge).
Steps:
- Boot + pre-pair gates; final-gate scaffolding.
- Pair round 038 dispatched in background (ds/glm reviewers).
Artifacts: STAGE4.md initial sections; review briefs.
Details: STAGE4.md §1–§3.

## TL-006 — Stage-IV thread, tenure 2 (2026-11-27/28, died mid-flight)
Role/lane: fox3 stage-IV driver, second tenure.
Steps:
- Reviewers delivered; merge dispositioned (1 real defect: rump-peak
  topline bleed).
- FUR5 brief written; worker ses_de54b8498 dispatched for 014_rumphalo
  (stop-asked on guard-4; driver re-ruled to legal-patch metric; batch
  accepted).
- R2 edits: corpus MEM-050..052, playbook v1.5.0, METRICS +54 rows.
Artifacts: STAGE4.md §4–§7; FUR5.md; 014_rumphalo.py; corpus/MEMORY.md.
Details: STAGE4.md.

## TL-007 — Stage-IV thread, tenure 3 (2026-11-28, exit)
Role/lane: fox3 stage-IV driver, third tenure (exit).
Steps:
- Reviewer claims pixel-verified: 45 findings → 1 real defect; the rest
  rejected/void with receipts (44/45 — later flagged as over-rejection,
  bench row added in PLAYBOOK4).
- 014_rumphalo verified; stale-metric redo authorized then STOOD DOWN
  (MEM-051 corollary: a worker report is input, not authority).
- Final gate re-issued from own regenerated views: PASS (15/15 bit-exact).
- Exit commit + records addendum; agent-mem synced.
Artifacts: 68816df, 6d1eba6 (kerros fox-nov2026); stages/014.png (final).
Details: STAGE4.md §4–§8.

## TL-008 — Repo upload-prep thread (2026-11-27/28)
Role/lane: kerros public-upload prep (controller request: Kettu to see it).
Steps:
- Pre-push scrub: upstream URL corrected (johanneskoski/kettu-paintings),
  no secrets/reference photos in history verified.
- Two-branch split: git filter-repo → main (engine+demo, ~5 MB) /
  fox-nov2026 (full fox archive, original history); worktree checkout.
- Fresh-agent README trial → first-run fixes: `paint rebuild`, honest
  verify messaging, portable tests (35/35 both branches).
- Pushed both branches; LICENSE co-authorship line added.
Artifacts: 99f2a1e, df36286, 1579829, 8fd2943, f6fe45f; github.com/mramendi/kerros.
Details: PUSH-NOTES.md (local, untracked).

## TL-009 — A/B + reviewer-seat thread (2026-11-28)
Role/lane: skill-reviewer A/B orchestration (controller directive).
Steps:
- Five-model A/B on stage-I materials, byte-identical briefs: round 1
  Sol/Kimi/Opus (parallel — two labels crossed, caught via session store);
  round 2 Sonnet/Haiku (sequential, no crossing).
- Verbatim preservation + five-way comparison; convergence: no neck/brisket,
  box torso, no haunch, rod legs, crossed ear bases — stage-I gate PASS
  refuted.
- Seat roster settled: trio pinned (sol/sonnet/kimi), Opus out (value
  test), Haiku routed-but-unseated (fur-mass refutation by controller).
- `recall` agent seated + smoked (known-answer probe, store-verified).
- Web-research dispatch rule landed in both AGENTS.md + PLAYBOOK4 §11.
Artifacts: review-{SOL,KIMI,OPUS,SONNET,HAIKU}.md; ~/.config 1a9de39,
8f463f0, 108d0b8; agent-mem journal receipts.
Details: agent-mem journal/2026-11-28.md.

## TL-010 — PLAYBOOK4 drafting thread (2026-11-28, ongoing)
Role/lane: fox4 constitution drafting (this thread).
Steps:
- PLAYBOOK4.md v2.0.0 drafted (draft.1) from fox3 receipts.
- draft.2: controller human review — subject-scoped guides, merged
  select stage, three-seat exit reviews, three-call cap.
- draft.3: agentic Sonnet plan-review folded (11 adopt / 2 disagree with
  receipts); NanoGPT prepaid-reservation trap found+fixed en route.
- draft.4: doubt-triggered skill-reviewer seats + clarification
  continuations (controller).
- draft.5: PROCESS-FEEDBACK.md live improvement channel (controller).
- draft.6: FE adoption commit discipline (controller catch — meta-receipt:
  the edit sat uncommitted one turn before the catch landed).
- draft.7: THREAD-LOG.md overview layer (this entry's own write duty).
Artifacts: PLAYBOOK4.md; PROCESS-FEEDBACK.md; THREAD-LOG.md.
Details: agent-mem journal/2026-11-28.md.
