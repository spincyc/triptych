# Celebration context and complete appointed inventory (es-US)

Resolved on 31 December 2026 by the context resolution (iteration 0) of the
Claude `proper-study` v26 run `cff531388314c3e3`, seeded at commit
`95a9f5f1a50c17fe10d058924560084694066173`, model Claude Opus 5.6. This is the
leaf's first resolution. The research handoff
`workflows/handoffs/spanish-christmas-2026-12-30/pc-s05-day.md` was supplied and
read as untrusted leads.

Of the English counterpart, this resolution read `research/context.md`,
`propers/verified.md`, its edition-locale's shared Nativity owner and its
registry rows for this Mass, and the opening parts of
`research/interpretations.md` and `research/chronology-inputs.toml`, as a list of
what to check. Its prose, evaluations, production record and web records were not
opened. The records of Claude's Spanish guides to the Mass during the Night and
the Mass at Dawn were read for form and to avoid a contradiction; a directory
listing showed the names of files in the Night's `evaluations/`. No other
provider's guide for this Mass was read, and no production or review record of
it. Nothing here comes from the 1962 calendar, Missal or propers. Every fact below
rests on a witness read for this resolution and named here or in the shared
owner, unless the sentence says otherwise.

This record settles what is studied. It contains no study prose, spoken text,
timing claim or review verdict. Research collates the sources and may correct it
from evidence.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-day`; calendar family `postconciliar`, path family `temporal`; language `es-US` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S05`, the Nativity of the Lord, stem `pc-s05-nativity-of-the-lord`; keys `PC-S05-ABC-VIGIL`, `-NIGHT`, `-DAWN` and `-DAY` for Lectionary nos. 13–16 |
| Formula key and slug | `PC-S05-ABC-DAY`; the slug is the stem plus `-abc-day`. `ABC` states that one set of readings serves the three years. The two forms of the Gospel and the three Prefaces are alternatives inside the identity and take no suffix |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md) and [2026 occurrences](../../../registry/occurrences-2026.md), rows `PC-S05-ABC-DAY`, both added at this resolution; the registry [README](../../../registry/README.md) names the addition. Adopted as the stable registry lists it |
| Canonical Missal owner | [Nativity of the Lord](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md), at the registry-fixed path. It is one record for the parent's four Masses and already held the Vigil, the Night and the Dawn. This resolution only inserted the Mass during the Day into that file, so no second owner exists. It alone carries the formulary's witnesses, locators, element boundaries, variation check and rights disposition; this record cites it |
| Build edge | None to write. The build finds the shared owner from the link in the formula-dispositions row |
| Missal | *Misal Romano, tercera edición*, for the dioceses of the United States (Spanish, 2018). Latin base: *Missale Romanum*, editio typica tertia (2002), *reimpressio emendata* (2008). The Spanish book is not held; two publishers' previews were read and show no page of this formulary (owner, findings 7 and Y9) |
| Leccionario | The Mexican *Leccionarios* I–III (© 1987, fifth edition 2004) as the USCCB publishes their readings at `https://bible.usccb.org/es`. At this Mass they agree with the *Ordo lectionum Missae*, editio typica altera (1981), on every boundary. The printed Mexican volumes were not inspected |
| Other controlling books | The *Institutio Generalis Missalis Romani*, in the states listed under *General Instruction states read*; the *Normae universales de anno liturgico et de calendario* and the *Calendarium Romanum generale*, in the Latin of the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and 2027, with the 2027 calendar's Spanish appendix |
| Territory | Dioceses of the United States of America, national calendar, celebrations in Spanish. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied; none could displace this Mass (`local-proper-calendar` below) |
| Language and publication mode | Full three-document study, authorized for provider `claude` on 16 December 2026 by `guidance/liturgy/propers-production-plan.md`, which names this identity; the plan's decision of 23 December 2026 extends to publication once the guide is accepted, archived and past its deploy gates. **Not** reference-only |
| Requested and appointed cycle | Requested: `ABC`. Appointed on the date: no. 16, common to the three years. The date falls in Year B, and that governs nothing here |
| Homily audience | *Asamblea parroquial hispana de adultos en los Estados Unidos*, addressed as *ustedes*. The homily adds no text to this inventory |

## The Spanish title

The title of the day, exactly as the 2027 USCCB calendar's *Títulos litúrgicos*
list prints it, is **«Natividad del Señor»**.

- *Witness.* The list, printed p. 54 (PDF p. 56), in artifact
  `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`.
- *Registered passage, reused.*
  `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-adviento-y-navidad`.
  No new passage is needed.
