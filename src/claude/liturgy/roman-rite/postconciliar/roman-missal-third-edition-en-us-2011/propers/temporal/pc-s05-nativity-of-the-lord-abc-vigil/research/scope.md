# Research scope — `PC-S05-ABC-VIGIL`

Research stage of `proper-study` v23, run `b770fda8da586ebf`, iteration 0,
23 December 2026, by `claude-opus-5-6` in a Claude Code harness subagent. The
record was begun by the v22 run `e3dd5bd7419f92ff` on 16 December 2026, whose
last repairs were never reviewed again. This stage read that record whole,
checked its quotations against the registered texts, corrected what was wrong or
stale, and read further witnesses (sections 3 and 13). It relies on
[`context.md`](context.md) (not changed here), the leaf's
[`../instance/manifest.md`](../instance/manifest.md) and
[`../propers/verified.md`](../propers/verified.md), and the
[owner](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md).
The readings proposed from this evidence are in
[`interpretations.md`](interpretations.md). Every source an argument relies on is
bound in [`source-bindings.toml`](source-bindings.toml); a locus marked *also
read* or *not used* may not be. Each binding's Catena disposition is in
[`source-dispositions.toml`](source-dispositions.toml) (section 12). The run's
source-registration stage revised sections 3, 5 and 10–12 later the same day and added
section 14, which lists its changes.

## 1. Sweep bounds

- **Library first.** Every author below was read in the repository's registered
  records, or in a fresh copy of a registered remote artifact matched to its hash
  (section 5). Nothing fetched is kept in the repository.
- **Finding aids.** `tools/commentary-work-index discover`, uncapped, was run on
  16 December for each appointed passage: Isaiah 62:1–5; Psalm 88 (89):2–5,
  16–17 and 27–29; Acts 13:16–25; Matthew 1:1–17 and 1:18–25; and the
  antiphons' sources, Exodus 16:6–7, Isaiah 40:5 and Isaiah 52:10. It was run
  again on 23 December and gave the same number of works, and of works held, for
  every passage. This stage also listed the library's verified passages whose
  Catena edge touches an appointed verse: 545, many of them the same work in
  more than one edition or language. `formulary --mass nativity` compared
  40 loci and listed no work; the formulary-loci file holds no row for this Mass.
