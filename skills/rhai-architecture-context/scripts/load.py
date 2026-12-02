#!/usr/bin/env python3
"""Load this skill's declared source (standalone entry point).

Usage:
    python3 skills/rhai-architecture-context/scripts/load.py --out <dir> [--repo-root .]

The loading rules live in the repository-resolution skill's sources.py —
one implementation, same rules for every source, however declared.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]
                       / "repository-resolution" / "scripts"))
from sources import load_skill  # noqa: E402


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", required=True)
    parser.add_argument("--repo-root", default=".")
    args = parser.parse_args(argv)
    try:
        load_skill("rhai-architecture-context", args.out,
                   repo_root=args.repo_root)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(Path(args.out) / "manifest.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
