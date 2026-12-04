# Celebration context and complete appointed inventory

Resolved on 3 December 2026 for the `proper-study` v20 production of this new
Claude postconciliar leaf, run `6ebc2e3cd4749e63`, seeded at commit
`5c718c1d43676be2fbd6a5d98492b5bf1e546dec`. This is the leaf's first
resolution. No research handoff was supplied.

The form of this record, its branch IDs and its list of authorities to check
follow the Claude record for the Second Sunday of Advent in this same edition.
Every authority was read again for this Sunday, and no conclusion rests on that
leaf. No other provider's leaf or production or release record was opened, and
nothing here comes from the 1962 calendar, Missal or propers. This record
settles what is studied. Research collates the sources and may correct it from
evidence.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s03-third-sunday-of-advent-year-b`; calendar family `postconciliar`, path family `temporal` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S03`, Third Sunday of Advent; keys `PC-S03-A`, `PC-S03-B`, `PC-S03-C` for Lectionary nos. 7, 8, 9 |
| Formula key and slug | `PC-S03-B`; the slug is the stem plus `-year-b`. Every reading of no. 8 has one form, so the target has no reading branch |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S03-B`, and [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S03-B` with the Third Week's ferial note, both added at this resolution and noted in the registry [README](../../../registry/README.md). Adopted as the stable registry lists it |
| Canonical Missal owner | [Third Sunday of Advent](../../shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md), at the registry-fixed path, opened at this resolution and shared with Years A and C. It alone carries the formulary's witnesses, locators, variation check and rights disposition; this record cites it |
| Build edge | Already declared in the collection Makefile against `$(POSTCONCILIAR_US_ROOT)` for this identity's study, `-synthesis` and `-homily` PDFs. `make -n -p PROVIDER=claude` resolves it to the owner above. No Makefile change was needed |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America*, English, implemented 27 November 2011; Latin base *Missale Romanum*, editio typica tertia (2002), in its *reimpressio emendata* (2008) |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition, Volume I, no. 8; based on the *Ordo lectionum Missae*, editio typica altera (1981) |
| Other controlling books | *General Instruction of the Roman Missal*, United States English edition, in the states listed below; *Normae universales* and *Calendarium Romanum generale* in the Latin printed in the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and for 2027 |
| Territory | Dioceses of the United States of America, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, and none is applied |
| Language | The approved United States English governs the celebration. This production prints none of it: Scripture appears in the public-domain Douay–Rheims (Challoner) as a study translation; orations, Prefaces and blessing by Latin incipit and description |
| Publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 3 December 2026 by `guidance/liturgy/propers-production-plan.md`. No reference-only scope is authorized for any target, so this leaf is not reference-only |
| Requested study cycle | Year B, stated by the identity |
| Cycle appointed on the date | Year B. 13 December 2026 falls in the liturgical year that began on 29 November 2026 and ends in 2027; `2027 mod 3 = 2`. The requested and appointed cycles coincide |
| Homily audience | Adult parish assembly |

The finding-aid index `src/sources/calendars/postconciliar/propers.yaml` carries
this Mass as `advent-3`. Its Year B citations agree with the *Ordo* read below.
It gives the Communion antiphon as Isaiah 35:4 without the Missal's *Cf.*, and
says itself that neither antiphon was read. It is a lead; this record controls.

## Occurrence on 13 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-13 --json` returns `advent-3` (First Sunday of
Advent + 14) and `saint-lucy-virgin-martyr`, a memorial fixed on 13 December;
Sunday cycle B, weekday cycle I, liturgical year 2027, nothing unresolved.
`tools/tpt calendar-rubrics day` for the same date returns `advent-3` as the
settled winner at place 2 and the memorial, at place 10, as omitted.

