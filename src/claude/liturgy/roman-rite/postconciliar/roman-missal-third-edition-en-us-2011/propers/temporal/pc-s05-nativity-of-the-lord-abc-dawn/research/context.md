# Celebration context and complete appointed inventory

Resolved for this Claude postconciliar leaf on 23 December 2026 by Claude Opus
5.6 (`claude-opus-5-6`), in run `7fee0ad035669186` of `proper-study` v24. This
is the leaf's first record.

Every authority was read for this Mass. No other provider's leaf, shared owner,
production record or release record was opened. The research and identity
records of this provider's Vigil guide were read for their form and as leads to
witnesses; nothing here rests on them. Nothing about what this Mass appoints
comes from the 1962 calendar, Missal or propers; the 1862 Missal is named only
for the history of particular texts. This record settles what is studied.
Research read it against its sources and corrected it on 23 and 24 December: every
statement that rested on an archived copy of a readings page has been withdrawn,
and the *Nova Vulgata* was read again at the appointed verses of Isaiah, the
psalm and Luke. After review it also stated the two Greek forms of Luke 2:17 and bound every
authority named here that settles a branch, the cycle or the obligation.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn`; calendar family `postconciliar`, path family `temporal` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S05`, Nativity of the Lord; keys `PC-S05-ABC-VIGIL`, `PC-S05-ABC-NIGHT`, `PC-S05-ABC-DAWN`, `PC-S05-ABC-DAY` for Lectionary nos. 13, 14, 15, 16 |
| Formula key and slug | `PC-S05-ABC-DAWN`; the slug is the stem plus `-abc` (verified common coverage) and `-dawn` (the appointed form). The `ABC` coverage is confirmed below under *Cycle*. Every reading has one form, so no element is divided |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S05-ABC-DAWN`, and [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S05-ABC-DAWN`, both added on 23 December 2026 and noted in the registry [README](../../../registry/README.md). Adopted as the stable registry lists it |
| Canonical Missal owner | [Nativity of the Lord](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md), at the registry-fixed path, shared by the four Nativity targets. For this Mass it gives the place of the formulary, the collated Prefaces, *Communicantes*, solemn blessing and calendar norms, and the 2008 change to the Entrance antiphon's locator. It does not collate the Dawn antiphons, orations, conclusions or rubrics, and it is closed to edits during this production. Those are collated from the same witnesses in this leaf's own [composition audit](../propers/verified.md) |
| Build edge | Declared by discovery. The Makefile asks the registered-target resolver for each postconciliar leaf's owner and makes that owner a prerequisite of its documents. On 23 December 2026 `registered_target` returned `temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md` for this leaf, which is the owner above. No Makefile change is needed |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America*, English, implemented 27 November 2011; Latin base *Missale Romanum*, editio typica tertia (2002), in its *reimpressio emendata* (2008). The United States book was read in a registered third-party file whose publisher and transmission are unauthenticated |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition, Volume I, no. 15; based on the *Ordo lectionum Missae*, editio typica altera (1981) |
| Other controlling books | *General Instruction of the Roman Missal*, United States English, in the states listed below and in the altar book, and its Latin in the 2002 Missal; *Normae universales* and *Calendarium Romanum generale* in the Latin of the 2002 Missal and the English of the altar book; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and for 2027; the *Code of Canon Law*, cann. 1246 and 1248, for the obligation only |
| Territory | Dioceses of the United States of America, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, and none is applied. The 2027 calendar's note 4 (printed p. 6) records that Christmas remains a holyday of obligation in the State of Hawaii as well |
| Language | The approved United States English governs the celebration. This production is not to print it or paraphrase it closely: Scripture appears in the public-domain Douay–Rheims (Challoner) as a study translation; the antiphons in Latin where a public-domain route allows it; the orations, Prefaces, *Communicantes* and blessing by Latin incipit and description. The approved English was read for comparison only and is not retained |
| Publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 16 December 2026 by `guidance/liturgy/propers-production-plan.md`, and extended on 23 December 2026 to publication once the set is accepted, its record archived and the deployment checks pass. The plan's reference-only scope authorizes no target, so this leaf is not reference-only |
| Requested study cycle | `ABC`, stated by the identity: one target covers Years A, B and C |
| Cycle appointed on the date | Year B. 25 December 2026 falls in the liturgical year that began on 29 November 2026 and ends in 2027; `2027 mod 3 = 2`; the 2027 calendar's table (printed p. 5) gives Year B from 29 November 2026 to 21 November 2027. No. 15 is the same in every year, so the requested coverage and the appointed cycle do not conflict: the manifest records both |
| Homily audience | Adult parish assembly |

