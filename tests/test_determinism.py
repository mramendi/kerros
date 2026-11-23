"""§12.1 — cross-process determinism: the demo log, twice, bit-exact."""

from __future__ import annotations

import shutil

import numpy as np

from helpers import REPO, run_paint

DEMO = REPO / "projects" / "demo_smoke"


def test_demo_log_replays_bit_exactly_across_processes(workdir):
    sources = sorted((DEMO / "batches").glob("[0-9][0-9][0-9]_*.py"))
    assert 4 <= len(sources) <= 6, "the demo log must have 4-6 batches"

    roots = []
    for name in ("a", "b"):
        root = workdir / name
        proc = run_paint(["init", root])
        assert proc.returncode == 0, proc.stderr
        for src in sources:
            shutil.copy(src, root / "batches" / src.name)
            proc = run_paint(["accept", "batches/" + src.name], cwd=root)
            assert proc.returncode == 0, proc.stderr
        roots.append(root)

    for i in range(len(sources)):
        a = np.load(roots[0] / "checkpoints" / ("%03d.npy" % i))
        b = np.load(roots[1] / "checkpoints" / ("%03d.npy" % i))
        assert a.shape == (1350, 2400, 3)
        assert a.dtype == np.float32
        assert np.array_equal(a, b), "checkpoint %03d differs between runs" % i

    # The in-repo demo's accepted state must be the same painting: the log is
    # the source of truth (checkpoints are regenerable).
    stored = DEMO / "checkpoints" / ("%03d.npy" % (len(sources) - 1))
    if stored.exists():
        fresh = np.load(roots[0] / "checkpoints" / stored.name)
        assert np.array_equal(np.load(stored), fresh)
