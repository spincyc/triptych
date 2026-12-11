# Celebration context and complete appointed inventory

First resolved on 7 December 2026 for the `proper-study` v20 production of
this Claude postconciliar leaf, run `4ff8210409c9cb67`, seeded at commit
`c8455fc486d626fae5b10eca6f1fadcd91cf2da6`, with no research handoff.

Resolved again on 8 December 2026 for the revision run `03c1de71eac2736a` of
`proper-study` v21, seeded at commit
`ccfabe4f94ae94f9ace963447914c885be952d7e`, by `claude-opus-5-5` in a fresh
Claude Code harness subagent. The revision carries the maintainer's request of
8 December 2026 that every issue the first accepted run left standing be fixed.
Its research handoff,
`workflows/reviews/claude-pc-s04-revision-2026-12-08/HANDOFF.md`, was read as a
set of leads, not as verification or a verdict; what this stage checked from it
is recorded under *Research handoff* below. At this resolution the dated
witnesses and the registered book states this record relies on were fetched
again and matched their registered hashes before they were read (the
*Notitiae* issue and the ICEL excerpt, which bear only on the owner's
findings, were not), and the calendar computation was run again. Nothing in
the celebration, cycle, inventory or branches changed. Three statements were
corrected: the General Calendar's December stands on pp. 80–81 of the 2002
Missal, with 20 December on p. 81; the *Ordo*'s word for Isaiah's share of the
Advent prophecies is *praesertim*, "especially"; and the *Ordo*'s index lists
no. 200 under both weekday cycles.

Resolved a third time on 9 December 2026 for the second revision run
`de812c4c88951050` of `proper-study` v21, seeded at commit
`d631329666eda8a665bb50e7212a59ff03623c11`, by `claude-opus-5-5` in a fresh
Claude Code harness subagent. The revision carries the maintainer's request of
9 December 2026 that the major issues left standing by the Advent IV work be
fixed. Its handoff,
`workflows/reviews/claude-pc-s04-second-revision-2026-12-09/HANDOFF.md`, was
read as leads; what this stage checked from it is under *Research handoffs*.
Both national calendars, the readings page and the 2002 Missal were fetched
again and matched their registered hashes and lengths before they were read,
and the calendar computation was run again. Nothing in the celebration, cycle,
inventory or branches changed. Two statements were corrected. The shared
owner's Preface II summary, revised before this run, now follows the Latin and
gives "awaited", with "carried" as the second sense of *sustinuit*; inventory
row 9 no longer reports "bore". And the Preface's title and rubric (Order of
Mass no. 34) stand on artifact p. 311 of the 2002 Missal, while its text,
*sustinuit* and the closing petition included, is on p. 312; the second
resolution's handoff table cited p. 311 for both.

