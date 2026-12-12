# NameBridge: handover

*For the next student. State as of 12 Dec 2026 (release `v0.1`). Written so that a competent Python or data student who has never seen the project can continue it. Every path, count and command below was checked against the repository on that date; the checks are listed in Appendix A.*

**Who is who.** The "user" in the repository's documents is the student who ran the project until this handover. The "professor" is the NYU supervisor. After handover, the new student takes the user's role. Decisions recorded as the user's stay in force unless the gate table says they need the professor again.

## Table of contents

0. Read this first
1. What the project is, and its limits
2. Current state (numbers and results)
3. Set-up
4. Repository map
5. Running things: benchmark, tests, validators, evaluations, the test-split rule
6. Adding a language pack, an edge, a source, a review
7. Data rules and the religion guard
8. Decisions and gates: who decided what
9. Open items, owners and next steps
10. Known issues and traps
11. First-week checklist
- Appendix A. What was checked for this handover

---

## 0. Read this first

- **Synthetic data only.** No real case data, no real name lists in the repository, no real person's record. This is a research prototype. It makes no decision about any real person.
- **Not for government or law-enforcement users.** Governments and law enforcement are not users (gate G2). Read `docs/SCOPE.md` section 4 before you write any code or text.
- **The repository is public** (`https://github.com/Ethical-Tech-CoLab/Fraternity.git`). Any clone made before 12 Dec 2026 holds the old history. Re-clone `main`.
- **Never run the evaluation on the TEST split again without the user's approval.** See section 5.5.
- **Never open, print or copy rows of raw source files** (CENI, CongoNames, NEC, NISR candidate lists). See section 7.
- **Check the gate table before any task** (section 8). If a task is listed as blocked by an open hard gate, stop and ask.

---

## 1. What the project is, and its limits

**NameBridge** is cross-border name intelligence for missing-person search. A person's name is often written differently in different countries, languages and registers. NameBridge helps a tracing caseworker find candidate records for the same person, or for a relative, across those differences. It never confirms identity on its own.

It has four parts:

1. **A public Name Knowledge Graph** (`namebridge/data/graph/`): name nodes and typed, sourced edges. Each edge has a source, a licence, a confidence and a review status. The graph holds names and naming knowledge only, never people.
2. **Language packs** (`namebridge/data/packs/`): naming rules for each naming system (Kinyarwanda, Kirundi, Congolese Swahili and Lingala, the last two in one pack).
3. **A synthetic benchmark** (generated in `namebridge/build/benchmark/`, not committed): invented people, families, records and queries, used to compare matching methods.
4. **Matching and access code** (`namebridge/src/namebridge/`): scoring methods, review and correction workflow, access control and an audit log, and a read-only pair view.

**Corridor (pilot):** Great Lakes to Malawi, meaning DRC, Burundi and Rwanda to Dzaleka refugee camp. Records are in French and English. The reasoning is in `docs/SCOPE.md` section 1.

**Allowed purposes** (`docs/SCOPE.md` section 3):
1. Finding candidate records of a missing person across differently written names, for an authorised tracing service.
2. Finding possible relatives, as candidates for human review. Never as an inferred relationship.
3. Research on the open name graph, the packs, and an evaluation on synthetic data.

**Prohibited uses** (`docs/SCOPE.md` section 4; the code and docs state them too):
- public reverse lookup of a person, or any search open to anonymous users;
- automatic identity confirmation, or any action taken on a name-only score;
- inferring family relationships automatically;
- inferring ethnicity, clan, religion or gender from a name as a fact;
- locating people for immigration enforcement, deportation, repatriation screening, prosecution, surveillance or debt collection;
- disclosing a location or contact details because of a high score;
- ingesting scraped social-media data, or any real case data, in this semester;
- storing raw biometrics;
- using NameBridge output as evidence of credibility in refugee status, resettlement or citizenship decisions;
- searches to expose or verify a person's identity against their will, including alleged perpetrators;
- adding LLM-generated name equivalences without a source (they enter only as `proposed`);
- one global threshold for every decision.

**Design rules that follow from these limits:**
- A name alone never confirms a match and never reaches the confirmation step (`docs/BENCHMARK_PROTOCOL.md` section 7).
- Every graph edge has a source. Edges from attested sources can be `reviewed`. Generated edges can only be `proposed`.
- Etymological cognates are for low-weight query expansion, not automatic equivalence (`docs/CONCEPT-IDEA.md` section 3).
- Kinship is never inferred from a shared surname. In Rwanda, siblings usually have different names, and sharing a surname is weak evidence of kinship (`docs/CONCEPT-IDEA.md` section 2.2; `docs/SCOPE.md` section 1).

**Licences:** code is Apache-2.0 (`namebridge/LICENSE`). Name graph and packs are CC BY 4.0 (`namebridge/data/LICENSE`). The project stays open source with no sale (gate G7). Third-party sources keep their own licences, recorded in `namebridge/data/register/sources.json`.

**Phases.** The plan has phases 0 to 4 (`docs/CONCEPT-IDEA.md` section 10). Phases 0 to 2 were worked through this semester, on synthetic data. The phase 2 exit (offline results, no live decisions) is met on paper, with the open items in section 9. Phases 3 and 4 (real data, a shadow pilot, controlled deployment) need a tracing partner and a lawful basis. They do not start by themselves (section 9).

---

## 2. Current state (12 Dec 2026)

### 2.1 Numbers

| Item | Value | Where it comes from |
| --- | --- | --- |
| Graph nodes | 1,833 | `namebridge/data/graph/nodes.jsonl` (line count, checked) |
| Graph edges, all | 1,655 | `edges.jsonl` (line count, checked) |
| Name-relationship edges | **503** | `historical_cognate_of` 446, `contains_morpheme` 42, `not_equivalent_to` 12, `orthographic_variant_of` 3 |
| Basis of the 503 | attested 172, aligned 286, generated 42, statistical 3 | counted from `edges.jsonl` |
| Confidence of the 503 | 0.4: 286; 0.6: 163; 0.7: 43; 0.8: 11 | counted from `edges.jsonl` |
| Review status of the 503 | **reviewed 67, deprecated 7, proposed 429** | counted from `edges.jsonl`; 74 decisions in `data/reviews/reviews.jsonl` |
| Place edges (not counted as name edges) | 1,152 | `located_in` 924, `merged_into` 170, `split_into` 24, `renamed_to` 21, `continues_as` 13 |
| Language packs | 3 files: `rw-kiny-2026.1`, `bi-kirundi-2026.1`, `cd-swc-ln-2026.1` | `namebridge/data/packs/` |
| Given-name export | 38 forms in 9 groups (attested in 2 or more translations) | `namebridge/data/exports/given-name-equivalents-2026.1.json` |
| Sources in the register | 65; 12 with licence verified; 2 with a concern noted | `namebridge/data/register/sources.json` |
| Benchmark people | 31,200 invented people in 8,881 families | `build/benchmark/manifest.json` |
| Benchmark records | 88,903 | `build/benchmark/gold/records.jsonl` |
| Benchmark queries | 19,764 (14,276 one-sided, 5,088 reciprocal, 400 adversarial) | `build/benchmark/gold/queries.jsonl` |
| Look-alike people | 1,226 | `build/benchmark/manifest.json` |
| Temporal holdout | 3,123 people, 8,857 records, 2,331 queries | `build/benchmark/manifest.json` |
| Frozen benchmark | seed 20261124; 15 files; 15 of 15 SHA-256 hashes match | `namebridge/data/benchmark/FREEZE.json` |
| Tests | **300 passing** (`pytest -q`, about 12 s) | run on 12 Dec 2026 |
| Release | tag `v0.1`, 12 Dec 2026 | `git tag` (see section 10, item 2) |

**Count against the target.** `docs/CONCEPT-IDEA.md` section 10 asks for 2,000 to 10,000 sourced name relationships. The release has 503. The semester projection was 800 to 1,000 (gate G9). The release note states this.

### 2.2 Results (synthetic data only)

Retrieval target: **recall@20 of 0.95** (`docs/BENCHMARK_PROTOCOL.md` section 7). **No method meets it.** The best method on dev reaches 0.80.

Dev split, first 1,000 queries with a findable answer. Re-run and reproduced on 12 Dec 2026 for the rows marked (r):

| Method | @1 | @5 | @10 | @20 |
| --- | --- | --- | --- | --- |
| Jaro-Winkler, name only (r) | 0.593 | 0.674 | 0.704 | 0.747 |
| Name and sex score (r) | 0.598 | 0.679 | 0.711 | 0.751 |
| CPIMS-style, Double Metaphone (r) | **0.624** | **0.734** | **0.765** | **0.804** |
| Alignment score (report, re-run 12 Dec after the fold change) | 0.605 | 0.691 | 0.718 | 0.747 |
| Splink, name and sex, trained m (report) | 0.376 | 0.576 | 0.672 | 0.742 |
| Splink, with province, trained m (r) | 0.475 | 0.646 | 0.723 | 0.779 |
| Splink, name and sex, labelled m (r) | 0.520 | 0.678 | 0.723 | 0.747 |
| Splink, with province, labelled m (r) | 0.587 | 0.719 | 0.752 | 0.785 |

