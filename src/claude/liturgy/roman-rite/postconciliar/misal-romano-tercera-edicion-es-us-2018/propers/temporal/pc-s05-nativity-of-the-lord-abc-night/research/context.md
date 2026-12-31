# Celebration context and complete appointed inventory (es-US)

Resolved on 30 December 2026 by the context resolution (iteration 0) of the
Claude `proper-study` v26 run `4d76da7fe9920798`, seeded at commit
`3a7a3feff6835583d8b98ca45b491625096a866d`, model Claude Opus 5.6. This is the
leaf's first resolution. The research handoff
`workflows/handoffs/spanish-christmas-2026-12-30/pc-s05-night.md` was supplied
and read as untrusted leads.

Of the English counterpart, this resolution read `research/context.md`,
`propers/verified.md`, `research/chronology-inputs.toml`, the headings of its
edition-locale's shared Nativity owner, and its registry rows for this Mass, as a
list of what to check. Its prose, evaluations, production record and web records
were not opened. Claude's two Spanish Advent guides, and the context record and
registry rows of its Spanish guide to the Vigil Mass, were read for form and to
avoid a contradiction. No other provider's guide for this Mass was read, and no
production or review record of it. Nothing here comes from the 1962 calendar,
Missal or propers. Every fact below rests on a witness read for this resolution
and named here or in the shared owner, unless the sentence says otherwise.

Corrected on 30 December 2026 by the research stage at iteration 1: the places of
*hodie*, and what the *Directorio homilético* quotes at 111, 113 and 117.

This record settles what is studied. It contains no study prose, spoken text,
timing claim or review verdict. Research collates the sources and may correct
it from evidence; the research stage of the same run did so on 30 December 2026
where the text says *Research* and a result.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-night`; calendar family `postconciliar`, path family `temporal`; language `es-US` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S05`, the Nativity of the Lord, stem `pc-s05-nativity-of-the-lord`; keys `PC-S05-ABC-VIGIL`, `-NIGHT`, `-DAWN` and `-DAY` for Lectionary nos. 13–16 |
| Formula key and slug | `PC-S05-ABC-NIGHT`; the slug is the stem plus `-abc-night`. `ABC` states that one set of readings serves the three years. The two Entrance antiphons and the three Prefaces are alternatives inside the identity and take no suffix |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md) and [2026 occurrences](../../../registry/occurrences-2026.md), rows `PC-S05-ABC-NIGHT`, both added at this resolution; the registry [README](../../../registry/README.md) names the addition. Adopted as the stable registry lists it |
| Canonical Missal owner | [Nativity of the Lord](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md), at the registry-fixed path. It is one record for the parent's four Masses. The Vigil's run opened it on another branch; this resolution took that file unchanged as its base and added the Mass during the Night to it, so that no second owner exists. It alone carries the formulary's witnesses, locators, element boundaries, variation check and rights disposition; this record cites it |
| Build edge | None to write. The `Makefile` discovers the shared owner from the formula-dispositions row and makes the owner and the registry records prerequisites of this identity's PDFs |
| Missal | *Misal Romano, tercera edición*, for the dioceses of the United States (Spanish, 2018). Latin base: *Missale Romanum*, editio typica tertia (2002), *reimpressio emendata* (2008). The Spanish book is not held; two publishers' previews were read and show no page of this formulary (owner, findings 7 and N9) |
| Leccionario | The Mexican *Leccionarios* I–III (© 1987, fifth edition 2004) as the USCCB publishes their readings at `https://bible.usccb.org/es`. They follow the *Ordo lectionum Missae*, editio typica altera (1981), except at Is 9, 4 in this Mass (below). The printed Mexican volumes were not inspected |
| Other controlling books | The *Institutio Generalis Missalis Romani*, in the states listed under *General Instruction states read*; the *Normae universales de anno liturgico et de calendario* and the *Calendarium Romanum generale*, in the Latin of the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and 2027, with the 2027 calendar's Spanish appendix |
| Territory | Dioceses of the United States of America, national calendar, celebrations in Spanish. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied; none could displace this Mass (`local-proper-calendar` below) |
| Language and publication mode | Full three-document study, authorized for provider `claude` on 16 December 2026 by `guidance/liturgy/propers-production-plan.md`, which names this identity; the plan's decision of 23 December 2026 extends to publication once the guide is accepted, archived and past its deploy gates. **Not** reference-only |
| Requested and appointed cycle | Requested: `ABC`. Appointed on the date: no. 14, common to the three years. The date falls in Year B, weekday cycle I, and neither governs anything here |
| Homily audience | *Asamblea parroquial hispana de adultos en los Estados Unidos*, addressed as *ustedes*. The homily adds no text to this inventory |