Resolved a fourth time on 10 December 2026 for the third revision run
`5b57cb77a7471c9a` of `proper-study` v21, seeded at commit
`0a520b77f38758572c9008881c4424bec967e9ea`, by `claude-opus-5-5` in a fresh
Claude Code harness subagent. The revision carries the maintainer's request of
10 December 2026 that the known issues left by the Advent IV work be fixed. Its
handoff, `workflows/reviews/claude-pc-s04-third-revision-2026-12-10/HANDOFF.md`,
was read as leads; what this stage checked from it is under *Research
handoffs*. Both national calendars and the 2002 Missal were fetched again and
matched their registered hashes and lengths before they were read; the readings
page returned a state the library does not hold (see *Sources read*). The
calendar computation was run again. Nothing in the celebration, cycle,
inventory or branches changed. One statement was added and one corrected. The
optional Solemn Blessing's second invocation reads *in fide stabiles, spe
gaudentes, et in caritate efficaces* in the 2002 Missal (p. 370), and the 2008
*Variationes* list no change to it. The shared owner's row, revised on
10 December 2026 before this run, gave *sollicitos* and "solicitous", which the
Missal does not have; inventory row 12 now records the Latin. (Research,
10 December 2026: the owner corrected that row the same morning, after this
resolution was written, in commit `719ea2559f`; it now reads *efficaces*.) And the
statements on the approved English under *Identity* and *Lawful study-text
routes* now say only what was checked: that translation has not been read at
any resolution, and nothing here was compared with it.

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
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S04-B`, and [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S04-B` with the Fourth Week's ferial note, both added at the first resolution and noted in the registry [README](../../../registry/README.md); read again on 8, 9 and 10 December 2026 and unchanged. Adopted as the stable registry lists it |
| Canonical Missal owner | [Fourth Sunday of Advent](../../shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md), at the registry-fixed path, opened at the first resolution and shared with Years A and C. It alone carries the formulary's witnesses, locators, variation check and rights disposition; this record cites it. Its Preface row was revised on 9 December 2026, before the second revision run, to summarise the Latin. Its Solemn Blessing row was revised on 10 December 2026, before the third, with a Latin word the Missal does not have, and corrected the same day (`719ea2559f`, after this resolution was written): it now gives *in caritate efficaces*, as inventory row 12 does. The same commit rewrote its Prayer after Communion row from the Latin (research, 10 December 2026) |
| Build edge | Declared in the collection Makefile against `$(POSTCONCILIAR_US_ROOT)` for this identity's study, `-synthesis` and `-homily` PDFs. On 8, 9 and 10 December 2026 `make -n -p PROVIDER=claude` resolved it to the owner above. No Makefile change is needed |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America*, English, implemented 27 November 2011; Latin base *Missale Romanum*, editio typica tertia (2002), in its *reimpressio emendata* (2008) |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition, Volume I, no. 11; based on the *Ordo lectionum Missae*, editio typica altera (1981) |
| Other controlling books | *General Instruction of the Roman Missal*, United States English edition, in the states listed below; *Normae universales* and *Calendarium Romanum generale* in the Latin printed in the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and for 2027 |
| Territory | Dioceses of the United States of America, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, and none is applied |
| Language | The approved United States English governs the celebration. This production is not to print it or paraphrase it closely: Scripture appears in the public-domain Douay–Rheims (Challoner) as a study translation; orations, Preface and blessing by Latin incipit and description. The approved English has not been read at any resolution, so no description in the records has been compared with it |
| Publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 7 December 2026 by `guidance/liturgy/propers-production-plan.md`; that authorization line still stands and covers this revision of the published leaf. The plan's reference-only scope still authorizes no target, so this leaf is not reference-only |
| Requested study cycle | Year B, stated by the identity |
| Cycle appointed on the date | Year B. 20 December 2026 falls in the liturgical year that began on 29 November 2026 and ends in 2027; `2027 mod 3 = 2`. The requested and appointed cycles coincide |
| Homily audience | Adult parish assembly |

The finding-aid index `src/sources/calendars/postconciliar/propers.yaml` carries
this Mass as `advent-4`. Its Year B citations agree with the *Ordo* read below,
and it gives both antiphons without *Cf.*, as the Latin does. It says itself
that neither antiphon was read, and it lists no Preface or blessing. It is a
lead; this record controls.

## Occurrence on 20 December 2026

**Computation (finding aid only).** Run again on 8, 9 and 10 December 2026
with the same result as on 7 December. `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-20 --json` returns `advent-4` (First Sunday of
Advent + 21) as the only candidate; Sunday cycle B, weekday cycle I, liturgical
year 2027, nothing unresolved. `tools/tpt calendar-rubrics day` for the same
date returns `advent-4` as the settled winner at place 2, with no loser. On
10 December the rubrics model was first generated from the tracked calendar
sources into ignored scratch space (`calendar-days structure` and
`calendar-rubrics structure` with `--out`), because the workspace browser data
did not then hold it.

**Precedence.** Read in the Latin printed in the registered 2002 Missal
artifact: *Normae universales* no. 5 (physical pp. 64–65), by which the Sundays
of Advent take precedence over every feast of the Lord and every solemnity;
no. 42 (p. 68), which orders the weekdays of 17 to 24 December more directly to
preparing the Nativity; and no. 59 (pp. 70–71), where the Sundays of Advent stand
at place 2 and those weekdays at place 9. The *Calendarium Romanum generale*
begins December at the foot of p. 80 and continues on p. 81 (the first
resolution cited p. 80 alone). It inscribes nothing on 20 December; its nearest
entries are 21 December, Saint Peter Canisius, and 23 December, Saint John of
Kanty, both without a rank. The formulary stands on pp. 96–97. The Missal's
rubric before the Masses of 17–24 December, which follows it, says they are
used on their days *excepta dominica, quae suam Missam retinet* (p. 97). The
Mass of 20 December is therefore not said on this Sunday, and nothing is
commemorated.

