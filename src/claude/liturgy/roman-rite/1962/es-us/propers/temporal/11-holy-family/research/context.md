# Celebration context and complete appointed inventory: Sagrada Familia (1962, es-US)

Written 31 December 2026 for the `proper-study` v26 production of the Claude
1962 Spanish leaf, run `3cb161bc0882970d`, seeded at commit
`95a9f5f1a50c17fe10d058924560084694066173`, by Claude (model Claude Opus 5.6,
`claude-opus-5-6`, a Claude Code harness subagent). `ARGS.date` is 2027-01-10,
`ARGS.language` is `es-US`, and `ARGS.audience` is "asamblea parroquial hispana
de adultos en los Estados Unidos". `ARGS.research_handoff` is
`workflows/handoffs/spanish-christmas-2026-12-30/t11.md`; it, the English
counterpart's `research/context.md` and `propers/verified.md`, and section 6.2 of
its `research/scope.md` were read as leads. What this record states was checked
again unless it is marked otherwise.

This record settles what is studied. The research stage completes the collation
and may correct it from evidence. The leaf held only the reserved `main.tex`
before this stage.

How a locus was checked is said in these words: "read" means read on a page
image in this stage; "text layer" means read on the facsimile's embedded text
only; "located" means found in a tracked record and not opened at its page.

Not opened: any GPT or Gemini leaf of this Mass, any production or review
record of it, and the sections, interpretations or evaluations of the English
counterpart. No postconciliar record supplies anything here. The feast of the
Holy Family in the current Missal is another Mass, with another date, other
readings and other prayers.

## Publication mode and authorization

- `guidance/liturgy/propers-production-plan.md` carries the line "Authorized
  2026-12-16: provider `claude`, identity
  `liturgy/roman-rite/1962/es-us/propers/temporal/11-holy-family`". Its prose
  names "the Holy Family on the first Sunday after the Epiphany (10 January
  2027)", says that the 1962 Spanish editions "keep the Latin appointments", and
  since 23 December allows publication on `main` once the run is accepted.
- The plan's section *Reference-only publication scope* says that no
  reference-only target is currently authorized. The ordinary schema-2 mode
  applies, with `propers/retrieved.txt` and `propers/verified.md` as a focused
  pull and a facsimile-collated transcription. A public-domain Latin antecedent
  was read for all ten elements (below), so the sources support
  `appointed_text_completeness = "complete"`; research confirms this.
- Counterpart (en-US): `claude/liturgy/roman-rite/1962/propers/temporal/11-holy-family`.
  Its section architecture, given in the handoff, is kept: the same component
  keys and kinds, interpretations and element keys. Its prose is not read.

## Identity, title and governing books

- Canonical identity: `liturgy/roman-rite/1962/es-us/propers/temporal/11-holy-family`,
  catalog ID `11`, calendar family `roman-1962`; mass key `holy-family` in the
  finding aid `src/sources/calendars/roman-1962/propers.yaml` (`registry: '11'`,
  season `epiphanytide`). `tools/check-proper-identity --calendar roman-1962`
  passes: "Identity 11 is registered in the roman-1962 calendar".
- Latin title, read (p. 39): *Dominica I post Epiphaniam* / *SANCTAE FAMILIAE
  IESU, MARIAE, IOSEPH* / *II classis*. No station is printed. The
  *Calendarium* (p. XLV) has *Dominica I post Epiphaniam: S. Familiae, Iesu,
  Mariae, Ioseph, II classis*.
- Spanish title: **Sagrada Familia (Primer Domingo después de Epifanía)**, as the
  owning catalog `es/library/traditional-latin-mass.md` prints it (row 11). The
  full name in the subtitle or the prose is *la Sagrada Familia de Jesús, María
  y José*, the form the tracked list
  `src/sources/calendar-ics/es-US/subjects/00-movable-mysteries.yaml`
  (`holy-family`) uses, which answers the Latin heading. The list
  `calendar-ics/es-US/titles.yaml` has no row for this Mass.
  - Spanish usage read in R. Vilariño, *Devocionario completo*, 5th ed., Bilbao
    1923: the Sunday is headed *Dominica I después de la Epifanía* (printed
    p. 169, PDF 171). His text for St Joseph's novena speaks of "la Sagrada
    Familia" (printed p. 409, PDF 410, read). He prints no Mass under that
    name (below).
  - No Spanish 1962 hand missal is held, so none is cited for the title.
- Other Spanish names: *II clase*; color *blanco*; tiempo de Epifanía, dentro del
  tiempo de Navidad.
