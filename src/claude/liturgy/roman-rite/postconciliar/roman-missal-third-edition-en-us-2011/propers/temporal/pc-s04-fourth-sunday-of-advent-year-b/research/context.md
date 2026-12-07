# Celebration context and complete appointed inventory

Resolved on 7 December 2026 for the `proper-study` v20 production of this new
Claude postconciliar leaf, run `4ff8210409c9cb67`, seeded at commit
`c8455fc486d626fae5b10eca6f1fadcd91cf2da6`. This is the leaf's first
resolution. No research handoff was supplied.

The form of this record and its branch IDs follow the Claude record for the
Third Sunday of Advent in this same edition. Every authority was read again for
this Sunday, and no conclusion rests on that leaf. No other provider's leaf,
shared owner, production record or release record was opened, and nothing here
comes from the 1962 calendar, Missal or propers. This record settles what is
studied. Research collates the sources and may correct it from evidence.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b`; calendar family `postconciliar`, path family `temporal` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S04`, Fourth Sunday of Advent; keys `PC-S04-A`, `PC-S04-B`, `PC-S04-C` for Lectionary nos. 10, 11, 12 |
| Formula key and slug | `PC-S04-B`; the slug is the stem plus `-year-b`. Every reading of no. 11 has one form, so the target has no reading branch |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S04-B`, and [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S04-B` with the Fourth Week's ferial note, both added at this resolution and noted in the registry [README](../../../registry/README.md). Adopted as the stable registry lists it |
| Canonical Missal owner | [Fourth Sunday of Advent](../../shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md), at the registry-fixed path, opened at this resolution and shared with Years A and C. It alone carries the formulary's witnesses, locators, variation check and rights disposition; this record cites it |
| Build edge | Already declared in the collection Makefile against `$(POSTCONCILIAR_US_ROOT)` for this identity's study, `-synthesis` and `-homily` PDFs. `make -n -p PROVIDER=claude` resolves it to the owner above. No Makefile change was needed |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America*, English, implemented 27 November 2011; Latin base *Missale Romanum*, editio typica tertia (2002), in its *reimpressio emendata* (2008) |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition, Volume I, no. 11; based on the *Ordo lectionum Missae*, editio typica altera (1981) |
| Other controlling books | *General Instruction of the Roman Missal*, United States English edition, in the states listed below; *Normae universales* and *Calendarium Romanum generale* in the Latin printed in the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and for 2027 |
| Territory | Dioceses of the United States of America, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, and none is applied |
| Language | The approved United States English governs the celebration. This production prints none of it: Scripture appears in the public-domain Douay–Rheims (Challoner) as a study translation; orations, Preface and blessing by Latin incipit and description |
| Publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 7 December 2026 by `guidance/liturgy/propers-production-plan.md`. No reference-only scope is authorized for any target, so this leaf is not reference-only |
| Requested study cycle | Year B, stated by the identity |
| Cycle appointed on the date | Year B. 20 December 2026 falls in the liturgical year that began on 29 November 2026 and ends in 2027; `2027 mod 3 = 2`. The requested and appointed cycles coincide |
| Homily audience | Adult parish assembly |

The finding-aid index `src/sources/calendars/postconciliar/propers.yaml` carries
this Mass as `advent-4`. Its Year B citations agree with the *Ordo* read below,
and it gives both antiphons without *Cf.*, as the Latin does. It says itself
that neither antiphon was read, and it lists no Preface or blessing. It is a
lead; this record controls.

## Occurrence on 20 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-20 --json` returns `advent-4` (First Sunday of
Advent + 21) as the only candidate; Sunday cycle B, weekday cycle I, liturgical
year 2027, nothing unresolved. `tools/tpt calendar-rubrics day` for the same
date returns `advent-4` as the settled winner at place 2, with no loser.

**Precedence.** Read in the Latin printed in the registered 2002 Missal
artifact: *Normae universales* no. 5 (physical pp. 64–65), by which the Sundays
of Advent take precedence over every feast of the Lord and every solemnity;
no. 42 (p. 68), which orders the weekdays of 17 to 24 December more directly to
preparing the Nativity; and no. 59 (pp. 70–71), where the Sundays of Advent stand
at place 2 and those weekdays at place 9. The *Calendarium Romanum generale*
(p. 80) inscribes nothing on 20 December; its nearest entries are 21 December,
Saint Peter Canisius, and 23 December, Saint John of Kanty, both without a
rank. The Missal's rubric before the Masses of 17–24 December says they are
used on their days *excepta dominica, quae suam Missam retinet* (p. 97). The
Mass of 20 December is therefore not said on this Sunday, and nothing is
commemorated.