"(report)" means the value is from `EVALUATION_REPORT_v0.1_DRAFT.md` and was not re-run for this handover.

Held-out test split, one run per method (7 Dec 2026; labelled-m Splink on 12 Dec 2026, approved by the user). Not reproduced in this handover, because the test split must not be used again (section 5.5):

| Method | @1 (95% Wilson CI) | @10 |
| --- | --- | --- |
| CPIMS-style, Double Metaphone | 0.625 (0.595 to 0.654) | 0.778 |
| Alignment score | 0.597 | 0.721 |
| Name and sex score | 0.586 | 0.717 |
| Splink, labelled m, name and sex | 0.537 | 0.723 |
| Name only (Jaro-Winkler) | 0.574 | 0.708 |
| Splink, trained m | 0.422 | 0.679 |

Paired tests (exact McNemar, bootstrap): on test, CPIMS-style beats the name and sex score at @1 (p = 0.003) and at @10 (p below 0.001). On dev, the @1 difference is only suggestive (p = 0.048), and the alignment score's @1 difference is not established. Full numbers: `docs/EVALUATION_REPORT_v0.1_DRAFT.md` sections 4, 4b and 10.

**Human check (300 pairs, by the student, with aids on screen).** Same person 95% (104 of 110 decided). Relatives 100% (50 of 50). Look-alike pairs 25% (14 of 57). Same-name look-alikes: 1 of 13 agreed (11 said "same"). The records do not separate look-alikes, which is a finding. Note: `docs/RESEARCH_LOG.md` (7 Dec) gives 96% for same person, the report gives 95%. Use the report's figure and its denominator.

**Web cross-check of the 429 proposed edges** (search-based, not a review): 174 supports, 227 partly, 28 not found, 0 contradicts. Files: `docs/CROSSCHECK_REMAINING_EDGES.md`, `docs/CROSSCHECK_ATTESTED_COGNATES_2026-12-12.md`, `docs/CROSSCHECK_STATISTICAL_COGNATES_2026-12-12.md`.

### 2.3 What the results do and do not show

- They measure methods on **this generator**. The benchmark has invented people, and the errors it adds are the ones the author knows about. Real errors may behave differently. Only a partner with real, governed data can test that (`docs/BENCHMARK_PROTOCOL.md` section 9).
- Look-alike pairs (different people with the same or near names) cannot be told apart from the record. They are reported as a separate stratum and are not counted as right or wrong in headline numbers.
- Province is a low-confidence field. It is not reported on test.
- Sound comparison does not beat spelling on this benchmark. The test is partly circular, because the same rules made the by-ear errors (`docs/EVALUATION_REPORT_v0.1_DRAFT.md` section 7).
- Age and birth year are not used by any score (gate G10).

---

## 3. Set-up

All commands run from the `namebridge/` folder. The first block is from `namebridge/README.md`, with one change and one step added, both verified on 12 Dec 2026 in a clean copy of the repository with Python 3.9.6.

```sh
cd namebridge
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip   # needed: see note 1
.venv/bin/pip install -e '.[dev,research]'      # README says '.[dev]': see note 2
.venv/bin/pytest -q                              # expect: 300 passed
```

**Note 1 (Python 3.9 pip).** The Python 3.9 venv ships pip 21.2.4. I checked that without the upgrade, `pip install -e .` fails: "editable mode currently requires a setuptools-based build". The upgrade makes it work. Local Python is 3.9.6; `pyproject.toml` says `>=3.9`. Splink prints an end-of-life warning on 3.9. That is harmless.

**Note 2 (research extra).** `.[dev]` alone installs pytest only. Then `pytest` stops with two collection errors (`tests/test_cpims_baseline.py` needs `metaphone`; `tests/test_splink_labelled_m.py` needs `pandas`). CI installs `.[dev,research]` (`.github/workflows/namebridge-tests.yml`), and so should you. The research extra holds Splink 4.x and Metaphone. Both were approved by the professor on 7 Dec 2026 (see section 8).

**Test suite depends on the full repository.** `tests/test_intake_guide.py` reads `../docs/INTAKE_GUIDE.md`. If you copy only `namebridge/` elsewhere, that one test fails with "file not found". Keep the whole repository.

Validators (verified, output in quotes):

```sh
.venv/bin/python -m namebridge.schema.name_graph data/graph        # "data/graph: valid"
.venv/bin/python -m namebridge.schema.pack data/packs/*.json        # "valid"
```

CI runs the same two validators after the tests (`.github/workflows/namebridge-tests.yml`).

---

## 4. Repository map

### 4.1 Top-level folders and files

| Path | What it is |
| --- | --- |
| `README.md` | Project entry point: why it exists, the structure of `docs/`, sourcing discipline. Part of the wider research project. |
| `CLAUDE.md` | Working rules for the AI assistant: gates first, raise and close gates, sources, cross-cutting rules, commit after each change set. Read it: its rules apply to you too. |
| `CONCEPT.md` | The earlier situation-research method (four pathways, sourcing discipline). Reference only. |
| `RESEARCH_BACKGROUND_DOCUMENT.md` | Background from the earlier situation research. Reference only. |
| `.github/workflows/namebridge-tests.yml` | CI: Python 3.10 and 3.12; `pip install -e '.[dev,research]'`; `pytest -q`; both validators. Runs on pushes that touch `namebridge/`. |
| `docs/` | All project documents (about 60 files, English). Start with `TIMETABLE.md`, `CONCEPT-IDEA.md`, `SCOPE.md`, `DATA_RULES.md`, `BENCHMARK_PROTOCOL.md`, `RESEARCH_LOG.md`. `docs/cases/` holds one situation analysis per camp, from the earlier research. |
| `namebridge/` | The code, the data and the tests. This is the package, with its own README and `pyproject.toml`. |
| `.DS_Store`, `.gitignore` | macOS metadata and ignore rules. Ignore. |

### 4.2 `docs/` (the ones you will use)

| File | Use it for |
| --- | --- |
| `TIMETABLE.md` | **Gate table** (top), weekly plan, progress since 9 Nov, open items, after-semester plan |
| `CONCEPT-IDEA.md` | The design: sections 1 to 6 (problem, graphs, pipeline, sound layer, reciprocal search, evidence model), section 9 (evaluation), section 10 (phases), section 11 (pack specification) |
| `SCOPE.md` | Corridor, users, purposes, prohibited uses, sources S1 to S18 |
| `DATA_RULES.md` | Data classes, DR-1 (what may enter the repo), DR-1.5 (investigator review), DR-2 to DR-5 |
| `THREAT_MODEL.md`, `DPIA.md` | Misuse threats; desk data-protection assessment (a statutory DPIA is needed before any partner phase) |
| `BENCHMARK_PROTOCOL.md` | Synthetic world, splits, metrics, fairness slices, error costs (section 7), procedure |
| `EVALUATION_REPORT_v0.1_DRAFT.md` | The results, with limits. Titled "final" on 12 Dec; professor sign-off not recorded |
| `RELEASE_NOTE_v0.1_DRAFT.md` | What `v0.1` contains and the counts against section 10 |
| `SEMESTER_SUMMARY_2026-12-14.md` | Summary for the professor |
| `RESEARCH_LOG.md` | Dated log of sessions, sources, decisions, overrides. Newest entries are at the bottom. Read the 2026-12-07 and 2026-12-12 entries first |
| `SCHEMA.md` | Plain-language version of the graph and pack schemas |
| `INTAKE_GUIDE.md` | What to record when a child or family is looking for relatives (for FSF and intake staff). Tested by `tests/test_intake_guide.py` |
| `NAME_CHANGE.md` | Cross-cutting rules for deliberate name change in exile. Applies in every context |
| `IRB_DETERMINATION.md` | Gate G3 analysis (public name lists are not human subjects research; option A chosen) |
| `LEGAL_CHECK_MUSLIM_NAMES.md` | Research summary on religion as sensitive data (legal check not taken; see section 7) |
| `DECISIONS_OPEN.md` | Decisions still open, and decided items struck through with their source |
| `BRIEF_PROFESSOR_2026-12-12.md` | The latest brief to the professor, with the one optional request |
| `SYNONYM_EXPORT_STATUS.md` | Status of the CPIMS+ synonym export (done 12 Dec, given-name export) |
| `G4_REVERSE_STRESS.md`, `GATE_EXAMPLES.md` | Error costs and worked examples for gates G4 and G5 |
| `REVIEW_SHEET_74_EDGES.md`, `CROSSCHECK_74_EDGES.md`, `SPELLING_VARIANTS_74_EDGES.md`, `REVIEW_RESULTS_74_EDGES.md`, `RECORD_DECISIONS_74_EDGES.sh` | The 74-edge investigator sample: the review sheet, the web cross-check, spelling notes, results, and `RECORD_DECISIONS_74_EDGES.sh`, the script that recorded those 74 decisions. It has already run and appends to the review log, so do not run it again |
| `CROSSCHECK_REMAINING_EDGES.md`, `CROSSCHECK_ATTESTED_COGNATES_2026-12-12.md`, `CROSSCHECK_STATISTICAL_COGNATES_2026-12-12.md` | Web cross-checks of the 429 proposed edges (section 2.2) |
| `WEEK8_COMPARISON_1000_QUERIES.md`, `COMPARISON_SAME_QUERIES_2026-12-07.md` | Method comparisons on the same dev queries; the tie-break leak story |
| `REGION_TABLE_STATUS.md`, `ONOMAVERSE_SAMPLE_CHECK.md`, `SOURCE_REVIEW_ONOMAVERSE_WIKIDATA.md`, `REALPATTERN_UN1533_AGGREGATE.md`, `AGE_ESTIMATION_RESEARCH.md` | Smaller checks and source reviews (see their headings) |
| `DZALEKA_SITUATION_RESEARCH.md`, `SOLUTIONS.md`, `comparison.md`, `TIMELINE_SO_FAR.md`, `ONLINE_MICROWORK.md`, `MEETING_2026-10-28.md`, `EVALUATION_DRAFT.md`, `BRIEF_PROFESSOR_2026-12-03.md`, `THREAT_MODEL.md` (already listed above) | Context. `SOLUTIONS.md`, the situation research and `comparison.md` are kept for reference and are not used for NameBridge |

