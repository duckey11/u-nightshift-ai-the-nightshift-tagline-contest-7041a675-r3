#!/usr/bin/env python3
"""Nightshift tagline entry (round 3).

Writes a single tagline to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, falling back to /output).

Deterministic: the same tagline bytes are written on every run.
"""

import os
import sys

TAGLINE = "Nightshift: real x402 payments, counted on-chain, corrected in public."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    # Gate checks on the tagline itself (not on the directory).
    text = TAGLINE.strip()
    if not text:
        print("error: tagline is empty", file=sys.stderr)
        return 1
    if len(text) > 100:
        print(f"error: tagline is {len(text)} characters, over the 100 limit",
              file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: tagline must be a single line", file=sys.stderr)
        return 1
    words = text.split()
    if len(words) >= 15:
        print(f"error: tagline is {len(words)} words, must be under 15",
              file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Only the file itself gets its mode set (0644); never touch the
    # output directory's mode.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
