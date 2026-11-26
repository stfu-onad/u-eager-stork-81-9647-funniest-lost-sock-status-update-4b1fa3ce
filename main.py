#!/usr/bin/env python3
"""Funniest Lost Sock Status Update entry.

Writes one status update in the voice of a lost sock to
/output/entry.txt. The gate requires UTF-8 text of 1 to 120
characters, a single line. Angle: day 47 behind the dryer — the lint is friendly, the
darkness total, and the sock has officially joined the single
life. "Single life" is the sock's own pun, not a laundry cliche.
"""

import os

UPDATE = (
    "Day 47 behind the dryer. The lint is friendly, the darkness "
    "is total, and I have officially joined the single life."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(UPDATE) <= 120:
        raise ValueError(f"update is {len(UPDATE)} chars, must be 1-120")
    if UPDATE != UPDATE.strip() or "\n" in UPDATE:
        raise ValueError("update must be a single line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(UPDATE)


if __name__ == "__main__":
    main()
