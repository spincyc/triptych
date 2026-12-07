# Research scope — `PC-S04-B`, Fourth Sunday of Advent, Year B

Research stage of `proper-study` v20, run `4ff8210409c9cb67`, 7 December 2026,
at commit `c8455fc486`; iteration 0, revised at iteration 1 after the research
review (Bede on Luke 1:34; Jerome on Isaiah 45:8; the censured writers;
the liturgical commentators' element comparison; the Entrance antiphon's
chronology note); revised again at iteration 2 (Reading 3's moral sense;
Reading 1's anagogical sense; Cassiodorus's preference on the lament). Done by
a Claude Code harness subagent
(model `claude-opus-5-5`, provider `claude`). This record states what was read,
where, in what form, and what was not read. Text control is in
[`../propers/verified.md`](../propers/verified.md) and the
[owner](../../shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md)
(findings 4–6 added at this stage); the identity in
[`../instance/manifest.md`](../instance/manifest.md); the reasoning in
[`interpretations.md`](interpretations.md); source use in
[`source-bindings.toml`](source-bindings.toml).

This is a full three-document study, not reference-only. No other provider's
record of this Mass, no 1962 leaf of any provider and no production record of
either was read. Claude's own earlier postconciliar leaves were used for the
form of these records only.

## 1. How far the sweep goes

- **Context.** `research/context.md` was read whole. Its boundary and variant
  statements were checked again against the tracked Clementine Vulgate and
  Douay–Rheims at 2 Samuel (2 Kings) 7, Psalm 88, Isaiah 7 and 45, Luke 1 and
  Romans 16, and all hold. No contextual error was found. The dated official
  witnesses it hashed were not fetched again.
- **Finding aids.** `tools/tpt commentary-work-index discover` was run uncapped
  for 2 Samuel 7:1–16, Psalm 88:2–5 and 88:27–29 (Vulgate numbering), Romans
  16:25–27, Luke 1:26–38, Luke 1:38, Isaiah 45:8 and Isaiah 7:14.
  `formulary --calendar postconciliar --mass advent-4` compared forty loci and
  listed none, so the liturgical commentators were searched directly
  (section 3.8). The index is incomplete: it did not lead to Rupert, Durandus,
  Guéranger, Schuster or the sacramentaries, all of which the library holds
  and which were read.
- **Form read.** Latin is quoted only where a Latin text was read: Augustine
  on the Psalm, Ambrose and Bede on Luke, Bernard, Jerome, Aquinas, Rupert,
  Durandus, Cassiodorus, Origen in Jerome's Latin, Lapide on Romans, the
  sacramentaries and Missals. Augustine's *City of God* (Dods), Irenaeus
  (ANF), Chrysostom and Theodoret on Romans, Bellarmine (O'Sullivan),
  the Catena in Lucam (Houghton), Lapide on Luke (Mossman) and on Hebrews
  (a modern rendering), Guéranger (Shepherd) and Schuster were read in English;
  the translators' words are not quoted as the authors'.
- **Bounds.** Each element was searched in the library's holdings at the
  verse and in its commentators' natural units. Corpora not opened are in
  section 4. No modern critical edition was collated; nothing is `verified`.

## 2. Biblical contexts read

All in the tracked Clementine Vulgate, with the Douay–Rheims at the appointed
verses.

| Passage | Context read | What it adds |
| --- | --- | --- |
| 2 Samuel 7:1–5, 8b–12, 14a, 16 | 2 Kings 7:1–29 | Vv. 6–8a: the Lord has walked in a tent since the Exodus and never asked for cedar. V. 13: the offspring builds the house for the name. Vv. 14b–15: chastisement, but mercy not withdrawn as from Saul. Vv. 18–29: David's prayer that the word over his house be raised up for ever. `propers/verified.md` finding 1 |
| Psalm 89 (88):2–3, 4–5, 27, 29 | Psalm 88:1–53 | Title: *Intellectus Ethan Ezrahitae*. V. 28: the firstborn above the kings of the earth. Vv. 31–38: sons chastised, the oath sworn once that the seed and throne will last like sun and moon. Vv. 39–52: God has cast off and *deferred* his anointed, overthrown the covenant, cast the throne to the ground; v. 50, "where are thy ancient mercies, sworn to David?" V. 53, the doxology. Finding 2 |
| Romans 16:25–27 | Romans 1:1–5; 14:23; 15:33; 16:17–27 | The letter opens with the gospel promised through the prophets in the holy Scriptures, concerning the Son of David's seed, for the obedience of faith among all nations (1:1–5). The doxology closes the same way. Vv. 17–23 warn against dissenters and send greetings. Finding 3 |
| Luke 1:38 and 1:26–38 | Luke 1:5–56 | Zechariah's annunciation, his question *Unde hoc sciam?* (v. 18) and his silence; Elizabeth hides herself five months; the Visitation, *Beata quae credidisti* (v. 45) and the Magnificat (the handmaid's lowliness, v. 48; mercy remembered, v. 54). Finding 5 |
| Isaiah 7:14 (Communion antiphon) | Isaiah 7:1–17 | Rasin and Phacee against Jerusalem; *Si non credideritis, non permanebitis* (v. 9); the sign offered *in profundum inferni, sive in excelsum supra* and refused (vv. 11–12); addressed to the house of David (v. 13); butter and honey and the two kings' land forsaken (vv. 15–16) |
| Isaiah 45:8 (Entrance antiphon) | Isaiah 45:1–8 | The oracle to *christo meo Cyro* (v. 1), whom God girded though he did not know him; God forms light and creates darkness (v. 7); v. 8 ends *et justitia oriatur simul: ego Dominus creavi eum*, which the antiphon does not sing |