- *This Mass's own name.* The list names the solemnity and not its four Masses.
  The USCCB Spanish readings page heads its readings «La Natividad del Señor
  (Navidad)» and, under that, «Misa del día». The Spanish *Directorio homilético*
  has the same name for this Mass (no. 115). A document that uses it takes it
  from those two witnesses, not from the *Misal*, whose heading for this Mass is
  not held. (The Catholic Book Publishing preview's index has «Misa del día» for
  Easter Sunday; that says nothing of Christmas.) The page's first heading is
  never the title of the day. The Latin heading is *Ad Missam in die*.
- *Rights.* `[celebration_titles]` in
  `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`: one title may
  name the one celebration a study treats; the list is not reproduced.

## Occurrence on 25 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-25` returns the Nativity, as two unranked candidate
entries for the one solemnity; Sunday cycle B, weekday cycle I, liturgical year
2027. `calendar-rubrics` was run and gave no answer, because this checkout has no
derived rubrics file. Nothing rests on the computation.

**Governing Latin**, in the registered 2002 Missal (hash-matched; see the
owner), text layer:

- Universal Norms no. 3 (physical p. 64): the liturgical day runs from midnight
  to midnight, but the celebration of a solemnity begins on the evening before.
- No. 11 (p. 65): some solemnities also have a Vigil Mass for that evening.
- Nos. 33–34 (p. 67): Christmas Time begins with First Vespers of the Nativity.
  The Vigil Mass belongs to the evening of 24 December. On the day of the
  Nativity Mass may be celebrated three times, by ancient Roman tradition: *in
  nocte*, *in aurora* and *in die*. This is the third of the three.
- Nos. 59–60 (pp. 70–71): the Nativity stands at place 2.
- The *Calendarium Romanum generale* (p. 81) inscribes *In Nativitate Domini*,
  *Sollemnitas*, on 25 December.

**No source read states an hour.** The three Masses are to be celebrated each at
its own time (the rubric at the Night, physical p. 104), and this one is named
for the day. A document may not give it a clock time.

**Dated official witnesses**, each fetched on 31 December 2026. All are
restricted, and none is retained.

| Witness | Identity and check | What it states |
| --- | --- | --- |
| USCCB, *Liturgical Calendar* 2027 | Artifact `…2027.usccb-pdf-d7997b57`; SHA-256 `d7997b57de96fdbf6433af917a65597b108c720c930f3c39356bf0f5058074ce`, 662,348 bytes, matched | Printed p. 13 (PDF p. 15): Friday 25 December, the Nativity of the Lord, solemnity, white, holy day of obligation; the Day with Is 52:7-10 / Heb 1:1-6 / Jn 1:1-18 or 1:1-5, 9-14, no. 16. Printed p. 5 (PDF p. 7): Year B from 29 November 2026. Printed p. 48 (PDF p. 50): the same Day line for Saturday 25 December 2027, in Year C. Spanish appendix, printed p. 51 (PDF p. 53): note 1, that the citations follow the New American Bible; printed p. 53 (PDF p. 55): no entry of the Spanish proper calendar on 24 or 25 December |
| USCCB, *Liturgical Calendar* 2026 | Artifact `…2026.usccb-pdf-4bd9add0`; SHA-256 `4bd9add07512396a2323aa977bc4816a5fad6348262e12740bcee97c77372d02`, 839,777 bytes, matched | Printed p. 47 (PDF p. 49): the same entry for 25 December 2026. Printed p. 13 (PDF p. 15): the same Day line for Thursday 25 December 2025, in Year A |
| USCCB, Spanish readings page for this Mass, <https://bible.usccb.org/es/bible/lecturas/122526-Day.cfm> | One direct request: HTTP 200, 58,268 bytes, SHA-256 `7cfdbc5331d05333c46cb7a7026363e78487fea349f835191912d39ed6957b45`. **This state is not registered**; source registration owes it a record. A state of 16 December 2026 is registered: `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2026-12-25-day.lectionary-16-numbered-e547f03d`. It was not compared with this one | "Lectionary: 16". Citations as printed: *Primera Lectura*, `52, 7-10`; *Salmo Responsorial*, `Salmo 97, 1. 2-3ab. 3cd-4. 5-6`, with `(3cd)` at the response; *Segunda Lectura*, `Hebreos 1, 1-6`; *Aclamación antes del Evangelio*, no citation; *Evangelio*, `Juan 1, 1-18 o 1, 1-5. 9-14`, the longer form first and the shorter printed in full after it. The notice names the Mexican *Leccionarios* I–III and says that the psalms are Mexico's and a parish may use another text. *Typographic hazard:* the page spells *Isaías* in the citation line with a Greek iota; never copy it |

