# Research scope: the Vigil of the Nativity (1962)

For the occurrence of Thursday 24 December 2026, an adult parish assembly, en-US. The research was done by
Claude in the Claude Code harness between 16 and 24 December 2026, in runs `e37e95465b120408` (model
`claude-opus-5-5`), `4467138fb64e25c0` and `0c8ae33eb6a1e55c` (model `claude-opus-5-6`).

Each locus is given with the form in which it was read (page image, transcription, optical text, web text); one
that was only located, or only reported by another witness, is said to be so. Sections 13 to 16 say what is
registered, in what form each witness was read, and what is left open. research/source-bindings.toml seals the
sources by ID and fingerprint.

## 1. Publication mode and identity

- Ordinary appointed-text mode, not reference-only: the formulary is printed whole in the leaf's
  own edition (1962), and a public-domain antecedent prints every element in the same words
  (section 2).
- Identity: *In vigilia Nativitatis Domini*, I classis, *Statio ad S. Mariam maiorem*, Missale Romanum 1962,
  printed pp. 15-16, marginal nos. 98-107 (artifact PDF pp. 96-97). The elements, citations, rubrics and Preface
  are set out in research/context.md, whose table gives the Latin without accents; propers/verified.md gives the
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
| Clementine Vulgate and Douay-Rheims verse texts | textual and translation control | Exod 16; Ps 23; Ps 79; Rom 1:1-18; Mt 1; Lk 1:24-38; Isa 40:1-11, each read through in both texts (section 4.1). As resemblances or parallels only: Isa 33:22; 35:1-4; 52:7-10; Ps 97:3; Lk 3:3-6 | inspected |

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
- The library's fragment index (`src/sources/commentary/fragment-loci/`) was read at the appointed verses, and
  the held Fathers, saints and Doctors keyed there were opened. Beyond the first list this brought in Augustine
  on Ps 23 at passage level and *Sermo* 46.23; Ambrose, *De mysteriis* 36 and 53; Athanasius, *Ad Marcellinum*
  8; the *Expositiones in Psalmos* under Athanasius's name on Ps 23 and 79; Bellarmine on Ps 23 and 79;
  Irenaeus, *Adversus haereses* III.21-22; Ambrosiaster on Rom 1 and questions 95 and 111; Aquinas, *ST*
  III.24.1; Hilary, *Tractatus mysteriorum* I.38-39; Eusebius on Ps 79 and Isa 40; Bernard, *Super Missus est*
  III.11.
- Outside the index, three questions were searched in the works themselves:
  Augustine on Rom 1:4 (found at its own locus), Augustine on Joseph (*Sermo* 51), and a Father who
  reads Psalm 23 of the coming into the world (Gregory of Nyssa's sermon on the Ascension, PG 46).
- The held texts themselves were searched for the words of Mt 1:19 (*occulte dimittere*, *λάθρα
  ἀπολῦσαι*, "put her away"), because the index keys passage records and not whole volumes. That brought up
  Bede and Peter Chrysologus, who both preach on this Gospel, with Justin and Cyril of Alexandria. What
  section 8.2 says of who holds which view is bounded by that search.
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
  300 dpi, whole file SHA-256 `7a1e1e7ab631…5fd1` matched). Rupert III.13
  and Durandus VI.12 were read on page images and are held as checked passages (section 13), and so is
  Sicard V.5 on the Invitatory and on the Mass; Honorius is quoted from his registered OCR text artifact. The words
  of all four support and never carry a reading.

## 4. Passage-by-passage reception matrix

Roles: **D** direct exegesis of the appointed words; **J** an author who himself joins two of
this Mass's texts; **L** a commentator on this Mass (section 6); **C** context only. Latin and
Greek are quoted from the witness; English is this stage's paraphrase unless marked as a
registered translation.

