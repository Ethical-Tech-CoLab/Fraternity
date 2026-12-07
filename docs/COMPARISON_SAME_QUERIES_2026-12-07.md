# Same-denominator comparison (7 Dec 2026)

All methods on the **same 1,000 dev queries** (first 1,000 queries with a findable answer in the dev pool). A miss counts as a miss for every method. Source: `namebridge/build/common_1000.json`. Parameters from the train split only; no age or birth year.

| Method | recall@1 | recall@5 | recall@10 | recall@20 |
|---|---|---|---|---|
| Jaro-Winkler (token pool) | 0.575 | 0.666 | 0.697 | 0.743 |
| Name and sex score | 0.594 | 0.677 | 0.707 | 0.751 |
| Name, sex and sound score | 0.597 | 0.678 | 0.707 | 0.751 |
| Sound alone (one reading) | 0.582 | 0.664 | 0.688 | 0.721 |
| CPIMS-style, Double Metaphone | 0.641 | 0.737 | 0.777 | 0.814 |
| Splink, with province | 0.601 | 0.693 | 0.724 | 0.771 |
| Splink, without province | 0.570 | 0.651 | 0.701 | 0.753 |
| Spelling-tolerant blocking, token-first ranking (2 letters) | 0.658 | 0.751 | 0.779 | 0.823 |

Reading: the CPIMS-style Double Metaphone baseline is the best on this set at every K. The Splink model with province is second at rank 1 after the Double Metaphone baseline; Splink without province is not better than the simple Jaro-Winkler at rank 1. The sound comparison alone is below spelling.

Limits: synthetic data; sound results partly circular; the Splink model uses EM on the train split with a simple two-rule blocking; not tuned on dev.

## Addendum (7 Dec 2026): spelling tolerance
Exact token blocking misses true matches whose spelling differs by 1–2 letters: 48 of the 1,000 queries had no shared token, but a token within 2 letters (`namebridge/src/namebridge/fuzzy.py`). The spelling-tolerant method adds those candidates. Ranking by Jaro-Winkler alone over the larger pool lost recall (@20 0.716), because similar distractors compete; ranking by exact tokens first, then near tokens, recovers it (@20 0.823, @1 0.658). The near-token weight (0.6) was set before the first run and not tuned. Evaluation: `namebridge/src/namebridge/benchmark/spelling_eval.py`.

### Letter tolerance: 0, 2 or 3 letters (same 1,000 dev queries)
| Letter changes allowed | recall@1 | recall@5 | recall@10 | recall@20 |
|---|---|---|---|---|
| 0 (exact tokens, token-first ranking) | 0.638 | 0.727 | 0.752 | 0.797 |
| 1 | 0.666 | 0.752 | 0.781 | 0.825 |
| 2 | 0.658 | 0.750 | 0.778 | 0.823 |
| 3 | 0.659 | 0.737 | 0.764 | 0.803 |

Reading: 1 letter is marginally the best (about 8 queries above 2 letters, within the noise of 1,000 queries). 2 letters is almost as good and covers the real variations the investigator named (for example, Maryah from Mariah: two letters). 3 letters adds more similar but wrong candidates, and recall@20 falls back. Recommendation: keep 2 letters, because it covers more real spellings for a small cost; 1 letter is the alternative if false candidates matter more.
