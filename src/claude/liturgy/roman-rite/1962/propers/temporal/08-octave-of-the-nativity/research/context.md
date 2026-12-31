# Celebration context and complete appointed inventory

Resolved for the `proper-study` v26 production of the Claude 1962 leaf, run
`929f8f74a4c63973`, seeded at commit
`5b67c13085adb6d09b88dbe5ff6b2f7a2feaf335`, on 24 December 2026. The record was
written on 16 December 2026 for the v22 run `1a232bf78b476838` and corrected on
23 December for the v23 run `6ecfa939b7ba9a13`, whose research stage then
corrected and extended the other research records. This stage checked the record
again against the page images, the rubrics, the library and the dated Ordos, and
brought it into agreement with that research; the last section says what changed.
The production-plan entry of 2026-12-16 in
`guidance/liturgy/propers-production-plan.md` authorizes provider `claude` for
this identity, named there as the Octave of the Nativity on Friday, 1 January
2027, as an independent Claude production; the plan records that on 23 December
2026 the maintainer extended the decision to publication on `main` once the run
is accepted, its record archived and the deploy gates pass. The plan's
*Reference-only publication scope* states that no reference-only target is
authorized, so this production runs in the ordinary `complete` publication mode
(`appointed_text_completeness = "complete"`, canonical label *Full PDF*).

`ARGS.research_handoff` is
`workflows/handoffs/claude-christmas-propers-2026-12-23/t08.md`, the stage notes
of the v23 run. It was read as leads and accepts nothing; what this record takes
from it was checked in the leaf's own records or at the witness. No other
provider's leaf of this identity in either language, its release records or any
review record of this identity was opened, and no postconciliar calendar row or
formulary is evidence here; the postconciliar Solemnity of Mary on the same civil
date is a different liturgical object and contributes nothing to this record.
This record settles what is studied. It holds no study prose, spoken text, timing
claim or review verdict. The research stage collates the sources and may correct
it from evidence.

## Identity, governing books and territory

- Canonical identity:
  `liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity`, catalog
  ID `08` in `guidance/liturgy/roman-1962-propers.md` (the temporal registry,
  row 07-12: "Octave of the Nativity"), calendar family `roman-1962`.
  `tools/check-proper-identity --document` passes for the leaf. The finding-aid
  mass index `src/sources/calendars/roman-1962/propers.yaml` carries the
  formulary as `octava-nativitatis-domini`, `registry: '08'`, date `01-01`,
  rank `I`, kind `christological`. It is a lead, never the source of record for
  wording.
- Governing edition: *Missale Romanum*, editio typica, Typis Polyglottis
  Vaticanis 1962 (`edition.catholic-church.missale-romanum.vatican-typica-1962`),
  controlled on the page images of
  `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
  The copy read was fetched from the registered source URL on
  2026-12-23 and matched the registered SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a` and
  82,815,941 bytes before any page was read. Every page of this book cited below
  was read on a 200-dpi page image, except the first and third Masses of
  Christmas (110 dpi); the three orations were read again at 400 dpi. The text
  layer served only to find pages. On 2026-12-24 the file was fetched again,
  matched the same SHA-256 and length, and every one of these pages was read
  again: the formulary, the *Calendarium*, the Preface and the *Communicantes* at
  200 dpi, the rest at 130 dpi. Nothing below had to change.
- Printed place, heading and rank. The formulary stands in the **Proprium de
  tempore**. Printed p. 32 (PDF 113, read) ends 31 December with St Silvester
  and the orations *Pro octava Nativitatis*. Printed p. 33 (PDF 114, read; the
  page carries a full-width engraving of the monogram of the Holy Name with
  angels and the scrolls *MEL IN ORE* and *IN AURE MELOS*, and prints no folio)
  gives *Die 1 ianuarii* / *IN OCTAVA NATIVITATIS DOMINI* / *I classis* / *Statio ad S.
  Mariam trans Tiberim*. The formulary runs to the foot of the left column of
  printed p. 34 (PDF 115, read; running head *Sanctissimi Nominis Iesu*),
  marginal nos. 226-235, whole and legible. The right column of p. 34 opens with
  two rubrics for 2-5 January and then the Mass of the Most Holy Name of Jesus.
  No vigil and no commemoration is printed with the formulary.
- The title. The 1960 *Variationes in Breviario et Missali Romano* (AAS 52,
  1960; registered checked text
  `artifact.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-hist-calendarium-variationes-christmas-checked-text-0144082f`,
  file hash matched again in this stage) make the octave day a first-class day
  (p. 706, n. 6 a) and change the name *festi Circumcisionis Domini* to *Octava
  Nativitatis Domini* (p. 707, n. 12 a); the calendar issued with them lists *1
  OCTAVA NATIVITATIS DOMINI I cl.* (p. 686). The public-domain Pustet Ratisbon
  1862 heads the same Mass *In Circumcisione Domini et Octava Nativitatis* (see
  the Latin routes below). The 1962 title is the governing name; the
  Gospel, Lk 2:21, is the circumcision and naming of the Child. This is recorded
  because it changes how earlier witnesses name the day, not as a claim about the
  formulary's history.
