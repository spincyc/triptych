# Research scope: the Nativity of the Lord (1962)

Research record for `liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord`. It was written on 16 December
2026 in proper-study run `75d50e27fccfbbb3` (model `claude-opus-5-5`), and was checked against its witnesses,
corrected and extended on 23 and 24 December 2026 in runs `8288dbd2c64f7207`, `32a48c776993d69a` and
`573d0c47447a3668` (model `claude-opus-5-6`), all by Claude Code harness subagents of provider `claude`. What was
searched for witnesses at the appointed verses, how, and what was done with what was found, are in sections 3 to 3.3.
The readings are in research/interpretations.md, the verified text in propers/verified.md, the machine pulls in
propers/retrieved.txt, the library bindings in research/source-bindings.toml and the chronology in
research/chronology.toml. Binding numbers below count the `[[bindings]]` tables of research/source-bindings.toml from
1.

The day has three Masses, and the leaf has thirty-five elements: twelve in the night Mass
(elements 1-12, with the Preface and the *Communicantes*, which serve all three Masses), thirteen
at dawn (13-25, with the three prayers of St Anastasia) and ten in the day (26-35). Element keys
carry the form: `night-`, `dawn-`, `day-`. Every row below names its element by that key.

## 1. Publication mode and identity

Ordinary schema-2 appointed-text mode, not reference-only. All thirty-five elements are complete
in Latin and have historical English (propers/verified.md). The formulary is *In Nativitate
Domini*, I classis cum octava II classis, Missale Romanum 1962, printed pp. 17-22, marginal nos.
108-140, with the Preface of the Nativity (p. 284, no. 1073) and the *Communicantes* of the
Nativity (p. 304, no. 1093). The three stations are printed: *ad S. Mariam maiorem ad Præsepe*
(night), *ad S. Anastasiam* (dawn) and *ad S. Mariam maiorem* (day). The date is Friday 25
December 2026.

research/context.md was read whole and checked against the page images. Its identity, occurrence, inventory,
conclusions, order of the St Anastasia prayers, Preface and *Communicantes* rubrics, and English routes agree with
them. Three facts of the pages, stated there and here:

- The night Collect (no. 109) stands wholly on p. 17, at the foot of the left column and the head of the right.
- The Mame 1922 Christmas Masses stand at printed pp. 19-25 (artifact PDF pp. 133-139).
- Lasance prints its own English of the dawn Secret, on printed pp. 142-143 (propers/verified.md, *English*). The
  shared translation ledger lacks it (section 11).

Context.md's occurrence (the precedence row 1 of `src/sources/calendars/roman-1962/rubrics.yaml`,
`row-1-nativity`; the three Masses under RGMR 518 b; the dawn commemoration of St Anastasia after
each principal prayer) was not re-derived from the rubric pages; the precedence row
was inspected in the YAML and the printed rubrics on p. 17 (*quivis sacerdos tres Missas
celebrare potest*) and after the night Secret were read on the page image.

The three formularies (PDF pp. 98-103), the Preface (PDF 365) and the *Communicantes* (PDF 385) were read on the page
images on 16, 23 and 24 December 2026. On 16 December the text was transcribed from them. On 23 December PDF pp.
98-103 were compared word for word with propers/verified.md, with no difference. On 23 and 24 December the inventory,
loci, order and rubrics in research/context.md were compared with all of these pages. Two dated Ordos for 25 December
2026, of the Institute of Christ the King in France and of the Fraternity of St Peter in France (bindings 137-138),
agree on I class and white; the first also gives the three Masses, the Gloria, Creed, Nativity Preface and
*Communicantes*, and St Anastasia at the dawn Mass. They are provincial evidence and do not govern the general
calendar.

## 2. Text control, rights and English

- **1962 page images.** Every word, accent, citation, cue and rubric in propers/verified.md was
  read on 200-dpi renders and 400-dpi crops of PDF pp. 98-103, 365 and 385 (binding 1). The five
  locator passages of the 1962 edition for these Masses (bindings 2-6) carry no text and agree
  with the pages.
- **Publication basis.** Mame 1922 (binding 9) prints all thirty-five elements in the 1962 words; Pustet 1862
  (binding 7) prints the thirty-three proper elements in the same words and only the incipit of the Preface. The
  publication basis is 17 U.S.C. 103(b) as held in
  `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`. No element needs a further witness
  and none is deferred for rights.
- **English.** Lasance 1945 (binding 12) prints English of all thirty-three proper elements, the
  Preface and the *Communicantes*, under the rights holding in
  `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`. The day Gospel is printed by
  reference to the Last Gospel (p. 795). The Douay-Rheims (Challoner) verse texts (bindings 21-27)
  carry the appointed verses where the chant follows the Vulgate, and the study prints them there;
  Lasance serves the prayers and the adapted chants. propers/verified.md (*English*) lists the route
  element by element.
- **Rights of the sources read for reception.** The witnesses read are bound by their registered IDs (bindings 29-71,
  74-78, 83-136, 139-169, 179-340 and 342): NPNF texts from CCEL, Migne Latin (PL 24-25 Jerome, PL 35 and 37
  Augustine, PL 76 Gregory, PL 94 Bede, PL 170 Rupert, PL 172 Honorius, PL 213 Sicard), Hilary in CSEL 22 and Ambrose
  in CSEL 32 as registered, the 1612 Durandus, the Dominican English Aquinas, the 1868 Guéranger, the 1924 Schuster,
  the 1908 *Catholic Encyclopedia* and the 1888 Breviary. Jerome on Titus is read in the registered Sabbatismus Latin
  text. Bellarmine is read in O'Sullivan's abridged English of 1866 and, at Ps 2:7, 95:9-13 and 109:3, in the Latin of
  the Paris printing of 1874 (bindings 146-147); Cassiodorus in the registered Monumenta text, Bede in PL 92, Bernard
  in PL 183 and the Dublin English of 1921, Aquinas on Titus in the Marietti Latin of 1929, Cyril on Luke in Payne
  Smith's English, and Chrysostom, Cyril, Athanasius, Eusebius, Hesychius and the attributed *Expositiones* in Greek.
  Bindings 179-312 add Gaudentius in PL 20, Ambrosiaster in PL 17 and CSEL 50, Augustine in PL 38, CSEL 28 and CSEL
  43, Ambrose in PL 14, Irenaeus in the English of ANF I, Chrysostom on Matthew in NPNF I.10, Aquinas, *ST* III qq.
  36-37, in the Latin of Corpus Thomisticum, Lapide's Latin, Challoner's notes, Bernard's sermon for the Circumcision
  in the Sabbatismus Spanish of 2026, and Didymus, Gregory of Nyssa, Hippolytus, Severian and the Codex Zacynthius in
  Greek. The rights statements of these records were not re-examined; the study quotes the texts briefly. Bindings
  313-340 and 342 add texts read in the collected volumes: ANF I, III, V and VI, and NPNF I.1, I.3, II.4, II.7, II.9,
  II.10, II.12 and II.13, in English; and PL 38, 54, 57, 94, 142, 151, 172, 183 and 202, Aquinas in the Parma printing
  of 1863 (XIV) and the Venice printing of 1745 (III), and Bonaventure in Quaracchi VI, in raw OCR. Two of the pages
  read are restricted, Aquinas on John 1 and on Hebrews 1 in Corpus Thomisticum (bindings 75 and 139): the library
  holds their identity and hash and no bytes, so they are quoted in phrases only and no copy is kept in the
  repository. The Greek New Testament compared (binding 341) is likewise held by hash; its licence is CC BY 4.0.

## 3. Search method

The sweep was run on 16, 23 and 24 December 2026, the last two times uncapped (23 December, 14:42:37 to 14:45:43 UTC;
24 December, 07:06:40 to 07:08:13 UTC): `tools/commentary-work-index discover --numbering vulgate --max-results 100000
--plain` over twenty-two passages in one call: Ps 2:7, Ps 2:1, Tit 2:11-15, Ps 109:3, Ps 109:1, Ps 95:11, Ps 95:13, Lk
2:1-14, Isa 9:2, Isa 9:6, Lk 1:33, Ps 92:1-2, Tit 3:4-7, Ps 117:26-27, Ps 117:23, Lk 2:15-20, Zach 9:9, Ps 97:1-4, Heb
1:1-12, Jn 1:1-14, Ps 88:12 and Ps 88:15. Lk 1:33 was added because the wiring omits it. No work was excluded; one to
four per passage await author review. `formulary --calendar roman-1962 --mass nativitate-domini-octave` gave "40 loci
compared on their elements; 0 listed, 0 structural". The liturgical commentators were therefore found by direct
reading of their Christmas chapters (section 6).

On 24 December the 73 files of the library's index of commentary by verse, `src/sources/commentary/fragment-loci/`,
were listed by a script: each entry whose main or additional extent touches a verse named above. There are 979, one
for each passage record, and they belong to 95 works, a text and its translations counting as one work. Section 3.1
goes by verse, and section 3.2 gives each of the 95 works one status. The entry for Ephrem, *Hymns on the Nativity*
XVIII.8, is this study's own (section 13) and is not among the 979. The index is not the whole library, and it can
miss a verse: it files Augustine, *Quaest. in Hept.* I.59, at Ps 109:1 and not at Ps 2:7, which he also quotes there.
Works it does not file at these verses are named in sections 3.1 and 10 as far as they were met.

**The collected volumes.** An author's own folder does not show what stands inside a collected volume. On 24 December,
09:19 to 09:22 UTC, a script searched 62 text files of such volumes under `src/sources/works/`: the Ante-Nicene
Fathers I and III to IX (II is not held); the Nicene and Post-Nicene Fathers, first series, I to VIII and X to XIV (IX
is not held as a volume), and second series, I to XIV; and Migne, PL 9, 24, 30, 38, 52, 54, 57, 76, 78, 92, 93, 94,
105, 107, 142, 151, 170, 172, 183, 184, 202 and 213, and PG 3, 29 and 57. It looked for each appointed verse by
reference, in the Hebrew and the Greek numbering of the psalms, and by its distinctive words in English and Latin, and
for titles that name the Nativity. It gave 7,075 hits. The hits on the psalms, Isaiah, Zechariah, Luke 1:33 and Titus,
and the titles, were gone through in short extracts. For Luke 2, John 1 and Hebrews 1, which have most of the hits,
only the places where hits stand close together were followed, so a single sentence on them may have been passed over.
A passage was opened where a Father or Doctor expounds an appointed verse or preaches on the feast. Section 4.4 has
what was found, and section 3.3 says what was left.

**Limits of that search.** The OCR of PL 9, 24, 57, 92, 93 and 107 is badly damaged, and in PG 57 the text layer is
mostly unreadable, so the absence of a hit there proves nothing; Greek was searched for two phrases only. Of
twenty-four other Migne volumes the library has a record and no text: PL 13, 14, 16, 21, 26, 34-37, 53, 56, 70, 91,
100, 108, 115 and 131, and PG 53, 54, 63, 96, 97, 100 and 124. The extracts it keeps from PG 44 and 62 were not
searched.

**Single works.** At 09:36 UTC the same day all text files under `src/sources/works/` were searched for thirteen
distinctive phrases, Latin and English, to catch works that neither the index nor the collected volumes show. That
search counted hits by file, in 463 files. The files of Augustine, Jerome, Ambrose, Gregory the Great, Bede, Basil,
Chrysostom, Hesychius, Leo, Irenaeus, Peter Chrysologus, Bellarmine and some others were then searched for six of the
phrases, and the lines read. The collected editions of Aquinas, Bonaventure and Alphonsus were opened by hand.

The sweep of 16 December, with `--max-results
1000`, also covered Isa 9:7.

The biblical contexts were read in the Clementine and the Douay: Ps 2 whole, Ps 88:1-19, Ps 92
whole, Ps 95 whole, Ps 97 whole, Ps 109 whole, Ps 117 whole, Isa 9:1-7, Zach 9:9-10, Lk 1:26-38,
Lk 2:1-20, Jn 1:1-18, Tit 2:1-15, Tit 3:1-11 and Heb 1:1-14 (bindings 14-27). Mt 4:12-17, which quotes
Isa 9:1-2, Mt 21:5 and Jn 12:15, which quote Zach 9:9, and Acts 13:33 and Heb 1:5 and 5:5, which quote
Ps 2:7, were read in the Clementine only for the joins that the Fathers below make.

### 3.1 Holdings and what was done with them

"Psalms, common" stands for what no psalm row repeats: Aquinas, *Super Ps.*, stands in the Parma printing for Pss 1-54
only, so it was read on Ps 2 and has nothing on our other psalms; Peter Lombard and Hugh of Saint-Cher have records
and no text; Theodoret, and Origen's *Selecta in Psalmos*, are held and censured (section 5); Jerome's *Commentarioli*
and *Tractatus*, Lyra, Albert and Denis are not registered. Apart from Aquinas on Ps 2, none of these was read. Bruno
of Würzburg's short glosses on the psalms (PL 142) were met in the collected volumes and are not used: no standing is
recorded for him, and what was read adds no sense. Didymus's fragments on Pss 88, 97, 109 and 117 are held and he is
censured; they were read (section 3.2) and are not used. Athanasius, *Ad Marc.* 18-19, 21, 23 and 25, which sets Pss
88, 117, 92 with 95, and 92 with 97 among psalms for this or that occasion, was read and is not used: he says nothing
there on the appointed words. A witness named after "Also" was read and is not used, for the reason given there or in
his binding. Works that expound another passage and touch ours in passing are in sections 3.2 and 3.3. What was read
in the collected volumes is set out in section 4.4.

