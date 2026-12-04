# Celebration context and complete appointed inventory

Resolved 3 December 2026 for the `proper-study` v20 production of the Claude
1962 leaf, run `8c9751d023c6a0bb`, seeded at commit
`f5339c9335108b1bfe6d8c19cae0a4aa566cfb60`. The production-plan entry of
2026-12-03 in `guidance/liturgy/propers-production-plan.md` (the prose
paragraph and the line "Authorized 2026-12-03: provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/03-third-sunday-of-advent`") opens
this one identity for this one provider, for Sunday 13 December 2026, under the
current three-document contract, as an independent Claude production.
`ARGS.research_handoff` is `none`, so no handoff was supplied. No other
provider's leaf, review or release record was opened, and no postconciliar
record was used: library records that share the key `advent-3` but belong to
the postconciliar coordinates (among them the Veronense, Mame 1922 and
Breviary passages named `gap-campaign-20261114-…advent-3-…` and
`legacy-study-review-20261112-advent-3-…`) are outside this record's evidence.
This provider's Second Sunday of Advent context record (identity `02`) was read
as a model of this record's shape; every locus below was read or located afresh
in this stage. Provider-neutral library records under `src/sources/` are used
as library evidence and are named where used. This record settles what is
studied. The research stage collates the sources and may correct it from
evidence.

In this record "read" means read on a page image; "located" means found on a
text layer and not re-read on an image.

## Publication mode

The section *Reference-only publication scope* of the production plan states
that no reference-only target is currently authorized, and no line of the form
`- Authorized reference-only …` names this provider and identity. This study is
therefore **not** reference-only: the ordinary schema-2 appointed-text mode
applies, with `propers/retrieved.txt` and `propers/verified.md` as a focused
pull and a facsimile-collated transcription under the 1962 profile. The routes
below indicate that every element can be published complete in Latin and in
historical English; research confirms or corrects that before the manifest
declares `complete`.

## Identity, governing books and territory

- Canonical identity:
  `liturgy/roman-rite/1962/propers/temporal/03-third-sunday-of-advent`,
  catalog ID `03`, the Third Sunday of Advent, in the band `01`-`04` of the
  1962 temporal registry in `guidance/liturgy/roman-1962-propers.md`. Calendar
  family `roman-1962`. `tools/check-proper-identity --document … --calendar
  roman-1962` passes ("Identity 03 is registered in the roman-1962 calendar").
  The finding-aid mass index `src/sources/calendars/roman-1962/propers.yaml`
  carries the formulary as `advent-3`, `registry: '03'`, season `advent`. That
  index is a lead and never the source of record for any wording.
- Neighbouring identities, not studied here: `02`, the Second Sunday of Advent,
  which ends with no. 20 immediately above this formulary's heading, and Ember
  Wednesday of Advent (*Feria quarta Quatuor Temporum Adventus*, no. 31),
  which begins immediately after this formulary's Postcommunion. No text of
  either travels into this formulary.
- Governing edition: *Missale Romanum*, editio typica, Typis Polyglottis
  Vaticanis 1962 (`edition.catholic-church.missale-romanum.vatican-typica-1962`),
  controlled on the page images of
  `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
  A local copy of that file matched the registered SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a` and
  82,815,941 bytes before any page was read. Read: PDF 85 and 86 whole at 200
  dpi (the formulary), with 400-dpi crops of the Introit and Collect and of the
  Secret, Communion and Postcommunion; PDF 15, 16 and 18 (the *Rubricae
  generales* on precedence, commemorations and colours), PDF 54 and 55 (the
  *Calendarium* for December) and PDF 520 (13 December in the Sanctorale) at
  170 dpi. Printed front-matter pages run two ahead of the PDF page (PDF 18 is
  printed p. XX); in the Proper of Time, the Prefaces and the Sanctorale the
  PDF page runs 81 ahead of the printed page (PDF 85 is printed p. 4).
- Printed heading and rank: *DOMINICA TERTIA ADVENTUS*, *I classis*, *Statio ad
  S. Petrum*, printed p. 4 (PDF 85). The station is a printed heading of place
  and not an appointed text.
