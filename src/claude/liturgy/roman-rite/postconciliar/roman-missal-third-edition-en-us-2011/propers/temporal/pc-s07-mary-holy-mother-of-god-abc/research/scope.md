# Research scope

Research for the `proper-study` v22 production of this leaf, run
`0e0ad05fb611bf9b`, iteration 0, 16 December 2026, revised at iteration 1
the same day for the research review (§1, "Iteration 1"). The celebration, the
fourteen keyed elements and the branch universe are those of
[`context.md`](context.md), checked here and not changed; the identity and the
leaf audit are [`../instance/manifest.md`](../instance/manifest.md) and
[`../propers/verified.md`](../propers/verified.md); the Missal texts belong to
the canonical owner. Every source named below as read is bound in
[`source-bindings.toml`](source-bindings.toml); their admission to the shared
Catena is recorded in [`source-dispositions.toml`](source-dispositions.toml).
Readings of the evidence are in
[`interpretations.md`](interpretations.md).

## 1. What was checked or corrected

- **Context record.** Read whole and checked against the witnesses. No
  correction. Its inventory, order and keys stand; the occurrence, rank and
  branch resolutions stand.
- **The Missal page.** The 2002 Missal (`…0b458944`) was fetched again at
  research, matched to its registered hash and length, and its text layer read
  at physical pp. 110–111 to compare the antiphons with their sources. It
  prints *Salve, sancta Parens, enixa puerpera Regem, qui caelum terramque
  regit in saecula saeculorum*, then *Vel: Cf. Is 9, 2.6; Lc 1, 33*, *Lux
  fulgebit hodie super nos, quia natus est nobis Dominus; et vocabitur
  admirabilis, Deus, Princeps pacis, Pater futuri saeculi: cuius regni non
  erit finis*. The 2008 corrections (owner, findings 2–4) are not repeated
  here.
- **Owner finding 1, the source of *Salve, sancta Parens*: identified.**
  Sedulius, *Carmen paschale* II.63–64 (fifth century), read on 16 December
  2026 in The Latin Library's transcription
  (`https://www.thelatinlibrary.com/sedulius2.html`, 25,735 bytes, SHA-256
  `b637bce46c81b90d12ce371ec41d5d127fb489796579a0ea5b73912bdc8a91ef`; book II,
  its lines 63–69): *Salve, sancta parens, enixa puerpera regem, / Qui caelum
  terramque tenet per saecula, cuius / Nomen et aeterno conplectens omnia gyro
  / Imperium sine fine manet; quae ventre beato / Gaudia matris habens cum
  virginitatis honore / Nec primam similem visa es nec habere sequentem: / Sola
  sine exemplo placuisti femina Christo.* The antiphon keeps the first line
  whole and recasts the second (*tenet per saecula* becomes *regit in saecula
  saeculorum*); it stops before the poet's *Nomen* and *Imperium sine fine*.
  The transcription is a web text that names no source edition; it
  identifies the source and carries no interpretation. At source registration
  (same day) it was registered with Huemer's critical text (CSEL 10, Vienna
  1885, printed pp. 48–49, read in the Internet Archive OCR only) and
  Sigerson's free English verse (*The Easter Song*, Dublin 1922, p. 99, OCR),
  which renders all seven lines and records the salutation's use as an
  Introit. Huemer's text agrees with the web transcription at II.63–69. His
  apparatus to II.64 reports a reading *regit* against *tenet* under the siglum
  *Parrh.*; the siglum was not resolved and the page image not read, so the
  study should say that the antiphon reads *regit* where Huemer's text has
  *tenet*, and not that the antiphon's editors made the change. Sedulius has
  no row in `author-standing-v1.toml` (§9).
- **Owner finding 2, *Lux fulgebit*.** Compared at research with the
  Clementine Is 9:6 and Lk 1:33. The antiphon names four of Isaiah's six
  titles, omits *Consiliarius* and *Fortis*, and puts *Princeps pacis* before
  *Pater futuri saeculi*; its last clause is Lk 1:33, *regni ejus non erit
  finis*, with *cuius* for *et … ejus*. Its opening, light shining on us
  today, recalls Is 9:2, *lux orta est eis*, without its words. The finding
  stands.
