# Celebration context and complete appointed inventory

Resolved on 16 December 2026 for the `proper-study` v22 production of this
Claude postconciliar leaf, run `e3dd5bd7419f92ff`, seeded at commit
`833c623ec62c468d3a28093e13252e653609cd28`, by `claude-opus-5-5` in a fresh
Claude Code harness subagent, with no research handoff. This is the first
resolution of this identity.

The form of this record and its branch IDs follow the Claude record for the
Fourth Sunday of Advent in this same edition. Every authority was read for
this Mass, and no conclusion rests on that leaf. No other provider's leaf,
shared owner, production record or release record was opened, no other Claude
Christmas leaf was sought, and nothing here comes from the 1962 calendar,
Missal or propers. This record settles what is studied. Research collates the
sources and may correct it from evidence.

**Corrections by research (iteration 1, 16 December 2026).** Research review
found three errors here, and research corrected them from the witnesses named:
the Gospel's two forms are now keyed separately as `gospel-long` and
`gospel-short` (place 7, rows 7a and 7b); inventory row 5 now states v. 22 of
the second reading as the United States text reads it, with the Latin *Ordo*'s
incipit reported as the *Ordo*'s own form, after both witnesses were read again;
and the binding records now carry every locus this record names. Nothing else
in this record was changed.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-vigil`; calendar family `postconciliar`, path family `temporal` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S05`, Nativity of the Lord; keys `PC-S05-ABC-VIGIL`, `PC-S05-ABC-NIGHT`, `PC-S05-ABC-DAWN`, `PC-S05-ABC-DAY` for Lectionary nos. 13, 14, 15, 16. The registry's weekday table fixes the Nativity on 25 December and keeps the Vigil form for the evening of 24 December |
| Formula key and slug | `PC-S05-ABC-VIGIL`; the slug is the stem plus `-abc` (verified common coverage) and `-vigil` (the appointed form). The `ABC` coverage is confirmed below under *Cycle*. The Gospel's longer and shorter forms are a branch inside this one target, not a second formula key; as elements they are keyed `gospel-long` and `gospel-short` |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S05-ABC-VIGIL`, and [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S05-ABC-VIGIL` with a note on the days around it, both added at this resolution and noted in the registry [README](../../../registry/README.md). Adopted as the stable registry lists it |
| Canonical Missal owner | [Nativity of the Lord](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md), at the registry-fixed path, opened at this resolution and shared with the Night, Dawn and Day targets. It alone carries the formulary's witnesses, locators, variation check and rights disposition; this record cites it. At this resolution it collates the Vigil Mass and the Prefaces, *Communicantes* and solemn blessing the Vigil names; the other three formularies are located there but not collated |
| Build edge | **Not yet declared.** The collection Makefile declares owner edges for other leaves of this edition-locale (for example `pc-s04-fourth-sunday-of-advent-year-b` against its owner) but none for this identity. The edge this leaf needs is its study, `-synthesis` and `-homily` PDFs against `$(POSTCONCILIAR_US_ROOT)/temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`. Editing the Makefile is reserved to the run's driver; this stage reports the need and did not make the change |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America*, English, implemented 27 November 2011; Latin base *Missale Romanum*, editio typica tertia (2002), in its *reimpressio emendata* (2008) |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition, Volume I, no. 13; based on the *Ordo lectionum Missae*, editio typica altera (1981), as emended (2027 calendar, printed p. 5) |
| Other controlling books | *General Instruction of the Roman Missal*, United States English edition, in the states listed below, and its Latin in the 2002 Missal; *Normae universales* and *Calendarium Romanum generale* in the Latin printed in the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and for 2027; the *Code of Canon Law*, cann. 1246 and 1248, for the obligation only |
| Territory | Dioceses of the United States of America, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, and none is applied. The 2027 calendar's note 4 (printed p. 6) records that Christmas remains a holyday of obligation in the State of Hawaii as well |
| Language | The approved United States English governs the celebration. This production is not to print it or paraphrase it closely: Scripture appears in the public-domain Douay–Rheims (Challoner) as a study translation; orations, Prefaces, *Communicantes* and blessing by Latin incipit and description. The approved English of no Missal text has been read at this resolution, so no description in the records has been compared with it |
| Publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 16 December 2026 by `guidance/liturgy/propers-production-plan.md` (the Christmas authorization, which covers preparation on the feature branch and not publication to main). The plan's reference-only scope authorizes no target, so this leaf is not reference-only |
| Requested study cycle | `ABC`, stated by the identity: one target covers Years A, B and C |
| Cycle appointed on the date | Year B. 24 December 2026 falls in the liturgical year that began on 29 November 2026 and ends in 2027; `2027 mod 3 = 2`; the 2027 calendar's table (printed p. 5) gives Year B from 29 November 2026 to 21 November 2027. No. 13 is the same in every year, so the requested coverage and the appointed cycle do not conflict: the manifest records `ABC` coverage and the actual cycle B |
| Homily audience | Adult parish assembly |

**Cycle.** The *Ordo* prints no. 13 once, with no division by year (artifact
p. 65). The national calendars give the same Vigil readings and number for
Thursday 25 December 2025, in Year A (2026 calendar printed p. 13), for Friday
25 December 2026, in Year B (2026 calendar printed p. 47; 2027 calendar
printed p. 13), and for Saturday 25 December 2027, in Year C (2027 calendar
printed p. 48). The Missal prints one Vigil formulary for every year. Direct
collation therefore supports the registry's `ABC` coverage, and its fail-closed
rule for a cycle-dependent `ABC` target is not triggered.