## The Spanish title

The title of the day, exactly as the 2027 USCCB calendar's *Títulos litúrgicos*
list prints it, is **«Natividad del Señor»**.

- *Witness.* The list, printed p. 54 (PDF p. 56), in artifact
  `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`.
  The appendix says (printed p. 51, PDF p. 53) that the titles are given as the
  United States *Misal Romano, Tercera Edición* (2018) has them.
- *Registered passage, reused.*
  `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-adviento-y-navidad`.
  No new passage is needed.
- *This Mass's own name.* The list names the solemnity and not its four Masses.
  The USCCB Spanish readings page heads its readings «La Natividad del Señor
  (Navidad)» and, under that, «Misa de medianoche». The Spanish *Directorio
  homilético* also says «Misa de medianoche». The first heading is that page's,
  never the title of the day. A document that uses the second takes it from
  those two witnesses, not from the *Misal*, whose heading for this Mass is not
  held. The Latin heading is *Ad Missam in nocte*, which names the night and not
  midnight.
- *Rights.* `[celebration_titles]` in
  `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`: one title may
  name the one celebration a study treats; the list is not reproduced.

## Occurrence on 25 December 2026

**Computation (finding aid only).** `tools/calendar-days day --calendar
postconciliar` returns the Nativity for 25 December 2026, as two unranked
candidate entries for the one solemnity; Sunday cycle B, weekday cycle I,
liturgical year 2027. `tools/calendar-rubrics day` gave no answer, because its
derived rubrics file is not built in this checkout. Nothing rests on either.

**Governing Latin**, in the registered 2002 Missal (hash-matched; see the
owner), text layer:

- Universal Norms no. 3 (physical p. 64): the liturgical day runs from midnight
  to midnight, but the celebration of a solemnity begins on the evening before.
- No. 11 (p. 65): some solemnities also have a Vigil Mass for that evening.
- Nos. 33–34 (p. 67): Christmas Time begins with First Vespers of the Nativity.
  The Vigil Mass belongs to the evening of 24 December. On the day of the
  Nativity Mass may be celebrated three times, by ancient Roman tradition: *in
  nocte*, *in aurora* and *in die*. This is the first of the three.
- Nos. 59–60 (pp. 70–71): the Nativity stands at place 2.
- The *Calendarium Romanum generale* (p. 81) inscribes *In Nativitate Domini*,
  *Sollemnitas*, on 25 December.

**No source read states an hour.** The Mass belongs to 25 December whether it
begins before or after midnight; that is an inference from nos. 3 and 34. A
document may not say that it must begin at midnight.

**Dated official witnesses**, each fetched on 30 December 2026. All are
restricted, and none is retained.

| Witness | Identity and check | What it states |
| --- | --- | --- |
| USCCB, *Liturgical Calendar* 2027 | Artifact `…2027.usccb-pdf-d7997b57`; SHA-256 `d7997b57de96fdbf6433af917a65597b108c720c930f3c39356bf0f5058074ce`, 662,348 bytes, matched | Printed p. 13 (PDF p. 15): Friday 25 December, the Nativity of the Lord, solemnity, white, holy day of obligation; the Night with Is 9:1-6 / Ti 2:11-14 / Lk 2:1-14, no. 14, between the Vigil (13) and the Dawn and Day (15, 16). Printed p. 5 (PDF p. 7): Year B from 29 November 2026. Printed p. 48 (PDF p. 50): the same Night line for Saturday 25 December 2027, in Year C. Spanish appendix, printed p. 51: note 1, that the citations follow the New American Bible; printed p. 53 (PDF p. 55): no entry of the Spanish proper calendar on 24 or 25 December |
| USCCB, *Liturgical Calendar* 2026 | Artifact `…2026.usccb-pdf-4bd9add0`; SHA-256 `4bd9add07512396a2323aa977bc4816a5fad6348262e12740bcee97c77372d02`, 839,777 bytes, matched | Printed p. 47 (PDF p. 49): the same entry for 25 December 2026. Printed p. 13 (PDF p. 15): the same Night line for Thursday 25 December 2025, in Year A |
| USCCB, Spanish readings page for this Mass, <https://bible.usccb.org/es/bible/lecturas/122526-Night.cfm> | One direct request: HTTP 200, 56,441 bytes, SHA-256 `37095cfc71ae07124f6de127379ea0510e5a7ac1ce27bfe46e0ffd1e970824f3`. Registered since as `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2026-12-25-night.lectionary-14-html-37095cfc`, identity and hash only. An earlier reading of the page is: `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2026-12-25-night.lectionary-14-numbered-b5207a52` (a reader extraction of 16 December 2026). The two were not compared | "Lectionary: 14". Citations as printed: *Primera Lectura*, `9, 1-3. 5-6`; *Salmo Responsorial*, `Salmo 95, 1-2a. 2b-3. 11-12. 13`, `R. (Lc 2, 11)`; *Segunda Lectura*, `Tito 2, 11-14`; *Aclamación antes del Evangelio*, `Cfr. Lucas 2:10-11`; *Evangelio*, `Lucas 2, 1-14`. The notice names the Mexican *Leccionarios* I–III and says that the psalms are Mexico's and a parish may use another text. *Typographic hazard:* the page spells *Isaías* in the citation line with a Greek iota; never copy it |

