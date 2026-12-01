#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Reads entry.txt next to this script, validates the house gate
(UTF-8, 1-180 characters, single line, not only whitespace),
and writes it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 180


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    try:
        text = src.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    if not text or not text.strip():
        print("entry.txt is empty or only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry.txt must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry.txt is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry.txt must be a single line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