- Governing edition: *Missale Romanum*, editio typica, Vatican 1962
  (`edition.catholic-church.missale-romanum.vatican-typica-1962`), on the page
  images of `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
  The copy fetched on 31 December 2026 matched the registered SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`.
  Read: PDF 120-121 at 300 dpi (the formulary), and at 170 dpi PDF 119 (the end of
  the Epiphany), PDF 366 (the Preface), PDF 47 (the *Calendarium* for January),
  PDF 10, 13, 15 and 17 (*Rubricae generales*, cited RG), and PDF 23, 24, 29, 30,
  31 and 32 (*Rubricae generales Missalis romani*, cited RGMR). PDF 33 and 122
  on the text layer.
- Page numbering: in the Proper of Time and the Prefaces the PDF page runs 81
  ahead of the printed page (PDF 120 is p. 39). In the rubrics the printed number
  runs two ahead of the PDF page (PDF 15 is p. XVII). In the *Calendarium* it runs
  two behind (PDF 47 is p. XLV).
- Formulary boundary: marginal nos. 261-272, printed pp. 39-40. Nos. 261-267 stand
  on p. 39 and 268-272 on p. 40. The Epiphany (identity `10`) ends on p. 38 with
  its Postcommunion, no. 260. Below no. 272 on p. 40 begins *Missa dominicae
  primae post Epiphaniam* (*In excelso throno*, no. 273). No text of either
  neighbour enters this Mass.
- `src/sources/inventories/missal-expected-targets-v1.toml` carries the same form
  as `roman-1962.temporal.holy-family`.
- Territory: the universal 1962 calendar. No diocese, titular, patron or
  religious calendar was supplied, so none is computed.
- Language: Latin is the liturgical text. No Spanish text in this study is
  proclaimed or approved for the 1962 Mass.
- Cycle: the 1962 Missal has no Lectionary cycle. The requested formulary and
  the one appointed on the date are the same.

## Occurrence on Sunday 10 January 2027

**The feast takes the Sunday's place, and the Sunday is not commemorated.** Three
places in the book say so, all read:

- The rubric at the head of p. 39: *De dominica I post Epiphaniam suo die nihil
  fit, sed eius locum tenet festum Sanctae Familiae Iesu, Mariae, Ioseph, cum
  omnibus iuribus et privilegiis dominicae.*
- RG 17 b (p. XII, PDF 10). A Sunday of itself excludes the permanent
  assignment of a feast; one exception is *festum S. Familiae Iesu, Mariae,
  Ioseph, celebrandum dominica prima post Epiphaniam*. These feasts *locum tenent
  dominicae occurrentis cum omnibus iuribus et privilegiis; de dominica, proinde,
  nulla fit commemoratio*. RG 16 a says the same of any feast of the Lord of the
  I or II class on a II-class Sunday, and by RG 11-12 this Sunday is of the II
  class.
- After the Collect, the Secret and the Postcommunion: *Et non fit commemoratio
  dominicae.*

In the table of precedence (RG 91, p. XVII) the feasts of the Lord of the II class
stand at row 14, and the II-class Sundays at row 15.

- **Date.** The *Calendarium* gives 1 January the letter *A* and 10 January the
  letter *c*, with nothing inscribed on 10 January. 1 January 2027 is a Friday;
  the Epiphany is Wednesday 6 January, and the first Sunday after it is the 10th.
- **Computation (finding aid only).** `tools/tpt calendar-days day --calendar
  roman-1962 --date 2027-01-10 --json` gives two candidates, `holy-family` and
  `mass-of-the-first-sunday-after-epiphany`, no commemoration and nothing
  unresolved. `tools/tpt calendar-rubrics day` for the same date, run on data built
  outside the checkout, returns `settled: true` with `holy-family` at RG 91 row 14
  (locus "RG 16 a; RG 91 row 14"). It lists the Sunday's Mass as an alternative
  formulary that does not compete, and gives no losers, no conditions, no
  choice, and one oration at Low and at sung Mass.
- **The Sunday's own Mass** (*In excelso throno*) is not lost. P. 40 heads it *Haec
  Missa dicenda est diebus ferialibus huius hebdomadae*. It has the same Gospel,
  Lk 2:42-52 (p. 41, PDF 122, text layer), but other chants, prayers and Epistle.
  The study does not present it as an option for the Sunday.
- **Season.** RG 72 (p. XV): the *tempus natalicium* runs to 13 January
  inclusive, and within it the *tempus Epiphaniae* from first Vespers of the
  Epiphany to 13 January. The 1962 calendar has no octave of the Epiphany (RG 64,
  text layer, keeps only those of Christmas, Easter and Pentecost).
- **Colour.** White: RG 119, first item (printed *d)* where *a)* is expected), and
  RG 120 a (p. XIX).

### Dated witnesses

One dated Ordo for this day is held and bound. It gives the Mass, class and colour that the rubrics give. It was also
fetched live on 31 December 2026.

