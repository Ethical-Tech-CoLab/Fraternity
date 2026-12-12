# Timetable — NameBridge, weekly scope of work

Draft, 19 Oct 2026; progress updated 26 Oct 2026. The project is **NameBridge** (`CONCEPT-IDEA.md`). This is a week-by-week plan for the rest of the fall semester. Earlier versions are in the git history.

## ⛔ Gates: decisions that block work

**For the professor:** the decisions still open, explained with examples, are in `DECISIONS_OPEN.md`.

**Rule:** a task listed under "Blocks" must **not start** while its gate is open. Before any work session, check this table. Claude checks it too (`CLAUDE.md`), and stops and warns if a request would start blocked work.

- **⛔ hard gate:** do not proceed. The decision changes what we build, or whether we may do it at all.
- **⚠ soft gate:** you may proceed on the stated default, but the work may have to be redone.

If you choose to go ahead anyway, record it as an **override** in `RESEARCH_LOG.md` (who, why, what may need redoing).

| Gate | Decision needed | Who | Blocks | Must be resolved by | Status |
| --- | --- | --- | --- | --- | --- |
| **G1** ⛔ | Approve the phase 0 scope (`SCOPE.md`): purpose, users, prohibited uses. This is week 1's "done when" | Professor | **All of phase 1** (week 3 onward) | Mon 2 Nov | **Closed 28 Oct (professor): approved.** `SCOPE.md` approved as of 28 Oct, including the reworded §4 |
| **G2** ⛔ | Governments and law enforcement are not users (`SCOPE.md` §2) | Professor | Week 3 role model in the case schema; week 7 access controls | Mon 2 Nov | **Closed 28 Oct (professor): agreed.** Governments and law enforcement are not users |
| **G3** ⛔ | Does NYU's IRB need to confirm the aggregate use of public name lists (CongoNames, NESA, the UN list)? Analysis in `IRB_DETERMINATION.md`: **likely Not Human Subjects Research** (public, not private, no interaction). The professor chooses **A** (self-determine, recorded in the log), **B** (email the HRPP; recommended) or **C** (formal NHSR via Cayuse) | Professor (→ HRPP if B or C) | Week 4: **downloading or processing any real name list**, and the naming profiles | Mon 9 Nov (B needs a few days; C about 1–2 weeks) | **Closed 28 Oct (professor): option A.** NYU IRB review is not needed; the work is not human subjects research (`IRB_DETERMINATION.md`, Decision). Week 4 may download and process the public lists under `DATA_RULES.md` DR-1 |
| **G4** ⚠ | Error costs and targets (`BENCHMARK_PROTOCOL.md` §7). Default: the ratios decided by the user on 26 Oct | Professor | Week 6: benchmark size (31,200 people, the frozen size, is derived from them) and generation; week 8 thresholds | Mon 23 Nov | **Resolved by the user (3 Dec 2026): the 26 Oct ratios are kept as the final decision. Professor's approval is no longer a pending item for this project.** Detail: `RESEARCH_LOG.md`, 23 Nov 2026 |
| **G5** ⚠ | `NAME_CHANGE.md` rule 5 (reworded 28 Oct): tracing people who changed names is supported with safety layers; searches to expose them, including alleged perpetrators, are not. Also: a restricted name-change layer, yes or no. Default: the rule as reworded, no restricted layer | Professor | Week 7 protected-person routing; final wording of `SCOPE.md` §4 | Mon 30 Nov | **Closed 28 Oct (professor):** (1) alleged perpetrators, **option A** (never searched for); (2) the restricted name-change layer: **yes, with conditions**: built only after a sourced pattern set, the week 7 access controls, and a legal check (religion is sensitive data; `DPIA.md` (c)) |
| **G6** ⚠ | A source for Burundian names (data dependency, not an approval) | Us | Week 4 `bi-kirundi` pack and Burundi profile | Mon 9 Nov | **Closed 28 Oct (user):** NESA name elements weighted by CENI 2025 frequencies (ethnicity column dropped on read), plus sourced Kirundi spelling rules; Forebears aggregates as a cross-check only; social-media data refused (`RESEARCH_LOG.md`). Downloads still wait for G3 |
| **G7** ⚠ | **Commercial use** (opened by the user 28 Oct): (a) who owns NameBridge: student, professor, NYU? NYU IP policy §4.7: students generally own coursework, unless the work is an NYU research project or program; (b) the licence for future releases: Apache-2.0 and CC BY 4.0 already allow anyone to use and sell the published versions, and that cannot be withdrawn; (c) terms of any deal | Professor (a, c); NYU Technology Opportunities & Ventures if NYU may own it (a); user (b) | Any sale or licence deal; any change of licence; outside contributions (they would need a contributor agreement to keep relicensing possible) | Before the first public graph release (week 5, 16–20 Nov) | **Closed 28 Oct (professor and user):** NameBridge stays **open source** (Apache-2.0 code, CC BY 4.0 data); no intention to sell, because the work is humanitarian. Licences may be offered to organisations where useful. Ownership (a): no owner needs to be named, because NameBridge is open source (agreed 28 Oct) |
| **G8** ⛔ | **Published name-change notices** (opened by the user 5 Nov): may court or gazette notices of legal name changes (DRC *Journal officiel*, Code de la famille art. 66; Rwanda Official Gazette; others unchecked) be read **for aggregate patterns only** (what kinds of change occur, no individual kept), as the "sourced pattern set" required by G5 condition (1)? The notices are personal data outside G3's scope. Known blind spots: only formal changes appear, so the people most at risk (who change names informally or to hide) are absent; analysis in `RESEARCH_LOG.md`, 5 Nov | Professor (→ HRPP if the professor wants IRB input, as in G3) | Any download or reading of name-change notices; the G5 pattern set from that source. Nothing in weeks 4–7 depends on it | Before work on the restricted name-change layer (after week 7) | **Overridden 9 Nov 2026 by the user** (CLAUDE.md override rule): **yes, aggregate patterns only**: notices may be read for what kinds of change occur, under the same rules as the public name lists (DR-1.2; no individual kept, raw text deleted the same session). Professor to be informed; if the professor wants an IRB opinion, the work waits for it. Not started: needed only for the restricted name-change layer after week 7, which also needs the other G5 conditions |
| **G9** ⚠ | **Size of the name corpus** (opened 9 Nov 2026): CONCEPT-IDEA §10 phase 1 asks for 2,000–10,000 sourced **name** relationships (place edges do not count). With attested sources only (no invented variants, no real people's records) the projection for the semester is about **800–1,000 edges** (revised 9 Nov after a second batch of 51 biblical names; today 502 edges, 731 linked same-name pairs, 180 pack rules; see `DECISIONS_OPEN.md`). Accept that for the semester, or extend phase 1? The exit criterion "every edge sourced and confidence-scored" is met either way | Professor | Graph v0.1 release note (week 5); nothing else is blocked | Before the week 5 release (20 Nov) | **Closed 16 Nov (professor): the student's proposal.** Corpus research continues in parallel with weeks 6–9; graph v0.1 is released in **week 9** (14–18 Dec), with the count stated against §10. Week 5 no longer releases or tags. Proposal as put (9 Nov): keep researching in parallel with weeks 6–9 and release v0.1 in week 9 (the benchmark does not depend on corpus size); Muslim names, if the legal check allows them, are the largest remaining source. Analysis: `RESEARCH_LOG.md`, 9 Nov |
| **G10** ⛔ | **Age and birth-year uncertainty** (opened 3 Dec 2026, by the user): how age is recorded and compared. Proposal: (1) exact age or date of birth if the person knows it; (2) a document as an optional extra, never required; (3) if unknown, an approximate age or a range the person accepts, or the intake worker's estimate with its range. Matching compares ranges, not exact years. Consequences: the look-alike rule that uses a birth-year gap of 3+ years (`world.py`, 28 Nov redesign), the review page (shows exact years), the records generator (exact years except rounding), and `INTAKE_GUIDE.md` | Professor (user takes it to him) | Week 6 review page and the look-alike rule; week 7 matching; any new freeze | Before the next human check or any new freeze | **Closed (professor, Monday 7 Dec 2026, as reported by the user):** an age estimate from an AI model or an intake estimate is always low confidence; it is not raised unless another confirmation, such as a document, supports it. Benchmark keeps exact years, no score uses age. The written record is not yet in the repository. |

**Not gates for the semester** (they block phase 3, not phases 0–2):

- named data stewards and an advisory group;
- a tracing partner;
- a study of name change in Malawi;
- **IRB review for anything involving contact with people** (native-speaker review in Jan–Mar 2027; phase 3 case data). This becomes a gate when that work is planned (`IRB_DETERMINATION.md`).

**Today (16 Nov):** weeks 1–4 are done (week 4's optional item aside) and **week 5 is under way**. Open gate: **G4** (error costs, professor, by 23 Nov; to be set by reverse stress testing, decided 16 Nov). G9 closed 16 Nov: release v0.1 in week 9, corpus research continues in parallel. G8 overridden by the user on 9 Nov (aggregate patterns only). Earlier: the professor closed G1, G2, G3, G5 and G7 on 28 Oct.

### Open items from weeks 1–5 (updated 9 Nov 2026)

**Done since the 5 Nov list:** the spoken-name gap closed by the user (stays `hypothesis`; print-only sources not requested); name normalisation (`namebridge.normalize`); naming profiles for the DRC, Rwanda (newborns and adults) and Burundi (adults); wikis removed as sources; confidence raised entry by entry (high 53 → 106 of 152) with the corrections this produced; Rwanda Law 71/2024 and the DRC Family Code read; the week 5 graph API, review workflow, source register, intake guide and 299 sourced name relationships.

**Still open, by owner:**

| # | Item | From | Owner | Note |
| --- | --- | --- | --- | --- |
| 1 | ~~Confidence batch 4: Lingala and Congo Swahili~~ | week 4 | Claude | ✔ 9 Nov: 3 raised (APiCS writing facts); Swahili orthography and prenasals kept medium (no open grammar) |
| 2 | ~~Kinyarwanda 2014 spelling reform~~ | weeks 4–5 | user + Claude | ✔ 9 Nov: Niyomugabo & Uwizeyimana Table 1 (nc→nsh, nts→ns, cy/jy→k/g before i/e, nta); rw-kiny 0.13.0 |
| 3 | ~~Replace the two flagged third-party sources~~ | week 4 | Claude | ✔ 9 Nov: not replaceable online; no edge depends on the Kirundi snippet; Kinyarwanda PDF re-described (Grace Geeks edition) |
| 4 | ~~Non-biblical given names~~ | week 4 | Claude | ✔ 9 Nov: not added: written in French across the corridor; no open source for other forms |
| 5 | ~~16 secondary DRC towns~~ | week 4 | user + Claude | ✔ 9 Nov: added by pcode; 14 Kivu territories given their missing pcodes |
| 6 | ~~Children's pronunciation in Kinyarwanda, Kirundi, Chichewa~~ | week 4 | Claude | ✔ 9 Nov: none exists (McLeod 2024 index lists only Swahili); varied parameter in the benchmark |
| 7 | Dzaleka literacy figure: 2017 socio-economic survey microdata, behind a login | week 4 | user (access request) | the benchmark varies the share of names written by ear meanwhile |
| 8 | Muslim names (Hassan/Hasani, Fatuma/Fatima) | week 4 | Claude; publication needs the user | **Advanced 30 Nov by the user** (override, `RESEARCH_LOG.md`). Spelling variants only, no religion label. G5 condition 3 (legal check) still open; nothing published until the user decides |
| 9 | Week 5: Onomaverse review; real-pattern variants (UN 1533 aliases kept outside the repo; 2014 forms); graph v0.1 release note and tag | week 5 | Claude; tag needs the user | G9 closed 16 Nov: release note and tag move to week 9 |
| 10 | Gates G4, G9 (G8 overridden by the user 9 Nov) | — | professor | G4 by 23 Nov |
| 12 | Investigator review of the 74-edge sample (decided 16 Nov) | week 5 | user | `namebridge/data/reviews/sample-2026-11-16.json`; procedure `DATA_RULES.md` DR-1.5; before the week 9 release |
| 13 | Week 6: check the 300 pairs on the review page (same / different / can't tell; flag anything unrealistic) | week 6 | user | private page claude.ai/artifact/HjJQGLYxYtNcxdeu5VYgCv; week 6's "done when" |
| 11 | Data stewards, advisory group, Malawi name-change study | phase 0 | outside people | phase 3, not this semester |

**State (9 Nov):** graph valid; 174 tests pass; packs rw-kiny 0.12, bi-kirundi 0.15, cd-swc-ln 0.9; Christian names 62 concepts in 7 languages; 5 naming profiles; places for Burundi, Rwanda and the DRC; 299 sourced name relationships.

## Progress (as of 9 Nov 2026)

**Weeks 1–4 are done ✔**, ahead of schedule (week 4 on 9 Nov, its optional item aside); **week 5 started 9 Nov**. Phase 0 (weeks 1–2) was finished on 26 Oct and approved by the professor on 28 Oct. Week 3 (schemas, validators, regression suite, Kirundi spelling) was finished on 28 Oct, before its 2–6 Nov slot.

**Still open:** see "Open items from weeks 1–5" above.

**Next (16 Nov):** week 6 is under way on the G4 default (soft gate): the generator is built with the size as a parameter, and only the final freeze waits for G4. Week 5's remaining corpus work continues in parallel (G9).

**Done ahead of schedule** (◐ marks in weeks 3–7): CPIMS+ field list; the Burundi sibling question; naming-profile sources and method; CongoNames source review; real-pattern sources; intake-guide rules; CPIMS+ baseline algorithm.

| What | Status | Where | Commit |
| --- | --- | --- | --- |
| Scope: corridor, users, purposes, prohibited uses | ✔ done | `SCOPE.md` | `b160a33` |
| Code skeleton and licences | ✔ done | `namebridge/` | `b160a33` |
| Evidence check of the scope (16 sources) | ✔ done (extra) | `SCOPE.md` §7 | `a272130` |
| Threat model | ✔ done | `THREAT_MODEL.md` | `e608432` |
| Data-protection assessment (desk version) | ✔ done | `DPIA.md` | `e608432` |
| Data rules | ✔ done | `DATA_RULES.md` | `e608432` |
| Benchmark protocol, including the cost of errors | ✔ done | `BENCHMARK_PROTOCOL.md` | `e608432` |
| Benchmark size derived from the targets (26,000), and the realism plan (naming profiles) | ✔ done (extra) | `BENCHMARK_PROTOCOL.md` §2; `sample_size.py` | `070c525` |
| Phase 0 exit check | ✔ done | `SCOPE.md` §8 | `e608432` |
| Kinyarwanda research (week 2 groundwork) | ✔ done; packs in week 4 | `RESEARCH_LOG.md` | `cbcf4fe` |
| Verification of open items (Malawi Act sections, HRW chapter, Burundi paper, Rwanda conflict) | ✔ done (UNHCR's 2022 policy text read on 28 Oct) | `RESEARCH_LOG.md` | `cbcf4fe` |
| UNICEF sources (child tracing, data, AI) | ✔ done (extra) | `RESEARCH_LOG.md` | `d27f327` |
| CPIMS+ analysis and decision: integration target and baseline | ✔ done (extra) | `RESEARCH_LOG.md`; `SCOPE.md`; this file | `59c8130`, `8fb9343` |
| Deliberate name change in exile: patterns and cross-cutting rules | ✔ done (extra) | `NAME_CHANGE.md` | `f02521d` |
| Professor review of the phase 0 documents | ✔ done 28 Oct: G1, G2, G3, G5, G7 closed | `MEETING_2026-10-28.md` | `4b10949`, `8d72e7c` |
| Burundi name source (G6) | ✔ done 28 Oct | `RESEARCH_LOG.md` | `3e1c5ea` |
| Examples for G4 and G5 | ✔ done 28 Oct | `GATE_EXAMPLES.md` | `fb5bf35` |
| UNHCR's 2022 policy (GDPP) read | ✔ done 28 Oct | `RESEARCH_LOG.md`; `SCOPE.md` [S12] | `f8a3184` |
| Rule 5 reworded: trace people who changed names, with nine safety layers | ✔ done 28 Oct | `NAME_CHANGE.md`; `SCOPE.md` §4 | `9b4989a`, `9316717` |
| Week 3: schemas, validators, CPIMS+ allowlist, pack template, regression suite; review fixes | ✔ done 28 Oct | `namebridge/src/namebridge/schema/`; `SCHEMA.md` | `7bee067` + review fixes |
| Kirundi spelling rules | ✔ done 28 Oct | `RESEARCH_LOG.md` | `a448e72` |
| Sound layer (names told aloud): design and schema | ✔ done (extra) 28 Oct | `CONCEPT-IDEA.md` §5.4A; `namebridge.schema.pack` | `415917e` |
| Week 4: `rw-kiny` pack v0.1.0 (structures, order, sound inventory, writer conventions, listener confusions) | ✔ done 5 Nov (v0.1.0); v0.12.0 on 9 Nov | `namebridge/data/packs/rw-kiny-2026.1.json` | `a7f1b86` … |
| Week 4: `bi-kirundi` pack v0.1.0 (the four rw→rn rules and the ambiguous reverse; mission spellings as hypothesis; civil code arts 11–14 read) | ✔ done 5 Nov (v0.1.0); v0.15.0 on 9 Nov | `namebridge/data/packs/bi-kirundi-2026.1.json` | `b05ccbe` … |
| Week 4: graph loader (packs → Rule and Language nodes; repeatable; nothing written if a pack is invalid) | ✔ done 5 Nov | `namebridge/src/namebridge/packs.py` | `6ae9cc3` |
| Week 4: DRC pack `cd-swc-ln` v0.1.0 (Family Code arts 56–64 read; authenticité 1972–1997; Lingala spelling) | ✔ done 5 Nov | `namebridge/data/packs/cd-swc-ln-2026.1.json` | `43057ed` |
| Week 4: Christian names across languages (8 names, 6 languages, Bible translations) and their loader | ✔ done 5 Nov; 62 concepts on 9 Nov | `namebridge/data/crosspack/`; `namebridge.crosspack` | `49b6f84` … `3de6a32` |
| Week 4: place-name changes (Burundi, Rwanda, DRC) and three place relations in the schema | ✔ done 5 Nov | `namebridge/data/places/`; `namebridge.places`; `SCHEMA.md` | this commit |
| Week 4: name normalisation (parallel forms, logged transform path); ɛ/ɔ/ŋ folding bug fixed | ✔ done 9 Nov | `namebridge.normalize` | `7339543` |
| Week 4: naming profiles (DRC from published aggregates; Rwanda newborns NISR, adults NEC; Burundi adults CENI, children derived) | ✔ done 9 Nov | `namebridge/data/profiles/` | `b8b1e51` … `329259d` |
| Week 4: confidence raised entry by entry from primary sources (high 53 → 106), wikis removed, corrections recorded | ✔ done 9 Nov (batch 4 open) | packs; `RESEARCH_LOG.md` | `fa32739` … `78591c7` |
| Week 4: Rwanda Law 71/2024 and DRC Family Code read in full | ✔ done 9 Nov | packs | `e10aa72`, `78591c7` |
| Incident (DR-5): CENI ethnicity column printed in a session; a real name committed and removed from history | ✔ handled 9 Nov | `RESEARCH_LOG.md`; `DATA_RULES.md` DR-1.7 | `e10aa72` |
| Week 5: graph API, review workflow, source register, intake guide, ambiguous paths | ✔ done 9 Nov | `graph_api`, `review`, `data/register/`, `INTAKE_GUIDE.md` | `09dd7e2` … `3de6a32` |
| Week 6 step 5: 300-pair human check (sample from dev, review page, comparison) | ✔ done 23 Nov (300 answered); finding: look-alike pairs 12.5% agreement, labels not verifiable from the records (`RESEARCH_LOG.md`) | `namebridge/src/namebridge/benchmark/human_check.py` | this commit |
| Week 6 step 4: realism checks (fidelity test against pre-registered limits; copy test) | ✔ 16 Nov: 9/9 pass after one generator correction | `namebridge/src/namebridge/benchmark/realism.py` | this commit |
| Week 6 step 3: queries, gold labels, splits, temporal holdout, look-alike families (hard negatives), per-slice query size check | ✔ frozen 23 Nov (G4 default, override in `RESEARCH_LOG.md`; record `namebridge/data/benchmark/FREEZE.json`) | `namebridge/src/namebridge/benchmark/queries.py` | this commit |
| Week 6 step 2: records and errors (5 sources, writers by language, by-ear pack conventions and listener confusions, crosspack Christian forms, CD postnom/married name, age, places, adopted names; calibrated) | ✔ frozen 23 Nov (G4 default) | `namebridge/src/namebridge/benchmark/records.py` | this commit |
| Week 6 step 1: synthetic world (people, families, names by origin; invention from profile patterns; size self-check) | ✔ frozen 23 Nov (G4 default) | `namebridge/src/namebridge/benchmark/world.py`, `data/benchmark/` | this commit |
| Week 5: name relationships 45 → 299 (Bible translations, attested variants, negative constraints, name parts) | ◐ 9 Nov (G9) | `data/crosspack/`, `data/variants/` | `ab3a920` … `63edb64` |

**Decided by the professor on 28 Oct:** scope approved (G1); governments and law enforcement are not users (G2); no NYU IRB review needed for the public lists (G3, option A); alleged perpetrators never searched for, and a restricted name-change layer allowed with conditions (G5); open source, no sale (G7).

**Still waiting on the professor:** the error costs and targets (G4, `BENCHMARK_PROTOCOL.md` §7).

**Phase 0 documents:** `SCOPE.md`, `THREAT_MODEL.md`, `DPIA.md`, `DATA_RULES.md`, `BENCHMARK_PROTOCOL.md`, `NAME_CHANGE.md`, and `RESEARCH_LOG.md` (the evidence trail).

## Progress since 9 Nov (updated 7 Dec 2026)

This section lists what was done after 9 Nov, so the rest of this file can stay as the plan. Details and sources are in `RESEARCH_LOG.md`.

### Gates, as of 7 Dec 2026
| Gate | Status |
| --- | --- |
| G4 cost of errors | ✔ Resolved by the user (3 Dec): the 26 Oct ratios are kept. Professor approval is no longer needed. |
| G10 age and birth year | ✔ Closed by the professor, as reported by the user (7 Dec): an AI or intake estimate is always low confidence unless another confirmation, such as a document, supports it. Written record not yet in the repository. |
| Dependencies (Splink, Double Metaphone) | ✔ Approved by the professor, as reported by the user (7 Dec). Installed in the research environment only. |
| "When in doubt, stop" | ✔ Decided by the user (23 Nov), implemented in `decision.py`. |
| Muslim names | ✔ Included for now (user, 3 Dec). Final decision to publish: the user, before publication. |
| Legal check (G5 condition 3) | Open, not pursued for now. Religion data is not captured or shown (user, 3 Dec), and a guard refuses religion fields. Research summary: `LEGAL_CHECK_MUSLIM_NAMES.md`. |
| Province rule for look-alike pairs | Open with the professor (which difference counts; region table; error-flagged records). |
| Look-alike reporting (13 same-name pairs) | Open with the professor. |

### Done, by week
- **Week 6 (benchmark):** the 300-pair check was done on 23 Nov (agreement 80%, look-alikes 12.5%). The benchmark was re-frozen on 3 Dec with seed 20261124 after a pre-registered seed rule (seed 20261123 failed one check). The look-alike design now has a visible difference. A redone 300-pair check was answered on 7 Dec: same person 96%, relatives 100%, look-alikes 25%, same-name look-alikes 1 of 13 agree. `RESEARCH_LOG.md`, 3 and 7 Dec.
- **Week 7 (pipeline):**
  - Access controls with roles, purpose check, retention, deletion, file-backed store and a tamper-evident audit log (`access.py`).
  - Decision corrections: challenge, reversal and flagging of dependent decisions (`corrections.py`).
  - Explanation view: a read-only pair page (`case_view.py`).
  - Progressive disclosure: minimum view, sensitive fields opened one at a time with a reason; `read` returns only the minimum view.
  - Strict IPA check for pack sound fields (`ipa.py`; 33 old problems listed for the pack authors).
  - Sound comparison and its benchmark evaluation (`sound.py`, `sound_eval.py`): does not beat spelling.
  - Name-only baseline (`baseline.py`) and Double Metaphone baseline (`cpims_baseline.py`).
  - No-religion guard and a test that fails if a religion label returns to the data.
- **Week 8 (model and evaluation):**
  - Probabilistic name-and-sex score, with and without sound (`score.py`, `score_eval.py`).
  - Splink model with and without province, m and u from the train split (`splink_eval.py`).
  - Same-query comparison of all methods (`docs/COMPARISON_SAME_QUERIES_2026-12-07.md`).
  - Spelling-tolerant blocking with token-first ranking (`fuzzy.py`, `spelling_eval.py`). Letter tolerance tested at 0, 1, 2 and 3 letters; 2 letters chosen, as the investigator decided.
- **Week 9 (explain and publish):**
  - Evaluation report draft `EVALUATION_REPORT_v0.1_DRAFT.md`.
  - Release note draft `RELEASE_NOTE_v0.1_DRAFT.md`. Superseded 12 Dec: the 503 name edges were released as they are, and tag `v0.1` was created.
  - Review of the 74 sampled edges (investigator): 67 reviewed, 7 deprecated, recorded in `data/reviews/reviews.jsonl` on 7 Dec. Cross-check of the same edges with web sources in `CROSSCHECK_74_EDGES.md` and `SPELLING_VARIANTS_74_EDGES.md`.
  - Continuous integration fixed: the research extra is installed in the GitHub workflow.

### Week 9 progress (12 Dec 2026)

- ✔ Release v0.1 approved and tagged (`v0.1`), 503 name edges as they are (67 reviewed, 7 deprecated, 429 proposed).
- ✖ Muslim-name spelling variants: NOT published. No source links the forms (research log); publication waits for a source and the user's decision.
- ✔ Given-name export: 38 forms in 9 groups, attested in two or more translations (user approved the rule).
- ✔ Religion labels removed from identifiers; public history rewritten (backup kept outside the repository); guard test extended.
- ✔ Splink labelled-m variant re-measured on dev with the neutral tie-break (0.520 / 0.587 at recall@1) and run once on test (0.537, approved by the user).
- ✔ Evaluation report final (12 Dec): dev numbers reproduced; caveats stated.
- ◐ Cross-check of the remaining name edges against web sources (`docs/CROSSCHECK_REMAINING_EDGES.md`), 12 Dec: 115 of 429 checked: 60 supports, 48 partly, 7 not found, 0 contradicts. Second pass, same day: the 58 attested cognates checked (`docs/CROSSCHECK_ATTESTED_COGNATES_2026-12-12.md`): 24 supports, 17 partly, 17 not found, 0 contradicts. 256 statistical cognates not yet checked. Points for the reviewer are listed in the files.
- Open with others: professor (written sign-off of the evaluation report, optional); user (re-freeze decision for internal labels; notify the other contributor of the history rewrite).

### Still open
- Look-alike province rule and the 13 same-name pairs (professor).
- ✔ Release v0.1 done 12 Dec (tag `v0.1`; 503 edges as they are, the user's decision).
- Final decision to publish Muslim names (user).
- ✔ Cross-check of all 429 proposed name edges (12 Dec): 174 supports, 227 partly, 28 not found, 0 contradicts. Finding: the 286 edges labelled `statistical` came from Bible alignment, not frequency lists. Corrected 12 Dec on the user's decision: basis is now `aligned` (a new reviewable value), in the graph, the crosspack forms and the scripts; benchmark unchanged (15/15 freeze).
- Real ear-written names to test the sound comparison fairly (no data this semester).

## Assumptions

- **Period:** Mon 19 Oct to Fri 18 Dec 2026 (9 weeks, assumed end of the NYU fall semester).
- **Who:** me, with Claude writing much of the code; the professor reviewing.
- **Scope this semester:** NameBridge §10 **phases 0–2**, compressed into 9 weeks. Phases 3–4 need an authorised tracing organisation and real cases, so they come after the semester and only if a partner is found.
- **Pilot corridor:** the Great Lakes → Malawi (Dzaleka): Kinyarwanda, Kirundi and Congolese Swahili, with French and English as the languages of the records. This reuses the situation research. Confirmed 26 Oct in `SCOPE.md` §1.
- **Data:** synthetic only during the semester. No real case data until there is a lawful basis and a partner (§8, §9.1).
- **Not used:** the other ideas in `SOLUTIONS.md` (kept for reference).

## Differences from `CONCEPT-IDEA.md`

Deliberate, because of the project's limits:

| `CONCEPT-IDEA.md` | This timetable | Why |
| --- | --- | --- |
| Phases 0–2 take 12–22 weeks (§10) | 9 weeks | The semester ends 18 Dec |
| The decisive benchmark needs real error patterns (§9.1) | Synthetic data only | No partner, no lawful basis for real data yet; results are labelled preliminary |
| Phase 0 sets up an advisory group, a linguistic review panel and named data stewards | Recorded as a gap | No outside people yet |
| Two or three languages/scripts, with cross-script search central | Three Latin-script languages | The Great Lakes corridor; cross-script work is barely tested in this pilot |
| 2,000–10,000 curated relationships (phase 1) | About 2,000 planned; projection 600–900 sourced (9 Nov) | Time, and only attested sources (no invented variants); gate G9 |
| Phases 3–4 | After the semester, only with a partner | They need real cases |
| §8 controls 10 (production security: encryption, tenant isolation, regional hosting, key separation, breach response, abuse testing) and 11 (per-region model governance, drift review) | Phases 3–4 | Only meaningful for a system running on real data |
| Naming systems in §3 outside the corridor (Arabic, Chinese, Slavic …) | Future language packs | One bounded corridor first (§10 phase 0) |
| Most research questions in §13 | Still open after the semester | Several need partners or real data |

Deferred "should have" items (§12): passport VIZ/MRZ field mapping, OCR-confidence ingestion, active-learning queue, privacy-preserving federation proof of concept.

## Every week

- **Log:** one entry in `RESEARCH_LOG.md` (what was done, sources, decisions, next steps).
- **Commit and push** at the end of each work session.
- **Sources:** every graph edge and rule has a source and a confidence level. Nothing enters as `reviewed` without one.

## At a glance

| Week | Dates | §10 phase | Main work | Done when | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | 19–23 Oct | 0. Governance | Corridor, users, purposes, prohibited uses; repo skeleton | Scope document approved by the professor | ✔ done 26 Oct; approved 28 Oct |
| 2 | 26–30 Oct | 0. Governance | Threat model, data-protection assessment (desk), benchmark protocol | Phase 0 exit criteria written | ✔ done 26 Oct |
| 3 | 2–6 Nov | 1. Name corpus | Two-graph schema; language-pack template; CPIMS+ field mapping; Kinyarwanda and Kirundi research | Schema and validator in the repo | ✔ done 28 Oct (early) |
| 4 | 9–13 Nov | 1. Name corpus | Curate the Kinyarwanda, Kirundi and DRC packs; ICU / CLDR set-up | First packs load into the graph | ✔ done 9 Nov (optional item 2 open) |
| 5 | 16–20 Nov | 1. Name corpus | Reach the pilot corpus; negative constraints; review workflow | Graph v0.1, every edge sourced | ◐ started 9 Nov (corpus 502 edges); v0.1 release moved to week 9 (G9, 16 Nov) |
| 6 | 23–27 Nov | 2. Linkage MVP | Synthetic benchmark (light week: Thanksgiving) | Gold set of matches, non-matches and families | — |
| 7 | 30 Nov–4 Dec | 2. Linkage MVP | Preserve-first ingestion; transliteration; blocking; deterministic and CPIMS+-style baselines | Baseline results on the benchmark | — |
| 8 | 7–11 Dec | 2. Linkage MVP | Splink model plus graph features; calibration; evaluation | Results for every option tested | — |
| 9 | 14–18 Dec | 2. Linkage MVP | Explanation view; evaluation report; release v0.1 (graph included, G9); CPIMS+ synonym export | Phase 2 exit: offline results, no live decisions | ◐ 12 Dec: v0.1 released and tagged; given-name export done (38 forms); history rewritten to remove religion labels; labelled-m Splink run once on test; report finalisation and cross-checks in progress |

## Week by week

### ✔ Week 1 — 19–23 Oct: scope (phase 0)

- ✔ done 19 Oct: `CONCEPT-IDEA.md` added to the repo, and §14 corrected.
- ✔ done 26 Oct: **corridor** confirmed in `SCOPE.md` §1 (DRC 65%, Burundi 22%, Rwanda 12% of Dzaleka, Mar 2025); §2.3 (Burundi) kept as an open question.
- ✔ done 26 Oct: **users, purposes and prohibited uses** in `SCOPE.md` §2–4. Law enforcement and governments are not users (confirmed by the professor 28 Oct, gate G2).
- ✔ done 26 Oct: **repo** skeleton `namebridge/`: Python package, pytest suite, `data/graph` and `data/packs`, licences (code Apache-2.0; graph and packs CC BY 4.0).
- ✔ **Done when:** a one-page scope is written (✔ `SCOPE.md`) and the professor has seen it (✔ approved 28 Oct, gate G1).

### ✔ Week 2 — 26–30 Oct: risks and test rules (phase 0)

- ✔ done 26 Oct: **threat model** in `THREAT_MODEL.md`: 10 misuse actors and 13 threats, each with its controls.
- ✔ done 26 Oct: **data-protection assessment** in `DPIA.md`, following Malawi's Data Protection Act 2024, s. 30(3).
- ✔ done 26 Oct: **data rules** in `DATA_RULES.md`: sharing, retention, disclosure, and incidents (72 hours).
- ✔ done 26 Oct: **benchmark protocol** in `BENCHMARK_PROTOCOL.md`. The error costs were decided by the user: at the search step a missed candidate is worse; at the confirmation step a false match is worse (100 : 1 for minors).
- ✔ done 26 Oct: **exit check** in `SCOPE.md` §8. Phase 0 is complete except for the gaps.
- ✔ done 26 Oct: **Kinyarwanda research** groundwork: Kimenyi (1978) on gender-marked prefixes; the 2014 spelling reform; the fathers'-surname conflict, now modelled as a varied parameter (`RESEARCH_LOG.md`).
- ✔ done 26 Oct: **open items verified** against primary texts: Malawi Act sections, the HRW chapter, Duchaj & Ntihirageza. UNHCR's 2022 policy read on 28 Oct (`RESEARCH_LOG.md`).
- ✔ extra, 26 Oct: **UNICEF sources** and the **CPIMS+ code** were read. CPIMS+ was adopted as the integration target and baseline (`RESEARCH_LOG.md`).

Plan (all items done 26 Oct):

- ✔ **Threat model** (`THREAT_MODEL.md`): who could misuse the system (§8: stalkers, traffickers, hostile governments, armed groups) and which controls block each risk.
- ✔ **Data-protection assessment (desk version)** (`DPIA.md`): what data the system would hold, why, for how long, and who could see it, using the ICRC handbook, Malawi's Data Protection Act 2024 and the RFL Code of Conduct (`SCOPE.md` §5).
- ✔ **Data rules (§10 phase 0)** (`DATA_RULES.md`): data sharing, retention and deletion, disclosure, and incident response.
- ✔ **Benchmark protocol (§9)** (`BENCHMARK_PROTOCOL.md`): what the test set must contain; the metrics, including the fairness slices (§9.2); the splits by person and family and a temporal holdout (§9.3); name-only search measured separately from full-evidence resolution; and the cost of a false positive vs a false negative.
- ✔ **Start the research** (`RESEARCH_LOG.md`): Kinyarwanda naming (HRW 1999, the onomastic sources in §2.2).
- ✔ **Done when:** the phase 0 exit criteria are written (`SCOPE.md` §8): purpose, benchmark protocol, data rules, threat model. Data stewards and an advisory group can't be named yet, so record that as a gap.

### ✔ Week 3 — 2–6 Nov: schema (phase 1) — done 28 Oct

✔ **G1 and G2 closed 28 Oct.**

- ✔ **Name Knowledge Graph** (§5.1A): node and edge types, and the required edge metadata, as a schema with a validator. *Done 28 Oct:* `namebridge.schema.name_graph`; JSON Lines in `data/graph/`.
- ✔ **Case graph** (§5.1B): schema only, kept empty and separate. *Done 28 Oct:* `namebridge.schema.case_graph` (fact metadata, lawful basis, protected flags and route, human-only confirmation, biometrics as pointers only).
- ✔ **CPIMS+ mapping** (*done 28 Oct:* `namebridge.schema.ingest`, allowlist; refused fields reported by name, values never copied) (field names already known from Primero's code, 26 Oct: `name`, `name_other`, `name_nickname`, `relation_name`, `relation_nickname`, `relation_other_family`, `relation`, `relation_age`, `date_of_birth`, `sex`, `age`, plus the ethnicity, sub-ethnicity and religion fields to refuse; `RESEARCH_LOG.md`): map the case schema to Primero's case and tracing-request fields (`name`, `name_other`, `name_nickname`, relatives' names). Names arrive as one typed string, so the parser must not rely on separate fields. An ingestion allowlist refuses ethnicity, sub-ethnicity and religion (`THREAT_MODEL.md` T13).
- ✔ **Name-change rules in the schema** (*done 28 Oct:* no edge type for adopted names; `layer` must be public; `possible_name_change` forces the protected route) (`NAME_CHANGE.md`): the validator rejects edges between unrelated names; case records carry `other_names_used` and a `possible_name_change` route to protected handling.
- ✔ **Language-pack template** (§11). *Done 28 Oct:* `data/packs/TEMPLATE.json` and `namebridge.schema.pack` (rules need a source, a practice kind and a confidence; `unknown` and `disputed` allowed).
- ✔ **Regression suite:** set up the test suite that every later change must pass (§12). *Done 28 Oct:* 38 tests, including that the repo's own graph and packs validate.
- ✔ **Research:** Kirundi naming and spelling; whether Burundian siblings share a name (§2.3). *Done 26 Oct:* sibling question answered as **disputed / context-dependent**, with legal (1993 code, art. 13) and onomastic sources (Bigangara 1982; Duchaj & Ntihirageza 2009), and modelled as a varied parameter. ✔ *Kirundi spelling rules done 28 Oct:* four automatic Kinyarwanda → Kirundi rules (cy→c, jy→j, shy→sh, by→vy), one-way only; e.g. Habyarimana (Rw) / Havyarimana (Bi). Details in `RESEARCH_LOG.md`.
- ✔ **Review and fixes** (28 Oct, night): two bugs fixed (relatives nested in Primero cases; forbidden keys inside allowed fields), seven rules completed (variant similarity ≥ 0.8, non-name evidence for confirmation, consent for tracing, retention dates, sources on every pack rule, endpoint types, ingestion → case schema), GitHub Actions, `SCHEMA.md`, duplicate and contradiction checks, NFC. Details in `RESEARCH_LOG.md`.
- ✔ **Done when:** the schema and validator are in the repo, with tests (✔ 28 Oct: 63 tests pass, also on GitHub Actions).

### Week 4 — 9–13 Nov: first packs (phase 1)

✔ **G3 closed 28 Oct (option A)** and **G6 closed 28 Oct**: the public lists may be downloaded and processed under `DATA_RULES.md` DR-1.

- ✔ **Packs:** first versions of `rw-kiny`, `bi-kirundi` and the DRC (nom + postnom + prénom; Congolese Swahili). ✔ *`rw-kiny-2026.1`, `bi-kirundi-2026.1` and `cd-swc-ln-2026.1` (DRC) done 5 Nov* (sourced; pass the validator); all three **load into the graph** as 133 sourced Rule and Language nodes (`namebridge.packs`). *Cross-pack data, ICU and naming profiles done 9 Nov.*
- ✔ **Cross-pack data:** Christian names (Jean / John / Yohana …); places old and new (Burundi 2025, Rwanda 2006, DRC 2015; HDX boundaries). *Christian names done 5 Nov:* 11 names (incl. Mary, Joseph, Emmanuel) in fr, en, sw, rw, rn, ln and ny from Bible translations, 46 proposed cognate edges (`data/crosspack/`). *Places done 5 Nov:* 100 units, 76 sourced changes (Burundi 1962 and 2025, Rwanda 2006, DRC 1966–2015) as Region nodes with `renamed_to` / `merged_into` / `split_into` edges (`data/places/`). *Rwanda gaps closed 5 Nov:* towns modelled as `located_in` their new districts; Kinyarwanda province names from the provinces' official sites. *Gaps closed 5 Nov:* French and Kinyarwanda province names from the trilingual Organic Law 04/2010; Burundi's 42 communes from the 2023 law. *Burundi crosswalk built 5 Nov:* 119 old communes → 42 new, derived from official boundary data (hill points in old commune polygons, area-weighted; `scripts/burundi_crosswalk.py`), all `generated`/`proposed`. *Nyarusange resolved 5 Nov* (CENI 2010; OCHA, USAID, FAO). *Place resolver and Bujumbura's 13 urban communes of 2010 done 5 Nov* (`namebridge.resolve_place`); integrity tests on the place data; current towns placed; Kivu split. *Bandundu city → Kwilu (UNICEF, OCHA) 5 Nov. Place data free of Wikipedia 5 Nov.* *Gitarama → Muhanga sourced 5 Nov (MINEDUC, MININFRA).* *Wiki sources removed 9 Nov.* DRC level-2 (164) and level-3 (519) units and the 25 provincial capitals done 5 Nov from the official RGC boundary data; **Open (items 4 and 8 above):** non-biblical given names; names from other religions' texts wait for G5 condition 3. *9 Nov: 26 more biblical names by count alignment (statistical).*
- ✔ **ICU / CLDR:** set up normalisation, transforms and transform-path logging (§5.4). *Done 9 Nov as `namebridge.normalize` (stdlib; `RESEARCH_LOG.md`).*
- ✔ **Naming profiles (DRC, Rwanda, Burundi):** *done 9 Nov (`data/profiles/`).* sources identified on 26 Oct (CongoNames, CC BY 4.0, 8.05 M names; NESA 2024/25 lists); method fixed (`BENCHMARK_PROTOCOL.md` §2.4). *Built 9 Nov: DRC and Rwanda newborns from published aggregates (no raw data); Rwanda adults (NEC) and Burundi (CENI) from raw lists processed in memory and deleted the same session.* Burundi source decided 28 Oct (G6): NESA elements weighted by CENI 2025 frequencies, Kirundi spelling rules, Forebears as a check.
- ✔ **Sound layer, first pass** (§5.4A, added 28 Oct): in each pack, the sound inventory (digraphs as single sounds), writing conventions for rn, rw, fr, en, sw and ny, and listener confusions, each with a source or marked `hypothesis`. *Schema ready 28 Oct* (`namebridge.schema.pack`). *Sources found 28 Oct:* how «sw», «mw», «rw», «tw», «vy» are actually pronounced ([skw], [mg], [rgw], [tkw], [z]; FSI Kirundi course and Nassenstein). Catholic vs Protestant spelling: only apostrophe and word-division rules documented so far (`RESEARCH_LOG.md`); Mioni (1975) not requested (print only; user, 9 Nov). *9 Nov: glide pronunciation sourced (Demolin 2016, Kochetov 2016, Myers 2006), French pronunciation of Burundians (Nimbona & Simon 2022), Swahili children (Gangji et al. 2015); open: children in Kinyarwanda, Kirundi, Chichewa (item 6).* Dzaleka literacy: no published figure (checked 28 Oct: RMS 2023 has no literacy question; the 2017 socio-economic survey has one, but only in microdata behind a login; its report says refugees were more educated than host communities); the benchmark keeps the share of names written by ear as a varied parameter.
- **Done when:** the first packs load into the graph and pass the validator. ✔ *Met 5 Nov; week 4 complete 9 Nov.*

### Week 5 — 16–20 Nov: pilot corpus (phase 1)

- **Corpus:** aim for about 2,000 sourced relationships for the corridor (§10 says 2,000–10,000).
- ✔ **Negative constraints** (`not_equivalent_to`) and ambiguous paths. *9 Nov: 7 negative constraints from NISR (`attested-variants-2026.1`); enforced by the graph API. Ambiguous paths flagged by the API (Yakobo: James or Jacob), 9 Nov.*
- ✔ **Review workflow:** `proposed` → `reviewed` → `deprecated`; a source and licence register. *Done 9 Nov: `namebridge.review` (append-only log, replayed on reload) and `data/register/sources.json` (60 sources, 12 licences verified, 2 flagged). No review recorded yet: needs people with a role.*
- ✔ **Candidate sources, reviewed 7 Dec** (SOURCE_REVIEW_ONOMAVERSE_WIKIDATA.md): Onomaverse (CC BY 4.0; aggregates usable; its equivalence graph has no source column, so it cannot be used as evidence for an edge (checked 7 Dec)); Wikidata (CC0, but a wiki, so a pointer only). Nothing imported. Earlier: CongoNames reviewed 26 Oct: provenance = DRC state-exam lists 2008–2023; licence CC BY 4.0; real names, so aggregates only. **Remaining:** Onomaverse and Wikidata): review Onomaverse, Wikidata aliases (§7) and CongoNames (`SCOPE.md` §6; real names, so aggregate statistics only) for provenance, coverage and licence before using them.
- ✔ **Graph API** (§12): given a name, return the typed paths to its variants, with confidence and source. *Done 9 Nov: `namebridge.graph_api` (different names that look alike are flagged and kept as candidates; deprecated edges ignored).*
- ✔ **Real-pattern variants, done 7 Dec**: aggregate counts only, in `REALPATTERN_UN1533_AGGREGATE.md`; the raw list was deleted after the count. The UN list has few single-letter l/r or g/k changes; the corridor patterns come from corridor sources.
- ⏸ **Intake guide**: paused by the user (7 Dec 2026): not to be done this semester. The draft `INTAKE_GUIDE.md` (9 Nov) stays as it is, untested with people; testing needs a partner and ethics review.
- **Done when:** the graph is versioned, every edge is sourced and has a confidence level (phase 1 exit), and the graph API answers queries. *G9 closed 16 Nov (professor): the corpus keeps growing in parallel with weeks 6–9, and the public v0.1 release and tag move to week 9.*

### Week 6 — 23–27 Nov: benchmark (phase 2, light week)

⚠ **G4:** the size and targets use the 26 Oct default until the professor confirms.

- ◐ *16 Nov, steps 1–4 of 5 done. Step 4 (`namebridge.benchmark.realism`; limits fixed before the run, commit `4614adc`): first run 6/9; after the user's decisions (more data; F6 judged against chance) the DRC noms also follow the CongoNames corpus-wide letter transitions and **all 9 checks pass**; results identical across processes. Step 5 ready 16 Nov: 300 dev-split pairs on a private page (claude.ai/artifact/HjJQGLYxYtNcxdeu5VYgCv) for the user; answers are read back and compared with `python -m namebridge.benchmark.human_check --compare`. Steps 1–3 (step 3: `namebridge.benchmark.queries`: 18,005 queries incl. reciprocal, child reports, not present, possible name change and 400 U4 searches to refuse; gold labels separate from public files; family splits 60/20/20 with look-alikes in their source's split; temporal holdout of 3,100 later arrivals; SHA-256 manifest, not frozen until G4). Earlier: invented people, families and names (`namebridge.benchmark.world`); records and errors (`namebridge.benchmark.records`: about 89,000 records, 71% written by ear, every by-ear change traced to a pack entry, calibrated to 22% of name values differing between linked records [B14]). Parameters with sources in `data/benchmark/params-2026.1.json`; size re-derived from the realised world: 31,200. Next: gold labels, queries and splits; realism checks; the 300-pair sample.*
- **Synthetic gold set** (§9.1): about **26,000 invented people** (size derived in `BENCHMARK_PROTOCOL.md` §2.1; **31,200 since 16 Nov**, re-derived from the realised world), generated by recombination from the naming profiles. Invented people and families, with the corridor's error types (order, spelling, Christian names, renamed places, typos, incomplete dates, OCR errors), hard negatives with common names, and adversarially similar records.
- **Splits:** by person and family, so the same identity can't appear in both training and test; plus a temporal holdout (later invented records with newer patterns, e.g. renamed provinces).
- **Child-report errors:** first names or nicknames only, and relationships confused, as in a young child's tracing request (`BENCHMARK_PROTOCOL.md` §2.3).
- **Realism checks** before the freeze: the fidelity test and the copy test.
- **Reciprocal pairs** (`CONCEPT-IDEA.md` §5.5A, user's proposal 5 Nov): some sought people also search for the searcher; share *r* varied; some pairs written by the same clerk.
- **Oral-report errors** (§5.4A): names generated as heard and written down by a caseworker with another language's spelling habits, using each pack's conventions and confusions.
- **Done when:** the gold set passes the realism checks, and a sample of 300 pairs has had a human check.

**Checks for week 6 (status updated 7 Dec 2026; the 23 Nov results are kept where they still hold)**

| # | Check | Result | Where |
| --- | --- | --- | --- |
| C1 | Fidelity test (9 pre-registered limits) on the frozen world | ✔ 9/9 pass on the 3 Dec freeze (seed 20261124, after the pre-registered seed rule; seed 20261123 failed one check). The 23 Nov freeze (`63a40e9`) is superseded | `realism.py`; `params-2026.1.json` |
| C2 | Copy test (how often a synthetic name is shared) | ✔ reported (RW 32%, BI 36% of homonyms in the 16 Nov run) | `realism.py` |
| C3 | Size check: people needed for the targets at 26 Oct ratios | ✔ 31,206 people, 31,016 needed, binding: minor precision | `world.py`; `manifest.json` |
| C4 | Query size check: at least 414 findable test queries per key slice | ✔ passes | `queries.py`; `manifest.json` |
| C5 | Reproducibility: rebuild from the frozen commit gives identical file hashes | ✔ 15 of 15 hashes identical on the 3 Dec freeze (commit `b9a6e82`); the file was rewritten on 3 Dec | `FREEZE.json` |
| C6 | Test suite | ✔ 211 pass (23 Nov) | `namebridge/tests` |
| C7 | Human check on 300 pairs (dev split) | ✔ done 23 Nov, and a redone set of 300 pairs on 7 Dec (visible-difference look-alikes, aids on screen): same person 96%, relatives 100%, look-alikes 25%, same-name look-alikes 1 of 13 agree. 23 Nov: Agreement with the gold: same person 99%, relatives 98%, request vs record 100%, shared element 90%, **look-alikes 12.5%** | `comparison.json` (local) |
| C8 | Unrealistic flags from the reviewer | ✔ none of the 300 pairs flagged | `comparison.json` |
| C9 | Look-alike labels: reporting rule | ⏳ the professor has not confirmed it yet. The user decided on 23 Nov: separate stratum, "not verifiable from the record", not counted as correct or wrong (`BENCHMARK_PROTOCOL.md` §5). **For the professor to confirm** (`DECISIONS_OPEN.md`) | `BENCHMARK_PROTOCOL.md` §5 |
| C10 | Soft-gate override (G4, freeze on the 26 Oct ratios) | ✔ recorded 23 Nov, with what may need redoing | `RESEARCH_LOG.md` |
| C11 | G4 levels | ✔ kept as decided on 26 Oct (user, 23 Nov; resolved, 3 Dec); no numeric reference found in the family-tracing field. A change later means regenerating and re-freezing the test and holdout | `RESEARCH_LOG.md` (23 Nov); `G4_REVERSE_STRESS.md` §5B |
| C12 | The look-alike redesign and the F6 band amendment | ✔ applied on 3 Dec (commit `b9a6e82`); the redone 300-pair check was answered on 7 Dec | `RESEARCH_LOG.md` (23 Nov) |

**Done-when, read literally:** the gold set passes the realism checks (C1) and the 300-pair human check is done (C7). The human check did not agree with the gold on the look-alike pairs (C7, C9), so the benchmark is reported with that limit stated.


### Week 7 — 30 Nov–4 Dec: pipeline (phase 2)

✔ **G2** (roles) and **G5** (routing for possible name change) closed 28 Oct.

- **Ingestion:** keep the original name exactly as written, and add parallel normalised forms (§5.3).
- **Transliteration and variants** as hypotheses, with the path that produced each one (§5.4).
- **Blocking:** the strategies in §5.5, aiming for high recall. *9 Nov (user):* families vary names freely, so candidate retrieval must tolerate **any** single edit (insertion, deletion, substitution, doubling; up to 2 for long names), with sourced patterns scored cheaper than arbitrary edits; negative constraints **flag**, never hide, a candidate (user, 9 Nov: the searcher may not remember the spelling); a name alone never confirms (§5.6).
- **Baseline:** deterministic rules and phonetic matching (option 5).
- ◐ **Name-only baseline v0** (3 Dec 2026, , not CPIMS+): Jaro-Winkler on folded names after token blocking; no age or birth year. On the first 1,000 dev queries with a findable answer (16,058 dev records): recall@1 0.575, @5 0.666, @10 0.697, @20 0.743. Below the 0.95 retrieval target (BENCHMARK_PROTOCOL §7), as expected for a name-only baseline. **Remaining:** the CPIMS+-style baseline (Double Metaphone, field boosts) and the full evaluation in week 8.
- ◐ **CPIMS+-style baseline** (algorithm documented from Primero's source on 26 Oct: field boosts, Double Metaphone, score/max, likely/possible; `RESEARCH_LOG.md`. **Remaining:** implement it): Double Metaphone, boosted field match and score/max normalisation, reimplemented from Primero's source.
- ◐ **Access controls on the case side** (§8, §12), on synthetic data: roles, an access log, and the retention and deletion flow. *3 Dec 2026:* roles (public, advocate, caseworker; no law-enforcement role), protected routing, purpose check, retention refusal and a hash-chained audit log are built and tested (`namebridge/src/namebridge/access.py`, `tests/test_access.py`, 8 tests). **Remaining:** the deletion flow (retention is refused, but nothing deletes yet) and wiring the controls to the case schema's records. Person and family views kept separate.
- ◐ **Consent and lawful basis** (§8 control 4; *schema done 28 Oct:* every case record must carry `lawful_basis` and `sharing`): every case record stores why it may be used and with whom it may be shared.
- ◐ **Protected-person flags** (§8 control 7; *schema done 28 Oct:* flags force the protected route, minors and possible name changes must be flagged), including **"possible name change"** candidates (`NAME_CHANGE.md` rule 2): minors, trafficking, domestic violence, asylum, witness protection, or a person who may not wish to be found. Flagged cases are suppressed or routed separately; every case involving a minor is flagged.
- ◐ **Sound comparison** (*3 Dec 2026:* first version in `namebridge/src/namebridge/sound.py`, tests `tests/test_sound.py`: names read into sounds with the pack's spelling rules, longest match, compared with a weighted edit distance where listener-confused sounds cost 0.3. One reading per name, no set of readings yet; evaluated on the benchmark (3 Dec 2026, `namebridge/src/namebridge/benchmark/sound_eval.py`; dev split, first 1,000 queries; re-ranks the name-only baseline's candidate pool; 944 queries have the true person in the pool). **Result: the sound comparison alone does not beat spelling.** recall@20: Jaro-Winkler 0.789, sound 0.764, average 0.781. By how the sought person's records were written: by ear 0.802 / 0.774 / 0.794 (n = 829); self or document 0.696 / 0.687 / 0.687 (n = 115). Possible reasons, not yet tested: one reading per name (no set of readings); the benchmark's by-ear errors were made by the same pack rules, so this test is partly circular (`DATA_RULES` DR-1.7 / T17). Not a reason to add sound weight to the score yet. Remaining: set of readings with their rules; a non-circular test (real ear-written names) **Sound comparison** (§5.4A; a **core field** since 28 Oct, because many names are written by someone else: children, adults who cannot read, and clerks writing in another language): read each name into its pack's sound sequence and compare with confusion-weighted costs, next to spelling; report it against the Double Metaphone baseline, per slice of who wrote the name.
- **IPA as the sound layer's internal format** (decided by the user, 5 Nov): each spelling is read into a *set* of possible IPA sequences, each with the rule that produced it, and compared on sound features (e.g. r/l close, r/k far). IPA is never stored as a person's true pronunciation, never shown to or typed by caseworkers, and never decides a match alone (T17). Tasks: (1) ◐ make the packs' sound fields strict IPA: **validator added 3 Dec 2026** (`namebridge/src/namebridge/ipa.py`, `tests/test_ipa.py`). It refuses spelling (`/sw/`, `/rw/`), descriptions ("prenasalised stops", "(silent h)") and non-IPA characters, and it fails on any new problem. **33 existing problems are pinned as known** in the test: the pack authors must fix them (the listener-confusion entries are spellings, not sounds), and the list shrinks as they do; (2) evaluate open-source spelling-to-IPA and sound-feature tools (Epitran, PanPhon: coverage of Kinyarwanda, Kirundi, Swahili, French not yet checked).
- **Reciprocal search** (`CONCEPT-IDEA.md` §5.5A, user's proposal 5 Nov): requests matched against registered people and, crossed, against other requests; standing searches; the sought person's details never shown to a searcher; no independence credit for pairs written by the same clerk. Report the gain with and without it.
- **Restricted name-change layer: not built this week.** Approved with conditions (G5, 28 Oct): build only after (1) a sourced pattern set, (2) the access controls above pass their tests, and (3) a legal check of religion as sensitive data. Track as a post-week-7 item; threat T16.
- **Done when:** the baseline runs on the benchmark and gives results; the access log records every read of case data; a flagged synthetic case never appears in an ordinary search.

### Week 8 — 7–11 Dec: model and evaluation (phase 2)
**Status (7 Dec 2026, closed for the report):** the methods were run and compared on the frozen benchmark (`docs/WEEK8_COMPARISON_1000_QUERIES.md`, `docs/EVALUATION_REPORT_v0.1_DRAFT.md` §4b and §10). Done: name-only, CPIMS-style (best on test at @1 and @10), name and sex score, sound layer, alignment score (new; below CPIMS-style), Splink (reproducible; weakest at @1, cause diagnosed, variant not confirmed). Paired tests done on dev and on test. Found and fixed: id tie-break leak. **Still open:** Splink variant with labelled m (not confirmed); graph features; calibration and thresholds; full evaluation with slices per language and fairness; commercial option.


- **Splink** with name, age or date, place and family evidence; term-frequency adjustments (§5.6).
- **Graph features:** add graph-derived comparisons, and make sure one graph path isn't counted twice.
- **Calibration and thresholds:** separate thresholds for retrieval, review priority and confirmation.
- **Evaluation:** deterministic, Splink only, graph expansion only, and hybrid; metrics from §9.2 reported per language and per fairness slice; name-only search reported separately from full-evidence resolution; results on the temporal holdout.
- **Commercial option** (option 4): run it on the same benchmark only if a free evaluation licence exists and no data leaves our machine; otherwise record it as not tested.
- **Done when:** there are results for every option tested.

### Week 9 — 14–18 Dec: explain and publish (phase 2)

- ◐ **Explanation view** (§5.7; *3 Dec 2026:* `namebridge/src/namebridge/case_view.py`, 3 tests: read-only HTML pair view with minimum fields, sensitive values absent, decision history and needs-review status, all text escaped; changes stay with the caseworker commands): a simple local view that shows two records side by side, the path that produced the candidate, and the weight of each field. The actions are same, different, possible and insufficient evidence.
- ◐ **Progressive disclosure** (§8 control 8; *3 Dec 2026:* minimum view and logged, one-at-a-time sensitive fields with a reason, caseworker only, in `access.py`, 17 tests on synthetic data; not yet wired to the review page): the reviewer first sees the minimum evidence; sensitive fields open only on request, and each opening is logged.
- ◐ **Challenge and correction** (§8 control 9; *3 Dec 2026:* `namebridge/src/namebridge/corrections.py`, 4 tests: decisions, challenges and reversals are kept in a hash-chained log, a name alone never confirms, a reversal flags dependent decisions `needs_review`; not yet wired to the graph edges or the review page): a match decision can be challenged and reversed, and corrections reach the graph edges and decisions that depended on it (§13 question 10).
- **Evaluation report:** results, limits (synthetic data only), and how the scores compare with the design judgments in §6.
- **Release v0.1:** graph, packs, code, benchmark generator, report. The release note states the corpus count against CONCEPT-IDEA §10 (G9, closed 16 Nov), and the result of the investigator review per stratum.
- **Investigator review** (decided 16 Nov with the professor): the student source-checks the 74-edge sample (`DATA_RULES.md` DR-1.5) any time before the release.
- **CPIMS+ synonym export:** reviewed, high-confidence attested variants only, as search synonym lists. Plus a design note for the companion service over the Primero API.
  - *7 Dec 2026, paused by the user:* no export yet. No high-confidence attested entry today (the 0.8 attested relations are negative constraints); the 113 Christian-name concepts need a user decision under the religion rule. See `SYNONYM_EXPORT_STATUS.md`.
- **Semester summary** for the professor.
- **Done when:** the phase 2 exit is met: offline results, and no live case decisions; controls 4, 7, 8 and 9 pass their tests on synthetic data.

## After the semester

| When | What | Condition |
| --- | --- | --- |
| Jan–Mar 2027 | More packs (Lingala, Mashi and other eastern DRC languages); native-speaker review of existing packs | None |
| Jan 2027 on | Open research questions (§13), especially 1, 3, 4 and 7 | None |
| Jan 2027 on | CPIMS+ companion service over the Primero API (separate service, Apache-2.0) | Needs an agency running CPIMS+ for testing beyond synthetic data |
| When ready | Phase 3: shadow pilot beside an authorised tracing workflow | Needs a partner (e.g. REFUNITE, the Red Cross, UNHCR) and real data under their rules |
| After phase 3 | Phase 4: controlled deployment; federation only if needed | Phase 3 exit criteria met |
| Final phase | Offer NameBridge free of charge to the tracing organisations **and to Fraternidade Sem Fronteiras (FSF)**, for its work with children in care (foster children, the Órfãos do Congo project). FSF does not run the system: it uses the intake guide and refers cases to an authorised tracing service such as the Red Cross. Cases involving minors follow the protected-person rules (§8, control 7). Details: `CONCEPT-IDEA.md` §10, "Final phase" | Tested result in hand. Open source; no sale (humanitarian work); licences may be offered where useful (G7, 28 Oct) |
