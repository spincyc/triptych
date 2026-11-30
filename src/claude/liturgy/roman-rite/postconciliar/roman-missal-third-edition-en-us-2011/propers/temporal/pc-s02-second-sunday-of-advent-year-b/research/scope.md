# Research scope — `PC-S02-B`, Second Sunday of Advent, Year B

Research stage of `proper-study` v20, run `dcd652c81ff32c02`, iteration 0,
30 November 2026, at commit `c644f110`. This record states what the research
stage read, where, in what form, and what it did not read. Text control is in
[`../propers/verified.md`](../propers/verified.md) and the
[owner](../../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md)
(findings 5–8 added at this stage); the identity and inventory in
[`../instance/manifest.md`](../instance/manifest.md); interpretation reasoning
in [`interpretations.md`](interpretations.md); source use in
[`source-bindings.toml`](source-bindings.toml).

The research stage's iteration 1 (the same day) re-read Jerome on Isaiah
40:1–5 (PL 24 cols. 413–416) on page images it rendered from the registered
PDF (`e55e8bd2…`, re-hashed), Augustine's *En. in Ps.* 84.12–16 in the
tracked Latin, Ambrose's *In Lucam* II.68 in the tracked Latin, the tracked
Clementine at Psalm 84:14 and Isaiah 40:1–2, the *Nova Vulgata* at Isaiah
40:1–5 and Psalm 85 (84) (receipts re-hashed, byte-identical to the registered
states) and the readings page (`7c08338f…`, re-hashed) at Isaiah 40:2 and
Psalm 85:14. It corrected section 3.1 (Ambrose II.68), 3.2 (Jerome on 40:1–2
and 40:5), 3.3 (Augustine 84.13 and 84.16) and 7, `propers/verified.md`
findings 1 and 2, and Readings 1 and 2 of `interpretations.md`.

No other leaf is evidence here. The other providers' leaves for this identity,
their release and production records, and every 1962 First and Second Sunday
of Advent leaf and production record were excluded from reading. One exposure
must be recorded: a search command with an empty path argument ran over the
whole checkout and printed two lines of the excluded Claude 1962 Second Sunday
of Advent `research/scope.md` (a heading naming Psalm 84:7 and a line naming a
medieval commentator on the Offertory *Deus, tu conversus*) and one line of a
1962 ordinary section file. Nothing from those lines is used: the Offertory
incipit in owner finding 8 was read in Wilson's apparatus and checked against
the tracked Clementine, and the commentators of section 3.7 were found by a
search of their own held texts and read there.

## 1. How far this sweep goes, and what was re-verified

- **Context.** `research/context.md` was read whole. Its downloads were
  re-hashed before use and all matched (`propers/verified.md`, first table).
  Its open questions are settled as follows: Isaiah 40:1 and 40:9 in
  `propers/verified.md` finding 1; the psalm's v. 9 and its locator in finding
  2; the Gospel's composite citation and *in Isaia propheta* in finding 4 and
  section 7 below; the owner's questions in owner findings 5–8 (the antiphons
  against the *Nova Vulgata*; the Old Gelasian and *Hadrianum* witnesses of the
  three orations; the historical chant set). No error of resolution was found
  in the context. Two precisions are recorded: the *Ordo*'s psalm members 9ab
  are the first two of the *Nova Vulgata*'s three lines of v. 9, not two of the
  Clementine's four members (finding 2); and the *Nova Vulgata* places the
  desert of Isaiah 40:3 with the preparing, as the United States reading does,
  while the Gospel and the acclamation keep the Septuagint construal (finding
  1).
- **Finding aids.** `tools/tpt commentary-work-index discover` was run uncapped
  for every scriptural element: Isaiah 40:1–11, Isaiah 30:19–30, Psalm
  84:8–14 (Vulgate numbering), 2 Peter 3:8–14, Luke 3:4–6, Mark 1:1–8 and
  Baruch 4:36–5:5. `tools/tpt commentary-work-index formulary --calendar
  postconciliar --mass advent-2` listed four weak matches, all label drift on
  the incipit *Omnipotens et misericors Deus*, which other Collects share:
  Honorius, *Gemma animae* IV.67, IV.68 and IV.86, and Berno, *Libellus* V.
  Each names an Introit, Alleluia and Communion other than this Mass's; none
  concerns it. Because the index has no locus for this Mass, the held
  liturgical commentators were searched directly for this Sunday's Introit and
  Communion (*Populus Sion*, *Ierusalem surge*); that search found Honorius,
  Rupert of Deutz, Durandus and Sicard on the historical formulary of this
  Sunday (section 3.7). Discover's results are finding aids; every witness
  relied on was then read at its locus.
- **Reading languages.** Jerome on Isaiah and on Matthew was read in Latin on
  page images rendered from the registered Migne PDFs (the tracked OCR of PL 24
  is too poor to quote); Bede on 2 Peter in Latin on page images of Migne PL 93
  (registered at source registration, section 5); Bede on Mark, Gregory's homilies, Augustine on
  Psalm 84 and Ambrose on Luke in tracked electronic Latin; Augustine's *De
  civitate Dei* in the tracked CSEL TEI; Aquinas on Isaiah and the liturgical
  commentators in tracked Migne or Parma OCR; Augustine's *De consensu
  evangelistarum* and the *Catena aurea* on Mark in tracked English. English
  words are the translators', and section 3 says so wherever a translation is
  relied on.

## 2. Biblical contexts read

