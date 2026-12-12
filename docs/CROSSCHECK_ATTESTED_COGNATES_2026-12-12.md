# Cross-check of the unchecked attested cognate edges (12 Dec 2026)

A web check on the 58 `historical_cognate_of` edges with `confidence_basis: attested` that the earlier pass (`CROSSCHECK_REMAINING_EDGES.md`) did not check. Excluded: edges with a review in `namebridge/data/reviews/reviews.jsonl` and edges already listed in `CROSSCHECK_REMAINING_EDGES.md`. No file under `namebridge/data/` or `namebridge/src/` was changed, no `review_status` was changed, nothing was committed.

## Scope and method
- Scope: 58 edges, all with `review_status: proposed` (none reviewed). Target forms (`to`) are Bible-book names: amos, daniel, ezra, haggai, hoshea, iohannes, ioseph, loukas, maria, malakhi, nahum, paulos, yehezkel, yehoshua, yeshayahu, yirmeyahu, yoel, yonah.
- Cited sources (`source_name`, `source_excerpt_or_locator`) are mostly running-header or book-list pages in the ebible.org USFM editions (Louis Segond 1910, WEB, Swahili ULB, Lingala, Chichewa) and the Kinyarwanda Bibiliya Yera PDF. **These cited files were not opened.** The verdicts below rest on WebSearch results (index, book-list and name-meaning pages), not on the cited files.
- Tool: WebSearch (Tavily not used). About 17 searches, grouped by language and target name. Wikipedia was not used as a source for any verdict. Wikipedia appeared in some result lists and was ignored.
- Verdict meanings: **supports** = a web source shows this exact form as the name or book title in that language; **partly** = the target or a root is supported but the exact form was not seen (also used for English identity forms, where no separate search was run); **not found** = the form was not seen in any search result (this is not a refutation); **contradicts** = a source says the opposite (none found).
- Privacy: queries used book and name forms only.

## Summary
| Verdict | Edges |
|---|---|
| supports | 24 |
| partly | 17 |
| not found | 17 |
| contradicts | 0 |
| **Total checked** | **58** |

Reading the counts: "not found" means the search did not show the form, which for the Lingala, Swahili and Kinyarwanda forms is often a search limit, not evidence against the edge. The jw.org index pages are New World Translation (NWT) indexes, not the Bibles cited in the edges. Treat their support as support for the name form in that language, not for the specific Bible edition named in the edge.