The finding-aid index `src/sources/calendars/postconciliar/propers.yaml`
carries this Mass as the `vigil` form of `nativity`. Its readings, psalm
verses, Gospel forms and Alleluia text agree with the *Ordo* read below. It
cites the Entrance antiphon as Exodus 16:6–7 and the Communion antiphon as
Isaiah 40:5 without the Missal's *Cf.* Its mass-level note still says that the
two antiphons were not read and are model-generated leads, while the dated
notes on each antiphon record their Latin as admitted on 14 November 2026. It
is a lead; this record controls.

## Occurrence on 24 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-24 --json` returns `advent-december-24`, "24
December, Morning Mass", as the only candidate; Sunday cycle B, weekday cycle
I, liturgical year 2027, nothing unresolved. The same command for 25 December
returns two candidates, `nativity` (temporal) and `nativity-lord`
(fixed-date), unranked and with no appointed key. `tools/tpt calendar-rubrics
day` settles 24 December on `advent-december-24` at place 9 and 25 December on
`nativity` at place 2, folding `nativity-lord` into it. Neither tool models the
evening Mass of 24 December as a day of its own; the index's `vigil` form
carries it as `celebrated: when: evening-before`. Both commands ran against the
sealed browser-products cache that the run's environment names.

**Precedence.** Read in the Latin printed in the registered 2002 Missal
artifact. *Normae universales* no. 3 (physical p. 64): the liturgical day runs
from midnight to midnight, but the celebration of Sundays and solemnities
begins on the evening of the day before. No. 11 (p. 65): solemnities begin with
First Vespers on the day before, and some have a proper Vigil Mass for that
evening. No. 33 (p. 67): Christmas Time runs from First Vespers of the Nativity.
No. 34 (p. 67): the Vigil Mass of the Nativity is used on the evening of
24 December, before or after First Vespers; on the day of the Nativity Mass may
be celebrated three times, in the night, at dawn and during the day, by the
ancient Roman tradition. No. 59 (p. 70): the Nativity stands at place 2. The
*Calendarium Romanum generale* (p. 81) inscribes nothing on 24 December and
*In Nativitate Domini*, *Sollemnitas*, on 25 December. The formulary's own
rubric (p. 103) repeats no. 34. On Thursday 24 December 2026 the Advent weekday
and its morning Mass hold the day until the evening; the Vigil Mass is a Mass
of the solemnity. Nothing displaces it, and nothing is commemorated.

**Dated official witnesses.**

| Witness | Identity and check (16 December 2026) | What it states |
| --- | --- | --- |
| USCCB *Liturgical Calendar* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; a fresh copy matched SHA-256 `d7997b57…` and 662,348 bytes before reading. Restricted; not retained | Printed p. 13 (PDF p. 15), text layer: 24 December, Thursday, Advent Weekday, violet, *Morning:* 2 Sm 7:1-5, 8b-12, 14a, 16/Lk 1:67-79 (200). 25 December, Friday, THE NATIVITY OF THE LORD (Christmas), white, Solemnity, [Holyday of Obligation]; *Vigil:* Is 62:1-5/Acts 13:16-17, 22-25/Mt 1:1-25 or 1:18-25 (13); then Night (14), Dawn (15) and Day (16); proper psalms for the Hours. Printed p. 5: Year B from 29 November 2026. Printed p. 48: the same Vigil line for 25 December 2027, in Year C |
| USCCB *Liturgical Calendar* 2026 | `…2026.usccb-pdf-4bd9add0`; a fresh copy matched SHA-256 `4bd9add0…` and 839,777 bytes. Restricted; not retained | Printed p. 47 (PDF p. 49), text layer: the same entries for 24 and 25 December 2026. Printed p. 13: the same Vigil line for 25 December 2025, in Year A |
| USCCB readings page for the Vigil Mass, `https://bible.usccb.org/bible/readings/122526-Vigil.cfm` | Direct request on 16 December 2026, HTTP 200, 61,475 bytes, SHA-256 `6007fedf455895abc15f729b0c6163655a98ed60fdf4ff6ba6de1139da323b6e` over the raw HTML, hashed before reading. Not held by the library (see *Sources read*). Restricted; no wording retained | The Nativity of the Lord (Christmas), Vigil Mass; Lectionary 13; Reading I Isaiah 62:1-5; Responsorial Psalm Psalm 89:4-5, 16-17, 27, 29, response cited (2a); Reading II Acts 13:16-17, 22-25; Alleluia, its verse printed with no citation; Gospel Matthew 1:1-25, "OR:" Matthew 1:18-25. The page files the four Christmas Masses under 25 December. A first request to the 24 December address (`…/122426-Vigil.cfm`) was answered HTTP 403 twice; that address is not the page's |

Computation and the dated witnesses agree on celebration, number, boundaries
and the two Gospel forms. Nothing fails closed. Neither calendar prints the
psalm or the Alleluia verse; the readings page and the *Ordo* agree on both.
The printed United States Lectionary volume was not inspected.