- Governing books within that edition: the
  *Calendarium*; the *Rubricae generales* (part I of the 1960 code as printed,
  cited RG); the *Rubricae generales Missalis romani* (part III, cited RGMR);
  the *Ordo Missae*; the *Praefationes*; the *Canon Missae*; the Proprium de
  tempore.
- Territory: the universal 1962 General Roman Calendar. No diocese, nation,
  church titular, religious institute or other particular calendar was
  supplied, so no local overlay is computed. Whether 1 January binds as a
  holyday of obligation in a given place is a question of current law and
  territory, not a text of the Mass, and is not computed here.
- Language: Latin governs. Every English route below is a historical study aid,
  not an approved vernacular liturgical text. `ARGS.language` is `en-US`.
- Cycle: the 1962 Missal appoints the readings with the formulary and has no
  Lectionary cycle. No A/B/C or I/II value exists. The requested identity and
  the formulary appointed on the requested date are the same.
- Season: *tempus natalicium*, and within it *tempus Nativitatis*, which runs
  from First Vespers of the Nativity to None of 5 January (RG 72 a, printed p.
  XV, PDF 13, read). The day is the eighth day of the octave of the Nativity,
  the only octave of the second class, whose eighth day is of the first class
  (RG 67, same page, read). RG 64 keeps only the octaves of the Nativity,
  Easter and Pentecost.
- Other occurrences of this formulary, outside this study's date. The rubric
  at the head of the right column of p. 34 (read) directs that on ferias from 2
  to 5 January *Missa dicitur ut die 1 ianuarii, cum Gloria et praefatione de
  Nativitate, sine Credo et Communicantes proprio*, and that a Sunday falling
  from 2 to 5 January yields to the feast of the Holy Name. In 2027 the Holy
  Name falls on Sunday 3 January (*Calendarium*, below). These repetitions are
  not this study's occasion and are not part of its inventory.
- Homily audience for the later homily stage: adult parish assembly
  (`ARGS.audience`). The homily is authored preaching and adds no text to this
  inventory.

## Occurrence on Friday 1 January 2027

**The date.** 1 January 2027 is a Friday (the year's dominical letter is C; the
first Sunday is 3 January). The *Calendarium*, *Ianuarius* (PDF 47, page image
read; no folio is printed on the page), gives at *Kal.* (letter A, day 1)
*OCTAVA NATIVITATIS DOMINI, I classis.* and nothing else on that day; its
footnote rows place the Most Holy Name of Jesus on the Sunday between the
octave day and the Epiphany, or on 2 January when there is none, and the Holy
Family on the first Sunday after the Epiphany. `tools/tpt calendar-days day
--calendar roman-1962 --date 2027-01-01` returns `octava-nativitatis-domini`,
christmastide, liturgical year 2027 (Easter 28 March 2027), nothing
unresolved.

**Precedence (computation is a finding aid; every locus was read).**
`tools/tpt calendar-rubrics day --calendar roman-1962 --date 2027-01-01 --json`
(run against a scratch data root) gives the single candidate and winner
`octava-nativitatis-domini`, class I, basis RG 91 row 5 (loci it names: RG 30 a;
RG 67; RG 91 row 5), no loser, no commemoration, `settled: true`, `sungDiffers:
false`, and one oration in low and sung Masses alike. The loci:

- RG 91, table of precedence, printed p. XVII (PDF 15, read): row 5, *Vigilia
  et dies octavus Nativitatis Domini*, among the first-class days. Row 17, *Dies
  infra octavam Nativitatis Domini*, is second class and does not reach the
  eighth day.
- RG 67 (p. XV, PDF 13, read): *Octava II classis est octava Nativitatis
  Domini. Dies infra octavam sunt II classis; dies autem octavus est I classis.*
  RG 68 a-e (same page, read) assign 26-28 December to their saints and make 29
  and 31 December commemorations; nothing is assigned to 1 January.
- Nothing else occurs. The *Calendarium* inscribes no saint or commemoration on
  1 January, and the formulary prints no *Et fit commemoratio*. RG 111 a
  (printed p. XVIII, PDF 16, read) admits only one privileged commemoration on a
  first-class day, and RGMR 434 a (printed p. XXXI, PDF 29, read) admits beside
  the Mass oration only an oration joined to it under one conclusion and that
  one privileged commemoration. No commemoration arises. RGMR 457 d (p. XXXII,
  PDF 30, read) forbids the *oratio imperata* on all first- and second-class
  days; RGMR 461 (p. XXXIII, PDF 31, read) admits the *oratio votiva ad libitum*
  only in non-conventual low Masses of fourth-class days.
- One other oration can be joined to the Collect under its conclusion only in
  the cases RGMR 444 lists, and never more than one (RGMR 445). Those that could
  reach this day depend on facts outside the formulary: a ritual oration, when
  one of the consecrations or blessings of RGMR 447 is joined to the Mass; the
  oration of an impeded votive Mass of the first or second class; the orations
  of RGMR 449 (coronation and anniversaries of the Pope and of the diocesan
  bishop), 451 (*pro seipso sacerdote*) and 453 (*pro Fidei propagatione*, on a
  day the Ordinary sets). RGMR 449, 451 and 453 except only rows 1, 2, 3 and 8 of
  the table of precedence, so they could arise on row 5 (all p. XXXII, PDF 30,
  read). These are local and personal facts not computed here, and the ICRSP
  Ordo marks no *Oratio pro Papa* for the day. A study must not present any of
  them as part of the day's Mass.
