# Research scope: the Vigil of the Nativity (1962)

Written on 16 December 2026 in the research stage (iteration 0) of proper-study run
`e37e95465b120408`, a Claude Code harness subagent (model claude-opus-5-5), for the occurrence
of Thursday 24 December 2026, an adult parish assembly, en-US. Every locus named below was read
in the bytes or on the page image stated; a locus that was only located, or only reported by
another witness, is said to be so. research/source-bindings.toml seals what was read by source
ID and fingerprint; research/interpretations.md draws on what is recorded here and nowhere else.
The source-registration stage of the same run (iteration 0, 16 December 2026, also a Claude Code
harness subagent, model claude-opus-5-5) registered what this stage read without registering,
corrected this audit where it found it wrong, and says so where it did (sections 2, 3, 4, 6, 8.1,
10, 12, 13). The research stage's re-entry (iteration 1, 16 December 2026, a Claude Code harness
subagent, model claude-opus-5-5) corrected the Gospel and Psalm 23 chronology in the shared corpus
and regenerated the records (section 9). It also made the Jerome and Ambrose quotations in section 4
match the registered passages word for word, and added items 11.6 and 13.5.
The source-registration stage's re-entry (iteration 1, 16 December 2026, a Claude Code harness
subagent, model claude-opus-5-5) registered and bound two dated Ordo states for the occurrence
(section 13).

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
  direction after no. 105), one Collect, no commemoration. The Alleluia (no. 102) is not said
  (printed rubric: *nisi hæc vigilia venerit in dominica*).

## 2. Text control, rights and English