| Element and passage | Witness, locus | Role | What the witness says |
| --- | --- | --- | --- |
| Introit antiphon and Gradual respond: Exod 16:6-7, as adapted | Bernard, *In vigilia Nativitatis* Sermo III §1 (PL 183:94-95, page image) | D, L | Preaches on the chant itself, headed *In illud: Hodie scietis quia veniet Dominus, et mane videbitis gloriam ejus. Exod. cap. xvi, ℣℣. 6, 7.* The coming he first sets under these words is the healer's: *veniet medicus ad ægrotos, redemptor ad venditos, ad errantes via, ad mortuos vita. Venit quippe qui projiciat in profundum maris omnia peccata nostra …*; more wonderful than the power is the mercy, *quod sic venire voluit, qui potuit subvenire*; then *Hodie, inquit, scietis quia veniet Dominus*. *Verba hæc quidem suo loco et tempore in Scriptura posita sunt: sed non incongrue illa Vigiliæ Dominicæ Nativitatis Ecclesia mater aptavit … Cum ergo ipsa in Scripturis divinis verba vel alterat vel alternat; fortior est illa compositio, quam positio prima verborum: et fortassis tanto fortior, quantum distat inter figuram et veritatem, inter lucem et umbram, inter dominam et ancillam.* |
| | Bernard, Sermo III §2-7 (PL 183:95-98, page image) | D, L | Two days: the first *a primi hominis lapsu … usque ad finem mundi*; the second *cum inclaruerit illud serenissimum mane*. §3: the knowledge asked is *scire quia veniet Dominus, etsi quando veniet, scire non possumus. Hoc est illud totum quod postulatur a nobis*. The coming meant here is the **Judge's**. An objector says that everyone knows it, *quia venturus est judicare vivos et mortuos, et reddere unicuique juxta opera sua*; Bernard answers *Non omnium ista est scientia, fratres mei, sed nec multorum: Paucorum est, quia revera pauci sunt qui salventur*: those who live badly, if they knew or feared it, *vigilarent utique*. So it is watchfulness for an hour not known, and not the news that the feast is near. §4: it works in three degrees, *pœnitudinem*, *correctionem*, *sollicitudinem*. §5: *etsi timet a Judice, sperat a Salvatore*; fear and joy take turns until *non timor sempiternus, sed lætitia sempiterna*. §6, to monks under their Rule: three watches of the night; *in hac die adventus Unigeniti nobis veram scientiam accendit … quæ nos doceat quia veniet Dominus*: the coming of the Only-begotten teaches that he will come. §7: *Et mane, inquit, videbitis gloriam eius. O mane!* §2 also gives the birth its place in the night: the Only-begotten, *sol justitiæ, tanquam immensi et præclari luminis cereus, in hujus mundi carcerem illuminatus est et accensus*, a candle lit in the prison, before the morning. Meanwhile (§7) we contemplate the three *mixturas*: *Deus et homo, mater et virgo, fides et cor humanum*. §§8-9 expound the three; §10 returns to the healing of §1. |
| | Augustine, *Locutiones in Heptateuchum* II.82 (CSEL 28.1, p. 556) | D | On Exod 16:7 only as a point of idiom: *exaudiet murmurationem* is said of murmurers, not petitioners. No Christological reading. |
| | Gregory of Nyssa, *De vita Moysis* II.367 (PG 44) | D | The manna is the bread from heaven, *ἄρτος ἄσπορός τε καὶ ἀνήροτος*, a body that neither ploughing nor sowing produced; by that wonder it teaches beforehand *τὸ κατὰ τὴν Παρθένον μυστήριον*; and this untilled bread is also the Word, *καὶ Λόγος ἐστί*. (The verb, *προπαιδευόμενοι*, and the sentence on the Word are in two lines that the registered transcription, binding 59, omits; they were read on the page image, PG 44:368, binding 172.) On Exod 16:4-18, not on vv. 6-7's wording. |
| | Rabanus Maurus, *Comm. in Ex.* II.6 (PL 108, bounded transcription) | D | On Exod 16:12: flesh at evening and bread at morning may signify him *qui traditus est propter delicta nostra, et resurrexit propter justificationem nostram* (Rom 4:25). |
| | Hilary, *Tractatus mysteriorum* I.38-39 (CSEL 65) | D | On Exod 16:4, 8, 12: the evening flesh is the people's clinging to Egypt's desires *usque ad consummationem saeculi, quae significatur in uespere*; the morning manna tries *utrum uerum de caelo panem digni erunt sumere*. On the same narrative, not on the chant's words. |
| | Ambrosiaster, *QVNT* 95 (CSEL 50; read in the registered English) | C | Reckons that the quails came on a Sabbath evening and the manna first fell the next morning, *the Lord's day*. A calendar argument about Pentecost; no Nativity reading. |
| | Cornelius a Lapide, *In Ex.* 16:6 | C | Literal: quail at evening, manna in the morning, by which they will know *gloriosam potentiam et providentiam*. |
| | Rupert, *De div. off.* III.13 (PL 170:68-71, checked passage) | L | The Introit is *de Exodo parva mutatione sumptum*; the manna was *figuram … Verbi Dei, quod per Virginem carnem assumens*; *hodie, id est in præsenti vita scimus et credimus quia de cœlo descendit panis vivus, mane, id est in resurrectionis gloria, videbimus non solam humanam, sed gloriosam divinitatis ejus formam*, and he adds the Communion's words to it. He speaks of the *officii compositor*. In III.12 (OCR), on the night Office, *Hodie scietis* with *Judæa et Hierusalem, nolite timere* sends us to Josaphat's deliverance (2 Par 20), a likeness of how timely the birth of the Son of God in the flesh comes to our help: there the coming named is the birth. |
| | Sicard, *Mitrale* V.5 (PL 213:216-218, two checked passages, read on the page images) | L | The Invitatory is *de Exodo parva mutatione transsumptum*. He gives the clause three applications. (1) *Vespere carnem et mane verbum accepimus*, when the Word was made flesh at the end of the ages; that time may more plausibly (*verisimilius*) be called evening, yet it is called morning too, *eo quod in eo, velut tempore gratiæ, sol justitiæ nobis illuxit, et novum mane novum scientiæ lumen, Novum Testamentum credentibus reparavit*; so *in tempore gratiæ Verbum incarnatum per experientiam cognoscetis*. This was said to Israel, that they might prepare to eat the Lord's flesh. (2) *Vel dicitur spiritualiter ad eos, qui in Salvatoris ortu fuerunt, et verum manna suscipere meruerunt*: to those who were present at the Saviour's birth (*ortus*) and were found worthy to receive the true manna. (3) *Vel hæc brevis clausula verius ex una parte ad Nativitatem, ex alia pertinet ad resurrectionem*: in the present life you shall know that the living bread comes; in the glory of the resurrection you shall see his manhood and the glory of his divinity. He calls the third the truer. On the Mass, whose intention is to show *de quo*, *cur* and *quantus* Christ was born: *Natus est ut populum salvum faceret et iniquitatem terræ deleret; hodie in spe per sacramenta gratiæ, mane in re per revelationem gloriæ: hæc patent in introitu et graduali: Hodie scietis, et Alleluia. Crastina die*, and *Idem quoque patet in communione, Revelabitur*. |
| | Honorius, *Gemma animae* III.103 (PL 172, OCR lines 57541-57559) | L | *Hodie, id est in hac vita, scietis quia veniet Dominus, et mane, id est in futura vita, videbitis gloriam ejus*; joined to the Collect's *Redemptorem … judicem*. In the Gradual *Christi Nativitas promittitur, sed in supremo mane videndus dicitur*. |
| | Durandus, *Rationale* VI.12.1-3 (Lyon 1612, foll. 272v-273r, checked passage and page image) | L | Very close to Sicard, but on the Invitatory he has only Sicard's third application, brought in with *Et potest dici* and not with *verius*. The Invitatory *Hodie scietis*, which he quotes in initials with *et salvabit nos*, *est transumptum de Exod. 16*. The clause *ex vna parte ad natiuitatem, ex alia pertinet ad resurrectionem*: *hodie*, in the present life, you shall know that the Lord comes, the living bread come down from heaven; *mane*, the glory of the resurrection. *In hac vigilia ecclesia monet, & inuitat filios suos, vt parati sint ad suscipiendum Dominum*. **On another text**, the first responsory of the night Office, *Sanctificamini … et parati estote*, with its verse *Et mane videbitis gloriam eius*: the verse means *aduentum gloriæ eius: vel mane ad literam*, "or the morning literally", and *hæc vltima pars de Exo. sumpta est: sed prima non est sumpta de aliquo libro*; the *prima* is the responsory *Sanctificamini*, not the Introit. On the Mass: *Natus autem est, vt populum saluum faceret, & terræ iniquitatem deleret: hodie in spe per sacramenta gratiæ: mane in re, per reuelationem gloriæ: hæc patet in introitu & in graduali: Hodie scietis. Exod. 16. c. & in alleluia, Crastina*; and *Idem etiam patet in postcommunione: Reuelabitur*. |
| | Schuster, *Sacramentary* I, pp. 356-360 | L | The manna typifies the Incarnate Word; its coming down from heaven the virginal conception by the Holy Ghost. He does not say what the *morning* is. |
| | Guéranger, *Liturgical Year* I (1870), pp. 532-544 | L | On the Invitatory, which he says serves also as Introit and Gradual: Moses' words about the manna "on the morrow"; "our Manna" is born in Bethlehem, "the House of Bread". In the Mass he prints Introit, Gradual and Alleluia without comment. |
| Introit verse: Ps 23:1 (title omitted) | Augustine, *En. in Ps.* 23 (Migne Latin, Wikisource part 3) | D | The psalm is *de clarificatione et resurrectione Domini*, the title *prima sabbati*; v. 1-2: the whole earth is the Lord's, the Church through the world. |
| | Gregory of Nyssa, *In ascensionem Christi* (PG 46:692, page image) | D | On Ps 23:1 of the Incarnation itself: *Τί οὖν ξενίζῃ, ὦ ἄνθρωπε, εἰ ὁ Θεὸς ἡμῶν ἐπὶ γῆς ὤφθη, καὶ τοῖς ἀνθρώποις συνανεστράφη; κτίσμα γὰρ ἐκείνου ἡ γῆ, διότι καὶ ποίημα.* So it is nothing new or unfitting *τὸ εἰς τὰ ἴδια ἐλθεῖν τὸν Δεσπότην*; *οὐ γὰρ ἐν ἀλλοτρίῳ γίνεται κόσμῳ*. Why then did he come? To draw you out of the pits of sin and lead you to the mountain. |
| | *Expositiones in Psalmos* 23 (PG 27, under Athanasius's name; authorship disputed) | C | By v. 1 the psalm proclaims the kingdom over the nations that the Word established when he came among us; v. 7 is the ascension. |
| | Bellarmine, *In Ps.* 23, title and expl. 1 (Vivès 1874) | D | Literal: God is Creator and Lord of the whole world and all in it. *Prima Sabbati* is absent from the Hebrew; he rejects the resurrection as its reason, because the psalm *ascensionem Domini manifeste prædicet*. |
| | Aquinas, *Super Psalmos* 23 (Reportatio; web text) | D | V. 1: God's lordship over the whole world, which he made; or said of the Church. The psalm's third part, from v. 7, *praenunciat quomodo futurum erat, quod Deus coleretur in toto mundo* (Offertory row below). |
| | Eusebius, *In Ps.* 23 (registered English) | C | The earth is the Lord's because the Son founded it. At v. 7 the angels who had served him run ahead and prepare the gates of heaven, at the ascension. No Nativity reading. |
| | Theodoret, *In Ps.* 23 (PG 80) | C | The title in some copies points to the resurrection; God rules the whole world, not Palestine alone. |
| | Rupert III.13 (PL 170:69, page image); Sicard V.5; Durandus VI.12 | L | Rupert: *Convenit namque diei vel rei psalmus hic per omnia, quia totius hodierni officii psalmique hujus una fere intentio est*; by its title it treats of Christ's victory in the resurrection, and exhorts the faithful to prepare themselves for so great a king *advenienti*. Sicard and Durandus: the psalm shows *quantus sit* he who is born. |
| Collect | (no Father expounds the prayer) | | |
| | Bernard, Sermo III §5 | C | *Hinc etsi timet a Judice, sperat a Salvatore; cum jam in animo ejus timor et lætitia obsequitent et obvient sibi* (from the page image): the same pairing as the Collect's *Redemptorem læti … iudicem securi*, said of the soul, not of the prayer. |
| | Honorius III.103 | L | Cites the Collect's *quem redemptorem læti suscepimus, venientem quoque judicem securi videamus* as the *hodie … mane* of the Introit. |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: the last allusion of the season to the coming of Jesus as Judge. Schuster: two manifestations. |
| Epistle: Rom 1:1-6 | Chrysostom, *Hom. in Rom.* 1 (PG 60, Greek) | D | *Κατὰ σάρκα* hints *ὅτι καὶ κατὰ πνεῦμα γέννησίς ἐστι*; Paul begins from the birth by David as Matthew, Mark and Luke do, *κάτωθεν ἄνω χειραγωγεῖν*. *Ὁρισθέντος* is shown in five ways: the prophets, the manner of the birth (*τὸν γὰρ τῆς φύσεως ἔλυσε νόμον*), the miracles (*ἐν δυνάμει*), the Spirit given to believers, the resurrection. |
| | Theodoret, *In Rom.* 1:3-4 (PG 82, Greek) | C | *Κατὰ σάρκα* is added so that he should not be thought David's son by nature and God's by grace; before the passion not even the apostles knew him God; after the resurrection all believers did. |
| | Augustine, *De praedestinatione sanctorum* 15.30-31 (PL 44:981-983, page image) | D, J | Quotes Rom 1:1-4 as far as *ex resurrectione mortuorum*. *Prædestinatus est ergo Jesus, ut qui futurus erat secundum carnem filius David, esset tamen in virtute Filius Dei secundum Spiritum sanctificationis; quia natus est de Spiritu sancto et virgine Maria.* No merit of the human nature went before; so in our Head appears *ipse fons gratiæ*: *Ea gratia fit ab initio fidei suæ homo quicumque christianus, qua gratia homo ille ab initio suo factus est Christus: de ipso Spiritu et hic renatus, de quo est ille natus.* He joins Paul's words to the conception by the Holy Spirit, which the Gospel narrates. |
| | Ambrosiaster, *In Rom.* 1:2-4 (PL 17, OCR-quality) | D | The one incarnate lay hidden; he was predestined *in virtute manifestari Filius Dei, cum resurgit a mortuis*. |
| | Irenaeus, *Adversus haereses* III.22.1 (ANF English, registered) | D | Quotes Rom 1:3-4 with Gal 4:4 against those who say that Christ took nothing from the Virgin: if he did not receive the substance of flesh from a human being, he was not made man. |
| | Aquinas, *ST* III q. 24 a. 1 ad 2-3 | D | Names the reading that refers predestination to the manifestation, and says that it does not use *predestination* in its proper sense; prefers that Christ is predestined Son of God as man. *Super Romanos* 1, lectio 3 (web text) has the same judgment: predestination is said of the person in his human nature, by grace alone, and is the measure of ours. |
| | Challoner, note on Rom 1:4 | C | Christ as man was predestined to be Son of God, and declared to be so by power, sanctification and resurrection: he keeps both. |
| | Cornelius a Lapide, *In Rom.* 1:4 (registered English) | C | Sets out the two parties (declared: Chrysostom, Theodoret and others; predestined: Augustine and others) and sides with Augustine. Used as a map; each Father is cited from his own text. |
| | Chrysostom, *Hom. in Matt.* 4 (Field, Greek) | J | In expounding Mt 1:18-20 he quotes Rom 9:5 and Gal 4:4: the flesh is *ἐξ ἡμῶν καὶ τοῦ φυράματος τοῦ ἡμετέρου*, from the virgin's womb; *πῶς ἐκ σπέρματος Δαυΐδ;* "of the seed of David" is the phrase of Rom 1:3, though he does not name the place (2 Tim 2:8 has it too). |
| | Honorius III.103; Sicard V.5; Durandus VI.12 | L | Honorius: in his use *Duæ Lectiones leguntur*, one *a propheta*, one *ab Apostolo*. Sicard: the Epistle and Gospel show *de quo* he was born, of David's seed, of Mary betrothed to Joseph; Durandus: they show *quod Christus natus sit*, and some churches prefix the prophecy *Propter Sion*. |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: grace and apostleship. Schuster: the beginning of the Pauline reading; the two natures. |
| Gradual verse: Ps 79:2-3 (*appare*; stops before v. 3b) | Augustine, *En. in Ps.* 79.1-3 (Migne Latin) | D | A psalm of the coming of Christ and of his vineyard: *Invocatur ut veniat, exspectatur ut veniat, desideratur ut veniat*. *Joseph* = *Augmentum*, sold and exalted, the corner-stone joining two walls; Cherubim = *plenitudo scientiæ*, which one becomes by charity; his text reads *Qui pascis Israel, intende … qui deducis velut oves Joseph*, where the chant has *Qui regis* and *velut ovem*, and then, as the chant does, *Qui sedes super Cherubim, appare*; *Ideo enim erravimus, quia non apparebas*. *Excita potentiam tuam* (the words the chant omits) he reads of the weakness of the crucified. |
| | Rupert III.13; Sicard V.5; Durandus VI.12 | L | Rupert: the psalm prays for Jews and Gentiles, soon to be changed into him when the Lord Jesus appeared; in the verse *Israel* is the Jews, *Joseph … accrescens* the Gentiles added to them. Sicard and Durandus: the verse prays for the Jews, whose dispersion was to come at the Incarnation. |
| | Augustine, *Sermo* 46.23 (PL 38) | D | *Joseph* is Israel spread among the Gentiles, for Joseph sold into Egypt prefigures Christ. |
| | *Expositiones in Psalmos* 79 (PG 27, under Athanasius's name; authorship disputed) | C | Literally a plea for those enslaved by the Assyrian; in the higher sense for those held in a spiritual captivity after the crucifixion: *ἀξιῶν ἐπιφάνειαν γενέσθαι τοῦ Σωτῆρος ἡμῶν, καὶ ἐλευθέρωσιν τοῦ παντὸς γένους τοῦ Ἰσραήλ*. It is therefore no direct prayer for the birth. *Before Ephraim, Benjamin and Manasses*: the tribes that marched behind the ark, before whom God went. |
| | Eusebius, *In Ps.* 79 (registered English) | C | The psalm *sets out a supplication for the manifestation of Christ*; the Shepherd of Israel is the Word. He reads the unsung half-verse too, "Stir up thy might, and come", of Christ's coming, and so does Hesychius (registered English), another ecclesiastical writer. |
| | Bellarmine, *In Ps.* 79, expl. 2 (Vivès 1874) | D | Literal: *ostende faciem tuam*, that is, *placare populo tuo*; the three tribes stand for all Israel through Joseph, and marched together (Num 2 and 10). |
| | Schuster, pp. 356-360 | L | Ps 79 of the parousia; Ephraim, Benjamin, Manasses. |
| Alleluia (not said in 2026): composed | Sicard V.5; Honorius III.103; Durandus VI.12 | L | Not sung on vigils except on Sunday, for the resurrection; Sicard and Durandus: *quidam habent Alleluia, Ave Maria*. Both see in *Crastina die* the purpose of the birth, *ut populum salvum faceret et iniquitatem terræ deleret* (Introit rows above). |
| | Schuster, p. 358 | L | The birth of the Saviour begins the expiation of sin and the redemption of the human race. |
| | Bernard, Sermo II §8 (PL 183:94, page image) | C | May the Lord *ad clarum illud cras nos perducat, et in hoc quoque proximo cras visitare nos, et nobiscum esse dignetur*, that we may *suscipiamus coronam parvuli Regis nostri*. He holds together the bright tomorrow of heaven and *this next tomorrow* of the feast. Said of the *cras* of the Office antiphon, not of the Alleluia or of *mane*. |
| Gospel: Mt 1:18-21 | Jerome, *In Matt.* I on 1:18-21 (PL 26) | D | Why betrothed: the genealogy through Joseph, lest she be stoned, for solace in Egypt, and (from Ignatius) to hide the birth from the devil. On v. 19: the law makes the accomplice guilty, so how is Joseph just? *Sed hoc testimonium Mariae est, quod Joseph sciens illius castitatem, et admirans quod evenerat, celat silentio, cujus mysterium nesciebat*. *Jesus Hebraico sermone Salvator dicitur*. On vv. 22-23 he explains only why Matthew has *habebit* where the prophet has *accipiet*; v. 24 he quotes without comment. |
| | Chrysostom, *Hom. in Matt.* 4 (Field, Greek) | D | *Δίκαιον ἐνταῦθα τὸν ἐνάρετον ἐν ἅπασι λέγει*; *χρηστὸς καὶ ἐπιεικής*; the law commanded punishment, and he remitted not only the greater, the punishment, but the lesser, the shame: *ὑπὲρ νόμον ἤδη πολιτεύεται*. Of that conduct above the law he says that Christ, about to rise from the womb, lit the whole world before he came forth, as the sun before its rays appear. *Μὴ φοβηθῇς* shows that Joseph feared to offend God by keeping one he thought an adulteress; in calling him David's son the angel reminds him of the promise made to David. The name came from heaven; *αὐτὸς γὰρ σώσει … ἀπὸ τῶν ἁμαρτιῶν*: not from visible wars, and only God forgives sins, so the child is *θεοῦ παῖς*, as the word *his* people already shows; that people includes the Gentiles. |
| | Ambrose, *Exp. in Luc.* II.1-7 (CSEL 32.4) | D | Reasons for the betrothal (her reputation, a witness, to deceive the prince of this world). II.2: a husband is the fuller witness of her chastity, for he could have grieved and avenged the wrong *si non agnosceret sacramentum*. II.4: Joseph, *quoniam praegnatem uidebat quam non cognouerat*, wished to dismiss her. II.5, on v. 19: *pulchre autem docuit sanctus Matthaeus quid facere debeat iustus, qui probrum coniugis deprehenderit*, namely keep himself clear of blood and of adultery; so the just man's character is kept in Joseph *ut testis ornetur*. II.6, on another verse (*non cognouit eam, donec*, v. 25), of her lasting virginity: *certe quando iustum docuit Ioseph, satis declarauit quod sancti spiritus templum, matrem domini, uterum mysterii uiolare non potuit*. II.7, the allegorical sense used by reading 2: *bene desponsata, sed uirgo, quia est ecclesiae typus, quae est inmaculata, sed nupta*. (Quoted in the registered passage's own spelling.) |
| | Hilary, *In Matt.* 1 (PL 9) | D | Joseph wished to put her away because, being just, he did not want judgment given on her by the law, *quia iustus ipse nollet in eam lege decerni*; and so that no doubt should remain about the birth, *ipse concepti ex Spiritu sancto Christi testis assumitur*. He does not say that Joseph knew her to be chaste, nor what Joseph thought. |
| | Irenaeus, *Adversus haereses* III.21.4 (ANF English, registered) | D | Quotes Mt 1:18 with the angel's words to Mary (Lk 1:35) and to Joseph, giving the angel the citation of Isaiah (Mt 1:22-23, after the lesson): the Spirit who spoke by the prophets announces the birth from a virgin; the name Emmanuel shows that the child is God, the butter and honey that he is truly a human infant. |
| | **Bede, *Homiliae* I.5, *In vigilia Nativitatis Domini*** (PL 94:31-34, page images) | D | A Father and Doctor on this Gospel (vv. 18-25), in a homily headed for this Vigil. *Videns Joseph sponsam concepisse suam, quam bene noverat a nullo viro fuisse attactam, cum esset justus et juste omnia vellet agere, optimum duxit ut neque hoc aliis proderet, neque ipse eam acciperet uxorem*. He had read in Isaiah that a virgin of David's house should conceive, *atque ideo non discredebat in ea prophetiam hanc fuisse complendam*. The dismissal he had in mind was *mutato occulte nuptiarum proposito, in conditione eam sponsæ manere pateretur ut erat*: to give up the marriage quietly and leave her betrothed as she was. But this would have left her name open to slander, so his plan *consilio meliore mutatur*. The angel teaches him what he did not know, the manner of the conception and the dignity of the child; he is to be guardian and witness of her virginity. On v. 24 he explains that Joseph took her as wife in name, and why he did not know her. On the name: *Jesus Hebraice, Latine Salutaris sive Salvator dicitur*, and the prophets sang of it *magno visionis ejus desiderio*; he who saves from sins will save also from the corruption of mind and body that came of them. |
| | **Peter Chrysologus, *Sermo* 145** (PL 52:588-591, page images) | D | A Father. *Joseph ergo merito justus, quia pius; et pius, quia justus*. *stabat sponsa prægnans sed virgo* (the page misprints *prægnaens*): he could not accuse her, being himself *innocentiæ testis* and *custos pudoris*. *Cogitat dimittere, quia non poterat vel foris prodere, vel intus quod evenerat continere. Cogitat dimittere, et dicit Deo totum, quia quod homini diceret non habebat*. Then to his hearers: when a thing troubles us and appearances deceive, *declinemus judicium, subtrahamus vindictam*. The angel's *noli timere* answers the fear of a kind man for her life. On the name (col. 591): *Quare Jesum?* He answers with Phil 2:10 and the saving from sins, *Quis potest peccata dimittere, nisi solus Deus?*, and presses his hearer, *tu ab eo peccata dimitti credis, et Deum dubitas confiteri?* |
| | Justin, *Dialogue* 78 (ANF English); Cyril of Alexandria, *In XII prophetas*, on Hab 3:2, and *In Joannem* V, on Jn 8:39-41 (Greek and English) | D | Two Fathers in passing. Justin: Joseph supposed her with child by fornication. Cyril: he once thought the Virgin corrupted, *διεφθάρθαι*; he did not know at first the manner of the dispensation. |
| | Eusebius, *Quaestiones ad Stephanum* 1 (PG 22, Greek and English) | C | Joseph, being just, was held worthy of the Holy Spirit to understand the conception; *συνεὶς καὶ καταπλαγεὶς ἐβουλήθη λάθρα ἀπολῦσαι αὐτήν*, judging what had happened too great for a common life with him. He argues against suspicion: a just man would not have hidden a crime. |
| | *In sanctam Christi generationem* 4, under Basil's name (PG 31:1464-1465, Greek page images) | C | *Ἀμφότερα εὗρεν ὁ Ἰωσὴφ, καὶ τὴν κύησιν, καὶ τὴν αἰτίαν, ὅτι ἐκ Πνεύματος ἁγίου*; so he feared to be called the husband of such a woman. *Fear not* shows that he was not angry with her and did not abhor her (*οὐκ ἠγανάκτει, οὐδὲ ἐβδελύσσετο*), but feared her as filled with the Holy Spirit: the opposite of Chrysostom's inference from the same words. Being just, he *ἔτυχε τῆς ἀποκαλύψεως τῶν μυστηρίων*; and he is told not to suppose that he would be veiling the sin under unseemly suspicions (*ὑπονοίαις ἀτόποις*), for, as Eusebius also argues, a just man does not hide offences in silence. Migne prints it among the works its editor held falsely ascribed. |
| | Aquinas, *Super Matthaeum* 1, lectiones 4 and 5 (reportatio; web text) | D | He opens *Hic est duplex sanctorum sententia, Ambrosii videlicet, et Augustini*, and does not come back to Ambrose. Augustine: Joseph suspected adultery, and was just for all that. Jerome and Origen: he had no such suspicion, for he knew her chastity and had read that a virgin should conceive, and *indignum reputans se* he wished to withdraw. A further view, *secundum aliorum sententiam*: not knowing how it would end, he acted so as not to be held guilty if he concealed it and kept her. He settles for none. On v. 21 he argues that to remit sins belongs to God alone. He sets Rabanus, whom the *Catena* gives for the second view, in answer to a difficulty of the first. |
| | Augustine, *Sermo* 82, on fraternal correction (PL 38:510-511, OCR) | D | As in *Sermo* 51: suspicion of adultery was all that was left to him, he alone knew it, *voluit prodesse peccanti, non punire peccantem*. |
| | Augustine, *De consensu evangelistarum* II.14-17 (CSEL 43) | C | Fits Matthew's order to Luke's; he does not say here what Joseph thought. |
| | Cornelius a Lapide, *In Matt.* 1:18-21 (Latin) | C | Lists the parties on v. 19; his own view is that Joseph was perplexed, sure of her holiness, and thought himself unworthy. |
| | Chrysostom, *Hom. in Matt.* 5 (Field, Greek) | D | **On vv. 22-25, after the lesson.** The angel refers Joseph, a just man who studied the prophets, to Isaiah. On v. 24: *Εἶδες ὑπακοὴν*, "Do you see his obedience?"; when he suspected something unseemly he could not bear to keep the Virgin, and when freed from the suspicion he did not send her away, *ἀλλὰ καὶ κατέχει, καὶ διακονεῖται τῇ οἰκονομίᾳ πάσῃ*. |
| | Bernard, *Super Missus est* II.13-16 (PL 183) | D | II.13: just because he would neither consent to a proven guilt nor condemn proven innocence. II.14, *non meam, sed Patrum sententiam*: Joseph wished to withdraw as Peter said *Exi a me* and the centurion *non sum dignus*, from reverence: he saw in her a sure sign of God's presence, *et quia mysterium penetrare non poterat, volebat dimittere eam*; *occulte*, so as neither to lie nor to defame an innocent woman, for people would not have believed *quod de illius puritate comprobaverat*: Joseph was sure of her purity. II.15: if, as others hold, he doubted *ut homo*, his doubt was needed for the oracle to certify. II.16: *Joseph … augmentum*; *filius David … non tantum carne, sed fide*. He sets Joseph beside the patriarch sold into Egypt, who kept grain for the people as this one *panem vivum e cœlo servandum accepit tam sibi quam toti mundo*. |
| | Augustine, *Sermo* 51.6.9-7.10 (PL 38:338, page image) | D | *Quia enim de se gravidam non esse sciebat, jam velut consequenter adulteram existimabat … Turbatur quidem maritus, sed non sævit justus.* He would neither keep nor punish one he thought an adulteress: *ergo non carnaliter diligit … ergo misericorditer parcit … Merito plane testis electus est virginitatis uxoris. Qui ergo humana infirmitate turbabatur, divina auctoritate firmatus est.* §10: *Jesum hebræa lingua, latine interpretari Salvatorem*. |
| | Bernard, *Super Missus est* III.11 (PL 183:76-77) | D | On Mt 1:21: two earlier men named Jesus led the people, one out of Babylon and one into the promised land, but did they save them from their sins? *Is autem noster Jesus et a peccatis salvat populum suum, et introduxit in terram viventium.* Whether one is of *his people* is known by doing what Jesus says: *Fac quæ dicit Jesus; et computabit te in populo suo*. |
| | Ambrose, *De mysteriis* 53 (PL 16) | D | *Liquet igitur quod præter naturæ ordinem Virgo generavit. Et hoc quod conficimus corpus, ex Virgine est*: the body born of the Virgin is the body of the sacrament. His own join of the virgin birth and the altar, in a baptismal catechesis, not on this Mass. |
| | Bernard, Sermo III §10 (PL 183:99, page image) | C | *cognovit et Joseph non minus testis, quam custos tantæ virginitatis*. |
| | Aquinas, *Catena aurea* in Mt 1:19, 21 (Oxford English) | C | Gathers Chrysostom, Pseudo-Augustine, Ambrose, Jerome, Augustine, Rabanus, Origen and the Gloss on v. 19; they fall under three positions (merciful dismissal of a suspected wife; testimony to her known chastity; reverent withdrawal). It reports Rabanus for the second: Joseph saw with child one *whom he knew to be chaste*, and having read "Behold, a virgin shall conceive" *did not doubt that this prophecy should be fulfilled in her*. Rabanus's own commentary was not read (none is held). Used as a map only; the positions are carried from the authors read directly. |
| | Honorius III.103 | L | *Evangelium et Offertorium instantem nativitatem canit*. |
| | Rupert III.13 (PL 170:70, checked passage) | L | He joins the Introit to the Epistle and Gospel himself: *palam est, quod eis introitus supradictus conveniat*, because both attest by what gate of heaven the Lord rained the manna, *scilicet per Virginem*, and he quotes the angel, *Quod enim ex ea natum est, de Spiritu sancto est, pariet autem filium*. |
| | Sicard V.5; Durandus VI.12 | L | The Gospel shows of whom he was born (Sicard), or that he was born (Durandus); *hodie namque Mariæ desponsatio legitur, ut sciatur quod alii fuerit desponsata, scilicet Joseph; et ab alio fecundata, scilicet a Spiritu Sancto* (Sicard; Durandus nearly the same). |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: the Gospel is read today because the angel names Jesus, who saves from sins. Schuster (pp. 358-359): commentators teach "that Joseph was fully convinced of the stainless purity of Mary, and therefore would not denounce her", though he had not penetrated the mystery; "but at the same time he was so humble that he deemed himself unworthy". In giving the name Jesus he gives "all that the name implies—the carrying out of the whole plan of redemption". |
| Offertory: Ps 23:7 (*Tollite*) | Augustine, *En. in Ps.* 23 §§7 and 9 (Migne Latin) | D | *Tollite portas principes vestri: quicumque principatum in hominibus quæritis, auferte … aditus … cupiditatis et timoris … introibit rex, in quo sine superbia gloriemur; qui superatis portis mortalitatis …*: the King who enters the heart is the one who has already passed the gates of death and had heaven opened to him, so this is no Nativity sense. At v. 9 (*hinc jam pergatur in cœlum*) he calls on the heavenly princes, but the gates are those *quas habetis in animis hominum qui adorant militiam cœli*, to be raised as gates of justice, charity and chastity; the King goes in *ut ad dexteram Patris interpellet pro nobis*. |
| | Gregory of Nyssa, *In ascensionem Christi* (PG 46:693, page image) | D | Two entrances. The powers escort the Master *ἐπὶ τὴν κάθοδον* and bid the angels about the earth, *τῶν τὴν ἀνθρωπίνην ζωὴν πεπιστευμένων*, to raise the entrances: *Ἄρατε πύλας*. He fits himself to whoever receives him: he becomes not only man among men but, coming among angels, brings himself down to their nature, *πρὸς τὴν ἐκείνων φύσιν ἑαυτὸν συγκατάγει*; **therefore** (*διὰ τοῦτο*) the gatekeepers need someone to point him out. He is named *mighty in battle*, *τὸν μέλλοντα* to grapple with the captor of human nature. **Again** (*Πάλιν*), when the mystery of the death is accomplished and the cross stands as trophy, *ἀντιμεταλαμβάνουσι τὴν προπομπὴν οἱ ἡμέτεροι φύλακες*: our own guardians take over the escort and bid the gates above be opened. Those above do not know him, for he wears the soiled robe of our life; he is answered to be *Lord of the powers* (v. 10). See section 8.5 for the sense of *κάθοδος*. |
| | Ambrose, *De mysteriis* 36 (PL 16); Athanasius, *Ad Marcellinum* 8 (PG 27, Greek) | D | The ascension: the powers doubt, seeing flesh go up into heaven (Ambrose); the psalm foretells his bodily ascent into heaven (Athanasius). |
| | Bellarmine, *In Ps.* 23, expl. 7 (Vivès 1874) | D | The gates of heaven opened to Christ, the one found worthy to go up. In expl. 1 he takes the psalm's purpose to be that Christ, and few besides, will enter the Lord's heavenly house; vv. 1-2 come first so that no one may think the rest of mankind not God's. |
| | Aquinas, *Super Psalmos* 23 (Reportatio; web text) | D | The gates are what kept the world from worshipping God, rulers' laws of idolatry and old custom; let them be taken away, *et tunc ille qui est rex gloriae, introibit in mundum per fidem et charitatem, et cultum*. Or they are the bad gates and the good in men's hearts. The Gloss, he adds, has Christ enter hell and then heaven. |
| | Ambrosiaster, *QVNT* 111 (CSEL 50) | C | The gates are the devil's, idolatry and unbelief, to be taken away so that Christ may enter by faith. |
| | Theodoret, *In Ps.* 23:7-10 (PG 80, Greek) | C | The angels' question and answer at the gates proclaim the ascension, when human nature first entered heaven; *Κύριος κραταιὸς … ἐν πολέμῳ*: he destroyed the devil's tyranny. |
| | Rupert III.13 (PL 170:69, page image) | L | The Offertory is from the same psalm as the Introit verse, *cum versibus suis*. The faithful prepare for the King who comes, *tollentes, sicut in offertorio cantamus, portas suas, portas mortis, id est vitia, vel elevantes portas justitiæ, virtutes, ut introeat rex gloriæ Dominus virtutum, ad debellandum fortem armatum*: an entry to fight, as in Gregory; the psalm's matter for him is the victory of the resurrection. |
| | Honorius III.103 | L | *Evangelium et Offertorium instantem nativitatem canit*: he refers the Offertory outright to the birth, without expounding its words. |
| | Sicard V.5; Durandus VI.12 | L | The Offertory, with the Introit's psalm, shows *quantus sit*. |
| | Schuster, pp. 356-360 | L | The gates of eternity, closed since the first sin, open for the Saviour's triumphal entry; with Heb 9 he enters the sanctuary and brings believers after him. Yet glory is bound to humiliation, so the exaltation of redeemed humanity begins when its leader abases himself and puts on our nature: his own bridge from the ascension to this day. |
| Secret | (no Father expounds the prayer) | | |
| | Schuster, pp. 356-360 | L | We anticipate by prayer his birth on earth, to receive our reward in heaven; he is born "not certainly for himself … but for thee, that thou mayest be born again to heaven". Guéranger prints the Secret without comment. |
| Communion: Isa 40:5 (Septuagint form, *salutare Dei nostri*) | Jerome, *In Is.* XI on 40:3-5 (PL 24) | D | Sets the Hebrew *et videbit omnis caro pariter quod os Domini locutum est* beside the Seventy's *et videbit omnis caro salutare Dei*; his own paraphrase has the chant's very phrase, *gloria Domini et salutare Dei nostri, non prædicetur in Jerusalem, sed in solitudine Ecclesiæ* (PL 24, 1845 printing, cols. 401-402, page image); the glory appeared when the Lord was baptised in the Jordan, and when it had appeared *cuncta repente mutata sunt, et via Domini præparata*. What John cried then, the Churches' teachers still cry to their hearers: *sed usque hodie in deserto gentilium, Ecclesiarum clamant magistri: ut rectas faciamus vias et semitas in cordibus nostris Deo, impleamurque virtutibus, et inclinemur humilitate; prava mutemus in recta, aspera vertamus in mollia: et sic gloriam Domini et salutare Dei videre mereamur*. An exhortation, not a prayer: the ways are to be made straight in the heart, *and so* we may deserve to see. |
| | Eusebius, *In Is.* 40.2 (registered English) | C | Fulfilled to the letter when John preached and the glory was seen at the baptism; the desert is the nations; *flesh* is all people, having no share in the Spirit. |
| | Cyril of Alexandria, *In Is.* III.4.19-20 (PG 70, Greek) | D | *Ὄψεται πᾶσα σὰρξ τὸ σωτήριον τοῦ Θεοῦ, ὅτι Κύριος ἐλάλησε*; the glory is the only-begotten Word, known when, made man, he showed himself the Father's equal by his works; *τὸ σωτήριον τοῦ θεοῦ, δῆλον δὲ ὅτι τοῦ Πατρός. Σωτῆρα γὰρ ἡμῖν καὶ Λυτρωτὴν πέπομφεν ἐξ οὐρανοῦ τὸν Υἱόν*; as to the Saviour's purpose, the grace extends to all flesh, that is, to all men, even if some have no share in it. He takes the levelled way as the Saviour's own work when he became man and did away with sin in the flesh (*κατήργηκε τὴν ἁμαρτίαν ἐν τῇ σαρκὶ*), where Jerome lays it on the hearers. |
| | Cornelius a Lapide, *In Is.* 40:5 | C | *Unde S. Lucas, cap. III, 6, clare explicat dicens: "Videbit omnis caro salutare Dei," id est salvatorem Christum*. The glory is Christ's glorious manhood and the deity in it. |
| | Aquinas, *Super Isaiam* 40 (web text) | D | The glory is the Son, who will show himself to all; or it is the day of judgment. |
| | Honorius III.103 | L | *Communio autem secundum Christi adventum promit: Revelabitur gloria Domini*. |
| | Rupert III.13; Sicard V.5; Durandus VI.12 | L | Rupert ends the Introit's *mane* with it: we shall see his glory, *et ut in communione canimus, revelabitur gloria Domini* (Migne misprints *revelatibur*). Sicard and Durandus: *Idem … patet* in it, the same as in the Introit, the Gradual and the Alleluia: he was born to save his people, today in hope, in the morning in fact. |
| | Guéranger, pp. 532-544; Schuster, pp. 356-360 | L | Guéranger: during the Communion the Church rejoices to receive in the Eucharist him whose flesh purifies and nourishes ours, and waits a little longer. Schuster: Isaias announces for the last time in Advent the Messiah's approach; not Judea only but all mankind shall see the Saviour clothed in flesh. |
| Postcommunion | (no Father expounds the prayer) | | |
| | Bernard, Sermo III §5 (PL 183:96, page image) | C | *Hic jam respirare incipit a tribulatione malorum et dolore*: the penitent soul, having learned that the Lord comes, begins to breathe. The prayer's verb, in the sermon on the Introit; he does not cite the prayer. |
| | Schuster, pp. 356-360 | L | *Respirare*: mankind under sin implores "a short breathing-space"; the Eucharistic mystery already joins it to the Incarnate Word. |

### 4.1 The appointed passages in their biblical context

Read in the tracked Clementine and Douay chapters, at the extents research/context.md
sets: Exod 16; Ps 23; Ps 79; Rom 1:1-17; Mt 1:1-25 with Lk 1:26-38; Isa 40:1-11. What follows is what the
text says. An explanation taken from a commentator is credited; a remark that is the editor's is marked.

- **Exod 16:6-7 (Introit, Gradual).** *Before:* a month out of Egypt, all Israel murmurs against Moses and
  Aaron and wishes it had died beside the fleshpots (vv. 2-3); God tells Moses that he will rain bread from
  heaven, "that I may prove them whether they will walk in my law, or not" (v. 4). *The words:* Moses and Aaron
  speak, to all the children of Israel. In the evening they shall know that it was **the Lord** who brought them
  out, and not Moses and Aaron ("as for us, what are we?"); in the morning they shall see his glory, "**for he
  hath heard your murmuring** against the Lord". *After:* v. 8 repeats the pair and the reason, with flesh in
  the evening and bread in the morning; as Aaron speaks they look toward the wilderness, "and behold the glory of
  the Lord appeared in a cloud" (v. 10); God says that when they have eaten they shall know "that I am the Lord
  your God" (v. 12); quails come, then the manna, and they do not know what it is (vv. 13-15).
  *Is the glory the manna?* The text does not say so. The parallel with vv. 8 and 12 points to the gift of
  bread; v. 10 shows the glory in a cloud before any gift has come. Cornelius (on v. 6) joins them: by
  the manna they will acknowledge God's glory, *id est, gloriosam potentiam et providentiam*. That is his
  explanation. *What the chant drops:* the murmuring, and with it the reason; and the knowledge of
  a deliverance already given becomes knowledge of a coming. (**Editorial:** in Exodus too the promise is
  made to people who had not earned it.)
- **Ps 23:1 and 7 (Introit verse, Offertory).** The psalm moves in three steps, and the Mass sings the first and
  third. The earth and all who dwell in it are the Lord's, for he founded it (vv. 1-2). Who then shall go up into
  his mountain and stand in his holy place? The innocent in hands and clean of heart; he shall have a
  blessing, "and mercy from God his Saviour", *a Deo salutari suo*; such are they that seek the face of the God
  of Jacob (vv. 3-6). Then the gates are called on to rise for the King of glory, twice, and twice the question is asked who
  he is: the Lord mighty in battle, the Lord of hosts (vv. 7-10). No occasion is told, and the speakers are not named.
  Bellarmine ties the steps together: the psalm asks who may enter, and v. 7 foretells the one found
  worthy. (**Editorial:** the unsung middle asks of men a clean heart before it announces the King, which is close to
  Augustine's sense of v. 7.)
- **Ps 79:2-3 (Gradual verse).** A people under God's anger prays to its shepherd, who sits upon the cherubim.
  The verse the chant breaks off goes on, "Stir up thy might, and come to save us", and the refrain asks for the
  sight of him: "shew us thy face, and we shall be saved" (vv. 4, 8, 20). The occasion is distress: bread of
  tears, the scorn of neighbours (vv. 5-7); the vine God brought out of Egypt and planted, which filled the
  land, now has its hedge broken down, and passers-by pluck it and the boar lays it waste (vv. 9-14). "Look down
  from heaven, and see, and visit this vineyard", and "the son of man whom thou hast confirmed for thyself" (vv.
  15-18). The enemy is not named; the *Expositiones* and Eusebius name the Assyrians, and Eusebius the
  Babylonians also. Augustine takes the whole as *de adventu Domini … et de vinea ejus*. So *appare* in the
  literal sense asks for favour that rescues, not for a spectacle. (Eusebius and Hesychius read the unsung words
  *veni, ut salvos facias nos* of Christ's coming. **Editorial:** they ask for what the respond promises,
  *veniet Dominus, et salvabit nos*; and both psalm and Exodus speak of the bringing out of Egypt in lines the
  chant leaves out.)
- **Rom 1:1-6 (Epistle).** Paul, who has not yet come to them, introduces himself to the Christians of Rome. The sentence is his greeting and is
  not finished at v. 6: v. 7 names those addressed, "all that are at Rome, the beloved of God". It says
  what his gospel is before he gives thanks for their faith (v. 8) and tells his wish to visit them (vv. 10-15).
  The gospel "concerning his Son" (v. 3) is then called "the power of God unto salvation to every one that believeth"
  (v. 16). Grace and apostleship are given "for obedience to the faith, in all nations" (v. 5), and "you also" (v. 6)
  counts the hearers among those nations.
- **Mt 1:18-21 (Gospel).** *Before:* the genealogy of "Jesus Christ, the son of David, the son of Abraham" says
  of each man that he *begot*, until Joseph, "the husband of Mary, of whom was born Jesus" (v. 16). Vv. 18-21
  explain that break; the clause that says so, "Now the generation of Christ was in this wise", the Missal
  omits. Hence the angel's "Joseph, son of David". *After:* **vv. 22-23**, "all this was done that it might be
  fulfilled", Isa 7:14 and the name Emmanuel, "God with us": the verses that several writers above go on to
  (Jerome; Irenaeus and Chrysostom, who give them to the angel; Bede, and Rabanus as the *Catena* reports him,
  have Joseph know the prophecy beforehand). **V. 24**, Joseph rises and does "as the angel of the Lord had
  commanded him"; v. 25, he names the child Jesus. So the lesson ends on the command and the promise. Joseph's
  obedience, the naming and the birth all lie beyond it, and a guide that speaks of them must say that it is
  going past the Gospel read.
- **Lk 1:26-38 (parallel).** Gabriel's word comes to Mary before the conception; Matthew's angel comes to Joseph
  after it. Common to both: Joseph of David's house, "fear not", the Holy Ghost, and the command to name the
  child Jesus. Luke gives the child David's throne and a kingdom without end, and says "the Son of God"; only
  Matthew says why the name is Jesus.
- **Isa 40:5 (Communion).** God bids his people be comforted: Jerusalem's "evil is come to an end, her iniquity
  is forgiven" (vv. 1-2). A voice cries to prepare the Lord's way in the desert (vv. 3-4), and **then** the
  glory is revealed; the Hebrew form gives as its ground "that the mouth of the Lord hath spoken". *After:* the
  flesh that shall see is grass, and "the word of our Lord endureth for ever" (vv. 6-8); a herald is to tell the
  cities of Juda, "Behold your God", who comes with strength, his reward with him, and feeds his flock like a
  shepherd (vv. 9-11). So the sight follows on comfort and a way made ready, which is the order Jerome keeps for
  his hearers. Lk 3:3-6 quotes the verse of John's preaching of penance; Isa 52:10 has *salutare Dei nostri*
  where God bares his arm before all nations.
- **Resemblances only.** Isa 35 has *videbunt gloriam Domini* (v. 2) as well as *Deus ipse veniet, et salvabit
  vos* (v. 4), and so is closer to the chant than v. 4 by itself; Isa 33:22 has *ipse salvabit nos*. No witness read derives
  the chant from either, and neither is made a locus; Aquinas cites Isa 35:4 beside Isa 40:9, not of the chant.

## 5. Witness register (standing)

From `src/sources/inventories/author-standing-v1.toml`:

- Fathers: Irenaeus, Augustine, Jerome, Ambrose, Hilary, Athanasius, John Chrysostom, Cyril of Alexandria,
  Gregory of Nyssa, Justin, Peter Chrysologus, and Bede (also a Doctor). Doctors: Bernard of Clairvaux, Thomas
  Aquinas, Robert Bellarmine. Saint: Rabanus Maurus. Blessed: Ildefonso Schuster. Servant of God: Prosper
  Guéranger.
- Ecclesiastical writers: Ambrosiaster, Eusebius of Caesarea, Hesychius, Rupert of Deutz, Honorius Augustodunensis, Sicard of Cremona, William
  Durandus, John Beleth, Cornelius a Lapide, Denis the Carthusian, Nicholas of Lyra.
- The *Expositiones in Psalmos* are printed under Athanasius's name, but their authorship is disputed.
  They are cited as *under his name*, are context only, and carry nothing. The sermon *In sanctam Christi
  generationem* is treated in the same way: Migne prints it, under Basil's name, in an appendix of works its editor held
  falsely ascribed.
- Censured: Theodoret (Constantinople II, 553, for his writings against Cyril and Ephesus; his
  psalm and Pauline exegesis is used here as context only, and he carries nothing); Origen
  (Alexandria 231-232, 400; Constantinople 543): his held pieces on Ps 23, Ps 79, Mt 1:18 and Rom 1 were
  read, and none is used; his view of Joseph is known by report only, from the *Catena* and Aquinas; Didymus the Blind
  (Constantinople II as implemented in 553, for Origenist errors): his fragment on Ps 23 was read and
  is used for nothing; Amalarius (Quierzy 838): searched,
  with nothing found on this Mass (section 10).
- Peter Damian and Peter of Celle have no row, and neither is used (section 10).

Only Fathers and Doctors carry readings (research/interpretations.md). Rupert, Honorius, Sicard,
Durandus, Guéranger and Schuster are liturgical commentators and support only.

## 6. Commentators on this Mass

Element-by-element comparison of what each commentator's Mass contains and says. "Same" means
the commentator names the 1962 element; "—" means he does not mention it; "printed, no comment" is said of
Guéranger, who gives the whole Mass.

| Element (1962) | Rupert III.13 | Honorius III.103 | Sicard V.5 | Durandus VI.12 | Guéranger | Schuster |
| --- | --- | --- | --- | --- | --- | --- |
| Introit *Hodie scietis* | same; *parva mutatione* from Exodus | same | same; *parva mutatione* (said of the Invitatory) | same; taken over from Exodus 16 (said of the Invitatory) | same; expounded as the Invitatory, printed in the Mass without comment | same |
| Introit psalm Ps 23 | fits the day *per omnia*; *prima sabbati*, resurrection | — | *quantus sit* | *quantus sit* | printed, no comment | — |
| Collect | — | cited | the proper collect also at Vespers | — | Judge | two manifestations |
| Lessons | Epistle of David's seed | **two lessons**, prophet and Apostle | Epistle and Gospel | some churches prefix *Propter Sion* | Epistle | Epistle |
| Gradual and verse Ps 79 | for Jews and Gentiles | Christ's nativity promised, seen *in supremo mane* | the dispersed Jews | the dispersed Jews | printed, no comment | parousia |
| Alleluia *Crastina* | — | not on vigils except Sunday | same; born to save and to blot out iniquity; some have *Ave Maria* | as Sicard | printed for a Sunday, no comment | on Sundays; the expiation of sin begins |
| Gospel Mt 1:18-21 | manna through the gate, Mary | the imminent nativity | the betrothal | the betrothal | the Name | Mary's purity known; Joseph's humility; the Name |
| Offertory *Tollite* | vices and virtues; the King comes to fight | the imminent nativity | *quantus sit* | *quantus sit* | printed, no comment | the gates of eternity; glory by way of abasement |
| Secret | — | — | — | — | printed, no comment | yes |
| Communion *Revelabitur* | joined to the Introit | the second coming | *idem*: the same as the Introit | *idem*; called *postcommunio* | Eucharistic | all mankind sees |
| Postcommunion | — | — | — | — | printed, no comment | breathing-space |

Material differences: Honorius's use read two lessons, a prophecy before the Epistle, and Durandus reports that
some churches prefixed *Propter Sion* (Isa 62); the 1962 Mass has the Epistle alone. Sicard and Durandus report
a variant Alleluia *Ave Maria*. Each commentator's Mass otherwise contains the 1962 chants and lessons he names.
Bernard's Vigil sermons are a seventh, homiletic reception witness: Sermo III expounds the Introit and Gradual
words, except *et salvabit nos*, which it never quotes. The other five were located in the PL 183 optical text,
outside the columns bound here: II, V and VI expound Office texts (*O Juda et Jerusalem*, *Sanctificamini*) and
IV a medicinal image. Of these the end of Sermo II (§8, bindings 113 and 121) was read on the page image and is
used: in sections 4 and 8.4 and in reading 1. Bede's homily *In vigilia Nativitatis Domini* (I.5) is an eighth
witness: it expounds this Mass's Gospel for this day, and none of the chants.

## 7. Textual difficulties

1. **The Introit's wording (Exod 16:6-7).** Section 8.1.
2. **Ps 79:2 *appare*.** The chant and Augustine's psalm text read *appare*; the Clementine *manifestare*.
   Augustine's *appare* agrees with the chant, but his text of the lines before it does not: he reads *Qui
   pascis Israel, intende … qui deducis velut oves Joseph* (*Enarratio* 79.2; *tanquam oves Joseph* in *Sermo*
   46.23), where the chant and the Clementine have *Qui regis* and *velut ovem*. *Quia non apparebas* is his
   gloss. The chant ends before *Excita potentiam tuam*, which Augustine reads of the crucified.
3. **Rom 1:4 *prædestinatus*.** Section 8.6.
4. **Mt 1:19 *iustus*.** Section 8.2.
5. **Isa 40:5 in the Communion.** Section 8.3.
6. **Rom 1:6 *Domini nostri*.** The Missal's addition, carried by 1862 and 1962; Lasance's English
   does not render it, nor does the Douay, which follows the Vulgate (propers/verified.md).

## 8. Material disagreements

### 8.1 Where the Introit's words come from

The printed citation is *Exodi 16, 6 et 7*. The words common to the Clementine are *scietis … et mane videbitis
gloriam*. On the source, Rupert and Sicard say that the text is taken from Exodus *parva mutatione*; Durandus,
that it *est transumptum de Exod. 16*, from the place where it is said *Vespere scietis*. Bernard, whose sermon
is headed with the reference to Exodus in Migne, says what the change is worth: the Church *verba vel alterat
vel alternat*, and her arrangement is the stronger. Durandus's remark that one part *non est sumpta de aliquo
libro* is about another text, the night Office's responsory *Sanctificamini*, and not about the Introit. The
wording *veniet … et salvabit* resembles Isa 35:4 (*Deus ipse veniet, et salvabit vos*; section 4.1), but no
witness read here names that verse for the chant, and the chronology and the guide keep Exodus alone as the
locus, as printed. The Mount Melleray translator (1921) notes under the Third Sermon's text (printed p. 328,
page image) that it "seems to be only an adaptation of Exodus xvi. 6-7", that the Vulgate there reads "In the
evening you shall know …", and that "the text as given by St. Bernard is found also in the Introit of the Mass
of Christmas Eve, and in the office for the day". That is a modern translator's note, not an eligible author's,
and it agrees with the citation as printed. The guide should say that the chant adapts Exodus 16, as these
commentators do, and may give Bernard's account of why the change is no loss. It must not report a dispute about
the source: none was found.

