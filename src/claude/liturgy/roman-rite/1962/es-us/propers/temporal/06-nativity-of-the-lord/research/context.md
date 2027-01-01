# Celebration context and complete appointed inventory: Natividad del Señor, tres Misas (1962, es-US)

Written 30 December 2026 for the `proper-study` v26 production of the Claude
1962 Spanish leaf, run `e7adf299b4719916`, seeded at commit
`8a9b90e1d559adf82bcab97673b064c74aef5f3b`, by Claude (model Claude Opus 5.6,
`claude-opus-5-6`, a Claude Code harness subagent). `ARGS.date` is 2026-12-25,
`ARGS.language` is `es-US`, and `ARGS.audience` is "asamblea parroquial hispana
de adultos en los Estados Unidos". `ARGS.research_handoff` is
`workflows/handoffs/spanish-christmas-2026-12-30/t06.md`; it and the English
counterpart's `research/context.md` and `propers/verified.md` were read as
leads. What this record states was checked again unless it is marked otherwise.

This record settles what is studied. The leaf held nothing before that stage;
`main.tex` is the reserved source owner and was not touched.

**Tested again on 31 December 2026** by the context stage of a second run,
`80b3458ad10f4b8c`, at commit `bfcbf04b4b` (Claude Opus 5.6). The first run
stopped at its fifth research review; nothing in it counts as accepted. The
second stage tested this record and repaired it, and did not write it anew:

- *Tested, no change:* the thirty-five elements, their citations, numbers,
  stations and local rubrics (PDF 98-103, 365, 385 and 55, on page images); the
  rubrics cited by number, in the text layer; every Latin phrase below, against
  `propers/verified.md`; the calendar computation and the identity check; both
  Ordos, live; and the Spanish of Torres Amat, at every appointed verse.
- *Corrected:* the statement on Torres Amat at Sal 95, 13; the statement on his
  collation tables, and the count of commas; the title line of the
  *Calendarium*; Titus 3:4 in the table of wording; the note on `titles.yaml`.
- *Added:* the literary units that research must read; the list of authorities
  bound, declared or owed; what the library has gained.
- *Not run again:* `tools/tpt calendar-rubrics day`, which needs a generated
  file that this checkout does not have. Row 1 of RG 91 was read in
  `src/sources/calendars/roman-1962/rubrics.yaml` and in the Missal's text layer.
- *By research, on the same day:* the states in the list of authorities, the PDF
  pages of RGMR 331 and 406, and what is marked done in the units, the source plan
  and the last section.
- *By source registration, on the same day:* what is said of Vilariño, and the
  notes after "*Since:*" in what the library has gained.

How a locus was checked is said in these words: "read" means read on a page
image in the first stage; "text layer" means read on the facsimile's embedded
text only; "located" means found in a tracked record and not opened at its page.
What the second stage did is dated 31 December.

Not opened: any GPT or Gemini leaf of this feast, any production or review
record of it, and the English counterpart's sections, evaluations and other
research records. No postconciliar record supplies anything here. The
postconciliar Masses of Christmas share some of these words, but they are other
formularies.

## Publication mode and authorization

- `guidance/liturgy/propers-production-plan.md` carries the line "Authorized
  2026-12-16: provider `claude`, identity
  `liturgy/roman-rite/1962/es-us/propers/temporal/06-nativity-of-the-lord`".
  No `- Withdrawn` line names this identity, and the plan says that no
  reference-only target is currently authorized. The ordinary schema-2 mode
  applies, with `propers/retrieved.txt` and `propers/verified.md`.
- A public-domain Latin antecedent was read for all thirty-five elements
  (below), so the sources support `appointed_text_completeness = "complete"`.
  Research confirms this.
- Counterpart (en-US): `claude/liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord`.
  Its section architecture, as the handoff gives it, is kept: the same component
  keys and kinds, interpretations and element keys. Its prose is not read.

## Identity, title and governing books

- Canonical identity: `liturgy/roman-rite/1962/es-us/propers/temporal/06-nativity-of-the-lord`,
  catalog ID `06`, calendar family `roman-1962`; mass key
  `nativitate-domini-octave` in the finding aid
  `src/sources/calendars/roman-1962/propers.yaml`. One identity holds the three
  Masses; none of them has a leaf of its own.
- Latin title, read: *Tempus Nativitatis* / *Die 25 decembris* / *In Nativitate
  Domini* / *I classis cum octava II classis*.
- Spanish title: **Natividad del Señor**. This is the title in the owning
  catalog `es/library/traditional-latin-mass.md` (row 06, "Natividad del Señor
  (25 de diciembre)"). `src/sources/calendar-ics/es-US/titles.yaml` has the same
  words for the feast in its shared entries, and no separate `roman-1962` entry.
  R. Vilariño, *Devocionario completo*, 5th ed., Bilbao 1923, printed p. 154
  (PDF 156, read), heads it "Fiesta de la Natividad del Señor". *Navidad* is
  the familiar name; the prose may use it, but it is not the title.
- Names of the Masses: **Misa de la noche**, **Misa de la aurora**, **Misa del
  día**. Vilariño has "Primera misa", "Segunda misa (De la Aurora, o de los
  Pastores)" and "Tercera misa". The Missal says *in Nocte*, not *in media
  nocte*. *Misa de medianoche* and *Misa de Gallo* are familiar names. No hour
  was found in a text-layer search of the 1962 rubrical pages, so none is to be
  given as the Missal's.
- Other Spanish names: I clase; octava de II clase; color blanco; tiempo de
  Navidad. The stations are printed headings, not texts: *Statio ad S. Mariam
  maiorem ad Praesepe* (night), *Statio ad S. Anastasiam* (dawn), *Statio ad S.
  Mariam maiorem* (day).
- Governing edition: *Missale Romanum*, editio typica, Vatican 1962
  (`edition.catholic-church.missale-romanum.vatican-typica-1962`), on the page
  images of `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
  The copy used matched the registered SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`. Read: PDF
  98-103 at 300 dpi (the formulary), PDF 365 (Preface) and 385
  (*Communicantes*), PDF 55 (the *Calendarium*), PDF 16, 29 and 33 (rubrics).
- Page numbering: in the Proper of Time, and for the Preface and Canon pages
  cited here, the PDF page runs 81 ahead of the printed page (PDF 98 is p. 17).
  In the rubrics the printed number runs two ahead of the PDF page (PDF 16 is
  p. XVIII). In the *Calendarium* it runs two behind (PDF 55 is p. LIII).
- Formulary boundary: marginal nos. 108-140, printed pp. 17-22. The Vigil
  (identity `05`) ends before p. 17. No. 140 ends in the left column of p. 22,
  where the Sunday within the octave (identity `07`) begins. No text of either
  neighbour enters these Masses.
- `src/sources/inventories/missal-expected-targets-v1.toml` carries the same
  three forms as `roman-1962.temporal.nativity-night`, `-dawn` and `-day`, and
  St Anastasia as an attached commemoration of "second Mass only".
- Territory: the universal 1962 calendar. No diocese, titular, patron or
  religious calendar was supplied, so none is computed.
- Language: Latin is the liturgical text. No Spanish text in this study is
  proclaimed or approved for the 1962 Mass.
- Cycle: the 1962 Missal has no Lectionary cycle. The requested formulary and
  the one appointed on the date are the same.

## Occurrence on Friday 25 December 2026

- **Calendar.** *Calendarium*, p. LIII (PDF 55, read): 25 December, letter *b*,
  *In Nativitate Domini, I classis cum oct.*, with *In secunda Missa:
  Commemoratio S. Anastasiae Mart.* The dominical letter of 2026 is *D*, so the
  date is a Friday and 27 December the Sunday within the octave.
- **Computation (finding aid only).** `tools/tpt calendar-days day --calendar
  roman-1962 --date 2026-12-25 --json` returns `nativitate-domini-octave`, rank
  I, season `christmastide`, nothing unresolved. `tools/tpt calendar-rubrics
  day` for the same date names the same feast, on row 1 of RG 91.
  `tools/check-proper-identity --calendar roman-1962` on this leaf passes:
  "Identity 06 is registered in the roman-1962 calendar".
