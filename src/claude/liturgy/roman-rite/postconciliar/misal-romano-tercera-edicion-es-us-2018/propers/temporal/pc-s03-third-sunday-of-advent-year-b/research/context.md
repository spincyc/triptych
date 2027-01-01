# Celebration context and complete appointed inventory

First resolved on 14 December 2026 for the `proper-study` v22 production of
this new Claude postconciliar leaf in Spanish (es-US), run `0a1b8e5de712ce75`,
seeded at commit `8e42df8111a046e37966817e6a300186137ad4bb`. That run stopped
before acceptance. This record was verified again, and corrected where the
evidence or the repository had moved, on 23 December 2026 by the context
resolution of the `proper-study` v23 run `df1e59e41a15df72`, seeded at commit
`bcec332000c78ce713125e28f3ed4ecb6e65a300`; *Re-verification of 23 December
2026* below says what was read again and what changed. That second
run also stopped before acceptance. The record was tested a third time, and
corrected, on 31 December 2026 by the context resolution of the `proper-study`
v26 run `fee263a21c9e312f`, seeded at commit
`a64d1f7167a65210443d0614fe7df59de4cda875`, model Claude Opus 5.6;
*Re-verification of 31 December 2026* says what was tested and what changed.
Nothing here rests on the acceptance of an earlier run. It is a research record
and is written in English.

The research handoff `workflows/handoffs/spanish-advent-2026-12-14/pc-s03.md`
was read as preliminary leads. Of the English counterpart's records that the
handoff pins by digest, the hashes of `research/context.md`,
`instance/manifest.md`, `propers/verified.md` and
`research/review-dependencies.toml` were checked against the handoff and all
four matched; only `research/context.md` (`dbe2bc80…`) was read. On 23 December
2026 all nine digests the handoff pins were checked again and all nine matched,
as they did on 31 December; the counterpart's `research/context.md` was read
again only at the loci *Leads that do not carry over* cites. Every locus that
record pointed to and that this record uses was read again at its source on 14
December 2026, and nothing here rests on the counterpart's reading. Where this
record departs from that lead, it says so (see *Leads that do not carry over*).
The counterpart's study, concise study, homily, evaluations, production and web
records, its other leaf files, the English edition-locale's shared owner for
this Sunday, every other provider's leaf, the other Spanish leaf of this wave
and every 1962 record were not opened at the first two resolutions. On 31
December 2026 the counterpart's context record, its target audit, its
edition-locale's owner for this Sunday and its registry rows were read as
leads; the rest of that list stayed closed. The form of this record follows the
Claude Spanish record for the Second Sunday of Advent in this edition-locale,
read for form only. Nothing in this record comes from the 1962 calendar, Missal
or propers, including those for the same civil Sunday.

