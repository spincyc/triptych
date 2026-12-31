# Celebration context and complete appointed inventory (es-US)

Resolved on 30 December 2026 by the context resolution (iteration 0) of the
Claude `proper-study` v26 run `1b9f16134e98f6db`, seeded at commit
`aebb0bf7338833ec2d65165dabd62c6e09fc3f53`, model Claude Opus 5.6. This is the
leaf's first resolution. The research handoff
`workflows/handoffs/spanish-christmas-2026-12-30/pc-s05-vigil.md` was supplied
and read as untrusted leads.

Of the English counterpart, this resolution read `research/context.md`, its
edition-locale's shared owner for the Nativity and its registry rows for this
Mass, as a list of what to check. Its `sections/`, `evaluations/`, production
record and web records were not opened. Claude's two Spanish Advent guides were
opened for file formats only. No other provider's guide for this Mass and no
production or review record of it was read. Nothing here comes from the 1962
calendar, Missal or propers. Every fact below rests on a witness read for this
resolution and named with its registered identity or hash.

This record settles what is studied. It contains no study prose, spoken text,
timing claim or review verdict. Research collates the sources and may correct
it from evidence.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-vigil`; calendar family `postconciliar`, path family `temporal`; language `es-US` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S05`, the Nativity of the Lord, stem `pc-s05-nativity-of-the-lord`; keys `PC-S05-ABC-VIGIL`, `-NIGHT`, `-DAWN` and `-DAY` for Lectionary nos. 13–16 |
| Formula key and slug | `PC-S05-ABC-VIGIL`; the slug is the stem plus `-abc-vigil`. `ABC` states that one set of readings serves the three years. The longer and shorter Gospel are alternatives inside the identity and take no suffix |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md) and [2026 occurrences](../../../registry/occurrences-2026.md), rows `PC-S05-ABC-VIGIL`, both added at this resolution; the registry [README](../../../registry/README.md) names the addition. Adopted as the stable registry lists it |
| Canonical Missal owner | [Nativity of the Lord](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md), at the registry-fixed path under this edition-locale. It did not exist and was opened at this resolution. It alone carries the formulary's witnesses, locators, element boundaries, variation check and rights disposition; this record cites it |
| Build edge | None to write. The `Makefile` discovers the shared owner from the formula-dispositions row and makes the owner and the registry records prerequisites of this identity's three PDFs |
| Missal | *Misal Romano, tercera edición*, for the dioceses of the United States (Spanish; confirmed 1 July 2016, Prot. n. 170/14; required from 2 December 2018). Latin base: *Missale Romanum*, editio typica tertia (2002), *reimpressio emendata* (2008). The Spanish book is not held; two publishers' previews were read and show no page of this formulary (owner, finding 7) |
| Leccionario | The Mexican *Leccionarios* I–III (CEM; © 1987, fifth edition September 2004) as the USCCB publishes their readings at `https://bible.usccb.org/es`, by the maintainer's choice of 2026-12-12. No United States Spanish *Leccionario* is in use. They follow the *Ordo lectionum Missae*, editio typica altera (1981). The printed Mexican volumes were not inspected |
| Other controlling books | The United States Spanish *Instrucción General del Misal Romano* (translation © 2019 USCCB), in the states listed under *General Instruction states read*; the *Normae universales de anno liturgico et de calendario* and the *Calendarium Romanum generale*, read in the Latin of the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and 2027, with the 2027 calendar's Spanish appendix |
| Territory | Dioceses of the United States of America, national calendar, celebrations in Spanish. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied; none could displace this Mass (`local-proper-calendar` below) |
| Language and publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 16 December 2026 by `guidance/liturgy/propers-production-plan.md`, which names this identity; the plan's decision of 23 December 2026 extends to publication once the guide is accepted, archived and past its deploy gates. **Not** reference-only |
| Requested and appointed cycle | Requested: `ABC`. Appointed on the date: no. 13, common to the three years. The date falls in Year B, weekday cycle I, and neither governs anything here |
| Homily audience | `ARGS.audience`: *asamblea parroquial hispana de adultos en los Estados Unidos*, addressed as *ustedes*. The homily adds no text to this inventory |

## The Spanish title

The title of the day, exactly as the 2027 USCCB calendar's *Títulos litúrgicos*
list prints it, is **«Natividad del Señor»**.