- Formulary boundary: Introit, marginal no. 21, in the lower half of p. 4, to
  the Postcommunion, no. 30, in the right column of p. 5 (PDF 86), after which
  the heading of Ember Wednesday begins. Marginal nos. 21-30, all legible on
  these two pages. The running head of p. 5 is already *Feria IV Quatuor
  Temporum Adventus*; the Alleluia, Gospel, Offertory, Secret, Communion and
  Postcommunion below it belong to this Sunday. The expected-target inventory
  `src/sources/inventories/missal-expected-targets-v1.toml` carries the same
  form, `roman-1962.temporal.advent-3` ("artifact PDF pp. 85–86, printed
  pp. 4–5; numbered units 21–30"), with one slot row per element and a
  `:preface-trinity` appointment row.
- Governing books within that edition: the *Calendarium*; the *Rubricae
  generales* (part I of the 1960 code as printed, cited RG); the *Rubricae
  generales Missalis romani* (part III, cited RGMR); the *Ordo Missae*; the
  *Praefationes*; the Proper of Time; the Sanctorale (for the feast this Sunday
  excludes). Part II of the code, the Breviary rubrics (nn. 138-268), is not
  printed in the Missal (PDF 18: *Hic omittuntur*); the one rule of it used
  below is cited from the promulgating *Acta*.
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
- Season: *Tempus Adventus* (RG 71, printed p. XV, PDF 13, located).
- Homily audience for the later homily stage: adult parish assembly
  (`ARGS.audience`). RGMR 474 (printed p. XXXIII, PDF 31, located) places a
  brief homily after the Gospel, especially on Sundays; it adds no text to this
  inventory.

## Occurrence on 13 December 2026

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
roman-1962 --date 2026-12-13 --json` returns `appointed: null`, `ranked:
false`, season `advent` and nothing unresolved, with two candidates:
`advent-3`, "Third Sunday of Advent", rule "First Sunday of Advent +14", and
the fixed-date `s-luciae-virginis-martyris`, rank `III`. The day layer ranks
nothing. Recomputed here: 1 January 2026 is a Thursday, so the year's dominical
letter is *D*, and the *Calendarium* gives 13 December the letter *d*. The
First Sunday of Advent is the Sunday on or nearest 30 November (RG 20, printed
p. XIII, PDF 11, located), 29 November in 2026; 13 December is the third.

**The calendar of the day.** The *Calendarium*, printed p. LIII (PDF 55), read:
13 December, epact *VIII*, letter *d*, *Idib.*, *S. Luciae Virg. et Mart., III
classis*. The Sanctorale prints her own Mass at *Die 13 decembris*, printed
p. 439 (PDF 520), read: Introit *Dilexisti iustitiam*, no. 1890, Oratio
*Exaudi nos, Deus salutaris noster*, no. 1891.

**Precedence.** `tools/tpt calendar-rubrics day --calendar roman-1962 --date
2026-12-13 --json` could not be run in this stage: on every try it refused
with "no rubrics file … run `calendar-rubrics structure` first", because the
generated product was absent while a browser-products build was running, and
this stage starts no build. (Research, 3 December 2026: it now runs, and returns the
Sunday at row 6 with St Lucy at row 24.) The result rests on the printed rubrics:

- RG 11 a (printed p. XII, PDF 10, located): the Sundays I-IV of Advent are of
  the I class, as the printed heading also says.
- RG 15 (same page, located): a I-class Sunday is preferred in occurrence to
  any feast. Its one exception, the Immaculate Conception on an Advent Sunday,
  does not arise: 8 December 2026 is a Tuesday.
- RG 91 (printed p. XVII, PDF 15, read): the Sundays of Advent stand at row 6,
  III-class feasts of the universal calendar at row 24.
- RG 95 (same page, read): only I-class feasts are transferred; others that a
  higher Office accidentally impedes are commemorated or omitted that year,
  according to the rubrics.
- RG 107-111 (printed p. XVIII, PDF 16, read): the privileged commemorations
  are listed at RG 109 and a III-class saint's feast is not among them; RG
  111 a admits on I-class days no commemoration except one privileged. RGMR
  434 a (printed p. XXXI, PDF 29, located) says the same of the orations.

St Lucy is therefore omitted in 2026 and not commemorated at any Mass of this
Sunday, low, sung or conventual. No privileged commemoration occurs on the day.

The result has no branch of text: one formulary, one Collect, one Secret, one
Postcommunion, in every Mass.

**Colour, which is a choice.** Violet is the colour of the Office and Mass of
the season (RG 128 a); rose vestments *may* be used on this Sunday, in the
Office and Mass of the Sunday only (RG 131: *adhiberi possunt … in Officio et
Missa diei dominici tantum*; printed p. XX, PDF 18, read). The study may say
that rose is permitted; it may not say that it is required or that a given
church uses it. The choice changes no text. In particular the *Gloria in
excelsis* is omitted under either colour (see below).

**Local additions, not computed.** An *oratio imperata* is prohibited on all
I-class days (RGMR 457 d, printed p. XXXII, PDF 30, located). Orations under
one conclusion that depend on a local or personal fact (a ritual oration, RGMR
447; the Pope's or diocesan bishop's anniversary, 449; the celebrant's
ordination anniversary, 451; a wedding, 380, PDF 25) are outside the universal
formulary. II-class votive Masses, among them those of an external solemnity
(RGMR 342 d, 360), are permitted only on days of the II, III and IV class
(RGMR 341, PDF 23, located), so none displaces this Sunday's Mass by that title.

**Dated official witnesses.** Two dated Ordos of institutes that celebrate with
the 1962 books were read live on 2026-12-03. Neither response is retained or
registered in this stage; both are held only in this run's scratch area.

- FSSP France, *Ordo du mois*, <https://www.fssp.fr/ordo-du-mois/>, response
  165,312 bytes, SHA-256
  `672b9f0a5e4a158f12dead045373285c01802b87b74919956b5f3c3323293476`, under
  *ordo du mois de décembre 2026*: *Dimanche 13 décembre* — *3e dimanche de
  l'Avent (1ère classe, Rose)*. It names no commemoration; a one-line entry's
  silence proves nothing either way. The library already registers an earlier
  state of the same page for this date,
  `passage.fssp-france.ordo-du-mois.2026-11-29-web.advent-3-2026-12-13`, which
  reports the same entry.
- ICRSP France, *Ordo*, <https://icrspfrance.fr/ordo.php?d=2026-12-13>,
  response 120,611 bytes, SHA-256
  `8a272a421136fd856e89ba4f11276e8c03fbb7adc695f1b77b5a3fd4f3b1be13`:
  *dimanche 13 décembre 2026* — *IIIᵉ Dimanche de l'Avent, dit de "Gaudete"*, I
  class, *ornements rose ou violet*; Gloria marked as not said, Credo said,
  *Or. pro Papa*, Trinity Preface; *Orgues & Fleurs permises (pas de reliques
  néanmoins)*; Mass *Messe propre (Gaudete)*. St Lucy is not named in the
  month's listing. The library registers the edition and artifact of an earlier
  state (`edition.icrsp-france.ordo.2026-12-01-web`) without a passage.

Computation, the printed rubrics and calendar, and both witnesses agree on the
formulary and its class, and the ICRSP entry also on the choice of colour, the
omitted Gloria, the Credo and the Preface. The FSSP entry's bare *Rose* reports
its choice. The ICRSP *Oratio pro Papa* is an institute observance that the
books do not appoint on this date by universal rubric, and it is not imported.
Organ and flowers on this Sunday were not traced to a 1962 locus here.

## Appointed proper

Every element is required on this Sunday and none has an alternative within the
formulary. The one conditional rubric on the page, which drops the Alleluia,
applies only to Advent ferias that repeat this Mass. Loci are the printed page
and marginal number of the controlling edition. Psalms are cited in the
Missal's Vulgate numbering, with the Hebrew number of the repository's psalm
concordance
(`src/sources/works/english-college-of-douay/douay-rheims-bible/editions/challoner-gutenberg-1581/artifacts/psalm-numbering-ee3c7757/psalm-numbering.tsv`,
SHA-256 `535761886df263b55bf39aa6c5f8ec1a4997abd6c33627c50518d65a0965b721`
recomputed) in parentheses. Both psalms have their inscription as v. 1 in the
Vulgate, so most English Bibles number one verse lower: Vg. 79:2-3 is English
80:1-2, and Vg. 84:2-3 is English 85:1-2.

| Order and key | Element and printed locus | Liturgical place, extent and boundary |
|---|---|---|
| 1 `introit` | *Ant. ad Introitum* *Gaudete in Domino semper*, printed *Phil. 4, 4-6*; verse *Ps. 84, 2* (85:2); p. 4 left column, no. 21 | Entrance chant (RGMR 427, PDF 29, located): antiphon *Gaudete in Domino semper: iterum dico, gaudete. Modestia vestra nota sit omnibus hominibus: Dominus enim prope est. Nihil solliciti sitis: sed in omni oratione petitiones vestrae innotescant apud Deum*; psalm verse *Benedixisti, Domine, terram tuam: avertisti captivitatem Iacob*; *V. Gloria Patri.* as a cue. |
| 2 `collect` | *Oratio* *Aurem tuam, quaesumus, Domine*; p. 4 left column, no. 22 | First and only oration. Asks the Lord to turn his ear to our prayers and to lighten the darkness of our mind by the grace of his visitation. Printed conclusion *Qui vivis et regnas cum Deo Patre in unitate.*: the prayer is addressed to the Son. |
| 3 `epistle` | Phil 4:4-7, printed *Phil. 4, 4-7*; p. 4 right column, no. 23 | *Lectio Epistolae beati Pauli Apostoli ad Philippenses*. Opens *Fratres: Gaudete in Domino semper*; ends *in Christo Iesu Domino nostro.*, the end of v. 7. It contains the whole of the Introit's passage and one verse more. No shorter form. |
| 4 `gradual` | *Graduale*, printed *Ps. 79, 2, 3 et 2* (80:2, 3, 2); p. 4 right column, no. 24 | After the Epistle: respond *Qui sedes, Domine, super Cherubim, excita potentiam tuam, et veni*; verse *Qui regis Israel, intende: qui deducis, velut ovem, Ioseph*. The respond takes the last clause of v. 2 and the middle of v. 3; the verse goes back to the opening of v. 2. |
| 5 `alleluia` | *Alleluia, alleluia. V. Excita, Domine, potentiam tuam*, no printed citation; the words are Ps 79:3 (80:3); p. 5 left column, no. 25 | *Excita, Domine, potentiam tuam, et veni, ut salvos facias nos. Alleluia.* Required on the Sunday. The rubric printed before it, *In feriis Adventus, quando per hebdomadam adhibetur Missa de dominica, non dicitur Alleluia, nec versus sequens, sed tantum graduale*, governs only ferias. No Tract and no Sequence. |
| 6 `gospel` | Jn 1:19-28, printed *Io. 1, 19-28*; p. 5 left column, no. 26 | *Sequentia sancti Evangelii secundum Ioannem*. Opens *In illo tempore: Miserunt Iudaei ab Ierosolymis sacerdotes et levitas ad Ioannem*; carries the first questioning, in which John denies that he is the Christ, Elias or the prophet (vv. 19-21), his answer that he is the voice of one crying in the desert (vv. 22-23), and the second, on why he baptizes, with his word about the one who has stood in their midst and whom they do not know (vv. 24-27); ends with the place, Bethania beyond the Jordan (v. 28). Printed *Credo.* follows. No shorter form. |
| 7 `offertory` | *Ant. ad Offertorium* *Benedixisti, Domine, terram tuam*, printed *Ps. 84, 2*; the words are Ps 84:2-3a (85:2-3a); p. 5 left column, no. 27 | *Benedixisti, Domine, terram tuam: avertisti captivitatem Iacob: remisisti iniquitatem plebis tuae.* Its first two clauses are the Introit's psalm verse; the third is the first clause of v. 3, beyond the printed citation. |
| 8 `secret` | *Secreta* *Devotionis nostrae tibi*; p. 5 right column, no. 28 | Said secretly (RGMR 480-481, PDF 32, located). Asks that the sacrifice of our devotion be offered to the Lord continually, so that it may carry out what was instituted in the sacred mystery and wonderfully work his salvation in us. Printed conclusion *Per Dominum.* Followed by the direction *Praefatio de Ssma Trinitate.* |
| 9 `communion` | *Ant. ad Communionem*, printed *Isai. 35, 4*; p. 5 right column, no. 29 | *Dicite: pusillanimes, confortamini et nolite timere: ecce Deus noster veniet, et salvabit nos.* |
| 10 `postcommunion` | *Postcommunio* *Imploramus, Domine, clementiam tuam*; p. 5 right column, no. 30 | Implores the Lord's clemency, that these divine helps may prepare us, cleansed from our vices, for the feasts to come (*ad festa ventura*). Printed conclusion *Per Dominum.* |

The descriptions of the orations in this table are working descriptions for the
record, not translations for publication.

The formulary prints no Tract, Sequence, prophecy, proper *Communicantes* or
*Hanc igitur* (RGMR 501, PDF 32, located), *Oratio super populum*, second or
third oration, blessing, or alternative reading. The second and third orations
that the 1862 and 1945 witnesses direct by cross-reference belong to pre-1960
rubrics and are not part of the 1962 formulary.

### Wording against the Clementine Vulgate

Compared word by word with the tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`, chapter files under
`src/sources/bibles/clementine-vulgate/chapters/`), after normalising i/j,
ligatures and accents and ignoring pointing and capitals. These are
observations about wording and boundary; no origin is asserted for any of them.

