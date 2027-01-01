# Research scope: Octava de la Natividad del Señor (1962, es-US)

Written 31 December 2026 by the research stage (iteration 0) of proper-study run `f3b01cd6d389e679`, by Claude
(Claude Opus 5.6, `claude-opus-5-6`, Claude Code harness). The sources read here are bound in
research/source-bindings.toml. The source-registration stage (iteration 0) of the same run, the same day, registered the
files that the library did not hold and the passages that this record had asked for, and corrected it where a page said
otherwise. Section 11 tells what it did. A second research stage (iteration 1), the same day,
answered the review of this record; section 11.1 tells what it changed. A second source-registration stage (iteration 1),
the same day, made the passages that were still wanting and read the authors again; section 11.2 tells what it did. It then
compared the record, author by author, with the counterpart's research; section 11.3 tells what that added.

## 1. What was done

- The appointed texts were read on page images (propers/verified.md) and compared with the Clementine Vulgate, the
  Greek, the Hebrew and Torres Amat (section 3).
- Each appointed passage was read in its whole unit, in the Clementine and in Torres Amat, with the Greek or the Hebrew
  beside them (section 3.1).
- For the seven appointed loci the output of `tools/commentary-work-index discover` was read, and
  `commentary-work-index formulary` was run on this Mass (exit 0).
- The library's index of passage loci (`src/sources/commentary/fragment-loci/`) was compared by script with
  source-bindings.toml. Section 13.1 gives every entry its place. This covers the passages already joined to one of
  these verses and says nothing of texts held without such a join.
- The commentators bound here who treat Psalm 88 beyond the two verses sung, and those who say who the child of Isaiah 9
  is, were read for those questions (interpretations.md, reading 2).
- For that reason the openly licensed Spanish texts of the library (Sabbatismus) were also searched by script, for the
  words «gran consejo» and «magno consejo» and for printed references to these verses. This gave Irenaeus, Hilary, Peter
  Chrysologus and one more sermon of Bernard, which the index does not join to them (sections 5 and 13.2).
- The English counterpart's `scope.md`, `interpretations.md`, `context.md` and `propers/verified.md` served as a map of
  leads. A lead kept here was read again at its source (section 10).
- After interpretations.md was drafted, its sentences about an author were tested against his text. Those that said too
  much were corrected. The files opened again for this are those of Ambrose on Luke, Bede, Cyril, Bernard, Jerome, Leo,
  Augustine on the psalms, Aquinas, Chrysostom on Titus, Philippians and Hebrews, Theophylact, Theodoret, Cassiodorus,
  Eusebius, Severian, Sicard, Durandus and Cornelius. Hilary *On the Trinity*, Gregory of Nyssa, Athanasius, Bellarmine
  and Luis de León were read once then, and again on their pages when the passages were made.
- Not opened: any GPT or Gemini guide of this Mass, any production or review record of it, and the counterpart's prose.

## 2. The texts

The Latin of the twelve elements, its provenance, rubrics and rights are in propers/verified.md. research/context.md
settles what is said on Friday 1 January 2027. The orations, the Secret, the Preface and the *Communicantes* have no
scriptural locus.

Four chants belong also to the third Mass of Christmas, and the Epistle to the first. A witness who explains one of them
for Christmas is not a witness for this day, and interpretations.md says for which feast each one writes.

## 3. The Missal's words and the biblical texts

Numbering: Ps 88 and 97 of the Vulgate and the Greek are 89 and 98 in the Hebrew, with the same verse numbers here. Is
9:6 is 9:5 in the Hebrew. No appointed verse is missing in Torres Amat.

| Verse | Missal | Clementine | Greek and Hebrew | Torres Amat | What it changes |
| --- | --- | --- | --- | --- | --- |
| Is 9:6, Introit | *Puer natus est nobis … cuius imperium super humerum eius: et vocabitur nomen eius, magni consilii Angelus* | *Parvulus enim natus est nobis … et factus est principatus super humerum ejus*, then *Admirabilis, Consiliarius, Deus, Fortis, Pater futuri sæculi, Princeps pacis* | Swete: *Μεγάλης βουλῆς ἄγγελος*, and no list of names; his notes give copies that add them. Hebrew: names, no angel | «un PARVULITO», «el principado», the list of names; «*ó la divisa del rey*» is his addition | The title sung is not in the Spanish Bible |
| Sal 97:1-4 | v. 2 *ante conspectum*; v. 3 *omnes fines terræ* | *in conspectu*; *omnes termini terræ* | Greek *ἐναντίον τῶν ἐθνῶν*, *πάντα τὰ πέρατα τῆς γῆς*. Hebrew vv. 2-3: the noun *yeshuah* | *salutare* is «su Salvador» in v. 2 and «la salvacion que nuestro Dios nos ha enviado» in v. 3; «*de sus promesas*» and «*pues*» are additions | One Latin word is two in Spanish |
| Sal 88:12, 15 | *orbem terrarum*; stops at *sedis tuæ* | *orbem terræ*; goes on, *misericordia et veritas præcedent faciem tuam* | Greek *ἑτοιμασία*, preparation; Hebrew *mekhon*, foundation | no additions | Preparation, or foundation, of the throne |
| Tit 2:11-15 | begins *Apparuit gratia Dei*; stops at *exhortare* and adds *in Christo Iesu Domino nostro* | *Apparuit enim*; v. 15 goes on, *et argue cum omni imperio. Nemo te contemnat* | *ἐπεφάνη* (v. 11) and *ἐπιφάνειαν* (v. 13); *λαὸν περιούσιον* (v. 14) | «ha iluminado» (v. 11), «la venida gloriosa» (v. 13); «*Pórtate de manera que*» stands beyond the Missal's close | No one word for both appearings in Latin or Spanish |
| Hb 1:1-2, Alleluia | *Multifarie olim* | *Multifariam, multisque modis olim* | *Πολυμερῶς καὶ πολυτρόπως* | both adverbs; stop at «por medio de su Hijo» | none |
| Lc 2:21 | *Postquam … puer* | *Et postquam* | Nestle has "him", not "the child" | «circuncidado el niño»; leaves out *in utero* | none |

**Torres Amat, settled by grammar.** In Titus 2:11 his subject is grace and his verb takes "all men" as object: grace
has given light to all. The Greek has "bringing salvation to all men", with *σωτήριος* as predicate, and says that it
appeared. At 3:4 he has «ha manifestado su benignidad» for the same Greek verb. In Ps 88:15 his verse is a statement
about the throne and not a wish, as the Latin is.

**Italics.** They were read on the scans. For the four leaves of volume AI158 the reading was made on the original
JPEG 2000 files, because the JPEG that the service sends was blurred. Ps 88:12 and 15 (leaf 51) have no italics. Is 9:6
had a row in a collation table of the library, which agrees with the reading made here. Ps 97 and Heb 1 have rows in the
table made for the Spanish guide to the third Mass of Christmas. Ps 88:12 and 15, Lk 2:21 and Tit 2:11-15 had none; they
have them now, in the table `scan-collation-e214cebd`. The transcription agrees with the print in all of them, and no two
tables have the same verse of this Mass.

### 3.1 The units, read whole

Read on 31 December 2026 in the Clementine and in Torres Amat: Is 7:1-9:21; Ps 88; Ps 97; Lk 1:26-38 and 2:1-40; the
letter to Titus; Heb 1; Gen 17. Lk 1:13 and 1:57-66, and Isaiah 7:17-25 and 9:9-21, were read in the Clementine only.
The Greek was read for Is 7:13-16 and 9:1-7, Ps 88 (the file used has no v. 48), Ps 97:1-4, Gen 17:1-14 and the New
Testament units. The Hebrew was read for Is 8:23-9:6, the verses of Ps 88 named below, Ps 97:1-4 and Gen 17:14. Is
10:20-22 was opened for one name of God.