| Passage | Read | Not read, with the reason |
| --- | --- | --- |
| Ps 2:7, 2:1 (night Introit and Alleluia) | Augustine, *En. in Ps.* 2.1-6, and *Quaest. in Hept.* I.59; Hilary, *Tract. in Ps.* 2.23-30; Aquinas, *Super Ps.* 2; and, from section 4.4, Cyprian, Tertullian, Justin, Methodius, Cyril of Jerusalem, Ambrose, Ephrem, Leo and Augustine; Bellarmine on 2:1-2, and on 2:7 in the abridged English and the Latin; Eusebius on Ps 2; the attributed *Expositiones*. Also Athanasius, *Ad Marc.* 7 and 15 (Ps 2 as the plot against the Saviour), and Eusebius, *Eclogae* 2.2 (the Father's word, without saying of which birth). | Psalms, common. Cassiodorus on Ps 2: only in remote records, not read (section 10). Hilary's *instructio* to the Psalter: an introduction, not on these verses. |
| Ps 109:3, 109:1 (night Gradual and Communion) | Augustine, *En. in Ps.* 109.12-17 and 92.6, and *Tract. in Io.* 3; Athanasius, *Ad Marc.* 5 and 26; Ambrose, *De interp. Iob et David* 4.25, and the *Apologia David altera* 25-26; Chrysostom, *Exp. in Ps.* 109.5-6; Bellarmine, 109:3 also in Latin; Tertullian, Justin, Athanasius, Ambrose, *De fide*, and Jerome on Micah (section 4.4); Prosper; Eusebius; Hesychius; the attributed *Expositiones*. Also, on 109:1, Chrysostom 109.1-2 (equal honour; *until* sets no end to the reign), Augustine 109.4 (David's son and Lord), Athanasius, *Ad Marc.* 8, and Lapide on Heb 1:13 (the session after the Ascension), and the *Apologia altera* 28. | Psalms, common. Cassiodorus on Ps 109: as for Ps 2. |
| Ps 95:11, 13 (night Offertory) | Augustine, *En. in Ps.* 95.12, 95.14; Bellarmine, also in Latin, and on the like words of 97:9; Cassiodorus; the attributed *Expositiones*. Also Augustine 95.15 (he judges the whole world, whose price he paid); Eusebius at the close of Ps 95 (churches fill the islands; he quotes 95:13 and does not expound it); Hippolytus 3.10 (the sea, which the chant leaves out); and Gregory of Nyssa, *In inscriptiones Psalmorum* II.9. Gregory takes the house of the psalm's title, built after the captivity, for our nature, and heaven and earth rejoice because the Lord reigns and has set right the world that evil had undone; he says nothing on *quoniam venit*. | Psalms, common. |
| Ps 92:1-2 (dawn Introit verse, Alleluia, Offertory) | Augustine, *En. in Ps.* 92.2-3 and 92.5-6; Ambrose, *De patriarchis* 45; Bernard, *In Nativitate* IV.1, and Cyril of Jerusalem, *Cat.* XIV.27 (section 4.4); Bellarmine; the attributed *Expositiones*. Also Eusebius on Ps 92: the Lord reigned when the Word had taken a body, died and risen, and he put on beauty at the resurrection; the throne was ready before all ages. Bellarmine has the same sense. | Psalms, common. Hilary has no commentary on Ps 92 in the text held. |
| Ps 117:23, 26-27 (dawn Gradual) | Augustine, *En. in Ps.* 117.17-21; Chrysostom, *Exp. in Ps.* 117.5-6; Athanasius, *Ad Marc.* 5; Bernard on the four feasts (section 4.4); Bellarmine; Prosper; Hesychius; the attributed *Expositiones*. Also Eusebius on Ps 117: *has shone on us* confesses that no other than the Lord himself appeared to the prophets, and showed them the salvation of those they bless. Chrysostom, a Father, says as much and is used. Eusebius, *Eclogae* 2.13, only quotes 117:26. | Psalms, common. |
| Ps 97:1-4 (day Introit verse, Gradual, Communion) | Augustine, *En. in Ps.* 97.1-4; Bellarmine; Cassiodorus; Irenaeus III.10.2, on 97:2; the attributed *Expositiones*. Also Eusebius (the psalm foretells both appearings, and more the second; the ends of the earth saw through the Gospel) and Hesychius (the arm is the Only-begotten; *omnis terra* is all mankind). | Psalms, common. |
| Ps 88:12, 15 (day Offertory) | Augustine, *En. in Ps.* 88 s. 1.12-15; Bellarmine, also on 88:4-5; Cassiodorus; the attributed *Expositiones* on 88:12. Also Bellarmine on 88:29 and Eusebius, two units (the world and its fulness are mankind or the Church; mercy tempers justice), and Hesychius, whose fragments are silent on both verses. | Psalms, common. |
| Isa 9:2, 9:6 (dawn and day Introits) | Jerome, *In Is.* III on 9:1-2 and 9:6-7; Cyril of Alexandria, *In Is.* I.5 on 9:1-7; Lapide on 9:1-2 and 9:6-7; Eusebius, *In Is.* on 9:1-7, and *Eclogae* 4.7. On 9:2: Ambrose, *Exp. in Lc.* IV.43, and Chrysostom, *Hom. 14 in Matth.* 1. On 9:6: Ambrose, *De patriarchis* 31; Bernard, *Super Missus est* 3.13-14, and the second sermon for the Circumcision, 4-5; Augustine, *Tract. in Io.* 24.7; Aquinas, *ST* III q. 37 a. 2 ad 1. On both, section 4.4: Aquinas, *Super Is.* 9, Ambrose, *De fide* III and on Ps 1, Leo, Cyril of Jerusalem, Ephrem, Bernard, *De diversis* LIII, Alphonsus, Honorius's sermon. Also Ambrose, *De patriarchis* 28 and *De paradiso* 29, on 9:2, and *Exp. in Lc.* II.55 and *De Abraham* I.77, on 9:6; and Hesychius, a chapter heading on 9:1-7. | Chrysostom, *In Isaiam*: held, but the text ends at 8:10. Theodoret, Basil, Lyra, Albert, Denis: no commentary on Isaiah met in the library. |
| Lk 1:33 (dawn Introit's last clause) | Bernard, *Super Missus est* 4.2; Bede, *In Lc.* on 1:32-33; Irenaeus III.10.2; Ambrose, *Exp. in Lc.* II.8-13, which closes on the clause; Eusebius, *Ad Stephanum* 15; Lapide. Also Ambrosiaster, *Quaest.* 86 (Mary of David's seed), Hippolytus in two texts of one fragment (the Word joined to the man in the womb), and Augustine, *De consensu* II.14-17, who quotes the verse. | Cyril on Luke has no sermon on the verse in the text read. The *Catena aurea* here: held, not read. Origen: censured; not read. Chrysostom, *Hom. 4 in Matth.*, quotes the verse and expounds Mt 1:17-21: not read. |
| Zach 9:9 (dawn Communion) | Jerome, *In Zach.* II on 9:9-10; Cyril of Alexandria on 9:9-10; Augustine, *De civ. Dei* XVIII.35; Lapide. Cyprian, *Testimonia* II.29, puts the verse first among the proofs that Christ will reign for ever. Also Eusebius, *Eclogae* 3.24 (the coming to souls and, literally, the entry), and Hesychius, a chapter heading (Christ, seated on the ass, gives peace to the nations). | Theodoret: held; censured. Didymus on Zechariah: not in the index, and no text of it was met in the library. |
| Tit 2:11-15 (night Epistle) | Jerome, *In Tit.*, on 2:15 in English only; Chrysostom, *Hom. 5 in Tit.*; Aquinas, *Super Tit.* 2 l. 3; Lapide. Bernard, *In Nativitate* IV.3 (section 4.4). Ambrosiaster, for his text *illuxit* (section 7.7); he takes what shone as the truth of the one God made manifest in Christ, by God's mercy, that we might leave the darkness of ignorance and impiety. | Theophylact on Paul: only on 1 and 2 Thessalonians; Lapide reports him. Theodoret: censured. Peter Lombard's *Collectanea*, Rabanus, Lyra, Denis: not held. |
| Tit 3:4-7 (dawn Epistle) | Jerome, *In Tit.*; Chrysostom, *Hom. 5 in Tit.*; Aquinas, *Super Tit.* 3 l. 1; Bernard, first Christmas sermon and first sermon for the Epiphany (section 4.4); Lapide; Ambrosiaster, for his text *illuxit*; he does not name baptism there. | As for Tit 2. |
| Heb 1:1-12 (day Epistle) | Chrysostom, *Hom. 1-3 in Heb.*; Aquinas, *Super Heb.* 1 l. 3, on 1:5; Bernard, *Super Missus est* 4.11, on 1:1; Lapide on 1:5; Athanasius, *Orationes contra Arianos* I.53-64, on 1:4 (section 4.4). Also Lapide on 1:1-4 and 1:6-13, and Challoner's two notes on 1:3: Chrysostom carries these verses. | The rest of Aquinas on the chapter: held by hash only. Theophylact: as for Tit 2. Cramer's *Catena* on Hebrews, the *Catena* of the Paris type and Nicetas's: held, compilations, not read. Theodoret: censured. |
| Lk 2:1-14 (night Gospel) | Gregory, *Hom. in Ev.* 8.1-2; Ambrose, *Exp. in Lc.* II.36, 40-42; Bede, *In Lc.* on 2:7 and 2:13-14; Cyril, *Serm. 1-2 on Luke*, and a Greek scholium on 2:5-7; Lapide. Also Ambrose II.43; seven more of Cyril's scholia, two of Titus of Bostra and one of Isidore of Pelusium in the Codex Zacynthius; Augustine, *De consensu* II.14-17 and IV.11-12, and Eusebius, *Ad Stephanum* 16, on how the Gospels agree; Aquinas, *ST* III q. 36 a. 5 c.; Challoner on 2:7. | The rest of Ambrose II.36-49; Augustine, *Quaestiones evangeliorum*; the *Catena aurea*; Cyril's Greek in PG 72: held, not read. Origen: censured; not read. |
| Lk 2:15-20 (dawn Gospel) | Ambrose II.50ff.; Bede, *Hom.* I.6, and *In Lc.* on 2:15-19; Lapide on 2:15. Also Ambrose II.53-54 and Bede on 2:20. | As for Lk 2:1-14. |
| Jn 1:1-14 (day Gospel) | Augustine, *Tract. in Io.* 1.16-18, 2.4, 2.12-16; *De Gen. ad litt.* V.14, on 1:3-4; *Sermo* 293.5, on 1:14; Chrysostom, *Hom.* 5, 10, 11 and 12 *in Io.*; Gaudentius, *Tract.* 13, on 1:14; Bernard, *Super Missus est* 4.11; Cyril, *In Io.* I on 1:3-5 and 1:12-15; Aquinas, *Super Io.* 1 l. 2, and Lapide, on 1:3-4; Hilary, *De Trinitate* II.19-21, on 1:3-4; Bede, *Hom.* I.7, on the whole lesson; Aquinas, *Super Io.* 1 ll. 5-7, on 1:10-14 (section 4.4). Also Augustine, *Tract.* 3 and 53.2-3 and 53.8, and *De Gen. ad litt.* V.13 and V.15; Chrysostom, *Hom.* 6-9 *in Io.* and *In principium Act.* 3.6; Cyril on 1:6-8 and 1:10-11; Lapide on 1:5-13; Ambrosiaster, *Quaest.* 122; Severian on 1:1-3 and *De serpente* 4. | Chrysostom, *Hom.* 1-4 *in Io.*, and Cyril on 1:1-2 and 1:9-10: long expositions of the Word's eternity and of the true light, clauses on which no reading turns beyond what Augustine and Chrysostom are quoted for. The rest of Augustine, *Tract.* 1; Aquinas's lectures 1, 3 and 4, and lecture 2 in the Venice printing: held in raw OCR, not read for reasons of time; Lapide's introduction and on 1:1, 1:2 and 1:14; Aquinas's *Catena*: held, not read. Bonaventure was read at 1:3-4 and 1:9-14 and adds no sense (section 3.3). Theophylact: section 10. Origen: censured; not read. |
| The day as a whole | Leo, *Sermones* 21.1-3, 22.2 and 26, and 23, 24, 27 and 28, in English; 25, 29 and 30 in Latin; Gregory Nazianzen, *Or.* 38.1-3 and 13; Augustine, *Sermones* 184-196; Ephrem, the nineteen hymns on the Nativity; Bernard, sermons of the season; Bede, *Hom.* I.6 and I.7; Alphonsus, Discourse VI; Gaudentius, *Tract.* 13; Aquinas, *ST* III q. 83 a. 2 ad 2 | The volume printed for Peter Chrysologus (PL 52): *Sermo* 149, on Lk 2:10 and the peace of the Church, was read (binding 312); the preface gives it to Severian of Gabala, and a note on the sermon denies that; not used. His *Sermones* 140-148, on the Annunciation and the Incarnation by their titles, were not read. Maximus of Turin, *Homiliae* VI-XV (PL 57): read with gaps in damaged OCR; context only (section 3.3). Aquinas, *ST* III qq. 35-36, on the birth and its manifestation: only q. 36 a. 5 c. was read. Alphonsus Liguori: Discourse VI and the openings of I to V were read; VII to IX and the Discourse for Christmas night were not, for want of time. |

### 3.2 The works in the index, one by one

This section goes by the index alone; section 3.3 has the works found outside it.

A work has one status. *Used*: some part of it stands in sections 4 to 8 or in a reading. *Read and not used*: what
was read is bound, and the binding says why it is not used. *Not read*: with the reason.

**Used (49 works).**

- Ambrose: *Apologia David altera* (printed as his), *De interpellatione Iob et David*, *De patriarchis*, *Expositio
  evangelii secundum Lucam*. Athanasius: *Epistula ad Marcellinum*; the attributed *Expositiones in Psalmos*.
  Ambrosiaster: on Titus.
- Augustine: *De civitate Dei*, *De Genesi ad litteram*, *Enarrationes in Psalmos*, *In Iohannis evangelium
  tractatus*, *Quaestiones in Heptateuchum*, *Sermones* 191 and 293, with the rest of 184-196 (section 4.4).
- Bede: on Luke. Bernard: *Super Missus est*, and the sermons for the seasons (Christmas 1, Circumcision 2), with
  others in PL 183 (section 4.4). Cassiodorus: *Expositio psalmorum*. Prosper: on the Psalms. Hilary: *Tractatus super
  Psalmos*. Irenaeus: *Adversus haereses*. Gaudentius: *Tractatus*. Gregory the Great: *Homiliae in evangelia*.
  Jerome: on Isaiah, on Zechariah, on Titus.
- Chrysostom: on the Psalms, Matthew, John, Titus and Hebrews. Cyril of Alexandria: on Isaiah, the Twelve Prophets,
  Luke and John. Eusebius of Caesarea: on the Psalms, on Isaiah, *Eclogae propheticae*, *Quaestiones ad Stephanum*.
  Hesychius: fragments on the Psalms.
- Aquinas: *Summa theologiae*, *Super Titum*. Bellarmine: on the Psalms. Cornelius a Lapide: on Isaiah, Zechariah,
  Luke, John, Titus and Hebrews.

**Read and not used (16 works).**

- On the appointed verses, but for a sense that a Father or Doctor already carries, or to no purpose of the readings:
  Ambrosiaster, *Quaestiones* 86 and 122; Augustine, *De consensu evangelistarum*; Gregory of Nyssa, *In inscriptiones
  Psalmorum* II.9; Severian, *In illud, In principio erat Verbum*, and *De serpente*; Chrysostom, *In principium
  Actorum* 3.6; Hippolytus, the fragments on the Old Testament and those on Scripture; Titus of Bostra and Isidore of
  Pelusium in the Codex Zacynthius; Challoner's notes.
- Chapter headings only: Hesychius on Isaiah and on the Twelve Prophets.
- Touching the verse in passing: Ambrose, *De Abraham* and *De paradiso*.
- Censured: Didymus on the Psalms. His fragments on Pss 88, 97, 109 and 117 were read whole.

**Not read (30 works).**

- Censured writers (section 5), 9 works: Origen, on John, the fragments on John, the fragments on Luke, the homilies
  on Luke, and the *Selecta in Psalmos*; Theodoret, on the Psalms, the Twelve Prophets, Titus and Hebrews.
- A compilation, 1 work: Aquinas, *Catena aurea* on Luke. It gives extracts of Ambrose, Bede,
  Cyril and Gregory, whose own works on Luke 2 are bound here, and of Jerome, Chrysostom and Maximus and from
  Gregory's *Moralia*, which were not followed to their sources.
- Works on another text, filed at our verses only by an additional extent, 20 works: Ambrose, *De Cain et Abel*, *De
  Noe*, *Hexameron*; Augustine, on 1 John, but for 2.5 (section 3.3); Bede, on Mark, on Genesis, on the Catholic
  Epistles; Cassiodorus, *Complexiones*; Clement, *Adumbrationes*; Lapide, on 2 Peter and on 2 John; Gregory of Nyssa,
  *Apologia in hexaemeron*; Jerome, *Quaestiones hebraicae in Genesim*; Chrysostom, on Genesis, and the eight sermons
  on Genesis; Rabanus, on Genesis and on Exodus; Remigius, on Genesis; Severian, on the creation; Victorinus, on the
  Apocalypse, whose writings a censure also touches (section 5).

**Parts of the used works that the index files at these verses and that were not read.**

- Athanasius, *Ad Marcellinum* 2, 9-11, 13-14, 27-30 and 32, filed at each of the psalms: on the Psalter as a whole.
- Augustine, *De civ. Dei* XI.4 and XIV.8, and *Tract. in Io.* 34: on other texts.
- Hilary's *instructio*, and Gregory of Nyssa, *In inscriptiones* I and II but for II.9: on the Psalter as a whole.
- Chrysostom, *Hom.* 1-4 *in Io.*, and *Hom.* 3 and 4 *in Matth.*; Cyril, *In Io.* I on 1:1-2 and 1:9-10, his Greek on
  Luke in PG 72, and a scholium on Jn 1 in the Codex Zacynthius.
- Ambrose, *De paradiso* 26; Aquinas, the prologue on Titus; Bellarmine on Pss 104 and 116, which touch our verses
  in passing.
- Lapide: the introductions, canons and synopses; on Jn 1:1 and 1:14, and on Luke 2 beyond verses 7, 12 and 15.

### 3.3 The collected volumes: what was read and what was left

**Used** (section 4.4): Cyprian; Tertullian (support only); Justin; Methodius; Cyril of Jerusalem; Hilary, *De
Trinitate*; Athanasius against the Arians; Ambrose, *De fide*, *De excessu fratris* and on Pss 1 and 40; Augustine's
sermons, *Confessions*, *Enchiridion*, *De Trinitate* and on 1 John; Leo's other sermons on the feast; Ephrem; Bede,
*Hom.* I.7; Bernard in PL 183; Aquinas on Isaiah, on Ps 2 and on Jn 1:10-14; Alphonsus; Jerome on Micah; Beleth;
Honorius's sermon.

**Read and not used.**

- Bonaventure on Jn 1:3-4 and 1:9-14: a Doctor, but Augustine and Aquinas already give the readings what he says.
- Homilies VI-XV printed under Maximus of Turin's name: the edition's own notes find some of them elsewhere under
  Augustine or Leo, and the OCR has gaps. One of them says *Hodie, fratres carissimi, Christus natus est, nos renati*.
  The sermon that takes Ps 2:7 of the resurrection, for Easter, is in the same volume.
- Jerome on Gal 4:7, who has Christ speak Ps 2:7-8 *ex persona hominis assumpti* and does not expound *hodie*.
- Bernold and Berno (section 6); Bruno of Würzburg on the psalms and Odilo's sermon in PL 142, the letter XXV printed
  under Jerome's name in PL 30, and Nicholas of Clairvaux's sermon in PL 184: they carry no standing here, and what
  was read adds no sense.

**Quoted in passing, class by class.** Ps 2:7 and 109:3: Clement of Rome, Irenaeus, Hippolytus, Origen, Novatian,
Lactantius, Eusebius's *History*, Aphrahat, Basil, Hilary and Gregory of Nyssa, chiefly against heresies, for the
Son's true birth, his priesthood or his baptism. Ps 2:1: the Passion. Pss 88, 95 and 97: the calling of the nations
and Christ's lordship. Ps 92:1: the resurrection. Ps 117: the stone and the entry into Jerusalem. Isa 9:2: the
preaching or the calling of the nations. Isa 9:6: the Angel of great counsel, the two natures, the cross on the
shoulder. Zach 9:9: the entry into Jerusalem. Lk 1:33: the reign without end. Tit 2:13: the Godhead of Christ, as in
John Cassian against Nestorius. Tit 3:5: baptism, most often in Augustine against the Pelagians. In the liturgical
volumes the verses stand as chants. These places were seen in extracts of the hit list and mostly not opened; no
reading rests on them.

**Left.** Hebrews 1, Luke 2 and John 1 where hits do not stand together; Aquinas, *Super Io.* 1, lectures 1, 3 and 4,
and the *Catena* on John; the *Catenae* on Hebrews; the rest of Alphonsus. The reason in each case is the time of this
work, not the contents.

## 4. Passage-by-passage reception matrix

Roles: **D** direct exegesis of the appointed words; **J** an author who himself joins two of these
Masses' texts or sets them in the liturgy; **L** a commentator on these Masses (section 6); **C**
context. English of NPNF, the Dominican Aquinas, Guéranger and Schuster is the translator's; other
English is this record's paraphrase of the Latin.

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| `night-introit`, `night-alleluia`: Ps 2:7 | Augustine, *En. in Ps.* 2.6 | D | "To-day" may also seem to be prophetically spoken of the day on which Christ was born according to the flesh; but because in eternity nothing is past or future, and "to-day" intimates presentness, "a divine interpretation is given to that expression … whereby the uncorrupt and Catholic faith proclaims the eternal generation". |
| same | Hilary, *Tract. in Ps.* 2.23-30 | D | *Hodie* is a difficulty, for the Only-begotten is before time (2.23). He allows a birth at the baptism, *ipse deo renascebatur in filium perfectum*, with this voice (2.29), but concludes for the psalm's own words: *id, quod nunc in psalmo est: filius meus es tu, ego hodie genui te, non ad uirginis partum neque ad lauacri generationem, sed ad primogenitum ex mortuis pertinere apostolica auctoritas est* (2.30, citing Acts 13:33). |
| same, as quoted in Heb 1:5 | Chrysostom, *Hom. 2 in Heb.* | D | Two judgments. The sentence is of the eternal birth: "Thou art My Son, this day have I begotten Thee" expresses "nothing else than 'from [the time] that God is.'" The one word is of the flesh: "the [word] 'To-day' seems to me to be spoken here with reference to the flesh. For when He hath taken hold of it, thenceforth he speaks out all boldly." |
| same | Aquinas, *ST* III q. 83 a. 2 ad 2 | J | The first Mass, at night, is of "His eternal birth, which is hidden in our regard", and its Introit is *Dominus dixit ad me*. |
| same | Durandus VI.13; Sicard V; Rupert III.20 | L | All three cite Augustine. Durandus says that the Introit's *ego hodie genui te* is of both generations (*de utraque*) and glosses *hodie, id est aeternaliter*. Durandus and Sicard report that *quidam* take the whole office of the temporal birth: *hodie … hac die*, and *ante luciferum* of the morning star, *stellam … matutinam*. |
| same | Schuster, *Sacramentary* I, p. 365 | L | The Introit "may be applied to the several generations of the Word": the eternal, the virginal and the resurrection. |
| `night-introit` verse: Ps 2:1 | Augustine, *En. in Ps.* 2.1 | D | The raging nations and the peoples' vain plans are the Lord's persecutors (Acts 4:25-27). |
| same | Durandus VI.13 | L | The verse *Quare fremuerunt* is *de temporali* generation. |
| `night-introit`, `night-collect` | Honorius, *Gemma* III.104 | L | The Introit tells the rising of the true light, when the Son of God is born to the world. *Oratio in persona pastorum dicitur, qui petunt illa luce in coelis perfrui, quae claruit in terris.* |
| `night-collect`; `night-offertory` | Rupert III.20; Sicard V; Durandus VI.13 | L | Rupert: *in collectis nativitatis quidem Domini commemoratio fit, sed incarnatio Verbi nec in illis adhuc exprimitur, sed magis claritas veri luminis*, so that this office honours above all the divine birth. Sicard gives the other view: *in collectis, in lectionibus, in Evangelio, in offertorio fit evidenter nativitatis de virgine commemoratio*; from this some (*quidam*) say that the whole office can be referred to the birth in time. Durandus reports the same, and names the Offertory of the first Mass. |
| same | Schuster, pp. 365-366 | L | The Lord has dispelled the night by the rays of his light; "faith here below, light in heaven above; here grace, there glory". |
| `night-epistle`: Tit 2:11-15 | Jerome, *In Tit.* on 2:11 | D | The grace is reconciliation *per gratiam Salvatoris*, or *Dei Patris vivens et subsistens gratia ipse sit Christus*, or the grace that is Christ's; *magnus Deus* is said of Jesus Christ. |
| same | Chrysostom, *Hom. 5 in Tit.* | D | "He speaks here of two appearings; for there are two; the first of grace, the second of retribution and justice." |
| same | Durandus VI.13 | L | *In aliis vero Ecclesiis dicitur Epistola: Apparuit gratia Dei*; others read Rom 1:1-6 (*ex semine David secundum carnem*). |
| `night-gradual`: Ps 109:3, 1 | Augustine, *En. in Ps.* 109.16-17 | D | Two readings, with a different speaker in each. First the Father speaks: *ex utero* is *ex secreto … de substantia mea*, and *ante luciferum* is *ante tempora … ab aeternitate*. Then David, who called his son his Lord: *Si ergo ipse loquitur, forte ipse potuit dicere*, and then *ex utero virginali*. Of the first sense he says *Dictum est … figurate, prophetice*; of the second, *signate dictum, et proprie dictum, et sic impletum*, because the Lord was born at night (16). He builds Christ's priesthood on the second: *Si natum ex utero, de virgine intelligimus; ante luciferum, noctu, sicut Evangelia contestantur*, priest *propter carnem assumptam* (17). He ranks neither. At 92.6 he divides the verse without a change of speaker (section 4.3). |
| same | Honorius III.104 | L | *ante luciferum* both ways: before Lucifer, the first archangel, the Father begot him; before the morning star, at midnight, the mother bore him. (The OCR introduces Ps 109:3 with *In Oratione*; Honorius is speaking of the chant that quotes the verse.) |
| same | Durandus VI.13; Rupert III.20 | L | The Gradual is *de aeterno*; *ex utero, id est ex intima bonitate mea; Ante luciferum genui te, id est, ante omnem creaturam: quasi diceret ab aeterno* (Durandus, who takes *in die virtutis tuae* of the day of the resurrection). |
| same | Schuster, p. 366 | L | The Gradual describes "the eternal to-day in which the Father has begotten, is begetting, and always will beget the Word"; its verse, the victory that the judge will win over his enemies. |
| `night-alleluia` | Schuster, p. 366 | L | The Word repeats the Introit's verse, not "amid the splendours of heaven" but "in the infirmity of his flesh, amid the calumnies and blasphemies of his foes". |
| `night-communion`: Ps 109:3b | Augustine, *En. in Ps.* 109.16-17 | D | As for the Gradual. |
| same | Rupert III.20 | L | The divine saying is repeated *in introitu, in graduali, in alleluia, et in communione*. |
| same | Schuster, pp. 367-368; Guéranger, pp. 185, 192-193 | L | Both join the splendours to the eternal birth, as the Missal points the verse. Schuster: "The Father has begotten the Word in the brightness of his holiness", so the infant is consubstantial with the Father. Guéranger: "born eternally from the Bosom of the Father, in the brightness of the Saints"; the Church "once more celebrates the Eternal Generation of that Divine Word". |
| `night-gospel`: Lk 2:1-14 | Gregory, *Hom. in Ev.* 8.1 | D, J | *missarum solemnia ter hodie celebraturi sumus*; the world is enrolled because he came in the flesh *qui electos suos ascriberet in aeternitate*. Bethlehem, *domus panis*: he is the living bread. Born on the way, as in another's: *in natura etenim sua ante tempora natus est, in nostra venit ex tempore*. Laid in the manger to feed the faithful with the wheat of his flesh. |
| same | Gregory, *Hom. in Ev.* 8.1 (close) and 8.2 | D | The close of 8.1: the shepherds' night-watch is the pastors' watch over the flock (Lk 2:8-9). 8.2: the angels, once at odds with men, now sing peace (Lk 2:13-14). |
| same | Rupert III.20; Sicard V; Durandus VI.13 | L | How do chants of the eternal birth fit a Gospel of the human birth? Because *primogenitum* means born before every creature (Rupert, after Bede), and because the eternal generation cannot be narrated in a lesson (*generationem eius quis enarrabit?*); Durandus adds that since the union neither nature is without the other. |
| same | Aquinas, *ST* III q. 83 a. 2 ad 2 | J | "He was literally born during the night, as a sign that He came to the darknesses of our infirmity; hence also in the midnight mass we say the gospel of Christ's nativity in the flesh." |
| `night-offertory` | Schuster, p. 367 | L | Heaven and earth are bidden to rejoice "because the Lord is come". |
| `night-offertory`: Ps 95:11 + 13 | Augustine, *En. in Ps.* 95.14 | D | *quoniam venit*: *Primo venit, et postea venturus est*. He came first in his Church, in the clouds that are the preaching apostles (*Prius venit in praedicatoribus suis*), not here in his birth, and will come again to judge the living and the dead: *Non resistamus primo adventui, ut non expavescamus secundum*. |
| same | Rupert III.20 | L | The Offertory *laetantibus angelis et gloria in excelsis canentibus succinit*. |
| `night-secret` | — | — | No Father read expounds it. Schuster (p. 367) paraphrases it: as Jesus willed to share our nature, we ask to become like him by the garment of grace. Its words *sacrosancta commercia* and *in illius inveniamur forma, in quo tecum est nostra substantia* are read in reading 3 beside Augustine and Nazianzen, marked editorial. |
| `night-postcommunion` | Schuster, pp. 367-368 | L | Paraphrase only: that attendance at the mysteries may obtain grace to show them forth in our lives. |
| `preface` (all three Masses) | Schuster; Guéranger | L | Neither expounds the Preface in the pages read. Its words *ut, dum visibiliter Deum cognoscimus, per hunc in invisibilium amorem rapiamur* are read beside Leo 22.2 and Augustine, *Tract.* 2.16 in reading 2, marked editorial. |
| `communicantes` (all three Masses) | 1962 rubric after no. 115 | C | *noctem* in the night Mass only, *diem* thereafter; *qua (quo) beatae Mariae intemerata virginitas huic mundo edidit Salvatorem*. |
| `dawn-introit`: Isa 9:2 adapted | Jerome, *In Is.* III on 9:1-2 | D | Matthew cites the verse after the Hebrew; the light is not small, *ut aliorum prophetarum, sed magnam, ut ejus qui in Evangelio loquitur: Ego sum lux mundi*. Jerome quotes Mt 4:12-17 whole: the people saw that light in the region of Capharnaum, Tiberias, Bethsaida and Chorozain, where the Lord chiefly stayed. The land was first relieved of the burden of its sins, he says, because there *primum Salvator Evangelium praedicavit*. That the Gospel was sown from there among all the nations he only reports, from the Hebrews who believe in Christ (*inquiunt*); from the Nazarenes (*explanare conantur*) he reports that it shone to the nations through Paul's preaching. He does not name the birth (section 7.12). |
| same | Honorius III.104-105; Durandus VI.13 | L | Honorius: *Populus qui ambulabat in tenebris* is read in the night Mass, which stands for the time before the law, and *Lux fulgebit* is the light of faith poured on the world through the Scriptures. Durandus gives the same prophecy to the night Mass, and offers two reasons why Christ was born at night: to show that he came hidden under the flesh, or that he came to light our night, with Isaiah's words of those who dwell in the shadow of death. Both from uncorrected OCR. |
| same | Schuster, p. 370; Guéranger, p. 185 | L | Schuster, on the dawn Introit: the people that walked in darkness, "the hapless Gentiles", "have to-day seen a great light". Guéranger puts the prophet's words to the midnight hour. |
| `dawn-introit`, `day-introit`: Isa 9:6 | Jerome, *In Is.* III on 9:6-7 | D | The six names one by one; the Seventy, he thinks (*reor*), awed by the names (*nominum majestate perterritos*), did not dare to call a child God and put for the six *magni consilii angelum*; the government on his shoulder is the cross he bore, or his arm's strength; *pacis non erit finis*. |
| `dawn-introit`: Lk 1:33 clause | Bernard, *Super Missus est* 4.2; Bede, *In Lc.* on 1:32-33 | D | Section 4.1. |
| `dawn-introit` verse, `dawn-alleluia`, `dawn-offertory`: Ps 92:1-2 | Augustine, *En. in Ps.* 92.2-3 | D | *Dominus noster cum venisset in carne*, preaching the kingdom he pleased some and displeased others: to those he pleased *decorem induit*, against those he displeased *fortitudinem induit*. *Praecinctus est*: all strength is in humility, as when, girded with a towel, he washed the disciples' feet (92.2-3). The world is made firm because he put on both. |
| same | Rupert III.21; Sicard V; Durandus VI.13 | L | *decorem* is his humanity, the crown with which his mother crowned him (Cant 3:11); the Offertory *Deus firmavit orbem* praises who and how great he is; *parata sedes* (Rupert) is the Church in which he was born. |
| `dawn-collect` | Honorius III.105 | L | *In oratione Ecclesia precatur, ut quae nova luce perfunditur, sicut fide ita opere splendere mereatur.* |
| `dawn-collect-st-anastasia`, `dawn-secret-st-anastasia`, `dawn-postcommunion-st-anastasia` | Rupert III.21; Sicard V; Schuster pp. 369-370 | L | The station at St Anastasia, whose passion fell on the birthday of the Lord (Rupert, Sicard). For Schuster (pp. 368-370), her *natalis* on this day, her cultus celebrated in Rome especially in the Byzantine period, and her basilica at the foot of the Palatine; the station was once wholly in her honour and dwindled to a commemoration; the hour of dawn "had originally no mystical meaning". |
| `dawn-epistle`: Tit 3:4-7 | Jerome, *In Tit.* on 3:4-7 | D | *inveniemus in praesenti capitulo manifestissimam Trinitatem*; *Salus credentium, mysterium Trinitatis est*. He asks how Paul was once foolish *antequam Salvatoris nostri bonitas atque clementia per lavacrum secundae regenerationis eum salvum faceret*. That Paul means all believers he reports of others (*alii*). |
| same | Chrysostom, *Hom. 5 in Tit.* | D | Regeneration: "God has not repaired us, but has made us anew." |
| `dawn-gradual`: Ps 117:26, 27, 23 | Augustine, *En. in Ps.* 117.17-21 | D | *Benedictus qui venit*: "Cursed, therefore, is he that cometh in his own name" (117.20). *Deus Dominus, et illuxit nobis*: "That Lord, who came in the Lord's Name … that 'Mediator between God and man, Jesus Christ,' is God, He is equal with the Father, He hath showed us light, that we might understand what we believed" (117.21): the light is understanding given to believers, and he does not speak of the birth. *A Domino factum est istud*: the rejected stone made head of the corner, marvellous "in the eyes of the inner man" (117.17). |
| same | Honorius III.105 | L | *Graduale in persona pastorum cantatur, a quibus Christus inventus sic adoratur.* |
| `dawn-gospel`: Lk 2:15-20 | Ambrose, *Exp. in Lc.* II.50ff. (the registered passage 2.50) | D | *uidete ecclesiae surgentis exordium: Christus nascitur et pastores uigilare coeperunt*; *pastores sunt sacerdotes*; *festinant inquit uerbum uidere. etenim cum caro domini uidetur, uerbum uidetur, quod est filius*; Mary *argumenta fidei conferebat in corde*. |
| same | Bede, *Hom.* I.6 | D, J | The angels appear with light, a privilege *hodierno tempori servatum*; the Word born of the Father could not be seen in that birth, *sed ut videri posset, Verbum caro factum est*. The angel attests by his light the Sun of justice risen upon the world, *quando exortum est in tenebris lumen* (Ps 111:4). May we deserve to see reigning on the Father's throne him whom they saw crying in the manger. Bede's title places the homily at the dawn Mass. |
| same | Rupert III.21; Sicard V; Durandus VI.13 | L | The second office *totum dictis pastorum consonat dicentium: Transeamus usque Bethleem*; the shepherds are pastors of souls. |
| `dawn-secret` | Schuster, p. 372 | L | No Father read expounds it. Schuster glosses it: as the Child born this day "is both God and Man", so the eucharistic elements, outwardly like any earthly substance, may give *quod divinum est*, "that is, Jesus Christ with his divine nature and all the treasures of his merits and graces". |
| `dawn-offertory` | Honorius III.105; Guéranger, p. 216; Schuster, p. 372 | L | The Church praises his divinity (Honorius); the power of him "whose Throne and Divinity are from eternity" and who had poor shepherds for his courtiers (Guéranger); in his human nature he counts a few hours of life, in the divine he is co-eternal with the Father (Schuster). |
| `dawn-communion`: Zach 9:9 adapted | Jerome, *In Zach.* II on 9:9-10 | D | *Hanc prophetiam evangelistae scribunt esse completam, quando Dominus ingressus est Jerusalem*; the king *qui omnium prophetarum vaticiniis repromissus est*; *Salvator, id est, Jesus*, as the angel said to the Virgin; *pauper*, or with the Seventy *mansuetus*, *qui cum dives esset, pro nobis pauper factus est*; and, of 9:10, there shall be no wars *Christi adventu et nativitate*. |
| same | Rupert III.21; Sicard V; Durandus VI.13 | L | The first wall is from the Hebrews, whose first-fruits the shepherds were; so the Communion speaks to the daughter of Sion, the Church from the Hebrews. |
| same | Schuster, p. 372 | L | St Matthew refers the prophecy to the entry on Palm Sunday, "but the Church finds striking analogies of humility, meekness and benignity" between that entry and "his first coming into the world". |
| `dawn-postcommunion` | Schuster, p. 372 | L | Paraphrase only. No Father read expounds it. Read in reading 3, marked editorial. |
| `day-introit`: Isa 9:6 (LXX title) | Jerome on 9:6 (above) | D | *magni consilii angelum*. |
| same | Honorius III.106 | L | The third Mass, at the third hour, the time of grace, *quando magnus consilii angelus … venit et diem aeternitatis attulit*. |
| same | Guéranger, vol. II p. 226 | L | "the Angel of the great Counsel; that is, he is the One Sent from heaven to fulfil the sublime Counsel … of the Most Holy Trinity". His kingly power as man comes "from the Cross that is, one day, to be upon his shoulders"; as God he is king from eternity. |
| `day-introit` with its verse | Rupert III.22; Sicard V; Durandus VI.13 | L | All three treat it at the third Mass, Rupert beside the prophecy Isa 52. |
| `day-introit` verse, `day-gradual`, `day-communion`: Ps 97:1-4 | Augustine, *En. in Ps.* 97.1-4 | D | *Cantate Domino canticum novum*: *Novus homo novit, vetus non novit*; the whole world sings it, in peace (97.1). *Notum fecit Dominus salutare suum*: the salutare is our Lord Jesus Christ, whom Simeon held (Lk 2:30), made known not to a part but to all (97.2). *Viderunt omnes fines terrae*: therefore *Jubilate* (97.4). |
| same | Honorius III.106 | L | *Graduale ex persona prophetarum cantatur*: God made his salvation, that is his Son, known to the Jews and revealed his justice, the same Son, to the nations. |
| `day-collect` | Honorius III.106; Guéranger, p. 226; Schuster, p. 375 | L | Paraphrase only. Honorius: mankind prays *ut se de jugo peccati eripiat*. Guéranger: that the new birth, "whereby the Eternal Son of God deigned to be born in time, may produce its effect in us, and work our deliverance". No Father read expounds it. |
| `day-epistle`: Heb 1:1-12 | Chrysostom, *Hom. 1 in Heb.* | D | To the fathers God spoke by prophets, "fellow-servants", to us by the Only-begotten; "the brightness of His glory" leads to "unapproachable light", then down again to the Incarnation. |
| same, Heb 1:5 | Chrysostom, *Hom. 2 in Heb.* | D | The begetting is eternal; the word "To-day" seems to him to be said "with reference to the flesh" (above). |
| same | Guéranger, p. 228 | L | "this to-day is the Day of eternity, a Day which has neither morning nor evening". |
| same | Durandus VI.13 | L | The Epistle and Gospel *leguntur de aeterna generatione*: *Filius meus es tu* (Heb 1:5). |
| `day-alleluia` (not Scripture) | Schuster, p. 376 | L | "The alleluiatic verse is borrowed from the Byzantine Liturgy." As the Father begat the Word in eternity, so to-day the Virgin gives birth; "not merely a material, but also a spiritual, light". |
| same | Rupert III.22 | L | *Lux magna descendit*, because the Word is God and true light, and came down in the cloud of the flesh. |
| `day-epistle`, `day-gradual`, `day-alleluia` with `day-gospel` | Rupert III.22 | L | He sets the prophecy (Isa 52:10), the Epistle, the Gradual and the Alleluia beside the Gospel, as all sounding with it. |
| `day-gospel`: Jn 1:11 | Augustine, *Tract. in Io.* 2.12 | D | *In sua propria venit*, because all these things were made through him; *Homines quos fecit*, and first the Jews, *quos primitus fecit super omnes gentes esse*. *Nemo enim salvus fiet, nisi qui Christum receperit venientem*. |
| `day-gospel`: Jn 1:1-14 | Augustine, *Tract. in Io.* 2.15-16 | D | *Ut autem homines nascerentur ex Deo, primo ex ipsis natus est Deus*; *ipsa nativitate collyrium fecit, unde tergerentur oculi cordis nostri, et possemus videre majestatem ejus per ejus humilitatem*. |
| same | Rupert III.22; Sicard V; Durandus VI.13 | L | The Gospel of the third Mass is *de aeterna*: *In principio*; Sicard: *Verbum caro factum est* shows the temporal; it is sung in the day because men of grace knew the divinity more fully through the temporal birth. |
| `day-offertory`: Ps 88:12, 15 | Augustine, *En. in Ps.* 88 s. 1.12-15 | D | *Tui sunt coeli, per quos praedicata est veritas … tua est terra, quae excepit veritatem* (s. 1.12). *Justitia et judicium praeparatio sedis tuae*: *Apparebit in fine justitia tua et judicium tuum: nunc occulta sunt ista* (s. 1.15). |
| same | Durandus VI.13 | L | He is the rich and mighty king to whom the Offertory says *Tui sunt caeli*. |
| same | Rupert III.22; Sicard V | L | Both ask why a chant of dominion, whose old verse is *Tu humiliasti*, is sung on the day of a birth. Rupert: it praises the glory of the incarnate Word, who despoiled hell; he quotes Jn 1:14, the day Gospel. |
| same | Honorius III.106; Schuster, p. 377 | L | It praises the divinity (Honorius); "the divine attributes of the Babe of Bethlehem" on the day when he hides his splendours under swaddling clothes (Schuster). |
| `day-secret` | Schuster, p. 377 | L | Paraphrase only: that we may be purified from all stain of sin. No Father read expounds it. |
| `day-postcommunion` | Guéranger, p. 231; Schuster, p. 377 | L | By his human birth he has given us "the pledge of their receiving a divine life" (Guéranger, of the Church's children). Schuster: "the author of our new birth in the sublimity of the divine regeneration"; "Jesus is born of woman in order that we may one day cease to be the children of woman and may be raised to the dignity of sonship to almighty God". No Father read expounds it. Its *divinae nobis generationis est auctor* is read in reading 3 beside Augustine, *Tract.* 2.15, marked editorial. |
| The day: why three Masses | Gregory, *Hom.* 8.1; Aquinas III q. 83 a. 2 ad 2; Durandus VI.13; Honorius III.104-106; Sicard V; Guéranger II p. 185; Schuster pp. 362-377; *Catholic Encyclopedia*, "Christmas" | J, L | Section 8.2. |
| The day: the Fathers' sermons | Leo, *Sermo* 21.1-3, 22.2, 26.2 | C, J | "Our Saviour, dearly-beloved, was born to-day: let us be glad" (21.1); the Word "remaining what He was and assuming what He was not" (21.2); "Christian, acknowledge thy dignity" (21.3); "being invisible in His own nature He became visible in ours" (22.2); "the birthday of the Head is the birthday of the body" (26.2). |
| same | Gregory Nazianzen, *Or.* 38.13 | C, J | "He assumes the poverty of my flesh, that I may assume the richness of His Godhead." |
| The day: the Church's choice of readers | *Breviarium Romanum*, Christmas Matins (Pustet 1888) | C | Lessons iv-vi from Leo, *Sermo* 21; vii from Gregory, *Hom.* 8 on Lk 2:1-14; viii from Ambrose, *In Lc.* II on Lk 2:15-20; ix from Augustine, *Tract. in Io.* 1. |

### 4.1 Further witnesses: Greek Fathers, Bellarmine, Cassiodorus, Prosper, Bede and others

Greek is paraphrased; the English registered beside it is a machine aid and is not quoted.

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| `night-introit`: Ps 2:7 | Bellarmine | D | "Three generations are here alluded to": eternity, "on the day of your birth", the resurrection. |
| same | *Expositiones* attributed to Athanasius | D | "You are" of the birth before the ages, "today" of the birth in time (bracketed in the print). |
| `night-gradual`, `night-communion`: Ps 109:3 | Chrysostom, *Exp. in Ps.* 109.5-6 | D, J | The rule is in the Son by nature, and he cites Isa 9:6 (the day Introit). The womb and the morning star are not said of the birth in the flesh; the first shows a true birth, the second that it was before the star existed. The splendour of the saints is theirs now and on the last day. |
| same | Bellarmine | D | The last day; the consubstantial Son begotten before all creatures. |
| same | Augustine, *En. in Ps.* 109.12-15 | D | *Tecum principium* and *in splendore sanctorum* are of the end, when the just shine like the sun and the Father is seen with the Son. |
| same | Prosper; the attributed *Expositiones* | D | Prosper: the Father's substance before time; or, if the prophet speaks in his own person, the virgin's womb before daybreak, because Mary came of David's stock. *Expositiones*: the day of power is the time of the judgment or the time of his birth; the splendours are the angels who sang on the night of the birth. At *ex utero* the Father makes the Only-begotten's birth in the flesh his own (οἰκειοῦται τὴν κατὰ σάρκα γέννησιν); and he says, before this visible world and its light I have begotten you, where "womb" shows that the birth is genuine. |
| `night-gradual` verse: Ps 109:1 | Bellarmine | D | Said to the Messiah ascending into heaven: equality with the Father, always his as God and received as man after the humiliation. |
| `night-epistle`: Tit 2:11-15 | Aquinas, *Super Tit.* 2 l. 3 | D, J | Grace and teaching appeared in Christ's nativity, with *Populus qui ambulabat in tenebris* (Isa 9:2, the dawn Introit) and *Et videbunt omnes fines terrae salutare Dei nostri*. That is Isa 52:10, in the future tense, after Isa 40:5, and not Ps 97:3, whose *Viderunt* the day Gradual and Communion sing; the psalm has the same words. *primus adventus fuit humilitatis*. |
| `night-gospel`: Lk 2:1-14 | Ambrose II.36, 40-42 | D, J | The census is of souls (36). *At uero de caelesti generatione si quaeris, lege euangelium sancti Iohannis* (40): he joins the night Gospel to the day's. *Ille in praesaepibus, ut tu in altaribus* (41). Seen in swaddling clothes, not seen in heaven (42). |
| same | Bede, *In Lc.* on 2:7, 2:13-14 | D | The bread of angels laid in a manger; peace to men and glory to God, *Quia vero Deus et homo nascitur*. |
| same | Cyril, *Serm. 1-2 on Luke* | D, J | Firstborn and Only-begotten, with Heb 1:6 (the day Epistle); our brother, that we may be sons; the manger and the bread from heaven; Christ our peace. |
| `night-offertory`: Ps 95:11, 13 | Bellarmine | D | He comes to redeem in mercy, and again to judge in justice. At verse 9, where the summons to creation begins: "Some will refer this passage to the first, others to the second, coming of Christ; but we see no reason why it should not take in both" (the Latin, section 4.2, says more). |
| same | Cassiodorus | D | Both clauses are of the judgment (section 7.10). |
| same | Augustine 95.12; the attributed *Expositiones* | D | The heavens are the preachers and the earth the hearers (Augustine); the heavens are the powers who sang the *Gloria* (*Expositiones*). |
| `night-offertory`, `dawn-introit`, `day-introit`: Ps 95:11; Isa 9:2, 9:6 | Gregory Nazianzen, *Or.* 38.1-3 | J | A sermon on the feast of the birth, which uses the verses and does not expound them. 38.1: "Let the heavens rejoice, and let the earth be glad, for Him Who is of heaven and then of earth", with Ps 95:1 and without *quoniam venit*. 38.2: "The people that sat in the darkness of ignorance, let it see the Great Light of full knowledge" (the words of Isa 9:2, where the web text prints the reference 9:6); then "unto us a Child is born", the government on his shoulder, "for with the Cross it is raised up", and "The Angel of the Great Counsel of the Father". 38.3: "God was manifested to man by birth". |
| `dawn-introit`: Isa 9:2 | Cyril of Alexandria | D | He quotes Mt 4:13-22 and Jn 1:43 and following: the light shone when Christ dwelt at Capharnaum and called the Galilean fishermen, and went on to the nations. It is the light through Christ and the Gospel, for those sick with ignorance of God, and at last for the whole world. He does not refer the verse to the birth (section 7.12). The yoke taken away (9:4) is the yoke of sin, Satan's tyranny, and he says this chiefly of the nations; for those of Israel he understands also the Law's heavy burden (Acts 15:10), and the rod as the rapacity of their leaders. |
| same | Aquinas, *Super Tit.* 2 l. 3 | J | He quotes the verse of the teaching that came with the grace that appeared in Christ's nativity (above). |
| `dawn-introit`, `day-introit`: Isa 9:6 | Cyril of Alexandria | D | Born for us, not for himself; the shoulder is strength, though the cross is a sense to be respected; the Angel of great counsel makes known the Father's counsel. |
| `dawn-introit`: Lk 1:33 | Bernard, *Super Missus est* 4.2 | D | *Quaerenda est ergo domus aeterna Jacob*; he reigns *nunc quidem per gratiam et in aeternum per gloriam*. |
| same | Bede, *In Lc.* on 1:32-33 | D, J | The house of Jacob is the whole Church; joined to Isa 9:7. |
| `dawn-alleluia`, `dawn-offertory`: Ps 92:1-2 | Bellarmine; the attributed *Expositiones* | D | The reign began with creation or with the redemption, but he who reigns is from everlasting; if of the redemption, he began to reign at the resurrection and was clothed with the beauty of his glorious body (Bellarmine); of the first coming, whose beauty is our salvation through the flesh he took (*Expositiones*). |
| `dawn-epistle`: Tit 3:4-7 | Aquinas, *Super Tit.* 3 l. 1 | D | *Humanitas* is the human nature or the virtue; regeneration gives a share in the divine nature and renewal puts off the old; baptism has its power from Christ's humanity and passion. |
| same | Bernard, first Christmas sermon | J | God's goodness and kindness "became especially manifest in His incarnation". |
| `dawn-gradual`: Ps 117:23, 26-27 | Chrysostom, *Exp. in Ps.* 117.5-6 | D, J | The corner joins two peoples. *Benedictus qui venit* is the cry of those who see him on the clouds. On *illuxit nobis* he quotes Tit 2:11-13 (the night Epistle) and speaks of the virgin's womb. |
| same | Bellarmine; Prosper; the attributed *Expositiones* | D | The palms, the passion and the resurrection, and at 117:27 "the light of his mercies" (Bellarmine); the Mediator shone on us, giving us to understand what he gave us to believe (Prosper). The *Expositiones* take the corner stone of the joining of two peoples (117:22-23) and *Benedictus qui venit* of the cry at Jerusalem; it is 117:24, which is not appointed, that they give to the day of the resurrection, and they say nothing on *illuxit nobis*. |
| `dawn-gospel`: Lk 2:15-20 | Bede, *In Lc.* on 2:15-19 | D, J | *Non dixerunt, Videamus puerum*, but the Word that was made, joined to Jn 1:1 and 1:14; Christ found in the Scriptures as in a manger; simple men as heralds; Mary compares. |
| `dawn-communion`: Zach 9:9 | Cyril of Alexandria | D | The king will be shown with flesh; our nature crowned with adoption; then the entry into Jerusalem, the riding on the colt as the call of the nations. |
| `day-introit` verse, `day-gradual`, `day-communion`: Ps 97:1-4 | Bellarmine; Cassiodorus; the attributed *Expositiones* | D | The Saviour he sent, whom the ends of the earth saw by faith as the fruit of the apostles' preaching; and at 97:1 the first of the wonders is that he was "conceived of the Holy Ghost, born of a virgin" (Bellarmine); the new song is of the Lord's Incarnation, and the *salutare* is he whom Simeon held, seen with the mind, but the call *iubilate Deo, omnis terra* (97:4) *ad iudicium Domini competenter … referuntur*, and *omnis terra* is the universal Church (Cassiodorus); the first coming (*Expositiones*). |
| `day-epistle`: Heb 1:6-13 | Chrysostom, *Hom. 3 in Heb.* | D | The throne shows that the Son is no slave and no creature; he made the heavens, and when they are changed he remains. |
| `day-gospel`: Jn 1:3-5 | Augustine, *Tract.* 1.16-18; Chrysostom, *Hom. 5 in Io.*; Cyril, *In Io.* I | D | Section 7.8. |
| `day-gospel`: Jn 1:12-14 | Augustine, *Tract.* 2.13; Chrysostom, *Hom. 11 in Io.*; Cyril, *In Io.* I | D, J | *Unicus natus est, et noluit manere unus*, with Ps 2:7-8, the night Introit (Augustine); God's true Son became a son of man to make men sons of God (Chrysostom); sons by grace, while Ps 109:3 is said properly of the Son (Cyril). |
| `day-offertory`: Ps 88:12, 15 | Bellarmine; Cassiodorus; the attributed *Expositiones* | D | Mercy goes before the throne (Bellarmine); the throne seen prepared at the judgment (Cassiodorus); as he is Lord of the sea, so he is maker of the heavens and of the whole earth (*Expositiones*, on 88:12). |
| The day | Augustine, *Sermo* 191.1 | C | *qui de Patre natus, non a Patre factus erat, factus est in matre quam fecerat*. |

### 4.2 Further witnesses: Aquinas's lectures, Bellarmine's Latin and Lapide

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| `night-introit`, `night-alleluia`, `day-epistle`: Ps 2:7 in Heb 1:5 | Aquinas, *Super Heb.* 1 l. 3 | D, J | *ista generatio non est temporalis, sed aeterna*; *hodie, id est, in aeternitate*; "to-day" for permanence, "I have begotten" for perfection. He quotes *ex utero ante Luciferum genui te* (the night Gradual) beside it. Then: *Posset etiam hoc exponi de generatione temporali*. He goes on to *Ego ero illi in patrem*, which he takes of Christ *secundum humanitatem*. The Gloss gives those words to Isaiah, and he finds nothing like them there *nisi illud: et filius datus est nobis* (Isa 9:6, the day Introit); the words themselves he finds in 2 Reg 7:14 and 1 Par 22:10. So Isa 9:6 is not his witness to the eternal birth. |
| `night-introit`, `night-alleluia`, `day-epistle`: Ps 2:7 | Bellarmine, *Explanatio in Psalmos*, Latin (1874), I, printed p. 16 | D, J | *Sunt autem tres hujus loci expositiones, et omnes litterales, et intentae a Spiritu Sancto.* The eternal generation, from Heb 1:5, which *non potest intelligi de generatione aliqua creata*, with *Ex utero ante luciferum genui te*. The resurrection, from Acts 13. The birth in the flesh, which he gives to Cyprian, *et colligitur ex introitu Missae in nocte ejusdem Natalis. Ecclesia enim accommodat verba Psalmi hujus ad mysterium nativitatis secundum carnem*. The abridged English leaves out the Introit. He gives the second to Hilary and Chrysostom; Chrysostom, *Hom. 2 in Heb.*, does not say so where read. |
| `night-gradual`, `night-communion`: Ps 109:3 | Bellarmine, Latin (1874), II, printed pp. 255-256 | D | The eternal generation is *communis expositio Patrum*. *S. Augustinus addit aliam expositionem minus principalem*: David says to Christ, his son in the flesh, I begot you of the womb of the Virgin Mary, my daughter, *id est, media nocte*. Tertullian also expounds it of the Virgin's childbearing, but gives *genui te* to God. The abridged English leaves both out. |
| `night-offertory`: Ps 95:9 and 95:11-13 | Bellarmine, Latin (1874), II, printed pp. 152-153 | D | Two statements. At verse 9 the prophet, seeing the King come, summons the nations, earth, heaven and sea to joy. Some refer this to the second coming, others to the first, *quando venit quaerere, et salvum facere quod perierat* (Lk 19:10); Jerome, Augustine, Theodoret and Euthymius to both, *quod et nobis probabilius esse videtur*. There too: *Dominus adveniens regnum suum auspicatus est*, the reign by faith in men's hearts. At verses 11-13: *Primus enim adventus omnia consecravit; secundus omnia glorificabit.* The same four refer *quia venit* to the first coming, to redeem in mercy, and *quoniam venit judicare terram* to the second; but to refer both to the judgment *est simplicior et fortasse magis litteralis expositio*. He does not reconcile the two statements, and he does not name the birth. The abridged English weakens the first (section 4.1) and leaves the second out. |
| `night-introit`, `night-alleluia`, `day-epistle`: Ps 2:7 in Heb 1:5 | Lapide on Heb 1:5 | D | Reports Theodoret, Hilary, Origen, Cyril, Ambrose and Athanasius for the birth as man, and prefers (*melius et aptius*) Augustine, Chrysostom, Theophylact, Anselm and Thomas for the eternal birth. He too counts Chrysostom for the eternal. He adds that Ambrose, Hilary, Chrysostom and Jansenius expound the words of the resurrection as well (*non tantum de generatione Christi humana et divina, sed etiam de resurrectione Christi*), and that Paul seems to do so in Acts 13:33; *Sed alia ibi est mens et argumentatio S. Pauli*. Hilary, where read here (2.30), is of the resurrection, and rests it on that verse of Acts. What was found of the names in his first list is said in section 8.1. |
| `dawn-introit`: Isa 9:2 | Lapide on 9:1-2 | D | Beside the Assyrian wars the prophet means a higher sense: *Christus jam natus homo*, beginning his office, first preached in Galilee. This is shown *ex S. Matthaeo … de Christo incipiente praedicare*. The great light is *Evangelicam veritatem, et Christum ipsum qui est lux mundi*. He names Jerome, Cyril, Basil, Procopius and Chrysostom for the preaching in Galilee; the last three were not checked. |
| `day-introit`, `dawn-introit`: Isa 9:6 | Lapide on 9:6-7 | D | Reports a homily printed under Eusebius of Emesa's name, which he gives rather to Eucherius, that divides the verse: *Natus est … nobis, qui sibi erat; datus est ergo ex divinitate, natus ex virgine*; and Isidore, *De fide* I.6, for the like. Neither was checked. He counts *magni consilii Angelus* as a further name the Seventy add, or as their rendering of *consiliarius* (this second statement is English in the Latin file the library holds, and is not quotable as his Latin). |
| `dawn-introit`: Lk 1:33 | Lapide on Lk 1:33 and on Isa 9:7 | D | Gabriel alludes to Isa 9:6-7, or cites it. |
| `dawn-communion`: Zach 9:9 | Lapide on 9:9 | D | It is certain that the verse is to be taken literally of Christ's solemn entry into Jerusalem. |
| `night-gospel`, `dawn-gospel`: Lk 2:12, 2:15 | Lapide | D | The first coming was in humility, the second will be in majesty; *hoc verbum* is *hanc rem tam novam et miram*, that is the Word incarnate and the Messiah born; Bede, he says, expounds it *symbolice* of the divine Word. |
| `day-gospel`: Jn 1:3-4 | Aquinas, *Super Io.* 1 l. 2; Lapide on 1:3-4 | D | Section 7.8. |
| `day-gradual`: Ps 97:3 with Isa 52:10 | Rupert III.22; Aquinas, *Super Tit.* 2 l. 3 | L, D | Rupert reads the prophet's *salutare Dei nostri* and the Gradual's together. Aquinas quotes the prophet at Tit 2:11 and does not name the psalm (section 4.1). |

### 4.3 Further witnesses: the sweep of 24 December 2026

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| `dawn-offertory`: Ps 92:2; with `night-gradual`, `night-communion`: Ps 109:3 | Augustine, *En. in Ps.* 92.6 | D, J | God's seat is the soul at rest, just and humble (Isa 66:2). *Ex illo*, "from then": from the sixth day, *id est, tempore hujus mundi sexto, venit Dominus in carne. Ex illo ergo, plane ex illo secundum hominem, ex illo ex utero*. He sets beside it *In splendore sanctorum ex utero … id est, ut illuminentur sancti, ut videant Deum in carne; et purgetur cor, unde videatur in divinitate*. *Ante luciferum genui te* was added *ne putares Christum a tempore esse coepisse ex quo natus est*; it is *ante omne quod illuminatur*, or before every spirit that is enlightened. So here too: lest one *intendens diem nativitatis Domini ex quo natus est* think that he began then, the psalm says *A saeculo tu es … Ergo, o tu qui ex illo videris natus, ex aeterno es.* He names no change of speaker. Coxe's English ("O Thou who seemest to be born 'from thence,' Thou art from everlasting!") leaves out the comparison with Ps 109. |
| `dawn-gradual`: Ps 117:27; `night-gradual`, `night-communion`: Ps 109:3 | Athanasius, *Ad Marcellinum* 5 | J | The psalms sing of the Saviour's coming, and that he will come as God, for which he quotes Ps 49:3 and Ps 117:27; that the one who comes is the Word (Ps 106:20); and the Father's voice, for which he quotes Ps 44:2 and Ps 109:3, the Father's offspring being his Word and Wisdom. He quotes the verses and does not comment on them singly. |
| `night-gradual`, `night-communion`: Ps 109:3 | Ambrose, *De interpellatione Iob et David* 4.25 | D | *pater autem dicit: ex utero ante luciferum genui te*. The Father did not cast forth the Son, who never went out from him and is joined to him *eiusdem substantiae unitate*. The passage expounds Ps 21:10-11. |
| `night-gradual`: Ps 109:1, 3 | *Apologia David altera* 25-26, printed as Ambrose's | D | Not Solomon, but he *qui corpus suscepit, non qui coepit a corpore, qui ante luciferum genitus est, id est ante omnium luminum claritatem* (25); *audit quasi homo, sedet quasi dei filius* (26). The authorship was not examined. |
| `dawn-alleluia`, `dawn-introit` verse: Ps 92:1 | Ambrose, *De patriarchis* 45 | D | He gives what he has: *dominus regnauit, decorem induit. induit enim decorem ecclesiae gratia, quae in illo lauacro deponens foeditatem omnium delictorum splendore gratiae caelestis enituit*. |
| `day-introit`: Isa 9:6 | Ambrose, *De patriarchis* 31 | D | On Issachar's shoulder (Gen 49:15): *cuius principium super umerum eius, hoc est super corporis passionem diuinitatis potestas uel crux supereminens corpori*. |
| `day-introit`, `dawn-introit`: Isa 9:6 | Bernard, *Super Missus est* 3.13-14 | D | *Nobis, inquam, non sibi, qui utique ante tempora multo nobilius natus ex Patre, nasci temporaliter non indigebat ex matre*; nor for the angels. *Nobis ergo natus, nobis et datus, quia nobis necessarius* (13). *Studeamus effici sicut parvulus iste … Ipsum offeramus propitiationem pro peccatis nostris; quoniam ad hoc ipse natus et datus est nobis* (14). |
| `dawn-gradual`: Ps 117:27 | Hesychius of Jerusalem, fragments on Ps 117 | D | The prophet marvels at the Incarnation: the Lord's coming into a virgin's womb and living among men. Support. |
| `night-introit`, `night-alleluia`: Ps 2:7 | Eusebius of Caesarea on Ps 2 | D | "Today" is a word of time, and is said of the begetting in time according to the dispensation; for of the begetting without beginning David says "From the womb before the morning star". The Son does not then receive a beginning of being. One born again through baptism likewise becomes God's child. Support. |
| `night-gradual`, `night-communion`: Ps 109:3 | Eusebius of Caesarea on Ps 109 | D | He gives Aquila, Symmachus and the fifth edition, which have "dew of your youth" and no "I begot thee", and judges that by these the verse seems to signify the birth in the flesh, not of a man's seed but of the Holy Spirit. So on Ps 2 he takes the verse of the eternal begetting, and here, from the other versions, of the birth in time. Support. |
| `day-introit`: Isa 9:6 | Eusebius of Caesarea, *Eclogae propheticae* 4.7 | D | He sets the Seventy's one title beside the names in Aquila, Symmachus and the Hebrew. Support. |
| `day-gospel`: Jn 1:3-4 | Augustine, *De Genesi ad litteram* 5.14 | D | Section 7.8. |
| `day-gospel`: Jn 1:12-14 | Chrysostom, *Hom. 10* and *12 in Io.* | D | *Hom.* 10: the mystical birth and the cleansing of former sins come from baptism, and it is called a *power* to become children of God because zeal is needed to keep the image stamped in baptism unstained. *Hom.* 12: we beheld his glory, which we could not have borne had he not appeared to us in a body like ours. |
| `dawn-communion`: Zach 9:9 | Augustine, *De civitate Dei* XVIII.35 | D | *Hoc quando factum sit, ut Dominus Christus in itinere iumento huius generis uteretur, in euangelio legitur*, where the prophecy is recalled *ex parte*. He heads the verse *de Christo et ecclesia*. |
| `night-epistle`, `dawn-epistle`: Tit 2:11, 3:4-5 | Lapide on Titus | D | 2:11: the grace is God's mercy shown in the Incarnation, or the Incarnation itself, or the Saviour incarnate; the Greek he reads has "saving grace", where the Latin has *Salvatoris nostri*. 3:4: *humanitas* is not the assumption of human nature, *ut explicat D. Thomas*, for the Greek is God's love for men; the *Salvator* here is the Father. 3:5: the laver of regeneration is baptism. Support. |
| `day-gospel`: Jn 1:14 | Gaudentius of Brescia, *Tract.* 13 (PL 20, 933-943), a sermon for the Lord's birthday | D | *Nam licet Verbum caro factum sit … tamen quia permanet esse quod ante hominem fuerat, additur statim, et habitavit in nobis*. *Sic ergo coepit esse quod prius non erat, ut non desisteret esse quod erat*; no other was born of Mary than the one who is God's Son. Born today of the Virgin, he restored man's image, which the serpent had corrupted, *ut cujus opifex a mundi principio fuerat, esset in consummatione saeculi reparator*. The greater part of the sermon is on Judas and on alms. |
| same | Augustine, *Sermo* 293.5, for the birth of John the Baptist | D | *Suscepit quod nos eramus, ne remaneremus quod eramus: sed quod nos eramus natura, non culpa … homo apparuit inter homines, latens Deus.* |
| `day-gospel`, `day-epistle`: Jn 1:1, 1:14; Heb 1:1 | Bernard, *Super Missus est* 4.11 | J | On Mary's *fiat*: *Verbum quod erat in principio apud Deum, fiat caro de carne mea*; then *multifariam multisque modis olim Deus locutus est Patribus in prophetis*, in ear, mouth and hand, and she asks that it be in her womb. |
| `dawn-introit`: Lk 1:33; with `day-gradual`: Ps 97:2; `day-gospel`: Jn 1:14 | Irenaeus, *Adv. haer.* III.10.2 (English) | D, J | No one but Jesus Christ can reign "uninterruptedly over the house of Jacob for ever"; he became "the Son of man for this purpose, that man also might become the son of God". Later in the section he quotes "God hath made known His salvation" (Ps 97:2), and says that Christ is salvation "as being flesh", for the Word was made flesh. |
| `dawn-introit`: Lk 1:33 | Ambrose, *Exp. in Lc.* II.13 | D | *qui ubique est et erit semper, quia regni eius non erit finis*. |
| same | Eusebius of Caesarea, *Ad Stephanum* 15 | D | The throne of David is the everlasting throne promised in Ps 88, given to the one born of the Virgin; the house of Jacob is all who are called to adoption. Support. |
| `day-offertory`: Ps 88; with `dawn-introit`: Lk 1:33 | Bellarmine on Ps 88:4-5 (abridged English) | J | The promise to David's seed is of Christ alone; he sets Isa 9:7 and Gabriel's words beside it. The two verses are not appointed. |
| `dawn-introit`: Isa 9:6 | Bernard, second sermon for the Circumcision, 4-5 (read in the registered Spanish) | D | The name Jesus is poured out in all the names of Isa 9:6, and he could not be Saviour if one were wanting: God in forgiving, Father of the world to come because through him we rise to immortality, Prince of Peace because he reconciles us with the Father. |
| same | Aquinas, *ST* III q. 37 a. 2 ad 1 | D | The names show *via et terminus nostrae salutis, inquantum scilicet admirabili divinitatis consilio et virtute, ad haereditatem futuri saeculi perducimur, in quo erit pax perfecta filiorum Dei, sub ipso principe Deo*. |
| `day-introit`: Isa 9:6 | Augustine, *Tract. in Io.* 24.7 | D | Section 7.3. |
| `day-introit`, `dawn-introit`: Isa 9:6 | Eusebius of Caesarea, *In Is.* on 9:4-7 | D | The yoke is the devil's power; the child's rule is the Church's spread and his place above every power (Eph 1:19-21), and his peace has no end. He quotes 9:6 without comment on the birth or the title. Support. |
| `night-gradual`: Ps 109:3; with `day-introit`: Isa 9:6 | Hesychius of Jerusalem, fragments on Ps 109 | J | On *Tecum principium* he quotes Isa 9:6: the rule is the cross carried on the shoulders. Nothing on *ante luciferum*. Support. |
| `dawn-introit`: Isa 9:2 | Ambrose, *Exp. in Lc.* IV.43; Chrysostom, *Hom. 14 in Matth.* 1; Eusebius, *In Is.* on 9:1-3 (support) | D | Section 7.12. |
| `night-introit`: Ps 2:7 | Augustine, *Quaest. in Hept.* I.59 | D | Section 7.1. |
| `night-introit` verse: Ps 2:1 | Bellarmine on 2:1-2 (abridged English) | D | The first of the Messiah's persecutors was Herod, when "All Jerusalem was troubled with him" (Mt 2:3); then Pilate, and after the resurrection the emperors. |
| `night-gradual`, `night-communion`: Ps 109:3 | Augustine, *Tract. in Io.* 3, on Jn 1:15 | D | *audi vocem Patris ad Filium, Ante luciferum genui te. Qui ante luciferum genitus est, omnes ipse illuminat.* |
| same | Athanasius, *Ad Marcellinum* 26 | D | Pss 44 and 109 show his true begetting from the Father and his coming in the flesh. In the same section he names Ps 2 for the plot against the Saviour, and Pss 92, 95, 97 and 98 for the benefits that came to us through his sufferings. He speaks of whole psalms, and ties the last group to the Passion and not to the birth. The OCR has damaged its numbers, which are taken from the passage record. |
| `night-gospel`: Lk 2:5-7 | Cyril of Alexandria on Luke, Greek, in the Codex Zacynthius, scholium 075-1 | D | Christ, firstfruits and second Adam, was born of the Spirit, that he might send the Spirit's grace to us, who were to have our rebirth from God through the Spirit, first in him. |
| `night-offertory`: the words of Ps 95:13 at Ps 97:9 | Bellarmine on Ps 97:9 (abridged English) | D | Section 7.10. |

### 4.4 Further witnesses: the collected volumes

Read on 24 December 2026 (section 3). English is the translators' of the ANF and NPNF volumes; Latin from uncorrected
OCR is quoted only where it is clear, with the spelling normalised.

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| `night-introit`, `night-alleluia`: Ps 2:7 | Cyprian, *Testimonia* II.8 | D | Under his own heading, "That although from the beginning He had been the Son of God, yet He had to be begotten again according to the flesh", the first proof is "In the second Psalm: 'The Lord said unto me, Thou art my Son; this day have I begotten Thee'", with Ps 2:8, then Lk 1:41-43, Gal 4:4 and 1 Jn 4:2-3. So a Father and martyr applies the Introit's verse to the birth in the flesh, as his own view, and in the same sentence confesses the Son who was from the beginning. It is a collection of proofs: he does not comment on "this day". |
| same | Ambrose, *De fide* V.1.24 | D | Arius noted the word "to-day", not "yesterday", "referring this which was spoken of the assumption of our flesh to the eternity of the divine generation", and he quotes Acts 13:32-33 for it. Of Heb 13:8 he then says: "'Yesterday' on account of His eternity; 'to-day' on account of His taking to Himself a human body." His own view, stated against Arius while he expounds that verse of Hebrews. |
| same | Ambrose, *Enarr. in Ps.* 40.35 | D | On *suscepisti me* (Ps 40:13). The Father took him up as he rose, *suscepit eum resurgentem*, and he returned spotless to the Father; *unde dicit ei pater: filius meus es tu, ego hodie genui te, hoc est: generationis meae in te priuilegium recognosco*. So the Father says the verse to the risen Son, and it acknowledges his begetting. Ambrose does not call the resurrection a birth. |
| same | Cyril of Jerusalem, *Cat.* XI.5 | D | "Now this to-day is not recent, but eternal: a timeless to-day, before all ages", and he sets Ps 109:3 beside it. |
| same | Augustine, *Conf.* XI.13.16; *Enchiridion* 49; *In epistulam Iohannis* 2.5 | D | "Thy today is eternity; therefore didst Thou beget the Co-eternal, to whom Thou saidst, 'This day have I begotten Thee.'" The voice heard after the baptism was not of that day but of "the one day of an unchangeable eternity" (*Enchiridion*, English). On 1 John: *Ab aeterno Patre genitus, ex aeternitate genitus, in aeternitate genitus*; there he adds *Ante luciferum genui te*, that is before heaven and earth, with Jn 1:3. |
| same | Aquinas, *Super Ps.* 2 | D | The verse does not wholly fit David, *et ideo intelligitur de Christo*; it is of the eternal generation; *hodie* means *aeternaliter*, for the word signifies presence. |
| same | Justin, *Dial.* 88; Methodius, *Symp.* VIII.9; Hilary, *De Trin.* XI.18 | D | All three hear the verse as the Father's voice at the Jordan. Justin: his generation takes place for men when they come to know him. Methodius: he who was before the ages in heaven was willed to be begotten on the earth, "that is, that He who was before unknown should be made known". Hilary: it testifies "the sanctification of His flesh". |
| `night-introit` with `night-gradual`: Ps 2:7 and the words of Ps 109:3 | Ephrem, *Hymns on the Nativity* XVIII.8 (English) | J | David "sings of Him 'Thou art My Son and I—this day have begotten Thee' in the glories of holiness", and "On His day watch thou". He brings the verse to the watch of the feast, and does not say which birth it names. |
| `night-introit`, `dawn-introit`, `day-gradual`: Ps 2:7-8; Isa 9:2; Ps 97:2 | Leo, *Sermo* 29.3 | J | On the feast he quotes the three together, of the Gentiles' faith and of our adoption: *in adoptantis nos misericordia gloriemur*. He does not say which birth *hodie* names. |
| `night-gradual`, `night-communion`: Ps 109:3 | Tertullian, *Adv. Marcionem* V.9; *Adv. Praxean* 7, 11 | D, J | Against Marcion: the Lord "was born at night, that so it might be 'before the morning star'", as the star shows and the angel's word to the shepherds (the night Gospel); "Perhaps, too, there was a mystic purpose", since he was destined "to be the light of the truth amidst the dark shadows of ignorance"; "from the womb" is "from a womb only, without a man's seed". Against Praxeas he quotes this verse and Ps 2:7 of the Word's coming forth from the Father before all things. Support only (section 5). |
| same | Athanasius, *Oratio* IV.24, 27-28 | D | Against those who refer the words to Mary and to a birth by night: they speak of what was before the Word took flesh. Paraphrased: the OCR was not collated. The volume's editor holds the place and authorship of this fourth Discourse in doubt, so nothing rests on it alone. |
| same | Justin, *Dial.* 63 and 83 | D | He quotes the splendours, the womb and the morning star as one saying to Christ. It shows, he asks, does it not, that he was "from of old", and that the Father "intended Him to be begotten by a human womb"? |
| same | Ambrose, *De fide* I.89, IV.88-89 | D | The Father's word of the true generation; the "womb" is no bodily womb but the hidden sanctuary of the Father's being. |
| same | Bernard, *De aquaeductu* 1-2; *In Cantica* XXII.3, XLV.9 | D | *In splendoribus sanctorum, inquit, ex utero ante luciferum genui te. Verum id quidem Pater. At mater sane eumdem ipsum in splendore non genuit, sed in umbra*, the shade with which the Most High overshadowed her. He joins the splendours to the eternal birth, as the Missal's pointing does. The sermon is for Mary's birthday. On the Canticle he uses the words so too. |
| same; `day-gospel`: Jn 1:1-2 | Jerome, *In Michaeam* II on 5:2 | D | On the prophecy of Bethlehem: the taking of flesh does not hinder the divine majesty, *de me enim natus est ante omnia saecula*; and to him God said *Ante Luciferum genui te*. |
| same | Augustine, *De Trin.* I.12.24; *Sermo* 194.4 | D | *De Trinitate*: "before all times and temporal things". The Christmas sermon: we cannot yet contemplate that he was begotten of the Father *ante luciferum*; let us keep that he was born of the Virgin in the hours of night. |
| The two births on this day | Augustine, *Sermo* 190.2 | C | *Diem ergo istum, Christiani, non divinae nativitatis celebremus, sed humanae*, by which he was fitted to us, that through the invisible made visible we might pass from things visible to things invisible; *Debemus enim fide catholica retinere duas esse nativitates Domini*. |
| `night-gospel`, `dawn-gospel`, `day-gospel`: Lk 2 and Jn 1:1-14 | Bede, *Hom.* I.7, for the Lord's birthday | D, J | Having learned the birth in time from Matthew and Luke, he turns to John for the Word's eternity. The light that cannot be seen put on flesh in which it could be seen. *Unicus ex Patre natus est, et noluit remanere unus*: he was made son of man, *ut per hoc homines in Dei filios transferret*. The human birth is honoured each year, and both natures always: *Divinam, per quam creati sumus, cum non essemus; humanam, per quam recreati sumus, cum perditi essemus*. |
| `day-introit`, `dawn-introit`: Isa 9:6 | Ambrose, *De fide* III.8.54-58; *De excessu fratris* I.12 | D, J | He divides the two clauses: "Though born of the Father, yet is He not born, but given to us"; what was born to us is "a child of the Virgin, a body from Mary". "On the one hand, a gift from earth—on the other, a gift from heaven—and both are One Person". He quotes the angel of Lk 2:11 beside it. In the funeral discourse: "In the word Child is an indication of age, in that of Son the fulness of the Godhead." The government on the shoulder is the Cross (*De fide* III.7.53). |
| `dawn-introit`: Isa 9:2 with 9:6; `day-gospel`: Jn 1:14 | Ambrose, *Enarr. in Ps.* 1.33 | D, J | He quotes Isa 9:2 as spoken now to those who hear the New Testament. Whence such brightness? The prophet answers *quoniam puer natus est nobis*; *puer, quia ortus ex uirgine est, filius, quia ex deo natus tantae auctor est lucis*; *nobis natus est, quia uerbum caro factum est et habitauit in nobis*. So the great light has the child of 9:6 for its author. |
| `dawn-introit`: Isa 9:2 | Leo, *Sermo* 25.3-4 | D | The showing of the eternal brightness is the mission *qua Christus mundo apparuit*: he took away the blindness of ignorance, and, as it is written, on those who sat in darkness *lux orta est*. That mission is what the Apostle says, *misit Deus Filium suum, factum ex muliere* (Gal 4:4); *Quid vero hoc est, nisi Verbum carnem fieri*, and to be born of the Virgin? He quotes the verse as Mt 4:16 has it. |
| `dawn-introit`, `day-epistle`, `day-gospel`: Isa 9:2; Heb 1:1; Jn 1:10 | Aquinas, *Super Io.* 1 l. 5 | D, J | Three reasons why God willed to be incarnate. The first is men's darkness: *Venit ergo in carnem Deus, ut tenebrae possent apprehendere lucem*, with Isa 9:2; the second, that the prophets' witness did not suffice, with Heb 1:1; the third, that creatures did not suffice to lead men to the Creator. |
| `dawn-introit`, `day-introit`: Isa 9:2, 9:6, with `night-gospel`: Lk 2:10-11 | Aquinas, *Super Is.* 9 | D, J | By the letter he takes 9:2 of Judah's comfort in the time of Sennacherib. 9:6 is of the Saviour, *Recepimus autem in natura nostra, in nativitate*, with the angel's *natus est vobis hodie Salvator*; the shoulder is the cross; David's throne is the Church. The Seventy put *Magni consilii Angelus* for the names. Christ is called *parvulus* in his birth for his age, and for his poverty (2 Cor 8:9). |
| `dawn-introit`, `day-introit`: Isa 9:6-7 | Cyril of Jerusalem, *Cat.* XII.24; Bernard, *De diversis* LIII; Hilary, *De Trin.* IV.23-26; Ephrem, *Hymn* I | D | Cyril: "at first He was the Son of God, then was given to us"; "of the kingdom of the Son of God there is no bound". Bernard: *Admirabilis est in nativitate*, and so through the names to *princeps pacis in perpetua beatitudine*. Hilary: the Son is called the Angel of great counsel for the ministry of declaring it, and is God in name and nature. Ephrem: "To-day was born the Child, and His name was called Wonder!" |
| same | Alphonsus Liguori, Discourse VI (English) | D | The King "is come to reign in the hearts of men by suffering and dying for their love"; he sets the angel's word to the shepherds beside Isa 9:6. |
| `dawn-introit` verse, `dawn-alleluia`: Ps 92:1; `night-gospel`, `dawn-gospel`: Lk 2:12, 16 | Bernard, *In Nativitate* IV.1 | J | The Saviour in swaddling clothes is the high priest in sordid garments, in Zechariah's vision; when our head was raised above his enemies he changed his dress, *decorem induit*. |
| `dawn-offertory`: Ps 92:2 | Cyril of Jerusalem, *Cat.* XIV.27 | D | The Son did not gain his throne by advancement: "Thy throne is prepared of old; Thou art from everlasting". |
| `night-epistle`: Tit 2:11-13 | Bernard, *In Nativitate* IV.3 | D | *Apparuit in parvulo gratia ad eruditionem*; but he will be great, and the great and glorious Jesus Christ will magnify and glorify when he comes. |
| `dawn-epistle`: Tit 3:4 | Bernard, *In Epiphania* I | D | Before the humanity appeared, the kindness lay hidden; where the humanity of God is made known, the kindness can no longer lie hidden. |
| `dawn-gradual`: Ps 117:26-27 | Bernard, *De quatuor solemnitatibus* | J | He opens with *Benedictus qui venit in nomine Domini, Deus Dominus, et illuxit nobis*, of Christ born. |
| `day-alleluia`: its opening words | Bernard, *In vigilia Nativitatis* V.4 | J | *Siquidem dies sanctificatus illuxit nobis*, a day of salvation, not of glory or happiness. He uses the words and does not say that he is expounding the chant. |
| `day-epistle`: Heb 1:4; `day-gospel`: Jn 1:14 | Athanasius, *Oratio* I.53-64 | D, J | The verse was written of the time when God spoke by his Son, that is, when the Word became man. That he is better than the angels marks a difference of nature; that he became so is said of his ministry and economy, when the Word was made flesh and dwelt among us. He quotes Heb 1:5, 1:7-8 and 1:10-12 to the same end and does not expound *hodie*. Paraphrased: the OCR was not collated. |
| `day-gospel`: Jn 1:3-4 | Hilary, *De Trin.* II.20 | D | Section 7.8. |
| `day-postcommunion`, `day-gospel`: our birth from his | Augustine, *Sermones* 189.3, 192.1 and 119.4-5; Leo, *Sermones* 23.5, 24.3, 25.5, 27.2; Ephrem, *Hymns* VIII, XVI.5 | C, J | Augustine: *qui nisi haberet humanam generationem, nos ad divinam non perveniremus regenerationem*; *Deos facturus qui homines erant, homo factus est qui Deus erat*. Leo: "as the Lord Jesus became our flesh by being born, so we also became His body by being re-born" (23.5); for each who is reborn "the water of baptism is like the Virgin's womb" (24.3); *Originem quam sumpsit in utero virginis, posuit in fonte baptismatis* (25.5). Ephrem: "The rich went in, He came out poor"; "Thy Birth became the author of birth to all". |
| `night-epistle`, with the day: the two comings | Ephrem, *Hymn* XVII.11; Cyril of Jerusalem, *Cat.* XV.2 | C | "Blessed be the King Who is come and is to come!"; Cyril quotes Tit 2:11-13 for the two comings. |
| `night-offertory`: Ps 95:11; `dawn-introit`: Isa 9:2 | Honorius, *Speculum Ecclesiae*, sermon for the Nativity | L | He opens on *Laetentur caeli et exsultet terra*, the words of Ps 95:11, but with those of Isa 49:13 after them, and the volume refers the whole to Isaiah: the heavens are the just, the earth sinners; in the part read he says nothing on *quoniam venit*. On Isa 9:2 he says plainly that it was fulfilled in the birth: the people of the nations, who walked in the darkness of ignorance, *hodie vidit lucem magnam*, and *lux orta est eis: videlicet Christus natus est*. |
| The three Masses | John Beleth, *Summa* LXIX | L | Sections 6 and 8.2. |

## 5. Witness register (standing)

Standing is from `src/sources/inventories/author-standing-v1.toml`. Only a Father, Doctor or saint with a row there
carries a reading; ecclesiastical writers, the Blessed and the Servant of God support. The same file was searched for
censures against each author in the table and each author named in sections 3.2, 3.3 or 10 who has a row there:
Origen, Amalarius, Theodoret, Didymus and Victorinus of Pettau have recorded censures. Victorinus, a martyr, is named
only among the works not read; the Decretum Gelasianum lists his writings among the apocrypha. Rupert's row records an
old suspicion of impanation in its notes and expressly no censure. The *Expositiones in Psalmos* are printed under
Athanasius's name; the attribution is the printing's, so the work supports only.

The file has no row for Cyprian or for Tertullian. Cyprian is a martyr and bishop whom the Missal names in the Canon
and on 16 September, and he is quoted as a Father on that ground, only in the difficulty over *hodie*. He carries no
reading. Tertullian is an ecclesiastical writer and not a saint, and supports only. The missing rows are reported to
the owner of the file (section 11).

| Author | Standing | Use |
| --- | --- | --- |
| Augustine, Jerome, Ambrose, Gregory the Great, Leo, Chrysostom, Bede, Gregory Nazianzen, Cyril of Alexandria, Athanasius (*Ad Marcellinum*), Irenaeus | Father | Carry |
| Hilary | Father | Used in the difficulties over *hodie* (section 7.1), the title (7.3) and Jn 1:3-4 (7.8); carries no reading |
| Ephrem, Cyril of Jerusalem | Father | Carry, at the places in section 4.4; Ephrem in the English of NPNF II.13 only |
| Athanasius, against the Arians | Father | Carries at Heb 1:4 (Discourse I); the fourth Discourse is of doubted authorship and nothing rests on it alone |
| Cyprian | None recorded | Quoted as a Father on Ps 2:7, on the ground given above; carries no reading |
| Tertullian | None recorded | Supports, on Ps 109:3 |
| Justin | Father | Stands in the difficulties (sections 7.1, 7.2); carries no reading |
| Methodius | Saint | Stands in section 8.1; carries no reading |
| Alphonsus Liguori | Doctor | Cited once, in reading 4 |
| Bonaventure | Doctor | Read; not used (section 3.3) |
| Maximus of Turin | Father | Read; not used, for the doubt over what is his |
| Gaudentius of Brescia | Saint | Carries reading 1, at the day Gospel |
| Gregory of Nyssa | Father | Read on Ps 95; not used |
| Peter Chrysologus | Father | One sermon was read, whose author is in doubt; not used |
| Isidore of Pelusium, Hippolytus of Rome | Saint | Read; not used. Hippolytus's row cautions against citing him on the procession of the Word. |
| Thomas Aquinas, Bernard, Robert Bellarmine | Doctor | Carry |
| Cassiodorus, Prosper of Aquitaine, Eusebius of Caesarea, Hesychius of Jerusalem | Ecclesiastical writer | Support. Eusebius on the Psalms and Hesychius come down in catenae or fragments, whose authenticity was not examined. |
| *Apologia David altera*, printed as Ambrose's | Attributed work | Stands beside Ambrose's certain works; nothing rests on it alone |
| *Expositiones in Psalmos* attributed to Athanasius | Attributed work | Supports |
| Ildefonso Schuster | Blessed | Supports |
| Prosper Guéranger | Servant of God | Supports |
| Durandus, Honorius, Rupert, Sicard, John Beleth, Cornelius a Lapide | Ecclesiastical writer | Support |
| Ambrosiaster | Ecclesiastical writer | Cited for his text of Titus (section 7.7) only |
| Severian of Gabala, Titus of Bostra, Richard Challoner, Bernold of Constance, Berno of Reichenau | Ecclesiastical writer | Read; not used |
| Didymus the Blind | Ecclesiastical writer, censured (Constantinople, 553 and after, for Origenism) | His fragments on four psalms were read; not used |
| Origen | Ecclesiastical writer, censured (Alexandria 231-232, 400; Constantinople under Mennas, 543) | Not read (sections 3.2 and 10). |
| Amalarius | Ecclesiastical writer, censured (Quierzy, 838, on the parts of the divided Host) | Located on the Christmas Office and not used. |
| Theodoret of Cyrus | Ecclesiastical writer, censured (Constantinople II, 553, his writings against Cyril and Ephesus) | Held on the Psalms, Zechariah and Paul; not read. |

The discovery sweep lists Didymus for Zach 9:9; the text it means was not met in the library (section 3.1).

## 6. Commentators on these Masses

The commentators on the Mass who have a standing row and a text in the library were looked for by name: Durandus,
Honorius, Rupert, Sicard, Beleth, Bernold, Berno, Amalarius, Guéranger and Schuster. What was found and read is this:
Durandus, *Rationale* VI.13 (Lyon 1612, OCR, physical lines about 2340-2790); Honorius, *Gemma animae* III.104-106 (PL
172, OCR lines 57563-57660); Rupert, *De div. off.* III.20-22 (PL 170, OCR lines about 5380-5620); Sicard, *Mitrale* V
(PL 213, OCR lines about 16440-16620); John Beleth, *Summa* LXIX (the part on the three Masses in the library's
checked transcription, binding 334, and the whole chapter in PL 202, OCR lines 5062-5153); Bernold, *Micrologus* XXXIV
(PL 151, OCR from line 78422), who treats the place and dismissal of the night Mass and not the sense of its texts;
Guéranger, *The Liturgical Year*, Christmas I (1868), pp. 184-193, 212-217 and 225-231, in the registered text layer
of the whole volume (binding 145; pp. 184-186, 208-209 and 225-226 also in the checked handbook text, binding 60);
Schuster, *The Sacramentary* I (1924), pp. 362-377. Amalarius's *Liber officialis* and *De ordine antiphonarii* are
held; he is censured (section 5) and was not read for these Masses. Berno's book (PL 142) has no chapter on them by
its headings. The neighbouring chapters were looked at too: Rupert III.18-19 (the genealogy before the first Mass) and
III.23 (the Sunday after), Honorius III.103 and 107, and Durandus on the night Office are not on these Mass
formularies.

| Commentator | Shares | Differs | What he says |
| --- | --- | --- | --- |
| Honorius III.104-106 | All three Introits; the night Collect, Alleluia, Gospel; the dawn Collect, Gradual, Alleluia, Offertory, Communion; the day Collect, Gradual, Alleluia, Gospel, Offertory | Two lessons in each Mass (in the day *ex propheta et Apostolo*) | Telesphorus ordered three Masses because the three times of the world (before the law, under the law, under grace) are saved by this birth. The night Collect and the dawn Gradual are sung in the person of the shepherds; the day Gradual in the person of the prophets; the day Alleluia in that of the apostles. |
| John Beleth, *Summa* LXIX | The dawn Introit *Lux fulgebit*; the day Introit *Puer natus est*; the day Gospel in both its parts; one prayer for the night Mass and Lauds | — | The first Mass treats of the eternal birth, *obscura et ignota*, and so is sung at night; the second, at dawn, of the fulfilment of what was promised of Christ. *Prima ergo pertinet ad generationem ex Patre sine matre, videlicet aeternam; secunda ad eam quae fuit ex matre sine patre, ut temporalem*; the third holds both, for *Puer natus est nobis* is of the birth in time, *In principio erat Verbum* of the eternal, and *Verbum caro factum est* of the birth in time again. To a half-taught grammarian who wants *lux fulgens* he answers that the future is said of the promises. Christ's birth on earth has given us a birth in heaven. |
| Rupert III.20-22 | The night Introit, Gradual, Alleluia, Communion, Offertory, Collects, Gospel; the dawn Introit, verse, Gradual, Alleluia, Offertory, Communion, Epistle *Apparuit benignitas*; the day Introit, verse, Epistle, Gradual, Alleluia, Gospel, Offertory | The dawn Mass has a prophecy, Isa 61:1, and the day Mass another, Isa 52; the day station is at St Peter's | The night office commemorates the divine birth *pene per omnes partes suas* (Augustine's *hodie*); he asks how it fits a Gospel of the human birth and answers by *primogenitum* and by *generationem ejus quis enarrabit*. The dawn office is the shepherds'; *decorem* is the humanity; the station at St Anastasia because she died on this day. The day Mass's texts all agree with its Gospel; only the Offertory's praise of a victorious king needs explaining, and it is owed to the Word made flesh who despoiled hell. |
| Sicard V | The same as Rupert, in nearly the same words | The day Mass has a prophecy (Isa 52) and two lessons | First Mass of the eternal generation (*id est aeternaliter*, Augustine), second of the temporal, third *ad utramque*. Reports *quidam* who refer the whole first office to the temporal birth. The scheme of a birth without mother, a birth without father and a third Mass of both, and the answer to one who objects to *Lux fulgebit*, stand in Beleth's chapter too; no text read says from whom Sicard has them. Durandus has the same matter. |
| Durandus VI.13 | As Sicard | In some churches the night Epistle is Rom 1 and the dawn has the prophecy *Spiritus Domini super me* | Telesphorus; the fathers before the law, under the law and under grace; *Prima missa pertinet ad generationem aeternam, scilicet de patre sine matre; secunda ad temporalem, de matre sine patre; tertia composita est.* The night Gospel is of the humanity and the day Gospel of the divinity, because since the union *nec humanitas sine deitate, nec deitas sine humanitate fuit*. Reports *quidam*, as Sicard. |
| Guéranger, Christmas I | All three Masses | His order of the births | "this Jesus, who is born to-night, is born thrice": of the Virgin, by grace in the shepherds' hearts, and eternally from the Father. "The first Mass honours the Birth according to the Flesh"; the second "that which is accomplished in the heart of the faithful Christian"; the third "is the eternal generation". |
| Schuster I, pp. 362-377 | All three Masses, with the stations | The meaning of the dawn hour; the day Mass as the last coming | The three Masses arose from the Roman stations: the vigil Mass *ad praesepe* at St Mary Major, the station at St Anastasia, the day Mass once at St Peter's (moved under Gregory VII). The dawn hour "had originally no mystical meaning … such as the medieval liturgists afterwards saw in it". The Introit of the night may be applied to three generations; the day Alleluia is Byzantine; a threefold parousia is "very happily shadowed forth in the Christmas liturgy" (pp. 372-373). He also gives a scheme of his own (pp. 364-365): the midnight Mass "commemorates the eternal birth of the Word of God amid the magnificence of his Father's glory", the dawn "his appearance in time in the humility of the flesh", and the third "symbolizes his final coming on the day of the parousia, to judge both the living and the dead". |

**The station.** The 1962 Missal, Pustet 1862 and Mame 1922 print the three stations. Rupert and
Sicard explain the dawn station by St Anastasia's martyrdom on this day; Schuster, by the church of
the Byzantine officials on the Palatine. This is history of the formulary, not a reading of it.

## 7. Textual difficulties

### 7.1 *Hodie* in Ps 2:7

The night Introit and Alleluia sing *Filius meus es tu, ego hodie genui te*. The Fathers read do not agree what
*hodie* is: the eternal "to-day" (Augustine, followed by Rupert, Sicard, Durandus; Cyril of Jerusalem; Aquinas on Ps 2
and on Heb 1:5), the flesh (Cyprian and Ambrose, *De fide* V.1.24, as their own view; Augustine and Aquinas on Heb
1:5, each as an admitted possibility; Bellarmine as one of three literal senses, on the evidence of this Introit), and
the resurrection (Hilary 2.30, after Acts 13:33). Hilary grants that Christ was born again for God at his baptism,
with this voice (2.29), but gives the psalm's own verse, on the Apostle's authority, to the resurrection. Justin, and
Methodius, who bears no reading here, hear the voice at the Jordan too. Cyprian proves from the verse that he who was
Son of God from the beginning "had to be begotten again according to the flesh"; Ambrose says that the verse "was
spoken of the assumption of our flesh", and faults Arius for referring it to the divine generation. In another work he
has the Father say it to the Son who rises and returns to him: *unde dicit ei pater: filius meus es tu, ego hodie
genui te, hoc est: generationis meae in te priuilegium recognosco* (*Enarr. in Ps.* 40.35). There the verse
acknowledges the begetting, and he does not call the resurrection a birth. (Augustine and Cyril of Jerusalem do refer
it to the divine generation, and guard the eternal Sonship by taking "to-day" as eternity.) Eusebius (support) takes
"today" of the begetting in time. Chrysostom on Heb 1:5 stands between the first two: the begetting is eternal, and
only the word "To-day" seems to him to be said with reference to the flesh. He must not be cited as reading the verse
of the birth in time. Augustine also comments on the words that open the psalm's verse and the Introit, *Dominus dixit
ad me*: Christ rarely calls the Father his Lord, least of all before he took flesh, but may fittingly do so *secundum
id, quod formam serui accepit*, and the psalm says it *secundum huius rei futurae prophetiam* (*Quaest. in Hept.*
I.59). He says this of *Dominus*; it does not settle his sense of *hodie*, which is at *En.* 2.6. Section 8.1 sets
them out; reading 1 depends on it.

### 7.2 *Ex utero ante luciferum genui te* (Ps 109:3)

Augustine gives two readings in one paragraph (*En.* 109.16-17), and the speaker changes between them: the Father,
from his *secretum* before the stars; or perhaps (*forte*) David, of the virgin's womb before the morning star,
*noctu*. The *forte* governs the change of speaker. Once David speaks, Augustine presses the sense, *signate dictum,
et proprie dictum, et sic impletum*, and in 109.17 he rests the priesthood on it; the first sense he calls figurative.
He ranks neither above the other. Honorius keeps both senses. The night Gradual and Communion sing the verse at the
night Mass, where the second reading would fit the hour; the medieval commentators nevertheless call the Gradual *de
aeterno*. Prosper keeps both senses, and gives the second to the prophet speaking in his own person. So whoever quotes
the second sense from *En.* 109 or from Prosper must say that David is then the speaker. On Ps 92 Augustine reads the
same verse without that change: *In splendore sanctorum ex utero* is of the birth in the flesh, and *ante luciferum
genui te* of the birth before time (92.6; section 4.3). At *ex utero* the attributed *Expositiones* have the Father
speak: he makes the birth in the flesh his own, and says that he has begotten the Son before the visible world.
Chrysostom denies the second sense: those who refer the words to the birth in the flesh twist them. Cyril of
Alexandria says the verse is proper to the Son. Ambrose (*De interpellatione* 4.25; *De fide* I.89 and IV.88-89),
Athanasius, Cyril of Jerusalem, Jerome on Micah 5:2 and Bernard hear the Father's voice of the eternal birth, and so
does Augustine on Jn 1:15 (*Tract. in Io.* 3); Athanasius elsewhere says that the psalm as a whole shows both the
begetting and the coming in the flesh (*Ad Marc.* 26); one place of Eusebius takes it of the eternal birth, and the
other, from Aquila and Symmachus, of the birth in the flesh (section 4.3). Tertullian (support) expounds the verse
outright of the birth by night, from a womb without a man's seed, and yet has God the Father speak it; elsewhere he
quotes it of the Word's coming forth before all things. The fourth Discourse against the Arians, of doubted
authorship, argues against referring the verse to the birth by night. Bellarmine puts the eternal generation first
and reports Augustine's second sense as *minus principalem* (Latin only; section 4.2). *In splendoribus sanctorum* is
likewise read in different ways: of the saints at the end (Augustine, 109.15), of the saints enlightened to see God
in the flesh (Augustine, 92.6), of the saints now and at the end (Chrysostom), of the angels on the night of the
birth (the attributed *Expositiones*).

The Missal's pointing bears on this. The Clementine and Pustet 1862 join *in splendoribus sanctorum* to the day of
power that goes before; the Missal and the Communion, which begins with the words, join them to *ex utero … genui te*
(propers/verified.md). Chrysostom, Bellarmine and, on Ps 109, Augustine expound the splendours with the day of power
and begin afresh at *Ex utero*. On Ps 92 Augustine quotes *In splendore sanctorum ex utero* together, as the Communion
does, and refers it to the birth in the flesh (92.6). Bernard joins them to the eternal birth, as the Missal's words
run: *In splendoribus sanctorum, inquit, ex utero ante luciferum genui te. Verum id quidem Pater*, while the mother
bore him not in splendour but in shade (*De aquaeductu* 2). Schuster and Guéranger do the same (section 4). Justin
quotes the splendours, the womb and the morning star together, and does not expound the splendours.

### 7.3 *Magni consilii Angelus* (Isa 9:6)

The day Introit's title is not the Vulgate's (*Admirabilis, Consiliarius, Deus, Fortis, Pater futuri saeculi, Princeps
pacis*). It is the Septuagint's title, which Jerome gives in Latin as *magni consilii angelum* (and *nuntius* in his
rendering of the LXX lemma); he thinks (*reor*) that the Seventy, awed by the majesty of the names, put it in place of
the six. He gives the title a sense too: *qui nuntiavit nobis*, who announced that Israel was to be put aside for a
time and the nations saved. Lapide counts it instead as a seventh name added by them. The dawn Introit keeps four of
the Hebrew names in a different order (*Admirabilis, Deus, Princeps pacis, Pater futuri saeculi*). Cyril reads the
Septuagint title as Scripture and gives it a positive sense: he is so named because he makes the Father's counsel
known. Hilary says that the Son is called so for the ministry of declaring the great counsel, and is himself "in name
and nature God" (*De Trin.* IV.26). Aquinas, like Jerome, has the Seventy put the title in place of the names (*Super
Is.* 9). Augustine, who also calls Christ by this title at *Quaest. in Hept.* I.59, explains it so: angels are
messengers, *si Christus nihil annuntiaret, angelus non diceretur*, and because he is the Word made flesh he is also
the angels' Lord (*Tract. in Io.* 24.7). *Super humerum* also has two readings: the cross, or the strength of the arm
(Jerome gives both; Nazianzen names the cross; Ambrose, the divine power over the body's passion, or the cross above
the body; Cyril prefers strength and respects the other; Ambrose elsewhere, *De fide* III.7.53, and Aquinas, *Super
Is.* 9, the cross; Hesychius, in support, the cross). The two Introits therefore sing the same verse in both its
textual traditions. A study must not call the day Introit "the Vulgate" or quote Isaiah's Vulgate as its source.

