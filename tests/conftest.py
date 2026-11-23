"""Shared fixtures for the Kerros acceptance tests (SPEC §12).

Checkpoints are ~38 MB each, so test projects are created under the box's
approved scratch root (/srv/ssd), never under /tmp on the small root disk.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

BIG_TMP = Path("/srv/ssd/tmp/opencode/kerros-tests")


@pytest.fixture
def workdir(request):
    """A clean scratch directory on /srv/ssd, named after the test."""
    name = request.node.name.replace("/", "_").replace("::", "_")
    root = BIG_TMP / name
    shutil.rmtree(root, ignore_errors=True)
    root.mkdir(parents=True)
    yield root
    shutil.rmtree(root, ignore_errors=True)