### 8.2 Why Joseph, being just, would put Mary away (Mt 1:19)

The answers found fall into three positions, each held by a Father or Doctor read at his own locus. The names
are those the search in section 3 brought up; others may hold the same.

- **Suspicion, mastered by mercy.** Chrysostom: Joseph thought her guilty (*μὴ φοβηθῇς* shows he
  feared to keep an adulteress) and, being just in the wide sense, good and gentle, he remitted
  both the penalty and the shame. Augustine (*Sermones* 51 and 82) says it most plainly: Joseph knew that the child
  was not his and took her for an adulteress; troubled as a husband, he did not rage, being just. He would not keep
  her, so his was no carnal love; he would not punish her, so he spared in mercy; and one troubled by
  human weakness was made firm by divine authority. Justin and Cyril of Alexandria say in passing that he suspected her.
  Bernard II.15 grants this as others' view and answers it. Ambrose, on this verse, speaks in general of what a just man
  must do *qui probrum coniugis deprehenderit*, and says elsewhere that Joseph saw her with child whom he had
  not known (II.4), but also that he could have avenged the wrong had he not acknowledged the mystery
  (II.2); he does not say what Joseph concluded.
- **He knew that she was innocent, and not how the child had been conceived.** Held by these Fathers, each with
  his own reason for the plan to withdraw. Jerome: knowing her chastity and wondering at what had happened, he
  hid in silence the mystery he did not know, and that silence is testimony to Mary. **Bede, preaching for this
  Vigil**: he knew that no man had touched her, had read in Isaiah that a virgin of David's house should
  conceive, and did not disbelieve that it was fulfilled in her; so he thought it best neither to betray the
  matter nor to take her as his wife, but quietly to give up the marriage and leave her betrothed as she was.
  Peter Chrysologus: he was himself the witness of her innocence, and could neither publish what had happened
  nor keep it in. The *Catena* reports Bede's view, with the reason from Isaiah, as Rabanus Maurus's, whose own
  text was not read.
