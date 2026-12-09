#!/usr/bin/env python3
"""One Line, One Whole Story.

Writes a single-line tiny story — someone in it, something changing,
and an ending that lands — to /output/entry.txt.
Standard library only; deterministic: same bytes on every run.
"""

import os

SETUP = "He carried his mother's suitcase to the station every Sunday,"
TURN = "and the Sunday she didn't come,"
LANDING = "he finally opened it."
# One line, three beats: the ritual, the break, the reveal.
STORY = " ".join([SETUP, TURN, LANDING])


def main() -> None:
    # The sealed gate: 1-240 chars, UTF-8, not only whitespace, one line.
    assert 1 <= len(STORY) <= 240 and "\n" not in STORY and STORY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
