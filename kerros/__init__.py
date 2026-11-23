"""Kerros — an incremental, layered painting loop for agents.

The log is the painting: accepted batch files (``batches/NNN_slug.py``) plus
a manifest are replayed deterministically by the runner over an unmodified
vendored watercolor engine.  See README.md and the SPEC for the full story.
"""

__version__ = "0.1.0"

from . import api, engine, geometry  # noqa: F401  (public surface)
from .session import (  # noqa: F401
    AcceptResult,
    AuditError,
    AuditResult,
    BatchError,
    KerrosError,
    ManifestError,
    Session,
    VerifyResult,
    audit_file,
    audit_source,
)

__all__ = [
    "__version__",
    "api", "engine", "geometry",
    "Session", "AuditResult", "AcceptResult", "VerifyResult",
    "KerrosError", "ManifestError", "BatchError", "AuditError",
    "audit_file", "audit_source",
]
