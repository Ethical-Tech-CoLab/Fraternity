# Province table for the look-alike rule: status (7 Dec 2026)

The rule for look-alike pairs needs the distance between two provinces. The decision is deferred; this is the structure being built.

## What exists
- `namebridge/data/places/province_centres.json`: the administrative centre of each current province, with coordinates, taken from the UK PCGN toponymic factfiles (official gazetteers):
  - DR Congo: 25 entries, including Kinshasa (listed as a city in the source).
  - Burundi: 5 provinces (the 2025 reform; the older 18 provinces are not listed).
- `namebridge/src/namebridge/regions.py`: distance in kilometres between two provinces of the same country. It returns nothing when a province is unknown; it never guesses.
- `namebridge/tests/test_regions.py`: checks on known distances.

## What is missing
- **Tshuapa (DR Congo):** a province in the official list, not captured in the factfile reading. Not added; to be read from the factfile.
- **Rwanda:** the four current provinces (north, south, east, west) are not yet added with centre coordinates.
- **The older Burundi provinces** (18): needed for records written before 2025. The places file links old to new names; the mapping is not yet used by the distance function.
- **The threshold** (what counts as "far"): not set. It is a parameter for the rule, to be decided with the professor.
- **Error flags** on records (place from another period; nationality changed): not yet used by the rule.

## Sources
- UK PCGN, Toponymic Factfile, Congo (Democratic Republic), 2023: centre coordinates.
- UK PCGN, Toponymic Factfile, Burundi, 2025: centre coordinates.
