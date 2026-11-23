"""§12.4 — double-composite protection (§5.1)."""

from __future__ import annotations

import numpy as np
import pytest

from helpers import add_batch, batch_source, run_paint

from kerros import api
from kerros.session import BatchError, Session

INK = ("ink = ctx.new_ink()\n"
       "ink.line([(200, 200), (600, 260), (900, 240)], w0=3.0)\n"
       "ink.dot(950, 300, 5)")

PENCIL = ("pen = ctx.new_pencil()\n"
          "pen.stroke('contour', [(200, 900), (600, 880), (1000, 900)], w=1.5)")

PENCIL_APPLY = (
    "ctx.apply_pencil(pen, 'contour', api.PENCIL_DEFAULT_COLOR,\n"
    "                 op=api.PENCIL_DEFAULT_OP, mode='multiply',\n"
    "                 grain=api.PENCIL_DEFAULT_GRAIN)")


def test_explicit_ink_apply_equals_auto_composite(workdir):
    ref = Session.create(workdir / "ref")
    exp = Session.create(workdir / "exp")
    add_batch(ref, "ink", "ink", INK)
    add_batch(exp, "ink", "ink", INK + "\nctx.apply_ink(ink)")
    assert np.array_equal(np.load(ref.checkpoint_path(0)),
                          np.load(exp.checkpoint_path(0)))


def test_explicit_pencil_apply_equals_auto_composite(workdir):
    ref = Session.create(workdir / "ref")
    exp = Session.create(workdir / "exp")
    add_batch(ref, "pencil", "ink", PENCIL)
    add_batch(exp, "pencil", "ink", PENCIL + "\n" + PENCIL_APPLY)
    assert np.array_equal(np.load(ref.checkpoint_path(0)),
                          np.load(exp.checkpoint_path(0)))


def test_auto_composite_skips_applied_instance(workdir):
    """One explicit apply + one auto, two inks: equal to auto-only."""
    ref = Session.create(workdir / "ref")
    exp = Session.create(workdir / "exp")
    two = INK + "\nink2 = ctx.new_ink()\n" \
                "ink2.line([(200, 500), (900, 540)], w0=6.0)"
    add_batch(ref, "ink", "ink", two)
    add_batch(exp, "ink", "ink", INK + "\nctx.apply_ink(ink)\n"
                       "ink2 = ctx.new_ink()\n"
                       "ink2.line([(200, 500), (900, 540)], w0=6.0)")
    assert np.array_equal(np.load(ref.checkpoint_path(0)),
                          np.load(exp.checkpoint_path(0)))


def test_second_explicit_apply_fails_accept(workdir):
    root = workdir / "p"
    s = Session.create(root)
    path = s.batches_dir / "000_bad.py"
    path.write_text(batch_source("bad", "ink", INK + "\n"
                                 "ctx.apply_ink(ink)\nctx.apply_ink(ink)"),
                    encoding="utf-8")
    with pytest.raises(BatchError) as excinfo:
        s.accept(path)
    assert "already applied" in str(excinfo.value)

    # A failed accept must not append to the log or leave a checkpoint behind.
    s2 = Session(root)
    s2.load()
    assert s2.batches == []
    assert not s2.checkpoint_path(0).exists()

    proc = run_paint(["--project", root, "accept", path])
    assert proc.returncode == 2, proc.stderr
    assert "already applied" in proc.stderr
