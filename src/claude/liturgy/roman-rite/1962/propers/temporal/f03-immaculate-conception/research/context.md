# Celebration context and complete appointed inventory

Resolved 30 November 2026 for the `proper-study` v20 production of the Claude
1962 leaf, run `fd80daa91a9048d8`, seeded at commit
`cc06de1d42c21f6cf9c78949b33d20e037855bd8`. The production-plan entry of
2026-11-30 in `guidance/liturgy/propers-production-plan.md` authorizes provider
`claude` for this one identity, for Tuesday 8 December 2026, as an independent
production; it does not open any other identity and does not authorize
publication to main. The plan's *Reference-only publication scope* states that
no reference-only target is authorized, so this production runs in the ordinary
`complete` publication mode (`appointed_text_completeness = "complete"`,
canonical label *Full PDF*).

`ARGS.research_handoff` is `none`. The other provider's leaf for this identity,
its outputs, release records and workflow records were not opened, nor was any
postconciliar record; no postconciliar calendar row or formulary is evidence
here. The Claude All Saints context record was read only as a model of this
record's shape; none of its findings is relied on. This record settles what is
studied. It holds no study prose, spoken text, timing claim or review verdict.
The research stage collates the sources and may correct it from evidence.

## Identity, governing books and territory

- Canonical identity:
  `liturgy/roman-rite/1962/propers/temporal/f03-immaculate-conception`, catalog
  ID `F03` in `guidance/liturgy/roman-1962-propers.md` (the `F` series of
  general-calendar feasts without a temporal ordinal), calendar family
  `roman-1962`. `tools/check-proper-identity --document` passes for the leaf.
  The finding-aid mass index `src/sources/calendars/roman-1962/propers.yaml`
  carries the formulary as `conceptione-immaculata-beatae-mariae-virginis`,
  `registry: 'F03'`, date `12-08`, rank `I`, kind `marian`. It is a lead, never
  the source of record for wording.
- Governing edition: *Missale Romanum*, editio typica, Typis Polyglottis
  Vaticanis 1962 (`edition.catholic-church.missale-romanum.vatican-typica-1962`),
  controlled on the page images of
  `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
  The copy read in this stage was fetched from the registered source URL on
  2026-11-30 and matched the registered SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a` and
  82,815,941 bytes before any page was read. The formulary (PDF pp. 518-519)
  was read on page images at 200 dpi, and its orations, chants and rubrics again
  at 400 dpi. The commemoration's page (PDF 506), the Preface (PDF 375), the
  December *Calendarium* (PDF 54) and RG pages XVII-XVIII (PDF 15-16) were read
  on 200-dpi page images. Loci marked "located" were found on the facsimile's
  text layer and not re-read on an image; the text layer otherwise served only
  to find pages.
