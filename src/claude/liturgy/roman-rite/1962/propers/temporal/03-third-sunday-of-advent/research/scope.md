# Research scope: Third Sunday of Advent (1962)

Research record for `liturgy/roman-rite/1962/propers/temporal/03-third-sunday-of-advent`,
written on 3 December 2026 in the research stage (iteration 0) of proper-study run
`8c9751d023c6a0bb`. The readings are in research/interpretations.md, the verified
text in propers/verified.md, the machine pulls in propers/retrieved.txt, the library
bindings in research/source-bindings.toml and the chronology in
research/chronology.toml.

The source-registration stage (iteration 0) of the same run updated sections 5 and 11 to 14
on the same day. The research stage (iteration 1) then repaired the findings of the first
research review: Augustine's *Sermo* 293.5, the reading of Psalm 84, Anthony of Padua's place in
section 6, and Aquinas in public-domain printings. The source-registration stage (iteration 1) carried
those repairs into the library and updated sections 5 and 13.

In this record **read** means that the research stage read the passage in the exact bytes
named. **Located** means that it was found and not read. A lead is not evidence.

## 1. Publication mode and identity

Ordinary schema-2 appointed-text mode, not reference-only. All ten elements are
complete in Latin and have historical English (propers/verified.md). The formulary is
*Dominica tertia Adventus*, I classis, *Statio ad S. Petrum*, Missale Romanum 1962,
printed pp. 4-5, marginal nos. 21-30, on Sunday 13 December 2026. No other Mass falls
on the day and nothing is commemorated.

**Occurrence.** Read on page images of the 1962 facsimile: PDF pp. 15, 16 and 18
(*Rubricae generales* 91, 95, 107-111, 128a, 131), PDF p. 55 (the *Calendarium*, 13
December: St Lucy, III classis), and PDF p. 520, printed p. 439 (her Mass, *Die 13
decembris*, III classis, Oratio no. 1891). A Sunday of Advent is of the I class and
admits no commemoration but a privileged one. Two dated Ordos agree. The FSSP France
*Ordo du mois* lists "Dimanche 13 décembre, 3e dimanche de l'Avent (1ère classe,
Rose)" and does not name St Lucy. The ICRSP France Ordo for 13 December gives *Ire
classe*, rose or violet, no Gloria, Credo, the Trinity Preface, *Messe propre
(Gaudete)*, and the institute's own *Oratio pro Papa*. `calendar-rubrics day` for this
date also returns the Sunday with St Lucy below it. It refused in the resolve-context
stage and worked in this one; it is a finding aid and controls nothing.

research/context.md was read whole and its identity, occurrence and inventory checked
against the page images. The points that this stage settled are marked where they stand,
among them the 1922 Mame pages (section 2), the Gospel's event in the chronology corpus
(section 9) and the calendar tool.

**Gloria.** The Gloria is omitted because the *Te Deum* is omitted in the Office of the season from
the First Sunday of Advent (*Rubricae Breviarii* 238 a, *AAS* 52 [1960] 637, read on the page image).

**Not established.** Schuster says that the organ plays again on this Sunday. No 1962 rule for the organ
or for flowers was read, so no document states one.

## 2. Text control, rights and English

- **1962 page images.** Every word, accent, citation and cue in propers/verified.md was
  read on 400-dpi crops. One printed point in the Secret is disclosed there.
- **Publication basis.** Mame 1922 prints all ten elements in the 1962 words. Pustet 1862
  prints eight; it reads *Dóminus enim prope est* in the Epistle and *pusillánimis* in the
  Communion.
- **The Communion.** The 1862 form and the Vulgate make the fainthearted the people spoken
  to by others ("Say to the fainthearted"). The 1922 and 1962 form, *Dícite: pusillánimes,
  confortámini*, makes them the people addressed
  ("Say, ye faint-hearted, take courage", Lasance).
  When the printed form changed was not traced. Rupert (12th century) quotes *pusillanimis*, and the
  1612 Durandus prints *pusillanimes*.
- **Other texts of Isa 35:4.** The Greek (Swete) has "our God" and "save us" and speaks to the
  fainthearted: οἱ ὀλιγόψυχοι τῇ διανοίᾳ· ἰσχύσατε, μὴ φοβεῖσθε· ἰδοὺ ὁ θεὸς ἡμῶν … σώσει ἡμᾶς. The Latin
  verse printed over Aquinas's commentary (Parma 1863) has all three as well (propers/verified.md). The
  readings do not treat these three forms as changes made for the antiphon. Both texts keep the
  vengeance, and the antiphon leaves it out.
- **English.** Lasance 1945 for the chants whose Missal form the Douay cannot render and
  for the three prayers; the Douay-Rheims (Challoner) for the lessons and for Ps 84:2-3 and
  79:2. The registered Lefebvre 1925 was not searched for this Mass, because Lasance supplies
  every text the display needs.