- **Collect: an early source identified.** The Hadrianum (Wilson 1915, printed
  p. 16), *Mense Ianuario, In Octabas Domini ad Sanctam Mariam ad Martyres*,
  has *Deus qui salutis aeternae beatae Mariae uirginitate fecunda humano
  generi praemia praestitisti tribue quaesumus ut ipsam pro nobis intercedere
  sentiamus per quam meruimus auctorem uitae suscipere dominum nostrum iesum
  christum*, with Marian chants. The 2002 Missal reads *per quam meruimus
  Filium tuum auctorem vitae suscipere* (owner, finding 3, for the 2008 form).
  Paul VI, *Marialis cultus* 5, says the restored solemnity is placed on
  1 January *secundum antiquum Liturgiae Urbis Romae indicium* and cites this
  Collect and the first Entrance antiphon. The Gregorian *In Octabas Domini* is
  the witness that the Roman 1 January was already Marian in the eighth-century
  book; no claim is made about earlier history.
- **Still unresolved (§8):** the early sources of the Prayer over the
  Offerings, the Preface, the *Communicantes* and the blessing.
- **Iteration 1.** Two corrections. (a) Cyril of Alexandria's Sermons I and
  II on Luke, in the same held English artifact as Sermon III, and the held
  Greek of PG 72 for all three were read and bound (bindings 72–76); the
  Gospel row (§3), the Greek controls (§4), a new disagreement (§5.6) and a
  bounded search for the title Mother of God (§6) follow from them, and
  Reading 1 in [`interpretations.md`](interpretations.md) is revised. (b) The
  psalm now carries the received Davidic attribution of its Latin and Douay
  titles beside the composition bound (§7), from a new shared chronology
  binding.

## 2. Witness roles

| Role | Meaning here |
| --- | --- |
| Direct exegesis | A Father, Doctor or saint commenting on the appointed verse |
| Documented reception | A saint who himself joins two of this Mass's texts |
| Doctrinal illumination | A magisterial or patristic text that states the doctrine the orations pray, not an exegesis of the reading |
| Liturgical source | An earlier liturgical book or poem from which a Missal text comes |
| Analogue | An ecclesiastical writer (censured or of lesser standing) whose reading shows the range; structural only |
| Textual control | Hebrew, Greek or Latin text read to test what a verse says, or the original-language text of a witness read in translation |
| Lead | Known or catalogued, not read at the locus here |

## 3. Passage-by-passage reception matrix

Uncapped `commentary-work-index discover` was run for each passage on
16 December 2026 (counts are eligible works; "held" means the library has a
copy). `formulary --calendar postconciliar --mass mary-mother-of-god` compared
40 loci and listed no liturgical commentator.