The computation, the Latin and the three witnesses agree on the celebration, the
number and every boundary but one: the first reading.

**The first reading's boundary.** The *Ordo* and both calendars give Is 9, 1-6.
The Spanish page cites Is 9, 1-3. 5-6, and its text has no v. 4, the burning of
the soldier's boot and the bloodied cloak. The edition follows the Spanish page,
so the documents cite **Is 9, 1-3. 5-6** as the reading. They may discuss v. 4
only by saying that the *Ordo*'s reading has it and that this witness leaves it
out. No reason for the omission is stated in anything read.

**The precept.** The Nativity is a day of precept (can. 1246 §1), and the
precept is fulfilled at a Mass on the day itself or on the evening before (can.
1248 §1). Both canons were read in the Holy See's Spanish, artifact
`artifact.catholic-church.codex-iuris-canonici-1983.2026-12-26-spanish-vatican-web.cann1246-1248-sp-html-2a81b995`,
hash-matched.

## Appointed inventory

Thirteen ritual places carry sixteen keyed elements, because the Entrance
antiphon has two forms and the Preface three. The keys and their order are the
counterpart's, as the section architecture requires. Missal elements are cited
to the owner. The *Ordo*'s boundaries were read at no. 14 in a page image of
artifact p. 66 (printed p. 12) of the registered scan
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(SHA-256 `ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d`,
21,487,058 bytes, matched).

Citations follow the Spanish liturgical style. **Psalm numbering:** psalms take
the liturgical (Greek and Vulgate) number that the *Ordo*, the Latin Missal and
the USCCB Spanish page use, with the Hebrew number in parentheses: *Sal 95
(96)*. The verse numbers of this psalm coincide in the two systems. Psalm 2 has
the same number in both.