**Dated official witnesses.**

| Witness | Identity and check on 7 December 2026 | What it states |
| --- | --- | --- |
| USCCB *Liturgical Calendar* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; fresh copy matched SHA-256 `d7997b57…` and 662,348 bytes before reading. Restricted; not retained | Printed p. 13 (PDF p. 15), text layer: 20 December, Sunday, Fourth Sunday of Advent, violet; 2 Sm 7:1-5, 8b-12, 14a, 16 / Rom 16:25-27 / Lk 1:26-38; (11); Psalter Week IV. No other celebration. Its table on printed p. 5 gives Year B from 29 November 2026 to 21 November 2027 |
| USCCB *Liturgical Calendar* 2026 | `…2026.usccb-pdf-4bd9add0`; fresh copy matched SHA-256 `4bd9add0…` and 839,777 bytes. Restricted; not retained | Printed p. 47 (PDF p. 49), text layer: the same entry |
| USCCB readings page for 20 December 2026, `https://bible.usccb.org/bible/readings/122026.cfm` | Direct request, HTTP 200, 56,605 bytes, SHA-256 `743c0ba1c031d800c822289a6496faab89ecb3e8eae47d2e13fe50b817f52518`, hashed before reading. It is the state already registered as `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-03-page-for-2026-12-20.lectionary-11-743c0ba1`, byte for byte. Restricted; no wording retained | Fourth Sunday of Advent; Lectionary 11; 2 Samuel 7:1-5, 8b-12, 14a, 16; Psalm 89:2-3, 4-5, 27, 29 with response (2a); Romans 16:25-27; Alleluia Luke 1:38; Luke 1:26-38. One form of every unit |

Computation and the dated witnesses agree on celebration, cycle, number and
boundaries. Nothing fails closed. Neither calendar prints the psalm or the
Alleluia verse. The printed United States Lectionary volume was not inspected.

**The days around it.** An anticipated Mass on Saturday evening, 19 December,
uses this formulary and these readings; it is not a Vigil form. From Monday 21
to Thursday 24 December the readings and Masses are assigned by date. The
morning Mass of 24 December (*Ordo* no. 200) repeats this Sunday's first
reading and psalm with another Alleluia verse and Gospel; that is a different
Mass and adds nothing here. Weekday particulars are in the occurrence record.

## Appointed inventory

Twelve ritual places carry twelve text-bearing elements: eleven required, one
optional. Missal elements are cited to the owner. Lectionary boundaries were
read in the witnesses above and in the *Ordo lectionum Missae* (1981), no. 11,
printed p. 8, artifact p. 62, in the page image at 150 dpi, of
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copy, SHA-256 `ed4bc14e…`, 21,487,058 bytes, matched before reading).
The *Ordo* prints the psalm in Vulgate numbering, Ps 88; the United States
witnesses cite it as Psalm 89. The verse numbers are the same in both.