| Element and passage | Direct exegesis read | Documented reception and later saints read | Doctrinal illumination, analogues | Searched or held but not read; negatives |
| --- | --- | --- | --- | --- |
| **First reading**, Nm 6:22-27 (11 works) | None by a Father or saint: Augustine's *Quaestiones* and *Locutiones* on Numbers pass over the blessing (§6). | None read applies the blessing to this mystery. | Theodoret (ecclesiastical writer), *Quaest. in Num.*: the divine name supplies the blessing; the second blessing foretells the epiphany "of our God and Saviour", mercy being the economy in the flesh; the third, peace as reconciliation (Eph 2:14). Severian of Gabala (ecclesiastical writer), *De serpente* 9: the threefold blessing introduces the Trinity. Lapide on vv. 25–27: the Hebrew "make his face shine" and "put my name"; Ps 66 repeats these blessings; he reports Rabanus on the Trinity. All structural. | Held, not read: Origen, *Hom. in Num.* (censured), Hugh, Cyril's *Glaphyra* (not held at the locus). Not held: Denis, Isidore, Lyra, Rabanus, Walafrid. |
| **Psalm**, Ps 67 (66):2-3, 5, 6, 8; response 2a (14 works) | Augustine, *En. in Ps.* 66 (Latin): *Geminus intellectus* of the shining face (God reveals his face; or he lights his image in us, *fecisti nos nummum tuum*); the way is Christ; *salutare tuum* is Christ whom Simeon held, *Ille in utero virginis, qui in manibus senis … per quem facta sunt omnia; et si omnia, et ipsa mater*; "all peoples", not a part; on v. 8, *Unicum genuit, et unum esse noluit … adoptando fecit ei cohaeredes*. Hilary, *Tract. in Ps.* 66: the psalm is the prayer of prophets and apostles; the face is the light of knowledge; *quod nobiscum salutare est, id apud Hebraeum Iesus est*, with Mt 1:21; on v. 7 (not sung), the earth gave its fruit first in the Lord *qui terrenum corpus adsumpsit nihil peccans*. | Augustine and Hilary themselves join the psalm to the Gospels' Child: Augustine to Simeon and the Virgin; Hilary to the angel's naming of Jesus. | The Hebrew title has no name of David; the shining-face verb of v. 2 (§4). | Held, not read: Cassiodorus, Bellarmine, Lombard, Hugh, Jerome's *Commentarioli* and *Tractatus*. Not held: Theodoret, Denis, Albert, Lyra, Walafrid. |
| **Second reading**, Gal 4:4-7 (15 works) | Jerome on 4:4–7: *ex muliere, ut non per illam, sed ex illa natus esse credatur* (against Marcion); *mulier* names the sex, not union with a man; born of woman and under the law for those under law and born of woman; on 4:6, no one would dare say *Pater noster* but by the Spirit crying *Abba*. Augustine, *Exp. Gal.* 30–31: *mulierem pro femina … more locutionis Hebraeorum*; *factum … propter susceptionem creaturae*; *sub Lege … quia et circumcisus est, et hostia pro illo legitima oblata est* (Lk 2:21, 24); adoption makes the Only-begotten *Primogenitus in multis fratribus*; *Abba Pater* in two tongues for Jews and Gentiles. Chrysostom, chapter 4: two objects of the Incarnation, freedom from the curse and sonship; "Had not we been first made sons, we could not have called Him Father". Aquinas, *Super Gal.* 4 lect. 2–3: *ex muliere* refutes Photinus, Ebion, Valentinus and Nestorius, *manifestum est, quod beata virgo est mater filii Dei*; *factum, et non natum*, because the active principle, the Spirit, was separate; *sub lege* as observance (circumcised and presented), not oppression; adoption by conformity to the natural Son; *Abba* cried *magnitudine et fervore affectus*. | Irenaeus, AH III.22.1 and V.21.1: "made of a woman" proves he took flesh from the Virgin; the seed of the woman (Gn 3:15). Cyril and Ambrose join 4:4 to Lk 2:21 (Gospel row). | — | Held, not read: Marius Victorinus, Theodoret, Lapide, Ambrosiaster (structural only), Hugh, Theophylact. Not held: Lombard, Lyra, Denis, Rabanus. |
| **Alleluia**, Heb 1:1-2 (10 works) | Chrysostom, Hom. 1 on Hebrews: the prophets did not see God, the Only-begotten did; "at the end of the days" a comfort; "heir" said of the flesh. Aquinas, *Super Heb.* 1 lect. 1: God spoke *multifarie* (to many persons, at many times, in figures) and *multis modis*; *olim*, because great things had to be learned with the growth of time; all ordered to the one Son. | Aquinas cites Heb 1:1 within his Gal 4:4 exegesis for the fullness of time (Super Gal. 4 lect. 2). | — | Held, not read: Lapide, Theodoret, Hugh, Theophylact. Not held: Lombard, Lyra, Denis. Bernard fragments on Heb 1:1 (Advent sermons) not read. |
| **Gospel**, Lk 2:16-21 (16 works) | Ambrose, *Exp. Luc.* II.53–56: *cum caro Domini videtur, Verbum videtur*; *a pastoribus etiam Maria fidem colligit*; Mary *argumenta fidei conferebat in corde*; the circumcised child is the *Puer natus est nobis* of Is 9:6, *factus … sub Lege* (Gal 4:4); circumcision a sign of purgation, the eighth day of resurrection. Bede, *Hom.* I.7 and I.11 (OCR): Mary *conferebat … ea quae fienda legerat, cum his quae jam facta cognovit*; the shepherds as pastors of the Church; Gal 4:4-5 as the meaning of the Circumcision; the naming with Is 9:6 and Mt 1:21; the eighth day and the daily circumcision of the senses. Cyril, *Comm. Luke*, Sermon III: the Lawgiver subject to his decrees, explained by Gal 4:4-5; the name Jesus, "the Salvation of the people", given with the circumcision; spiritual circumcision in baptism; in PG 72 (col. 495, Greek) the same text quotes Gal 4:4 at v. 21 and says the Father willed his own Son, γεννηθέντα κατὰ σάρκα ἐκ γυναικός, to be named Jesus. Cyril, *Comm. Luke*, Sermon II (English from the Syriac; lemma Lk 2:8–18, which contains the appointed vv. 16–18): on vv. 16–18, the shepherds who ran to tell others are the type of the spiritual shepherds, to whom Christ shows himself "that they may preach Him to the rest" (v. 17); the babe in the manger (vv. 12, 16) is God: "the Only-begotten was made flesh; that He endured to be born of a woman for our sakes" (English only), and "a woman has brought forth in the flesh the Immanuel, Who is Life" (Greek and English); "Look not therefore upon Him Who was laid in the manger as a babe merely". No title in this sermon. | Bernard, *In Circumcisione* 1–2 (OCR and checked text): circumcision proves the true humanity, the name the majesty; the name given at the circumcision "because it was then He began the work of our salvation"; "Jesus has been His name from everlasting"; the name sought in Isaiah's names. Aquinas, *Catena* on 2:15–20 (OCR): Ambrose and Bede on 2:19; a Greek expositor, Mary "comparing them together, perceived in all one harmony"; Bede, that in Bethlehem the pastors find "the virgin beauty of the Church, that is, Mary". | Cyril, *Comm. Luke*, Sermon I, on the adjacent Lk 2:4–5 (illumination, not exegesis of the appointed text): "we proclaim the holy Virgin to be the mother of God", Θεοτόκον … κηρύττομεν (PG 72 col. 483), "because God the Word was made flesh and became man". PG 72 col. 495, on v. 22 (after the appointed text): to refer "their purification" περὶ τῆς ἁγίας Θεοτόκου would be impious. | Held, not read: Bede, *In Lucam*; Lapide; Origen, *Hom. in Luc.* (censured); Augustine, *De consensu*; Gregory, *Hom. in Ev.*; Hugh. Of these, Lapide on 2:16–21, Origen and Augustine were searched for the title only (§6). Not held: Albert, Bonaventure, Denis, Lyra, Theophylact, Walafrid. |
| **Entrance antiphon (b)**, Is 9:2, 6 Vg (12 works) and Lk 1:33 (16 works) | Jerome, *In Isaiam* III on 9:6–7: the child *natus est nobis de Virgine*, Emmanuel; six names, each to be read apart; the LXX's *magni consilii angelus*; empire and peace without end *ab Incarnationis tempore usque in sempiternum*. | Ambrose II.55 and Bede I.11 apply Is 9:6 to the circumcised and named child; Bernard seeks the name Jesus in Isaiah's titles. | Sedulius's *Imperium sine fine manet*, in the lines after the first antiphon's source, says what Lk 1:33 says (§1); an observation, not a source claim. | Held, not read: Cyril, Eusebius (Isaiah); Aquinas, *Super Isaiam*; Lapide; Hugh. On Lk 1:33 nothing was read at the verse; Ambrose II.8 is held (Lk 1:28-33). |
| **Communion antiphon**, Heb 13:8 (13 works) | Chrysostom, Hom. 33 on Hebrews: "yesterday" all past time, "to-day" the present, "for ever" the endless; "Ye have heard of an High Priest, but not an High Priest who fails"; "Do not think that then indeed He wrought wonders, but now works no wonders. He is the same." | — | — | Held, not read: Aquinas, *Super Heb.* 13; Lapide; Theodoret; Hugh; Theophylact. Not held: Rabanus, Lombard, Lyra, Denis, Walafrid. |
| **Entrance antiphon (a)**, *Salve, sancta Parens* | Source: Sedulius, *Carmen paschale* II.63–64 (§1), read in The Latin Library and in Huemer (CSEL 10, OCR). | Sigerson (1922) on its use as an Introit. | Liturgical source only. | Huemer's page images not read; the history of the line's use as an introit not traced. |
| **Collect; Prayer over the Offerings; Preface; *Communicantes*; Prayer after Communion; blessing** | Collect: the Hadrianum (§1). | — | *Marialis cultus* 5 on the solemnity and the Collect. *Lumen gentium* 53 and Augustine, *De sancta virginitate* 6: Mary "clearly the mother of His members, which are we", the sentence the Council quotes; the background of *Ecclesiae Matrem* in the Prayer after Communion. These state doctrine; none is a source of the prayer. | No liturgical commentator held (`formulary`). |

