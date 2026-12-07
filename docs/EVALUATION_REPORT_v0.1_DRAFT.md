# NameBridge — evaluation report, v0.1 (DRAFT, 7 Dec 2026)

Status: draft for the week 9 report. Synthetic data only (SCOPE.md §4). Not for use on real cases. Numbers are from the frozen benchmark (seed 20261124, `data/benchmark/FREEZE.json`) and the logs cited.

## 1. Summary
- On synthetic data, matching by name alone finds the right person in the top 20 for about 75–81% of queries. The best method tested (CPIMS-style, Double Metaphone) reaches 81% at 20. The target for retrieval is 95% (BENCHMARK_PROTOCOL §7). **No method meets the target.**
- The name-and-sex probabilistic score and the Splink model do not beat the Double Metaphone baseline.
- Sound comparison does not beat spelling.
- A human check on 300 pairs (the user as reviewer, with aids on screen) agrees well on ordinary pairs (same person 96%, relatives 100%) and poorly on look-alike pairs (25%), and worst on look-alikes with the same name (1 of 13).

## 2. Data
- Synthetic world: 31,200 invented people, about 8,900 families, 88,000 records with written errors, 18,000 queries (`benchmark/world.py`, `records.py`, `queries.py`).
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
| Jaro-Winkler (token pool) | 0.575 | 0.666 | 0.697 | 0.743 |
| Name and sex score | 0.594 | 0.677 | 0.707 | 0.751 |
| Name, sex and sound score | 0.597 | 0.678 | 0.707 | 0.751 |
| CPIMS-style, Double Metaphone | 0.630 | 0.739 | 0.774 | 0.812 |
| Alignment score (new, 7 Dec) | 0.618 | 0.691 | 0.718 | 0.749 |
| Splink, name and sex, 5 levels | 0.426 | 0.594 | 0.693 | 0.774 |
| Splink, with province, 5 levels | 0.505 | 0.661 | 0.723 | 0.796 |

Reading: on dev, the Double Metaphone baseline is best at @1, @5 and @10. The alignment score is above the name and sex score at @1 and @10. Splink (reproducible since 7 Dec, see the week 8 note) is below the other methods at @1, with its cause diagnosed (`docs/WEEK8_COMPARISON_1000_QUERIES.md`) and a variant not yet confirmed. Sound does not help on this benchmark (and the by-ear errors were made with the same rules, so the test is partly circular).

Note: the earlier CPIMS value of 0.641 in `COMPARISON_SAME_QUERIES_2026-12-07.md` was not reproduced by the run of 7 Dec (0.630). The table uses the 7 Dec run. The cause of the difference is not yet checked.

## 4b. Held-out test split (one run per method, 7 Dec 2026)
Same protocol: first 1,000 test queries with a findable answer; no method changed after seeing dev, except that the Splink name levels were chosen on dev and confirmed on test once. 95% Wilson intervals (n = 1,000; they do not account for the pairing).

| Method | recall@1 (CI) | recall@5 | recall@10 (CI) |
|---|---|---|---|
| Name-only (Jaro-Winkler) | 0.561 (0.530-0.591) | 0.661 | 0.705 (0.676-0.732) |
| CPIMS-style, Double Metaphone | 0.622 (0.592-0.652) | 0.737 | 0.779 (0.752-0.804) |
| Name and sex score | 0.593 (0.562-0.623) | 0.675 | 0.717 (0.688-0.744) |
| Name, sex and sound score | 0.597 (0.566-0.627) | 0.677 | 0.718 (0.689-0.745) |
| Alignment score (new) | 0.609 (0.578-0.639) | 0.684 | 0.721 (0.694-0.747) |
| Splink, name and sex, 5 levels | 0.446 (0.415-0.477) | 0.603 | 0.697 (0.668-0.725) |

- CPIMS-style is highest at @5 and @10; the intervals at @10 do not overlap with the name-only method's.
- The alignment score is above the name and sex score at @1 (0.609 against 0.593), but the intervals overlap. A paired test on the same queries is needed before saying it is better.
- Splink is clearly below at @1. Its @1 with province and the labelled-m variant (0.565 on dev) are not on test.
- Province is a low-confidence field and is not reported on test.

