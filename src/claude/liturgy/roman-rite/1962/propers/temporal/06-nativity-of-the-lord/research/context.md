# Celebration context and complete appointed inventory

Resolved 23 December 2026 for the `proper-study` v23 production of the Claude
1962 leaf, run `8288dbd2c64f7207`, seeded at commit
`b6bfdb517ebd2aee1481e2a6ccbe987a3664b675`. The record was first written on 16
December 2026 in an unfinished version 22 run (`75d50e27fccfbbb3`). This stage
read it again against the facsimile, the live Ordos and the shared records as
they now stand, and corrected it; *Changes of 23 December 2026* at the end lists
what moved. The production-plan entry of 2026-12-16 in
`guidance/liturgy/propers-production-plan.md` authorizes provider `claude` for
this identity, for Friday 25 December 2026, as one of twenty independent Claude
Christmas productions. As written, that entry covers preparation on the feature
branch and says that publication to main is not part of the decision. The plan's
*Reference-only publication scope* states that no reference-only target is
authorized, so this production runs in the ordinary `complete` publication mode
(`appointed_text_completeness = "complete"`, canonical label *Full PDF*).

`ARGS.research_handoff` is `none`. The other providers' leaves of this identity
in either language, their release records and every production or review record
of this identity were not opened; no postconciliar calendar row, formulary or
leaf is evidence here. The earlier run read the Claude Immaculate Conception
context record only as a model of this record's shape; none of its findings is
relied on. This record settles what is studied. It holds no study prose, spoken
text, timing claim or review verdict. The research stage collates the sources
and may correct it from evidence.

## Identity, governing books and territory

- Canonical identity:
  `liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord`, catalog ID
  `06` in `guidance/liturgy/roman-1962-propers.md` (registry row 05-06, *Vigil of
  the Nativity; Nativity of the Lord*), calendar family `roman-1962`.
  `tools/check-proper-identity --document` passes for the leaf. The
  finding-aid mass index `src/sources/calendars/roman-1962/propers.yaml` carries
  the formulary as `nativitate-domini-octave`, `registry: '06'`, date `12-25`,
  rank `I`, kind `christological`, with three `forms`: `night`, `dawn`, `day`.
  It is a lead, never the source of record for wording.
- One identity, three Masses. The Missal prints one feast with three complete
  formularies, and the production plan names this one identity for all three.
  The study's object is the whole day as the Missal gives it: *Ad primam Missam
  in Nocte*, *Ad secundam Missam in Aurora* and *Ad tertiam Missam in die
  Nativitatis Domini*. None is an alternative text set for another; each is a
  distinct Mass of the same feast.
- Governing edition: *Missale Romanum*, editio typica, Typis Polyglottis
  Vaticanis 1962 (`edition.catholic-church.missale-romanum.vatican-typica-1962`),
  controlled on the page images of
  `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
  The copy read in this stage was fetched from the registered source URL on
  2026-12-23 and matched the registered SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a` and
  82,815,941 bytes before any page was read. Read on page images at 200 dpi: the
  three formularies (PDF pp. 98-103, printed pp. 17-22), the Preface of the
  Nativity without chant (PDF 365, printed 284) and in the solemn tone (PDF
  305-306, printed 224-225), the proper *Communicantes* (PDF 385, printed 304),
  the December *Calendarium* (PDF 55, printed LIII), the RG and RGMR pages
  cited below (PDF 13, 14, 16, 17, 20 and 29-34; printed XV, XVI, XVIII, XIX,
  XXII and XXXI-XXXVI) and *Ritus servandus* tit. XIV (PDF 67, printed LXV).
  The dawn commemoration rubric and RG 119 were read again at 400 dpi; printed
  pp. 225 and 254 were read at 110 dpi. Pages marked "text layer" were not read
  on an image.
- Printed place, heading and rank. The feast opens the *Tempus Nativitatis* in
  the **Proprium de Tempore**. Printed p. 17 (PDF 98, no visible folio; it lies
  between pp. 16 and 18) carries a full-width engraving (captions *VIDERUNT
  OMNES FINES TERRAE* / *SALUTARE DEI NOSTRI ALLELUIA*), then *TEMPUS
  NATIVITATIS* / *Die 25 decembris* / *IN NATIVITATE DOMINI* / *I classis cum
  octava II classis*, then the rubric *In festo Nativitatis Domini quivis
  sacerdos tres Missas celebrare potest. De agendis, si sacerdos eodem die duas
  vel tres Missas celebret, vide Ritum servandum in celebratione Missae, tit.
  XIV.* The three Masses follow with their stations: *Statio ad S. Mariam
  maiorem ad Praesepe* (night), *Statio ad S. Anastasiam* (dawn), *Statio ad S.
  Mariam maiorem* (day). The day Mass ends on printed p. 22 (PDF 103), marginal
  no. 140, with two rubrics, after which *DOMINICA INFRA OCTAVAM NATIVITATIS
  DOMINI* begins on the same page. Marginal nos. 108-140, whole and legible.
- Governing books within that edition, read where cited below: the
  *Calendarium*; the *Rubricae generales* (part I of the 1960 code as printed,
  cited RG); the *Rubricae generales Missalis romani* (part III, cited RGMR);
  the *Ritus servandus in celebratione Missae*; the *Ordo Missae* and *Canon
  Missae*; the *Praefationes*; the *Proprium de Tempore*.
- Territory: the universal 1962 General Roman Calendar. No diocese, nation,
  church titular, religious institute or other particular calendar was supplied,
  so no local overlay is computed. Whether the day is a holy day of obligation
  in a given place, and the hour at which a church may begin the night Mass, are
  matters of law outside the Missal; neither is computed or read here, and
  neither changes a text.
- Language: Latin governs. Every English route below is a historical study aid,
  not an approved vernacular liturgical text. `ARGS.language` is `en-US`.
- Cycle: the 1962 Missal appoints the readings with each formulary and has no
  Lectionary cycle. No A/B/C or I/II value exists. The requested identity and the
  formularies appointed on the requested date are the same.
- Season: *tempus natalicium*, sub-season *tempus Nativitatis*, from First
  Vespers of the Nativity to None of 5 January (RG 72 a, printed p. XV, PDF 13).
  The octave is of the second class (RG 67), one of only three octaves kept (RG
  64); RG 68 orders the days within it, which are outside this study. Colour
  white (RG 119, printed p. XIX, PDF 17).
- Other years. The fixed-date feast keeps this identity every year and outranks
  every other day (RG 91 row 1); when 25 December is a Sunday the formularies
  are unchanged. That variation does not arise in 2026.
- Homily audience for the later homily stage: adult parish assembly
  (`ARGS.audience`). The homily is authored preaching and adds no text to this
  inventory. Which of the three Masses a given congregation hears is not settled
  by this record; the homily stage chooses and says so.

