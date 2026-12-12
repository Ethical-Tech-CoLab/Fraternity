# NameBridge — evaluation report, v0.1 (final, 12 Dec 2026)

Status: final for the week 9 report (12 Dec 2026). Dev numbers reproduced on 12 Dec; test numbers as in §4b; the labelled-m Splink variant was run once on test (approved). Synthetic data only (SCOPE.md §4). Not for use on real cases. Numbers are from the frozen benchmark (seed 20261124, `data/benchmark/FREEZE.json`) and the logs cited.

## 1. Summary
- On synthetic data, matching by name alone finds the right person in the top 20 for about 75–80% of queries. The best method tested (CPIMS-style, Double Metaphone) reaches 80% at 20. The target for retrieval is 95% (BENCHMARK_PROTOCOL §7). **No method meets the target.**
- The name-and-sex probabilistic score and the Splink model do not beat the Double Metaphone baseline.
- Sound comparison does not beat spelling.
- A human check on 300 pairs (the user as reviewer, with aids on screen) agrees well on ordinary pairs (same person 95%, relatives 100%) and poorly on look-alike pairs (25%), and worst on look-alikes with the same name (1 of 13).

## 2. Data
- Synthetic world: 31,200 invented people, about 8,900 families, about 89,000 records with written errors, 19,764 queries in the manifest (train 11,692; dev 3,879; test 3,793) (`benchmark/world.py`, `records.py`, `queries.py`).
- Splits: train, dev and test by family; a temporal holdout of later arrivals. Parameters for scores are estimated on train only. Results below are on dev.
- Naming profiles come from published aggregates only (CongoNames, NISR, CENI and NEC candidate lists read in memory; raw data deleted; `RESEARCH_LOG.md`).
- Birth year is treated as exact in the benchmark. Age is not used in any score (G10, see §7).

## 3. Methods compared
| Method | Uses | Code |
| --- | --- | --- |
| Jaro-Winkler on names, token blocking | name | `benchmark/baseline.py` |
| Name and sex, probabilistic | name, sex | `score.py` |
| Sound comparison (one reading; set of readings) | name read as sounds | `sound.py`, `benchmark/sound_eval.py` |
| CPIMS-style, Double Metaphone | name tokens | `benchmark/cpims_baseline.py` |
| Splink (with and without province) | name, sex, province; m and u from train | `benchmark/splink_eval.py` |

## 4. Results on the same 1,000 dev queries
All methods on the same list; a miss counts as a miss for every method (`docs/COMPARISON_SAME_QUERIES_2026-12-07.md`).

| Method | recall@1 | recall@5 | recall@10 | recall@20 |
|---|---|---|---|---|
| Jaro-Winkler (token pool) | 0.593 | 0.674 | 0.704 | 0.747 |
| Name and sex score | 0.598 | 0.679 | 0.711 | 0.751 |
| CPIMS-style, Double Metaphone | 0.624 | 0.734 | 0.765 | 0.804 |
| Alignment score (new) | 0.605 | 0.691 | 0.718 | 0.747 |

> Re-run 12 Dec 2026 after the evaluators were switched to the shipped name fold (audit item 5). Alignment moved from 0.604 / 0.748 to 0.605 / 0.747 (recall@1 and @20). Name-only, CPIMS-style, score and Splink dev values were unchanged to the third decimal.
| Splink, name and sex, 5 levels | 0.376 | 0.576 | 0.672 | 0.742 |
| Splink, with province, 5 levels | 0.475 | 0.646 | 0.723 | 0.779 |
| Splink, name and sex, m from labelled train pairs (re-run 12 Dec) | 0.520 | 0.678 | 0.723 | 0.747 |
| Splink, with province, m from labelled train pairs (re-run 12 Dec) | 0.587 | 0.719 | 0.752 | 0.785 |

Corrected on 7 Dec: ties were broken by record id, which leaked the answer. Ties now use a neutral hash (`tiebreak.py`). Each number reproduces across hash seeds.