| Order | Key | Element (Spanish name) and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon-dominus-dixit` | *Antífona de entrada*, first, *Dominus dixit ad me: Filius meus es tu*, Sal 2, 7; owner | Introductory Rites. Printed without *Cf.* | appointed alternative |
| 2 | `entrance-antiphon-gaudeamus` | *Antífona de entrada*, second, *Gaudeamus omnes in Domino, quia Salvator noster*; owner | The same place, after *Vel:*. A composed text, with no citation | appointed alternative |
| 3 | `collect` | *Oración colecta*, *Deus, qui hanc sacratissimam noctem*; owner | After the Gloria; concludes the Introductory Rites | required |
| 4 | `first-reading` | *Primera lectura*, Is 9, 1-3. 5-6; Leccionario no. 14 (*Ordo*: Is 9, 1-6) | From the people who walked in darkness to the zeal of the Lord. Is 8, 23, on Zebulun, Naphtali and Galilee, is not read | required |
| 5 | `responsorial-psalm` | *Salmo responsorial*, Sal 95 (96), 1-2a. 2b-3. 11-12. 13; response from Lc 2, 11; Leccionario no. 14 | Vv. 4–10 are not sung, so *Dominus regnavit* (v. 10) is not heard. The *Ordo*'s response is *Hodie natus est nobis Salvator, qui est Christus Dominus* | required |
| 6 | `second-reading` | *Segunda lectura*, Tit 2, 11-14; Leccionario no. 14 | The *Ordo*'s incipit replaces the opening *Apparuit enim* with *Carissime: Apparuit*, so the link to the household duties of vv. 1–10 is not heard; v. 15 is not read | required |
| 7 | `acclamation` | *Aclamación antes del Evangelio*: Aleluya with its verse from Lc 2, 10-11; Leccionario no. 14 | Before the Gospel. The *Ordo* cites the verse without *Cf.*; the Spanish page prints *Cfr.* The wording is adapted | required |
| 8 | `gospel` | *Evangelio*, Lc 2, 1-14; Leccionario no. 14 | One form. From the census to the angels' praise. The shepherds' going to Bethlehem (vv. 15–20) belongs to the Mass at Dawn, no. 15 | required |
| 9 | `prayer-over-offerings` | *Oración sobre las ofrendas*, *Grata tibi sit, Domine, quaesumus, hodiernae festivitatis oblatio*; owner | Liturgy of the Eucharist, after the preparation of the gifts | required |
| 10 | `preface-nativity-i` | *Prefacio* I, *De Christo luce*, *Quia per incarnati Verbi mysterium*; owner | Opens the Eucharistic Prayer. A Preface of the Nativity is appointed; which of the three is not | appointed alternative |
| 11 | `preface-nativity-ii` | *Prefacio* II, *De restauratione universa in Incarnatione*; owner | The same place | appointed alternative |
| 12 | `preface-nativity-iii` | *Prefacio* III, *De commercio in Incarnatione Verbi*; owner | The same place | appointed alternative |
| 13 | `communicantes` | The proper *Communicantes*, night form; owner, findings 5 and N5 | Inside Eucharistic Prayer I only | conditional |
| 14 | `communion-antiphon` | *Antífona de la Comunión*, *Verbum caro factum est, et vidimus gloriam eius*, Jn 1, 14; owner | At Communion. Two clauses of the verse; the dwelling among us is left out (owner, finding N3) | required |
| 15 | `prayer-after-communion` | *Oración después de la Comunión*, *Da nobis, quaesumus, Domine Deus noster, ut, qui nativitatem Redemptoris nostri*; owner | Concludes the Communion Rite | required |
| 16 | `solemn-blessing` | *Bendición solemne*, *In Nativitate Domini*, *Deus infinitae bonitatis*; owner, findings 6 and N6 | Concluding Rites, in place of the simple blessing | optional |

The Mass has no Sequence, Offertory antiphon, second Collect, *Hanc igitur* or
prayer over the people, and the *Ordo* gives no alternative at no. 14 for any
reading, the psalm or the acclamation.

### What the Spanish readings page has, where it bears on the argument

The page's text was read and is not reproduced. The following are facts about
it, with single words quoted for comparison. They describe this page's state
and not the printed *Leccionario* or every parish's book. Several differ from
what the English edition proclaims, so **no statement about the proclaimed text
may be carried over from the English records**.

| Passage | What the Spanish page has |
| --- | --- |
| Is 9, 1-2 | A land of shadows (*sombras*), without the word *death*. The people is made great and its joy is affirmed, not denied |
| Is 9, 3 | The yoke, the bar and the sceptre are broken |
| Is 9, 4 | Absent |
| Is 9, 5-6 | The sign of rule is on his shoulders. His name is given in the future tense, with four double names. The peace has no limits. Nothing answers to *sedebit* |
| Response | Shorter than the *Ordo*'s: nothing answers to *qui est Christus Dominus* |
| Sal 95, 2-3 | *Amor* where the Latin has *salutare*, and *grandeza* where it has *gloriam* |
| Sal 95, 13 | The Lord comes to govern (*gobernar*, *rija*); no word of judging |
| Tit 2, 11 | It opens with an address to a dear brother. Grace has been *manifested* to save all |
| Tit 2, 13 | *Venida* for the coming of glory. No word of appearing, so **the word shared by vv. 11 and 13 in Greek is not heard**. One person is named as great God and Saviour |
| Tit 2, 12, 14 | A phrase of faithfulness to God answers to *pie*. The people is called his own |
| Acclamation | *Hoy* and *nos*, with «Cristo, el Señor» |
| Lc 2, 1-7 | The census is placed while Quirinius governed Syria. Mary is called Joseph's *esposa*. *Primogénito* is kept |
| Lc 2, 9 | The glory is God's (*de Dios*), as in the Clementine *claritas Dei* |
| Lc 2, 11 | *Mesías*, where the acclamation has *Cristo*, so the two do not match word for word |
| Lc 2, 14 | Peace to men of good will, as in the Clementine. The proclaimed text itself supports an argument from good will |

An argument that turns on the burning of the war gear, on judgment in the psalm,
on the two appearings in Titus as one repeated word, or on *shadow of death*
starts from words the assembly does not hear on this witness. The documents must
then say which text has them.

### The *Ordo*'s tituli and rubrics

At no. 14 the *Ordo* prints as tituli *Filius datus est nobis* (Isaiah),
*Apparuit gratia Dei omnibus hominibus* (Titus) and *Natus est vobis hodie
Salvator* (Luke). *Praenotanda* no. 123 (artifact p. 49, page image) says that a
titulus shows a reading's chief theme and, where necessary, the link between the
readings of a Mass. At the first reading it adds *Versus 3 interpretari debet
secundum hebraicam veritatem*. In the *Ordo*'s own numbering v. 3 is the broken
yoke, where the editions do not differ in sense. In the Vulgate's numbering v. 3
is the joy that the Clementine denies, *non magnificasti laetitiam*. The rubric
therefore seems to use the Vulgate's number; that is an inference.

A rubric printed after no. 13 and before no. 14 (artifact p. 65, page image)
lets the celebrant at the Masses *in die Nativitatis* choose more suitable
readings from one or other of the three Masses, for the pastoral good of the
assembly (`nativity-readings-faculty`).

## Boundary checks made against tracked Scripture

The Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`), the registered
*Nova Vulgata* pages for Isaiah, Psalms, Titus, Luke and John (fresh copies
hash-matched) and Torres Amat were read at every appointed verse and at the
antiphons' sources.

