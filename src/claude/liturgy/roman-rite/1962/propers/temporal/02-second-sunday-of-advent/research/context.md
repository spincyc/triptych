# Celebration context and complete appointed inventory

Resolved 29 November 2026 for the `proper-study` v20 production of the Claude
1962 leaf, run `4b0244162b1e2201`, seeded at commit
`8a0c44c6bba7ae69451f5f1f5453a0fe20556f72`. The production-plan entry of
2026-11-29 in `guidance/liturgy/propers-production-plan.md` (the prose
paragraph and the line "Authorized 2026-11-29: provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/02-second-sunday-of-advent`")
opens this one identity for this one provider, for Sunday 6 December 2026,
under the current three-document contract, as an independent Claude
production that is not a companion to or derivative of any other leaf. The
same entry authorizes publication of the accepted three-document set to main
once the branch is reconciled with main and the deploy gates pass locally
before the push; it opens nothing else. `ARGS.research_handoff` is `none`, so
no handoff was supplied. No other provider's leaf, review or release record
for any identity was opened, and no postconciliar record was used: the
postconciliar library records that share the key `advent-2` (among them the
Gelasian passages filed under
`src/sources/works/catholic-church/sacramentarium-gelasianum-vetus/editions/wilson-1894/passages/`
as `legacy-study-review-20261112-advent-2-offerings-source` and
`gap-campaign-20261114-advent-christmas-advent-2-main-collect-1-study-source`,
whose own context lines name postconciliar comparison coordinates) are outside
this record's evidence. This provider's First Sunday of Advent context record
(identity `01`) was read only as a model of this record's shape; no finding of
it is relied on, and every locus below was read or located afresh in this
stage. Provider-neutral library records under `src/sources/` are used as
library evidence and are named where used. This record settles what is
studied. It holds no study prose, spoken text, timing claim or review verdict;
the research stage collates the sources and may correct it from evidence.

**Corrected 29 November 2026 by the research stage (iteration 0) of the same
run**, from evidence recorded in propers/verified.md and research/scope.md
(section 1): (a) the 1862 Pustet page image (PDF p. 91, printed p. 5) reads
the Offertory's *convertens*, so the 1862 is not that element's antecedent;
the registered Mame 1922 printing, read on its page images, carries
*conversus* and all ten elements in the 1962's words, and is the Offertory's
public-domain antecedent; (b) Lasance 1945 prints English for every element
of this Mass, chants and lessons included; (c) the shared chronology corpus
now dates the Gospel's narrated event, so `proper-chronology loci` no longer
resolves Mt 11:2-10 as `composition-only`. The bullets below that these
change are marked where they stand; the rest of this record stands as
written.

## Publication mode

The section *Reference-only publication scope* of the production plan states
that no reference-only target is currently authorized, and no line of the form
`- Authorized reference-only …` names this provider and identity. This study
is therefore **not** reference-only: the ordinary schema-2 appointed-text mode
applies, with `propers/retrieved.txt` and `propers/verified.md` as a focused
pull and a facsimile-collated transcription under the 1962 profile, and with
the lawful-text and English rules of that profile. Whether every element can
be published complete (`complete`), or only some (`rights-limited`), is decided
by the routes recorded below and by research, not assumed here.

## Identity, governing books and territory

