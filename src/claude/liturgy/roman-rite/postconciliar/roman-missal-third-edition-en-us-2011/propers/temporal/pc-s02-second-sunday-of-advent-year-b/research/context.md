# Celebration context and complete appointed inventory

Resolved on 30 November 2026 for the `proper-study` v20 production of this
new Claude postconciliar leaf, run `dcd652c81ff32c02`, seeded at commit
`c644f110294da49f26541e9ad97d9ed4b9d9112d`. This is the leaf's first
resolution. No research handoff was supplied.

No other leaf is evidence here: not the Claude leaves for other Sundays, not
any other provider's leaf or its production and release records, none of which
was opened, and no 1962 record. Nothing in this record comes from the 1962
calendar, Missal or propers, including those for the same civil Sunday. This
record settles what is studied. It contains no study prose, spoken text,
timing claim or review verdict; research collates the sources and may correct
it from evidence.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b`; calendar family `postconciliar`, path family `temporal` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S02`, Second Sunday of Advent, stem `pc-s02-second-sunday-of-advent`; registered keys `PC-S02-A`, `PC-S02-B`, `PC-S02-C` for Lectionary nos. 4, 5, 6 |
| Formula key and slug | `PC-S02-B`; full slug is the stem plus `-year-b`. No form, branch or occurrence suffix is admitted. Every reading of no. 5 has one form only, so the target carries no reading branch |
| Registry checks | The Ordinary Time owner arithmetic does not apply to a `PC-S` parent outside Ordinary Time II–XXXIII. The registry's owner rule for such a parent is `temporal/shared/formularies/<required-slug-stem>/`, here `pc-s02-second-sunday-of-advent`. Lectionary no. 5 for Year B agrees with both national calendars, the readings page and the *Ordo lectionum Missae* below |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S02-B`, added at this resolution: adopted as the stable registry lists it, with no cycle expansion. Dated result in [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S02-B`, added at this resolution, with the ferial note for the Second Week of Advent. The registry [README](../../../registry/README.md) records the addition. `scripts/_proper_study.py::postconciliar_shared_owner` resolves the row to the owner below |
| Canonical Missal owner | [Second Sunday of Advent](../../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md), at the registry-fixed path, opened at this resolution and shared with the Year A and Year C targets. It alone carries the formulary's witnesses, locators, element boundaries, variation check and rights disposition; this record cites its result and restates none of its evidence |
| Build edge | Added at this resolution: the collection Makefile declares, against `$(POSTCONCILIAR_US_ROOT)`, `temporal/shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md` as a prerequisite of this identity's study, `-synthesis` and `-homily` PDFs, beside the First Sunday's edge; `make -n -p PROVIDER=claude` resolves it to the Claude owner. The collection-wide edges on `shared/exposition-format.tex` and `registry/*.md` apply as well |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America*, English, implemented 27 November 2011; Latin base *Missale Romanum*, editio typica tertia (2002), in its *reimpressio emendata* (2008) |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition (1998/2001), Volume I, no. 5, with the 2017 *Supplement* where applicable; based on the *Ordo lectionum Missae*, editio typica altera (1981). The 2027 national calendar states this book identity on its printed p. 5 |
| Other controlling books | *General Instruction of the Roman Missal*, United States English edition of 2011 with the 2021 emendations, in the states listed under *General Instruction states read*; *Universal Norms on the Liturgical Year and the Calendar* and the *Calendarium Romanum generale*, read in the Latin printed in the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and for 2027 |
| Territory | Dioceses of the United States of America, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, so none is applied, computed or excluded for an unnamed church |
| Language | The approved United States English governs the celebration. This production prints none of it: Scripture appears in the public-domain Douay–Rheims (Challoner) as a study translation, the orations, Preface and blessing by Latin incipit and description |
| Publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 30 November 2026 by `guidance/liturgy/propers-production-plan.md`, which makes this an independent production and authorizes publication of the accepted set to main once the branch is reconciled and the deploy gates pass. No reference-only scope is authorized for any target, so this leaf is not reference-only. Protected Lectionary, psalm-refrain and Missal English is treated by description and locus only |
| Requested study cycle | Year B, stated by the identity's `-year-b` suffix |
| Cycle appointed on the date | Year B: 6 December 2026 falls in the liturgical year that began on 29 November 2026. The requested and the appointed cycle coincide; no substitution is made or needed. The weekday cycle (I in the liturgical year 2027) governs no Sunday, and the Advent weekdays have an annual course (see *The days around it*) |
| Homily audience | Adult parish assembly, for the later homily stage. The homily is authored preaching and adds no text to this inventory |

The finding-aid index `src/sources/calendars/postconciliar/propers.yaml`
carries this Mass as `advent-2`, `registry: pc-s02`. It is a lead, not a source
of record. Its Year B Lectionary citations agree with the *Ordo* read below:
Isaiah 40:1-5, 9-11; Psalm 85:9ab-10, 11-12, 13-14, given in Hebrew numbering
by the file's declared `psalm_numbering: hebrew`; 2 Peter 3:8-14; the
acclamation from Luke 3:4 and 3:6; Mark 1:1-8. It gives the Entrance antiphon
as Isaiah 30:19 and 30:30 without the Missal's *Cf.*, and the Communion
antiphon as Baruch 5:5 and 4:36. Its own note says the antiphons were not read.
It carries the three orations as unavailable. This record controls; the index
belongs to its own owner and is unchanged here.

## Occurrence on 6 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-06 --json` returns two candidates, `advent-2`,
Second Sunday of Advent (temporal, First Sunday of Advent + 7), and
`saint-nicholas-bishop`, an optional memorial pinned to 6 December; season
Advent, Sunday cycle B, weekday cycle I, liturgical year 2027, nothing
unresolved. Under Universal Norms 40 Advent begins with Evening Prayer I of the
Sunday that falls on or nearest 30 November; in 2026 that Sunday is 29
November, so 6 December is the Second Sunday. The liturgical year ends in 2027:
`Y = 2027`, and `2027 mod 3 = 2` is Year B.