- *Witness.* Edition
  `edition.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027`,
  artifact `…2027.usccb-pdf-d7997b57`; the list, printed p. 54 (PDF p. 56),
  under the group for the times of Advent and Christmas. The appendix says
  (printed p. 51, PDF p. 53) that these are the titles as the United States
  *Misal Romano, Tercera Edición (2018)* gives them.
- *Registered passage, reused.*
  `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-adviento-y-navidad`
  covers this entry. No new passage is needed.
- *The Vigil's own name.* The list names the solemnity and not its four Masses.
  Neither calendar gives the Vigil Mass a Spanish name. The USCCB Spanish
  readings page heads its readings «La Natividad del Señor (Navidad)» and,
  under that, «Misa vespertina de la vigilia». The first is that page's
  heading, never the title of the day. The second is the only official Spanish
  designation of this Mass read here; a document that uses it takes it from
  that page and not from the *Misal*, whose heading for this Mass is not held.
- *Rights.* `[celebration_titles]` in
  `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`: one title may
  name the one celebration a study treats; the list is not reproduced.

## Occurrence on 24 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar` returns for 24 December 2026 the single candidate
`advent-december-24`, the morning Mass, and for 25 December the Nativity; Sunday
cycle B, weekday cycle I, liturgical year 2027, nothing unresolved.
`tools/tpt calendar-rubrics day`, run on a structure built in scratch space,
places the first at place 9 and the second at place 2 of the table of
precedence.

**Governing Latin**, in the registered 2002 Missal (hash-matched; see the
owner), text layer:

- Universal Norms no. 3 (physical p. 64): the celebration of a solemnity begins
  on the evening of the day before.
- No. 11 (p. 65): some solemnities also have a Vigil Mass of their own, used on
  the evening of the day before if Mass is celebrated in the evening hours.
- No. 34 (p. 67): the Vigil Mass of the Nativity is used on the evening of 24
  December, before or after First Vespers. The formulary's own rubric and the
  *Ordo* at no. 13 say the same. No. 33 (p. 67) begins Christmas Time with First
  Vespers of the Nativity.
- Nos. 59–60 (pp. 70–71): the Nativity stands at place 2; the weekdays of 17–24
  December at place 9.
- The *Calendarium Romanum generale* (p. 81) inscribes nothing on 24 December
  and *In Nativitate Domini*, *Sollemnitas*, on 25 December.

**Dated official witnesses**, each fetched on 30 December 2026.

| Witness | Identity and check | What it states |
| --- | --- | --- |
| USCCB, *Liturgical Calendar* 2027 | Registered artifact `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; SHA-256 `d7997b57de96fdbf6433af917a65597b108c720c930f3c39356bf0f5058074ce`, 662,348 bytes, matched. Restricted; not retained | Printed p. 13 (PDF p. 15): Thursday 24 December, Advent weekday, violet, morning Mass, no. 200. Friday 25 December, the Nativity of the Lord, solemnity, white, holy day of obligation; the Vigil with Is 62:1-5 / Acts 13:16-17, 22-25 / Mt 1:1-25 or 1:18-25, no. 13; then nos. 14–16. Printed p. 5: Year B from 29 November 2026. Printed p. 48 (PDF p. 50): the same Vigil line for Saturday 25 December 2027, in Year C. Spanish appendix, printed p. 51: note 1, that the English citations follow the New American Bible; note 4, that Hawaii keeps as holy days the Nativity and the Immaculate Conception. Printed p. 53: the Spanish proper calendar has no entry on 24 or 25 December |
| USCCB, *Liturgical Calendar* 2026 | Registered artifact `…2026.usccb-pdf-4bd9add0`; SHA-256 `4bd9add07512396a2323aa977bc4816a5fad6348262e12740bcee97c77372d02`, 839,777 bytes, matched. Restricted; not retained | Printed p. 47 (PDF p. 49): the same entries for 24 and 25 December 2026. Printed p. 13 (PDF p. 15): the same Vigil line for Thursday 25 December 2025, in Year A |
| USCCB, Spanish readings page for the Vigil, `https://bible.usccb.org/es/bible/lecturas/122526-Vigil.cfm` | One direct request: HTTP 200, 58,787 decoded bytes, SHA-256 `1e297542e8cc3c3192dab1e162b6ecd7351a669e8b46f364635021c39f9d0cde`. Source registration registered this state the same day: `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2026-12-25-vigil.lectionary-13-html-1e297542`. An earlier state is registered too: `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2026-12-25-vigil.lectionary-13-html-43f01549` (16 December 2026, 58,774 bytes). The page is dynamic and the two are not byte-identical; the registered bytes are not held, so they were not compared. Restricted; not retained | "Lectionary: 13". Units and citations as printed: *Primera Lectura*, `62, 1-5`; *Salmo Responsorial*, `Salmo 88, 4-5. 16-17. 27 y 29`, `R. (2a)`; *Segunda Lectura*, `Hechos 13, 16-17. 22-25`; *Aclamación antes del Evangelio*, no citation; *Evangelio*, `Mateo 1, 1-25 o 1, 18-25`, the shorter form printed in full after *O bien:*. The notice names the Mexican *Leccionarios* I–III and says that the psalms are Mexico's and a parish may use another text. *Typographic hazard:* the page spells *Isaías* in the citation line with a Greek iota with tonos (U+03AF); never copy it |

