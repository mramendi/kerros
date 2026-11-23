"""Shared helpers for the Kerros acceptance tests (SPEC §12)."""

from __future__ import annotations

import json
import subprocess
import textwrap
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PAINT = REPO / ".venv" / "bin" / "paint"


def run_paint(args, cwd=None, timeout=900):
    """Run the CLI as a separate process (determinism + contract tests)."""
    assert PAINT.exists(), "kerros venv missing: %s" % PAINT
    return subprocess.run(
        [str(PAINT)] + [str(a) for a in args],
        cwd=str(cwd or REPO), capture_output=True, text=True, timeout=timeout)


def batch_source(slug, layer, body, imports="from kerros import api\n"):
    """Build a valid batch file; ``body`` is dedented then indented one level."""
    body = textwrap.indent(textwrap.dedent(body).strip("\n"), "    ")
    return ('"""%s \u2014 test batch. Layer: %s."""\n\n%s\nLAYER = "%s"\n\n\n'
            'def commands(ctx):\n%s\n' % (slug, layer, imports, layer, body))


def add_batch(session, slug, layer, body, imports="from kerros import api\n"):
    """Write batches/NNN_slug.py and accept it; returns the AcceptResult."""
    index = session.manifest["cursor"]["next_batch"]
    path = session.batches_dir / ("%03d_%s.py" % (index, slug))
    path.write_text(batch_source(slug, layer, body, imports), encoding="utf-8")
    return session.accept(path)


def json_envelope(args, cwd=None):
    proc = run_paint(list(args) + ["--json"], cwd=cwd)
    assert proc.stdout.strip(), "empty --json stdout (stderr: %s)" % proc.stderr
    return proc, json.loads(proc.stdout)
