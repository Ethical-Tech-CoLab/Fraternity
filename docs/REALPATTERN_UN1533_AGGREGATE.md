# Real spelling patterns from the UN 1533 sanctions list: aggregates only (7 Dec 2026)

Week 5 item "real-pattern variants" (`TIMETABLE.md`). The raw list is public (UN consolidated sanctions list, generated 6 Dec 2026). Following `DATA_RULES.md` DR-1, only aggregate counts are kept here; no name, alias or person is written in this repository. The raw file was deleted after the count (same session).

## Method
- Each person's primary name and aliases were compared with each other.
- Pairs one letter apart (edit distance 1) were counted by the letter change. Pairs of two or more letters were not counted for letter patterns.
- Counts: 332 alias pairs at distance 1; 331 at distance 2.

## Counts (distance-1 pairs)
Letter swaps with the same length, top ones: a↔e 29; o↔u 24; e↔i 15; a↔o 13; a↔i 10; i↔y 5; k↔q 4; a↔u 4; b↔p 3; c↔k 3; h↔x 3.
Single-letter insertions or deletions, top ones: h 27; a 15; e 15; s 12; i 9; o 8; l 6; y 6; u 6; m 6.

Corridor-relevant consonant pairs (distance 1): l↔r 0; g↔k 0; b↔v 0; s↔z 1; c↔k 3; t↔d 1; m↔n 0; p↔b 0.

## Reading
- Most spelling changes in this list are vowel swaps (a/e, o/u, e/i) and an inserted or dropped h. These come from transliteration across Arabic, Russian and Latin scripts, not from Great Lakes names.
- The l↔r and g↔k swaps, which matter most for the corridor, are rare at distance 1. The earlier example (KAKOLELE / KAKORERE) differs by two letters, so it is a distance-2 case, not counted here.
- The list is about sanctioned persons, not about the corridor. It supports the general rule (one letter more or less, a changed vowel) but does not give corridor-specific patterns.

## Use in the project
- The spelling-tolerant blocking (`fuzzy.py`, up to 2 letters) already covers these patterns.
- No new edges come from this list. Corridor patterns must come from corridor sources (profiles, dictionaries) as before.
