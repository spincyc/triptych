# Celebration context and complete appointed inventory

Resolved 16 December 2026 in Claude's unfinished `proper-study` v22 run
`cc7705b5ed2c972f`; checked and corrected on 23 December 2026 in the v23 run
`a6bf0c92ed8c49e4`; checked again on 30 December 2026 in the v26 run
`a189111654698929`, which ended in its research reviews; and tested once more on
that day for the present v26 run, `3ce678a2dc28bca0`, seeded at commit
`3692f014b40b3d777f74618b0e1e0afdd2afebc6`. No result of an earlier run counts as
accepted in this one. The production-plan entry of
2026-12-16 in `guidance/liturgy/propers-production-plan.md` (the prose
paragraph on Claude's Christmas proper studies and the line "Authorized
2026-12-16: provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/11-holy-family`") opens this identity
for this provider, "the Holy Family on the first Sunday after the Epiphany (10
January 2027)", under the current three-document contract, as an independent
Claude production; the same paragraph states that no other provider's leaf of
the identity is an input. `ARGS.research_handoff` names
`workflows/handoffs/claude-christmas-propers-2026-12-23/t11.md`, the stage notes
of the 23 December run, which describe the leaf as it was then. They were read
as leads and reports, not as acceptance. No other provider's leaf, review or
release record of this identity was opened, and no postconciliar record was
used: the postconciliar Holy Family (`pc-s06`) and its inventory rows are
another family's object and are outside this record's evidence. Provider-neutral
library records under `src/sources/` are used as library evidence and are named
where used. This record settles what is studied. The research stage collates the
sources and may correct it from evidence.

In this record "read" means read on a page image. Every 1962 page cited below was
read on 23 December 2026, except where another reading is named; PDF 48, 123 and
1040, cited only for a page number or a boundary, were checked on the text layer.

For the present run every page was opened again in newly fetched copies whose hashes
matched. Read on page images: the formulary (PDF 120-121) in 400-dpi crops of each
column; PDF 119, 122 and 366 whole; the January *Calendarium* (PDF 47); the rubrics
cited from PDF 10, 15, 17, 23, 24 and 29-32; the head of PDF 1039; the 1922 Mame, PDF
614-616, at 480 dpi; and Lasance, PDF 179-183 and 196-197, at 220 dpi. Checked on the
text layer only: PDF 11, 13, 14, 16 and 33.

### What the later checks changed

On 23 December:

- The rubrics that the first record had only located on the text layer were read
  on the page images. All stand.
- Saturday 9 January 2027 is not a feria with the Mass of the Epiphany, as the
  first record implied, but the Office and Mass of our Lady on Saturday (RG 78).
- An external solemnity of the Epiphany replaces this formulary at no more than
  two Masses (RGMR 360-361); the first record gave no limit.
- RG 119 prints its first item as *d)* for *a)*.
- The ground of the Gloria is now sourced, and the Missal's own assignment of the
  sprinkling to Sunday is recorded, so neither is left open.
- The dated witnesses were read again; the library now registers a second state
  of the ICRSP page.

On 30 December nothing in the identity, occurrence, inventory or boundaries
changed. Corrected were:

- The shared ledgers now carry rows for the five chants, in Latin and in
  English. The study-text routes below use them. The Epistle and the Gospel
  still have none.
- The dated witnesses were read a third time.
- The verification list at the end no longer names faults that the 23 December
  research repaired.

For the present run nothing in the identity, occurrence, inventory, order or
boundaries changed, and no word of the appointed Latin. Corrected were:

- The ground of an external solemnity of the Epiphany. RGMR 358 i, a feast kept with a
  particular concourse of the people, is itself one of the cases that hold *ipso
  iure*; the earlier record set it against them.
- The local additions now name the priest's own ordination anniversary, the
  Sunday for the missions and an impeded votive Mass, which RGMR 451, 453 and 343 c
  allow under one conclusion, and the other votive Masses of the II class that RGMR
  341-342 allow on this day.
- The paschal verse also leaves out the first clause of Col 3:3.
- Lasance's scan is of a printing of about 1955-56 of the 1945 revision.
- In propers/verified.md: four accents in the appointing rubric, two differences of
  pointing in the Mame, one capital in Lasance's Gospel.
- The lists of remaining work, which described the leaf before the earlier runs'
  research, are replaced by its present state.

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

- Canonical identity: `liturgy/roman-rite/1962/propers/temporal/11-holy-family`,
  catalog ID `11`, "Holy Family (First Sunday after the Epiphany)", in the band
  `07`-`12` of the 1962 temporal registry in
  `guidance/liturgy/roman-1962-propers.md`. Calendar family `roman-1962`.
  `tools/check-proper-identity --document … --calendar roman-1962` passes
  ("Identity 11 is registered in the roman-1962 calendar"). The finding-aid
  mass index `src/sources/calendars/roman-1962/propers.yaml` carries the
  formulary as `holy-family`, `registry: '11'`, season `epiphanytide`. That
  index is a lead and never the source of record for any wording.
- Neighbouring formularies, not studied here: the Epiphany (`10`), whose
  Postcommunion, no. 260, ends printed p. 38 immediately before this
  formulary's opening rubric; and the *Missa dominicae primae post
  Epiphaniam* (*In excelso throno*, nos. 273-282, printed pp. 40-42), which the
  Missal prints immediately after this formulary's Postcommunion for the ferias
  of the following week. That Mass is the finding aid's
  `mass-of-the-first-sunday-after-epiphany`, an alternative formulary with no
  catalog identity of its own. It carries the same Gospel, Lk 2:42-52, under
  the same opening (no. 278, printed p. 41, PDF 122, read). No text of either
  neighbour travels into this formulary.
- Governing edition: *Missale Romanum*, editio typica, Typis Polyglottis
  Vaticanis 1962 (`edition.catholic-church.missale-romanum.vatican-typica-1962`),
  controlled on the page images of
  `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`,
  which the library records as remote and holds no bytes of.
  A copy fetched from the registered `source_url` matched the registered
  SHA-256 `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`
  and 82,815,941 bytes before any page was read, on 16 and 23 December 2026 and
  twice, for two runs, on 30 December. Read on the second date: PDF 120 and 121
  whole at 260 dpi (the formulary); PDF 119 and 122 at 170 dpi (the end of the
  Epiphany with its rubrics; the following Sunday Mass); PDF 47 (the *Calendarium* for January), 366 (the Preface), 10,
  13, 15, 16, 17 (the *Rubricae generales*), 23, 24 and 29-33 (the *Rubricae
  generales Missalis romani*) at 190 dpi; PDF 11 and 14 at 130 dpi; PDF 1039 at
  150 dpi (the blessing of water). In the Proper of Time and the Prefaces the PDF
  page runs 81 ahead of the printed page (PDF 120 is printed p. 39; PDF 366 is
  printed p. 285). In the front matter the offset is not uniform: the rubrics run
  two behind (PDF 15 is printed p. XVII), the *Calendarium* two ahead (PDF 47 is
  printed p. XLV, PDF 48 p. XLVI).
- Printed heading and rank: *Dominica I post Epiphaniam* / *SANCTAE FAMILIAE
  IESU, MARIAE, IOSEPH* / *II classis*, printed p. 39 (PDF 120). The running
  head of p. 39 is *Sanctae Familiae Iesu, Mariae, Ioseph*; that of p. 40 is
  already *Dominica I post Epiphaniam*. No station is printed.
- Formulary boundary: a rubric at the head of the left column of p. 39 (no
  marginal number), then the heading, then the Introit, marginal no. 261, to
  the Postcommunion, no. 272, and its two closing rubrics in the right column of
  p. 40 (PDF 121), after which the heading *MISSA DOMINICAE PRIMAE post
  Epiphaniam* begins. Marginal nos. 261-272, all legible. The
  expected-target inventory `src/sources/inventories/missal-expected-targets-v1.toml`
  carries the same form, `roman-1962.temporal.holy-family` ("artifact PDF
  pp. 120–121, printed pp. 39–40; numbered units 261–272"), with one slot row
  per element, slot rows for the conditional Tract (266) and paschal Alleluia
  (267), and an appointment row `:preface-epiphany`.
- Governing books within that edition: the *Calendarium*; the *Rubricae
  generales* (part I of the 1960 code as printed, cited RG); the *Rubricae
  generales Missalis romani* (part III, cited RGMR); the *Ordo Missae*; the
  *Praefationes*; the Proper of Time. Part II of the code, the Breviary rubrics,
  is not printed in the Missal; where a Mass rubric depends on the Office (the
  Gloria, below), the rule is cited from the promulgating *Acta*.
- Territory: the universal 1962 General Roman Calendar. No diocese, titular,
  dedication, religious institute, indult or other particular calendar was
  supplied, so none is applied or computed. One particular observance that the
  dated witnesses report for France is recorded under the occurrence below, as
  a local branch this study does not take.
- Language: Latin governs. Every English route below is a historical study aid,
  not an approved vernacular liturgical text.
- Cycle: the 1962 Missal appoints the readings with the formulary and has no
  Lectionary cycle; `calendar-days` returns `lectionary: null`. The requested
  identity and the formulary appointed on the requested date are the same, so
  there is no requested-versus-appointed difference to preserve.
- Season: *tempus Epiphaniae*, part of the *tempus natalicium*, from first
  Vespers of the Epiphany to 13 January inclusive (RG 72 b, printed p. XV,
  PDF 13).
- Homily audience for the later homily stage: adult parish assembly
  (`ARGS.audience`). RGMR 474 (printed p. XXXIII, PDF 31) places a
  brief homily after the Gospel, especially on Sundays; it adds no text to this
  inventory.

## Occurrence on 10 January 2027

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
roman-1962 --date 2027-01-10 --json` returns `appointed: null`, `ranked:
false`, season `epiphanytide`, no commemorations and nothing unresolved, with
two candidates: `holy-family`, rule "the first Sunday after 6 January", and
`mass-of-the-first-sunday-after-epiphany`, described as the Sunday's own
formulary "printed for the ferias of the week that follows it".
`tools/tpt calendar-rubrics day` for the same date returns `holy-family` as the
settled winner at RG 91 row 14 ("a second-class feast of the Lord, which takes
the place of a second-class Sunday it meets", locus "RG 16 a; RG 91 row 14"),
the Sunday Mass as a non-competing alternative formulary, no losers, and one
oration in both Low Mass and sung Mass. Recomputed here: 1 January 2027 is a
Friday and carries the letter *A*, so the dominical letter of 2027 is *c*.
The Epiphany, 6 January, is a Wednesday; the first Sunday after it is 10
January, letter *c*. Easter 2027 is 28 March, so Septuagesima is 24 January and
the Sunday of 17 January is the Second after the Epiphany; nothing of the
season's end touches 10 January.

**The calendar of the day.** The *Calendarium*, printed p. XLV (PDF 47), read:
10 January, epact *XXI*, letter *c*, *IV* (*Idus*), with **no** inscription.
The neighbouring entries are 11 January, *Commemoratio S. Hygini Papae et
Mart.*, Comm., and 13 January, *In Commemoratione Baptismatis D. N. I. C., II
classis*. At the foot of January the same page carries the movable entry
*Dominica I post Epiphaniam: S. Familiae, Iesu, Mariae, Ioseph, II classis*.

**Precedence and the displaced Sunday.**

- RG 17 b (printed p. XII, PDF 10): an exception to RG 17's rule that a
  Sunday excludes perpetual assignment, *festum S. Familiae Iesu, Mariae,
  Ioseph, celebrandum dominica prima post Epiphaniam*; these feasts *locum
  tenent dominicae occurrentis cum omnibus iuribus et privilegiis; de dominica,
  proinde, nulla fit commemoratio*. RG 16 a (same page) states the same of any
  I- or II-class feast of the Lord on a II-class Sunday. RG 12: every Sunday not
  listed at RG 11 is of the II class.
- RG 91 (printed p. XVII, PDF 15): row 14, *Festa Domini II classis,
  primum mobilia, deinde fixa*; row 15, *Dominicae II classis*.
- The Missal's own rubric at the head of p. 39 (PDF 120, read): *De dominica I
  post Epiphaniam suo die nihil fit, sed eius locum tenet festum Sanctae
  Familiae Iesu, Mariae, Ioseph, cum omnibus iuribus et privilegiis dominicae.*
  It continues: on ferias from 7 to 12 January before that Sunday the Mass of
  the Epiphany is said; after the Sunday, the Mass *In excelso throno* of the
  same Sunday, with Gloria and the Epiphany Preface, without Credo or proper
  *Communicantes*. In 2027 the ferias of 7 and 8 January have the Mass of the
  Epiphany. Saturday 9 January is a feria of the IV class (RG 26, printed
  p. XIII, PDF 11), on which the Office is of our Lady on Saturday (RG 78, printed
  p. XVI, PDF 14), and the FSSP *Ordo* below lists it so. From 11 January the ferias have *In excelso
  throno*. None of these is this formulary.
- After the Collect, after the Secret and after the Postcommunion the formulary
  prints *Et non fit commemoratio dominicae* (PDF 120-121, read).

**Commemorations.** None. The Sunday is not commemorated (above), although a
Sunday's commemoration would otherwise be privileged (RG 109 a, printed
p. XVIII, PDF 16). The *Calendarium* inscribes nothing on 10 January,
and no other privileged commemoration of RG 109 (I-class day, days within the
Christmas octave, September Ember days, Advent, Lent and Passiontide ferias,
Greater Litanies) arises. RGMR 434 b (printed p. XXXI, PDF 29) admits,
on a II-class Sunday, only the commemoration of a II-class feast; 434 c, on
other days of the II class, one privileged or one ordinary commemoration; none of
either kind occurs, so the result does not turn on which clause a feast in the
Sunday's place falls under.
The formulary's last rubric, *Si festum S. Familiae occurrerit die 13
ianuarii … sine commemoratione Baptismatis … et sine commemoratione
dominicae*, governs only a year in which the first Sunday after the Epiphany
is 13 January, which 2027 is not.

The result has no branch of text in the universal calendar: one formulary, one
Collect, one Secret, one Postcommunion, in every Mass, low, sung or
conventual.

**Colour.** White, not a choice: RG 119, first item (printed *d)* for *a)*), *a
festo Nativitatis Domini usque ad expletum tempus Epiphaniae*, and
RG 120 a, feasts of the Lord (printed p. XIX, PDF 17).

