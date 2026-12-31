# Research scope — `PC-S05-ABC-DAY`

Research stage of `proper-study` v24, run `3bc815e717e2b6c9`, iteration 0, 24
December 2026, checked and revised on 30 December 2026 by the research stage
(iteration 0) of v26, run `733b18d881ec677a`, and corrected the same day by its
iteration 1 and then, for what is held, read and bound, by the source-registration
stage (iteration 1); and corrected again by the research stage (iteration 2), which
read the six commentators of section 3.10 again, each in his own text, and divided
statements about several authors that were true only of some; and a third time by the
research stage (iteration 3), which searched the library by verse for the question on
which each interpretation turns, read the commentators' whole Christmas chapters, and
compared section 2.2 again with the texts; and a fourth time by the research stage
(iteration 4), which read Schuster's Christmas chapter through and set each of his
sentences under the text it is about, checked the other commentators in the same way,
compared the library's records for every verse with this record by script, and tested by
word search what this record says is absent; section 11 was then brought up to date by
the source-registration stage (iteration 4); all by Claude Opus 5.6
(`claude-opus-5-6`). The record rests on
[`context.md`](context.md), the leaf's
[`../instance/manifest.md`](../instance/manifest.md) and
[`../propers/verified.md`](../propers/verified.md), and the [shared Missal
record](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md),
which was read and not changed. The interpretations drawn from this evidence are
in [`interpretations.md`](interpretations.md). Every source used, and every source
that sections 3.1 to 3.11 say was read, is bound in
[`source-bindings.toml`](source-bindings.toml) at its place and has its row in
[`source-dispositions.toml`](source-dispositions.toml). So are the works of section
3.12 that were opened at a quotation, except where its row says otherwise. Three
groups are not bound, and each has its reason where it is listed: the further records
of the index at the end of section 3.11, except those marked there as bound; the works
of section 3.12 that were not opened; and the further quotations of Psalm 2:7, John
1:13–14 and Isaiah 52 that a word search found and that its last two rows describe.

## 1. Sweep bounds

- **Library first.** Authors were read in the repository's registered records, or
  in a fresh copy of a registered remote file whose SHA-256 matched (section 5).
- **Finding aid.** `tools/commentary-work-index discover`, uncapped, was run for Isaiah
  9:6; Isaiah 52:7–10; Psalm 97 (98); Hebrews 1:1–6; John 1:1–18; and for the verses
  Hebrews quotes, Psalm 2:7, Psalm 96:7, Deuteronomy 32:43 and 2 Samuel 7:14. It was run
  on 24 December and twice on 30 December 2026, the second time by iteration 1, and
  every run finished with exit status 0. Iteration 3 ran it again for the verses on
  which the three interpretations turn, one at a time where that asks more of it:
  Hebrews 1:5, Psalm 2:7 and Acts 13:33; John 1:13 and John 1:14; Isaiah 52:7–10; and
  Hebrews 1:1–6. Each run finished with exit status 0. On 24 December the same tool's
  formulary search returned 43 elements for the Nativity and no listed commentary.
- **Second sweep, by wording.** The tracked text files of every work in the
  library were searched for the characteristic words of each appointed verse and
  of the antiphons, in English, Latin and Spanish. This reached 314 works. It
  found authors whom the index does not list for these verses: Ephrem, Justin,
  Novatian, Leo's sermons, Augustine's Christmas sermons, Gertrude, Newman and the
  old lists of readings. A further search for the Latin words of the Collect, the
  other two prayers, the Alleluia verse and Prefaces I and II found the comments
  given in sections 3.7 and 3.8. On 30 December the text files added to the library
  since 23 December were searched for the wording of the appointed verses; 102 of
  them had some of it, and each was looked at in the place. What they added is in
  sections 3.1 to 3.5, 3.11 and 3.12.
- **Third sweep, by question.** Iteration 3 searched all the tracked text files of the
  library for the words of Psalm 2:7 (*this day have I begotten thee*), which 426 files
  have, and then for the characteristic words of John 1:13, John 1:14 and Isaiah
  52:7–10, which 288 files have; many of these are editions of one work. The places
  were looked at in their context in one edition of each work, except in works read
  before, in liturgical books and in modern literature. What bears on *to-day*
  is in section 3.4, on the glory of John 1:14 and the number of John 1:13 in section
  3.5, and the rest in sections 3.11 and 3.12.
- **Fourth sweep, by script.** Iteration 4 took the two registers in which the library
  says which passage explains which verse (`src/sources/commentary/fragment-loci/` and
  `septuagint-native-fragments.yaml`). It listed every passage whose extent touches
  Isaiah 9:6, Isaiah 52:7–10, Psalm 97:1–6, Hebrews 1:1–6, John 1:1–18, Psalm 2:7, Psalm
  96:7, Deuteronomy 32:43, 2 Samuel 7:14 or Acts 13:33, and compared the list with
  `source-bindings.toml` and with sections 3.11 and 3.12. The fragment register gives
  791 such passages. 283 are bound; 32 are named in the row of a volume or corpus that
  is bound; 253 are the same place of a bound passage in another edition or language;
  and 223 are left, which are the same places under another name or division, or belong
  to a work or a part that sections 3.11 and 3.12 name. The finding aid was run again,
  with exit status 0, and each work that it names for these verses was looked for in the
  library. These checks found Aquinas on Psalm 2, Augustine's *Locutiones* on
  Deuteronomy 32:43, and Gregory of Nyssa on Psalm 2 in his book on the titles of the
  Psalms, which this record had passed over.
- **What is said to be absent.** Iteration 4 tested by word search, or by reading the
  passage whole, what this record says that an author does not mention or explain: the
  seven commentators of section 3.10, in their Christmas chapters; Augustine and
  Cassiodorus on Psalm 96:7 (*Hebr-*, *apostol-*); Lapide and Rabanus on Deuteronomy
  32:43 (*angel*); Bede on Acts 13:33 in the *Retractatio*, and on the glory of John 1:14
  (*passi-*, *cruc-*, *resurr-*); Cyril on the glory of John 1:14 (*cross*, *suffer*,
  *resurrect*, *transfigur*, *miracle*); Chrysostom on Acts, homily 29, and Leo, *Sermo*
  29.3, on which day is meant; Athanasius, *Contra Arianos* II.59; Bernard, *In
  Nativitate* V.5; Ambrose on Psalm 118, 3.8.4; Irenaeus III.19.1; Novatian, *De
  Trinitate* 28; and Hesychius on Isaiah 9 and 52. Where it says that no comment was
  found on a prayer or Preface, all the tracked text files of the library were searched
  for its Latin words: *mirabiliter condidisti*, *mirabilius reformasti*, *divinitatis
  consortes*, *reconciliationis … processit*, *cultus nobis*, *perfecta placatio*, *natus
  hodie Salvator*, *immortalitatis … largitor*, *commercium nostrae reparationis*,
  *mortalis infirmitas*, *diem sacratissimum celebrantes*, and for the blessing *per Filii
  sui incarnationem* and *terrena caelestibus*. This found liturgical books, the comments
  that sections 3.7 and 3.8 report, and the same phrases in other matter. The search
  allows for line breaks and not for every fault of machine text.
- **Limits.** The word search reaches texts whose wording it knows and whose
  machine text is sound. It does not reach a remote file that has no tracked text.
- **Standing** is stated in `interpretations.md`. Censured writers (Origen,
  Theodoret, Didymus) were read and support no claim.

The counts are those of iteration 4, except for John 1:13, John 1:14, Hebrews 1:5 and 2
Samuel 7:14, which are those of iteration 3. Psalm 97 was asked for whole, vv. 1–9.

| Passage | Works the index gives | Fragments it adds |
| --- | --- | --- |
| Isaiah 9:6 | 12 | 37 |
| Isaiah 52:7–10 | 11 | 8 |
| Psalm 97 (98) | 13 | 57 |
| Hebrews 1:1–6 | 10 | 22 |
| John 1:1–18 | 17 | 227 |
| John 1:13 | 17 | 22 |
| John 1:14 | 17 | 40 |
| Hebrews 1:5 | 10 | 0 |
| Acts 13:33 | 8 | 8 |
| Psalm 2:7 | 15 | 81 |
| Psalm 96 (97):7 | 13 | 55 |
| Deuteronomy 32:43 | 11 | 3 |
| 2 Samuel 7:14 | 10 | 6 |

## 2. The appointed passages

### 2.1 In their contexts

- **Isaiah 9:6.** The verse gives the reason for the joy of a people who walked in
  darkness (9:2–5): a yoke broken, war gear burned, a child of David's house. The
  antiphon stops at the messenger's title. Verse 7, the throne of David and peace
  without end, is not sung.
- **Isaiah 52:7–10.** The chapter wakes Sion, whose people were *sold gratis* (v.
  3). The reading begins at the runner's feet. Before it stands v. 6, *I myself
  that spoke, behold I am here*, on which Cyril and Aquinas quote Hebrews 1. After
  it come the departure (vv. 11–12) and the servant (from v. 13), whom many will
  be astonished to see.
- **Psalm 98 (97).** Six of its nine verses are sung. The three left out call on
  the sea, rivers and mountains and give the reason, *because he cometh to judge
  the earth*. The judgment that several Fathers find in the psalm is not heard.
- **Hebrews 1:1–6.** The opening sentence and the first three quotations: Psalm
  2:7 and 2 Samuel 7:14 in v. 5, and the call to the angels to adore in v. 6. The chain
  runs to v. 14; the Son's throne (v. 8) and his
  years that do not fail (v. 12) are not read.
- **John 1:1–18.** The whole prologue, or vv. 1–5 and 9–14. The shorter form is
  silent on John the Baptist, on *grace for grace*, on Moses and on v. 18.

### 2.2 Text differences, verse by verse

Compared: the Hebrew (Westminster Leningrad Codex); the Greek of Isaiah, the Psalms and
Deuteronomy (Swete), with Brenton's English; the SBL Greek New Testament with its
apparatus and the Byzantine text (Robinson–Pierpont); the Clementine Vulgate; the *Nova
Vulgata*; the Douay–Rheims (Challoner); and the King James Version. "Both Latin texts"
are the Clementine and the *Nova Vulgata*. "None" means that no difference of sense or
numbering was found among them. The wording of the United States Lectionary was not
read, and nothing here describes it.