### 7.4 The dawn Introit is composite

*Lux fulgebit hodie super nos* adapts Isa 9:2; *quia natus est nobis Dominus* and the names come
from Isa 9:6; *cuius regni non erit finis* is Gabriel's word in Lk 1:33 (*et regni ejus non erit
finis*), not Isa 9:7 (*pacis non erit finis*). The Missal cites only *Isai. 9, 2 et 6*. The
chronology wiring omits Lk 1:33 (section 9).

### 7.5 Joined and adapted chants

The night Offertory joins Ps 95:11a to the end of 95:13 (*ante faciem Domini: quoniam venit*). The
dawn Offertory adds *Deus* twice to Ps 92:1c-2. The dawn Alleluia's Ps 92:1 is another Latin
psalter's (*decorem induit … praecinxit se virtute*). The dawn Communion adapts Zach 9:9 (*lauda*,
*venit*, *sanctus*, *salvator mundi*); Jerome's lemma reads *justus et salvator*. The day
Offertory has *orbem terrarum*, the day Gradual *fines terrae* and *ante conspectum*. Each joined
chant keeps both its loci (propers/verified.md; section 9).

### 7.6 The lessons' openings and closes

The night Epistle adds *Carissime* and drops *enim* (Tit 2:11), and stops in 2:15 with the close
*in Christo Iesu Domino nostro*. The dawn Epistle replaces *Cum autem* (Tit 3:4) by *Carissime*.
Both Gospels open *In illo tempore*. These are lectionary forms; no reading rests on the omitted
words.