**Local additions, not computed.** An *oratio imperata* is prohibited on all
I- and II-class days (RGMR 457 d, printed p. XXXII, PDF 30). Orations
added under one conclusion for a local or personal fact are outside the universal
formulary and are not supplied: a ritual oration (RGMR 447-448); that of an impeded
votive Mass of the II class (RGMR 343 c); and those for the Pope's or the diocesan
bishop's anniversary (RGMR 449), for the priest himself on the anniversary of his
ordination (RGMR 451), and for the Propagation of the Faith on a Sunday that the
Ordinary has fixed for the missions (RGMR 453). The last four are excluded only on
the days of rows 1, 2, 3 and 8 of the table, not on one of row 14. At most one such
oration may be added (RGMR 445). Likewise a votive Mass of the II class that a
particular occasion calls for, as at the consecration of an altar or the Forty Hours
(RGMR 341-342, printed p. XXV, PDF 23), is another Mass and not a form of this one;
the Mass *pro Sponsis* is forbidden on every Sunday (RGMR 341).

**A particular branch this study does not take.** RGMR 356-361 (printed
pp. XXV-XXVI, PDF 23-24) allow an external solemnity of a feast, in
the form of a II-class votive Mass (RGMR 342 d, 360), on a day of the II, III
or IV class (RGMR 341). It belongs to a feast either *ipso iure* or by particular
indult (RGMR 357). The feasts to which it belongs *ipso iure* do not include the
Epiphany by name (RGMR 358 a-h); the Epiphany comes among them only where it is kept
with a particular concourse of the people, of which the Ordinary of the place is
judge (RGMR 358 i), and the solemnity may then be held on the Sunday immediately
after (RGMR 359). Where it is kept on 10 January the Mass of the
Epiphany replaces this formulary only at the Masses so celebrated, one sung and
one low or two low (RGMR 360), and under an older indult never more than two
(RGMR 361); it does not displace the formulary at the other Masses. The two French
witnesses below report such a solemnity for France; the general witness does
not. The universal calendar studied here does not include it; the study may
mention it only as a particular observance, and must not present it as the
day's Mass.

