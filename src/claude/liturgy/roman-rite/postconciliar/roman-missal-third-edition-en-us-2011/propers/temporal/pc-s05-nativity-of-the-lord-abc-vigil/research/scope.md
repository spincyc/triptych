# Research scope — `PC-S05-ABC-VIGIL`

Research stage of `proper-study` v22, run `e3dd5bd7419f92ff`, iteration 0,
16 December 2026, by `claude-opus-5-5` in a Claude Code harness subagent. It
reads [`context.md`](context.md) (unchanged by this stage), the leaf's
[`../instance/manifest.md`](../instance/manifest.md) and
[`../propers/verified.md`](../propers/verified.md) (both written by this
stage), and the [owner](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md)
(findings 5–8 added by this stage). The readings proposed from this evidence
are in [`interpretations.md`](interpretations.md). Every source named here as
read is bound in [`source-bindings.toml`](source-bindings.toml); the five
states context resolution read outside the library were registered or matched
and bound by source registration (section 11), and each binding's Catena
disposition is in [`source-dispositions.toml`](source-dispositions.toml)
(section 12).

**Iteration 1 (16 December 2026, same run).** Research review returned four
blocking findings and three advisories. This iteration keyed the Gospel's two
forms separately (section 8), corrected the locus of Augustine's comment on
Psalm 88:27–28 (section 3.2), restated the second reading's v. 22 from the
United States text (section 2), completed the binding loci and added the
bindings for the 2026 calendar and the Clementine Luke (section 13), read three
liturgical commentators on the Vigil Mass (sections 3.6–3.8 and 3.11),
grounded the Communion antiphon's identified basis (section 3.7), and rebuilt
the chronology after the shared corpus bound Matthew 1:18–24 to the angel's
appearing to Joseph (section 8). Every source read at this iteration is named
in section 13.

## 1. Sweep bounds

- **Library first.** Every author below was read in the repository's
  registered records. One registered remote artifact was fetched whole (PL 92,
  section 5). Nothing else was fetched by this stage, and nothing fetched is
  kept in the repository.
- **Finding aids.** `tools/commentary-work-index discover`, uncapped, for each
  appointed passage: Isaiah 62:1–5; Psalm 88 (89):2–5, 16–17 and 27–29 (three
  runs, covering the response v. 2a and the strophes); Acts 13:16–25;
  Matthew 1:1–17 and 1:18–25; and the antiphons' sources, Exodus 16:6–7,
  Isaiah 40:5 and Isaiah 52:10. `formulary --mass nativity` (the index's key
  for the Nativity; `nativity-vigil` is not a key) compared 40 loci and listed
  no work: the formulary-loci file covers the Sundays after Pentecost and
  holds no row for this Mass. The held-passage review was consulted through
  `discover`.