| Passage | Its place in the unit | What this supports | What it limits |
| --- | --- | --- | --- |
| Is 9:6 | Syria and Israel attack Ahaz of Judah, and Assyria will flood the land (7:1-2; 8:7-8). After the darkness (8:22) a light, a broken yoke, a child, and the throne of David made firm in judgment and justice (9:2-7). Then judgment on Israel (9:8-21) | Reading 2: names greater than a king; a throne that the angel promises again in Lk 1:32. Reading 3: a light already seen, a peace without end | The first hearers were Judah in that war. The Hebrew says that the child has been born and that "he called" his name. So the study states the question whether a prince was meant (reading 2, no. 1) |
| Ps 88:12, 15 | God's mercy, truth and oath to David (vv. 2-5); praise of the Creator (6-19), where our verses stand; the oracle on David, his seed and his throne for ever (20-38); the lament, with the anointed rejected and the throne on the ground (39-52); a blessing that closes the third book of the psalms (53) | Reading 2: one Hebrew root, *kwn*, holds together the oath, God's throne and David's (vv. 3, 5, 15, 22, 38) and stands also in Is 9:7. Reading 3: "how long?" and "where are your mercies of old?" (47, 50) are the words of people who wait | The psalm is not all praise. The half-verse left out, *misericordia et veritas*, is the psalm's leading pair (2-3, 25, 29, 34, 50). No reading uses these two verses as if the king of the psalm were at peace |
| Ps 97:1, 2-4 | The whole psalm is praise: God has saved and has remembered his mercy to Israel (1-3), all the earth sings (4-8), he comes to judge (9) | Readings 1 and 2: salvation shown to the nations. Reading 3: past deeds and a coming judgment in one psalm | Verse 3 begins with mercy to the house of Israel; the Mass does not sing that half. "The nations" are not set against Israel |
| Lk 2:21 | It stands between the shepherds (2:8-20) and the presentation (2:22-40). It and v. 22 both open with days that are fulfilled. The angel had given the name and, with it, the throne of David and a reign without end (1:31-33). John was circumcised and named in the same way (1:59-63) | Reading 1: the child under the law (2:22-24, 27, 39). Reading 2: the name, David's city and "Saviour, who is Christ the Lord" (2:4, 11). Simeon sees God's salvation before all peoples (2:30-32) | Luke gives the rite no meaning beyond the law and the name. He mentions no blood and no cleansing in 2:21; the sacrifice in 2:22-24 belongs to the next scene. Simeon joins the light of the nations to the glory of Israel, and foretells a sign that will be contradicted (2:34) |
| Gen 17 | Behind the Gospel. Abram, ninety-nine, receives a covenant for ever, a new name and a promise of many nations (1-8); then the sign (9-14); then Isaac's name before he is conceived (15-21); then all the men of the house are circumcised (22-27) | Reading 1: eighth day, sign, covenant. Reading 2: a rite and a name given together, as in Bernard | It gives no reason for the eighth day and speaks of breaking the covenant, not of sin washed away (17:14). The house includes foreigners bought with money (12-13, 27) |
| Tit 2:11-15 | Titus is to set Crete in order (1:5-16). Counsel for old men and women, the young and slaves (2:1-10); our passage is the reason (*enim*); then conduct towards all, and God's kindness that *appeared*, not for our works, through the bath of new birth (3:1-8) | Reading 3: "all men" are first people of every rank; hope of eternal life opens the letter and closes its argument (1:2; 3:7). Reading 1: the cleansing comes by mercy and baptism | *Apparuit* returns at 3:4 of the first coming, so the letter speaks of an appearing three times, not twice. "Those of the circumcision" (1:10) are opponents inside the community and are not to be read into reading 1. *Argue* (2:15), which the Mass leaves out, belongs to Titus's task (1:13) |
| Heb 1:1-2 | One sentence runs from the prophets to the Son, who made the cleansing of sins and sat down on high (1-4); then seven quotations show him above the angels (5-14) | Reading 2: a Son and no angel. "I will be to him a father", "firstborn", "thy throne", "thou hast founded the earth" (1:5, 6, 8, 10) speak like Ps 88:27-28, 30 and 12. Reading 1: 1:3 | The chant stops before the cleansing and before the angels. Those likenesses with Ps 88 are observations of ours, except where Theodoret joins the two texts |

**Not read:** the chapters of Isaiah after 9:21, but for the verses named; the rest of Luke and Hebrews.

## 4. Reception, element by element

What each author says is in interpretations.md. The first table has one row for each distinct passage. "La", "Gr" and
"Es" tell the language read: Latin, Greek, published Spanish. The carrying authors are in bold. "Later" begins with the
eleventh century.

For every row the same places were searched: `commentary-work-index discover` for the verse; the index of loci (13.1);
the open Spanish texts, by pattern (13.2); the Catechism and the *Enchiridion* (13).

| Passage and its elements | Ancient | Later | Negative results |
| --- | --- | --- | --- |
| **Is 9:6.** Introit | Justin, *Dialogus* 76.3 (Gr); **Irenaeus** III.16.3 (Es); **Ambrose**, *In Lucam* II.55, *De fide* III.7.53 and III.8, *De patriarchis* 31 and *De Abraham* I.77 (La); **Jerome**, *In Isaiam* III (Es, La); **Augustine**, *In Iohannem* 24.7 (La); **Chrysostom**, *In Ioannem* 15 and 81, *In Philippenses* 6 (Gr); Cyril of Alexandria, *In Isaiam* I.5 (Gr); Hilary, *De Trinitate* IV.23-24 (La); Gregory of Nyssa, *Contra Eunomium* XI (Gr); Gregory of Nazianzus, *Oratio* 38.2 (Gr); Leo 59.4 (Es); the commentary under Basil's name, 226 (Gr); Severian (Gr); Eusebius, *In Isaiam* and *Eclogae* (Gr); Theodoret, at Ps 88 (Gr); Cassian II.3 (La) | **Bernard**, *In Circumcisione* I-II, *In Epiphania* I.4 (Es), *Super Missus est* III.14 (La); **Aquinas**, III, q. 37, a. 2, and *Super Isaiam* 9 (La); Berno (La); Cornelius (La); Luis de León (Es); Pius XI (La) | No commentary on Isaiah by Theodoret and no Jewish commentary on Isaiah is held (13). No Father was found who explains the Introit as a chant of this day; Guéranger and Schuster do (7) |
| **Ps 97:1.** Introit verse | **Augustine** 97.1, Cassiodorus, the homily given to Jerome (La); Hilary on Ps 143 (Es); Theodoret, Eusebius, Hesychius, the *Expositiones* (Gr) | **Bellarmine**, argument and v. 1 (La) | Thin after the Fathers: one author. Jerome's short notes say only that the psalm has no title |
| **Ps 97:2-4.** Gradual (vv. 3-4, 2), Communion (v. 3) | **Irenaeus** III.10.2 (Es); **Augustine** 97.2-4, Cassiodorus, the homily given to Jerome (La); Hilary on Ps 143, Leo 29.3 and 33.5 (Es); Theodoret, Eusebius, Hesychius, the *Expositiones* (Gr) | **Albert**, *In Lucam* 2:21 (La); **Bellarmine**, argument and vv. 2-3 (La) | No Father or Doctor read here speaks of v. 3 as sung at Communion; Guéranger does (7) |
| **Ps 88:12, 15.** Offertory | **Augustine** 88 I.12 and I.15, and I.3, II.6, II.8 on the whole (La); Jerome's short note on the psalm, which passes over these two verses (La); Cassiodorus (La); Peter Chrysologus 49, on v. 12 (Es); Theodoret, Eusebius, the *Expositiones* (Gr) | **Bernard**, *In Adventu* III.4, on v. 15 (Es); **Bellarmine** (La); Lyra, argument (La) | Hesychius has nothing on either verse, and the *Expositiones* nothing on v. 15. No Father or Doctor read here speaks of the Offertory; Guéranger does (7) |
| **Lk 2:21.** Gospel | **Ambrose** II.55-57 (La), *De Abraham*; **Augustine**, on Galatians 30, and *In Iohannem* 30, on the rite (La); **Hilary**, Ps 118, prologue (Es); **Cyril of Alexandria** (Gr); **Bede**, *Homiliae* I.10 and *In Lucam* (La); Athanasius, *Ad Epictetum* 5 (Gr); Leo 22.4 (Es); Ambrosiaster, *Quaestio* 50 (La); a scholium of the Codex Zacynthius (Gr) | **Bernard**, *In Circumcisione* I-III (Es, La); **Albert** (La); **Aquinas**, III, q. 37 (La); Bonaventure (La); Theophylact (Gr); Cornelius (La); Sicard, Durandus (La) | The best attested. Origen was read and is not used |
| **Tit 2:11-15.** Epistle | **Chrysostom**, *In Titum* 5 (Gr); **Cyril of Jerusalem** XV.1-2 (Gr); **Augustine**, *In Iohannem* 17 (La); Jerome, *In Titum* (Es, La); Ambrosiaster (La); Hilary on Ps 62 (Es); Cassian II.4 (La) | **Bernard**, *In Nativitate* IV.3 (Es); **Aquinas**, *Super Titum* 2, lect. 3 (La); Theophylact (Gr); Cornelius (La) | Theodoret's comment on these verses is not held as a passage. No Father or Doctor read here speaks of this day; Guéranger does (7) |
| **Heb 1:1-2.** Alleluia | **Chrysostom**, *In Hebraeos* 1, *In Ioannem* 15 (Gr); Athanasius, *Contra Arianos* I.55 (Gr); Theodoret, preface to Hebrews (Gr) | **Aquinas**, *Super Hebraeos* 1, lect. 1 (La); Theophylact (Gr) | The thinnest of the readings. No one read here explains the chant's own form, *Multifarie olim* |
| **No scriptural locus.** Collect, Secret, Preface, *Communicantes*, Postcommunion | — | — | No exposition by a Father was found in the places of section 13. Leo and Bernard throw light on words of theirs |

Read on these verses, and nothing in interpretations.md rests on them: Eusebius *In Isaiam*, the Codex Zacynthius (which
repeats Cyril), Hesychius, Cornelius on the single names of Is 9:6, Ambrose *De Abraham* I.77, Albert on the eight
circumcisions of Scripture, and the prefaces and notes of Theodoret on Ps 88:1-19 and on Hebrews. Section 11.3 says why.

**Joins that an author makes himself between two texts of this Mass.** The texts bound here were searched by script for a
reference to a second passage of the Mass, and the hits read. None of these authors is speaking of this Mass.

- *Introit and Gospel:* Ambrose II.55; Bede, the Introit's words and the name; Bernard, Isaiah's names and Jesus,
  the child born to us and the circumcised one (II.3), and the Introit's title and the name given to us; Albert, *Parvulus
  natus est nobis* and the days fulfilled; Aquinas III, q. 37, a. 2. Irenaeus, Cornelius and Aquinas (*Super
  Isaiam*) join Isaiah 9 to the angel's words in Lk 1.
- *Introit and Alleluia:* Chrysostom, *In Ioannem* 15; Bernard, *In Epiphania* I. *Introit and Epistle:* Chrysostom, *In
  Philippenses* 6.
- *Introit, with its title, and the Offertory's psalm:* Theodoret, on Ps 88:29-30, who adds Hebrews 1; Bellarmine, on Ps
  88:4-5, by Is 9:7.
- *Gospel and Gradual:* Albert, on the name. Augustine, Cassiodorus and the *Expositiones* explain Ps 97:2 by Simeon's
  words, Lk 2:30, nine verses after our Gospel.
- *Introit's oracle and Gradual:* Leo 29.3, Ps 97:2 with Is 9:2.
- *Epistle and Communion:* Aquinas, Tit 2:11 and "all the ends of the earth", which he takes from Is 52:10.

## 5. Spanish for the Fathers