**Precedence (finding aid only).** `tools/tpt calendar-rubrics day --calendar
postconciliar --date 2026-12-06 --json` returns `advent-2` as the settled
winner on the basis "place-2-great-day" (locus "NUALC 59 table 2; NUALC 5"), and
`saint-nicholas-bishop` (place 12) as displaced and omitted under "NUALC 60".
The governing loci were read in the Latin *Normae universales* as printed in
the registered 2002 Missal artifact: no. 5 (physical PDF pp. 64–65), under which
the Sundays of Advent, Lent and Easter take precedence over every feast of the
Lord and every solemnity, and a solemnity falling on one of them is transferred
to the following Monday, except on Palm Sunday or Easter Sunday; no. 14 (p. 65),
on obligatory and optional memorials; nos. 39–42 (pp. 67–68), on Advent's two
characters, its beginning, the naming of its Sundays and the ferias from 17
December; no. 59 with its table (pp. 70–71), where *Dominicae Adventus,
Quadragesimae et Paschae* stand at place 2 and optional memorials at place 12;
and no. 60 (p. 71), under which, when several celebrations fall on one day, the
one higher in the table is kept and the others are omitted that year, a
solemnity alone being transferred. The *Calendarium Romanum generale* printed in
the same artifact (physical PDF p. 81) inscribes *S. Nicolai, episcopi* on 6
December without a rank, that is, as an optional memorial, and *In Conceptione
Immaculata Beatae Mariae Virginis* as a solemnity on 8 December. The optional
memorial is omitted in 2026; the United States General Instruction no. 355,
which in places lets the Collect of an inscribed memorial be used, speaks only
of weekdays (chapter VII state below), so it brings nothing into this Sunday.

**Dated official witnesses.**

| Witness | Identity and check | What it states |
| --- | --- | --- |
| USCCB, *Liturgical Calendar for the Dioceses of the United States of America* 2027 | Registered artifact `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`. A fresh copy fetched from the recorded publisher URL on 30 November 2026 matched the registered SHA-256 `d7997b57de96fdbf6433af917a65597b108c720c930f3c39356bf0f5058074ce` and 662,348 bytes before any page was read. Restricted; not retained | Printed p. 5 (PDF p. 7): the table of principal celebrations of the liturgical year 2027, which begins with the First Sunday of Advent on 29 November 2026; Sunday cycle Year B from 29 November 2026 to 21 November 2027; the book identities given above. Its miscellaneous note 6 (printed p. 7, PDF p. 9) says the same of the year's beginning. Printed p. 11 (PDF p. 13), under the running heading for Year B and weekday Cycle I, read in the text layer: 6 December, Sunday, Second Sunday of Advent, violet; Is 40:1-5, 9-11 / 2 Pt 3:8-14 / Mk 1:1-8; Lectionary (5); Psalter Week II. No other celebration and no bracketed optional memorial stands on the date. Printed pp. 11–12 give the week that follows (see *The days around it*) |
| USCCB, *Liturgical Calendar for the Dioceses of the United States of America* 2026 | Registered artifact `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2026.usccb-pdf-4bd9add0`. A fresh copy fetched from the recorded publisher URL on 30 November 2026 matched the registered SHA-256 `4bd9add07512396a2323aa977bc4816a5fad6348262e12740bcee97c77372d02` and 839,777 bytes before any page was read. Restricted; not retained | Printed p. 45 (PDF p. 47), in its closing section under the heading for Year B and weekday Cycle I, read in the text layer: the same entry for 6 December as the 2027 calendar, with the same citations, Lectionary number, Psalter week and colour, and no other celebration on the date |
| USCCB daily readings page for 6 December 2026, `https://bible.usccb.org/bible/readings/120626.cfm` | No state of this page is registered. A direct request with browser request headers on 30 November 2026 was answered HTTP 200 with 56,368 bytes, SHA-256 `7c08338fbf89d1a386eb29069b3d97bf88ad17f96ac4a703e6bceab49e2be736`, hashed before it was read. Unregistered when this record was written; the source-registration stage registers it from this stage's receipt. Restricted; nothing of its wording is retained | Heading Second Sunday of Advent; Lectionary: 5; Reading 1 Isaiah 40:1-5, 9-11; Responsorial Psalm printed as `Psalm 85:9-10-11-12, 13-14` with response locator (8); Reading 2 2 Peter 3:8-14; Alleluia Luke 3:4, 6, without `Cf.`; Gospel Mark 1:1-8. One form of every unit. Three psalm strophes: the first gives only the first two members of v. 9 (God's word of peace to his people) and then v. 10; the second gives vv. 11–12; the third vv. 13–14. In the first reading the text runs from the opening cry of comfort through the glory revealed to all flesh, omits the voice crying that all flesh is grass, and resumes with the herald on the mountain, ending with the shepherd who gathers the lambs. In v. 9 the United States text makes Zion itself the herald of good news. The Gospel runs from the title of the gospel to John's saying about baptism with the Holy Spirit. The copyright notice attributes the Lectionary text to CCD and the psalm refrain to ICEL |

Computation and all three dated witnesses agree on the celebration, the cycle,
the Lectionary number and every reading's chapter and verses; nothing fails
closed. One citation difference stands between the readings page and the
Latin *Ordo*, and it is kept, not resolved, in the inventory below: the page's
psalm locator `9-10-11-12, 13-14` against the *Ordo*'s `9ab-10. 11-12. 13-14`,
which the page's own first strophe follows. Neither national calendar prints a
psalm citation. The printed United States Lectionary volume itself was not
inspected.