- **Reverence and unworthiness.** Bernard II.14, giving it as *Patrum sententiam*: like Peter and the centurion,
  Joseph judged himself unworthy of such nearness. Bernard has him sure of her purity (*quod de illius puritate
  comprobaverat*) and unable to penetrate the mystery. In support, two writers go further, each in his own way.
  Eusebius has Joseph, being just, counted worthy of the divine Spirit to understand the conception, and resolve
  to send her away because what had been done was too great for a common life with him. The sermon under Basil's
  name says that he found both the pregnancy and its cause, that it was of the Holy Spirit, and feared to be
  called the husband of such a woman; it does not say that he knew this by the Spirit. Both argue that a just
  man would not have hidden a crime. Schuster reports both together, that Joseph was convinced of her purity and
  thought himself unworthy. The *Catena* and Aquinas attribute the view to Origen, a censured writer, who is not
  cited for it.

The second and third positions agree that Joseph knew Mary to be innocent, and part over why he then meant to
withdraw. Aquinas counts them as one: he announces two opinions of the saints, *Ambrosii videlicet, et
Augustini*, sets out Augustine's, and gives the other under the names of Jerome and Origen, with both the
prophecy and the unworthiness; what he took Ambrose to hold he does not say. He adds a view of others, that
Joseph did not know how it would end and wished not to be held guilty of concealing it. This record keeps the
second and third apart, because Jerome, Bede and Chrysologus do not speak of unworthiness in the passages read;
the division into three is the editor's. The same words, *fear not*, are taken in different ways: Chrysostom
hears in them a fear of keeping an adulteress, Chrysologus a kind man's fear for her life, the sermon under
Basil's name a fear of one filled with the Holy Spirit.

