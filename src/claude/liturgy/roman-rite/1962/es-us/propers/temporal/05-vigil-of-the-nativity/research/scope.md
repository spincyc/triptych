# Research scope: Vigilia de la Natividad del Señor (1962, es-US)

Written 30 December 2026 by the research stage (iteration 0) of proper-study run `a137535a83628327`, by Claude
(Claude Opus 5.6, `claude-opus-5-6`, Claude Code harness). Every source reported here as read is bound in
research/source-bindings.toml.

Repaired the same day by the same stage (iteration 1). The library's index of passage loci was compared with the
bindings by script (sections 1 and 13.1), and what that changed was corrected in sections 3 to 8 and 10 to 14.

Repaired again the same day by the same stage (iteration 2), after the review of the study found that a Spanish guide
sent its readers to English books while the library held the original or a Spanish translation. Every English source
bound here was compared with the library's records of the same work (section 5.1). Schuster was read again in Italian
and Justin in Spanish (sections 7.1 and 8.3.1).

Repaired a third time the same day by the same stage (iteration 3). For each author who carries or supports a
reading, the whole passage bound here was read again, to see whether it denies or limits what the reading says or
what another of its authors says. The chief result is section 8.3.2: Augustine and Bernard contradict each other on
whether Joseph is Mary's husband and the child's father. Smaller limits were added in sections 3, 4, 7.1, 8.2 and
8.4 to 8.6.

## 1. What was done

- The appointed texts were collated on page images (propers/verified.md) and compared with the Clementine Vulgate,
  the Greek, the Hebrew and Torres Amat (section 3).
- For each appointed passage, and for Lk 3:6, the output of `tools/commentary-work-index discover` was read.
- The index of passage loci (`src/sources/commentary/fragment-loci/`) was then compared by script with
  source-bindings.toml, for the eight verse ranges of section 4 and for five neighbouring ranges. Every entry it has
  on them is bound, or falls in a group in section 13.1 that gives the reason it is not used. This covers the
  passages the library has already joined to one of those verses. It says nothing of texts held without such a join;
  section 13 names those that were noticed.
- The English counterpart's `scope.md`, `interpretations.md`, `context.md` and `propers/verified.md` served as a map
  of leads. Each lead kept here was read again at its source. Section 10 says what changed.
- A published Spanish translation was looked for before any rendering of our own (section 5).
- Every binding whose edition is in English was then listed by script beside the other editions the library holds of
  the same work, and the collected volumes were searched as well (section 5.1).
- Not opened: any GPT or Gemini guide of this Mass, any production or review record of it, and the counterpart's
  prose. No postconciliar record supplies anything.

"Read on a page image" is said only where that is so. Section 14 gives the form in which each witness was read.

## 2. The texts

The Latin of all ten elements, its provenance, its rubrics and its rights are in propers/verified.md;
research/context.md settles what is said on Thursday 24 December 2026. The Alleluia is not said, because the day is
not a Sunday. The three orations have no scriptural locus.

## 3. The Missal's words and the biblical texts

Numbering: the psalm verses have the same numbers in the Vulgate and in the Hebrew once the psalm number is changed
(23 is 24; 79 is 80). The Greek numbers psalms as the Vulgate does. No appointed verse is missing in Torres Amat.

| Verse | Missal | Clementine | Greek and Hebrew | Torres Amat | What it changes |
| --- | --- | --- | --- | --- | --- |
| Ex 16:6-7, Introit and Gradual | *Hodie scietis, quia veniet Dominus, et salvabit nos: et mane videbitis gloriam eius* | *Vespere scietis quod Dominus eduxerit vos de terra Ægypti, et mane videbitis gloriam Domini* | Greek v. 7 agrees with the Vulgate: *πρωὶ ὄψεσθε τὴν δόξαν κυρίου* | «Esta tarde… os ha sacado…»; «el poder del Señor» for *gloriam* | Evening becomes today; a rescue already given becomes a coming and a saving |
| Sal 23:1, Introit verse | begins at *Domini est terra* | after the title *Prima sabbati. Psalmus David* | no difference of sense noted | the title stands in v. 1 | none |
| Sal 23:7, Offertory | *Tollite portas, principes* | *Attollite* | Greek has the rulers, *οἱ ἄρχοντες*; Hebrew bids the gates lift their heads and names no princes | «oh príncipes» | Who is spoken to; the entry of the King is common to all |
| Sal 79:2-3, Gradual verse | *appare* | *manifestare* | Greek *ἐμφάνηθι*, "be manifest"; Hebrew "shine forth". Greek and Hebrew have a shepherd where the Latin has *Qui regis* | «pastor de Israél»; «manifiéstate» | The Latin image is ruling, the Hebrew and Greek shepherding, and Torres Amat follows the latter. The Mass stops before *Excita potentiam tuam et veni* |
| Is 40:5, Communion | *et videbit omnis caro salutare Dei nostri* | *et videbit omnis caro pariter quod os Domini locutum est* | Greek *ὄψεται πᾶσα σὰρξ τὸ σωτήριον τοῦ θεοῦ*; the Hebrew agrees with the Clementine | follows the Clementine | What is seen: God's salvation, or that God has spoken |
| Rm 1:1-6, Epistle | adds *Domini nostri* at the end | without it | not separately compared, but for *ὁρισθέντος* in v. 4 (8.5) | «nuestro Señor» stands in v. 3; not in v. 6 | none |
| Mt 1:18-21, Gospel | omits *Christi autem generatio sic erat*; *mater Iesu* for *mater eius* | has both | not separately compared; v. 19 turns on the Fathers' sense of *δίκαιος* | has the clause and «su madre»; note on v. 19 | none |

Three notes.

- *Appare*, *Qui regis* and *Tollite portas* are not peculiar to the Missal. Cassiodorus comments a psalter that has
  all three, with *velut oves* where the Mass has *velut ovem*. Augustine has *appare*, but *Qui pascis*. The Latin
  Irenaeus has *appare* too, after *Qui sedes super cherubim* (III.11.8).
- *Nostri* in the Communion is in neither form of Is 40:5, nor in Lk 3:6. Is 52:10 and Ps 97:3 have *salutare Dei
  nostri*, and so do Jerome's paraphrase of Is 40 and Bernard (*In Adventu* V.1). No witness read says where the
  chant took it. The printed citation, Is 40:5, stands.
- *Principes* is not in every Latin text of Ps 23:7. The one Ambrosiaster comments has *tollite portas principis
  vestri*, the gates "of your prince", and so does the verse as Ambrose quotes it in *De mysteriis* 36 (8.6).

## 4. Reception, element by element

"C" carries a reading, "S" supports, "X" is context.

| Element | Witnesses read, with place | What they give |
| --- | --- | --- |
| Introit antiphon, Gradual respond | C Bernard, *In vigilia Nativitatis* III.1-7. S Rupert III.12-13; Honorius IV.103; Sicard V.5; Durandus VI.12.1-3; Guéranger; Schuster | The chant expounded as a chant |
| Ex 16:6-7 in its place | S Hilary, *Tract. myst.* I.38-40; Gregory of Nyssa, *Vita Moysis* II.367; Rabanus *In Exodum* (on v. 12); Ambrose, *De myst.* 44. X Augustine, *Locutiones* II.82, *Quaestiones* II.58-60; Ambrosiaster, *Quaest.* 95; Cornelius on vv. 6-7; Denis, arts. 32-33 | Manna as figure and test; found in the morning, the time of the Lord's resurrection (Hilary); type of the Eucharist (Ambrosiaster). Denis: evening the age of the Incarnation, morning the glory of the resurrection or the first light of grace |
| Sal 23:1 | C Gregory of Nyssa, *In ascensionem*; Ambrose, *In Luc.* II.36-37. S Augustine, *En.* 23.1-2; Bellarmine. X Eusebius, Theodoret, Cassiodorus; Athanasius, *Marc.* 3; *Expositiones* under his name; Ambrosiaster, *Quaest.* 111 | God comes to his own (Gregory); the world enrolled when Christ is born is Christ's and not Augustus's (Ambrose); the Church, or the world made his by the resurrection (Augustine, Cassiodorus); lordship by creation (Bellarmine, Athanasius, Ambrosiaster) |
| Collect | S Honorius IV.103 cites it with the chant; Guéranger; Schuster | Redeemer and Judge. No Father read expounds it |
| Rm 1:1-6 | C Augustine, *De praed. sanct.* 15.30-31, *Inchoata expositio* 1-7; Chrysostom, *In Rom.* 1; Irenaeus III.16.3, III.22.1. X Augustine, *Expos. quar. prop.* 1; Aquinas, *ST* III.24.1, *Super Rom.* 1; Ambrosiaster; Theodoret; Cornelius on vv. 1-6; Challoner on v. 4 | Two births; the word *prædestinatus*; grace for all nations |
| Sal 79:2-3a | C Irenaeus III.11.8; Augustine, *En.* 79.1-3 and 5.13, *Sermo* 46.23; Bernard, *Super Missus* IV.1. S Bellarmine (literal; why the people is called Joseph). X Cassiodorus; Eusebius; Theodoret; Hesychius; *Expositiones* under Athanasius's name | A prayer for the coming. Augustine takes *Excita potentiam tuam et veni*, which is not sung, of rising after the Passion (*En.* 79.3) |
| Alleluia (not said) | S Sicard, Durandus, Schuster | The purpose of the birth; with it sin begins to be expiated (Schuster) |
| Mt 1:18-21 | C Chrysostom, *In Matt.* 4; Augustine, *S.* 51.9-10, 16 and 30, *Ep.* 153.9; Jerome; Bede I.5; Bernard, *Super Missus* II.13-16, III.10-11; Chrysologus 145. S Irenaeus III.21.4, IV.23.1; Hilary; Ambrose *In Luc.* II.1-7; Cyril on Hab 3:2; Rabanus. X Cyril on Jn 8:39; Justin; Eusebius; sermon under Basil's name; Augustine, *De cons.* II.14-17, *De Gen. ad litt.* XII.21; Ambrose, *De myst.* 59 (the Virgin's conception and the font); Bernard, *Super Missus* I.2; Aquinas; Cornelius. For 8.3.2 only: Jerome, *Adv. Helvidium* 4 and 19; Bede *In Luc.* on 2:33; Chrysologus 175; Aquinas, *ST* III.28.1, 29.1 and 29.2; Leo XIII; John Paul II | Joseph's justice; the name; the two together (Augustine, *S.* 51.30); whether he is husband and father (8.3.2) |
| Sal 23:7 | C Gregory of Nyssa; Augustine, *En.* 23.7-9. S Athanasius, *Marc.* 8 and 26; Ambrose, *De myst.* 36; Bellarmine; Aquinas; Irenaeus IV.33.13. X Ambrosiaster, *Quaest.* 111; Cassiodorus; Eusebius; Theodoret; *Expositiones* under Athanasius's name; Denis | Which gates (8.6) |
| Secret | S Schuster | No Father read expounds it |
| Is 40:5 | C Jerome; Cyril III.4.19-20; Bernard, *In Adventu* V.1. X Eusebius, *In Isaiam* and *Eclogae* IV.17; Aquinas; Cornelius | The glory is the Word's |
| Lk 3:6, for the Communion's words | C Gregory, *Hom.* 20.7; Cyril *In Luc.* S Bede; Augustine, *Civ.* XXII.29 and *En.* 97.2; Irenaeus III.9.1; Chrysostom, *In Matt.* 10. X Codex Zacynthius 105-1 to 105-3; Cassiodorus on Ps 97:2-3; Cornelius on Lk 3:4-6; Ambrose *In Luc.* II.73 (does not expound "all flesh") | When all flesh sees (8.4) |
| Postcommunion | S Schuster. C Ambrose, *De myst.* 53, on the Eucharistic body only | No Father read expounds it |

