"""§12.8 — CLI contract: the §7 envelope, exit codes, revisit NOTE."""

from __future__ import annotations

import json

import numpy as np

from helpers import batch_source, json_envelope, run_paint

from kerros import engine

ENVELOPE_KEYS = {"ok", "command", "data", "warnings", "errors"}


def _json(args, cwd=None):
    proc, envelope = json_envelope(args, cwd=cwd)
    assert set(envelope) == ENVELOPE_KEYS, envelope
    return proc, envelope


def test_version_exits_zero():
    proc = run_paint(["--version"])
    assert proc.returncode == 0
    assert "0.1.0" in proc.stdout


def test_engine_constants_pinned():
    assert (engine.W, engine.H) == (2400, 1350)
    assert engine.RIM_K == 0.55
    assert engine.RIM_W == 4.5


def test_every_command_emits_the_envelope(workdir):
    root = workdir / "p"

    proc, out = _json(["init", root])
    assert proc.returncode == 0 and out["ok"] is True and out["command"] == "init"
    assert out["data"] == {}

    proc, out = _json(["--project", root, "status"])
    data = out["data"]
    assert proc.returncode == 0 and out["ok"] is True
    assert data["name"] == "p" and data["batch_count"] == 0
    assert data["cursor"] == {"next_batch": 0, "layer": "underdrawing"}
    assert data["review_round"] == 0

    proc, out = _json(["--project", root, "batch", "new", "sky"])
    assert proc.returncode == 0 and out["command"] == "batch new"
    assert out["data"] == {}
    assert (root / "batches" / "000_sky.py").is_file()
    assert 'LAYER = "underdrawing"' in (root / "batches" / "000_sky.py").read_text()

    proc, out = _json(["--project", root, "audit",
                       root / "batches" / "000_sky.py"])
    assert proc.returncode == 0 and out["ok"] is True and out["errors"] == []

    proc, out = _json(["--project", root, "accept",
                       root / "batches" / "000_sky.py"])
    data = out["data"]
    assert proc.returncode == 0 and out["ok"] is True
    assert data["batch"] == "000_sky.py"
    assert data["checkpoint"].endswith("checkpoints/000.npy")
    assert len(data["review_images"]) == 3
    assert data["notes"] is None

    proc, out = _json(["--project", root, "layer", "toggle",
                       "underdrawing", "--ghost", "0.2"])
    assert proc.returncode == 0 and out["data"] == {}
    manifest = json.loads((root / "manifest.json").read_text())
    layer = [l for l in manifest["layers"] if l["name"] == "underdrawing"][0]
    assert layer["visible"] is True and layer["ghost"] == 0.2

    proc, out = _json(["--project", root, "render",
                       "--ghost-layer", "underdrawing=0.0"])
    assert proc.returncode == 0 and out["data"] == {}
    assert (root / "render.png").is_file()
    manifest2 = json.loads((root / "manifest.json").read_text())
    assert manifest2["layers"] == manifest["layers"]  # throwaway preview

    proc, out = _json(["--project", root, "review", "--full"])
    assert proc.returncode == 0 and out["data"]["round"] == 1
    assert len(out["data"]["images"]) == 3

    proc, out = _json(["--project", root, "log"])
    assert proc.returncode == 0
    assert [b["file"] for b in out["data"]["batches"]] == ["000_sky.py"]

    proc, out = _json(["--project", root, "verify"])
    assert proc.returncode == 0 and out["data"]["match"] is True
    assert out["data"]["checked"] == 1

    proc, out = _json(["--project", root, "layer", "new", "ink"])
    assert proc.returncode == 0
    proc, out = _json(["--project", root, "layer", "use", "ink"])
    assert proc.returncode == 0
    proc, out = _json(["--project", root, "layer", "list"])
    assert proc.returncode == 0
    assert {l["name"] for l in out["data"]["layers"]} == {"underdrawing", "ink"}

    proc, out = _json(["--project", root, "undo", "1"])
    assert proc.returncode == 0 and out["data"] == {}
    assert not (root / "checkpoints" / "000.npy").exists()


def test_usage_errors_exit_1(workdir):
    root = workdir / "p"
    run_paint(["init", root])

    cases = [
        ["frobnicate"],
        ["--project", root, "accept"],
        ["--project", root, "render", "--ghost-layer", "underdrawing"],
        ["--project", root, "review", "underdrawing", "--full"],
    ]
    for args in cases:
        proc, out = _json(args)
        assert proc.returncode == 1, (args, proc.returncode, proc.stderr)
        assert out["ok"] is False and out["errors"]


def test_audit_failure_exit_2(workdir):
    root = workdir / "p"
    run_paint(["init", root])
    (root / "batches" / "000_bad.py").write_text(batch_source("bad", "sky", """
        m = api.ellipse_mask(1200, 600, 300, 200)
        api.gouache(cv, m, (0.9, 0.2, 0.2), op=0.5)
        """), encoding="utf-8")
    proc, out = _json(["--project", root, "accept",
                       root / "batches" / "000_bad.py"])
    assert proc.returncode == 2 and out["ok"] is False
    assert any("seedless gouache" in e for e in out["errors"])


def test_verify_mismatch_exit_2(workdir):
    root = workdir / "p"
    run_paint(["init", root])
    (root / "batches" / "000_a.py").write_text(batch_source("a", "sky", """
        m = api.ellipse_mask(1200, 600, 300, 200, blur=4.0)
        api.glaze(cv, m, (0.8, 0.8, 0.8), a=0.4, seed=101)
        """), encoding="utf-8")
    assert run_paint(["--project", root, "accept",
                      root / "batches" / "000_a.py"]).returncode == 0

    np.save(root / "checkpoints" / "000.npy", engine.new_canvas())  # corrupt
    proc, out = _json(["--project", root, "verify"])
    assert proc.returncode == 2 and out["data"]["match"] is False
    assert out["data"]["first_mismatch"] == 0


def test_manifest_error_exit_3(workdir):
    proc, out = _json(["--project", workdir / "nope", "status"])
    assert proc.returncode == 3 and out["ok"] is False
    assert any("manifest" in e for e in out["errors"])


def test_revisit_note_printed(workdir):
    from helpers import add_batch
    from kerros.session import Session

    s = Session.create(workdir / "p")
    add_batch(s, "a", "sky",
              "m = api.ellipse_mask(600, 500, 200, 120, blur=4.0)\n"
              "api.glaze(cv, m, (0.8, 0.8, 0.8), a=0.3, seed=1)")
    add_batch(s, "b", "ground",
              "m = api.ellipse_mask(1200, 900, 200, 120, blur=4.0)\n"
              "api.glaze(cv, m, (0.7, 0.7, 0.6), a=0.3, seed=2)")
    (s.batches_dir / "002_c.py").write_text(batch_source("c", "sky", """
        m = api.ellipse_mask(800, 600, 200, 120, blur=4.0)
        api.glaze(cv, m, (0.8, 0.8, 0.9), a=0.3, seed=3)
        """), encoding="utf-8")
    proc = run_paint(["--project", s.root, "accept", "batches/002_c.py"], cwd=s.root)
    assert proc.returncode == 0, proc.stderr
    assert "revisited" in proc.stdout and "log order is the stacking" in proc.stdout