- **Introit antiphon.** Against Phil 4:4-6 it adds *enim* (*Dominus enim prope
  est*) and omits *et obsecratione, cum gratiarum actione*. The rest agrees.
- **Introit verse.** Agrees with Ps 84:2 in every word.
- **Epistle.** Adds *Fratres* at the head and *Domino nostro* at the end. It
  reads *Dominus prope est* without the Introit's *enim*, as the Clementine
  does. Otherwise only spelling differs (*exsuperat*, *intellegentias*). So one
  Mass carries the sentence twice, with the causal word in the chant and
  without it in the lesson.
- **Gradual.** The respond joins *Qui sedes super cherubim* (79:2), adding
  *Domine* and omitting *manifestare*, to *excita potentiam tuam, et veni*
  (79:3), omitting *coram Ephraim, Beniamin, et Manasse* and *ut salvos facias
  nos*. The verse agrees with the opening of 79:2.
- **Alleluia.** Agrees with the close of Ps 79:3 and adds *Domine*; it supplies
  the purpose clause, *ut salvos facias nos*, that the Gradual omits.
- **Gospel.** *In illo tempore: Miserunt Iudaei … ad Ioannem* stands for the
  Clementine's *Et hoc est testimonium Ioannis, quando miserunt Iudaei … ad
  eum*, so the Evangelist's own title for the scene, "this is the testimony of
  John", is not heard. Every other word agrees.
