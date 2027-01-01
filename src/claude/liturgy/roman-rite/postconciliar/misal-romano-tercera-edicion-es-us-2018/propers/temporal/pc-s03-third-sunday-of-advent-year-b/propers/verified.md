# `PC-S03-B` — Target Composition Audit (Claude edition, es-US)

**Formula:** `PC-S03-B`, III Domingo de Adviento, ciclo B
**Canonical Missal owner:** [Third Sunday of Advent (es-US)](../../shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 2026-12-14 and 2026-12-16, research stage (iteration 0) of the
`proper-study` v22 production, run `0a1b8e5de712ce75`; re-verified on
2026-12-23 by the research stage (iteration 0) of the `proper-study` v23 run
`df1e59e41a15df72`, on the base `bcec332000`; tested again on 2026-12-31 by the
context resolution of the `proper-study` v26 run `fee263a21c9e312f`, on the
base `a64d1f7167`, model Claude Opus 5.6
**Relationship table corrected:** 2026-12-31, research stage (iteration 0) of the
same v26 run, on the base `1895de3f88`
**Provider:** Anthropic Claude

This record verifies the composition of the target: which units make up this
Mass, in what order, with what boundaries, branches and rights dispositions.
The Missal formulary's witnesses, locators, incipits and variation check
belong to the owner and are not restated. The Lectionary witnesses, with their
hashes and page locators, are in [`research/context.md`](../research/context.md);
this record states what the research stage re-checked and found. The research
stage was interrupted on 14 December 2026 by an account usage limit and
resumed on 16 December 2026; nothing it had read was re-read, and every file
of this leaf was re-checked on resumption.

The research stage of the v23 run (23 December 2026) took this record as
evidence, not as accepted work. It fetched the Spanish readings page again and
re-read it whole, re-checked every finding below against it and against the
records named, and brought the General Instruction rows into line with the
United States Spanish states that this run's context resolution read on the
same day (*Branches*, *Outstanding*). Nothing else in the composition changed.

The context resolution of the v26 run (31 December 2026) tested this record
against freshly fetched, hash-matched copies of the *Nova Vulgata* pages, the
2002 Missal and the *Ordo*, and the tracked Clementine. The units, order,
boundaries, branches and rights stand. Finding 1 is corrected, finding 3
completed and finding 9 added; the other findings held. The Spanish readings
page refused that day's one request (HTTP 403), so what is said of it below
rests on the readings of 14, 16 and 23 December, and the Spanish General
Instruction on that of 23 December. "This stage" and "this run" below are those
of the earlier runs.

## What this stage checked, and what it relied on

| Matter | Basis |
| --- | --- |
| Sunday, cycle, occurrence, Lectionary no. 8 and every reading boundary | `research/context.md` (the 2026 and 2027 national calendars, the 1981 *Ordo lectionum Missae*, the *Notitiae* issue), not re-fetched at this stage |
| The Spanish readings page | `https://bible.usccb.org/es/bible/lecturas/121326.cfm`, fetched by this stage on 14 December 2026 (HTTP 200, 55,116 bytes, SHA-256 `f4edbb1e4fad5d7c1b20eb58288ccee85f3ab14c0db748e0e510a25f07160e1a`, the state context resolution read) and read whole. Every description in `research/context.md`, *What the Spanish page shows*, was confirmed; none of its Spanish is reproduced. A later request, by the second research repair pass on 16 December 2026, returned the same text in different bytes (markup regenerated per response), so the registered hash names the 14 December state and is not reproduced by a re-fetch (`research/scope.md` section 6). Fetched again on 23 December 2026 by this run's context resolution (14:14 UTC) and research stage (14:45 UTC): HTTP 200, 55,116 bytes, SHA-256 `a6a50c1ad969e31d404858252b6013c069d12d9d9a785bc456f9faff352285fd` both times; its visible text is identical to that of the `f4edbb1e…` state, and every finding below was checked again in it |
| Missal elements, order, rubrics | The owner. This stage read, in context resolution's hash-matched copy of the 2002 Latin (`0b458944…`), the formulary's page images (physical pp. 92–93), Preface I (p. 311) and the Advent blessing (pp. 370–371), for content only; nothing differs from the owner's table |
| Lectionary Latin | The *Nova Vulgata* (*Praenotanda* 119), fetched from the Holy See's site on 14 December 2026, each page byte-identical to its registered state: Isaiah (204,149 bytes), Luke (140,188), John (107,884), Philippians (16,582), 1 Thessalonians (15,408) |
| Older Latin | The tracked Clementine Vulgate at the same loci (`src/sources/bibles/clementine-vulgate/chapters`) |
| Spanish study text | The Torres Amat verse files, collated verse by verse against nine scan leaves fetched by IIIF on 14 December 2026 (AI158 0193, 0213, 0214; AI159 0074, 0077, 0110, 0111, 0272, 0284); every quoted verse agrees once the italic additions are set aside (`research/scope.md` section 2.7; the table is now tracked as `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.scan-collation-6f0cd771`) |
| The Spanish *Leccionario* and *Misal* | The printed Mexican *Leccionarios* and the printed United States *Misal Romano* are not held; the USCCB page is the only Spanish witness of the readings read |

## Ordered textual units

| Order | Key | Unit and boundary | Status | Rights disposition |
| --- | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Gaudete in Domino semper*; Flp 4, 4-5, printed without *Cf.*, adapted (owner finding 4; finding 5 below) | required | Latin incipit and Spanish description only. The Torres Amat at Flp 4, 4-5 may stand as its identified source, labelled, never as the antiphon |
| 2 | `collect` | *Deus, qui conspicis populum tuum* | required | Latin incipit and Spanish description only |
| 3 | `first-reading` | Is 61, 1-2a. 10-11; vv. 2b-9 omitted; studied extent of v. 2: the year of the Lord's favour (finding 1) | required | Torres Amat, labelled as study text, quoted only through the year of favour in v. 2; no *Leccionario* text |
| 4 | `responsorial-psalm` | Lc 1, 46-48. 49-50. 53-54; R. Is 61, 10b (the *Ordo*'s locator) | required | Torres Amat at Lc 1; the unsung vv. 46a, 51-52 and 55 marked; no Spanish composed for the response and the Mexican response not reproduced |
| 5 | `second-reading` | 1 Ts 5, 16-24 | required | Torres Amat |
| 6 | `acclamation` | Is 61, 1 (cit. in Lc 4, 18) | required | Torres Amat Lc 4, 18 (the wording the *Ordo* prints is Luke's) and Is 61, 1, each labelled |
| 7 | `gospel` | Jn 1, 6-8. 19-28; vv. 9-18 omitted | required | Torres Amat, with the v. 27 caution of finding 4 |
| 8 | `prayer-over-offerings` | *Devotionis nostrae tibi, Domine, quaesumus* | required | Latin incipit and Spanish description only |
| 9 | `preface` | *Praefatio I de Adventu*, *De duobus adventibus Christi* (Preface II not said on 13 December) | required | Latin incipit and Spanish description only |
| 10 | `communion-antiphon` | *Dicite: Pusillanimes, confortamini*; Cf. Is 35, 4; adaptation | required | Latin incipit and Spanish description only; Torres Amat Is 35, 4 as identified source |
| 11 | `prayer-after-communion` | *Tuam, Domine, clementiam imploramus* | required | Latin incipit and Spanish description only |
| 12 | `solemn-blessing` | *In Adventu*: three invocations and the Trinitarian blessing | optional | Latin incipit and Spanish description only |

No Spanish of the *Misal* or the *Leccionario* is reproduced anywhere in this
leaf (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).

## Findings of this stage

1. **Isaiah 61:2a.** The *Nova Vulgata* prints v. 2 in three stichs, with the
   break after *annum placabilem Domino*; the day of vengeance is the second
   stich and the comforting of mourners the third. The proclaimed Spanish stops
   at that first break, and the Spanish witness fixes the extent studied in
   this edition: v. 2 through the year of favour. The earlier runs also
   inferred, from the lettering of psalm verses, that the *Ordo*'s «2a» is the
   first stich alone. That inference is withdrawn (31 December 2026). In Isaiah
   the *Ordo* does not letter by stichs: at no. 2 its *Is 63, 16b* opens, by
   the printed incipit *Tu, Domine, pater noster*, at the fourth stich of v.
   16, where the second half begins. By halves, «2a» would run to the *Nova
   Vulgata*'s semicolon, after *diem ultionis Deo nostro*, and take in the day
   of vengeance. That is likelier, but the *Ordo* prints no text and does not
   settle it, so no document may say that the *Ordo* and the Spanish agree
   here. Luke 4:19 in the *Nova Vulgata* (and the Greek) likewise stops with
   the acceptable year. The Clementine's Luke 4:19 adds *et diem
   retributionis*, which Bede comments; the Torres Amat follows the Clementine
   (`research/scope.md` sections 2.1 and 2.3).
2. **First reading against the *Nova Vulgata*.** The *Ordo*'s Latin of Is 61
   reads *Spiritus Domini Dei*, *ad annuntiandum laeta mansuetis* and
   *liberationem* (v. 1); the Clementine, the Fathers' Latin and the Torres
   Amat *Spiritus Domini*, *ad annuntiandum mansuetis*, *indulgentiam*. Verses
   10–11 agree in both editions. The *Ordo*'s titulus and incipit (*Gaudens
   gaudebo in Domino*; *Spiritus Domini Dei super me*) are the *Nova
   Vulgata*'s words.
3. **The canticle.** The *Nova Vulgata* reads *in Deo salvatore meo* (v. 47)
   and *in progenies et progenies* (v. 50) where the Clementine reads
   *salutari* and *a progenie in progenies*; at v. 54 it has *recordatus
   misericordiae*, where the Clementine adds *suae*. The *Ordo*'s response is Is 61,
   10 (*exsultabit anima mea in Deo meo*), identical in both editions; the
   Spanish response proclaimed has the sense of Luke 1:47, not of Isaiah
   (`research/context.md`; confirmed on the page).
4. **Gospel.** The *Ordo*'s titulus *Medius vestrum stat, quem vos non scitis*
   is word for word the *Nova Vulgata*'s Jn 1:26; the Clementine has *medius
   autem vestrum stetit, quem vos nescitis*, the lemma of Augustine, Gregory
   and Aquinas. The *Nova Vulgata*'s v. 27 has no *qui ante me factus est*, and
   neither has the proclaimed Spanish; the Clementine and the Torres Amat have
   it («el cual ha sido preferido á mí»).
5. **The Entrance antiphon against the *Nova Vulgata*** (adds to owner finding
   4, which compared the Clementine). The *Nova Vulgata*'s Phil 4:5 ends
   *Dominus prope.*, without *est*; the Clementine has *Dominus prope est*;
   the antiphon's *Dominus enim prope est* agrees with neither. It remains an
   adaptation, printed without *Cf.*
6. **Second reading.** The *Nova Vulgata* reads *haec enim voluntas Dei est in
   Christo Iesu erga vos* (v. 18), *et integer spiritus vester et anima et
   corpus* (v. 23) and *qui vocat vos* (v. 24); the Clementine *in omnibus
   vobis*, *ut integer*, *qui vocavit*. The titulus (*Spiritus vester, et
   anima, et corpus in adventu Domini servetur*) is a recast of v. 23 and does
   not decide between the editions.
7. **Communion antiphon.** The *Nova Vulgata*'s Is 35:4 reads *ultio veniet,
   retributio Dei; ipse veniet et salvabit vos*; the Clementine *ultionem
   adducet retributionis; Deus ipse veniet, et salvabit vos*. Jerome reports
   that the Septuagint has the first person plural the antiphon uses
   (*Deus noster … salvabit nos*); that is Jerome's report of a reading, not a
   claim that the antiphon was made from the Septuagint.
8. **Study-text glosses.** The Torres Amat supplies italic words at every
   reading. Those that carry interpretation (Is 61:1 «A este fin»; Is 35:4
   «Ea»; Lc 4:18 «divina»; Jn 1:19 «á favor de Jesus»; 1 Ts 5:19 «de Dios»;
   1 Ts 5:21 «y conforme al Evangelio») must be omitted or marked when quoted;
   its footnotes (Is 35:4 «De Satanás vuestro tirano»; Jn 1:26 on the fire of
   charity) are the translator's notes, never Scripture. The complete
   inventory is in the notes of the `ta-*` keys of `research/renderings.toml`.
9. **The acclamation verse** (added 31 December 2026). The *Ordo* prints
   *Spiritus Domini super me: evangelizare pauperibus misit me* (no. 7, taken
   by no. 8), Luke's form with *propter quod unxit me* left out. Its joining of
   the good news to the sending is the Clementine's punctuation of Lc 4:18
   (*propter quod unxit me, evangelizare pauperibus misit me*). The *Nova
   Vulgata* joins it to the anointing (*propter quod unxit me evangelizare
   pauperibus, misit me praedicare captivis*). An argument from the anointing
   rests on the first reading, which names it in both editions, and not on the
   verse.

## Relationship classes

| Join | Class | Basis |
| --- | --- | --- |
| The three readings to the season | seasonal or ritual | *Praenotanda* 67 and 93 (`research/context.md`) |
| Acclamation to first reading | textual observation | The verse is Is 61, 1 in Luke's form (Lc 4, 18) |
| Canticle and response to first reading | responsorial | Latin *Institutio generalis* 61; the response is the first reading's own v. 10 in the *Ordo*. Albert cites Is 61:10 at Lk 1:47, and Lapide joins the two at both ends (`research/scope.md` section 3.4; Albert added on 31 December 2026) |
| Gospel's cry (Jn 1:23) to the first reading's song (Is 61:10) | documented reception | Cyril of Jerusalem, *Cat.* 3.2: from John's «Make straight the way of the Lord» to Is 61:10 on the lips of the candidates for baptism (`research/scope.md` section 3.3; row added on 31 December 2026, when the statement that no Father read makes such a join was found false) |
| Gospel to first reading, in the rest | source-grounded synthesis | Cyril of Alexandria (on Lc 4 and Jn 1) and Aquinas read Is 61 of Christ; Augustine and Gregory read John as the forerunner of that Christ; no Father was found who joins John's answers to the envoys (vv. 26-27) to Is 61, so that join is the study's (Jerome, at Is 61:1, cites the next day's testimony, Jn 1:32-33); Francis (Angelus, 17 December 2017) says that the one unknown in their midst is the one of whom Is 61 speaks, and Benedict XVI (homily, 11 December 2011) preaches the two side by side without joining them (`research/scope.md` section 3.14) (listed among the editor-synthesis items of `research/interpretations.md`; reclassified from documented reception by the research repair pass of 16 December 2026) |
| Entrance antiphon to second reading | textual observation | *Gaudete in Domino semper* and *Semper gaudete* (Flp 4, 4; 1 Ts 5, 16) |
| Second reading's *in adventu* to the judgment | documented reception | Chrysostom, Hom. in 1 Thess. 11 (Aquinas, Super I Thess. 5 lect. 2, explains *in adventu* of persevering to the end of life, and does not name the judgment there) |
| Communion antiphon to the first coming of Christ, his coming in the flesh to save | documented reception | Of the antiphon's source verse in Isaiah, not of the antiphon, by these authors: Irenaeus (III.20.3, on v. 4; IV.33.11, on the healings of vv. 5-6); Cyril of Jerusalem (*Cat.* 12.12); Jerome on Is 35:3-10 (the whole passage, v. 4 included, «in primo Salvatoris ... adventu», the referral to the second coming set aside as the judaizing reading); Augustine, Serm. 293.5 («Venturus enim erat Christus in carne»; Migne's reference Is 35:4, wording after the Greek of Is 63:9); Hilary on Ps 65, Cyril of Alexandria on Mal 3 and Is 35, Eusebius in the *Eclogae* (4.16) and Lapide. Not Aquinas, who reads v. 4 of deliverance after the Assyrians and allows Christ's coming in the flesh for the healings of vv. 5-6; nor Eusebius on Isaiah (35.1), who names no coming at v. 4 (`research/scope.md` section 3.10; row corrected on 31 December 2026, and Irenaeus and Cyril of Jerusalem added the same day) |
| Communion antiphon to the judge who comes again | documented reception | Of the antiphon as sung on the older order's Third Sunday, not of the verse in Isaiah: Durandus, *Rationale* VI.5, and Rupert of Deutz, *De div. off.* III.4 (`research/scope.md` section 3.15; reclassified on 31 December 2026 from source-grounded synthesis, when no commentator of the antiphon was known) |
| Entrance antiphon to the second coming | documented reception | Durandus, Honorius and Rupert of Deutz (*De div. off.* III.4, of the judge who is to come) on the older Introit, which has the same opening (`research/scope.md` section 3.15); Chrysostom, Theodoret and Marius Victorinus on Phil 4:5 |
| Every other join between the Missal's shared texts and the Year B readings | source-grounded synthesis or editorial or AI proposal | `research/interpretations.md` labels each |

## Branches

The branch IDs of `research/context.md` stand unchanged and unselected:
`entrance-or-communion-chant-substitution`,
`psalm-or-acclamation-chant-substitution`, `offertory-chant`,
`sprinkling-rite`, `eucharistic-prayer-with-appointed-preface`,
`concluding-blessing-form` (permitted or ritual substitution);
`preface-ii-of-advent`, `eucharistic-prayer-iv-with-preface`,
`ritual-or-various-needs-mass`, `local-proper-calendar`, `advent-wreath` (not
applicable). The United States adaptations of the General Instruction were
read in Spanish on 23 December 2026 by this run's context resolution, in four
registered archival states of the United States text (chapters II, VI, VII and
VIII, hash-matched; the official chapter pages still answer HTTP 403):
`research/context.md`, *General Instruction states*, records them. They bear on
two branches only: `entrance-or-communion-chant-substitution` (nos. 48 and 87,
four options for the dioceses of the United States) and
`psalm-or-acclamation-chant-substitution` (no. 61, further substitutes for the
Lectionary's psalm, and no songs or hymns in its place). The other numbers read
say what the Latin says. The documents describe a United States option only
from those states, by number, without quoting the protected Spanish.

## Chronology

`research/chronology-inputs.toml` gives the twelve keys in order with the
es-US owner as `shared_owner`. The rows of `research/chronology.toml` and the
generated chronology table are checked in `research/scope.md` section 9.

## Outstanding

The printed Mexican *Leccionario* and the printed United States *Misal
Romano* remain unheld (owner finding 6), and no Spanish of either is
reproduced. The Spanish General Instruction's United States options are no
longer open: they were read on 23 December 2026 (above).
