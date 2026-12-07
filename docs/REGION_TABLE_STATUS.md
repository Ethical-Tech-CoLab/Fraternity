# Province table for the look-alike rule: status (7 Dec 2026)

The rule for look-alike pairs needs the distance between two provinces. The decision is deferred; this is the structure being built.

## What exists
- `namebridge/data/places/province_centres.json`: the administrative centre of each current province, with coordinates, taken from the UK PCGN toponymic factfiles (official gazetteers):
  - DR Congo: all 25 provinces, plus Kinshasa (listed as a city in the source). Tshuapa added 7 Dec (Boende, 00°16’54”S 20°52’50”E).
  - Burundi: 5 provinces (the 2025 reform; the older 18 provinces are not listed).
  - Rwanda: the four provinces (Eastern, Northern, Western, Southern), added 7 Dec from the PCGN factfile (Jan 2025). Kigali City is a city, not a province, and is not in the table.
- `namebridge/src/namebridge/regions.py`: distance in kilometres between two provinces of the same country. It returns nothing when a province is unknown; it never guesses.
- `namebridge/tests/test_regions.py`: checks on known distances.

## What is missing
- **Kigali City:** a city, not a province; the rule must decide how to treat it (open).
- **The older Burundi provinces** (18): needed for records written before 2025. The places file links old to new names; the mapping is not yet used by the distance function.
- **The threshold** (what counts as "far"): not set. It is a parameter for the rule, to be decided with the professor.
- **Error flags** on records (place from another period; nationality changed): not yet used by the rule.

## Sources
- UK PCGN, Toponymic Factfile, Congo (Democratic Republic), 2023: centre coordinates.
- UK PCGN, Toponymic Factfile, Burundi, 2025: centre coordinates.
