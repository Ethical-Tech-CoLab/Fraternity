# Research Log

Running log of research sessions. Append one entry per session, newest at
the bottom. Keep it short: what was looked at, what was found, what is
still open. Findings themselves belong in the case files or the situation
research — this log records the trail (sources, decisions, dead ends) so
the work can be picked up and audited later.

Same sourcing discipline as the rest of the project: every figure keeps
its source, date, and reporting period; conflicting figures stay side by
side; single-sourced claims are flagged as unverified.

## Entry template

```markdown
## YYYY-MM-DD — <short topic>

**Focus:** what this session set out to deepen (case / pathway / question).

**Sources consulted:**
- <title> — <publisher>, <date> — <URL> — <what it gave / didn't give>

**Findings:**
- <finding> — <source, date, reporting period>. Flag `[unverified]` if
  single-sourced.

**Files touched:** `docs/...`

**Open questions / next steps:**
- ...
```

---

## 2026-10-05 — Start of the deepening phase

**Focus:** Resuming Fraternity work. Starting to go deeper on the
research beyond the initial breadth pass (Dzaleka situation research +
four comparative case files: Kakuma, Cox's Bazar, Za'atari, Bidibidi).

**Starting state:**
- `docs/DZALEKA_SITUATION_RESEARCH.md` and `docs/cases/*.md` refreshed
  after the Tavily API-key fix (commits `cf35861`..`fa454d2`).