## 4. Textual controls read

- **Numbers 6:22–27.** Clementine and Douay as in `context.md`. The Hebrew of
  Numbers is not held and was not read; Lapide's report of *Illuminet* (v. 25)
  and *ponent nomen meum* (v. 27) is his, and Theodoret's Greek reads
  ἐπιθήσουσι τὸ ὄνομά μου, "they shall put my name". The *Nova Vulgata* state
  read at context has *Illuminet* in v. 25 and *Invocabunt* in v. 27.
- **Psalm 67 (66).** WLC: the title is לַמְנַצֵּחַ בִּנְגִינֹת מִזְמוֹר שִׁיר,
  "for the leader, with stringed instruments, a psalm, a song", with no name
  of David; the Clementine *Psalmus cantici David* and the Douay "for David"
  add it. In v. 2 the Hebrew has יָאֵר פָּנָיו אִתָּנוּ, "make his face shine
  with us"; Lapide notes that the psalm repeats the priestly blessing. The
  Clementine *ut cognoscamus* (v. 3) is the people knowing; Hilary notes that
  the Greek τοῦ γνῶναι has no person and reads it of the way being made known,
  as the *Nova Vulgata* does.
- **Galatians 4:4–7.** Clementine and Douay at 4:1–8. The Greek of Galatians
  was not read; Jerome's *ex/per* and Aquinas's *factum/natum* arguments are
  made on the Latin, and the study must say so.