**The days around it.** The Sunday's readings, Creed and Preface do not
continue into the week; the Missal gives each Advent weekday its own
formulary, and the Tuesday and Friday of the first three weeks repeat this
Sunday's Prayer over the Offerings and Prayer after Communion (see the owner,
finding 3). The 2027 calendar gives Monday 7 December to the Memorial of Saint
Ambrose with the weekday readings, no. 181 (printed p. 11); Tuesday 8 December
to the Solemnity of the Immaculate Conception of the Blessed Virgin Mary,
patronal feast of the United States and a holyday of obligation, with its own
readings, no. 689; Wednesday 9 to Friday 11 December to the Advent weekday
(nos. 183–185), each with an optional memorial (Saint Juan Diego
Cuauhtlatoatzin, Our Lady of Loreto, Saint Damasus I); and Saturday 12 December
to the United States Feast of Our Lady of Guadalupe, no. 690A (printed p. 12).
The Tuesday weekday readings of the Second Week, no. 182, are therefore not read
in 2026. The 2027 calendar's entry for Tuesday 7 December 2027 (printed p. 46,
PDF p. 48) shows that no. 182 is Isaiah 40:1-11 with Matthew 18:12-14: the
weekday course re-reads, whole, the chapter this Sunday reads with vv. 6–8
omitted. *Praenotanda* no. 94 makes the weekday Isaiah course run in the
book's order without excluding texts also read on Sundays. Because the Sunday
begins with its Evening Prayer I, an anticipated Mass of the Sunday on Saturday
evening, 5 December, uses this same formulary and readings; it is not a Vigil
form and has no key.

## Appointed inventory

Twelve ritual places carry twelve text-bearing elements: eleven required and
one optional. Missal elements are cited to the owner, whose record holds their
printed locators, incipits and summaries; the formulary was read for this
resolution at physical PDF pp. 87–88 of the registered 2002 artifact, the
appointed Preface at p. 311 and the Advent solemn blessing at p. 370 (fresh
copy, hash matched; see the owner). Lectionary boundaries were read in four
places: the two national calendars and the readings page above, and the *Ordo
lectionum Missae*, editio typica altera (1981), no. 5, *Dominica secunda
Adventus*, Year B, read on 30 November 2026 at 150 dpi in the page image of
printed p. 6 (artifact p. 60) of the registered scan
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copy from the recorded Internet Archive location, SHA-256
`ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d`, 21,487,058
bytes, matched before reading). The same page carries Year A (no. 4), whose
Alleluia verse no. 5 takes by reference. Under *Praenotanda* no. 119 (printed
p. XLVIII, artifact p. 48, text layer) the *Ordo* gives chapters and verses after the *Nova
Vulgata*, except the psalms, adding the original-language numbering where they
differ, and vernacular editions may keep the numbering of their own approved
version; its note 123 numbers the psalms after the 1969 *Nova Vulgata*
psalter, which keeps the Vulgate psalm numbers. Psalms are cited here in the
Hebrew numbering of the United States Lectionary with the Vulgate number, which
the Latin books and the Douay–Rheims use, in parentheses.

