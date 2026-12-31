# Liturgical Instance Manifest — `PC-S05-ABC-NIGHT` (es-US)

**Full publication slug:** `pc-s05-nativity-of-the-lord-abc-night`
**Provider:** Anthropic Claude
**Language:** es-US
**As of:** 2026-12-30 (research stage, iteration 0, of the `proper-study` v26 run `4d76da7fe9920798`)

This is the identity and resolution record of the leaf. The witnesses behind
each resolution, with their hashes and page locators, are in
[`research/context.md`](../research/context.md). The collation of the readings
and of the study text is in [`propers/verified.md`](../propers/verified.md) and
[`research/scope.md`](../research/scope.md). The Missal formulary's evidence is
in the canonical owner and is not restated here.

## Registry identity

| Field | Resolution | Control |
| --- | --- | --- |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md` | Parent `PC-S05`, stem `pc-s05-nativity-of-the-lord`; slugs stay in English |
| Permanent formula key | `PC-S05-ABC-NIGHT` | One of the four Masses of the parent, Lectionary nos. 13–16 |
| Full publication slug | `pc-s05-nativity-of-the-lord-abc-night` | Stem plus `-abc-night`; the two Entrance antiphons and the three Prefaces take no suffix |
| Edition registry | [`propers/registry/`](../../../registry/README.md) | [Formula dispositions](../../../registry/formula-dispositions.md) and [2026 occurrences](../../../registry/occurrences-2026.md), rows `PC-S05-ABC-NIGHT` |
| Canonical formulary owner | [Nativity of the Lord](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md) (es-US edition-locale) | Shared with the Vigil, Dawn and Day Masses; nothing imported from the English edition-locale |
| Calendar family | `postconciliar`, path family `temporal` | Registry path rule for `PC-S` leaves |

## Governing books and jurisdiction

| Field | Resolution |
| --- | --- |
| Missal | *Misal Romano, tercera edición*, for the dioceses of the United States (2018). **Not held.** Latin base *Missale Romanum*, editio typica tertia (2002), *reimpressio emendata* (2008), read through the owner |
| Leccionario | The Mexican *Leccionarios* I–III (CEM), as the USCCB publishes their readings in Spanish; no. 14 of the *Ordo lectionum Missae*, editio typica altera (1981). The printed Mexican volumes were not inspected. The USCCB page was read |
| General Instruction | The Latin of the 2002 Missal and the Holy See's Spanish page, in the captures listed in `research/context.md`. The United States Spanish text answered HTTP 403 and was not read |
| Calendar | *Normae universales* and *Calendarium Romanum generale* in the 2002 Missal; the USCCB *Liturgical Calendar* for 2026 and 2027, with the 2027 Spanish appendix |
| Territory and language | Dioceses of the United States of America; celebrations in Spanish. No local calendar resolved |

## Resolved liturgical instance

| Field | Resolution |
| --- | --- |
| Title | «Natividad del Señor» (USCCB 2027 calendar, *Títulos litúrgicos*, printed p. 54) |
| Which Mass | The Mass during the Night (*Ad Missam in nocte*), headed «Misa de medianoche» on the USCCB Spanish readings page and in the *Directorio homilético* |
| Celebration and rank | Solemnity; place 2 of the table of liturgical days; white; day of precept. Gloria and Creed, with all kneeling at the words of the Incarnation |
| Sunday cycle | One set of readings for the three years. The date falls in Year B, weekday cycle I |
| Occurrence | Friday, 25 December 2026. No source read states an hour |
| Form | Unselected among two Entrance antiphons and three Prefaces |
| Homily audience | «asamblea parroquial hispana de adultos en los Estados Unidos», addressed as *ustedes* |

## Ordered inventory of appointed elements

| Order | Key | Element | Locus | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon-dominus-dixit` | Antífona de entrada *Dominus dixit ad me* | Owner; Sal 2, 7 | appointed alternative |
| 2 | `entrance-antiphon-gaudeamus` | Antífona de entrada *Gaudeamus omnes in Domino* | Owner; no scriptural citation | appointed alternative |
| 3 | `collect` | Oración colecta *Deus, qui hanc sacratissimam noctem* | Owner | required |
| 4 | `first-reading` | Primera lectura | Is 9, 1-3. 5-6; *Leccionario* no. 14 (*Ordo*: Is 9, 1-6) | required |
| 5 | `responsorial-psalm` | Salmo responsorial | Sal 95 (96), 1-2a. 2b-3. 11-12. 13; R. Lc 2, 11 | required |
| 6 | `second-reading` | Segunda lectura | Tit 2, 11-14 | required |
| 7 | `acclamation` | Aclamación antes del Evangelio | Lc 2, 10-11; adaptation | required |
| 8 | `gospel` | Evangelio | Lc 2, 1-14 | required |
| 9 | `prayer-over-offerings` | Oración sobre las ofrendas *Grata tibi sit, Domine, quaesumus, hodiernae festivitatis oblatio* | Owner | required |
| 10 | `preface-nativity-i` | Prefacio I de la Natividad *Quia per incarnati Verbi mysterium* | Owner | appointed alternative |
| 11 | `preface-nativity-ii` | Prefacio II de la Natividad | Owner | appointed alternative |
| 12 | `preface-nativity-iii` | Prefacio III de la Natividad | Owner | appointed alternative |
| 13 | `communicantes` | «Reunidos en comunión» propio, forma de la noche | Owner, findings 5 and N5 | conditional on Eucharistic Prayer I |
| 14 | `communion-antiphon` | Antífona de la Comunión *Verbum caro factum est, et vidimus gloriam eius* | Owner; Jn 1, 14 | required |
| 15 | `prayer-after-communion` | Oración después de la Comunión *Da nobis, quaesumus, Domine Deus noster, ut, qui nativitatem Redemptoris nostri* | Owner | required |
| 16 | `solemn-blessing` | Bendición solemne *Deus infinitae bonitatis* | Owner, findings 6 and N6 | optional |

## Branches and unresolved selections

The branch IDs of `research/context.md` stand unchanged and unselected.

- Appointed alternatives: `entrance-antiphon-choice`,
  `nativity-preface-choice`.
- A difference between witnesses, and not a choice: `first-reading-verse-4`.
- Permitted: `nativity-readings-faculty`, `three-masses-faculty`,
  `eucharistic-prayer-with-appointed-preface`,
  `entrance-or-communion-chant-substitution`,
  `psalm-or-acclamation-chant-substitution`, `offertory-chant`,
  `concluding-blessing-form`.
- Conditional: `roman-canon-communicantes`.
- Not applicable: `eucharistic-prayer-iv-with-preface`, `sprinkling-rite`,
  `vigil-mass-of-24-december`, `ritual-or-various-needs-mass`,
  `local-proper-calendar`.

A parish may sing another approved text of the psalm (the USCCB page's own
notice). What `propers/verified.md` says of the psalm's words holds for that
page and not necessarily for every parish.
