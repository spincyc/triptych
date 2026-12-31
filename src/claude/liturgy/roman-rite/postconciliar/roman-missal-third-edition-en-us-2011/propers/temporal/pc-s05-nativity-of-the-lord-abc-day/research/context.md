# Celebration context and complete appointed inventory

Resolved for this Claude postconciliar leaf on 23 December 2026 by Claude Opus
5.6 (`claude-opus-5-6`), in run `3bc815e717e2b6c9` of `proper-study` v24, and
checked again on 30 December 2026 by the same model in run `733b18d881ec677a` of
v26.

Every authority named here was read for this Mass, the Mass during the Day on
the Nativity of the Lord. No other provider's leaf, shared owner, production
record or release record was opened, and nothing here comes from the 1962
calendar, Missal or propers. This record settles what is studied. Research
collates the sources and may correct it from evidence.

**What was read.** On both dates fresh copies of the 2002 Missal, the 1981
*Ordo*, the *Notitiae* issue, the ICEL excerpt, the United States altar book,
both national calendars, four *Nova Vulgata* books, canons 1244–1253 and General
Instruction chapters II, VII and VIII matched their registered hashes before
reading. The tracked Clementine, Douay–Rheims and King James verses were read in
the repository.

**What was not read.** The wording of the United States Lectionary. The printed
volume was not inspected, and the bishops' live readings page for this Mass
refused the request (HTTP 403). The readings, their boundaries and the number
rest on the national calendars and the *Ordo*; the psalm, its response and the
Alleluia verse rest on the *Ordo* alone.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-day`; calendar family `postconciliar`, path family `temporal` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S05`, Nativity of the Lord; keys `PC-S05-ABC-VIGIL`, `PC-S05-ABC-NIGHT`, `PC-S05-ABC-DAWN`, `PC-S05-ABC-DAY` for Lectionary nos. 13, 14, 15, 16 |
| Formula key and slug | `PC-S05-ABC-DAY`; the slug is the stem plus `-abc` (verified common coverage) and `-day` (the appointed form). The Gospel's longer and shorter forms are a branch inside this one target, not a second formula key; as elements they are keyed `gospel-long` and `gospel-short` |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md) and [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S05-ABC-DAY` in each, added on 23 December 2026. Adopted as the stable registry lists it |
| Canonical Missal owner | [Nativity of the Lord](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md), at the registry-fixed path. It owns the three Prefaces, the *Communicantes*, the solemn blessing and the calendar norms, which it collates and this record cites. It locates the formulary *Ad Missam in die* and does not collate it. That collation is in this leaf's [composition audit](../propers/verified.md), under *The Day formulary* |
| Build edge | Declared by discovery. The Makefile asks the registered-target resolver for each postconciliar leaf's owner and makes that owner a prerequisite of the study, `-synthesis` and `-homily` PDFs. On 23 December 2026 `registered_target` returned `temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md` for this leaf, which is the owner above. No Makefile change is needed |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America*, English, implemented 27 November 2011; Latin base *Missale Romanum*, editio typica tertia (2002), in its *reimpressio emendata* (2008). The United States book was read in a registered third-party file whose title and approval pages are those of the 2011 edition but whose publisher and transmission are unauthenticated |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition, Volume I, no. 16; based on the *Ordo lectionum Missae*, editio typica altera (1981), as emended (2027 calendar, printed p. 5) |
| Other controlling books | *General Instruction of the Roman Missal*, United States English edition, in the states listed below and in the altar book, and its Latin in the 2002 Missal; *Normae universales* and *Calendarium Romanum generale* in the Latin of the 2002 Missal and the English of the altar book; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and for 2027; the *Code of Canon Law*, for the obligation and the Friday abstinence only |
| Territory | Dioceses of the United States of America, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, and none is applied. The 2027 calendar's note 4 (printed p. 6) keeps Christmas a holyday of obligation in the State of Hawaii as well |
| Language | The approved United States English governs the celebration. This production is not to print it or paraphrase it closely: Scripture appears in the public-domain Douay–Rheims (Challoner) as a study translation; orations, Prefaces, *Communicantes* and blessing by Latin incipit and description. The approved English of the Missal was read, for comparison only, and is not retained |
| Publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 16 December 2026 by `guidance/liturgy/propers-production-plan.md` and extended to publication on 23 December 2026, once a set is accepted, its record archived and the deployment checks pass. The plan's reference-only scope authorizes no target, so this leaf is not reference-only |
| Requested study cycle | `ABC`, stated by the identity: one target covers Years A, B and C |
| Cycle appointed on the date | Year B. 25 December 2026 falls in the liturgical year that began on 29 November 2026; the 2027 calendar's table (printed p. 5) gives Year B from that Sunday to 21 November 2027. The requested coverage and the appointed cycle do not conflict: the manifest records `ABC` coverage and the actual cycle B |
| Homily audience | Adult parish assembly |

