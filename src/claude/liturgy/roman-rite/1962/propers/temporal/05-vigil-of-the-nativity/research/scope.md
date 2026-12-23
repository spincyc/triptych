# Research scope: the Vigil of the Nativity (1962)

Written on 23 December 2026 in the research stage (iteration 0) of proper-study run
`4467138fb64e25c0`, a Claude Code harness subagent (model claude-opus-5-6), for the occurrence of
Thursday 24 December 2026, an adult parish assembly, en-US. It revises the record that Claude's own
unfinished run `e37e95465b120408` left on 16 December 2026 (model claude-opus-5-5). What stands from
that record was kept; what this stage added or corrected is marked *this run* where the date
matters, and section 13 lists it. Every locus named below was read in the bytes or on the page image
stated; a locus that was only located, or only reported by another witness, is said to be so.
research/source-bindings.toml seals what was read by source ID and fingerprint;
research/interpretations.md draws on what is recorded here and nowhere else.

## 1. Publication mode and identity

- Ordinary appointed-text mode, not reference-only: the formulary is printed whole in the leaf's
  own edition (1962), and a public-domain antecedent prints every element in the same words
  (section 2).
- Identity: *In vigilia Nativitatis Domini*, I classis, *Statio ad S. Mariam maiorem*, Missale
  Romanum 1962, printed pp. 15-16, marginal nos. 98-107 (artifact PDF pp. 96-97). Research/context.md
  was read whole and its facts were checked against the page images; it is correct in every point
  this stage tested (elements, citations, rubrics, the Alleluia's Sunday-only status, the Preface).
  One addition: its table gives the Latin without accents, and propers/verified.md gives the
  page's accented forms.
- Occurrence: Thursday 24 December 2026, violet. No Gloria (RGMR 432 b; the 1862 Pustet prints
  *Non dicitur Gloria in excelsis*), no Credo (printed rubric after no. 103), Common Preface (printed
  direction after no. 105). The Mass of the day has one Collect, one Secret and one Postcommunion,
  and no commemoration is admitted (RG 30). That is not a claim that no Mass anywhere on the day
  could add a prayer: RGMR 434 a, 444-451 still admit certain local or personal orations under one
  conclusion with the Collect (research/context.md, *Local additions*), none of which is supplied
  here. The Alleluia (no. 102) is not said
  (printed rubric: *nisi hæc vigilia venerit in dominica*).

## 2. Text control, rights and English

| Witness | Role | Locus read | State |
| --- | --- | --- | --- |
| 1962 typical edition, CMAA facsimile | textual control | PDF 96-97 = pp. 15-16, nos. 98-107, at 200 dpi and 400-dpi column crops | verified 2026-12-16; collated again word by word on 2026-12-23 at 260 dpi, no difference from propers/verified.md |
| 1862 Pustet, registered PDF `…ia-facsimile-pdf-363d6fc3` | rights control (public-domain antecedent) | PDF 100 = printed p. 14 (heading to Epistle), 150 dpi; PDF 101 is a stub; PDF 102 opens *In Nativitate Domini* | verified 2026-12-16 |
| 1862 Pustet, BookReader leaves `…ia-bookreader-leaf-99-fd116c21`, `…leaf-100-bb8919e9` | rights control | n100 = printed p. 15 (Gradual to Postcommunion), full resolution; n99 = printed p. 14 | verified 2026-12-16; registered by the source-registration stage (section 13) |
| 1862 Pustet, BookReader leaf `…ia-bookreader-leaf-101-f9fafe28` | context | the page after p. 15, opening *In Nativitate Domini* | inspected; confirms the Vigil ends on p. 15 |
| 1862 Pustet text layer `…missale-romanum-1862-text-f34bc7cf` | finding aid | lines 14748-14887 | inspected |
| 1922 Mame, `…ia-scan-pdf-9873693a` | rights control | PDF 131-132 = pp. 17-18, 250 dpi | verified 2026-12-16 |
| Lasance 1945, `…internet-archive-facsimile-pdf-6cf3c3d0` | translation control | PDF 134-136 = pp. 133-135, 300 dpi halves | verified 2026-12-16 |
| Bernard, Sermo III §1: PL 183 checked text and Mount Melleray English (Dublin 1921, `…ia-pdf-a943f64a`) | Latin text and translation control for the sermon | PL 183 cols. 94-95 (PDF 53-54, 300 dpi); English printed pp. 328-329 (PDF 350-351, 200 dpi) | verified 2026-12-16 by the source-registration stage; passage records `…bernard-in-vigilia-nativitatis-3.1` |
| Clementine Vulgate and Douay-Rheims verse texts | textual and translation control | Exod 16:4-15; Ps 23:1, 7-10; Ps 79:1-3; Rom 1:1-6; Mt 1:18-21; Isa 35:4; 40:3-5, 9-10; 52:10; Ps 97:3; Lk 3:4-6 | inspected |

The Latin's publication basis and the English are set out in propers/verified.md. Rights: the
1862 and 1922 Missals and Lasance 1945 are recorded public domain in the inventories named in
research/review-dependencies.toml; the Fathers are quoted from public-domain Migne printings or
the registered Sophia Scriptura transcriptions of them; Schuster (1924) and Guéranger (1870) are
quoted only in short phrases from the registered English.

## 3. Search method

- `tools/commentary-work-index discover --passage <p> --numbering vulgate --max-results 0
  --plain`, uncapped, for each appointed passage: Exodus 16:6-7, Psalm 23:1, Psalm 23:7, Psalm
  79:2-3, Isaiah 40:5, Matthew 1:18-21, Romans 1:1-6. Outputs kept as retrieval receipts in the
  worker's scratch (result notes). Each run reported "0 excluded; 3 pending author review".
- *This run* read the library's fragment index (`src/sources/commentary/fragment-loci/`) at every
  appointed verse and opened each held Father, saint or Doctor keyed there who had not been read
  before. New in section 4 from that pass: Augustine on Ps 23 at passage level and *Sermo* 46.23;
  Ambrose, *De mysteriis* 36 and 53; Athanasius, *Ad Marcellinum* 8; the *Expositiones in Psalmos*
  under Athanasius's name on Ps 23 and 79; Bellarmine on Ps 23 and 79; Irenaeus, *Adversus haereses* III.21-22;
  Ambrosiaster on Rom 1 and questions 95 and 111; Aquinas, *ST* III.24.1; Hilary, *Tractatus mysteriorum* I.38-39; Eusebius on
  Ps 79 and Isa 40; Bernard, *Super Missus est* III.11.
- *This run* also searched outside the index for three questions the earlier record left open:
  Augustine on Rom 1:4 (found at its own locus), Augustine on Joseph (*Sermo* 51), and a Father who
  reads Psalm 23 of the coming into the world (Gregory of Nyssa's sermon on the Ascension, PG 46).
- `tools/commentary-work-index formulary` for this Mass: "40 loci compared on their elements; 0
  listed, 0 structural". No registered liturgical commentary locus is joined to this formulary
  (section 11). The liturgical commentators below were therefore found by reading their works
  at the Vigil's place: Rupert, *De divinis officiis* III.12-13; Honorius, *Gemma animae* III.103;
  Sicard, *Mitrale* V.5; Durandus, *Rationale* VI.12; Guéranger, *Liturgical Year* I; Schuster,
  *Sacramentary* I.
- Direct exegesis was read before liturgical reuse, Greek and Latin where held: Chrysostom
  (Greek) and Jerome, Ambrose, Hilary (Latin) on Matthew; Chrysostom (Greek) and Theodoret
  (Greek) on Romans; Cyril (Greek) and Jerome (Latin) on Isaiah; Augustine (Latin) and Theodoret
  (Greek) on the Psalms; Augustine, Gregory of Nyssa, Rabanus and Cornelius on Exodus 16.
- Literal searches (ripgrep over registered tracked text) for *Hodie scietis*, *Crastina die*,
  *praedestinatus est Filius Dei*, *vigilia natiuitatis* in the Augustine, Aquinas, Ambrose,
  Leo and Durandus holdings, and for *Hodie scietis* in PL 183 (section 10 for results).
- Page images were read for every Latin sentence quoted from a Migne OCR where it carries a
  reading: Bernard's Vigil Sermon III on the registered PL 183 PDF (PDF pp. 53-56 = cols. 93-100,
  300 dpi, whole file SHA-256 `7a1e1e7ab631…5fd1` matched; the research stage had misprinted the tail as `…fd55`). Rupert, Honorius, Sicard and Durandus
  are quoted from their registered OCR text artifacts and are marked so; their words support and
  never carry a reading.

## 4. Passage-by-passage reception matrix

Roles: **D** direct exegesis of the appointed words; **J** an author who himself joins two of
this Mass's texts; **L** a commentator on this Mass (section 6); **C** context only. Latin and
Greek are quoted from the witness; English is this stage's paraphrase unless marked as a
registered translation.

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| Introit antiphon and Gradual respond: Exod 16:6-7, as adapted | Bernard, *In vigilia Nativitatis* Sermo III §1 (PL 183:94-95, page image) | D, L | Preaches on the chant itself, headed *In illud: Hodie scietis quia veniet Dominus, et mane videbitis gloriam ejus. Exod. cap. xvi, ℣℣. 6, 7.* *Verba hæc quidem suo loco et tempore in Scriptura posita sunt: sed non incongrue illa Vigiliæ Dominicæ Nativitatis Ecclesia mater aptavit … Cum ergo ipsa in Scripturis divinis verba vel alterat vel alternat; fortior est illa compositio, quam positio prima verborum: et fortassis tanto fortior, quantum distat inter figuram et veritatem, inter lucem et umbram, inter dominam et ancillam.* |
| | Bernard, Sermo III §2-7 (PL 183:95-98, page image) | D, L | Two days: the first *a primi hominis lapsu … usque ad finem mundi*; the second *cum inclaruerit illud serenissimum mane*. §3: the knowledge asked is *scire quia veniet Dominus, etsi quando veniet, scire non possumus*; *Non omnium ista est scientia … Paucorum est*; *fides sine operibus mortua est*. §4: it works in three degrees, *pœnitudinem*, *correctionem*, *sollicitudinem*. §5: *etsi timet a Judice, sperat a Salvatore*. §6: three watches of the night; *in hac die adventus Unigeniti nobis veram scientiam accendit … quæ nos doceat quia veniet Dominus*. §7: *Et mane, inquit, videbitis gloriam eius. O mane!* Meanwhile we contemplate the three *mixturas*: *Deus et homo, mater et virgo, fides et cor humanum*. |
| | Augustine, *Locutiones in Heptateuchum* II.82 (CSEL 28.1, p. 556) | D | On Exod 16:7 only as a point of idiom: *exaudiet murmurationem* is said of murmurers, not petitioners. No Christological reading. |
| | Gregory of Nyssa, *De vita Moysis* II.367 (PG 44) | D | The manna is the bread from heaven, *ἄρτος ἄσπορός τε καὶ ἀνήροτος*, a body that neither ploughing nor sowing produced: *τὸ κατὰ τὴν Παρθένον μυστήριον*. On Exod 16:4-18, not on vv. 6-7's wording. |
| | Rabanus Maurus, *Comm. in Ex.* II.6 (PL 108, bounded transcription) | D | On Exod 16:12: flesh at evening and bread at morning may signify him *qui traditus est propter delicta nostra, et resurrexit propter justificationem nostram* (Rom 4:25). |
| | Hilary, *Tractatus mysteriorum* I.38-39 (CSEL 65) | D | On Exod 16:4, 8, 12: the evening flesh is the people's clinging to Egypt's desires *usque ad consummationem saeculi, quae significatur in uespere*; the morning manna tries *utrum uerum de caelo panem digni erunt sumere*. On the same narrative, not on the chant's words. |
| | Ambrosiaster, *QVNT* 95 (CSEL 50; read in the registered English) | C | Reckons that the quails came on a Sabbath evening and the manna first fell the next morning, *the Lord's day*. A calendar argument about Pentecost; no Nativity reading. |
| | Cornelius a Lapide, *In Ex.* 16:6 | C | Literal: quail at evening, manna in the morning, by which they will know *gloriosam potentiam et providentiam*. |
| | Rupert, *De div. off.* III.13 (PL 170, OCR) | L | The Introit is *de Exodo parva mutatione sumptum*; the manna was *figuram … Verbi Dei, quod per Virginem carnem assumens*; *hodie, id est in præsenti vita scimus et credimus … mane, id est in resurrectionis gloria, videbimus … gloriosam divinitatis ejus formam*. He speaks of the *officii compositor*. |
| | Sicard, *Mitrale* V.5 (PL 213, OCR lines 15846, 15972-15973, 15997) | L | The Invitatory *de Exodo parva mutatione* taken; at Mass *hodie in spe per sacramenta gratiæ, mane in re per revelationem gloriæ*, which *patent in introitu et graduali*. |
| | Honorius, *Gemma animae* III.103 (PL 172, OCR lines 57541-57559) | L | *Hodie, id est in hac vita, scietis quia veniet Dominus, et mane, id est in futura vita, videbitis gloriam ejus*; joined to the Collect's *Redemptorem … judicem*. |
| | Durandus, *Rationale* VI.12 (Lyon 1612, OCR lines 2264-2300) | L | The Invitatory *transumptum de Exod.*; *hodie, s. in vita præsenti … mane … resurrectionis gloriam*; and, of the same words, *hæc ultima pars de Exo. sumpta est, sed prima non est sumpta de aliquo libro*. |
| | Schuster, *Sacramentary* I, pp. 356-360 | L | The manna typifies the Incarnate Word; its coming down from heaven the virginal conception by the Holy Ghost. |
| | Guéranger, *Liturgical Year* I (1870), pp. 532-544 | L | The Introit is the day's Invitatory, Moses' words about the manna "on the morrow"; "our Manna" is born in Bethlehem, "the House of Bread". |
| Introit verse: Ps 23:1 (title omitted) | Augustine, *En. in Ps.* 23 (Migne Latin, Wikisource part 3) | D | The psalm is *de clarificatione et resurrectione Domini*, the title *prima sabbati*; v. 1-2: the whole earth is the Lord's, the Church through the world. |
| | Gregory of Nyssa, *In ascensionem Christi* (PG 46:692, page image) | D | On Ps 23:1 of the Incarnation itself: *Τί οὖν ξενίζῃ, ὦ ἄνθρωπε, εἰ ὁ Θεὸς ἡμῶν ἐπὶ γῆς ὤφθη, καὶ τοῖς ἀνθρώποις συνανεστράφη; κτίσμα γὰρ ἐκείνου ἡ γῆ, διότι καὶ ποίημα.* So it is nothing new or unfitting *τὸ εἰς τὰ ἴδια ἐλθεῖν τὸν Δεσπότην*; *οὐ γὰρ ἐν ἀλλοτρίῳ γίνεται κόσμῳ*. Why then did he come? To draw you out of the pits of sin and lead you to the mountain. |
| | *Expositiones in Psalmos* 23 (PG 27, under Athanasius's name; authorship disputed) | C | By v. 1 the psalm proclaims the kingdom over the nations that the Word established when he came among us; v. 7 is the ascension. |
| | Bellarmine, *In Ps.* 23, title and expl. 1 (Vivès 1874) | D | Literal: God is Creator and Lord of the whole world and all in it. *Prima Sabbati* is absent from the Hebrew; he rejects the resurrection as its reason, because the psalm *ascensionem Domini manifeste prædicet*. |
| | Theodoret, *In Ps.* 23 (PG 80) | C | The title in some copies points to the resurrection; God rules the whole world, not Palestine alone. |
| | Rupert III.13; Durandus VI.12 | L | Rupert: the title *prima sabbati* is the resurrection. Durandus: the psalm shows *quantus sit* he who is born. |
| Collect | (no Father expounds the prayer) | | |
| | Bernard, Sermo III §5 | C | *Hinc etsi timet a Judice, sperat a Salvatore; cum jam in animo ejus timor et lætitia obsequitent et obvient sibi* (wording corrected this run from the page image): the same pairing as the Collect's *Redemptorem læti … iudicem securi*, said of the soul, not of the prayer. |
| | Honorius III.103 | L | Cites the Collect's *quem redemptorem læti suscepimus, venientem quoque judicem securi videamus* as the *hodie … mane* of the Introit. |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: the last allusion of the season to the coming of Jesus as Judge. Schuster: two manifestations. |
| Epistle: Rom 1:1-6 | Chrysostom, *Hom. in Rom.* 1 (PG 60, Greek) | D | *Κατὰ σάρκα* hints *ὅτι καὶ κατὰ πνεῦμα γέννησίς ἐστι*; Paul begins from the birth by David as Matthew, Mark and Luke do, *κάτωθεν ἄνω χειραγωγεῖν*. *Ὁρισθέντος* is shown in five ways: the prophets, the manner of the birth (*τὸν γὰρ τῆς φύσεως ἔλυσε νόμον*), the miracles (*ἐν δυνάμει*), the Spirit given to believers, the resurrection. |
| | Theodoret, *In Rom.* 1:3-4 (PG 82, Greek) | C | *Κατὰ σάρκα* is added so that he should not be thought David's son by nature and God's by grace; before the passion not even the apostles knew him God; after the resurrection all believers did. |
| | Augustine, *De praedestinatione sanctorum* 15.30-31 (PL 44:981-983, page image) | D, J | Quotes Rom 1:1-4 whole. *Prædestinatus est ergo Jesus, ut qui futurus erat secundum carnem filius David, esset tamen in virtute Filius Dei secundum Spiritum sanctificationis; quia natus est de Spiritu sancto et virgine Maria.* No merit of the human nature went before; so in our Head appears *ipse fons gratiæ*: *Ea gratia fit ab initio fidei suæ homo quicumque christianus, qua gratia homo ille ab initio suo factus est Christus: de ipso Spiritu et hic renatus, de quo est ille natus.* He joins Paul's words to the conception by the Holy Spirit, which the Gospel narrates. |
| | Ambrosiaster, *In Rom.* 1:2-4 (PL 17, OCR-quality) | D | The one incarnate lay hidden; he was predestined *in virtute manifestari Filius Dei, cum resurgit a mortuis*. |
| | Irenaeus, *Adversus haereses* III.22.1 (ANF English, registered) | D | Quotes Rom 1:3-4 with Gal 4:4 against those who say that Christ took nothing from the Virgin: if he did not receive the substance of flesh from a human being, he was not made man. |
| | Aquinas, *ST* III q. 24 a. 1 ad 2-3 | D | Names the reading that refers predestination to the manifestation, and says that it does not use *predestination* in its proper sense; prefers that Christ is predestined Son of God as man. |
| | Challoner, note on Rom 1:4 | C | Christ as man was predestined to be Son of God, and declared to be so by power, sanctification and resurrection: he keeps both. |
| | Cornelius a Lapide, *In Rom.* 1:4 (registered English) | C | Sets out the two parties (declared: Chrysostom, Theodoret and others; predestined: Augustine and others) and sides with Augustine. Used as a map; each Father is cited from his own text. |
| | Chrysostom, *Hom. in Matt.* 4 (Field, Greek) | J | In expounding Mt 1:18-20 he quotes Rom 9:5 and Gal 4:4: the flesh is *ἐξ ἡμῶν καὶ τοῦ φυράματος τοῦ ἡμετέρου*, from the virgin's womb; *πῶς ἐκ σπέρματος Δαυΐδ;* |
| | Honorius III.103; Sicard V.5; Durandus VI.12 | L | Honorius: in his use *Duæ Lectiones leguntur*, one *a propheta*, one *ab Apostolo*. Sicard and Durandus: the Epistle and Gospel show *de quo* he was born, of David's seed, of Mary betrothed to Joseph; Durandus: some churches prefix the prophecy *Propter Sion*. |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: grace and apostleship. Schuster: the beginning of the Pauline reading; the two natures. |
| Gradual verse: Ps 79:2-3 (*appare*; stops before v. 3b) | Augustine, *En. in Ps.* 79.1-3 (Migne Latin) | D | A psalm of the coming of Christ and of his vineyard: *Invocatur ut veniat, exspectatur ut veniat, desideratur ut veniat*. *Joseph* = *Augmentum*, sold and exalted, the corner-stone joining two walls; Cherubim = *plenitudo scientiæ*, which one becomes by charity; his text reads *Qui sedes super Cherubim, appare … Ideo enim erravimus, quia non apparebas*. *Excita potentiam tuam* (the words the chant omits) he reads of the weakness of the crucified. |
| | Rupert III.13; Sicard V.5; Durandus VI.12 | L | The verse prays for the Jews (Rupert: Israel the Jews, *Joseph … accrescens* the Gentiles added to them; Sicard and Durandus: the Jews dispersed at the Incarnation). |
| | Augustine, *Sermo* 46.23 (PL 38) | D | *Joseph* is Israel spread among the Gentiles, for Joseph sold into Egypt prefigures Christ. |
| | *Expositiones in Psalmos* 79 (PG 27, under Athanasius's name; authorship disputed) | C | Literally a plea for those enslaved by the Assyrian; in the higher sense *ἀξιῶν ἐπιφάνειαν γενέσθαι τοῦ Σωτῆρος ἡμῶν*. *Before Ephraim, Benjamin and Manasses*: the tribes that marched behind the ark, before whom God went. |
| | Eusebius, *In Ps.* 79 (registered English) | C | The psalm *sets out a supplication for the manifestation of Christ*; the Shepherd of Israel is the Word. |
| | Bellarmine, *In Ps.* 79, expl. 2 (Vivès 1874) | D | Literal: *ostende faciem tuam*, that is, *placare populo tuo*; the three tribes stand for all Israel through Joseph, and marched together (Num 2 and 10). |
| | Schuster, pp. 356-360 | L | Ps 79 of the parousia; Ephraim, Benjamin, Manasses. |
| Alleluia (not said in 2026): composed | Sicard V.5; Honorius III.103; Durandus VI.12 | L | Not sung on vigils except on Sunday, for the resurrection; Sicard and Durandus: *quidam habent Alleluia, Ave Maria*. |
| | Bernard, Sermo II §8 (PL 183:94, page image) | C | May the Lord *ad clarum illud cras nos perducat, et in hoc quoque proximo cras visitare nos, et nobiscum esse dignetur*, that we may *suscipiamus coronam parvuli Regis nostri*. He holds together the bright tomorrow of heaven and *this next tomorrow* of the feast. Said of the *cras* of the Office antiphon, not of the Alleluia or of *mane*. |
| Gospel: Mt 1:18-21 | Jerome, *In Matt.* I on 1:18-21 (PL 26) | D | Why betrothed: the genealogy through Joseph, lest she be stoned, for solace in Egypt, and (from Ignatius) to hide the birth from the devil. On v. 19: the law makes the accomplice guilty, so how is Joseph just? *Sed hoc testimonium Mariae est, quod Joseph sciens illius castitatem, et admirans quod evenerat, celat silentio, cujus mysterium nesciebat*. *Jesus Hebraico sermone Salvator dicitur*. |
| | Chrysostom, *Hom. in Matt.* 4 (Field, Greek) | D | *Δίκαιον ἐνταῦθα τὸν ἐνάρετον ἐν ἅπασι λέγει*; *χρηστὸς καὶ ἐπιεικής*; the law commanded punishment, and he remitted not only the greater, the punishment, but the lesser, the shame: *ὑπὲρ νόμον ἤδη πολιτεύεται*. Christ about to rise from the womb lights the world before his rays appear. *Μὴ φοβηθῇς* shows that Joseph feared to offend God by keeping one he thought an adulteress. The name came from heaven; *αὐτὸς γὰρ σώσει … ἀπὸ τῶν ἁμαρτιῶν*: not from visible wars, and only God forgives sins, so the child is *θεοῦ παῖς*; *λαὸς αὐτοῦ* includes the Gentiles. |
| | Ambrose, *Exp. in Luc.* II.1-7 (CSEL 32.4) | D | Reasons for the betrothal (her reputation, a witness, to deceive the prince of this world). II.5: *pulchre autem docuit sanctus Matthaeus quid facere debeat iustus, qui probrum coniugis deprehenderit*. II.6: *certe quando iustum docuit Ioseph, satis declarauit quod sancti spiritus templum, matrem domini, uterum mysterii uiolare non potuit*. II.7, the allegorical sense used by reading 2: *bene desponsata, sed uirgo, quia est ecclesiae typus, quae est inmaculata, sed nupta*. (Quoted in the registered passage's own spelling.) |
| | Hilary, *In Matt.* 1 (PL 9) | D | Joseph, wishing to put her away, *quia iustus ipse nollet in eam lege decerni*; *ipse concepti ex Spiritu sancto Christi testis assumitur*. |
| | Irenaeus, *Adversus haereses* III.21.4 (ANF English, registered) | D | Quotes Mt 1:18 with the angel's words to Mary and to Joseph: the Spirit who spoke by the prophets announces the birth from a virgin; the child is God, and truly a human infant. |
| | Bernard, *Super Missus est* II.13-16 (PL 183) | D | II.13: just because he would neither consent to a proven guilt nor condemn proven innocence. II.14, *non meam, sed Patrum sententiam*: Joseph wished to withdraw as Peter said *Exi a me* and the centurion *non sum dignus*, from reverence; *occulte* so as neither to lie nor defame. II.15: if, as others hold, he doubted *ut homo*, his doubt was needed for the oracle to certify. II.16: *Joseph … augmentum*; *filius David … non tantum carne, sed fide*. |
| | Augustine, *Sermo* 51.6.9-7.10 (PL 38:338, page image) | D | *Quia enim de se gravidam non esse sciebat, jam velut consequenter adulteram existimabat … Turbatur quidem maritus, sed non sævit justus.* He would neither keep nor punish one he thought an adulteress: *ergo non carnaliter diligit … ergo misericorditer parcit … Merito plane testis electus est virginitatis uxoris. Qui ergo humana infirmitate turbabatur, divina auctoritate firmatus est.* §10: *Jesum hebræa lingua, latine interpretari Salvatorem*. |
| | Bernard, *Super Missus est* III.11 (PL 183:76-77) | D | On Mt 1:21: two earlier men named Jesus led the people, one out of Babylon and one into the promised land, but did they save them from their sins? *Is autem noster Jesus et a peccatis salvat populum suum, et introduxit in terram viventium.* Whether one is of *his people* is known by doing what Jesus says: *Fac quæ dicit Jesus; et computabit te in populo suo*. |
| | Ambrose, *De mysteriis* 53 (PL 16) | D | *Liquet igitur quod præter naturæ ordinem Virgo generavit. Et hoc quod conficimus corpus, ex Virgine est*: the body born of the Virgin is the body of the sacrament. His own join of the virgin birth and the altar, in a baptismal catechesis, not on this Mass. |
| | Bernard, Sermo III §10 (PL 183:99, page image) | C | *cognovit et Joseph non minus testis, quam custos tantæ virginitatis*. |
| | Aquinas, *Catena aurea* in Mt 1:19, 21 (Oxford English) | C | Gathers Chrysostom, Pseudo-Augustine, Ambrose, Jerome, Augustine, Rabanus, Origen and the Gloss on v. 19 under three positions (merciful dismissal of a suspected wife; testimony to her known chastity; reverent withdrawal). Used as a map only; the positions are carried from the authors read directly. |
| | Rupert III.13; Sicard V.5; Durandus VI.12 | L | The Gospel shows of whom he was born; *hodie Mariæ desponsatio legitur, ut sciatur quod alii fuerit desponsata, scilicet Joseph; et ab alio fecundata, scilicet a Spiritu Sancto* (Sicard; Durandus nearly the same). |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: the Gospel is read today because the angel names Jesus, who saves from sins. Schuster: "Commentators … teach us that Joseph was fully convinced of the stainless purity of Mary … so humble that he deemed himself unworthy." |
| Offertory: Ps 23:7 (*Tollite*) | Augustine, *En. in Ps.* 23 §7 (Migne Latin) | D | *Tollite portas principes vestri: quicumque principatum in hominibus quæritis, auferte … aditus … cupiditatis et timoris … introibit rex, in quo sine superbia gloriemur; qui superatis portis mortalitatis …*; at v. 9 the heavenly princes, the ascension. |
| | Gregory of Nyssa, *In ascensionem Christi* (PG 46:693, page image) | D | Two entrances. The powers escort the Master *ἐπὶ τὴν κάθοδον* and bid the angels about the earth, *τῶν τὴν ἀνθρωπίνην ζωὴν πεπιστευμένων*, to raise the entrances: *Ἄρατε πύλας*. The gatekeepers ask who he is because he fits himself to those who receive him, *ἐν ἀνθρώποις ἄνθρωπος*; he is named *mighty in battle*, *τὸν μέλλοντα* to fight the one who holds the power of death. **Again** (*Πάλιν*), when the mystery of the death is accomplished and the cross stands as trophy, the gates above are opened to him, now *Lord of the powers* (v. 10). See section 8.5 for the sense of *κάθοδος*. |
| | Ambrose, *De mysteriis* 36 (PL 16); Athanasius, *Ad Marcellinum* 8 (PG 27, Greek) | D | The ascension: the powers doubt, seeing flesh go up into heaven (Ambrose); the psalm foretells his bodily ascent into heaven (Athanasius). |
| | Bellarmine, *In Ps.* 23, expl. 7 (Vivès 1874) | D | The gates of heaven opened to Christ, who alone is worthy to go up. |
| | Ambrosiaster, *QVNT* 111 (CSEL 50) | C | The gates are the devil's, idolatry and unbelief, to be taken away so that Christ may enter by faith. |
| | Theodoret, *In Ps.* 23:7-10 (PG 80, Greek) | C | The angels' question and answer at the gates proclaim the ascension, when human nature first entered heaven; *Κύριος κραταιὸς … ἐν πολέμῳ*: he destroyed the devil's tyranny. |
| | Rupert III.13 | L | The gates are vices removed and virtues raised for the King's entry. |
| | Durandus VI.12 | L | The Offertory, with the Introit's psalm, shows *quantus sit*. |
| | Schuster, pp. 356-360 | L | The gates of eternity, closed since the first sin, open for the Saviour's triumphal entry; with Heb 9 he enters the sanctuary and brings believers after him. |
| Secret | (no Father expounds the prayer) | | |
| | Schuster, pp. 356-360 | L | We anticipate by prayer his birth on earth, to receive our reward in heaven; he is born "not certainly for himself … but for thee, that thou mayest be born again to heaven". Guéranger prints the Secret without comment. |
| Communion: Isa 40:5 (Septuagint form, *salutare Dei nostri*) | Jerome, *In Is.* XI on 40:3-5 (PL 24) | D | Sets the Hebrew *et videbit omnis caro pariter quod os Domini locutum est* beside the Seventy's *et videbit omnis caro salutare Dei*; the glory and *salutare Dei* are seen in the wilderness of the Gentiles and at the Jordan; teachers still pray *ut … gloriam Domini et salutare Dei videre mereamur*. |
| | Eusebius, *In Is.* 40.2 (registered English) | C | Fulfilled to the letter when John preached and the glory was seen at the baptism; the desert is the nations; *flesh* is all people, having no share in the Spirit. |
| | Cyril of Alexandria, *In Is.* III.4.19-20 (PG 70, Greek) | D | *Ὄψεται πᾶσα σὰρξ τὸ σωτήριον τοῦ Θεοῦ, ὅτι Κύριος ἐλάλησε*; the glory is the only-begotten Word shown when made man; *τὸ σωτήριον τοῦ θεοῦ, δῆλον δὲ ὅτι τοῦ Πατρός. Σωτῆρα γὰρ ἡμῖν καὶ Λυτρωτὴν πέπομφεν ἐξ οὐρανοῦ τὸν Υἱόν*; grace to all flesh. |
| | Cornelius a Lapide, *In Is.* 40:5 | C | *Unde S. Lucas, cap. III, 6, clare explicat dicens: "Videbit omnis caro salutare Dei," id est salvatorem Christum*. |
| | Honorius III.103 | L | *Communio autem secundum Christi adventum promit: Revelabitur gloria Domini*. |
| | Durandus VI.12 | L | Names it *in postcommunione: Revelabitur, quæ est Esa. 40*, with the Introit's *hodie … mane*. |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: during the Communion the Church rejoices to receive in the Eucharist him whose flesh purifies and nourishes ours, and waits a little longer. Schuster: Isaias announces for the last time in Advent the Messiah's approach; not Judea only but all mankind shall see the Saviour clothed in flesh. |
| Postcommunion | (no Father expounds the prayer) | | |
| | Bernard, Sermo III §5 (PL 183:96, page image) | C | *Hic jam respirare incipit a tribulatione malorum et dolore*: the penitent soul, having learned that the Lord comes, begins to breathe. The prayer's verb, in the sermon on the Introit; he does not cite the prayer. |
| | Schuster, pp. 356-360 | L | *Respirare*: mankind under sin implores "a short breathing-space"; the Eucharistic mystery already joins it to the Incarnate Word. |

## 5. Witness register (standing)

From `src/sources/inventories/author-standing-v1.toml`:

- Fathers: Irenaeus, Augustine, Jerome, Ambrose, Hilary, Athanasius, John Chrysostom, Cyril of Alexandria,
  Gregory of Nyssa. Doctors: Bernard of Clairvaux, Thomas Aquinas, Robert Bellarmine. Saint: Rabanus
  Maurus. Blessed:
  Ildefonso Schuster. Servant of God: Prosper Guéranger.
- Ecclesiastical writers: Ambrosiaster, Eusebius of Caesarea, Rupert of Deutz, Honorius Augustodunensis, Sicard of Cremona, William
  Durandus, Cornelius a Lapide, Denis the Carthusian, Nicholas of Lyra.
- The *Expositiones in Psalmos* are printed under Athanasius's name, but their authorship is disputed.
  They are cited as *under his name*, are context only, and carry nothing.
- Censured: Theodoret (Constantinople II, 553, for his writings against Cyril and Ephesus; his
  psalm and Pauline exegesis is used here as context only, and he carries nothing); Origen
  (Alexandria 231-232, 400; Constantinople 543): not read for this leaf except as a name in the
  *Catena* and in the Romans discover output, and used for nothing; Didymus the Blind
  (Constantinople II as implemented in 553, for Origenist errors): his fragment on Ps 23 was read and
  is used for nothing; Amalarius (Quierzy 838): not
  read.
- Peter Damian has no row; his Vigil sermon is a lead only (section 10).

Only Fathers and Doctors carry readings (research/interpretations.md). Rupert, Honorius, Sicard,
Durandus, Guéranger and Schuster are liturgical commentators and support only.

## 6. Commentators on this Mass

Element-by-element comparison of what each commentator's Mass contains and says. "Same" means
the commentator names the 1962 element; "—" means he does not mention it.

| Element (1962) | Rupert III.13 | Honorius III.103 | Sicard V.5 | Durandus VI.12 | Guéranger | Schuster |
| --- | --- | --- | --- | --- | --- | --- |
| Introit *Hodie scietis* | same; *parva mutatione* from Exodus | same | same; *parva mutatione* (said of the Invitatory) | same; first part *non … de aliquo libro* | same; the Invitatory | same |
| Introit psalm Ps 23 | *prima sabbati*, resurrection | — | *Domini est terra* | *quantus sit* | — | — |
| Collect | — | cited | the proper collect also at Vespers | — | Judge | two manifestations |
| Lessons | Epistle of David's seed | **two lessons**, prophet and Apostle | Epistle and Gospel | some churches prefix *Propter Sion* | Epistle | Epistle |
| Gradual and verse Ps 79 | for Jews and Gentiles | Christ's nativity promised, seen *in supremo mane* | the dispersed Jews | the dispersed Jews | — | parousia |
| Alleluia *Crastina* | — | not on vigils except Sunday | same; some have *Ave Maria* | same; some have *Ave Maria* | — | on Sundays |
| Gospel Mt 1:18-21 | manna through the gate, Mary | the imminent nativity | the betrothal | the betrothal | the Name | Joseph's humility |
| Offertory *Tollite* | vices and virtues | the imminent nativity | named | named | printed, no comment | the gates of eternity |
| Secret | — | — | — | — | printed, no comment | yes |
| Communion *Revelabitur* | joined to the Introit | the second coming | the same *hodie … mane* | called *postcommunio* | Eucharistic | all mankind sees |
| Postcommunion | — | — | — | — | printed, no comment | breathing-space |

Material differences: Honorius's use read two lessons, a prophecy before the Epistle, and
Durandus reports that some churches prefixed *Propter Sion* (Isa 62); the 1962 Mass has the
Epistle alone. Sicard and Durandus report a variant Alleluia *Ave Maria*. Each commentator's
Mass otherwise contains the 1962 chants and lessons he names. Bernard's Vigil sermons are a
seventh, homiletic reception witness: Sermo III expounds the Introit and Gradual words. The
other five were located in the PL 183 optical text, outside the columns bound here; the
research stage reports that Sermons II, V and VI expound Office texts (*O Juda et Jerusalem*,
*Sanctificamini*) and IV a medicinal image. Only the end of II (col. 94) was read on the images
in the research stage; the source-registration stage saw the opening of I (col. 87) and cols.
107-108 of V (*Sanctificamini hodie, et estote parati*) on the images while fixing the series'
place in the volume. None of them is used.

## 7. Textual difficulties

1. **The Introit's wording (Exod 16:6-7).** Section 8.1.
2. **Ps 79:2 *appare*.** The chant and Augustine's psalm text read *appare*; the Clementine
   *manifestare*. Augustine reads *Qui sedes super Cherubim, appare*; *quia non apparebas* is his
   gloss. The chant ends before *Excita potentiam tuam*, which Augustine reads of the crucified.
3. **Rom 1:4 *prædestinatus*.** Section 8.6. *Corrected this run:* the earlier record had not read
   Augustine at his own locus and rested reading 3 on Chrysostom alone.
4. **Mt 1:19 *iustus*.** Section 8.2.
5. **Isa 40:5 in the Communion.** Section 8.3.
6. **Rom 1:6 *Domini nostri*.** The Missal's addition, carried by 1862 and 1962; Lasance's English
   does not render it (propers/verified.md).

## 8. Material disagreements

### 8.1 Where the Introit's words come from

The printed citation is *Exodi 16, 6 et 7*. The words common to the Clementine are *scietis …
et mane videbitis gloriam*. Rupert and Sicard call the change *parva mutatione*; Durandus says
the last part is from Exodus and the first part from no book; Bernard says the Church *verba vel
alterat vel alternat*, and that her arrangement is the stronger. The wording *veniet … et
salvabit* resembles Isa 35:4 (*Deus ipse veniet, et salvabit vos*), but no witness read here
names that verse, and the chronology and the guide keep Exodus alone as the locus, as printed.
The Mount Melleray translator (1921) notes under the Third Sermon's text (printed p. 328, page
image) that it "seems to be only an adaptation of Exodus xvi. 6-7", that the Vulgate there reads
"In the evening you shall know …", and that "the text as given by St. Bernard is found also in
the Introit of the Mass of Christmas Eve, and in the office for the day". That is a modern
translator's note, not an eligible author's, and it agrees with the citation as printed.
The disagreement is represented, not resolved: the guide should say that the chant adapts
Exodus and that the medieval commentators differ about how much.

### 8.2 Why Joseph, being just, would put Mary away (Mt 1:19)

Three positions, all held by eligible authors, none by a censured writer alone:

- **Suspicion, mastered by mercy.** Chrysostom: Joseph thought her guilty (*μὴ φοβηθῇς* shows he
  feared to keep an adulteress) and, being just in the wide sense, good and gentle, he remitted
  both the penalty and the shame. Ambrose speaks of what a just man must do *qui probrum coniugis
  deprehenderit*, yet concludes that Joseph, being just, could not violate the temple of the
  Spirit. Augustine (*Sermo* 51.6.9) says it most plainly: Joseph knew that the child was not his and
  took her for an adulteress; troubled as a husband, he did not rage, being just. He would not keep
  her, so his was no carnal love; he would not punish her, so he spared in mercy; and one troubled by
  human weakness was made firm by divine authority. Bernard II.15 grants this as others' view and
  answers it.
- **Testimony to her chastity.** Jerome: Joseph knew her chastity and, wondering at what had
  happened, hid in silence the mystery he did not know. Hilary: Joseph is taken as the witness of
  the conception from the Spirit.
- **Reverence and unworthiness.** Bernard II.14, giving it as *Patrum sententiam*: like Peter and
  the centurion, Joseph judged himself unworthy of such nearness. Schuster reports the same. The
  *Catena* attributes this to Origen, a censured writer; it is therefore carried here only by
  Bernard, and Origen is not cited for it.

The first position now rests on two Fathers, Chrysostom and Augustine, and the second on two, Jerome
and Hilary. Reading 2 (research/interpretations.md) presents the three and does not settle them.

### 8.3 The Communion's *salutare Dei nostri*

The chant follows the Septuagint form of Isa 40:5 (*τὸ σωτήριον τοῦ θεοῦ*), which Jerome reports
beside the Hebrew and Cyril expounds, and which Luke 3:6 quotes; the Clementine Isa 40:5 follows
the Hebrew. These are one verse in two forms, not two loci: Jerome and Cyril expound the
Septuagint words as Isa 40:5 itself. *Nostri* is in neither Isa 40:5 (either form) nor Luke 3:6;
*salutare Dei nostri* is the wording of Isa 52:10 and Ps 97:3. No witness read here says the
Communion borrows from either. The chronology keeps the printed locus Isa 40:5 (section 9); the
calendar's appointment, Isa 40:5 alone, is right as it stands: the chant has one scriptural locus in
its Septuagint form, and Luke 3:6 is a quotation of that verse, not a second source (section 11).

### 8.4 What *hodie* and *mane* name

Bernard: today, the present day of fallen life; morning, the eternal day after judgment and
death's defeat. Rupert: today the present life of faith; morning the resurrection's glory.
Honorius: this life and the future life. Sicard and Durandus: hope through the sacraments of
grace, and the thing itself through the revelation of glory. Rabanus (on Exod 16:12, not the
chant): evening flesh and morning bread as the passion and the resurrection. The positions agree
in direction and differ in where the morning falls (the general resurrection, Christ's
resurrection, the judgment); the guide should not narrow *mane* to Christmas morning alone, which
none of them says. But the near morning is not foreign to them either: Bernard, on the Office's *cras*
(Sermo II §8), prays for both the bright tomorrow of heaven and *hoc quoque proximo cras*, the feast
about to dawn; and the Alleluia's *Crastina die* means the next day. The guide may therefore set the
two mornings side by side, naming Bernard for the pairing and saying that he makes it of the word
*tomorrow*.

### 8.5 Which entrance Ps 23:7 names

Four answers, all from the witnesses in section 4:

- **The ascension, into heaven.** Athanasius, Ambrose, Bellarmine; the *Expositiones* under
  Athanasius's name; Theodoret (censured, context). Augustine at v. 9.
- **Two entrances: first into the world, then into heaven.** Gregory of Nyssa.
- **The heart.** Augustine at v. 7: those who seek rule among men are to take away the entrances of
  desire and fear, and the entrances *renuntiationis sæculo et conversionis ad Deum* are to be raised.
  Rupert, in the Vigil Mass itself, has the same direction (vices removed, virtues raised).
- **The nations.** Ambrosiaster: the devil's gates taken away so that Christ may enter by faith.

*Κάθοδος* can mean a going down or a coming back, and translators differ. Migne's facing Latin has
*cum in cœlum redeuntem Dominum ipsæ comitantes*; the old German version of the Bibliothek der
Kirchenväter says only that the powers escort the Lord in solemn procession (read online,
2026-12-23). This record reads the descent, for reasons in Gregory's own text: the gates are kept by
angels *about the earth* who have charge of human life; the battle with the holder of death is still
to come (*τὸν μέλλοντα*; Migne's own Latin, *qui pugnaturus erat*); and only after *Πάλιν* is the death
accomplished and are the gates *above* opened. P. Sumpter's summary of E. Kähler's *Studien zum Te Deum
und zur Geschichte des 24. Psalmes* (1958) reads the first questioning in the same way (web article of
2009, consulted in summary; Kähler not seen). The guide should state the reading as Gregory's sense in context, not as beyond
question.

Gregory's authorship is not disputed by anything read here. J. J. Bishop's article on the sermon
(*Questions Liturgiques* 92/4, 2011, 252-281) treats it as his in its abstract, consulted in summary; the article
itself was not read. The critical text (GNO IX) was not consulted.

### 8.6 What *prædestinatus est Filius Dei* means (Rom 1:4)

- **Shown.** Chrysostom reads *ὁρισθέντος* of the proofs by which he is recognised: prophets, manner of
  birth, miracles, the gift of the Spirit, the resurrection.
- **Predestined to be shown.** Ambrosiaster keeps the Latin word and refers it to the manifestation at
  the resurrection.
- **Predestined to be.** Augustine refers it to the humanity of Christ: that this man, David's son,
  should be Son of God from the first moment of his being was God's gift, before any merit, and it is
  the pattern of every Christian's grace. Aquinas prefers this, as the proper sense of the word, and
  explains how it can be said of the person.

No position read makes Jesus become Son of God at the resurrection. What turns on the choice is what
the Epistle contributes: with Chrysostom, the signs by which the one coming is known; with Augustine,
the grace by which he is what he is, which is the grace *by whom we have received grace*. Augustine
himself gives the birth *de Spiritu sancto et virgine Maria* as the reason, so the join of this Epistle
with this Gospel is his at the level of the texts, though he does not speak of the Mass.

## 9. Chronology: the generated record inspected

Regenerated on 23 December 2026 by `tools/tpt proper-chronology record --write` and `annotations
--presentation orientation-v4 --write` (research/chronology.toml, chronology-annotations.tex,
chronology-table.tex), because the shared corpus had moved since the stored record. This stage changed
no shared chronology file. Rows inspected, subject by subject:

- Introit: loci Ex.16.6, Ex.16.7, Ps.23.1. The Exodus row names the coming into the desert of Sin and
  the manna. The Ps 23:1 row leads with the traditional attribution to David (from the psalm's title,
  which the chant omits), then the unresolved occasion, then the Psalter's composition bound (before
  c. 165 B.C.).
- Collect, Alleluia, Secret, Postcommunion: no loci; no chronology.
- Epistle: Rom.1.1-6, composition only (c. A.D. 57-58), with the corpus's disputed proposals.
- Gradual: Ex.16.6, Ex.16.7, Ps.79.2, Ps.79.3. Ps 79's title, which names Asaph, is not sung and not
  appointed, and no attribution row is printed. The Ps 79:3 description covers the whole verse, while
  the Vigil sings only its first half; the shared basis now says so of this Vigil in terms.
- Gospel: Matt.1.18-21. "An angel tells Joseph in a dream to take Mary as his wife. Matthew names no
  place"; date unresolved; Matthew's composition proposals beneath. The Nativity's date is not
  attached to these verses, which speak of the birth as still to come (*Pariet*, v. 21). That is
  right, and no year is claimed for the dream.
- Offertory: Ps.23.7, as Ps 23:1: David's attribution, occasion unresolved, composition bound.
- Communion: Is.40.5: Isaiah's ministry (740-701 B.C.) by traditional attribution, and the prophecy
  placed toward the exile's end (c. 538 B.C.), both shown.

Every appointed verse has a row; no psalm title is sung; no chant in this Mass joins words from two
printed loci.

## 10. Negative results and unresolved leads

Bounded to the holdings and methods named; each is correctable.

- **Formulary joins.** `commentary-work-index formulary` lists no locus for this Mass (40 loci
  compared, 0 listed). The commentators in section 6 were found by reading.
- **Bernard in English.** The registered Washbourne 1909 *Sermons of St Bernard on Advent and
  Christmas* (`…ia-djvu-text-15cf4394`) contains Vigil Sermons I, IV and VI only; Sermo III, the
  one that expounds the Mass, is not in it. *Corrected by the source-registration stage:* the
  registered Mount Melleray *St. Bernard's Sermons for the Seasons* I (Dublin 1921) prints all six
  Sermons for Christmas Eve, the Third from printed p. 328. Its §§1-7 and 10, and II §8, are now
  verified passages (section 13); III §§8-9 were not read in English. Bernard is quoted from PL 183
  (page image).
- **Augustine on Rom 1:4.** *Closed this run:* read at *De praedestinatione sanctorum* 15.30-31 (sections
  4 and 8.6).
- **Aquinas on Romans 1.** No held edition of *Super Romanos* was found with a passage on chapter 1. His
  view is taken from *ST* III q. 24 a. 1.
- **Durandus.** Lyon 1612 OCR searched for *scietis*, *crastina*, *vigil*: the Vigil chapter VI.12
  found at lines 2253-2300; nothing else on this Mass.
- **A Nativity reading of Ps 23:7 before Gregory.** Not found in the witnesses read: Augustine,
  Ambrose, Athanasius, Ambrosiaster, the *Expositiones*, Theodoret, Eusebius on Ps 23 (located, not
  read) and Bellarmine. That is a statement about these witnesses only.
- **Anthony of Padua and Alphonsus Liguori.** A search of the held texts of Anthony's *Sermones* and of
  Alphonsus's *Incarnation, Birth and Infancy* for *Hodie scietis* and for the Vigil or Christmas Eve
  found no treatment of this Mass.
- **The Breviary.** The Vigil's Matins homily is Jerome on this Gospel (*Lib. I. Comment. in c. 1
  Matth.*; tracked checked text of the 1888 Pustet, read). Jerome is cited here from his own commentary.
- **Berno** (PL 142 lines 90370, 92668): *read this run:* both hits are chant lists in a tonary, not
  commentary. Nothing is drawn from them.
- **The Alleluia's resemblance to 4 Esdras 16:53.** The Latin of that verse was looked for and not
  found in the holdings or at four web addresses tried. The verse is not said in 2026; no claim is made.
- **Leads not read:** Peter Damian's sermon for the Vigil (quoted by Guéranger; no registered holding
  found under the author); Origen, *Hom. in Ex.* (censured); Cornelius on Mt 1; Denis, Lyra, Hugh,
  Albert, Theophylact, Lombard on each passage (discover leads); Amalarius, Beleth, Bernold;
  Augustine, *De consensu evangelistarum* II.14-17, and Paschasius on Mt 1; Hesychius on Ps 79;
  Eusebius on Ps 23 and
  *Quaestiones ad Stephanum* 1.
- **No Father expounds the Collect, Secret or Postcommunion**, within the holdings read: the
  orations are found only in the liturgical commentators named in section 4.

## 11. Shared-record observations (reported, not repaired)

1. The registered 1862 PDF lacks printed p. 15 (PDF 101 is a stub). The ledger rows that rest the
   three orations on the 1862 text layer are now confirmed on page images (propers/verified.md).
2. `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-vigil-nativity-lord-orations`
   names only the Secret and Postcommunion in its locus, though the Collect ledger row cites it.
3. `src/sources/calendars/roman-1962/propers.yaml` appoints the Communion at Isaiah 40:5 only. This
   stage judges that correct (section 8.3) and asks for no change.
4. `commentary-work-index formulary` joins no liturgical commentary locus to this Mass, though
   Rupert III.13, Honorius III.103, Sicard V.5 and Durandus VI.12 treat it; a `formulary-loci.yaml`
   row would let the tool find them.
5. Context.md's observation on the calendar-rubrics I-class commemoration ceiling against RG 30
   stands; nothing here bears on it, since no commemoration occurs in 2026.
6. *Closed:* the shared basis for Ps 79:3, which the earlier record reported as untrue of this
   Gradual, has been reworded and now names this Vigil.

## 12. Evidence bounds and rights

- The Latin of all ten elements was read on page images; the 1862 words of printed p. 15 rest on
  BookReader leaf n100 of the registered item, registered by the source-registration stage.
- Bernard, Sermo III: page image (PL 183, registered PDF); §§1-7 and 10, and II §8,
  are also verified passages in Latin and in the Mount Melleray English; III §§8-9 have no passage record.
  Bernard, *Super Missus est* II.13-16:
  registered verified passages. Jerome on Matthew and Isaiah, Cyril, Chrysostom, Ambrose, Hilary,
  Gregory of Nyssa's *De vita Moysis*, Augustine's *Locutiones*: registered verified transcriptions, not re-collated
  with page images here; Jerome *In Is.* is OCR-quality and is quoted only for the two forms of
  40:5, which the Septuagint and Luke confirm. Augustine's Enarrationes on Ps 23 and 79: Migne
  Latin via Wikisource, a digital transcription not collated with a page image.
- *This run*, read on page images and registered from them as passages (section 13): Gregory of Nyssa, *In ascensionem Christi*, PG
  46:691-694; Augustine, *De praedestinatione sanctorum* 15.30-31, PL 44:981-983; Augustine, *Sermo*
  51.6.9-7.10, PL 38:338-339. For the two Augustine texts the registered (restricted) augustinus.it Latin
  was also read in bytes fetched again and identical to the registered artifacts. Quotations follow
  the Migne pages.
- Read in registered English only, and so not quoted in the original: Irenaeus, Eusebius on Ps 79 and Isa 40,
  Ambrosiaster q. 95, Cornelius on Rom 1:4, the *Expositiones* on Ps 23.
- Rupert, Honorius, Sicard, Durandus: OCR text artifacts, quoted from the lines named; they
  support only and no reading depends on their exact letters.
- The *Catena aurea* (Oxford 1842 English) maps the Mt 1:19 positions; nothing is attributed on
  its word alone.
- Rights: the Missal texts as in propers/verified.md; the Fathers from public-domain printings;
  Guéranger (1870) and Schuster (1924, Burns Oates) English quoted in short phrases only, as
  recorded for those registered artifacts.

## 13. Source registration

The source-registration stage owns research/source-dispositions.toml and registration.

**Done by this run's source-registration stage (23 December 2026).** Items 1-5 of the list below:

1. **Gregory of Nyssa.** New work `work.gregory-of-nyssa.in-ascensionem-christi`. Greek from PG 46
   (both title pages 1863), leaves n351-n353, in two passages: Ps 23:1-6 (col. 692) and Ps 23:7-10
   (cols. 692-693). English by Richard McCambley, from his own site, whose home page says that its material is
   not subject to copyright; the same two passages. Bindings 106-109. **Caution for the studies:** this
   English loses the first of Gregory's two entrances, so that claim must rest on the Greek. The Greek
   word *κάθοδος* can mean a going down or a coming back, and Migne's facing Latin takes it of the return
   to heaven. The descent rests on the angels *about the earth* who are given care of human life, on
   the fight still to come, and on the *Πάλιν* that opens the gates above.
2. **Augustine, *De praedestinatione sanctorum* 15.30-31.** Latin from PL 44 (series title 1845, inner
   title 1841), leaves n490-n491, one passage on Rom 1:1-4. Binding 110. The held English of §31 is
   deferred (binding 79): its edition record does not credit its translator, and the library holds
   it for that reason.
3. **Augustine, *Sermo* 51.9-10.** Latin from PL 38, cols. 338-339 (leaves n175-n176), and MacMullen's
   English from the held NPNF I/6, on Mt 1:18-21. Bindings 111-112.
4. **Bernard.** II §8 and III §§2-7 and 10, each whole, in Latin and in the Mount Melleray English.
   Bindings 113-128. Edges: III §§2-7 on Exod 16:6-7; II §8 on 2 Par 20:17, whose words that sermon
   expounds; III §10 on 1 Cor 2:9. III §§8-9 stay without a passage record. In III §10 the English
   reverses Bernard's order of the three unions: the Latin calls the third the most excellent.
5. **Dispositions.** Every binding has its row; rows 28, 29, 42 and 67-74 were revised.

Still deferred: the liturgical commentators at artifact level (Rupert, Honorius, Sicard, Durandus,
Schuster, Guéranger), Augustine's *Enarratio* 23.9, and the English of *De praedestinatione* 15.31.

**The list as the research stage left it:**

1. **Gregory of Nyssa, *In ascensionem Christi* (CPG 3178).** Not in the library. PG 46 (Paris 1863),
   Internet Archive `patrologiae_cursus_completus_gr_vol_046`, leaves n352 (cols. 691-692) and n353
   (cols. 693-694), SHA-256 `c53d0240…e998` and `6f129db2…3141`. Public
   domain. Two passages: on Ps 23:1 (col. 692) and on Ps 23:7-10 (cols. 692-693), with edges on those
   verses. Reading 3 rests on both, so they must be registered before a study quotes them.
2. **Augustine, *De praedestinatione sanctorum* 15.30-31,** Latin: PL 44 (1845), Internet Archive
   `bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_44`, leaves n490 (cols.
   981-982, SHA-256 `69f0a5f0…8f68`) and n491 (cols. 983-984, `141aa09e…d699`). The public-domain
   English of §31 is already a registered passage; an edge on Rom 1:1-4 is wanted.
3. **Augustine, *Sermo* 51.6.9-7.10,** Latin: PL 38, Internet Archive
   `patrologiae_cursus_completus_lat_vol_038`, leaf n175 (cols. 337-338, SHA-256 `0fd735c6…b764f`). A
   passage with an edge on Mt 1:18-21; the English is NPNF I/6, Sermon 1.
4. **Bernard, *In vigilia Nativitatis* II §8 and III §§2-10:** quoted from PL 183 page images without
   passage records. Every quotation was compared again this run with Internet Archive
   `patrologiaecursu0183mign` leaves n52-n55 (cols. 93-100); one was corrected (section 4, Collect).
   Passages for II §8 and III §§2-7 and 10 would serve reading 1 most.
5. **Dispositions.** Bindings 68-74 changed in place and 75 onward are new, so their rows are
   stale or missing (`_proper_study.py binding-digests` prints the digests).

The list and outcomes of the earlier run (`e37e95465b120408`) follow, since the bindings still rest on
them. Its list named the 1862 BookReader leaves, Bernard's third sermon, the liturgical commentary
loci (Rupert III.13, PL 170 OCR lines 4618-4775; Honorius III.103, PL 172 OCR lines 57541-57559; Sicard
V.5, PL 213 OCR lines 15829-15998; Durandus VI.12, Lyon 1612 OCR lines 2253-2300; Guéranger I pp.
532-544, OCR lines 36712-37560; Schuster I pp. 356-360, machine text lines 19990-20120), and the leads.

Done by the source-registration stage on 16 December 2026:

1. Leaves n99, n100 and n101 were fetched again from the same URLs, hashed and byte-compared
   (identical to the research stage's bytes), and registered under the 1862 edition as
   `…ia-bookreader-leaf-99-fd116c21`, `…leaf-100-bb8919e9` and `…leaf-101-f9fafe28` (tracked JPEG
   payloads, public domain). Bindings 62-64.
2. Bernard: the new work `work.bernard-of-clairvaux.sermones-in-vigilia-nativitatis-domini`; Sermo
   III §1 transcribed from the PL 183 page images (cols. 94-95) and from the Mount Melleray English
   (pp. 328-329), as checked-text artifacts with passages
   `passage.jacques-paul-migne.patrologia-latina-volume-183.1854-paris.bernard-in-vigilia-nativitatis-3.1`
   and its English; canonical edges on Exod 16:6-7; both containers list the work. Bindings 65-67.
   §§2-10 were then left without passage records; the 23 December stage added all but §§8-9.
3. The liturgical commentators stay bound at artifact level and are deferred: each needs a
   page-image collation and a passage record before admission. Their chapters were spot-checked at
   the OCR lines named.
4. Witnesses read in section 4 but not bound (Augustine, *Locutiones* II.82; Gregory of Nyssa, *De
   vita Moysis* II.367; Rabanus, *In Ex.* II.6; Cornelius, *In Ex.* 16:6) are bound as 58-61. The
   held leads (Hilary I.38-39, Ambrosiaster q. 95, Augustine *De praedestinatione sanctorum*, Berno
   in PL 142) were bound as catalog-only leads, 68-72; this run has read them. Peter Damian and the unheld discover leads
   have no record to bind.

5. Two dated Ordos were registered on re-entry as restricted, metadata-only states,
   `edition.fssp-france.ordo-du-mois.2026-12-16-web` and `edition.icrsp-france.ordo.2026-12-16-web`, each
   with a passage at 2026-12-24 (bindings 73-74, currentness control). The FSSP list gives *Vigile de la
   Nativité (1ère classe, Violet)*; the ICRSP entry gives *Vigile de Noël*, *Ire classe*, violet, with no
   Gloria, Credo or *Oratio pro Papa*, the Common Preface and *Messe propre (Hodie scietis)*. They agree
   with research/context.md. The checksum comparison this item once made with an earlier context record
   no longer applies: that record has been rewritten and rests on these registered passages.