- **First Friday.** 1 January 2027 is the first Friday of the month. The two
  Masses of the Sacred Heart that RGMR 385 b allows on that day, where its
  devotions are held, are votive Masses of the third class; such a Mass can be
  said only on days of the third and fourth class (RGMR 384), and when forbidden
  it is not commemorated in the Mass of the day (RGMR 386 d; all printed p.
  XXVIII, PDF 26, read). The octave day is of the first class, so the First
  Friday adds no Mass, oration or commemoration, and it is not a theme of this
  formulary.

The result is one branch: in every Mass of the day, low or sung, conventual or
not, the formulary of pp. 33-34 with one Collect, one Secret and one
Postcommunion, each under its own printed conclusion. There is no
low-versus-sung difference in the orations and no alternative form.

**Colour, Gloria, Credo, Preface, Communicantes, Hanc igitur and last Gospel:**

- White: RG 119 a (printed p. XIX, PDF 17, read; the page misprints the letter
  of this first item as *d*), white in the Office and Mass *de Tempore* from the
  Nativity to the end of Epiphany time; RG 120 a (same page, read), feasts of the
  Lord.
- Gloria: RGMR 431 a (p. XXXI, PDF 29, read), the Mass of a day with the *Te
  Deum* at Matins. The rubric for 2-5 January on p. 34 (read), which repeats
  this Mass *cum Gloria*, presupposes it. RGMR 432 does not apply.
- Credo: the printed cue *Credo.* after the Gospel (p. 34, read); RGMR 475 b,
  *in festis I classis*, and 475 d, *per octavas Nativitatis Domini* (p. XXXIII,
  PDF 31, read).
- Preface: the formulary prints, after the Secret, *Praefatio et
  Communicantes de Nativitate.* (p. 34, read at 200 and 400 dpi). The
  *Praefationes sine cantu* open with *Praefatio de Nativitate Domini*, no.
  1073 (PDF 365, page image read; printed folio not shown), whose rubric
  directs it *tamquam propria in Missis de Nativitate Domini et de eiusdem
  octava*; RGMR 484 a (p. XXXIV, PDF 32, read) says the same. Incipit of the
  proper part: *Quia per incarnati Verbi mysterium nova mentis nostrae oculis
  lux tuae claritatis infulsit*. There is no candidate to weigh. The notated
  tone elsewhere in the Missal was not read.
- *Communicantes*: the formulary's own direction (above), the Preface page's
  rubric *Infra Actionem Communicantes propr., ut infra in Canone 304* with
  *deinde semper dicitur: et diem sacratissimum celebrantes, quo, etc., usque
  ad octavam Nativitatis Domini inclusive* (PDF 365, read), and the Canon,
  printed p. 304, no. 1093, heading *In NATIVITATE DOMINI et per octavam* (PDF
  385, read). On this day the form is *Communicantes, et diem sacratissimum
  celebrantes, quo beatae Mariae intemerata virginitas huic mundo edidit
  Salvatorem* (the parenthesised *noctem sacratissimam ... qua* belongs to the
  first Christmas Mass only). RGMR 501 (PDF 32, read): a
  proper *Communicantes* is noted in its own Mass, and within this octave it is
  said even in Masses not of the octave.
- *Hanc igitur*: the common form. The Canon's proper *Hanc igitur* heads on
  printed p. 305 (PDF 386, read) are for Easter and Pentecost only, and the
  formulary directs none.
- Last Gospel: John 1:1-14. RGMR 509 (printed p. XXXV, PDF 33, read): *Pro
  ultimo Evangelio, in quavis Missa, regulariter sumitur initium Evangelii
  secundum Ioannem*; none of the omission cases of RGMR 510 applies (510 b
  concerns only the third Mass of Christmas).

**Dated official witnesses.** Three Ordos of institutes that celebrate with the
1962 books give the day. Each was fetched live on 2026-12-23 (14:22 UTC) and
read, and fetched and read again on 2026-12-24 (11:33 UTC) with the same
entries. The library holds dated records for two of them.

| Witness | Library record | Entry for 1 January 2027 |
|---|---|---|
| ICRSP France, *Ordo*, <https://icrspfrance.fr/ordo.php?d=2027-01-01> | `passage.icrsp-france.ordo.2026-12-16-web.2027-01-01`, over the restricted `artifact.icrsp-france.ordo.2026-12-16-web.html-c7c4e497` | *vendredi 1 janvier 2027*, *Octave de la Nativité de N.-S. Jésus-Christ*, *Temps de la Nativité*, first class, white; Gloria and Credo marked, *Or. pro Papa* marked absent; *Préf. & Comm. Nativ.*; *Messe propre (Puer natus est)*. |
| FSSPX *Ordo*, texts API, <https://ordo.fsspx.org/api/v1/calendar/2027/1/1/texts> | `artifact.fsspx.ordo.2026-12-16-web.texts-json-acb13e40` (restricted); the responses of 2026-12-23 and 2026-12-24 are byte-identical (SHA-256 `acb13e40…`) | *Octave de la Nativité*, rank 1, `albus`, season `nativitatis`; no commemoration, no votive Mass; `firstFriday` true. Its Mass items are the ten formulary elements in the Missal's order with the Preface of the Nativity, not the *Communicantes*. It cites the Gradual as *Ps 97, 3 et 2* where the Missal prints *Ps. 97, 3-4 et 2*; the Missal controls. |
| FSSP France, *Ordo du mois*, <https://www.fssp.fr/ordo-du-mois/> | none for this date (the 2026-12-16 edition has passages for 24 and 25 December only) | *Vendredi 1 janvier*, *octave de la nativité de Notre-Seigneur (1ère classe, Blanc)*; *Dimanche 3 janvier*, *fête du Saint Nom de Jésus*. One line a day; its silence on other points is not evidence. |

