# Celebration context and complete appointed inventory: Octava de la Natividad del Señor (1962, es-US)

Written 31 December 2026 for the `proper-study` v26 production of the Claude
1962 Spanish leaf, run `f3b01cd6d389e679`, seeded at commit
`95a9f5f1a50c17fe10d058924560084694066173`, by Claude (model Claude Opus 5.6,
`claude-opus-5-6`, a Claude Code harness subagent). `ARGS.date` is 2027-01-01,
`ARGS.language` is `es-US`, and `ARGS.audience` is "asamblea parroquial hispana
de adultos en los Estados Unidos". `ARGS.research_handoff` is
`workflows/handoffs/spanish-christmas-2026-12-30/t08.md`. The handoff, the
English counterpart's `research/context.md` and its `propers/verified.md` were
read as leads, and what this record states was checked again unless it is marked
otherwise.

This record settles what is studied. The leaf held only its reserved `main.tex`
before this stage.

The research stage corrected it twice, on 31 December 2026: in iteration 0, on
three points of Scripture and of Bede; in iteration 1, on its authorities. The
second time the acts of 1960, the rubric pages and Vilariño were bound, and one of
two Ordos was withdrawn (research/scope.md 11.1).

How a locus was checked is said in these words: "read" means read on a page
image in this stage; "text layer" means read on the facsimile's embedded text
only; "located" means found in a tracked record and not opened at its page.

Not opened: any GPT or Gemini leaf of this Mass, any production or review
record of it, and the prose sections, evaluations and production record of the
English counterpart. No postconciliar record supplies anything here.

## Publication mode and authorization

- `guidance/liturgy/propers-production-plan.md` carries the line "Authorized
  2026-12-16: provider `claude`, identity
  `liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity`".
  Its prose says that the 1962 calendar "keeps no separate feast of Mary, the
  Mother of God, on 1 January, so its 1 January study is the Octave of the
  Nativity", that the 1962 Spanish editions "keep the Latin appointments", and,
  since 23 December, that publication on `main` is allowed once the run is
  accepted.
- The plan says that no reference-only target is currently authorized, and no
  `- Withdrawn` line names this identity. The ordinary schema-2 mode applies,
  with `propers/retrieved.txt` as a focused pull and `propers/verified.md` as a
  facsimile-collated transcription. A public-domain Latin antecedent was read
  for all twelve elements (below), so the sources support
  `appointed_text_completeness = "complete"`; research confirms this.
- Counterpart (en-US): `claude/liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity`.
  Its section architecture, given in the handoff, is kept: the same component
  keys and kinds, element keys and interpretations (`eighth-day-cleansing`,
  `name-and-counsel`, `two-appearings`). Its prose is not read.

## Identity, title and governing books

- Canonical identity: `liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity`,
  catalog ID `08`, calendar family `roman-1962`; mass key
  `octava-nativitatis-domini` in the finding aid
  `src/sources/calendars/roman-1962/propers.yaml` (`registry: '08'`, `01-01`,
  rank I).
- Latin title, read: *Die 1 ianuarii* / *In octava Nativitatis Domini* /
  *I classis* / *Statio ad S. Mariam trans Tiberim*. The *Calendarium* has
  *Octava Nativitatis Domini, I classis*.
- Spanish title: **Octava de la Natividad del Señor**, which renders the Missal's
  heading. The owning catalog `es/library/traditional-latin-mass.md` (row 08) has
  the short form "Octava de la Natividad (1 de enero)", which leaves out *Domini*.
  The tracked calendar text
  `src/sources/calendar-ics/es-US/subjects/01-january.yaml` has "Día de la octava
  de la Natividad del Señor" for the same day; research/review-dependencies.toml
  declares it. The title rests on the Missal's heading and on this text, and not
  on the catalog, which is named for its difference only. No Spanish 1962 hand
  missal is held, so none is cited for the title.
- **The day is not called the Circumcision in 1962, and it is not the feast of
  Mary, Mother of God.** *Variationes in Breviario et Missali Romano* (1960), AAS
  52, p. 707, n. 12 a: "Mutatur denominatio: a) festi Circumcisionis Domini, in «
  Octava Nativitatis Domini » (1 ianuarii)"; p. 706, n. 6 a, makes the *Dies
  octavus Nativitatis Domini* a day of the I class; the new calendar, p. 686,
  prints *Octava Nativitatis Domini, I cl.* These were read in the tracked checked
  text of the library's two verified passages of that volume,
  `…volume-52-1960.christmas-handbook-1962-hist-variationes-calendario-christmas`
  (pp. 706-707) and `…-hist-calendarium-christmas-entries` (p. 686), both bound in
  research/source-bindings.toml. The books of 1862 and 1922 head the same Mass *In
  Circumcisione Domini et Octava Nativitatis* (read), and Vilariño in 1923
  "Circuncisión de Nuestro Señor Jesucristo" (read). The older name is history and
  may be told as history. The Gospel still tells of the circumcision, and the
  Collect and the Postcommunion still name Mary; the title names neither.