**Dated official witnesses.**

| Witness | Identity and check (7 December 2026, and again 8, 9 and 10 December 2026) | What it states |
| --- | --- | --- |
| USCCB *Liturgical Calendar* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; on each day a fresh copy matched SHA-256 `d7997b57…` and 662,348 bytes before reading. Restricted; not retained | Printed p. 13 (PDF p. 15), text layer: 20 December, Sunday, Fourth Sunday of Advent, violet; 2 Sm 7:1-5, 8b-12, 14a, 16 / Rom 16:25-27 / Lk 1:26-38; (11); Psalter Week IV. No other celebration. Its table on printed p. 5 gives Year B from 29 November 2026 to 21 November 2027. On 9 December the same page was also read for 25 December: Friday, the Nativity of the Lord, five days after this Sunday |
| USCCB *Liturgical Calendar* 2026 | `…2026.usccb-pdf-4bd9add0`; on each day a fresh copy matched SHA-256 `4bd9add0…` and 839,777 bytes. Restricted; not retained | Printed p. 47 (PDF p. 49), text layer: the same entry |
| USCCB readings page for 20 December 2026, `https://bible.usccb.org/bible/readings/122026.cfm` | Direct request on each of the first three days, HTTP 200, 56,605 bytes, SHA-256 `743c0ba1c031d800c822289a6496faab89ecb3e8eae47d2e13fe50b817f52518`, hashed before reading. It is the state registered as `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-03-page-for-2026-12-20.lectionary-11-743c0ba1`, byte for byte. On 10 December the same request returned HTTP 200 with other bytes (see *Sources read*); the registered state remains the evidence. Restricted; no wording retained | Fourth Sunday of Advent; Lectionary 11; 2 Samuel 7:1-5, 8b-12, 14a, 16; Psalm 89:2-3, 4-5, 27, 29 with response (2a); Romans 16:25-27; Alleluia Luke 1:38; Luke 1:26-38. One form of every unit, and no "Or" alternative. The state of 10 December says the same |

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
(fresh copy, SHA-256 `ed4bc14e…`, 21,487,058 bytes, matched before reading on
7 December and again on 8 December 2026, when no. 11 and no. 93 were read again
in the page images).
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
| 9 | `preface` | Preface II of Advent, *De duplici exspectatione Christi*; owner | Opens the Eucharistic Prayer. The formulary names Preface II alone, and its rubric (Order of Mass no. 34, 2002 artifact p. 311) assigns it to 17–24 December; the text follows on p. 312. Its clause on the Virgin Mother, *ineffabili dilectione sustinuit*, can mean that she awaited him or that she carried him; the owner's summary, revised on 9 December 2026, gives "awaited" and names "carried" as the second sense. Its closing petition, *ut et in oratione pervigiles et in suis inveniat laudibus exsultantes*, is described from the Latin, never in the approved English (see *Research handoffs*) | required |
| 10 | `communion-antiphon` | *Ecce Virgo concipiet*, Isaiah 7:14; owner | At Communion. The verse from *Ecce*, printed without *Cf.*; one antiphon only | required |
| 11 | `prayer-after-communion` | *Sumpto pignore redemptionis aeternae*; owner | Concludes the Communion Rite. Addressed to the Father (*quaesumus, omnipotens Deus*); its printed conclusion, *Qui vivit et regnat in saecula saeculorum*, is said of the Son, whose birth its last words name | required |
| 12 | `solemn-blessing` | *In Adventu*, *Omnipotens et misericors Deus, cuius Unigeniti adventum*; owner | Concluding Rites, in place of the simple blessing. Three invocations, each answered *Amen*. The second reads *in fide stabiles, spe gaudentes, et in caritate efficaces* (2002 artifact p. 370, the formulary's "p. 606", read in the page image on 10 December 2026); the 2008 *Variationes* list no change to it. The owner row's *sollicitos*, not the Missal's word, was corrected to *efficaces* on 10 December 2026 after this resolution (`719ea2559f`; checked by research). Describe it from the Latin, *efficaces* included | optional |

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
birth; it says that the Old Testament readings are prophecies of the Messiah and
the messianic time, *praesertim ex libro Isaiae*, "especially from the book of
Isaiah"; and the apostolic readings offer exhortations and proclamations suited
to the season. This year's Old Testament reading is from Second Samuel. The
first resolution rendered *praesertim* "chiefly"; "especially" is the word, and
the record now uses it. The three readings are therefore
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
p. 515, printed p. 461) lists 2 Samuel 7:1–5, 8b–12, 14a, 16 as no. 11 under
Sunday Year B and as no. 200 under both weekday cycles (the first resolution
named no. 200 without the two weekday columns). The Common of the Blessed
Virgin Mary (no. 707.3, artifact p. 379) offers a shorter 2 Samuel 7:1–5,
8b–11, 16; it is not appointed here.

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
length. On 8 December 2026 the three captures were fetched again, their
decompressed bytes matched the same hashes and lengths, and every locus in the
table was read again with the same result.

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
  verse. Quote only the bound Challoner text. Where it and the 1899 American
  Douay–Rheims (`src/sources/bibles/douay-rheims-american-1899`, not bound to
  this leaf) differ, the American wording is not to be quoted as the
  Douay–Rheims: at Psalm 88:39, outside the appointed verses, the Challoner
  text reads "thou hast been angry with my anointed" and the 1899 text "with
  thy anointed" (both checked 8 December 2026; the Clementine has *distulisti
  christum tuum*).