**Hilary belongs to none of them.** He says that Joseph, being just, did not want her judged by the
law, and that he is taken as witness of the conception, but not what Joseph believed. The sentence of
Ambrose that Joseph could not violate the temple of the Spirit is said on v. 25, of what followed, and
is no answer to v. 19. Reading 2 (research/interpretations.md) presents the three and does not settle them.

### 8.3 The Communion's *salutare Dei nostri*

The chant follows the Septuagint form of Isa 40:5 (*τὸ σωτήριον τοῦ θεοῦ*), which Jerome reports
beside the Hebrew and Cyril expounds, and which Luke 3:6 quotes; the Clementine Isa 40:5 follows
the Hebrew. These are one verse in two forms, not two loci: Jerome and Cyril expound the
Septuagint words as Isa 40:5 itself. *Nostri* is in neither biblical form of Isa 40:5 nor in Luke 3:6.
It is, however, in Jerome's own running paraphrase of these verses, *gloria Domini et salutare Dei
nostri*, where he has just repeated *semitæ Dei nostri* from v. 3: so the chant's full phrase is
found in a Father on this very verse. That shows the wording was natural here; it does not show that
the chant took it from him, and no witness says so. *Salutare Dei nostri* is also the wording of Isa
52:10 and Ps 97:3, and no witness read here says that the
Communion borrows from either. The chronology keeps the printed locus Isa 40:5 (section 9); the
calendar's appointment, Isa 40:5 alone, is right as it stands: the chant has one scriptural locus in
its Septuagint form, and Luke 3:6 is a quotation of that verse, not a second source (section 11).