| Passage | Context read | Edition and form |
| --- | --- | --- |
| Isaiah 40:1–5, 9–11 | Isaiah 39:5–8 (through Jerome's lemma) and 40:1–31 | *Nova Vulgata* (web state of 30 November 2026, byte-identical to the registered state); Douay–Rheims and Clementine at 40:1–12 (tracked) |
| Psalm 85 (84) | Whole psalm | *Nova Vulgata*; Douay–Rheims and Clementine (tracked) |
| 2 Peter 3:8–14 | 2 Peter 3:1–18 | *Nova Vulgata* (web state of 30 November 2026, registered at source registration); Douay–Rheims whole chapter, Clementine 3:7–15 |
| Luke 3:4, 6 | Luke 3:1–9 | *Nova Vulgata* (web state of 30 November 2026, registered at source registration); Douay–Rheims 3:1–9; Clementine 3:3–6 |
| Mark 1:1–8 | Mark 1:1–15, with Malachi 3:1 and Exodus 23:20 for the composite citation | *Nova Vulgata* (web state of 30 November 2026, registered at source registration); Douay–Rheims 1:1–15; Clementine 1:1–9 |
| Isaiah 30:19, 30 (Entrance antiphon) | Isaiah 30:15–33 | *Nova Vulgata*; Douay–Rheims and Clementine |
| Baruch 5:5; 4:36 (Communion antiphon) | Baruch 4:30–5:9 | *Nova Vulgata* (web state of 30 November 2026, registered at source registration); Douay–Rheims and Clementine |

What the contexts settle for the readings:

- **Isaiah 40:1–11** opens the book's consolation after the oracle to Hezekiah
  that his treasures and sons will go to Babylon (39:5–8). God commands comfort
  for his people and tender speech to Jerusalem: her service is ended, her
  iniquity expiated, she has received double for her sins (vv. 1–2). A voice
  calls for a way for the Lord, valleys raised and mountains lowered, and the
  glory of the Lord revealed to all flesh (vv. 3–5). The omitted vv. 6–8 set the
  word of God that stands for ever against all flesh as grass. Zion or
  Jerusalem, as herald, is to go up a high mountain and say to Judah's cities
  *Behold your God*; he comes with power, his reward with him, and feeds his
  flock like a shepherd, gathering the lambs and carrying them (vv. 9–11). The
  movement is from pardon to the coming of God in person, as king and
  shepherd.
- **Psalm 85** recalls the favour shown to the land and the captivity turned
  back (vv. 2–4), asks God to turn and restore (vv. 5–8, the response v. 8),
  then hears God speak peace to his people (v. 9). The sung strophes are the
  oracle: salvation near to those who fear him, glory dwelling in the land,
  mercy and truth meeting, justice and peace kissing, truth springing from the
  earth, justice looking down from heaven, the Lord giving good things and
  justice going before him (vv. 9ab–14).
- **2 Peter 3** answers scoffers who ask where the promise of his coming is,
  since all continues as from the creation (vv. 3–4). The reading gives the
  answer: one day with the Lord is as a thousand years; he does not delay but is
  patient, not willing that any perish but that all come to repentance (vv.
  8–9); the day comes as a thief, the heavens pass, the elements dissolve, and
  the earth and its works are found or burned (v. 10); therefore holy conduct,
  waiting for and hastening the day; new heavens and a new earth in which
  justice dwells; be found by him without spot and in peace (vv. 11–14). V. 15,
  just after, counts the Lord's patience as salvation.
- **Mark 1:1–8** is the gospel's opening: the title (v. 1), the composite
  citation (vv. 2–3), John in the desert preaching a baptism of repentance for
  the remission of sins, all Judea and Jerusalem going out and being baptized
  confessing their sins (vv. 4–5), his clothing and food (v. 6), and his
  proclamation of one mightier who comes after him, whose sandal strap he is
  unworthy to loose, and who will baptize with the Holy Spirit (vv. 7–8). V. 9
  begins the Baptism of Jesus and is not read.
- **The antiphons.** Isaiah 30:18–26 promises that the Lord waits to be
  gracious and that the people of Zion shall weep no more; v. 29 gives the song
  and gladness of heart; vv. 30–33 make the Lord's voice heard in judgment
  on Assyria. Baruch 4:30–5:9 bids Jerusalem take off mourning, stand on the
  height and look east to see her children gathered, the mountains lowered and
  the valleys filled for their return.

## 3. Reception matrix

Witness roles: **carries** (a Father or saint whose reasoning at the locus
carries a reading of `interpretations.md`), **supports** (a Doctor or
ecclesiastical writer, or a compiled or translated witness, that adds to a
reading without being required to carry it), **context**, **negative**
(searched, nothing relevant found), **not opened** (with reason). Standing is
that of `src/sources/inventories/author-standing-v1.toml`: Augustine, Jerome,
Gregory the Great, Ambrose and Bede are Fathers; Thomas Aquinas and Robert
Bellarmine are Doctors; Honorius Augustodunensis, Rupert of Deutz, William
Durandus, Sicard of Cremona and Berno of Reichenau are ecclesiastical writers.

### 3.1 Gospel — Mark 1:1–8

| Witness | Locus and form read | What it says at the locus | Role |
| --- | --- | --- | --- |
| Gregory the Great, *Homiliae in Evangelia* | Hom. 7 (John 1:19–28) §§1–3 and Hom. 20 (Luke 3:1–11) §§1–8, read whole in tracked Latin | Hom. 7.2: John calls himself the voice because the voice sounds first so that the word may be heard; *vox dicitur, quia per ejus ministerium Patris Verbum ab hominibus auditur*. He cries in the desert because he announces the Redeemer's comfort to a forsaken Judea. *Via Domini ad cor dirigitur cum veritatis sermo humiliter auditur … cum ad praeceptum vita praeparatur*; pride, avarice and lust close the door of the heart. Hom. 20.2: John preached a baptism of repentance and gave it to some, but could not give his baptism for the remission of sins, which is given only in Christ's baptism; he preached what he could not give. Hom. 20.3: whoever preaches right faith and good works prepares the way of the coming Lord to the hearts of hearers; the valleys are the humble, the mountains and hills the proud (Luke 14:11). Hom. 20.4: John was a valley in himself, and so filled with grace; loosing the sandal strap is searching the mystery of the Incarnation | carries Reading 1 |
| Ambrose, *Expositio evangelii secundum Lucam* II | II.67–82 on Luke 3:2–17 (the parallel), tracked Latin (PL 15) | II.67: the word came to John in the desert, so the Church begins from the word; the desert is the Church (Isaiah 54:1). II.68: Ambrose reports a figure that many assign, *plerique sancto Joanni typum Legis imponunt*, and explains it, *eo quod Lex peccatum denuntiare potuit, donare non potuit*; the Law urges repentance *ut gratiam consequatur*, and John is Christ's forerunner. II.69–71: his dress, girdle and food read figuratively (the locusts as the Gentiles). II.73: *Bene vox dicitur Joannes Verbi praenuntius … vox praecedit inferior, verbum sequitur, quod praecellit*. II.79: the baptism of repentance and the baptism of grace: *Opus enim hominis est gerere poenitentiam delictorum; Dei munus est gratiam implere mysterii*. II.80–81: the sandal as the preaching of the gospel | carries Reading 1 (parallel Gospel) |
| Jerome, *Commentariorum in Evangelium Matthaei* I–II | On Matthew 3:3 and 3:4, PL 26 cols. 29–30 (PDF pp. 19–20), and on 11:10, col. 71 (PDF p. 43), page images | On 3:3: John *animas credentium praeparabat, in quibus ambulaturus erat Dominus* (Leviticus 26:12). On Mark 1:2, raised at 3:3: Porphyry set the opening of Mark against the Gospel as a mistake, since the testimony is woven from Malachi and Isaiah; churchmen have answered him fully; *Nos autem nomen Isaiae putamus additum scriptorum vitio … aut certe de diversis testimoniis Scripturarum unum corpus effectum*. The Migne editors note that most Greek copies read "in the prophets". On 3:4: hair, not wool, a sign of austere dress against soft luxury; the leather girdle a sign of mortification; food fit for a dweller in the solitude, meeting the need of the flesh, not its delight. On 11:10: John is called angel *non … naturae societate, sed officii dignitate, id est, nuntium* | carries Reading 1 (parallel Gospel); Mark 1:2 difficulty (section 7) |
| Bede, *In Marci evangelium expositio* I | On Mark 1:1–8, tracked Latin (physical lines 4–11) | **Transmitted, not his own** (checked at the sources): on 1:3–4 Gregory's Hom. 7.2 and 20.2–3 nearly word for word (the voice before the Word; the way to the heart; John preached the baptism he could not give); the angel *officii dignitate* on 1:2 and the dress and food on 1:6 are Jerome's on Matthew 11:10 and 3:4, to which Bede adds *juxta haeresim Origenis*; the Isaiah–Malachi answer on 1:2 adapts Augustine's *De consensu* III.7.30. **His own, as far as checked:** that Mark set the prophets' testimonies first so that Jews and Gentiles might receive the gospel as foretold; the figurative continuation on 1:6 (the austere preaching; locusts and wild honey as the people's sweetness and swift fall); on 1:8 that the faithful are baptized daily by the grace of the same Spirit | carries Reading 1 for what is his own; transmitter elsewhere |
| Augustine, *De consensu evangelistarum* (Salmond's English, NPNF 1/6) | II.6.18, II.12.25, III.7.28–31, tracked CCEL text | II.6.18 quotes Mark 1:1–3. II.12.25 compares the Isaian testimony to John in the evangelists. III.7.28–31, on *Jeremiah* for Zechariah at Matthew 27:9, sets out the principle Bede applies to Mark 1:2: a name may occur to the evangelist's mind in place of another, and the Spirit, ruling his memory, let it stand so that what the Spirit said through the prophets is shown to belong to all of them | supports (the principle; Augustine does not comment on Mark 1:2 itself in the sections read) |
| Thomas Aquinas, *Catena aurea in Marcum* | Mark 1:2–3 and 1:4–8, tracked English (Oxford, 1842), passages `01-02-03` and `01-04-08` | A compilation used as a lead map. Its "Bede" on 1:4–6 is, at source, Gregory (Hom. 20.2) and Jerome (on Matthew 3:4); its Bede on 1:2 is verified above. Its Jerome on 1:2 (*Ep.* 57 to Pammachius), its Pseudo-Chrysostom (Victor of Antioch) and its Pseudo-Augustine (*Quaestiones* 57) were not read at source | supports; leads (section 10) |
| Theophylact, Cornelius a Lapide, Hugh of Saint-Cher | listed by discover | — | not opened (Theophylact through the *Catena* only; Lapide and Hugh not read at this locus) |

**Difficulty.** Two points carry weight. First, Mark 1:2 names Isaiah and
cites Malachi first (section 7). Second, John preaches *a baptism of repentance
for the remission of sins* (1:4) yet says the one who comes after him will
baptize with the Spirit (1:8): did John's baptism remit sins? Gregory (20.2)
and Ambrose (II.79) answer alike: John preached the remission he could not
give; repentance is man's work, grace God's gift. The answer controls Reading 1:
the way is prepared by repentance and confession, and the coming one gives
what the preparation cannot.

### 3.2 First reading — Isaiah 40:1–5, 9–11

| Witness | Locus and form read | What it says at the locus | Role |
| --- | --- | --- | --- |
| Jerome, *Commentarii in Isaiam* XI | On 40:1–11, PL 24 cols. 413–418 (PDF pp. 211–213), page images | On 39:8–40:1 (col. 413): Hezekiah's *Bonum verbum Domini* is blamed by the Hebrews for not imitating Moses, who interceded; so the next words, *Consolamini … populus meus*, have the Lord's clemency console those for whom Hezekiah had not prayed. On 40:1–2 (cols. 413–415): two lemmas, the Hebrew-based (*populus meus … dimissa est iniquitas illius. Suscepit de manu Domini duplicia pro omnibus peccatis suis*) and the Septuagint's (*populum meum … Solutum est peccatum illius, quia recepit de manu Domini duplicia peccata sua*), compared in `propers/verified.md` finding 1. By the other translators others are bidden to console God's people; by the Hebrew the people itself is bidden to console. To speak to the heart is to console one who grieves (Genesis 34). *Causaque consolationis, remissio peccatorum est: et causa remissionis, quoniam suscepit de manu Domini duplicia pro omnibus peccatis suis*, with Luke 12:47 (the servant who knew his lord's will and sinned is beaten with many stripes). *Omnisque qui habet in se habitatorem Spiritum sanctum*, whom the Saviour promised the apostles as the Consoler (John 14:16, 26; 15:26; 16:7), *consolator est, cui et nunc praecipitur, ut consoletur populum Dei*; so Paul, consoled by God, consoles others (2 Corinthians 1:3–5, 7). The subject of *consolator est* is everyone in whom the Spirit dwells, not the Paraclete himself. The people consoled *per apostolos et viros ecclesiasticos* is not Israel only but, as Zechariah 2:10–11 testifies, many nations turned into God's people. On the Septuagint's *solutum*: our sins are not loosed unless we have received them from the Lord's hand; *Nec idem est solvi peccata, atque dimitti*: one whose sins are remitted needs no loosing (*Confide, fili, dimittuntur tibi peccata tua*, Matthew 9:2); those whose sins are loosed have them loosed *quia purgata sunt et soluta per poenas*; *juxta historiam* Jerusalem received double for her sins, *semel a Babyloniis, secundo a Romanis*. The distinction is drawn between his two lemmas, *dimissa* and *solutum*; the *Nova Vulgata*'s *expiata* is neither. Jerome does not explain away the double: he makes it the cause of the remission, and the remission the cause of the comfort. On 40:3–5 (cols. 415–416): his lemma has *Vox clamantis in deserto*; the voice is John's (John 1:22–23); the straight ways, the valleys filled and the hills lowered, and the glory of the Lord and the salvation of God are preached *non … in Jerusalem, sed in solitudine Ecclesiae, et in deserta gentium multitudine* (Isaiah 35:1); after the glory appeared *et vidit omnis caro salutare Dei, cuncta repente mutata sunt*, when the Lord was baptized in the Jordan and the heavens opened; that flesh sees God's salvation on which the Spirit is poured out (Joel 2:28). This comment expounds the Septuagint and Gospel wording *salutare Dei*; his Hebrew-based lemma of v. 5 has *quod os Domini locutum est*, as the *Nova Vulgata* does. On 40:6–8 (col. 417): all flesh fades like grass; whoever bears the image of the heavenly *caro est quae cernit salutare Domini* and changes in glory, not in nature. On 40:9 (cols. 417–418): the choir of the apostles is commanded to go up the heights to preach to all flesh, which is to see God's salvation; the feminine *quae evangelizas* and the ambiguity of the Greek (`propers/verified.md` finding 1); *Ecce Deus vester, quem semper exspectabatis; ecce Dominus Deus in fortitudine veniet, quem contempsistis in humilitate venientem*, his power now ruling who first took the form of a servant (Philippians 2); his reward with him (Matthew 16:27). On 40:11 (col. 418): the one who will come in majesty first took the form of a shepherd (John 10:14–15); the lambs are those newly reborn in baptism (John 21:15; Ezekiel 34:23–25) | carries Readings 1–3 |
| Thomas Aquinas, *Expositio super Isaiam ad litteram* 40 | 40:1–11, tracked OCR of the Parma *Opera omnia* vol. 14 (physical lines 84105–84258) | The second principal part of the book, the people's consolation. *Consolamini*, spiritual and temporal; *duplicia* as the punishment of body and soul, as the fault was in both. On v. 3 the voice is John the Baptist's: prepare by conversion from evil *in solitudine vitiorum*; some read it of God's voice preparing the return from Babylon. On v. 5: the Son *omnibus visibilem se praebebit*, or the day of judgment (Apocalypse 1:7). On vv. 9–11: the herald with an office (Romans 10:15), from a height, with a loud voice and an untroubled heart; *in fortitudine*: the arm is strength at the judgment, or in the first coming by miracles, or in the destruction of Babylon; he comes just, to reward, and kind, to console, feed, gather (John 10:16) and carry (Luke 15:5) | supports Readings 1–3 (Doctor) |
| Albert the Great, Denis the Carthusian, Hugh of Saint-Cher, Lapide | listed by discover | — | not opened (not held at the locus, or held only in containers not read) |

### 3.3 Responsorial psalm — Psalm 85 (84)

| Witness | Locus and form read | What it says at the locus | Role |
| --- | --- | --- | --- |
| Augustine, *Enarrationes in Psalmos* 84 | §§1–16 read whole, tracked Latin (Migne, via Corpus Corporum/Wikisource) | 84.3: the prophet speaks of future things in the past tense, *quia apud Deum et quod futurum est, jam factum est*. 84.8: conversion is God's gift. 84.9: *ostende nobis misericordiam tuam, et salutare tuum da nobis*: *Da nobis Christum tuum*. 84.10: *Audiam quid loquatur in me*: inward hearing, the voice of Christ is peace. 84.11: salvation near to those who fear him; glory dwells in the land because Christ was born of Mary. 84.12: mercy and truth meet, justice and peace kiss, as two friends who would not agree without one another. 84.13: *Veritas de terra orta est: Christus de femina natus est*; justice looked down from heaven *ut justificarentur homines divina gratia*, and truth was born of the Virgin so that he might offer for those to be justified *sacrificium passionis, sacrificium crucis*, a sacrifice for our sins, which he could not offer without taking mortal flesh from us. 84.14: a second sense: truth from the earth is confession of sins, the publican's (Luke 18:13; 1 John 1:8–9); *Parcamus huic homini, quia ipse sibi non pepercit*. 84.15: the Lord gives sweetness, delight in justice, as rain on the seed of the word. 84.16 (his own lemma *Justitia ante eum praeibit, et ponet in via gressus suos*, where the *Nova Vulgata* and the Clementine have *ambulabit*): the first justice is confession of sins; *ipsa fit via Deo … ibi illi fac viam*; *Parate viam Domino* (Matthew 3:3); *veniet ille et visitabit te, quia "ponet in via gressus suos"*; *Confitere vitam, et aperis viam; et veniet Christus, "et ponet in via gressus suos"*. The join to John's cry rests on *via* and *ponet in via*, which the Lectionary's Latin shares, not on *praeibit* (`propers/verified.md` finding 2) | carries Readings 1 and 2 |
| Robert Bellarmine, *Explanatio in Psalmos* 84 | passages on vv. 9–14 | — | not opened (lead, section 10) |
| Cassiodorus, Theodoret, Athanasius, Aquinas | listed by discover | Aquinas's *Super Psalmos* ends at Psalm 54 and does not reach Psalm 84 | not opened (Cassiodorus held, not read; Greek containers not read); Aquinas negative |

### 3.4 Second reading — 2 Peter 3:8–14

| Witness | Locus and form read | What it says at the locus | Role |
| --- | --- | --- | --- |
| Bede, *In II Petri* (*In epistolas septem catholicas*) | On 2 Peter 3:8–15, Migne PL 93 cols. 81–84, page images of PDF pp. 45–46 (registered at source registration, section 5) | On 3:8: against those who suppose the day of judgment will last a thousand years; *in cognitione divinae virtutis, et praeterita, et futura, et praesentia aequaliter constant*: a day and a thousand years *aequalis … spatii apud Conditorem temporum* (Psalm 89:4). On 3:9: *Qui ergo omnia novit tempora … non tardat*; he defers *ut electorum prius summa, quam cum Patre ante saecula decrevit, adimpleatur*; the martyrs are told to rest a little while (Apocalypse 6:11). On 3:10: the heavens that pass are the aerial ones, as in the flood, citing Augustine; two elements consumed, two renewed. On 3:13: not other heavens but the old *in melius commutandos* (Psalm 101); *Praeteriit enim figura hujus mundi, non substantia* (1 Corinthians 7:31; 15); justice dwells in the world to come. On 3:14: *Hae sunt vigiliae sanctae … Beati servi illi quos, cum venerit dominus, invenerit vigilantes* (Luke 12:37); *Vigilat namque qui se a sordibus vitiorum immunem custodit, qui … cum omnibus hominibus pacem habet, qui in seipso pace felicissima utens, omnes carnis illecebras spiritus regimini subdit*; *ille solum perfecte mundus est, qui divino judicio mundus est* (Luke 1:6). On 3:15: *ideo longanimiter exspectat, ut plures salventur*. He gives no separate comment on 3:11–12 | carries Reading 3 |
| Augustine, *De civitate Dei* XX.18 and XX.24 | CSEL 40.2 pp. 468–470, 491–492, tracked TEI | XX.18 quotes 2 Peter 3:3–13 (his text *exurentur*, *properantes ad praesentiam diei Domini*): the world that perished in the flood was the lower heavens and the air, and so the conflagration will destroy as the flood did; *Nihil hic dixit de resurrectione mortuorum*, but much of the world's destruction; where the saints will be during the fire he leaves open (perhaps in higher regions). XX.24 returns to 2 Peter 3:10–11 with Psalm 101:26–27 (the heavens perish, God remains) | carries Reading 3 |
| Jerome, *In Isaiam* IX on 30:18 | PL 24 col. 357, page image | *Grandis clementia Dei, ut exspectet nostram poenitentiam, et donec nos a vitiis convertamur, ille potentem contrahat manum, ne ferire cogatur*; *beati … qui exspectant Dominum exspectantem conversionem suam* | carries Reading 3 (not on 2 Peter; on the Lord's waiting) |
| Lapide, Hugh of Saint-Cher | listed by discover | — | not opened |

### 3.5 Alleluia verse — Luke 3:4, 6

| Witness | Locus and form read | What it says at the locus | Role |
| --- | --- | --- | --- |
| Gregory the Great, Hom. 20.7 | tracked Latin | *Et videbit omnis caro salutare Dei*: since all flesh means every man, and not every man could see Christ in this life, the prophet's eye is set on the day of the last judgment, when Christ appears in majesty and elect and reprobate alike see him; therefore Luke adds the wrath to come (3:7), which the sinner cannot flee then who does not now run to the laments of repentance | carries Reading 3 |
| Ambrose, *In Lucam* II | II.67–82 | Does not expound 3:5–6 | negative at 3:6 |
| Bede, *In Lucae evangelium expositio*; Cyril of Alexandria on Luke; the *Catena aurea* on Luke; the Roman Breviary | listed by discover | — | not opened (leads, section 10) |

### 3.6 Entrance antiphon — Isaiah 30:19, 30 (with 29), adapted

| Witness | Locus and form read | What it says at the locus | Role |
| --- | --- | --- | --- |
| Jerome, *In Isaiam* IX–X | On 30:18–20, col. 357; on 30:26–30, cols. 361–364 (PDF pp. 183, 185–186), page images | On 30:19, *Populus enim Sion habitabit in Jerusalem*: the Jews refer it to the return under Zerubbabel and Joshua; *Nos autem … omnes repromissiones quae excedunt mediocritatem illius temporis, ad Christi referamus adventum*, in which a captive people freed by the Lord's passion dwelt in Sion and Jerusalem, that is, in the Church. On 30:27–30 (col. 364): the Lord comes to punish; the song as on the night of the Pasch; *non Dominus, sed nomen Domini post multum tempus adveniat* (Psalm 117:26; John 5:43); *ardens quoque furor ejus venit cum gloria, ut quem in humilitate contempsimus, in majestate timeamus* | carries Readings 2 and 3 (for the antiphon's sources; Jerome does not comment on the antiphon) |
| Thomas Aquinas on Isaiah 30 | listed by discover | — | not opened |

### 3.7 Liturgical commentators

The `formulary` query listed no locus on this Mass (section 1). A direct search
of the held commentators' tracked texts found four who expound the historical
Roman Mass of this Sunday, whose Introit (*Populus Sion*) and Communion
(*Ierusalem surge*) are the antiphons the 2002 Missal keeps; the Collect
(*Excita, Domine, corda nostra*), the Epistle (Romans 15) and the Gospel (Luke
21) they read are not this Mass's (owner findings 6 and 8). They are cited
only for the two antiphons.

| Witness | Locus and form read | What it says at the locus | Role |
| --- | --- | --- | --- |
| Honorius Augustodunensis, *Gemma animae* IV.100; *Sacramentarium* XCI | PL 172, tracked OCR, physical lines 57446–57476 and 63056–63066 | IV.100: the Second Sunday is the office of the prophets, through whom Christ's coming is announced; the first Sunday signified the calling of the Jews, this one the calling of the Gentiles, since the Introit sings *ad salvandas gentes*; in the Communion the prophetic order applauds the Church of the Gentiles, *Jerusalem, surge et sta*. *Sacramentarium* XCI: the old law announces the Lord's coming to the Jews, *Populus Sion* | supports (ecclesiastical writer) |
| Rupert of Deutz, *De divinis officiis* III.1, III.3 | PL 170, tracked OCR, physical lines 3688–3748, 3895–4024 | III.1: the Second and Third Sundays proclaim the second coming, the Second by the prophetic office *Populus Sion*. III.3: the Introit is the prophetic trumpet sounding for the people of Zion; the pilgrim people is a little child born in exile, crying for a father it has never seen; the glory of his voice to be heard is *Venite, benedicti Patris mei* (Matthew 25:34); the Communion bids the pilgrim Jerusalem rise and stand on the height, *terrena respuens et amans caelestia*, the words of the old postcommunion (owner finding 7) | supports (ecclesiastical writer) |
| William Durandus, *Rationale* VI, *De secunda Dominica Adventus* | 1612 Lyon printing, tracked OCR, physical lines 1183–1266 | The Introit concerns both comings, for he saves in both; the voice heard is that of the turtle-dove, and in the second coming *Venite, benedicti*; the Sunday's station is at the church called Jerusalem; the Communion from Baruch 4–5 is of both comings | supports (ecclesiastical writer) |
| Sicard of Cremona, *Mitrale* | PL 213, tracked OCR, physical lines 15184–15212 | The Introit as the mother's consolation of the child crying for its absent father, following Rupert | supports (ecclesiastical writer) |
| Berno of Reichenau | PL 142, tracked OCR | *Libellus* V (the formulary query's match) concerns another Collect; a tonary list names *Ant. Populus Sion* without comment | context; negative |

### 3.8 Communion antiphon — Baruch 5:5; 4:36

Discover listed Lapide and Hugh of Saint-Cher only, neither read. No Father
held in the library comments on Baruch 4–5. The liturgical commentators of
section 3.7 read the antiphon of both comings (Durandus), of the Church of the
Gentiles (Honorius) and of the pilgrim Church's rising from earthly things
(Rupert). Baruch 5:1–9 is the Year C first reading of this Sunday.

### 3.9 The orations, the Preface and the blessing

No Father comments on the orations. Their early witnesses are in owner
findings 6–7: the Collect revises the Old Gelasian *Festinantes* (II.lxxxiv),
the Prayer over the Offerings is the Gelasian and Gregorian secret *Placare*
with its words reordered, and the Prayer after Communion revises the
*Hadrianum*'s *Ad complendum* of this Sunday, whose petition *terrena
despicere et amare caelestia* the 2002 text changed to weighing earthly things
wisely and holding to heavenly ones. The Preface's two comings and the
blessing were not traced beyond the owner.

## 4. Named corpora not opened

- Bellarmine on Psalm 84:9–14 (held passages; not read).
- Cassiodorus on Psalm 84 (held; not read); Theodoret and Athanasius on the
  Psalms (Greek containers; not read).
- Bede on Luke 3:4–6, Cyril of Alexandria on Luke, the *Catena aurea* on Luke
  and on Matthew (held; not read). The Luke witnesses would bear on the
  acclamation only.
- Aquinas on Isaiah 30 (held in the same Parma volume; not read).
- Lapide, Hugh of Saint-Cher, Albert the Great, Denis the Carthusian, Walafrid
  Strabo on every passage: listed by discover, not held at the loci or held
  only in containers not read.
- Jerome's letter 57 to Pammachius (cited by the *Catena* on Mark 1:2) and his
  *Tractatus in Marci evangelium*: neither is held.
- Bernard of Clairvaux's and Leo the Great's Advent sermons: held works, not
  read; whether either comments on these passages was not checked.

## 5. Sources read outside the library, and retrievals

All were fetched on 30 November 2026 over verified TLS, whole, and hashed
before reading. The receipts are kept in the research stage's scratch
directory (`workers/research-0/dl/` of this run). The source-registration stage
re-hashed and measured each receipt on the same day and registered the
unregistered ones, as the last column now records; of these only the PL 93 OCR
is retained in the repository (the Nova Vulgata pages are restricted and the
PL 93 PDF is remote by size).

| Source | URL | Bytes | SHA-256 | Library relation |
| --- | --- | ---: | --- | --- |
| *Nova Vulgata*, *Liber Isaiae* | `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_isaiae_lt.html` | 204,149 | `9c9c78c4…` | byte-identical to the registered state `…liber-isaiae-9c9c78c4` |
| *Nova Vulgata*, *Liber Psalmorum* | `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_psalmorum_lt.html` | 269,126 | `e508ed1c…` | byte-identical to the registered state `…liber-psalmorum-e508ed1c` |
| *Nova Vulgata*, *Evangelium secundum Marcum* | `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-marcum_lt.html` | 82,944 | `46e2598df8ba282313f44a0ad5595a4003343c969009afc6e3d3adbbf643559d` | registered as `artifact.catholic-church.nova-vulgata.vatican-official-web.evangelium-secundum-marcum-46e2598d`; read at 1:1–15 |
| *Nova Vulgata*, *Evangelium secundum Lucam* | `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-lucam_lt.html` | 140,188 | `e87c89af0c1f224d1aae5e841c1c537b0285a85856ebe5a95dafbf42aff1b935` | registered as `artifact.catholic-church.nova-vulgata.vatican-official-web.evangelium-secundum-lucam-e87c89af`; read at 3:1–9 |
| *Nova Vulgata*, *Epistula II Petri* | `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_epist-ii-petri_lt.html` | 13,359 | `be026c110abbf20c140b817cd675dac62bd504ef0a30f4ab1515032f07c33350` | registered as `artifact.catholic-church.nova-vulgata.vatican-official-web.epistula-ii-petri-be026c11`; read whole |
| *Nova Vulgata*, *Liber Baruch* | `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_baruch_lt.html` | 31,177 | `b09e9ca67969827e4e3deabfed16fe815a6574044a6f66a12b63f45b7b5b079f` | registered as `artifact.catholic-church.nova-vulgata.vatican-official-web.liber-baruch-b09e9ca6`; read at 4:30–5:9 |
| Migne PL 93 (Internet Archive PDF) | `https://archive.org/download/patrologiaecur93mign/patrologiaecur93mign.pdf` | 88,817,013 | `40ec766e7ec0f590d17080cf77d1394e28eba1b1641a5a00452c857908df8a77` | registered (remote) as `artifact.jacques-paul-migne.patrologia-latina-volume-93.paris-1862.internet-archive-pdf-40ec766e`, with Bede's commentary as `segment.bede.in-epistolas-septem-catholicas.1862-migne-pl-93.pl93-columns-9-130`; Bede on 2 Peter 3, cols. 81–84, read on page images of PDF pp. 45–46 |
| Migne PL 93 (Internet Archive OCR) | `https://archive.org/download/patrologiaecur93mign/patrologiaecur93mign_djvu.txt` | 5,088,005 | `36b5deebb9113be1ff84c870e7ffac254bc0e1b19f9e5722a5a8d281c4f11aa0` | registered and retained as `artifact.jacques-paul-migne.patrologia-latina-volume-93.paris-1862.ia-djvu-ocr-36b5deeb`; used only to locate the columns |
| Migne PL 24 (Internet Archive PDF) | registered URL | 67,109,688 | `e55e8bd2…` | matches the registered remote artifact |
| Migne PL 26 (Internet Archive PDF) | registered URL | 63,426,233 | `0d889bd6…` | matches the registered remote artifact |
| Wilson, Old Gelasian (Internet Archive PDF) | registered URL | 13,625,474 | `006a38a3…` | matches the registered remote artifact |
| Wilson, Gregorian sacramentary (Internet Archive PDF) | `https://archive.org/download/gregoriansacrame00cath/gregoriansacrame00cath.pdf` | 28,655,931 | `96fd93c7…` | matches the registered remote artifact |

The context stage's unregistered states, re-hashed by this stage and relied on
by `propers/verified.md`, were handed to source registration, which registered
them as `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-11-30-page-for-2026-12-06.lectionary-5-7c08338f`
and `artifact.catholic-church.de-benedictionibus.2026-11-30-catholic-culture-1989-us-transcription.advent-wreath-html-86d3bcd2`
(both restricted, not retained): the readings
page for 6 December 2026 (`https://bible.usccb.org/bible/readings/120626.cfm`,
56,368 bytes, `7c08338fbf89d1a386eb29069b3d97bf88ad17f96ac4a703e6bceab49e2be736`)
and the *Book of Blessings* transcription (58,055 bytes,
`86d3bcd2e72fd63752044081ef09ec4d921ecec7860ff780ccee8628c55c077f`), whose
receipts are in the context stage's scratch directory.

## 6. Negative results and their limits

- **Liturgical commentators on this Mass as reformed.** None; the four found
  expound the historical Roman formulary and are used for the two antiphons
  only (section 3.7).
- **Baruch.** No Father held comments on Baruch 4:36–5:5 (section 3.8).
- **Bede on 2 Peter 3:11–12.** No separate comment; the reading of *properantes*
  rests on the text alone (`propers/verified.md` finding 3).
- **Ambrose on Luke 3:5–6.** No comment (section 3.5).
- **English of Bede on the catholic epistles.** The library holds none.
  Bounded Internet Archive searches at source registration ('bede catholic
  epistles', 'beda epistolas catholicas', 'bede commentary seven catholic
  epistles hurst', and title searches for 'catholic epistles', 'seven catholic
  epistles', 'epistolas catholicas' and 'commentary on the seven catholic
  epistles') found no translation; no other catalogue was searched, and
  nothing is asserted about any modern translation's rights.
- **Aquinas on Psalm 84.** His *Super Psalmos* does not reach it.
- **Prayer after Communion.** No reason for the 2002 revision was searched for
  or asserted (owner finding 7).
- **No Father read here comments on this Mass.** Every author is credited only
  with what he says of his own passage.

## 7. Material disagreement and complementary difference

- **All flesh shall see the salvation of God (Isaiah 40:5; Luke 3:6).** Jerome,
  expounding the Septuagint and Gospel wording *salutare Dei* (his
  Hebrew-based lemma, like the *Nova Vulgata*'s first reading, lacks it;
  `propers/verified.md` finding 1), hears it fulfilled when the Lord was
  baptized in the Jordan and his salvation preached in the desert of the
  Gentiles; Gregory (20.7) says it cannot be
  fulfilled in this life, since not every man saw Christ, and sets it at the
  last judgment. Aquinas gives both, the Son visible to all or the day of
  judgment. A real difference about the time of the seeing. Reading 2 follows
  Jerome, Reading 3 Gregory, and `interpretations.md` says so.
- **Mark 1:2, *in Isaia propheta*.** Jerome supposes copyists' error or a
  composite of testimonies, and reports most Greek copies as reading "in the
  prophets"; Bede finds Malachi's sense in Isaiah and applies Augustine's
  Spirit-ruled memory. Different answers to one textual difficulty; the
  studies present both and need not choose.
- **2 Peter 3:10, *invenientur* or *exurentur*.** The Lectionary's Latin and
  its English have the works *found*; Augustine and Bede read the Clementine
  type, *burned up*, and their readings of the conflagration rest on it. The
  studies must say that the Fathers read the other text.
- **Isaiah 40:2, *dimissa*, *solutum* or *expiata*.** Jerome distinguishes
  sins remitted (his Hebrew-based *dimissa*) from sins loosed through
  punishment (the Septuagint's *solutum*); the Lectionary's Latin has
  *expiata* and its English "expiated" (`propers/verified.md` finding 1). The
  studies present the distinction as Jerome's reasoning on his own two texts,
  not as a reading of the sung word.
- **Isaiah 40:9, the herald.** Jerome reads the herald as the apostles going
  up to preach to Zion (the Greek ambiguity allows either); Aquinas as one with
  the office of preaching; the United States text makes Zion the herald.
  Complementary.
- **Bede's sources.** Bede's comments on Mark 1:3–4 are Gregory's and those on
  1:2 (the angel) and 1:6 Jerome's (section 3.1). Each is credited to its author,
  with Bede named as the one who carried it to Mark; he is cited in his own
  right only for what no checked source supplies.
- **Jerome on Hezekiah and on the Jews of his day.** His blame of Hezekiah and
  his remarks on the Jewish reading of Isaiah 30:19 are not adopted; the
  studies have no need to repeat them, and the profiles' rule on presenting
  other peoples applies.

## 8. Chronology

### 8.1 Inputs and answers

`research/chronology-inputs.toml` was written from this leaf's verified
citations; Missal elements are owned by the shared owner, Lectionary elements by
this leaf. `tools/tpt proper-chronology record --write` and `annotations
--presentation orientation-v3 --write` generated `chronology.toml`,
`chronology-annotations.tex` and `chronology-table.tex`, and were run again
after the last edit to the leaf audit, the owner, the manifest and the inputs,
so that their fingerprints are current. Inspected answers:

| Element | Answer (display) | Inspection |
| --- | --- | --- |
| Entrance antiphon (Isaiah 30:19, 30; 29) | Traditional attribution: Isaias, B.C. 740–701; v. 30 described as the Lord's voice against Assyria | The row's Assyria context agrees with the Isaian setting the owner records (finding 5) |
| First reading | Traditional attribution of Isaiah 40; prophecy given c. 538 B.C. (the composition row of chapters 40–55) | Two answers about two things, attribution and composition, not two dates for one thing |
| Responsorial psalm (Psalm 84) | v. 8 setting: Jacob's people ask for restoration; vv. 9–14 setting unresolved; Korahite composition | No witness read dates the psalm's occasion; Augustine's reading of it of Christ is not a date; unresolved is preserved |
| Second reading | Composition of 2 Peter, A.D. 63–65 | — |
| Alleluia verse | Composition of Luke | The element is keyed `acclamation`; the table gives it **no narrated-event row**, as required |
| Gospel | Narrated event: "Mark's opening; John preaches and baptizes in the desert by the Jordan", date unresolved; composition of Mark, A.D. 38–70 | The corpus had no narrated event for Mark 1:4–8. This stage added one (8.2) |
| Communion antiphon (Baruch 5:5; 4:36) | Final formation of Baruch | — |
| Collect, Prayer over the Offerings, Preface, Prayer after Communion, solemn blessing | No Scripture; no date | Reasons recorded in the input |

`tools/tpt scripture-chronology validate` and `check` pass after the corpus
change.

### 8.2 The corpus event added, and why it holds no date

The shared corpus had events for John's birth and for the Baptism of Jesus
but none for John's preaching and baptizing, which Mark 1:4–8 narrates. This
stage added:

- `src/sources/chronology/events.yaml`: `life-of-christ.preaching-of-john-the-baptist`,
  "John the Baptist preaches and baptizes in the desert by the Jordan", with
  **no claim**. Its note records why: Mark narrates the preaching without a
  year; Luke 3:1–3 dates the word's coming to John by the fifteenth year of
  Tiberius, which Maas ("Jesus Christ", *Catholic Encyclopedia* vol. 8) gives
  as A.U.C. 782 by the sole reign or 778 by the associate reign; the corpus
  converts A.U.C. only through a derivation, and its Baptism ruling treats the
  associate reckoning as reported and excluded. A dated claim would therefore
  require a new derivation and a ruling that is not this leaf's to make.
- `src/sources/chronology/bindings.yaml`: a narrated-event binding of Mark
  1:4–8 to that event, sourced to the Douay–Rheims verses; vv. 1–3 (title and
  citation) are not bound, and v. 9 belongs to the Baptism.
- `src/sources/chronology/orientation.yaml`: a context over Mark 1:1–8, "Mark's
  opening; John preaches and baptizes in the desert by the Jordan", sourced to
  the Douay–Rheims, which supplies the row's label.

### 8.3 Planned place and numbering

- The Gospel row's place, the desert by the Jordan, is the corpus's, sourced
  from Mark 1:4–5.
- The psalm prints in Hebrew numbering with the Vulgate number beside it; in
  Psalm 85 (84) the verse numbers agree.
- Isaiah, 2 Peter, Luke, Mark and Baruch are numbered alike in the Lectionary,
  the Clementine and the Douay–Rheims at these loci.

## 9. Rights

The approved United States English of the Lectionary, the psalm response and
the Missal is not reproduced anywhere in this research; the readings page is
described. The Latin typical texts and the *Nova Vulgata* are quoted only in
short phrases needed for the findings. Translators' English (Salmond, the
Oxford *Catena*) is relied on for the argument, not quoted at length. Migne,
Wilson (1894, 1915), the Parma Aquinas, CSEL 40 and the Douay–Rheims
(Challoner) are public domain in the United States.

## 10. Unresolved leads

- Bellarmine on Psalm 84:9–14; Cassiodorus on Psalm 84.
- Bede on Luke 3:4–6; the *Catena aurea* on Mark 1:1 and on Luke 3.
- Jerome's letter 57 on Mark 1:2.
- The manuscript behind Wilson's chant note b (owner finding 8) and a Graduale
  collation of the two antiphons.
- The Preface's and the blessing's antecedents.
- The printed United States Lectionary and altar book.

## 11. Source registration

The source-registration stage of this run (iteration 0, 30 November 2026)
re-hashed every receipt named in section 5 against the bytes, checked the
library's aliases and container holdings, and registered:

- the four *Nova Vulgata* states (Mark, Luke, 2 Peter, Baruch) as restricted
  web-page artifacts of the existing Vatican edition;
- the readings page for 6 December 2026 (a new dated edition of the USCCB daily
  readings) and the *Book of Blessings* transcription state of 30 November (a
  new dated edition beside the states of 23 and 26 November);
- Migne PL 93 as a new container work and 1862 edition, its PDF (remote by
  size) and its OCR (tracked), entered in the containment inventory; Bede's
  *In epistolas septem catholicas* as a new work and edition, with the segment
  `pl93-columns-9-130` (PDF pp. 9–69); and
- Jerome's *Commentarii in Isaiam* in PL 24 as a new edition with the segment
  `pl24-columns-17-704` (PDF pp. 13–356), so that the Isaiah reading carries
  Jerome's work identity as the PL 26 segment does for his *Matthew*.

It also read Gregory's Homilies VII and XX whole in the tracked Latin and
registered them as verified passages (`7.1-4-john-1`, `20.1-14-luke-3`) with
Catena edges John 1:20–27 and Luke 3:1–11; binding 43's loci now name the two
whole homilies. The new sources are bindings 68–77 of
`research/source-bindings.toml`, and `research/source-dispositions.toml` gives
each binding's reusable disposition: the Gregory, Augustine (Psalm 84) and
*Catena aurea* (Mark 1:2–8) passages are admitted; the other read commentary is
deferred with its Scripture extents and missing criteria. None of the reception
witnesses was collated against a modern critical edition; the bindings remain
`inspected`.

The same stage's iteration 1 (30 November 2026) reconciled the records with
the research stage's iteration 1. Nothing was acquired or newly registered,
and no binding was added. It re-hashed the PL 24 PDF (`e55e8bd2…`), the PL 93
PDF and OCR, and the tracked Augustine and Ambrose texts. It re-read Ambrose
II.68 (*plerique sancto Joanni typum Legis imponunt*), Augustine 84.16 (the
lemma *praeibit*) and Jerome at PL 24 cols. 415–416, on a page image it
rendered itself. It then corrected the contexts of bindings 39 (Jerome on
Isaiah), 41 (Aquinas on Isaiah), 46 (Augustine on Psalm 84) and 54 (Ambrose)
to what was re-read and to the interpretations that use them, and re-pinned
those four rows in `source-dispositions.toml`. The disposition reasons now
name the formulary element a witness bears on ("the first reading") separately
from the interpretation that uses it ("interpretation 3"). Four reasons had
written "Reading 1" or "Reading 2" for a Lectionary reading, which could be
taken for one of this record's interpretations. Jerome on Isaiah is used in all
three interpretations, and Bede on 2 Peter is used chiefly in the third. No
disposition changed.