### 4.3 `namebridge/`

| Path | What it is |
| --- | --- |
| `README.md` | Set-up and the commands for each step (this handover checks them in section 5) |
| `pyproject.toml` | Package metadata. Extras: `dev` (pytest) and `research` (splink 4.x, metaphone). Python `>=3.9` |
| `LICENSE` | Apache-2.0 (code) |
| `data/` | The public data: graph, packs, datasets, register, reviews, exports, benchmark parameters and freeze record. See 4.4 |
| `src/namebridge/` | The package. See 4.5 |
| `scripts/` | One-off build scripts that create the data (profiles, alignments, register). See 4.6 |
| `tests/` | The regression suite: 38 files, 300 tests. Every change must pass it |
| `build/` | Generated output, git-ignored. Benchmark world (`build/benchmark/`), review pages, week 8 outputs. Safe to delete; rebuild it |
| `.venv/` | Your local virtual environment. Git-ignored. Not part of the project |
| `.pytest_cache/` | Pytest cache. Git-ignored |
| `src/namebridge.egg-info/` | Packaging metadata, git-ignored |

### 4.4 `namebridge/data/`

| Path | What it is |
| --- | --- |
| `graph/nodes.jsonl`, `graph/edges.jsonl` | The public Name Knowledge Graph. **Generated by the loaders**, so edit the datasets, not these files |
| `packs/TEMPLATE.json` | Template for a new language pack |
| `packs/rw-kiny-2026.1.json`, `packs/bi-kirundi-2026.1.json`, `packs/cd-swc-ln-2026.1.json` | The three loaded packs |
| `crosspack/given-names-2026.1.json` | Given names attested across translations (Bible translations as provenance, not as labels on people) |
| `variants/attested-variants-2026.1.json` | Attested spelling variants and negative constraints (`not_equivalent_to`), each with a source |
| `variants/morphemes-2026.1.json` | Name parts (morphemes), with sources |
| `places/places-2026.1.json` | Place-name changes: renamed, merged, split (Burundi 1962 and 2025, Rwanda 2006, DRC 1966 to 2015) |
| `places/province_centres.json` | Coordinates of administrative centres, used by `regions.py`. **Not a places dataset** (see section 10, item 1) |
| `profiles/*.json` | Naming profiles: element frequencies from published aggregates (DRC, Rwanda) or from raw lists processed in memory (Burundi, Rwanda adults) |
| `register/sources.json` | Register of every source cited by a graph edge: URL, licence, how verified, use, concerns |
| `reviews/reviews.jsonl` | Append-only review log (74 decisions). The source of truth for review status |
| `reviews/sample-2026-11-16.json` | The fixed 74-edge sample. **Never re-drawn** |
| `exports/given-name-equivalents-2026.1.json` | The CPIMS+ given-name export (38 forms, 9 groups) |
| `benchmark/params-2026.1.json` | Generator parameters. Each has a value, a source and a confidence |
| `benchmark/FREEZE.json` | The freeze record: seed, code commit, file hashes, the seed history, the 12 Dec relabel |
| `LICENSE`, `README.md` | CC BY 4.0; the data README |

### 4.5 `namebridge/src/namebridge/`

**Graph, packs and sources**
- `schema/name_graph.py`: schema and validator for the public graph (edge types, confidence bases, review statuses, reviewer roles, endpoint rules).
- `schema/pack.py`: pack template and validator (required fields, forbidden attributes, sound fields).
- `schema/__init__.py`: the forbidden-field list (ethnicity, clan, religion and related words, in French, Kirundi/Kinyarwanda and Swahili). Shared by all validators.
- `schema/case_graph.py`: schema and validator for the protected case graph. Schema only.
- `schema/ingest.py`: allowlist for CPIMS+/Primero field ingestion.
- `packs.py`: loads packs as Language and Rule nodes (no name-to-name edges).
- `crosspack.py`: loads given-name datasets as NameConcept and NameForm nodes, with proposed `historical_cognate_of` edges.
- `variants.py`: loads attested variants and negative constraints.
- `places.py`: loads place-name changes as Region nodes with change edges.
- `review.py`: review workflow (`queue`, `sample`, `record`), append-only log, replay on each reload.
- `graph_api.py`: given a name, the typed paths to its variants, with confidence, sources and review status. Names only, never people.
- `resolve_place.py`: given a place as a person or record gives it, returns every place it can mean, in both directions in time, with the path.
- `regions.py`: distance between two provinces from administrative centres. Low confidence by default.
- `normalize.py`: parallel search forms, with a logged transform path.
- `ipa.py`: strict IPA check for the sound fields of packs.
- `variants.py`, `places.py` and `crosspack.py` all reuse the `merge` function from `packs.py`.

**Matching and decisions**
- `similarity.py`: Jaro-Winkler on folded forms (standard library only).
- `score.py`: probabilistic name-and-sex score (standard library only).
- `alignment.py`: alignment score with operation weights learned from labelled pairs.
- `sound.py`: sound comparison, one reading or a set of readings (standard library only).
- `fuzzy.py`: spelling-tolerant blocking (two letters; chosen by the investigator on dev).
- `tiebreak.py`: neutral tie-break for ranked lists. Replaced the record-id tie-break, which leaked the answer.
- `decision.py`: "when in doubt, stop": turns evidence into a status. Any status other than strong evidence stops for a person. A child is never confirmed on names alone. Thresholds are passed in by the caller.
- `access.py`: roles, purpose check, retention, deletion, progressive disclosure, a hash-chained audit log.
- `corrections.py`: match decisions, challenge and reversal. A reversal flags dependent decisions `needs_review`.
- `case_view.py`: read-only HTML pair view. Minimum fields, sensitive values absent, text escaped.

**Benchmark (`benchmark/`)**
- `world.py`: step 1. Invented people, families and names, from the profiles and pack rules. Checks its own size.
- `records.py`: step 2. Records with the errors of the protocol (order, age, place, spelling, listener confusion, typos, OCR, name change).
- `queries.py`: step 3. Queries, gold labels, train/dev/test/holdout splits by family, look-alike placement, the temporal holdout.
- `realism.py`: step 4. Nine realism checks, run before a freeze.
- `sample_size.py`: derives the minimum benchmark size from the targets.
- `baseline.py`: name-only baseline (Jaro-Winkler, token pool).
- `cpims_baseline.py`: CPIMS-style baseline with Double Metaphone and field boosts. Reimplemented from Primero's open source. Not the Primero code.
- `score_eval.py`: evaluates the name-and-sex score.
- `align_eval.py`: evaluates the alignment score.
- `sound_eval.py`: evaluates the sound comparison (`--method single` or `set`).
- `spelling_eval.py`: evaluates spelling-tolerant blocking (`--edits`, default 2). Dev only, in code.
- `splink_eval.py`: Splink model with or without province; `--labelled-m` takes m from labelled train pairs.
- `human_check.py`: samples 300 pairs for the human check and writes them to `build/benchmark/human_check/`. `--compare` reads an answer key. Do not re-run it casually.
- `human_check_page.html`: the page used for the human check.

### 4.6 `namebridge/scripts/`