**Cycle.** The *Ordo* prints no. 15 once, with no division by year (printed
p. 12). The national calendars give the same Dawn readings and number for
Thursday 25 December 2025, in Year A (2026 calendar printed p. 13), for Friday
25 December 2026, in Year B (2026 calendar printed p. 47; 2027 calendar printed
p. 13), and for Saturday 25 December 2027, in Year C (2027 calendar printed
p. 48). The Missal prints one Dawn formulary for every year. Direct collation
therefore supports the registry's `ABC` coverage, and its fail-closed rule for a
cycle-dependent `ABC` target is not triggered.

The finding-aid index `src/sources/calendars/postconciliar/propers.yaml`
carries this Mass as the `dawn` form of `nativity`. Its readings, psalm verses
and Alleluia citation agree with the *Ordo*. It holds Preface I as its one
option and says that II and III are permitted. It cites both antiphons without
the Missal's *Cf.*, though each adapts its source. It does not give the psalm's
response. Its mass-level note still says that the antiphons were not read, while
the dated note on the Entrance antiphon records its Latin as admitted on
14 November 2026. The index is a lead; this record controls.

## Occurrence on 25 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-25 --json`, run on 23 December 2026, returned two
candidates, `nativity` (temporal) and `nativity-lord` (fixed date), unranked and
with no appointed key; Sunday cycle B, liturgical year 2027, nothing
unresolved. The two keys are the same solemnity. The companion rubrics tool was
not used: it needs a generated structure that this stage does not build.

**Precedence.** Read in the Latin printed in the registered 2002 Missal
artifact and checked against the English of the altar book (nos. 3, 11, 33–34
and 59 at printed pp. 110, 111, 113 and 119; the calendar at p. 132), which
agrees. *Normae universales* no. 34 (physical p. 67): on the day of the Nativity
Mass may be celebrated three times, in the night, at dawn and during the day,
by the ancient Roman tradition. No. 33 (p. 67): Christmas Time runs from First
Vespers of the Nativity. No. 59 (p. 70): the Nativity stands at place 2. The
*Calendarium Romanum generale* (p. 81) inscribes *In Nativitate Domini*,
*Sollemnitas*, on 25 December. Nothing displaces it, and nothing is
commemorated.

**Time of the Mass.** The Missal heads the formulary *Ad Missam in aurora*. The
three-Mass rubric stands under *Ad Missam in nocte* (p. 104), and General
Instruction no. 204 c (Latin, p. 37) allows a priest to celebrate or
concelebrate three Masses on the Nativity provided each is celebrated at its own
time. The books read name no clock hour for dawn, and this record supplies none.

**Dated official witnesses.**

| Witness | Identity and check (23 December 2026) | What it states |
| --- | --- | --- |
| USCCB *Liturgical Calendar* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; a fresh copy matched SHA-256 `d7997b57…` and 662,348 bytes before reading. Restricted; not retained | Printed p. 13 (PDF p. 15), text layer: 25 December, Friday, THE NATIVITY OF THE LORD (Christmas), white, Solemnity, [Holyday of Obligation]; *Dawn:* Is 62:11-12/Ti 3:4-7/Lk 2:15-20 (15), after the Vigil (13) and Night (14) and before the Day (16). Printed p. 5: Year B from 29 November 2026. Printed p. 48: the same Dawn line for 25 December 2027, in Year C |
| USCCB *Liturgical Calendar* 2026 | `…2026.usccb-pdf-4bd9add0`; a fresh copy matched SHA-256 `4bd9add0…` and 839,777 bytes. Restricted; not retained | Printed p. 47 (PDF p. 49), text layer: the same entry for 25 December 2026. Printed p. 13: the same Dawn line for 25 December 2025, in Year A |
| USCCB readings page for the Mass at Dawn, 25 December 2026, `https://bible.usccb.org/bible/readings/122526-Dawn.cfm` | Registered as `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-16-page-for-2026-12-25-dawn.lectionary-15-dd591a5f`. A direct request on 23 December 2026 was refused (HTTP 403). **Not read here** | The library's record states its identity only: Mass at Dawn, Lectionary 15 |
| USCCB readings page for the Mass at Dawn, 25 December 2025 | Not registered | **Not inspected.** The site refuses automated requests from here. An archived copy that an earlier state of this record used has been withdrawn, with everything that rested on it |