Reading: on dev, the Double Metaphone baseline is best at @1, @5 and @10. The alignment score is above the name and sex score at @1 and @10. Splink (reproducible since 7 Dec, see the week 8 note) is below the other methods at @1, with its cause diagnosed (`docs/WEEK8_COMPARISON_1000_QUERIES.md`) and a variant not yet confirmed. Sound does not help on this benchmark (and the by-ear errors were made with the same rules, so the test is partly circular).

Note (12 Dec 2026): the CPIMS-style value in the 7 Dec comparison file (0.641) and the 7 Dec run (0.630) do not match the current code, which gives 0.624 on dev (first 1,000 queries), as in the table. The cause of the earlier difference was not established; the current table is reproduced from the code as it stands.

## 4b. Held-out test split (corrected, 7 Dec 2026, and one later variant on 12 Dec 2026)

**Use of the test split, declared in full.** (1) The corrected comparison of 7 Dec 2026 ran once per method, after the tie-break fix. (2) The labelled-m Splink variant ran once on 12 Dec 2026, with the user's approval. (3) Before the tie-break fix, test numbers were produced with the leaking tie-break; those are withdrawn and not reported. (4) The five Splink levels were chosen on dev, and a first test run confirmed them before the leak was found. So for Splink the test split is not a clean holdout. These are the only uses.
| Method | recall@1 (CI) | recall@5 | recall@10 (CI) |
|---|---|---|---|
| Name-only (Jaro-Winkler) | 0.574 (0.543-0.604) | 0.667 | 0.708 (0.679-0.735) |
| CPIMS-style, Double Metaphone | 0.625 (0.595-0.654) | 0.735 | 0.778 (0.751-0.803) |
| Name and sex score | 0.586 (0.555-0.616) | 0.675 | 0.717 (0.688-0.744) |
| Alignment score (new) | 0.597 (0.566-0.627) | 0.683 | 0.721 (0.692-0.748) |
| Splink, name and sex, 5 levels | 0.422 (0.392-0.453) | 0.580 | 0.679 (0.649-0.707) |
| Splink, name and sex, m from labelled train pairs (run once, 12 Dec 2026) | 0.537 (0.506-0.568) | 0.675 | 0.723 (0.694-0.750) |

Test split, corrected neutral tie-break, one run per method (7 Dec 2026, approved by the user). Same protocol: first 1,000 test queries with a findable answer. 95% Wilson intervals. These intervals treat queries as independent and do not account for pairing or for family clustering. `BENCHMARK_PROTOCOL.md` §5 asks for a family-level bootstrap. It is computed for the name-only baseline on dev (12 Dec 2026, `namebridge.benchmark.baseline --family-bootstrap`, 2,000 resamples, 466 families): recall@1 0.593 (0.562–0.622), @5 0.674 (0.643–0.703), @10 0.704 (0.675–0.733), @20 0.747 (0.720–0.773). These are close to the Wilson intervals. The other methods and the test split still use Wilson intervals and need the same bootstrap before any of their differences are called significant.

- CPIMS-style is highest at @1, @5 and @10. Its @1 interval (0.595-0.654) overlaps the name and sex score's; at @10 it does not overlap the name-only method's.
- The alignment score is above the name and sex score at @1 (0.597 against 0.586) and at @10 (0.721 against 0.717); the differences are inside the intervals. It is below the CPIMS-style method at @1 and @5.
- The labelled-m variant (run once on test, 12 Dec 2026, approved by the user) reaches 0.537 at @1, still below the CPIMS-style method (0.625) and the name and sex score (0.586), and above the trained-m Splink (0.422). Its intervals overlap the score's at @1.
- Splink is clearly below the others at @1 when its m is trained. Its variant with labelled m was re-measured on dev on 12 Dec 2026 with the neutral tie-break: 0.520 at @1 without province and 0.587 with province, close to the name and sex score (0.598 on dev). It was not run on the test split; the earlier 0.565 came from the leaking tie-break and is withdrawn.
- Province is a low-confidence field and is not reported on test.

