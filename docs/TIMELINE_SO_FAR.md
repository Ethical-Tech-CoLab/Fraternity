# NameBridge — what we did, in order (up to 3 Dec 2026)

Each line is a stage, with the commit date. Details are in `TIMETABLE.md` (plan), `RESEARCH_LOG.md` (decisions and sources) and `DECISIONS_OPEN.md` (questions for the professor).

## October (weeks 1–3): scope, rules, first schemas
- **19–23 Oct:** scope and purpose agreed (`SCOPE.md`). Professor meeting on 28 Oct.
- **26 Oct:** risks, threat model and test rules (`THREAT_MODEL.md`, `BENCHMARK_PROTOCOL.md`, `DPIA.md`). Primero/CPIMS+ chosen as the benchmark baseline, not as a dependency.
- **28 Oct:** professor closes gates G1, G2, G3 (no IRB needed), G5 (option A), G7. Schemas and validators for the name graph and the case records. Sound layer added (names told aloud or written by someone else).

## November (weeks 4–6): packs, corpus, benchmark
- **5–9 Nov:** language packs for Kinyarwanda, Kirundi and Congolese Lingala/Swahili, with sources (no Wikipedia). Place names. Christian names. Graph API. Review log. Burundi and Rwanda naming profiles from official published tables. Decisions file created.
- **9 Nov:** G8 overridden by the user (aggregate patterns only from name-change notices).
- **16 Nov:** professor: a child is under 18 at the time of search; release v0.1 moved to week 9 (G9). Benchmark built: invented people, records with errors, queries. Realism checks against limits set in advance; one check failed and was fixed under the rules.
- **23 Nov:** 300-pair human check finished. Look-alike pairs agreed only 12.5% (labels depend on hidden IDs). Decision: report them separately, not as right or wrong. Benchmark frozen (seed 20261123). G4 kept on the 26 Oct default, not approved by the professor.

## 30 Nov: Muslim names
- The user advanced the Muslim-name work (override). Source checks only, no data added. Legal check still open.

## 3 Dec (today): week 7–8 work
- **Seed:** the frozen seed failed one realism check at the edge of its band. Under a rule written before any new run, the next seed (20261124) was used and passed. Both results logged.
- **Look-alike redesign:** look-alikes now differ on something visible (other province, changed name or sex, or birth years 3+ apart). A new 300-pair check was built on this set (not yet answered).
- **Age (G10):** the user raised that many adults do not know their birth year. The benchmark assumes exact years. Nothing changed in data yet; the question is with the professor.
- **Access controls** (synthetic data): roles, purpose checks, protected cases never in ordinary search, retention, deletion, a tamper-evident log, minimum view, sensitive fields opened one at a time with a reason.
- **Name baseline v0** (no age used): recall@20 = 0.743 on 1,000 dev queries; 0.789 on the 944 where the answer is in the pool. Below the 0.95 target, as expected for names alone.
- **Sound comparison:** names read into sounds with the pack's spelling rules. On the benchmark it does not beat spelling (0.764 vs 0.789). A set-of-readings version is running.
- **IPA check:** the packs' sound fields are checked for IPA. 33 existing problems are listed for the pack authors.
- **Corrections:** decisions, challenges and reversals are kept in a tamper-evident log; reversing a decision flags the decisions that depended on it.
- **Pair view:** a read-only page for a pair of cases, showing minimum fields, decisions and status, with sensitive values left out.
- **Evaluation draft** and a one-page brief for the professor.

## Still open (not started or waiting)
- Answers from the professor (the six items in the brief).
- Set-of-readings evaluation (running).
- CPIMS+-style baseline and week 8 evaluation: need the dependency decision.
- Pair view connected to real data: needs the decisions above.
