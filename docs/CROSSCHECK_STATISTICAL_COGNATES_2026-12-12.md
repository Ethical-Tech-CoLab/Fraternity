> **Correction (12 Dec 2026):** these edges are not frequency-based. Their basis was relabelled from `statistical` to `aligned` (new value) on the user's decision. Two further corrections: (1) 30 of the 256 edges are already reviewed by the investigator (28 `reviewed`, 2 `deprecated`), not all `proposed` as stated below; they were checked here again, which does not change their review status. (2) The scope statement "none were excluded" is therefore wrong for those 30.

# Cross-check of the 256 statistical cognate edges (12 Dec 2026)

Web check of the `historical_cognate_of` edges with `confidence_basis: statistical` in `namebridge/data/graph/edges.jsonl`. Edges whose id appears in `namebridge/data/reviews/reviews.jsonl` were excluded (none were, so all 256 are in scope). All 256 have `review_status: proposed`. No file under `namebridge/data/` or `namebridge/src/` was changed, no `review_status` was changed, and nothing was committed.

## Scope and method
- Scope: 256 edges, grouped into 76 target forms (`to`), each a Bible-based name in the `given-names-2026.1` dataset (regions CD, BI, RW, MW; confidence 0.4 on every edge).
- Tool: WebSearch only (standard mode). Tavily was not used. One search per target form (76 searches), with the from-forms of that target judged against the same results.
- Verdicts: **supports** = a web result shows the from-form as a spelling, transliteration or language form of the same name, as the target or its Greek/English rendering. **partly** = the target name is supported, but the exact from-form was not seen in any result. **not found** = the from-form was not seen, and no result supported it. **contradicts** = a source says the opposite (none found).
- Wikipedia was not used for any verdict. Wikipedia appeared in result lists and in some snippets; where a form appeared only in a Wikipedia snippet, it was treated as not seen (so the verdict is "partly" or "not found").
- Privacy: queries used Bible name forms only. Results about named modern individuals were ignored.

## Important: the statistical basis is not a frequency list
The brief described these edges as coming from published frequency lists (for example, CongoNames). The edges do not. Their `source_excerpt_or_locator` says each edge comes from count alignment with the World English Bible in passages where the person is the main character (`scripts/align_bible_names.py`), with count within +/-40% and Jaro-Winkler similarity of at least 0.6, and the edge is marked "statistical, pre-screened, not reviewed". The cited sources are Bible editions (eBible USFM, Louis Segond 1910, WEB, Swahili ULB, Lingala, Chichewa, and the Kinyarwanda Bibiliya Yera PDF). None of the 256 edges cites a name-frequency source such as CongoNames. The web check therefore tests whether the form is a real name form in that language, not whether the edge matches population name frequencies.

## Summary
| Verdict | Edges |
|---|---|
| supports | 90 |
| partly | 162 |
| not found | 4 |
| contradicts | 0 |
| **Total checked** | **256** |

