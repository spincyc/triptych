# Celebration context and complete appointed inventory

Confirmed 23 December 2026 for the `proper-study` v24 production of the Claude
1962 leaf, run `0c8ae33eb6a1e55c`, seeded at commit
`3e73679d11e48be8cf0720b93dc8f890823ca5c9`, by Claude (model
`claude-opus-5-6`, a Claude Code harness subagent). The production-plan entry
of 2026-12-16 in `guidance/liturgy/propers-production-plan.md` (the prose
paragraph opening Claude's Christmas proper studies and the line "Authorized
2026-12-16: provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/05-vigil-of-the-nativity`") opens
this identity for this provider, for Thursday 24 December 2026, under the
current three-document contract, as an independent Claude production.
`ARGS.date` is 2026-12-24 and `ARGS.audience` is "adult parish assembly".
`ARGS.research_handoff` is
`workflows/handoffs/claude-christmas-propers-2026-12-23/t05.md`, the stage
notes of the previous run; they were read as leads.

The leaf has no study yet: `main.tex` is the reserved source owner. It holds
the context, research and source-registration records of Claude's own two
earlier unfinished runs of this identity: `e37e95465b120408` (v22, 16 December
2026, model `claude-opus-5-5`) and `4467138fb64e25c0` (v23, 23 December 2026,
model `claude-opus-5-6`). This record was written in the first and corrected in
the second, whose readings are the ones reported below unless another date is
given.

The present run read again, on page images, the whole formulary in the 1962
facsimile (PDF 96-97) and in the 1862 Pustet (printed pp. 14-15), the
*Calendarium* for December (PDF 55), RG 91 (PDF 15), and RGMR 396-459
(PDF 27-30). It checked the other rubrics cited here on the
facsimile's text layer, ran the calendar tools again and read both live Ordos
again. It added the exclusion of Masses for the dead, corrected the
references for the front-matter page numbers, RGMR 424 and RGMR 434 a, and
revised the Ordo and 1862 image notes and the account of what remains; it found no
error in the inventory. It did not open the 1922 Mame or Lasance 1945 again.

No other provider's leaf of this identity, no Spanish edition of it, and no
production or review record of it was opened, and no other Claude Christmas
leaf was sought. No postconciliar record was used: library records that carry
the words *nativity vigil* but belong to the postconciliar coordinates (among
them the Pustet 1862 passages
`gap-campaign-20261114-ordinary-christological-nativity-vigil-entrance-antiphon`,
`…-communion-antiphon` and `…-gospel-acclamation`, the Lefebvre 1925 source
passage of the same campaign, and the Lasance passages
`english-completion-20261029-postconciliar-phase1-nativity-vigil-…`) are
outside this record's evidence, although the postconciliar Christmas Vigil
Mass sings antiphons with some of the same words. The pre-1955 recension's
records for this formulary (`roman-pre-1955-*` inventories) belong to another
edition and are not imported. Provider-neutral library records under
`src/sources/` are used as library evidence and are named where used. This
record settles what is studied. The research stage collates the sources and
may correct it from evidence.

In this record "read" means read on a page image; "located" means found on a
text layer, or in a tracked record, and not re-read on an image.

## Publication mode

The section *Reference-only publication scope* of the production plan states
that no reference-only target is currently authorized, and no line of the form
`- Authorized reference-only …` names this provider and identity. This study is
therefore **not** reference-only: the ordinary schema-2 appointed-text mode
applies, with `propers/retrieved.txt` and `propers/verified.md` as a focused
pull and a facsimile-collated transcription under the 1962 profile. No
`- Withdrawn` line names this target. Every element was read on 23 December 2026 in
a public-domain Latin antecedent and in a historical English witness, so the
routes below support `appointed_text_completeness = "complete"`; research
confirms that before the manifest declares it.

## Identity, governing books and territory

- Canonical identity:
  `liturgy/roman-rite/1962/propers/temporal/05-vigil-of-the-nativity`,
  catalog ID `05`, the Vigil of the Nativity, in the band `05`-`06` of the
  1962 temporal registry in `guidance/liturgy/roman-1962-propers.md`. Calendar
  family `roman-1962`. `tools/check-proper-identity --document … --calendar
  roman-1962` passes ("Identity 05 is registered in the roman-1962 calendar").
  The finding-aid mass index `src/sources/calendars/roman-1962/propers.yaml`
  carries the formulary as `vigil-nativity-lord`, `registry: '05'`,
  `date: 12-24`, `rank: I`, `kind: christological`. That index is a lead and
  never the source of record for any wording.
- Neighbouring formularies, not studied here: the Fourth Sunday of Advent
  (identity `04`), whose Secret (no. 95), Communion (no. 96) and Postcommunion
  (no. 97) stand at the head of printed p. 15 above this formulary's heading;
  and *In Nativitate Domini* (identity `06`), which begins on printed p. 17
  (PDF 98, read: heading *Tempus Nativitatis*, *Die 25 decembris*, first Mass
  *in Nocte* from marginal no. 108). Printed p. 16 ends with this formulary's
  Postcommunion and is blank below it (read). No text of either neighbour travels into this formulary.
  The Masses of 25 December, the night Mass included, belong to identity `06`
  and are not inventoried here.
- Governing edition: *Missale Romanum*, editio typica, Typis Polyglottis
  Vaticanis 1962 (`edition.catholic-church.missale-romanum.vatican-typica-1962`),
  controlled on the page images of
  `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
  A copy fetched on 2026-12-23 from the recorded `source_url` matched the
  registered SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a` and
  82,815,941 bytes before any page was read. Read: PDF 96 and 97 column by
  column at 260 dpi (the formulary) and PDF 98 (the page after it); PDF 55 (the
  *Calendarium*, 13-31 December); PDF 11, 13, 15 and 18 (*Rubricae generales*:
  ferias and vigils, the seasons, the table of liturgical days, colours);
  PDF 22-24 and 27-33 (*Rubricae generales Missalis romani*: votive Masses,
  Masses for the dead, orations, lessons, Creed, Preface, conclusion); PDF 361-362 and 378 (the
  Common Preface). In the Proper of Time and the *Praefationes* the PDF page
  runs 81 ahead of the printed page (PDF 96 is printed p. 15). In the
  *Rubricae generales* the printed number runs two ahead of the PDF page (PDF 11
  is printed p. XIII); in the *Calendarium* it runs two behind (PDF 55 is
  printed p. LIII).
- Printed heading and rank: *Die 24 decembris* / *In vigilia Nativitatis
  Domini* / *I classis* / *Statio ad S. Mariam maiorem*, centred on printed
  p. 15 (PDF 96) below the Fourth Sunday's rubric. The running head of both
  pages is *In vigilia Nativitatis Domini*; the folios 15 and 16 are printed.
  The station is a printed heading of place and not an appointed text.
- Formulary boundary: Introit, marginal no. 98, in the left column of p. 15
  below the heading, to the Postcommunion, no. 107, in the right column of
  p. 16. Marginal nos. 98-107, all legible on these two pages. Nos. 98-102
  stand on p. 15 and nos. 103-107 on p. 16. The expected-target inventory
  `src/sources/inventories/missal-expected-targets-v1.toml` carries the same
  form, `roman-1962.temporal.nativity-vigil` ("artifact PDF pp. 96–97, printed
  pp. 15–16; numbered units 98–107"), with one slot row for each of the ten
  elements and three further rows, `:conditional-alleluia`, `:preface-common`
  and `:preface-trinity-sunday`.
- Governing books within that edition: the *Calendarium*; the *Rubricae
  generales* (part I of the 1960 code as printed, cited RG); the *Rubricae
  generales Missalis romani* (part III, cited RGMR); the *Ordo Missae*; the
  *Praefationes*; the Proper of Time. Part II of the code, the Breviary
  rubrics, is not printed in the Missal; the Office facts below are taken
  from the dated Ordos and are not part of this inventory. The promulgated
  text of RG 30, RG 71 and the RG 91 table is also registered from *Acta
  Apostolicae Sedis* 52 (1960) as
  `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-n-30`,
  `…-n-71` and `…-n-91-tabella` (located, not read).
- Territory: the universal 1962 General Roman Calendar. No diocese, titular,
  dedication, religious institute or other particular calendar was supplied,
  so none is applied or computed.
- Language: Latin governs. Every English route below is a historical study aid,
  not an approved vernacular liturgical text.
- Cycle: the 1962 Missal appoints the readings with the formulary and has no
  Lectionary cycle; `calendar-days` returns `lectionary: null`. The requested
  identity and the formulary appointed on the requested date are the same, so
  there is no requested-versus-appointed difference to preserve. That tool's
  label `2027` names the liturgical year begun on 29 November 2026, not a cycle.
- Season: *Tempus Adventus*. RG 71 (printed p. XV, PDF 13, read) runs
  Advent from First Vespers of its First Sunday to None inclusive of this
  Vigil; RG 72 begins Christmastide at First Vespers of the Nativity. The
  Vigil Mass is therefore said in Advent, on the day that ends it.
- Homily audience for the later homily stage: adult parish assembly
  (`ARGS.audience`). RGMR 474 (printed p. XXXIII, PDF 31, read) places a
  brief homily after the Gospel *iuxta opportunitatem*, especially on Sundays
  and holy days of obligation; 24 December is neither. It adds no text to this
  inventory.

## Occurrence on 24 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
roman-1962 --date 2026-12-24 --json` returns `appointed:
vigil-nativity-lord`, `ranked: true`, season `advent`, no commemorations,
no ferial formulary and nothing unresolved, with one candidate:
`vigil-nativity-lord`, "Vigil of the Nativity of the Lord", rank I, origin
`fixed-date` (run again on this checkout). Recomputed here: 1 January 2026 is a
Thursday, so the year's dominical letter is *D*; the *Calendarium* gives
20 December the letter *d* and 24 December the letter *A*, so 20 December 2026
is a Sunday, the Fourth of Advent, and 24 December is a Thursday.

**The calendar of the day.** The *Calendarium*, printed p. LIII (PDF 55),
read: 24 December, epact *XXVII*, letter *A*, *IX* [Kal.], *Vigilia, I
classis.* Nothing else is inscribed on the date. The nearest entries are
21 December (*S. Thomae Ap.*, II classis) and 25 December (*In Nativitate
Domini, I classis cum oct.*, with the commemoration of St Anastasia at the
second Mass).

**Precedence.** `tools/tpt calendar-rubrics day --calendar roman-1962 --date
2026-12-24 --json` returns `winner: vigil-nativity-lord`, class I, row 5
("The vigil and the octave day of the Nativity"), locus `RG 30 a; RG 67; RG 91
row 5`, `settled: true`, no losers, no commemoration, no condition, and one
oration, the Collect of the Mass, at Low Mass and at a sung Mass (run again on
this checkout). The printed rubrics agree:

- RG 28-30 (printed p. XIII, PDF 11, read): a vigil is a liturgical day that
  precedes a feast and prepares for it; the Vigil of the Nativity is of the I
  class (RG 30 a); vigils of the I class are preferred to any feast *et nullam
  admittunt commemorationem*.
- RG 91 (printed p. XVII, PDF 15, read): row 5, *Vigilia et dies octavus
  Nativitatis Domini*, stands above the Sundays of Advent (row 6) and above
  the I-class feasts of rows 11-13: the remaining feasts of the universal
  Church, the proper feasts and the feasts granted by indult. The feasts of
  rows 1, 3 and 4 have their own days and none falls on 24 December. A
  patronal, titular or dedication feast of a particular calendar therefore
  yields to the Vigil; this record computes none.
- RG 21 and 24 a (printed p. XIII, PDF 11, read): the II-class Advent
  ferias run from 17 to 23 December; 24 December is not one of them but the
  Vigil itself, so no ferial Mass or commemoration competes.

In the universal calendar the result has no branch of text: one formulary, one
Collect, one Secret, one Postcommunion. *Local additions* below states the
only orations the rubrics would admit beside them, on facts this run was not
given.

**Colour.** Violet, from the First Sunday of Advent to the Vigil of the
Nativity inclusive (RG 128 a, printed p. XX, PDF 18, read). The *Gloria in
excelsis* is omitted in every Mass in violet (RGMR 432 b, printed p. XXXI,
PDF 29, read).

**Conditional rubrics on these pages that do not apply in 2026.** Each turns
on the Vigil falling on a Sunday; 24 December 2026 is a Thursday.

- Printed before the Alleluia (p. 15, right column, read): *Non dicitur
  Alleluia cum sequenti versu, nisi haec vigilia venerit in dominica.* The
  Alleluia, no. 102, is therefore **not said** on 24 December 2026.
- Printed after the Gospel (p. 16, left column, read): *Si venerit in
  dominica, dicitur Credo.* The Creed is **not said**: RGMR 475 (printed
  p. XXXIII, PDF 31, read) requires it on every Sunday and on I-class
  feasts, and a vigil on a weekday is neither.
- Printed after the Secret (p. 16, right column, read): *Praefatio communis;
  sed, si venerit in dominica, dicitur de Ssma Trinitate.* The **Common
  Preface** is said. RGMR 482 and 498 (printed p. XXXIV, PDF 32, read)
  agree: the Mass has no proper Preface and Advent has none *de Tempore* on a
  weekday (RGMR 494 b gives the Trinity Preface only to the Sundays of
  Advent).
- Printed at the head of p. 15 after the Fourth Sunday's Postcommunion (read):
  *Si vigilia Nativitatis Domini venerit in dominica, totum Officium Missae fit
  de vigilia, sine commemoratione dominicae.* RG 30 a says the same. The
  finding aid's rubric fixture `vigil-of-nativity-on-sunday-2028` in
  `src/sources/calendars/roman-1962/rubrics.yaml` records the next year it
  applies.

**Local additions, not computed.** No commemoration is admitted (RG 30). An
*oratio imperata* is forbidden on every I-class day (RGMR 457 d, printed
p. XXXII, PDF 30, read), and a priest's votive oration belongs only to
IV-class days (RGMR 461, printed p. XXXIII, PDF 31, read). No votive Mass
displaces the Vigil: those of the I class are excluded on the days of rows 1-8
of RG 91 (RGMR 328, printed p. XXIV, PDF 22, read), those of the II class on
every I-class day (RGMR 341, printed p. XXV, PDF 23, read), and the
consecration of a church, with its Mass, is forbidden on this vigil by name
(RGMR 331, PDF 22, read). No Mass for the dead displaces it either: the funeral
Mass is forbidden on the days of rows 1-6 of RG 91 (RGMR 406 a) and those of
the II class on every I-class day (RGMR 411 b, both printed p. XXIX, PDF 27,
read); those of the III and IV classes are likewise excluded (RGMR 416 and 423,
printed p. XXX, PDF 28, read). The ICRSP Ordo says the same of the day.

One kind of addition remains possible. RGMR 434 a (printed p. XXXI, PDF 29,
read) admits on a I-class day one oration said *sub unica conclusione* with the
Collect, and RGMR 444-445 (PDF 30, read) list the cases: a ritual
oration, as at an ordination (447); the oration of an impeded votive Mass of
the I or II class (318, 330 c, 343 c); and those granted by name, among them
the oration for the diocesan bishop on the anniversary he has chosen (449) and
a priest's oration for himself on the anniversary of his ordination (451). The
rubrics just cited for impeded votive Masses and for these anniversaries
exclude them only on the days of rows 1, 2, 3 and 8, and the Vigil is row 5.
Each depends on a local or personal fact. None was supplied, so none is
computed, and none belongs to this inventory. The ICRSP Ordo marks the oration
for the Pope as not said on this day. A reader-facing sentence should therefore
say that the Mass of the day has one Collect, not that no Mass anywhere on that
day could add a prayer.

Ceremonial observances that carry no text (vesture at a solemn Mass, the use of
the organ in Advent until None of this Vigil) are not part of the inventory.

**Dated official witnesses.** Two institutes that celebrate with the 1962 books
publish dated Ordos. The library registers a state of each, dated 16 December
2026, with a passage for 24 December. Both live pages were read again on
2026-12-23, in the previous run and in this one, and neither entry had changed.
The live responses are not registered. Their bytes differ from one retrieval to
the next, so no checksum is recorded for them.

- FSSP France, *Ordo du mois*, <https://www.fssp.fr/ordo-du-mois/>. Registered:
  `passage.fssp-france.ordo-du-mois.2026-12-16-web.2026-12-24` (artifact
  `…html-a0ddc545`, restricted, inspected). Live on 2026-12-23,
  under December 2026: *Jeudi 24 décembre* — *Vigile de la Nativité (1ère
  classe, Violet)*, between *Mercredi 23 décembre, Férie Majeure de l'Avent
  (2ème classe, Violet)* and *Vendredi 25 décembre, Nativité de Notre-Seigneur
  (fête d'obligation) (1ère classe, Blanc)*. A one-line entry names no
  commemoration; its silence proves nothing either way.
- ICRSP France, *Ordo*, <https://icrspfrance.fr/ordo.php?d=2026-12-24>.
  Registered: `passage.icrsp-france.ordo.2026-12-16-web.2026-12-24` (artifact
  `…html-25b25349`, restricted, inspected). Live on 2026-12-23,
  under *jeudi 24 décembre 2026*: *Vigile de Noël*, *Ire classe*, *Temps de
  l'Avent*, *ornements violet*; Gloria, Credo and *Or. pro Papa* each marked
  as not said; *Préface : commune*; Mass *Messe propre (Hodie scietis). Préf.
  commune.*, with the note *Messes des Défunts & Funérailles interdites*. Its
  Office notes give the Matins Invitatory *Hodie scietis* and
  First Vespers of the Nativity. No saint is named for the day.

Computation, the printed rubrics and calendar, and both witnesses agree on the
formulary, its class and its colour; the ICRSP entry also agrees on the omitted
Gloria and Creed, on the Common Preface and on the absence of any added
oration. The Office entries (the Invitatory, Matins, Vespers) belong to the
Breviary and add nothing to this inventory; that the Introit's words also
serve as the Matins Invitatory of the day matters only where research must
tell a comment on the Office use from one on the Mass.

## Appointed proper

Loci are the printed page and marginal number of the controlling edition.
Psalms are cited in the Missal's Vulgate numbering, with the Hebrew number of
the repository's psalm concordance
(`src/sources/works/english-college-of-douay/douay-rheims-bible/editions/challoner-gutenberg-1581/artifacts/psalm-numbering-ee3c7757/psalm-numbering.tsv`,
SHA-256 `535761886df263b55bf39aa6c5f8ec1a4997abd6c33627c50518d65a0965b721`
recomputed) in parentheses. Vg. 23 is Hebrew and English 24 with the same verse
numbers. Vg. 79:2-3 is Hebrew 80:2-3 and English 80:1-2, because the Vulgate
and Hebrew number the inscription as v. 1.

Nine elements are required on 24 December 2026. The tenth, the Alleluia, is a
conditional branch printed in the formulary and not said on this date.

| Order and key | Element and printed locus | Status on 2026-12-24 | Liturgical place, extent and boundary |
|---|---|---|---|
| 1 `introit` | *Ant. ad Introitum* *Hodie scietis*, printed *Exodi 16, 6 et 7*; verse *Ps. 23, 1* (24:1); p. 15 left column, no. 98 | Required | Entrance chant: antiphon *Hodie scietis, quia veniet Dominus, et salvabit nos: et mane videbitis gloriam eius*; psalm verse *Domini est terra, et plenitudo eius: orbis terrarum, et universi, qui habitant in eo*; *V. Gloria Patri.* as a cue. |
| 2 `collect` | *Oratio* *Deus, qui nos redemptionis nostrae annua exspectatione laetificas*; p. 15 left column, no. 99 | Required; the only oration | Addressed to the Father. Asks that we, whom he gladdens each year with the expectation of our redemption, who receive his Only-begotten with joy as Redeemer, may also see him without fear when he comes as judge. Printed conclusion *Dominum nostrum Iesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate.* |
| 3 `epistle` | Rom 1:1-6, printed *Rom. 1, 1-6*; p. 15 left column foot to right column head, no. 100 | Required | *Lectio Epistolae beati Pauli Apostoli ad Romanos.* Opens *Paulus, servus Iesu Christi, vocatus Apostolus*, with no *Fratres*; ends *in quibus estis et vos vocati Iesu Christi Domini nostri.* No shorter form. |
| 4 `gradual` | *Graduale*, printed *Exodi 16, 6 et 7*; verse *Ps. 79, 2-3* (80:2-3); p. 15 right column, no. 101 | Required | After the Epistle: respond *Hodie scietis, quia veniet Dominus, et salvabit nos: et mane videbitis gloriam eius*, the same words as the Introit antiphon; verse *Qui regis Israel, intende: qui deducis, velut ovem, Ioseph: qui sedes super Cherubim, appare coram Ephraim, Beniamin, et Manasse.* |
| 5 `alleluia` | *Alleluia, alleluia. V. Crastina die delebitur*, no printed citation; p. 15 right column, no. 102, below the rubric *Non dicitur Alleluia … nisi haec vigilia venerit in dominica* | **Conditional; not said** (said only when 24 December is a Sunday) | *Crastina die delebitur iniquitas terrae: et regnabit super nos Salvator mundi. Alleluia.* No Tract and no Sequence in either case. |
| 6 `gospel` | Mt 1:18-21, printed *Mt. 1, 18-21*; p. 16 left column, no. 103 | Required | *Sequentia sancti Evangelii secundum Matthaeum*, with no *In illo tempore*. Opens *Cum esset desponsata mater Iesu Maria Ioseph*: Mary found with child of the Holy Spirit before they came together (v. 18); Joseph, a just man, minded to put her away privately (v. 19); the angel in his sleep (v. 20); *Pariet autem filium: et vocabis nomen eius Iesum: ipse enim salvum faciet populum suum a peccatis eorum* (v. 21). Followed by the rubric *Si venerit in dominica, dicitur Credo.* No shorter form. |
| 7 `offertory` | *Ant. ad Offertorium* *Tollite portas*, printed *Ps. 23, 7* (24:7); p. 16 left column foot to right column head, no. 104 | Required | *Tollite portas, principes, vestras: et elevamini, portae aeternales: et introibit Rex gloriae.* |
| 8 `secret` | *Secreta* *Da nobis, quaesumus, omnipotens Deus*; p. 16 right column, no. 105 | Required | Said secretly (RGMR 480). Asks that, as we come before the adorable birthday of his Son, so we may receive his gifts, rejoicing for ever. Printed conclusion *Qui tecum vivit et regnat in unitate.* Followed by the direction *Praefatio communis; sed, si venerit in dominica, dicitur de Ssma Trinitate.* |
| 9 `communion` | *Ant. ad Communionem*, printed *Isai. 40, 5*; p. 16 right column, no. 106 | Required | *Revelabitur gloria Domini: et videbit omnis caro salutare Dei nostri.* |
| 10 `postcommunion` | *Postcommunio* *Da nobis, quaesumus, Domine: unigeniti Filii tui recensita nativitate respirare*; p. 16 right column, no. 107 | Required | Asks to be refreshed by the commemorated birth of the Only-begotten, by whose heavenly mystery we are fed and given drink. Printed conclusion *Per eundem Dominum nostrum Iesum Christum.* |

The descriptions of the orations in this table are working descriptions for the
record, not translations for publication.

The formulary prints no Tract, Sequence, prophecy, proper *Communicantes* or
*Hanc igitur*, *Oratio super populum*, second or third oration, blessing, or
alternative reading. The 1862 Pustet, the 1922 Mame and Lasance's 1945 missal
print directions about added orations and, when the Vigil falls on a Sunday, a
commemoration of the Sunday. These are pre-1960 rubrics, the reverse of the 1962 Missal's *sine
commemoratione dominicae*, and are not part of this formulary (see *Lawful
study-text routes*).

### Wording against the Clementine Vulgate

Compared word by word, again in this stage, with the tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`, chapter files under
`src/sources/bibles/clementine-vulgate/chapters/`), after normalising i/j,
ligatures and accents and ignoring pointing and capitals. These are
observations about wording and boundary; no origin is asserted for any of them.

- **Introit antiphon and Gradual respond.** The printed citation is Exod
  16:6-7, which reads *Vespere scietis quod Dominus eduxerit vos de terra
  Ægypti, et mane videbitis gloriam Domini*. The chant shares the frame
  *scietis … et mane videbitis gloriam* and differs in the rest: *Hodie* for
  *Vespere*, *quia veniet Dominus, et salvabit nos* for *quod Dominus eduxerit
  vos de terra Ægypti*, and *eius* for *Domini*. The clause *veniet … et
  salvabit* stands in Isa 35:4 (*Deus ipse veniet, et salvabit vos*), and
  *ipse salvabit nos* in Isa 33:22; these are verbal resemblances recorded for
  research, not identifications.
- **Introit verse.** Agrees with Ps 23:1 from *Domini est terra*; the
  Clementine numbers the title *Prima sabbati. Psalmus David.* into v. 1,
  and the chant omits it.
- **Epistle.** Agrees with Rom 1:1-6 in every word and adds *Domini nostri*
  after *vocati Iesu Christi* at the end of v. 6. There is no *Fratres*.
- **Gradual verse.** Agrees with Ps 79:2-3 except *appare* for *manifestare*,
  and stops at *Manasse*, before the rest of v. 3, *Excita potentiam tuam, et
  veni, ut salvos facias nos*.
- **Alleluia.** No printed citation, and no verse of the Clementine carries
  *crastina die delebitur* or *delebitur iniquitas terrae*; the finding aid's
  `source: composed` is consistent with this search. *Salvator mundi* is the
  Samaritans' title at Jn 4:42, and Zech 3:9 has *auferam iniquitatem terrae
  illius in die una*. A closer resemblance stands outside the canon, in the
  fourth book of Esdras of the Vulgate's appendix, which the 1962 Missal uses
  for other chants: the registered King James text of 2 Esdras 16:52 reads "For
  yet a little, and iniquity shall be taken away out of the earth, and
  righteousness shall reign among you" (tracked artifact
  `…king-james-version.ebible-engkjv.verse-text-41-2-esdras-2a0b513a`, read).
  The tracked Clementine does not hold that book, so its Latin was not
  compared. Any echo is for research to establish, and the record asserts none.
- **Gospel.** Omits the Evangelist's opening clause *Christi autem generatio
  sic erat:* and reads *mater Iesu* for *mater eius*; every other word of
  Mt 1:18-21 agrees. The fulfilment citation of Isa 7:14 follows at
  Mt 1:22-23, outside the lesson.
- **Offertory.** *Tollite* for *Attollite*; every other word of Ps 23:7
  agrees. Ps 23:9 repeats v. 7 word for word in the Clementine; the printed
  citation names v. 7.
- **Communion.** The first clause agrees with Isa 40:5 (*et revelabitur gloria
  Domini*, without *et*). The second does not: the Clementine reads *et videbit
  omnis caro pariter quod os Domini locutum est*, where the chant has *et videbit
  omnis caro salutare Dei nostri*. Lk 3:6, quoting this verse, reads *et videbit
  omnis caro salutare Dei*, and Isa 52:10 and Ps 97:3 end *salutare Dei
  nostri*. The Septuagint form of Isa 40:5 is the one Luke quotes: Brenton's
  English of the Greek, tracked in the library
  (`…septuagint-english-translation.ebible-eng-brenton.verse-text-44-isaiah-35d29327`,
  read), has "and all flesh shall see the salvation of God". The registered
  Greek Septuagint datasets are restricted and were not opened; research
  verifies the Greek in the commentators who quote it. *Nostri* is in neither
  form of the verse.
- **Collect, Secret, Postcommunion.** No appointed biblical quotation. The
  Collect's *venientem quoque iudicem* and the Secret's *adoranda … natalicia*
  are not Vulgate phrases located here; none of the three is a date-page row.

## Other text-bearing parts of this Mass

Fixed or rubrically appointed texts of the 1962 *Ordo Missae*, *Praefationes*
and the rubrics, not proper text. The study refers to them and does not
reproduce the Ordinary. The RGMR numbers were read on PDF 29-33. The *Ordo
Missae* is cited from the registered passages
`…vatican-typica-1962.ordo-missae-ad-gradum`, `…ordo-missae-kyrie-gloria`,
`…ordo-missae-credo` and `…ordo-missae-conclusio`, and the Preface from
`…praefationes-sine-cantu` (Praefatio communis, no. 1086). The Preface was read
here; research confirms the *Ordo Missae* passages before relying on them.

| Place | Text and appointment | Status and source |
|---|---|---|
| Foot of the altar | Ps 42 *Iudica me* through *Oramus te* | Said: none of the exceptions of RGMR 424-425 (PDF 28-29) applies. |
| Introit doxology; Kyrie | *Gloria Patri*; ninefold Kyrie | RGMR 427-428, 430; cued at no. 98. |
| After the Kyrie | *Gloria in excelsis* | **Not said.** RGMR 432 b: omitted in every Mass in violet. The 1862 Pustet prints *Non dicitur Gloria in excelsis* at this place; the 1962 page prints no Gloria rubric. |
| After the Gradual | Alleluia no. 102 | **Not said** on a weekday (printed rubric, above). |
| Gospel and homily | Gospel dialogue; homily | RGMR 471 and 474. |
| After the Gospel | *Credo* | **Not said**: printed rubric after no. 103 and RGMR 475-476. |
| After the Secret | *Praefatio communis*, no. 1086, printed p. 297 (PDF 378, read); sung form *Praefatio ferialis communis*, no. 1071, printed pp. 280-281 (PDF 361-362, read) | Appointed, not chosen: printed direction after no. 105, RGMR 482 and 498. The Trinity Preface replaces it only on a Sunday. |
| Canon | *Te igitur* through the doxology | The one Roman Canon. No proper *Communicantes* or *Hanc igitur*: the Christmas *Communicantes* begins with the night Mass of identity `06`. |
| Conclusion | *Ite, missa est*, *Placeat*, blessing, last Gospel Jn 1:1-14 | RGMR 507-510; no exception applies (no procession follows; the omission of the last Gospel belongs to the third Mass of Christmas, RGMR 510 b). The last Gospel is Ordinary, not proper. |

## Lawful study-text routes

- **Latin, the three orations.** Control: the 1962 page images above, and the
  registered passage `…vatican-typica-1962.temporal-vigil-nativity-lord-orations`
  (verified 2026-09-03). The Latin provenance ledger
  `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` carries
  collated rows for `mass = "vigil-nativity-lord"` Collect, Secret and
  Postcommunion, each `publication_status = "permitted"` at confidence
  `medium`, publishing on the 1862 Pustet (17 U.S.C. 103(b) with a
  public-domain antecedent, as settled in
  `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`),
  with the editorial-projection passages `vigil-nativity-lord-collect`,
  `-secret` and `-postcommunion` of
  `…roman-1962-latin-proper-editorial-projection.editorial-projection-2026-09-03`.
  Each ledger row records that its 1862 reading rests on the text layer alone.
  The 1862 page images were read here (below): the words of all three agree
  with the 1962 apart from orthography (*expectatione*, *natalitia*,
  *cœlesti*, *eumdem*) and pointing; the 1862 ends the Collect and Secret
  *Qui tecum vivit.* and the Postcommunion *Per eumdem Dominum.*, and the 1962 prints the
  conclusions given in the table, which is the length reproduced.
- **Latin, the Alleluia.** The ledger row for `vigil-nativity-lord` Alleluia is
  `permitted` at confidence `high`, publishing on the 1922 Tours Mame (printed
  p. 18, PDF 132), verified against the 1962 by the registered passage
  `…vatican-typica-1962.coldrev-1962-vigil-nativity-alleluia-1962`. The 1862
  Pustet carries the same words (read). Whether the study prints a text not
  said on the date is an authoring choice; its appointment as a Sunday branch
  is part of the inventory either way.
- **Latin, the Introit, Epistle, Gradual, Gospel, Offertory and Communion.**
  The ledger carries no row for these six. Public-domain antecedents:
  - The 1862 Pustet, on the registered page images
    `…pustet-ratisbon-1862.ia-bookreader-leaf-99-fd116c21` (printed p. 14) and
    `…ia-bookreader-leaf-100-bb8919e9` (printed p. 15), read whole here. The
    repository does not carry the image bytes (Git ignores them); copies fetched
    from the recorded URLs on 2026-12-23 matched the registered SHA-256 values. Page 14: heading
    *In Vigilia Nativitatis Domini*, station, Introit (*Exod. 16.*, *Ps. 23.*),
    Collect and Epistle (*c. 1.*). Page 15: Gradual, Alleluia, Gospel,
    Offertory, Secret, Communion and Postcommunion. All ten elements agree in
    words with the 1962 apart from orthography and pointing (*Joseph*, *ejus*,
    *obediendum*, *Spiritu sancto*); the citations are given by chapter only.
    The registered whole PDF
    `…pustet-ratisbon-1862.ia-facsimile-pdf-363d6fc3` cannot serve for p. 15:
    its PDF 101 is a stub and PDF 102 opens *In Nativitate Domini* (read
    2026-12-16, not fetched again). The registered passage
    `…pustet-ratisbon-1862.advent-primer-20261119-nativity-vigil-introit`
    verifies the Introit against the 1962 (located), and
    `…pustet-ratisbon-1862.vigil-nativity-lord-orations` covers the Secret and
    Postcommunion on the text layer only (located). The text layer
    `…pustet-ratisbon-1862.missale-romanum-1862-text-f34bc7cf` holds the
    formulary at about lines 14740-14876 and is OCR, a finding aid only.
  - The 1922 Mame
    (`artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a`,
    fetched 2026-12-23, SHA-256
    `9873693a2937c6a573ed050351b30c545b7464b87b06390785e504fb0aac7005`
    matched), PDF 131-132, printed pp. 17-18, read at 260 dpi: all ten elements
    stand there in the 1962's words, apart from orthography, and with its
    printed citations (*Exodi 16, 6-7*; *Ps. 23, 1*; *Rom. 1, 1-6*; *Exodi 16,
    6 et 7*; *Ps. 79, 2-3*; *Matth. 1, 18-21*; *Ps. 23, 7*; *Isai. 40, 5*). It
    is a second public-domain witness for all six scriptural elements.
- **English, canonical Scripture.** The Douay-Rheims (Challoner,
  `edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`,
  `src/sources/bibles/douay-rheims/`) at the Vulgate loci. It carries the
  Missal's wording at the Introit verse (Ps 23:1, after its title "On the first
  day of the week, a psalm for David."), the Offertory (Ps 23:7, "Lift up your
  gates, O ye princes, and be ye lifted up, O eternal gates: and the King of
  Glory shall enter in."), the body of the Epistle except the Missal's added
  "our Lord" at v. 6, and the Gospel from "When as his mother Mary was espoused
  to Joseph". It does not carry the Introit antiphon and Gradual respond (Exod
  16:6-7 reads "In the evening you shall know that the Lord hath brought you
  forth out of the land of Egypt: And in the morning you shall see the glory of
  the Lord"), the Gradual verse's *appare* (Douay "shine forth"), the Gospel's
  *mater Iesu* or omitted opening clause, or the Communion's second clause (Isa
  40:5, "and all flesh together shall see, that the mouth of the Lord hath
  spoken").
- **English, every element.** F. X. Lasance, *The New Roman Missal*, Benziger
  revision of 1945, prints this Mass as *Christmas Eve* with English beside the
  Latin for all ten elements, in the Missal's own forms where the Douay
  differs: "This day you shall know that the Lord will come, and save us: and in
  the morning you shall see His glory" (Introit; the Gradual renders the same
  respond); "When Mary, the mother of Jesus, was espoused to Joseph" (Gospel);
  "The glory of the Lord shall be revealed; and all flesh shall see the
  salvation of our God" (Communion). Read whole at 220 dpi on the registered scan
  (`artifact.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.internet-archive-facsimile-pdf-6cf3c3d0`,
  SHA-256 `6cf3c3d01b853bc4a35c1cc9b0a4e54a0489a5ccf5d9a742bb681ac10608ce70`
  and 75,268,976 bytes matched on a copy fetched 2026-12-23), printed
  pp. 133-135, PDF 134-136 (counted from 1). The overlay `src/sources/inventories/roman-1962-proper-translations-v1.toml`
  carries public-domain, confirmed rows for the Collect, Secret and
  Postcommunion (Lasance 1945, printed pp. 133-135) and for the Alleluia
  (Lasance 1945 in its 1946 printing, printed p. 134, PDF 144). The other six
  elements have no row; research confirms that the same rights basis covers
  them, from `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`
  (the scan's own `rights_status` is `unresolved`, while the
  overlay rows record `public-domain` for the edition). The Epistle's English
  ends "among whom are you also the called of Jesus Christ" where the Latin
  facing it ends *vocati Iesu Christi Domini nostri*: Lasance's English does not
  carry the Missal's added *Domini nostri* either. The same
  pages carry pre-1960 matter (*Purple*, *Privileged Vigil of the First Class*,
  the direction that on a Sunday the Sunday is commemorated, "Preface for
  Weekdays") that does not govern this study. The Eugene Cummiskey
  *Roman Missal* (Philadelphia 1861), passage
  `…roman-missal-english-laity.philadelphia-1861.nativitas-vigilia`, is a
  further registered public-domain English route for the three orations
  (located).
- English must never be composed to fill a difference.
- **Common Preface.** Appointed by rubric and not reproduced here. Whether the
  study quotes or only cites it is for research.

No source was registered or retained in this stage. The existing library was
read first; what was fetched, in the previous run and this one, were registered
remote scans (1962, 1922, Lasance, and the two 1862 leaves), each matched
against its registered hash, and the live Ordo responses, all held only in
scratch areas. No liturgical owner is
imported: the formulary is printed whole in this leaf's own edition and family,
so there is no shared-formulary Makefile dependency to declare.

Observations about shared records and tools, reported rather than repaired:

- **The 1962 orations passage does not name the Collect.** The locus of
  `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-vigil-nativity-lord-orations`
  names the Secret (p. 16, no. 105) and the Postcommunion (p. 16, no. 107)
  only, yet the provenance ledger's Collect row cites that passage as its
  verification source at "printed p. 15, no. 99". The page image read here
  confirms the Collect at p. 15, no. 99. The repair belongs to that passage
  record, whose fingerprint other bindings pin; research decides whether the
  study needs another verification passage for the Collect.
- **The registered 1862 PDF lacks printed p. 15.** See the 1862 route above.
  The provenance-ledger rows for the three orations, and the finding-aid notes,
  still say their 1862 reading rests on the text layer; the registered leaves
  99 and 100 now supply both page images.
- **The Communion's second clause.** `tools/tpt proper-chronology loci` lists
  `communion dated Is.40.5`. The chant's *salutare Dei nostri* is not the
  Clementine wording of Isa 40:5 (see above). The finding aid follows the
  Missal's printed citation; whether the date record needs more than Isa 40:5
  is for research, after the Greek is checked.
- **The Introit and Gradual respond as Exod 16:6-7.** Both the finding aid and
  `proper-chronology loci` take the printed citation and date the respond as
  Exod 16:6-7, whose narrated setting is the murmuring in the wilderness of Sin
  before the quails and the manna. The chant keeps only the frame of that
  verse. Research decides how the date record and the studies name that
  relation.
- `proper-chronology loci`, run on this checkout, resolves the Introit (Ex
  16:6-7; Ps 23:1), Gradual (Ex 16:6-7; Ps 79:2-3) and Communion (Isa 40:5) as
  `dated`, and the Epistle (Rom 1:1-6), Gospel (Mt 1:18-21) and Offertory (Ps
  23:7) as `composition-only`. The Gospel's row changed with the shared corpus:
  the Nativity is now bound to Mt 1:25 alone, because in vv. 18-24 the angel
  speaks of the birth as future, and no event is bound to the verses this Mass
  reads. The Collect, Alleluia, Secret and Postcommunion are "(no scripture)",
  which matches the record above.
- The finding aid's own note says identity, rank and printed citations were
  read on 2026-08-07 from the text layer and not visually collated. They were
  read on the page images here and agree.
- `tools/tpt calendar-rubrics day` gives the generic I-class ceiling of one
  privileged commemoration (RG 111; RGMR 434 a), while RG 30 says this vigil
  admits none. It does not report the orations *sub unica conclusione*
  discussed under *Local additions*. No commemoration occurs in 2026, so the
  output for the universal calendar is unaffected.
- `tools/commentary-work-index formulary --calendar roman-1962 --mass
  vigil-nativity-lord`, run on this checkout, compares 40 loci and lists none
  on its elements and no structural locus, so the liturgical commentators must
  be searched directly.

## Remaining verification for research

The leaf already holds `propers/retrieved.txt`, `propers/verified.md`, the
chronology record, `research/scope.md`, `research/interpretations.md` and the
binding and disposition records. The tasks listed below were set for the
research stage of this run; `research/scope.md` records what was read and what
is left open.

Three defects this record once listed are closed, as checked in this stage:

- **Chronology.** `proper-chronology record --check` reports the stored
  `research/chronology.toml` current with the corpus, and `research/scope.md`
  section 9 describes the regenerated record.
- **Bindings.** `source-library validate --bindings` accepts all 172 bindings,
  the two Ordo passages (73 and 74) among them.
- **Orations beside the Collect.** `propers/verified.md` and
  `research/scope.md` section 1 now state the limit given under *Local
  additions*.

The tasks, for that verification:

- Confirm the transcription in `propers/verified.md` against PDF 96-97 at
  collation resolution. This stage's reading of the ten elements, with their
  citations, rubrics and conclusions, found no difference in words from it.
- Read each appointed passage in its complete biblical context:
  - Exod 16 whole (Israel's murmuring in the wilderness of Sin, the quails and
    the manna, the glory of the Lord in the cloud at v. 10), for the Introit
    antiphon and Gradual respond, with Isa 35:4 and Isa 33:22 checked only as
    verbal resemblances;
  - Ps 23 whole (Heb. 24), the Lord's earth and the gates lifted for the King
    of glory, for the Introit verse and the Offertory;
  - Ps 79 whole (Heb. 80), the shepherd of Israel enthroned on the cherubim and
    the vine brought out of Egypt, for the Gradual verse, noting that the chant
    stops before v. 3b;
  - Rom 1:1-17, Paul's address and thanksgiving, for the Epistle;
  - Mt 1:1-25, the genealogy, Joseph's dream and the fulfilment of Isa 7:14,
    with Lk 1:26-38 as the parallel annunciation, for the Gospel;
  - Isa 40:1-11 for the Communion, with Lk 3:4-6 (which quotes it) and Isa
    52:10;
  - the Alleluia's resemblances (Jn 4:42; Zech 3:9; and 4 Esdras 16, whose
    Latin the previous run sought and did not find) as echoes only, if the
    study treats a verse not said on this date.
- Verify and complete the passage-by-passage reception sweep recorded in
  `research/scope.md` section 4. The library's own index
  (`src/sources/commentary/fragment-loci/`), queried in the previous run at the
  appointed verses, keys the following; rows support no claim until read. A
  dagger marks a work the version 22 context record did not list for that
  passage.
  - Mt 1:18-21: Jerome, *Commentarii in Matthaeum* I; Chrysostom, *Homiliae in
    Matthaeum* 4; Hilary, *Commentarius in Matthaeum* 1; Augustine, *De
    consensu evangelistarum* II; Ambrose, *De mysteriis* 53; Bernard,
    *Homiliae super Missus est*; Eusebius, *Quaestiones ad Stephanum* 1;
    Origen, *Fragmenta in Matthaeum*; Thomas Aquinas, *Catena aurea*;
    Cornelius a Lapide.
  - Exod 16:6-7: †Bernard, *In vigilia Nativitatis Domini* III.1, on the chant
    itself, registered by the version 22 run; Augustine, *Locutiones in
    Heptateuchum* II.82; Gregory of Nyssa, *De vita Moysis*; Hilary, *Tractatus
    mysteriorum* I.38-39; †Rabanus Maurus, *Commentaria in Exodum*; Cornelius
    a Lapide.
  - Ps 23:1 and 23:7: †Augustine's *Enarratio* (vv. 1-2 and 7-9, now keyed);
    Ambrose, *De mysteriis* 36; Athanasius, *Epistula ad Marcellinum*, and †the
    *Expositiones in Psalmos* under his name; †Robert Bellarmine;
    †Ambrosiaster, *Quaestiones*; †Didymus; Eusebius; †Origen, *Selecta*;
    Theodoret.
  - Ps 79:2-3: Augustine, *Enarrationes* and *Sermo* 46; Robert Bellarmine;
    †the *Expositiones* under the name of Athanasius; Eusebius; †Hesychius;
    †Origen, *Selecta*; Theodoret.
  - Rom 1:1-6: Chrysostom, *Homilies on Romans* 1; †Thomas Aquinas, *Summa
    theologiae* (on 1:3-4); Ambrosiaster; Origen, *Commentarius in Romanos*;
    Theodoret; Cornelius a Lapide; Challoner's note on 1:4.
  - Isa 40:5: Jerome, *Commentarii in Isaiam*; Cyril of Alexandria and Eusebius
    on Isa 40; Eusebius, *Eclogae propheticae*; Cornelius a Lapide.
  Standing is taken from `src/sources/inventories/author-standing-v1.toml`, not
  from this list. The Breviary's Matins lessons for the Vigil were not read
  here; a Breviary lesson is the Office's use of a Father, and research reads
  the underlying work at its own locus.
- Search the liturgical commentators directly, or confirm the search recorded
  in `research/scope.md` section 6 (Rupert of Deutz, Honorius, Sicard,
  Durandus, Schuster, *The Liturgical Year*), adding Anthony of Padua and
  Alphonsus Liguori, and identify each one's Mass by its elements. Where his
  Vigil Mass differs from this one, record it in `research/scope.md`, not in
  the studies.
- Generate the chronology files with `tools/tpt proper-chronology`. No biblical
  date is asserted in this record. The distinct directly appointed passages, in
  Catholic canonical then verse order, are Exod 16:6-7 (Introit antiphon and
  Gradual respond), Ps 23:1 (Introit verse), Ps 23:7 (Offertory), Ps 79:2-3
  (Gradual verse), Isa 40:5 (Communion), Mt 1:18-21 (Gospel) and Rom 1:1-6
  (Epistle); see the observations on the respond and the Communion above.
- Bind the controlling sources in `research/source-bindings.toml` and declare
  the external owners relied on in `research/review-dependencies.toml`. The
  authorities adopted here are the 1962 facsimile artifact and its
  `temporal-vigil-nativity-lord-orations`, `coldrev-1962-vigil-nativity-alleluia-1962`,
  `praefationes-sine-cantu` and *Ordo Missae* passages; the expected-target
  rows; the facsimile-rights inventory; the Latin provenance ledger with its
  editorial-projection passages and the Mame Alleluia passage; the 1862 Pustet
  leaves 99 and 100, its text layer, and its
  `advent-primer-20261119-nativity-vigil-introit` and
  `vigil-nativity-lord-orations` passages; the 1922 Mame scan; the Clementine
  Vulgate and Douay-Rheims editions and the psalm concordance; Lasance 1945
  with the English overlay and its rights inventory; the two registered Ordo
  passages for 24 December 2026; and, as computation inputs,
  `src/sources/calendars/roman-1962/propers.yaml` and `rubrics.yaml`.