**Entrance antiphon and Isaiah 9:6**

| Verse | Differences |
| --- | --- |
| 9:6 | *Numbering:* 9:5 in the Hebrew and the *Nova Vulgata*, and so in the Missal's *Cf.*; 9:6 in Swete's Greek, the Clementine, the Douay and the King James. *Sense:* the Hebrew can be read as four paired names, and the *Nova Vulgata* reads it so (*admirabilis Consiliarius, Deus fortis, Pater aeternitatis, Princeps pacis*); Jerome counts six in it and says that they are not to be joined in pairs. The Clementine has six (*Admirabilis, Consiliarius, Deus, Fortis, Pater futuri saeculi, Princeps pacis*). The Douay, which keeps *God the Mighty* together, has five, among them *the Father of the world to come*; the King James has five, with *The everlasting Father*. The Greek has one name, the messenger of great counsel, and then God's promise of peace. The antiphon has *Puer* and *imperium*, and the Greek's one name. For *imperium* the United States Missal speaks of a sign of rule |

**Isaiah 52:7–10**

| Verse | Differences |
| --- | --- |
| 7 | *Thy God shall reign* is future in the Clementine (*Regnabit*), the Greek and the Douay. The Hebrew has the perfect and the *Nova Vulgata* *Regnavit*: he has begun to reign. The King James has *reigneth*. The Greek begins otherwise, with a season or hour upon the mountains in place of *How beautiful*, and has God say to Sion that he will make *thy salvation* heard, her own; in the others the runner announces salvation, and it is not said whose |
| 8 | *Eye to eye* is in all of them. The last clause differs. The Hebrew can mean that the Lord returns to Sion (so the *Nova Vulgata*, *cum redierit Dominus ad Sion*) or that he brings Sion back (so the King James, *shall bring again Zion*). He converts Sion in the Clementine and Douay, and has mercy on it in the Greek |
| 9 | *Deserts of Jerusalem* in the Greek, both Latin texts (*deserta*) and the Douay; the Hebrew has a word for ruins, and the King James *waste places*. Where the others have God *comfort* his people, the Greek has him show mercy to her |
| 10 | The arm is bared in the Hebrew, the *Nova Vulgata* (*Nudavit*) and the King James; prepared in the Clementine (*Paravit*) and Douay; to be revealed in the Greek. *Shall see* is future in the Greek, both Latin texts, the Douay and the King James |

**Psalm 98 (97):1–6.** The psalm is 98 in the Hebrew and the King James, 97 in the
Greek, the Clementine, the Douay and the *Ordo*, and 98 (97) in the *Nova Vulgata*. The
United States Missal prints 98 (97) at the Communion antiphon. The verse numbers agree.

| Verse | Differences |
| --- | --- |
| 1 | The Hebrew, both Latin texts and the Douay count the title in the verse; Swete's Greek prints it before the first number, and the King James text read here does not print it. The Hebrew and *Nova Vulgata* have only *A psalm*; the Greek, Clementine and Douay add *of David*. The Hebrew, the Greek and both Latin texts say that God's right hand and holy arm have saved *for himself*. The Douay has *His right hand hath wrought for him salvation, and his arm is holy*; the King James has *hath gotten him the victory* |
| 2 | One difference of division: in the Greek *before the nations* goes with the first clause, the salvation made known; in the Hebrew accents, both Latin texts, the Douay and the King James it goes with the justice revealed |
| 3 | The Greek adds *to Jacob* after *mercy*; the others do not have it. *Have seen* is past in all of them |
| 4 | The earth is to shout *to God* in the Greek, both Latin texts and the Douay, and to *the LORD* in the Hebrew and the King James. After that the Greek and the Clementine (*cantate*) have sing; the Hebrew and *Nova Vulgata* (*erumpite*) have break into song. The Douay has *make melody*, the King James *make a loud noise* |
| 5 | None |
| 6 | None in sense for the instruments, which are two in all of them. The Greek and both Latin texts have trumpets of beaten metal (*tubis ductilibus*) and the sound of a horn; the Douay has *long trumpets* and *sound of cornet*, the Hebrew trumpets and the ram's horn, the King James *trumpets and sound of cornet*. *Our* king is in the Douay alone |

The Communion antiphon has *fines* where the psalm in both Latin texts has
*termini*. *Fines* is an older Latin of the same verse: Augustine and Cassiodorus
read the psalm so, in Latin, and comment on the word (`verified.md`, finding 2).
Aquinas quotes the verse with *fines* at Isaiah 52:10 and with *termini* at Isaiah
62. Lombard's own comment has *termini*; Morard's apparatus reports *fines* in one
of his witnesses and calls it a slip from the liturgy. Isaiah 52:10 has *fines*
too, in the future tense. The Missal and the *Graduale* cite the psalm alone for
the antiphon; Durandus, in the printing read, refers it to Isaiah and the psalm
together (`verified.md`, finding 2).

**Hebrews 1:1–6**

| Verse | Differences |
| --- | --- |
| 1 | None in sense. The Douay prints *last of all* at the end of this verse, and the SBL text, both Latin texts and the King James put it in v. 2. The Byzantine text read here ends v. 1 later still, after *has spoken to us in a Son*, and begins v. 2 with *whom he appointed heir of all things* |
| 2 | The Greek has *in a Son*, with no article. For the ages (Greek, and *saecula* in both Latin texts) the Douay has *the world* and the King James *the worlds* |
| 3 | In the Greek, the *Nova Vulgata* (*purgatione … facta, consedit*) and the King James the purification is done and then the Son sits down. In the Clementine and Douay he sits *making purgation of sins*. The Byzantine text, the SBL text and the King James have *by himself*; the apparatus gives other editions without it, and neither Latin text nor the Douay has it. *Our* sins is in the Byzantine text and the King James |
| 4 | None in sense. The Greek participle is *having become*; both Latin texts have *effectus*, the Douay and the King James *being made so much better* |
| 5 | None in sense. The Douay words Psalm 2:7 as *to-day have I begotten thee* here and as *this day have I begotten thee* in the psalm |
| 6 | *Again* stands in the Greek next to *bringeth in*; both Latin texts keep it there (*cum iterum introducit*). The Douay and the King James take it with the quotation: *And again, when he bringeth in*. The words quoted are nearest to the Greek of Deuteronomy 32:43 as Eusebius quotes it (*Eclogae* I.16) and Brenton translates it; the Clementine there does not have them. Swete's text has *sons* where they have *angels*, and Augustine knew Latin copies with each reading (*Locutiones* V.78). Psalm 96:7 has *adore him, all you his angels* in the Greek, both Latin texts and the Douay, and *all gods* in the Hebrew and the King James |

**John 1:1–18**

| Verse | Differences |
| --- | --- |
| 1, 2 | None |
| 3, 4 | Both Latin texts, the Douay, the King James and the Byzantine text end v. 3 with *that was made*. The SBL text takes those words with v. 4: what came to be was life in him |
| 5 | The Greek verb can mean grasp or overpower. *Comprehenderunt* can have both senses, and Aquinas gives both; *did not comprehend it* (Douay) and *comprehended it not* (King James) lean to the first |
| 6, 7, 8 | None. Longer form only |
| 9 | *That cometh into this world* goes with *every man* in the Clementine (*venientem*), the Douay and the King James, and with the light in the *Nova Vulgata* (*veniens*). The Greek allows either |
| 10 | None |
| 11 | None in sense. The Greek and Latin change from *his own* things to *his own* people; the English versions have *his own* twice |
| 12 | None |
| 13 | Plural in all of them. The Greek and Latin have *bloods*, the Douay and the King James *blood* |
| 14 | None in sense. The Greek verb for *dwelt* means to pitch a tent |
| 15 | None in sense that bears on this study: *made before me* in the Latin, *preferred before me* in the Douay and the King James. Longer form only |
| 16 | *And* begins the verse in both Latin texts, the Douay, the King James and the Byzantine text; *because* in the SBL text. *Grace for grace* in the Latin and both English versions; the Greek preposition can also mean in place of. Longer form only |
| 17 | None. Longer form only |
| 18 | *The only begotten Son* in the Clementine, Douay, King James and Byzantine text; *only begotten God* in the SBL text and *Nova Vulgata* (*unigenitus Deus*). Longer form only |

The Alleluia verse and the prayers have no biblical text of their own to compare.

## 3. Reception

References are to the English unless Latin or another language is named.

### 3.1 Entrance antiphon and Isaiah 9:6

