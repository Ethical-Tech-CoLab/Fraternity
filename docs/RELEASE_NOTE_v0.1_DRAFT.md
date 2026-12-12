# NameBridge v0.1 — release note (12 Dec 2026)

Released as tag `v0.1` on 12 Dec 2026, approved by the user. Synthetic data only; not for use on real cases (SCOPE.md §4).

## What is in v0.1
- **Name graph** (`data/graph/`): 1,833 nodes and 1,655 edges. Validated by the graph validator (`namebridge.schema.name_graph`): valid.
- **Language packs** (`data/packs/`): Kinyarwanda, Kirundi, Congolese Swahili and Lingala. Each rule has a source; the strict IPA check passes for new entries, with 33 older entries listed as known problems for the pack authors.
- **Benchmark generator and frozen benchmark**: seed 20261124 (`data/benchmark/FREEZE.json`). Rebuilding from the same commit gives identical file hashes. Nine realism checks pass.
- **Matching code**: name-only baseline, sound comparison, probabilistic name-and-sex score (`score.py`), access controls with an audit log, decision corrections, and a read-only pair view.
- **Tests**: 300, all passing (12 Dec 2026).

## What the graph counts mean (required by CONCEPT-IDEA §10)
- **Name-relationship edges: 503.** Of these, 446 are `historical_cognate_of`, 42 `contains_morpheme`, 12 `not_equivalent_to`, 3 `orthographic_variant_of`.
- Confidence: 286 at 0.4 (low), 163 at 0.6, 43 at 0.7, 11 at 0.8.
- **Reviewed by a person: 74 of 503.** The investigator reviewed the 74-edge sample (DATA_RULES DR-1.5) on 7 Dec 2026: 67 `reviewed`, 7 `deprecated` (`data/reviews/reviews.jsonl`). The other 429 remain `proposed` and are released as such, with the count stated.
- Place edges (1,152: located in, merged into, split, renamed, continues as) are not counted as name relationships (G9).
- The §10 target was 2,000–10,000 sourced name relationships. The semester projection was 800–1,000 (G9, closed 16 Nov). **503 is below that projection.**

## Limits to state
- Benchmark results are on synthetic data. Sound results are partly circular (see the evaluation draft).
- On the 1,000 dev queries (evaluation report §4): name-only (Jaro-Winkler) recall@20 0.747; name-and-sex score 0.751; CPIMS-style Double Metaphone 0.804. Sound does not change recall@20. Target for retrieval is 0.95; no method meets it.
- Birth year is treated as exact in the benchmark; age is not used in any score (G10 open).
- Look-alike pairs are reported as a separate stratum, not counted as right or wrong, until the professor decides the province rule (see `DECISIONS_OPEN.md`).
- No religion data is captured or shown (user decision, 3 Dec 2026).
- Muslim-name spelling variants are **not published** in v0.1. No edge links the forms in question, and the research log (2026-11 entries, around line 2184) found no source that supports the relation. Publication waits for a primary source and the user's decision. The guard test `tests/test_no_religion.py` checks that no religion label appears in the data.
- Given-name equivalents (38 forms in 9 groups, two-translation rule) are exported separately, 12 Dec (see below).

## Decisions (user, 12 Dec 2026)
1. Release v0.1 now: the 503 name-relationship edges are released as they are, with the count and review status stated above. Tag `v0.1`.
2. Muslim-name spelling variants: published, without a religion label.
3. Given-name export: done 12 Dec under the approved rule (see `SYNONYM_EXPORT_STATUS.md`).