**Cycle.** The *Ordo* prints no. 16 once, with no division by year (printed
p. 12, artifact p. 66). The national calendars give the same Day readings and
number for Thursday 25 December 2025, in Year A (2026 calendar printed p. 13),
for Friday 25 December 2026, in Year B (2026 calendar printed p. 47; 2027
calendar printed p. 13), and for Saturday 25 December 2027, in Year C (2027
calendar printed p. 48). The Missal prints one Day formulary for every year.
Direct collation therefore supports the registry's `ABC` coverage.

The finding-aid index `src/sources/calendars/postconciliar/propers.yaml`
carries this Mass as the `day` form of `nativity`. Its readings, psalm verses,
Gospel forms and Alleluia text agree with the *Ordo* read below. Four of its
statements are not followed here. It cites Isaiah 9:5 and Psalm 98:3 for the
antiphons without the Missal's *Cf.* It holds Preface I and permits II and III,
where the Missal prefers none of the three. The longer Gospel's `basis` calls
that form the shorter one. A mass-level note still says that the antiphons were
not read, while the dated notes on them say that their Latin was admitted. The
index is a lead; this record controls.

## Occurrence on 25 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-25 --json` returns two candidates, `nativity` and
`nativity-lord`, unranked; Sunday cycle B, weekday cycle I, liturgical year
2027, nothing unresolved. They are one celebration carried in two of the tool's
lists. `tools/tpt calendar-rubrics day` for the United States on the same date
answers that the Nativity of the Lord is said.

**Precedence.** Read in the Latin of the 2002 Missal artifact and in the
English of the altar book (printed pp. 110, 111, 113, 119 and 132), which
agrees. *Normae universales* no. 34 (physical p. 67) says that on the day of the
Nativity Mass may be celebrated three times, by the ancient Roman tradition: in
the night, at dawn and during the day. No. 59 (p. 70) puts the Nativity at place
2 of the table of liturgical days. The *Calendarium Romanum generale* (p. 81)
inscribes *In Nativitate Domini*, *Sollemnitas*, on 25 December. Nothing
displaces it, and nothing is commemorated.

**Dated official witnesses.**

| Witness | Identity and check (23 and 30 December 2026) | What it states |
| --- | --- | --- |
| USCCB *Liturgical Calendar* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; SHA-256 `d7997b57de96fdbf6433af917a65597b108c720c930f3c39356bf0f5058074ce` and 662,348 bytes matched. Restricted; not retained | Printed p. 13 (PDF p. 15): 25 December, Friday, THE NATIVITY OF THE LORD (Christmas), white, Solemnity, [Holyday of Obligation]; *Day:* Is 52:7-10/Heb 1:1-6/Jn 1:1-18 or 1:1-5, 9-14 (16); proper psalms for the Hours. Printed p. 5: Year B from 29 November 2026. Printed p. 48: the same Day line for 25 December 2027, in Year C |
| USCCB *Liturgical Calendar* 2026 | `…2026.usccb-pdf-4bd9add0`; SHA-256 `4bd9add07512396a2323aa977bc4816a5fad6348262e12740bcee97c77372d02` and 839,777 bytes matched. Restricted; not retained | Printed p. 47 (PDF p. 49): the same entry for 25 December 2026. Printed p. 13: the same Day line for 25 December 2025, in Year A |

Computation and the calendars agree on the celebration, and the calendars and
*Ordo* no. 16 agree on the number, the boundaries of the three readings and the
two Gospel forms. Nothing fails closed. The calendars print neither the psalm
nor the Alleluia verse. The 2027 calendar warns (note 1, printed p. 6) that
United States citations may differ slightly from the *Ordo*'s because the verses
are numbered differently, so the psalm's verses are given here as the *Ordo*
numbers them.

