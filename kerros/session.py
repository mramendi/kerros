"""Session: the log, the manifest, batch execution, replay, checkpoints, audit.

The log is the painting (SPEC §0.1): the manifest records the accepted batch
files in order, and every canvas is re-rendered deterministically from that
log.  This module is the runner: it neutralizes the engine's four
order-dependence hazards (§2.2) so that replay is bit-exact.

Never import mutable engine globals by value here — always touch
``engine.REACH`` etc. through the module (SPEC §4.3).
"""

from __future__ import annotations

import ast
import json
import os
import re
import runpy
import shutil
import sys
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from . import api, engine, review

MANIFEST_VERSION = 1
BATCH_FILENAME_RE = re.compile(r"^(\d{3})_([A-Za-z0-9_]+)\.py$")
SLUG_RE = re.compile(r"^[A-Za-z0-9_]+$")

DEFAULT_RIM_K = 0.55
DEFAULT_RIM_W = 4.5


# --------------------------------------------------------------------- errors
class KerrosError(Exception):
    """Base class for runner errors."""


class ManifestError(KerrosError):
    """A manifest/checkpoint/project-integrity problem (CLI exit 3)."""


class BatchError(KerrosError):
    """A batch could not be accepted/executed (CLI exit 2)."""


class AuditError(KerrosError):
    """A batch failed the static audit (CLI exit 2)."""


class VerifyFailure(KerrosError):
    """A verify run found a mismatch (CLI exit 2)."""


# --------------------------------------------------------------------- helpers
def utc_now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def temp_root():
    """Where scratch artifacts go: $KERROS_TMP_DIR, else the box's tmp, else system tmp."""
    for cand in (os.environ.get("KERROS_TMP_DIR"), "/srv/ssd/tmp/opencode"):
        if cand and Path(cand).is_dir():
            return cand
    return None


def _note_from_docstring(doc):
    if not doc:
        return ""
    lines = [ln.strip() for ln in doc.strip().splitlines() if ln.strip()]
    if not lines:
        return ""
    note = lines[0]
    if len(lines) > 1:
        note = " ".join(lines[1:]).strip()
    else:
        for sep in (" \u2014 ", " -- ", " - ", ": "):
            if sep in note:
                head, tail = note.split(sep, 1)
                if len(head.split()) <= 2:
                    note = tail
                    break
    # Drop the conventional "Layer: <name>." tail: the manifest has the tag.
    note = re.sub(r"\s*Layer:\s*[A-Za-z0-9_]+\s*\.?\s*$", "", note)
    return note.strip()


def effect_bbox(before, after, pad=8):
    """Extent of the pixels the batch changed, padded and clamped (SPEC §8)."""
    diff = np.max(np.abs(after - before), axis=2)
    ys, xs = np.nonzero(diff > 1e-6)
    if xs.size == 0:
        return [0, 0, 0, 0]
    h, w = diff.shape
    x0 = max(0, int(xs.min()) - pad)
    y0 = max(0, int(ys.min()) - pad)
    x1 = min(w, int(xs.max()) + 1 + pad)
    y1 = min(h, int(ys.max()) + 1 + pad)
    return [x0, y0, x1, y1]


def _snapshot_engine_globals():
    # Keep the references; restore puts the same objects back (SPEC §4.3).
    return (
        engine.REACH, engine.INK_REACH, engine.VIGNETTE,
        engine.DRY, engine.SOFT, engine.STREAK,
        engine.RIM_K, engine.RIM_W, engine._count[0],
    )


def _restore_engine_globals(snap):
    (engine.REACH, engine.INK_REACH, engine.VIGNETTE,
     engine.DRY, engine.SOFT, engine.STREAK,
     engine.RIM_K, engine.RIM_W) = snap[:8]
    engine._count[0] = snap[8]


def normalize_engine_globals():
    """Reset all mutable engine globals to their fresh-import values (run start)."""
    engine.REACH = None
    engine.INK_REACH = None
    engine.VIGNETTE = None
    engine.DRY = None
    engine.SOFT = None
    engine.STREAK = None
    engine.RIM_K = DEFAULT_RIM_K
    engine.RIM_W = DEFAULT_RIM_W
    engine._count[0] = 0


