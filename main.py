#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one funny line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt. The line is fixed: the joke is the
program's whole output, so it is deterministic and gate-valid
(1-200 UTF-8 chars, not only whitespace).
"""

import os

LINE = (
    # The joke: a GPS unit, calm and certain, reroutes the driver
    # straight into a lake — and has already cleared it with the lake.
    # No "recalculating" cliché: the laugh is the machine's cheerful
    # confidence colliding with being completely lost.
    "In 300 metres, turn left into the lake. "
    "I have checked the lake. The lake is fine with this."
)


def main() -> None:
    # Gate guard: the entry must be 1-200 UTF-8 chars, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
