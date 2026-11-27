"""NNN_slug — one-line intent of this batch. Layer: underdrawing."""

# Kerros batch template.  Copy it with `paint batch new <slug>` (which
# pre-fills NNN_slug and LAYER from the project cursor) and replace the
# TODOs.  Read CLAUDE.md for the loop protocol.
#
# A batch is ONE region-one-intent: typically 3-20 engine calls, typically
# one layer.  Write commands; do not rewrite accepted batches.

# REQUIRED: the layer tag (a string literal).  The file is the single source
# of truth: `paint accept` reads it and writes it into the manifest.
# TODO: name the medium/stage — underdrawing, sky, body, ink, light, ...
LAYER = "underdrawing"


def commands(ctx):
    from kerros import api

    # `cv` is INJECTED by the runner: it is the canvas handle and the only
    # sanctioned way to paint.  Never touch ctx.canvas unless you really read
    # canvas content — that requires calling ctx.canvas_reading() as the first
    # statement of commands() (SPEC §5.3), and makes the batch order-dependent.
    #
    # TODO: one region, one intent.  Example:
    #   from kerros.geometry import distance_field
    #   sky = api.poly_mask([(0, 640), (2400, 640), (2400, 500), (0, 500)], blur=4)
    #   ctx.set_reach(distance_field(sky))  # reach wants distance-to-edge in PIXELS, NOT the 0..1 mask (mask as reach = paints ~nothing)
    #   api.glaze(cv, sky, (0.78, 0.84, 0.93), a=0.5, seed=101)
    #
    # Seeds: gouache() and screen() REQUIRE an explicit seed= (the wrapper
    # raises without one); glaze() and hatch() default to 0 but the audit
    # warns — pass seed= on every stochastic call.  ink.line's seed=None is
    # fine: each batch gets fresh Ink/Pencil instances (rule R1), so the
    # instance RNG is batch-local.
    #
    # Ink/pencil: ink = ctx.new_ink(); ink.line(points, w0=2.0); then either
    # let the runner auto-composite at batch end, or call ctx.apply_ink(ink,
    # col=..., op=...) mid-body when a later command must paint OVER it.
    # Never apply the same instance/key twice.
    #
    # Notes: use ctx.log("...") instead of print(); the runner timestamps
    # them into review/NNN_notes.txt.
    pass