**Obligation and abstinence.** Both calendars mark the Nativity a holyday of
obligation, and can. 1246 §1 lists it. The day is a Friday in 2026; can. 1251
lifts the Friday abstinence when a solemnity falls on a Friday. Neither point is
a liturgical text.

**The days around it.** Thursday 24 December has its Advent weekday Mass in the
morning (no. 200) and the Vigil Mass of the Nativity in the evening (no. 13).
The Masses during the Night and at Dawn (nos. 14 and 15) are the other Masses of
25 December and separate targets. Saturday 26 December is Saint Stephen (no.
696), and Sunday 27 December the Holy Family (no. 17). Thursday 31 December (no.
204) reads John 1:1–18 again and has the same Entrance antiphon.

## Appointed inventory

Thirteen ritual places carry fourteen keyed text-bearing elements. Eleven
places are required, the Preface among them with three appointed alternatives.
Place 7, the Gospel, has two appointed forms, keyed separately as `gospel-long`
and `gospel-short` (7a and 7b), of which one is proclaimed. One place is
conditional and one optional.

Lectionary boundaries were read in the witnesses above and in the *Ordo
lectionum Missae* (1981), no. 16, printed p. 12, artifact p. 66, in the page
image, of
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(SHA-256 `ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d`,
21,487,058 bytes, matched). The *Ordo* numbers the psalm 97, as the Vulgate
does; the altar book, citing it for the Communion antiphon, numbers it 98 (97).
In the texts read here its verse numbers are the same under either number.

