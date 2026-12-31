# Liturgical Instance Manifest — `PC-S05-ABC-DAY`

**Full publication slug:** `pc-s05-nativity-of-the-lord-abc-day`
**Provider:** Anthropic Claude
**As of:** 2026-12-23, written by the context resolution of run `3bc815e717e2b6c9` (`proper-study` v24), Claude Opus 5.6 (`claude-opus-5-6`); checked again 2026-12-30 by the context resolution of run `733b18d881ec677a` (v26), the same model

This is the authoritative identity and resolution record of the leaf. The
witnesses behind each resolution, with their hashes and page locators, are in
[`research/context.md`](../research/context.md). The composition audit, with the
collation of the Missal formulary, is
[`propers/verified.md`](../propers/verified.md).

## Registry identity

| Field | Resolution | Control |
| --- | --- | --- |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md` | Parent `PC-S05`, stem `pc-s05-nativity-of-the-lord` |
| Permanent formula key | `PC-S05-ABC-DAY` | One of four `PC-S05` targets (Vigil, Night, Dawn, Day); Lectionary no. 16 |
| Full publication slug | `pc-s05-nativity-of-the-lord-abc-day` | Stem plus `-abc` (common coverage) and `-day` (the appointed form); no branch or occurrence suffix |
| Edition registry | [`propers/registry/`](../../../registry/README.md) | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S05-ABC-DAY`; [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S05-ABC-DAY` |
| Canonical formulary owner | [Nativity of the Lord](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md) | Owner rule for a `PC-S` parent outside Ordinary Time II–XXXIII. It collates the Prefaces, *Communicantes* and blessing; the Day's own antiphons, orations and rubrics are collated in this leaf's audit |
| Calendar family | `postconciliar`, path family `temporal` | Registry path rule for `PC-S` leaves |

## Governing books and jurisdiction

| Field | Resolution |
| --- | --- |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America* (2011); Latin base *Missale Romanum*, editio typica tertia (2002), *reimpressio emendata* (2008). The United States book was read in a registered third-party file, unauthenticated |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition, Volume I, no. 16; based on the *Ordo lectionum Missae*, editio typica altera (1981). The wording of the United States Lectionary was not read: the printed volume was not inspected, and the bishops' live readings page for this Mass refused the request |
| General Instruction | United States English edition of 2011 with the 2021 emendations, in the states listed in `research/context.md`; Latin of the 2002 Missal and English of the altar book where that record names them |
| Calendar | *Normae universales* and *Calendarium Romanum generale*, in the Latin printed in the 2002 Missal; USCCB *Liturgical Calendar for the Dioceses of the United States of America*, 2026 and 2027 |
| Territory and language | Dioceses of the United States of America; English. No diocesan, religious, parish, titular, dedication or patronal calendar is resolved |

## Resolved liturgical instance

| Field | Resolution |
| --- | --- |
| Celebration and rank | The Nativity of the Lord, Solemnity, place 2 of the table of liturgical days; the Mass during the Day. White. Gloria and Creed said, with the genuflection at *Et incarnatus est* |
| Coverage and cycle | `ABC`: no. 16 is the same in every year. The cycle appointed on the date is Year B, from 29 November 2026 through 21 November 2027 |
| Occurrence | Friday 25 December 2026. Nothing is commemorated. A holyday of obligation |
| Form | The Mass during the Day, *Ad Missam in die*; distinct from the Vigil Mass and from the Masses during the Night and at Dawn, which are other targets |
| Homily audience | Adult parish assembly |

## Ordered inventory of appointed elements

| Order | Key | Element | Locus | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | Entrance Antiphon *Puer natus est nobis* | Audit; Cf. Is 9,5 in the 2008 state (Is 9, 6 in the 2002 printing); an adaptation (finding 1) | required |
| 2 | `collect` | Collect *Deus, qui humanae substantiae dignitatem* | Audit | required |
| 3 | `first-reading` | First Reading | Isaiah 52:7–10; Lectionary no. 16 | required |
| 4 | `responsorial-psalm` | Responsorial Psalm | Psalm 98 (97):1, 2–3ab, 3cd–4, 5–6; response v. 3c, *Viderunt omnes termini terrae salutare Dei nostri*. Verse numbers agree in both numberings | required |
| 5 | `second-reading` | Second Reading | Hebrews 1:1–6 | required |
| 6 | `acclamation` | Alleluia verse *Dies sanctificatus illuxit nobis* | No scriptural citation in the *Ordo* | required |
| 7a | `gospel-long` | Gospel, longer form (*longior*) | John 1:1–18 | appointed alternative (branch `gospel-longer-or-shorter`) |
| 7b | `gospel-short` | Gospel, shorter form (*brevior*) | John 1:1–5, 9–14 | appointed alternative (branch `gospel-longer-or-shorter`) |
| 8 | `prayer-over-offerings` | Prayer over the Offerings *Oblatio tibi sit, Domine, hodiernae sollemnitatis accepta* | Audit | required |
| 9 | `preface` | Preface of the Nativity of the Lord, I, II or III | Owner; appointed alternatives | required |
| 10 | `communicantes` | Proper *Communicantes* of Eucharistic Prayer I, day form | Owner; said only with Eucharistic Prayer I | conditional |
| 11 | `communion-antiphon` | Communion Antiphon *Viderunt omnes fines terrae* | Audit; the Missal prints Cf. Ps 97, 3 (finding 2) | required |
| 12 | `prayer-after-communion` | Prayer after Communion *Praesta, misericors Deus, ut natus hodie Salvator mundi* | Audit | required |
| 13 | `solemn-blessing` | Solemn blessing *In Nativitate Domini* | Owner; the formulary's rubric says it may be used | optional |

Place 7 is one ritual place with two appointed forms, keyed `gospel-long` and
`gospel-short`. Either form is proclaimed, never both.

## Branches and unresolved selections

The branch IDs are those of `research/context.md` and are used unchanged in the
audit. No selection was supplied for any of them and none is inferred.

- Appointed alternatives: `gospel-longer-or-shorter`, `nativity-preface-choice`.
- Conditional: `roman-canon-communicantes`.
- Permitted: `nativity-readings-faculty`, `eucharistic-prayer-with-appointed-preface`,
  `entrance-or-communion-chant-substitution`,
  `psalm-or-acclamation-chant-substitution`, `offertory-chant`,
  `three-masses-faculty`, `concluding-blessing-form`.
- Not applicable to this Mass on this date: `eucharistic-prayer-iv-with-preface`,
  `sprinkling-rite`, `ritual-or-various-needs-mass`, `local-proper-calendar`.