Computation and the calendars for the date agree on celebration, number and
boundaries. Neither calendar prints the psalm or the Alleluia verse. Both rest
on the *Ordo*, no. 15, alone, which does not change from year to year. Nothing
fails closed. The page for the date itself, and the printed United States
Lectionary volume, were not inspected.

**Obligation.** Both calendars mark the Nativity a holyday of obligation. Can.
1246 §1 lists the Nativity among the days of obligation, and can. 1248 §1 says
that one who takes part in Mass on the feast day itself, or on the evening
before, satisfies the obligation (English text on the Holy See's site). This
Mass is on the day itself. That bears on the homily rule below and on the
assembly the homily addresses; it is not a liturgical text.

**The days around it.** Thursday 24 December is an Advent weekday until the
evening (morning Mass no. 200), then the Vigil Mass (no. 13). The Masses during
the Night and during the Day on 25 December are nos. 14 and 16. Saturday
26 December is Saint Stephen (no. 696), and Sunday 27 December the Holy Family
(no. 17).

## Appointed inventory

Thirteen ritual places carry thirteen keyed text-bearing elements. Eleven are
required, the Preface among them with three appointed alternatives; one is
conditional and one optional. Missal elements 1, 2, 8, 11 and 12 are cited to
this leaf's composition audit, and 9, 10 and 13 to the shared owner. Lectionary
boundaries were read in the witnesses above and in the *Ordo lectionum Missae*
(1981), no. 15, *Ad Missam in aurora*, printed p. 12, artifact p. 66, in the page
image, of
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copy, SHA-256 `ed4bc14e…`, 21,487,058 bytes, matched before reading).

