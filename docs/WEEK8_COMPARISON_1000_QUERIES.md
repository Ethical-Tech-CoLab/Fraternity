# Week 8: methods on the same 1,000 dev queries (7 Dec 2026)

Run on the frozen benchmark (seed 20261124), dev split, the first 1,000 queries with a findable answer (16,058 dev records in the pool). Same queries for every method. Recall@K: the sought person appears in the top K. Numbers are from the run, not rounded up.

| Method | Fields used | @1 | @5 | @10 | @20 | Status |
| --- | --- | --- | --- | --- | --- | --- |
| Name-only (Jaro-Winkler, token blocking) | name | 0.575 | 0.666 | 0.697 | 0.743 | ✔ run |
| CPIMS+-style (Double Metaphone, field boosts) | name | 0.630 | 0.739 | 0.774 | 0.812 | ✔ run |
| Probabilistic score (name and sex) | name, sex | 0.594 | 0.677 | 0.707 | 0.751 | ✔ run |
| Probabilistic score with sound layer | name, sex, sound | 0.597 | 0.678 | 0.707 | 0.751 | ✔ run |
| Splink, name and sex | name, sex | 0.396 | 0.584 | 0.687 | 0.777 | ✔ reproducible (3 runs identical); ⚠ see below |
| Splink, name, sex and province | name, sex, province (low confidence) | 0.505 | 0.661 | 0.723 | 0.796 | ✔ reproducible (2 runs identical); ⚠ province low confidence |

## Reading
- The CPIMS+-style method (Double Metaphone codes) is the best of the runs that are valid today, at every K.
- The probabilistic score is slightly above name-only, with sex included. The sound layer adds 0.003 at @1: within noise for 1,000 queries; not a finding.
- Province, when added in Splink, raises @1 from 0.357 to 0.462. Province is a low-confidence field (see `REGION_TABLE_STATUS.md`), so this gain is reported as low confidence and is not a result on its own.

## Splink: what was wrong and what is still open
- **Fixed: not reproducible.** Two causes. (1) The random sample for the u estimate had no seed (fixed: seed 20261124). (2) Candidates with equal weight were ordered by the order DuckDB returned the rows, which changes between runs; ties are now broken by record id. With both fixed, three runs give identical numbers.
- **Coarse name levels.** The name comparison has only two levels (similarity at or above 0.9, and at or above 0.7). Spelling variants below 0.7 fall to the lowest level, which carries a large penalty (weight about -33), so Splink cannot tell them apart. The score uses the continuous similarity and the sound layer, so it does not have this problem.
- **Ties (still open).** Many candidates share the top weight (40 tied in one query). The tie-break by record id is deterministic but meaningless: a tie is still a guess. The score breaks ties by similarity, which Splink does not do.
## Variants tested on the dev split (7 Dec, after the fixes; name and sex, no province)
Test script: scratch only; the control reproduced 0.396 exactly, which checks the script against the evaluation.

| Name levels | Tie-break | @1 | @5 | @10 | @20 |
| --- | --- | --- | --- | --- | --- |
| 2 levels (0.9, 0.7) | record id | 0.396 | 0.584 | 0.687 | 0.777 |
| 2 levels (0.9, 0.7) | name similarity | 0.395 | 0.568 | 0.664 | 0.744 |
| 5 levels (0.95 to 0.6) | record id | **0.426** | **0.594** | 0.693 | 0.774 |
| 5 levels (0.95 to 0.6) | name similarity | 0.406 | 0.571 | 0.667 | 0.747 |

Reading:
- Finer name levels help @1 by 0.03 and @5 by 0.01 on dev. The gain is small against 1,000 queries; it is not yet a finding.
- Breaking ties by name similarity makes the result worse in every combination. The score does this differently (similarity is part of its weight), so the two should not be compared on this point.
- **Not adopted.** The choice of five levels was made after seeing the dev split. The code is unchanged. If it is adopted, its final number must come from the held-out test split, which is not used for this choice.

- **Finer levels (done above).** With five levels (0.95 to 0.6) recall@1 was 0.519 in one run, and with two levels 0.563 in another, both unseeded. Not conclusive; see the next step.
- Splink without province (0.357 @1) is far below the probabilistic score on the same fields (0.594 @1). The two should be close, since they use the same name and sex. The gap points to a setup error (blocking, term-frequency settings or the m and u estimates), not to a property of Splink.
- The Splink rows are kept as a warning. They are not compared with the other methods until the gap is explained.
- Next step: compare name levels and a similarity tie-break on the dev split, now that runs are reproducible. Any change to the comparison made after seeing dev results is marked as tuned on dev, and its final number must be confirmed on the held-out test split.