@contextmanager
def _batch_import_path(project_root):
    """Put the project dir on sys.path so ``import geometry`` resolves per project."""
    root = str(project_root)
    sys.path.insert(0, root)
    sys.modules.pop("geometry", None)
    try:
        yield
    finally:
        try:
            sys.path.remove(root)
        except ValueError:
            pass
        sys.modules.pop("geometry", None)


_INJECTED_API_NAMES = (
    "new_canvas", "catmull", "poly_mask", "ellipse_mask", "thick_path_poly",
    "noise", "wobble", "glaze", "gouache", "screen", "hatch",
    "X", "Y", "PAPER_HF",
)


def _batch_namespace(canvas, ctx):
    ns = {"cv": canvas, "ctx": ctx, "api": api}
    for name in _INJECTED_API_NAMES:
        ns[name] = getattr(api, name)
    return ns


# --------------------------------------------------------------------- audit
_SEED_SPECS = {
    # name: (positional index of `seed`, required-by-R2?)
    "gouache": (4, True),
    "screen": (4, True),
    "glaze": (9, False),
    "hatch": (7, False),
}


class AuditResult:
    def __init__(self, errors=None, warnings=None):
        self.errors = list(errors or [])
        self.warnings = list(warnings or [])

    @property
    def ok(self):
        return not self.errors

    def __repr__(self):  # pragma: no cover - debugging aid
        return "AuditResult(errors=%r, warnings=%r)" % (self.errors, self.warnings)


def _called_name(call):
    f = call.func
    if isinstance(f, ast.Name):
        return f.id
    if isinstance(f, ast.Attribute):
        return f.attr
    return None


def _is_numpy_call(call):
    f = call.func
    while isinstance(f, ast.Attribute):
        if isinstance(f.value, ast.Name) and f.value.id in ("np", "numpy"):
            return True
        f = f.value
    return isinstance(f, ast.Name) and f.id in ("np", "numpy")


def _check_structure(tree, res):
    if ast.get_docstring(tree, clean=False) is None:
        res.errors.append(
            "missing module docstring (first line = batch slug, rest = intent; SPEC §6.2)")
    layer_assigns = []
    for node in tree.body:
        value = None
        targets = []
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets, value = [node.target], node.value
        for t in targets:
            if isinstance(t, ast.Name) and t.id == "LAYER":
                layer_assigns.append((node.lineno, value))
    if not layer_assigns:
        res.errors.append("missing module-level LAYER = \"<name>\" (SPEC §6.2)")
    elif len(layer_assigns) > 1:
        res.errors.append("LAYER is assigned more than once (lines %s)" %
                          ", ".join(str(n[0]) for n in layer_assigns))
    else:
        lineno, value = layer_assigns[0]
        if not (isinstance(value, ast.Constant) and isinstance(value.value, str)
                and value.value.strip()):
            res.errors.append(
                "LAYER at line %d must be a non-empty string literal (SPEC §6.2)" % lineno)

    cmds = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "commands"]
    bad_async = [n for n in tree.body if isinstance(n, ast.AsyncFunctionDef)
                 and n.name == "commands"]
    if bad_async:
        res.errors.append("commands() must be a plain function, not async (SPEC §6.2)")
    elif not cmds:
        res.errors.append("missing `def commands(ctx)` at module level (SPEC §6.2)")
    elif len(cmds) > 1:
        res.errors.append("`commands` is defined more than once")
    else:
        a = cmds[0].args
        pos = a.posonlyargs + a.args
        if len(pos) != 1 or a.vararg is not None or a.kwonlyargs or a.kwarg is not None:
            res.errors.append(
                "commands() must take exactly one argument (ctx) (SPEC §6.2)")