### 7.7 Jerome's text of Tit 2:11

Jerome's lemma reads *Illuxit enim gratia Dei*; the Vulgate and the Missal read *Apparuit*.
Ambrosiaster reads *illuxit* too, here and at 3:4. Reading 2 does not rest on the verb.

### 7.8 The pointing of Jn 1:3-4

The Missal prints *factum est nihil, quod factum est: in ipso vita erat*, and so joins *quod factum est* to what goes
before. Chrysostom requires that pointing and rejects the other as the heretics' (*Hom. 5 in Io.*). Augustine
(*Tract.* 1.16-17) and Cyril (*In Io.* I) join it to what follows: what was made was life in him. In *De Genesi ad
litteram* 5.14 Augustine rejects a stop after *in illo*, by which earth itself would be life, and reads *quod factum
est … in illo uita est, non in se scilicet*, because God knew all things before they were made; the better copies, he
says, have *in illo uita erat*. Aquinas (*Super Io.* 1 l. 2) reports several ways of pointing or taking the words,
Augustine's, Origen's and that of a homily among them, and Hilary's: *sine ipso factum est nihil, quod factum est in
ipso*, and then *vita erat*. Aquinas himself says that the words, though the Manichaeans misused them, can be
expounded in several ways without error (*Potest tamen sine errore multipliciter exponi*). He adds that because of
Chrysostom's authority among the Greeks all their books are pointed as Chrysostom points (*in omnibus libris Graecis
invenitur sic punctatum, sicut punctat Chrysostomus*). Hilary himself was read in English: "That which was made in
Him is life. That which was made in Him was certainly not made without Him", for the Word "is the Life which made
their creation possible" (*De Trin.* II.20). Bede, preaching on the day Gospel (*Hom.* I.7), points as Augustine
does: *Quod factum est, in ipso vita erat*, all that was made in time lived always in the Maker's design. Lapide
counts three pointings, gives the second to Augustine and the Latins generally, and calls the one the corrected Roman
Bible follows the fullest. All hold the Word to be life and light. Reading 2 keeps the Missal's pointing.