| Order | Key | Element and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Lux fulgebit hodie super nos*, Cf. Isaiah 9:1, 5; Luke 1:33 (Isaiah 9:2, 6 in the Vulgate and Douay–Rheims) | Introductory Rites. A text made from three verses and following none of them exactly: a light that is to shine today, a Lord born for us, four names, a kingdom that will not end (audit, finding 1) | required |
| 2 | `collect` | *Da, quaesumus, omnipotens Deus, ut dum nova incarnati Verbi tui luce perfundimur* | Concludes the Introductory Rites, after the Gloria. It speaks of worshippers already flooded by the light that came with the Word made flesh, and asks that what faith has kindled within them be seen in what they do. Long conclusion, *Per Dominum* | required |
| 3 | `first-reading` | Isaiah 62:11–12; no. 15 | First reading, one form, two verses. The Lord makes himself heard to the ends of the earth: daughter Zion is to be told that her salvation (in the Vulgate, her Saviour) is coming, with his reward and his work before him (v. 11); the people receive a name, holy and redeemed by the Lord, and the city a name, sought after and not forsaken (v. 12). Not read: vv. 1–5, the first reading of the Vigil Mass; vv. 6–10, the watchmen, the oath on grain and wine and the call to prepare the way; 63:1–6, the bloodstained figure from Edom, which follows at once. *Ordo* titulus: *Ecce salus tua venit* (v. 11) | required |
| 4 | `responsorial-psalm` | Psalm 97 (96):1, 6, 11–12, with the response *Lux fulgebit hodie super nos: quia natus est nobis Dominus*; no. 15 | After the first reading. The Lord's reign is announced to the earth and its islands as cause for joy (v. 1); the sky bears witness to his justice, and no people is left without the sight of his glory (v. 6); light has risen for the just, who are told to be joyful in the Lord and to give him thanks (vv. 11–12). Not sung: the cloud, the fire, the lightnings and the mountains melting like wax (vv. 2–5); the idolaters confounded, the angels' worship, Zion's gladness and the call to hate evil (vv. 7–10). The response is not from the psalm. It is the opening of the Entrance antiphon, and the *Ordo* gives it no citation | required |
| 5 | `second-reading` | Titus 3:4–7; no. 15 | Second reading, one form, a single sentence in the Latin. God's goodness to man was made visible (v. 4). He saved us out of mercy and not for works of justice, by a washing that gives a second birth and makes new through the Holy Ghost (v. 5). That Spirit was given without stint through Jesus Christ (v. 6), to make us just by grace and heirs who look forward to life without end (v. 7). Not read: what we ourselves once were (v. 3) and the sequel, that believers should take the lead in good works (v. 8). *Ordo* incipit *Carissime: Cum benignitas et humanitas apparuit Salvatoris nostri*; titulus *Secundum suam misericordiam salvos nos fecit* (v. 5) | required |
| 6 | `acclamation` | Alleluia with Luke 2:14, *Gloria in altissimis Deo, et super terram pax in hominibus bonae voluntatis*; no. 15 | Before the Gospel. The song of the angels, the verse that stands immediately before the Gospel's first verse and closes the Gospel of the Mass during the Night (Luke 2:1–14) | required |
| 7 | `gospel` | Luke 2:15–20; no. 15 | Gospel, one form. The angels leave; the shepherds say to one another that they will go over to Bethlehem and see (v. 15); they hurry there and find the mother, Joseph and the child laid in a feeding-trough (v. 16); having seen, they make known (in the Vulgate, they understood) what had been said to them of the child (v. 17); all who hear wonder (v. 18); Mary keeps the words and weighs them within herself (v. 19); the shepherds go back, giving God the glory for what they heard and saw (v. 20). Not read: the birth, the angel's announcement and the sign (vv. 1–14, but for v. 14 in the acclamation); the circumcision and naming on the eighth day (v. 21), which the Gospel of 1 January adds. *Ordo* incipit *Factum est ut discesserunt ab eis angeli*; titulus *Invenerunt pastores Mariam et Ioseph et infantem* (v. 16) | required |
| 8 | `prayer-over-offerings` | *Munera nostra, quaesumus, Domine, nativitatis hodiernae mysteriis apta proveniant* | Liturgy of the Eucharist. It asks that the gifts may suit the mysteries of the birth being kept, and draws a comparison: he who was born a man also blazed out as God, and so may what comes from the earth bring us what belongs to God. Short conclusion, *Per Christum* | required |
| 9 | `preface` | Preface of the Nativity of the Lord, I, II or III; owner | Opens the Eucharistic Prayer. The Latin formulary names *Praefatio de Nativitate* without a number; the altar book names all three outright (printed p. 174). I, *De Christo luce*; II, *De restauratione universa in Incarnatione*; III, *De commercio in Incarnatione Verbi* | required; the three are appointed alternatives |
| 10 | `communicantes` | Proper *Communicantes* of Eucharistic Prayer I, *In Nativitate Domini et per octavam*; owner | Within the Roman Canon only. This Mass takes the day form, *diem sacratissimum … quo*: the rubric printed after each Nativity Preface gives the night form to the Vigil Mass and the Mass during the Night and the day form from then on | conditional |
| 11 | `communion-antiphon` | *Exsulta, filia Sion, lauda, filia Ierusalem*, Cf. Zechariah 9:9 | At Communion. One antiphon. Daughter Zion is told to rejoice because her King is to come, holy, the world's Saviour. It changes the prophet's words and leaves out the poor king on the ass (audit, finding 4) | required |
| 12 | `prayer-after-communion` | *Da nobis, Domine, Filii tui nativitatem laeta devotione colentibus* | Concludes the Communion Rite. For people keeping the Son's birth gladly it asks two things about the secrets this mystery holds: a knowledge that has the whole of faith in it, and a love with more of charity's warmth. Short conclusion, *Per Christum* | required |
| 13 | `solemn-blessing` | *In Nativitate Domini*, *Deus infinitae bonitatis*; owner | Concluding Rites, in place of the simple blessing. Three invocations, each answered *Amen*. The text prints *hanc noctem (diem) sacratissimam*, and no rubric read says which word each Mass takes | optional |

The formulary prints no Offertory antiphon, Sequence, proper *Hanc igitur*,
prayer over the people, second Collect or second antiphon. No. 15 prints no
alternative reading, response or verse.