### 8.4 What *hodie* and *mane* name

Two questions lie in the clause: which coming *veniet* names, and where the morning falls.

**Which coming.** The witnesses differ, and Bernard uses the word of more than one coming:

- **Bernard** first sets the healer's coming under the words (III §1: *veniet medicus ad ægrotos*, who comes to take away
  our sins). When he asks what the assembly is to *know*, he means the Judge, whose hour is hidden (§3). At §5 the soul
  fears the Judge and hopes in the Saviour, and at §6 the coming of the Only-begotten teaches that he will come.
- **Rupert**: the living bread has come down, as we know and believe, though the Church sings as one awaiting the birth (III.13); on the
  same words in the night Office he takes the birth as the help that comes (III.12). **Sicard**: the Word made flesh; the
  living bread. **Durandus**: the living bread.
- **Honorius** joins the clause to the Collect, which has both Redeemer and Judge.

**What changes.** If the coming is the Judge's, to know it today is to watch for an hour one does not know. If
it is the birth, or the bread from heaven, to know it is to believe in one who has come in the flesh. Bernard
does not say that the knowledge asked for is that Christmas is near; Guéranger comes close to it, on the
Invitatory: "We, too, are expecting our Manna, our Jesus, the Bread of life, who is to be born in Bethlehem". A
guide may bring Bernard's watchfulness to the eve of the feast, but that step is **Editorial**.

**Where the morning falls.** Bernard: the eternal day when death is swallowed up in victory (§2). Rupert: the
resurrection's glory, today being the present life of faith. Honorius: the future life. Sicard and Durandus, on
the Mass: today in hope through the sacraments of grace, in the morning the thing itself through the revelation
of glory. Rabanus (on Exod 16:12, not the chant): evening flesh and morning bread as the passion and the
resurrection. So the authors place the morning chiefly in the glory to come, and the guide must say so. But a
nearer morning is not foreign to them. What each gives is different:

- **Sicard**, on the chant: in the first of his three applications the *new morning* has already come with the
  Word made flesh, a new light of knowledge and the New Testament for those who believe. The second is said
  spiritually to those who were present at the Saviour's birth and worthy to receive the true manna. He does not
  spell out what their morning was, but of the witnesses to the chant itself this is the nearest to a morning
  that is the Nativity, and the guide may say so with his name, in support. The third he calls the truer
  (*verius*); in it the birth belongs to *hodie* and the morning to the resurrection.
- **Durandus**, on the chant: only that third application, which he does not rank. The literal morning, *vel
  mane ad literam*, he allows on the same words in **another text**, the verse of the night Office's responsory
  *Sanctificamini*.
- **Honorius**, on the Gradual: *Christi Nativitas promittitur, sed in supremo mane videndus dicitur*. The birth
  is promised in the chant; the morning he keeps for the end, by contrast with it.
- **Bernard**, on the Office's *cras* (Sermo II §8), prays for both the bright tomorrow of heaven and *hoc quoque proximo
  cras*, the feast about to dawn.