### 7.9 *Sacrosancta commercia*, and where the new birth is given

No Father read expounds the night Secret; Schuster only paraphrases it. Nazianzen, Augustine, Chrysostom and Leo state
the exchange of the Incarnation itself. *Lavacrum regenerationis* (Tit 3:5) is baptism for Aquinas, who names it, and
for Lapide. Jerome has Paul saved *per lavacrum secundae regenerationis*, and says that the kindness of God the Father
*per lavacrum regenerationis, et renovationem Spiritus sancti … justificavit nos in vitam aeternam*; the word baptism
does not occur in the section read. *Lavacri vitalis* and "all who had believed in Christ" stand there in the view of
others (*alii*), who think that Paul speaks of believers under the apostles' person. Chrysostom speaks of a new birth,
without naming baptism in the homily on Titus; on Jn 1:12-13 he names it (*Hom. 10 in Io.*). Leo joins the font to the
feast: the water of baptism is for each who is reborn like the Virgin's womb (24.3; so 25.5), and (26.2) the faithful
born in the font are born with Christ in his nativity, and Aquinas derives baptism's power from Christ's humanity and
passion. Reading 3 depends on this.

### 7.10 *Quoniam venit* without *iudicare terram*

Ps 95:13 reads *quia venit, quoniam venit judicare terram*. Augustine divides the two clauses between two comings, but
his first is Christ's coming in the preaching of the apostles, not his birth (95.14). Bellarmine divides them between
the coming to redeem and the coming to judge, and counts Augustine for it. He gives his own judgment twice (section
4.2): at verse 9, that the whole summons is more probably of both comings; at verses 11-13, that to refer both clauses
to the judgment is simpler and perhaps more literal. Neither may be quoted without the other. His first coming is the
coming to seek and save, and he does not name the birth. At Ps 97:9, where the words *cometh to judge the earth*
return, he allows the first coming even for them: "to rule and govern the earth through most just and wise laws", in
"visible and corporal appearance"; or else the second (abridged English). Nazianzen, preaching on the feast, puts the
opening words, *Laetentur caeli, et exsultet terra*, to the birth, but he does not quote *quoniam venit* (*Or.* 38.1).
The attributed *Expositiones* read the first coming. Cassiodorus refers both to the judgment, and says that if the
prophet had ended at the first clause one could perhaps have understood the coming already past. The night Offertory
ends at *quoniam venit*. That the chant so stops where Cassiodorus says the psalm does not is the editor's
observation; no source read gives a reason for the omission. The medieval commentators touch the point from the side
of the Mass: Sicard says that the night Offertory, with the Collects, lessons and Gospel, evidently commemorates the
birth of the Virgin, and Durandus reports the same of others and names this Offertory (section 4). They do not
expound *quoniam venit*. Reading 4 depends on it.