- **Precedence.** RG 91, row 1 (PDF 14, text layer): the Nativity stands with
  Easter and Pentecost above every other day. RG 64 and 67 (PDF 13, text layer)
  give its octave the II class. Its rank does not depend on the weekday.
- **Season.** RG 71-72 (PDF 13, text layer): Christmastide begins at First
  Vespers of the Nativity.
- **Colour.** White, for the season and the feast (RG 119, 120 a, PDF 17, text
  layer).
- **Dated official witnesses**, both read live on 30 December 2026 and both
  registered in a state of 16 December. Read live again on 31 December: no change.
  - FSSP France, <https://www.fssp.fr/ordo-du-mois/>: *Vendredi 25 décembre*,
    *Nativité de Notre-Seigneur (fête d'obligation)*, *1ère classe, Blanc*.
    Passage `passage.fssp-france.ordo-du-mois.2026-12-16-web.2026-12-25`.
  - ICRSP France, <https://icrspfrance.fr/ordo.php?d=2026-12-25>: I class with
    an octave of the II class, white; the three Masses *Dominus dixit*, *Lux
    fulgebit* and *Puer natus est*, each with Gloria, Credo, and the Preface and
    *Communicantes* of the Nativity; *Mém. de Ste Anastasie, Martyre* in the
    dawn Mass only; *Les Prêtres peuvent célébrer trois Messes*. Passage
    `passage.icrsp-france.ordo.2026-12-16-web.2026-12-25`.
  Neither is a Spanish or U.S. Ordo; none with the 1962 calendar is registered
  in Spanish, and none was sought. The leaf cites these two by their French
  names if it cites them at all.

The rubrics, the computation and both Ordos agree on the feast. The second Ordo
also agrees with the Missal on each of the three Masses.

## The three Masses: shared, proper, optional

**What the three share.** The feast, class, colour and season; Gloria (RGMR
431 a, PDF 29, read); Credo (printed after each Gospel, and *per totam octavam*
after the first); the Preface of the Nativity; the *Communicantes* of the
Nativity, except for one word; the Roman Canon, with no proper *Hanc igitur*.
At a sung Mass all kneel at *Et incarnatus est* in the Credo (RGMR 518 b, PDF
34, text layer).

**What is proper to each.** Every antiphon, oration, lesson and Gospel. No
element is repeated whole between Masses. Two things recur within them:

- Ps 2:7 is the Introit and the Alleluia of the night; Ps 109:3 is its Gradual
  and its Communion.
- The day's Gradual and Communion both have *Viderunt omnes fines terrae
  salutare Dei nostri* (Ps 97:3), and its Introit verse is from the same psalm.

**The one word that changes.** The *Communicantes* says *noctem sacratissimam
celebrantes, qua* in the first Mass only, and *diem sacratissimum celebrantes,
quo* in the second, the third and through the octave (rubric on p. 18, no. 115,
and text on p. 304, no. 1093, read).

**What depends on the day, the place or the priest.**

| Matter | Rule | What the studies may say |
|---|---|---|
| Number of Masses | *In festo Nativitatis Domini quivis sacerdos tres Missas celebrare potest* (p. 17, read) | A permission. A priest may say one, two or three. |
| Conventual Mass | Two are said, *una in nocte et altera in die* (RGMR 296, PDF 20, text layer) | Binds choirs, not parishes. |
| Which Mass a person hears | A local fact | Do not presume that the assembly heard all three. |
| St Anastasia | *Et fit commemoratio S. Anastasiae Mart., etiam in Missis in cantu* (p. 19, read) | **Appointed, not optional**, in the dawn Mass only, low or sung. |
| Kneeling at *Et Verbum caro factum est* | *Hic genuflectitur* in the third Gospel (p. 21, read) | In the third Mass this stands in the Gospel itself. |
| Last Gospel | *In fine huius Missae non dicitur ultimum Evangelium* (p. 22, read; RGMR 510 b, PDF 33, read) | Omitted in the third Mass. Said in the first and second (RGMR 509, read). |
| Preface tone | Solemn tone when sung (RGMR 515, PDF 34, text layer) | No effect on the words. |
| Homily | After the Gospel as opportunity allows (RGMR 474, PDF 31, text layer) | The Missal prints none. |
| Ablutions of a priest who says two or three Masses | *Ritus servandus*, tit. XIV (PDF 67, text layer) | Concerns the priest only. |

*The commemoration of St Anastasia.* RG 109 lists the privileged commemorations
and she is not among them; RG 111 a admits only a privileged one on days of the
I class (p. XVIII, PDF 16, read). Her commemoration therefore rests on the
Missal's own rubric in the formulary and on the *Calendarium*, not on the
general rule.

*Other additions.* RGMR 434 a (PDF 29, read) admits one oration, with at most
one privileged commemoration, and in named cases a prayer joined *sub unica
conclusione*. An *oratio imperata* is excluded (RGMR 457 d, PDF 30, text layer),
as is a priest's votive oration (RGMR 461, PDF 31, text layer). Votive and
Requiem Masses do not displace the feast, a funeral Mass is prohibited
(RGMR 406 a), and the consecration of a church is forbidden on this day by name
(RGMR 331, PDF 22; 406 is on PDF 27; text layer). No local fact was supplied and none is
computed.

The printed rubric after no. 140, on a votive Mass of Christ within the octave,
does not concern the day.

## Appointed inventory

Element keys are the counterpart's. Loci are printed page and marginal number.
All were read. Psalms carry the Vulgate number first and the Hebrew number in
parentheses; the cited verse numbers are the same in both. *Is* 9, 2. 6 is
9, 1. 5 in the Hebrew numbering. Every element is **required in its own Mass**;
no element is optional or alternative.

### First Mass: Misa de la noche

| Key | Spanish name; printed citation | Spanish citation | Locus |
|---|---|---|---|
| 1 `night-introit` | Introito; *Ps. 2, 7*, v. *ibid., 1* | *Sal 2, 7. 1* | p. 17, no. 108 |
| 2 `night-collect` | Colecta | none | p. 17, no. 109 |
| 3 `night-epistle` | Epístola; *Tit. 2, 11-15* | *Tt 2, 11-15* (stops within v. 15) | pp. 17-18, no. 110 |
| 4 `night-gradual` | Gradual; *Ps. 109, 3 et 1* | *Sal 109 (110), 3. 1* | p. 18, no. 111 |
| 5 `night-alleluia` | Aleluya; *Ps. 2, 7* | *Sal 2, 7* | p. 18, no. 112 |
| 6 `night-gospel` | Evangelio; *Luc. 2, 1-14* | *Lc 2, 1-14* | p. 18, no. 113 |
| 7 `night-offertory` | Ofertorio; *Ps. 95, 11 et 13* | *Sal 95 (96), 11. 13* | p. 18, no. 114 |
| 8 `night-secret` | Secreta | none | p. 18, no. 115 |
| 9 `preface` | Prefacio de la Natividad (all three Masses) | none | p. 284, no. 1073; rubric p. 18 |
| 10 `communicantes` | *Communicantes* de la Natividad (all three Masses) | none | p. 304, no. 1093; rubric p. 18 |
| 11 `night-communion` | Comunión; *Ps. 109, 3* | *Sal 109 (110), 3* | p. 18, no. 116 |
| 12 `night-postcommunion` | Poscomunión | none | p. 19, no. 117 |

### Second Mass: Misa de la aurora

| Key | Spanish name; printed citation | Spanish citation | Locus |
|---|---|---|---|
| 13 `dawn-introit` | Introito; *Isai. 9, 2 et 6*, v. *Ps. 92, 1* | *cf. Is 9, 2. 6*; *Sal 92 (93), 1*; also *cf. Lc 1, 33*, not cited in the Missal | p. 19, no. 118 |
| 14 `dawn-collect` | Colecta | none | p. 19, no. 119 |
| 15 `dawn-collect-st-anastasia` | Colecta de santa Anastasia | none | p. 19, no. 120 |
| 16 `dawn-epistle` | Epístola; *Tit. 3, 4-7* | *Tt 3, 4-7* | p. 19, no. 121 |
| 17 `dawn-gradual` | Gradual; *Ps. 117, 26, 27 et 23* | *Sal 117 (118), 26. 27. 23* | p. 19, no. 122 |
| 18 `dawn-alleluia` | Aleluya; *Ps. 92, 1* | *cf. Sal 92 (93), 1* | p. 19, no. 123 |
| 19 `dawn-gospel` | Evangelio; *Luc. 2, 15-20* | *Lc 2, 15-20* | pp. 19-20, no. 124 |
| 20 `dawn-offertory` | Ofertorio; *Ps. 92, 1-2* | *Sal 92 (93), 1-2* | p. 20, no. 125 |
| 21 `dawn-secret` | Secreta | none | p. 20, no. 126 |
| 22 `dawn-secret-st-anastasia` | Secreta de santa Anastasia | none | p. 20, no. 127 |
| 23 `dawn-communion` | Comunión; *Zach. 9, 9* | *cf. Zac 9, 9* | p. 20, no. 128 |
| 24 `dawn-postcommunion` | Poscomunión | none | p. 20, no. 129 |
| 25 `dawn-postcommunion-st-anastasia` | Poscomunión de santa Anastasia | none | p. 20, no. 130 |

### Third Mass: Misa del día

| Key | Spanish name; printed citation | Spanish citation | Locus |
|---|---|---|---|
| 26 `day-introit` | Introito; *Isai. 9, 6*, v. *Ps. 97, 1* | *cf. Is 9, 6*; *Sal 97 (98), 1* | p. 20, no. 131 |
| 27 `day-collect` | Colecta | none | p. 20, no. 132 |
| 28 `day-epistle` | Epístola; *Hebr. 1, 1-12* | *Hb 1, 1-12* | p. 21, no. 133 |
| 29 `day-gradual` | Gradual; *Ps. 97, 3-4 et 2* | *Sal 97 (98), 3-4. 2* | p. 21, no. 134 |
| 30 `day-alleluia` | Aleluya; no citation printed | none | p. 21, no. 135 |
| 31 `day-gospel` | Evangelio; *Io. 1, 1-14* (heading *Initium*) | *Jn 1, 1-14* | p. 21, no. 136 |
| 32 `day-offertory` | Ofertorio; *Ps. 88, 12 et 15* | *Sal 88 (89), 12. 15* | p. 21, no. 137 |
| 33 `day-secret` | Secreta | none | p. 22, no. 138 |
| 34 `day-communion` | Comunión; *Ps. 97, 3* | *Sal 97 (98), 3* | p. 22, no. 139 |
| 35 `day-postcommunion` | Poscomunión | none | p. 22, no. 140 |

There is no Tract, Sequence, prophecy, proper *Hanc igitur*, *Oratio super
populum*, shorter form or alternative reading in any of the three.

### Latin as read

Accents and ligatures are omitted here; `propers/verified.md` is to carry the
exact transcription. In this stage every word of the counterpart's
`verified.md` was compared with the 1962 text layer, and doubtful places, the
Preface and the *Communicantes* with the page image. No word differed.

**Noche**

- **Introit.** *Dominus dixit ad me: Filius meus es tu, ego hodie genui te.* Ps.
  *Quare fremuerunt gentes: et populi meditati sunt inania?*
- **Collect.** *Deus, qui hanc sacratissimam noctem veri luminis fecisti
  illustratione clarescere: da, quaesumus; ut, cuius lucis mysteria in terra
  cognovimus, eius quoque gaudiis in caelo perfruamur: Qui tecum vivit et regnat
  in unitate.*
- **Epistle.** From *Carissime: Apparuit gratia Dei Salvatoris nostri omnibus
  hominibus* to *Haec loquere, et exhortare: in Christo Iesu Domino nostro.*
- **Gradual.** *Tecum principium in die virtutis tuae: in splendoribus
  sanctorum, ex utero ante luciferum genui te.* V. *Dixit Dominus Domino meo:
  Sede a dextris meis: donec ponam inimicos tuos, scabellum pedum tuorum.*
- **Alleluia.** V. *Dominus dixit ad me: Filius meus es tu, ego hodie genui te.*
- **Gospel.** From *In illo tempore: Exiit edictum a Caesare Augusto* to *et in
  terra pax hominibus bonae voluntatis.*
- **Offertory.** *Laetentur caeli, et exsultet terra ante faciem Domini: quoniam
  venit.*
- **Secret.** *Accepta tibi sit, Domine, quaesumus, hodiernae festivitatis
  oblatio: ut, tua gratia largiente, per haec sacrosancta commercia, in illius
  inveniamur forma, in quo tecum est nostra substantia: Qui tecum.*
- **Preface.** *… Quia per incarnati Verbi mysterium nova mentis nostrae oculis
  lux tuae claritatis infulsit: ut, dum visibiliter Deum cognoscimus, per hunc
  in invisibilium amorem rapiamur. …*
- **Communicantes.** *Communicantes, et (noctem sacratissimam) diem
  sacratissimum celebrantes, quo (qua) beatae Mariae intemerata virginitas huic
  mundo edidit Salvatorem: sed et memoriam venerantes, in primis eiusdem
  gloriosae semper Virginis Mariae, Genetricis eiusdem Dei et Domini nostri Iesu
  Christi*, and the Canon continues.
- **Communion.** *In splendoribus sanctorum, ex utero ante luciferum genui te.*
- **Postcommunion.** *Da nobis, quaesumus, Domine Deus noster: ut, qui
  Nativitatem Domini nostri Iesu Christi mysteriis nos frequentare gaudemus;
  dignis conversationibus ad eius mereamur pervenire consortium: Qui tecum.*

**Aurora**

- **Introit.** *Lux fulgebit hodie super nos: quia natus est nobis Dominus: et
  vocabitur Admirabilis, Deus, Princeps pacis, Pater futuri saeculi: cuius regni
  non erit finis.* Ps. *Dominus regnavit, decorem indutus est: indutus est
  Dominus fortitudinem, et praecinxit se.*
- **Collect.** *Da nobis, quaesumus, omnipotens Deus: ut, qui nova incarnati
  Verbi tui luce perfundimur; hoc in nostro resplendeat opere, quod per fidem
  fulget in mente. Per eundem Dominum.*
- **Collect of St Anastasia.** *Da, quaesumus, omnipotens Deus: ut, qui beatae
  Anastasiae Martyris tuae solemnia colimus; eius apud te patrocinia sentiamus.*
- **Epistle.** From *Carissime: Apparuit benignitas et humanitas Salvatoris
  nostri Dei* to *secundum spem vitae aeternae: in Christo Iesu Domino nostro.*
- **Gradual.** *Benedictus qui venit in nomine Domini: Deus Dominus, et illuxit
  nobis.* V. *A Domino factum est istud: et est mirabile in oculis nostris.*
- **Alleluia.** V. *Dominus regnavit, decorem induit: induit Dominus
  fortitudinem, et praecinxit se virtute.*
- **Gospel.** From *In illo tempore: Pastores loquebantur ad invicem* to *sicut
  dictum est ad illos.*
- **Offertory.** *Deus firmavit orbem terrae, qui non commovebitur: parata sedes
  tua, Deus, ex tunc, a saeculo tu es.*
- **Secret.** *Munera nostra, quaesumus, Domine, Nativitatis hodiernae mysteriis
  apta proveniant, et pacem nobis semper infundant: ut, sicut homo genitus idem
  refulsit et Deus, sic nobis haec terrena substantia conferat, quod divinum
  est. Per eundem Dominum.*
- **Secret of St Anastasia.** *Accipe, quaesumus, Domine, munera dignanter
  oblata: et, beatae Anastasiae Martyris tuae suffragantibus meritis, ad nostrae
  salutis auxilium provenire concede.*
- **Communion.** *Exsulta, filia Sion, lauda, filia Ierusalem: ecce Rex tuus
  venit sanctus, et salvator mundi.*
- **Postcommunion.** *Huius nos, Domine, sacramenti semper novitas natalis
  instauret: cuius Nativitas singularis humanam reppulit vetustatem. Per eundem
  Dominum.*
- **Postcommunion of St Anastasia.** *Satiasti, Domine, familiam tuam muneribus
  sacris: eius, quaesumus, semper interventione nos refove, cuius solemnia
  celebramus.*

**Día**

- **Introit.** *Puer natus est nobis, et filius datus est nobis: cuius imperium
  super humerum eius: et vocabitur nomen eius, magni consilii Angelus.* Ps.
  *Cantate Domino canticum novum, quia mirabilia fecit.*
- **Collect.** *Concede, quaesumus, omnipotens Deus: ut nos Unigeniti tui nova
  per carnem Nativitas liberet; quos sub peccati iugo vetusta servitus tenet.
  Per eundem Dominum*, with the whole conclusion printed.
- **Epistle.** From *Multifariam, multisque modis olim Deus loquens patribus in
  prophetis* to *et anni tui non deficient.*
- **Gradual.** *Viderunt omnes fines terrae salutare Dei nostri: iubilate Deo,
  omnis terra.* V. *Notum fecit Dominus salutare suum: ante conspectum gentium
  revelavit iustitiam suam.*
- **Alleluia.** V. *Dies sanctificatus illuxit nobis: venite, gentes, et adorate
  Dominum: quia hodie descendit lux magna super terram.*
- **Gospel.** From *In principio erat Verbum* to *plenum gratiae et veritatis.*
- **Offertory.** *Tui sunt caeli, et tua est terra: orbem terrarum, et
  plenitudinem eius tu fundasti: iustitia et iudicium praeparatio sedis tuae.*
- **Secret.** *Oblata, Domine, munera, nova Unigeniti tui Nativitate sanctifica:
  nosque a peccatorum nostrorum maculis emunda. Per eundem Dominum.*
- **Communion.** *Viderunt omnes fines terrae salutare Dei nostri.*
- **Postcommunion.** *Praesta, quaesumus, omnipotens Deus: ut natus hodie
  Salvator mundi, sicut divinae nobis generationis est auctor; ita et
  immortalitatis sit ipse largitor: Qui tecum.*

### Working Spanish descriptions of the orations

These describe what each prayer asks. They are not translations and are not to
be set as prayers. The studies phrase their own.

- **Noche, Colecta.** Dios hizo brillar esta noche con la luz verdadera; la
  Iglesia pide que quienes conocieron en la tierra los misterios de esa luz
  gocen de ella en el cielo.
- **Noche, Secreta.** Por el santo intercambio que se celebra, pide que los
  fieles sean hallados conformes a Cristo, en quien nuestra naturaleza está
  unida a Dios.
- **Noche, Poscomunión.** Quienes celebran con gozo el nacimiento del Señor
  piden llegar, por una vida digna, a la compañía de él.
- **Aurora, Colecta.** Bañados por la luz nueva del Verbo encarnado, los fieles
  piden que se vea en sus obras lo que la fe hace brillar en su mente.
- **Aurora, Secreta.** Pide que los dones convengan al misterio del día y traigan
  la paz: como el que nació hombre resplandeció también como Dios, así esta
  materia terrena les dé lo que es divino.
- **Aurora, Poscomunión.** Pide que la novedad del nacimiento, presente en el
  sacramento, renueve siempre a los fieles, pues ese nacimiento único apartó la
  vejez del hombre. The construction of *sacramenti … novitas natalis* is for
  research to settle.
- **Santa Anastasia.** The Collect asks to feel her patronage before God, the
  Secret that the gifts help toward salvation with the support of her merits,
  and the Postcommunion that her intercession refresh those whom the gifts have
  fed.
- **Día, Colecta.** Pide que el nuevo nacimiento del Unigénito en la carne libre
  a quienes la antigua servidumbre tiene bajo el yugo del pecado.
- **Día, Secreta.** Pide que ese nacimiento santifique los dones y limpie de sus
  pecados a los fieles.
- **Día, Poscomunión.** El Salvador nacido hoy es autor de nuestro nacimiento
  divino; se pide que sea también quien dé la inmortalidad.

### Wording against the Clementine Vulgate

The counterpart's comparison was checked in this stage against the tracked
Clementine (`src/sources/bibles/clementine-vulgate/`) for every chant verse and
for the first and last verses of each lesson. The verses inside the lessons were
not compared again. These are observations of wording. No origin is asserted.

| Element | What the Missal does |
|---|---|
| Night Introit, Alleluia | Same words as Ps 2:7 and 2:1 |
| Night Gradual, Communion | Same words as Ps 109:3 and 1, but joined differently: the Missal puts *in splendoribus sanctorum* with *ex utero*, the Clementine with *in die virtutis tuae* |
| Night Offertory | Joins Ps 95:11a to 95:13; *ante faciem* for *a facie*; keeps only *quoniam venit* |
| Dawn Introit | A composed text. *Lux fulgebit hodie super nos* is not Is 9:2 (*lux orta est eis*). Of the titles of Is 9:6 it lacks *Consiliarius* and *Fortis* and changes the order. *Cuius regni non erit finis* is close to Lk 1:33 (*et regni eius non erit finis*), not to Is 9:7 (*pacis non erit finis*) |
| Dawn Alleluia | *induit … induit … virtute*; the Clementine has *indutus est* twice and no *virtute* |
| Dawn Gradual | First halves of Ps 117:26 and 27, then 23 whole; same words |
| Dawn Offertory | *Deus* twice where Ps 92:1-2 has none; *Etenim* absent |
| Dawn Communion | *lauda*, *venit*, *sanctus* and *mundi* for *iubila*, *veniet tibi*, *iustus* and no *mundi*; *satis* absent |
| Day Introit | *Puer*, *cuius imperium*, *magni consilii Angelus*; the Clementine has *Parvulus*, *factus est principatus* and other titles |
| Day Gradual, Communion | *fines* for *termini*; *ante conspectum* for *in conspectu* |
| Day Offertory | *orbem terrarum* for *orbem terrae* |
| Epistles from Titus | *Carissime* added; *enim* (2:11) and *Cum autem* (3:4) absent; in 3:4 *Apparuit* is moved to the front, so that both lessons open with it (the Clementine has *Cum autem benignitas et humanitas apparuit*); the close *in Christo Iesu Domino nostro* added. The night lesson stops in 2:15 before *et argue cum omni imperio. Nemo te contemnat* |
| Gospels from Luke | *In illo tempore* takes the place of the narrative opening of 2:1 and 2:15 |
| Day Gospel | Same words. The Missal points *factum est nihil, quod factum est: in ipso vita erat*; the Clementine has a full stop for the colon. Both keep *quod factum est* with v. 3 |

The day Alleluia has no printed citation and is not a verse of Scripture.
*Illuxit nobis* stands in Ps 117:27 and *lucem magnam* in Is 9:2: resemblances
only.

## Spanish names and citation forms

From `src/sources/inventories/liturgical-terms-es-us-v1.toml`,
`[[mass_parts_1962]]`: *Introito, Colecta, Epístola, Gradual, Aleluya,
Evangelio, Ofertorio, Secreta, Prefacio, Comunión, Poscomunión, Último
Evangelio, Estación*. Only *Colecta*, *Evangelio* and *Prefacio* are recorded
there as verified. Vilariño 1923, printed pp. 154-160 (PDF 156-162, read), heads
the parts of these Masses *Introito, Oración, Epístola, Gradual, Secuencia del
santo Evangelio* (*Principio del santo Evangelio* in the third), *Ofertorio,
Secreta, Prefacio, Comunión, Poscomunión*, with *Aleluya* as the chant's own word
and *Oración* where this leaf writes *Colecta*. He is a 1923 devotional and not a 1962 missal.

Books and abbreviations, from `[[books]]` in the same file: Salmos (Sal), Isaías
(Is), Lucas (Lc) and Hebreos (Hb) are recorded as verified; Zacarías (Zac), Juan
(Jn) and Tito (Tt) are listed but not verified there. The leaf uses these forms
throughout. Style: chapter, comma, verse; separate verses joined by a period;
psalms with both numbers and the Vulgate first.

## Rights and study-text routes

### Latin

- **Antecedent, all thirty-five elements.** *Missale Romanum*, Tours, Mame 1922,
  `artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a`
  (hash matched). PDF 133-139 (printed pp. 19-25), and PDF 443 (p. 329) for the
  Preface and *Communicantes*, were read in this stage at 130 dpi. It has the
  1962 words apart from spelling (*Jesu, ejus, eumdem*, and *Genitricis* for
  *Genetricis*). Its shortened conclusions and its rubrics are not used. It has
  the Gospel of the Epiphany read at the end of the third Mass, which the 1962
  Missal does not have. The low resolution is enough for the words, not for accents.
- `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` has 27
  `permitted` rows for this Mass: the nine principal orations, the three of St
  Anastasia, the day Alleluia, and fourteen other chants. It has none for the
  six lessons, the Preface or the *Communicantes*; for these the Mame pages are
  the antecedent. Pustet, Ratisbon 1862, pp. 16-20, is a second one, located in
  the counterpart's record and not opened here.
- The rights basis is
  `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`.

### Spanish witness for the whole of the three Masses: Vilariño 1923

`edition.remigio-vilarino.devocionario-completo.1923-bilbao-quinta`, artifact
`amadores-pdf-6b430b6f` (hash matched), public domain in the United States.
Printed pp. 154-160 give a Spanish version of every element above except the
*Communicantes*. It is a devotional version of its time. It is not an approved
translation, and it is not a source for the 1962 rubrics: at the end of the
third Mass it has "Al fin se lee el Evangelio de la Epifanía".

- **Already admitted for publication** in
  `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`: seven orations
  (night Collect and Postcommunion; dawn Collect and Postcommunion; day Collect,
  Secret and Postcommunion), with their text in the artifact
  `sunday-orations-es-1c7ac532`, and the Preface of the Nativity, in
  `four-prefaces-es`. If quoted, they are credited to him, kept as printed, and
  described as a historical version.
- **Registered, and not admitted for publication**: the headings and the names
  of the parts, the dawn Introit, Secret and Communion, the day Introit and
  Alleluia, and the line on the last Gospel (bindings 569-575). They were
  compared with the page on 31 December 2026. The rights inventory does not
  name them, so the study may report their wording and may not reprint them as
  its text.
- **Not registered**: the night Secret, the three orations of St Anastasia, and
  the other chants and the lessons.
- He translates *haec terrena substantia* in the dawn Secret as "este su cuerpo
  terreno", which the Latin does not support; do not rest an argument on it.
- He supplies Spanish for wording of the Missal that no Bible carries:
  - dawn Introit: "Hoy brillará la luz sobre nosotros, porque nos ha nacido el
    Señor, el cual se llamará Admirable, Dios, Príncipe de la paz, Padre del
    siglo futuro, cuyo imperio no tendrá fin";
  - dawn Communion: "Regocíjate, hija de Sión; canta, hija de Jerusalén: ya
    viene tu rey, el Santo y Salvador del mundo";
  - day Introit: "Un niño nos ha nacido, y se nos ha dado un hijo que lleva
    sobre sus hombros su poderío y tendrá por nombre el Angel del gran consejo";
  - day Alleluia: "El día santo ha amanecido para nosotros; venid, naciones, y
    adorad al Señor; porque hoy ha descendido una luz grande sobre la tierra".
- Where he departs from the Latin: "Hermanos" for *Carissime*; no equivalent of
  *virtute* in the dawn Alleluia; no added close in the dawn Epistle; "al
  Salvador que nuestro Dios ha enviado" for *salutare Dei nostri*.

**Gaps.** No Spanish witness is known here for the *Communicantes*; it is given
in Latin and described. No copyrighted Spanish hand missal was consulted or is
used, and no text for vocal prayer is composed or translated.

### Scripture study text: Torres Amat

`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`,
through the Emendatio CC0 transcription at `src/sources/bibles/torres-amat/`,
Vulgate numbering. It is a public-domain study text and must be labelled so
where Scripture first appears and in the scope appendix. Latin is what the 1962
Mass proclaims. Every appointed verse exists in it; **no verse is missing**. Its
*vosotros* and its 1883 spelling stay.

Every appointed verse was compared with the page scan in the first stage and
again on 31 December. No word differs from the print. Two commas do, both in the
dawn Gospel: Lc 2, 16 prints "á María, y á Joseph" and Lc 2, 20 prints "habian
oido y visto, segun"; the transcription lacks both. Two tables registered on 31
December for another guide cover part of these loci: `scan-collation-a4eb54a7`
and `scan-corrections-57092d6f` of this edition, for Is 9, 2. 6; Zac 9, 9;
Lc 1, 33; Lc 2, 14-20; and Tt 3, 4-7. They have the same two commas. No table
covers the psalms, Is 9, 7, Lc 2, 1-13, Jn 1, Tt 2 or Hb 1. Of the images fetched
on 31 December, AI158 leaves 15, 51, 176 and 387 came in a coarse encoding:
enough for the words, not for accents, nor for the italics of Is 9, 7, which
rest on the first reading. The transcription also drops the italics that
mark the translator's additions; they are restored here. A quotation must not
credit them to the sacred text.

| Passage | Leaf read (Internet Archive index) | Words printed in italic |
|---|---|---|
| Sal 2, 1. 7 | AI158, 15 | v. 1 *tanto* |
| Sal 88, 12. 15 | AI158, 51 | none |
| Sal 92, 1-2 | AI158, 53 | v. 1 *tambien*; v. 2 *oh Señor* |
| Sal 95, 11. 13 | AI158, 54 | none |
| Sal 97, 1-4 | AI158, 54-55 | v. 3 *de sus promesas*; v. 4 *pues* |
| Sal 109, 1. 3 | AI158, 62 | none |
| Sal 117, 23. 26-27 | AI158, 64 | v. 23 *sumamente*; v. 26 *mil*; v. 27 *de los Tabernáculos*, *que lleguen* |
| Is 9, 2. 6-7 | AI158, 176 | v. 6 *ó la divisa del rey*; v. 7 *reinar*, *es el que* |
| Zac 9, 9 | AI158, 387 | none |
| Lc 1, 33 | AI159, 74 | none |
| Lc 2, 1-20 | AI159, 75 | v. 2 *que despues fué*; v. 11 *ó Mesías*, *nuestro*; v. 20 *por el Ángel* |
| Jn 1, 1-14 | AI159, 110 | v. 1 *ya*; v. 5 *medio de*; v. 8 *aquel que era*; v. 9 *El Verbo*, *cuanto es de sí*; v. 10 *con todo*; v. 13 *por la gracia*; v. 14 *para eso* |
| Tt 2, 11-15 | AI159, 305 | v. 15 *Pórtate de manera que* |
| Tt 3, 4-7 | AI159, 305 | v. 7 *que de ella tenemos* |
| Hb 1, 1-12 | AI159, 309 | v. 2 *Jesu-Christo*, *y cuanto ha existido en ellos*; v. 3 *ó persona*, *y rigiéndolo*, *sola*; v. 4 *superior y*, *ó naturaleza*; v. 7 *la Escritura*, *ó embajadores*, *ó ligeros como el viento*, *activos*; v. 8 *subsistirá*; v. 9 *y Padre*; v. 10 *se dice del Hijo de Dios*; v. 11 *siempre el mismo*; v. 12 *ó ropa así*, *ó tus dias*, *pues eres eterno* |

Where Torres Amat does not carry the Missal's wording (an honest gap, to be
stated and never filled by composing Spanish):