- **Rights of the sources.** The Latin Fathers, Migne, the medieval commentators, Cornelius,
  Alphonsus (Grimm, 1886) and Guéranger (1870) are public-domain printings. The New Advent,
  Corpus Thomisticum, augustinus.it, santantonio.org and Spilsbury web texts are restricted
  or unresolved as files; they are cited and quoted briefly, and their bytes stay out of Git.

## 3. Search method

`tools/commentary-work-index discover`, uncapped, on 2026-12-03 for John 1:19-28,
Phil 4:4-7, Isa 35:4, Isa 40:3, Ps 79:2-3 and Ps 84:2-3.
`tools/commentary-work-index formulary --calendar roman-1962 --mass advent-3`, run twice
that day: "40 loci compared on their elements; 0 listed". The liturgical commentators were
therefore found by direct search of the held texts (section 6). The biblical contexts were
read in the Douay and the Clementine: Phil 1:1-24 and 3:1-4:9, Ps 79 and Ps 84 whole, Isa 35 whole,
Isa 40:1-11, John 1:1-37, Mal 3:1-3 and 4:5-6, Deut 18:15-19, Mt 11:14 and 17:10-13, 
Lk 1:76-79, and John's preaching in Mt 3:1-12, Mk 1:1-8 and Lk 3:1-18.

### 3.1 Holdings and what was done with them

