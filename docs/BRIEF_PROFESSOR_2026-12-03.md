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

## 2. Look-alike pairs (due 7–11 Dec)
- **What it is:** pairs of two different people who look alike in the records. They are the hard case, because a name alone cannot separate them.
- **What we found:** most look-alike pairs differ only by province (59 of 60), and only 13 have the same name. A different province is a weak clue: a person may not know the province, may give a neighbouring one, a misspelled one, or one from another period.
- **Proposal (user, 3 Dec):** a different province counts as a visible difference only when the two regions are far apart (e.g. north and south of the DR Congo). Never for a misspelled, neighbouring or guessed province. Records flagged for a place or nationality error do not count as evidence.
- **Effect:** with that rule, only a small part of the set would count (in Rwanda, 6 of 22 pairs). For Burundi and the DR Congo there is no official region table yet.
- **What we need:** (a) which difference counts: opposite sides of the country, or a different large region; (b) whether to build an official region table for each country first; (c) confirm that flagged records do not count. The reporting also needs a decision: a separate group, with the 13 same-name pairs reported on their own.
- **Status:** the 300-pair check is being redone by the user, in parallel.

**Status (7 Dec 2026): deferred.** The decision waits until the structure exists: (1) an official region table for Rwanda, Burundi and DR Congo, with sources; (2) a record flag for place or nationality errors, honoured by the rule; (3) the rule implemented and tested, so the decision can be tested on data. Nothing is decided by the professor for now.


## 3. Error costs (G4): how bad is each kind of mistake? (decided by you, 23 Nov)
- **What it is:** the system can make two kinds of mistake: missing a real relative, or wrongly linking two people. We need a ratio between them and a minimum accuracy.
- **What we use now:** the ratios we chose on 26 Oct, until you answer. A change means regenerating the benchmark.
- **Status:** resolved (3 Dec 2026): the 26 Oct ratios are kept. No action needed from the professor.

## 4. "When in doubt, stop" (23 Nov)
- **What it is:** a rule in the code: if the evidence is not strong, the system stops and a person decides. A child is never confirmed on names alone.
- **Status:** requested by you on 23 Nov 2026 and implemented in `decision.py`, with tests. Thresholds are set by the caller, not in the code. No change is requested here.

## 5. Muslim names (decided by the user, 3 Dec)
- **Decided:** the spelling variants are included for now; the final decision to keep them is made before publication, by the user. The project does not capture or show religion data, and hides it if it appears in a source. No legal advice is being taken.

## 6. Dependencies for the baseline
- **What it is:** the project uses only Python's built-in tools. Two planned pieces may need an outside library: Double Metaphone (a phonetic matching method) and Splink (probabilistic linkage).
- **What we need:** yes or no to outside libraries for the research version. Our suggestion: built-in tools for the core, an outside library only for the comparison baseline.

A timeline of everything done so far is in `docs/TIMELINE_SO_FAR.md`.

## Update (7 Dec 2026): the professor's answers, as reported by the user
1. **Age (G10):** an AI-model or estimated age is always low confidence; a document or other proof raises it.
2. **Province and confidence:** confidence starts low and rises with validation; Splink is the tool.
3. **Dependencies:** Splink and Double Metaphone approved; implementation starts now.

## New result for the professor (7 Dec 2026)
The 300-pair check on the redone set is finished (the user is the reviewer, with aids on screen). Same person 96%, relatives 100%. **Look-alike pairs 25%; of the 13 with the same name, 1 agrees** (11 said "same person"). So the province difference did not make the hard cases easy to separate.
**Question:** for the report, do you accept treating look-alike pairs as "not verifiable from the record" (not counted as right or wrong), with the same-name pairs reported separately? Or should the province rule be decided first?