| Author and place | What he says there |
| --- | --- |
| Justin, *First Apology* 35; *Dialogue* 126 | The shoulder is the power of the cross; the Angel of great counsel is a name of Christ |
| Irenaeus, *Adv. haer.* III.16.3 | The messenger of the Father's great counsel is the one Son of God |
| Tertullian, *De carne Christi* 14; *Adv. Marcionem* III.19; *Adv. Iudaeos* 10 | *Angel* names an office and not a nature; no king wears his power on his shoulder, but Christ carried the cross |
| Cyprian, *Testimonia* II.21 | The verse is listed under the sign of the cross |
| Novatian, *De Trinitate* 18 and 28 | *Angel* explained by John 1:18 and 14; prophecy tells the future as done |
| Lactantius, *Institutes* IV.12 | He was sent to make the one God known to all nations |
| Ephrem, *Nativity* I and XIII | *Wonder* is his name; the cross on his shoulders is the sign of his kingdom |
| Ambrose, *De fide* III.7–8 and IV.1; *De patriarchis* 31; on Psalm 1, 33.6–7; *De Abraham* I.77 | Shoulder and cross; child of the Virgin, Son of God, with John 1:14; the ram caught by its horns, in which Abraham saw the passion |
| Gregory of Nazianzus, *Or.* 38.2 | The antiphon's words, with the shoulder explained by the cross |
| Jerome, *In Isaiam* III and XIV | Cross or strength; the Seventy's reading |
| Augustine, *Sermo* 187.4 (Latin); *In Io. tr.* 24.7; on Psalm 33, second discourse | Form of a servant; messenger and Lord of messengers; the messenger who sends help to those who fear God |
| Cyril of Alexandria, *In Isaiam* I.5 | Born for us and not for himself; prefers strength to the cross |
| Cyril of Jerusalem, *Cat.* XII.24 | He was Son of God before he was given to us, and his kingdom has no end |
| Jerome, *Ep.* 22.21 | The child whom the Virgin bore breaks the chain of the curse |
| Gregory of Nyssa, *C. Eunomium* XI.3 | The verse speaks of his manhood; he is *Angel* because the Word makes the Father's will known |
| Leo, *Ep.* 28.2 | With John 1:14, that the child's body was real |
| Leo, *Sermo* 59.4 | The cross he carried becomes the sceptre of his power |
| Bede, *In Lucam* I, on 2:7 (Latin) | A little child, so that we may become grown men |
| Bernard, *Super Missus est* III.13–14; *In vigilia Nativitatis* VI.3; *In Circumcisione* II.4–5 (Spanish) | Little so that we may be great, and born for us; the hidden birth made known; use him who is given; the names |
| Aquinas, *Super Isaiam* c. 9 (Latin) | The principality is the cross |
| Aquinas, *Summa theologiae* III, q. 37, a. 2, ad 1 | The names show the way and the end of our salvation |
| Lapide | The rods that magistrates carried, but chiefly the cross, by which he earned his kingdom |
| Haydock | The badges of royalty were worn on the shoulder; and Christ bore his cross |
| Eusebius, *In Isaiam*, on 9:5–7 | The greatness of his rule is seen in the Church throughout the world; the rulers given peace are the apostles and their successors |
| Pseudo-Dionysius, *Celestial Hierarchy* IV | He is called messenger because he announces what he heard from the Father |
| Eusebius, *Eclogae* IV.7 | The child is Emmanuel, and the names tell of Christ's divine power |
| Cassian, *De incarnatione* II.3 | The child who is born is God, and the names belong to his divine nature |
| Aphrahat 17.9 | Isaiah calls him God; the government on his shoulder is the cross he bore |
| Benedict XVI, 24 December 2011; Pius XI, *Quas primas*; Luis de León, *Hijo de Dios*; Newman | See `interpretations.md` |

### 3.2 First reading, Isaiah 52:7–10

Jerome (XIV), Cyril (V.1) and Eusebius (*In Isaiam*, *Eclogae* IV.26–27) read it
of Christ and his apostles. Aquinas gives the letter as the release from Babylon
and then the coming of Christ. Lapide covers vv. 7, 8 and 10; the library has no
record of his on v. 9. The watchmen are the apostles (Eusebius) or the prophets
(Haydock). *How beautiful* is applied to preachers after Romans 10:15 by
Chrysostom (*In Romanos* 18; *In Matthaeum* 32.6, the peace given in church),
Hilary (*In Psalmos*, on Psalms 59 and 65) and Augustine (on Psalms 51 and 59).
Leo (*Sermo* 36.1) finds v. 10 fulfilled in those who are called. The arm is the
Son (Cyril; Eusebius; Jerome, who also allows that the Son shows his own
strength), and Augustine says why (*In Io. tr.* 53.2–3, on Isaiah
53:1): all things were made by him. Origen (*In Ioannem* I) says that the good
things announced are Jesus himself. Hesychius's *Fragmenta in Isaiam* are chapter
headings and explain nothing.

### 3.3 Responsorial psalm and Communion antiphon, Psalm 97 (98)

Augustine (on Psalm 97) reads the whole psalm of Christ. The new man sings the new song
and the old man does not know it; the arm is Christ; Simeon saw; the beaten trumpets are
people drawn out by tribulation. Cassiodorus (Latin) refers the first part to the
incarnation and passion and the second, from v. 4, to the judgment. On v. 3 he says
*mente conspexerunt*, and that Isaiah's promise is fulfilled. Bellarmine expounds each
verse, with the instruments of vv. 5–6 as virtues. Schuster, at the Communion, says that
sin seeks the dark, while the redemption was worked on Calvary in sight of the whole
world, so that all may know the Crucified by faith. Honorius, at the Communion of the
third Mass, says that the height of Christ's divinity is promised to all as still to be
seen. Guéranger hears there the earth's joy at seeing its Saviour made visible in the
flesh. The *Expositiones* under Athanasius's name take the psalm of the first coming.
Eusebius finds both comings in it and more of the second; Theodoret both and more of the
first. For Eusebius too the right hand and the arm are the Saviour. Hesychius says that
the ends of the earth saw what others shut their eyes to. John Paul II gives the Old
Testament sense first and then the Christian. Leo joins v. 2 to our adoption (*Sermo*
29.3, Latin). Peter Lombard's *Magna glossatura* (Latin) puts Augustine and Cassiodorus
together: *Viderunt mente omnes terrae termini*, and *all* because Christ was not given
to some only. Didymus and the *Selecta* under Origen's name were read; both are of
uncertain text and are not used.

### 3.4 Second reading, Hebrews 1:1–6, and the verses it quotes

Chrysostom (Homilies 1–3), Theodoret, Aquinas (Latin) and Lapide comment on the
whole passage. Challoner has notes on v. 3. The Greek catenae of Nicetas and of
Cramer's seventh volume were read at vv. 5–6.

- **Heir** (v. 2) is said of the flesh (Chrysostom), or of the Godhead by nature
  and the manhood by appointment (Aquinas). Ephrem: we are heirs with him.
- **God who spoke** (vv. 1–2): Albert, on Baruch 3:38, with John 1:9.
- **Brightness and figure** (v. 3): Ambrose, on Psalm 35 and *Hexameron* I.19,
  there with the inheritance of Psalm 2:8; Bernard, *In Nativitate* II; Gertrude
  II.6; Bonaventure on John 1:18 quotes v. 2.
- **Made better** (v. 4): Athanasius, *Contra Arianos* I.55–64, and Chrysostom, of
  what he did and received in the flesh; Aquinas, of the union.