| Order | Key | Element and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Puer natus est nobis*, Cf. Isaiah 9:5 (9:6 in the Vulgate, Douay–Rheims and King James numbering); [audit](../propers/verified.md), finding 1 | Introductory Rites. An adaptation of the verse, ending with one title, *magni consilii Angelus*, where the Bibles have a series of names. The 2002 printing gives *Is 9, 6*; the 2008 list corrects it to *Cf. Is 9,5*, which controls | required |
| 2 | `collect` | *Deus, qui humanae substantiae dignitatem*; audit | Concludes the Introductory Rites, after the Gloria. It sets the making of human nature beside its remaking, the greater marvel, and asks for fellowship in the godhead of the one who took his portion of what we are. Conclusion *Qui tecum* | required |
| 3 | `first-reading` | Isaiah 52:7–10; no. 16 | First reading, one form. The feet of the messenger who tells Zion that her God reigns (v. 7); the watchmen's voices, who see eye to eye (v. 8); the call to the deserts, or waste places, of Jerusalem to rejoice, for the Lord has comforted his people (v. 9); his holy arm before all the nations, and the ends of the earth that will see his salvation (v. 10). Not read: the summons to Zion to awake and the people taken away for nothing (vv. 1–6); the call to depart and the Lord who goes before and behind (vv. 11–12); the servant who is exalted and disfigured (from v. 13). *Ordo* titulus: *Videbunt omnes fines terrae salutare Dei nostri* (v. 10) | required |
| 4 | `responsorial-psalm` | Psalm 98 (97):1, 2–3ab, 3cd–4, 5–6, response v. 3c; no. 16 | After the first reading. Four strophes: a new song for the Lord's wonders and the salvation his right hand has wrought (v. 1); his salvation made known, his mercy and truth remembered toward Israel (vv. 2–3ab); the ends of the earth have seen it, and all the earth is to sing (vv. 3cd–4); harp, trumpets and horn before the king (vv. 5–6). Not sung: the title, counted within v. 1; the sea, the rivers and the mountains, and the Lord who comes to judge the earth (vv. 7–9). Response: *Viderunt omnes termini terrae salutare Dei nostri*. V. 3cd is both the response's source and the first line of the third strophe | required |
| 5 | `second-reading` | Hebrews 1:1–6; no. 16 | Second reading, one form. God spoke of old by the prophets in many ways and in these last days by a Son (vv. 1–2), heir of all things, through whom he made the world; the brightness of his glory, upholding all things, who made purification of sins and sat at the right hand on high (v. 3), so much better than the angels as his name excels theirs (v. 4); two citations on the Son, Psalm 2:7 and 2 Samuel 7:14 (v. 5), and a third bidding the angels adore him when the firstborn is brought into the world (v. 6). Not read: the angels as ministers (v. 7), the Son's throne for ever (v. 8) and the rest of the chain. The *Ordo*'s *Praenotanda* no. 122 e have the letter announced with no mention of Paul. *Ordo* titulus: *Locutus est nobis Deus in Filio* (cf. v. 2) | required |
| 6 | `acclamation` | Alleluia with *Dies sanctificatus illuxit nobis: venite, gentes, et adorate Dominum: quia hodie descendit lux magna super terram*; no. 16 | Before the Gospel. It says three things: the day itself, being holy, has given light (*illuxit*); the Gentiles are summoned to adore; and the reason is the descent (*descendit*) of *lux magna* upon the earth, *hodie*. The *Ordo* prints it with no scriptural citation. It is treated as a composed text; its sources are a research question | required |
| 7a | `gospel-long` | John 1:1–18, longer form (*longior*); no. 16 | Gospel, longer form, printed first. The Word with God, through whom all was made, life and light (vv. 1–5); John sent as a witness, who was not the light (vv. 6–8); the true light, his own who did not receive him, and those who did, born of God (vv. 9–13); the Word made flesh, and his glory seen (v. 14); John's cry (v. 15); grace received from his fullness, Moses who gave the Law set beside Jesus Christ (vv. 16–17); no one has seen God, whom the Only Begotten has made known (v. 18). Not read: John's answer to the priests and Levites (from v. 19) | appointed alternative (branch `gospel-longer-or-shorter`) |
| 7b | `gospel-short` | John 1:1–5, 9–14, shorter form (*brevior*); no. 16 | Gospel, shorter form, printed after *vel*. It leaves out John the Baptist altogether (vv. 6–8 and 15), and with him the fullness, Moses and the God whom no one has seen (vv. 16–18). The light in the darkness (v. 5) runs straight on to the true light (v. 9), and the reading ends with the Word made flesh and his glory (v. 14) | appointed alternative (branch `gospel-longer-or-shorter`) |
| 8 | `prayer-over-offerings` | *Oblatio tibi sit, Domine, hodiernae sollemnitatis accepta*; audit | Liturgy of the Eucharist. Asks that the day's offering be welcome to God, and names two gifts bound up with it: our reconciliation brought to its completion, and the whole of divine worship placed in our hands. Short conclusion | required |
| 9 | `preface` | Preface of the Nativity of the Lord, I, II or III; owner | Opens the Eucharistic Prayer. The Latin formulary names *Praefatio de Nativitate* without a number; the altar book names all three for this Mass (printed p. 175). I, *De Christo luce*; II, *De restauratione universa in Incarnatione*; III, *De commercio in Incarnatione Verbi* | required; the three are appointed alternatives |
| 10 | `communicantes` | Proper *Communicantes* of Eucharistic Prayer I, *In Nativitate Domini et per octavam*; owner | Within the Roman Canon only. At this Mass it takes the day form, *diem sacratissimum … quo*: the rubric after each Nativity Preface gives the night form to the Vigil and the Mass during the Night, and the day form from then through the Octave Day | conditional |
| 11 | `communion-antiphon` | *Viderunt omnes fines terrae salutare Dei nostri*, Cf. Psalm 98 (97):3; audit, finding 2 | At Communion. One antiphon, the second half of the verse. It has *fines* where the Clementine and the *Nova Vulgata* have *termini*; Augustine and Cassiodorus read the psalm with *fines* (corrected by research, 30 December 2026). Isaiah 52:10 is like it in wording | required |
| 12 | `prayer-after-communion` | *Praesta, misericors Deus, ut natus hodie Salvator mundi*; audit | Concludes the Communion Rite. The Saviour born on this day is the origin of our own birth from God; the prayer asks that he also bestow on us a life that cannot die. Printed conclusion *Qui vivit et regnat in saecula saeculorum* | required |
| 13 | `solemn-blessing` | *In Nativitate Domini*, *Deus infinitae bonitatis*; owner | Concluding Rites, in place of the simple blessing. Three invocations, each answered *Amen*. The text prints *hanc noctem (diem) sacratissimam*. At a Mass said by day on 25 December the word that fits is *diem*, though no rubric in either book assigns it | optional |