- Other Spanish names: I clase; color blanco; tiempo de Navidad (*tempus
  Nativitatis*); *Estación en Santa María in Trastevere*. The station's
  Spanish form has no tracked witness; the Latin may be given beside it.
- Governing edition: *Missale Romanum*, editio typica, Vatican 1962
  (`edition.catholic-church.missale-romanum.vatican-typica-1962`), on the page
  images of
  `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
  The copy used matched the registered SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`. Read: PDF
  114-115 (the formulary), 47 (*Calendarium*, January), 365 (the Preface), 385
  (the *Communicantes*), 98, 101-103, 109-110, 116 and 852-853 (Masses that share
  its texts), and 13, 15, 26 and 29-32 (rubrics). Read by the research stage: PDF
  17 (RG 119). The binding of the Missal names all these pages, and the pages read
  in the text layer only.
- Page numbering: in the Proper of Time the PDF page runs 81 ahead of the
  printed page. PDF 114 prints no folio; it is p. 33 by sequence. PDF 115 is
  p. 34. In the *Rubricae generales* the printed number runs two ahead of the PDF
  page (PDF 15 is p. XVII).
- Formulary boundary: marginal nos. 226-235, pp. 33-34. The Mass opens p. 33 and
  ends in the right column of p. 34, where two rubrics follow it (below) and
  *Ss.mi Nominis Iesu* begins at no. 236. The running head of p. 34 already
  reads *Sanctissimi Nominis Iesu*; the texts to no. 235 belong to this Mass.
- `src/sources/inventories/missal-expected-targets-v1.toml` carries the same form
  as `roman-1962.temporal.nativity-octave-day`.
- Territory: the universal 1962 calendar. No diocese, titular, patron or
  religious calendar was supplied, so none is computed.
- Language: Latin is the liturgical text. No Spanish text in this study is
  proclaimed or approved for the 1962 Mass.
- Cycle: the 1962 Missal has no Lectionary cycle. The requested formulary and
  the one appointed on the date are the same.

## Occurrence on Friday 1 January 2027

- **Calendar.** *Calendarium* (PDF 47, read): 1 January, letter *A*, *Octava
  Nativitatis Domini, I classis*, and nothing else on the date. The dominical
  letter of 2027 is *C*, so 3 January is the first Sunday and 1 January a Friday.