**Obligation.** Both calendars mark the Nativity a holyday of obligation. Can.
1246 §1 lists the Nativity among the days of obligation, and can. 1248 §1 says
that one who takes part in Mass on the feast day itself or on the evening of
the preceding day satisfies the obligation (English text on the Holy See's
site; see *Sources read*). The Vigil Mass on the evening of 24 December is
therefore a Mass at which the faithful satisfy the Christmas obligation. This
bears on the homily rule below and on the assembly the homily addresses; it is
not a liturgical text.

**The days around it.** The morning of 24 December has its own Advent weekday
Mass (*Ad Missam matutinam*, Missal pp. 102–103; *Ordo* no. 200), whose first
reading is 2 Samuel 7:1–5, 8b–12, 14a, 16 and whose psalm is Psalm 89
(88):2–3, 4–5, 27, 29 with the response *Misericordias tuas, Domine, in
aeternum cantabo* (*Ordo* artifact p. 166, text layer). The Fourth Sunday of
Advent of Year B (no. 11, artifact p. 62, text layer) has the same psalm verses
and response. The Masses during the Night, at Dawn and during the Day on
25 December are the other three `PC-S05` targets, with Lectionary nos. 14–16;
nothing of theirs is part of this target. The Holy Family falls on Sunday
27 December 2026. Weekday particulars are in the occurrence record.

## Appointed inventory

Thirteen ritual places carry fourteen keyed text-bearing elements. Eleven
places are required, the Preface among them with three appointed
alternatives; place 7, the Gospel, has two appointed forms, keyed separately as
`gospel-long` and `gospel-short` (7a and 7b), of which one is proclaimed; one
place is conditional and one optional.
Missal elements are cited to the owner. Lectionary boundaries were read in the
witnesses above and in the *Ordo lectionum Missae* (1981), no. 13, printed
p. 11, artifact p. 65, in the page image at 110 dpi, of
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copy, SHA-256 `ed4bc14e…`, 21,487,058 bytes, matched before reading on
16 December 2026). The *Ordo* prints the psalm in Vulgate numbering, Ps 88; the
United States witnesses cite it as Psalm 89. The verse numbers are the same in
both. The *Ordo* heads no. 13 with the rubric *Hae lectiones adhibentur in
Missa quae celebratur vespere diei 24 decembris sive ante sive post I Vesperas
Nativitatis*.