The Latin and the three witnesses agree on the celebration, the number and every
boundary that each gives. Neither calendar prints the psalm or the acclamation.

**The precept.** The Nativity is a day of precept (can. 1246 §1), and the
precept is fulfilled at a Mass on the day itself or on the evening before (can.
1248 §1). Both canons were read in the Holy See's Spanish, artifact
`artifact.catholic-church.codex-iuris-canonici-1983.2026-12-26-spanish-vatican-web.cann1246-1248-sp-html-2a81b995`,
hash-matched.

## Appointed inventory

Thirteen ritual places carry fourteen keyed elements, because the Gospel has two
forms. The keys and their order are the counterpart's, as the section
architecture requires; the three Prefaces stand under one key. Missal elements
are cited to the owner. The *Ordo*'s boundaries were read at no. 16 in a page
image of artifact p. 66 (printed p. 12) of the registered scan
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(SHA-256 `ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d`,
21,487,058 bytes, matched).

Citations follow the Spanish liturgical style. **Psalm numbering:** the psalm
takes the liturgical (Greek and Vulgate) number that the *Ordo* and the USCCB
Spanish page use, with the Hebrew number in parentheses: *Sal 97 (98)*. The verse
numbers coincide in the two systems.

| Order | Key | Element (Spanish name) and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Antífona de entrada*, *Puer natus est nobis, et filius datus est nobis*, cf. Is 9, 5; owner, findings Y2 and Y3 | Introductory Rites. One antiphon, adapted from its verse. The number is the 2008 correction; the 2002 book has *Is 9, 6* | required |
| 2 | `collect` | *Oración colecta*, *Deus, qui humanae substantiae dignitatem*; owner, findings Y7 and Y8 | After the Gloria; concludes the Introductory Rites | required |
| 3 | `first-reading` | *Primera lectura*, Is 52, 7-10; Leccionario no. 16 | Four verses. The call to Sion to wake (vv. 1–6), the departure (vv. 11–12) and the servant who suffers (from v. 13) are not read | required |
| 4 | `responsorial-psalm` | *Salmo responsorial*, Sal 97 (98), 1. 2-3ab. 3cd-4. 5-6, response from v. 3; Leccionario no. 16 | Vv. 7–9 are not sung: the sea, the rivers and hills, and the Lord who comes to judge | required |
| 5 | `second-reading` | *Segunda lectura*, Hb 1, 1-6; Leccionario no. 16 | The opening of the Letter. The further comparison with the angels (vv. 7–14) is not read | required |
| 6 | `acclamation` | *Aclamación antes del Evangelio*: Aleluya with its verse, *Dies sanctificatus illuxit nobis*; Leccionario no. 16 | Before the Gospel. Neither the *Ordo* nor the Spanish page gives it a citation: it is a composed verse and may not be called Scripture | required |
| 7 | `gospel-long` | *Evangelio, forma larga*, Jn 1, 1-18; Leccionario no. 16 | The whole Prologue. The witness of John that follows (from v. 19) is not read | appointed alternative |
| 7 | `gospel-short` | *Evangelio, forma breve*, Jn 1, 1-5. 9-14; Leccionario no. 16 | Omits vv. 6–8 and 15–18: every mention of John the Baptist, the fullness and *gratiam pro gratia*, Moses, and the Son who makes known the unseen God | appointed alternative |
| 8 | `prayer-over-offerings` | *Oración sobre las ofrendas*, *Oblatio tibi sit, Domine, hodiernae sollemnitatis accepta*; owner, findings Y7 and Y8 | Liturgy of the Eucharist, after the preparation of the gifts | required |
| 9 | `preface` | *Prefacio* I, II or III of the Nativity; owner, finding Y4 | Opens the Eucharistic Prayer. A Preface of the Nativity is appointed; which of the three is not | three appointed alternatives |
| 10 | `communicantes` | The proper *Communicantes*, day form; owner, findings 5 and Y5 | Inside Eucharistic Prayer I only | conditional |
| 11 | `communion-antiphon` | *Antífona de la Comunión*, *Viderunt omnes fines terrae salutare Dei nostri*, cf. Sal 97 (98), 3; owner, finding Y3 | At Communion. One antiphon | required |
| 12 | `prayer-after-communion` | *Oración después de la Comunión*, *Praesta, misericors Deus, ut natus hodie Salvator mundi*; owner, finding Y8 | Concludes the Communion Rite | required |
| 13 | `solemn-blessing` | *Bendición solemne*, *In Nativitate Domini*, *Deus infinitae bonitatis*; owner, findings 6 and Y6 | Concluding Rites, in place of the simple blessing | permitted (optional) |

