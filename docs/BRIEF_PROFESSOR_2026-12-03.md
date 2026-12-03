# NameBridge — decisions needed from the professor (brief, 3 Dec 2026)

One page. Each item says what changed, what we did in the meantime, and what we need. Full detail: `DECISIONS_OPEN.md`, `TIMETABLE.md` (gates), `RESEARCH_LOG.md`.

## 1. Age and birth year (G10, new, 3 Dec)
- **Problem:** many adults do not know their exact birth year. Our benchmark and review page treat it as exact. A rule in the look-alike design depended on it.
- **Proposal (from the student, for the professor to decide):** exact age if known; a document as an optional extra; otherwise an approximate age or a range the person accepts, with the intake worker's estimate marked as an estimate. Matching compares ranges.
- **What we did:** nothing changed in code or data. The 300-pair check is paused.
- **We need:** accept or change the rule. If accepted, the benchmark is regenerated, re-frozen and re-checked by a human.

## 2. Look-alike pairs (DECISIONS_OPEN, due 7–11 Dec)
- Human check: 12.5% agreement on the look-alike pairs, because the "different" label depends on hidden IDs.
- **Options:** (a) report them as a separate stratum, not counted as right or wrong; (b) rebuild them with a visible difference (which needs item 1 first).
- **We need:** the reporting rule for the v0.1 report.

## 3. Error costs (G4, open since 26 Oct)
- We use the 26 Oct ratios until you answer. Reverse stress draft: `G4_REVERSE_STRESS.md`.
- **We need:** approval or change of the tolerances. A change means regenerating the benchmark.

## 4. Frozen seed (done under a pre-registered rule, for your information)
- The first seed (20261123) failed one realism check at the edge of its band. Under the rule written on 3 Dec before any new run, the next seed (20261124) was used. Both results are logged.
- **We need:** nothing, unless you object to the rule.

## 5. Dependencies for the baseline (for the student to raise with you if needed)
- The project uses only the Python standard library. The full CPIMS+ baseline needs Double Metaphone (or a library for it), and the week 8 evaluation may need Splink.
- **We need:** your view on whether an external library is acceptable for the research version.