- **Luke 2:16–21.** SBLGNT: ἐγνώρισαν, "they made known" (v. 17), against the
  Clementine *cognoverunt*; συνετήρει … συμβάλλουσα ἐν τῇ καρδίᾳ (v. 19),
  "kept … putting together in her heart", the verb behind Ambrose's and Bede's
  *conferre*; ἐκλήθη τὸ ὄνομα αὐτοῦ Ἰησοῦς (v. 21).
- **Hebrews 1:1–2 and 13:8; Isaiah 9; Luke 1:33.** Clementine and Douay at
  Heb 1:1–3, 13:7–9, Is 9:2–7 and Lk 1:32–33, compared with the antiphons
  (§1).
- **Cyril's Greek (PG 72), for the English of Sermons I–III.** Payne Smith
  translated Sermons I and II from the Syriac version (the host page heads
  them MS. 12,154 and MS. 12,165) and Sermon III from Aubert's Greek. The
  held Sophia Scriptura transcription of PG 72 was read at 2.1–2.5
  (col. 483), 2.7.1–2.7.3 (col. 485) and 2.10 (col. 495), each matched to
  its artifact lines. It prints catena extracts under lemmata, not the
  sermons: the Sermon II material on the shepherds and the manger stands
  under Lk 2:7–8. It has the Greek of the Sermon I title sentence
  (Θεοτόκον τὴν ἁγίαν Παρθένον κηρύττομεν) and of the Sermon II sentences
  on the shepherds' type, the woman who bore the Immanuel and the babe not
  to be seen "merely". It lacks Sermon II's opening objection, its sentence
  on the Only-begotten born of a woman, and its question "Wouldst thou see
  that He is by nature God, Who in the flesh was of woman?"; those are
  known here only in English from the Syriac. It adds, after v. 21, the
  Virgin's exemption from Lev 12 and the sentence with τῆς ἁγίας
  Θεοτόκου (v. 22), neither of which is in the English of Sermon III.
  At the two places where Payne Smith's notes report Mai's Greek (notes 8
  and 13), the PG 72 text agrees with Mai.
- **Douay–Rheims outside the appointed passages.** Mt 1:21 and Acts 3:15 are
  named by witnesses or by this record; the study should read them in the
  tracked Challoner text before quoting them.

## 5. Disagreements kept

1. **Why "woman" and why "made" (Gal 4:4).** Jerome: *ex*, not *per*, against
   a putative flesh; *mulier* the sex, not marriage. Augustine: *mulier* is
   Hebrew idiom (Eve called woman before she knew a man); *factum* because of
   the creature assumed. Aquinas: *mulier* as in Gn 3:12; *factum* rather than
   *natum* because the active principle, the Holy Spirit, was not joined to the
   mother. The three agree that the text excludes a man's part and affirms
   true flesh; their reasons for *factum* differ, and the study keeps them
   distinct.
2. **Why the sinless child is circumcised (Lk 2:21; Gal 4:4).** Augustine and
   Aquinas: it is what *sub lege* means, as observance. Cyril: by obedience he
   fulfils the law in our stead and redeems from its curse. Ambrose and Bede:
   the rite signifies purgation, and the eighth day the resurrection; Bede adds
   that circumcision once did what baptism now does, and Christ needed
   neither. Bernard: the name is given then because he then began our
   salvation by shedding his first blood. The emphases (obedience, sacramental
   sign, first blood) are compatible; none of these witnesses denies another.