- Printed place, heading and rank. The feast stands in the **Sanctorale**,
  under the running head *Festa decembris*. Printed p. 436 (PDF 517) ends the
  formulary of St Ambrose (7 December). Printed p. 437 (PDF 518) opens with a
  full-width engraving (captions *EX MORTE FILII TUI PRAEVISA* and *EAM AB OMNI
  LABE PRAESERVASTI*, the Collect's words), then *Die 8 decembris* / *IN
  CONCEPTIONE IMMACULATA BEATAE MARIAE VIRGINIS* / *I classis*. The formulary
  runs to the foot of printed p. 438 (PDF 519), running head *Festa decembris
  (8)*, marginal nos. 1872-1883, whole and legible. Printed p. 439 (PDF 520)
  begins St Melchiades (10 December). No vigil is printed.
- Governing books within that edition, read or located where cited below: the
  *Calendarium*; the *Rubricae generales* (part I of the 1960 code as printed,
  cited RG); the *Rubricae generales Missalis romani* (part III, cited RGMR);
  the *Ordo Missae*; the *Praefationes*; the *Tabula orationum* that follows the
  Proper of Time (the source of the commemoration); the Sanctorale.
- Territory: the universal 1962 General Roman Calendar. No diocese, nation,
  church titular, religious institute or other particular calendar was supplied,
  so no local overlay is computed. Where the feast is also a particular patronal
  feast (RG 91 row 12), the Mass is the same and the rank is already first class;
  whether such a title, a holy-day obligation, or a particular Ordo's extra
  observance applies is a territorial fact not computed here.
- Language: Latin governs. Every English route below is a historical study aid,
  not an approved vernacular liturgical text.
- Cycle: the 1962 Missal appoints the readings with the formulary and has no
  Lectionary cycle. No A/B/C or I/II value exists. The requested identity and
  the formulary appointed on the requested date are the same; the Advent feria
  that the feast impedes enters only as a commemoration (below).
- Season: Advent (*tempus Adventus*, RG 71, from First Vespers of the First
  Sunday of Advent, 29 November 2026). The feast's colour is white (RG 120 b),
  not the season's violet.
- Other years. The fixed-date feast keeps this identity every year. When 8
  December falls on a Sunday of Advent the feast (RG 91 row 4) outranks the
  Sunday (row 6) and the Sunday is commemorated; that does not arise in 2026
  and is outside this study.
- Homily audience for the later homily stage: adult parish assembly
  (`ARGS.audience`). The homily is authored preaching and adds no text to this
  inventory.

## Occurrence on Tuesday 8 December 2026

**The date.** 1 January 2026 is a Thursday, so the dominical letter is D, the
First Sunday of Advent is 29 November, the Second is 6 December, and 8 December
2026 is the Tuesday after the Second Sunday of Advent. The *Calendarium* for
December (printed p. LII, PDF 54, read) gives at VI Idus (letter f, 8 December)
*IN CONCEPTIONE IMMACULATA B. MARIAE VIRG., I classis*. `tools/tpt calendar-days
day --calendar roman-1962 --date 2026-12-08` returns the feast and states that a
feria on this date takes `advent-2`, the Second Sunday of Advent, nothing
unresolved. The Advent Ember Days of 2026 follow the Third Sunday (16, 18 and 19
December), so no Ember feria falls on this date.

**Precedence (computation is a finding aid; every locus was read).**
`tools/tpt calendar-rubrics day --calendar roman-1962 --date 2026-12-08` gives
the winner `conceptione-immaculata-beatae-mariae-virginis` (RG 91 row 4), the
Advent feria commemorated as privileged (RG 109 e) in every Mass, low and sung
non-conventual alike, settled, with `advent-2` as the source of the
commemorated orations. The loci:

- RG 91, table of precedence, printed p. XVII (PDF 15, read): row 4, *Festa
  Immaculatae Conceptionis et Assumptionis B. Mariae Virg.*, among the
  first-class days; row 25, *Feriae Adventus usque ad diem 16 decembris
  inclusive, exceptis feriis Quatuor Temporum*, among the third-class days.
- RG 25 b (printed p. XIII, PDF 11, located): the Advent ferias to 16 December
  are third class, yield to third-class feasts, and *si impediuntur,
  commemorari debent*.
- RG 108 and 109 e (printed p. XVIII, PDF 16, read): the commemoration of a
  feria of Advent is privileged, and privileged commemorations are made *in
  omnibus Missis*. RG 111 a (same page, read) admits on a first-class day, and
  in sung non-conventual Masses, no commemoration *praeter unam privilegiatam*;
  RGMR 434 a (printed p. XXXI, PDF 29, located) states the same for the Mass.
  RG 113 (p. XIX, PDF 17, located) puts the commemoration *de Tempore* first.
- RG 112 d (p. XIX, located): a Mass of Our Lady excludes another oration
  imploring her intercession, but not a Sunday or ferial oration; the Advent
  orations below do not invoke her, so nothing is excluded.
- RGMR 299 (printed p. XXII, PDF 20, located): on the Advent ferias outside the
  Ember Days *dicitur Missa dominicae praecedentis*, so the feria's orations are
  the Second Sunday's. The feast's own page makes this concrete: after its
  Collect, Secret and Postcommunion it prints *Et fit commemoratio feriae 425.*
  Printed p. 425 (PDF 506, page image read; the page prints no folio and lies
  between pp. 424 and 426) is the *Tabula orationum*, whose section *HEBDOMADA
  II ADVENTUS* gives the Oratio no. 1782, Secreta no. 1783 and Postcommunio
  no. 1784. Their wording agrees with the Second Sunday's own orations, nos. 12,
  18 and 20, printed pp. 3-4 (PDF 84-85, located).
- RGMR 436-437 (PDF 29, located): the Mass's own oration under its own
  conclusion, the commemoration *sub altera conclusione*. RGMR 480-481 and 505
  (PDF 32-33, located): as many Secrets and Postcommunions as orations at the
  beginning, in the same order and with the same conclusions.
- RGMR 289 (PDF 20, located), the conventual Mass said without the feria's
  commemoration, concerns fourth-class ferias only and does not reach this day.

The result is one branch: in every Mass of the day, sung or low, conventual or
not, the feast's formulary with the Advent feria's Collect, Secret and
Postcommunion (nos. 1782-1784) after the feast's own, each under its own
conclusion. There is no low-versus-sung difference in the orations.

**Orations excluded on this date** (RGMR, printed pp. XXXII-XXXIII, PDF 30-31,
located): RGMR 457 d forbids the *oratio imperata* on all first- and
second-class days, and RGMR 461 admits the *oratio votiva ad libitum* only on
fourth-class days; the ceiling of RGMR 434 a leaves no room for a third
oration. RGMR 449 (coronation and anniversaries of the Pope and of the diocesan
bishop) and RGMR 451 (*pro seipso sacerdote*) except only rows 1, 2, 3 and 8 of
the table, and this feast is row 4. They arise only on those anniversaries,
which are local and personal facts not computed here; the dated witnesses
below that mention it direct no *Oratio pro Papa*. A study must not present
either as part of the day's Mass.

**No substitute Mass and no alternative forms on this date.** Three printed
alternatives in the formulary are inactive on 8 December 2026: the Tract
*Fundamenta eius*, no. 1877 (Ps 86:1-2, 3, 5), is headed *In Missis votivis post
Septuagesimam*; the paschal Alleluia, no. 1878, replaces the Gradual only
*Tempore paschali*; the rubric after the Gospel omits the Offertory's *alleluia*
only *In Missis votivis post Septuagesimam*. The Secret prints *in
solemnitate (commemoratione)*: the parenthesis serves the Mass when the feast
is only commemorated, which is not this day's case, so *solemnitate* is said.
Masses of the dead and particular-calendar Masses are not considered.

**Colour, Gloria, Credo, Offertory Alleluia, Preface and last Gospel:**

- White: RG 120 b (printed p. XIX, PDF 17, located), feasts of the Blessed
  Virgin Mary.
- Gloria: RGMR 431 a (p. XXXI, PDF 29, located), the Mass of a day with the
  *Te Deum* at Matins; RGMR 432 b does not apply, since violet is not used.
- Credo: RGMR 475 b (p. XXXIII, PDF 31, located), *in festis I classis*;
  printed cue *Credo.* after the Gospel (p. 438, read). RGMR 476 e: a
  commemoration does not itself bring the Creed.
- Offertory *alleluia*: RGMR 478 (PDF 31, located) keeps an *Alleluia* printed
  at the end of an Offertory antiphon outside paschal time, except from
  Septuagesima to Easter. It is said.
- Preface: the formulary prints, after the Secret, *Praefatio de beata Maria
  Virgine Et te in Conceptione immaculata.* (p. 438, read at 200 and 400 dpi).
  RGMR 495 (p. XXXIV, PDF 32, located) appoints that Preface *in Missis festivis
  et votivis beatae Mariae Virginis*. The text is *Praefationes sine cantu*,
  *Praefatio de beata Maria Virgine*, printed p. 294, no. 1083 (PDF 375, page
  image read), whose rubric directs *In Missis vero de Conceptione immaculata
  dicitur: Et te in Conceptione immaculata.* RGMR 483: the commemoration brings
  no Preface of its own. Advent has no Preface *de Tempore* on a feria (RGMR
  494 b reaches only the Sundays). The Preface is therefore settled; there is no
  candidate to weigh. The notated tone elsewhere in the Missal was not read.
- Last Gospel: John 1:1-14. RGMR 509 (printed p. XXXV, PDF 33, located): *Pro
  ultimo Evangelio, in quavis Missa, regulariter sumitur initium Evangelii
  secundum Ioannem*, with only the Palm Sunday exception; none of the omission
  cases of RGMR 510 applies.

**Dated official witnesses.** Ordos of institutes that celebrate with the 1962
books were fetched live for this date on 2026-11-30 (22:19 UTC) and held only in
this run's scratch area. No registered artifact for 8 December 2026 exists in
the source library (the registered ICRSP and FSSP France records of 2026-11-29
are passages for 6 December). Their SHA-256 values are recorded so that research
can register what the study cites.

- ICRSP France, *Ordo*, <https://icrspfrance.fr/ordo.php?d=2026-12-08>,
  119,812 bytes, SHA-256
  `64b2e937d0084829dcb67cfa74ed8a79f3c7a0b5b32a39b7cc6feadd3ef0a643`: *mardi 8
  décembre 2026*, Advent, first class, white; *Patronne principale de
  l'Institut* (a particular title of that institute, not computed here);
  Gloria and Credo marked, *Or. pro Papa* marked absent; *Préface de la T. Ste
  Vierge (Et te in Conceptione immaculata)*; *Mém. de la férie*. No last-Gospel
  line.
- FSSP France, *Ordo du mois*, <https://www.fssp.fr/ordo-du-mois/>, 165,313
  bytes, SHA-256
  `b479ed137ef422271539dce5330c9ba4b009215000b7dcb51847aee08d06cb69`: its
  December list reads *Mardi 8 décembre*, *Immaculée Conception de la Vierge
  Marie (1ère classe, Blanc)*. One line per day; its silence on the
  commemoration is not read as evidence.
- FSSPX Ordo, texts API
  <https://ordo.fsspx.org/api/v1/calendar/2026/12/8/texts>, 10,020 bytes,
  SHA-256 `87194c681dc369dd0832a388299f4b91ae28b8b6eac2e5fba66737b717468815`:
  celebration *Immaculée Conception*, rank 1, `albus`, season `adventus`;
  commemoration *Mardi après le 2e dimanche de l'Avent*, rank 3, `violaceus`;
  the Collect, Secret and Postcommunion each followed by a *Mémoire* whose
  French renders *Excita, Domine, corda nostra*, *Placare* and *Repleti cibo*;
  a Preface item rendering the Preface of the Blessed Virgin with *en la
  Conception immaculée*; `ofPrecept = false` as served. Its Introit, Lesson,
  Gradual, Alleluia, Gospel and Offertory items cite Is 61:10 with Ps 29:2,
  Prov 8:22-35, Jdt 13:23 with 15:10, Cant 4:7, Lk 1:26-28 and Lk 1:28; its
  Communion item carries no citation. The day page <https://ordo.fsspx.org/day/2026-12-08> returned an
  18-byte redirect body and was not used.

Computation, the printed calendar and rubrics, and the three witnesses agree on
the identity, the first class and the white colour; the ICRSP and FSSPX
entries agree with the rubrics on the feria's commemoration and the Preface of
the Blessed Virgin, and the ICRSP entry on the Gloria and Credo. No witness
contradicts the rubrics, and nothing fails closed.

## Appointed proper

Loci are the printed page and marginal number of the controlling edition, read
on page images (pp. 437-438 at 200 and 400 dpi; p. 425 at 200 and 400 dpi; p.
294 at 200 dpi). Psalms are cited in the Missal's Vulgate numbering, with the
Hebrew number in parentheses, from the repository's concordance
`artifact.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581.psalm-numbering-ee3c7757`
(TSV SHA-256 `535761886df2…` recomputed and matched). Vulgate Ps 29:2 is
Hebrew 30:2, which English Bibles that follow the Hebrew number 30:1; Vulgate
Ps 86 is Hebrew 87 with the same verse numbers. Judith is cited in the
Vulgate's numbering, which the Missal prints; Greek-division editions of Judith
are a different text, not a renumbering (`guidance/versification.md`), so no
concordance number is supplied. "Said" means said in every Mass of 8 December
2026. The keys are the proposed `proper-components.toml` element keys (schema
2, fourteen elements); the manifest does not exist yet and must adopt them or
record a reason.

| Order and key | Element and printed locus | Liturgical place, extent and status |
|---|---|---|
| 1 `introit` | *Ant. ad Introitum*, *Isai. 61, 10*; verse *Ps. 29, 2* (30:2); p. 437, no. 1872 | Said. Antiphon *Gaudens gaudebo in Domino, et exsultabit anima mea in Deo meo: quia induit me vestimentis salutis: et indumento iustitiae circumdedit me, quasi sponsam ornatam monilibus suis.*; verse *Exaltabo te, Domine, quoniam suscepisti me: nec delectasti inimicos meos super me.*; cue *V. Gloria Patri.*; repetition (RGMR 427). No Alleluia outside paschal time (RGMR 429). |
| 2 `collect` | *Oratio* *Deus, qui per immaculatam Virginis Conceptionem dignum Filio tuo habitaculum praeparasti*; p. 437, no. 1873 | Said, first oration, under its own conclusion (RGMR 436); printed cue *Per eundem Dominum.* (RG 115 b). Followed by *Et fit commemoratio feriae 425.* |
| 3 `commemoration-collect` | Collect of the Second Week of Advent, *Excita, Domine, corda nostra ad praeparandas Unigeniti tui vias*; *Tabula orationum*, *Hebdomada II Adventus*, p. 425, no. 1782 (PDF 506); the same text as the Second Sunday's no. 12, p. 3 | Said after the Collect, under its own conclusion (RG 109 e, 111 a, 113; RGMR 437 a); printed conclusion *Qui tecum vivit et regnat in unitate.* (RG 115 c). The feria's other texts are not said. |
| 4 `lesson` | *Lectio libri Sapientiae.*, *Prov. 8, 22-35*; pp. 437-438, no. 1874 | Said in the place of the Epistle (RGMR 466). Opens *Dominus possedit me in initio viarum suarum*; ends *et hauriet salutem a Domino.* The heading names the sapiential book family, while the citation is Proverbs. No shorter form. |
| 5 `gradual` | *Graduale* *Iudith 13, 23*; verse *Ibid. 15, 10*; p. 438, no. 1875 | Said (RGMR 469). Respond *Benedicta es tu, Virgo Maria, a Domino Deo excelso, prae omnibus mulieribus super terram.*; verse *Tu gloria Ierusalem, tu laetitia Israel, tu honorificentia populi nostri.* |
| 6 `alleluia` | *Alleluia, alleluia*, verse *Cant. 4, 7*; p. 438, no. 1876 | Said. Verse *Tota pulchra es, Maria: et macula originalis non est in te.*, then *Alleluia.* The Tract no. 1877 and paschal Alleluia no. 1878 printed after it are inactive (above). No Sequence. |
| 7 `gospel` | *Sequentia sancti Evangelii secundum Lucam*, *Luc. 1, 26-28*; p. 438, no. 1879 | Said. Opens *In illo tempore: Missus est Angelus Gabriel a Deo*; ends *benedicta tu in mulieribus.* (verse 28 whole). Printed cue *Credo.* follows. |
| 8 `offertory` | *Ant. ad Offertorium* *Luc. 1, 28*; p. 438, no. 1880 | Said, with its *alleluia* (RGMR 478). *Ave, Maria, gratia plena: Dominus tecum: benedicta tu in mulieribus, alleluia.* |
| 9 `secret` | *Secreta* *Salutarem hostiam, quam in solemnitate (commemoratione) immaculatae Conceptionis*; p. 438, no. 1881 | Said secretly, first Secret (RGMR 480-481), with *solemnitate* (above); printed cue *Per Dominum.* Followed by *Et fit commemoratio feriae 425.* and the Preface direction. |
| 10 `commemoration-secret` | Secret of the Second Week of Advent, *Placare, quaesumus, Domine, humilitatis nostrae precibus et hostiis*; p. 425, no. 1783; the same text as the Second Sunday's no. 18, p. 4 | Said after the Secret, in the same order and under its own conclusion (RGMR 480-481); printed cue *Per Dominum nostrum.* The conclusion of this last Secret is said aloud from *Per omnia saecula saeculorum*. |
| 11 `preface` | *Praefatio de beata Maria Virgine*, with *Et te in Conceptione immaculata*; p. 294, no. 1083 (PDF 375) | Said or sung, directed by the formulary (p. 438) and RGMR 495. The insertion replaces the printed *Et te in \*\*\** of the common text. |
| 12 `communion` | *Antiphona ad Communionem*, no printed citation; p. 438, no. 1882 | Said (RGMR 504). *Gloriosa dicta sunt de te, Maria: quia fecit tibi magna qui potens est.* A printing blemish stands before *de*; it is not a letter. |
| 13 `postcommunion` | *Postcommunio* *Sacramenta quae sumpsimus, Domine Deus noster*; p. 438, no. 1883 | Said, first Postcommunion (RGMR 505); printed cue *Per Dominum nostrum.* Followed by *Et fit commemoratio feriae 425.* |
| 14 `commemoration-postcommunion` | Postcommunion of the Second Week of Advent, *Repleti cibo spiritualis alimoniae*; p. 425, no. 1784; the same text as the Second Sunday's no. 20, p. 4 | Said after the Postcommunion, under its own conclusion (RGMR 437 a, 505); printed cue *Per Dominum.* |

The orations and chants are given above as read on the page images; research
collates every element word for word, with conclusions and orthography, and
writes `propers/retrieved.txt` and `propers/verified.md`. The formulary prints
no Sequence, prophecy, proper *Communicantes* or *Hanc igitur* (RGMR 501),
*Oratio super populum* (RGMR 506 reaches only Lent and Passiontide ferias),
blessing or alternative reading active on this date. The commemoration comes
from the rubrics and the feast's own pointer to p. 425.

### Wording against the Clementine Vulgate

Compared against the tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`) through
`tools/tpt mass-propers show --calendar roman-1962 --mass
conceptione-immaculata-beatae-mariae-virginis --bible clementine-vulgate`, and
for the Communion by reading the tracked chapter files of Ps 86 and Lk 1. These
are textual observations about wording and boundary. No origin is asserted for
any form.

- **Introit.** Isa 61:10 is cut: the Missal omits *quasi sponsum decoratum
  corona, et* and keeps only the bride, *quasi sponsam ornatam monilibus suis*.
  The verse is Ps 29:2 as in the Clementine.
- **Lesson.** Prov 8:22-35 entire; on this comparison only orthography and
  pointing differ (*iam*, *abicere*, *cotidie*).
- **Gradual.** Jdt 13:23 is Ozias's blessing of Judith (*Benedicta es tu,
  filia, a Domino Deo excelso*). The Missal drops the narrative frame
  (*Porro Ozias princeps populi Israel dixit ad eam*) and reads *Virgo Maria*
  for *filia*. Jdt 15:10, the people's acclamation of Judith, is verbatim
  without its narrative frame.
- **Alleluia.** Cant 4:7 reads *Tota pulchra es, amica mea, et macula non est
  in te*; the Missal reads *Maria* for *amica mea* and adds *originalis*.
- **Gospel.** The liturgical opening *In illo tempore: Missus est* stands for
  *In mense autem sexto, missus est*; otherwise only orthography differs
  (*Ioseph*).
- **Offertory.** Lk 1:28 from *Ave*: the Missal adds *Maria* after *Ave*, which
  the Clementine verse lacks, omits the narrative *Et ingressus angelus ad eam
  dixit*, and adds *alleluia*.
- **Communion.** Uncited in the Missal. Its first clause is Ps 86:3 (*Gloriosa
  dicta sunt de te, civitas Dei*) with *Maria* for *civitas Dei*; its second is
  Lk 1:49 (*quia fecit mihi magna qui potens est*) with *tibi* for *mihi*. It is
  therefore a composed antiphon adapting two scriptural sentences, not a
  direct quotation; `tools/tpt proper-chronology loci` assigns it no scripture
  (below).

## Other text-bearing parts of this Mass

Fixed or rubrically appointed texts of the 1962 *Ordo Missae*, not proper text.
The study refers to them and does not reproduce the Ordinary. *Ordo Missae*
marginal numbers are those of the registered passage records
`…vatican-typica-1962.ordo-missae-ad-gradum`, `…ordo-missae-kyrie-gloria`,
`…ordo-missae-credo` and `…ordo-missae-conclusio`, which research re-reads where
the study relies on them; they were not opened in this stage.

| Place | Text and appointment | Status and source |
|---|---|---|
| Prayers at the foot of the altar | Ps 42 *Iudica me* through *Oramus te* | Said: RGMR 425 (PDF 29, located) omits *Iudica* only in Passiontide and in Requiem Masses. |
| Introit doxology; Kyrie | *Gloria Patri*; ninefold Kyrie | RGMR 427-428, 430 (PDF 29, located). |
| After the Kyrie | *Gloria in excelsis* | Said: RGMR 431 a. No chant setting is chosen. |
| Before and after the Gospel | *Munda cor meum*, Gospel dialogue; homily | RGMR 471, 474 (PDF 31, located). |
| After the Gospel or homily | *Credo* | Said: RGMR 475 b; printed cue after no. 1879. |
| After the Secrets | Preface of the Blessed Virgin, then *Sanctus* | Element 11 above. |
| Canon | *Te igitur* through the doxology | The one Roman Canon, said secretly (RGMR 500, located); no proper insertion (RGMR 501). |
| Conclusion | *Ite, missa est*, *Placeat*, blessing, last Gospel Jn 1:1-14 | RGMR 507-509 (PDF 33, located). |

No *Asperges* arises: it belongs to Sunday, and this is a Tuesday.

## Lawful study-text routes

The Latin rights basis follows
`src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`: the
1962 facsimile is a collation witness, and 17 U.S.C. 103(b) frees only
preexisting material, so each element needs a pre-1931 public-domain witness
collated with the 1962 page. Whether the 1862 Pustet printing carries this
formulary in the 1962 form was not checked in this stage; the registered route
for the feast's own texts is Mame 1922 (below), and research confirms or
excludes Pustet 1862 on its pages.

- **Latin, the feast's composed texts.** The Mame 1922 typical-edition printing
  (`edition.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam`,
  remote parent `…ia-scan-pdf-9873693a`, PDF 607-609 = printed 493-495 per the
  ledger) with the tracked checked derivative
  `…immaculate-conception-four-propers-la-checked-18084e74`, whose file matched
  its registered SHA-256 in this stage, and the project projection
  `artifact.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.immaculate-conception-four-propers-5f582ed9`
  (file hash matched). The Latin provenance ledger
  `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` has four
  rows for this mass (Collect, Secret, Communion, Postcommunion), verified
  against the 1962 passage
  `passage.catholic-church.missale-romanum.vatican-typica-1962.immaculate-conception-selected-feast-four-propers-word-collation-2026-10-20`.
  It has no row for the Introit, Lesson, Gradual, Alleluia, Gospel or
  Offertory, and no registered artifact for those six was found: research must
  collate them against Mame 1922 page images and record the basis it relies on.
  The Mame derivative's conclusions differ from the 1962 page read here (Mame
  Secret *Per Dominum nostrum.*, 1962 *Per Dominum.*; Mame Postcommunion *Per
  Dominum.*, 1962 *Per Dominum nostrum.*; Mame Collect *eumdem*); the ledger's
  evidence records all three. The registered records are re-read on the Mame
  page images, not trusted.
- **Latin, the commemoration.** The ledger has three `advent-2` rows (Collect,
  Secret, Postcommunion) on the public-domain Pustet 1862 text artifact
  `…pustet-ratisbon-1862.missale-romanum-1862-text-f34bc7cf` (printed pp. 4-5),
  verified against the 1962 Sunday passage
  `…vatican-typica-1962.temporal-advent-2-orations` (p. 3 no. 12; p. 4 nos. 18,
  20). This Mass takes them from p. 425, nos. 1782-1784; research must confirm
  on the images that p. 425 and pp. 3-4 agree word for word, conclusions
  included, and bind the locus the study cites.
- **Latin, the Preface.** The Preface of the Blessed Virgin is printed in the
  pre-1931 typical editions; whether a public-domain witness prints the
  *Et te in Conceptione immaculata* insertion was not checked here. Research
  names the witness for the form the study prints, or gives it by incipit and
  locus.
- **English, the orations.** The Lasance *New Roman Missal*, Benziger revision
  of 1945 (`edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945`;
  rights holding in `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`).
  `src/sources/inventories/roman-1962-proper-translations-v1.toml` has the
  feast's Collect at printed p. 851 and its Secret at pp. 851-854 (both IA leaf
  849, as the ledger states them) and its Communion
  and Postcommunion at p. 854 (leaf 852), and the `advent-2` Secret and
  Postcommunion at Lasance p. 109; the `advent-2` Collect row is from Lefebvre's
  *Daily Missal* 1925 (`edition.gaspar-lefebvre.daily-missal-with-vespers.saint-andre-lohmann-1925`,
  p. 339). These are those books' own English under their attribution, not an
  approved liturgical translation, and their surrounding rubrics are pre-1960.
- **English, the scriptural elements.** The Douay-Rheims (Challoner) as
  registered (`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`,
  with `…american-1899-ebible`). The Douay cannot carry the Missal's forms of
  the Introit (cut), the Gradual (*Virgo Maria*), the Alleluia (*Maria*,
  *originalis*), the Offertory (*Maria*, *alleluia*) or the Communion (composed).
  English must never be composed to fill those differences: use the Lasance
  English of the feast's chants (pp. 851-854, not yet registered for these six
  elements) under its own attribution once research registers and checks it,
  or give the Latin with a description.

No source was registered or retained in this stage. The existing library was
read first; everything fetched was a registered artifact matched to its
registered hash or a live response whose identity and hash are written above.
The formulary is printed in this family's own Missal and is local to this leaf;
the commemoration's orations are cited from their own 1962 loci. No liturgical
owner is imported, so no shared-formulary Makefile dependency is declared.

## Source plan for research

Registered works located in the library that bear on the appointed passages
and the feast (leads; none was read for content in this stage):
`work` directories for Athanasius, *Orationes contra Arianos* (Prov 8:22);
Ambrose, *Expositio evangelii secundum Lucam* (Lk 1:26-28); Bede, *Homiliae
evangelii* and *In Lucae evangelium expositio*; Bernard of Clairvaux,
*Homiliae super Missus est*, *Sermones super Cantica canticorum* and his
*Letters* (the letter to the canons of Lyons, Ep. 174 in the usual numbering,
is the lead for his objection to a feast of the Conception; if confirmed at its
locus it is a real disagreement the study must keep, not smooth); Thomas Aquinas
(*Summa theologiae* III q. 27, the lead for the same question in his teaching,
to be read at its articles);
John Duns Scotus, *Ordinatio* (preservative redemption; Blessed); Anselm of
Canterbury, *Cur Deus homo*; Bonaventure; Alphonsus Liguori, *Le glorie di
Maria*; Pius IX, *Ineffabilis Deus* (1854), doctrinal illumination, not
exegesis; and the liturgical commentators Guéranger, *The Liturgical Year*, and
Schuster, *The Sacramentary*. `tools/commentary-work-index formulary
--calendar roman-1962` lists no commentator locus for this mass or for
`advent-2` (negative result: 40 loci compared, none matched), so any
commentator's treatment of this Mass must be found and checked at its locus by
research. Standing of every carrying author is checked against
`src/sources/inventories/author-standing-v1.toml`.

## Shared records: observations for their owners

This stage owns no source, calendar, ledger or tool record, so these are
reported rather than repaired.

- `tools/tpt proper-chronology loci` classifies the Gospel (Lk 1:26-28) and the
  Offertory (Lk 1:28) as composition-only: the corpus dates no Annunciation
  event at these loci. It also gives Prov 8, Jdt 13 and 15 and Cant 4
  composition-only, Is 61:10 and Ps 29:2 dated, and the Communion no scripture.
  Whether the Communion's adapted Ps 86:3 and Lk 1:49 belong in the generated
  date table is for research and the chronology owner; they belong in the
  reception matrix as a material scriptural adaptation either way.
- `src/sources/calendars/roman-1962/propers.yaml` encodes the Introit as Isa
  61:10 entire, where the Missal omits its bridegroom clause; the other ranges
  agree with the page. Its notes call the commemoration pointer *Et fit
  commemoratio feriae 425* without saying that 425 is the printed page of the
  *Tabula orationum*.
- The Latin provenance ledger lacks rows for the feast's six scriptural chants
  and lessons, and the translations ledger lacks Lasance rows for them.
- No registered dated Ordo passage exists for 8 December 2026.
- `tools/tpt calendar-rubrics day` cites RGMR 299 for the feria's Mass; the
  feast's own pointer to p. 425 is the Missal's more specific direction for the
  commemoration in this Mass, and the tool does not report it.

## Remaining verification for research

- Collate every element word for word against the 1962 page images at 200 and
  400 dpi, with conclusions and orthography, including p. 425 against pp. 3-4;
  write `propers/retrieved.txt` and `propers/verified.md`.
- Collate the six scriptural elements against Mame 1922 and record the
  publication basis; confirm the Mame conclusions noted above; confirm that
  Pustet 1862 does not carry this formulary; name the Preface witness.
- Register and check the Lasance English of the six scriptural elements if the
  study prints it; otherwise give Latin with a description.
- Register a dated Ordo passage for 8 December 2026 if the study cites one.
- Read each appointed passage in its literary context: Isa 61 whole (with 62:1-5
  for the bride and bridegroom); Ps 29 whole; Prov 8 whole and its use in the
  Arian controversy; Jdt 13-15 (the narrative frames the Missal drops); Cant 4:1-8;
  Lk 1:26-38; Ps 86 and Lk 1:46-55 for the Communion's adaptations; and, for the
  commemoration, the Second Sunday of Advent's Mass only as the source of its
  orations.
- Settle the textual difficulty the interpretations will turn on before
  drafting. Verify the historical disagreement the leads above point to
  (Bernard, Aquinas; Scotus and later witnesses; the 1854 definition) at its
  loci, and keep what is confirmed in the records without importing it as a
  whole-Mass claim of compositional intent.
- Generate `research/chronology.toml` from the loci and inspect the
  chronology sources the rows cite.
- Bind the controlling sources in `research/source-bindings.toml` and declare
  the external owners in `research/review-dependencies.toml`. The authorities
  adopted here are the 1962 facsimile artifact and its passage records, the
  facsimile-rights inventory, the Latin provenance and translations ledgers,
  Mame 1922 and its derivative and projection, the Pustet 1862 text artifact
  (for the commemoration), the Lasance and Lefebvre editions with the Lasance
  rights inventory, the Clementine and Douay-Rheims editions and the psalm
  concordance, and, as computation inputs, `src/sources/calendars/roman-1962/propers.yaml`
  and `rubrics.yaml`.
- Keep `carrying_authors` in `proper-components.toml` in agreement with
  `research/interpretations.md`, and keep machine paths and scratch locations
  out of tracked records.