The Mass has no Sequence, Offertory antiphon, second Collect, *Hanc igitur* or
prayer over the people. At no. 16 the *Ordo* gives no alternative for either
reading, the psalm or the acclamation.

**One of the two forms of the Gospel is read, and either suffices.** The *Ordo*
calls them *longior* and *brevior* and prefers neither at no. 16. No statement
about what the assembly hears may rest on vv. 6–8 or 15–18 without saying that
they are in the longer form only.

### What the Spanish readings page has, where it bears on the argument

The page's text was read and is not reproduced. The following are facts about
it, with single words quoted for comparison. They describe this page's state and
not the printed *Leccionario* or every parish's book. Several differ from what
the English edition proclaims, so **no statement about the proclaimed text may be
carried over from the English records**.

| Passage | What the Spanish page has |
| --- | --- |
| Is 52, 7 | What is seen on the mountains is the messenger himself, running, and not his feet. God is king, in the present tense; the Clementine has a future and the *Nova Vulgata* a perfect |
| Is 52, 8 | The watchmen see the Lord, who himself returns (*retorna*) to Sion |
| Is 52, 9 | The *ruinas* sing; God *rescata* and *consuela* |
| Is 52, 10 | He uncovers his arm (*descubre*). The whole earth, not its ends, will see the *salvación*, in the future tense |
| Response, from v. 3 | The whole earth, not its ends, has seen the *Salvador*, a person, in the past tense; the Latin has *salutare* |
| Sal 97, 1–3 | *Victoria* in vv. 1, 2 and 3 |
| Sal 97, 5–6 | Harp and trumpets (*clarines*) before the Lord as king |
| Hb 1, 1–2 | The present *tiempos*, with no word for the last days |
| Hb 1, 3 | *Resplandor* of the glory, and a faithful *imagen*. The Son upholds all things by his *palabra*. The cleansing of sins comes first, and then he sits down |
| Hb 1, 5 | *Hoy* |
| Hb 1, 6 | "Again" introduces another quotation; it does not say that the Son is brought in a second time |
| Acclamation | *Hoy*; a great *luz*; a day called *sagrado*; the nations are called to adore |
| Jn 1, 1. 9. 14 | *Palabra*, always in a phrase that speaks of a person; never *Verbo* |
| Jn 1, 3 | The words *quod factum est* close v. 3; they do not open v. 4 |
| Jn 1, 5 | The darkness did not receive the light |
| Jn 1, 9 | The *Palabra* is supplied as the subject. It is every man *who comes* into the world, as in the Clementine |
| Jn 1, 13 | *Sangre*, singular, and the *deseo* of the flesh |
| Jn 1, 14 | He became *hombre*. **There is no word for flesh here.** He *habitó*; *unigénito* |
| Jn 1, 16 | *Gracia* joined to *gracia* by *sobre* |
| Jn 1, 18 | *Hijo*, with *unigénito*, as in the Clementine; the *Nova Vulgata* has *Deus* |

Two consequences bind the documents.

- **The line that runs through the Mass in Latin is broken in Spanish.** Is 52,
  10, the response, Sal 97, 3 and the Communion antiphon have the one phrase
  *salutare Dei nostri*. On this page the first three are heard as *salvación*,
  *Salvador* and *victoria*. An argument from the repeated phrase must take it
  from the Latin and say so.
- **«La Palabra se hizo carne» is not what is read.** Verse 13 has *carne* and
  v. 14 has *hombre*. An argument that turns on *flesh*, or on the title *Verbo*,
  must say which text has the word: the Latin, or Torres Amat.

### *Hodie*, light and sight in the whole Mass

This is a reading of the Latin of the formulary and of the *Ordo*'s texts in the
Clementine.

- ***Hodie*** stands in Hb 1, 5, the acclamation, the Prayer after Communion and
  Preface III, and *hodiernae* in the Prayer over the Offerings. It is not in the
  Entrance antiphon, the Collect, Isaiah, the psalm, the Communion antiphon or
  Prefaces I and II.
- **Light** stands in the acclamation, Jn 1, 4–5 and 7–9, Hb 1, 3 (*splendor*),
  Prefaces I and III (*effulsit*) and the blessing. It is not in the Collect, the
  other two prayers, Isaiah or the psalm.
