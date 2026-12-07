# Week 8: methods on the same 1,000 dev queries (7 Dec 2026)

Run on the frozen benchmark (seed 20261124), dev split, the first 1,000 queries with a findable answer (16,058 dev records in the pool). Same queries for every method. Recall@K: the sought person appears in the top K. Numbers are from the run, not rounded up.

| Method | Fields used | @1 | @5 | @10 | @20 | Status |
| --- | --- | --- | --- | --- | --- | --- |
| Name-only (Jaro-Winkler, token blocking) | name | 0.575 | 0.666 | 0.697 | 0.743 | ✔ run |
| CPIMS+-style (Double Metaphone, field boosts) | name | 0.630 | 0.739 | 0.774 | 0.812 | ✔ run |
| Probabilistic score (name and sex) | name, sex | 0.594 | 0.677 | 0.707 | 0.751 | ✔ run |
| Probabilistic score with sound layer | name, sex, sound | 0.597 | 0.678 | 0.707 | 0.751 | ✔ run |
| Splink, name and sex | name, sex | 0.31 (range 0.31-0.56 over runs) | 0.50-0.53 | 0.62-0.65 | 0.71-0.72 | ⚠ **not valid yet** (see below) |
| Splink, name, sex and province | name, sex, province (low confidence) | 0.462 | 0.631 | 0.701 | 0.775 | ⚠ **not valid yet** (see below) |

## Reading
- The CPIMS+-style method (Double Metaphone codes) is the best of the runs that are valid today, at every K.
- The probabilistic score is slightly above name-only, with sex included. The sound layer adds 0.003 at @1: within noise for 1,000 queries; not a finding.
- Province, when added in Splink, raises @1 from 0.357 to 0.462. Province is a low-confidence field (see `REGION_TABLE_STATUS.md`), so this gain is reported as low confidence and is not a result on its own.

## Why the Splink rows are not valid
- **Not reproducible.** The same configuration gave recall@1 from 0.31 to 0.56 across runs. The first cause was the random sample for the u estimate, which had no seed; it is now fixed (`splink_eval.py`, seed 20261124). A small variation remains (0.308 and 0.314 in two seeded runs), not yet explained.
- **Coarse name levels.** The name comparison has only two levels (similarity at or above 0.9, and at or above 0.7). Spelling variants below 0.7 fall to the lowest level, which carries a large penalty (weight about -33), so Splink cannot tell them apart. The score uses the continuous similarity and the sound layer, so it does not have this problem.
- **Ties.** Many candidates share the top weight (40 tied in one query). The score breaks ties by similarity; Splink does not, so the order among tied candidates is arbitrary.
- **Finer levels did not settle it.** With five levels (0.95 to 0.6) recall@1 was 0.519 in one run, and with two levels 0.563 in another, both unseeded. Not conclusive; see the next step.
- Splink without province (0.357 @1) is far below the probabilistic score on the same fields (0.594 @1). The two should be close, since they use the same name and sex. The gap points to a setup error (blocking, term-frequency settings or the m and u estimates), not to a property of Splink.
- The Splink rows are kept as a warning. They are not compared with the other methods until the gap is explained.
- Next step: make the Splink runs reproducible (find the remaining variation), then compare the name levels and tie-breaking on the dev split. Any change to the comparison made after seeing dev results is marked as tuned on dev, and its final number must be confirmed on the held-out test split.

## Limits
- Dev split only, 1,000 queries: a difference of about 0.02 in recall@1 is not clearly beyond chance.
- Synthetic benchmark; no age or birth year is used by any method (G10 open).
- No method has been run on real corpus data.