**Precedence.** Read in the Latin printed in the registered 2002 Missal
artifact: *Normae universales* no. 5 (physical pp. 64–65), by which the Sundays
of Advent take precedence over every feast of the Lord and every solemnity, and
a solemnity falling on one moves to the Monday; no. 59 (pp. 70–71), where those
Sundays stand at place 2 and obligatory memorials of the General Calendar at
place 10; and no. 60 (p. 71), by which the higher celebration is kept and
others, solemnities apart, are omitted that year. The *Calendarium Romanum
generale* (p. 81) inscribes *S. Luciae, virginis et martyris, Memoria* on 13
December. The memorial is therefore omitted in 2026, and no Collect,
commemoration or reading of it enters this Mass.

**Dated official witnesses.**

| Witness | Identity and check on 3 December 2026 | What it states |
| --- | --- | --- |
| USCCB *Liturgical Calendar* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; fresh copy matched SHA-256 `d7997b57…` and 662,348 bytes before reading. Restricted; not retained | Printed p. 12 (PDF p. 14), text layer: 13 December, Sunday, Third Sunday of Advent, violet or rose; Is 61:1-2a, 10-11 / 1 Thes 5:16-24 / Jn 1:6-8, 19-28; (8); Psalter Week III. No other celebration. Its table of the year gives Year B from 29 November 2026 to 21 November 2027 |
| USCCB *Liturgical Calendar* 2026 | `…2026.usccb-pdf-4bd9add0`; fresh copy matched SHA-256 `4bd9add0…` and 839,777 bytes. Restricted; not retained | Printed p. 46 (PDF p. 48), text layer: the same entry |
| USCCB readings page for 13 December 2026, `https://bible.usccb.org/bible/readings/121326.cfm` | Direct request, HTTP 200, 55,678 bytes, SHA-256 `5b57ea6815455bf174b5be3000ca68eb401a3da73735d382c03cb51829c60109`, hashed before reading. The library registers a state of 2 December (`…2026-12-02-page-for-2026-12-13.lectionary-8-74491114`) of the same length and a different hash; its bytes are not held, so the two were not compared. A second request was answered HTTP 403 and not repeated. The state read is now registered (`…2026-12-03-page-for-2026-12-13.lectionary-8-5b57ea68`). Restricted; no wording retained | Third Sunday of Advent; Lectionary 8; Isaiah 61:1-2a, 10-11; Luke 1:46-48, 49-50, 53-54 with response (Is 61:10b); 1 Thessalonians 5:16-24; Alleluia Isaiah 61:1 (cited in Luke 4:18); John 1:6-8, 19-28. One form of every unit |

Computation and the dated witnesses agree on celebration, cycle, number and
boundaries. Nothing fails closed. Neither calendar prints the responsory or the
Alleluia verse. The printed United States Lectionary volume was not inspected.

**The days around it.** An anticipated Mass on Saturday evening, 12 December,
uses this formulary and these readings; it is not a Vigil form. The Third Week's
weekday Masses run only from Monday 14 to Wednesday 16 December. From Thursday
17 December both books assign texts by date, which also moves the season's
Preface from I to II. Weekday particulars are in the occurrence record.

## Appointed inventory

Twelve ritual places carry twelve text-bearing elements: eleven required, one
optional. Missal elements are cited to the owner. Lectionary boundaries were
read in the witnesses above and in the *Ordo lectionum Missae* (1981), no. 8,
printed p. 7, artifact p. 61, in the page image at 150 dpi, of
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copy, SHA-256 `ed4bc14e…`, 21,487,058 bytes, matched before reading).
No. 8 takes its Alleluia verse from no. 7 on the same page.

