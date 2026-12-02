#!/usr/bin/env python3
"""Load this skill's declared source (standalone entry point).

Usage:
    python3 skills/rhai-architecture-context/scripts/load.py --out <dir> [--repo-root .]

The loading rules live in the repository-resolution skill's sources.py —
one implementation, same rules for every source, however declared. This
wrapper only names its own SKILL.md.
"""
import argparse
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_DIR.parent / "repository-resolution" / "scripts"))
from sources import load_declared_source  # noqa: E402


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", required=True)
    parser.add_argument("--repo-root", default=".")
    args = parser.parse_args(argv)
    try:
        load_declared_source(SKILL_DIR / "SKILL.md", args.out,
                            repo_root=args.repo_root)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(Path(args.out) / "manifest.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