- Artifacts: Dzaleka Refugee Camp — Situation Research
  (https://claude.ai/artifact/SdRRKd3sigDaWZJVVT4YUZ — same doc as the
  compiled-synthesis link in `RESEARCH_BACKGROUND_DOCUMENT.md`) and
  Dzaleka Theory of Change — Situation Analysis
  (https://claude.ai/artifact/WVVKJFRKdsxvAHnqfxuker).

**Open questions / next steps:**
- Decide which case(s) / pathway(s) to deepen first.

## 2026-10-05 — First cross-case comparison

**Focus:** Build `docs/comparison.md` (called for in `CONCEPT.md` once
≥3 cases exist; it didn't exist yet) to see where to deepen.

**Sources consulted:** the five case files only (as refreshed
2026-09-22). No new external research — the Tavily pass was blocked in
this session (the Tavily MCP server isn't configured for this project, and
reading the API key from config was not permitted).

**Findings:**
- Funding collapse is a pivot node in 5/5 cases → high leverage but not
  neglected; treated as context, not a narrowing candidate.
- Undocumented national-DRM ↔ camp-management emergency interface in 4/5
  cases; Cox's Bazar has a named protocol (not yet extracted) → candidate
  lever L1.
- Protection/child protection is first to collapse in most cases;
  protection is the worst-funded sector where measured (Cox's Bazar 24%)
  → candidate lever L2.
- Law ≠ practice gap recurs (Kakuma, Bidibidi, Dzaleka) → L3.

**Files touched:** `docs/comparison.md` (new), `docs/RESEARCH_LOG.md`.

**Open questions / next steps:**
- Run the Tavily pass on gaps G1–G4 in `docs/comparison.md` §6 first
  (they decide between L1 and L2).

## 2026-10-05 — Comparison pass 2: Tavily on gaps G1–G4

**Focus:** Close the gaps that decide between L1 and L2
(`docs/comparison.md` §6). Tavily MCP was available this session.

**Sources consulted:**
- Multi-Hazard Emergency (Lifesaving) Relocation Protocol — Rohingya
  Response/ISCG, uploaded Aug 2026 —
  https://rohingyaresponse.org/wp-content/uploads/2026/08/MULTI-HAZARD-EMERGENCY-LIFESAVING-RELOCATION-PROTOCOL-OF-ROHINGYA-CAMPS-IN-BANGLADESH_FINAL.pdf
  — full triggers, phases, roles, EVI annex (as of Oct 2024).
- Mongabay via PreventionWeb, Sep 2026 — July 2026 landslides; DRM
  programme 40% funded.
- Daily Star, 6 Jul 2026 — UNHCR landslide death tally 2021–2026.
- UNHCR Uganda RRP Funding Dashboard Q1 2026 (PDF, published 12 Jun 2026)
  — sector and protection sub-sector funding.
- UCRRP 2026 Prioritization — tier budgets.
- JRP 2025 funding update (31 Dec 2025) — confirms Cox's protection 24%.
- 3RP RSO 2026; FTS Jordan/Malawi/Uganda 2026 — Jordan sector funding
  **not** obtainable (FTS 3RP Jordan coverage 2.3%, clearly incomplete);
  FTS Kenya 2026 URL returned 404.
- Africa Brief summary of Malawi NMHCP 2025–26 — plan exists; refugee
  coverage not stated `[secondary]`.
- Draft Turkana County DRM Policy (2017) — names Kakuma fire risk; no
  camp activation SOP.

**Findings:**
- G1 closed: Cox's Bazar protocol extracted. It is a usable benchmark, but
  deaths continued in Jul 2026 because physical mitigation was
  underfunded, so L1's leverage was downgraded to M.
- G4 partial: Uganda protection ~20% funded in Q1 2026, the best-funded
  sector in proportional terms. That contradicts the "worst-funded
  everywhere" premise of L2, so L2's neglectedness was downgraded.
  Kenya/Malawi have no sector-level visibility at all, so a new lever L2b
  was added.
- Emerging case signal: Dzaleka looks most neglected across both L1 and
  L2/L2b. Not a narrowing decision.

**Files touched:** `docs/cases/coxs-bazar.md`, `docs/cases/bidibidi.md`,
`docs/cases/dzaleka.md`, `docs/comparison.md` (§7 added),
`docs/RESEARCH_LOG.md`.

**Open questions / next steps:**
- Read the Malawi NMHCP 2025–26 PDF itself; search for "Dzaleka" and
  "refugee" (G3).
- Za'atari JCD/SRAD emergency plan (G2); Jordan 3RP 2026 protection
  funding from a 3RP Jordan dashboard (G4).
- Cox's "Landslide Risk Prevention… Strategy & Action Plan" (G1 residual).
- Check whether "Dzaleka as most neglected case" survives G2/G3.

## 2026-10-05 — Pass 3: fill protection-funding gaps (official sources only)

**Focus:** Fill the "?" cells in `docs/comparison.md` §7.2 (Jordan, Kenya,
Malawi), using only official sources (OCHA FTS, UNHCR).

**Sources consulted:**
- OCHA FTS API — `/v1/public/plan/year/2026` (plan list) and
  `/v1/public/fts/flow?planId=…&groupby=cluster` for plans 1524 (JRP),
  1526 (Uganda RRP), 1528 (3RP). JRP has cluster data; 3RP and Uganda
  RRP are entirely "not specified" by sector. No Kenya or Malawi plan
  exists for 2026.
- UNHCR Annual Results Reports 2025 (Malawi, Kenya, Uganda, Jordan,
  Bangladesh), §3.1 Financial Data — budget vs. funds available by
  outcome area.
- UNHCR Funding Updates 2026 as of 30 Sep 2026: Kenya (52%), Jordan
  (29%), South Africa MCO (18%; confirmed it does **not** cover Malawi).
- UNHCR Malawi country page — 2026 budget $12.64M; no 2026 funding
  update listed.
- Dead ends: ReliefWeb pages/API blocked from curl; unhcr.org blocked
  from curl (403), so Tavily extract was used instead. Guessed PDF URLs
  for a Malawi 2026 update returned 404.

**Findings:** see the new Tables A–C in `docs/comparison.md` §7.2. Key
points:
- Kenya: UNHCR GBV and CP lines were well funded in 2025.
- Jordan has the lowest GBV coverage of the five.
- Malawi has no separate CP outcome area and no 2026 funding update.
- Cox's Bazar protection is 45.4% funded in 2026, against a smaller
  requirement.

**Open questions / next steps:**
- The §7.3 lever scoring has not been re-scored against Tables A–C yet.
- Uganda's 2026 sector figures are still Q1 only; look for the Q2
  dashboard.

## 2026-10-05 — Dzaleka update since 22 Sept + watch list

**Focus:** Refresh `docs/DZALEKA_SITUATION_RESEARCH.md` ahead of
presenting the preliminary research to the professor.

**Sources consulted:** Nation Online and MBC (mid-Sept 2026, quoting
UNHCR Malawi and the Commissioner for Refugees); The New Humanitarian
(30 Sept); SOS Médias Burundi (18 Sept); Malawi24 (5 Oct, HRDC); Inua
Advocacy / Dzaleka Online (Refugee Bill date); UNHCR ARR 2025 Malawi;
UNHCR Malawi country page; OCHA FTS API.

**Findings:** WFP blanket rations ended Sept 2026; draft Refugee Bill
due 9 Oct; UNHCR Malawi 22.8% funded in 2025, no 2026 funding update;
Chitipa relocation stalled (145 vs. 439 ha discrepancy); serious
security allegations, all unverified.

**Files touched:** `docs/DZALEKA_SITUATION_RESEARCH.md` (updates merged into §1–12,
§14 watch list), `docs/RESEARCH_LOG.md`.

**Open questions / next steps:** work through the §14 watch list,
starting with the Refugee Bill on 9 Oct.

## 2026-10-05 — Length of stay and the three durable solutions

**Focus:** How long people stay in Dzaleka, and the current status of
UNHCR's three durable solutions (voluntary repatriation, resettlement,
local integration) for Malawi.

**Sources consulted:** UNHCR Annual Results Report 2025 – Malawi
(Outcome Areas 13, 14, 15); UNHCR submission to the UPR, 50th session
(Apr 2025); Congressional Research Service IF12813 (US admissions
suspension); Malawi Refugee Law Reader (AfricanLII); Refugee Studies
Centre (2010); Journal of Folklore and Education (2024); Maravi Post
(2017); Inua Advocacy (Jun 2026); Border Monitor (Oct 2026).

**Findings:**
- No official average-length-of-stay figure exists. Proxies: camp is 32
  years old; residents have been refugees up to 28 years; 39% of the
  registered population is still awaiting refugee status determination.
- 2025 exits from all solutions combined: 775 people (~1.2%) vs. ~3,600
  arrivals.
- Repatriation: 135. Resettlement: 634 departures, but submissions fell
  79% (2,430 → 499); complementary pathways fell from 43 to 6.
- Local integration is legally blocked (Art. 34 reservation;
  naturalisation applications refused).

**Files touched:** `docs/DZALEKA_SITUATION_RESEARCH.md` (new §8;
sections renumbered — the watch list is now §14).

**Open questions / next steps:** request the distribution of residents
by year of arrival from UNHCR or the Department of Refugees; confirm the
global 2025 resettlement figure against UNHCR's own publication.

## 2026-10-05 — Durable solutions history since 1994

**Focus:** Historical series (1994–2025) for voluntary repatriation,
resettlement (including destinations such as Australia) and local
integration from Malawi.

**Sources consulted:** UNHCR Refugee Data Finder API (`/solutions` and
`/population`, coa=MLW — note that UNHCR uses MLW, not MWI); UNHCR
Annual Results Reports 2024 and 2025 – Malawi; UNHCR Regional Bureau
for Southern Africa resettlement dashboard (Mar 2025); UN Malawi
Country Results Report 2022; ICMC/Xinhua (2010); Malawi Refugee Law
Reader. Dead ends: the UNHCR Resettlement Data Portal is restricted;
global resettlement statistical reports (2008, 2011) don't break out
Malawi.

**Findings:**
- Repatriation of Dzaleka-profile nationalities totals 1,520 in
  1994–2025.
- Resettlement data points: 227 (2009), 915 (2022), 1,770 (2024), 634
  (2025). Destinations include the US, Australia, Canada, New Zealand,
  Norway, Sweden, Finland and the Netherlands.
- No naturalisations recorded in any year.

**Files touched:** `docs/DZALEKA_SITUATION_RESEARCH.md` (§8.6).

**Open questions / next steps (deferred — not contacting UNHCR for now):** request the year-by-year resettlement
series by destination from UNHCR Malawi or the Regional Bureau for
Southern Africa (the dashboard contact listed in the source); the
exact 2023 departure figure is still missing.

## 2026-10-05 — Full refresh of the Dzaleka document and cluster re-scoring

**Focus:** Bring `docs/DZALEKA_SITUATION_RESEARCH.md` fully up to date,
then check whether the cluster recommendations (§13, formerly §12) still
hold.

**Changes:**
- Fixed stale statements:
  - over-capacity now ~525% at ~63,000 (derived);
  - the $8M→$1M "spending authority" cut is now distinguished from the
    $12.64M 2026 budget;
  - the government is now on record via the Commissioner for Refugees;
  - the "UNHCR stopped registering" claim is partly explained
    (registration moved to the Department of Refugees);
  - evidence gaps expanded.
- §9 theory of change: problem statement and levers revised to include
  durable-solutions closure, the end of blanket rations, and the
  cross-case nuance (funding visibility, not funding in general, is what
  is neglected in Malawi).
- §13 re-scored. A → leverage Very high, tractability Low–moderate
  (time-bound); B and D → neglect Very high; C → tractability higher
  (Cox's Bazar template); E broadened to a "data blackout". New awareness
  angle "No way out".
- `docs/comparison.md` Dzaleka baseline row updated; pointer note added
  to `docs/cases/dzaleka.md`.

**Conclusion:** the Sept 2026 recommendation (B, C, E, G score best)
still holds, with three shifts: A moves up (time-bound bill window), D
becomes more urgent, and Dzaleka's case for focus is stronger. Still not
narrowing to a single lever before the 9 Oct bill and the October
targeted distribution.

## 2026-10-05 — Funding table rewritten for clarity; 90% cut removed

**Focus:** The §3 funding table mixed a global figure (UNHCR worldwide
spend) with a Malawi figure (requirement), and needs with spending.

**Changes:**
- Split into a one-line global context and a Malawi year-by-year table
  (budget / money available / % covered / spent) for 2024–2026, from the
  UNHCR Annual Results Reports 2024 and 2025.
- **Correction:** the "$8M → $1M (−90%)" UNHCR Malawi cut had no linked
  source and could not be verified, so it was removed everywhere (§3,
  §10, §13, awareness angle 1).
- Replaced with verified figures: funds available $8.4M (2024) → $6.0M
  (2025); 2026 budget halved to $12.6M; a 40% spending-authority
  reduction in 2025 per the UN Resident Coordinator (via FairPlanet,
  secondary).

## 2026-10-05 — Source audit of the Dzaleka document

**Focus:** Apply the same check that caught the funding table problem
(mixed scope, unsourced numbers, arithmetic) to the whole Dzaleka
document, then the comparison.

**Corrected:**
- GHO $23B mislabelled as "the UN's" ask.
- IDA refugee window: 21 eligible countries (Dec 2025), not 14.
- UPR votes: 228 + 65 + 1 split = 294.
- Election: held 16 Sept, declared 24 Sept 2025, 56.8% vs 33.0%.
- Unsourced "117 children" removed (505 detained, per SALC; 902 by
  26 May, per HRW).
- Burundi share of the non-DRC population: ~63%, not 91%.
- "UNHCR has not declared Burundi safe" was wrong: returns have been
  deemed safe since 2017 and are promoted since late 2025, amid
  coercion concerns.
- 109 Burundians repatriated from Dzaleka in Oct 2023, not 2025–26.
- The "government is pursuing a 2026 back-to-camp policy" overstatement
  (only the 2023 directive remains in force).
- Parametric insurance: ~$408k, $33/household/month for 3 months.
- Tumaini 11th edition was 2025.
- Mental-health study: peer-reviewed screening, two of five authors
  affiliated with FSF.

**Added:**
- Homeland Security Minister Mukhito (Nation, 26 Jul 2026): the
  government is considering citizenship for some long-staying refugees.
  This was propagated to §8.4, §8.5, §9 levers, cluster A, the "No way
  out" angle and the watch list.
- WFP $12/person = 60% of a $20 ration (Jul 2026).
- Links for crime, INSPIRE-O, Plan exit and Ockenden.

**Not re-verified:** listed explicitly in §9 ("Audit of 5 Oct 2026").

**Comparison:** Kayilizi cost figure fixed; note added that the
baseline funding row is not like-for-like.

**Not yet audited:** the four other case files (Kakuma, Bidibidi,
Za'atari, Cox's Bazar).

## 2026-10-05 — Pathway B restructured with explicit units

Every figure in §3 now states its unit, and the section was split
accordingly:
- 3.1 Global (per year)
- 3.2 UNHCR Malawi (per year, whole operation)
- 3.3 WFP rations (per person, per month, by date)
- 3.4 Funding gaps (total for a stated period)
- 3.5 Context

Derived scale figures were added and labelled as derived: ~$100 per
refugee per year from UNHCR in 2025; ~$1.26M/month for full rations.

## 2026-10-05 — Focus proposal: cluster G (plan B: C)

**Decision (for discussion with the professor):** focus on cluster G
(local/faith-based response). The intervention is an open tool, free for
anyone, with FSF as its first user.

**Two levels:**
- Research level: continuity of essential services when they come to
  depend on local, volunteer-based actors.
- Case level: the FSF clinic (asynchronous telemedicine, caravan-borne
  donated medicines, spreadsheet stock), as illustration and possible
  pilot.

**Facts from the team (not public):**
- caravans roughly every 3 months, 8–30 volunteers, up to 3 kg each, so
  24–90 kg per caravan at most;
- no local stock to buy (site visit).

**Corrections during the discussion:**
- Initial tool ideas (case referral, clinic records) sat in D/E, not G.
- G must start from the refugee's entry point.
- Local purchase was dropped.

**Next:** ethical field mapping of how refugees seek help; clinic
baseline. Plan B: cluster C.

**Files touched:** `docs/DZALEKA_SITUATION_RESEARCH.md` (§13).

## 2026-10-05 — Dzaleka document restructured into ToC format

Reorganised `docs/DZALEKA_SITUATION_RESEARCH.md` to follow the case-file
format in `CONCEPT.md`, then clusters, then the rest.

- **Part I:**
  - Baseline.
  - Pathways A–D. Political context, length of stay/durable solutions
    and origins moved under A; family and health moved under D.
  - New cross-pathway causal skeleton (mermaid diagram).
  - Evidence gaps/audit.
  - Draft ToC skeleton, now complete: problem statement, long-term
    outcome, one intermediate outcome per pathway, assumptions, levers.
- **Part II:** actors, clusters, proposed focus, awareness angles.
- **Part III:** watch list and sources.

All cross-references were renumbered and acronym first-use was
re-checked. No content was added beyond the skeleton, outcomes and
assumptions.

## 2026-10-07 — Shift from diagnosis to solutions

The professor's feedback on the ToC: the research must start from what we
can do that actually changes something in the camp. The situation research
is kept unchanged as context.

**Constraints clarified the same day:** no funding; output is free and open
source; small impact is fine; the aim is to start a line of technology
development. A first draft built on funded pilots (remote work, cash) was
replaced accordingly. Its livelihood evidence is kept as context.

- **New:** `docs/SOLUTIONS.md`. One or more open-source tools per cluster
  (A1 law comparator, B1 funding tracker, C1 risk/evacuation map,
  D1 help directory, E1 open dataset, G1 caravan and stock planner, G2
  help-seeking entry point), scored on real user, small change, zero
  budget, data safety, duplication, research value and replicability.
- **Recommendation:** G1 first (FSF is a guaranteed user), C1 as the
  research track (mid-Dec rains), E1 as a by-product.
- **Open point:** whether G1 counts as cluster G, given the 5 Oct
  correction that clinic records sat in D/E.
- **Tooling:** the Tavily API key failed (unauthorised); the built-in web
  search was used instead.

**Next:** discuss with the professor; ask FSF for the stock spreadsheet
structure and next caravan date; check MapMalawi's OSM data for Dzaleka.

**Later the same day:** asked to think outside the box (apps for refugees,
awareness, practical ideas). Added §3 to `SOLUTIONS.md` with 12 ideas
(X1–X12) in three groups: apps for refugees, moving money without
funding, and awareness. Favourites: X10 "Live on $8" (awareness game), X1
"Is this offer real?" (scam/trafficking checker), X7 "Reverse caravan"
(crafts out on returning FSF caravans). Revised recommendation: one
awareness piece (X10) plus one practical tool (G1 + X7, or X1), with C1
as the research track. RICS removed from the document at the user's
request.

**Rewrite with a reality filter (same day).** Builders are the user (with
Claude) and the professor; FSF gives context only; no funding; no field
presence. `SOLUTIONS.md` was rewritten. Key findings:
- Most refugee apps die ("digital litter": most of 169 apps from 2015–16
  were defunct by 2018), so build into something already used.
- Dzaleka already has a refugee-led platform, Dzaleka Online Services
  (Dzaleka Connect; public API; 149 services; alerts; Met Malawi weather;
  last commit 5 Oct 2026). It is English-only and web-only, mostly built
  by one developer, and the `dos` repository has no licence file.
- Radio Yetu broadcasts in six languages (2026 status unconfirmed).
  TakenoLAB is a refugee-led tech school.

Recommendation: Option 1, contribute languages, a low-data version and a
weekly radio bulletin to DOS; Option 2, rain/heat alert thresholds as the
research track (the flood hazard at Dzaleka is not evidenced
yet). Next: contact Dzaleka Connect before writing code.

**Re-researched with Tavily (same day).** Fixed the Tavily key: the
project-level config held an old key that overrode the valid global one.
Corrections and new findings in `SOLUTIONS.md`:
- DOS is richer than first stated: "Get help now" hotlines, Rights
  Navigator, essentials in EN/FR/SW/Chichewa, Easy Read, open data
  platform. There is no Kirundi or Kinyarwanda version.
- DOS 2025 report: 17,952 users but only 3,705 in Malawi and 1,697
  returning. The gap is reach inside the camp, not features.
- Population by origin (DOS): DRC 65%, Burundi 22%, Rwanda 13%.
- Yetu Radio is active in 2026; sources disagree on its languages (5 vs 6)
  and frequency (107.6 vs 99.1 MHz).
- Flooding is documented: Friedman (2021, Virginia Tech) modelled Dzaleka
  from 3.5 cm drone imagery; erosion patterns predict collapsed houses.
- Recommendation now: Option 1 "last-mile kit" (DOS API → weekly radio
  script, WhatsApp cards and a printable sheet in Swahili/French); Option
  2 rain warnings by zone (research track) building on Friedman 2021.


## 2026-10-07 — Online microwork and paid surveys for refugees

Question from the user: could Dzaleka refugees earn from online
microtask or survey sites, and actually receive the money? New file:
`docs/ONLINE_MICROWORK.md` (Tavily).

- PayPal does not work in Malawi, which blocks PayPal-only platforms
  (e.g. Prolific).
- Payoneer works in Malawi (Toloka, Clickworker and Upwork pay through
  it), but its ID check does not list refugee documents.
- Centenary Bank has an agency in Dzaleka (17,420 accounts).
- The biggest catch is the official rate (~MWK 1,750/$) against the
  parallel market (3,500–4,500), so money earned online loses about half
  its real value.
- Realistic pay is ~$1.40–5.50 an hour, and the work is irregular.
- Proposal: a verified "online work that really pays" guide (Option 1
  content), built from residents' real payout experience. Ask TakenoLAB
  and Dzaleka Connect first.

## 2026-10-07 — SOLUTIONS.md restructured as "Dzaleka Info Bridge"

The user found SOLUTIONS.md confusing and asked to learn from examples like
refugeeconnectivity.org. Reviewed with Tavily: Connectivity for Refugees
(UNHCR/ITU/GSMA; 11 countries, not Malawi), GSMA "Digital Lives of
Refugees" (2026: only ~1/3 in Kiziba and Bidi Bidi have used mobile
internet), GSMA "Digital Worlds" (58% fear phone scams), ConnectRefugee
(Nakivale: verified NGO announcements in 5 languages, built by
refugees), Internews rumour tracking, Hello Hubs (Rhino Camp: community
governance).

SOLUTIONS.md now frames one product with a core (weekly digest: DOS →
radio script, WhatsApp cards, A4 sheet, in Swahili/French) and three parts:
A, a questions and rumours loop; B, heavy-rain warnings by zone (shadow mode
in the 2026–27 season); C, a verified online-work guide. Added a lessons
table, risks and a roadmap.

**Critical review and revision (same day).** The user asked whether the
proposal is real. Verdict: buildable, but the need is an untested
hypothesis (no resident consulted; DOS's Facebook, WhatsApp groups or the
radio may already carry the information; weekly content may be thin; it
would add unpaid weekly work for reviewers). SOLUTIONS.md revised:
- Step 0 is now validation: three questions to DOS, Yetu Radio and
  TakenoLAB, plus university ethics approval.
- Step 1 is now fixed essentials (urgent help, hotlines, scam warnings)
  translated once into Kirundi/Kinyarwanda, as radio spots, A4 sheets and
  WhatsApp cards. This is the only documented gap.
- The weekly digest becomes Step 2, conditional and monthly by default.
- The rumour loop is removed (needs paid staff).
- The rain warnings are described honestly (area forecast plus a fixed
  risk map) and need ground truth; shadow mode Dec 2026 – Apr 2027.

## 2026-10-14 — Seven options documented for discussion (SOLUTIONS.md §9)

For the 15 Oct meeting with Professor Yorke Rhodes, added section 9 to
SOLUTIONS.md: seven candidate interventions (community reporting,
multilingual information, weather alerts, open map data, climate risk,
needs assessment, existing systems), a comparison table, a synthetic-data
MVP for the reporting option and questions for local partners. No option
selected; reporting is the user's current preference. Sections 1–8 left
unchanged.

Checked 14 Oct 2026:
- Met Malawi (DCCMS) publishes a public CAP RSS feed; latest item 12 Oct
  2026; alerts are district or national, not camp zones.
- Sahana Eden (MIT), Ushahidi platform (AGPL) and FixMyStreet (AGPL) are
  all actively maintained on GitHub.
- HOT Tasking Manager API: no project matching "Dzaleka".
- HDX: five Dzaleka datasets, all UNHCR surveys (nutrition 2012/2016,
  socio-economic 2017, cash PDM 2020, RMS 2023); no map layers.
- OSM has the site, hospital, health centre and market as features.
  Building and path completeness not measured: Overpass returned
  504/406 errors. Still open.
- Defesa Civil Alerta: operator-run cell broadcast (MIDR + Anatel, since
  Dec 2024); ITU technical contribution is restricted access.

## 2026-10-15 — Refugee Bill presented (diagnosis update)

Tavily search on the draft Refugee Bill announced for 9 Oct, plus Dzaleka
news since 5 Oct.

- **Held as announced.** On 9 Oct the Special Law Commission (chair
  Justice Prof. Redson Kapindu) presented its report and a draft
  Refugees (Protection and Management) Bill. Confirmed by MBC, the
  public broadcaster.
- Key proposals: asylum seekers stay in camps; recognised refugees "with
  valid reasons" may **apply** to live outside; right to work and to run
  small and medium businesses in "designated areas"; equal access to
  education; Eligibility Committee, Appeals Board and appeal to the
  courts; Department of Refugee Services; stateless persons; a separate
  Disaster Risk Management Amendment Bill.
- **Not law yet:** next steps are the Minister of Justice → Cabinet →
  Parliament. No Cabinet date has been found. MHRC urged fast-tracking (13 Oct).
- Conflict kept: Streamline (a Kenyan aggregator) says the bill
  "dismantles" encampment. MBC describes only a permission-based exception.
- Full bill text not found online. Citizenship provisions not reported.
- Malawi at UNHCR ExCom (Oct 2026): 939 RSD decisions in 2026; Chitipa
  settlement site reaffirmed.
- Dead end: "relocate refugee centres to the border in December" is a
  South African story, not Malawi.
- Also seen, not added to the case file: SOS Médias Burundi (single
  source) reports a Burundian trader's death after a collision with a
  police vehicle near Dzaleka (6 Oct); the Tumaini Festival cancelled its
  2026 edition (Dzaleka Online).

**Files touched:** `DZALEKA_SITUATION_RESEARCH.md` (§2.1 table and
update, durable-solutions openings, watch list), `SOLUTIONS.md` (15 Oct
note).

**Next:** get the full report/bill text (Law Commission, Inua Advocacy);
score it against Inua's 7-point checklist; watch for Cabinet adoption.

**Later the same day — legislative path.** Tavily: Constitution ss. 73–74
(21-day assent, veto override, entry into force by Gazette), Law
Commission Act (report → Minister → Parliament), Standing Order 114 (two
Gazette notices ≥21 days apart before the first reading; from a 2018
guideline, current text not checked), Ministry of Justice stages. Next
sitting: 9 Nov – 11 Dec 2026 (mid-year budget review); the bill is not
listed and the timing makes it very unlikely. Earliest realistic window:
2027. Precedent: law-reform bills stuck for years at the Ministry of
Justice (Nyasa Times, Jan 2026). Added to `DZALEKA_SITUATION_RESEARCH.md`
§2.1. The user proposed a project to consolidate eligibility information
for refugees; it was discussed, not yet added to `SOLUTIONS.md`.

**Later the same day — section 10 added to SOLUTIONS.md.** At the user's
request, the eligibility-information idea was developed as a proposal,
"Know your status": three layers (rules today / tracker and explainer /
eligibility guide), so most of the work stays useful if the bill is never
passed; phases with decision gates and stop/pivot rules; and a list of
knowledge to collect (law, politics, audience, ecosystem, translation,
safety and liability, technical). Not selected; for discussion with the
professor.

**Later the same day — existing work check (chatbot idea).** Tavily plus
direct fetches. No chatbot for Dzaleka/Malawi refugees found (absence of
evidence; ask DOS, Inua and TakenoLAB). The DOS Rights Navigator already
covers most of the planned "rules today" layer (English, web; 1989 Act,
1990 Regulations, gate pass, legal aid directory, incident tracker). The
Inua Advocacy guide (Dec 2024) targets the public and advocates. UNHCR
HELP Malawi returned 403, so it is still to check by hand. Elsewhere:
Signpost (AI pilot needs a human in the loop; not in Malawi), IRC ALMA,
IRAP Mona, UNHCR La Chama, Rafiki AI in Kakuma (single source). WhatsApp
Business has banned general-purpose AI bots since 15 Jan 2026. Design
consequence recorded in SOLUTIONS.md §10: build on the Rights Navigator,
as a guided (menu) bot.

**Later the same day — risk table and partner decision.** Added to
SOLUTIONS.md §10: the risks of a keyword-search bot (main one: "proposed"
read as "in force"; mitigations: status label and date on every answer,
expiry dates, multiple-choice results, per-answer disclaimer and referral,
no stored queries, one official number). The user has no Malawian
partner, so publishing under a partner's name was dropped. Decision: a
local partner (DOS or Inua) is a launch condition, not a start condition.
Without one, the bot stays a research prototype.

**Later the same day — SOLUTIONS.md reorganised.** At the user's request,
rewritten around three paths: (1) change a constraint (partners and
residents first; funding; no advertising); (2) the structural lever:
evidence for the Refugee Bill (proposed focus), tracker, later
monitoring and eligibility guide; (3) small, real and research (rain
shadow mode, OSM, translated essentials, guided chatbot, live map). One
overview table gives feasibility and how each option changes reality.
Set aside: reporting to organisations, needs assessment, live-map alerts
about people, advertising, standalone app, digest, rumour loop. The
pre-reorganisation version (with the 15 Oct sections 10–11 detail) was
backed up outside the repo; it is not in git.

**Later the same day — Path 1 removed.** The user does not want funding,
partner contact or conversations with residents in the plan. SOLUTIONS.md
now has two paths: (1) the Refugee Bill (ideas 1A–1D) and (2) small, real
and research (2A–2E). Without anyone in the camp, the information tools
(2C–2E) stay research prototypes. Advertising and the ethics and partner
items were removed with Path 1.

## 2026-10-15 — Family tracing: REFUNITE review and idea 2F

The user proposed a "Tinder-style" mutual-match platform to find missing
relatives. Tavily plus direct fetches:
- REFUNITE (Refugees United) already does this: anonymous profiles,
  search by name and markers, private messages. It claims 1M+
  registrations and 75k+ families reconnected, and lists Malawi, the
  DRC, Burundi and Rwanda. m.refunite.org is live with 12 languages,
  none of them Kirundi, Kinyarwanda, Lingala or Chichewa. The public
  profile is visible except contact details; all usage data is logged.
  Signs that the platform is idle: the site shows "© 2024", the news is
  old and the figures are unchanged; the organisation has moved to
  Relay, RelayID (2025) and Relay Funder (Dec 2025). The EUAA 2025 guide
  still recommends it.
- The Red Cross RFL works inside Dzaleka (Malawi Red Cross and ICRC).
  ICRC Trace the Face has a southern Africa version.
- Decision: no new platform (splits users; persecution risk; no
  verification). Added idea 2F to SOLUTIONS.md: an open-source module
  for matching Great Lakes names (spelling, order, Christian-name and
  place-name variants), evaluated on synthetic data only. Added to the
  proposed focus at the user's request.

**Later the same day — 2F expanded as "Open Great Lakes Names".** At the
user's request: the open dictionary becomes the core (usable without
anyone adopting the module), plus an intake guide for tracing services
(all names in any order, parents' names, colline, the province name at
the time; never ethnicity or clan), language packs in phases (Kirundi,
Kinyarwanda and Congolese Swahili first; non-Latin scripts out for now),
and the evaluation. Sending the guide to the Red Cross would be a one-off
contact with an organisation; that decision is left to the user.

**Later the same day — delivery deferred.** Offering 2F to REFUNITE, the
Red Cross or UNHCR is now the final phase, decided after the evaluation.
Steps 1–4 do not depend on anyone agreeing, because the open outputs
stand on their own.

**Later the same day — family-separation data.** At the user's request
(to show why 2F matters), Tavily search for how many families separate in
displacement. No direct count exists; proxies were added to
`DZALEKA_SITUATION_RESEARCH.md` §5.2:
- ICRC missing persons: ~169k (2019, derived), 195k+ (2022), 284,400
  (end 2024, +68%), "227,000+" (end 2025) vs 409,855 open cases (end
  2025). The divergence is kept: likely different measures and caseload
  reviews.
- ICRC Africa: 40,708 → 71,000+ (2019 → Jun 2024, +75%).
- UNHCR unaccompanied and separated children: 25k asylum applications
  (2019), 51.7k (2022), 218k registered (2024); these are not one series.
- Great Lakes: Kenani 2017 (60% unaccompanied or separated), Kivu 2025
  separations, Burundi 2025; Dzaleka 67 (Dec 2025).
- No share of separated refugees for the Great Lakes (gap); Syrians in
  Jordan 36.5% as a comparator.
Summary added to SOLUTIONS.md 2F ("Why it matters").

## 2026-10-19 — NameBridge concept, timetable, 2F scope

- Added `docs/CONCEPT-IDEA.md` ("NameBridge", supplied by the user): option
  analysis for a cross-border name-intelligence system for missing-person
  search. Its §14 wrongly said `SOLUTIONS.md` returned a 404 (the repo is
  public and the file was on `main`); corrected.
- Added `docs/TIMETABLE.md`: weekly scope from 19 Oct to 18 Dec 2026, with
  2F as the main track, 1A second, 1B and 2A as small fixed tasks.
- Week 1, first task: `SOLUTIONS.md` 2F now has "What 2F takes from
  NameBridge". Adopted: sourced, typed dictionary entries with confidence
  and review status; generated entries stay `proposed`; negative ("not the
  same name") entries; etymology as low-weight expansion only; original
  names never overwritten; the §11 language-pack format; Burundi sibling
  naming kept as an evidence gap; recall@10, precision and false-match
  rate per language; Splink as an optional comparison. Not adopted: the
  protected case graph, human review interface, shadow pilot, deployment,
  real-data benchmark, federation and biometrics (they need partners or
  real records).
- Next: Kinyarwanda literature; 1B tracker page; search for the full bill
  text.

**Later the same day — direction changed to NameBridge.** The user
clarified that the project's work is NameBridge itself (`CONCEPT-IDEA.md`),
not 2F with parts of NameBridge. The rest of `SOLUTIONS.md` is kept but not
used. `TIMETABLE.md` rewritten around NameBridge §10 phases 0–2 compressed
into 9 weeks (19 Oct–18 Dec 2026), with a proposed Great Lakes → Malawi
pilot corridor (Kinyarwanda, Kirundi, Congolese Swahili) and synthetic data
only; phases 3–4 after the semester and only with a tracing partner. The
"What 2F takes from NameBridge" subsection was replaced by a short pointer;
README, `SOLUTIONS.md` header and `CONCEPT-IDEA.md` §14 updated to match.

**Later the same day — FSF in the final phase; no sale.** The user decided
NameBridge will not be sold. The final phase in `TIMETABLE.md` now offers it
free of charge to the tracing organisations and to Fraternidade Sem
Fronteiras, whose work with children in care (foster children, the Órfãos
do Congo project) could use it to trace relatives; minors follow the
protected-person rules (§8, control 7). The user plans to present the
project to FSF and hear their view.

**Later the same day — timetable aligned with CONCEPT-IDEA.** Audit found
gaps; fixed: phase 0 data rules (sharing, retention, disclosure, incident
response); §9.3 temporal holdout, name-only vs full-evidence results and
fairness slices; §12 must-haves (regression suite, graph API, role-based
access, access log, retention/deletion); option 4 (commercial) tested only
with a free licence and no data leaving our machine. New table of
deliberate differences (9 weeks, synthetic data, no advisory group,
Latin-script corridor, ~2,000 relationships, phases 3–4 conditional) and
deferred should-haves. `CONCEPT-IDEA.md` §10 gains "Final phase — free
offer": not sold; FSF uses an intake guide derived from the packs and
refers cases to an authorised tracing service, without running the system.

**Later the same day — §8 controls added.** A second check found §8
controls missing from the timetable. Added on synthetic data: consent and
lawful basis (4) and protected-person flags (7) in week 7; progressive
disclosure (8) and challenge and correction (9) in week 9. Controls 10 and
11, the non-corridor naming systems of §3 and most §13 questions are listed
under "Differences" as later work. What 18 Dec delivers: NameBridge phases
0–2 for the Great Lakes corridor, with the safeguards that can be tested
offline.

## 2026-10-26 — NameBridge week 1 (phase 0): scope and repo skeleton

**Focus:** `TIMETABLE.md` week 1, done a week late (planned 19–23 Oct).

**Sources consulted:**
- `DZALEKA_SITUATION_RESEARCH.md` §1, §2.4 — population by origin (services.dzaleka.com/data, Mar 2025) and new-arrival mix (UNHCR).
- `CONCEPT-IDEA.md` §2.3, §8, §10 phase 0, §12.

**Findings / decisions:**
- Pilot corridor confirmed: Great Lakes → Malawi. DRC 37,245 (65%), Burundi 12,604 (22%), Rwanda 7,135 (12%) of 57,438 in Dzaleka, Mar 2025; together about 99%.
- Users: tracing caseworkers in authorised services (phase 3 onward, with a partner); linguists and community experts for the public graph; FSF only through the intake guide; the researchers this semester. Not users: the public, families searching directly, law enforcement and governments (proposed; to confirm with the professor).
- Allowed purposes and prohibited uses written from §8 control 1 and the §12 "should not have" list, plus no locating people for enforcement or surveillance.
- Licences: code Apache-2.0 (patent grant); graph and packs CC BY 4.0.
- Burundi sibling-surname question (§2.3): the Kirundi pack will record surname agreement as `unknown` until sourced.

**Files touched:** `docs/SCOPE.md` (new), `namebridge/` (new skeleton), `docs/TIMETABLE.md`, `README.md`, `docs/RESEARCH_LOG.md`.

**Open questions / next steps:**
- Professor to see `SCOPE.md` (week 1 "done when").
- Week 2: threat model, desk data-protection assessment, data rules, benchmark protocol; start Kinyarwanda naming research.

## 2026-10-26 — Evidence check of the week 1 scope (Tavily)

**Focus:** the user felt phase 0 went too fast; second desk-research pass to test every claim in `SCOPE.md`.

**Sources consulted:** listed as [S1]–[S16] in `SCOPE.md`. Main ones: UNHCR figures via FairPlanet (Oct 2024); USCRI on Dzaleka UASC (2026); Rwanda Law 71/2024; Burundi Code des personnes et de la famille 1993; Université du Burundi onomastics paper (Bigangara 1982); DRC Family Code via FamilySearch and an ICC annex; Malawi Data Protection Act 2024; HRW on Rohingya data (2021); RFL Code of Conduct; CongoNames corpus (*Data*, Jul 2026).

**Findings:**
- Confirmed: corridor shares (UNHCR 36,469 / 12,291 / 7,019 at 31 Oct 2024; DOS 65 / 22 / 12% Mar 2025). Need: the Red Cross in Dzaleka "can only cross-reference lists of other refugee camps" (USCRI) — the NameBridge task. Rwanda: law forbids a child bearing only all of a parent's or sibling's names (Law 71/2024 arts 38–39).
- Changed: Burundi is `disputed / context-dependent`, not `unknown` — free choice of name in law, no family names before Christianity, missionary patronymics, sons sometimes named after fathers. DRC packs organised by naming system; Swahili is the camp lingua franca, Lingala also spoken. Malawi Red Cross Society (with ICRC) named as the tracing actor. Governments: users vs data sources separated; repatriation screening added to prohibited uses (Rohingya precedent). Malawi DPA 2024 and RFL Code of Conduct added. UNHCR's 2015 policy allows law-enforcement transfers; our rule is stricter.
- New candidate source: CongoNames, 8.05 M real names, CC BY 4.0 — aggregate statistics only, after week 5 review.
- `[unverified]`: no 2026 nationality breakdown for Dzaleka found; UNHCR 2022 policy not checked on law-enforcement transfers; Duchaj & Ntihirageza full text not fetched; DRC Family Code read only through secondary sources.

**Files touched:** `docs/SCOPE.md`, `docs/TIMETABLE.md` (weeks 2 and 5), `docs/RESEARCH_LOG.md`.

**Open questions / next steps:** professor review of `SCOPE.md`; the unverified items above go into week 2.

## 2026-10-26 — NameBridge week 2 (phase 0): threats, DPIA, data rules, benchmark

**Focus:** `TIMETABLE.md` week 2, researched with Tavily; four separate documents, as the user chose. The user approved the proposed cost-of-errors default (missed candidate worse at retrieval; false match worse at confirmation).

**Sources consulted:** cited per document ([T*], [D*], [R*], [B*]). New since the scope check: ICRC 2022 RFL breach (515,000 people); RFL guide §7.3.2 (no contact details without the located person's consent) and §7.4.3 (closure); IFRC PrepareCenter ("sometimes traffickers are parents/relatives"; consent impossible for sought persons, so vital or public interest is used); Malawi DPA 2024 s. 17 (children), s. 30 (DPIA contents, submitted to MACRA before processing), ss. 19–26 (rights incl. against solely automated decisions); UNHCR 2015 policy §6.3.2 (law-enforcement transfers only for serious crime etc.); LINDDUN; IASC data-responsibility guidance 2023; GeCo (Christen); entity-centric ER evaluation (Binette 2024); Splink evaluation docs; DRC Family Code primary text (2017 consolidation, arts 56–64); UNHCR DRC situation (Malawi 41,071 DRC, 30 Apr 2026).

**Findings:**
- DRC Family Code (primary text): art. 56 order and spelling of name elements immutable; art. 57 same-family members with the same nom must add different complementary elements; art. 59 parents choose the name; art. 61 a parent who transmits a name must add at least one different element; art. 62 a married woman keeps her name and may add her husband's; art. 64 changes only by court. So DRC siblings can share a partial name — partial agreement is evidence.
- **Kinyarwanda (start of research):** HRW 1999 — written only since the early 20th century; official orthography often not followed (e.g. *burugumestri* / *burugumesteri*); most Rwandans do not share a family name. Records write the surname first, often in capitals; the ID card has one field, *Amazina*. **Conflict:** The New Times, 6 May 2026, says children "traditionally take the father's surname" and that some urban families now reconsider it. Law 71/2024 art. 39 forbids only bearing *all* of a parent's names. Next: find onomastic or statistical evidence (week 4).
- An unaccompanied child may have no parent or guardian to consent (s. 17), so the lawful basis must be vital interest with a best-interest assessment, not consent.
- Phase 0 exit: complete except the stewards and advisory group (gaps); phase 1 can start.
- `[unverified]`: Malawi DPA section numbers come from summaries (check against the Act); the HRW chapter on ID-card ethnicity still to cite precisely; Duchaj & Ntihirageza full text still not fetched.

**Files touched:** `docs/THREAT_MODEL.md`, `docs/DPIA.md`, `docs/DATA_RULES.md`, `docs/BENCHMARK_PROTOCOL.md` (new); `docs/SCOPE.md` (§8 exit check, Rwanda conflict, 2026 figure); `docs/TIMETABLE.md`; `README.md`.

**Open questions / next steps:** professor review of the five phase 0 documents, especially the cost ratios and targets (`BENCHMARK_PROTOCOL.md` §7) and the not-a-user rule; week 3: schema and validator, including the ethnicity guard (`THREAT_MODEL.md` §4.2).

## 2026-10-26 — UNICEF sources on child tracing, data protection and AI

**Focus:** the user asked whether UNICEF has reports related to the laws and procedures in the phase 0 documents.

**Sources consulted:**
- Primero / CPIMS+ — [primero.org](https://www.primero.org), [cpims.org](https://www.cpims.org), [UNICEF Digital Impact](https://www.unicef.org/digitalimpact/primero-information-management-system), [Admin Guide](https://support.primero.org/pdfs/primeroIMS/PrimeroAdminGuide/master/book.pdf), [User Guide](https://support.primero.org/pdfs/primeroIMS/PrimeroCPIMSUserGuide/master/book.pdf), [API doc](https://github.com/primeroIMS/primero/blob/main/doc/api.md), [community forum](https://support.primero.org/forum/t/family-tracing-and-reunification/318), [CPIMS+ review 2024](https://socialserviceworkforce.org/wp-content/uploads/2024/03/CPIMS_Review_Report.pdf).
- UNICEF, [Policy on Personal Data Protection](https://www.unicef.org/documents/policy-personal-data-protection) (effective 15 Jul 2020).
- UNICEF Innocenti, [Guidance on AI and Children 3.0](https://www.unicef.org/innocenti/media/11991/file/UNICEF-Innocenti-Guidance-on-AI-and-Children-3-2025.pdf), Dec 2025.
- UNICEF + The GovLab (NYU), [Responsible Data for Children (RD4C)](https://rd4c.org) and its [22-question audit tool](https://files.rd4c.org/22-Questions-to-Assess-RD4C-tool.pdf).
- Government of Malawi / UNICEF Malawi, [Reference Manual for Child Protection Workers](https://www.unicef.org/malawi/media/6011/file/Government%20of%20Malawi%20-%20Reference%20Manual%20for%20Child%20Protection%20Workers.pdf).
- Malawi, [Child Care, Protection and Justice Act 2010](https://justice.gov.mw/sites/default/files/2021-06/Child%20Care%2C%20Protection%20and%20Justice%20Act.pdf).
- ICRC/IRC/SCUK/UNICEF/UNHCR/WVI, [Inter-Agency Guiding Principles on UASC](https://www.icrc.org/en/publication/1101-inter-agency-guiding-principles-unaccompanied-and-separated-children) (2004).
- UNICEF, [Programmatic Guidance on Cross-Border Case Management](https://clearinghouse.unicef.org/download-ch-media/c2e55ade-f072-4e23-927e-dc7ebbbbe43c) — snippet only; full text could not be fetched.
- UNICEF MENA, [Children on the Move in North Africa](https://www.unicef.org/mena/media/28791/file/pub2025-003-l-children-on-the-move-in-north-africa-and-along-key-routes%20(1).pdf.pdf), 2025.
- UNICEF/DLA Piper, [Birth Registration – Phase Two](http://citizenshiprightsafrica.org/wp-content/uploads/2016/08/UNICEF-Comp-laws-Birth-Registration2_2016.pdf), 2016 (Malawi section).

**Findings:**
- **Primero / CPIMS+ is the closest existing system.** It is UNICEF-led inter-agency, open source, a certified digital public good, and has more than 10,000 users in more than 60 countries.
  - Its family-tracing module matches caregivers' tracing requests against registered children. Matching is configured by choosing which *fields* to compare (Solr-based). Results are labelled only "Possible" or "Likely".
  - It descends from RapidFTR, built for **Congolese refugees in Uganda** (2012–14).
  - It has a tracing-consent field and proGres / ICRC reference fields, and an API with `potential_matches` endpoints.
  - Interface locales listed (v1.7) are en, fr, ar, so, es, bd, id, ku: no Swahili, Kinyarwanda or Kirundi.
  - No evidence found of culturally aware name-variant handling. That is the gap NameBridge addresses.
  - Licence: "please carefully read our LICENSE" (not yet read). Malawi deployment: not found.
  - **Implication:** NameBridge could be offered as a name-variant layer for CPIMS+, via its API or as search synonyms, rather than a separate system. This is a decision for the user and the professor.
- **RD4C is UNICEF + The GovLab at NYU.** It has 7 principles and a 22-question audit tool; NameBridge can be checked against it. It is an NYU link for the professor.
- **UNICEF Guidance on AI and Children 3.0** has 10 requirements: safety, data and privacy, non-discrimination and fairness, transparency and explainability, best interests, and others. It says data processing for children on the move or without identification "should not entail large-scale, indiscriminate and wide-ranging collection" — matches DR-1 and the DPIA's minimisation.
- **UNICEF Policy on Personal Data Protection (2020)** has sections on automated decision-making, transfers, breach, and emergency contexts. It applies if UNICEF is a partner.
- **Malawi child law:**
  - The Child Care, Protection and Justice Act 2010 defines a child as under 16. The Constitution (amended 2017) says under 18 and prevails (UNICEF Malawi manual). NameBridge uses under 18 — consistent.
  - A guardian must be resident in Malawi (s. 38). This matters for consent and representation of unaccompanied children (`DPIA.md` (c)).
  - The manual's best-interest determination is a four-question test, citing the UNHCR BID guidelines (2008).
- **Scale:** Dzaleka registered **756 unaccompanied minors in 2016** (academia.edu study, `[unverified]`), against 67 registered unaccompanied or separated children with the Red Cross in Dec 2025 (USCRI). This is not the same measure; keep both.
- **Cross-border tracing:** UNICEF guidance recommends regional digital platforms, with tracing started within 72 hours of identifying a child (MENA 2025).

**Files touched:** `docs/RESEARCH_LOG.md`.

**Open questions / next steps:**
- Decide whether NameBridge targets CPIMS+ integration (affects week 3 schema and the API).
- Read Primero's LICENSE and matching code.
- Run the RD4C 22 questions on NameBridge.
- Try the cross-border case management guidance again.

## 2026-10-26 — How Primero / CPIMS+ matches (code read)

**Focus:** the user considers CPIMS+ relevant to NameBridge and decided this without consulting the professor. This entry records what it actually does, from its source code.

**Sources consulted:** [primeroIMS/primero](https://github.com/primeroIMS/primero), `main` branch, last push 19 Oct 2026, 76 stars: `LICENSE`, `app/services/matching_service.rb`, `app/services/language_service.rb`, `app/models/concerns/phonetic_searchable.rb`, `solr/configsets/primero/conf/schema.xml`; [CPIMS+ review (2024)](https://socialserviceworkforce.org/wp-content/uploads/2024/03/CPIMS_Review_Report.pdf); Primero [Admin](https://support.primero.org/pdfs/primeroIMS/PrimeroAdminGuide/master/book.pdf) and [User](https://support.primero.org/pdfs/primeroIMS/PrimeroCPIMSUserGuide/master/book.pdf) guides.

**Findings:**
- **Licence:** AGPL-3.0-or-later. The CPIMS+ and GBVIMS+ configurations (JSON bundles) are available on request from UNICEF. NameBridge stays Apache-2.0 as a *separate service* called over Primero's API. If code were merged into Primero, that code would have to be AGPL.
- **Matching (`MatchingService`):**
  - A Solr full-text "any of" query over boosted fields: names, other names and nicknames ×15; sex and age ×10; relatives' names ×10; date of birth ×5; relationship ×5; nationality, language and religion ×3; **ethnicity and sub-ethnicity** with no boost but still used as match fields.
  - Only children with `consent_for_tracing = true` are searched.
  - Top 20 results.
  - Scores are **divided by the best score in the same result list**. The top hit is always 1.0, however weak, so scores are **relative, not calibrated**.
  - "Likely" if there is only one result, or if score − mean > 0.7; otherwise "Possible".
  - There is **no "not found" or "insufficient evidence" outcome**; the weakest results are cut below 0.1 of the best.
- **Name handling (`LanguageService`, Solr schema):**
  - Names are split on spaces and stripped of diacritics.
  - Latin tokens are encoded with **Double Metaphone**, a phonetic algorithm designed for English and European names. Plus edge n-grams for prefix search.
  - No knowledge of name variants (Jean / John / Yohana), no handling of name structure (nom / postnom / prénom; Kinyarwanda surname-first), no transliteration paths, and no explanation of *why* names matched beyond which fields matched.
  - Name order is ignored (bag of tokens). That helps with reordering, but loses structure.
- **The CPIMS+ review (2024)** says data protection is one of the tool's strengths. Configurable FTR matching on chosen fields was added in v1.6.

**What this means for NameBridge:**
1. **The gap is confirmed.** The most widely used inter-agency tracing tool matches names with an English-oriented phonetic code and relative scores. NameBridge's sourced variant graph, calibrated scores and abstention address exactly that.
2. **Integration path:**
   - NameBridge as a separate service (Apache-2.0).
   - It reads a tracing request and candidate cases through Primero's API (`/api/v2/traces/:id/potential_matches`, cases, tracing requests).
   - It returns ranked candidates with explanations to the caseworker.
   - It writes nothing back automatically.
   - Lighter option: export graph variants as **Solr synonym lists** that a Primero deployment can load.
3. **Benchmark:** add a **"CPIMS+-style baseline"** (Double Metaphone + boosted field match + score/max normalisation) to `BENCHMARK_PROTOCOL.md`, so the comparison is against what caseworkers actually use.
4. **Ethnicity:** CPIMS+ uses ethnicity and sub-ethnicity as match fields; NameBridge does not (C12). Any integration must not read those fields. Document this, without judging the CPIMS+ design: in its setting, with consent and case management, it may be justified.

**Files touched:** `docs/RESEARCH_LOG.md`.

**Open questions / next steps:** confirm the integration direction with the user; if confirmed, update `SCOPE.md` (users and deliverables), `BENCHMARK_PROTOCOL.md` (new baseline), and the week 3 schema (a record shape compatible with Primero's case and trace fields).

## 2026-10-26 — Decision: CPIMS+ as integration target and baseline

**Decision (user):** adopt Primero / CPIMS+ as NameBridge's main integration target and comparison baseline, **without making it a dependency**. The core stays generic, so it remains usable with the Red Cross, REFUNITE and FSF.

**Changes:**
- `SCOPE.md`: CPIMS+ caseworkers added as future users; synonym export (week 9) and companion service (after the semester) added as deliverables; ban on reading ethnicity, sub-ethnicity, clan or religion fields from connected systems.
- `BENCHMARK_PROTOCOL.md`: CPIMS+-style baseline; new child-report error type.
- `TIMETABLE.md`: weeks 3, 6, 7 and 9, and the post-semester table.
- `THREAT_MODEL.md`: T13, unwanted fields via the API; design change 6, ingestion allowlist.

**Why:** CPIMS+ has no name-variant knowledge, an English-oriented phonetic code and relative scores (previous entry). It is the most direct route for NameBridge's variants to reach caseworkers.

**Limits accepted:**
- Synonym export carries only high-confidence variants; the calibrated scores, abstention and explanations need the companion service.
- CPIMS+ data is less structured than ours.
- The focus shifts towards children, so the 0.999 confirmation rule applies.
- AGPL means NameBridge stays a separate service.
- No CPIMS+ deployment found in Malawi, so it is a route to scale in the region, not evidence for Dzaleka.

## 2026-10-26 — Benchmark size and realism: naming profiles

**Focus:** the user questioned the 3,000-person benchmark, which Claude had chosen without a derivation, and asked how to bring reality into synthetic data without exposing real people.

**Decisions (user):**
- **Size from the targets.** `namebridge/src/namebridge/benchmark/sample_size.py` (with tests) derives the minimum from `BENCHMARK_PROTOCOL.md` §7: **25,300** people. Set to **26,000** (about 8,700 families, about 78,000 records), with equal thirds by origin (re-weighted to Dzaleka's real mix) and about half minors.
  - The binding constraint is minors' precision ≥ 0.999: 4,742 pairs with one false match allowed, × a design effect of 1.6.
  - The fairness slices need 1,471 pairs each.
- **"Patterns with sources, never people."** Five layers of reality: names, structure, variation, error rates and demography. Each parameter is sourced.
- **Naming profiles** (the user's idea): study the real list, keep only the findings, delete the raw data. Generate by recombining common elements and inventing rare ones (minimum 5 occurrences). No patterns of ethnicity, clan, tribe or religion.
- **Realism checks:** fidelity test (Jensen–Shannon divergence, local, only numbers leave), copy test (percentage only), a real-pattern test set from public variants, and a sensitivity analysis over error rates.
- **Security vs ethics:** FileVault is on and there is no Time Machine destination; iCloud Drive is active, so reference data lives in `~/namebridge-ref/`, outside synced folders. Encryption addresses leaks; minimisation (deleting the raw data) addresses the ethics.
- **For the professor:** whether NYU's IRB must confirm the aggregate use of public name lists.

**New sources:**
- NESA Rwanda exam result lists (2024/25).
- UN Security Council 1533 (DRC) sanctions-list aliases (`KAKOLELE`/`KAKORERE`, `MPAMO`/`MPANO`, `LUMISA`/`LUMINSA`/`LUMWINSA`).
- Kinyarwanda spelling reform, 13 Oct 2014 (met pushback, so old and new forms coexist).
- IJPDS 2023, South African health records: about 22% of name values differ between records of the same person; algorithms built on anglicised names fail on local names.
- Uganda EMR deduplication preprint, 2025.
- IJPDS: name errors are more frequent when the name is unfamiliar to whoever records it.

**Files touched:** `docs/BENCHMARK_PROTOCOL.md` (§2.1, §2.2, new §2.4, §8, §9, sources B11–B16), `docs/DATA_RULES.md` (DR-1), `docs/TIMETABLE.md` (weeks 4–6, progress, questions for the professor), `namebridge/src/namebridge/benchmark/`, `namebridge/tests/test_sample_size.py`.

**Open:** a Burundi name source; fidelity limits are to be set before the comparison in week 6.

## 2026-10-26 — Week 2 completion: verification and Kinyarwanda groundwork

**Focus:** close the items week 2 left unverified, and finish the Kinyarwanda groundwork (Tavily).

**Sources consulted:**
- Malawi, Data Protection Act 2024, primary text (PDF at mca.ac.mw).
- HRW, *Leave None to Tell the Story*: [Geno1-3-10](https://www.hrw.org/reports/1999/rwanda/Geno1-3-10.htm) and [Geno1-3-09](https://www.hrw.org/reports/1999/rwanda/Geno1-3-09.htm).
- Duchaj & Ntihirageza (2009), York University; Daley (2018), Oxford.
- Kimenyi (1978), "Aspects of Naming in Kinyarwanda", *Anthropological Linguistics* 20(6).
- Blog and press accounts of Rwandan naming (low confidence).
- UNHCR 2015 data protection policy §6.3.2, full conditions.
- Offensive X guide and the Act's definitions (registration threshold).

**Findings:**
- **Malawi Act, checked against its text:**
  - s. 17 (children); ss. 19–24 (rights); **s. 25 (automated decision-making)**; s. 26 (derogations); s. 29 (records); s. 30 (DPIA); s. 33 (DPO: public authority, large-scale monitoring, or large-scale sensitive data).
  - **s. 41: registration before processing for "controllers of significant importance"** (more than 10,000 data subjects resident in Malawi). A Dzaleka tracing partner likely qualifies.
  - `DPIA.md` and `THREAT_MODEL.md` corrected.
- **HRW 1999:** "Tutsi attempting to pass the barriers were usually identified by their identity cards and then slain" (Geno1-3-10). Now cited precisely for M9 / T8.
- **Burundi names (Duchaj & Ntihirageza 2009):** the Kirundi name is given first, and a French Christian name is added later, when "the original name becomes the surname". **Burundian refugees in Tanzanian towns changed to Swahili names** as a strategy of invisibility, and some kept pseudonyms after naturalisation (Daley 2018). Consequences:
  - new error type, "adopted name in exile" (`BENCHMARK_PROTOCOL.md` §2.3);
  - new threat **T14**: matching across a deliberate name change, routed as a protected-person case;
  - `SCOPE.md` §1 updated.
- **Kinyarwanda (Kimenyi 1978):** gender-marked prefixes — `nyira-`, `mukaa-`, `kaa-` feminine; `nya-`, `munya-`, `see-`, `nyiri-`, `rwaa-`, `ki-` masculine. Used only to keep generated names consistent with generated sex; never to infer sex (C12).
- **Rwanda fathers'-surname conflict:** accounts describe an optional third name from the father's side, and sibling names sharing a root as a "familial theme" (blogs, 2011; New Times, 2026), against HRW / Wikipedia, which say surnames are not inherited. Modelled as a varied parameter *q*, like Burundi's *p*. Low confidence until a statistical source exists (the NESA lists may show it in week 4).
- **UNHCR 2015 policy §6.3.2:** law-enforcement transfers only for a serious criminal offence, to a competent authority, if the transfer substantially assists and the data cannot otherwise be obtained, if it is proportionate, and **with consent for victims and witnesses**.
- **Still open:** the text of the 2022 GDPP on this point could not be fetched (Refworld blocked the extract).

**Files touched:** `docs/DPIA.md`, `docs/THREAT_MODEL.md` (T14, sources), `docs/SCOPE.md` (§1, S18), `docs/BENCHMARK_PROTOCOL.md` (§2.2, §2.3, B17–B18), `docs/TIMETABLE.md`.

**Week 2 status:** complete, except the GDPP 2022 text and the professor's review.

## 2026-10-26 — Deliberate name change in exile: patterns and rules

**Focus:** the user asked for name change in exile to be "taken into account in every context", and asked whether there is a pattern.

**Sources consulted:**
- Duchaj & Ntihirageza (2009), abstract via YorkSpace (full text could not be fetched).
- Malkki (1995) via *African Studies Quarterly*.
- Daley (2018), *Migration and Society*.
- IRRI, *A Dangerous Impasse* (2010).
- *American Ethnologist*, "Names are Problems".
- TRT Afrika and VOA (Jun 2023).

**Findings:**
- **The change is ordered (Burundians in Tanzania).** The Christian given name is replaced first, often by a Muslim name, and the Kirundi surname is kept. The surname is changed only if "too noticeable", to a Burundian name that passes as Tanzanian (Ha). It happens in towns and minority settings, not in settlements, and continues after naturalisation.
- **Rwandans in Uganda** change names *and* claim another nationality (Congolese) or a local ethnicity (Banyankole).
- **Congolese refugees** keep open names and close names by design, use interchangeable spellings (`Rashindi`/`Kashindi`) and use kinship terms loosely. UNHCR staff treated discrepancies with suspicion, which can harm protection cases.
- **Malawi, 2023:** the government said 55 genocide suspects sought by Rwanda may be hiding under Malawian names, and began revoking citizenships and passports; critics warned it could ensnare legitimate refugees. In 2020, a former Minister of Homeland Security was jailed for selling citizenship to Burundians and Rwandans.

**Decisions:**
- New cross-cutting document `docs/NAME_CHANGE.md` with seven rules: no edges between unrelated names; "possible name change" routed as a protected-person case; nationality is weak evidence; names never used as credibility evidence; no support for verification or revocation campaigns; intake takes the names a person chooses; name-change rate depends on setting.
- `SCOPE.md` §4: two new prohibited uses.
- `THREAT_MODEL.md`: T14 refined; new **T15** (output used against a refugee's credibility).
- `BENCHMARK_PROTOCOL.md`: ordered error type (*s1* > *s2*, both varied).
- `DATA_RULES.md`: intake rule.
- `TIMETABLE.md`: weeks 3 and 7.

**Open:** no study of name change among refugees in Malawi; rates of step 1 and step 2 unknown.

## 2026-10-26 — NYU IRB and public name lists (gate G3)

**Focus:** the user asked for research on whether NYU's IRB must review the aggregate use of public name lists.

**Sources consulted:**
- 45 CFR 46.102(e) and 46.104(d)(4) (Cornell LII, eCFR).
- NYU HRPP: How to Apply, Forms & Guidance, the Human Subjects Research Decision Tree (PDF), and the NHSR checklist.
- UAB on exempt category 4.
- NIH IRBO on NHSR (for comparison).

**Findings:**
- A human subject requires interaction **or identifiable *private* information**. Information is private only if a person can reasonably expect it will not be made public. Published exam results and the UN list are public.
- NYU's decision tree: publicly available existing data → "Not human subjects research. No application to the IRB office is needed."
- NYU HRPP: investigators need no formal determination **if sure**; if unsure, contact the HRPP. Formal NHSR is an abridged Cayuse application, usually for an external party (funder, data provider, journal).
- **Likely result: NHSR.** Reasons to still ask: the names are identifiable, some of minors; the topic is sensitive; publication is possible.
- **Not covered:** contact with people (native-speaker review in 2027) and phase 3 case data **will** be human subjects research.

**Output:** `docs/IRB_DETERMINATION.md` with three options (A self-determine; B email the HRPP, recommended; C formal NHSR via Cayuse) and a draft email. G3 updated in `TIMETABLE.md`; future IRB need noted under "not gates for the semester".

**Gate status:** G3 stays **open (hard)**. The professor chooses A, B or C; it closes when a written answer is recorded.

## 2026-10-28 — Unblocked work during the professor meeting: G6, UNHCR 2022, Malawi, G4/G5 examples

**Focus:** while G1–G3 wait for today's meeting, the user asked to advance everything not blocked by a gate (Tavily).

**Gate check:** G1 is open, so phase 1 work was not started. The items below are phase 0 gaps (UNHCR policy, Malawi name change), our own soft gate G6 (choosing a source; nothing downloaded) and decision support for G4/G5.

### G6: a source for Burundian names

| Candidate | What it is | Verdict |
| --- | --- | --- |
| **CENI 2025 candidate lists** ([e.g. Bujumbura province, National Assembly](https://www.ceniburundi.bi/wp-content/uploads/2025/02/BUJUMBURA-CANDIDATS-DEPUTES-2025.pdf); also communal lists, per [U. Antwerp archive](https://www.uantwerpen.be/en/projects/centre-des-grands-lacs-afrique/droit-pouvoir-paix-burundi/elections/elections-2025)) | Official "liste nominative définitive des candidats": surname in capitals, given names, birth year, sex, **ethnicity (Hutu/Tutsi/Twa)**, residence. Public by law; published Jan–Feb 2025 | **Proposed** as the Burundi profile source, on conditions (below) |
| National exam lists (concours national, 9th year) | Results announced publicly, but the orientation lists go to provincial offices (RTNB on X, 27 Aug 2026); no public name list found | Not available |
| `names-dataset` (PyPI, philipperemy) | 730k first names, 983k last names, Burundi included | **Rejected:** built from the 2021 Facebook leak of 533M accounts (its own README). Breach data; incompatible with `DATA_RULES.md` |
| Kimenyi 1989, *Kinyarwanda and Kirundi Names* (appendix: most popular names) | Book (Edwin Mellen) | Use for meanings and structure only; copyrighted, no frequencies |
| IJTPD 2016, "A Context-Based Approach to the Study of Names" (University of Burundi) | 70 student respondents; Kirundi surnames of Christian origin dominate; 54% named by the father | Structure only; sample too small for frequencies |

**Conditions on CENI** (proposed; user to confirm, since G6 is ours):

1. The parser **drops the ethnicity column on read**; it is never written to disk, counted or joined. This is stricter than DR-1.2, and is the ethnicity guard (T13) applied at ingestion.
2. The source is **named in the G3 email** to the HRPP (done in `IRB_DETERMINATION.md`), because the raw files contain ethnicity.
3. **Known bias:** adults only (born about 1955–2000), political candidates, more men. Recorded as a fidelity limit; Burundian children's names in the benchmark lean on the given-name trend sources instead.
4. Nothing downloaded until G3 closes. *What was read today:* only an extract of one PDF, to check its columns. No names were saved.

### UNHCR's 2022 General Policy (GDPP) on law-enforcement transfers

- Refworld (two URLs) and the UNHCR blog still fail to extract. Dzaleka Online Services lists the PDF (720 KB, 15 Oct 2022) without a working link in the extract.
- Indirect evidence: UNHCR's 2025 complementary-pathways guidance cites **GDPP para. 35** (inform the data subject before disclosing fraud-related data, with a right to object) and **para. 44** (assess the third party's protection before sharing).
- **Still open.** The 2015 policy §6.3 (serious crime, competent authority, etc.) remains our reference. *Next step:* download the PDF by hand in a browser and read it.

### Malawi name change

- Still no study of refugees changing names in Malawi.
- New: a documented chain of aliases for one genocide suspect (Rwandan → three Burundian aliases → a Malawian identity; Malawian passport 2007). Single source chain (The New Times via Nyasa Times, Jun 2023). Added to `NAME_CHANGE.md` §4 [N9] **without the names** (DR-1.1).
- New: 396 foreigners' papers revoked in 2023; a critic called it "indiscriminate" [N10].
- **Consequence:** the only Malawi evidence concerns alleged perpetrators, which rule 5 excludes, so it does not set benchmark rates.

### G4/G5 examples

- New `docs/GATE_EXAMPLES.md`: three invented cases for G4 (retrieval miss, minor false match, adult false match) and four for G5 (C1–C4), with options A/B/C for rule 5 (recommended: A).
- Possible new rule raised for G4: a minor never reaches "strong evidence" without a non-name check.

**Open:** user to confirm the CENI source for G6; GDPP text; professor's decisions on G1–G5.

## 2026-10-28 (later) — G6 closed: how the Burundi profile is built

**Question from the user:** how many names do the CENI lists hold, is there another safe source, and could social-media data be used with our filter?

**Findings:**
- **CENI size:** the 5 provincial National Assembly PDFs (e.g. Gitega 28 pages, Butanyerera 34 pages; party lists of up to about 46). Estimate **about 3,000–6,000 names**, not counted, because downloading waits for G3. After the ≥ 5 filter, only common elements survive. Commune and hill-council candidate lists (e.g. 486 candidates in one commune, *Le Renouveau*) were not found online.
- **Forebears.io:** already aggregated (8,340 Burundian surnames and 6,435 given names, with incidence). Its sources and terms pages could not be fetched; it is commercial; noise ("Jean" as a surname, "Mama" as a given name) suggests social-media-like inputs. Usable only as a cross-check, citing the figures, never copying the tables.
- **Kirundi and Kinyarwanda** are dialects of one language and share most of their name stock (Kimenyi 1989, *Kinyarwanda and Kirundi Names*, abstract via AfricaBib). The NESA lists, which are large and include minors, therefore cover most Burundian name elements.

**Social-media data refused**, with the filter or without it:
1. The people the rules protect are in it: refugees who changed their names (`NAME_CHANGE.md` rules 1 and 5).
2. Social-media profiles are probably not "public" in the IRB sense, so using them would likely be human subjects research and would undo the G3 analysis.
3. Platform terms of service forbid scraping; the only ready-made Burundi set is breach data (`names-dataset`).
4. Quality is poor: nicknames, "Mama X", pseudonyms.

**Decision (user, 28 Oct 2026), G6 closed:** the Burundi profile is built from **NESA name elements weighted by CENI 2025 frequencies** (ethnicity column dropped on read), plus the sourced Kirundi spelling differences; **Forebears aggregates as a cross-check only**.

**Risk:** the Burundi third of the benchmark may look too Rwandan. The week 6 fidelity test measures it per origin.
**Still gated:** downloading NESA and CENI waits for G3.

## 2026-10-28 (later) — UNHCR's 2022 General Policy (GDPP) read

**Source:** UNHCR, *General Policy on Personal Data Protection and Privacy*, approved 20 Dec 2022, in force 31 Dec 2022, review by 31 Dec 2027 ([Refworld](https://www.refworld.org/policy/strategy/unhcr/2022/en/124207)). PDF downloaded by hand by the user (Refworld blocks automated tools). The PDF has 16 pages; **the annexes, including Annex 1 on transition, are not in it**.

**Findings:**
- **No law-enforcement section.** The GDPP has no equivalent of the 2015 policy's §6.3 (transfer to national law-enforcement agencies and courts). Sharing with any third party falls under **para. 44**: only "based on arrangements that afford an adequate level of protection", in line with the principles and the rights of data subjects.
- **The 2015 policy stays in force.** Para. 75(a): for persons of concern, the 2015 policy "will be deemed an implementing instrument" under para. 16. So the 2015 §6.3.2 conditions (serious criminal offence, competent authority, and so on) still apply. Our references [S12] and [T11] are therefore correct, not outdated.
- **Limitations (paras 62–63):** data-subject rights may be limited for safety and security, "investigatory and disciplinary proceedings", overriding operational needs, or the overriding rights of others. Each limitation must be issued by senior management or the data controller, documented, necessary and proportionate.
- **Automated decisions (para. 41):** no automated decision with significant adverse effects, except with consent, for a contract, or when explicitly authorised. **Para. 42:** assess and mitigate the risks of automated decision-making. This matches our rule that confirmation is always a human decision (`BENCHMARK_PROTOCOL.md` §7) and the Malawi Act s. 25.
- **Objection (para. 35):** a right to object at any time on grounds relating to the person's particular situation. Cited in UNHCR's 2025 complementary-pathways guidance for fraud disclosures.
- **Sensitive data (footnote 3):** "Given the particularly vulnerable position of persons of concern to UNHCR, the nature of their personal data is generally sensitive"; data on offences and criminal proceedings is listed as sensitive.

**Consequences:**
- NameBridge's rule (no government or police users; no law-enforcement transfers) stays **stricter** than UNHCR's, which permits transfers under the 2015 §6.3 conditions. This is a deliberate difference to explain to partners that use UNHCR's standard.
- If a tracing partner works under UNHCR, its data-sharing arrangement must meet para. 44, and our DPIA must answer para. 42 (risks of automated decisions).
- `SCOPE.md` [S12] and `THREAT_MODEL.md` [T11] updated; the open item is closed in `TIMETABLE.md`.

**Not verified:** Annex 1 (the transition activities), which may say when the 2015 policy is to be replaced.

## 2026-10-28 (later) — Commercial use reopened; gate G7

**Decision (user, 28 Oct 2026):** the 19 Oct rule "NameBridge is not sold" is withdrawn. Selling or licensing later is an open option; the free offer to tracing services and FSF stays. Nothing else is decided.

**Facts checked:**
- NYU [Statement of Policy on Intellectual Property](https://www.nyu.edu/about/policies-guidelines-compliance/policies-and-guidelines/policy-intellectual-property.html) §4.7 (accessed 28 Oct 2026): "Students generally own copyright in coursework they create", except where rights are assigned for particular courses or the work falls under NYU-ownership provisions (§4.1), e.g. research projects or sponsored programs "under the auspices of NYU". Faculty supervising students "should inform Students in advance if participation may result in NYU ownership". Not yet read: §4.1 itself.
- The repo `Ethical-Tech-CoLab/Fraternity` is **public**: code already published under Apache-2.0 may be used and sold by anyone, irrevocably. Only future versions can change licence, and only if all copyright holders agree.

**Changes:** `CONCEPT-IDEA.md` final phase; `TIMETABLE.md` final-phase row and new gate **G7** (ownership, licence, deal terms).

## 2026-10-28 (later) — Rule 5 reworded: trace people who changed names, safely

**User's point (28 Oct 2026):** a person may change name to protect themselves, or after trafficking, and still want to be found by relatives, safely. Rule 5 as written ("no support … for searches for people who changed their names") weakened the main purpose of NameBridge.

**Decision (user):** rule 5 reworded. Tracing people who changed their names is **supported**; searches whose purpose is to expose or verify an identity against the person's will (campaigns, alleged perpetrators) are not. This only clarifies what case C1 already allowed. `SCOPE.md` §4 now uses the same wording; it is still under the professor's G1 review.

**Added:**
- `NAME_CHANGE.md`: "safety layers" table (9 layers, mapped to the existing controls and threats: C1–C2, C6–C9, M2, T1, T3, T4, T6, T8, T14). The public dictionary holds spelling variants only, so it reveals no name changes.
- `GATE_EXAMPLES.md`: case C5 (trafficking survivor, found by her sister with checks); a second G5 question: a **restricted name-change layer** (substitution patterns, never published or exported, used only in protected cases).
- `TIMETABLE.md` G5 row updated.

## 2026-10-28 (evening) — Professor meeting: G1, G2, G3, G7 closed; G5 partly

**Decisions (professor, reported by the user):**
- **G1:** `SCOPE.md` approved.
- **G2:** governments and law enforcement are not users.
- **G3:** option **A**: NYU IRB review is not needed (recorded in `IRB_DETERMINATION.md`, Decision).
- **G5:** alleged perpetrators, option **A** (never searched for). Restricted name-change layer: **yes, with conditions** (sourced patterns, week 7 access controls, legal check). *Corrected the same evening: first recorded as not discussed.*
- **G7:** NameBridge stays open source; no intention to sell, because the work is humanitarian; licences may be offered where useful. No owner needs to be named, because it is open source. *Corrected the same evening: first recorded as not discussed.* This replaces the afternoon note "commercial use reopened".
- **G4:** not discussed; the 26 Oct defaults stay in use.

**Consequences:** week 3 (schema and validator) may start. In week 4, the public lists (CongoNames, NESA, CENI, the UN list) may be downloaded and processed under `DATA_RULES.md` DR-1 (study, keep aggregates, delete). Agenda with answers: `MEETING_2026-10-28.md`.

## 2026-10-28 (evening) — Week 3 started: schema and validators

**Built** (`namebridge/src/namebridge/schema/`, 38 tests passing):
- `name_graph`: the public Name Knowledge Graph (§5.1A). It rejects unknown relation types, with a pointer to `NAME_CHANGE.md` rule 1, so adopted names cannot enter. It also rejects any `layer` other than public (the restricted layer is separate; G5), generated edges that are not `proposed`, reviewed edges without a reviewer or source, edges without any source, `married_or_previous_form_of` unless attached to a Rule, and ethnicity, clan or religion attributes anywhere.
- `case_graph`: the protected case graph, schema only (§5.1B). Fact metadata; lawful basis (Malawi DPA s. 8); a minor or a `possible_name_change` forces a flag and the protected route; guardian consent for minors (s. 17); only a human can confirm a match (GDPP para. 41; s. 25); relationships reported, never inferred; biometrics only as pointers; contact and location always high sensitivity.
- `ingest`: CPIMS+/Primero allowlist. Names are kept whole; unknown fields are dropped; ethnicity, sub-ethnicity and religion fields are refused by name, and their values are never copied (T13).
- `pack`: the language-pack template (§11) and validator; `data/packs/TEMPLATE.json`.

**Decision (Claude, user may change):** storage is JSON / JSON Lines, so the package needs only the standard library (no YAML dependency).
**Remaining in week 3:** Kirundi spelling rules (research).

## 2026-10-28 (evening) — Kirundi spelling rules (week 3 research)

**Sources:**
- [K1] *Kinyarwanda and Kirundi Comparative Grammar*, Dunwoody Press, 2007, ISBN 978-1-931546-32-4 (ISBN as given on the [dokumen.pub record](https://dokumen.pub/kinyarwanda-and-kirundi-comparative-grammar-9781931546324.html); [PDF extract](https://www.matana.de/kirundi_kinyarwanda.pdf), §1.1.1, Table 1). Authors are not shown in the extract; *to confirm* (believed to be Zorc & Nibagwire).
- [K2] Wikipedia, [Rwanda-Rundi](https://en.wikipedia.org/wiki/Rwanda-Rundi), "Spelling" table (same four rules; consistent with [K1]).
- [K3] Forebears, [Burundi surnames](https://forebears.io/burundi/surnames) (accessed 28 Oct 2026): *Havyarimana* is ranked 25th in Burundi.
- [K4] Omniglot snippet: a standardised Kirundi spelling since the 1940s, with "slightly different" Catholic and Protestant mission spellings. *Single source; page not fetched.*

**Findings:**
- **Four spelling differences are automatic** [K1][K2]: Kinyarwanda «cy» → Kirundi «c», «jy» → «j», «shy» → «sh», «by» → «vy». Examples: *cyane* / *cane*, *-jya* / *-ja*, *nshya* / *nsha*, *umubyeyi* / *umuvyeyi*.
- **They work one way only.** Kinyarwanda → Kirundi is deterministic. Kirundi → Kinyarwanda is not, because both languages also have plain «sh» (*ishami*, *igishanga*) [K1]. So the matcher must generate *both* options when going from Kirundi: sh → {sh, shy}, c → {c, cy}, j → {j, jy}, vy → {vy, by}.
- **The rule shows up in names:** *Habyarimana* (Rwandan spelling) and *Havyarimana* (Burundian spelling, [K3]) are the same name.
- **Other differences are sporadic** (e.g. Rundi «-anka» / Rwanda «-anga»), so they need sourced word-by-word edges, not rules [K1].
- **Tone and length marks** (circumflex, macron, caron) appear in linguistic writing [K2]. Registries and lists normally use plain letters, so search forms fold them; the original form is still kept (§5.3).

**Consequences:**
- **G6 profile:** the Kinyarwanda → Kirundi direction is deterministic, so NESA name elements can be converted to Burundian spelling before the CENI weighting.
- **Week 4 `bi-kirundi` pack:** the four rules go in as `transliteration_rules` (practice: cultural/orthographic, confidence: high, source [K1]). The graph gets a Rule node plus sourced `orthographic_variant_of` edges.
- **Open:** the Catholic vs Protestant mission spellings [K4]; to check in week 4.

## 2026-10-28 (evening) — Sound layer: names told aloud

**User's idea (28 Oct 2026):** a child who cannot read knows names only as sounds. The person who writes them down may mishear because of accent, and spells them with their own habits. The model must cover sounds, digraphs that are one sound, and the possible spellings.

**Sources:**
- [P1] *Kinyarwanda and Kirundi Comparative Grammar* (Dunwoody Press, 2007; [extract](https://www.matana.de/kirundi_kinyarwanda.pdf)), ch. 2, Tables 25–27: the consonant inventory (prenasalised stops, *cy*, *jy*, *shy*, *pf*, *ts*), and the linguists' disagreement over which consonants exist (Kirundi 19–26 consonants, also per [Wikipedia](https://en.wikipedia.org/wiki/Kirundi)).
- [P2] "Phonological Aspects of Loanword Adaptation in Kinyarwanda", *IJLRHSS* 3(3) ([PDF](http://www.ijlrhss.com/paper/volume-3-issue-3/3-HSS-598.pdf)): [r] and [l] are allophones of one phoneme. Ministry of Education spelling rules keep «l» only in proper nouns that already used it and in unintegrated loanwords (e.g. *Kamali*, *Kigali*). Note: the same name can be heard and written with r or l.
- [P3] Wikipedia, [French orthography](https://en.wikipedia.org/wiki/French_orthography): /w/ usually written «ou»; «ch» = /ʃ/; «dj» = /dʒ/; «tch» = /tʃ/. English «ch» = /tʃ/ ([Collins](https://grammar.collinsdictionary.com/us/pronunciation-guide-fr/different-sounds-of-letters)).
- [P4] UNESCO, [*The Standardization of the spelling of African names*](https://unesdoc.unesco.org/ark:/48223/pf0000059805): French and English writers spelled the same African names differently ("Ouoloffes" vs "Jolof").
- [P5] Mani, Yeh & Condon, ["Learning to Match Names Across Languages"](https://aclanthology.org/W08-1402.pdf), MITRE, Coling 2008 workshop: matching by pronunciation, using per-language grapheme-to-phoneme rules or cross-language rules.
- [P6] Apache Solr guide, [Phonetic matching](https://solr.apache.org/guide/solr/latest/indexing-guide/phonetic-matching.html): Beider-Morse applies language-specific rules; Soundex and Metaphone families are English-centred.

**Design:** `CONCEPT-IDEA.md` §5.4A. Three pack lists (sound inventory; writing conventions by writer language; listener confusions), plus `recorded_by_convention` on oral-report names. Sound is one more comparison field, never sufficient on its own.

**Code (42 tests):** the pack schema and template gain `phoneme_inventory`, `spelling_conventions` and `listener_confusions` (each entry needs a source; confidence may be `hypothesis`); an `oral_report` ObservedName must record `recorded_by_convention`.

**Gaps:**
- No source yet on how children mispronounce or simplify Kirundi or Kinyarwanda names.
- No source yet on Chichewa spelling habits (Malawian caseworkers).
- Listener confusions beyond r/l are hypotheses.
- Checking these with native speakers is planned for Jan–Mar 2027 and needs IRB review if it involves people (`IRB_DETERMINATION.md`).

## 2026-10-28 (night) — Week 3 review: diagnosis and fixes

**Why:** the user asked for a diagnosis of week 3, which had been marked ✔ too early. Two bugs and seven half-enforced rules were found and fixed (63 tests, from 42).

**Bugs fixed:**
- **B1, relatives lost:** in a Primero *case*, relatives are nested in `family_details_section` (checked in Primero's `db/dev_fixtures/cases.rb`, 28 Oct 2026); only *traces* have a flat `relation_name` (`doc/api/traces/id/get.md`). Ingestion now reads the nested list with its own allowlist.
- **B2, ethnicity inside an allowed field:** an allowed field holding a nested object is now dropped whole, and forbidden keys inside it are reported by name at any depth.

**Rules completed:**
- **R1** spelling, sound and romanisation variants must reach Jaro-Winkler ≥ 0.8 on folded forms (threshold from Grannis et al. 2004, PMID 15360771: highest linkage sensitivity at 0.8). Below that, the edge must be reviewed, attested or expert, and give a reason. Checked on real pairs: Kakolele/Kakorere 0.90, Habyarimana/Havyarimana 0.95, Ciza/Tchiza 0.89, Rwanda/Ruanda 0.90 pass; Jean/Hamisi 0.47 fails. This enforces `NAME_CHANGE.md` rule 1 even when a variant type is misused.
- **R2** a confirmation needs at least one piece of non-name evidence.
- **R3** a CPIMS+ case without `consent_for_tracing = true` is refused whole (Primero's matching only searches such cases).
- **R4** case records need `created_at` and `retain_until`.
- **R5** every entry in every pack rule list needs a source and a confidence.
- **R6** link types join only the right node types; transliteration needs two scripts.
- **R7** ingested names become ObservedName nodes that pass the case schema.
- **M1** GitHub Actions runs the tests and validators on Python 3.10 and 3.12 (3.9, the local Python, is not offered on the runner; it is tested locally) (`.github/workflows/namebridge-tests.yml`).
- **M2** `docs/SCHEMA.md`, the schema in plain language for reviewers.
- **M3** duplicate links and contradictions (variant + not equivalent) are rejected.
- **M4** name text must be Unicode NFC (W3C Character Model, "Content authors SHOULD use … NFC"); full ICU set-up stays in week 4.

**Research (Tavily):**
- **[K1] authors confirmed:** R. David Zorc and Louise Nibagwire, Dunwoody Press, 2007 ([Stanford SearchWorks](https://searchworks.stanford.edu/view/7513422); [WorldCat](https://search.worldcat.org/title/Kinyarwanda-and-Kirundi-comparative-grammar/oclc/182537195)).
- **Kirundi spelling variation, second and third sources:**
  - Mioni (1975), ["The standardization of the orthography in Rundi"](https://www.africabib.org/rec.php?RID=188045899): "in Burundi, it is more a question of orthographic habits than of an orthographic code".
  - Nassenstein, ["Kinyarwanda and Kirundi: On Colonial Divisions…"](https://journals.uhk.cz/modernafrica/article/download/184/180/361), *Modern Africa*: missionary orthographies, and the *by*/*vy* divergence.
  - So spelling habits varied, as the Omniglot snippet said. The specific Catholic vs Protestant differences are **still not documented**; Mioni's full text is the next place to look.

## 2026-10-28 (night) — Catholic vs Protestant Kirundi spelling; how written clusters sound

**Question:** the open item from the week 3 review: what are the Catholic vs Protestant spelling differences in Kirundi?

**Sources:**
- [O1] Mioni, A. (1975), "The standardization of the orthography in Rundi", *Journal of the Language Association of Eastern Africa* 3(1): 21–26 ([AfricaBib](https://www.africabib.org/rec.php?RID=188045899)); a 1968 Dar es Salaam conference paper. **Abstract only; the full text is not online.** A related book: Mioni (1970), *Problèmes de linguistique, d'orthographe et de coordination culturelle au Burundi* ([HathiTrust record](https://catalog.hathitrust.org/Record/003153779)).
- [O2] Cox, E. E. (1969), Kirundi-English dictionary, Marston Memorial Historical Center; revised edition by M. Philipps, Feb 2023 ([PDF](https://www.matana.de/kirundi.pdf)). It contains "Orthography rules … drawn up by an orthography committee of the Alliance" (the Protestant missions' alliance).
- [O3] Wikipedia (fr), [Église catholique au Burundi](https://fr.wikipedia.org/wiki/%C3%89glise_catholique_au_Burundi): the White Fathers (Catholic) introduced the Latin alphabet and spelling for Kirundi and Kinyarwanda; over 70% of Burundians were Catholic by 1930.
- [O4] Foreign Service Institute, *Kirundi Basic Course* (US government; based on Meeussen 1959, *Essai de grammaire rundi*) ([PDF](https://fsi-languages.yojik.eu/languages/FSI/Kirundi/Basic/FSI%20-%20Kirundi%20Basic%20Course%20-%20Student%20Text.pdf)), pronunciation synopsis.
- [O5] Nassenstein, *Modern Africa* (already cited, 28 Oct): missionaries chose «mw» for [mg], «rw» for [rgw], «tw» for [tkw].

**Findings:**
- **Catholic vs Protestant: the letter-by-letter differences are still not documented.** Mioni's abstract says only that "most of these habits were fixed in the first years of this century", which suggests habits, not a code [O1]. The Protestant committee's rules that we can read [O2] are about **apostrophes, elision and word division** (*n'uko* vs *nuko*; *Harih' ibitabo*). They also say "in some areas, people make the o a w before a and i, but we do not write it that way". Inference, not confirmed: the mission differences may lie more in word division and apostrophes than in letters. For names, that means joined vs split forms and apostrophes should be treated as variants (`hypothesis`). The Catholic spelling comes from the White Fathers [O3].
- **Useful for the sound layer (two consistent sources):** written clusters are pronounced quite differently from their letters. «sw» often sounds like [skw]; «mw» like [my] or [mg]; «rw» like [rgw]; «vy» may contain a [z] sound; «tw» like [tkw] [O4][O5]. A listener who does not know Kirundi spelling may write what they hear, e.g. *rgw*, *skw* or *tkw* for «rw», «sw», «tw». These pairs go into the Kirundi and Kinyarwanda `listener_confusions` in week 4, with confidence `medium` (sourced pronunciation, but not a study of how listeners write it).

**Next:** the full text of Mioni (1975) or (1970) would need library access (NYU Libraries / interlibrary loan). Not blocking; week 4 records the mission question as `disputed` / `hypothesis`.

## 2026-10-28 (night) — Literacy in the corridor: the sound layer is core

**User's point (28 Oct 2026):** it is not only children; illiteracy is high in the region, so the phonetic part is very important.

**Data** (adult literacy, ages 15+, "read and write a short, simple statement"; UNESCO UIS series via [countryeconomy](https://countryeconomy.com/demography/literacy-rate/burundi), [FRED/World Bank](https://fred.stlouisfed.org/series/SEADTLITRZSMWI) and [TheGlobalEconomy](https://www.theglobaleconomy.com/Democratic-Republic-of-the-Congo/Literacy_rate); accessed 28 Oct 2026):

| Country | Adults | Women | Men | Youth 15–24 | Notes |
| --- | --- | --- | --- | --- | --- |
| Burundi | 75.5% (2022) | 69.4% | 81.8% | 93.6% | 37% in 1990, so older adults are far less literate. *Conflict:* RegionWeek (secondary) reports 85.6% for 2021 |
| DRC | 80.5% (2022) | 71.7% | 89.6% | 88.1% | *Conflict:* another UNESCO-sourced series gives 68.5% (2023) |
| Malawi | 68.1% (2022) | 65.1% | 71.4% | 76.8% | *Conflict:* the MIP-1 plan quotes men 83%, women 68.8% |
| Rwanda | ~70–73% | 68% | 73% | — | Secondary sources only (RegionWeek; versus.com); to confirm |
| Refugees (global) | ~60% | — | — | — | Attributed to UNESCO by RefuSHE (Facebook post); **unverified, single source** |

No literacy figure for Dzaleka itself was found. The 2023 Dzaleka Education Assessment ([DOS](https://services.dzaleka.com/resources/dzaleka-education-assessment-2023)) points to microdata in UNHCR's Microdata Library; not yet checked.

**Reading:**
- About one adult in four to one in three cannot read or write in the corridor countries.
- Women and older adults, the parents and grandparents who search for children, are the least literate.
- Literacy does not settle the problem anyway: at registration a clerk or caseworker usually types the name, often in another language.

**Decisions:**
- `CONCEPT-IDEA.md` §5.4A: the sound layer covers children, adults who cannot read, and names typed by others; sound becomes a **core comparison**.
- `BENCHMARK_PROTOCOL.md`: a new source, "name written by ear", with the writer's convention. Its share is a varied parameter, higher for older adults and women. A new error type, "written by ear", and a new fairness slice, "who wrote the name".
- `TIMETABLE.md` week 7: sound comparison is a core field, reported per slice.

**Next:** check the Dzaleka 2023 education microdata for adult literacy (UNHCR Microdata Library).

## 2026-10-28 (night) — Literacy in Dzaleka itself: what the surveys hold

**Question:** is there a literacy figure for Dzaleka?

**Sources checked (metadata and reports only; no microdata downloaded):**
- **Dzaleka Education Assessment 2023** ([DOS entry](https://services.dzaleka.com/resources/dzaleka-education-assessment-2023)): a pointer to UNHCR's Microdata Library; no figures published on the page.
- **UNHCR Results Monitoring Survey (RMS) Malawi 2023** ([catalog 1119](https://microdata.unhcr.org/index.php/catalog/1119)): Dzaleka, Oct 2022–Mar 2023, 333 households, 1,323 individuals. Its individual data dictionary has school attendance and level (EDU01–EDU04) but **no literacy question**.
- **UNHCR Socio-economic assessment, Dzaleka and Luwani, 2017** ([catalog 185](https://microdata.unhcr.org/index.php/catalog/185)): 802 Dzaleka households, March 2017. Its scope lists "education/literacy" for household members, released as an "edited, anonymous dataset for public distribution" (538 household-level variables). From the [report](https://microdata.unhcr.org/index.php/catalog/185/download/410), read in extracts only (the direct download returns a login page):
  - Dzaleka household heads by origin: DRC 42%, Burundi 28%, Rwanda 26%, other 4%.
  - The report's only statement on literacy is qualitative: "Many in the host communities cannot read and write … In the refugee community … many of them have some level of education."

**Findings:**
- **No published literacy figure for Dzaleka was found.**
- Qualitatively, refugees in Dzaleka were *more* educated than the surrounding Malawian communities in 2017 [SEA 2017]. So the national figures (`RESEARCH_LOG.md`, literacy entry) may overstate illiteracy among camp adults.
- The case for a core sound layer still holds:
  - names are mostly typed by clerks and caseworkers in another language;
  - children, women and older adults are the least literate;
  - the 2017 data is old, and arrivals since then have changed the population.

**Option, not taken (needs the user's decision):** register on the UNHCR Microdata Library, accept its terms, and compute the literacy share from the 2017 anonymised file. It is de-identified data about real refugees: not names, but outside what G3 covered (public name lists only). It would need its own short check under `DATA_RULES.md` and `IRB_DETERMINATION.md` before use. **Not needed for the semester:** the benchmark already treats the "written by ear" share as a varied parameter.

## 2026-10-28 (night) — Full review: blind spots found and fixed

**Why:** the user asked for a review of everything done, looking for anything that should be complete but is not.

**Blind spots found and fixed:**
1. **The ethnicity guard was English-only.** It missed "Ethnie", the CENI column name and exactly the source chosen for G6, as well as *tribu*, *ubwoko*, *idini*, *kabila* and *dini*. Meanings checked:
   - *ubwoko* = "race, nation, tribe, kind" ([matana Kirundi dictionary](https://www.matana.de/index1.php?deep=&q=ubwoko)); Rwandan *ubwooko* = social group, clan ([Schoenbrun, Northwestern](https://history.northwestern.edu/documents/people/faculty/schoenbrun/schoenbrun-rwanda-dictionary.pdf));
   - *idini* = religion (Kinyarwanda; Muzungu, *Idini gakondo y'Abanyarwanda*);
   - Swahili *kabila* = tribe, clan and *dini* = religion ([Swahili-English dictionary](https://archive.org/download/swahilienglishdi00madauoft/swahilienglishdi00madauoft.pdf)).

   The guard now matches stems anywhere and short words as whole words (`test_guard.py`); new threat **T18**; new rule **DATA_RULES DR-1.7** (drop on read). Lingala words are not covered yet.
2. **"Who wrote the name" was designed, but not in the schema.** The benchmark slice existed, yet ObservedName had no field for it. Added `written_by` (self / other / unknown); a name written by someone else needs `recorded_by_convention`; an oral report can never be self-written; CPIMS+ names are marked `other`.
3. **`CONCEPT-IDEA.md` §8 control 2** still described a law-enforcement access role, contradicting G2; annotated.
4. **`BENCHMARK_PROTOCOL.md` §2.4** still said the Burundi source was a "gap"; updated with the G6 decision.
5. **`CONCEPT-IDEA.md` §5.3 and §11** lacked the new fields (`written_by`, `recorded_by_convention`, the three sound-layer lists); added.
6. **The threat model** had nothing for the decisions taken today: **T16** (restricted name-change layer leaks), **T17** (sound layer widens candidate lists), **T18** (multilingual ethnicity fields).
7. **The restricted-layer conditions** (G5) were not tracked as a task; week 7 now says it is not built there, and lists its three preconditions.
8. **`SCOPE.md`** named only CongoNames as a source; it now lists the decided profile sources.
9. **`NAME_CHANGE.md` rule 1** did not say how it is enforced; it now points to the validator.
10. `.DS_Store` is now in `.gitignore`.

**Known open items (not blind spots; recorded elsewhere):**
- G4: error costs, and whether "minor" means under 18 at the search or at separation. `subject_is_minor` stays a declared flag until then.
- Lingala and eastern-DRC field names in the guard.
- Mioni (1975) full text.
- Children's pronunciation and Chichewa spelling sources.
- Dzaleka literacy microdata (user's decision).

**Tests:** 91, from 63.

## 2026-11-05 — Week 4 started: the `rw-kiny` pack

**Gates checked:** no open ⛔ gate blocks week 4 (G3 and G6 closed 28 Oct). G4 (⚠) concerns weeks 6 and 8 only.

**Sources (re-read 5 Nov 2026, Tavily):**
- *Kinyarwanda and Kirundi Comparative Grammar* (2007), Tables 25–26 ([extract](https://www.matana.de/kirundi_kinyarwanda.pdf)): consonant inventory, and which linguists accept *c*, *cy*, *jy*, *pf*, *ts*, *shy*, *ng* as phonemes (Coupez 1980 and Jacob 1985 reject *cy*, *jy*, *c*, *pf*, *ts*; only Kimenyi 2001 accepts *ng*).
- Wikipedia, [Kinyarwanda](https://en.wikipedia.org/wiki/Kinyarwanda): the Cw/Cy pronunciation table (*rw* [ɾɡw], *sw* [skw], *tw* [tkw], *bw* [bɡ], *mw* [mŋ], *by* [bɟ], *ry* [ɾɟ]); the 2014 orthography reform met pushback (Niyomugabo & Uwizeyimana 2017, *Language Policy* 17(3)). Consistent with FSI and Nassenstein (28 Oct).
- Wikibooks, [Kinyarwanda/Orthography](https://en.wikibooks.org/wiki/Kinyarwanda/Orthography): length and tone not written; *l* only in loanwords; *mp* = [mh]. Secondary source.
- Wikipedia, [Rwandan names](https://en.wikipedia.org/wiki/Rwandan_names): ID card field *Amazina*; surname first, often in capitals (ALCASA cataloguing guidelines); people addressed by the given name in speech.
- Wikipedia, [Swahili language](https://en.wikipedia.org/wiki/Swahili_language): *ch* = /tʃ/, *sh* = /ʃ/, *ny* = /ɲ/, *j* = [dʒ]; no /ʒ/.
- The New Times, 29 Oct and 17 Nov 2014: the reform's existence and two-year transition. **The article bodies did not load; the letter-level changes are still undocumented.**

**Pack:** `namebridge/data/packs/rw-kiny-2026.1.json`, v0.1.0. Every entry has a source and a confidence; disputed phonemes are `disputed`; listener confusions beyond the sourced pronunciations are `hypothesis`. Gender-marked prefixes are marked `generation_only` (C12). `relationship_implications`: agreement `disputed`, disagreement `neutral`.

**Gaps:**
- The 2014 orthography order's text (ministerial order, Official Gazette, Oct 2014): no rule applied until read (`orthography-2014`, confidence `unknown`).
- Law 71/2024 arts 38–39: taken from `BENCHMARK_PROTOCOL.md` [B1]; re-read the article text before the graph release (week 5).
- How French-, English- or Swahili-speaking writers spell *cy* and *jy*: no source; not entered.
- Prenasal dropping (mb/b): no source; `hypothesis`.

**Tests:** 91 pass; the pack passes `namebridge.schema.pack` (covered by `test_every_pack_in_repo_is_valid`).

**Next:** `bi-kirundi` pack (four automatic Kinyarwanda → Kirundi rules), then the DRC pack and the loader that turns pack rules into Rule and Source nodes in the graph.

## 2026-11-05 — Decision: IPA for the sound layer, in week 7

**Question (user):** should names use the International Phonetic Alphabet?

**Decision (user, 5 Nov 2026):** yes, as the sound layer's internal comparison format, done in week 7 with the sound comparison. Until then, packs keep their current sound notation (`rw-kiny` 0.1.0 mixes spelling and IPA); week 7 converts them to strict IPA and adds a validator check.

**Limits agreed:** a spelling yields a set of possible IPA readings, not one transcription (length and tone are unwritten; names written by ear are already filtered through the writer); IPA is never shown to or typed by caseworkers; sound never decides a match alone (T17).

**Files touched:** `docs/TIMETABLE.md` (week 7).

## 2026-11-05 — Reciprocal search: both sides looking (user's proposal)

**User's idea (5 Nov 2026), reading `GATE_EXAMPLES.md` example 1:** if a girl remembers her mother as "Mama Belyse", look for a Belyse who is herself searching for a daughter like the girl. The girl's name is never shown to the mother; the mother must supply it. If it is right, the case is solved; if not, search more widely.

**Sources:**
- [V1] Alliance CPHA, *Child Protection Minimum Standards*, Standard 13 (UASC), draft 2 for consultation, §13.9 ([PDF](https://alliancecpha.org/sites/default/files/news/attachments/st-13-uasc_draft-2-for-consultation.pdf)): verification "is usually done by matching information from both parties without bringing them into contact, and asking verifying questions"; it also confirms both sides want reunification and that "the child is not handed over to the wrong person". *Draft text, read from a search extract; final wording not checked.*
- [V2] Better Care Network, [Verification and Family Reunification](https://bettercarenetwork.org/library/childrens-care-in-emergencies/verification-and-family-reunification): "adults may identify the wrong child"; a claimed relationship "should be verified before reunification".
- Primero/CPIMS+ already matches caregivers' tracing requests against registered children (26 Oct entry).

**Assessment:** the idea is sound and matches the standard [V1]. Three changes, agreed in discussion:
1. A reciprocal match is a **strong candidate, not a closed case**: knowing a child's name is not proof (traffickers can be relatives, IFRC); verification and a best-interests check still follow.
2. The **one-sided search runs at the same time**, not after: many sought people never file a request.
3. **Standing searches**: a later request is matched against earlier ones.
Added: no independence credit when the same clerk wrote both requests (shared spelling habits).

**Placed in:** `CONCEPT-IDEA.md` §5.5A (design); `BENCHMARK_PROTOCOL.md` §2.5 (reciprocal pairs, varied share *r*); `TIMETABLE.md` weeks 6 and 7; G4 row (candidate answer to question 2, for the professor). Not in `GATE_EXAMPLES.md`, by the user's choice: that page only illustrates error costs.

**Gap:** no source on how often both sides of a separated family file requests; *r* is varied.

## 2026-11-05 — Week 4: the `bi-kirundi` pack

**Sources read today (Tavily):**
- [B4] Burundi, *Code des personnes et de la famille* (1993), Titre II "Du nom", arts 11–14 ([PDF](http://jafbase.fr/docAfrique/Burundi/Burundi-Code-civil.pdf)), **primary text read**: the name is obligatory and given names form part of it (art. 11); the legal name is the one on the birth record or the one used constantly and publicly in childhood, at least to age 16 (art. 12); "le nom est donné à l'enfant par la personne qui déclare la naissance; le choix du nom est libre" (art. 13); the registrar may object only if the name could harm the child (art. 14). **The law sets no inheritance of the father's name.**
- [B5] University of Burundi repository, onomastics paper, §11.1.3, citing Bigangara (1982: 119): no family names before Christianisation except for kings; "missionaries … imposed the hereditary patronymic system wherein children necessarily bear their fathers' names".

**Conflict, kept side by side:** [B5] describes an imposed patronymic practice; Duchaj & Ntihirageza (2009) describe a Kirundi name chosen first, which later works as the surname; the code leaves the choice free. The pack records inheritance as `disputed`, and the benchmark keeps *p* varied. Art. 12 matters for tracing: a name used throughout childhood can be the legal name even if it differs from the birth record.

**Pack:** `namebridge/data/packs/bi-kirundi-2026.1.json`, v0.1.0: the four Kinyarwanda → Kirundi rules (high) and the ambiguous reverse (generate both options); sporadic differences left to graph edges; mission spellings as word-division/apostrophe variants (`hypothesis`); cluster pronunciations including *vy* ~ [z] (medium); CENI order (surname in capitals); Swahili names adopted in Tanzania routed as name changes, not variants. `relationship_implications`: agreement `context-dependent`, disagreement `disputed`.

**Gaps:** a Kirundi-specific source for r/l (the current one is about Kinyarwanda; the phonology is shared); Mioni (1975) full text; spelling of *c*/*j* by French writers in Burundian records (no source).

## 2026-11-05 — Kirundi r/l outside linguistics; Chichewa clerks; colonial place names

**Question (user):** find Kirundi-specific evidence for r/l, looking in safe sources that are not about linguistics (literature, etc.).

**Sources and findings:**
- [R1] **Cox, *Kirundi-English dictionary*** (1969; rev. M. Philipps, Feb 2023; [PDF](https://www.matana.de/kirundi.pdf)), English-Kirundi part, read 5 Nov: **"school: ishūri, ishūli, ishure, ishule"** (four spellings of one word, r/l and i/e) and **"pencil: ikaramu (Sw.)"** (Swahili *kalamu*, l → r). Also *ivatiri* "car" (French *voiture*). **Kirundi-specific evidence of r/l variation in writing**; the `bi-kirundi` r/l rule moves to `high`.
- [R2] **Kirundi New Testament** (book list via a dokumen.pub record; snippet only, page did not load): *Matayo, Mariko, Luka, Yohana*; *Yerusalemu*. l kept in some foreign names, r in others (*Mariko*). Single source, snippet; consistent with the Kinyarwanda rule (l only in names that already had it).
- [R3] **Chichewa, the language of Malawian clerks:** r and l are one sound; the official spelling (1973) writes **r after i or e, l elsewhere** ([Wikipedia, Chewa language](https://en.wikipedia.org/wiki/Chewa_language); Lyons & Mchombo, *Chichewa Grammar*: "R usually follows the vowels E and I … L follows the vowels A, O, U"; [Wiktionary guidelines](https://en.wiktionary.org/wiki/Wiktionary:Chichewa_entry_guidelines)). Three consistent sources. **Consequence:** a Malawian clerk writing a refugee's name may apply the rule (*Nkurunziza* → *Nkulunziza*, *Rukundo* → *Lukundo*). The rule is sourced; that clerks apply it to foreign names is a hypothesis. Partly closes the Chichewa gap of 28 Oct.
- [R4] **Colonial place names** ([Statoids, Burundi](https://statoids.com/ubi.html); Wikipedia, Gitega, Bujumbura): Kitega → Gitega, Usumbura → Bujumbura (1 Jul 1962), Hinga / Muhinga → Muyinga, Karusi → Karuzi. Older people and old records may use the colonial forms. For the cross-pack place data.
- **Not reachable:** Niyonkuru (1985), "Loan-Words in Kirundi", *African Study Monographs* 7: 81–87 (Kyoto repository PDF failed); Nimbona & Simon (2022), "La prononciation du français au Burundi", *Journal of Language Contact* 15(3–4) (abstract only: 12 speakers, eight features differing from reference French; whether r/l is one of them is unknown). Both need library access.

**Files touched:** both packs to v0.2.0 (Chichewa writer convention `ny` in both; Kirundi r/l to `high`; colonial place spellings as a failure mode; new benchmark cases).

## 2026-11-05 — Week 4: graph loader

**Code:** `namebridge.packs` turns each pack into a Language node per language and a Rule node per rule entry (structures, order, transliteration, sound layer), each with the entry's source, confidence and pack version. Re-running replaces a pack's earlier nodes; an invalid pack writes nothing; the whole graph is validated before writing.

**Design choice:** the loader makes **no name-to-name edges**. Applying a rule (e.g. by → vy) to generate variants would create `generated` edges in bulk; variant edges come only from attested sources (naming profiles, cross-pack given names), per DATA_RULES DR-1.5. Source nodes wait for the source register (week 5); until then each Rule node carries its source text.

**Result:** `rw-kiny` and `bi-kirundi` load as 97 nodes; `data/graph` validates. **Tests:** 96 (5 new), from 91.

## 2026-11-05 — Week 4: the DRC pack (`cd-swc-ln`)

**Sources (Tavily, 5 Nov 2026):**
- [C1] DRC, *Code de la famille* (consolidated 2017), arts 56–64 ([PDF](https://www.leganet.be/Legislation/Code%20de%20la%20famille/CDF.2017.pdf)), **primary text read**: prénom, nom and postnom are the elements of the name, and their declared order and spelling are immutable (56); relatives sharing a nom must add different elements (57); names drawn from Congolese cultural heritage (58); parents choose (59); a parent passing on a name adds a different element (61); a married woman keeps her name and may add her husband's (62); adoption (63); changes only by court (64). Confirms the 26 Oct reading.
- [C2] Immigration and Refugee Board of Canada, RIR doc 449451, quoting **Ndaywel è Nziem (1998)**, *Politique Africaine*, and [C3] **Pauwels & Pintens (1983)**, "La législation zaïroise relative au nom" ([PDF](https://www.droitcongolais.info/files/Hum.Sc.-NS-_T.XLVII,2_PAUWELS-J.-M.et-PINTENS-W._La-legislation-zairoise-relative-au-nom.-Droit-et-authenticite-africaine_1983.pdf)): **authenticité**. Christian given names banned from 1971–72 (nationality law of 5 Jan 1972; "affaire des prénoms"); from 24 Apr 1990 allowed in daily life but **not in registers or official documents**; registrable again from 1997. Ndaywel: "l'identité « écrite » a continué à ignorer les prénoms", while speech used them. **Consequence:** adults registered 1972–1997 may have nom + postnom only on documents and a Christian prénom in speech. New failure mode and benchmark case.
- [C4] Wikipedia, [Lingala](https://en.wikipedia.org/wiki/Lingala), and [APiCS survey 60](https://apics-online.info/surveys/60): no uniform spelling; the 1976 standard writes ɛ/ɔ, everyday writing uses e/o; y as i/y/none, w as w/o/u/none, o as o/u, initial prenasal written or not; French-influenced *ou*, *ss*.
- [C5] Wikipedia, [Congo Swahili](https://en.wikipedia.org/wiki/Congo_Swahili); Bose (2016), Kivu Swahili: regional varieties differ mainly in grammar; spelling differences in names not documented.
- CongoNames article (MDPI) did not load; repository abstract read ("dual linguistic origin: Bantu and Christian/French-origin components"). Order of elements in the exam lists to be read when building the profiles.

**Pack:** `namebridge/data/packs/cd-swc-ln-2026.1.json` v0.1.0 (languages swc, ln, fr). UN 1533 aliases are cited for patterns (r/l, nasal insertion) but **no sanctioned person's name is copied** into the pack (`data/README.md`: no data about real people). No ethnic or group marker; eastern DRC names are never read as group markers.

**Graph:** three packs load as 133 nodes; valid. **Tests:** 96 pass.

**Gaps:** CongoNames full article (token order in exam lists); Kivu Swahili spelling habits in names; Kinshasa vs eastern naming differences; DRC 2015 province names (cross-pack places).

## 2026-11-05 — Name changes in court records: gate G8 and its blind spots

**User's questions (5 Nov 2026):** are court name changes public, and can they be used? Clarified: not to track people, but as a check during one search ("Fulano da Silva" found in a court record as now "Siclano Souza").

**Findings:**
- **DRC:** *Code de la famille* art. 66 (read 5 Nov): court decisions changing a name are written in the margin of the birth (and marriage) certificate and sent by the clerk **for publication in the *Journal officiel***. Whether publication happens in practice, and whether the issues are online, is not checked.
- **Rwanda:** name changes follow a ministerial order (a new one published 1 Jun 2026, replacing the 2025 order; The New Times, via Ground News). Whether individual changes are published by name: not confirmed.
- **Malawi:** deed poll; publication requirement not found. **Burundi:** art. 17 of the Code not read.

**Agreed in discussion:**
- **A check during one search** fits rule 5 but must be **manual, by a caseworker on the protected route**. An automatic check would either send every searched name to an outside site (the search itself leaks) or need a local copy of all notices (bulk tracking). Findings go only into the protected case record; the person found decides on contact. Not written into `NAME_CHANGE.md`, by the user's choice.
- **Aggregate patterns from notices:** opened as gate **G8** (professor), because the notices are personal data outside G3. Default: not used.

**Blind spots of court and gazette notices as a pattern source:**
1. **Only formal changes appear.** The changes that matter most here, Swahili names taken in Tanzania, Malawian names, names taken to escape someone, are mostly informal (Daley 2018; `NAME_CHANGE.md`).
2. **The people most at risk are missing.** Someone hiding from traffickers or persecutors will not publish a new name in a gazette. The source under-represents exactly the protected cases.
3. **Different reasons.** Citizens change names at home for marriage, embarrassing names, religion or a reversal of authenticité names; refugees change names for safety and invisibility. Patterns from one need not hold for the other.
4. **Uneven coverage:** the DRC publishes by law, Rwanda perhaps, Malawi, Burundi and Tanzania unknown.
5. **Sensitive reasons:** religious conversion is a reason for change and is sensitive data (G5 condition 3: legal check).
6. **Patterns are not predictions:** over-trusting them would multiply false "possible name change" candidates (T17).

**Mitigation:** the pattern set combines several sources with different blind spots: published studies of exile name change (Daley 2018; Duchaj & Ntihirageza 2009; further literature to search), the notices if G8 allows, and native-speaker and caseworker input in Jan–Mar 2027 (needs IRB review). The benchmark keeps the share of name changes a varied parameter, so results are reported across the range, not at one guess.

## 2026-11-05 — Week 4: Christian names across languages

**Method:** a Bible translation fixes the form of each biblical name in its language, so book names and apostle lists are attested sources for Jean / John / Yohana-type links.

**Sources (Tavily, 5 Nov 2026):** Biblafrique Lingala pages (book names with French equivalents, two versions); Lingala Wikipedia "Biblíya"; Wikipedia "Biblical canon" (English); *Biblia Takatifu*, Open.Bible edition (Swahili, Mathayo 10:2–4); Shepherds Global Classroom Swahili NT survey; BibleProject Kinyarwanda; *Bibiliya Yera* (Kinyarwanda PDF); Kirundi NT (dokumen.pub snippet only, single source).

**Findings:** 8 names: John (Jean, John, Yohana [sw, rw, rn], Yoane / Yowane [ln]); Matthew (Matthieu, Matthew, Mathayo, Matayo [rw, rn, ln], Matai); Mark (Marc, Mark, Marko [sw, ln], Mariko [rw, rn], Malako); Luke (Luc, Luke, Luka); Peter (Pierre, Peter, Petro, Petero, Petelo); James (Jacques, Yakobo); Paul (Paul, Paulo, Pawulo); Jude (Jude, Yuda). The forms follow each language's sound rules already in the packs: Lingala l for r (Malako, Petelo), Kinyarwanda/Kirundi epenthetic vowels (Mariko, Petero, Pawulo).

**Data and code:** `data/crosspack/given-names-2026.1.json`; `namebridge.crosspack` turns it into 8 NameConcept and 30 NameForm nodes, with 30 `historical_cognate_of` edges, all `proposed`, confidence 0.6, each citing its sources. A form shared by several languages is one node (Yohana: sw, rw, rn). The graph loader now also writes edges; packs and cross-pack data reload independently. **Tests:** 102 (6 new).

**Limits:** a Bible form shows the name exists in the language, not that a person baptised Jean is recorded as Yohana; the edges stay low-weight and proposed until reviewed. **Gaps:** Chichewa forms (no safe source found; a LinkedIn profile is not one); English James and Jude, French Paul (not in the pages read); common non-biblical given names (Emmanuel, Claude, Eric); Kirundi forms beyond the four gospels.

## 2026-11-05 — Chichewa gap: Bible forms and clerks' spelling habits

**Question (user):** close the Chichewa gap using dictionaries, phonetics, literature, language schools, talk transcripts.

**Sources (Tavily, 5 Nov 2026):**
- *Buku Lopatulika*, Bible Society of Malawi (1922; revised 1966, 2014, 2018), book lists on [bible.com](https://www.bible.com/versions/1068-blp-2018-buku-lopatulika) and [bibliatodo](https://www.bibliatodo.com/ny/baibulo/baibulo/buku-lopatulika): **Mateyu, Marko, Luka, Yohane, Yakobo, Petro, Yuda**.
- Chichewa Wikipedia, [Paulo Mtumwi](https://ny.wikipedia.org/wiki/Paulo_Mtumwi): **Paulo**.
- Harvestime Chichewa Bible-study course ([PDF](http://harvestime.org/translations/chichewa/creative%20bible%20study%20fina%20copy.pdf)): the four gospels, **Yohane Mbatizi** (John the Baptist, cf. Jean-Baptiste), Paulo.
- **Peace Corps Malawi**, *An Introduction to the Chichewa Language* (US government language course; [PDF](https://files.peacecorps.gov/multimedia/audio/languagelessons/malawi/MW_Chichewa_Language_Lessons.pdf)): "The letter C always carries an H"; no Q or X; ng' as a separate sound.
- **UK Government, *Malawi Toponymic Factfile*** (2025; [PDF](https://assets.publishing.service.gov.uk/media/68aee2f02f1856648215588f/Malawi_Toponymic_Factfile.pdf)): Chichewa spelling standardised in 1973 (New Chichewa Orthography Rules); one accented letter, ŵ (also Chitumbuka). Also lists Malawi's 28 districts (for the place data).

**Not usable:** talk or audio sources. The research tools read text only, so audio cannot be analysed; transcripts carry no pronunciation. LinkedIn profiles of people with these names were rejected (real people, not sources).

**Changes:** the Christian-names dataset (v0.2.0) gains the Chichewa forms; only Yohane and Mateyu are new written forms, the rest join existing nodes (Marko, Luka, Petro, Yakobo, Paulo, Yuda now also *ny*). All three packs gain two Chichewa conventions: /tʃ/ written *ch* by a Chichewa writer (a Kirundi *c*-name may arrive as *ch*), and ŵ folded to w in search forms. Graph: 179 nodes, 32 edges, valid. **Tests:** 102 pass.

**Still open on Chichewa:** a Chichewa dictionary of personal names (Scott & Hetherwick 1929 is a candidate, not read); how Malawian registration clerks actually write foreign names (a field question for Jan–Mar 2027).

## 2026-11-05 — Mary, Joseph, Emmanuel; names from other religions' texts (held)

**Sources (Tavily, 5 Nov 2026), read at the verse:** Louis Segond 1910 (public domain), Matthieu 1:18–25 and Luc 1:27: *Marie, Joseph, Emmanuel*; KJV Luke 1:27: *Mary, Joseph*; NIV Matthew 1:23: *Immanuel*; Swahili TKU, Mathayo 1:18–25: *Mariamu, Yusufu, Emanueli*; Swahili SRUV, Mathayo 1:23 (search snippet only): *Imanueli*; *Bibiliya Yera*, Matayo 1:18–23, Luka 1:27: *Mariya, Yosefu, Imanweli*; *Buku Lopatulika*, Luka 1:27: *Maria, Yosefe*. Not found: Kirundi and Lingala forms, Chichewa Emmanuel.

**Data:** Christian-names dataset v0.3.0: 11 names, 46 proposed cognate edges. Note the two Swahili spellings of Emmanuel in two translations (Emanueli, Imanueli), itself evidence of spelling variation.

**User's suggestion (5 Nov 2026):** look beyond the Bible, in other religions' books. **Assessment, not yet acted on:**
- Useful in principle: the Qur'an and its translations fix forms such as Yusuf, Maryam, Ibrahim, Yahya, Isa, which are cognates of Joseph, Mary, Abraham, John and Jesus. Swahili Christian forms already come partly from Arabic (*Yusufu*), so some links exist anyway.
- **Risk:** forms found only in another religion's texts (*Yahya* for John, *Isa* for Jesus) look nothing like the Christian forms; their main use in matching would be to link a person across a **change of religion and name**. That is the name-change case: rule 1 (an adopted name is not a variant, no public edge) and the restricted layer, which G5 allows only after a legal check of religion as sensitive data (condition 3). Labelling a form by its religious source would also encode religion, which the guard forbids.
- **Proposal:** forms that are the ordinary rendering in a corridor language (e.g. Swahili *Yusufu*, *Ibrahimu*) may enter the public graph from neutral sources (dictionaries, Bibles, civil lists), tagged by language only. Forms attested only in another religion's texts wait for G5 condition 3 and the restricted layer.

## 2026-11-05 — Week 4: place names that changed

**Why:** places are one of the main kinds of evidence (§5.6), and records, children and older people use old and new names side by side. The decision (user, 5 Nov): put place changes in the graph.

**Schema:** three relations, Region to Region only, old to new: `renamed_to`, `merged_into` (with `partial` when only part of the old unit went there) and `split_into`. They are not name variants and do not count as name equivalence. A Region node needs a name and an ISO 3166 country. `SCHEMA.md` updated.

**Sources (Tavily, 5 Nov 2026):**
- **Burundi 2025** (law of March 2023; 18 provinces → 5): Wikipedia, *Provinces of Burundi* (table of correspondence with former provinces); Breaking Burundi and Burundi Times on the 2025 governors; CIA World Factbook 2024/2025. Muramvya, Rumonge and Gitega (zone of Mahwa) were split between new provinces (`partial`). *Small conflict:* Breaking Burundi puts all of Muramvya in Gitega; Wikipedia splits it between Bujumbura, Butanyerera and Gitega. Recorded as partial to all three.
- **Burundi 1962:** Usumbura → Bujumbura (1 Jul 1962), Kitega → Gitega, Muhinga → Muyinga (Statoids; Wikipedia).
- **Rwanda 2006** (12 provinces → 5): Nations Online (which former province went where; Kigali-Rural split three ways); Statoids. Town renames confirmed only for Butare → Huye, Gisenyi → Rubavu, Kibuye → Karongi, Cyangugu → Rusizi (Wikivoyage: "expect people to use either name"). **Not confirmed, left out:** Ruhengeri → Musanze, Gitarama → Muhanga, Byumba → Gicumbi, Kibungo → Ngoma, Umutara → Nyagatare.
- **DRC:** 1966 city renames (Léopoldville → Kinshasa, Stanleyville → Kisangani, Élisabethville → Lubumbashi, Costermansville → Bukavu, and four more; Statoids); Katanga → Shaba (1972) → Katanga (1997) (WorldStatesmen); Bas-Zaïre → Bas-Congo → Kongo Central, Haut-Zaïre → Orientale (Wikipedia); the 2015 *découpage*, laws 015/004 and 015/006, six provinces split into 21 (Wikipedia table; Statoids; Crisis Group; Rulers.org).

**Data and code:** `data/places/places-2026.1.json` (100 units, 76 changes, each sourced); `namebridge.places`. Graph: 296 nodes, 122 edges, valid. **Tests:** 108 (6 new).

**Gaps:** the unconfirmed Rwandan town renames; the Kinyarwanda names of the new provinces (records in Kinyarwanda use them); communes and districts (Burundi 119 → 42 communes); HDX boundary files for coordinates (not needed for name matching yet).

## 2026-11-05 — Rwanda place gaps: towns were not renamed, districts were

**Question (user):** close the Rwanda gaps, and explain the difficulty. The difficulty: the renames are widely known, but no page read so far stated them, and the project adds a link only when a read source states it.

**Findings (Tavily, 5 Nov 2026):**
- **Two of the five expected renames were wrong.** Byumba was not renamed: it is "a city and sector … and the capital of Gicumbi District". Kibungo likewise is "the capital of Ngoma District". In 2006 the *towns* mostly kept their names; the *districts* around them got new ones.
- **Ruhengeri:** "today known as Musanze … the capital of Musanze District"; "some sources now refer to the city itself as Musanze". **Butare:** "also known as Huye and formerly known as Astrida" (renamed 1962); capital of Huye District. **Gitarama:** "Muhanga district, then known as Gitarama"; infobox "Muhanga City / Gitarama". **Gisenyi:** still Gisenyi, "historically rendered as Kisenyi", in Rubavu District. **Cyangugu:** still Cyangugu, "formerly Shangugu", capital of Rusizi District. **Kibuye:** a city in Karongi District. (Wikipedia, each town's article.)
- **Umutara** was a province (capital Nyagatare), already in the data as merged into the Eastern Province.
- **Organic Law 29/2005**, art. 4 (English text read): four provinces and the City of Kigali, with head offices.
- **Kinyarwanda names**, from each province's official site: *Intara y'Amajyaruguru* (Northern; "brought together the former Ruhengeri, Byumba and the northern part of the former **Kigali Ngali**", the Kinyarwanda name of Kigali-Rural), *Intara y'Amajyepfo* (Southern; former prefectures Gitarama, Butare, Gikongoro), *Intara y'Iburasirazuba* (Eastern), *Intara y'Iburengerazuba* (Western), *Umujyi wa Kigali*.

**Correction:** the four town renames taken from Wikivoyage on 5 Nov ("Gisenyi → Rubavu" etc.) were imprecise and are removed. Lesson recorded: a travel guide's "X (Y)" does not say whether Y is a new name or the surrounding district.

**Schema and data:** a fourth place relation, `located_in` (containment, not a change); places carry `other_names` with sources. Places dataset v0.2.0: 110 units, 90 links. Graph: 306 nodes, 136 edges, valid. **Tests:** 111 (3 new), incl. one showing that Byumba the town and Byumba the former province share a name.

**Still open:** French names of the provinces (*Province du Nord* …) from the French text of Law 29/2005; Burundi and DRC communes.

## 2026-11-05 — Place gaps: French names (Rwanda), Burundi communes, DRC territories

**Rwanda, French and Kinyarwanda names.** Organic Law n°04/2010/OL modifying Law 29/2005 (Rwanda Law Reform Commission; trilingual, text PDF) lists the provinces in three columns: *Intara y'Amajyaruguru* / Northern Province / *Province du Nord*; *Amajyepfo* / Southern / *du Sud*; *Iburasirazuba* / Eastern / *de l'Est*; *Intara y'**U**burengerazuba* / Western / *de l'Ouest*; *Umujyi wa Kigali* / City of Kigali / *Ville de Kigali*. **Official spelling variant:** the law writes *Uburengerazuba*, the Western Province's website *Iburengerazuba*; both recorded. Other names now carry `also_in` when a second source confirms them.

**Burundi communes.** Primary source: *Loi organique n°1/05 du 16 mars 2023* (78-page scanned PDF on CENI's site). No text layer and no OCR installed, so pages 1–6 were read as images. Art. 3: 5 provinces, 42 communes, 451 zones, 3,044 collines/quartiers; art. 4: provinces and chefs-lieux (Cankuzo, Bujumbura, Makamba, Ngozi, Gitega); **art. 5: the 42 communes by province**, now in the graph as `located_in` their province. Observations:
- The law does **not** map the 119 old communes to the 42 new ones. Several old commune names reappear as **zones** (Giteranyi, Gisanze, Gashoho, old communes of Muyinga, are zones of the new commune Butihinda), the same pattern as Rwanda's towns (name kept, level changed). Not recorded as links: a zone with an old commune's name need not cover the same territory.
- The law writes **Karusi**; the province was **Karuzi**. Recorded as another name.
- **Cross-border homonyms:** Burundi has communes *Muhanga*, *Nyanza* and *Gisagara*, which are also Rwandan districts. Place identity must always include the country (it does: `BI:` / `RW:` keys). Worth a failure mode in the matcher.
- Tavily was rate-limited (HTTP 429) and the local Tavily key is still invalid (401); the PDF was downloaded directly from CENI into the scratchpad.

**DRC territories.** UNGEGN 2021 (Ministry of the Interior data, 2017): 26 provinces, 33 villes, 145 territoires, 137 communes; the national programme is still "PDL 145 territoires" in 2026. Indicates the territories persisted through the 2015 reform. Adding them is coverage (`located_in`), not a name change; deferred. Most useful first: the territories of Nord- and Sud-Kivu, where most DRC refugees in Dzaleka come from (needs a sourced list).

**Data:** places v0.4.0; graph 348 nodes, 178 edges, valid. **Tests:** 111 pass.

## 2026-11-05 — Burundi old → new commune table, built by the project

**User's proposal (5 Nov 2026):** build the conversion table ourselves, since the 2023 law lists only the new units. **User's correction, same day:** Wikipedia is not a good source (now a standing rule: wikis only as pointers to primary sources).

**Sources:**
- **New division:** HDX `cod-ab-bdi` v02, Bureau de Centralisation de Géomatique (BCG), valid from 2026, CC BY-IGO (downloaded by the user; HDX blocks scripted downloads with HTTP 202). 5 provinces, 42 communes, 462 zones, 3,067 collines with areas and coordinates. **Its 42 communes match art. 5 of the 2023 law exactly**, province by province: two independent official sources agree.
- **Old division:** geoBoundaries gbOpen BDI ADM1/ADM2 (2007 boundaries; 18 provinces, 119 communes; NYU Spatial Data Repository, Stanford, Map Maker; public domain). The OCHA/IGEBU 2016 "SHP Admin3 Collines" file on HDX turned out to hold **one record only** (a stub); Wikipedia's colline list covers 30 of 119 communes and is not a source anyway.
- **Full forms of names truncated at 10 characters in geoBoundaries:** Bukinanyana, Bwambarangwe, Nyabitsinda, Kanyosha (2026 official data); Mugongo-Manga, Mpinga-Kayove (Council of Ministers communiqué, 15 Jun 2022). *Nyanrusang* left as in the source, flagged (probably Nyanrusange, unconfirmed).

**Method** (`namebridge/scripts/burundi_crosswalk.py`, reproducible, no external libraries): each new colline's point is located inside the old commune polygons; the collines' areas are summed per (old, new) pair. No name matching, so the duplicate colline names the government itself flagged (communiqué, 2022) do not matter. 43 of 3,067 collines fell outside all old polygons (boundary mismatch at edges and lakeshore) and are not counted.

**Validation against independent sources:** at province level the result reproduces the published correspondence exactly: Gitega 97% → Gitega and 3% → Burunga (the zone of Mahwa), Muramvya split Gitega 82% / Butanyerera 13% / Bujumbura 6%, Rumonge Burunga 60% / Bujumbura 40%, all other provinces 100% to the expected new one.

**Result:** 104 of 119 old communes went ≥ 95% into one new commune; 116 ≥ 60%. Links with share ≥ 5% are kept (134), `partial` below 95%, all `generated` and `proposed` with the share recorded. Findings useful for matching:
- **Isale → Isare** (and partly Ntahangwa): an r/l alternation in an official commune name.
- **Two old communes named Butaganzwa** (Kayanza → Matongo; Ruyigi → Butaganzwa): an old place name alone can be ambiguous within one country.
- **Mwumba** (a commune name in the 2022 draft) was an old commune that went wholly into Ngozi.

**Licences:** CC BY-IGO (BCG) and public domain (geoBoundaries); the derived table is published under CC BY 4.0 with attribution to both.

**Data and code:** places v0.5.0, 271 units, 343 links; graph 467 nodes, 389 edges, valid. Loader accepts derived links (basis, confidence, share). **Tests:** 113 (2 new).

**Next (user's correction):** replace the Wikipedia-only sources in the packs, the Christian names and the places data with primary sources.

## 2026-11-05 — "Nyanrusang": the official name is Nyarusange

**Question (user):** find the truncated commune name in reports of international organisations, given Burundi's wars.

**Findings (Tavily, then the primary PDF):**
- **UN and agency reports write *Nyarusange*:** OCHA Burundi Weekly Information Update, 9–22 Apr 2001 ("Displaced populations from Nyarusange commune / Gitega province"); USAID Field Report, Dec 2005 ("Nyarusange communes in Gitega"); FAO livestock case study, May 2008 (Gitega commune borders "Makebuko, Nyarusange and Itaba communes").
- **The official Burundian source agrees:** CENI, *Rapport général sur le processus électoral de 2010*, registration table by commune: GITEGA … MUTAHO, **NYARUSANGE**, RYANSORO. Downloaded from CENI and read locally; only commune names were used (the report also lists candidates; nothing about people was kept).
- ***Nyanrusange*** appears only in geoBoundaries (truncated "Nyanrusang") and in Wikipedia and its copies: an **extra n before r**. Kept as another name, and added to the `bi-kirundi` pack as an attested listener confusion (/nr/ ~ /r/, medium).
- **A homonym:** OCHA (Jul 2005) also mentions "Nyarusange" as a *sector* of Musigati commune (Bubanza). Same name, different place, a different level.
- **Other official variants found in the same CENI table:** *MUGONGOMANGA* written as one word (the 2022 communiqué writes *Mugongo-Manga*); *ISALE* (2010) vs *Isare* (2023 law), an r/l alternation between two official sources; *BUKINANYANA* and *KANYOSHA* confirmed. The `bi-kirundi` r/l rule now cites these official sources.
- **New gap:** in 2010 Bujumbura Mairie had **13 urban communes** (Buterere, Buyenzi, Bwiza, Cibitoke, Gihosha, Kamenge, Kanyosha, Kinama, Kinindo, Musaga, Ngagara, Nyakabiga, Rohero), later merged into Muha, Mukaza and Ntahangwa. People from the capital will use these names; not yet in the data.
- The OCHA war-period reports (2001–2004) also confirm several other old communes (Nyabitsinda, Kabezi, Nyabiraba, Mutimbuzi, Mubimbi, Mutambu, Buyengero) and write "Nyanza Lac" without the hyphen.

**Data:** places v0.6.0 (Nyarusange, with sources); `bi-kirundi` v0.4.0. **Tests:** 113 pass.

## 2026-11-05 — Place resolver: old names find new ones, and the reverse

**User's requirement (5 Nov 2026):** depending on the person's answer, the model must recognise that a new name can refer to an old one, and the reverse.

**Bujumbura's 13 urban communes of 2010** (CENI 2010 list: Buterere, Buyenzi, Bwiza, Cibitoke, Gihosha, Kamenge, Kanyosha, Kinama, Kinindo, Musaga, Ngagara, Nyakabiga, Rohero): in the official 2026 boundaries (BCG v02), twelve are **zones** of Ntahangwa, Mukaza or Mugere, and **Rohero is a quarter** ("Quartier Rohero", zone and commune Mukaza): a commune dropped two levels. New relation **`continues_as`** (same name at another level; `generated`, confidence 0.7, territory not checked). **Ambiguities found:** *Cibitoke* is an old province, a 2025 commune, a zone of that commune and a zone of Bujumbura city; *Gihosha* is a zone in Bujumbura and in Kirundo.

**Code:** `namebridge.resolve_place`. A name (folded: case, accents, hyphens, spaces and prefixes such as *Quartier*, *Province du*, *Intara y'*, *Umujyi wa* ignored) is matched against every place's name and other names; the graph is then followed **later** (old → new), **earlier** (new → old) and **within** (the larger units it lies in). Each candidate has a score (product of step weights: the area share where recorded, 0.5 for a partial link without one, 1 otherwise), a `derived` flag when a step came from the project's own crosswalk, and the path that explains it. Rules that keep results meaningful: no reversing direction in time (Kayanza → Butanyerera must not continue to Kirundo); no going up after going back in time (Kayanza → old Busiga → Ngozi province is valid step by step but noise); on equal scores, a change over time is preferred to containment. A name that means several places returns all of them; choosing is the caller's job, with the rest of the evidence.

**Error found by the resolver:** the 42 new communes had lost their `located_in` province links when the crosswalk was added (an over-broad filter). Restored, with a guard test.

**Examples:** *Kamenge* → zone of Ntahangwa → Bujumbura (2025), and the old Bujumbura Mairie; *Butanyerera* → earlier Kayanza, Kirundo, Ngozi (and part of Muramvya); *Nyanrusange* → Nyarusange → later Gishubi (derived); *Intara y'Amajyaruguru* and *Province du Nord* → Northern Province; *Élisabethville* → Lubumbashi.

**Tests:** 124 (11 new). **Data:** places v0.7.0.

## 2026-11-05 — Bug audit of the place data (user: no progress until bugs and gaps are closed)

**Rule from the user (5 Nov 2026):** nothing advances while known bugs or gaps are open.

**The bug** (42 commune → province links lost to an over-broad filter) was already fixed with a guard test. To catch the same *class* of error, the place data was audited and the checks made permanent (`tests/test_places_integrity.py`): no orphan units; no duplicate links; every old unit has a successor; every current commune, zone, quarter, district and town is placed in a larger unit; the crosswalk shares of each old commune add up to ≥ 90 %; every source is both defined and used.

**What the audit found:**
- An unused source (`rw-wikivoyage`, left over from the four removed links): removed.
- **Nine current towns placed nowhere** (Bujumbura and eight DRC cities), so the resolver could not say that Lubumbashi is in Haut-Katanga. Placed from Statoids' tables of provinces and capitals (page fetched directly; Tavily rate-limited): Lubumbashi → Haut-Katanga, Mbuji-Mayi → Kasaï-Oriental, Kananga → Kasaï-Central, Kisangani → Tshopo, Mbandaka → Équateur, Bukavu → Sud-Kivu, Kinshasa → Kinshasa; Bujumbura → Bujumbura province (2023 law, art. 4: chef-lieu) and Bujumbura Mairie (CENI 2010).
- **Bandundu city** was the capital of the 1966–2015 province; which of Kwango, Kwilu or Mai-Ndombe it lies in now is not in the source. Placed in the old province only; **open gap**.
- Added from the same source: **Kivu split into Maniema, Nord-Kivu and Sud-Kivu**, the home region of most DRC refugees in Dzaleka; older people may say "Kivu".

**Open gaps (in order):** Bandundu city's current province; Wikipedia-only sources still in the data (packs ~32 entries; Rwandan towns; part of the DRC changes; three Christian-name forms); DRC territories (coverage).

**Tests:** 130 (6 new). **Data:** places v0.8.0.

## 2026-11-05 — Bandundu city is in Kwilu; Kwilu's capital is disputed

**Sources:** UNICEF DRC, *Rapport provincial: Province du Kwilu* (2021), read: Kwilu, from the split of the former Bandundu province, has the territories of Bagata, Bulungu, Gungu, Idiofa and Masimanimba "et la ville de Bandundu qui est le chef-lieu de la province"; OCHA, *DRC: A Year of Survival* ("the city of Bandundu, in Kwilu Province"); ReliefWeb ("Bandundu, the capital of Kwilu Province"); Radio Okapi tags "bandundu ville, kwilu". A tourism site and French Wikipedia point the same way but are not cited.

**Conflict, kept side by side:** Statoids gives **Kikwit** as Kwilu's capital; UNICEF (2021) and ReliefWeb give **Bandundu**. Location is consistent (both cities are in Kwilu), so matching is unaffected; the capital is not recorded as a fact.

**Data:** Bandundu city `located_in` Kwilu (2015–), sources UNICEF and OCHA; also kept in the 1966–2015 province. Places v0.8.1. **Tests:** 130 pass. Gap closed.

**Ranking bug found and fixed (same day):** the resolver gave each part of a split a weight of 1, so "Bandundu" returned Kwilu, Kwango and Mai-Ndombe all at 1.00. A split into n parts now weighs 1/n per part: Bandundu city → Kwilu 1.00 (containment), the old province's parts 0.33 each; Kivu → Maniema, Nord-Kivu, Sud-Kivu 0.33 each. Two tests added. **Tests:** 132.

## 2026-11-05 — Place data without Wikipedia

**Rule (user, 5 Nov):** Wikipedia is not a source. All place links now rest on primary or recognised sources; `rw-wiki-towns`, `bi-wiki` and `cd-wiki` are gone from the dataset.

**Rwandan towns, re-sourced:**
- **Organic Law 29/2005** (RwandaLII, trilingual PDF; the UT Austin copy returns an HTML page): its annex has a **coded list of 30 districts and 416 sectors**, province = first two digits (01 Kigali, 02 South, 03 West, 04 North, 05 East). Sectors named Byumba (Gicumbi), Kibungo (Ngoma) and Gisenyi (Rubavu) confirm those towns; every district → province link now cites the law. Also found: a **Butare sector in Rusizi**, a homonym of Butare town (Huye).
- **Musanze District's official site:** "Akarere ka Musanze gakomoka ku cyahoze ari Umujyi wa Ruhengeri, Akarere ka Mutobo, Akarere ka Kinigi…": the 2002–2006 town of Ruhengeri merged into Musanze with other units.
- **REMA, State of Environment Report 2017:** "Huye City was renamed from Butare in 2006" (so Butare *was* renamed, unlike Byumba or Gisenyi; modelled as Butare (1962–2006) → Huye (2006–), located in Huye District); "the Kibuye area … of the District of Karongi".
- **MINUBUMWE, History of Rwanda,** and **The New Times:** Rusizi District, former Cyangugu.
- **Statoids, citing the UN Conference on the Standardization of Geographical Names (1991):** Butare: Astrida; Cyangugu: Shangugu; Gisenyi: Kisenyi; Kigali-Rural: Kigali Ngali, **Kigali Ngari** (r/l); Umutara: Mutara; 1946 territories with colonial spellings Biumba, Kibungu, Kîsenyi.
- **Gitarama → Muhanga: indirect evidence only** (REMA map "Muhanga and Gitarama"; NESA lists a school "GS Gitarama" in Muhanga District). Kept at confidence 0.6 with a note; **open gap** until a direct source is found.

**DRC, re-sourced and corrected (Statoids change history):** ~1975 Kongo-Central → Bas-Zaïre; 1997 Bas-Zaïre → Bas-Congo, Haut-Zaïre → **Haut-Congo**, Shaba → Katanga; ~1998 Haut-Congo → Orientale. The intermediate *Haut-Congo* was missing, and Kongo Central (2015) is a return to the pre-1975 name. Other names added: Kivou, Kassai, Lower/Upper Zaire.

**Tools:** Tavily was rate-limited repeatedly; official PDFs and pages were fetched directly (RwandaLII, district sites, REMA, MINUBUMWE, Statoids). In zsh, a loop variable named `path` overwrote `PATH`; scripts now use Python.

**Data:** places v0.10.0. **Tests:** 132 pass.

**Open gaps:** Gitarama (direct source); Wikipedia-only entries in the packs (~32) and three Christian-name forms; DRC territories (coverage).

## 2026-11-05 — Packs and Christian names: Wikipedia replaced where a primary source exists

**Starting point:** 33 pack entries rested only on a wiki, plus three wiki sources in the Christian names.

**Sources read (5 Nov 2026):**
- **FSI, Swahili Basic Course** (US Foreign Service Institute, public domain; scanned, read as page images, pp. viii–xii): ch as in "cheese" (strongly affricated); j as in "Joe"; ng' as in "sing", also word-initially; **ny written ny before vowels, n before consonants** (nchi); **sh "an unvoiced palatal grooved fricative (note the lack of a voiced counterpart)"**, so Swahili has no /ʒ/; r (a flap) and l are distinct. Re-sourced 12 entries.
- **FSI, Lingala Basic Course** (pp. xii–xiv): /ɛ/ and /ɔ/ are phonemes, "usually written e … o, but sometimes ɛ … ɔ"; ny = /ɲ/; **/r/ and /v/ only in unassimilated loan words** (why Lingala has Malako, Petelo); z ranges over [z, ʒ, dz, dʒ]. Re-sourced 2 entries.
- **FSI, Introduction to French Phonology** (Salazar; scanned): p. 254 "When the consonant g is immediately followed by e or i it is always pronounced j" (high); p. 253 a section on written *ch* (audio drills only; medium); p. 329 "an s between two vowels is pronounced z", hence *ss* (medium). Re-sourced 6 entries.
- **Zorc & Nibagwire (2007)**: /mp'aamafaraanga/ < /n-h-a…/ (written *mp* = n + h); §2.5.12 velarized consonants (bw, kw, tw). Re-sourced 2 entries.
- **IRB Canada, RIR RWA103584.E (2010)**, quoting the 2008 ID card law: a single field "Amazina/names"; the order within it is not stated (claim narrowed accordingly).
- **ALCASA, Africana Cataloging Guidelines 4c**: surname first "also … in Rwanda – in Kinyarwanda as well as French publications", often in capitals, varying even within one publication; **"Central African names (Congolese etc.) did not traditionally include a surname"** (new order rule in the DRC pack).
- **King James Version** (bible.com book list; Acts 13:9 for Paul): replaces the Wikipedia canon table for the English forms.
- **UK Rwanda Toponymic Factfile (2025)**: "Musanze (Ruhangeri)", another spelling of Ruhengeri (places data).

**Removed:** the Lingala form *Yowane* (only source: Lingala Wikipedia); the Chichewa Wikipedia source (*Paulo* keeps the Harvestime course).

**Still without a primary source, kept at confidence `low` with a note:** French writers' *ou* for /w/, *tch* for /tʃ/, *gn* for /ɲ/ (8 entries across the three packs; the UNESCO study on spelling African names [P4] would cover them but UNESDOC does not load without a browser); "people are addressed by the given name in speech" (rw-kiny). **Open gaps.**

**Tests:** 132 pass. Packs: rw-kiny, bi-kirundi, cd-swc-ln bumped; Christian names v0.4.0.

## 2026-11-05 — French spellings of African names: UNESCO 1984

**Source** (opened in Chrome at the user's request; the user downloaded the PDF, since UNESDOC renders it only in a browser viewer): UNESCO, *African ethnonyms and toponyms* (Meeting of Experts, Paris 1978; General History of Africa: Studies and Documents 6, 1984, 198 pp.).
- **Cornevin, R., "The standardization of the spelling of African names: toponyms and ethnonyms"**, pp. 68–79: French and English renderings of the same names — "Adamaoua or Adamawa", "Haoussa (Hausa or Hawsa)", "Tchouana (Tswana)", "Evhé (Ewe in German and English)"; and "j and c(h) are usually given values close to their English value in 'anglophone' countries, but not normally in 'francophone' countries". Sources French *ou* for /w/ and *tch* for an affricate (medium).
- **Alexandre, P.**, same volume, p. 65: "'Urundi' and 'Warundi' are Swahili for 'Burundi' and 'Barundi/Abarundi'": Swahili changes Kirundi class prefixes (Bu- → U-, Ba- → Wa-). New failure mode in `bi-kirundi`.
- French *gn* = /ɲ/: not in the volume; sourced instead from the **FSI Swahili Basic Course**, p. xi (ny "as in … French *gagner*").

**Result:** all 8 French entries re-sourced (medium). Of the 33 pack entries that rested only on a wiki, **one remains**: "people are addressed by the given name in speech" (rw-kiny), kept at `low` with a note. **Tests:** 132 pass.

## 2026-11-05 — Gitarama sourced; "given name in speech" still open

**Gitarama → Muhanga, now direct and official:** MINEDUC, Muhanga District environmental and social management plan ("The climate is tropical in Muhanga (Gitarama)"); MININFRA, ESIA report for Muhanga City (roads "extend to Gahogo and **Gitarama administrative Cells of the Nyamabuye Sector**": Gitarama is also a cell of the town centre); The New Times ("all roads in Gitarama town, Muhanga district"). Confidence back to the dataset default; the indirect REMA/NESA evidence is no longer needed (NESA source removed).

**"Rwandans are addressed by the given name in speech":** no primary source found (searched official, UN and press sources). A Presbyterian Church (USA) mission letter (2017) describes two names (a Rwandan name and, for Christians, a baptismal name) but not forms of address. Kept at `low`; would be closed by Kimenyi (1978), *Anthropological Linguistics* 20(6) (JSTOR, needs NYU library access). Teknonymy ("Mama Teta"), relevant to children's reports like "Mama Belyse" (`GATE_EXAMPLES.md`), also lacks a non-wiki source: **open**.

**Tests:** 132 pass.

## 2026-11-05 — Territories of Nord-Kivu and Sud-Kivu

**Why these first:** most DRC refugees in Dzaleka come from the Kivus; a person may name the territory (Masisi, Uvira…) rather than the province.

**Sources (OCHA, UN):** *Scale up Response Report, Ituri, North Kivu, South Kivu* (Jul–Nov 2023): North Kivu territories Masisi, Rutshuru, Lubero, Beni, Nyiragongo, Walikale; *Sud-Kivu sitrep #4* (21 Apr 2026): Fizi, Mwenga, Uvira, Kalehe, Shabunda, Walungu, Kabare; *Eastern DRC incidents map* (Dec 2025): adds Idjwi, and spells **"Nyirangongo"** (an extra *n*), the same nasal insertion as Nyarusange/Nyanrusange, now in an official UN document. Goma placed in Nord-Kivu (Statoids, provincial capitals).

**Data:** 14 territories `located_in` their province; places v0.11.0. **Tests:** 132 pass (integrity tests now cover the territory level).

**Not done (coverage):** territories of the other 24 provinces; Beni and Uvira as towns (homonyms of their territories).

## 2026-11-05 — Kimenyi (1978) read in full

**Source:** Kimenyi, A. (1978), "Aspects of Naming in Kinyarwanda", *Anthropological Linguistics* 20(6): 258–271 (JSTOR; copy obtained by the user through NYU Libraries; scanned in two columns, read as page images where the text layer was broken). Copyrighted: summarised, not reproduced.

**Findings used:**
- p. 259: no family names in Rwanda; children, father and mother each have their own name; women keep their names when married. Now the primary source of `structure-kiny-name-plus-given` (confidence high).
- p. 258: the naming ceremony is held on the evening of the seventh day; neighbours' children and the mother propose names, but the father names the child. Added to the (still disputed) father-element entry: the article describes naming by the father, not inheriting his name.
- pp. 261–262: name-forming morphemes *nyira-*, *mukaa-*, *kaa-* (feminine) and *nya-*, *munya-*, *see-*, *nyiri-*, *rwaa-*, *ki-*; read directly, replacing the earlier second-hand citation.

**Not in the article:** forms of address in speech, teknonymy ("Mama X"), Christian names. The gap `order-spoken-given-name` stays open (`low`); next candidate is Kimenyi (1989), *Kinyarwanda and Kirundi Names*. Note: the article mentions ethnic groups when describing the two countries; nothing about ethnicity enters the pack (DR-1.7).

## 2026-11-05 — All DRC level-2 units from the official boundary data

**User's decision (5 Nov):** treat the remaining DRC territories now, not later.

**Source:** HDX `cod-ab-cod`, *Democratic Republic of the Congo – Subnational Administrative Boundaries*, **Référentiel Géographique Commun** (RGC), v01 (valid from 2019), updated on HDX April 2026, CC BY-IGO (downloaded by the user; HDX blocks scripted downloads). Sheet `cod_admin2`: **164 level-2 units, territories and cities together, with no type column.**

**Method:** each unit is placed `located_in` its province (all 26 province names matched after folding: "Equateur"/"Équateur", "Maï-Ndombe"/"Mai-Ndombe"). Where a unit of the same name already existed in that province, the official source was added to it instead of creating a duplicate.

**Result:** 141 new level-2 units (`level: admin2`, with the RGC pcode, noted as "territory or city"); **22 existing units cross-checked**, including all 14 Kivu territories taken from OCHA reports and cities such as Goma and Bukavu: the OCHA lists agree with the official data.

**Ambiguity kept, not guessed:** without a type column, "Beni" may be the city or the territory; the territory's seat, **Oïcha**, is a separate unit, and pcodes CD6106 and CD6108 are absent (merged or retired units). The type of each level-2 unit is not asserted.

**Data:** places v0.12.0. **Tests:** 132 pass.

**Same day, from the same RGC file (gap found by a spot check: "Tshikapa" returned nothing):**
- **Level 3:** 519 units (communes, sectors, chiefdoms; e.g. Kinshasa's communes Bandalungwa, Barumbu…), each `located_in` its level-2 unit; none left without a parent. Tshikapa is a level-3 unit of Kamonia.
- **Provincial capitals** (sheet `cod_admincapitals`, `adm_p_lvl = 1`): all 25 placed. **Two conflicts settled by the official source:** Kwilu's capital is **Bandundu** (as UNICEF 2021 and ReliefWeb; Statoids' Kikwit superseded); Kasaï's capital is **Tshikapa** (Statoids' Luebo superseded). The file writes "Mbuji Mayi" without a hyphen (folding handles it).
- Places v0.13.0. **Tests:** 132 pass.

**Open gap after this:** "given name in speech" and teknonymy (rw-kiny), waiting on Kimenyi (1989).

## 2026-11-05 — Two sources from the user's NYU access (not Kimenyi 1989)

- **Rusanganwa, J. (2006), "Rwanda: Language Situation"**, *Encyclopedia of Language & Linguistics*, 2nd ed., pp. 715–716 (author at the National University of Rwanda). Used: a phonetic transcription rendering written *rya* as [rgya] and *rw'indimi* as [rgwiindimi] (primary support for the rw → [rgw] rule and listener confusion); shy, jy, mf, pf, ts treated as single units by Rwandan linguists; Kinyarwanda is a tone language, tone marked only in linguistic writing; first written by missionaries (Catholic prayer book, 1907). Also lists Swahili's role (commerce, and religious use); nothing about religion enters the pack.
- **van de Vijver, Uwambayinema & Chuang (2024)**, *Linguistics* 62(1): 79–119, §2: five vowels, each short or long (Myers 2005); i/e and u/o become glides before vowels; a full list of prenasalised consonants, adding **mf, mv, ns** to the pack's inventory.

Copyrighted: summarised, not reproduced. Neither covers forms of address or teknonymy: that gap stays open, pending Kimenyi (1989). rw-kiny bumped; **tests:** 132 pass.

## 2026-11-09 — Teknonymy and name avoidance: Fédry (2009)

**Source:** Fédry, J. (2009), "« Le nom, c'est l'homme »", *L'Homme* 191: 77–106 (peer-reviewed; open access on OpenEdition). Summarised, not reproduced.

**Findings used (rw-kiny 0.5.0):**
- **para. 49, teknonymy:** naming the parent after a child ("Père de Untel", "Mère de Untel") is very widespread in Africa and usually replaces the birth name in everyday use. The child named is often the eldest son or daughter, elsewhere the last-born. New rule `order-teknonym`, confidence **low**: the paragraph describes Africa in general and does not name Rwanda.
- **para. 55, name avoidance:** in Africa generally a child does not call a parent by name; in many places, **Rwanda named**, this extends to parents-in-law. New failure mode `child-avoids-parent-name`: a child may not know a parent's own name, and "Mama Belyse" names the child, not the mother (`GATE_EXAMPLES.md`, example 1). Retrieval must not depend on the parent's own name.
- **para. 63, Rwanda:** one does not say one's own name before the end of physical growth, about 15 (*ntaw'igura agikura*), as education in modesty. The article's evidence is personal communication (Ganza 2002; Mbonimpa), so treat it as weak evidence. New failure mode `child-withholds-own-name`: a minor who gives no name or only a nickname is not evidence of a hidden identity (consistent with `NAME_CHANGE.md`: never use names as credibility evidence).

**Still open:** `order-spoken-given-name` (which name Rwandans use in speech) is not covered by Fédry; it stays `low` on the Wikipedia claim, pending Kimenyi (1989). Teknonymy needs a Rwanda-specific source to rise above `low`. Ntahombaye (1983), *Des noms et des hommes* (Karthala), the standard study of Burundian names, is the candidate for bi-kirundi (needs library access).

**Search note:** Tavily returned HTTP 429 on two of five sequential calls; no other open Rwanda-specific source on forms of address was found (an Instagram post and language-learning pages are not sources).

**Tests:** 132 pass; graph valid.

## 2026-11-09 — Correction: "Mama X" has two readings

**User's first-hand observation (they have been in the region):** for Rwandans, *mama* and *papa* are used like *senhora*/*senhor* (madam/sir), i.e. respectful address for any adult, not only for parents.

**Published support (Swahili):** Kraska-Szlenk, I. (2018), "Kinship metaphors in Swahili language and culture" (University of Warsaw; [PDF](https://bibliotekanauki.pl/articles/462487.pdf)), Table 1 lists both **"mama X" = teknonym, "X's mother"** and **"mama X" = honorific, "Mrs. X"**; "any adult woman can be addressed or referred to as mama", also with her own name; *baba* is the mirror term.

**What was wrong:** the earlier entry today read "Mama Belyse" only as "mother of Belyse". In `GATE_EXAMPLES.md` example 1, Belyse is the mother's **own** name, i.e. the honorific reading.

**Changes:** rw-kiny 0.5.1: new failure mode `mama-x-two-readings` (search X both as the adult's own given name and as a child's name; "Mama" alone does not show parenthood), `order-teknonym` and `child-avoids-parent-name` reworded; source = the user's field observation plus the Swahili paper. cd-swc-ln 0.4.0: new rule `order-mama-x` (medium; Swahili in general, not Congo Swahili specifically) and the same failure mode. **Tests:** 132 pass; graph valid.

**Benchmark implication (week 6):** generated oral reports should include "Mama/Papa + own given name" and "Mama/Papa + child's name", so recall is measured on both readings.

## 2026-11-09 — Niyonkuru (1987) read in full

**Source:** Niyonkuru, L., "Loan-words in Kirundi: a preliminary study", *African Study Monographs* 7: 81–87, **March 1987** (earlier entries in this log cite it as 1985; the printed date is 1987, received 3 Feb 1986). Copy obtained by the user; kept in `~/namebridge-ref`. Summarised, not reproduced.

**What it is:** a historical and sociolinguistic sketch of the contacts that shaped Kirundi (Swahili trade, German and Belgian rule, missions, migrant labour to Buganda). **It contains no list of loan-words and no sound-adaptation rules**, so it does not serve the sound layer, despite its title.

**Used:**
- p. 82: "Usumbura" is the Swahili rendering of Bujumbura; p. 83: "Urundi" is Kiswahili for Burundi, and the region of Bujumbura is "Uzige, or Buzige in Kirundi". A scholarly second source for the Usumbura → Bujumbura rename (places 0.13.1; until now Statoids only) and more examples for the bi-kirundi Swahili-prefix failure mode (Bu- → U-).
- pp. 81–82, 84: Kinyarwanda-speaking refugees settled in Burundi in 1959–64 and 1972–73 (Bujumbura, Bubanza, Muyinga, Ruyigi); people from eastern Congo were 57.3% of Usumbura's urban population in the 1950s and spoke Kingwana (Congo Swahili). New bi-kirundi failure mode `origin-country-not-naming-language` (bi-kirundi 0.6.0): a person from Burundi may carry Kinyarwanda- or Swahili-spelled names, so all three packs should be tried.

**Not used:** the article's description of ethnic groups and of a Muslim community (DR-1.7; packs hold no ethnicity or religion); the Kirundi names for neighbouring groups (ethnonyms).

**Correction made during this work:** a DOI was first written for this source from memory without checking; it was replaced before commit by the repository's home page, with a note that the exact record URL was not recorded.

**Tests:** 132 pass; graph valid.

## 2026-11-09 — Nimbona & Simon (2022) read in full: how Burundians say French names

**Source:** Nimbona, G. & Simon, A. C. (2022), "La prononciation du français au Burundi : influence du français de Belgique et du kirundi", *Journal of Language Contact* 15: 481–511, doi:10.1163/19552629-15030002. Copy obtained by the user; kept in `~/namebridge-ref`. Summarised, not reproduced.

**Why it matters:** most Burundian given names are Christian names in French form. This paper shows how Kirundi speakers pronounce French, which is how a child or relative will say such a name aloud, and how a caseworker may then write it.

**Corpus and limits:** 12 university-educated adults (4 women, mean age 38.5), PFC protocol (word list, text reading, narration). Bujumbura-born speakers were closest to standard French; the authors attribute differences to schooling. **Less-schooled speakers and children are not covered and may deviate more.** Name examples in the pack marked "derived" apply the pattern and are not in the paper.

**Added to bi-kirundi 0.7.0 (5 phonetic rules, 2 listener confusions):**
- `fr-nasal-vowel-split` (medium): French nasal vowels said as oral vowel + a nasal consonant matching the next consonant, as in Kirundi prenasals: 65.2% word-internal, 26% initial, 11.3% final (Table 3); *campagne* [kampaɲ], *cinquante* [sɛŋkant].
- `fr-vowel-glide` (medium): glide between vowels: **Louis [luwi] (10/12)**, *étrier* [etʁije] (11/12); French *ui* → [wi] (*huit*, 12/12).
- `fr-r-dropped` (medium): r dropped word-finally and after a consonant (*trois* [twa], *quatre* [kaːt], 7/12 each), never word-initially.
- `fr-u-to-u-or-i` (low, occasional), `fr-h-pronounced` (low, 1 speaker in 3).

**Same session: a bug in the packs and a guard.** 8 sound entries (3 packs) still had the note "Wikipedia only" after their source had been replaced by Cornevin (1984) or the FSI course on 5 Nov; the note contradicted the source. Notes fixed (bi-kirundi 0.6.1, cd-swc-ln 0.4.1, rw-kiny 0.5.2). **Guard:** `validate_pack` now rejects a "Wikipedia only" note when the source is not Wikipedia; test `test_note_cannot_contradict_source`.

**Audit, still open (for the user to decide):** about 16 pack entries still list Wikipedia **alongside** another source (e.g. Kirundi transliteration with the Comparative Grammar; Lingala spelling with APiCS; the Chichewa r/l rule with Wikipedia and Wiktionary). Per the "Wikipedia is not a source" rule they should cite only the non-wiki source, or be marked `low` where Wikipedia is the only real support (the Chichewa entries look like that case).

**Tests:** 133 pass; graph valid.

## 2026-11-09 — Library search by Tavily (the user found nothing at NYU): Adekunle (2007), Simbananiye (2005)

**Adekunle, J. O. (2007), *Culture and Customs of Rwanda* (Greenwood)**, chapter "Gender Roles, Marriage, and Family", read from an online copy. Its taboo section is "taken from" Kimenyi (1978), "An Ethnolinguistic Analysis of Kinyarwanda Kinship Terms" (note 19), and its in-law address passage cites **Kimenyi (1989), pp. 106–108** (note 22), so it is a route to Kimenyi's own findings:
- A married woman may address her parents-in-law as "the father or mother of so-and-so", **using the name of the youngest child**, or by praise names, or by a name she creates. `order-teknonym` raised to **medium** (Rwanda-specific for in-laws).
- **gutsinda:** a wife traditionally does not say her husband's or parents-in-law's names, nor her husband's siblings' and cousins' first names; "many aspects of the traditional culture, especially the taboos on women, are no longer applicable". New failure mode `wife-avoids-husband-name` (rw-kiny 0.6.0): a wife reporting a missing husband may not say his name; that is not a sign of a false claim.
- The naming ceremony is dated to the eighth day here, against the seventh in Kimenyi (1978, p. 258). Not used; noted as a discrepancy.
- Not covered: everyday use of the given name vs the Kinyarwanda name (`order-spoken-given-name` stays `low`).

**Simbananiye, L. (2005), "Les noms de personnes au Burundi : un support du lien social", *Anthropologie et Sociétés* 29(1): 167–181** (peer-reviewed, open on Érudit; it draws on Ntahombaye 1983 and Rodegem 1965). Read in full. Nothing on forms of address. Used (bi-kirundi 0.8.0):
- p. 171: the traditional system (a name different from the father's) **coexists** with the patronymic system brought by colonisation and Christianity; missionaries' attempt to impose the father's name was "un fiasco" (Rodegem 1965). Added to `structure-inheritance-disputed`; it supports keeping the varied parameter p.
- p. 171: **mwene** marks descent ("Gahungu mwene Bucumi" = Gahungu, son of Bucumi). New structure and failure mode `mwene-read-as-name`.
- pp. 171–172: birth-order and twin names (Nyandwi, Minani, Nyawenda, Bucumi, Karenzo; Bukuru/Butoyi; Nkurikiye, Ciza, Congera). Common names; not evidence of kinship on their own.
- p. 171: protective names meaning "nothing" or "no name" (Ntazina, Busabusa, Ntakije): failure mode `name-means-no-name`.
- Not used: the article's mentions of ethnic conflict (DR-1.7).

**Ntahombaye (1983)** itself is not online; the AfricaMuseum (Tervuren) library holds it (call number NTAHOMBAYE-J62). **Tests:** 133 pass; graph valid.

## 2026-11-09 — Children's speech (Swahili) and the remaining library gaps

**Gangji, N. (2012), *Phonological development in Swahili*, MSc thesis, University of Cape Town (open access, hdl 11427/2916)**; published as Gangji, Pascoe & Smouse (2015), *IJLCD* 50(2): 151–164. 24 children aged 3;0–5;11 in Dar es Salaam, single words named from pictures. Read §4.3 and Figure 3. **First source on children's pronunciation** (gap open since 28 Oct). Added to cd-swc-ln 0.5.0:
- `child-r-to-l` (medium): the most widespread pattern at every age (redio → ledio, lori → loli); r acquired last (by ~6).
- `child-weak-syllable-deletion` (medium): words of 3+ syllables lose unstressed syllables up to ~5;5 (themanini → nini). For names: a young child may give only the end of a long name.
- `child-initial-consonant-deletion` (low; nanasi → anasi), `child-cluster-reduction` (low; mwamvuli → mavuli, ages 3–4).
- Limits: coastal Tanzanian Swahili, children with English as a second language, n = 24. **Still no source for Kinyarwanda, Kirundi or Chichewa-speaking children**; name examples in Kirundi are marked derived and untested.

**Nassenstein (2019)**, *Modern Africa* 7(1) (already cited 28 Oct), re-read for mission spelling: it documents the rw/mw/tw choices and the Kinyarwanda *by* vs Kirundi *vy* split, but **not Catholic vs Protestant differences**. One addition: in at least one Kinyarwanda variety of eastern DRC, *bw* is written *bg* (p. 27, note 14; fieldwork statements), rw-kiny listener confusion at `low`. Also quoted there: van der Burgt (1917) says Germans, English and Dutch wrote *Warundi*, the French *Barundi* (writer-language effect on the prefix).

**Searched, not available online:** Ntahombaye (1983) (held by the AfricaMuseum library, Tervuren); Kimenyi (1989); Mioni (1975, 1970). These need interlibrary loan.

**Tests:** 133 pass; graph valid.

## 2026-11-09 — Gangji, Pascoe & Smouse (2015), published version, read in full

Copy obtained by the user through NYU. Same data as the thesis. Changes (cd-swc-ln 0.5.1): the published article is now the primary citation; **`child-r-to-l` lowered to `low`**, because the authors state that "much of the evidence for lateralization comes from the production of /lɛdiɔ/ for redio" (one word); weak syllable deletion is described as "the second most frequent process" (ages 3;0–5;6). The authors also caution that all 24 children spoke English as a second language and that their full language profiles were not recorded. **Tests:** 133 pass.

## 2026-11-09 — Field observation located (Malawi); print-only sources dropped

**Correction of the earlier entry today ("Mama X" has two readings):** the user's observation was made **in Malawi**, not in the Great Lakes: everyone used *mama* and *papa* to refer to a person, as Portuguese uses *senhora*/*senhor*. The people there were mostly from the DRC, some from Rwanda. A Kenyan colleague of the user speaks the same way (second-hand). Source wording corrected in rw-kiny 0.6.2 and added to cd-swc-ln 0.5.2 (`order-mama-x`), where it supports the honorific reading for Congolese speakers.

**User's decision:** Kimenyi (1989), Ntahombaye (1983) and Mioni (1975) exist only in print and will **not** be requested; their key content already arrived second-hand (Adekunle 2007 citing Kimenyi pp. 106–108; Simbananiye 2005 drawing on Ntahombaye). `order-spoken-given-name` stays `low`; Catholic vs Protestant Kirundi spelling stays undocumented. Item 1 of the next-session list is closed.

## 2026-11-09 — Wikis removed as sources (user's decision)

Per the rule "Wikipedia is not a source" (5 Nov), the user decided to remove every remaining wiki citation. **20 entries** across the three packs: 17 citing Wikipedia/Wiktionary alongside another source, plus 3 citing **Wikibooks** (missed by the first audit, which searched only for "Wikipedia").

**Confidence after removal:**
- Unchanged (a published source remains): Kirundi transliteration (Comparative Grammar), length/tone (Comparative Grammar, van de Vijver et al., Rusanganwa), Kinyarwanda name structure (Kimenyi 1978, HRW), Lingala spelling and e/ɛ (APiCS), Congo Swahili (Bose 2016), rw/mw confusions (FSI, Nassenstein, Rusanganwa), colonial place names (Statoids, plus Niyonkuru 1987).
- **Lowered:** Chichewa r/l writing rule, 3 entries → `low` (the remaining "Lyons & Mchombo, *Chichewa Grammar*" could not be confirmed as a published book); Kinyarwanda glide table → `medium` (sw, by, py, ty rest on the FSI synopsis only); Kinyarwanda r/l rule and liquid inventory → `medium` (one IJLRHSS article remains; the Kirundi r/l rule has stronger sources); Swahili/Lingala prenasals → `medium` (website only); the Lingala "1976 standard" date removed (Wikipedia only).
- `order-spoken-given-name` → **`hypothesis`**; its source now states that no published source was found and that Wikipedia was only the pointer.

**Guards:** `validate_pack` rejects any source containing "wiki" (rule entries and failure modes) unless it says "only as a pointer"; `test_no_wiki_source_anywhere_in_repo_graph` scans every graph file (packs, cross-pack names, places). **Tests:** 135 pass; graph valid. Packs: bi-kirundi 0.8.1, cd-swc-ln 0.5.3, rw-kiny 0.6.4.

**Gaps opened by this (sources to find later):** a Chichewa orthography source (Malawi's 1973 rules); a Swahili or Lingala grammar for prenasals; a Kinyarwanda phonology for the full glide table.

## 2026-11-09 — Chichewa spelling sourced; confidence policy

**User's request:** all entries at `high`. Agreed approach: confidence is raised **only when a strong source is found**, entry by entry; `disputed` (7) and `hypothesis` (7) are kept because they describe the state of the evidence. Baseline before this work: 53 high, 74 medium, 11 low.

**Chichewa r/l (3 entries, `low` → `high`):** Chirwa, M. N. (2008), *Trill maintenance and replacement in Chichewa*, MA dissertation, University of Cape Town (open access), pp. 4–5 and 31, citing Mchombo (2001) and the Chichewa Orthography Rules: r and l are allophones of one phoneme; **r after i and e, l after a, o, u**, within a morpheme; **no Chichewa word begins with r**; in speech r is often replaced by l, and writers hypercorrect (*ndili* written *ndiri*). Date: UK Government, *Malawi Toponymic Factfile* (2025): "standardised in 1973 in the New Chichewa Orthography Rules". The unconfirmed "Lyons & Mchombo" citation was replaced. Spellings now include word-initial l and hypercorrect r. **Still a hypothesis:** that Malawian clerks apply these rules to refugees' names (benchmark cases stay hypothesis-weighted).

**Chichewa c → ch (3 entries, `medium` → `high`):** Downing, L. J. & Mtenje, A. (2017), *The Phonology of Chichewa* (Oxford University Press), ch. 1 note 2 (publisher preview): the Chichewa Board writes the plain affricate **ch** and the aspirated one **tch**; Watkins (1937) and some linguists write c. Added *tch* as a spelling. Peace Corps Malawi kept as a second source.

Packs: bi-kirundi 0.9.0, cd-swc-ln 0.6.0, rw-kiny 0.7.0. **Tests:** 135 pass; graph valid.

## 2026-11-09 — Batch 1: how French writers spell African sounds

**New evidence from our own official data:** spelling patterns counted in the official place names already in `places-2026.1` (DRC 588 names, mainly the RGC; Burundi 149; Rwanda 48):

| Pattern | DRC | Burundi | Rwanda |
|---|---|---|---|
| tsh / tch | **19** / 1 | 0 / 0 | 0 / 0 |
| sh / ch | 16 / 2 | 7 / 0 | 1 / 0 |
| dj / j | **16** / 11 | 0 / 4 | 0 / 4 |
| w / ou | 63 / 4 (colonial: Luluabourg, Kivou) | 13 / 0 | — |
| ny / gn | 13 / **0** | 17 / 0 | 3 / 0 |

**Findings:** (1) in the DRC the sound /tʃ/ is written **tsh** (Belgian-era spelling), not the French *tch* the packs assumed; *tsh* added first. (2) **dj** for /dʒ/ is common in DRC names (Djolu, Budjala), a convention missing from the packs; added to cd-swc-ln (Djuma/Juma-type pairs are one name). (3) *ou* for /w/ survives mainly in colonial-era names. (4) *gn* for /ɲ/ is unattested in all 785 names: a French writer by ear may use it, but official names do not. (5) Burundian and Rwandan official names contain **no** French-style spellings.

**Confidence:** the French spelling correspondences (ou, ch, tch, gn, ss) are facts of French orthography (Cornevin 1984; FSI French phonology) now backed by the official data on where they occur: **13 entries raised to `high`**, with prevalence in the notes. The Kinyarwanda c/cy correspondence (Comparative Grammar, Table 1) raised to `high`. **Kept at `medium`:** the Swahili writer's *j* for /ʒ/ (2 entries): Swahili lacks /ʒ/ (FSI), but that a Swahili writer writes it *j* is an inference.

**Next evidence step:** the naming profiles (CongoNames, NESA) will measure these spellings in **personal** names, which is the stronger test. Packs: bi-kirundi 0.10.0, cd-swc-ln 0.7.0, rw-kiny 0.8.0. Totals now: high 73, medium 58, low 8, hypothesis 7, disputed 7, unknown 1. **Tests:** 135 pass.

## 2026-11-09 — Batch 2 (part 1): glides, prenasals, r/l

**New sources:**
- **Demolin, D. (2016)**, "Clicks, stop bursts, vocoids and the timing of articulatory gestures in Kinyarwanda", *Studies in African Linguistics* 45(1&2), Table 1: Jouannet's (1983) phonetic transcriptions against Coupez et al. (2005) spellings, with acoustic data from seven speakers. Written *-bwá* "dog" = [ímbgá]; *-rwáara* = [índgwâɾà]; *-nwa* = [ùmùnŋwà]; written *mp* (*-hweempwe*) = [m̥h].
- **Myers, S. (2006)**, "Kinyarwanda: Introduction", *Phonology: case studies*, UT Austin: consonant table with one tap ɾ and **no l**; affricates pf, ts, ʧ.
- **Nimbona & Simon (2022)** §3.2 (already read): "La consonne /l/ n'existe pas en kirundi"; prenasals are single syllable-initial units.

**Policy for listener confusions:** raised to `high` only when the confusion is **attested in writing**, not just in pronunciation.

**Raised to `high` (14):** rw-kiny glide strengthening (four sources), mp = [mh], r/l rule, phonemes /ɾ/ /tʃ/ /pf/ /ts/, prenasals, r/l confusion (UN 1533 aliases), bw/bg confusion (pronunciation in four sources; *bg* attested in writing by Nassenstein; the two bw/bg entries merged). bi-kirundi /ɾ/, prenasals, r/l confusion (Cox's four spellings, ISALE/Isare), nr/r confusion (Nyarusange/Nyanrusange and Nyiragongo/Nyirangongo in official sources).

**Kept at `medium`, with reasons:** rw/tw/sw/mw/vy confusions (pronunciation sourced, spellings like *rgw* not yet attested; the naming profiles will test this); Nimbona & Simon and Gangji rules (one study each); Kirundi o→w (one source); shy (scholars differ). **Waiting:** Kochetov (2016), *Glossa* 1(1): 1–31, on Kirundi consonant + glide sequences (site blocks scripts; the user will download it).

Packs: rw-kiny 0.9.0, bi-kirundi 0.11.0. **Tests:** 135 pass.

## 2026-11-09 — Batch 2 (part 2): Kochetov (2016) read in full

**Source:** Kochetov, A. (2016), "Palatalization and glide strengthening as competing repair strategies: evidence from Kirundi", *Glossa* 1(1): 14, 1–31, doi:10.5334/gjgl.32 (open access; downloaded by the user because the site blocks scripts). Data from Ntihirageza (1993), Broselow & Niyondagara (1990) and Meeussen (1959), cross-checked with Cox (1969) and Rodegem (1970), confirmed with a Kirundi speaker from Bujumbura and by acoustic analysis.

**Findings (examples (4) and (28)):** tw [tkw], sw [skw], dw [dgw], bw [bg], pw [pk], fw [fk], mw [mŋ], nw [nŋw]; rw [ɾgw] or **[gw] with the r deleted** (*kurwaara* [kugwaːra]); b+y [vzɟ] (*vy* contains a z); m+y [mɲ]; the rhotic varies [r~ɾ~ɽ~l].

**Changes (bi-kirundi 0.12.0):** `cluster-pronunciation` → **`high`**, rewritten with the full list. **Correction:** mw is [mŋ], not "[my] or [mg]" as first recorded from the FSI synopsis. New listener confusion rw ~ gw (`medium`). The rw/sw/tw/mw/vy confusions keep `medium` under the writing-attestation policy, now with Kochetov as their pronunciation source.

**Tests:** 135 pass.

## 2026-11-09 — Incident (DR-5): CENI ethnicity column exposed while checking a layout

**What happened:** to verify the name layout of a CENI 2025 candidate list (Bujumbura, deputies), Claude downloaded the PDF to `~/namebridge-ref/ceni/`, converted it to text on disk, and printed its first ~20 lines into the Claude Code session. Those lines include the list's **"Ethnie" column** for about ten candidates. This breaks DR-1.7 ("never written to disk"; drop on read).

**Contain:** the PDF and the text file were deleted minutes later (`rm -rf ~/namebridge-ref/ceni`). Nothing was committed: no ethnicity value is in the repo, the packs or the graph (the commit that follows contains only the layout facts: column order, capitals).

**Assess:** the data is public (published by CENI) and concerns adult political candidates, not refugees or minors. It remains in the transcript of this session (sent to the AI provider as part of the conversation). Harm judged low; the breach is of our own rule, not of a confidentiality duty.

**Notify:** DR-5 step 4 (inform the professor) **waived by the user** on 9 Nov 2026: nobody accessed the exposed commit in the hour it was public, the data was a public official list, and the history has been rewritten. No GitHub purge requested.

**Second finding, same incident:** a commit pushed on 9 Nov 2026 (since rewritten) put **one candidate's real full name**, copied from the list as a layout example, into a bi-kirundi source note and the graph (DR-1.1, DR-1.4). Removed, and **history rewritten** with the user's approval (DR-5 step 2): the two commits of this work were squashed into one that never contains the name, and pushed with `--force-with-lease`. GitHub may keep the old commit reachable by its hash for a while; asking GitHub support to purge it is optional. Given names copied from the same rows were also removed.

**Learn:** new procedure in DR-1.7: inspect such files by column headers only, never dump text or rows to the terminal, a file or an AI session. DR-1 numbering fixed (two items were numbered 7).

## 2026-11-09 — Batch 3 (part 1): Rwanda's Law 71/2024 read; CENI layout corrected

**Rwanda, Law No 71/2024 governing persons and family** (Official Gazette n° Special of 30/07/2024), English text read (arts 2, 36–43):
- art. 2(p): a **surname** "may be a family name shared by descendants of the same family, or any specific name, or both". This resolves the rw-kiny `structure-father-element` dispute (The New Times 2026 vs HRW 1999): both practices are legal, so the accounts describe different families. Entry rewritten, `high`; the benchmark keeps the varied parameter q. `relationship_implications.surname_agreement` changed from `disputed` to `context-dependent`.
- art. 36(2): in administrative documents the **family name is placed first**, or the document is invalid. `order-surname-first-uppercase` → `high` (order now a legal rule; capitals remain library practice).
- arts 37–39: legal name = birth record; parents choose freely; a child **cannot bear only all** of a parent's or sibling's names. `structure-law-71-2024` → `high`, article text replacing the summary.
- art. 40: marriage does not change a name, but **a spouse may add the other's surname** before the civil registrar; a **religious vow name** may be added to the usual name. Two new structures (`high`).
- arts 42–43: change of name by the Minister, effective when recorded in the birth register; **documents under the former name remain valid**. New failure mode `documents-under-former-name` (relevant to `NAME_CHANGE.md`).

**CENI layout correction (bi-kirundi 0.13.0):** the candidate lists have separate **Nom** and **Prénoms** columns, **both entirely in capitals**. The earlier entries (surname in capitals, given names in lower case) were wrong; corrected and raised to `high`. The lists also confirm the structure Kirundi surname + Christian given name (`structure-kirundi-first-then-given` → `high`); `structure-no-precolonial-family-name` → `high` with Simbananiye (2005) as a second source.

`GATE_EXAMPLES.md` example 1 ("NSHIMIRIMANA Belyse") is an invented **case-database** record, not a CENI list, so it is left as is.

Packs: rw-kiny 0.10.0, bi-kirundi 0.13.0. **Tests:** see commit.

## 2026-11-09 — Batch 3 (part 2): Kirundi dictionary, DRC Family Code, Swahili textbook

**Cox (1969, rev. 2023), Kirundi-English dictionary:** "child (of) mwene", "son (of) mwene" → `structure-mwene-filiation` **high** (second source after Simbananiye). New: **Nyirababiri** "mother of twins", **Sebabiri** "father of twins": titles, not names (new structure + failure mode `title-read-as-name`).

**Birth-order names:** second source, the University of Burundi paper already cited for bi-kirundi (server unreachable today; passage confirmed from the search index): "Nyandwi, the seventh child; Minani, the eighth child; Nyabenda, the ninth child". It spells the ninth-child name **Nyabenda**, Simbananiye **Nyawenda**: both recorded as variants; entry → **high**.

**DRC Family Code** (Loi 87-010 of 1987, amended by Loi 16/008 of 2016; consolidated text on Leganet), arts 56–67 read directly. The pack already held arts 56, 57, 62 and 63–64 at `high`. New: **art. 60**, a child with no known parents gets a **registrar-assigned name**, changeable until age five (structure + failure mode `assigned-foundling-name`: for such children matching must rest on non-name evidence); **art. 59**, a father recognised later may **add** an element (failure mode `name-element-added-later`). Arts 56/57/61/64 back `order-no-traditional-surname` and `order-foreign-forms` → **high**. Art. 66 confirms that court name changes are published in the *Journal officiel* (the subject of gate G8).

**Also:** `structure-dual-origin` → high (Radio-Canada 2020 on authenticité, plus art. 58); `order-mama-x` → high with a second academic source (Wawire 2025, Baylor University open Swahili textbook: Mama/Baba as respectful titles, and "Mama Juma" for Juma's mother).

**Kept below high, with reasons:** rw-kiny gendered prefixes (Kimenyi 1978 only); `order-teknonym` (Rwanda-specific only for in-laws); bi-kirundi `order-aggregators-swap` (one observation of a non-authoritative site); mission spellings (`hypothesis`, Mioni not obtainable).

Packs: bi-kirundi 0.14.0, cd-swc-ln 0.8.0. Totals: **high 106**, medium 32, low 7, hypothesis 7, disputed 6, unknown 1. **Tests:** 135 pass.

## 2026-11-09 — Week 4 item 4: DRC naming profile from published aggregates (no raw data)

**Approach (safer than the plan):** the CongoNames corpus is not distributed as a dataset; reproducing it means crawling the DRC Ministry's exam-result PDFs (8 million names, mostly of minors). The authors, however, publish **aggregate tables** in their repository (`reports/name_analysis/*.csv`). The profile was built **from those aggregates only**: no individual record was downloaded or read. Two published tables that list **full names** (`normalized_duplicate_names`, `unusual_names`) were identified from their headers and **deleted unread** (DR-1). The repository declares no licence; the paper (MDPI *Data*) is CC BY 4.0, and the profile holds statistical facts with attribution.

**Profile** `namebridge/data/profiles/cd-congonames-2026.1.json` (script `scripts/build_profile_congonames.py`; source commit and file checksums recorded): 8,053,983 records, 2008–2023, 12 provinces. Token count: 3 tokens 78.5%, 2 tokens 17.6%, 4 tokens 3.5%; median 21 characters; 76% of distinct full names occur once. Top-50 first and last tokens by sex (smallest count 9,793), n-grams, letters, province and year distributions. No ethnicity, clan or religion pattern.

**Findings used in cd-swc-ln 0.9.0:**
- New order rule (high): exam lists write **nom, postnom, prénom** (Bantu first tokens, Christian last tokens).
- Attested variant sets among the 50 most frequent first tokens: **ngoy / ngoyi / ngoie** and **mwamba / muamba** (recorded as `proposed` variant pairs in the profile; evidence added to `lingala-spelling-vacillates`).
- **tsh** is a top-50 trigram of the Bantu name parts (370,097): the batch-1 place-name finding holds for personal names.
- New failure mode: compound given names split or joined ("dieu" is a frequent final token; interpretation of an aggregate).
- Diacritics in only 0.09% of names: supports folding.

**Limits:** exam candidates (adolescents and young adults), not older adults or refugees; only the top 50 elements per position are published, so rare-name slots will be filled by invented elements built from the n-grams (as planned). *dj*, *ou* and *gn* are not in the published top-50 n-grams, so nothing is concluded about them.

**Bug found and fixed (guard):** the ethnicity field guard matched the stem "tribu" inside **dis-tribu-tion** and **at-tribu-te**, rejecting the profile's `token_count_distribution`. Benign words are now removed before the stem search; tests in both directions (`test_guard.py`), plus guard tests for profiles (`test_profiles.py`: sources, counts ≥ 5, single-token elements, no forbidden fields). **Tests:** 141 pass.

**Open for the user (protocol change):** the copy test (BENCHMARK_PROTOCOL §2.4, DR-1.2 step 3) assumes the raw list is held; with aggregates only it cannot be run as written. Proposed replacement: since the generator recombines published top-frequency elements and invents rare ones, measure instead the share of generated full names built only from top-50 elements, and keep no list of real full names at all.

**Still to do in item 4:** Rwanda (NESA lists) and Burundi (NESA elements weighted by CENI frequencies). No published aggregates are known for these; they would need local processing of raw lists under DR-1.

## 2026-11-09 — Copy-test change approved; Rwanda naming profile from NISR (no raw data)

**User's decisions:** (1) the copy-test change is **approved** (BENCHMARK_PROTOCOL §2.4 realism check 2 rewritten: with aggregate-only profiles, measure the share of synthetic full names built only from top-frequency elements; the original test still applies to any profile built from a raw list). DATA_RULES DR-1.2 now says **published aggregates first**. (2) For Rwanda and Burundi, **look for published aggregates before processing any raw list** (option B).

**Rwanda: found.** The National Institute of Statistics of Rwanda publishes, in each *Rwanda Vital Statistics Report*, an annex "Top 20 most preferred babies' surnames by sex" from the CRVS system: **2024** (Annex 1) and **2025** (Annex 2). Profile `data/profiles/rw-nisr-2026.1.json` (script `scripts/build_profile_nisr.py`, report checksums recorded): 4 lists of 20 Kinyarwanda names with counts (largest: ISHIMWE, male, 8,407 in 2025; INEZA, female, 8,216), plus births registered (341,029 in 2024; 356,838 in 2025).

**Findings:** most top names are **unisex** (failure mode `kinyarwanda-names-unisex`); names sharing a root are **distinct names** (Ishimwe/Ashimwe/Nishimwe, Iganze/Aganze, Mpano/Impano; failure mode `same-root-different-names`); none of the top names uses the gendered prefixes nyira-/muka-, which therefore mark older names (note on the prefix entries; they stay `medium`). rw-kiny 0.11.0.

**Data quality, kept as published:** the same name appears twice in one column in both years (e.g. female INEZA ranks 1 and 11 in 2024). An earlier copy of the 2025 report (`alpha.statistics.gov.rw`) prints the 2024 figures under the 2025 title; the final report is used.

**Limits:** newborns of 2024–2025, not the refugees' generation; Kinyarwanda names only, no Christian given names. Older cohorts would need other sources (e.g. NESA exam lists, raw).

**Burundi: no published aggregates found.** INSBU (formerly ISTEEBU) publishes no name frequencies; Geneanet and Forebears are aggregators, allowed only as a cross-check (G6). Decision needed (see the user).

**Tests:** 141 pass.

## 2026-11-09 — Burundi option (i): derived profile, and why it is not enough

**User's decision:** option (i) now, then option (ii).

**(i) Derived profile** `data/profiles/bi-derived-2026.1.json` (script `scripts/build_profile_bi_derived.py`; confidence **medium**, marked DERIVED): the 80 entries of `rw-nisr-2026.1` converted with the bi-kirundi rw→rn rules (cy→c, jy→j, shy→sh, by→vy). Only 3 forms change: byiringiro→vyiringiro, byishimo→vyishimo, izibyose→izivyose.

**Cross-check (G6: aggregator as a check only):** Forebears.io, top 48 Burundian surnames (read 9 Nov; only overlap figures stored, the table is not copied). **3 of 34** distinct derived names are in it (irakoze, kwizera, mugisha): **8.8%**. The derived profile misses the most frequent names of the older population (theophoric *-imana* names, Nda-/Ni- forms such as Nkurunziza, Ndayishimiye, Manirakiza). This quantifies the generational bias already noted: newborns of 2024–2025 are not the refugees' generation. The aggregator also lists Christian names as surnames (Jean, Eric, Innocent), consistent with `order-aggregators-swap`.

**Consequence:** real Burundian frequencies are needed → option (ii), CENI 2025 lists under DR-1 (next).

## 2026-11-09 — Burundi option (ii): naming profile from CENI 2025 lists (raw, deleted same session)

**User's decision:** process the raw CENI lists in one session, delete them immediately, and use the new copy test (BENCHMARK_PROTOCOL §2.4 updated: the original copy test is dropped for raw-list profiles).

**Procedure (DR-1.2, DR-1.7):** the five 2025 deputy-candidate lists (Bujumbura, Butanyerera, Buhumuza, Burunga, Gitega; checksums in the profile) were downloaded to `~/namebridge-ref/ceni/`. The parser (`scripts/build_profile_ceni.py`) reads the text **in memory**, matches the ethnicity column as an anonymous token that is **never stored, counted or printed**, does not keep residence, and **prints no row**. Before writing it, the row layout was checked only through anonymised shapes (letters → A, digits → 9). Rows containing any 1–2-letter token were dropped unseen (a shifted row could carry the ethnicity code into a name field). **The PDFs were deleted in the same session.**

**Profile** `data/profiles/bi-ceni-2026.1.json`: 2,294 rows parsed, 184 rejected as malformed (scan errors), 61 dropped by the short-token safeguard. Births mostly 1960s–1990s (the refugees' generation). 96 noms and 123 prénoms seen 5+ times, by sex and (noms) by birth decade. 93% of candidates have a single given name. Population caveat: party candidates (more urban, schooled, male).

**Validation:** 34 of the 48 most frequent CENI noms (71%) are in the Forebears top list; the derived profile reached 8.8%. Two independent sources agree on adult Burundian names. `bi-derived-2026.1` lowered to `low` and kept only for recently born children.

**Incident addendum:** while locating the files, a web search returned snippets of these lists, including the ethnicity column, into the session (search engines index the PDF text). Same public data; noted under the DR-5 entry's lesson: **no content searches on lists that hold sensitive columns**; locate such files by their known URL pattern instead.

**Week 4 item 4 is complete:** DRC (published aggregates), Rwanda (NISR published tables, newborns), Burundi (CENI, adults; derived profile for children). **Tests:** 141 pass.

## 2026-11-09 — Rwanda adult naming profile from NEC lists (raw, deleted same session)

**User's request:** do for Rwanda what was done for Burundi, to cover the refugees' generation (the NISR profile covers only newborns).

**Source:** National Electoral Commission (NEC), final lists of district-council candidates, published 31 Oct 2026, one PDF per province (North, South, East, West; Kigali not in this set). Located from the NEC news page by link, without content searches. Columns: district, seat category (Rusange / 30% women's seats), names, sex, approval mark; **no ethnicity and no date of birth**. Only headers and anonymised shapes were inspected before parsing.

**Procedure:** `scripts/build_profile_nec.py`, in memory, no row printed, district and category not kept per person, elements seen 5+ times only; **PDFs deleted in the same session**. 1,163 rows parsed, 2 rejected (digital PDFs, not scans).

**Profile** `data/profiles/rw-nec-2026.1.json`: 2 names 77%, 3 names 20%, 4+ 3%. Order: **Kinyarwanda name first, Christian name last** (most frequent first elements nshimiyimana, uwamahoro, ingabire; last elements emmanuel, claude, rose), matching Law 71/2024 art. 36(2). Only 2 newborn names (byiringiro, ishimwe) occur among adult elements: the generational shift seen in Burundi holds in Rwanda.

**Pack changes (rw-kiny 0.12.0):** gendered prefixes → **high** (nyira-, muka- all women, 17/17; munya- all men, 5/5; small sample, agrees with Kimenyi 1978; still generation only, never inference); NEC evidence added to the surname-first order rule; new failure mode `compound-given-name-split` (vianney, baptiste, bosco, dieu as separate elements).

**Limits:** no birth years (no cohort split), four provinces, candidates (more schooled, engaged); 30% seats reserved for women affect the sex ratio. **Tests:** 141 pass.

## 2026-11-09 — Burundian children's names: search closed, option 1 kept

**User's decision:** try to find real data on Burundian children's names (option 2); if none, keep the low-confidence derived profile (option 1).

**Search (official sites browsed by link, no content searches, to avoid pulling minors' names into the session):** `mineduc.gov.bi` shows "UNDER CONSTRUCTION"; `mesrs.gov.bi` has notices and press texts about the 2026 entrance exam to the schools of excellence, the 2020 national certification exam and the university "poles of excellence", with **no attached lists**. One location search found only a **private per-school lookup service** for exam results, not a public list; not used (DR-1 covers public lists; harvesting minors' records from a lookup interface is excluded).

**Outcome: option 1.** `bi-derived-2026.1` stays `low`, now with a `children_gap` note. In the benchmark, results for **Burundian children** are reported separately and flagged as resting on this derived profile. Adults use `bi-ceni-2026.1`.

**Also evaluated and rejected (user's suggestion, 9 Nov 2026):** Behind the Name, "Names in Burundi" (a name-meaning dictionary: no counts or ranking; includes English-language African names such as Gift, Memory, Godwin that the site itself attributes to Malawi, Zambia or Kenya, against CENI's francophone Jean/Marie/Eric) and Kabalarians, "Top 100 Authentic Burundian Names" (a numerology society's curated list: no counts, no method, mixes ordinary names with kings and presidents). Neither gives frequencies for a defined population, so neither can build or correct a profile; at most pointers. Option 1 stands for Burundian children.

**Also evaluated (user's suggestion):** FunTimes Magazine, "What Burundi's Naming Traditions Teach the Diaspora About Identity" (https://funtimesmagazine.com/what-burundis-naming-traditions-teach-the-diaspora-about-identity/). Secondary: it relies on the 2025 University of Burundi study already cited (birth-order names) and on Forebears (aggregator, G6 cross-check only) for "common modern forenames"; no counts by age, so it does not fill the Burundian children gap. One new pointer via the University of Burundi study: gender-marking name roots, Gahungu/Buhungu for boys and Gakobwa/Kigeme for girls (Gahungu "little boy" also in Simbananiye 2005); a candidate bi-kirundi generation-only rule at `medium` if the user wants it.

**Gender-marking Kirundi roots added (bi-kirundi 0.15.0; user left the choice to Claude):** `root-hungu-masculine` (**high**: Cox *umuhūngu* "boy"; Simbananiye 2005 p. 171, Gahungu "cannot be given to a girl"; CENI profile: -hungu names all male, 9/9) and `root-kobwa-feminine` (**medium**: Cox *umukōbwa* "girl"; use in names only second-hand). Kigeme not included (no primary source). Both generation-only, never inference.

## 2026-11-09 — Week 4 item 3: name normalisation module (the "ICU set-up")

**Module** `namebridge/src/namebridge/normalize.py` (CONCEPT-IDEA §5.4): `forms(name)` keeps the **original** exactly and returns parallel forms, never one canonical string: `nfc` (Unicode NFC), `preserving` (case-folded, accents and tone marks kept), `folded` (accents and tone marks removed; ŵ→w, ɛ→e, ɔ→o, ŋ→ng and other letters without decomposition mapped; apostrophes and hyphens as word breaks), `variants` (joined forms of hyphenated/apostrophe names, e.g. "jeanmarie vianney", "nuko"; forms without the particles *mwene* and *wa*) and a **`path`** logging every step that changed the name. 9 tests (NFC equality of composed/decomposed spellings, idempotence, ordered path, empty path for unchanged names).

**Decision: standard library, not ICU.** Every name in the corridor is in Latin script, so ICU's script transliterators are not needed; the part of ICU that matters here is Unicode normalisation, which Python's `unicodedata` implements. No new dependency (the package stays stdlib-only).

**Bug found and fixed, with an audit for the same class:** the place-name fold (`resolve_place.fold`) converted to ASCII **dropping** any letter without a Unicode decomposition: ɛ, ɔ and ŋ (Lingala) vanished, so "Mɛsɛ" became "ms". The audit found the same code in `crosspack._slug`, which builds node ids for Christian-name forms: two different forms could have received the same id. Both now use `namebridge.normalize`; regression tests added in `test_resolve_place.py` and `test_crosspack.py`. Reloading the graph changed **no** id (no current form contained those letters), so the bug had not yet corrupted data.

**Week 4:** items 1 (closed), 3 and 4 done; item 2 (16 secondary DRC towns) optional and not done. **Tests:** 152 pass.

## 2026-11-09 — Week 5 started (ahead of schedule): Christian names from open Bible translations

**Gates checked:** G7 (closed) no longer blocks the first public release; G8 (open) blocks only name-change notices; G4 (soft) affects week 6. Week 5 may proceed.

**Target re-read:** CONCEPT-IDEA §10 phase 1 asks for **2,000–10,000 _name_ relationships**; the 1,136 place edges do not count. Before this work the graph held **45** name edges. **Wikidata** (listed as a candidate in the week 5 plan) is a wiki and is excluded as a source under the "Wikipedia is not a source" rule (pointer only).

**Method:** each Bible book named after a person has a fixed id (JHN, MAT, RUT …), so a translation's running header (USFM `\h`) gives that person's name in that language with no guessing. Five open translations from ebible.org: French Louis Segond 1910 and English WEB (public domain), Swahili ULB (Door43), Lingala and Chichewa (Biblica) (CC BY-SA 4.0; only individual names are taken, which are facts, so the dataset stays CC BY 4.0 with attribution). Kinyarwanda forms from the first-chapter headings of Bibiliya Yera (already cited); Timoteyo from Ibyakozwe 16:1. Kirundi and Kinyarwanda are not on ebible.org or Door43; Kirundi stays limited to the four Gospel names (gap). Script: `scripts/build_crosspack_bible.py`.

**Result (christian-names 0.5.0):** 37 concepts (26 new: Samuel, Esther, Daniel, Jérémie, Josué, Ruth, Timothée …), 163 forms added, 35 existing forms given a second source. **Name edges: 45 → 161.**

**Bug found and fixed:** after the 9 Nov folding fix, forms that differ only by accents (Joël / Joel, Philémon / Philemon) got the same node id and the loader produced duplicate edges. Such forms now stay separate nodes, the later one with a short stable suffix; a test covers it, and no existing node id changed (checked against the previous graph). **Tests:** 153 pass.

**New soft gate G9 (size of the name corpus):** projection with attested sources only is about 700–1,000 name relationships, below §10's 2,000 minimum; sources and estimates: biblical names beyond book titles (~200–300, statistical alignment, `proposed`), Kirundi↔Kinyarwanda pairs attested in both real profiles (~10–30), spelling variants attested in the profiles (~5–20), negative constraints (~10–20), name-part (`contains_morpheme`) edges (~300–500). Invented variants are not added, because they would create false matches. The professor decides whether to accept the shortfall for the semester; default: release v0.1 with the count stated.

**Attested relationships between name forms** (new dataset type and loader `namebridge.variants`; dataset `attested-variants-2026.1`): the profiles yielded far less than projected. Kirundi↔Kinyarwanda pairs attested in **both** countries' profiles: **0** (the profiles hold only frequent names, and those rarely contain by/vy, cy/c, jy/j, shy/sh; 11 forms are identical in both). Rule-explainable spelling variants: only in the DRC profile, **3 edges** (ngoyi→ngoy, ngoie→ngoyi, muamba→mwamba; `statistical`, 0.6). Negative constraints from NISR (names registered separately): **7 `not_equivalent_to` edges** (Ishimwe/Ashimwe/Nishimwe, Iganze/Aganze, Impano/Mpano, Ineza/Inezayimana, Ineza/Uwineza). Language `und` where the source gives a country but no language. G9 projection revised to about 600–900. Loader tests in `test_variants.py`.

## 2026-11-09 — Week 5: graph API

`namebridge.graph_api` (CONCEPT-IDEA §12 "graph API returning typed paths and confidence"): given a **name** (never a person; §12 excludes public reverse lookup of people), it normalises the query (`namebridge.normalize`, transform path returned), finds the matching forms accent-insensitively ("joel" finds Joel and Joël, which stay separate nodes), and walks equivalence-type edges, through NameConcept nodes where forms share a concept. Each variant has its best **path**: every step's relation, confidence, basis, review status and source; **path confidence = product** of the steps (conservative). **`not_equivalent_to` removes** a variant even when a path reaches it and is reported; `commonly_confused_with` is reported separately, never as a variant; deprecated edges are ignored; one-way edges are followed one way. Examples: Yohana → Jean, John, Yoane, Yohane (0.36, two steps); Ngoie → Ngoyi (0.6) → Ngoy (0.36); ISHIMWE → no variants, Ashimwe and Nishimwe not equivalent. 8 tests (`test_graph_api.py`). **Tests:** 164 pass.

## 2026-11-09 — Week 5: review workflow and source/licence register

**Review workflow** (`namebridge.review`): decisions (`reviewed`, `deprecated`, or back to `proposed`) go to an **append-only log** `data/reviews/reviews.jsonl` with reviewer, role (linguist, community_expert, investigator, data_steward), date and a required reason; the shared loader `merge` **replays the log on every reload**, so decisions survive rebuilding the graph. A generated edge can never be reviewed (schema); a deprecated edge stays in the graph for the record and is ignored by the graph API. `queue` lists proposed edges, strongest first. **No review has been recorded**: decisions come from people with a role, never from a script or an AI assistant (DR-1.5). 5 tests (`test_review.py`): invalid role or missing reason refused, unknown edge refused, decision survives a reload, deprecated edge hidden from the API, generated edge cannot be reviewed.

**Source and licence register** (`data/register/sources.json`, script `scripts/build_source_register.py`), built from the datasets' own source lists (splitting edge text is unreliable: some source names contain the "; " separator, which is how this was found). **60 sources**; licence **verified for 12** (ebible translations: public domain or CC BY-SA 4.0; HDX boundaries: CC BY-IGO; CongoNames: CC BY 4.0; CIA World Factbook, KJV, Louis Segond: public domain); the rest "not stated", used for facts only. **2 flagged** as third-party copies of copyrighted works (dokumen.pub for the Kirundi New Testament snippet; abisezerano.com for the Kinyarwanda Bible PDF), to be replaced by publisher or library sources. Guard test: every edge's source URL must be in the register. **Tests:** 170 pass.

## 2026-11-09 — Week 5: biblical names beyond book titles (count alignment, pre-screened)

**Method** (`scripts/align_bible_names.py`): for 26 people, a passage where they are the main character (Joseph: Genesis 37–50; Moses: Exodus 3–40 …); the English WEB seed is counted there, and in each translation (French, Swahili, Lingala, Chichewa; Kinyarwanda from the PDF segmented by chapter headings) a candidate must have a **similar count (±40%)** and a **similar spelling** (Jaro-Winkler ≥ 0.6 after j→y, ph→f, c→k, th→t, q→k). A first version with counts only picked wrong words (Gideon → "Madian", Samson → "Philistins", Rebekah → Lingala "Tango", Moses → "Ex"); the similarity criterion fixed most.

**Pre-screen by the author (not a review in the `namebridge.review` sense):** 9 results rejected and listed with reasons in `scripts/add_aligned_names.py` (Elisha fr/sw/ny "Il"/"Israeli"; Stephen fr "Joseph", ln "Isalaele"; Barnabas ln "Bayuda" = the Jews; Silas fr "Juifs"; Cornelius ln "Molimo" = spirit; Elijah ln "Elize", ambiguous with Elisha). Full table kept for reviewers: `data/crosspack/reports/bible-alignment-2026-11-09.json`.

**Result (christian-names 0.6.0):** 123 forms added (basis **statistical**, confidence **0.4**, proposed, with counts and similarity in each form's `evidence`), 62 concepts (Joseph, Moïse, David, Abraham, Sara, Isaac, Rebecca, Jacob, Rachel, Benjamin, Noé, Gédéon, Débora, Samson, Élie, Élisée, Salomon, Jonathan, Naomi, Aaron, Étienne, Barnabas, Silas, Lazare, Marthe, Corneille). The cross-pack loader now accepts a per-form basis and confidence (merged forms keep the strongest). **Tests:** 170 pass.

## 2026-11-09 — Week 5: name parts (contains_morpheme)

`scripts/build_morphemes.py` → `data/variants/morphemes-2026.1.json` (the variants loader now also builds Morpheme nodes, with a meaning). Only parts with a **sourced meaning**: *-imana* "God" (Simbananiye 2005; Cox), *nyira-*, *muka-*, *munya-* (Kimenyi 1978), *-hungu* "boy" (Cox). Names: elements seen 5+ times in the CENI, NEC and NISR profiles. **42 edges**: 37 names ending in -imana (Kirundi 25, Kinyarwanda 12), Nyiraneza, Mukamana, Mukandayisenga, Munyaneza, Gahungu; checked by listing. Basis **generated** (mechanical segmentation), so they can never be reviewed; they explain why names look alike (Nshimirimana / Nshimiyimana share -imana) and are not variants.

**Noted, not added:** *Ntakarutimana* and *Ntakirutimana* both occur 5+ times in the CENI profile; they may be forms of one name (ka/ki), but no source says so: a question for a linguist reviewer.

**Corpus count (G9):** name relationships now **299** (attested 168, statistical 89, generated 42). **Tests:** 170 pass.

## 2026-11-09 — Week 5: intake guide (draft)

`docs/INTAKE_GUIDE.md`: what to record and never record when taking a tracing request, derived from the packs, `DPIA.md` (d), DR-1/DR-4 and `NAME_CHANGE.md`. Sections: never record (ethnicity, clan, tribe, religion; biometrics; enquirer contacts) and never infer (sex from a name; credibility from names); before you start (language, who writes, chosen names); the person's names by origin (DRC nom/postnom/prénom with prénom last in official lists; Rwanda and Burundi local name + Christian name), compound Christian names, names meaning "no name"; **children** (may not know or say parents' names, "Mama X" read two ways, may withhold their own name, r→l and syllable loss, registrar-assigned names for foundlings); **who wrote the name** (`written_by`, `recorded_by_convention`; French, Chichewa and Kinyarwanda writing habits); relatives (mwene, twin-parent titles, a wife's name taboo, added spouse names, birth-order names, relationships as reported); places as named at the time; protected cases and former names; a field checklist mapped to the case-schema fields. **Status: draft, not tested with caseworkers or communities** (needs a partner and ethics review, phase 3).

Guard test `test_intake_guide.py`: every pack rule cited in the guide (27 ids) must exist; checked to fail on a wrong id. Also fixed a stale reference created on 9 Nov: the timetable cited DR-1.7 for "names a person chooses to give", which is DR-1.8 since the renumbering (the other DR-1.7 references mean the ethnicity rule and are correct). **Tests:** 171 pass.

## 2026-11-09 — Week 5: ambiguous paths; a book-title error found by them

**Ambiguous paths** (graph API): a query that matches forms of more than one concept is flagged (`ambiguous_between`), and each variant names the concept it came through (`via_concept`). In the current graph one form is ambiguous: **Yakobo** (Swahili, Chichewa, Kinyarwanda) is both James/Jacques (concept iakobos) and Jacob (concept yaakov), which are distinct names in French; a search for "Yakobo" now shows Jacques and Jacob as **alternatives**, not as variants of each other. 2 tests.

**Error found through it and fixed:** the Swahili ULB running header for the Letter of James is "**Waraka wa Yakobo**" ("Letter of James"), and the book-title extraction had stored that phrase as a name form. Corrected to *Yakobo* (christian-names 0.6.1); the build script now strips title prefixes (waraka wa, barua ya, kitabu cha, lettre de, épître de, epistle of, book of); regression test: no Christian-name form may contain a title word or more than two words. The Lingala headers *Jake* (James) and *Jide* (Jude) are the forms that Bible uses and are kept. **Tests:** 174 pass.

## 2026-11-09 — Open items 1–5 from weeks 4–5 (user: attack all, fewest tokens)

1. **Kinyarwanda 2014 orthography:** the ministerial order is not online (RwandaLII search empty; the New Times article loads its text by script). The detailed source is **Niyomugabo & Uwizeyimana (2017), *Language Policy* 17(3): 307–318, doi:10.1007/s10993-016-9427-x**, an electronic Springer journal reachable with the user's NYU access (unlike the print-only books). **Waiting on the user's download.**
2. **Confidence batch 4 (cd-swc-ln 0.9.1):** 3 entries raised to high where APiCS survey 60 (Meeuwis; Oxford University Press atlas) states a fact about **writing**: Lingala open vowels unwritten; e/ɛ and o/u written alike. Kept medium with a note: Swahili orthography and prenasals (the FSI Swahili course is a 588-page scan without text; no other open grammar found); the UN 1533 alias entries (real but small sample, kept as class R outside the repo).
3. **Flagged sources:** not replaceable online. Kirundi (dokumen.pub snippet): Cox's dictionary lacks the Gospel names and bible.com blocks scripts; the four forms (Matayo, Mariko, Luka, Yohana) are spelled the same in Kinyarwanda and Swahili with other sources, so no edge depends on it; the official source is the Société Biblique du Burundi's *Bibiliya Yera* (2015, also in its app). Kinyarwanda PDF: re-described as the **Grace Geeks digital edition** of *Bibiliya Yera* (stated on its first page); authorisation by the Bible Society of Rwanda unverified. Register updated.
4. **Children's speech in Kinyarwanda, Kirundi, Chichewa:** none found. The international index of speech-acquisition studies (McLeod 2024, Charles Sturt University) lists Swahili (Gangji et al.) and nothing for these languages or Lingala: the gap is in the literature, not in our search. The benchmark keeps child errors as a varied parameter for these languages, using the Swahili patterns as `hypothesis`.
5. **DRC secondary towns:** HDX still blocks scripted downloads (202, empty); needs the user to download `cod-ab-cod` again (optional). **Non-biblical given names** (Claude, Eric, Aline, Désiré; nicknames such as Jeannot): not added. They are written in their French form across the corridor (CENI, NEC and CongoNames top lists), and no open source of their other-language forms or nicknames was found; a wiki would be the only source.

## 2026-11-09 — The two user downloads: 2014 orthography and DRC secondary towns

**Niyomugabo & Uwizeyimana (2018), *Language Policy* 17(3): 307–318** (copy via the user, NYU), Table 1: the 2014 changes (ministerial instructions No. 001/2014 of 08/10/2014; Official Gazette no 41 bis of 13/10/2014) are **nc, nsh → nsh**; **ncw, nshw → nshw**; **nts, ns → ns** (intsinzi → insinzi, creating homographs); **(n)jy, (n)cy, (n)g, (n)k before i/e → g, k**; the negation **nta** joined to verbs, apart from other words; *ku wa* in dates as two words. After public resistance the Minister **promised to cancel** the instructions (p. 312); whether they were formally cancelled is not documented, so old and new spellings coexist. rw-kiny 0.13.0: `orthography-2014` from `unknown` to **high** with the list; new writer convention (nc/nsh); new failure mode `orthography-2014-forms` (compare both; nts/ns can merge different words). This closes open item 2 and gives week 5's "2014 spelling forms" their source.

**DRC secondary capitals** (user's download of the RGC file; read with the standard library, no new dependency): the 16 capitals of `adm_p_lvl` 2 (Likasi, Mbanza Ngungu, Basankusu, Bulungu, Mwene Ditu, Tshela, Masisi, Walikale …) added as towns `located_in` their level-2 unit, matched by **pcode** (places 0.13.3). Two did not match because the 14 Kivu territories loaded on 5 Nov from OCHA had **no pcode recorded**: the pcodes were filled from the RGC level-2 sheet (unique name matches, none ambiguous) and the two towns linked. Open item 5 closed. **Tests:** 174 pass.

## 2026-11-09 — Letter variation in names (user's question) and its cross-check

**Question (user):** do names vary by an extra letter (Jessica / Jessicah) or a different letter for the same sound (Mariah / Maryah)? Then cross-check our system. **User's observation:** families add or change letters because they find it pretty, with no pattern, so every one-letter variation must be considered.

**Analysis of all real material** (4 profiles' aggregates and the 62 Christian-name concepts): the most frequent patterns are a **final vowel added** (11 pairs: Daniel/Danieli, David/Davidi), a **glide y between vowels** (11: Danieli/Daniyeli, Hosea/Hoseya), a **final e** (9: David/Davide; but also François/Françoise), a **silent h** (12: Sara/Sarah, Ester/Esther, Marte/Marthe), an **epenthetic vowel** (Abrahamu/Aburahamu, Ezra/Ezira), **doubled letters** (Hagai/Haggai, Jeanette/Jeannette), w/u, j/y, s/z, k/c, sh/ch. Pure *i/y* swaps appear only in the DRC data (Ngoie/Ngoyi).

**Cross-check:** the graph links the biblical pairs through their concepts; normalisation equates none of them (by design: it never collapses forms); Jaro-Winkler is 0.88–0.98 for all, so similarity finds them, **including pairs that are different names**: François/Françoise 0.98, Justin/Justine 0.97 (each given to one sex only in the CongoNames, CENI and NEC profiles), Ishimwe/Nishimwe 0.96. Open questions for a linguist: Nzeyimana/Nizeyimana, Nimbona/Nimubona.

**Changes:** three sourced pattern rules in all three packs (`foreign-name-final-vowel`, `foreign-name-epenthetic-vowel`, `foreign-name-glide-between-vowels`; high, attested across translations, with Nimbona & Simon §3.3 for Kirundi open syllables and the IJLRHSS loanword study for Kinyarwanda); French-writer conventions for silent h and double letters; *i/y* in French-form names as `hypothesis` (rw, bi); failure mode `french-gender-pair-merged`; **4 negative constraints** (Françoise/François, Justine/Justin, Jeanne/Jean, Claudine/Claude) from sex counts in the profiles (bi-kirundi 0.16, rw-kiny 0.14, cd-swc-ln 0.10, attested-variants 0.2). **Design rule (user):** retrieval tolerates any one-letter edit (two for long names); sourced patterns cost less than arbitrary edits; negative constraints block; names never confirm alone. **Benchmark:** four new error types (foreign-name adaptation, silent and double letters, **free variation** at a varied rate, hard negatives one letter apart). G9 note added to `DECISIONS_OPEN.md`: the edge count understates coverage. **Tests:** 174 pass.

## 2026-11-09 — Correction (user): negative constraints flag, they never hide a candidate

**User's decision:** the purpose of the dictionary is to find people **through** variations, because the person searching may not remember how the name is written; the check must cross all possibilities and list every variation and every person who fits. The earlier wording ("negative constraints block forms that look alike") would have removed François from a search for Françoise, a silent miss, which G4 weighs 10 times worse than an extra candidate.

**Change:** the graph API no longer removes anything. It returns `variants` (forms of the same name) and **`also_check`**: names that look alike but are different (`not_equivalent_to`), and names commonly confused with the query, each with its reason, so they stay on the candidate list. The negative constraint now means only "do not count these as the same name; confirm with other evidence (age, place, relatives)". Docstring, tests (`test_graph_api.py`), README, the three packs' `french-gender-pair-merged` failure mode, the timetable and `DECISIONS_OPEN.md` updated. **Tests:** 174 pass.

## 2026-11-09 — Corpus: second batch of biblical names; G9 counted two ways

**User's question:** "only 299?" The 299 counted **stored edges**; the graph stores the forms of one name around a shared concept, so edges understate the linked **pairs** (7 forms of John = 7 edges, 21 pairs). Both measures now go to the professor in `DECISIONS_OPEN.md` (G9).

**Second alignment batch** (52 names: Adam, Abel, Cain, Lot, Ishmael, Esau, Laban, Leah, Dinah, Judah, Reuben, Ephraim, Manasseh, Miriam, Caleb, Rahab, Boaz, Hannah, Eli, Saul, Jesse, Goliath, Abigail, Absalom, Nathan, Joab, Abner, Rehoboam, Jeroboam, Ahab, Jezebel, Naaman, Hezekiah, Josiah, Mordecai, Haman, Zerubbabel, Nebuchadnezzar, Elizabeth, Nicodemus, Thomas, Philip, Andrew, Nathanael, Ananias, Apollos, Priscilla, Aquila, Felix, Festus, Zacchaeus, Dorcas), same method and pre-screen. Rejected and listed with reasons: Adam sw "Baada" ("after"); Ishmael sw and Josiah sw "Kisha" ("then"); Caleb ln/ny/rw ("Isalaele", "Malire", "Kandi" = "and"); Hannah ln "Nganga"; ambiguous results not written (Miriam fr "Marie", Zerubbabel rw "Zebedayo", Aquila ny); Naaman gave no reliable result. Notable real forms: Hannah → French *Anne*; Esau → *Ezawu*/*Esawu*; Joab → *Yoabu*/*Yowabu*. Report kept: `data/crosspack/reports/bible-alignment-2026-11-09-batch2.json`.

**Result (christian-names 0.7.0):** 276 forms added, 113 concepts. **Name edges 302 → 502; linked same-name pairs 403 → 731**; flagged different-but-similar pairs 11; shared-part pairs 367; 511 name forms. G9 projection revised to about 800–1,000 edges. Limit: names mentioned fewer than ~3 times in a passage (Lydia, Gabriel) cannot be aligned by counts. **Tests:** 174 pass.

## 2026-11-09 — Override: gate G8 (published name-change notices)

**Gate:** G8 (⛔, owner: the professor, with the HRPP if the professor wants IRB input). **Decision by the user:** "Yes, aggregate patterns only": court and gazette notices of legal name changes may be read for **what kinds of change occur**, under the same rules as the public name lists (DR-1.2: published aggregates first; otherwise processed in memory, no individual kept, raw text deleted the same session; DR-1.7 inspection procedure). **Reason:** the user's call on 9 Nov, after reading the analysis in `DECISIONS_OPEN.md`. **What may need redoing:** if the professor prefers an IRB opinion first (the option that was given), any work done from notices waits for or is redone after it. **Status:** nothing started; the notices matter only for the restricted name-change layer after week 7, which still needs the other G5 conditions (sourced pattern set, week 7 access controls, legal check). G8 removed from `DECISIONS_OPEN.md`; the professor should be informed.

**G9, student's proposal (9 Nov):** we are about a week ahead; the benchmark is built from the profiles and pack rules, not from the graph's size, so corpus research can continue in parallel with weeks 6–9 and graph v0.1 can be released in week 9 (already in the timetable), ending this semester. Estimated yield by 18 Dec: single-mention biblical names by verse alignment (+100–200 edges, lower confidence), Muslim names if the G5 legal check allows (+300–600; the largest source), Kirundi Christian-name forms if an official source is obtained (+50–100), reviews (quality). Added to `DECISIONS_OPEN.md` as the recommended option; the decision stays with the professor.

## 2026-11-16 — Professor decisions: G9 closed, G4 reframed as reverse stress testing

**Source:** the user's report of a conversation with the professor (received 16 Nov 2026; more decisions to follow).

**G9 closed (professor):** the student's proposal of 9 Nov. Corpus research continues in parallel with weeks 6–9; graph v0.1 is released and tagged in week 9 (14–18 Dec), with the count stated against CONCEPT-IDEA §10. Week 5 keeps its other work but does not release.

**G4 (still open, method changed):** the professor asked that the error targets come from **reverse stress testing** ("what result would be acceptable, because we are dealing with people's lives"), following the professor's teaching atlas, github.com/Ethical-Tech-CoLab/reverse-stress (read 16 Nov: README and `data.js`; concepts *outcome of concern*, *reverse stress testing*, *validation and the reverse→forward loop*; the atlas calls itself teaching material, not a validated tool, and its outputs conditional, not probabilities). Applied in `DECISIONS_OPEN.md`: five candidate unacceptable outcomes (U1 child to the wrong adult; U2 location to a non-relative; U3 silent missed reunion; U4 exposure of a person who changed their name; U5 an unmanageable review queue), each needing a tolerance; then failure paths in the synthetic world, controls on the worst slice, and a forward test. The tolerances are Claude's draft framing, **not decided**. The 26 Oct ratios stay as the default.

**Files touched:** `docs/TIMETABLE.md`, `docs/DECISIONS_OPEN.md`, `docs/BENCHMARK_PROTOCOL.md`.

**Open:** the tolerance for each outcome (professor and student); the sample size recalculated from them; G4 deadline still 23 Nov (week 6).

## 2026-11-16 — G4: what is "acceptable", worked out by reverse stress testing

**Correction to the entry above (user):** the professor gave no numbers. The professor asked us to study the atlas and elaborate what could be considered acceptable.

**Sources consulted:**
- Resilience Atlas (professor), README and `data.js` (35 concepts, engineering questions, limitations) — read 16 Nov. Used: critical function, outcome of concern at three severities, back-propagation through tiers, hidden concentration, reverse→forward loop, plan/absorb/recover/adapt.
- ICMP, "Large scale DNA identification" (FSI: Genetics 38, 2019) and *DNA Reports* — posterior ≥ 99.95% for a match report; three report bands; a match report is not an identification; "requisite prior". Search extracts only.
- "Use of prior odds for missing persons identifications" (Investigative Genetics 2011, PMC3146928) — threshold "set by policy"; posterior falls as the number of missing grows (Table 1). Read.
- van der Sijs et al. 2006 (JAMIA, PMID 16357358) — 49–96% of drug-safety alerts overridden. Abstract.
- Inter-Agency Guiding Principles on UASC (2004) — verification definition, from search extracts (ICRC and IOM PDFs would not fetch).

**Findings:** irreversible outcomes need rules, not thresholds; safeguards share evidence so their failure rates cannot be multiplied; precision depends on database size, so every target names a pool size; queue length limits recall. Draft tolerances at strict/middle/loose levels, all on the worst slice.

**Files touched:** `docs/G4_REVERSE_STRESS.md` (new), `docs/DECISIONS_OPEN.md`, `docs/TIMETABLE.md`.

**Open:** professor's choice of outcomes and levels (§7 of the paper); benchmark size recalculated per slice in week 6; no data on human verification failure in the corridor.

## 2026-11-16 — Professor decisions: who counts as a child; who reviews the graph

**Source:** the user's report of the conversation with the professor.

- **G4 question 4:** a child is anyone **under 18 at the time of the search** (the default). The benchmark's minors' slice is unchanged. G4 itself stays open (tolerances).
- **Reviewers:** the student reviews a **sample** of edges this semester, as `investigator`. Since the student is not a native speaker, an investigator review is a **source check** (both forms in the source, the relation supported, the licence right), not a linguistic judgment; procedure in `DATA_RULES.md` DR-1.5. New command `python -m namebridge.review sample` (stratified, fixed seed 20261116, generated and place edges excluded). Drawn once: 74 edges (attested variants 11 + 3, whole strata; Christian names 30 attested of 160, 30 statistical of 286), saved to `namebridge/data/reviews/sample-2026-11-16.json`. Zero errors in 30 → stratum error < 9.5% at 95% confidence; any error → 30 more from that stratum. A linguist review stays open for after the semester.

**Files touched:** `namebridge/src/namebridge/review.py`, `namebridge/tests/test_review.py` (175 tests pass), `docs/DATA_RULES.md`, `docs/DECISIONS_OPEN.md`, `docs/G4_REVERSE_STRESS.md`, `docs/TIMETABLE.md`.

## 2026-11-16 — Ntakarutimana and Ntakirutimana: one name or two? (user's request)

**Question** (from `DECISIONS_OPEN.md`, earlier put to a linguist; noted 9 Nov, line "Noted, not added"): are these two forms of one name?

**Sources consulted:**
- Cox, E. E. (1969, rev. M. Philipps 2023), *Kirundi-English dictionary* (local copy, `~/namebridge-ref/cox`): *nta* "1. no, 2. none"; *ku-ruta* "to surpass, to be better"; *iki-ntu (ibi-)* "thing, item" (class 7); *aka-ntu (utu-)* "little thing (from ikintu)" (class 12). Read 16 Nov.
- *Kinyarwanda and Kirundi Comparative Grammar* (Dunwoody Press, 2007), §3.2.7 and the quotation of Kimenyi (1980: 4) in ch. 3, via Tavily extract: classes 12/13 (*aka-/utu-*, both languages) are "primarily a derivational class"; nouns given these affixes acquire a diminutive meaning. Read 16 Nov.
- NameBridge profile `bi-ceni-2026.1` (aggregates of the CENI 2025 lists): *ntakarutimana* 10, *ntakirutimana* 5, as separate elements.
- *A Context-Based Approach to the Study of Names* (Kirundi names study with bearer interviews, researchpublish.com, PDF; author and year not read from the extract): two bearers of *Ntakarutimana* (Gitega, Mwaro) gloss it "Nothing is superior to God" and "God is so big and powerful". The study's informant list contains real people's names: **not recorded here** (DR-1.4).
- Pointers only, not used as sources: names.org and a university news item gloss *Ntakirutimana* "nothing is greater than God"; a wiki lists both as one surname (not a source, see the 5 Nov rule).

**Findings:**
- Structure: **Nta-ki-rut-Imana** = no + class 7 prefix (*ikintu* "thing") + surpass + God: "nothing surpasses God". **Nta-ka-rut-Imana** = the same with the class 12 prefix (*akantu* "little thing"): literally "no little thing surpasses God". The literal gloss of the *ka-* form is our analysis from the two grammar sources `[analysis, not attested as a gloss]`; bearers give both names the same meaning.
- So they are **two names built the same way, differing in a grammatical prefix**, not spellings of one name. Both are registered separately in Burundi (CENI). No source shows one person's name written both ways.
- **Recorded as** a flagged pair (`not_equivalent_to`, confidence 0.7, `proposed`), the same treatment as *Ishimwe/Nishimwe*: the graph API returns each under `also_check` ("different name that looks alike: keep as a candidate"), so neither is ever hidden. They are also one letter apart, so the any-one-edit retrieval rule finds them, and both already share the *imana* morpheme edge.
- **What a linguist could still settle:** whether speakers treat the *ka-* form as an emphatic or diminutive variant of the same name (which would argue for an equivalence edge), and whether clerks or listeners swap the two (which would add `commonly_confused_with`). Until then the flag is the safe choice: it keeps both candidates and asks for other evidence.

**Files touched:** `namebridge/data/variants/attested-variants-2026.1.json` (0.3.0; source `ceni-morphology`), graph rebuilt (1,655 edges, valid), `namebridge/data/register/sources.json` rebuilt (65 sources). The 16 Nov review sample is unchanged (drawn before this edge). 175 tests pass.

## 2026-11-30 — Override: Muslim names may advance (user decision; G5 condition 3 still open)

**Gate:** TIMETABLE week 4 item 8 and DECISIONS_OPEN "Legal check for Muslim names", blocked by G5 condition 3 (legal check of religion as sensitive data).
**Decision (user, 30 Nov):** advance the Muslim-name work. The user reports that the professor said, in conversation and not in writing, that he would suggest advancing if we approve the names and can call them back. Nothing is published yet.
**Conditions carried into the work:**
1. Names enter as spelling variants, tagged by language only. No religion label or attribute anywhere (`DATA_RULES.md` DR-1.6; `SCHEMA.md` rule 8).
2. Christian-to-Muslim substitutions stay out of the public graph. The restricted name-change layer is not built; its other G5 conditions still apply.
3. "Call back" means a `deprecated` review status (`review.py`), which the graph API ignores. It does not reach copies already published or released, or the git history. Nothing goes public (release, tag, or public graph) before the user decides.
4. G5 condition 3 (legal check) stays open. This override does not close it. The professor's written answer or a legal review is still needed before any release.
**What may need redoing:** if the legal check finds religion-linked names must stay out, these entries are deprecated and the v0.1 release note states the gap.
**Alert:** the user asked to be alerted when the work is finished so they can decide on publication.

## 2026-11-30 — Muslim names: primary-source check (option 3 chosen by user; no data added)

**Scope:** the three pairs in TIMETABLE item 8 (Hassan/Hasani, Fatima/Fatuma) and Juma. Option 3 chosen: no data change until a primary Swahili source supports the relation.
**Primary source checked:** Rechenbach et al. (1967), *Swahili-English Dictionary*, Catholic University of America Press (full text, local copy, 29,552 lines). Result:
- *Juma* appears as "jumaa, ijumaa: Friday" with "pr. n. masc." (a personal name). It is a day-of-birth name, not a variant of another name in the list: **dropped** from this change.
- *Fatuma* and *Fatima*: no headword. No entry links them.
- *Hasani* and *Hassan*: no headword. *hasanati* is cross-referenced to *hisani* ("kindness"), which is a different word.
**Secondary and weak sources, not sufficient:** Behind the Name (Fatuma "form of Fatima used East Africa", citing Ahmed 1999); Wiktionary (a wiki, pointer only); a children's-books site (Hasani as the Swahili form of Hassan; commercial); Hinnebusch & Mirza, *Swahili: A Foundation for Speaking, Reading, and Writing* (Fatuma and Hasani used as Swahili names in exercises, read via search snippet only, not the full text).
**Conclusion:** the 1967 dictionary does not attest the variant relations. No edge added. The pairs stay in TIMETABLE item 8 as open.
**Next primary sources to try:** a Swahili personal-name dictionary or a civil or electoral name list (aggregate only, DR-1), or a Swahili translation of a neutral text with the names as given names.
**Still open:** G5 condition 3 (legal check), and no publication before the user decides.

## 2026-11-30 — Muslim names: source inventory via Tavily (no data added)

**Request:** user asked for available sources (option 3). Searches run Nov 30; full texts read where the PDF could be downloaded.
**Read in full, not sufficient for the three pairs:**
- Lusekelo & Mtenga (2020), "Historicity of personal names in Tanzania: the case of the names in the Rombo-Chagga community", *Int. J. Modern Anthropology* 2(13): 100–121, open access (ata.org.tn). No Fatuma, Hasani or Hassan. Its names are grouped by religion ("Islamic name", "Christian name"); the groupings are not used in NameBridge (`DATA_RULES.md` DR-1.6).
- Buberwa, "Kiswahili Personal Names Selection in Tanzania: A Sociolinguistic Analysis", *Kiswahili* (Institute of Kiswahili Research, UDSM); full text downloaded (ajol 165997). No Fatuma, Hasani or Hassan. It discusses name selection, not variant relations.
**Read in full, useful for usage only:**
- Hamad (2015), "Gender construction and stereotyping in Zanzibar Kiswahili naming system", MA dissertation, University of Dodoma (repository.udom.ac.tz). It attests *Fatuma* as a Swahili female name and *Juma* as a male name. It also records that *Juma* takes the prefixes Bi-, Mwana- and Mwa- to form female names (*Bijuma*, *Mwanajuma*, *Mwajuma*). That is a Swahili derivation, not a link to Fatima or Hassan. It contains a family example with real names: not recorded here (DR-1.4).
**Found, not usable:**
- Rechenbach (1967) dictionary (already checked, no entries for the pairs).
- Textbook Hinnebusch & Mirza (1979/1998): attests Fatuma and Hasani as names in exercises. Only an unofficial PDF copy was found.
- IEBC Kenya voter register (2017), a public PDF with names of individual voters and an ethnicity column. Not used: it is personal data about named individuals and the rules forbid keeping it (DR-1; ethnicity banned).
- Behind the Name, Wiktionary, Namepedia, babynamespedia, and children's-name sites: commercial or wiki sources, pointers only.
**Not accessed:** the Hasani/Hassan pair has no primary source found. Kiswahili name dictionaries and civil name lists exist in principle, but none was found in open form via Tavily.
**Conclusion:** no source found so far attests the variant relation Fatima↔Fatuma or Hasan↔Hasani. The gate for item 8 stays as it was. Possible next: ask the user for library access to a Swahili personal-name dictionary, or for a linguist to check the two pairs.

## 2026-11-30 — Muslim names: open-access dictionary check (no data added)

**Checked in full text:**
- Madan (1903), *Swahili-English Dictionary*, Oxford Clarendon Press (archive.org, public domain). *Juma* only (the day name, "Friday"). No *Fatuma*, *Fatima*, *Hasani* or *Hassan*.
- Rechenbach (1967), already logged: no entries.
**Found, not accessible:**
- Zawawi, Sharifa (1993), *What's in a name? = Unaitwaje? : a Swahili book of names* (archive.org). This is the right kind of source: a Swahili names book. The full text is borrow-only (HTTP 401 on the open text), so it could not be read here.
**Next:** the user can borrow the Zawawi book from a library, or send a scan or excerpt they have legal access to. Then the same check applies: attested relation, not a religion label, DR-1 for any aggregate counts.

**Also 16 Nov:** Muslim names (legal check): the professor will answer after more research. Default unchanged: left out of v0.1.

## 2026-11-16 — Week 6 step 1: the synthetic world (people, families, names)

**Gate:** G4 open (soft): working on the 26 Oct default targets; only the final freeze of test and holdout waits for G4. The user chose to start week 6 on 16 Nov.

**Built:** `namebridge.benchmark.world` and `data/benchmark/params-2026.1.json` (every parameter with value, source, confidence; unsourced ones marked `none` and varied).
- **Names by origin** (§2.2): RW Kinyarwanda name first + Christian name(s) (NEC structure; children born 2020+ from NISR); BI Kirundi nom + prénom(s) (CENI; children 2020+ from the derived profile, low confidence); CD nom + postnom + prénom (CongoNames token counts). Inheritance with the varied parameters q (RW father's element), p (BI son receives father's name), t (CD parent's nom; siblings sharing a nom get different postnoms). A child never repeats all of a parent's elements.
- **Invention** (§2.4): each slot draws a profile element with probability = the profile's coverage (listed counts / records), else invents an element from the slot's character trigrams (never equal to a listed element). Coverage is low where the profiles are top-50 lists: CD noms 13%, RW Kinyarwanda names 20%, BI Kirundi names 55%; so about 70–87% of those elements are invented. **Christian names are never invented**: uncovered slots draw from the corridor-wide pool of the same sex. Rwanda's middle names follow sex (Marie/Jeanne vs Jean; "de" dropped), after a first run produced "Jean" for a woman.
- **Families:** tuned so minors are close to half (44.4%) while older adults remain a real slice (6.7% aged 50+, via 15% older households); 3.49 people per family.

**Finding:** with the realised values, the protocol's own size rule needs **31,104** people, not 25,300 (design effect 1.75 instead of 1.6; fewer minors). Default raised to **31,200**; the generator now re-checks its size on every run (`summary.size_check`). Recorded in `BENCHMARK_PROTOCOL.md` §2.1. `sample_size.minimum_people()` takes the realised minor share and design effect.

**Output:** `build/benchmark/` (people.jsonl, families.jsonl, manifest.json), git-ignored; reproducible from the seed. Generation of 31,200 people takes about 1.5 s. **Tests:** 185 pass (8 new for the world).

**Limits:** family structure, spacing and older-household share have no corridor source; invented elements resemble only the top-50 elements they are trained on (the fidelity test, step 4, will measure this against the profile n-grams).

**Next (week 6):** step 2 records and error injection; step 3 gold labels, queries (incl. U4 adversarial searches), splits, reciprocal pairs; step 4 realism checks; step 5 the 300-pair sample for the user.

## 2026-11-16 — Week 6 step 2: records and errors

**Built:** `namebridge.benchmark.records`; 30 new `rec_*` parameters in `data/benchmark/params-2026.1.json`, each with a source or marked `none` (most rates have no source and are varied).

- **Sources** (§2.3): registration form, camp distribution list, tracing request, school list (ages 6–24), passport MRZ (adults, never by ear). About 3 records per person (2.85 realised), 88,800 records for 31,200 people.
- **Who writes:** literacy by origin, sex and youth from UNESCO 2022 (log, 28 Oct; Rwanda secondary only), ×0.6 for people 50+ (varied), none under 15; literate people are still typed by ear 30% of the time (varied). Result: 71% of records written by ear.
- **By ear:** the writer's language (English, Chichewa, French, Swahili, Kinyarwanda; shares by source, unsourced) applies the packs' `spelling_conventions` (sh→ch, c→tch/ch, ny→gn, w→ou, s→ss, the Chichewa r/l rule) and `listener_confusions` (r/l, rw→rgw, sw→skw, tw→tkw, bw→bg, vy→vz, mb→b, mp→p, o/u, final m/n), weighted by the entry's confidence; French-form names get the silent-h, double-letter, final-vowel and i→y rules. **Every change is logged with its pack entry**, and a test checks that each entry exists. Two fidelity bugs found by tests and fixed: the i→y rule was applied to DRC names, whose pack has no such entry; the French double-letter convention fired for non-French writers.
- **Other errors:** Christian names in the writer's language from the crosspack (Jean → John/Yohana; attested forms only), DRC postnom dropped or swapped, married name added (DRC art. 62), typos, OCR on lists, given-name-first order by source, missing sex/age/place, child ages estimated, adult ages heaped on 5, other-period province names from `places-2026.1` (merged, split, renamed), false claimed nationality, a person's own free-variation spelling, and adopted names in exile (adults; step 1 given name 2.1%, step 2 surname too 0.9%; used in exile records only).
- **Adopted given names** are another given name from the corridor pool: which names people actually adopt (often Muslim names) waits for the professor's legal check, so only the mechanism is tested.
- **Calibration:** measured as in [B14] (name values differing between linked records of one person); `rec_error_scale` 0.57 → 21.9% on the full world (0.15 → 9.8%, 1.3 → 35.3% for the sensitivity runs).

**Output:** `build/benchmark/records.jsonl` (+ `records_manifest.json`), git-ignored; the gold person id is still on each record (moved to separate gold files in step 3). **Tests:** 195 pass (10 new).

**Limits:** source shares, writer languages and most rates have no corridor source; the sound layer models only what the packs hold (e.g. no Lingala-writer conventions); child speech rules (cd pack) are kept for step 3, where children report on relatives.

**Next:** step 3, gold labels, queries (one-sided, reciprocal, child reports, U4 adversarial searches, sought people with no record), family splits and the temporal holdout.

## 2026-11-16 — Week 6 step 3: queries, gold labels, splits, holdout

**Built:** `namebridge.benchmark.queries` (full build), look-alike families in `world.py`, 14 new `q_*`/`lookalike_*`/`holdout_share` parameters.

- **Look-alike families** (hard negatives, §2.3): 4% of families mirror an existing family (same origin and province, birth years within 2), with the same names (homonyms, the Eloi example) or one attested step away from the negative constraints (Ishimwe/Nishimwe, Jean/Jeanne with the sex flipped). 1,286 such people.
- **Queries:** tracing requests written by a caseworker (by ear, the same pack rules as records). The searcher may remember only the given name or the surname; children under 12 say "Mama X"/"Papa X", may confuse relations, and (DRC only, where the pack holds Gangji et al. 2015) show young-child pronunciation. Reciprocal pairs, some by the same clerk. Not-present sought people lose all public records. Name-change cases are labelled for protected routing. 400 U4 searches labelled "refuse", each with the rule it breaks.
- **Bug found and fixed while writing:** answers were set when a query was written, so a person marked "not present" later could still be the "found" answer of an earlier (reciprocal) query. Answers are now set after all absences are decided; a test checks it.
- **Per-slice size:** with one query per family, each key slice had about 150 findable test queries; the G4 draft's worst-slice targets need 414 (`queries_for_recall`). Now each person is sought with probability 0.5: test slices hold 455–556; the build fails if any slice falls below 414 (`query_size_check`).
- **Output** (default build, 9 s, 67 MB, git-ignored): 31,201 people, 89,281 records, 18,005 queries (14,711 findable, 2,469 not present, 425 name change, 400 refuse; 5,055 child reports; 639 same-clerk reciprocal pairs); holdout 3,122 people. Same seed, same SHA-256 for every file (tested).

**Tests:** 204 pass (8 new for queries, 1 for look-alikes).

**Limits:** query parameters have no corridor source (varied); the Kinyarwanda/Kirundi/Chichewa child-speech gap stays (TIMETABLE open item 6); U4 searches test the policy layer, not matching.

**Next:** step 4 realism checks (fidelity test with a limit fixed before comparing; copy test); step 5 the 300-pair sample for the user.

## 2026-11-16 — Week 6 step 4: realism checks (fidelity test fails on DRC letter patterns)

**Pre-registration:** the nine checks and their limits were committed before any comparison was run (commit `4614adc`, `data/benchmark/params-2026.1.json` `realism_limits`): Jensen–Shannon divergence ≤ 0.10 for checks against independent evidence, ≤ 0.02 for checks that hold by construction, ±2 characters for length.

**Results** (default world, 31,200 people):

| Check | Value | Limit | |
| --- | --- | --- | --- |
| F1 DRC Bantu-name trigrams vs corpus (independent) | 0.164 | 0.10 | **fail** |
| F2 DRC Bantu-name bigrams vs corpus (independent) | 0.118 | 0.10 | **fail** |
| F3 DRC given-name trigrams vs corpus (independent) | 0.041 | 0.10 | pass |
| F4 DRC full-name length (independent) | mean 20.15 vs 20.19; p90 25 vs 25 | ±2 | pass |
| F5 DRC token count | 0.000 | 0.02 | pass |
| F6 listed-element frequencies | 0.022 | 0.02 | **fail (marginal)** |
| F7 provinces | 0.001 | 0.02 | pass |
| F8 structure | 0.000 | 0.02 | pass |
| F9 invented RW/BI trigrams vs training (drift) | 0.023 | 0.10 | pass |

**Diagnosis:**
- **F6, first run 0.064: a bug in the check, fixed.** The newborn lists repeat names (two years; INEZA twice in 2024), and the check's reference kept only the last count. The generator was right (repeated entries add their weights). After the fix every pool sits inside its sampling-noise range (200 simulated draws per pool); the worst, DRC male noms, is 0.0219 against a noise median of 0.0198 for 432 draws over 50 names. **The 0.02 limit is below the noise floor at this sample size**: Claude's error in setting it.
- **F1/F2: a data limit, not a generator bug.** The real top-50 DRC names are themselves 0.141 (each once) to 0.168 (by count) from the corpus trigrams. The DRC profile holds only the top 50 names (13% coverage), so 87% of noms are invented from those 50, and no training scheme reached 0.10: count, square-root, log or uniform weights gave 0.143–0.167; steering the chain with the corpus bigrams brought F2 to 0.096 but left F1 at 0.16 and would have made F2 circular, so it was reverted.
- **Not done:** the limits were not moved and the failing checks were not reclassified. The protocol says to correct the generator; with the data held, it cannot be corrected further.

**Copy test** (no threshold; protocol §2.4 test 2): full names made only of listed elements RW 27.8%, BI 48.9%, CD 7.8%; invented element rate RW 32%, BI 25%, CD 51%. **Synthetic full names shared by 2+ people:** RW 34%, BI 37%, CD 2%: the RW/BI profiles hold few elements, so homonyms are common. That makes RW/BI harder for matching, and no source gives the real homonym rate.

**Decision for the user** (options in the session, 16 Nov): (a) look for a larger published DRC element table (CongoNames authors) and regenerate; (b) train the DRC chain on the corpus trigrams too, and say F1 is no longer independent; (c) accept and report F1/F2 as a known limitation. For F6: evaluate by-construction checks against their noise range instead of a fixed 0.02, reported as a post-hoc change with both numbers. Until decided, the test set is not frozen (it waits for G4 anyway).

**Files:** `namebridge/src/namebridge/benchmark/realism.py`, `namebridge/tests/test_benchmark_realism.py` (207 tests pass).

## 2026-11-16 — Week 6 step 4 resolved: more DRC data; all nine realism checks pass

**User's decisions** (on the options above): (1) look for more DRC data; (2) judge the by-construction checks against chance.

**More data:** the CongoNames repository (commit `a38c6a4`, the same one the profile was built from; file list read via the GitHub API, nothing row-level downloaded) has no element table beyond the top 50, but publishes a **letter-transition matrix over all Bantu-name tokens** (`probable_native_transition_matrix.csv`: 660 letter pairs with counts, from 8M records) and the top-50 **4- and 5-gram** tables. They are letter aggregates with no names (DR-1), now in `cd-congonames-2026.1` via `scripts/build_profile_congonames.py` (only additions; nothing existing changed).

**Generator correction:** invented DRC noms now draw each letter from a blend: 0.3 × the top-50 element chain (which keeps name starts, ends and shapes) + 0.7 × the corpus letter transitions (`cd_invention_blend`, chosen from 1.0/0.7/0.5/0.3/0.1 as the lowest 4/5-gram divergence: 0.093/0.138 vs 0.234/0.286 before). Example invented noms: nzamba, kango, munzadi, kiaya, mondo.

**Amendments recorded next to the limits (limits not changed):** F2 is no longer independent (trained on letter pairs); F6 passes inside the 95% range a perfect sampler shows at the same sample size (200 simulations per pool); both F6 verdicts are reported.

**Results** (default world): F1 0.052, F2 0.026, F3 0.045, F4 0.41 chars, F5 0.000, F6 0.023 (every pool within chance; fixed limit alone: fail), F7 0.001, F8 0.000, F9 0.022: **all pass**. Extra evidence (not pre-registered, nothing trained on it): DRC 4-grams 0.102, 5-grams 0.126 (were 0.234/0.286 for invented words before). Copy test: DRC homonyms fell to 0.5% of people; RW 32%, BI 36% (few listed elements).

**Bug found on the way: results changed between processes.** The blend code iterated a Python set, whose order depends on PYTHONHASHSEED, so the same seed gave different worlds in different processes; the earlier determinism test ran in one process and could not see it. Fixed (sorted); new test builds the world in three processes with different hash seeds. Realism output is now byte-identical across processes.

**Knock-on:** the new world left BI/child at 399 test queries (< 414) and the build stopped as designed; `q_sought_share` 0.5 → 0.55 (smallest slice now 460; 19,746 queries). The error scale was re-calibrated (0.57 gave 21.1%): 0.6 → 22.1% (0.16 → 9.8%, 1.35 → 35.1%). Size check still passes (31,206 people, 31,016 needed). **Tests:** 208 pass.

**Next:** step 5, the 300-pair human check (the user).

## 2026-11-16 — Week 6 step 5: the 300-pair human check is ready

**Built:** `namebridge.benchmark.human_check` (sample, page, comparison) and `human_check_page.html` (template).
- **Sample:** 300 pairs drawn with a fixed seed from the **dev** split only (never test or holdout): 110 same-person record pairs, 30 tracing request vs the sought person's record, 50 relatives, 60 look-alikes, 50 different families of one origin sharing a name element (140 "same", 160 "different"); shuffled.
- **What the reviewer sees:** only what a caseworker would (source, year, name, sex, age, province, claimed nationality; for a request, the relationship and whether a child told it). Internal fields (who wrote the name, how, the clerk's language, error logs) are hidden because they would give the answer away; a test checks the page holds no answers.
- **Page:** a private claude.ai page (https://claude.ai/artifact/HjJQGLYxYtNcxdeu5VYgCv) with answers saved in its database (only the owner writes): same / different / can't tell, a "looks unrealistic" flag and a note per pair. The key stays local (`build/benchmark/human_check/key.jsonl`, git-ignored).
- **Comparison:** export the answers (`ArtifactData list` with `out_dir`) and run `python -m namebridge.benchmark.human_check --compare <dir>`: agreement per stratum when decided, "can't tell" counts, and every disagreement or unrealistic flag listed for review.

**Tests:** 211 pass (3 new).

## 2026-11-23 — Week 6 freeze: override of soft gate G4 (user)

**Gate:** G4 (error costs and targets), soft (⚠), still open with the professor (due 23 Nov).
**Decision:** the user chose to freeze the benchmark now on the default (the ratios of 26 Oct), as `CLAUDE.md` allows for a soft gate.
**Built:** test and holdout frozen. Rebuilt from commit `56b8f62` in a scratch folder: all 15 file hashes identical. Record in `namebridge/data/benchmark/FREEZE.json` (seed, params, generator modules, file hashes). Generated data stays out of git (`build/`).
**What may need redoing:** if the professor changes the tolerances or the error-cost ratios, the size changes (31,206 people now; 31,016 needed for the 26 Oct default). Then the test and holdout are regenerated under a new seed or size, and a new freeze record is written. Results on the current freeze would not carry over.
**Not yet done:** step 5 (human check, 33 of 300 pairs answered on 23 Nov).

## 2026-11-23 — Week 6 step 5: human check finished (300 pairs); finding on look-alike pairs

**Done:** the user answered all 300 pairs on the review page (dev split). Answers exported to `namebridge/build/benchmark/human_check/export/`; comparison in `comparison.json` (local, git-ignored).

**Agreement (reviewer vs gold, decided answers):** all 80.3% (228 agree, 56 disagree, 16 "can't tell"); same person 99.1% (105/106); relatives 98%; request vs record 100%; shared element 89.6%; **look-alikes 12.5% (7 agree, 49 disagree, 4 "can't tell")**. No pair flagged as unrealistic.

**What the look-alike disagreements show:** in the 60 look-alike pairs (gold "different"), 56 share the same name, 55 the same sex, 58 the same claimed origin, 33 the same province and 33 birth years within one year. The reviewer, who sees only what a caseworker sees, reads most as the same person. The gold label depends on information the record does not carry (the hidden person ids). So the "different" label for these pairs cannot be checked from the records, and a system that matches them would be marked wrong on evidence no one can see.

**Status:** step 5 is done as a check. It does not pass for the look-alike stratum. The frozen test and holdout (23 Nov, `FREEZE.json`) contain these pairs, so the fix needs a decision, not a quiet edit.

**Options for the user (and the professor, if it changes the protocol):**
1. Make look-alike pairs differ on at least one field a caseworker can see (e.g., a different birth year beyond one year, or a different province), then regenerate and re-freeze.
2. Mark look-alike pairs with "undecidable from the record" and report them as a separate stratum, without counting them as correct or wrong.
3. Keep as is and state in the report that the hard-negative gold labels are not verifiable from the records.

**Not changed:** the frozen sets and the freeze record. No generator change yet.

## 2026-11-23 — Look-alike redesign paused; freeze stays at 63a40e9

**Decision (user):** the 300 human-check pairs will not be answered again.
**Consequence:** the look-alike redesign (visible difference for hard negatives; F6 band amendment, 99.5% per pool, 2,000 draws) changes the sample, so it cannot go ahead without a new human check. It is stashed (`git stash`, "lookalike redesign (option 1) + F6 band amendment") and not applied.
**Current state:** the frozen test and holdout (`FREEZE.json`, commit 63a40e9) and the 300 answers stand as they are. Under the original F6 rule the frozen world passed all 9 checks.
**Open issue:** look-alike gold labels are not verifiable from the records (12.5% agreement on 60 pairs). Options that need no new answers: report look-alikes as a separate stratum, marked "not verifiable from the record", in the benchmark report; or leave as a documented limit.

## 2026-11-23 — Look-alike pairs: reporting rule (user decision, option 1)

Look-alike pairs are reported as a separate stratum marked "not verifiable from the record", and are not counted as correct or wrong in the headline metrics (`BENCHMARK_PROTOCOL.md` §5). The frozen sets are unchanged (commit 63a40e9). No new human answers are needed.

## 2026-11-23 — G4 kept as decided on 26 Oct (user decision)

**Decision (user):** the G4 levels stay as decided on 26 Oct 2026 (the default ratios). The search of family-tracing and missing-persons bodies (`G4_REVERSE_STRESS.md` §5B) found no numeric criteria for name matching, so there is no external reference to adopt. If the levels change later, the benchmark is regenerated and re-frozen, with a new `FREEZE.json` and a note here.
**Basis:** the procedural rules found in §5B (verification by several independent checks; "if in doubt, stop"; no child handed over on a single match) remain in force regardless of the numbers.

## 2026-11-23 — "When in doubt, stop" implemented as a decision rule

**Source:** Dzaleka-era inter-agency FTR SOP (CPSS, 2019): "IF IN DOUBT STOP!!"; a positive match "beyond any reasonable doubt" (`G4_REVERSE_STRESS.md` §5B). Requested by the user, 23 Nov.
**Built:** `namebridge/src/namebridge/decision.py` (`decide`). Every candidate gets one status, and any status other than `strong_evidence` stops the process: `conflict`, `insufficient_evidence`, `ambiguous` (best other candidate within the margin, or a better candidate exists), `needs_independent_check` (a child is never confirmed on names alone), `possible`. The function recommends; a person confirms. The thresholds are required inputs with no defaults, so the G4 owner sets them.
**Tests:** `tests/test_decision.py` (11). Full suite: 222 pass.
**Not done:** no thresholds set in code (G4 kept as decided on 26 Oct, applied by the caller). The function is not yet wired to a matcher, because the person matcher is a week 7–8 task.

## 2026-12-03 — Seed rule pre-registered for the frozen benchmark (user decision, option 1)

**Trigger:** the rebuilt benchmark with the look-alike redesign (stashed 23 Nov, re-applied) fails one realism check on the frozen seed 20261123: F6 (listed-element frequencies), pool `CD/nom/M`, value 0.0324 against a 99.5% chance band of 0.0316. The failure is noise at the band edge, not a generator bias: over 100 extra seeds the pool's mean value (0.0200) matches the chance mean (0.0198), and over 60 further seeds `pass_within_chance` passed 59 times (the two pools over band were both single events).

**Rule (fixed before any new run; no other rule changes):**
1. The frozen seed is 20261123. If it passes all realism checks, it stays.
2. If it fails any check, the next seed in this fixed list is tried, in order: **20261124, 20261125, 20261126, 20261127, 20261128**. The first seed that passes all checks is frozen.
3. Every seed run is reported in this log with its result, including failures, and in the freeze record. No seed outside this list is tried. If all five fail, the freeze does not happen, and the matter goes back to the user and the professor.
4. The realism limits, bands and checks do not change under this rule.

**Why:** a seed chosen after seeing a result is selection. Naming the list in advance, and reporting every run, keeps the outcome honest.

**What may need redoing:** the benchmark (records, queries, gold labels, manifest, FREEZE.json) is regenerated for the chosen seed. The 300-pair human check is drawn from the new dev split, so any earlier answers do not apply. The professor should be told that the frozen seed changed and why.
**Gate status:** G4 remains a soft gate (default ratios in use, not yet approved by the professor), as before.

## 2026-12-03 — Freeze on seed 20261124; new 300-pair check page

**Seeds run under the rule above:** 20261123 (frozen seed, failed F6 on CD/nom/M: 0.0324 against a 0.0316 band), then **20261124 (passed all nine checks on the first run)**. Frozen on 20261124. Seeds after it were not tried.
**Code:** commit b9a6e82 (look-alike redesign with visible difference, the F6 band amendment of 23 Nov, the seed change). Tests: 222 pass. Rebuild from the same commit gives identical hashes for all 15 frozen files (`data/benchmark/FREEZE.json`, rewritten; the previous freeze of 23 Nov, seed 20261123, is in git history).
**Human check:** a new 300-pair dev-split sample (same seed rule as before, seed 20261117 for the sampler) is on a private page https://claude.ai/artifact/Pc1vSb23Nb9G3ACpf4eyWs (db: answers, owner-only write; empty at publish). The old page (HjJQGLYxYtNcxdeu5VYgCv) and its 23 Nov answers are kept as `build/benchmark/human_check_2026-11-23-old` (git-ignored); the old key was overwritten, so the 23 Nov comparison (`comparison.json`) stays valid as a record but can no longer be re-run on a new key.
**What may need redoing:** the professor has not yet seen the frozen seed change; G4 is still a soft gate (default ratios in use). The look-alike reporting question (DECISIONS_OPEN, due 7–11 Dec) now applies to the redesigned look-alikes.

## 2026-12-03 — Age and birth-year uncertainty (from the user; evidence and proposal)

**Evidence (Tavily, 3 Dec 2026; snippets and extracts, not full reads of all sources):**
- Age heaping (ages ending in 0 or 5) is widespread: Whipple's index above 100 in all eight national CATI surveys in Kenya and Nigeria, most in Kenya (Survey Practice, vol. 19, special issue 2025, surveypractice.org article 127689). The authors' explanation is that respondents don't know their exact age; birth-certificate coverage is 18% in Eastern and Southern Africa (citing Bhatia et al. 2017).
- DHS data, 34 Sub-Saharan countries, 1987–2015: about 5% of respondents misreport their age; the trend is flat; Mali and Ethiopia rose by over 10 points (PMC5738749).
- Adults without records: a 2010 paper on estimating age for adult refugees, with "no existing guidelines" (PubMed 20628668, abstract only).
- UNHCR: about one in five refugees had no age information by 2025 (dataviz.unhcr.org, "Who gets counted", 2026). Registration guidance asks for "date of birth (or age)" (UNHCR Registration Handbook, ch. 5).
- Linkage: a US Census working paper finds that a birth year implied from reported age is right for only 17.4% of a verified sample (US data). A US statistics review finds birth-year-only records roughly double linkage error (16–19% vs about 3%) (US data).
- Niakhar (Senegal): errors in reported ages and dates for adults, and the accuracy of an age depends on how it was first registered (PMC8178157).
- Dzaleka and the Great Lakes: no study found on the share of adults who do not know their birth year. A gap, not a number.

**What it means for the benchmark:** the generator treats birth years as exact (rounding for adults, ±2 for children). The look-alike rule that makes homonyms "visibly different" when birth years are 3+ apart relies on exact years. The review page shows exact years. The answers to the 300-pair check so far were given on that basis.

**Proposal from the user (3 Dec 2026), to take to the professor:** (1) exact age or date of birth if known; (2) a document as an optional complement; (3) if not known, an approximate age or a range the person accepts, or the intake worker's estimate with its range; (4) matching compares ranges. Recorded as gate G10 (`TIMETABLE.md`) and as an open question (`DECISIONS_OPEN.md`). No code or data changed yet.

**Status of the 300-pair check:** paused, pending the professor's answer on G10 (the user chose to ask him first).

## 2026-12-03 — Legal check (G5 condition 3): religion as sensitive data in the four countries

Researched with Tavily (web sources, not official texts read in full). Summary and open questions: `docs/LEGAL_CHECK_MUSLIM_NAMES.md`. Religion is sensitive in Malawi (DPA 2024 s. 2, s. 16: research and archiving exceptions), Rwanda (Law 058/2021 art. 3(2), art. 10: research exceptions), DR Congo (Digital Code: prohibited in principle; consent or prosecutor only) and Burundi (Loi 1/03 of 2026: banned in principle with exceptions; the law is new and its text was not read). The user decided on 3 Dec 2026 to include Muslim names for now; the publication decision stays with the user. Lawyer review still needed before publication.

## 2026-12-03 — Decision (user): no religion data is captured or shown

**Decision (user, 3 Dec 2026):** there is no legal advice for this project, so the project does not capture religion data and does not show it in the model. If religion data appears in a source, it is hidden: not shown, not even to the team.

**Done:** (1) the field-name guard refuses religion stems (`faith`, `muslim`, `musulman`, `islam`, besides the existing `religio`); (2) one value in `data/profiles/bi-ceni-2026.1.json` containing a religion label was replaced by `[ocultado]` (count only recorded here; the value is not written in this log); (3) `tests/test_no_religion.py` fails if any religion label or field returns to `data/`. Counts only are reported by the test. Suite: 282 pass.

**Consequence:** the legal check (G5 condition 3) is not pursued, because religion data is not processed. Variant spellings of names (e.g. Hassan / Hasani) stay in the graph without any religion label. The publication decision stays with the user (`DECISIONS_OPEN.md`).

## 2026-12-03 — Sound comparison with a set of readings: result

Set of readings (up to 6 per name, fewest confusion alternatives first), 944 dev queries with the answer in the pool, `build/sound_eval_set_1000.json`. recall@20: spelling 0.789, sound alone 0.764, average 0.782; recall@1: 0.623 / 0.614 / 0.626. The set of readings does not change the single-reading result (0.764). Limits as before: the benchmark's by-ear errors use the same rules, so the test is partly circular. Next step would need real ear-written names, which we do not have this semester.

## 2026-12-03 — Look-alike pairs: province as a visible difference (user proposal)

Proposal (user): a different province counts only when the regions are far apart. Check on the new 300-pair set: province strings are not standardised (no pair differs only in case or accents); the generator simulates place errors (`place:other_period`) and declared-origin errors (`false_nationality`); of 22 look-alike pairs with both provinces in Rwanda, 6 are on opposite sides (N–S or E–W) and 16 are neighbouring; Burundi and DR Congo have no sourced region table. Put to the professor in `DECISIONS_OPEN.md` and the brief, item 2.

## 2026-12-03 — Week 8: probabilistic score, with and without sound (dev, 944 queries)

Name-and-sex score (parameters from train only, no age): recall@20 0.796 vs 0.789 for Jaro-Winkler. With the sound feature added (one reading per name, record's own pack): recall@1 0.632, recall@20 0.796. The sound feature adds almost nothing on this benchmark, consistent with the earlier result. Same caveat as before: the by-ear errors come from the same pack rules, so the test is partly circular. Output: `build/score_eval_1000.json`.

## 2026-12-07 — Splink and Double Metaphone approved and implemented (first step)

Approved by the professor (as reported by the user, 7 Dec 2026). Installed in the research environment: `splink` 4.0.16 (MIT; runs locally on DuckDB, data stays on the machine) and `metaphone` 0.6 (BSD; Double Metaphone). Added as the `research` extra in `pyproject.toml`.
- CPIMS+-style baseline with Double Metaphone (`benchmark/cpims_baseline.py`): recall@20 0.830 on 972 dev queries. The denominator differs from the token-pool baseline (944), so it is not yet a like-for-like comparison. Tests: `tests/test_cpims_baseline.py`.
- Next: a Splink model for name, sex and province, with m and u values estimated on the training split, and province treated as a low-confidence field until validated.

## 2026-12-07 — Splink model: first evaluation (dev, 962 queries in pool)

Splink 4.0.16, DuckDB (local), parameters trained on the train split only (EM with token and Double Metaphone blocking), linking queries to dev records. No age. Results (recall@1 / @20): with province (low confidence) 0.483 / 0.803; without province 0.584 / 0.766; Jaro-Winkler baseline 0.623 / 0.789 (944 queries). The Splink model does not beat the baseline at rank 1. Province raises recall@20 and lowers rank-1 precision.

Technical note: the linker must use its own DuckDB database; reusing the trainer's database returned no predictions (fixed in `splink_eval.py`).

Next: check whether province-as-low-confidence (a weight capped by validation) should be used for ranking, or only as a review hint; decide with the user.

## 2026-12-07 — Human check on the redone set: results

The user answered all 300 pairs (dev split, same pairs as the redo; aids on the page: name, country, age, sex). Exported to `build/benchmark/human_check_current/export/`; comparison in `comparison.json` (local). Agreement when decided: overall 80% (232 agree, 59 disagree, 9 unsure); same person 96%; relatives 100%; request vs record 93%; shared element 79%; look-alikes 25% (14 agree, 43 disagree, 3 unsure). For the 13 look-alike pairs with the same name: 11 answered "same", 1 "different", 1 unsure. Nothing was marked unrealistic.

Reading: on the hard cases (look-alikes, especially same-name ones) the reviewer tends to call the pair the same person. The province difference, which the redo was meant to make visible, was not enough. The label for look-alikes is "different" in the gold data, but the records alone do not show that. This goes to the professor with the province rule.

## 2026-12-07 — Letter tolerance: 2 vs 3 letters

Same 1,000 dev queries: 2 letters recall@1 0.658, @20 0.823; 3 letters 0.659, @20 0.803; 0 letters 0.638, @20 0.797. Three letters adds distractors and does not improve recall@20. Recommendation: keep 2 letters. Report in the v0.1 evaluation.

## 2026-12-07 — Letter tolerance: 1 letter added

1 letter: recall@1 0.666, @20 0.825 (vs 2 letters 0.658 / 0.823). The difference is about 8 queries out of 1,000 and within noise. 2 letters kept because it covers the real variations (two-letter differences) at almost no cost. The earlier recommendation was made before this test was run.


## 2026-12-07 — Week 8 closed for the report (methods and evaluation)

- Benchmark: frozen, seed 20261124. Dev and test splits used under the protocol: first 1,000 queries with a findable answer.
- Ties in rankings: broken by record id until 7 Dec, which leaked the answer (ascending 0.682, descending 0.583, random 0.631 for CPIMS-style). Replaced by a neutral hash (`namebridge/src/namebridge/tiebreak.py`). All dev and test results were rerun with it; earlier values withdrawn.
- Test split used once per method and once per paired comparison, under the user's approval (7 Dec). Splink name levels: the 5-level setting was chosen on dev and confirmed once on test, before the tie leak was found; this choice is to be checked again.
- Results on test (recall@1 / @10): CPIMS-style 0.625 / 0.778; name and sex score 0.586 / 0.717; alignment 0.597 / 0.721; name only 0.574 / 0.708; Splink 0.422 / 0.679.
- Paired tests on test: CPIMS-style > score (@1 p=0.003; @10 p<0.001); CPIMS-style > alignment (@1 p=0.036; @10 p<0.001).
- Open: Splink variant with labelled m (0.565 on dev under the leak; not re-measured with the neutral tie-break); graph features; calibration; full slices; commercial option.
- Not used: any age or birth-year data (G10 open). Synthetic data only.

## 2026-12-12 — Week 9 decisions (user) and release v0.1

- **Release v0.1:** approved by the user. The 503 name-relationship edges are released as they are: 67 reviewed, 7 deprecated, 429 proposed (counts stated in `RELEASE_NOTE_v0.1_DRAFT.md`). Tag `v0.1`. Graph validator: no errors. Tests: 300 pass.
- **Muslim-name spelling variants:** published as spelling variants only, with no religion label (guard test passes).
- **Christian given-name export:** decided "without the religion label", but **not done** at the time of writing. Superseded: the export was written later on 12 Dec (commit 8463c8d, see below). Open with the user; see `SYNONYM_EXPORT_STATUS.md`.
- **Flag:** the repository `Ethical-Tech-CoLab/Fraternity` is public. Files already pushed are visible to anyone.

## 2026-12-12 — Given-name export (approved by the user)

- File: `namebridge/data/exports/given-name-equivalents-2026.1.json`. The rule and the form counts are in the file itself.
- Rule (approved by the user, 12 Dec): a form is exported only if attested in at least two independent translations (variants of one translation merged). Confidence 0.8. 9 concept groups, 38 forms. The other 586 forms are not exported.
- Neutral: no religion label, no concept descriptions, no translation names; concepts are numbered `given-NNN`. The guard test `tests/test_no_religion.py` passes (300 tests).
- Limit: this is equivalence between translation choices, not evidence of how people are named.
- Not pushed to any other system. The export is in a public repository; see the earlier flag.

## 2026-12-12 — Religion labels removed from identifiers (approved by the user)

- **What changed (identifiers only):** dataset ids, node and edge ids, rule ids and file names that carried "christian" now say "given" (e.g. `given-names-2026.1`, `structure-vow-name`). Review records point to the renamed edges (checked: 74 of 74 resolve). Source kind "religious text" is now "translation". Prose describing sourced name history is unchanged.
- **Kept on purpose:**
  - The frozen benchmark still uses the internal slot label "christian" and the parameter `rec_christian_language_rate`. Renaming them would change the frozen files, so it needs a re-freeze, which is a separate decision. The build is internal (`build/`, not published).
  - A token of the published CongoNames aggregate, "christian" (count 38,045), is kept as the source reports it.
  - Bible translations stay as sources (provenance), not as labels on people.
- **Check:** `tests/test_no_religion.py` now also scans keys and short strings for christian/islam/muslim/musulman/faith/religio, with the exceptions above listed in the test. 300 tests pass. Rebuilding the frozen benchmark still matches all 15 frozen hashes. Graph validator: no errors.
- **Not done:** the public history still contains earlier labels, and tag `v0.1` points to the earlier commit. Rewriting public history or moving a published tag needs the user's decision.

## 2026-12-12 — History rewrite (approved by the user)

- **What:** the public history was rewritten with git-filter-repo to replace the religion-label identifiers in every commit: `christian-names-2026.1` → `given-names-2026.1`, `structure-kirundi-first-then-christian` → `structure-kirundi-first-then-given`, `compound-christian-name-split` → `compound-given-name-split`, `structure-religious-vow-name` → `structure-vow-name`, and the source kind `"religious text"` → `"translation"`. The crosspack file was renamed in history too. Prose was not changed.
- **Refs:** `main` (now 306 commits, tree identical to the previous head) and tag `v0.1` (moved to the rewritten commit) were force-pushed with lease protection. The branch `docs/decision-model-recommendation-20261011` (PR #1) has no matching labels and is unchanged.
- **Backup:** a full mirror taken before the rewrite is kept outside the repository, in the user's home folder, for recovery.
- **Limits:** clones, forks and caches made before the rewrite still hold the old history. Any other clone must be re-cloned or reset to `origin/main`.
- **Kept on purpose:** the frozen benchmark's internal labels and the CongoNames token (see the entry above).

## 2026-12-12 — Splink labelled-m variant re-measured on dev (neutral tie-break)

- **Method:** m for the name levels estimated from same-person pairs in the train split (57,842 pairs; add-one smoothing; exact-match level first). u values stay as trained by random sampling. Code: `namebridge/src/namebridge/benchmark/splink_eval.py` (`--labelled-m`). Unit test: `tests/test_splink_labelled_m.py`.
- **Dev, 1,000 queries, recall@1 / @5 / @10 / @20:**
  - Trained m, name and sex, no province: 0.376 / 0.576 / 0.672 / 0.742 (reproduces the report).
  - Labelled m, name and sex, no province: 0.520 / 0.678 / 0.723 / 0.747.
  - Trained m, with province: 0.475 / 0.646 / 0.723 / 0.779 (reproduces the report).
  - Labelled m, with province: 0.587 / 0.719 / 0.752 / 0.785. The province m stays trained (province is still low confidence).
- **Reading:** the labelled m raises recall@1 by 0.14 without province and by 0.11 with it, close to the name and sex score on dev (0.598). The earlier 0.565 came from the leaking tie-break and is withdrawn.
- **Not run on the test split.** The test split was used once per method; a new test run needs the user's approval.
- The evaluation report (`EVALUATION_REPORT_v0.1_DRAFT.md`) §4 and §10 now state these numbers.

## 2026-12-12 — Labelled-m Splink on the held-out test split (one run, approved by the user)

- Run once, name and sex, no province, labelled m for the name levels, first 1,000 test queries with a findable answer.
- Result: recall@1 0.537 (95% Wilson 0.506–0.568); @5 0.675; @10 0.723 (0.694–0.750); @20 0.759.
- Compared with the test table in the evaluation report: CPIMS-style 0.625, name and sex score 0.586, trained-m Splink 0.422. The labelled-m variant sits between the trained-m Splink and the score at @1, and its interval overlaps the score's.
- Province was not run on test, as the report already states (low-confidence field).
- The test split has now been used once for this variant. No further test runs are planned without a new approval.

## 2026-12-12 — Cross-check of the remaining name edges (sub-agent, reviewed)

- Checked 115 of the 429 proposed name-relationship edges against web sources (`docs/CROSSCHECK_REMAINING_EDGES.md`): 60 supports, 48 partly, 7 not found, 0 contradicts. No data or review status was changed.
- Not checked: 58 attested cognates and all 256 statistical cognates. The "26 unchecked" in the earlier notes belonged to the 74-edge sample, not to this scope.
- Search tool: the Tavily connector returned "Unauthorized" on every call, so WebSearch was used. No Wikipedia source was used for any verdict.
- Points for the reviewer: morpheme edges muka, munya and nyira (not found); ntakarutimana/ntakirutimana (partly, one informal source); rusi → rut, mariko, malako (not found). Single-sourced: jacques → iakobos, rute → rut, hungu.

## 2026-12-12 — Cross-check of the 58 attested cognates (sub-agent, reviewed)

- Checked the 58 attested cognate edges not covered before (`docs/CROSSCHECK_ATTESTED_COGNATES_2026-12-12.md`): 24 supports, 17 partly, 17 not found, 0 contradicts. No data or review status was changed.
- Caveats from the check: WebSearch only; the cited ebible USFM files and the Kinyarwanda Bibiliya PDF were not opened; many "not found" rows are search limits, not refutations. 17 single-sourced claims are listed in the file.
- Still not checked: 256 statistical cognate edges.

## 2026-12-12 — Internal "christian" slot label renamed in the benchmark (approved by the user)

- **What:** the benchmark's internal slot label `christian` is now `given` in code, tests and `data/benchmark/params-2026.1.json` (`rec_given_language_rate`). The log label is now `crosspack:given-names`. The CongoNames source token "christian" is unchanged (it is data, not a label).
- **Verification:** the benchmark was rebuilt. 11 of 15 frozen files are byte-identical to the previous freeze. The 4 record files differ only in the log label; after normalising that label they are identical to the previous build. Dev recall (Jaro-Winkler) is unchanged: 0.593 / 0.674 / 0.704 / 0.747.
- **Freeze record:** `data/benchmark/FREEZE.json` now holds the new hashes and a `relabel_2026_12_12` entry with the previous hashes of the four changed files.
- **Test split:** not run again. No reported test number changes, because the test-split records are identical except for the log label.

## 2026-12-12 — Cross-check of the 256 statistical cognate edges (sub-agent, reviewed)

- Result (`docs/CROSSCHECK_STATISTICAL_COGNATES_2026-12-12.md`): 90 supports, 162 partly, 4 not found (haman>amani, haman>hamani, lot>loti, ioseph>jozefi), 0 contradicts. WebSearch only; Wikipedia not used for verdicts.
- All 429 proposed name edges have now been checked (115 + 58 + 256): 174 supports, 227 partly, 28 not found, 0 contradicts.
- **Labelling problem (for the user's decision):** the 286 edges labelled `confidence_basis: statistical` are not frequency-based. Their sources are Bible translations (ebible.org), and the edges come from count alignment (`align_bible_names.py`, Jaro-Winkler at least 0.6). The label is therefore wrong, and the earlier description of them as "CongoNames statistical" is wrong too. No data was changed; correcting the label changes the data files and needs the user's decision.

## 2026-12-12 — G10 closed (user report of the professor's Monday decision)

- The user reports that on Monday 7 Dec the professor decided the age rule: an AI or intake estimate may be recorded, but it is always low confidence unless another confirmation (such as a document) supports it. Gate G10 is closed in `docs/TIMETABLE.md` on this basis. The written record is not yet in the repository; the brief asks that it be filed.

## 2026-12-12 — Labelling corrected: alignment edges are `aligned`, not `statistical` (user decision)

- **What:** 286 `historical_cognate_of` edges, and 399 crosspack forms, were labelled `statistical`. They come from count alignment with attested Bible translations (`align_bible_names.py`, `add_aligned_names.py`). They now carry basis `aligned`.
- **Why a new value and not `generated`:** `generated` can only be `proposed` (DR-1.5), but 30 of these edges have investigator review (28 reviewed, 2 deprecated). A new reviewable value keeps those reviews valid. The schema now lists `aligned` beside `statistical`.
- **Not changed:** the 3 `orthographic_variant_of` edges from the CongoNames profile (genuinely frequency-based), and the `generated` basis of morpheme and place edges.
- **Checks:** 300 tests pass; graph validator reports no errors; benchmark rebuilt and all 15 frozen hashes still match; dev recall unchanged (0.593 / 0.674 / 0.704 / 0.747).
- **Correction to earlier notes:** `CROSSCHECK_STATISTICAL_COGNATES_2026-12-12.md` said none of the 256 edges were reviewed. 30 were.

## 2026-12-12 — Audit follow-up (items from the project audit)

- **Access (audit 3):** the `identification` purpose is removed (SCOPE §3, §4). Ordinary name search is limited to caseworkers (SCOPE §2). Tests updated and added.
- **Fold (audit 5):** `similarity.fold` now calls the shipped `normalize.fold`, so evaluators score what ships. Dev re-run: name-only, CPIMS-style, score and Splink unchanged; alignment moved from 0.604 / 0.748 to 0.605 / 0.747 (@1 / @20). Report and handover updated. A guard test covers the agreement.
- **Export (audit 6):** two groups with one form each (`given-009`, `given-010`) are removed. Export now has 7 groups and 36 forms (the earlier note of 9 groups and 38 forms was wrong). Every remaining form has at least two translations.
- **Staff email (audit 7):** replaced in this log with a pointer to the source. It remains in the git history; see the open decision on purging.
- **Test split (audit 2):** the report's §4b now declares every use of the test split and the Splink test-split caveat. The query count is corrected to 19,764 (manifest). The Wilson intervals are flagged as approximate, pending the family bootstrap.
- **False candidates (audit 3, measurement):** new dev-only measure (`baseline --false-candidates`). At a name-score threshold of 0.95, 56% of found queries show a top-1 with 90% precision, and 13% of absent-person queries still show a candidate. Reported as §4c. No threshold is recommended; SCOPE §4 bars action on a name-only score.
- **Religion words in code (audit 9):** comments and docstrings in `benchmark/` reworded. A guard test covers code outside `schema/`. Comments only: no benchmark output changes.
- **Tie-break guard (audit 10):** behavioural test that ties are not always resolved by record id.
- **Stale documents (audit 5/10):** SCOPE release date (12 Dec), review-sheet heading (aligned), G4 size note, README `/tmp` path.
- **Not done:** the family bootstrap; the GitHub purge request (optional per the 9 Nov entry; PR #1 does not contain the 9 Nov commit, and the repo has no forks); the `places` and `build_source_register` bugs (documented in HANDOVER, not fixed).
- **Family bootstrap (audit 2, dev only):** `baseline --family-bootstrap`, 2,000 resamples over 466 families, name-only. Intervals are close to the Wilson ones (recall@20 0.747, 0.720–0.773). The other methods still use Wilson; they need the same bootstrap before any difference is called significant.
- **Handover bugs fixed (section 10, item 1):** the README places command now names the dataset file; `build_source_register.py` skips files without `sources`; the README install uses `.[dev,research]`.
- **Advocate role (audit 2):** the advocate role no longer reads any case (ordinary or protected). SCOPE §2 does not list advocates as users. Tests updated; the advocate role is still refused for add, delete, purge, decide and open-sensitive.

## 2026-12-12 — Two-stage matching and abstention (user decisions)

- Stage 1 (tool): internal candidate list, K = 20. Not shown to the requester; no abstention on this list.
- Stage 2 (human cross-check, outside the tool): deferred to next semester.
- Targets 95% (adults) and 99.9% (minors) are stated by the user as agreed with the professor. **Not recorded as professor-approved in the repository**; the professor's written answer is still needed. `EVALUATION_DRAFT.md` says 0.99 for adults; the two values must be reconciled.
- Measured on dev, name-only, for context: precision of a shown top-1 is 0.90 to 0.94 at thresholds 0.95 to 0.99, so no name-only threshold reaches 0.99 or 0.999.
- **Working targets (user, 12 Dec 2026):** the G4 initial numbers are used: adults precision ≥ 0.99, minors ≥ 0.999, on the final confirmed link. Not recorded as professor-approved. The 95% in an earlier chat message was a mistake; the 95% in the reports is human-check agreement.
- **Stage 1 shortlist (decided 12 Dec 2026):** `namebridge/src/namebridge/shortlist.py`. Internal list of K = 20 leads, labelled unconfirmed, with a fixed notice, no identity or contact fields, neutral tie-break. Not evaluated on the benchmark in this change; its recall should match the name-only baseline (0.747 at K = 20) up to tokens that share no letters with the query. Tests: 4 new, 311 passing.
- **Stage 1 shortlist, dev evaluation (12 Dec 2026):** the first run gave recall@20 0.711, below the baseline's 0.747. Cause: the shortlist scored every record, while the baseline only scores records that share a token with the query. Fixed with the same token gate (minimum token length 3). Re-run on the same 1,000 dev queries: @1 0.593, @5 0.674, @10 0.704, @20 0.747, identical to the name-only baseline.
- **Confidence register (13 Dec 2026):** `confidence.py`. Three levels; self-stated and model-estimated claims start low; evidence raises a level only by reference; contests lower a level with a reason; every change is logged; the level changes order only; the public view shows levels, not values or references. Synthetic data only. 317 tests pass.
- **Confidence in the shortlist (13 Dec 2026):** `shortlist(..., claim_weights)` adds a bonus of 0.05 times the confidence weight to the order only. It never removes a candidate. Without weights the order is unchanged, so the dev recall@20 of 0.747 still holds (the added term is zero). 319 tests pass.
- **Caseworker sandbox (13 Dec 2026, user decision):** `sandbox.py`, internal only, not on the public site. Caseworker role only; profiles must be declared synthetic and are labelled SYNTHETIC; shortlist against the synthetic population; simulated confirmations go through the confidence register with a SIMULATED label. Nothing is published. 324 tests pass. Next (not built): generating spelling variants from a typed synthetic profile, to study patterns.
