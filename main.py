#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices.

The line lives in entry.txt beside this program. We read it, fold it to a
single line, check it against the gate (1-199 UTF-8 characters, not blank),
and write it to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output.
No trailing newline, stdlib only, same bytes on every run.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def review() -> str:
    """The cat's verdict, as one line of plain text."""
    with open(SOURCE, encoding="utf-8") as handle:
        return " ".join(handle.read().split())


def main() -> int:
    text = review()
    if not 1 <= len(text) <= 199:
        print("gate: %d characters" % len(text), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
