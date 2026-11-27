"""`paint rebuild` — regenerate the gitignored checkpoints from the log."""

from __future__ import annotations

import shutil

from helpers import add_batch, run_paint

from kerros.session import Session


def test_rebuild_regenerates_checkpoints(workdir):
    session = Session.create(workdir / "p")
    add_batch(session, "a", "sky",
              "m = api.ellipse_mask(600, 500, 200, 120, blur=4.0)\n"
              "api.glaze(cv, m, (0.8, 0.8, 0.8), a=0.4, seed=101)")
    add_batch(session, "b", "ground",
              "m = api.ellipse_mask(1200, 900, 200, 120, blur=4.0)\n"
              "api.glaze(cv, m, (0.7, 0.7, 0.6), a=0.3, seed=102)")
    shutil.rmtree(session.checkpoints_dir)
    assert not (session.checkpoints_dir / "001.npy").exists()

    proc = run_paint(["--project", session.root, "rebuild"])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "rebuild: OK — 2 checkpoint(s) written from the log" in proc.stdout
    for i in range(2):
        assert (session.checkpoints_dir / ("%03d.npy" % i)).is_file()
    assert (session.root / "render.png").is_file()

    proc = run_paint(["--project", session.root, "verify"])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "verify: OK" in proc.stdout