Computation, the governing Latin and the three dated witnesses agree on the
celebration, the number and every boundary.

**The day around it.** The Mass of the morning of 24 December (*Ordo* no. 200)
is a different Mass, with its own formulary, 2 Sm 7 and the *Benedictus*. The
Mass of the evening is this one. The precept of the Nativity (can. 1246 §1) is
fulfilled at a Mass on the day itself or on the evening before (can. 1248 §1);
both canons were read in the Holy See's Spanish, artifact
`artifact.catholic-church.codex-iuris-canonici-1983.2026-12-26-spanish-vatican-web.cann1246-1248-sp-html-2a81b995`,
hash-matched.

## Appointed inventory

Thirteen ritual places carry fourteen keyed elements, because the Gospel has
two forms. The keys and their order are the counterpart's, as the section
architecture requires. Missal elements are cited to the owner. The *Ordo*'s
boundaries were read at no. 13 in a page image of artifact p. 65 of the
registered scan
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(SHA-256 `ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d`,
21,487,058 bytes, matched).

Citations follow the Spanish liturgical style. **Psalm numbering:** psalms take
the liturgical (Greek and Vulgate) number that the *Ordo*, the Latin Missal and
the USCCB Spanish page use, with the Hebrew number in parentheses: *Sal 88
(89)*. The verse numbers of this psalm coincide in the two systems.

| Order | Key | Element (Spanish name) and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Antífona de entrada*, *Hodie scietis, quia veniet Dominus*, Cf. Ex 16, 6-7; owner | Introductory Rites. An adapted text (owner, finding 4) | required |
| 2 | `collect` | *Oración colecta*, *Deus, qui nos redemptionis nostrae annua exspectatione laetificas*; owner | After the Gloria; concludes the Introductory Rites | required |
| 3 | `first-reading` | *Primera lectura*, Is 62, 1-5; Leccionario no. 13 | One form, continuous. It opens with the speaker who will not keep silent for Zion and ends with God's joy over her; 62, 6, the watchmen on the walls, is not read | required |
| 4 | `responsorial-psalm` | *Salmo responsorial*, Sal 88 (89), 4-5. 16-17. 27 y 29; response from v. 2a; Leccionario no. 13 | Three strophes. Vv. 6–15, 18–26 and 28 are not sung, nor is the lament that opens at v. 39. The *Ordo*'s response is *Misericordias Domini in aeternum cantabo*. The Spanish page sings the strophes in another order (below) | required |
| 5 | `second-reading` | *Segunda lectura*, Hch 13, 16-17. 22-25; Leccionario no. 13 | Paul in the synagogue at Antioch of Pisidia. Vv. 18–21 (the desert, Canaan, the judges, Samuel and Saul) are omitted, and so is the opening of v. 22 on Saul's removal (below). It ends with John's word about the sandals; v. 26 is not read | required |
| 6 | `acclamation` | *Aclamación antes del Evangelio*: Aleluya with the verse *Crastina die delebitur iniquitas terrae: et regnabit super nos Salvator mundi*; Leccionario no. 13 | Before the Gospel. Neither the *Ordo* nor the Spanish page gives a biblical citation, and none is inferred | required |
| 7 | `gospel-long` | *Evangelio*, forma larga, Mt 1, 1-25; Leccionario no. 13 (*longior*) | The genealogy from Abraham and the birth. Ends with the naming of Jesus | appointed alternative |
| 8 | `gospel-short` | *Evangelio*, forma breve, Mt 1, 18-25; Leccionario no. 13 (*brevior*) | The same narrative without the genealogy, vv. 1–17 | appointed alternative |
| 9 | `prayer-over-offerings` | *Oración sobre las ofrendas*, *Tanto nos, Domine, quaesumus, promptiore servitio*; owner | Liturgy of the Eucharist, after the preparation of the gifts | required |
| 10 | `preface` | *Prefacio*: one of the three *Praefationes de Nativitate Domini*; owner | Opens the Eucharistic Prayer. A Preface of the Nativity is appointed; which of the three is not | required; I, II and III are appointed alternatives |
| 11 | `communicantes` | The proper *Communicantes*, night form; owner, finding 5 | Inside Eucharistic Prayer I only | conditional |
| 12 | `communion-antiphon` | *Antífona de la Comunión*, *Revelabitur gloria Domini*, Cf. Is 40, 5; owner | At Communion. An adapted text (owner, finding 4) | required |
| 13 | `prayer-after-communion` | *Oración después de la Comunión*, *Da nobis, quaesumus, Domine, Unigeniti Filii tui recensita nativitate vegetari*; owner | Concludes the Communion Rite | required |
| 14 | `solemn-blessing` | *Bendición solemne*, *In Nativitate Domini*, *Deus infinitae bonitatis*; owner, finding 6 | Concluding Rites, in place of the simple blessing | optional |