- Canonical identity:
  `liturgy/roman-rite/1962/propers/temporal/02-second-sunday-of-advent`,
  catalog ID `02`, the Second Sunday of Advent, in the band `01`-`04` (First
  through Fourth Sundays of Advent) of the 1962 temporal registry in
  `guidance/liturgy/roman-1962-propers.md`. Calendar family `roman-1962`.
  `tools/check-proper-identity --document
  liturgy/roman-rite/1962/propers/temporal/02-second-sunday-of-advent
  --calendar roman-1962` passes ("Identity 02 is registered in the roman-1962
  calendar"). The finding-aid mass index
  `src/sources/calendars/roman-1962/propers.yaml` carries the formulary as
  `advent-2`, `registry: '02'`, season `advent`, with its ten propers (the
  three orations with text, the rest by Scripture reference), a conditional
  disposition `advent-2-alleluia-use` on the Alleluia for Advent ferias, and a
  Trinity Preface appointment. Its Introit reference is `Isaiah 30:30` with
  `Psalm 79:2`, following the Missal's printed citation. That index is a lead
  and never the source of record for any wording.
- Distinct neighbouring identities, not studied here: `01`, the First Sunday
  of Advent, whose formulary ends with two ferial rubrics running to the head
  of printed p. 3 (PDF 84), immediately above this formulary's heading; and
  `03`, the Third Sunday of Advent, which begins on printed p. 4 (PDF 85)
  immediately after this formulary's Postcommunion, under its own heading
  (*DOMINICA TERTIA ADVENTUS*, *I classis*, *Statio ad S. Petrum*, Introit
  *Gaudete*, no. 21). No text of either travels into this formulary. The
  Advent ferias of the following week that take this Mass, or commemorate the
  feria by its orations, are governed by those rubrics; they are not this
  identity.
- Governing edition: *Missale Romanum*, editio typica, Typis Polyglottis
  Vaticanis 1962 (`edition.catholic-church.missale-romanum.vatican-typica-1962`),
  controlled on the page images of
  `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
  A local copy of that file, taken in this stage from a workspace download of
  the registered `source_url`, matched the registered SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a` and
  82,815,941 bytes before any page was read. Read on page images rendered from
  it at 200 dpi: the whole of PDF 84 and 85 (the formulary), PDF 16 (RG
  96-112), PDF 54 (the *Calendarium* for November and December) and PDF 515
  (the Sanctorale for 6 December); at 400 dpi, crops of the Gradual (PDF 84,
  right column) and of the Communion (PDF 85, right column). Printed
  front-matter pages run two ahead of the PDF page (PDF 16 is printed
  p. XVIII; PDF 54 is printed p. LII); in the Proper of Time and the
  Sanctorale the PDF page runs 81 ahead of the printed page (PDF 84 is printed
  p. 3; PDF 85 is printed p. 4; PDF 515 is printed p. 434), and the running
  heads read *Dominica secunda Adventus* (p. 3) and *Dominica tertia Adventus*
  (p. 4). The text layer served only to locate pages; loci marked "located"
  were found on it and not re-read on an image.
- Printed heading and rank: *PROPRIUM DE TEMPORE*, *TEMPUS ADVENTUS*,
  *DOMINICA SECUNDA ADVENTUS*, *I classis*, *Statio ad S. Crucem in
  Ierusalem*, printed p. 3 (PDF 84). The station is a printed heading of place
  and not an appointed text. The registered text-free station control
  `passage.catholic-church.missale-romanum.vatican-typica-1962.advent-primer-20261119-advent-christmas-stations`
  covers Advent I, the Vigil and the three Christmas Masses and does not
  record this heading; the heading is read here on the page image, and the
  1862 antecedent prints *Statio ad S. Crucem in Jerusalem* (text layer line
  13517, located).
- Formulary boundary: it begins under that heading with the Introit, marginal
  no. 11, in the left column of p. 3 (PDF 84), and ends with the Postcommunion,
  no. 20, in the right column of p. 4 (PDF 85), after which the heading of the
  Third Sunday and its Introit, no. 21, begin. Marginal nos. 11-20, each
  printed whole and legible on these two pages. No rubric of its own follows
  the Postcommunion. The expected-target inventory
  `src/sources/inventories/missal-expected-targets-v1.toml` carries the same
  form, `roman-1962.temporal.advent-2` ("artifact PDF pp. 84–85, printed
  pp. 3–4; numbered units 11–20"), with one slot row per element and a
  `:preface-trinity` appointment row.
- Governing books within that edition, read or located where cited below: the
  *Calendarium*; the *Rubricae generales* (part I of the 1960 code as printed,
  cited RG); the *Rubricae generales Missalis romani* (part III, cited RGMR);
  the *Ordo Missae*; the *Praefationes*; the Proper of Time; the Sanctorale
  (for the feast of the day that this Sunday excludes).
- Territory: the universal 1962 General Roman Calendar. No diocese, church
  titular or dedication, religious institute or other particular calendar was
  supplied, so no local overlay is applied or computed. The study concerns the
  universal formulary on this date, not a direction to any particular church.
- Language: Latin governs. Every English route below is a historical study
  aid, not an approved vernacular liturgical text.
- Cycle: the 1962 Missal appoints the readings with the formulary and has no
  Lectionary cycle. No A/B/C or I/II value exists for this record, and
  `calendar-days` returns `lectionary: null`. The requested identity and the
  formulary appointed on the requested date are the same (see *Occurrence*),
  so there is no requested-versus-appointed difference to preserve. The
  computation tool labels the day with liturgical year `2027`, the year that
  began with the First Sunday of Advent on 29 November 2026; that label is
  the tool's and names no cycle.
- Season: *Tempus Adventus*, its second Sunday. RG 71 (printed p. XV, PDF 13,
  located): Advent runs from I Vespers of the First Sunday to None of the
  Vigil of the Nativity inclusive.
- Homily audience for the later homily stage: adult parish assembly
  (`ARGS.audience`). RGMR 474 (printed p. XXXIII, PDF 31, located) places a
  brief homily after the Gospel, *praesertim in dominicis*; the homily is
  authored preaching and adds no text to this inventory.

## Occurrence on 6 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
roman-1962 --date 2026-12-06 --json` returns `appointed: null`, `ranked:
false`, season `advent`, no Lectionary value and nothing unresolved, with two
candidates: `advent-2`, "Second Sunday of Advent", rule "First Sunday of
Advent +7", and the fixed-date `s-nicolai-episcopi-confessoris` ("S. Nicolai
Episcopi et Confessoris"), rank `III`. The day layer ranks nothing; precedence
belongs to the rubrics layer. Recomputed here: 1 January 2026 is a Thursday,
so the year's dominical letter is *D*; the *Calendarium* gives 6 December the
letter *d*, so it is a Sunday. The First Sunday of Advent, the Sunday nearest
30 November (RG 20, printed p. XIII, PDF 11, located), fell on 29 November
2026, and 6 December is the next Sunday. 25 December 2026 is a Friday; the
Sundays of Advent are 29 November and 6, 13 and 20 December.

**The calendar of the day.** The *Calendarium*, printed p. LII (PDF 54),
read: 6 December carries epact *XV*, dominical letter *d*, *VIII* [Id. Dec.],
and the entry *S. Nicolai Ep. et Conf., III classis*. 8 December (letter *f*,
a Tuesday in 2026) carries *IN CONCEPTIONE IMMACULATA B. MARIAE VIRG.,
I classis*. In the Sanctorale, *Die 6 decembris*, *S. Nicolai Ep. et Conf.*,
*III classis*, with its own Mass, Introit *Statuit* (Eccli. 45, 30), no. 1852,
and Oratio *Deus, qui beatum Nicolaum*, no. 1853, printed p. 434 (PDF 515,
read at 200 dpi).

**Precedence.** `tools/tpt calendar-rubrics day --calendar roman-1962 --date
2026-12-06 --json` could not be run in this stage: it refused with "no rubrics
file … run `calendar-rubrics structure` first", because the generated rubrics
product was absent from the workspace browser-data root while a concurrent
browser-products build was running, and this stage starts no build. The
result below therefore rests on the printed rubrics alone, read or located at
these loci:

- RG 11 a, printed p. XII (PDF 10), located: the Sundays I-IV of Advent are
  *Dominicae I classis*, as the printed heading also says.
- RG 15, same page, located: *Dominica I classis, in occurrentia, festis
  quibuslibet praefertur*, the one exception named there being the Immaculate
  Conception against an occurring Advent Sunday, which does not arise in 2026
  (8 December 2026 is a Tuesday).
- RG 91, table of precedence (printed p. XVII, PDF 15, located): row 6
  *Dominicae Adventus, Quadragesimae et Passionis, et dominica in albis*, among
  the days of the I class.
- RG 93 and 95, same page, located: in occurrence the lower day yields by
  omission, commemoration, translation or reposition; only I-class feasts are
  transferred, and *alia festa, ab Officio gradus superioris accidentaliter
  impedita, aut commemorantur aut, eo anno, penitus omittuntur, iuxta
  rubricas*. The feast of St Nicholas, III class, is accidentally impeded by
  this I-class Sunday and is not transferred.
- RG 106-111, printed p. XVIII (PDF 16), read: these rules hold for Mass and
  Office alike (RG 106); commemorations are privileged or ordinary (RG 107);
  the privileged are those of a Sunday, a I-class day, the days within the
  Christmas octave, the September Ember ferias, the Advent, Lent and Passiontide
  ferias and the Greater Litanies, and *omnes aliae commemorationes sunt
  commemorationes ordinariae* (RG 109); RG 111 a: *in diebus liturgicis
  I classis et in Missis in cantu non conventualibus, nulla admittitur
  commemoratio, praeter unam privilegiatam*. RGMR 434 (printed p. XXXI, PDF
  29, located) governs the number of orations accordingly.
- A commemoration of St Nicholas would be of the ordinary kind (it is none of
  those RG 109 names), so it is not admitted at any Mass of this Sunday, low,
  sung or conventual; under RG 95 the feast is omitted in 2026. No privileged
  commemoration occurs on 6 December 2026: the day is itself the Sunday, and
  no I-class day, octave day, Ember feria or Advent feria falls on it.

The rubrical result has no branch: one formulary, one Collect, one Secret, one
Postcommunion, in every Mass. Violet vestments follow RG 128 a (printed p. XX,
PDF 18, located), *a dominica I Adventus usque ad vigiliam Nativitatis Domini
inclusive*; rose (RG 131, same page, located) belongs to the Third Sunday of
Advent and not to this one. No oration is added by universal rubric on this
date. Orations added by local fact are not computed: an *oratio imperata*,
which RGMR 457 d (printed p. XXXII, PDF 30, located) prohibits on all I- and
II-class days in any case, and the oration for the Pope's or the diocesan
bishop's anniversary (RGMR 449, same page, located), added under the one
conclusion except on days of rows 1, 2, 3 and 8 of the table of precedence,
which depends on a papal or local date and is not computed here. Any external solemnity or votive Mass a particular church might keep is local,
not computed, and in any case yields to a I-class Sunday (RG 15); none alters
the Sunday's formulary.

**Dated official witnesses.** Two dated Ordos of institutes that celebrate with
the 1962 books were read live for this date on 2026-11-29. Neither response is
retained or registered in this stage; both are held only in this run's scratch
area. Their SHA-256 values are recorded so that the research stage can register
a dated edition and passage if it relies on them; the pages are mutable, so a
later fetch may differ.

- FSSP France, *Ordo du mois*, <https://www.fssp.fr/ordo-du-mois/>, read
  2026-11-29, response 165,314 bytes, SHA-256
  `2dcfb6240df3b11400e35b8d017e21dbd99c899422a88b594e18e74ded480e67`, under
  its heading *ordo du mois de décembre 2026*: *Dimanche 6 décembre* — *2e
  dimanche de l'Avent (1ère classe, Violet)*; *Lundi 7 décembre* — *saint
  Ambroise …*; *Mardi 8 décembre* — *Immaculée Conception de la Vierge Marie
  (1ère classe, Blanc)*. The Ordo prints one line per day and names no
  commemoration for 6 December; that silence is not read as evidence either
  way.
- ICRSP France, *Ordo*, <https://icrspfrance.fr/ordo.php?d=2026-12-06>, read
  2026-11-29, response 119,743 bytes, SHA-256
  `512a290db1f6d34df05e3f9935f57d627d275d10d0b21e370f8cc7f549521409`:
  *dimanche 6 décembre 2026* — *IIᵉ Dimanche de l'Avent*, *Temps de l'Avent*,
  I class, violet; Gloria marked as not said, Credo said, *Or. pro Papa*,
  Trinity Preface; no *Mémoires* entry (the entry for 7 December carries one);
  Mass *Messe propre (Populus Sion) : Or. pro Papa. Credo. Préf. de la T. Ste
  Trinité*; I Vespers of the Sunday on Saturday 5 December. St Nicholas is not
  named anywhere in that month's listing.

Computation, the printed rubrics and calendar, and both dated witnesses agree
on the formulary (the Second Sunday of Advent), the first class and the violet
colour; the ICRSP entry also names the Mass by its Introit *Populus Sion*,
omits the Gloria, gives the Credo and the Trinity Preface, and carries no
commemoration of St Nicholas. Nothing fails closed. One thing in that witness
is its own and is not imported: its *Oratio pro Papa* is an institute
observance whose basis was not examined and which the books do not appoint on
this date by universal rubric. This record follows the books.

## Appointed proper

Every element is required on this Sunday and none has an alternative within
the formulary: the pages print no option, no choice and no substitute. The one
conditional rubric on the page, which drops the Alleluia, applies only to
Advent ferias that take this Mass, not to the Sunday (below). Loci are the
printed page and marginal number of the controlling edition, read on 200-dpi
page images of artifact PDF pp. 84-85 and on 400-dpi crops where stated.
Psalms are cited in the Missal's Vulgate numbering, with the Hebrew number of
the repository's psalm concordance
(`src/sources/works/english-college-of-douay/douay-rheims-bible/editions/challoner-gutenberg-1581/artifacts/psalm-numbering-ee3c7757/psalm-numbering.tsv`,
SHA-256 `535761886df263b55bf39aa6c5f8ec1a4997abd6c33627c50518d65a0965b721`
recomputed and matched) in parentheses. That concordance gives an English
verse offset of zero for Ps 49 (Heb. 50) and Ps 121 (Heb. 122), and of one for
Ps 79 vv. 2-20 (Heb. 80) and Ps 84 vv. 2-14 (Heb. 85), whose inscriptions are
v. 1 in the Vulgate: Vg. 79:2 is English 80:1, and Vg. 84:7-8 is English
85:6-7.

| Order and key | Element and printed locus | Liturgical place, extent and boundary |
|---|---|---|
| 1 `introit` | *Ant. ad Introitum* *Populus Sion*, printed citation *Isai. 30, 30*; verse *Ps. 79, 2* (80:2; English 80:1); p. 3 left column, no. 11 | Entrance chant (RGMR 427, located on PDF 29): antiphon *Populus Sion, ecce Dominus veniet ad salvandas gentes: et auditam faciet Dominus gloriam vocis suae in laetitia cordis vestri*; psalm verse *Qui regis Israel, intende: qui deducis, velut ovem, Ioseph*; *V. Gloria Patri.* printed as a cue. |
| 2 `collect` | *Oratio* *Excita, Domine, corda nostra*; p. 3 left column, no. 12 | First and only oration of the Mass (RG 111 a; RGMR 433-434). Asks the Lord to stir up our hearts to prepare the ways of his only-begotten Son, so that through his coming we may deserve to serve him with purified minds. Printed conclusion *Qui tecum vivit et regnat in unitate.*: the prayer is addressed to the Father, and the conclusion names the Son, who was mentioned in the body. No *Oremus* is printed before *Oratio* on this page. |
| 3 `epistle` | Rom 15:4-13, printed *Rom. 15, 4-13*; p. 3 left column, no. 13, running into the right column | *Lectio Epistolae beati Pauli Apostoli ad Romanos*. Opens *Fratres: Quaecumque scripta sunt, ad nostram doctrinam scripta sunt*; ends *ut abundetis in spe et virtute Spiritus Sancti.*, the end of v. 13. Within it Paul cites four Old Testament texts (vv. 9-12, introduced *sicut scriptum est*, *Et iterum dicit*, *Et iterum*, *Et rursus Isaias ait*); they are quotations inside the appointed lesson, not separate appointed passages. No shorter form. |
| 4 `gradual` | *Graduale*, printed citation *Ps. 49, 2-3 et 5* (50:2-3, 5); p. 3 right column, no. 14 | After the Epistle: respond *Ex Sion species decoris eius: Deus manifeste veniet*; verse *Congregate illi sanctos eius, qui ordinaverunt testamentum eius super sacrificia*. Read on a 400-dpi crop. The respond takes v. 2 and only the first clause of v. 3. |
| 5 `alleluia` | *Alleluia, alleluia. V. Ps. 121, 1* (122:1); p. 3 right column, no. 15 | *Laetatus sum in his, quae dicta sunt mihi: in domum Domini ibimus. Alleluia.* Required on the Sunday. The rubric printed between nos. 14 and 15, *In feriis Adventus, quando per hebdomadam adhibetur Missa de dominica, non dicitur Alleluia, nec versus sequens, sed tantum graduale*, governs only the ferias of the week (the finding aid's `advent-2-alleluia-use` disposition records the same condition). No Tract and no Sequence. |
| 6 `gospel` | Mt 11:2-10, printed *Mt. 11, 2-10*; p. 3 right column, no. 16, running to p. 4 left column | *Sequentia sancti Evangelii secundum Matthaeum*. Opens *In illo tempore: Cum audisset Ioannes in vinculis opera Christi*; carries John's question from prison by two of his disciples, *Tu es, qui venturus es, an alium exspectamus?* (vv. 2-3), Jesus' answer from the works and the blessing on him who is not scandalized in him (vv. 4-6), and his three questions to the crowds about what they went out into the desert to see, ending with the citation *Ecce ego mitto Angelum meum ante faciem tuam, qui praeparabit viam tuam ante te* (vv. 7-10); ends at v. 10. Printed *Credo.* follows. No shorter form. |
| 7 `offertory` | *Ant. ad Offertorium* Ps 84:7-8 (85:7-8; English 85:6-7), printed *Ps. 84, 7-8*; p. 4 left column, no. 17 | *Deus, tu conversus vivificabis nos, et plebs tua laetabitur in te: ostende nobis, Domine, misericordiam tuam, et salutare tuum da nobis.* |
| 8 `secret` | *Secreta* *Placare, quaesumus, Domine, humilitatis nostrae precibus et hostiis*; p. 4 right column, no. 18 | Said secretly (RGMR 480-481, located on PDF 32). Asks the Lord to be appeased by the prayers and offerings of our lowliness and, where no merits of ours avail to support us, to come to our help with his protection. Printed conclusion *Per Dominum.* Followed by the printed direction *Praefatio de Ssma Trinitate.* |
| 9 `communion` | *Ant. ad Communionem*, printed citation *Bar. 5, 5; 4, 36*; p. 4 right column, no. 19 | *Ierusalem, surge et sta in excelso, et vide iucunditatem, quae veniet tibi a Deo tuo.* Read on a 400-dpi crop. One antiphon joining a clause of Bar 5:5 to a clause of Bar 4:36, in that order. |
| 10 `postcommunion` | *Postcommunio* *Repleti cibo spiritualis alimoniae*; p. 4 right column, no. 20 | Asks, for those filled with the food of spiritual nourishment, that by sharing in this mystery God teach us to despise earthly things and to love heavenly ones. Printed conclusion *Per Dominum.* |

The three orations close at two lengths on these pages: the Collect with the
cue *Qui tecum vivit et regnat in unitate.*, the Secret and the Postcommunion
with the cue *Per Dominum.* The finding aid's oration texts carry the same
three conclusions.

The formulary prints no Tract, Sequence, prophecy, proper *Communicantes* or
*Hanc igitur* (RGMR 501, printed p. XXXIV, PDF 32, located: such variations are
noted in the proper Mass, and none is noted here), *Oratio super populum*,
second or third oration of its own, blessing, or alternative reading. The 1862
antecedent's rubrics adding, after the Collect, Secret and Postcommunion, the
other orations "as on the preceding Sunday" (text layer lines 13544-13545,
13660-13661 and 13677-13678, located) belong to the pre-1960 rubrics and are
not part of the 1962 formulary.

### Wording against the Clementine Vulgate

The comparisons below were made against the tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`, its chapter
files under `src/sources/bibles/clementine-vulgate/chapters/`, and through
`tools/tpt mass-propers show --calendar roman-1962 --mass advent-2 --bible
clementine-vulgate`), word by word against a reading of the page images, after
normalising i/j, ligatures and accents and ignoring pointing and capitals. They
are textual observations about wording and boundary. Whether a chant or lesson
follows an older Latin psalter or Bible text, and which, is left to research,
and no origin is asserted here.

- **Introit antiphon.** The Missal cites only Isa 30:30. In the Clementine,
  *Populus … Sion* stands at the head of Isa 30:19 (*Populus enim Sion
  habitabit in Jerusalem*); *et auditam faciet Dominus gloriam vocis suae*
  agrees with the opening of 30:30, which continues *et terrorem brachii sui
  ostendet*; *laetitia cordis* stands in 30:29. *Ecce Dominus veniet ad
  salvandas gentes* is not found in Isa 30:18-30 of the Clementine, where
  v. 28 reads *ad perdendas gentes in nihilum*, and *ad salvandas gentes*
  occurs nowhere in the tracked Clementine chapter files; *in laetitia cordis
  vestri* is not found as a phrase there either. The antiphon is not the
  wording of any one verse.
- **Introit verse.** Agrees with Ps 79:2a, *Qui regis Israel, intende; qui
  deducis velut ovem Joseph*, in every word, and omits 79:2b, *Qui sedes super
  cherubim, manifestare*.
- **Epistle.** The Missal's *Fratres: Quaecumque scripta sunt* stands for the
  Clementine's *Quaecumque enim scripta sunt*, dropping *enim*, which in Romans
  ties v. 4 to the preceding quotation of Ps 68:10 in v. 3. The Missal spells
  *solacii* (Clementine *solatii*). Every other word of vv. 4-13 agrees, with
  pointing differences only.
- **Gradual.** The respond agrees with Ps 49:2 and the first clause of 49:3,
  *Deus manifeste veniet*, omitting the rest of v. 3 (*Deus noster, et non
  silebit …*). The verse reads *qui ordinaverunt testamentum eius* where Ps 49:5
  reads *qui ordinant testamentum ejus*; the rest agrees.
- **Alleluia.** Agrees with Ps 121:1 in every word and omits the title
  *Canticum graduum*.
- **Gospel.** The liturgical opening *In illo tempore: Cum audisset Ioannes*
  stands for the Clementine's *Joannes autem cum audisset* at the head of v. 2,
  dropping *autem* and reordering. Every other word of vv. 2-10 agrees, with
  pointing and capitalisation differences only (*Angelum* against *angelum*).
- **Offertory.** Agrees with Ps 84:7-8 in every word (*Deus, tu conversus
  vivificabis nos*).
- **Communion.** *Ierusalem, surge et sta in excelso* agrees with Bar 5:5
  except that the Clementine reads *Exsurge, Jerusalem*; Bar 5:5 continues *et
  circumspice ad orientem, et vide collectos filios tuos*. *Et vide
  iucunditatem, quae veniet tibi a Deo tuo* answers Bar 4:36, *Circumspice,
  Jerusalem, ad orientem, et vide jucunditatem a Deo tibi venientem*, in a
  different construction and with *tuo* added. The antiphon is not the wording
  of either verse.

## Other text-bearing parts of this Mass

These are fixed or rubrically appointed texts of the 1962 *Ordo Missae*,
*Praefationes* and appendix, not proper text. The study refers to them and
does not reproduce the Ordinary. The RG and RGMR numbers below were located on
the text layer (PDF 29, 31, 32, 33) in this stage; RGMR 432 and 494 were read
on the text layer in full. The Trinity Preface (*Praefationes sine cantu*,
heading *PRAEFATIO DE SS. TRINITATE*, no. 1082, PDF 374, located; printed
p. 293 by the page offset) and the *Ordo Missae* were not re-read on an image
in this stage; they are cited from the registered passage records
`…vatican-typica-1962.ordo-missae-ad-gradum`, `…ordo-missae-kyrie-gloria`,
`…ordo-missae-credo`, `…ordo-missae-conclusio`, `…praefationes` and
`…praefationes-sine-cantu`, which the research stage confirms before relying
on them.

| Place | Text and appointment | Status and source |
|---|---|---|
| Before the principal Mass, where used | *Asperges me* with the Sunday blessing of water, appendix | A Sunday rite outside the Mass and outside this formulary; not part of the appointed inventory. |
| Prayers at the foot of the altar | Ps 42 *Iudica me* through *Oramus te* | Said: RGMR 425 omits *Iudica* only from the First Sunday of the Passion to Maundy Thursday and in Masses for the dead. |
| Introit doxology; Kyrie | *Gloria Patri*; ninefold Kyrie | RGMR 427-428: the *Gloria Patri* at the Introit is omitted only in Passiontide and in Masses for the dead; cued at no. 11. |
| After the Kyrie | *Gloria in excelsis* | **Not said**: RGMR 432 b, *in omnibus Missis in quibus adhibetur color violaceus paramentorum*, with RG 128 a for the colour. This formulary's own pages print no Gloria rubric. |
| Gospel and homily | Gospel dialogue (*Dominus vobiscum*, *Sequentia sancti Evangelii*); homily | RGMR 471 and 474. |
| After the Gospel or homily | *Credo* | Said: printed *Credo.* after no. 16 and RGMR 475 a, *in qualibet dominica*. |
| After the Secret | *Praefatio de Ss.ma Trinitate* | Appointed, not chosen: printed direction after no. 18 and RGMR 494 b, *tamquam de Tempore in dominicis Adventus, et in omnibus dominicis II classis, extra tempus natalicium et paschale*. RGMR 483: no commemoration brings in a proper Preface. No other Preface applies on the Sunday. |
| Canon | *Te igitur* through the doxology | The one Roman Canon, said secretly. No alternative Eucharistic Prayer and no proper insertion for this day (RGMR 501). |
| Conclusion | *Ite, missa est*, *Placeat*, blessing, last Gospel Jn 1:1-14 | RGMR 507: *Ite, missa est* is said; RGMR 508-509; none of the omission cases of RGMR 510 applies. |

## Lawful study-text routes

- **Latin, the three orations.** Control: the 1962 page images above and the
  registered passage
  `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-advent-2-orations`
  (verified 2026-09-03 at the same loci). Publication basis: 17 U.S.C. 103(b)
  with a public-domain antecedent, as settled for the repository in
  `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`. The
  Latin provenance ledger
  `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` carries
  collated `publication_status = "permitted"` rows for `mass = "advent-2"`
  Collect, Secret and Postcommunion, each at provenance confidence `high`,
  publishing on the tracked 1862 Pustet text layer
  (`artifact.catholic-church.missale-romanum.pustet-ratisbon-1862.missale-romanum-1862-text-f34bc7cf`,
  SHA-256 `f34bc7cf9293ffb353159e94118f4316bb4cc0a60230b315904dc77ba2502162`
  recomputed and matched) at printed pp. 4-5, lines 13535-13542, 13651-13658
  and 13666-13675, through the editorial-projection passages
  `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-09-03.advent-2-{collect,secret,postcommunion}`.
  On the page images read here, the 1962 words of all three agree with the
  finding aid's bodies and conclusions. The ledger records the 1862's shorter
  Collect cue *Qui tecum vivit,* against the 1962's *Qui tecum vivit et regnat
  in unitate.*, and the 1862's *coelestia* against the 1962's *caelestia*.
- **Latin, the Epistle, the Gospel and the five chants.** The ledger carries
  no row for the Introit, Epistle, Gradual, Alleluia, Gospel, Offertory or
  Communion of this formulary, and no editorial-projection or word-collation
  passage covers them. A public-domain antecedent is located in the same 1862
  text layer under *Dominica II. Adventus*, *Statio ad S. Crucem in Jerusalem*
  (heading lines 13515-13517), printed pp. 4-5: Introit lines 13519-13530
  (citation *Is. 30.*), Epistle 13547-13587 (*c. 15.*), Gradual and Alleluia
  13589-13600, Gospel 13602-13642 (*c. 11.*) with *Credo* at 13642, Offertory
  13644-13649, Communion 13662-13665 (*Bar. 4. et 5.*). On the text layer
  these agree in words with the 1962, including every divergence from the
  Clementine listed above (*Populus Sion: ecce Dominus veniet ad salvandas
  gentes*, *Fratres. Quaecumque scripta sunt*, *Deus manifeste veniet*,
  *ordinaverunt*, *Cum audisset Joannes*, *Jerusalem surge, et sta in excelso:
  et vide jucunditatem, quae veniet tibi a Deo tuo*), apart from orthography,
  pointing, OCR damage and citation form, **with one exception to be settled on
  the image**: the Offertory's participle reads *conv6rtens* on the 1862 text
  layer (line 13645) where the 1962 page image reads *conversus*. If the 1862
  page image confirms *convertens*, the 1862 is not a word-for-word antecedent
  of the 1962 Offertory, and another public-domain witness must be found for
  it (the registered 1604 Vatican, 1570 Venice and 1922 Mame editions are the
  candidates named in the rights inventory and the library) or the element
  recorded as rights-limited. *Settled by the research stage, 2026-11-29:* the
  1862 image reads *convertens*; the 1570, 1604 and 1889 text layers read the
  same participle; Mame 1922 (PDF pp. 118-120, printed pp. 4-6, read on the
  images) reads *conversus* and is the Offertory's antecedent
  (propers/verified.md, *The publication basis of the Latin*). The registered 1862 scan
  (`artifact.catholic-church.missale-romanum.pustet-ratisbon-1862.ia-facsimile-pdf-363d6fc3`)
  was not fetched in this stage. The registered Mame 1922 edition
  (`edition.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam`)
  holds no retained text for this Sunday (its `advent-2-*` passages are
  postconciliar weekday coordinates and are not used); research would read
  its page images for this formulary if it is needed as a route.
- **English, canonical Scripture.** The Douay-Rheims (Challoner) as registered
  (`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`,
  with `…american-1899-ebible` as the other registered Douay printing), read at
  the Vulgate loci through `tools/tpt mass-propers show … --bible
  douay-rheims` and its chapter files, which resolve the Missal's Vulgate
  psalm numbering. Its canonical verses carry the Missal's wording at the
  Introit verse (Ps 79:2a, *Give ear, O thou that rulest Israel: thou that
  leadest Joseph like a sheep*), the Alleluia (Ps 121:1, *I rejoiced at the
  things that were said to me: We shall go into the house of the Lord*), the
  Offertory (Ps 84:7-8, *Thou wilt turn, O God, and bring us to life …
  grant us thy salvation*), the Gradual's respond as an excerpt (Ps 49:2 and
  3a, *Out of Sion the loveliness of his beauty. God shall come manifestly*)
  and the body of the Epistle and the Gospel. They do **not** carry it at the
  Introit antiphon (no Douay verse is its wording: Isa 30:19 *For the people
  of Sion shall dwell in Jerusalem*, 30:30 *And the Lord shall make the glory
  of his voice to be heard*), the Gradual's verse (Douay Ps 49:5 *who set his
  covenant before sacrifices*, rendering the Clementine's present *ordinant*,
  not the Missal's *ordinaverunt*), the Epistle's opening (Douay v. 4 *For
  what things soever were written*, rendering *enim*), the Gospel's opening
  (Douay v. 2 *Now when John had heard in prison*) and the Communion (Douay
  Bar 5:5 *Arise, O Jerusalem, and stand on high: and look about towards the
  east*; Bar 4:36 *Look about thee, O Jerusalem, towards the east, and behold
  the joy that cometh to thee from God*). English must never be composed to
  fill those differences; where the Douay cannot carry the Missal's form, the
  profile's rule is to say so and give the Latin with a description.
