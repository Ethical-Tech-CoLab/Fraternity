# NameBridge — evaluation draft (working notes, 3 Dec 2026)

Status: **draft, not a result.** Built as results come in. The final report is week 9 (14–18 Dec). Synthetic data only (SCOPE.md §4).

## 1. What is measured so far

| Item | Where | Status |
| --- | --- | --- |
| Benchmark (synthetic world, records, queries) | `namebridge/build/benchmark`, frozen seed 20261124 (`data/benchmark/FREEZE.json`) | frozen; all 9 realism checks pass |
| Name-only baseline v0 (Jaro-Winkler, token blocking) | `benchmark/baseline.py` | recall@20 = 0.743 on the first 1,000 dev queries with a findable answer (0.789 on the 944 where the true person is in the pool) |
| Sound comparison, one reading per name | `sound.py`, `benchmark/sound_eval.py` | recall@20 = 0.764 (vs 0.789 spelling) on the 944 queries: **does not beat spelling** |
| Sound comparison, set of readings (up to 6 per name) | same | 944 queries in pool: recall@20 = 0.764 for sound alone, 0.789 for spelling, 0.782 for the average. Recall@1: 0.614 sound, 0.623 spelling. **No gain from the set of readings.** By ear: 0.774 / 0.802 / 0.795. Self or document: 0.687 / 0.696 / 0.687 |
| Probabilistic name-and-sex score (week 8, stdlib; parameters from train only; no age) | `score.py`, `benchmark/score_eval.py` | same 944 queries: recall@20 = 0.796 vs 0.789 for Jaro-Winkler alone (about 6 queries; not a clear gain). Recall@1: 0.629 vs 0.623. Same-person pairs agree on the name only 49% of the time (m = 0.49) |
| Probabilistic score + sound (week 8) | `score.py`, `score_eval.py` | same 944 queries: recall@20 = 0.796 (same as name-and-sex score), recall@1 = 0.632 vs 0.629 without sound and 0.623 for Jaro-Winkler. **Sound adds almost nothing** (one reading per name; the m for sound is 0.45) |
| CPIMS+-style baseline with Double Metaphone (approved 7 Dec; `benchmark/cpims_baseline.py`) | dev, first 1,000 queries | recall@20 = 0.830 on 972 queries (candidate pool from Double Metaphone blocking, which is wider than the token pool: **not the same denominator** as the 944 above; a like-for-like comparison is the next step) |
| Splink model (approved 7 Dec; `benchmark/splink_eval.py`; name, sex; m and u from train only; no age) | dev, 962 queries in pool | **With province (low confidence):** recall@1 0.483, @20 0.803. **Without province:** recall@1 0.584, @20 0.766. Worse at rank 1 than Jaro-Winkler (0.623): the model does not beat the simple baseline at the top. Province helps recall@20 but hurts rank 1. Denominators differ slightly (962 vs 944) |
| **Human check, redone set (7 Dec 2026; 300 dev pairs; reviewer = the user; aids shown: name, country, age, sex)** | `human_check_current` | All 300 answered. Agreement when decided: same person 96% (104/110 agree), relatives 100% (50/50), request vs record 93%, shared element 79%, **look-alikes 25% (14 of 57 decided)**. Look-alikes with the **same name (13 pairs): 1 agrees, 11 said "same", 1 unsure**. The province difference did not give the easy "different" the redo was meant to test: the user judged these as the same person |
| Access controls and audit log | `access.py` | tested on synthetic data; not a benchmark result |
| Strict IPA check for pack sound fields | `ipa.py` | 33 existing problems pinned for the pack authors |

## 2. Limits to state in the report

- **Synthetic data only.** Names are generated from profiles and pack rules. Sound results are partly circular: by-ear errors in the benchmark were made by the same rules (see `TIMETABLE.md`, week 7).
- **Birth year is treated as exact** in the benchmark and in the review page. Evidence that adults often do not know their birth year is in `RESEARCH_LOG.md` (3 Dec 2026). **Open gate G10** (professor). No result here uses age to decide a match.
- **Look-alike pairs are not verifiable from the record** (12.5% agreement with the human check, 23 Nov 2026; `RESEARCH_LOG.md`). Report them as a separate stratum.
- **Baseline is not CPIMS+.** The Double Metaphone version needs a decision on dependencies (not yet taken).
- **Error costs (G4)** are the 26 Oct default until the professor answers.

## 3. Targets (BENCHMARK_PROTOCOL §7)

- Retrieval: recall@20 ≥ 0.95 (the name-only baseline is 0.74–0.79, so the system must add evidence beyond names).
- Confirmation: precision ≥ 0.99 for adults, ≥ 0.999 for minors (dev), with abstention below it.

## 4. Open decisions that affect the report

- G4 (error costs), G10 (age and birth year), the look-alike reporting rule (DECISIONS_OPEN, due 7–11 Dec), dependency policy for Double Metaphone, Epitran and PanPhon.

## 5. Next

1. Add the set-of-readings result when the run finishes (`build/sound_eval_set_1000.json`).
2. Decide the dependency question, then build the CPIMS+-style baseline.
3. Week 8 evaluation (Splink or a stdlib equivalent) after the dependency decision.