- **Offertory.** Agrees with Ps 84:2 and the first clause of 84:3, and stops
  before *operuisti omnia peccata eorum*.
- **Communion.** Isa 35:4 reads *Dicite pusillanimis: Confortamini, et nolite
  timere: ecce Deus vester ultionem adducet retributionis; Deus ipse veniet, et
  salvabit vos*. The antiphon has *pusillanimes* (the fainthearted are
  addressed, not spoken of), *Deus noster* and *salvabit nos* for *vester* and
  *vos*, and omits *ultionem adducet retributionis; Deus ipse*.

## Other text-bearing parts of this Mass

Fixed or rubrically appointed texts of the 1962 *Ordo Missae*, *Praefationes*
and appendix, not proper text. The study refers to them and does not reproduce
the Ordinary. RGMR numbers were located on the text layer (PDF 29, 31-33). The
*Ordo Missae* is cited from the registered passages
`…vatican-typica-1962.ordo-missae-ad-gradum`, `…ordo-missae-kyrie-gloria`,
`…ordo-missae-credo` and `…ordo-missae-conclusio`, which research confirms
before relying on them.

| Place | Text and appointment | Status and source |
|---|---|---|
| Before the principal Mass, where used | *Asperges me* with the Sunday blessing of water | A Sunday rite outside the Mass and this formulary; not in the appointed inventory. |
| Foot of the altar | Ps 42 *Iudica me* through *Oramus te* | Said: RGMR 425's omissions do not include Advent. |
| Introit doxology; Kyrie | *Gloria Patri*; ninefold Kyrie | RGMR 427-428, 430; cued at no. 21. |
| After the Kyrie | *Gloria in excelsis* | **Not said.** RGMR 432 a omits it when the *Te Deum* is omitted at Matins, which is so in the Office of the season from the First Sunday of Advent to the Vigil of the Nativity (*Rubricae Breviarii*, n. 238 a, *AAS* 52 [1960] 637, located on the text layer of the registered `artifact.holy-see.acta-apostolicae-sedis.volume-52-1960.vatican-ocr-pdf-c734079d`, SHA-256 matched; that artifact is an OCR re-typesetting, so research reads the microfilm facsimile registered beside it before quoting the rule). RGMR 432 b omits it whenever violet is worn. The first rule, not the second, covers a Mass in rose. This formulary's own pages print no Gloria rubric. |
| Gospel and homily | Gospel dialogue; homily | RGMR 471 and 474. |
| After the Gospel or homily | *Credo* | Said: printed *Credo.* after no. 26 and RGMR 475 a. |
| After the Secret | *Praefatio de Ss.ma Trinitate*, no. 1082, printed p. 293 (PDF 374, located) | Appointed, not chosen: printed direction after no. 28 and RGMR 494 b, *tamquam de Tempore in dominicis Adventus*. |
| Canon | *Te igitur* through the doxology | The one Roman Canon. No alternative Eucharistic Prayer and no proper insertion (RGMR 500-501). |
| Conclusion | *Ite, missa est*, *Placeat*, blessing, last Gospel Jn 1:1-14 | RGMR 507-509; no omission case of RGMR 510 applies. The day's Gospel, Jn 1:19-28, and the last Gospel come from one chapter. The last Gospel is Ordinary, not proper. |

