# NameBridge — decisions needed from the professor (brief, 3 Dec 2026)

## Background (for a quick reminder)

- **What NameBridge is:** a research prototype for finding relatives across borders in the Great Lakes refugee corridor (Burundi, Rwanda, DR Congo, with the Dzaleka camp in Malawi as the focus). A caseworker records a name as it was written or heard; the system proposes possible matches with the evidence for each, and a person decides. It never confirms a match on a name alone.
- **Where it comes from:** the NYU independent study with Prof. Yorke Rhodes. The earlier situation research on refugee camps is in `CONCEPT.md` and `docs/DZALEKA_SITUATION_RESEARCH.md`. The work this semester is the NameBridge concept (`docs/CONCEPT-IDEA.md`) and its timetable (`docs/TIMETABLE.md`).
- **Data this semester:** synthetic only. People, families and records are invented by a generator, using naming patterns from public sources. No real person's record is used (`docs/SCOPE.md` §4).
- **The benchmark:** a synthetic world of about 31,000 invented people and 88,000 records, with 18,000 search queries, used to measure the system. It is frozen (seed 20261124), and it passed its realism checks.
- **Look-alike pairs:** two different invented people who share a name or sound alike. They are the hardest case, because a name alone cannot separate them.
- **Gates (G1–G10):** decisions that only the professor can make, which block some work until he answers. The full table is in `TIMETABLE.md`.
- **Where we are (week 7 of 9):** the access controls, the audit log, the name-only baseline, the sound comparison, the IPA check, the decision corrections and the pair view are built and tested on synthetic data (276 tests pass). The sound comparison did not beat spelling on the benchmark. The 300-pair human check was done once (23 Nov) and redone on a new set (3 Dec), which is still waiting for an answer.

## 1. Age and birth year (G10, new, 3 Dec)
- **Problem:** many adults do not know their exact birth year. Our benchmark and review page treat it as exact. A rule in the look-alike design depended on it.
- **Proposal (from the student, for the professor to decide):** exact age if known; a document as an optional extra; otherwise an approximate age or a range the person accepts, with the intake worker's estimate marked as an estimate. Matching compares ranges.
- **What we did:** nothing changed in code or data. The 300-pair check is paused.
- **We need:** accept or change the rule. If accepted, the benchmark is regenerated, re-frozen and re-checked by a human.

## 2. Look-alike pairs (DECISIONS_OPEN, due 7–11 Dec)
- Human check of the first set: 12.5% agreement on the look-alike pairs, because the "different" label depends on hidden IDs.
- **Redo, already built:** the look-alike pairs now differ on something a caseworker can see (another province, a changed name or sex, or birth years 3+ apart for homonyms). A new 300-pair check on this set is ready and unanswered: https://claude.ai/artifact/Pc1vSb23Nb9G3ACpf4eyWs (commit `1ff726c`; frozen seed 20261124).
- **Caveat:** the "birth years 3+ apart" rule depends on exact birth years, which is item 1 (G10). So the redo should wait for item 1, or the page should be answered with that limit in mind.
- **Options:** (a) report look-alikes as a separate stratum, not counted as right or wrong, and do not use the new check; (b) answer the new check after item 1 is decided.
- **We need:** the reporting rule for the v0.1 report, and your view on whether to use the redo.

## 3. Error costs (G4): how bad is each kind of mistake?
- **What it is:** the system can make two kinds of mistake: missing a real relative, or wrongly linking two people. We need a ratio between them and a minimum accuracy.
- **What we use now:** the ratios we chose on 26 Oct, until you answer. A change means regenerating the benchmark.
- **Status:** decided by you on 23 Nov 2026 (the 26 Oct ratios are kept, `RESEARCH_LOG.md`). Not yet approved by the professor. No change is requested here; the professor's approval is pending.

## 4. "When in doubt, stop" (23 Nov)
- **What it is:** a rule in the code: if the evidence is not strong, the system stops and a person decides. A child is never confirmed on names alone.
- **Status:** requested by you on 23 Nov 2026 and implemented in `decision.py`, with tests. Thresholds are set by the caller, not in the code. No change is requested here.

## 5. Legal check for Muslim names
- **What it is:** whether these names may enter the database at all (religion is sensitive data).
- **What we need:** an answer by 7 Dec. If there is no answer by 14–18 Dec, they stay out of v0.1.

## 6. Frozen seed (for information)
- The benchmark uses a fixed random seed. The first seed failed one check, so we used the next one, under a rule we wrote before running it. Nothing else to decide.

## 7. Dependencies for the baseline
- **What it is:** the project uses only Python's built-in tools. Two planned pieces may need an outside library: Double Metaphone (a phonetic matching method) and Splink (probabilistic linkage).
- **What we need:** yes or no to outside libraries for the research version. Our suggestion: built-in tools for the core, an outside library only for the comparison baseline.

## For information: how access works (built 3 Dec)
- Reviewers see a minimum view of each case. Sensitive fields open one at a time, for a caseworker, with a written reason, and every opening is logged. `read` returns only the minimum view.
- **We need:** nothing, unless you want a different rule.

A timeline of everything done so far is in `docs/TIMELINE_SO_FAR.md`.
