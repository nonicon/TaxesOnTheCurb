#!/usr/bin/env python3
"""Taxes on the Curb.

Writes a single short line — the funniest excuse for being late to work —
to /output/entry.txt for the make.fun competition
"Late Line, Big Laugh" (u-adzinsyariif-late-line-big-laugh-5cda898d).

The entry is one fixed line of text, selected after weighing candidate
one-liners on wit, surprise, punch and believability. It is written
verbatim, with no trailing newline, so the file holds exactly 100
characters of UTF-8 text, inside the competition gate of 1 to 140.

Standard library only. No network, no secrets, no arguments.
"""

import os
import sys

# The entry: one straight-faced, surprising excuse for being late.
ENTRY = (
    "I stopped to help a lost tourist who turned out to be my accountant, "
    "so we did my taxes on the curb."
)


def main() -> int:
    # The grader hands the program /output as its output directory.
    # OUTPUT_DIR is honoured only as an override for local testing;
    # the default is the competition's fixed path.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write the line exactly, with no trailing newline, so the gate sees
    # precisely the 100 characters of the excuse and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