- **Computation (finding aid only).** `tools/tpt calendar-days day --calendar
  roman-1962 --date 2027-01-01 --json` returns `appointed:
  octava-nativitatis-domini`, rank I, season `christmastide`, no commemoration,
  nothing unresolved. `tools/tpt calendar-rubrics day` for the same calendar and
  date returns `settled: true`, this Mass on row 5 of RG 91 (locus "RG 30 a; RG
  67; RG 91 row 5"), one oration, no losers, no conditions and no choice.
  `tools/check-proper-identity` for this document and calendar passes: "Identity
  08 is registered in the roman-1962 calendar". All three ended with exit 0.
- **Rank and precedence.** RG 67 (PDF 13, read): the octave of the Nativity is
  of the II class, but its eighth day is of the I class. RG 91 (p. XVII, PDF 15,
  read), row 5: *Vigilia et dies octavus Nativitatis Domini*.
- **Season.** RG 72 a (PDF 13, read): the *tempus Nativitatis* runs from First
  Vespers of the Nativity to None of 5 January.
- **Colour.** White (RG 119 a, p. XIX, PDF 17, read: *a festo Nativitatis Domini
  usque ad expletum tempus Epiphaniæ*; the Ordo below agrees).
- **Dated official witness**, read live on 31 December 2026:
  - ICRSP France, <https://icrspfrance.fr/ordo.php?d=2027-01-01>: *Octave de la
    Nativité de N.-S. Jésus-Christ*, I classe, Temps de la Nativité, blanc; Gloria
    and Credo said, *Or. pro Papa* not said; *Messe propre (Puer natus est):
    Gloria. Credo. Préf. & Comm. Nativ.*; *Messes des Défunts & Funérailles
    interdites*. Registered in its state of 16 December as passage
    `passage.icrsp-france.ordo.2026-12-16-web.2027-01-01`.
  It is not a Spanish or U.S. Ordo. No Spanish-language dated 1962 Ordo is
  registered, and none was sought. The Spanish leaf cites this one by its
  French name if it cites it at all. The entry of FSSP France for this day is not
  registered and is not a witness here.

The rubrics, the computation and the Ordo agree: one formulary, one Collect,
one Secret, one Postcommunion.

### Branches printed on these pages, and what depends on the day

| Printed rubric | Consequence on 1 January 2027 |
|---|---|
| After no. 231: *Credo.* (RGMR 475 b, d) | **Se dice el Credo.** |
| After no. 233: *Praefatio et Communicantes de Nativitate.* | **Prefacio y *Communicantes* propios de la Natividad.** Both required. |
| No. 1093: *(noctem sacratissimam) diem sacratissimum … quo (qua)*; the rubric at the foot of PDF 365 gives *noctem … qua* to the first Mass of Christmas and *diem … quo* to every later Mass "usque ad octavam Nativitatis Domini inclusive" | **La forma del día**: *et diem sacratissimum celebrantes, quo*. The night form is not said. |
| After no. 235: a Sunday falling on 2-5 January yields to the Holy Name | Concerns Sunday 3 January 2027, not this day. |
| After no. 235: on the ferias of 2-5 January the Mass is said as on 1 January, with Gloria and the Preface of the Nativity, *sine Credo et Communicantes proprio* | A later use of this Mass, not an option on this day. |

### Additions the rubrics leave to local facts

- No *oratio imperata* (RGMR 457 d) and no votive oration of the priest's choice
  (RGMR 461) may be added. RGMR 434 a leaves room for one privileged
  commemoration and for an oration joined *sub unica conclusione* in named
  ritual, impeded-votive or anniversary cases (RGMR 444-453; read on PDF 29-30).
  No such fact was supplied and none is computed. Say that the Mass has one
  Collect, not that no prayer could ever be added.
- 1 January 2027 is a First Friday. The votive Mass of the Sacred Heart for that
  day (RGMR 384-386, PDF 26, read) is not allowed on a day of the I class, and it
  is not commemorated.
- Votive Masses do not displace the day (RGMR 328, 341, text layer). Funeral and
  other Requiem Masses are excluded (RGMR 406 a, 416, 423, text layer), as the
  ICRSP Ordo also says.

## Appointed inventory

Element keys are the counterpart's. Loci are printed page and marginal number.
Psalms carry the Missal's Vulgate number first and the Hebrew number in
parentheses. For these verses the verse numbers are the same in both. *Cf.*
marks a chant whose words are not the Vulgate's.

| Order and key | Spanish name; printed Latin heading and citation | Spanish citation | Locus | Status on 2027-01-01 |
|---|---|---|---|---|
| 1 `introit` | Introito; *Ant. ad Introitum*, *Isai. 9, 6*; verse *Ps. 97, 1* | *cf. Is 9, 6*; *Sal 97 (98), 1* | p. 33 left, no. 226 | Required |
| 2 `collect` | Colecta; *Oratio* | none | p. 33 left, no. 227 | Required; the only oration |
| 3 `epistle` | Epístola; *Lectio Epistolae beati Pauli Apostoli ad Titum*, *Tit. 2, 11-15* | *Tit 2, 11-15* | p. 33 right, no. 228 | Required |
| 4 `gradual` | Gradual; *Graduale*, *Ps. 97, 3-4 et 2* | *Sal 97 (98), 3-4 y 2* | pp. 33 right-34 left, no. 229 | Required |
| 5 `alleluia` | Aleluya; *Hebr. 1, 1-2* | *cf. Hb 1, 1-2* | p. 34 left, no. 230 | Required |
| 6 `gospel` | Evangelio; *Sequentia sancti Evangelii secundum Lucam*, *Luc. 2, 21* | *Lc 2, 21* | p. 34 left, no. 231 | Required; Credo follows |
| 7 `offertory` | Ofertorio; *Ant. ad Offertorium*, *Ps. 88, 12 et 15* | *Sal 88 (89), 12 y 15* | p. 34, no. 232 | Required |
| 8 `secret` | Secreta; *Secreta* | none | p. 34, no. 233 | Required; said silently (RGMR 480, read) |
| 9 `preface` | Prefacio de la Natividad; *Praefatio de Nativitate Domini* | none | PDF 365, no. 1073 | Required by the rubric after no. 233 |
| 10 `communicantes` | *Communicantes* propio; *In Nativitate Domini et per octavam* | none | p. 304 (PDF 385), no. 1093 | Required; day form |
| 11 `communion` | Comunión; *Ant. ad Communionem*, *Ps. 97, 3* | *Sal 97 (98), 3* | p. 34, no. 234 | Required |
| 12 `postcommunion` | Poscomunión; *Postcommunio* | none | p. 34, no. 235 | Required |

There is no Tract, Sequence, prophecy, proper *Hanc igitur*, second oration,
*Oratio super populum*, shorter form or alternative reading. The Gospel is one
verse.

### Latin as read

Accents and ligatures are omitted here; `propers/verified.md` is to carry the
exact transcription.

- **Introit.** *Puer natus est nobis, et filius datus est nobis: cuius imperium
  super humerum eius: et vocabitur nomen eius, magni consilii Angelus.* Ps. 97, 1
  *Cantate Domino canticum novum: quia mirabilia fecit.* V. *Gloria Patri.*
- **Collect.** *Deus, qui salutis aeternae, beatae Mariae virginitate fecunda,
  humano generi praemia praestitisti: tribue, quaesumus; ut ipsam pro nobis
  intercedere sentiamus, per quam meruimus auctorem vitae suscipere, Dominum
  nostrum Iesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate.*
- **Epistle.** From *Carissime: Apparuit gratia Dei Salvatoris nostri omnibus
  hominibus erudiens nos* to *Haec loquere, et exhortare: in Christo Iesu Domino
  nostro.*
- **Gradual.** *Viderunt omnes fines terrae salutare Dei nostri: iubilate Deo,
  omnis terra.* V. *Notum fecit Dominus salutare suum: ante conspectum gentium
  revelavit iustitiam suam.*
- **Alleluia.** *Alleluia, alleluia.* V. *Multifarie olim Deus loquens patribus
  in prophetis, novissime diebus istis locutus est nobis in Filio. Alleluia.*
- **Gospel.** *In illo tempore: Postquam consummati sunt dies octo, ut
  circumcideretur puer: vocatum est nomen eius Iesus, quod vocatum est ab Angelo
  priusquam in utero conciperetur.*
- **Offertory.** *Tui sunt caeli, et tua est terra: orbem terrarum, et
  plenitudinem eius tu fundasti: iustitia et iudicium praeparatio sedis tuae.*
- **Secret.** *Muneribus nostris, quaesumus, Domine, precibusque susceptis: et
  caelestibus nos munda mysteriis, et clementer exaudi. Per Dominum nostrum Iesum
  Christum.*
- **Preface**, proper part. *Quia per incarnati Verbi mysterium nova mentis
  nostrae oculis lux tuae claritatis infulsit: ut, dum visibiliter Deum
  cognoscimus, per hunc in invisibilium amorem rapiamur.*
- **Communicantes**, day form. *Communicantes, et diem sacratissimum celebrantes,
  quo beatae Mariae intemerata virginitas huic mundo edidit Salvatorem: sed et
  memoriam venerantes, in primis eiusdem gloriosae semper Virginis Mariae,
  Genetricis eiusdem Dei et Domini nostri Iesu Christi*, and then as in the Canon.
- **Communion.** *Viderunt omnes fines terrae salutare Dei nostri.*
- **Postcommunion.** *Haec nos communio, Domine, purget a crimine: et,
  intercedente beata Virgine Dei Genetrice Maria, caelestis remedii faciat esse
  consortes. Per eundem Dominum nostrum Iesum Christum, Filium tuum: Qui tecum
  vivit et regnat in unitate.*

### What this Mass shares with others in the 1962 book

A study should not call a shared text proper to 1 January.

| Element | Also in | Checked |
|---|---|---|
| Introit, Gradual, Offertory, Communion | the third Mass of Christmas (pp. 20-22, nos. 131, 134, 137, 139) and the Mass *Puer natus est* of the days within the octave (pp. 28-29, nos. 196, 199, 202, 204) | read |
| Epistle | the first Mass of Christmas (from p. 17, no. 110, *Tit. 2, 11-15*) | opening read; the end on the text layer |
| Collect, Postcommunion | the Saturday Mass of Our Lady *A Nativitate Domini usque ad Purificationem* (pp. [44]-[45], nos. 4500, 4509) | read |
| Secret | Septuagesima and several commemorations of martyrs (PDF 132, 586, 611, 682, 702, 732, 751, 797, 798, 815, 824) | text layer |
| Gospel | the Holy Name of Jesus, 3 January in 2027 (pp. 34-35, from no. 236) | read |
| Preface | the Masses of the Nativity and its octave, and others its rubric names | read |
| Communicantes | the Nativity and every day of its octave | read |

- The Alleluia verse, Hb 1, 1-2, is not in the other Masses named here. The third
  Mass of Christmas reads Heb 1, 1-12 as its *Epistle*, which begins
  *Multifariam, multisque modis*, and has the Alleluia *Dies sanctificatus*
  (p. 21, read). A search of the facsimile's whole text layer found
  *Multifarie olim* only at no. 230.
- The Mass *Puer natus est* of the days within the octave has other orations,
  another Epistle (Tit 3, 4-7), another Alleluia and another Gospel (Lk 2, 15-20).
  The title "Misa *Puer natus est*" therefore needs its date.

### Working Spanish descriptions of the orations

These describe what each prayer asks. They are not translations and are not to
be set as prayers. The studies phrase their own.

- **Colecta.** La Iglesia recuerda que Dios dio al género humano los bienes de la
  salvación eterna por la virginidad fecunda de María. Pide que los fieles sientan
  que intercede por ellos la misma mujer por quien recibieron al autor de la vida.
- **Secreta.** Pide a Dios que acepte las ofrendas y las súplicas de su pueblo, que
  lo purifique con los misterios celestiales y que lo escuche con clemencia.
- **Poscomunión.** Pide que la comunión recibida limpie de culpa y que, por la
  intercesión de la Virgen Madre de Dios, haga a los fieles partícipes del remedio
  del cielo.

### Wording against the Clementine Vulgate

Compared by script in this stage with the tracked Clementine
(`src/sources/bibles/clementine-vulgate`), ignoring accents, pointing, capitals
and i/j. These are observations of wording. No origin is asserted.

- **Introit antiphon** against Is 9, 6: *Puer* for *Parvulus enim*; *cuius
  imperium* for *et factus est principatus*; *magni consilii Angelus* for
  *Admirabilis, Consiliarius, Deus, Fortis, Pater futuri saeculi, Princeps pacis*.
  The chant's title answers to the Greek Μεγάλης βουλῆς ἄγγελος. That is the
  counterpart's lead (Swete, Is 9:6) and was not opened here. It also reports that
  other Greek copies add the names after this title, so "the Greek" needs that
  limit.
- **Introit verse.** Ps 97:1 without its title *Psalmus ipsi David* and without its
  second half.
- **Epistle.** Adds *Carissime*, omits *enim*, stops in v. 15 at *exhortare* (the
  Vulgate goes on *et argue cum omni imperio. Nemo te contemnat*) and closes *in
  Christo Iesu Domino nostro*.
- **Gradual.** *fines* for *termini*; *ante conspectum* for *in conspectu*. It
  sings vv. 3b and 4a first, then v. 2.
- **Alleluia.** *Multifarie* for *Multifariam, multisque modis*; stops at *in
  Filio*.
- **Gospel.** *In illo tempore: Postquam* for *Et postquam*.
- **Offertory.** *orbem terrarum* for *orbem terrae*. It omits vv. 13-14 and the
  second half of v. 15, *misericordia et veritas praecedent faciem tuam*.
- **Communion.** *fines* for *termini*.

Verse numbers: the Vulgate's Is 9, 6 is 9, 5 in the Hebrew numbering that many
Spanish Bibles follow. Cite the Missal's number and say so once if a modern Bible
is named.

## The rest of this Mass

Fixed or rubrically appointed texts, named and not reproduced: the prayers at
the foot of the altar with Ps 42 (RGMR 425), Kyrie, **Gloria** (RGMR 431 a),
homily as opportunity allows (RGMR 474), **Credo**, the Canon with the common
*Hanc igitur* (p. 305, text layer: the proper form is headed for the Easter Vigil
and Pentecost weeks only), *Ite, missa est* (RGMR 507), blessing and Último
Evangelio, Jn 1, 1-14 (RGMR 509). The last Gospel belongs to the Ordinary and is
not proper. The exception for the third Mass of Christmas does not reach this day.
RGMR 425, 431 and 474-501 were read; 507-510 are text layer.

## Spanish names and citation forms

From `src/sources/inventories/liturgical-terms-es-us-v1.toml`,
`[[mass_parts_1962]]`: *Introito, Colecta, Epístola, Gradual, Aleluya,
Evangelio, Ofertorio, Secreta, Prefacio, Comunión, Poscomunión, Último
Evangelio, Estación*. The table marks most of these `verified = false`. Vilariño
1923, printed pp. 163-164 (PDF 165-166, read), heads this same Mass with
*Introito, Oración, Epístola, Gradual, Aleluya, Secuencia del santo Evangelio,
Ofertorio, Secreta, Comunión, Poscomunión*. He has *Oración* where this leaf
writes *Colecta*.

Spanish book names: Isaías (Is), Salmos (Sal), San Lucas (Lc), Tito (Tit),
Hebreos (Hb). *Is*, *Sal*, *Lc* and *Hb* are recorded there as verified. *Tit*
and *Tt* are both accepted there and neither was read. **Use *Tit***: the Spanish
Catechism prints "cf Tit 2,13" in its article on the Eucharist (n. 1404,
vatican.va, read on 31 December 2026). Style: chapter, comma, verse; psalms with
both numbers and the Vulgate first.

## Rights and study-text routes

### Latin

- **Mame, Tours 1922**, printed pp. 40-41 (PDF 154-155) and p. 329 (PDF 443),
  read. The copy matched its registered SHA-256 (`9873693a…7005`). It has all
  twelve elements in the 1962 words, apart from spelling (*cujus, Jesum, foecunda,
  Genitrice, eumdem*), pointing and shortened conclusions. Its Collect has the
  misprint *praetitisti* for *praestitisti*. Its *Communicantes* prints both the
  night and the day form.
- **Pustet, Ratisbon 1862**, printed pp. 30-31 (PDF 116-117), read. The copy
  matched its registered SHA-256 (`363d6fc3…7474`). It has the ten texts of the
  formulary in the same words and prints *praestitisti*. It cites chapters only
  and spells *Charissime, expectantes, coeli*. It is the control for the misprint.
- Neither book's title or closing rubrics are used for 1962.
- `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` has
  `permitted` rows for eight elements of this Mass: Collect, Secret,
  Postcommunion, Introit, Gradual, Alleluia, Offertory and Communion. The last
  five are newer than the counterpart's context record. The Epistle and the
  Gospel have no row; for them the 1922 and 1862 pages read here are the
  antecedent. The rights basis is
  `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`.

### Spanish for the orations and chants: Vilariño 1923

The scan, the three orations and the Preface are bound in
research/source-bindings.toml, for the title of the day and for what is told here.

**A lawful historical Spanish text of this whole Mass exists.** R. Vilariño,
*Devocionario completo*, 5th ed., Bilbao 1923
(`edition.remigio-vilarino.devocionario-completo.1923-bilbao-quinta`), prints it
at pp. 163-164 (PDF 165-166, read; the copy matched its registered SHA-256
`6b430b6f…a2ff`) under the older title "Circuncisión de Nuestro Señor
Jesucristo". The 1923 wording is in the public domain in the United States. The
scan itself is not to be redistributed.

- **Registered and admitted:** the three orations, as
  `…publish-octava-nativitatis-domini--main--{collect,secret,postcommunion}--all--1`
  (rights entry `[historical_sunday_prayers]` in
  `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`), and his
  Preface of the Nativity, pp. 155-156, as `…preface-nativity-i`
  (`[historical_prefaces]`).
- **Not registered:** his chants and readings of this Mass. The rights entries
  cover orations and prefaces only. Research decides whether the studies need
  them, and source registration must come first. No Spanish of his was sought for
  the *Communicantes*.
- **Use.** He may be quoted only as a credited historical witness of 1923, beside
  the study's own description of each oration. He is not a 1962 missal, his
  Spanish is not the approved text of the Mass, and it is never set as a prayer
  for the assembly to say.
- **What his chants would supply.** His Introit has "tendrá por nombre el Angel del
  gran consejo", and his Alleluia "Habiendo Dios en los pasados tiempos hablado
  muchas veces a nuestros padres por los profetas, a lo último de estos días nos
  ha hablado a nosotros por el Hijo". Torres Amat has neither form.
- **Where he departs from the Latin.** In the Gradual "aclamad al Señor de toda la
  tierra" does not render *iubilate Deo, omnis terra*, and *salutare* is "Salvador".
  His Epistle opens "Hermanos" for *Carissime* and follows the Vulgate's whole v. 15
  instead of the Missal's close.

No copyrighted Spanish hand missal is used, and no text for vocal prayer is
composed or translated.

### Scripture study text: Torres Amat

`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`,
through the Emendatio CC0 transcription at `src/sources/bibles/torres-amat/`,
Vulgate numbering. It is a public-domain study text and must be labelled so
where Scripture first appears and in the scope appendix. Latin is what the 1962
Mass proclaims. **No appointed verse is missing.** Its *vosotros* and its 1883
spelling stay.

The library's collation tables had only Is 9:6 of these verses, so each was compared
here with the page scan (the tables that hold them now are named in
research/scope.md 3). No word differs from the print. The transcription drops
the italics that mark the translator's additions; they are restored in the table,
and a quotation must not credit them to the sacred text.

| Passage | Leaf read (Internet Archive index) | Words printed in italic |
|---|---|---|
| Is 9, 6 | AI158, 176 | *ó la divisa del rey* |
| Sal 88, 12 y 15 | AI158, 51 | none. The image served on 31 December 2026 was blurred; the research stage settled the italics the same day on the original scan (research/scope.md 3 and 12) |
| Sal 97, 1 | AI158, 54 | none |
| Sal 97, 2-4 | AI158, 55 | v. 3 *de sus promesas*; v. 4 *pues* |
| Lc 2, 21 | AI159, 75 | none |
| Tit 2, 11-15 | AI159, 305 | v. 15 *Pórtate de manera que* |
| Hb 1, 1-2 | AI159, 309 | v. 2 *Jesu-Christo*; *y cuanto ha existido en ellos* |

Where Torres Amat does not carry the Missal's wording (an honest gap, to be
stated and never filled by composing Spanish):