## Limits
- Dev split only, 1,000 queries: a difference of about 0.02 in recall@1 is not clearly beyond chance.
- Synthetic benchmark; no age or birth year is used by any method (G10 open).
- No method has been run on real corpus data.


## Confirmation on the held-out test split (7 Dec 2026)
Run once per configuration, with the same protocol as dev (first 1,000 test queries with a findable answer; name and sex; no province; record-id tie-break; seed 20261124). No further settings were tried on test.

| Name levels | @1 | @5 | @10 | @20 |
| --- | --- | --- | --- | --- |
| 2 levels (0.9, 0.7), control | 0.420 | 0.588 | 0.694 | 0.773 |
| 5 levels (0.95 to 0.6), adopted | **0.446** | **0.603** | 0.697 | 0.780 |

- The gain is the same direction as on dev (+0.03 at @1 on dev, +0.026 on test). Two independent splits agree, which makes the finer levels more credible than the dev result alone.
- The five levels are now the setting in `splink_eval.py` (`_settings`). The comparison with the other methods (table above) should be read with this setting.
- Limits: 1,000 queries per split; differences of about 0.02 are close to chance for this size; synthetic data only.


## All methods on the held-out test split (7 Dec 2026)
Same protocol as dev: first 1,000 test queries with a findable answer; the frozen benchmark (seed 20261124). Every method was run once. Intervals are 95% Wilson intervals for one proportion (n = 1,000). They do not account for the pairing of the methods on the same queries.

| Method | recall@1 (95% CI) | recall@5 | recall@10 (95% CI) |
| --- | --- | --- | --- |
| Name-only (Jaro-Winkler) | 0.561 (0.530-0.591) | 0.661 | 0.705 (0.676-0.732) |
| CPIMS+-style (Double Metaphone) | 0.622 (0.592-0.652) | 0.737 | 0.779 (0.752-0.804) |
| Score, name and sex | 0.593 (0.562-0.623) | 0.675 | 0.717 (0.688-0.744) |
| Score with sound layer | 0.597 (0.566-0.627) | 0.677 | 0.718 (0.689-0.745) |
| Splink, name and sex (5 levels) | 0.446 (0.415-0.477) | 0.603 | 0.697 (0.668-0.725) |

Reading:
- Splink is clearly below the others at recall@1: its interval does not overlap the score's. At recall@10 the methods are close.
- The CPIMS+-style method is higher than the score at recall@1 (0.622 against 0.593), but the intervals overlap. The difference is not established without a paired test on the same queries.
- The sound layer adds 0.004 at @1 on test: within the interval, not a finding.
- **Open:** Splink uses the same name and sex fields as the score and still ranks worse at the top. The reproducibility is fixed, but the cause of this gap is not explained yet (ranking within equal weights, and how the score combines name and sex).
- Province was not run on test (low confidence; see `REGION_TABLE_STATUS.md`).
- Synthetic data only; no age or birth year in any method (G10 open).


