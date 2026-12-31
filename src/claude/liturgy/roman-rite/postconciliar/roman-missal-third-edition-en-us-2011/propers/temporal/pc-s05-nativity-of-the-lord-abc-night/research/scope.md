# Research scope — `PC-S05-ABC-NIGHT`

Research stage of `proper-study` v24, run `0415b4d7173bfca7`, 23–24 December 2026, by
Claude Opus 5.6 (`claude-opus-5-6`); iterations 1, 2, 3 and 4, on 24 December, and
iteration 5, on 30 December, corrected it after review. The record relies on
[`context.md`](context.md),
[`../instance/manifest.md`](../instance/manifest.md),
[`../propers/verified.md`](../propers/verified.md) and the
[owner](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md). The
readings proposed from it are in [`interpretations.md`](interpretations.md). Every
registered source read for it, used or not, is bound in
[`source-bindings.toml`](source-bindings.toml), except the works of section 3.11, which
were opened only to see whether they treat these verses. The state of their registration
is in section 12.

## 1. Sweep bounds

- **Library first.** Authors were read in the repository's registered records, or
  in a fresh copy of a registered remote artifact matched to its hash (section 6).
  Nothing fetched is kept in the repository.
- **Finding aids.** `tools/commentary-work-index discover` was run, uncapped, on 23
  December for Isaiah 9:1; 9:2–7; Psalm 2:7; Psalm 95:1–3, 4–10 and 11–13; Titus
  2:11–14; Luke 2:1–14; and John 1:14, in the Vulgate's numbers. It maps no
  commentary lead to any of them, and lists instead the held passages that overlap
  each. Those lists were compared with what was read; every work on them is in
  section 3, in a table or in 3.11. `formulary --mass nativity` compared 40 loci and
  listed no work.
- **By work.** The aid lists only works divided into passages, so a homily in an
  undivided volume does not appear. The library was therefore searched a second time,
  author by author and in the whole volumes it holds, for Christmas sermons and for the
  opening words of each appointed verse. That search found the sermons of Bernard, Bede,
  Maximus and Honorius, those printed under Peter Chrysologus's name, and Leo's
  *Sermones* 25, 26, 29 and 30, the discourses of Alphonsus Liguori, Bruno of Würzburg
  on the Psalms, and the *Catechism*. All of them were opened, and the places read in
  each are those named in sections 3.1–3.7. Aquinas on Isaiah, the Psalms and John, the
  *Summa*, the liturgical commentators and Gregory of Nazianzus had been reached in the
  same way.
- **Whole volumes, a third time.** On 24 December the undivided volumes were searched
  again, this time allowing for broken optical text, for the appointed words and for
  Christmas headings. The collected English Fathers (*Ante-Nicene* and *Nicene and
  Post-Nicene Fathers*) were searched for the same words. This added Augustine's
  *Sermones* 184 and 186–190 and 192–196, Ephrem's hymns, Cyril of Jerusalem, Ambrose
  *De fide*, Cassian, Leo's *Sermo* 59, the homily on this Gospel printed under Bede's
  name, two more sermons of Honorius, Bonaventure on John 1:14, Luis de León, two
  encyclicals and the oldest Roman reading lists. A passing quotation in a work on
  another subject was followed only where it says something on one of the three
  questions. The Greek volumes of the *Patrologia* were searched only for Latin words in
  their facing translations, and no claim is made about their Greek.
- **Standing.** `src/sources/inventories/author-standing-v1.toml`, as set out in
  `interpretations.md`. Theodoret, Origen, Didymus and Amalarius are censured there and
  support no reading; the first three were read, and what they say is reported. Benedict
  XVI, Leo XIII, John Henry Newman, Bruno of Würzburg, John Cassian, Tertullian and
  Aphrahat have no row; they are used in support only, or only reported. Pius XI has a
  row as an ecclesiastical writer.
- **Authorship in the collected volumes.** What the editor of each volume says of its
  authorship was read, in notices, prefaces and notes, for every text quoted from Migne
  and from the English Fathers. A volume's title page is not proof of authorship. PL 52,
  *Sermo* 149: the volume gives it to Severian of Gabala wherever it says who wrote it.
  Castillo's Life of Chrysologus, which follows what it calls the more probable opinion
  of the learned, says that Severian composed it (no. 14, col. 40). Mita's Life takes it
  from Chrysologus without naming anyone (no. 12, col. 70), and Mita, quoted in the
  editor's entry on *Sermo* 152, calls it Severian's. The editor's judgment on the
  sermons is that it is *dubio procul* to be ascribed to Severian (*Censura*, at the end
  of cols. 181–182 and in 183–184), and a note at the sermon takes Severian as the
  preacher (col. 599, note b). The note at its title (col. 598, note f) can be read the
  other way, because it quotes from some earlier editions a title saying that some think
  the sermon Severian's, *sed falso*. That is the title's opinion and not the volume's:
  the note sends the reader to the *Censura*, which quotes the same title and answers
  it. The volume still prints the sermon among Chrysologus's. No doubt is raised about
  146–148. PL 57: the editor gives homilies 6–13 to Maximus on the strength of the
  manuscripts, though 11 had been printed among Leo's sermons and 12 among Augustine's.
  PL 38: the editors keep all the Christmas sermons used here for Augustine; they report
  that one manuscript gives 185 to Maximus, that 189 was restored by another editor from
  seven manuscripts which they had not seen, and that others had doubted 192, 195 and
  196. PL 131: the commentary on Genesis printed as Remigius's is Haimo of Auxerre's, as
  the library's records show. PL 142: the editor calls Bruno of Würzburg's work a
  compilation, chiefly from Cassiodorus. ANF 3: a note on Tertullian's *Adversus
  Iudaeos* reports the opinion that all after the opening of chapter 9 is another
  hand's, drawn from *Against Marcion*; chapter 10 falls under it. PL 94 and PL 30 are
  reported in their rows. Hippolytus, Didymus and Hesychius are read in fragments from
  Greek catenas, whose attributions are disputed. The notes on the Psalms and the
  fragments on John printed as Origen's come from such catenas too. On the other texts
  used from these volumes no doubt was found in the notices held. Modern editions were
  not checked for any of them.
- **Language.** *Latin* or *English* in the tables is the language read. Most of the
  English of Cyril on Isaiah and John, Hilary, Eusebius, Chrysostom on Hebrews and John,
  Ambrose and Gaudentius, and of Augustine's Tractates 3 and 34 on John, is a modern
  machine-made translation published by Sophia Scriptura. For Augustine on John and for
  Chrysostom on John and Hebrews the library also holds older translations made by
  people (*Nicene and Post-Nicene Fathers*, series 1, vols. 7 and 14). The sentence
  quoted from Tractate 3, on the Word not ashamed to be born, was compared there and
  says the same. Lapide's English is of the same kind. In iteration 5 the places where
  `interpretations.md` rests on an author's wording, or sets two of his readings side by
  side, and only a translation was then bound, were compared with the Greek or Latin, some
  of it held in the library and the rest fetched (section 6). The originals named in
  section 6 are now bound, and section 12 lists them; the tables of section 3 still name the
  language of the text first read. Three places had to be corrected:
  *the government* at Ambrose, *De fide* 4.1.6; *the source of life* at Leo 26.2; and
  Bellarmine on Psalm 95:13, where the English leaves out half of what he says. Ephrem
  and Aphrahat were not compared, since their Syriac was not at hand, nor were Irenaeus,
  Cyril on John 1:14 and Alphonsus Liguori. In Bernard's fifth Christmas sermon the line
  on *seeming impotence* is lost in the optical text of PL 183 and was not compared. No
  argument rests on a single word of these.

## 2. The appointed passages in their contexts

Read in the Douay–Rheims (Challoner), with the Clementine beside it.

- **Isaiah 9:1–6 (9:2–7).** Before it: people who consult wizards look on the earth
  and see *trouble and darkness* (8:21–22), and the land of Zabulon and Nephtali
  has been afflicted (9:1). After it, *the Lord sent a word into Jacob* (9:8), and
  judgment on Israel's pride begins. The poem is a flash of light between two
  threats. *The day of Madian* is Judges 7: Gideon's three hundred came into the
  camp at the start of the midnight watch with lamps in jars, and the enemy
  fell to his own swords. Isaiah names the day and not the night. Honorius retells the
  night raid at Isaiah's words, for the octave of Christmas (3.2); he does not
  compare that night with the shepherds'.
- **Psalm 96 (95).** The title places it *when the house was built after the captivity*.
  Not in the Lectionary's psalm: the Lord is above the gods of the nations, who are
  devils (vv. 4–6); the nations bring gifts to his courts (vv. 7–9); *the Lord hath
  reigned* (v. 10).
- **Psalm 2.** The antiphon is one verse of a psalm on kings in revolt. God has set his
  king on Sion (v. 6). The king reports God's decree (v. 7); he is offered the nations
  (v. 8); kings are told to serve with fear and to *rejoice unto him with trembling* (v.
  11). The Missal prints v. 7 only. The chant books set other verses of the psalm to it
  (3.9).
- **Titus 2:11–14.** Paul has told old and young, and slaves, how to live (vv.
  1–10). *For* the grace of God has appeared: these verses are the reason. The next
  chapter speaks of a second appearing word, *the goodness and kindness of God our
  Saviour appeared* (3:4), read at the Mass at Dawn.
- **Luke 2:1–14.** The shepherds' journey follows (vv. 15–20). Gabriel has already
  promised the throne of David and a kingdom without end (1:32–33), in Isaiah's
  words.
- **John 1:14.** The Prologue's verse; before it, those who receive the Word are
  *born, not of blood … but of God* (1:13).
- **Places cited by the readings.** Psalm 2:7 at Acts 13:33, Hebrews 1:5 and 5:5;
  Psalm 109:3; Philippians 2:5–11 and 3:9; 2 Corinthians 8:9.

## 3. Reception matrix, passage by passage

*Use* gives the reading: 1 `born-today`, 2 `two-appearings`, 3 `child-who-rules`;
*read* means read and reported but supporting none. *Censured* marks an author read
whom the standing inventory keeps from supporting a reading. A number says that the
passage supports that reading. It does not say that `interpretations.md` quotes it:
Methodius, Bruno of Würzburg on Psalm 2 and Cassian 2.3, for example, are not quoted
there.