| Order | Key | Element and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | Entrance Antiphon *Populus Sion, ecce Dominus veniet*; owner | Introductory Rites, at the entrance. The Missal cites Cf. Isaiah 30:19, 30, whose numbering is the same in the Vulgate, Hebrew and King James traditions. The owner's collation shows a free adaptation: only *Populus Sion* is from v. 19, the clause of the Lord coming to save the nations is in neither verse, the glory of his voice is from v. 30, and the gladness of heart answers to v. 29 | required |
| 2 | `collect` | Collect *Omnipotens et misericors Deus, in tui occursum Filii festinantes*; owner | Concludes the Introductory Rites. No Gloria precedes it on this Sunday. Long conclusion in the form *Qui tecum* | required |
| 3 | `first-reading` | Isaiah 40:1–5, 9–11; Lectionary no. 5 | Liturgy of the Word, first reading. One form only, in two segments. It opens with the double command to comfort God's people (v. 1) and runs through the voice in the desert, the levelled valleys and mountains, and the glory of the Lord seen by all flesh (v. 5); omits vv. 6–8 (the voice told to cry that all flesh is grass, and the word of God that stands for ever); and resumes with the herald sent up a high mountain to tell the cities of Judah *Ecce Deus vester* (v. 9), the Lord coming in strength with his reward (v. 10) and the shepherd gathering the lambs (v. 11). It ends before v. 12. The *Ordo*'s incipit is *Consolamini, consolamini populum meum*, where the Clementine has *popule meus* (see *Boundary checks*) | required |
| 4 | `responsorial-psalm` | Psalm 85 (84):9ab–10, 11–12, 13–14, response from v. 8; Lectionary no. 5 | After the first reading. Three strophes. Vv. 1–7 (v. 8 except as the response) and v. 9cd are not sung. The *Ordo* prints the locator as *Ps 84, 9ab-10. 11-12. 13-14* and the response (v. 8) as *Ostende nobis, Domine, misericordiam tuam, et salutare tuum da nobis*, which agrees with the tracked Clementine v. 8 word for word; the United States page prints the locator as `9-10-11-12, 13-14` and sings only the first two members of v. 9. Hebrew and Vulgate verse numbers coincide in this psalm, both counting the title as v. 1; the tracked King James Version, which does not number the title, is one lower | required |
| 5 | `second-reading` | 2 Peter 3:8–14; Lectionary no. 5 | Second reading. One form only. It opens with the one day and the thousand years with the Lord (v. 8), after the scoffers and the world kept for fire (vv. 3–7), and runs through the Lord's patience, the day coming like a thief, the question what manner of people they ought to be, the waiting for new heavens and a new earth, to the charge to be found spotless and at peace (v. 14). V. 15, on the Lord's longsuffering and Paul's letters, is not read. The *Ordo*'s incipit is *Unum hoc non lateat vos, carissimi*, without the Clementine's *vero* | required |
| 6 | `acclamation` | Alleluia with verse Luke 3:4, 6; Lectionary no. 5 | Before the Gospel. The *Ordo* prints it as *Ut supra, n. 4*: *Lc 3, 4. 6: Parate viam Domini, rectas facite semitas eius; videbit omnis caro salutare Dei*. Against the tracked Clementine it omits *et* at the head of v. 6 and the words of v. 5 between. The verse is Luke's own citation of Isaiah 40:3–5. Printed without `Cf.` in the *Ordo* and on the readings page | required |
| 7 | `gospel` | Mark 1:1–8; Lectionary no. 5 | Gospel. One form only. The title verse, the beginning of the gospel of Jesus Christ the Son of God (v. 1); the prophetic citation of the messenger sent ahead and the voice in the desert (vv. 2–3); John baptizing in the desert, the people of Judea and Jerusalem confessing their sins in the Jordan, his clothing and food (vv. 4–6); and his preaching of one mightier coming after him, who will baptize with the Holy Spirit (vv. 7–8). It ends before v. 9, Jesus' coming from Nazareth to be baptized. The *Ordo* opens with *Initium Evangelii Iesu Christi Filii Dei*, without an introductory formula | required |
| 8 | `prayer-over-offerings` | Prayer over the Offerings *Placare, Domine, quaesumus, nostrae precibus humilitatis et hostiis*; owner | Liturgy of the Eucharist, after the preparation of the gifts; short conclusion | required |
| 9 | `preface` | *Praefatio I de Adventu*, *De duobus adventibus Christi*; owner (the formulary's rubric *Praefatio I de Adventu, p. 518*; Order of Mass no. 33, physical p. 311) | Opens the Eucharistic Prayer. Appointed by the formulary; the Preface's own rubric assigns it to Masses of the season from the First Sunday of Advent to 16 December | required |
| 10 | `communion-antiphon` | Communion Antiphon *Ierusalem, surge et sta in excelso*, Baruch 5:5; 4:36; owner | At Communion. Printed without `Cf.`, though the owner's collation shows the verb and word order of 5:5 changed, the rest of 5:5 omitted and 4:36 recast as a relative clause. One antiphon only | required |
| 11 | `prayer-after-communion` | Prayer after Communion *Repleti cibo spiritalis alimoniae*; owner | Concludes the Communion Rite; short conclusion | required |
| 12 | `solemn-blessing` | Solemn blessing *In Adventu*, *Omnipotens et misericors Deus, cuius Unigeniti adventum*; owner (the formulary's rubric *Adhiberi potest formula benedictionis sollemnis, p. 606*; physical p. 370) | Concluding Rites, in place of the simple blessing. Three invocations, each answered *Amen*, then the Trinitarian blessing | optional |

**The acclamation's key.** Element 6 is keyed `acclamation`, as in the
edition's other leaves, not with a key beginning `gospel`. Its verse is a
saying of the evangelist quoting Isaiah, not a narrated event of the Gospel
pericope; research confirms, when it generates the chronology under
`orientation-v3`, how the key is placed.

The formulary prints no Offertory antiphon, Sequence, proper Eucharistic
Prayer insert, prayer over the people, second Communion antiphon or second
Collect. The Lectionary prints no alternative or shorter form of any reading,
no second psalm response and no second acclamation verse for Year B.

**Boundary checks made against tracked Scripture.** The Douay–Rheims
(`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`),
the Clementine Vulgate (`edition.catholic-church.vulgata-clementina.ebible-latvuc`)
and the King James Version (`edition.church-of-england.king-james-version.ebible-engkjv`)
were read at Isaiah 30:18–20, 29–31 and 40:1–12, Psalm 84 (85) whole, Baruch
4:36–37 and 5:1, 5, 9, 2 Peter 3:7–15, Mark 1:1–9, Luke 3:3–6, and, for the
Gospel's citation, Malachi 3:1, Exodus 23:20 and Matthew 11:10 (Clementine;
Malachi also King James).

- *Isaiah 40.* The three editions number the chapter alike, and the reading's
  extent is the same in all of them: vv. 1–5 and 9–11, the chapter ending at
  v. 31. The Clementine and Douay–Rheims address in v. 9 a herald who brings
  good tidings *to* Zion and Jerusalem (*tu qui evangelizas Sion*); the King
  James Version, translating the Hebrew, addresses Zion itself as the bringer
  of good tidings, as the United States text does. The *Ordo*'s incipit
  *populum meum* differs from the Clementine's vocative *popule meus*. Which
  Latin and English construals the approved texts follow, and what the *Nova
  Vulgata* reads at vv. 1 and 9, are research questions.
- *Psalm 85 (84).* The Clementine and Douay–Rheims number the title as v. 1,
  as the *Ordo* and the United States Lectionary do; the tracked psalm
  concordance gives Vulgate 84:1–14 as Hebrew 85:1–14 and English 85 (title,
  1–13). Clementine v. 9 has four members: *Audiam quid loquatur in me Dominus
  Deus*, *quoniam loquetur pacem in plebem suam*, *et super sanctos suos* and
  *et in eos qui convertuntur ad cor*; the appointment keeps the first two. The
  King James Version's corresponding verse (its 85:8) ends with a warning not
  to turn again to folly, where the Latin has those who turn to the heart.
  V. 8 is the response and v. 13 opens *Etenim*.
- *2 Peter 3.* Clementine and Douay–Rheims v. 8 opens *Unum vero hoc non
  lateat vos, carissimi*; v. 12 has *exspectantes, et properantes in adventum
  diei Domini*; v. 13 the new heavens and new earth *secundum promissa ipsius*;
  v. 14 ends *inveniri in pace*; v. 15 turns to the longsuffering of the Lord
  and to Paul. The King James numbering coincides.
- *Mark 1.* V. 1 is the title; vv. 2–3 cite a messenger sent before the face
  and the voice crying in the desert, introduced in the Clementine and
  Douay–Rheims as written *in Isaia propheta*, in the King James Version as
  written *in the prophets*. The words of v. 2 answer to Malachi 3:1 (and are
  cited in the same form at Matthew 11:10; compare Exodus 23:20), those of v. 3
  to Isaiah 40:3. That textual difference and the composite citation are
  research questions; no judgment is made here. V. 8 ends with baptism in the
  Holy Spirit; v. 9 opens Jesus' baptism. The three editions' verse numbers
  coincide.
- *Luke 3.* V. 4 introduces the citation as written in the book of the words
  of Isaiah; v. 5 has the valleys and mountains; v. 6 reads *et videbit omnis
  caro salutare Dei*, where Clementine Isaiah 40:5 has *et videbit omnis caro
  pariter quod os Domini locutum est*. The acclamation therefore carries
  Luke's form of the prophecy, not the Vulgate Isaiah's.
- *The antiphons' sources.* For the Entrance antiphon, Clementine Isaiah 30:19
  opens *Populus enim Sion habitabit in Jerusalem*, 30:29 has *laetitia
  cordis*, and 30:30 opens *Et auditam faciet Dominus gloriam vocis suae*; the
  King James 30:19 has a people dwelling in Zion at Jerusalem. For the
  Communion antiphon, Clementine Baruch 5:5 opens *Exsurge, Jerusalem, et sta
  in excelso* and 4:36 reads *Circumspice, Jerusalem, ad orientem, et vide
  jucunditatem a Deo tibi venientem*; the King James Baruch numbers both alike.
  Baruch 5:1–9 is the first reading of Year C of this Sunday (*Ordo* no. 6, read
  on the same page), not of Year B.

**Relationship classes, preliminary.** The 1981 *Praenotanda* control. No. 67
(printed p. XXXIII, artifact p. 33) describes the best harmony between the Old and New
Testament readings as one Scripture itself suggests, and says that in Advent,
Lent and Easter, seasons with their own character, the readings of each Mass
are composed in another way, while only the Sundays *per annum* have
semi-continuous apostolic and Gospel readings. No. 68 refuses a thematic
composition imposed for the convenience of preaching. No. 93 (printed p. XL,
artifact p. 40)
describes the Sundays of Advent: the Gospels of the Second and Third Sundays
concern John the Baptist; the Old Testament readings are prophecies of the
Messiah and the messianic time, chiefly from Isaiah; the apostolic readings
give exhortations and proclamations according to the season's different
characters. The Isaiah reading, the 2 Peter reading and the Gospel are
therefore each `seasonal or ritual`, chosen for Advent and for this Sunday's
character, and none is `semi-continuous`. The Gospel's own words cite Isaiah
40:3 (Mark 1:3), and the acclamation verse is Luke's citation of Isaiah
40:3–5: those are `textual observation`s about the texts themselves, which
no. 67's first sentence names as the kind of harmony Scripture suggests; the
*Ordo* does not call the first reading `officially correlated` with the Gospel
in the terms it uses for the Sundays *per annum*, and what the Lectionary
intended by the pairing is for research. Under GIRM 61–62 (United States
English, in the chapter II state read for this resolution) the psalm is
`responsorial` and the verse before the Gospel `acclamatory`. Universal Norms
39 (physical p. 67) gives Advent a double character, preparation for the
Nativity's remembrance of the first coming and direction of minds to the
second coming at the end of time; the appointed Preface's title and embolism
name the same two comings. That correspondence is a `textual observation`
about the Missal's own words. The Missal antiphons, orations, Preface and
blessing are shared by all three cycles; every connection between them and
the Year B readings is `source-grounded synthesis` or an `editorial or AI
proposal`, as the three-document profile settles for every formulary.

**The *Ordo*'s own tituli.** *Praenotanda* no. 123 (printed p. XLIX, artifact p. 49) says that a
titulus, usually taken from the words of the text, indicates the chief theme
of its reading and, where necessary, makes the link between the readings of
one Mass appear. At no. 5 (printed p. 6, page image) the *Ordo* prints three:

| Reading | Titulus | Source of the words |
| --- | --- | --- |
| Lectio I | *Parate viam Domini* | Isaiah 40:3, as in the Clementine (*Parate viam Domini, rectas facite in solitudine semitas Dei nostri*), first member only |
| Lectio II | *Novos caelos et terram novam exspectamus* | 2 Peter 3:13, recast; the Clementine has *Novos vero caelos, et novam terram secundum promissa ipsius exspectamus* |
| Evangelium | *Rectas facite semitas Domini* | Mark 1:3, recast; the Clementine has *rectas facite semitas ejus* |

These are edition-controlled evidence of what the Lectionary singles out in
each reading: the way prepared for the Lord, the waiting for new heavens and
a new earth, and the paths made straight. The first and third tituli are the
two halves of the one prophetic sentence that Mark 1:3 and the acclamation
quote, the Gospel's titulus reading *Domini* where the verse has *eius*. What
that establishes about a link between the readings is for research and the
studies; no. 123 permits a link to be shown by tituli and does not say that
these show one.

## Branches and other text-bearing parts of this Mass

No local selection was supplied for any branch, and none is inferred. The
Missal rubrics cited were read for this resolution in the registered 2002
artifact (the formulary at pp. 87–88; the Preface rubric at p. 311; the solemn
blessings at p. 370). The General Instruction loci were read in the states
listed under *General Instruction states read*.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `entrance-or-communion-chant-substitution` | GIRM 48 and 87 in the governing United States English, which give four options for each chant: the Missal antiphon, or the *Graduale Romanum* antiphon with its psalm; the antiphon and psalm of the *Graduale Simplex* for the liturgical time; a chant from another collection of psalms and antiphons approved by the Conference of Bishops or the Diocesan Bishop; or another suitable liturgical chant, likewise approved. Without singing, the Missal antiphon is recited (48) or may be recited (87) | permitted | 1, 10 | Unselected. The Missal antiphons are the studied layer. A sung substitute replaces the antiphon's text at that celebration, so no claim resting on an antiphon's wording holds where it is not used |
| `psalm-or-acclamation-chant-substitution` | GIRM 61 and 62 a in the governing United States English: when the psalm is sung, responses and psalms chosen for the times of the year may be used instead of the text corresponding to the reading; in the United States, the Responsorial Gradual of the *Graduale Romanum*, the Responsorial or Alleluia Psalm of the *Graduale Simplex*, or an approved antiphon and psalm from another collection may be sung instead; songs or hymns may not replace the Responsorial Psalm. The Alleluia verse is taken from the Lectionary or the *Graduale* (62 a). The *Ordo*'s common texts for sung psalms (nos. 173–174, printed pp. 97–98, read at artifact pp. 151–152, no. 174 also in the page image) give for Advent the common response *Veni, Domine, ad liberandum nos!* and the common psalms Psalm 25 (24):4bc–5ab, 8–9, 10 and 14 (response v. 1b) and Psalm 85 (84):9ab–10, 11–12, 13–14 (response v. 8a only, *Ostende nobis, Domine, misericordiam tuam*) | permitted | 4, 6 | Unselected. The Lectionary's psalm and verse are the studied layer. With two readings before the Gospel, GIRM 63 does not apply. The second common Advent psalm has exactly this Sunday's verses with a shorter response; the first, or the common response, replaces the appointed psalm or refrain wherever it is sung |
| `offertory-chant` | GIRM 74 in the governing United States English: the Offertory chant accompanies the procession with the gifts at least until they are placed on the altar, follows the norms for the Entrance chant (no. 48), and may accompany the rite even without a procession | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon; that silence does not mean the rite has no chant |
| `sprinkling-rite` | GIRM 51 (United States English): from time to time on Sundays, especially in Easter Time, the blessing and sprinkling of water may take place instead of the customary Penitential Act, as a reminder of Baptism | ritual substitution | Introductory Rites | Unselected; it brings its own texts and adds no proper of this formulary. Advent is not excluded by the rule |
| `eucharistic-prayer-with-appointed-preface` | The formulary's rubric appoints Preface I of Advent; GIRM 364 and 365 a–c (United States English). Prayer I may always be used and is called especially suited to Sundays unless Prayer III is preferred for pastoral reasons (365 a); Prayer II, though it has its own Preface, may be used with other Prefaces (365 b); Prayer III may be said with any Preface and is preferred on Sundays and festive days (365 c) | permitted | 9 and the Eucharistic Prayer | Unselected. The Preface is fixed; the Eucharistic Prayer said with it is a choice among I, II and III. If Prayer II is used with its own Preface rather than Preface I of Advent, element 9 is not said, so that combination is recorded here and not assumed |
| `eucharistic-prayer-iv-with-preface` | GIRM 365 d (United States English): Prayer IV has an invariable Preface and may be used when a Mass has no Preface of its own and on Sundays in Ordinary Time | not applicable | 9 and the Eucharistic Prayer | This Mass has an appointed Preface and is not a Sunday in Ordinary Time, so neither condition of 365 d is met. Recorded as excluded on the governing text's own terms |
| `ritual-or-various-needs-mass` | GIRM 372 (United States English): Ritual Masses are prohibited on the Sundays of Advent; 374: a Mass for graver need or pastoral advantage, at the direction or with the permission of the Diocesan Bishop, may be celebrated on any day except, among others, the Sundays of Advent; both read in the chapter VIII state below | not applicable | whole Mass | Excluded on this date by the governing text. No replacement formulary applies |
| `concluding-blessing-form` | The formulary's rubric (*Adhiberi potest formula benedictionis sollemnis, p. 606*) and the section rubric of the solemn blessings (p. 370), which makes them usable at the priest's discretion at the end of Mass | permitted | 12 | Unselected. Where no solemn blessing is used, element 12 is not said and the simple blessing of the Order of Mass is given. The Advent blessing is the one the formulary names; the use of another solemn blessing or a prayer over the people is not resolved here |
| `local-proper-calendar` | Universal Norms 5, 59 and 60: a proper solemnity of a particular calendar stands at place 4 of the table, below the Sundays of Advent at place 2; a solemnity falling on an Advent Sunday is transferred to the Monday | not applicable | whole Mass | No local celebration displaces this Sunday. A local solemnity on 6 December moves to Monday 7 December, where it meets the Memorial of Saint Ambrose; that further case belongs to a local resolution and is not made here |
| `advent-wreath` | *Book of Blessings* nos. 1509–1513, read in a Catholic Culture transcription of the 1989 United States edition (see *Sources read*); the printed ritual book was not read | not applicable | Introductory Rites (before Mass or before the Collect) | No. 1509 places the blessing of an Advent wreath on the First Sunday of Advent or the evening before; no. 1513 says that on the Second and later Sundays, when the wreath is used in church, its candles are lit before Mass or immediately before the Collect with no added rites or prayers. Nothing in the Missal formulary or the General Instruction read here mentions it. The lighting adds no text to this Mass |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | Omitted by the formulary's rubric *Non dicitur Gloria in excelsis*; GIRM 53 (United States English) has the Gloria on Sundays outside Advent and Lent | omitted |
| Creed | Said by the formulary's rubric *Dicitur Credo*; GIRM 68 has the Creed on Sundays | required |
| Homily; Universal Prayer | Authored or locally composed; no appointed text. On Sundays a homily is required at every Mass with the people (GIRM 66) | not applicable |
| Optional memorial of Saint Nicholas, Bishop | Inscribed on 6 December in the General Calendar; omitted in 2026 under Universal Norms 60. No Collect, commemoration or reading of it enters this Mass; GIRM 355 concerns weekdays only | omitted |
| Sequence; proper Eucharistic Prayer insert | None appointed | not applicable |

## General Instruction states read

The United States English General Instruction governs every branch row above
that cites it. Direct requests to the publisher's chapter pages for chapters
II, VII and VIII on 30 November 2026, with browser request headers, were each
answered HTTP 403 with a 15,748-byte challenge page (SHA-256 `d6cf7ce7…`); no
attempt was made to defeat it. Each chapter was read instead in the Internet
Archive capture of its official URL that the source library already
registers, fetched in original-bytes form (`id_`). All three are
byte-identical to registered states.

| Chapter | State read for this resolution | Loci verified |
| --- | --- | --- |
| II, *The Structure of the Mass, Its Elements, and Its Parts* | `artifact.catholic-church.institutio-generalis-missalis-romani.english-us-2011-emended-2021.usccb-chapter-ii-wayback-2026-10-15-b6bc5b79`: capture timestamp `20261015002800`, gzip-encoded transfer 31,013 bytes, decoded HTML 108,769 bytes, SHA-256 `b6bc5b799ad6ddee1c64270dbf3f122706ddbaa1ab94e8daa1f0eb324b15d6eb` | Nos. 48, 51, 53, 61, 62, 63, 66, 68, 74 and 87 |
| VII, *The Choice of the Mass and Its Parts* | `…usccb-chapter-vii-wayback-2026-06-13-e973bb8f`: capture timestamp `20260613160611`, decoded HTML 58,095 bytes, SHA-256 `e973bb8ffe42f31b3eb4addba2acff9d7b9ef38406536a6667b8692b60d77631` | Nos. 355, 364 and 365 a–d |
| VIII, *Masses and Prayers for Various Needs and Occasions and Masses for the Dead* | `…usccb-chapter-viii-wayback-2026-06-18-dbdf98d9`: capture timestamp `20260618180311`, decoded HTML 53,258 bytes, SHA-256 `dbdf98d997624444d08d4d3533fa085138de5dafb357e79a70cd82e32dce32aa` | Nos. 372–376 |

The captures are a third party's copies of the official pages: they show what
the official page said on the capture dates, not what it says on 30 November
2026. Nothing the documents state from these chapters should go beyond the
loci listed, and the documents should date the reading, for example: chapter
II read in an Internet Archive capture of its official page made on 15 October
2026, chapters VII and VIII in captures made on 13 and 18 June 2026, because
the publisher's site refused direct requests on 30 November 2026. Where the
Latin typical rules exist they were read in the 2002 Missal and agree with
the rows above (the formulary's Gloria, Creed, Preface and blessing rubrics;
Universal Norms 5, 59 and 60).

## Lawful study-text routes

- **Scripture: the three readings, the psalm, the acclamation verse, and the
  scriptural sources of both antiphons.** The Douay–Rheims (Challoner) as
  registered above; `…american-1899-ebible` is the other registered Douay
  printing. It is a study translation in Vulgate numbering and is not the
  proclaimed text; the standing notice of
  `guidance/liturgy/postconciliar-propers.md` is mandatory. Isaiah 40, 2 Peter
  3, Mark 1, Luke 3 and Baruch need no double numbering; the psalm is cited
  Psalm 85 (84). The partial psalm verse (v. 9ab) must be shown as partial,
  with vv. 9c–d marked as context, never silently trimmed or extended. The
  omitted Isaiah 40:6–8 is marked as an omission. The psalm's title, which
  stands as v. 1 in the Douay–Rheims, is not part of the first strophe. Where
  the Douay–Rheims construes Isaiah 40:9 differently from the Hebrew and the
  approved English (see *Boundary checks*), the study says so at that verse
  rather than letting the study translation stand for the proclaimed sense.
- **Adapted texts.** Both antiphons are adaptations: the Entrance antiphon
  marked *Cf.*, the Communion antiphon unmarked but rearranged. The
  acclamation verse is Luke's form of Isaiah, abridged; the *Ordo*'s second and
  third tituli are recast extracts. Douay–Rheims verses may stand beside each
  as its identified scriptural source, labelled as such and with the
  departures stated, never as the adapted text itself. English must never be
  composed to stand for any of them.
- **Latin comparison text.** The Clementine Vulgate as registered above,
  public domain, for verse boundaries and for comparing the antiphons, the
  response and the acclamation verse. It is not the Missal's or the
  Lectionary's Latin.
- **Orations, Preface and blessing.** Latin incipit and an original description
  of what each asks or proclaims, cited to the owner. No rendering of the
  project's own, and no paraphrase close enough to reconstruct the approved
  English.
- **Approved English.** Not reproduced in any of the three PDFs. The rights
  records that control it are `guidance/liturgical-text-publication-policy.md`
  and the `advent-2` rows of `src/sources/inventories/postconciliar-proper-translations-v1.toml`
  and `postconciliar-proper-latin-provenance-v1.toml`, read as leads only. The
  General Instruction, the readings page and the *Book of Blessings*
  transcription are described, not transcribed, beyond the short Latin
  rubrics quoted above from the 2002 Missal.

## Sources read for this resolution

The existing source library was read before anything was fetched: the artifact
records of both national calendars, the 2002 Missal, the 2008 *Notitiae*
variation list, the ICEL antiphon excerpt, the 1981 *Ordo*, the registered
General Instruction states (chapters II, VII and VIII), the daily-readings
editions (none for this date), the *De benedictionibus* transcription
records, the passage records named in the owner's finding 4, the edition
registry, the stable registry, the Makefile edges, the finding-aid index and
the `advent-2` rows of the translations and Latin-provenance inventories.
Six registered artifacts whose bytes the repository identifies but does not
hold were fetched again, whole, from their recorded locations into ignored
scratch space and matched to their registered hashes before reading: the two
national calendars, the 2002 Missal, the 1981 *Ordo*, the *Notitiae* issue and
the ICEL excerpt. The readings page was fetched directly and gave an
unregistered state. The General Instruction chapters were refused directly
and read in the three registered captures. The *Book of Blessings* order for
the Advent wreath was read in the Catholic Culture transcription at
`https://www.catholicculture.org/culture/liturgicalyear/prayers/view.cfm?id=729`,
fetched directly on 30 November 2026 (HTTP 200, 58,055 bytes, SHA-256
`86d3bcd2e72fd63752044081ef09ec4d921ecec7860ff780ccee8628c55c077f`); that state
matches neither registered state of the page (`…advent-wreath-html-25cf5943`,
`…advent-wreath-html-6be75b4e`) and was unregistered when this record was
written. Only nos. 1509–1518 were read. The tracked Douay–Rheims, Clementine
and King James editions were read at the loci listed. Nothing fetched is
retained in the repository; protected English is described, not transcribed.
No printing of the United States English altar book was read.

## Remaining verification for research

- **Register and bind what was read here.** The readings-page state of 30
  November 2026 (`7c08338f…`) and the *Book of Blessings* transcription state
  (`86d3bcd2…`) need registration from this stage's receipts, or the
  documents must not rely on them. Bind the Missal (pp. 64–65, 67–68, 70–71,
  81, 84, 87–88, 311 and 370), the *Ordo* (no. 5 with no. 4's Alleluia,
  *Praenotanda* nos. 67–68, 93–94, 119 and 123, nos. 173–174), both national
  calendars (2026 printed p. 45; 2027 printed pp. 5, 7, 11, 12 and 46), the
  three General Instruction states, the *Notitiae* page and the ICEL excerpt
  in `research/source-bindings.toml` with these loci.
- **Isaiah 40:1 and 40:9.** Compare the *Nova Vulgata* at Isaiah 40:1–11,
  which no tracked edition witnesses, with the *Ordo*'s incipit (*populum
  meum*) and with the Clementine's construal of v. 9; establish from an
  edition-identified witness how the approved United States Lectionary
  renders v. 9 before the documents say more than the readings page shows.
