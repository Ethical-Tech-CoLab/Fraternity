# Legal check: religion as sensitive data in the four countries (Muslim names)

Status: **research summary, not legal advice.** Prepared 3 Dec 2026 from web sources (law-firm and tracker summaries, plus the official text where the summary quotes it). Before publication, a lawyer should read the official texts. Nothing here has been checked against the official Official Gazette text itself.

Question: may NameBridge keep Muslim-name variants (e.g. Hassan / Hasani, Fatuma / Fatima) in the graph, given that a list of names tied to a religion can reveal religious belief?

## What each law says about religion

| Country | Law | Religion is sensitive data? | When it may be processed (summary) | Source |
| --- | --- | --- | --- | --- |
| Malawi | Data Protection Act 2024 (No. 3), s. 2 and s. 16 | Yes: "religious or other belief relating to the freedom of conscience" | Only with consent for a specific purpose; or to protect the person's interest; legal obligation or court order; public health; public interest; legal claims; **research or archiving**; data the person made public; a not-for-profit religious body for its own members. Extra safeguards required (s. 16(2)) | Act text (MCA copy); Zaku Malawi summary |
| Rwanda | Law No. 058/2021, art. 3(2) and art. 10 | Yes: "religious or philosophical beliefs" | Only with consent; legal obligation; vital interest; public health; **archiving, scientific, historical or statistical purposes** | RwandaLII (official text, art. 3 and 10, via search snippet); Lexlint summary |
| DR Congo | Digital Code (Ordinance-Law 23/010, 2023), personal-data book, arts. 183 ff. | Yes, in principle: processing of "religious or philosophical beliefs" is prohibited as a principle | Prior and explicit consent, or on request of the public prosecutor. Authority (APD) not yet set up | DLA Piper summary; Law Lab Africa (art. 186 ff.); dataprotection.africa (no separate definition) |
| Burundi | Loi No 1/03 of 10 March 2026, personal data protection | Sensitive data is banned in principle, with exceptions, and needs extra safeguards | Exceptions listed in the law; major controllers must do a data protection impact assessment when sensitive data is processed | Levellers.ai; Sterling GRC; We are Tech (news, 15 Jan 2026 vote). **Conflict:** older trackers (DLA Piper, 2024) say Burundi had no general law; the 2026 law supersedes them |

## What this means for the Muslim-name work

1. **A name is not a statement of belief.** "Hassan" or "Fatuma" does not by itself reveal religion. But a **list grouped by religion** (names marked as Muslim) would be data that reveals it. The current design avoids that: the graph stores spelling variants with their sources, and no religion label (`docs/NAME_CHANGE.md`, `DATA_RULES.md`). This is the point the lawyer must confirm.
2. **Research and archiving exceptions exist** in Malawi (s. 16(1)(g)) and Rwanda (art. 10). They are not available in the DRC (consent or prosecutor only) without a lawyer's view.
3. **Burundi's 2026 law** is new; its exceptions and its treatment of "sensitive data" for name lists have not been read in the official text.
4. The **DPIA** (`docs/DPIA.md`, (c)) already says name links can reveal religion. The restricted name-change layer is blocked until this is answered (G5 condition 3).

## Open questions for a lawyer (to take before publication)

- Does storing **spelling variants** of names associated with Islam, without any religion label, count as processing data that reveals religion in each of the four countries?
- Which exception applies to the **research** use in Malawi and Rwanda, and does it cover publishing the graph?
- For the **DRC**, is there any route besides consent?
- For **Burundi**, what do the 2026 exceptions say about name data?
- Who is the controller for a research dataset held by NYU or the student?

## Sources used

- Malawi: Data Protection Act 2024 text (MCA copy, `mca.ac.mw`); Zaku Malawi summary; PMC cross-border data review (PMC11921095).
- Rwanda: Law No. 058/2021, RwandaLII (`rwandalii.org`); DLA Piper; Lexlint.
- DRC: DLA Piper; Law Lab Africa (updated 23 Oct 2026); dataprotection.africa factsheet (older).
- Burundi: Levellers.ai; Sterling GRC; We are Tech (15 Jan 2026); DLA Piper (2024, older).
- Not used: Wikipedia (project rule: primary sources only).