| Witness | Entry for the day | State in the library |
|---|---|---|
| ICRSP France, <https://icrspfrance.fr/ordo.php?d=2027-01-10> | *dimanche 10 janvier 2027*, II classe, white; Gloria, Credo, *Or. pro Papa*; *Préface : de l'Épiphanie*. A separate note gives the external solemnity of the Epiphany | `passage.icrsp-france.ordo.2026-12-15-web.2027-01-10`, an earlier state, inspected. Today's bytes: 125,535, SHA-256 `38c3b70d19d0afa04d2c71f7dae3e039aa50653cab0cb726667ce50a8224930a` |
It is the Ordo of an institute that uses the 1962 books, in France; it
corroborates the rubrics and decides nothing. No Ordo of a U.S. diocese or community for this date is held, and
none in Spanish was found registered. The *Oratio pro Papa* of the ICRSP is that
institute's observance; the universal rubrics do not appoint it on this date.

### What depends on the day, and what is an option

| Matter | Rule | On 10 January 2027 |
|---|---|---|
| Tract, no. 266 | *In Missis votivis post Septuagesimam, omissis Alleluia et versu sequenti, dicitur* (p. 39, read) | **No se dice.** It belongs to a votive Mass |
| Paschal Alleluia, no. 267 | *Tempore autem paschali omittitur graduale, et eius loco dicitur* (p. 39, read) | **No se dice.** |
| Rubric on 13 January | *Si festum S. Familiae occurrerit die 13 ianuarii … sine commemoratione Baptismatis D. N. I. C.* (p. 40, read) | Not applicable |
| Gloria | RGMR 431 a: said when the *Te Deum* was said at Matins. The *Te Deum* is said *in omnibus festis*: *Rubricae generales Breviarii* 237 c, AAS 52 (1960), p. 637, in the text of the verified passage `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rgbr-237` | **Se dice.** |
| Credo | Printed *Credo.* after no. 268; RGMR 475 a (every Sunday, *etsi eius Officium alicui festo locum cedat*) and c | **Se dice.** |
| Preface | Printed *Praefatio de Epiphania, ratione temporis* after no. 270; RGMR 485 b (7-13 January) | **Prefacio de Epifanía**, appointed and not chosen. No. 1074, p. 285, read |
| *Communicantes* of the Epiphany | *in festo tantum* (p. 285); *tantum in ipso die festo Epiphaniae* (p. 38), both read | **No se dice.** The common *Communicantes* |
| Commemorations | None by the rubrics above. RGMR 434 b admits, on a II-class Sunday, only that of a II-class feast, and none occurs | **None** |

So the universal calendar gives one text with no choice in it: one Collect, one
Secret, one Postcommunion, at every Mass of the day.

### Local facts that are not supplied and not computed

- An *oratio imperata* is forbidden on II-class days (RGMR 457 d), and so is a
  priest's votive oration except at IV-class Low Masses (RGMR 461). One oration may
  still be joined to the Collect *sub unica conclusione* in named cases (RGMR
  444-445, with 447, 449, 451, 453 and 343 c). Say therefore that the Mass has one
  Collect, not that no prayer could ever be added.
- Votive Masses of the II class are possible on II-class days for named occasions
  (RGMR 341-342); the Mass *pro Sponsis* is forbidden on every Sunday (341).
- **External solemnity of the Epiphany.** RGMR 356-361 (pp. XXV-XXVI, read) allow a
  feast that falls in the week to be celebrated on a Sunday for the good of the
  faithful, *absque Officio*. The Epiphany is not named among the feasts that have
  this by law (358 a-h). It can come under 358 i, feasts kept with a particular
  concourse of the people, *cuius rei iudex est loci Ordinarius*, or by indult
  (357). Then at most two Masses are of the Epiphany (360-361) and the others
  remain of the Holy Family. The ICRSP Ordo reports such a solemnity for
  France. Whether any U.S. place has one was not established. The studies and the
  homily treat the Holy Family as the Mass of the day and need not mention this;
  the scope appendix may, in a clause.

## Appointed inventory

Element keys are the counterpart's. Loci are printed page and marginal number.
Psalms carry the Missal's Vulgate number first and the Hebrew number in
parentheses. In Ps 83 the inscription is v. 1 in the Vulgate and in the Hebrew, so
the verse numbers cited here are the same in both.

