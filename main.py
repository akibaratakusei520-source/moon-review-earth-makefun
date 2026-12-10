#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun entry.

Writes one line, the Moon's review of Earth after four billion years
of watching it, to /output/entry.txt (1-140 characters, one line).
"""

import os
import sys

LINE = (
    "I pulled your tides for four billion years, watched your lights "
    "flicker on, and now one of you stares back \u2014 five stars, would "
    "orbit again."
)

# Why this line: it names three things only the Moon would notice — the
# tides it pulls, Earth's lights blinking on, and the one species that
# started staring back — then lands the review-format joke ("five stars,
# would orbit again") instead of generic space poetry.

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > 140:
        print(f"error: line is {len(line)} chars, over the 140 limit",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