**Dated official witnesses.** Three dated Ordos of communities that celebrate
with the 1962 books were read live on 16 and 23 December 2026 and twice on 30
December. Their entries for the day were the same each time. The responses read
here are not retained or registered, and none is bound: they corroborate this
record only, and the study may not cite them.

- ICRSP France, *Ordo*, <https://icrspfrance.fr/ordo.php?d=2027-01-10>:
  *dimanche 10 janvier 2027* — *Sainte Famille de Jésus, Marie & Joseph*,
  *Temps de l'Épiphanie*, II class, *ornements blanc*; Gloria and Credo marked
  as said; *Or. pro Papa*; Preface of the Epiphany; *Messe propre (Exsultat)*.
  Its notes: the Mass of the First Sunday after the Epiphany may be said on the
  first free day of the week; and *Solennité de l'Épiphanie (2e cl./Blanc),
  Messe … comme à la fête, sans mémoire*. The page is regenerated: the
  responses were 125,341 bytes, SHA-256
  `cd487db27de14b8e41708a3886855e60453dd3cccf27b2bf2319abaa01a49f89` (16
  December), 125,160 bytes, SHA-256
  `024b2cd812d169cbb0d76487756f6e783f6afc7fd8cdd6cc7f9201754c55dcc3` (23
  December), and 124,992 bytes, SHA-256
  `b3dde64f86e20e8cbf6e5f18b6a7c723355dde8023c723e3ac245791382c5441` (30
  December), and, for the present run, 125,535 bytes, SHA-256
  `7b32b157d1895f5382bf39b2aab8b555738407ec7676c1ba577eef22ae06359e` (30
  December). The library registers two earlier states of the same page with a
  passage for this date, each reporting the same assignment:
  `passage.icrsp-france.ordo.2026-12-15-web.2027-01-10` (artifact SHA-256
  `a499f5a6…`), the later and the one to bind, and
  `passage.icrsp-france.ordo.2026-12-14-web.2027-01-10` (`3e43d107…`). Both are
  recorded as inspected, not verified.