**Openly usable.** The Sabbatismus editions (Irenaeus, Hilary on the psalms, Jerome, Peter Chrysologus, Leo, Bernard)
are under CC BY-SA 4.0 and may be quoted with their credit and licence. One is not quoted where it would mislead: at
Titus 2:11 its Jerome prints «ha aparecido» for *illuxit*.

**Seen in the library, not usable for quotation.** Their records say `restricted`: Augustine on the psalms and on John;
Aquinas, *Summa*, *Super Titum* and *Super Hebraeos*; Chrysostom on Hebrews, John and Philippians; Cyril of Jerusalem;
Ambrose on Luke; Ambrosiaster, *Quaestiones*, a sample; the Catechism. Their records leave the rights open, or the text
is a remote page: Bede on Luke, Cassiodorus, the *Catena*, two selections of Cyril, Athanasius to Epictetus. Of
Chrysostom on Titus and Ambrosiaster on Titus the library has the notice of a Spanish edition and not the text of these
verses.

**Not used from Vilariño:** he is bound for the title of the day and for what research/context.md tells of his page.

**Not seen by name in the library:** a Spanish edition of Ambrose, *De fide*; Hilary, *De Trinitate*; Bede's homilies;
Gregory of Nyssa, *Contra Eunomium*; Jerome, *Tractatus*; Athanasius, *Contra Arianos*; Bellarmine on the psalms. A
search by name does not prove that none exists.

Where no Spanish that may be printed was found, research/renderings.toml has our own from the Latin or Greek, to be
labelled «traducción propia». There are 30 such rows: Ambrose on Luke (2) and *De fide* (1); Bede's homily (4) and
commentary (1); Cyril of Alexandria on Luke (2) and Isaiah (1); Chrysostom on John (2) and Titus (1); Cyril of Jerusalem
(1); Augustine on the psalms (4) and John (1); Jerome, *Tractatus* (2); Cassian (1); Aquinas, *Summa* (3), *Super Titum*
(1) and *Super Isaiam* (1); Bellarmine (2). The other 49 rows are published Spanish (37) and Torres Amat (12). No
rendering was made from English. The row of Cyril on Isaiah rests on the page of Migne. Vilariño's Spanish of 1923 is
registered for the Collect, the Secret, the Postcommunion and the Preface, and research/context.md says how he may be
quoted: as a credited witness of 1923, never as a prayer to be said. This stage quotes nothing from him, and asks for no
registration of his chants or readings, because Torres Amat is the study's Spanish Scripture.

**Sources in English.** No statement rests on one. Those that were opened are bound as checked and not used (section
13.1). Athanasius, *Contra Arianos* I.55, was first read in English and then in Greek on
the page, which bears out what is said of it. The other English texts of the index have an original, or a published
Spanish, that was used instead (section 13.1).

## 6. Standing of the witnesses

From `src/sources/inventories/author-standing-v1.toml`.

- **Fathers:** Irenaeus, Ambrose, Augustine, Jerome, Leo, Athanasius, Hilary, Peter Chrysologus, Gregory of Nyssa, John
  Chrysostom, Cyril of Alexandria, Cyril of Jerusalem, Bede, Gregory of Nazianzus. Justin is a Father too, and supports.
  So is Ephrem, who was checked and is not used.
- **Doctors:** Bernard, Albert, Bonaventure, Aquinas, Bellarmine.
- **Blessed:** Schuster. **Servant of God:** Guéranger.
- **Ecclesiastical writers; they support:** Cassiodorus, Ambrosiaster, Severian, Eusebius of Caesarea, Theophylact,
  Berno, Bernold, Sicard, John Beleth, Durandus, Lyra, Luis de León, Cornelius a Lapide, Hesychius.
- **Theodoret:** ecclesiastical writer. The Second Council of Constantinople (553) condemned his writings against Cyril
  and the Council of Ephesus. He supports only.
- **Origen and Didymus:** censured in the register. Both were read on these verses, and nothing is taken from them.
- **John Cassian:** saint by ancient cultus; the row was added on 31 December 2026. Two censures touch him: a decree
  ascribed to Gelasius calls his work apocryphal, and the Second Council of Orange (529) condemned the teaching on the
  beginning of faith that his *Conferences* uphold, without naming him. Neither concerns the books on the Incarnation. He
  supports, never carries, and is not cited on grace or free will.

The *Expositiones in Psalmos* are printed under Athanasius's name, the commentary on Isaiah under Basil's, and the homily
on Psalm 97 under Jerome's, to whom its editor Morin gave it. The authorship of each is disputed. They are named in that
way, and none of them carries a reading.

## 7. The commentators on this Mass

Six commentators describe a Mass for this day. The table sets their Mass beside that of 1962.

| Commentator and his own heading | Agrees with 1962 | Differs, or is silent |
| --- | --- | --- |
| **Bernold**, *Micrologus* XXXIX, *De octava Domini* | Collect *Deus, qui salutis æternæ*; station at a church of St Mary | Introit *Vultum tuum*, "and not *Puer natus est*"; Alleluia *Post partum virgo* |
| **Sicard**, *Mitrale* V.7, *De octava Domini* | Second Mass, of the Son: Introit *Puer natus est nobis*. Gospel *Postquam consummati sunt*, for both Masses | First Mass, of the Mother: *Vultum tuum*. He ties the Collect *Deus, qui salutis æternæ* to the Mother's Mass |
| **John Beleth**, *Summa* LXXI, *De Circumcisione* | Second Mass, of the octave: Introit *Puer natus est nobis*. Gospel *Postquam impleti sunt dies octo* | First Mass, of the Virgin: *Vultum tuum*. Two things meet on the day, he says: her who bore, and him who was born |
| **Durandus**, *Rationale* VI.15, *De festo circuncisionis* | Second Mass, of the Son: Introit *Puer natus est nobis*; Alleluia *Multifarie*; Gospel *Postquam consummati sunt*; station at St Mary across the Tiber, though some, he says, wrote the Lateran | Epistle *Apparuit benignitas* (Tit 3). Other churches have the Introit *Dum medium silentium*. First Mass, of the Virgin: *Vultum tuum*, Communion *Simile est regnum* |
| **Guéranger**, *La Circoncision de Notre-Seigneur et l'Octave de Noël* | Introit, Collect, Epistle, Gradual, Alleluia, Gospel, Offertory, Secret, Communion, Postcommunion, and the station | The title. The Preface and the *Communicantes* are not among the texts that he gives here |
| **Schuster**, *Ottava del Signore* | Introit, Collect, Epistle, Alleluia, Gospel, Offertory, Secret, Communion, Postcommunion, and the station | He gives the psalmody after the Epistle as that of the night Mass; the Missal's Gradual is that of the third Mass. He thinks the Alleluia probably out of place. The Gospel once went on through Lk 2:22-32 |

So what Bernold, Sicard, Beleth and Durandus say of their Mass is not said of ours, except where the elements agree.
Guéranger was read here in his text layer, pp. 511-517, and Schuster at pp. 187-189.

- **Sicard**, *Mitrale* V.7: two feasts meet, of her who gave birth and of him who was born, and so there are two Masses,
  *Vultum tuum* and *Puer natus*. He counts three solemnities: the octave, the circumcision, the name. The birthday keeps
  Christ's coming to us, and the octave our coming to him.
- **Durandus**, *Rationale* VI.15 (Lyons 1612, ff. 278v-280v, read on page images): five things make the day solemn. His
  Mass is not wholly ours, as the table shows.
- **Bernold**, *Micrologus* XXXIX: on this octave Roman authority has the Mass *Vultum tuum* and not *Puer natus est*,
  with the Collect *Deus, qui salutis æternæ*. The day's office is most plainly of holy Mary, and so Rome keeps the
  station at St Mary's. He thinks it fitting that the Mother should be honoured on the octave of her Son's feast. So he
  is a witness for our Collect and against our Introit.
- **Guéranger** treats the day as the Circumcision and dwells on the mother of God; **Schuster** gives the history of
  the day in Rome. Both were read in their own languages. No interpretation rests on them. Guéranger's remarks were read
  again on images of pp. 512-516. The Introit sings the child who today is eight days old. The Collect shows Mary as the
  source by which God spread the benefit of the Incarnation. The Epistle suits the beginning of the civil year: he who
  appears in mercy will come back in glory. At the Gospel the child becomes a member of the chosen people, and will save
  us by his blood. The Offertory praises the power of the one who now appears wounded. At the Communion the Church
  rejoices in the Saviour's name, which he fills in all its breadth by redeeming all who live on earth, and she asks for
  the healing of sin, so that we may offer God the circumcision of the spirit.
- **Rupert** III.22 is the counterpart's lead for the third Mass of Christmas. It was not opened here and is not used.

An author who writes of the Circumcision comments on the same Gospel under the older title. The books of 1962 have no
feast of Mary, Mother of God, on this day, and no text of a later book is used.

## 8. Difficulties and disagreements

They are set out in interpretations.md, each with what the Church teaches where it touches doctrine:

1. what circumcision gave (reading 1, no. 1): Bede, Cyril, Ambrosiaster, Leo, Aquinas; Innocent III, Florence;
2. why the sinless one receives it, and which eighth day is meant (reading 1, nos. 2-3);
3. how to speak of the Jews (reading 1, no. 4; reading 2, no. 6);
4. who the child is in Isaiah, a prince of that time or the Christ (reading 2, no. 1): Aquinas, Jerome, Eusebius, Cyril,
   Cornelius; Pius XI, the Catechism;
5. where the title "Angel" comes from, and in what sense it is said (reading 2, nos. 2-3);
6. whether the name is eternal or given (reading 2, no. 4);
7. "gave light" or "appeared" (reading 3, no. 1);
8. Tit 2:13, one person or two (reading 3, no. 2);
9. "all men" and "all the ends of the earth" (reading 3, no. 3);
10. which coming Ps 97 sings (reading 3, no. 4).

