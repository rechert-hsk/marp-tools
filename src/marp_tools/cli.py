#!/usr/bin/env python3
"""CLI entry-point for marp-tools."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from marp_tools.core import (
    add_slides,
    get_slide,
    number_slides,
    remove_slide,
    slide_count,
    update_numbering,
)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def cmd_number(args: argparse.Namespace) -> None:
    text = _read(args.file)
    result = number_slides(text)
    _write(args.file, result)
    count = slide_count(result)
    print(f"Numbered {count} slides in {args.file}")


def cmd_update(args: argparse.Namespace) -> None:
    text = _read(args.file)
    result = update_numbering(text)
    _write(args.file, result)
    count = slide_count(result)
    print(f"Updated numbering for {count} slides in {args.file}")


def cmd_get(args: argparse.Namespace) -> None:
    text = _read(args.file)
    try:
        content = get_slide(text, args.slide)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    print(content)


def cmd_remove(args: argparse.Namespace) -> None:
    text = _read(args.file)
    try:
        result = remove_slide(text, args.slide)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    _write(args.file, result)
    count = slide_count(result)
    print(f"Removed slide {args.slide}. {count} slides remaining in {args.file}")


def cmd_add(args: argparse.Namespace) -> None:
    text = _read(args.file)
    new_content = args.content
    if args.content_file:
        new_content = Path(args.content_file).read_text(encoding="utf-8")
    if not new_content:
        print("Error: provide --content or --content-file", file=sys.stderr)
        sys.exit(1)
    try:
        result = add_slides(text, args.after, new_content)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    _write(args.file, result)
    count = slide_count(result)
    print(f"Added slide(s) after slide {args.after}. {count} slides total in {args.file}")


def cmd_count(args: argparse.Namespace) -> None:
    text = _read(args.file)
    print(slide_count(text))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="marp-tools",
        description="Manage large Marp slide decks from the command line.",
    )
    parser.add_argument("file", type=Path, help="Marp markdown file")

    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("number", help="Add <!-- slide N --> comments to all slides")
    sub.add_parser("update", help="Fix / re-number existing slide comments")

    p_get = sub.add_parser("get", help="Print content of a single slide")
    p_get.add_argument("slide", type=int, help="Slide number (1-based)")

    p_rm = sub.add_parser("remove", help="Remove a slide and renumber")
    p_rm.add_argument("slide", type=int, help="Slide number to remove")

    p_add = sub.add_parser("add", help="Add slide(s) after a given position")
    p_add.add_argument("after", type=int, help="Insert after this slide number (0 = beginning)")
    p_add.add_argument("--content", type=str, default=None, help="Markdown content for new slide(s)")
    p_add.add_argument("--content-file", type=str, default=None, help="File with markdown content")

    sub.add_parser("count", help="Print total number of slides")

    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)

    dispatch = {
        "number": cmd_number,
        "update": cmd_update,
        "get": cmd_get,
        "remove": cmd_remove,
        "add": cmd_add,
        "count": cmd_count,
    }
    dispatch[args.command](args)


if __name__ == "__main__":
    main()