- **Adapted texts.** The Entrance antiphon and the psalm response alter their
  sources, and the Alleluia verse and Communion antiphon cut theirs.
  Douay–Rheims verses may stand beside them as identified sources, with the
  differences stated, and never as the antiphon or response itself. No English
  is composed for them.
- **Latin comparison.** The Clementine Vulgate, public domain; it is not the
  Missal's or the Lectionary's Latin.
- **Orations, Preface and blessing.** Latin incipit and original description,
  cited to the owner. The description says, in the editor's own words and
  keyed to the Latin, what the prayer asks; it is not an English rendering of
  the prayer's clauses (`guidance/liturgy/postconciliar-propers.md`, *Published
  text and English*). A short Latin phrase may be quoted where the argument
  turns on it. The Latin Collect has a recorded public-domain route (owner,
  *Rights*), unchecked here.
- **Approved English.** Not to be reproduced or closely paraphrased. It has not
  been read at any resolution, so this record cannot say that a description
  differs from it; where a reviewer reports a coincidence, the description is
  rewritten from the Latin. The controlling rights records are named by the
  owner.

## Sources read for this resolution

The library's records were read before anything was fetched.

**7 December 2026.** Nine registered artifacts were fetched whole into ignored
scratch space and matched to their hashes: both national calendars, the 2002
Missal, the 1981 *Ordo*, the *Notitiae* issue, the ICEL excerpt and the three
General Instruction captures. Four registered states also matched: the readings
page above and the *Nova Vulgata* books of Isaiah
(`artifact.catholic-church.nova-vulgata.vatican-official-web.liber-isaiae-9c9c78c4`),
the Psalms (`…liber-psalmorum-e508ed1c`) and Luke
(`…evangelium-secundum-lucam-e87c89af`). Three states the library did not then
hold were read and have since been registered: the *Nova Vulgata* 2 Samuel
(`…liber-ii-samuelis-3cf68c1d`) and Romans (`…epistula-ad-romanos-15b774bf`),
and the Catholic Culture transcription of the *Book of Blessings* order for an
Advent wreath, nos. 1509–1518
(`artifact.catholic-church.de-benedictionibus.2026-12-07-catholic-culture-1989-us-transcription.advent-wreath-html-18896240`).