**Isaiah is numbered in two ways.** Is 9, 1-6 in the *Ordo*, the *Nova Vulgata*
and the Spanish page is 9:2–7 in the Clementine and Torres Amat. A citation of
Torres Amat must say so: the reading is his 9, 2-4. 6-7, and the omitted verse is
his v. 5. Elsewhere the numbers coincide.

The Latin editions differ where an argument may rest (*Ordo* numbering):

| Verse | Clementine | *Nova Vulgata* |
| --- | --- | --- |
| Is 9, 2 | *Multiplicasti gentem, et non magnificasti laetitiam* | *Multiplicasti exsultationem et magnificasti laetitiam* |
| Is 9, 5 | six names | four: *admirabilis Consiliarius, Deus fortis, Pater aeternitatis, Princeps pacis* |
| Sal 95, 11, 13 | *commoveatur mare*; *in aequitate* | *sonet mare*; *in iustitia* |
| Tit 2, 11 | *gratia Dei Salvatoris nostri* | *gratia Dei salutaris* |
| Tit 2, 14 | *populum acceptabilem* | *populum peculiarem* |
| Lc 2, 9 | *claritas Dei* | *claritas Domini* |
| Lc 2, 14 | *in terra pax hominibus bonae voluntatis* | *super terram pax in hominibus bonae voluntatis* |

No Greek or Hebrew was read by context resolution. Research read both at every
appointed verse (`propers/verified.md`). The verb of Tit 2, 11 and the noun of
2, 13 are one Greek word, and the Hebrew of Is 9, 2 is written *not* and read *to
it*, so that the joy is increased.

## Torres Amat verse texts: availability and gaps

Edition
`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`; the
five verse files matched their registered hashes. The 1883 spelling is kept in
quotation.

| Appointed passage | Verse file | Tracked text | What a quotation must respect |
| --- | --- | --- | --- |
| Is 9, 1-3. 5-6 (his 9, 2-4. 6-7) | `…verse-text-27-isaias-9713dff8` | present, every verse | His v. 3 **denies** the increase of joy («no aumentaste la alegría»), against the *Ordo*'s rubric and the proclaimed text. His v. 6 separates *Dios* from *el Fuerte*. His v. 7 adds the sitting on the throne |
| Sal 95 (96), 1-3. 11-13 | `…verse-text-21-salmos-cf02dd5e` | present, every verse | V. 1 carries the title and an added note, to be left out. V. 13 has «gobernar» |
| Tit 2, 11-14 | `…verse-text-63-tito-f049bef5` | present, every verse | V. 11: grace has *enlightened* all («ha iluminado á todos los hombres»); v. 13 «venida gloriosa». The shared word is not visible here either |
| Lc 2, 1-14 | `…verse-text-49-lucas-4892c304` | present, every verse | V. 2 makes Quirinius governor *afterwards*; v. 9 «una luz divina»; v. 11 doubles the title («el Christo ó Mesías»); v. 14 «á los hombres de buena voluntad». *Vosotros* forms |
| Entrance antiphon's source, Sal 2, 7 | Psalms file | present | — |
| Communion antiphon's source, Jn 1, 14 | `…verse-text-50-juan-0467ac80` | present | It adds an opening link («Y para eso») and has the dwelling, which the antiphon leaves out |