The lament that ends Psalm 88 is no quarrel among the authors, but a study must meet it (readings 1-3, Offertory).

The Church's teaching was looked for in the Catechism, through its index of Scripture and by reading the numbers named,
and in the *Enchiridion symbolorum* by the numbers and by words. The acts cited are named with their dates in
interpretations.md. The councils are cited from the *Enchiridion*, read on
the pages of the edition of 1911, and not from their acts. The letter of Innocent III is cited from the Decretals
(III.42.3) in Friedberg's edition, because the *Enchiridion* of 1911 leaves out what it says of circumcision.

## 9. Chronology

`research/chronology.toml` and its two TeX files were generated by `tools/tpt proper-chronology`. The rows date the biblical
passages, not the chants.

- *Ps 88:12, 15:* the setting is the fall of Jerusalem under Sedecias (A.M. 3416; 586-588 B.C.); the occasion is unknown;
  composed before about 165 B.C.
- *Ps 97:* David, about 1055-1015 B.C., an attribution that is disputed; the occasion is unresolved. As prophecy it is
  referred to the Nativity, about 7-3 B.C., also disputed.
- *Is 9:6:* Isaiah's ministry, about 740-701 B.C.
- *Lk 2:21:* the eighth day from the Nativity; the place is not named. The date of Luke's composition is disputed.
- *Tit 2:11-15:* composition only; proposals from A.D. 58 to 66.
- *Heb 1:1-2:* composition only; about A.D. 63.

The orations, the Secret, the Preface and the *Communicantes* have no locus and no row. The wording of the printed table
comes from the shared corpus in English (section 11).

## 10. What became of the counterpart's leads

**Kept and read again:** the three readings and their keys; Ambrose, Bede, Cyril, Bernard and Aquinas on the Gospel; Jerome,
Augustine and Chrysostom on the title; Augustine on the psalms; Chrysostom, Cyril of Jerusalem, Jerome, Aquinas and
Bernard on the Epistle; Albert's join of the name with Ps 97:2; the disagreement at Tit 2:13.

**Changed:**

- *Two appearings.* The counterpart's English Bible has the word "appeared". Torres Amat has not. The reading was tested
  without it and stands on the Greek, on the Latin *apparuit … adventum* and on what the authors say. It says so, and its
  title speaks of light.
- *What circumcision gave.* The counterpart left the question open. Here the Church's acts are set beside the authors.
- *Bellarmine* was read in Latin, on the page, and not in the abridged English. *Cyril on Luke* was read in Greek. *Leo*
  and *Jerome* were read in published Spanish.
- *Albert* carries in reading 2, because the join of the Gospel with the Gradual is his.
- *Augustine on Ps 97:3.* His "by faith, then by sight" is said on the name Israel, in the half of the verse that the Mass
  does not sing. To carry it to *Viderunt* is marked Editorial.
- *Bede's homily* is I.10 in the library's printing; the counterpart cites it as I.11.

**Not in the counterpart's research records, by a search for the names and words:** Hilary on Ps 62, 118 and 143; Peter
Chrysologus, *Sermo* 49; Bernard's Advent sermon on Ps 88:15; the *Tractatus* on Ps 97 given to Jerome, "made known his
Jesus"; Luis de León; the acts of Innocent III, Florence, Quiercy and Trent, and the Roman text of DH 178. Irenaeus
III.16.3 was seen there and not used. Irenaeus III.10.2, Severian, Eusebius, Cassian and the rest were leads of the
counterpart; they were read here in the original or in Spanish. The counterpart cites Cassian as VII.3-4; in the Latin
file read here the places are II.3-4.

**Not taken up, with the reason.** Section 11.3 has the comparison author by author. What these texts say was not read here,
except where it is said.

- *Tertullian*, *Cyprian*; *Augustine*, *Contra Faustum*, *Contra litteras Petiliani* and the Gospel sermon. By the
  counterpart's record they expound the rite, its eighth day or its knife of stone. Augustine says that here in his own
  Latin (*In Iohannem* 30). The library has no passage of these places in the original, and the register of authors has
  no row for Tertullian or Cyprian.
- *Ephrem* XIX and *Chrysostom* on Matthew 57: held in English only. Chrysostom's two comings are read in Greek, *In
  Titum* 5.
- *Eustathius*: known only through Theodoret, and without a row in the register.
- *Ambrose*, *De excessu*: the distinction of "born" and "given" is in *De fide* III.8, which is bound.
- *Honorius* IV.106, *Rupert* III.22, and *Sicard* V.6 on the third Mass of Christmas: that Mass is not this one, and the
  library has no passage of these chapters.
- *Theodoret* on Tit 2:11-15: the counterpart read him on a page of Migne, and the library has no passage of it. He supports
  only; by that record he says that grace came for masters and servants, and that Paul calls Christ the great God, as
  Chrysostom and Theophylact do here.
- *Alphonsus Liguori*, *Francis de Sales*, *Gertrude*, *Teresa*: devotion on the Name or the day, not exposition of
  these texts.
- The works wrongly ascribed to Jerome and the fragment under Athanasius's name in the *Catena*: their authors are unknown.
- *Amalarius*, censured, writes of the Office of the octave. The Hadrianum is a Mass book, and has another Mass on this day.

The gloss of Peter Lombard on Ps 88 and 97 was fetched (section 12); what it says is not told here. Leo, *Sermo* 33.5,
for the Epiphany, quotes Ps 97:2 for the calling of the nations, as 29.3 does; both are now used, in reading 1.

## 11. What the source-registration stage did

Iteration 0, 31 December 2026, by Claude (Claude Opus 5.6, `claude-opus-5-6`, Claude Code harness).

**Registered from page images.** Each passage below was transcribed from the page or compared with it word by word.

- Hilary, *De Trinitate* IV.23 and 24 (Migne, PL 10); Gregory of Nyssa, *Contra Eunomium* XI, on the title (PG 45); the
  commentary on Isaiah under Basil's name, no. 226 (PG 30); Athanasius, *Contra Arianos* I.55, in Greek (PG 26); Cyril of
  Alexandria on the title in Isaiah 9:6 (PG 70); Cassian II.3 and II.4 (CSEL 17).
- The homily on Psalm 97 given to Jerome, vv. 1-3 (Morin III.2, pp. 144-145); Luis de León, pp. 168-170; Durandus VI.15,
  articles 4-5, 12-13, 14-15 and 16.
- Bellarmine: Ps 88:15, mercy before justice, and the argument of Ps 97. His explanations of Ps 88:12 and 14-15 and of Ps
  97:1, 2 and 3 were taken over from the Spanish guide to the third Mass of Christmas.
- Guéranger on this day, in French, pp. 497-498.
- The *Enchiridion symbolorum* of 1911, nn. 83, 148, 318-319, 695, 712 and 795, which are DH 178, 301-302, 623-624, 1310,
  1348 and 1523; and Innocent III (DH 780) in Friedberg's Decretals.
- Torres Amat: four leaves of AI158 as original JPEG 2000, and the collation table of section 3.

**Registered from web or edition text, and not compared with a page.** Their records say so.

- Leo, *Sermones* 22.1, 22.2, 22.4, 24.1, 24.3 and 63.2; Bernard, *In Circumcisione* III, §§ 3-4 and 11, and *In Adventu*
  III.4; Peter Chrysologus, *Sermo* 49: the published Spanish.
- Aquinas, *Summa* III, q. 70, a. 4, the body and the fourth reply, and *Super Hebraeos* 1, lect. 1: Latin of the *Corpus
  Thomisticum*.
- Two pages of the Spanish Catechism, with nos. 331 and 580.

**Links to Scripture.** The new passages have their links in the index of loci, or an entry in the review file. Five
passages that were already held have received a link to a verse of this Mass: Irenaeus III.10.2 (Ps 97:2) and III.16.3 (Is
9:6); Hilary on the psalms, 118 prologue (Lk 2:21), 143 (Ps 97:1-2) and 62 (Tit 2:13). The English texts of four of these,
which the index sets beside the Spanish, have the same links.

**Corrected in these records, because the page says otherwise.**

1. *DH 178.* The page prints *Et vocabitur magni consilii angelus*. The words *nomen eius* stand only in the web text and
   were taken out. The text opens the so-called Decree of Gelasius, and the edition gives it to Damasus on the authority
   of Thiel; the record now says so.
2. *Bellarmine, "we should all perish".* He says it on *iustitia et iudicium*, which the Offertory sings, and not on the
   half-verse that it leaves out.
3. *The homily on Psalm 97* is no longer called simply Jerome's, and it no longer carries.
4. *Bernard on discretion* is *In Circumcisione* III, § 11; the binding had §§ 3-10.
5. *Collation tables.* Research had written that no table had a row for a verse of this Mass. One had Is 9:6.

**Not registered.** Schuster on this day: the rights in his Italian are not settled, and he is paraphrased. The Greek of
*Contra Arianos* I.56-59: nothing here rests on it.

**Observations on shared records, not repaired here.** Those in research/context.md stand. The printed chronology table in
this Spanish leaf is in English. The work record of Cyril of Jerusalem joins the eighteen catecheses, which are his, to the
five that are disputed; for that reason the index refuses a link for XV.1-2, which reading 3 uses.

### 11.1 What the second research stage did

Iteration 1, 31 December 2026, by Claude (Claude Opus 5.6, `claude-opus-5-6`, Claude Code harness), in answer to the
review of iteration 0.

1. *The units.* Every passage was read whole (section 3.1). Psalm 88 changed most: the Offertory in all three readings now
   says that the psalm ends in a lament, and who hears Christ as its answer.
2. *Isaiah's child.* A difficulty was added (reading 2, no. 1), and the literal sense was rewritten.
3. *Authorities.* The acts of 1960 (AAS 52), the calendar and rubric pages of the Missal and Vilariño are bound. The
   January calendar in Spanish is declared. The Ordo of FSSP France is withdrawn, because its entry for this day is not
   registered; that of ICRSP France stands alone.