## Why Splink ranks worse at the top (diagnosis, 7 Dec 2026)
The gap with the score was not the candidate pool (the true person is in Splink's pool in 9 of 10 checked queries), and not the term-frequency adjustment (the score gives 0.594 with it and 0.595 without it, dev).

The cause is in the learned name weights:
- The "no agreement" level (ELSE) got **m = 0**, so its weight goes to minus infinity. Candidates with distant spellings all fall to the bottom, and the true person can be lost among them.
- The m values were **not monotone** (m at similarity >= 0.95 was 0.007, while m at >= 0.8 was 0.54), because EM was run with blocking on the first token and on the phonetic code. That blocking only keeps pairs that already share one of those, which biases m.

Test on dev (1,000 queries, same protocol):

| Setting | @1 | @5 | @10 |
| --- | --- | --- | --- |
| EM for m (adopted at the moment; 5 levels) | 0.426 | 0.594 | 0.693 |
| Term-frequency adjustment on the name (EM) | 0.313 | 0.394 | 0.466 |
| m estimated from labelled train pairs (5 levels) | 0.565 (withdrawn: leaking tie-break; re-measured 12 Dec: 0.520 / 0.587) | 0.684 | 0.726 |

- The term-frequency result is a warning: it makes the Splink run worse, so it is not adopted.
- The labelled-m result is close to the score on dev (0.594 at @1). It is not yet a result on test.
- **Not adopted.** This is a second choice made on dev. Using the test split again would be a second look at it. Its final number needs a decision on whether to use the test split once more.
- The label-based estimate in Splink itself failed (an SQL error in the library), so the m values were computed directly from the labelled train pairs and written into the model.


## New method: alignment score (7 Dec 2026), dev split only
`namebridge/src/namebridge/alignment.py`, evaluated by `namebridge/benchmark/align_eval.py`.
Each name is aligned with the record's name by edit operations (match, substitution, insertion, deletion). The log-odds of each operation are learned from the train split: how often it appears in same-person pairs against random pairs. The score is the best alignment, plus the sex evidence from `score.py`.

Design fixed before the result; one design was run. No parameter was changed after seeing dev.

| Method | @1 | @5 | @10 | @20 |
| --- | --- | --- | --- | --- |
| Alignment score (new) | **0.618** | 0.691 | 0.718 | 0.749 |
| Score, name and sex | 0.594 | 0.677 | 0.707 | 0.751 |
| CPIMS+-style | 0.630 | 0.739 | 0.774 | 0.812 |
| Splink, name and sex (5 levels, EM m) | 0.426 | 0.594 | 0.693 | 0.774 |

- On dev, the alignment score is above the score at @1 and @10, and below CPIMS+ at @5 and @10.
- **Not run on the test split.** Running it there is the one-time confirmation you need to approve. Nothing has been adopted as the result.
- Tests: `tests/test_alignment.py` (4 tests).


## Alignment score on the held-out test split (7 Dec 2026): one confirmation run
Approved by the user. Same protocol: first 1,000 test queries, frozen benchmark, no parameter changed.

| Method | recall@1 (95% CI) | recall@5 | recall@10 (95% CI) |
| --- | --- | --- | --- |
| Alignment score (new) | 0.609 (0.578-0.639) | 0.684 | 0.721 (0.694-0.747) |
| CPIMS+-style (test) | 0.622 (0.592-0.652) | 0.737 | 0.779 (0.752-0.804) |
| Score, name and sex (test) | 0.593 (0.562-0.623) | 0.675 | 0.717 (0.688-0.744) |

- The alignment score holds its gain over the score at @1 on test (0.609 against 0.593), though the intervals overlap.
- It is below the CPIMS+-style method at @5 (0.684 against 0.737) and @10 (0.721 against 0.779). The intervals of recall@10 do not overlap.
- So the alignment score is a reasonable method, not the best one. The CPIMS+-style method remains the best on test at @5 and @10.
- Not established: whether the alignment score beats the score or CPIMS+ at @1, without a paired test on the same queries.


## Correction: neutral tie-break (7 Dec 2026, dev, two hash seeds each, identical)
| Method | recall@1 (dev) | recall@10 (dev) | Earlier value (id tie-break, invalid) |
| --- | --- | --- | --- |
| Name-only (Jaro-Winkler) | 0.593 | 0.704 | 0.575 |
| CPIMS-style, Double Metaphone | 0.624 | 0.765 | 0.630 to 0.682 depending on tie order |
| Name and sex score | 0.598 | 0.711 | 0.594 to 0.617 |
| Alignment score (new) | 0.604 | 0.718 | 0.618 |
| Splink, name and sex, 5 levels | 0.376 | 0.672 | 0.396 |
| Splink, with province, 5 levels | 0.475 | 0.723 | 0.505 |

- The leak favoured the methods differently, so the earlier ranking is not reliable. On dev, with neutral ties, CPIMS-style is best at @1, and the alignment score is below it.
- The 5-level choice for Splink, the test confirmation of it, and the alignment score's "gain over the score" were all made with the leaking tie-break. They must be checked again with the neutral one.
- Splink's m-by-labels variant (0.565 on dev) was measured with the leaking tie-break too. Re-measured 12 Dec 2026 on dev: 0.520 without province, 0.587 with province (see RESEARCH_LOG, 12 Dec).


## Test split, corrected (7 Dec 2026, one approved run per method)
The earlier test-split results in this file are withdrawn (leaking tie-break). Corrected results, same protocol:

| Method | recall@1 (CI) | recall@5 | recall@10 (CI) |
|---|---|---|---|
| Name-only (Jaro-Winkler) | 0.574 (0.543-0.604) | 0.667 | 0.708 (0.679-0.735) |
| CPIMS-style, Double Metaphone | 0.625 (0.595-0.654) | 0.735 | 0.778 (0.751-0.803) |
| Name and sex score | 0.586 (0.555-0.616) | 0.675 | 0.717 (0.688-0.744) |
| Alignment score (new) | 0.597 (0.566-0.627) | 0.683 | 0.721 (0.692-0.748) |
| Splink, name and sex, 5 levels | 0.422 (0.392-0.453) | 0.580 | 0.679 (0.649-0.707) |

Test split, corrected neutral tie-break, one run per method (7 Dec 2026, approved by the user). Same protocol: first 1,000 test queries with a findable answer. 95% Wilson intervals; they do not account for pairing.

- The ranking on test with the neutral tie-break matches dev: CPIMS-style best at @1 and @10; the alignment score and the name and sex score are close; Splink is lowest at @1.
- The 5-level Splink setting and the alignment score's comparison with the score were chosen under the leak; they are reported as measured here, not as confirmed.


## Paired test: CPIMS-style vs name and sex score, dev split (7 Dec 2026, corrected tie-break)
Same 1,000 dev queries. Per query: hit or miss for each method. Exact McNemar test (two-sided) on the discordant queries; difference with a 95% bootstrap interval (2,000 resamples of queries, seed 1).

| K | CPIMS-style | Score | Only CPIMS hit | Only score hit | McNemar p | Difference (95% bootstrap) |
|---|---|---|---|---|---|---|
| @1 | 0.624 | 0.598 | 93 | 67 | 0.048 | +0.026 (0.000 to 0.050) |
| @10 | 0.765 | 0.711 | 101 | 47 | < 0.001 | +0.054 (0.030 to 0.077) |

- At @10 the CPIMS-style method is clearly better on dev.
- At @1 the difference is small and its interval reaches zero; p = 0.048 with one comparison, and the question was chosen after the results. Treat it as suggestive.
- Dev only. The test split was not used for this comparison.


## Paired test: alignment score vs CPIMS-style, dev split (7 Dec 2026, corrected tie-break)
Same 1,000 dev queries; exact McNemar test; difference (alignment minus CPIMS-style) with a 95% bootstrap interval.

| K | Alignment | CPIMS-style | Only alignment hit | Only CPIMS hit | McNemar p | Difference (95% bootstrap) |
|---|---|---|---|---|---|---|
| @1 | 0.604 | 0.624 | 63 | 83 | 0.116 | -0.020 (-0.044 to +0.004) |
| @10 | 0.718 | 0.765 | 44 | 91 | < 0.001 | -0.047 (-0.070 to -0.023) |

- At @10 the CPIMS-style method is better than the alignment score on dev.
- At @1 the difference is not established (p = 0.12).
- The alignment score is not better than CPIMS-style on dev; this does not depend on the test split.


## Paired tests on the held-out test split (7 Dec 2026, approved, one run each, corrected tie-break)
Same protocol as dev. McNemar exact (two-sided); bootstrap 95% interval for the difference.

| Comparison | K | Method A | Method B | Only A hit | Only B hit | p | Difference (95%) |
|---|---|---|---|---|---|---|---|
| CPIMS-style vs name and sex score | @1 | 0.625 | 0.586 | 103 | 64 | 0.003 | +0.039 (+0.013 to +0.065) |
| CPIMS-style vs name and sex score | @10 | 0.778 | 0.717 | 114 | 53 | < 0.001 | +0.061 (+0.036 to +0.087) |
| Alignment vs CPIMS-style | @1 | 0.597 | 0.625 | 69 | 97 | 0.036 | -0.028 (-0.054 to -0.004) |
| Alignment vs CPIMS-style | @10 | 0.721 | 0.778 | 44 | 101 | < 0.001 | -0.057 (-0.079 to -0.033) |

Reading:
- CPIMS-style beats the name and sex score on test at @1 and @10. At @1 this confirms the dev result, which was only suggestive (dev p = 0.048).
- CPIMS-style beats the alignment score on test at @1 and @10. At @1 the dev result (p = 0.12) was not significant; on test it is (p = 0.036). The two splits disagree on this point, so the @1 comparison with the alignment score is still not settled.
- The test split was used once per comparison. No further looks.