- **What `discover` returned.** Isaiah 62:1–5: 11 works, 6 held (Jerome, Cyril,
  Eusebius, Lapide, Aquinas, Hugh of Saint-Cher). Psalm 88: 13 works, 7 held
  (Augustine, Cassiodorus, Peter Lombard, Bellarmine, Theodoret, Athanasius,
  Hugh). Acts 13: 8 works, 4 held (Bede, Lapide, Chrysostom, Hugh). Matthew
  1:1–17 and 1:18–25: 15 works each, 9 held or held in a container (Lapide,
  Hilary, Jerome, Chrysostom, Rabanus, Aquinas's *Catena aurea* and *Lectura*,
  Hugh, Augustine's *De consensu*). Exodus 16:6–7: 15 works, 6 held
  (Augustine's *Quaestiones in Heptateuchum*, Lapide, Gregory of Nyssa, Hugh,
  Rabanus, Theodoret). Isaiah 40:5 and 52:10: 11 works each, 6 held (Jerome,
  Cyril, Eusebius, Lapide, Aquinas, Hugh). Works the index lists nowhere for these
  verses but the passage edges do include Ambrose on Luke, Bernard on the
  *Missus est*, Eusebius's *Quaestiones ad Stephanum* and *City of God* 17.
- **Standing.** `src/sources/inventories/author-standing-v1.toml`: Augustine,
  Ambrose, Jerome, John Chrysostom, Cyril of Alexandria, Athanasius, Hilary,
  Gregory the Great, Gregory of Nyssa, Leo the Great and Bede are Fathers;
  Bernard, Aquinas and Bellarmine are Doctors; Rabanus Maurus is a saint;
  Cassiodorus, Eusebius, Lapide, Rupert, Honorius, Sicard, Hugh of Saint-Cher
  and Peter Lombard are ecclesiastical writers. Theodoret, Origen and Amalarius
  are ecclesiastical writers with censures, so each could be used only
  structurally. None of the three is used.
- **Liturgical commentators.** Rupert, Honorius, Sicard, Schuster and Guéranger
  were read at their Vigil entries (section 3.11). Beleth (PL 202, cap. 68) and
  the *Rationale* bound under Durandus's name (Lyon 1612, cap. 68, which is
  Beleth's chapter) say only that the Vigil has its own Mass and Collect and give
  the psalms of Vespers. Amalarius's *De ordine antiphonarii* (PL 105 OCR) was
  searched for the Vigil's name and gave only a list of days. No commentator is
  one of the two authors a reading requires.

## 2. The appointed passages in their contexts

- **Isaiah 62:1–5** stands in the third part of Isaiah (chapters 60–62 speak
  of Zion's restoration). The reading stops at v. 5. The watchmen (vv. 6–7),
  the oath on grain and wine (vv. 8–9) and the call to prepare the way
  (v. 10) are not read; vv. 11–12 are the Dawn Mass's first reading
  (`propers/verified.md` finding 1). Clementine v. 1 has persons (*justus
  ejus*, *salvator ejus*), v. 2 *justum tuum*, *inclytum tuum*; the
  *Nova Vulgata* has *iustitia*, *salus*, *iustitiam*, *gloriam*, and the
  United States text also has things, not persons. V. 4
  renames *Derelicta* and *Desolata* as *Voluntas mea in ea* and *Inhabitata*
  (Hebrew Hephzibah and Beulah, as Jerome reports). V. 5's marriage is fuller
  in the *Nova Vulgata* than in the Clementine. The United States text has the
  city's Builder, in the singular, marry her in v. 5a, where the Clementine, the
  *Nova Vulgata*, the Douay–Rheims and the Septuagint as Jerome and Cyril give
  it have her sons (`context.md`, *Boundary checks*). As proclaimed, God is the
  one who marries in both halves of the verse.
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
  States text does not (`context.md`, row 5; `../propers/verified.md`
  finding 3).
- **Matthew 1.** The book of the genealogy (v. 1), three fourteens (vv. 2–17),
  the conception by the Holy Spirit discovered (v. 18), Joseph's resolve
  (v. 19), the dream (vv. 20–21), the Emmanuel citation of Isaiah 7:14
  (vv. 22–23), and Joseph's obedience and naming of the child (vv. 24–25).
  The shorter form begins at v. 18. V. 16 changes the formula: *Jacob autem
  genuit Joseph virum Mariae, de qua natus est Jesus*.
- **Exodus 16:6–7**, source of the Entrance antiphon: Moses and Aaron answer
  the murmuring in the desert of Sin: at evening Israel will know who brought it
  out of Egypt, and at morning it will see the Lord's glory. V. 8 and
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
| Lapide, *In Isaiam* | 62:4, 62:5 (62:2–3 also read) | English (claude) | 62:4: the good will is God's delight in his Church, the good will the angels sang of when Christ was born. 62:5: the Hebrew verb means *marry*; the Septuagint and Chaldean supply *as*; *Third, Lyra and the Glossa explain it thus … The young man Joseph shall dwell most happily and most holily with his wife the Virgin Mary … This sense is accommodated*; the sons are the bishops; God rejoices over the Church as her bridegroom | Reading 3, supporting |
| Aquinas, *Super Isaiam*, ch. 62 | whole chapter | Latin (Corpus Thomisticum; registered artifact, fetched and hash-matched, section 5) | Literally, Cyrus and the return; *mystice*, Christ. On v. 5: *Mystice juvenis cum virgine, caste, sicut Maria cum Joseph; sponsus, Christus, sponsam, Ecclesiam*. V. 1's *splendor* is Christ as the Father's image, in the light of the saints, in the fullness of glory and the rightness of doctrine | Reading 3. The only canonized author read who sets Mary and Joseph in the first reading |
| Eusebius, *In Isaiam* | on 62:1–7 | English (claude) | The Church is *a bride of the bridegroom, the Word*, who came down to make her fruitful; v. 5's young man lives with a pure virgin *in no way staining her virginity*; her sons after the flesh were the disciples | Reading 3, supporting |
| Hugh of Saint-Cher | — | — | Held, not read | — |

### 3.2 Psalm 89 (88):2a, 4–5, 16–17, 27, 29 (responsorial psalm)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Augustine, *En. in Ps.* 88, s. I | 2, 4, 5, 15–17, 27, 28 | Latin (Migne via Wikisource) | v. 2: *veritas tua, os meum*; v. 4: the covenant is the new one, and God's oath is *promissionis … confirmatio*; v. 5: the seed is Christ and *nos omnes credentes in Christum*, the throne built in us; vv. 16–17: *Beatus populus sciens jubilationem* is the people that rejoices *non de te* but in God's grace and walks in the light of his face; s. I.27 quotes vv. 27–28 as its lemma and expounds only v. 28's *excelsum apud reges terrae*, which is not sung: the martyrs had not yet seen Christ *excelsum apud reges terrae*, and *jam ergo factus est Christus excelsus apud reges terrae*. It says nothing of v. 27's own words (*Pater meus es tu … susceptor salutis meae*); s. I.28 on v. 29: *ipse mediator testamenti … ipse haereditas testamenti* | Reading 1 (vv. 4–5, 16–17, 29); s. I.27 only as a comment on the omitted v. 28 |
| Augustine, *De civitate Dei* | 17.9 | English (Dods) | Quotes the oath and the later promises, vv. 27 and 29 among them: *all understood to be about the Lord Jesus Christ, under the name of David, on account of the form of a servant*, taken *from the virgin of the seed of David* | Reading 1 (vv. 4–5, 27, 29) |
| Bellarmine, *In Psalmos* | on 88:2, 4–5, 16–17, 27, 29 | English (O'Sullivan) | V. 2: *forever* goes with the mercies, not with the singing. Vv. 4–5: Nathan's promise; *all these things apply to Christ alone, who was to come from the family of David*; Gabriel announced the same. Vv. 16–17: the light of God's face is knowledge of his will and the gift of grace; *we are not to confide either in our own strength, or in our learning*. V. 27: David *never addresses God as his Father*, so the words are Christ's, as God, as man and as mortal. V. 29: the union of the Word with his humanity *will never be dissolved*, and his kingdom has no end | Readings 1 and 2 |
| Athanasius, *Expositiones in Psalmos* (printed under his name) | on Ps 88 | English (claude) | The psalm *prophesies the birth of Christ from the seed of David*; v. 16's blessed people are *those who have learned his mystery*, the Only-begotten's becoming man; v. 27: *the one made flesh calls the Father his God* (John 20:17) | Readings 1 and 3 |
| Cassiodorus, *Expositio Psalmorum* | on 88:5, 27–28, 29 | Latin | V. 5: *Dominus Christus, qui ex semine ipsius descenderet carnis origine*, his throne in the hearts of the saints; v. 27: the one who calls on the Father is shown to be the Son; on v. 28 (not sung) he compares Matthew 1:25's *primogenitum* and defends Mary's perpetual virginity | Reading 1, supporting |
| Theodoret (censured), Peter Lombard, Hugh | — | — | Held, not read. Theodoret could be used only structurally | — |

### 3.3 Acts 13:16–17, 22–25 (second reading)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| John Chrysostom, *Hom. in Acta* 29 | on 13:16–25 | English (claude edition) | Paul addresses the God-fearers without the slighting name *proselytes*; on vv. 22–23, *It is no small thing, this, that Christ is from David*; then John is brought in as witness, refusing the honour pressed on him | Reading 1 |
| Lapide, *In Acta* | 13:22, 23, 25 | English (claude) | v. 22: *all my will* means all God's precepts except the matter of Uriah, which David undid by penance; v. 23: *eduxit Israel* means raised up for Israel (Greek dative); v. 25: John's humility, paranymph and friend of the Bridegroom | Readings 1 and 2, supporting |
| Bede, *Expositio Actuum Apostolorum*, PL 92 cols. 937–996 | ch. 13 (PL 92 cols. 973–976) | Latin OCR | Comments on 13:2, 5, 6 (Barjesu), 9, 11, 14, 19, 21 (the forty years of Saul), 33, 34 and, after the sermon, 43, 47, 51 and 52; on 13:34 *sancta David fidelia* is so read: what God promised David he fulfils, Christ to be born of his stock. On 13:33 he refers Psalm 2:7 to the incarnation, not the resurrection. Nothing on vv. 22–25 | Negative result (section 6); v. 34 is outside the reading |
| Hugh of Saint-Cher | — | — | Held, not read | — |

### 3.4 Matthew 1:1–17 (longer form only)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Jerome, *In Matthaeum* I | 1:1–16 (liber 1.1, claude) and 1:17–25 (liber 1.2, PL 26 Latin and claude) | Latin and English | Why the genealogy is Joseph's though he is not the Lord's father: Scripture does not list women, and Joseph and Mary were *ex una tribu* | Reading 1 |
| John Chrysostom, *Hom. in Matth.* 2–4 | Hom. 2 (1:1), 3 (1:1–16), 4 (1:16–21) | English (claude) | Hom. 2: the genealogy is Joseph's so that we may learn who Mary was, since the law forbade marrying outside the tribe and Luke calls Mary of David's house. Hom. 3: Tamar and the other women are named because *he came … not to flee our disgraces but to take them away* and *is ashamed of nothing of ours*. Hom. 4: the three fourteens; v. 16's *husband of Mary* is corrected by *the birth … was thus* | Reading 1 |
| Augustine, *De consensu evangelistarum* II | 2.2–7 and 2.8–13 | English (claude) | Joseph is rightly called father, *far more closely joined to him … than if he had been adopted*; marriage can remain *by the preserved affection of the mind*; even without Mary's descent, Christ would be son of David by the principle that makes Joseph his father, and Paul says he is of David's seed according to the flesh. Matthew's forty generations signify the labour of this life under Christ the king | Reading 1 |
| Hilary, *In Matthaeum* 1 | on 1:1–25 | English (claude) | Matthew gives the royal descent and Luke the priestly; it *makes no difference* that Joseph's descent is given, *for the whole tribe is one and the same kindred* | Reading 1, supporting |
| Eusebius, *Quaestiones ad Stephanum* 1 | on 1:1–20 | English (claude) | Asks how Christ is David's son when the genealogy is Joseph's; answers that the law made a man marry within tribe and family, so Mary's descent is shown with Joseph's, and that the virgin birth was deliberately kept quiet in its own time (he cites Ignatius) | Readings 1 and 2, supporting |
| Ambrose, *Expositio in Lucam* III | 3.30 (Ruth); 3.1 and 3.17 (Joseph's line; Tamar) also read | English (claude) | Ruth the Moabite, shut out by the law, was counted among the Lord's ancestors: *in her went before the figure of all of us who have been gathered from the nations* | Reading 1 |
| Aquinas, *Catena aurea* on Matthew | units 1:1 (opening) and 1:16 | English (Oxford 1842) | A chain of the authors above and others | Read as a lead; not used |
| Lapide; Rabanus (container); Aquinas *Lectura* (container); Hugh | — | — | Held, not read | — |

### 3.5 Matthew 1:18–25 (both forms)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Jerome, *In Matthaeum* I | liber 1.2 (PL 26) | Latin | Why a betrothed virgin: Joseph's genealogy shows Mary's; she is not stoned; she has a comforter in Egypt; the birth is hidden from the devil. On v. 19: *hoc testimonium Mariae est, quod Joseph sciens illius castitatem, et admirans quod evenerat, celat silentio, cujus mysterium nesciebat*; the angel approves *justitiam silentii*; *fili David* shows Mary of David's stock; *Jesus Hebraico sermone Salvator dicitur*; *primogenitus* is the first-born, not one followed by brothers | Readings 1 and 2 |
| John Chrysostom, *Hom. in Matth.* 4 | on 1:18–21 | English (claude) | Joseph is brought in as witness; *righteous* means virtuous in everything; *here it was not even suspicion, since the swelling of the womb was convicting her*, yet he would neither keep her against the law nor expose her to death, and *already lives above the law*; the angel's *son of David* reminds him of the promise, and *do not fear* shows *that he was afraid lest he offend God by keeping her as an adulteress* | Reading 2 |
| John Chrysostom, *Hom. in Matth.* 5 | on 1:22–25 | English (claude) | Joseph would not keep her when he suspected wrong, nor cast her out when *freed from this suspicion*, but *keeps her and serves the whole dispensation*; *until* in v. 25 sets no limit; *Emmanuel* is the event given as a name | Reading 2 |
| Ambrose, *Expositio in Lucam* II | 2.1 and following | English (claude) | *The Lord preferred that some should doubt about his own origin rather than about his mother's chastity*; Joseph *saw pregnant the woman he had not known* and wished to put her away; as a just man he keeps clear of bloodshed and adultery, and is a witness to be honoured | Reading 2 |
| Hilary, *In Matthaeum* 1 | on 1:18–25 | English (claude) | *Being just, he did not wish the law to be applied against her*; he is taken as witness of the conception | Reading 2, supporting |
| Eusebius, *Quaestiones ad Stephanum* 1 | on 1:18–19 | English (claude) | Joseph learned from the Holy Spirit whose child it was; *struck with awe, he resolved to send her away secretly*, thinking the event too great for her to go on living with him; no righteous man would conceal a crime | Reading 2, supporting: the reverence view long before Bernard |
| Aquinas, *Catena aurea* on Matthew | units 1:19 and 1:24–25; 1:20–23 also read | English (Oxford 1842) | On 1:19 it sets the three views side by side (Chrysostom and Augustine: suspicion; Jerome and Rabanus: trust; a third, under Origen's name: awe). On 1:24, Remigius: *By Adam's disobedience we were ruined, by Joseph's obedience we all begin to be recalled to our former condition* | Reading 2, supporting; a chain, so a lead for the works it names |
| Bede, *Hom.* I.5, *In vigilia Nativitatis Domini* | on 1:18–25, PL 94 (optical lines 1791–2049) | Latin OCR | Titled for the Vigil of the Nativity. Joseph knew she had been touched by no man and had read in Isaiah that a virgin of David's house would conceive, so meant neither to expose her nor to marry her; then took her, to protect her name, and kept her chaste. *Jesus* is *Salvator*; *Christus* the anointed, whose anointing Christians share; Emmanuel shows both natures; *donec* and *primogenitus* against heretics who held that Joseph knew her after the birth, whom Bede does not name; the firstborn among many brethren | Readings 1 and 2 |
| Bernard, *Super Missus est* 2.13–15 | PL 183 cols. 67–69 | Latin | Mary was betrothed so that the mystery was hidden from the devil, the Virgin's chastity proved by her spouse and her name protected. On v. 19, Bernard gives *non meam, sed Patrum sententiam*: Joseph wished to put her away for the reason Peter said *Exi a me* and the centurion *non sum dignus*: he judged himself unworthy of her; secretly, lest he be forced *aut mentiri aut diffamare … innoxiam*. If anyone holds that he doubted, that doubt was needed, *quae divino meruit certificari oraculo* (2.15) | Reading 2 |
| Rupert of Deutz, *De divinis officiis* III.13 | PL 170 col. 70 | Latin (checked transcription, binding 83) | Quotes Matthew 1:20–21 (*quod enim ex ea natum est, de Spiritu sancto est, pariet autem filium*) as showing that the manna of the Introit was rained *per portam caeli … scilicet per Virginem* | Reading 3, supporting; section 3.11 |
| Schuster, *The Sacramentary* I, "Christmas Eve" | printed pp. 358–359 | English (uncorrected OCR) | His Gospel is Matthew 1:18–21. Joseph did not yet see into the mystery; *commentators* teach that he was convinced of Mary's purity and judged himself unworthy of her; the angel rewards his humility, and his first act of fatherly authority is to give the name Jesus | Reading 2, supporting (paraphrase only) |
| Guéranger, *The Liturgical Year*, Advent, "Dec. 24. Christmas Eve" | printed pp. 540–541 | English (uncorrected OCR) | His Gospel is Matthew 1:18–21. The Vigil is the right day for it because the angel gives the child the name Jesus, who will save his people from their sins | Reading 1, supporting (paraphrase only) |
| Lapide, Rabanus, Aquinas *Lectura* and Hugh, held, not read; Augustine, *Sermo* 51, registered as a remote artifact, could not be fetched (section 5) | — | — | — | — |

### 3.6 Entrance antiphon (Cf. Exodus 16:6–7)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Augustine, *Quaestiones in Heptateuchum* II | 2.60 (on Exodus 16:12) | Latin (CSEL 28.2) | Flesh in the evening and bread in the morning may signify *ille … qui traditus est propter delicta nostra et resurrexit propter iustificationem nostram*: at evening dead and buried, in the morning appearing to the disciples | Reading 3, contextual (v. 12 is not the antiphon's verse) |
| Rabanus Maurus, *In Exodum* II.6 | PL 108 | Latin | Repeats Augustine's question | Reading 3, supporting |
| Hilary, *Tractatus mysteriorum* I.38–39 | I.38–39 | English (claude) | Evening flesh is the desire of the world; the morning manna is testing, whether the people will be worthy of the true bread from heaven | Reading 3, supporting |
| Lapide, *In Exodum* | 16:6–7 | English (claude) | The glory is God's power and providence shown in the quails and the manna; murmuring against rulers is against God | Context |
| Gregory of Nyssa, *De vita Moysis* 2.367 | 2.367 | English (claude) | On the manna as food from above after Egypt's food fails; not on vv. 6–7 | Read; not used |
| Rupert of Deutz, *De divinis officiis* III.13 | PL 170 cols. 68–71 | Latin (checked transcription, binding 83) | The Introit *de Exodo parva mutatione sumptum est*, from Moses and Aaron's *Vespere scietis*; the manna given to Israel was a figure of the Word of God, who took flesh through the Virgin to feed us; then, of the antiphon itself: *hodie, id est in praesenti vita scimus et credimus quia de caelo descendit panis vivus*; *mane, id est in resurrectionis gloria, videbimus non solam humanam, sed gloriosam divinitatis ejus formam* | Readings 2 and 3, supporting; section 3.11 |
| Schuster, *The Sacramentary* I, "Christmas Eve" | printed p. 357 | English (uncorrected OCR) | The Introit repeats Moses' promise of manna; the manna typified the incarnate Word, true food of souls, who comes like rain from heaven because his virginal conception is the work of the Holy Spirit | Reading 3, supporting (paraphrase only) |

Rupert and Schuster are not alone in applying the antiphon's words to the Vigil.
Three more rows belong here:

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Bernard, *In vigilia Nativitatis Domini* s. III, *In illud: Hodie scietis quia veniet Dominus, et mane videbitis gloriam ejus* | PL 183 cols. 94–100, read whole | Latin (§§1–3 and the opening of §7 in checked transcription, bindings 116–117; the rest in OCR, with the words quoted checked against page images) | The words belong to their own place in Scripture, but *non incongrue illa Vigiliae Dominicae Nativitatis Ecclesia mater aptavit*; when the Church alters or alternates the words of Scripture, *fortior est illa compositio, quam positio prima verborum*. There are two days: one from Adam's fall to the world's end; one *in splendoribus sanctorum*, *cum inclaruerit illud serenissimum mane*. The knowledge is *scire quia veniet Dominus, etsi quando veniet, scire non possumus*; it works repentance, correction and care, and the soul *etsi timet a Judice, sperat a Salvatore*. Of the virgin birth: *cognovit et Joseph non minus testis, quam custos tantae virginitatis*; we believe *magis oraculo quam oculo* | Readings 2 and 3 |
| Bernard, the same series, ss. II, IV and V | II.6–8 (cols. 93–94), IV and V (cols. 100–109) | Latin (OCR; the words quoted checked against page images) | II.7: *Nuptiae paratae sunt, sed nondum plena domus*. IV: Christ received now in the left hand, awaited in the right; IV.7, *Emmanuel*, with us by the left, as Tamar's son Zara first put out only his hand. V.1, on the Vigil's responsory: *Erat nox in universo orbe ante veri luminis ortum, ante Christi nativitatem* | Reading 3 |
| Honorius, *Gemma animae* III.103; Sicard, *Mitrale* V.5 | PL 172 (optical lines 57541–57565); PL 213 (optical lines 15826–15919) | Latin (uncorrected OCR) | Honorius: *Hodie, id est in hac vita, scietis*, *mane, id est in futura vita*. Sicard, of the same words as the invitatory: from Exodus *parva mutatione*; the quails are Christ's flesh, the manna the Word; *mane* also because the Sun of justice has shone in the time of grace; the clause belongs *ex una parte* to the Nativity, *ex alia* to the resurrection, and its last gloss is Rupert's almost word for word | Readings 2 and 3, supporting; section 3.11 |

Bernard, Rupert and Honorius read *mane* as the day to come. Sicard gives both
that day and the Nativity. Schuster expounds the Introit's source of the
incarnation; Guéranger prints the Introit without a gloss. That the 1862 Missal
and the Hadrianum already give this Introit at the Vigil is owner findings 6–7.

### 3.7 Communion antiphon (Cf. Isaiah 40:5, ending with 52:10)

| Author and work | Locus read | Language | What it says | Use |
| --- | --- | --- | --- | --- |
| Jerome, *In Isaiam* XI | 40:3–5 (11.40.3) | Latin | Gives the Septuagint's *et videbit omnis caro salutare Dei*; the glory of the Lord and the salvation of God were seen when the Lord was baptized in the Jordan, and are still preached *in deserto gentilium*, that we may *gloriam Domini et salutare Dei videre mereamur* | Reading 3 |
| Cyril of Alexandria, *In Isaiam* III and V | 3.4.20 (on 40:4–5); 5.1.8 (on 52:10) | English (claude) | 40:5: the glory was seen when the only-begotten Word became man; 52:10: the holy arm is the Son, and the ends of the earth beheld the salvation from him through faith | Reading 3 |
| Rupert of Deutz, *De divinis officiis* III.13 | PL 170 cols. 70–71 | Latin (checked against the page image) | Joins the Communion to the Introit: *mane … videbimus … gloriosam divinitatis ejus formam, et ut in communione canimus, revelabitur* [printed *revelatibur*] *gloria Domini, et videbit omnis caro salutare Dei nostri*; the reference printed after it in PL 170 is *Isa.* XL | Reading 3, supporting; section 3.11 |
| Schuster, *The Sacramentary* I, "Christmas Eve" | printed p. 360 | English (uncorrected OCR) | In the Communion Isaiah announces for the last time in Advent the Messiah's approach: God will show his glory, and all mankind will look on the Saviour clothed in human flesh | Reading 3, supporting (paraphrase only) |
| Guéranger, *The Liturgical Year*, Advent, "Dec. 24. Christmas Eve" | printed p. 542 | English (uncorrected OCR) | At the Communion the Church rejoices to receive in the Eucharist him whose flesh purifies and nourishes ours, and is strengthened to wait a little longer for the hour of the crib | Context (paraphrase only) |
| Honorius, *Gemma animae* III.103 | PL 172 | Latin (uncorrected OCR) | The Communion is of the second coming of Christ | Reading 2, supporting |
| Jerome, *In Isaiam* XIV | 52:9–15 | English (claude) | The arm of the Lord is the Son; the ends of the earth saw his salvation when the apostles built the Church | Read; agrees with Cyril on 52:10; not used |
| Eusebius; Lapide; Aquinas; Hugh | — | — | Held, not read | — |

**Which text the ending follows.** The antiphon's
ending has two parts, and they have different grounds. *Salutare Dei nostri*,
with *nostri*, stands in Isaiah 52:10 (*videbunt omnes fines terrae salutare
Dei nostri*, Clementine) and in none of the other texts compared: Isaiah 40:5
in the Clementine and the *Nova Vulgata* ends *quod os Domini locutum est*;
the Septuagint reading Jerome gives for 40:5 is *et videbit omnis caro
salutare Dei*; Luke 3:6 (Clementine, read at Luke 3:4–6) is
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

No source of *Crastina die delebitur iniquitas terrae* was found (section 6).
The verse is treated as composed. Two commentators report the older rubric:
Guéranger (printed p. 540) prints the verse under *If the Vigil of Christmas
fall on a Sunday, the following is added*, and Schuster (printed p. 358) says
the alleluiatic verse is added on Sundays, and expounds it: the Saviour's birth
begins the expiation of sin and the redemption of mankind. Honorius says that
the Alleluia is not sung on vigils because of the fast, but is sung if this one
falls on a Sunday. These are reports of the older rubric; none is a source of
the verse. They agree with the finding aid's report in owner finding 8.

### 3.9 Orations, Prefaces, *Communicantes*, blessing

The early seats of the Collect, the Prayer over the Offerings, the Prayer after
Communion and one phrase of Preface III are owner finding 5; the Hadrianum's
chant incipits are finding 6. Four authors speak to the Collect: Honorius cites
its petition beside the Entrance antiphon, as spoken of the present life and the
life to come; Schuster and Guéranger expound its two comings (section 3.11);
Bernard does not name the prayer but gives the same pair, the Judge feared and
the Saviour hoped in, when he expounds the antiphon (s. III.5).

Gregory the Great, *Hom. in Evangelia* 38.3 (Latin), and Augustine, *In
epistulam Iohannis* tr. 1 (Latin), were read as analogues for Reading 3: Gregory
says the Father made the marriage feast for his Son *quando hunc in utero
Virginis humanae naturae conjunxit*, and *uterus autem genitricis Virginis hujus
sponsi thalamus fuit*; Augustine, on Psalm 18:6, says *illius sponsi thalamus
fuit uterus Virginis … sponsus Verbum et sponsa caro*, and cites Isaiah 61:10.
Neither comments on Isaiah 62:5. Leo the Great, *Sermo* 26.2 (English), on the
yearly feast: *the birthday of the Head is the birthday of the body*, and the
day renews for us the childhood of Jesus. It is an analogue for the Prayer after
Communion's *recensita nativitate*; Leo comments on no prayer of this Mass.

### 3.10 The formulary as a whole

No author read comments on this Mass as a whole. Bede's homily is titled for the
Vigil and Bernard's six Vigil sermons were preached for it. The liturgical
commentators of section 3.11 expound the Vigil Mass as their books gave it. The
joins that authors do make between elements of this Mass are listed in
`interpretations.md`, *Author interpretation and editor synthesis*; every other
join is the editor's.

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

**Honorius and Sicard.** Honorius (*Gemma animae* III.103, *De vigilia
Nativitatis Domini*) names the Introit *Hodie scietis*, cites the Collect's
petition, and has two lessons, *una a propheta, altera ab Apostolo*, a Gradual, a
Gospel and Offertory of the approaching birth, and the Communion *Revelabitur*. He
identifies neither lesson by its words. Sicard (*Mitrale* V.5) expounds *Hodie
scietis* as the invitatory of the Vigil's night Office, not as the Introit; his
gloss is used for the words the antiphon shares with it. His section on the Mass
was read to optical line 15960 and gives nothing further on a shared element.

**Bernard** is not a liturgical commentator in this sense. His Vigil sermons are
preaching on the texts of the Office and Mass of the day, and he counts as a
reading's author on the antiphon.

Use. Each is cited only for an element this Mass shares: the two antiphons,
the Collect, the Alleluia verse's text, and Matthew 1:18–21, which both Gospel
forms contain. Rupert's join of the Introit to Matthew 1:20–21 is documented
reception, because his Mass set those verses beside the Introit and both forms
of this Mass's Gospel read them; his join of the Introit to Romans 1 is not
used. Schuster's and Guéranger's comments on their Epistle, Gradual, Offertory,
Secret and *respirare* are not used. None of these commentators is one of the
two authors a reading requires (section 1). The English of Schuster and Guéranger
was read in uncorrected optical text and is paraphrased, never quoted. Rupert's
chapter is now held in a checked transcription (binding 83), made from the page
images of bindings 86–88; his Migne printing has the misprint *revelatibur*.

## 4. Corpora not opened

- Works not held (from `discover`): Albert the Great on Isaiah, Psalms and
  Matthew; Denis the Carthusian; Nicholas of Lyra; Theophylact on Acts and
  Matthew; Paschasius Radbertus on Matthew; Jerome's *Commentarioli* and
  *Tractatus in Psalmos*; Theodoret on Isaiah; Cyril's *Glaphyra*; Origen's
  homilies on Exodus; Isidore; Rupert's *De Trinitate*; Ephrem; the *Glossa
  ordinaria*. Lyra and the Gloss on Isaiah 62:5 are known here only through
  Lapide.
- Held but not read: listed in each matrix above. Bernard's Vigil sermons I and
  VI were not read, and II only at §§6–8.
- The *Graduale Romanum*, early antiphoners and the Roman *ordines*.

## 5. Retrievals

On 16 December 2026 the v22 run fetched the PL 92 optical text
(`artifact.jacques-paul-migne.patrologia-latina-volume-92.paris-1862.ia-djvu-ocr-patrologiaecurs54unkngoog`,
remote; 3,621,219 bytes, SHA-256
`ff03cc37f159b4582123b617538de2586f8d4631df8199589f71afbc3968351e`, matching the
registration) and read Bede's *Expositio* on Acts 13 there (cols. 973–976); it
also fetched the 2026 calendar, the 1981 *Ordo* and three PL 170 page images,
all matched or registered (bindings 2, 81 and 86–88).

On 23 December 2026 this stage fetched, into ignored scratch space:

| Source | Result |
| --- | --- |
| Aquinas, *Super Isaiam*, chapters 50–66, Corpus Thomisticum, `https://www.corpusthomisticum.org/cis50.html` | HTTP 200, 151,512 bytes, SHA-256 `5300798b1f6652de2630e6e2fdab15d9b3b64ead517c44bf12b4c02163494f3a`, matching the registered artifact. Read at chapter 62 |
| PL 183 page images of Bernard's Vigil sermons, Internet Archive item `patrologiaecursu0183mign` (the scan behind the registered optical text), leaves n52 (cols. 93–94), n53 (95–96), n55 (99–100), n57 (103–104) and n58 (105–106) | HTTP 200. SHA-256: n52 `36de5bf44896c9b40fae6fefccb7fbe55b931d7d9395c705c7f1828764bcfdac` (1,215,289 bytes); n53 `7918c27c44e21b503fa059cea1ef460b2bf7e84dfb4f4158c5113aaf5671c571` (1,216,826); n55 `c6ec927a1922a3c2cd36652ef6bdd242bcba07ce665cd7444d710d62dfcb2dcd` (1,149,083); n57 `62dc3121f70a2d49bd09a16b17d82eb77c10a79ca1e1b3bab7c8a05b65318e4b` (1,240,716); n58 `2b790d9da054dc16e52b02d2ac53d3c1a8a037c8061d62cde9f8eb755503da3e` (1,244,275). Every phrase of the Vigil sermons quoted in this leaf was read on them. Registered since; bindings 120, 121 and 123–125 |
| USCCB readings page for the Vigil, `https://bible.usccb.org/bible/readings/122526-Vigil.cfm` | HTTP 200, 62,067 bytes, SHA-256 `2d8ad1f53edebf98bfbfd86e2a34d33e6e17a4b4f44186d30230d4de5e7d771b`: the same bytes `context.md` read on this date, not the registered state of 16 December |
| USCCB proclamation page, Internet Archive capture of 16 December 2019 | HTTP 200, 47,766 bytes, SHA-256 `0b92d99231c52634d8144344987ef7e60b94c1f8f22d9f75250aa44a2d457328`, the bytes `context.md` read. Registered since; binding 126 |
| Augustine, *Sermo* 51 (`https://www.augustinus.it/latino/discorsi/discorso_063_testo.htm`), registered as a remote artifact | Refused (status 999, a 4,572-byte refusal page). Not read and not used |

The source-registration stage fetched, the same day:

| Source | Result |
| --- | --- |
| The five PL 183 leaves and the 2019 proclamation capture above | The same bytes as research received |
| PL 183 leaf n54 (cols. 97–98), the same item | HTTP 200, 1,237,371 bytes, SHA-256 `9be4c4c08ba75286ad8715038c5d01d63783a77c243138f9281d9e4a93dfc98b`. Registered; binding 122 |
| PL 170 leaves n39–n41 | The registered bytes (bindings 86–88) |
| *St. Bernard's Sermons for the Seasons* I (Dublin, 1921), facsimile PDF | The registered bytes. Its Third Sermon for Christmas Eve was read at pp. 328–332 and 336–337 |

## 6. Negative results

- `formulary --mass nativity`: 40 loci compared, no work listed.
- **Acts 13:22's conflation.** None of the three commentators read on the verse
  (Bede's *Expositio*, Chrysostom Hom. 29, Lapide) remarks that v. 22 joins Psalm
  88:21 and 1 Samuel 13:14. Bede's *Expositio* passes from v. 21 to v. 33. The
  observation in `propers/verified.md` finding 3 is the editor's; Bede's
  *Retractatio* on Acts was not searched.
- **The Builder of Isaiah 62:5a.** None of the authors read on the verse (Jerome,
  Cyril, Eusebius, Aquinas, Lapide) reads or mentions *Builder* there.
- **The Alleluia verse.** No citation in the 1981 *Ordo* or on the readings page
  (context resolution), or in the 1862 Missal (owner finding 8). A literal search
  of the tracked repository for *Crastina die delebitur* found, outside this leaf,
  its owner and other providers' publications (not opened), only Missal witnesses
  and finding aids: the 1862 transcription, the Tours 1922 Missal's Vigil
  Alleluia, the propers search indexes, the three calendar files and the
  translations inventory. Antiphoners and the Office were not searched.
- **The antiphon's *Hodie* among exegetes of Exodus.** Of the authors read on
  Exodus 16 itself (section 3.6: Augustine, Rabanus, Hilary, Lapide, Gregory of
  Nyssa), none glosses the antiphon or applies Exodus 16:6–7 to the Vigil. This
  is a result of those loci only.
- **Joins.** No witness read joins the psalm to Isaiah 62 or to Acts 13, Acts 13
  to Matthew 1, or any oration to a reading of this Mass. Two joins the earlier
  record denied are attested: Isaiah 62:5 with Mary and Joseph (Aquinas; Lyra and
  the Gloss as Lapide reports them), and the unsung Psalm 88:28 with Matthew 1:25
  (Cassiodorus).

## 7. Disagreements

- **Matthew 1:19, what Joseph knew.** Chrysostom: he thought her at fault and was
  freed from the suspicion; his justice was a mercy above the law. Ambrose speaks
  of a man who saw pregnant one he had not known, and Augustine, as the *Catena*
  gives him, also of a suspected fault. Jerome: he knew her chastity and kept
  silent about a mystery he did not understand. Bede (and Rabanus in the
  *Catena*): he knew she was untouched and had read the prophecy. Eusebius: the
  Holy Spirit had shown him, and he withdrew in awe; Bernard gives the same as
  *Patrum sententia*, and answers those who think he doubted (2.15). The question
  is the consequential difficulty of Reading 2. The earlier record said that every
  author has the angel confirm Joseph and not correct him; Chrysostom contradicts
  that, and the claim is withdrawn.
- **Matthew 1:1–16, whose genealogy.** Jerome, Chrysostom, Hilary and Eusebius:
  Joseph's, and Mary's with it, because she was of the same tribe. Augustine:
  Joseph's, because he is truly father by marriage, and Mary also of David's
  blood. Reading 1 states both grounds.
- **Psalm 88 (89):27, who speaks.** Bellarmine, Athanasius, Cassiodorus and
  *City of God* 17.9 give the verse to Christ; Bellarmine allows David as his
  figure. Augustine's *Enarratio* s. I.27 quotes the verse and passes over it.
- **Isaiah 62:1–2, persons or things.** The Clementine has persons and Jerome
  expounds them of Christ; the Hebrew, the *Nova Vulgata* and the United States
  text have abstracts, and the Septuagint *righteousness* and *salvation*, which
  Jerome also gives and Cyril expounds of Christ the light. Both arrive at Christ,
  by different words.
- **Isaiah 62:5, who marries Zion.** The Clementine's *habitabunt in te filii
  tui*; the Septuagint's *so will your sons dwell* (Cyril and Eusebius: the
  apostles); the *Nova Vulgata*'s *ducent te filii tui*; the United States text's
  Builder. Jerome, Cyril, Eusebius and Aquinas all make the bridegroom of v. 5b
  Christ or the Word, and that half is the same in every text.
- **The Communion antiphon's ending.** Not a disagreement among witnesses, and
  resolved as far as the words go (section 3.7): *Dei nostri* is 52:10's alone,
  while *videbit omnis caro salutare* has the shape of the Septuagint's 40:5 as
  Luke 3:6 cites it. Who first joined them is not shown.
- ***Mane* in the Entrance antiphon.** Bernard, Rupert and Honorius: the day to
  come. Sicard: the Nativity in one part, the resurrection in the other.

## 8. Chronology

`research/chronology-inputs.toml` lists the appointed passages in inventory
order, with the Gospel's two forms keyed separately, `gospel-long` (Matthew
1:1–25) and `gospel-short` (Matthew 1:18–25). The v22 run's chronology rested on
an event, the angel appearing to Joseph, that the shared corpus no longer has.
This stage rebuilt `chronology.toml`, `chronology-annotations.tex` and
`chronology-table.tex` from the present corpus with the `orientation-v4`
presentation; both `--check` runs report them current. This stage changed no
file of the corpus. The corpus binds Matthew 1:25, with Luke 2:1–20, to the
Nativity, and leaves Matthew 1:18–24 undated.

The rows name each appointed passage and each form of the Gospel, and every
appointed verse, the response v. 2a and Isaiah 52:10 among them, falls in one.
The studies should carry these limits in their own words:

- **Psalm 89.** The record dates the psalm's setting by the fall of Jerusalem
  (586, 587 or 588 BC by the cited authorities; A.M. 3416 in Haydock) because the
  setting rests on the lament (vv. 39–52), which is not sung, and it says that
  the occasion is unknown.
- **Matthew 1:1–24.** The rows for the genealogy (1:1–15, 1:16, 1:17), the dream
  (1:18–21), the prophecy (1:22–23) and Joseph's obedience (1:24) name their
  subject and print "Date unresolved". No date should be supplied for them. The
  two rows the v22 record reported as bare now have subjects.
- **Matthew 1:25.** Only this verse carries the Nativity's proposed dates, about
  7–3 BC, marked as disputed.
- **Isaiah.** The rows for 40:5, 52:10 and 62:1–5 give the traditional
  attribution to Isaiah's ministry (about 740–701 BC), not the date of an event
  the verses narrate.

## 9. Rights

Scripture is quoted from the Clementine Vulgate and the Douay–Rheims
(Challoner), both public domain, and the *Nova Vulgata* by locus and short
phrase. The Missal's Latin and the approved English are treated as protected
(owner, *Rights*). The v22 record gave several antiphon, Alleluia and Preface
phrases in English close to the approved text; they now stand in Latin or in the
editor's own description. Antiphons and the Alleluia verse may be given in Latin from
the 1862 Missal (owner finding 7); the Prayer over the Offerings from Feltoe
(owner finding 5 b). The Collect and Prayer after Communion appear in this
leaf by incipit and short phrase only. Patristic Latin is public domain; the
English of Chrysostom, Cyril, Ambrose, Athanasius, Eusebius, Augustine's *De
consensu*, Hilary, Lapide and Gregory of Nyssa is the library's own (claude
editions) and is quoted from them. *City of God* (Dods, 1871), Bellarmine
(O'Sullivan), the Oxford *Catena* (1842) and Leo (1895) are quoted from the
registered public-domain translations. Aquinas's Latin on Isaiah comes from a
restricted transcription and is quoted in short phrases only. Gregory the
Great's Wikisource text is recorded as licensed; two short phrases are quoted.

## 10. Unresolved leads

- Lapide, Rabanus and Aquinas's *Lectura* on Matthew 1; Augustine, *Sermo* 51, on
  the two genealogies and Joseph's fatherhood; Bernard's Vigil sermons I and VI.
- Which Fathers Bernard means by *Patrum sententia*; Eusebius is one witness.
- Lyra and the *Glossa* on Isaiah 62:5, now known only through Lapide.
- The source of the Alleluia verse (antiphoners, the Office of the Vigil).
- The *Graduale Romanum* text of the antiphons, and whether the Communion's
  ending is older than 1862.
- The blessing's *noctem (diem)*: no rubric read decides it.
- Vigil sermon III.4–6 and 8–10, with the passage on Joseph (III.10), has a published
  public-domain English in the 1921 volume, not yet transcribed. The library's
  bilingual *Sermones de tempore* also holds the sermon in Spanish.

## 11. Source registration

The v22 run registered the readings page of 16 December and the *Nova Vulgata*
states of Matthew, Acts and Exodus (bindings 76–79), matched the Code of Canon
Law page to an existing record (80), and registered the three PL 170 page images
(86–88). Research left two groups to the source-registration stage, which
registered both: the PL 183 page images (120, 121 and 123–125), with leaf n54
(122) added, and the 2019 capture of the USCCB proclamation page (126), which
`context.md` read for the proclamation's directions. No argument of this record
rests on that page. Every source read for this run now has a record,
apart from the rechecks named next.

The present state of the readings page (section 5) and the second state of
General Instruction chapter II named in `context.md` are rechecks of sources
already bound; they changed no reading, and no new record was made.

## 12. Checked witnesses and their Catena dispositions

`source-dispositions.toml` gives each of the 126 bindings one row.

| Disposition | Rows | Bindings |
| --- | --- | --- |
| not-commentary | 45 | 1–35, 76–82, 89 and 126 (official controls, Bibles, sacramentaries and Missals); 112 (Leo, *Sermo* 26.2, which expounds no verse) |
| admitted | 67 | 36–72 and 91–111: passage records read whole, each verified and already carrying a Catena edge. 75, 83 and 116–119: passages and edges made at source registration. 86, 120 and 122: the page images those transcriptions derive from |
| deferred | 14 | 73, 74, 84, 85, 90 and 113–115, below; and the page images 87, 88, 121 and 123–125 |

| Witness | Candidate extent | Still needed |
| --- | --- | --- |
| Bede, *Hom.* I.5, *In vigilia Nativitatis Domini* (73) | Matthew 1:18–25 | a checked transcription of the PL 94 OCR; a passage record |
| Bede, *Expositio Actuum*, ch. 13, PL 92 (74) | Acts 13:33–34 | a tracked text controller (the PL 92 OCR is remote); a checked transcription; a passage record |
| Schuster, *The Sacramentary* I, Christmas Eve (84) | Exodus 16:4–7; Matthew 1:18–21; Isaiah 40:5 | a checked transcription; a passage record |
| Guéranger, *The Liturgical Year*, Christmas Eve Mass (85) | Matthew 1:18–21 | a checked transcription; a passage record |
| Aquinas, *Super Isaiam* 62 (90) | Isaiah 62:1–5 | a tracked text controller (the artifact is restricted); a passage record |
| Bernard, *In vigilia Nativitatis*, beyond bindings 116–119: s. III.4–6 and 8–10, with II.6–8, IV and V (113) | Exodus 16:6–7 | a checked transcription; a passage record |
| Honorius, *Gemma animae* III.103 (114) | Exodus 16:6–7; Isaiah 40:5 | a checked transcription; a passage record |
| Sicard, *Mitrale* V.5 (115) | Exodus 16:6–7 | a checked transcription; a passage record |

The page images are remote and cannot carry a passage. Those of leaves n40 and n41
of PL 170 (87, 88) and n53 of PL 183 (121) need nothing further, since the text
checked on them is admitted. Those of leaves n55, n57 and n58 (123–125) control
words quoted from the part of Bernard still deferred.

The six passages made at source registration carry these edges: Bernard III.1–3,
Exodus 16:6–7, and III.7, Exodus 16:7, each in Latin and in English; Rupert
III.13, Exodus 16:4–7, with Exodus 16:20 and 24, Numbers 11:9, Psalm 23:1–2 and 7,
Psalm 79:2, Isaiah 40:5 and Matthew 1:20–21; Gregory 38.3, Matthew 22:2–4.

Two admitted rows rest on edges that are the library's, not this leaf's:
Bernard, *Super Missus est* 2.13 is anchored to Luke 1:27 with Matthew 1:19, and
Rabanus, *In Exodum* II.6 to the whole numbered unit, although the selection the
record holds is the two-line remark on Exodus 16:12. Augustine's *Quaestiones*
2.60, Rabanus II.6, Augustine's tractate 1 on 1 John and Gregory's homily 38 are
analogues: none expounds the verse this study joins it to. Augustine's s. I.27
(binding 48) stays admitted on the library's edge to Psalm 88:27–28, the
printing's lemma; its comment is on v. 28, and this leaf uses it only so. The
two *Catena* rows (104, 105) are admitted for Aquinas's selection, not as proof
of the works he excerpts.

## 13. What this stage changed

| Matter | Change |
| --- | --- |
| Binding 76 | Repinned to the registered record's present fingerprint |
| Binding 72 | Moved from the volume artifact to the passage record that now holds Augustine's s. I.16–17 |
| Binding 74 | The verses Bede comments on in Acts 13 listed in full; the work now has its own record |
| Bindings 89–115 | Added: the altar book context resolution read, and the witnesses of section 3 marked by their loci |
| Reading 2 | The claim that every author has the angel confirm Joseph withdrawn; Ambrose, Chrysostom Hom. 5, Eusebius and Bernard 2.15 and Vigil s. III added |
| Reading 3 | Isaiah 62:5 tested against the Builder of the United States text; Aquinas and Bernard added; Sicard's double sense of *mane* recorded |
| Reading 1 | Authors found for the sung v. 27; Jerome's *de tua stirpe* limited to the study text |
| Joins | Two negative statements replaced by the attested joins (section 6) |
| Chronology | Rebuilt from the present corpus (section 8) |
| English near the approved text | Removed (section 9) |

## 14. What source registration changed

| Matter | Change |
| --- | --- |
| Bindings 75 and 83 | Moved from whole-text artifacts to the new passages: Gregory 38.3 and Rupert III.13 |
| Bindings 86–88 and 113 | Contexts restated; no source changed |
| Bindings 116–126 | Added: Bernard's Vigil sermon III.1–3 and the opening of III.7, in Latin and in English; six PL 183 page images; the 2019 proclamation page |
| The English of Bernard | Research treated the sermon as held in Latin only. The 1921 Mount Melleray translation, already in the library, prints it in English in the public domain |
| Rupert | A catalogue search found no English translation of *De divinis officiis*; the library's record of absent translations says so |
| Readings | None changed |
