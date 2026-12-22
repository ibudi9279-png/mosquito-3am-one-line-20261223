#!/usr/bin/env python3
"""Write the mosquito's one line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Candidate selection: about ten lines were drafted (router/knuckle slap shift,
slipper/little toe resignation, curtain/eyelid replay, charger/thumb alarm
snooze, smartwatch logging a wrist bite as exercise, and others recorded in
build-log.md). Stock premises (ankle buffet, only restaurant open, five-star
review) were discarded first. The winner makes the mosquito manage the
reader: it runs an office on the laundry chair, bites the earlobe at a
precise 3:07, and books the reader's own hand for 3:08 -- and the
consequence has already happened, because the hand showed up. That gives
all three required specifics (clock time, place in the room, bite spot) in
one paradox with a short closing beat, instead of a complaint or a threat.
"""

import os
import sys

LINE = (
    "3:07 a.m., laundry-chair office: I bit your earlobe, "
    "booked your hand for 3:08, and it showed up."
)


def validate(line: str) -> None:
    """Exit 1 unless the line satisfies the gate and the brief's three names."""
    if not line.strip() or "\n" in line or "\r" in line:
        sys.exit(1)
    if not 1 <= len(line) <= 100:
        sys.exit(1)
    # The 3:08 booking and its already-happened consequence are the joke's
    # turn, so the guard protects them as strictly as the three brief names.
    for required in ("3:07 a.m.", "laundry-chair", "earlobe", "3:08", "showed up"):
        if required not in line:
            sys.exit(1)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