def _check_imports(tree, res):
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                parts = alias.name.split(".")
                top = parts[0]
                if top == "kerros":
                    if len(parts) < 2 or parts[1] not in ("api", "geometry"):
                        res.errors.append(
                            "import of %r at line %d is not allowed: batch files may "
                            "import only kerros.api, kerros.geometry, project geometry, "
                            "math and numpy (SPEC §1)" % (alias.name, node.lineno))
                elif top in ("numpy", "math", "geometry"):
                    continue
                else:
                    res.errors.append(
                        "import of %r at line %d is not allowed (allowlist: kerros.api, "
                        "kerros.geometry, project geometry, math, numpy; SPEC §1)"
                        % (alias.name, node.lineno))
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                res.errors.append(
                    "relative import at line %d is not allowed (SPEC §1)" % node.lineno)
                continue
            mod = node.module or ""
            parts = mod.split(".") if mod else []
            top = parts[0] if parts else ""
            if top == "kerros":
                if len(parts) == 1:
                    for alias in node.names:
                        if alias.name not in ("api", "geometry"):
                            res.errors.append(
                                "`from kerros import %s` at line %d is not allowed; only "
                                "kerros.api / kerros.geometry may be imported (SPEC §1)"
                                % (alias.name, node.lineno))
                elif parts[1] not in ("api", "geometry"):
                    res.errors.append(
                        "`from %s import ...` at line %d is not allowed (SPEC §1)"
                        % (mod, node.lineno))
            elif top in ("numpy", "math", "geometry"):
                continue
            else:
                res.errors.append(
                    "`from %s import ...` at line %d is not allowed (allowlist: kerros.api, "
                    "kerros.geometry, project geometry, math, numpy; SPEC §1)"
                    % (mod or ".", node.lineno))


def _check_seeds(tree, res):
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        name = _called_name(node)
        spec = _SEED_SPECS.get(name)
        if spec is None:
            continue
        index, required = spec
        if any(kw.arg == "seed" for kw in node.keywords):
            continue
        starred = any(isinstance(a, ast.Starred) for a in node.args)
        has_dstar = any(kw.arg is None for kw in node.keywords)
        if not starred and len(node.args) > index:
            continue  # explicit positional seed
        if starred or has_dstar:
            res.warnings.append(
                "%s() at line %d: cannot verify seed (argument unpacking makes the "
                "seed position unknowable)" % (name, node.lineno))
        elif required:
            res.errors.append(
                "%s() at line %d: seedless %s is rejected — pass an explicit seed= "
                "(Kerros rule R2: seedless gouache/screen are order-dependent)"
                % (name, node.lineno, name))
        else:
            res.warnings.append(
                "%s() at line %d: no explicit seed= (the protocol requires one on every "
                "stochastic call; the engine default 0 is used)" % (name, node.lineno))


def _is_nonreading_cv(node, parents):
    p = parents.get(node)
    if isinstance(p, ast.Call):
        if node in p.args:
            return not _is_numpy_call(p)
        if any(kw.value is node for kw in p.keywords):
            return True
        return False
    if isinstance(p, ast.Assign) and any(t is node for t in p.targets):
        return True  # rebinding the handle is not reading content
    if isinstance(p, ast.AnnAssign) and p.target is node:
        return True
    return False


def _check_canvas_reading(tree, res):
    parents = {}
    for node in ast.walk(tree):
        for child in ast.iter_child_nodes(node):
            parents[child] = node

    marker = any(
        isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
        and isinstance(n.func.value, ast.Name) and n.func.value.id == "ctx"
        and n.func.attr == "canvas_reading"
        for n in ast.walk(tree)
    )

    readings = []
    for node in ast.walk(tree):
        if (isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name)
                and node.value.id == "ctx" and node.attr == "canvas"):
            p = parents.get(node)
            whitelisted = (
                isinstance(p, ast.Assign) and len(p.targets) == 1
                and isinstance(p.targets[0], ast.Name) and p.targets[0].id == "cv"
                and p.value is node
            )
            if not whitelisted:
                readings.append((node.lineno, "ctx.canvas access"))
        elif isinstance(node, ast.Name) and node.id == "cv":
            if not _is_nonreading_cv(node, parents):
                readings.append(
                    (node.lineno, "cv used as a value, not as a direct call argument"))
    if readings and not marker:
        line, why = readings[0]
        res.errors.append(
            "canvas reading at line %d (%s) without ctx.canvas_reading(); call "
            "ctx.canvas_reading() as the batch's first statement, or paint through "
            "the injected cv handle only (SPEC §5.3/§6.5)" % (line, why))


def _check_print(tree, res):
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        f = node.func
        if (isinstance(f, ast.Name) and f.id == "print") or (
                isinstance(f, ast.Attribute) and f.attr == "print"):
            res.warnings.append(
                "print() at line %d is not allowed in a batch — use ctx.log(msg) "
                "(SPEC §6.2)" % node.lineno)