**No appointed passage is missing.** The honest gaps are these:

- **Scan collation is done.** Research compared every verse named above with its
  printed leaf: the words agree, and the italic additions are listed in
  `propers/verified.md`. The edition's scan-collation tables have no row for
  Isaiah 9, Psalm 2, Psalm 95, Titus 2, Luke 2 or John 1. Torres Amat marks his
  additions in italics, and the transcription does not show them.
- **The second Entrance antiphon has no Spanish text here.** It is composed, and
  no verse stands behind it. It appears by its Latin and a description.
- **The Communion antiphon's exact form has no Spanish text here.** Torres Amat
  gives its source, labelled as such, with the difference stated.
- The psalm response, the acclamation and the readings as proclaimed belong to
  the *Leccionario* and are not reproduced.
- The prayers, Prefaces, *Communicantes* and blessing have no Spanish text here
  (*Rights state*).

## Relationship classes, preliminary

The 1981 *Praenotanda* control. No. 95 (artifact p. 40, text layer) says that
for the Vigil and the three Masses of the Nativity the readings are chosen from
the Roman tradition. The first reading, the second reading and the Gospel are
therefore each `seasonal or ritual`. None is `semi-continuous`, and the *Ordo*
states no `officially correlated` pairing. Under the General Instruction nos.
61–62 the psalm is `responsorial` and the verse before the Gospel `acclamatory`.
These recurrences are each a `textual observation`: the angel's words of Lc 2,
10-11 in the response, the acclamation and the Gospel; *hodie* in six places of
the Latin, namely both Entrance antiphons, the response, the acclamation, the
Gospel and Preface III (the Prayer over the Offerings has only the adjective
*hodiernae*); and the night and its light in the Collect, Isaiah and Luke. Any
further connection is `source-grounded synthesis` or an `editorial or AI
proposal`.

The Spanish *Directorio homilético* (2014), nos. 110–119, is an official help to
the homilist for these Masses. It was read in the registered artifact
`artifact.congregation-for-divine-worship-and-the-discipline-of-the-sacraments.homiletic-directory.2014-spanish-iglesia-cl.iglesia-cl-pdf-7743e884`
(hash-matched). It speaks of light, with a quotation of Preface I (111); of the
contrast of victor and child at this Mass, and of the emperor and governor whom
Luke names, which brings out the greatness of Isaiah's ruler (113); of the
Collect's likeness to that of the Easter Vigil (116); of the *hoy* of the
Christmas Masses and the exchange, quoting the Prayer over the Offerings and
Preface III with its *hoy* (117); and of Titus (118). It quotes prayers and
Scripture in another translation, which must never be taken for the United
States *Misal* or *Leccionario*. No. 113 alludes to the burning of the war gear,
which the Spanish readings page omits.

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. *GI* is the General
Instruction, in the states listed in the next section.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `entrance-antiphon-choice` | The formulary's rubric *Vel:* | appointed alternative | 1, 2 | Unselected. Both are studied. An argument that needs one names it |
| `nativity-preface-choice` | The formulary's rubric *Praefatio de Nativitate, pp. 520-522*; Order of Mass nos. 35–37 | appointed alternative | 10–12 | Unselected. The Latin sets Preface I to the solemn tone inside this formulary, but no rubric requires it (owner, finding N4) |
| `first-reading-verse-4` | *Ordo* no. 14 and both calendars, Is 9, 1-6; the Spanish page, Is 9, 1-3. 5-6 | difference between witnesses, not a choice offered to anyone | 4 | The Spanish page's boundary is cited. V. 4 is named only as the *Ordo*'s |
| `nativity-readings-faculty` | *Ordo*, rubric printed between nos. 13 and 14 | permitted | 4–8 | Unselected. Readings of the Dawn (no. 15) or Day (no. 16) may be used. This study treats no. 14 |
| `three-masses-faculty` | Universal Norms no. 34; the Missal's rubric at this Mass (physical p. 104); GI 204 c | permitted | whole Mass | Every priest may celebrate or concelebrate the three Masses, each at its own time. No text changes |
| `roman-canon-communicantes` | The formulary's rubric and the rubric after each Preface (owner, findings 5 and N5) | conditional | 13 | Said only with Eucharistic Prayer I, and at this Mass in its night form |
| `eucharistic-prayer-with-appointed-preface` | GI 365 a–c | permitted | Eucharistic Prayer | Unselected. Prayer I is suited especially to days with a proper *Communicantes* (365 a) |
| `eucharistic-prayer-iv-with-preface` | GI 365 d: when a Mass has no Preface of its own, and on Sundays in Ordinary Time | not applicable | 10–12 | This Mass has an appointed Preface |
| `entrance-or-communion-chant-substitution` | GI 48 and 87: the *Graduale Romanum*, the *Graduale simplex*, or another chant approved by the Conference; without singing the antiphon is recited | permitted | 1, 2, 14 | Unselected. Where another chant is sung, the antiphon is not heard. The United States adaptations of these numbers were not read |
| `psalm-or-acclamation-chant-substitution` | GI 61–63; *Ordo* nos. 173–174 (artifact p. 151, text layer): for Christmas Time the common response *Hodie vidimus gloriam tuam, Domine* and Ps 97 | permitted | 5, 7 | Unselected. Separately, the USCCB page says that a parish may use another psalm text |
| `offertory-chant` | GI 74 | permitted | preparation of the gifts | Unselected. The Missal prints no antiphon here |
| `concluding-blessing-form` | The formulary's rubric; the section rubric, physical p. 370 | permitted | 16 | Unselected. Without it the simple blessing is given |
| `sprinkling-rite` | GI 51: on Sundays | not applicable | Introductory Rites | 25 December 2026 is a Friday |
| `vigil-mass-of-24-december` | *Ordo* no. 13; both national calendars | not applicable | whole Mass | A different Mass |
| `ritual-or-various-needs-mass` | GI 372 and 374 | not applicable | whole Mass | Excluded on solemnities |
| `local-proper-calendar` | Universal Norms nos. 59–60 | not applicable | whole Mass | None displaces the Nativity |