3. **What Mary did in "pondering" (Lk 2:19).** Ambrose: she gathered
   arguments of faith, learning even from the shepherds, and kept silence from
   modesty. Bede: she compared what she had read in the prophets with what she
   saw done. The Greek expositor in the *Catena*: she put together what the
   angel, Zachary, Elizabeth and the shepherds had said and saw one harmony.
   The difference is whether she is chiefly learner or chiefly interpreter of
   Scripture. All three are kept; none is set against another.
4. **The priestly blessing (Nm 6).** No Father or saint read here applies it
   to Mary or to the Name of Jesus. The christological reading of the shining
   face is Theodoret's and the trinitarian reading Severian's (and Rabanus's,
   reported by Lapide); all are structural. The link to the Name of Jesus is
   the *Ordo*'s titulus and No. 95 a, joined by the editor.
5. **Psalm 67 (66):7.** Hilary reads the fruit of the earth as the Lord's
   sinless earthly body; Augustine as the first fruits of the Church at
   Jerusalem. Neither reads the earth as Mary. The verse is not sung.
6. **How the one born of Mary is shown to be God's Son (Lk 2:16; Gal 4:4).**
   Cyril reasons from the Gospel's scene: the swaddled babe in the manger is
   praised as God by the angels and is not to be seen "as a babe merely",
   for "the Only-begotten was made flesh" and "endured to be born of a woman
   for our sakes" (these words survive here only in the Syriac's English), and
   "a woman has brought forth in the flesh the Immanuel" (Sermon II);
   on the adjacent verses he gives the ground of the title, that the Virgin
   is proclaimed Θεοτόκος because God the Word was made flesh and became man
   in a union without confusion (Sermon I). Aquinas reasons from Paul's words:
   if the Son of God was *factus ex muliere*, the blessed Virgin is *mater
   filii Dei*, against Nestorius by name (*Super Gal.* 4 lect. 2). The two
   are compatible; they start from different texts and run different
   arguments, and the study keeps them apart. Cyril does not cite Gal 4:4 in
   Sermon II; he cites it at v. 21 (Sermon III) for the Law, not for the
   title.

## 6. Negative and bounded searches

- Augustine, *Quaestiones in Heptateuchum* IV (Numbers, CSEL text) and
  *Locutiones* IV: the question headings were read; the questions pass from
  the Nazirite offering (6:14) to later chapters. Literal searches for
  *custodiat te*, *ostendat dominus*, *benedicat tibi*, *nomen meum super*,
  *faciem suam*, *inluminet* and *pacem* returned 0 lines in both artifacts
  (recorded with one binding each). Augustine is not cited for Nm 6:22–27.
  This does not reach his sermons.
- Bede's PL 94 columns were read in the optical text only; the page images of
  Hom. I.7 and I.11 were not read (§8).
- No liturgical commentator on this formulary is held (`formulary`).
- No Father or saint was found, in what was read, who reads Nm 6:22–27 of
  Mary or of the Name of Jesus. The search was the discover list above; the
  claim is no wider than it.
