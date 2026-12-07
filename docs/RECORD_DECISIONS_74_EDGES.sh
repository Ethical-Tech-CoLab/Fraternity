#!/bin/bash
# Records the investigator's decisions for the 74 sampled edges (DATA_RULES DR-1.5).
# Run from namebridge/. Replace SEU NOME with your name. Run each line once.
# Answers come from the review page: right -> reviewed, wrong -> deprecated.
# Unsure edges are NOT recorded: decide them first (they are commented out).
# impano -> mpano is deprecated: the cross-check says both mean 'gift' (user decision, 7 Dec).
# The reviewer name and role must be yours: the record is not made by a script.

NAME="SEU NOME"
ROLE=investigator

.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:aganze:not_equivalent_to:iganze" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g01)."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:ashimwe:not_equivalent_to:ishimwe" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g02)."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:claudine:not_equivalent_to:claude" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g03)."
# g04 unsure or missing: e:attested-variants-2026.1:francoise:not_equivalent_to:francois (decide first)
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:impano:not_equivalent_to:mpano" deprecated --by "$NAME" --role "$ROLE" --note "Cross-check: impano and mpano mean the same (gift); not-equivalent label questionable."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:inezayimana:not_equivalent_to:ineza" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g06)."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:jeanne:not_equivalent_to:jean-fr" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g07)."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:justine:not_equivalent_to:justin" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g08)."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:nishimwe:not_equivalent_to:ashimwe" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g09)."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:nishimwe:not_equivalent_to:ishimwe" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g10)."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:uwineza:not_equivalent_to:ineza" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g11)."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:muamba:orthographic_variant_of:mwamba" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g12)."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:ngoie:orthographic_variant_of:ngoyi" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g13)."
.venv/bin/python -m namebridge.review record "e:attested-variants-2026.1:ngoyi:orthographic_variant_of:ngoy" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g14)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:amos:amosi" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g15)."
# g16 unsure or missing: e:christian-names-2026.1:daniel:daniele (decide first)
# g17 unsure or missing: e:christian-names-2026.1:emmanouel:imanweli (decide first)
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:hoshea:hosea" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g18)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:ioseph:yusufu" deprecated --by "$NAME" --role "$ROLE" --note "Reviewer answer wrong on the review page (g19)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:ioudas:jide" deprecated --by "$NAME" --role "$ROLE" --note "Reviewer answer wrong on the review page (g20)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:iyyov:job" deprecated --by "$NAME" --role "$ROLE" --note "Reviewer answer wrong on the review page (g21)."
# g22 unsure or missing: e:christian-names-2026.1:iyyov:yobo (decide first)
# g23 unsure or missing: e:christian-names-2026.1:iyyov:yobu (decide first)
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:loukas:luke" reviewed --by "$NAME" --role "$ROLE" --note "and also could be Lucas"
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:malakhi:malachi" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g25)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:maria:maria" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g26)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:maria:mariya" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g27)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:nahum:nahum" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g28)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:nehemyah:nehemiah" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g29)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:ovadyah:abidiasi" deprecated --by "$NAME" --role "$ROLE" --note "Reviewer answer wrong on the review page (g30)."
# g31 unsure or missing: e:christian-names-2026.1:ovadyah:obadiah (decide first)
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:philemon:filemo" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g32)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:shemuel:samuel" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g33)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:timotheos:timothee" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g34)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:timotheos:timothy" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g35)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:yehezkel:ezechiel" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g36)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:yehezkel:ezekiel" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g37)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:yehoshua:josue" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g38)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:yeshayahu:yesaya" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g39)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:yirmeyahu:yeremiya" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g40)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:yoel:joel" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g41)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:yonah:jonas" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g42)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:zekharyah:zacharie" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g43)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:zekharyah:zechariah" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g44)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:adam:adamu" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g45)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:aharon:aaron" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g46)."
# g47 unsure or missing: e:christian-names-2026.1:aharon:aaroni (decide first)
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:avshalom:absalom" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g48)."
# g49 unsure or missing: e:christian-names-2026.1:devorah:debora-54584a (decide first)
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:dinah:dinah" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g50)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:efrayim:efereimu" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g51)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:elisha:elisa" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g52)."
# g53 unsure or missing: e:christian-names-2026.1:esav:esawu (decide first)
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:felix:felikisi" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g54)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:golyat:goliath" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g55)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:golyat:goliyati" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g56)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:hannah:hannah" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g57)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:hevel:abeli" deprecated --by "$NAME" --role "$ROLE" --note "Reviewer answer wrong on the review page (g58)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:hizqiyahu:ezechias" deprecated --by "$NAME" --role "$ROLE" --note "Reviewer answer wrong on the review page (g59)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:kornelios:corneille" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g60)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:kornelios:korneliyo" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g61)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:lavan:labani" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g62)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:miryam:miriyamu" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g63)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:natan:natan" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g64)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:qayin:kayina" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g65)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:rahav:rahab" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g66)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:rahav:rahabu" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g67)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:reuven:ribeni" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g68)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:rivqah:rebecca" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g69)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:shlomo:solomon" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g70)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:yarovam:jeroboam" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g71)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:yehonatan:jonathan" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g72)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:yoav:joabi" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g73)."
.venv/bin/python -m namebridge.review record "e:christian-names-2026.1:zakchaios:zakayo" reviewed --by "$NAME" --role "$ROLE" --note "Reviewer answer right on the review page (g74)."