This record settles what is studied. It contains no study prose, no Spanish of
the *Misal* or the *Leccionario*, and no review verdict; research collates the
sources and may correct it from evidence.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s03-third-sunday-of-advent-year-b`; calendar family `postconciliar`, path family `temporal`; language es-US, as `release/site-languages.toml` derives it from the edition-locale |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S03`, Third Sunday of Advent, stem `pc-s03-third-sunday-of-advent`; registered keys `PC-S03-A`, `PC-S03-B`, `PC-S03-C` for Lectionary nos. 7, 8, 9. Slugs stay in English |
| Formula key and slug | `PC-S03-B`; the full slug is the stem plus `-year-b`. No form, branch or occurrence suffix is admitted. Every reading of no. 8 has one form only, so the target carries no reading branch |
| Registry checks | The Ordinary Time owner arithmetic does not apply to a `PC-S` parent outside Ordinary Time II–XXXIII. The owner rule for such a parent is `temporal/shared/formularies/<required-slug-stem>/`, here `pc-s03-third-sunday-of-advent`. No. 8 for Year B agrees with both national calendars, the *Ordo lectionum Missae* and the USCCB Spanish readings page below |
| Edition disposition | Written at the first resolution (14 December 2026), re-verified on 23 December 2026, and entered in the registry of the current base, with one correction, on 31 December 2026: [formula dispositions](../../../registry/formula-dispositions.md), row `PC-S03-B` (adopted as the stable registry lists it, with no cycle expansion), and the dated result in [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S03-B`. The registry [README](../../../registry/README.md) records the addition and the owner's opening. `scripts/_proper_study.py::postconciliar_shared_owner` resolves the row to the owner below (run on 14 December 2026 and again on 23 December 2026; it still resolves the `PC-S01-B` and `PC-S02-B` rows to their own owners). On 23 December 2026 `scripts/_proper_chronology_inputs.py::registered_target` also resolved this identity to `PC-S03-B` with the owner path `temporal/shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md`. Both resolvers gave the same results on 31 December 2026 from the rows as they now stand |
| Canonical Missal owner | [Third Sunday of Advent](../../shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md), at the registry-fixed path under this edition-locale, opened at the first resolution (14 December 2026), re-verified on 23 and 31 December 2026, and shared with the Year A and Year C targets. It alone carries the formulary's witnesses, locators, element boundaries, variation check and rights disposition; this record cites its result and restates none of its evidence. Nothing is imported from the English edition-locale |
| Build edge | No Makefile change is needed. At the current base the Makefile discovers every postconciliar edition tree: `REGISTER_POSTCONCILIAR_EDITION` makes the edition-locale's `registry/*.md` (and its `shared/exposition-format.tex`, where one exists) a prerequisite of every PDF under it, and `REGISTER_FORMULARY` makes the owner that `registered_target` resolves a prerequisite of the leaf's study, `-synthesis` and `-homily` PDFs. (The rule names the 14 December resolution recorded, `REGISTER_ES_US_FORMULARY` and `$(POSTCONCILIAR_ES_US_REGISTRY)`, no longer exist.) On 23 December 2026 `make -n -p PROVIDER=claude` listed `main.tex`, the three registry records and the deferred `formulary_inputs` call among the prerequisites of this identity's study PDF, and that call, expanded in the same Makefile, gave this edition-locale's owner record. The `-synthesis` and `-homily` PDFs enter the build list, and take the same edges, when their generated entrypoints exist |
| Missal | *Misal Romano, tercera edición*, for the dioceses of the United States of America, Spanish: confirmed 1 July 2016 (Prot. n. 170/14), usable from Pentecost 2018, required from the First Sunday of Advent, 2 December 2018; © 2014 USCCB–CEM, United States proper texts © 2017 USCCB (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml` `[the_misal_romano]`). **Not held, and this formulary not read.** Two publisher previews have been registered since the first resolution (16 December 2026): `artifact.catholic-church.missale-romanum.2018-spanish-us-catholic-book-publishing.publisher-sample-pdf-778fcaf4` and `artifact.catholic-church.missale-romanum.2018-spanish-us-liturgical-press.publisher-sample-pdf-2579deae`. The first was fetched again on 23 December 2026 and matched its registered hash; its 17 pages hold no leaf of this formulary, and its general index (printed p. 5*, PDF p. 2) places «Domingo y semana III» of Advent at p. 17 of that printing, a publisher-specific locator only. By its record the second holds only pp. 663–665 of the Roman Canon. Neither collates any Spanish of this Mass (owner, finding 6). Latin base *Missale Romanum*, editio typica tertia (2002), *reimpressio emendata* (2008), read for the formulary through the owner |
| Leccionario | The Mexican *Leccionarios* I–III of the Comisión Episcopal de Pastoral Litúrgica of the Conferencia Episcopal Mexicana (© 1987, fifth edition September 2004), as the USCCB publishes their readings in Spanish at <https://bible.usccb.org/es>, by the maintainer's choice of 12 December 2026 (registry README; rights record `[the_leccionario]`). No United States Spanish *Leccionario* is in use; the 2009 book is not used. The printed Mexican volumes were not inspected, so whether they print no. 8 at this Sunday is unverified; the number is the *Ordo*'s, the national calendars' and the USCCB page's |
| Other controlling books | *Ordo lectionum Missae*, editio typica altera (1981), no. 8, with no. 7 for the acclamation verse, and its *Praenotanda*; the *Normae universales de anno liturgico et de calendario*, the *Calendarium Romanum generale* and the *Institutio generalis*, read in the Latin printed in the 2002 Missal; the United States General Instruction in Spanish, read in its registered archival states on 23 December 2026 and not again since (see *General Instruction states*); the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and 2027, with the 2027 calendar's Spanish appendix |
| Territory | Dioceses of the United States of America, celebrations in Spanish, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, so none is applied, computed or excluded for an unnamed church |
| Language of the celebration | The Spanish of the *Misal Romano* and of the Mexican *Leccionario* governs the celebration. This production prints none of it (see *Rights state*) |
| Publication mode | Full three-document study under the Spanish rights position, authorized for provider `claude` on 14 December 2026 by `guidance/liturgy/propers-production-plan.md` (“Authorized 2026-12-14: provider `claude`, identity `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s03-third-sunday-of-advent-year-b`”). That decision left publication to `main` aside; the plan now records that on 23 December 2026 the maintainer asked for the wave to be completed and pushed to `main`. Checked again on 31 December 2026: the line stands, and the plan's withdrawn targets do not include this identity. No reference-only scope is authorized for this target, so this leaf is not reference-only. Protected *Misal* and *Leccionario* Spanish is treated by description, Latin incipit and locus only |
| Requested study cycle | Year B, stated by the identity's `-year-b` suffix; requested date `2026-12-13` |
| Cycle appointed on the date | Year B: 13 December 2026 falls in the liturgical year that began on 29 November 2026 and ends in 2027; `2027 mod 3 = 2` is Year B under the *Ordo*'s rule (*Praenotanda*, note 102, artifact p. 32). The requested and the appointed cycle coincide; no substitution is made or needed. The weekday cycle (I in the liturgical year 2027) governs no Sunday, and the Advent weekdays have an annual course |
| Homily audience | «asamblea parroquial hispana de adultos en los Estados Unidos», addressed as *ustedes*. The homily is authored preaching and adds no text to this inventory |

## The Sunday's Spanish title

**«III Domingo de Adviento».** The USCCB calendar for the liturgical year 2027
(edition
`edition.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027`,
the year that opens on 29 November 2026) carries a Spanish appendix that opens
on printed p. 51 (PDF p. 53) and says, in English and in Spanish, that it gives
the titles of the liturgical days as the United States edition of the *Misal
Romano, Tercera Edición* (2018) gives them. Its list headed *Títulos
litúrgicos*, under *Propio del tiempo*, begins on printed p. 54 (PDF p. 56);
the first entry of its group *Tiempo de Adviento y Tiempo de Navidad* is
printed «[I, II, III, IV] Domingo de Adviento». This Sunday's title in that
list is therefore «III Domingo de Adviento». Read on 14 December 2026, and
again on 23 December 2026, in the text layer of the hash-matched copy described
under *Dated official witnesses*.

The list's Advent entry is already registered, twice, as passages of the 2027
edition:
`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-adviento-y-navidad`
and `…2027.titulos-liturgicos-tiempo-de-adviento`. Both state the bracketed
entry on artifact p. 56, which is what this title rests on, and this leaf
reuses the first; no new passage is registered. (Each passage's context also
names the one Sunday its first consumer needed, the Second and the First
respectively.)

The rights position is `[celebration_titles]` in
`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`: the single
title may be used as the name of the celebration this leaf treats, cited to the
list by date and page; the list itself is not reproduced.

The USCCB's Spanish readings page for the date heads the day differently:
«Tercer Domingo de Adviento» (read on 14 and 23 December 2026; see below). That
heading is quoted only as the page prints it and only where the page is the
thing cited; the leaf's name for the day is the list's form. The Latin
*Institutio generalis* (no. 346 f, read in the 2002 Missal, physical p. 52)
names this Sunday *Gaudete (III Adventus)* when it allows rose vestments; that
traditional name is not the Spanish title of the day.

## Occurrence on 13 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-13 --json` (run on 14 December 2026, and again on
23 December 2026 with the same result) returns two candidates: `advent-3`,
Third Sunday of Advent (temporal, First Sunday of Advent + 14), and
`saint-lucy-virgin-martyr`, a memorial pinned to 13 December; season Advent,
Sunday cycle B, weekday cycle I, liturgical year 2027, nothing unresolved.
Under Universal Norms 40 (physical p. 67 of the 2002 Missal) Advent begins with
Evening Prayer I of the Sunday that falls on or nearest 30 November; in 2026
that Sunday is 29 November, so 13 December is the Third Sunday. (The same
command gave the same two candidates on 31 December 2026.) The precedence
finding aid `tools/tpt calendar-rubrics day` could not run on any of the three
dates: it needs the rubrics file of the workspace browser-data cache
(`structure/rubrics/postconciliar.json` under the cache root), which was absent
each time. It is not a witness, and precedence below rests on the governing
loci read directly.

**Precedence.** Read on 14 December 2026, and again on 23 December 2026, in the
Latin *Normae universales* printed in the 2002 Missal (see the owner for the
artifact and its hash): no. 3 (physical p. 64), under which the celebration of
a Sunday begins on the evening of the preceding day; no. 5 (pp. 64–65), under
which the Sundays of Advent, Lent and Easter take precedence over every feast
of the Lord and every solemnity, and a solemnity falling on one of them goes to
the following Monday, except on Palm Sunday or Easter Sunday; no. 59 with its
table (pp. 70–71), where *Dominicae Adventus, Quadragesimae et Paschae* stand
at place 2 and the obligatory memorials of the General Calendar at place 10;
no. 60 (p. 71), under which, when several celebrations fall on one day, the one
higher in the table is kept, and *reliquae celebrationes eo anno omittuntur*;
and no. 61 (p. 71), under which, when Evening Prayer of the current day and
Evening Prayer I of the next fall together, the celebration higher in the table
prevails. The *Calendarium Romanum generale* printed in the same artifact (p.
81) inscribes *S. Luciae, virginis et martyris, Memoria* on 13 December. That
print of 2002 has nothing on 12 December; the list of variations of the 2008
*reimpressio emendata* adds *B. Mariae Virginis de Guadalupe* there, and *S.
Ioannis Didaci Cuauhtlatoatzin* on 9 December (*Notitiae* 2008, printed p. 369,
artifact p. 51, for the Missal's printed p. 116), and changes nothing on 13
December. The memorial of Saint Lucy is therefore omitted in 2026; no Collect,
commemoration or reading of it enters this Mass. The Latin *Institutio
generalis* no. 355 (physical p. 54) concerns optional memorials on weekdays and
brings nothing into a Sunday.

**Dated official witnesses.**

| Witness | Identity and check | What it states |
| --- | --- | --- |
| USCCB, *Liturgical Calendar for the Dioceses of the United States of America* 2027 | Registered artifact `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`. A fresh copy fetched from the recorded publisher URL on 14 December 2026 matched the registered SHA-256 `d7997b57de96fdbf6433af917a65597b108c720c930f3c39356bf0f5058074ce` and 662,348 bytes before any page was read; another fresh copy fetched on 23 December 2026 matched again, and the pages below were read again in it. Restricted; not retained | Printed p. 5 (PDF p. 7): the principal celebrations of the liturgical year 2027, which begins with the First Sunday of Advent on 29 November 2026; Sunday cycle Year B from 29 November 2026 to 21 November 2027. Printed p. 12 (PDF p. 14), read in the text layer: 13 December, Sunday, Third Sunday of Advent, violet or rose; Is 61:1-2a, 10-11 / 1 Thes 5:16-24 / Jn 1:6-8, 19-28; Lectionary (8); Psalter Week III. No other celebration and no bracketed optional memorial stands on the date (the registered passage `…2027.december-13-third-sunday-of-advent` states the same entry). The same page gives Saturday 12 December as «USA: Our Lady of Guadalupe», Feast, white, and Monday 14 December as the Memorial of Saint John of the Cross. Spanish appendix: miscellaneous note 1 (printed p. 51, PDF p. 53) says that the calendar's English Scripture citations follow the New American Bible and may differ slightly from the *Ordo lectionum Missae* (1981) through versification; note 6 (printed p. 52, PDF p. 54) says that the liturgical year 2027 begins on 29 November 2026; the proper calendar of the United States in Spanish (printed p. 53, PDF p. 55) lists 12 December, *Bienaventurada Virgen María de Guadalupe*, Fiesta, and nothing on 13 December; the *Títulos litúrgicos* list (printed p. 54, PDF p. 56) as above |
| USCCB, *Liturgical Calendar for the Dioceses of the United States of America* 2026 | Registered artifact `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2026.usccb-pdf-4bd9add0`. A fresh copy fetched from the recorded publisher URL on 14 December 2026 matched the registered SHA-256 `4bd9add07512396a2323aa977bc4816a5fad6348262e12740bcee97c77372d02` and 839,777 bytes; another fresh copy fetched on 23 December 2026 matched again, and the page below was read again in it. Restricted; not retained | Printed p. 46 (PDF p. 48), under the *Year B – Weekdays I* section that begins on printed p. 45: the same entry for 13 December as the 2027 calendar, with the same citations, Lectionary number, Psalter week and colours, and no other celebration on the date; Saturday 12 December, Our Lady of Guadalupe, Feast (the registered passage `…2026.december-13-third-sunday-of-advent` states the Sunday entry) |
| USCCB, Spanish readings page for 13 December 2026, <https://bible.usccb.org/es/bible/lecturas/121326.cfm> | A direct request on 14 December 2026 (an ordinary client, no special headers) was answered HTTP 200 with 55,116 bytes, SHA-256 `f4edbb1e4fad5d7c1b20eb58288ccee85f3ab14c0db748e0e510a25f07160e1a`, hashed before reading. The library registers this URL as `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2026-12-13.lectionary-8`; the record, committed since the first resolution, pins the 14 December state (`f4edbb1e…`, 55,116 bytes) and notes that the page's markup is regenerated per response, so that a later request confirms the state by its text and not by its hash. A direct request on 23 December 2026 (14:14 UTC, an ordinary client, no special headers) was answered HTTP 200 with 55,116 bytes, SHA-256 `a6a50c1ad969e31d404858252b6013c069d12d9d9a785bc456f9faff352285fd`. Its visible text, extracted the same way as from a hash-matched copy of the `f4edbb1e…` state carried forward from the earlier run, is identical to that state's, character for character; the markup differs only in regenerated style and script file names, cache-busting query strings and the order of two metadata entries. Everything described from the page below was read again in the 23 December state. **On 31 December 2026 one direct request was refused (HTTP 403, a 15,748-byte connection check)**; it was not repeated and no copy was sought elsewhere, so what this record says of the page rests on the readings of 14 and 23 December. Restricted; no wording is retained here | The page's heading «Tercer Domingo de Adviento» and «Lectionary: 8»; its section headings «Primera lectura», «Salmo Responsorial», «Segunda lectura», «Aclamación antes del Evangelio», «Evangelio»; its citations, printed with the book names in full: *Isaίas 61, 1-2. 10-11*; *Lucas 1, 46-48. 49-50. 53-54* with the response marked *(Is 61, 10b)*; *1 Tesalonicenses 5, 16-24*; *Isaίas 61, 1* before the Gospel, with the Alleluia; *Juan 1, 6-8. 19-28*. (In both Isaiah citations the page's third vowel is the Greek letter ί, U+03AF, not the Latin í; a citation copied from the page must be corrected to «Isaías».) One form of each reading, with no shorter form and no alternative. The page's notice that the readings are taken from the CEM's *Leccionarios* I–III, © 1987, fifth edition September 2004, used with permission, and that the responsorial psalms printed there are Mexico's and a parish may use a different text. What the page's readings, response and verse contain is described under *Appointed inventory* and *What the Spanish page shows*, never quoted |

Computation, precedence, both calendars and the Spanish page agree on the
celebration, the cycle, the Lectionary number and every reading's chapter. On
the verses they differ only at Isaiah 61:2, where the page cites «1-2» and
the *Ordo* and the calendars «1-2a», and the page's text stops at the year of
the Lord's favour; see *What the Spanish page shows*. This edition-locale
follows the reading as the USCCB publishes it in Spanish, so the difference is
stated and nothing fails closed.

**The days around it.** Saturday 12 December 2026 is the Feast of Our Lady of
Guadalupe in the United States proper calendar (both calendars; the 2027
calendar's Spanish proper calendar). Because the Sunday begins on the evening
before (Universal Norms 3) and stands at place 2, above any feast (no. 59), its
Evening Prayer I prevails (no. 61), and an anticipated Mass on Saturday evening,
12 December, uses this Sunday's formulary and readings; it is not a Vigil form
and has no key. Whether a parish keeps an evening celebration of the Feast on
12 December apart from the anticipated Sunday Mass is a local question this
record does not resolve. The Third Week's weekday Masses run from Monday 14
(Memorial of Saint John of the Cross) to Wednesday 16 December; from Thursday
17 December the Missal and the *Ordo* assign texts by date (*Praenotanda*
no. 94; the Missal's rubric after this formulary, physical p. 93). The Missal
repeats this Sunday's Prayer over the Offerings and Prayer after Communion on
the Wednesday and Saturday of the first two weeks and the Wednesday of the
third (owner, finding 3).

## Appointed inventory

Twelve ritual places carry twelve text-bearing elements: eleven required and
one optional. Spanish names of the Mass parts are those of
`src/sources/inventories/liturgical-terms-es-us-v1.toml` (see *Spanish names
used*). Missal elements are cited to the owner, whose record holds their
locators, incipits and findings. Lectionary boundaries were read in the two
national calendars, in the USCCB Spanish page and in the *Ordo lectionum
Missae*, editio typica altera (1981), no. 8, *Dominica tertia Adventus*, Year
B, read on 14 December 2026, and again on 23 December 2026, in the page image
(110 dpi) of printed p. 7, artifact p. 61, of the registered scan
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(a fresh copy from the recorded Internet Archive location, SHA-256
`ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d`, 21,487,058
bytes, matched before reading). The same page carries Year A (no. 7), whose
Alleluia verse no. 8 takes by reference (*Ut supra, n. 7*), and Year C (no. 9).

Citations are in the Spanish liturgical style the profile names (chapter and
verse with a comma, verses joined by a period, groups by a semicolon). The
*Ordo* gives chapter and verse after the *Nova Vulgata* (*Praenotanda* no. 119
and its note 123, printed p. XLVIII, artifact p. 48); its psalms are numbered
after the 1969 *Nova Vulgata* psalter, which keeps the Vulgate numbering. This
Sunday's responsorial text is not a psalm but a Gospel canticle, so no psalm
numbering arises for it; the *Ordo* still heads it *Ps. resp.* The only psalms
in this record are the common Advent psalms of the branch table, cited as the
*Ordo* numbers them with the Hebrew number in parentheses.

| Order | Key | Element (Spanish name) and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | Antífona de entrada *Gaudete in Domino semper*; Flp 4, 4-5; owner | Introductory Rites, at the entrance. Printed without *Cf.*, though it omits the first clause of v. 5 and adds *enim* (owner, finding 4) | required |
| 2 | `collect` | Oración colecta *Deus, qui conspicis populum tuum*; owner | Concludes the Introductory Rites. No Gloria precedes it on this Sunday. Long conclusion | required |
| 3 | `first-reading` | Primera lectura: Is 61, 1-2a. 10-11; *Leccionario* no. 8 (the USCCB page cites *61, 1-2. 10-11*) | Liturgy of the Word. One form only, in two segments. Opens with the speaker on whom the Spirit of the Lord rests, anointed and sent with good news to the lowly, to heal the broken-hearted and to proclaim release to captives and prisoners (v. 1), and to proclaim the year of the Lord's favour (v. 2a); omits vv. 2b–9; resumes with the speaker rejoicing in the Lord, clothed in garments of salvation and a robe of justice like a bridegroom and a bride (v. 10), and the Lord making justice and praise spring up like the earth's growth before all nations (v. 11). Ends with the chapter. The *Ordo* prints the titulus *Gaudens gaudebo in Domino* (v. 10) and the incipit *Spiritus Domini Dei super me*. The studied extent of v. 2 is the Spanish witness's, the year of favour; whether the *Ordo*'s «2a» also takes in the day of vengeance is not settled (see *What the Spanish page shows*) | required |
| 4 | `responsorial-psalm` | Salmo responsorial: Lc 1, 46-48. 49-50. 53-54; R. Is 61, 10b; *Leccionario* no. 8 | After the first reading. The Magnificat, a Gospel canticle sung where a psalm usually stands, in three strophes. Not sung: the narrative *Et ait Maria* (v. 46a), the scattering of the proud and the putting down of the mighty (vv. 51–52) and the promise to Abraham (v. 55). The *Ordo* prints the response *Exsultabit anima mea in Deo meo* from Is 61:10, the first reading's own verse, which agrees word for word with the tracked Clementine. The Spanish page's strophe division and the wording of its response are recorded below; the Mexican psalter's text is not reproduced (rights record `psalm_caution`) | required |
| 5 | `second-reading` | Segunda lectura: 1 Ts 5, 16-24; *Leccionario* no. 8 | One form only. Opens with the charge to rejoice always (v. 16) and runs through unceasing prayer and thanksgiving, not quenching the Spirit or despising prophecy, testing everything and holding fast to what is good, keeping from every form of evil (vv. 17–22), to the prayer that the God of peace sanctify them wholly, spirit, soul and body kept blameless at the coming of the Lord, and the faithfulness of him who calls (vv. 23–24). Not read: vv. 14–15 before and v. 25 after. The *Ordo* prints the titulus *Spiritus vester, et anima, et corpus in adventu Domini servetur* (v. 23, recast) and the incipit *Fratres: Semper gaudete* | required |
| 6 | `acclamation` | Aclamación antes del Evangelio: Is 61, 1 (citado en Lc 4, 18); *Leccionario* no. 8, by reference to no. 7 | Before the Gospel, with the Alleluia. The *Ordo* prints at no. 7 *Is 61, 1 (cit. in Lc 4, 18): Spiritus Domini super me: evangelizare pauperibus misit me*. Against the tracked Clementine the words are Luke's form of Isaiah (Lk 4:18 *evangelizare pauperibus misit me*), not Isaiah's own (*ad annuntiandum mansuetis misit me*), and leave out *propter quod unxit me*. The joining of the good news to the sending is the Clementine's punctuation of Luke 4:18; the *Nova Vulgata* punctuates *propter quod unxit me evangelizare pauperibus, misit me praedicare captivis*, joining the good news to the anointing. The Spanish page cites only *Isaías 61, 1* | required |
| 7 | `gospel` | Evangelio: Jn 1, 6-8. 19-28; *Leccionario* no. 8 | One form only, in two segments. The man sent from God, named John, who came as a witness to testify to the light, not himself the light (vv. 6–8); omits vv. 9–18, the rest of the Prologue; resumes with John's testimony when priests and Levites were sent from Jerusalem: he is not the Christ, not Elijah, not the prophet, but the voice crying in the desert, citing Isaiah; to the Pharisees' envoys, that he baptizes with water and that one stands among them whom they do not know, coming after him, whose sandal strap he is not worthy to untie; and the place, Bethany beyond the Jordan (vv. 19–28). Ends before v. 29. The *Ordo* prints the titulus *Medius vestrum stat, quem vos non scitis* (v. 26) and the incipit *Fuit homo missus a Deo* | required |
| 8 | `prayer-over-offerings` | Oración sobre las ofrendas *Devotionis nostrae tibi, Domine, quaesumus*; owner | Liturgy of the Eucharist, after the preparation of the gifts; short conclusion | required |
| 9 | `preface` | Prefacio: *Praefatio I de Adventu*, *De duobus adventibus Christi*; owner | Opens the Eucharistic Prayer. The formulary's rubric names *Praefatio I vel II de Adventu*; the Prefaces' own rubrics give Preface I to 16 December and Preface II from 17 December, so on 13 December 2026 Preface I is said (owner, finding 1; branch `preface-ii-of-advent`) | required |
| 10 | `communion-antiphon` | Antífona de la Comunión *Dicite: Pusillanimes, confortamini*; Cf. Is 35, 4; owner | At Communion. An adaptation: the address, the first person plural and the omitted vengeance clause are recorded by the owner (finding 4). One antiphon only | required |
| 11 | `prayer-after-communion` | Oración después de la Comunión *Tuam, Domine, clementiam imploramus*; owner | Concludes the Communion Rite; short conclusion | required |
| 12 | `solemn-blessing` | Bendición solemne *In Adventu*, *Omnipotens et misericors Deus, cuius Unigeniti adventum*; owner | Concluding Rites, in place of the simple blessing. Three invocations, each answered *Amen*, then the Trinitarian blessing | optional |

These are the twelve element keys of the counterpart's architecture as the
handoff lists them, in the same order. The formulary prints no Offertory
antiphon, Sequence, proper Eucharistic Prayer insert, prayer over the people,
second Communion antiphon or second Collect. The *Ordo* prints no alternative
or shorter form of any reading, no second response and no second acclamation
verse for Year B, and the Spanish page shows none.

### What the Spanish page shows

Read on 14 December 2026 in the state described above, and read again on 23
December 2026 in that day's state, whose visible text is the same; every point
below held. The page refused a request on 31 December 2026, so its side of
these points was not read a third time; the *Ordo*, the *Nova Vulgata* and the
Clementine were. These are descriptions of what the page prints, for research
to weigh; none of its Spanish is reproduced here, and none may be reproduced in
the documents.

- **Isaiah 61:2.** The page cites *61, 1-2*, without the *Ordo*'s «a». Its text
  of v. 2 ends with the proclamation of the year of the Lord's favour and goes
  straight on to v. 10; it has nothing for the day of vengeance of our God, nor
  for the comforting of those who mourn. The *Nova Vulgata* (the *Ordo*'s
  Latin; registered state
  `artifact.catholic-church.nova-vulgata.vatican-official-web.liber-isaiae-9c9c78c4`,
  re-fetched on 14 December 2026 and matched to its hash, and read again on 23
  December 2026) prints v. 2 as *ut praedicarem annum placabilem Domino et diem
  ultionis Deo nostro; ut consolarer omnes lugentes*, with the semicolon after
  *Deo nostro*. **The studied extent is the Spanish witness's: v. 2 through the
  year of the Lord's favour.** This edition-locale follows the Mexican
  *Leccionario* as the USCCB publishes it (registry README; the
  `PC-S05-ABC-NIGHT` row settles a like difference in the same way). The record
  still cites the reading as the *Ordo* does, *Is 61, 1-2a. 10-11*, and the
  documents must not say that the reading proclaimed in Spanish speaks of the
  day of vengeance. What the *Ordo* itself means by «2a» is **not settled**,
  and the documents must not say that it agrees with the Spanish. The *Ordo*
  prints no text of the reading. The earlier runs inferred that «2a» is the
  first line of the verse in the *Nova Vulgata*. The *Ordo*'s own lettering in
  Isaiah tells against counting by lines: at no. 2 *Is 63, 16b* begins, by its
  printed incipit *Tu, Domine, pater noster*, at the fourth line of that verse,
  the opening of its second half (artifact p. 59). Lettered by halves, «2a»
  would run to the semicolon and take in the day of vengeance. That is an
  inference too, and the likelier one.
- **Isaiah 61:1.** The page's Spanish sends the speaker to the poor, as Luke
  4:18 has it; the Clementine and the *Nova Vulgata* read *mansuetis* (the
  meek, the lowly), and the Torres Amat follows them (see below).
- **The response.** The page marks its response *(Is 61, 10b)*, as the *Ordo*
  does. Its wording, however, speaks of the spirit rejoicing in God the
  saviour. That is the sense of Luke 1:47 (*exsultavit spiritus meus in Deo
  salutari meo*), not of Isaiah 61:10b as the *Ordo* gives it (*exsultabit
  anima mea in Deo meo*: the soul, in my God) and not as the page's own first
  reading renders that verse. The documents must not describe the Spanish
  response as Isaiah's words, and must not present it as what every parish
  sings (`psalm_caution`).
- **The canticle's strophes.** The page's citation is the *Ordo*'s,
  *46-48. 49-50. 53-54*, but its first strophe ends with v. 48a (the
  lowliness of his handmaid) and its second begins with v. 48b (all
  generations will call me blessed), running to v. 50. The verses sung are the
  same; the division differs from the citation's grouping. V. 46a, the
  narrative, is not sung.
- **The acclamation verse.** Cited *Isaías 61, 1*, without the *Ordo*'s
  *(cit. in Lc 4, 18)*. Its verse has the two members of the *Ordo*'s Latin,
  the Spirit upon the speaker and his sending with good news to the poor.
- **John 1:26–27.** The page's v. 26 says, in the present, that one stands
  among them whom they do not know. Its v. 27 has no clause answering to the
  Clementine *qui ante me factus est*.
- **Second reading.** The page opens it with the address *Hermanos*, the
  *Ordo*'s incipit *Fratres*.

**Relationship classes, preliminary.** Read on 14 December 2026, and again on
23 December 2026, in the *Ordo*'s page images and text layer. *Praenotanda* no.
67 (printed p. XXXIII, artifact p. 33) names as the best harmony between Old
and New Testament readings the one Scripture itself suggests, and says that in
Advent, Lent and Easter the readings of each Mass are composed in another way,
while only the Sundays *per annum* have semi-continuous apostolic and Gospel
readings; no. 68 refuses a thematic composition imposed for the convenience of
preaching. No. 93 (printed p. XL, artifact p. 40) describes the Sundays of
Advent: the Gospels of the second and third Sundays concern John the Baptist;
the Old Testament readings are prophecies of the Messiah and the messianic
time, chiefly from Isaiah; the apostolic readings give exhortations and
proclamations according to the season's characters. The three readings are
therefore each `seasonal or ritual`, and none is `semi-continuous`. Under the
Latin *Institutio generalis* nos. 61–62 the canticle is `responsorial` and the
verse before the Gospel `acclamatory`. These are `textual observation`s about
the texts themselves: the response comes from the first reading's own verse 10
and the acclamation verse from its verse 1, in Luke's form; *Gaudete in Domino
semper* opens the Entrance antiphon and *Semper gaudete* the second reading's
incipit; John 1:23 cites Isaiah 40:3; Luke 4:18 cites Isaiah 61:1. The *Ordo*
does not call the first reading `officially correlated` with the Gospel in the
terms it uses for the Sundays *per annum*. Universal Norms 39 (physical p. 67)
gives Advent a double character, preparation for the solemnities of the
Nativity and direction of minds to Christ's second coming, a time of devout and
joyful expectation; the appointed Preface's title names two comings. That is a
`textual observation` about the Missal's own words. The Missal antiphons,
orations, Preface and blessing are shared by all three cycles; every connection
between them and the Year B readings is `source-grounded synthesis` or an
`editorial or AI proposal`, as the three-document profile settles.

**The *Ordo*'s tituli.** *Praenotanda* no. 123 (printed p. XLIX, artifact
p. 49) says a titulus, usually taken from the words of the text, indicates the
chief theme of its reading and, where necessary, shows the link between the
readings of one Mass.

| Reading | Titulus at no. 8 | Source of the words |
| --- | --- | --- |
| Lectio I | *Gaudens gaudebo in Domino* | Isaiah 61:10, first member |
| Lectio II | *Spiritus vester, et anima, et corpus in adventu Domini servetur* | 1 Thessalonians 5:23, shortened and recast |
| Evangelium | *Medius vestrum stat, quem vos non scitis* | John 1:26, in a form that differs from the Clementine's *medius autem vestrum stetit, quem vos nescitis*; it is word for word the *Nova Vulgata*'s (compared on 31 December 2026) |

What these establish about a link between the readings is for research; no.
123 permits a link to be shown and does not say these show one.

## Branches and other text-bearing parts of this Mass

No local selection was supplied for any branch, and none is inferred. The
Missal rubrics were read in the 2002 Latin witness (formulary pp. 92–93;
Preface rubrics pp. 311–312; solemn blessings pp. 370–371). The General
Instruction loci were read in the Latin typical text printed in the same
witness and, on 23 December 2026, in the registered Spanish states of the
United States text, whose adaptations the rows record (see *General
Instruction states*).

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `preface-ii-of-advent` | The formulary's *Praefatio I vel II de Adventu*; Order of Mass no. 33 (Preface I, *in Missis de tempore* from the First Sunday of Advent to 16 December) and no. 34 (Preface II, from 17 to 24 December), physical pp. 311–312 | not applicable | 9 | Preface II is said on the Third Sunday only when it falls on 17 December. It is not said on 13 December 2026, so its text is not part of the Mass studied and no argument may rest on it as this day's text. The formulary's rubric read alone could suggest a free choice; no rubric read here grants one. The Spanish *Misal*'s rubric was not read |
| `eucharistic-prayer-with-appointed-preface` | Latin *Institutio generalis* no. 365 a–c (physical pp. 55–56; the same in the United States Spanish text): Prayer I may always be used and is more fitting on Sundays unless Prayer III is preferred for pastoral reasons; Prayer II, though it has its own Preface, may be used with other Prefaces; Prayer III may be said with any Preface and is preferred on Sundays and feasts | permitted | 9 and the Eucharistic Prayer | Unselected among I, II and III. The Preface is fixed. Whether Prayer II's own Preface could replace an appointed seasonal Preface is not settled here and not assumed |
| `eucharistic-prayer-iv-with-preface` | Latin no. 365 d (physical p. 56; the same in the United States Spanish text): Prayer IV has an invariable Preface and may be used when a Mass has no Preface of its own, and on Sundays *per annum* | not applicable | 9 and the Eucharistic Prayer | This Mass has an appointed Preface and is not a Sunday *per annum*; neither condition is met |
| `entrance-or-communion-chant-substitution` | Latin nos. 48 and 87 (physical pp. 17, 24): the antiphon with its psalm from the *Graduale Romanum* or the *Graduale simplex*, or another suitable chant approved by the Conference of Bishops; without singing, the Missal antiphon is recited (48) or may be recited (87). The United States Spanish text, read on 23 December 2026, replaces the options at both numbers with four for the dioceses of the United States: the Missal's antiphon or the antiphon with its psalm from the *Graduale Romanum*, set to its own notation or another setting; the seasonal antiphon and psalm of the *Graduale simplex*; a chant from another collection of psalms and antiphons approved by the Conference of Bishops or the diocesan Bishop, including responsorial or metrical psalm settings; or another suitable liturgical chant approved in the same way. Its rules for reciting the antiphon without singing are those of the Latin | permitted | 1, 10 | Unselected. The Missal antiphons are the studied layer. A sung substitute replaces the antiphon's text at that celebration, so no claim resting on an antiphon's wording holds where it is not used |
| `psalm-or-acclamation-chant-substitution` | Latin nos. 61 and 62 a (physical pp. 19–20): the psalm is normally taken from the Lectionary; the Alleluia verse from the Lectionary or the *Graduale*. The *Ordo*'s common texts (nos. 173 and 174, both printed p. 97, artifact p. 151, where no. 174 opens with the Advent psalms before running on to p. 98; read again on 31 December 2026), introduced by the General Instruction's permission to use them when the psalm is sung: for Advent the common response *Veni, Domine, ad liberandum nos!* and the common psalms *Ps 24, 4bc-5ab. 8-9. 10 et 14* (R. 1b) and *Ps 84, 9ab-10. 11-12. 13-14* (R. 8a), that is Sal 24 (25) and Sal 84 (85) | permitted | 4, 6 | Unselected. The Lectionary's canticle and verse are the studied layer. Where a common Advent psalm is sung, the Magnificat is not heard at this place. With two readings before the Gospel, no. 63 does not apply. The United States Spanish text of no. 61, read on 23 December 2026, also allows in place of the Lectionary's psalm the gradual responsory of the *Graduale Romanum*, the responsorial or alleluia psalm of the *Graduale simplex*, or an antiphon and psalm from another collection approved by the Conference of Bishops or the diocesan Bishop, including responsorial or metrical settings, and it forbids songs or hymns in place of the responsorial psalm; its no. 62 a is the Latin's. The Mexican *Leccionario*'s own common texts were not read |
| `offertory-chant` | Latin no. 74 (physical p. 22): the Offertory chant accompanies the procession with the gifts at least until they are placed on the altar, follows the norms for the Entrance chant, and may accompany the rite even without a procession | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon; that silence does not mean the rite has no chant |
| `sprinkling-rite` | Latin no. 51 (physical p. 18): on Sundays, especially in Easter Time, the blessing and sprinkling of water may take place instead of the customary Penitential Act | ritual substitution | Introductory Rites | Unselected; it brings its own texts and adds no proper of this formulary. Advent is not excluded by the rule |
| `ritual-or-various-needs-mass` | Latin no. 372 (physical p. 56; the same in the United States Spanish text): Ritual Masses are prohibited on the Sundays of Advent; no. 374 (physical pp. 56–57): a Mass for graver need or pastoral advantage, by mandate or permission of the Diocesan Bishop, may not be celebrated on, among others, the Sundays of Advent | not applicable | whole Mass | Excluded on this date by the governing text. The Spanish *Misal*'s reported Ritual Mass for First Communion is a Ritual Mass and falls under the same prohibition |
| `concluding-blessing-form` | The formulary's rubric (*Adhiberi potest formula benedictionis sollemnis, p. 606*) and the section rubric of the solemn blessings, usable at the priest's discretion | permitted | 12 | Unselected. Where no solemn blessing is used, element 12 is not said and the simple blessing is given. The use of another solemn blessing or a prayer over the people is not resolved here |
| `local-proper-calendar` | Universal Norms 5, 59 and 60: a proper solemnity of a particular calendar stands at place 4, below the Sundays of Advent at place 2; a solemnity falling on an Advent Sunday is transferred to the Monday | not applicable | whole Mass | No local celebration displaces this Sunday. A local solemnity on 13 December (for instance of Saint Lucy where she is principal patron) is transferred; its date is a local resolution. The Spanish *Misal*'s reported appendix of Masses for the patronal feasts of Spanish-speaking countries cannot displace the Sunday either |
| `advent-wreath` | The United States *Book of Blessings* (1989), order for the blessing of an Advent wreath, and the Spanish *Bendicional*; neither ritual book was read on either date, and no English web transcription is used as a proxy in this Spanish leaf | not applicable | before Mass or before the Collect, where a wreath is used | Where a wreath is used in church, the lighting of its candles on this Sunday adds no text to the Missal's or the Lectionary's propers. The ritual book's own provisions for the Third Sunday are unverified here and are not described in the documents unless research reads a lawful witness |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | Omitted by the formulary's rubric *Non dicitur Gloria in excelsis*; Latin no. 53 has the Gloria on Sundays outside Advent and Lent | omitted |
| Creed | Said by the formulary's rubric *Dicitur Credo*; Latin no. 68 has it on Sundays | required |
| Homily; Universal Prayer | Authored or locally composed; no appointed text. On Sundays a homily is required at every Mass with the people (Latin no. 66) | not applicable |
| Memorial of Saint Lucy, Virgin and Martyr | Inscribed on 13 December in the General Calendar; omitted in 2026 under Universal Norms 59–60. No Collect, commemoration or reading of it enters this Mass | omitted |
| Sequence; proper Eucharistic Prayer insert | None appointed | not applicable |

Colour is violet or rose, by the formulary's rubric, both national calendars
and no. 346 d and f, Latin and United States Spanish alike. It is a rubric, not
a text, and makes no branch.

## General Instruction states

The United States General Instruction governs every branch row that cites it.
Its Spanish text for the United States (*Instrucción General del Misal Romano*,
translation © 2019 USCCB) is registered as edition
`edition.catholic-church.institutio-generalis-missalis-romani.2019-spanish-us-usccb-web`.
On 14 December 2026, and again on 23 December 2026 (chapter II), direct
requests to the official chapter pages were answered HTTP 403 with a
15,748-byte connection-check page, which was not circumvented; on 14 December
the English United States pages answered the same way.

On 23 December 2026 four of the edition's registered Internet Archive states
were fetched whole from their recorded raw-mode addresses and matched to their
registered SHA-256 and size before reading (chapters II and VII arrived
gzip-compressed; the registered digests are of the decoded bytes, and the
decoded bytes matched):

| Chapter | Registered artifact | SHA-256 | Numbers read |
| --- | --- | --- | --- |
| II | `artifact.catholic-church.institutio-generalis-missalis-romani.2019-spanish-us-usccb-web.wayback-2026-10-07-chapter-ii-4bc66e8c` | `4bc66e8cf8ddebebfa7541193c7f560e0417faed6d167bc060e24c0a2398ef19` | 48, 51, 53, 61, 62, 63, 66, 68, 74, 87 |
| VI | `artifact.catholic-church.institutio-generalis-missalis-romani.2019-spanish-us-usccb-web.wayback-2026-02-17-chapter-vi-1c327590` | `1c32759055c95a48601cd5bf022be9689a3fd82b85856823978ad338db3c783e` | 346 |
| VII | `artifact.catholic-church.institutio-generalis-missalis-romani.2019-spanish-us-usccb-web.wayback-2026-06-13-chapter-vii-fd465f07` | `fd465f0702137c57c761692d2153138349130e3dc31f13a84234830228aa873b` | 365 |
| VIII | `artifact.catholic-church.institutio-generalis-missalis-romani.2019-spanish-us-usccb-web.wayback-2026-03-10-chapter-viii-35b6e579` | `35b6e579c96f53fe676ebc9d3e0e7440ecf442c420c850978b21ea42889bee03` | 372, 374, 376 |

What they show, described and not quoted: the United States adaptations that
bear on this Mass are at no. 48 and no. 87 (four options for the Entrance and
Communion chants) and at no. 61 (the substitutes for the Lectionary's psalm,
and no songs or hymns in its place), as the branch rows record. No. 346 adds,
for the United States, white or black at funerals and festive gold or silver on
more solemn occasions; neither bears on this Sunday, and its letters d and f
(violet in Advent; rose, where customary, on *Gaudete*, the Third Sunday of
Advent) are the Latin's. Nos. 51, 53, 62, 63, 66, 68, 74, 365, 372 and 374 say
what the Latin says. The Latin typical text printed in the 2002 Missal artifact
(see the owner for its hash) was read on 14 December 2026 and again on 23
December 2026 at nos. 48, 51, 53, 61, 62, 63, 66, 68, 74, 87 (physical pp.
17–24), 346 (p. 52), 355 (p. 54), 364–365 (pp. 55–56), 372 (p. 56) and 374 (pp.
56–57). The Latin was read a third time on 31 December 2026 at all these
numbers but 364, and held; the 2008 list of variations changes, in the
*Institutio*, only notes 32 and 60 and no. 149. The Spanish states were **not**
read again on 31 December: the publisher's pages refuse, and the registered
copies are archive captures, which this run does not fetch in place of a page
that refuses. What this record says of the Spanish text rests on the
hash-matched reading of 23 December. The documents should cite the General
Instruction by number and describe a United States option only from the Spanish
state named here.

## Spanish names used

From `src/sources/inventories/liturgical-terms-es-us-v1.toml`, which records
each form's source and whether it was read there. Its «USCCB page» is the
Spanish readings page for 29 November 2026 (`112926.cfm`), and the termbase
itself warns that its sources were read through a fetch that summarised each
page. The Spanish page for this Sunday, read on 14 and 23 December 2026, prints the
same five section headings for the readings (see *Dated official witnesses*),
with «Salmo Responsorial» capitalized:

| Unit | Spanish name | Termbase state |
| --- | --- | --- |
| Entrance Antiphon | Antífona de entrada | verified (IGMR-es n. 256) |
| Collect | Oración colecta | verified (IGMR-es nn. 54, 259) |
| First Reading | Primera lectura | verified (USCCB page heading, 29 November 2026; IGMR-es n. 128); also the heading of this Sunday's page |
| Responsorial Psalm | Salmo responsorial | verified (IGMR-es n. 61); this Sunday's page heads it «Salmo Responsorial» though its text is a canticle |
| Second Reading | Segunda lectura | verified (USCCB page heading, 29 November 2026; IGMR-es n. 130); also this Sunday's heading |
| Gospel Acclamation | Aclamación antes del Evangelio | verified (USCCB page heading, 29 November 2026); also this Sunday's heading |
| Gospel | Evangelio | verified (USCCB page heading, 29 November 2026; IGMR-es n. 60); also this Sunday's heading |
| Prayer over the Offerings | Oración sobre las ofrendas | verified (IGMR-es n. 77) |
| Preface | Prefacio | verified (IGMR-es nn. 79a, 216) |
| Communion Antiphon | Antífona de la Comunión | **unverified**: the *Misal* was not read; IGMR-es n. 269 has «antífona de Comunión» without the article |
| Prayer after Communion | Oración después de la Comunión | verified (IGMR-es n. 89) |
| Solemn Blessing | Bendición solemne | verified (IGMR-es n. 185) |
| Homily | Homilía | verified (IGMR-es n. 65) |

The Spanish titles the *Misal* gives Prefaces I and II of Advent were not read;
the documents name the Preface by its Latin title *Praefatio I de Adventu* with
a Spanish description. Book abbreviations, from the termbase: Is, Lc, Flp and
Sal (verified there); Ts (verified, «1 Ts 2,13» in the *Catecismo*); Jn
(recorded there as a convention, unverified); Tes (recorded, unverified; not
used). Full book names, where prose needs them, are the Torres Amat edition's
modern names in its book index (Isaías, Lucas, 1 Tesalonicenses, Juan,
Filipenses); the Spanish page prints the full names Lucas, 1 Tesalonicenses
and Juan, and Isaías with the Greek letter noted above. The *Leccionario*'s own
reading titles (*Lectura del libro…*) were not read.

## Rights state

- **Misal Romano.** Its Spanish is not printed or closely paraphrased on any
  surface (`liturgical-spanish-us-rights-v1.toml` `[the_misal_romano]`,
  `[no_standing_grant]`). Each oration, the Preface and the blessing are given
  by the Latin incipit from the *editio typica*, cited to the owner, with a
  Spanish description of what the text asks or proclaims. No project
  rendering of a prayer is offered in its place (`[routes_examined]`
  `project_translation`). The Latin itself is limited to incipits and short
  identifying phrases (`postconciliar-latin-rights-v1.toml`).
- **Leccionario.** Its readings, canticle, response and verse are not
  reproduced. Readings are cited by *Leccionario* number and biblical locus,
  with a link to the USCCB's Spanish page for the day,
  <https://bible.usccb.org/es/bible/lecturas/121326.cfm>. The canticle and its
  response are cited by locus, and the USCCB page's text is never presented as
  what every parish hears (`psalm_caution`). What the page prints may be
  described, as above, never quoted.
- **Title.** «III Domingo de Adviento» is used as a name under
  `[celebration_titles]`; the list is not reproduced.
- **Historical Spanish Prefaces.** The rights record's `[historical_prefaces]`
  (recorded 16 December 2026, after the first resolution) admits four
  historical Spanish Prefaces from a 1923 devotional book, each on its own
  comparison: Nativity I, Lent IV, the Exaltation of the Cross and the first
  Preface of the Dead. None is a Preface of Advent, so no Spanish text of
  *Praefatio I de Adventu* is available under it; by its own terms it clears no
  modern Missal text. `[historical_sunday_prayers]` concerns 1962
  and earlier witnesses only.
- **Older printed Latin.** Since 14 November and 24 December 2026 the finding-aid
  index `src/sources/calendars/postconciliar/propers.yaml` (entry `advent-3`)
  carries the full Latin of three texts from public-domain witnesses: the
  Prayer over the Offerings (Feltoe's *Sacramentarium Leonianum*, 1896, p. 112),
  the Entrance antiphon (Patrologia Latina 78, col. 730) and the Communion
  antiphon (*Missale Romanum*, Tournai 1889, p. 8), with their collations in
  `postconciliar-proper-latin-provenance-v1.toml`. On 31 December 2026 each was
  compared with physical pp. 92–93 of the 2002 Missal and has the same words.
  The old printings themselves were not read at this stage. The rule above,
  incipits and descriptions, stands; if a document quotes more of one of these
  three, it quotes the older witness, by name, after reading it.
- **No text for vocal prayer** is composed or translated.

## Torres Amat verse texts available

The Scripture study text is the Torres Amat Bible in the 1883–84 Barcelona
printing
(`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`,
Emendatio's CC0 transcription), public domain, labelled wherever it appears as
a public-domain study text and **not the text proclaimed at Mass**, with the
*Leccionario* named as the controlling Spanish. The tracked verse files below
were read on 14 December 2026, and on 23 December 2026 each again matched its
registered SHA-256, as five of them (Isaiah, Luke, John, Philippians, 1
Thessalonians) did on 31 December. **No appointed verse is missing.** The
edition's first scan-collation tables (`…scan-collation-6fcf70b4` and the later
`…scan-collation-f5fb50f1`) and scan-correction tables
(`…scan-corrections-713b360d`, `…scan-corrections-26102476`) were read: they
cover the First and Second Sundays' verses and have **no row for any verse
below** except Isaiah 40. This Sunday's verses are in the table that extends
them,
`artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.scan-collation-6f0cd771`,
with two leaf records
(`artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.ia-ai159-leaf-0272-dc698b50`,
`artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.ia-ai159-leaf-0284-5fd9cf27`),
written by the first run's research and source-registration stages and
committed since. Its 64 rows dated 14 December 2026 cover Isaiah 35:1–5 and
61:1–3, 9–11, Luke 1:45–55 and 4:14–22, John 1:4–9, 19–29, Philippians 4:2–6
and 1 Thessalonians 5:14–24, and its own note says all 64 agree with the print
once italic type is set aside. Its notes name the italic words of each verse;
the table below gives them as that table records them. The rows were read here,
but the scans were not collated again at this stage. Two later tables,
`…scan-collation-a4eb54a7` and `…scan-corrections-57092d6f`, serve the Mass at
Dawn and touch no verse below.

| Passage | Tracked file (SHA-256 prefix) | Available | Matters the documents must handle |
| --- | --- | --- | --- |
| Is 61, 1-2a. 10-11 (vv. 2b–9 as context) | `verse-text-27-isaias` (`9713dff8`) | all | Clementine base. V. 1 opens with italic words not in the Latin («A este fin») and sends the speaker «á los mansos y humildes» («y humildes» in italic), after *mansuetis*, where the Spanish page and Luke 4:18 have the poor. V. 2 is one verse holding the year of reconciliation with an italic gloss («ó su jubileo»), the day of vengeance and the comforting of mourners; a quotation of v. 2a must stop before the day of vengeance and be marked partial. V. 10 renders *vestimentis salutis* as «ropaje de la salud», whose modern sense needs a gloss |
| Lc 1, 46-48. 49-50. 53-54 (vv. 46a, 51–52, 55 as context) | `verse-text-49-lucas` (`4892c304`) | all | The file's v. 46 includes the narrative «Entonces María dijo», not sung. V. 47 reads «el Dios salvador mio»; v. 48 «la bajeza de su esclava» for *humilitatem*. Italic in print: v. 49 «todo» (of «todopoderoso»), v. 50 «se derrama» |
| Is 61, 10b (the response) | `verse-text-27-isaias` | all | Torres Amat's v. 10b speaks of the soul («el alma mia»), as the *Ordo*'s Latin does; it is not the wording the Spanish page sings (see above). It may stand beside the response only as its identified scriptural source |
| 1 Ts 5, 16-24 (vv. 14–15, 25 as context) | `verse-text-59-1-tesalonicenses` (`a4cec035`) | all | *Vosotros* forms throughout; they may stand only inside the quoted witness. Italic additions: v. 18 «al Señor» and «nombre de», v. 19 «de Dios», v. 20 «apreciadlas mucho», v. 21 «y conforme al Evangelio», v. 22 «aun», v. 24 «como lo ha ofrecido». V. 23, without any, «para cuando venga nuestro Señor Jesu-Christo» renders *in adventu*, the word the second titulus keeps |
| Is 61, 1 cited in Lc 4, 18 (the acclamation; Lc 4, 17-21 as context) | `verse-text-27-isaias`; `verse-text-49-lucas` | all | The verse is Luke's form; Torres Amat's Lc 4:18 has the italic additions «reposó», «divina» and «ó dar buenas nuevas», and its v. 19, with «ó del jubileo» in italic, keeps *et diem retributionis*. No Spanish may be composed to stand for the acclamation verse; a Torres Amat verse may stand beside it only as its identified source, with its differences stated |
| Jn 1, 6-8. 19-28 (vv. 5, 9–18, 29 as context) | `verse-text-50-juan` (`0467ac80`) | all | V. 19 carries an italic gloss («á favor de Jesus»); italic also are v. 8 «aquel que era», v. 20 «la verdad», «la» and «claramente», v. 23 «entonces» and v. 28 «la que está». V. 26 has «en medio de vosotros está uno», a present tense where the Clementine has *stetit*. V. 27 keeps «el cual ha sido preferido á mí», from the Clementine *qui ante me factus est*, which the Spanish page has no clause for. V. 28 reads «Bethania». *Vosotros* in v. 26 |
| Flp 4, 4-5 (Entrance antiphon source; vv. 6–7 as context) | `verse-text-57-filipenses` (`0c281109`) | all | V. 5 has the clause on modesty that the antiphon omits. The antiphon is an adaptation (owner, finding 4); a Torres Amat verse may stand beside it as its identified source, never as the antiphon's text |
| Is 35, 4 (Communion antiphon source; vv. 3–5 as context) | `verse-text-27-isaias` | all | Keeps the vengeance and retribution the antiphon leaves out, and addresses «vuestro Dios»; «Ea» is italic; same rule as above |
| Is 40, 3 (cited in Jn 1, 23) | `verse-text-27-isaias` | all | Context only; collated for the Second Sunday |

The honest gap is not missing text but the Vulgate base, the italic additions
and the divergence from the proclaimed Spanish. The Torres Amat is a
translation of the Clementine, so where the *Ordo*'s Latin or the Spanish page
reads differently (Is 61:1 the poor; Is 61:2 the extent; Jn 1:27), the study
says so at that verse rather than letting the study text stand for the
proclaimed sense.

## Lawful study-text routes

- **Scripture: the three readings, the canticle, the response, the acclamation
  verse and the antiphons' scriptural sources.** The Torres Amat as above, with
  the standing notice where Scripture first appears and in the scope appendix.
  The partial verse (Is 61:2a) must be shown as partial; the omissions in
  Isaiah 61, Luke 1 and John 1 are marked as omissions.
- **Adapted texts.** Both antiphons and the acclamation verse alter their
  sources, and the response's Spanish wording is not its cited verse's. Spanish
  must never be composed to stand for any of them.
- **Latin comparison text.** The Clementine Vulgate
  (`edition.catholic-church.vulgata-clementina.ebible-latvuc`), public domain,
  for verse boundaries and for comparing the antiphons, the response and the
  acclamation verse; the *Nova Vulgata* (registered vatican.va states),
  restricted, for short comparisons only.
- **Orations, Preface and blessing.** Latin incipit and an original Spanish
  description of what each asks or proclaims, cited to the owner.
- **Quotations of other authors.** Under the profile and the editorial
  standard: a published Spanish translation first, else the study's own
  labelled rendering from the original-language witness, recorded in
  `research/renderings.toml`. Nothing is rendered from an English translation.

## Leads that do not carry over

The counterpart's context record is a lead for the English edition. Three of
its statements do not hold for this edition, or were not verified here:

- It reads Isaiah 61:2a as including the day of the Lord's vengeance, from the
  English readings page. The Spanish page stops before that clause, and the
  Spanish page governs here, whatever the *Ordo* means by «2a» (see *What the
  Spanish page shows*). An interpretation that rests on the reading's
  proclaiming the day of vengeance (the handoff's `before-the-judge` claim
  skeleton) cannot rest on the reading proclaimed in Spanish; research must
  rebuild that support from Isaiah's chapter, Luke 4:19, the Communion
  antiphon's source and the second reading, or narrow the claim. (The
  superseded run's research stage reported, in `research/scope.md` section
  3.10, that the witnesses it read on the Communion antiphon's source refer it
  to the first coming, so that it gives the claim no support for the judgment.
  That is a research finding of a run that was never accepted; this run's
  research verifies it before anything rests on it. Done on 31 December 2026:
  `research/scope.md` section 3.10. No commentator on Isaiah read there refers
  v. 4, as his own reading, to the second coming, and the claim does not rest
  on the verse.)
- Its response is Isaiah's *Exsultabit anima mea*. The Spanish response's
  wording is the Magnificat's (see above).
- Its General Instruction rows rest on live English pages read on 3 December
  2026. Both the English and the Spanish official pages refused requests on 14
  December 2026, and the Spanish page again on 23 December 2026; this record
  rests on the Latin typical text and on the registered archival states of the
  United States Spanish text, read on 23 December 2026 (see *General
  Instruction states*). For nos. 48 and 87 they give the same four options for
  each chant that the counterpart's row records.

Its occurrence, boundaries, tituli, Preface resolution and branch universe
agree with what was read here.

## Sources read at the first resolution

The existing source library was read before anything was fetched: the artifact
and passage records of both national calendars (including the registered
13 December passages and the two *Títulos litúrgicos* passages), the 2002
Missal, the 2008 *Notitiae* issue, the 1981 *Ordo*, the *Nova Vulgata* Isaiah
page, the registered General Instruction states (English and Spanish United
States), the USCCB *Lecturas del día* record for 13 December 2026, the Torres
Amat edition (book index, verse files, scan collation and scan corrections),
the Clementine verse files, the Spanish rights record, the Spanish termbase,
the edition registry and the es-US owners for the First and Second Sundays (for
form), the stable registry, the Makefile edges and the finding-aid index
`src/sources/calendars/postconciliar/propers.yaml` (entry `advent-3`, a lead
only; its own notes say its antiphons were not read).

Registered artifacts whose bytes the repository identifies but does not hold
were fetched again on 14 December 2026, whole, from their recorded locations
into this run's scratch area and matched to their registered hashes before
reading: both national calendars (`4bd9add0…`, `d7997b57…`), the 1981 *Ordo*
scan (`ed4bc14e…`), the 2002 Missal (`0b458944…`), the *Notitiae* issue
(`74c8d174…`) and the *Nova Vulgata* Isaiah page (`9c9c78c4…`). The USCCB
Spanish readings page for the date was read in a direct, ordinary request (state
`f4edbb1e…`, then unregistered). The official Spanish and English General
Instruction chapter pages refused direct requests (HTTP 403) and were not read;
no workaround was used, and the registered archival states were not re-read on
that date. Nothing fetched is retained in the repository.

## Re-verification of 23 December 2026

The context resolution of run `df1e59e41a15df72` re-read this record against
the current base and its sources, and changed only what was wrong, missing or
stale. Read again or checked, on 23 December 2026:

- **Witness bytes.** The earlier run's retained copies of the 2026 and 2027
  calendars, the 1981 *Ordo* scan, the 2002 Missal, the *Notitiae* issue, the
  *Nova Vulgata* Isaiah page and the Spanish readings page state `f4edbb1e…`
  were each hashed and matched their registered (or, for the page, recorded)
  SHA-256 before anything in them was read. Both calendars were also fetched
  fresh from their publisher URLs and matched again. Read again in those
  hash-matched bytes: the 2027 calendar's printed pp. 5, 12 and 51–54 (PDF pp.
  7, 14, 53–56) and the 2026 calendar's printed pp. 45–46; the *Ordo*'s page
  image of artifact p. 61 and the text layer of artifact pp. 32–33, 40, 48–49
  and 151–152; the Missal's physical pp. 17–24, 52, 54–56, 64–65, 67, 70–71,
  81, 85–95, 311–312, 370–371 and 379; the *Notitiae* list (artifact pp.
  49–69); and the *Nova Vulgata* at Isaiah 35:4 and 61:1–2, 10–11. Every
  statement this record makes from them held, except the locator of General
  Instruction no. 365, which runs over pp. 55–56 and is corrected above.
- **The Spanish readings page**, fetched fresh (HTTP 200; state `a6a50c1a…`,
  same visible text as `f4edbb1e…`; see *Dated official witnesses*). Its
  heading, number, citations, the Greek iota in both Isaiah citations, the
  extent of Isaiah 61:2, the response's wording, the strophe division, the
  acclamation verse and John 1:26–27 were checked again, as *What the Spanish
  page shows* describes them.
- **The United States General Instruction in Spanish**, in four registered
  archival states, hash-matched; the official chapter page again refused
  (HTTP 403, not circumvented). This closes the earlier record's open item on
  the United States options; the branch rows now state them.
- **Finding aids and repository.** `tools/tpt calendar-days` (same result);
  `tools/tpt calendar-rubrics` (could not run; see *Occurrence*); the
  production plan's authorization line and withdrawal list; the nine handoff
  digests; both owner resolvers; the Makefile's current owner and registry
  edges (the rule names had changed); the Spanish rights record, whose
  `[the_misal_romano]` now lists two publisher previews and which has gained
  `[historical_prefaces]`; the termbase (unchanged since the first resolution);
  the Torres Amat verse files (hashes again matched) and collation tables,
  including the superseded run's uncommitted extension; and the two registered
  publisher previews of the *Misal Romano*, one fetched again and matched.
- **Records of the superseded run in this checkout.** The registry rows, the
  owner and this record were checked against the evidence above. The leaf's
  other research, instance and audit records, the uncommitted source records
  under `src/sources/`, and the uncommitted change to the *Lecturas del día*
  artifact record were written by that run's later stages; they are not this
  stage's to verify, and this run's research and source registration take them
  as evidence, never as accepted work.

## Re-verification of 31 December 2026

The context resolution of run `fee263a21c9e312f` took this record as evidence
and tested it. In the two sections above, "this run" and "this checkout" mean
the run of 23 December and its checkout; the source records they call
uncommitted are now in the library.

**Fetched whole from the recorded locations, and each equal to its registered
SHA-256 and size before reading:** the 2026 and 2027 calendars (`4bd9add0…`,
`d7997b57…`), the 2002 Missal (`0b458944…`), the 1981 *Ordo* scan (`ed4bc14e…`),
the *Notitiae* issue (`74c8d174…`), and the *Nova Vulgata* pages for Isaiah
(`9c9c78c4…`), Luke (`e87c89af…`), John (`bea22a15…`), Philippians
(`3ffa8bf1…`) and 1 Thessalonians (`b0f61575…`). Nothing fetched is retained in
the repository.

**Tested in them.** The date, title, cycle, number, colours and citations in
both calendars; nos. 7 and 8 of the *Ordo* in the page image of artifact p. 61,
and its *Praenotanda* and nos. 2, 173 and 174 in the text layer; the Missal's
formulary, Preface rubrics, solemn blessing, weekday copies, Universal Norms,
General Calendar and *Institutio* numbers at the pages this record and the
owner give; the 2008 list; every *Nova Vulgata* and Clementine comparison made
here, in the owner and in `propers/verified.md`. The full source identifiers
named in those records and in the manifest all exist in the library.

**Corrected or added:**

- Isaiah 61:2a. The studied extent is unchanged and now rests on the Spanish
  witness alone. The earlier inference that the *Ordo* stops at the same point
  is withdrawn.
- The acclamation verse against the *Nova Vulgata*'s punctuation of Luke 4:18.
- *Ordo* no. 174's Advent psalms are on printed p. 97, not p. 98; *Institutio*
  no. 374 runs on to physical p. 57.
- The 2008 additions to the General Calendar on 9 and 12 December.
- The italic words of the Torres Amat, now named by its collation table and no
  longer called probable.
- What had gone stale: the plan's statement on publication to `main`, the
  state of the source records, and the older printed Latin now in the index.
- This Sunday's rows in the current registry.

**Not read on this date.** The Spanish readings page (HTTP 403, one request);
the Spanish General Instruction and the publisher's preview of the *Misal
Romano*, neither of which was fetched again; the scans of the Torres Amat. The
sections on the General Instruction in this edition-locale's records for the
Night, the Holy Family and 1 January were read as leads; no statement here
rests on them.

## Remaining verification for research

- **Isaiah 61:2a in the documents.** They may say that the Spanish reading stops
  at the year of the Lord's favour. They may not say that the *Ordo* does, nor
  rest an argument on its agreement. `research/scope.md` section 2.1 still
  draws the inference withdrawn above; the research stage corrects it, and
  whatever in `research/interpretations.md` leans on it. (Done on 31 December
  2026: section 2.1 is rewritten and withdraws the inference.)
- **The Spanish response and strophes.** Whether the Mexican *Leccionario*'s
  response, marked *Is 61, 10b*, is a rendering of Isaiah's verse or a text
  shaped on Luke 1:47, and how the documents describe it without quoting it;
  the strophe division at Luke 1:48. The page may refuse again. If it does, the
  descriptions above are the record.
- **Registrations and bindings.** The witnesses and loci named in this record
  are to be bound, or the existing bindings checked, by this run's source
  registration, with the corrected loci above (*Ordo* artifact pp. 59 and 151;
  Missal physical pp. 56–57; *Notitiae* artifact p. 51).
- **Torres Amat.** Before a quotation, its words and italics are checked in the
  collation table named above. Verses it does not cover (Isaiah 61:4–8, Luke
  1:44, John 1:10–18, Philippians 4:7, 1 Thessalonians 5:12–13 and 25) are not
  quoted without a collation of their own.
- **The owner's open questions**, through the owner: the older Latin of the
  antiphons, the early witnesses of the orations, the antecedents of the
  Prefaces and the blessing. The Spanish altar-book collation stays impossible
  while the *Misal* is not held (owner finding 6).
- **Advent wreath.** If the documents mention the wreath at all, a lawful
  witness of the Spanish *Bendicional* or the *Book of Blessings* is read
  first; otherwise they say nothing about its provisions.
- **Chronology.** `research/chronology-inputs.toml` should give the twelve
  keys above, in order, with the owner as `shared_owner`. The scriptural units
  are: Philippians 4:4–5 (Entrance antiphon, an adaptation printed without
  *Cf.*); Isaiah 61:1–2a, 10–11 (first reading); Luke 1:46–48, 49–50, 53–54
  with Isaiah 61:10b as the response; 1 Thessalonians 5:16–24; Isaiah 61:1 as
  cited in Luke 4:18 (acclamation); John 1:6–8, 19–28; Isaiah 35:4 (Communion
  antiphon, *Cf.*). The orations, Preface and blessing are not Scripture. No
  biblical date is asserted in this record.
- **The leaf's other records.** The scope, interpretations, renderings,
  bindings, dispositions, chronology and review dependencies were written by
  the earlier runs. This run's research verifies or rewrites them, agreeing with
  this record's keys, order, branch IDs, title and witnesses. The dependencies
  to declare include this Sunday's owner under this edition-locale, this
  edition-locale's registry records, the Spanish rights record and termbase,
  the Latin rights record and the calendar finding aids used.