- **The title Mother of God in the held witnesses to the appointed passages
  (iteration 1, 16 December 2026).** *Scope*: (a) every held fragment that
  uncapped `commentary-work-index discover` returned on that day as
  overlapping an appointed passage, with or without a lead (Nm 6:22–27;
  Ps 66:2–8 in Vulgate numbering; Gal 4:4–7; Heb 1:1–2; Lk 2:16–21;
  Is 9:2–7; Lk 1:33; Heb 13:8): 300 passage records, all with text, in
  their original language and, where held, in English; (b) every witness
  bound in [`source-bindings.toml`](source-bindings.toml) as direct witness,
  reception or analogue, at the loci it was read (all but Sedulius, the
  antiphon's source, whose page is not retained; passage text, or the
  bound OCR or text lines; the restricted Corpus Thomisticum pages in the
  research copy matched to their registered hashes); (c) the whole of
  Cyril's held English artifact for Sermons I–XI and the whole PG 72
  transcription of his Luke, by `tools/source-library search`. *Method*:
  diacritic- and case-insensitive regular expressions over each text with
  line breaks joined, for Θεοτόκ-, μήτηρ (τοῦ) Θεοῦ, *Dei genitrix* or
  *genetrix* in either order, *Deipara*, *Theotocos*, *mater* (any case)
  *Dei* in either order, *mater filii Dei*, "Mother of God", "God-bearer",
  "bearer of God"; and, reported separately, *mater Domini*, "Mother of
  the/our Lord" and the name Nestorius. *Result*: at an appointed verse
  the title occurs in so many words only in Aquinas on Gal 4:4 (*beata
  virgo est mater filii Dei*, against Nestorius). Cyril uses Θεοτόκος on
  the adjacent Lk 2:4–5 (Sermon I; PG 72 col. 483) and on Lk 2:22 (PG 72
  col. 495), and nowhere in Sermon II or at v. 21; the English artifact
  has "mother of God" on one line only (Sermon I). Three further hits fall
  in fragments whose extent includes an appointed verse but at sentences
  about another text: Bernard, *Super Missus est* IV.11 (*quae Dei mater
  eligebatur*, on Lk 1:38; extent includes Heb 1:1); Severian of Gabala,
  *In cosmogoniam* 4 (ἡ ἁγία θεοτόκος παρθένος, on God's foreknowledge;
  extent includes Is 9:6); Lapide's prologue to Isaiah (*Deipara*, on
  Jer 31:22; "the virgin Mother of God" on Is 7:14 in the held English).
  At the appointed verses Nestorius is named only by Aquinas on Gal 4:4
  (his Hebrews page names him again, on 2:14) and by Lapide on Is 9:6
  (an ecclesiastical writer, structural only: Nestorius's refusal to call a
  child of two or three months God). Jerome on Gal 4:4 calls Mary *sanctam
  et beatam Matrem Domini*; Augustine, *De consensu*, and Lapide quote
  Lk 1:43. No form of the title in Ambrose, Bede (OCR), Augustine, Jerome, Chrysostom,
  Irenaeus, Hilary, Bernard on the Circumcision or the *Catena* (OCR) at
  the loci read. *Limits*: OCR may hide a form; Bede's and the *Catena*'s
  page images were not read; Sermons I and II are read in English from the
  Syriac except where the Greek survives; the search does not reach unheld
  works or the leads in §8.

## 7. Chronology inspected

`chronology-inputs.toml` lists all fourteen elements. `tools/tpt
proper-chronology record --write` and `annotations --presentation
orientation-v4 --write` were run on 16 December 2026; the generated rows were
read:

- **Numbers 6.** The encampment at Sinai, from the third month of the
  departure to the second year (derived). Composition is not dated by the
  corpus.
- **Psalm 67 (66).** Two separate rows and an open occasion. *Traditional
  attribution*: the Clementine title at Ps.66.1, *In finem, in hymnis.
  Psalmus cantici David*, and the Douay "a psalm of a canticle for David"
  name David; the Hebrew heading names no one (§4). A shared chronology
  binding added at iteration 1 (`src/sources/chronology/bindings.yaml`,
  Ps 66:2–3, 5–6, 8 in Vulgate numbering, citing the two titles) gives the
  appointed verses David's reign in the usual chronology, c. 1055–1015 B.C.,
  as the era of the figure the titles name, marked disputed as the corpus
  marks it. It dates neither the writing nor an occasion. *Composition*:
  before c. 165 B.C., the separate Psalter bound, unchanged. *Historical
  setting*: occasion unresolved. The regenerated record and orientation-v4
  rows were read. The study keeps the three apart, says the attribution is
  the Latin and Douay titles' and not the Hebrew's, and does not date the
  psalm to David's reign.
- **Galatians.** A.D. 58 preferred; alternatives 49–50, 53–54, 56, 57–58.
- **Hebrews** (Alleluia and Communion antiphon). A.D. 63–64.
- **Luke 2:16–20.** The Nativity, proposals c. 7–3 B.C.; **2:21** the
  Circumcision, after eight days. Luke's composition is disputed (c. A.D. 70;
  before Acts).
- **Alternative Entrance antiphon.** Two loci, both with rows: Is 9:2, 6
  (Isaiah's ministry, 740–701 B.C.) and Lk 1:33 (the Annunciation, in
  Elizabeth's sixth month). The Isaiah verses are queried in Vulgate numbers
  as the identified basis because the corpus takes Vulgate or Hebrew-psalm
  numbering; the Missal's 2008 locator is the *Nova Vulgata* 9:1, 5.
- **First Entrance antiphon, orations, Preface, *Communicantes*, blessing.**
  No scriptural locator; no rows, with reasons in the inputs.

## 8. Unresolved leads

- Early sources of the Prayer over the Offerings, the Preface *De maternitate*,
  the Nativity *Communicantes* and the blessing *Initio anni*. The
  ancient-sacramentary holdings were not searched beyond the Collect.
- Page images of Bede's Hom. I.7 and I.11 (PL 94) to replace the OCR.
- Cyril, Sermon II: a Greek for the objection, the sentence on the
  Only-begotten born of a woman and the question "Wouldst thou see" (not in
  PG 72 as held); and Payne Smith's 1859 printing behind the modernized host
  text.
- Bede, *In Lucam* on 2:16–21; Origen, *Hom. in Luc.* 12–14 (censured);
  Aquinas, *Super Heb.* 13 on 13:8; Cassiodorus and Bellarmine on Ps 66; Cyril
  on Isaiah 9.
- The Hebrew of Numbers 6 and the Greek of Galatians 4, not held as tracked
  text.
- Huemer's page images for *Carmen paschale* II.63–69 (the OCR alone was
  read), the siglum *Parrh.* in his apparatus to II.64, and the history of the
  line's use as an introit.