- **To-day** (v. 5; Psalm 2:7; Acts 13:33). The authors are set out by what each says
  at the place named. Some stand under two heads, because they say two things.
  - *Eternity.* Augustine (on Psalm 2; *Enchiridion* 49; on 1 John, tr. 2.5), Cyril of
    Jerusalem XI.5, Cassiodorus on Psalm 2 (Latin), who quotes Hebrews 1:3–5, Aquinas (on
    Hebrews, where he allows the birth in time also, and on Psalm 2:7, where he gives
    eternity and no other sense, and derives from it Christ's right to the nations),
    Gregory the Great in passing (*Moralia* 32.4.5), and Lapide by preference, on
    Hebrews 1:5 and on Acts 13:33–34. **At Christmas:** Durandus, who explains the
    Epistle of the third Mass by Hebrews 1:5 and joins it in this to the Gospel;
    Guéranger, on the same Epistle; and Rupert (III.20) and Sicard, on the Introit of
    the midnight Mass, which is Psalm 2:7 (section 3.10). Durandus gives that Introit to
    both births, but explains its *hodie* as *aeternaliter*.
  - *Birth in the flesh.* Ambrose, *De fide* V.1; Bede, *Expositio* on Acts 13:33
    (Latin and English); Cyprian, *Testimonia* II.8, who puts the verse first among his
    proofs that the Son of God *had to be begotten again according to the flesh*; Gregory
    of Nyssa on Ecclesiastes, homily 2, and *In inscriptiones Psalmorum* II.8; Cyril of
    Alexandria on John 7:39, who adds that it is for our adoption; Hesychius on Acts
    13:33, a fragment; Eusebius on Psalm 2, who finds the eternal begetting in Psalm
    109:3; Chrysostom's second remark on Hebrews 1:5; the *Expositiones* under
    Athanasius's name; Honorius, on the midnight Introit.
  - *Jordan.* Hilary, *De Trinitate* VIII.25 and XI.18, and on Matthew 2, where the
    voice is for our adoption too; Justin, *Dialogue* 88, and Methodius, *Symposium*
    VIII.9, both of his being made known to men.
  - *Resurrection.* Hilary on Psalm 2; Bede, *Retractatio* on Acts 13:33 (Latin), who
    quotes Hilary twice and adds no word of his own on the sense; the homily under
    Maximus of Turin's name.
  - *More than one allowed.* Bellarmine, on the psalm, eternity, birth and resurrection.
    In the Latin (*Explanatio*, Paris 1874, I, p. 16) he calls all three literal, but says
    that the verse as Hebrews quotes it cannot be understood of any created generation and
    must be taken of the eternal; and he gathers the birth in the flesh from Cyprian and
    from the Introit of the midnight Mass. The English that is bound is an abridgement and
    has none of that. **At Christmas:** Schuster, who says of the same Introit that the
    verse may be applied to the eternal generation, to the birth from Mary and to the
    rising at Easter (section 3.10). Haydock, on
    Hebrews 1:5 and on Psalm 2:7, where he reports the baptism also. Lapide on Acts
    13:33 sets out the same three as Bellarmine, says that the resurrection *seems
    harsh* to some, and gives his reason for eternity: the Apostle explains the verse so
    in Hebrews 1.
  - *Which day is not said.* Leo (*Sermo* 29.3), at Christmas; Chrysostom on Acts
    (homily 29), who has Paul prove the resurrection from the prophets; Ambrose on Psalm
    40, 11–14, where the Father says the verse to the Son who has risen and returned,
    and recognizes in him *the privilege of my generation*; Jerome on Galatians 4:7,
    where Christ speaks the verse as man, and we are heirs with him.
  - *Bede's two books.* In the *Expositio* he says that the verse is not to be referred
    to the resurrection but to the incarnation, because the next verse is the one on the
    resurrection, and he has the Father say: *Qui ergo … aeternus es, ante saecula
    Filius, nunc in tempore natus apparebis*. The *Retractatio* is the later. Its preface
    says that it was written to add what had been said too briefly or to mend what had
    been said otherwise than he liked. At 13:33 he does not say which of the two he is
    doing. That he changed his mind there is therefore possible and not stated
    **[synthesis]**. Lapide names him among those who take it of eternity, which neither
    book says of the word *to-day*.
- **2 Samuel 7:14** (v. 5): Solomon in the letter and Christ in the figure
  (Aquinas; Haydock; Lapide on the verse, who lists four opinions). Theodoret
  divides the oracle: the son who builds the house is Solomon, and *I will be to
  him a father* is said of Christ, for which he cites Hebrews.
  Augustine (*De civitate Dei* XVII.8) says that whoever thinks the promise was
  fulfilled in Solomon is greatly mistaken, though Solomon was an image of what was
  to come; Rabanus copies him. Eusebius (*Eclogae* I.20) refers it to Christ and
  cites Hebrews 1:5.
- **Bringing in** (v. 6): his taking flesh (Chrysostom; Theodoret; the extract in
  Nicetas; Cyril, on Luke 2:7); his return as judge (Gregory of Nyssa; Bellarmine;
  the note in Haydock). Lapide lists four explanations of *again*, and Aquinas
  three.
- **The source of the quotation in v. 6** is disputed. Lapide, Aquinas and
  Bellarmine take it from Psalm 96:7. The wording is nearer to the Greek of
  Deuteronomy 32:43, which Eusebius (*Eclogae* I.16) quotes in these words and
  explains of Christ's coming, when the nations rejoiced with his people. Bellarmine's
  Latin on Psalm 96:7 (II, p. 157) refuses Deuteronomy as the source, because he finds no
  mention of adoring there in the Hebrew or in the Seventy. On Psalm
  96:7 Augustine (sections 9–10) and Cassiodorus (Latin) contrast the good angels,
  who seek God's worship, with the demons, who seek their own; neither cites
  Hebrews there. On Deuteronomy 32:43 Lapide and Rabanus explain the Latin, which
  has no angels. Lapide also gives the Greek with them, and does not say there that
  Hebrews quotes it. Augustine (*Locutiones* V.78) sets the two readings of the clause
  side by side, *angeli Dei* and *filii Dei*, and does not mention Hebrews.

### 3.5 Gospel, John 1:1–18

Read on every verse: Chrysostom (Homilies 2–15), Lapide, Bonaventure (Latin),
Aquinas in his own commentary (Latin) and in the *Catena aurea*, and the short
*Expositio* printed with Jerome's works (PL 30, Latin). Cyril of Alexandria was
read throughout, except that at v. 1b and v. 2 only the openings of the paragraphs
were read, which argue the Son's equality with the Father against Eunomius. Lapide
on v. 1 was read to his third member. Augustine's Tractates 1 (from 1.16), 2
(whole) and 3, and Bede's homily on vv. 1–14 (Latin) were read.

- **v. 1.** Aquinas uses the *brightness* of Hebrews 1:3 for the Word's being
  always with the Father, as light is with fire.
- **vv. 3–4.** Lapide sets out three ways of dividing the sentence and who holds
  them; Bonaventure also. Augustine, Cyril and Ambrose join *what was made* to v.
  4 in their several ways; Chrysostom refuses it.
- **v. 5.** Augustine: the darkness is foolish hearts, like a blind man in the
  sun. Aquinas gives *comprehenderunt* both its senses: the mind cannot contain
  the light, and those who fought Christ did not overcome it.
- **vv. 6–10.** Aquinas (lect. 5): three reasons for the incarnation, the second
  with Hebrews 1:1–2. Augustine (*In Io. tr.* 2.5–11): John is a lit lamp, and weak
  eyes learn from him that the sun has risen; the Word was in the world as its
  maker, and *the world* that did not know him is those who love it.
- **v. 11.** Cyril: the whole world is his, and Israel more nearly. Benedict XVI
  (2012): the inn without room.
- **vv. 12–14.** See `interpretations.md`, Interpretations 1 and 3.
- **v. 13 in the singular.** Tertullian, *De carne Christi* 19; Irenaeus III.16.2,
  III.19.2 and V.1.3. Ambrose, on Psalm 37:1 (section 5 of his exposition), says the
  words of Christ himself, and ends them *de spiritu sancto natus ac uirgine*. Augustine
  says them of him twice, once of the eternal Word (*Confessions* VII.9.14) and once of
  his birth in the flesh (*De peccatorum meritis* II.38), where he has just quoted the
  verse in the plural. There he changes one thing: Christ was born of flesh and blood,
  but not of the will of man or of the flesh. John of Damascus says them of the Virgin's
  conceiving (*De fide orthodoxa* IV.14). None of the three says that the verse should
  be read in the singular. Schuster takes the verse of Christ's conception by the
  Spirit, *a divine begetting* in which we are allowed a share as often as by faith we
  receive him.
- **v. 14, why it follows v. 13.** Interpretation 3 gives the authors. On these same
  verses Augustine has both explanations (*De peccatorum meritis* II.38), where in the
  second Tractate he has the assurance only; and Cyril, on John 14:20, takes vv. 11–13
  as John's own account of why the Only-begotten became man, one that includes the two
  he finds in Paul.
- **v. 14, seen in the flesh.** Interpretation 1 gives the authors, among them Bede on
  Luke 2:15, Leo's *Sermo* 26.1, Bernard *In vigilia Nativitatis* VI.3 and Albert on
  Baruch 3:38. A scholium in the catena on Luke of the Codex Zacynthius, given there
  to Cyril of Alexandria, also says that the Word, invisible in himself, became
  visible through the flesh; it is a fragment in a catena and is not used.
- **v. 14, glory.** Besides the authors in Interpretation 1, the *Expositio* in PL 30:
  *per transfigurationem, et resurrectionem illius*; Gregory of Nyssa (*In Canticum*
  13), for whom the glory that shone forth when he was made flesh shows that God was
  manifested in it; Ambrose (*In Lucam* I.5–7), for whom those saw the Word who saw his
  glory with Moses and Elijah, and the others saw only the body; Cassiodorus (on Psalm
  96:6, Latin), who says that glory is usually heard and not seen, and that both verses
  mean seeing by the light of the heart; Augustine (*De spiritu et littera* 16), for
  whom it is the glory of God that all sinners lack; Rupert (III.22), for whom it is the
  glory of the incarnate Word's victory over the devil, and who says so at the Offertory
  of the third Mass. Schuster, at the Gospel of that Mass, says that through the veil of
  the Lord's humanity we see *the infinite fulness of grace and truth*. **Bernard** (*In
  vigilia Nativitatis* VI.6) says that it is the glory of the Father's love and of
  grace, and not of power or brightness, and he says so of Christmas Day.
- **v. 16.** Chrysostom: the New Testament for the Old. Augustine: eternal life
  for faith. Lapide lists six senses.
- **v. 18.** Chrysostom and Cyril: the prophets saw likenesses. Aquinas: the
  blessed see God's essence and do not comprehend it.
- **Christmas sermons on the prologue.** Augustine, *Sermons* 184–196 (Latin);
  Leo, *Sermons* 21–30; Bede I.7; Bernard, *In Nativitate* I–V; Newman II.3.

### 3.6 Alleluia verse, *Dies sanctificatus*

Rupert (III.22, Latin) explains *Lux magna* by the true light of John 1:9, who came down
through the cloud of flesh. Sicard and Durandus also have the light of John 1:9, but say
that it came down into the Virgin's womb, and neither names the chant there. Honorius
hears the call of the Gentiles. Bernard uses the opening words in *In Nativitate* V.
Schuster says that by his incarnation the Redeemer consecrates the world, and that the
light is spiritual as well as material. He also says that the verse was borrowed from
the Byzantine liturgy; no Greek witness was read, and the statement is his. Augustine's
*Sermo* 189.1 has a like thought, that the day born today is Christ, and does not quote
the verse. The texts of the chant are in `verified.md`, findings 8 and 9.

### 3.7 Collect