- **Is 9, 2. 6** at the dawn and day Introits. He has "Ahora que ha nacido un
  PARVULITO para nosotros", "el principado" and all the Vulgate's titles. He has
  neither *Lux fulgebit hodie*, nor *Puer*, nor *magni consilii Angelus*. His
  "la paz no tendrá fin" (v. 7) is not the Introit's *cuius regni*; Lc 1, 33, "Y
  su reino no tendrá fin", is closer.
- **Zac 9, 9** at the dawn Communion. "el Justo, el Salvador" and "vendrá" answer
  the Vulgate, not *venit sanctus, et salvator mundi*.
- **Tt 2, 11.** "ha iluminado á todos los hombres" does not say *apparuit*. An
  argument on the verb that opens both Epistles cannot rest on his Spanish.
- **Tt 3, 4-7** has the narrative "Pero despues que", which the Missal omits. For
  *lavacrum regenerationis* he has "haciéndonos renacer por el bautismo", an
  interpretation.
- **Sal 109, 3.** He follows the Vulgate's joining: "en el dia de tu poderío, en
  medio de los resplandores de la santidad: de mis entrañas te engendré". The
  Missal joins the splendours to the begetting. His note on "entrañas" is "De mi
  propia sustancia".
- **Sal 97, 2-3.** One Latin word, *salutare*, is "su Salvador" in v. 2 and "la
  salvacion" in v. 3.
