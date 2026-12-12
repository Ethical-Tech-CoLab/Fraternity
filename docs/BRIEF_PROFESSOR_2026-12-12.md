# NameBridge: decisions for the professor (brief, 12 Dec 2026)

For Prof. Yorke Rhodes. Answers are wanted by Monday 14 Dec 2026 (week 9). No item blocks the work. The one optional request is the sign-off of the report (below). The rest is listed as decided, for information.

**Where we are.** Synthetic data only. Release v0.1 is tagged (503 name edges: 67 reviewed, 7 deprecated, 429 proposed). On the dev split the best method reaches recall@20 of 0.80 (0.804) against a target of 0.95, so no method meets the target (`docs/EVALUATION_REPORT_v0.1_DRAFT.md`).

## Items for the professor

None are blocking. The G10 age rule was decided by the professor on Monday 7 Dec (as reported by the student): an estimate is always low confidence unless another confirmation, such as a document, supports it. The written record is still to be filed (`docs/TIMETABLE.md`, gate G10).

## Optional: sign-off of the evaluation report v0.1 (item A)

- **Question (optional):** Do you sign off the evaluation report v0.1 as final, with the limits it states?
- **Why it matters:** The student marked the report "final" on 12 Dec. No professor sign-off is recorded. Sections 5, 7 and 8 depend on items 1, 2 and 5.
- **Options:**
  - A. Sign off now, as written.
  - B. Sign off with changes to the look-alike and age wording, following your answers to items 1 and 2. The numbers do not change.
  - C. Keep the report as a draft until items 1, 2 and 5 are answered.
- **Default in use:** the report stands as "final" in the repository, with no professor sign-off recorded.
- **If the answer changes:** B changes only text (sections 5, 7, 8). C returns the report to draft status; the release note refers to it.


## Already decided (for information, no answer needed)

- **Age rule (G10), decided by the professor on Monday 7 Dec (as reported by the student):** an AI or intake estimate is always low confidence unless another confirmation, such as a document, supports it. The written record is still to be filed.
- **Look-alike pairs (13 same-name pairs):** reported as their own group, not counted as right or wrong in the headline numbers (user, 23 Nov; `docs/BENCHMARK_PROTOCOL.md` §5). Agreement: 1 of 13 in the 7 Dec check.
- **Province:** a difference counts only as far as it is validated; confidence starts low and rises with validation (user, 7 Dec; `docs/DECISIONS_OPEN.md`). Province is not reported on test. The region-rule option is not being brought to the professor.
- **Release v0.1:** approved and tagged by the user on 12 Dec, 503 name edges released as they are, with the counts stated. The web cross-check covers all 429 proposed edges: 174 supports, 227 partly, 28 not found, 0 contradicts (`docs/CROSSCHECK_*_2026-12-12.md`). Tag `v0.1` should not be moved again.
- **3 Dec (user):** Muslim-name spelling variants included for now; the final decision to publish is the user's. No religion data captured or shown. G4 (error costs) resolved by the user; no professor approval requested.
- **9 Nov (user):** name-change notices read for aggregate patterns only (G8, overridden).
- **12 Dec (user):** Muslim-name spelling variants published without a religion label. Given-name export: a form is exported only if attested in two or more independent translations (38 forms in 9 groups). Religion labels removed from identifiers; the internal benchmark label renamed (verified label-only). Public history rewritten, backup kept outside the repository.
- **Splink with labelled m:** run once on the held-out test split with the user's approval (12 Dec): recall@1 0.537, against 0.625 for the CPIMS-style method on test.
- **Professor decisions already recorded:** G1 (scope), G2 (governments and law enforcement not users), G3 (no IRB review for public lists), G5 (name-change rule), G7 (open source, no sale), G9 (corpus size, 16 Nov).

## For information

- The semester summary is in `docs/SEMESTER_SUMMARY_2026-12-14.md`.

- The benchmark seed change (3 Dec), the history rewrite and the label rename (12 Dec) are recorded in `docs/RESEARCH_LOG.md`.
- The repository is public. Clones made before the rewrite still hold the old history.
