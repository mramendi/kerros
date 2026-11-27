"""Shared fixtures for the Kerros acceptance tests (SPEC §12).

Checkpoints are ~38 MB each, so test projects are created under
``$KERROS_TMP_DIR/kerros-tests`` when that variable is set, else under
``<system tempdir>/kerros-tests``.  On the box TMPDIR is the approved big
scratch disk (/srv/ssd/tmp/opencode), so the default lands off the root disk.
"""

from __future__ import annotations

import os
import shutil
import tempfile
from pathlib import Path

import pytest

BIG_TMP = Path(os.environ.get("KERROS_TMP_DIR") or tempfile.gettempdir()) / "kerros-tests"


@pytest.fixture
def workdir(request):
    """A clean scratch directory under BIG_TMP, named after the test."""
    name = request.node.name.replace("/", "_").replace("::", "_")
    root = BIG_TMP / name
    shutil.rmtree(root, ignore_errors=True)
    root.mkdir(parents=True)
    yield root
    shutil.rmtree(root, ignore_errors=True)
