# Onomaverse name-equivalence sample: a spot check (7 Dec 2026)

The publisher's 50-row sample of the name-equivalence graph (`name-equivalence.sample.csv`, v2026.10). It contains 26 rows marked `variant` and 24 marked `similar`. The sample is mostly Hebrew and Arabic names; none of it is from the corridor (Burundi, Rwanda, DR Congo).

## What the spot check found
- **Clearly wrong:** the Hebrew name אחמד (Ahmed) is linked as a `variant` of عماد (Emad). Emad means "pillar" or "support" in Arabic and is not a spelling of Ahmed (Nameberry; Noble Names; Momcozy).
- **Doubtful, cross-origin:** Uri (אורי) linked as a `variant` of Yuri. Yuri is usually a Russian form of George; Uri is a Hebrew name. Elias, Elijah and Ali are linked to Eli (אלי) as variants, but they come from different languages and traditions. Each of these needs a source before it counts.
- **Reasonable:** Abraham / Ibrahim, Esther / Ester, Amir / Amir, Abi / Avi.

## What it means
- A row labelled `variant` is not enough evidence on its own, and a spot check of 50 rows already shows a clear error.
- The graph should not enter ours as edges. Any row we want must be checked against a primary source, one by one, and enter as a `proposed` edge with its own source.
- This confirms the earlier verdict in `SOURCE_REVIEW_ONOMAVERSE_WIKIDATA.md`: use only the aggregate frequencies and transliterations from Onomaverse.
