"""Command line interface for envdiff."""

from __future__ import annotations

import argparse
import sys

from .core import compare, load_env


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="envdiff",
        description="Compare a reference env file (e.g. .env.example) with a target (e.g. .env).",
    )
    p.add_argument("reference", help="reference file, e.g. .env.example")
    p.add_argument("target", nargs="?", default=".env", help="file to check (default: .env)")
    p.add_argument("--allow-extra", action="store_true", help="do not fail on keys missing from the reference")
    p.add_argument("--allow-empty", action="store_true", help="do not fail on blank values")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        reference = load_env(args.reference)
        target = load_env(args.target)
    except FileNotFoundError as exc:
        print(f"envdiff: file not found: {exc.filename}", file=sys.stderr)
        return 2

    diff = compare(reference, target)
    failed = bool(diff.missing)
    if diff.missing:
        print("Missing in target:")
        for k in diff.missing:
            print(f"  - {k}")
    if diff.extra:
        print("Not in reference:")
        for k in diff.extra:
            print(f"  + {k}")
        failed = failed or not args.allow_extra
    if diff.empty:
        print("Blank values in target:")
        for k in diff.empty:
            print(f"  ~ {k}")
        failed = failed or not args.allow_empty
    if not (diff.missing or diff.extra or diff.empty):
        print("OK: files match.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