4. *The ledger.* Every witness that was opened now has a binding and a row, and section 13.1 says which places were not
   opened.
5. *Corrected.* (a) The first record called the join of the Offertory's psalm with Isaiah 9 Editorial; Theodoret and
   Bellarmine make it. (b) It said that Athanasius, *Ad Marcellinum* 18, has nothing on Ps 88; he names it there. (c) It
   said that Hesychius 76 has nothing on vv. 12 and 15, which is right; but on v. 27 he himself quotes Is 9:6. (d) It
   left out what Ambrose says after "to us, who believe": that Christ was born for all.
6. *Tables.* Sections 4 and 7 have the tables that the review asked for.

### 11.2 What the second source-registration stage did

Iteration 1, 31 December 2026, by Claude (Claude Opus 5.6, `claude-opus-5-6`, Claude Code harness).

**Registered.** Each has its links in the index of loci, or an entry in the review file.

- Jerome's short notes on Psalms 88 and 97 (*Commentarioli*), transcribed from the page images of Morin's edition of 1895,
  pp. 67-68 and 72. The first stands in the place of the whole web text; the second is the last binding. The note on
  Psalm 97 says only that the psalm has no title, and expounds no verse.
- Pius XI, *Quas primas*, the sentence on Is 9:6-7, from the library's corrected Latin of the web text. It was checked word
  for word against the Holy See's page, and compared with the machine text of *Acta Apostolicae Sedis* 17 (1925), p. 596. No
  image of that page was seen.
- Leo, *Sermo* 33.5, in the published Spanish. It was compared with the edition's text. It was then checked and not
  used; since section 11.3 it is used.

**The rows of the first ledger.** Every row that the second research stage had written was read again beside its source, at
its locus. All stand. Three were deferred and are now admitted, because their passages were made. Three contexts said that
a text was read in part (Eusebius on Ps 88:1-6 and 27-40; Albert on the days fulfilled); each was now read whole. The
row for Lk 2:21 in the English *Catena aurea* stays deferred: its record says that the section has not been compared
whole with the scan. The Ambrose and Bede in it are cited here from their own works.

**The authors, sentence by sentence.** The statements of interpretations.md about an author were read beside the texts
bound here. Corrected:

1. *Bernard, In Adventu III.4* (reading 3). The record made him reason that the judge who will come wants a throne in us
   first. He speaks of the hidden coming, in which Christ makes his home in the soul, and says that justice prepares the
   seat. That the verse thus tells us what to do before the last day is now marked Editorial.
2. *The same sermon, at the Offertory* (reading 3). "The work of the soul that waits" is now "the work of the soul that
   prepares a seat for Christ".
3. *Athanasius, Ad Epictetum 5* (reading 1, no. 2) was listed among those who say that Christ was circumcised to show that
   his flesh is true. He gives no reason. He says that what was circumcised was the body truly born of Mary.
4. *Cyril on the title* (reading 2, no. 3) is near the second of Gregory's two explanations, that the Son makes the Father
   known, and not near the first.
5. *Chrysostom, In Titum 5* (reading 3). "When he finds us reconciled" is now "when he finds them approved"
   (εὐδοκιμοῦντας), and "gave himself for us" is now "saved his enemies".

Added: Bellarmine takes *iustitia* in Ps 88:15 as goodness and mercy. His remark that the next half-verse says the same
again was found in the Latin of p. 96, explanations 14 and 15, in the text layer of the volume.

**The index of loci, counted again.** The first count looked for a verse only in the file of its own book. A passage may be
filed under another book and have the verse as a further reference. Section 13.1 has the new count and names the
passages that the first one missed and that are not bound here: 44 then, and 41 since section 11.3 bound three of them.

**Taken from another checkout.** The row for the English of Augustine's letters in
`src/sources/commentary/translation-absences.yaml`, exactly as the landing checkout has it. Without it the check of the
index fails, and the fault was there before this stage.

### 11.3 The comparison with the counterpart, author by author

The same stage, the same day. The counterpart's scope, interpretations, context, bindings and rows were read as leads.
Its prose, its evaluations and its production record were not opened. For each author who comments on a text of this
Mass, what is reported of him there was sought here; then each passage bound here was read again for what the author
says of the verse or of another text of this Mass. Every addition was read at its source.

**Bound** (288-294). Six passages, all held already and verified: Augustine on Galatians 30 and *In Iohannem* 17 and 30;
Ambrose, *De patriarchis* 31 and *De Abraham* I.77; John Beleth on the two Masses of this day. And Justin's *Dialogus* in
Greek, which was fetched again and equals its registered digest: 41.4, 76.3 and 126.1 were read. It is a web text, not
compared with a page, and no passage of it is registered; so its row is deferred, and Justin supports only.

| Author | What the record lacked, and now has | Where |
| --- | --- | --- |
| Justin | The eighth day as figure of the circumcision that the risen Christ gives; the title: he alone taught openly what the Father had counselled | 1, no. 3; 2, supporting |
| Augustine | Made under the law, for he was circumcised; the rite, the knife of stone and the eighth day; the great fast and the blessed hope; angel and prophet, and Lord of both | 1, carrying and nos. 2-3; 3, carrying; 2, carrying |
| Ambrose | The truth circumcises the whole man; the spotless birth; two senses of the shoulder; the Magi, the child born and the Son given | 1, carrying, Introit and Collect; 2, supporting |
| Bede | Christ owed the law nothing: obedience and compassion; Moses and Joshua; saved before the rite and under it by faith; no angel but the Son; watchful care for the name; "saved" from the Saviour | 1, carrying and nos. 1-2; 2, Introit, Gospel and no. 3 |
| Cyril of Alexandria | Obedience against Adam's transgression; Joshua as figure; the cross as an explanation that he respects; against the Manichees | 1, carrying and Introit; 2, supporting |
| Bernard | Lower than the angels; hands in chains; baptism the entire circumcision; "the child born to us" at II.3; the multitude to be saved; *In Epiphania* I with Heb 1:1; *Super Missus est* III.14 | 1 and 2, carrying; 2, moral sense |
| Aquinas | All seven reasons, not three; what to imitate; "to make us gods by grace"; the cross on the shoulder; the replies on the name; the twofold hope; the old speech and the new | 1, 2 and 3, carrying; 1, Introit; 3, Alleluia |
| Albert | *Consummati*, with *Parvulus natus est nobis*; his reasons; Is 49:6 and Simeon beside Ps 97:2 | 1, supporting; 2, carrying |
| Bonaventure | *Consummati*; four reasons; what the name shows | 1 and 2, supporting |
| Leo | Ps 97:2 for the calling of the nations, twice | 1, Gradual |
| Jerome | Six names, read singly; *principatus* and *imperium*; grace as Christ himself | 2, carrying; 3, supporting |
| Gregory of Nazianzus | The cross on the shoulder; the Father's counsel | 1, Introit; 2, supporting |
| Chrysostom | Moses the servant and the Son; to renounce as one renounces idols; "great" without comparison; the end of toil; the prophets did not see God | 2 and 3, carrying; 3, Alleluia |
| Cassiodorus, Bellarmine, Theophylact, Berno, Sicard, Durandus, the commentary under Basil's name | Seeing as faith; the throne that will appear; the Father who made the Saviour known; redemption his alone; three differences of the chant; why he was circumcised and why the rite was changed; the kingdom in the cross | In their elements and difficulties |

**Left out, with the reason.** *Bede*: the number 888 of the name, and Isaac as the only one whose eighth day is told;
neither bears on a text of this Mass. *Cyril on Luke*, the last part of the Greek: it may come from a catena, and the
counterpart's "to prove his descent" stands there. *Codex Zacynthius*: it repeats Cyril. *Albert* on the eight
circumcisions: a list, whose seventh is Christ's, received for us and without need. *Sicard* on the name: the
counterpart gives him words on the Counsellor and the Angel of great counsel, and they are not in the passage bound
here. *Aquinas*'s notes on Is 9:6, and the names that the Mass does not sing: they add ways in which Christ is small and
is given, and no other sense. *Ambrose*, *De Abraham* I.77: he quotes the shoulder for the ram that hung by its horns, a
figure of the flesh raised from the earth; his other two places explain the verse. *Origen*, *In Lucam* 14: censured. On
"the days of *their* purification" (Lk 2:22) he argues that Jesus too needed cleansing, from a stain that he does not
call sin. No one is to be told that every ancient author denies it. *The homily on Ps 97 given to Jerome*, *Eusebius*,
the *Expositiones* and *Theodoret* have further remarks on vv. 1-3 (the new song is the Son of God crucified; not
everyone who is healed is saved for God; justice casts out the ruler of this world; God counts our life as his own
gain). None of them carries, and the verse has its sense from Augustine and Irenaeus.

**Sentences that spoke of all the authors together**, tested first against this record's own sections:

1. "The Fathers do not explain this away" (reading 1) is now "The Fathers cited here".
2. "None of them says that he needed cleansing" (reading 1, no. 2) is now said of the authors named there; Origen is the
   exception.
3. "No author read here draws it through this Mass" (reading 1, limits): Guéranger comes near it at the Communion; the
   sentence now says so.
4. "No one read here speaks" of the Offertory, of v. 3 at Communion, or of this day with Titus (section 4): Guéranger
   does, by section 7. The sentences are now said of Fathers and Doctors.
5. "They add nothing that this record needs", and "The readings do not need them" (sections 4 and 10): the first was not
   true of Gregory of Nazianzus, Bernard and Leo, who are now used. Reasons stand in the place of both.
6. The Introit's shoulder was told of Leo and Jerome only; seven authors are now named.

These were tested and stand: that no Father read here comments on the whole Mass; that no exposition of the orations by
a Father was found; that no author gives the order of the three readings; and in reading 3 that most of the authors hear
the first coming in Ps 97:1-4.