## Occurrence on Friday 25 December 2026

**The date.** 1 January 2026 is a Thursday, so the dominical letter is D and
the First Sunday of Advent fell on 29 November 2026. The December *Calendarium*
(printed p. LIII, PDF 55) gives at VIII Kal. (letter b, 25 December) *IN
NATIVITATE DOMINI, I classis cum oct.* and beneath it *In secunda Missa:
Commemoratio S. Anastasiae Mart.*; 27 December (letter d) is therefore the
Sunday and 25 December the Friday. `tools/tpt calendar-days day --calendar
roman-1962 --date 2026-12-25` returns `nativitate-domini-octave`, season
christmastide, liturgical year from Advent 2026; nothing unresolved.

**Precedence (computation is a finding aid; every locus was read on the page).**
`tools/tpt calendar-rubrics day --calendar roman-1962 --date 2026-12-25` gives
the winner `nativitate-domini-octave` (RG 91 row 1), settled, no losers, no
conditions, `sungDiffers: false`, and lists for low and sung non-conventual Mass
only the Mass's own Collect. The loci:

- RG 91, printed p. XVI (PDF 14): row 1, *Festum Nativitatis Domini,
  dominica Resurrectionis et dominica Pentecostes (I classis cum octava)*. No
  other liturgical day occurs: the Vigil is 24 December, St Stephen 26 December.
- RG 107-111, printed p. XVIII (PDF 16): the commemoration of a saint such as St
  Anastasia is *ordinaria* (RG 109 lists the privileged ones); an ordinary
  commemoration is made only at Lauds, in conventual Masses and in low Masses
  (RG 108); and RG 111 a admits on a first-class day, and in sung Masses that are
  not conventual, *nulla ... commemoratio, praeter unam privilegiatam*. RGMR 434
  a (printed p. XXXI, PDF 29) says the same of the orations. The general rules
  would therefore exclude it. The formulary's own rubric directs it in the second
  Mass, sung Masses included (below), and the *Calendarium* prints it for that
  Mass. The tool's oration list does not report it.

**Mass-specific directions read on the formulary's pages.**

- Night (p. 17-19): no commemoration. After the Secret (p. 18): *Praefatio de
  Nativitate Domini*, with a rubric on its use that agrees with RGMR 484 but does
  not mention the Purification, and *Infra
  Actionem: Communicantes, et noctem sacratissimam celebrantes. Et dicitur
  cotidie usque ad octavam Nativitatis inclusive: sed in hac Missa tantum
  dicitur noctem, deinceps vero diem.* After the Gospel: *Credo, per totam
  octavam.*
- Dawn (pp. 19-20): after the Collect, *Et fit commemoratio S. Anastasiae
  Mart., etiam in Missis in cantu:* followed by her *Oratio* (no. 120); after the
  Secret, *Pro S. Anastasia Secreta* (no. 127), then *Praefatio et
  Communicantes, ut supra in prima Missa.*; after the Postcommunion, *Pro S.
  Anastasia Postcommunio* (no. 130). The Gospel is followed by *Credo.*
- Day (pp. 20-22): no commemoration. The Gospel prints *(Hic genuflectitur)*
  before *Et Verbum caro factum est* and is followed by *Credo.*; after the
  Secret, *Praefatio et Communicantes, ut supra in prima Missa.* After the
  Postcommunion: *In fine huius Missae non dicitur ultimum Evangelium.* and *Si
  qua, infra octavam Nativitatis Domini, dicenda sit Missa votiva de Christo
  Domino, sumitur Missa Puer natus est nobis, quae habetur infra, post diem 28
  decembris* (the second rubric concerns other days and does not reach this
  one).

The result: three Masses, each with one oration set, except the dawn Mass, where
the three prayers of St Anastasia follow the Collect, Secret and Postcommunion,
each under its own conclusion (RGMR 436-437, 480-481, 505; PDF 29, 32, 33),
in low and sung Masses alike. There is no low-versus-sung difference in the
texts. RGMR 296 (printed p. XXII, PDF 20) gives the choir two
conventual Masses, *una in nocte et altera in die*; that concerns chapters and
communities and does not change any text.

**Orations excluded.** RGMR 434 a admits no other oration on a first-class day
beyond one under the Mass's own conclusion and one privileged commemoration. RGMR
457 d (printed p. XXXII, PDF 30) forbids the *oratio imperata* on first-class
days; RGMR 449-451 (same page) exclude the anniversary prayers for the Pope, the
Bishop and the priest himself on the days of row 1 of the table of precedence;
and the *oratio votiva ad libitum* belongs only to low, non-conventual Masses of
fourth-class days (RGMR 461, printed p. XXXIII, PDF 31). The ICRSP Ordo below
marks the *Oratio pro Papa* absent. A study must not present any further oration
as part of the day's Masses.

**Colour, Gloria, Credo, Preface, Communicantes, kneeling and last Gospel:**

- White: RG 119, first item, *a festo Nativitatis Domini usque ad expletum tempus
  Epiphaniae* (the page prints its letter as *d)*, evidently for *a)*); RG 120 a
  (feasts of the Lord).
- Gloria: RGMR 431 a (printed p. XXXI, PDF 29), the Mass of a day with
  the *Te Deum* at Matins.
- Credo: RGMR 475 b and d (printed p. XXXIII, PDF 31), a first-class
  feast and the octave of the Nativity; printed after each Gospel. RGMR 518 b
  (printed p. XXXVI, PDF 34): *in tribus Missis Nativitatis Domini*, at
  *Et incarnatus est* sung, all kneel. A ceremonial direction, not a text.
- Preface: *Praefatio de Nativitate Domini*, RGMR 484 a (printed p. XXXIV, PDF
  32), proper to the Masses of the Nativity and its octave. Text:
  *Praefationes sine cantu*, printed p. 284, no. 1073 (PDF 365), *Quia
  per incarnati Verbi mysterium nova mentis nostrae oculis lux tuae claritatis
  infulsit: ut, dum visibiliter Deum cognoscimus, per hunc in invisibilium
  amorem rapiamur.* The words are the same in the solemn tone, pp. 224-225,
  no. 1043 (PDF 305-306), which is the tone for festal Masses (RGMR 515 b, printed
  p. XXXVI). A ferial-tone setting stands at pp. 254-255, no. 1058 (PDF 335-336;
  p. 255 text layer); its own rubric does not assign it to this feast. The same
  Preface in all three Masses.