- **English, the orations.** The English overlay
  `src/sources/inventories/roman-1962-proper-translations-v1.toml` carries
  three rows for `mass = "advent-2"`, each `rights = "public-domain"` and
  `collation_result = "confirmed"`; none was read on a page image in this
  stage:
  - Collect: Lefebvre's *Daily Missal with Vespers*, Saint-André/Lohmann 1925
    (`edition.gaspar-lefebvre.daily-missal-with-vespers.saint-andre-lohmann-1925`),
    printed p. 339, IA leaf 372, verify and publish passages
    `…saint-andre-lohmann-1925.resume-orations-reader-completion-20261026-next17-{verify,publish}-advent-2--main--collect--all--1`,
    collated 2026-10-26. Its English ends *Who liveth and reigneth with Thee.*
  - Secret and Postcommunion: the 1945 Benziger revision of Lasance's *New
    Roman Missal*
    (`edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945`),
    printed p. 109, IA leaf 109, verify and publish passages
    `…benziger-revised-1945.{verify,publish}-phase1-advent-2--main--{secret,postcommunion}--all--1`,
    collated 2026-10-22, each ending *Through our Lord.*
  - Lasance's Collect (printed pp. 106-107, passage
    `…benziger-revised-1945.verify-phase1-advent-2--main--collect--all--1`)
    is recorded there as evidence only and is not attached to the overlay: its
    English ends *Who livest.* while its own paired Latin and the 1962 read
    *Qui tecum*, a discrepancy internal to that source. It is not a route for
    this study's Collect unless research resolves that discrepancy on the
    page.
  - The 1861 Cummiskey *Roman Missal* for the laity
    (`passage.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861.adv-02`,
    heading *SECOND SUNDAY IN ADVENT*, printed pp. 53-55, states through
    `inspected`) was checked against the 1962 only on the facsimile's text
    layer, and the overlay's Lasance rows call it an unbound, quarantined lead.
    It is not a route unless research verifies it.
  The English is each edition's own and is used under its own attribution.