## 12. Retrievals of 31 December 2026

Each address answered 200. "Registered" means that the digest equals the library's; the last column gives the state on
the day research wrote it. Nothing below was refused. Hilary, Gregory, the commentary under Basil's name and Cassian were
read by research in the files of Sophia Scriptura; their passages rest on the printed pages in the second table.

| What | Address | Bytes | SHA-256 | State |
| --- | --- | --- | --- | --- |
| Missal 1962 | https://media.churchmusicassociation.org/pdf/missale62.pdf | 82,815,941 | `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a` | registered |
| Missal 1922 | https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf | 51,720,493 | `9873693a2937c6a573ed050351b30c545b7464b87b06390785e504fb0aac7005` | registered |
| Missal 1862 | https://archive.org/download/bub_gb_E7sPAAAAIAAJ/bub_gb_E7sPAAAAIAAJ.pdf | 102,880,787 | `363d6fc3f556bf596f3b56d4efcb7be849b7e9904304ba886b7977c39e8f7474` | registered |
| Bellarmine, vol. 2 | https://canadienfrancais.org/wp-content/uploads/editions/pdf/CorneliusALapide-CommentariaInScripturamSacram-T23-RobertiBellarminiExplanatioInPsalmos-canadienfrancais.org.pdf | 39,711,425 | `91c7c1844e6fd64957595d344f1f862e38dc41aceec6df2dd97e95c5f9e8b112` | registered |
| Schuster, vol. II | https://www.gianfrancobertagni.it/materiali/cristianesimo/Card.%20A.I.%20Schuster,%20Liber%20Sacramentorum.%20Note%20storiche%20e%20liturgiche%20sul%20Messale%20Romano,%20Vol.%202.%20Dall'Avvento%20alla%20Settuagesima.pdf | 6,162,126 | `9f16b6b507e235b119e5463e8880908dbef8df0411de1454dc4d335d3871684e` | registered |
| Guéranger, *Le Temps de Noël*, vol. 2 | https://canadienfrancais.org/wp-content/uploads/editions/pdf/domGueranger-AnneeLiturgique-T2-canadienfrancais.org.pdf | 19,352,573 | `8db940d03d186137a8bc9effea68621e33fa93dc79d339127a48844f20a72b1b` | registered |
| Aquinas, III, q. 70 | https://www.corpusthomisticum.org/sth4066.html | 283,170 | `61092c6b756ea064a9e2439c7a57c9fe6b8f731d3f55546092a1d7822ed1f9f4` | registered |
| Aquinas, *Super Hebraeos*, ch. 1 | https://www.corpusthomisticum.org/che01.html | 315,495 | `fe64bbf3270ac90daef91e9306b3e2afef8900b1199af19bb8b55b5eb5b66807` | registered |
| *Enchiridion symbolorum* | https://patristica.net/denzinger/enchiridion-symbolorum.html | 2,333,435 | `604f24c46e0bc71c2018f25dc787a9ab421d4b2e9cf7d1cee1f43e910ef2708f` | registered |
| Jerome, *Tractatus*, read page | https://sophiascriptura.com/fathers/jerome-tractatus-psalmos/read/ | 1,464,844 | `3ce4a4b1d3295aae98a9f222fa728b68ac4e56ad103c62879208d3170976d921` | registered |
| Cassian, *De incarnatione* | https://sophiascriptura.com/data/idx/text/cassian-incarnatione.json | 572,569 | `5476959f94ec76eedf1c71383003d65676cb10365474a65240403670c7e881ca` | registered |
| Justin, *Dialogus* (again for 11.3) | https://sophiascriptura.com/data/idx/text/justin-dialogue.json | 1,101,291 | `65c836bef59543af8335f94d05a0d7ebf68ab4257ed75d9888e9f82e9b7c7f22` | registered |
| Hilary, *De Trinitate* | https://sophiascriptura.com/data/idx/text/hilary-trinitate.json | 1,733,985 | `a89c1455c3c403d3a54d61f14d6189930a9ed3fdb42bc2947bcde1bddf19cb0d` | not registered |
| Gregory of Nyssa, *Contra Eunomium* | https://sophiascriptura.com/data/idx/text/gregory-nyssa-contra-eunomium.json | 3,554,139 | `23f910b64cdcdc5577a1c2d34280322ab9fb1717b40dbcff77c76ee114d0f898` | not registered |
| *In Isaiam*, under Basil's name | https://sophiascriptura.com/data/idx/text/basil-commentarius-isaiam.json | 1,889,221 | `1135b1205d9545d2ea985a91cbaa7d01e3fd473853275b89b104fa167759ff05` | not registered |
| Jerome, *Commentarioli* | https://sophiascriptura.com/data/idx/text/jerome-commentarioli-psalmos.json | 236,526 | `610e70654c25ab6fb9e0e6719fb00fe59cd90c01206b39c317ff2daf9003e055` | not registered |
| Jerome, *Tractatus*, data file | https://sophiascriptura.com/data/idx/text/jerome-tractatus-psalmos.json | 1,339,022 | `29f5ab9816b2f38ccfd7ab5f49132cc8512ea92d6266f19220e8feb13b12d432` | not registered |
| Torres Amat, AI158, leaf 51 | https://archive.org/download/AI158/AI158_jp2.zip/AI158_jp2%2FAI158_0051.jp2 | 2,283,469 | `b772a3932c0c7fb6cfdc958954beeccb48919a0a49e353567b170ebd2594fada` | not registered (original scan) |
| Torres Amat, AI158, leaf 54 | https://archive.org/download/AI158/AI158_jp2.zip/AI158_jp2%2FAI158_0054.jp2 | 2,139,216 | `3db145e7b7ee15a3fc640dc543b86a91084ee6eac85ceeee42a050ef0c2f69d3` | not registered (original scan) |
| Torres Amat, AI158, leaf 55 | https://archive.org/download/AI158/AI158_jp2.zip/AI158_jp2%2FAI158_0055.jp2 | 2,134,996 | `427f937020ca3b2839de599e9474393fdc4740e295ca9509b500e2358433b548` | not registered (original scan) |
| Torres Amat, AI158, leaf 176 | https://archive.org/download/AI158/AI158_jp2.zip/AI158_jp2%2FAI158_0176.jp2 | 2,079,739 | `ca46251367304a5d86a7e1c092323934708d5885e542891e8cdd57b710580b2a` | not registered (original scan) |
| Torres Amat, AI159, leaf 75 | IIIF, address below | 3,702,816 | `624e24741bf7ae8920180434c1c0d111d5d244e33c6624fcac1274a3b9d09da6` | new delivery |
| Torres Amat, AI159, leaf 305 | IIIF, address below | 2,576,907 | `69292ccf5f615eedddc4a952060f0b0580e7225c84962f678f68f886b29eabcd` | new delivery |
| Torres Amat, AI159, leaf 309 | IIIF, address below | 2,736,695 | `8980f5ecf5e9575ac614c63314fcd582701224f4445b15f91991998b72fae5de` | new delivery |
| Durandus VI.15, image n61 | https://archive.org/download/rationalediuinor02dura/page/n61.jpg?fit=cover&quality=100 | 1,475,537 | `dddbb0ed1d3b88b5bae328451ea4aadd7a2660d04f75fe2b412b3dc989b1e88c` | not registered |
| Durandus VI.15, image n62 | https://archive.org/download/rationalediuinor02dura/page/n62.jpg?fit=cover&quality=100 | 1,524,812 | `287ebda495d546ec9dfe5558437ebb3771cabbe4338ef2215b18d2d77d0d6729` | not registered |
| Durandus VI.15, image n63 | https://archive.org/download/rationalediuinor02dura/page/n63.jpg?fit=cover&quality=100 | 1,495,630 | `5fdc6aadba96d7ef995fb9203e392cd1684117798a4acca77ad5ab784a810147` | not registered |
| Durandus VI.15, image n64 | https://archive.org/download/rationalediuinor02dura/page/n64.jpg?fit=cover&quality=100 | 1,474,635 | `d32f379af42f46ba231117dabc4e255034e940f00dc8469b929ff089b1a90aae` | not registered |
| Durandus VI.15, image n65 | https://archive.org/download/rationalediuinor02dura/page/n65.jpg?fit=cover&quality=100 | 1,512,396 | `c03ae22cf361ebdaf5fc6c666106bcb149ee529a824791828fff71063f402abc` | not registered |
| Luis de León, vol. 3, p. 168 | https://archive.org/download/delosnombresdecr03le/page/168.jpg | 464,218 | `630d4aa42042e4c2ebdb69c100a831a98511cc8d0136b1233e6c7b80eaf313a6` | not registered |
| Luis de León, vol. 3, p. 169 | https://archive.org/download/delosnombresdecr03le/page/169.jpg | 449,623 | `de71b57bf66e87a82b8dd12d1d82eea19d3364e73dc9a6cccd2ae2851faf7c55` | not registered |
| Luis de León, vol. 3, p. 170 | https://archive.org/download/delosnombresdecr03le/page/170.jpg | 482,202 | `17b8c9452010d13e507f334b7446aec9e0023d940970854580e71713967a3e0a` | not registered |
| Morin III.2, p. 144 | IIIF, leaf 0156 (see below) | 1,079,535 | `4d2f21d535603d66d6743ba92c5144991e900dfe0b00f8cc0fddb5d298798a48` | not registered |
| Morin III.2, p. 145 | IIIF, leaf 0157 (see below) | 1,179,671 | `352c7b89d362f3c22fca1a531ecf15bd57e59387baf9610359b66ba81b83c4e8` | not registered |
| Catechism, nos. 574-594 | https://www.vatican.va/archive/catechism_sp/p122a4p1_sp.html | 22,194 | `e06a9727087b4dc775da9199e3fa6f4b6b5a94c2ad518db95c0a9687366fc2eb` | not registered |
| Catechism, nos. 325-354 | https://www.vatican.va/archive/catechism_sp/p1s2c1p5_sp.html | 20,581 | `0604d87c43ff47017edc7af459fd77db6be7b43cdb4b943692d882d581f43d7d` | not registered |
| Vilariño, *Devocionario*, 1923 | https://amadoresdecristo.org/LIBROS/DevocionarioVilarino.pdf | 12,995,554 | `6b430b6ff83e34b45142aed2188945df170465a9f234bf44aee4d636d2fca2ff` | registered |
| Nestle 1904, Greek New Testament | https://raw.githubusercontent.com/biblicalhumanities/Nestle1904/master/morph/Nestle1904.csv | 9,098,695 | `3beee6abb6302f691110fe0fc949fc195593b999cf2d0e463c9b573c1bb67150` | registered |
| Jerome, *Commentarioli*, read page | https://sophiascriptura.com/fathers/jerome-commentarioli-psalmos/read/ | 322,575 | `51bbb2e7ad1853d3bb98aa00ac51e15853b33fc4b21478eb4903645c0c89ea49` | registered |