## 9. Standing and rights

- **Standing** (`author-standing-v1.toml`): Ambrose, Augustine, Bede, Cyril of
  Alexandria, Hilary, Irenaeus, Jerome and Chrysostom: fathers; Bernard and
  Aquinas: doctors; Rabanus: saint. Theodoret, Severian of Gabala and Cornelius
  a Lapide: ecclesiastical writers, structural only. Origen: censured,
  structural only, not read. Sedulius and Paul VI have no rows; Sedulius is a
  liturgical source here and carries no reading. *Marialis cultus* and
  *Lumen gentium* are magisterial texts, cited as doctrinal illumination.
- **Rights.** Clementine, Douay–Rheims, NPNF, Migne and the 1843 and 1921
  English are public domain. The Sophia Scriptura and CSEL-derived texts are
  licensed as their records state. Corpus Thomisticum and the Holy See's pages
  are restricted: short quotations only, nothing retained in the repository.
  The Missal's Latin and the approved English are treated as protected (owner).

## 10. Source registration

Done at the source-registration stage of this run, 16 December 2026; the
admission of each bound witness to the shared Catena is in
[`source-dispositions.toml`](source-dispositions.toml).

- **Sedulius, *Carmen paschale*.** New work record with three editions: The
  Latin Library's book II (`…b637bce4`, re-fetched and byte-identical),
  Huemer's CSEL 10 (Internet Archive OCR `…9b78ca34`) and Sigerson's 1922
  English (Internet Archive OCR `…b58fda45`). None is retained: the web page
  names no source edition and carries no licence, and no grant covers the
  Internet Archive's OCR derivatives. Huemer's volume is entered as a container
  in the source-containment inventory. Bound as bindings 65–67.
- **The context-stage states.** The *Nova Vulgata* Numbers, Galatians and
  Hebrews pages and the USCCB page for 1 January 2026 (Internet Archive state of
  3 January 2026) were re-fetched, matched the hashes in
  [`context.md`](context.md), and were registered as restricted metadata
  (bindings 68–71).
- **Already-held witnesses.** Eighteen bound passages already had validated
  Catena edges and are admitted; Chrysostom's Homilies 1 and 33 on Hebrews are
  admitted through the NPNF I.14 text the research read, and Theodoret's
  *Quaestiones in Numeros* 11 through the Greek text. That passage's Catena
  edge omits Num 6:22–27, which the question expounds; the omission is reported
  for the edge's owner and not repaired here. The OCR, restricted and unedged
  witnesses are deferred with the checks they still need.
- **Iteration 1 (same day).** Cyril's Sermons I and II on Luke (bindings 72
  and 73) had no passage records. Both were registered from the held English
  artifact (`…3081e336`, hash recomputed and matched): Sermon I, lines 85–115,
  and Sermon II, lines 117–137. Each runs whole from its heading to its close.
  The manuscript notes, page markers and note calls are omitted, and the
  wording is copied exactly from the artifact. Each has a Catena edge at
  the reach of its own lemmata: Lk 2:1–7 for Sermon I and Lk 2:8–18 for
  Sermon II. Both are admitted, Sermon II as direct exegesis and Sermon I as
  illumination from the adjacent verses. The three PG 72 Greek passages
  (bindings 74–76) already had validated edges and are admitted. Theodoret's
  binding 55, now given its locus 4.11, was reread at payload line 234 and
  its disposition repinned.
- **Restricted pages** re-read at research (Corpus Thomisticum `cgl.html` and
  `che01.html`, the Holy See's *Marialis cultus* and *Lumen gentium*, the 2002
  Missal) matched their registered hashes; nothing new was registered for them.