**Boundary checks.** The tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`), Douay–Rheims
(`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`)
and King James Version
(`edition.church-of-england.king-james-version.ebible-engkjv`) were read at every
appointed verse and at the antiphons' sources. The *Nova Vulgata* on the Holy
See's site was read at Isaiah 9 and 62, Psalm 97 (96), Zechariah 9, Luke 1–2 and
Titus 3. All number the appointed readings and psalm verses alike; only Isaiah 9
differs, where the Hebrew and the *Nova Vulgata* are one verse behind the
Vulgate and its English.

- *Isaiah 62:11.* The Clementine reads *Ecce Salvator tuus venit*, a person
  ("thy Saviour cometh"), and *opus ejus coram illo*. The *Nova Vulgata* and the
  *Ordo*'s titulus have *salus tua*, a thing, as the King James Version has, and
  the *Nova Vulgata* has *praemium eius*. Say so at the verse.
- *Isaiah 62:12.* *Quaesita civitas, et non Derelicta* in the Clementine;
  *Quaesita, Civitas non derelicta* in the *Nova Vulgata*. The Latin says
  "sought", and does not say by whom.
- *Psalm 97 (96).* The Clementine's v. 1 carries the psalm's title, *Huic David,
  quando terra ejus restituta est*; the *Nova Vulgata* has none, and no title is
  sung. V. 1 *regnavit* is "hath reigned" in the Douay–Rheims. V. 11 *Lux orta
  est justo* is a rising light in both Latin texts and the Douay–Rheims, and a
  light "sown" in the King James Version, after the Hebrew. In v. 12 the
  Clementine has *memoriae sanctificationis ejus* and the *Nova Vulgata*
  *memoriae sanctitatis eius*: a remembrance of his making holy, or of his
  holiness.
- *Titus 3:4–7.* The Clementine and the *Nova Vulgata* agree but for small words.
  In v. 4 the Douay–Rheims has "goodness and kindness" for *benignitas et
  humanitas*; the second Latin word says humanity, or kindness to man, and the
  English does not show it. The Douay–Rheims has "laver" in v. 5. Say so at the
  verse.
- *Luke 2:14.* *Hominibus bonae voluntatis* in both Latin texts, "men of good
  will" in the Douay–Rheims. The King James Version, from another Greek reading,
  has good will toward men.
- *Luke 2:15–20.* In v. 15 *verbum* is both a word and the thing it tells;
  the Douay–Rheims keeps "word". Bede and Bernard quote a further
  clause, *quod fecit Dominus*, "which the Lord hath made", which neither the
  Clementine, the Douay–Rheims nor the *Nova Vulgata* has. **In v. 17
  the Clementine has *cognoverunt de verbo*, "they understood of the word"; the
  *Nova Vulgata* has *notum fecerunt verbum*, they made the word known, and the
  King James Version, "made known abroad", agrees with it.** The Greek has two forms: ἐγνώρισαν,
  the verb of v. 15, in Nestle and the SBL text, and the compound διεγνώρισαν in the Byzantine
  text (`scope.md` §6). V. 18, where hearers wonder at what the
  shepherds said, follows from either. An argument that the shepherds are
  witnesses rests on v. 18, or on the *Nova Vulgata*'s v. 17; the study
  translation of v. 17 does not say it.
- *The proclaimed English.* The United States Lectionary was not inspected, so
  this record makes no statement about its wording at any of these verses. A
  person with the printed volume, no. 15, should compare it with the study text
  at Isaiah 62:11–12, Psalm 97:1, 11 and 12, Titus 3:4, and Luke 2:14 and 17.
- *The antiphons* against their sources: this leaf's audit, findings 1 and 4.

**Relationship classes, preliminary.** The *Ordo*'s *Praenotanda* control. No. 95
(artifact p. 40, optical text) says that for the Vigil and the three Masses of
the Nativity the readings, prophetic and other, are chosen from the Roman
tradition (*e traditione Romana*). The 1862 Missal's second Mass of the day,
*in Aurora*, has the same passage of Titus and the same Gospel (printed p. 18),
and no reading from the Old Testament. Two early Roman reading-lists have a
lesson from Isaiah at this Mass that begins at 61:1 and ends with the closing words
of 62:12, *redempti a Domino*, as today's reading ends in that verse (audit,
finding 9). Later writers still name it by its opening. No reading here belongs to a
semi-continuous course. The three readings are therefore `seasonal or ritual`,
the psalm `responsorial` and the verse `acclamatory` (GIRM 61–62). No. 123
(artifact p. 49) says that a titulus indicates the reading's chief theme and,
where necessary, the link between the readings of one Mass.

These are `textual observation`s, to be tested in research:

- light: the Entrance antiphon and the response (*lux fulgebit*), the psalm's
  v. 11 (*lux orta est*), the Collect (*luce*, *resplendeat*, *fulget*) and the
  Prayer over the Offerings (*praefulsit*);
- the birth named as today's: *hodie … natus est nobis Dominus* in the Entrance
  antiphon and response, beside the angel's *natus est vobis hodie Salvator, qui
  est Christus Dominus* (Luke 2:11), which this Mass does not read;
- a Saviour: Isaiah 62:11 in the Vulgate, Titus 3:4 and 6, and the Communion
  antiphon's *salvator mundi*;
- daughter Zion told that someone is coming: Isaiah 62:11 and the Communion
  antiphon. Matthew 21:5 joins the two prophets' words, opening as Isaiah 62:11
  does (*Dicite filiae Sion*) and going on with the king of Zechariah 9:9;
- mercy and not works: Titus 3:5 beside the Collect, which asks that faith
  should show in work (*in nostro opere*); v. 8, not read, asks for good works;
- peace: the Entrance antiphon's *Princeps pacis* and the angels' song.

The Missal's texts are the same in every year and were not composed for these
readings, so every connection between the two is `source-grounded synthesis` or
an `editorial or AI proposal` unless research documents it.

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. General Instruction loci
are from the United States English, in the states listed below, except where the
Latin printed in the 2002 Missal is named.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `nativity-readings-faculty` | *Ordo*, rubric after no. 13 (printed p. 11, artifact p. 65, page image): in the Masses celebrated *in die Nativitatis* the formularies noted are used, with the faculty of choosing more suitable readings from one of the three Masses, by the pastoral need of each assembly | permitted | 3–7 | Unselected. The readings of the Night (no. 14) or of the Day (no. 16) may be proclaimed at this Mass. This study treats no. 15. Where another set is chosen, no claim that rests on no. 15 holds, and the Missal's own texts stay |
| `nativity-preface-choice` | Formulary rubric *Praefatio de Nativitate, pp. 520-522*; Order of Mass nos. 35–37, 2002 artifact pp. 312–314 | appointed alternative | 9 | Unselected among I, II and III. No rubric prefers one for this Mass, though Preface I is titled for Christ the light |
| `eucharistic-prayer-with-appointed-preface` | GIRM 365 a–c | permitted | 9, 10 and the Eucharistic Prayer | Unselected among I, II and III. No. 365 a calls Prayer I especially suited to days with a proper *Communicantes*; this is such a day. Whether Prayer II's own Preface could replace the Nativity Prefaces is not settled here and not assumed |
| `eucharistic-prayer-iv-with-preface` | GIRM 365 d: when a Mass has no Preface of its own, and on Sundays in Ordinary Time | not applicable | 9 and the Eucharistic Prayer | Neither condition is met |
| `roman-canon-communicantes` | Formulary rubric, 2002 artifact p. 106; rubric after each Nativity Preface, pp. 313–315; text p. 349 | conditional | 10 | Said, in the day form, if and only if Eucharistic Prayer I is chosen |
| `entrance-or-communion-chant-substitution` | GIRM 48 and 87, four options for each chant | permitted | 1, 11 | Unselected. The Missal antiphons are studied. A sung substitute replaces the antiphon's text at that celebration |
| `psalm-or-acclamation-chant-substitution` | GIRM 61 and 62 a; *Ordo* nos. 173–174 (printed pp. 97–98, artifact pp. 151–152, optical text) | permitted | 4, 6 | Unselected. The common response of Christmas Time is *Hodie vidimus gloriam tuam, Domine*; the common psalm is Psalm 98 (97):1, 2–3ab, 3cd–4, 5–6 with response v. 3c. Where one is sung, Psalm 97 is not heard |
| `offertory-chant` | GIRM 74 | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon |
| `three-masses-faculty` | Missal rubric under *Ad Missam in nocte*, p. 104; *Normae universales* 34; GIRM 204 c (Latin, p. 37) | permitted | whole Mass | Concerns how many Masses a priest may celebrate on the Nativity, each at its own time. It changes no text of this Mass |
| `concluding-blessing-form` | The formulary's *Adhiberi potest*; the solemn blessings' opening rubric, p. 370 | permitted | 13 | Unselected. Where it is not used, the simple blessing is given. The choice between *noctem* and *diem* in its first invocation is settled by no rubric read |
| `sprinkling-rite` | GIRM 51: "from time to time on Sundays" | not applicable | Introductory Rites | 25 December 2026 is a Friday. In a year when the Nativity falls on a Sunday the question is open and is not settled here |
| `ritual-or-various-needs-mass` | GIRM 372 and 374 | not applicable | whole Mass | Excluded on solemnities |
| `local-proper-calendar` | *Normae universales* 59, 60 | not applicable | whole Mass | Nothing in a particular calendar can displace the Nativity, which stands at place 2 |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | *Dicitur Gloria in excelsis*; GIRM 53. Its first words are the angels' song of the acclamation | required |
| Creed | *Dicitur Credo. Ad verba Et incarnatus est genuflectitur*; GIRM 68; GIRM 137 (Latin, p. 30) prescribes the genuflection on the Nativity | required |
| Homily | GIRM 66: required at every Mass with the people on Sundays and holydays of obligation | required; authored, not a liturgical text |
| Universal Prayer | GIRM 69; locally composed | not applicable as a proper |
| Sequence; proper *Hanc igitur* | None appointed | not applicable |
| The Christmas proclamation from the Roman Martyrology | Altar book, Appendix I, printed p. 1450: on 24 December, or before the Mass during the Night begins | not applicable: no part of this Mass |

Colour is white, by GIRM 346 a (Latin, p. 52) and both national calendars; the
formulary prints no colour rubric.

## General Instruction states read

Registered Internet Archive captures, fetched on 23 December 2026 and matched to
the registered hash and length before reading. Each is bound at these numbers in
`source-bindings.toml`, as are the canons, the *Ordo*, both calendars, the altar book and the
2002 Missal at the pages this record cites. The shared owner already holds the reading of
*Normae universales* 3, 11, 33–34 and 59, the *Calendarium* for December, and the Latin
General Instruction 137, 204 c and 346 a, with the Prefaces, *Communicantes* and blessing.
It does not hold the chapters below, the canons, the *Ordo* or the calendars.

| Chapter | Registered capture | Loci |
| --- | --- | --- |
| II | `artifact.catholic-church.institutio-generalis-missalis-romani.english-us-2011-emended-2021.usccb-chapter-ii-wayback-2026-10-15-b6bc5b79`, 108,769 bytes | 48, 51, 53, 61, 62, 66, 68, 69, 74, 87 |
| VII | `…usccb-chapter-vii-wayback-2026-06-13-e973bb8f`, 58,095 bytes | 365 a–d |
| VIII | `…usccb-chapter-viii-wayback-2026-06-18-dbdf98d9`, 53,258 bytes | 372, 374 |

## Lawful study-text routes

- **Scripture.** The Douay–Rheims (Challoner) as registered above, labelled as a
  study translation and not the proclaimed text, with the standing notice of
  `guidance/liturgy/postconciliar-propers.md`. Give the psalm as Psalm 97 (96).
  Show what is left out of the psalm. Where the study text differs from the
  *Nova Vulgata* (Isaiah 62:11, Psalm 97:12, and above all Luke 2:17),
  say so at the verse. Do not state how the proclaimed English reads: it was not
  inspected.
- **Entrance antiphon and response.** The Latin is word for word that of the 1862
  Missal, printed pp. 17–18, which is in the public domain; spelling and points
  differ. The response is its opening clause. No English is composed for either.
  Douay–Rheims Isaiah 9:2, 6 and Luke 1:33 may stand beside the antiphon as
  identified sources, with the differences stated.
- **Communion antiphon.** The provenance inventory records its Latin body as
  removed, so it is given by incipit, short phrases and description. The 1862
  Missal (printed p. 19) has the same words except *venit* for *veniet*; that
  older text may be quoted as the 1862 Missal's and never as this Missal's.
  Douay–Rheims Zechariah 9:9 may stand beside it as the source.
- **Orations, Prefaces, *Communicantes* and blessing.** Latin incipit and original
  description, keyed to the Latin; a short phrase may be quoted where the argument
  turns on it. Older public-domain forms of the Collect and the Prayer over the
  Offerings exist, and they differ from this Missal's (audit, findings 2 and 3).
  They may be quoted as the older books' texts only.
- **Latin comparison.** The Clementine Vulgate, public domain, is not the
  Missal's or the Lectionary's Latin. The *Nova Vulgata* is cited by locus and
  short phrase.
- **Approved English.** Not to be reproduced or closely paraphrased. It was read
  in the altar book (printed p. 174) only, to compare the descriptions of the
  Missal's texts with it. The same comparison falls to every later description
  of them. The approved English of the readings was not inspected. The controlling rights records are named by the shared owner.

## Sources read for this resolution

The library's records were read before anything was fetched. On 23 December 2026
the registered artifacts below were fetched whole into ignored scratch space and
matched to their registered hashes and lengths before reading; nothing fetched is
retained in the repository.

| Source | Artifact and pages read |
| --- | --- |
| *Missale Romanum* 2002 | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`; pp. 105–106 in page images and text layer; pp. 30, 37, 52, 64–67, 70, 81, 104, 110, 312–315, 349 and 370–371 in the text layer |
| United States altar book | `artifact.catholic-church.missale-romanum.2011-english-us-unidentified-digital-printing.third-party-pdf-1cf11339`; the Dawn Mass at printed p. 174 (physical p. 172) in the page image; text layer at printed pp. 110–113, 119, 132, 538–543, 637, 674–675 and 1450 |
| *Ordo lectionum Missae* 1981 | Artifact named above; artifact pp. 65–66 in page images; pp. 40, 49 and 151–152 in the optical text |
| *Notitiae* 44 (2008), list of variations | `artifact.holy-see.notitiae.volume-44-numbers-503-504-2008.official-pdf-74c8d174`; journal pp. 370 and 372, text layer |
| ICEL antiphonary excerpt, 2010 | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf`; printed p. 12, for the locators |
| *Nova Vulgata*, registered states | Isaiah `…liber-isaiae-9c9c78c4`, Psalms `…liber-psalmorum-e508ed1c`, Luke `…evangelium-secundum-lucam-e87c89af` |
| *Code of Canon Law*, English | `…vatican-cann1244-1253-html`, 9,934 bytes, SHA-256 `2dc7e394…`; cann. 1246 §1 and 1248 §1 |

Read for the history of the texts, from the tracked files of the library: the
*Hadrianum* (Wilson, 1915, printed pp. 9–12) and the older Gelasian sacramentary
(Wilson, 1894, Book I, Christmas), both in optical text, and the Hadrianum's
printed p. 10 also in a page image.

**Read here first and registered since.** The source-registration stage of 24
December 2026 gave each of these its own artifact record, after hashing it again and
matching the values below.

| Source | State of 23 December 2026, as registered |
| --- | --- |
| *Nova Vulgata*, Titus, `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_epist-titum_lt.html` | 10,323 bytes, SHA-256 `ecc13af37918dcde19fa99c8f38815d79a006f7113b2e1e0ba6106ae3fbd2e5c` |
| *Nova Vulgata*, Zechariah, `…/nova-vulgata_vt_zachariae_lt.html` | 37,678 bytes, SHA-256 `ffc54f348e99e06f55630eb9060f4686c6f4e6061dd7fbfbf773198e856c0ba2` |
| 1862 Pustet Missal, printed pp. 17, 18 and 19, page images `https://archive.org/download/bub_gb_E7sPAAAAIAAJ/page/n102_w1600.jpg`, `…n103_w1600.jpg`, `…n104_w1600.jpg` | 1,028,105, 1,265,709 and 1,022,072 bytes; SHA-256 `9ea0102edc6469e5ddcde594662e16bdb940ecb01339e8c9f7fb782094cc8d27`, `35e86fe6fe72327c67f9e89c7c12a186ed327dda68b1e83a76e55d5510a0d685`, `ba852e6087ec11418a89c19fa4a33a607570b533e721d936103512ff9b6912d6`. The library registers this printing as a whole and another of its pages |
| *Hadrianum*, Wilson 1915, printed p. 10, page image `https://archive.org/download/gregoriansacrame00cath/page/n67_w1200.jpg` | 267,933 bytes, SHA-256 `ebae6b55acba09205d6f425953505071ae91471362c93ff649e26f31f695fa2c`. The library registers this printing as a whole and another of its pages |

## What remains for research

- **The date's own readings page.** It was refused and is not inspected. The
  psalm and the Alleluia rest on the *Ordo*.
- **Missal texts.** The source of the Prayer after Communion, which was not found
  in the sacramentaries searched (audit, finding 5); how the older Collect and
  Prayer over the Offerings came to their present wording; the early chant books
  for the Communion antiphon (audit, finding 8, gives what was found for the
  Entrance); the sources of the Prefaces and the blessing.
- **Settled by research on 24 December 2026.** The texts that carry weight, the
  dawn Mass in the older writers, the bindings and the chronology are in
  `research/scope.md`, `research/interpretations.md`,
  `research/source-bindings.toml` and `research/chronology-inputs.toml`. This
  Missal commemorates no saint here, and the study must not carry the older
  commemoration of Saint Anastasia into it.
- **Open witnesses.** Page images of the 2008 reprint, an authenticated printing
  of the altar book and the printed United States Lectionary were not read.
