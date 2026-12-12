# NameBridge: semester summary (for Prof. Yorke Rhodes, 14 Dec 2026)

Independent study, weeks 1–9 (19 Oct – 18 Dec 2026). The plan is `docs/TIMETABLE.md`. This summary says what was done, what was found, what is not done, and what the limits are.

## 1. Question and scope
Can a name-based search, with sourced name knowledge and probabilistic matching, find the right record for a person searched for across the Great Lakes corridor (DRC, Burundi, Rwanda, with Malawi as the Dzaleka context), without ever being used against the people it is meant to help? Scope, users and prohibited uses are in `docs/SCOPE.md` (approved 28 Oct; governments and law enforcement are not users).

## 2. What was built
- **Name knowledge graph (phase 1):** 1,833 nodes and 1,655 edges, validated. Of the 503 name-relationship edges: 67 reviewed and 7 deprecated by the investigator (a 74-edge sample), 429 proposed. 1,152 place edges. Every edge has a source and a confidence level. Release v0.1 is tagged (`v0.1`), with the counts stated (`docs/RELEASE_NOTE_v0.1_DRAFT.md`).
- **Language packs:** Kinyarwanda, Kirundi, Congolese Swahili, Lingala, each rule sourced.
- **Benchmark (phase 2):** 31,200 synthetic people, about 89,000 records, generated from naming profiles, with a frozen seed (20261124) and nine realism checks (`docs/BENCHMARK_PROTOCOL.md`).
- **Matching methods:** name-only, Jaro-Winkler, Double Metaphone (CPIMS-style), name-and-sex score, alignment, Splink (with trained and labelled m), and a sound comparison.
- **Controls:** access by role and purpose, retention and deletion, a tamper-evident audit log, decision corrections, and a read-only pair view (`docs/EVALUATION_REPORT_v0.1_DRAFT.md`).
- **Tests:** 300 pass.

## 3. Main results (synthetic data only)
- Dev, first 1,000 queries, recall@20: name-only 0.747, name-and-sex score 0.751, CPIMS-style 0.804.
- Test, one run per method: CPIMS-style recall@1 0.625, name-and-sex score 0.586, name-only 0.574, Splink (trained m) 0.422, Splink (labelled m) 0.537.
- The target for retrieval is recall@20 of 0.95. **No method meets it.** The best method reaches 0.80.
- Human check of 300 pairs (the user as reviewer): 80% agreement overall; same person 95%; relatives 100%; look-alike pairs 25%. The records do not verify look-alike labels, which is itself a finding.
- Web cross-check of all 429 proposed edges: 174 supports, 227 partly, 28 not found, 0 contradicts (`docs/CROSSCHECK_*_2026-12-12.md`).

## 4. Findings that change the design
- Look-alike pairs (same or near names, different people) cannot be told apart from the record. They are reported as their own group and are not counted as right or wrong in the headline numbers.
- Province is a weak signal and stays low-confidence until validated.
- No method reaches the target, and none should be used for decisions on real cases.

## 5. Decisions taken (summary)
- Governments and law enforcement are not users (G2). Public name lists may be used without IRB review (G3, option A). Open source, no sale (G7).
- Error costs: a missed candidate at search is worse; a false match at confirmation is worse (100:1 for minors). Kept by the user (G4).
- No religion data is captured or shown (3 Dec). Religion labels were removed from identifiers and the history was rewritten (12 Dec). The benchmark's internal label was renamed without changing its content.
- Age: an AI or intake estimate is always low confidence unless another confirmation supports it (G10, your decision on 7 Dec as reported).
- Alignment-derived name relations are labelled `aligned` (a reviewable value), not `statistical` (corrected 12 Dec).

## 6. Not done, and why
- **Real case data and phases 3–4:** these need a tracing partner and a lawful basis. They come after the semester, and only with a partner.
- **Data stewards, an advisory group, and a Malawi name-change study:** outside people, not yet found.
- **Province rule and region table:** not built; province stays low-confidence.
- **Ear-written names:** none available, so the sound comparison cannot be tested fairly.
- **Web checks:** all 429 proposed edges were checked, but the checks are search-limited and do not replace review.

## 7. Limits to state
- Synthetic data only. No method has been run on real corpus data.
- Results depend on the rules that generated the data, so they measure the methods on this generator, not on real records.
- One benchmark, one split per comparison; intervals do not correct for the number of comparisons.
- The repository is public. Clones made before the 12 Dec history rewrite still hold the old history.

## 8. What is asked of you (optional)
- Sign-off of the evaluation report v0.1 (`docs/EVALUATION_REPORT_v0.1_DRAFT.md`), as written or with changes.
- The written record of the age rule from 7 Dec, to file in `docs/` when it is received.