| Order | Key | Element and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Hodie scietis, quia veniet Dominus*, Cf. Exodus 16:6–7; owner | Introductory Rites. An adaptation, not the verse: it keeps *scietis* and *et mane videbitis gloriam* from Moses and Aaron's words in the wilderness and puts "today" and a coming and saving Lord where Exodus has "this evening" and the Lord who brought Israel out of Egypt (owner, finding 1). Both the Latin and the ICEL excerpt mark it *Cf.* | required |
| 2 | `collect` | *Deus, qui nos redemptionis nostrae annua exspectatione laetificas*; owner | Concludes the Introductory Rites, after the Gloria. It asks that those who welcome the Son as Redeemer may see him come as Judge without fear. Long conclusion, *Qui tecum*, after the petition names the Son | required |
| 3 | `first-reading` | Isaiah 62:1–5; no. 13 | First reading, one form. The prophet will not keep silent for Zion's sake until her vindication goes forth like brightness and her salvation like a burning lamp (v. 1); the nations and kings will see it, and she will be called by a new name that the Lord's mouth gives (v. 2); she will be a crown and diadem in God's hand (v. 3); she will no longer be called Forsaken or her land Desolate, for the Lord delights in her (v. 4); as a young man and a virgin, as bridegroom and bride, so her sons and her God with her (v. 5). Not read: the watchmen on the walls, the oath that strangers will not eat her grain, and the call to prepare the way (vv. 6–10); vv. 11–12, which are the first reading of the Dawn Mass (no. 15). *Ordo* titulus: *Complacuit Domino in te* (v. 4) | required |
| 4 | `responsorial-psalm` | Psalm 89 (88):4–5, 16–17, 27, 29, response v. 2a; no. 13 | After the first reading. Three strophes: the covenant sworn to David, his seed established for ever and his throne built up from age to age (vv. 4–5); the happiness of the people who know the festal shout and walk in the light of God's face (vv. 16–17); the king who will call God his father, and God's mercy and covenant kept for him for ever (vv. 27, 29). Not sung: the title (v. 1) and the opening praise of vv. 2–3, except the response; God's power over sea and heavens (vv. 6–15); v. 18 onward to v. 26, including the anointing of David (vv. 20–21); v. 28, the firstborn set above the kings of the earth; vv. 30–38, the sons who forsake the law; the lament over the rejected anointed (vv. 39–52) and the closing doxology (v. 53). Response: *Misericordias Domini in aeternum cantabo*, v. 2a as the psalm has it; the *Ordo* marks it (2a) without *cf.*, and the readings page cites it as 2a | required |
| 5 | `second-reading` | Acts 13:16–17, 22–25; no. 13 | Second reading, one form, in two segments. In the synagogue at Antioch of Pisidia Paul rises and calls for silence (v. 16); God chose the fathers, made the people great in Egypt and led them out (v. 17); God removed Saul and raised up David as king, testifying that he found him a man after his heart (v. 22, read whole); from his offspring God brought to Israel a Saviour, Jesus, as he had promised (v. 23), with John preaching a baptism of repentance before his coming (v. 24) and saying, at the end of his course, that he was not the one, and that he was not worthy to untie the sandals of the one coming after him (v. 25). Not read: the wilderness, the conquest, the judges and Saul's forty years (vv. 18–21); the rest of the sermon from v. 26, with the death and resurrection (vv. 27–37). The governing United States text, as the USCCB readings page gives it (state of 16 December 2026, `6007fedf…`, read again at research iteration 1), begins its second segment with v. 22's clause on Saul's removal and names Saul there, so the whole of v. 22 is heard. The Latin *Ordo* (no. 13, printed p. 11, artifact p. 65, page image read again at research iteration 1) has a different incipit: a bracketed introduction naming Paul's arrival at Antioch and the synagogue, and a second segment opening *Et exinde suscitavit illis David*, which joins *Et exinde* from v. 21 to v. 22's *suscitavit illis David* and passes over v. 22's *et amoto illo* (*Praenotanda* no. 124 allows such adjustments to an incipit). That is the Latin *Ordo*'s form, not the United States text's. *Ordo* titulus: *Testimonium Pauli de Christo, Filio David* | required |
| 6 | `acclamation` | Alleluia with *Crastina die delebitur iniquitas terrae: et regnabit super nos Salvator mundi*; no. 13 | Before the Gospel. Tomorrow the earth's wickedness will be wiped away, and the Saviour of the world will reign over us. The *Ordo* prints it with no scriptural citation, and the readings page prints the verse without one. It is a composed text, not a biblical verse; its sources are a research question | required |
| 7a | `gospel-long` | Matthew 1:1–25, longer form (*longior*); no. 13 | Gospel, longer form, printed first. The book of the genealogy of Jesus Christ, son of David, son of Abraham (v. 1), in three sets of fourteen generations from Abraham to David, from David to the deportation to Babylon, and from the deportation to the Christ (vv. 2–17), ending with Jacob the father of Joseph, husband of Mary, of whom Jesus was born, who is called Christ (v. 16); then the birth: Mary, betrothed to Joseph, found with child of the Holy Spirit before they came together; Joseph, a just man, resolves to send her away quietly; the angel in a dream calls him son of David, tells him to take Mary his wife, and to name the child Jesus, for he will save his people from their sins; the fulfilment of the prophet's word that the virgin will conceive and bear a son, called Emmanuel, God with us; Joseph does as commanded, takes his wife, and does not know her until she bears a son, and he names him Jesus (vv. 18–25). Not read: the Magi (2:1–12). *Ordo* titulus *Genealogia Iesu Christi, Filii David* | appointed alternative (branch `gospel-longer-or-shorter`) |
| 7b | `gospel-short` | Matthew 1:18–25, shorter form (*brevior*); no. 13 | Gospel, shorter form, printed after *vel* (readings page "OR:"). Vv. 18–25 only, the birth as summarized under 7a; it omits the genealogy (vv. 1–17). *Ordo* titulus *Pariet Maria filium, et vocabis nomen eius Iesum* (v. 21, with *Maria* supplied) | appointed alternative (branch `gospel-longer-or-shorter`) |
| 8 | `prayer-over-offerings` | *Tanto nos, Domine, quaesumus, promptiore servitio*; owner | Liturgy of the Eucharist. Asks for readier service in going ahead into the solemnity, in which the beginning of redemption stands. Short conclusion | required |
| 9 | `preface` | Preface of the Nativity of the Lord, I, II or III; owner | Opens the Eucharistic Prayer. The formulary names *Praefatio de Nativitate* without a number, and rubrics nos. 35–37 assign each of the three to the Masses of the Nativity, so one of the three is said. I, *De Christo luce*; II, *De restauratione universa in Incarnatione*; III, *De commercio in Incarnatione Verbi* | required; the three are appointed alternatives |
| 10 | `communicantes` | Proper *Communicantes* of Eucharistic Prayer I, *In Nativitate Domini et per octavam*; owner | Within the Roman Canon only. At the Vigil it takes the night form, *noctem sacratissimam … qua*, by the rubric printed after each Nativity Preface | conditional |
| 11 | `communion-antiphon` | *Revelabitur gloria Domini*, Cf. Isaiah 40:5; owner | At Communion. One antiphon. It keeps Isaiah 40:5's first clause and *videbit omnis caro* and ends with *salutare Dei nostri*, the closing words of Isaiah 52:10, where Isaiah 40:5 has "that the mouth of the Lord has spoken" (owner, finding 2) | required |
| 12 | `prayer-after-communion` | *Da nobis, quaesumus, Domine, Unigeniti Filii tui recensita nativitate vegetari*; owner | Concludes the Communion Rite. Asks for new strength as the Son's birth is recounted and kept again, the Son whose heavenly mystery feeds and gives drink. Its printed conclusion is *Qui vivit et regnat in saecula saeculorum* | required |
| 13 | `solemn-blessing` | *In Nativitate Domini*, *Deus infinitae bonitatis*; owner | Concluding Rites, in place of the simple blessing. Three invocations, each answered *Amen*: darkness driven out by the incarnation, the shepherds' joy, earth joined to heaven. The text prints *hanc noctem (diem) sacratissimam*, and no rubric says which the Vigil takes | optional |

The formulary prints no Offertory antiphon, Sequence, proper *Hanc igitur*,
prayer over the people or second Collect. No. 13 prints one form of each
reading except the Gospel, and no second response or second verse.

