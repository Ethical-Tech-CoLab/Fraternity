# NameBridge: decisions for the professor (brief, 12 Dec 2026)

For Prof. Yorke Rhodes. Answers are wanted by Monday 14 Dec 2026 (week 9). One item needs your answer (item 1). One is an optional sign-off (item 2). The student has already decided the rest, listed below for information.

**Where we are.** Synthetic data only. Release v0.1 is tagged (503 name edges: 67 reviewed, 7 deprecated, 429 proposed). On the dev split the best method reaches recall@20 of 0.80 (0.804) against a target of 0.95, so no method meets the target (`docs/EVALUATION_REPORT_v0.1_DRAFT.md`).

## Item for the professor

### 1. Written confirmation of the age rule (G10), and whether it is filed

- **Question:** Do you confirm in writing that an age from an AI model or from an intake estimate stays low confidence until a document or other proof is seen, and can that confirmation be filed?
- **Why it matters:** The rule was reported to us by the user on 7 Dec. The repository holds no written reply. The benchmark treats birth years as exact, and the look-alike rule uses birth-year gaps of 3 or more years, so the answer decides what is regenerated.
- **Options:**
  - A. A written reply by email, which the student files in `docs/` with its date.
  - B. Confirmation at a meeting, recorded the same day in `docs/RESEARCH_LOG.md` as an informal record.
  - C. No written confirmation. The rule stands as reported on 7 Dec.
- **Default in use:** the 7 Dec rule as reported. Ages are held at low confidence, no score uses age, and the benchmark keeps exact years.
- **If the answer changes:** the benchmark is regenerated and re-frozen with a new `FREEZE.json`, the realism checks are rerun, the review page and look-alike rule are updated, and the 300-pair check is redone on new pairs.

## Optional: sign-off of the evaluation report v0.1

- **Question (optional):** Do you sign off the evaluation report v0.1 as final, with the limits it states?
- **Why it matters:** The student marked the report "final" on 12 Dec. No professor sign-off is recorded. Sections 5, 7 and 8 depend on items 1, 2 and 5.
- **Options:**
  - A. Sign off now, as written.
  - B. Sign off with changes to the look-alike and age wording, following your answers to items 1 and 2. The numbers do not change.
  - C. Keep the report as a draft until items 1, 2 and 5 are answered.
- **Default in use:** the report stands as "final" in the repository, with no professor sign-off recorded.
- **If the answer changes:** B changes only text (sections 5, 7, 8). C returns the report to draft status; the release note refers to it.


## Already decided (for information, no answer needed)

- **Look-alike pairs (13 same-name pairs):** reported as their own group, not counted as right or wrong in the headline numbers (user, 23 Nov; `docs/BENCHMARK_PROTOCOL.md` §5). Agreement: 1 of 13 in the 7 Dec check.
- **Province:** a difference counts only as far as it is validated; confidence starts low and rises with validation (user, 7 Dec; `docs/DECISIONS_OPEN.md`). Province is not reported on test. The region-rule option is not being brought to the professor.
- **Release v0.1:** approved and tagged by the user on 12 Dec, 503 name edges released as they are, with the counts stated. The web cross-check covers all 429 proposed edges: 174 supports, 227 partly, 28 not found, 0 contradicts (`docs/CROSSCHECK_*_2026-12-12.md`). Tag `v0.1` should not be moved again.
- **3 Dec (user):** Muslim-name spelling variants included for now; the final decision to publish is the user's. No religion data captured or shown. G4 (error costs) resolved by the user; no professor approval requested.
- **9 Nov (user):** name-change notices read for aggregate patterns only (G8, overridden).
- **12 Dec (user):** Muslim-name spelling variants published without a religion label. Given-name export: a form is exported only if attested in two or more independent translations (38 forms in 9 groups). Religion labels removed from identifiers; the internal benchmark label renamed (verified label-only). Public history rewritten, backup kept outside the repository.
- **Splink with labelled m:** run once on the held-out test split with the user's approval (12 Dec): recall@1 0.537, against 0.625 for the CPIMS-style method on test.
- **Professor decisions already recorded:** G1 (scope), G2 (governments and law enforcement not users), G3 (no IRB review for public lists), G5 (name-change rule), G7 (open source, no sale), G9 (corpus size, 16 Nov).

## For information

- The benchmark seed change (3 Dec), the history rewrite and the label rename (12 Dec) are recorded in `docs/RESEARCH_LOG.md`.
- The repository is public. Clones made before the rewrite still hold the old history.