The ICRSP and FSSP pages change between deliveries (the bytes of 24 December
differ again): those of 2026-12-23
(125,160 bytes, SHA-256
`b6d4abe96ecef932a62a5cec264a7eb6cb81258e7569c7d48143e68549a911bc`; 188,018
bytes, SHA-256
`539cb3ee823b78592ba32dc7b1e90b34e7f13f918ecc6b814f0e37e175cd5672`) are not
retained and are recorded only to identify what was read. A study that cites an
Ordo binds the registered ICRSP passage. The ICRSP entry's New Year notes
(*Chant du Veni Creator*, an indulgence) are not texts of the Mass and are
outside the inventory.

Computation, the printed calendar and rubrics, and the three witnesses agree on
the identity, the first class and the white colour; the ICRSP entry agrees with
the rubrics on the Gloria, Credo, Preface and *Communicantes* of the Nativity.
No witness contradicts the rubrics, and nothing fails closed. These are Ordos of
particular institutes: they corroborate the general calendar and do not govern
it.

## Appointed proper

Loci are the printed page and marginal number of the controlling edition, read
on page images as stated above. Psalms are cited in the Missal's
Vulgate numbering, with the Hebrew number in parentheses, from the repository's
concordance
`artifact.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581.psalm-numbering-ee3c7757`
(TSV SHA-256 `535761886df2…`, matched). Vulgate Ps 97 is Hebrew 98 with the same
verse numbers. Vulgate Ps 88:12 and 88:15 are Hebrew 89:12 and 89:15, which
English Bibles that follow the Hebrew number 89:11 and 89:14.
Isaiah 9:6 in the Vulgate's and the English numbering is Isaiah 9:5 in the
Hebrew (`guidance/versification.md`, Isaiah 9 row). "Said" means said in every
Mass of 1 January 2027. The keys are the proposed `proper-components.toml`
element keys (schema 2, twelve elements); the manifest does not exist yet and
must adopt them or record a reason.

| Order and key | Element and printed locus | Liturgical place, extent and status |
|---|---|---|
| 1 `introit` | *Ant. ad Introitum*, *Isai. 9, 6*; verse *Ps. 97, 1* (98:1); p. 33, no. 226 | Said. Antiphon *Puer natus est nobis, et filius datus est nobis: cuius imperium super humerum eius: et vocabitur nomen eius, magni consilii Angelus.*; verse *Cantate Domino canticum novum: quia mirabilia fecit.*; cue *V. Gloria Patri.*; repetition (RGMR 427). |
| 2 `collect` | *Oratio* *Deus, qui salutis aeternae, beatae Mariae virginitate fecunda, humano generi praemia praestitisti*; p. 33, no. 227 | Said, the only oration, under its own conclusion, printed in full: *Dominum nostrum Iesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate.* |
| 3 `epistle` | *Lectio Epistolae beati Pauli Apostoli ad Titum.*, *Tit. 2, 11-15*; p. 33, no. 228 | Said (RGMR 466). Opens *Carissime: Apparuit gratia Dei Salvatoris nostri omnibus hominibus*; ends *Haec loquere, et exhortare: in Christo Iesu Domino nostro.* No shorter form. |
| 4 `gradual` | *Graduale*, *Ps. 97, 3-4 et 2* (98:3-4, 2); pp. 33-34, no. 229 | Said (RGMR 469). Respond *Viderunt omnes fines terrae salutare Dei nostri: iubilate Deo, omnis terra.*; verse *Notum fecit Dominus salutare suum: ante conspectum gentium revelavit iustitiam suam.* |
| 5 `alleluia` | *Alleluia, alleluia*, verse *Hebr. 1, 1-2*; p. 34, no. 230 | Said. Verse *Multifarie olim Deus loquens patribus in prophetis, novissime diebus istis locutus est nobis in Filio.*, then *Alleluia.* No Tract, paschal or votive alternative is printed; no Sequence. |
| 6 `gospel` | *Sequentia sancti Evangelii secundum Lucam*, *Luc. 2, 21*; p. 34, no. 231 | Said. *In illo tempore: Postquam consummati sunt dies octo, ut circumcideretur puer: vocatum est nomen eius Iesus, quod vocatum est ab Angelo priusquam in utero conciperetur.* The one verse is the whole Gospel. Printed cue *Credo.* follows. |
| 7 `offertory` | *Ant. ad Offertorium*, *Ps. 88, 12 et 15* (89:12, 15; English 89:11, 14); p. 34, no. 232 | Said. *Tui sunt caeli, et tua est terra: orbem terrarum, et plenitudinem eius tu fundasti: iustitia et iudicium praeparatio sedis tuae.* No *alleluia* is printed and none is added outside paschal time (RGMR 478). |
| 8 `secret` | *Secreta* *Muneribus nostris, quaesumus, Domine, precibusque susceptis*; p. 34, no. 233 | Said secretly, the only Secret (RGMR 480-481); printed conclusion *Per Dominum nostrum Iesum Christum.*, its close said aloud from *Per omnia saecula saeculorum*. Followed by *Praefatio et Communicantes de Nativitate.* |
| 9 `preface` | *Praefatio de Nativitate Domini*, no. 1073 (PDF 365) | Said or sung, directed by the formulary (p. 34) and RGMR 484 a. |
| 10 `communicantes` | *Communicantes* of the Nativity *et per octavam*, Canon p. 304, no. 1093 (PDF 385) | Said secretly within the Canon, in the form *et diem sacratissimum celebrantes, quo*, directed by the formulary and by the Preface page's rubric *usque ad octavam Nativitatis Domini inclusive*. |
| 11 `communion` | *Ant. ad Communionem*, *Ps. 97, 3* (98:3); p. 34, no. 234 | Said (RGMR 504). *Viderunt omnes fines terrae salutare Dei nostri.* |
| 12 `postcommunion` | *Postcommunio* *Haec nos communio, Domine, purget a crimine*; p. 34, no. 235 | Said, the only Postcommunion (RGMR 505); printed conclusion *Per eundem Dominum nostrum Iesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate.* It asks the intercession of *beata Virgine Dei Genetrice Maria*. |