The Mass has no Sequence, Offertory antiphon, second Collect, *Hanc igitur* or
prayer over the people, and the *Ordo* gives no alternative for either reading,
the psalm or the acclamation.

### What the Spanish readings page has, where it bears on the argument

The page's text was read and is not reproduced. The following are facts about
it, with single words quoted for comparison. They describe this page's state
and not the printed *Leccionario* or every parish's book. Several differ from
what the English edition proclaims, so **no statement about the proclaimed text
may be carried over from the English records**.

| Passage | What the Spanish page has |
| --- | --- |
| Is 62, 1-2 | A person, *el justo*, in the first promise of v. 1, as in the Clementine *justus ejus*, but salvation as a thing in the second, where the Clementine has *salvator ejus*. In v. 2 both terms are things |
| Is 62, 4-5 | The land's new name is a bride's, as in the *Nova Vulgata* *Nupta* and not the Clementine *Inhabitata*. At the end of v. 4 the Lord has himself married the land, where the *Nova Vulgata* says that it will be married. In v. 5 the one who marries the city is her maker, *hacedor*, in the singular. The Clementine and the *Nova Vulgata* have her sons, *filii tui*. The young man and the virgin with whom he is compared are in all of them, the page too (added by research iteration 3) |
| Sal 88 | The citation reads 4-5. 16-17. 27 y 29, but the strophes stand in the order 4-5, then 27 and 29, then 16-17: the promise to David, the son's cry to his Father, and last the people who walk in the light. *Elegido* is singular, as in the *Nova Vulgata* *electo meo* and against the Clementine *electis meis*. The response has *misericordia* in the singular and a verb of proclaiming where the Latin has *cantabo*. V. 5 has *dinastía* for *semen*. V. 16 has God's light without his face. V. 29 has *amor* for *misericordia* and an oath for *testamentum* (added by research iteration 2; `propers/verified.md` has every verse) |
| Hch 13 | It opens with a sentence placing Paul in the synagogue at Antioch of Pisidia. The second part begins at the giving of David as king, without the words *et amoto illo*, so the removal of Saul is not heard. This is the *Ordo*'s own cut, *Et exinde suscitavit illis David*. In the same verse the page has God give David praise (*alabanza*), where the Latin has him bear witness. V. 23 has God cause the Saviour to be born, where the Latin has *eduxit*. V. 25 is a denial, without a question before it, as in the Clementine and unlike the *Nova Vulgata* |
| Mt 1, 18-20 | V. 18 names *Cristo* alone, as the Clementine does. In v. 20 the angel tells Joseph not to hesitate to take Mary: *dudes en* with an infinitive, which speaks of wavering over an act and not of doubting a truth, where the Latin has *noli timere accipere*. (Corrected by research iteration 2; the first record said *doubt or hesitate*) |
| Mt 1, 22 | It names the prophet, Isaías, whom neither the Clementine nor the *Nova Vulgata* names |
| Mt 1, 25 | It has nothing answering to *donec* and does not call the child *primogenitum*. It says that Mary bore a son without Joseph's having had relations with her |