- *Communicantes*: the proper form *In Nativitate Domini et per octavam*, *Canon
  Missae*, printed p. 304, no. 1093 (PDF 385): *Communicantes, et (noctem
  sacratissimam) diem sacratissimum celebrantes, quo (qua) beatae Mariae
  intemerata virginitas huic mundo edidit Salvatorem: sed et memoriam
  venerantes, in primis eiusdem gloriosae semper Virginis Mariae, Genetricis
  eiusdem Dei et Domini nostri Iesu Christi:* followed by the common
  continuation. The night Mass says *noctem sacratissimam ... qua*; the dawn and
  day Masses say *diem sacratissimum ... quo* (rubrics pp. 18, 225 and 284).
  RGMR 501 speaks of a proper *Communicantes* and *Hanc igitur* for the octaves
  of the Nativity, Easter and Pentecost together; this formulary appoints only
  the *Communicantes*, and the proper *Hanc igitur* of p. 305 (PDF 386, text
  layer) is headed for Easter and Pentecost.
- Last Gospel: RGMR 509 (printed p. XXXV, PDF 33) takes John 1:1-14
  in every Mass; RGMR 510 b (same page) omits it entirely *in festo
  Nativitatis Domini, ad tertiam Missam*, which the formulary repeats (p. 22).
  The night and dawn Masses therefore end with John 1:1-14; the day Mass, whose
  Gospel is John 1:1-14, has no last Gospel.
- Several Masses by one priest: *Ritus servandus* tit. XIV (printed p. LXV, PDF
  67) governs ablutions and the purification of the chalice when one
  priest says two or three Masses with or without interruption. It changes no
  text.

**Dated official witnesses.** Ordos of institutes that celebrate with the 1962
books were read live for this date on 2026-12-23 (about 14:24 UTC). The library
now registers the first two, each as retrieved on 2026-12-16; the pages are
served with changing bytes, so today's responses have other hashes, and the
entries for 25 December say what the registered passages say. Research binds the
registered passages if the study cites an Ordo.

- ICRSP France, *Ordo*, <https://icrspfrance.fr/ordo.php?d=2026-12-25>,
  registered as `passage.icrsp-france.ordo.2026-12-16-web.2026-12-25`: *vendredi
  25 décembre 2026*, *Temps de la Nativité*, *I re classe avec Octave de II e
  classe*, white; Gloria and Credo marked, *Or. pro Papa* marked absent;
  *Préface & Communicantes de la Nativité*; *Les Prêtres peuvent célébrer trois
  Messes*; *Messe de Minuit (Dominus dixit)*, *Messe de l'Aurore (Lux fulgebit)
  ... Mém. de S te Anastasie, Martyre*, *Messe du Jour (Puer natus est)*, each
  with Gloria, Credo, Preface and Communicantes of the Nativity; a note that the
  choir kneels at the sung *Et incarnatus est*.
