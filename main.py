#!/usr/bin/env python3
"""The Funniest Gym Excuse — writes one line to /output/entry.txt.

The line is a one-line excuse for skipping the gym today: a recognisable
reason (a sore knee) plus one vivid, specific detail (it clicks in Morse
code) with the payoff landing on the last words ("listening to my body").
Deterministic: every run writes exactly the same line.
"""

import os
import sys

LINE = (
    "My left knee started clicking in Morse code this morning, "
    "and I swear it spelled out 'stay home' \u2014 so I'm listening to my body."
)


def main() -> int:
    # Gate guard: the sealed scorer only accepts 1-200 characters of
    # non-whitespace text, so refuse to write an invalid line.
    if not 1 <= len(LINE.strip()) <= 200:
        raise SystemExit(
            f"entry line is {len(LINE.strip())} characters, must be 1-200"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
