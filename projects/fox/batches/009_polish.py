"""Batch 009 — polish: seat the head, break the bib's circular edge.

The final review showed two things a painter would not leave:
  1. the pale bib reads as a hard circular disc at the chest;
  2. the head mass floats unseated on top of it.
Both are "define the whites by what surrounds them" fixes: fur strokes
crossing the bib boundary dissolve the circle into the coat, and a soft
cool shadow under the chin seats the head. Nothing dark goes over paint
that must stay light — hatch only, and glaze only in the throat notch.
"""

LAYER = "polish"

from geometry import fox_masks, reach


def commands(ctx):
    cv = ctx.canvas
    m = fox_masks()

    # 1) soft cool shadow in the throat notch, seating the head on the bib
    #    (small region, kept light — a glaze, not a dark ink wash)
    ctx.set_reach(reach(m["throat_seat"]))
    api.glaze(cv, m["throat_seat"], (0.82, 0.80, 0.78), a=0.30,
              seed=131, gran=0.3, edge_w=8.0)
    ctx.set_reach(None)

    # 2) fur strokes crossing the bib boundary in both directions,
    #    coat-toned, low opacity — the circle edge dissolves into hair
    #    (hatch draws into an Ink buffer; color lands at apply time)
    ink_a = ctx.new_ink()
    api.hatch(ink_a, m["bib_ring"], angle=-35, spacing=9, length=30,
              w=1.0, seed=132)
    ctx.apply_ink(ink_a, col=(0.62, 0.48, 0.44), op=0.28, mask=m["bib_ring"])

    ink_b = ctx.new_ink()
    api.hatch(ink_b, m["bib_ring"], angle=55, spacing=11, length=26,
              w=0.9, seed=133)
    ctx.apply_ink(ink_b, col=(0.70, 0.58, 0.52), op=0.22, mask=m["bib_ring"])