- **What `discover` returned.** Isaiah 62:1–5: 11 works, 6 held (Jerome,
  Cyril, Eusebius, Lapide, Aquinas, Hugh of Saint-Cher). Psalm 88: 13 works,
  7 held (Augustine, Cassiodorus, Peter Lombard, Bellarmine, Theodoret,
  Athanasius, Hugh). Acts 13: 8 works, 4 held or held in a container (Bede in
  PL 92, Lapide, Chrysostom, Hugh). Matthew 1:1–17 and 1:18–25: 15 works
  each, 9 held or held in a container (Lapide, Hilary, Jerome, Chrysostom,
  Rabanus in a container, Aquinas's *Catena aurea* and *Lectura* in a
  container, Hugh, Augustine's *De consensu*). Exodus 16:6–7: 15 works,
  6 held (Augustine's *Quaestiones in Heptateuchum*, Lapide, Gregory of Nyssa,
  Hugh, Rabanus, Theodoret). Isaiah 40:5 and 52:10: 11 works each, 6 held
  (Jerome, Cyril, Eusebius, Lapide, Aquinas, Hugh).
- **Standing.** `src/sources/inventories/author-standing-v1.toml`: Augustine,
  Jerome, John Chrysostom, Cyril of Alexandria, Hilary, Gregory the Great,
  Gregory of Nyssa, Athanasius and Bede are Fathers; Bernard, Aquinas and
  Bellarmine are Doctors; Rabanus Maurus is a saint; Cassiodorus, Eusebius,
  Lapide, Hugh of Saint-Cher and Peter Lombard are ecclesiastical writers;
  Theodoret and Origen are ecclesiastical writers with censures, so either
  could be used only structurally. Neither is used.
- **Liturgical commentators.** At iteration 1 three commentators on the
  Vigil Mass held by the library were read whole at their Vigil entries:
  Rupert of Deutz, *De divinis officiis* III.13; Schuster, *The Sacramentary*
  I, "Christmas Eve"; and Guéranger, *The Liturgical Year*, Advent, "Dec. 24.
  Christmas Eve", its Mass (section 3.11). Amalarius, Durandus and Sicard were
  not searched (section 10). Standing: Schuster is Blessed; Rupert is an
  ecclesiastical writer; Guéranger is a Servant of God. None of the three is
  one of the two authors a reading requires.

## 2. The appointed passages in their contexts

- **Isaiah 62:1–5** stands in the third part of Isaiah (chapters 60–62 speak
  of Zion's restoration). The reading stops at v. 5. The watchmen (vv. 6–7),
  the oath on grain and wine (vv. 8–9) and the call to prepare the way
  (v. 10) are not read; vv. 11–12 are the Dawn Mass's first reading
  (`propers/verified.md` finding 1). Clementine v. 1 has persons (*justus
  ejus*, *salvator ejus*), v. 2 *justum tuum*, *inclytum tuum*; the
  *Nova Vulgata* has *iustitia*, *salus*, *iustitiam*, *gloriam*. V. 4
  renames *Derelicta* and *Desolata* as *Voluntas mea in ea* and *Inhabitata*
  (Hebrew Hephzibah and Beulah, as Jerome reports). V. 5's marriage is fuller
  in the *Nova Vulgata* than in the Clementine.
- **Psalm 89 (88).** A royal psalm: the oath to David (vv. 4–5, cf. 2 Samuel
  7), praise of God's power (vv. 6–19), the anointing of David and the
  covenant with his seed (vv. 20–38), then the lament that God has cast off
  his anointed (vv. 39–52). The Vigil sings vv. 4–5 (the oath), 16–17 (the
  people that knows the festal shout and walks in the light of his face), 27
  and 29 (the king calls God Father; the mercy and covenant kept for him),
  with response v. 2a. V. 21, *Inveni David servum meum*, is not sung, and
  the second reading cites it (finding 3).
- **Acts 13:16–17, 22–25.** Paul's first recorded sermon, in the synagogue
  of Antioch of Pisidia, runs to v. 41. The reading keeps the election of the
  fathers and the Exodus (vv. 16–17), Saul's removal and David raised up as
  king (v. 22, heard whole in the United States text), the Saviour from his
  seed (v. 23), and John's baptism and testimony (vv. 24–25). It omits the
  desert, the conquest, the judges and Saul's forty years (vv. 18–21), and
  stops before the death, the resurrection and the forgiveness of sins
  (vv. 26–41). The Latin *Ordo*'s incipit for the second segment, *Et exinde
  suscitavit illis David*, passes over v. 22's *et amoto illo*; the United
  States text does not (`context.md`, row 5, corrected at iteration 1;
  `../propers/verified.md` finding 3).
- **Matthew 1.** The book of the genealogy (v. 1), three fourteens (vv. 2–17),
  the conception by the Holy Spirit discovered (v. 18), Joseph's resolve
  (v. 19), the dream (vv. 20–21), the Emmanuel citation of Isaiah 7:14
  (vv. 22–23), and Joseph's obedience and naming of the child (vv. 24–25).
  The shorter form begins at v. 18. V. 16 changes the formula: *Jacob autem
  genuit Joseph virum Mariae, de qua natus est Jesus*.
- **Exodus 16:6–7**, source of the Entrance antiphon: Moses and Aaron answer
  the murmuring in the desert of Sin; in the evening you will know that the
  Lord brought you out, and in the morning you will see his glory. V. 8 and
  vv. 12–13 explain: flesh in the evening (the quails), bread in the morning
  (the manna).
- **Isaiah 40:5** (Communion antiphon), the opening of the Book of
  Consolation; the voice in the desert (v. 3) is applied to John the Baptist
  in all four Gospels. **Isaiah 52:10**, the antiphon's ending, closes the
  oracle of the messenger on the mountains (52:7–10).
- **The Alleluia verse** has no citation (finding 4; owner finding 8).
  Zechariah 3:8–9, the branch and the stone, ends *auferam iniquitatem terrae
  illius in die una*; that verbal resemblance is this stage's observation.

## 3. Reception matrix, passage by passage

Each row names what was read, where, and what it is used for. "Held, not
read" means the library holds the work and this stage did not open it.

### 3.1 Isaiah 62:1–5 (first reading)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Jerome, *In Isaiam* XVII | 62:1–4 (17.62.4) and 62:5 (17.62.5), PL 24 | Latin | Reads the Vulgate persons: the just one and saviour is Christ, *qui de tua stirpe generatus est*; *Ego sum lux mundi*; the new name is the Church's, *Christianus*; *Hebraicae consuetudinis, ut ex eventu rebus vocabula semper imponant* (Abram, Isaiah's son, Boanerges); the bridegroom of v. 5 is Christ of Psalm 18:6, *tanquam sponsus procedens de thalamo suo*, the bride the Church without spot (Ephesians 5) | Readings 1 and 3 |
| Cyril of Alexandria, *In Isaiam* V | 5.5.11–13 | English (claude edition of the Greek) | Zion is the Church, first gathered from Israel; the righteousness and salvation are Christ the light; she is called no longer synagogue but church; v. 5's sons are the apostles, born of the synagogue by the flesh, who dwell with her as a young man with a virgin; the bridegroom is the only-begotten Word come down to make the Church fruitful | Reading 3 |
| Lapide, *In Isaiam* | 62:1 | English (claude) | Zion is the Church born in Zion; the prophet will not cease *until I see the just one Himself, namely Christ*; all the time before Christ was nocturnal, and his coming like the sunrise | Reading 3, supporting |
| Eusebius, *In Isaiam* (62.1); Aquinas, *Super Isaiam*; Hugh of Saint-Cher | — | — | Held, not read | — |

### 3.2 Psalm 89 (88):2a, 4–5, 16–17, 27, 29 (responsorial psalm)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Augustine, *En. in Ps.* 88, s. I | 2, 4, 5, 15–17, 27, 28 | Latin (Migne via Wikisource) | v. 2: *veritas tua, os meum*; v. 4: the covenant is the new one, and God's oath is *promissionis … confirmatio*; v. 5: the seed is Christ and *nos omnes credentes in Christum*, the throne built in us; vv. 16–17: *Beatus populus sciens jubilationem* is the people that rejoices *non de te* but in God's grace and walks in the light of his face; s. I.27 quotes vv. 27–28 as its lemma and expounds only v. 28's *excelsum apud reges terrae*, which is not sung: the martyrs had not yet seen Christ *excelsum apud reges terrae*, and *jam ergo factus est Christus excelsus apud reges terrae*. It says nothing of v. 27's own words (*Pater meus es tu … susceptor salutis meae*), and no section of s. I read expounds them; s. I.28 on v. 29: *ipse mediator testamenti … ipse haereditas testamenti* | Reading 1 (vv. 4–5, 16–17, 29); s. I.27 only as a comment on the omitted v. 28 |
| Cassiodorus, Bellarmine, Athanasius, Theodoret (censured), Peter Lombard, Hugh | — | — | Held, not read at this stage. Theodoret could be used only structurally | — |

### 3.3 Acts 13:16–17, 22–25 (second reading)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| John Chrysostom, *Hom. in Acta* 29 | on 13:16–25 | English (claude edition) | Paul addresses the God-fearers without the slighting name *proselytes*; on vv. 22–23, *It is no small thing, this, that Christ is from David*; then John is brought in as witness, refusing the honour pressed on him | Reading 1 |
| Lapide, *In Acta* | 13:22, 23, 25 | English (claude) | v. 22: *all my will* means all God's precepts except the matter of Uriah, which David undid by penance; v. 23: *eduxit Israel* means raised up for Israel (Greek dative); v. 25: John's humility, paranymph and friend of the Bridegroom | Readings 1 and 2, supporting |
| Bede, *Expositio Actuum Apostolorum*, PL 92 cols. 937–996 | ch. 13 (PL 92 cols. 973–976) | Latin OCR | Comments on 13:2, 13:6 (Barjesu), 13:9, 13:21 (the forty years of Saul), 13:33 and 13:34 (*sancta David fidelia*: what God promised David he fulfils, Christ to be born of his stock). On 13:33 he refers Psalm 2:7 to the incarnation, not the resurrection. Nothing on vv. 22–25 | Negative result (section 6); v. 34 is outside the reading |
| Hugh of Saint-Cher | — | — | Held, not read | — |

### 3.4 Matthew 1:1–17 (longer form only)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Jerome, *In Matthaeum* I | 1:1–16 (liber 1.1, claude) and 1:17–25 (liber 1.2, PL 26 Latin and claude) | Latin and English | Why the genealogy is Joseph's though he is not the Lord's father: Scripture does not list women, and Joseph and Mary were *ex una tribu* | Reading 1 |
| John Chrysostom, *Hom. in Matth.* 2–4 | Hom. 2 (1:1), 3 (1:1–16), 4 (1:16–21) | English (claude) | Hom. 2: the genealogy is Joseph's so that we may learn who Mary was, since the law forbade marrying outside the tribe and Luke calls Mary of David's house. Hom. 3: Tamar and the other women are named because *he came … not to flee our disgraces but to take them away* and *is ashamed of nothing of ours*. Hom. 4: the three fourteens; v. 16's *husband of Mary* is corrected by *the birth … was thus* | Reading 1 |
| Augustine, *De consensu evangelistarum* II | 2.2–7 and 2.8–13 | English (claude) | Joseph is rightly called father, *far more closely joined to him … than if he had been adopted*; marriage can remain *by the preserved affection of the mind*; even without Mary's descent, Christ would be son of David by the principle that makes Joseph his father, and Paul says he is of David's seed according to the flesh. Matthew's forty generations signify the labour of this life under Christ the king | Reading 1 |
| Hilary, *In Matthaeum* 1; Aquinas, *Catena aurea* Mt 1 units; Lapide; Rabanus (container); Aquinas *Lectura* (container); Hugh | — | — | Held, not read | — |

### 3.5 Matthew 1:18–25 (both forms)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Jerome, *In Matthaeum* I | liber 1.2 (PL 26) | Latin | Why a betrothed virgin: Joseph's genealogy shows Mary's; she is not stoned; she has a comforter in Egypt; the birth is hidden from the devil. On v. 19: *hoc testimonium Mariae est, quod Joseph sciens illius castitatem, et admirans quod evenerat, celat silentio, cujus mysterium nesciebat*; the angel approves *justitiam silentii*; *fili David* shows Mary of David's stock; *Jesus Hebraico sermone Salvator dicitur*; *primogenitus* is the first-born, not one followed by brothers | Readings 1 and 2 |
| John Chrysostom, *Hom. in Matth.* 4 | on 1:18–21 | English (claude) | Joseph is brought in as witness; *righteous* means virtuous in everything; *here it was not even suspicion, since the swelling of the womb was convicting her*, yet he would neither keep her against the law nor expose her to death, and *already lives above the law*; the angel's *son of David* reminds him of the promise | Reading 2 |
| Bede, *Hom.* I.5, *In vigilia Nativitatis Domini* | on 1:18–25, PL 94 (optical lines 1791–2049) | Latin OCR | Titled for the Vigil of the Nativity. Joseph knew she had been touched by no man and had read in Isaiah that a virgin of David's house would conceive, so meant neither to expose her nor to marry her; then took her, to protect her name, and kept her chaste. *Jesus* is *Salvator*; *Christus* the anointed, whose anointing Christians share; Emmanuel shows both natures; *donec* and *primogenitus* against heretics who held that Joseph knew her after the birth, whom Bede does not name; *firstborn among many brethren* | Readings 1 and 2 |
| Bernard, *Super Missus est* 2.13–14 | PL 183 cols. 67–69 | Latin | Mary was betrothed so that the mystery was hidden from the devil, the Virgin's chastity proved by her spouse and her name protected. On v. 19, Bernard gives *non meam, sed Patrum sententiam*: Joseph wished to put her away for the reason Peter said *Exi a me* and the centurion *non sum dignus*: he judged himself unworthy of her; secretly, lest he be forced *aut mentiri aut diffamare … innoxiam* | Reading 2 |
| Rupert of Deutz, *De divinis officiis* III.13 | PL 170 col. 70 | Latin (OCR, checked against the page image) | Quotes Matthew 1:20–21 (*quod enim ex ea natum est, de Spiritu sancto est, pariet autem filium*) as showing that the manna of the Introit was rained *per portam caeli … scilicet per Virginem* | Reading 3, supporting; section 3.11 |
| Schuster, *The Sacramentary* I, "Christmas Eve" | printed pp. 358–359 | English (uncorrected OCR) | His Gospel is Matthew 1:18–21. Joseph did not yet see into the mystery; *commentators* teach that he was convinced of Mary's purity and judged himself unworthy of her; the angel rewards his humility, and his first act of fatherly authority is to give the name Jesus | Reading 2, supporting (paraphrase only) |
| Guéranger, *The Liturgical Year*, Advent, "Dec. 24. Christmas Eve" | printed pp. 540–541 | English (uncorrected OCR) | His Gospel is Matthew 1:18–21. The Vigil is the right day for it because the angel gives the child the name Jesus, who will save his people from their sins | Reading 1, supporting (paraphrase only) |
| Same authorities as 3.4, held, not read | — | — | — | — |

### 3.6 Entrance antiphon (Cf. Exodus 16:6–7)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Augustine, *Quaestiones in Heptateuchum* II | 2.60 (on Exodus 16:12) | Latin (CSEL 28.2) | Flesh in the evening and bread in the morning may signify *ille … qui traditus est propter delicta nostra et resurrexit propter iustificationem nostram*: at evening dead and buried, in the morning appearing to the disciples | Reading 3, contextual (v. 12 is not the antiphon's verse) |
| Rabanus Maurus, *In Exodum* II.6 | PL 108 | Latin | Repeats Augustine's question | Reading 3, supporting |
| Hilary, *Tractatus mysteriorum* I.38–39 | I.38–39 | English (claude) | Evening flesh is the desire of the world; the morning manna is testing, whether the people will be worthy of the true bread from heaven | Reading 3, supporting |
| Lapide, *In Exodum* | 16:6–7 | English (claude) | The glory is God's power and providence shown in the quails and the manna; murmuring against rulers is against God | Context |
| Gregory of Nyssa, *De vita Moysis* 2.367 | 2.367 | English (claude) | On the manna as food from above after Egypt's food fails; not on vv. 6–7 | Read; not used |
| Rupert of Deutz, *De divinis officiis* III.13 | PL 170 cols. 68–71 | Latin (OCR, checked against the page images) | The Introit *de Exodo parva mutatione sumptum est*, from Moses and Aaron's *Vespere scietis*; the manna given to Israel was a figure of the Word of God, who took flesh through the Virgin to feed us; then, of the antiphon itself: *hodie, id est in praesenti vita scimus et credimus quia de caelo descendit panis vivus*; *mane, id est in resurrectionis gloria, videbimus non solam humanam, sed gloriosam divinitatis ejus formam* | Readings 2 and 3, supporting; section 3.11 |
| Schuster, *The Sacramentary* I, "Christmas Eve" | printed p. 357 | English (uncorrected OCR) | The Introit repeats Moses' promise of manna; the manna typified the incarnate Word, true food of souls, who comes like rain from heaven because his virginal conception is the work of the Holy Spirit | Reading 3, supporting (paraphrase only) |

Before iteration 1 no author read glossed the antiphon. Rupert does (above):
he reads *hodie* as this present life, in which we know and believe, and
*mane* as the glory of the resurrection, when we shall see, and he applies the
verse to the Vigil as the Introit of its office. Schuster expounds the
Introit's source of the incarnation; Guéranger prints the Introit without a
gloss. That the 1862 Missal and the Hadrianum already give this Introit at the
Vigil is owner findings 6–7.

### 3.7 Communion antiphon (Cf. Isaiah 40:5, ending with 52:10)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Jerome, *In Isaiam* XI | 40:3–5 (11.40.3) | Latin | Gives the Septuagint's *et videbit omnis caro salutare Dei*; the glory of the Lord and the salvation of God were seen when the Lord was baptized in the Jordan, and are still preached *in deserto gentilium*, that we may *gloriam Domini et salutare Dei videre mereamur* | Reading 3 |
| Cyril of Alexandria, *In Isaiam* III and V | 3.4.20 (on 40:4–5); 5.1.8 (on 52:10) | English (claude) | 40:5: the glory was seen when the only-begotten Word became man; 52:10: the holy arm is the Son, and the ends of the earth beheld the salvation from him through faith | Reading 3 |
| Rupert of Deutz, *De divinis officiis* III.13 | PL 170 cols. 70–71 | Latin (checked against the page image) | Joins the Communion to the Introit: *mane … videbimus … gloriosam divinitatis ejus formam, et ut in communione canimus, revelabitur* [printed *revelatibur*] *gloria Domini, et videbit omnis caro salutare Dei nostri*; the reference printed after it in PL 170 is *Isa.* XL | Reading 3, supporting; section 3.11 |
| Schuster, *The Sacramentary* I, "Christmas Eve" | printed p. 360 | English (uncorrected OCR) | In the Communion Isaiah announces for the last time in Advent the Messiah's approach: God will show his glory, and all mankind will look on the Saviour clothed in human flesh | Reading 3, supporting (paraphrase only) |
| Guéranger, *The Liturgical Year*, Advent, "Dec. 24. Christmas Eve" | printed p. 542 | English (uncorrected OCR) | At the Communion the Church rejoices to receive in the Eucharist him whose flesh purifies and nourishes ours, and is strengthened to wait a little longer for the hour of the crib | Context (paraphrase only) |
| Eusebius; Lapide; Aquinas; Hugh | — | — | Held, not read | — |

**Which text the ending follows (resolved at iteration 1).** The antiphon's
ending has two parts, and they have different grounds. *Salutare Dei nostri*,
with *nostri*, stands in Isaiah 52:10 (*videbunt omnes fines terrae salutare
Dei nostri*, Clementine) and in none of the other texts compared: Isaiah 40:5
in the Clementine and the *Nova Vulgata* ends *quod os Domini locutum est*;
the Septuagint reading Jerome gives for 40:5 is *et videbit omnis caro
salutare Dei*; Luke 3:6 (Clementine, read at Luke 3:4–6 at iteration 1) is
*et videbit omnis caro salutare Dei*. That word is the specific ground for
entering Isaiah 52:10 as the antiphon's `identified-basis` in
`chronology-inputs.toml`. The rest of the clause, *videbit omnis caro
salutare*, has the shape of the Septuagint's 40:5 as Luke 3:6 cites it, and
52:10's own subject is *omnes fines terrae*, not *omnis caro*. So the
chronology prints Isaiah 40:5 as the adapted source and 52:10 as the basis of
*Dei nostri*; it does not claim that the whole ending is 52:10's. Who first
joined the two is not shown by any witness read (owner findings 2 and 7). The
reference that PL 170 prints after Rupert's quotation, *Isa.* XL, names the
antiphon's principal source and is no evidence for the ending.

### 3.8 Alleluia verse

No source of *Crastina die delebitur iniquitas terrae* was found
(section 6). The verse is treated as composed. Two commentators read at
iteration 1 report the older rubric: Guéranger (printed p. 540) prints the
verse under *If the Vigil of Christmas fall on a Sunday, the following is
added*, and Schuster (printed p. 358) says the alleluiatic verse is added on
Sundays, and expounds it: the Saviour's birth begins the expiation of sin and
the redemption of mankind. These are reports by the two books of their own
Missal's rubric; neither is a source of the verse. They agree with the finding
aid's report in owner finding 8.

### 3.9 Orations, Prefaces, *Communicantes*, blessing

The early seats of the Collect, the Prayer over the Offerings, the Prayer after
Communion and one phrase of Preface III are owner finding 5; the Hadrianum's
chant incipits are finding 6. No commentator on any of these orations was
read. Gregory the Great, *Hom. in Evangelia* 38.3 (Latin), and Augustine,
*In epistulam Iohannis* tr. 1 (Latin), were read as analogues for
Reading 3: Gregory says the Father made the marriage feast for his Son *quando
hunc in utero Virginis humanae naturae conjunxit*, and *uterus autem
genitricis Virginis hujus sponsi thalamus fuit*; Augustine, on Psalm 18:6,
says *illius sponsi thalamus fuit uterus Virginis … sponsus Verbum et sponsa
caro*, and cites Isaiah 61:10. Neither comments on Isaiah 62:5.

### 3.10 The formulary as a whole

No author read comments on this Mass as a whole, or joins any two of its
readings. Bede's homily is titled for the Vigil. The three liturgical
commentators of section 3.11 expound the Vigil Mass as their books gave it,
which shares the two antiphons, the Collect and Matthew 1:18–21 with this
Mass and differs in its Epistle, chants and two orations; their joins are
documented reception of that Mass (section 3.11). Every other join among the
elements is the editor's (`interpretations.md`, *Author interpretation and
editor synthesis*).

### 3.11 Liturgical commentators on the Vigil Mass

Each commentator's Mass is identified by its elements, read at his own Vigil
entry. `formulary --mass nativity` holds no row for this Mass (section 1), so
the comparison below is this stage's, from the commentators' own texts.

| Element of this Mass | Rupert, *De div. off.* III.13, *De officio ejusdem diei* (the Vigil; PL 170 cols. 68–71) | Schuster, "Christmas Eve. Station at St Mary Major" (printed pp. 356–360) | Guéranger, "Dec. 24. Christmas Eve", Mass (printed pp. 538–542) |
| --- | --- | --- | --- |
| Entrance antiphon *Hodie scietis* | Same; expounded | Same; expounded | Same; printed, no gloss |
| Collect *Deus, qui nos redemptionis* | Not named | Same; expounded (the Redeemer received now, the Judge awaited) | Same, printed in Latin; expounded (the last allusion to his coming as Judge) |
| First reading Isaiah 62:1–5 | Not in his Mass | Not in his Mass (Epistle only) | Not in his Mass |
| Psalm 89 (88) | Differs: Gradual *Hodie scietis* with *Qui regis Israel* (Psalm 79) | Differs: the same Gradual | Differs: the same Gradual |
| Second reading Acts 13 | Differs: Epistle Romans 1 (*Qui factus est ei ex semine David*) | Differs: Romans 1:1–6 | Differs: Romans 1:1–6 |
| Alleluia *Crastina die* | Not named | Same text, said on Sundays only; expounded | Same text, added only when the Vigil falls on a Sunday |
| Gospel Matthew 1:1–25 or 1:18–25 | Matthew 1 (he quotes vv. 20–21) | Matthew 1:18–21 | Matthew 1:18–21, printed |
| Prayer over the Offerings *Tanto nos* | Not named | Differs: Secret *Da nobis … ut sicut adoranda* | Differs: the same Secret, printed |
| Offertory | Differs: *Tollite portas* (this Missal prints none) | Differs: the same | Differs: the same |
| Communion antiphon *Revelabitur* | Same; quoted and joined to the Introit | Same; expounded | Same; expounded |
| Prayer after Communion *Da nobis … recensita nativitate* | Not named | Variant: *respirare* where this Mass has *vegetari* (owner finding 5 c); his comment turns on that word | Variant: the same, printed with *respirare* |
| Prefaces, *Communicantes*, blessing | Not named | Not named | Not named |

Use. Each is cited only for an element this Mass shares: the two antiphons,
the Collect, the Alleluia verse's text, and Matthew 1:18–21, which both Gospel
forms contain. Rupert's join of the Introit to Matthew 1:20–21 is documented
reception, because his Mass set those verses beside the Introit and both forms
of this Mass's Gospel read them; his join of the Introit to Romans 1 is not
used. Schuster's and Guéranger's comments on their Epistle, Gradual, Offertory,
Secret and *respirare* are not used. None of the three is one of the two
authors a reading requires (section 1). The English of Schuster and Guéranger
was read in uncorrected optical text and is paraphrased, never quoted. Rupert's
Latin was read in the uncorrected optical text and checked word for word against
the page images of the same Internet Archive item (section 13); his Migne
printing has the misprint *revelatibur*.

## 4. Corpora not opened

- Works not held (from `discover`): Albert the Great on Isaiah, Psalms and
  Matthew; Denis the Carthusian; Nicholas of Lyra; Theophylact on Acts and
  Matthew; Paschasius Radbertus on Matthew; Jerome's *Commentarioli* and
  *Tractatus in Psalmos*; Theodoret on Isaiah; Cyril's *Glaphyra*; Origen's
  homilies on Exodus; Isidore; Rupert's *De Trinitate*; Ephrem; the
  *Glossa ordinaria*.
- Held but not read at this stage: listed in each matrix above.
- Liturgical commentators Amalarius, Durandus and Sicard (Rupert, Schuster and
  Guéranger were read at iteration 1, section 3.11), the *Graduale Romanum*,
  early antiphoners and the Roman *ordines*.

## 5. Retrievals

On 16 December 2026 the PL 92 optical text
(`artifact.jacques-paul-migne.patrologia-latina-volume-92.paris-1862.ia-djvu-ocr-patrologiaecurs54unkngoog`,
remote) was fetched whole from its registered URL into ignored scratch space;
HTTP 200, 3,621,219 bytes, SHA-256
`ff03cc37f159b4582123b617538de2586f8d4631df8199589f71afbc3968351e`, matching
the registration. Bede's *Expositio* on Acts 13 was read there (cols.
973–976). Every other source was read in tracked repository bytes.

