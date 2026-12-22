# Build log — mosquito 3 a.m. one line (23 Dec 2026)

Gate (kit competition.yaml): `/output/entry.txt` UTF-8, 1–100 characters,
not only whitespace. Brief: spoken by the mosquito, must name the time, the
place in the room, and where on the body it bit; no explanation, no second
line. Target applied: 80–100 bytes (parent target 80–125 capped by gate).

## Candidates drafted (~13, stock ones discarded first)

- Ankle buffet / only restaurant open / five-star review — discarded as the
  first ideas thousands of entries would use.
- 3:12 atop the warm router, knuckle bite, clocked in for the slap shift.
- 3:04 inside the left slipper, little toe; foot already resigned.
- 3:09 behind the blackout curtain, eyelid; sold partner the replay.
- 3:17 on the charging cable, wrist; smartwatch logged it as exercise.
- 3:06 under the fitted-sheet corner, calf promoted to alarm clock.
- 3:11 beside the water glass, lip; breakfast already served.
- 3:14 from the ceiling-fan chain, forehead; pillow took the blame.
- 3:03 behind the phone charger, thumb; snoozed the 6 a.m. alarm.
- 3:07 laundry-chair office, earlobe; booked your hand for 3:08 — it showed up.

## Choice

The laundry-chair line: the mosquito character acts and manages the reader
(it keeps an office and books the reader's own hand like an appointment),
the consequence has already happened ("it showed up" — the slap landed),
and all three required specifics are concrete (3:07 a.m., laundry-chair
office, earlobe) plus a second exact time for the booking. 97 bytes,
one line, short closing beat, no explanation clause.

## Tests

- Two runs to separate temp dirs, byte-identical, gate length passes.
- Negative test: guard rejects over-length / multi-line / missing-detail
  variants (see session).