The table gives each text by its opening or in full as the page prints it,
without the accents. The word-for-word collation, with conclusions and
orthography, is in `propers/verified.md` and the machine pulls are in
`propers/retrieved.txt`; the twelve Latin texts in `propers/verified.md` were
compared with the page images on 23 and again on 24 December 2026, and no
difference was found. The formulary prints no Sequence, prophecy, proper *Hanc igitur*,
*Oratio super populum*, blessing, commemoration or alternative reading active on
this date. The *Communicantes* is included as its own element because the
formulary itself directs it and its words name the Virgin's childbearing; the
Preface likewise.

Two placements in the same Missal bear on the inventory, both read on page
images. The third Mass of Christmas (*Ad tertiam Missam*, printed pp. 20-22, PDF
101-103) has this Mass's Introit, Gradual, Offertory and Communion (nos. 131,
134, 137, 139); its Epistle is Heb 1:1-12 (no. 133), whose first two verses
this Mass's Alleluia cites, and its own Alleluia is *Dies sanctificatus* (no.
135). The first Mass of Christmas (*Ad primam Missam*, printed p. 17, PDF 98) has
this Mass's Epistle, Tit 2:11-15 (no. 110). These are observations about the
book, not a claim about why the texts were set together.

### Wording against the Clementine Vulgate

Compared against the tracked Clementine Vulgate chapter files
(`src/sources/bibles/clementine-vulgate`) and through `tools/tpt mass-propers
show --calendar roman-1962 --mass octava-nativitatis-domini --bible
clementine-vulgate`, which labels every scriptural element "Bible
reconstruction · Missal wording not established". These are textual
observations about wording and boundary. No origin is asserted for any form.

- **Introit.** Not the Clementine wording of Is 9:6, which reads *Parvulus
  enim natus est nobis, et filius datus est nobis, et factus est principatus
  super humerum ejus: et vocabitur nomen ejus, Admirabilis, Consiliarius,
  Deus, Fortis, Pater futuri saeculi, Princeps pacis.* The Missal reads *Puer*
  for *Parvulus enim*, *cuius imperium* for *et factus est principatus*, and
  for the list of names the single title *magni consilii Angelus*, which the
  Clementine does not carry. The title is the Septuagint's, in the shorter
  form that Jerome knew: the registered Swete text reads, at its Isaiah 9:6, *οὗ
  ἡ ἀρχὴ ἐγενήθη ἐπὶ τοῦ ὤμου αὐτοῦ, καὶ καλεῖται τὸ ὄνομα αὐτοῦ Μεγάλης βουλῆς
  ἄγγελος*
  (`artifact.swete.old-testament-in-greek.first1kgreek-tei-ed91552c.verse-text-tlg0527.tlg048.1st1k-grc1-aa37d126`,
  read again in this stage). The research stage read the 1905 page
  (`…cambridge-vol-3-1905.toronto-pdf-149fac27`, printed p. 116) and records that
  other Greek copies add the names after this title, so the study should not say
  "the Greek" without that limit (`research/scope.md` 7.1).
  Brenton's English carries the verse as its 9:5. The Greek has the present
  *καλεῖται* where the antiphon has *vocabitur*. The psalm verse is Ps 97:1a without
  the title *Psalmus ipsi David* and without 1b.
- **Epistle.** Tit 2:11-15a. The Missal opens with the liturgical address
  *Carissime:* and drops *enim*; it ends verse 15 at *exhortare*, omitting *et
  argue cum omni imperio. Nemo te contemnat.*, and adds the close *in Christo
  Iesu Domino nostro.* Otherwise only orthography and pointing differ.