| Witness | Role | Locus read | State |
| --- | --- | --- | --- |
| 1962 typical edition, CMAA facsimile | textual control | PDF 96-97 = pp. 15-16, nos. 98-107, at 200 dpi and 400-dpi column crops | verified 2026-12-16 |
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
| | Cornelius a Lapide, *In Ex.* 16:6 | C | Literal: quail at evening, manna in the morning, by which they will know *gloriosam potentiam et providentiam*. |
| | Rupert, *De div. off.* III.13 (PL 170, OCR) | L | The Introit is *de Exodo parva mutatione sumptum*; the manna was *figuram … Verbi Dei, quod per Virginem carnem assumens*; *hodie, id est in præsenti vita scimus et credimus … mane, id est in resurrectionis gloria, videbimus … gloriosam divinitatis ejus formam*. He speaks of the *officii compositor*. |
| | Sicard, *Mitrale* V.5 (PL 213, OCR lines 15846, 15972-15973, 15997) | L | The Invitatory *de Exodo parva mutatione* taken; at Mass *hodie in spe per sacramenta gratiæ, mane in re per revelationem gloriæ*, which *patent in introitu et graduali*. |
| | Honorius, *Gemma animae* III.103 (PL 172, OCR lines 57541-57559) | L | *Hodie, id est in hac vita, scietis quia veniet Dominus, et mane, id est in futura vita, videbitis gloriam ejus*; joined to the Collect's *Redemptorem … judicem*. |
| | Durandus, *Rationale* VI.12 (Lyon 1612, OCR lines 2264-2300) | L | The Invitatory *transumptum de Exod.*; *hodie, s. in vita præsenti … mane … resurrectionis gloriam*; and, of the same words, *hæc ultima pars de Exo. sumpta est, sed prima non est sumpta de aliquo libro*. |
| | Schuster, *Sacramentary* I, pp. 356-360 | L | The manna typifies the Incarnate Word; its coming down from heaven the virginal conception by the Holy Ghost. |
| | Guéranger, *Liturgical Year* I (1870), pp. 532-544 | L | The Introit is the day's Invitatory, Moses' words about the manna "on the morrow"; "our Manna" is born in Bethlehem, "the House of Bread". |
| Introit verse: Ps 23:1 (title omitted) | Augustine, *En. in Ps.* 23 (Migne Latin, Wikisource part 3) | D | The psalm is *de clarificatione et resurrectione Domini*, the title *prima sabbati*; v. 1-2: the whole earth is the Lord's, the Church through the world. |
| | Theodoret, *In Ps.* 23 (PG 80) | C | The title in some copies points to the resurrection; God rules the whole world, not Palestine alone. |
| | Rupert III.13; Durandus VI.12 | L | Rupert: the title *prima sabbati* is the resurrection. Durandus: the psalm shows *quantus sit* he who is born. |
| Collect | (no Father expounds the prayer) | | |
| | Bernard, Sermo III §5 | C | *Etsi timet a Judice, sperat a Salvatore … timor et lætitia obsequuntur et obviant sibi*: the same pairing as the Collect's *Redemptorem læti … iudicem securi*, said of the soul, not of the prayer. |
| | Honorius III.103 | L | Cites the Collect's *quem redemptorem læti suscepimus, venientem quoque judicem securi videamus* as the *hodie … mane* of the Introit. |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: the last allusion of the season to the coming of Jesus as Judge. Schuster: two manifestations. |
| Epistle: Rom 1:1-6 | Chrysostom, *Hom. in Rom.* 1 (PG 60, Greek) | D | *Κατὰ σάρκα* hints *ὅτι καὶ κατὰ πνεῦμα γέννησίς ἐστι*; Paul begins from the birth by David as Matthew, Mark and Luke do, *κάτωθεν ἄνω χειραγωγεῖν*. *Ὁρισθέντος* is shown in five ways: the prophets, the manner of the birth (*τὸν γὰρ τῆς φύσεως ἔλυσε νόμον*), the miracles (*ἐν δυνάμει*), the Spirit given to believers, the resurrection. |
| | Theodoret, *In Rom.* 1:3-4 (PG 82, Greek) | C | *Κατὰ σάρκα* is added so that he should not be thought David's son by nature and God's by grace; before the passion not even the apostles knew him God; after the resurrection all believers did. |
| | Chrysostom, *Hom. in Matt.* 4 (Field, Greek) | J | In expounding Mt 1:18-20 he quotes Rom 9:5 and Gal 4:4: the flesh is *ἐκ τοῦ φυράματος τοῦ ἡμετέρου*, from the virgin's womb; *πῶς ἐκ σπέρματος Δαυΐδ;* |
| | Honorius III.103; Sicard V.5; Durandus VI.12 | L | Honorius: in his use *Duæ Lectiones leguntur*, one *a propheta*, one *ab Apostolo*. Sicard and Durandus: the Epistle and Gospel show *de quo* he was born, of David's seed, of Mary betrothed to Joseph; Durandus: some churches prefix the prophecy *Propter Sion*. |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: grace and apostleship. Schuster: the beginning of the Pauline reading; the two natures. |
| Gradual verse: Ps 79:2-3 (*appare*; stops before v. 3b) | Augustine, *En. in Ps.* 79.1-3 (Migne Latin) | D | A psalm of the coming of Christ and of his vineyard: *Invocatur ut veniat, exspectatur ut veniat, desideratur ut veniat*. *Joseph* = *Augmentum*, sold and exalted, the corner-stone joining two walls; Cherubim = *plenitudo scientiæ*, which one becomes by charity; his text reads *Qui sedes super Cherubim, appare … Ideo enim erravimus, quia non apparebas*. *Excita potentiam tuam* (the words the chant omits) he reads of the weakness of the crucified. |
| | Rupert III.13; Sicard V.5; Durandus VI.12 | L | The verse prays for the Jews (Rupert: Israel the Jews, *Joseph … accrescens* the Gentiles added to them; Sicard and Durandus: the Jews dispersed at the Incarnation). |
| | Schuster, pp. 356-360 | L | Ps 79 of the parousia; Ephraim, Benjamin, Manasses. |
| Alleluia (not said in 2026): composed | Sicard V.5; Honorius III.103; Durandus VI.12 | L | Not sung on vigils except on Sunday, for the resurrection; Sicard and Durandus: *quidam habent Alleluia, Ave Maria*. |
| | Bernard, Sermo II §8 (PL 183:94, page image) | C | *ad clarum illud cras nos perducat*: the "tomorrow" of the Office antiphon, not of the Alleluia. |
| Gospel: Mt 1:18-21 | Jerome, *In Matt.* I on 1:18-21 (PL 26) | D | Why betrothed: the genealogy through Joseph, lest she be stoned, for solace in Egypt, and (from Ignatius) to hide the birth from the devil. On v. 19: the law makes the accomplice guilty, so how is Joseph just? *Sed hoc testimonium Mariae est, quod Joseph sciens illius castitatem, et admirans quod evenerat, celat silentio, cujus mysterium nesciebat*. *Jesus Hebraico sermone Salvator dicitur*. |
| | Chrysostom, *Hom. in Matt.* 4 (Field, Greek) | D | *Δίκαιον ἐνταῦθα τὸν ἐνάρετον ἐν ἅπασι λέγει*; *χρηστὸς καὶ ἐπιεικής*; the law commanded punishment, and he remitted not only the greater, the punishment, but the lesser, the shame: *ὑπὲρ νόμον ἤδη πολιτεύεται*. Christ about to rise from the womb lights the world before his rays appear. *Μὴ φοβηθῇς* shows that Joseph feared to offend God by keeping one he thought an adulteress. The name came from heaven; *αὐτὸς γὰρ σώσει … ἀπὸ τῶν ἁμαρτιῶν*: not from visible wars, and only God forgives sins, so the child is *θεοῦ παῖς*; *λαὸς αὐτοῦ* includes the Gentiles. |
| | Ambrose, *Exp. in Luc.* II.1-7 (CSEL 32.4) | D | Reasons for the betrothal (her reputation, a witness, to deceive the prince of this world). II.5: *pulchre autem docuit sanctus Matthaeus quid facere debeat iustus, qui probrum coniugis deprehenderit*. II.6: *certe quando iustum docuit Ioseph, satis declarauit quod sancti spiritus templum, matrem domini, uterum mysterii uiolare non potuit*. II.7, the allegorical sense used by reading 2: *bene desponsata, sed uirgo, quia est ecclesiae typus, quae est inmaculata, sed nupta*. (Quoted in the registered passage's own spelling.) |
| | Hilary, *In Matt.* 1 (PL 9) | D | Joseph, wishing to put her away, *quia iustus ipse nollet in eam lege decerni*; *ipse concepti ex Spiritu sancto Christi testis assumitur*. |
| | Bernard, *Super Missus est* II.13-16 (PL 183) | D | II.13: just because he would neither consent to a proven guilt nor condemn proven innocence. II.14, *non meam, sed Patrum sententiam*: Joseph wished to withdraw as Peter said *Exi a me* and the centurion *non sum dignus*, from reverence; *occulte* so as neither to lie nor defame. II.15: if, as others hold, he doubted *ut homo*, his doubt was needed for the oracle to certify. II.16: *Joseph … augmentum*; *filius David … non tantum carne, sed fide*. |
| | Bernard, Sermo III §10 (PL 183:99, page image) | C | *cognovit et Joseph non minus testis, quam custos tantæ virginitatis*. |
| | Aquinas, *Catena aurea* in Mt 1:19, 21 (Oxford English) | C | Gathers Chrysostom, Pseudo-Augustine, Ambrose, Jerome, Augustine, Rabanus, Origen and the Gloss on v. 19 under three positions (merciful dismissal of a suspected wife; testimony to her known chastity; reverent withdrawal). Used as a map only; the positions are carried from the authors read directly. |
| | Rupert III.13; Sicard V.5; Durandus VI.12 | L | The Gospel shows of whom he was born; *hodie Mariæ desponsatio legitur, ut sciatur quod alii fuerit desponsata, scilicet Joseph; et ab alio fecundata, scilicet a Spiritu Sancto* (Sicard; Durandus nearly the same). |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: the Gospel is read today because the angel names Jesus, who saves from sins. Schuster: "Commentators … teach us that Joseph was fully convinced of the stainless purity of Mary … so humble that he deemed himself unworthy." |
| Offertory: Ps 23:7 (*Tollite*) | Augustine, *En. in Ps.* 23 §7 (Migne Latin) | D | *Tollite portas principes vestri: quicumque principatum in hominibus quæritis, auferte … aditus … cupiditatis et timoris … introibit rex, in quo sine superbia gloriemur; qui superatis portis mortalitatis …*; at v. 9 the heavenly princes, the ascension. |
| | Theodoret, *In Ps.* 23:7-10 (PG 80, Greek) | C | The angels' question and answer at the gates proclaim the ascension, when human nature first entered heaven; *Κύριος κραταιὸς … ἐν πολέμῳ*: he destroyed the devil's tyranny. |
| | Rupert III.13 | L | The gates are vices removed and virtues raised for the King's entry. |
| | Durandus VI.12 | L | The Offertory, with the Introit's psalm, shows *quantus sit*. |
| | Schuster, pp. 356-360 | L | The gates of eternity, closed since the first sin, open for the Saviour's triumphal entry; with Heb 9 he enters the sanctuary and brings believers after him. |
| Secret | (no Father expounds the prayer) | | |
| | Schuster, pp. 356-360 | L | We anticipate by prayer his birth on earth, to receive our reward in heaven; he is born "not certainly for himself … but for thee, that thou mayest be born again to heaven". Guéranger prints the Secret without comment. |
| Communion: Isa 40:5 (Septuagint form, *salutare Dei nostri*) | Jerome, *In Is.* XI on 40:3-5 (PL 24) | D | Sets the Hebrew *et videbit omnis caro pariter quod os Domini locutum est* beside the Seventy's *et videbit omnis caro salutare Dei*; the glory and *salutare Dei* are seen in the wilderness of the Gentiles and at the Jordan; teachers still pray *ut … gloriam Domini et salutare Dei videre mereamur*. |
| | Cyril of Alexandria, *In Is.* III.4.19-20 (PG 70, Greek) | D | *Ὄψεται πᾶσα σὰρξ τὸ σωτήριον τοῦ Θεοῦ, ὅτι Κύριος ἐλάλησε*; the glory is the only-begotten Word shown when made man; *τὸ σωτήριον τοῦ θεοῦ, δῆλον δὲ ὅτι τοῦ Πατρός. Σωτῆρα γὰρ ἡμῖν καὶ Λυτρωτὴν πέπομφεν ἐξ οὐρανοῦ τὸν Υἱόν*; grace to all flesh. |
| | Cornelius a Lapide, *In Is.* 40:5 | C | *Unde S. Lucas, cap. III, 6, clare explicat dicens: "Videbit omnis caro salutare Dei," id est salvatorem Christum*. |
| | Honorius III.103 | L | *Communio autem secundum Christi adventum promit: Revelabitur gloria Domini*. |
| | Durandus VI.12 | L | Names it *in postcommunione: Revelabitur, quæ est Esa. 40*, with the Introit's *hodie … mane*. |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: during the Communion the Church rejoices to receive in the Eucharist him whose flesh purifies and nourishes ours, and waits a little longer. Schuster: Isaias announces for the last time in Advent the Messiah's approach; not Judea only but all mankind shall see the Saviour clothed in flesh. |
| Postcommunion | (no Father expounds the prayer) | | |
| | Schuster, pp. 356-360 | L | *Respirare*: mankind under sin implores "a short breathing-space"; the Eucharistic mystery already joins it to the Incarnate Word. |

## 5. Witness register (standing)

From `src/sources/inventories/author-standing-v1.toml`:

- Fathers: Augustine, Jerome, Ambrose, Hilary, John Chrysostom, Cyril of Alexandria, Gregory of
  Nyssa. Doctors: Bernard of Clairvaux, Thomas Aquinas. Saint: Rabanus Maurus. Blessed:
  Ildefonso Schuster. Servant of God: Prosper Guéranger.
- Ecclesiastical writers: Rupert of Deutz, Honorius Augustodunensis, Sicard of Cremona, William
  Durandus, Cornelius a Lapide, Denis the Carthusian, Nicholas of Lyra.
- Censured: Theodoret (Constantinople II, 553, for his writings against Cyril and Ephesus; his
  psalm and Pauline exegesis is used here as context only, and he carries nothing); Origen
  (Alexandria 231-232, 400; Constantinople 543): not read for this leaf except as a name in the
  *Catena* and in the Romans discover output, and used for nothing; Amalarius (Quierzy 838): not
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
3. **Rom 1:4 *prædestinatus*.** The Vulgate's *prædestinatus* renders *ὁρισθέντος*. Chrysostom
   reads *ὁρισθέντος* as "shown, determined" by five proofs (section 4). Augustine's reading of
   the same Latin word as predestination of the man Christ (*De praedestinatione sanctorum* 15)
   is not held in a registered passage at that locus; a literal search of the Augustine holdings
   for *prædestinatus est Filius Dei* found only an Enarratio hit (section 10). Reading 3 does
   not rest on the word.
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
  Spirit. Bernard II.15 grants this as others' view and answers it.
- **Testimony to her chastity.** Jerome: Joseph knew her chastity and, wondering at what had
  happened, hid in silence the mystery he did not know. Hilary: Joseph is taken as the witness of
  the conception from the Spirit.
- **Reverence and unworthiness.** Bernard II.14, giving it as *Patrum sententiam*: like Peter and
  the centurion, Joseph judged himself unworthy of such nearness. Schuster reports the same. The
  *Catena* attributes this to Origen, a censured writer; it is therefore carried here only by
  Bernard, and Origen is not cited for it.

Reading 2 (research/interpretations.md) presents the three and does not settle them.

### 8.3 The Communion's *salutare Dei nostri*

The chant follows the Septuagint form of Isa 40:5 (*τὸ σωτήριον τοῦ θεοῦ*), which Jerome reports
beside the Hebrew and Cyril expounds, and which Luke 3:6 quotes; the Clementine Isa 40:5 follows
the Hebrew. These are one verse in two forms, not two loci: Jerome and Cyril expound the
Septuagint words as Isa 40:5 itself. *Nostri* is in neither Isa 40:5 (either form) nor Luke 3:6;
*salutare Dei nostri* is the wording of Isa 52:10 and Ps 97:3. No witness read here says the
Communion borrows from either. The chronology keeps the printed locus Isa 40:5 (section 9); the
question whether the calendar's appointment should also carry Luke 3:6 is put to the driver
(section 11), because the calendar file is not this stage's to change.

### 8.4 What *hodie* and *mane* name

Bernard: today, the present day of fallen life; morning, the eternal day after judgment and
death's defeat. Rupert: today the present life of faith; morning the resurrection's glory.
Honorius: this life and the future life. Sicard and Durandus: hope through the sacraments of
grace, and the thing itself through the revelation of glory. Rabanus (on Exod 16:12, not the
chant): evening flesh and morning bread as the passion and the resurrection. The positions agree
in direction and differ in where the morning falls (the general resurrection, Christ's
resurrection, the judgment); the guide should not narrow *mane* to Christmas morning alone, which
none of them says, though Bernard's Sermo II §8 (the Office's *cras*) and the Alleluia's *Crastina die*
make the next day the near sense of "tomorrow".