The library was searched for the prayer's own words. No author was found who
comments on it as a Collect. Its early seats are in `verified.md`, finding 4; the
*Manuale Ambrosianum* also has it, among the prayers for the vespers of the
Nativity's vigil. Two authors comment on near relations of it. Guéranger, at the
prayer for the water and wine, says that the mixture stands for the union of the
divine nature with our weak human one, and asks that we be made sharers in the
godhead (*L'année liturgique* X, French). Schuster, at the first prayer of the
older Easter Vigil, which has a like contrast, says that the redemption may be
compared to a second creation (*Sacramentary* II). Bernard (*In Nativitate* II)
and Gregory of Nazianzus (*Or.* 38.13) set our creation beside our remaking as it
does. The *Catechism* (no. 526) quotes the Christmas antiphon on the exchange, not
this prayer. Cyprian's account of the mixed cup (*Ep.* 63.13) bears on the
prayer's last clause, which the priest repeats at the chalice.

### 3.8 Prayer over the Offerings, Prayer after Communion, Prefaces, *Communicantes*, blessing

Their Latin was read in the 2002 Missal and their history is in `verified.md` and
the shared record. The library was searched for the words of the prayers and of
Prefaces I and II.

- **Preface I.** Lapide quotes it twice. On Luke 2:7 he gives as one of the first
  causes of the incarnation that God clothed himself in our flesh so that we could
  see, hear and enjoy him, and says that the Church sings this in the Preface. On
  the First Epistle of John (Latin) he quotes it beside the names of Isaiah 9:6.
- **Preface II.** Its phrase *invisibilis in suis* is Leo's (*Sermo* 22.2). The
  same passage is printed among the sermons of Peter Chrysologus (PL 52).
- **Prayer after Communion.** In the older third Mass, where it had another
  opening, Guéranger says that by his human birth the Lord has given us a pledge
  of a divine one. Schuster says that Jesus is born of woman so that we may cease
  to be the children of woman and be raised to sonship.
- **Prayer over the Offerings, Preface III, *Communicantes*, blessing.** No
  comment was found. Schuster's remark on the *Communicantes* is on its age.

The parallel between Preface I and Augustine's *Sermo* 190.2, and between Preface
II and Leo's *Sermo* 22.2, is one of wording. No borrowing is claimed.

### 3.9 The Mass as a whole

Aquinas (*Summa theologiae* III, q. 83, a. 2, ad 2) says of the third Mass that it
stands for the birth in time and in the flesh, by which the unseen came to be
seen, and is therefore said by day, with the Introit *Puer natus*; or, the other
way about, for the eternal birth. The first Mass he gives to the eternal birth, *in the
Introit of which we say* Psalm 2:7. Benedict XVI's homily of 2011 was given at the
Mass of the Night and touches this Mass at Hebrews 1:1 and in the child of
Isaiah's ninth chapter. No comment on the present Day formulary as a whole was
found.

Schuster gives the three older Masses a meaning of another kind (*Sacramentary* I, pp.
364–365). The midnight Mass commemorates the eternal birth of the Word, the Mass at dawn
his appearing in time *in the humility of the flesh*, and the third Mass *symbolizes his
final coming on the day of the parousia, to judge both the living and the dead*. He says
just before (p. 364) that such mystical reasons are *wholly irrelevant to the early
origin* of the three Masses. So this is what he hears in the third Mass and not why there
is one. At the end of the dawn Mass (pp. 372–373) he speaks again of a *threefold
parousia* in the Christmas liturgy: in poverty at Bethlehem, from the tomb, and as Judge.

### 3.10 The older third Mass of Christmas

*Shared with this Mass:* the Introit, the Communion, the Alleluia verse, the
readings from Hebrews and John, and Isaiah 52 in the oldest lists read. *Shared in
part:* the prayer after Communion, with another opening (`verified.md`, finding
6). *Not shared:* its Collect, its Secret, its Offertory chant, and its gradual,
where this Mass has the responsorial psalm.

| Witness | What it shows |
| --- | --- |
| Würzburg list of epistles (Morin, *Revue bénédictine* 27, 1910, p. 46), *Ad sanctum Petrum* | Hebrews 1, *multifariae*, to *et anni tui non deficient* (v. 12); and Isaiah from *propter hoc sciet populus meus* to *videbunt omnes fines terrae salutare Dei* (52:6–10) |
| Murbach list (Wilmart, *Revue bénédictine* 30, 1913), item IIII, *ad sanctum Petrum in die* | Hebrews 1:1, Isaiah 52:6 and John 1:1, by their first words |
| Hadrianum margin; antiphoner in PL 78; *Graduale Romanum* | The chants (`verified.md`, finding 9) |
| Ambrosian Missal (Milan 1640, pp. 29–30), Mass of the day | Isaiah 9 to the end of v. 7 and then Hebrews 1 from v. 1, before a Gospel from Luke 2: at Milan the prophecy that the antiphon here only quotes was itself the reading. Machine text |

**The seven commentators, each from his own text.** None comments on the present
Mass. Each explains the third Mass as he had it. In the second column stands what
he names or quotes that this Mass also has, and in the third what his Mass had
otherwise and what he does not mention.

| Commentator and his heading | Matches this Mass | Differs, or is not mentioned |
| --- | --- | --- |
| **Rupert**, *De divinis officiis* III.22, *De officio majoris missae* | Introit *Puer natus est nobis*, with the new song of its psalm; the prophet's reading *of this day*, quoted as Isaiah 52:10, with the beautiful feet and the peace of 52:7 applied to the Gospel; the Apostle's reading, quoted as Hebrews 1:1–2; the Alleluia's *Lux magna*; Gospel, John 1:1 and 14 | Gradual *Viderunt omnes* (this psalm, otherwise used); an Offertory from Psalm 88. He does not mention the Communion or the three prayers |
| **Sicard**, *Mitrale* V.6, the chapter on the Nativity, *Officium tertiae missae* | Introit *Puer natus*, with *Cantate Domino canticum novum*; two readings, the first from Isaiah and the second from the Apostle, quoted as Isaiah 52:10 and Hebrews 1:1–2; the great light, though he does not name the Alleluia; Gospel, John 1:1 and 14; Communion *Viderunt omnes fines terrae* | Gradual *Viderunt*; Offertory *Tui sunt caeli*. He does not mention the three prayers of this Mass |
| **Honorius**, *Gemma animae* IV.106, *Major missa, « Puer natus est nobis »* | Introit, with *magni consilii angelus*; two readings, *ex propheta et Apostolo*, of which he names neither book nor passage; the Alleluia, as the call to the Church of the Gentiles to adore; the Gospel, for the height of Christ's divinity; a Communion, whose words he does not quote, in which he says that this divinity is promised to all as still to be seen | A Collect that asks to be freed from the yoke of sin; a gradual from Psalm 97:2; a Sequence; Offertory *Tui sunt caeli*. He does not mention the Secret or the prayer after Communion |
| **Durandus**, *Rationale* VI.13, on the Nativity, *Tertia vero missa* | Introit *Puer natus*, with *Cantate Domino canticum novum*; Epistle *Multifarie* (Hebrews 1); the great light, though he does not name the Alleluia; Gospel, *In principio*; Communion *Viderunt* | The prophecy *Propter hoc sciet* (Isaiah 52) only *in quibusdam Ecclesiis*; gradual *Viderunt omnes*; Offertory *Tui sunt caeli*. He does not mention the three prayers |
| **Schuster**, *Sacramentary* I, pp. 373–377, *The Third Mass—in Daylight* | Introit, Isaiah 9:6 with Psalm 97; Hebrews 1, to v. 12; Alleluia, *A hallowed day*; Gospel, John 1:1–14; Communion from Psalm 97; the prayer after Communion, in its older form | One lesson before the Gospel and **no Isaiah 52**; another Collect and another Secret; gradual from Psalm 97; Offertory from Psalm 88 |
| **Guéranger**, *The Liturgical Year*, Christmas I (Duffy 1868), pp. 225–232, *The Third Mass* | Introit *Puer natus*, with *Cantate*; Hebrews 1:1–12; Alleluia *Dies sanctificatus*; Gospel, John 1:1–14; Communion *Viderunt*; the prayer after Communion, in its older form | One Epistle and **no Isaiah 52**; Collect *Concede*; gradual *Viderunt*; Offertory *Tui sunt*; Secret *Oblata*; at the end a last Gospel, Matthew 2:1–12 |
| **John Beleth**, *Summa de ecclesiasticis officiis* 69, on the three Masses | Introit *Puer natus est nobis*; Gospel, *In principio erat Verbum*, with *Verbum caro factum est* | He names no other reading, no other chant and no prayer of this Mass |

*What they say of* to-day *at Christmas.* The whole Christmas chapters of the seven
were read for this, and not only their third Masses.

| Commentator | The midnight Introit, *Dominus dixit ad me … ego hodie genui te*, unless another text is named | The third Mass |
| --- | --- | --- |
| Rupert III.20 and III.22 | The divine birth: he quotes Augustine on Psalm 2. What is sung at that Mass tells the divine birth, he says, and what is read there the human | He quotes Hebrews 1:1–2 and does not come to v. 5 |
| Sicard V.6 | *Hodie genui te, id est aeternaliter genui te*, with Augustine; he reports that some refer it to the birth in time | It belongs to both births: John 1:1 to the eternal, 1:14 to that in time. He quotes Hebrews 1:1 and not v. 5 |
| Honorius IV.104 and IV.106 | The rising of the true light, when the Son of God, being born, says to the world *Dominus dixit ad me*. At the Gradual, from Psalm 109, he gives both births | He does not mention *to-day*, but says that the messenger of great counsel *diem aeternitatis attulit*, brought the day of eternity |
| Durandus VI.13 | Of both births; *hodie* is explained *aeternaliter*, after Augustine. He reports that some take it of the birth in time | *Epistola … ac Evangelium leguntur de aeterna generatione. Unde dicitur in Epistola: Filius meus es tu: ego hodie genui te*. The words *Multifarie multisque modis* he refers to what happened in time. The Mass as a whole treats of both births |
| Schuster I, pp. 365–366 and 376 | At the Introit (p. 365): it *may be applied to the several generations of the Word—to his eternal and divine generation in the bosom of the Father, to his humble and mortal generation in the virginal womb of Mary, and finally to his glorious generation from the depths of the earth when he rose again on Easter Day*. At the Alleluia, the same verse (p. 366): the Word says it in the weakness of his flesh, and calls on the Father *who had begotten him already in eternity, and who then, in time, bestowed on the Word his most sacred humanity*. At the Gradual, which is **Psalm 109** and not Psalm 2 (p. 366): *the eternal to-day in which the Father has begotten, is begetting, and always will beget the Word* | At the Epistle he says that it proves the Son's divine nature and his place above the angels, and does not explain *to-day*. At the Alleluia: as the Father begot the Word from eternity, *so to-day the Blessed Virgin gives birth to the Redeemer* |
| Guéranger, pp. 149, 186, 225 and 228 | At the Introit (p. 186) he says only that God speaks there to his Son, and does not explain *to-day*. At Matins, on the same psalm (p. 149): *begotten in the day of eternity, and now made manifest on this night* | On the Epistle: *this to-day is the Day of eternity*, a day with neither morning nor evening. The third Mass, he says, honours the eternal birth |
| John Beleth 69 | The first Mass is of the eternal birth | *Quasi compacta et conjuncta*: it tells both births, that in time by its Introit and by *Verbum caro factum est*, the eternal by *In principio* |

So two of the seven explain the *to-day* of this Mass's Epistle, and both take it of
eternity. None of them is a witness to why the reading was first appointed. Amalarius
(*De ecclesiasticis officiis* III.41, Latin) asks only why Mass is said on that day at
night and in the morning, and explains no text of the third Mass.

On the midnight Introit itself Rupert and Sicard take the verse of eternity, Honorius of
the birth, Durandus of both births, and Schuster of both and of the resurrection.

*Isaiah 52 in their Masses.* It was read in the Mass of Rupert and of Sicard, who quote
it, and of Honorius, who has a prophet's reading there and does not name it; that it was
Isaiah 52 is known from the lists above and from Sicard, not from him. Durandus knows it
in some churches only. It was not read in the Mass of Schuster or of Guéranger. Beleth
does not mention it. Those two are therefore no witnesses to Isaiah 52 at this Mass, or
to its place beside Hebrews or John, and nothing they say may be used for it.

The *Ordo*'s *Praenotanda* (no. 95) say that the Christmas readings come from the
Roman tradition. Both lists show Isaiah 52, from v. 6, and Hebrews 1 at this Mass in
that tradition; the Würzburg list alone gives where they end (vv. 10 and 12). They
do not show why the present reading begins at v. 7 or ends its Hebrews at v. 6.
Both lists were read in machine text. Morin notes that the prophet's reading was
kept at the three Masses here and there well into the Middle Ages.

### 3.11 Held works read or opened and not used

| Work | Reason |
| --- | --- |
| Bede on Luke 2:21, on Mark 1 and on Genesis; Rabanus on Genesis and Exodus; Remigius on Genesis; Jerome, *Quaestiones Hebraicae in Genesim*; Chrysostom on Genesis (Homilies 2–3 and the first of the eight sermons); Gregory of Nyssa, *Apologia in Hexaemeron*; Victorinus on the Apocalypse; Cassiodorus, *Complexiones* on 1 John; Ambrose, *De Noe*, *De Cain*, *De Iob*, *De Ioseph*, *De patriarchis* 51, *De paradiso*, *De mysteriis*, *Hexameron* I.29 and I.33; Augustine, *De Genesi ad litteram* V and *De civitate Dei* XI.4; Severian, *In cosmogoniam* and *De serpente*; Clement of Alexandria on 1 John 1 and 1 Peter 4; Challoner on Colossians 1:15; Lapide on 2 John, 3 John and 2 Peter 1:17; Leo, *Sermon* 51.4; Aquinas, *Summa theologiae* III, q. 79, a. 1 | Read at the place where John 1, Hebrews 1, Isaiah 9 or Psalm 2:7 is quoted. The words serve the exposition of another text, or say what a cited author says on the verse itself |
| Ambrosiaster, *Quaestiones* 71, 72, 122; Severian, *In illud In principio* 543, 548; Gaudentius 13; Gregory, *Hom. in Ev.* 8.1; Ambrose, *In Lucam* II.55 and III.1 | Read. They quote John 1 for another argument, or say what a cited author says more fully |
| Augustine, *De consensu evangelistarum* IV.11–12 | Read. A remark on John's Gospel as a whole, the eagle who commends Christ's divinity, and a comparison of its first chapters with the other three. It adds nothing on a verse |
| Augustine, *In Io. tr.* 12.10, 34 and 53.8; on Psalms 90, 92 and 109; on Psalm 97:8–9; *De civitate Dei* XVII.9; Rabanus on the second half of 2 Samuel 7:14 | Read. The last three are on verses not read at this Mass or not quoted in Hebrews. In the others the two births, the power to become sons and the punctuation of John 1:3–4 are given from his own Tractates on the prologue |
| Gertrude II.16; Romance 9 of John of the Cross; Liguori, *Incarnation*, Discourse VI | Read. Devotional use of the verses. Liguori repeats Lapide and Tertullian on the shoulder |
| Chrysostom on Acts, homily 29; Augustine on 1 John, tr. 2; Hilary on Matthew 2; Jerome on Galatians 4:7; Justin, *Dialogue* 88; Methodius, *Symposium* VIII.9 | Read whole or at Psalm 2:7. They are reported in section 3.4. The interpretations use authors who speak of the birth or of Hebrews |
| Gregory of Nyssa on the Canticle, homily 13; Ambrose, *In Lucam* I.5–7; Cassiodorus on Psalm 96:6; Augustine, *De spiritu et littera* 16 | Read at John 1:14. They are reported in section 3.5 and not used: each agrees with an account of the glory for which Interpretation 1 has a fuller witness |
| Augustine, *Confessions* VII.9.14; John of Damascus, *De fide orthodoxa* IV.14 | Read at John 1:13 and reported in section 3.5. Interpretation 3 names the first for the use of the words, and rests nothing on it |
| Amalarius, *De ecclesiasticis officiis* III.41 | Read, in machine text. It explains no text of this Mass (section 3.10). In another place he quotes Jerome saying of Christ that he is *non ex voluntate viri, sed ex Deo natus* |
| Bernard, *In Nativitate* I and IV; Leo, *Sermons* 28 and 30 | Read. On other texts, or on heresies concerning the two natures |
| Chrysostom, *In Ioannem* 1; Lapide's introduction to John and his summary of chapter 1 | Read. They praise or describe the Gospel and explain no verse |
| Theodoret on Romans 10 and 15 and on Exodus, question 68 | Read at the places that touch Isaiah 52:7, Deuteronomy 32:43 and John 1:18. Censured writer |
| Benedict XVI, 24 December 2006 and 23 December 2009; Francis, *Admirabile signum* | Read. Isaiah 9:5 is quoted in the first; the other two expound no appointed verse |
| Alcuin on John 1:1–18 (PL 100, cols 743–753, Latin, page images) | Read at registration. The printing marks most of it as taken from two homilies of Bede, the first of them his homily for Christmas, which is used. Alcuin's additions are short; the fullest is on *grace for grace* (v. 16) |
| The *Exegesis* on the Psalms printed among Bede's works (PL 93), at Psalm 97 | Read at registration, in broken machine text. A short note on the whole psalm, of the Lord's two comings. Its authorship is not established here |
| Peter Chrysologus on John 1:12–14 | Read at the places found. Short remarks within sermons on Matthew and the Creed |
| Origen, *In Ioannem* I and fragments 7–9, 13–14; Didymus; the *Selecta* | Read. Censured writer, or uncertain text |

**Other places the index gives.** The index lists further records for these
verses. They are not bound, except where the reason says so:

| Record | Reason |
| --- | --- |
| Lapide's introduction, rules and tables to Isaiah, and to Deuteronomy; his summaries of Isaiah 9 and 52, Hebrews 1, Deuteronomy 32 and 2 Samuel 7 | They are listed because they cover a whole book or chapter. They were not read; his comments on the verses were |
| Lapide's seventeen rules for reading John | Read whole at registration. Three explain words of this Gospel and are bound: the eleventh (1:9, he enlightened all as far as it depended on him), the twelfth (1:14, *as it were* means *truly*, a glory such as befitted the only Son) and the fourteenth (1:3, an affirmation repeated by denying its contrary). The fifteenth only points to his comment on 1:4. The others explain no verse of the prologue |
| Origen, *In Ioannem* I.89–265, II and VI, the other fragments on John, and the *Selecta* 1055, 1057 and 1099 | Not read, or looked at only at the verse. He is a censured writer whose text could support nothing here |
| Athanasius, *Ad Marcellinum* 2, 9–11, 13, 14, 27–30 and 32; Gregory of Nyssa, *In inscriptiones Psalmorum* I.3, I.5, II.1–3 and II.7; the prologues of Hilary and Theodoret to the Psalms | They are listed because they cover the whole Psalter. The places in the first two works that name an appointed psalm or Psalm 2 or 96 are in section 3.12 |
| Lapide's introduction and argument to Acts and his summary of chapter 13 | They cover the whole book or chapter. His comments on 13:33 and 13:34 were read and are bound |
| Bellarmine on Psalm 97:7–9; Augustine's Latin on verses other than v. 3 | The verses not sung; and the same work as the English that is bound |
| Aquinas on 2 Thessalonians 3:18 | Looked at. He quotes John 1:17 for the word *grace* and says nothing on the verse. It is not bound because the page files that its record rests on are not in the repository |
| Aquinas on John 1:15; the single passages of his *Catena aurea* | The same works, bound whole |

### 3.12 Held works not read through, each with its reason

| Work | Reason |
| --- | --- |
| Theodoret, *Eranistes* (NPNF II.3) | Its places on John 1:14 were located. It argues at length that the Word was not changed, which Chrysostom and Augustine say on the verse; its author is censured and could carry nothing |
| Typus Parisinus catena on Hebrews | It is the catena that Cramer printed, and the file bound as Cramer's holds it whole. The two texts were compared in the first division, on the opening of the letter, and agree |
| Hugh of Saint-Cher; Nicholas of Lyra; Denis the Carthusian; Albert the Great | The parts registered do not reach the appointed passages. Hugh's are on historical books, Proverbs, Maccabees and Psalms 83, 94 and 117; Lyra's and Denis's on historical books, with Tobit in Denis and Proverbs in Lyra; Albert's on Lamentations and Baruch, where Baruch 3:38 was read and is used |
| Theophylact on John and on Paul | The registered parts begin at John 7:52 and do not include Hebrews |
| Gregory of Nyssa, *In inscriptiones Psalmorum* | Searched for the words of Psalms 2, 96 and 97. Three chapters touch them and are bound. II.8 expounds the second psalm and is used in Interpretation 2. II.9 has the Son come down *into "today" from the everlasting majesty into birth in time*, on Psalm 94, and touches Psalm 96 as his reign and the world's gladness. II.11 says that the second psalm foretells his appearing in the flesh. The search did not find Psalm 97 |
| Athanasius, *Ad Marcellinum* | Four sections touch these psalms and are bound. Section 25 names Psalm 97 among those to use for singing to the Lord. Section 26 names it with Psalms 92, 95 and 98, for the benefits that came to us through the Saviour's sufferings. Section 15 names Psalm 2 for the plot against him, and section 23 names Psalm 96 for the Lord's reign. None explains a verse |
| Gregory, *Moralia*; Jerome on Ezekiel, the Minor Prophets, Ephesians; Cyril on the Minor Prophets; Hesychius on Leviticus; Basil and Chrysostom on the Psalms; Chrysostom on Philippians; John of the Cross, *Cántico* and *Llama* | Opened again at registration at the places where the word search finds an appointed verse, and bound at those places. The quotation serves the exposition of another text, but a few explain the verse in passing: Gregory (*Moralia* 18.5.11 and 25.9.24) and Jerome (on Ephesians 5:33), that *as* in John 1:14 affirms and does not compare; Jerome (on Zechariah 4:7) and Cyril (on the same verse), that *grace for grace* is the Gospel for the law; Chrysostom (on Psalm 44:7), that Isaiah 9:6 rises from the child to the Godhead; Cyril (on Malachi 3:1) and Hesychius (on Leviticus 26), that the *angel* of the Greek title is one who announces the Father's counsel. None is used in the interpretations |
| Aquinas, *Super Psalmos*, on Psalm 2; Augustine, *Locutiones in Heptateuchum* V.78 | Opened by iteration 4 and bound. Aquinas is used in Interpretation 2. Augustine is reported in sections 2.2 and 3.4. His *Quaestiones* on Deuteronomy go from 32:5 to 33:2 |
| Lapide on Acts 13:33–34 | Opened by iteration 3 and bound: he treats there the very verse that Hebrews 1:5 quotes (section 3.4, Interpretation 2) |
| Lapide on the remaining books of Scripture; Aquinas on other letters; Angelomus on Genesis; the papal and conciliar collections; Prosper; Chromatius | The word search shows a quotation of an appointed verse inside the exposition of another. They were looked at where the word search finds Psalm 2:7, John 1:13–14 or Isaiah 52, and otherwise not opened. Lapide says at several of them that *as* in John 1:14 marks truth and not likeness, which is the twelfth of his rules and is bound (section 3.11). His and Aquinas's own commentaries on the appointed passages were read |
| Latin, Greek or Spanish editions of works read in English | The same work. The original was opened where a quotation or reading depended on it |
| Missals, prayer books and modern literature that print the verses | They reproduce the text without comment |
| Further quotations of Psalm 2:7: Augustine's *Confessions* XI.13, letters, *Contra Faustum*, the books against Petilian, *De correctione*, *De Trinitate* II, *De consensu* II.14, *In Io. tr.* 117, *Adnotationes in Iob* and a sermon; Ambrose, *Letter* 63 and *In Lucam* III and VI; Clement of Rome 36; Tertullian against the Jews, Marcion and Praxeas; Cyprian elsewhere than *Testimonia* II.8; Lactantius IV.15; the *Apostolic Constitutions* II.32; Eusebius, *Church History*; Aphrahat; Cyril of Jerusalem, *Cat.* VII, X and XII; Gregory of Nyssa elsewhere in *Contra Eunomium*; Aquinas, *Summa* I and other lectures on John; Origen; Leo XIII | Looked at where the words stand. The verse serves another argument: the nations given to Christ for his inheritance, the voice at the Jordan, the distinction of the Persons, or his sonship, kingship or priesthood. What it says of *to-day*, where it says anything, a cited author says of the verse itself. They are not bound for this |
| Further quotations of John 1:13–14 and Isaiah 52:7–10: Ambrosiaster and Origen on Romans; Chrysostom on 1 Corinthians, Ephesians, Colossians and Galatians; Bede on Tobit, on Samuel and on Luke 4:23; Rabanus on Paralipomenon, Joshua, Ruth, Wisdom and Ecclesiasticus; Basil, *De Spiritu Sancto* and *Contra Eunomium*; Dionysius of Alexandria in Eusebius; Origen on the Canticle and on Matthew; Luther on Genesis | Looked at where the words stand. The verse serves the exposition of another text, the two natures, the new birth in baptism, or the praise of preachers. No account of the glory or of the birth from God was noticed there that a cited author does not give; Bede on Luke 4:23 has Augustine's eye-salve. They are not bound for this |

## 4. Corpora not opened

No printed United States Lectionary. No manuscript of the chants or of the lists
of readings. No modern critical commentary on Isaiah, Hebrews or John. No Jewish
commentary on Isaiah 52 or Psalm 98: the library's Rashi and Kimhi are on the
Torah only.

**Not held on these passages** (the catalogue was checked again on 30 December):
Nicholas of Lyra, Denis the Carthusian, Albert the Great and Hugh of Saint-Cher,
who are held on other books (section 3.12); the *Glossa ordinaria*; the commentary
on Isaiah under Basil's name; Theodoret on Isaiah; Jerome's *Commentarioli* and
*Tractatus* on the Psalms; Peter Lombard on Paul, and on Psalms 2 and 96; Rupert on John
and on Deuteronomy; Theophylact on Acts; Cyril's *Glaphyra* and Isidore's *Quaestiones*
on Deuteronomy; and the passage
of John of the Cross's *Subida* on Hebrews 1:1–2. The check was of the works
recorded by name. The library also registers whole volumes of the *Patrologia
Latina* as remote scans, and their contents are not listed as works: Alcuin on John
was found in this way, in PL 100. The machine texts that are kept of such volumes were
among the files searched by wording (section 1). A volume without one was not
searched.

## 5. Retrievals

All on 24 December 2026 unless stated, with a generic client name. The files are
not kept in the repository.

| Source | Result |
| --- | --- |
| Bede, *Hom.* I.7, PL 94 cols 37–44, four page images | HTTP 200. Registered since |
| Bernard, *In Nativitate*, PL 183, nine page images | HTTP 200. The two that carry the places quoted, columns 121–122 and 129–130, are registered since |
| SBL Greek New Testament, John and Hebrews with apparatus, four files | HTTP 200. The archive that contains them was registered, and the single files are registered since |
| Byzantine text, John and Hebrews | HTTP 200. John matched its registered hash; Hebrews is registered since |
| Aquinas on Isaiah, John and Hebrews; Leo's sermons (Latin); John Paul II's audience; Haydock; Benedict XVI, four pages; Francis; *Catechism*, two pages; *Graduale Romanum* (Solesmes 1979) | HTTP 200. All hashes matched |
| Peter Lombard, *Magna glossatura*, Psalm 97, in the edition of Martin Morard (Gloss-e, IRHT-CNRS) | HTTP 200, 95,298 bytes, SHA-256 `3747f67cd2a397588c7c88818ddc600505d58c95d7bc12bbe18bbf13b0281b7a`. Registered since; its text is not kept. The page is built at each request, so the hash will not repeat |
| Fetched again on 30 December to check quotations: the 2002 Missal, the *Ordo*, the English antiphonary of 2010, four *Nova Vulgata* books, the SBL archive, the *Catechism* (two pages), Aquinas on Isaiah, John and Hebrews, John Paul II's audience, Benedict XVI (three homilies) and Haydock | HTTP 200. All hashes matched |
| Leo's sermons (Latin) and Lombard on Psalm 97, fetched again on 30 December | HTTP 200, but the bytes are not those registered. The words quoted from each stand in the new copies |
| Cassiodorus on Psalms 1–25 and 76–100 (Spanish, *Vetera et Nova*), 30 December | HTTP 200. Both hashes matched. Read at Psalm 2:7 (PDF pp. 15–16) and Psalm 96:7 (p. 181) |
| Cassiodorus on Psalms 2 and 96 (Latin, monumenta.ch), 30 December | HTTP 200, 84,043 and 52,231 bytes. The Latin of both is registered and kept; the pages are not |
| Benedict XVI, 23 December 2009 (Spanish); Francis, *Admirabile signum* (English), 30 December | HTTP 200. Both hashes matched |
| *Graduale Romanum* (1908) | HTTP 200, hash matched. The four pages first looked at were not of this Mass. Fetched again on 30 December, hash matched, and read on page images at the third Mass, printed pp. 30–33: the same Introit, gradual, Alleluia, offertory and Communion as in 1979; not used |
| Fetched by iteration 3 on 30 December to compare the texts of section 2.2: four *Nova Vulgata* pages and the four SBL files; and Aquinas on John 1 | HTTP 200. All hashes matched |
| Bellarmine, *Explanatio in Psalmos* (Paris, Vivès 1874), volumes I and II, by iteration 4 on 30 December | HTTP 200, 40,530,866 and 39,711,425 bytes. Both hashes matched. Volume I, p. 16 (PDF p. 18), read in the text layer and on the page image; volume II, p. 157 (PDF p. 160), in the text layer |
| Aquinas, *Super Psalmos* 2–10 (corpusthomisticum.org, `cps02.html`), by iteration 4 on 30 December | HTTP 200, 217,681 bytes. The hash matched. Read at Psalm 2:7–8, nn. 5–6 |
| Aquinas, *Opera omnia* XIV (Parma 1863), at registration on 30 December | HTTP 200, 118,531,843 bytes. The hash matched. Page 154 (PDF p. 170) read on the page image; its words are those of the web text |
| Schuster, *The Sacramentary* I (London 1924), at registration on 30 December | HTTP 200, 149,350,698 bytes. The hash matched. Pages 364–366, 372–373 and 375–377 (PDF p. = printed p. + 16) read on page images |
| *Patrologia Latina* 100 (Paris 1863), 30 December | HTTP 200, 53,811,667 bytes, hash matched. Alcuin on John 1:1–18 read on page images |

## 6. Negative results

Each is a result of the search described in section 1 and no more.

- No comment was found on the Prayer over the Offerings, Preface III or the
  blessing, or on the Collect in its place in this Mass. Sections 3.7 and 3.8 give
  the comments found on the Collect's near relations, on Preface I and on the
  Prayer after Communion.
- No comment on the present Day formulary as a whole was found.
- No author was found who argues from Isaiah's *shall see* to the psalm's *have
  seen* by the tense of the verbs. Cassiodorus treats the second as the fulfilment
  of the first. Novatian states the general rule that prophecy tells the future as
  done, and does not mention these verses. Honorius takes the Communion of the third Mass
  as the promise of a sight still to come, and says nothing of its tense.
- No source is given for the Alleluia verse by the *Ordo* or the *Graduale*.
- No evidence was found that the reading from Hebrews was chosen for its *to-day*.
  Durandus comes nearest. He says that at the third Mass the Epistle and the Gospel
  *leguntur de aeterna generatione*, and proves it of the Epistle by *ego hodie genui
  te* (Hebrews 1:5). That shows how a commentator of the thirteenth century understood a
  reading he had received, on the verse that this Mass still reads. It does not show why
  the older Roman lists, or the *Ordo*, have the reading.

## 7. Disagreements

| Point | Views | Use here |
| --- | --- | --- |
| The glory in John 1:14 | Perceived through the man (Chrysostom, in his signs, his sufferings and his rising; Cyril, in his works; Bede, in the miracles, the transfiguration, the resurrection and the ascension; Rupert, in his victory over the devil); the divine majesty seen by a healed heart (Augustine); the Father's love and grace, and not power or brightness (Bernard); the first two reported (Aquinas) | Left open; Interpretation 1 |
| *To-day* | Eternity, birth, Jordan, resurrection (section 3.4). Bede has the birth in one book and Hilary's resurrection in the other. Bellarmine allows all three for the psalm and only eternity for Hebrews; Schuster applies the midnight Introit to all three | Eternity in Hebrews, with the birth in time joined to it as Bede, Gregory of Nyssa and Schuster join them, and the others reported; Interpretation 2 |
| Why John 1:14 follows v. 13 | Assurance; cause; both | Cause for the claim, assurance for the application; Interpretation 3 |
| Number in John 1:13 | Singular (Tertullian, Irenaeus); plural (the texts collated and the other Fathers who quote the verse). Ambrose, Augustine and John of Damascus say its words of Christ without reading it so | Plural |
| The shoulder | Cross; strength | Both reported |
| *Again* in Hebrews 1:6 | With the bringing in; with the quotation | Stated wherever used |
| *Qua* in the Prayer over the Offerings | The offering; the day | `verified.md`, finding 7 |

## 8. Chronology

`chronology-inputs.toml` gives the citations of each element. The dates are those
of the shared chronology corpus, and the generated record, notes and table follow
from the two. David is dated about 1055–1015 B.C.; the occasion of the
psalm is unresolved. Isaiah's ministry is dated 740–701 B.C. For Isaiah 52 the
table gives that date and the modern one, toward the end of the Exile, about 538
B.C. Hebrews is dated about A.D. 63, with 60–64 as alternatives, and John about
90–100.

Both psalm elements are entered as Psalm 97, as the *Ordo* and the Latin Missal
print them, and the table adds the Hebrew number 98. The Communion antiphon has
one row group, for Psalm 97:3. Isaiah 52:10 is dated under the first reading only.

One point about the generated rows, for the stages that print them: John 1:9–14
leaves the date of the Word's taking flesh unresolved, while the psalm's row gives
the years proposed for the Nativity.

## 9. Rights

The approved English of the Missal was read for comparison. It is not reproduced,
and the descriptions in this leaf were compared with it after their last change.
The wording of the United States Lectionary was not read. Scripture is quoted from
the Douay–Rheims (Challoner). The antiphons and the Alleluia verse are given in
Latin or described, with no English composed for them. The *Catechism*, the papal
homilies and the audience are quoted in single phrases. The *Graduale* (Solesmes
1979) is a restricted file; its references and first words only are reported.

## 10. Unresolved leads

- Schuster's statement that the Alleluia verse is Byzantine needs a Greek source.
- The page images of the Würzburg and Murbach lists and of PL 78 would confirm
  machine text that is plain at the words used.
- The printed United States Lectionary, no. 16, was not read and remains to be
  collated.

## 11. Source registration

Done on 24 December 2026, for the files that section 5 lists, and for the places on
which the interpretations rest, and again on 30 December for the witnesses added
that day. New page images were fetched on 24 December for Bernard's
English (Luddy, pp. 393, 394 and 416), Leo's *Sermo* 29 (PL 54, cols 229–230) and
Athanasius, *Contra Arianos* II.59 and II.64 (pp. 380 and 383).

Checked passages now hold:

- Justin, *First Apology* 35; Irenaeus III.19.1 and III.19.2;
- Hilary, *De Trinitate* I.11; Ambrose, *De fide* III.7.52–53 and V.1.23–25;
- Augustine, *Sermon* 121.4–5, *De Trinitate* XIII.9.12, *Enchiridion* 49 and on
  Psalm 33, section 10; Jerome, *Adversus Iovinianum* II.29;
- Leo, *Sermons* 23.5, 27.2, 29.3 and 36.1 and *Epistle* 28.2;
- Gregory of Nazianzus, *Oration* 38.2 and 38.13; Gregory of Nyssa, *Contra
  Eunomium* IV.3; Athanasius, *Contra Arianos* II.59 and II.64;
- Ephrem, *Nativity* I, III, XIII and XVI;
- Bede, *Hom.* I.7, at five places; Bernard, *In Nativitate* II.4 and V.5, in
  Latin and in English;
- Cassiodorus on Psalm 2:7 and on Psalm 96:7, in Latin, from a web transcription
  that was not collated with a page image.

The other witnesses added on 30 December already had checked passages, except four:
the Spanish translation of Cassiodorus and the two papal texts of 2009 and 2019,
which are under copyright and are not kept, and Leo's *Sermo* 59.4 in Latin, read
for one quotation in uncorrected machine text.

Bede on 1 Peter 1:23 is now bound in the English made for Triptych. The library
withdrew the machine translation that was bound before, because it speaks of a
life that does not know faith where Bede speaks of a life that has no end.

A third registration on 30 December, after iteration 1 of the research, added a
checked passage of Cassiodorus on Psalm 85:16 (Latin, the same kind of web
transcription), which `verified.md` cites, and bound the witnesses that this record
reported as opened and had left unbound, with three that the stage found: Hesychius
on Acts 13:33, Alcuin on John, and the *Exegesis* in PL 93.

A fourth, after iteration 2, added no witness. It put Aquinas's lectures 10 and 11
on John 1 and Haydock's note on Psalm 2:7 among the places bound, and carried the
lines of Durandus on to the end of his third Mass, where the Offertory stands.

A fifth, after iteration 3, made checked passages of:

- Bernard, *In vigilia Nativitatis* VI.6, in Latin (PL 183, col. 112) and in English
  (Luddy, pp. 372–373), read on page images fetched on 30 December;
- the preface of Bede's *Retractatio* on Acts, in Latin, from the web transcription;
- Augustine, *De peccatorum meritis* II.38, *De spiritu et littera* 16 and
  *Confessions* VII.9.13 and VII.9.14; Justin, *Dialogue* 88; and Methodius,
  *Symposium* VIII.9, all in the English of the CCEL texts.

The edges of Bede's *Expositio* on Acts 13:33, Lapide on Acts 13:33 and 13:34, Gregory
of Nyssa on Ecclesiastes, homily 2, Cyril on John 7:39–42 and Ambrose on Psalm 40:11–14
now cover Psalm 2:7 as well, in the original and in English, since each explains it.
None of them was given an edge on Hebrews 1:5, which none of them expounds.

Still without a checked passage, each with its reason in the dispositions:

- Hilary, *De Trinitate* VIII.25 and XI.18; Justin, *Dialogue* 126; Irenaeus
  III.16.2–3 and V.1.3; Cassiodorus on Psalm 96:6, read in a web transcription: no
  passage was made. John Beleth 69: a checked passage exists for one sentence, which
  expounds no verse; the chapter was read in uncorrected machine text.
- Augustine, *Sermons* 187.4, 189.3, 190.2 and 194.4; Bonaventure on John 1; Rupert
  III.20 and III.22; Sicard, Honorius and Durandus on the Nativity; Guéranger on the
  three Masses; and Schuster on Preface I, on the *Communicantes* and midnight
  Communion, and on the station of the third Mass (pp. 367–368 and 373–375): read in
  uncorrected machine text only.
- Leo, *Sermo* 25.2; Aquinas on Isaiah, Hebrews and John; Lombard on Psalm 97: the
  text read is not kept in the repository.
- Tertullian, Cyprian, Novatian, Lactantius, Cassian, Dionysius, Aphrahat, Nicetas,
  John of Damascus, Gertrude, Newman, John of the Cross and Benedict XVI: not in the
  reviewed registry of authors.
- Haydock: read in badly broken machine text only. The registry has him as compiler
  of the Old Testament notes, and reports that others compiled those on the New.
- Cyril of Jerusalem XI.5: the library's record of his *Catecheses* names him
  together with a school and is not matched to him.
- Ephrem, *Nativity* II and XV: no passage was made.
- Alcuin on John: read on the page images of a scan that is not kept. The
  *Exegesis* in PL 93: read in broken machine text.
- Aquinas on 2 Thessalonians 3:18: not bound (section 3.11).

A sixth, after iteration 4, made or took over checked passages of:

- Bellarmine in Latin on Psalm 2:7, *explicatio* 7 whole (volume I, p. 16). The passage
  had been made for another guide and is taken over as it stands. Its edge covers Psalm
  2:7, Hebrews 1:5 and Acts 13:33, because he argues from both apostolic places what
  the verse means there.
- Aquinas, *Super Psalmos* 2, nn. 5 and 6, in Latin, from page 154 of the Parma edition
  of 1863 (volume XIV), read on the page image. Paragraph 5 has its edge on Psalm 2:7
  and paragraph 6 on Psalm 2:8. He cites Hebrews 1 there for Christ's heirship and does
  not explain it, so there is no edge on Hebrews.
- Schuster, *Sacramentary* I, pp. 364–366, 372–373 and 375–377, in English, read on the
  page images. They hold what this record and the interpretations quote from him on the
  three Masses, the midnight Introit, Gradual and Alleluia, and the third Mass. Two of
  the three await an edge: the library's record of the work names English as one of its
  original languages, and until that is corrected the *Catena* refuses a translation.
  The third expounds no verse.

The passage of Justin, *Dialogue* 88, was replaced by another guide's record of the same
text, and its edge now covers Isaiah 11:2 as well.

Bindings 489–502 and their rows were brought up to date with this. Two rows are closed
and owe nothing. The web text of Aquinas on Psalm 2 may not be kept, and the Parma page
has the same words. Augustine, *Locutiones* V.78, is a checked passage that compares two
readings of a clause in the Greek of Deuteronomy 32:43. The Latin verse lacks the clause,
so it stands in the library's register of Septuagint places and has no edge in Vulgate
numbering; and since he names neither Psalm 96 nor Hebrews, it has none there.

Still open: Bellarmine's Latin on Psalm 96:7–8 (volume II, p. 157) has no checked
passage. This record reports it and the interpretations quote only the English.

Each passage admitted in the dispositions has its Scripture edge in the *Catena*. The
preface of Bede's *Retractatio* expounds no verse, so it has none, and the library's
review of held passages records it.
The edge on Bede's *Retractatio* on Acts 13:33 now covers Psalm 2:7 as well, since
his whole comment is on that verse.

## 12. Checked witnesses

`source-bindings.toml` lists every witness with its place, its use and the
fingerprint of its record when it was last read.
[`source-dispositions.toml`](source-dispositions.toml) says for each whether a
passage of it is admitted to the *Catena* and, where none is, what is wanting.