- **Gradual.** Ps 97:3b with *fines* for the Clementine's *termini*, then 4a
  (*iubilate Deo, omnis terra*); the verse is 97:2 with *ante conspectum* for
  *in conspectu*.
- **Alleluia.** Heb 1:1-2a: *Multifarie* for *Multifariam, multisque modis*,
  cut at *in Filio*.
- **Gospel.** Lk 2:21 with the liturgical opening *In illo tempore: Postquam*
  for *Et postquam*; otherwise only orthography.
- **Offertory.** Ps 88:12 with *orbem terrarum* for *orbem terrae*, then 88:15a;
  88:15b (*misericordia et veritas praecedent faciem tuam*) is omitted.
- **Communion.** Ps 97:3b with *fines* for *termini*.

## Other text-bearing parts of this Mass

Fixed or rubrically appointed texts of the 1962 *Ordo Missae*, not proper text.
The study refers to them and does not reproduce the Ordinary. *Ordo Missae*
marginal numbers are those of the registered passage records
`…vatican-typica-1962.ordo-missae-ad-gradum`, `…ordo-missae-kyrie-gloria`,
`…ordo-missae-credo` and `…ordo-missae-conclusio`, verified in the library;
research re-reads them where the study relies on them. The rubrics cited in the
table were read on page images.

| Place | Text and appointment | Status and source |
|---|---|---|
| Prayers at the foot of the altar | Ps 42 *Iudica me* through *Oramus te* | Said: RGMR 425 (PDF 29) omits *Iudica* only in Passiontide and in Requiem Masses. |
| Introit doxology; Kyrie | *Gloria Patri*; ninefold Kyrie | RGMR 427-428, 430 (PDF 29). |
| After the Kyrie | *Gloria in excelsis* | Said: RGMR 431 a. No chant setting is chosen. |
| Before and after the Gospel | *Munda cor meum*, Gospel dialogue; homily | RGMR 471, 474 (PDF 31). |
| After the Gospel or homily | *Credo* | Said: RGMR 475 b and d; printed cue after no. 231. |
| After the Secret | Preface of the Nativity, then *Sanctus* | Element 9 above. |
| Canon | *Te igitur* through the doxology | The one Roman Canon, said secretly (RGMR 500), with the proper *Communicantes* (element 10) and the common *Hanc igitur*. |
| Conclusion | *Ite, missa est*, *Placeat*, blessing, last Gospel Jn 1:1-14 | RGMR 507-509 (PDF 33). |

No *Asperges* arises: it belongs to Sunday, and this is a Friday.

## Lawful study-text routes

The Latin rights basis follows
`src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`: the
1962 facsimile is a collation witness, and 17 U.S.C. 103(b) frees only
preexisting material, so each element needs a public-domain witness collated
with the 1962 page (`guidance/propers-for-agents.md`, "The 1962 Latin").

- **Latin, the three orations.** The Latin provenance ledger
  `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` has rows
  for this mass's Collect, Secret and Postcommunion, each `collated`,
  `publication_status = "permitted"` on the public-domain Pustet Ratisbon 1862
  (`…pustet-ratisbon-1862.missale-romanum-1862-text-f34bc7cf`; the Collect and
  Secret on that text layer only, the Postcommunion also on its page images,
  PDF 116-117, printed pp. 30-31), verified against the 1962 passages
  `…vatican-typica-1962.temporal-octava-nativitatis-domini-orations` and
  `…vatican-typica-1962.next-leads-3-octava-nativitatis-domini-postcommunion-20261023`.
  The registered records are re-read, not trusted.
- **Latin, the seven scriptural chants and readings.** The ledger still has no
  row for the Introit, Epistle, Gradual, Alleluia, Gospel, Offertory or
  Communion. `propers/verified.md` records their collation on page images against
  two registered public-domain printings: the Mame 1922
  (`artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a`,
  printed pp. 40-41), which is the publication basis, and the Pustet 1862
  (`…pustet-ratisbon-1862.ia-facsimile-pdf-363d6fc3`, printed pp. 30-31), the
  earlier witness and the control for the Mame's one misprint (*prætitísti* in the
  Collect). The library also holds
  `passage.catholic-church.missale-romanum.pustet-ratisbon-1862.octava-nativitatis-domini-proprium-pages`
  and the matching 1962 record
  `…vatican-typica-1962.octava-nativitatis-domini-proprium-pages`; both agree
  with this record on pages and boundaries. This stage did not reread the two
  antecedents' images.
- **Latin, the Preface and Communicantes.** The Preface of the Nativity is
  carried in Latin by the registered Cummiskey 1861 `praefationes-la`
  (public-domain; Nativity row at printed pp. xxix-xxx) and by the Mame 1922
  Ordinary artifact `…coldrev-1962-ordinary-exact-latin`; the Nativity
  *Communicantes* by the project projection
  `artifact.triptych.roman-1962-ordinary-editorial-projection.editorial-projection-2026-10-19.proper-communicantes-four-heads-20261026-1e80c25b`
  (1962 no. 1093 against Mame printed p. 329). `propers/verified.md`
  names the witness for each form.
