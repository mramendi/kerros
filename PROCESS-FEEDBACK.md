# PROCESS-FEEDBACK.md — live process-improvement log (fox4)

**Purpose:** a channel for *live* process complaints — not post-mortems, not
gate records. If the process hurt you, a rule was wrong, a limit created a
problem, a harness trap cost work, or an instrument is missing: write it
down HERE, when you notice it. Improvement pipelines should run during the
arc, not only after it (controller directive, 2026-11-28).

**Rules:**

1. **Append-only.** Never edit or delete an existing entry. New entries go
   at the bottom. (Correction of a wrong entry = a new entry that says so.)
2. **No read mandate.** Nobody is required to read this file at boot. The
   ONE exception: the R2 learning commit (PLAYBOOK4 §13) MUST read and
   disposition every entry — that is the loop that turns complaints into
   playbook changes.
3. **Anyone in the arc may write** — drivers, workers, reviewer-seat
   drivers transcribing seat complaints. Reviewer clones and workers
   cannot reach this file (permission-scoped); their process friction is
   TRANSCRIBED by the driver with attribution (§7/§8).
4. **Entries are input, not rulings.** Dispositions happen at R2 (adopt →
   a corpus atom, or a playbook amendment at a stage exit per the
   commit-discipline rules in §13 / reject with reason / defer to
   controller), in the R2 record — not by editing this file.
5. A good entry is concrete: what happened, where in the pipeline, what it
   cost, and (if you have one) what would have prevented it.

**Entry format (copy for each new entry):**

```
## FE-NNN — YYYY-MM-DD — <reporter: driver / worker / seat <name> (transcribed) / controller>
- Phase: <stage / dispatch / gate / boot / other>
- Class: <process-rule | limit | harness | missing-instrument | cost | other>
- What happened: <concrete, 1-5 sentences>
- Cost: <what it wasted or broke — rounds, paint, money, decisions>
- Evidence: <file:line / session id / error text / receipts>
- Proposed fix: <if the reporter has one; "none" is fine>
```

---
