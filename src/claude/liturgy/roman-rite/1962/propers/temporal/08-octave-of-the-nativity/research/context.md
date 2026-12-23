# Celebration context and complete appointed inventory

Resolved 16 December 2026 for the `proper-study` v22 production of the Claude
1962 leaf, run `1a232bf78b476838`, seeded at commit
`833c623ec62c468d3a28093e13252e653609cd28`. The production-plan entry of
2026-12-16 in `guidance/liturgy/propers-production-plan.md` authorizes provider
`claude` for this identity, named there as the Octave of the Nativity on
Friday, 1 January 2027, as an independent Claude production; it covers
preparation on the feature branch and does not authorize publication to main.
The plan's *Reference-only publication scope* states that no reference-only
target is authorized, so this production runs in the ordinary `complete`
publication mode (`appointed_text_completeness = "complete"`, canonical label
*Full PDF*).

`ARGS.research_handoff` is `none`. No other provider's leaf of this identity in
either language, its release records or any review record of this identity was
opened, and no postconciliar calendar row or formulary is evidence here; the
postconciliar Solemnity of Mary on the same civil date is a different
liturgical object and contributes nothing to this record. This record settles
what is studied. It holds no study prose, spoken text, timing claim or review
verdict. The research stage collates the sources and may correct it from
evidence.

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
  The copy read in this stage was fetched from the registered source URL on
  2026-12-16 and matched the registered SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a` and
  82,815,941 bytes before any page was read. The formulary (PDF 114-115) was
  read on page images at 200 dpi, and its three orations and the Introit again
  at 400 dpi. The Preface of the Nativity (PDF 365), the Canon's proper
  *Communicantes* (PDF 385), the January *Calendarium* (PDF 47) and the
  *Rubricae generales* pages XV and XVII (PDF 13, 15) were read on 200-dpi page
  images. Loci marked "located" were found on the facsimile's text layer and
  not re-read on an image; the text layer otherwise served only to find pages.
- Printed place, heading and rank. The formulary stands in the **Proprium de
  tempore**. Printed p. 32 (PDF 113, located) ends 31 December with St Silvester
  and the orations *Pro octava Nativitatis*. Printed p. 33 (PDF 114, read; the
  page carries a full-width engraving of the monogram *IHS* with angels and the
  scrolls *MEL IN ORE* and *IN AURE MELOS*, and prints no folio) gives *Die 1
  ianuarii* / *IN OCTAVA NATIVITATIS DOMINI* / *I classis* / *Statio ad S.
  Mariam trans Tiberim*. The formulary runs to the foot of the left column of
  printed p. 34 (PDF 115, read; running head *Sanctissimi Nominis Iesu*),
  marginal nos. 226-235, whole and legible. The right column of p. 34 opens with
  two rubrics for 2-5 January and then the Mass of the Most Holy Name of Jesus.
  No vigil and no commemoration is printed with the formulary.
- The title. The 1960 *Variationes in Breviario et Missali Romano* (AAS 52,
  1960; registered checked text
  `artifact.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-hist-calendarium-variationes-christmas-checked-text-0144082f`,
  file hash matched in this stage) make the octave day a first-class day (p.
  706, n. 6 a) and change the name *festi Circumcisionis Domini* to *Octava
  Nativitatis Domini* (p. 707, n. 12 a). The tracked public-domain Pustet
  Ratisbon 1862 text layer heads the same Mass *In Circumcisione Domini et
  Octava Nativitatis* (located; see the Latin routes below). The 1962 title is
  the governing name; the Gospel, Lk 2:21, is the circumcision and naming of
  the Child. This is recorded because it changes how earlier witnesses name the
  day, not as a claim about the formulary's history.
- Governing books within that edition, read or located where cited below: the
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
  (RG 67, same page, read).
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
gives the single candidate and winner `octava-nativitatis-domini`, class I,
basis RG 91 row 5 (loci it names: RG 30 a; RG 67; RG 91 row 5), no loser, no
commemoration, `settled: true`, `sungDiffers: false`, and one oration in low
and sung Masses alike. The loci:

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
  (printed p. XVIII, PDF 16, located) and RGMR 434 a (printed p. XXXI, PDF 29,
  located) would admit only one privileged commemoration on a first-class day;
  none arises. RGMR 457 d (p. XXXII, PDF 30,
  located) forbids the *oratio imperata* on all first- and second-class days;
  RGMR 461 (p. XXXIII, PDF 31, located) admits the *oratio votiva ad libitum*
  only on fourth-class days. RGMR 449 (coronation and anniversaries of the Pope
  and of the diocesan bishop) and RGMR 451 (*pro seipso sacerdote*) except only
  rows 1, 2, 3 and 8 of the table, so they could arise on row 5; they are local
  and personal anniversary facts not computed here, and the dated witnesses
  below that report it direct no *Oratio pro Papa*. A study must not present
  either as part of the day's Mass.

The result is one branch: in every Mass of the day, low or sung, conventual or
not, the formulary of pp. 33-34 with one Collect, one Secret and one
Postcommunion, each under its own printed conclusion. There is no
low-versus-sung difference in the orations and no alternative form.

**Colour, Gloria, Credo, Preface, Communicantes, Hanc igitur and last Gospel:**

- White: RG 119 a (printed p. XIX, PDF 17, located), white in the Office and
  Mass *de Tempore* from the Nativity to the end of Epiphany time; RG 120 a
  (same page, located), feasts of the Lord.
- Gloria: RGMR 431 a (p. XXXI, PDF 29, located), the Mass of a day with the *Te
  Deum* at Matins. The rubric for 2-5 January on p. 34 (read), which repeats
  this Mass *cum Gloria*, presupposes it. RGMR 432 does not apply.
- Credo: the printed cue *Credo.* after the Gospel (p. 34, read); RGMR 475 b,
  *in festis I classis*, and 475 d, *per octavas Nativitatis Domini* (p. XXXIII,
  PDF 31, located).
- Preface: the formulary prints, after the Secret, *Praefatio et
  Communicantes de Nativitate.* (p. 34, read at 200 and 400 dpi). The
  *Praefationes sine cantu* open with *Praefatio de Nativitate Domini*, no.
  1073 (PDF 365, page image read; printed folio not shown), whose rubric
  directs it *tamquam propria in Missis de Nativitate Domini et de eiusdem
  octava*; RGMR 484 a (p. XXXIV, PDF 32, located) says the same. Incipit of the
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
  first Christmas Mass only). RGMR 501 (PDF 32, located): proper
  *Communicantes* are noted in their own Masses.
- *Hanc igitur*: the common form. The Canon's proper *Hanc igitur* heads on
  printed p. 305 (PDF 386, located) are for Easter and Pentecost only, and the
  formulary directs none.
- Last Gospel: John 1:1-14. RGMR 509 (printed p. XXXV, PDF 33, located): *Pro
  ultimo Evangelio, in quavis Missa, regulariter sumitur initium Evangelii
  secundum Ioannem*; none of the omission cases of RGMR 510 applies (510 b
  concerns only the third Mass of Christmas).

**Dated official witnesses.** Ordos of institutes that celebrate with the 1962
books were fetched live for this date on 2026-12-16 (16:59 UTC) and held only
in this run's scratch area. No registered artifact for 1 January 2027 exists
for the 1962 family in the source library. Their SHA-256 values are recorded
so that research can register what the study cites.

- ICRSP France, *Ordo*, <https://icrspfrance.fr/ordo.php?d=2027-01-01>,
  125,341 bytes, SHA-256
  `5809d86c2597298815faa98dfd22103a651ef14ff9c0131e65e691a02e6713f5`: *vendredi
  1 janvier 2027*, *Octave de la Nativité de N.-S. Jésus-Christ*, *Temps de la
  Nativité*, first class, white; Gloria and Credo marked, *Or. pro Papa* marked
  absent; *Préface : & Comm. Nativ*; *Messe propre (Puer natus est)*. It adds
  a New Year's note (*Chant du Veni Creator*, an indulgenced devotion), which is
  not a text of the Mass and is excluded from the inventory.
- FSSP France, *Ordo du mois*, <https://www.fssp.fr/ordo-du-mois/>, 172,554
  bytes, SHA-256
  `79d226022b3aa2071d648aacabb2f241418adf64d8047adbfaf0c3fc78ed3a21`: its
  January 2027 list reads *Vendredi 1 janvier*, *octave de la nativité de
  Notre-Seigneur (1ère classe, Blanc)*, and *Dimanche 3 janvier*, *fête du
  Saint Nom de Jésus*. One line per day; its silence on other points is not
  read as evidence.
- FSSPX Ordo, texts API
  <https://ordo.fsspx.org/api/v1/calendar/2027/1/1/texts>, 5,827 bytes,
  SHA-256 `acb13e401667be8bef8a5f1d59fea33fc8c00426d5decae12dc42e2725fbb343`:
  celebration *Octave de la Nativité*, rank 1, `albus`, season `nativitatis`,
  no commemoration; Mass items Introit (Is 9, 6), Collect, Epistle (Tt 2,
  11-15), Gradual, Alleluia (He 1, 1-2), Gospel (Lc 2, 21), Offertory (Ps 88,
  12 et 15), Secret, a Preface item rendering the Preface of the Nativity,
  Communion (Ps 97, 3) and Postcommunion. Its Gradual citation reads *Ps 97, 3
  et 2* where the Missal prints *Ps. 97, 3-4 et 2*; the Missal controls.
  `ofPrecept = false` as served for its territory.

Computation, the printed calendar and rubrics, and the three witnesses agree on
the identity, the first class and the white colour; the ICRSP entry agrees with
the rubrics on the Gloria, Credo, Preface and *Communicantes* of the Nativity
and the absence of the *Oratio pro Papa*. No witness contradicts the rubrics,
and nothing fails closed.

## Appointed proper

Loci are the printed page and marginal number of the controlling edition, read
on page images (pp. 33-34 at 200 dpi, the Introit and the three orations again
at 400 dpi; the Preface and Canon pages at 200 dpi). Psalms are cited in the
Missal's Vulgate numbering, with the Hebrew number in parentheses, from the
repository's concordance
`artifact.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581.psalm-numbering-ee3c7757`
(TSV SHA-256 `535761886df2…` recomputed and matched). Vulgate Ps 97 is Hebrew
98 with the same verse numbers. Vulgate Ps 88:12 and 88:15 are Hebrew 89:12 and
89:15, which English Bibles that follow the Hebrew number 89:11 and 89:14.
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

The orations and chants are given above as read on the page images; research
collates every element word for word, with conclusions and orthography, and
writes `propers/retrieved.txt` and `propers/verified.md`. The formulary prints
no Sequence, prophecy, proper *Hanc igitur*, *Oratio super populum*, blessing,
commemoration or alternative reading active on this date. The *Communicantes*
is included as its own element because the formulary itself directs it and
its words name the Virgin's childbearing; the Preface likewise.

Two placements in the same Missal bear on the inventory and are recorded for
research, which verifies them on the page images (both located on the text
layer only): the Introit, Gradual, Offertory and Communion carry the same
citations and incipits as the third Mass of Christmas (*Ad tertiam Missam*,
printed pp. 20-22, PDF 101-103), whose Epistle is Heb 1:1-12, the source of this
Mass's Alleluia verse; and this Mass's Epistle, Tit 2:11-15, is the Epistle of
the first Mass of Christmas (*Ad primam Missam*, printed p. 17, PDF 98). These
are observations about the book, not a claim about why the texts were set
together.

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
  Clementine does not carry. The title corresponds to the Greek Septuagint's
  "angel of great counsel" at this verse; the registered Swete and Brenton
  editions are the route to confirm the Greek reading at its locus before any
  study relies on it. The psalm verse is Ps 97:1a without the title *Psalmus
  ipsi David* and without 1b.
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
`…ordo-missae-credo` and `…ordo-missae-conclusio`, which research re-reads
where the study relies on them; they were not opened in this stage.

| Place | Text and appointment | Status and source |
|---|---|---|
| Prayers at the foot of the altar | Ps 42 *Iudica me* through *Oramus te* | Said: RGMR 425 (PDF 29, located) omits *Iudica* only in Passiontide and in Requiem Masses. |
| Introit doxology; Kyrie | *Gloria Patri*; ninefold Kyrie | RGMR 427-428, 430 (PDF 29, located). |
| After the Kyrie | *Gloria in excelsis* | Said: RGMR 431 a. No chant setting is chosen. |
| Before and after the Gospel | *Munda cor meum*, Gospel dialogue; homily | RGMR 471, 474 (PDF 31, located). |
| After the Gospel or homily | *Credo* | Said: RGMR 475 b and d; printed cue after no. 231. |
| After the Secret | Preface of the Nativity, then *Sanctus* | Element 9 above. |
| Canon | *Te igitur* through the doxology | The one Roman Canon, said secretly (RGMR 500, located), with the proper *Communicantes* (element 10) and the common *Hanc igitur*. |
| Conclusion | *Ite, missa est*, *Placeat*, blessing, last Gospel Jn 1:1-14 | RGMR 507-509 (PDF 33, located). |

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
- **Latin, the seven scriptural chants and readings.** The ledger has no row
  for the Introit, Epistle, Gradual, Alleluia, Gospel, Offertory or Communion.
  The tracked Pustet 1862 text artifact (file SHA-256 recomputed and matched,
  `f34bc7cf…`) carries all seven under *In Circumcisione Domini et Octava
  Nativitatis*, *Statio ad sanctam Mariam trans Tiberim*, text-layer lines
  16573-16677 (located, OCR-damaged; the 1862 abbreviates citations and
  conclusions). Research must collate them word for word against the 1862 page
  images (remote; leaf = printed page + 85 in that book's main body, per
  `guidance/propers-for-agents.md`) or against the Mame 1922
  (`edition.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam`)
  and record the basis it relies on.
- **Latin, the Preface and Communicantes.** The Preface of the Nativity is
  carried in Latin by the registered Cummiskey 1861 `praefationes-la`
  (public-domain; Nativity row at printed pp. xxix-xxx) and by the Mame 1922
  Ordinary artifact `…coldrev-1962-ordinary-exact-latin`; the Nativity
  *Communicantes* by the project projection
  `artifact.triptych.roman-1962-ordinary-editorial-projection.editorial-projection-2026-10-19.proper-communicantes-four-heads-20261026-1e80c25b`
  (1962 no. 1093 against Mame printed p. 329). Research names the witness for
  each form the study prints, or gives it by incipit and locus.
- **English, the orations.** The Lasance *New Roman Missal*, Benziger revision
  of 1945 (`edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945`;
  rights holding in `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`).
  `src/sources/inventories/roman-1962-proper-translations-v1.toml` has the
  Postcommunion from Lasance's own 1 January page (printed p. 169, IA leaf 169),
  the Secret by reuse of the identical Septuagesima Secret (printed p. 205), and
  the Collect by reuse of the Saturday Mass of Our Lady (printed p. 1403) under a
  one-semicolon receiving relation; the Collect row records that the own
  1 January source was earlier refused. Research reads Lasance's own pages for
  1 January before relying on either reuse. The Cummiskey 1861 English
  (`passage.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861.in-octava-nativitatis`,
  printed pp. 88-89 under the heading *THE CIRCUMCISION*) is a second
  public-domain English for the three orations. These are those books' own
  English under their attribution, not an approved liturgical translation.
- **English, the Preface.** Cummiskey 1861 `praefationes-en` (public-domain),
  Nativity Preface at printed pp. xxix-xxx; the book's heading for it also
  names other days, which is that book's rubric and not the 1962 rule.
- **English, the scriptural elements.** The Douay-Rheims (Challoner) as
  registered (`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`,
  with `…american-1899-ebible`). The Douay can carry the Gospel and, with the
  Missal's cuts marked, the Epistle, Gradual, Alleluia, Offertory and
  Communion. It cannot carry the Introit antiphon (*Puer*, *imperium*, *magni
  consilii Angelus*) or the Epistle's liturgical close. English must never be
  composed to fill those differences: use a registered hand-missal English of
  the chant under its own attribution once research registers and checks it,
  or give the Latin with a description.

No source was registered or retained in this stage. The existing library was
read first; everything fetched was a registered artifact matched to its
registered hash or a live response whose identity and hash are written above.
The formulary is printed in this family's own Missal and is local to this leaf.
No liturgical owner is imported, so no shared-formulary Makefile dependency is
declared.

## Source plan for research

Registered works located in the library that bear on the appointed passages
(leads; none was read for content in this stage, and every locus below is a
lead to confirm):

- Lk 2:21 (Gospel): Ambrose, *Expositio evangelii secundum Lucam* (book II);
  Origen, *Homiliae in Lucam* (the homily on Lk 2:21-24) and *Fragmenta in
  Lucam*; Cyril of Alexandria, *Commentary on Luke*; Bede, *In Lucae evangelium
  expositio* and *Homiliae evangelii* (the homily for the octave of Christmas);
  Bernard of Clairvaux, sermons *In Circumcisione Domini* (in the registered
  English *Sermons of St Bernard on Advent and Christmas* and *Sermons for the
  Seasons*, vol. 1); Thomas Aquinas, *Catena aurea in Lucam* (cap. 2) and *Summa
  theologiae* III q. 37 (the circumcision and the giving of the name); Cornelius
  a Lapide on Luke.
- Is 9:6 (Introit): Jerome and Cyril of Alexandria, *Commentarii in Isaiam*;
  Thomas Aquinas, *Expositio super Isaiam ad litteram*; the Septuagint (Swete;
  Brenton) for *magni consilii Angelus*.
- Ps 97 (Introit verse, Gradual, Communion) and Ps 88 (Offertory): Augustine,
  *Enarrationes in Psalmos*; Cassiodorus, *Expositio psalmorum*; Hilary,
  *Tractatus super psalmos*, where it reaches these psalms.
- Tit 2:11-15 (Epistle): John Chrysostom, *Homilies on Titus*; Jerome,
  *Commentarius in epistolam ad Titum*; Thomas Aquinas, *Super Titum*.
- Heb 1:1-2 (Alleluia): John Chrysostom, *Homilies on Hebrews*; Thomas Aquinas,
  *Super Hebraeos*.
- Collect, Postcommunion and *Communicantes* (the Virgin's fruitful virginity
  and her intercession): Leo the Great, *Sermones* (Christmas sermons), and
  Ephrem, *Hymni de nativitate*, as doctrinal illumination, not exegesis.
- Liturgical commentators: Guéranger, *The Liturgical Year*; Schuster, *The
  Sacramentary* (1924 English, vol. 1); Rupert of Deutz, *De divinis officiis*;
  Honorius, *Gemma animae*; Sicard, *Mitrale*; Durandus, *Rationale*; Amalarius,
  *Liber officialis*. Their Mass is the Circumcision and octave; each is
  compared element by element with this formulary, as
  `guidance/liturgy/propers-three-documents.md` requires.
  `tools/commentary-work-index formulary --calendar roman-1962 --mass
  octava-nativitatis-domini` lists no commentator locus for this mass (negative
  result: 40 loci compared, none matched), so any commentator's treatment of
  this Mass must be found and checked at its locus by research.

Standing of every carrying author is checked against
`src/sources/inventories/author-standing-v1.toml`.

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
- No registered dated Ordo passage exists for 1 January 2027 in the 1962
  family.

## Remaining verification for research

- Collate every element word for word against the 1962 page images at 200 and
  400 dpi, with conclusions and orthography, including the Preface (PDF 365) and
  the *Communicantes* (PDF 385); write `propers/retrieved.txt` and
  `propers/verified.md`.
- Collate the seven scriptural elements against a public-domain witness (Pustet
  1862 page images or Mame 1922) and record the publication basis.
- Read Lasance's own 1 January pages and the Cummiskey 1861 orations before
  using any English; register and check a hand-missal English of the Introit
  antiphon if the study prints one, otherwise give Latin with a description.
- Confirm on page images the shared chants of the third Mass of Christmas and
  the shared Epistle of the first Mass (located only).
- Register a dated Ordo passage for 1 January 2027 if the study cites one.
- Read each appointed passage in its literary context: Is 9:1-7 (Vulgate
  numbering) with the Greek title of 9:6; Ps 97 whole; Ps 88 whole (the oath to
  David that frames verses 12 and 15); Tit 2 whole with 3:4-7; Heb 1 whole; Lk
  1:26-38 (the name given before conception, which Lk 2:21 recalls) and Lk
  2:1-40 (the infancy narrative around the eighth day); Gen 17:9-14 and Lev 12:3
  for the law of the eighth day that the Gospel presupposes.
- Settle the textual difficulty the interpretations will turn on before
  drafting, and follow the principal witnesses' reasoning through it at their
  loci, without importing it as a whole-Mass claim of compositional intent.
- Generate `research/chronology.toml` from the loci and inspect the
  chronology sources the rows cite.
- Bind the controlling sources in `research/source-bindings.toml` and declare
  the external owners in `research/review-dependencies.toml`. The authorities
  adopted here are the 1962 facsimile artifact and its passage records, the
  AAS 52 (1960) checked text, the facsimile-rights inventory, the Latin
  provenance and translations ledgers, the Pustet 1862 text artifact, the Mame
  1922 edition, the Cummiskey 1861 orations and Preface records, the
  *Communicantes* projection, the Lasance edition with its rights inventory, the
  Clementine and Douay-Rheims editions and the psalm concordance, and, as
  computation inputs, `src/sources/calendars/roman-1962/propers.yaml` and
  `rubrics.yaml`.
- Keep `carrying_authors` in `proper-components.toml` in agreement with
  `research/interpretations.md`, and keep machine paths and scratch locations
  out of tracked records.