An argument about Joseph's fear, about *donec*, about *firstborn* or about the
removal of Saul therefore starts from a word the assembly does not hear on this
witness. The documents must then say which text has the word.

### The *Ordo*'s tituli and rubrics

At no. 13 the *Ordo* prints as tituli *Complacuit Domino in te* (Is 62:4),
*Testimonium Pauli de Christo, Filio David* (Acts), *Genealogia Iesu Christi,
Filii David* (the longer Gospel) and *Pariet Maria filium, et vocabis nomen
eius Iesum* (the shorter, Mt 1:21 with Mary named). *Praenotanda* no. 123
(artifact p. 49) says that a titulus shows a reading's chief theme and, where
necessary, the link between the readings of a Mass. David's name in the second
and third is the *Ordo*'s own. The Spanish page prints no tituli.

The *Ordo* closes the four Masses with a rubric allowing a celebrant at the
Masses *in die Nativitatis* to choose more suitable readings from one or other
of the **three** Masses. It does not name the Vigil
(`nativity-readings-faculty`).

## Boundary checks made against tracked Scripture

The Clementine Vulgate (`edition.catholic-church.vulgata-clementina.ebible-latvuc`),
the registered *Nova Vulgata* pages for Isaiah, Psalms, Exodus, Acts and Matthew
(fresh copies hash-matched) and Torres Amat were read at every appointed verse
and at the antiphons' sources. The verse numbers of the *Ordo*, the Clementine,
the *Nova Vulgata* and Torres Amat coincide in all of them; no conversion is
needed. In the Clementine and Torres Amat Ps 88:1 is the title, so the
response's verse is v. 2 in all.

The Latin editions differ where an argument may rest:

- Is 62:1–2: *justus ejus*, *salvator ejus*, *justum tuum*, *inclytum tuum*
  (Clementine); *iustitia eius*, *salus eius*, *iustitiam tuam*, *gloriam tuam*
  (*Nova Vulgata*). The personal reading that ancient Latin commentary relies
  on is the Vulgate's.
- Is 62:4–5: *Inhabitata*, *habitabunt in te filii tui* (Clementine); *Nupta*,
  *ducent te filii tui* (*Nova Vulgata*).
- Mt 1:25: *donec peperit filium suum primogenitum* (Clementine); *donec
  peperit filium* (*Nova Vulgata*).

## Torres Amat verse texts: availability and gaps

Edition `edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`;
the Isaiah, Psalms, Acts, Matthew and Exodus verse files matched their registered hashes. The 1883
spelling is kept in quotation.

| Appointed passage | Verse file | Tracked text | What a quotation must respect |
| --- | --- | --- | --- |
| Is 62, 1-5 | `…verse-text-27-isaias-9713dff8` | present, every verse | It expands the Vulgate: it adds a promise of unceasing prayer in v. 1, reads persons («su Justo», «su Salvador»), and has no marriage of the land in v. 4 («la Poblada») nor by the sons in v. 5. It keeps the young man and the maiden of v. 5 |
| Sal 88 (89), 2. 4-5. 16-17. 27. 29 | `…verse-text-21-salmos-cf02dd5e` | present, every verse | V. 4 has the plural «mis escogidos» and the order of the Latin, covenant and then oath; it is the Spanish page that inverts them (corrected by research iteration 3). V. 27 «autor de mi salud» |
| Hch 13, 16-17. 22-25 | `…verse-text-51-hechos-de-los-apostoles-0b020d02` | present, every verse | V. 22 opens «Y removido éste», which the *Ordo* and the Spanish page leave out: the quotation begins after it, or shows it as omitted from the reading. *Vosotros* forms |
| Mt 1, 1-25 | `…verse-text-47-mateo-ffe80191` | present, every verse | V. 20 «no tengas recelo»; v. 21 doubles the verb of saving; v. 25 has «primogénito» and **no word for *donec*** |
| Entrance antiphon's source, Ex 16, 6-7 | `…verse-text-02-exodo-b5997fb6` | present | V. 7 speaks of the Lord's *poder* where the Latin has *gloriam*, so it cannot show the antiphon's glory |
| Communion antiphon's cited source, Is 40, 5 | Isaiah file | present | It adds «por los profetas» |
| Leads for the antiphon's ending, Is 52, 10; Sal 97, 3; Lc 3, 6 | Isaiah, Psalms and Luke files | present | Is 52:10 and Lk 3:6 have «Salvador», a person, for *salutare* |

