# Celebration context and complete appointed inventory

First resolved on 12 December 2026 for the `proper-study` v22 production of
this Claude postconciliar leaf in Spanish (es-US), run `d021b7e0f3afa090`,
seeded at commit `5418aa425577cd5e87cca0daa2b3dcdeca0bb67e`. Re-resolved on
13 December 2026 for the `proper-study` v22 run `afcf740e1cc0fab3`, seeded at
commit `00bcf8e75357b0fa9a716e6dfd6f66493736f9d2`, which opened from that run's
records and accepted none of them. It is a research record and is written in
English.

**What the re-resolution checked again (13 December 2026).** Fresh copies of
the 2026 and 2027 national calendars, the 1981 *Ordo lectionum Missae* scan,
the 2002 Missal and the chapter VIII General Instruction capture were fetched
whole from their recorded locations and each matched its registered SHA-256
and byte size before any page was read. In them were read again: the 6
December entries (2026 printed p. 45; 2027 printed p. 11), the 2027 cycles
table (printed p. 5), the Spanish appendix's opening (printed p. 51), note 6
(printed p. 52), the Spanish proper calendar's December entries (printed
p. 53) and the *Títulos litúrgicos* list (printed p. 54); the *Ordo*'s no. 5
and the no. 4 Alleluia it refers to (artifact p. 60, page image),
*Praenotanda* no. 93 (artifact p. 40) and no. 119 with note 123 (artifact
p. 48); the Missal's formulary (physical pp. 87–88), Preface rubric (p. 311),
Advent solemn blessing (p. 370), Universal Norms 5, 40, 59 and 60 and the
General Calendar on 6 December (pp. 64–65, 67, 70, 81); and General
Instruction nos. 372 and 374. Each agrees with what this record states. The
seven Torres Amat verse files were re-hashed against their registrations and
contain every appointed verse; the calendar finding aids, the shared-owner
resolver and the Makefile edges were run again (see the rows below). The
witnesses not re-read on 13 December are named under *Sources read for this
resolution*. Nothing in this
record's inventory, boundaries, branches or title changed at the
re-resolution; the changes are to its account of what is outstanding.