## Lawful study-text routes

- **Latin, the three orations and the Alleluia.** Control: the 1962 page images
  above, and the registered passages
  `…vatican-typica-1962.temporal-advent-3-orations` and
  `…vatican-typica-1962.phase5-latin22-advent-3-alleluia`. The Latin provenance
  ledger `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml`
  carries collated rows for `mass = "advent-3"` Collect, Secret, Postcommunion
  and Alleluia, each `publication_status = "permitted"` at confidence `high`,
  publishing on the 1862 Pustet (17 U.S.C. 103(b) with a public-domain
  antecedent, as settled in
  `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`). The
  words of all four were compared here on the 1862 page images (below) and
  agree; the Collect's 1862 conclusion cue is the shorter *Qui vivis et regnas
  cum Deo Patre.*
- **Latin, the Introit, Epistle, Gradual, Gospel, Offertory and Communion.** The
  ledger carries no row for these six. The 1962 readings have a registered
  text-free collation,
  `…vatican-typica-1962.temporal-advent-3-scriptural-propers-and-rubrics-collation-2026-12-01`.
  Public-domain antecedents:
  - The 1862 Pustet, read here on the page images of the registered scan
    (`artifact.catholic-church.missale-romanum.pustet-ratisbon-1862.ia-facsimile-pdf-363d6fc3`,
    SHA-256 `363d6fc3f556bf596f3b56d4efcb7be849b7e9904304ba886b7977c39e8f7474`
    matched; PDF 91-92, printed pp. 5-6): the Introit, Gradual, Gospel and
    Offertory agree with the 1962 in words, apart from orthography and
    pointing. **It is not a word-for-word antecedent of two elements**: its
    Epistle reads *Dominus enim prope est* where the 1962 omits *enim*, and its
    Communion reads *Dicite pusillanimis: Confortamini* where the 1962 has
    *Dicite: pusillanimes, confortamini*.
  - The 1922 Mame
    (`edition.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam`),
    whose passage `…temporal-advent-3-ten-propers-collation-2026-12-01` records
    all ten bodies as word-for-word identical with the 1962, including those
    two readings (printed pp. 6-7, PDF 120-121). That is the route for the
    Epistle and the Communion. (Research, 3 December 2026: the pages are now read,
    and all ten elements agree with the 1962. See `propers/verified.md`.)
