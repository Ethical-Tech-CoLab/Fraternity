# Investigator review of the 74 sampled edges: results (7 Dec 2026)

Answers given on the review page (https://claude.ai/artifact/DCkYHvRmYtHMc5RcycFVKU). **Not yet recorded in the review log**: the user must confirm the points below first.

## Counts
- 73 of 74 answered. **Not answered: g09** (nishimwe → ashimwe).
- Right: 58. Wrong: 6. Unsure: 9.

## Where the answers disagree with the cross-check
- **g05 impano → mpano: marked right.** The cross-check flags it: both words mean "gift" (Kinyarwanda dictionary; Peace Corps Rwanda post), so "not equivalent" looks questionable. Please check the NISR entries.

## Marked wrong, and why it needs a second look
These six are standard equivalences in name lists (the cross-check supports them or they are common forms). The user should confirm whether "wrong" means the link itself is wrong, or the relation label is wrong (for example, should a different relation be used).
- g19 yusufu → ioseph (Joseph): Yusuf is the Arabic and Quranic form of Joseph. Confirm.
- g20 jide → ioudas (Judas): Jide is a Yoruba name, not the Hebrew form of Judas. Confirm.
- g21 job → iyyov (Job): Iyyov is the Hebrew form of Job. Confirm.
- g30 abidiasi → ovadyah (Obadiah): Confirm.
- g58 abeli → hevel (Abel): Hevel is the Hebrew form of Abel. Confirm.
- g59 ezechias → hizqiyahu (Hezekiah): Confirm.

## Unsure
- g04 francoise / francois, g16 daniele / daniel, g17 imanweli / emmanouel: the name is used for both men and women (or the form is uncertain). Options: keep the link with a note, or drop it.
- Also unsure: g22 yobo → iyyov, g23 yobu → iyyov (Job), g31 obadiah → ovadyah, g47 aaroni → aharon, g49 debora → devorah, g53 esawu → esav.

## Next step
Once you confirm the points above, the answers can be recorded with the review command (`python -m namebridge.review record <edge-id> <decision> --by "<name>" --role investigator --note "<reason>"`). Until then the graph is unchanged.