The research handoff `workflows/handoffs/spanish-advent-2026-12-12/pc-s02.md`
was read as preliminary leads. So were the English counterpart's records that
the handoff pins by digest, of which each resolution opened
`research/context.md` only, after checking its SHA-256 against the handoff
(`e9ef4e05…`). Every locus that record pointed to and that this record uses
was read again at its source on 12 December 2026; nothing here rests on the
counterpart's reading. The counterpart's study, concise study and homily, its
other leaf files, the English edition-locale's shared owner for this Sunday,
any other provider's leaf, the other Spanish leaf and every 1962 record were
not opened at either resolution. Nothing in this record comes from the 1962 calendar, Missal or
propers, including those for the same civil Sunday. This record settles what
is studied. It contains no study prose, no Spanish of the *Misal* or the
*Leccionario*, and no review verdict; research collates the sources and may
correct it from evidence.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s02-second-sunday-of-advent-year-b`; calendar family `postconciliar`, path family `temporal`; language es-US, as `release/site-languages.toml` derives it from the edition-locale |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S02`, Second Sunday of Advent, stem `pc-s02-second-sunday-of-advent`; registered keys `PC-S02-A`, `PC-S02-B`, `PC-S02-C` for Lectionary nos. 4, 5, 6. Slugs stay in English |
| Formula key and slug | `PC-S02-B`; the full slug is the stem plus `-year-b`. No form, branch or occurrence suffix is admitted. Every reading of no. 5 has one form only, so the target carries no reading branch |
| Registry checks | The Ordinary Time owner arithmetic does not apply to a `PC-S` parent outside Ordinary Time II–XXXIII. The owner rule for such a parent is `temporal/shared/formularies/<required-slug-stem>/`, here `pc-s02-second-sunday-of-advent`. No. 5 for Year B agrees with both national calendars and with the *Ordo lectionum Missae* below |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S02-B`, added at the first resolution: adopted as the stable registry lists it, with no cycle expansion. Dated result in [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S02-B`, added at the first resolution. The registry [README](../../../registry/README.md) records the addition and the owner's opening. Both rows were checked again on 13 December 2026 against the re-read witnesses and stand unchanged. `scripts/_proper_study.py::postconciliar_shared_owner` resolves the row to the owner below (run again on 13 December 2026) |
| Canonical Missal owner | [Second Sunday of Advent](../../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md), at the registry-fixed path under this edition-locale, opened at the first resolution and shared with the Year A and Year C targets. It alone carries the formulary's witnesses, locators, element boundaries, variation check and rights disposition; this record cites its result and restates none of its evidence. Its formulary table was checked again on 13 December 2026 against a fresh copy of the 2002 Missal and stands unchanged. Nothing is imported from the English edition-locale |
| Build edge | Added at the first resolution: the Makefile declares, against `$(POSTCONCILIAR_ES_US_ROOT)`, `temporal/shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md` as a prerequisite of this identity's study, `-synthesis` and `-homily` PDFs, and the edition-locale's `registry/*.md` as a prerequisite of every PDF under it. On 13 December 2026 `make -n -p PROVIDER=claude` listed the owner record and the three registry records among the prerequisites of all three PDFs |
| Missal | *Misal Romano, tercera edición*, for the dioceses of the United States of America, Spanish: confirmed 1 July 2016 (Prot. n. 170/14), usable from Pentecost 2018, required from the First Sunday of Advent, 2 December 2018; © 2014 USCCB–CEM, United States proper texts © 2017 USCCB (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml` `[the_misal_romano]`, verified there on 12 December 2026). **Not held and not read.** Latin base *Missale Romanum*, editio typica tertia (2002), *reimpressio emendata* (2008), read for the formulary through the owner |
| Leccionario | The Mexican *Leccionarios* I–III of the Comisión Episcopal de Pastoral Litúrgica of the Conferencia Episcopal Mexicana (© 1987, fifth edition September 2004), as the USCCB publishes their readings in Spanish at <https://bible.usccb.org/es>, by the maintainer's choice of 12 December 2026 (registry README; rights record `[the_leccionario]`). No United States Spanish *Leccionario* is in use; the 2009 book is not used. The printed Mexican volumes were not inspected, so whether they print no. 5 at this Sunday is unverified; the number used here is the *Ordo*'s and the national calendars' |
| Other controlling books | *Ordo lectionum Missae*, editio typica altera (1981), no. 5, and its *Praenotanda*; the *Normae universales de anno liturgico et de calendario* and the *Calendarium Romanum generale*, read in the Latin printed in the 2002 Missal; the General Instruction for the United States (see *General Instruction states read*); the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and 2027, with the 2027 calendar's Spanish appendix |
| Territory | Dioceses of the United States of America, celebrations in Spanish, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, so none is applied, computed or excluded for an unnamed church |
| Language of the celebration | The Spanish of the *Misal Romano* and of the Mexican *Leccionario* governs the celebration. This production prints none of it (see *Rights state*) |
| Publication mode | Full three-document study under the Spanish rights position, authorized for provider `claude` on 12 December 2026 by `guidance/liturgy/propers-production-plan.md` (“Authorized 2026-12-12: provider `claude`, identity …`pc-s02-second-sunday-of-advent-year-b`”), which leaves publication to main outside that decision. No reference-only scope is authorized for any target, so this leaf is not reference-only. Protected *Misal* and *Leccionario* Spanish is treated by description, Latin incipit and locus only |
| Requested study cycle | Year B, stated by the identity's `-year-b` suffix; requested date `2026-12-06` |
| Cycle appointed on the date | Year B: 6 December 2026 falls in the liturgical year that began on 29 November 2026. The requested and the appointed cycle coincide; no substitution is made or needed. The weekday cycle (I in the liturgical year 2027) governs no Sunday, and the Advent weekdays have an annual course |
| Homily audience | «asamblea parroquial hispana de adultos en los Estados Unidos», addressed as *ustedes*. The homily is authored preaching and adds no text to this inventory |

## The Sunday's Spanish title

**«II Domingo de Adviento».** The USCCB calendar for the liturgical year 2027
(edition
`edition.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027`,
the year that opens on 29 November 2026) carries a Spanish appendix that opens
on printed p. 51 (PDF p. 53) and says it gives the titles of the liturgical
days as the United States edition of the *Misal Romano, Tercera Edición*
(2018) gives them. Its list headed *Títulos litúrgicos*, under *Propio del
tiempo*, begins on printed p. 54 (PDF p. 56); the first entry of its group
*Tiempo de Adviento y Tiempo de Navidad* is printed «[I, II, III, IV] Domingo
de Adviento». This Sunday's title in that list is therefore «II Domingo de
Adviento». Read on 12 December 2026 in the text layer of the hash-matched
copy described under *Dated official witnesses*, and read again on 13
December 2026 in a fresh copy that matched the same hash, with the same
result. The passage had not been registered; the first resolution registered
it as
`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-adviento-y-navidad`,
and it is bound in `research/source-bindings.toml`.

The rights position is `[celebration_titles]` in
`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`: the single
title may be used as the name of the celebration this leaf treats, cited to the
list by date and page; the list itself is not reproduced.

The USCCB's Spanish readings page for the date heads the day differently. The
rights record, which read that page on 12 December 2026, records the Advent
pages' headings as «Primer Domingo de Adviento» and «Segundo Domingo de
Adviento». Neither resolution read the page itself (see *Dated official
witnesses*). That heading is quoted only as the page prints it and only where
the page is the thing cited; the leaf's name for the day is the list's form.

## Occurrence on 6 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-06 --json` (run on 12 and again on 13 December
2026, with the same answer) returns two candidates: `advent-2`,
Second Sunday of Advent (temporal, First Sunday of Advent + 7), and
`saint-nicholas-bishop`, an optional memorial pinned to 6 December; season
Advent, Sunday cycle B, weekday cycle I, liturgical year 2027, nothing
unresolved. Under Universal Norms 40 (physical PDF p. 67 of the 2002 Missal)
Advent begins with Evening Prayer I of the Sunday that falls on or nearest
30 November; in 2026 that Sunday is 29 November, so 6 December is the Second
Sunday. The liturgical year ends in 2027: `2027 mod 3 = 2` is Year B.

**Precedence (finding aid only).** `tools/tpt calendar-rubrics day --calendar
postconciliar --date 2026-12-06 --json` (run again on 13 December 2026)
returns `advent-2` as the settled
winner on the basis `place-2-great-day` (locus “NUALC 59 table 2; NUALC 5”).
The governing loci were read on 12 December 2026, and again on 13 December, in the Latin *Normae
universales* printed in the 2002 Missal (see the owner for the artifact and its
hash): no. 5 (physical pp. 64–65), under which the Sundays of Advent, Lent and
Easter take precedence over every feast of the Lord and every solemnity, and a
solemnity falling on one of them goes to the following Monday, except on Palm
Sunday or Easter Sunday; nos. 39–40 (p. 67), on Advent's double character and
its beginning; no. 59 with its table (p. 70), where *Dominicae Adventus,
Quadragesimae et Paschae* stand at place 2 and *Memoriae ad libitum* at place
12; and no. 60 (pp. 70–71), under which, when several celebrations fall on one
day, the one higher in the table is kept. The *Calendarium Romanum generale*
printed in the same artifact (p. 81) inscribes *S. Nicolai, episcopi* on 6
December without a rank, that is, as an optional memorial, and *In Conceptione
Immaculata Beatae Mariae Virginis* as a solemnity on 8 December. The optional
memorial gives way in 2026. The United States General Instruction no. 355
(chapter VII state below) lets the Collect or Mass of an inscribed memorial be
taken only on weekdays, so it brings nothing into this Sunday.

**Dated official witnesses.**

| Witness | Identity and check | What it states |
| --- | --- | --- |
| USCCB, *Liturgical Calendar for the Dioceses of the United States of America* 2027 | Registered artifact `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`. Fresh copies fetched from the recorded publisher URL on 12 and 13 December 2026 each matched the registered SHA-256 `d7997b57de96fdbf6433af917a65597b108c720c930f3c39356bf0f5058074ce` and 662,348 bytes before any page was read. Restricted; not retained | Printed p. 5 (PDF p. 7): the principal celebrations of the liturgical year 2027, which begins with the First Sunday of Advent on 29 November 2026; Sunday cycle Year B from 29 November 2026 to 21 November 2027; the Lectionary and Missal identities of the English edition. Printed p. 11 (PDF p. 13), under the heading *Year B – Weekdays I*, read in the text layer: 6 December, Sunday, Second Sunday of Advent, violet; Is 40:1-5, 9-11 / 2 Pt 3:8-14 / Mk 1:1-8; Lectionary (5); Psalter Week II. No other celebration and no bracketed optional memorial stands on the date. Spanish appendix: miscellaneous note 6 (printed p. 52, PDF p. 54) says in Spanish that the liturgical year 2027 begins on the First Sunday of Advent, 29 November 2026; the proper calendar of the United States in Spanish (PDF p. 55) has nothing on 6 December (its December entries are the Immaculate Conception on 8 December and Our Lady of Guadalupe on 12 December); the *Títulos litúrgicos* list (printed p. 54, PDF p. 56) as above |
| USCCB, *Liturgical Calendar for the Dioceses of the United States of America* 2026 | Registered artifact `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2026.usccb-pdf-4bd9add0`. Fresh copies fetched from the recorded publisher URL on 12 and 13 December 2026 each matched the registered SHA-256 `4bd9add07512396a2323aa977bc4816a5fad6348262e12740bcee97c77372d02` and 839,777 bytes. Restricted; not retained | Printed p. 45 (PDF p. 47), under *Year B – Weekdays I*: the same entry for 6 December as the 2027 calendar, with the same citations, Lectionary number, Psalter week and colour, and no other celebration on the date |
| USCCB, Spanish readings page for 6 December 2026, <https://bible.usccb.org/es/bible/lecturas/120626.cfm> | No state of this page is registered. A direct request on 12 December 2026 was answered HTTP 403 with a 15,748-byte connection-check page (SHA-256 `487b4536…`); no attempt was made to defeat it, and the page's content was not read for this leaf. The rights record holds the state it read on 12 December 2026 (55,772 bytes, SHA-256 `ea549b7471252933a0ab4f85bb2f88b9f90da95edb32ba2ff72770213adb0c69`, unregistered). The Internet Archive lists captures of the URL, the latest dated 7 December 2026; none is registered and none was read. On 13 December 2026 the production's coordinator decided that the page stays unread and that no other route to it is to be tried; the re-resolution made no request to it | Recorded in `liturgical-spanish-us-rights-v1.toml`, not re-read here: the day's heading «Segundo Domingo de Adviento»; the readings headed «Lectionary: 5»; the notice that the readings are taken from the CEM's *Leccionarios* I–III, used with permission; and the caution that the page prints Mexico's responsorial psalms and that a parish may use a different text. **Not read by anyone for this leaf, and under the coordinator's decision not to be read:** the page's Spanish citations of each reading, its psalm locator and response, its acclamation verse, and the verses its psalm strophes actually sing. The documents therefore cite each reading by *Leccionario* no. 5 and the *Ordo*'s Latin boundaries verified on the 1981 scan, link to the page without describing what it prints, and say that the Spanish psalm division and acclamation are unverified against it |

Computation, precedence and both calendars agree on the celebration, the
cycle, the Lectionary number and every reading's chapter and verses; nothing
fails closed. The Spanish readings page's own citations remain unread, by the
coordinator's decision (see *Remaining verification for research*).

**The days around it.** The 2027 calendar gives Monday 7 December to the
Memorial of Saint Ambrose (no. 181) and Tuesday 8 December to the Solemnity of
the Immaculate Conception, patronal feast of the United States and a holyday of
obligation (no. 689). Because the Sunday begins with its Evening Prayer I, an
anticipated Mass on Saturday evening, 5 December, uses this same formulary and
readings; it is not a Vigil form and has no key. The Missal repeats this
Sunday's Prayer over the Offerings and Prayer after Communion on the Tuesday and
Friday of the first three weeks of Advent (owner, finding 3).

## Appointed inventory

Twelve ritual places carry twelve text-bearing elements: eleven required and
one optional. Spanish names of the Mass parts are those of
`src/sources/inventories/liturgical-terms-es-us-v1.toml` (see *Spanish names
used*). Missal elements are cited to the owner, whose record holds their
locators, incipits and findings. Lectionary boundaries were read in the two
national calendars and in the *Ordo lectionum Missae*, editio typica altera
(1981), no. 5, *Dominica secunda Adventus*, Year B, read on 12 December 2026
and again on 13 December 2026
in the page image (130 dpi) of printed p. 6, artifact p. 60, of the registered
scan
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copies from the recorded Internet Archive location on each date, SHA-256
`ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d`, 21,487,058
bytes, matched before reading). The same page carries Year A (no. 4), whose
Alleluia verse no. 5 takes by reference.