- **Psalm 85 (84):9.** Record how the printed Lectionary states the psalm's
  locator against the verses sung (the page's `9-10-11-12` against the
  *Ordo*'s `9ab-10`), and how v. 9's last member stands in the Hebrew, the
  Vulgate and the *Nova Vulgata* psalter.
- **Mark 1:2–3.** The composite citation (Malachi 3:1 with Isaiah 40:3) and the
  textual difference between *in Isaia propheta* and *in the prophets* belong
  to the passage-level research of the Gospel, as does the title verse's *Filii
  Dei*; no edition-level claim is made here.
- **The owner's open questions.** Through the owner: the antiphons' wording
  against the *Nova Vulgata* and any older Latin source; the inventories'
  leads for the Collect and the Prayer over the Offerings in the Old Gelasian
  and for the Prayer after Communion in the Hadrianum, checked against their
  witnesses; the antecedents of the Preface and the blessing; the repetition
  of the Sunday's Prayer over the Offerings and Prayer after Communion on
  Advent weekdays; collation of a named United States altar-book printing,
  including the English rubric for the Preface; passage records for the pages
  read.
- **Chronology under `orientation-v3`.** Write `research/chronology-inputs.toml`
  against the twelve keys above, in order, with the owner as `shared_owner`,
  and generate the annotations and `research/chronology-table.tex` through
  `tools/tpt proper-chronology annotations --presentation orientation-v3`.
  Numbering notes for the inputs: the psalm is Hebrew Psalm 85, the *Ordo*'s
  Psalm 84, with v. 9 partial (9ab) and the King James numbering one lower;
  the Entrance antiphon is an adaptation of Isaiah 30:19, 30 (with an echo of
  30:29 recorded by the owner); the Communion antiphon is Baruch 5:5 and 4:36,
  in that order; the acclamation is Luke 3:4, 6. The Preface, the orations and
  the blessing are not Scripture. No biblical date is asserted in this record.
- **Instance and leaf audit.** Write `instance/manifest.md`, whose ordered
  inventory rows the chronology adapter reads, and `propers/verified.md` in
  line with this record: the keys and order above, the branch IDs, the
  witnesses actually read and their states, and the psalm-locator difference
  kept open.
- **Dependencies.** `research/review-dependencies.toml` declares the external
  owners relied on: the Second Sunday of Advent owner and the edition registry
  records (`README.md`, `formula-dispositions.md`, `occurrences-2026.md`). The
  authorities adopted here are the USCCB 2026 and 2027 calendar artifacts; the
  readings page for the date as witnessed above; the 2002 Missal artifact with
  this formulary, its Preface and blessing, the *Normae universales* and
  General Calendar printed in it; the United States English GIRM, chapters II,
  VII and VIII, in the states listed above; the 2008 variation list in
  *Notitiae* 44 and the ICEL antiphon excerpt, through the owner; the 1981
  *Ordo lectionum Missae* scan, including *Praenotanda* nos. 67–68, 93–94, 119
  and 123 and nos. 4–5 and 173–174; the *Book of Blessings* transcription for
  the `advent-wreath` row; the Douay–Rheims, Clementine and King James
  editions as read; and, as computation inputs only,
  `src/sources/calendars/postconciliar/propers.yaml` and `rubrics.yaml`.