def _check_double_apply(tree, res):
    groups = {}
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        f = node.func
        if not (isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name)
                and f.value.id == "ctx"
                and f.attr in ("apply_ink", "apply_pencil")):
            continue
        if not node.args or not isinstance(node.args[0], ast.Name):
            continue
        ident = node.args[0].id
        if f.attr == "apply_pencil" and len(node.args) >= 2:
            key = ast.dump(node.args[1])
        else:
            key = None
        groups.setdefault((ident, key), []).append(node.lineno)
    for (ident, _key), lines in groups.items():
        if len(lines) > 1:
            res.warnings.append(
                "ctx.apply_* called twice on %r (lines %s); a second apply is a "
                "runtime error (SPEC §5.1)" % (ident, ", ".join(map(str, lines))))


def audit_source(source, filename="<batch>"):
    """Static AST audit of one batch source (SPEC §6.5)."""
    res = AuditResult()
    try:
        tree = ast.parse(source, filename=filename)
    except SyntaxError as exc:
        res.errors.append("syntax error at line %s: %s" % (exc.lineno, exc.msg))
        return res
    _check_structure(tree, res)
    _check_imports(tree, res)
    _check_seeds(tree, res)
    _check_canvas_reading(tree, res)
    _check_print(tree, res)
    _check_double_apply(tree, res)
    return res


def audit_file(path):
    path = Path(path)
    try:
        source = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ManifestError("cannot read batch file %s: %s" % (path, exc)) from exc
    return audit_source(source, filename=str(path))


# --------------------------------------------------------------------- results
@dataclass
class BatchRun:
    canvas: np.ndarray
    layer: str
    reads_canvas: bool
    notes: list = field(default_factory=list)
    docstring: str = ""


@dataclass
class AcceptResult:
    batch: str
    index: int
    layer: str
    checkpoint: str
    review_images: list = field(default_factory=list)
    notes: str | None = None
    bbox: list = field(default_factory=list)
    reads_canvas: bool = False
    revisit: bool = False
    warnings: list = field(default_factory=list)


@dataclass
class VerifyResult:
    match: bool
    first_mismatch: int | None
    checked: int
    stored: int
    missing: int


@dataclass
class RebuildResult:
    batches: int