- FSSP France, *Ordo du mois*, <https://www.fssp.fr/ordo-du-mois/> (16 December:
  172,554 bytes, SHA-256
  `836ea339c57c12a5e1922ebc1de2969f908f1839435f910614aceefe927dcdc5`; 23
  December: 188,018 bytes, SHA-256
  `ce3a224de1bef3c872a949de0ac8e7b1ea0622a102f3f36bfe90f94f310f7432`; 30
  December: 188,033 bytes, SHA-256
  `2841113ef9cc0824900209e9ee08ddaac61f2bbab107c48deca4fafec6bc54f7`, and, for the
  present run, 188,016 bytes, SHA-256
  `20629706c9c4fe5e28d27c757be954a0b2482383243f2dbbb2a684be53be9e81`), under
  January 2027: *Dimanche 10 janvier* — *fête de la Sainte Famille* /
  *solennité obligatoire de l'Épiphanie (1ère classe, Blanc)*. The one-line entry
  joins the feast to the French external solemnity and gives one class for the
  line; it does not say which Mass the class belongs to. No passage for this date
  is registered.
- FSSPX *Ordo* API, <https://ordo.fsspx.org/api/v1/calendar/2027/1/10>
  (730 bytes, SHA-256
  `5d1a27abc67dc5285482f1b036f12fcefa57cb205905f5789cf546de0d5b21f7`) and
  `…/2027/1/10/texts` (7,514 bytes, SHA-256
  `bc3d0f7bdc249ebc4ee6a95ee51daaca4da47cbb1682458e9011a9a6ae0fcc10`), the same
  bytes each time: celebration *Fête de la Sainte Famille*, rank 2, colour
  *albus*, kind *festum*, `commemorations: []`, `solemnity: null`; its Mass texts
  list the Introit (*Pr 23, 24 et 25*), Collect, Epistle *Col 3, 12-17*, Gradual
  (*Ps 26, 4*), Alleluia (*Is 45, 15*), Gospel *Lc 2, 42-52*, Offertory (*Lc 2,
  22*), Secret, the Epiphany Preface, Communion (*Lc 2, 51*) and Postcommunion,
  in French. The library registers this work (`work.fsspx.ordo`) as institutional
  corroboration, not the governing edition, and no passage for this date. The
  Society's canonical standing is not a question for this record; its Ordo is
  used here only as a report of the calendar it applies.

Computation, the printed rubrics and calendar, and all three witnesses agree on
the formulary, its class and colour; the ICRSP and FSSPX entries also on the
Preface, and the ICRSP entry on the Gloria and Credo. The ICRSP *Oratio pro
Papa* is an institute observance that the books do not appoint on this date by
universal rubric, and it is not imported. The French solemnity of the Epiphany
is the particular branch recorded above.

## Appointed proper

Every element below is required on 10 January 2027, and none has an
alternative within the formulary on that date. Two further texts printed
inside the formulary are conditional on a votive use and are **not** said on
this date (rows 5a and 5b). Loci are the printed page and marginal number of
the controlling edition. Psalms are cited in the Missal's Vulgate numbering,
with the Hebrew number of the repository's psalm concordance
(`src/sources/works/english-college-of-douay/douay-rheims-bible/editions/challoner-gutenberg-1581/artifacts/psalm-numbering-ee3c7757/psalm-numbering.tsv`,
SHA-256 `535761886df263b55bf39aa6c5f8ec1a4997abd6c33627c50518d65a0965b721`
recomputed) in parentheses. Ps 83 has its inscription as v. 1 in the Vulgate,
so English Bibles number one verse lower (Vg. 83:2-3 is English 84:1-2, Vg.
83:5 is English 84:4); Ps 26 has no offset.