### 4.1 The passages in their chapters

- **Ex 16.** The people complain of hunger a month after leaving Egypt. Moses and Aaron answer with vv. 6-7; v. 7
  gives the reason, "for he has heard your murmuring", and v. 8 names meat at evening and bread in the morning. The
  glory appears in a cloud at v. 10, before the bread. The verse therefore does not simply equate the glory with the
  manna; that the manna showed God's power is the explanation of Cornelius and Denis.
- **Ps 23.** The Lord's ownership of the world (vv. 1-2), the question who may go up (vv. 3-6), the twofold call to
  the gates (vv. 7-10). The Mass sings the first verse and the first call.
- **Ps 79.** A people whose vineyard is broken down asks three times to be restored. The Mass takes the opening
  appeal.
- **Is 40:1-11.** Comfort; a voice; a road made level; the glory revealed; then "Behold your God" and the shepherd.
- **Rm 1:1-17.** The greeting closes at v. 7, after the lesson. Vv. 16-17 state the gospel as God's power to save.
- **Mt 1.** The genealogy ends with Joseph "the husband of Mary, of whom was born Jesus". The lesson tells why it is
  put so. Vv. 22-25 (Emmanuel; Joseph's obedience) are not read.
- **Resemblances only:** Is 35:4 and Is 33:22 with the chant's *salvabit*. No witness read derives the chant from
  them.

## 5. Spanish for the Fathers

**Quoted from published Spanish** (texts matched letter for letter by script; research/renderings.toml):

| Author and work | Edition and licence |
| --- | --- |
| Bernard, *In vigilia*, *In Adventu*, *Super Missus est*; Chrysologus 145; Jerome on Matthew and on Isaiah; Irenaeus; Augustine, *Ep.* 153; Gregory the Great 20; Hilary on Matthew and *Tract. myst.* | Sabbatismus (Inversiones San Juan Diego), 2026, CC BY-SA 4.0. No individual translator is named |
| Augustine, *De civitate Dei* XXII.29 | José Cayetano Díaz de Beyral, public domain |

**A Spanish translation exists and was read, but is not quoted:**

- Athanasius, *Ad Marcellinum* 8, tr. Capboscq (2022), CC BY-NC-SA: the non-commercial term keeps it out. Our
  rendering stands, and agrees with it.
- Cassiodorus on Ps 23 and 79, tr. Bermúdez Bermejo: rights unresolved. Paraphrased.
- Chrysostom, *In Romanos* 1, at eusebeia: made from English. Not used; our rendering is from the Greek. The page
  now served is 420,319 bytes and is not the registered state.

- Justin, *Diálogo con Trifón* 78, tr. Daniel Ruiz Bueno, revised at the monastery of Los Toldos (El Testigo Fiel):
  rights restricted. Paraphrased (8.3.1).
- Aquinas, *Suma de teología* III, q. 24, a. 1 (BAC, vol. V, pp. 237-238): rights restricted. Paraphrased.

**A Spanish translation exists and was not read:**

- Augustine, *Sermo* 51, *De praedestinatione*, *Sermo* 46, *Enarrationes* 23 and 79 (BAC, augustinus.it): the site
  refused automated fetches (HTTP 999) on 30 December 2026. It was not asked again. The registered states are
  restricted. *Enarrationes* 5 and 97 belong to the same Spanish edition and were not asked for at that site.
- Chrysostom on Matthew, tr. Ramírez Torres (clerus.org): HTTP 502 twice. Tr. Ruiz Bueno: registered restricted. On
  Romans, two copyright translations (Bejarano; Merino): registered restricted.
- Ambrose, *De mysteriis* and *In Lucam*, and Gregory of Nyssa, *Vita Moysis*: copyright editions, registered
  without a text that may be read here.
- Cyril on Isaiah (El Testigo Fiel): registered as Office excerpts; not opened, since none is registered for Is 40.
- Eusebius on Is 40 (El Testigo Fiel): registered as an Office excerpt, rights unresolved; not opened, the Greek
  having been read.
- Athanasius, *Ad Marcellinum*, tr. Arnaldos (mercaba): registered; not opened, Capboscq having been read.
- Cornelius: the registered Spanish was made by Claude and is not a published witness.

**No Spanish was found** in the library for Bede *Hom.* I.5 and *In Lucam*; Gregory of Nyssa, *In ascensionem*;
Cyril on Is 40 and on Lk 3; Augustine, *Inchoata expositio*; Rabanus; Aquinas on the psalms, Romans, Matthew and
Isaiah; Bellarmine; Ambrosiaster; Rupert, Honorius, Sicard, Durandus; Denis. Where these are quoted it is in our own
rendering. The web was not searched for each of them.

**One defect in a source.** The Sabbatismus Spanish of Jerome on Is 40:3-5 stops at «en quien me he complacido». The
Latin goes on, from *Et omnis caro vidit salutare Dei* to *salutare Dei videre mereamur*: the lines in which Jerome
turns to his hearers. They are rendered here from the Latin, read on the page image of PL 24:401-402.

**No lawful Spanish at all** was found for the Collect, the Secret, the Postcommunion or the Alleluia verse. The
Introit antiphon exists in Spanish only as Bernard quotes it, without *et salvabit nos*. The Communion as sung is in
no Spanish Bible used here: Torres Amat's Is 40:5 lacks *salutare Dei nostri*, and Lk 3:6 and Is 52:10 may be cited
only as themselves. The studies describe these texts and compose no Spanish for them. Vilariño (1923) does not have
this Mass.

### 5.1 Sources that were bound in English

Settled on 30 December 2026, iteration 2. Fifteen of the 237 bindings were in English. Thirteen have been replaced,
by eleven; two stay. The rule was: the original where it is held, otherwise the published Spanish.

| Bound until now in English | Held in the library | Now bound, and read |
| --- | --- | --- |
| Irenaeus III.9-11, Ante-Nicene Fathers | Latin beside Spanish, Sabbatismus EPUB, 23 December 2026 | The Latin of all the sections used here |
| Justin, *Dialogue* 78, Ante-Nicene Fathers | Spanish, Los Toldos. No Greek is held | The Spanish |
| Aquinas, *ST* III.24.1 ad 2 and ad 3, English Dominicans (two) | Spanish, BAC. No Latin of this question is held | The Spanish, the whole article |
| Eusebius on Ps 23 (two) and Ps 79, English of Sophia Scriptura | Greek, PG 23, the same passages | The Greek |
| Eusebius on Is 40:3-9, the same | Greek, PG 24, the same passage | The Greek |
| Schuster, *The Sacramentary* I | Italian, Marietti 1933, vol. II | The Italian, on page images |
| Guéranger, *The Liturgical Year* I | French, Oudin 1911, *L'Avent* | The French |
| Augustine, *S.* 51.16-21 and 26-30, NPNF (two) | Latin of the whole of PL 38, as optical text, in a file registered under *Sermo* 185 | The Latin, read in that text; §30 was already bound from the page, and since then §§16-21 and 26-29 are too |
| Augustine, *En.* 5.13, NPNF | Latin, Wikisource after Migne | The Latin, now a passage |
| Gregory of Nyssa, *In ascensionem*, McCambley | Greek and Migne's Latin, bound already. No Spanish | **Stays.** It is bound as the record of what this translation loses (8.6), and is never cited |
| Challoner on Rm 1:4 | — | **Stays.** English is its original; no Spanish is held |

What changed when the originals were read:

- *Schuster* on the Secret (7.1), and on the Gradual, where the table in section 7 had said more than he does.
- *Irenaeus.* Two statements made here were wrong: that no Latin of him is held, and that his "destined" is known from
  the Spanish alone (8.5). The six Spanish sentences in renderings.toml agree with the Latin.
- *The rest* say in the original what was reported here from the English.

**Added in iteration 3, and settled since.** Jerome, *Adversus Helvidium* 4 and 19, was first bound in the English of the
Nicene and Post-Nicene Fathers, because the library had registered no other text of it. The source-registration stage
then registered both chapters in Latin from the page (PL 23:185-188 and 203), and the Latin took the place of the
English. The two texts number the end of the work differently: the last sentence cited is in chapter 19 in the Latin
and 21 in the English. The English also leaves out the quotation of Lk 2:33 in chapter 4.

No guide should name an English edition for any of these except Challoner. The chronology cites the introductions of
the New American Bible, in English; they belong to the shared corpus and are not bindings of this guide.

## 6. Standing of the witnesses

From `src/sources/inventories/author-standing-v1.toml`.

- **Fathers:** Irenaeus, Athanasius, Hilary, Ambrose, Jerome, Augustine, Chrysostom, Cyril of Alexandria, Gregory of
  Nyssa, Peter Chrysologus, Gregory the Great, Justin, Bede. **Doctors:** Bernard, Aquinas, Bellarmine; Bede too.
- **Saint:** Rabanus. **Blessed:** Schuster. **Servant of God:** Guéranger.
- **Ecclesiastical writers:** Ambrosiaster, Eusebius, Hesychius, Cassiodorus, Rupert, Honorius, Sicard, Durandus,
  Beleth, Denis, Cornelius, Challoner. They support or give context, and carry nothing.
- **Papal teaching:** Leo XIII, *Quamquam pluries* (1889), and John Paul II, *Redemptoris custos* (1989). They are
  used in 8.3.2, for what was taught later on Joseph. They carry no reading.
- **Censured:** Theodoret, context only. Origen and Didymus were not used.
- **Disputed works:** the *Expositiones in Psalmos* under Athanasius's name and the sermon *In sanctam Christi
  generationem* under Basil's. Context only, and never cited as theirs without saying so.

## 7. The commentators on this Mass

"—": the element is not mentioned. The first four were read in Latin, Guéranger in French and
Schuster in Italian.

| Element | Rupert III.13 | Honorius IV.103 | Sicard V.5 | Durandus VI.12 | Guéranger | Schuster |
| --- | --- | --- | --- | --- | --- | --- |
| Its own heading | *De officio ejusdem diei*, following III.12, *De officio in vigilia natalis Domini* | *De vigilia Nativitatis Domini* | *In vigilia natalis Domini* | *De vigilia natiuitatis Domini* | *XXIV décembre. La Vigile de Noël* | *Vigilia del Natale del Signore. Stazione a Santa Maria Maggiore* |
| Introit | from Exodus with small change; today faith, morning glory | this life, the life to come | three applications; the last is truer | from Ex 16; the last application | treated as the Invitatory | manna and coming |
| Its psalm | fits the day in everything | — | how great he is | how great he is | printed | — |
| Collect | — | cited | also at Vespers | — | the Judge | two comings |
| Lessons | Epistle: David's seed | two lessons, a prophet and the Apostle | Epistle, Gospel | some prefix *Propter Sion* | Epistle | Epistle |
| Gradual, verse | Jews and Gentiles | birth promised, seen on the last morning | dispersed Israel | dispersed Israel | printed | the longed-for coming (*parusia*) |
| Alleluia | — | only on a Sunday | born to save; some sing *Ave Maria* | as Sicard | printed | Sunday; the expiation of sin begins, and the manger condemns pride |
| Gospel | manna by the gate, Mary | the birth at hand | the betrothal | the betrothal | the Name | Mary's purity, Joseph's humility, the Name |
| Offertory | vices removed, virtues raised; a King comes to fight | the birth at hand | how great he is | how great he is | printed | gates of eternity |
| Secret | — | — | — | — | printed | expounded |
| Communion | joined to the Introit | the second coming | same as the Introit | same as the Introit | the Eucharist | all people see |
| Postcommunion | — | — | — | — | printed | breath for the burdened |

**Comparison with 1962.** By their headings all six treat this same day. Where these authors name a chant or lesson
of the Mass it is the 1962 one, with three exceptions: Honorius's two lessons, Durandus's *Propter Sion* in some
churches, and the Alleluia *Ave Maria*, reported by Sicard and Durandus. Beleth (68) knows a proper Mass and collect
of the Vigil and expounds no text of it. Bernard's third Vigil sermon and Bede's homily I.5 are homiletic witnesses
of the day, the first on the chant and the second on the Gospel.

### 7.1 What Schuster says, from the Italian

*Liber Sacramentorum*, vol. II (Turin-Rome: Marietti, 1933), pp. 147-151, read on page images. Rights unresolved:
everything below is paraphrase, and a study may paraphrase but not quote.

- **The Mass** (p. 147). Strictly it ought not to exist: the old Mass of the vigil was the one celebrated in the
  night. He compares today's with the Mass of preparation that the Greeks say on the day before a feast.
- **Introit** (pp. 147-148). The manna was a figure of the incarnate Word, the true food of souls. He is said to come
  down from heaven because his conception is not nature's work but the Holy Spirit's.
- **Collect** (p. 148). As we go out gladly to the Redeemer, humble and mild as a child, may we be able to await him
  when he comes as judge. He calls both comings *parusie* and says that they are closely joined in one plan.
- **Epistle** (p. 148). Foretold by the prophets, brought about by the Holy Spirit, of David's line; two natures in
  one person.
- **Gradual** (p. 149). The faithful soul hastens by its desires the hour of the *parusia*, when the shepherd of
  Israel will appear to his people. He does not say here which of the two comings he means.
- **Alleluia** (p. 149; on a Sunday). He expounds the verse too. With the birth of Jesus the expiation of sin and the
  redemption of humanity begin. The manger, the poor cloths, the hay and the cave condemn human pride, sensuality
  and independence, and teach the reader to prize the Child's poverty; he points to 2 Cor 8:9. This is support
  only: the Alleluia is not said in 2026.
- **Gospel** (pp. 149-150). Joseph sees that Mary is with child and cannot enter into the mystery. The sacred
  interpreters, he says, teach that he was wholly convinced of her purity; and in his humility he thought himself
  unworthy to keep her in his house. Joseph was chosen so that his person might give the birth standing before the
  world. He is to hold the place of a father to the only-begotten Son, to take the title at once and to exercise a
  father's authority in the heavenly Father's name. The first act of that authority is to give the name Jesus, and
  in the name is the whole programme of the redemption (8.3.2).
- **Offertory** (p. 150). The gates of eternity, shut after the first sin, open for the Saviour's entry in triumph.
  Redeemed humanity begins to be glorified when its head stoops to take our nature.
- **Secret** (p. 150). **We run ahead of the birth with our desires**, and ask to receive with joy, one day in heaven,
  the eternal reward from him who is born. The Italian noun is *voti*, desires or longings. The English translation
  has prayers there, and the study followed it with «oraciones». Christ is born not for himself but for us,
  that we may be reborn for heaven.
- **Communion** (p. 150). All humanity will see the Saviour clothed in flesh; religion is no longer one people's.
- **Postcommunion** (pp. 150-151). Humanity, weighed down for centuries under the yoke of sin, asks for at least a
  short breath in its race to eternity. News of the Liberator's birth widens its heart; it no longer pants like one
  condemned, but has the heartbeat of a son, who by the Eucharist feels the blood of the incarnate Word in his veins.

*For the Secret*, a study may say in Spanish that we run ahead of the birth «con nuestros deseos», as a paraphrase and
without quotation marks. It should cite *Liber Sacramentorum*, II, p. 150, and for the Postcommunion pp. 150-151.

*Guéranger*, *L'Année liturgique. L'Avent* (Paris-Poitiers: Oudin, 1911), pp. 592-605, says in French what the table
reports: the Introit's words at the Invitatory, with the manna and Bethlehem as house of bread (p. 596); the Judge in
the Collect, for the last time (p. 600); the Epistle (p. 601); the Gospel and the name (pp. 602-603); the Eucharist at
the Communion (p. 604). His French of the Secret has *par nos vœux*, near Schuster's word; he does not comment on it.

## 8. Difficulties and disagreements

### 8.1 The source of the Introit

Rupert and Sicard: from Exodus, *parva mutatione*. Durandus: taken over from Ex 16. The Missal prints *Exodi 16, 6
et 7*. Bernard explains why the change is no loss (III.1). No dispute was found, and none should be reported.

### 8.2 Which coming, and which morning

- *The coming.* The healer (Bernard §1); the Judge (Bernard §3); the living bread that has come down (Rupert III.13,
  Sicard, Durandus); the birth (Rupert III.12, on the same words in the night Office).
- *The morning.* The eternal day (Bernard §2, §7); the resurrection's glory (Rupert); the life to come (Honorius);
  the revelation of glory (Sicard's third sense, *verius*; Durandus). Sicard's first two senses are the time of
  grace, and those who were at the Saviour's birth. Durandus's literal morning is said of the verse of
  *Sanctificamini*.
- On Exodus, not the chant: Denis has the glory of the resurrection, or the first light of grace, or literally the
  women at the tomb; Rabanus, on v. 12, the resurrection. **Hilary** (*Tract. myst.* I.39-40) puts the morning, when
  the manna is found, at the time of the Lord's resurrection, and the evening in unbelief and the world's desires
  until the end of the age; the sun that melts what was hoarded is Christ returning to judge. So the manna does not
  give him a morning of the Nativity.
- **Bernard, *In Adventu* V.1**, has a third coming between the two: hidden, in which only the elect see the Lord
  within themselves. He says of the first that they saw him and hated him; "all flesh will see" is said of the last.
- **How far today's knowledge reaches.** For Bernard (III.3) it is not everyone's, nor even many people's. "What the
  Church knows today" is this record's wording and not his.
- Bernard II.8 prays for heaven's tomorrow and for the nearer one, on the word *cras* of another Office text.
- *What turns on it:* interpretations.md, reading 1, items 2 and 3.

### 8.3 Joseph (Mt 1:19)

- *He suspected her:* Chrysostom; Augustine, *S.* 51 and *Ep.* 153.9. In passing: Justin; Cyril, on Hab 3:2. On Jn
  8:39 Cyril says only that Joseph did not at first know how the dispensation had come about, and wished to send her
  away; the suspicion he reports there is the Jews'. This record cited both places for Joseph's suspicion until
  iteration 3.
- *He knew her innocent and did not know how she had conceived:* Jerome; Bede, who adds that he believed Isaiah's
  prophecy of her; Peter Chrysologus.
- *He drew back from what was holy:* Bernard II.14, as the Fathers' opinion. Rabanus (PL 107:749): he recognised a
  great mystery in her and thought himself unworthy. Migne marks these sentences *(Orig.)*. Context: Eusebius, *Ad
  Stephanum* 1; the sermon under Basil's name; Schuster.
- *They do not say:* Hilary, Irenaeus and Ambrose. Ambrose teaches what a just man does who finds his wife's
  disgrace, and says that Joseph would have avenged it had he not acknowledged the mystery. His words on the temple
  of the Spirit are on v. 25.
- *Rabanus crosses the line between the second and third.* He has the prophecy with Bede and the unworthiness with
  Bernard. The three positions are an ordering made here, not a list the Fathers drew up. Aquinas counts two.

- *Schuster* stands with the third view but shares the second's ground: Joseph was convinced of Mary's purity, and
  thought himself unworthy (7.1).

#### 8.3.1 Justin, from the Spanish

*Diálogo con Trifón* 78, 3-4, tr. Daniel Ruiz Bueno, revised at the monastery of Los Toldos. The chapter was read
whole. Rights restricted: paraphrase only.

- **78, 3.** Joseph, betrothed to Mary, had at first wished to send her away, thinking that she had conceived by a
  man. In a vision he was ordered not to do so, and the angel told him that what she had conceived was of the Holy
  Spirit.
- **78, 4.** Full of fear, he did not send her away. Then comes the census and the journey to Bethlehem.

It is said in passing: the chapter is about the Magi and the prophecy of Isaiah. Justin does not call Joseph just here
and gives no reason for his wish beyond the suspicion. The Spanish agrees with what had been taken from the English.

#### 8.3.2 Is Joseph Mary's husband, and the child's father?

The authors of reading 2 contradict each other here, and they do so from the same verses. **No author read says that
Joseph begot the child.** The dispute is whether, that being so, he may truly be called husband and father. The places
were read whole.

| Author and place | Husband of Mary? | Father of the child? | What he means by it |
| --- | --- | --- | --- |
| **Augustine**, *S.* 51.9-10, 16, 21, 26, 30 | Yes: Scripture says so on an angel's authority (§16); conjugal love makes a wife, not desire (§21) | Yes, and the more firmly the more chastely (§30) | A father by charity and not by flesh: *pater non carne, sed charitate firmatur*. He keeps a father's authority, since he is told to name the child. "As was supposed" (Lk 3:23) touches only the common belief that he had begotten him |
| **Bernard**, *Super Missus est* II.15 | No: called so because he had to be thought so | No: he deserved to be called father, not to be it | *Nec vir ergo matris, nec filii pater exstitit*. By a sure and necessary dispensation he was for a time called and held to be both. He too quotes Lk 3:23. He does not say what a true father would be. In II.16 the name is an honour from God, and Joseph is the mother's comfort and the one who fed the child |
| **Jerome**, *Adv. Helvidium* 4 and 19 | Guardian rather than husband: *custos potius fuit, quam maritus*. He also speaks of a virginal marriage | Not truly: *Non quod … vere pater Joseph fuerit Salvatoris*. All thought him so, and this kept Mary's good name. He deserved to be called father of the Lord | The evangelists speak as people spoke, *quæ vera historiæ lex est*, "which is the true law of history". Those last words are doubtful: Vallarsi, whose text this is, did not find them in the Verona manuscript and suspects another pen than Jerome's (PL 23:187-188, note d). Without them the sense stands |
| **Hilary**, *In Matt.* 1 | Betrothed, she received the name of wife. Afterwards she is called the child's mother and not Joseph's wife, *quia non erat*. He says this of Mt 2:13 and 20 and of a verse of Luke, not of Mt 1:20. He speaks too of a marriage in virginity | He does not say | Known as wife, not united: *Cognoscitur enim, non admiscetur* |
| **Chrysostom**, *In Matt.* 4 and 5 | "Wife" means betrothed. God gives her to him to live with, not for marriage (hom. 4). He was thought to be her husband (hom. 5) | To give the name is proper to a father, and that is given to him; he is to show the child a father's care. Yet the angel does not say "she will bear *to you*", lest anyone suspect that he is the father (hom. 4) | A father's office and care, without begetting |
| **Bede**, *Hom.* I.5, and *In Luc.* on 2:33 | He takes her as wife in name only, *solo de nomine*, though the wedding was celebrated; they are just spouses (hom.) | Both answers: thought father by all, in Jerome's words, and with "the true law of history" among them; and yet he can be called father in the same way as he is rightly understood to be husband, by the bond of marriage without bodily union (*In Luc.*) | The second answer is the one Aquinas quotes as Augustine's |
| **Chrysologus**, *S.* 145 and 175 | By divine law a betrothed woman is called wife (145). Husband in name only, spouse in conscience (175) | He does not say | — |
| **Ambrose**, *In Luc.* II.5 | The celebration of the wedding attests a marriage | He does not say | — |

- **What the two mean.** Both deny begetting. Augustine calls "father" the man whom conjugal love and a father's
  authority join to the child. Bernard gives Joseph the name, the honour and the service, and denies him the thing.
  So the contradiction is about what makes a husband and a father. It is a real one all the same: Augustine says
  *maritus erat* and *pater est*, Bernard *nec vir* and *nec pater*. Bernard does not say that he is
  contradicting Augustine.
- **Aquinas** (*ST* III, q. 28, a. 1, ad 1) gives Bede's first answer and then, with *vel*, Augustine's, and does not
  choose. In q. 29, a. 1 Joseph is called father as the one who brings the child up, *quasi nutritius*. In q. 29, a. 2
  he decides for a true marriage: its form is an indivisible union of souls; it was not consummated; and it had its
  further perfection in the child's upbringing. He explains Jerome's *maritus* of the consummated marriage. He does
  not discuss Bernard. In the reportatio on Matthew he has a true marriage at v. 16, but at v. 20 says that she is
  called wife because of the betrothal.
- **Cornelius** on Mt 1:18 lists authors for a betrothal only (Hilary, the sermon under Basil's name and others) and
  for a true marriage (Jerome, Chrysostom hom. 4, Ambrose and others), and holds the second. He explains Chrysologus
  175 and Bernard's *non quia maritus* of a marriage not consummated. **This is his report and his explanation.**
  Jerome's and Chrysostom's own words, read here, do not support his list so simply; the others on it were not
  checked, except those in the table above.
- **Later teaching, as far as it was read.** *Leo XIII*, *Quamquam pluries*: Joseph was Mary's husband, joined to her
  by the bond of marriage, and father of Christ "as was supposed"; guardian of the Son of God, held by people to be
  his father, he governed the holy house as if with a father's power. Near the end of the same paragraph he calls him
  husband of Mary and father of Jesus Christ, without the qualification. *John Paul II*, *Redemptoris custos* 7: the
  marriage is the juridical ground of Joseph's fatherhood, for which he quotes Augustine's *Sermo* 51 and Aquinas III,
  q. 29, a. 2; 21: Joseph is the father, not by generation, and yet not only in appearance or as a substitute, but with
  the full truth of human fatherhood. Sections 3, 7, 8 and 21 were read; a search of the whole page finds Bernard named
  once, in a note, for II.16 and another point. **So on the marriage both popes stand with Augustine and Aquinas. On
  the word "father", John Paul II stands expressly with Augustine; Leo XIII mostly keeps Luke's "as was supposed".**
- **Not counted here.** Irenaeus III.16.2 and IV.23.1 deny only that Joseph begot the child, and Augustine denies that too.
- *Schuster* (7.1) has Joseph hold the place of a father, with the title and the authority. He does not discuss the
  question.
- *What turns on it:* interpretations.md, reading 2, second difficulty.

This is a list of the places read and not of all that these authors wrote on Joseph.

### 8.4 When all flesh sees God's salvation

- *In the Word made visible:* Irenaeus III.9.1; Cyril; Jerome, at the Jordan, as Eusebius in context. *In Christ, whom
  Simeon took in his hands as an infant:* Augustine, *En.* 97.2, who quotes Lk 3:6 and says that this salvation was
  made known not to a part but to all. In context, Cassiodorus on Ps 97:3 hears the same clause fulfilled when the
  Creator became man, and seen by faith, since few saw him with their eyes.
- *In the gospel preached to the nations:* Chrysostom, *In Matt.* 10; Cyril *In Lucam*.
- *At the Judgment:* Gregory 20.7; Bede; Bernard, *In Adventu* V.1. Their reason, where given, is the word "all".
- *Both, seen in the body then and seen again:* Augustine, *Civ.* XXII.29. In *En.* 97.3 he goes from the one to the
  other as from faith to sight. So he stands both here and under the first answer, and does not contradict himself.
- In context, Cornelius on Lk 3:6: seen with the eyes of the body, and still more of the mind.
- Aquinas on Is 40:5 reports the coming in the flesh and, *vel*, the day of judgment.
- *What "flesh" is.* For Gregory and Bede it is every human being, the reprobate included; for Cyril every human being,
  no longer Israel alone. Jerome limits it: it is called flesh because it did not yet have the Holy Spirit, and the
  flesh that sees is that of which Joel says "I will pour out my spirit". So Jerome is not to be cited for a sight
  that all have without exception.
- These places are on Isaiah, Luke, Matthew and Psalm 97. Of the Communion chant, Rupert joins it to the morning of
  glory and Honorius calls it the second coming; Sicard and Durandus say that it means the same as the Introit.

### 8.5 *Prædestinatus* (Rm 1:4)

- *Shown:* Chrysostom, reading *ὁρισθέντος*.
- *Predestined to be manifested:* Ambrosiaster.
- *Predestined to be God's Son, without merit, from the first moment of his human being:* Augustine, *De praed.
  sanct.* 15.30-31; Aquinas. In *Super Romanos* 1, lect. 3, Aquinas says that the sense "predestined to be made known"
  takes the word loosely, for *foreknown*. That is Ambrosiaster's sense, though he does not name him there.
- **Is the resurrection a sign that he is the Son?** Chrysostom counts it among the proofs: Christ first and alone
  raised himself. Augustine, *Inchoata expositio* 5, denies that Christ appears as God's Son by the resurrection
  itself, *cum et cæteri mortui resurrecturi sint*; what shows his dignity is that he was marked out to rise before
  the others and as their head. Each speaks of something different: Chrysostom of one who raises himself, Augustine
  of rising, which others will share. A study that calls the resurrection a proof says so in Chrysostom's name.
- *Tied to the resurrection, as first-born from the dead:* Irenaeus III.16.3. His Latin quotes Paul with
  *prædestinatus*, and in his own sentence says *destinatum*: Son of God in power, from the resurrection of the dead,
  *ut sit primogenitus mortuorum*. *Predestined "from the
  resurrection of the dead", as first of those who rise to life:* Augustine, *Inchoata expositio* 5 (about 394, says
  the note in PL 35). He gives another word order first and calls this one *certior et melior*. In *Expos. quar.
  prop.* 1 he explains the phrase of the Spirit given after the resurrection. He insists in §4 that as Word Christ
  is born and not made.
- In context, Cornelius sets out the opinions. *Shown*: he names Chrysostom, Theophylact, Oecumenius, Theodoret and
  Toledo. *Predestined to be manifested*: Ambrosiaster. He himself prefers *predestined*, with Augustine. He also
  reports Anselm and Salmeron: predestined to be Son of God in the power and glory of the resurrection. Challoner's
  note has both: predestined, as man, to be the Son of God, and declared to be so. Of those Cornelius names, only
  the ones listed in section 4 were read in their own works.
- No author read says that Jesus became God's Son at Easter, as if he had not been so before. The Anselm whom
  Cornelius quotes speaks of the Son's *humanity* made immortal, and says in the same sentence that by his divinity
  he is always God's Son by nature. Augustine's two places differ on what the word attaches to, not on who Christ
  is. A study that cites Augustine should say from which work.

### 8.6 The gates (Sal 23:7)

- *Heaven's, at the ascension:* Athanasius, *Marc.* 8 and 26; Ambrose; Bellarmine; Irenaeus IV.33.13; Eusebius,
  Theodoret and the *Expositiones* under Athanasius's name in context. Bellarmine goes further: on the title he says
  that the psalm plainly proclaims the ascension and not the resurrection. That goes against Augustine, who reads the
  psalm of the glorified Lord after the resurrection, and leaves no room for Gregory's first entrance.
- *Two entrances, into the world and into heaven:* Gregory of Nyssa.
- *The heart:* Augustine at v. 7. The King who enters has already risen; at v. 9 he goes up to plead for us, and the
  gates spoken of are still in human souls. Rupert, on this Mass, has the same direction.
- *The world, by faith, when idolatry is put away:* Aquinas. Cassiodorus: hearts that receive the King by faith; the
  everlasting gates are the gifts that came with Christ, baptism among them.
- *The devil's, to be taken away:* Ambrosiaster, *Quaest.* 111, in context. His Latin is *tollite portas principis
  vestri*. Holy angels tell the hostile powers to remove the gates of their prince, which are unbelief and the
  deceit of idolatry, so that faith in the one God may be brought in, in Christ. The everlasting gates are faith,
  hope and charity. He is near Aquinas in the sense. Ambrose quotes the verse in the same form, *principis vestri*, in
  *De mysteriis* 36, but of the angels who doubted when Christ rose and went up, so he does not share the sense.
- *The lower world, then heaven:* Denis; the Gloss, as Aquinas reports it.
- *The birth at hand:* Honorius, of the Offertory, without expounding the verse.
- Among these, only Gregory reads v. 7 of the Lord's coming down to the world. That is said of the passages read.
- *V. 1 is another matter.* Gregory and Ambrose both say it of the Lord who is born or seen on earth. In context,
  the *Expositiones* hear in it the kingdom over the nations that the Word took when he came among us. **Augustine**
  (*En.* 23.1-2) places it later: the earth is the Lord's when the glorified Lord is announced to all nations for their
  faith, and the world becomes his Church. So "a world that is already his" at the birth is Gregory's and Ambrose's,
  and not Augustine's.
- *And the throne.* Bernard, *Super Missus* IV.1, says that David's throne as promised to Christ is not earthly but
  heavenly, and quotes "My kingdom is not of this world" (Jn 18:36). He is no witness for the world as the realm the
  King takes at his birth.

**Gregory's *κάθοδος*** can mean a going down or a return. This record takes the first entrance as a coming down, on
the Greek of PG 46:692-693: the first gates are kept by angels who guard human life, and the second are
*ὑπερκείμεναι*, above; the Lord *brings himself down* to the angels' nature on the way; the battle is still to come;
and only after *πάλιν* has the cross been set up. Migne's Latin takes the word of a return, and McCambley's English
loses the first entrance (both read again here), so neither may be cited for this point. The critical edition (GNO IX)
was not consulted. The guide states it as Gregory's sense in context.

**A caution on Cassiodorus.** His exposition of Ps 23:8-10 argues against the Jews in harsh terms. A study that
names him for *appare* need not and should not carry that over.

**A caution on Ambrose.** *In Lucam* II.36-37 also sets the Church's census against the synagogue's, and turns to
the Goths and the Arians. What is used here is the sentence on the census and the psalm. He is commenting on Lk
2:1-5, and says nothing of the Introit or of this Vigil.

## 9. Chronology

`research/chronology.toml`, `chronology-annotations.tex` and `chronology-table.tex` were generated by `tools/tpt
proper-chronology` from the shared corpus and inspected row by row. No shared chronology file was changed.

- Introit and Gradual: Ex 16:6-7 as a narrated event of the second month after the Exodus. Ps 23:1 and 23:7: David
  by traditional attribution, disputed, with the occasion unresolved and a bound for composition. Ps 79:2-3:
  occasion unresolved, with a bound for composition.
- Epistle: composition, about A.D. 57-58. Gospel: composition proposals; the date of the dream is unresolved and no
  year is claimed for it.
- Communion: Isaiah's ministry by traditional attribution, and the prophecy's setting toward the end of the Exile.
- The orations and the Alleluia have no locus and no row.
- **Limit.** The chant's words are not those of Exodus, and the Communion's second clause is the Greek form. The
  dates are the biblical passages' and not the chants'.
- The generated table's wording is English; it comes from the corpus. It was not altered (section 11).

## 10. What became of the counterpart's leads

**Verified again and kept:** the three readings and their questions; Bernard III and II.8; Jerome, Cyril,
Chrysostom, Augustine, Bede, Chrysologus, Hilary, Ambrose, Gregory of Nyssa, Athanasius, Aquinas, Bellarmine at the
places cited; the commentators; the three views of Joseph; the reading of *κάθοδος* from the Greek.

**Changed:**

- *Rabanus on Mt 1:19* was known to the counterpart through the *Catena* and Aquinas, as Bede's view. He was read
  here in PL 107. He holds both Bede's reason and the unworthiness, so he supports the third view.
- *Rm 1:4 in Augustine* now has a second place, with another construction (8.5). The counterpart gives one.
- *Rm 1:5*, Augustine's grace "with all the faithful", was called an editorial extension; he says it on the verse in
  the *Inchoata expositio*.
- *When all flesh sees* is a disagreement the counterpart does not set out. It has Jerome and Cyril on the
  Communion's words.
- *A coming asked for in the Gradual verse*: the counterpart rests this on Augustine, with Eusebius. Irenaeus and
  Cassiodorus are now added.
- *Irenaeus*, a supporter there, carries reading 3 here.
- *Sal 23:1* had only Gregory of Nyssa for the Lord's coming to what is his. Ambrose is now beside him.
- *Joseph's justice and the name* were joined by the study alone. Augustine joins them in *Sermo* 51.30, for a
  purpose of his own (interpretations.md, reading 2).
- *The rights ledger* now has permitted rows for eight elements (propers/verified.md).

**New here:** Bernard, *In Adventu* V.1 and *Super Missus* IV.1; Irenaeus III.9.1-2, III.11.8, III.16.2-3, IV.23.1,
IV.33.13; Augustine, *Civ.* XXII.29, *Ep.* 153.9, *Inchoata expositio* 1-7, *Expos. quar. prop.* 1; Gregory 20.7;
Bede and Cyril on Lk 3:6; Chrysostom, *In Matt.* 10; the Zacynthius scholia; Cassiodorus on both psalms; Denis on Ex
16 and Ps 23; Rabanus on Mt 1. Added in iteration 1: Ambrose, *In Luc.* II.36-39; Augustine, *S.* 51.16-21 and
26-30, *En.* 97.2-3 and 5.13; Ambrosiaster, *Quaest.* 95 and 111; and the context passages that
follow them in source-bindings.toml. Added in iteration 3, for 8.3.2: the bindings from 241 on.

**Dropped:** English versions, first as translation controls and then, in iteration 2, as sources wherever the
original or a Spanish translation is held (5.1); Augustine, *Sermo* 82, whose point *Sermo* 51 and *Ep.* 153 make;
Didymus and Origen, from which the counterpart drew nothing (nor did it from Hesychius and Eusebius's *Eclogae*, which
are bound here for context); the 1921 translator's note on the Introit; the bibliography on Gregory's sermon known
only by abstract.

## 11. For the source-registration stage, and observations

**Registered on 30 December 2026 by the source-registration stage of this run.** Each source bound has a row in
research/source-dispositions.toml. Iteration 2 of that stage, the same day, added the rows for the 36 bindings that
came from the comparison in 13.1, and the passage and two page images of *Sermo* 51.30. Iteration 3 is told below.

- *English, for the Catena and not for this guide:* Augustine, *Inchoata expositio* 4-6, *Expos. quar. prop.* 1 and
  *Ep.* 153.9, in the machine translation of Sophia Scriptura (CC0). Nothing here rests on it or quotes it.
- *Passages with Scripture edges, Spanish:* Bernard II.8 and III.1-7 and 10; Chrysologus 145; Jerome on Is 40:3-5;
  Irenaeus III.9.1-2, III.11.8, III.16.2-3, IV.23.1 and IV.33.13; Augustine, *Civ.* XXII.29 and *Ep.* 153.9.
- *Passages with Scripture edges, Latin, transcribed from the page:* Rabanus on Mt 1:19 (PL 107:748-749); Augustine,
  *Inchoata expositio* 4-6, *Expos. quar. prop.* 1 and *Sermo* 51.16-21 and 26-30 (PL 38:342-345 and
  348-351); Honorius IV.103.
- *Page images:* seven Torres Amat leaves, four of PL 35, six of PL 38, two of PL 107 and one of PL 172 (section
  12).

**Settled in iteration 3 of that stage**, after iteration 2 of research had changed the bindings.

- *Admitted:* the four Greek passages of Eusebius, whose Scripture edges were confirmed; and three passages of
  Augustine in Latin, registered then: *En.* 5.13, on Ps 79:3; *S.* 51.16-21, on Mt 1:20-21 and Rm 1:3; and *S.*
  51.26-29, on Mt 1:16 and Lk 3:23. The two of *Sermo* 51 were read word by word on the page (PL 38:342-345 and
  348-350). *En.* 5.13 is a web text after Migne and was not compared with a page.
- *Deferred:* Irenaeus in Latin, because the library's record of the work would present the ancient version as his own
  words; Justin, Aquinas III.24.1 and Schuster, whose words may not be recorded; Guéranger, who has not been
  transcribed.
- *The English passages* keep their records and their places in the index of passage loci. They are only no longer
  sources of this guide.

**Settled in iteration 4 of that stage**, after iteration 3 of research had added the five bindings for 8.3.2.

- *Admitted, in Latin:* Jerome, *Adv. Helvidium* 4, and Bede, *In Lucam* on 2:33, both transcribed from the page (PL
  23:185-188; PL 92:345-346); Aquinas III.28.1 ad 1, 29.1 and 29.2.
- *Registered, but they expound no verse:* Jerome, *Adv. Helvidium* 19, from the page (PL 23:203); Aquinas III.29.2 ad
  1; the paragraph of Leo XIII.
- *Deferred:* John Paul II, whose words may not be kept.
- *English, for the Catena and not for this guide:* Jerome, *Adv. Helvidium* 4 (Nicene and Post-Nicene Fathers), and
  Bede on Lk 2:33 in an AI-assisted translation, whose last sentence turns the sense round.
- *What the page changed.* In Jerome, one word: *patrem eum dixerint*, where the web text has *cum*. Its editor's
  notes brought the doubt now stated in 8.3.2. In Bede, nothing.

**A correction.** The chapter of Honorius was cited here as III.103. The page (PL 172:729) has the running head LIB.
IV, so it is IV.103. The two keys in research/renderings.toml keep their names, `honorio-3-103-…`.

**Read here and still without a passage record:** Bernard III.8-9 and Chrysologus 146 and 175 (Spanish); Augustine,
*Ep.* 140.12 (Spanish); Rabanus on Mt 1:18 and 1:20-21; Augustine, *Inchoata expositio* 1-3 and the opening of 7;
Cassiodorus on Ps 23 and 79; Denis on Ex 16:6-7 and Ps 23:7-10; the Aquinas web texts; Rupert III.12; Schuster;
Guéranger; Beleth; since iteration 2, the Latin of Irenaeus, Justin in Spanish and Aquinas III.24.1 in Spanish; and
since iteration 3, John Paul II. The Denis texts are the optical text served beside the registered scans.

**Observations on shared records, not repaired:**

1. The 1962 passage `…temporal-vigil-nativity-lord-orations` names only the Secret and the Postcommunion in its
   locus.
2. No liturgical commentary is joined to this formulary, though Rupert, Honorius, Sicard and Durandus treat it
   (`commentary-work-index formulary`: 40 loci compared, 0 listed).
3. The Greek transcription of Gregory's *Vita Moysis* II.367 omits two lines of PG 44:368, from *ταύτης
   προπαιδευόμενοι* to *συνεξαλλάσσων τὴν δύναμιν*. The counterpart found this. The page was read here on 30 December
   2026 and shows it. The first of the lost words is the verb on which reading 1 depends: those who eat this bread
   *are taught beforehand* the mystery of the Virgin.
4. The generated chronology table prints English in an es-US leaf.
5. The author-standing row for Cassiodorus says it is open to change if a patrology classes him among the Fathers.
6. research/context.md lists others, on the Offertory row, the 1862 images and the Mass-part names.

## 12. Retrievals of 30 December 2026

| What | Address | Bytes | SHA-256 |
| --- | --- | --- | --- |
| Missal 1962 | https://media.churchmusicassociation.org/pdf/missale62.pdf | 82,815,941 | `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a` (registered) |
| Missal 1862, p. 14 | https://archive.org/download/bub_gb_E7sPAAAAIAAJ/page/n99_w2500.jpg | 1,118,925 | `fd116c21aa9795b54415f6ceef2409a90c1390235b6a317b1c29003e0a201e95` (registered) |
| Missal 1862, p. 15 | https://archive.org/download/bub_gb_E7sPAAAAIAAJ/page/n100_w2500.jpg | 864,783 | `bb8919e937afcaa6c388712e62a40dc29c57a5e6348bdf3ab52347c42a8cc17a` (registered) |
| PL 24:401-402 | https://archive.org/download/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_24/page/n202_w1800.jpg | 1,178,398 | `cc14867e15f8fb624db0589c73f34118823a0855e69015f49c41d58030fe214f` (registered) |
| PL 35:2063-2064 | https://archive.org/download/patrologiaecurs143migngoog/page/n380_w1600.jpg | 2,736,965 | `5e827bcbad9a3b9a040e6ae32e1e8380d7cc2b82c4670a009300b33819be26b9` |
| PL 35:2087-2088 | …/page/n392_w1600.jpg | 2,663,553 | `03c7200990b9d571faec842939d50c3ca50b0458d586c21526c2bc9663ff5620` |
| PL 35:2089-2090 | …/page/n393_w1600.jpg | 3,563,265 | `99f6be432276f2528acfdf60696cf72e3d26df91a73a0fe217f7382bc23ced7b` |
| PL 35:2091-2092 | …/page/n394_w1600.jpg | 3,409,799 | `fa9aeaac2cecdee5a730f7d7eb1bc443ccec3800562226f1a835410b41052f14` |
| PL 107:747-748 (registration stage) | https://archive.org/download/patrologiaecur107mign/page/n377_w1800.jpg | 998,410 | `5ff5294247a0dafed283a9630f30cb335276ac93bffd7403097fca365614b859` |
| PL 172:729-730 (registration stage) | https://archive.org/download/patrologiaecursu0172mign/page/n364_w1800.jpg | 1,107,474 | `b0b459b265767ce3fe750a70f8c55d90ab4bb61d649bf5ef0049ef67cbb266c4` |
| PL 107:749-750 | https://archive.org/download/patrologiaecur107mign/page/n378_w1800.jpg | 760,443 | `76665a9c8f798a708a51cdde4ef08f0d5d7b1d89410880b7908cd6c0c0ca8f4e` |
| PG 44:367-368 (registration stage) | https://scans.mignereadingroom.org/PG/044/p0190.webp | 212,414 | `f598d2a2b73773dfbc27e8c473e8f1156386d5c2c251a45712224d76cabeed2f` (registered) |
| PG 46:693-694 (registration stage) | https://archive.org/download/patrologiae_cursus_completus_gr_vol_046/page/n353_w1800.jpg | 1,026,956 | `6f129db29904289ad9621794358a3bed4c17dc8c860e29f5729b4b76a8483141` (registered) |
| PL 38:349-350 (iteration 1) | https://archive.org/download/patrologiae_cursus_completus_lat_vol_038/page/n181_w1600.jpg | 1,220,215 | `8396a64636ef292e320e5a92eccfb973cdb8933954530ff088f984e3ce528610` |
| PL 38:351-352 (iteration 1) | https://archive.org/download/patrologiae_cursus_completus_lat_vol_038/page/n182_w1600.jpg | 1,211,007 | `b6f5a7b18443e77a5bf4ddadf4b6b3cf47fae50a6ff95a488724a34d6d84cd63` |
| PL 38:341-342 (registration stage) | https://archive.org/download/patrologiae_cursus_completus_lat_vol_038/page/n177_w1800.jpg | 1,243,420 | `2ec3f464c6f02c6d40374ccfba3202d5b4bf2cb57a5a1cfbdf39bb6183504534` (see below) |
| PL 38:343-344 (registration stage) | …/page/n178_w1800.jpg | 1,194,453 | `7624ac9bab6081da395be0345de5495486a7cccdce043cd53ceb27e1a7249e7f` (see below) |
| PL 38:345-346 (registration stage) | …/page/n179_w1800.jpg | 1,214,376 | `a21228493b692be5885b007d94aac92e94d131b3fca130705716e012e6394e07` (see below) |
| PL 38:347-348 (registration stage) | https://archive.org/download/patrologiae_cursus_completus_lat_vol_038/page/n180_w1600.jpg | 1,241,921 | `dae5147265901c181e033524584edf75f16922c9c618b78dc7c39b7baf6e6858` |
| Cassiodorus, Ps 1-25 | https://veteraetnova.es/wp-content/uploads/2024/07/Salmos-1-25-pronto-para-la-impresion.pdf | 1,749,425 | `4a8e85386944329c343cdc24fa68c063dd845c231834044b452464ab575fb134` (registered) |
| Cassiodorus, Ps 76-100 | https://veteraetnova.es/wp-content/uploads/2024/07/SALMOS-76-100-1.pdf | 1,769,505 | `1d85779f2f7db657b753dfb49a97abaf254c79bc55f2f04d069edda5b0d120f6` (registered) |
| Denis I, optical text | https://archive.org/download/dionysii-enarr.-genesis-exodus-1-19/ (file *Genesis, Exodus 1-19*, `_djvu.txt`) | 2,931,079 | `516a08efa89ecda8bc56af3fb81d086b68b3e9d2db507dc3325ac63c01cab115` |
| Denis V, optical text | same item (file *Job 38-42 … Psalmos 1-43*, `_djvu.txt`) | 2,816,997 | `34af03e918ab5cbbc63db3a6a6a43fe2720522e7ddade03c95be68e1f0b8b581` |
| Capboscq's Athanasius | https://repositorio.uca.edu.ar/bitstream/123456789/13826/1/atanasio-alejandr%C3%ADa-carta-salmos.pdf | 730,619 | `2507f35b503aee4ce8223d3b45f253d09e0624cf653776747b18dabda6260410` (registered) |
| Schuster, vol. II (iteration 2) | https://www.gianfrancobertagni.it/materiali/cristianesimo/ (file *Card. A.I. Schuster, Liber Sacramentorum … Vol. 2*) | 6,162,126 | `9f16b6b507e235b119e5463e8880908dbef8df0411de1454dc4d335d3871684e` (registered) |
| Justin, *Diálogo* (iteration 2) | https://eltestigofiel.org/index.php?idu=pa_12734 | 462,200 | `cce69072ced3111eee8235954be98875c416c790b93eb9a1f62b277884b05999` (see 12.1) |
| Irenaeus, Latin and Spanish (iteration 2) | https://www.sabbatismus.com/content/books/adversus-haereses-ireneo-de-lyon/adversus-haereses-ireneo-de-lyon-bi-es.epub | 948,737 | `14dc33058bee89a15d715329f1a3b868476baa84d477cd80ac958d4293d7d320` (registered) |
| Guéranger, *L'Avent* (iteration 2) | https://canadienfrancais.org/wp-content/uploads/editions/pdf/domGueranger-AnneeLiturgique-T1-canadienfrancais.org.pdf | 20,133,527 | `a98961422b1553e0a08480e77d38c2dde56ee1ca1ae0871b0b2da59c2398944d` (registered) |
| Aquinas, *Suma*, BAC (iteration 2) | https://www.traditio-op.org/biblioteca/Suma%20de%20Teologia%2C%20Santo%20Tomas%20de%20Aquino%20OP.pdf | 40,111,680 | `80ac035dca1fe5c0a602055117190709edc263f73cb5f3d89d98f0959075b696` (registered) |
| John Paul II, *Redemptoris custos*, Spanish (iteration 3) | https://www.vatican.va/content/john-paul-ii/es/apost_exhortations/documents/hf_jp-ii_exh_15081989_redemptoris-custos.html | 115,180 | `0546ca1624d61277b42c0d584211cc0ec9f8fa8c8dd8ed9a0495ef392fc21d0c` (registered) |
| Bede, *In Lucam*, Latin (iteration 3) | https://la.wikisource.org/wiki/In_Evangelium_S._Lucae_%28Beda%29 | 1,031,810 | `46c9e4697188c22637ab9c513ef7b9a3dd7aa6a47c60050940e4000461c0d814` (see below) |
| Jerome, *Adversus Helvidium*, Latin (iteration 3) | https://la.wikisource.org/w/index.php?title=De_virginitate_B._Mariae_(Hieronymus)&action=raw | 52,166 | `c48ffeb1ebcdea182ff03c9cd2b32c113eb3be6102bfd9f3b68848d4769965fc` (not registered; compared with the page) |
| PL 23:185-186 (registration stage) | https://archive.org/download/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_23/page/n94_w1800.jpg | 1,085,330 | `be69bd2ac76baa0893d9db50e7f10a39c9a7ae1ab0479440602fa7a9b15994fd` |
| PL 23:187-188 (registration stage) | …/page/n95_w1800.jpg | 1,063,384 | `19ccc0cf4fe647c863eda278052e38aed6ef557ff7d74a434a01803a21e5609f` |
| PL 23:203-204 (registration stage) | …/page/n103_w1800.jpg | 1,043,530 | `5c392db7bbff1101b051655a91e99302c30216c4335cb870c36b791a951fdfb8` |
| PL 92:345-346 (registration stage) | https://archive.org/download/patrologiaecur92mign/page/n176_w1800.jpg | 853,239 | `dca46d0e7de426419adaee1093dad6ef6eedf0aac96dd9f874b5c60eea9329d8` |
| Bede, *In Lucam*, wikitext (registration stage) | https://la.wikisource.org/w/index.php?title=In_Evangelium_S._Lucae_(Beda)&action=raw | 973,336 | `116db0ca16f41a0388e3dd3ba08624dc14da88cdb079d3d2efaa73b604247d8a` (registered) |

The page of Bede has the registered number of bytes but not the registered digest (`52293023…`). The library kept no
copy of that page, so the two cannot be set side by side. What can be shown: both name the same revision of the text,
263991, and the wikitext served today has exactly the digest the library registered in July. The page also prints a
request number, the name of the server and times of its own making, which change from one delivery to the next; they
may account for the other digest, but this is not proved. Nothing rests on the page any longer: the passage on Lk 2:33
is transcribed from the image of PL 92 and agrees word for word with the wikitext.

The leaves of PL 38 for columns 341-346 were fetched the same day for the guide of the Holy Family in this library.
Their files were taken over here, and their hashes checked, not fetched a second time; the transcription of *S.*
51.16-21 made there was compared with them word by word and agrees.

Aquinas, *ST* III.24 in Latin was read at https://www.corpusthomisticum.org/sth4016.html (304,157 bytes, SHA-256
`5bb5f028a54767c26389e93f338f854eb750674e991817bc8406c995605ffb6d`), only to check the sense of the Spanish. That page
is not registered, and nothing cites it. Schuster's volume had been fetched by the review of the study on the same
day; its hash was taken again here.

### 12.1 The Spanish Justin: one page, two digests

The library registered the page on 16 December 2026 with SHA-256
`4165eb99cdb745cca90cb81aa3623c6f12a927fece7fdb7f9965c76ecf0c2b92` and, its rights being restricted, kept no copy.
Today the page has another digest. The foot of the page prints the version of PHP that the server runs. Today it is
8.2.37. With that one figure changed back to 8.2.36, the 462,200 bytes have exactly the registered SHA-256. **So
nothing else in the page differs, and the text of chapter 78 is the registered text, letter for letter.** The
registered digest stands, and no new retrieval has to be registered.

Aquinas on Psalm 23, Matthew 1, Romans 1 and Isaiah 40 was fetched from corpusthomisticum.org; all four files equal
the registered hashes.

**Torres Amat, page images** (`https://iiif.archive.org/image/iiif/3/` with the item, folder and leaf, full size).
Those for AI156 leaf 91 and AI158 leaves 21-22 equal the registered hashes. The service encoded the others anew,
and each delivery now has its own record:

| Leaf | Verses | SHA-256 read |
| --- | --- | --- |
| AI156 0090 | Ex 16:6 | `732b2f54d26aef6a25ca7c6ff0291635476b80997476688c1e8238a35a13b557` |
| AI158 0049 | Ps 79 | `d35d060447f4a5b0d44200f57e59b32fbf1726e60e40a0a56a98506d2e378cfe` |
| AI158 0196 | Is 40:3-9 | `1d364f69068c24800a45688a3d96fd031b2dd1ba6e9c15ce878f895dc07a4cb7` |
| AI158 0207 | Is 52:10 | `ae2f19878d8777a2c7ac1acfaebb9c68d50cfd654092417c7b8f9f67ababd5ff` |
| AI159 0014 | Mt 1 | `766cb5a4a5e805549fe682ecbac7aecf45dec65a74013a1e9d1cab8d2cec8794` |
| AI159 0076 | Lk 3:6 | `dfda0691bf349b89694310f1a689b84c5472b0c426d27a468caa7541959b17b9` |
| AI159 0185 | Rm 1 | `067aad74e067d8f92225d709aaef63fd9b7d4a20738368e74b5a130c29261067` |

**Refused or failed:** augustinus.it, HTTP 999; clerus.org, HTTP 502, twice.

## 13. Not found, and not opened

Each statement is about the library and the places named, on the day of writing.

- *The orations.* No Father was found on the Collect, the Secret or the Postcommunion.
- *Ex 16:6-7.* Of the patristic passages the index joins to the narrative, Augustine's *Locutiones* II.82, on an
  idiom, is the one on v. 7 itself. The others take the manna or the quails. Bernard's sermon is on the chant.
- *Lyra.* The held text of his Exodus begins at chapter 18, and of the psalms, prophets, Matthew and Romans nothing
  is held. *Hugh of St Cher:* selected pages are held, none of them on these passages. *Peter Lombard:* of the psalm
  gloss only Ps 84 is held. *Albert:* nothing is registered on the psalms. *Denis:* no volume with Ps 79, Isaiah,
  Matthew or Romans.
- *Theophylact on Romans* (PG 124) is held as a remote volume and was not opened. He could not carry a reading. The
  lead is open.
- *Tostado, Avitus and Theodoret on Ex 16:15* are held on the manna's name, not on vv. 6-7. They were not used.
- *Origen* on Ps 23, Ps 79, Mt 1:18, Rm 1 and Lk 3 is held, and *Didymus* on Ps 23. Both are censured, and nothing
  is taken from them; Rabanus and Aquinas name Origen for the unworthiness of Joseph.
- *Greek and Hebrew* of the Gospel and Epistle were not compared word for word.
- *A 1962 Spanish hand missal or Spanish Ordo:* none is held.
- *The Mame of 1922* was not opened. The 1862 leaves suffice as antecedent.

### 13.1 The index of passage loci, settled

Compared by script on 30 December 2026. The ranges: Ex 16:6-7; Ps 23:1; Ps 23:7; Ps 79:2-3; Is 40:5; Rm 1:1-6; Mt
1:18-21; Lk 3:6. The neighbours: Ex 16:8-10; Ps 23:8-10; Ps 97:2-3 and Is 52:10, which have the Communion's
*salutare Dei nostri*; Mt 1:22-25. The index has 482 entries on them. Seven were registered after the first
comparison: Augustine in Latin, *Sermo* 51.30 and 51.16-21 and *En.* 5.13; Jerome, *Adv. Helvidium* 4, in Latin and in
English; and Aquinas III.29.1 and 29.2. It was compared again when the last of them had been bound, and the counts
below are from then. The script put each in one place and left none over. A place in a group does not mean that the
passage was read.

| Where it falls | Entries | Reason |
| --- | --- | --- |
| Bound | 147 | — |
| Another translation or printing of a passage bound here | 111 | The original, or the published Spanish, was used. Six are the English passages given up in iteration 2: three of Augustine, whose Latin is bound and has its own entries, and three of Justin and Aquinas, whose Spanish is bound as files and has none. These are English for the most part; some are Greek or Latin beside a bound translation, and some are Claude's Spanish of Cornelius |
| A longer or shorter cut of a chapter bound here | 9 | Bernard III.1-3 and the opening of III.7; Sicard V.5 and Durandus VI.12 whole; Gregory, *Hom.* 20 whole |
| Introductions to a whole book, indexed to all its verses | 82 | Athanasius, *Ad Marcellinum* 2, 9-11, 13-14, 27-30 and 32; Gregory of Nyssa on the psalm titles; Hilary's *Instructio*; Theodoret's prologue and argument; Ambrosiaster's prologue; Chrysostom, *In Matt.* 1; Cornelius's prefaces and canons. They speak of the book as a whole. Cornelius's were not opened |
| Origen and Didymus | 42 | Censured; not used |
| *Catena aurea*, English | 13 | A compilation. Where one of its authors is used here, he is cited from his own work |
| On a neighbouring verse alone | 53 | Neither sung nor read. Those used are bound: Augustine and Cassiodorus on Ps 97, Bellarmine on Ps 23:8-10, and what is cited on Mt 1:22-25 |
| Named here one by one | 25 | Below |

Named one by one:

- *Theodoret*, *Quaestiones* on Deuteronomy 24, cites Mt 1:20 to show that a betrothed woman is called a wife; on Rm
  1:1, 2, 5 and 6 he explains the greeting. He is censured, and his note on v. 3-4 is enough for context.
- *Athanasius*, *Ad Marcellinum* 17 and 22, gives Ps 23 as a psalm for wondering at creation and for thanks on the
  Lord's day, and does not explain it.
- *Hesychius* on Isaiah 10-53 is a string of headings. The one that answers to chapter 40 speaks of the coming of
  Christ and does not explain v. 5.
- *Cornelius*, the synopses of Ex 16, Mt 1, Lk 3 and Rm 1, are tables of contents.

## 14. Evidence and rights

- **On page images:** the Missals of 1962 and 1862; Schuster; Torres Amat; Jerome on Is 40 from the Greek form of the
  verse, and *Adversus Helvidium* 4 and 19 in PL 23; Augustine on Romans in PL 35 and *Sermo* 51.16-21 and 26-30 in PL
  38; Bede on Lk 2:33 in PL 92; Rabanus on Mt 1:19; Honorius IV.103; two lines of Gregory's *Vita Moysis* II.367.
- **In registered passages or tracked texts, not compared here with a page:** all other Latin, Greek and Spanish.
  Chrysostom, Cyril and Athanasius are OCR Greek; slips of single letters were corrected in quotation, and the notes
  in renderings.toml say where. Rupert III.12, Beleth, Guéranger (but for four pages), Denis and the rest of
  Rabanus are optical text.
- **In Spanish only, under restricted rights:** Justin; Aquinas, *Summa* III, q. 24; John Paul II. Paraphrased, never
  quoted. Questions 28 and 29 of the *Summa* are held in Latin, in the public domain.
- **In English only:** Challoner, who wrote in it. Section 5.1 says what became of the other English sources.
  Eusebius, Guéranger and Schuster were read in their own languages and are paraphrased. Irenaeus is held in Spanish and in the ancient Latin version. No edition of his
  Greek fragments was found in the library, nor of Justin's Greek.
- **Rights.** The Latin of the Mass: propers/verified.md. Torres Amat and Díaz de Beyral: public domain.
  Sabbatismus: CC BY-SA 4.0, with attribution and licence shown. Greek and Latin originals: public-domain printings.
  No restricted text is reproduced; short phrases of the Aquinas web text are cited in Latin.
- **Consensus.** A list of authors here is a list of passages read. None of them is a count of the tradition.