- FSSP France, *Ordo du mois*, <https://www.fssp.fr/ordo-du-mois/>, registered as
  `passage.fssp-france.ordo-du-mois.2026-12-16-web.2026-12-25`: its December list
  reads *Vendredi 25 décembre Nativité de Notre-Seigneur (fête d'obligation)
  (1ère classe, Blanc)*. One line per day; its silence on the three Masses is not
  read as evidence.
- FSSPX Ordo, texts API
  <https://ordo.fsspx.org/api/v1/calendar/2026/12/25/texts>, 22,078 bytes,
  SHA-256 `5925798e03fc553efe7fd35fdf272f944eb5196087ed931fb6d2a046b931073c`, the
  same bytes on 16 and 23 December; not registered for this date. Celebration
  *Nativité de Notre Seigneur-Jésus Christ*, rank 1, `albus`, season
  `nativitatis`; three Mass sets, *Messe de la nuit*, *Messe de l'aurore*, *Messe
  du jour*, with the same citations as the Missal for every element except the
  third Mass's Gradual, which it cites *Ps 97, 3 et 2* where the Missal prints
  *Ps. 97, 3-4 et 2*; the day Alleluia verse with an empty citation. The dawn
  Collect, Secret and Postcommunion are each followed by *Mémoire de Sainte
  Anastasie Martyre (omise à la messe chantée)*. `ofPrecept = false` as served,
  which the FSSP line contradicts and this record does not adjudicate.

**One disagreement, settled by the Missal.** The FSSPX entry omits the
commemoration of St Anastasia at a sung Mass. The formulary's rubric, read at 400
dpi, is *Et fit commemoratio S. Anastasiae Mart., etiam in Missis in cantu* (p.
19), and it is the particular direction for this Mass where RG 108 and 111 a
state the general rule. The Missal governs: the three prayers are said at the
dawn Mass, low or sung. The ICRSP entry gives the commemoration without that
limit.

Otherwise the computation, the printed calendar and rubrics, and the three
witnesses agree on the identity, the first class and the white colour; the ICRSP
entry agrees with the formulary on the octave, the three Masses, the dawn
commemoration, the Gloria, Credo, Preface and Communicantes, and the FSSPX entry
on the three Masses and their citations as stated. Nothing fails closed.

## Appointed proper

Loci are the printed page and marginal number of the controlling edition, read
on page images at 200 dpi (pp. 17-22, PDF 98-103). Psalms are cited in the
Missal's Vulgate numbering, with the Hebrew number in parentheses, from the
repository's concordance
`artifact.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581.psalm-numbering-ee3c7757`
(TSV SHA-256 `535761886df2…` recomputed and matched): Vulgate Ps 2 = Hebrew 2;
Ps 88 = Hebrew 89, whose English verse numbers are one lower (88:12, 15 = Hebrew
89:12, 15 = English 89:11, 14); Ps 92 = 93; Ps 95 = 96; Ps 97 = 98; Ps 109 =
110; Ps 117 = 118, all with the same verse numbers. "Said" means said in every
celebration of that Mass on 25 December 2026.

The keys are the `proper-components.toml` element keys (schema 2, thirty-five
elements). For the thirty-three proper elements they are the keys the shared
chronology wiring now gives this leaf (`tools/tpt proper-chronology loci`): the
form id joined to the element's slug, with the names *Night Introit*, *Dawn
Introit*, *Day Introit* and so on. `preface` and `communicantes` are the two
texts appointed alike in all three Masses, which the wiring does not list. The
manifest does not exist yet and must adopt these keys.

### First Mass, in the night (*Ad primam Missam in Nocte*), pp. 17-19

| Order and key | Element and printed locus | Liturgical place, extent and status |
|---|---|---|
| 1 `night-introit` | *Ant. ad Introitum*, *Ps. 2, 7*; verse *Ps. ibid., 1*; p. 17, no. 108 | Said. Antiphon *Dominus dixit ad me: Filius meus es tu, ego hodie genui te.*; verse *Quare fremuerunt gentes: et populi meditati sunt inania?*; *V. Gloria Patri*; repetition (RGMR 427). |
| 2 `night-collect` | *Oratio* *Deus, qui hanc sacratissimam noctem veri luminis fecisti illustratione clarescere*; p. 17, no. 109 (corrected in research: the Collect stands wholly on p. 17, at the foot of the left column and the head of the right) | Said, under its own conclusion; printed *Qui tecum vivit et regnat in unitate.* |
| 3 `night-epistle` | *Lectio Epistolae beati Pauli Apostoli ad Titum*, *Tit. 2, 11-15*; pp. 17-18, no. 110 | Said. Opens *Carissime: Apparuit gratia Dei Salvatoris nostri omnibus hominibus*; ends *Haec loquere, et exhortare: in Christo Iesu Domino nostro.* (see wording below). |
| 4 `night-gradual` | *Graduale*, *Ps. 109, 3 et 1* (110:3, 1); p. 18, no. 111 | Said. *Tecum principium in die virtutis tuae: in splendoribus sanctorum, ex utero ante luciferum genui te.* V. *Dixit Dominus Domino meo: Sede a dextris meis: donec ponam inimicos tuos, scabellum pedum tuorum.* |
| 5 `night-alleluia` | *Alleluia, alleluia*, verse *Ps. 2, 7*; p. 18, no. 112 | Said. *Dominus dixit ad me: Filius meus es tu, ego hodie genui te. Alleluia.* No Sequence. |
| 6 `night-gospel` | *Sequentia sancti Evangelii secundum Lucam*, *Luc. 2, 1-14*; p. 18, no. 113 | Said. Opens *In illo tempore: Exiit edictum a Caesare Augusto*; ends *et in terra pax hominibus bonae voluntatis.* Then *Credo, per totam octavam.* |
| 7 `night-offertory` | *Ant. ad Offertorium*, *Ps. 95, 11 et 13* (96:11, 13); p. 18, no. 114 | Said. *Laetentur caeli, et exsultet terra ante faciem Domini: quoniam venit.* |
| 8 `night-secret` | *Secreta* *Accepta tibi sit, Domine, quaesumus, hodiernae festivitatis oblatio*; p. 18, no. 115 | Said secretly; printed *Qui tecum vivit et regnat in unitate.* Followed by the Preface and Communicantes rubrics. |
| 9 `preface` | *Praefatio de Nativitate Domini*; directed p. 18; text p. 284, no. 1073 (solemn tone, pp. 224-225, no. 1043) | Said or sung in all three Masses (RGMR 484 a; *ut supra in prima Missa*, pp. 20 and 22). |
| 10 `communicantes` | *Communicantes* *In Nativitate Domini et per octavam*, p. 304, no. 1093; directed p. 18 | Said in all three Masses within the Canon. Night: *et noctem sacratissimam celebrantes, qua*; dawn and day: *et diem sacratissimum celebrantes, quo* (p. 18 and p. 284). |
| 11 `night-communion` | *Ant. ad Communionem*, *Ps. 109, 3* (110:3); p. 18, no. 116 | Said. *In splendoribus sanctorum, ex utero ante luciferum genui te.* |
| 12 `night-postcommunion` | *Postcommunio* *Da nobis, quaesumus, Domine Deus noster: ut, qui Nativitatem Domini nostri Iesu Christi mysteriis nos frequentare gaudemus*; p. 19, no. 117 | Said; printed *Qui tecum vivit et regnat in unitate.* |

### Second Mass, at dawn (*Ad secundam Missam in Aurora*), pp. 19-20

| Order and key | Element and printed locus | Liturgical place, extent and status |
|---|---|---|
| 13 `dawn-introit` | *Ant. ad Introitum*, *Isai. 9, 2 et 6*; verse *Ps. 92, 1* (93:1); p. 19, no. 118 | Said. *Lux fulgebit hodie super nos: quia natus est nobis Dominus: et vocabitur Admirabilis, Deus, Princeps pacis, Pater futuri saeculi: cuius regni non erit finis.*; verse *Dominus regnavit, decorem indutus est: indutus est Dominus fortitudinem, et praecinxit se.*; *V. Gloria Patri.* A composed antiphon adapting its cited verses (below). |
| 14 `dawn-collect` | *Oratio* *Da nobis, quaesumus, omnipotens Deus: ut, qui nova incarnati Verbi tui luce perfundimur*; p. 19, no. 119 | Said, first oration; printed *Per eundem Dominum nostrum Iesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate.* |
| 15 `dawn-collect-st-anastasia` | *Oratio* of St Anastasia, *Da, quaesumus, omnipotens Deus: ut, qui beatae Anastasiae Martyris tuae solemnia colimus*; p. 19, no. 120 | Said after the Collect, *etiam in Missis in cantu*, under its own conclusion (RGMR 436-437); printed *Per Dominum nostrum Iesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate.* |
| 16 `dawn-epistle` | *Lectio Epistolae beati Pauli Apostoli ad Titum*, *Tit. 3, 4-7*; p. 19, no. 121 | Said. Opens *Carissime: Apparuit benignitas et humanitas Salvatoris nostri Dei*; ends *secundum spem vitae aeternae: in Christo Iesu Domino nostro.* |
| 17 `dawn-gradual` | *Graduale*, *Ps. 117, 26, 27 et 23* (118:26, 27, 23); p. 19, no. 122 | Said. *Benedictus qui venit in nomine Domini: Deus Dominus, et illuxit nobis.* V. *A Domino factum est istud: et est mirabile in oculis nostris.* |
| 18 `dawn-alleluia` | *Alleluia, alleluia*, verse *Ps. 92, 1* (93:1); p. 19, no. 123 | Said. *Dominus regnavit, decorem induit: induit Dominus fortitudinem, et praecinxit se virtute. Alleluia.* No Sequence. |
| 19 `dawn-gospel` | *Sequentia sancti Evangelii secundum Lucam*, *Luc. 2, 15-20*; pp. 19-20, no. 124 | Said. Opens *In illo tempore: Pastores loquebantur ad invicem*; ends *sicut dictum est ad illos.* Then *Credo.* |
| 20 `dawn-offertory` | *Ant. ad Offertorium*, *Ps. 92, 1-2* (93:1-2); p. 20, no. 125 | Said. *Deus firmavit orbem terrae, qui non commovebitur: parata sedes tua, Deus, ex tunc, a saeculo tu es.* |
| 21 `dawn-secret` | *Secreta* *Munera nostra, quaesumus, Domine, Nativitatis hodiernae mysteriis apta proveniant*; p. 20, no. 126 | Said secretly, first Secret (RGMR 480); printed *Per eundem Dominum nostrum Iesum Christum.* |
| 22 `dawn-secret-st-anastasia` | *Pro S. Anastasia Secreta* *Accipe, quaesumus, Domine, munera dignanter oblata*; p. 20, no. 127 | Said after the Secret, same order (RGMR 480-481); printed *Per Dominum nostrum.*; its conclusion is said aloud from *Per omnia saecula saeculorum*. Then *Praefatio et Communicantes, ut supra in prima Missa.* (elements 9-10, day wording). |
| 23 `dawn-communion` | *Ant. ad Communionem*, *Zach. 9, 9*; p. 20, no. 128 | Said. *Exsulta, filia Sion, lauda, filia Ierusalem: ecce Rex tuus venit sanctus, et salvator mundi.* An adapted form (below). |
| 24 `dawn-postcommunion` | *Postcommunio* *Huius nos, Domine, sacramenti semper novitas natalis instauret*; p. 20, no. 129 | Said, first Postcommunion; printed *Per eundem Dominum.* |
| 25 `dawn-postcommunion-st-anastasia` | *Pro S. Anastasia Postcommunio* *Satiasti, Domine, familiam tuam muneribus sacris*; p. 20, no. 130 | Said after the Postcommunion (RGMR 505); printed *Per Dominum nostrum.* |

### Third Mass, in the day (*Ad tertiam Missam in die Nativitatis Domini*), pp. 20-22

| Order and key | Element and printed locus | Liturgical place, extent and status |
|---|---|---|
| 26 `day-introit` | *Ant. ad Introitum*, *Isai. 9, 6*; verse *Ps. 97, 1* (98:1); p. 20, no. 131 | Said. *Puer natus est nobis, et filius datus est nobis: cuius imperium super humerum eius: et vocabitur nomen eius, magni consilii Angelus.*; verse *Cantate Domino canticum novum, quia mirabilia fecit.*; *V. Gloria Patri.* An adapted form (below). |
| 27 `day-collect` | *Oratio* *Concede, quaesumus, omnipotens Deus: ut nos Unigeniti tui nova per carnem Nativitas liberet*; p. 20, no. 132 | Said; printed with the full conclusion *Per eundem Dominum nostrum Iesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate Spiritus Sancti, Deus: per omnia saecula saeculorum. ℟. Amen.* |
| 28 `day-epistle` | *Lectio Epistolae beati Pauli Apostoli ad Hebraeos*, *Hebr. 1, 1-12*; p. 21, no. 133 | Said. Opens *Multifariam, multisque modis olim Deus loquens patribus in prophetis*; ends *tu autem idem ipse es, et anni tui non deficient.* |
| 29 `day-gradual` | *Graduale*, *Ps. 97, 3-4 et 2* (98:3-4, 2); p. 21, no. 134 | Said. *Viderunt omnes fines terrae salutare Dei nostri: iubilate Deo, omnis terra.* V. *Notum fecit Dominus salutare suum: ante conspectum gentium revelavit iustitiam suam.* |
| 30 `day-alleluia` | *Alleluia, alleluia*, verse uncited; p. 21, no. 135 | Said. *Dies sanctificatus illuxit nobis: venite, gentes, et adorate Dominum: quia hodie descendit lux magna super terram. Alleluia.* A non-scriptural verse; `tools/tpt proper-chronology loci` assigns it no scripture. No Sequence. |
| 31 `day-gospel` | *Initium sancti Evangelii secundum Ioannem*, *Io. 1, 1-14*; p. 21, no. 136 | Said, with *(Hic genuflectitur)* at *Et Verbum caro factum est*; ends *plenum gratiae et veritatis.* Then *Credo.* |
| 32 `day-offertory` | *Ant. ad Offertorium*, *Ps. 88, 12 et 15* (89:12, 15; English 89:11, 14); p. 21, no. 137 | Said. *Tui sunt caeli, et tua est terra: orbem terrarum, et plenitudinem eius tu fundasti: iustitia et iudicium praeparatio sedis tuae.* |
| 33 `day-secret` | *Secreta* *Oblata, Domine, munera, nova Unigeniti tui Nativitate sanctifica*; p. 22, no. 138 | Said secretly; printed *Per eundem Dominum.* Then *Praefatio et Communicantes, ut supra in prima Missa.* (elements 9-10, day wording). |
| 34 `day-communion` | *Ant. ad Communionem*, *Ps. 97, 3* (98:3); p. 22, no. 139 | Said. *Viderunt omnes fines terrae salutare Dei nostri.* |
| 35 `day-postcommunion` | *Postcommunio* *Praesta, quaesumus, omnipotens Deus: ut natus hodie Salvator mundi, sicut divinae nobis generationis est auctor*; p. 22, no. 140 | Said; printed *Qui tecum vivit et regnat in unitate.* Then *In fine huius Missae non dicitur ultimum Evangelium.* |

The orations and chants are given above as read on the 200-dpi page images;
research collates every element word for word, with conclusions and
orthography, at 200 and 400 dpi, in `propers/retrieved.txt` and
`propers/verified.md`. The formularies print no Sequence, prophecy, proper
*Hanc igitur*, *Oratio super populum*, blessing or alternative
reading. The only commemoration is St Anastasia's in the dawn Mass. The engraving
captions on p. 17 echo the third Mass's Gradual and Communion and are not an
appointed text.

### Wording against the Clementine Vulgate

Compared against the tracked Clementine Vulgate chapter files
(`src/sources/bibles/clementine-vulgate/`) and through `tools/tpt mass-propers
show --calendar roman-1962 --mass nativitate-domini-octave --bible
clementine-vulgate`. These are textual observations about wording and boundary.
No origin is asserted for any form; where a reading is said to agree with
another witness, research verifies it there before any study relies on it.

- **Night Introit, Alleluia, Gradual, Communion.** Ps 2:7, Ps 2:1 and Ps 109:3,
  1 as in the Clementine, without the psalm title of 109:1; the Communion is the
  second half of Ps 109:3.
- **Night Epistle.** Tit 2:11-15 opens *Carissime: Apparuit gratia* (the
  Clementine has *Apparuit enim*), and stops in verse 15 after *Haec loquere, et
  exhortare*, omitting *et argue cum omni imperio. Nemo te contemnat.* and
  adding the close *in Christo Iesu Domino nostro.*
- **Night Gospel.** Lk 2:1-14 entire; the liturgical opening *In illo tempore:
  Exiit* stands for *Factum est autem in diebus illis, exiit*.
- **Night Offertory.** Ps 95:11 to *exsultet terra*, then Ps 95:13 recast: *ante
  faciem Domini: quoniam venit* for *a facie Domini, quia venit, quoniam venit
  judicare terram*.
- **Dawn Introit.** Not the Vulgate's words. Is 9:2 reads *Populus qui ambulabat
  in tenebris, vidit lucem magnam ... lux orta est eis*; the antiphon reads *Lux
  fulgebit hodie super nos*. Is 9:6 gives the names *Admirabilis, Consiliarius,
  Deus, Fortis, Pater futuri saeculi, Princeps pacis*; the antiphon selects and
  reorders four and adds *quia natus est nobis Dominus*. Its last clause, *cuius
  regni non erit finis*, matches Lk 1:33 (*et regni ejus non erit finis*), which
  the Missal does not cite (compare Is 9:7, *pacis non erit finis*). The verse is
  Ps 92:1 as in the Clementine, without its title.
- **Dawn Epistle.** Tit 3:4-7: *Carissime: Apparuit benignitas et humanitas
  Salvatoris nostri Dei* for *Cum autem benignitas et humanitas apparuit
  Salvatoris nostri Dei*, and the close *in Christo Iesu Domino nostro* added.
- **Dawn Gradual.** Ps 117:26a, 27a and 23, each a half-verse as in the
  Clementine.
- **Dawn Alleluia.** Ps 92:1 reads *decorem induit: induit Dominus
  fortitudinem, et praecinxit se virtute*, where the Clementine (and this Mass's
  own Introit verse) reads *decorem indutus est: indutus est ... et praecinxit
  se*. Two Latin psalter forms of the same verse stand in one Mass.
- **Dawn Gospel.** Lk 2:15-20, opening at the second clause of verse 15
  (*Pastores loquebantur*), without *Et factum est, ut discesserunt ab eis
  angeli in caelum*.
- **Dawn Offertory.** Ps 92:1c-2, with *Deus* for *Etenim* and *Deus* added after
  *parata sedes tua*.
- **Dawn Communion.** Zach 9:9 materially adapted: Clementine *Exsulta satis,
  filia Sion; jubila, filia Jerusalem: ecce rex tuus veniet tibi justus, et
  salvator*; Missal *Exsulta, filia Sion, lauda, filia Ierusalem: ecce Rex tuus
  venit sanctus, et salvator mundi*. *Lauda*, *venit* (present), *sanctus* and
  *mundi* are not the Vulgate's.
- **Day Introit.** Is 9:6 adapted: *Puer* for *Parvulus enim*; *cuius imperium
  super humerum eius* for *et factus est principatus super humerum ejus*; and
  for the Vulgate's names, the single title *magni consilii Angelus*, which is
  not in the Vulgate. Research checks it against a registered Septuagint
  witness of Is 9:6 before any study says where it comes from. The verse is Ps
  97:1a.
- **Day Epistle and Gospel.** Heb 1:1-12 and Jn 1:1-14 entire, the Gospel with
  the rubric of genuflection. At Jn 1:3-4 the words agree and the pointing does
  not: the Missal prints *factum est nihil, quod factum est: in ipso vita erat*,
  with a colon where the Clementine text has a full stop.
- **Day Gradual and Communion.** Ps 97:3c-4a and 2 with *fines* for the
  Clementine *termini* and *ante conspectum gentium* for *in conspectu gentium*;
  the Communion is Ps 97:3c with *fines*.
- **Day Offertory.** Ps 88:12 with *orbem terrarum* for *orbem terrae*, and
  15a.

## Other text-bearing parts of these Masses

Fixed or rubrically appointed texts of the 1962 *Ordo Missae*, not proper text.
The study refers to them and does not reproduce the Ordinary. *Ordo Missae*
marginal numbers are those of the registered passage records
`…vatican-typica-1962.ordo-missae-ad-gradum`, `…ordo-missae-kyrie-gloria`,
`…ordo-missae-credo` and `…ordo-missae-conclusio`, which research re-reads where
the study relies on them; they were not opened in this stage.

| Place | Text and appointment | Status and source |
|---|---|---|
| Prayers at the foot of the altar | Ps 42 *Iudica me* through *Oramus te* | Said in each Mass: RGMR 425 (PDF 29) omits *Iudica* only in Passiontide and in Requiem Masses. |
| Introit doxology; Kyrie | *Gloria Patri*; ninefold Kyrie | RGMR 427-428, 430 (PDF 29). |
| After the Kyrie | *Gloria in excelsis* | Said in each Mass: RGMR 431 a. No chant setting is chosen. |
| Before and after the Gospel | *Munda cor meum*, Gospel dialogue; homily | RGMR 471, 474 (PDF 31). |
| After the Gospel or homily | *Credo*, kneeling at *Et incarnatus est* | Said in each Mass: RGMR 475 b, d; printed cue after each Gospel; RGMR 518 b. |
| After the Secrets | Preface of the Nativity, then *Sanctus* | Element `preface`. |
| Canon | *Te igitur* through the doxology, with the proper *Communicantes* | The one Roman Canon, said secretly (RGMR 500); element `communicantes`; no other proper insertion is appointed. |
| Conclusion | *Ite, missa est*, *Placeat*, blessing | Each Mass: RGMR 507-508 (PDF 33). |
| Last Gospel | John 1:1-14 | Night and dawn Masses only (RGMR 509); omitted at the day Mass (RGMR 510 b; p. 22). |

No *Asperges* arises: it belongs to Sunday, and this is a Friday.

## Lawful study-text routes

The Latin rights basis follows
`src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`: the
1962 facsimile is a collation witness, and 17 U.S.C. 103(b) frees only
preexisting material, so each element needs a public-domain witness collated
with the 1962 page.

- **Latin, the nine principal orations.** The Latin provenance ledger
  `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` has
  `permitted`, `public-domain` rows for the Collect, Secret and Postcommunion of
  each Mass, verified against
  `passage.catholic-church.missale-romanum.vatican-typica-1962.christmas-nine-principal-orations-word-collation-2026-10-20`
  and published from the Mame 1922 printing
  (`edition.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam`;
  checked derivative
  `…1922-tours-mame-editio-quarta-iuxta-typicam.christmas-nine-orations-la-checked-825c69f4`)
  and the project projection
  `artifact.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.christmas-nine-orations-00f947d9`.
  Both artifact files matched their registered SHA-256 in this stage. The
  ledger records the printed conclusion lengths noted in the tables above.
- **Latin, St Anastasia.** Three ledger rows (`Collect (St Anastasia)`, `Secret
  (St Anastasia)`, `Postcommunion (St Anastasia)`), Mame 1922 printed pp. 22-23
  (PDF 136-137) with the 1962 passages
  `…vatican-typica-1962.christmas-dawn-anastasia-collect`, `-secret` and
  `-postcommunion`; projection artifact
  `…editorial-projection-2026-11-24-anastasia.christmas-dawn-anastasia-2a7a1a40`
  (file hash matched).
- **Latin, the day Alleluia.** One ledger row from the Pustet 1862 printing
  (`edition.catholic-church.missale-romanum.pustet-ratisbon-1862`), verified by
  `…vatican-typica-1962.phase5-latin22-nativitate-domini-octave-alleluia`;
  projection artifact
  `…editorial-projection-2026-10-22.phase5-latin22-pustet-projection-20261022`
  (file hash matched).
- **Latin, the twenty scriptural chants and lessons.** The ledger has no row for
  any Introit, Gradual, night or dawn Alleluia, Offertory, Communion, Epistle or
  Gospel of the three Masses, and no 1962 passage collates them word for word
  (`…vatican-typica-1962.christmas-handbook-1962-propers-collation` is an
  incipit-level control only). Registered leads for a public-domain antecedent:
  the Pustet 1862 text artifact
  `…pustet-ratisbon-1862.missale-romanum-1862-text-f34bc7cf` and its scan data
  `…pustet-ratisbon-1862.ia-scandata-e4529c25`, whose Christmas Masses stand at
  about printed pp. 16-20 (artifact pp. 102-106) on the evidence of passage
  records registered for another campaign (the dawn and day Introits and
  Communions,
  `…pustet-ratisbon-1862.gap-campaign-20261114-ordinary-christological-nativity-*`);
  and the Mame 1922 page images
  (`…1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a`), whose
  Christmas Masses stand at printed pp. 19-25 (PDF 133-139; corrected in
  research, which read those pages, propers/verified.md). Those passage records
  were made for a postconciliar campaign; research reads the Pustet and Mame
  pages afresh for the 1962 form and relies on no postconciliar ledger row.
- **Latin, Preface and Communicantes.** The proper *Communicantes* is registered
  as `communicantes-nativitate` in
  `artifact.triptych.roman-1962-ordinary-editorial-projection.editorial-projection-2026-10-19.proper-communicantes-four-heads-20261026-1e80c25b`
  (1962 no. 1093, p. 304; Mame p. 329, PDF 443; file hash matched); its
  continuation and the Joseph clause follow
  `src/sources/inventories/roman-1962-ordo-missae-v1.toml`. The Preface of the
  Nativity is an `appointments` option of that inventory; registered leads for
  its text are the Mame passage
  `…1922-tours-mame-editio-quarta-iuxta-typicam.coldrev-1962-ordinary-praefatio-de-nativitate`
  and the Cummiskey 1861 *praefationes* artifacts. Research names the witness
  for the form the study prints.
- **English, the orations.** The Lasance *New Roman Missal*, Benziger revision
  of 1945
  (`edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945`;
  rights holding in
  `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`).
  `src/sources/inventories/roman-1962-proper-translations-v1.toml` has
  `public-domain` Lasance rows for eight principal orations (night pp. 137-140,
  dawn Collect and Postcommunion pp. 140-143, day pp. 143-146), the three St
  Anastasia prayers (pp. 141, 143) and the day Alleluia (p. 145). **The dawn
  Secret's only English row is `project-created`**; it is not a public-domain
  witness and this profile forbids printing it. Research registers Lasance's own
  English for the dawn Secret (within pp. 140-143) or the study gives the Latin
  with a description. *Research found that Lasance prints it, on printed pp.
  142-143 (artifact PDF pp. 143-144), read on the page images
  (propers/verified.md, *English*); the ledger row is therefore a defect for its
  owner (research/scope.md, section 11).* These are that book's English under
  its attribution, not an approved liturgical translation, and its surrounding
  rubrics are pre-1960.
- **English, the scriptural elements.** The Douay-Rheims (Challoner) as
  registered
  (`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`,
  with `…american-1899-ebible`). It fits the elements that quote the Vulgate. It
  cannot carry the Missal's forms of the dawn Introit, Alleluia, Offertory and
  Communion, the day Introit, Gradual, Offertory and Communion, the night
  Offertory, or the epistles' liturgical openings and closes. English must never
  be composed to fill those differences: use Lasance's English of the chants
  (pp. 137-146; the ledger has a row for the day Alleluia and for no other chant
  or lesson of these Masses) under its own attribution once research registers
  and checks it, or give the Latin with a description.

No source was registered or retained in this stage. The existing library was
read first; everything fetched was a registered artifact matched to its
registered hash or a live response whose identity is written above.
The three formularies are printed in this family's own Missal and are local to
this leaf; the Preface and *Communicantes* are cited from their own 1962 loci.
No liturgical owner is imported, so no shared-formulary Makefile dependency is
declared.

## Source plan for research

The registered works below bear on the appointed passages and the feast. This
stage confirmed that they are in the library and read none of them for content.
research/scope.md and research/interpretations.md, carried over from the version
22 run, say which were read there and at what loci; this run's research stage
verifies those records against the witnesses before anything rests on them.

- Gospels. Lk 2:1-20: Gregory the Great, *Homiliae in Evangelia* (the
  Christmas homily on Lk 2:1-14, the lead for his remark on the three Masses);
  Ambrose, *Expositio evangelii secundum Lucam* II; Bede, *Homiliae evangelii*
  and *In Lucae evangelium expositio*; Origen, *Homiliae in Lucam*; Cyril of
  Alexandria, *Commentary on Luke*; Aquinas, *Catena aurea in Lucam*. Jn 1:1-14:
  Augustine, *In Iohannis evangelium tractatus* 1-3; John Chrysostom, *Homilies
  on John*; Cyril of Alexandria, *Commentary on John*; Origen, *Commentarii in
  Iohannem*; Aquinas, *Super evangelium Ioannis lectura* and *Catena aurea in
  Ioannem*; Bede, *Homiliae evangelii*.
- Epistles. Tit 2:11-15 and 3:4-7: Jerome, *Commentariorum in epistolam ad
  Titum*; Chrysostom, *Homilies on Titus*; Aquinas, *Super Titum*. Heb 1:1-12:
  Chrysostom, *Homilies on Hebrews*; Aquinas, *Super Hebraeos*; Athanasius,
  *Orationes contra Arianos* (Heb 1:4 and the Arian dispute).
- Prophecy and psalms. Is 9:2-7: Jerome and Cyril of Alexandria on Isaiah,
  Chrysostom, *Commentarius in Isaiam*, Aquinas, *Expositio super Isaiam*
  (including the *magni consilii Angelus* reading). Zach 9:9: Jerome,
  *Commentarii in Zachariam*; Cyril, *Commentarius in XII prophetas minores*.
  Ps 2, 109, 95, 92, 117, 97, 88: Augustine, *Enarrationes in Psalmos*; Hilary,
  *Tractatus super Psalmos*; Athanasius, *Expositiones in Psalmos*; Aquinas,
  *Super Psalmos* (where it reaches).
- The feast. Leo the Great, *Sermones* (the Christmas sermons); Augustine, the
  registered Christmas sermons (*sermo-185*, *sermo-191*); Gregory of Nazianzus,
  *Oration 38*; Bernard of Clairvaux, the Christmas sermons in the two
  registered English collections; Peter Chrysologus and Maximus of Turin,
  *Sermones*/*Homiliae*; Aquinas, *Summa theologiae* III (the lead for the three
  Masses in his treatment of the Mass, and qq. 35-36 on the birth); Alphonsus
  Liguori, *The Incarnation, Birth and Infancy of Jesus Christ*.
- Liturgical commentators: Amalarius, *Liber officialis*; Rupert of Deutz, *De
  divinis officiis*; Honorius, *Gemma animae*; Sicard, *Mitrale*; Durandus,
  *Rationale*; Guéranger, *The Liturgical Year*; Schuster, *The Sacramentary*.
  `tools/commentary-work-index formulary --calendar roman-1962 --mass
  nativitate-domini-octave` lists no commentator locus (negative result: 40 loci
  compared, 0 listed, 0 structural), so any commentator's treatment of these
  Masses must be found and checked at its locus by research, and his Mass
  identified by its elements.
- Standing of every carrying author is checked against
  `src/sources/inventories/author-standing-v1.toml`.

## Shared records: observations for their owners

This stage owns no source, calendar, ledger or tool record, so these are
reported rather than repaired.

- The chronology wiring now keys the three Masses apart, so the defect recorded
  here on 16 December is closed. The leaf's `research/chronology.toml` is older
  than that change and than later corpus work: `tools/tpt proper-chronology record
  --check` refuses it as drifted, and it still carries names such as *Introit (Ad
  primam Missam in nocte)*. Research regenerates it with `--write`, never by hand.
- `dated` and `composition-only` in the loci report are the strongest answer over
  all of an element's verses, not a verdict on one verse. Ps 2:7 stands in a
  `dated` element at the night Introit because Ps 2:1 is dated, and alone it is
  `composition-only`; the same holds for Ps 109:3 (with 109:1) and Is 9:6 (with
  Ps 97:1). There is no inconsistency to repair.
- `tools/tpt calendar-rubrics day --date 2026-12-25` reports one oration set and
  no commemoration; it does not report the three Masses or the dawn Mass's St
  Anastasia commemoration, which the formulary directs *etiam in Missis in
  cantu* against the general ceiling of RG 111 a.
- `src/sources/calendars/roman-1962/propers.yaml` encodes the dawn Introit as Is
  9:2, 6 with Ps 92:1 and does not record that its last clause matches Lk 1:33;
  it still encodes the night Epistle as Tit 2:11-15 entire, where the Missal stops in
  verse 15 and adds a close. Its other ranges agree with the pages.
- The Latin provenance ledger lacks rows for the twenty scriptural chants and
  lessons of the three Masses; the translations ledger lacks Lasance rows for
  the same twenty and carries a `project-created` English for the dawn
  Secret.
- The FSSPX API gives the St Anastasia commemoration as omitted at a sung Mass,
  against the Missal, and serves `ofPrecept = false` for the day, against the
  FSSP list. That response is not registered.

## Remaining verification for research

The leaf holds `propers/retrieved.txt`, `propers/verified.md`,
`research/scope.md`, `research/interpretations.md`, the bindings, dispositions,
review dependencies and chronology of the version 22 run. This stage used them as
leads and did not audit them. Research checks each task below against what they
record, and does afresh what they do not settle.

- Collate every element word for word against the 1962 page images at 200 and
  400 dpi, with conclusions and orthography, including the Preface (p. 284) and
  *Communicantes* (p. 304); write `propers/retrieved.txt` and
  `propers/verified.md`.
- Collate the twenty scriptural chants and lessons against Pustet 1862 and, where
  needed, Mame 1922 page images, and record the publication basis.
- Register and check the Lasance English of the chants and lessons if the study
  prints it, and Lasance's dawn Secret; otherwise give Latin with a description.
- Bind the registered ICRSP or FSSP Ordo passage for 25 December 2026 if the study
  cites an Ordo; research/scope.md (section 12) still says that none is
  registered.
- Read each appointed passage in its literary context: Ps 2 whole; Tit 2:1-15
  and 3:1-11; Ps 109 whole; Lk 1:26-38 and 2:1-40; Ps 95 whole; Is 9:1-7 in the
  Vulgate's numbering (with the Septuagint of 9:6 for the day Introit); Ps 92
  whole; Ps 117 whole; Zach 9:9-10 (with Mt 21:5 and Jn 12:15, which quote it);
  Heb 1:1-2:4; Ps 97 whole; Jn 1:1-18; Ps 88:1-19; and, for St Anastasia, only
  what her three prayers name.
- Settle the textual difficulty the interpretations will turn on before
  drafting. The three Masses set side by side three different "births" in their
  texts (*ego hodie genui te* and *ex utero ante luciferum genui te*; *natus est
  vobis hodie Salvator*; *In principio erat Verbum ... Et Verbum caro factum
  est*); check at their loci the witnesses who explain why the day has three
  Masses before any study attributes a reading of that structure to them, and
  keep the whole-day connection labelled editorial synthesis.
- Regenerate `research/chronology.toml` and its two projections, and inspect the
  chronology sources the rows cite.
- Recheck every binding fingerprint and disposition: shared source records
  registered on both sides are now `main`'s versions.
- Bind the controlling sources in `research/source-bindings.toml` and declare
  the external owners in `research/review-dependencies.toml`. The authorities
  adopted here are the 1962 facsimile artifact and its passage records, the
  facsimile-rights inventory, the Latin provenance and translations ledgers, the
  1962 Ordo Missae inventory and the Communicantes projection, Mame 1922 and its
  derivatives and projections, the Pustet 1862 text artifact, the Lasance
  edition with its rights inventory, the Clementine and Douay-Rheims editions
  and the psalm concordance, and, as computation inputs,
  `src/sources/calendars/roman-1962/propers.yaml` and `rubrics.yaml`.
- Keep `carrying_authors` in `proper-components.toml` in agreement with
  `research/interpretations.md`, and keep machine paths and scratch locations
  out of tracked records.

## Changes of 23 December 2026

- Corrected: the FSSPX Ordo does contradict the Missal on St Anastasia at a sung
  Mass; the earlier record said that no witness contradicted it.
- Corrected: the earlier report of inconsistent chronology statuses for Ps 109:3
  and Is 9:6, which misread an element's status as a verse's.
- Corrected: twenty scriptural chants and lessons, not twenty-one, lack a Latin
  ledger row; the earlier count included the day Alleluia, which is not Scripture
  and has one. research/scope.md and propers/verified.md repeat the old count.
- Closed by `main`: the chronology keys of the three Masses, and the missing Ordo
  passages for 25 December 2026.
- Added: RG 108, RGMR 434 a, 449-451, 461 and 515 b; the solemn and ferial tones
  of the Preface; the reach of RGMR 501; the misprinted letter in RG 119; the
  pointing of Jn 1:3-4.
- Confirmed on the page images: the thirty-five elements, their order, loci,
  marginal numbers, conclusions and rubrics. The rubrics that had only been
  located were read.
