"""``paint`` — the agent's command surface (SPEC §7).

Exit codes: 0 ok, 1 usage, 2 audit/verify/accept failure, 3 manifest/IO.
Every command supports ``--json`` and emits the envelope
``{"ok", "command", "data", "warnings", "errors"}``.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import sys
import traceback
from pathlib import Path

from . import __version__, review as review_mod
from .session import (
    AuditError,
    BatchError,
    KerrosError,
    ManifestError,
    Session,
    audit_file,
)


class UsageError(Exception):
    """Bad CLI usage (exit 1, deliberately distinct from the audit's exit 2)."""


class _Parser(argparse.ArgumentParser):
    def error(self, message):  # argparse exits 2 by default — that collides with audit
        raise UsageError(message)


def _add_common(parser, suppress):
    default = argparse.SUPPRESS if suppress else None
    parser.add_argument("--project", default=default, metavar="DIR",
                        help="project directory (default: ./ if it holds manifest.json)")
    parser.add_argument("--json", action="store_true",
                        default=argparse.SUPPRESS if suppress else False,
                        help="machine-readable envelope output")


def build_parser():
    p = _Parser(prog="paint", description="Kerros — incremental layered painting for agents")
    p.add_argument("--version", action="version", version="kerros %s" % __version__)
    _add_common(p, suppress=False)
    sub = p.add_subparsers(dest="command", metavar="<command>")

    s = sub.add_parser("init", help="scaffold a new project")
    s.add_argument("dir", metavar="<dir>")
    _add_common(s, suppress=True)

    s = sub.add_parser("status", help="manifest summary + last review")
    _add_common(s, suppress=True)

    layer = sub.add_parser("layer", help="layer operations")
    _add_common(layer, suppress=True)
    layer_sub = layer.add_subparsers(dest="subcommand", metavar="<action>")

    s = layer_sub.add_parser("new")
    s.add_argument("name")
    _add_common(s, suppress=True)

    s = layer_sub.add_parser("use")
    s.add_argument("name")
    _add_common(s, suppress=True)

    s = layer_sub.add_parser("list")
    _add_common(s, suppress=True)

    s = layer_sub.add_parser("toggle")
    s.add_argument("name")
    s.add_argument("--ghost", type=float, default=None, metavar="G",
                   help="set ghost factor G and visible=true (instead of flipping visibility)")
    _add_common(s, suppress=True)

    batch = sub.add_parser("batch", help="batch file operations")
    _add_common(batch, suppress=True)
    batch_sub = batch.add_subparsers(dest="subcommand", metavar="<action>")
    s = batch_sub.add_parser("new")
    s.add_argument("slug")
    _add_common(s, suppress=True)

    s = sub.add_parser("audit", help="standalone batch audit")
    s.add_argument("file")
    _add_common(s, suppress=True)

    s = sub.add_parser("accept", help="audit + execute + checkpoint + append + review")
    s.add_argument("file")
    _add_common(s, suppress=True)

    s = sub.add_parser("undo", help="drop the last n batches")
    s.add_argument("n", nargs="?", type=int, default=1)
    _add_common(s, suppress=True)

    s = sub.add_parser("render", help="re-render the view to render.png")
    s.add_argument("--ghost-layer", action="append", default=[], metavar="NAME=G",
                   help="throwaway preview: render layer NAME at ghost G (repeatable)")
    _add_common(s, suppress=True)

    s = sub.add_parser("review", help="generate review check images")
    s.add_argument("layer", nargs="?", default=None)
    s.add_argument("--region", default=None, metavar="X,Y,W,H")
    s.add_argument("--full", action="store_true")
    _add_common(s, suppress=True)

    s = sub.add_parser("log", help="the manifest as a readable list")
    s.add_argument("n", nargs="?", type=int, default=None)
    _add_common(s, suppress=True)

    s = sub.add_parser("verify", help="full from-scratch re-render, bit-exact comparison")
    _add_common(s, suppress=True)

    s = sub.add_parser("rebuild", help="replay the log and (re)generate every "
                       "checkpoint + render.png — for fresh clones, checkpoints "
                       "are gitignored")
    _add_common(s, suppress=True)

    return p


# --------------------------------------------------------------------- helpers
def _open_session(args):
    session = Session(args.project or ".")
    session.load()
    return session


def _parse_ghost_layers(pairs, session):
    overrides = {}
    for pair in pairs or []:
        if "=" not in pair:
            raise UsageError("--ghost-layer expects NAME=G, got %r" % pair)
        name, _, value = pair.partition("=")
        name = name.strip()
        try:
            g = float(value)
        except ValueError:
            raise UsageError("--ghost-layer %r: %r is not a number" % (pair, value))
        if not 0.0 <= g <= 1.0:
            raise UsageError("--ghost-layer %r: ghost must be within 0..1" % pair)
        if session.layer(name) is None:
            raise UsageError("--ghost-layer %r: unknown layer %r" % (pair, name))
        overrides[name] = g
    return overrides


def _parse_region(text):
    parts = [p.strip() for p in text.split(",")]
    if len(parts) != 4:
        raise UsageError("--region expects X,Y,W,H, got %r" % text)
    try:
        x, y, w, h = (int(float(p)) for p in parts)
    except ValueError:
        raise UsageError("--region expects four numbers, got %r" % text)
    if w <= 0 or h <= 0:
        raise UsageError("--region width/height must be positive")
    return x, y, w, h


# Handlers return (data, warnings, errors, exit_code, human_text).
def cmd_init(args):
    target = Path(args.dir).resolve()
    Session.create(target)
    return {}, [], [], 0, "Created Kerros project at %s" % target


def cmd_status(args):
    data = _open_session(args).status()
    return data, [], [], 0, _human_status(data)


def cmd_layer(args):
    session = _open_session(args)
    action = args.subcommand
    if action == "new":
        layer = session.layer_new(args.name)
        return {}, [], [], 0, "Created layer %r (visible, ghost 1.0)" % layer["name"]
    if action == "use":
        name = session.layer_use(args.name)
        return {}, [], [], 0, "Cursor layer: %s" % name
    if action == "list":
        rows = []
        for layer in session.layers:
            rows.append({
                "name": layer["name"],
                "visible": bool(layer.get("visible", True)),
                "ghost": float(layer.get("ghost", 1.0)),
                "batches": session.layer_batch_count(layer["name"]),
            })
        lines = ["%-20s %6s %8s %7s" % ("layer", "batches", "visible", "ghost")]
        for row in rows:
            lines.append("%-20s %6d %8s %7.2f" % (
                row["name"], row["batches"], str(row["visible"]), row["ghost"]))
        return {"layers": rows}, [], [], 0, "\n".join(lines)
    if action == "toggle":
        layer = session.layer_toggle(args.name, ghost=args.ghost)
        path = session.render()
        return {}, [], [], 0, ("Layer %r: visible=%s ghost=%.2f\nRe-rendered %s"
                               % (layer["name"], layer["visible"], layer["ghost"], path))
    raise UsageError("layer needs an action: new | use | list | toggle")


def cmd_batch(args):
    session = _open_session(args)
    if args.subcommand != "new":
        raise UsageError("batch needs an action: new")
    return {}, [], [], 0, str(session.batch_new(args.slug))


def cmd_audit(args):
    path = Path(args.file)
    result = audit_file(path)
    if result.errors:
        text = "\n".join(["%s: FAILED" % path] +
                         ["  ERROR: " + e for e in result.errors] +
                         ["  WARN:  " + w for w in result.warnings])
        return {}, result.warnings, list(result.errors), 2, text
    text = "\n".join(["%s: OK" % path] + ["  WARN:  " + w for w in result.warnings])
    return {}, result.warnings, [], 0, text


def cmd_accept(args):
    session = _open_session(args)
    result = session.accept(Path(args.file))
    lines = ["Accepted %s (layer %r) -> %s" % (result.batch, result.layer,
                                               result.checkpoint)]
    if result.revisit:
        lines.append("NOTE: layer %r revisited; log order is the stacking" % result.layer)
    if result.review_images:
        lines.append("Review images:")
        lines.extend("  " + p for p in result.review_images)
    if result.notes:
        lines.append("Notes: " + result.notes)
    data = {
        "batch": result.batch,
        "checkpoint": result.checkpoint,
        "review_images": result.review_images,
        "notes": result.notes,
    }
    return data, list(result.warnings), [], 0, "\n".join(lines)


def cmd_undo(args):
    session = _open_session(args)
    info = session.undo(args.n)
    lines = ["Undid %d batch(es); log now has %d"
             % (len(info["undone"]), len(session.batches))]
    if info["restored"]:
        lines.append("Restored checkpoint: " + info["restored"])
    else:
        lines.append("Log is empty; the canvas is fresh paper")
    for moved in info["moved"]:
        lines.append("  moved -> " + moved)
    lines.append("Re-rendered %s" % (session.root / "render.png"))
    return {}, [], [], 0, "\n".join(lines)


def cmd_render(args):
    session = _open_session(args)
    overrides = _parse_ghost_layers(args.ghost_layer, session)
    path = session.render(ghost_overrides=overrides or None)
    extra = ""
    if overrides:
        extra = " (throwaway preview: %s; manifest untouched)" % ", ".join(
            "%s=%.2f" % (k, v) for k, v in overrides.items())
    return {}, [], [], 0, "Re-rendered %s%s" % (path, extra)


def cmd_review(args):
    session = _open_session(args)
    scope_count = sum(1 for v in (args.layer, args.region, args.full) if v)
    if scope_count > 1:
        raise UsageError("review takes exactly one scope: <layer>, --region or --full")
    region = _parse_region(args.region) if args.region else None
    try:
        result = review_mod.generate(session, layer=args.layer, region=region,
                                     full=bool(args.full))
    except review_mod.ReviewError as exc:
        raise ManifestError(str(exc)) from exc
    session.save()
    lines = ["Review round %d (%s)" % (result["round"], result["scope"])]
    lines.extend("  " + p for p in result["images"])
    return ({"round": result["round"], "images": result["images"]},
            [], [], 0, "\n".join(lines))


def cmd_log(args):
    session = _open_session(args)
    batches = list(session.batches)
    start = 0
    if args.n is not None:
        start = max(0, len(batches) - max(0, args.n))
    lines = []
    for i in range(start, len(batches)):
        entry = batches[i]
        flags = " reads_canvas" if entry.get("reads_canvas") else ""
        lines.append("%03d  %-24s %-12s %s%s" % (i, entry["file"], entry["layer"],
                                                 entry.get("note", ""), flags))
    if not batches:
        lines = ["(empty log — accept a batch first)"]
    return {"batches": batches}, [], [], 0, "\n".join(lines)


def cmd_verify(args):
    session = _open_session(args)
    result = session.verify()
    data = {"match": bool(result.match),
            "first_mismatch": result.first_mismatch,
            "checked": result.checked}
    if result.stored == 0:
        data["stored"] = 0
        text = ("verify: no stored checkpoints — the log replayed clean "
                "(%d batch(es)); run `paint rebuild` to generate them"
                % result.checked)
        return data, [text], [], 0, text
    data["stored"] = result.stored
    if result.match:
        text = "verify: OK — %d checkpoint(s) reproduced bit-exactly" % result.checked
        return data, [], [], 0, text
    text = ("verify: MISMATCH — first differing batch %s (%d checkpoint(s) checked)"
            % ("%03d" % result.first_mismatch if result.first_mismatch is not None
               else "?", result.checked))
    if result.missing > 0:
        text += ("\nnote: %d checkpoint(s) missing — `paint rebuild` regenerates "
                 "the full set" % result.missing)
    return data, [], [text], 2, text


def cmd_rebuild(args):
    session = _open_session(args)
    result = session.rebuild()
    text = "rebuild: OK — %d checkpoint(s) written from the log" % result.batches
    return {"batches": result.batches}, [], [], 0, text


# --------------------------------------------------------------------- human
def _human_status(data):
    lines = ["%s  (%s)" % (data["name"], data["project"]),
             "canvas %dx%d — %d accepted batch(es)" % (
                 data["canvas"]["w"], data["canvas"]["h"], data["batch_count"])]
    lines.append("layers:")
    for layer in data["layers"]:
        lines.append("  %-14s batches=%d visible=%s ghost=%.2f" % (
            layer["name"], layer["batches"], layer["visible"], layer["ghost"]))
    cursor = data["cursor"]
    lines.append("cursor: next_batch=%03d layer=%s" % (cursor["next_batch"],
                                                       cursor["layer"]))
    lines.append("review round: next=%d  last=%s" % (
        data["review_round"], data["last_review_round"]))
    for p in data["last_review_images"]:
        lines.append("  " + p)
    return "\n".join(lines)


# --------------------------------------------------------------------- output
def _emit_json(command, data, warnings, errors, ok):
    print(json.dumps({
        "ok": bool(ok),
        "command": command,
        "data": data if data is not None else {},
        "warnings": list(warnings or []),
        "errors": list(errors or []),
    }, indent=None, default=str))


def _command_name(args):
    name = getattr(args, "command", None)
    sub = getattr(args, "subcommand", None)
    if name and sub:
        return "%s %s" % (name, sub)
    return name


_HANDLERS = {
    "init": cmd_init,
    "status": cmd_status,
    "layer": cmd_layer,
    "batch": cmd_batch,
    "audit": cmd_audit,
    "accept": cmd_accept,
    "undo": cmd_undo,
    "render": cmd_render,
    "review": cmd_review,
    "log": cmd_log,
    "verify": cmd_verify,
    "rebuild": cmd_rebuild,
}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    json_requested = "--json" in argv
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except UsageError as exc:
        if json_requested:
            _emit_json(None, {}, [], [str(exc)], False)
        else:
            print("paint: usage error: %s" % exc, file=sys.stderr)
        return 1
    except SystemExit as exc:  # --help / --version
        return int(exc.code or 0)

    args.command = getattr(args, "command", None)
    args.subcommand = getattr(args, "subcommand", None)
    if not args.command:
        if json_requested:
            _emit_json(None, {}, [], ["no command given"], False)
        else:
            parser.print_help()
        return 1

    json_mode = bool(getattr(args, "json", False))
    command = _command_name(args)

    handler = _HANDLERS.get(args.command)
    if handler is None:
        if json_mode:
            _emit_json(command, {}, [], ["unknown command %r" % args.command], False)
        else:
            print("paint: usage error: unknown command %r" % args.command, file=sys.stderr)
        return 1

    try:
        if json_mode:
            # keep stdout clean for the envelope: batch prints go to stderr
            with contextlib.redirect_stdout(sys.stderr):
                data, warnings, errors, code, text = handler(args)
        else:
            data, warnings, errors, code, text = handler(args)
    except UsageError as exc:
        if json_mode:
            _emit_json(command, {}, [], [str(exc)], False)
        else:
            print("paint: usage error: %s" % exc, file=sys.stderr)
        return 1
    except (AuditError, BatchError) as exc:
        if json_mode:
            _emit_json(command, {}, [], str(exc).splitlines(), False)
        else:
            print("paint: error: %s" % exc, file=sys.stderr)
        return 2
    except ManifestError as exc:
        if json_mode:
            _emit_json(command, {}, [], str(exc).splitlines(), False)
        else:
            print("paint: error: %s" % exc, file=sys.stderr)
        return 3
    except KerrosError as exc:
        if json_mode:
            _emit_json(command, {}, [], str(exc).splitlines(), False)
        else:
            print("paint: error: %s" % exc, file=sys.stderr)
        return 3
    except OSError as exc:
        if json_mode:
            _emit_json(command, {}, [], [str(exc)], False)
        else:
            print("paint: error: %s" % exc, file=sys.stderr)
        return 3
    except Exception as exc:  # noqa: BLE001 - last-resort readable failure
        if json_mode:
            _emit_json(command, {}, [], ["%s: %s" % (type(exc).__name__, exc)], False)
        else:
            print("paint: unexpected error: %s: %s" % (type(exc).__name__, exc),
                  file=sys.stderr)
            if os.environ.get("KERROS_DEBUG"):
                traceback.print_exc()
        return 3

    if json_mode:
        _emit_json(command, data, warnings, errors, code == 0)
    else:
        if text:
            print(text)
        for warning in warnings or []:
            print("paint: warning: %s" % warning, file=sys.stderr)
    return code


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