- **Sal 95, 13** (night Offertory). The chant stops at *quoniam venit*. The
  Vulgate goes on *iudicare terram. Iudicabit orbem terrae in aequitate*; Torres
  Amat does not speak of judgment here. He prints "Á la vista del Señor, porque
  viene: viene, sí, á gobernar la tierra.—Gobernará la redondez de la tierra con
  justicia: gobernará á los pueblos con su verdad" (AI158, leaf 54, read on 31
  December). A reader who opens him at this verse finds a coming to govern. The
  judge is elsewhere on his pages: in his heading to the psalm, "que será juez de
  todos los hombres"; in v. 10, "juzgará á los pueblos con equidad"; and at
  Sal 97, 9, "viene á gobernar la tierra.—Él juzgará el orbe terráqueo con
  justicia", where his note says that in Scripture *juzgar* and *gobernar* often
  mean the same. So an argument on the word that the antiphon omits rests on the
  Latin, and must say how his Spanish differs. (This entry said until 31
  December that his sentence goes on to the judgement. It does not.)
- **Sal 92, 1 and 97, 1.** The psalm title is not sung. Begin at "El Señor reinó"
  and "Cantad al Señor".
- **Lc 2, 15** begins "Luego que los ángeles se apartaron", which the Missal
  omits. "este suceso prodigioso" stands for *hoc verbum*, so an argument on
  *verbum* cannot rest on it.