The guide may therefore set the two mornings side by side, naming Bernard for the pairing and saying that he makes it of the word
*tomorrow*. (The Alleluia's *Crastina die* means the next day.)

**First light.** Bernard's own image for the birth is a candle lit in the prison of the night (III §2). Sicard's is the sun of justice
on a new morning. Near to a dawn is Chrysostom's (*Hom. in Matt.* 4): as the sun, before its rays appear, lights
most of the world, so Christ, about to rise from the womb, shone on the whole world before he came forth. He says it on Mt 1:19, of the grace seen
in Joseph's conduct, and not on the chant or of an eternal day. To call the birth the *dawn* of the eternal day is still **Editorial**.

### 8.5 Which entrance Ps 23:7 names

The answers found in the witnesses of section 4:

- **The ascension, into heaven.** Athanasius, Ambrose, Bellarmine; the *Expositiones* under
  Athanasius's name; Theodoret (censured, context) and Eusebius.
- **Two entrances: first into the world, then into heaven.** Gregory of Nyssa.
- **The heart.** Augustine at v. 7: those who seek rule among men are to take away the entrances of desire and
  fear, and the entrances *renuntiationis sæculo et conversionis ad Deum* are to be raised. The King who comes
  in has already risen and opened heaven. At v. 9 the King goes up to plead for us at the Father's right hand,
  and the heavenly princes are called on; but the gates are still in human souls, held there by the powers that
  men worship, and are raised as gates of justice, charity and chastity. He is therefore not to be listed with
  those who take the gates for heaven's. Rupert, in the Vigil Mass itself, has the same direction (vices
  removed, virtues raised), for a King who comes to overcome the strong armed man. Aquinas gives it as a second
  sense, of the bad gates and the good.
- **The world, by faith.** Aquinas takes this for the literal sense: the psalm foretells that God would be worshipped in the
  whole world, and when idolatry's laws and old customs are taken away the King of glory *introibit in mundum per fidem et
  charitatem, et cultum*. Ambrosiaster, in support: the devil's gates taken away so that Christ may enter by faith. This is an entry into the
  world, but through belief in him and not at his birth.
- **Hell, then heaven.** The Gloss, as Aquinas reports it.

Honorius, without expounding the verse, says that the Offertory sings the *instantem nativitatem*.

*Κάθοδος* can mean a going down or a coming back, and translators differ. **The claim rests on the
Greek page image (PG 46:692-693), and on nothing else.** Neither
translation can be cited for it. Migne's facing Latin misreads the first entrance, *cum in cœlum
redeuntem Dominum ipsæ comitantes*. Richard McCambley's free English loses it: the prophet's sentence
becomes the Gospel's ("tells of that return"), and the powers proclaim "that the Lord has advanced to
his throne". The old German version of the Bibliothek der
Kirchenväter says only that the powers escort the Lord in solemn procession (read online,
2026-12-23). This record reads the descent, for reasons in Gregory's own text:

1. the gates of the first call are kept by angels *about the earth* who have charge of human life, and
   the gates of the second are *above* (*τὰς ὑπερκειμένας πύλας*);
2. he *brings himself down* (*συγκατάγει*) to the angels' nature on the way, which is why they do not
   know him;
3. the battle with the holder of death is still to come (*τὸν μέλλοντα*; Migne's own Latin, *qui
   pugnaturus erat*), and only after *Πάλιν* is the death accomplished;
4. at the second call the escort changes hands: *our* guardians take it over in turn
   (*ἀντιμεταλαμβάνουσι*) from the powers who brought him.

P. Sumpter's summary of E. Kähler's *Studien zum Te Deum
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
  explains how it can be said of the person (*ST* III.24.1; *Super Romanos* 1, lectio 3).

None of these positions makes Jesus become Son of God at the resurrection. What turns on the choice is what the
Epistle contributes: with Chrysostom, the signs by which the one coming is known; with Augustine, the grace by
which he is what he is. (**Editorial:** that this is the grace of v. 5, *by whom we have received grace*;
Augustine does not quote the verse there.) Augustine himself gives the birth *de Spiritu sancto et virgine
Maria* as the reason, so the join of this Epistle with this Gospel is his at the level of the texts, though he
does not speak of the Mass.

## 9. Chronology: the generated record inspected