## Per-edge results
| Edge id | From | To | Cited source | Verdict | URL |
|---|---|---|---|---|---|
| `e:given-names-2026.1:adam:adam` | adam | adam | LSG 1910, WEB | supports | https://biblehub.com/hebrew/121.htm |
| `e:given-names-2026.1:aharon:aroni` | aroni | aharon | Swahili ULB, Kinyarwanda PDF | partly | https://biblehub.com/hebrew/175.htm |
| `e:given-names-2026.1:ahav:achab` | achab | ahav | LSG 1910 | supports | https://biblehub.com/hebrew/256.htm |
| `e:given-names-2026.1:ahav:ahab` | ahab | ahav | WEB | supports | https://biblehub.com/hebrew/256.htm |
| `e:given-names-2026.1:ahav:ahabu` | ahabu | ahav | Swahili ULB, Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/256.htm |
| `e:given-names-2026.1:akylas:akilasi` | akilasi | akylas | Lingala | partly | https://biblehub.com/greek/207.htm |
| `e:given-names-2026.1:akylas:akwila` | akwila | akylas | Swahili ULB, Kinyarwanda PDF | partly | https://biblehub.com/greek/207.htm |
| `e:given-names-2026.1:akylas:aquila` | aquila | akylas | WEB | supports | https://biblehub.com/greek/207.htm |
| `e:given-names-2026.1:akylas:aquilas` | aquilas | akylas | LSG 1910 | supports | https://biblehub.com/greek/207.htm |
| `e:given-names-2026.1:ananias:anania` | anania | ananias | Swahili ULB | partly | https://biblehub.com/strongs/greek/367.htm |
| `e:given-names-2026.1:ananias:ananias` | ananias | ananias | LSG 1910, WEB | supports | https://biblehub.com/strongs/greek/367.htm |
| `e:given-names-2026.1:ananias:ananiasi` | ananiasi | ananias | Lingala | partly | https://biblehub.com/strongs/greek/367.htm |
| `e:given-names-2026.1:ananias:ananiya` | ananiya | ananias | Kinyarwanda PDF | partly | https://biblehub.com/strongs/greek/367.htm |
| `e:given-names-2026.1:ananias:hananiya` | hananiya | ananias | Chichewa | partly | https://biblehub.com/strongs/greek/367.htm |
| `e:given-names-2026.1:andreas:andereya` | andereya | andreas | Kinyarwanda PDF | partly | https://biblehub.com/greek/406.htm |
| `e:given-names-2026.1:andreas:andre` | andre | andreas | Lingala | partly | https://biblehub.com/greek/406.htm |
| `e:given-names-2026.1:andreas:andre-7d9183` | andre-7d9183 | andreas | LSG 1910 | partly | https://biblehub.com/greek/406.htm |
| `e:given-names-2026.1:andreas:andrea` | andrea | andreas | Swahili ULB | supports | https://biblehub.com/greek/406.htm |
| `e:given-names-2026.1:andreas:andrew` | andrew | andreas | WEB | supports | https://biblehub.com/greek/406.htm |
| `e:given-names-2026.1:andreas:andreya` | andreya | andreas | Chichewa | partly | https://biblehub.com/greek/406.htm |
| `e:given-names-2026.1:apollos:apollos` | apollos | apollos | LSG 1910, WEB | supports | https://biblehub.com/strongs/new/greek/625.htm |
| `e:given-names-2026.1:apollos:apolo` | apolo | apollos | Swahili ULB, Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/strongs/new/greek/625.htm |
| `e:given-names-2026.1:apollos:apolosi` | apolosi | apollos | Lingala | partly | https://biblehub.com/strongs/new/greek/625.htm |
| `e:given-names-2026.1:avigayil:abigail` | abigail | avigayil | WEB | supports | https://biblehub.com/hebrew/26.htm |
| `e:given-names-2026.1:avigayil:abigail-5e3fed` | abigail-5e3fed | avigayil | LSG 1910 | supports | https://biblehub.com/hebrew/26.htm |
| `e:given-names-2026.1:avigayil:abigaili` | abigaili | avigayil | Swahili ULB | partly | https://biblehub.com/hebrew/26.htm |
| `e:given-names-2026.1:avigayil:abigayeli` | abigayeli | avigayil | Chichewa | partly | https://biblehub.com/hebrew/26.htm |
| `e:given-names-2026.1:avigayil:abigayili` | abigayili | avigayil | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/26.htm |
| `e:given-names-2026.1:avner:abineri` | abineri | avner | Lingala, Chichewa | partly | https://biblehub.com/hebrew/74.htm |
| `e:given-names-2026.1:avner:abner` | abner | avner | LSG 1910, WEB | supports | https://biblehub.com/hebrew/74.htm |
| `e:given-names-2026.1:avner:abneri` | abneri | avner | Swahili ULB | partly | https://biblehub.com/hebrew/74.htm |
| `e:given-names-2026.1:avner:abuneri` | abuneri | avner | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/74.htm |
| `e:given-names-2026.1:avraham:abraham` | abraham | avraham | LSG 1910, WEB, Swahili ULB | supports | https://www.ancestry.com/first-name-meaning/abraham |
| `e:given-names-2026.1:avraham:abrahamu` | abrahamu | avraham | Chichewa | partly | https://www.ancestry.com/first-name-meaning/abraham |
| `e:given-names-2026.1:avraham:abrayami` | abrayami | avraham | Lingala | partly | https://www.ancestry.com/first-name-meaning/abraham |
| `e:given-names-2026.1:avraham:aburahamu` | aburahamu | avraham | Kinyarwanda PDF | partly | https://www.ancestry.com/first-name-meaning/abraham |
| `e:given-names-2026.1:avshalom:abisalomi` | abisalomi | avshalom | Lingala | partly | https://biblehub.com/hebrew/53.htm |
| `e:given-names-2026.1:avshalom:abisalomu` | abisalomu | avshalom | Chichewa | partly | https://biblehub.com/hebrew/53.htm |
| `e:given-names-2026.1:avshalom:absalomu` | absalomu | avshalom | Swahili ULB | partly | https://biblehub.com/hebrew/53.htm |
| `e:given-names-2026.1:avshalom:abusalomu` | abusalomu | avshalom | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/53.htm |
| `e:given-names-2026.1:barnabas:barinaba` | barinaba | barnabas | Kinyarwanda PDF | partly | https://biblehub.com/greek/921.htm |
| `e:given-names-2026.1:barnabas:barnaba` | barnaba | barnabas | Swahili ULB | partly | https://biblehub.com/greek/921.htm |
| `e:given-names-2026.1:barnabas:barnabas` | barnabas | barnabas | LSG 1910, WEB | supports | https://biblehub.com/greek/921.htm |
| `e:given-names-2026.1:binyamin:benjame` | benjame | binyamin | Lingala | partly | https://biblehub.com/hebrew/1144.htm |
| `e:given-names-2026.1:binyamin:benjamin` | benjamin | binyamin | LSG 1910, WEB | partly | https://biblehub.com/hebrew/1144.htm |
| `e:given-names-2026.1:binyamin:benjamini` | benjamini | binyamin | Swahili ULB, Chichewa | partly | https://biblehub.com/hebrew/1144.htm |
| `e:given-names-2026.1:binyamin:benyamini` | benyamini | binyamin | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/1144.htm |
| `e:given-names-2026.1:boaz:boaz` | boaz | boaz | LSG 1910, WEB | supports | https://biblehub.com/hebrew/1162.htm |
| `e:given-names-2026.1:boaz:bowazi` | bowazi | boaz | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/1162.htm |
| `e:given-names-2026.1:dawid:daudi` | daudi | dawid | Swahili ULB | partly | https://biblehub.com/hebrew/1732.htm |
| `e:given-names-2026.1:dawid:david` | david | dawid | LSG 1910, WEB | supports | https://biblehub.com/hebrew/1732.htm |
| `e:given-names-2026.1:dawid:davide` | davide | dawid | Chichewa | partly | https://biblehub.com/hebrew/1732.htm |
| `e:given-names-2026.1:dawid:davidi` | davidi | dawid | Lingala | partly | https://biblehub.com/hebrew/1732.htm |
| `e:given-names-2026.1:devorah:debora` | debora | devorah | Lingala, Swahili ULB, Kinyarwanda PDF | partly | https://biblehub.com/hebrew/1683.htm |
| `e:given-names-2026.1:devorah:deborah` | deborah | devorah | WEB | supports | https://biblehub.com/hebrew/1683.htm |
| `e:given-names-2026.1:dinah:dina` | dina | dinah | LSG 1910, Lingala, Swahili ULB | partly | https://biblehub.com/hebrew/1783.htm |
| `e:given-names-2026.1:efrayim:efrahimu` | efrahimu | efrayim | Swahili ULB | partly | https://biblehub.com/hebrew/669.htm |
| `e:given-names-2026.1:efrayim:efrayimi` | efrayimi | efrayim | Lingala | partly | https://biblehub.com/hebrew/669.htm |
| `e:given-names-2026.1:efrayim:efurayimu` | efurayimu | efrayim | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/669.htm |
| `e:given-names-2026.1:efrayim:ephraim` | ephraim | efrayim | WEB | supports | https://biblehub.com/hebrew/669.htm |
| `e:given-names-2026.1:efrayim:ephraim-e1180e` | ephraim-e1180e | efrayim | LSG 1910 | supports | https://biblehub.com/hebrew/669.htm |
| `e:given-names-2026.1:eli:eli` | eli | eli | WEB, Lingala, Swahili ULB, Kinyarwanda PDF, Chichewa | supports | https://biblehub.com/hebrew/5941.htm |
| `e:given-names-2026.1:eli:eli-674547` | eli-674547 | eli | LSG 1910 | supports | https://biblehub.com/hebrew/5941.htm |
| `e:given-names-2026.1:elisha:elisha` | elisha | elisha | WEB | supports | https://behindthename.com/name/elisha |
| `e:given-names-2026.1:elisheva:elisabeth` | elisabeth | elisheva | LSG 1910 | supports | https://www.behindthename.com/name/elisheva |
| `e:given-names-2026.1:elisheva:elizabeth` | elizabeth | elisheva | WEB | supports | https://www.behindthename.com/name/elisheva |
| `e:given-names-2026.1:elisheva:elizabeti` | elizabeti | elisheva | Lingala, Swahili ULB, Kinyarwanda PDF, Chichewa | partly | https://www.behindthename.com/name/elisheva |
| `e:given-names-2026.1:eliyahu:elie` | elie | eliyahu | LSG 1910 | partly | https://biblehub.com/hebrew/452.htm |
| `e:given-names-2026.1:eliyahu:elijah` | elijah | eliyahu | WEB | supports | https://biblehub.com/hebrew/452.htm |
| `e:given-names-2026.1:eliyahu:eliya` | eliya | eliyahu | Swahili ULB, Kinyarwanda PDF | partly | https://biblehub.com/hebrew/452.htm |
| `e:given-names-2026.1:esav:esau` | esau | esav | WEB, Swahili ULB, Chichewa | supports | https://biblehub.com/hebrew/6215.htm |
| `e:given-names-2026.1:esav:esau-ccce32` | esau-ccce32 | esav | LSG 1910 | supports | https://biblehub.com/hebrew/6215.htm |
| `e:given-names-2026.1:esav:ezawu` | ezawu | esav | Lingala | partly | https://biblehub.com/hebrew/6215.htm |
| `e:given-names-2026.1:felix:felike` | felike | felix | Chichewa | partly | https://biblehub.com/greek/5344.htm |
| `e:given-names-2026.1:felix:feliki` | feliki | felix | Swahili ULB, Kinyarwanda PDF | partly | https://biblehub.com/greek/5344.htm |
| `e:given-names-2026.1:felix:felix` | felix | felix | WEB | supports | https://biblehub.com/greek/5344.htm |
| `e:given-names-2026.1:felix:felix-48e556` | felix-48e556 | felix | LSG 1910 | supports | https://biblehub.com/greek/5344.htm |
| `e:given-names-2026.1:festos:fesito` | fesito | festos | Kinyarwanda PDF | partly | https://biblehub.com/greek/5347.htm |
| `e:given-names-2026.1:festos:festisi` | festisi | festos | Lingala | partly | https://biblehub.com/greek/5347.htm |
| `e:given-names-2026.1:festos:festo` | festo | festos | Swahili ULB, Chichewa | partly | https://biblehub.com/greek/5347.htm |
| `e:given-names-2026.1:festos:festus` | festus | festos | LSG 1910, WEB | supports | https://biblehub.com/greek/5347.htm |
| `e:given-names-2026.1:gidon:gedeon` | gedeon | gidon | LSG 1910 | supports | https://biblehub.com/hebrew/1439.htm |
| `e:given-names-2026.1:gidon:gideon` | gideon | gidon | WEB | supports | https://biblehub.com/hebrew/1439.htm |
| `e:given-names-2026.1:gidon:gideoni` | gideoni | gidon | Swahili ULB | partly | https://biblehub.com/hebrew/1439.htm |
| `e:given-names-2026.1:gidon:gideyoni` | gideyoni | gidon | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/1439.htm |
| `e:given-names-2026.1:golyat:goliathi` | goliathi | golyat | Swahili ULB | partly | https://biblehub.com/hebrew/1555.htm |
| `e:given-names-2026.1:golyat:goliati` | goliati | golyat | Lingala, Chichewa | partly | https://biblehub.com/hebrew/1555.htm |
| `e:given-names-2026.1:haman:amani` | amani | haman | Lingala | not found | https://biblehub.com/hebrew/2001.htm |
| `e:given-names-2026.1:haman:haman` | haman | haman | LSG 1910, WEB | supports | https://biblehub.com/hebrew/2001.htm |
| `e:given-names-2026.1:haman:hamani` | hamani | haman | Swahili ULB, Kinyarwanda PDF, Chichewa | not found | https://biblehub.com/hebrew/2001.htm |
| `e:given-names-2026.1:hannah:anne` | anne | hannah | LSG 1910 | partly | https://biblehub.com/hebrew/2584.htm |
| `e:given-names-2026.1:hannah:hana` | hana | hannah | Swahili ULB, Kinyarwanda PDF | partly | https://biblehub.com/hebrew/2584.htm |
| `e:given-names-2026.1:hevel:abel` | abel | hevel | LSG 1910, WEB | supports | https://biblehub.com/hebrew/1893.htm |
| `e:given-names-2026.1:hevel:abele` | abele | hevel | Lingala, Chichewa | partly | https://biblehub.com/hebrew/1893.htm |
| `e:given-names-2026.1:hevel:habili` | habili | hevel | Swahili ULB | partly | https://biblehub.com/hebrew/1893.htm |
| `e:given-names-2026.1:hizqiyahu:ezekiasi` | ezekiasi | hizqiyahu | Lingala | partly | https://biblehub.com/hebrew/2396.htm |
| `e:given-names-2026.1:hizqiyahu:hezekia` | hezekia | hizqiyahu | Swahili ULB | partly | https://biblehub.com/hebrew/2396.htm |
| `e:given-names-2026.1:hizqiyahu:hezekiah` | hezekiah | hizqiyahu | WEB | supports | https://biblehub.com/hebrew/2396.htm |
| `e:given-names-2026.1:hizqiyahu:hezekiya` | hezekiya | hizqiyahu | Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/2396.htm |
| `e:given-names-2026.1:ioseph:jozefi` | jozefi | ioseph | Lingala | not found | https://biblehub.com/hebrew/3130.htm |
| `e:given-names-2026.1:izevel:jezabel` | jezabel | izevel | LSG 1910 | partly | https://biblehub.com/hebrew/348.htm |
| `e:given-names-2026.1:izevel:jezabeli` | jezabeli | izevel | Lingala | partly | https://biblehub.com/hebrew/348.htm |
| `e:given-names-2026.1:izevel:jezebel` | jezebel | izevel | WEB | supports | https://biblehub.com/hebrew/348.htm |
| `e:given-names-2026.1:izevel:yezebeli` | yezebeli | izevel | Swahili ULB, Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/348.htm |
| `e:given-names-2026.1:kalev:caleb` | caleb | kalev | LSG 1910, WEB | supports | https://biblehub.com/hebrew/3612.htm |
| `e:given-names-2026.1:kalev:kalebu` | kalebu | kalev | Swahili ULB | partly | https://biblehub.com/hebrew/3612.htm |
| `e:given-names-2026.1:kornelios:cornelius` | cornelius | kornelios | WEB | supports | https://biblehub.com/greek/2883.htm |
| `e:given-names-2026.1:kornelios:kornelio` | kornelio | kornelios | Swahili ULB | partly | https://biblehub.com/greek/2883.htm |
| `e:given-names-2026.1:kornelios:koruneliyo` | koruneliyo | kornelios | Kinyarwanda PDF | partly | https://biblehub.com/greek/2883.htm |
| `e:given-names-2026.1:lavan:laban` | laban | lavan | LSG 1910, WEB | supports | https://biblehub.com/hebrew/3837.htm |
| `e:given-names-2026.1:lazaros:lazare` | lazare | lazaros | LSG 1910 | supports | https://biblehub.com/greek/2976.htm |
| `e:given-names-2026.1:lazaros:lazaro` | lazaro | lazaros | Kinyarwanda PDF | partly | https://biblehub.com/greek/2976.htm |
| `e:given-names-2026.1:lazaros:lazarus` | lazarus | lazaros | WEB | supports | https://biblehub.com/greek/2976.htm |
| `e:given-names-2026.1:leah:lea` | lea | leah | Lingala, Swahili ULB | supports | https://biblehub.com/hebrew/3812.htm |
| `e:given-names-2026.1:leah:lea-8a7166` | lea-8a7166 | leah | LSG 1910 | supports | https://biblehub.com/hebrew/3812.htm |
| `e:given-names-2026.1:leah:leah` | leah | leah | WEB | supports | https://biblehub.com/hebrew/3812.htm |
| `e:given-names-2026.1:leah:leya` | leya | leah | Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/3812.htm |
| `e:given-names-2026.1:lot:lot` | lot | lot | LSG 1910, WEB | supports | https://www.biblehub.com/hebrew/3876.htm |
| `e:given-names-2026.1:lot:loti` | loti | lot | Lingala, Kinyarwanda PDF, Chichewa | not found | https://www.biblehub.com/hebrew/3876.htm |
| `e:given-names-2026.1:lot:lutu` | lutu | lot | Swahili ULB | partly | https://www.biblehub.com/hebrew/3876.htm |
| `e:given-names-2026.1:martha:marita` | marita | martha | Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/greek/3136.htm |
| `e:given-names-2026.1:martha:marte` | marte | martha | Lingala | partly | https://biblehub.com/greek/3136.htm |
| `e:given-names-2026.1:martha:martha` | martha | martha | WEB, Swahili ULB | supports | https://biblehub.com/greek/3136.htm |
| `e:given-names-2026.1:martha:marthe` | marthe | martha | LSG 1910 | supports | https://biblehub.com/greek/3136.htm |
| `e:given-names-2026.1:menashe:manase` | manase | menashe | Lingala, Swahili ULB, Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/4519.htm |
| `e:given-names-2026.1:menashe:manasse` | manasse | menashe | LSG 1910 | partly | https://biblehub.com/hebrew/4519.htm |
| `e:given-names-2026.1:menashe:manasseh` | manasseh | menashe | WEB | supports | https://biblehub.com/hebrew/4519.htm |
| `e:given-names-2026.1:miryam:miriam` | miriam | miryam | WEB | supports | https://biblehub.com/hebrew/4813.htm |
| `e:given-names-2026.1:miryam:miriami` | miriami | miryam | Lingala | partly | https://biblehub.com/hebrew/4813.htm |
| `e:given-names-2026.1:miryam:miriamu` | miriamu | miryam | Swahili ULB, Chichewa | partly | https://biblehub.com/hebrew/4813.htm |
| `e:given-names-2026.1:mordekhai:mardochee` | mardochee | mordekhai | LSG 1910 | supports | https://biblehub.com/hebrew/4782.htm |
| `e:given-names-2026.1:mordekhai:maridoshe` | maridoshe | mordekhai | Lingala | partly | https://biblehub.com/hebrew/4782.htm |
| `e:given-names-2026.1:mordekhai:modekai` | modekai | mordekhai | Swahili ULB | partly | https://biblehub.com/hebrew/4782.htm |
| `e:given-names-2026.1:mordekhai:mordecai` | mordecai | mordekhai | WEB | supports | https://biblehub.com/hebrew/4782.htm |
| `e:given-names-2026.1:mordekhai:mordekai` | mordekai | mordekhai | Chichewa | partly | https://biblehub.com/hebrew/4782.htm |
| `e:given-names-2026.1:mordekhai:moridekayi` | moridekayi | mordekhai | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/4782.htm |
| `e:given-names-2026.1:moshe:moise` | moise | moshe | LSG 1910 | partly | https://biblehub.com/hebrew/4872.htm |
| `e:given-names-2026.1:moshe:mose` | mose | moshe | Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/4872.htm |
| `e:given-names-2026.1:moshe:moses` | moses | moshe | WEB | supports | https://biblehub.com/hebrew/4872.htm |
| `e:given-names-2026.1:moshe:moyize` | moyize | moshe | Lingala | partly | https://biblehub.com/hebrew/4872.htm |
| `e:given-names-2026.1:moshe:musa` | musa | moshe | Swahili ULB | partly | https://biblehub.com/hebrew/4872.htm |
| `e:given-names-2026.1:naomi:naomi` | naomi | naomi | LSG 1910, WEB, Lingala, Swahili ULB, Chichewa | supports | https://biblehub.com/hebrew/5281.htm |
| `e:given-names-2026.1:naomi:nawomi` | nawomi | naomi | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/5281.htm |
| `e:given-names-2026.1:natan:natani` | natani | natan | Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/5416.htm |
| `e:given-names-2026.1:natan:nathan` | nathan | natan | LSG 1910, WEB | supports | https://biblehub.com/hebrew/5416.htm |
| `e:given-names-2026.1:natan:nathani` | nathani | natan | Swahili ULB | partly | https://biblehub.com/hebrew/5416.htm |
| `e:given-names-2026.1:nathanael:natanaele` | natanaele | nathanael | Lingala | partly | https://www.behindthename.com/name/nathanael/comments |
| `e:given-names-2026.1:nathanael:natanayeli` | natanayeli | nathanael | Kinyarwanda PDF | partly | https://www.behindthename.com/name/nathanael/comments |
| `e:given-names-2026.1:nathanael:natanieli` | natanieli | nathanael | Chichewa | partly | https://www.behindthename.com/name/nathanael/comments |
| `e:given-names-2026.1:nathanael:nathanael` | nathanael | nathanael | WEB | supports | https://www.behindthename.com/name/nathanael/comments |
| `e:given-names-2026.1:nathanael:nathanael-8dd70f` | nathanael-8dd70f | nathanael | LSG 1910 | supports | https://www.behindthename.com/name/nathanael/comments |
| `e:given-names-2026.1:nathanael:nathanaeli` | nathanaeli | nathanael | Swahili ULB | partly | https://www.behindthename.com/name/nathanael/comments |
| `e:given-names-2026.1:nevukhadnetsar:nabukodonozori` | nabukodonozori | nevukhadnetsar | Lingala | partly | https://biblehub.com/hebrew/5019.htm |
| `e:given-names-2026.1:nevukhadnetsar:nebucadnetsar` | nebucadnetsar | nevukhadnetsar | LSG 1910 | partly | https://biblehub.com/hebrew/5019.htm |
| `e:given-names-2026.1:nevukhadnetsar:nebuchadnezzar` | nebuchadnezzar | nevukhadnetsar | WEB | supports | https://biblehub.com/hebrew/5019.htm |
| `e:given-names-2026.1:nevukhadnetsar:nebukadinezara` | nebukadinezara | nevukhadnetsar | Chichewa | partly | https://biblehub.com/hebrew/5019.htm |
| `e:given-names-2026.1:nevukhadnetsar:nebukadinezari` | nebukadinezari | nevukhadnetsar | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/5019.htm |
| `e:given-names-2026.1:nevukhadnetsar:nebukadneza` | nebukadneza | nevukhadnetsar | Swahili ULB | partly | https://biblehub.com/hebrew/5019.htm |
| `e:given-names-2026.1:nikodemos:nekodimo` | nekodimo | nikodemos | Chichewa | partly | https://biblehub.com/greek/3530.htm |
| `e:given-names-2026.1:nikodemos:nicodeme` | nicodeme | nikodemos | LSG 1910 | partly | https://biblehub.com/greek/3530.htm |
| `e:given-names-2026.1:nikodemos:nicodemus` | nicodemus | nikodemos | WEB | supports | https://biblehub.com/greek/3530.htm |
| `e:given-names-2026.1:nikodemos:nikodemi` | nikodemi | nikodemos | Lingala | partly | https://biblehub.com/greek/3530.htm |
| `e:given-names-2026.1:nikodemos:nikodemo` | nikodemo | nikodemos | Swahili ULB | partly | https://biblehub.com/greek/3530.htm |
| `e:given-names-2026.1:noah:noa` | noa | noah | Lingala | partly | https://biblehub.com/strongs/greek/3575.htm |
| `e:given-names-2026.1:noah:noah` | noah | noah | WEB | supports | https://biblehub.com/strongs/greek/3575.htm |
| `e:given-names-2026.1:noah:noe` | noe | noah | LSG 1910 | supports | https://biblehub.com/strongs/greek/3575.htm |
| `e:given-names-2026.1:noah:nowa` | nowa | noah | Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/strongs/greek/3575.htm |
| `e:given-names-2026.1:noah:nuhu` | nuhu | noah | Swahili ULB | partly | https://biblehub.com/strongs/greek/3575.htm |
| `e:given-names-2026.1:philippos:filipo` | filipo | philippos | Lingala, Swahili ULB, Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/greek/5376.htm |
| `e:given-names-2026.1:philippos:philip` | philip | philippos | WEB | supports | https://biblehub.com/greek/5376.htm |
| `e:given-names-2026.1:philippos:philippe` | philippe | philippos | LSG 1910 | partly | https://biblehub.com/greek/5376.htm |
| `e:given-names-2026.1:priskilla:priscilla` | priscilla | priskilla | WEB | supports | https://biblehub.com/greek/4252.htm |
| `e:given-names-2026.1:priskilla:priscille` | priscille | priskilla | LSG 1910 | partly | https://biblehub.com/greek/4252.htm |
| `e:given-names-2026.1:priskilla:prisila` | prisila | priskilla | Swahili ULB | partly | https://biblehub.com/greek/4252.htm |
| `e:given-names-2026.1:priskilla:prisile` | prisile | priskilla | Lingala | partly | https://biblehub.com/greek/4252.htm |
| `e:given-names-2026.1:priskilla:purisikila` | purisikila | priskilla | Kinyarwanda PDF | partly | https://biblehub.com/greek/4252.htm |
| `e:given-names-2026.1:qayin:cain` | cain | qayin | WEB | supports | https://biblehub.com/hebrew/7014.htm |
| `e:given-names-2026.1:qayin:cain-438b5b` | cain-438b5b | qayin | LSG 1910 | supports | https://biblehub.com/hebrew/7014.htm |
| `e:given-names-2026.1:qayin:kaini` | kaini | qayin | Swahili ULB, Chichewa | partly | https://biblehub.com/hebrew/7014.htm |
| `e:given-names-2026.1:qayin:kayini` | kayini | qayin | Kinyarwanda PDF | supports | https://biblehub.com/hebrew/7014.htm |
| `e:given-names-2026.1:rahel:rachel` | rachel | rahel | LSG 1910, WEB | supports | https://blueletterbible.org/lexicon/h7354 |
| `e:given-names-2026.1:rahel:raheli` | raheli | rahel | Swahili ULB | partly | https://blueletterbible.org/lexicon/h7354 |
| `e:given-names-2026.1:rahel:rakele` | rakele | rahel | Chichewa | partly | https://blueletterbible.org/lexicon/h7354 |
| `e:given-names-2026.1:rahel:rasheli` | rasheli | rahel | Lingala, Kinyarwanda PDF | partly | https://blueletterbible.org/lexicon/h7354 |
| `e:given-names-2026.1:rehavam:rehoboam` | rehoboam | rehavam | WEB | supports | https://biblehub.com/hebrew/7346.htm |
| `e:given-names-2026.1:rehavam:rehoboamu` | rehoboamu | rehavam | Swahili ULB | partly | https://biblehub.com/hebrew/7346.htm |
| `e:given-names-2026.1:rehavam:rehobowamu` | rehobowamu | rehavam | Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/7346.htm |
| `e:given-names-2026.1:rehavam:roboam` | roboam | rehavam | LSG 1910 | supports | https://biblehub.com/hebrew/7346.htm |
| `e:given-names-2026.1:rehavam:roboami` | roboami | rehavam | Lingala | partly | https://biblehub.com/hebrew/7346.htm |
| `e:given-names-2026.1:reuven:reuben` | reuben | reuven | WEB | supports | https://www.ancestry.com/first-name-meaning/reuven |
| `e:given-names-2026.1:reuven:ruben` | ruben | reuven | LSG 1910 | supports | https://www.ancestry.com/first-name-meaning/reuven |
| `e:given-names-2026.1:reuven:rubeni` | rubeni | reuven | Swahili ULB, Kinyarwanda PDF, Chichewa | partly | https://www.ancestry.com/first-name-meaning/reuven |
| `e:given-names-2026.1:rivqah:rebeka` | rebeka | rivqah | Lingala, Swahili ULB, Kinyarwanda PDF, Chichewa | partly | https://www.ancient-hebrew.org/names/Rebekah.htm |
| `e:given-names-2026.1:rivqah:rebekah` | rebekah | rivqah | WEB | supports | https://www.ancient-hebrew.org/names/Rebekah.htm |
| `e:given-names-2026.1:sarah:sara` | sara | sarah | LSG 1910, Lingala, Swahili ULB, Kinyarwanda PDF, Chichewa | supports | https://biblehub.com/hebrew/8283.htm |
| `e:given-names-2026.1:sarah:sarah` | sarah | sarah | WEB | supports | https://biblehub.com/hebrew/8283.htm |
| `e:given-names-2026.1:shaul:saul` | saul | shaul | WEB | supports | https://biblehub.com/hebrew/7586.htm |
| `e:given-names-2026.1:shaul:saul-f17e73` | saul-f17e73 | shaul | LSG 1910 | supports | https://biblehub.com/hebrew/7586.htm |
| `e:given-names-2026.1:shaul:sauli` | sauli | shaul | Swahili ULB, Chichewa | partly | https://biblehub.com/hebrew/7586.htm |
| `e:given-names-2026.1:shaul:saulo` | saulo | shaul | Lingala | partly | https://biblehub.com/hebrew/7586.htm |
| `e:given-names-2026.1:shaul:sawuli` | sawuli | shaul | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/7586.htm |
| `e:given-names-2026.1:shimshon:samson` | samson | shimshon | LSG 1910, WEB | supports | https://biblehub.com/hebrew/8123.htm |
| `e:given-names-2026.1:shimshon:samusoni` | samusoni | shimshon | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/8123.htm |
| `e:given-names-2026.1:shlomo:salomo` | salomo | shlomo | Lingala, Kinyarwanda PDF | partly | https://mail.biblehub.com/hebrew/8010.htm |
| `e:given-names-2026.1:shlomo:salomon` | salomon | shlomo | LSG 1910 | partly | https://mail.biblehub.com/hebrew/8010.htm |
| `e:given-names-2026.1:shlomo:solomoni` | solomoni | shlomo | Chichewa | partly | https://mail.biblehub.com/hebrew/8010.htm |
| `e:given-names-2026.1:shlomo:sulemani` | sulemani | shlomo | Swahili ULB | partly | https://mail.biblehub.com/hebrew/8010.htm |
| `e:given-names-2026.1:silas:sila` | sila | silas | Kinyarwanda PDF | partly | https://biblehub.com/strongs/new/greek/4609.htm |
| `e:given-names-2026.1:silas:silas` | silas | silas | WEB | supports | https://biblehub.com/strongs/new/greek/4609.htm |
| `e:given-names-2026.1:stephanos:sitefano` | sitefano | stephanos | Kinyarwanda PDF | partly | https://biblehub.com/greek/4736.htm |
| `e:given-names-2026.1:stephanos:stephen` | stephen | stephanos | WEB | supports | https://biblehub.com/greek/4736.htm |
| `e:given-names-2026.1:tabitha:dorcas` | dorcas | tabitha | LSG 1910, WEB, Swahili ULB | supports | https://www.biblehub.com/greek/5000.htm |
| `e:given-names-2026.1:tabitha:dorika` | dorika | tabitha | Chichewa | partly | https://www.biblehub.com/greek/5000.htm |
| `e:given-names-2026.1:tabitha:dorkasi` | dorkasi | tabitha | Lingala | partly | https://www.biblehub.com/greek/5000.htm |
| `e:given-names-2026.1:tabitha:doruka` | doruka | tabitha | Kinyarwanda PDF | partly | https://www.biblehub.com/greek/5000.htm |
| `e:given-names-2026.1:thomas:thomas` | thomas | thomas | LSG 1910, WEB | supports | https://biblehub.com/topical/d/didymus.htm |
| `e:given-names-2026.1:thomas:thomaso` | thomaso | thomas | Swahili ULB | partly | https://biblehub.com/topical/d/didymus.htm |
| `e:given-names-2026.1:thomas:toma` | toma | thomas | Lingala, Kinyarwanda PDF | partly | https://biblehub.com/topical/d/didymus.htm |
| `e:given-names-2026.1:thomas:tomasi` | tomasi | thomas | Chichewa | partly | https://biblehub.com/topical/d/didymus.htm |
| `e:given-names-2026.1:yaakov:jacob` | jacob | yaakov | LSG 1910, WEB | supports | https://biblehub.com/hebrew/3290.htm |
| `e:given-names-2026.1:yaakov:jakobi` | jakobi | yaakov | Lingala | partly | https://biblehub.com/hebrew/3290.htm |
| `e:given-names-2026.1:yaakov:yakobo` | yakobo | yaakov | Swahili ULB, Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/3290.htm |
| `e:given-names-2026.1:yarovam:jeroboam-7fd7b5` | jeroboam-7fd7b5 | yarovam | LSG 1910 | partly | https://biblehub.com/hebrew/3379.htm |
| `e:given-names-2026.1:yarovam:jeroboami` | jeroboami | yarovam | Lingala | partly | https://biblehub.com/hebrew/3379.htm |
| `e:given-names-2026.1:yarovam:yeroboamu` | yeroboamu | yarovam | Swahili ULB, Chichewa | partly | https://biblehub.com/hebrew/3379.htm |
| `e:given-names-2026.1:yarovam:yerobowamu` | yerobowamu | yarovam | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/3379.htm |
| `e:given-names-2026.1:yehonatan:jonatan` | jonatan | yehonatan | Lingala | partly | https://biblehub.com/hebrew/3083.htm |
| `e:given-names-2026.1:yehonatan:yonatani` | yonatani | yehonatan | Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/3083.htm |
| `e:given-names-2026.1:yehonatan:yonathani` | yonathani | yehonatan | Swahili ULB | partly | https://biblehub.com/hebrew/3083.htm |
| `e:given-names-2026.1:yehudah:juda` | juda | yehudah | LSG 1910 | partly | https://biblehub.com/hebrew/3063.htm |
| `e:given-names-2026.1:yehudah:judah` | judah | yehudah | WEB | supports | https://biblehub.com/hebrew/3063.htm |
| `e:given-names-2026.1:yehudah:yuda` | yuda | yehudah | Swahili ULB, Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/3063.htm |
| `e:given-names-2026.1:yishai:jesse` | jesse | yishai | WEB | supports | https://biblehub.com/hebrew/3448.htm |
| `e:given-names-2026.1:yishai:yesayi` | yesayi | yishai | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/3448.htm |
| `e:given-names-2026.1:yishai:yese` | yese | yishai | Swahili ULB, Chichewa | partly | https://biblehub.com/hebrew/3448.htm |
| `e:given-names-2026.1:yishmael:ishimayeli` | ishimayeli | yishmael | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/3458.htm |
| `e:given-names-2026.1:yishmael:ishmael` | ishmael | yishmael | WEB | supports | https://biblehub.com/hebrew/3458.htm |
| `e:given-names-2026.1:yishmael:isimaeli` | isimaeli | yishmael | Lingala | partly | https://biblehub.com/hebrew/3458.htm |
| `e:given-names-2026.1:yishmael:ismael` | ismael | yishmael | LSG 1910 | partly | https://biblehub.com/hebrew/3458.htm |
| `e:given-names-2026.1:yishmael:ismaeli` | ismaeli | yishmael | Chichewa | partly | https://biblehub.com/hebrew/3458.htm |
| `e:given-names-2026.1:yitshaq:isaac` | isaac | yitshaq | LSG 1910, WEB | supports | https://biblehub.com/hebrew/3327.htm |
| `e:given-names-2026.1:yitshaq:isaka` | isaka | yitshaq | Swahili ULB, Kinyarwanda PDF | partly | https://biblehub.com/hebrew/3327.htm |
| `e:given-names-2026.1:yitshaq:isake` | isake | yitshaq | Chichewa | partly | https://biblehub.com/hebrew/3327.htm |
| `e:given-names-2026.1:yitshaq:izaki` | izaki | yitshaq | Lingala | partly | https://biblehub.com/hebrew/3327.htm |
| `e:given-names-2026.1:yoav:joab` | joab | yoav | LSG 1910, WEB | supports | https://biblehub.com/hebrew/3097.htm |
| `e:given-names-2026.1:yoav:yoabu` | yoabu | yoav | Swahili ULB | partly | https://biblehub.com/hebrew/3097.htm |
| `e:given-names-2026.1:yoav:yowabu` | yowabu | yoav | Kinyarwanda PDF, Chichewa | partly | https://biblehub.com/hebrew/3097.htm |
| `e:given-names-2026.1:yoshiyahu:josiah` | josiah | yoshiyahu | WEB | supports | https://biblehub.com/hebrew/2977.htm |
| `e:given-names-2026.1:yoshiyahu:josias` | josias | yoshiyahu | LSG 1910 | supports | https://biblehub.com/hebrew/2977.htm |
| `e:given-names-2026.1:yoshiyahu:yosiya` | yosiya | yoshiyahu | Kinyarwanda PDF | partly | https://biblehub.com/hebrew/2977.htm |
| `e:given-names-2026.1:zakchaios:zacchaeus` | zacchaeus | zakchaios | WEB | supports | https://biblehub.com/greek/2195.htm |
| `e:given-names-2026.1:zakchaios:zakeyu` | zakeyu | zakchaios | Chichewa | partly | https://biblehub.com/greek/2195.htm |
| `e:given-names-2026.1:zerubbavel:zerubabeli` | zerubabeli | zerubbavel | Swahili ULB, Chichewa | partly | https://biblehub.com/hebrew/2216.htm |
| `e:given-names-2026.1:zerubbavel:zerubbabel` | zerubbabel | zerubbavel | WEB | partly | https://biblehub.com/hebrew/2216.htm |
| `e:given-names-2026.1:zerubbavel:zorobabel` | zorobabel | zerubbavel | LSG 1910 | supports | https://biblehub.com/hebrew/2216.htm |
| `e:given-names-2026.1:zerubbavel:zorobabeli` | zorobabeli | zerubbavel | Lingala | partly | https://biblehub.com/hebrew/2216.htm |