## 3. Reception matrix

Roles: **carrier** (a Father or Doctor whose reasoning a reading rests on),
**support** (an author who agrees but does not carry the reading), **analogue**
(an author on another text who supplies a parallel), **liturgical** (a
commentator on the Mass or its older form), **structural** or **context only**
(a censured writer, read, used for no interpretive claim), **negative**
(searched, nothing at the locus), **lead** (not read).

Censures (`src/sources/inventories/author-standing-v1.toml`). **Theodoret of
Cyrus**: Second Council of Constantinople, 553, for his writings against
St Cyril and the Council of Ephesus (one of the Three Chapters). **Origen**:
the Alexandrian synods under Demetrius, 231–232 (banishment and deposition in
the ordination dispute); the Council of Alexandria under Theophilus, 400
(condemnation of his books); the synod of Constantinople under Mennas, 543
(anathemas against propositions drawn from *De principiis*). Under the
three-document profile both supply structural and contextual evidence only.
Theodoret is used for the doxology's placement after 14:23. Nothing of
Origen's, including the Catena scholia under his name, supports a reading.

### 3.1 First reading — 2 Samuel 7:1–5, 8b–12, 14a, 16

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Augustine | *De civ. Dei* 17.8, Dods, English (passage) | The promise is not fulfilled in Solomon, whose house fell to idolatry, but in Christ alone; Solomon its shadow; the house of men, not of wood and stone | carrier, Reading 1 |
| Augustine | *De civ. Dei* 17.9, passage; 17.10–12 in the artifact | Psalm 89 of Christ under David's name; 2 Sam 7:14b of his body (Acts 9:4); Solomon's kingdom overthrown and the true Christ delayed; the house of God made of men | carrier, Reading 1 |
| Irenaeus | *Adv. haer.* III.21.5, 9, ANF, artifact | The fruit of David's belly fulfilled in the virgin birth; Jechoniah's line cut off (Jeremiah 22:30) | carrier, Reading 1 |
| Lapide | On Hebrews 1:5, modern English rendering (passage) | 2 Sam 7:14 literally of Solomon (1 Kings 5:3; 1 Chronicles 22:10), allegorically of Christ, which the Spirit intended more; against Lactantius and Rupert (literal of Christ) and Lyra, Burgos and Abulensis (literal of both) | support, Reading 1; dispute (section 7) |
| Bede | *In Regum librum XXX quaestiones*, Giles VIII | None of the thirty questions treats 2 Samuel 7 | negative |
| Lapide on Kings | — | Not held; his exposition of v. 14 was read through Hebrews 1:5 (the English rendering; the Latin passage of the same edition was not read) | lead |
| Hugh of Saint-Cher; Denis; Isidore; Lyra; Rabanus; Theodoret's *Quaestiones*; Angelomus; the *Glossa* | — | Restricted (Hugh) or not registered (discover) | lead |

