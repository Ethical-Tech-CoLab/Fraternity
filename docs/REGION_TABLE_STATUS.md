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
  - **Coordinates (added 7 Dec):** 18 polygon centroids from the OCHA COD-AB Burundi admin 1 file (2016 release, HDX). These are geometric centres of the 2016 polygons, not administrative centres, so they are tagged `basis: centroid`. They are close enough for a distance threshold of tens of kilometres, but not exact.
  - **Period:** each entry has a period (`current` or `pre2025`). Distances are computed only within one period, so Gitega before and after 2025 are different records.
  - **Still open:** Kigali City is not in the table; the 2016 file is the only source for the old provinces, so it cannot be checked against a second official source yet.
- **The threshold** (what counts as "far"): not set. It is a parameter for the rule, to be decided with the professor.
- **Error flags** on records (place from another period; nationality changed): not yet used by the rule.

## Sources
- UK PCGN, Toponymic Factfile, Congo (Democratic Republic), 2023: centre coordinates.
- UK PCGN, Toponymic Factfile, Burundi, 2025: centre coordinates.


## Confidence (decided by the user, 7 Dec 2026)
- Every province distance is **low confidence** by default, whatever the centre basis. The code returns `confidence: low` and lists the sources and the basis.
- The level is raised only by a reviewed, documented piece of evidence from the list in `regions.py` (UPGRADES): a second official source for the same centre; a check against records of the same family or place; or a reviewer decision recorded in `data/reviews/` with the evidence.
- Nothing in the code raises the level by itself. A raised level is a decision recorded by a person, and each raise is logged with its evidence.
- Levels are kept as separate states (low, raised); they are not turned into a single percentage, because no percentage can be justified yet.