### 7.11 Zach 9:9 at the entry and at the birth

Jerome says the evangelists record the fulfilment at the entry into Jerusalem, and joins the peace of 9:10 to
Christ's coming and nativity. Cyril reads the king as shown in the flesh and then tells the entry. Lapide holds
it certain that the literal sense is the entry. Augustine finds in the Gospel when it was done (*De civ. Dei*
XVIII.35). The Missal sings the verse at the dawn Mass. A study must not
say that the evangelists refer it to Bethlehem.

### 7.12 Isa 9:2 in Galilee and at the birth

Matthew says that Isa 9:1-2 was fulfilled when Jesus dwelt in Capharnaum and began to preach (Mt 4:12-17). Jerome and
Cyril quote him and expound the verse so, and Lapide holds this for the prophet's sense. For all three the light is
Christ and his Gospel, seen in Galilee. Ambrose says that the prophecy is fulfilled at the Lord's return to Galilee,
*quis est enim lux magna nisi Christus, qui inluminat omnem hominem uenientem in hunc mundum?*, with Jn 1:9 from the
day Gospel (*Exp. in Lc.* IV.43); Chrysostom, on Matthew, that "the light of itself sprang up and shone forth" on men
who sat in darkness (*Hom.* 14.1); Eusebius, in support, takes the verse of Galilee too. Cyril adds that it is for the
whole world; Jerome only reports from others that the Gospel reached the nations, and Lapide, where read, does not say
it. At this verse none of these authors speaks of the birth, in the places just named; at Isa 9:6 Jerome and Cyril do.
The dawn Introit joins the two verses and adds *hodie*. Nazianzen joins them too, in his sermon on the birth (*Or.*
38.2), but he turns 9:2 into a summons to his hearers and does not say when it was fulfilled. Schuster hears it at
dawn of the Gentiles who "have to-day seen a great light", and Guéranger at midnight. **Others refer it to the
Incarnation.** Leo, preaching on the feast, takes the verse, as Matthew gives it, of the mission by which Christ
appeared to the world, and that mission is that the Word was made flesh and born of the Virgin (25.3-4). Aquinas gives
it for the first reason why God came in the flesh, that the darkness might lay hold of the light (*Super Io.* 1 l. 5).
Ambrose, on Ps 1, has the prophet himself answer whence the great light comes: *quoniam puer natus est nobis* (1.33).
None of the three names Bethlehem or the night. Aquinas has other senses in other places: by the letter, Judah's
comfort in Sennacherib's time (*Super Is.* 9); Christ's preaching in Galilee (on Mt 4:15-16); and the teaching that
followed on the grace that appeared in the nativity (on Tit 2:11). In support, Honorius in his sermon for the day says
outright that the nations saw the great light today, when Christ was born; Honorius in the *Gemma* and Durandus report
it as a prophecy of the night Mass (sections 4 and 4.1). A study may say that the light is Christ; with Cyril, that it
is for the whole world; with Leo and Aquinas, that it rose on men when the Word came in the flesh; and that the Church
sings the verse at his birth. It must not say that Matthew, or Jerome, Chrysostom, Cyril or Ambrose on the Gospel,
refers it to Bethlehem. Reading 2 depends on this. For the light of the birth itself it uses Leo 25, Nazianzen, *Or.*
38.2, and Bede, *Hom.* I.6 and I.7.

