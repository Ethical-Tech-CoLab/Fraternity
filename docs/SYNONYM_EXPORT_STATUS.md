# CPIMS+ synonym export: status (7 Dec 2026)

Week 9 item: export high-confidence, attested variants as search synonym lists. **Update 12 Dec 2026: exported.** 38 forms in 9 groups, attested in two or more independent translations, confidence 0.8, no religion label (user-approved rule); see `namebridge/data/exports/given-name-equivalents-2026.1.json`. The analysis below is the 7 Dec status, kept for the record.

## 1. No entry meets "high-confidence attested" today
- `namebridge/data/variants/attested-variants-2026.1.json` has 15 relations.
  - 11 have confidence 0.8 with basis "attested", but every one is `not_equivalent_to`: they are negative constraints (two names that must not be treated as the same person). They cannot be synonyms.
  - 3 are `orthographic_variant_of` with confidence 0.6, basis "statistical" (CongoNames profile): not attested, and below the threshold.
  - 1 is `not_equivalent_to` with confidence 0.7.
- So an export under the rule "attested and high confidence" would be empty.

## 2. The Christian-name concepts need a decision before any export
- `namebridge/data/crosspack/given-names-2026.1.json` has 113 concepts (e.g. John / Jean / Yohana), with forms attested in Bible translations. Per-form confidence is missing; the file-level confidence is 0.6.
- Decision of 3 Dec 2026 (user): the project does not capture or show religion data. A list named or labelled as Christian names is a religion label, so it must not appear in an export under that name. The equivalence of John and Jean is a name equivalence, which the rule allows if it carries no religion label. Whether this is acceptable is a decision for the user.

## 3. An export leaves the project
The CPIMS+ companion service is planned after the semester, and it needs an agency. A synonym list sent to any outside system is outward-facing. It needs the user's confirmation for each export, and no list is sent without it.

## Next step (done 12 Dec)
- Done: export written 12 Dec under the approved rule.
- Remaining: the CPIMS+ companion service after the semester; any export that leaves the project still needs the user's confirmation.
