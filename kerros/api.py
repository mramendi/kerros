"""The Kerros Canvas API — the only painting surface batch files may use.

Batch files may import this module (``from kerros import api``,
``from kerros.api import glaze``, ``import kerros.api``) and
``kerros.geometry``; the runner also injects the public command wrappers
into every batch namespace directly.

Design (SPEC §5): the wrappers mirror the vendored engine 1:1 — same names,
same parameters, same semantics — so every kettu idiom transfers.  Kerros
adds:

* an explicit-seed policy (R2): ``gouache``/``screen`` REQUIRE ``seed``
  (TypeError if missing); ``glaze``/``hatch`` warn when called without an
  explicit ``seed=``.  ``ink.line(..., seed=None)`` is exempt: one fresh
  ``Ink`` per batch (R1) makes the instance RNG batch-local and
  deterministic.
* a view-ghost factor (``_view_ghost``): the runner sets it before a
  ghosted replay and resets it afterwards.  Wrappers scale the density
  argument (``a`` for glaze) or the opacity (``op`` for everything else) by
  it at call time.  This is single-threaded runner state by design.
* scoped context setters (``Ctx.set_reach`` etc.): they write the engine
  module globals, and the runner snapshots/restores those around each
  batch, so a batch can never leak reach/vignette/rim state into another.
"""

from __future__ import annotations

import operator
import sys

import numpy as np

from . import engine as _engine

__all__ = [
    "W", "H", "X", "Y", "PAPER_HF", "PAPER_MF", "PAPER",
    "new_canvas", "catmull", "poly_mask", "ellipse_mask", "thick_path_poly",
    "noise", "wobble",
    "glaze", "gouache", "screen", "hatch",
    "Ctx", "ProjectInfo",
    "INK_DEFAULT_COLOR", "INK_DEFAULT_OP",
    "PENCIL_DEFAULT_COLOR", "PENCIL_DEFAULT_OP", "PENCIL_DEFAULT_GRAIN",
]

# ---------------------------------------------------------------- constants
W, H = _engine.W, _engine.H
X, Y = _engine.X, _engine.Y
PAPER_HF = _engine.PAPER_HF
PAPER_MF = _engine.PAPER_MF
PAPER = _engine.PAPER

# Auto-composite defaults (SPEC §4.2 step 6, §5.1).  Ink uses the engine's
# own `Ink.apply` defaults; "plain pencil" is the class with a neutral gray
# (SPEC §2.4).  Colored pencil/pigment wants an explicit ctx.apply_* call.
INK_DEFAULT_COLOR = (0.27, 0.17, 0.10)
INK_DEFAULT_OP = 0.9
PENCIL_DEFAULT_COLOR = (0.30, 0.27, 0.24)
PENCIL_DEFAULT_OP = 0.65
PENCIL_DEFAULT_GRAIN = 0.15

# Runner-owned view state: ghost factor for the view replay in progress.
# Deliberately NOT thread-safe; the runner is single-threaded (SPEC §5).
_view_ghost = 1.0


# ---------------------------------------------------------------- mask/geom
# Engine-identical pass-throughs.  These carry no mutable engine state, so
# importing the values/functions is safe (SPEC §4.3 concerns engine globals
# only: wrappers and the session touch engine.X, never a frozen copy).
def new_canvas():
    """A fresh paper canvas — (H, W, 3) float32 in 0..1. In batches use the injected ``cv``."""
    return _engine.new_canvas()


def catmull(points, closed=True, n=14):
    """A smooth curve through the control points (engine-identical)."""
    return _engine.catmull(points, closed=closed, n=n)


def poly_mask(pts, blur=0.0):
    """A filled polygon mask (engine-identical)."""
    return _engine.poly_mask(pts, blur=blur)


def ellipse_mask(cx, cy, rx, ry, ang=0.0, blur=0.0):
    """An ellipse mask (engine-identical)."""
    return _engine.ellipse_mask(cx, cy, rx, ry, ang=ang, blur=blur)


def thick_path_poly(center, w0, w1=None):
    """A polygon made from a thick, tapering line (engine-identical)."""
    return _engine.thick_path_poly(center, w0, w1=w1)


def noise(scale, seed, octaves=1):
    """Value noise in about -1..1 (engine-identical; explicit seed required by the engine)."""
    return _engine.noise(scale, seed, octaves=octaves)


def wobble(m, amp, scale, seed):
    """A smoothly warped mask (engine-identical)."""
    return _engine.wobble(m, amp, scale, seed)


# ---------------------------------------------------------------- seed policy
class _Sentinel:
    __slots__ = ("_name",)

    def __init__(self, name):
        self._name = name

    def __repr__(self):  # pragma: no cover - debugging aid
        return "<%s>" % self._name