### 3.2 Responsorial psalm — Psalm 89 (88):2–3, 4–5, 27, 29

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Augustine | *En. in Ps.* 88, s. I.2–6, 27–29; s. II.2–3, 6–7, Latin (artifact; s. I.3 passage also, and Coxe's English of it) | His psalter reads *Misericordias tuas, Domine*. *Loquor, sed tua loquor*; mercy built; the covenant the new; the seed Christ and his members, *sedet … in nobis*, and in the generation to come, at the resurrection of the dead, *in aeternum Christus regnabit in sanctis suis* (s. I.5); Christ mediator, signatory, surety and witness of the covenant, and its inheritance and co-heir (*ipse haereditas testamenti, ipse cohaeres testamenti*, s. I.28); the sons chastised; God destroyed the earthly kingdom so that one would seek another; *distulisti, non abstulisti* | carrier, Reading 1 |
| Cassiodorus | *Expositio* on Ps 88, sectiones 6–10, 31–34, 43, Latin (monumenta.ch, registered, section 5) | His psalter also reads *Misericordias tuas, Domine*; *electis* are those who believe; the promise *tota pertinet ad Dominum Salvatorem*; the throne made in the saints' hearts; on the lament, two ways of reading, preferring (*sive magis*) the one he credits to Augustine | support, Reading 1 |
| Bellarmine | Explanations 1–3, 26, 28, O'Sullivan's English (passages) | Mercies that endure for ever (Isa 55:3); mercy built as an immovable edifice, its foundations in heaven, so that the promise cannot fail; the covenant of 2 Kings 7 applies to Christ alone, with Luke 1:32–33; David never calls God Father; the kingdom ended under Jechonias | support, Reading 1 |
| Eusebius | Catena in Lucam, scholium 033-2, Houghton's English (passage) | On Luke 1:32: the throne announced to David, not yet given; cites Ps 88:4–5 and 36–38 | support, Reading 1 |
| Theodoret, *Interpretatio in Psalmos*; Peter Lombard; Athanasius, *Expositiones*; Hugh | — | Held but not read: remote PDF, restricted, OCR absent locally, or not held at this psalm | lead |
| Jerome, *Commentarioli* and *Tractatus*; Albert; Denis; Lyra | — | Not registered | lead |

### 3.3 Second reading — Romans 16:25–27

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| John Chrysostom | *Hom. in Rom.* 27, on the doxology, English (passage) | Headed "Rom. XIV.25–27". The mystery determined long ago, manifested now; the prophets and the Law foretold it, addressed to the weak afraid of leaving the Law; faith requires obedience, not curiosity; "only wise" not said in disparagement of the Son | carrier, Reading 2 |
| Theodoret | *Interpretatio in Rom.*, after 14:23, English (passage) | Comments on the doxology after 14:23. He also says the mystery is not framed now but made known now, darkly foreshown in the prophets; that interpretive point is not used | structural (the doxology's placement); censured |
| Thomas Aquinas | *Super Rom.* 16, l. 2, Latin (corpus thomisticum, restricted; fetched and hash-matched) | Mystery: preferably the conversion of the nations (Eph 3), alternatively the incarnation, foretold by the prophets; *taciti apud homines … cogniti soli Deo sapienti*; *soli sapienti* does not exclude the Son; glory *non ad tempus, sed in saecula saeculorum*, said under his first construal, glory to Jesus Christ (*Cui, Iesu Christo, est honor et gloria*); he then allows *cui per Iesum Christum est gloria* | carrier, Reading 2 |
| Lapide | *In Rom.* 16:25–27, Antwerp 1614, Latin OCR | The mystery: all nations justified by faith, freely; hidden in God's counsel from eternity; declared by the prophets; the glory to the Trinity, against the Arians | support, Reading 2 |
| Origen, *Comm. in Rom.*; Lombard's *Collectanea*; Rabanus; Lyra; Denis | — | Not registered | lead |
| Theophylact on Romans; Hugh | — | Held in a container OCR or restricted; not read | lead |

### 3.4 Alleluia verse — Luke 1:38

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Ambrose | *In Luc.* II.16, Latin (passage) | Humility; *habes obsequium, vides votum*; marked "Vers. 36" in the text | carrier, Reading 2 |
| Ambrose via the Catena aurea | On Luke 1:38, Oxford English (passage) | The same, as Aquinas excerpted it | support |
| Bernard | *Missus est* 4.9, 4.11, PL 183 (passages) | Humility honoured; *fiat* a sign of desire, not doubt; let the Word be made flesh of my flesh | carrier, Reading 2 |
| Eusebius | Catena in Lucam, scholium 039-1 | The handmaid the tablet of the writer | support |
| Origen | Catena in Lucam, scholium 040-1 | The Virgin's confession of faith | context only; censured; not used |
| Rupert; Durandus | See 3.8 | The earth opened by *Ecce ancilla* | liturgical, Reading 3 |

### 3.5 Gospel — Luke 1:26–38

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Ambrose | *In Luc.* II.1–18, Latin (sections 14–18 passages; II.1–13 in the artifact); II.1 also as the Ember Wednesday breviary lesson (Bute) | The betrothal and the prince of this world (II.3); Mary a type of the Church (II.7); *magnus*; no end of the kingdom; she did not disbelieve; she had read Isaiah 7:14, not the manner; *hodie primum auditur* | carrier, Reading 2 |
| Bede | *In Luc.* on 1:26–38, raw wikitext lines 75–98, Latin (fetched; hash-matched) | Gabriel *fortitudo Dei*; the sixth month; *de domo David* of Joseph and Mary; the betrothal hid the birth from the devil (*ne partus ejus diabolo pateret*); *magnus* as God; David's throne, the house of Jacob the whole Church, the kingdom in judgment and justice; on 1:34 (PL 92, 318B–C) first her resolve to lead a virginal life (*propositum suae mentis … vitam videlicet virginalem se ducere decrevisse*), then Ambrose's argument, closely followed: she asked *ordinem … obsequii*, not a sign, having read Isaiah 7:14 but not how; on 1:35 both natures, a shadow being formed by light and a body; the royal and priestly tribes joined in Mary's kin | carrier, Readings 1 and 2 |
| Bernard | *Missus est* 2.7, 2.11, 2.13, 4.1–4, 4.8, PL 183 (passages) | Gideon's fleece; Isaiah 7:14 plainest; the counsel hidden from the prince; the true and eternal throne; the spiritual Israel, in whom Jesus reigns now by grace and for ever by glory, and they with him (4.2); the manner, not the fact; the mode hidden; *Responde verbum* | carrier, Readings 1–3 |
| Irenaeus | *Adv. haer.* III.21.4, III.22.4 (passages); III.21.1, 5–10 (ANF artifact) | One Spirit in prophets and apostles; Mary's obedience and Eve's; against "young woman"; God gives the sign; the stone without hands; virgin earth | carrier, Readings 2 and 3 |
| Origen | *Hom. in Luc.* 6–7, Jerome's Latin (artifact) | Betrothal hid the virginity from the prince (Ignatius; 1 Cor 2:7–8); *Ave gratia plena* found nowhere else in Scripture; *magnus*. No homily expounds 1:33–38 | context only; censured; not used (the concealment from the devil rests on Ambrose II.3, Bede and Bernard 2.13) |
| Origen | Catena in Lucam, scholia 030-1, 032-1 | The personal message; *magnus* filling all | context only; censured; not used |
| Eusebius | Catena in Lucam, scholium 038-1 | God renews aged nature | support |
| Lapide | On Luke 1:31–35, Mossman's English (OCR) | The house of Jacob the Church, the kingdom spiritual and eternal; 1:34 the manner, not doubt, and her vow; 1:35 the overshadowing | support, Readings 1 and 2 |
| Cyril of Alexandria | *Comm. in Luc.*, Payne Smith, host text of Sermons 1–11 | No fragment on 1:26–38: the text passes from 1:2 to 1:51 | negative |
| Augustine, *De consensu* and *Quaestiones evangeliorum*; Theophylact; Albert; Bonaventure; Lyra; Denis; the *Glossa*; Hugh | — | Held only for other chapters, not registered, or restricted | lead |

### 3.6 Entrance antiphon — Isaiah 45:8ab

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Jerome | *In Isaiam* XIII on 45:8, PL 24 cols. 459–460, Latin (passage) | *Duplex hujus loci interpretatio est*: he reports two interpretations, some (*quidam*) joining the verse to the Cyrus oracle, others (*alii*) reading a prophecy of the Lord's advent, and expounds only the second: the clouds rain the Just One; Ps 84:12; *creavi eum*. He does not call either his own or rank them | carrier, Reading 3 |
| Thomas Aquinas | *In Isaiam* 45, Parma XIV, Latin OCR | Literally the rise of Cyrus as a fruit; then heaven the Trinity, the cloud the angel, the prophets (Rom 1:2) and the just, the earth the Virgin opened in affection, mind and womb (Luke 1:31, 45), said of her alone and not applied to the believer; justice springs up with him, fulfilled in work, taught in word and given as a gift (1 Cor 1:30) | carrier, Readings 3 and 2 |
| Bernard | *Missus est* 2.7 | The fleece and the rain (Ps 71:6), not Isaiah 45:8 | analogue, Reading 3 |
| Rupert; Durandus; Schuster; Guéranger | See 3.8 | The Introit read of the Annunciation and the gentle first coming | liturgical, Reading 3 |
| Lapide | — | His Isaiah commentary is not held (the library holds his Pentateuch, Gospels, Pauline and Catholic epistles); discover matched the chapter only | lead |
| Cyril; Eusebius; Theodoret; Albert; Lyra; Denis; Hugh | — | Not registered, or restricted | lead |

### 3.7 Communion antiphon — Isaiah 7:14b

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Jerome | *In Isaiam* III on 7:14, Latin (passage) | *Alma* a hidden virgin; no sign if a young woman; *o domus David*; the Virgin names him; *vocabis* may be read *vocabit*, the Virgin naming him; not Hezekiah; he who spoke through others will say *adsum*; Prov 9:1 | carrier, Reading 3 |
| Thomas Aquinas | *In Isaiam* 7, Parma XIV, Latin OCR | No sign if a young woman; *alma* a guarded virgin; Hezekiah excluded by chronology, and Isaiah's son excluded; the sign from below and above (Ps 84:13); *vocabit* or *vocabis* | carrier, Reading 3 |
| Irenaeus | *Adv. haer.* III.21.1, 4–7 | Against Theodotion and Aquila; one Spirit; God's sign | carrier, Reading 3 |
| Origen | *Hom. in Isaiam* 2, Jerome's Latin, PL 24 cols. 943–944, damaged OCR | The sign in the depth or the height is Christ descending and ascending, which profits nothing unless it happens in me; the house of David is the Church | context only; censured; not used |
| Ambrose; Bernard | *In Luc.* II.15, 18; *Missus est* 2.11 | Mary had read it; the plainest prophecy | carrier, Reading 2 |
| Guéranger; Schuster | See 3.8 | Of the Virgin Mother and the Church (Guéranger, pp. 250–251); the two natures in Emmanuel (Schuster, p. 332) | liturgical |
| Lapide | — | His Isaiah commentary is not held (as for 3.6) | lead |
| Cyril; Eusebius; Chrysostom; Theodoret; Basil; Haimo; Albert; Lyra; Denis; Hugh | — | Not registered, or restricted | lead |

### 3.8 Commentators on the older Mass and on the shared chants

`formulary` found none. The library's liturgical commentators were searched in
their tracked text layers for *Rorate*, *Ecce virgo concipiet*, *Missus est*,
the Ember Wednesday of Advent and the Fourth Sunday.

Each commentator is identified by his own heading and compared element by
element with this formulary. Elements this formulary lacks are recorded here
only, so that no study asserts anything of the formulary's history from them.
Each commentator is cited **only for what he says of a shared element**; no
use in `interpretations.md` rests on an element that differs. That was
checked against every citation of Rupert, Durandus, Guéranger and Schuster in
`interpretations.md` at this iteration.

| Witness | His heading and locus | Elements that match this formulary | Elements that differ | What he says of the shared elements | Cited for |
| --- | --- | --- | --- | --- | --- |
| Rupert of Deutz | *De divinis officiis* III.6, *De jejunio in Adventu Domini*: the Wednesday of the third week of Advent (Ember Wednesday), station at Saint Mary Major. PL 170 cols. 63–64, Latin OCR | Introit *Rorate* (Isa 45:8); Gospel, the Annunciation (Luke 1:26–38), which contains the Alleluia verse's words (1:38) | Lesson of the mountain of the Lord (Isa 2:2–5); Gradual *Quis ascendet in montem Domini* (Ps 23). He names no other element ("the remaining members plainly belong to the Gospel's sense"); he does not name the Communion | *Rorate*: the angel's word comes down into the believing Virgin's inner ear like rain on the fleece; the clouds the prophets; the earth opened by receiving the Word and saying *Ecce ancilla*; it buds the Saviour, God and man | The Introit, and its join to the Gospel's *Ecce ancilla*, which his Mass set beside it. Not for his reading of the Isaiah 2 lesson (where he joins David's throne and the house of Jacob, Luke 1:32–33), an element this formulary lacks |
| Durandus | *Rationale* VI, the chapter *De officio quartae feriae* (Ember Wednesday of Advent), Lyon 1612, OCR lines 1845–1890 | Introit *Rorate*; Gospel *Missus est* (Luke 1:26–38); Communion *Ecce virgo concipiet* (Isa 7:14) | First lesson *Erit in novissimis* (Isa 2) with Gradual *Tollite portas … Quis ascendet* (Ps 23); second lesson *Locutus est Dominus ad Achaz* (Isa 7:10–15) with Gradual *Prope est Dominus* (Ps 144); Offertory *Confortamini*, or in other churches *Ave Maria* | Follows Rupert on *Rorate*: the Word descends into the believing Virgin as rain on the fleece; the heavens and clouds the angels and prophets | The Introit; the Communion only as identifying the older Mass (owner finding 5) |
| Durandus | *Rationale* VII.9, *De annuntiatione virginis Mariae*, Lyon 1612, Latin OCR | Introit *Rorate*; Gospel *Missus est* (Luke 1:26–38) | Epistle *Egredietur virga* (Isa 11), or in other churches *Locutus est Dominus ad Achaz* (Isa 7); the chapter at the hours. He names no Communion there | The clouds are the preachers; the earth is the Virgin, opened *per consensum*, who conceives the Saviour | The Introit |
| Guéranger | *The Liturgical Year* I (1870), pp. 243–251, "The Fourth Sunday of Advent" (the older Sunday), English OCR | Introit *Rorate* (p. 246); Communion *Ecce Virgo concipiet* (pp. 250–251) | Matins invitatory *Prope est jam Dominus* and lesson Isaiah 35, *Laetabitur deserta*, with his meditation on it (pp. 244–246); Collect *Excita*; Epistle 1 Corinthians 4:1–5; Gradual *Prope est Dominus*; Alleluia *Veni, Domine*; Gospel Luke 3:1–6; Offertory *Ave Maria*; Secret *Sacrificiis praesentibus*; Postcommunion *Sumptis muneribus* | Communion: the Church celebrates the Virgin Mother with Isaiah's words, and they apply to the Church, which the same God has just visited. His introduction to the Introit (p. 246) asks for the dew and rain out of the Isaiah 35 lesson, and is not used | The Communion only. Not for the Isaiah 35 lesson or any other element of the older Sunday |
| Guéranger | Same volume, pp. 227–230, "Wednesday in Ember Week" | The Gospel *Missus est*, read at Matins and at Mass | He omits the Ember Wednesday Mass itself, so no other element is compared; the Matins homily of Ambrose and the Cluny prose (pp. 230–231) are not elements of this formulary | The Gospel made the day a feast of Mary; it occasioned Bernard's four homilies *Super Missus est* | Context for owner finding 5 only |
| Schuster | *The Sacramentary* I (1924), pp. 329–333, "Wednesday in Ember Week", station at Saint Mary Major, English machine text | Introit *Rorate* (p. 331); Gospel Luke 1:26–38 (p. 332); Communion Isaiah 7:14 (p. 332) | Collect; lessons Isaiah 2:2–5 and Isaiah 7:10–15; Graduals from Psalms 23 and 144; Offertory from Isaiah; Secret | Introit: the gentle first coming, dew on Gideon's fleece and the flower of Jesse. Communion: the two natures in Emmanuel | The Introit and the Communion |
| Schuster | Same volume, pp. 352–355, "The Fourth Sunday of Advent", station at the Twelve Apostles | Introit *Rorate*, the Wednesday's (pp. 352–353); Communion, the Wednesday's (p. 355; read for this comparison, not cited) | First Collect *Excita*; Epistle 1 Corinthians 4:1–5; Gradual the Wednesday's; Alleluia *Veni, Domine*; Gospel the previous Saturday's (Luke 3); Offertory *Ave Maria*; Secret; Postcommunion | Introit: the dew and rain of Gideon, taken up by the Psalmist and Isaiah, show the gentle first coming, against the sudden second | The Introit only |
| Anthony of Padua | *Sermones dominicales*, Dominica IV de Adventu (restricted) | — | His Sunday has another formulary (Introit *Memento nostri*) | — | lead; not applicable |
| Beleth; Amalarius; Honorius; Sicardus | — | — | — | Not searched for this Mass | lead |

### 3.9 Orations, Preface and blessing

Owner findings 4–6. The Collect's earliest held seat is the Gregorian
sacramentary's Annunciation Postcommunion (Wilson 1915, p. 25); the Pustet
1862 and Mame 1922 Missals give it as a Postcommunion of Mary in Advent. No
antecedent was found for the other three in the *Gelasianum vetus*, the
*Hadrianum* or the *Liber Mozarabicus*. No author read comments on any of them;
`interpretations.md` describes them only by the owner's summaries.

## 4. Named corpora not opened

- **Not registered** (discover): Denis the Carthusian; Nicholas of Lyra;
  Albert the Great on Isaiah, Luke and the Psalms; Bonaventure on Luke;
  Rabanus; Angelomus; Isidore; the *Glossa ordinaria*; Origen on Romans;
  Lombard's *Collectanea*; Theodoret's *Quaestiones in Regna* and on Isaiah;
  Cyril, Eusebius, Basil, Chrysostom and Haimo on Isaiah; Jerome's
  *Commentarioli* and *Tractatus in Psalmos*.
- **Held, not read:** Hugh of Saint-Cher (restricted artifacts, none at these
  chapters); Theodoret on the Psalms (remote PDF); Peter Lombard on the Psalms
  (restricted); Athanasius, *Expositiones* (OCR not present locally);
  Theophylact on Romans (inside a PG 124 container OCR); Augustine, *De
  consensu* and *Quaestiones evangeliorum* (held for other chapters).
- **Not held:** Augustine, *De sancta virginitate*; the Bergamo and other
  sacramentaries; any *Graduale Romanum* or antiphoner page.

## 5. Retrievals

Research kept these bytes in scratch. Source registration recomputed every
hash and size below and registered or matched each state (section 11).

| Source | URL | Retrieved | Size and SHA-256 | Status |
| --- | --- | --- | --- | --- |
| Bede, *In Lucam*, Latin wikitext | registered `source_url` of `artifact.bede.in-lucae-evangelium-expositio.latin-migne-corpus-corporum-web-2026-07-25.wikisource-in-lucam-116db0ca` | 2026-12-07T13:14:14Z, HTTP 200 | 973,336 bytes, `116db0ca16f41a0388e3dd3ba08624dc14da88cdb079d3d2efaa73b604247d8a` | matches the registered remote artifact |
| Aquinas, *Super Rom.* 12–16 | `https://www.corpusthomisticum.org/cro12.html` | 2026-12-07T13:21:34Z, HTTP 200 | 220,864 bytes, `1c3db878f9713643f8ebe55ab17a183463f9768fba6d242dcebd2ff8dc45d6a5` | matches the registered restricted artifact; not to be retained |
| Cassiodorus, *Expositio in Psalterium* 2, Ps 88 (monumenta.ch, with apparatus) | `https://www.monumenta.ch/latein/text.php?domain=&hide_apparatus=0&inframe=1&lang=0&level=4&links=1&rumpfid=Cassiodorus%2C+Expositio+in+Psalterium%2C+2%2C+++88&tabelle=Cassiodorus&translation_links=1` | 2026-12-07T13:20:41Z, HTTP 200, `text/html; charset=UTF-8` | 154,563 bytes, `396b63c5ea59437801a4f2ec5bbc5cf518789a86b9d6543a22ccccf1189288fa` | registered as a remote artifact, with a tracked public-domain Latin derivative (one line per sectio) bound as binding 109; read at sectiones 1–10, 30–34, 43–45. Same route as the library's monumenta Cassiodorus editions (Ps 95, 121) |
| *Nova Vulgata* 2 Samuel and Romans; Catholic Culture Advent-wreath page | `research/context.md` | 2026-12-07 | as recorded there | registered as restricted artifacts (bindings 106–108); read by context resolution |

## 6. Negative results and their limits

- **Cyril on Luke 1:26–38.** None in the host text of Payne Smith's Sermons
  1–11 and fragments. Bounded to that text; the Syriac and Greek catenae were
  not searched beyond the Zacynthius scholia.
- **Bede on 2 Samuel 7.** None in the thirty questions (Giles VIII).
- **Origen on Luke 1:33–38.** His Homily 6 ends at *Hic erit magnus*; Homily 7
  begins at the Visitation.
- **Sacramentaries.** No antecedent for the Prayer over the Offerings, the
  Prayer after Communion or Preface II in the *Gelasianum vetus*, the
  *Hadrianum* or the *Liber Mozarabicus* (owner finding 6). Literal, within
  physical OCR lines.
- **Rupert.** *Ecce virgo concipiet* occurs once more in PL 170's OCR, on
  Matthew's genealogy, not on this Mass.

## 7. Material disagreement and complementary difference

- **2 Samuel 7:14, literal referent.** Augustine (17.8): fulfilled in Christ,
  wrongly thought fulfilled in Solomon, who was its shadow. Lapide (Hebrews
  1:5): literally Solomon, allegorically Christ; he reports Lactantius and
  Rupert for a literal Christ and Lyra, Burgos and Abulensis for both. A real
  disagreement about the literal sense; both agree that the promise reaches
  Christ.
- **Romans 16:25, the mystery.** Aquinas: preferably the nations' conversion,
  alternatively the incarnation. Lapide: the justification of all nations by
  faith. Chrysostom: the gospel the Law foretold, for believers anxious about
  the Law. Complementary in part; only Aquinas allows the incarnation.
- **Romans 16:25–27, its place.** Chrysostom and Theodoret (censured; used
  here for this structural point only) explain it after 14:23; the Latin Bibles have it at 16:25–27. A textual difference; not
  collated in manuscripts.
- **Luke 1:34, the question.** Ambrose, Bede, Bernard and Lapide: she asked
  the manner, not a sign. Bede (*propositum … virginalem se ducere
  decrevisse*), Bernard (*votum*) and Lapide (the vow) also say that her
  question sets out a resolve of virginity; Ambrose, at II.14–18, neither names
  it nor denies it. Complementary; the sources read do not divide on it.
- **Hiddenness.** Romans 16:25 (silence through the ages) and the betrothal's
  concealment from the devil (Ambrose II.3, Bede on 1:27, Bernard 2.13) are
  different claims and are kept apart.
- **Isaiah 45:8.** Aquinas gives the Cyrus sense as the literal sense and the
  Advent sense after it (*Mystice*). Jerome reports two interpretations, of
  Cyrus (*quidam*) and of the Lord's advent (*alii*), ranks neither, and
  expounds only the second. Rupert, Durandus and Schuster read only the Advent
  sense, as liturgical commentators on the Introit. Complementary.
- **Isaiah 7:14, *alma*.** Jerome and Aquinas argue from the Hebrew word and
  from *signum*; Irenaeus from the Greek translators and from God's agency.
  Same conclusion, different arguments.
- **Psalm 88's lament.** Augustine: Christ deferred, not removed. Cassiodorus
  (sectio 43) allows two readings: the praise before the lament belongs to the
  glory of the resurrection; *sive magis*, as he says Augustine found, the
  praise is the Saviour's and the lament David's own. He prefers the second,
  and expounds the lament of David's own troubles. Complementary.

## 8. Chronology

`research/chronology-inputs.toml` was written from `instance/manifest.md` and
`propers/verified.md`; `tools/tpt proper-chronology record --write` and
`annotations --presentation orientation-v3 --write` produced
`chronology.toml`, `chronology-annotations.tex` and `chronology-table.tex`.
`record --check` reports the record current with the corpus. The generated
rows were read:

- *First reading.* Narrated events: the reign of David (the forty-year
  duration) and Nathan's oracle, after the ark enters Jerusalem; composition of
  2 Samuel (2 Kings) per Bechtel. No date is claimed for the oracle beyond its
  place in the narrative.
- *Psalm.* Historical setting: the fall of Jerusalem under Sedecias, a captive
  lamenting, or David speaking as Ethan; the occasion unknown; dates for the
  fall (A.M. 3416, 586 B.C.). The title (v. 1, not sung) names Ethan the
  Ezrahite; Bellarmine (explanation 1) takes David, "then near his end", as the
  speaker, and Cassiodorus reads *Ethan Israelitae* and expounds the name. Attribution and occasion are kept apart; the lament
  that suggests the fall is not sung, which a study should say beside the date.
  Composition before c. 165 B.C.
- *Second reading.* Composition only, A.D. 57–58; the row notes that the
  doxology's author and date are uncertain.
- *Gospel and Alleluia verse.* The Annunciation, in Elizabeth's sixth month;
  composition of Luke disputed (c. A.D. 70, or before Acts). The Alleluia
  verse is the Gospel's v. 38 and repeats the same rows. That is a true
  answer for a nested verse; an author may set the two together.
- *Entrance antiphon.* Two rows. Isaiah's traditional era, 740–701 B.C., is a
  traditional attribution: the era of the prophet's ministry. The corpus's
  critical row, prophecy given toward the exile's end, c. 538 B.C., is that
  row's own claim, from the NABRE introduction to Isaiah 40–55, about when
  the prophecy was given. The two are kept apart, and both stand as the corpus
  states them. The Cyrus reading of Aquinas's literal sense, and of
  those Jerome reports, concerns what the verse refers to, the events under
  Cyrus; neither locus dates the giving of the prophecy, and both read the
  book as Isaiah's. They are not evidence for the exilic row.
- *Communion antiphon.* Isaiah's era; the Syro-Ephraimite war, 735–732 B.C.;
  prophetic referent the Nativity, disputed between c. 7 and 3 B.C.
- *Composed elements* (orations, Preface, blessing) carry no rows.

No composite element prints dates beside one of its constituent passages. The
chronology corpus was not changed. The `_chronology.load` check passes.

## 9. Rights

- **Scripture.** Douay–Rheims (Challoner) and Clementine, public domain, as
  study text and Latin comparison.
- **Orations, Preface, blessing.** Latin incipits and the owner's descriptions.
  The Collect has a public-domain Latin route (Mame 1922; provenance
  inventory). The Prayer over the Offerings and Prayer after Communion bodies
  are recorded as removed in the inventory; no public-domain witness was found
  (owner finding 6).
- **Reception witnesses.** Every Latin text quoted is public domain (Migne,
  Parma, Antwerp 1614, Lyon 1612, Wilson, Pustet, Mame, Cassiodorus's
  monumenta text). Aquinas's *Super Romanos* on corpus thomisticum is registered as
  a restricted modern web text: short quotation only, and a public-domain
  printing should be preferred if a study quotes him at length (none is held).
  English translations read are public domain except the Houghton Catena
  (CC BY 4.0: quotation needs attribution) and the modern Lapide rendering on
  Hebrews (CC0).
- **Approved English.** Not reproduced anywhere in this leaf.

## 10. Unresolved leads, with outcomes

| Lead | Outcome |
| --- | --- |
| A Greek or Syriac father on Luke 1:26–38 beyond the Catena scholia | Not found in holdings; Cyril's commentary is fragmentary here |
| Theodoret, Athanasius and Lombard on Psalm 88 | Held but not read (section 4) |
| Origen, *Hom. in Isaiam* 2 in a clean text | Read only in damaged OCR. Origen is censured and is not used for any interpretive claim, so a clean text is not needed for this study |
| Augustine, *De sancta virginitate* 4 on Luke 1:34 | Not held; Bede, Bernard and Lapide name the resolve, and the reading does not need it |
| The antiphons' manuscript seats (*Graduale*, antiphoners) | Not held; owner finding 5 rests on later witnesses |
| Sources of Preface II, the Prayer over the Offerings and Prayer after Communion | Not found (owner finding 6) |
| The Romans doxology's manuscript placement | Only as reflected by Chrysostom and Theodoret |

## 11. What source registration has to do

- Register, as metadata or retained bytes as rights allow, the four states
  read and not held: the *Nova Vulgata* 2 Samuel and Romans pages and the
  Catholic Culture Advent-wreath page (`research/context.md`), and Cassiodorus
  on Psalm 88 (section 5; public domain, a sibling of the existing monumenta
  Cassiodorus editions). Bind them.
- Write `research/source-dispositions.toml` for every binding in
  `source-bindings.toml`, keeping each source's native locus distinct from the
  Mass's appointed passage (for example, Lapide on Hebrews 1:5 expounds
  2 Samuel 7:14 by quotation; Aquinas on Isaiah 45:8 joins Luke 1:31 and 45 by
  citation; Rupert and Durandus comment on the older Mass, not this one).
- Bede's and Aquinas's fetched pages matched their registered hashes; nothing
  new is needed for them beyond the disposition.

Outcome, 7 December 2026 (source-registration stage, iteration 0): the four
states are registered and bound as bindings 106–109. The *Nova Vulgata*
2 Samuel and Romans pages and the Advent-wreath page are restricted, recorded
by hash and not retained. The Cassiodorus page is a remote artifact, and its
Latin is kept as a tracked derivative. `source-dispositions.toml` covers all
109 bindings. Augustine's *Enarrationes* on Psalm 88 (Sermo I.2, 4–6, 27–29;
Sermo II.2–3, 6–7) and Cassiodorus on Psalm 88 (sectiones 6–10, 31–34, 43) now
have verified passage records with Catena edges, checked line for line against
the tracked texts. They are transcriptions of Migne and are not collated with a
critical edition.

