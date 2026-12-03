# Decisions Making: decisions still open

*NameBridge · NYU independent study. Updated 3 Dec 2026. Only the questions still open are listed here; decided items are struck through at the end. Summary for the meeting: `docs/BRIEF_PROFESSOR_2026-12-03.md`.*

| Decision | What it changes | Needed by | Default if undecided |
| --- | --- | --- | --- |
| **Look-alike pairs** (redo under way, 3 Dec; the province rule goes to the professor, with the user's caveats) | How the hard-negative pairs are reported, and whether to answer the redo (300 pairs, visible difference: `Pc1vSb23Nb9G3ACpf4eyWs`) | **Before the week 8 results (7–11 Dec)**; the redo waits for G10 | Separate stratum, "not verifiable from the record", not counted as correct or wrong (`BENCHMARK_PROTOCOL.md` §5). The redo is not answered |
| **Age and birth year** (G10, new, 3 Dec) | How ages are recorded and compared; the look-alike rule, the review page and the benchmark (`TIMETABLE.md`, G10). It also blocks the redo above | Before the next human check or any new freeze | The benchmark keeps exact years, and the report states that limit |
| **Dependencies** (new, 3 Dec) | Whether an external library (Double Metaphone, Splink) may be used for the research version | Before week 8 | The project stays on the standard library; CPIMS+ and Splink are not built |

---

## Look-alike pairs — how do we report them? (new, 23 Nov)

Hard negatives are pairs built to look like another family: same origin, same or similar name, birth years close. Their gold label is "different people". In the human check (300 pairs, dev split), the reviewer agreed with that label on **12.5%** of the decided look-alike pairs (7 agree, 49 disagree). Across the 60 look-alike pairs, 56 share the same name, 55 the same sex, and 58 the same claimed origin. The label depends on hidden person ids that a caseworker cannot see, so it cannot be checked from the records. Every other stratum agreed well (same person 99%, relatives 98%, request vs record 100%).

We tried a fix that would make look-alikes differ on a visible field. It changes the whole benchmark sample, so it would need the 300 pairs answered again. We have not done that.

**Decided by the user (23 Nov), for your confirmation:** report look-alikes as a separate stratum marked "not verifiable from the record". They are not counted as correct or wrong in the headline metrics. Every other stratum is reported as before.

> **For the professor: do you accept this reporting rule for the v0.1 benchmark report, or do you want the look-alike pairs rebuilt with a visible difference (which means a new sample and a new human check)?**

*Also for information:* the frozen sets (commit 63a40e9) passed all nine realism checks under the original rule. A change to the look-alike generator was prepared and set aside, because it would need the new human check.

---

**Finding (3 Dec 2026), on the new 300-pair set (`build/benchmark/human_check_current`, key and pairs):** the 60 look-alike pairs were checked field by field:
- the **province of origin is different in 59 of 60**, so most pairs can be told apart by province alone;
- the **name is the same in only 13**; the others have similar but not identical names;
- the **sex is the same in 52**;
- **no pair differs only by birth year**. So the birth-year question (G10) does not drive this set.

**Why this matters:** a reviewer who sees a different province will probably mark the pair "different" without checking the names. High agreement would then show that the cue is easy, not that the system tells real look-alikes apart. The result we need is agreement on the **13 pairs with the same name**, which are the hard cases.

**What the professor decides:** (a) whether a different province counts as a visible difference for these pairs; (b) how to report the redo: a separate stratum, with the same-name pairs reported on their own.

**Proposal from the user (3 Dec 2026):** a different province counts as a visible difference only when the two regions are far apart (e.g. north and south of the DR Congo), never for a misspelled, neighbouring or guessed province.

**What the data shows (3 Dec 2026):**
- Province names are not standardised across records. None of the 59 different-province pairs differs only by case or accents.
- The generator sometimes replaces a province with another from the place list (record flag `place:other_period`), and sometimes a person's declared origin differs from the real one (`false_nationality`), so a Rwandan province can appear on a Burundian record. Both are simulated errors; the rule must not count them as evidence.
- Of the 60 look-alike pairs, 22 have both provinces in Rwanda. Only 6 of those lie on opposite sides (north–south or east–west); 16 are neighbouring. For Burundi and the DR Congo there is no sourced region table, so distance cannot be measured yet.

**Consequence:** with a "far apart" rule, most look-alike pairs would lose their visible difference, and only a small part of the set would count.

**Decisions needed from the professor:** (a) which difference counts: opposite sides of the country, or a different large region; (b) whether to build a region table for each country from official sources first; (c) confirm that records flagged with a place or nationality error do not count as evidence.

**Suggestion (student):** use official regions, leave out error-flagged records, and keep the separate-stratum report.


## Age and birth year — how do we record and compare it? (new, 3 Dec 2026, from the user)

Many people do not know their exact date of birth, and an approximate or heaped age is common (`RESEARCH_LOG.md`, 3 Dec 2026). The benchmark and the review page currently treat birth years as exact.

**Proposed by the user (3 Dec 2026):**
1. If the person knows their exact age or date of birth, record it. This is the best case.
2. A document (birth certificate, registration card, church record) is welcome as a complement, but never required.
3. If the person does not know, ask for an approximate age, or ask them to accept a range. If they cannot do that, the intake worker estimates a range and records that it is an estimate.
4. Matching compares ranges, not exact years. A birth-year gap is not treated as evidence that two people are different.

**Consequences if accepted:** the look-alike rule in the benchmark (birth years 3+ apart) changes; the review page shows ages as ranges; the records generator models adult age error (not only rounding); `INTAKE_GUIDE.md` and the schema change.

> **For the professor:** do you accept this intake and comparison rule for NameBridge? Should the benchmark be changed to match it (which means a new freeze and a new human check), or should the report state the limit and keep the current benchmark?


## Dependencies — may the research version use external libraries? (new, 3 Dec 2026)

So far NameBridge uses only the Python standard library. Two pieces of the plan need more:
- the **CPIMS+-style baseline** (Double Metaphone, field boosts): we can write Double Metaphone ourselves (about 300 lines, with tests) or use an existing library;
- the **week 8 evaluation** (Splink, probabilistic linkage), or an equivalent we write ourselves.

**Options:** (a) standard library only: we write what we need, slower, fewer risks of a changing dependency; (b) an existing open-source library, pinned to a version, recorded in the licence register; (c) both: the standard library for the core, a library only for the comparison baseline.

> **For the professor:** may we use an external open-source library for the research version, and if so, which ones? Our recommendation is (c).

---

## Resolved (struck through; kept for the record)

### ~~G4 — Cost of errors~~
*Resolved by the user (23 Nov 2026; considered resolved on 3 Dec 2026, no professor approval needed): the 26 Oct ratios are kept (search missed : wrong = 10 : 1, recall ≥ 0.95; adult wrong : missed = 10 : 1, precision ≥ 0.99; child 100 : 1, precision ≥ 0.999). Not approved by the professor, who was asked to study the reverse stress atlas. Detail: `G4_REVERSE_STRESS.md`, `RESEARCH_LOG.md` (23 Nov).*

### ~~Legal check — may Muslim names enter the graph?~~
*Decided by the user (3 Dec 2026): Muslim names are included for now. Before publication (v0.1 or later), the user decides again whether they stay. Decision (user, 3 Dec 2026): no legal advice is being taken; the project does not capture or show religion data, and hides it if it appears in a source (`RESEARCH_LOG.md`, 3 Dec). The research summary is in `docs/LEGAL_CHECK_MUSLIM_NAMES.md`. The legal check (G5 condition 3) is still not done: it is a condition for the final publication decision, not for including the names in the work. Record: `RESEARCH_LOG.md`, 30 Nov (override) and 3 Dec.*

### ~~"When in doubt, stop" — is this the rule for every match decision?~~
*Resolved by the user (23 Nov 2026) and implemented in `namebridge/src/namebridge/decision.py`, with tests (`tests/test_decision.py`). Any status other than strong evidence stops for a person; a child is never confirmed on names alone. Thresholds are set by the caller.*