## 9. Chronology: the generated record inspected

Generated by `tools/tpt proper-chronology record --write` and `annotations --presentation
orientation-v4 --write` (research/chronology.toml, chronology-annotations.tex,
chronology-table.tex), and regenerated on re-entry (iteration 1, 16 December 2026) after the two
shared-corpus corrections below. Rows inspected, subject by subject:

- Introit: loci Ex.16.6, Ex.16.7, Ps.23.1 (Ps 23:1 is the Vulgate verse that includes the title
  *Prima sabbati. Psalmus David.*, which the chant omits; the row reaches the verse). Status
  dated, publication nonuniform (Exodus dated, Psalm composition-only). The Exodus row names the
  manna in the desert of Sin. The Ps 23:1 row now leads with the traditional attribution to David
  (David's reign in the usual chronology, c. 1055-1015 B.C., Corbett's qualification kept), then
  the unresolved occasion, then the Psalter's composition bound.
- Collect, Alleluia, Secret, Postcommunion: no loci; no chronology.
- Epistle: Rom.1.1-6, composition-only.
- Gradual: Ex.16.6, Ex.16.7, Ps.79.2, Ps.79.3; nonuniform. Ps 79:1 (the title) is not sung and
  not appointed. The Ps 79:3 description ("Israel asks the enthroned Shepherd to come to its
  rescue") is a description of the whole verse. The Vigil sings only its first half, *coram
  Ephraim, Beniamin, et Manasse* (section 7.2), and stops before *Excita potentiam tuam, et veni*.
  The shared basis behind the description ("The Gradual selects only the petition ...") was written
  for another Mass that sings the petition. It is not true of this Gradual and is not used here.
  The description stands for the Vigil only as a description of the verse the half-verse belongs
  to, which is how the table presents it (verse, not sung words). Rewording the shared basis would
  move other identities' records, so it is reported, not changed (section 11.6).
- Gospel: Matt.1.18-21, dated. **Corrected on re-entry.** The first generated row printed "The
  Nativity of Our Lord" (c. 7-3 B.C.) as the event these verses narrate. That was wrong: verses
  18-21 narrate Mary found with child before she and Joseph came together, Joseph's resolve to put
  her away, and the angel's appearance to him in his sleep, and they speak of the birth only as
  future (*Pariet autem filium*, Douay "she shall bring forth a son", v. 21). The row came from the
  shared Nativity binding, whose scope was the whole pericope Matt 1:18-25 though its note rests on
  v. 25 alone. The shared corpus now holds the episode as its own subject,
  `life-of-christ.angel-appears-to-joseph` ("The angel appears to Joseph in his sleep"), dated
  relative to the Nativity ("Before Jesus' birth, after Mary was found with child") as the corpus
  dates the Annunciation and Visitation, from the tracked Douay-Rheims Matt 1:18, 20, 21, 24, 25
  and the Clementine 1:21. Its binding reaches Matt 1:18-24 (vv. 22-23 are the evangelist's
  comment within the episode). The Nativity binding's Matthew scope is bounded to v. 25, the one
  verse that tells of the birth. The regenerated row reads "Narrated event: The angel appears to
  Joseph in his sleep — Before Jesus' birth, after Mary was found with child", with Matthew's
  composition proposals beneath. No calendar year is given for the episode, and none is claimed.
- Offertory: Ps.23.7, composition-only. **Corrected on re-entry.** Psalm 23's title names David
  in both witnesses read: Douay-Rheims Ps 23:1 "On the first day of the week, a psalm for David";
  Clementine Ps 23:1 *Prima sabbati. Psalmus David.* (tracked chapter files, read 16 December 2026;
  Augustine's Enarratio, read in section 4, opens on the same title). The corpus held no
  attribution binding for Psalm 23, so both Psalm 23 rows printed only an unresolved occasion
  and the composition bound. A `traditional-attribution` binding of Psalm 23 to the shared Davidic
  reference era (`israel.monarchy.david-traditional-era`) now carries the title, with the same
  qualification the other Davidic rows carry: the attribution dates neither the composition nor
  an occasion, and "the first day of the week" is a day, not an event. The Offertory row, like
  the Introit's Ps 23:1 row, now leads with the attribution. The occasion stays unresolved, and
  that absence is kept, not filled.
- Communion: Is.40.5, dated. Luke 3:6 is not an appointed locus (section 8.3).

Every appointed verse has a row; no psalm title is sung; no chant in this Mass joins words from
two printed loci.

Shared-corpus authority. Both corrections are edits to the shared corpus
(`src/sources/chronology/bindings.yaml`, `events.yaml`, and the regenerated `coverage.tsv`), made
in this run under the driver's authorization. The Psalm 23 binding reaches every appointment of
Psalm 23 (Vulgate) and adds the same attribution row to other identities' generated tables. The
Matthew 1 change moves the generated row of every identity whose reading falls in Matt 1:18-24,
from the Nativity to the angel's message to Joseph. Neither change alters any other binding's
scope.

## 10. Negative results and unresolved leads

Bounded to the holdings and methods named; each is correctable.

- **Formulary joins.** `commentary-work-index formulary` lists no locus for this Mass (40 loci
  compared, 0 listed). The commentators in section 6 were found by reading.
- **Bernard in English.** The registered Washbourne 1909 *Sermons of St Bernard on Advent and
  Christmas* (`…ia-djvu-text-15cf4394`) contains Vigil Sermons I, IV and VI only; Sermo III, the
  one that expounds the Mass, is not in it. *Corrected by the source-registration stage:* the
  registered Mount Melleray *St. Bernard's Sermons for the Seasons* I (Dublin 1921) prints all six
  Sermons for Christmas Eve, the Third from printed p. 328; its §1 is now a verified passage, and
  §§2-10 were not read in English. Bernard is quoted from PL 183 (page image).
- **Augustine on Rom 1:4.** A literal search of `src/sources/works/augustine` for *prædestinatus
  est Filius Dei* found one hit, in the Enarrationes (Wikisource part 7), not read; *De
  praedestinatione sanctorum* has a CCEL web edition registered without a passage at ch. 15. Lead.
- **Aquinas on Romans 1.** The registered *Super Romanos* holds chapters 5-16 only. Not read.
- **Durandus.** Lyon 1612 OCR searched for *scietis*, *crastina*, *vigil*: the Vigil chapter VI.12
  found at lines 2253-2300; nothing else on this Mass.
- **Leads not read:** Peter Damian's sermon for the Vigil (quoted by Guéranger; no registered
  holding found under the author); Hilary, *Tractatus mysteriorum* I.38-39 and Ambrosiaster,
  *QVNT* 95 (named by discover on Exodus 16; *corrected by the source-registration stage:* both
  are held as verified Latin passages with canonical Exodus 16 edges, CSEL 65 I.38-39 and CSEL 50
  q. 95, and are bound as unread leads); Origen, *Hom. in Ex.* (censured);
  Cornelius on Mt 1 and Rom 1; Denis, Lyra, Hugh, Albert, Theophylact, Lombard on each passage
  (discover leads, unread); Amalarius, Beleth, Berno (*Hodie scietis* hits in PL 142 lines 90370
  and 92668), Bernold (held, not read); Augustine, *De consensu evangelistarum* II.14-17 and
  Paschasius on Mt 1 (held or listed, unread); Alphonsus on the Incarnation (held, not searched).
- **No Father expounds the Collect, Secret or Postcommunion**, within the holdings read: the
  orations are found only in the liturgical commentators named in section 4.

## 11. Shared-record observations (reported, not repaired)

1. The registered 1862 PDF lacks printed p. 15 (PDF 101 is a stub). The ledger rows that rest the
   three orations on the 1862 text layer are now confirmed on page images (propers/verified.md).
2. `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-vigil-nativity-lord-orations`
   names only the Secret and Postcommunion in its locus, though the Collect ledger row cites it.
3. **For the driver (calendar file reserved):** `src/sources/calendars/roman-1962/propers.yaml`
   appoints the Communion at Isaiah 40:5 only. This stage judges that correct (section 8.3) and
   asks the driver to confirm, or to add Luke 3:6 as a secondary locus if review requires that a
   chant whose second clause is worded as in Luke 3:6 keep both loci. The chronology record would
   then need regeneration.
4. `commentary-work-index formulary` joins no liturgical commentary locus to this Mass, though
   Rupert III.13, Honorius III.103, Sicard V.5 and Durandus VI.12 treat it; a `formulary-loci.yaml`
   row would let the tool find them.
5. Context.md's observation on the calendar-rubrics I-class commemoration ceiling against RG 30
   stands; nothing here bears on it, since no commemoration occurs in 2026.
6. `src/sources/chronology/orientation.yaml`, context for Ps 79:3: the basis "The Gradual selects
   only the petition for the Lord to rouse his strength and come" describes a Gradual that sings
   v. 3b. The Vigil's Gradual stops at v. 3a (section 9). A basis that does not name one Mass's
   selection would serve every appointment of the verse. Rewording it moves other identities'
   sealed chronology records, so it is left to a shared-corpus maintenance pass.

## 12. Evidence bounds and rights

- The Latin of all ten elements was read on page images; the 1862 words of printed p. 15 rest on
  BookReader leaf n100 of the registered item, registered by the source-registration stage.
- Bernard, Sermo III: page image (PL 183, registered PDF); §1 is also a verified passage record in
  Latin and in the Mount Melleray English, and §§2-10 have no passage record. Bernard, *Super Missus est* II.13-16:
  registered verified passages. Jerome on Matthew and Isaiah, Cyril, Chrysostom, Ambrose, Hilary,
  Gregory of Nyssa, Augustine's *Locutiones*: registered verified transcriptions, not re-collated
  with page images here; Jerome *In Is.* is OCR-quality and is quoted only for the two forms of
  40:5, which the Septuagint and Luke confirm. Augustine's Enarrationes on Ps 23 and 79: Migne
  Latin via Wikisource, a digital transcription not collated with a page image.
- Rupert, Honorius, Sicard, Durandus: OCR text artifacts, quoted from the lines named; they
  support only and no reading depends on their exact letters.
- The *Catena aurea* (Oxford 1842 English) maps the Mt 1:19 positions; nothing is attributed on
  its word alone.
- Rights: the Missal texts as in propers/verified.md; the Fathers from public-domain printings;
  Guéranger (1870) and Schuster (1924, Burns Oates) English quoted in short phrases only, as
  recorded for those registered artifacts.

## 13. Source registration

The next stage owns research/source-dispositions.toml and registration. Retrieval receipts
(downloads with headers and retrieval times, rendered images and crops, discover outputs, pulls,
the fingerprint table) are kept in the worker's scratch; their locations are given in the stage
result's notes. The research stage's list follows; what the source-registration stage did with
each item is recorded after it.

1. 1862 Pustet BookReader leaves `n99` and `n100`
   (<https://archive.org/download/bub_gb_E7sPAAAAIAAJ/page/n99_w2500.jpg>, SHA-256
   `fd116c21aa9795b54415f6ceef2409a90c1390235b6a317b1c29003e0a201e95`, 1,118,925 bytes; `n100`,
   SHA-256 `bb8919e937afcaa6c388712e62a40dc29c57a5e6348bdf3ab52347c42a8cc17a`, 864,783 bytes),
   fetched 2026-12-16. Leaf `n101` was fetched (979,243 bytes) and not used.
2. Bernard, *In vigilia Nativitatis Domini* Sermo III, PL 183 cols. 94-100 = registered PDF
   `…patrologia-latina-volume-183.1854-paris.internet-archive-pdf-7a1e1e7a`, PDF pp. 53-56, read
   on page images; a passage record for §§1-10 would let the guide quote it.
3. Liturgical commentary loci: Rupert III.13 (PL 170 OCR lines 4618-4775), Honorius III.103
   (PL 172 OCR lines 57541-57559), Sicard V.5 (PL 213 OCR lines 15829-15998), Durandus VI.12
   (Lyon 1612 OCR lines 2253-2300), Guéranger I pp. 532-544 (OCR lines 36712-37560), Schuster I
   pp. 356-360 (machine text lines 19990-20120). Bound here at artifact level.
4. Leads in section 10: catalog-only or rejected as the next stage judges.
5. Added on re-entry (iteration 1): the two dated Ordos that research/context.md reports reading
   live on 2026-12-16 (FSSP France *Ordo du mois*, 172,555 bytes, SHA-256 `125ce699…13cc`, a
   later state than the library's `2026-12-14-web`; ICRSP France *Ordo* for 2026-12-24, 119,967
   bytes, SHA-256 `4482e87c…b883b89`) are read sources with no binding or disposition. Context.md
   uses them only to corroborate an occurrence that computation and the printed rubrics already
   settle. Either register the two states and bind them as occurrence context, or record each
   with its hash and the reason it is not retained. Context.md is the resolve-context stage's
   record and this stage does not edit it.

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
   §§2-10 remain page-image reading of the bound PDF without passage records (deferred in
   research/source-dispositions.toml).
3. The liturgical commentators stay bound at artifact level and are deferred: each needs a
   page-image collation and a passage record before admission. Their chapters were spot-checked at
   the OCR lines named.
4. Witnesses read in section 4 but not bound (Augustine, *Locutiones* II.82; Gregory of Nyssa, *De
   vita Moysis* II.367; Rabanus, *In Ex.* II.6; Cornelius, *In Ex.* 16:6) are bound as 58-61. The
   held leads (Hilary I.38-39, Ambrosiaster q. 95, Augustine *De praedestinatione sanctorum*, Berno
   in PL 142) are bound as catalog-only leads, 68-72. Peter Damian and the unheld discover leads
   have no record to bind.

Done by the source-registration stage's re-entry (iteration 1) on 16 December 2026:

5. The two Ordo responses that research/context.md records were not available to this stage, and
   neither page returns them again. Fetched whole at 23:20 UTC on 16 December 2026, the FSSP page
   measured 172,551 bytes (SHA-256 `e4a518a9…d1d6`) and the ICRSP page for 2026-12-24 measured
   119,967 bytes (SHA-256 `05ee4465…44b2`); each checksum differs from the one context.md records.
   Nothing is claimed here about those earlier responses. This stage registered its own two
   responses as restricted, metadata-only states, `edition.fssp-france.ordo-du-mois.2026-12-16-web`
   and `edition.icrsp-france.ordo.2026-12-16-web`, each with a passage at 2026-12-24, and read their
   24 December entries. They say what context.md reports. The FSSP list gives *Vigile de la
   Nativité (1ère classe, Violet)* between the Advent feria of 23 December and the Nativity. The
   ICRSP entry gives *Vigile de Noël*, *Ire classe*, violet, with no Gloria, Credo or *Oratio pro
   Papa*, the Common Preface and *Messe propre (Hodie scietis)*. They are bound as 73-74
   (currentness control) and disposed of as not commentary. Context.md's agreement sentence rests
   on the resolve-context stage's reads; these registered states of the same day corroborate it.
   Context.md is left as written.