- **Is 9, 6.** "un PARVULITO", "el principado" and the list of names, "el
  Admirable, el Consejero, Dios, el Fuerte, el Padre del siglo venidero, el
  Príncipe de paz". He has no *magni consilii Angelus*. An argument on that title
  cannot rest on his Spanish.
- **Sal 97, 2-3.** *Salutare* is "su Salvador" in v. 2 and "la salvacion que
  nuestro Dios nos ha enviado" in v. 3. The Latin word is the same in both.
- **Sal 97, 4.** Quote only "Cantad *pues* festivos himnos á Dios todas las
  regiones de la tierra"; the rest is not sung. Sal 97, 1 is quoted from "Cantad
  al Señor" to "maravillas".
- **Sal 88, 15.** Stop at "tu trono".
- **Tit 2, 11.** "ha iluminado á todos los hombres" for *apparuit … omnibus
  hominibus*. His Spanish does not say that grace *appeared*. This touches the
  interpretation `two-appearings`, which must argue from the Latin or the Greek.
- **Tit 2, 15.** Quote to "y exhorta"; what follows is not in the Missal, and the
  Missal's *Carissime* and *in Christo Iesu Domino nostro* are not in his text.
- **Hb 1, 1-2.** "en diferentes ocasiones, y de muchas maneras" renders the
  Vulgate's *multifariam multisque modis*; the chant has only *multifarie*. Stop at
  "por medio de su Hijo".