| Passage | Read | Not read, with the reason |
| --- | --- | --- |
| John 1:19-28 | Gregory, *Hom. in Ev.* 7; Augustine, *In Io. tr.* 4 and *Sermones* 288 and 293; Chrysostom, *Hom. in Io.* 16; Cyril of Alexandria, *In Io.* I.10; Origen, *In Io.* VI; Bede's *Expositio* on John (in the PL 92 text); Bonaventure, *In Io.* 1 and *Collatio* IV on John 1:26; Aquinas, *Super Io.* 1 lect. 12-13 (Corpus Thomisticum; on 1:26 also the Venice printing of 1745); the *Catena aurea*; Cornelius a Lapide | Theophylact: his held volume begins at John 7:52. Hugh of St Cher: the held files are three psalms. Albert, Lyra, Rupert on John, Denis, Alcuin and Walafrid: not registered. |
| Phil 4:4-7 | Chrysostom, *Hom. in Phil.* 14; Augustine, *Sermones* 21 and 171; Aquinas, *Super Phil.* 4 lect. 1 (Corpus Thomisticum, and Dessain's printing of 1857); Theodoret, *In Phil.* 4 (Greek, inside the PG 82 text); Theophylact, *In Phil.* 4 (inside the PG 124 text) | Lombard's *Collectanea*, Lyra, Denis and Rabanus: not registered. Cornelius: the held 1614 text stops at Galatians, and the held 1908 volumes are on Corinthians and Galatians. |
| Isa 35:4 | Jerome, *In Is.* X; Aquinas, *Super Is.* 35 (Corpus Thomisticum, and the Parma printing of 1863); Alphonsus Liguori, *Discourses for the Novena of Christmas* IV and V. Augustine, *Sermo* 293.5, at most echoes the verse (section 5). | Cyril, Theodoret, Albert, Lyra, Denis, Walafrid: not registered. Cornelius: no held volume is on Isaiah. |
| Isa 40:3, quoted in the Gospel | Gregory 7.2, Augustine *Tr.* 4.7, Chrysostom 16 and Bonaventure, on its use in John 1:23 | Jerome, *In Is.* XI on 40:3: held, not read, because the Mass appoints the Gospel's quotation and not the prophecy. |
| Ps 79:2-3 | Augustine, *En. in Ps.* 79 and *Sermo* 46.23; Bellarmine; the *Expositiones in Psalmos* printed under Athanasius's name | Cassiodorus on Ps 79: held only in a restricted CCSL scan. Theodoret: a 1,000-page PG 80 scan without a text layer. Lombard on Ps 79, Hugh: not in the held files. Jerome's *Commentarioli* and *Tractatus*, Albert, Denis and Lyra: not registered. |
| Ps 84:2-3 | Augustine, *En. in Ps.* 84; Cassiodorus; Bellarmine; the *Expositiones* printed under Athanasius's name | Lombard on Ps 84: the live page no longer matches the registered bytes, so it was not used. Theodoret: as for Ps 79. Aquinas: his commentary ends at Ps 54. Hugh: not in the held files. Cornelius: no held volume is on the Psalms. Jerome's *Commentarioli* and *Tractatus*, Albert, Denis, Lyra, the *Exegesis* catalogued under Bede's name, and the *Glossa ordinaria*: not registered. |

### 3.2 The *Catena aurea* on John 1:19-28 as a lead map

Read in the Oxford English (tracked text, printed pp. 45-53). Nothing is cited from it as a
witness. It names Origen, Chrysostom, Augustine, Gregory and Theophylact. The first four were checked at
their own places. Theophylact on John 1 is not held. His remark
that Christ stood "in the midst of them, as mediator between God and man" is therefore the
Catena's report; Anthony of Padua and Bonaventure (*Collatio* IV) say the same in places that were read.

## 4. Passage-by-passage reception matrix

Roles: **D** direct exegesis of the appointed words; **J** an author who himself joins two
of this Mass's texts; **L** a commentator on this Mass (section 6); **C** context. English from
New Advent (Marriott, Broadus), Pusey, Spilsbury, Grimm, the Dublin *Sermons* and O'Sullivan is
the translator's.

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| Introit, Epistle: Phil 4:4 | Chrysostom, *Hom. in Phil.* 14 | D | Joy is born from grief over one's own faults. "Since the nature of the things brought forth grief, he shows by repeating, that they should by all means rejoice." |
| | Augustine, *Sermo* 171.1, 5 | D | Joy in the Lord and joy in the world are opposed; rejoice *in spe aeternitatis*. |
| | Augustine, *Sermo* 21.1 | C | Joy now belongs to hope: *Modo ergo in spe amamus*. |
| | Anthony of Padua, Advent III §§1-3 | D | The proud wound is *non … fota oleo humilitatis intimae*, from which a clear conscience and then joy proceed. "Rejoice" is said twice for the two Advents, with Prov 3:16 (section 3 in the English only; see section 5). |
| | Aquinas, *Super Phil.* 4 lect. 1 | D | True joy is right, continuous, manifold and moderate. |
| Phil 4:5, *modestia* | Chrysostom, as above | D | Forbearance, for "not only their brethren, but also their enemies and opposers". Theophylact repeats him. |
| | Anthony §4 | D | *Modestia* is peace of mind and honesty of body. |
| Phil 4:5, *Dominus prope est* | Chrysostom | D | "Already the judgment is near"; therefore "in nothing be anxious". |
| | Theodoret, *In Phil.* 4:5-6 | D | ὁ κριτὴς πελάζει: the judge is near and will give the recompense of their labours. |
| | Augustine, *Sermo* 171.1-3 | D | The far-off God has become our neighbour by mercy. He was far *non loco … sed dissimilitudine*; he took our penalty and not our guilt. |
| | Augustine, *Sermo* 21.2 | D | Whether the Lord is far or near depends on us: *Ama, et propinquabit*. |
| | Anthony §4 | **J** | *Dominus prope est* is "what is said in today's Gospel": *Medius vestrum stetit*, the mediator of God and men, *quem vos nescitis*. *Ecce quam prope est Dominus, et nos eum nescimus*. |
| | Aquinas | D | A man rejoices at a friend's nearness. The Lord is near by his majesty, by taking our flesh, by the grace that dwells in us, by hearing prayer, and *ad remunerandum*, to give the reward. The fifth is in the 1857 printing only (section 5). |
| Phil 4:6-7 | Chrysostom | D | "For how should he ask for future things, who is not thankful for the past?" The peace is the reconciliation God made by giving his Son for enemies; or it is the peace of Jn 14:27. |
| | Aquinas | D | Four parts of prayer, found in the Church's orations. Whoever is ungrateful for benefits received does not deserve to receive others (*ingratus de beneficiis acceptis, indignus est, ut alia accipiat*). Peace guards affections and understanding. |
| Collect | Rupert III.4 | L | The darkness is what we suffer in being judged falsely and in judging falsely. The Lord's coming will light it up: *Tenebras enim quas patimur, in eo quod errantes falso judicamur et judicamus, illustrabit ejus adventus*. He then joins the prayer to 1 Cor 4, which this Mass does not read. |
| | Durandus VI.5 | L | The prayer is *de adventu in mente*. The priest asks God to light up by his visitation the darkness we suffer in judging falsely. |
| | Guéranger; Schuster (section 6) | L | The prayer asks for light in the darkness of the mind. No Father expounds it. Augustine, *Sermo* 293.4, speaks of darkness in the heart and the lamp sent before the day, without reference to the prayer. |
| Gradual, Alleluia: Ps 79:2-3 | Augustine, *En. in Ps.* 79.1-4 | D | The psalm asks for the Lord's coming. *Cherubim* is fulness of knowledge, and charity makes one a seat of God. *Excita potentiam tuam* (79.3) is said to the Crucified: *quamdiu videris infirmus? Crucifixus ex infirmitate, resurge in virtute*. On verse 4, the next after those appointed, he says that God has no dark face, *sed apposuit ei nubem carnis, et tanquam velum infirmitatis*. Asaph did not recognize Christ present on earth: *Praesentem in terra Christum et miracula facientem non agnovit Asaph* (79.4). |
| | Augustine, *Sermo* 46.23 | D | The shepherd finds his sheep in cloud and darkness. |
| | *Expositiones in Ps.* 79 (printed as Athanasius) | D | By the plain sense the psalm is for those enslaved by the Assyrian. By a higher sense it asks that the Saviour appear and free all Israel. |
| | Bellarmine on Ps 79 | D | He asks God to use a power that looked as if it were buried. |
| Gospel: John 1:19-21 | Gregory 7.1; Augustine *Tr.* 4.5-6; Chrysostom 16; Bonaventure | D | John denies a name that the people would have given him. He is Elias in spirit and not in person (Gregory, Augustine). |
| John 1:23 | Gregory 7.2 | D | *prius vox sonat, ut verbum postmodum possit audiri*. The Lord's way to the heart is made straight when his word is humbly heard and life is made ready for the commandment. |
| | Augustine, *Sermo* 293.3 | D | *Quid est: Viam parate; nisi, humiliter cogitate?* |
| | Augustine, *Sermo* 288.2-5 | D | John is the voice, Christ the Word; voices cease when the Word is seen. |
| | Augustine, *Tr.* 4.7 | D | A herald drives people from the judge; John calls them to him, *Imo vocat Ioannes ad humilem, ne iudex sentiatur excelsus*. |
| | Bonaventure, *In Io.* 1 nn. 49, 52 | D | Straightening the way is God's work by grace; making ready for it is ours. |
| John 1:26 | Gregory 7.3 | D | The Lord stood visible in the body and invisible in majesty. |
| | Augustine, *Tr.* 4.9; *Sermo* 293.4-7 | D | He did not appear as humble as he was, therefore a lamp was lit. Christ was a day hidden in a cloud of flesh. |
| | Cyril, *In Io.* I.10 | D | "The Looked for is at length at the doors, yea rather the Lord within the doors"; unknown "by reason of the veil of flesh". |
| | Origen, *In Io.* VI | D | The Word is present to all and unseen, and stands in the midst of every rational being. |
| | Chrysostom 16 | D | Christ had mingled with the people as one of the many, teaching humility. To "know" him is to know him perfectly. |
| | Bonaventure, *In Io.* 1 n. 55, and later on Jn 20:19 | D | *Medius vestrum* is "among you". At 20:19 he stands in the midst to show himself the mediator, and Bonaventure cites this verse. |
| | Bonaventure, *Collatio* IV on John, pp. 540-542 | D | The verse speaks of God's mercy, in that Christ came down to us, and of men's blindness, in that they did not know him. He expounds only the first. Christ is *medius inter hominem et Deum*, because he reconciled man to God, and he is like the lamp in the middle of the temple. |
| | Aquinas, *Super Io.* 1 on v. 26 | D | Four explanations. (1) With Gregory, Chrysostom and Augustine: Christ often lived among them *quasi unus ex vobis*, and they did not know the divinity that lay hidden in him, so a lamp, John, was lit. (2) With Origen: as God he is in the midst of all things. (3) Also with Origen: he shines in every understanding. (4) He stands in the Scriptures that the Pharisees read. |
| John 1:27 | Gregory 7.3 | D | The sandal is the mortality Christ took; the latchet is the bond of the mystery. |
| | Bede, *In Io.* (PL 92 cols. 646-648) | D | On all of 1:19-27 he repeats Gregory's homily, nearly word for word, and is not an independent witness. On 1:28 he explains Bethania as the house of obedience. |
| | Chrysostom 16; Bonaventure n. 56; Aquinas | D | It is the lowest service (Chrysostom). By allegory the latchet is the union of the natures (Bonaventure). |
| Offertory, Introit verse: Ps 84:2-3 | Augustine, *En. in Ps.* 84.3-9 | D | The prophet sees what is to come as already done in God's sure providence, and so he speaks of it as past (84.3). It has not yet happened, and so he prays for it: *Illa dico quasi facta, quia video futura; quia vero nondum facta sunt, oro ut veniant, quae jam vidi* (84.6). The captivity is the law of sin in the members. |
| | Augustine, *En. in Ps.* 84.9, on Ps 84:8 | C | The verse is not appointed. God has already given us his Christ, and we should still say, "Give us your Christ": *quem nobis dedit hominem, eum ipsum nobis daturus est Deum*. We are God's children in hope and not yet in fact. |
| | Cassiodorus on Ps 84 | D | He rejoices *tanquam de praeterito*. The land is the flesh that the Lord took. *Captivitas enim peccati fuit*. |
| | *Expositiones in Ps.* 84 (printed as Athanasius) | D | Two things are prophesied together: Israel's return from Babylon, and the salvation of the world. |
| | Bellarmine on Ps 84 | D | On verses 2-4: the prophet discloses God's eternal decree to bless the land by sending his Son. On verse 5: he begins to pray "for the execution and completion of the divine decree". |
| Communion: Isa 35:4 | Jerome, *In Is.* X | D | The apostles are told to strengthen the fearful. *Causa autem est securitatis atque constantiae, quia venturus est Christus, cui Pater dedit omne judicium*. The Greek has "save us", *ut salutem cum credentibus Apostoli dicant sibi esse communem*. |
| | Augustine, *Sermo* 293.5 | C | On John, the lamp sent before the day: Christ was to come in the flesh, *non angelus, non legatus; sed ipse veniens salvos faciet eos*. These are the words of Isa 63:9 in the Greek, with at most an echo of Isa 35:4 (section 5). |
| | Alphonsus, *Discourse* IV, pp. 65-66 | D | The "revenge of recompense" is the satisfaction the Son made: "Has not he himself made compensation to God by the sacrifice of his life for that just vengeance which our sins demanded?" |
| | Alphonsus, *Discourse* V, pp. 73-76 | D | On the same verse: the strong God came weak so as to give us strength. |
| | Aquinas, *Super Is.* 35 | D | He reads the chapter first of Judaea consoled after the Assyrians are destroyed. The healings promised in the next verses are metaphors on that reading, and literal if they are referred to Christ's coming (Mt 11:5). |
| Secret, Postcommunion | Schuster; Guéranger | L | Section 6. No Father expounds these prayers. |

## 5. Witness register

Standing is from `src/sources/inventories/author-standing-v1.toml`. Only a Father, Doctor or
saint with a row there carries a reading.

| Author | Standing | Use |
| --- | --- | --- |
| Augustine, Chrysostom, Gregory, Jerome | Father | Carry |
| Cyril of Alexandria; Bede | Father | Cyril supports reading 1. Bede repeats Gregory. |
| Anthony of Padua, Aquinas, Bonaventure, Bellarmine | Doctor | May carry; Anthony does |
| Bernard of Clairvaux; Alphonsus Liguori | No row (section 11) | Support only. Both are canonized Doctors; the gap is the inventory's. |
| The *Expositiones in Psalmos* | Printed under Athanasius (Father) | Support only. Their authorship was not examined here. |
| Schuster; Guéranger | Blessed; Servant of God | Support |
| Origen, Cassiodorus, Theodoret, Theophylact, Cornelius, Rupert, Honorius, Sicard, Durandus, Amalarius | Ecclesiastical writer | Support |

**Augustine's sermons.** *Sermones* 21, 46, 171, 288 and 293 were read in the Latin of
augustinus.it or in the Migne text (PL 38, tracked OCR). Sections 21.2, 46.23, 171.1-5, 288.2,
293.3 and 293.5 were then read on Migne's page images, and in iteration 1 so were 293.4, the opening of
293.6 and the end of 288.5. Augustine's Philippians reads *Dominus in proximo est*. Nothing here rests on that word: he explains it
himself, *non hoc quod nos, sed prope nos*, and the 1962 reads *prope est*.

***Sermo* 293.5 and Isaiah.** Augustine writes *Venturus enim erat Christus in carne, non quicumque, non
angelus, non legatus; sed ipse veniens salvos faciet eos*, and does not say that he is quoting. "Not an
envoy, not an angel" and "them" belong to Isa 63:9 in the Greek: οὐ πρέσβυς οὐδὲ ἄγγελος, ἀλλʼ αὐτὸς
ἔσωσεν αὐτούς. Jerome puts that verse into Latin as *non legatus, neque Angelus, sed ipse salvavit eos*
(*In Is.* XVII). Isa 35:4 has neither phrase. Only *ipse veniens salvos faciet* can echo it. Migne prints
*ipse veniens salvos faciet eos* in italics and adds the reference *Isai. xxxv, 4*; the note at
augustinus.it has "Is 25, 4". Augustine therefore joins the Communion to John's testimony by that
possible echo at most, and no reading rests on it.

**Aquinas in public-domain printings.** The Corpus Thomisticum pages are restricted. The library also
holds Dessain's *In omnes Pauli epistolas* (1857), the Venice *Opera* (1745) and the Parma *Opera* (1863).
Phil 4:4-7, the paragraph on John 1:26, and the part on Isa 35:3-6 were read on their page images in
iteration 1 and are now registered (section 13). The differences that matter are these.

- On *Dominus prope est* Dessain has a fifth nearness, *Item ad remunerandum*, with the reference to Isa 14.
  The web text keeps the reference and lacks the words.
- On Isa 35:4 Parma has *ad remunerationem malorum* and *ad Christi adventum*. The web text has
  *remotionem* and *adventum in carnem*.

**Anthony's sermon.** The Latin web page repeats its section 2 in the place of section 3. Section
3 (the two Advents) is therefore known here from Spilsbury's English only. The other sections
were read in both. The live Latin page no longer had the hash registered
on 1 December, so its state of 3 December is registered separately.

**Bernard.** Read in the 1921 Dublin English; no Latin is held. *Fourth Sermon for Christmas Eve*,
pp. 344, 355-356: "The Lord is nigh" is taken of the coming glory, and men should not be proud
"after beholding the Lord of Majesty living a modest life amongst them". *Fifth Advent sermon*,
pp. 40-43: a hidden middle coming.

## 6. Commentators on this Mass

Every held commentator on the year's Masses was searched. Rupert, Honorius, Sicard and Durandus have the
chants of this Mass. Their lessons vary. Rupert and Durandus have the Gospel of Mt 11, and what Honorius says of his fits that
chapter. Sicard knows both Gospels, and Durandus knows both Epistles. Anthony of Padua has both of the 1962 lessons. Of the
commentators checked, only Guéranger and Schuster treat all ten elements of the 1962 Mass.

| Commentator | Shares | Differs | What he says |
| --- | --- | --- | --- |
| Amalarius, *De ordine antiphonarii* X-XI (PL 105, uncorrected OCR, lines 136825-136970) | The words *Gaudete in Domino* and *Ego vox clamantis*, in the Office | Not the Mass | The responsory *Gaudete in Domino* speaks for God's messenger *ad pauperes et plebem*, who are easily oppressed, and is full of words of comfort. The last Sunday's Gospel is John's *Ego vox clamantis*. |
| Rupert, *De div. off.* III.4 (PL 170) | Introit, Collect, Gradual, Alleluia, Offertory, Communion | Epistle 1 Cor 4, Gospel Mt 11 | The judge who knows hearts consoles those who are judged falsely. *Benedixisti* is in the past tense *quasi jam factum, quia procul dubio futurum est*. At III.11, on the vacant Fourth Sunday, he expounds John 1:19-28. |
| Honorius, *Gemma animae* IV.101 (PL 172 cols. 728-729, page images) | Introit, Collect, Gradual, Alleluia, Offertory, Communion | Epistle on *abscondita tenebrarum* (1 Cor 4); a Gospel *de signis Christi, et Joannis sanctitate* | The Mass is sung in the apostles' person; the two *Gaudete* call the faithful from the Jews and from the Gentiles. In the Collect the faithful ask for light in the darkness of their mind. In the Offertory they give thanks that the Lord has blessed them by his coming. The Communion consoles them by the preachers. The printed reference is *Joan. I*, but "the signs of Christ" fit Mt 11. Phil 4 is on his Fourth Sunday (IV.102). |
| Sicard, *Mitrale* V.3 (PL 213 cols. 207-208) | Introit and the other chants | Gospel *Miserunt* or *Cum audisset* | The joy of preachers. He knows both Gospels on this day. |
| Durandus, *Rationale* VI.5 (Lyon 1612, pp. 163-164) | Introit and chants; Epistle 1 Cor 4 or Phil 4 | Gospel Mt 11 | The Introit speaks of the second coming. Joy is said twice because spiritual joy makes bitter things bearable, or for both comings. *Miserunt* is on his Fourth Sunday (VI.11). |
| Anthony of Padua, *Sermones*, *Dominica III de Adventu* ("Sermo in tertia dominica Adventus, de epistola beati Pauli: *Gaudete in Domino*") | Epistle, Phil 4:4-7, expounded whole under the heading *De epistola missae sermo*; Gospel, John 1:26, quoted as *in hodierno evangelio* | Nothing differs in what he names. He does not mention the chants or the prayers. | He joins the Epistle's *Dominus prope est* to the Gospel's *Medius vestrum stetit* (section 4). |
| Guéranger, *Liturgical Year* I, pp. 206-215 (1870 English) | All ten elements | None | On the Gospel: "our Lord may be near, he may even have come, and yet by some be not known!" On the Communion: "He that is coming is God; but he comes to save his creatures". The Postcommunion asks that the secret visit received now may fit the Church for the solemn one at Christmas. |
| Schuster, *Sacramentary* I, pp. 325-329 | All ten elements | None | The joy is inward peace. John is "an echo, a shadow". |

Alphonsus's *Sermoni compendiati* are catalogued and not held. His Christmas discourses treat the
Communion's verse (section 4). The Roman Breviary's lessons of this Sunday (Bute's English, 1908)
are Leo on the December fast and, for the Gospel, Gregory's homily 7.

## 7. Textual difficulties

1. **John says he is not Elias and not a prophet; Christ says that he is.** (Jn 1:21; Mt 11:9, 14.)
   Gregory and Augustine: he is Elias in spirit and office, not in person. Chrysostom: "the
   prophet" is the one Moses promised (Deut 18:15). Bonaventure: John answers the questioners'
   intention. The humility reading rests on this.
2. ***Medius vestrum stetit, quem vos nescitis*.** Who stood where, and why unknown? Section 8.2.
3. **"The Lord is nigh": which nearness?** Section 8.3.
4. **The Offertory speaks of salvation as done, and the Alleluia still begs for it.** *Benedixisti* and
   *remisisti* stand in the past tense beside *veni, ut salvos facias nos*. Augustine meets the same
   question inside Psalm 84, where verse 5 prays for what verses 2-4 speak of as done. His answer is that
   the thing has not yet happened. The prophet saw it as certain and for that reason prayed for it
   (84.3, 84.6). Rupert says the same of this Offertory. Bellarmine's answer is close: the psalm discloses
   God's decree and then prays for its execution. Those answers are about the prophet, who spoke before
   Christ came. For the Church, to whom Christ has come, Augustine has another sentence, on verse 8: Christ
   has been given as man and is still to be given as God (84.9). Honorius takes this Offertory as the
   faithful's thanks for the Lord's coming.
5. **The Communion omits the vengeance.** Isa 35:4 gives the fearful a God who "will bring the revenge
   of recompense". The antiphon keeps "our God will come and will save us" (Lasance). Only the omission is
   the antiphon's own (section 2). Jerome makes the judge's
   coming the very reason for courage. Alphonsus says the recompense was paid by the Son.

## 8. Material disagreements

### 8.1 Why the envoys ask
Chrysostom, Gregory and Augustine (*Sermo* 293.4, on the leaders' later question) see ill will.
Chrysostom adds that they flatter John to make him claim the title. Origen separates the envoys of
verse 19 from the Pharisees of verse 24 and thinks better of the first. Bonaventure follows
Chrysostom. A homily should not present their motive as the Gospel's own statement.

### 8.2 "In the midst of you"
Aquinas gives four explanations: Christ lived among men and was not recognized; as God he is in the midst
of all things; he shines in every understanding; he was foretold in the Scriptures the Pharisees read. He
credits the first to Gregory, Chrysostom and Augustine, and the next two to Origen. Cyril agrees with the
first. Anthony and Bonaventure (*Collatio* IV) add the mediator of God and men.

### 8.3 "The Lord is nigh"
Chrysostom, Theodoret, Bernard and Durandus take it of the coming judgment or glory. Augustine
(*Sermo* 171) and Anthony take it of the incarnate Lord now near. Aquinas allows five nearnesses, and
his second (the flesh) and fifth (the reward) are the two sides. These are different answers, and readings
1 and 4 keep them apart.

### 8.4 Isa 35:4
Jerome refers it to the first coming. Aquinas reads it first of the deliverance from the Assyrians and
allows Christ's coming. Jerome says that the Jews and those he calls
Judaizers refer it to the second. Durandus refers the Communion to the second.

### 8.5 The latchet
The lowest of services (Chrysostom); the custom of the bridegroom (Gregory's first explanation); the
mystery of the Incarnation (Gregory's second, Origen, Bonaventure, Rupert).

### 8.6 Bethania or Bethabara
Origen (*In Io.* VI.24) knew most copies read Bethania and preferred Bethabara. Chrysostom and Aquinas
discuss it. The Missal and the Vulgate read *Bethania*. Nothing in the readings depends on it.

## 9. Chronology: the generated record inspected

research/chronology.toml, chronology-annotations.tex and chronology-table.tex were generated on 3
December 2026 with `tools/tpt proper-chronology`. Every row was read against its passage.

- **Introit and Epistle**, Phil 4:4-7: composition only, from Rome in the cited account; proposals span
  A.D. 61-64. The label on the passage agrees with Phil 1:1 and 4:2-7.
- **Introit verse and Offertory**, Ps 84:2 and 84:3: a Korahite psalm, with the sources' own range.
  The release it remembers has no stated date, and the row says so. No event is assigned: the
  *Expositiones* think of Babylon's captivity, Augustine and Cassiodorus of sin.
- **Gradual**, Ps 79:2 and 79:3: composition before c. 165 B.C.; the distress it prays about is
  undated.
- **Communion**, Isa 35:4: attributed to Isaiah's ministry, B.C. 740-701 in the cited account.
- **Gospel**, John 1:19-28: the event below, and two composition rows.
- **Alleluia**: no row of its own. Its words are Ps 79:3, which the table dates under the Gradual. The
  calendar finding aid marks the chant as composed (section 11).

### 9.1 The Gospel's event, added to the shared corpus

The corpus described John 1:19-28 for the reader and held no event for it, so the Gospel showed only
"Date unresolved". The existing description was kept. This stage added
`life-of-christ.embassy-of-the-jews-to-john-the-baptist` (event, binding and setting, in
`src/sources/chronology/`). Its date is derived from A. J. Maas's First Journey, "December, A.U.C. 778 -
Spring, 779", by his own equation of A.U.C. 782 with A.D. 29: A.D. 25-26. Maas does not name the
envoys. The Gospel's "The next day" (1:29, 1:35) places the questioning inside the journey on which the
first disciples were called. Cornelius a Lapide puts the same testimony about 55 days after the
Baptism, about 1 March, without a year. The printed page of Maas was not read for this; the article
text was.

## 10. Negative results and unresolved leads

- **Amalarius on this Mass.** Searches of the PL 105 text for *Dominus prope est*, *Miserunt Jud*,
  *Benedixisti* and *Aurem tuam* find no line (receipts in research/source-bindings.toml). They are
  literal searches of an uncorrected OCR and prove no absence. The Office passages above were found and
  read.
- **Leads not used**, each with its reason in section 3.1: Theodoret and Cassiodorus on Ps 79, Jerome on
  Isa 40:3, Lombard on Ps 84, Hugh of St Cher, Theophylact on John 1, and the authors not registered.
- **Bede on John** was found inside the PL 92 volume registered for Luke, and Theodoret and Theophylact on
  Philippians inside volumes registered for other books. Other Migne volumes may hold more.
- **Not traced**: the date at which *pusillanimis* became *pusillanimes* in the Communion, and which older
  Latin text its "our God" and "save us" come from (section 2 gives two texts that have them); the origin
  of the Introit's *enim*, which Dessain's text of Aquinas also has in Phil 4:5.
- **No Father on the prayers.** The Collect, Secret and Postcommunion have only liturgical commentators.

## 11. Shared-record defects, reported and not repaired

1. `src/sources/calendars/roman-1962/propers.yaml` marks the Alleluia as composed, so `proper-chronology`
   lists no Scripture for it. Its words are Ps 79:3 with *Domine* added. The 1962 page prints no citation
   for the verse (printed p. 5, no. 25), and the calendar's note keeps the chant apart from the Gradual's
   psalm on purpose ("not clamped to Psalm79 Gradual above"). The owner may want to record the source of
   the words. The documents name Ps 79:3 as that source where they treat the chant.
2. `author-standing-v1.toml` has no row for Bernard of Clairvaux or Alphonsus Liguori.
3. `formulary-loci.yaml` lists none of the five medieval chapters in section 6 for `advent-3`.
4. Four tests in `tools/tests/test_chronology.py` fail on records this stage did not touch (Luke's
   prophecies in the Temple, 2 Peter, and the attributed scope of Pss 22, 24 and 62), and two more
   on the cold-review remediation manifest. The research stage made no run before its own edits.
5. The record of *Ante-Nicene Fathers* IX names John Patrick as the translator of Origen on John. The
   title page in the retained text names Allan Menzies.

## 12. Evidence bounds

The medieval liturgical texts other than Honorius were read in uncorrected OCR and not collated with
page images. Short quotations from them are normalised for evident misreadings. Cyril, Origen, the
Chrysostom homilies, Bernard and Anthony's section 3 were read in English. Bonaventure was read in
uncorrected OCR. Of Aquinas, only the three places named in section 5 were read on page images. Source registration
compared the admitted English of Chrysostom on John, Augustine's Tractate 4 and Cyril with page images.
It did not compare Origen's English, Chrysostom on Philippians or the Latin of Augustine on Psalm 79. Nothing here claims that a
work was read beyond the passages named.

## 13. Source registration

research/source-dispositions.toml gives the outcome for every bound source. The table lists what the
library gained for this study. Every admitted passage has its place in the commentary library under the
verses named.

| Witness | What was registered | Outcome |
| --- | --- | --- |
| FSSP and ICRSP France, Ordos for 13 December 2026 | The two responses read on 3 December | Not commentary. Text not retained: rights unresolved. |
| Augustine, *Sermo* 171 | Migne's Latin, whole | Admitted at Phil 4:4-6 |
| Augustine, *Sermones* 21.2 and 46.23 | Migne's Latin, excerpts | Admitted at Phil 4:5-6 and Ps 79:2-3 |
| Augustine, *Sermones* 288.2, 293.3 and 293.5 | Migne's Latin, excerpts | Admitted at John 1:20-23 and, for 293.5, at Isa 63:9 (section 5) |
| Augustine, *Sermones* 293.4, 293.5 (close), 293.6 (opening) and 288.5 (close) | Migne's Latin | Admitted at Ps 131:17-18 with Matt 21:23-27; John 1:14; John 1:27 with Matt 11:11; and John 3:30 |
| Aquinas on Phil 4:4-7 and Isa 35:3-6 | The Latin of 1857 and 1863 | Admitted at those verses |
| Aquinas on John 1:26 | The Latin of 1745 | Registered, but deferred from the commentary library, whose records cannot yet place it. |
| Jerome, *In Is.* XVII, on Isa 63:8-10 | The Latin at la.wikisource | Admitted at Isa 63:8-10 |
| The same sermons at augustinus.it | *Sermones* 171, 288 and 293 | Rejected as text: the pages name no edition or licence. |
| Augustine, *En. in Ps.* 79.1-4 | The Latin at la.wikisource | Admitted at Ps 79:1-4, with Coxe's English |
| Augustine, *Tr. in Io.* 4.5, 6, 8 and 9 | Gibb's English | Admitted at John 1:21 and 1:24-27 |
| Chrysostom, *Hom. in Io.* 16 and the opening of 17 | The NPNF English | Admitted at John 1:19-28 |
| Cyril, *In Io.* I.10 | Pusey's English, pp. 127 and 129 | Admitted at John 1:22-23 and 1:26-28 |
| Origen, *In Io.* VI.15 and VI.22 | Menzies' English | Admitted at John 1:26-27 |
| Theodoret, *In Phil.* 4:4-7 | Migne's Greek | Admitted at Phil 4:4-7 |
| Anthony of Padua, Advent III, Latin | The page's state of 3 December | Deferred: the page grants no right to reproduce it. |
| A. J. Maas, "First Journey" | A passage in the registered article | Not commentary |

Passages that the library already held were admitted for Gregory, Jerome, Cassiodorus, Bellarmine,
Augustine on Psalms 79 and 84, Chrysostom on Philippians and Origen on Bethabara. Bonaventure,
Anthony, Bernard, Alphonsus, the *Expositiones*, Theophylact, Bede and Cornelius were deferred, and the
file says what each still lacks. No public-domain English was found for the five sermons of Augustine, for
Theodoret, or for Aquinas on Philippians and Isaiah.

## 14. Binding notes

Every witness of sections 4 and 6 is bound in research/source-bindings.toml with its current
fingerprint. The catalogued leads of section 10 are bound as leads and were not read.
