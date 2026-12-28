# Research scope — `PC-S06-B`, The Holy Family of Jesus, Mary and Joseph, Year B

Research stage of `proper-study` v23, run `58f4a59d93749888`, 23 December 2026,
iteration 0, seeded at commit `81414be0951a4ed6344517e23035ef869cfa700e`. Done by
a Claude Code harness subagent (model `claude-opus-5-6`, provider `claude`). It
continues the research of 16 December 2026 in the unfinished v22 run
`d970b2ffa223b599` (model `claude-opus-5-5`), whose readings of the sources are
kept where they are still dated 16 December below. What 23 December added or
corrected is listed at the end of section 1.
This record states what was read, where, in what form, and what was not read.
Text control is in [`../propers/verified.md`](../propers/verified.md) and the
[owner](../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md),
which this stage read and did not change; the identity in
[`../instance/manifest.md`](../instance/manifest.md); the reasoning in
[`interpretations.md`](interpretations.md); source use in
[`source-bindings.toml`](source-bindings.toml).

`research/context.md`, as corrected on 23 December, was read whole and is
followed here; research changed nothing in it on that date. On 16 December its
boundary statements were checked against the tracked Clementine and
Douay–Rheims. No other provider's leaf, owner, production or release record of
this identity was opened, and none of Claude's other Christmas identities. One
search for Psalm 104 across the tree on 23 December listed file names in other
providers' leaves; none was opened.
Nothing here comes from the 1962 Missal or its propers.

## 1. How far the sweep goes

`tools/tpt commentary-work-index discover --max-results 0` was run on
16 December 2026 for every appointed passage, in the Vulgate numbering the index
uses, and again on 23 December, because the library had grown: Sirach 3:3–7 and
3:14–17; Genesis 15:1–6 and 21:1–3; Psalm 127:1–5 and 104:1–9 (`--numbering
vulgate`; together they cover both responses, the unsung v. 5 and the psalm
titles); Colossians 3:12–21, which contains the Alleluia's 3:15–16; Hebrews
11:8–19 and 1:1–2; Luke 2:22–40 and 2:15–16; Baruch 3:36–38. `tools/tpt
commentary-work-index formulary` was run on both dates for the postconciliar
`holy-family` Mass (registry pc-s06). The hashes of the outputs are in the
stage's result notes. Uncapped, the index listed the same works on both dates:

| Passage | Leads with held text | Leads with nothing registered |
| --- | --- | --- |
| Sirach 3 | Lapide; Hugh of Saint-Cher (restricted) | Lyra; Rabanus Maurus on Ecclesiasticus; Denis (two works) |
| Genesis 15:1–6 | Ambrose, *De Abraham*; Augustine, *Quaest. in Hept.* and *Civ. Dei*; Lapide; Chrysostom, *Hom. in Gen.*; Rabanus; Theodoret; Alcuin; Bede, *In princ. Gen.*; Jerome, *QHG*; Hugh | Cyril, *Glaphyra*; Ephrem; Isidore; Lyra; Denis; Rupert; Didymus; Origen, *Hom. in Gen.* |
| Genesis 21:1–3 | The same held works, less Augustine's *Civ. Dei* listed as a lead (its XVI.31 is a held fragment) | As for Genesis 15 |
| Psalm 127 (128) | Augustine, *En.*; Cassiodorus; Hilary, *Tract.*; Chrysostom, *Expositio*; Peter Lombard; Bellarmine; Theodoret; Hugh; Prosper; Athanasius, *Expositiones* | Lyra; Albert; Denis; Jerome (two works); Alcuin |
| Psalm 104 (105) | Augustine; Cassiodorus; Lombard; Bellarmine; Theodoret; Hugh; Prosper; Athanasius | Lyra; Albert; Denis; Jerome (two works) |
| Colossians 3 | Lapide; Chrysostom; Theodoret; Aquinas; Hugh; Theophylact; Ambrosiaster | Lyra; Lombard; Denis |
| Hebrews 11 and 1 | Lapide; Chrysostom; Theodoret; Aquinas (Corpus Thomisticum, restricted); Hugh; Theophylact | Lyra; Lombard; Denis |
| Luke 2:22–40 | Ambrose, *In Luc.*; Bede, *In Luc.*; Lapide; Cyril, *Comm. in Luc.*; Hugh; Origen, *Hom. in Luc.*; Aquinas, *Catena aurea*; Augustine, *De cons. ev.* and *Quaest. ev.*; Gregory, *Hom. in Ev.* | Albert; Bonaventure; Denis; Lyra; Theophylact; the *Glossa* |
| Luke 2:16 | As Luke 2:22–40 | As Luke 2:22–40 |
| Baruch 3:38 | Lapide; Theodoret; Hugh | Albert; Lyra; Denis (two works) |