- **English, the Epistle.** The overlay carries no Epistle row for `advent-2`,
  so no project-created English is in play. The Douay route above applies.
- **English, the chants and lessons in a hand missal.** Lasance 1945 prints
  this Mass on printed pp. 106-109 and Lefebvre 1925 around printed p. 339;
  whether either prints English for the chants and lessons in the Missal's
  form (the Introit and Communion antiphons, the Gradual verse's
  *ordinaverunt*, the liturgical openings of the Epistle and Gospel) has not
  been read in this stage. No overlay row covers them. *Settled by the
  research stage, 2026-11-29:* Lasance prints English beside the Latin for all
  ten elements, in the Missal's forms where they differ from the Douay
  (printed pp. 106-109, read on the page images); Lefebvre p. 339 prints the
  Introit and Collect on that page (propers/verified.md, *English*).
- **Trinity Preface.** Appointed by rubric (no. 1082), within the registered
  `…vatican-typica-1962.praefationes` passages. Whether the study quotes or
  only cites the Preface is for research.

No source was registered or retained in this stage. The existing library was
read first; everything fetched was either an already registered artifact
matched to its registered hash or a live Ordo response whose identity and hash
are written down above. No liturgical owner is imported: the formulary is
printed whole in this leaf's own edition and family, so there is no
shared-formulary Makefile dependency to declare.