- **Lc 2, 21.** "antes que fuese concebido" leaves out *in utero*.

### Published Spanish for the Fathers

Located by file name under `src/sources/works/` and to be checked by research
before any own rendering. None was opened here, and this table is a list of
leads: it says nothing of what the editions contain. Those that research used are
bound; research/scope.md 5 settles the rest. Rights differ by edition.

| Author in the claim skeleton | Spanish editions located |
|---|---|
| Ambrose | `expositio-evangelii-secundum-lucam` (`2023-ciudad-nueva-bpa-124` and others) |
| Bede | `in-lucae-evangelium-expositio/2026-12-16-el-testigo-fiel-es` |
| Cyril of Alexandria | `commentarius-in-isaiam/2026-el-testigo-fiel-oficio-es`; `commentary-on-luke/2026-rincon-esperanza-es` |
| Bernard | `sermones-de-tempore`, `homiliae-super-missus-est`, `sermones-in-adventu-domini` (all `2026-sabbatismus-es`) |
| Aquinas | `catena-aurea-in-lucam/2026-12-16-hjg-es`; `summa-theologiae/2026-12-16-bac-composite-es`; `super-titum/1977-biblia-clerus-es`; `super-hebraeos/1979-tradicion-es` |
| Leo | `sermones/2026-sabbatismus-spanish` |
| Athanasius | `epistula-ad-marcellinum` (two) |
| Jerome | `commentarii-in-isaiam`, `commentariorum-in-epistolam-ad-titum` (both `2026-sabbatismus-spanish`) |
| John Chrysostom | `homilies-on-titus/2023-merino-ciudad-nueva`; `homilies-on-hebrews/2008-merino-ciudad-nueva`; `expositio-in-psalmos/2006-berlanga-ciudad-nueva` |
| Augustine | `enarrationes-in-psalmos` (three states, BAC via augustinus.it) |
| Cyril of Jerusalem | `catechetical-lectures/2026-12-12-aciprensa-spanish-web` |
| Ambrosiaster | `commentarius-in-epistolam-ad-titum/2024-lopez-kindler-bpa-129`; `quaestiones-veteris-et-novi-testamenti/2025-lopez-kindler-bpa-133` |
| Cassiodorus | `expositio-psalmorum/2026-12-16-vetera-et-nova-es` |