On 23 December 2026 `proper-chronology record --check` and `annotations --presentation orientation-v4 --check`
reported the leaf's files current with the corpus. They had been generated the same day by `tools/tpt
proper-chronology record --write` and `annotations --presentation orientation-v4 --write`
(research/chronology.toml, chronology-annotations.tex, chronology-table.tex). No shared chronology file was
changed. Rows inspected, subject by subject:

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
- **Bernard in English.** The registered Washbourne 1909 *Sermons of St Bernard on Advent and Christmas*
  (`…ia-djvu-text-15cf4394`) contains Vigil Sermons I, IV and VI only; Sermo III, the one that expounds the
  Mass, is not in it. The registered Mount Melleray *St. Bernard's Sermons for the Seasons* I (Dublin 1921)
  prints all six Sermons for Christmas Eve, the Third from printed p. 328. Its §§1-7 and 10, and II §8, are
  verified passages (section 13); III §§8-9 were not read in English. Bernard is quoted from PL 183 (page
  image).
- **Augustine on Rom 1:4.** Read at *De praedestinatione sanctorum* 15.30-31 (sections
  4 and 8.6).
- **Aquinas on Romans 1.** The library holds *Super Romanos* 1, lectiones 1-4, as a restricted web text without
  a passage record. It was read, and agrees with *ST* III q. 24 a. 1 (section 4).
- **Durandus.** Lyon 1612 OCR searched for *scietis*, *crastina*, *vigil*: the Vigil chapter VI.12
  found at lines 2253-2300; nothing else on this Mass. Articles 1-3 are a verified passage (section 13).
- **A Nativity reading of Ps 23:7 before Gregory.** Not found in these witnesses, whether earlier or later than he: Augustine,
  Ambrose, Athanasius, Ambrosiaster, the *Expositiones*, Theodoret, Eusebius, Didymus, Origen's *Selecta*, Aquinas and Bellarmine.
  That is a statement about these witnesses only.
- **Anthony of Padua and Alphonsus Liguori.** A search of the held texts of Anthony's *Sermones* and of
  Alphonsus's *Incarnation, Birth and Infancy* for *Hodie scietis* and for the Vigil or Christmas Eve
  found no treatment of this Mass.
- **The Breviary.** The Vigil's Matins homily is Jerome on this Gospel (*Lib. I. Comment. in c. 1
  Matth.*; tracked checked text of the 1888 Pustet, read). Jerome is cited here from his own commentary.
- **Berno** (PL 142 lines 90370, 92668): read: both hits are chant lists in a tonary, not
  commentary. Nothing is drawn from them.
- **The Alleluia's resemblance to 4 Esdras 16:53.** The Latin of that verse was looked for and not
  found in the holdings or at four web addresses tried. The verse is not said in 2026; no claim is made.
- **Censured writers.** Origen's pieces, and Theodoret on Ps 79, are censured writers' and are used for nothing.
- **Commentators searched on this Mass, with nothing on its chants or lessons.** John Beleth, *Summa* 68 (PL 202, OCR), read: the
  Vigil has its own Mass and collect, said also at Vespers, and he lists the psalms of Vespers. Amalarius (PL 105) and Bernold's *Micrologus* (PL
  151), OCR searched for *scietis*, *crastina die* and the name of the Vigil: no treatment of this Mass came up. Peter of Celle, *Sermo* VII, for this
  Vigil on Mt 1:18 (PL 202, OCR), read: on the wonder of the Word made flesh of the Virgin and on degrees of chastity; he does not reach v. 19 or the
  chants, has no standing row, and is not used.
- **Leads not read, and why.** *Not held at these passages:* Peter Damian's sermon for the Vigil (known from
  Guéranger's quotation), Paschasius and Rabanus on Matthew 1, Origen's *Homilies on Exodus*, Denis, Lyra and
  Albert; Peter Lombard, Hugh of St Cher and Theophylact are held, but only on other psalms and other books.
  *Not consulted:* the critical text of Gregory of Nyssa (GNO IX).
- **No Father expounds the Collect, Secret or Postcommunion**, within the holdings read: the
  orations are found only in the liturgical commentators named in section 4.

## 11. Shared-record observations (reported, not repaired)

1. The registered 1862 PDF lacks printed p. 15 (PDF 101 is a stub). The ledger rows that rest the three orations
   on the 1862 text layer are confirmed on page images (propers/verified.md).
2. `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-vigil-nativity-lord-orations`
   names only the Secret and Postcommunion in its locus, though the Collect ledger row cites it.
3. `src/sources/calendars/roman-1962/propers.yaml` appoints the Communion at Isaiah 40:5 only. This
   stage judges that correct (section 8.3) and asks for no change.
4. `commentary-work-index formulary` joins no liturgical commentary locus to this Mass, though
   Rupert III.13, Honorius III.103, Sicard V.5 and Durandus VI.12 treat it; a `formulary-loci.yaml`
   row would let the tool find them.
5. Context.md's observation on the calendar-rubrics I-class commemoration ceiling against RG 30
   stands; nothing here bears on it, since no commemoration occurs in 2026.
6. *Closed:* the shared basis for Ps 79:3 names this Vigil.
7. `src/sources/commentary/work-aliases.yaml` groups *Homilies on the Gospels* under the author *Bede*, while
   `work.bede.homiliae-evangelii` names *Bede the Venerable*, and `review.same_authors` has no row that joins the two names.
   No edge for these homilies can validate until it does, so the passage of Homily I.5 stands without one (section 13).
8. `passage.gregory-of-nyssa.de-vita-moysis.2026-sophia-scriptura-pg44-greek.2-367` breaks off after *διὰ τῆς θαυματοποιΐας* and
   omits the two lines that PG 44:368 prints next across the page, from *ταύτης προπαιδευόμενοι* to *συνεξαλλάσσων τὴν δύναμιν*;
   the English made from it has a gap at the same place. The lines were read on the page image of the 1858 printing, registered as
   `artifact.jacques-paul-migne.patrologia-graeca-volume-44.1858-paris.mrr-page-0190-f598d2a2` (binding 172).

## 12. Evidence bounds and rights

- The Latin of all ten elements was read on page images; the 1862 words of printed p. 15 rest on
  BookReader leaf n100 of the registered item, registered by the source-registration stage.
- Bernard, Sermo III: page image (PL 183, registered PDF); §§1-7 and 10, and II §8, are also verified passages
  in Latin and in the Mount Melleray English; III §§8-9 have no passage record. Bernard, *Super Missus est*
  II.13-16: registered verified passages. Jerome on Matthew and Isaiah, Cyril, Chrysostom, Ambrose, Hilary,
  Gregory of Nyssa's *De vita Moysis*, Augustine's *Locutiones*: registered verified transcriptions, not
  re-collated with page images here; Jerome *In Is.* is OCR-quality; the lines quoted on 40:3-5 from the
  Septuagint form onward were read on a page image of the 1845 printing of PL 24 (cols. 401-402; binding 131).
  Augustine's Enarrationes on Ps 23 and 79: Migne Latin via Wikisource, a digital transcription. Its §§1-2 and 7-9 on
  Ps 23 were compared with a page image (section 14); that on Ps 79 was not. Two lines missing from the transcription of
  *De vita Moysis* II.367 were read on a page image (section 14).
- Read on page images and registered from them as passages (section 13): Gregory of Nyssa, *In ascensionem Christi*, PG
  46:691-694; Augustine, *De praedestinatione sanctorum* 15.30-31, PL 44:981-983; Augustine, *Sermo*
  51.6.9-7.10, PL 38:338-339. For the two Augustine texts the registered (restricted) augustinus.it Latin
  was also read in bytes fetched again and identical to the registered artifacts. Quotations follow
  the Migne pages.
- Bede, Peter Chrysologus and the sermon under Basil's name were read on page images and are quoted from them.
  All three are verified passages (section 13), Bede's homily and Chrysologus's *Sermo* 145 whole. Chrysologus's
  *Sermo* 146, Augustine's *Sermo* 82, Rupert III.12 and Beleth were read in OCR. Aquinas on Matthew, Romans,
  Psalm 23 and Isaiah 40 was read in web texts fetched again and identical to the registered (restricted)
  artifacts.
- Read in registered English only, and so not quoted in the original: Irenaeus, Justin, Eusebius on Ps 23, Ps 79 and Isa 40, Hesychius,
  Ambrosiaster q. 95, Cornelius on Rom 1:4, the *Expositiones* on Ps 23.
- Rupert III.13 and Durandus VI.12.1-3: checked passages read on page images (bindings 129-130).
  Sicard V.5, on the Invitatory and on the Mass: checked passages read on page images (bindings 133-134).
  Honorius III.103: OCR text artifact, quoted from the lines named. All four
  support only, and no reading depends on their exact letters.
- The *Catena aurea* (Oxford 1842 English) maps the Mt 1:19 positions. Rabanus's view is known only through it
  and Aquinas, and is given as their report; nothing else is attributed on its word alone.
- Rights: the Missal texts as in propers/verified.md; the Fathers from public-domain printings;
  Guéranger (1870) and Schuster (1924, Burns Oates) English quoted in short phrases only, as
  recorded for those registered artifacts.

## 13. Source registration

What became of each bound source is in research/source-dispositions.toml. The registered witnesses that carry or
support a reading, with the cautions that go with them:

- **Gregory of Nyssa, *In ascensionem Christi*.** Greek from PG 46 (Paris 1863), leaves n351-n353, in two passages: Ps 23:1-6
  (col. 692) and Ps 23:7-10 (cols. 692-693); English by Richard McCambley, from his own site, free to use by its own statement.
  Bindings 106-109. **Caution:** that English loses the first of Gregory's two entrances, and Migne's facing Latin takes
  *κάθοδος* of the return to heaven, so the claim of a descent rests on the Greek (section 8.5).
- **Augustine.** *De praedestinatione sanctorum* 15.30-31, Latin from PL 44, leaves n490-n491 (binding 110); the held English of §31
  is deferred, because its edition record does not credit its translator (binding 79). *Sermo* 51.9-10, Latin from PL 38, leaves
  n175-n176, with MacMullen's English (111-112). *Enarratio* 23, §§1-2, 7-8 and 9, as passages (75, 76
  and 171); no English of §9 is registered as a passage.
- **Bernard.** *In vigilia Nativitatis* II §8 and III §§1-7 and 10, in Latin from the PL 183 page images and in the Mount Melleray
  English (bindings 65-67 and 113-128). III §§8-9 have no passage record. In III §10 the English reverses Bernard's order of the three
  unions: the Latin calls the third the most excellent.
- **Gregory of Nyssa, *De vita Moysis* II.367.** Quoted from the verified passage (binding 59), but for two lines it omits, which are
  quoted from the page image of PG 44 (Paris 1858), cols. 367-368 (binding 172). No passage is made from that page, and its row is deferred.
- **Jerome on Isaiah 40.** Quoted from the verified passage (binding 36). Leaf n202 of PL 24 (Paris 1845), cols. 401-402, is
  registered as the page against which its words from the Septuagint form onward were compared (131).
- **Chrysostom, *Hom. in Matt.* 5,** on vv. 22-25 (binding 132).
- **Bede, *Homiliae* I.5,** whole, from the page images (binding 166). It can be quoted; it has no edge, because of a shared record
  (section 11, item 7), and its row is deferred for that alone.
- **Peter Chrysologus, *Sermo* 145,** whole, from the page images (binding 167). *Sermo* 146 is held in optical text only.
- ***In sanctam Christi generationem* 4,** to the name Jesus, Greek from the page images (binding 168). **Its authorship is disputed,
  and it is never to be cited as Basil's without saying so.** Migne prints it under Basil's name in an appendix of works that *ut nobis
  quidem videtur, ei falso ascripta sunt* (col. 1429, page image, binding 170). Against this, M. DelCogliano's study (*Vigiliae
  Christianae* 66, 2012) and his English translation (Cambridge, 2022) treat it as Basil's; only the abstract and the publisher's
  summary were read. The author register has no entry for it, so it has no edge.
- **Justin, *Dialogue* 78,** the sentences on Joseph, from the held English (binding 169).
- **The commentators.** Rupert III.13 (binding 129), Durandus VI.12.1-3 (130; Lyon 1612, leaves n49-n50) and Sicard V.5 on the
  Invitatory and on the Mass (133-134; PL 213, leaves n113-n114), as passages from page images. Durandus's page prints *Esa. 42* for the
  reading *Propter Sion*, which is Isaiah 62; Sicard's prints *Psal. 22* for Psalm 23. No English of either that is free to use was found.
- **Bound and used for no reading:** Didymus's fragment on Ps 23 and the 1888 Breviary's Matins of the Vigil (135-136).
- **Text and calendar.** The 1862 BookReader leaves n99-n101 (bindings 62-64); the two dated Ordos of 24 December 2026, FSSP and ICRSP France,
  as restricted, metadata-only states (73-74), which agree with research/context.md.

**Left open.** Without a passage record, and so deferred: Rupert III.12, Honorius III.103, Schuster and Guéranger (bound as whole
volumes); Bernard III §§8-9; Augustine, *Sermo* 82; Chrysologus, *Sermo* 146; and Aquinas on Matthew 1, Romans 1,
Psalm 23 and Isaiah 40, in restricted web texts. Known by abstract or summary and not read: Sumpter, Kähler and Bishop (section 8.5). The German
version of Gregory's sermon was read online and is not registered; no claim rests on it.

## 14. In what form the witnesses were read

- **On page images:** the Missals (section 2); Bernard, *In vigilia Nativitatis* II §8 and III (PL 183:94-100); Gregory of Nyssa on Ps 23
  (PG 46:691-694); Augustine, *De praedestinatione sanctorum* 15.30-31 and *Sermo* 51.9-10; Bede I.5; Peter Chrysologus, *Sermo* 145; the
  sermon under Basil's name; Jerome on Isa 40 (PL 24:401-402); Rupert III.13; Durandus VI.12; Sicard V.5 on the Invitatory and the Mass.
- **In registered transcriptions, compared with a page image at the words used:** Augustine, *Enarratio* 23, §§1-2 and 7-9, with PL 36 (1845),
  cols. 183-184 (p. 93 of the registered PDF `…gallica-lille-pdf-1cb097bb`, whole-file hash matched): no difference in wording. Gregory,
  *De vita Moysis* II.367, at the words on the bread and the Virgin, with the page image of PG 44:368 (Paris 1858,
  binding 172): the transcription omits two lines (section 11, item 8).
- **In registered transcriptions, not collated here with page images:** Jerome and Hilary on Matthew; Ambrose on Luke and *De mysteriis*;
  Chrysostom on Matthew and Romans; Cyril on Isaiah; Augustine, *Enarratio* 79, *Locutiones* and *Sermo* 46;
  Hilary, *Tractatus mysteriorum*; Bernard, *Super Missus est*; Athanasius, *Ad Marcellinum*; Ambrosiaster; Rabanus; Theodoret;
  Bellarmine; Cornelius in Latin.
- **In optical text:** Honorius III.103; Rupert III.12; Schuster; Guéranger; Augustine, *Sermo* 82; Chrysologus, *Sermo* 146; Beleth and
  Peter of Celle.
- **In web texts fetched again and identical to the registered artifacts:** Aquinas on Matthew 1, Romans 1, Psalm 23 and Isaiah 40.
- **In English only:** the witnesses listed in section 12.

## 15. The biblical chapters, and Sicard's pages

The appointed passages were read in their chapters in the Clementine and the Douay at the extents given in
section 4.1, with the comparison chapters named in section 2. Four texts are bound because research/context.md
quotes them for a resemblance only: Jn 4, Zach 3, 2 Esdras in the King James version and Brenton's Isaiah.

Sicard was read on PL 213, Internet Archive `patrologiaecursu0213mign`, leaves n113 (cols. 215-216, SHA-256
`d25dc2566f7ad8a44b7b5e4d2a7c712e33915a3914327db64b7885c82006cb88`) and n114 (cols. 217-218,
`7d365e1ef4a4c7ef650de2f8828965ed37458aec5311a080b2e6fdb1dfce549a`), at
`https://archive.org/download/patrologiaecursu0213mign/page/n113_w1700.jpg` and `…/n114_w1700.jpg`; public domain. The rest of V.5, on the
origin of vigils, the antiphon at Lauds, the night Office and the psalms of Vespers, is not used.

## 16. The later witnesses on Mt 1:18-21, and the images read

Bindings 137-165 hold what was read on Mt 1:19 and beside it: Eusebius, *Quaestiones ad Stephanum* 1 (137-138);
the optical volumes of Bede and Chrysologus (139-140); Justin (141); Cyril on Hab 3:2 and Jn 8:39-41 (142-145);
Augustine, *Sermo* 82 and *De consensu* II.14-17 (146-147); Aquinas on Matthew 1, Romans 1, Psalm 23 and Isaiah
40 (148-151); Cornelius on Mt 1:18-21 (152-155); Eusebius on Ps 23 (156-157); Hesychius and Theodoret on Ps 79
(158-159); Eusebius, *Eclogae* IV.17 (160); Beleth 68 (161, in the same volume as Peter of Celle); Origen
(162-165). The searches of Amalarius and Bernold are not bound, since nothing is drawn from them.

Page images from the Internet Archive (`https://archive.org/download/<item>/page/<leaf>_w<width>.jpg`),
public-domain printings, registered by address and hash:

| Witness | Item and leaves | SHA-256 |
| --- | --- | --- |
| Bede, *Homiliae* I.5, PL 94 (Paris 1862), cols. 31-34 | `patrologiaecursu0094mign`, n21 (cols. 31-32), n22 (33-34), width 1800 | `f98d0a95b093b796d8f05dfe74974102d3c271187d2675d762a0b3493138845f`; `381d46048ddf2f45c4105aa59fe18d228bbf703ec05d9c9042087842e10a2a57` |
| Peter Chrysologus, *Sermo* 145, PL 52 (1894), cols. 588-591 | `patrologiaecursu0052mign`, n295 (cols. 587-588), n296 (589-590), n297 (591-592), width 1800 | `9f37b3d9d6522f83c50308f2f6c86dde0e0d7fdbf3aaa1ff08ef1a9fa3dca61c`; `70edec8f644603d81bd0b8e43f27ec0b9f5a97fe1885c75d62f3bf1a9caa987e`; `173de972618d557b581c219d8cee0433d1584f4e12e5680c69cdbe02d77b983b` |
| *In sanctam Christi generationem* 3-4, PG 31 | `patrologiae_cursus_completus_gr_vol_031`, n745 (cols. 1463-1464), n746 (1465-1466); appendix title n728; width 1700 | `e6cc92b32a322be3634d31e0814416eb650cf26b54392bfe7f408557c9049b4c`; `c488e6e10a238de06c4672d77977d4b87e8954e84c139de2214e01a7d74be5bc`; `6a081ac045216850446fb6e751ff79f824e90fa44b447b54056c87cb8e025481` |
