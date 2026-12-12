# NameBridge: decisions needed from the professor (brief, 12 Dec 2026)

For Prof. Yorke Rhodes. Answers are needed by Monday 14 Dec 2026 (week 9). Five professor items are open. Each has a default that the student is using, so no item blocks the work, but an answer may change what must be redone.

**Where we are.** Synthetic data only. Release v0.1 is tagged (503 name edges: 67 reviewed, 7 deprecated, 429 proposed). On the dev split the best method reaches recall@20 of 0.81 against a target of 0.95, so no method meets the target (`docs/EVALUATION_REPORT_v0.1_DRAFT.md`).

## Open items for the professor

### 1. The 13 same-name look-alike pairs: how to report them

- **Question:** Do you accept that the 13 look-alike pairs that share a name are reported as their own group, marked "not verifiable from the record", and not counted as right or wrong in the headline numbers?
- **Why it matters:** In the redone 300-pair check (7 Dec), the reviewer answered "same person" for 11 of the 13 same-name pairs, agreed with the gold label for 1, and was unsure about 1. Counting these pairs either way moves the headline numbers.
- **Options:**
  - A. Own group, not counted in the headline. The counts and the 1-of-13 agreement are shown.
  - B. Own group with its own agreement figure in a separate line, headline unchanged.
  - C. Leave the 13 pairs out of the reported metrics and state this as a limit.
- **Default in use:** A (user decision, 23 Nov 2026; `docs/BENCHMARK_PROTOCOL.md` §5). You have not confirmed it yet.
- **If the answer changes:** A to B changes the report text and one table (evaluation report §5, §7). A to C means recomputing the dev and test tables without these queries. No re-freeze is needed unless the gold labels change, and new labels would need a new human check.

### 2. Written confirmation of the age rule (G10), and whether it is filed

- **Question:** Do you confirm in writing that an age from an AI model or from an intake estimate stays low confidence until a document or other proof is seen, and can that confirmation be filed?
- **Why it matters:** The rule was reported to us by the user on 7 Dec. The repository holds no written reply. The benchmark treats birth years as exact, and the look-alike rule uses birth-year gaps of 3 or more years, so the answer decides what is regenerated.
- **Options:**
  - A. A written reply by email, which the student files in `docs/` with its date.
  - B. Confirmation at a meeting, recorded the same day in `docs/RESEARCH_LOG.md` as an informal record.
  - C. No written confirmation. The rule stands as reported on 7 Dec.
- **Default in use:** the 7 Dec rule as reported. Ages are held at low confidence, no score uses age, and the benchmark keeps exact years.
- **If the answer changes:** the benchmark is regenerated and re-frozen with a new `FREEZE.json`, the realism checks are rerun, the review page and look-alike rule are updated, and the 300-pair check is redone on new pairs.

### 3. Sign-off of the evaluation report v0.1

- **Question:** Do you sign off the evaluation report v0.1 as final, with the limits it states?
- **Why it matters:** The student marked the report "final" on 12 Dec. No professor sign-off is recorded. Sections 5, 7 and 8 depend on items 1, 2 and 5.
- **Options:**
  - A. Sign off now, as written.
  - B. Sign off with changes to the look-alike and age wording, following your answers to items 1 and 2. The numbers do not change.
  - C. Keep the report as a draft until items 1, 2 and 5 are answered.
- **Default in use:** the report stands as "final" in the repository, with no professor sign-off recorded.
- **If the answer changes:** B changes only text (sections 5, 7, 8). C returns the report to draft status; the release note refers to it.

### 4. Release v0.1

- **Question:** Do you accept v0.1 as the semester release (tag `v0.1`, 503 name edges as they are), or do you want it held until more edges are reviewed?
- **Why it matters:** The user approved the release on 12 Dec, and no professor approval is recorded. 429 edges are still "proposed". The cross-check of 115 of them against web sources gave 60 supports, 48 partly, 7 not found, 0 contradicts. The other 314 are not yet checked (`docs/CROSSCHECK_REMAINING_EDGES.md`).
- **Options:**
  - A. Accept the release as tagged. The release note states the counts.
  - B. Accept, and state in the release note that 429 edges are unreviewed. The tag does not change.
  - C. Hold the release. Publish a later tag (for example v0.1.1) after more review, and mark v0.1 as a pre-release.
- **Default in use:** A.
- **If the answer changes:** B changes the release note only. C needs a new tag and a new release note. Tag `v0.1` has already moved once, after the history rewrite of 12 Dec, so it should not be moved again.

### 5. Written record of the province answer (7 Dec)

- **Question:** Do you confirm in writing that a province difference counts only as far as it is validated (confidence starts low and rises with validation)? Or do you want a region rule decided now?
- **Why it matters:** `docs/TIMETABLE.md` still lists the province rule as open with you. `docs/DECISIONS_OPEN.md` records your 7 Dec answer as reported by the user. The Splink results with province depend on this (dev recall@1 0.587 with province, 0.520 without, labelled-m run).
- **Options:**
  - A. Confirm in writing. The item closes.
  - B. Decide a region rule. For example, a difference counts only between opposite sides of the country. Rwanda has 6 of 22 look-alike pairs on opposite sides. Burundi and the DR Congo have no sourced region table.
  - C. Defer to next semester. Province stays low confidence and is not reported on test.
- **Default in use:** the confidence approach, low by default. Province is not reported on test.
- **If the answer changes:** B needs a sourced region table for each country and a rerun of the Splink model with province on dev. The test split has been used once for this variant, so a test run with province needs approval from you and the user.

## Already decided by the student (for information, no answer needed)

- **3 Dec (user):** Muslim-name spelling variants are included for now. The final decision to publish them is the user's. No religion data is captured or shown, and any that appears in a source is hidden. No legal advice is being taken for this. The 26 Oct error-cost ratios (G4) are kept; the user considers G4 resolved, and no professor approval is requested. The benchmark is frozen on seed 20261124 under a pre-registered seed rule (seed 20261123 failed one realism check).
- **9 Nov (user):** the name-change notices may be read for aggregate patterns only (G8, overridden). Candidate retrieval must tolerate any single-letter edit, with sourced patterns cheaper than arbitrary edits. Negative constraints flag a candidate and never hide it. The spoken-name sources were not requested.
- **12 Dec (user):** release v0.1 approved and tagged (item 4 asks for your view). Muslim-name spelling variants published without a religion label. Given-name export: a form is exported only if attested in two or more independent translations (38 forms in 9 groups). Religion labels removed from identifiers. Public history rewritten, with a backup kept outside the repository.
- **Splink with labelled m (user):** run once on the held-out test split and approved by the user on 12 Dec. Recall@1 is 0.537, against 0.625 for the CPIMS-style method on test.

## For information (no answer needed)

- The benchmark seed change (3 Dec) and the history rewrite (12 Dec) are recorded in `docs/RESEARCH_LOG.md`. This brief gives notice of both.
- The repository is public. Clones made before the rewrite still hold the old history.
- The week 9 semester summary for you is still to be written.
