# Celebration context and complete appointed inventory

Resolved on 30 December 2026 for the `proper-study` v26 production of this
Claude postconciliar leaf in Spanish (es-US), run `71cd26158a656fc3`, seeded at
commit `aebb0bf7338833ec2d65165dabd62c6e09fc3f53`. It is a research record and
is written in English. It settles what is studied. It contains no study prose,
no Spanish of the *Misal* or the *Leccionario*, and no review verdict; research
collates the sources and may correct it from evidence.

The research handoff `workflows/handoffs/spanish-christmas-2026-12-30/pc-s07.md`
was read as leads, and so were the English counterpart's `research/context.md`,
`propers/verified.md` and `instance/manifest.md`, the English edition-locale's
registry rows for this target, and its shared owner for this formulary, which
those rows name. Every locus used here was read again at its source on 30
December 2026, except where a row says otherwise. The counterpart's sections,
evaluations, production record and web records were not opened, nor was any
other provider's guide for this Mass. Nothing here comes from the 1962
calendar, Missal or propers. Claude's es-US leaf `pc-s02-…` served for file
formats only.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s07-mary-holy-mother-of-god-abc`; calendar family `postconciliar`, path family `temporal`; language es-US |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S07`, Mary, the Holy Mother of God, stem `pc-s07-mary-holy-mother-of-god`; one key, `PC-S07-ABC`, Lectionary no. 18; “Fixed on January 1, whether Sunday or weekday.” Slugs stay in English |
| Formula key and slug | `PC-S07-ABC`; the full slug is the stem plus `-abc`. No form, branch or occurrence suffix is admitted. The Mass has no Vigil form and no reading has a second form |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S07-ABC`, added at this resolution: adopted as the stable registry lists it. Dated result in [2027 occurrences](../../../registry/occurrences-2027.md), opened at this resolution. The registry [README](../../../registry/README.md) records both additions |
| Canonical Missal owner | [Mary, the Holy Mother of God](../../shared/formularies/pc-s07-mary-holy-mother-of-god/propers/verified.md), at the registry-fixed path under this edition-locale, opened at this resolution. It alone carries the formulary's witnesses, locators, element boundaries, 2008 corrections and rights disposition. This record cites its result and restates none of its evidence. Nothing is imported from another edition-locale or formulary |
| Build edge | No hand-written edge is added. Since commit `ff29e4d351` (16 December 2026) the Makefile finds each postconciliar leaf's owner from its registry row and makes it, with the edition's `registry/*.md`, a prerequisite of the three PDFs. The new row therefore supplies the edge. `research/review-dependencies.toml` must also name the owner (research stage) |
| Missal | *Misal Romano, tercera edición*, for the dioceses of the United States of America, Spanish: confirmed 1 July 2016 (Prot. n. 170/14), required from 2 December 2018. **Not held and not read.** Latin base *Missale Romanum*, editio typica tertia (2002), *reimpressio emendata* (2008), read through the owner |
| Leccionario | The Mexican *Leccionarios* I–III of the Comisión Episcopal de Pastoral Litúrgica of the Conferencia Episcopal Mexicana (© 1987, fifth edition September 2004), as the USCCB publishes their readings at <https://bible.usccb.org/es>, by the maintainer's choice of 12 December 2026 (registry README; rights record `[the_leccionario]`). The printed volumes were not inspected; the number 18 is the USCCB page's, the calendar's and the *Ordo*'s |
| Other controlling books | *Ordo lectionum Missae*, editio typica altera (1981), no. 18, and its *Praenotanda*; the *Normae universales de anno liturgico et de calendario* and the General Roman Calendar, in the Latin printed in the 2002 Missal; the General Instruction (see *General Instruction states read*); the USCCB *Liturgical Calendar* for 2027 with its Spanish appendix |
| Territory | Dioceses of the United States of America, celebrations in Spanish, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, so none is applied or excluded for an unnamed church |
| Publication mode | Full three-document study under the Spanish rights position. `guidance/liturgy/propers-production-plan.md` authorizes provider `claude` for this identity on 16 December 2026, on the terms of 12 and 13 December. The leaf is not reference-only |
| Requested study cycle | ABC, stated by the identity; requested date `2027-01-01` |
| Cycle appointed on the date | Year B: the date falls in the liturgical year that began on 29 November 2026. No. 18 is the same in every year, so the study covers all three and nothing is substituted. The weekday cycle does not govern this day |
| Homily audience | «asamblea parroquial hispana de adultos en los Estados Unidos», addressed as *ustedes*. The homily adds no text to this inventory |

## The day's Spanish title

**«Solemnidad de Santa María, Madre de Dios».** The Spanish appendix of the
USCCB calendar for 2027 opens on printed p. 51 (PDF p. 53) and says it gives the
titles of the liturgical days as the United States edition of the *Misal
Romano, Tercera Edición* (2018) gives them. Its *Títulos litúrgicos* list
begins on printed p. 54 (PDF p. 56), under *Propio del tiempo*, and the group
*Tiempo de Adviento y Tiempo de Navidad* prints this title. It was read in the
text layer of the hash-matched copy described below.

The registered passage
`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-adviento-y-navidad`
covers this page and group, but its context states the Advent entry only.
Source registration should reuse it and decide whether this title needs a
passage of its own. The rights position is `[celebration_titles]` in
`liturgical-spanish-us-rights-v1.toml`: the single title serves as the day's
name, and the list is not reproduced.

The USCCB's Spanish readings page heads the day «Solemnidad de María
Santísima, Madre de Dios». That form is quoted only where the page is the thing
cited. The leaf's name for the day is the list's form.

## Occurrence on 1 January 2027

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2027-01-01 --json`, run on 30 December 2026, returns
Christmas season, Sunday cycle B, weekday cycle I, nothing unresolved, and two
candidates that are one celebration under two keys of the shared calendar data
(`mary-mother-of-god` and `mary-holy-mother-god`; `rubrics.yaml` joins them).
`tools/tpt calendar-rubrics day` did not run: its rubrics table is not built in
this checkout, and it was not built for this stage. Precedence rests on the norms
themselves.

**Precedence.** Read in the Latin *Normae universales* printed in the 2002
Missal (artifact and hash in the owner): no. 35 f (physical p. 67) puts the
Solemnity of Mary, the Holy Mother of God, on 1 January, the octave day of the
Nativity, *in qua commemoratur etiam impositio Ss.mi Nominis Iesu*; no. 59
(pp. 70–71) sets the solemnities of the Lord, of Mary and of the saints in the
General Calendar at place 3; no. 60 keeps the higher celebration when several
meet. No. 11 (p. 65) names the solemnities as the principal days. The General
Calendar (p. 72) inscribes the solemnity on 1 January and the Most Holy Name of
Jesus, as an optional memorial, on 3 January. The day is a Friday, so the
question of a Sunday does not arise.

**Dated official witnesses.**

| Witness | Identity and check | What it states |
| --- | --- | --- |
| USCCB, *Liturgical Calendar for the Dioceses of the United States of America* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`. A fresh copy fetched from the recorded publisher URL on 30 December 2026 matched the registered SHA-256 `d7997b57de96fdbf6433af917a65597b108c720c930f3c39356bf0f5058074ce` and 662,348 bytes. Read in the text layer. Restricted; not retained | Printed p. 14 (PDF p. 16): 1 January, Friday, Solemnity of Mary, the Holy Mother of God, the Octave Day of the Nativity of the Lord; white; holyday of obligation; Nm 6:22-27 / Gal 4:4-7 / Lk 2:16-21 (18); proper psalms of the Office. No other celebration on the date. Printed p. 5 (PDF p. 7): Year B from 29 November 2026 to 21 November 2027. Note 4, printed p. 6 (PDF p. 8), and its Spanish form, printed p. 51 (PDF p. 53): in Hawaii only Christmas and the Immaculate Conception are holydays of obligation. The notes that suspend an obligation in 2027 do not touch 1 January. The Spanish proper calendar (printed p. 53, PDF p. 55) has no entry on 1 January |
| USCCB, Spanish readings page for the day, <https://bible.usccb.org/es/bible/lecturas/010127.cfm> | Answered an ordinary request on 30 December 2026: HTTP 200, 55,136 bytes, SHA-256 `31b605f9970f2b5dfa6ab1f58deae7c55212a335fa9aa68a1b8d687f101fe28a`. No state of it is registered. Restricted; read in ignored scratch space and not retained | "Lectionary: 18"; Números 6, 22-27; Salmo 66, 2-3. 5. 6 y 8, R. (2a), in three strophes; Gálatas 4, 4-7; Hebreos 1, 1-2; Lucas 2, 16-21; one form of each. A notice says the readings come from the CEM's *Leccionarios* I–III, and that the psalms are those used in Mexico and a parish may use a different text |

Calendar, Spanish page and *Ordo* agree on the number and on every reading's
chapter and verses. The calendar gives no psalm or acclamation verse; there the
Spanish page and the *Ordo* agree. Nothing fails closed.

**The days around it.** 27 December 2026 was the Feast of the Holy Family (no.
17). Thursday 31 December is the seventh day within the octave (no. 204);
Saturday 2 January is the Memorial of Saints Basil and Gregory Nazianzen (no.
205); Sunday 3 January is the Epiphany in the United States (no. 20). A Mass on
the evening of 31 December that anticipates the solemnity uses this formulary
and these readings; it is not a Vigil form. The Gospel's first five verses
overlap the Mass at Dawn of Christmas (no. 15, Lc 2, 15-20), and the acclamation
verse comes from the second reading of the Mass during the Day (no. 16,
Hb 1, 1-6).

## Appointed inventory

Fourteen text-bearing elements stand in thirteen ritual places: ten required,
two appointed as alternatives, one conditional and one optional. Missal
elements are cited to the owner. Lectionary boundaries were read in the page
image of artifact p. 68 (printed p. 14) of the *Ordo lectionum Missae*, editio
typica altera (1981), no. 18,
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copy of 30 December 2026, SHA-256
`ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d`, 21,487,058
bytes, matched before reading), and on the Spanish readings page.

Citations follow the Spanish liturgical style. The psalm is cited as Sal 66
(67): 66 is the number of the *Ordo*, of the USCCB page, of the Vulgate and of
the Torres Amat; 67 is the Hebrew. Verse numbers count the title as v. 1 in both.

| Order | Key | Element (Spanish name) and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon-a` | Antífona de entrada *Salve, sancta Parens*; no biblical citation; owner | Introductory Rites. From Sedulius, not Scripture (owner, finding 4) | appointed alternative |
| 2 | `entrance-antiphon-b` | Antífona de entrada *Lux fulgebit hodie super nos*; cf. Is 9, 1. 5 (Vulgata 9, 2. 6); Lc 1, 33; owner | Same place, printed after *Vel*. A free adaptation (owner, finding 4) | appointed alternative |
| 3 | `collect` | Oración colecta *Deus, qui salutis aeternae*; owner | After the Gloria. Cited in the close corrected in 2008 (owner, finding 2) | required |
| 4 | `first-reading` | Primera lectura: Nm 6, 22-27; *Leccionario* no. 18 | The Lord tells Moses how Aaron and his sons are to bless Israel (vv. 22–23), the threefold blessing (vv. 24–26) and the promise joined to the name (v. 27). Whole unit. The law of the Nazirite (6, 1-21) and the offerings of the leaders (ch. 7) are outside. *Ordo* titulus: *Invocabunt nomen meum super filios Israel, et ego benedicam eis* | required |
| 5 | `responsorial-psalm` | Salmo responsorial: Sal 66 (67), 2-3. 5. 6 y 8; R. 2a; *Leccionario* no. 18 | Three strophes. Not sung: the title (v. 1), v. 4, which v. 6 repeats, and v. 7, the earth's yield. *Ordo* response: *Deus misereatur nostri, et benedicat nobis* | required |
| 6 | `second-reading` | Segunda lectura: Gal 4, 4-7; *Leccionario* no. 18 | From the fullness of time and the Son born of a woman, born under the Law, to adoption, the Spirit who cries *Abba*, and the heir. The minor heir under guardians (4, 1-3) and the return to slavery (4, 8-11) are outside. *Ordo* titulus: *Misit Deus Filium suum, factum ex muliere* | required |
| 7 | `gospel-acclamation` | Aclamación antes del Evangelio: Hb 1, 1-2; *Leccionario* no. 18 | With the Alleluia. The *Ordo* prints it without *Cf.*, though it omits *multisque modis* and stops within v. 2, at *in Filio* | required |
| 8 | `gospel` | Evangelio: Lc 2, 16-21; *Leccionario* no. 18 | The shepherds find Mary, Joseph and the child (v. 16) and tell what they heard (vv. 17–18); Mary keeps these things in her heart (v. 19); the shepherds return (v. 20); the eighth day, the circumcision and the name Jesus given by the angel before the conception (v. 21). The angels and the shepherds' resolve (2, 8-15) and the presentation in the Temple (2, 22-40) are outside. *Ordo* titulus: *Invenerunt Mariam et Ioseph et infantem. Et post dies octo, vocatum est nomen eius Iesus* | required |
| 9 | `prayer-over-offerings` | Oración sobre las ofrendas *Deus, qui bona cuncta inchoas benignus et perficis*; owner | After the preparation of the gifts | required |
| 10 | `preface` | Prefacio *Praefatio I de beata Maria Virgine*, *De maternitate beatae Mariae Virginis*; owner | Opens the Eucharistic Prayer. Insertion for the day *Et te in maternitate*, as corrected in 2008 | required |
| 11 | `communicantes` | *Communicantes* proper to the Nativity and its octave; owner | Within the Roman Canon only | conditional |
| 12 | `communion-antiphon` | Antífona de la Comunión *Iesus Christus heri et hodie*; Hb 13, 8; owner | At Communion | required |
| 13 | `prayer-after-communion` | Oración después de la Comunión *Sumpsimus, Domine, laeti sacramenta caelestia*; owner | Concludes the Communion Rite. Names Mary Mother of the Son and Mother of the Church | required |
| 14 | `solemn-blessing` | Bendición solemne *Initio anni*, *Deus, fons et origo totius benedictionis*; owner | Concluding Rites, in place of the simple blessing | optional |

These are the counterpart's fourteen keys in the same order. No Sequence,
Offertory antiphon, second Collect, prayer over the people or second response
is appointed.

**Relationship classes, preliminary.** *Praenotanda* no. 95 a (printed pp.
XL–XLI, artifact pp. 40–41; p. 41 read in the page image) says that on the
Octave of the Nativity and Solemnity of the Holy Mother of God the readings
treat both of the Virgin Mother of God and of the conferral of the Most Holy
Name of Jesus. The three readings are therefore `seasonal or ritual`, and the
*Ordo* itself states two themes for the set. It does not say which reading
carries which, and it names no theme of the civil new year or of peace. The
psalm is `responsorial` and the verse `acclamatory` (General Instruction 61–62).
What follows is `textual observation`: the name put on Israel (Nm 6, 27) and
the name given to the child (Lc 2, 21); the blessing asked in Sal 66 in words
close to Nm 6, 24-25; *factum ex muliere, factum sub lege* (Gal 4, 4) and the
circumcision on the eighth day (Lc 2, 21). Links between these and the Missal's
prayers are `source-grounded synthesis` or an `editorial or AI proposal`.

*Praenotanda* no. 123 (printed p. XLIX, artifact p. 49, read in the scan's OCR
text only) says that a titulus shows the chief theme of its reading and, where
needed, the link between the readings of one Mass. The first and third tituli
at no. 18 both speak of a name. That is an observation, not a statement by the
*Ordo* that it links them.

## What the Latin and Spanish witnesses change in sense

Recorded by description, so that the study does not explain a word the assembly
will not hear. The Spanish page's wording is not reproduced.

| Place | Difference |
| --- | --- |
| Nm 6, 25 | The *Nova Vulgata* (*Illuminet*) and the USCCB page have the Lord's face shine. The Clementine has *Ostendat … faciem suam*, and the Torres Amat follows it («te muestre apacible su rostro») |
| Nm 6, 26 | Both Latin texts and the Torres Amat turn the Lord's face toward the one blessed. The USCCB page names no face in this verse |
| Sal 66, 2-3 | Both Latin texts and the Torres Amat have God's face shine on us. The Mexican psalm's first strophe does not name the face, so its echo of Nm 6, 25 is not heard there. V. 2 has a second plea for mercy in the Clementine and the Torres Amat, and none in the *Nova Vulgata*. V. 3 is a first-person purpose in the Clementine and the Torres Amat (*ut cognoscamus*), impersonal in the *Nova Vulgata* (*ut cognoscatur*) |
| Gal 4, 4 | Latin *factum … factum*. The USCCB page has the verb of birth in both members; the Torres Amat has «formado de una mujer, y sujeto á la Ley» |
| Gal 4, 6 | *corda vestra* in the Clementine, the Torres Amat and the USCCB page; *corda nostra* in the *Nova Vulgata* |
| Gal 4, 7 | The *Nova Vulgata* (*non es servus*) and the USCCB page address one hearer; the Clementine is in the third person; the Torres Amat addresses a plural «vosotros» and adds «por Christo» |
| Hb 1, 1-2 | The *Ordo*'s Latin verse drops *multisque modis*; the Spanish verse keeps that member. The Torres Amat adds «Jesu-Christo» to v. 2 |
| Lc 2, 17 | *Cognoverunt* in the Clementine, and in the Torres Amat the shepherds make sure of what they had been told; *notum fecerunt* in the *Nova Vulgata*, and on the USCCB page they tell it. The proclaimed sense is that they made it known |
| Lc 2, 21 | The Latin makes the circumcision a circumstance of the naming; the USCCB page tells both |
| Hb 13, 8 | *ipse et in saecula* in the Missal and the Clementine; *idem, et in saecula* in the *Nova Vulgata* |

## Branches and other text-bearing parts of this Mass

No local selection was supplied for any branch, and none is inferred. Missal
rubrics are cited through the owner.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `entrance-antiphon-choice` | The formulary prints two antiphons joined by *Vel* | appointed alternative | 1, 2 | Unselected. Both are studied |
| `eucharistic-prayer-with-marian-preface` | The formulary appoints Preface I of the Blessed Virgin; General Instruction 365 a–c on Prayers I–III | permitted | 10, 11 and the Eucharistic Prayer | Unselected. Prayer I is especially suited to days with their own *Communicantes*, as this is; Prayer III is preferred on Sundays and feast days; Prayer II has its own Preface but may take another. If it is used with its own, element 10 is not said |
| `communicantes-with-roman-canon` | *Quando adhibetur Canon romanus, dicitur Communicantes proprium* | conditional | 11 | Unselected. Said if and only if Prayer I is used |
| `eucharistic-prayer-iv-with-preface` | General Instruction 365 d: its Preface may not be changed; it is for Masses without a Preface of their own and for Sundays in Ordinary Time | not applicable | 10 | This Mass has its own Preface |
| `nativity-preface` | Preface rubrics nos. 35–37 | not applicable | 10 | The formulary names its own Preface (owner, finding 1) |
| `entrance-or-communion-chant-substitution` | General Instruction 48 and 87 | permitted | 1, 2, 12 | Unselected. A sung substitute replaces the antiphon, so no claim resting on an antiphon's words holds where it is not used |
| `psalm-or-acclamation-chant-substitution` | General Instruction 61 and 62 a | permitted | 5, 7 | Unselected. The Lectionary's psalm and verse are the studied layer. The *Ordo*'s common Christmas psalms were not read |
| `offertory-chant` | General Instruction 74 | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon; that does not mean the rite has no chant |
| `sprinkling-rite` | General Instruction 51: on Sundays | not applicable | Introductory Rites | The day is a Friday |
| `concluding-blessing-form` | *Adhiberi potest formula benedictionis sollemnis*; at the priest's discretion | permitted | 14 | Unselected |
| `civil-new-year-mass` | The Mass *Initio anni civilis* carries its own rubric (2002 Missal, physical p. 700) that it may not be said on 1 January, the solemnity | not applicable | whole Mass | Excluded. The civil new year enters the appointed texts only through the optional blessing |
| `ritual-or-various-needs-mass` | General Instruction 372 and 374, which exclude solemnities | not applicable | whole Mass | Excluded |
| `vigil-mass` | The Missal and the *Ordo* print none | not applicable | whole Mass | An anticipated Mass uses these texts |
| `sunday-occurrence` | Stable registry; Universal Norms 35 | not applicable | whole Mass | 1 January 2027 is a Friday. On a Sunday the formulary would be the same |
| `local-proper-calendar` | Universal Norms 59: proper solemnities stand at place 4, below this one | not applicable | whole Mass | No local calendar was supplied. Any local case belongs to a local resolution |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | *Dicitur Gloria in excelsis*; General Instruction 53 | required |
| Creed | *Dicitur Credo*; General Instruction 68 | required |
| Homily | Authored. Required on holydays of obligation at Masses with the people (General Instruction 66) | not applicable as an appointed text |
| Universal Prayer | Locally composed | not applicable as an appointed text |
| Sequence | None appointed | not applicable |
| Colour | White: General Instruction 346 a (feasts of Mary) and the 2027 calendar. The formulary has no colour rubric | — |

## General Instruction states read

| State | What was read, and its limit |
| --- | --- |
| Latin typical text, printed in the 2002 Missal artifact named in the owner | Nos. 48, 51, 53, 61, 62, 66, 68, 74, 87, 346 a, 365 a–b, 372, 374 and 376. No. 365 c–d was not found in the text layer |
| Spanish text at the Holy See's site (<https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20030317_ordinamento-messale_sp.html>), 327,453 bytes, SHA-256 `df7b780f5df7ac17779cc98e083c2a2c678805b62e69106602a62d77cce788e8` | The same numbers, with 365 a–d. This state is not registered. It is not the United States Spanish text |
| United States text (English; registered captures of chapters II, VII and VIII) | **Not read again.** The Wayback Machine answered each request on 30 December 2026 with HTTP 429, and one repeat after a pause with the same. The live USCCB pages, and its page for the Spanish text, answered HTTP 403; no way round was tried. The registered passages for nos. 48, 51, 53, 61, 62, 68, 74, 87 and 365 a–d describe the United States options (for the Entrance and Communion chants, four each; for the psalm, the *Graduale*, the *Graduale Simplex* or another approved collection, but no song or hymn). They rest on earlier reads |

No branch above depends on wording found only in the United States text. A
document that states the four United States options must cite the registered
passages, or research must read the captures.

## Spanish names used

From `src/sources/inventories/liturgical-terms-es-us-v1.toml`, compared on 30
December 2026 with the Holy See's Spanish General Instruction above and with the
day's USCCB page.

| Unit | Spanish name | State |
| --- | --- | --- |
| Entrance Antiphon | Antífona de entrada | verified |
| Collect | Oración colecta | verified |
| First Reading; Second Reading | Primera lectura; Segunda lectura | verified; the day's page prints both |
| Responsorial Psalm | Salmo responsorial | verified; the day's page prints it |
| Gospel Acclamation | Aclamación antes del Evangelio | verified; the day's page prints it |
| Gospel | Evangelio | verified; the day's page prints it |
| Prayer over the Offerings | Oración sobre las ofrendas | verified |
| Preface | Prefacio | verified |
| Communion Antiphon | Antífona de la Comunión | **unverified** in the termbase; General Instruction 269 has «antífona de Comunión» |
| Prayer after Communion | Oración después de la Comunión | verified |
| Solemn Blessing | Bendición solemne | verified |
| *Communicantes* | none in the termbase | Keep the Latin name with a Spanish description. The Holy See's Spanish General Instruction names it by its own Spanish incipit, which is not the United States *Misal*'s as far as is known |

Book names as the day's page prints them: Números, Salmo, Gálatas, Hebreos,
Lucas. Abbreviations: Sal, Is, Lc and Hb are verified in the termbase; Nm and Gal
are recorded there as conventions, unverified, and stand in this record on that
footing. The *Misal*'s Spanish title for the Preface was not read; name it
by its Latin title with a description.

## Rights state

- **Misal Romano.** No Spanish of it is printed or closely paraphrased
  (`liturgical-spanish-us-rights-v1.toml` `[the_misal_romano]`,
  `[no_standing_grant]`). Each oration, the Preface, the *Communicantes* and the
  blessing are given by Latin incipit with a Spanish description. No project
  rendering stands in their place (`[routes_examined]`).
- **Leccionario.** Its readings, psalm and acclamation are not reproduced. They
  are cited by *Leccionario* number and locus with a link to
  <https://bible.usccb.org/es/bible/lecturas/010127.cfm>. The Mexican psalm is
  never presented as what every parish hears (`psalm_caution`).
- **Latin.** The complete Latin of the Collect and of both Entrance antiphons
  has a recorded public-domain basis (owner, finding 6). The other Missal texts
  are limited to incipits and short identifying phrases
  (`postconciliar-latin-rights-v1.toml`).
- **Title.** Used as a name under `[celebration_titles]`.
- **No text for vocal prayer** is composed or translated.

## Torres Amat verse texts available

The study text is the Torres Amat Bible in the 1883–84 Barcelona printing
(`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`,
Emendatio's CC0 transcription), public domain, labelled wherever it appears as
**not the text proclaimed at Mass**. The six tracked verse files were hashed on
30 December 2026 and each matched its registration. No appointed verse is
missing.

| Passage | Tracked file (SHA-256 prefix) | Scan leaf | Matters the documents must handle |
| --- | --- | --- | --- |
| Nm 6, 22-27 | `verse-text-04-numeros` (`9e0c0f29`) | AI156 160 | Follows the Clementine at v. 25; see the table of differences |
| Sal 66, 2-3. 5. 6. 8 (1, 4, 7 as context) | `verse-text-21-salmos` (`cf02dd5e`) | AI158 40 | Vulgate numbering, as the *Ordo*. V. 2 is fuller than the *Nova Vulgata*. Not the Mexican psalm |
| Gal 4, 4-7 (1–3, 8 as context) | `verse-text-55-galatas` (`9efc7ee8`) | AI159 253 | *Vosotros* forms stand only inside the quoted witness. V. 6 explains *Abba* («esto es, Padre mio») |
| Hb 1, 1-2; 13, 8 | `verse-text-65-hebreos` (`88555682`) | AI159 309; 325 | 1, 2 adds the name of Christ. The acclamation is an abridged form of the verses |
| Lc 2, 16-21; 1, 33 | `verse-text-49-lucas` (`4892c304`) | AI159 75; 74 | 2, 17 differs in sense from the proclaimed text; 2, 21 adds «el niño» with the Clementine |
| Is 9, 2. 6 (NV 9, 1. 5) | `verse-text-27-isaias` (`9713dff8`) | AI158 176 | Vulgate verse numbers. V. 6 carries added glosses. It may stand beside the second Entrance antiphon as its source, never as its text |

**Owed before any verse is quoted.** None of these verses is in the edition's
scan-collation table (`scan-collation-f5fb50f1`). The transcription flattens the
printing's italics, which mark the translator's additions, so «apacible» and
«Jesu-Christo», for example, may be glosses. Research must compare each quoted
verse with its scan leaf. The leaf numbers come from Emendatio's page map
(`emendatio-bible-pages-3eac55e2`, fetched on 30 December 2026, hash matched);
the leaves themselves were not opened.

## Lawful study-text routes

- **Scripture.** The Torres Amat as above, with the standing notice. The
  psalm's omitted verses and the partial Hb 1, 2 are shown as omissions.
- **Latin comparison.** The Clementine Vulgate
  (`edition.catholic-church.vulgata-clementina.ebible-latvuc`), public domain;
  the *Nova Vulgata*, restricted, for short comparisons only. Its six books used
  here (Numbers, Psalms, Isaiah, Luke, Galatians, Hebrews) were fetched on 30
  December 2026 and matched their registered hashes.
- **Orations, Preface, *Communicantes*, blessing.** Latin incipit and an
  original Spanish description, cited to the owner.
- **Sedulius.** The antiphon's source is public-domain Latin; a Spanish version
  must be a published one or the study's own labelled rendering.
- **Other authors.** A published Spanish translation first, else the study's
  own rendering from the original language, recorded in
  `research/renderings.toml`. Nothing is rendered from English.

## Sources read for this resolution

Read in the source library first: the artifact and passage records named above,
the Spanish rights record and termbase, the Latin rights and provenance
records, the edition and stable registries, the production plan and the
Makefile. Fetched whole into ignored scratch space on 30 December 2026 and
matched to registered hashes before reading: the 2027 calendar, the 2002
Missal, *Notitiae* 44 (2008), the 1981 *Ordo*, six books of the *Nova Vulgata*,
the Sedulius web text and Emendatio's page map. Read in unregistered states:
the day's Spanish readings page and the Holy See's Spanish General Instruction.
Refused: the United States General Instruction captures and live pages. Nothing
fetched is retained in the repository.

## Remaining verification

- **Registration.** Register and bind the day's Spanish readings page (metadata
  only) and the Holy See's Spanish General Instruction if the documents cite
  them; settle the title passage; bind the Missal, *Notitiae*, *Ordo* and
  calendar pages listed here.
- **Torres Amat.** The scan comparison above.
- **United States General Instruction.** Read the registered captures when the
  archive answers, at nos. 48, 61, 62, 66, 87, 365, 372 and 374.
- **The owner's open questions.** Sedulius in a critical text, the early
  witnesses of the orations, the antecedents of the Preface and blessing.
- **Reception.** The interpretive lanes named in the handoff (*made of a woman*,
  *his name was called Jesus*, *Mary kept all these words*) are leads; each
  author and locus is to be read at its source, and *Praenotanda* no. 95 a is
  the official basis for the first two.
- **Shared data, not changed here.** In
  `src/sources/calendars/postconciliar/propers.yaml` the entry
  `mary-mother-of-god` says of both Entrance antiphons that the Missal
  appoints them after *Vel*, though it prints *Salve, sancta Parens* first and
  only *Lux fulgebit* after *Vel*; its preface locus gives the insertion in its
  form of 2002; and its note still calls the Communion antiphon unread.
- **Leaf records still to be written at research.** `instance/manifest.md`,
  with these fourteen keys in this order; `propers/verified.md`;
  `research/chronology-inputs.toml`, with the owner as `shared_owner`;
  `research/review-dependencies.toml`, naming the owner, this edition-locale's
  three registry files used here, the rights and terms records and the finding
  aids. The chronology record pins the registry README and formula dispositions
  by hash, so a later edit to either requires regenerating it.