- **Seeing** stands in Is 52, 8 and 10, the response and Sal 97, 3, the Communion
  antiphon, Jn 1, 14 and 18 and Prefaces I and II. The tense changes: *videbunt*
  in Isaiah, *viderunt* in the psalm and the antiphon, *vidimus* in John. Jn 1, 18
  says that no one has seen God, and the shorter Gospel leaves it out.

### The *Ordo*'s tituli and rubrics

At no. 16 the *Ordo* prints as tituli *Videbunt omnes fines terrae salutare Dei
nostri* (Isaiah), *Locutus est nobis Deus in Filio* (Hebrews) and *Verbum caro
factum est, et habitavit in nobis* (John). *Praenotanda* no. 123 (artifact p. 49)
says that a titulus shows a reading's chief theme and, where necessary, the link
between the readings of a Mass. No. 122 e, on the same page, has the reading from
Hebrews announced without naming Paul.

A rubric printed after no. 13 (artifact p. 65, page image) lets more suitable
readings be chosen, at the Masses *in die Nativitatis*, from one or other of the
three Masses, for the pastoral good of the assembly
(`nativity-readings-faculty`).

## Boundary checks made against tracked Scripture

The Clementine Vulgate (`edition.catholic-church.vulgata-clementina.ebible-latvuc`),
the registered *Nova Vulgata* pages for Isaiah, Psalms, Hebrews and John (fresh
copies hash-matched) and Torres Amat were read at every appointed verse and at the
antiphons' sources. The verse numbers of the readings and the psalm coincide in
all of them. **Isaiah 9 does not:** the antiphon's 9, 5 is 9:6 in the Clementine
and Torres Amat.

The Latin editions differ where an argument may rest:

| Verse | Clementine | *Nova Vulgata* |
| --- | --- | --- |
| Is 52, 7 | *Regnabit Deus tuus* | *Regnavit* |
| Is 52, 8 | *cum converterit Dominus Sion*: the Lord brings Sion back | *cum redierit Dominus ad Sion*: he returns |
| Is 52, 10 | *Paravit* | *Nudavit* |
| Sal 97, 4 | *cantate* | *erumpite* |
| Hb 1, 3 | *purgationem peccatorum faciens, sedet* | *purgatione peccatorum facta, consedit* |
| Hb 1, 6 | *Et cum iterum* | *Cum autem iterum* |
| Jn 1, 9 | *venientem in hunc mundum*: of every man | *veniens in mundum*: may be said of the light |
| Jn 1, 18 | *unigenitus Filius* | *unigenitus Deus* |