| Order | Key | Element and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Gaudete in Domino semper*, Philippians 4:4-5; owner | Introductory Rites. Printed without *Cf.*, though v. 5a is omitted and *enim* added before *prope est* | required |
| 2 | `collect` | *Deus, qui conspicis populum tuum*; owner | Concludes the Introductory Rites; no Gloria precedes it. Long conclusion | required |
| 3 | `first-reading` | Isaiah 61:1–2a, 10–11; no. 8 | First reading, in two segments, one form. The speaker anointed by the Spirit and sent to the poor, the captives and the prisoners, to announce the year of favour and the day of God's vengeance (vv. 1–2a); then the speaker clothed in salvation like a bridegroom and a bride, and the earth putting out its growth (vv. 10–11). Not read: the comforting of all who mourn (v. 2b) and vv. 3–9. The readings page shows that "2a" takes in the first two of the verse's three members | required |
| 4 | `responsorial-psalm` | Luke 1:46–48, 49–50, 53–54, response Isaiah 61:10b; no. 8 | After the first reading. A Gospel canticle, the Magnificat, where a psalm usually stands; the *Ordo* still heads it *Ps. resp.* Three strophes. Not sung: the narrative words *Et ait Maria* (v. 46a), the scattering of the proud and the putting down of the mighty (vv. 51–52), and the promise to Abraham (v. 55). Response: *Exsultabit anima mea in Deo meo* | required |
| 5 | `second-reading` | 1 Thessalonians 5:16–24; no. 8 | Second reading, one form. From *Semper gaudete* to the faithfulness of him who calls. Not read: the charge about the idle, the fainthearted and the weak (vv. 14–15) and the request for prayer (v. 25) | required |
| 6 | `acclamation` | Alleluia with Isaiah 61:1, as cited in Luke 4:18; nos. 8 and 7 | Before the Gospel. *Spiritus Domini super me: evangelizare pauperibus misit me*. The words are Luke's, not Isaiah's, and omit *propter quod unxit me* | required |
| 7 | `gospel` | John 1:6–8, 19–28; no. 8 | Gospel, in two segments, one form. The man sent from God to testify to the light, not himself the light (vv. 6–8); then John's answers to the priests and Levites from Jerusalem and to the Pharisees, and the place (vv. 19–28). Not read: vv. 9–18, the rest of the Prologue, with *Verbum caro factum est*; it ends before *Ecce agnus Dei* (v. 29) | required |
| 8 | `prayer-over-offerings` | *Devotionis nostrae tibi, Domine*; owner | Liturgy of the Eucharist; short conclusion | required |
| 9 | `preface` | Preface I of Advent, *De duobus adventibus Christi*; owner | Opens the Eucharistic Prayer. The formulary names *Praefatio I vel II de Adventu*; on 13 December the Prefaces' rubrics leave Preface I. See branch `preface-ii-of-advent` | required |
| 10 | `communion-antiphon` | *Dicite: Pusillanimes, confortamini*, Cf. Isaiah 35:4; owner | At Communion. An adaptation; one antiphon only | required |
| 11 | `prayer-after-communion` | *Tuam, Domine, clementiam imploramus*; owner | Concludes the Communion Rite; short conclusion | required |
| 12 | `solemn-blessing` | *In Adventu*, *Omnipotens et misericors Deus, cuius Unigeniti adventum*; owner | Concluding Rites, in place of the simple blessing | optional |

The formulary prints no Offertory antiphon, Sequence, proper Eucharistic Prayer
insert, prayer over the people or second Collect. No. 8 prints no shorter form,
alternative reading, second response or second verse.