## 8. Material disagreements

### 8.1 Of which birth does Ps 2:7 speak?

| Position | Witness | What he infers | What it changes for the Mass |
| --- | --- | --- | --- |
| The eternal generation | Augustine, *En.* 2.6, *Conf.* XI.13.16, *Enchiridion* 49 and *In ep. Io.* 2.5; Cyril of Jerusalem, *Cat.* XI.5; Aquinas, *Super Ps.* 2 and *Super Heb.* 1 l. 3; Rupert III.20; Sicard V; Durandus VI.13 | "To-day" means presentness, and in eternity all is present; the Catholic faith confesses the eternal generation. | The night Introit, sung over a Gospel of Bethlehem, names the Son's eternal birth first; the Mass begins above time. |
| The eternal generation, but "to-day" said of the flesh | Chrysostom, *Hom. 2 in Heb.* | The sentence shows that the Son is from the time that God is; the word "To-day" seems to him to be said "with reference to the flesh". (The "he" who "thenceforth … speaks out all boldly" is the Apostle who writes, not the Son.) | The eternal Son is so addressed in his flesh. This comes near to what the *Expositiones* say, below. |
| The birth in the flesh | Cyprian, *Testimonia* II.8; Ambrose, *De fide* V.1.24 | Cyprian: he who was God's Son from the beginning "had to be begotten again according to the flesh", and this verse is the first proof. Ambrose: the verse "was spoken of the assumption of our flesh", and Arius was wrong to refer it to the divine generation. Both hold it as their own view, and both confess the eternal Son in the same place. | The Introit and the Gospel say the same thing; *hodie* is the day of the birth. Neither author speaks of the Mass. Ambrose has another use of the verse, below. |
| The birth in the flesh, allowed or reported | Augustine, *En.* 2.6, and Aquinas on Heb 1:5, each as a possibility; Durandus's and Sicard's *quidam*; Eusebius on Ps 2 (support). Lapide's list (section 4.2) names Theodoret, Hilary, Origen, Cyril, Ambrose and Athanasius. | *Hodie* is a word of time. Of Lapide's names, Ambrose is confirmed, in *De fide* V.1.24; Hilary, at 2.30, holds to the resurrection; Athanasius, *Oratio* I.53-64, quotes the verse and does not expound the word; Theodoret and Origen are censured and were not read; which Cyril he means was not found, and Cyril of Jerusalem holds the eternal sense. | As above. |
| The resurrection | Hilary 2.30 (Acts 13:33) | Apostolic authority applies the verse to the firstborn from the dead, not to the virgin birth or the font. | The Introit looks past the crib to Easter; Schuster joins it. |
| The Father's acknowledgment of the risen Son | Ambrose, *Enarr. in Ps.* 40.35 | The Father receives the Son who rises and returns to him spotless; *unde dicit ei pater: filius meus es tu, ego hodie genui te, hoc est: generationis meae in te priuilegium recognosco*. The begetting is acknowledged then; he does not call the resurrection a birth. | He does not speak of the Mass. |
| The baptism | Justin, *Dial.* 88; Methodius, *Symp.* VIII.9; Hilary (2.29, and *De Trin.* XI.18) hears the voice there, but does not make it the psalm's own sense | The voice at the Jordan: *scriptum est autem, cum ascendisset ex aqua: filius meus es tu, ego hodie genui te* (Hilary). Hilary names no Gospel, and says that Christ was then born again for God, *natus … rursum ex baptismo*. | For the psalm's verse Hilary holds to the resurrection (2.30). Justin and Methodius take the voice of the time when he was made known to men. Augustine denies that the word means the day of the baptism (*Enchiridion* 49). |
| The eternal, the bodily and the resurrection together | Bellarmine on 2:7; Schuster, p. 365 | Three literal senses, the birth in the flesh gathered from the night Introit itself; but Heb 1:5, he says, can be only of the eternal (Bellarmine); the Introit "may be applied to the several generations of the Word" (Schuster, support). | The Mass need not choose. |
| Divided within the verse | The *Expositiones* attributed to Athanasius | "You are" is eternal, "today" is in time. | Support only. |

No witness read denies the eternal generation; the disagreement is about what the verse's *hodie* names. Reading 1
takes Augustine's sense, which is also Cyril of Jerusalem's and Aquinas's, and states beside it, as that of two
Fathers, Cyprian's and that of Ambrose in *De fide* V.1.24; it names Chrysostom's and Hilary's. On both verses
Chrysostom confesses the eternal birth (section 7.2).

### 8.2 Which Mass is of which birth?

| Witness | Night | Dawn | Day |
| --- | --- | --- | --- |
| Aquinas, *ST* III q. 83 a. 2 ad 2 | eternal ("hidden in our regard") | temporal and spiritual: Christ rises as the day-star in hearts | bodily, "becoming visible to us"; but he adds the converse: the eternal is "in the full light", whence the day Gospel, and the bodily birth was at night, whence the night Gospel |
| John Beleth LXIX; Sicard V; Durandus VI.13 | eternal (*de patre sine matre*) | temporal (*de matre sine patre*), the promise to the ancients | both (*composita*); Beleth: *tradit enim utramque*, the Introit and *Verbum caro factum est* of the birth in time, *In principio* of the eternal |
| Honorius III.104-106 | the time before the law | the time of the law | the time of grace |
| Guéranger, Christmas I | the birth in the flesh | the birth in hearts | the eternal generation |
| Schuster | the eternal birth | his appearing in time, in the humility of the flesh | his final coming, to judge (pp. 364-365). The hours themselves he derives from the stations; Ps 2 applies to all three generations. |
| Gregory, *Hom.* 8.1 | says only *missarum solemnia ter hodie celebraturi sumus* | | |

The disagreement is real and is the consequential difficulty of the day: each scheme reads the
same appointed texts, and Aquinas states both orders himself. Reading 1 adopts no scheme; it reads
each Mass's own words and reports the schemes as reception.