Observations about shared records and tools, reported rather than repaired,
because this stage owns no source or tool record:

- No ledger row, passage record or wording collation addresses this
  formulary's Epistle, Gospel or five chants (nos. 11, 13-17, 19).
- The registered station control covers Advent I and Christmas but not this
  Sunday's station heading.
- `tools/tpt calendar-rubrics day` depends on a generated browser-data
  product and refused while that product was absent; the precedence finding
  above was made from the printed rubrics instead. `calendar-days` lists St
  Nicholas as a co-candidate and returns `appointed: null` without ranking;
  read with RG 15, 95 and 111 a, the Sunday prevails and the feast is omitted.
- `tools/tpt proper-chronology loci --document
  liturgy/roman-rite/1962/propers/temporal/02-second-sunday-of-advent`
  resolves the Introit as `Is.30.30 Ps.79.2` only, following the printed
  citation and the finding aid, although the antiphon's opening words stand in
  Isa 30:19; and it resolves the Gospel, Mt 11:2-10, as `composition-only`: the
  corpus gives no date for the narrated episode of John's embassy from prison.
  Whether either is a gap for the chronology corpus's owner is for research to
  judge; this record asserts no date. *Research stage, 2026-11-29:* the
  Gospel's narrated event was added to the shared corpus with its binding
  and orientation (research/scope.md, section 9.1); the Introit's scope is
  recorded as a limit in research/scope.md, section 9.