**No appointed passage is missing.** The honest gaps are these:

- **Scan collation is owed.** The edition's scan-collation and scan-corrections
  tables have no row for Isaiah 62, Psalm 88, Acts 13, Matthew 1 or Exodus 16.
  Of the passages above only Is 40:3–5 is recorded, as agreeing with its italics
  flattened. Torres Amat marks his additions in italics, and the transcription
  does not show them. Research checks the printed leaves before any of these
  verses is quoted.
- **The two antiphons have no Spanish text here.** Torres Amat gives their
  scriptural sources, labelled as such, with the departures stated.
- **The acclamation verse has no Spanish text here.** No book read
  gives it a biblical source; its nearest likeness, 4 Esdras 16:53, is outside
  the canon (`propers/verified.md`, finding 5). It appears by its Latin and a
  description.
- **No Torres Amat verse supports an argument from *donec*.** That argument
  rests on the Greek and the Latin, in the study's own labelled rendering.
- The psalm response and the readings as proclaimed belong to the *Leccionario*
  and are not reproduced.
- The prayers, Prefaces, *Communicantes* and blessing have no Spanish text here
  (*Rights state*).

## Relationship classes, preliminary

The 1981 *Praenotanda* control. No. 95 (artifact p. 40, page image) says that for the Vigil
and the three Masses of the Nativity the readings, the prophetic ones and the
others, are chosen from the Roman tradition. The first reading, the second
reading and the Gospel are therefore each `seasonal or ritual`. None is
`semi-continuous`, and the *Ordo* states no `officially correlated` pairing.
Under the *Instrucción General* nos. 61–62 the psalm is `responsorial` and the
verse before the Gospel `acclamatory`. The recurrence of David in the psalm,
Acts and Matthew is a `textual observation`. So are *hodie*, *mane* and
*crastina die* in the Entrance antiphon and the acclamation, and *gloria* in
both antiphons. Any further connection of the Missal's texts with the readings
is `source-grounded synthesis` or an `editorial or AI proposal`.

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. *Instrucción General*
numbers are cited as *IGMR*.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `gospel-longer-or-shorter` | *Ordo* no. 13, *longior* and *brevior*; both national calendars; the Spanish page | appointed alternative | 7, 8 | Unselected. Both are studied. An argument that needs the genealogy says that it is heard only in the longer form |
| `nativity-preface-choice` | The formulary's rubric *Praefatio de Nativitate*; Order of Mass nos. 35–37 | appointed alternative | 10 | Unselected. An argument that needs one Preface names it |
| `eucharistic-prayer-with-appointed-preface` | IGMR 365 a–c | permitted | Eucharistic Prayer | Unselected. Prayer I is suited especially to days with a proper *Communicantes* (365 a); Prayer II may take another Preface than its own (365 b) |
| `eucharistic-prayer-iv-with-preface` | IGMR 365 d: when a Mass has no Preface of its own, and on Sundays in Ordinary Time | not applicable | 10 | This Mass has an appointed Preface |
| `roman-canon-communicantes` | The formulary's rubric and the rubric after each Preface (owner, finding 5) | conditional | 11 | Said only with Eucharistic Prayer I, and at this Mass in its night form |
| `entrance-or-communion-chant-substitution` | IGMR 48 and 87: four options in the United States; without singing the antiphon is recited | permitted | 1, 12 | Unselected. The Missal's antiphons are studied. Where another chant is sung, the antiphon is not heard |
| `psalm-or-acclamation-chant-substitution` | IGMR 61–63. *Ordo* nos. 173–174 (artifact p. 151, text layer): for Christmas Time the common response *Hodie vidimus gloriam tuam, Domine* and Ps 97, 1. 2-3ab. 3cd-4. 5-6 with its response from v. 3c | permitted | 4, 6 | Unselected. A song or hymn may not replace the psalm. Separately, the USCCB says that a parish may use another psalm text |
| `offertory-chant` | IGMR 74 | permitted | preparation of the gifts | Unselected. The Missal prints no antiphon here |
| `sprinkling-rite` | IGMR 51: on Sundays | not applicable | Introductory Rites | 24 December 2026 is a Thursday |
| `nativity-readings-faculty` | *Ordo*, closing rubric of nos. 13–16 | not applicable | 3–8 | It concerns the three Masses of the day of the Nativity |
| `three-masses-faculty` | Universal Norms no. 34; the Missal's rubric at the Night Mass (physical p. 104); IGMR 204 c | not applicable | whole Mass | It concerns the Night, Dawn and Day Masses |
| `morning-mass-of-24-december` | *Ordo* no. 200; both national calendars | not applicable | whole Mass | A different Mass |
| `vigil-before-or-after-first-vespers` | The formulary's rubric; *Ordo* no. 13; Universal Norms no. 34 | permitted | hour of celebration | Either is allowed; no text changes. No hour is stated in the sources read |
| `ritual-or-various-needs-mass` | IGMR 372 and 374: excluded on solemnities | not applicable | whole Mass | Excluded on this solemnity |
| `concluding-blessing-form` | The formulary's rubric; the section rubric, physical p. 370 | permitted | 14 | Unselected. Without it the simple blessing is given |
| `local-proper-calendar` | Universal Norms nos. 59–60: local solemnities stand at place 4 | not applicable | whole Mass | None displaces the Nativity |