### 8.3 The origin of the three Masses

Honorius and Durandus ascribe the three Masses to Pope Telesphorus. Schuster derives them from
the Roman stations and the Pope's privilege; the *Catholic Encyclopedia* reports the triple Mass
and its explanations. No reading rests on the origin.

## 9. Chronology: the generated record inspected

research/chronology.toml is generated by the tool, with the orientation-v4 annotations and table. It was read whole
on 23 December 2026 and its check says that it is current on 24 December. It keys its thirty-three
elements by form (`night-`, `dawn-`, `day-`). It has no rows for the Preface and *Communicantes*, which are not
in the propers wiring.

- **Every appointed verse has its row, except Lk 1:33.** The joined chants keep all their loci:
  `night-introit` (Ps 2:7, 2:1), `night-gradual` (Ps 109:3, 109:1), `night-offertory` (Ps 95:11,
  95:13), `dawn-introit` (Isa 9:2, 9:6, Ps 92:1), `dawn-gradual` (Ps 117:26, 27, 23), `day-introit`
  (Isa 9:6, Ps 97:1), `day-gradual` (Ps 97:3, 4, 2) and `day-offertory` (Ps 88:12, 15). No psalm title
  is appointed in any element, so none needs a row.
- **`dawn-introit` lacks Lk 1:33** (section 7.4), because `src/sources/calendars/roman-1962/propers.yaml`
  (`nativitate-domini-octave`) does not encode it. The repair belongs to the owner of the calendar
  (section 11). The corpus holds an event for it, `life-of-christ.annunciation`, so once the locus is
  wired the row can be dated.
- **John's rows.** Jn 1:6-8 and 1:9-14 stand as undated, though the corpus dates John's preaching and the
  Nativity. The record leaves the prologue without an event, and no reading rests on a date there.
- **Referents.** Ps 2:1 carries the Crucifixion (Acts 4:25-27) in disputed rows; Augustine, *En.* 2.1, refers
  the verse to the Lord's persecutors, whom Acts also names, and does not name the Passion. Ps 109:1 the
  Ascension, which agrees with Bellarmine; Ps 95 and Ps 97 the Nativity. A referent row states what the corpus
  records, not that every witness agrees: Bellarmine and Cassiodorus also refer Ps 95:13 to the judgment.
- **Ps 95:11 and 95:13** stand in one row group. Its preferred setting is that of the psalm's superscription, the
  building of the house after the captivity: the raising of the second Temple by Zorobabel, 537 B.C. That is when the
  psalm is set. The Nativity in the same group is a referent, what the words are taken to foretell, and the two are
  not to be confused.
- **Isaiah and Zechariah.** Isa 9:2 and 9:6 are dated by the prophet's traditional era (740-701 B.C.) and Zach
  9:9 by 522-485 B.C.; no row gives them the Nativity as referent. For Isa 9:6 this is a gap in the corpus,
  since Jerome and Cyril refer it to the birth. For Zach 9:9 it is not: the witnesses refer it to the entry into
  Jerusalem (section 7.11). On Isa 9:2 the witnesses divide (section 7.12). Matthew and the commentators on the verse
  refer it to the preaching in Galilee; Leo, Aquinas on John and Ambrose on Ps 1 refer it to the coming of the Word
  in the flesh, and Honorius, in support, to the day of the birth. The record has a referent row for neither, and it
  has none for the entry into Jerusalem.
- **Ps 88** has the fall of Jerusalem as its setting; **Ps 117** is anonymous.
- **`day-alleluia`** has no row, correctly: its verse is not Scripture.
- **`day-gradual`** is encoded as Ps 97:2-4, correctly, though Mame cites *Ps. 97, 3 et 2*.
- **`night-epistle`** is encoded as Tit 2:11-15 whole, though the lesson stops in 2:15; harmless
  for dating.

## 10. Negative results and unresolved leads

The negatives here are bounded by the witnesses named and by the searches of section 3: the index of commentary by
verse, the 62 volume files of the Ante-Nicene, Nicene and Migne collections that were searched by script on 24
December 2026, and the search of single works for thirteen phrases. What a search by verse and title does not catch,
and what the damaged OCR hides, is not covered.

- **The day Alleluia verse.** Among the Fathers and Doctors read at the loci of sections 3.1 and 4.4, none expounds
  *Dies sanctificatus* as a chant; Bernard uses its opening words in a Christmas vigil sermon (section 4.4). The whole
  held texts of Durandus (tomus secundus), Honorius (PL 172), Rupert (PL 170), Sicard (PL 213) and the checked
  Guéranger handbook text were searched on 16 December 2026 for *sanctificatus* and its English: none comments on the
  verse. Schuster does (section 4). Its source was not searched beyond propers/verified.md's observation.
- **The Secrets, the Postcommunions, the Preface and the day Collect.** No Father or Doctor listed in sections 4 to
  4.4 expounds any of them at the loci read. Schuster and Guéranger paraphrase or gloss them, Schuster on every Secret
  and Postcommunion of the three Masses, and Honorius has a line on the day Collect (section 4). Rupert, Sicard and
  Durandus speak of what the Collects and the Offertory of the night commemorate (section 4). None of the commentators
  of section 6 says more on the Preface than its words, where read. The words of these prayers were not searched for
  in the collected volumes.
- **Leads, held and not read:** the works and parts of works listed as not read in sections 3.2 and 3.3; Cornelius a
  Lapide beyond the places in sections 3.1 and 4.2; Aquinas, the *Catena aurea* on Luke and John (bindings 72, 73),
  and the rest of his lectures on John 1 (lectures 1, 3 and 4); Augustine, *Quaestiones evangeliorum*. No reading
  rests on one of them. Section 3.1 accounts for Chrysologus, Maximus, Alphonsus, Chrysostom on Isaiah and *ST* III
  qq. 35-36, which research/context.md names for the feast.
- **Held, censured, not read:** Origen on the Psalms, Luke and John; Theodoret on the Psalms, the Twelve Prophets and
  Paul; Amalarius. Bindings 79 and 80 are Origen on Luke and Amalarius.
- **Held, censured, read, not used:** Didymus on Pss 88, 97, 109 and 117 (bindings 298-301).
- **On record outside the index, and not opened:** Cassiodorus on Pss 2, 92, 109 and 117, held only as remote records
  whose files are not kept here (the OCR of PL 70, and a Spanish translation of unresolved rights); he is a support.
  PG 124, which has a continuation of Theophylact on John, and PL 53, 91, 100 and 131, with works of Alcuin and
  Remigius of Auxerre, have records and no text. PL 92 and 93, which print Bede, are held in OCR so damaged that the
  search found little in them. Compilations on Hebrews that are held and were not read: Nicetas of Heraclea, Cramer's
  *Catena* and the *Catena* of the Paris type. With a record and no text in the author's folder or in the volumes
  searched: Eusebius, *Demonstratio evangelica* and fragments on Luke. Nothing is said here of what these contain on
  our verses.
- **Not found in the library's list of works, nor by the searches of section 3:** Lyra, Albert, Denis, Bonaventure and
  Theophylact on Luke, Theophylact on Titus and Hebrews, Walafrid's *Glossa*, Jerome's *Commentarioli* and *Tractatus*
  on the Psalms, Peter Lombard's *Collectanea* (his folder has records and no text), Rabanus on Titus, Basil on
  Isaiah, Rupert on John, Rupert's *De Trinitate*.
- **Reported at second hand:** the homily attributed to Eusebius of Emesa and Isidore, *De fide* I.6, on Isa 9:6;
  neither has a folder, and neither was met in the volumes searched. Lapide's two lists on Heb 1:5: which of the names
  were checked is said in section 8.1. Cite the rest as Lapide reports them.
- **Held by record or hash only, not read:** most of Aquinas, *Super Heb.*, and his lectures on the psalms after the
  fifty-fourth, which the Parma volume does not print; Peter Lombard on the Psalms; Hugh of Saint-Cher.

## 11. Shared-record defects

These are for the owners of shared records; none was edited.

- `src/sources/inventories/roman-1962-proper-translations-v1.toml`: the dawn Secret's only row is
  `project-created`, though Lasance prints the English (printed pp. 142-143).
- `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml`: rows for
  `nativitate-domini-octave` cover only the nine principal orations, the three St Anastasia
  prayers and the day Alleluia; the twenty chants and lessons, the Preface and the
  *Communicantes* have no row. propers/verified.md supplies the basis.
- The Douay-Rheims verse text (binding 21) reads Ps 92:2 "My throne is prepared"; the 1962 and the Vulgate read
  *sedes tua*, and Lasance "Thy throne", as does the 1899 American Douay that the library also holds (binding 178).
  The study does not print the Douay at Ps 92:2.
- `src/sources/calendars/roman-1962/propers.yaml`, `nativitate-domini-octave`: the dawn Introit
  lacks the locus Lk 1:33; the night Epistle is encoded Tit 2:11-15 entire. The repair belongs to
  the owner of the calendar; the chronology would then need regeneration.
- research/context.md records that the calendar's rubric output does not report the three Masses or
  the commemoration of St Anastasia; that observation was not re-tested here.
- `src/sources/inventories/author-standing-v1.toml` has no row for Cyprian or for Tertullian, both of whom this study
  quotes (section 5).
- The author folders of Ephrem and of Athanasius have a record of the hymns on the Nativity and of the discourses
  against the Arians without a text, though the texts stand in NPNF II.13 and II.4. A search by author's folder
  therefore misses them.

## 12. Evidence bounds

- The 1962 text is settled on page images; so are Mame, Pustet and Lasance. Every quoted Latin
  phrase of a Father in this record and in research/interpretations.md was checked against the
  registered text bound in research/source-bindings.toml.
- The Fathers and Doctors were read only at the loci named; what the index holds at the appointed verses and was not
  read is in section 3.2, and what the volumes hold and was not read in section 3.3. No claim is made about what they
  say elsewhere.
- The OCR of Durandus, Honorius, Rupert, Sicard, Bede and Bernold, of Augustine's sermons, Leo's Latin sermons,
  Bernard in PL 183, Aquinas on Isaiah, on Ps 2 and on Jn 1:10-14, and Athanasius against the Arians, is uncorrected;
  none of it was collated with a page image; the sentences quoted were read in context and are clear, but spellings
  were normalised.
- Guéranger is read in the checked handbook extract and, for the pages it lacks, in the uncorrected text
  layer of the whole volume. Neither was compared with the page images. Schuster is a machine text with
  broken spacing; the words quoted are clear.
- Cyprian, Tertullian, Justin, Methodius, Cyril of Jerusalem, Hilary, *De Trinitate*, Athanasius against the Arians,
  Ambrose, *De fide* and *De excessu fratris*, Augustine's *Confessions*, *Enchiridion* and *De Trinitate*, Ephrem,
  Alphonsus, Leo (but for sermons 25, 29 and 30), Gregory Nazianzen, Irenaeus, Chrysostom on Matthew, Jerome on Tit
  2:15, Cyril on Luke (but for eight Greek scholia), Bellarmine and Aquinas's *Summa*, III q. 83, are read in English;
  Bernard on the Circumcision in Spanish. Bellarmine's is an abridgement, and at three places it leaves out or weakens
  what bears on these Masses; at Ps 2:7, 95:9-13 and 109:3 his Latin was read on the page images. Elsewhere no
  negative may be drawn from the English.
- Chrysostom on the Psalms, on John and on the beginning of Acts, Cyril on Isaiah, Zechariah and John, Athanasius to
  Marcellinus, Eusebius, Hesychius, Didymus, Gregory of Nyssa, Hippolytus, Severian and the attributed *Expositiones*
  were read in OCR Greek with a machine English beside it. They are paraphrased, and the Greek was checked at the
  consequential words. In Athanasius, *Ad Marcellinum* 23, 25 and 26, some psalm numbers are damaged in the OCR and
  are taken from the passage record.
- The two dated Ordos (section 1) are provincial.

## 13. Source registration

`research/source-dispositions.toml` holds the disposition of each of the 342 bindings, with what the witness says. A
binding that holds several texts has a row for each. The 395 rows are 268 admitted, resting on 289 verified passages
with their Catena edges; 62 not commentary; 61 deferred; 4 leads; none rejected. Bindings 179-311 name passages that
the library already had on record, and so do 334, 339 and 340; binding 312 and the rest of 313-342 name the artifact,
with section and line.

**No new source had to be registered.** What is bound here was in the library's records before this study read it, but
for the passages listed below. The four page-image artifacts (1962, Mame 1922, Pustet 1862, Lasance 1945), Aquinas on
John 1 and on Hebrews 1 from Corpus Thomisticum, the two volumes of Bellarmine's Latin, and the archive of the SBL
Greek New Testament were fetched in December 2026 because the library holds them by hash only; each matched its
registered SHA-256.

**Passages registered for this study.** Each was cut from the exact lines of a tracked artifact whose hash was
recomputed, or transcribed from a page image, and has a Catena edge:

- Augustine, *En. in Ps.* 88 s. I 12 and 15, and 109.13, 109.14 and 109.15, with Coxe's Psalm CX sections 8 and 9
  linked to 109.13 and 109.15 as partial English. Not collated with a page image.
- Cassiodorus on Ps 88 (sectiones 16 and 19), Ps 95 (sectio 18) and Ps 97 (sectiones 8-10). Ps 97 sectiones 6 and 7
  are the library's own two records.
- Gregory, *Hom. in Ev.* 8.1, its last two sentences (Lk 2:8-9), and 8.2 (Lk 2:13-14).
- Chrysostom, *Hom. 5 in Io.*, in NPNF I.14, linked to the Greek.
- Bellarmine's whole Latin explanation of Ps 2:7 (*Explanatio in Psalmos*, Paris, Vivès, 1874, I, p. 16),
  transcribed from the page image and compared with the PDF's text layer; O'Sullivan's abridged English is linked to
  it as an excerpt.
- Ephrem, *Hymns on the Nativity* XVIII.8, on Ps 2:7, in Johnston's English (NPNF II.13), from the clean electronic
  text. Not compared with a page image.

The passages of bindings 149-169, 179-311, 334 and 337-340 are the shared library's own records. In 337 and 338 the
bound artifact is the whole work, and the admitted passages are the units that hold the sections used: Ambrose on Ps
1:2 (1.30-34) and on Ps 40:11-14 (40.32-41), and the whole second homily of Augustine on 1 John.

**Read, and without an admitted passage.** The dispositions file names what each lacks.

- Bede, *Hom.* I.6 (OCR lines 2049-2327): a checked transcription, a page collation and a passage record.
- Durandus, Honorius, Rupert, Sicard, Schuster and Guéranger's whole volume: uncorrected machine text. Guéranger on
  the Angel of the great Counsel lies inside the registered passage for the third Mass, which carries no text.
- The context sections of Augustine on Ps 2 (2-4), Ps 88 (s. I, 13-14) and Ps 117 (18-19).
- Aquinas on Jn 1:3-4 and on Heb 1:5: the host reserves its electronic text, so the library holds the hash of each
  page and no text.
- Lapide on Jn 1:3: the library keeps the passage out of the Catena for a defect in the publisher's text; the three
  pointings (lines 116-119) read whole. Lapide on *Consiliarius* in Isa 9:6 (line 2533) is English in the
  publisher's Latin file; that the Seventy add *magni consilii Angelus* as a seventh name is in Latin, at line 2530.
- Bellarmine's Latin on Ps 95:9, 95:11-13 and 109:3: read on the page images, not transcribed.
- *Sermo* 149, printed among Peter Chrysologus's: an author, a checked transcription, a page collation, a passage
  record and a Scripture edge.
- Of bindings 313-336, the texts that expound Scripture, but for Ephrem XVIII.8. Those in clean English (Cyprian,
  Tertullian, Ambrose, Justin, Cyril of Jerusalem, Methodius, Hilary and Augustine in the ANF and NPNF volumes) lack a
  passage record and its Scripture edge; those in OCR (Athanasius, Augustine's and Leo's Latin sermons, Bede, Bernard,
  Aquinas, Bonaventure, Alphonsus and Honorius) lack a checked transcription and a page collation as well. Cyprian and
  Tertullian also lack a standing row (section 5), and Cyprian's *Testimonia* a work record.
- John Beleth on the three Masses: the library's passage is verified and has no Scripture edge.

No passage was cut for the Pustet, Mame and Lasance page images. They are bound and control the text.

**Seen in shared records, not repaired.**

- Gregory, *Hom. in Ev.* 6.1-6 of the Latin Wikisource text is hung twice, under two passage records. Augustine's
  Latin 97.1-4 is registered twice, under dotted and hyphenated numbers; this study names the dotted records.
- Coxe's Psalm CXVIII sections 20 and 21 are registered under a collective 1888 edition, and section 17 of the same
  translation under Wilkins.
- In the publisher's Latin file of Lapide on Isaiah the paragraph on 9:1 (line 2506) breaks off within a word, *Hæc
  ergo præ-*, and the edition record does not list 9:1 among its truncations. The sentences used here stand before
  the break.

## 14. Binding notes

- Bindings 1-6: the 1962 artifact (verified) and five locator passages, each verified against the page image.
- Binding 7: Pustet 1862 page images (rights-control, verified); binding 8 its text layer.
- Binding 9: Mame 1922 page images (rights-control, verified); binding 10 the Mame Preface passage; binding 11 the
  *Communicantes* projection, row `communicantes-nativitate`.
- Bindings 12-13: Lasance page images (translation-control, verified) and text layer (context).
- Bindings 14-20: Clementine verse texts (textual-control); 21-27 Douay (translation-control); 28 the psalm-number
  concordance; 81-82 the Clementine Mt 4:12-17 and 21:5, and Acts 13:33.
- Bindings 29-34, 36-37 and 44-54: Fathers' exegesis (direct-witness). Bindings 35, 38-43 and 55-61: Aquinas on the
  three Masses, Leo's and Nazianzen's sermons, Gregory 8.1 on the three Masses, and the six commentators (reception).
- Bindings 62-63: the *Catholic Encyclopedia* and the Breviary (context); 137-138 the dated Ordos (context).
- Bindings 64-71, 74-78, 83-136 and 139-148: further exegesis and sermons, among them Aquinas's lectures on John and
  Hebrews (75, 139), Lapide (140-144), Guéranger's whole volume (145) and Bellarmine's Latin (146-147) and his
  English at Ps 95:9 (148).
- Bindings 72, 73, 79 and 80: leads, catalog only.
- Bindings 149-169: the witnesses of section 4.3.
- Bindings 170-178: the Hebrew, Greek and English texts of the table in propers/verified.md.
- Bindings 179-196, 255 and 302-305: further witnesses that the readings or sections 4.3 and 7 use.
- Bindings 197-254, 256-301 and 306-312: witnesses read and not used; each binding says why. They are bound so that
  what was read can be checked, and support no statement in a reading.
- Bindings 313-342: the texts of section 4.4, with those read and not used (section 3.3): 326, 330, 335, 340 and 342.
  Binding 341 is the Greek New Testament compared in propers/verified.md. Bindings 325 and 336 name the artifacts of
  53 and 57 again, for another homily of Bede and another work of Honorius.
- Physical line numbers are given in a binding's loci or context where the work's locus pattern does not admit them.
