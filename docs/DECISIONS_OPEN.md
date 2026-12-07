# Decisions Making: decisions still open

*NameBridge · NYU independent study. Updated 3 Dec 2026. Only the questions still open are listed here; decided items are struck through at the end. Summary for the meeting: `docs/BRIEF_PROFESSOR_2026-12-03.md`.*

| Decision | What it changes | Needed by | Default if undecided |
| --- | --- | --- | --- |

---

## Deferred: look-alike pairs (province rule and reporting of the 13 same-name pairs)

The professor's decision is deferred (7 Dec 2026) until the structure exists: (1) an official region table for Rwanda, Burundi and DR Congo, with sources; (2) a record flag for place or nationality errors; (3) the rule implemented and tested. Questions when the time comes: which difference counts (opposite sides of the country, or a different large region); whether error-flagged records are excluded; and how the 13 same-name pairs are reported (`LOOKALIKE` see `EVALUATION_REPORT_v0.1_DRAFT.md`, section 5).

## Resolved (struck through; kept for the record)
### ~~Age and birth year (G10)~~
*Answered by the professor, as reported by the user (7 Dec 2026): an age from an AI model or an estimate is always held at **low confidence**. It rises only with a document or other proof of age. The confidence level is stored with each value. Written confirmation to be filed.*

### ~~Look-alike pairs: province rule and confidence~~
*Answered by the professor, as reported by the user (7 Dec 2026): confidence starts low for any field taken from a data sample and rises with validation (the same idea as the province question: a far-apart province is evidence only once it is validated). The probabilistic model (Splink) is the tool for this. Written confirmation to be filed.*

### ~~Dependencies: Splink and Double Metaphone~~
*Approved by the professor, as reported by the user (7 Dec 2026): both are to be implemented. Licences: Splink (MIT), Metaphone package with Double Metaphone (BSD). Installed in the research environment only; the core stays on the standard library.*


### ~~G4 — Cost of errors~~
*Resolved by the user (23 Nov 2026; considered resolved on 3 Dec 2026, no professor approval needed): the 26 Oct ratios are kept (search missed : wrong = 10 : 1, recall ≥ 0.95; adult wrong : missed = 10 : 1, precision ≥ 0.99; child 100 : 1, precision ≥ 0.999). Not approved by the professor, who was asked to study the reverse stress atlas. Detail: `G4_REVERSE_STRESS.md`, `RESEARCH_LOG.md` (23 Nov).*

### ~~Legal check — may Muslim names enter the graph?~~
*Decided by the user (3 Dec 2026): Muslim names are included for now. Before publication (v0.1 or later), the user decides again whether they stay. Decision (user, 3 Dec 2026): no legal advice is being taken; the project does not capture or show religion data, and hides it if it appears in a source (`RESEARCH_LOG.md`, 3 Dec). The research summary is in `docs/LEGAL_CHECK_MUSLIM_NAMES.md`. The legal check (G5 condition 3) is still not done: it is a condition for the final publication decision, not for including the names in the work. Record: `RESEARCH_LOG.md`, 30 Nov (override) and 3 Dec.*

### ~~"When in doubt, stop" — is this the rule for every match decision?~~
*Resolved by the user (23 Nov 2026) and implemented in `namebridge/src/namebridge/decision.py`, with tests (`tests/test_decision.py`). Any status other than strong evidence stops for a person; a child is never confirmed on names alone. Thresholds are set by the caller.*