The AI159 leaves come from
`https://iiif.archive.org/image/iiif/3/AI159%2fAI159_jp2.zip%2fAI159_jp2%2fAI159_NNNN.jp2/full/max/0/default.jpg`, and
Morin's from
`https://iiif.archive.org/image/iiif/3/p3tractatussiveh03jero%2fp3tractatussiveh03jero_jp2.zip%2fp3tractatussiveh03jero_jp2%2fp3tractatussiveh03jero_NNNN.jp2/full/max/0/default.jpg`,
with the leaf number for NNNN. That service makes a new encoding for each request. The transfer of Luis de León's p. 168
ended early, and the page is whole and legible.

**Fetched by the source-registration stage**, the same day. Nothing was refused.

| What | Address | Bytes | SHA-256 |
| --- | --- | --- | --- |
| Hilary, *De Trinitate*, PL 10, image n58 | https://archive.org/download/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_10/page/n58.jpg | 3,028,802 | `daa2fed2466560e861f0ecf08e193c44dc116b5a538683eac93b4d36fb4f1a68` |
| Hilary, *De Trinitate*, PL 10, image n59 | https://archive.org/download/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_10/page/n59.jpg | 3,222,033 | `52d1ec1899e60d05c864da3ba1beaa038b810b117e3b6cf57d30196cfe5d5ef5` |
| Gregory of Nyssa, *Contra Eunomium*, PG 45, image n442 | https://archive.org/download/patrologiae_cursus_completus_gr_vol_045/page/n442.jpg | 1,163,339 | `6c835eb22b75d944d91d1307d8ed995ec6f908e247fab0f5eb375f7c5f7a5e20` |
| *In Isaiam*, under Basil's name, PG 30, image n260 | https://archive.org/download/patrologicursus45migngoog/page/n260.jpg | 3,374,874 | `ade8cc1f847fc4e04e25a4ac9767b40d4d0eeafd6b47e78daf45ee85beb040c6` |
| *In Isaiam*, under Basil's name, PG 30, image n63 | https://archive.org/download/patrologicursus45migngoog/page/n63.jpg | 2,973,982 | `2af0e85c5e0a179543f70065abad8a6133aad2818144719b1ff7a8839e89dc3d` |
| Athanasius, *Contra Arianos*, PG 26, image n69 | https://archive.org/download/patrologiae_cursus_completus_gr_vol_026/page/n69.jpg | 1,148,449 | `6d3bdc37f957590003797f2cc078d388353c3ab198a891c84d6a1b63bf848db5` |
| Athanasius, *Contra Arianos*, PG 26, image n70 | https://archive.org/download/patrologiae_cursus_completus_gr_vol_026/page/n70.jpg | 1,158,526 | `4e98722295cbbc89dbb0989ee8fc9d171f089c3371affeb2c6b797fedda4f532` |
| Cassian, CSEL 17, image n370 | https://archive.org/download/bub_gb_-QVLAAAAYAAJ/page/n370.jpg | 765,705 | `846b605a5a66c27b46401238de3954188f2fc12191c0f8d08f7d7ee6845ccc16` |
| Cassian, CSEL 17, image n371 | https://archive.org/download/bub_gb_-QVLAAAAYAAJ/page/n371.jpg | 782,120 | `ba09719a054db9a46fad1e4b66b6a44ed84fde04e1ee242c622dcd1aeefa5734` |
| Cassian, CSEL 17, image n373 | https://archive.org/download/bub_gb_-QVLAAAAYAAJ/page/n373.jpg | 753,828 | `2b04d04507220425ab9fcd4b662689d00542b072810a33cb630df12b3e6acbde` |
| Cassian, CSEL 17, image n374 | https://archive.org/download/bub_gb_-QVLAAAAYAAJ/page/n374.jpg | 756,662 | `de505c424b157849611df7210a726468df8894303a9874fd3715ceaff0b777d1` |
| *Enchiridion symbolorum*, 1911, image n66 | https://archive.org/download/enchiridionsymbo00denz/page/n66.jpg | 645,240 | `0f38c43f213c29ece506cb7db92f8e59600bc5e5c1af3efc59984ad4fc210015` |
| *Enchiridion symbolorum*, 1911, image n96 | https://archive.org/download/enchiridionsymbo00denz/page/n96.jpg | 648,118 | `5bb57db4f201c3ee1dfe8908814e2ebd8939088b2924dd7d664eb2fb04a19d0c` |
| *Enchiridion symbolorum*, 1911, image n97 | https://archive.org/download/enchiridionsymbo00denz/page/n97.jpg | 879,312 | `fce04604e9dfda79f99b0c035218cc0a31ea0178fa64e60eec93b8d9884f1359` |
| *Enchiridion symbolorum*, 1911, image n98 | https://archive.org/download/enchiridionsymbo00denz/page/n98.jpg | 649,442 | `1bddf94738e3e33f8e8e3729c9daddbf3c0ea6138a4829a4778b84d07314b4ab` |
| *Enchiridion symbolorum*, 1911, image n175 | https://archive.org/download/enchiridionsymbo00denz/page/n175.jpg | 830,158 | `da2b1727991a5e8ea4c227d39c342434d18f0a964d6109e2cb91919a197acbfd` |
| *Enchiridion symbolorum*, 1911, image n176 | https://archive.org/download/enchiridionsymbo00denz/page/n176.jpg | 688,328 | `153b6c0b5d9ababbec625f53920a6b05d677813839d507dcecfab4cf68dbb4e3` |
| *Enchiridion symbolorum*, 1911, image n268 | https://archive.org/download/enchiridionsymbo00denz/page/n268.jpg | 741,140 | `45d0669b19f3b045b70fffeb822b093e2bab02d89cd2221bc047b3de6b41df2f` |
| *Enchiridion symbolorum*, 1911, image n278 | https://archive.org/download/enchiridionsymbo00denz/page/n278.jpg | 715,974 | `c830a65bc57ef56ac3a2f344e559843a2f56da29a417c0627e3f8ce7dd483694` |
| *Enchiridion symbolorum*, 1911, image n298 | https://archive.org/download/enchiridionsymbo00denz/page/n298.jpg | 667,094 | `881a5f7b4f8efd1a465b0058d39d85d692ff63b67e81cb51748d9f5298ca99d1` |
| Decretals, ed. Friedberg, image n357 | https://archive.org/download/BD1141952/page/n357.jpg | 2,344,785 | `bb9ec414105efb411cd3465e720fbcfa4552ab4d91b00326c7c8f2e5b56c2a1a` |
| Decretals, ed. Friedberg, image n358 | https://archive.org/download/BD1141952/page/n358.jpg | 2,721,839 | `3efbe15d72e3f4e021199c91c1d4ded72b76ddf818ba7a0bd4fea9f17c416fd6` |

Two pages of the gloss of Peter Lombard on Ps 88 and 97 were also fetched from gloss-e.irht.cnrs.fr. That text is
restricted and nothing is taken from it. The library holds the page on Ps 97 in an earlier delivery with another digest,
and not the page on Ps 88, so neither is bound. The other pages of the Spanish Catechism were fetched from vatican.va;
those used equal their registered digests. Four addresses for Jerome and Athanasius, guessed from the names of their
works, do not exist (404).

**Fetched by the second source-registration stage**, the same day. Each answered 200, and nothing was refused.

| What | Address | Bytes | SHA-256 | State |
| --- | --- | --- | --- | --- |
| Morin III.1, p. 67 | IIIF, leaf 0095 (see below) | 1,025,839 | `347dbca0625c1d5e606a2975bc0e323cc84ed224aa2b7041d986e6a5bab4ce3a` | registered by this stage |
| Morin III.1, p. 68 | IIIF, leaf 0096 (see below) | 1,014,513 | `6261516b10d0ff5c77cbf9df81ed45c07d02974d82b13179310cfefe41e01f46` | registered by this stage |
| Morin III.1, p. 72 | IIIF, leaf 0100 (see below) | 870,948 | `8cce690a2b6c4574dedb36b582c5c81b8369e488ff51e854e818a34e58960b5d` | registered by this stage |
| *Acta Apostolicae Sedis* 17 (1925) | https://www.vatican.va/archive/aas/documents/AAS-17-1925-ocr.pdf | 3,443,092 | `c101831ef1fc721d22a890da35ab53b28eb669d553de951a1adcca6f74ef329e` | registered |
| *Quas primas*, the Holy See's Latin page | https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_11121925_quas-primas.html | 72,138 | `20ec1efabdaf8e727e8406390095408b07a0864ec7a5bf2d455a352e7957a58a` | registered |