| Order and key | Element and printed locus | Liturgical place, extent and boundary |
|---|---|---|
| 1 `introit` | *Antiphona ad Introitum* *Exsultat gaudio pater Iusti*, printed *Prov. 23, 24 et 25*; verse printed *Ps. 83, 2-3* (84:2-3); p. 39 left column, no. 261 | Entrance chant (RGMR 427, PDF 29): antiphon *Exsultat gaudio pater Iusti, gaudeat Pater tuus et Mater tua, et exsultet quae genuit te*; psalm verse *Quam dilecta tabernacula tua, Domine virtutum! concupiscit, et deficit anima mea in atria Domini*; *V. Gloria Patri.* as a cue. Read at 300 dpi: the printing capitalises *Iusti*, *Pater* and *Mater* and leaves the first *pater* lower-case. |
| 2 `collect` | *Oratio* *Domine Iesu Christe, qui, Mariae et Ioseph subditus*; p. 39 left column, no. 262 | First and only oration. Addressed to Christ, who, subject to Mary and Joseph, consecrated home life with ineffable virtues; asks that, by the help of both, we be formed by the examples of his holy Family and reach its company for ever. Printed conclusion *Qui vivis et regnas cum Deo Patre in unitate.* Followed by *Et non fit commemoratio dominicae.* |
| 3 `epistle` | Col 3:12-17, printed *Col. 3, 12-17*; p. 39 left into right column, no. 263 | *Lectio Epistolae beati Pauli Apostoli ad Colossenses*. Opens *Fratres: Induite vos sicut electi Dei*; ends *gratias agentes Deo et Patri per ipsum.*, the end of v. 17. No shorter form. |
| 4 `gradual` | *Graduale*, printed *Ps. 26, 4* (27:4); verse printed *Ps. 83, 5* (84:5); p. 39 right column, no. 264 | After the Epistle: respond *Unam petii a Domino, hanc requiram, ut inhabitem in domo Domini omnibus diebus vitae meae*; verse *Beati, qui habitant in domo tua, Domine: in saecula saeculorum laudabunt te.* |
| 5 `alleluia` | *Alleluia, alleluia. V. Isai. 45, 15*; p. 39 right column, no. 265 | *Vere tu es Rex absconditus, Deus Israel Salvator. Alleluia.* Required on this date. No Sequence. |
| 5a (conditional) | *Tractus*, printed *Hebr. 10, 5*; verses printed *Ps. 39, 7-8* (40:7-8) and *Hebr. 10, 7*; p. 39 right column, no. 266 | **Not said on 10 January.** Introduced by the rubric *In Missis votivis post Septuagesimam, omissis Alleluia et versu sequenti, dicitur*. Governs only the formulary's use as a votive Mass from Septuagesima. |
| 5b (conditional) | *Alleluia, alleluia. V. Prov. 8, 34* … *V. Col. 3, 3*; p. 39 right column, no. 267 | **Not said on 10 January.** Introduced by *Tempore autem paschali omittitur graduale, et eius loco dicitur*. Governs only paschal-time use. |
| 6 `gospel` | Lk 2:42-52, printed *Luc. 2, 42-52*; p. 40 left column, no. 268 | *Sequentia sancti Evangelii secundum Lucam*. Opens *Cum factus esset Iesus annorum duodecim*, with no *In illo tempore*; carries the going up to Jerusalem for the feast and the boy's remaining there unknown to his parents (vv. 42-43), their three-day search (vv. 44-46), the finding in the Temple among the teachers, his mother's question and his answer about being *in his, quae Patris mei sunt* (vv. 46-49), their not understanding (v. 50), the return to Nazareth and his subjection, his mother's keeping of these words (v. 51), and his advance in wisdom, age and grace (v. 52); ends *apud Deum et homines.* Printed *Credo.* follows. No shorter form. |
| 7 `offertory` | *Ant. ad Offertorium*, printed *Luc. 2, 22*; p. 40 left column, no. 269 | *Tulerunt Iesum parentes eius in Ierusalem, ut sisterent eum Domino.* The words come from the narrative of the Presentation, not from the Gospel's episode. |
| 8 `secret` | *Secreta* *Placationis hostiam offerimus tibi, Domine*; p. 40 left into right column, no. 270 | Said secretly (RGMR 480, PDF 32). Offers the sacrifice of propitiation and asks that, through the intercession of the Virgin Mother of God with blessed Joseph, the Lord firmly establish our families in his peace and grace. Printed conclusion *Per eundem Dominum nostrum Iesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate.*: the prayer is addressed to the Father. Followed by *Et non fit commemoratio dominicae.* and *Praefatio de Epiphania, ratione temporis.* |
| 9 `communion` | *Ant. ad Communionem*, printed *Luc. 2, 51*; p. 40 right column, no. 271 | *Descendit Iesus cum eis, et venit Nazareth, et erat subditus illis.* |
| 10 `postcommunion` | *Postcommunio* *Quos caelestibus reficis sacramentis*; p. 40 right column, no. 272 | Addressed to the Lord Jesus: asks that those he refreshes with heavenly sacraments may constantly imitate the examples of his holy Family, so that at the hour of death, with his glorious Virgin Mother and blessed Joseph coming to meet them, they may be found worthy to be received by him into the eternal dwellings. Printed conclusion *Qui vivis et regnas cum Deo Patre in unitate.* Followed by *Et non fit commemoratio dominicae.* and the rubric on 13 January. |

The descriptions of the orations in this table are working descriptions for the
record, not translations for publication.

