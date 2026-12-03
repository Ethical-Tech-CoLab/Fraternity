# Decisions Making: decisions still open

*NameBridge · NYU independent study. Updated 3 Dec 2026. Only the questions still open are listed here; decided items are struck through at the end. Summary for the meeting: `docs/BRIEF_PROFESSOR_2026-12-03.md`.*

| Decision | What it changes | Needed by | Default if undecided |
| --- | --- | --- | --- |
| **Look-alike pairs** (new, 23 Nov; redo ready 3 Dec) | How the hard-negative pairs are reported, and whether to answer the redo (300 pairs, visible difference: `Pc1vSb23Nb9G3ACpf4eyWs`) | **Before the week 8 results (7–11 Dec)**; the redo waits for G10 | Separate stratum, "not verifiable from the record", not counted as correct or wrong (`BENCHMARK_PROTOCOL.md` §5). The redo is not answered |
| **Age and birth year** (G10, new, 3 Dec) | How ages are recorded and compared; the look-alike rule, the review page and the benchmark (`TIMETABLE.md`, G10). It also blocks the redo above | Before the next human check or any new freeze | The benchmark keeps exact years, and the report states that limit |
| **Legal check** for Muslim names | Whether those names enter the graph | **Proposed: 7 Dec** (start of week 8). The v0.1 release is 14–18 Dec. No answer by then means they stay out | Left out of v0.1 |
| **Dependencies** (new, 3 Dec) | Whether an external library (Double Metaphone, Splink) may be used for the research version | Before week 8 | The project stays on the standard library; CPIMS+ and Splink are not built |

---

## Look-alike pairs — how do we report them? (new, 23 Nov)

Hard negatives are pairs built to look like another family: same origin, same or similar name, birth years close. Their gold label is "different people". In the human check (300 pairs, dev split), the reviewer agreed with that label on **12.5%** of the decided look-alike pairs (7 agree, 49 disagree). Across the 60 look-alike pairs, 56 share the same name, 55 the same sex, and 58 the same claimed origin. The label depends on hidden person ids that a caseworker cannot see, so it cannot be checked from the records. Every other stratum agreed well (same person 99%, relatives 98%, request vs record 100%).

We tried a fix that would make look-alikes differ on a visible field. It changes the whole benchmark sample, so it would need the 300 pairs answered again. We have not done that.

**Decided by the user (23 Nov), for your confirmation:** report look-alikes as a separate stratum marked "not verifiable from the record". They are not counted as correct or wrong in the headline metrics. Every other stratum is reported as before.

> **For the professor: do you accept this reporting rule for the v0.1 benchmark report, or do you want the look-alike pairs rebuilt with a visible difference (which means a new sample and a new human check)?**

*Also for information:* the frozen sets (commit 63a40e9) passed all nine realism checks under the original rule. A change to the look-alike generator was prepared and set aside, because it would need the new human check.

---


## Legal check — May Muslim names enter the graph? (no deadline)

*16 Nov 2026: the professor will answer later, after researching it further.*

*30 Nov 2026: the user has advanced this work (`RESEARCH_LOG.md`, 30 Nov override), based on the professor's conditional remark, relayed and not in writing: he would suggest advancing if the names are approved and can be called back. The legal check is still open, and nothing is published until the user decides.*

Many people in the corridor carry Muslim names (Hassan / Hasani, Fatuma / Fatima, Juma). A list of such names can reveal religion, which is sensitive data under Malawi's Data Protection Act. When the professor allowed the restricted name-change layer (G5), one condition was a legal check before religion-linked names are used.

*Proposed deadline: a decision by 7 Dec lets the check finish before the v0.1 release (14–18 Dec). Otherwise the names stay out, and the release note says so.*

> **Who does that legal check, and when?**

- **A check this semester**: by NYU or a contact the professor names.
- **After the semester** *(default if undecided)*: Muslim names stay out of v0.1; the gap is stated in the release note.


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
*Resolved by the user (23 Nov 2026): the 26 Oct ratios are kept (search missed : wrong = 10 : 1, recall ≥ 0.95; adult wrong : missed = 10 : 1, precision ≥ 0.99; child 100 : 1, precision ≥ 0.999). Not approved by the professor, who was asked to study the reverse stress atlas. Detail: `G4_REVERSE_STRESS.md`, `RESEARCH_LOG.md` (23 Nov).*

### ~~"When in doubt, stop" — is this the rule for every match decision?~~
*Resolved by the user (23 Nov 2026) and implemented in `namebridge/src/namebridge/decision.py`, with tests (`tests/test_decision.py`). Any status other than strong evidence stops for a person; a child is never confirmed on names alone. Thresholds are set by the caller.*
