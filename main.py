#!/usr/bin/env python3
"""One Line, One Whole Story.

Writes a single-line tiny story — someone in it, something changing,
and an ending that lands — to /output/entry.txt.
Standard library only; deterministic: same bytes on every run.
"""

import os

STORY = (
    "He carried his mother's suitcase to the station every Sunday, "
    "and the Sunday she didn't come, he finally opened it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
