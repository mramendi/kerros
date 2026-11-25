# Fork lineage

from: fox2
up-to: 000_heads.py
why: C: contour-first — one continuous silhouette line, minimal interior marks
verdict: WINNER (gate 2026-11-25, controller lane GLM). The single continuous
silhouette matches how the reference actually reads (near-frontal 3/4, one
back arc, tail descending left): fewest, most confident marks, no spurious
interior lines, cleanest line quality of the three. Continues to the washes
phase relay in this project. Fix-forward applied at the gate: 002_tail_edges
added tail_upper + tail_cap (shared-geometry defect: tail_top was the spine,
so every variant's tail band read ~half measured width; worker A caught it).

Forks diverge, never merge. Review images copied from the parent
document the PARENT's session (their round numbers are the
parent's), not this fork's history.