| Order and key | Spanish name; printed Latin heading and citation | Spanish citation | Locus | Status on 2027-01-10 |
|---|---|---|---|---|
| 1 `introit` | Introito; *Antiphona ad Introitum*, *Prov. 23, 24 et 25*; verse *Ps. 83, 2-3* | *cf. Pr 23, 24a. 25*; *Sal 83 (84), 2-3a* | p. 39 left, no. 261 | Required |
| 2 `collect` | Colecta; *Oratio* | none | p. 39 left, no. 262 | Required; the only oration |
| 3 `epistle` | Epístola; *Lectio Epistolae beati Pauli Apostoli ad Colossenses*, *Col. 3, 12-17* | *Col 3, 12-17* | p. 39 left to right, no. 263 | Required |
| 4 `gradual` | Gradual; *Graduale*, *Ps. 26, 4*; verse *Ps. 83, 5* | *Sal 26 (27), 4a*; *Sal 83 (84), 5* | p. 39 right, no. 264 | Required |
| 5 `alleluia` | Aleluya; *Alleluia*, *Isai. 45, 15* | *cf. Is 45, 15* | p. 39 right, no. 265 | Required |
| (conditional) | Tracto; *Tractus*, *Hebr. 10, 5*; *Ps. 39, 7-8*; *Hebr. 10, 7* | *cf. Hb 10, 5. 7*; *Sal 39 (40), 7-8* | p. 39 right, no. 266 | **Not said** (votive Masses after Septuagesima) |
| (conditional) | Aleluya pascual; *Prov. 8, 34*; *Col. 3, 3* | *Pr 8, 34*; *cf. Col 3, 3* | p. 39 right, no. 267 | **Not said** (paschal time) |
| 6 `gospel` | Evangelio; *Sequentia sancti Evangelii secundum Lucam*, *Luc. 2, 42-52* | *Lc 2, 42-52* | p. 40 left, no. 268 | Required |
| 7 `offertory` | Ofertorio; *Ant. ad Offertorium*, *Luc. 2, 22* | *cf. Lc 2, 22* | p. 40 left, no. 269 | Required |
| 8 `secret` | Secreta; *Secreta* | none | p. 40 left to right, no. 270 | Required; said silently (RGMR 480) |
| 9 `communion` | Comunión; *Ant. ad Communionem*, *Luc. 2, 51* | *cf. Lc 2, 51* | p. 40 right, no. 271 | Required |
| 10 `postcommunion` | Poscomunión; *Postcommunio* | none | p. 40 right, no. 272 | Required |

There is no Sequence, prophecy, second oration, *Oratio super populum*, proper
*Communicantes* or *Hanc igitur*, shorter form or alternative reading.

### Latin as read

Accents and ligatures are omitted here; `propers/verified.md` is to carry the exact
transcription. The counterpart's transcription was compared with the page at 300
dpi while reading, and no word differs.

- **Introit.** *Exsultat gaudio pater Iusti, gaudeat Pater tuus et Mater tua, et
  exsultet quae genuit te.* Ps. 83, 2-3 *Quam dilecta tabernacula tua, Domine
  virtutum! concupiscit, et deficit anima mea in atria Domini.* V. *Gloria Patri.*
  The capitals of *Iusti*, *Pater* and *Mater*, beside a small *pater*, are the
  printing's, and the 1922 Mame has them too.
- **Collect.** *Domine Iesu Christe, qui, Mariae et Ioseph subditus, domesticam
  vitam ineffabilibus virtutibus consecrasti: fac nos, utriusque auxilio, Familiae
  sanctae tuae exemplis instrui; et consortium consequi sempiternum: Qui vivis et
  regnas cum Deo Patre in unitate.*
- **Epistle.** From *Fratres: Induite vos sicut electi Dei* to *gratias agentes
  Deo et Patri per ipsum.*
- **Gradual.** *Unam petii a Domino, hanc requiram, ut inhabitem in domo Domini
  omnibus diebus vitae meae.* V. *Beati, qui habitant in domo tua, Domine: in
  saecula saeculorum laudabunt te.*
- **Alleluia.** *Alleluia, alleluia.* V. *Vere tu es Rex absconditus, Deus Israel
  Salvator. Alleluia.*
- **Gospel.** From *Cum factus esset Iesus annorum duodecim* (no *In illo
  tempore*) to *apud Deum et homines.*
- **Offertory.** *Tulerunt Iesum parentes eius in Ierusalem, ut sisterent eum
  Domino.*
- **Secret.** *Placationis hostiam offerimus tibi, Domine, suppliciter deprecantes:
  ut, per intercessionem Deiparae Virginis cum beato Ioseph, familias nostras in
  pace et gratia tua firmiter constituas. Per eundem Dominum nostrum Iesum
  Christum, Filium tuum: Qui tecum vivit et regnat in unitate.*
- **Communion.** *Descendit Iesus cum eis, et venit Nazareth, et erat subditus
  illis.*
- **Postcommunion.** *Quos caelestibus reficis sacramentis, fac, Domine Iesu,
  sanctae Familiae tuae exempla iugiter imitari: ut, in hora mortis nostrae,
  occurrente gloriosa Virgine Matre tua cum beato Ioseph; per te in aeterna
  tabernacula recipi mereamur: Qui vivis et regnas cum Deo Patre in unitate.*