### 3.1 Psalm 2:7 (first Entrance antiphon)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Augustine, *En. in Ps.* 2 | 2.6–7 | Latin; 2.6 also English | The day may be taken of the birth in the flesh; but *hodie* signifies presence, and so the eternal begetting is meant. *Postula a me* is said of the man assumed | 1 |
| Chrysostom, *Hom. in Hebr.* | 2, on 1:5 | English | *You are my Son*: from the Father; *today*: of the flesh, in which he shares the lowly words | 1 |
| Hilary, *Tract. super Psalmos* | 2 | English | Neither the virgin birth nor baptism, but the firstborn from the dead, on Paul's authority | 1, limit |
| Aquinas, *Super Psalmos* | 2 n. 5–7 | Latin | Not wholly fulfilled in David. The eternal generation: its manner (*dixit*), property (*Filius meus*) and eternity (*hodie genui te, idest aeternaliter*). Lordship over the nations by inheritance, because he is Son, and by merit, through prayer and the passion | 1, 3 |
| Aquinas, *Summa* III | q. 83 a. 2 ad 2 | English | The three Masses and the threefold birth; this Mass begins with the eternal one and has the Gospel of the temporal, because he was truly born at night | 1 |
| Bellarmine, *In Psalmos* | 2:1–2, 6–8 | English | Three generations alluded to | 1 |
| Eusebius, *In Psalmos*; *Eclogae* 2.2 | 2 | English | *Today* is a word of time; the verse speaks of the birth | 1 |
| *Expositiones in Psalmos* under Athanasius's name | 2 | English | *You are*: before the ages; *today*: in the flesh; the Father makes that birth his own | 1 |
| Leo, *Sermo* 29.3 | as named | Latin | The Father says it to the Son, into whose company we are taken by adoption; Isaiah's light is quoted just before | 1 |
| Cyril of Jerusalem, *Catecheses* | 11.5 | English | *This to-day is not recent, but eternal: a timeless to-day, before all ages* | 1 |
| Ambrose, *De fide* | 5.1.24–25 (25–26 in Migne's Latin) | English; Latin too | *To-day* is said of the taking of our flesh, and it is Arius who refers it to the eternity of the divine birth, noting that the word is *to-day*, not *yesterday*; for Ambrose *yesterday* is Christ's eternity and *to-day* his human body. Acts 13:33 is quoted | 1 |
| Ephrem, *Hymns on the Nativity* | 18.8 | English | David sings the verse in the Church on this feast, joined to *in the glories of holiness* (Psalm 109:3) | 1 |
| Augustine, *In Ioh.* | 2.13 | English | The only Son was *unwilling to remain alone*. Psalm 2:7–8 is quoted: those he makes brothers and joint heirs become his inheritance | 1 |
| Justin, *Dialogus* | 88 | English | Said at the Jordan: his birth takes place for men when they come to know him | read |
| Methodius, *Symposium* | 8.9 | English | *You are* and not *you became*; *this day*: he who was before the ages is made known on earth, and is born in those who know him | 1 |
| Leo XIII, *Annum sacrum* | on Psalm 2 | Latin | Christ's power over all rests on *Filius meus es tu*: as the King's Son he is heir | 3 |
| Lapide, *In Acta* | 13:33 | English | Prefers the eternal birth, with Augustine; reports Ambrose joining it to the resurrection | read |
| Bruno of Würzburg, *Expositio Psalmorum* (after Cassiodorus) | 2:6–8 | Latin | *Hodie* shows that he is co-eternal; *Postula* is said of the manhood | 1 |
| Theodoret, *In Psalmos* | 2 | English | The words suit the manhood, not the Godhead | censured |
| Origen, *Selecta in Psalmos* | cols. 1099–1117 | English | The numbering of the psalm in Acts; the heir of all | censured |
| Didymus, fragment on the psalm (from a Greek catena) | on 2:8 | English | *Ask of me* is said for our sake | censured |
| Athanasius, *Ad Marcellinum* | 26 | English | How to pray the psalm | read |
| Gregory of Nyssa, *In inscr. Psalmorum* | 2.8, 2.11 | English | The psalm's place in the order; the Son came down into *today* | read |
| Bede, on 2 Peter 1:19 | as named | English | The *firmer prophetic word* is this verse, said in the person of the Mediator | read |
| Lapide, *In Hebr.* 1:5; *In 2 Petr.* 1:17 | as named | English | Collects the senses, eternal, temporal and of the resurrection | read |

### 3.2 Isaiah 9:1–6

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Jerome, *In Isaiam* | 3.9.1, 3.9.2, 3.9.6 | Latin; 3.9.2 also English | Fulfilled in Galilee; the shadow of death lies on sinners who can still repent. The nation multiplied is the Gentiles, the joy not increased is over Israel. The yoke broken without an army. Six names, taken singly; the shoulder is the cross or the arm; the reign from the incarnation | 2, 3 |
| Cyril of Alexandria, *In Isaiam* | 1.5.17–22 | English | The exactors are Satan and his powers; the child truly born; the shoulder strength rather than cross; he rules no longer over Judea alone | 1, 3 |
| Aquinas, *Super Isaiam* | 9, lect. 1 | Latin | Literal of the Assyrian and of divine consolation up to the child; the child is Christ (Luke 2:11), not Hezekiah; the shoulder is the cross; the throne is the Church; what he is given to us as | 1, 3 |
| Aquinas, *Summa* III | q. 37 a. 2 ad 1 | Latin | The names mark the way and the goal of salvation | 3 |
| Ambrose, *De fide* | 3.7.53, 3.8.54–58; 4.1.6 | English; Latin too | The two verbs differ: the child of the Virgin *is born*, and the Son, who was before us, *is given*; the angel's words to the shepherds are quoted for it. *To us* means to those who believe. At 3.7.53 he reads *whose beginning was upon His shoulder*: that beginning is the cross, the beginning of courage for the martyrs. At 4.1.6 the angels see the trophy of the cross. The Latin has *cujus principium super humeros ejus* at both places; *the government* at 4.1.6 is the English translator's word | 1, 3 |
| Leo, *Sermo* 59.4 | as named | English | Fulfilled when he carried his cross: a mockery to the wicked, and to the faithful the sceptre of his power | 3 |
| Augustine, *Sermo* 187.4 | on Christmas | Latin | *Puer natus est nobis* for the form of a servant that was seen; Emmanuel for the form of God that was hidden. John 1:14 is quoted beside it | 1 |
| Ephrem, *Hymns on the Nativity* | 1; 5; 13.3 | English | Isaiah's words come true today; David's throne is established; the cross on his shoulders was the sign of his kingdom | 3 |
| Homily printed among Bede's (PL 94, III.31) | cols. 336, 338 | Latin | The people in darkness are all who believe; *parvulus natus est nobis*, that we might be made great | 1, 2, 3 |
| Cassian, *De incarnatione* | 2.3 | English | One who is born and is called *God the mighty* cannot be divided in two | 1 |
| Justin, *Apologia* I 35; Tertullian, *Adversus Marcionem* 3.19 and *Adversus Iudaeos* 10; Aphrahat, *Demonstratio* 17.9 | as named | English | The shoulder bears the cross. Tertullian: other kings carry the sign of their power on the head or in the hand. That stands in both his places, and the doubt about *Adversus Iudaeos* (section 1) does not touch the other | 3 |
| Pius XI, *Quas primas* | on Isaiah 9:6–7 | English | The chief prophecy of Christ's kingship, which is a reign of justice and peace | 3 |
| Luis de León, *De los nombres de Cristo*, *Príncipe de Paz* | ed. Onís, vol. 2, pp. 133–135, 149–163, 192–195 | Spanish | Peace is good order, first in the will. Laws and disciplines could not give it; Christ alone does, by grace that heals the will | 3 |
| Chrysostom, *Hom. in Matth.* | 14.1 | English | The light sprang up of itself; they did not run to it | 2 |
| Ambrose, *De paradiso* 29; *In Lucam* 4.43 | as named | English | The light arose by grace and not by merit; the great light is Christ, who spoke before he was born of the Virgin | 1, 2 |
| Ambrose, *De patriarchis* | 31 | Latin; English | *Cuius principium super umerum eius*: the beginning on the shoulder is the power of the Godhead over the suffering body, or the cross rising above it. The English held has *government*, where the Latin has *principium* | 3 |
| Ambrose, *De interpellatione Iob et David* | 4.17 | Latin | The verse, with *cuius initium super umeros eius*, shows that he was great even when he seemed little. Nothing is said of what the shoulder means | read |
| Ambrose, *De patriarchis* 28–30; *De Abraham* 1.77 | as named | English; Latin | Isaiah's light in Zabulon and Nephtali, and mercy for the nations; Issachar a figure of Christ. The ram caught by its horns is the flesh lifted up from the earth, with *cujus principatus super humeros ejus* (*De Abraham*) | read |
| Honorius, *Speculum Ecclesiae*, on the octave of Christmas and on the Finding of the Cross | PL 172, cols. 841–842 and 943–944 | Latin | *The day of Madian*: Gideon's men come by night with lamps hidden in jars. Madian is the devil, Gideon Christ, the jar his humanity and the lamp his Godhead; the exactor's sceptre is broken by the cross. In the second sermon Isaiah's government on the shoulder is the cross laid on Christ | 3 |
| Eusebius, *In Isaiam* 9.1–3; *Eclogae* 4.7 | as named | English | The light in Galilee; the *Angel of great counsel* of the Greek; peace without end | read |
| Bernard, *Super Missus est* 3.13–14, 4.1; *In Circumcisione* 2.4–5 | as named | English; Spanish | Given for us and made little; the throne *over* Sion; the names are the name Jesus poured out | 1, 3 |
| Bernard, *In Circumcisione* 1 and 2.1–3 | on Luke 2:21, quoting Isaiah 9:5/6 | Spanish | The circumcision proves his manhood and the name his majesty; the eighth day; the child born to us is rightly called Saviour when he first sheds his blood | read |
| Bede, *In Lucam* | on 1:32–33 | Latin | The empire of Isaiah 9:7: not conquest, but judgment and justice in believers | 3 |
| Bellarmine, *In Psalmos* | Psalm 88, explanation 3 | English | Isaiah's words on David's throne apply to Christ alone | 3 |
| Gregory of Nazianzus, *Or.* 38 | 1–2, 4, 13, 17 | English | The people in darkness, the child given, the government raised up with the cross | 2, 3 |
| Leo, *Sermones* 25.3, 29.3 | as named | Latin | The light risen on those in darkness is Christ's coming into the world; the Church of the nations received it | 1, 2 |
| Alphonsus Liguori, *Incarnation, Birth and Infancy*, discourses 2 and 6 | on 9:6; pp. 32–46, 85–97 | English | Born little to be loved and not feared; a prince of mercy; the shoulder is the cross, the principality our hearts | 3 |
| Honorius, *Speculum Ecclesiae*, on the Nativity | PL 172, cols. 815–822 | Latin | The people in darkness saw the light today, when Christ was born | 2 |
| Bede, *Hom. in Evang.* I.6 | on Luke 2:9 | Latin | Angels first appear with light when light arose in darkness | 2 |
| Lapide, *In Isaiam* | 9:1–7 and synopsis | English | Verse by verse; the two readings of v. 3; the names; the shoulder chiefly the cross, with Tertullian | 3 |
| Augustine, *In Ioh.* 24.7 | as named | English | Christ is the *Angel of great counsel* of the Greek Isaiah, and Lord of the angels, in passing | read |
| Hesychius, fragment 6 (the attribution of these pieces is disputed) | on chapter 9 | English | Running headings | read |
| Haimo of Auxerre, *In Genesim*, printed under the name of Remigius (PL 131) | 49:21 | Latin | Zabulon and Nephtali, the apostles' land | read |

### 3.3 Psalm 96 (95):1–3, 11–13 (responsorial psalm)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Augustine, *En. in Ps.* 95 | whole (1–15) | Latin | The house built after captivity is the Church (1–3). At v. 4, not sung tonight, the great Lord is the child who was born and nursed: *Parvus factus est, quia parvi eratis* (4). At v. 13, the first coming, in the preachers, and the second (14); he judges all because he paid for all (15) | 2, 3 |
| Augustine, *En. in Ps.* 105 | 36–37 | Latin | *Diem ex die*: the Son, light from light; two peoples made one house | 1 |
| Augustine, *Sermones* 189.1, 190.4 | preached at Christmas | Latin | On 95:1–2: *Quis est dies de die, nisi Filius de Patre, lumen de lumine?*, born today of the Virgin. *Annuntiemus diem ex die, qui in carne natus est isto die* | 1 |
| Homily printed among Bede's (PL 94, III.31) | col. 338, on 95:2 | Latin | The angel says *Hodie* and not *this night*, because the day born of the day has come | 1, 2 |
| Cassiodorus, *In Psalmos* | 95, whole; the title (2), the division (4), and vv. 2–3 and 10–13 (7–8, 15–18) | Latin | The psalm is the second of those that speak of both comings (2). Its first part bids the whole earth announce the coming in the flesh, and the second, from v. 7, recalls both comings (4). *Day to day* is the two Testaments, which show him both still to come and come already (7); the *mirabilia* of v. 3 are *incarnationis eius arcanum* (8). At v. 10 his reign was made known when he appeared to the world, and the judgment is to come (15). At v. 11 the joy of heaven and earth is already joy at the last coming: the earth can exult *in adventu Iudicis sui* (16). At vv. 12–13 the trees rejoice at the second coming, and only the last coming is meant (17–18). So of the verses sung tonight 1–3 belong to the coming in the flesh and 11–13 to the judgment | 2, support; at 95:13, limit |
| Bernard, Christmas sermon 1 (Dublin 1921) | p. 383, on 95:13 | English | Said of the birth: *He is coming to save the world, not to judge it*. The judgment is for afterwards (p. 385) | 2 |
| Bellarmine, *In Psalmos* | 95:1–13; 97:9 | English; Latin (95:11–13) | Both comings; mercy, then justice. On *quia venit, quoniam venit judicare terram*, which he prints in verse 12 and the Vulgate in verse 13, the Latin adds that to refer both halves to the judgment is *simplicior et fortasse magis litteralis expositio*, which the English leaves out | 2 |
| Bruno of Würzburg, *Expositio Psalmorum* | 95:1–3, 12–13 | Latin | The psalm praises the incarnation and the raising up of the Church; the *mirabilia* of v. 3 are the mystery of the incarnation. He follows Cassiodorus on the last coming, and ends with both; *day to day* is the two Testaments | 2 |
| Gregory of Nazianzus, *Or.* 38.1 | on 95:1, 11 | English | The Christmas sermon opens with the psalm | 2 |
| Honorius, *Speculum Ecclesiae*, on the Nativity | on 95:11, run on into Isaiah 49:13 | Latin | Heaven, earth and mountains rejoice today at the king born on earth | 2 |
| Theodoret, *In Psalmos* | 95 | English | The first and the second appearing; *has come* and *comes* | censured |
| Origen, *Selecta in Psalmos* | col. 1551 | English | The new song is the new man's | censured |
| *Expositiones* under Athanasius's name; Athanasius, *Ad Marcellinum* 23 | 95 | English | The calling of the Gentiles. The *Expositiones* have the heavenly powers sing *Glory to God in the highest* at v. 11 | read |
| Eusebius, *In Psalmos* | 95, and the bridge to 96 | English | The calling of the nations, proclaimed day after day; the second coming he finds in the next psalm | read |
| Gregory of Nyssa, *In inscr. Psalmorum* | 2.9 | English | The psalm's title | read |
| Hippolytus, fragment 3.10 (from a Greek catena; the edition holds genuine, doubtful and spurious pieces) | on 95:11 | English | The sea and its fullness: the gospel is carried over the seas to the islands | read |
| Augustine, *En. in Ps.* 97 | 97.1 | Latin | A new song for a new man; Psalm 95:1 quoted for the whole earth that sings | read |
| Ambrose, *De paradiso* 3 | on Genesis 2:9, quoting 95:12 | English | The trees that rejoice are fruitful souls | read |
| Challoner, note | 95:1 | English | The title and the new house, which is the Church | read |

### 3.4 Titus 2:11–14

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Chrysostom, *Hom. in Titum* | 5 | English | Two appearings; denying and not merely avoiding; *our great God* said of Christ | 1, 2 |
| Cyril of Jerusalem, *Catecheses* | 15.1–2 | English | Two comings: *wrapped in swaddling clothes in the manger*, then clothed in light. Titus 2:11–13 is Paul's witness to both, the first for thanks and the second for hope | 2 |
| Chrysostom, *Hom. in Matth.* | 57, on 17:10 | English | The same verses quoted for the two comings | 2 |
| Cassian, *De incarnatione* | 2.4 | English | *Appeared* is said of a sudden light, and here of the birth; the Saviour of Titus is the Saviour the angel announced | 2 |
| Aquinas, *Super Titum* | 2 lect. 3 | Latin | The grace appeared at Christ's birth in two ways; Isaiah's light quoted; sober, just, godly; still waiting; *peculiarem* | 1, 2, 3 |
| Jerome, *In Titum* | 2.12–14 | Latin | Against Arius, the great God is Jesus Christ; the devout await him without fear | 1, 2 |
| Ambrosiaster, *In Titum* | 2:11 ff. | Latin | Mankind lit up to flee the darkness of error | 2 |
| Lapide, *In Titum* | 2:11–14 and synopsis | English | Christ was born to teach; the greatness of the title | 1, 3 |
| Bernard, Christmas sermon 4 | on Luke 2:12, quoting 2:11–13; pp. 406–410 | English | Grace has appeared in the Little One, who will be great; those he teaches will be glorified at his coming | 2 |
| Commentary printed among Jerome's works (PL 30) | 2:11–14 | Latin | No condition of person is excepted; *great God* referred to the Spirit. Not by Jerome, and its author not established by the volume's page | read |
| Theodoret, *In Titum* | the argument of the letter; otherwise held for 3:8–15 only | English | Paul recalls the divine dispensation and shows its cause. No comment on these verses is held | censured |
| Bellarmine, *In Psalmos* | 104:3–4 | English | Titus 2:12 as the way to seek God's face | read |

### 3.5 Luke 2:1–14, with the response and the Alleluia verse

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Ambrose, *In Lucam* | 2.36, 40–44, 50, 55 | Latin (2.41–43); English | The census of souls; small that you might be perfect; his poverty my inheritance; the shepherds | 3 |
| Gregory the Great, *Hom. in Evang.* | 8.1–2; 5.1–4 | Latin; Spanish (5) | Three Masses said; the enrolment of the elect; house of bread; the angels at peace with us; good will as a gift | 3 |
| Bede, *In Lucam* | on 2:7, 13–15, 20 | Latin | Small that we might be perfect; an army sings peace; good will is receiving Christ; *videamus verbum* of the Word himself | 1, 3 |
| Cyril, *Hom. in Lucam* 1–2 | on 2:1–14 | English | Firstborn and Only-begotten; the manger as table; look above the child to God; peace and good will are Christ | 1, 3 |
| Cyril, scholia on Luke | 2:1–5, 7–8, 10–24 | English | No king of David's line was left; the same points in the catena's form | 3 |
| Leo, *Sermones* | 21.1–3 (Latin too); 22.2 (Latin too), 22.6; 24.3; 26.1–3 (26.2 Latin too), 26.5 (Latin too); 27.2; 54.4; *Ep.* 28.4 | English | Joy for all; the Head's birthday and the body's; peace; ransomed and judged by one | 1, 2, 3 |
| Leo, *Sermones* 31.2–3; 33.4 | for the Epiphany, on Matthew 2 | English | The Magi adore the Lord of majesty in the reality of man; the Innocents; the Magi's new way home | read |
| Aquinas, *Summa* III | q. 35 a. 2 and a. 8 (English); q. 36 a. 5, 7, 8 (Latin) | as shown | Two births; the census and our liberty; to whom his birth was shown | 1, 3 |
| Augustine, *Sermones* 185, 191, 293.3–6; *De civ. Dei* 14.8 | as named | Latin; the last English | Christmas in time; the maker made man; the good will of the angels' song | 1, 3 |
| Augustine, *De consensu* | 2.14–17 | English | The order of the infancy accounts | read |
| Augustine, *En. in Ps.* 109 | 16 | Latin | *Before the day star*: also the birth by night, as the shepherds show | 1 |
| Augustine, *Sermones* 184, 186–190, 192–196 (PL 38, cols. 995–1021) | on Christmas | Latin | Two births, one day made by the other (184.3); he took what he was not and lost nothing (186–187); no room at the inn, and a temple in the hearts of believers (190.3); on 2:14, the good will is ours, but he who calls makes us will and he who helps makes us able (193.2; also 185.3); we cannot yet see the birth before the day star, so we keep the birth by night (194.4); he will come from heaven for the judgment (196.3) | 1, 2, 3 |
| Homily *In Galli cantu natalis Domini* printed among Bede's (PL 94, III.31, cols. 335–339) | 2:1–14 | Latin | On this Mass's own Gospel. He paid Caesar tribute to give us freedom; he had no room, to give us many mansions; the manger and the altar; good will is to love God and neighbour, and those who have it await the judge with joy. The volume prints it in its third book, *Homiliae subdititiae*, that is, homilies put under Bede's name and not his. The leaves with the opening (cols. 331–334) are missing from the copy held | 1, 2, 3 |
| Ephrem, *Hymns on the Nativity* | 1; 3; 5; 13.2; 14.3–4; 18.13 | English | The king enrolled men in the book of the dead, and the Redeemer in the book of life; a night of vigil and of pardon; he who is before time made himself subject to time | 1, 3 |
| Irenaeus, *Adversus haereses* | 3.10.3, as this edition numbers it | English | The Saviour himself was born then; the angels glorify the maker of heaven, who sent his peace to earth | read |
| Cyril of Jerusalem, *Catecheses* | 12.32 | English | The manger, the shepherds and the angels as witnesses to the birth | read |
| Leo, *Sermones* 22.4; 23.1; 26.1, 26.4; 29.1; 30.5 | on 2:10–14, the bands and the two natures | Latin | The devil was deceived by a child in bands (22.4); one person, born eternally and in time (23.1); the feast returns not to memory only but to sight (26.1); sons should resemble the Father (26.4); the angel's words are heard as if said today, and the peace makes men of good will (29.1); he will judge in the flesh in which he ascended (30.5) | 1, 2, 3 |
| Bernard, *Super Missus est* 3.1 | on Luke 1:28 | Latin | The angel greets Mary at prayer | read |
| Leo, *Sermo* 36.1 | on Matthew 2:11, for the Epiphany | English | The gifts of the Magi are offered in the heart | read |
| Ephrem, *Hymns for the Epiphany* | VII.8–9 | English | Gideon's lamps are given to the newly baptized | read |
| Bernard, *In vigilia* 1 (four passages) and Christmas sermons 1–5 (Dublin 1921, pp. 381–389, 390–397, 398–405, 406–410 and 411–416) | on the day and 2:7–14 | English | The Word shortened; mercy sent ahead of judgment (1); three unions (2); born by night, in winter and in a stable, against the world's glory (3); the sign (4); the Mediator in seeming impotence, who will come again for our bodies, and the angel who says *this day* and not *this night*, because the true Day has come (5) | 1, 2, 3 |
| Peter Chrysologus, *Sermones* 146–148 (PL 52) | 146 on Matthew 1:18; 147 and 148 on the day | Latin | God won back by love a world failing through fear (147); the birth honours the creature (148) | 3 |
| Severian of Gabala, sermon printed as no. 149 among Peter Chrysologus's (PL 52, cols. 598–599) | on 2:10–14 | Latin | A sermon on the peace of the Church, given back that day, with the angels' song. *Pax nomen est ipsius Christi*, for Paul says that Christ is our peace (Ephesians 2:14). The volume's editor gives it to Severian, *dubio procul*, and says that he preached it on the day after Chrysostom's own sermon on the peace. The title that denied it to Severian belongs to some earlier editions (section 1) | 3 |
| Maximus of Turin, *Homiliae* 6–13 (PL 57), Nativity I–VIII | on the day and 2:7, 14 | Latin | Two births, one Son, and we reborn (10); fear of the judge, joy in the redeemer; no room, because he found no faith (11); against those who deny the virgin birth (7, 12); light risen in darkness (13) | 1, 2 |
| Bede, *Hom. in Evang.* I.5–7 (PL 94) | on Matthew 1, Luke 2:15–20 and John 1:1–14 | Latin | I.6 retells vv. 8–14: light with the angels, peace of one faith, the night watch | 1, 2 |
| Honorius, *Speculum Ecclesiae*, on the Nativity | on 2:1–14 | Latin | The census is the yoke of the Gospel; born by night because he comes hidden, and later openly; the manger is his body given as food | 2 |
| Origen, *Hom. in Lucam* 11–13 | 2:1–14 | English | The shepherds are bishops, or angels of the nations; the angels could not heal and praise the physician who can; peace given to those of good will | censured |
| *Catechism of the Catholic Church* | 525–526 | English | The poor stable and heaven's glory; becoming little; the exchange | 1, 3 |
| Sermon printed among Jerome's works (PL 30, ep. 25) | on the day | Latin | *Hodie verus sol ortus est mundo*. Erasmus and the editor deny it to Jerome; author unknown | read |
| Berno of Reichenau, on the Mass, 2 (PL 142) | on 2:14 | Latin | When priests may sing the angels' hymn | read |
| Gaudentius, *Tract.* 13 | on the day | English | He began to be what he was not without ceasing to be what he was | 1 |
| Gregory of Nazianzus, *Or.* 38 | 17 | English | Revere the enrolment that wrote you in heaven | 3 |
| Aquinas, *Catena aurea* | units on 2:1–14 | English | The same Fathers, abridged; checked against their own works where used | read |
| Codex Zacynthius, catena on Luke | scholia 74–82, and 5.1b on John 1:14 | English | Pieces that the editors give to Cyril, Origen, Titus of Bostra, Isidore and Severus. Origen: his enrolment changes the census into the book of life. Severus: a shepherd's joy at the sheep that was found | read |
| Eusebius, *Ad Stephanum* 16 | in part | English | When the Magi came | read |
| Lapide, *In Lucam* | 2:1–14 and synopsis | English | Three explanations of good will: men's own, for which he names Ambrose and Bede; made in men by the peace; God's kindness, for which he names Ambrose again, with Haymo, and which he prefers. So he is no witness to what Ambrose held. First coming humble, second majestic; not Herod's palace | 2, 3 |
| Haimo of Auxerre, *In Genesim*, as above | 35:21 | Latin | The tower of the flock beyond Bethlehem | read |
| Challoner, note | 2:7 | English | *Firstborn* does not mean others followed | read |
| Newman, *Parochial and Plain Sermons* VIII.17 | on 2:10–11 | English | Joy and lowliness | 3 |

### 3.6 John 1:14 (Communion antiphon)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Chrysostom, *Hom. in Ioannem* | 11–12 | English | Son of Man to make us children of God; the glory could be seen only through a body; the poor Master known by his creatures | 1, 2, 3 |
| Aquinas, *Super Ioannem* | 1 lect. 8 | Latin | The flesh as a cloud that lets the light be seen, and a salve that heals the eye; Only-begotten and Firstborn; the king's glory | 1, 2 |
| Bonaventure, *Collationes in Ioannem* 2; *Comm. in Ioannem* 1, n. 35 | Quaracchi vol. 6, pp. 537–538; 254 | Latin | Majesty made humble, immensity made small, eternity made temporal; the shepherds saw this Word in the manger. The glory seen is that of the Godhead | 1, 3 |
| Augustine, *Sermones* 186.1–2, 187.3–4, 194.2, 195.3 | on Christmas | Latin | The Word did not perish into flesh, but the flesh came to the Word; the manger is filled because the Word was made flesh | 1 |
| Augustine, *In Ioh.* | 2.13, 2.15–16; 3 in part | English | The Word's flesh a medicine; not ashamed to be born of God | 1 |
| Augustine, *In Ioh.* | 34, in part | English | On John 8:12; quotes the verse in passing, at the healing of the man born blind | read |
| Augustine, *In Ep. Ioh.* | 1, in part | English | The Word of life touched and seen, with John 1:14 quoted | read |
| Cyril, *In Ioannem* | on 1:14–15 | English | He dwelt in all through one; rich through his poverty | 1 |
| Bede, on Luke 2:15; *Hom. in Evang.* I.7 | as in 3.5; on 1:1–14 | Latin | What could not be seen while it was only Word; the only Son would not stay alone | 1 |
| Leo, *Sermo* 29.1; Maximus, *Hom.* 10 | as in 3.5 | Latin | The Word made flesh, seen as if present; two births, one Son | 1 |
| Bernard, Christmas sermon 3 | pp. 398–405 | English | The Word is now flesh, and chose what the world despises | 3 |
| *Catechism of the Catholic Church* | 460 | English | The Son of God became man so that man might become son of God | 1 |
| Lapide, *In Ioannem* | 1:14 | English | The verse phrase by phrase | read |
| Origen, fragments on John | 9, on 1:14 | English | *Only-begotten from the Father*: from the Father's essence. Full of grace, because he forgives; full of truth, because he ends the shadows of the law | censured |
| Augustine, *En. in Ps.* 90 | 5–6 | English | The Wisdom of God made herself weak, as a hen does for her chicks, when the Word was made flesh | read |
| Augustine, *De consensu* | 4.11.12 | English | John alone chiefly gives the divinity | read |
| Haimo of Auxerre, *In Genesim*, as above | 28:11; 46:26 | Latin | The angels coming down are preachers of the incarnation; *flesh* for the whole man | read |
| Newman, *Parochial and Plain Sermons* II.3 | on 1:14 | English | Our brother will judge us | 2 |

### 3.7 The day and this formulary as a whole

| Witness | Locus read | What it says | Use |
| --- | --- | --- | --- |
| *Homiletic Directory* | nos. 110–119 | The four Masses; light; the conquering hero and the powerless infant (113); the Easter Vigil (116); *today* and the exchange (117); Titus and the end (118) | 1, 2, 3 |
| Benedict XVI, 24 December 2005 | whole (¶¶1–7) | Psalm 2:7, once said at the crowning of Judah's kings, is said to the child, who is truly God's Son; God's eternal *today* has come down into ours (1–2). *Has appeared* in Titus and Isaiah's light, with Luke 2:9 (3). The Prince of Peace and the angels' peace; whom God loves; the shepherds' watch as a waiting for God (6). The Eucharist, house of bread (7) | 1, 2, 3 |
| Benedict XVI, 24 December 2006 | whole (¶¶2–6) | The sign is littleness; God made his Word short; the manger as altar | 3 |
| Benedict XVI, 24 December 2007 | whole (¶¶2–8) | No room, with John 1:11 (2–4). Those who receive him, John 1:12 (5). David's throne stands empty; his kingship begins again in the stable; the new throne is the cross, and self-giving goodness is the true kingship; at the end of the same paragraph the angels' song is for *those who place their will in his* (6). The stable is the ill-treated world that Christ came to restore, after Gregory of Nyssa on John 1:14 (7). Isaiah's shoulder is not mentioned | 3 |
| Benedict XVI, 24 December 2008 | whole (¶¶2–9) | God stoops down, from Psalm 113 (112) (2). The shepherds' watch and the Lord's bidding to keep watch (3). The people of God's good will are the poor, the watchful, the expectant (4). Psalm 96, verse 12 and what follows, of God's silent coming to Bethlehem and in every age, with nothing on the judgment (9) | 2, 3 |
| Benedict XVI, 24 December 2009 | whole (¶¶2–7) | Isaiah 9:5/6 with Luke 2:11 (2). The shepherds awake, and their haste (3–4). Luke 2:15 with John 1:14; the sign is God's humility, by which we are to be shaped (6) | 1, 3 |
| Benedict XVI, 24 December 2010 | whole (¶¶2–6) | Psalm 2:7 and Isaiah 9:5/6 as one enthronement, true now of a real child, on whose shoulders government is laid (2). The rod is not yet broken: a prayer for the promise (3). *First-born* as a title of honour (4). On Luke 2:14 both translations are kept, grace and freedom (5) | 1, 3 |
| Benedict XVI, 24 December 2011 | whole (¶¶2–8) | *Apparuit*; the mighty God is a child, and so is against violence; the low door at Bethlehem | 2, 3 |
| Benedict XVI, 24 December 2012 | whole (¶¶2–10) | No room; God's glory and peace on earth. He does not discuss whose the good will is, and prays that we may become people with whom God is pleased | 3 |
| Benedict XVI, General Audience, 23 December 2009 | §§4–5, Spanish | How the feast came to its date; Francis's love for it | read |

### 3.8 The liturgical commentators on the older Mass of the night

Those read are in the table. They expound the Mass from which this one descends. Each
row gives the commentator's own heading, the elements he names for the night Mass that
this Mass still has, and those that differ from it. Nothing is supplied that he does not
name.

| Commentator, heading and locus | Elements he names that this Mass has | Elements that differ, or that he does not name | Conclusion |
| --- | --- | --- | --- |
| Rupert, *De divinis officiis* III.20, *De officio primae missae* (PL 170) | Introit *Dominus dixit*; the collects, for their *claritas veri luminis*; Gospel, on *primogenitum* | Gradual, Alleluia and Communion, which repeat *genui te*; *Laetentur caeli* at the Offertory, which he joins to the angels' *Gloria in excelsis*. He speaks of lessons without saying which | The Office recalls the divine birth *pene per omnes partes suas*. It agrees with the Gospel because the one born in time is the firstborn of every creature |
| Honorius, *Gemma animae* III.104, *In Natali Domini in nocte, prior missa* (PL 172) | *Populus qui ambulabat in tenebris* (Isaiah 9); Introit; *Gloria*; Collect; Gospel; Creed | Gradual with *ante luciferum*, and Alleluia *Dominus dixit*. Two lessons, of the old law and the new; the Epistle is not named. No Offertory or Communion: those he explains (III.105) belong to the Mass at Dawn | The Mass stands for the time before the law. In the Introit the Son speaks as he is born into the world, and the rising of the true light is expressed; the Collect is the shepherds' prayer; *before the day star* is said of both births |
| Honorius, *Gemma* III.7, *De Nativitate Domini*; *Sacramentarium* 92 (PL 172) | *Gloria* (92) | No other element of this Mass is explained | By night, because he came hidden. The second responsory of Matins, with *pax vera descendit*, stands for the restoring of things on earth; that is said of the responsory and not of an antiphon. The three Masses are three times, or three parts of the world |
| Homily *De Nativitate Domini* printed among Bede's (PL 94, III.95) | None. It is on Titus 3:4, read at Dawn | — | The first Mass, at night, stands for those before the Law, who had no knowledge of God; or the three are hope, faith and charity. The volume prints it in its third book, *Homiliae subdititiae*, that is, homilies put under Bede's name and not his |
| Beleth, *Summa* 69, *De Nativitate Domini* (PL 202) | None by name | — | The first Mass treats of the eternal birth, hidden and unknown to us, and so is sung at night |
| Sicard, *Mitrale* V.6, *In Natali Domini* (PL 213, cols. 222–224) | *Populus gentium qui ambulabat* (Isaiah 9); *Gloria*; Introit; the collects; Gospel, on *primogenitum* | Gradual, Alleluia and Communion, which repeat the Introit; an Offertory he does not name. Lessons from Isaiah and the Apostle; the Epistle is not named | *Hodie* is *aeternaliter*; but the collects, lessons, Gospel and Offertory speak plainly of the birth from the Virgin, and some refer the whole Office to it |
| Durandus, *Rationale* VI.13, *De officio natalis Domini* | Introit; Collect; *Gloria*; the prophecy *Populus gentium*, which some churches lack; Gospel *Exiit edictum* | His Epistle is *Paulus servus* (Romans 1:1), of David's seed according to the flesh; he notes that other churches read *Apparuit gratia Dei* (Titus 2). Responsory *Tecum principium*. An Offertory only in reporting others; no Alleluia or Communion | The Introit's verse is said *de utraque*, though he expounds *hodie* as *aeternaliter*; the whole Office points to both births, *nativitatem aeternam et temporalem*; two lessons for two peoples; at the Mass of the eternal birth the Gospel is of the manhood; the bread of the altar was born at midnight in Bethlehem |
| Guéranger, *The Liturgical Year: Christmas*, vol. 1, *Midnight Mass*, English of 1868, pp. 184–193 | Introit, *Gloria*, Collect, Titus 2:11–15, Luke 2:1–14, Creed, Secret, Preface, Postcommunion | No lesson from Isaiah, though he quotes 9:2 himself (p. 185). Gradual *Tecum principium*, Alleluia *Dominus dixit*, Offertory *Laetentur caeli*, Communion *In splendoribus* | *The first Mass honours the Birth according to the Flesh* (p. 185); in the Introit the nations may rage at the child, and he will subdue them, *for he is the Son of God* (p. 186). At Titus, the child in the crib is the Son *born from all eternity* (p. 188); a good will is for the Lord to form and increase in us (p. 191); the Communion *once more celebrates the Eternal Generation* (p. 192) |
| Schuster, *The Sacramentary* I, first Mass, during the night, English of 1924, pp. 362–368 | Introit, *Gloria*, Collect, Titus 2:11–15, Luke 2:1–14, Secret, Preface, *Communicantes*, Postcommunion | No lesson from Isaiah. Gradual from Psalm 109, Alleluia, Offertory from Psalm 95, Communion from Psalm 109 | This Mass keeps the eternal birth, the dawn his appearing in time, the third his last coming (p. 364). Three generations in Psalm 2:7; faith here and light above; *apparuit* and the Epiphany; the Roman station; a throne in a manger |

What of theirs still applies, element by element. The **Introit**, now one of two
Entrance antiphons: Rupert, Honorius, Sicard, Durandus, Guéranger and Schuster. The
**Collect**: Honorius, Durandus, Guéranger and Schuster by its words; Rupert and Sicard
speak of the collects in general, Rupert with the words *veri luminis*. **Isaiah 9**:
Honorius, Sicard and Durandus; the books of Guéranger and Schuster have no such lesson.
**Titus 2**: Guéranger and Schuster, and Durandus only as the use of other churches.
None of the medieval ones in the table expounds it. **Luke 2**: Rupert, Honorius,
Sicard, Durandus, Guéranger and Schuster. *Laetentur caeli*, whose words the
Lectionary's psalm now has, is an Offertory in Rupert, Guéranger and Schuster. Beleth
and the homily III.95 speak of the three Masses and of no element, so neither may be
cited for a text of this one.

What does not apply: *Tecum principium* or *ante luciferum* at the Gradual, the Alleluia
*Dominus dixit*, and the Communion *In splendoribus*. So three chants that repeated or
continued Psalm 2 and Psalm 109 have gone from the Missal's text, and the argument of
Rupert and Sicard that nearly the whole Office speaks of the eternal birth is weaker for
the present Mass. That judgment is the editor's.

### 3.9 The Missal's texts: earlier forms

| Element | Earlier witness | What it shows |
| --- | --- | --- |
| `entrance-antiphon-dominus-dixit` | Margin of the Hadrianum (Wilson, 25 December); Rupert, Honorius, Sicard, Durandus, Guéranger and Schuster (3.8); *Graduale Romanum* 1979, pp. 41–42; *Graduale Simplex*, p. 64 | The Introit of the night Mass. The *Graduale Romanum* sets Psalm 2:1, 2 and 8 to it. The *Graduale Simplex*, in one Mass for the whole day, sets 2:1, 6 and 8–11, with the close of the psalm |
| `entrance-antiphon-gaudeamus` | *Missale Romanum* 1970, p. 155 (page image) | Already there as an alternative, without a locator. Its last sentence, *Hodie nobis de caelo pax vera descendit*, opens a responsory of Christmas Matins (Roman Breviary, Ratisbon 1888, winter part, p. 181; Bute's English, winter volume; Cantus Index 006859, where it is classed as a responsory). Its first sentence was not found as it stands. Cantus Index 002926 has an antiphon *Gaudeamus omnes fideles, Salvator noster natus est in mundo*, and Leo's *Sermo* 21.1 opens *Salvator noster, dilectissimi, hodie natus est, gaudeamus*. The words are close and the order is reversed: Leo gives the birth first and the joy after it, and his *hodie* is said of the birth; the antiphon calls to joy first, and its *hodie* is said of the peace. These are likenesses, not a proved source. The ICEL *Antiphonary* (2010, p. 12) sets Psalm 2:1, 6–7 and 9–11 under this antiphon as under the first |
| `collect` | Hadrianum (Wilson 1915, printed pp. 9–10); Gelasianum Vetus, *In Nocte* (Wilson 1894) | *Cuius lucis mysteria* and *cuius lucis mysterium*. In 1970 and 2002 it is *cuius … mysteria lucis*. In the older order *cuius lucis* is *of which light*. In the present order *cuius* may be read *whose*, of God, or still of the light, and *eius* follows it. Both are possible; nothing in the guide may rest on one. The conclusion is *Qui tecum* in the Hadrianum (one copy, C, has *per dominum*) and in the older Missal's text that Guéranger prints (p. 188); it is *Per* in the Old Gelasian and *Per Dominum* in 1970. So the *Qui tecum* of 2002 goes back to an older form |
| `prayer-over-offerings` | Hadrianum; Verona, set IIII (*Grata tibi sit*) | The body is old. The older books already have *in illius inveniamur forma in quo tecum est nostra substantia* |
| `preface-nativity-i` | Hadrianum, at the night Mass | An old Preface of this Mass |
| `preface-nativity-ii` | Leo, *Sermo* 22.2: *invisibilis in suis, visibilis factus est in nostris … ante tempora manens, esse cepit ex tempore* | The two phrases stand in the same order, with *incomprehensibilis voluit comprehendi* between them. The Preface has *apparuit*, *genitus* and *in tempore* where Leo has *factus est*, *manens* and *ex tempore*. They come from Leo or from a common source close to him |
| `preface-nativity-iii` | Verona, set VI (*commercium reparationis*) | As the owner's finding 5 says |
| `communicantes` | Hadrianum, night form | Old |
| `communion-antiphon` | *Missale Romanum* 1970, p. 155; *Graduale Romanum* (Solesmes 1979), p. 44 (page image) | John 1:14 stands here in 1970. The *Graduale* still gives *In splendoribus sanctorum* (Psalm 109:3) as this Mass's Communion, and *Laetentur caeli* (Psalm 95:11, 13) as its Offertory. So the change belongs to the Missal and not to the sung book. The ICEL *Antiphonary* sets Psalm 97 (98) or Psalm 147:12–20 to the Missal's antiphon |
| `prayer-after-communion` | Verona, set I; Hadrianum, *Ad complendum* | Old, with *pertinere* where the present has *pervenire* |
| `solemn-blessing` | Owner | — |
| `first-reading`, `second-reading`, `gospel` | The reading lists of Würzburg (Morin, *Revue bénédictine* 27, 1910, p. 46, and 28, 1911, p. 297) and of Murbach (Wilmart, 30, 1913, p. 35) | Isaiah 9 from *Populus gentium* to *usque in sempiternum*, Titus 2 from *Apparuit gratia Dei*, and Luke 2 from *Exiit edictum* to *bonae voluntatis* already stand together for the night Mass at Saint Mary Major. Morin sets the Würzburg lists about the middle of the seventh century. Read in optical text |

On *forma* and *substantia*: Philippians 2:6–7 has *forma Dei* and *formam servi*, with
*inventus ut homo* after them. Leo's *Sermo* 21.2 joins the two forms in one sentence
and speaks in the next of both *substantiae* kept whole. Augustine at Christmas has
*assumpta humana substantia* (*Sermo* 187.3) and then quotes the verses (187.4), adding
that Christ was found as man *nec propria substantia*, not by a substance of his own.
The prayer has *forma*, *inveniamur* and *substantia*, but it asks that *we* be found in
*his* form, and the *substantia* is ours. The words are shared, the movement is not, and
no author read explains the prayer by the passage.

### 3.10 What the appointments themselves say

The *Praenotanda* no. 95 draws the readings of the four Masses from the Roman
tradition. The *Ordo*'s rubric on Isaiah's *versus 3* is read in `context.md`. No
official explanation of its numbering was found. That it counts by the Vulgate
remains an inference.

### 3.11 Held works that touch these verses and are not in the tables above

These were opened only to see what they contain, or are named in the lists of section 1.
Nothing rests on them. Chrysostom's third homily on Matthew, Severian, Augustine on John
and on John's letter, and Turner's page are bound; the others are not.

| Work | True reason |
| --- | --- |
| Chrysostom, *Hom. in Matth.* 3 | On the genealogy. Searched for Bethlehem, Luke 2 and the inn; it touches the birth only in passing |
| Severian of Gabala, *In cosmogoniam* 4 | On creation. Searched for the child and for Isaiah 9. He quotes 9:6 to prove that the counselor of *Let us make man* is the Son, and adds that the child, who did not exist, *was born*, while the Son, who exists, *was given*. Ambrose has the same distinction in *De fide* 3.8. Another sermon of his, printed among Peter Chrysologus's, is in 3.5 |
| Augustine, *In Ioh.* 34; *In Ep. Ioh.* 1 | On other verses; read at the places that cite John 1:14 |
| Origen, *Fragmenta in Lucam* and *Homiliae in Isaiam* | The fragments and homilies held are not on Luke 2:1–14 or Isaiah 9:1–6 |
| Chrysostom, *In Isaiam* and *Expositio in Psalmos*; Ambrose, *In XII Psalmos*; Basil, *In Psalmos* | The commentary on Isaiah ends in chapter 8, and none of the three on the Psalms has Psalms 2 or 95 |
| Peter Chrysologus, *Sermones* 140 and 142–145 | On the annunciation and on Matthew 1 |
| Ephrem, *Hymns on the Nativity* 2, 4, 6–12, 15–17 and 19 | Searched, not read through, for Isaiah, the shoulder, the throne, the judge, peace, the enrolment and the night; what they have on these is said more fully in the hymns used |
| Eusebius, on Luke and *Demonstratio evangelica* | Registered by title with no text held, and not in the English Fathers' volumes on Eusebius |
| Peter Lombard, *Magna glossatura*; Hugh of Saint-Cher, *Postilla* | The registered files do not contain Psalms 2 or 95, Isaiah 9 or Luke 2 |
| Cramer's catena on Titus | Only the catena on Hebrews is held |
| Anthony of Padua, *Sermones* | The sermons held are for Advent and the time after Pentecost |
| Amalarius (censured), *Liber officialis* and *De ordine antiphonarii* | The parts held as checked text are on Advent; he could support no reading |
| Paul Turner, *Preaching Christmas and Easter* | A web answer that the four sets of readings may be exchanged, but not single readings. The page as served on 24 December 2026 was read, and is registered and bound in that state. The state of 16 December, registered before, was not read, since its bytes are not kept; it differs in length and hash |
| Introductions on the lists: Athanasius, *Ad Marcellinum*, the chapters on the whole Psalter; Gregory of Nyssa, *In inscriptiones Psalmorum*, the general chapters; Hilary's *Instructio*; Theodoret's preface to the Psalms; Origen, *Selecta in Psalmos*, cols. 1055–1057; Aquinas's prologue to Titus; Chrysostom, *Hom. in Ioannem* 1; Lapide's arguments, canons and synopses | They introduce a whole book and do not comment on the appointed verses. Origen reports a Hebrew opinion that Psalm 95 is by Moses |
| Lapide on other books; Sarum, Ambrosian, Mozarabic and Gilbertine books; papal acts in the *Bullarium* and the *Acta* | Passing citations, or the usage of other rites |
| Bernard, Leo, Bede and others in further editions or languages | The same texts as were read. Where only a translation was read, no argument turns on a word of the original; for the comparisons made in iteration 5 see *Language* in section 1 |
| Guéranger, the volumes for Advent and for the days after Christmas | On other days |

## 4. Text differences, verse by verse

Compared at every appointed verse: the text appointed in the United States (readings
page, compared and not reproduced); the Clementine Vulgate; the *Nova Vulgata*; the
Hebrew (Westminster Leningrad text) or the Greek (SBL and Robinson–Pierpont editions for
Luke, Robinson–Pierpont and Nestle 1904 for John, Nestle 1904 for Titus; Swete for the
Greek Psalms; Brenton's English for the Greek Isaiah); and the Douay–Rheims. Nestle 1904
was also read at Luke 2:5, 9, 12 and 14, and the King James Version at Isaiah, Titus and
Luke, as a check on the numbers and on the negative at Isaiah 9:3; neither adds a
difference to those listed. On 24 December every row was compared again, word by word.
*None* means none in sense or number. Spelling, word order and punctuation are passed
over.

### Isaiah 9:1–6

**Numbers.** 9:1–6 in the Lectionary, the *Nova Vulgata*, the Hebrew and the Greek;
9:2–7 in the Clementine and the Douay–Rheims. The Lectionary's number comes first.

| Verse | Difference in sense |
| --- | --- |
| 1/2 | The Hebrew noun may be read *shadow of death* or *deep darkness*. Both Latin texts, the Greek and the Douay–Rheims have the shadow of death; the United States text has gloom. The Greek makes the light a promise and calls the people to look |
| 2/3 | The written Hebrew says *not* (*lo'*); the margin has the reader say *to it* (*lo*), so that the joy is increased. The Clementine and the Douay–Rheims deny the increase. The *Nova Vulgata* and the United States text affirm it and speak of joy twice, where the Hebrew first says *nation*. The Clementine and the Douay–Rheims make the second likeness *conquerors* with their prey; the others speak only of dividing spoil. The Greek has neither the *not* nor an increase of joy: a multitude is brought down in God's joy, and rejoices like those who divide spoil. So the *Ordo*'s *hebraicam veritatem* must mean the Hebrew as read aloud, since the written letters agree with the Vulgate's *not*. That is an inference |
| 3/4 | *Superasti*, overcome, in the Clementine and the Douay–Rheims; broken in the Hebrew, the Greek, the *Nova Vulgata* and the United States text |
| 4/5 | A plundering in the Clementine and the Douay–Rheims; a soldier's boot in the Hebrew, the *Nova Vulgata* and the United States text. The Greek speaks of garments restored |
| 5/6 | **The names are not counted alike.** Six in the Clementine, as Jerome counts them (*Admirabilis, Consiliarius, Deus, Fortis, Pater futuri saeculi, Princeps pacis*). Five in the Douay–Rheims, which joins the third and fourth as *God the Mighty*; the King James Version has five too. Four in the Hebrew, the *Nova Vulgata* and the United States text. The Greek has one, *Messenger of great counsel*. The father is *of the world to come* in the Clementine and the Douay–Rheims, and for ever in the Hebrew, the *Nova Vulgata* and the United States text. *Shall be called* in both Latin texts and the Douay–Rheims; the Hebrew, the Greek and the United States text do not put it in the future. Cyril and Eusebius comment on the Greek |
| 6/7 | His empire *shall be multiplied* in the Clementine (*Multiplicabitur ejus imperium*) and the Douay–Rheims, and the King James Version speaks of its *increase*, as the Hebrew noun allows. The *Nova Vulgata* (*Magnum erit*) and the Greek in Brenton's English say that it will be great, and the United States text too speaks of its size and not of its growth. The Clementine and the Douay–Rheims add that he *shall sit* on David's throne; the Hebrew, the *Nova Vulgata* and the United States text have no such verb, nor has the Greek. The United States text has his rule go out *from* the throne, where the others have *upon* |

### Psalm 96 (95):1–3, 11–13

**Numbers.** The verse numbers agree; the psalm is 96 in the Hebrew and 95 in the
Greek, the Clementine and the Douay–Rheims. The title stands in v. 1 of the Greek,
the Clementine and the Douay–Rheims. The Hebrew and the *Nova Vulgata* have no
title.

| Verse | Difference in sense |
| --- | --- |
| 1 | The title, as above. Otherwise none |
| 2 | None in the Latin, the Hebrew, the Douay–Rheims and the United States text. The Greek has *day out of day*, on which Augustine builds *dies ex die*; Reading 1's use of the verse rests on that wording |
| 3 | None |
| 11 | The sea is moved in the Greek, the Clementine and the Douay–Rheims; it roars or sounds in the Hebrew, the *Nova Vulgata* and the United States text |
| 12 | None in sense. The words *before the Lord* finish the trees' joy but stand at the head of v. 13; Brenton's English puts them in v. 12 |
| 13 | **He comes to judge** in the Greek, both Latin texts and the Douay–Rheims; **to rule** in the United States text. The Hebrew verb covers both. The United States psalm also ends on constancy where the others have *truth*. The Clementine has *in aequitate* and the others justice |

The response is Luke 2:11, adapted: *hodie* first, *nobis* for *vobis*, David's city
left out.

### Titus 2:11–14

**Numbers.** They agree in every text.

| Verse | Difference in sense |
| --- | --- |
| 11 | *Of God our Saviour* in the Clementine and the Douay–Rheims; in the Greek, the *Nova Vulgata* and the United States text the grace itself brings salvation to all |
| 12 | None |
| 13 | The Greek noun is *appearing*, from the verb of v. 11. The United States text keeps it. Both Latin texts and the Douay–Rheims have *coming*, and lose the echo. The Greek has one article for *God and Saviour*; the Douay–Rheims can sound like two persons, and the United States text names one |
| 14 | *Acceptable* in the Clementine and the Douay–Rheims; a people of his own in the Greek, the *Nova Vulgata* and the United States text. *Iniquity* is lawlessness in the Greek and the United States text. *A pursuer* of good works in both Latin texts and the Douay–Rheims; *zealous* for them in the Greek and the United States text |

### Luke 2:1–14

**Numbers.** They agree in every text.

| Verse | Difference in sense |
| --- | --- |
| 1 | None |
| 2 | The enrolment was made *by* Cyrinus in the Clementine (*a praeside Syriae Cyrino*) and the Douay–Rheims; the Greek, the *Nova Vulgata* and the United States text say only that it was made while he governed Syria |
| 3 | None |
| 4 | None |
| 5 | *Espoused wife* in both Latin texts, the Byzantine Greek and the Douay–Rheims; betrothed only in the critical Greek and the United States text |
| 6 | None |
| 7 | None. *Firstborn* stands in all. The Greek for *inn* can mean a guest room |
| 8 | The shepherds live in the open in the Greek and the United States text; they are *watching* in the Latin and the Douay–Rheims |
| 9 | *Brightness of God* in the Clementine and the Douay–Rheims; *of the Lord* in the Greek, the *Nova Vulgata* and the United States text. *Behold* is in the Clementine, the Byzantine Greek and the Douay–Rheims only. The angel *stands by* the shepherds in the Latin and the Douay–Rheims; in the United States text he appears to them, and the Greek verb can carry either |
| 10 | None |
| 11 | *Christ the Lord* in all but the United States Gospel, which has *Christ and Lord*; its response and Alleluia verse have the common form |
| 12 | None |
| 13 | None. The heavenly *host* is an army in the Greek, the Latin and the Douay–Rheims |
| 14 | Four forms. *To men of good will*: the Clementine and the Douay–Rheims. *In hominibus bonae voluntatis*: the *Nova Vulgata*, with the critical Greek. *Good will among men*, a third member: the Byzantine Greek, which Cyril reads. Those whom God favours: the United States text, one understanding of the critical Greek |

The Alleluia verse is Luke 2:10–11, adapted: *Fear not*, *to all the people* and
David's city are left out, and *vobis* becomes *nobis*.

### The antiphons

| Text | Difference |
| --- | --- |
| Psalm 2:7 | None in sense. The decree is in v. 7 in the Hebrew, the Greek and the *Nova Vulgata*, and closes v. 6 in the Clementine and the Douay–Rheims. The antiphon does not take it |
| John 1:14 | None in the clauses the antiphon takes. The Greek for *dwelt*, which it leaves out, is *pitched his tent* |
| *Gaudeamus omnes* | Not from Scripture |

What follows for the readings: no argument may rest on the Vulgate's *not*
increased, on *shall sit*, or on *acceptable*; whoever uses Bede on the empire that grows
(3.2) must say that *shall be multiplied* is the study text's word; the word *judge* in
the psalm and
*men of good will* in the Gospel must be shown to be the study text's; and the
echo of *appeared* and *appearing* in Titus is heard in the United States text, while the
Douay–Rheims hides it.

## 5. Corpora not opened

Albert the Great, Denis the Carthusian, Nicholas of Lyra, the *Glossa ordinaria*,
Theophylact and Euthymius (known here only through Lapide); the early graduals
beyond the *Graduale* of 1979; other Roman Missals before 1970; the *ordines*.

**Homilies at this Mass.** Benedict XVI's eight, 2005–2012, were all read (section 3.7).
The others that the Holy See's own lists show were not opened, and nothing in this record
speaks for them: Francis, every year from 2013 to 2024; Leo XIV, 2025; John Paul II, every
year from 1978 to 2004 (the list calls that of 1988 a Vigil Mass and that of 1995 a
Christmas Mass); and Paul VI, in the Italian list, 1970, 1971, 1974 and 1977, with those of
1972, 1973, 1975 and 1976 listed for the solemnity without the hour. Earlier homilies were
given at the older Mass. Homilies by bishops and others were not looked for.

**Leo's sermons on the Nativity.** *Sermo* 28 was not read for this record; of the others,
21–27 and 29–30, the sections read are those named in section 3.

## 6. Retrievals

Fetched on 23–24 December 2026 to ignored scratch space and matched to registered
artifacts: Benedict XVI's homilies of 2006, 2011 and 2012 (Holy See's site); *Missale
Romanum* 1970 and *Graduale Romanum* 1979 (Internet Archive); the *Graduale Simplex*
(Church Music Association of America's site); Thomas Aquinas on Isaiah 1–11, on the
Psalms 2–10 and on John 1 (Corpus Thomisticum); Leo's sermons in Latin (Sophia
Scriptura); two pages of the English *Catechism* (Holy See's site); and the Greek New
Testament of Nestle, 1904. Five page images of PL 94 (the scan of the registered volume,
leaves 172–176), on which the quotations from the homily III.31 were read by eye, and
two Cantus Index responses were registered afterwards; a third gave only the antiphon
002926 again and was not (section 12). On 24 December the bishops' page, the *Nova
Vulgata* Titus, the five images and the two responses were fetched again, and every file
was the same. Paul Turner's page was fetched twice on 24 December. The two responses
differ from each other and from the state registered on 16 December; one of them is now
registered (section 3.11). Six further Corpus Thomisticum addresses, three on Isaiah,
two on the Psalms and one on John, do not exist (HTTP 404); the text wanted was found at
the addresses above.

For iteration 3, on 24 December, Benedict XVI's homilies of 2005, 2007, 2008, 2009 and
2010 were fetched from the Holy See's site, in English
(`https://www.vatican.va/content/benedict-xvi/en/homilies/2005/documents/hf_ben-xvi_hom_20051224_christmas.html`,
and the same with each year). They are registered and bound by address, length and hash,
and their bytes are not kept (section 12). The pages of PL 52 that speak of *Sermo* 149
were read by eye on images of the registered volume's scan (Internet Archive), which are
not kept.

For iteration 5, on 30 December, the Latin of Ambrose's *De fide* was read, at 3.7.53,
3.8.54–57, 4.1.6 and 5.1.24–25, in two digital texts of Migne's edition (PL 16):

- Latin Wikisource, *De fide ad Gratianum*, revision 176743 (`action=raw`), 399,060
  bytes, SHA-256 `4590cdb78a9e9f67a7e30f84fd54802263b06aad9d73e6142211a78bb532bed9`;
- Sophia Scriptura, `https://sophiascriptura.com/data/idx/text/ambrose-fide.json`,
  771,834 bytes, SHA-256
  `16990ffcadefe5f248e49d1bbcb3586628f0a77da30e83ad2927f9aa955ab797`.

For 4.1.6 the optical text of Ballerini's edition (Milan, 1879, vol. 4; Internet Archive
`sanctiambrosiime0004vari`) was read as well. All three have *cujus principium super
humeros ejus* there. The critical edition (CSEL 78) was not opened.

Later that day, for the registration, the same places and 3.8.58 were read by eye on
images of the printed volume: Migne, *Patrologia Latina* 16, Paris 1845, cols. 600–602,
618 and 654 (Internet Archive,
`bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_16`, leaves 301,
302, 310 and 328). The registered text was transcribed from these. The Garnier reprint of
1880 (`patrologiaecur16mign`, cols. 625–626, 643–644 and 679–682) was compared; it has
misprints, among them *Filius natus est nobis* for *Filius datus est nobis* at 3.8.55.
Both printings number the two sections of Book V 25 and 26, where the English has 24 and
25.

The registered scan of Bellarmine on the Psalms (Paris, 1874, vol. 2) was fetched again
and its hash agrees; pp. 152–153, on Psalm 95:11–13, were read by eye.

For the other comparisons that day these were fetched. All but the two page images of PG
36 were fetched a second time for the registration, with the same hashes. They are
registered by address, length and hash, and bound; their bytes are not kept.

- Sophia Scriptura's data files for Cassian's *De incarnatione*, Tertullian's *Adversus
  Marcionem* and the *Adversus Iudaeos*, Justin's *First Apology* and *Dialogue*, and
  Methodius's *Symposium*.
- Its files for Leo's sermons and for Gregory of Nazianzus. The site no longer serves the
  bytes registered on 14 December, so the state of 30 December is registered beside them.
  The two states were not compared. Leo was read in it at 22.6, 24.3, 26.2–3, 27.2, 54.4
  and 59.4. The Greek of Gregory is poor machine-read print, and wants the opening of
  *Or.* 38.17; *Or.* 38.1–2 was read by eye on two page images of PG 36.
- *Summa* III q. 83 from Corpus Thomisticum.
- The two digital texts and the optical text of *De fide* named above, and four page
  images of the Garnier reprint. The two digital texts were compared by a script with the
  text registered from the printing of 1845, at all the places read. They agree with it,
  but for one misspelt word in the first and one word left out in the second.

Files were also fetched for Severian, for Augustine's *City of God* and Tractates on John,
and for *Summa* III q. 35. The library already held these texts, and its own copies were
read again at the places compared and bound instead.

The library's own Greek or Latin was read that day, at the words compared, for Hilary,
Eusebius and the *Expositiones* under Athanasius's name on Psalm 2; Cyril on Isaiah 1.5.21
and on Luke 2:1–5 and 2:7–8; Chrysostom on John 11–12, Titus 5, Hebrews 2 and Matthew 14
and 57; Gaudentius 13; Ambrose, *De paradiso* 29 and *In Lucam* 4.43; Bernard, *Super
Missus est* 3.13 and 4.1; and Lapide on Isaiah 9:6 (the shoulder) and on Luke 2:12 and
2:14. These too are now bound.

## 7. Negative results

These are statements about what was read, not about all that exists.

- No author read joins the *day of Madian* to the shepherds' night. Honorius comes
  nearest: he tells of Gideon's raid by night, and sees Christ's Godhead in the
  lamps inside the jars. Lapide compares the lamps to the apostles' light, and Ephrem
  gives Gideon's lamps to the newly baptized (*Hymns for the Epiphany* VII.8–9). The
  collected English Fathers were searched again for Gideon and Madian beside the birth,
  and gave nothing more.
- No author read explains the Prayer over the Offerings from Philippians 2.
- The first sentence of the second Entrance antiphon was not found in the Breviary
  of 1888 or by three searches of the Cantus Index.
- No commentator read, before 1970, treats John 1:14 as the Communion of this Mass.
  Schuster and Guéranger have *In splendoribus*; Rupert and Sicard know a Communion that
  repeats *genui te*; Honorius, Beleth and Durandus name none.
- Of the homilies held as Bede's own (PL 94, Books I and II) none is headed Luke
  2:1–14; the one for the dawn retells it. The one on this Gospel, III.31, stands in
  Book III, among the *Homiliae subdititiae*, those not his. Whether a modern edition
  gives it back to Bede was not checked.

## 8. Disagreements

1. **Whose day is *hodie* in Psalm 2:7?** Eternity: Augustine, Cyril of Jerusalem,
   Aquinas, Rupert, Sicard, Bruno of Würzburg. The flesh: Ambrose, against
   Arius; Chrysostom, Eusebius, the *Expositiones*. The resurrection:
   Hilary, with Acts 13:33. All: Bellarmine, Schuster. Durandus says that the Introit's
   verse is of both births, and expounds *hodie* as *aeternaliter*. For Honorius the
   Son says it as he is born into the world. The manhood only: Theodoret. Benedict XVI
   (2005) hears the eternal *today* come down into ours.
2. **Which coming in Psalm 95:13?** Cassiodorus, the last only at this verse, though he
   counts the psalm among those on both comings and hears the incarnation in its opening.
   Both: Augustine, whose first coming here is in the preachers; Bellarmine, though he
   calls it simpler, and perhaps more literal, to take the whole verse of the judgment;
   Bruno of Würzburg after quoting Cassiodorus; and Theodoret. Bernard says the
   verse of the birth and keeps the judgment for later. Benedict XVI (2008) speaks of the coming to Bethlehem
   and in every age, and not of the last.
3. **Whose light in Isaiah 9?** For Jerome and Chrysostom, Galilee's, when Jesus
   preached; for Aquinas on Isaiah, first the relief from Assyria; for Aquinas on
   Titus, Leo, Honorius and Gregory of Nazianzus, the nativity.
4. **The shoulder.** The cross (Justin, Tertullian, Ephrem, Gregory of Nazianzus, Leo,
   Honorius, Aquinas, Alphonsus Liguori; Lapide chiefly); strength (Cyril, calling the
   cross persuasive); either (Jerome). Ambrose has the cross at both places in *De fide*
   (3.7.53 and 4.1.6), and in *De patriarchis* 31 divine power or the cross. His
   Isaiah has *principium*, a beginning, in all three, *initium* at *De interpellatione*
   4.17 and *principatus* at *De Abraham* 1.77; *government* at *De fide* 4.1.6 is the
   English translator's word. Benedict XVI keeps
   the image of a child who bears government (2010) and does not decide it; elsewhere he
   says that David's new throne is the cross (2007).
5. **The negative in Isaiah 9:3.** Jerome and Aquinas explain it as it stands;
   Jerome knows others who read the affirmative; the *Ordo* orders the Hebrew.
6. **Whose good will?** Men's (Bede, the homily printed under his name, Gregory 5,
   Augustine *De civitate Dei*). Lapide names Ambrose for this view and again for the next;
   Ambrose's own commentary, where it quotes the verse (2.51), does not say whose will is
   meant, so he is counted for neither. God's (Lapide, with Greek authors he names). Men's,
   but given (Augustine, *Sermo* 193; Leo, *Sermo* 29.1, where the peace itself makes it).
   Both, grace first and then our answer (Benedict XVI, 2010); in 2007 he speaks of those
   who place their will in God's.
7. **How many names?** Six in the Clementine and Jerome; five in the Douay–Rheims; four
   in the Lectionary, the Hebrew and the *Nova Vulgata*; one in the Greek.
8. **Which birth does the first Mass keep?** The eternal: Beleth; Schuster (p. 364);
   Rupert, of nearly every part of the Office; Sicard, though for him the collects,
   lessons, Gospel and Offertory speak plainly of the birth from the Virgin. The birth
   in the flesh: some whom Sicard and Durandus report; and Guéranger (p. 185), who yet
   hears the eternal birth in the same Mass (pp. 188 and 192). Both, the eternal first
   and then the temporal in the Gospel: Aquinas. Durandus calls it the Mass of the
   eternal birth and says that the whole Office points to both. Honorius takes the Mass
   of the time before the law, and *before the day star* of both births.

## 9. Chronology

[`chronology-inputs.toml`](chronology-inputs.toml) declares all sixteen elements.
`chronology.toml`, `chronology-annotations.tex` and `chronology-table.tex` were
generated from it on 24 December 2026, and both were checked as current. Every row
was read for its verses, its dated subject, its place and its description. The
descriptions fit the passages. They give these dates:

| Passage | What the shared data gives | Judgment |
| --- | --- | --- |
| Psalm 2:7 | David, traditional, c. 1055–1015 BC; the occasion unresolved | Accept; the psalm's king is not named. The psalms as a body are put before c. 165 BC |
| Psalm 95 | David; the title's occasion, the Second Temple, 537 BC; composition before c. 165 BC; prophetic referent the Nativity | The title and the ascription to David pull apart; keep both |
| Isaiah 9:2–7 | 740–701 BC, for the prophet | Accept. No event row links it to the Nativity |
| Luke 2:1–14, with the response and verse | The Nativity, 7–3 BC. For the writing of Luke, two proposals: c. AD 70; or before Acts and the end of Paul's imprisonment at Rome | Keep the range for the birth; no year may be given. Keep both proposals for the writing |
| Titus 2:11–14 | About thirty-three years after the Ascension, preferred; proposals c. AD 58–64, and AD 66 | Keep the range |
| John 1:14 | c. AD 90–100, for the writing and for the last editing | Accept |

The second Entrance antiphon and the Missal's prayers have no scriptural source and
no biblical date.

## 10. Rights

Scripture is quoted from the Douay–Rheims (Challoner) and the Clementine, both in the public
domain. The Missal's Latin is cited by incipit and short phrase; no approved
English is quoted, and none was composed. The older books in 3.9 are quoted as
witnesses to themselves. The Fathers' English is from public-domain or CC0
editions. Restricted and quoted only briefly: Benedict XVI, the *Homiletic
Directory*, the Corpus Thomisticum transcriptions, the CSEL text of Ambrose as
transmitted, and the 1970 Missal and the 1979 *Graduale*, whose page images are not
kept.

## 11. Unresolved leads

- Standing rows for Benedict XVI, Leo XIII, John Henry Newman, Bruno of Würzburg, John
  Cassian, Tertullian and Aphrahat.
- The missing leaves of the homily III.31 in PL 94 (cols. 331–334), and its author.
- Who composed the second Entrance antiphon.
- An official word on *Versus 3*.
- In the shared owner, a finding on the Vigil Mass names Durandus as witness of
  *Crastina die* where Sicard (*Mitrale* V.5) is older. It touches nothing here.

## 12. Source registration

Done on 24 December 2026, and done again the same day for the bindings that the
corrections of iterations 1, 2 and 3 changed or added. Iteration 3 changed the bindings
of Severian of Gabala and of Ambrose on the shoulder, added two places of Ambrose, and
added Benedict XVI's five homilies not read before. Iteration 4 read whole comments
where one verse of them had been used. It added bindings for the rest of Cassiodorus on
Psalm 95 and for the parts of Augustine's sermon on that psalm that have no passage, and
corrected what four other bindings say. The dispositions of all six were written or renewed on
30 December 2026, after the sources had been read again. Iteration 5, on 30 December,
corrected what the binding of Ambrose's *De fide* in English says of 4.1.6, and added two
bindings: Bellarmine's Latin on Psalm 95:11–13 and Leo's Latin at 26.2. The Latin *De
fide* named in section 6 was then registered from the page images, as four passages, and
bound; and the English of 4.1.6 was given a passage in the edition that held the others.
Then the originals read only for comparison were bound, 43 in all, with the fetched ones
newly registered where the library had no record of them (section 6). The dispositions of
all these were written or renewed the same day.
Dispositions, with their reasons, are in
[`source-dispositions.toml`](source-dispositions.toml). The state of the places bound by
artifact is this:

| Work and place | State |
| --- | --- |
| Aquinas, *Super Isaiam* 9 lect. 1 [84968] | Registered artifact; no passage |
| Aquinas, *Super Psalmos* 2 n. 5–7 [86793–86795] | Registered artifact; no passage |
| Aquinas, *Super Ioannem* 1 lect. 8 [87426] | Registered artifact; no passage |
| Aquinas, *Summa* III q. 35 a. 2 and a. 8; q. 83 a. 2 ad 2 | Registered artifact; q. 35 a. 8 ad 1 and q. 83 a. 2 ad 2 now have passages |
| Gregory of Nazianzus, *Or.* 38.1–2, 4, 13, 17 | Registered artifact; sections 1, 2 and 17 now have passages |
| Leo, *Sermones* 21.1–3, 22.2, 22.4, 23.1, 25.3, 26.1, 26.4–5, 29.1, 29.3, 30.5 in Latin; 22.6, 24.3, 27.2 in English | Registered artifacts |
| Cassiodorus on Psalm 95, all but the comment on v. 13 | Registered artifact, now bound; the comment on v. 13 has a passage |
| Augustine, *En. in Ps.* 95.1, 95.4–8 and 95.10–11 | Registered artifact, now bound; 95.2–3, 95.9 and 95.12–15 have passages |
| Rupert III.20; Honorius, *Gemma* III.7 and III.104 and *Sacramentarium* 92; Sicard V.6, cols. 222–224; Beleth 69; Durandus VI.13; Schuster I, first Mass | Registered artifacts |
| Bernard, Christmas sermons 1–5, Dublin 1921, pp. 381–416 | Registered artifact; two passages of sermon 1 exist |
| Bede, *Hom. in Evang.* I.5–7 (PL 94) | Registered artifact |
| PL 94, homilies III.31 (cols. 335–339) and III.95 | In the artifact registered for Bede's homilies; no record of their own. The five page images are now registered |
| Augustine, *In Ioh.* 3.6 in the older English (*Nicene and Post-Nicene Fathers* 1, vol. 7) | Registered volume; no passage. The modern English has one |
| Augustine, *Sermones* 184 and 186–190, 192–196 (PL 38, cols. 995–1021) | In the artifact registered for *Sermo* 185; no work records. Optical text: compare a page image before quoting |
| Ephrem, *Hymns on the Nativity* 1, 3, 5, 13, 14, 18; *Hymns for the Epiphany* VII.8–9 | Registered constituents of the volume; 13.2–3 and 18.8 on the Nativity now have passages |
| Cyril of Jerusalem 11.5, 12.32, 15.1–2; Ambrose, *De fide* 3.7–8, 4.1, 5.1; Cassian, *De incarnatione* 2.3–4; Leo 59.4; Chrysostom on Matthew 57; Justin, Irenaeus, Tertullian, Methodius and Aphrahat as in section 3 | Registered volumes of the English Fathers. Passages now stand for Ambrose, *De fide* 3.7.53, 3.8.54–58, 4.1.6 and 5.1.24–25; Leo 59.4; the opening of Chrysostom's Homily 57; Justin, *First Apology* 35 and *Dialogue* 88; Irenaeus 3.10.3; and Methodius 8.9. The others have none, for the reasons in their rows |
| Bonaventure, vol. 6, pp. 254 and 537–538; Luis de León, vol. 2, *Príncipe de Paz* | Registered artifacts; optical text |
| Pius XI, *Quas primas*; Leo XIII, *Annum sacrum* | Registered artifacts |
| Morin 1910 and 1911; Wilmart 1913 | Registered artifacts; optical text |
| Ambrose, *De fide* 3.7.53, 3.8.54–58, 4.1.6 and 5.1.25–26 (24–25 in the English) in Latin (PL 16, 1845) | Now registered and bound, a passage for each; the page images are not kept |
| Ambrose, *De fide*, the same places in two digital texts of PL 16 and in the Garnier reprint of 1880, and 3.7.53 and 4.1.6 in Ballerini's edition of 1879 | Now registered and bound, for comparison only; bytes not kept, no passages |
| Cassian, *De incarnatione* 2.3–4, Tertullian, *Adversus Marcionem* 3.19, and *Adversus Iudaeos* 10, in Latin; Justin, *First Apology* 35 and *Dialogue* 88, and Methodius 8.9, in Greek | Now registered and bound; bytes not kept, no passages |
| Gregory of Nazianzus, *Or.* 38.1–2 on two page images of PG 36, and 38.1–2, 4, 13 and the end of 17 in machine-read Greek | Now registered and bound; bytes not kept, no passages |
| Leo, *Sermones* 22.6, 24.3, 26.2–3, 27.2, 54.4 and 59.4 in Latin, state of 30 December | Now registered and bound; bytes not kept, no passages |
| Aquinas, *Summa* III q. 35 a. 2 and a. 8, and q. 83 a. 2 ad 2, in Latin | The first a text the library keeps, the second now registered and not kept; both bound, no passages |
| Severian, *In cosmogoniam* 4 in Greek; Augustine, *City of God* 14.8 and *In Ioh.* 2.13, 2.15–16 and 3.6 in Latin; and the Greek and Latin that the library already held, listed at the end of section 6 | Registered passages, now bound |
| Leo, *Sermo* 26.2 in Latin (PL 54, col. 213) | Registered passage, now bound; it is filed under the volume and has no Scripture edge |
| Bellarmine, *In Psalmos* 95:11–13 in Latin (Paris, 1874, vol. 2, pp. 152–153) | Registered artifact, now bound; no passage |
| Lapide, *In Acta* 13:33 | Registered artifact; its passage already stood |
| Peter Chrysologus, *Sermones* 146–148, and Severian of Gabala's sermon printed as 149 (PL 52, cols. 598–599) | Registered artifact, under Chrysologus's name; Severian's sermon has no record of its own |
| Maximus of Turin, *Homiliae* 6–13 (PL 57) | Registered artifact; optical text poor, compare a page image before quoting |
| Alphonsus Liguori, discourses 2 and 6 | Registered artifact |
| Honorius, *Speculum Ecclesiae*, on the Nativity, on its octave and on the Finding of the Cross (PL 172) | In the artifact registered for the *Gemma animae*, with a work record and a segment of its own, now bound; no passages |
| Bruno of Würzburg, on Psalms 2 and 95 (PL 142) | In the artifact registered for Berno; no work or author record |
| PL 30, the Nativity sermon and the commentary on Titus | Registered as a volume |
| *Catechism* nos. 460, 525–526 | Registered artifacts |
| Greek and Hebrew texts of section 4 | Registered artifacts |
| Benedict XVI, 2011 and 2012, the paragraphs outside existing passages | Registered artifacts, now bound |
| Benedict XVI, 24 December 2005, 2007, 2008, 2009 and 2010 | Now registered, one record for each year, and bound whole; no passages. The pages of 2007 and 2008 are titled 24 December and print 25 December over the text; the Mass is that of the night between. Restricted text: cited and briefly quoted, bytes not kept |
| Newman, *PPS* II.3 and VIII.17, the pages used | Registered artifacts |
| Breviary, Ratisbon 1888, winter, p. 181; Bute 1908, winter, the same responsory | Registered artifacts |
| *Missale Romanum* 1970, p. 155; *Graduale Romanum* 1979, pp. 41–44; *Graduale Simplex* (1975, reprinted 2007), pp. 64–69 | Registered artifacts; page images not kept |
| Cantus Index, chants 006859 and 002926 | Now registered |
| Bishops' readings page for the Mass during the Night | Now registered in this state (address, length and hash in `context.md`) |
| *Nova Vulgata*, Titus | Now registered (as above) |
| Paul Turner, *Preaching Christmas and Easter*, as served on 24 December 2026 | Now registered in this state; the bytes are not kept |
| *Code of Canon Law*, cann. 1244–1253 | Registered artifact; the page read matches it exactly |

## 13. Checked witnesses and their Catena dispositions

They are assigned in `source-dispositions.toml`, and what was read decides them, passage
by passage: what is marked 1, 2 or 3 in section 3 is *used*; what is marked *read* or
*censured* is *read, not used*, with the reason in its row; Paul Turner's page is on the
Lectionary's rubric and comments on no verse; the Missal, *Ordo*, calendars, General
Instruction, *Notitiae*, *Homiletic Directory* and canon law are official controls; the
Bibles are text controls.