- **Jn 1, 1.** "el Verbo estaba en Dios" for *apud Deum*; his note 3 reports the
  other rendering, "con Dios", and its patristic support.
- **Jn 1, 3-4.** He ends v. 3 with "de cuantas han sido hechas", and so keeps
  *quod factum est* there, as the Missal does. His note 6 reports the other
  pointing, *factum est nihil: Quod factum est in ipso, vita erat*, from some
  codices, and says that almost no one follows it now. That is not the pointing
  of the Missal. (Corrected by the research stage, iteration 2, from the page.)
- **Tt 2, 15.** Quote only "Esto es lo que has de enseñar, y exhorta"; the rest
  is not in the lesson.

### Published Spanish for the authors of the claim skeleton

Located by file name and edition language under `src/sources/works/`; none was
opened in the first stage. `research/scope.md` 5.1 says which were used since. Research checks each before it makes its own rendering. Rights differ by
edition and are recorded with each one.

| Author | Spanish editions located |
|---|---|
| Augustine | `sermo-185` (a Christmas sermon by the usual numbering), `sermo-51`, `enarrationes-in-psalmos`, `in-iohannis-evangelium-tractatus`, `de-consensu-evangelistarum`, `epistulae`, all from BAC via augustinus.it or Sabbatismus |
| Leo the Great | `sermones` (`1969-bac-291`, `2026-sabbatismus-spanish`) |
| Gregory the Great | `homiliae-in-evangelia` (two Sabbatismus states) |
| Ambrose | `expositio-evangelii-secundum-lucam` (`1966-bac-257`, `2023-ciudad-nueva-bpa-124`) |
| Jerome | `commentarii-in-isaiam`, `commentarii-in-zachariam`, `commentariorum-in-epistolam-ad-titum` (all `2026-sabbatismus-spanish`) |
| Bede | `in-lucae-evangelium-expositio/2026-12-16-el-testigo-fiel-es` |
| Bernard | `sermones-de-tempore`, `homiliae-super-missus-est`, `sermones-in-adventu-domini` (all `2026-sabbatismus-es`) |
| John Chrysostom | `homilies-on-john` (four), `homilies-on-hebrews` (`2008-merino-ciudad-nueva`), `homilies-on-titus` (`2023-merino-ciudad-nueva`), `expositio-in-psalmos` (`2006-berlanga-ciudad-nueva`) |
| Cyril of Alexandria | `commentarius-in-isaiam`, `commentarius-in-xii-prophetas-minores`, `commentary-on-john`, `commentary-on-luke` |
| Hilary | `tractatus-super-psalmos/2026-sabbatismus-spanish` |
| Irenaeus | `adversus-haereses` (three) |
| Gaudentius | `tractatus/2017-ciudad-nueva-bpa-105` |
| Cassiodorus | `expositio-psalmorum/2026-12-16-vetera-et-nova-es` |
| Thomas Aquinas | `summa-theologiae`, `catena-aurea-in-lucam`, `super-evangelium-ioannis-lectura`, `super-hebraeos`, `super-titum` |