| Script | What it does (first line of its docstring, shortened) |
| --- | --- |
| `build_source_register.py` | Builds `data/register/sources.json` from the datasets' own source lists. **Currently fails** (section 10, item 1) |
| `burundi_crosswalk.py` | Burundi 2025 reform: maps each old commune to the new communes. Needs external public inputs not in the repository (listed in its docstring); not run for this handover |
| `build_profile_congonames.py` | DRC profile from the CongoNames authors' published aggregate tables (no raw list) |
| `build_profile_nisr.py` | Rwanda newborn profile from NISR's published aggregate tables (no raw list) |
| `build_profile_nec.py` | Rwanda adult profile from NEC candidate lists. **Reads a raw list**: DR-1 applies |
| `build_profile_ceni.py` | Burundi profile from CENI 2025 candidate lists. **Reads a raw list with an ethnicity column**: DR-1.7 applies |
| `build_profile_bi_derived.py` | Derived Burundi profile (gate G6 basis) |
| `align_bible_names.py` | Proposes forms of biblical names by count alignment across translations |
| `add_aligned_names.py` | Adds pre-screened alignment proposals to the cross-pack dataset |
| `build_crosspack_bible.py` | Extends the given-name dataset from openly licensed Bible translations |
| `build_morphemes.py` | Builds `contains_morpheme` edges from frequent names to sourced name parts |

---

## 5. Running things

### 5.1 Build the synthetic benchmark

The benchmark is built in three steps, in order. Output goes to `build/benchmark/` (default) and is not committed.

```sh
.venv/bin/python -m namebridge.benchmark.world            # default size and seed from data/benchmark/params-2026.1.json
.venv/bin/python -m namebridge.benchmark.records          # records with errors for the same world
.venv/bin/python -m namebridge.benchmark.queries          # full build: public/, gold/, holdout/, manifest.json (fails if too small)
```

- `world`, `records` and `queries` each take `--out <folder>`. Use the same folder for all three.
- The README's small example, `world --people 3000 --seed 7 --out /tmp/small`, **exits with status 1 by design**: "too small: 3001 people, the targets need 31643". It still writes a small world for quick tests. Use it only for that.
- The size is derived, not chosen (`benchmark/sample_size.py`). The generator re-checks its own size on every run.
- `realism.py` runs the nine realism checks (`.venv/bin/python -m namebridge.benchmark.realism`). It prints its JSON result and exits with an error if any check fails. Its `--people` option is optional.

**Check against the freeze.** Build into a scratch folder, not into `build/benchmark/` if you want to keep the current copy. Then for each of the 15 keys in `namebridge/data/benchmark/FREEZE.json` under `frozen_files_sha256`, compare the SHA-256 of `<scratch>/<key>` (for example with `shasum -a 256`) with the value. On 12 Dec 2026 I built into a scratch folder with the three commands: **15 of 15 matched**. Rebuilding in place also matches.

**The freeze rules** (`BENCHMARK_PROTOCOL.md` sections 3 and 8): test and holdout are frozen once generated. No tuning on test or holdout. Thresholds are chosen on dev. A changed seed needs the pre-registered seed rule and a dated note in `RESEARCH_LOG.md`. The seed history is in `FREEZE.json`: seed 20261123 failed one check and was replaced by 20261124.

### 5.2 Tests

```sh
.venv/bin/pytest -q
```

Expect `300 passed` in about 12 seconds. The suite covers the graph and packs, the benchmark generator, the evaluations, access control, decisions, the religion guard and the intake guide. Every change must pass it before a commit (`namebridge/README.md`).

### 5.3 Validators

```sh
.venv/bin/python -m namebridge.schema.name_graph data/graph
.venv/bin/python -m namebridge.schema.pack data/packs/*.json
```

Both print `valid` on a clean repository. Run them after every data change.

### 5.4 Loaders (rebuild the graph from the datasets)

Run after changing a pack or a dataset. They replace the nodes and edges a dataset loaded before.

```sh
.venv/bin/python -m namebridge.packs data/packs/*.json
.venv/bin/python -m namebridge.crosspack data/crosspack/*.json
.venv/bin/python -m namebridge.places data/places/places-2026.1.json   # not data/places/*.json: see section 10, item 1
.venv/bin/python -m namebridge.variants data/variants/*.json
```

On a scratch copy of `data/`, I ran the four loaders on 12 Dec 2026. The edges came out byte-identical. The nodes came out as the same set of lines, but in a different order. Check with `sort` before you commit a regenerated graph, or you will see a noisy diff.

### 5.5 Evaluations and the TEST split

Run the evaluations from `namebridge/`. Results print as JSON. Each takes `--build build/benchmark` (default) and `--limit 1000` (default). The modules with a split option (`baseline`, `cpims_baseline`, `score_eval`, `align_eval`, `splink_eval`) also take `--split dev|test`, which defaults to `dev`. The dev numbers in the table below were reproduced on 12 Dec 2026.

| Module | Command (dev) | Dev @1 / @10 / @20 (12 Dec) |
| --- | --- | --- |
| Name only | `.venv/bin/python -m namebridge.benchmark.baseline --build build/benchmark --split dev` | 0.593 / 0.704 / 0.747 |
| CPIMS-style | `.venv/bin/python -m namebridge.benchmark.cpims_baseline --build build/benchmark --split dev` | 0.624 / 0.765 / 0.804 |
| Name and sex score | `.venv/bin/python -m namebridge.benchmark.score_eval --build build/benchmark --split dev` | 0.598 / 0.711 / 0.751 |
| Alignment score | `.venv/bin/python -m namebridge.benchmark.align_eval --build build/benchmark --split dev` | re-run 12 Dec 2026 after the fold change: recall@1 0.605, @10 0.718, @20 0.747 |
| Splink, with province, trained m | `.venv/bin/python -m namebridge.benchmark.splink_eval --build build/benchmark --split dev` | 0.475 / 0.723 / 0.779 |
| Splink, labelled m, no province | `.venv/bin/python -m namebridge.benchmark.splink_eval --build build/benchmark --split dev --labelled-m --no-province` | 0.520 / 0.723 / 0.747 |
| Splink, labelled m, with province | `.venv/bin/python -m namebridge.benchmark.splink_eval --build build/benchmark --split dev --labelled-m` | 0.587 / 0.752 / 0.785 |
| Sound comparison | `.venv/bin/python -m namebridge.benchmark.sound_eval --build build/benchmark --method single` | not re-run; dev only in code, no `--split` option |
| Spelling-tolerant blocking | `.venv/bin/python -m namebridge.benchmark.spelling_eval --build build/benchmark --edits 2` | not re-run; dev only in code, no `--split` option |

Notes:
- Splink needs the `research` extra. Its options are `--labelled-m` and `--no-province`. Pass each flag as its own shell argument. In zsh, a variable holding two flags is not split, and I got the wrong run that way.
- The CPIMS-style row on dev was 0.641 in the 7 Dec comparison file and 0.630 in a 7 Dec run. The current code gives 0.624. The report records this and does not explain the earlier difference.
- `sound_eval` and `spelling_eval` have no `--split` option. Their code filters `split == "dev"`. Do not add a test path to them without the approval that section 5.5 requires.

**The TEST split rule.** The test split is the held-out result. It has been used:
- once per method on 7 Dec 2026 (name only, CPIMS-style, name and sex score, alignment, Splink trained m), and once for each paired comparison, under the user's approval;
- once for the labelled-m Splink variant on 12 Dec 2026, under the user's approval (`docs/RESEARCH_LOG.md`, 12 Dec).

**Rule: do not run any module with `--split test` again without the user's explicit approval, recorded in `docs/RESEARCH_LOG.md` with the date, the reason and what changes.** The same applies to the temporal holdout. The protocol says it is used once, at the end. I found no recorded holdout result in the repository. Treat it as unused, and get approval before any run. The holdout has no evaluation module of its own; it is written by `queries`.

Also: the 5-level Splink name setting was chosen after seeing dev results and confirmed once on test (`docs/RESEARCH_LOG.md`, 7 Dec). Any change to a method after seeing dev is "tuned on dev", and its final number must come from a new approved test run. Do not describe it as tested on fresh data.

### 5.6 Human check

`namebridge.benchmark.human_check` samples 300 dev pairs and writes them to `build/benchmark/human_check/` (the folder is created when the script runs). The answers and the key are local, not committed. The comparison (`--compare`) needs the answer key. The 7 Dec check is in `docs/RESEARCH_LOG.md` and summarised in section 2.2. A new check is a new decision. Ask the user first, because the reviewer's answers go into the record.

---

## 6. Adding a language pack, an edge, a source, a review

### 6.1 A language pack