- **English, the orations.** The Lasance *New Roman Missal*, Benziger revision
  of 1945 (`edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945`;
  rights holding in `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`).
  Lasance prints English for every formulary element on its own pages for this
  Mass, printed pp. 167-169, transcribed in `propers/verified.md`.
  `src/sources/inventories/roman-1962-proper-translations-v1.toml` has the
  Postcommunion from that p. 169, the Secret by reuse of the identical
  Septuagesima Secret (printed p. 205), a different English from the one Lasance
  prints for this Mass, and the Collect by reuse of the Saturday Mass of Our Lady
  (printed p. 1403) under a one-semicolon receiving relation. The Cummiskey 1861
  English
  (`passage.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861.in-octava-nativitatis`,
  printed pp. 88-89 under the heading *THE CIRCUMCISION*) is a second
  public-domain English for the three orations. These are those books' own
  English under their attribution, not an approved liturgical translation.
- **English, the Preface and Communicantes.** Lasance's English of the Preface (p.
  798) is held as the verified
  `passage.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.english-completion-20261029-ordinary-prefaces-complete-a-nativitate`,
  and his English of the proper head of the *Communicantes* (pp. 799-800) as
  `artifact.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.proper-communicantes-heads-en-20261026-57552729`.
  The research stage read both on the page images; `propers/verified.md` gives
  their words and their two departures from the Latin of 1962: "dominions and
  powers" for *Thronis et Dominationibus*, and no Saint Joseph after the proper
  head. Cummiskey 1861
  `praefationes-en` (public-domain), Nativity Preface at printed pp. xxix-xxx, is
  a second English of the Preface; the book's heading for it also names other
  days, which is that book's rubric and not the 1962 rule.