| Place | Text and appointment | Status |
| --- | --- | --- |
| *Gloria* | The formulary's rubric; GI 53 | required |
| *Credo* (*Símbolo*) | The formulary's rubric; GI 68. All kneel at the words of the Incarnation (*genuflectitur*; GI 137) | required |
| *Homilía*; *Oración universal* | The homily is obligatory on days of precept at Masses with the people (GI 66). GI 69 governs the Universal Prayer. No appointed text for either | required homily; no appointed text |
| Colour | White, GI 346 a and the 2027 calendar | required |
| Announcement of the Nativity | The Catholic Book Publishing preview's index places it in an appendix of the Spanish *Misal*. The page was not read. Nothing in this formulary appoints it | not part of this inventory |
| Sequence; *Hanc igitur* | None appointed | not applicable |

## General Instruction states read

- **Latin**, in the registered 2002 Missal, text layer: nos. 48 (physical p. 17),
  51 and 53 (18), 61 (19), 62–63, 66 and 68 (20), 69 (21), 74 (22), 87 (24), 137
  (30), 204 (37), 346 (52) and 365 (55).
- **Spanish of the Holy See's web site**, headed *Instrucción General del Misal
  Romano*, © Conferencia Episcopal de Colombia, 2007:
  <https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20030317_ordinamento-messale_sp.html>,
  SHA-256 `2bff5c043230b9a5dc462269a93b9a674788ffbbe1b8e431e9cd5c29d0133910`,
  324,979 bytes, read on 30 December 2026 at every number cited above, with nos.
  365 a–d, 372 and 374. The page is registered from another delivery of the same
  day
  (`…institutio-generalis-missalis-romani.2026-12-30-spanish-vatican-web.girm-html-df7b780f`,
  327,453 bytes). Source registration compared the two: their words are the
  same, and only the markup differs. The termbase gives this page the name
  *Ordenación General*; that name was not found in the page as served.
- **Not read: the United States Spanish text** (© 2019 USCCB). The five live
  chapter pages (II, IV, VI, VII, VIII) each answered HTTP 403 to one request.
  No statement here rests on the United States adaptations.

## Spanish book names and Mass-part names used

From `src/sources/inventories/liturgical-terms-es-us-v1.toml`:

| Use | Form | Inventory status |
| --- | --- | --- |
| Books | *Isaías*, *Is*; *Salmo*, *Sal*; *Lucas*, *Lc*; *Juan*, *Jn*; *Tito*, *Tit* | *Is*, *Sal* and *Lc* verified; *Jn* and the abbreviation for Titus recorded unverified. The inventory accepts both *Tit* and *Tt*; the Spanish page writes the name in full. One form is kept throughout the documents |
| Mass parts | *Antífona de entrada*; *Oración colecta*; *Primera lectura*; *Salmo responsorial*; *Segunda lectura*; *Aclamación antes del Evangelio*; *Evangelio*; *Oración sobre las ofrendas*; *Prefacio*; *Antífona de la Comunión*; *Oración después de la Comunión*; *Bendición solemne*; *Homilía* | All verified except *Antífona de la Comunión*, `verified = false` |
| The proper *Communicantes* | «Reunidos en comunión» propio | No termbase entry. The Holy See's Spanish no. 365 a and the heading in the Liturgical Press preview use these words |
| The book of norms | *Instrucción General del Misal Romano* | in the termbase |

