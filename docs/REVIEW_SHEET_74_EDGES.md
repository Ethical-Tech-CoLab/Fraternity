# Review sheet: the 74-edge sample (DATA_RULES DR-1.5)

For the investigator review. For each row, answer **right / wrong / unsure** and add a note if wrong. The source is shown so you can check it. Nothing here is a decision yet: decisions are recorded with `python -m namebridge.review record`.

Sample file: `namebridge/data/reviews/sample-2026-11-16.json` (drawn 16 Nov 2026, seed 20261116). Error bound if no sampled edge is wrong (95%): A 23.8%, B 63.2%, C 9.5%, D 9.5%.

## A. Attested name variants (11 edges, all sampled)

| # | from | relation | to | confidence | source (excerpt) | right / wrong / unsure | note |
|---|---|---|---|---|---|---|---|
| 1 | aganze | not_equivalent_to | iganze |  | NameBridge profile rw-nisr-2026.1, from NISR, Rwanda Vital Statistics Reports 2024 and 2025, annex 'Top 20 most preferred babies' surnames by sex' (CRVS system) |  |  |
| 2 | ashimwe | not_equivalent_to | ishimwe |  | NameBridge profile rw-nisr-2026.1, from NISR, Rwanda Vital Statistics Reports 2024 and 2025, annex 'Top 20 most preferred babies' surnames by sex' (CRVS system) |  |  |
| 3 | claudine | not_equivalent_to | claude |  | NameBridge naming profiles, counts by sex: cd-congonames-2026.1 (François 25,984 M / 247 F; Justin 32,649 M / 270 F; Jean 116,996 M / 481 F), bi-ceni-2026.1 (Ju |  |  |
| 4 | francoise | not_equivalent_to | francois |  | NameBridge naming profiles, counts by sex: cd-congonames-2026.1 (François 25,984 M / 247 F; Justin 32,649 M / 270 F; Jean 116,996 M / 481 F), bi-ceni-2026.1 (Ju |  |  |
| 5 | impano | not_equivalent_to | mpano |  | NameBridge profile rw-nisr-2026.1, from NISR, Rwanda Vital Statistics Reports 2024 and 2025, annex 'Top 20 most preferred babies' surnames by sex' (CRVS system) |  |  |
| 6 | inezayimana | not_equivalent_to | ineza |  | NameBridge profile rw-nisr-2026.1, from NISR, Rwanda Vital Statistics Reports 2024 and 2025, annex 'Top 20 most preferred babies' surnames by sex' (CRVS system) |  |  |
| 7 | jeanne | not_equivalent_to | jean-fr |  | NameBridge naming profiles, counts by sex: cd-congonames-2026.1 (François 25,984 M / 247 F; Justin 32,649 M / 270 F; Jean 116,996 M / 481 F), bi-ceni-2026.1 (Ju |  |  |
| 8 | justine | not_equivalent_to | justin |  | NameBridge naming profiles, counts by sex: cd-congonames-2026.1 (François 25,984 M / 247 F; Justin 32,649 M / 270 F; Jean 116,996 M / 481 F), bi-ceni-2026.1 (Ju |  |  |
| 9 | nishimwe | not_equivalent_to | ashimwe |  | NameBridge profile rw-nisr-2026.1, from NISR, Rwanda Vital Statistics Reports 2024 and 2025, annex 'Top 20 most preferred babies' surnames by sex' (CRVS system) |  |  |
| 10 | nishimwe | not_equivalent_to | ishimwe |  | NameBridge profile rw-nisr-2026.1, from NISR, Rwanda Vital Statistics Reports 2024 and 2025, annex 'Top 20 most preferred babies' surnames by sex' (CRVS system) |  |  |
| 11 | uwineza | not_equivalent_to | ineza |  | NameBridge profile rw-nisr-2026.1, from NISR, Rwanda Vital Statistics Reports 2024 and 2025, annex 'Top 20 most preferred babies' surnames by sex' (CRVS system) |  |  |

## B. Statistical name variants (3 edges, all sampled)

| # | from | relation | to | confidence | source (excerpt) | right / wrong / unsure | note |
|---|---|---|---|---|---|---|---|
| 1 | muamba | orthographic_variant_of | mwamba |  | NameBridge profile cd-congonames-2026.1, from the published aggregates of Tshabu Ngandu et al. (2026), CongoNames Corpus, Data 11(7): 169 (8,053,983 DRC exam re |  |  |
| 2 | ngoie | orthographic_variant_of | ngoyi |  | NameBridge profile cd-congonames-2026.1, from the published aggregates of Tshabu Ngandu et al. (2026), CongoNames Corpus, Data 11(7): 169 (8,053,983 DRC exam re |  |  |
| 3 | ngoyi | orthographic_variant_of | ngoy |  | NameBridge profile cd-congonames-2026.1, from the published aggregates of Tshabu Ngandu et al. (2026), CongoNames Corpus, Data 11(7): 169 (8,053,983 DRC exam re |  |  |

## C. Christian names, attested (30 of 160)

| # | from | relation | to | confidence | source (excerpt) | right / wrong / unsure | note |
|---|---|---|---|---|---|---|---|
| 1 | amosi | historical_cognate_of | amos |  | Swahili Unlocked Literal Bible (Door43 World Missions Community, CC BY-SA 4.0), ebible.org; Lingala Bible (Biblica, Inc., 2020, CC BY-SA 4.0), ebible.org; Chich |  |  |
| 2 | daniele | historical_cognate_of | daniel |  | Lingala Bible (Biblica, Inc., 2020, CC BY-SA 4.0), ebible.org |  |  |
| 3 | imanweli | historical_cognate_of | emmanouel |  | Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 4 | hosea | historical_cognate_of | hoshea |  | World English Bible (public domain), USFM edition from ebible.org; Swahili Unlocked Literal Bible (Door43 World Missions Community, CC BY-SA 4.0), ebible.org |  |  |
| 5 | yusufu | historical_cognate_of | ioseph |  | Tafsiri ya Kusoma (TKU, Swahili), Mathayo 1, via Bible Gateway |  |  |
| 6 | jide | historical_cognate_of | ioudas |  | Lingala Bible (Biblica, Inc., 2020, CC BY-SA 4.0), ebible.org |  |  |
| 7 | job | historical_cognate_of | iyyov |  | Louis Segond 1910 (public domain), USFM edition from ebible.org; World English Bible (public domain), USFM edition from ebible.org |  |  |
| 8 | yobo | historical_cognate_of | iyyov |  | Lingala Bible (Biblica, Inc., 2020, CC BY-SA 4.0), ebible.org |  |  |
| 9 | yobu | historical_cognate_of | iyyov |  | Chichewa Bible (Biblica, Inc., 2002/2016, CC BY-SA 4.0), ebible.org; Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 10 | luke | historical_cognate_of | loukas |  | King James Version, book list (bible.com) and Acts 13:9 ('Saul, (who also is called Paul,)'); World English Bible (public domain), USFM edition from ebible.org |  |  |
| 11 | malachi | historical_cognate_of | malakhi |  | World English Bible (public domain), USFM edition from ebible.org |  |  |
| 12 | maria | historical_cognate_of | maria |  | Buku Lopatulika (BLP-2018, Chichewa), Luka 1:27, via bible.com |  |  |
| 13 | mariya | historical_cognate_of | maria |  | Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 14 | nahum | historical_cognate_of | nahum |  | Louis Segond 1910 (public domain), USFM edition from ebible.org; World English Bible (public domain), USFM edition from ebible.org |  |  |
| 15 | nehemiah | historical_cognate_of | nehemyah |  | World English Bible (public domain), USFM edition from ebible.org |  |  |
| 16 | abidiasi | historical_cognate_of | ovadyah |  | Lingala Bible (Biblica, Inc., 2020, CC BY-SA 4.0), ebible.org |  |  |
| 17 | obadiah | historical_cognate_of | ovadyah |  | World English Bible (public domain), USFM edition from ebible.org |  |  |
| 18 | filemo | historical_cognate_of | philemon |  | Lingala Bible (Biblica, Inc., 2020, CC BY-SA 4.0), ebible.org |  |  |
| 19 | samuel | historical_cognate_of | shemuel |  | Louis Segond 1910 (public domain), USFM edition from ebible.org; World English Bible (public domain), USFM edition from ebible.org |  |  |
| 20 | timothee | historical_cognate_of | timotheos |  | Louis Segond 1910 (public domain), USFM edition from ebible.org |  |  |
| 21 | timothy | historical_cognate_of | timotheos |  | World English Bible (public domain), USFM edition from ebible.org |  |  |
| 22 | ezechiel | historical_cognate_of | yehezkel |  | Louis Segond 1910 (public domain), USFM edition from ebible.org |  |  |
| 23 | ezekiel | historical_cognate_of | yehezkel |  | World English Bible (public domain), USFM edition from ebible.org |  |  |
| 24 | josue | historical_cognate_of | yehoshua |  | Louis Segond 1910 (public domain), USFM edition from ebible.org |  |  |
| 25 | yesaya | historical_cognate_of | yeshayahu |  | Chichewa Bible (Biblica, Inc., 2002/2016, CC BY-SA 4.0), ebible.org; Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 26 | yeremiya | historical_cognate_of | yirmeyahu |  | Chichewa Bible (Biblica, Inc., 2002/2016, CC BY-SA 4.0), ebible.org; Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 27 | joel | historical_cognate_of | yoel |  | World English Bible (public domain), USFM edition from ebible.org |  |  |
| 28 | jonas | historical_cognate_of | yonah |  | Louis Segond 1910 (public domain), USFM edition from ebible.org |  |  |
| 29 | zacharie | historical_cognate_of | zekharyah |  | Louis Segond 1910 (public domain), USFM edition from ebible.org |  |  |
| 30 | zechariah | historical_cognate_of | zekharyah |  | World English Bible (public domain), USFM edition from ebible.org |  |  |

## D. Given names, aligned (30 of 286; formerly labelled statistical, relabelled 12 Dec 2026)

| # | from | relation | to | confidence | source (excerpt) | right / wrong / unsure | note |
|---|---|---|---|---|---|---|---|
| 1 | adamu | historical_cognate_of | adam |  | Lingala Bible (Biblica, CC BY-SA 4.0), ebible.org; Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 2 | aaron | historical_cognate_of | aharon |  | Louis Segond 1910 (public domain), ebible.org; World English Bible (public domain), USFM edition from ebible.org |  |  |
| 3 | aaroni | historical_cognate_of | aharon |  | Chichewa Bible (Biblica, CC BY-SA 4.0), ebible.org |  |  |
| 4 | absalom | historical_cognate_of | avshalom |  | Louis Segond 1910 (public domain), ebible.org; World English Bible (public domain), USFM edition from ebible.org |  |  |
| 5 | debora-54584a | historical_cognate_of | devorah |  | Louis Segond 1910 (public domain), ebible.org |  |  |
| 6 | dinah | historical_cognate_of | dinah |  | World English Bible (public domain), USFM edition from ebible.org |  |  |
| 7 | efereimu | historical_cognate_of | efrayim |  | Chichewa Bible (Biblica, CC BY-SA 4.0), ebible.org |  |  |
| 8 | elisa | historical_cognate_of | elisha |  | Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 9 | esawu | historical_cognate_of | esav |  | Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 10 | felikisi | historical_cognate_of | felix |  | Lingala Bible (Biblica, CC BY-SA 4.0), ebible.org |  |  |
| 11 | goliath | historical_cognate_of | golyat |  | Louis Segond 1910 (public domain), ebible.org; World English Bible (public domain), USFM edition from ebible.org |  |  |
| 12 | goliyati | historical_cognate_of | golyat |  | Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 13 | hannah | historical_cognate_of | hannah |  | World English Bible (public domain), USFM edition from ebible.org |  |  |
| 14 | abeli | historical_cognate_of | hevel |  | Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 15 | ezechias | historical_cognate_of | hizqiyahu |  | Louis Segond 1910 (public domain), ebible.org |  |  |
| 16 | corneille | historical_cognate_of | kornelios |  | Louis Segond 1910 (public domain), ebible.org |  |  |
| 17 | korneliyo | historical_cognate_of | kornelios |  | Chichewa Bible (Biblica, CC BY-SA 4.0), ebible.org |  |  |
| 18 | labani | historical_cognate_of | lavan |  | Swahili Unlocked Literal Bible (Door43, CC BY-SA 4.0), ebible.org; Lingala Bible (Biblica, CC BY-SA 4.0), ebible.org; Chichewa Bible (Biblica, CC BY-SA 4.0), eb |  |  |
| 19 | miriyamu | historical_cognate_of | miryam |  | Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 20 | natan | historical_cognate_of | natan |  | Lingala Bible (Biblica, CC BY-SA 4.0), ebible.org |  |  |
| 21 | kayina | historical_cognate_of | qayin |  | Lingala Bible (Biblica, CC BY-SA 4.0), ebible.org |  |  |
| 22 | rahab | historical_cognate_of | rahav |  | Louis Segond 1910 (public domain), ebible.org; World English Bible (public domain), USFM edition from ebible.org |  |  |
| 23 | rahabu | historical_cognate_of | rahav |  | Swahili Unlocked Literal Bible (Door43, CC BY-SA 4.0), ebible.org; Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
| 24 | ribeni | historical_cognate_of | reuven |  | Lingala Bible (Biblica, CC BY-SA 4.0), ebible.org |  |  |
| 25 | rebecca | historical_cognate_of | rivqah |  | Louis Segond 1910 (public domain), ebible.org |  |  |
| 26 | solomon | historical_cognate_of | shlomo |  | World English Bible (public domain), USFM edition from ebible.org |  |  |
| 27 | jeroboam | historical_cognate_of | yarovam |  | World English Bible (public domain), USFM edition from ebible.org |  |  |
| 28 | jonathan | historical_cognate_of | yehonatan |  | Louis Segond 1910 (public domain), ebible.org; World English Bible (public domain), USFM edition from ebible.org |  |  |
| 29 | joabi | historical_cognate_of | yoav |  | Lingala Bible (Biblica, CC BY-SA 4.0), ebible.org |  |  |
| 30 | zakayo | historical_cognate_of | zakchaios |  | Swahili Unlocked Literal Bible (Door43, CC BY-SA 4.0), ebible.org; Bibiliya Yera (Kinyarwanda Bible), PDF |  |  |
