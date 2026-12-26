# Instance manifest

Authoritative identity and resolution record for this leaf, for the
`proper-study` v24 production, run `c3a7f3ae92330242`, at commit
`3e73679d11e48be8cf0720b93dc8f890823ca5c9`, checked at the research stage on 23
December 2026. It was first written on 16 December 2026 for run
`0e0ad05fb611bf9b` (v22) and checked again for run `cc0ceefc7f798c67` (v23).
Neither reached a study. It restates no Missal evidence: the formulary's
witnesses, locators, variation check and rights disposition belong to the
canonical owner named below, and the dated evidence for the occurrence belongs
to [`research/context.md`](../research/context.md).

## Identity

| Field | Value |
| --- | --- |
| Canonical document | `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s07-mary-holy-mother-of-god-abc` |
| Calendar family | `postconciliar`; path family `temporal` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`, *Canonical Sunday-proper production order* (parent `PC-S07`) and *Weekday spillover* (fixed on 1 January, whether Sunday or weekday, same target) |
| Permanent parent | `PC-S07`, Mary, the Holy Mother of God, 1 January, Octave Day of the Nativity |
| Formula key | `PC-S07-ABC` |
| Full publication slug | `pc-s07-mary-holy-mother-of-god-abc` |
| Edition registry | `propers/registry/README.md`; `propers/registry/formula-dispositions.md`, *Evaluated targets*, row `PC-S07-ABC` (adopted); `propers/registry/occurrences-2027.md`, row `PC-S07-ABC` |
| Canonical Missal owner | `temporal/shared/formularies/pc-s07-mary-holy-mother-of-god/propers/verified.md` (registry-fixed path) |
| Leaf composition audit | [`propers/verified.md`](../propers/verified.md) |
| Missal | *Roman Missal, Third Edition*, for use in the dioceses of the United States of America (2011); Latin base *Missale Romanum*, editio typica tertia (2002), *reimpressio emendata* (2008) |
| Lectionary | *Lectionary for Mass*, United States, second typical edition, *Proper of Seasons*, Christmas Time, no. 18; *Ordo lectionum Missae*, editio typica altera (1981), no. 18 |
| Language | Approved United States English governs the celebration; none of it is printed. Study texts: Douay–Rheims (Challoner), Latin incipits, and for the two Entrance antiphons the public-domain English of two older missals (`research/scope.md` §4) |
| Territory | Dioceses of the United States of America; national calendar only |
| Calendars | *Calendarium Romanum generale* and *Normae universales* (2002 Missal); USCCB *Liturgical Calendar* 2027 |
| As-of date | 23 December 2026, for the occurrence of Friday 1 January 2027 |
| Rank | Solemnity (*Normae universales* no. 59, place 3); in the Octave of the Nativity (no. 35 f), which also commemorates the conferral of the Name of Jesus; holyday of obligation in the 2027 national calendar |
| Colour | White |
| Cycle | `ABC`: one set of readings, no. 18, the same in every Sunday cycle. 1 January 2027 falls in Year B; the letter selects nothing |
| Form | Ordinary solemnity Mass; one form of every reading; two appointed Entrance antiphons; no Vigil Mass |
| Occurrence | Friday 1 January 2027; not transferred |
| Ritual context | None. No ritual Mass, Common or votive substitution applies; the Mass *Initio anni civilis* is excluded by its own rubric |
| Publication mode | Full three-document study under the postconciliar rights position; `appointed_text_completeness` is not `reference-only` |

## Ordered inventory

Thirteen ritual places carry fourteen text-bearing proper elements in
liturgical order: ten required, two appointed alternatives at one place, one
conditional and one optional. The Gloria and the Creed are said by the
formulary's rubrics; they are Order of Mass texts, not keyed elements.

| Order | Key | Element | Locator | Owner | Status |
| ---: | --- | --- | --- | --- | --- |
| 1a | `entrance-antiphon-a` | Entrance Antiphon, *Salve, sancta Parens* | none printed; source identified at research as Sedulius, *Carmen paschale* II.63–64 (adapted) | canonical owner | appointed alternative |
| 1b | `entrance-antiphon-b` | Entrance Antiphon, *Lux fulgebit hodie super nos* | Cf. Is 9:1, 5 (*Nova Vulgata*; Vulgate 9:2, 6); Lk 1:33 | canonical owner | appointed alternative |
| 2 | `collect` | Collect, *Deus, qui salutis aeternae* | composed prayer | canonical owner | required |
| 3 | `first-reading` | First Reading | Nm 6:22-27 | this leaf | required |
| 4 | `responsorial-psalm` | Responsorial Psalm, response v. 2a | Ps 67 (66):2-3, 5, 6, 8, in three strophes (2-3; 5; 6 and 8) | this leaf | required |
| 5 | `second-reading` | Second Reading | Gal 4:4-7 | this leaf | required |
| 6 | `gospel-acclamation` | Gospel Acclamation (Alleluia) | Heb 1:1-2, abridged | this leaf | required |
| 7 | `gospel` | Gospel | Lk 2:16-21 | this leaf | required |
| 8 | `prayer-over-offerings` | Prayer over the Offerings, *Deus, qui bona cuncta inchoas benignus et perficis* | composed prayer | canonical owner | required |
| 9 | `preface` | Preface I of the Blessed Virgin Mary, embolism *Et te in maternitate* | composed prayer | canonical owner | required |
| 10 | `communicantes` | Proper *Communicantes* of the Nativity and its octave, *et diem sacratissimum celebrantes* | composed prayer | canonical owner | conditional |
| 11 | `communion-antiphon` | Communion Antiphon, *Iesus Christus heri et hodie* | Heb 13:8 | canonical owner | required |
| 12 | `prayer-after-communion` | Prayer after Communion, *Sumpsimus, Domine, laeti sacramenta caelestia* | composed prayer | canonical owner | required |
| 13 | `solemn-blessing` | Solemn Blessing, *Initio anni* (*Benedictiones sollemnes* no. 3) | composed prayer | canonical owner | optional |

## Branch universe

Stable branch IDs, unchanged from `research/context.md` and used in the leaf
audit.

| Branch ID | Status | Places | Resolution |
| --- | --- | --- | --- |
| `entrance-antiphon-choice` | appointed alternative | 1a, 1b | Unselected; both antiphons are studied |
| `eucharistic-prayer-with-marian-preface` | permitted | 9, 10 and the Eucharistic Prayer | Unselected among Prayers I, II and III; the Marian Preface is said in every case |
| `communicantes-with-roman-canon` | conditional | 10 | Said only with Prayer I; unselected |
| `eucharistic-prayer-iv-with-preface` | not applicable | 9 | The Mass has its own Preface |
| `nativity-preface` | not applicable | 9 | The formulary's own rubric names the Marian Preface, and the particular rubric governs |
| `entrance-or-communion-chant-substitution` | permitted | 1a, 1b, 11 | Unselected; the Missal antiphons are studied |
| `psalm-or-acclamation-chant-substitution` | permitted | 4, 6 | Unselected; no. 18 is studied |
| `offertory-chant` | permitted | preparation of the gifts | Unselected; no Missal text |
| `sprinkling-rite` | not applicable | Introductory Rites | Friday in 2027 |
| `concluding-blessing-form` | permitted | 13 | Unselected; the simple blessing otherwise |
| `civil-new-year-mass` | not applicable | whole Mass | Excluded by its own rubric |
| `ritual-or-various-needs-mass` | not applicable | whole Mass | Excluded on solemnities |
| `vigil-mass` | not applicable | whole Mass | The formulary has none |
| `sunday-occurrence` | not applicable | whole Mass | Not a Sunday in 2027; the same formulary would be used |
| `local-proper-calendar` | not applicable | whole Mass | None supplied |

## Resolved selections and unresolved choices

Resolved: the celebration, rank, colour, date, Lectionary number, the
fourteen-element inventory and the solemn blessing for the beginning of the
year where a solemn blessing is used. Unresolved and left open: which Entrance
antiphon is said; the Eucharistic Prayer among I, II and III, and with it
whether the *Communicantes* is said; any sung substitute for the antiphons,
psalm or acclamation; whether the solemn blessing is used; any evening Mass on
31 December, which would add no text.