**Boundary checks.** The tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`) and Douay–Rheims
(`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`)
were read at Exodus 16:6–7 (Clementine also v. 8), Isaiah 40:3–5 and 62:1–5
(Clementine to v. 12), Psalm 88 (89):1–5, 15–18 and 26–30 (Douay–Rheims at
vv. 2, 4–5, 16–17, 27 and 29), Acts 13:13–26 and Matthew 1:1, 16–25; the
Clementine also at Isaiah 52:10 and Luke 3:6. The tracked King James Version
(`edition.church-of-england.king-james-version.ebible-engkjv`) was read at
Psalm 89:1–4, 15–16, 26 and 28 and Isaiah 62:1 and 5. The *Nova Vulgata* on the
Holy See's site was read at Exodus 16:6–9, Isaiah 40:1–7, Isaiah 62, Psalm 89
(88):1–35, Acts 13:16–31 and Matthew 1:1–2:14. The Clementine, Douay–Rheims and
*Nova Vulgata* number every appointed verse as the Lectionary does. The King
James Version does not count the psalm's title as a verse, so the appointed
Psalm 89:4–5, 16–17, 27, 29 are its 89:3–4, 15–16, 26, 28.

- *Isaiah 62:1–2.* The Clementine reads *justus ejus* and *salvator ejus* in
  v. 1 and *justum tuum* and *inclytum tuum* in v. 2, persons: "her just one",
  "her saviour", "thy just one", "thy glorious one" in the Douay–Rheims. The
  *Nova Vulgata* reads *iustitia eius*, *salus eius*, *iustitiam tuam* and
  *gloriam tuam*, things, as the King James Version does ("the righteousness
  thereof", "the salvation thereof"). The United States text was not compared
  at these words. Say at the verse that the study translation's persons are the
  Vulgate's reading.
- *Isaiah 62:4–5.* The Clementine gives the new names as *Voluntas mea in ea*
  and *Inhabitata*, and v. 5 as *Habitabit enim juvenis cum virgine, et
  habitabunt in te filii tui*: "the young man shall dwell with the virgin, and
  thy children shall dwell in thee" in the Douay–Rheims. The *Nova Vulgata* has
  *Beneplacitum meum in ea* and *Nupta*, and *ut iuvenis uxorem ducit virginem,
  ita ducent te filii tui*; the King James Version has "marrieth" and "marry".
  The marriage figure that the *Nova Vulgata* and the King James Version give
  in both halves of v. 5 is absent from the first half in the Clementine and
  the Douay–Rheims. Say so at the verse.
- *Psalm 89 (88):4 and 27.* The Clementine has *electis meis*, plural ("my
  elect"), the *Nova Vulgata* *electo meo*, singular. In v. 27 the Clementine
  has *susceptor salutis meae* ("the support of my salvation"), the *Nova
  Vulgata* *refugium salutis meae*. In v. 5 the Clementine has *praeparabo*,
  the *Nova Vulgata* *confirmabo*; in v. 18, not sung, *gloria* against *decor*.
- *Acts 13:17, 23–25.* The *Nova Vulgata* reads *Deus plebis huius Israel* in
  v. 17; the Clementine lacks *huius*. In v. 24 the Clementine has *ante faciem
  adventus ejus*, the *Nova Vulgata* *ante adventum eius*. In v. 25 the
  Clementine has *Quem me arbitramini esse, non sum ego* ("I am not he whom you
  think me to be"), the *Nova Vulgata* *Quid me arbitramini esse? Non sum ego*.
- *Matthew 1:18 and 25.* The Clementine begins v. 18 *Christi autem generatio*
  ("the generation of Christ"); the *Nova Vulgata* and the *Ordo*'s incipit
  have *Iesu Christi*. In v. 25 the Clementine has *filium suum primogenitum*,
  "her first born son" in the Douay–Rheims; the *Nova Vulgata* has *filium*
  alone. Say so at the verse.
- *Exodus 16:6–7 and Isaiah 40:5.* For the antiphons against their sources see
  the owner, findings 1 and 2. The *Nova Vulgata* agrees with the Clementine in
  the words the antiphons share with their verses.

**Relationship classes, preliminary.** The *Ordo*'s *Praenotanda* control. No.
95 (artifact p. 40, page image) says that for the Vigil and the three Masses
of the Nativity the readings, prophetic and other, are chosen from the Roman
tradition (*e traditione Romana*). None of this Mass's readings belongs to a
semi-continuous course, and the same readings serve every year. The three
readings are therefore `seasonal or ritual`. The psalm is `responsorial` and
the verse `acclamatory` (GIRM 61–62). No. 123 (artifact p. 49, page image)
says a titulus indicates the reading's chief theme and, where necessary, the
link between the readings of one Mass. These are `textual observation`s: the
second reading's titulus and the longer Gospel's both end *Filii David*; the
psalm's covenant with David and his seed (vv. 4–5), Paul's "from his offspring"
(Acts 13:23) and the Gospel's genealogy and "Joseph, son of David" (Matthew
1:16, 20) all concern David's line; the Gospel's naming of the child (Matthew
1:21, 25) and Isaiah's new name given by the Lord's mouth (62:2) both concern
a name; John's testimony (Acts 13:24–25) stands where the sermon turns to
Jesus; the Entrance antiphon's *mane videbitis gloriam* and the Communion
antiphon's *revelabitur gloria Domini* both speak of glory to be seen; the
Collect's annual expectation and the Prayer after Communion's *recensita
nativitate* both speak of the birth kept again each year. The Missal's texts
are the same in every year, so every connection between them and the readings
is `source-grounded synthesis` or an `editorial or AI proposal` unless research
documents it.

**The *Ordo*'s tituli.** No. 13 prints the first reading's and the shorter
Gospel's in guillemets and the second reading's and the longer Gospel's in
italics without them:

| Reading | Titulus | Source of the words |
| --- | --- | --- |
| Lectio I | *Complacuit Domino in te* | Isaiah 62:4 |
| Lectio II | *Testimonium Pauli de Christo, Filio David* | The *Ordo*'s own summary |
| Evangelium (longer) | *Genealogia Iesu Christi, Filii David* | Matthew 1:1, recast |
| Evangelium (shorter) | *Pariet Maria filium, et vocabis nomen eius Iesum* | Matthew 1:21, with *Maria* supplied |

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. General Instruction loci
are from the United States English, in the states listed below, except where
the Latin printed in the 2002 Missal is named.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `gospel-longer-or-shorter` | *Ordo* no. 13, *longior* / *brevior*; readings page "OR:" | appointed alternative | 7 | Unselected. Matthew 1:1–25 or 1:18–25. The shorter form omits the genealogy (vv. 1–17). Treat both; no argument may assume that the genealogy is heard |
| `nativity-preface-choice` | Formulary rubric *Præfatio de Nativitate, pp. 520-522*; Order of Mass nos. 35–37, 2002 artifact pp. 312–314 | appointed alternative | 9 | Unselected among I, II and III. No rubric prefers one for the Vigil |
| `eucharistic-prayer-with-appointed-preface` | GIRM 365 a–c | permitted | 9, 10 and the Eucharistic Prayer | Unselected among I, II and III. No. 365 a calls Prayer I especially suited to days with a proper *Communicantes*; this is such a day. No. 365 b lets Prayer II take another Preface; whether its own Preface could replace the Nativity Prefaces is not settled here and not assumed |
| `eucharistic-prayer-iv-with-preface` | GIRM 365 d: when a Mass has no Preface of its own, and on Sundays in Ordinary Time | not applicable | 9 and the Eucharistic Prayer | Neither condition is met: the formulary has its own Prefaces |
| `roman-canon-communicantes` | Formulary rubric, 2002 artifact p. 104; rubric after each Nativity Preface, pp. 313–315; text p. 349 | conditional | 10 | Said, in the night form, if and only if Eucharistic Prayer I is chosen |
| `entrance-or-communion-chant-substitution` | GIRM 48 and 87, four options for each chant | permitted | 1, 11 | Unselected. The Missal antiphons are studied. A sung substitute replaces the antiphon's text at that celebration |
| `psalm-or-acclamation-chant-substitution` | GIRM 61 and 62 a; *Ordo* nos. 173–174 (printed pp. 97–98, artifact pp. 151–152, text layer) | permitted | 4, 6 | Unselected. The common response of Christmas Time is *Hodie vidimus gloriam tuam, Domine*; the common psalm is Psalm 98 (97):1, 2–3ab, 3cd–4, 5–6 with response v. 3c. Where one is sung, Psalm 89 is not heard |
| `offertory-chant` | GIRM 74 | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon |
| `sprinkling-rite` | GIRM 51: "from time to time on Sundays" | not applicable | Introductory Rites | 24 December 2026 is a Thursday. Whether the rite could replace the Penitential Act at the Vigil Mass in a year when 25 December is a Sunday is not settled here |
| `nativity-readings-faculty` | *Ordo* no. 13, rubric after the Vigil readings: in the Masses celebrated *in die Nativitatis*, the formularies noted are used, with the faculty of choosing more suitable readings from one of the three Masses | not applicable | 3–7 | The rubric speaks of the Masses of the day of the Nativity and of the three Masses; no. 13's own rubric assigns its readings to the Mass of the evening of 24 December. This record does not extend the faculty to the Vigil Mass, and no argument may assume another Mass's readings here |
| `morning-mass-of-24-december` | Missal pp. 102–103, *Ad Missam matutinam*; *Ordo* no. 200 | not applicable | whole Mass | The Advent weekday's morning Mass is a different formulary, not an alternative to this one |
| `vigil-before-or-after-first-vespers` | Formulary rubric, p. 103; *Normae universales* no. 34 | permitted | whole Mass | Unselected. The order of the Mass and First Vespers changes no text of the Mass |
| `three-masses-faculty` | Missal rubric under *Ad Missam in nocte*, p. 104; GIRM 204 c (Latin, 2002 artifact p. 37) | not applicable | whole Mass | Concerns how many Masses a priest may celebrate on the Nativity; it adds or changes no text of this Mass |
| `ritual-or-various-needs-mass` | GIRM 372 and 374 | not applicable | whole Mass | Excluded on solemnities |
| `concluding-blessing-form` | The formulary's *Adhiberi potest*; the solemn blessings' opening rubric, p. 370 | permitted | 13 | Unselected. Where it is not used, the simple blessing is given. Where it is used, the choice between *noctem* and *diem* in its first invocation is not settled by any rubric read and is left as a local selection |
| `local-proper-calendar` | *Normae universales* 59, 60 | not applicable | whole Mass | Nothing in a particular calendar can displace the Nativity, which stands at place 2 |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | *Dicitur Gloria in excelsis*; GIRM 53 | required |
| Creed | *Dicitur Credo. Ad verba Et incarnatus est genuflectitur*; GIRM 68; GIRM 137 (Latin, 2002 artifact p. 30) prescribes the genuflection on the Nativity | required |
| Homily | GIRM 66: there is to be a homily at every Mass with the people on Sundays and holydays of obligation; this Mass satisfies the Christmas obligation (can. 1248 §1) | required; authored, not a liturgical text |
| Universal Prayer | GIRM 69; locally composed | not applicable as a proper |
| Sequence; proper *Hanc igitur* | None appointed | not applicable |

Colour is white, by GIRM 346 a (Latin, 2002 artifact p. 52) for Christmas Time
and both national calendars for 25 December; the formulary prints no colour
rubric. The calendars print violet for 24 December, which belongs to the Advent
weekday and its morning Mass.

## General Instruction states read

The loci were read in the registered Internet Archive captures, fetched on
16 December 2026. Each response's bytes matched the registered hash and length.

| Chapter | Registered capture read | Loci |
| --- | --- | --- |
| II | `artifact.catholic-church.institutio-generalis-missalis-romani.english-us-2011-emended-2021.usccb-chapter-ii-wayback-2026-10-15-b6bc5b79`, 108,769 bytes | 48, 51, 53, 61, 62, 63, 66, 68, 74, 87 |
| VII | `…usccb-chapter-vii-wayback-2026-06-13-e973bb8f`, 58,095 bytes | 365 a–d |
| VIII | `…usccb-chapter-viii-wayback-2026-06-18-dbdf98d9`, 53,258 bytes | 372, 374 |

Nos. 137, 204 c and 346 a were read in the Latin of the 2002 Missal (pp. 30, 37
and 52). No United States English capture of chapters IV or VI was read.

## Lawful study-text routes

- **Scripture.** The Douay–Rheims (Challoner) as registered above, labelled as a
  study translation and not the proclaimed text, with the standing notice of
  `guidance/liturgy/postconciliar-propers.md`. Give the psalm as Psalm 89 (88);
  its verse numbers need no conversion in the Douay–Rheims. Show the omissions
  in Isaiah, the psalm and Acts as omissions, and name the Gospel's two forms.
  Where it differs from the proclaimed sense or the *Nova Vulgata* (Isaiah
  62:1–2 "her just one", "her saviour"; Isaiah 62:4–5 "inhabited" and "dwell";
  Psalm 88:4 "my elect"; Matthew 1:25 "her first born son"), say so at the
  verse. Quote only the bound Challoner text; the 1899 American Douay–Rheims
  in `src/sources/bibles/douay-rheims-american-1899` is not bound to this leaf
  and was not compared at this resolution.
- **Adapted texts.** Both antiphons adapt their sources (owner, findings 1 and
  2), and the Alleluia verse has no scriptural source in the *Ordo*.
  Douay–Rheims verses may stand beside the antiphons as identified sources,
  with the differences stated, and never as the antiphon itself. No English is
  composed for the antiphons or the verse.
- **Latin comparison.** The Clementine Vulgate, public domain; it is not the
  Missal's or the Lectionary's Latin. The *Nova Vulgata* is cited by locus and
  short phrase for comparison.
- **Orations, Prefaces, *Communicantes* and blessing.** Latin incipit and
  original description, cited to the owner. The description says, in the
  editor's own words and keyed to the Latin, what the prayer asks; it is not an
  English rendering of the prayer's clauses (`guidance/liturgy/postconciliar-propers.md`,
  *Published text and English*). A short Latin phrase may be quoted where the
  argument turns on it. The owner's *Rights* paragraph records the public-domain
  routes that the provenance inventory gives for the Latin of the two antiphons,
  the Alleluia verse and the Prayer over the Offerings; they are unchecked here.
- **Approved English.** Not to be reproduced or closely paraphrased. It has not
  been read at this resolution, so this record cannot say that a description
  differs from it; where a reviewer reports a coincidence, the description is
  rewritten from the Latin. The readings page's English was not retained. The
  controlling rights records are named by the owner.

## Sources read for this resolution

The library's records were read before anything was fetched. On 16 December
2026 seven registered artifacts were fetched whole into ignored scratch space
and matched to their registered hashes and lengths before reading: both
national calendars, the 2002 Missal
(`artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`;
read at pp. 103–104 in page images at 100 dpi and in the text layer, and in the
text layer at pp. 30, 37, 52, 64–67, 70, 81, 102–107, 312–315, 349 and
370–371), the 1981 *Ordo* (read in page images at artifact pp. 40, 49 and 65,
and in its optical text layer, a discovery aid only, at pp. 62, 151–152 and
166), the *Notitiae* issue
(`artifact.holy-see.notitiae.volume-44-numbers-503-504-2008.official-pdf-74c8d174`,
text layer at pp. 50–55), the ICEL excerpt
(`artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf`,
text layer at pp. 19–21 and 23) and the three General Instruction captures.
Two registered *Nova Vulgata* states also matched: Isaiah
(`artifact.catholic-church.nova-vulgata.vatican-official-web.liber-isaiae-9c9c78c4`)
and the Psalms (`…liber-psalmorum-e508ed1c`). The tracked Clementine,
Douay–Rheims and King James texts were read in the repository at the verses
listed under *Boundary checks*.

Five states read on 16 December 2026 are not held by the library and are for
registration at the source-registration stage. Each was hashed over the raw
bytes received, before reading:

| Source | State of 16 December 2026 |
| --- | --- |
| USCCB readings page for the Vigil Mass of the Nativity, `https://bible.usccb.org/bible/readings/122526-Vigil.cfm` | 61,475 bytes, SHA-256 `6007fedf455895abc15f729b0c6163655a98ed60fdf4ff6ba6de1139da323b6e`. Its title, Lectionary number, unit headings, citations, response citation (2a) and Gospel alternative are given under *Dated official witnesses*. Restricted; no wording retained. Registration may derive the library's reader-text state from it |
| *Nova Vulgata*, Holy See site, *Evangelium secundum Matthaeum*, `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-matthaeum_lt.html` | 130,490 bytes, SHA-256 `f2dd3344f740087470a623bf341f7d4d4b46b5dbcc9c892c023e7be7836ab108`; read at 1:1–2:14 |
| *Nova Vulgata*, *Actus Apostolorum*, `…/nova-vulgata_nt_actus-apostolorum_lt.html` | 134,857 bytes, SHA-256 `e567b4767ffc7d912d020fecd14f4fff1689d390ed03e25bc22fac51a3384c39`; read at 13:16–31 |
| *Nova Vulgata*, *Liber Exodus*, `…/nova-vulgata_vt_exodus_lt.html` | 160,426 bytes, SHA-256 `e03e470272e1872bbbc5249dcc9802639859e209580e7432a1c4057b43fd3acd`; read at 16:1–9 |
| *Code of Canon Law*, English, Holy See site, Book IV, cann. 1244–1253, `https://www.vatican.va/archive/cod-iuris-canonici/eng/documents/cic_lib4-cann1244-1253_en.html` | 9,934 bytes, SHA-256 `2dc7e394d955eab7cb2724460bcbd67d3f28f63cb91696a9a1fa9f6dae5211e3`; read at cann. 1246 §1 and 1248 §1 |