## Per-edge results
| Edge id | From | To | Source cited (short) | Verdict | What was found | URL |
|---|---|---|---|---|---|---|
| `e:given-names-2026.1:amos:amos` | amos | amos | LSG 1910 / WEB (ebible USFM running header) | partly | English/identity form; no separate search run | https://ebible.org/details.php?id=engwebp |
| `e:given-names-2026.1:daniel:daniel` | daniel | daniel | LSG 1910 / WEB | partly | identity form; no separate search run | https://ebible.org/details.php?id=engwebp |
| `e:given-names-2026.1:daniel:danieli` | danieli | daniel | Swahili ULB | supports | "Danieli" book heading in the Biblica Swahili PDF index | https://ebible.org/pdf/swhonen/ |
| `e:given-names-2026.1:daniel:daniyeli` | daniyeli | daniel | Kinyarwanda Bibiliya Yera PDF | supports | "Daniyeli" in a Kinyarwanda NWT index (cited Bible not opened) | https://www.jw.org/rw/isomero/bibiliya/nwt/ibitabo/ ; https://www.bible.com/bible/3953/DAN.12.10 |
| `e:given-names-2026.1:ezra:esdras` | esdras | ezra | LSG 1910 (ebible USFM) | supports | "Esdras" in a French Old Testament list (single snippet) | https://www.bible.audio/affichage-multi-bible.php |
| `e:given-names-2026.1:ezra:esidrasi` | esidrasi | ezra | Lingala Bible (ebible) | not found | Ezra not shown in Lingala results | https://ebible.org/details.php?id=lin |
| `e:given-names-2026.1:ezra:ezara` | ezara | ezra | Chichewa Bible (ebible) | supports | "Ezara" in the Chichewa NWT (ny) book index | https://www.jw.org/ny/laibulale/baibulo/nwt/mabuku/ |
| `e:given-names-2026.1:ezra:ezira` | ezira | ezra | Kinyarwanda Bibiliya Yera PDF | supports | "Ezira" in a Kinyarwanda NWT index (cited Bible not opened) | https://www.jw.org/rw/isomero/bibiliya/nwt/ibitabo/ |
| `e:given-names-2026.1:ezra:ezra` | ezra | ezra | WEB / Swahili ULB | partly | identity form; no separate search run | https://ebible.org/details.php?id=swhulb |
| `e:given-names-2026.1:haggai:aggee` | aggee | haggai | LSG 1910 (ebible USFM) | supports | Book title "Aggée" in the eBible LSG 1910 PDF | https://eBible.org/pdf/fraLSG/fraLSG_HAG.pdf |
| `e:given-names-2026.1:haggai:aje` | aje | haggai | Lingala Bible (ebible) | not found | Not shown in Lingala results | https://ebible.org/details.php?id=lin |
| `e:given-names-2026.1:haggai:hagai` | hagai | haggai | Swahili ULB | supports | "Hagai" in the Biblica Swahili PDF index | https://ebible.org/pdf/swhonen/ |
| `e:given-names-2026.1:haggai:hagayi` | hagayi | haggai | Kinyarwanda Bibiliya Yera PDF | supports | "Hagayi" in a Kinyarwanda NWT index; also listed by the Church of Jesus Christ Kinyarwanda reference list | https://www.jw.org/rw/isomero/bibiliya/nwt/ibitabo/ |
| `e:given-names-2026.1:haggai:haggai` | haggai | haggai | WEB (ebible USFM) | partly | identity form; no separate search run | https://ebible.org/details.php?id=engwebp |
| `e:given-names-2026.1:hoshea:hoseya` | hoseya | hoshea | Chichewa Bible / Kinyarwanda PDF | supports | "Hoseya" in the Chichewa NWT (ny) book list; also Kinyarwanda index | https://www.jw.org/ny/laibulale/baibulo/bi12/ |
| `e:given-names-2026.1:hoshea:osee` | osee | hoshea | LSG 1910 (ebible USFM) | supports | "Osée" in a French book list (single snippet) | https://www.bible.audio/affichage-multi-bible.php |
| `e:given-names-2026.1:hoshea:oze` | oze | hoshea | Lingala Bible (ebible) | not found | Not shown in Lingala results | https://ebible.org/details.php?id=lin |
| `e:given-names-2026.1:iohannes:jean` | jean | iohannes | Biblafrique (Lingala/French pages) | partly | French "Jean" not searched directly; Iohannes/John supported | https://www.biblafrique.net/Lingala/Lingala.htm |
| `e:given-names-2026.1:iohannes:john` | john | iohannes | KJV (bible.com book list) | partly | identity form; no separate search run | https://www.bible.com/versions/1-kjv-king-james-version |
| `e:given-names-2026.1:iohannes:yoane` | yoane | iohannes | Lingala Bible / Biblafrique | supports | "Yoane" in Lingala NWT and Church of Jesus Christ Lingala lists | https://www.jw.org/ln/Biblioteke/biblia/nwt/mikanda/matai/ ; https://www.churchofjesuschrist.org/study/scriptures/quad?lang=lin |
| `e:given-names-2026.1:iohannes:yohana` | yohana | iohannes | Swahili Bible (Open.Bible / ULB) | not found | Not shown in Swahili results (searched with other names only) | https://downloads.open.bible/text/sw/swONEN14/swONEN14_PDF.pdf |
| `e:given-names-2026.1:iohannes:yohane` | yohane | iohannes | Chichewa Bible (BLP) | supports | "Yohane" in the Chichewa NWT (ny) book list | https://www.jw.org/ny/laibulale/baibulo/bi12/ |
| `e:given-names-2026.1:ioseph:joseph` | joseph | ioseph | LSG 1910 (Bible Gateway) | partly | Greek Ioseph confirmed (Behind the Name via snippet); the English/French "Joseph" form not checked directly | https://www.ancestry.com/first-name-meaning/joseph |
| `e:given-names-2026.1:ioseph:yosefe` | yosefe | ioseph | Chichewa BLP (bible.com) | not found | Not shown in Chichewa results | https://www.bible.com/bible/1068/LUK.1.27 |
| `e:given-names-2026.1:ioseph:yosefu` | yosefu | ioseph | Kinyarwanda Bibiliya Yera PDF | not found | Not shown in Kinyarwanda results | https://abisezerano.com/wp-content/uploads/2018/06/bibiliya.pdf |
| `e:given-names-2026.1:loukas:luc` | luc | loukas | Biblafrique (French) | partly | "Luc" listed as a French form of Lucas (Behind the Name, single snippet), not of Loukas | https://www.behindthename.com/name/loukas |
| `e:given-names-2026.1:loukas:luka` | luka | loukas | Swahili (Shepherds Global Classroom) | partly | "Luka" seen in Lingala NWT lists; Swahili form not separately seen | https://www.churchofjesuschrist.org/study/scriptures/quad?lang=lin |
| `e:given-names-2026.1:malakhi:malachie` | malachie | malakhi | LSG 1910 (ebible USFM) | supports | "Malachie" listed as a French respelling (Ancestry / Behind the Name snippets; single source) | https://www.ancestry.com/first-name-meaning/malichi ; https://www.behindthename.com/name/Malachi |
| `e:given-names-2026.1:malakhi:malaki` | malaki | malakhi | Swahili ULB | partly | "Malaki" seen in the Lingala NWT list; Swahili form not seen | https://biblehub.com/hebrew/4401.htm |
| `e:given-names-2026.1:malakhi:malashi` | malashi | malakhi | Lingala Bible (ebible) | not found | Not shown in Lingala results | https://ebible.org/details.php?id=lin |
| `e:given-names-2026.1:maria:mariamu` | mariamu | maria | TKU (Mathayo 1) | supports | "Mariamu" in the Swahili 1921 Matthew 1 text (bible.com) | https://www.bible.com/ig/bible-verses/3048/MAT.1.SWZZB1921 |
| `e:given-names-2026.1:maria:marie` | marie | maria | LSG 1910 (Bible Gateway) | supports | Behind the Name: French Marie from Latin Maria/Mariam (single snippet) | https://www.behindthename.com/name/mary |
| `e:given-names-2026.1:maria:mary` | mary | maria | KJV / NIV (Bible Gateway) | supports | Behind the Name: English Mary from Maria/Mariam | https://www.behindthename.com/name/mary |
| `e:given-names-2026.1:nahum:nahumu` | nahumu | nahum | Swahili ULB | not found | Nahum/Nahumu not shown in Swahili results | https://ebible.org/details.php?id=swhulb |
| `e:given-names-2026.1:nahum:naumi` | naumi | nahum | Lingala Bible (ebible) | not found | Not shown in Lingala results | https://ebible.org/details.php?id=lin |
| `e:given-names-2026.1:paulos:paul` | paul | paulos | KJV (bible.com) | supports | Paulos is the Biblical Greek form of Paul (Abarim; Biblehub Strong's 3972) | https://abarim-publications.com/Meaning/Paul.html ; https://biblehub.com/greek/3972.htm |
| `e:given-names-2026.1:paulos:paulo` | paulo | paulos | Swahili (Shepherds Global Classroom) | partly | Greek Paulos supported; Swahili "Paulo" not seen | https://biblehub.com/greek/3972.htm |
| `e:given-names-2026.1:paulos:pawulo` | pawulo | paulos | Kinyarwanda Bibiliya Yera PDF | not found | Not shown in Kinyarwanda results | https://abisezerano.com/wp-content/uploads/2018/06/bibiliya.pdf |
| `e:given-names-2026.1:yehezkel:ezekieli` | ezekieli | yehezkel | Swahili ULB | partly | Hebrew Yechezkel supported (Behind the Name); Swahili form not seen | https://www.behindthename.com/name/yechezkel/comments |
| `e:given-names-2026.1:yehezkel:ezekiyeli` | ezekiyeli | yehezkel | Kinyarwanda Bibiliya Yera PDF | supports | "Ezekiyeli" in a Kinyarwanda NWT index (single index; cited Bible not opened) | https://www.jw.org/rw/isomero/bibiliya/nwt/ibitabo/ |
| `e:given-names-2026.1:yehoshua:joshua` | joshua | yehoshua | WEB (ebible USFM) | supports | Behind the Name: English Joshua from Yehoshua/Yoshua | https://www.behindthename.com/name/Joshua |
| `e:given-names-2026.1:yehoshua:jozue` | jozue | yehoshua | Lingala Bible (ebible) | not found | Not shown; Lingala NWT uses Yosua | https://www.jw.org/ln/Biblioteke/biblia/nwt/ |
| `e:given-names-2026.1:yehoshua:yoshua` | yoshua | yehoshua | Swahili ULB | partly | Hebrew variant Yoshua supported; Swahili form not seen | https://blueletterbible.org/lexicon/h3091/esv/tr/0-2 |
| `e:given-names-2026.1:yehoshua:yosuwa` | yosuwa | yehoshua | Kinyarwanda Bibiliya Yera PDF | not found | Not shown in Kinyarwanda results | https://abisezerano.com/wp-content/uploads/2018/06/bibiliya.pdf |
| `e:given-names-2026.1:yehoshua:yoswa` | yoswa | yehoshua | Chichewa Bible (ebible) | supports | "Yoswa" in the Chichewa NWT (ny) book index | https://www.jw.org/ny/laibulale/baibulo/nwt/mabuku/ |
| `e:given-names-2026.1:yeshayahu:esaie` | esaie | yeshayahu | LSG 1910 (ebible USFM) | supports | "Ésaïe" / "Esaïe" in French book lists (accent-less variant) | https://www.bible.audio/affichage-multi-bible.php |
| `e:given-names-2026.1:yeshayahu:ezayi` | ezayi | yeshayahu | Lingala Bible (ebible) | not found | Not shown; Lingala NWT uses Yisaya | https://www.jw.org/ln/Biblioteke/biblia/nwt/ |
| `e:given-names-2026.1:yeshayahu:isaiah` | isaiah | yeshayahu | WEB (ebible USFM) | partly | identity form; no separate search run | https://ebible.org/details.php?id=engwebp |
| `e:given-names-2026.1:yeshayahu:isaya` | isaya | yeshayahu | Swahili ULB | not found | Not shown in Swahili results | https://ebible.org/details.php?id=swhulb |
| `e:given-names-2026.1:yirmeyahu:jeremi` | jeremi | yirmeyahu | Lingala Bible (ebible) | not found | Not shown; Lingala NWT uses Yirimia | https://www.jw.org/ln/Biblioteke/biblia/nwt/ |
| `e:given-names-2026.1:yirmeyahu:jeremiah` | jeremiah | yirmeyahu | WEB (ebible USFM) | partly | identity form; no separate search run | https://ebible.org/details.php?id=engwebp |
| `e:given-names-2026.1:yirmeyahu:jeremie` | jeremie | yirmeyahu | LSG 1910 (ebible USFM) | supports | "Jérémie" in French book lists (single snippet) | https://www.bible.audio/affichage-multi-bible.php |
| `e:given-names-2026.1:yirmeyahu:yeremia` | yeremia | yirmeyahu | Swahili ULB | not found | Not shown in Swahili results | https://ebible.org/details.php?id=swhulb |
| `e:given-names-2026.1:yoel:joel-0f2be1` | joel-0f2be1 | yoel | LSG 1910 (ebible USFM) | supports | "Joël" in French book lists (single snippet) | https://www.bible.audio/affichage-multi-bible.php |
| `e:given-names-2026.1:yoel:joeli` | joeli | yoel | Swahili ULB | not found | Not shown in Swahili results | https://ebible.org/details.php?id=swhulb |
| `e:given-names-2026.1:yoel:yoweli` | yoweli | yoel | Chichewa Bible (ebible) | supports | "Yoweli" in the Chichewa NWT (ny) book list | https://www.jw.org/ny/laibulale/baibulo/bi12/ |
| `e:given-names-2026.1:yonah:jonah` | jonah | yonah | WEB (ebible USFM) | partly | identity form; no separate search run | https://ebible.org/details.php?id=engwebp |
| `e:given-names-2026.1:yonah:yona` | yona | yonah | Swahili ULB | partly | "Yona" seen in Chichewa and Kinyarwanda NWT indexes; Swahili form not seen | https://www.jw.org/ny/laibulale/baibulo/nwt/mabuku/yona/ |

## Single-sourced claims
These rest on one search snippet or one index page, and should be re-checked against the cited file before any use:
- `ezra:esdras` (LSG "Esdras", French list snippet).
- `hoshea:osee`, `yeshayahu:esaie`, `yirmeyahu:jeremie`, `yoel:joel-0f2be1` (LSG French forms, from one bible.audio list page).
- `malakhi:malachie` ("Malachie" as a respelling, from Ancestry and Behind the Name snippets).
- `maria:marie`, `maria:mary`, `ioseph:joseph` (Behind the Name entries seen only as snippets).
- `daniel:daniyeli`, `ezra:ezira`, `haggai:hagayi`, `yehezkel:ezekiyeli` (Kinyarwanda forms from a jw.org NWT index, not the cited Bibiliya Yera PDF).
- `loukas:luc` ("Luc" as a French form of Lucas, not Loukas).
- `paulos:paul` relies on Abarim and Biblehub, which were seen only as snippets.

## Gaps and what would close them
- The cited ebible.org USFM files and the Bibiliya Yera PDF were not opened. A check that reads the running-header lines of these files would settle most "partly" and "not found" rows.
- Swahili forms (Yohana, Nahumu, Isaya, Yeremia, Joeli, Ezekieli, Yoshua, Paulo, Malaki, Yona) and Lingala forms (Esidrasi, Aje, Oze, Jozue, Ezayi, Jeremi, Malashi, Naumi) were not found in the searches. Searching by name in a Swahili or Lingala Bible index, or opening the Biblica PDF directly, is the next step.
- Identity forms (English WEB/KJV names) were marked partly without a dedicated search. They are trivially the same name, so this is low risk, but no web source is cited for them here.
- The jw.org pages are NWT indexes. They show the name form in that language but are not the Bible editions the edges cite.