Gregory of Nyssa has Spanish editions of other works; which work the claim needs
is for research to settle. No Spanish edition was seen by name for Bellarmine,
Theophylact, Albert, Rupert or Guéranger. A search by name does not prove that
none exists.

## Source plan and work handed to research

- Write `propers/retrieved.txt` and `propers/verified.md` from PDF 114-115, 365
  and 385 at collation resolution, with the Mame as the public-domain basis and
  the Pustet as control for *praestitisti*.
- Read in full context: Is 8, 23-9, 6 with the Greek of Swete; Ps 97; Ps 88; Lk 2,
  1-40 with Lk 1, 31 and Gen 17; Tit 2-3; Heb 1. (Done in research iteration 1,
  with Is 7-9 and the whole letter to Titus; research/scope.md 3.1 gives the
  result.) Verify the Greek of *apparuit* (Tit 2, 11) and *adventum* (Tit 2, 13)
  for `two-appearings`.
- Carry out the passage-by-passage reception sweep and the liturgical
  commentators, re-verifying each locus of the counterpart's `research/scope.md`
  and `interpretations.md` at its source, with a published Spanish translation
  sought first and every quotation entered in `research/renderings.toml`. The
  counterpart names these principal witnesses, all leads. (research/scope.md 4 and 7
  say what became of them.)

  | Passage | Leads |
  |---|---|
  | Lc 2, 21 | Ambrose, *In Lucam* II; Bede, *Hom.* I.10 (the counterpart cites it as I.11) and *In Lucam* I; Cyril of Alexandria on Luke; Bernard, *In Circumcisione* 1-3; Aquinas, *ST* III q. 37 and the *Catena* |
  | Is 9, 6 | Jerome and Cyril of Alexandria, *In Isaiam*; Bernard, *Super Missus est* III.14; Augustine, Chrysostom, Gregory of Nyssa and Leo on the title |
  | Ps 97 and 88 | Augustine, Cassiodorus, Bellarmine |
  | Tit 2, 11-15 | Chrysostom, Jerome, Ambrosiaster, Aquinas; Cyril of Jerusalem; Bernard, *In Nativitate* 4 |
  | Heb 1, 1-2 | Chrysostom; Athanasius, *Contra Arianos* I.55; Aquinas; Bernard, *In Epiphania* 1 |
  | Collect, Preface, *Communicantes* | no Father's exposition found; Leo, *Serm.* 22 and 24, as illumination only |
  | The whole Mass | Guéranger, Schuster, Durandus VI.15 |