The search found none for Gregory of Nazianzus, Robert Bellarmine, Guéranger,
Beleth or Schuster. That does not show that no Spanish edition exists. Held
Spanish originals that may serve are John of the Cross, *Romances* on *In
principio erat Verbum* (`1914-gerardo-toledo-tomo-3`), and Luis de León, *De los
nombres de Cristo* (`1914-onis-clasicos-castellanos`).

## Literary units research must read

A lesson or a chant verse is studied in the whole unit from which it is taken.
This stage and research each left that reading to the other. It is settled here:
**research reads every unit below whole**, in the Latin, with the Greek or the
Hebrew where an argument touches it, and says in `research/scope.md` that it has
done so and what it changed.

On 31 December this stage read all of the units in the first column in the
registered Clementine text, except where the row says otherwise. That is a first
reading, for this list. It is not commentary and does not discharge research.

**Done by research on 31 December 2026** (second run, iteration 0). Every unit in
the first column was read whole; `research/scope.md` 4.1 has a row for each, and
the biblical bindings name the ranges. The last column of the tables below tells
the record as it was before that.

*What the existing record showed.* No unit was recorded as read whole.
`research/scope.md` 4.1 speaks of the chapters in one or two sentences each, and
`research/source-bindings.toml` binds the Vulgate, the Greek, the Hebrew and
Torres Amat at the appointed verses only (and Ps 95:12). The last column says
what the record touches beyond the verses sung or read. "Not read" there means
that no record shows a whole reading.

### Misa de la noche

| Unit to be read whole | Quoted in | What the whole adds | In the existing record |
|---|---|---|---|
| **Ps 2** (13 vv.) | Introit and Alleluia, v. 7; Introit verse, v. 1 | The speaker of v. 7 is the king set on Sion (v. 6); the nations are his inheritance (v. 8); the kings are called to serve (vv. 10-13) | Not read. One sentence on the rebels and the threats |
| **Ps 109 (110)** (7 vv.) | Gradual, vv. 3. 1; Communion, v. 3 | The oath of priesthood (v. 4); the judgment of nations (vv. 5-6) | Not read. Vv. 1 and 4 named |
| **Ps 95 (96)** (13 vv.) | Offertory, vv. 11. 13 | A new song and daily news of *salutare eius* (vv. 1-3); offerings brought into his courts (v. 8), in a chant sung at the Offertory; *iudicabit* already in v. 10 | Not read. The judgment named; v. 12 bound |
| **Titus**, the whole letter (chs. 1-3), ch. 2 above all | Epistle, 2:11-15 | *Enim* (2:11), which the Missal omits, ties the lesson to the duties of old and young, wives and slaves (2:1-10), who are to adorn *doctrinam Salvatoris nostri Dei* (2:10). *Salvator* is said of God and of Christ from the greeting on (1:3-4) | Not read. Ch. 1 and 2:1-10 not mentioned |
| **Lk 2** whole, with **Lk 1:26-38**; vv. 1-20 as one story | Gospel, 2:1-14 | See the dawn Mass | Not read. The parting at v. 15 is described |

### Misa de la aurora