_UNSET = _Sentinel("seed-unset")
_REQUIRED = _Sentinel("seed-required")


def _warn(msg):
    print("kerros: warning: " + msg, file=sys.stderr)


def _as_seed(value, name):
    """Validate an explicit seed.  Seeds must be integers (engine does seed +/- k)."""
    if value is None:
        raise TypeError(
            "%s() seed must be an integer, not None (Kerros rule R2: no seedless "
            "gouache/screen; use an explicit seed=)" % name
        )
    try:
        return operator.index(value)
    except TypeError:
        raise TypeError("%s() seed must be an integer, got %r" % (name, value)) from None


def _resolve_optional_seed(value, name):
    if value is _UNSET:
        _warn(
            "%s() called without an explicit seed=; the protocol requires one "
            "(engine default 0 used for this call)" % name
        )
        return 0
    return _as_seed(value, name)


def _require_seed(value, name):
    if value is _REQUIRED:
        raise TypeError(
            "%s() requires an explicit seed= keyword argument (Kerros rule R2: "
            "seedless gouache/screen are order-dependent through the engine's "
            "hidden reach counter)" % name
        )
    return _as_seed(value, name)


# ---------------------------------------------------------------- painting
def glaze(cv, m, col, a=0.5, edge=0.6, edge_w=4.0, gran=0.35, bloom=0.25,
          bloom_scale=70, seed=_UNSET, wob=3.0, wob_scale=40, light=None,
          light_k=0.0):
    """A transparent glaze (engine-identical; explicit seed recommended, warns if absent)."""
    seed = _resolve_optional_seed(seed, "glaze")
    return _engine.glaze(
        cv, m, col, a=a * _view_ghost, edge=edge, edge_w=edge_w, gran=gran,
        bloom=bloom, bloom_scale=bloom_scale, seed=seed, wob=wob,
        wob_scale=wob_scale, light=light, light_k=light_k,
    )


def gouache(cv, m, col, op=1.0, seed=_REQUIRED):
    """Opaque paint (engine-identical).  ``seed`` is REQUIRED (rule R2)."""
    seed = _require_seed(seed, "gouache")
    return _engine.gouache(cv, m, col, op=op * _view_ghost, seed=seed)


def screen(cv, m, col, op=1.0, seed=_REQUIRED):
    """A screen (lightening) pass (engine-identical).  ``seed`` is REQUIRED (rule R2)."""
    seed = _require_seed(seed, "screen")
    return _engine.screen(cv, m, col, op=op * _view_ghost, seed=seed)


def hatch(ink, region, angle, spacing, length=None, w=1.0, jitter=0.6,
          seed=_UNSET, density=None, breaks=0.4):
    """Hatch strokes into ``ink`` (engine-identical; explicit seed recommended, warns if absent)."""
    seed = _resolve_optional_seed(seed, "hatch")
    return _engine.hatch(
        ink, region, angle, spacing, length=length, w=w, jitter=jitter,
        seed=seed, density=density, breaks=breaks,
    )


# ---------------------------------------------------------------- ctx
class ProjectInfo:
    """Read-only view of the project a batch is running in (``ctx.project``)."""

    __slots__ = ("name", "root", "batches", "checkpoints", "review")

    def __init__(self, name, root, batches, checkpoints, review):
        self.name = name
        self.root = str(root)
        self.batches = str(batches)
        self.checkpoints = str(checkpoints)
        self.review = str(review)

    def __repr__(self):  # pragma: no cover - debugging aid
        return "ProjectInfo(%r)" % (self.name,)