- `tools/commentary-work-index formulary --calendar roman-1962 --mass
  advent-2` compares 40 loci and lists none: the commentator index holds no
  locus for this formulary. The search for liturgical commentators therefore
  has no finding aid here and must be made directly.

## Remaining verification for research

- Collate every element word for word at 200 and 400 dpi against the 1962 page
  images (PDF 84-85) and against the 1862 antecedent pages at full resolution
  (printed pp. 4-5), and write `propers/retrieved.txt` and `propers/verified.md`
  with the loci, conclusions and orthographic transformations. Read the 1862
  Offertory's *convertens*/*conversus* on the image first, since the
  publication route of that element depends on it.
- Establish or record a publication basis for the Latin of the Epistle, the
  Gospel and the five chants, which have no ledger row; for the English of the
  orations, verify the chosen routes (Lefebvre 1925 for the Collect, Lasance
  1945 for the Secret and Postcommunion) on their page images.
- Decide the English display for the places where the Douay cannot carry the
  Missal's form (the Introit antiphon, the Gradual verse, the Epistle and
  Gospel openings, the Communion), and test whether a registered or registrable
  historical hand missal prints English for this Mass's chants; never compose
  English to fill a gap.
- Identify, or record the negative result for, the textual source of the
  Introit antiphon (*Populus Sion, ecce Dominus veniet ad salvandas gentes …
  in laetitia cordis vestri*), the Gradual's *ordinaverunt*, and the
  Communion's *et vide iucunditatem, quae veniet tibi a Deo tuo*. Nothing above
  asserts an origin for any of them. Record compilation history only where a
  specific fact changes a claim.