## Caveats
- **URLs are group lookups.** The URL is the lexicon or name page for the target form. It shows the target, not always the from-form. Each verdict rests on the search results for that target, not on the URL alone.
- **Search limits.** Lingala, Swahili, Kinyarwanda and Chichewa forms are poorly covered by web search. Most "partly" verdicts on those languages mean the target is supported and the local form was not seen. This is a search limit, not evidence against the edge.
- **Identity forms.** Where the from-form is the same as an English or French name (for example adam, eli, sarah, thomas), the result shows the name, not a separate cognate claim. These were scored "supports" only when the same form appeared as a name form in a result.
- **Cited files not opened.** The cited Bible files were not opened. Verdicts rest on lexicon and name-site results.
- **Single-sourced or thin claims.** Several verdicts rest on one name-site snippet (Ancestry, Behind the Name, MomJunction) rather than a lexicon: Abraham/Avraham variants, Sarah/Sara, Elisabeth, Martha/Marthe, Mordecai/Mardochee, Josias, Nathan/Nathanael spelling, Akylas/Aquilas (YLT only), Noe/Noah, Cain/Kayin (HNV only), and Silas/Silvanus. These are listed under the single-sourced claims below.
- **Not found, not refuted.** The four not-found edges (haman to amani and hamani, lot to loti, ioseph to jozefi) are absence in this search only.
- **Partial Wikipedia dependence was avoided.** Forms that appeared only in Wikipedia text (for example Dina, Hana, Nuhu, Musa, Lut) were scored "partly", not "supports".

## Single-sourced claims
These rest on one name site or one snippet and should be checked against the cited file before use:
- `avraham:abraham` (Ancestry name page; the Bible lexicon confirms Hebrew only).
- `shaul:saul` and `shaul:saul-f17e73` (lexicon confirms Saul from Shaul; the French form is the same spelling).
- `nathanael:nathanael` and `natan:nathan` (Nathan for the prophet appears only as a Strong's title; the Nathanael variants list rests on Behind the Name and Wikiwand).
- `akylas:aquilas` (Young's Literal Translation only, not LSG).
- `cain` and `kayini` for Qayin (HNV rendering only for Kayin).
- `silas:silas` and `silas:sila` (the Silas/Silvanus relationship is in lexicon text; the Kinyarwanda form was not seen).
- `mordekhai:mardochee` (Mardochée found only as a list of languages in one result).
- `noah:noa` (Noa listed as a variation without a clear source in the results).
- `ananias` to `hananiya` and `andreas:andrea` rest on lexicon transliteration lists only.