A request to `https://www.usccb.org/prayer-and-worship/liturgical-year/christmas/christmas-proclamation`
was redirected and then refused, once, and was not repeated; nothing from it is
used. Nothing fetched is retained in the repository. No printing of the United
States English altar book was read, and the approved English of no oration,
Preface, *Communicantes* or blessing has been read.

## Research handoff

None was supplied (`research_handoff = none`).

## What remains for research

- **Missal texts.** The early sources of the Collect, the Prayer over the
  Offerings, the Prayer after Communion, the three Prefaces and the blessing;
  the antiphons' sources and the Communion antiphon's ending (owner, findings
  1 and 2, and *Outstanding*). The provenance inventory's public-domain
  witnesses for the antiphons, the Alleluia verse and the Prayer over the
  Offerings are leads to check, not established sources of origin.
- **Texts that carry weight.** Isaiah 62:1–5 in its chapter, with the Vulgate's
  persons (*justus*, *salvator*) against the Hebrew and the *Nova Vulgata*'s
  abstracts, and the marriage figure of v. 5; Psalm 89's omitted vv. 20–21, 28
  and its lament (vv. 39–52); the place of Acts 13:16–25 in Paul's sermon, and
  what the omitted vv. 18–21 and 26–37 carry; Matthew's genealogy (its three
  fourteens, the women it names, and v. 16's turn from "begot" to "of whom was
  born"), Joseph's justice (v. 19), the name (v. 21), the Emmanuel citation
  (v. 23) and v. 25's *donec* and *primogenitum*; the Alleluia verse's origin.