### Paired comparison, CPIMS-style vs name and sex score (dev, 7 Dec 2026)
Same 1,000 dev queries, exact McNemar test and bootstrap interval for the difference. At recall@10 the CPIMS-style method is better (+0.054, 0.030 to 0.077; p < 0.001). At recall@1 the difference is +0.026 (0.000 to 0.050; p = 0.048): suggestive, not established.

### Paired comparison, alignment score vs CPIMS-style (dev, 7 Dec 2026)
Same 1,000 dev queries. At recall@10 the CPIMS-style method is better (-0.047; -0.070 to -0.023; p < 0.001). At recall@1 the difference is -0.020 (-0.044 to +0.004; p = 0.12): not established. The alignment score does not beat CPIMS-style on dev.

### Paired tests on the held-out test split (7 Dec 2026)
CPIMS-style beats the name and sex score at recall@1 (+0.039, +0.013 to +0.065; p = 0.003) and recall@10 (+0.061; p < 0.001). CPIMS-style beats the alignment score at recall@10 (+0.057; p < 0.001) and at recall@1 (+0.028; p = 0.036). The alignment-versus-CPIMS result at @1 is not significant on dev and is on test; the two splits differ there, so it is reported as unsettled. Details in `WEEK8_COMPARISON_1000_QUERIES.md`.

## 4c. False candidates (dev, name-only baseline, measured 12 Dec 2026)

Recall alone hides the cost of showing candidates. This measure uses the Jaro-Winkler top-1 on dev (`namebridge.benchmark.baseline --false-candidates`). It has no abstention, so every query shows its top-1 if one exists.

| Threshold on the name score | Found queries with a top-1 shown | Precision of shown top-1 (found) | not_present queries that still show a top-1 |
| --- | --- | --- | --- |
| 0.80 | 92.3% | 62.2% | 86.1% |
| 0.90 | 77.1% | 71.7% | 50.3% |
| 0.95 | 56.4% | 89.5% | 12.7% |

Found queries: 1,000. not_present queries: 589 (dev). Reading: no threshold on the name score is safe to act on. Even at 0.95, about one shown candidate in ten is wrong, and about one in eight queries for an absent person still shows a candidate. This supports SCOPE §4 (no action on a name-only score). It also means the reviewer load matters more than recall. The measure is for reporting only; no threshold is recommended for use.

## 5. Human check (redone set)
- 300 dev pairs, reviewed by the user with aids on screen (name similar, country, age ranges overlap, sex same). Answers and key are local; comparison summarised in `RESEARCH_LOG.md`, 7 Dec 2026.
- Agreement when a decision was given: same person 95% (104/110); relatives 100% (50/50); request vs record 93%; shared element 79%; look-alike pairs 25% (14 of 57 decided).
- Look-alike pairs with the same name (13): 11 answered "same person", 1 "different", 1 unsure.
- Province differed in 59 of 60 look-alike pairs. Because the aids and the province field do not separate the hard cases, the report treats look-alikes as a separate stratum, **not verifiable from the record**, not counted as right or wrong in the headline numbers (`DECISIONS_OPEN.md`).

## 5b. Results against the design judgments (CONCEPT-IDEA §6)
The concept scores each option on five criteria (utility 30%, feasibility 20%, explainability 15%, privacy and safety 20%, maintainability 15%). The benchmark measures only utility, and only on synthetic data. What it says about the scores:

| Option in §6 | Concept weighted score | What the benchmark shows (utility) |
|---|---|---|
| 5. Deterministic and phonetic matching ("baseline only") | 3.42 | The CPIMS-style phonetic method is the strongest tested at recall@1 and @10 on test (0.625 and 0.778), above the probabilistic name and sex score (0.586 and 0.717) and the alignment score (0.597 and 0.721). |
| 2. Probabilistic linkage ("recommended MVP core") | 4.11 | Name and sex score and Splink are below the phonetic method. The probabilistic score is close to name-only search. |
| 1. Hybrid (graph, probabilistic linkage, review) | 4.63 | Not tested. The graph and review parts are not in this benchmark. |