**8 December 2026.** Fetched again into ignored scratch space, and matched to
their registered hashes and lengths before reading: both national calendars,
the readings page, the 2002 Missal
(`artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`,
3,333,382 bytes; read at pp. 52, 64–65, 68, 70–71, 80–81, 96–97 and 311), the
1981 *Ordo* (read in page images at artifact pp. 40, 62 and 515, and in its
optical text layer, a discovery aid only, at pp. 33, 49, 151, 166 and 379), the
three General Instruction captures and all five *Nova Vulgata* states above.
In the *Nova Vulgata* the readings this record cites were found again:
2 Samuel 7:1 *cum sedisset rex* and 7:16 *ante faciem meam*; Romans "(24)"
with no text; Psalm 88 (89):4 *electo meo* and v. 27 *refugium salutis meae*;
Luke 1:28 without *benedicta tu in mulieribus* and 1:35 without *ex te*; Isaiah
45:8 *pluant iustitiam* and 7:14 *vocabit*. The tracked Clementine and
Douay–Rheims were read again in the repository at 2 Samuel 7:1 and 16, Psalm
88:2, 4, 27 and 39, Isaiah 7:14 and 45:8, Luke 1:28, 35 and 38 and Romans
16:24–25, with the readings this record reports; the King James Version was not
read again. The *Notitiae* issue and the ICEL excerpt, which bear only on the
owner's findings, were not fetched again.

One state read on 8 December 2026 is not held by the library and is for
registration at the source-registration stage:

| Source | State of 8 December 2026 |
| --- | --- |
| *Book of Blessings* (1989 United States edition), order for an Advent wreath, Catholic Culture transcription, `https://www.catholicculture.org/culture/liturgicalyear/prayers/view.cfm?id=729`; nos. 1511 and 1513 read | 58,170 bytes, SHA-256 `f6567b0909ac2264319712d2eb25e2a9c9a12a82bf28981caa04194983aaf155`. Five earlier states are registered (23, 26 and 30 November and 3 and 7 December 2026), and none has these bytes. Nos. 1511 and 1513 say what the 7 December state says; the page's bytes change from day to day around the same text. The 7 December state remains sufficient evidence for the `advent-wreath` row |

**9 December 2026.** Fetched again into ignored scratch space, and matched to
their registered hashes and lengths before reading: both national calendars
(2027 read at printed p. 13 for 20 and 25 December; 2026 at printed p. 47),
the readings page (its unit headings and citations read again, with no "Or"
alternative) and the 2002 Missal (read at pp. 96–97 for the formulary, its
*Credo* and *Gloria* rubrics and the rubric before the Masses of 17–24
December, and at pp. 311–312 for Order of Mass nos. 33 and 34 and the text of
Preface II). The registry rows were read again in the repository. The 1981
*Ordo*, the General Instruction captures, the *Nova Vulgata* states, the
*Notitiae* issue, the ICEL excerpt and the *Book of Blessings* transcription
were not fetched again, and the tracked Clementine, Douay–Rheims and King James
texts were not read again: no lead of this revision bears on what this record
took from them.

**10 December 2026.** Fetched again into ignored scratch space, and matched to
their registered hashes and lengths before reading: both national calendars
(2027 at printed p. 13, 2026 at printed p. 47, each for 20 December), the 2002
Missal (p. 97 for the Prayer after Communion, the blessing rubric
*Adhiberi potest formula benedictionis sollemnis, p. 606* and the rubric before
the Masses of 17–24 December; p. 370 for the *Benedictiones sollemnes*, I.1
*In Adventu*, in the page image at 110 dpi and in the text layer) and the
*Notitiae* issue
(`artifact.holy-see.notitiae.volume-44-numbers-503-504-2008.official-pdf-74c8d174`,
1,280,566 bytes; artifact p. 54, journal p. 372, page image, the *Variationes*
for the *Ordo Missae*: entries at printed pp. 513, 530, 581, 605 and 616 and
none at p. 606). The registry rows and the leaf's generated chronology page,
table and annotations were read in the repository. The 1981 *Ordo*, the General
Instruction captures, the *Nova Vulgata* states, the ICEL excerpt and the *Book
of Blessings* transcription were not fetched again, and the tracked Clementine,
Douay–Rheims and King James texts were not read again: no lead of this
revision bears on what this record took from them.

One state read on 10 December 2026 is not held by the library and is for
registration at the source-registration stage:

| Source | State of 10 December 2026 |
| --- | --- |
| USCCB readings page for 20 December 2026, `https://bible.usccb.org/bible/readings/122026.cfm` | 56,592 bytes, SHA-256 `3f663810b3727c9591b4e399789a0b46e3cdb3d6411f893204e966ca17fa4d41`. Its title, Lectionary number, five unit headings and citations, response citation (2a) and the absence of an "Or" alternative are those of the registered state of 3 December (`…lectionary-11-743c0ba1`), which remains sufficient evidence for this record. Restricted; no wording retained |

Nothing fetched is retained in the repository. No printing of the United States
English altar book was read, and the approved English of no oration, Preface or
blessing has been read at any resolution of this record.

## Research handoffs

### Third revision, 10 December 2026

The handoff for run `5b57cb77a7471c9a` lists seven advisories recorded by run
`de812c4c88951050` (STU-021, STU-022, STU-023, SYN-010, WEB-004, RES-019 and
RES-020), the observations recorded beside them, and four changes made before
this run. None of it changes the celebration, the cycle, the inventory or the
branches. This stage checked the leads that touch this record against the
sources:

| Lead | Checked here | Result |
| --- | --- | --- |
| The shared owner's Solemn Blessing row now describes the second invocation "from the Latin", *in fide stabiles, spe gaudentes, et in caritate sollicitos*, "steadfast in faith, rejoicing in hope and solicitous in charity" | 2002 Missal p. 370, page image and text layer; *Notitiae* 44 (2008), journal p. 372, page image | **Not borne out.** The Missal reads *in caritate efficaces*. *Sollicitos* is not in the blessing, and the 2008 *Variationes* for the *Ordo Missae* list no change at p. 606, the formulary's cross-reference. The word entered the owner row from the second revision's synthesis-review observation, which quoted the invocation's Latin with no page of the Missal. The owner's earlier "active in charity" was a rendering of *efficaces*; whether it is also the approved English's word was not checked, because that translation was not read. The handoff's direction stands in its purpose: the study, the concise study and the homily describe the invocation from the Latin and use neither "active in charity" nor "firm in faith". But the Latin they describe is *efficaces* ("effective", "fruitful"), not *sollicitos*, so "solicitous" is not to be printed. The owner row is not this leaf's to change; inventory row 12 records the Latin. Research, 10 December 2026: the owner row was corrected the same day, after this resolution (`719ea2559f`), and now gives *efficaces*, "effective in charity" |
| `orientation-v4` amendment: the First Reading cell keeps the appointment's book name | `research/chronology-table.tex`, `research/chronology-annotations.tex`, `generated/scriptural-date-location.tex`; `proper-components.toml` | Confirmed. The passage cell prints "First Reading: 2 Samuel 7:1–5, 8b–12, 14a, 16"; the composition row keeps "2 Samuel (2 Kings)". The leaf still declares `chronology_presentation = "orientation-v4"`. The chronology record also pins the owner's hash, so any later repair of the owner row moves that pin again |
| RES-020: Alphonsus Liguori's standing | `src/sources/inventories/author-standing-v1.toml`, row `alphonsus-liguori` | Confirmed: standing `doctor`, on the basis of his declaration as Doctor in 1871. The stale clauses in `interpretations.md` and `source-dispositions.toml` are research's to repair |
| RES-019: descriptions of the orations must not render the approved English, and records must claim only what was checked | This record's *Identity* and *Lawful study-text routes*; inventory rows 9, 11 and 12; 2002 Missal p. 97 | This record gives the Prayer after Communion by incipit only, and its Latin is as row 11 and the second revision's table report. Its own statements on the approved English claimed that nothing here reproduces it; they now say that it was not read and nothing was compared with it, and the oration route now says that a description is not a rendering of the prayer's clauses. The owner row's description of *Sumpto pignore* opened with an English rendering of its first clause; that, and `scope.md` section 9 and the rows RES-019 names, are not this record's. Research, 10 December 2026: the owner row was rewritten from the Latin in `719ea2559f` |

The other leads are not this record's and were not verified here: STU-021,
STU-022 and STU-023 (the apparatus's relations paragraph and the Bernard and
Irenaeus sentences), SYN-010 (Aquinas's *vocabis tu, Juda* in the concise
study), WEB-004 (the unexpanded Aquinas locator), and the observations on
Bede's critical numbering, the Honorius binding, the Migne numbering of Bede's
homily, the second interpretation's map row for the blessing, the web record,
and the study observations the reviewers recorded as checked. Each is listed
under *What remains for research* or belongs to its author stage.