class Ctx:
    """The per-batch context handed to ``commands(ctx)``.

    Enforces the two composite rules of SPEC §5.1: an ``Ink`` instance (or a
    ``Pencil`` key) is composited exactly once — explicit ``apply_*`` marks
    it, batch-end auto-composite skips it, and a second explicit apply is a
    runtime error (the engine has no ``clear()``).
    """

    def __init__(self, *, canvas, project, layer, batch_index):
        self._canvas = canvas
        self.project = project
        self.layer = layer
        self.batch_index = batch_index
        self._notes = []
        self._reads_canvas = False
        self._canvas_accessed = False
        self._ink_order = []
        self._pencil_order = []
        self._applied_ink = set()      # id(ink)
        self._applied_key = set()      # (id(pen), key)

    # -- canvas handle (SPEC §5.3) ----------------------------------------
    @property
    def canvas(self):
        """The canvas object.  Reading it requires ``ctx.canvas_reading()`` first.

        The audit (SPEC §6.5 check 4) rejects a batch that touches
        ``ctx.canvas`` (except the bare ``cv = ctx.canvas`` alias) without
        the marker; batch code should paint through the injected ``cv``.
        """
        self._canvas_accessed = True
        return self._canvas

    def canvas_reading(self):
        """Declare that this batch reads canvas content (makes it order-dependent)."""
        self._reads_canvas = True

    # -- notes (replaces print; SPEC §6.2) --------------------------------
    def log(self, msg):
        """Record a batch note; the runner timestamps it into review/NNN_notes.txt."""
        self._notes.append(str(msg))

    # -- stroke tools (R1: fresh instances only) --------------------------
    def new_ink(self):
        """A fresh ``Ink`` instance for this batch (never reuse across batches)."""
        ink = _engine.Ink()
        self._ink_order.append(ink)
        return ink

    def new_pencil(self):
        """A fresh ``Pencil`` instance for this batch (never reuse across batches)."""
        pen = _engine.Pencil()
        self._pencil_order.append(pen)
        return pen

    # -- explicit compositing (interleaved case) --------------------------
    def apply_ink(self, ink, col=INK_DEFAULT_COLOR, op=INK_DEFAULT_OP, mask=None):
        """Composite ``ink`` onto the canvas NOW (marks it applied; double apply raises)."""
        if id(ink) in self._applied_ink:
            raise RuntimeError(
                "this Ink instance was already applied in this batch; the engine "
                "has no clear() and a second apply would double-composite (SPEC §5.1)"
            )
        result = ink.apply(self._canvas, col=col, op=op * _view_ghost, mask=mask)
        self._applied_ink.add(id(ink))
        return result

    def apply_pencil(self, pen, key, col, op=0.7, mode="multiply", grain=0.15):
        """Composite one pencil ``key`` NOW (marks it applied; double apply raises)."""
        ident = (id(pen), key)
        if ident in self._applied_key:
            raise RuntimeError(
                "this pencil key (%r) was already applied in this batch; a second "
                "apply would double-composite (SPEC §5.1)" % (key,)
            )
        result = pen.apply(self._canvas, key, col, op=op * _view_ghost, mode=mode,
                           grain=grain)
        self._applied_key.add(ident)
        return result

    # -- scoped engine-global setters (R3; SPEC §5.2) ---------------------
    def set_reach(self, F=None):
        """Scope the wash reach field to this batch (None clears).

        ``F`` is a DISTANCE FIELD IN PIXELS (engine semantic, akvarelli.py:127
        "reach field F in pixels"), not a 0..1 region mask.  Passing a mask
        makes washes paint ~nothing, silently — so a mask-shaped field warns
        here (no error and no auto-conversion: explicit state).  Build the
        field with ``kerros.geometry.distance_field(mask)``.
        """
        if F is not None:
            arr = np.asarray(F)
            peak = float(np.max(arr)) if arr.size else 0.0
            if peak <= 1.5:
                _warn(
                    "set_reach: F looks like a 0..1 mask (max %.2f), not a "
                    "distance field in pixels — the wash will paint ~nothing. "
                    "The engine wants F = distance-to-edge in px, e.g. "
                    "cv2.distanceTransform((m > 0.5).astype(np.uint8), "
                    "cv2.DIST_L2, 3). Pass None to clear." % peak
                )
        _engine.set_reach(F)

    def set_ink_reach(self, m):
        """Scope the ink reach mask to this batch."""
        _engine.set_ink_reach(m)

    def set_vignette(self, v):
        """Scope a vignette mask (or None) to this batch."""
        _engine.set_vignette(v)

    def set_rim(self, k=0.55, w=4.5):
        """Scope the wet-edge rim constants (RIM_K, RIM_W) to this batch."""
        _engine.RIM_K = k
        _engine.RIM_W = w

    # -- runner-facing helpers (not part of the batch protocol) -----------
    @property
    def reads_canvas(self):
        return self._reads_canvas

    @property
    def notes(self):
        return list(self._notes)

    def _auto_composite(self):
        """Composite every unapplied instance/key, in declaration order (SPEC §4.2 step 6)."""
        for ink in self._ink_order:
            if id(ink) not in self._applied_ink:
                ink.apply(self._canvas, col=INK_DEFAULT_COLOR,
                          op=INK_DEFAULT_OP * _view_ghost)
                self._applied_ink.add(id(ink))
        for pen in self._pencil_order:
            for key in list(pen.layers.keys()):
                ident = (id(pen), key)
                if ident not in self._applied_key:
                    pen.apply(self._canvas, key, PENCIL_DEFAULT_COLOR,
                              op=PENCIL_DEFAULT_OP * _view_ghost,
                              mode="multiply", grain=PENCIL_DEFAULT_GRAIN)
                    self._applied_key.add(ident)