- **English, canonical Scripture.** The Douay-Rheims (Challoner,
  `edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`)
  at the Vulgate loci. It carries the Missal's wording at the Introit verse and
  the Offertory (Ps 84:2-3a), the Gradual's verse (Ps 79:2a) and the body of the
  Epistle and Gospel. It does not carry it at the Introit antiphon (no *for*, and
  the two phrases the chant omits), the Gradual's respond and the Alleluia (no
  *O Lord*), the openings of the lessons, the Epistle's close, or the Communion
  (Isa 35:4, "Say to the fainthearted … God himself will come and will save
  you").
- **English, every element.** F. X. Lasance, *The New Roman Missal*, Benziger
  revision of 1945, prints this Mass with English beside the Latin for all ten
  elements, in the Missal's own forms where the Douay differs: "for the Lord is
  nigh" in the Introit and "The Lord is nigh" in the Epistle; "Say, ye
  faint-hearted, take courage, and fear not, behold our God will come and will
  save us" in the Communion. Read here at 130 dpi on the registered scan
  (`artifact.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.internet-archive-facsimile-pdf-6cf3c3d0`,
  SHA-256 `6cf3c3d01b853bc4a35c1cc9b0a4e54a0489a5ccf5d9a742bb681ac10608ce70`
  matched), printed pp. 110-113, PDF 111-114. The overlay
  `src/sources/inventories/roman-1962-proper-translations-v1.toml` carries
  public-domain, confirmed rows for the Collect (p. 110), Alleluia (p. 111),
  Secret (p. 112) and Postcommunion (p. 113); the other six elements have no
  row, and research confirms the same rights basis for them. Lasance ends the
  Collect *Who livest.*, with the shorter Latin cue *Qui vivis*; no longer
  English ending may be supplied. The same pages carry pre-1960 matter (*Sunday
  of the Second Class*, added orations) that does not govern this study.
- English must never be composed to fill a difference.
- **Trinity Preface.** Appointed by rubric and not reproduced here. Whether the
  study quotes or only cites it is for research.

No source was registered or retained in this stage. The existing library was
read first; what was fetched were the two live Ordo responses identified above.
No liturgical owner is imported: the formulary is printed whole in this leaf's
own edition and family, so there is no shared-formulary Makefile dependency to
declare.

Observations about shared records and tools, reported rather than repaired:

- The finding aid marks the Alleluia `source: composed`, although its words are
  Ps 79:3 with *Domine* added. `tools/tpt proper-chronology loci` therefore
  reports the Alleluia as "(no scripture)". No passage is lost from the date
  page's range, because the Gradual carries Ps 79:2-3, but the Alleluia is not
  named among the elements that use it.
- `proper-chronology loci` resolves the Gospel as `composition-only`: the shared
  corpus gives no date for the narrated embassy to John. (Research, 3 December 2026:
  a dated event has been added; see `research/scope.md` 9.1.)
- At 400 dpi the mark after *quaesumus* in the 1962 Secret prints as a point,
  not a comma (*quaesumus. Domine*); the ledger and finding aid set a comma. The
  sense and the 1862 require no stop there; research records the normalisation
  in `propers/verified.md`.
- `tools/tpt calendar-rubrics day` was unavailable, as stated above; it now runs.
- `tools/commentary-work-index formulary --calendar roman-1962 --mass advent-3`
  compares 40 loci and lists none, so the liturgical commentators must be
  searched directly. (Research, 3 December 2026: done; see `research/scope.md` 6.)

## Remaining verification for research

Research, 3 December 2026: this list is kept as it was written. What was done, and
what was not, is in `research/scope.md` and `propers/verified.md`. The organ and
flowers remain without a source for 1962, and no document states them.

- Collate every element at 200 and 400 dpi against PDF 85-86, and write
  `propers/retrieved.txt` and `propers/verified.md`. Read Mame 1922, PDF
  120-121, first for the Epistle and Communion, whose Latin publication basis
  depends on it. Read Lasance's English at full resolution.
- Read each appointed passage in its complete biblical context:
  - Phil 4:4-7 within Phil 3:1-4:9 and the whole letter, written from
    imprisonment, for the Introit and Epistle;
  - Ps 84 whole, thanks for a past restoration joined to a prayer for a new
    one, for the Introit verse and Offertory;
  - Ps 79 whole, the prayer to the shepherd of Israel over the ravaged vine, for
    the Gradual and Alleluia;
  - Jn 1:19-28 within Jn 1:1-34, with Isa 40:3 (cited in v. 23), Mal 4:5-6 and
    Deut 18:15-19 (behind the questions about Elias and the prophet), Mt 11:14
    and 17:10-13 (Elias), the Synoptic parallels on John's baptism, and the
    textual question of *Bethania* in v. 28;
  - Isa 35 whole, with the healing of the blind, deaf and lame that follows v. 4,
    for the Communion.
- Run the passage-by-passage reception sweep. Held commentary that the library's
  own index (`src/sources/commentary/fragment-loci.yaml`) keys to these
  passages, none of it yet read for this study and supporting no claim until
  read:
  - Jn 1:19-28: Gregory the Great, *Homiliae in Evangelia* 7 (with the Breviary's
    seventh lesson of this Sunday); Augustine, *In Iohannis evangelium* 4;
    Origen, *In Iohannem*, on v. 28;
  - Phil 4:4-9: Chrysostom, *Homilies on Philippians* 14;
  - Ps 79:2-3: Augustine, *Enarratio*; Bellarmine;
  - Ps 84:2-3: Augustine, *Enarratio*; Cassiodorus; Bellarmine;
  - Isa 35:3-10: Jerome, *In Isaiam*.
  The Breviary's fourth to sixth lessons of this Sunday are from a sermon of
  Leo the Great on the December fast. Works of Chrysostom, Cyril of Alexandria,
  Bede, Alcuin, Theodoret, Theophylact, Thomas Aquinas, Cornelius a Lapide,
  Bernard and others stand under `src/sources/works/` and need their own search.
  A Breviary lesson is the Office's use of a Father; research reads the
  underlying work at its own locus.
- Search the liturgical commentators directly (Rupert of Deutz, Honorius,
  Sicard, Durandus, Schuster, *The Liturgical Year*, Anthony of Padua, Alphonsus
  Liguori), and identify each one's Mass by its elements, not its Sunday number.
- Generate `research/chronology.toml` and `research/chronology-annotations.tex`
  with `tools/tpt proper-chronology`. No biblical date is asserted in this
  record. The distinct directly appointed passages, in Catholic canonical then
  verse order, are Ps 79:2-3 (Gradual; Alleluia at 79:3), Ps 84:2-3 (Introit
  verse at 84:2; Offertory), Isa 35:4 (Communion), Jn 1:19-28 (Gospel) and Phil
  4:4-7 (Epistle; Introit at 4:4-6).
- Register a dated edition and passage for 13 December 2026 if the study relies
  on either Ordo beyond the state already registered.
- Trace organ, flowers or the name "Gaudete Sunday" to an exact source before
  any document states them; nothing in this record supplies one for 1962.
- Bind the controlling sources in `research/source-bindings.toml` and declare
  the external owners relied on in `research/review-dependencies.toml`. The
  authorities adopted here are the 1962 facsimile artifact and its three
  `advent-3` passages; the expected-target rows; the facsimile-rights inventory;
  the Latin provenance ledger with its editorial-projection passages; the 1862
  Pustet scan and text artifacts; the 1922 Mame passage; the Clementine Vulgate
  and Douay-Rheims editions and the psalm concordance; Lasance 1945 with the
  English overlay; the 1960 *Acta* for n. 238; and, as computation inputs,
  `src/sources/calendars/roman-1962/propers.yaml` and `rubrics.yaml`.