Held fragments under no lead included, for Luke 2:22–40, the Codex Zacynthius
scholia (Titus of Bostra, Cyril, Basil's Epistle 260), Ambrose's *De Abraham*
II.53, *Hexameron* 5.62 and *De interpellatione* 4.16, Augustine on Galatians
30 and *Quaest. in Hept.* 3.40, Hippolytus, Ambrosiaster's *Quaestio* 77,
Rufinus on the blessing of Asher, Chrysostom on Matthew 9.5 and on 2 Corinthians
5, and Challoner on 2:34; for Baruch 3:38, Augustine, *Civ. Dei* XVIII.33,
Eusebius's *Eclogae* and Challoner; for Psalm 127:3, Ambrose's *De Nabuthae* 24
and *Hexameron* 3.52; and for Psalm 127, Athanasius's *Ad Marcellinum* 15.

On 23 December the fragment list also gave, under no lead, Eusebius on Psalms
127 and 104, Hesychius, Didymus and Hilary at Psalm 104, Bernard and Clement of
Alexandria at Hebrews 1:1–2, Eusebius's *Quaestiones ad Stephanum* 16 for Luke 2,
and Chrysostom and Aquinas at Baruch 3:36–38. Of these only Eusebius on the two
psalms was read.

The `formulary` command compared 40 Mass-keyed commentary loci with this
formulary's elements and found none sharing an element. Its element list shows
the Missal antiphons and orations, Sirach, Psalm 128 and Colossians 3:12–21;
the Year B readings and psalm, both Alleluia verses and the Gospel are "no text
held" in the calendar's finding aid, so that comparison did not test them. A literal search of eight liturgical commentators'
text layers for the Purification, the Holy Family, the Gospel's incipits and
the Communion antiphon (section 3.11) went further.

What was read is listed in section 3 and bound in `source-bindings.toml`. Of
the held leads, these were not opened: Hugh (restricted), Rabanus and Alcuin on
Genesis, Jerome's *Hebrew Questions*, Bede *In princ. Gen.*, Augustine's
*Quaestiones in Heptateuchum* and *Quaestiones evangeliorum*, Gregory's
homilies, Cassiodorus, Peter Lombard, Prosper, Theophylact, Ambrosiaster on
Colossians, Origen's homilies, Theodoret except on Psalm 104, and Lapide on
Luke 2, Colossians 3, Hebrews 11 and Genesis (section 4). The readings each
rest on Fathers and Doctors who were read; the unopened leads are named so that
a reviewer can see what a negative statement here does not cover.

**What 23 December added or corrected.**

- *Read for the first time:* the *Catena aurea* on Luke 2:22–40; Ambrosiaster,
  *Quaestio* 77; Bellarmine on Psalms 104 and 127; Athanasius and Eusebius on
  both psalms; Theodoret on Psalm 104 (context only); Chrysostom's Homily 1 on
  Hebrews; Haydock on Psalm 104; First Paralipomenon 16; the Greek of Sirach 3,
  Psalm 104 and Baruch 3.
- *Corrected from the context:* the sung verses of Psalm 105, the Genesis
  titulus, the source of the shorter Colossians, and further places where the
  study text and the proclaimed text part.
- *The first review's findings.* RES-001: *Notitiae* 44 and the ICEL Antiphonary,
  on which the owner's conclusions rest, are now bound. RES-002: the occasion of
  Psalm 104 is discussed in section 8. RES-003: Reading 3 no longer credits the
  first reading with the day of tribulation, which is Vulgate 3:17b and unread.

## 2. Biblical contexts read

In the tracked Clementine Vulgate and Douay–Rheims (Challoner), by research,
on 16 December 2026, and First Paralipomenon on 23 December:

| Element | Appointed | Context read |
| --- | --- | --- |
| First reading, principal | Ecclus 3:3–7, 14–17a (Vulgate) | 3:1–34 |
| First reading, Year B | Genesis 15:1–6; 21:1–3 | 15:1–21; 21:1–8 |
| Psalm, principal | Ps 127:1–5 | Ps 127:1–6; Ps 126 (Douay–Rheims) |
| Psalm, Year B | Ps 104, cited 1–2, 3–4, 5–6, 8–9; sung in the United States 1–2, 3–4, 6–7, 8–9; response 7a, 8a | Ps 104:1–15; 1 Paralipomenon 16:1–43 |
| Second reading, principal | Colossians 3:12–21 or 3:12–17 | 3:1–4:1 |
| Second reading, Year B | Hebrews 11:8, 11–12, 17–19 | 11:8–22 |
| Alleluia verses | Colossians 3:15a, 16a; Hebrews 1:1–2 | Colossians 3; Hebrews 1:1–4 |
| Gospel | Luke 2:22–40 or 2:22, 39–40 | 2:8–52 |
| Entrance antiphon | Luke 2:16 (with v. 15's *pastores*) | 2:8–20 |
| Communion antiphon | Baruch 3:38 (with v. 36's *Deus noster*) | 3:9–38 |

The *Nova Vulgata* Sirach was fetched again and chapter 3 read on 16 December
(section 5); the other *Nova Vulgata* readings are context resolution's. The
Greek was read on 23 December in Swete's edition, in the library's tracked verse
text: Sirach 3:1–21, Psalm 104:1–9 and Baruch 3:35–38.

## 3. Reception matrix

Roles: **carrier** (a Father or Doctor whose reasoning a reading rests on),
**support** (an author who agrees but does not carry the reading), **analogue**
(an author on another text who supplies a parallel), **liturgical** (a
commentator on another Mass that shares an element), **structural** or
**context only** (a censured writer, read, used for no interpretive claim),
**negative** (searched, nothing at the locus), **lead** (not read).

Standing is from `src/sources/inventories/author-standing-v1.toml`. Fathers:
Ambrose, Augustine, Basil, Bede, Cyril of Alexandria, Hilary, John Chrysostom.
Athanasius is a Father too, and support here. Doctors: Thomas Aquinas, Robert
Bellarmine. Ecclesiastical writers: Cornelius a Lapide, Richard Challoner, Titus
of Bostra, Eusebius of Caesarea, Ambrosiaster (none recorded as censured).
Servant of God: Prosper Guéranger. George Leo Haydock is cited for the history
of Psalm 104 only. Two writers whom the sweep listed are censured:
**Origen** (the Alexandrian synods under Demetrius, 231–232; the Council of
Alexandria under Theophilus, 400; the synod of Constantinople under Mennas, 543)
and **Theodoret of Cyrus** (the Second Council of Constantinople, 553). Both
supply structural or contextual evidence only, and no reading here is set
against either of them. Of Origen only the extracts in the *Catena aurea* were
read; of Theodoret only Psalm 104:1–15.

### 3.1 First reading, principal set — Sirach 3:2–6, 12–14 (Vulgate 3:3–7, 14–17a)

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Lapide | *In Ecclesiasticum* 3:3, 3:4–5 (Lapide.org English) and 3:16 (Latin, Vivès 1891, IX, pp. 120–121) | God transferred his honour and authority to parents as his vicars; keeps the Clementine *Qui diligit Deum* and explains it as loving God by honouring parents, reporting the Syriac "he who honours his father, his sins will be forgiven"; the third reading of 3:16, which he prefers, concerns the mother’s harshness patiently borne | support; textual witness (section 7) |
| Bede | Hom. I.15, *In Purificatione*, PL 94 (OCR lines 5247 and 5258–5571) | Quotes Ecclus 3:20, *Quanto magnus es* (in his form *tanto humilia te in omnibus*), of Mary, who above the law by privilege submitted to it as an example of humility | carrier for the join to the Gospel, Reading 1; the verse is outside the reading |
| Hilary | *Tract. in Ps.* 127 | Not on Sirach; analogue for the fear of the Lord and the household (3.3) | analogue |
| Rabanus Maurus, Lyra, Denis | — | Not registered | lead |
| Hugh of Saint-Cher | — | Restricted, not read | lead |

The Greek (Swete) stands with the *Nova Vulgata* and the proclaimed sense at
3:3 and 3:14 and has no equivalent, in that text, of the clause the *Ordo* takes
for its titulus (`propers/verified.md` finding 1).

No Father's comment on Sirach 3:2–6, 12–14 is held. Every reading treats the
first reading's own sense from its words and Lapide's support, and says so.

### 3.2 First reading, Year B — Genesis 15:1–6; 21:1–3

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Ambrose | *De Abraham* I.20–21; II.48; Migne PL 14, Latin (passages) | The heir *qui exierit de te* is Isaac and, through him, Christ, Abraham's son (Matthew 1:1); the stars are a posterity sharing the resurrection; Abraham believed *Christum sibi per susceptionem corporis haeredem futurum* (John 8:56) and sought no reason; he desired the Church's free offspring | carrier, Reading 2 |
| Augustine | *Civ. Dei* XVI.23, 31, 32, Dods (passages) | Faith reckoned before circumcision; Isaac named for laughter, Sarah's of joy; Abraham believed the son would rise again; in Isaac the children of the promise are gathered in Christ | carrier, Reading 2 |
| John Chrysostom | *Hom. in Gen.* 36 and 45, English from the Greek (passages) | Faith takes courage in the power of him who promised when the promise does not follow human sequence; Sarah, barren and old, bears by grace what nature forbade | carrier, Reading 2 |
| Rabanus, Alcuin, Bede, Jerome, Augustine's *Quaestiones*, Lapide | held | Not opened | lead |
| Theodoret | *Quaest. in Oct.* | Censured; not opened | lead |

### 3.3 Responsorial psalm, principal set — Psalm 128 (127):1–2, 3, 4–5

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Augustine | *En. in Ps.* 127, §§1–5, Coxe (passages) | The many who fear the Lord are one in Christ; "thy wife" is the Church, the sides of the house those who cling to Christ; the wife and the children are the same; Mary was among the sides of his House not by kinship of flesh but because she heard the word of God and kept it | carrier, Reading 1, for the ecclesial sense |
| John Chrysostom | *Expositio in Ps.* 127, section 3, the library's English of PG 55 | The household's goods are given over and above to those still led by sense; the chief reward of those who fear God is the fear itself and the unseen goods | carrier, Reading 1, for the literal sense received as addition |
| Hilary | *Tract. in Ps.* 127, CSEL 22 (passage), whole | The fear of the Lord is never left alone in Scripture; if domestic blessings were the whole blessedness, Abraham, whose wife was barren and whose son he was told to offer, and Jacob, mourning Joseph, would have lacked it; the wife is wisdom | carrier, Readings 1 and 2 |
| Robert Bellarmine | Ps 127, explanations 1–3 and 4–6, O'Sullivan's abridged English (passages) | The fear that never falls from grace; happiness not in great riches; a fruitful wife a blessing "to a certain extent", which God withheld from Abraham and Sarah, Isaac and Rebecca, Zachary and Elizabeth, as he gave the greater gift of virginity to the Blessed Virgin, John the Baptist and Joseph; children taught from infancy to fear God; also of spiritual children | carrier, Reading 1, for the literal sense received as a lesser blessing |
| Athanasius | *Expositiones in Psalmos* 127, English (passage; under his name) | To the one who fears the Lord a good wife is given; the good things of Jerusalem are spiritual | support |
| Eusebius | *Comm. in Ps.* 127:1–3, English (passage) | Even by the letter these things are given "as to one imperfect"; not wife and children simply, but a wife like a vine and children like olive plants | support |
| Ambrose | *De Nabuthae* 24; *Hexameron* 3.52 | Held fragments on v. 3; not opened | lead |
| Cassiodorus, Prosper, Lombard | held | Not opened | lead |
| Theodoret | held | Censured; not opened | lead |

### 3.4 Responsorial psalm, Year B — Psalm 105 (104), cited 1–2, 3–4, 5–6, 8–9, sung 1–2, 3–4, 6–7, 8–9; response 7a, 8a

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Augustine | *En. in Ps.* 104, §§1–6, Coxe (passages) | The psalm opens with praise; "seek his face evermore": faith has found him, hope seeks him, love seeks him the more; the God of Abraham, Isaac and Jacob; v. 7, sung whole in the United States: not the God of the Jews only, because the Church, where his judgments are preached, is in all the world; how a covenant over a land can be everlasting | carrier, Reading 2 |
| Robert Bellarmine | Ps 104, explanations 1, 3–4, 7–8, 9–12, O'Sullivan's abridged English (passages) | V. 4, citing Augustine: they who seek his face have found him by faith and seek him still by hope and desire. Vv. 7–8: the everlasting compact with Abraham fulfilled in Christ. Vv. 9–12: the promises to the patriarchs, a figure of the kingdom of heaven | carrier, Reading 2, for vv. 7–8 |
| Eusebius | *Comm. in Ps.* 104, English (passages) | The covenant word is that all nations be blessed in Abraham's seed, fulfilled through Christ | support, Reading 2 |
| Athanasius | *Expositiones in Psalmos* 104, English (passage; under his name) | The Spirit bids the apostles make God's works known among the nations | support |
| Haydock | Note on Ps 104, with Berthier and Calmet (passage; page image of the Loreto facsimile, printed p. 769) | The occasion: section 8 | historical note only |
| Theodoret | *Interp. in Ps.* 104:1–15 (passage) | Refers the oath to Genesis 22 | context only (censured) |
| Cassiodorus, Prosper, Lombard | held | Not opened | lead |

### 3.5 Second reading, principal set — Colossians 3:12–21 or 3:12–17

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| John Chrysostom | *Hom. in Col.* 8, 9, 10, NPNF (passages) | "Put on" as God's elect; forbear and forgive as Christ forgave; love the bond that holds the virtues together; the peace of God as umpire in the contest of the thoughts (8). Psalms for the household rather than histories; do everything in the Lord's name, giving thanks before and after (9). The reciprocal commands to wives and husbands, children ("in the Lord", well-pleasing to God, not only from nature) and fathers, who are not to make their children contentious (10) | carrier, Readings 1 and 3 |
| Thomas Aquinas | *Super Col.* 3, l. 4, Thompson English and Marietti Latin (passages) | The law of charity does not remove the law of nature but perfects it, by which the child is under the father's care; *ut non pusillo animo fiant*, because men keep the impression of childhood | carrier, Reading 1 |
| Lapide | held, verse by verse | Not opened | lead |
| Ambrosiaster | PL 17, verse by verse | Held; not opened | lead |
| Theodoret | held | Censured; not opened | lead |

### 3.6 Second reading, Year B — Hebrews 11:8, 11–12, 17–19

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| John Chrysostom | *Hom. in Heb.* 23 and 25, Gardiner (passages) | "By faith also Sarah herself", Sarah as subject; her laughter of unbelief and her fear of faith (23). Abraham did not measure God's power by human reasoning; he received Isaac back "in a figure", by the ram slain in his stead; here it is the Son of God who is slain (25) | carrier, Reading 2 |
| Augustine | *Civ. Dei* XVI.32, Dods (passage) | Hebrews 11:17–19 explained: in the similitude of him who spared not his own Son; Isaac carries the wood as the Lord his cross; the ram is Jesus | carrier, Reading 2 |
| Thomas Aquinas | *Super Heb.* 11, l. 4, Corpus Thomisticum (restricted artifact, read in scratch) | Abraham believed God could raise the dead, the greatest argument of faith; *parabola, idest figura, Christi futuri*: the ram the humanity on the cross, Isaac the divinity | carrier, Reading 2 |
| Lapide; Challoner on 11:8, 11:19 | held | Not opened | lead |

### 3.7 Alleluia verses — Colossians 3:15a, 16a; Hebrews 1:1–2

Colossians 3:15–16: Chrysostom, Hom. 8 and 9 (3.5). Hebrews 1:1–2: Chrysostom's
Homily 1 on Hebrews (Gardiner; passage) was read. To the fathers God sent
prophets, "to us the Son"; the last days are the time "when there was no
expectation of deliverance". It carries Reading 2's use of the verse; the join to
Abraham's promise is synthesis, as is every use of the verse in the other two
readings. Lapide on 1:1–2 is held and was not opened.

### 3.8 Gospel — Luke 2:22–40 or 2:22, 39–40

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Ambrose | *In Luc.* II.55–62, CSEL 32 (2.55) and Migne (II.56–62), Latin (passages) | The child *factus est … sub lege, ut eos qui sub lege essent lucrifaceret*; the law a type; *omne masculum adaperiens uuluam* (Schenkl) fulfilled in him alone; every age and both sexes bear witness; *accipiat in manibus Verbum Dei*; the Lord come as judge discerning the just and the unjust (2:34); *Nec littera, nec historia docet* that Mary died by the sword: her prudence was *haud ignaram mysterii coelestis*, and the sword is the living word of God (Hebrews 4:12); the virgin, the married woman and the widow all prophesy | carrier, Readings 1 and 3 |
| Ambrose | *In Luc.* II.63 (Migne) | On 2:42–46: he who according to the flesh was filled with the wisdom of God and grace | support, Reading 1 |
| Ambrose | *De interpellatione* 4.16, CSEL 32.2 (passage) | *Maria, cuius animam gladius dei transit et diuidit* | support, Reading 3 |
| Bede | *In Luc.* I, PL 92 cols. 341–348 (wikitext, registered remote, read in scratch) | 2:22: neither the Son nor the mother needed victims; *legi est sponte subjecta* so that we might be loosed; 2:24: the poor man's offering; 2:33: why Joseph is called father; 2:34: fall to those who stumble, rising to those who believe; the sign is faith in the cross; 2:35: *Nulla docet historia* that Mary died by the sword; the sword is grief at the passion; though she did not doubt he would overcome death, she could not see him crucified without grief; the Church's soul is pierced still; 2:40: *Notanda distinctio verborum*: he grew in that he had put on human frailty, and as eternal Word needed neither growth nor strengthening | carrier, Readings 1, 3 |
| Bede | Hom. I.15, *In Purificatione*, PL 94 (OCR) | Those who owed the law nothing submitted to it; Mary, above the law by singular privilege, *legalibus subdi non refugit* for an example of humility; Simeon and Anna figure the synagogue; the sword the affect of the passion: she did not doubt he would rise as God, yet grieved that her flesh's son should die | carrier, Readings 1 and 3 |
| Cyril of Alexandria | *Comm. in Luc.*, Sermons III (on 2:21 and, outside the verified extract, 2:22–24), IV, V (opening), Payne Smith (passages and artifact) | The Lawgiver subject with us to his own law; presented in our nature and numbered among the firstborn; the turtle and the dove; Simeon's sign is the cross; unbelievers fall on the stone, believers rise; the sword the sharp pain of seeing him crucified, not yet knowing he would be mightier than death; growth belongs to the human nature, the Word showing his wisdom by degrees | carrier, Readings 1, 3 |
| Cyril | Codex Zacynthius scholia 083-2, 086-2, 086-3, 087-2, Houghton English (passages) | A virgin needs no purification; the stone of stumbling; the sign the cross; the sword the temptation, or the passion itself | carrier, Reading 3 |
| Basil | Epistle 260 in scholia 086-1, 087-1, 088-1 (passages) | The fall and rising are of the same persons; the sword the testing word; at the passion a doubt would pierce Mary's soul, then a swift healing would confirm her faith | carrier, Reading 3 (material disagreement, section 7) |
| Augustine | *De cons. ev.* II.2–3, CSEL 43 (passage) | Luke calls both *parentes* and says *pater eius et mater*; Joseph is Christ's father by marriage without carnal union, more closely than by adoption | carrier, Reading 1 |
| Titus of Bostra | Scholium 083-1 | He was clean not by cleansing; the offering for one who needed none | support, Reading 1 |
| Challoner | Note on 2:34 | Ruin to the wilfully blind, resurrection to those who believe | support, Reading 3 |
| Guéranger | Purification Mass (section 3.11) | Admiration at the fidelity of the Child and his Mother to the Law | liturgical, Reading 1 |
| Ambrosiaster | *Quaestio* 77, CSEL 50, Latin (passage) | Those who seemed to stand by observance of the law fall, those of no standing in it rise by believing; Mary too would doubt at the Lord's death, *ita tamen, ut resurrectione firmaretur*; the doubt passed through and did not settle | support, Reading 3 |
| *Catena aurea* | On Luke 2:22–40, Oxford English (OCR of the printed volume, pp. 79–95) | Extracts of Athanasius, Gregory of Nyssa, Ambrose, Cyril, Bede, Augustine, Basil, Photius and others. No sense of 2:34 or 2:35 beyond those listed in section 7. It prints part of Ambrosiaster's *Quaestio* 77 as Augustine's, *De Nov. et Vet. Test.* 73 | finding aid; checks the range of readings, carries nothing |
| Origen | *Hom. in Luc.* 14–20 | Censured; not opened, except as extracts in the *Catena* | lead |
| Lapide; Gregory; Augustine, *Quaest. ev.*; Ambrose, *Hexameron* 5.62 | held | Not opened | lead |

### 3.9 Entrance antiphon — Luke 2:16, with *pastores* from v. 15

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Ambrose | *In Luc.* II.53 (Migne) | *Vides festinare pastores; nemo enim cum desidia Christum requirit*; the shepherds believed the angel; from the shepherds Mary gathers faith | carrier, Reading 1 |
| Bede | *In Luc.* I on 2:16–17 (passage, Paris 1862 printing); Hom. I.6, *In aurora Nativitatis* (PL 94, lines 2049–2175) | *Neque enim cum desidia Christi est quaerenda praesentia*; they found him because they ran with unfeigned faith; let us hasten, not with our feet but by progress in good works | carrier, Reading 1 |
| Origen | *Hom. in Luc.* 13 | Censured; not opened | lead |

### 3.10 Communion antiphon — Baruch 3:38, with *Deus noster* from v. 36

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Augustine | *Civ. Dei* XVIII.33, Dods (passage) | Cites Baruch 3:35–38, as Jeremiah's or his secretary's, among the prophecies of Christ | carrier (for the verse's Christological sense), Readings 1 and 2 |
| Lapide | *In Baruch* 3:38 (passage) | Rejects the reading of Sinai; God, who is wisdom, seen in the flesh; lists Fathers who used the verse against the Arians | support |
| Challoner | Note on Baruch 3:38 | By the mystery of the incarnation; the prophets speak of things to come as past | support |
| Eusebius, *Eclogae* 3.39; Theodoret | held | Not opened (Theodoret censured) | lead |

### 3.11 Liturgical commentators

The `formulary` command found no held commentator locus for this Mass. The
feast of the Holy Family is not in the older commentators' calendars; its
Gospel's verses were read, before 1969, on the Purification (Luke 2:22–32) and
on the Sunday within the Octave of the Nativity (Luke 2:33–40), and Colossians
3:12–17 was the older feast's Epistle. A literal, case-insensitive search of the
held text layers of Amalarius, Honorius, Schuster, Beleth, Guéranger, Rupert,
Sicard and Durandus for *postquam impleti*, *erat Joseph et Maria*, *in terris
visus est*, *pastores festinantes*, *purificatio*, *Purification* and "Holy
Family" returned hits in all eight (Guéranger's Christmas volume 3 most). Only
Guéranger's Purification Mass was read.

| His heading | Elements that match | Elements that differ | What he says | Cited for |
| --- | --- | --- | --- | --- |
| Guéranger, *The Liturgical Year*, vol. 3, Feb. 2, The Purification, Mass (printed pp. 543–548) | The Gospel, Luke 2:22–32, inside this Mass's Luke 2:22–40 | Its Offertory *Diffusa est gratia*, its Secret *Exaudi, Domine, preces nostras*, its Epistle and other chants are not this Mass's | After the Gospel: we see the Virgin-Mother offering her Son at the altar and admire the fidelity of the Child and his Mother to the Law; let us desire to be presented to our Creator | The Gospel's vv. 22–24 only, Reading 1 |

The other seven hits are leads (section 10). No commentator on the 1921
Holy Family Mass was located.

### 3.12 Orations, Prefaces and *Communicantes*

The owner's summaries were used. No witness read comments on the Collect, the
Prayer over the Offerings, the Prayer after Communion, the three Nativity
Prefaces or the *Communicantes*. The owner records that two orations recur,
altered, in the Mass *Pro familia* (finding 3). Whether the Prayer over the
Offerings and the Prayer after Communion revise the 1921 feast's Secret and
Postcommunion is an open lead (section 10). Every link between these texts and
a reading is marked [synthesis] in `interpretations.md`.

## 4. Named corpora not opened

- Hugh of Saint-Cher, *Postillae* (held, restricted): all passages.
- Lyra, Denis, Albert, Bonaventure, Theophylact on Luke, the *Glossa*, Rabanus
  on Ecclesiasticus, Cyril's *Glaphyra*, Ephrem, Isidore, Didymus, Origen on
  Genesis, Jerome's psalm works, Alcuin's gradual psalms, Lombard on Paul: not
  registered.
- Held and not opened: the leads in section 3; Cassiodorus on both psalms; Lapide
  on Genesis, Colossians, Hebrews and Luke 2.
- The Hebrew of Sirach, and any apparatus to its Greek.
- Bellarmine's Latin on Psalms 104 and 127: only O'Sullivan's abridged English
  was read, except that the library's Latin excerpt on 104:4 is registered.
- The printed United States Lectionary and a named altar-book printing.

## 5. Retrievals

| Source | URL | Retrieved | Size and SHA-256 | Status |
| --- | --- | --- | --- | --- |
| Bede, *In Lucam*, wikitext of all six books | `https://la.wikisource.org/w/index.php?title=In_Evangelium_S._Lucae_(Beda)&action=raw` | 2026-12-16T17:25:35Z, HTTP 200 | 973,336 bytes, `116db0ca16f41a0388e3dd3ba08624dc14da88cdb079d3d2efaa73b604247d8a` | Registered remote artifact; bytes match; read in scratch, not retained in the checkout |
| *Nova Vulgata*, Sirach | `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_ecclesiasticus_lt.html` | 2026-12-16T17:32:03Z, HTTP 200 | 171,549 bytes, `8b4dc5819d84e510a7153d386c43724498f0dd0e6e2e760722e6a20de2e8543b` | The same bytes context resolution read; chapter 3 read. Registered at source registration (section 12) |
| Aquinas, *Super Heb.* 11 | `https://www.corpusthomisticum.org/che11.html` | 2026-12-16T17:35:09Z, HTTP 200 | 205,071 bytes, `66e8bbc40821cc53fd10f9f0b76ef762a6853038982ff5ad47c58b872e5302f8` | Registered restricted artifact; bytes match; lecture 4 read; not retained |
| Haydock, *Douay-Rheims with Haydock Commentary* (Loreto facsimile), page image of printed p. 769 | `https://archive.org/download/haydock-douay-rheims-catholic-bible/page/n804_w2400.jpg` | 2026-12-23T14:41Z, HTTP 200 | 1,483,063 bytes, `99f825dc052203400110a285665112d81ee25a5a5052fae2b75615dc2db0c871` | Registered at source registration (section 13) as a page image, with a passage for the note. It was also read against the registered text layer, whose bytes were fetched again and match `7c3d4a79…` |

Every other source was read in the tracked library. The discover and formulary
outputs are receipts kept in scratch, listed with their hashes in the stage's
result notes.

## 6. Negative results and their limits

- *No Father on Sirach 3 is held.* Bounded by the discover sweeps of 16 and 23
  December 2026 (section 1). Rabanus Maurus's commentary on Ecclesiasticus, the one
  patristic-era work the index names, is not registered.
- *No held liturgical commentator locus shares an element with this Mass.*
  Bounded by `formulary-loci.yaml` (40 loci compared) and by the finding aid's
  "no text held" for the Year B set and the Gospel; the literal search of eight
  commentators (section 3.11) found hits that were not read, so this is not a
  statement that no commentator speaks of the Gospel's verses.
- *No witness read comments on the Collect, the Prayer over the Offerings, the
  Prayer after Communion, the Prefaces or the Communicantes.* Bounded by the
  witnesses in section 3.
- *No witness read joins Sirach 3:2–6, 12–14 itself to the Gospel.* Bede joins
  Sirach 3:20 (outside the reading). Bounded by the witnesses read.
- *No witness read joins Genesis 21:8, Crevit puer, to Luke 2:40.* Bounded by
  the witnesses read on Genesis 21 (Augustine XVI.31; Chrysostom Hom. 45).
- *No commentator read, except Haydock and those he reports, names an occasion for
  Psalm 104.* Bounded by Augustine (§§1–6), Bellarmine (explanations 1–12, in
  abridgment), Athanasius, Eusebius and Theodoret at vv. 1–15.

## 7. Material disagreement and complementary difference

1. **Sirach 3 in two Latin texts** (`propers/verified.md` finding 1). The
   Clementine and Douay–Rheims (here in Challoner's English) read at Vulgate 3:4 "He that loveth God, shall
   obtain pardon for his sins" and at 3:16 "good shall be repaid to thee for the
   sin of thy mother"; the *Nova Vulgata* reads *Qui honorat patrem* and *nam
   pro peccatis ipsa plantabitur*, and the proclaimed sense is the *Nova
   Vulgata*'s. Lapide keeps the Clementine and reconciles it with the Syriac.
   A study must not build on the Clementine's "loveth God" or "sin of thy
   mother". Swete's Greek agrees with the *Nova Vulgata* at both.
2. **Psalm 128's household: literal or ecclesial.** Augustine reads the wife and
   children as the Church; Chrysostom keeps them literal, as additions to the
   fear of God; Hilary argues from Abraham that they cannot be the blessedness
   itself and reads the wife as wisdom; Bellarmine keeps them literal, a lesser
   blessing than the virginity of Mary and Joseph. Complementary in what they deny (none
   makes domestic prosperity the reward of fearing God), different in what they
   affirm. Reading 1 keeps all four.
3. **Luke 2:34, the fall and the rising.** Ambrose: the Lord judges the merits
   of the just and the unjust. Cyril and Bede: unbelievers fall on the stone,
   believers rise. Basil (Epistle 260): the same persons fall and rise, the
   worse in them falling, the better rising. These are different readings of
   *multorum*; Reading 3 keeps them apart.
4. **Luke 2:35, the sword and Mary's knowledge.** Ambrose: the sword is the word
   of God; Mary's prudence is *haud ignara mysterii coelestis*. Bede: the sword
   is grief at the passion, and she did not doubt that he would overcome death.
   Cyril: the sword is the sharp pain of seeing him crucified, not yet knowing
   that he would be mightier than death. Basil: the sword is a testing word; at
   the passion a doubt would pass through her soul, then be healed. On whether
   Mary knew of the resurrection beforehand Bede and Cyril disagree, and Basil
   speaks of doubt, as Ambrosiaster does. The four are Fathers. Origen, who is censured,
   was read only in the *Catena*'s extracts, which have nothing of his on the
   sword, and no reading is set against him. Reading 3 represents the alternatives and
   prefers none.
5. **Hebrews 11:19, *in parabolam*.** Chrysostom: by the ram, a figure; Augustine:
   in the similitude of Christ, Isaac carrying the wood, the ram Christ;
   Aquinas: the ram the humanity crucified, Isaac the divinity unharmed.
   Complementary, with different correspondences (Reading 2).
6. **Hebrews 11:11, the subject.** Sarah (Clementine, Douay–Rheims, Chrysostom)
   or Abraham (*Nova Vulgata*, the United States text). Reading 2 does not rest
   on either.
7. **Luke 2:22, *ejus* or *eorum*.** Bede reads *ejus* and answers that Mary
   needed no purification; the plural is the proclaimed text. Not a disagreement
   among authors; a textual difference between the study text and the Lectionary.

## 8. Chronology

`research/chronology-inputs.toml` was written from the manifest and verified
record. On 23 December 2026 the Psalm 105 entry was corrected, and `tools/tpt
proper-chronology record --write` and `annotations --presentation orientation-v4
--write` were run again against the current corpus. Every
appointed locus has a row: Luke 2:16 and the antiphon's basis 2:15; Ecclus
3:3–7, 14–17 (the Vulgate numbering of the Lectionary's Sirach); Genesis
15:1–6 and 21:1–3; Psalm 127:1–5 (Vulgate; its title, which the Clementine
prints inside v. 1, is inside the query for v. 1) and 104:1–9 (vv. 1–6 and 8–9
as cited, v. 7 as sung and in the response, v. 5 cited though not sung in the
United States, and v. 1's *Alleluja* title, inside the query for v. 1);
Colossians 3:12–21 (and 3:12–17, and 3:15–16 for the Alleluia); Hebrews 11:8,
11–12, 17–19 and 1:1–2; Luke 2:22–40 and 2:22, 39–40; Baruch 3:38 and the
antiphon's basis 3:36. Inspected outcomes: the Gospel and the Entrance antiphon
are dated (Luke's composition; the Presentation and the Nativity as narrated
events); Genesis is nonuniform (21:1–3 carries the birth of Isaac, 15:1–6 only
textual attestation), so no element-wide date is printed for it; the Sirach,
the psalms, the epistles and Baruch carry composition or final-formation only,
and both psalms print "Occasion date unresolved". Luke 2:39–40, the return to
Nazareth, is a narrated event without a date. The seven composed elements carry
their non-scriptural reasons. The Sirach row prints the Vulgate verse numbers
only.

**The occasion of Psalm 104 (105).** The generated page gives none, and that is
right on the evidence read.

- *First Paralipomenon 16* (Clementine and Douay–Rheims, whole chapter). When
  the Ark had been set in David's tent (v. 1), "in that day David made Asaph the
  chief to give praise to the Lord with his brethren" (v. 7). Verses 8–22 give
  the matter of Psalm 104:1–15, with "seed of Israel" (v. 13) for the psalm's
  "seed of Abraham" and "Remember for ever his covenant" (v. 15) for "He hath
  remembered his covenant for ever". Verses 23–33 are matter of Psalm 95, and
  verses 34–36 of Psalm 105 (Vulgate). The canticle there is a composite, and the
  chapter does not say that the psalm was composed for that day.
- *Haydock* on the psalm (printed p. 769) reports three views: the first fifteen
  verses nearly agree with what David composed when the Ark was moved from the
  house of Obededom; the last part seems added by him or by another afterwards
  (Berthier); the whole was perhaps adapted to the dedication of the second
  temple (Calmet).
- *Augustine* (§§1–6), *Bellarmine*, *Athanasius*, *Eusebius* and *Theodoret* on
  the verses name no occasion.
- *The covenant recalled in vv. 8–9* is not tied to one event either: Haydock's
  margin and Theodoret point to Genesis 22:16, Eusebius to the blessing of the
  nations, Bellarmine to Genesis 26 and 28.

A study may therefore say that First Paralipomenon puts these verses on the lips
of Asaph and his brethren before the Ark, and that commentators have proposed
other settings for the whole psalm. It should not print a date or one occasion.
The corpus treats Psalm 118 in the same way, where proposed occasions differ.
The shared corpus was not changed: a setting for Psalm 104:1–15 at the Ark,
marked as one proposal, could be considered by its owner, but it would alter the
records of every published leaf that uses these verses.

## 9. Rights

The approved United States English of the Missal and the Lectionary is not
retained or reproduced. Scripture is quoted from the public-domain Douay–Rheims
and Clementine; the *Nova Vulgata* only in short phrases for collation. The
orations, Prefaces and *Communicantes* are named by Latin incipit and described
in original words (owner). Of reception, quoted Latin comes from public-domain
printings (Migne, Schenkl, the Clementine); English quotations from NPNF,
Payne Smith, Dods and Coxe are public domain. The library's English of
Chrysostom on Psalm 127 and of Lapide are model translations held in the
library; they are paraphrased, not quoted. Houghton's English of the Codex
Zacynthius scholia and Thompson's of Aquinas on Colossians are used under the
library's records and paraphrased. The Corpus Thomisticum text is restricted;
two short phrases are quoted. Guéranger's English is public domain.

## 10. Unresolved leads, with outcomes

| Lead | Outcome |
| --- | --- |
| The 1922 Mame passage record of the 1921 Holy Family orations (printed p. 500) | Located, not read. Whether the present Prayer over the Offerings and Prayer after Communion revise the 1921 Secret and Postcommunion is for the owner's next audit, from the page image |
| Literal-search hits in Schuster vol. 3, Durandus, Rupert, Sicard, Beleth, Honorius and Amalarius (section 3.11) | Not read; each may comment on the Purification Gospel or the Christmas-octave Sunday, which share verses with this Gospel. Amalarius is censured (Quierzy, 838) and could supply context only |
| The shorter Colossians and the Psalm 105 strophe in the printed United States Lectionary | The calendars' own note and Just's comparison place the shorter Colossians in the 1998 edition; for the Psalm 105 strophe there is Just's comparison and the readings page (`research/context.md`). The printed page was not seen |
| The Greek of Sirach 3 | Read on 23 December in Swete's text; it stands with the proclaimed sense (`propers/verified.md` finding 1) |
| Origen, *Hom. in Luc.* 13–20; Theodoret on Baruch, Colossians, Hebrews, Psalm 127 | Censured; not opened |
| Cassiodorus, Prosper, Lombard on the psalms; Lapide on Luke 2, Colossians, Hebrews, Genesis | Held, not opened; no reading needs them |
| Bellarmine's Latin on Psalm 127:3, where he names Mary and Joseph | Not read; the claim rests on O'Sullivan's abridged English. The Vivès facsimile (vol. II) is registered as remote and would settle the wording |

## 11. What source registration has to do

From the research of 23 December 2026, all done (section 13):

1. Register, as metadata only, two web states read by context resolution: Felix
   Just's *Main Differences between the 1970 USA Edition and the 1998 USA
   Edition of the Lectionary for Mass* (45,516 bytes, `53ec590d…`) and the
   capture of General Instruction chapter II of 4 December 2026 (110,622 bytes,
   `5636017b…`). The second proved to be held already.
2. Register the Haydock page image of section 5.
3. Review the disposition rows for bindings 103 onward and for the former leads
   92 and 94, which research wrote.

From the research of 16 December, all done (section 12):

1. Register the states read and not held: the *Nova Vulgata* Sirach state
   (171,549 bytes, `8b4dc581…`), Colossians (16,000 bytes, `377d2812…`) and
   Hebrews (42,204 bytes, `35c3de46…`), at the URLs in `research/context.md`;
   and the readings page for 27 December 2026 as context resolution fetched it
   on 16 December 2026 (62,806 bytes, `e1be67ee…`). Bind each at the end of
   `source-bindings.toml`.
2. Write `research/source-dispositions.toml` for all 98 bindings at their
   current fingerprints.
3. Nothing needs a new passage record for the readings to stand; Cyril's Sermon
   III on Luke 2:22–24 (artifact lines 159–161) and Bede's Hom. I.15 and *In
   Lucam* on Luke 2:22–40 are bound at the artifact with line or verse loci, and
   passage records for them would make later review easier.

## 12. Source registration of 16 December 2026

Done by the source-registration stage (iteration 0) of the v22 run
`d970b2ffa223b599`. It is kept as the record of that work; bindings 103 onward
are later. Its own retrievals were made with curl over
verified TLS; no source text passed through a model.

**States registered.** Each was re-hashed against the bytes before it was
registered, and each matched the hash reported in section 11:

| Record | Bytes and SHA-256 | How the bytes were checked |
| --- | --- | --- |
| `artifact.catholic-church.nova-vulgata.vatican-official-web.liber-ecclesiasticus-8b4dc581` | 171,549, `8b4dc581…` | Research's retrieval re-hashed; Prologus and chapters 1–51 present; chapter 3 read |
| `artifact.catholic-church.nova-vulgata.vatican-official-web.epistula-ad-colossenses-377d2812` | 16,000, `377d2812…` | Fetched again, HTTP 200; whole letter to 4:18; 3:1–25 read |
| `artifact.catholic-church.nova-vulgata.vatican-official-web.epistula-ad-hebraeos-35c3de46` | 42,204, `35c3de46…` | Fetched again, HTTP 200; whole letter to 13:25; 1:1–3 and 11:8–20 read |
| `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-16-page-for-2026-12-27.lectionary-17-html-e1be67ee`, in a new dated edition | 62,806, `e1be67ee…` | Fetched again, HTTP 200; heading, Lectionary 17, every citation and alternative and the copyright notice read |

All four are `restricted`: identified by hash and extent, with no bytes
retained, as the existing Nova Vulgata and readings-page records are. They are
bound as bindings 99–102.

**The 14 December readings state.** Binding 23 named the registered normalized
text of 14 December (`…lectionary-17-02d10071`, 8,953 bytes), which context
resolution could not reproduce. Applying the recipe that record states to the
16 December bytes (the selected date, then the celebration heading through the
end of the last Gospel, tags as spaces, whitespace runs collapsed, one final
LF) reproduced its 8,953 bytes and SHA-256 exactly. The binding is therefore
re-pinned as acquired and inspected, and the readings presented on 14 and 16
December are the same. The research audit's statement that context
resolution's own extraction did not reproduce the hash remains true of that
extraction.

**A new admitted excerpt.** Cyril's Sermon III on Luke 2:22–24 (binding 44,
lines 159–161 of the tracked Payne Smith text) is now
`passage.cyril-of-alexandria.commentary-on-luke.english-payne-smith-pearse-web-2026-09-05.sermon-3-luke-2-22-24`,
verified against the tracked bytes, with its canonical edge at Luke 2:22–24 in
`src/sources/commentary/fragment-loci/Luke.yaml`. It begins where Payne Smith's
note 25 says Aubert's text resumes. The two sentences before that note, which
carry the phrase research cites (the Word numbered by the shadow of the law
among the firstborn), stand with the material Payne Smith received from Mai
(note 23) and are not admitted; they are a deferred row.

**Dispositions.** `source-dispositions.toml` has 105 rows for the 102
bindings: 59 admitted, 7 deferred, 30 not commentary and 9 leads. No row is
rejected. The deferred rows, with the checks still missing:

| Key | Witness | Candidate extent | Missing |
| --- | --- | --- | --- |
| `bede-in-luc-1-luke-2-16-17` | Bede, *In Lucam* I (remote wikitext) | Luke 2:16–17 | tracked text controller, page-image collation, verified transcription, passage record |
| `bede-in-luc-1-luke-2-22-40` | the same | Luke 2:22–40 | the same, and natural excerpt boundaries |
| `bede-hom-1-6` | Bede, Hom. I.6 (PL 94 OCR) | Luke 2:15–20 | page-image collation, verified transcription, passage record |
| `bede-hom-1-15` | Bede, Hom. I.15 (PL 94 OCR) | Luke 2:22–35 | the same, and a natural excerpt boundary |
| `cyril-in-luc-sermon-3-luke-2-22-23-mai` | Cyril, Sermon III, line 159 before note 25 | Luke 2:22–23 | source attribution, original-language text, passage record |
| `aquinas-super-heb-11-l4` | Aquinas, *Super Heb.* 11 l. 4 (restricted) | Hebrews 11:13–19 | publishable controller, passage record |
| `gueranger-ly-purification-gospel` | Guéranger, vol. 3, p. 547 (OCR) | Luke 2:22–32 | page-image collation, verified transcription, passage record |

Relationships: Ambrose *In Luc.* II.63 (Luke 2:42–46), Cyril's Sermon III on
Luke 2:21 and Augustine's *De consensu* II.2–7 (the genealogies) are recorded as
analogues, because the Scripture each expounds lies outside the appointed
texts; Guéranger is liturgical commentary; every other admitted or deferred
row is direct exegesis.

**Checks.** On 2026-12-16 `tools/source-library validate` passed, and so did
the source-dispositions handoff check, which validates the new Luke edge
through the Catena. The strict source projection and its `--check` passed in
a private output directory. The new Luke fragment raises the Luke count from
3,571 to 3,572, so this stage regenerated two derived registers with their own
tools: `docs/septuagint-index.md` and `docs/catena-collection.md`. After that,
every `make check-sources` member passed except
`check-publication-inventories`. That check reports this leaf, its shared
formulary owner and the three edited registry files as missing from or stale
in the Claude publication inventory. The leaf is still being written, so the
inventory and its classification review are refreshed when it is installed.

## 13. Source registration of 23 December 2026

Done by the source-registration stage (iteration 0) of the v23 run
`58f4a59d93749888`. Its retrievals were made with curl over verified TLS; no
source text passed through a model.

**States registered.**

| Record | Bytes and SHA-256 | How the bytes were checked |
| --- | --- | --- |
| `artifact.felix-just.main-differences-1970-1998-usa-lectionary.2026-12-23-web.catholic-resources-html-53ec590d`, in a new work and edition | 45,516, `53ec590d…` | Fetched again, HTTP 200, with the size and hash context resolution recorded; nos. 17, 17A and 17B read. Restricted: the page claims copyright |
| `artifact.george-leo-haydock.douay-rheims-with-haydock-commentary.2014-loreto-feeney-memorial.page-n804-99f825dc` | 1,483,063, `99f825dc…` | Research's file re-hashed; the notes on Psalm 104 read in the image. Remote: the modern printing's rights are unresolved |

The Haydock note has a passage record,
`passage.george-leo-haydock.douay-rheims-with-haydock-commentary.2014-loreto-feeney-memorial.psalm-104-proposed-occasions`,
which keeps the initials of the three views (section 8).

**A state already held.** The General Instruction capture of 4 December has the
same 110,622 bytes and the same SHA-256 as
`…usccb-chapter-ii-html-2026-12-03-5636017b`, registered on 3 December from the
bishops' own page. The capture was fetched again and matched. No second record
was made; the existing one is bound. `context.md` lists this state as not in the
library, which was mistaken.

**A better witness of Bede.** The library now holds a passage of Bede on Luke
2:16–17 collated with the page images of the Paris 1862 printing. It was read
and bound, and quotations of that comment should be taken from it. The checked
transcription of that printing stops at Luke 2:21, so Bede on 2:22–40 still
rests on the remote wikitext.

**Bindings.** Bindings 128–131 are Just's comparison, the Haydock passage, Bede
on 2:16–17 and the later General Instruction state. The contexts of bindings 36,
41, 46 and 59 named a fourth reading, which `interpretations.md` does not have;
they now name the readings that use them. The passages behind bindings 28, 92, 94
and 114–127 were read against what their contexts say of them, and none needed
correction.

**Dispositions.** `source-dispositions.toml` has 134 rows for the 131 bindings:
76 admitted, 8 deferred, 2 rejected, 41 not commentary and 7 leads. The rejected
rows are the wikitext of Bede on 2:16–17 and Haydock's optical text layer; each
gives way to the better witness of the same words, and both stay as evidence of
what was read. No canonical Scripture edge was added or changed. The deferred rows are
those of section 12, less Bede on 2:16–17, with two more:

| Key | Witness | Candidate extent | Missing |
| --- | --- | --- | --- |
| `catena-aurea-luke-2-22-40` | *Catena aurea* on Luke, Oxford English (OCR) | Luke 2:22–40 | page-image collation, verified transcription, passage record |
| `haydock-ps-104-proposed-occasions` | Haydock, note to Psalm 104:1 | Psalm 104:1–45 | author standing, publishable controller, verified transcription |

**Checks.** On 2026-12-23, on the final source records, `tools/source-library
validate` passed for the whole library (26244 bindings) and for this leaf's 131
bindings; the source-dispositions handoff check and the research-phase check
passed in source mode. The strict source projection was not generated by this
stage, and `make check-sources` was not run; the derived registers it compares
were not refreshed.