The Collect and the Postcommunion are addressed to Christ. The Secret is addressed
to the Father, as its conclusion shows (RG 115, p. XIX, read).

### Working Spanish descriptions of the orations

These describe what each prayer asks. They are not translations and are not to be
set as prayers. The studies phrase their own.

- **Colecta.** Se dirige a Cristo. Recuerda que él, sometido a María y a José, hizo
  santa la vida del hogar con virtudes que no se pueden expresar. Pide que, con la
  ayuda de los dos, los fieles aprendan de los ejemplos de su santa Familia y
  lleguen a vivir con ella para siempre.
- **Secreta.** La Iglesia ofrece al Padre el sacrificio que aplaca y le suplica, por
  la intercesión de la Virgen Madre de Dios y de san José, que dé a nuestras familias
  estabilidad en su paz y en su gracia.
- **Poscomunión.** Se dirige al Señor Jesús. Pide que quienes han sido alimentados
  con los sacramentos del cielo imiten siempre a su santa Familia, y que en la hora
  de la muerte, cuando salgan a su encuentro la Virgen Madre y san José, él los
  reciba en las moradas eternas.

### Wording against the Clementine Vulgate

Compared in this stage with the tracked Clementine
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`), ignoring accents,
pointing, capitals and i/j. These are observations of wording. No origin is asserted.

- **Introit antiphon.** Pr 23, 24a and the whole of 25. It leaves out 24b, *qui
  sapientem genuit, laetabitur in eo*.
- **Introit verse.** Ps 83:2-3a, stopping before *cor meum et caro mea exsultaverunt
  in Deum vivum*.
- **Epistle.** Adds *Fratres* and omits *ergo* (*Induite vos ergo, sicut electi
  Dei*). The close *per ipsum* is the Vulgate's.
- **Gradual.** Ps 26:4a, stopping before *ut videam voluptatem Domini, et visitem
  templum eius*; the verse is Ps 83:5 whole.
- **Alleluia.** ***Rex** absconditus* where Is 45, 15 has *Deus absconditus*. The
  1922 Mame has *Rex* too.
- **Gospel.** *Cum factus esset Iesus* for *Et cum factus esset*. The other words
  agree.
- **Offertory.** *Tulerunt Iesum parentes eius* for *tulerunt illum*, and without the
  opening clause on the days of purification. The words belong to the Presentation,
  not to the journey of the Gospel.
- **Communion.** *Descendit Iesus cum eis* for *Et descendit cum eis*. It stops
  before *Et mater eius conservabat omnia verba haec in corde suo*, which the
  Gospel has.
- **Conditional chants, for completeness.** The Tract takes Hb 10, 5b, Ps 39:7b-8a
  and Hb 10, 7 from *In capite libri*. The paschal verse takes Pr 8, 34 and the
  second clause of Col 3, 3, with *Vita nostra* for *vita vestra*.

## The rest of this Mass

Fixed or rubrically appointed texts, named and not reproduced: the prayers at the
foot of the altar with Ps 42 (RGMR 425 does not omit it), Kyrie, Gloria, Credo, the
Canon without proper insertions (RGMR 500-501), *Ite, missa est*, blessing and
Último Evangelio (Jn 1, 1-14, Ordinary and not proper; RGMR 507-510, text layer).
A brief homily follows the Gospel, *praesertim in dominicis* (RGMR 474, read). The
Sunday sprinkling, where it is done, is outside this Mass.

**The Epiphany Preface** (no. 1074) is short enough to matter to the study: *Quia,
cum Unigenitus tuus in substantia nostrae mortalitatis apparuit, nova nos
immortalitatis suae luce reparavit.* It is seasonal, not a proper of the feast,
and is not an element key. Vilariño 1923 prints a Spanish version of it on p. 168
(PDF 170, read), with the note that it is said on the Epiphany and through its
octave. The rights record `[historical_prefaces]` clears only four other Prefaces
of his. A quotation of this one would need its own registered passage and
comparison; otherwise the study gives the Latin and a description.

## Spanish names and citation forms

From `src/sources/inventories/liturgical-terms-es-us-v1.toml`,
`[[mass_parts_1962]]`: *Introito, Colecta, Epístola, Gradual, Aleluya, Tracto,
Evangelio, Ofertorio, Secreta, Prefacio, Comunión, Poscomunión, Último Evangelio*.
Most are marked `verified = false` there. Vilariño 1923, printed pp. 168-170
(PDF 170-172, read) and p. 171 (text layer), heads the parts of the Epiphany and of
this Sunday *Introito, Oración, Epístola, Gradual, Secuencia del santo Evangelio,
Ofertorio, Secreta, Prefacio, Comunión, Poscomunión*. He has *Oración* where this
leaf writes *Colecta*. He is a 1923 devotional and not a 1962 missal.

Spanish book names and abbreviations, from `[[books]]`: Proverbios (Pr), Salmos
(Sal), Isaías (Is), San Lucas (Lc), Colosenses (Col), Hebreos (Hb). *Sal*, *Is*,
*Lc* and *Hb* are recorded there as verified; *Pr* and *Col* are not. Style:
chapter, comma, verse; psalms with both numbers and the Vulgate first. The study
writes *Nazaret*, *José* and *Jerusalén*; Torres Amat's *Nazareth*, *Joseph* and
*Jerusalem* stay inside his quotations.

## Rights and study-text routes

### Latin

- **Antecedent for all ten elements:** *Missale Romanum*, Tours, Mame 1922,
  registered scan
  `artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a`,
  public domain; the copy fetched on 31 December 2026 matched SHA-256
  `9873693a2937c6a573ed050351b30c545b7464b87b06390785e504fb0aac7005`. Printed
  pp. 500-502 (PDF 614-616), *Festa Januarii*, *Dom. infra Oct. Epiphaniae*, read
  whole at 220 dpi. Every element and both conditional chants have the 1962 words,
  apart from spelling (*Jesu, Justi, ejus, Jerusalem, jugiter, quotidie, eumdem*),
  pointing and shorter conclusions (*Qui vivis*; *Per eumdem Dominum*).
- The Mame also prints what belongs to the rubrics before 1955 and 1960:
  commemorations of the Sunday (*Vota, quaesumus*; *Oblatum tibi*; *Supplices te
  rogamus*) and of the octave of the Epiphany, and the Epiphany *Communicantes*
  within the octave. None of it is used.
- The 1862 Pustet that serves the Vigil of the Nativity does not carry this feast,
  by the provenance ledger's own `publication_locator`.
- `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` has
  `collated` and `permitted` rows for eight of the ten elements: the three orations
  and the five chants. The Epistle and the Gospel have none; for them the Mame
  pages are the antecedent. The rights basis is
  `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`.

### Spanish for the orations

- **No lawful Spanish text of these three orations was found.** Vilariño 1923 was
  fetched whole (SHA-256 `6b430b6f…` matched) and searched on its text layer and
  its index of Masses (printed pp. 524-526). For this Sunday he prints the older
  Mass, *Dominica I después de la Epifanía*, with the Introit "He visto un varón
  sentado en un alto trono", and no Mass of the Holy Family. **His prayers, his
  Epistle (Rm 12, 1-5) and his chants on pp. 169-171 belong to that other Mass
  and must not be used here.** One web search for the Collect in Spanish from
  before 1931 found nothing usable. The orations therefore appear in Latin with a
  Spanish description, as the 1962 profile directs.
- **No copyrighted Spanish hand missal is used,** and no text for vocal prayer is
  composed or translated.

### A second Spanish witness for the Gospel

Vilariño, p. 170 (PDF 172, read), prints Lc 2, 42-52 in his own Spanish, published
in 1923 and in the public domain in the United States by the basis recorded for that
edition. Where Torres Amat paraphrases he is closer to the Latin: "¿No sabíais que yo
debo ocuparme en las cosas de mi Padre?" (v. 49) and "Y descendió con ellos a Nazaret,
y les estaba sujeto" (v. 51). His italic parentheses are glosses and are not the
sacred text. No passage for this page is registered; research registers one if it
quotes him. He is a comparison, and Torres Amat remains the study text.

### Scripture study text: Torres Amat

`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`, through
the Emendatio CC0 transcription at `src/sources/bibles/torres-amat/`, Vulgate
numbering. It is a public-domain study text and must be labelled so where Scripture
first appears and in the scope appendix. Latin is what the 1962 Mass proclaims.
All the appointed verses exist in it; **no verse is missing**. Its *vosotros* and its
1883 spelling stay.

Every verse appointed on this date was compared with the page scan. The registered
collation tables do not cover any of them, so this is their first reading. No word
differs from the print. The transcription drops the italics that mark the
translator's additions; they are restored in the table. A quotation must not credit
them to the sacred text.

| Passage | Leaf read (Internet Archive index) | Words printed in italic |
|---|---|---|
| Sal 26, 4 | AI158, 22 | *y es* |
| Sal 83, 2-3. 5 | AI158, 50 | v. 3 *ansiando estar* |
| Pr 23, 24-25 | AI158, 91 | none |
| Is 45, 15 | AI158, 203 | *ó invisible*; *nuestro* |
| Lc 2, 22 | AI159, 75 | none |
| Lc 2, 42-51 | AI159, 75 | v. 46 *de haberle perdido*; v. 50 *por entonces* |
| Lc 2, 52 | AI159, 76 | none |
| Col 3, 12-13 | AI159, 276 and 277 | v. 12 the second *revestíos* |
| Col 3, 14-17 | AI159, 277 | v. 15 *paz divina*, *todos*, *á Dios por este y otros beneficios*; v. 16 *ó su doctrina*, *ó edificacion*; v. 17 *y á gloria suya* |

**One difference of pointing touches an appointed verse.** In Lc 2, 22 the print has
"llevaron al niño á Jerusalem, para presentarle al Señor", with a comma after
*Jerusalem* that the transcription omits. Quote the print. In the context read
beside them, the print also has a comma after "tórtolas" (Lc 2, 24) and a semicolon
after "ídolos" where the transcription has a colon (Is 45, 16). Source registration
(iteration 0) recorded the three in the library's table `scan-corrections-3843baf1`.

Where Torres Amat does not carry the Missal's wording (an honest gap, to be stated
and never filled by composing Spanish):

- **Pr 23, 24-25.** Quote v. 24 only to "el padre del justo"; the rest is not sung.
  He writes *justo*, *padre* and *madre* without the Missal's capitals.
- **Sal 83, 2-3.** Stop at "los atrios del Señor".
- **Col 3, 12-17.** "pues" carries the *ergo* that the Missal omits, and there is no
  *Fratres*. In v. 15 he has "triunfe" for *exsultet*, so an argument that joins the
  Epistle's *exsultet* to the Introit's *Exsultat … exsultet* cannot rest on his
  Spanish. In v. 17 *nuestro* before "Señor Jesu-Christo" is in roman type, though
  the Latin has no *nostri*.
- **Sal 26, 4.** Stop at "todos los dias de mi vida".
- **Is 45, 15.** He has "un Dios escondido", as the Vulgate does. The Missal's *Rex*
  has no Spanish witness here. His verse may be quoted at its own locus, never as
  the Aleluya's text.
- **Lc 2, 42-52.** V. 42 has "el niño" and not the name *Iesus*. In v. 47 *prudentia*
  is "sabiduría". In v. 48 he supplies "sus padres" in roman type as the subject of
  *videntes*. In v. 49 he interprets *in his, quae Patris mei sunt*: "emplearme en las
  cosas que miran al servicio de mi Padre". An argument on what those words can mean
  needs the Latin and the Greek.
- **Lc 2, 22 and 51 as chants.** His verses have neither *Iesum* nor *parentes eius*
  at the Offertory, nor *Iesus* at the Communion. In v. 51 he has "se fué con ellos"
  for *descendit*, so nothing about the descent can rest on his Spanish.

Four of his notes, read on the same leaves, are leads for research and are his own
comments, not Scripture:

- on Is 45, 15: "Verdaderamente Jesu-Christo era Dios escondido en la forma de hombre
  ó *de siervo*" (AI158, 203, note 1);
- on Lc 2, 46: the phrase can be rendered *al tercer dia* (AI159, 75, note 6);
- on Lc 2, 52: the Greek word for *aetate* also means stature; and "al paso que crecia
  en edad, manifestaba mas su sabiduría y gracia" (AI159, 76, notes 1-2), one of the
  answers on which the authors differ;
- on Col 3, 14-15: charity unites us "á unos con otros, y á todos con Dios"; and
  Martini follows a Greek text that reads "paz de Dios" (AI159, 277, notes 1-2).

The verses of the two conditional chants were read in the transcription only.

**Hashes of the leaves read.** AI158 leaves 22 (`da42a3b8…`) and 50 (`230360a7…`) and
AI159 leaf 76 (`dfda0691…`) match registered artifacts. AI159 leaf 75 (`624e2474…`)
matches the hash in the table `scan-collation-a4eb54a7`. The other four are new
encodings of registered leaves: AI158 91
`0182c876073697bd3762d08722ad49d11f8ed45d1da9908e9490f086d03b6463`, AI158 203
`2846bc6b3a11e3d76c248b397019b936d36d43f1f5624d46816cacb10b53f036`, AI159 276
`dff364ce4a37e851db70da4e984f3d78e950e11af942f80495129a99c3a8b77a`, AI159 277
`745523cbc24a34117fadefac9a2f42af4326c78b4f7f44aeda6d5dfeecb32442`. The service
first returned leaf AI158 50 as a blurred image of 1,096,310 bytes; a second request
gave the sharp one.

### Published Spanish for the Fathers

Spanish editions located in the library for the authors of the claim skeleton, by
directory and edition language only. None was opened. Rights differ by edition and are
recorded with each one. An author missing from the table is not thereby shown to lack
a Spanish edition.

| Author | Spanish editions under `src/sources/works/` that bear on these texts |
|---|---|
| Ambrose | `ambrose/expositio-evangelii-secundum-lucam` (`1966-bac-257`, `2023-ciudad-nueva-bpa-124`) |
| Bede | `bede/in-lucae-evangelium-expositio/2026-12-16-el-testigo-fiel-es` |
| Bernard | `homiliae-super-missus-est`, `sermones-de-tempore` (`2026-sabbatismus-es`) |
| Augustine | `enarrationes-in-psalmos` (three states), `sermo-51`, `de-consensu-evangelistarum`, `de-sancta-virginitate` (BAC via augustinus.it) |
| John Chrysostom | `homilies-on-colossians/2023-merino-ciudad-nueva`; `homilies-on-john` (four) |
| Cyril of Alexandria | `commentary-on-luke/2026-rincon-esperanza-es` |
| Leo the Great | `sermones` (`1969-bac-291`, `2026-sabbatismus-spanish`) |
| Jerome | `commentarii-in-isaiam/2026-sabbatismus-spanish` |
| Thomas Aquinas | `super-colossenses` (two), `summa-theologiae`, `catena-aurea-in-lucam` (leads only) |
| Hilary | `tractatus-super-psalmos/2026-sabbatismus-spanish` |
| Athanasius | two letters; no Spanish of the works against the Arians was seen |
| Gregory the Great | `homiliae-in-evangelia` (two) |
| Cassiodorus | `expositio-psalmorum/2026-12-16-vetera-et-nova-es` |

None was seen by this search for Alphonsus Liguori, Schuster, Gregory of Nazianzus,
Bellarmine, Rupert or Lapide on these books. Luis de León, *De los nombres de Cristo*
(`1914-onis-clasicos-castellanos`), is a Spanish original in the library and not a
translation.

## Work handed to research

- Write `propers/retrieved.txt` and `propers/verified.md` from PDF 120-121 and the
  Mame at collation resolution, accents and pointing included.
- Read in full context: Pr 23, 15-26; Ps 26 and 83; Is 45, 14-17 within the chapter;
  Col 3, 1 – 4, 1, with the household precepts that follow the Epistle at once
  (3, 18 – 4, 1) and are not read; Lc 2, 21-52, with 2, 19 beside 2, 51.
- Check the Hebrew and Greek where an argument turns on them: *Deus/Rex absconditus*;
  ἐν τοῖς τοῦ πατρός μου (Lc 2, 49); ἡλικία (2, 52); the verb behind *exsultet* and the
  reading Χριστοῦ or Θεοῦ (Col 3, 15).
- Carry out the passage-by-passage reception sweep and the liturgical commentators,
  re-verifying each locus of the counterpart's `research/scope.md` and
  `interpretations.md` at its source, with a published Spanish translation sought first
  and every quotation entered in `research/renderings.toml`. A commentator on this
  Sunday from before the feast was extended expounds *In excelso throno*: he shares the
  Gospel and not the other elements.
- If the study says when the feast was granted or extended, read the acts themselves.
  The counterpart's scope record names four: Leo XIII, *Neminem fugit*, 14 June 1892;
  and the Congregation of Rites, 14 June 1893, 28 April 1914 and 26 October 1921. They
  were not opened here.
- Generate the chronology with `tools/tpt proper-chronology`. The distinct appointed
  passages, in canonical order, are Sal 26, 4; Sal 83, 2-3; Sal 83, 5; Pr 23, 24-25;
  Is 45, 15; Lc 2, 22; Lc 2, 42-52 (with the Communion at 2, 51); Col 3, 12-17.
  `proper-chronology loci`, run here on this leaf, resolves exactly these verses, marks
  the Introit, Epistle and Gradual `composition-only` and the Alleluia, Gospel,
  Offertory and Communion `dated`. No biblical date is asserted in this record.
- Register the scan readings above, or bind the leaves, if the studies quote those
  verses, with the comma of Lc 2, 22.
- Declare in `research/review-dependencies.toml` the rights, provenance, terminology
  and calendar owners adopted here. No liturgical owner is imported, so there is no
  shared-formulary Makefile dependency.

## Observations on shared records, not repaired here

- In the ledger's three oration rows for `holy-family`, `publication_evidence` says
  that the public-domain witness is "the tracked 1862 Pustet text artifact" and
  `source_date` names the Pustet, while `publication_locator` says that the Pustet does
  not carry the text and cites the 1922 Mame. The Mame is the true basis.
- `propers.yaml` says, in the note on `mass-of-the-first-sunday-after-epiphany`, that
  "registry 44 is the Holy Family's". Its own entry and the profile give `11`.
- The Torres Amat transcription lacks the comma of Lc 2, 22 (above).
- `[[mass_parts_1962]]` could cite Vilariño 1923, pp. 168-171, for most of the names it
  records without a Spanish witness.