| Order | Key | Element and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Rorate, caeli, desuper*, Isaiah 45:8; owner | Introductory Rites. The first half of the verse, to the earth's budding forth a Saviour. The Latin prints it without *Cf.*; the ICEL excerpt has *Cf.* (owner, finding 1) | required |
| 2 | `collect` | *Gratiam tuam, quaesumus, Domine*; owner | Concludes the Introductory Rites; no Gloria precedes it. Long conclusion | required |
| 3 | `first-reading` | 2 Samuel 7:1–5, 8b–12, 14a, 16; no. 11 | First reading, in four segments, one form. David settled in his house, with rest from his enemies, tells Nathan that he lives in a house of cedar while the ark of God stays in a tent; Nathan approves; that night the word of the Lord asks whether David will build him a house (vv. 1–5). Then the Lord's promise: taken from the pasture to lead Israel, a great name, a place for the people, rest, and the Lord will make David a house; after his death his offspring will be raised up and his kingdom made firm (vv. 8b–12); the Lord will be his father and he the Lord's son (v. 14a); house, kingdom and throne firm for ever (v. 16). Not read: vv. 6–8a, where the Lord recalls that he has dwelt in a tent since the Exodus and never asked for a cedar house; v. 13, where the offspring builds a house for the Lord's name; vv. 14b–15, chastisement for iniquity and mercy not withdrawn as from Saul; David's prayer from v. 17 | required |
| 4 | `responsorial-psalm` | Psalm 89 (88):2–3, 4–5, 27, 29, response cf. v. 2a; no. 11 | After the first reading. Three strophes: the singer will sing the Lord's mercies for ever (vv. 2–3); the covenant sworn to David, his seed and throne for all generations (vv. 4–5); the king will call God his father, and God will keep his mercy and covenant for him for ever (vv. 27, 29). Not sung: the title (v. 1); v. 28, the firstborn set above the kings of the earth; and the rest of the psalm, including the lament over the rejected anointed (vv. 39–52). Response: *Misericordias tuas, Domine, in aeternum cantabo*, which turns v. 2a's *Domini* into an address to the Lord. The *Ordo* marks it *cf.* 2a; the readings page cites it as 2a | required |
| 5 | `second-reading` | Romans 16:25–27; no. 11 | Second reading, one form. The closing doxology of the letter: glory to the only wise God, who can strengthen the Romans by Paul's gospel and the preaching of Jesus Christ, according to the mystery kept secret through eternal ages and now made manifest through the prophetic writings and made known to all nations for the obedience of faith. Not read: the greetings and warnings of vv. 17–23 and the grace of v. 24, which the Clementine numbers and the *Nova Vulgata* brackets | required |
| 6 | `acclamation` | Alleluia with Luke 1:38; no. 11 | Before the Gospel. *Ecce ancilla Domini: fiat mihi secundum verbum tuum.* Mary's answer without its narrative frame (*Dixit autem Maria*; *Et discessit ab illa angelus*). The same verse ends the Gospel | required |
| 7 | `gospel` | Luke 1:26–38; no. 11 | Gospel, one form. From Gabriel's being sent in the sixth month to Nazareth, to a virgin betrothed to Joseph of the house of David, through the greeting, the promise of a son to be named Jesus who will receive the throne of David and reign over the house of Jacob for ever, Mary's question, the answer about the Holy Spirit and the power of the Most High, and the sign of Elizabeth, to Mary's consent and the angel's departure. Not read: the annunciation to Zechariah and Elizabeth's conception (vv. 5–25), to which "the sixth month" refers; the Visitation (vv. 39–45), Year C's Gospel | required |
| 8 | `prayer-over-offerings` | *Altari tuo, Domine, superposita munera*; owner | Liturgy of the Eucharist; short conclusion | required |
| 9 | `preface` | Preface II of Advent, *De duplici exspectatione Christi*; owner | Opens the Eucharistic Prayer. The formulary names Preface II alone, and its rubric (Order of Mass no. 34) assigns it to 17–24 December | required |
| 10 | `communion-antiphon` | *Ecce Virgo concipiet*, Isaiah 7:14; owner | At Communion. The verse from *Ecce*, printed without *Cf.*; one antiphon only | required |
| 11 | `prayer-after-communion` | *Sumpto pignore redemptionis aeternae*; owner | Concludes the Communion Rite; conclusion *Qui vivit et regnat* | required |
| 12 | `solemn-blessing` | *In Adventu*, *Omnipotens et misericors Deus, cuius Unigeniti adventum*; owner | Concluding Rites, in place of the simple blessing | optional |

The formulary prints no Offertory antiphon, Sequence, proper Eucharistic Prayer
insert, prayer over the people or second Collect. No. 11 prints no shorter form,
alternative reading, second response or second verse.

