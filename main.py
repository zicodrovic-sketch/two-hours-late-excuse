#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun bounty entry.

Writes one flustered text message to /output/entry.txt: an employee
explaining to their boss why they woke up two hours late. The excuse
leans on a specific household indignity (a phone in a cereal bowl)
and ends on the twist — the helpful roommate moved out in March.
"""

import os
import sys

LINE = (
    "Boss, I'm two hours late; my roommate put my phone in a cereal bowl. "
    "I thanked him, then remembered he moved out in March."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the entry against the bounty gate and its comedy beats."""
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")
    if len(line.split()) >= 25:
        raise ValueError(f"entry must be under 25 words, got {len(line.split())}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain links")
    line.encode("utf-8")  # gate requires UTF-8; fail loudly if not encodable
    # Comedy beats in order: address the boss, state the lateness, land the
    # household indignity, and save the twist for the final clause.
    beats = ("Boss,", "two hours late", "cereal bowl", "moved out in March")
    positions = []
    for beat in beats:
        pos = line.find(beat)
        if pos < 0:
            raise ValueError(f"missing comedy beat: {beat!r}")
        positions.append(pos)
    if positions != sorted(positions):
        raise ValueError("comedy beats out of order; the twist must land last")


def main() -> int:
    validate(LINE)
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        print(f"wrote {OUTPUT_PATH}: {len(LINE)} chars, {len(LINE.split())} words")
    except OSError as exc:
        # Local fallback for machines where /output is not writable.
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        print(f"{OUTPUT_PATH} not writable ({exc}); wrote {fallback} instead")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
