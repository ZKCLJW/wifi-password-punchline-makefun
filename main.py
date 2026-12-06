#!/usr/bin/env python3
"""The Wi-Fi Password Is a Punchline.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when unset), then self-validates the gate:
UTF-8 text of 1-120 characters, not only whitespace, single line.
Standard library only; no network; deterministic.

The line is the password itself: a host who set
"ConnectionFailedEmotionally" is telling every guest, with a straight
face, that the network gave up on feelings before they did.
"""

import os
import sys

LINE = "ConnectionFailedEmotionally"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Self-validate the gate: read it back and check the constraints,
    # so a bad line fails loudly here instead of at grading time.
    with open(path, encoding="utf-8") as f:
        text = f.read()
    n = len(text)
    if not (1 <= n <= 120):
        print(f"FAIL: entry is {n} characters, must be 1-120", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text.rstrip("\n") or "\n" in text:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