# --------------------------------------------------------------------- session
class Session:
    """One painting project: manifest + batches + checkpoints + review."""

    def __init__(self, root):
        self.root = Path(root).resolve()
        self.manifest_path = self.root / "manifest.json"
        self.batches_dir = self.root / "batches"
        self.checkpoints_dir = self.root / "checkpoints"
        self.review_dir = self.root / "review"
        self.undone_dir = self.batches_dir / "_undone"
        self._manifest = None

    # -- lifecycle --------------------------------------------------------
    @classmethod
    def create(cls, root):
        root = Path(root).resolve()
        manifest_path = root / "manifest.json"
        if manifest_path.exists():
            raise ManifestError("a project already exists at %s (manifest.json present)" % root)
        root.mkdir(parents=True, exist_ok=True)
        (root / "batches").mkdir(exist_ok=True)
        (root / "checkpoints").mkdir(exist_ok=True)
        (root / "review").mkdir(exist_ok=True)
        manifest = {
            "version": MANIFEST_VERSION,
            "name": root.name,
            "canvas": {"w": engine.W, "h": engine.H},
            "review_round": 0,
            "layers": [{"name": "underdrawing", "visible": True, "ghost": 1.0}],
            "batches": [],
            "cursor": {"next_batch": 0, "layer": "underdrawing"},
        }
        _write_json(manifest_path, manifest)
        session = cls(root)
        session._manifest = manifest
        return session

    def load(self):
        if not self.manifest_path.exists():
            raise ManifestError("no manifest.json found at %s — is this a Kerros project? "
                                "(run `paint init <dir>` first)" % self.root)
        try:
            manifest = json.loads(self.manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ManifestError("cannot read manifest %s: %s" % (self.manifest_path, exc)) from exc
        if not isinstance(manifest, dict):
            raise ManifestError("manifest is not a JSON object")
        self._validate(manifest)
        self._manifest = manifest
        return manifest

    def _validate(self, manifest):
        if manifest.get("version") != MANIFEST_VERSION:
            raise ManifestError("unsupported manifest version %r (expected %d)"
                                % (manifest.get("version"), MANIFEST_VERSION))
        canvas = manifest.get("canvas") or {}
        if canvas.get("w") != engine.W or canvas.get("h") != engine.H:
            raise ManifestError(
                "manifest canvas %rx%r does not match the engine's pinned %dx%d "
                "(SPEC §4.1: no size option exists)"
                % (canvas.get("w"), canvas.get("h"), engine.W, engine.H))
        if not isinstance(manifest.get("name"), str):
            raise ManifestError("manifest name must be a string")
        if not isinstance(manifest.get("review_round"), int):
            raise ManifestError("manifest review_round must be an integer")
        layers = manifest.get("layers")
        if not isinstance(layers, list):
            raise ManifestError("manifest layers must be a list")
        names = set()
        for layer in layers:
            if not isinstance(layer, dict) or not isinstance(layer.get("name"), str):
                raise ManifestError("each layer must be an object with a string name")
            if layer["name"] in names:
                raise ManifestError("duplicate layer %r in manifest" % layer["name"])
            names.add(layer["name"])
            layer.setdefault("visible", True)
            layer.setdefault("ghost", 1.0)
            if not (0.0 <= float(layer["ghost"]) <= 1.0):
                raise ManifestError("layer %r ghost must be within 0..1" % layer["name"])
        batches = manifest.get("batches")
        if not isinstance(batches, list):
            raise ManifestError("manifest batches must be a list")
        for i, entry in enumerate(batches):
            if not isinstance(entry, dict) or not isinstance(entry.get("file"), str):
                raise ManifestError("batch entry %d must have a file name" % i)
            if not entry["file"].startswith("%03d_" % i):
                raise ManifestError(
                    "batch entry %d has file %r — log positions must be zero-padded "
                    "and contiguous (SPEC §4.1)" % (i, entry["file"]))
            if not isinstance(entry.get("layer"), str):
                raise ManifestError("batch entry %r has no layer tag" % entry["file"])
        cursor = manifest.get("cursor")
        if not isinstance(cursor, dict) or not isinstance(cursor.get("layer"), str):
            raise ManifestError("manifest cursor must carry a layer")
        if cursor.get("next_batch") != len(batches):
            raise ManifestError(
                "cursor.next_batch %r does not match the log length %d"
                % (cursor.get("next_batch"), len(batches)))

    @property
    def manifest(self):
        if self._manifest is None:
            self.load()
        return self._manifest

    def save(self):
        _write_json(self.manifest_path, self.manifest)

    # -- accessors --------------------------------------------------------
    @property
    def name(self):
        return self.manifest["name"]

    @property
    def batches(self):
        return self.manifest["batches"]

    @property
    def layers(self):
        return self.manifest["layers"]

    def layer(self, name):
        for layer in self.layers:
            if layer["name"] == name:
                return layer
        return None

    def ensure_layer(self, name):
        layer = self.layer(name)
        if layer is None:
            layer = {"name": name, "visible": True, "ghost": 1.0}
            self.layers.append(layer)
        return layer

    def batch_path(self, entry_or_index):
        if isinstance(entry_or_index, int):
            entry = self.batches[entry_or_index]
        else:
            entry = entry_or_index
        return self.batches_dir / entry["file"]

    def checkpoint_path(self, index):
        return self.checkpoints_dir / ("%03d.npy" % index)

    def project_info(self):
        return api.ProjectInfo(
            name=self.name, root=self.root, batches=self.batches_dir,
            checkpoints=self.checkpoints_dir, review=self.review_dir)

    # -- canvases ---------------------------------------------------------
    def canvas_at(self, index):
        """Load the accepted-state checkpoint after log position ``index``."""
        path = self.checkpoint_path(index)
        if not path.exists():
            raise ManifestError("missing checkpoint %s (run `paint verify`; the log is "
                                "the truth, checkpoints are regenerable)" % path)
        try:
            arr = np.load(path)
        except (OSError, ValueError) as exc:
            raise ManifestError("cannot load checkpoint %s: %s" % (path, exc)) from exc
        if arr.shape != (engine.H, engine.W, 3):
            raise ManifestError("checkpoint %s has shape %r, expected %r"
                                % (path, arr.shape, (engine.H, engine.W, 3)))
        if arr.dtype != np.float32:
            raise ManifestError("checkpoint %s has dtype %s, expected float32"
                                % (path, arr.dtype))
        return arr

    def canvas_before(self, index):
        """The canvas before log position ``index`` (new paper for index 0)."""
        if index <= 0:
            return engine.new_canvas()
        return self.canvas_at(index - 1)

    def current_canvas(self):
        if not self.batches:
            return engine.new_canvas()
        return self.canvas_at(len(self.batches) - 1)

    # -- execution --------------------------------------------------------
    def _execute_batch(self, path, canvas, *, index, ghost=1.0):
        """Run one batch on ``canvas`` in place (SPEC §4.2).  Caller normalizes at run start."""
        path = Path(path)
        if not path.exists():
            raise ManifestError("batch file not found: %s" % path)
        snap = _snapshot_engine_globals()
        ctx = api.Ctx(canvas=canvas, project=self.project_info(), layer="",
                      batch_index=index)
        api._view_ghost = float(ghost)
        try:
            try:
                with _batch_import_path(self.root):
                    module = runpy.run_path(str(path), init_globals=_batch_namespace(canvas, ctx))
            except KerrosError:
                raise
            except Exception as exc:
                raise BatchError("batch %s could not be loaded: %s: %s"
                                 % (path.name, type(exc).__name__, exc)) from exc

            layer = module.get("LAYER")
            if not isinstance(layer, str) or not layer.strip():
                raise BatchError("batch %s has no module-level string LAYER" % path.name)
            ctx.layer = layer
            commands = module.get("commands")
            if not callable(commands):
                raise BatchError("batch %s defines no callable commands(ctx)" % path.name)
            try:
                commands(ctx)
                ctx._auto_composite()
            except KerrosError:
                raise
            except Exception as exc:
                raise BatchError("batch %s failed: %s: %s"
                                 % (path.name, type(exc).__name__, exc)) from exc
        finally:
            _restore_engine_globals(snap)
            api._view_ghost = 1.0
        return BatchRun(canvas=canvas, layer=layer, reads_canvas=ctx.reads_canvas,
                        notes=ctx.notes, docstring=module.get("__doc__") or "")

    def _view_state(self, layer_name, overrides=None):
        if overrides and layer_name in overrides:
            return True, float(overrides[layer_name])
        layer = self.layer(layer_name)
        if layer is None:
            return True, 1.0
        return bool(layer.get("visible", True)), float(layer.get("ghost", 1.0))

    def replay(self, *, ghost_overrides=None, upto=None):
        """Re-render the whole log from fresh paper under the current view state."""
        normalize_engine_globals()
        canvas = engine.new_canvas()
        entries = self.batches if upto is None else self.batches[:upto]
        for i, entry in enumerate(entries):
            visible, ghost = self._view_state(entry["layer"], ghost_overrides)
            if not visible:
                continue
            self._execute_batch(self.batch_path(entry), canvas, index=i, ghost=ghost)
        return canvas

    def render(self, *, ghost_overrides=None):
        """Re-render the current VIEW to render.png and return its path."""
        canvas = self.replay(ghost_overrides=ghost_overrides)
        path = self.root / "render.png"
        engine.save(canvas, str(path))
        return path

    # -- accept -----------------------------------------------------------
    def accept(self, path):
        path = Path(path)
        if not path.is_absolute():
            path = (Path.cwd() / path).resolve()
        name = path.name
        match = BATCH_FILENAME_RE.match(name)
        if not match:
            raise BatchError("accept expects a file named NNN_slug.py, got %r" % name)
        index = int(match.group(1))
        next_batch = self.manifest["cursor"]["next_batch"]
        if index != next_batch:
            raise BatchError(
                "batch filename index %03d does not match the manifest's next_batch %03d"
                % (index, next_batch))
        if path.parent.resolve() != self.batches_dir.resolve():
            raise BatchError("accept expects a batch file inside %s (got %s)"
                             % (self.batches_dir, path))

        audit = audit_file(path)
        if audit.errors:
            raise AuditError("batch audit failed:\n" + "\n".join(
                "  ERROR: " + e for e in audit.errors))

        before = self.current_canvas()
        canvas = before.copy()
        normalize_engine_globals()
        run = self._execute_batch(path, canvas, index=index, ghost=1.0)
        bbox = effect_bbox(before, run.canvas)

        checkpoint = self.checkpoint_path(index)
        np.save(checkpoint, run.canvas)

        prior = list(self.batches)
        revisit = (bool(prior) and prior[-1]["layer"] != run.layer
                   and any(b["layer"] == run.layer for b in prior))
        note = _note_from_docstring(run.docstring)
        entry = {
            "file": name,
            "layer": run.layer,
            "note": note,
            "reads_canvas": bool(run.reads_canvas),
            "bbox": [int(v) for v in bbox],
            "accepted_at": utc_now(),
            "checkpoint": "checkpoints/%03d.npy" % index,
        }
        self.batches.append(entry)
        self.ensure_layer(run.layer)
        self.manifest["cursor"]["next_batch"] = index + 1
        self.manifest["cursor"]["layer"] = run.layer
        self.save()

        notes_path = None
        if run.notes:
            self.review_dir.mkdir(parents=True, exist_ok=True)
            notes_path = self.review_dir / ("%03d_notes.txt" % index)
            stamp = utc_now()
            with open(notes_path, "a", encoding="utf-8") as fh:
                for msg in run.notes:
                    fh.write("%s  %s\n" % (stamp, msg))

        images = review.generate(self, layer=run.layer)
        self.save()
        return AcceptResult(
            batch=name, index=index, layer=run.layer,
            checkpoint=str(checkpoint), review_images=images["images"],
            notes=str(notes_path) if notes_path else None,
            bbox=entry["bbox"], reads_canvas=entry["reads_canvas"],
            revisit=revisit, warnings=list(audit.warnings))

    # -- undo -------------------------------------------------------------
    def undo(self, n=1):
        n = int(n)
        total = len(self.batches)
        if n < 1:
            raise BatchError("undo count must be at least 1")
        if n > total:
            raise BatchError("cannot undo %d batches: the log has %d" % (n, total))
        start = total - n
        removed = [dict(entry) for entry in self.batches[start:]]
        moved = []
        for entry in removed:
            src = self.batches_dir / entry["file"]
            if src.exists():
                target = self._unique_undone(src.name)
                shutil.move(str(src), str(target))
                moved.append(str(target))
        for i in range(start, total):
            cp = self.checkpoint_path(i)
            if cp.exists():
                cp.unlink()
        del self.batches[start:]
        self.manifest["cursor"]["next_batch"] = start
        self.save()
        self.render()
        return {"undone": [entry["file"] for entry in removed],
                "restored": (str(self.checkpoint_path(start - 1)) if start else None),
                "moved": moved}

    def _unique_undone(self, name):
        self.undone_dir.mkdir(parents=True, exist_ok=True)
        target = self.undone_dir / name
        stem, suffix = Path(name).stem, Path(name).suffix
        i = 1
        while target.exists():
            target = self.undone_dir / ("%s_%d%s" % (stem, i, suffix))
            i += 1
        return target

    # -- verify -----------------------------------------------------------
    def verify(self):
        normalize_engine_globals()
        tmpdir = Path(tempfile.mkdtemp(prefix="kerros-verify-", dir=temp_root()))
        try:
            canvas = engine.new_canvas()
            checked = 0
            stored = 0
            missing = 0
            first = None
            for i, entry in enumerate(self.batches):
                self._execute_batch(self.batch_path(entry), canvas, index=i, ghost=1.0)
                np.save(tmpdir / ("%03d.npy" % i), canvas)
                stored_path = self.checkpoint_path(i)
                ok = False
                if stored_path.exists():
                    stored += 1
                    try:
                        disk = np.load(stored_path)
                    except (OSError, ValueError):
                        disk = None
                    ok = (disk is not None and disk.shape == canvas.shape
                          and np.array_equal(disk, canvas))
                else:
                    missing += 1
                if not ok and first is None:
                    first = i
                checked += 1
            return VerifyResult(match=first is None, first_mismatch=first,
                                checked=checked, stored=stored, missing=missing)
        finally:
            shutil.rmtree(tmpdir, ignore_errors=True)

    # -- rebuild ----------------------------------------------------------
    def rebuild(self):
        """Replay the log from scratch and regenerate every checkpoint + render.png.

        The log is the painting: checkpoints and the rendered view are derived
        state (gitignored), so a fresh clone regenerates them here.  Never
        touches review/ or manifest.json.
        """
        if not self.batches:
            raise BatchError("nothing to rebuild — the log has no batches")
        self.checkpoints_dir.mkdir(parents=True, exist_ok=True)
        normalize_engine_globals()
        canvas = engine.new_canvas()
        for i, entry in enumerate(self.batches):
            self._execute_batch(self.batch_path(entry), canvas, index=i, ghost=1.0)
            np.save(self.checkpoint_path(i), canvas)
        self.render()
        return RebuildResult(batches=len(self.batches))

    # -- layer / batch file helpers ---------------------------------------
    def layer_new(self, name):
        name = name.strip()
        if not name:
            raise BatchError("layer name must not be empty")
        if self.layer(name) is not None:
            raise ManifestError("layer %r already exists" % name)
        self.layers.append({"name": name, "visible": True, "ghost": 1.0})
        self.save()
        return self.layer(name)

    def layer_use(self, name):
        if self.layer(name) is None:
            raise ManifestError("unknown layer %r (see `paint layer list`)" % name)
        self.manifest["cursor"]["layer"] = name
        self.save()
        return name

    def layer_toggle(self, name, ghost=None):
        layer = self.layer(name)
        if layer is None:
            raise ManifestError("unknown layer %r (see `paint layer list`)" % name)
        if ghost is None:
            layer["visible"] = not bool(layer.get("visible", True))
        else:
            g = float(ghost)
            if not 0.0 <= g <= 1.0:
                raise BatchError("ghost must be within 0..1, got %r" % ghost)
            layer["ghost"] = g
            layer["visible"] = True
        self.save()
        return layer

    def layer_batch_count(self, name):
        return sum(1 for b in self.batches if b["layer"] == name)

    def batch_new(self, slug):
        if not SLUG_RE.match(slug or ""):
            raise BatchError("batch slug must be letters/digits/underscore, got %r" % slug)
        index = self.manifest["cursor"]["next_batch"]
        target = self.batches_dir / ("%03d_%s.py" % (index, slug))
        if target.exists():
            raise ManifestError("batch file already exists: %s" % target)
        template = _load_template()
        cursor_layer = self.manifest["cursor"]["layer"]
        source = template.replace("NNN_slug", "%03d_%s" % (index, slug))
        source = source.replace('LAYER = "underdrawing"', 'LAYER = "%s"' % cursor_layer)
        self.batches_dir.mkdir(parents=True, exist_ok=True)
        target.write_text(source, encoding="utf-8")
        return target

    # -- status -----------------------------------------------------------
    def status(self):
        last_round, images = review.last_review_images(self)
        layers = []
        for layer in self.layers:
            layers.append({
                "name": layer["name"],
                "visible": bool(layer.get("visible", True)),
                "ghost": float(layer.get("ghost", 1.0)),
                "batches": self.layer_batch_count(layer["name"]),
            })
        return {
            "name": self.name,
            "project": str(self.root),
            "canvas": dict(self.manifest["canvas"]),
            "batch_count": len(self.batches),
            "layers": layers,
            "cursor": dict(self.manifest["cursor"]),
            "review_round": int(self.manifest["review_round"]),
            "last_review_round": last_round,
            "last_review_images": [str(p) for p in images],
            "review_dir": str(self.review_dir),
        }


# --------------------------------------------------------------------- helpers
def _write_json(path, obj):
    path = Path(path)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def _load_template():
    """Find templates/batch_template.py (repo layout) or a packaged copy."""
    env = os.environ.get("KERROS_TEMPLATE")
    candidates = []
    if env:
        candidates.append(Path(env))
    pkg_root = Path(__file__).resolve().parent
    candidates.append(pkg_root.parent / "templates" / "batch_template.py")
    candidates.append(pkg_root / "templates" / "batch_template.py")
    for cand in candidates:
        if cand.is_file():
            return cand.read_text(encoding="utf-8")
    raise ManifestError(
        "batch template not found (looked for templates/batch_template.py next to the "
        "package); set KERROS_TEMPLATE to override")