- Read each appointed passage in its complete biblical context, and run the
  passage-by-passage reception sweep:
  - Isa 30 whole, Isaiah's oracle against reliance on Egypt that turns, from
    v. 18, to the Lord who waits to show mercy to a people in Sion, with the
    song and the voice of the Lord in vv. 29-30, for the Introit antiphon;
  - Ps 79 whole, Asaph's prayer to the shepherd of Israel to show his face and
    save the ravaged vine, for the Introit verse;
  - Rom 15:1-13 within Rom 14-15, where the strong bear with the weak, Christ
    did not please himself (v. 3), and the scriptures written for our learning
    lead to Christ as minister of the circumcision and the hope of the
    Gentiles, with the four Old Testament citations of vv. 9-12 read at their
    own loci (Ps 17:50, Heb. 18:50, with 2 Kgs 22:50; Deut 32:43; Ps 116:1,
    Heb. 117:1; Isa 11:10);
  - Ps 49 whole, the summons of heaven and earth to the judgment of God's
    people and the sacrifice of praise, for the Gradual;
  - Ps 121 whole, the pilgrim's joy at going up to the house of the Lord and
    the prayer for Jerusalem's peace, for the Alleluia;
  - Mt 11:2-10 within Mt 11:1-19 and its setting after the mission discourse
    of Mt 10, with John's imprisonment (Mt 4:12; 14:3-12), the works that
    answer him as Isa 35:5-6 and 61:1 describe them, the citation of Mal 3:1
    in v. 10, the sayings on John that follow (vv. 11-19), and the parallel
    Lk 7:18-28;
  - Ps 84 whole, the prayer for restoration after the return from captivity,
    for the Offertory;
  - Bar 4:30-5:9 whole, the consolation of Jerusalem bidden to look east and
    see her children gathered, for the Communion;
  then generate `research/chronology.toml` and
  `research/chronology-annotations.tex` with `tools/tpt proper-chronology`. No
  biblical date is asserted in this record. `tools/tpt proper-chronology
  loci` already resolves every appointed locus under the default profile
  `catholic-comprehensive-v1`: Introit (Isa 30:30; Ps 79:2), Epistle (Rom
  15:4-13), Gradual (Ps 49:2, 3, 5; `dated`), Alleluia (Ps 121:1), Gospel (Mt
  11:2-10), Offertory (Ps 84:7-8) and Communion (Bar 5:5; 4:36), each
  `composition-only` except the Gradual; Collect, Secret and Postcommunion
  carry no Scripture. The distinct directly appointed passages, in Catholic
  canonical then verse order, are Ps 49:2-3 and 49:5 (Gradual), Ps 79:2
  (Introit verse), Ps 84:7-8 (Offertory), Ps 121:1 (Alleluia), Isa 30:30 as
  printed (Introit antiphon, whose words also draw on Isa 30:19 and 30:29),
  Bar 4:36 and Bar 5:5 (Communion), Mt 11:2-10 (Gospel) and Rom 15:4-13
  (Epistle). The research stage decides how the chronology record treats the
  Introit antiphon's Isaiah loci and the Communion's two Baruch loci.