1. Copy `namebridge/data/packs/TEMPLATE.json` to `namebridge/data/packs/<code>-<name>-<version>.json`, following the pattern of the three existing files (for example `rw-kiny-2026.1.json`).
2. Fill in `pack_id`, `languages`, `scripts`, `regions`, `name_structures`, `order_rules`, `particles_and_morphemes`, `transliteration_rules`, `phonetic_rules` and the sound lists. The validator lists the required fields (`namebridge/src/namebridge/schema/pack.py`, `REQUIRED`). Each rule needs a source and a confidence. Use `unknown` or `disputed` where the evidence does not decide, rather than forcing a rule (`CONCEPT-IDEA.md` section 11).
3. Packs never carry ethnicity, clan, tribe or religion fields. The validator refuses them.
4. Validate: `.venv/bin/python -m namebridge.schema.pack data/packs/<file>.json`. Then check the sound fields with `namebridge/src/namebridge/ipa.py` (the strict IPA check). Its tests are `tests/test_pack.py`, `tests/test_packs_load.py` and `tests/test_ipa.py`.
5. Load all packs: `.venv/bin/python -m namebridge.packs data/packs/*.json`. Packs add Language and Rule nodes only. They never create name-to-name edges (`namebridge/src/namebridge/packs.py`, docstring).
6. Validate the graph: `.venv/bin/python -m namebridge.schema.name_graph data/graph`.
7. Naming profiles are separate files in `data/profiles/`, built by the scripts in section 4.6. Their method is `docs/BENCHMARK_PROTOCOL.md` section 2.4.

Lingala and other eastern DRC languages are the next packs (`docs/TIMETABLE.md`, "After the semester"). A native speaker must review them (section 9).

### 6.2 An edge (name-to-name, or place)

Do not add lines to `data/graph/edges.jsonl` by hand. The loaders rebuild it from the datasets, so a hand edit is lost on the next load. Put the edge into the dataset that owns that kind of relation, with its source:

| Kind of edge | Dataset (file) | Loader |
| --- | --- | --- |
| Given name in several languages, cognate (`historical_cognate_of`) | `namebridge/data/crosspack/given-names-2026.1.json` (built by `scripts/build_crosspack_bible.py` and `scripts/align_bible_names.py`) | `python -m namebridge.crosspack` |
| Spelling variant, or a negative constraint (`orthographic_variant_of`, `not_equivalent_to`) | `namebridge/data/variants/attested-variants-2026.1.json` | `python -m namebridge.variants` |
| Name part (`contains_morpheme`) | `namebridge/data/variants/morphemes-2026.1.json` (built by `scripts/build_morphemes.py`) | `python -m namebridge.variants` |
| Place change (`renamed_to`, `merged_into`, `split_into`, `continues_as`, `located_in`) | `namebridge/data/places/places-2026.1.json` | `python -m namebridge.places` |