| Place | Text and appointment | Status |
| --- | --- | --- |
| *Gloria* | The formulary's rubric; IGMR 53 | required |
| *Credo* (*Símbolo*) | The formulary's rubric; IGMR 68. All kneel at the words of the Incarnation (*genuflectitur*; IGMR 137) | required |
| *Homilía*; *Oración universal* | The homily is obligatory on holy days of obligation at Masses with the people (IGMR 66). IGMR 69 governs the Universal Prayer. No appointed text for either | required homily; no appointed text |
| Colour | White, IGMR 346 a and the 2027 calendar | required |
| Announcement of the Nativity | The Catholic Book Publishing preview's index places it in the Spanish *Misal*'s appendix, from p. 1285 of that printing. The page was not read. Nothing in this formulary appoints it | not part of this inventory |
| Sequence; *Hanc igitur* | None appointed | not applicable |

## General Instruction states read

The United States Spanish *Instrucción General* was read in five registered
Internet Archive captures of the USCCB's Spanish chapter pages, edition
`edition.catholic-church.institutio-generalis-missalis-romani.2019-spanish-us-usccb-web`.
Each was answered on the first request on 30 December 2026 and matched its
registered hash.

| Chapter | Registered capture | Loci read |
| --- | --- | --- |
| II | `wayback-2026-10-07-chapter-ii-4bc66e8c` | 48, 51, 53, 61–63, 66, 68, 69, 74, 86, 87 |
| IV | `wayback-2026-03-13-chapter-iv-c86bfa00` | 137, 204 c |
| VI | `wayback-2026-02-17-chapter-vi-1c327590` | 346 a |
| VII | `wayback-2026-06-13-chapter-vii-fd465f07` | 365 a–d |
| VIII | `wayback-2026-03-10-chapter-viii-35b6e579` | 372, 374 |

The captures show the official pages on their capture dates. The live USCCB
pages were not requested.

## Spanish book names and Mass-part names used

From `src/sources/inventories/liturgical-terms-es-us-v1.toml`:

| Use | Form | Inventory status |
| --- | --- | --- |
| Books | *Isaías*, *Is*; *Salmo*, *Sal*; *Hechos*, *Hch*; *Mateo*, *Mt*; *Lucas*, *Lc*; *Éxodo*, *Ex* | *Is*, *Sal*, *Hch*, *Mt* and *Lc* verified; *Ex* recorded unverified |
| Mass parts | *Antífona de entrada*; *Oración colecta*; *Primera lectura*; *Salmo responsorial*; *Segunda lectura*; *Aclamación antes del Evangelio*; *Evangelio*; *Oración sobre las ofrendas*; *Prefacio*; *Antífona de la Comunión*; *Oración después de la Comunión*; *Bendición solemne*; *Homilía* | All verified except *Antífona de la Comunión*, `verified = false` |
| The proper *Communicantes* | «Reunidos en comunión» propio | No termbase entry. The name is that of IGMR 365 a and of the heading in the Liturgical Press preview |
| The book of norms | *Instrucción General del Misal Romano* (IGMR) | in the termbase |

