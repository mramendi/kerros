#!/usr/bin/env python3
"""Fork a kerros project at any point in its history (file-level copy).

A kerros project is its log, so a fork is just a copy of the project
truncated to batch N. No VCS machinery: the copy IS the fork, FORK.md
records the lineage, and forks never merge (paint stacking is not
commutative — a fork farm produces studies and a verdict, not merges).

Usage:
    python3 tools/fork.py SRC DST [--up-to N] [--why "reason"] [--slim]

    SRC       existing project dir (contains manifest.json)
    DST       new project dir (must not exist)
    --up-to   keep batches 000..N: a bare number (3), zero-padded (003),
              or a batch filename (003_coat_done.py). Default: the tip.
    --why     one-line reason, written into FORK.md
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


def resolve_paint() -> str:
    env = os.environ.get("KERROS_PAINT")
    if env:
        return env
    repo = Path(__file__).resolve().parent.parent
    cand = repo / ".venv" / "bin" / "paint"
    if cand.is_file():
        return str(cand)
    found = shutil.which("paint")
    if found:
        return found
    sys.exit("fork: cannot find `paint` (set KERROS_PAINT or activate the venv)")


def main() -> None:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--up-to", default=None, dest="up_to")
    ap.add_argument("--why", default="")
    a = ap.parse_args()

    src, dst = Path(a.src), Path(a.dst)
    if not (src / "manifest.json").is_file():
        sys.exit(f"fork: {src} is not a kerros project (no manifest.json)")
    if dst.exists():
        sys.exit(f"fork: {dst} already exists")

    n = len(json.loads((src / "manifest.json").read_text()).get("batches", []))
    keep = n
    if a.up_to is not None:
        m = re.match(r"^(\d{1,3})", a.up_to)
        if not m:
            sys.exit("fork: --up-to must look like 3, 003 or 003_name.py")
        keep = int(m.group(1)) + 1
        if not 0 <= keep <= n:
            sys.exit(f"fork: --up-to {a.up_to} out of range (log has {n} batches, 000..{n - 1:03d})")
    drop = n - keep

    shutil.copytree(src, dst)

    # Truncate (undo restores from the copied checkpoints).
    if drop:
        r = subprocess.run(
            [resolve_paint(), "undo", str(drop), "--project", str(dst)],
            capture_output=True, text=True,
        )
        if r.returncode != 0:
            sys.exit("fork: paint undo failed:\n" + (r.stdout + r.stderr).strip())
        print((r.stdout + r.stderr).strip())

    # The parent's review/ and stages/ describe the PARENT's log; the child
    # starts fresh (its own review images begin at its first accept). The
    # archived session records (*_session/) ride along as provenance.
    shutil.rmtree(dst / "review", ignore_errors=True)
    shutil.rmtree(dst / "stages", ignore_errors=True)

    # Re-point the manifest's metadata name at the new directory.
    mp = dst / "manifest.json"
    m2 = json.loads(mp.read_text())
    m2["name"] = dst.name
    mp.write_text(json.dumps(m2, indent=2) + "\n")

    kept_file = None
    if keep:
        kept_file = json.loads(mp.read_text())["batches"][keep - 1]["file"]
    fork_md = dst / "FORK.md"
    fork_md.write_text(
        "# Fork lineage\n\n"
        f"from: {src.name}\n"
        f"up-to: {kept_file or '(empty - fresh paper)'}\n"
        f"why: {a.why or '(fill in: what decision this fork explores)'}\n"
        "verdict: (fill in after judging; a fork without a verdict is an open loop)\n"
        "\n"
        "Forks diverge, never merge. Review images copied from the parent\n"
        "document the PARENT's session (their round numbers are the\n"
        "parent's), not this fork's history.\n"
    )

    print(f"forked {src} -> {dst} (kept {keep}/{n} batches)")
    if drop:
        print(f"  dropped {drop} batch(es); they live in {dst}/batches/_undone/")
    print(f"  lineage: {fork_md} - fill in 'why' (if empty) and later 'verdict'")


if __name__ == "__main__":
    main()