**Boundary checks.** The tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`) and Douay–Rheims
(`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`)
were read at 2 Samuel (2 Kings in the Vulgate) 7:1–17, Psalm 88 (89):1–5 and
26–30, Isaiah 7:13–15 and 45:8, Luke 1:24–39 and Romans 16:24–27; the
Clementine also at Romans 14:23, 15:33 and 16:20–23 and Psalm 88:38–53. The
tracked King James Version
(`edition.church-of-england.king-james-version.ebible-engkjv`) was read at
2 Samuel 7:14–16, Psalm 89:1–4 and 26–29, Isaiah 45:8, Luke 1:28 and Romans
16:24–25. The *Nova Vulgata* on the Holy See's site was read at the appointed
verses and their neighbours. The Clementine, Douay–Rheims and *Nova Vulgata*
number every appointed verse as the Lectionary does. The King James Version
does not count the psalm's title as a verse, so the appointed Psalm 89:2–3,
4–5, 27, 29 are its 89:1–2, 3–4, 26, 28.

- *2 Samuel 7:1.* The *Ordo*'s incipit *Factum est cum sedisset David rex* adds
  David's name; the Clementine and *Nova Vulgata* have *cum sedisset rex*.
- *2 Samuel 7:16.* The Clementine reads *ante faciem tuam*, whence "before thy
  face" in the Douay–Rheims and "before thee" in the King James Version. The
  *Nova Vulgata* reads *ante faciem meam*, and the United States text has the
  first person. The *Ordo*'s titulus has *ante faciem Domini*. Say at the verse
  that the study translation's "thy" is not the proclaimed sense.
- *Psalm 89 (88):4.* The Clementine has *electis meis*, plural ("my elect" in
  the Douay–Rheims); the *Nova Vulgata* has *electo meo*, singular, as the United
  States text does. In v. 27 the Clementine has *susceptor salutis meae*, the
  *Nova Vulgata* *refugium salutis meae*.
- *Romans 16:24–27.* The Clementine, Douay–Rheims and King James Version keep a
  v. 24 (the grace); the *Nova Vulgata* prints "(24)" with no text. The appointed
  verses are numbered alike. Neither Clementine 14:23 nor 15:33 carries the
  doxology; where the manuscripts place it is a research question.
- *Luke 1:28 and 35.* The Clementine and Douay–Rheims have *benedicta tu in
  mulieribus*, "blessed art thou among women", in v. 28, and *ex te*, "of thee",
  in v. 35. The *Nova Vulgata* and the United States text have neither. Say so at
  each verse.
- *Isaiah 45:8 and 7:14.* For the antiphons' Latin against the Clementine and
  *Nova Vulgata* see the owner, findings 1 and 2. The Douay–Rheims follows the
  Clementine in both ("the just", "a saviour"; "his name shall be called").

**Relationship classes, preliminary.** The *Ordo*'s *Praenotanda* control
(nos. 67–68, artifact p. 33; nos. 92–94, p. 40). No. 67 sets the Sundays of
Advent apart from the semi-continuous Sundays *per annum*. No. 93 assigns the
Gospel of the Fourth Sunday to the events that immediately prepared the Lord's
birth, the Old Testament readings to prophecies of the Messiah and the messianic
time, chiefly from Isaiah, and the apostolic readings to exhortations and
proclamations suited to the season. This year's Old Testament reading is not
from Isaiah, as *praesertim* allows. The three readings are therefore
`seasonal or ritual`, and none is `semi-continuous`. The psalm is `responsorial`
and the verse `acclamatory` (GIRM 61–62). These are `textual observation`s: the
first reading's promise of an offspring and a kingdom firm for ever, and the
psalm's covenant with David, stand beside the Gospel's throne of David and reign
over the house of Jacob for ever (Luke 1:32–33); the Gospel names Joseph *de
domo David* (v. 27); the Alleluia verse is the Gospel's last verse; the Gospel's
titulus is v. 31, and the Communion antiphon's Isaiah 7:14 has the same pair of
verbs, *concipiet* and *pariet*. The Missal's texts are shared by all three
cycles, so every connection between them and the Year B readings is
`source-grounded synthesis` or an `editorial or AI proposal`.

**The *Ordo*'s tituli.** *Praenotanda* no. 123 (artifact p. 49) says a titulus
indicates its reading's chief theme and, where necessary, the link between the
readings of one Mass. No. 11 prints the first two in italics without quotation
marks and the third in guillemets:

| Reading | Titulus | Source of the words |
| --- | --- | --- |
| Lectio I | *Regnum David erit usque in aeternum ante faciem Domini* | 2 Samuel 7:16, recast in the third person |
| Lectio II | *Mysterium temporibus aeternis tacitum nunc manifestum est* | Romans 16:25–26, condensed |
| Evangelium | *Ecce concipies in utero et paries filium* | Luke 1:31 |

The morning Mass of 24 December (no. 200, artifact p. 166) prints the same first
reading with the same titulus in guillemets. The *Ordo*'s index (artifact
p. 515) lists 2 Samuel 7:1–5, 8b–12, 14a, 16 under Sunday Year B and
no. 200 only. The Common of the Blessed Virgin Mary (no. 707.3, artifact p. 379)
offers a shorter 2 Samuel 7:1–5, 8b–11, 16; it is not appointed here.

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. General Instruction loci
are from the United States English, in the states listed below.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `preface-i-of-advent` | Order of Mass no. 33, 2002 artifact p. 311 | not applicable | 9 | Preface I is limited to Masses of the season up to 16 December. The formulary names Preface II alone, and this Sunday never falls before 18 December. No argument may rest on Preface I as this day's text |
| `eucharistic-prayer-with-appointed-preface` | GIRM 365 a–c | permitted | 9 and the Eucharistic Prayer | Unselected among I, II and III. No. 365 b lets Prayer II be used with another Preface than its own; whether its own could replace an appointed seasonal Preface is not settled here and not assumed |
| `eucharistic-prayer-iv-with-preface` | GIRM 365 d: when a Mass has no Preface of its own, and on Sundays in Ordinary Time | not applicable | 9 and the Eucharistic Prayer | Neither condition is met |
| `entrance-or-communion-chant-substitution` | GIRM 48 and 87, four options for each chant | permitted | 1, 10 | Unselected. The Missal antiphons are studied. A sung substitute replaces the antiphon's text at that celebration |
| `psalm-or-acclamation-chant-substitution` | GIRM 61 and 62 a; *Ordo* nos. 173–174 (printed pp. 97–98, artifact pp. 151–152) | permitted | 4, 6 | Unselected. The common Advent response is *Veni, Domine, ad liberandum nos!*; the common psalms are Psalm 25 (24):4bc–5ab, 8–9, 10 and 14 and Psalm 85 (84):9ab–10, 11–12, 13–14. Where one is sung, Psalm 89 is not heard |
| `offertory-chant` | GIRM 74 | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon |
| `sprinkling-rite` | GIRM 51 | ritual substitution | Introductory Rites | Unselected; it adds no proper of this formulary |
| `december-weekday-mass` | Missal rubric before the Masses of 17–24 December, 2002 artifact p. 97; *Normae universales* 42, 59 | not applicable | whole Mass | The Mass of 20 December is not said on the Sunday, which keeps its own |
| `ritual-or-various-needs-mass` | GIRM 372 and 374 | not applicable | whole Mass | Excluded on the Sundays of Advent |
| `concluding-blessing-form` | The formulary's *Adhiberi potest* and the solemn blessings' opening rubric | permitted | 12 | Unselected. Where it is not used, the simple blessing is given |
| `local-proper-calendar` | *Normae universales* 5, 59, 60 | not applicable | whole Mass | No local celebration displaces this Sunday. A local solemnity falling on it is transferred; its date is a local resolution |
| `advent-wreath` | *Book of Blessings* nos. 1511 and 1513, read in a transcription (see below) | not applicable | before Mass or before the Collect | On this Sunday all four candles are lit, with no added rites or prayers. The lighting adds no text |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | *Non dicitur Gloria in excelsis*; GIRM 53 | omitted |
| Creed | *Dicitur Credo*; GIRM 68 | required |
| Homily; Universal Prayer | Authored or locally composed; GIRM 66 requires the homily | not applicable |
| Sequence; proper Eucharistic Prayer insert | None appointed | not applicable |

Colour is violet, by GIRM 346 d and both national calendars; the formulary
prints no colour rubric, and no. 346 f does not extend rose to this Sunday.

## General Instruction states read

Direct requests to the publisher's chapter pages on 7 December 2026 were
answered HTTP 403, once each, and not repeated. The loci were read in the
registered Internet Archive captures, fetched again the same day; each response
was gzip-encoded, and its decompressed bytes matched the registered hash and
length.

| Chapter | Registered capture read | Loci |
| --- | --- | --- |
| II | `artifact.catholic-church.institutio-generalis-missalis-romani.english-us-2011-emended-2021.usccb-chapter-ii-wayback-2026-10-15-b6bc5b79`, 108,769 bytes | 48, 51, 53, 61, 62, 66, 68, 74, 87 |
| VII | `…usccb-chapter-vii-wayback-2026-06-13-e973bb8f`, 58,095 bytes | 365 a–d |
| VIII | `…usccb-chapter-viii-wayback-2026-06-18-dbdf98d9`, 53,258 bytes | 372, 374 |

No. 346 d and f were read in the Latin of the 2002 Missal (p. 52).

## Lawful study-text routes

- **Scripture.** The Douay–Rheims (Challoner) as registered above, labelled as a
  study translation and not the proclaimed text, with the standing notice of
  `guidance/liturgy/postconciliar-propers.md`. Give the psalm as Psalm 89 (88);
  its verse numbers need no conversion in the Douay–Rheims. Show the omissions
  in 2 Samuel, the psalm, Romans and Luke as omissions. Where it differs from the
  proclaimed sense (2 Samuel 7:16 "before thy face"; Psalm 88:4 "my elect";
  Luke 1:28 "blessed art thou among women"; Luke 1:35 "of thee"), say so at the
  verse.
- **Adapted texts.** The Entrance antiphon and the psalm response alter their
  sources, and the Alleluia verse and Communion antiphon cut theirs.
  Douay–Rheims verses may stand beside them as identified sources, with the
  differences stated, and never as the antiphon or response itself. No English
  is composed for them.
- **Latin comparison.** The Clementine Vulgate, public domain; it is not the
  Missal's or the Lectionary's Latin.
- **Orations, Preface and blessing.** Latin incipit and original description,
  cited to the owner. The Latin Collect has a recorded public-domain route
  (owner, *Rights*), unchecked here.
- **Approved English.** Not reproduced. The controlling rights records are named
  by the owner.

## Sources read for this resolution

The library's records were read before anything was fetched. Nine registered
artifacts were fetched whole into ignored scratch space and matched to their
hashes: both national calendars, the 2002 Missal, the 1981 *Ordo*, the
*Notitiae* issue, the ICEL excerpt and the three General Instruction captures.
Four registered states also matched: the readings page above and the *Nova
Vulgata* books of Isaiah
(`artifact.catholic-church.nova-vulgata.vatican-official-web.liber-isaiae-9c9c78c4`),
the Psalms (`…liber-psalmorum-e508ed1c`) and Luke
(`…evangelium-secundum-lucam-e87c89af`).

Read in states the library does not hold. Each is for registration at the
source-registration stage:

| Source | State of 7 December 2026 |
| --- | --- |
| *Nova Vulgata*, 2 Samuel, `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_ii-samuelis_lt.html` | 112,276 bytes, SHA-256 `3cf68c1d448e722964ae6314c64f44f354ca1966e72bfad7a560228af52fd89d` |
| *Nova Vulgata*, Romans, same directory, `nova-vulgata_nt_epist-romanos_lt.html` | 54,236 bytes, SHA-256 `15b774bf498d861bbecf9df1083e90a82f3eb545a5cab2fad448205218970d07` |
| *Book of Blessings* (1989 United States edition), order for an Advent wreath, Catholic Culture transcription, `https://www.catholicculture.org/culture/liturgicalyear/prayers/view.cfm?id=729`; nos. 1509–1518 read | 58,093 bytes, SHA-256 `18896240910d66f16c9ff92e52810d51a853ed0ead4daca93f8e523fbd87bcaf`; four earlier states are registered, and none has these bytes |

Nothing fetched is retained in the repository. No printing of the United States
English altar book was read.

## What remains for research

- **Missal texts.** The early sources of the Collect, the two other prayers,
  both antiphons, Preface II and the blessing (owner, *Outstanding*). The
  Collect's other use on 7 October and the Communion antiphon's on the
  Annunciation are uses in this Missal, not evidence of origin.
- **Texts that carry weight.** The omitted 2 Samuel 7:13 and 14b–15 against the
  promise read; Psalm 89's omitted v. 28 and its lament; the Romans doxology's
  place in the letter and its manuscript history; Luke 1:28, 34–35 and 38 with
  their variants; Isaiah 7:14 and 45:8 in their chapters and in the older Latin
  the antiphons keep.
- **Chronology.** Inputs for the generated Scriptural Date and Location page
  from the edition's verified appointments.
- **Instance, audit and dependencies.** `instance/manifest.md`,
  `propers/verified.md` and `research/review-dependencies.toml`, which must
  declare the owner above and the registry records as source dependencies.
- **Registration.** The three unregistered states above, and any read in
  research, as metadata only, with their bindings.