- Search the passage exegetes and the liturgical commentators directly, since
  the commentator index has no locus for this formulary, and identify each
  commentator's Mass by its elements, as the three-document profile requires.
  Leads already in the library, not yet read for this study and supporting no
  claim until read: the Matins lessons of this Sunday in the registered
  Breviary witness `…breviarium-romanum.blackwood-bute-winter-1908`, namely the
  fifth lesson from St Jerome on Isaiah 11 (the rod from the root of Jesse,
  cited in the Epistle at Rom 15:12;
  `…advent-primer-advent-2-mattins-lesson-5`) and the seventh and eighth from
  St Gregory the Great's homily on Mt 11:2-10 (`…advent-primer-advent-2-mattins-lesson-7`
  and `…-lesson-8`; the Breviary prints it as the tenth homily on the Gospels,
  while the usual order of the *Homiliae in Evangelia* makes it the sixth,
  which the passage record itself leaves unchecked). The library also holds
  editions of Gregory's *Homiliae in Evangelia* (Migne PL 76 and others, with
  no passage yet for this homily), Chrysostom's *Homiliae in Matthaeum* and
  *Homilies on Romans*, Augustine's *Enarrationes in Psalmos*, and works of
  Jerome, Hilary, Origen, Bede, Ambrose, Cyril of Alexandria, Thomas Aquinas,
  Cornelius a Lapide, Rupert of Deutz, Honorius, Sicard, Durandus, Schuster,
  Guéranger, Anthony of Padua and Alphonsus Liguori under
  `src/sources/works/`; which of them treats these passages, and at which
  locus, is for research. A Breviary lesson is the Office's use of a Father,
  not the Mass; research reads the underlying work at its own locus.
- Register a dated edition and passage for 6 December 2026 if the study relies
  on either dated Ordo.
- Resolve, only if the study relies on them, the points this stage did not
  settle: the Asperges placement, the generated precedence result once the
  rubrics product exists, and any particular-calendar overlay or local
  observance. None is needed for the universal formulary on this date.
- Bind the controlling sources in `research/source-bindings.toml` and declare
  the external owners actually relied on in `research/review-dependencies.toml`.
  The authorities adopted here are the 1962 facsimile artifact with its
  `temporal-advent-2-orations` passage and the expected-target inventory rows
  `roman-1962.temporal.advent-2` and its slots
  (`src/sources/inventories/missal-expected-targets-v1.toml`), the
  facsimile-rights inventory, the Latin provenance ledger with its
  editorial-projection passages, the 1862 Pustet text artifact and its
  registered scan, the Clementine Vulgate edition, the Douay-Rheims editions
  and the psalm-numbering concordance, the Lefebvre 1925 and Lasance 1945
  English routes named above with the English overlay, and, as computation
  inputs, `src/sources/calendars/roman-1962/propers.yaml` and `rubrics.yaml`.