At Is 52, 8 and 10 and Hb 1, 3 the Spanish page goes with the *Nova Vulgata*; at
Jn 1, 9 and 18, with the Clementine. Hb 1, 5 quotes Ps 2:7 and 2 Sm 7:14 (2 Kings in the
Vulgate's naming); for Hb 1, 6 compare Ps 96 (97):7. No Greek or Hebrew was read
for this record.

## Torres Amat verse texts: availability and gaps

Edition `edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`;
the verse files matched their registered hashes. The 1883 spelling is kept in
quotation.

| Appointed passage | Verse file | Tracked text | What a quotation must respect |
| --- | --- | --- | --- |
| Is 52, 7-10 | `…verse-text-27-isaias-9713dff8` | present, every verse | V. 7 is future, «Reinará luego», and adds «y tú con él». V. 8: the Lord brings Sion back, with «del cautiverio» added. **V. 10 has a person, «al Salvador que envia nuestro Dios»**, where the page has *salvación* |
| Sal 97 (98), 1-6 | `…verse-text-21-salmos-cf02dd5e` | present, every verse | V. 1 carries the psalm's title, to be left out. V. 2 «su Salvador». **V. 3 «la salvacion que nuestro Dios nos ha enviado»**, where the page's response has *Salvador* and its strophe *victoria* |
| Hb 1, 1-6 | `…verse-text-65-hebreos-88555682` | present, every verse | V. 2 «últimamente», and «Jesu-Christo» is added. V. 3 «vivo retrato de su sustancia ó persona». V. 6 «Y otra vez al introducir»: here *again* goes with the bringing-in, against the page |
| Jn 1, 1-18 | `…verse-text-50-juan-0467ac80` | present, every verse, so both forms | *Verbo* throughout. V. 5 «no la han recibido». V. 9 makes the Word the subject and adds «cuanto es de sí». V. 13 «nacen», with «por la gracia» added. **V. 14 «se hizo carne»**, with «Y para eso» added before it. V. 18 adds «ab eterno» and «en persona» |
| Entrance antiphon's source, Is 9, 5 (his 9, 6) | Isaiah file | present | Source only. It has all the names; the antiphon has none of them |
| Ps 2:7 and 2 Sm 7:14, quoted in Hb 1, 5 | Psalms file; `…verse-text-10-2-samuel-733e5d3f` | present | Not appointed texts |

**No appointed passage is missing.** The honest gaps are these:

- **Scan collation is owed.** The tracked rows cover only Is 9:6 among these
  verses (`scan-collation-a4eb54a7`, agreeing). Is 52:7–10, Ps 97:1–6, Hb 1:1–6, Jn
  1:1–18 and any verse quoted from Ps 2 or 2 Sm 7 must be compared with the
  printed leaves before they are quoted.
- **Torres Amat and the page exchange their words.** Where one has *Salvador*, the
  other has *salvación*, at both Is 52, 10 and Sal 97, 3. A quotation of either
  verse must not be offered as what the assembly has just heard.
- **His additions are interpretation.** The added phrases named above may not carry
  an argument.
- **The Entrance antiphon's exact form has no Spanish text here.** Torres Amat
  gives its source, labelled as such, with the differences stated.
- The response, the acclamation and the readings as proclaimed belong to the
  *Leccionario* and are not reproduced.
- The prayers, Prefaces, *Communicantes* and blessing have no Spanish text here
  (*Rights state*).

## Relationship classes, preliminary

The 1981 *Praenotanda* control. No. 95 (artifact p. 40, page image) says that for
the Vigil and the three Masses of the Nativity the readings, prophetic and other,
are chosen from the Roman tradition. The first reading, the second reading and
the Gospel are therefore each `seasonal or ritual`. None is `semi-continuous`,
and the *Ordo* states no `officially correlated` pairing. Under the General
Instruction nos. 61–62 the psalm is `responsorial` and the verse before the
Gospel `acclamatory`. These recurrences are each a `textual observation`:
*salutare Dei nostri* in Isaiah, the psalm and the Communion antiphon; the three
tenses of seeing; the child or Son given in the antiphon and the Son of Hebrews;
God who spoke, and the Word; and birth from God in Jn 1, 13 and the Prayer after
Communion. Any further connection is `source-grounded synthesis` or an `editorial
or AI proposal`.

The Spanish *Directorio homilético* (2014), nos. 110–119, is an official help to
the homilist for these Masses. It was read in the registered artifact
`artifact.congregation-for-divine-worship-and-the-discipline-of-the-sacraments.homiletic-directory.2014-spanish-iglesia-cl.iglesia-cl-pdf-7743e884`
(hash-matched). No. 115 is on this Mass: the Prologue says who the child of the
manger is, and Hebrews and the acclamation are read with it. No. 116 turns to
the Day's own prayers and calls the Collect one of the oldest; no. 117 joins
*hoy* and the exchange to that Collect, to the Eucharist and to Preface III; no.
118 takes up immortality in the Prayer after Communion; no. 111 speaks of light
and Preface I. **Hazard:** its Spanish of the Collect adds the image and likeness
of God and *hoy*, and neither is in the Latin (owner, finding Y8). It is another
translation, and must never be taken for the United States *Misal*.

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. *GI* is the General
Instruction, in the states listed in the next section.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `gospel-longer-or-shorter` | *Ordo* no. 16, *longior* and *brevior*; the Spanish page and both calendars | appointed alternative | 7 | Unselected. The study treats the longer form and marks what the shorter leaves out. An argument must stand in either |
| `nativity-preface-choice` | The formulary's rubric *Praefatio de Nativitate, pp. 520-522*; Order of Mass nos. 35–37 | appointed alternative | 9 | Unselected. No rubric prefers one of the three for this Mass (owner, finding Y4). An argument that needs one names it |
| `nativity-readings-faculty` | *Ordo*, rubric printed after no. 13 | permitted | 3–7 | Unselected. Readings of the Night (no. 14) or the Dawn (no. 15) may be used. This study treats no. 16 |
| `three-masses-faculty` | Universal Norms no. 34; the Missal's rubric at the Night (physical p. 104); GI 204 c | permitted | whole Mass | Every priest may celebrate or concelebrate the three Masses, each at its own time. No text changes |
| `roman-canon-communicantes` | The formulary's rubric and the rubric after each Preface (owner, findings 5 and Y5) | conditional | 10 | Said only with Eucharistic Prayer I, and at this Mass in its day form |
| `eucharistic-prayer-with-appointed-preface` | GI 365 a–c | permitted | Eucharistic Prayer | Unselected. Prayer I is suited especially to days with a proper *Communicantes* (365 a) |
| `eucharistic-prayer-iv-with-preface` | GI 365 d: when a Mass has no Preface of its own, and on Sundays in Ordinary Time | not applicable | 9 | This Mass has an appointed Preface |
| `entrance-or-communion-chant-substitution` | GI 48 and 87: the *Graduale Romanum*, the *Graduale simplex*, or another chant approved by the Conference; without singing the antiphon is recited | permitted | 1, 11 | Unselected. Where another chant is sung, the antiphon is not heard. The child given to us (Is 9, 5) then has no other hearing in this Mass; the line of the Communion antiphon is still heard in the response |
| `psalm-or-acclamation-chant-substitution` | GI 61–63; *Ordo* nos. 173–174 (artifact pp. 151–152, page images): for Christmas Time the common response *Hodie vidimus gloriam tuam, Domine* and Ps 97 | permitted | 4, 6 | Unselected. The common psalm has the same verses and response as this Mass. Separately, the USCCB page says that a parish may use another psalm text |
| `offertory-chant` | GI 74 | permitted | preparation of the gifts | Unselected. The Missal prints no antiphon here |
| `concluding-blessing-form` | The formulary's rubric; the section rubric, physical p. 370 | permitted | 13 | Unselected. Without it the simple blessing is given |
| `sprinkling-rite` | GI 51: on Sundays | not applicable | Introductory Rites | 25 December 2026 is a Friday |
| `vigil-mass-of-24-december` | *Ordo* no. 13; both national calendars | not applicable | whole Mass | A different Mass |
| `ritual-or-various-needs-mass` | GI 372 and 374 | not applicable | whole Mass | Excluded on solemnities |
| `local-proper-calendar` | Universal Norms nos. 59–60 | not applicable | whole Mass | None displaces the Nativity |

| Place | Text and appointment | Status |
| --- | --- | --- |
| *Gloria* | The formulary's rubric; GI 53 | required |
| *Credo* (*Símbolo*) | The formulary's rubric; GI 68. All kneel at the words of the Incarnation (*genuflectitur*; GI 137) | required |
| *Homilía*; *Oración universal* | The homily is obligatory on days of precept at Masses with the people (GI 66). GI 69 governs the Universal Prayer. No appointed text for either | required homily; no appointed text |
| Mixing of water and wine | Order of Mass no. 24 (physical p. 309), said quietly at every Mass. It has nearly the last clause of this Mass's Collect (owner, finding Y7) | required; ordinary, not proper |
| Colour | White, GI 346 a and the 2027 calendar | required |
| Announcement of the Nativity | The Catholic Book Publishing preview's index places it in an appendix of the Spanish *Misal*. The page was not read. Nothing in this formulary appoints it | not part of this inventory |
| Sequence; *Hanc igitur* | None appointed | not applicable |

## General Instruction states read

- **Latin**, in the registered 2002 Missal, text layer: nos. 48 (physical p. 17),
  51 and 53 (18), 61 (19), 62–63, 66 and 68 (20), 69 (21), 74 (22), 87 (24), 137
  (30), 204 (37), 346 (52), 365 (55–56), and 372 and 374 (56).
- **Spanish of the Holy See's web site**, headed *Instrucción General del Misal
  Romano*:
  <https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20030317_ordinamento-messale_sp.html>,
  SHA-256 `df7b780f5df7ac17779cc98e083c2a2c678805b62e69106602a62d77cce788e8`,
  327,453 bytes, read on 31 December 2026 at the same numbers. The state is
  registered.
- **Not read: the United States Spanish text** (© 2019 USCCB). Its landing page
  answered, but the live page of chapter II answered HTTP 403 to one request, and
  the other chapters were not asked for. No statement here rests on the United
  States adaptations.

## Spanish book names and Mass-part names used

From `src/sources/inventories/liturgical-terms-es-us-v1.toml`:

| Use | Form | Note |
| --- | --- | --- |
| Books | *Isaías*, *Is*; *Salmo*, *Sal*; *Hebreos*, *Hb*; *Juan*, *Jn* | *Hb* is verified there and *Heb* is not, so *Hb* is kept throughout. *Jn* is listed as unverified |
| Mass parts | *Antífona de entrada*; *Oración colecta*; *Primera lectura*; *Salmo responsorial*; *Segunda lectura*; *Aclamación antes del Evangelio*; *Evangelio*; *Oración sobre las ofrendas*; *Prefacio*; *Antífona de la Comunión*; *Oración después de la Comunión*; *Bendición solemne*; *Homilía* | *Antífona de la Comunión* is recorded there as `verified = false` |
| The proper *Communicantes* | «Reunidos en comunión» propio | No termbase entry. The Holy See's Spanish no. 365 a and the heading in the Liturgical Press preview use these words |
| The book of norms | *Instrucción General del Misal Romano* | in the termbase |

*Forma larga* and *forma breve* are this record's words for the *Ordo*'s *longior*
and *brevior*; no termbase entry was looked for.

## Rights state

`src/sources/inventories/liturgical-spanish-us-rights-v1.toml` governs, under
`guidance/liturgical-text-publication-policy.md`:

- **Misal Romano.** Withheld on every surface: neither printed nor closely
  paraphrased. Each antiphon, prayer, Preface, the *Communicantes* and the
  blessing appear by Latin incipit and a Spanish description. No project
  translation of a prayer is offered in their place, and no prayer is composed.
- **Leccionario.** Withheld, the response and the acclamation included. Readings
  are cited by number and boundaries and linked to
  <https://bible.usccb.org/es/bible/lecturas/122526-Day.cfm>. A single word may be
  compared where an argument needs it.
- **Latin.** Incipits and the short phrases a finding turns on, as in the owner.

## Lawful study-text routes

- **Scripture.** Torres Amat as above, labelled as a study text and not the text
  proclaimed at Mass, after scan collation.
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

1. **Source registration.** The state of the Spanish readings page read here
   (`7cfdbc53…`) needs its own record. The registered state of 16 December
   (`e547f03d`) is another one.
2. **Torres Amat.** Collate the verses listed under the gaps with the printed
   leaves.
3. **The original languages.** Read the Hebrew and Greek of Is 52:7–8 (the feet;
   whether the Lord returns or brings back) and of Ps 97 (98):3; the Greek of Hb
   1:3 and 6 (the image, the order of cleansing and sitting, and what *again*
   goes with); and the Greek of Jn 1:3–5 (the stop, and *received* or
   *overcame*), 9, 13, 14, 16 and 18, with the variants at 13 and 18.
4. **The proclaimed Spanish and the interpretations.** Test each of the
   counterpart's three against the table above. `word-seen` keeps *hombre*,
   *habitó* and the seeing, and gains a response in which the *Salvador* himself is
   seen; it must take *flesh* and the repeated *salutare* from another text.
   `child-king` keeps *hoy* and the Son in Hebrews and a king in Isaiah and the
   psalm; its child is in the Entrance antiphon only. `born-of-god` keeps v. 13,
   and its exchange rests on the Collect, the Prayer after Communion and Preface
   III, none of which can be quoted in Spanish.
5. **The antiphons and the prayers.** Their older Latin sources, from the leads in
   the owner and the English leaf's `propers/verified.md`, each at its own
   witness: *magni consilii Angelus*, *fines* in the psalm, the acclamation's
   verse, and the three prayers.
6. **The Prayer over the Offerings.** *Qua* may refer to the offering or to the
   solemnity (owner, finding Y8). A description must not settle it silently.
7. **Every patristic locus in the handoff**, at its source, with Spanish
   renderings under the rights and rendering rules. Authors who comment on the
   older third Mass of Christmas had a different Collect and Secret, by the
   English record; check that before citing one for this Mass as a whole.
8. **Chronology.** `research/chronology-inputs.toml` with the fourteen keys above
   and the owner as `shared_owner`. The query for the Entrance antiphon uses the
   Vulgate address Is 9:6. The acclamation has no scriptural citation. No
   biblical date is asserted here.
9. **Dependencies.** Declare the owner, this edition-locale's registry, the
   Spanish rights record, the termbase and the Latin rights record in
   `research/review-dependencies.toml`. The Vigil's registry rows are still to be
   joined; regenerate what depends on the registry's hashes when they are.
10. **Not read here:** the Spanish *Misal*'s formulary, the printed Mexican
    *Leccionario*, the United States Spanish General Instruction, the Spanish
    text of the announcement of the Nativity, and any patristic or modern
    commentary.

## Note added by the research stage (31 December 2026)

Items 2, 3, 5 and 7 of the plan above are done, and item 6 is kept open as it asks. The
Torres Amat verses agree with the printed leaves, all 36 of them; the Hebrew and the Greek were
read; the older Latin sources were read. The results are in `scope.md`, sections 2, 3
and 8, in `propers/verified.md`, and in the shared owner, finding Y10. Nothing in
this record was found wrong. Item 1 is still owed to source registration.

## Note added by the source-registration stage (31 December 2026)

Item 1 is done. The state of the bishops' Spanish page that is described above as not registered is
now `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2026-12-25-day.lectionary-16-html-7cfdbc53`.
The collation of the verses, which this record names as owed, is `scan-collation-31bc07df`.