Iteration 1 (research, after the research review). No source was added,
removed or re-fetched, and no `source_id` changed. The contexts of ten
bindings were corrected to match the repaired records: Guéranger (binding 32),
Schuster (33, which also gains the locus pp. 354–355, read for the element
comparison), Theodoret on Romans (53), Jerome on Isaiah 45:8 (57), Bede on
Luke (70), Origen on Luke (71), the Catena scholia 030-1, 032-1 and 040-1 (72,
73, 77), and Origen on Isaiah in PL 24 (85). Their binding digests have
therefore changed. Source registration must re-pin those rows of
`source-dispositions.toml` to the new digests, bring the Schuster row's
locus into line with its loci, and check that no disposition reason presents
Origen or Theodoret as interpretive support: in this leaf they are context or
structural evidence only (section 3).

Outcome, 7 December 2026 (source-registration stage, iteration 1). The ten
changed bindings were reread against their sources before their pins moved:
the Guéranger text layer at pp. 227–230 and 243–251 (the Communion at
pp. 250–251); Schuster's machine text at pp. 352–355 (the Sunday's elements
and its Communion, "identical with that of the preceding Wednesday", p. 355);
Theodoret's chapter-14 passage (the doxology after 14:23); Jerome's 45:8
passage (*Duplex hujus loci interpretatio*); Bede's fetched wikitext at
PL 92, 316C–319B, re-hashed and still matching the registered artifact; and
the censure rows for Origen and Theodoret in the standing inventory. The
contexts of the Origen bindings and the three scholia changed only by the
censure statement. Every row of `source-dispositions.toml` for those ten
bindings now carries the new digest. The Guéranger and Schuster loci name
their pages, and the Schuster row adds pp. 354–355 as read for the element
comparison only. The reasons for Theodoret, the Origen homilies and the three
scholia under Origen's name now say that he is censured and is used for no
interpretive claim (Theodoret: the doxology's placement only). The Jerome
row reports the two interpretations as unranked, the Bede row gives his
reading of 1:34 as he writes it, and the Bernard 4.3 row names the *votum*.
Two rows were added for loci of Bede that `interpretations.md` now cites and
that the old rows did not cover: on 1:27 (the betrothal hid the birth from the
devil) and on 1:35 (the overshadowing and the two natures). Both are deferred:
the page is remote, no passage record holds them, and his source letters are
missing. No source was registered, no binding was added or changed by this
stage, no passage was admitted and no Catena edge was added.

Iteration 2 (research, after the second research review). Only
`interpretations.md` and this file changed. Reading 3's moral sense no longer
credits Aquinas with applying the earth's opening to the hearer: he says it of
the Virgin alone (Parma XIV, OCR lines 86239-86250), and the application is
marked as the editor's. A later sentence at the same locus, after his comparison
of the rising to dew, rain and bud, that the fruit is justice fulfilled in work, taught in word and given as a gift
(1 Corinthians 1:30; OCR lines 86256-86263), is now cited; it lies inside the
bound loci of binding 58. Reading 1's anagogical sense now rests on Bernard
4.2 and Augustine *En. in Ps.* 88 s. I.5, both already bound and reread at
these loci; Bellarmine's explanation 2 stays bound and is no longer cited for
it. Cassiodorus's preference at sectio 43 (*sive magis*) is reported here and
in `interpretations.md`. Durandus, *Rationale* VI.2, on the Advent Office
versicle, was not read or used. No source was fetched, registered or
re-hashed, and no binding, source ID, context, locus or digest changed, so
source registration has nothing to re-pin for this iteration.

Outcome, 7 December 2026 (source-registration stage, iteration 2). The
research records were checked against the bindings: research changed no
binding, source ID, context, locus or digest, and its new citations lie inside
existing bindings. The local uses that research changed were reread at their
loci: Aquinas on Isaiah 45:8 in the tracked Parma XIV text (OCR lines
86239-86263: the Virgin's opening in affection, mind and womb, then the fruit,
justice fulfilled in work, taught in word and given as a gift, 1 Corinthians
1:30); Bernard, *Missus est* 4.2 (*nunc quidem per gratiam et in aeternum per
gloriam ... et ipsi cum eo regnabunt*); Augustine, *En. in Ps.* 88 s. I.5
(*generatio futura in resurrectione mortuorum ... In aeternum Christus regnabit
in sanctis suis*); Bellarmine's explanation 2 (the promise "will have its
foundations in heaven"); and Cassiodorus's sectio 43 (*sive magis, quod Pater
Augustinus invenit*). The contexts of those five bindings (39, 46, 58, 81 and
109) now state the uses, and their seven rows in `source-dispositions.toml`
carry the new digests and reasons. The reception rows for Augustine,
Bellarmine and Bernard above say the same. No source was fetched or
registered, no binding was added or removed, no passage was admitted and no
Catena edge was added.
