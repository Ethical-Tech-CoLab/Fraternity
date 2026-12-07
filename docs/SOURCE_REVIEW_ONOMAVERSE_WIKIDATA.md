# Source review: Onomaverse and Wikidata (7 Dec 2026)

Done for the week 5 item "candidate sources" (`TIMETABLE.md`). Web sources only (Tavily, summaries of the publishers' own pages). No data has been imported. No edge in the graph cites either source.

## Onomaverse (onomaverse.com; datasets on GitHub, Hugging Face, Figshare)
- **Licence:** CC BY 4.0. Attribution is required ("Names data from Onomaverse, licensed CC BY 4.0"). Compatible with our data licence (CC BY 4.0).
- **Contents:** name frequencies by country (shares and ranks only), multilingual transliterations (about 1.1 million rows), gender inference, a name-equivalence graph (about 73,500 rows), name days. The datasets contain **no meanings or etymology**.
- **Provenance:** the publisher says frequencies come from civil registration records, electoral rolls and other public administrative datasets in its countries. It states that the counts are "coverage-limited estimates, not a census", and it publishes shares, not head counts.
- **Version:** v2026.10 (October 2026), with checksums and a DOI (Zenodo).
- **Inconsistency to note:** the dataset pages say 38,067 names in 103 countries; the website says about 34,000 names in 106 countries. Use the dataset's own README for the figures.
- **Weak point for us:** the name-equivalence graph is the part we would use, and its per-row sources are not checked yet. Before any use: read the README of `name-equivalence`, check whether each row cites a source, and confirm how equivalence is decided.
- **Verdict:** usable as a candidate source for frequencies and transliterations (aggregates only, as for CongoNames). The equivalence graph is usable only after its per-row sources are checked. Not used yet.

## Wikidata (wikidata.org)
- **Licence:** CC0 for structured data (statements, labels, aliases). No attribution is required; the project still keeps attribution text.
- **Contents:** labels and aliases in many languages, with statements from community editors.
- **Project rule:** Wikidata is a wiki. The project's rule (Wikipedia is not a source; wikis are pointers only) applies. Wikidata can point to a primary source, but it cannot be cited as the source of a name relationship.
- **Verdict:** a pointer only. Not used as a source of name edges. It may help find a link to a primary source (a registry or a dictionary), which must then be checked.

## What this means for the graph
- No new edges from either source this semester.
- Onomaverse frequencies may later help the naming profiles (aggregates only, deleting raw data after use, as with CongoNames).
- Onomaverse equivalence rows, if used, must enter as `proposed` edges with their own source (for example "Onomaverse, name-equivalence, v2026.10") and go through the investigator review.

## Still open
- Read the `name-equivalence` README and its row-level sources (who decided each equivalence, and how).
- Confirm the frequency figures against the dataset itself, not only the website.

## Update (7 Dec 2026): the name-equivalence graph, read from the publisher's pages

- **Columns:** `name_id`, `name`, `type` (forename or surname), `related_id`, `related_name`, `relation`. The `relation` values are `variant`, `similar` or `cultural_equivalent`.
- **There is no source column.** Each row gives a link between two names and its type, but not who decided it, from which record, or how. The per-row source is therefore **not available** in the published columns.
- The folder README links to the full release and to a 50-row sample; its text on method was not read in this pass.
- **Consequence:** the equivalence graph cannot be used as evidence for an edge. A row would need its own source (a dictionary, a registry or an official list) before it enters the graph. Its `similar` relation is too loose to count as a name equivalence.
- **Revised verdict:** frequencies and transliterations: usable as aggregates (with attribution). Equivalence graph: not usable as a source of edges; at most a list of candidates to check against primary sources, one by one.