## 6. Negative results

- `formulary --mass nativity`: 40 loci compared, no work listed.
- **Acts 13:22's conflation.** None of the three commentators read on the
  verse (Bede's *Expositio*, Chrysostom Hom. 29, Lapide) remarks that v. 22
  joins Psalm 88:21 and 1 Samuel 13:14. Bede's *Expositio* passes from v. 21
  to v. 33. The observation in `propers/verified.md` finding 3 is this
  stage's; Bede's *Retractatio* on Acts was not searched.
- **The Alleluia verse.** No citation in the 1981 *Ordo* (context
  resolution), on the readings page (context resolution), or in the 1862
  Missal (owner finding 8). A literal search of the tracked repository for
  *Crastina die delebitur* found, outside this leaf, its owner and other
  providers' publications (not opened), only Missal witnesses and finding
  aids: the 1862 transcription, the Tours 1922 Missal's Vigil Alleluia, the
  propers search indexes, the three calendar files and the translations
  inventory. The 1962 calendar row reports the older rubric that the verse
  was said only when the Vigil fell on a Sunday (owner finding 8).
  Antiphoners and the Office were not searched.
- **The antiphon's *Hodie*.** Of the Fathers and exegetes read on Exodus 16
  (section 3.6: Augustine, Rabanus, Hilary, Lapide, Gregory of Nyssa), none
  glosses the antiphon or applies Exodus 16:6–7 to the Vigil. This is a result
  of those five loci only. Among the liturgical commentators, Rupert glosses
  it and Schuster expounds its source (section 3.6); Amalarius, Durandus and
  Sicard were not searched.
- **Joins.** No witness read joins Isaiah 62 to Matthew 1, Psalm 89 to Isaiah
  62, or any oration to any reading.

## 7. Disagreements

- **Matthew 1:19, what Joseph knew.** Jerome: he knew her chastity and kept
  silent about a mystery he did not understand. Bede: he knew she was
  untouched and had read Isaiah's prophecy. Chrysostom: the evidence spoke
  against her, and his justice was a mercy above the law. Bernard, *Patrum
  sententia*: he withdrew in reverent fear, unworthy of her. The question is
  the consequential difficulty of Reading 2.
- **Matthew 1:1–16, whose genealogy.** Jerome and Chrysostom: Joseph's,
  because women are not listed and Mary was of the same tribe. Augustine:
  Joseph's, because he is truly father by marriage, and Mary also of David's
  blood. Reading 1 states both grounds.
- **Isaiah 62:1–2, persons or things.** The Clementine has persons and Jerome
  expounds them of Christ; the Hebrew and *Nova Vulgata* have abstracts, and
  the Septuagint *righteousness* and *salvation*, which Jerome also gives and
  Cyril expounds of Christ the light. Both arrive at Christ, by different
  words.
- **Isaiah 62:5, who marries Zion.** The Clementine's *habitabunt in te filii
  tui* (Jerome); the Septuagint's *sic habitabunt filii tui* (Cyril reads the
  sons as the apostles); the *Nova Vulgata*'s *ducent te filii tui*. Jerome
  makes God the bridegroom, read as Christ; Cyril makes the sons the apostles
  and the bridegroom the Word.