- **English, the scriptural elements.** The Douay-Rheims (Challoner) as
  registered (`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`,
  with `…american-1899-ebible`). The Douay can carry the Gospel and, with the
  Missal's cuts marked, the Introit verse, Epistle, Gradual, Offertory and
  Communion. It cannot carry the Introit antiphon (*Puer*, *imperium*, *magni
  consilii Angelus*), the Alleluia verse (its "at sundry times and in divers
  manners" renders words the Missal does not sing) or the Epistle's liturgical
  close. English must never be
  composed to fill those differences: the Introit antiphon and the Alleluia
  verse take Lasance's own English for this Mass, attributed, as
  `propers/verified.md` recommends.

No source was registered or retained in this stage. The existing library was
read first; everything fetched was a registered artifact matched to its
registered hash or a live response identified above. The formulary is printed in
this family's own Missal and is local to this leaf. No liturgical owner is
imported, so no shared-formulary Makefile dependency is declared.

## Source plan for research

**This was the plan of 24 December 2026, before the research of run `929f8f74a4c63973`. It has been carried out.** What
was searched, read and left unread is in `research/scope.md` (sections 3, 3.1, 6 and 10), and what changed is in its
sections 18 and 19. The present state (30 December 2026) is this:

- `discover` has been run again, uncapped, for Isa 9:6, Ps 97:1-4, Tit 2:11-15, Heb 1:1-2, Lk 2:21, Ps 88:12 and Ps
  88:15. It maps works for every passage. Those it marks "none registered" are named passage by passage in
  `research/scope.md` 3.1, with the limit the tool sets on that phrase.
- Honorius, Sicard, Beleth and Amalarius have been searched and read for this day, with Bernold, Berno, Rupert and
  the Gregorian books (`research/scope.md` 6).
- `research/source-bindings.toml` binds 266 records, and `research/source-dispositions.toml` has 290 rows for them.
- `research/interpretations.md` proposes three readings.

The table gives the principal witnesses, those of the plan and those added since. The full list, with loci, is in
`research/scope.md` 3.1 and 4.

| Passage | Read and bound |
|---|---|
| Lk 2:21 (Gospel) | Ambrose, *Exp. in Lc.* II; Bede, *Hom.* I.11, with PL 94 page images, and *In Lucam* I; Cyril of Alexandria on Luke, in English with the Greek as control; Bernard, *In Circumcisione* 1-3; Aquinas, *ST* III q. 37 and the *Catena*; Augustine, Ephrem, Athanasius, Ambrosiaster (*Quaestio* 50), Theophylact and Alphonsus, as support; Bonaventure and Albert, as support; Origen, *Hom.* XIV, and Cornelius a Lapide, as context |
| Is 9:6 (Introit) | Jerome and Cyril of Alexandria, *In Isaiam*; Aquinas, *Super Isaiam* c. 9 (restricted: brief quotation only); Bernard, *Super Missus est* III.14; on the title, Augustine, Chrysostom, Hilary, Gregory of Nyssa, Gregory of Nazianzus, Leo and Justin; Swete and Brenton for the Septuagint; Eusebius and Cornelius, as context |
| Ps 97 (Introit verse, Gradual, Communion) | Augustine; Cassiodorus; the Athanasian *Expositiones*; Bellarmine; Leo on 97:2; Athanasius to Marcellinus, Theodoret, Eusebius, Hesychius, Didymus and Origen, as context |
| Ps 88:12, 15 (Offertory) | Augustine; Cassiodorus; Bellarmine; the *Expositiones*, which say nothing of v. 15; Theodoret, Eusebius and Didymus, as context; Hesychius, who has nothing on either verse |
| Tit 2:11-15 (Epistle) | Chrysostom; Jerome; Ambrosiaster; Aquinas, *Super Titum*; Cyril of Jerusalem; Augustine; Bernard, *In Nativitate* 4; Theophylact, as support; Theodoret and Cornelius, as context |
| Heb 1:1-2 (Alleluia) | Chrysostom; Athanasius, *Contra Arianos* I.55; Aquinas, *Super Hebraeos*; Bernard, *In Epiphania* 1; Theophylact, as support; Theodoret and Cornelius, as context |
| Collect, Preface, *Communicantes* | No Father's exposition found; Leo, *Serm.* 22.2, 22.4 and 24.1, read in the registered Spanish and in Latin, as illumination only |
| The whole Mass | Guéranger and Schuster (his heading is *Octave of our Lord*); Durandus VI.15, whose Mass shares the Introit, Alleluia and Gospel and has another Epistle; for what they share, Sicard, Beleth, Honorius, Bernold, Berno and Rupert |

`tools/commentary-work-index formulary --calendar roman-1962 --mass octava-nativitatis-domini`, run on 24 and 30
December 2026, lists no commentator locus for this Mass (40 loci compared, none matched). The standing of every
carrying author is checked against `src/sources/inventories/author-standing-v1.toml` (`research/scope.md` 5).

## Shared records: observations for their owners

This stage owns no source, calendar, ledger or tool record, so these are
reported rather than repaired.

- `src/sources/calendars/roman-1962/propers.yaml` encodes the Epistle as Tit
  2:11-15 entire, where the Missal ends verse 15 at *exhortare* and adds a
  liturgical close; it encodes the Introit as Isaiah 9:6, which is correct as a
  citation, though the antiphon's wording is not the Vulgate's. The other
  ranges agree with the page.
- `tools/tpt proper-chronology loci` gives the Introit (Is 9:6, Ps 97:1), the
  Gradual (Ps 97:3, 4, 2), the Gospel (Lk 2:21), the Offertory (Ps 88:12, 15)
  and the Communion (Ps 97:3) dated, the Epistle (Tit 2:11-15) and the Alleluia
  (Heb 1:1-2) composition-only, and the orations no scripture.
- The Latin provenance ledger lacks rows for this mass's seven scriptural
  elements, and the translations ledger lacks hand-missal English rows for
  them.
- The 1962 passage record
  `…vatican-typica-1962.temporal-octava-nativitatis-domini-orations` gives as its
  `locus` the Secret alone, though the Latin ledger cites it for the Collect too.
- `research/scope.md` section 11 reports the remaining shared-record matters; they
  were not rechecked here.

## Remaining verification for research

This list was written on 24 December 2026. The search it asked for and the disposition rows for the
bindings are done, and `research/scope.md` (12, 15, 18 and 19) says what was checked again at its witness.
What remains, or holds for later stages:

- Two registered bilingual files, Leo's *Sermones* and Bernard's *Sermones de tempore*, are served with other bytes
  than those registered (`research/scope.md` 13, item 5). The Latin of Leo and of Bernard's sermons on the
  Circumcision now rests on PL 54 and PL 183, not on those files.
- Bonaventure and Albert the Great on Lk 2:21 were read outside the library and are registered since 30 December
  2026 (`research/scope.md` 15). The study may quote their checked passages.
- `research/chronology.toml` and its annotations were current with the corpus on 24
  December 2026. Check them again after any change to the corpus.
- Confirm that every authority this record adopts is sealed: the 1962 facsimile
  and its passage records, the AAS 52 checked text, the facsimile-rights
  inventory, the Latin and translations ledgers, the Pustet 1862 and Mame 1922
  witnesses, Cummiskey 1861, the *Communicantes* projection, Lasance with its
  rights inventory, the Clementine and Douay-Rheims texts, the psalm concordance,
  Swete and Brenton, the ICRSP Ordo passage, and, as computation inputs,
  `src/sources/calendars/roman-1962/propers.yaml` and `rubrics.yaml`.
- Keep `carrying_authors` in `proper-components.toml` in agreement with
  `research/interpretations.md`, and keep machine paths and scratch locations
  out of tracked records.

## What changed

On 30 December 2026, in iteration 1 of the research stage of run `929f8f74a4c63973`: the source plan and the
remaining verification, which described the state before that run's research, are restated from the present record.
Nothing else in this file changed.

On 24 December 2026, in run `929f8f74a4c63973`:

- The inventory, its loci, the element keys, the occurrence and the rubrics were
  checked again and did not change.
- The run, the handoff and the plan's publication decision are restated.
- Statements that the research of 23 December had overtaken are replaced: Swete's
  Isaiah is read and bound, and its title is the shorter Greek's; Lasance's English
  of the Preface and *Communicantes* is read and bound; Aquinas on Isaiah, Leo and
  the ICRSP Ordo are no longer unread leads.
- The publication basis of the scriptural Latin is the Mame 1922, with the Pustet
  1862 as control, as `propers/verified.md` establishes. This record had named the
  Pustet.
- The source plan and the remaining work were rewritten. They then said that
  `discover` had to be rerun; it has been since.

On 23 December 2026, in run `6ecfa939b7ba9a13`: every rubric and page that the
first version had only located on the text layer was read on a page image; the
First Friday (RGMR 384-386) and the orations of RGMR 444-453 were added; the
Ordos were fetched again and tied to the library's records.