**Boundary checks.** The tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`), Douay–Rheims
(`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`)
and King James Version
(`edition.church-of-england.king-james-version.ebible-engkjv`) were read at
Isaiah 35:3–5 and 61:1–11, Luke 1:46–56 and 4:17–21, John 1:5–29, Philippians
4:4–7 and 1 Thessalonians 5:14–25. The *Nova Vulgata* on the Holy See's site was
read at the appointed verses and their neighbours. All number the appointed verses
alike; only Luke 4:18–19 is divided differently.

- *Isaiah 61:1.* The *Ordo*'s incipit *Spiritus Domini Dei super me* is the
  *Nova Vulgata*'s; the Clementine has *Spiritus Domini*. The Clementine and
  Douay–Rheims send the speaker to "the meek", where the United States text and
  Luke 4:18 have the poor. The *Nova Vulgata* also has *mansuetis*, the meek
  (corrected at the research stage).
- *Isaiah 61:2 and Luke 4:19.* The reading keeps the day of vengeance. Luke's
  quotation stops at the acceptable year in the *Nova Vulgata* and King James
  Version; the Clementine and Douay–Rheims add *et diem retributionis*. The
  Communion antiphon likewise leaves out the vengeance of Isaiah 35:4.
- *Luke 4:18.* The Clementine punctuates *propter quod unxit me, evangelizare
  pauperibus misit me*, which the *Ordo*'s verse follows. The *Nova Vulgata* has
  *unxit me evangelizare pauperibus, misit me praedicare captivis*. The United
  States verse joins the good news to the anointing, as the *Nova Vulgata* does.
- *John 1:26–28.* The Gospel's titulus has *stat*, as the *Nova Vulgata*; the
  Clementine has *stetit*, whence "there hath stood" in the Douay–Rheims. In v.
  27 the Clementine and Douay–Rheims have *qui ante me factus est* ("who is
  preferred before me"); the *Nova Vulgata* and the United States text do not.
  V. 28 has Bethania, Bethabara in the King James Version.

**Relationship classes, preliminary.** The *Ordo*'s *Praenotanda* control
(nos. 67–68, artifact p. 33; nos. 93–94, p. 40). No. 67 sets the Sundays of
Advent apart from the semi-continuous Sundays *per annum*. No. 93 assigns the
Gospels of the Second and Third Sundays to John the Baptist, the Old Testament
readings to prophecies of the Messiah and the messianic time, chiefly from
Isaiah, and the apostolic readings to exhortations suited to the season. The
three readings are therefore `seasonal or ritual`, and none is
`semi-continuous`. The canticle is `responsorial` and the verse `acclamatory`
(GIRM 61–62). These are `textual observation`s: the response and the Alleluia
verse both come from the chapter read first; *Semper gaudete* opens the second
reading and *Gaudete … semper* the Entrance antiphon; John 1:23 cites Isaiah
40:3. The Missal's texts are shared by all three cycles, so every connection
between them and the Year B readings is `source-grounded synthesis` or an
`editorial or AI proposal`.

**The *Ordo*'s tituli.** *Praenotanda* no. 123 (artifact p. 49) says a titulus
indicates its reading's chief theme and, where necessary, the link between the
readings of one Mass. No. 8 prints:

| Reading | Titulus | Source of the words |
| --- | --- | --- |
| Lectio I | *Gaudens gaudebo in Domino* | Isaiah 61:10 |
| Lectio II | *Spiritus vester, et anima, et corpus in adventu Domini servetur* | 1 Thessalonians 5:23, shortened |
| Evangelium | *Medius vestrum stat, quem vos non scitis* | John 1:26, as in the *Nova Vulgata* |

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. General Instruction loci
are from the United States English, in the states listed below.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `preface-ii-of-advent` | The formulary's *Praefatio I vel II de Adventu*; Order of Mass nos. 33 (Preface I, to 16 December) and 34 (Preface II, 17 to 24 December), 2002 artifact pp. 311–312 | not applicable | 9 | Preface II is said on the Third Sunday only when it falls on 17 December. It is not said on 13 December 2026. Its lines on John the Baptist and on rejoicing are therefore not part of the Mass studied. No argument may rest on them as this day's text. The formulary's rubric read alone could suggest a free choice; the United States altar book's rubric was not read |
| `eucharistic-prayer-with-appointed-preface` | GIRM 365 a–c | permitted | 9 and the Eucharistic Prayer | Unselected among I, II and III. No. 365 b lets Prayer II be used with another Preface than its own; whether its own could replace an appointed seasonal Preface is not settled here and not assumed |
| `eucharistic-prayer-iv-with-preface` | GIRM 365 d: when a Mass has no Preface of its own, and on Sundays in Ordinary Time | not applicable | 9 and the Eucharistic Prayer | Neither condition is met |
| `entrance-or-communion-chant-substitution` | GIRM 48 and 87, four options for each chant | permitted | 1, 10 | Unselected. The Missal antiphons are studied. A sung substitute replaces the antiphon's text at that celebration |
| `psalm-or-acclamation-chant-substitution` | GIRM 61 and 62 a; *Ordo* nos. 173–174 (printed pp. 97–98, artifact pp. 151–152) | permitted | 4, 6 | Unselected. The common Advent response is *Veni, Domine, ad liberandum nos!*; the common psalms are Psalm 25 (24):4bc–5ab, 8–9, 10 and 14 and Psalm 85 (84):9ab–10, 11–12, 13–14. Where one is sung, the Magnificat is not heard |
| `offertory-chant` | GIRM 74 | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon |
| `sprinkling-rite` | GIRM 51 | ritual substitution | Introductory Rites | Unselected; it adds no proper of this formulary |
| `ritual-or-various-needs-mass` | GIRM 372 and 374 | not applicable | whole Mass | Excluded on the Sundays of Advent |
| `concluding-blessing-form` | The formulary's *Adhiberi potest* and the solemn blessings' opening rubric | permitted | 12 | Unselected. Where it is not used, the simple blessing is given |
| `local-proper-calendar` | *Normae universales* 5, 59, 60 | not applicable | whole Mass | No local celebration displaces this Sunday. A local solemnity, as of Saint Lucy where she is principal patron, is transferred; its date is a local resolution |
| `advent-wreath` | *Book of Blessings* nos. 1510, 1511 and 1513, read in a transcription (see below) | not applicable | before Mass or before the Collect | The rose candle, where there is one, is lit on this Sunday, with no added rites or prayers. The lighting adds no text |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | *Non dicitur Gloria in excelsis*; GIRM 53 | omitted |
| Creed | *Dicitur Credo*; GIRM 68 | required |
| Homily; Universal Prayer | Authored or locally composed; GIRM 66 requires the homily | not applicable |
| Memorial of Saint Lucy | *Normae universales* 60 | omitted |
| Sequence; proper Eucharistic Prayer insert | None appointed | not applicable |

Colour is violet or rose, by the formulary's rubric and both national calendars.

## General Instruction states read

Direct requests to the publisher's chapter pages on 3 December 2026 succeeded,
and the loci were read in these live states, which are now registered. Their
extracted text was compared with the registered Internet Archive captures,
fetched again and hash-matched the same day. Apart from site menus and one
line break, the two texts are identical in every chapter.

| Chapter | Live state read | Registered capture compared | Loci |
| --- | --- | --- | --- |
| II | 110,622 bytes, SHA-256 `5636017bac910b65d2b29ab530626d81135ccccb5a21488440a44d48be1614d8` | `artifact.catholic-church.institutio-generalis-missalis-romani.english-us-2011-emended-2021.usccb-chapter-ii-wayback-2026-10-15-b6bc5b79` | 48, 51, 53, 61, 62, 66, 68, 74, 87 |
| VII | 58,920 bytes, SHA-256 `f68f86e5228e850bb5c0a2fde1e40c913947364cdc5a7595454dfac334a54672` | `…usccb-chapter-vii-wayback-2026-06-13-e973bb8f` | 365 a–d |
| VIII | 54,089 bytes, SHA-256 `27dc57d09aee609f31671f3e7bdf42fb46f318d226a7be264134dffe8c79d8a5` | `…usccb-chapter-viii-wayback-2026-06-18-dbdf98d9` | 372, 374 |

One request for chapter VI (no. 346, colours) was answered HTTP 403 and not
repeated. No. 346 f was read in the Latin of the 2002 Missal.

## Lawful study-text routes

- **Scripture.** The Douay–Rheims (Challoner) as registered above, labelled as a
  study translation and not the proclaimed text, with the standing notice of
  `guidance/liturgy/postconciliar-propers.md`. No double numbering is needed.
  Show Isaiah 61:2 as partial and the omissions in Isaiah, Luke and John as
  omissions. Where it differs from the proclaimed sense (Isaiah 61:1 "the
  meek"; John 1:26 "hath stood"; John 1:27 "who is preferred before me"), say
  so at the verse.
- **Adapted texts.** Both antiphons and the Alleluia verse alter their sources.
  Douay–Rheims verses may stand beside them as identified sources, with the
  differences stated, and never as the adapted text. No English is composed
  for them.
- **Latin comparison.** The Clementine Vulgate, public domain; it is not the
  Missal's or the Lectionary's Latin.
- **Orations, Preface and blessing.** Latin incipit and original description,
  cited to the owner. The Latin Prayer over the Offerings has a recorded
  public-domain route (owner, *Rights*), unchecked here.
- **Approved English.** Not reproduced. The controlling rights records are named
  by the owner.

## Sources read for this resolution

The library's records were read before anything was fetched. Nine registered
artifacts were fetched whole into ignored scratch space and matched to their
hashes: both national calendars, the 2002 Missal, the 1981 *Ordo*, the
*Notitiae* issue, the ICEL excerpt and the three General Instruction captures.
Two registered *Nova Vulgata* books matched as well: Isaiah
(`artifact.catholic-church.nova-vulgata.vatican-official-web.liber-isaiae-9c9c78c4`)
and Luke (`…evangelium-secundum-lucam-e87c89af`).

Read in states the library did not hold then, besides the readings page and the
three live General Instruction pages. All are now registered:

| Source | State of 3 December 2026 |
| --- | --- |
| *Nova Vulgata*, John, `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html` | SHA-256 `bea22a1596a57420669fd3ec3392e612c57b2b7000673fd322e8f516c9bb7a73` |
| *Nova Vulgata*, 1 Thessalonians, same directory, `nova-vulgata_nt_epist-i-thessalonicenses_lt.html` | SHA-256 `b0f615752cee4a2e217e82185346a52d166008b08aa4e833ed915fc76a9109dc` |
| *Nova Vulgata*, Philippians, same directory, `nova-vulgata_nt_epist-philippenses_lt.html` | SHA-256 `3ffa8bf1a2710d3fb91f5e2aaa0c25af38ddb5471024dba53cc113f1d5f4b4b9` |
| *Book of Blessings* (1989 United States edition), order for an Advent wreath, Catholic Culture transcription, `https://www.catholicculture.org/culture/liturgicalyear/prayers/view.cfm?id=729`; nos. 1509–1518 read | 58,124 bytes, SHA-256 `bfb600dcf98606f157df5e4cdb48fd6c72b25d587071a9ec8d8fefed568b55c2`; three earlier states were already registered |

Nothing fetched is retained in the repository. No printing of the United States
English altar book was read.

## What the research stage settled

Research (3 December 2026, iteration 0 of the same run) hashed this stage's
receipts again, found every one as recorded, and settled the open matters listed
here at first:

- **Missal texts.** The owner's findings 4–10 give the older chants, the early
  sources of the Collect, both other prayers and the blessing, and the negative
  result for Preface I. The United States altar book's Preface rubric remains
  unread.
- **Texts that carry weight.** The speaker of Isaiah 61:10–11, the day of
  vengeance, John's denials, John 1:26, 1 Thessalonians 5:23 and the Magnificat
  are treated in `propers/verified.md` (findings 1–5), `research/scope.md` and
  `research/interpretations.md`.
- **Chronology.** `research/chronology-inputs.toml` and the generated record and
  table exist. The corpus already covered every appointed verse, so no shared
  chronology record was changed.
- **Instance, audit and dependencies.** `instance/manifest.md`,
  `propers/verified.md` and `research/review-dependencies.toml` exist.
- **Registration.** The source-registration stage registered the eight states
  above, and the one research read, as metadata only. It bound them in
  `research/source-bindings.toml`.