| Unit to be read whole | Quoted in | What the whole adds | In the existing record |
|---|---|---|---|
| **Is 7-12**, and within it **8:19-9:7** (8:19-9:6 in the Hebrew) and **ch. 9** (21 vv.). This stage read 7:1-25, chs. 8 and 9, and 11:1-10 | Introit, *cf.* 9:2. 6 | The darkness of 9:2 is that of 8:20-22; the war with Syria and Ephraim is the setting; the child follows Emmanuel (7:14; 8:8, 10); the yoke is broken (9:4); 9:8-21 turns to wrath on Ephraim | Not read. 9:1 and 9:4 named; chs. 7, 8 and 10-12 absent |
| **Ps 92 (93)** (5 vv.) | Introit verse and Alleluia, v. 1; Offertory, vv. 1-2 | The floods lift their voice and the Lord is above them (vv. 3-4); the holiness of his house (v. 5) | Not read. The floods named |
| **Lk 1:26-38** | Introit, *cf.* 1:33 | The throne of David and the house of Jacob (vv. 32-33) stand before the words that the Introit resembles | Not read. Vv. 31-33 used |
| **Titus** 3 (15 vv.) in the whole letter | Epistle, 3:4-7 | *Cum autem*, omitted by the Missal, answers *Eramus enim aliquando et nos insipientes* (3:3); *fidelis sermo est* and good works follow (3:8) | Not read. The parting of 2 and 3 named |
| **Ps 117 (118)** (29 vv.) | Gradual, vv. 26. 27. 23 | A rescue from nations that surround (vv. 10-18), the gates (vv. 19-20), the stone (v. 22), *haec est dies* (v. 24), the procession to the altar (v. 27) | Not read. The rescue and v. 22 named |
| **Lk 2** whole (52 vv.); vv. 1-20 as one story | Gospel, 2:15-20 | The circumcision on the eighth day (v. 21); Simeon's *salutare tuum* and *lumen ad revelationem gentium* (vv. 30-32), and the sword (v. 35); v. 51 repeats of Mary what v. 19 says | Not read. Simeon named, through the commentators on Ps 97; vv. 21-52 not mentioned otherwise |
| **Zac 9** (17 vv.), and the oracle it opens, chs. 9-11. This stage read ch. 9 | Communion, *cf.* 9:9 | An oracle on Tyre and the Philistines (vv. 1-7); no oppressor shall pass again (v. 8); peace to the nations (v. 10); the blood of the covenant (v. 11) | Not read. V. 10 named |

### Misa del día

| Unit to be read whole | Quoted in | What the whole adds | In the existing record |
|---|---|---|---|
| **Is 9** in **Is 7-12**, as for the dawn | Introit, *cf.* 9:6 | *Parvulus enim*: the birth is the reason for the light (v. 2) and the broken yoke (v. 4) | As above |
| **Ps 97 (98)** (9 vv.) | Introit verse, v. 1; Gradual, vv. 3-4. 2; Communion, v. 3 | God's mercy to Israel (v. 3a); the King (v. 6); he comes to judge (v. 9), nearly in the words of Ps 95:13 | Not read. Vv. 3a and 9 named |
| **Heb 1-2** whole, with the places quoted in ch. 1: Ps 2:7; 2 Sam 7:14; Dt 32:43 or Ps 96:7; Ps 103:4; Ps 44:7-8; Ps 101:26-28; Ps 109:1. This stage read chs. 1-2, and of the places quoted only Ps 2 and Ps 109 | Epistle, 1:1-12 | The argument ends at 1:13-14 and in the warning of 2:1-4. Ch. 2 has the Son below the angels, sharing flesh and blood (2:14), and cites Is 8:18 (2:13) | Not read. The seven quotations are identified; ch. 2 is absent |
| **Jn 1:1-18** as one unit, then the rest of ch. 1. This stage read vv. 1-34 | Gospel, 1:1-14 | The Baptist's cry, the fullness, grace and truth through Jesus Christ, and the Son who has made God known (vv. 15-18) | Not read. Vv. 15, 16 and 18 named |
| **Ps 88 (89)** (53 vv.) | Offertory, vv. 12. 15 | The covenant with David (vv. 4-5, 20-38), *primogenitum ponam illum* (v. 28, beside *primogenitum* in Heb 1:6), then the complaint (vv. 39-52) | Not read. The promise, complaint and blessing named |

The day Alleluia and the orations of all three Masses, those of St Anastasia
included, have no scriptural locus. Verse counts are the Clementine's.

Research also widens the loci of its biblical bindings to the units it reads.

## Authorities adopted here: bound, declared or owed

"Sealed" was tested on 31 December with the repository's own functions
(`research_dependencies` and `bound_evidence` in `scripts/_proper_study.py`, the
second on metadata only). **Owed** is owed by research, or by source registration
where a record is lacking. Nothing here is accepted because it is on the list.
The state was brought up to date by research on the same day, after it had bound
what is marked *now bound*.

| Authority | Used here for | State | Owed |
|---|---|---|---|
| 1962 Missal, PDF 98-103, 365, 385 | Text and local rubrics of the three Masses | Bound at these pages | — |
| 1962 Missal, *Calendarium*, PDF 55 | Title, class, St Anastasia | Now bound at this page | — |
| 1962 Missal, *Rubricae generales*: RG 64-67, 71-72 (PDF 13); 91 (14); 109, 111 (16); 119-120 (17) | Octave, season, precedence, commemorations, colour | Now bound at these pages, with the passage `rubricae-generales-octavae` (RG 63-70) | — . RG 108-114 are also in the locus of `rubricae-generales-greater-litanies`, made for another purpose; no passage was found for RG 71-72, 91 or 119-120 |
| 1962 Missal, *Rubricae generales Missalis*: 296 (PDF 20); 331, 406 (22-28); 431, 434 (29); 457 (30); 461, 474-475 (31); 509-510 (33); 515, 518 (34) | Number of Masses, Creed, additions, Last Gospel, kneeling | Now bound at these pages (331 is on PDF 22 and 406 on PDF 27), with the passage `rubricae-generales-missalis` (nn. 424-432 and 466-510) | — |
| 1962 Missal, *Ritus servandus* XIV (PDF 67) | Ablutions, for the priest only | Now bound at this page | — |
| `src/sources/calendars/roman-1962/` `propers`, `rubrics`, `titles` | Finding aids | Declared | — |
| *Missale Romanum*, Tours, Mame 1922, PDF 133-139, 443 | Public-domain Latin antecedent of all thirty-five elements | Now bound at these pages. The provenance inventory, which is declared, names it for its 27 rows; the six lessons, the Preface and the *Communicantes* rest on it alone | — |
| Pustet, Ratisbon 1862 | Second antecedent | Located only, not sealed | Nothing, unless it is used |
| FSSP France and ICRSP France, 25 December 2026 | Dated witnesses to the feast; the second, to the three Masses | Now bound, both passages | — |
| FSSPX calendar feed, 25 December 2026 | Observation only; not adopted | This date is not registered | Nothing, unless it is used; then register it |
| Vilariño 1923, seven orations and the Preface | Spanish of those prayers | Bound; admitted by the declared rights inventory | — |
| Vilariño 1923, pp. 154-160, for the title, the names of the parts, four chants quoted above, and the Gospel of the Epiphany | Spanish usage and wording | Now bound, 569-575, each compared with the page. The Gospel of the Epiphany itself (p. 167) was not read; only the line that sends to it | Admission in the rights inventory, before any of them is printed as text |
| Clementine Vulgate | Wording; the units above | Bound; the loci now name the units | — |
| Torres Amat, verse texts and fourteen leaves | Study text | Bound; the loci now name the units, and the two tables of 31 December are bound | — |
| Spanish title: `src/sources/calendar-ics/es-US/titles.yaml` | "Natividad del Señor" | Declared. The catalog `es/library/traditional-latin-mass.md`, which owns the title, is not under `src/` and cannot be declared | — |
| Inventories: Missal rights, Latin provenance, Spanish rights, terms, expected targets | Rights, names, element lists | Declared | — |
| `guidance/liturgy/propers-production-plan.md` | Authorization | A governing control, not evidence; it cannot be declared | — |

*Acts in the AAS.* This record quotes none. It cites the rubrics as the 1962
Missal prints them. The motu proprio *Rubricarum instructum*, the decree of 26
July 1960 and the code itself (AAS 52, 1960, pp. 593-740) are registered under
`john-xxiii/rubricarum-instructum`, `holy-see/novum-rubricarum-decretum-1960` and
`catholic-church/rubricae-breviarii-et-missalis-romani`. If a later stage names
the acts, it binds those records. *Handbooks.* No rubrical handbook is quoted or
adopted. Vilariño is a devotional and no authority for the rubrics. *Ordos.* No
other than the two above.