Citations are in the Spanish liturgical style the profile names (chapter and
verse with a comma, verses joined by a period, groups by a semicolon). Psalms
are cited with both numberings: the first number is the one the *Ordo* uses,
after the 1969 *Nova Vulgata* psalter, which keeps the Vulgate numbering
(*Praenotanda* no. 119 and its note 123, printed p. XLVIII, artifact p. 48,
page image); it is also the Torres Amat's numbering. The number in parentheses
is the Hebrew.

| Order | Key | Element (Spanish name) and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | Antífona de entrada *Populus Sion, ecce Dominus veniet*; Cf. Is 30, 19. 30; owner | Introductory Rites, at the entrance. A free adaptation, marked *Cf.* by the Missal (owner, finding 4) | required |
| 2 | `collect` | Oración colecta *Omnipotens et misericors Deus, in tui occursum Filii festinantes*; owner | Concludes the Introductory Rites. No Gloria precedes it on this Sunday. Long conclusion | required |
| 3 | `first-reading` | Primera lectura: Is 40, 1-5. 9-11; *Leccionario* no. 5 | Liturgy of the Word. One form only, in two segments. Opens with the double command to console God's people (v. 1) and runs through the voice in the desert, the levelled valleys and mountains and the glory of the Lord seen by all flesh (v. 5); omits vv. 6–8 (all flesh is grass; the word of God stands for ever); resumes with the herald on the high mountain who tells the cities of Judah *Ecce Deus vester* (v. 9), the Lord coming in strength with his reward (v. 10) and the shepherd gathering the lambs (v. 11). Ends before v. 12. The *Ordo* prints the titulus *Parate viam Domini* and the incipit *Consolamini, consolamini populum meum* | required |
| 4 | `responsorial-psalm` | Salmo responsorial: Sal 84 (85), 9ab-10. 11-12. 13-14; R. (8); *Leccionario* no. 5 | After the first reading. Three strophes. Vv. 1–7, v. 8 except as the response, and v. 9c are not sung (the *Nova Vulgata* prints v. 9 in three lines; 9ab ends with *et sanctos suos*, so the unsung remainder is the third line, *et ad eos, qui convertuntur corde*; corrected by the research stage on 13 December 2026 from "9cd"). The *Ordo* prints *Ps 84, 9ab-10. 11-12. 13-14* and the response (v. 8) *Ostende nobis, Domine, misericordiam tuam, et salutare tuum da nobis*, which agrees word for word with the tracked Clementine v. 8. Hebrew and Vulgate verse numbers coincide in this psalm, both counting the title as v. 1. The Mexican psalter's text and the verses the USCCB page sings are unread (see the rights record's `psalm_caution`) | required |
| 5 | `second-reading` | Segunda lectura: 2 Pe 3, 8-14; *Leccionario* no. 5 | One form only. Opens with the one day and the thousand years with the Lord (v. 8) and runs through the Lord's patience, the day coming like a thief, the question what manner of people they ought to be, the waiting for new heavens and a new earth, to the charge to be found spotless and at peace (v. 14). V. 15 is not read. The *Ordo* prints the titulus *Novos caelos et terram novam exspectamus* and the incipit *Unum hoc non lateat vos, carissimi* | required |
| 6 | `acclamation` | Aclamación antes del Evangelio: Lc 3, 4. 6; *Leccionario* no. 5 | Before the Gospel. The *Ordo* prints *Ut supra, n. 4*, and no. 4 gives *Lc 3, 4. 6: Parate viam Domini, rectas facite semitas eius; videbit omnis caro salutare Dei*, without *Cf.* The verse is Luke's citation of Isaiah 40:3–5 with v. 5 omitted | required |
| 7 | `gospel` | Evangelio: Mc 1, 1-8; *Leccionario* no. 5 | One form only. The title verse (v. 1); the citation of the messenger and the voice in the desert (vv. 2–3); John baptizing in the desert, the people confessing their sins in the Jordan, his clothing and food (vv. 4–6); his preaching of one mightier who will baptize with the Holy Spirit (vv. 7–8). Ends before v. 9. The *Ordo* prints the titulus *Rectas facite semitas Domini* and the incipit *Initium Evangelii Iesu Christi Filii Dei* | required |
| 8 | `prayer-over-offerings` | Oración sobre las ofrendas *Placare, Domine, quaesumus, nostrae precibus humilitatis et hostiis*; owner | Liturgy of the Eucharist, after the preparation of the gifts; short conclusion | required |
| 9 | `preface` | Prefacio: *Praefatio I de Adventu*, *De duobus adventibus Christi*; owner | Opens the Eucharistic Prayer. Appointed by the formulary's rubric; its own rubric assigns it to Masses of the season to 16 December | required |
| 10 | `communion-antiphon` | Antífona de la Comunión *Ierusalem, surge et sta in excelso*; Bar 5, 5; 4, 36; owner | At Communion. Printed without *Cf.*, though the verses are rearranged and recast (owner, finding 4). One antiphon only | required |
| 11 | `prayer-after-communion` | Oración después de la Comunión *Repleti cibo spiritalis alimoniae*; owner | Concludes the Communion Rite; short conclusion | required |
| 12 | `solemn-blessing` | Bendición solemne *In Adventu*, *Omnipotens et misericors Deus, cuius Unigeniti adventum*; owner | Concluding Rites, in place of the simple blessing. Three invocations, each answered *Amen*, then the Trinitarian blessing | optional |

