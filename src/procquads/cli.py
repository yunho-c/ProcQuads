from __future__ import annotations

import argparse
from typing import Iterable, Optional

from . import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="procquads", description="ProcQuads — command-line interface"
    )
    parser.add_argument(
        "--version",
        action="version",
        version=__version__,
        help="Show package version and exit",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="Increase verbosity (repeatable)",
    )

    subparsers = parser.add_subparsers(dest="command")

    hello = subparsers.add_parser("hello", help="Print a friendly message")
    hello.add_argument("name", nargs="?", default="world", help="Name to greet")

    return parser


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.command == "hello":
        print(f"Hello, {args.name}!")
        return 0

    # Default action is to show help
    parser.print_help()
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