The formulary prints no Sequence, prophecy, proper *Communicantes* or *Hanc
igitur*, *Oratio super populum*, second or third oration, blessing, or
alternative reading. The proper *Communicantes* of the Epiphany is said *in
festo tantum* (rubric under the Preface, printed p. 285, PDF 366; and
under the Epiphany's Secret, printed p. 38, PDF 119), so it is not said on
10 January. The commemorations of the Sunday and of the Octave of the Epiphany,
and the Epiphany *Communicantes*, that the 1922 and 1945 witnesses print with
this Mass belong to the rubrics before 1955 and 1960 and are not part of the
1962 formulary.

### Wording against the Clementine Vulgate

Compared word by word with the tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`, chapter files under
`src/sources/bibles/clementine-vulgate/chapters/`), after normalising i/j,
ligatures and accents and ignoring pointing and capitals. The 1962 readings
here are from the 130-dpi images (300 dpi for the Introit and Gradual verse),
and were read again at 260 dpi on 23 December with the same result; research
collated every element at 400 dpi (propers/verified.md). These are observations
about wording and boundary; no origin is asserted for any of them.

- **Introit antiphon.** Joins the first clause of Prov 23:24, *Exsultat gaudio
  pater justi*, to the whole of 23:25, omitting *qui sapientem genuit, laetabitur
  in eo*. The rest agrees. In Proverbs the father is any father of a just son;
  the capitals of the 1962 printing (*Iusti*, *Pater*, *Mater*) are typography,
  and what they signify is for research to establish, not this record.
- **Introit verse.** Agrees with Ps 83:2 and the first two clauses of 83:3,
  stopping before *cor meum et caro mea exsultaverunt in Deum vivum*.
- **Epistle.** Adds *Fratres* at the head and omits *ergo* (*Induite vos ergo,
  sicut electi Dei*). Otherwise only pointing differs. Its close, *per ipsum*,
  is the Vulgate's.
- **Gradual.** The respond is the first half of Ps 26:4, stopping before *ut
  videam voluptatem Domini, et visitem templum ejus*. The verse agrees with Ps
  83:5.
- **Alleluia.** Isa 45:15 reads *Vere tu es Deus absconditus, Deus Israel,
  salvator*. The verse has ***Rex** absconditus* for *Deus absconditus*. The
  1922 Mame and the 1945 Lasance (below) carry *Rex* as well.
- **Gospel.** *Cum factus esset Iesus annorum duodecim* stands for the
  Clementine's *Et cum factus esset annorum duodecim*: the name is supplied and
  the connective dropped. Every other word agrees.
- **Offertory.** Lk 2:22 reads *Et postquam impleti sunt dies purgationis ejus
  secundum legem Moysi, tulerunt illum in Jerusalem, ut sisterent eum Domino*.
  The antiphon drops the temporal clause and has *Tulerunt Iesum parentes eius*
  for *tulerunt illum*.
- **Communion.** Lk 2:51a, with *Iesus* supplied (*Et descendit cum eis* in the
  Clementine); stops before *Et mater ejus conservabat omnia verba haec in
  corde suo*, which the Gospel carries.
- **Conditional texts, for completeness.** The Tract's first verse follows Heb
  10:5 to *aptasti mihi*; its second takes Ps 39:7b-8a (*Holocaustum et pro
  peccato non postulasti: tunc dixi: Ecce venio*); its third is Heb 10:7 from *In
  capite libri*. The paschal verse takes Prov 8:34 whole and then the
  second clause of Col 3:3, leaving out *Mortui enim estis, et*, and reads *Vita
  **nostra** est abscondita* for *vita vestra*. Neither is said on this date.

## Other text-bearing parts of this Mass

Fixed or rubrically appointed texts of the 1962 *Ordo Missae*, *Praefationes*
and appendix, not proper text. The study refers to them and does not reproduce
the Ordinary. RGMR numbers were read on PDF 29-33. The *Ordo Missae* is cited
from the registered passages
`…vatican-typica-1962.ordo-missae-ad-gradum`, `…ordo-missae-kyrie-gloria`,
`…ordo-missae-credo` and `…ordo-missae-conclusio`, which research confirms
before relying on them.

| Place | Text and appointment | Status and source |
|---|---|---|
| Before the principal Mass, where used | *Asperges me* with the Sunday blessing of water | A rite outside the Mass and this formulary; not in the appointed inventory. The Missal's *Ordo ad faciendam et aspergendam aquam benedictam* appoints it by the day of the week, *Die dominico* (printed p. [231], PDF 1039), and 10 January is a Sunday; it makes no exception for a feast (`passage.catholic-church.missale-romanum.vatican-typica-1962.ordo-ad-aspergendam-aquam-benedictam`). The study needs no more than that and need not mention it. |
| Foot of the altar | Ps 42 *Iudica me* through *Oramus te* | Said: RGMR 425's omissions do not apply. |
| Introit doxology; Kyrie | *Gloria Patri*; ninefold Kyrie | RGMR 427-428, 430; cued at no. 261. |
| After the Kyrie | *Gloria in excelsis* | **Said.** RGMR 431 a: in a Mass that answers the Office of the day whenever the *Te Deum* has been said at Matins, and the Breviary rubrics give the *Te Deum* at Matins *in omnibus festis* (*Rubricae generales Breviarii* 237 c, AAS 52, 1960, p. 637, `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rgbr-237`, a verified passage read here in its registered text). RGMR 432 omits it in no case that applies (no violet, not a votive Mass of the IV class, not a Mass of the dead). The ICRSP witness marks it as said. |
| Gospel and homily | Gospel dialogue; homily | RGMR 471 and 474. |
| After the Gospel or homily | *Credo* | **Said**: printed *Credo.* after no. 268, and RGMR 475 a (any Sunday, *etsi eius Officium alicui festo locum cedat*) and c (II-class feasts of the Lord), printed p. XXXIII, PDF 31. |
| After the Secret | *Praefatio de Epiphania Domini*, no. 1074, printed p. 285 (PDF 366) | Appointed, not chosen: printed *Praefatio de Epiphania, ratione temporis* after no. 270, and RGMR 485 b, *tamquam de Tempore diebus a 7 ad 13 ianuarii* (printed p. XXXIV, PDF 32), repeated in the rubric over the Preface and in the Epiphany's rubric after its Secret (printed p. 38, PDF 119), which adds *in Missis quae praefatione propria carent*. The formulary has no proper Preface. RGMR 483: no commemoration brings in a Preface, and none occurs. |
| Canon | *Te igitur* through the doxology | The one Roman Canon, with the common *Communicantes* (above). No alternative Eucharistic Prayer and no proper insertion (RGMR 500-501). |
| Conclusion | *Ite, missa est*, *Placeat*, blessing, last Gospel Jn 1:1-14 | RGMR 507-509 (printed p. XXXV, PDF 33); no omission case of RGMR 510 applies. With no commemoration of the Sunday there is no proper last Gospel. The last Gospel is Ordinary, not proper. |

## Lawful study-text routes

The Holy Family's formulary is not in the 1862 Pustet that serves most of the
Proper of Time as public-domain antecedent: the provenance ledger records that
a sweep of that book's whole text layer found none of its orations. The route
for every element therefore runs through the 1922 Mame.

- **Latin, the three orations.** Control: the 1962 page images above, and the
  registered passage
  `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-holy-family-orations`
  (verified 2026-09-03). The Latin provenance ledger
  `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` carries
  collated rows for `mass = "holy-family"` Collect, Secret and Postcommunion,
  each `publication_status = "permitted"` at confidence `high`, publishing on
  the 1922 Mame (17 U.S.C. 103(b) with a public-domain antecedent, as settled
  in `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`),
  through
  `passage.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.holy-family-orations`.
- **Latin, the Introit, Gradual, Alleluia, Offertory and Communion.** The same
  ledger now carries a collated row for each, dated 2026-12-23,
  `publication_status = "permitted"` at confidence `high`, also publishing on the
  1922 Mame. The 1962 control is the verified passage
  `passage.catholic-church.missale-romanum.vatican-typica-1962.sung-propers-sundays-and-feasts-of-the-lord`,
  whose locus includes PDF 120 and 121.
- **Latin, the Epistle and Gospel, and the two conditional chants.** The ledger
  carries no row for these, and the library registers no 1962 collation passage
  for them. The evidence is the collation in propers/verified.md.
- **The 1922 Mame, antecedent of every element.** The edition
  (`edition.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam`)
  was read at 110 dpi in the first check on the registered scan
  (`artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a`,
  SHA-256 `9873693a2937c6a573ed050351b30c545b7464b87b06390785e504fb0aac7005`
  matched, artifact `rights_status = "public-domain"`): printed pp. 500-502,
  PDF 614-616, under *Festa Januarii*, *Dom. infra Oct. Epiphaniae*. It prints
  the same elements in the same order, with the same incipits and citations,
  including *Rex absconditus*, the Tract and the paschal Alleluia; its Gospel
  opens *Cum factus esset Jesus annorum duodecim*. That is agreement of
  element, incipit and citation at reading resolution. The earlier run's research
  then collated every element word for word at 360 dpi and found the same words
  (propers/verified.md); so did a second word-for-word reading at 480 dpi for the
  present run. That collation, with the ledger rows, is the evidence
  for `complete`.
  The same pages carry the pre-1955 commemorations of the Sunday (*Vota,
  quaesumus*) and the Octave (*Deus, qui hodierna*), at each oration, and the
  direction for the Epiphany *Communicantes* within the octave; none governs
  1962.
- **English, canonical Scripture.** The Douay-Rheims (Challoner,
  `edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`)
  at the Vulgate loci. It carries the Missal's wording at the Introit verse
  (Ps 83:2-3a), the Gradual (Ps 26:4a and 83:5) and the body of the Epistle and
  Gospel, including the Epistle's close, "giving thanks to God and the Father
  by him". It does not carry it at the Introit antiphon (Prov 23:24 in full),
  the Alleluia ("Verily thou art a hidden God", not *Rex*), the Offertory ("they
  carried him to Jerusalem", with the temporal clause), the Communion (no
  "Jesus"), or the openings of the lessons ("Put ye on therefore"; "And when he
  was twelve years old").
- **English, every element but the Epistle.** F. X. Lasance, *The New Roman
  Missal*, Benziger revision of 1945, prints this Mass with English beside the
  Latin, read at 90 dpi in the first check, and at 220 dpi for the present run, on the
  registered scan
  (`artifact.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.internet-archive-facsimile-pdf-6cf3c3d0`,
  SHA-256 `6cf3c3d01b853bc4a35c1cc9b0a4e54a0489a5ccf5d9a742bb681ac10608ce70`
  matched; a printing of about 1955-56 of that revision, by its artifact record),
  printed pp. 178-182, PDF 179-183, as *Sunday within the Octave of
  the Epiphany: The Holy Family, Jesus, Mary, Joseph (White)*: Introit, Prayer,
  Gradual, "Lesser Alleluia" ("Truly Thou art a hidden King"), Tract, "Greater
  Alleluia", Gospel, Offertory, Secret, Communion, Postcommunion. **It does not
  print the Epistle**: it directs "Epistle, Put ye on, page 196", the Epistle of
  the Fifth Sunday after the Epiphany, whose Latin there closes *per Jesum
  Christum* and its English "through Jesus Christ our Lord" (head of printed
  p. 197, PDF 197, read), not the 1962 Holy Family's *per ipsum*. For the
  Epistle the Douay is the route. The overlay
  `src/sources/inventories/roman-1962-proper-translations-v1.toml` carries
  public-domain rows for the Collect (p. 179), Secret (p. 181) and
  Postcommunion (pp. 181-182) from this scan, and, since 23 December, for the
  Introit (pp. 178-179), Gradual and Alleluia (p. 179), Offertory and Communion
  (p. 181) from the 1946 printing of the same revision
  (`edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945-printing-1946`).
  Their wording is the wording propers/verified.md records from the 1945 scan. The
  Epistle and Gospel have no row. The 1962 profile names the Douay as the English
  of scriptural elements; where the Missal's wording differs from the Vulgate's,
  as in *Rex absconditus*, the Lasance row is the registered English of the
  chant as printed, and the study says which it quotes. The artifact
  record itself keeps `rights_status = "unresolved"`, a status of the scan. The
  edition's text is governed by
  `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`, which holds
  the 1945 edition public domain in the United States outside named lettered
  inserts; the ordinary numbered pp. 178-182 are not among them
  (research/scope.md, section 2). Lasance's Collect renders *utriusque auxilio* as
  "by the intercession of Thy holy Mother and of Thy foster-Father"; a historical
  rendering is quoted as it stands and never adjusted toward the Latin. The same
  pages carry pre-1955 matter (the Sunday's and the Epiphany's added orations,
  the special *Communicantes*, "Double Major") that does not govern this study.
- English must never be composed to fill a difference.
- **Epiphany Preface.** Appointed by rubric and not reproduced here. Whether the
  study quotes or only cites it is for research.

No source was registered or retained in this stage on any date. The existing
library was read first. On 16 December the three registered artifacts named above
were fetched and matched to their recorded hashes; on 23 December only the 1962
facsimile was fetched again, for the page reading, and the three live Ordo
responses identified above; on 30 December those were fetched again, and for the
present run all three artifacts and the three Ordo responses. No liturgical owner is
imported: the formulary is printed whole in this leaf's own edition and family, so
there is no shared-formulary Makefile dependency to declare.

Observations about shared records and tools, reported rather than repaired. Each
was found to stand on 30 December 2026:

- The three oration rows for `holy-family` in the Latin provenance ledger each
  say, in `publication_evidence`, that "the independent registered public-domain
  witness is the tracked 1862 Pustet text artifact", while their own
  `locator` records that the 1862 Pustet does not carry the formulary and their
  `publication_source_ids` name the 1922 Mame scan. The basis actually recorded
  is the Mame with 17 U.S.C. 103(b); the sentence is boilerplate that does not
  fit these rows. Their `source_date` likewise names "antecedent Pustet Ratisbon
  1862".
- The finding aid's `mass-of-the-first-sunday-after-epiphany` note says that
  "registry 44 is the Holy Family's"; the `holy-family` entry and the profile
  give `11`. The number predates the renumber of 2026-08-22.
- The finding aid's Postcommunion incipit reads *Quos coelestibus reficis*, its
  text *Quos caelestibus*; the 1962 page prints *caelestibus*.
- The finding aid does not carry the conditional Tract and paschal Alleluia;
  the expected-target inventory does (units 266-267). `proper-chronology loci`
  accordingly lists only the ten elements said on this date, which is what the
  date page needs.
- `tools/commentary-work-index formulary --calendar roman-1962 --mass
  holy-family` compares 40 loci and lists none, so the liturgical commentators
  must be searched directly.

## Remaining verification for research

The leaf already holds the earlier runs' research: propers/retrieved.txt and
propers/verified.md, the chronology files, research/scope.md,
research/interpretations.md, research/source-bindings.toml (323 bindings),
research/source-dispositions.toml (352 rows) and research/review-dependencies.toml.
None of it counts as accepted in this run. This stage tested propers/verified.md
whole against the page images, the Clementine and Challoner texts and the ledgers,
and the four pulls in propers/retrieved.txt against the fetched scans, whose text
layers still give the stated hashes. Of research/scope.md it read only the parts that
bear on the celebration, the text and its rights, the open leads and the last round
(sections 1, 2, 10-14, 25 and 26). It did not test the commentary witnesses, the
readings, the dispositions or the chronology.

The research stage tests those records at their witnesses, keeps what stands and
does not retrieve again what the library holds.

### State of the leaf on 30 December 2026, before the research of this run

- These checks pass: `proper-chronology record --check`; `proper-chronology annotations
  --presentation orientation-v4 --check`; and `check-content-preflight` for
  `bindings-valid`, `chronology-record-current`, `chronology-annotations-current`,
  `restricted-not-reproduced` and `identifiers-resolve`. They show that the records are
  consistent and current, not that what they say of a witness is true.
- What this record asked of research on 23 December has been answered: the 400-dpi
  collation and Lasance's English (propers/verified.md), the Breviary rule behind the
  Gloria (research/scope.md, section 14.4; binding 54), the acts that instituted and
  extended the feast (6.2), and the ledger rows and the sung-propers passage (section 2;
  binding 125).
- Binding 1, the 1962 facsimile, lists the rubric pages that this record rests on. Two
  loci are missing there: PDF 11 (RG 26, printed p. XIII), and RGMR 341, for its span
  on PDF 23-24 begins at 342.
- Authorities that research names and does not hold are listed in research/scope.md,
  section 10. What must be compared with a page before it is quoted is in 26.3.
- The study may not cite a dated Ordo, so the later ICRSP passage stays unbound. No
  passage for this date is registered for the other two witnesses.

### Standing requirements

- Read each appointed passage in its complete biblical context:
  - Prov 23:24-25 within Prov 23:15-25 (the father's address to his son and
    the joy of parents in a wise and just son), for the Introit;
  - Ps 83 whole, the pilgrim's longing for the house of God, for the Introit
    verse and the Gradual's verse;
  - Ps 26 whole, the one thing asked, to dwell in the house of the Lord, for
    the Gradual;
  - Isa 45:14-17 within Isa 45, the oracle on Cyrus and the nations'
    confession of the hidden God, and the reading *Rex* for *Deus*, for the
    Alleluia;
  - Col 3:1-17 within Col 3:1-4:1, including the household code of 3:18-4:1
    that immediately follows the appointed boundary, for the Epistle;
  - Lk 2:41-52 within Lk 2:21-52 (circumcision, Presentation, Simeon and Anna,
    the return to Nazareth in 2:39-40), with Lk 2:19 beside 2:51b, for the
    Gospel, the Offertory (Lk 2:22) and the Communion (Lk 2:51a);
  - for the conditional chants only, if the study mentions them: Heb 10:5-7
    with Ps 39:7-9, Prov 8:32-36 and Col 3:1-4.
- Identify a liturgical commentator's Mass by its elements, not its Sunday
  number. `commentary-work-index formulary --calendar roman-1962 --mass
  holy-family`, run again on 30 December, compares 40 loci and lists none, so the
  commentators are searched directly. A commentator's First Sunday after the
  Epiphany will share the Gospel and, at most, other elements; the match is
  recorded element by element. A Breviary lesson of the feast is the Office's use
  of a Father; research reads the underlying work at its own locus.
- If the study states when or by whom the feast was instituted or extended, find
  an exact source; nothing in this record supplies one, and research/scope.md,
  section 6.2, gives four acts of 1892-1921. This record establishes only that the
  1862 Pustet lacks the formulary and the 1922 Mame prints it.
- No biblical date is asserted in this record. The distinct directly appointed
  passages said on this date, in Catholic canonical then verse order, are Ps 26:4
  (Gradual), Ps 83:2-3 and 83:5 (Introit verse; Gradual verse), Prov 23:24-25
  (Introit), Isa 45:15 (Alleluia), Lk 2:22 (Offertory), Lk 2:42-52 (Gospel;
  Communion at 2:51) and Col 3:12-17 (Epistle). `proper-chronology loci`, run
  again on 30 December, resolves the Introit, Epistle and Gradual as
  `composition-only` and the Alleluia, Gospel, Offertory and Communion as `dated`.
- Keep research/source-bindings.toml and research/review-dependencies.toml in step
  with the authorities adopted here: the 1962 facsimile artifact, with the rubric
  pages read (binding 1), and its
  `temporal-holy-family-orations` and `sung-propers-sundays-and-feasts-of-the-lord`
  passages; its Ordinary, Preface and
  holy-water-Ordo passages; the *Acta* passage of the Breviary rubric; the
  expected-target rows; the facsimile-rights inventory; the Latin provenance
  ledger with its editorial-projection passages; the 1922 Mame scan and its
  `holy-family-orations` passage; the Clementine Vulgate and Douay-Rheims editions
  and the psalm concordance; Lasance 1945 and its 1946 printing
  with their rights record and the English
  overlay; and, as computation inputs, `src/sources/calendars/roman-1962/propers.yaml`
  and `rubrics.yaml`.