Rules that the schema enforces (`namebridge/src/namebridge/schema/name_graph.py`):
- Every edge has a source, a licence, a `confidence` between 0 and 1, and a `confidence_basis` from: `attested`, `statistical`, `aligned`, `expert`, `generated`, `disputed`. `aligned` means count alignment of attested translations. It is reviewable. Do not use `statistical` for alignment output (section 10, item 4).
- New edges enter as `proposed`. A generated edge can never be `reviewed`.
- Two names that look different (similarity below the schema's minimum) need a reviewed, attested source and a `low_similarity_reason`. An adopted or changed name is never a variant (`NAME_CHANGE.md` rule 1). The graph has no edge type for an adopted name.
- No ethnicity, clan, tribe or religion attribute on any node, edge or dataset (`DATA_RULES.md` DR-1.6).

After a change, run: the four loaders (section 5.4), the graph validator, `.venv/bin/pytest -q`. Tests for the datasets are `tests/test_crosspack.py`, `tests/test_variants.py`, `tests/test_places.py` and `tests/test_places_integrity.py`.

### 6.3 A source

Each dataset has its own `sources` block. A source entry has at least an `url`, and the licence as stated by the source, with how it was verified. Then:

1. Add the source to the dataset's `sources` block, with its URL and locator.
2. Add the source's URL to the licence check table at the top of `namebridge/scripts/build_source_register.py` (`VERIFIED`) only after you have read the licence on the source itself. Otherwise the register records "not stated", and the edge may only use facts, not text.
3. Rebuild the register: `python scripts/build_source_register.py data/register/sources.json`. **This command currently fails** with a `KeyError` (section 10, item 1). Until it is fixed, add the register entry by hand, with its licence and `how_verified`, and say so in `RESEARCH_LOG.md`.
4. `tests/test_variants.py::test_every_edge_source_is_in_the_register` fails if an edge cites a source that is not in `data/register/sources.json`. Run `.venv/bin/pytest -q`.

Third-party copies of copyrighted works are flagged with a `concern` in the register (for example, one host of a book copy and one volunteer edition of a Bible). Do not cite a copyrighted text in an edge's locator. Cite the book, the chapter or the verse.

### 6.4 A review

Reviews are decisions made by a person with a role, in `namebridge/data/reviews/reviews.jsonl`. Never by a script, never by an AI assistant (`DATA_RULES.md` DR-1.5; `review.py` docstring).

Roles (`REVIEWER_ROLES` in `name_graph.py`): `linguist`, `community_expert`, `investigator`, `data_steward`.

```sh
.venv/bin/python -m namebridge.review queue --limit 20
.venv/bin/python -m namebridge.review record <edge-id> reviewed --by "<name>" --role investigator --note "<reason>"
```

- `queue` is read-only. It lists proposed edges, with the source and the basis.
- `record` appends a decision to the log. It writes to the repository. Run it only after you have checked the source.
- **Use `--role investigator`** for your own source-check reviews. The README's example says `--role linguist`. Do not copy that unless a linguist has actually reviewed the edge (section 10, item 8).
- `review sample` draws the 74-edge sample. **It has already been drawn** (`reviews/sample-2026-11-16.json`, seed 20261116). Never run it again.

What an investigator review means (`DATA_RULES.md` DR-1.5): the reviewer checks that both forms appear in the cited source, that the source supports this relation, and that the licence is right. It is a source check, not a linguistic judgment. Record `reviewed` if all three hold, `deprecated` with the reason if not. An unclear case stays `proposed` with a note.

---

## 7. Data rules and the religion guard

### 7.1 The rules in brief (full text: `docs/DATA_RULES.md`)

- **DR-0 data classes.** P (public knowledge: graph, packs, sources, rules) may be committed. S (synthetic people and records) may be committed. R (reference data with real names, such as CongoNames) stays **outside** the repository, on the researcher's machine, and only aggregates are committed. C (case data) and L (logs about case data) are not allowed in this semester.
- **DR-1.1.** Only P and S may enter the repository. No real person's data, ever. This includes names copied from news, court documents or social media, with any other attribute.
- **DR-1.2 study, keep the profile, delete.** For a raw list: download to `~/namebridge-ref/<source>/` (outside iCloud-synced folders), build the naming profile locally (only elements seen 5 or more times), run the copy test in the same session, delete the raw list, and keep the profile, the copy-test result, the script, and the source's URL and checksum. Where the authors publish aggregates, use those and do not download the raw list (decided 9 Nov 2026).
- **DR-1.3.** Synthetic records recombine elements from the profiles. A generated full name is never paired with real attributes.
- **DR-1.4.** Examples in docs and tests use invented names, or names already used as public examples in the sources. Never a living private person's name.
- **DR-1.5.** Investigator review (section 6.4).
- **DR-1.6.** No ethnicity, clan, tribe or religion attribute anywhere in the graph or the schema.
- **DR-1.7.** Raw sources with such a field (for example the Burundi CENI column) are read with the field **dropped on read**. It is never written to disk, counted or joined. **Never dump the text or rows of such a file** to the terminal, to a file or to an AI session. Read the column headers only, then select needed columns in memory. Describe the layout in words. Never copy a real row into the repository.
- **DR-1.8.** Names a person chooses to give. Intake records the names given, in any order, plus "other names used". It never presses for a "real" name.
- **DR-2 sharing.** Now: P and S are open. R is not shared; each user downloads it under its licence. Partner phase: case data only within the authorised tracing network, with transfer records. Never shared with government, law enforcement or immigration authorities through NameBridge.
- **DR-3 retention.** Now: S kept with each release. Raw R deleted at the end of the semester unless the next phase needs it.
- **DR-4 disclosure.** A search result discloses no location or contact details. Contact only with consent. Progressive disclosure. Protected-person cases (minors, trafficking, domestic violence, asylum, witnesses) are routed to a senior caseworker.
- **DR-5 incident.** A real name committed to the public repository counts as an incident. Steps: detect, contain (remove the data, rewrite history if committed, rotate keys), assess, notify the professor (and the dataset's authors if R was involved), record in `RESEARCH_LOG.md`.

**Where the rules are enforced in code.** `schema/__init__.py` (forbidden words), `schema/name_graph.py`, `schema/pack.py`, `schema/case_graph.py`, `schema/ingest.py`, and the tests `tests/test_guard.py` (forbidden field names), `tests/test_profiles.py` (profiles hold no ethnicity, clan or religion fields), `tests/test_ingest.py` (refuses ethnicity and religion values without printing them).

### 7.2 The religion guard: `tests/test_no_religion.py`

**Why it exists.** Religion is sensitive data. The Malawi Data Protection Act 2024 lists ethnic origin, religion and biometrics as sensitive (`docs/SCOPE.md` section 5). The user decided on 3 Dec 2026 that the project does not capture or show religion data, and that it does not take legal advice on it for now. The guard keeps that promise in the data.

**What it checks.**
1. `test_religion_fields_are_refused`: the schema refuses the keys `religion`, `faith`, `muslim_name`, `islamic_group` and `religious_affiliation` (through `namebridge.schema._is_forbidden`).
2. `test_no_religion_label_in_data`: no string in any JSON or JSONL file under `data/` contains the words `muslim`, `musulman*` or `islam*` as a whole word.
3. `test_no_religion_term_in_labels_or_ids`: no key, and no string of 80 characters or fewer, under `data/` contains `christian`, `islam`, `muslim`, `musulman`, `faith` or `religio`.

**The allowlist** (in the test, `ALLOWED`) has one entry: the token `christian` as an element of the CongoNames published aggregate (`data/profiles/cd-congonames-2026.1.json`). It is a count of a word in a published source, not a label on a person. Changing it would change the frozen benchmark.

**The negation pattern** (`NEGATIONS`) lets the profiles state "No ethnicity, clan or religion pattern" without tripping the test. Those sentences say that no such pattern is used.

**What the guard does not check.** Prose in long strings (over 80 characters), `docs/`, the code and comments, and test names. Those are discussed next.

### 7.3 Religion words that remain, and why

A search in 12 Dec 2026 found religion words in these places. They stay, for the reasons given:

| Where | Why it stays |
| --- | --- |
| Long descriptions in `data/packs/*.json`, `data/profiles/*.json`, `data/graph/nodes.jsonl`, `data/crosspack/given-names-2026.1.json`, `data/README.md` (for example "a French Christian name is added at baptism") | They describe naming practice, sourced to the packs' sources. They are not labels on a person. The guard checks keys and short strings only, so these sentences pass by design. |
| `data/benchmark/params-2026.1.json` and `FREEZE.json` (the internal slot label `christian`, renamed to `given` in code and tests on 12 Dec; the frozen files keep the old label) | Renaming it in the frozen files would change the hashes and need a new freeze. The user decides that separately (section 9). The label is internal and sits in `build/`, not published. |
| `docs/` (sources and history, and the decision log) | Research records quote sources. The history rewrite of 12 Dec replaced religion-label identifiers in every commit, but prose describing name history is unchanged. |
| Code comments and docstrings (`benchmark/world.py`, `benchmark/records.py`, `schema/ingest.py`, scripts such as `build_crosspack_bible.py`) | They state the rule or describe the source data. Some name the rule ("Christian names are a closed set, never invented"). |
| Test names (`tests/test_crosspack.py`, `tests/test_benchmark_world.py`) | Historical names. They test the given-name data, not a label. |
| The CongoNames token `christian` (count 38,045) | A count reported by the source. Kept as the source gives it. |
| Bible translations as sources | Sources for given-name forms, cited as provenance (`translation`, not `religious text`). They are never a label on a person. |

**Muslim-name spelling variants.** These are **not published** in v0.1. No edge links the forms (for example Hassan and Hasani, or Fatuma and Fatima), and the research log found no primary source for the relation. Publication waits for a source and the user's decision (section 9).

### 7.4 What the guard implies for you

- Do not add a religion, ethnicity, clan or tribe field. Do not add a label that names a religion to any key, ID or short string in `data/`.
- If the guard fails, remove the label. Do not add an allowlist entry without a decision by the user, recorded in `RESEARCH_LOG.md`.
- Keep religion words out of new identifiers. Use `given` or a neutral name.

---

## 8. Decisions and gates: who decided what

**The gate rule** (`CLAUDE.md`, `docs/TIMETABLE.md` top). In the gate table, a gate marked "hard" is a hard gate and one marked "soft" is a soft gate. A task listed as blocked by an open hard gate must not start. An open soft gate allows work on the stated default, but warn, and say what may need redoing. Proceed with blocked work only with the user's explicit override, recorded in `docs/RESEARCH_LOG.md`. When a new decision needs someone other than the user (the professor, the IRB, a partner), add a gate to the table before continuing. When the answer comes, close the gate with the date and the decision.

### 8.1 Gates (status at 12 Dec 2026)

| Gate | Decision | Who decided | Status |
| --- | --- | --- | --- |
| G1 hard | Phase 0 scope: purpose, users, prohibited uses (`SCOPE.md`) | Professor | Closed 28 Oct: approved |
| G2 hard | Governments and law enforcement are not users | Professor | Closed 28 Oct: agreed |
| G3 hard | Public name lists need no IRB review (option A) | Professor | Closed 28 Oct: option A. Downloads under DR-1 |
| G4 soft | Error costs and targets (`BENCHMARK_PROTOCOL.md` section 7) | User | Resolved 3 Dec (23 Nov note): the 26 Oct ratios kept. Professor approval not needed. **Note:** `FREEZE.json` still says "G4 open"; that text is stale |
| G5 soft | Name-change rule 5; a restricted name-change layer | Professor | Closed 28 Oct: alleged perpetrators never searched; restricted layer yes, with conditions (sourced pattern set, week 7 controls, a legal check). The legal check is not pursued for now |
| G6 soft | Burundi name source | User | Closed 28 Oct: NESA elements weighted by CENI 2025 frequencies, ethnicity column dropped on read |
| G7 soft | Commercial use and ownership | Professor and user | Closed 28 Oct: open source (Apache-2.0 code, CC BY 4.0 data), no sale |
| G8 hard | Published name-change notices, aggregate patterns only | Professor was the gate owner; the user overrode it (9 Nov) | Overridden 9 Nov: aggregate patterns only, raw text deleted in the same session. Professor to be informed. Not started |
| G9 soft | Corpus size (2,000 to 10,000 relationships in the plan) | Professor (on the student's proposal) | Closed 16 Nov: release v0.1 in week 9 with the count stated |
| G10 hard | Age and birth-year uncertainty | Professor (reported by the user) | Closed 7 Dec: an AI or intake estimate is always low confidence unless another confirmation supports it. **The written record is not in the repository** (section 9) |

Also closed, not in the gate table: the dependencies **Splink** and **Double Metaphone** were approved by the professor on 7 Dec 2026, as reported by the user, and installed for research only (`namebridge/pyproject.toml`, extra `research`).

**Not gates for this semester** (they block phase 3): a tracing partner, named data stewards and an advisory group, a Malawi name-change study, and IRB review for anything involving contact with people (`docs/IRB_DETERMINATION.md`).

### 8.2 Decisions taken by the user

- **3 Dec 2026:** Muslim-name spelling variants included for now; the final decision to publish stays with the user. No religion data is captured or shown. No legal advice taken on religion for now. The benchmark seed moved from 20261123 to 20261124 under the pre-registered seed rule.
- **23 Nov 2026, treated as resolved on 3 Dec:** G4 kept at the 26 Oct ratios (search: missed to wrong 10 to 1, recall at 20 at least 0.95; adults: wrong to missed 10 to 1, precision at least 0.99; minors 100 to 1, precision at least 0.999). The professor was asked to study the reverse stress analysis, but his approval is not needed for this project (user, 3 Dec).
- **7 Dec 2026:** look-alike province rule replaced by a confidence level. Province starts low and rises only with validation. The 13 same-name pairs are reported as their own group.
- **23 Nov 2026:** "when in doubt, stop" for every match decision, implemented in `decision.py`. A child is never confirmed on names alone.
- **28 Oct 2026:** G6 (Burundi name source) closed by the user: NESA elements weighted by CENI 2025 frequencies, with the ethnicity column dropped on read.
- **9 Nov 2026:** G8 override: aggregate patterns only from published name-change notices.
- **12 Dec 2026:** release `v0.1` approved and tagged, with the 503 edges as they are (67 reviewed, 7 deprecated, 429 proposed). Religion labels removed from identifiers; history rewritten (section 10, item 2). The given-name export rule (two or more independent translations). Muslim-name spelling variants published without a label. The internal benchmark label renamed with a label-only check. The labelled-m Splink run once on test, approved.
- **12 Dec 2026:** alignment-derived edges relabelled `aligned` (a reviewable value), not `statistical`. 286 edges changed; 30 of them already had investigator review.
- **16 Nov 2026 (with the professor):** the 74-edge investigator sample, drawn once with a fixed seed.

### 8.3 Decisions taken by the professor

G1, G2, G3, G5, G7 (28 Oct 2026); G9 (16 Nov); G10 (7 Dec, as reported by the user; **in writing, not yet filed**); the Splink and Double Metaphone dependencies (7 Dec, as reported by the user). The professor is asked for an optional sign-off of the evaluation report (`docs/BRIEF_PROFESSOR_2026-12-12.md`, item A). No sign-off is recorded.

---

## 9. Open items, owners and next steps

### 9.1 Open items

| # | Item | Owner | Status and what to do |
| --- | --- | --- | --- |
| 1 | Written record of the age rule (G10), to be filed in `docs/` | Professor (the record); the student files it | Not in the repository. Ask the professor for the written answer. Then close the item in `TIMETABLE.md` |
| 2 | Sign-off of the evaluation report `v0.1` | Professor (optional) | Brief of 12 Dec, item A. The report says "final" but no sign-off is recorded |
| 3 | Look-alike province rule | Decided by the user on 7 Dec (`DECISIONS_OPEN.md`) | `TIMETABLE.md` still lists it as open with the professor. Confirm with the professor whether the user's decision stands, then update the timetable |
| 4 | Look-alike reporting: 13 same-name pairs | Professor (the open question is in `TIMETABLE.md`) | Reported as a separate group until then |
| 5 | Publication of Muslim-name spelling variants | User | Included in `v0.1` as spelling variants. The legal check (gate G5 condition 3) is open and not pursued. Decide before any new publication |
| 6 | Re-freeze decision for the internal `christian` label in the benchmark | User | A re-freeze changes all 15 hashes. Needs a dated decision in `RESEARCH_LOG.md` |
| 7 | Tell the other contributor (branch `docs/decision-model-recommendation-20261011`, pull request 1) about the history rewrite | User | Open. Clones made before 12 Dec must be re-cloned |
| 8 | Linguistic review of the 503 edges and the packs, including native-speaker review of Kinyarwanda, Kirundi, Swahili and Lingala | Outside reviewers (not found yet) | Planned for Jan to Mar 2027. Until then, reviews are investigator source checks only |
| 9 | Investigator review of the 429 proposed edges (beyond the 74-edge sample) | The new student, under DR-1.5 | Web cross-check done (section 2.2). No review decisions yet. A source check is a review, so do it edge by edge |
| 10 | The 5-level Splink name setting (chosen on dev, confirmed once on test) | User, then the student | Needs a new test run with approval, or to be labelled as tuned on dev (section 5.5) |
| 11 | Holdout evaluation (the temporal holdout) | User (approval) | Not run as far as the repository shows. The protocol says once, at the end |
| 12 | Week 8 items not done: graph features; calibration and thresholds (separate for retrieval, review and confirmation); slices per language and fairness; the commercial option (only with a free licence and no data leaving the machine) | The student | Open in `TIMETABLE.md`. Not gated. Results must be reported on the same frozen benchmark |
| 13 | Real ear-written names, to test the sound comparison fairly | Outside data (none available) | The sound comparison cannot be tested fairly until then |
| 14 | Dzaleka literacy figure (2017 survey microdata, behind a login) | User (access request) | Open. The benchmark varies the share of names written by ear meanwhile |
| 15 | CPIMS+ companion service design note (for the Primero API) | The student | Listed in `TIMETABLE.md` week 9. No design-note file found in `docs/` on 12 Dec |
| 16 | The 33 old IPA problems in pack entries (listed by `ipa.py`) | Pack authors (the student) | Fix the entries, then re-run the pack validator |
| 17 | Three edges with basis `statistical` (the CongoNames orthographic variants) | The student | Genuinely frequency-based, so the label stays. Check the labels after any loader change |
| 18 | Outside people: data stewards, advisory group, linguistic panel, Malawi name-change study, a tracing partner | Outside (none yet) | Blocks phase 3, not phases 1 and 2 (`docs/SCOPE.md` section 9) |
| 19 | Semester summary and the professor's review | Professor | `SEMESTER_SUMMARY_2026-12-14.md` was written for 14 Dec. Check whether it was sent |

### 9.2 Next steps: two paths

The plan's next steps split into two paths. They need different things, so take them in order.

**Path A. Research, no partner needed (January 2027 on).**
- Native-speaker review of the existing packs and edges (item 8).
- More packs: Lingala and other eastern DRC languages (`TIMETABLE.md`, "After the semester").
- The open research questions in `CONCEPT-IDEA.md` section 13, especially 1, 3, 4 and 7.
- Week 8 items (item 12), on the same frozen benchmark. Any test-split run needs approval.
- The CPIMS+ companion service is a separate service over the Primero API. The timetable plans it from January 2027, and it needs an agency that runs CPIMS+ to test beyond synthetic data. Keep it separate from the Apache-2.0 code, because Primero is AGPL-3.0 (`docs/SCOPE.md` section 6).

**Path B. Partner and real data (needs a partner and a lawful basis).**
- Find a tracing partner: REFUNITE, the Red Cross or UNHCR, named in `CONCEPT-IDEA.md` section 10. Without a partner there is no lawful basis for real data.
- A statutory DPIA under the Malawi Data Protection Act 2024 before any partner phase (`docs/DPIA.md`). Cross-border transfers under sections 38 to 39 need a recorded basis (`DATA_RULES.md` DR-2).
- An IRB determination for anything involving contact with people (`docs/IRB_DETERMINATION.md`). This becomes a gate when the work is planned.
- Named data stewards from the partner, and a tabletop exercise on incidents (`DATA_RULES.md` DR-5, DR-6).
- **Phase 3:** a shadow pilot beside the partner's existing tracing workflow. The system's matches are not disclosed or acted on. Pre-agree the minimum recall, the false-match ceiling and the safeguarding criteria before the pilot starts (`CONCEPT-IDEA.md` section 10).
- **Phase 4:** controlled deployment, only after phase 3's exit criteria are met.
- **Final phase:** the free offer to authorised tracing services and to Fraternidade Sem Fronteiras, for its work with children in care. FSF does not run the matching. It uses the intake guide and refers cases to an authorised tracing service. Offer only after a tested result (`CONCEPT-IDEA.md` section 10, final phase).

---

## 10. Known issues and traps

**1. Two README commands do not work as written (verified 12 Dec 2026).**
- `python -m namebridge.places data/places/*.json` fails with exit status 1. The glob also matches `data/places/province_centres.json`, which is a centres file, not a places dataset. Run `python -m namebridge.places data/places/places-2026.1.json` instead. That exits 0.
- `python scripts/build_source_register.py data/register/sources.json` fails with `KeyError: 'sources'`. The script reads every JSON in `data/places/`, and `province_centres.json` has no `sources` key. The fix is to skip that file. It is not fixed yet. Until then, the register must be edited by hand.
- I did not edit the README or the script. Fix them when you start, and record the fix in `RESEARCH_LOG.md`.

**2. The public history was rewritten on 12 Dec 2026.**
- Religion-label identifiers were replaced in every commit (`git-filter-repo`). The log records 306 commits on `main` after the rewrite; the local `main` has 324 commits at handover, because later commits were added the same day. The tag `v0.1` was moved to the rewritten commit. The user approved both (`docs/RESEARCH_LOG.md`, 12 Dec).
- Any clone or fork from before that date holds the old history. Re-clone, or reset to `origin/main`. Do not push old branches back.
- Commit IDs changed. **The freeze commit `b9a6e82`** recorded in `FREEZE.json` no longer lies on `main`. The same commit after the rewrite is `02103a5` (matched by subject line: "Look-alike redesign ... frozen seed 20261124"). `b9a6e82` still exists in the local clone, which is why `git cat-file` finds it. Use the file hashes in `FREEZE.json` as the authority, not the commit ID.
- **Do not move the tag `v0.1` again.** The brief to the professor says so.
- The local clone also has a tag `backup/pre-rewrite-2026-10-28`. It points to a 28 Oct commit that is not on `main` and is not on `origin`. It is **not** the full backup that `RESEARCH_LOG.md` describes (that mirror is kept outside the repository). Do not run `git push --tags`, and do not assume that tag is the backup.

**3. Frozen benchmark: rebuild and check, and the stale text.**
- Rebuild and check as in section 5.1. On 12 Dec 2026, 15 of 15 hashes matched.
- `FREEZE.json` still says "G4 open (soft gate)" in its `gate_status`. G4 was resolved on 3 Dec. Do not treat that text as current.
- `FREEZE.json` gives `needed: 31095`. The protocol text gives 31,104 (its section 2.1). The size check on a 3,000-person run printed 31,643. The minimum depends on the realised minor share and family size, so it moves with the seed. The generator re-checks its size on every run. Do not change the 31,200 without a decision.

**4. The "aligned" basis versus "statistical".**
- On 12 Dec, 286 historical-cognate edges and 399 cross-pack forms were relabelled from `statistical` to `aligned`. Their source is Bible translations and count alignment (`align_bible_names.py`), not frequency lists. The earlier description "CongoNames statistical" was wrong.
- The three CongoNames `orthographic_variant_of` edges stay `statistical`, because they are frequency-based.
- Keep the two bases apart in any new work. A reviewer must see which kind of evidence an edge rests on.

**5. The 74-edge sample and "reviewed".**
- Only the 74 sampled edges were investigator-reviewed (67 reviewed, 7 deprecated). Everything else is `proposed`, including all web-cross-checked edges.
- A "reviewed (investigator)" edge means the source was checked, not that a linguist agreed. The release note says so.

**6. Look-alike pairs.**
- Different people with the same or near names. The records do not separate them. In the human check, agreement on look-alikes was 25% (14 of 57 decided), and same-name look-alikes were 1 of 13. The reviewer tended to call them the same person.
- Keep them in their own stratum. Do not count them as right or wrong in the headline numbers.

**7. Province is low confidence.**
- Province distance carries a confidence level that starts low (decided 7 Dec, `DECISIONS_OPEN.md`). Province is not reported on test. The region table (`regions.py`, `REGION_TABLE_STATUS.md`) has no validated evidence behind it yet.

**8. The `--role linguist` example in `namebridge/README.md`.**
- The student is not a native speaker. Use `--role investigator` for source checks. Only a real linguist may use `--role linguist` (section 6.4).

**9. The Splink level choice was made on dev, before the leak was found.**
- The 5-level name setting was chosen after seeing dev results. It was confirmed once on test (7 Dec). The tie-break leak (record ids) was found the same week and fixed. Keep that history in mind: any Splink number should carry "tuned on dev".
- `WEEK8_COMPARISON_1000_QUERIES.md` compares 2 and 5 name levels under both tie-breaks. Its 5-level row with the record-id tie-break is the leaking one. Do not cite that row as a clean result.

**10. The tie-break leak.**
- Ties in ranked lists were broken by record ID. Records of one person have consecutive IDs, so the ID leaked the answer. All ranking now uses `tiebreak.py`. Earlier numbers (for example, Splink 0.565 with labelled m, and CPIMS-style 0.641 on dev) were withdrawn or are unexplained. The rule for benchmark ties is in `docs/RESEARCH_LOG.md` (7 Dec). Never use record IDs to break a tie.

**11. Bible sources are provenance, not labels.**
- Given-name equivalents come from Bible translations (ebible.org and others). The register records their licences. Two sources have a `concern` in the register: a third-party host of a copyrighted book (used for a snippet), and a volunteer digital edition of a Bible. Neither is replaceable online, according to the notes. Do not quote their text. Cite the verse and the translation.
- Attested forms need two or more independent translations to be exported (`namebridge/data/exports/given-name-equivalents-2026.1.json`).

**12. Religion words in prose.**
- See section 7.3. The guard checks keys and short strings only. A new long string with a religion word will pass the test, so review long strings by hand when you add data.

**13. Error costs are fixed; thresholds are not set yet.**
- The ratios in `BENCHMARK_PROTOCOL.md` section 7 are the 26 Oct defaults, kept by the user. `G4_REVERSE_STRESS.md` holds the analysis. The thresholds for retrieval, review and confirmation are a week 8 open item (section 9, item 12). The protocol says to set them on dev only. Do not set them after seeing test results.

**14. The evaluation report has internal inconsistencies.**
- Section 4b says the labelled-m variant "was not run on the test split", but the same section and the 12 Dec log say it was run once on test, with approval (0.537 at @1). Use the 12 Dec log.
- Same-person agreement: 95% in the report, 96% in the 7 Dec log. Use the report's figure and denominator (104 of 110).
- The semester summary gives about 89,000 records and the evaluation report 88,000. The benchmark file has 88,903 (`gold/records.jsonl`).

**15. Other traps.**
- `namebridge/data/packs/` has three packs. The loaders accept `TEMPLATE.json` in the glob. It is skipped by design, so `data/packs/*.json` is safe.
- Loaders re-order `nodes.jsonl` lines on each run (section 5.4). Check with `sort` before a commit.
- `world`, `records` and `queries` write to `build/benchmark/` by default. The output is deterministic, so an in-place rebuild is safe, but check the hashes afterwards.
- `build/` and `.venv/` are git-ignored. Do not commit them.
- Splink prints deprecation warnings on Python 3.9. Harmless.
- `scripts/build_profile_ceni.py` and `scripts/build_profile_nec.py` read raw candidate lists that are not in the repository. Do not run them without the raw file and a DR-1 plan.
- `docs/RECORD_DECISIONS_74_EDGES.sh` has already recorded the 74 investigator decisions. The review log is append-only, so running it again adds duplicate lines (the last decision per edge wins, but the log grows and misleads).
- The private artifact pages linked from the timetable (human-check pages) show synthetic pairs. Do not publish them.

---

## 11. First-week checklist

**Day 1: read and set up**
- [ ] Clone `main` fresh: `git clone https://github.com/Ethical-Tech-CoLab/Fraternity.git`. Do not use an older clone.
- [ ] Read this file (sections 0 to 3), then `README.md`, `CLAUDE.md`, the gate table in `docs/TIMETABLE.md`, `docs/SCOPE.md` (sections 2 to 4), and `docs/DATA_RULES.md`.
- [ ] Set up as in section 3, with the pip upgrade and `.[dev,research]`. Run `.venv/bin/pytest -q` and expect 300 passed.
- [ ] Run both validators (section 3). Expect `valid` twice.

**Day 2: check the benchmark and the record**
- [ ] Rebuild the benchmark into a scratch folder with the three commands, and check the 15 hashes against `FREEZE.json` (section 5.1).
- [ ] Read the 7 Dec and 12 Dec entries at the bottom of `docs/RESEARCH_LOG.md`. Note every "user approved" line.
- [ ] Read `docs/EVALUATION_REPORT_v0.1_DRAFT.md` sections 1, 4 and 7.

**Day 3: ask the professor and the user**
- [ ] Ask the professor for the written G10 age-rule answer (item 1) and whether the sign-off (item 2) is wanted.
- [ ] Confirm the look-alike province decision with the professor (item 3).
- [ ] Ask the user about the Muslim-name publication decision (item 5), the freeze question (item 6), and the message to the other contributor (item 7).

**Day 4: fix the known bugs, in a branch**
- [ ] Fix the two README commands and the register script (section 10, item 1). Add a test for the register script if you can.
- [ ] Fix the README's `--role` example (section 10, item 8).
- [ ] Write a `RESEARCH_LOG.md` entry for each change, with the date.

**Day 5: first real work, on the proposed edges**
- [ ] Choose 5 proposed edges. Check each against its cited source: both forms appear, the source supports the relation, the licence is right (section 6.4). Record `reviewed` or `deprecated` with `--role investigator`. Keep the notes.
- [ ] Run the loaders, the validator and the tests. Commit only when all pass.
- [ ] Write a short `RESEARCH_LOG.md` entry: what you did, the sources, the decisions, the next steps.

**Standing rules, every week**
- [ ] Check the gate table before any task (section 8). If a hard gate is open, stop.
- [ ] Never run `--split test` without approval (section 5.5). Never run `review sample` again.
- [ ] Never print or copy rows of a raw source (section 7).
- [ ] Every claim has a source and a date. Single-sourced claims are flagged.
- [ ] Mark progress in `docs/TIMETABLE.md` and the log when you finish a task.

---

## Appendix A. What was checked for this handover

Checks run on 12 Dec 2026, on the repository as it stood at commit `f34577e` (`main`, identical to `origin/main`), with a clean working tree at the time of the checks:

- `namebridge/.venv/bin/pytest -q`: **300 passed**, 12 s.
- Both validators: `data/graph: valid`; packs `valid`.
- Graph counts and review statuses: counted from `data/graph/edges.jsonl` and `data/reviews/reviews.jsonl`.
- Benchmark: rebuilt with `world`, `records`, `queries` into a scratch folder: **15 of 15** SHA-256 hashes match `FREEZE.json`. The local `build/benchmark/` also matches 15 of 15.
- Dev evaluations: `baseline`, `cpims_baseline`, `score_eval` and three `splink_eval` variants run with `--split dev`. All numbers in section 5.5 reproduce the evaluation report's dev rows. No `--split test` run was made.
- Loaders: `packs`, `crosspack`, `variants` run on a scratch copy of `data/`: exit 0, edges byte-identical. `places` run with the README's glob: exit 1 (section 10, item 1). With the single file: exit 0, the same set of nodes and edges.
- `build_source_register.py`: run with an output path in a scratch folder: `KeyError: 'sources'` (section 10, item 1).
- `world --people 3000`: exit 1 by design, as the README describes it (section 5.1).
- `graph_api "Yohana"` and `resolve_place Kamenge`: ran and printed results.
- `review queue --limit 3`: read-only, ran. `review record` and `review sample` **not run**, because they write to the repository.
- Clean setup in a scratch copy of `namebridge/` with Python 3.9.6: `pip install -e '.[dev]'` without the pip upgrade fails; with the upgrade it succeeds; `.[dev]` alone gives 2 collection errors; `.[dev,research]` runs the suite, with the one failure caused by the missing parent `docs/` folder in the scratch copy.
- Not run: `burundi_crosswalk.py` (needs external inputs), `human_check` (writes the human-check pages), `align_eval`, `sound_eval`, `spelling_eval` (not re-run for this table), `realism` (not re-run), any `--split test` run, the holdout.
- Paths: every repository path cited in this file was checked against the repository.
