"""§12.10 — the demo painting: valid, replayable, and kept in-repo."""

from __future__ import annotations

import subprocess

import numpy as np

from helpers import REPO, run_paint

DEMO = REPO / "projects" / "demo_smoke"


def test_demo_exists_and_verify_exits_zero():
    assert DEMO.is_dir()
    sources = sorted((DEMO / "batches").glob("[0-9][0-9][0-9]_*.py"))
    assert 4 <= len(sources) <= 6
    proc = run_paint(["--project", DEMO, "verify"])
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_demo_replay_and_render_are_deterministic(workdir):
    sources = sorted((DEMO / "batches").glob("[0-9][0-9][0-9]_*.py"))
    root = workdir / "replay"
    assert run_paint(["init", root]).returncode == 0
    for src in sources:
        (root / "batches" / src.name).write_bytes(src.read_bytes())
        proc = run_paint(["accept", "batches/" + src.name], cwd=root)
        assert proc.returncode == 0, proc.stderr

    # The log, replayed, is the painting: bit-exact against the demo's
    # accepted-state checkpoint (the worked example's ground truth).
    stored = DEMO / "checkpoints" / ("%03d.npy" % (len(sources) - 1))
    assert stored.is_file(), "demo checkpoints must be present for verify"
    fresh = np.load(root / "checkpoints" / stored.name)
    assert np.array_equal(fresh, np.load(stored))

    assert run_paint(["--project", root, "render"]).returncode == 0
    first = (root / "render.png").read_bytes()
    assert len(first) > 100_000, "the demo painting is suspiciously empty"
    assert run_paint(["--project", root, "render"]).returncode == 0
    assert (root / "render.png").read_bytes() == first


def test_demo_render_png_is_kept_in_repo():
    png = DEMO / "render.png"
    assert png.is_file() and png.stat().st_size > 100_000
    tracked = subprocess.run(
        ["git", "ls-files", "--error-unmatch", "projects/demo_smoke/batches"],
        cwd=str(REPO), capture_output=True, text=True)
    if tracked.returncode == 0:  # project history is committed
        assert subprocess.run(
            ["git", "ls-files", "--error-unmatch", "projects/demo_smoke/render.png"],
            cwd=str(REPO), capture_output=True, text=True).returncode == 0