## Rights state

`src/sources/inventories/liturgical-spanish-us-rights-v1.toml` governs, under
`guidance/liturgical-text-publication-policy.md`:

- **Misal Romano.** Withheld on every surface: neither printed nor closely
  paraphrased. Each antiphon, prayer, Preface, the *Communicantes* and the
  blessing appear by Latin incipit and a Spanish description. No project
  translation of a prayer is offered in their place, and no prayer is composed.
- **Leccionario.** Withheld. Readings are cited by number and boundaries and
  linked to <https://bible.usccb.org/es/bible/lecturas/122526-Night.cfm>. A
  single word may be compared where an argument needs it.
- **Latin.** Incipits and the short phrases a finding turns on, as in the owner.

## Lawful study-text routes

- **Scripture.** Torres Amat as above, labelled as a study text and not the text
  proclaimed at Mass, with the italics that the scan collation found.
- **Latin, Greek and Hebrew comparison.** The Clementine, public domain; the
  *Nova Vulgata*, restricted, for single words and short comparisons; a
  registered Greek or Hebrew edition for any claim about the original.
- **Preface I, as history only.** The Spanish rights record's
  `[historical_prefaces]` identifies a public-domain Spanish translation
  (Vilariño 1923, printed pp. 155–156), usable only if research reads it and
  labels it as a historical translation, never as the *Misal*'s text.
- **Other authors.** A published Spanish translation first, else the study's own
  labelled rendering from the original, recorded in `research/renderings.toml`.
  Nothing is rendered from English.

## Source plan and remaining verification for research

The result of each item follows it in brackets.

1. **Source registration.** Register the state of the Spanish readings page read
   here (`37095cfc…`) and the Holy See's Spanish General Instruction
   (`2bff5c04…`), if a document relies on either. The other artifacts named here
   are registered.
2. **Torres Amat.** Collate his Is 9:2–7; Ps 2:7; 95:1–3, 11–13; Tit 2:11–14; Lk
   2:1–14 and Jn 1:14 with the printed leaves. [Done.]
3. **The first reading.** Settle, if a source allows, whether the printed Mexican
   *Leccionario* also omits v. 4. Read the Hebrew of the verse on joy. [The first
   stays open; the second is done.]
4. **Titus.** Read vv. 11 and 13 in a registered Greek edition before saying that
   they share a word. [Done: they do, in Nestle 1904.]
5. **The proclaimed Spanish and the interpretations.** Test each of the
   counterpart's three interpretations against the table above. `born-today`
   keeps *hoy* in the response, the acclamation and the Gospel, with a shorter
   response. `two-appearings` loses the repeated word of Titus and must take it
   from the Greek or Latin. `child-who-rules` loses the burned war gear and the
   psalm's judging, and keeps the broken yoke, the sign of rule and *gobernar*.
   [Done: `research/interpretations.md`. The page also has *imperio* both for the
   child's rule and for Caesar's empire.]
6. **The antiphons and the prayers.** Their older Latin sources, from the leads
   in the owner and the English leaf's `propers/verified.md`, each at its own
   witness. [Done for the Collect, Preface I, the *Communicantes* and two
   prayers; the antiphon *Gaudeamus* stays open.]
7. **Every patristic locus in the handoff**, at its source, with Spanish
   renderings under the rights and rendering rules. [Done:
   `research/scope.md`.]
8. **Chronology.** `research/chronology-inputs.toml` with the sixteen keys above
   and the owner as `shared_owner`. The query for Isaiah uses the Vulgate address
   9:2–4, 6–7. No biblical date is asserted here.
9. **Dependencies.** Declare the owner, this edition-locale's registry, the
   Spanish rights record, the termbase and the Latin rights record in
   `research/review-dependencies.toml`. The owner and the registry files will
   gain text from the other Nativity runs; regenerate what depends on their
   hashes when they move.
10. **Not read here:** the Spanish *Misal*'s formulary, the printed Mexican
    *Leccionario*, the United States Spanish General Instruction, the Spanish
    text of the announcement of the Nativity, and any patristic or modern
    commentary. [Research read the commentary and none of the others.]
