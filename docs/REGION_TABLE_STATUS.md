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
- **The older Burundi provinces** (18, before 2025). Checked 7 Dec 2026:
  - **Confirmed:** the 18 names and their chefs-lieux (CIA World Factbook archive, editions 2014-2024; Statoids; French Wikipedia table, a pointer only). The mapping from each old province to the 2025 province is in namebridge/data/places/places-2026.1.json (sources bi-breaking, bi-cia, bi-law-2023; 2025 merges, with partial flags where a province was split).
  - **Missing:** coordinates for the 18 old centres. The PCGN 2025 factfile lists only the five new provinces. No official source with these coordinates was found in one search. Options: the OCHA COD-AB 2017 dataset (version 01, 18 provinces), if its attribute table has centres; or use the new province for each old one, which loses precision where the merge was partial.
  - **Decision for now:** a record from before 2025 is mapped to its 2025 province through the existing mapping, and flagged as coarse. No coordinates are invented.
- **The threshold** (what counts as "far"): not set. It is a parameter for the rule, to be decided with the professor.
- **Error flags** on records (place from another period; nationality changed): not yet used by the rule.

## Sources
- UK PCGN, Toponymic Factfile, Congo (Democratic Republic), 2023: centre coordinates.
- UK PCGN, Toponymic Factfile, Burundi, 2025: centre coordinates.