The leaves of Morin come from
`https://iiif.archive.org/image/iiif/3/anecdotamaredsol03unse%2fanecdotamaredsol03unse_jp2.zip%2fanecdotamaredsol03unse_jp2%2fanecdotamaredsol03unse_NNNN.jp2/full/max/0/default.jpg`,
with the leaf number for NNNN. Leaves 0101 and 0102 were fetched to find the page and hold nothing used here. For
section 11.3 Justin was fetched again (200; the digest of the first table). Five files of the first table were fetched
again and equal the digests given there: Bellarmine, Guéranger, Jerome's *Tractatus* (the read page) and Vilariño; and
the Catechism's page with no. 712 equals its registered digest.

augustinus.it and web.archive.org have refused other workers and were not asked.

## 13. Not found, and not opened

Each statement is about the library and the places named, on the day of writing.

- *The orations, the Secret, the Preface, the* Communicantes. In the commentators of section 7 and the library's index, no
  exposition of them by a Father was found.
- *The Mass as a whole.* No Father read here comments on it.
- *The title* magni consilii Angelus *in the Church's teaching.* In the Latin *Enchiridion* the words *magni consilii* and
  *consilii Angel-* were sought, and in the Spanish Catechism *gran consejo* and *ángel*. One text
  was found: DH 178, which the *Enchiridion* places under a council of Rome in 382, quotes the title for the Spirit of
  counsel resting on Christ. It was read on the page of the edition of 1911, and is told in reading 2 with what is
  uncertain about its author.
- *Athanasius, Contra Arianos, in Greek.* Research did not find it. It was found afterwards in Migne, PG 26, and I.55 was
  read there.
- *Theodoret on Isaiah, and the* Glossa ordinaria *on these passages:* not found in the library's holdings. Its
  Theodoret on Titus has only passages for the preface of the letter and for 3:8-15; his comment on Tit 2:11-15 was not
  opened.
- *Denis, Lyra and Hugh of St Cher:* the index of loci has nothing of theirs on these verses but Lyra's introduction to
  Ps 88.
- *Names without a binding.* The names in this record, in research/context.md and in interpretations.md were compared by
  script with the bindings. Those that have none are leads that were not opened (section 10; Rupert; Denis and Hugh),
  people reported by a bound author (Erasmus, by Cornelius), or the gloss of Peter Lombard (section 12). Nothing is told
  of what they teach.
- *Who the child of Isaiah 9 is.* The library has no Jewish commentary on Isaiah. The identifiers, titles and authors of
  its works were searched for the names of Jewish commentators and books. It has commentaries on the Torah (Rashi, Ibn
  Ezra, Kimhi, Nahmanides, Bahya ben Asher, Abarbanel, Malbim), the Targums on the Torah, *Genesis Rabbah*, tractates of
  the Mishnah and the Talmud, and works of Philo, Josephus and Maimonides. Its commentaries with Isaiah in the title are
  all Christian. What these Jewish works may say of Isaiah 9 in passing was looked for only in the records and the few
  texts that the library keeps of them, and nothing was found. In the Catechism the references to Isaiah 7-9 were sought
  in the pages fetched. No. 712 is used; nos. 497 and 2305 were seen in the search only. In the *Enchiridion* the
  references to Isaiah 7 and 9 were sought: one is DH 178, and the other quotes Pius XI, *Quas primas*, which was then
  read in its own Latin. Neither says what Isaiah's first hearers had in mind.
- *Hesychius* 76, on Ps 88, has nothing on vv. 12 and 15. The part on Ps 88 was read whole.
- *Genesis 17, and the verses around the readings,* were read in the Bible (section 3.1). For reception they were not
  gone through, except Ps 88 and Is 9:1-7 in the commentators bound here.

### 13.1 The index of passage loci, settled

Compared by script on 31 December 2026 for Is 9:6; Ps 88:12; Ps 88:15; Ps 97:1-4; Lk 2:21; Tit 2:11-15; Heb 1:1-2, after
the additions of sections 11.2 and 11.3. Every file of the index was read, and every link of each passage. Counting each
of these seven places once for a passage, the index has 473 links to them, from 371 passages. The script put each
passage in one place and left none over.

| Where it falls | Passages | Opened? |
| --- | --- | --- |
| Bound here | 159 | Yes. Those marked "Checked and not used" in research/source-bindings.toml give no statement of this guide |
| Another translation or printing of a passage or a work bound here | 138 | No. The original, or the published Spanish, was used. Nearly all are English; a few are Latin or Spanish beside another printing |
| Cornelius's synopses and arguments (5) and Chrysostom, *In Hebraeos* 2 and 3 | 7 | No |
| Introductions to a whole book, indexed to all its verses | 26 | No: Athanasius, *Ad Marcellinum* 2, 9-11, 13-14, 27-30 and 32; Gregory of Nyssa on the psalm titles; Hilary's *Instructio*; Theodoret's prologue; Origen's *Selecta* 1055; Cornelius's prefaces to Isaiah and Luke |
| Filed under another book, with a verse of this Mass as a further reference | 41 | No. They are named below |

**Filed under another book, and not opened.** Nothing is said of what these teach.

- *Is 9:6:* Ambrose on Psalm 1; Augustine on Psalm 33, and an English of *In
  Iohannem* 24; Bernard, *Super Missus est* III.13, *In Vigilia Nativitatis* VI.3, a sermon for Easter, and the Latin of *In
  Epiphania* I; Cornelius on 2 John 4; Ephrem, *Nativity* XIII.2-3; Irenaeus III.19.2, in English; an English of Severian;
  Aquinas, *Summa* III, q. 83, a. 2, on the Masses of Christmas.
- *Lk 2:21:* Augustine, *De consensu evangelistarum* II; Eusebius, *Ad Stephanum* 16; an English of
  Hilary's prologue to Psalm 118.
- *Tit 2:11-15:* Bernard, *In Nativitate* IV.1-3; Chrysostom on Matthew 57, in English; Bellarmine on Psalm 104, in
  English; an English of Hilary on Psalm 62.
- *Heb 1:1-2:* Bernard, *Super Missus est* IV.11 and a sermon for November; Clement of Alexandria on 1 Peter.
- *Ps 97:2:* Irenaeus III.10.2, in English.

**Opened and not used.** Each has a binding and a row in research/source-dispositions.toml.

- *Origen*, *In Lucam* 14 and *Selecta* 1057, 1551 and 1553, and *Didymus* on Ps 88 (read in large part) and 97: censured.
- *Ambrose*, *De fide* IV.1.6: the cross on his shoulder, at the Ascension.
- *Hesychius*, fragment 6 on Isaiah: a heading on the calling of the nations and the birth of Christ. It does not explain
  the verse.
- *Justin*, *First Apology* 35, in English: the government on his shoulders is the cross. Leo says it in open Spanish.
- *Leo*, *Epistula* 28.2, in English: he quotes Is 9:6 to show that the prophet foretold a birth in the flesh.
- *Ephrem*, *Nativity* I, in English, has the name Wonder, and XIII.3 the cross on his shoulders. The Mass does not sing the
  first, and Leo has the second.
- *Athanasius*, *Ad Marcellinum* 18, 25 and 26: he names Ps 88 among the psalms that recall what God did for the
  fathers, gives Ps 97 for singing to the Lord, and counts it among the psalms that show the benefits that came from the
  Saviour's sufferings. He does not explain the verses.
- *Theodoret*, preface to Titus: it says that the letter recalls the divine economy and its cause. It does not explain
  2:11-14.
- *Cornelius* on Heb 1:1 and 1:2: three antitheses between the prophets and Christ. Chrysostom and Aquinas carry the
  verse. On Tit 2:14 and 2:15, and on the single names of Is 9:6, which the Mass does not sing.
- *Jerome* and *Theophylact* on Tit 2:15, where the point is Titus's authority; *Theophylact* on Tit 2:12, and on "heir"
  in Heb 1:2.
- *Aquinas*, notes on *natus* and *datus* in Is 9:6.
- *Catena aurea* on Lk 2:21, in English: a compilation. Ambrose and Bede are cited from their own works. Its extracts from
  Epiphanius and others were not followed to their sources, and nothing is taken from them.
- On the wider units: some sections of Augustine, Cassiodorus, Eusebius, Bellarmine and Lyra on Ps 88, and of Jerome and
  Eusebius on Is 9:1-5. The bindings name each.

### 13.2 The search of the open Spanish texts

The pattern was run on the Spanish text files of the Sabbatismus editions held on this day, and gave 66 places. Those used
are named above. Of the others only the line around the match was seen. The places were not opened, so nothing is said
of what they teach, and they are not bound:

- the title, in Jerome on Isaiah elsewhere and on Ezekiel, Obadiah, Micah, Haggai, Zechariah and Malachi, and in Bernard
  at two other places;
- Bernard with a reference to Is 9:6-7, Tit 2:12-13, Heb 1:1 or Ps 97, in other sermons and in *Super Missus est*;
- Hilary with a reference to Ps 97 at two other places; Hilary, Bernard and Leo with one to Ps 88:16-17, which is not
  sung.

The search sees only the words and the form of reference it was given.

## 14. Evidence and rights

- **On page images:** the Missals of 1962, 1922 and 1862; Torres Amat; and the passages that section 11 lists as
  registered from page images.
- **In registered passages or texts, not compared here with a page:** all other Latin, Greek and Spanish. The Sophia text of
  Cyril on Isaiah, Ambrosiaster on Titus and the exposition of the Psalms under Athanasius's name are optical text with
  faults.
- **In English:** nothing that a statement rests on.
- **Restricted, paraphrased and never quoted:** the Catechism and Schuster. The web text of the *Enchiridion* is restricted
  too; the acts are quoted from the edition of 1911, which is in the public domain.
- **Open:** Sabbatismus, CC BY-SA 4.0, with credit and licence. Torres Amat: public domain. The Latin and Greek are
  public-domain printings, or as their records state. The Latin of the Mass: propers/verified.md.
- **Consensus.** A list of authors here is a list of passages read. None of them is a count of the tradition.