## What the library has gained

The record was written against the library at `8a9b90e1d5`. These records were
added since. They were found through the index of passage loci and by edition;
those marked † were opened in this stage, at the record and not at the page. On
the same day research went through them, bound those that it uses, and
corrected what the last column names; `research/scope.md` 10 and 13.1 say which
are bound, and why the others are not used. The last column is of before that;
what is said in it after "*Since:*" is of the second run's source registration.

| Mass, element | Now registered | Bearing on the record |
|---|---|---|
| Day Introit | † Berno of Reichenau, *De varia psalmorum atque cantuum modulatione* (PL 142:1142-1143), a paragraph on *Puer natus est nobis* itself | A medieval comment on this chant, against Jerome's version. The record does not name him |
| Dawn Gospel (Lk 2:15-20); night Gospel, v. 14 | † Jerome, *Homilia de nativitate Domini* (Morin 1897, pp. 394-396), on Lk 2:13-19 and on the date of the feast | A sermon on the feast. The record does not name it. *Since:* bound, and the homily before and after it too (pp. 392-394 and 396-397) |
| Night Gospel, *primogenitum* (Lk 2:7) | † Jerome, *Adversus Helvidium* (PL 23), sections 4 and 19 only | `scope.md` 8.16, 10 and 14 and `interpretations.md` know this work only through Rupert. The place on *primogenitum* is still to be found and registered. *Since:* found in sections 9-10 (PL 23:192-193), read on the page and bound |
| Night Epistle | Theophylact on Tit 2:11-15 (PG 125) | `interpretations.md` has him only by Lapide's reference on 2:11. He can now be read |
| Day Epistle | Theophylact on Heb 1:1-2 (PG 125); Gregory of Nyssa, *Contra Eunomium* (English) | Not named |
| Gospels of Luke | Theophylact on Luke (PG 123), Albert and Bonaventure on Luke: each registered at Lk 2:21 only | `scope.md` 13 says that PG 123 is not registered. It is now, but the volume has not been read for Lk 2:1-20 or for Jn 1 |
| Day Offertory | Nicholas of Lyra on Ps 88 (1489) | Not named |
| Day Gospel | Hilary, *De Trinitate*; Augustine, *Confessiones*, *Sermo* 121; Jerome, *Adversus Iovinianum* (all English) | Seek the Latin before any use |
| All three | Leo in English and in PL 54; Bernard in English (1921) | Other prints of sermons already read |
| All three | Leo, *Ep.* 28.2 (English); Ephrem's hymns on the Nativity (English) | *Ep.* 28 is not named in the record; `scope.md` 10 and 13.1 set Ephrem aside as held in English only |
| Night Gospel | † Gregory, *Hom. in Ev.* 8 in Latin, PL 76, read on the page by its registrar: `latin-migne-pl76-garnier-1878.8.1-masses-and-census`, `.8.1-bethlehem`, `.8.1-manger`, `.8.2` | The leaf binds two passages of this homily from Wikisource, whose parent file is missing from the checkout (last section). `.8.2` can replace one. The other, `8.1-shepherds`, the last two sentences of section 1, has no PL 76 record yet. *Since:* it has one, and it is bound |
| Spanish | Benedict XVI, homilies of Christmas night, 2005-2012 (vatican.va, Spanish), given at postconciliar Masses | A published Spanish witness on the feast; no authority for the 1962 texts |

The same source under another record: the *Rubricae generales* have a work of
their own (above) beside the Missal's pages; Migne's PL 54 is registered as a
volume beside Leo's *Sermones*; and the two tables on Torres Amat stand under
the edition that the leaf already binds.

## Source plan for research

Items 1 to 7 are the plan of the first stage. The first run carried out most of
them. What was still open on 31 December is said in each, and in item 8.

1. **Appointed Latin.** Write `propers/retrieved.txt` and `propers/verified.md`
   from PDF 98-103, 365 and 385 at collation resolution, with accents and
   pointing. Collate the lessons, Preface and *Communicantes* with the Mame pages
   at a higher resolution than was used here. The sung Preface (no. 1043, PDF
   305-306) is located and not opened.
2. **Scripture in context.** *Done* on 31 December (`research/scope.md` 4.1). The units, whole, are those of "Literary
   units research must read"; that section replaces the shorter list that stood
   here. Check the
   Septuagint for *magni consilii Angelus* and the Greek of Jn 1, 3-4.
3. **Reception.** Carry out the passage-by-passage sweep for the four
   interpretations of the handoff (`two-births`, `light-seen`, `exchange`,
   `king-comes`). Re-verify each locus of the counterpart's `research/scope.md`
   and `research/interpretations.md` at its source. Seek a published Spanish
   translation first, and enter every quotation in `research/renderings.toml`.
4. **Vilariño.** Decide which of his versions the leaf will quote. Collate and
   register any that is not yet admitted. *Done* for the places that this file
   quotes; none of them is admitted for printing.
5. **Torres Amat.** Bind or register the scan readings above for the verses that
   are quoted. The images fetched for AI158 leaves 15, 53, 54, 62 and 64 match
   registered hashes. Those for AI158 leaves 51, 55, 176 and 387 and AI159
   leaves 74, 75, 110, 305 and 309 are new encodings of pages already registered;
   the IIIF service is known to vary them. On 31 December 2026 the
   source-registration stage gave each of these its own record.
6. **Chronology.** Generate it with `tools/tpt proper-chronology`.
   `proper-chronology loci`, run here on this leaf, resolves 33 keys and omits
   the Preface and *Communicantes*, which have no scriptural locus. It dates the
   night Introit, Gradual, Gospel and Offertory, the dawn Gospel, and the day
   Introit, Gradual, Offertory and Communion. The other scriptural elements are
   `composition-only`. It works from the printed citations, so the wording notes
   above limit what its dates say.
7. **Dependencies.** Declare in `research/review-dependencies.toml` the rights,
   provenance, terminology and calendar owners adopted here. No liturgical owner
   is imported, so there is no shared-formulary Makefile dependency. *Done* on
   31 December; the places of Vilariño followed in the second run's source
   registration.
8. **Corrections owed in the research files**, found on 31 December and made by
   research on the same day: `research/scope.md` 3.1, the row on Ps 95:11, 13,
   said that Torres Amat "goes on to the judgment"; he goes on to governing. The
   note on Lc 2, 16-17 in `research/renderings.toml` quoted him without the comma
   that the page prints. The statements on Jerome against Helvidius and on PG 123
   were out of date.

## Observations on shared records, not repaired here

- `src/sources/calendars/roman-1962/propers.yaml` follows the printed citations:
  it does not list Lk 1:33 for the dawn Introit, and gives Tit 2:15 whole for the
  night Epistle. The study keeps Lc 1, 33 among its loci.
- The calendar tools name the feast without its three Masses or the commemoration
  of St Anastasia. The formulary and the *Calendarium* govern.
- The FSSPX calendar feed for this date, fetched on 30 December 2026 and not
  registered, says that St Anastasia is omitted at a sung Mass. The Missal's
  rubric, *etiam in Missis in cantu*, says the contrary. The feed is not used.
- Some chant rows of the provenance ledger for this Mass cite the Mame at PDF
  147, 151 or 159, where the same chant recurs on another day. The occurrences
  proper to this Mass are on PDF 133-139.
- `src/sources/calendar-ics/es-US/titles.yaml` has no `roman-1962` entry for
  `nativitate-domini-octave`; its shared entries carry the title. The Latin title
  is in `src/sources/calendars/roman-1962/titles.yaml`.
- The payload `gregory-whole.epub` of the Wikisource edition of Gregory's
  homilies (`wsexport-complete-epub-50cc6f72`) is recorded as tracked, but `.epub`
  is ignored by Git and commit `84c2f7e041` removed the file. Two passages bound
  here descended from it, so `bound_evidence` stopped with "missing tracked source
  payload". On 31 December research bound PL 76 in their place. The sentences
  on the shepherds in section 1 were registered from the same page in the
  second run, on the same day. The Wikisource record belongs to the library.
- `[[mass_parts_1962]]` could cite Vilariño 1923, pp. 154-160, for most of the
  names it records without a Spanish witness; the names are in the passage
  `nativity-headings`.