- **The Communion antiphon's ending.** Not a disagreement among witnesses,
  and resolved as far as the words go (section 3.7): *Dei nostri* is 52:10's
  alone, while *videbit omnis caro salutare* has the shape of the Septuagint's
  40:5 as Luke 3:6 cites it. Who first joined them is not shown.
- ***Mane* in the Entrance antiphon.** Rupert reads it as the glory of the
  resurrection, seen at the end; Reading 3 hears it also as the morning of the
  Nativity. That second hearing is the editor's.

## 8. Chronology

`research/chronology-inputs.toml` lists the appointed passages in inventory
order. The Gospel's two forms are keyed separately, `gospel-long` (Matthew
1:1–25, "Gospel (longer form)") and `gospel-short` (Matthew 1:18–25, "Gospel
(shorter form)"), as the profiles require; at iteration 0 they were keyed once,
and the generated rows did not name the shorter form. Before iteration 1 the
driver applied a shared corpus change made by another run: Matthew 1:18–24 is
now bound to a new event, the angel appearing to Joseph, dated relatively
before the birth, and the Nativity binding reaches only Matthew 1:25 (with
Luke 2:1–20). This stage read Matthew 1:18–25 in the tracked Douay–Rheims and
Clementine against it and found it right for this Gospel: vv. 18–24 tell of the
discovery, the dream and Joseph taking Mary, and speak of the birth only as to
come (v. 21, *Pariet autem filium*); v. 25 tells the birth. The coverage table
was rebuilt (`tools/tpt scripture-chronology build`), and the engine rewrote
`chronology.toml`, `chronology-annotations.tex` and `chronology-table.tex`
with `--presentation orientation-v4`; both `--check` runs report them current.
The generated rows now name each form: "Gospel (longer form)" for Matthew
1:1–15, 1:16, 1:17, 1:18–24 and 1:25, and "Gospel (shorter form)" for
1:18–24 and 1:25, the two forms' rows carrying the same answers. Two limits of
the corpus, recorded and not corrected here:

- **Psalm 89.** The record dates the psalm's setting by the fall of Jerusalem
  (586/587/588 BC by the cited authorities; Haydock A.M. 3416) because the
  corpus's setting rests on the lament (vv. 39–52), which is not sung; its
  composition is bounded only *before c. 165 BC* (NABRE).
- **Matthew 1:1–15 and 1:17.** The genealogy's rows print a bare "Event" with
  "Date unresolved": the corpus has no orientation subject or description for
  these verses (1:16 has one). A sourced subject would have to be added to the
  shared corpus under the driver's cross-provider authority; this stage did not
  add one. The studies must qualify these two rows in their own words where the
  longer form is discussed (for example, that the genealogy narrates no one
  datable event), without supplying a date.
- **The new Joseph event** has a relative date only ("before Jesus' birth,
  after Mary was found with child"); the Nativity rows (Matthew 1:25) keep
  the Catholic Encyclopedia's c. 7–3 BC proposals.

## 9. Rights

Scripture is quoted from the Clementine Vulgate and the Douay–Rheims
(Challoner), both public domain, and the *Nova Vulgata* by locus and short
phrase. The Missal's Latin and the approved English are treated as protected
(owner, *Rights*). Antiphons and the Alleluia verse may be given in Latin from
the 1862 Missal (owner finding 7); the Prayer over the Offerings from Feltoe
(owner finding 5 b). The Collect and Prayer after Communion appear in this
leaf by incipit and short phrase only. Patristic Latin is public domain; the
English of Chrysostom, Cyril, Augustine's *De consensu*, Hilary, Lapide and
Gregory of Nyssa is the library's own (claude editions) and is quoted from
them. Gregory the Great's Wikisource text is recorded as licensed; two short
phrases are quoted.

## 10. Unresolved leads

- Liturgical commentators on the Vigil not read: Amalarius, Durandus and
  Sicard. Passage records and checked transcriptions for Rupert III.13 and
  for Schuster's and Guéranger's Vigil entries (section 13).
- The source of the Alleluia verse (antiphoners, the Office of the Vigil).
- Hilary, Aquinas's *Catena aurea* and Lapide on Matthew 1; Cassiodorus,
  Bellarmine and Athanasius on Psalm 88; Eusebius and Aquinas on Isaiah 62.
- The *Graduale Romanum* text of the antiphons and whether the Communion's
  ending is older than 1862.
- The blessing's *noctem (diem)*: no rubric read decides it.
- The United States altar book's appendix texts for Christmas (context).

## 11. Source registration

The source-registration stage of this run (iteration 0, 16 December 2026)
fetched again, whole and over HTTPS, the five states context resolution read
outside the library (`context.md`, *Sources read*). Each returned HTTP 200 and
the same SHA-256 and length that context resolution recorded. None is retained;
all are restricted.

| Source | Outcome | Binding |
| --- | --- | --- |
| USCCB readings page, Vigil Mass of the Nativity (`122526-Vigil.cfm`), 61,475 B | Registered: edition `2026-12-16-page-for-2026-12-25-vigil`, artifact `lectionary-13-6007fedf` | 76 |
| *Nova Vulgata*, Matthew, 130,490 B | Registered: `evangelium-secundum-matthaeum-f2dd3344` | 77 |
| *Nova Vulgata*, Acts, 134,857 B | Registered: `actus-apostolorum-e567b476` | 78 |
| *Nova Vulgata*, Exodus, 160,426 B | Registered: `liber-exodus-e03e4702` | 79 |
| *Code of Canon Law*, English, cann. 1244–1253, 9,934 B | Already registered on 2026-07-25 under the same hash (`english-vatican-web-codex-2026-07-25.vatican-cann1244-1253-html`); no new record | 80 |

Every other binding names a record the library already held; the fingerprints
recorded by research are the ones the binding check accepts. Binding 73's
context, and the Bede row of section 3.5, were corrected: Bede's homily argues
against heretics he does not name, and does not name Helvidius. No source
outside the library was read at this stage beyond the five refetches.

At iteration 1 (16 December 2026) source registration checked bindings 81–85
against the library: each names a record already held, with the fingerprint
the binding check accepts, and the calendar's and the *Ordo*'s fresh copies
match their registered hashes and lengths. It fetched again, from the
Internet Archive's page route, the three PL 170 page images against which
research checked Rupert's Latin (section 13). Each returned the same SHA-256
and length as research's copy. It read on the images the running heads, the
column figures and every Rupert phrase this record quotes, and registered the
three as remote artifacts of the PL 170 edition.

| Source | Outcome | Binding |
| --- | --- | --- |
| PL 170 leaf n39, cols. 67–68 (III.13 heading and opening), 1,134,224 B | Registered: `ia-leaf-n39-d84d6c27` | 86 |
| PL 170 leaf n40, cols. 69–70 (III.13 continued), 1,187,597 B | Registered: `ia-leaf-n40-9eac1319` | 87 |
| PL 170 leaf n41, cols. 71–72 (III.13's close at the head of col. 71), 1,143,020 B | Registered: `ia-leaf-n41-9b6d5403` | 88 |

Binding 83's optical line range was corrected to the whole chapter, lines
4618–4778: its last two printed lines stand at the head of col. 71, after
the running head. Leaves n23 and n24, which research opened only to find
the column offset, carry no reading relied on and are not registered.

## 12. Checked witnesses and their Catena dispositions

`source-dispositions.toml` gives each of the 88 bindings one row.

| Disposition | Rows | Bindings |
| --- | --- | --- |
| not-commentary | 42 | 1–35 (official controls, Bibles, sacramentaries and Missals), 76–80 (the five states of section 11), 81–82 (section 13) |
| admitted | 36 | 36–71: every passage record read in sections 3.1–3.7 and 3.9, each verified and already carrying a Catena edge |
| deferred | 10 | 72–75, 83–85 and 86–88 (the Rupert page images, under Rupert's row), below |

| Witness | Candidate extent | Still needed |
| --- | --- | --- |
| Augustine, *En. in Ps.* 88 s. I.15–17 | Psalm 88:15–17 | a passage record |
| Bede, *Hom.* I.5, *In vigilia Nativitatis Domini* | Matthew 1:18–25 | a checked transcription of the PL 94 OCR; a passage record |
| Bede, *Expositio Actuum*, ch. 13 (PL 92) | Acts 13:33–34 | a work record for the *Expositio*; a tracked text controller (the PL 92 OCR is remote); a checked transcription; a passage record |
| Gregory the Great, *Hom. in Evangelia* 38.3 | Matthew 22:2–4 (an analogue; not Isaiah 62) | a passage record |
| Rupert, *De divinis officiis* III.13 (liturgical commentary), with the page images of leaves n39–n41 (bindings 86–88) | Exodus 16:6–7; Matthew 1:20–21; Isaiah 40:5 | a checked transcription of the PL 170 OCR (the phrases used were checked against the registered page images); a passage record |
| Schuster, *The Sacramentary* I, Christmas Eve (liturgical commentary) | Exodus 16:4–7; Matthew 1:18–21; Isaiah 40:5 | a checked transcription; a passage record |
| Guéranger, *The Liturgical Year*, Advent, Christmas Eve Mass (liturgical commentary) | Matthew 1:18–21 | a checked transcription; a passage record |

Two admitted rows rest on edges that are the library's, not this leaf's:
Bernard, *Super Missus est* 2.13 is anchored to Luke 1:27 with Matthew 1:19,
and Rabanus, *In Exodum* II.6 to the whole numbered unit (Exodus 15:27 with
16:1–6, 9–22 and 33–36), although the selection the record holds is the
two-line remark on Exodus 16:12. Augustine's *Quaestiones* 2.60, Rabanus II.6,
Augustine's tractate 1 on 1 John and Gregory's homily 38 are analogues: none
expounds the verse this study joins it to. Augustine's s. I.27 (binding 48)
stays admitted on the library's edge to Psalm 88:27–28, the printing's lemma;
its comment is on v. 28, and this leaf uses it only so (section 3.2).

## 13. Iteration 1: bindings completed and sources read

Bindings changed or added at iteration 1, each with its disposition row
repinned to the new binding digest:

| Binding | Change |
| --- | --- |
| 1, *Missale Romanum* (2002) | Loci completed to every page context resolution read: pp. 30, 37, 52, 64–67, 70, 81, 102–107, 312–315, 349, 370–371 |
| 2, *Ordo lectionum Missae* | Loci completed: nos. 11, 13, 173–174, 200; *Praenotanda* nos. 95, 123, 124. No. 13 reread in the page image (artifact p. 65, printed p. 11) for the second reading's incipit |
| 23–27, King James Version | Loci in the King James Version's own numbering (Psalm 89:1–4, 15–16, 26, 28); Exodus 16:6–7, Isaiah 62:1–5, Matthew 1:1–25 and Acts 13:16–25 read at this iteration, since context resolution's record names only the Psalm and Isaiah loci |
| 48, Augustine s. I.27 | Context corrected: the comment is on v. 28 |
| 76, USCCB readings page | Reread for v. 22 |
| 81, USCCB calendar 2026 (new) | Official control; restricted, identity and hash only; printed pp. 13 and 47 |
| 82, Clementine Luke (new) | Boundary check at Luke 3:4–6 |
| 83–85, Rupert, Schuster, Guéranger (new) | Liturgical commentators, read whole at their Vigil entries; deferred |

Retrievals at this iteration, all into ignored scratch space and none kept in
the repository: the USCCB 2026 calendar from its registered URL (HTTP 200,
839,777 bytes, SHA-256 `4bd9add0…`, matching the registration), read in the
text layer at PDF pp. 15 and 49; the 1981 *Ordo* from its registered URL
(HTTP 200, 21,487,058 bytes, SHA-256 `ed4bc14e…`, matching), read in the
page image at artifact p. 65 and in the text layer at artifact p. 49; and
three page images (leaves n39–n41, cols. 67–72, 2,253 by 3,584 pixels) of the Internet
Archive item `patrologiaecursu0170mign`, the scan behind the registered
PL 170 optical text, against which Rupert's Latin was checked. Source
registration later registered the three images as remote artifacts and bound
them as bindings 86–88 (section 11); leaves n23 and n24, opened only to find
the column offset, are not registered. The USCCB readings page was
reread in the bytes source registration fetched, whose hash matches the
registration. Every other source read at this iteration is tracked in the
repository.