- Generate the chronology with `tools/tpt proper-chronology`. The distinct
  appointed passages, in canonical order, are Sal 88, 12 y 15; Sal 97, 1; Sal 97,
  2-4; Is 9, 6; Lc 2, 21; Tit 2, 11-15; Hb 1, 1-2. `proper-chronology loci`, run
  here on this leaf (exit 0), resolves exactly these verses. It marks the
  Introit, Gradual, Gospel, Offertory and Communion `dated` and the Epistle and
  Alleluia `composition-only`. It takes the Introit as Is 9, 6 from the printed
  citation.
- Register the scan readings above, or bind the leaves, if the studies quote those
  verses. The copies fetched are new encodings of the pages, except AI159 leaf 305,
  whose bytes match one already recorded. A legible image of AI158 leaf 51 was
  found by the research stage (research/scope.md 12). The source-registration
  stage registered and bound the leaves.
- Decide on Vilariño's chants and readings, and ask for their registration if they
  are wanted.
- Declare in `research/review-dependencies.toml` the rights, provenance,
  terminology and calendar owners adopted here. The production plan and the
  handoff authorize the work and support no statement of the guide, so they are
  not declared. No liturgical owner is imported, so there is no shared-formulary
  Makefile dependency.

## Observations on shared records, not repaired here

- The 1962 passage `…temporal-octava-nativitatis-domini-orations`, cited by the
  provenance ledger for the Collect, names only the Secret in its locus. The
  Collect is at p. 33, no. 227.
- The provenance ledger has no row for this Mass's Epistle or Gospel. Its Introit
  row cites Mame PDF 137 and its Gradual and Communion rows Mame PDF 151, which
  are other days' occurrences of the same chants; this Mass stands at PDF
  154-155. Its Offertory row gives no Mame locus.
- `src/sources/calendars/roman-1962/propers.yaml` encodes the Epistle as Tit
  2:11-15 entire; the Missal stops in v. 15 at *exhortare*.
- `src/sources/calendar-ics/es-US/titles.yaml` has no entry for
  `octava-nativitatis-domini`, and the Spanish catalog's row 08 leaves out "del
  Señor".
- `[[books]]` could cite CEC n. 1404 for *Tit*, and `[[mass_parts_1962]]` could cite
  Vilariño 1923, pp. 163-164, for most of the names it records without a Spanish
  witness.