### Spelling tolerance (decided by the investigator, 7 Dec 2026)
Names are matched with up to 2 letters of difference (one more, one fewer, or changed). Exact-token blocking missed 48 of 1,000 true matches for this reason. Spelling-tolerant blocking with token-first ranking reaches recall@1 0.658 and recall@20 0.823 on the same 1,000 queries (exact tokens with the same ranking: 0.638 / 0.797; Jaro-Winkler only: 0.575 / 0.743). 1 letter gives 0.666 / 0.825, within noise. 3 letters gives 0.659 / 0.803 (more distractors). Decision: 2 letters. Code: `namebridge/src/namebridge/fuzzy.py`, `benchmark/spelling_eval.py`.

## 5. Human check (redone set)
- 300 dev pairs, reviewed by the user with aids on screen (name similar, country, age ranges overlap, sex same). Answers and key are local; comparison summarised in `RESEARCH_LOG.md`, 7 Dec 2026.
- Agreement when a decision was given: same person 96% (104/110); relatives 100% (50/50); request vs record 93%; shared element 79%; look-alike pairs 25% (14 of 57 decided).
- Look-alike pairs with the same name (13): 11 answered "same person", 1 "different", 1 unsure.
- Province differed in 59 of 60 look-alike pairs. Because the aids and the province field do not separate the hard cases, the report treats look-alikes as a separate stratum, **not verifiable from the record**, not counted as right or wrong in the headline numbers (`DECISIONS_OPEN.md`).

## 6. What was built and tested (not results)
- Access controls: roles, protected routing, purpose check, retention, deletion, tamper-evident audit log, minimum view, logged field openings (`access.py`, tests).
- Decision corrections: hash-chained log; a reversal flags dependent decisions (`corrections.py`).
- Pair view: read-only page with minimum fields, decisions and status (`case_view.py`).
- IPA check for pack sound fields: 33 old problems listed for the pack authors (`ipa.py`).
- No religion data captured or shown (test fails if a label returns).
- 285+ tests passing in CI.

## 7. Limits to state in the report
- **Synthetic data only.** Names and records are generated from profiles and pack rules.
- **Birth year and age.** Treated as exact in the benchmark; estimated ages are low confidence and rise only with proof (professor's answer, as reported by the user, 7 Dec 2026). No score uses age.
- **Retrieval target not met.** Best recall@20 is 0.81 against 0.95.
- **Look-alike pairs.** Not verifiable from the record; the same-name cases are the weakest point.
- **Sound.** Partly circular on this benchmark; a fair test needs ear-written names, which the project does not have this semester.
- **Aids in review.** The human check was done with the aids visible; agreement measures judgement with those aids.
- **Error costs (G4).** The 26 Oct ratios, decided by the user (23 Nov); the professor's approval was not required (user, 3 Dec).
- **Graph.** 503 name-relationship edges, none yet reviewed by a person; see the release note draft (`RELEASE_NOTE_v0.1_DRAFT.md`).

## 8. Decisions still open
- Province rule for look-alike pairs (professor): which difference counts, whether to build a region table, and whether error-flagged records are excluded.
- Whether to keep the 503 edges unreviewed in v0.1, or wait for the investigator review of the 74-edge sample (user).

## 9. Reproducibility
- Benchmark rebuilt from commit `b9a6e82` gives the frozen hashes (15 of 15). Checked again on 7 Dec 2026 after a text redaction in one profile (no change to the frozen files).
- Commands: `python -m namebridge.benchmark.world`, `records`, `queries`, then the evaluation modules listed in §3.


## 10. Week 8 summary (7 Dec 2026)
- Splink was not reproducible; two causes fixed: unseeded u sampling, and ties ordered by DuckDB row order. Its @1 remains low because its name weights for "no agreement" are estimated with m = 0 and non-monotone values (EM with blocking). A labelled-m variant reaches 0.565 @1 on dev; not confirmed on test.
- A new alignment score (learned edit-operation weights from train) was added. Dev: 0.618 @1. Test (one approved run): 0.609 @1, 0.721 @10.
- Province distances are carried with a confidence level, low by default. No province result is reported as a finding.