The formulary prints no Offertory antiphon, Sequence, proper *Hanc igitur*,
prayer over the people, second Collect or second antiphon in either place. No.
16 prints one form of each reading except the Gospel, and no second response or
second verse.

**Boundary checks.** The tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`), Douay–Rheims
(`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`)
and King James Version
(`edition.church-of-england.king-james-version.ebible-engkjv`) were read at
Isaiah 9:1–7 and 52:6–12, Psalm 97 (98):1–9, Hebrews 1:1–8 and John 1:1–18. The
*Nova Vulgata* on the Holy See's site was read at the same places. These
differences bear on what may be said.

- *Isaiah 9.* The Clementine, Douay–Rheims and King James Version number the
  verse 9:6; the *Nova Vulgata*, the Missal's 2008 list and the altar book
  number it 9:5. Give both numbers wherever the verse is cited.
- *Isaiah 52:7–8.* The Clementine has *Regnabit Deus tuus*, "Thy God shall
  reign"; the *Nova Vulgata* has *Regnavit*, a reign already begun, and the King
  James Version "reigneth". In v. 8 the Clementine has *cum converterit Dominus
  Sion*, "when the Lord shall convert Sion"; the *Nova Vulgata* has *cum redierit
  Dominus ad Sion*, the Lord coming back to Zion; the King James Version has the
  Lord bringing Zion back.
- *Isaiah 52:9–10.* Both Latin texts have *deserta*, the Douay–Rheims
  "deserts"; the King James Version has "waste places". In v. 10 the Clementine
  has *Paravit*, "hath prepared his holy arm"; the *Nova Vulgata* has *Nudavit*,
  and the King James Version also has the arm bared.
- *Psalm 98 (97).* The response is in the past, "have seen", where Isaiah's
  line is in the future. In v. 4 the Clementine has *cantate, et exsultate*, the
  *Nova Vulgata* *erumpite, exsultate*.
- *Hebrews 1:3.* The Clementine has *purgationem peccatorum faciens, sedet*,
  "making purgation of sins, sitteth"; the *Nova Vulgata* has *purgatione
  peccatorum facta, consedit*: the purification first, then the sitting down. The
  King James Version has the second sense.
- *Hebrews 1:6.* "Again" may go with the bringing-in (the Clementine, *Et cum
  iterum introducit*; the *Nova Vulgata*, *Cum autem iterum introducit*) or with
  the citing of one more text (the Douay–Rheims, "And again, when he bringeth
  in", and the King James Version). An argument about a second coming that rests
  on the word must say so.
- *John 1:3–5.* All four end v. 3 with *quod factum est*, "that was made", and in
  v. 5 the Latin has *non comprehenderunt*, the Douay–Rheims "did not comprehend
  it". Whether the last words of v. 3 belong to v. 4, and what the verb of v. 5
  means, are questions about the Greek, compared in
  [`research/scope.md`](scope.md), section 2.2.
- *John 1:9.* The Clementine and both English versions have every man coming into
  the world (*venientem in hunc mundum*); in the *Nova Vulgata* (*veniens in
  mundum*) it is the light that comes.
- *John 1:13 and 18.* In v. 13 the Latin has the plural *ex sanguinibus*, the
  English versions "of blood". In v. 18 the Clementine has *unigenitus Filius*,
  "the only begotten Son"; the *Nova Vulgata* has *unigenitus Deus*. V. 18 is
  heard only in the longer form.

**Relationship classes, preliminary.** No. 95 of the *Ordo*'s *Praenotanda*
(artifact p. 40, page image) says that for the Vigil and the three Masses of the
Nativity the readings, prophetic and other, are chosen from the Roman tradition
(*e traditione Romana*). The three readings are therefore `seasonal or ritual`,
and belong to no semi-continuous course. The psalm is `responsorial` and the
verse `acclamatory` (GIRM 61–62). No. 123 (artifact p. 49, page image) says that
a titulus shows the reading's chief theme and, where necessary, the link between
the readings of one Mass. These are `textual observation`s, for research to test:

- Isaiah 52:10 and Psalm 98 (97):3 say nearly the same thing, the first
  *videbunt*, the second *viderunt*. In the tracked Clementine *salutare Dei
  nostri* stands in these two verses only. The first reading's titulus, the
  psalm's response and the Communion antiphon each carry the line.
- Hebrews 1:1–3 and John 1:1–3 both speak of one through whom God made all
  things: the Son by whom he has spoken, and the Word.
- *Hodie* stands in the Alleluia verse, the Prayer after Communion and Preface
  III, *hodiernae* in the Prayer over the Offerings, and *hodie genui te* in the
  psalm verse that Hebrews 1:5 quotes.
- The Alleluia verse's great light comes just before a Gospel of light in the
  darkness (John 1:4–5, 9).
- The Prayer after Communion's *divinae generationis* and John 1:12–13 both speak
  of being born of God; the Collect's exchange and John 1:14 both speak of the
  Son's taking what is ours.

The Missal's texts are the same in every year. Any argument joining them to the
readings is `source-grounded synthesis` or an `editorial or AI proposal` unless
research documents it.

**The *Ordo*'s tituli.** No. 16 prints each in guillemets, with one for both
forms of the Gospel:

| Reading | Titulus | Source of the words |
| --- | --- | --- |
| Lectio I | *Videbunt omnes fines terrae salutare Dei nostri* | Isaiah 52:10 |
| Lectio II | *Locutus est nobis Deus in Filio* | Hebrews 1:2, with *Deus* supplied from v. 1 |
| Evangelium (both forms) | *Verbum caro factum est, et habitavit in nobis* | John 1:14 |

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. General Instruction loci
are from the United States English, in the states listed below, except where
the Latin of the 2002 Missal is named.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `gospel-longer-or-shorter` | *Ordo* no. 16, *longior* / *brevior*; "or" in both national calendars | appointed alternative | 7 | Unselected. John 1:1–18 or 1:1–5, 9–14. Treat both; no argument may assume that John the Baptist, the fullness, Moses or v. 18 is heard |
| `nativity-readings-faculty` | *Ordo*, rubric on printed p. 11 (artifact p. 65, page image): in the Masses celebrated *in die Nativitatis* the formularies noted are used, with the faculty of choosing more suitable readings from one of the three Masses, according to the pastoral needs of each assembly | permitted | 3–7 | Unselected. The rubric covers this Mass. The readings of no. 14 (Isaiah 9:1–6; Psalm 96 (95); Titus 2:11–14; Luke 2:1–14) or no. 15 (Isaiah 62:11–12; Psalm 97 (96); Titus 3:4–7; Luke 2:15–20) may be heard instead. The study treats no. 16, the readings appointed to this Mass, and says that the others are allowed. How the United States Lectionary words the rubric is not known here |
| `nativity-preface-choice` | Formulary rubric *Praefatio de Nativitate, pp. 520-522*; altar book printed p. 175 | appointed alternative | 9 | Unselected among I, II and III. No rubric prefers one for this Mass |
| `eucharistic-prayer-with-appointed-preface` | GIRM 365 a–c | permitted | 9, 10 and the Eucharistic Prayer | Unselected among I, II and III. No. 365 a calls Prayer I especially suited to days with a proper *Communicantes*; this is such a day. Whether Prayer II's own Preface could replace the Nativity Prefaces is not settled here and not assumed |
| `eucharistic-prayer-iv-with-preface` | GIRM 365 d: when a Mass has no Preface of its own, and on Sundays in Ordinary Time | not applicable | 9 and the Eucharistic Prayer | Neither condition is met |
| `roman-canon-communicantes` | Formulary rubric, 2002 artifact p. 106; rubric after each Nativity Preface, pp. 313–315; text p. 349 | conditional | 10 | Said, in the day form, if and only if Eucharistic Prayer I is chosen |
| `entrance-or-communion-chant-substitution` | GIRM 48 and 87, four options for each chant | permitted | 1, 11 | Unselected. The Missal antiphons are studied. A sung substitute replaces the antiphon's text at that celebration |
| `psalm-or-acclamation-chant-substitution` | GIRM 61 and 62 a; *Ordo* nos. 173–174 (printed pp. 97–98, artifact pp. 151–152; p. 151 in the page image) | permitted | 4, 6 | Unselected. The common psalm of Christmas Time is this Mass's own, verse for verse and with the same response, so choosing it changes nothing. The common response of the season, *Hodie vidimus gloriam tuam, Domine*, is different, and so are the other chants no. 61 allows |
| `offertory-chant` | GIRM 74 | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon |
| `sprinkling-rite` | GIRM 51: "from time to time on Sundays" | not applicable | Introductory Rites | 25 December 2026 is a Friday. In a year when it is a Sunday the condition would be met |
| `three-masses-faculty` | Missal rubric under *Ad Missam in nocte*, p. 104 (altar book printed p. 172); *Normae universales* no. 34; GIRM 204 c | permitted | whole Mass | A priest may celebrate or concelebrate three Masses on this day, each at its proper time. It changes no text of this Mass |
| `ritual-or-various-needs-mass` | GIRM 372 and 374 | not applicable | whole Mass | Excluded on solemnities |
| `concluding-blessing-form` | The formulary's *Adhiberi potest*; the solemn blessings' opening rubric, p. 370 | permitted | 13 | Unselected. Where it is not used, the simple blessing is given |
| `local-proper-calendar` | *Normae universales* 59, 60 | not applicable | whole Mass | Nothing in a particular calendar can displace the Nativity, which stands at place 2 |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | *Dicitur Gloria in excelsis*; GIRM 53 | required |
| Creed | *Dicitur Credo. Ad verba Et incarnatus est genuflectitur*; GIRM 68; GIRM 137 (Latin, 2002 artifact p. 30; altar book printed p. 47) prescribes the genuflection on the Nativity | required |
| Homily | GIRM 66: obligatory at Masses with the people on Sundays and holydays of obligation | required; authored, not a liturgical text |
| Universal Prayer | GIRM 69; locally composed | not applicable as a proper |
| Sequence; proper *Hanc igitur* | None appointed | not applicable |
| *The Nativity of our Lord Jesus Christ* from the Roman Martyrology (the Christmas proclamation) | Altar book, Appendix I, printed p. 1450: most suitably on 24 December at the Liturgy of the Hours, or before the Mass during the Night begins; it replaces no part of the Mass | not applicable: the direction does not name the Mass during the Day |

Colour is white, by GIRM 346 a (Latin, 2002 artifact p. 52; altar book printed
p. 75) for Christmas Time and by both national calendars; the formulary prints
no colour rubric.

## General Instruction states read

| Chapter | Registered capture read | Loci |
| --- | --- | --- |
| II | `artifact.catholic-church.institutio-generalis-missalis-romani.english-us-2011-emended-2021.usccb-chapter-ii-wayback-2026-10-15-b6bc5b79`, 108,769 bytes | 48, 51, 53, 61, 62, 63, 66, 68, 69, 74, 87 |
| VII | `…usccb-chapter-vii-wayback-2026-06-13-e973bb8f`, 58,095 bytes | 365 a–d |
| VIII | `…usccb-chapter-viii-wayback-2026-06-18-dbdf98d9`, 53,258 bytes | 372, 374 |

Each capture arrived compressed; its decompressed bytes matched the registered
hash. Nos. 137, 204 c and 346 a were read in the Latin of the 2002 Missal (pp.
30, 37 and 52) and in the English of the altar book (printed pp. 47, 56 and 75).

## Lawful study-text routes

- **Scripture.** The Douay–Rheims (Challoner) as registered above, labelled as a
  study translation and not the proclaimed text, with the standing notice of
  `guidance/liturgy/postconciliar-propers.md`. Give the psalm as Psalm 98 (97).
  Show the two Gospel forms separately, and the verses the shorter one omits.
  This guide does not know how the proclaimed English differs from its study
  text, and makes no statement about it. Where the study text differs from the
  *Nova Vulgata* or the King James Version (*Boundary checks*), say so at the
  verse. The Isaiah locator needs both numbers.
- **Adapted and composed texts.** The Entrance antiphon adapts its verse, and
  the Alleluia verse has no scriptural source in the *Ordo*. Douay–Rheims Isaiah
  9:6 and Psalm 97:3 may stand beside the antiphons as identified sources, with
  the differences stated, and never as the antiphons themselves. No English is
  composed for the antiphons or the verse.
- **Latin comparison.** The Clementine Vulgate, public domain; it is not the
  Missal's or the Lectionary's Latin. The *Nova Vulgata* is cited by locus and
  short phrase for comparison.
- **Orations, Prefaces, *Communicantes* and blessing.** Latin incipit and
  original description. The description says, in the editor's own words and
  keyed to the Latin, what the prayer asks; it is not an English rendering of the
  prayer's clauses. A short Latin phrase may be quoted where the argument turns
  on it. The provenance inventory records public-domain routes for the Latin of
  both antiphons, the Alleluia verse and the Prayer after Communion; the audit
  lists them.
- **Approved English of the Missal.** Not to be reproduced or closely
  paraphrased. It was read in the altar book (printed pp. 172, 175, 538, 540,
  542, 637 and 674–675), only so that the descriptions here could be compared
  with it. The same comparison falls to every later description.

## Sources read for this resolution

The library's records were read before anything was fetched. Each registered
artifact below was fetched whole on 23 December 2026 into ignored scratch space
and matched to its registered hash before reading. On 30 December each was
fetched and matched again, and the inventory, the occurrence, the branches and
the boundary checks were read against it again. Nothing fetched is retained in
the repository.

| Source | What was read |
| --- | --- |
| *Missale Romanum* 2002, `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944` | Page images and text layer, pp. 106–107; text layer, pp. 30, 37, 52, 64–67, 70, 81, 101–107, 109, 114, 309, 312–315, 349, 370–371 and 386; a literal search of the whole text layer for the formulary's texts |
| *Notitiae* 44 (2008), `artifact.holy-see.notitiae.volume-44-numbers-503-504-2008.official-pdf-74c8d174` | Journal pp. 369–372, the variations for Christmas Time and the Order of Mass |
| *Ordo lectionum Missae* 1981, as cited above | Page images, artifact pp. 40, 49, 65, 66 and 151; optical text, a discovery aid only, at p. 152 |
| United States altar book, `artifact.catholic-church.missale-romanum.2011-english-us-unidentified-digital-printing.third-party-pdf-1cf11339` | Printed p. 175 in the page image and text layer; text layer at pp. 47, 56, 75, 110, 111, 113, 119, 132, 172, 538, 540, 542, 637, 674–675 and 1450. In this file the printed page is the physical page plus two at these places |
| ICEL antiphon excerpt, `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` | The Nativity's four Masses, text layer, physical pp. 19–24; the Mass during the Day is on p. 21 |
| *Nova Vulgata*, Holy See site: `artifact.catholic-church.nova-vulgata.vatican-official-web.liber-isaiae-9c9c78c4`, `…liber-psalmorum-e508ed1c`, `…evangelium-secundum-ioannem-bea22a15`, `…epistula-ad-hebraeos-35c3de46` | Isaiah 9 and 52, Psalm 98 (97), Hebrews 1 and John 1, at the places listed under *Boundary checks* and in their contexts |
| *Code of Canon Law*, English, `artifact.catholic-church.codex-iuris-canonici-1983.english-vatican-web-codex-2026-07-25.vatican-cann1244-1253-html` | Cann. 1246 §1, 1247, 1248 §1 and 1251 |

The audit names the tracked early sacramentary and Missal texts it used.

## Research handoff

None was supplied to this run. Every statement here rests on the witnesses named
in it.

## What remains for research

- **Missal texts.** The history of the three orations after the early
  sacramentaries (audit, findings 4–6), and of the three Prefaces and the
  blessing. The Collect's closing words are also said at the mixing of water and
  wine (finding 3): find who comments on either. Test the two ways of taking
  *qua* in the Prayer over the Offerings (finding 7).
- **The antiphons.** *Magni consilii Angelus* is not in the Clementine or the
  *Nova Vulgata*. Jerome, at the place on Isaiah 9:6 in his commentary, gives the
  words as the Greek version's. Trace the reading and its commentators, and the
  chant.
- **The Alleluia verse.** Its source and earliest witnesses. The Missal has the
  same verse, without *hodie*, as the Entrance antiphon of the Monday of
  Christmas Time from 2 January (2002 artifact p. 114).
- **Hebrews 1:6.** Its source, whether the Greek of Deuteronomy 32:43 or Psalm 97
  (96):7, and the sense of "again".
- **Commentary.** Isaiah 52:7–10, Psalm 97 (98), Hebrews 1 and John 1, each read
  in its context, with the omitted verses; and any author who joins two of this
  Mass's texts. For the shorter Gospel, what an author says on vv. 6–8 or 15–18
  cannot be used as if those verses were heard.
- **Official sources.** The printed United States Lectionary, a page image of the
  2008 Missal and an authenticated altar book remain unread.