### Second revision, 9 December 2026

The handoff for run `de812c4c88951050` lists six advisories and two lesser
findings recorded by run `03c1de71eac2736a`, two observations, and the changes
made to the shared owner and the author-standing registry before this run. None
of it changes the celebration, the cycle, the inventory or the branches. This
stage checked the leads that touch this record against the sources:

| Lead | Checked here | Result |
| --- | --- | --- |
| The shared owner's Preface row now summarises the Latin | Owner record against the 2002 Missal p. 312 | Confirmed. Its "awaited", with "carried" as *sustinuit*'s second sense, and its "keeping vigil in prayer and rejoicing in his praises" render *Virgo Mater ineffabili dilectione sustinuit* and *ut et in oratione pervigiles et in suis inveniat laudibus exsultantes*. Inventory row 9 no longer reports "bore" |
| STU-017: the Latin of the Preface's closing petition | 2002 Missal p. 312 | Confirmed as the finding quotes it, with *laudibus* plural. Whether the study's English reproduces the approved translation was not checked here, because that translation was not read; inventory row 9 now records that the petition is described from the Latin. The repair belongs to the study, concise study and research records (see *What remains for research*) |
| HOM-001: the Latin of the Prayer after Communion, and the feast's nearness | 2002 Missal p. 97; 2027 calendar printed p. 13 | Confirmed: *Sumpto pignore redemptionis aeternae … ut quanto magis dies salutiferae festivitatis accedit, tanto devotius proficiamus ad Filii tui digne nativitatis mysterium celebrandum*, ending *Qui vivit et regnat in saecula saeculorum*. The Nativity falls on Friday 25 December 2026, five days after this Sunday. The homily's sentence is its author's repair |
| STU-018: where the Romans doxology stands | *Boundary checks* above, not reread | This record bounds the reading at 16:25–27; the earlier resolutions found no doxology at Clementine 14:23 or 15:33. Where Chrysostom reads it, and the place of Homily 27 in his series, are for research at the bound edition |
| `author-standing-v1.toml` rows for Alphonsus Liguori, Hippolytus and Pius XI | Not this record's | Standing bears on carrying authors, not on the celebration; left to research |

The other leads are not this record's and were not verified here: RES-017
(Bernard and Rupert in the summary cells), SYN-009 (two bounds in the concise
study), STU-019 (Bede's homily numbering), STU-020 (Chrysologus in the third
lane's carrying authors), RES-018 (the Peter of Celle and Honorius sermons and
the Honorius locator), and the observations on the provenance header of
`source-bindings.toml` and on the concise themes page. Each is listed under
*What remains for research* or belongs to its author stage.

### First revision, 8 December 2026

The handoff for run `03c1de71eac2736a`,
`workflows/reviews/claude-pc-s04-revision-2026-12-08/HANDOFF.md`, listed the
standing findings of run `4ff8210409c9cb67` and the shared-tool changes made
before that run. None of it changed the celebration, the cycle, the inventory
or the branches. That resolution checked the leads that touch this record
against the sources:

| Lead | Checked here | Result |
| --- | --- | --- |
| STU-016: the *Ordo*'s word is *praesertim* | *Ordo* no. 93, artifact p. 40, page image | Confirmed: *praesertim ex libro Isaiae*. This record's "chiefly" is now "especially". The study's sentence is the author's repair |
| STU-014: the Prayer after Communion is addressed to the Father, and *Qui vivit et regnat* is said of the Son | 2002 Missal p. 97 | Confirmed; inventory row 11 now says so. The study's clause is the author's repair |
| STU-013: Preface II's *sustinuit* | 2002 Missal pp. 311–312 (title *De duplici exspectatione Christi* on p. 311; *Virgo Mater ineffabili dilectione sustinuit* on p. 312; this row first cited p. 311 for both) | The word and the title are as reported. Inventory row 9 records both senses; the choice of rendering is for research and the study. The shared owner's summary ("bore") was the owner's own wording and was not changed here; it was revised on 9 December 2026 (see above) |
| SYN-008: Psalm 88:39 in the bound Douay–Rheims | Tracked Challoner and 1899 American texts | Confirmed: Challoner "my anointed", 1899 "thy anointed". Recorded under *Lawful study-text routes*. The concise study and its production entry are the synthesis author's repair |
| `orientation-v4` | `proper-components.toml` | The leaf declares it. No chronology input changes at this stage |

