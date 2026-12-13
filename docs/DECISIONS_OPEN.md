# Decisions Making: decisions still open

*NameBridge · NYU independent study. Updated 3 Dec 2026. Only the questions still open are listed here; decided items are struck through at the end. Summary for the meeting: `docs/BRIEF_PROFESSOR_2026-12-03.md`.*

| Decision | What it changes | Needed by | Default if undecided |
| --- | --- | --- | --- |

---

## Look-alike pairs: province rule replaced by a confidence level (decided by the user, 7 Dec 2026)

The province rule will not go to the professor as a decision. Instead, every province distance carries a **confidence level**, which is low by default and is raised only by a reviewed, documented piece of evidence (`namebridge/src/namebridge/regions.py`, `REGION_TABLE_STATUS.md`). The 13 same-name pairs are still reported as a separate group; the reporting rule is in `BENCHMARK_PROTOCOL.md` §5.

## Resolved (struck through; kept for the record)
### ~~Age and birth year (G10)~~
*Answered by the professor, as reported by the user (7 Dec 2026): an age from an AI model or an estimate is always held at **low confidence**. It rises only with a document or other proof of age. The confidence level is stored with each value. Written confirmation to be filed.*

### ~~Look-alike pairs: province rule and confidence~~
*Answered by the professor, as reported by the user (7 Dec 2026): confidence starts low for any field taken from a data sample and rises with validation (the same idea as the province question: a far-apart province is evidence only once it is validated). The probabilistic model (Splink) is the tool for this. Written confirmation to be filed.*

### ~~Dependencies: Splink and Double Metaphone~~
*Approved by the professor, as reported by the user (7 Dec 2026): both are to be implemented. Licences: Splink (MIT), Metaphone package with Double Metaphone (BSD). Installed in the research environment only; the core stays on the standard library.*


### Two-stage matching and abstention (decided by the user, 12 Dec 2026)
*Decided by the user, 12 Dec 2026:* (1) Stage 1 is the tool: it produces an internal candidate list, never shown to the requester, never an identification. Abstention does not apply to this list. Stage 2 is human: a caseworker cross-checks each candidate before any link, and no contact or location is disclosed on a name score (SCOPE §4). (2) Stage 1 list size K = 20 (name-only recall@20 0.747 on dev, 0.720–0.773 by family bootstrap). (3) The stage 2 process, what counts as confirmation and the number of independent sources are **deferred to next semester**; the tool does not build them now.
*Working targets, decided by the user (12 Dec 2026): the G4 initial numbers, adults precision ≥ 0.99 and minors ≥ 0.999, applied to the final confirmed link (stage 2). The 95% figure was my mistake in a chat message and is not a project target; the 95% in the reports is same-person agreement in the human check.*

*Background (G4, user's note 12 Dec):* the user says the targets are G4 and were agreed with the professor. The record is: G4 was resolved by the user on 3 Dec 2026 (the 26 Oct ratios kept), with no recorded professor answer. G4's own numbers are **0.99 for adults and 0.999 for minors**, not 95% for adults, so the 95% figure the user gave on 12 Dec does not match G4.  The 23 Nov entry above says the 26 Oct ratios were kept without professor approval, and the 28 Oct meeting note asks for confirmation (`MEETING_2026-10-28.md` l.36). Also `EVALUATION_DRAFT.md` l.32 states adults at 0.99, not 0.95. Until a professor's answer is filed, the targets stay marked as *user-stated, not recorded as approved*.

### ~~G4 — Cost of errors~~
*Resolved by the user (23 Nov 2026; considered resolved on 3 Dec 2026, no professor approval needed): the 26 Oct ratios are kept (search missed : wrong = 10 : 1, recall ≥ 0.95; adult wrong : missed = 10 : 1, precision ≥ 0.99; child 100 : 1, precision ≥ 0.999). Not approved by the professor, who was asked to study the reverse stress atlas. Detail: `G4_REVERSE_STRESS.md`, `RESEARCH_LOG.md` (23 Nov).*

### ~~Legal check — may Muslim names enter the graph?~~
*Decided by the user (3 Dec 2026): Muslim names are included for now. Before publication (v0.1 or later), the user decides again whether they stay. Decision (user, 3 Dec 2026): no legal advice is being taken; the project does not capture or show religion data, and hides it if it appears in a source (`RESEARCH_LOG.md`, 3 Dec). The research summary is in `docs/LEGAL_CHECK_MUSLIM_NAMES.md`. The legal check (G5 condition 3) is still not done: it is a condition for the final publication decision, not for including the names in the work. Record: `RESEARCH_LOG.md`, 30 Nov (override) and 3 Dec.*

### ~~"When in doubt, stop" — is this the rule for every match decision?~~
*Resolved by the user (23 Nov 2026) and implemented in `namebridge/src/namebridge/decision.py`, with tests (`tests/test_decision.py`). Any status other than strong evidence stops for a person; a child is never confirmed on names alone. Thresholds are set by the caller.*

### Confidence register (decided by the user, 13 Dec 2026)
*Each claim about a case (name, region of origin, age, relationship) carries a level: low, medium or high. Self-stated and model-estimated claims start low. Only an independent evidence reference raises a level, and the evidence stays outside the tool. A level can fall when evidence is contested. Levels change only the order of the internal shortlist, never remove a candidate. The requester sees levels, not values or references. Synthetic data only this semester.* Implemented: `namebridge/src/namebridge/confidence.py`, 6 tests.