These are the twelve element keys of the counterpart's architecture as the
handoff lists them, in the same order. The formulary prints no Offertory
antiphon, Sequence, proper Eucharistic Prayer insert, prayer over the people,
second Communion antiphon or second Collect. The *Ordo* prints no alternative
or shorter form of any reading, no second psalm response and no second
acclamation verse for Year B.

**Relationship classes, preliminary.** Read on 12 December 2026 in the *Ordo*'s
page images. *Praenotanda* no. 67 (printed p. XXXIII, artifact p. 33) names as
the best harmony between Old and New Testament readings the one Scripture itself
suggests, and says that in Advent, Lent and Easter the readings of each Mass
are composed in another way, while only the Sundays *per annum* have
semi-continuous apostolic and Gospel readings; no. 68 refuses a thematic
composition imposed for the convenience of preaching. No. 93 (printed p. XL,
artifact p. 40) describes the Sundays of Advent: the Gospels of the second and
third Sundays concern John the Baptist; the Old Testament readings are
prophecies of the Messiah and the messianic time, chiefly from Isaiah; the
apostolic readings give exhortations and proclamations according to the
season's characters. The three readings are therefore each `seasonal or
ritual`, and none is `semi-continuous`. Mark 1:3 cites Isaiah 40:3 and the
acclamation verse is Luke's citation of Isaiah 40:3–5: those are `textual
observation`s about the texts themselves; the *Ordo* does not call the first
reading `officially correlated` with the Gospel in the terms it uses for the
Sundays *per annum*. Under GIRM 61–62 the psalm is `responsorial` and the verse
before the Gospel `acclamatory`. Universal Norms 39 gives Advent a double
character, preparation for the remembrance of the first coming and direction of
minds to the second; the appointed Preface's title names two comings. That is a
`textual observation` about the Missal's own words. The Missal antiphons,
orations, Preface and blessing are shared by all three cycles; every connection
between them and the Year B readings is `source-grounded synthesis` or an
`editorial or AI proposal`, as the three-document profile settles.

**The *Ordo*'s tituli.** *Praenotanda* no. 123 says a titulus, usually taken
from the words of the text, indicates the chief theme of its reading and, where
necessary, shows the link between the readings of one Mass. At no. 5 the *Ordo*
prints *Parate viam Domini* (Is 40:3, first member), *Novos caelos et terram
novam exspectamus* (2 Pt 3:13, recast) and *Rectas facite semitas Domini*
(Mk 1:3, recast, *Domini* where the verse has *eius*). What these establish
about a link between the readings is for research; no. 123 permits a link to
be shown and does not say these show one.

## Branches and other text-bearing parts of this Mass

No local selection was supplied for any branch, and none is inferred. The
Missal rubrics were read in the 2002 Latin witness (formulary pp. 87–88;
Preface rubric p. 311; solemn blessings pp. 370–371). The General Instruction
loci were read in the states listed under *General Instruction states read*.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `entrance-or-communion-chant-substitution` | GIRM 48 and 87 in the United States text: four options for each chant (the Missal antiphon, or the *Graduale Romanum* antiphon with its psalm; the *Graduale Simplex* antiphon and psalm of the time; a chant from another collection approved by the Conference of Bishops or the Diocesan Bishop; another suitable liturgical chant, likewise approved). Without singing, the Missal antiphon is recited (48) or may be recited (87) | permitted | 1, 10 | Unselected. The Missal antiphons are the studied layer. A sung substitute replaces the antiphon's text at that celebration, so no claim resting on an antiphon's wording holds where it is not used |
| `psalm-or-acclamation-chant-substitution` | GIRM 61 and 62 a in the United States text: when the psalm is sung, seasonal responses and psalms may replace the text corresponding to the reading; in the United States, the Responsorial Gradual of the *Graduale Romanum*, the Responsorial or Alleluia Psalm of the *Graduale Simplex*, or an approved antiphon and psalm from another collection; songs or hymns may not replace the Responsorial Psalm. The Alleluia verse is from the Lectionary or the *Graduale* (62 a). The *Ordo*'s common texts (no. 173, printed p. 97, artifact p. 151; no. 174, printed p. 98, artifact p. 152; page images) give for Advent the common response *Veni, Domine, ad liberandum nos!* and the common psalms Ps 24, 4bc-5ab. 8-9. 10 et 14 (R. 1b) and Ps 84, 9ab-10. 11-12. 13-14 (R. 8a only) | permitted | 4, 6 | Unselected. The Lectionary's psalm and verse are the studied layer. With two readings before the Gospel, GIRM 63 does not apply. The second common Advent psalm has exactly this Sunday's verses with a shorter response. The Mexican *Leccionario*'s own common texts were not read |
| `offertory-chant` | GIRM 74: the Offertory chant accompanies the procession with the gifts at least until they are placed on the altar, follows the norms for the Entrance chant, and may accompany the rite even without a procession | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon; that silence does not mean the rite has no chant |
| `sprinkling-rite` | GIRM 51: from time to time on Sundays, especially in Easter Time, the blessing and sprinkling of water may take place instead of the customary Penitential Act | ritual substitution | Introductory Rites | Unselected; it brings its own texts and adds no proper of this formulary. Advent is not excluded by the rule |
| `eucharistic-prayer-with-appointed-preface` | The formulary's rubric appoints Preface I of Advent; GIRM 364 and 365 a–c: Prayer I may always be used and is especially suited to Sundays unless Prayer III is preferred for pastoral reasons; Prayer II, though it has its own Preface, may be used with other Prefaces; Prayer III may be said with any Preface and is preferred on Sundays and festive days | permitted | 9 and the Eucharistic Prayer | Unselected. The Preface is fixed; the Eucharistic Prayer said with it is a choice among I, II and III. If Prayer II is used with its own Preface, element 9 is not said; that combination is recorded and not assumed |
| `eucharistic-prayer-iv-with-preface` | GIRM 365 d: Prayer IV has an invariable Preface and may be used when a Mass has no Preface of its own and on Sundays in Ordinary Time | not applicable | 9 and the Eucharistic Prayer | This Mass has an appointed Preface and is not a Sunday in Ordinary Time; neither condition is met |
| `ritual-or-various-needs-mass` | GIRM 372: Ritual Masses are prohibited on the Sundays of Advent; 374: a Mass for graver need or pastoral advantage, at the direction or with the permission of the Diocesan Bishop, may not be celebrated on, among others, the Sundays of Advent | not applicable | whole Mass | Excluded on this date by the governing text. The Spanish *Misal*'s reported Ritual Mass for First Communion is a Ritual Mass and falls under the same prohibition |
| `concluding-blessing-form` | The formulary's rubric (*Adhiberi potest formula benedictionis sollemnis, p. 606*) and the section rubric of the solemn blessings, usable at the priest's discretion | permitted | 12 | Unselected. Where no solemn blessing is used, element 12 is not said and the simple blessing is given. The use of another solemn blessing or a prayer over the people is not resolved here |
| `local-proper-calendar` | Universal Norms 5, 59 and 60: a proper solemnity of a particular calendar stands at place 4, below the Sundays of Advent at place 2; a solemnity falling on an Advent Sunday is transferred to the Monday | not applicable | whole Mass | No local celebration displaces this Sunday. The Spanish *Misal*'s reported appendix of Masses for the patronal feasts of Spanish-speaking countries cannot displace it either; any such feast falling on 6 December yields to the Sunday. Further local cases belong to a local resolution |
| `advent-wreath` | *Book of Blessings* nos. 1509 and 1513 (United States, 1989), read in the Catholic Culture transcription (see *Sources read*); the printed ritual book, and the Spanish *Bendicional*, were not read | not applicable | Introductory Rites (before Mass or before the Collect) | No. 1509 places the blessing of an Advent wreath on the First Sunday of Advent or the evening before; no. 1513 says that on the Second and later Sundays, when the wreath is used in church, its candles are lit before Mass or immediately before the opening prayer, with no added rites or prayers. The lighting adds no text to this Mass |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | Omitted by the formulary's rubric *Non dicitur Gloria in excelsis*; GIRM 53 has the Gloria on Sundays outside Advent and Lent | omitted |
| Creed | Said by the formulary's rubric *Dicitur Credo*; GIRM 68 has it on Sundays | required |
| Homily; Universal Prayer | Authored or locally composed; no appointed text. On Sundays a homily is required at every Mass with the people (GIRM 66) | not applicable |
| Optional memorial of Saint Nicholas, Bishop | Inscribed on 6 December in the General Calendar; gives way in 2026 under Universal Norms 59–60. No Collect, commemoration or reading of it enters this Mass; GIRM 355 concerns weekdays only | omitted |
| Sequence; proper Eucharistic Prayer insert | None appointed | not applicable |

## General Instruction states read

The United States General Instruction governs every branch row that cites it.
Its Spanish text for the United States (translation © 2019 USCCB) is the one
the registry README names; it was not read, because the USCCB's pages refuse
automated requests and no state of the Spanish text is registered. The national
adaptations it carries were read instead in the registered English states of
the same United States General Instruction, which the source library already
holds as Internet Archive captures of the official pages, each fetched in its
original-bytes form on 12 December 2026 and matched to its registered hash:

| Chapter | Registered state | Loci verified |
| --- | --- | --- |
| II | `artifact.catholic-church.institutio-generalis-missalis-romani.english-us-2011-emended-2021.usccb-chapter-ii-wayback-2026-10-15-b6bc5b79` (decoded 108,769 bytes, SHA-256 `b6bc5b79…`) | Nos. 48, 51, 53, 61, 62, 63, 66, 68, 74 and 87 |
| VII | `…usccb-chapter-vii-wayback-2026-06-13-e973bb8f` (SHA-256 `e973bb8f…`) | Nos. 355, 364 and 365 a–d |
| VIII | `…usccb-chapter-viii-wayback-2026-06-18-dbdf98d9` (SHA-256 `dbdf98d9…`) | Nos. 372 and 374 |

The captures show what the official English pages said on their capture dates
(15 October, 13 June and 18 June 2026). Whether the Spanish United States text
words the same adaptations identically, and with the same numbering, is
unverified; the branch rows above rest on the norms, not on any Spanish
wording, and the documents should cite the General Instruction by number. The
Latin typical rules that exist (the formulary's Gloria, Creed, Preface and
blessing rubrics; Universal Norms 5, 59 and 60) were read in the 2002 Missal
and agree with the rows above.

## Spanish names used

From `src/sources/inventories/liturgical-terms-es-us-v1.toml`, which records
each form's source and whether it was read there. Its «USCCB page» is the
Spanish readings page for 29 November 2026 (`112926.cfm`), not this Sunday's,
and the termbase itself warns that its sources were read through a fetch that
summarised each page. The states below are the termbase's, checked against it
on 13 December 2026; the re-resolution did not re-read the IGMR or the USCCB
page:

| Unit | Spanish name | Termbase state |
| --- | --- | --- |
| Entrance Antiphon | Antífona de entrada | verified (IGMR-es n. 256) |
| Collect | Oración colecta | verified (IGMR-es nn. 54, 259) |
| First Reading | Primera lectura | verified (USCCB page heading, 29 November 2026; IGMR-es n. 128) |
| Responsorial Psalm | Salmo responsorial | verified (IGMR-es n. 61) |
| Second Reading | Segunda lectura | verified (USCCB page heading, 29 November 2026; IGMR-es n. 130) |
| Gospel Acclamation | Aclamación antes del Evangelio | verified (USCCB page heading, 29 November 2026) |
| Gospel | Evangelio | verified (USCCB page heading, 29 November 2026; IGMR-es n. 60) |
| Prayer over the Offerings | Oración sobre las ofrendas | verified (IGMR-es n. 77) |
| Preface | Prefacio | verified (IGMR-es nn. 79a, 216) |
| Communion Antiphon | Antífona de la Comunión | **unverified**: the *Misal* was not read; IGMR-es n. 269 has «antífona de Comunión» without the article |
| Prayer after Communion | Oración después de la Comunión | verified (IGMR-es n. 89) |
| Solemn Blessing | Bendición solemne | verified (IGMR-es n. 185) |
| Homily | Homilía | verified (IGMR-es n. 65) |

The Spanish title the *Misal* gives Preface I of Advent was not read; the
documents name it by its Latin title *Praefatio I de Adventu* with a Spanish
description. Book abbreviations, also from the termbase: Is, Sal, Mc, Lc and
Pe (verified there); Bar and Mal (recorded there as conventions, unverified).
Full book names, where prose needs them, are the Torres Amat edition's modern
names in its book index (Isaías, Salmos, 2 Pedro, Marcos, Lucas, Baruc,
Malaquías); the *Leccionario*'s own reading titles were not read.

## Rights state

- **Misal Romano.** Its Spanish is not printed or closely paraphrased on any
  surface (`liturgical-spanish-us-rights-v1.toml` `[the_misal_romano]`,
  `[no_standing_grant]`). Each oration, the Preface and the blessing are given
  by the Latin incipit from the *editio typica*, cited to the owner, with a
  Spanish description of what the text asks or proclaims. No project
  rendering of a prayer is offered in its place (`[routes_examined]`
  `project_translation`). The Latin itself is limited to incipits and short
  identifying phrases (`postconciliar-latin-rights-v1.toml`).
- **Leccionario.** Its readings and psalms are not reproduced. Readings are
  cited by *Leccionario* number and biblical locus, with a link to the USCCB's
  Spanish page for the day, <https://bible.usccb.org/es/bible/lecturas/120626.cfm>.
  The psalm and its response are cited by locus, and the USCCB page's psalm
  text is never presented as what every parish hears (`psalm_caution`).
- **Title.** «II Domingo de Adviento» is used as a name under
  `[celebration_titles]`; the list is not reproduced.
- **No text for vocal prayer** is composed or translated.

## Torres Amat verse texts available

The Scripture study text is the Torres Amat Bible in the 1883–84 Barcelona
printing (`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`,
Emendatio's CC0 transcription), public domain, labelled wherever it appears as
a public-domain study text and **not the text proclaimed at Mass**, with the
*Leccionario* named as the controlling Spanish. The tracked verse files were
read on 12 December 2026 and each matched its registered SHA-256; every verse
below is also covered by the edition's scan-collation table
(`…scan-collation-6fcf70b4`), whose rows record agreement with the printed page
and flattened italics. No appointed verse is missing.

| Passage | Tracked file (SHA-256 prefix) | Available | Matters the documents must handle |
| --- | --- | --- | --- |
| Is 40, 1-5. 9-11 (and 6–8, 12 as context) | `verse-text-27-isaias` (`9713dff8`) | all | The translation follows the Clementine: v. 1 addresses the people in the vocative («Consuélate, oh pueblo mio»), where the *Ordo* and *Nova Vulgata* make the people the object (*populum meum*); v. 9 addresses a herald who brings good news *to* Sion, where the *Nova Vulgata* has *tu, quae evangelizas Sion*. The printing's italic additions are flattened in the transcription, so glosses read as Isaiah's words: v. 5 adds that the Lord God has spoken «por los profetas»; v. 10 adds «para los que le sigan» to the reward and «de la Redencion del mundo» to *opus illius coram illo*. A quotation must check the scan for italics and must not present a gloss as the prophet's word |
| Sal 84 (85), 8 and 9ab-10. 11-12. 13-14 | `verse-text-21-salmos` (`cf02dd5e`) | all | Vulgate numbering with the title as v. 1, so verse numbers coincide with the *Ordo*. V. 9 has four members, with a printed dash before the last two; only the first two are sung. V. 8 renders *salutare* as «salud», whose modern sense needs a gloss. Not the Mexican psalter |
| 2 Pe 3, 8-14 (7, 15 as context) | `verse-text-68-2-pedro` (`360c9eb2`) | all | *Vosotros* forms throughout («debeis», «esperais»); they may stand only inside the quoted witness. V. 9 carries an added gloss («el venir como Juez») |
| Lc 3, 4. 6 (3–5 as context) | `verse-text-49-lucas` (`4892c304`) | all | V. 6 renders *salutare Dei* as «al Salvador enviado de Dios», an interpretive gloss; v. 4 glosses «palabras ó vaticinios». The acclamation joins vv. 4 and 6 without v. 5 |
| Mc 1, 1-8 (9 as context) | `verse-text-48-marcos` (`2985cc80`) | all | V. 2 reads «en el Profeta Isaías», with the Vulgate; v. 2 doubles «mi Ángel ó enviado»; v. 7 has «postrarme para desatar» after *procumbens* |
| Antiphon sources: Is 30, 19. 29. 30; Bar 5, 5; 4, 36 | `verse-text-27-isaias`, `verse-text-30-baruc` (`e5db5f75`) | all | Both antiphons are adaptations (owner, finding 4). A Torres Amat verse may stand beside each as its identified scriptural source, labelled as such with its departures stated, never as the antiphon's text |
| Mal 3, 1 (for Mc 1, 2) | `verse-text-44-malaquias` (`a09acbe5`) | all | Context for the Gospel's composite citation |

The honest gap is not missing text but the Vulgate base and the flattened
glosses: the Torres Amat is a translation of the Clementine, so where the
*Ordo*'s Latin or the Hebrew reads differently (Is 40:1, 40:9; Mk 1:2), the
study says so at that verse rather than letting the study text stand for the
proclaimed sense.

## Lawful study-text routes

- **Scripture: the three readings, the psalm, the acclamation verse and the
  antiphons' scriptural sources.** The Torres Amat as above, with the standing
  notice where Scripture first appears and in the scope appendix. The partial
  psalm verse (v. 9ab) must be shown as partial; the omitted Isaiah 40:6–8 is
  marked as an omission; the psalm's title, v. 1, is not part of a strophe.
- **Adapted texts.** Both antiphons, the acclamation verse (Luke's form of
  Isaiah, abridged) and the second and third tituli are adaptations or recast
  extracts. Spanish must never be composed to stand for any of them.
- **Latin comparison text.** The Clementine Vulgate
  (`edition.catholic-church.vulgata-clementina.ebible-latvuc`), public domain,
  for verse boundaries and for comparing the antiphons, the response and the
  acclamation verse; the *Nova Vulgata* (registered vatican.va states; Isaiah's
  page re-fetched on 12 December 2026 matched the registered SHA-256
  `9c9c78c4…`), restricted, for short comparisons only.
- **Orations, Preface and blessing.** Latin incipit and an original Spanish
  description of what each asks or proclaims, cited to the owner.
- **Quotations of other authors.** Under the profile and the editorial
  standard: a published Spanish translation first, else the study's own
  labelled rendering from the original-language witness, recorded in
  `research/renderings.toml`. Nothing is rendered from an English translation.

## Sources read for this resolution

**First resolution, 12 December 2026.** The existing source library was read before anything was fetched: the artifact
records of both national calendars, the 2002 Missal, the 2008 *Notitiae*
variation list, the 1981 *Ordo* and its registered passages, the registered
General Instruction states, the Torres Amat edition (work, edition, book index,
verse files, verse aliases, scan collation and scan corrections), the
*De benedictionibus* transcription records, the Spanish rights record, the
Spanish termbase, the edition registry, the stable registry, the Makefile edges
and the finding-aid index `src/sources/calendars/postconciliar/propers.yaml`
(entry `advent-2`, a lead only, read for its antiphon notes). Registered
artifacts whose bytes the repository identifies but does not hold were fetched
again, whole, from their recorded locations into ignored scratch space and
matched to their registered hashes before reading: both national calendars,
the 2002 Missal, the 1981 *Ordo*, the *Notitiae* issue, the three General
Instruction captures and the *Nova Vulgata* Isaiah page. The USCCB Spanish
readings page refused a direct request and was not read. The *Book of Blessings*
order was read in the Catholic Culture transcription at
<https://www.catholicculture.org/culture/liturgicalyear/prayers/view.cfm?id=729>,
fetched directly on 12 December 2026 (HTTP 200, 58,239 bytes, SHA-256
`697ad9d4aa9907e6f96cd1b55dce575dd9d36c62c3ce9fc79f9570ad8a250607`); that state
matches no registered state of the page, and only nos. 1509 and 1513 were
relied on. Nothing fetched is retained in the repository.

**Re-resolution, 13 December 2026.** The existing records were read first:
this leaf's context, manifest and composition audit, the es-US owner, the
edition registry, the Makefile edges, the research handoff (whose generated
block the driver had checked current), the counterpart's `research/context.md`
after checking its SHA-256 against the handoff (`e9ef4e05…`, unchanged), the
artifact and passage records named above, the Spanish rights record, the
termbase and the production plan's authorization. The prior run's results and
the leaf's `evaluations/blocking-findings-v1.toml` were read as carry-forward
evidence, not as acceptance. Then fetched whole from their recorded locations
and matched to their registered hashes before reading: both national calendars
(`4bd9add0…`, `d7997b57…`), the 1981 *Ordo* scan (`ed4bc14e…`), the 2002
Missal (`0b458944…`) and the chapter VIII General Instruction capture
(`dbdf98d9…`). The chapter II and VII captures, the *Notitiae* issue, the *Nova
Vulgata* pages, the *Book of Blessings* transcription and the *Ordo*'s
artifact pp. 33 and 151–152 were not re-read at this stage; their rows above
rest on the first resolution and on the prior run's research and review, and
are open to this run's research. The USCCB Spanish readings page was not
approached. Nothing fetched is retained in the repository.

## Remaining verification for research

The prior run's research and source registration already acted on most of the
items below, and its records stand in the leaf (`research/scope.md`,
`research/renderings.toml`, `research/source-bindings.toml`,
`research/source-dispositions.toml`, the chronology records, `propers/verified.md`,
`instance/manifest.md` and `research/review-dependencies.toml`). They are
carry-forward evidence for this run, never inherited verification: this run's
research re-checks each at its source before relying on it.

- **The Spanish readings page: closed by decision.** On 13 December 2026 the
  production's coordinator decided that
  <https://bible.usccb.org/es/bible/lecturas/120626.cfm> stays unread and that
  no workaround is to be tried. Its Spanish citations, its psalm locator,
  response and sung verses (Mexico's psalter) and its acclamation verse
  therefore stay unverified against the Spanish page, and the records and
  documents say so. Readings are cited by *Leccionario* no. 5 and the *Ordo*'s
  Latin boundaries verified on the 1981 scan (Is 40, 1-5. 9-11; Sal 84 (85),
  9ab-10. 11-12. 13-14, R. 8; 2 Pe 3, 8-14; Lc 3, 4. 6; Mc 1, 1-8). The page's
  heading «Segundo Domingo de Adviento» is quoted, if at all, only as the
  rights record reports it.
- **Registrations and bindings.** The pages read here (Missal physical pp.
  64–65, 67, 70–71, 81, 84–96, 311, 370–371, 379; *Ordo* artifact pp. 33, 40,
  48, 60, 151–152; 2026 calendar printed p. 45; 2027 calendar printed pp. 5,
  11, 51–54, PDF pp. 7, 13, 53–56), the three General Instruction states, the
  *Notitiae* list, the *Nova Vulgata* pages, the Torres Amat verse files and
  scan collation, the title passage and the *Book of Blessings* transcription
  state `697ad9d4…` were registered and bound by the prior run's source
  registration (the last as binding 74). Source registration in this run
  confirms that every source this run actually reads is bound with the loci
  read, and binds anything new.
- **Isaiah 40, Psalm 84 (85):9, 2 Peter 3 and Mark 1:2–3.** The *Nova
  Vulgata*, Clementine and Hebrew comparisons at Is 40:1–10, the division of
  Ps 84:9 in the Latin editions, the readings of 2 Pt 3:10 and 3:12, the
  composite citation at Mk 1:2–3 with *in Isaia propheta*, and the Torres Amat
  italic additions are recorded in `propers/verified.md` findings 1–6 and the
  `ta-*` notes of `research/renderings.toml`. Re-check what the documents
  quote. The prior review's advisory on Is 40:10 (the verse file omits
  «que», which the scan prints in roman type; RES-008) is still open in the
  edition's scan collation and in the `ta-is-40-9-11` note. The Mexican
  psalter's division of v. 9 cannot be read (see above).
- **The owner's open questions.** Through the owner: the antiphons' older
  Latin sources, the early witnesses of the orations, the antecedents of the
  Preface and blessing; the Spanish altar-book collation stays impossible while
  the *Misal* is not held (owner finding 5).
- **The Spanish General Instruction.** If a state of the USCCB's Spanish text
  can be registered, check nos. 48, 61, 62, 87, 355, 365, 372 and 374 against
  the English United States states read here. No route to it is open now.
- **Chronology.** `research/chronology-inputs.toml` gives the twelve keys
  above, in order, with the owner as `shared_owner`; the record, annotations
  and table were generated under `orientation-v4`. The record pins, by hash,
  the stable registry, this edition-locale's `README.md` and
  `formula-dispositions.md`, `instance/manifest.md`, `propers/verified.md`,
  the chronology inputs and the owner's `propers/verified.md`; all seven
  matched on 13 December 2026. Any change to one of them requires
  regenerating the record and annotations with `tools/tpt proper-chronology`
  before research review. The psalm is the *Ordo*'s Psalm 84, Hebrew 85, with
  v. 9 partial; the Entrance antiphon is an adaptation of Isaiah 30:19, 30
  (with 30:29 recorded by the owner); the Communion antiphon is Baruch 5:5 and
  4:36, in that order; the acclamation is Luke 3:4, 6. The orations, Preface
  and blessing are not Scripture. No biblical date is asserted in this record.
- **Instance and leaf audit.** `instance/manifest.md` and `propers/verified.md`
  agree with this record's keys, order, branch IDs, title and witnesses, and
  `propers/verified.md` records the coordinator's decision on the Spanish page.
  They were left unchanged at the re-resolution so that the chronology record
  stays current.
- **Dependencies.** `research/review-dependencies.toml` declares the external
  owners relied on: the Second Sunday of Advent owner under this edition-locale
  and this edition-locale's registry directory; the Spanish rights record and
  termbase; the Latin rights record; and, as computation inputs only,
  `src/sources/calendars/postconciliar/propers.yaml` and `rubrics.yaml`, with
  the research's further finding aids and chronology corpus.