The other leads were not this record's and were not verified at that
resolution; they went to that run's research and author stages:
STU-015 (Irenaeus III.21.6), HOM-006 (George Wilson as translator of *The City
of God* XVII), HOM-010 and HOM-011 (the homily and its note), the Haydock
locator for Psalm 88 (89), and the observations on the Eusebius scholium, the
bindings' `loci` keys, the provenance headers of the two binding records and
the Romans row of the chronology table.

## What remains for research

- **Missal texts.** The early sources of the Collect, the two other prayers,
  both antiphons, Preface II and the blessing (owner, *Outstanding*). The
  Collect's other use on 7 October and the Communion antiphon's on the
  Annunciation are uses in this Missal, not evidence of origin. The first
  revision settled the sense of Preface II's *sustinuit* (STU-013): "awaited"
  first, "carried" as the second sense, now also the owner's order.
- **Texts that carry weight.** The omitted 2 Samuel 7:13 and 14b–15 against the
  promise read; Psalm 89's omitted v. 28 and its lament; the Romans doxology's
  place in the letter and its manuscript history; Luke 1:28, 34–35 and 38 with
  their variants; Isaiah 7:14 and 45:8 in their chapters and in the older Latin
  the antiphons keep.
- **Findings of the third revision (10 December 2026).** Each to be checked at
  its bound locus before repair, and left standing with a reason where the
  source does not bear it out. For research: RES-019 (the Prayer after
  Communion described in Reading 1's and Reading 3's map rows by an English
  rendering of its opening clause, and `scope.md` section 9's statement that
  the records do not reproduce the approved English) and RES-020 (the stale
  no-standing clauses for Alphonsus in `interpretations.md` and
  `source-dispositions.toml`), with the research observations beside them: the
  unnamed secondary pages that report Bede's critical number I.3, and the
  Honorius binding's context. For the authors: STU-021, STU-022, STU-023,
  SYN-010 and WEB-004.
- **The Solemn Blessing's second invocation.** The study (05, the blessing
  note), the concise inventory and themes page, and any research row that
  describes it should render *in caritate efficaces* from the Latin (inventory
  row 12), not *sollicitos*, and print neither "active in charity" nor "firm in
  faith". A study-review observation reports that the second interpretation's
  map row in `interpretations.md` says that lane touches the blessing while
  its prose does not; research decides whether the row changes.
- **Records already settled.** The second revision's research stage brought
  the Preface entries in `scope.md` and `interpretations.md` into line with
  the owner's revised summary (`scope.md` section 3.9, *Revision of
  9 December 2026*). One item in `scope.md`'s closing lists still describes
  the *Book of Blessings* state of 8 December as awaiting registration from
  this record; it is registered
  (`src/sources/works/catholic-church/de-benedictionibus/editions/2026-12-08-catholic-culture-1989-us-transcription/`).
- **Chronology.** The leaf's inputs stand; the record and annotations were
  regenerated before the second and third revision runs, to re-pin the owner's
  new hash and, on 10 December, to apply the `orientation-v4` amendment. If
  research changes the chronology record, or the owner row is repaired
  (it was, in `719ea2559f`, which regenerated both; research, 10 December 2026),
  regenerate with `--presentation orientation-v4`.
- **Instance, audit and dependencies.** `research/review-dependencies.toml`
  already declares the owner above and the registry records as source
  dependencies, and `instance/manifest.md` and `propers/verified.md` name the
  owner. Research confirms them against this record.
- **Registration.** The states read on 9 December matched registered hashes,
  and the *Book of Blessings* state of 8 December has since been registered.
  Of the states read on 10 December, all matched registered hashes except the
  readings page, whose new state is listed under *Sources read* for
  registration. Any source read in research is registered as metadata only,
  with its binding.