## Rights state

`src/sources/inventories/liturgical-spanish-us-rights-v1.toml` governs, under
`guidance/liturgical-text-publication-policy.md`:

- **Misal Romano.** Withheld on every surface: neither printed nor closely
  paraphrased. Each prayer, the Preface, the *Communicantes* and the blessing
  appear by Latin incipit and a Spanish description of what they ask or
  proclaim. No project translation of a prayer is offered in their place, and
  no prayer is composed.
- **Leccionario.** Withheld. Readings are cited by number and boundaries and
  linked to <https://bible.usccb.org/es/bible/lecturas/122526-Vigil.cfm>. A
  single word may be compared where an argument needs it.
- **Latin.** Incipits and the short phrases a finding turns on, as in the owner.
- **Permissions.** The three requests in the Spanish rights record are unsent;
  only the maintainer may send them.

## Lawful study-text routes

- **Scripture.** Torres Amat as above, labelled as a study text and not the
  text proclaimed at Mass, after scan collation.
- **Latin and Greek comparison.** The Clementine, public domain; the *Nova
  Vulgata*, restricted, for single words and short comparisons; a registered
  Greek or Hebrew edition for any claim about the original. No Greek or Hebrew
  was read here.
- **Preface I, as history only.** The Spanish rights record's
  `[historical_prefaces]` identifies a public-domain Spanish translation
  (Vilariño 1923, printed pp. 155–156). It may be used only if research reads it
  and labels it as a historical translation, never as the *Misal*'s text.
- **Other authors.** A published Spanish translation first, else the study's own
  labelled rendering from the original, recorded in `research/renderings.toml`.
  Nothing is rendered from English.

## Remaining verification for research

1. **Source registration.** Done on 30 December 2026: the state of the Spanish
   readings page read here (`1e297542…`) is registered and bound, and the other
   artifacts named in this record are registered. These are bound at their exact
   places in the registered files, without passage records of their own, because
   their text is restricted: *Ordo* no. 13 beyond its Alleluia verse (for which
   `passage.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.gap-campaign-20261114-ordinary-christological-nativity-vigil-gospel-acclamation-comparison`
   exists), the Vigil formulary and the two previews' pages.
2. **Torres Amat.** Collate Is 62:1–5; 52:10; Ps 88:2, 4–5, 16–17, 27, 29; 97:3;
   Acts 13:16–17, 22–25; Mt 1:1–25; Ex 16:6–7 and Lk 3:6 with the printed leaves.
3. **The antiphons and the acclamation verse.** Their older Latin sources, and
   the source of *salutare Dei nostri*. The English owner takes Is 52:10 as the
   likelier basis; Lk 3:6 has the whole clause but *nostri* and must be weighed
   too (owner, finding 4).
4. **The prayers.** Their early sacramentary witnesses, from the leads in the
   English owner, each at its own witness.
5. **The proclaimed Spanish and the interpretations.** Test each of the
   counterpart's three interpretations against the table above before it is
   adopted. The reading of Zion's marriage gains a singular bridegroom, her
   maker, and loses the sons. The reading of Joseph's fear and of *donec* loses
   its words. The reading of the Son of David has a different psalm order and
   does not hear of Saul.
6. **Every patristic locus in the handoff**, at its source, with Spanish
   renderings under the rights and rendering rules.
7. **Chronology.** `research/chronology-inputs.toml` with the fourteen keys
   above and the owner as `shared_owner`. The antiphons are adaptations; the
   acclamation, prayers, Prefaces, *Communicantes* and blessing are not
   Scripture. No biblical date is asserted here.
8. **Dependencies.** Declare the owner, this edition-locale's registry, the
   Spanish rights record, the termbase and the Latin rights record in
   `research/review-dependencies.toml`. The registry files may gain rows from
   other runs; regenerate the chronology record if their hashes move.
9. **Not read here:** the Spanish *Misal*'s formulary, the printed Mexican
   *Leccionario*, the Spanish text of the announcement of the Nativity, and any
   commentary.