Reading, for the investigator and the professor:
- On utility, the phonetic method is the strongest of the methods tested, against the concept's view that it is a baseline only. The concept's utility score of 5.0 for the hybrid option is not tested here.
- The phonetic method has lower maintainability (language-specific rules) and is not scored in this benchmark on explainability or privacy. Those criteria are still judgments.
- **Not changed.** The concept's scores are the professor's and the investigator's to revise. This section only states the evidence.

## 6. What was built and tested (not results)
- Access controls: roles, protected routing, purpose check, retention, deletion, tamper-evident audit log, minimum view, logged field openings (`access.py`, tests).
- Decision corrections: hash-chained log; a reversal flags dependent decisions (`corrections.py`).
- Pair view: read-only page with minimum fields, decisions and status (`case_view.py`).
- IPA check for pack sound fields: 33 old problems listed for the pack authors (`ipa.py`).
- No religion data captured or shown (test fails if a label returns).
- 300 tests passing (`pytest -q`).

## 7. Limits to state in the report
- **Synthetic data only.** Names and records are generated from profiles and pack rules.
- **Birth year and age.** Treated as exact in the benchmark; estimated ages are low confidence and rise only with proof (the student's rule; the professor's written answer is not yet filed, gate G10 open). No score uses age.
- **Retrieval target not met.** Best recall@20 is 0.80 (0.804) against 0.95.
- **Look-alike pairs.** Not verifiable from the record; the same-name cases are the weakest point.
- **Sound.** Partly circular on this benchmark; a fair test needs ear-written names, which the project does not have this semester.
- **Aids in review.** The human check was done with the aids visible; agreement measures judgement with those aids.
- **Error costs (G4).** The 26 Oct ratios, decided by the user (23 Nov); the professor's approval was not required (user, 3 Dec).
- **Graph.** 503 name-relationship edges: 67 reviewed and 7 deprecated by the investigator (a 74-edge sample), 429 still proposed; released as they are, tag `v0.1`, see `RELEASE_NOTE_v0.1_DRAFT.md`.

## 8. Decisions still open
- Province rule for look-alike pairs (professor): which difference counts, whether to build a region table, and whether error-flagged records are excluded.
- None on the 503 edges: released 12 Dec as they are (user).

## 9. Reproducibility
- Benchmark rebuilt from commit `b9a6e82` gives the frozen hashes (15 of 15). Checked again on 7 Dec 2026 after a text redaction in one profile (no change to the frozen files).
- Commands: `python -m namebridge.benchmark.world`, `records`, `queries`, then the evaluation modules listed in §3.


## 10. Week 8 conclusion (7 Dec 2026)
**Result, stated with its limits.** On the synthetic benchmark (frozen, seed 20261124), the Double Metaphone method with field boosts (CPIMS-style) is the strongest of the methods tested. On the held-out test split, one run per method, it beats the name and sex score at recall@1 (0.625 against 0.586, p = 0.003) and at recall@10 (0.778 against 0.717, p < 0.001), and beats the new alignment score at recall@1 (p = 0.036) and recall@10 (p < 0.001). On dev, the recall@1 comparison with the score was only suggestive (p = 0.048), and the comparison with the alignment score was not significant at @1 (p = 0.12).

**What was corrected during the week.**
- Ties in the rankings were broken by record id. Records of the same person have consecutive ids, so this leaked the answer. All rankings now use a neutral hash. Results from the leaking tie-break were withdrawn and rerun.
- Splink was not reproducible (unseeded sampling, then the same tie problem). With these fixed, it is still the weakest at recall@1. Its cause is diagnosed (the "no agreement" level estimated with m = 0, and non-monotone m from EM with blocking). A variant with m taken from labelled train pairs (name levels only; u still from random sampling) was measured again on 12 Dec 2026 on dev, with the neutral tie-break: recall@1 0.520 without province and 0.587 with province. The earlier 0.565 came from the leaking tie-break and is withdrawn. Not run on the test split.

**What this does not establish.**
- Synthetic data only. No method has been run on real corpus data.
- Province is a low-confidence field. Province distances carry a confidence level, low by default; no province result is reported as a finding.
- Age and birth year are not used by any method (G10 open).
- One benchmark, one split per comparison; the intervals and p-values do not correct for the number of comparisons made in the week.
