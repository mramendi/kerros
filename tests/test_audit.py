"""§12.6 / §12.7 — the audit gate (static AST checks, §6.5)."""

from __future__ import annotations

import numpy as np
import pytest

from helpers import batch_source

from kerros import api
from kerros.session import AuditError, Session, audit_source


def _audit(source):
    return audit_source(source, filename="<test>")


def _errors(source):
    return _audit(source).errors


def test_canonical_batch_passes():
    source = batch_source("ok", "sky", """
        m = api.ellipse_mask(1200, 600, 300, 200, blur=4.0)
        ctx.set_reach(m)
        api.glaze(cv, m, (0.80, 0.86, 0.94), a=0.4, seed=101)
        api.gouache(cv, m, (0.9, 0.9, 0.9), op=0.3, seed=102)
        """)
    result = _audit(source)
    assert result.ok, result.errors
    assert not result.warnings


def test_canvas_reading_without_marker_rejected():
    source = batch_source("read", "sky", """
        dark = (cv[..., 0] < 0.5)
        m = api.ellipse_mask(1200, 600, 300, 200)
        api.glaze(cv, m, (0.8, 0.8, 0.8), a=0.4, seed=101)
        """)
    errors = _errors(source)
    assert any("canvas reading" in e and "canvas_reading" in e for e in errors)


def test_canvas_reading_with_marker_passes():
    source = batch_source("read_ok", "ink", """
        ctx.canvas_reading()
        dark = (cv[..., 0] < 0.5)
        ink = ctx.new_ink()
        ink.line([(300, 900), (900, 880)], w0=4.0)
        """)
    assert _audit(source).ok


def test_ctx_canvas_alias_whitelisted_but_marker_still_required():
    aliased = batch_source("alias", "sky", """
        cv = ctx.canvas
        m = api.ellipse_mask(1200, 600, 300, 200)
        api.glaze(cv, m, (0.8, 0.8, 0.8), a=0.4, seed=101)
        """)
    assert _audit(aliased).ok

    read_attr = batch_source("attr", "sky", """
        ratio = ctx.canvas[100, 100, 0]
        """)
    assert any("ctx.canvas" in e for e in _errors(read_attr))


def test_stray_import_rejected():
    source = batch_source("imp", "sky", """
        m = api.ellipse_mask(1200, 600, 300, 200)
        api.glaze(cv, m, (0.8, 0.8, 0.8), a=0.4, seed=101)
        """, imports="import os\nimport cv2\nfrom kerros import api\n")
    errors = _errors(source)
    assert any("'os'" in e for e in errors)
    assert any("'cv2'" in e for e in errors)


def test_missing_layer_rejected():
    source = '"""no layer"""\n\nfrom kerros import api\n\n' \
             'def commands(ctx):\n    pass\n'
    assert any("LAYER" in e for e in _errors(source))


def test_seedless_gouache_rejected_and_wrapper_raises():
    source = batch_source("seedless", "sky", """
        m = api.ellipse_mask(1200, 600, 300, 200)
        api.gouache(cv, m, (0.9, 0.2, 0.2), op=0.5)
        """)
    errors = _errors(source)
    assert any("seedless gouache" in e for e in errors)

    # The enforcement layer is the wrapper: TypeError before the engine call.
    with pytest.raises(TypeError):
        api.gouache(np.zeros((4, 4, 3), np.float32),
                    np.ones((4, 4), np.float32), (0.9, 0.2, 0.2))
    with pytest.raises(TypeError):
        api.screen(np.zeros((4, 4, 3), np.float32),
                   np.ones((4, 4), np.float32), (0.9, 0.2, 0.2))


def test_seedless_glaze_warns_but_passes():
    source = batch_source("glz", "sky", """
        m = api.ellipse_mask(1200, 600, 300, 200)
        api.glaze(cv, m, (0.8, 0.8, 0.8), a=0.4)
        """)
    result = _audit(source)
    assert result.ok
    assert any("glaze" in w and "seed" in w for w in result.warnings)


def test_audit_failure_leaves_project_untouched(workdir):
    s = Session.create(workdir / "p")
    manifest_before = (s.root / "manifest.json").read_bytes()

    path = s.batches_dir / "000_bad.py"
    path.write_text(batch_source("bad", "sky", """
        import subprocess
        m = api.ellipse_mask(1200, 600, 300, 200)
        api.glaze(cv, m, (0.8, 0.8, 0.8), a=0.4, seed=101)
        """), encoding="utf-8")
    with pytest.raises(AuditError):
        s.accept(path)

    assert (s.root / "manifest.json").read_bytes() == manifest_before
    assert not (s.root / "checkpoints" / "000.npy").exists()
    assert not (s.root / "review" / "000_after.png").exists()


def test_double_apply_is_a_warning_statically():
    source = batch_source("dbl", "ink", """
        ink = ctx.new_ink()
        ink.line([(200, 200), (900, 240)], w0=6.0)
        ctx.apply_ink(ink)
        ctx.apply_ink(ink)
        """)
    result = _audit(source)
    assert result.ok
    assert any("apply" in w and "'ink'" in w for w in result.warnings)