- **The Gospel's two forms.** Every interpretation must stand with either form
  heard. An argument that rests on the genealogy says so and keeps the shorter
  form in view.
- **Christmas texts outside the Missal's Latin.** The United States altar
  book's appendix texts for Christmas, including any proclamation of the birth
  of Christ, were not read; whether any of them belongs to the Vigil Mass is not
  settled here and is not assumed. The approved English of the orations,
  Prefaces, *Communicantes* and blessing was not read.
- **The blessing's *noctem (diem)*.** No rubric read says which word the Vigil
  takes; describe the invocation with both, or not at all, unless research
  finds a rubric.
- **Shared finding aids.** The finding-aid index's mass-level note on these
  antiphons, and its locators without *Cf.*, are stale or incomplete against the
  Missal (*Identity* above); this record does not change it. `calendar-days`
  lists `nativity` and `nativity-lord` as two unranked candidates on
  25 December, which `calendar-rubrics` folds into one; neither affects this
  resolution.
- **Chronology.** No chronology input exists yet. The directly appointed
  passages are Exodus 16:6–7 (adapted, Entrance antiphon), Isaiah 40:5 (adapted,
  Communion antiphon), Isaiah 62:1–5, Psalm 89 (88):4–5, 16–17, 27, 29 with
  response 2a, Acts 13:16–17, 22–25, and Matthew 1:1–25 or 1:18–25. The Alleluia
  verse has no scriptural citation. Research builds the record with
  `--presentation orientation-v4`.
- **Instance, audit and dependencies.** `instance/manifest.md`,
  `propers/verified.md`, `research/scope.md`, `research/interpretations.md` and
  `research/review-dependencies.toml` do not yet exist. The dependencies record
  must declare the owner above and the registry records. The Makefile edge named
  under *Identity* must be declared by the driver.
- **Registration.** Every source read in research is registered as metadata
  only, with its binding, together with the five states listed under *Sources
  read*.
