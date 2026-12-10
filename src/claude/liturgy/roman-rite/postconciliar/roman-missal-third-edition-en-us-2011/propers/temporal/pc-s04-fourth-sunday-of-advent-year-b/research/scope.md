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

Revised on 8 December 2026 by the research stage (iteration 0) of the revision
run `03c1de71eac2736a` (`proper-study` v21), done by a Claude Code harness
subagent (model `claude-opus-5-5`, provider `claude`). That stage read
`research/context.md` again whole, repaired the standing research findings
RES-012, RES-013 and RES-014, settled Preface II's *sustinuit* (STU-013),
checked the Haydock chronology locator, re-ran the finding aids, and searched
the held commentators the first run had not opened. What it changed is marked
*Revision of 8 December 2026* in the sections below and summarised in
section 11. The research stage's iteration 1 of the same run, done by a
Claude Code harness subagent (model `claude-opus-5-5`, provider `claude`),
repaired RES-015 (Amalarius's censure and role) and cleared the advisory
RES-016 (the Romans doxology's attribution); section 11 records it.

Revised on 9 December 2026 by the research stage (iteration 0) of the second
revision run `de812c4c88951050` (`proper-study` v21), done by a Claude Code
harness subagent (model `claude-opus-5-5`, provider `claude`). It repaired
RES-017 and RES-018, brought the Preface records into line with the shared
owner's revised summary, recorded Alphonsus Liguori's new standing row and the
numbering of Bede's homily, and read two passages the uncapped discover
listed. What it changed is marked *Revision of 9 December 2026* below and
summarised at the end of section 11.

Revised on 10 December 2026 by the research stage (iteration 0) of the third
revision run `5b57cb77a7471c9a` (`proper-study` v21), done by a Claude Code
harness subagent (model `claude-opus-5-5`, provider `claude`). It repaired
RES-019 and RES-020, brought the records into line with the Solemn Blessing's
Latin and the shared owner's corrected rows, named the secondary page that
reports the critical number of Bede's homily, completed the Honorius binding's
context, and read the commentaries on the appointed passages that the library
had gained since the second revision. What it changed is marked *Revision of
10 December 2026* below and summarised at the end of section 11.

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
- **Revision of 8 December 2026.** `research/context.md`, as resolve-context
  left it for this run, was read whole again; its handoff (STU-013, RES-012 to
  RES-014, the Haydock locator, the bindings' `loci` keys and the provenance
  headers) is answered in this file and in `interpretations.md`. Discover was
  run again uncapped (`--max-results 100000`) for the same eight passages and
  `formulary --calendar postconciliar --mass advent-4` again compared forty loci
  and listed none. The 2002 Missal was fetched again and read at pp. 311–312
  (Preface II) and p. 97 (section 5).
- **Revision of 9 December 2026.** `research/context.md`, as resolve-context
  left it for this run, was read whole. Discover was run again uncapped for the
  same eight passages and `formulary` again compared forty loci and listed
  none. Besides the witnesses already recorded, discover lists verified
  passages on other texts that cite an appointed verse; two on Luke 1:34 were
  read (section 3.5) and the rest are in section 4. Read again for the
  findings: Bernard, *Missus est* 2.11, 4.3 and 4.4, and the fifty-four held
  passages of the four homilies searched; Ambrose II.15 and II.18; Bede,
  *In Lucam* on 1:34 (the registered remote text, fetched again, section 5)
  and his homily on 1:34 (PL 94 OCR, lines 748–758); Rupert III.6 (PL 170 OCR,
  lines 4220–4234); Honorius's Annunciation sermon, whole, and Peter of
  Celle's Sermo VI to line 47255, which source registration found is not its
  end (it runs to line 47391; read whole there, sections 3.7, 3.8 and 11);
  Chrysostom's Homily 27 passage
  record, for its extent (it ends before the lemma on Romans 15:1).
- **Revision of 10 December 2026.** `research/context.md`, as resolve-context
  left it for this run, was read whole. It was written before the shared
  owner's correction of the same morning (`719ea2559f`) and still said that
  the owner's blessing row gave *sollicitos*; those statements were corrected
  there from the owner as it now stands. The 2002 Missal was fetched again
  (SHA-256 and size as registered) and read in its text layer at p. 97 (the
  Prayer after Communion) and p. 370 (the blessing; section 3.9). Discover was
  run again uncapped for the same eight passages, and `formulary` again
  compared forty loci and listed none. Discover now lists many held passages
  the second revision could not see, because the library gained them between
  that stage and this one; they were compared with the library's fragment
  edges as they stood when the second revision's records were written. The
  new units for the appointed passages are: Cornelius a Lapide on 2 Kings
  (2 Samuel) 7 and on Isaiah 7 and 45; Cyril of Alexandria, John Chrysostom,
  Eusebius and Hesychius on Isaiah 7 or 45; Ambrose's *Apologia David altera*
  23, 30 and 39; and, for Psalm 88, Theodoret, Origen's *Selecta*, Didymus,
  Eusebius, Hesychius, Gregory of Nyssa's *In inscriptiones*, Hilary's
  *Instructio Psalmorum* and Athanasius. New passage records of texts already
  read here are Jerome on Isaiah 7:14 and 45:8 (PL 24), Origen's second
  homily on Isaiah and Athanasius on Psalm 88; they were not reread. Read
  whole: Cyril on 7:13–16 and 45:7–10, Chrysostom on 7:11–16, Lapide on
  2 Kings 7:12–16, on Isaiah 45:8 and the synopsis of Isaiah 7, and the
  *Apologia* 23 and 30 (sections 3.1, 3.6 and 3.7). The rest are leads, with
  reasons in those sections. Besides, Alphonsus's Christmas-cycle volume had
  seven units reviewed for the Catena on 10 December 2026
  (`src/sources/commentary/held-passage-review.yaml`): the editor's notice,
  the contents, the chaplet, and four records joining the openings of the
  Advent and Novena meditations. None is Discourse III, which this leaf binds
  (binding 117), and none takes an appointed passage as its Scripture, by the
  epigraphs that review lists. The page of Thoughts from the Early Church that
  reports Bede's critical number was read in an archived capture (section 10).
- **Form read.** Latin is quoted only where a Latin text was read: Augustine
  on the Psalm, Ambrose and Bede on Luke, Bernard, Jerome, Aquinas, Rupert,
  Durandus, Cassiodorus, Origen in Jerome's Latin, Lapide on Romans, the
  sacramentaries and Missals; and, in the revision, Peter Chrysologus, Bede's
  homily on this Gospel, Augustine's *Quaestiones evangeliorum*, Sicard,
  Amalarius, Honorius, Beleth and Peter of Celle in Migne's Latin. Athanasius
  on Psalm 88 was read in Migne's Greek. Alphonsus (Grimm) was read in
  English. Augustine's *City of God* (Dods), Irenaeus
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
(anathemas against propositions drawn from *De principiis*). **Amalarius of
Metz**: a synod held at Kiersy (Quierzy), 838, for his opinion concerning the
signification of the parts of the divided Host at Mass. Under the
three-document profile all three supply structural and contextual evidence
only. Theodoret is used for the doxology's placement after 14:23. Nothing of
Origen's, including the Catena scholia under his name, supports a reading.
Amalarius is used only for the context that *Rorate* was sung as the Advent
Vespers versicle; his reading of the versicle is not the censured point, but
it supports no reading, sense or contribution (revision of 8 December 2026,
research iteration 1, RES-015).

### 3.1 First reading — 2 Samuel 7:1–5, 8b–12, 14a, 16

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Augustine | *De civ. Dei* 17.8, Dods, English (passage) | The promise is not fulfilled in Solomon, whose house fell to idolatry, but in Christ alone; Solomon its shadow; the house of men, not of wood and stone | carrier, Reading 1 |
| Augustine | *De civ. Dei* 17.9, passage; 17.10–12 in the artifact | Psalm 89 of Christ under David's name; 2 Sam 7:14b of his body (Acts 9:4); Solomon's kingdom overthrown and the true Christ delayed; the house of God made of men | carrier, Reading 1 |
| Irenaeus | *Adv. haer.* III.21.5, 9, ANF, artifact | The fruit of David's belly fulfilled in the virgin birth; Jechoniah's line cut off (Jeremiah 22:30) | carrier, Reading 1 |
| Lapide | On Hebrews 1:5, modern English rendering (passage) | 2 Sam 7:14 literally of Solomon (1 Kings 5:3; 1 Chronicles 22:10), allegorically of Christ, which the Spirit intended more; against Lactantius and Rupert (literal of Christ) and Lyra, Burgos and Abulensis (literal of both) | support, Reading 1; dispute (section 7) |
| Bede | *In Regum librum XXX quaestiones*, Giles VIII | None of the thirty questions treats 2 Samuel 7 | negative |
| Lapide | *Commentarius in II Regum* 7:12–16, lapide.org Latin (verified passages, bindings 135–138) | Revision of 10 December 2026: held since the second revision, and read. On v. 14 he lists four opinions (some words literally of Christ and some of Solomon, Theodoret and Procopius; all literally of Christ, Angelomus and the *Glossa*; literally of both, Lyra and Abulensis; literally of Solomon and allegorically of Christ, the Hebrews and many Latins) and holds the last *verior*, from 1 Chronicles 28:6 and the temple Solomon built; yet the allegorical sense is the stronger (*potiore sensu*), some words fit Solomon *tenuiter et inchoate* and Christ *plene et perfecte*, and *de fide ergo est hunc locum intelligi de Christo* (Hebrews 1:5). On v. 13 Solomon's throne was everlasting only *respective*, while Israel's kingdom lasted, Christ's *absolute*; on vv. 15–16 the chastisement is said of Christ's members, not his person. Agrees with his Hebrews 1:5 exposition above | support, Reading 1; dispute (section 7) |
| Ambrose (attributed) | *Apologia David altera* 23, Schenkl, CSEL 32.2, Latin (verified passage, binding 141) | Revision of 10 December 2026: on *excitabo semen tuum post te*, the temple promised is not bodily or material but the holy Church, founded by heavenly power; Solomon, who fell and whose temple burned, was not the Son of God | read; agrees with Augustine 17.8 and 17.12; not used. Its attribution is not examined here |
| Theodoret | *Quaestiones in Regna* II, q. 21, modern English (held passage) | Revision of 8 December 2026: discover lists this held passage on 2 Samuel 7:3–27, which the first run's record wrongly called not registered. Not read for interpretation: Theodoret is censured and supplies structural evidence only, and Reading 1 raises no structural question about 2 Samuel 7 | not used; censured |
| Hugh of Saint-Cher; Denis; Isidore; Lyra; Rabanus; Angelomus; the *Glossa* | — | Restricted (Hugh) or not registered (discover) | lead |

### 3.2 Responsorial psalm — Psalm 89 (88):2–3, 4–5, 27, 29

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Augustine | *En. in Ps.* 88, s. I.2–6, 27–29; s. II.2–3, 6–7, Latin (artifact; s. I.3 passage also, and Coxe's English of it) | His psalter reads *Misericordias tuas, Domine*. *Loquor, sed tua loquor*; mercy built; the covenant the new; the seed Christ and his members, *sedet … in nobis*, and in the generation to come, at the resurrection of the dead, *in aeternum Christus regnabit in sanctis suis* (s. I.5); Christ mediator, signatory, surety and witness of the covenant, and its inheritance and co-heir (*ipse haereditas testamenti, ipse cohaeres testamenti*, s. I.28); the sons chastised; God destroyed the earthly kingdom so that one would seek another; *distulisti, non abstulisti* | carrier, Reading 1 |
| Cassiodorus | *Expositio* on Ps 88, sectiones 6–10, 31–34, 43, Latin (monumenta.ch, registered, section 5) | His psalter also reads *Misericordias tuas, Domine*; *electis* are those who believe; the promise *tota pertinet ad Dominum Salvatorem*; the throne made in the saints' hearts; on the lament, two ways of reading, preferring (*sive magis*) the one he credits to Augustine | support, Reading 1 |
| Bellarmine | Explanations 1–3, 26, 28, O'Sullivan's English (passages) | Mercies that endure for ever (Isa 55:3); mercy built as an immovable edifice, its foundations in heaven, so that the promise cannot fail; the covenant of 2 Kings 7 applies to Christ alone, with Luke 1:32–33; David never calls God Father; the kingdom ended under Jechonias | support, Reading 1 |
| Eusebius | Catena in Lucam, scholium 033-2, Houghton's English (passage) | On Luke 1:32: the throne announced to David, not yet given; cites Ps 88:4–5 and 36–38 | support, Reading 1 |
| Athanasius | *Expositiones in Psalmos*, Ps 88, PG 27, Greek (registered remote OCR, fetched 2026-12-08, hash matched) | Revision: the psalm foretells Christ's birth from David's seed, his kingdom and his saving passion; "of understanding" because a spiritual mind is needed for his mysteries; the oath of v. 4 is 2 Samuel 7:12–14, quoted; on v. 27 the incarnate Son calls the Father his God (John 20:17) | carrier, Reading 1 |
| Theodoret, *Interpretatio in Psalmos*; Peter Lombard; Hugh | — | Held but not read: remote PDF (Theodoret, censured), restricted, or not held at this psalm | lead |
| Theodoret, *Interpretatio* on Ps 88:1–38; Origen, *Selecta* on 88:18–51; Didymus, *Fragmenta* on Ps 88; Eusebius, *Commentaria* on 88:1–6 and 27–40; Hesychius, *Fragmenta* (88:4–48 among others); Gregory of Nyssa, *In inscriptiones* I.3, I.5, II.1–3, II.7; Hilary, *Instructio Psalmorum*; *Apologia David altera* 39 (Ps 88:21–27) | Verified passages, Greek or Latin with Sophia Scriptura's English, held since the second revision | Revision of 10 December 2026: not read. Theodoret, Origen and Didymus are censured and could give only structural evidence, which Reading 1 does not need from the psalm; Eusebius and Hesychius are ecclesiastical writers who could only support; Gregory's and Hilary's units are indexed to the whole Psalter, not to Psalm 88; *Apologia* 39 is chiefly on 2 Kings 11 | lead |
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
| Peter Chrysologus | *Sermo* 142, PL 52 cols. 581–582, Latin OCR | Revision: the angel's *domina* confesses herself handmaid; *quae credit verbo, merito concipit Verbum* | carrier, Reading 2 |
| Bede | *Hom.* I.1 (Migne's order), PL 94, Latin OCR (fetched 2026-12-08; registered by source registration, binding 123) | Revision: her humility; *fiat* asks that the Spirit come and the Son take flesh in her; then to his hearers: *cujus vocem mentemque nos … sequentes*, *precemur … ut fiat nobis secundum verbum ejus* | carrier, Reading 2 (the hearer's application) |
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
| Peter Chrysologus | *Sermones* 140–144, PL 52 cols. 575–588 (OCR lines 44588–45630), Latin OCR (tracked, public domain) | Revision. 140: the angel brings the pledge; *Ave*, Eve and Mary. 141, to *homo*: *conceptum Virginis noli discutere, sed crede*; *tu hic totum vis de ratione constare, ubi totum consistit ex fide*, which stands *ratione Dei, non tua*. 142: on v. 34, both asked and only Zechariah was rebuked, *quia pectorum cognitor non verba, sed corda pervidit*; she believed against nature and asked *integrae rei ordinem*; on v. 35, the power overshadows *ne portatura Deum fragilitas humana succumbat*; on v. 38, *quae credit verbo, merito concipit Verbum*. 143: the evangelist closes the mystery *ut homo, quod credere jussus est, discutere non praesumat*; *curiositas humana torpescat*; the heavenly rain on the virginal fleece (Ps 71:6). 144, on vv. 32–33: *qui sibi regnavit regnaturus est nobis* | carrier, Reading 2; analogue, Reading 3 |
| Bede | *Hom.* I.1, *In festo Annuntiationis* (Migne's order), PL 94 cols. 9 ff., Latin OCR (fetched 2026-12-08; registered by source registration, binding 123) | Revision. On 1:27, *de domo David* is said of Mary as well as Joseph; on 1:32–33, the house of Jacob is the universal Church, and he reigns in it now in the hearts of the elect and hereafter in the homeland; on 1:34, not as one who disbelieved but certain of what she had heard and read, she asks *quo id ordine*, since the prophet *quomodo fieri posset non dixit, sed angelo dicendum reservavit*; on 1:35, the Spirit cleansed her mind and formed the body, and the overshadowing tempers the sun of the divinity; on 1:36, the example is given *bene jam credenti*; on 1:38, the application to his hearers (3.4) | carrier, Readings 1 and 2 |
| Augustine | *Quaestiones evangeliorum* II.1, on Luke 1:13 and 20, PL 35, Latin (tracked) | Revision: Zechariah's silence signifies prophecy silent until fulfilled in the Lord. No question treats 1:26–38 | analogue, Reading 2 |
| Augustine | *Quaestiones in Heptateuchum* 4.19, on Numbers 11:21–23, Zycha (CSEL 28.2), Latin (verified passage) | Revision of 9 December 2026: Mary asked the manner and did not doubt God's power; Zechariah, saying the like, was punished, *quia deus non de uerbis, sed de cordibus iudicat* | analogue, Reading 2 (Luke 1:34 difficulty) |
| Ambrose | *De Abraham* II.49, on Genesis 15:8, PL 14 col. 477, Latin (verified passage) | Revision of 9 December 2026: one who asks how he may know does not doubt; so Mary rightly asked *Quomodo fiet istud* | read; agrees with *In Luc.* II.14–18; not cited |
| Peter of Celle | *Sermo* VI, PL 202 OCR, lines 47029–47391 (see 3.7) | Revision of 9 December 2026 (source registration): in a sermon on Isaiah 7:14, faith asks how for obedience, not from distrust, whence *Quomodo fiet istud* | not used; no standing record |
| Cyril of Alexandria | *Comm. in Luc.*, Payne Smith, host text of Sermons 1–11 | No fragment on 1:26–38: the text passes from 1:2 to 1:51 | negative |
| Augustine, *De consensu*; Theophylact; Albert; Bonaventure; Lyra; Denis; the *Glossa*; Hugh | — | Held only for other chapters (*De consensu*: Book III only), not registered, or restricted | lead |

### 3.6 Entrance antiphon — Isaiah 45:8ab

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Jerome | *In Isaiam* XIII on 45:8, PL 24 cols. 459–460, Latin (passage) | *Duplex hujus loci interpretatio est*: he reports two interpretations, some (*quidam*) joining the verse to the Cyrus oracle, others (*alii*) reading a prophecy of the Lord's advent, and expounds only the second: the clouds rain the Just One; Ps 84:12; *creavi eum*. He does not call either his own or rank them | carrier, Reading 3 |
| Thomas Aquinas | *In Isaiam* 45, Parma XIV, Latin OCR | Literally the rise of Cyrus as a fruit; then heaven the Trinity, the cloud the angel, the prophets (Rom 1:2) and the just, the earth the Virgin opened in affection, mind and womb (Luke 1:31, 45), said of her alone and not applied to the believer; justice springs up with him, fulfilled in work, taught in word and given as a gift (1 Cor 1:30) | carrier, Reading 3 (revision of 8 December 2026: Reading 2 does not use this commentary; RES-014) |
| Bernard | *Missus est* 2.7 | The fleece and the rain (Ps 71:6), not Isaiah 45:8 | analogue, Reading 3 |
| Rupert; Sicard; Durandus; Schuster; Guéranger | See 3.8 | The Introit read of the Annunciation and the gentle first coming; Rupert reads *aperiatur terra* of Mary's consent and, on *et nubes pluant justum*, has the prophets rain Christ *in terra cordis nostri* (revision of 9 December 2026, RES-017) | liturgical, Reading 3 |
| Amalarius | See 3.8 | The same verse sung as the Advent Vespers versicle, not as an Introit; he reads it of the Virgin's womb and the faithful's hearts | context only; censured |
| Peter Chrysologus | *Sermo* 143, PL 52 | The heavenly rain on the virginal fleece (Ps 71:6), not Isaiah 45:8 | analogue, Reading 3 |
| Alphonsus Liguori | *The Incarnation, Birth and Infancy of Jesus Christ*, Novena of Christmas, Discourse III, Grimm 1886, pp. 54–55, English (tracked, public domain) | Revision: the prophets and patriarchs cried "Drop down dew, ye heavens" in their longing; "we, however, have had this happiness. But what are we doing?" | support, Reading 2 (Entrance antiphon row). Revision of 9 December 2026: the registry now records him as a Doctor (1871); he stays support for this one row |
| Maximus of Turin (attributed) | PL 57, Appendix, *Sermo* IV *De natali Domini*, among the sermons the editor heads as doubtful and spurious | Revision: *hodie impleta est illa prophetia*, Isaiah 45:8, at Christmas | not used; attribution doubted by the editor |
| Lapide | *Commentarius in Isaiam* 45:8, lapide.org Latin (verified passage, binding 139) | Revision of 10 December 2026: held since the second revision, and read. Aquinas, Lyra and Forerius take the verse literally of Cyrus and allegorically of Christ; but *augustiora hic dicuntur quam ut Cyro conveniant*: seeing Christ's image in Cyrus, the prophet breaks out toward him, so the verse is to be taken literally of Christ and set off from the Cyrus prophecy (*ita communiter Patres*). He reports the reading of the two natures (heaven the divine, earth the human) and prefers (*rectius et germanius*) to take both halves of Christ's human generation: *germen caeli*, conceived of the heavenly dew, the Holy Spirit; *germen terrae*, formed and born of the Virgin. Then why his birth is likened to dew: hidden, virginal, by night (Wisdom 18:14) | support, Reading 3; disagrees with Aquinas on the literal sense (section 7) |
| Cyril of Alexandria | *Commentarius in Isaiam* 4.2.17–19 (Sophia Scriptura numbering), PG 70, Greek, with Sophia Scriptura's English (verified passages, bindings 130–132) | Revision of 10 December 2026: held since the second revision, and read. 4.2.17: Scripture's custom is to carry the discourse from particular events to the universal and to raise the mind from a vivid image of history to more mystical contemplation; after the Cyrus oracle the verse turns to Emmanuel, who frees captives from the devil and builds his temple, the Church. 4.2.18: the heaven is the angelic powers rejoicing at the earth's salvation; the clouds the powers above, through whom the Spirit's consolations rain into believers' hearts, or the apostles; what the earth puts forth is the fruit of the gospel's teaching, or Christ himself, who did not bring his flesh from heaven but was born of a woman, one of those of the earth (γέγονε κατὰ σάρκα ἐκ γυναικός). 4.2.19 is on 45:9–10 | read; a Father whose argument agrees with Reading 3; not added to the reading in this revision (`interpretations.md`, *Revision of 10 December 2026*) |
| Eusebius, *In Isaiam* 45.2; Hesychius, fragment 9 (Isaiah 10:24–53:9); Theodoret; Albert; Lyra; Denis; Hugh | — | Revision of 10 December 2026: Eusebius and Hesychius are now held as verified passages and were not read; both are ecclesiastical writers who could only support. Theodoret on Isaiah, Albert, Lyra and Denis are not registered; Hugh is restricted | lead |

### 3.7 Communion antiphon — Isaiah 7:14b

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Jerome | *In Isaiam* III on 7:14, Latin (passage) | *Alma* a hidden virgin; no sign if a young woman; on *vocabis* he first reads the address to the house of David (*o domus David, nunc a te appelletur Emmanuel*), then allows *potest intelligi et vocabit*, the Virgin naming him (revision of 8 December 2026: the order restored, RES-013); not Hezekiah; he who spoke through others will say *adsum*; Prov 9:1 | carrier, Reading 3 |
| Thomas Aquinas | *In Isaiam* 7, Parma XIV, Latin OCR | No sign if a young woman; *alma* a guarded virgin; Hezekiah excluded by chronology, and Isaiah's son excluded; the sign from below and above (Ps 84:13); *vocabit* or *vocabis* | carrier, Reading 3 |
| Irenaeus | *Adv. haer.* III.21.1, 4–7 | Against Theodotion and Aquila; one Spirit; God's sign | carrier, Reading 3 |
| Origen | *Hom. in Isaiam* 2, Jerome's Latin, PL 24 cols. 943–944, damaged OCR | The sign in the depth or the height is Christ descending and ascending, which profits nothing unless it happens in me; the house of David is the Church | context only; censured; not used |
| Ambrose; Bede | *In Luc.* II.15, 18; Bede, *In Luc.* on 1:34 (PL 92, 318C) and *Hom.* I.1 (PL 94 OCR, lines 748–758) | Mary had read it, but not how it would be done | carrier, Reading 2 |
| Bernard | *Missus est* 2.11 (verified passage) | Isaiah declared the Virgin and God most plainly; Gabriel at last showed the Virgin herself by greeting her. He does not say that Mary had read or knew it (revision of 9 December 2026, RES-017) | carrier, Reading 2; also Reading 3 |
| Guéranger; Schuster | See 3.8 | Of the Virgin Mother and the Church (Guéranger, pp. 250–251); the two natures in Emmanuel (Schuster, p. 332) | liturgical |
| Peter of Celle | *Sermo* VI, headed *In eodem tempore* VI among his Advent sermons, PL 202 (the volume held under Beleth), between the OCR's column marks 649/650 and 655/656, OCR lines 47029–47391, Latin OCR | Revision. Read by research on 9 December 2026 to line 47255 (the first revision read lines 47025–47100); line 47257 is a running head, not the heading of Sermo VII, which stands at line 47392. Source registration read the whole sermon the same day. Its theme is Isaiah 7:14, which it expounds: the Virgin's singular privilege, given to no order of angels, to conceive God in her flesh; the angels not marvelling that what lay hidden from eternity the Wisdom of God brought out so silently into her womb; as the earth brings forth its bud, so God is conceived in the Virgin; her *Fiat* (Luke 1:38); *Emmanuel*, God with us in this pilgrimage. From line 47263 he treats the sign (Isaiah 7:11–14): Ahaz, urged to ask it in the depth or the height (OCR damaged), which he refers to the Lord's descent and ascent, refused it unworthily, so it is given to the faithful; faith takes a sign at God's command and asks how for obedience, not from distrust, whence *Quomodo fiet istud* (Luke 1:34); then Gideon's fleece among the signs, Eve the sour grape and Mary the ripe, and *Ecce Virgo* the eastern gate. Nothing on *alma* or on the address to David's house. Bound separately (RES-018) | not used; no standing record |
| Lapide | *Commentarius in Isaiam*, synopsis of chapter 7, lapide.org Latin (verified passage, binding 140) | Revision of 10 December 2026: the commentary is now held, but its chapter 7 has passages only for v. 1 and vv. 15–25, so his exposition of 7:14 is not held. The synopsis says that from v. 10 the prophet offers and gives the sign of Emmanuel to be born of a virgin | lead (7:14 not held) |
| Cyril of Alexandria | *Commentarius in Isaiam* 1.4.21 (Sophia Scriptura numbering), on 7:13–16, PG 70, Greek, with Sophia Scriptura's English (verified passage, binding 129) | Revision of 10 December 2026: held since the second revision, and read. God no longer thinks Ahaz worth a word and addresses the house of David instead, the tribe of Judah of which Christ came according to the flesh. Against the rendering *neanis* and its reference to Ahaz's wife: a young woman so called would still be a virgin, and who called Hezekiah Emmanuel? The sign is truly beyond expectation, made *in depth and height together*; the only-begotten was born of virginal loins by the power and operation of the Holy Spirit (Luke 1:35 quoted). He reads *kaleseis*: you, O house of David, who now refuse to trust God and ask a sign, will call his name Emmanuel, that is, will confess God appeared in human form | read; a Father whose argument agrees with Reading 1's Communion row (the house of David addressed, and the one that will call him) and with Reading 3 (the sign from above; the Spirit's act); not added to a reading in this revision |
| John Chrysostom | *Commentarius in Isaiam* 7.5–7.6 (Sophia Scriptura numbering), on 7:11–16, PG 56, Greek, with Sophia Scriptura's English (verified passages, bindings 133–134) | Revision of 10 December 2026: held since the second revision, and read. Since Ahaz proved unworthy, the sign is given to those in the house of David, *for from there the sign sprang*; *if she were not a virgin, it would not be a sign* (εἰ δὲ μὴ παρθένος ἦν, οὐδὲ σημεῖον ἦν), for a sign must pass beyond the custom of nature; the article, *the* virgin, marks the only one of her kind. 7.6: the prophet left the Spirit unnamed, speaking veiledly, yet a virgin who stays a virgin can conceive only by the Spirit; Emmanuel is a name from the facts; butter and honey show his true human nature | read; a Father whose argument agrees with Readings 1 and 3; not added to a reading in this revision |
| *Apologia David altera* 30 (under Ambrose's name) | Schenkl, CSEL 32.2, Latin (verified passage, binding 142) | Revision of 10 December 2026: quotes Isaiah 7:14 against the objection that God's Son could not take flesh, and does not expound it | read; not used |
| Eusebius, *In Isaiam* 7.2–7.3; Hesychius, fragment 2 (Isaiah 7:10–25); Theodoret; Basil; Haimo; Albert; Lyra; Denis; Hugh | — | Revision of 10 December 2026: Eusebius and Hesychius are now held and were not read (ecclesiastical writers; support only). The rest are not registered, or restricted | lead |

### 3.8 Commentators on the older Mass and on the shared chants

`formulary` found none. The library's liturgical commentators were searched in
their tracked text layers for *Rorate*, *Ecce virgo concipiet*, *Missus est*,
the Ember Wednesday of Advent and the Fourth Sunday.

Each commentator is identified by his own heading and compared element by
element with this formulary. Elements this formulary lacks are recorded here
only, so that no study asserts anything of the formulary's history from them.
Each commentator is cited **only for what he says of a shared element**; no
use in `interpretations.md` rests on an element that differs. Amalarius, who
is censured, is cited for no interpretive point at all (section 3). That was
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
| Sicard of Cremona | *Mitrale* V.3, the Ember Wednesday of Advent, PL 213 cols. 209–210, Latin OCR (revision) | Introit *Rorate*; Gospel *Missus est*; Communion *Ecce virgo* | Lessons Isa 2 and Isa 7 (*Locutus est Dominus ad Achaz*); Graduals *Tollite … Quis ascendet* and *Prope est*; Offertory *Confortamini* or *Ave Maria* | *Rorate*: the Word came down into the hall of the believing Virgin as rain on the fleece; the heavens and clouds the angels and prophets | The Introit, with Rupert |
| Sicard of Cremona | *Mitrale* V.4, *Dominica quarta de Adventu*, and V.1 on the Advent Office (revision) | V.4: none of this formulary's elements except as borrowed from the Wednesday; V.1: *Rorate* as the Vespers versicle; the *Missus est* responsories | V.4: Gospel *Miserunt Judaei* (John 1:19); Introit *Memento nostri* "according to the moderns"; Gradual *Prope est*; Alleluia *Veni, Domine*; Offertory *Confortamini* | V.1: the heavens the doctors; on the responsories, after Ambrose, she had read *Ecce virgo concipiet*, not how | Not cited; read for the comparison |
| Amalarius | *Liber officialis* IV.30, *De adventu Domini*, PL 105, Latin OCR (revision) | The verse of the Introit, *Rorate*, but sung as the Advent Vespers versicle, not as an Introit | He comments on the Office, not on a Mass | The heavens and clouds are the perfect who preach the incarnation; *aperta est terra, uterus scilicet sanctae Mariae virginis*; *nunc multa corda fidelium … germinant fidem rectam*. Recorded as read; none of it is used | Context only; censured (section 3): that *Rorate* was sung as the Advent Vespers versicle. No interpretive use |
| Honorius | *Gemma animae* III.4, *De quarta Dominica*, PL 172 col. 643, Latin OCR (revision) | None: no line of PL 172 has *rorate* (negative-search binding) | His Fourth Sunday's Office, of the calling of the nations | — | Not cited |
| Honorius | *Speculum ecclesiae*, *In Annuntiatione sanctae Mariae*, PL 172 about cols. 901–908, OCR lines 71256–71676, Latin OCR (read whole on 9 December 2026; the first revision's locus, line 114837, is the volume's index of the sermons) | A festal sermon, not a commentary on a Mass: Luke 1:28, 31–33 quoted; the Visitation and Joseph's dream narrated; figures of the virgin birth, among them Gideon's fleece wet with dew from heaven (Judges 6) and Isaiah 7:14 quoted as the prophet's word; then Mary of Egypt | No *Rorate* and no Mass elements named | Isaiah 7:14 quoted without comment on the sign; Gideon's dew, not Isaiah 45:8. Bound separately (RES-018) | Not cited |
| Beleth | *Summa de ecclesiasticis officiis*, PL 202, Latin OCR (revision) | The Gospel *Missus est*, named only as read in Advent and at the Annunciation | No *Rorate* in PL 202 (negative-search binding) | No comment on any shared element | Not cited |

### 3.9 Orations, Preface and blessing

Owner findings 4–6. The Collect's earliest held seat is the Gregorian
sacramentary's Annunciation Postcommunion (Wilson 1915, p. 25); the Pustet
1862 and Mame 1922 Missals give it as a Postcommunion of Mary in Advent. No
antecedent was found for the other three in the *Gelasianum vetus*, the
*Hadrianum* or the *Liber Mozarabicus*. No author read comments on any of them;
`interpretations.md` describes them only by the owner's summaries.

*Revision of 8 December 2026: Preface II's* sustinuit *(STU-013).* The 2002
Missal was read again at pp. 311–312 (title and rubric no. 34 on p. 311, the
text on p. 312): the Preface is titled *De duplici exspectatione
Christi* and reads *Quem praedixerunt cunctorum praeconia prophetarum, Virgo
Mater ineffabili dilectione sustinuit, Ioannes cecinit affuturum et adesse
monstravit*. No author read comments on it, so the sense of *sustinuit* is the
editor's lexical judgment from the Vulgate's usage, read in the tracked
Clementine and Challoner texts (bindings 119–122): to wait for at Isaiah 25:9
(parallel to *exspectavimus*), 26:8, Psalm 24:3, 26:14 and 32:20; to bear at
Isaiah 1:14 and 64:3. The title and the sentence's list of those who looked
for him favour "awaited"; "carried" remains a sense of the word.
`interpretations.md` gives "awaited" first and names the choice as the
editor's. When this paragraph was written, the shared owner's summary of the
Preface gave only the second sense ("bore"); it was reported for the owner
(section 11).

*Revision of 9 December 2026.* The owner revised its summary on 9 December
2026, before this run. Read again here, it says from the Latin that the Virgin
Mother "awaited" him "with ineffable love", gives "carried" as the verb's other
sense, describes the closing petition as keeping vigil in prayer and rejoicing
in his praises, and states that it follows the Latin and not the approved
English. It no longer says "bore", and it agrees with `interpretations.md`.
The owner's earlier phrase for *ineffabili dilectione*, which this record
quoted above and `interpretations.md` had taken over, is withdrawn from
`interpretations.md`, because STU-017 reports that it differs from the
approved English by one word; this stage did not read the approved English.

*Revision of 10 December 2026: the Prayer after Communion and the blessing.*
The 2002 Missal was read again in its text layer. The Prayer after Communion
(p. 97) reads *Sumpto pignore redemptionis aeternae, quaesumus, omnipotens
Deus, ut quanto magis dies salutiferae festivitatis accedit, tanto devotius
proficiamus ad Filii tui digne nativitatis mysterium celebrandum*, ending *Qui
vivit et regnat*. The blessing *In Adventu* (p. 370) has three invocations;
the second reads *In praesentis vitae stadio reddat vos in fide stabiles, spe
gaudentes, et in caritate efficaces*. RES-019 found that Readings 1 and 3
described the Prayer after Communion with an English rendering of its first
clause, which had come from the shared owner's former summary; those rows, and
Reading 2's row on its last clause, now say what the prayer asks, keyed to the
Latin. The owner's blessing row, revised on 10 December 2026, briefly gave
*sollicitos*, a word the blessing does not have, and was corrected the same
day (`719ea2559f`) to *efficaces*, "steadfast in faith, rejoicing in hope and
effective in charity"; the same commit rewrote its Prayer after Communion row
from the Latin. Read again here, both owner rows agree with the Latin and with
`interpretations.md`. No author read comments on either prayer, so their
descriptions remain the editor's. The approved English of neither was read.

## 4. Named corpora not opened

- **Not registered** (discover): Denis the Carthusian; Nicholas of Lyra;
  Albert the Great on Isaiah, Luke and the Psalms; Bonaventure on Luke;
  Rabanus; Angelomus; Isidore; the *Glossa ordinaria*; Origen on Romans;
  Lombard's *Collectanea*; Theodoret on Isaiah;
  Cyril, Eusebius, Basil, Chrysostom and Haimo on Isaiah; Jerome's
  *Commentarioli* and *Tractatus in Psalmos*.
- **Held, not read:** Hugh of Saint-Cher (restricted artifacts, none at these
  chapters); Theodoret on the Psalms (remote PDF) and his *Quaestiones in
  Regna* (held passage; censured, not needed: section 3.1); Peter Lombard on
  the Psalms (restricted); Theophylact on Romans (inside a PG 124 container
  OCR; an ecclesiastical writer, who could only support); Augustine, *De
  consensu* (held for Book III only).
- **Opened in the revision of 8 December 2026:** Athanasius, *Expositiones*
  (the registered remote OCR, fetched and hash-matched); Augustine,
  *Quaestiones evangeliorum* (tracked; II.1 only touches Luke 1); Peter
  Chrysologus, *Sermones* 140–144; Sicard, Amalarius, Honorius and Beleth
  (section 3.8); Alphonsus, *The Incarnation*; the PL 57 appendix sermon; and
  Bede's *Homiliae*, fetched from the public-domain PL 94 because the library
  did not hold it, and since registered (section 11).
- **Held, not read (revision of 9 December 2026).** Verified passages that
  discover lists because they cite an appointed verse while expounding another
  text: Ambrose, *De Abraham* II.6 and II.61, *De Cain et Abel* I.10,
  *Hexameron* II.5 and V.65, *De mysteriis* 13 and *De patriarchis* 58;
  Augustine, *De Genesi ad litteram* VIII.14 and *Quaestiones in
  Heptateuchum* 7.47; Jerome, *Quaestiones hebraicae in Genesim* on 24:43
  (*alma*); John Chrysostom, *Homiliae in Genesim* 49; Gaudentius of Brescia,
  *Tractatus* 13; Severian of Gabala, *In cosmogoniam* 4 and 6; and
  Challoner's annotation on 2 Kings 7:12–13. Theophylact on Luke is listed as
  a held work. They are leads; the two read are in section 3.5.
- **Held since the second revision (revision of 10 December 2026).** Cyril,
  Eusebius and Chrysostom on Isaiah, Lapide on Isaiah and on 2 Kings, and
  Theodoret on the Psalms are now held as verified passages, so the first
  bullet above and the Theodoret entry in the second no longer describe the
  library; sections 3.1, 3.2, 3.6 and 3.7 record what was read and what was
  left as a lead.
- **Not held:** Augustine, *De sancta virginitate*; before this revision,
  Bede's *Homiliae* in any form but a restricted modern English and Italian of
  another homily (I.4), now held in PL 94 (section 11); the Bergamo and other sacramentaries; any *Graduale
  Romanum* or antiphoner page.

## 5. Retrievals

Research kept these bytes in scratch. Source registration recomputed every
hash and size below and registered or matched each state (section 11).

| Source | URL | Retrieved | Size and SHA-256 | Status |
| --- | --- | --- | --- | --- |
| Bede, *In Lucam*, Latin wikitext | registered `source_url` of `artifact.bede.in-lucae-evangelium-expositio.latin-migne-corpus-corporum-web-2026-07-25.wikisource-in-lucam-116db0ca` | 2026-12-07T13:14:14Z, HTTP 200 | 973,336 bytes, `116db0ca16f41a0388e3dd3ba08624dc14da88cdb079d3d2efaa73b604247d8a` | matches the registered remote artifact |
| Aquinas, *Super Rom.* 12–16 | `https://www.corpusthomisticum.org/cro12.html` | 2026-12-07T13:21:34Z, HTTP 200 | 220,864 bytes, `1c3db878f9713643f8ebe55ab17a183463f9768fba6d242dcebd2ff8dc45d6a5` | matches the registered restricted artifact; not to be retained |
| Cassiodorus, *Expositio in Psalterium* 2, Ps 88 (monumenta.ch, with apparatus) | `https://www.monumenta.ch/latein/text.php?domain=&hide_apparatus=0&inframe=1&lang=0&level=4&links=1&rumpfid=Cassiodorus%2C+Expositio+in+Psalterium%2C+2%2C+++88&tabelle=Cassiodorus&translation_links=1` | 2026-12-07T13:20:41Z, HTTP 200, `text/html; charset=UTF-8` | 154,563 bytes, `396b63c5ea59437801a4f2ec5bbc5cf518789a86b9d6543a22ccccf1189288fa` | registered as a remote artifact, with a tracked public-domain Latin derivative (one line per sectio) bound as binding 109; read at sectiones 1–10, 30–34, 43–45. Same route as the library's monumenta Cassiodorus editions (Ps 95, 121) |
| *Nova Vulgata* 2 Samuel and Romans; Catholic Culture Advent-wreath page | `research/context.md` | 2026-12-07 | as recorded there | registered as restricted artifacts (bindings 106–108); read by context resolution |
| 2002 *Missale Romanum* (revision) | the registered source URL, `https://media.musicasacra.com/books/latin_missal2002.pdf` | 2026-12-08T18:36:01Z, HTTP 200 | 3,333,382 bytes, `0b458944824d2ee92854b9664f83e553af0342e0b15a9dc14b00e846405523d7` | matches the registered artifact; read at pp. 311–312 and 97; deleted after reading |
| Haydock Douay–Rheims, page images of artifact pp. 776 and 793 (revision) | `https://archive.org/download/haydock-douay-rheims-catholic-bible/page/n775_w1600.jpg` and `…/page/n792_w1600.jpg` | 2026-12-08T18:41Z and 18:42:14Z, HTTP 200 | 1,439,485 bytes, `741ca7ef464b890a14a73c18d53d89e0d73fe60010a0ae09c6b5544c2b7a9d82`; 1,583,271 bytes, `644e393820483a9a7300a5ded5f76d6953c6023a1b84e03c3097626815d4654d` | host page derivatives of the registered remote PDF (rights unresolved); read and deleted; nothing to register (section 8) |
| Athanasius, PG 27 OCR (revision) | the registered `source_url` of `artifact.athanasius-of-alexandria.expositiones-in-psalmos.migne-pg-27-paris.ia-djvu-ocr-969a381f` | 2026-12-08T18:48:49Z, HTTP 200 | 6,205,972 bytes, `969a381f6a2f8264066d00988532dbd6bfe4227999fc60a3a8c9d8f5a65f4269` | matches the registered remote artifact; bound (binding 111) |
| Bede, *In Lucam*, Latin wikitext (revision of 9 December 2026) | the registered `source_url`, as in the first row | 2026-12-09T12:13:43Z, HTTP 200 | 973,336 bytes, `116db0ca16f41a0388e3dd3ba08624dc14da88cdb079d3d2efaa73b604247d8a` | matches the registered remote artifact; read on 1:34 (PL 92, 318C) for RES-017; nothing to register |
| Bede, *Homiliae*, Migne PL 94 OCR (revision) | `https://archive.org/download/patrologiaecursu0094mign/patrologiaecursu0094mign_djvu.txt` (Internet Archive item `patrologiaecursu0094mign`, PL 94; the item metadata dates it 1844, but the title pages in the text layer print 1862) | 2026-12-08T18:49:39Z, HTTP 200 | 3,881,238 bytes, `518df376c05c189fe5f4a21aefb580a3567d1f9e677f4cae4b92b1d65d101246` (SHA-1 `90cf33423bb46bb88876f7b4d439d75924031886`, as the host lists it) | public domain; registered and kept as a tracked artifact by source registration (section 11); read at OCR lines 537–912 (*Homilia prima, In festo Annuntiationis*, lines 540–913) |
| 2002 *Missale Romanum* (third revision, 10 December 2026) | the registered source URL, as above | 2026-12-10T14:47:10Z, HTTP 200 | 3,333,382 bytes, `0b458944824d2ee92854b9664f83e553af0342e0b15a9dc14b00e846405523d7` | matches the registered artifact; read at pp. 97 and 370; nothing to register; delete after this stage |
| Saint Louis University, *Thoughts from the Early Church*, Advent IV B 2020 (third revision) | `http://web.archive.org/web/20240818195750id_/https://liturgy.slu.edu/4AdvB122020/theword_journey.html` (the live URL, and the 2023 page, answered HTTP 403 challenge pages of 5,118 and 5,119 bytes, not evidence) | 2026-12-10T14:50:31Z, HTTP 200 | 14,302 bytes, `5c67bbd9f6fed4e2730f67717936d0ce698bf258521908e8b1df8472e5bb9b35` | registered as restricted metadata and bound (binding 144); an unverified secondary lead (section 10) |
| USCCB readings page for 20 December 2026, state of 10 December (third revision) | `https://bible.usccb.org/bible/readings/122026.cfm` | by context resolution on 2026-12-10, and again by source registration at 2026-12-10T15:12:37Z, HTTP 200 | 56,592 bytes, `3f663810b3727c9591b4e399789a0b46e3cdb3d6411f893204e966ca17fa4d41` both times | registered as restricted and bound (binding 143); the state of 3 December remains the evidence |
| A Rochester page (`https://d.lib.rochester.edu/node/33571`) tried by research for Bede (third revision) | as given | 2026-12-10, HTTP 404 (196 bytes) | not evidence | nothing registered |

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
- **Honorius and Beleth (revision).** No line of the PL 172 or PL 202 OCR has
  *rorate* (negative-search bindings 115 and 116). Literal and casefolded within
  physical lines; OCR damage can hide a match.
- **Augustine, *Quaestiones evangeliorum* (revision).** Book II passes from
  Luke 1:13, 20 (q. 1) to Luke 5; no question treats 1:26–38.
- **Lapide (revision).** The library holds no Lapide on Isaiah or on Kings; the
  works held were listed.

## 7. Material disagreement and complementary difference

- **2 Samuel 7:14, literal referent.** Augustine (17.8): fulfilled in Christ,
  wrongly thought fulfilled in Solomon, who was its shadow. Lapide (Hebrews
  1:5): literally Solomon, allegorically Christ; he reports Lactantius and
  Rupert for a literal Christ and Lyra, Burgos and Abulensis for both. A real
  disagreement about the literal sense; both agree that the promise reaches
  Christ. Revision of 10 December 2026: his commentary on 2 Kings 7:14 holds
  the same position, and adds that the allegorical sense is the stronger and
  that it is *de fide* that the place is understood of Christ (section 3.1).
- **Romans 16:25, the mystery.** Aquinas: preferably the nations' conversion,
  alternatively the incarnation. Lapide: the justification of all nations by
  faith. Chrysostom: the gospel the Law foretold, for believers anxious about
  the Law. Complementary in part; only Aquinas allows the incarnation.
- **Romans 16:25–27, its place.** Chrysostom and Theodoret (censured; used
  here for this structural point only) explain it after 14:23; the Latin Bibles have it at 16:25–27. A textual difference; not
  collated in manuscripts.
- **Luke 1:34, the question.** Ambrose, Bede (*In Lucam* and his homily),
  Bernard, Chrysologus and Lapide: she asked the manner, not a sign; Chrysologus
  adds that God judged her heart and Zechariah's, not their words. Bede (*propositum … virginalem se ducere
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
  sense, as liturgical commentators on the Introit. Complementary. Revision of
  10 December 2026: Lapide disagrees with Aquinas on the literal sense: the
  words are too great for Cyrus, so the verse is literally of Christ (section
  3.6). Cyril keeps both: the Cyrus history is a vivid image from which
  Scripture raises the mind to Emmanuel. A real disagreement about which sense
  is literal; all agree that the verse reaches Christ.
- **Isaiah 7:14, *vocabis*.** Jerome reads *vocabis* first, of the house of
  David, and then allows *vocabit*, of the Virgin; Aquinas gives both. Not a
  disagreement; the order is Jerome's.
- **The hearer and the manner (revision).** Ambrose and Chrysologus praise
  Mary's question; Chrysologus and Chrysostom forbid the hearer to sift what
  God commands. Chrysologus reconciles them himself (Sermo 142: her question
  came from faith, Zechariah's from doubt). Complementary.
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
- *Second reading.* Composition only: two claims, A.D. 57 and A.D. 58, both
  marked disputed, each from a Catholic Encyclopedia article. The generated
  row (`row-537282cbb9766c5e`) prints "Doxology of the revealed mystery;
  author and date uncertain", with "Proposals span A.D. 57–58" for the
  letter. Its episode record in `src/sources/chronology/orientation.yaml`
  rests on the sealed NABRE note on Romans 16:25–27, which reports the prayer
  after chapter 14, 15 or 16 and its absence in some manuscripts, leaves
  Pauline authorship open, and refers the dates to the letter. Chrysostom
  (Hom. 27) and Aquinas (*Super Rom.* 16, l. 2) read the doxology as Paul's;
  `interpretations.md` (Reading 2, *Paul's doxology*) keeps that attribution
  distinct from the row. (Revision of 8 December 2026, research iteration 1,
  RES-016: iteration 0 wrongly said the current record had no such note.)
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

*Revision of 8 December 2026.* The leaf declares `orientation-v4` in
`proper-components.toml`, and the table and annotations are now in that
presentation (the record above says how the first run generated them with
v3). `tools/tpt proper-chronology record --check` and `annotations
--presentation orientation-v4 --check` both report the leaf's files current
with the corpus, so nothing was regenerated. The Haydock locator was checked
on the page images (section 5). At artifact p. 776, printed p. 740, the note on
Psalm 70:1 gives Usher's three captivities, the last "when the city was
destroyed and Sedecias was taken, 3416". At artifact p. 793, printed p. 757,
the note on Psalm 88:1 sets out a captive at Babylon lamenting Juda's
destruction under Sedecias (marked C.), David writing in the person of Ethan or
Idithun (W., H.), and most of the Fathers explaining the psalm of Christ's
kingdom; it prints no date. The psalm row's A.M. 3416 claim (basis
`reported-excluded`) therefore rests on the Psalm 70 note and reaches Psalm 88
only through the corpus's scope; the A.M. figure is Usher's, not a date the
Psalm 88 note gives. A study that prints it should say that it dates the fall
of Jerusalem, not the psalm, as the row's other claims (586, 587, 588 B.C.)
do. That is the corpus's record and was not changed.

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
  printing should be preferred if a study quotes him at length (none is held:
  rechecked in the revision, the library's public-domain printings of his
  Pauline commentaries are Dessain 1857 vol. II, which begins at 2 Corinthians,
  Dessain 1858 vol. III, and Marietti 1929 vol. II, whose record places
  Philippians, Colossians and 1 Thessalonians in it; Romans, the first epistle,
  stands in neither second volume, and no first volume is held).
  The revision's witnesses are public domain: Migne PL 52, 57, 94, 105, 172,
  202 and 213, PG 27, and Grimm's 1886 English of Alphonsus. The Haydock page
  images are unresolved and were only read.
  English translations read are public domain except the Houghton Catena
  (CC BY 4.0: quotation needs attribution) and the modern Lapide rendering on
  Hebrews (CC0).
- **Approved English.** Not read at any stage of this leaf, and nothing in
  these records was compared with it. The records give the orations, Preface
  and blessing by Latin incipit, by short Latin phrases where an argument
  turns on them, and by descriptions in the editor's words keyed to the Latin;
  they are meant neither to reproduce it nor to paraphrase it closely, but no
  check against it was made, so the records cannot say that they differ from
  it. Where a reviewer reported a coincidence, the description was rewritten
  from the Latin: the Preface's phrase for *ineffabili dilectione* (STU-017)
  on 9 December 2026, and the Prayer after Communion rows (RES-019) and the
  blessing row on 10 December 2026. The same passages in the study and the
  concise study are their authors' to repair.
- **Witnesses read in the revision of 10 December 2026.** Cyril on Isaiah and
  Chrysostom on Isaiah (Migne's PG 70 and 56, public domain, in Sophia
  Scriptura's Greek and its English, both dedicated CC0); Lapide on 2 Kings and
  on Isaiah (lapide.org Latin, CC0); the *Apologia David altera* (Schenkl's
  CSEL 32.2 of 1897, public domain). The archived page of *Thoughts from the
  Early Church* (section 10) carries a New City Press copyright (1993) and was
  read only for its citation; nothing of it is quoted.

## 10. Unresolved leads, with outcomes

| Lead | Outcome |
| --- | --- |
| A Greek or Syriac father on Luke 1:26–38 beyond the Catena scholia | Not found in holdings; Cyril's commentary is fragmentary here |
| Theodoret, Athanasius and Lombard on Psalm 88 | Athanasius read in the revision (section 3.2); Theodoret (censured) and Lombard (restricted) held but not read (section 4) |
| Bede's *Homiliae* on Luke 1:26–38 | Read in the revision from the public-domain PL 94; registered by source registration and bound (section 11) |
| The Haydock locator for Psalms 70 and 88 | Checked in the revision (section 8) |
| Origen, *Hom. in Isaiam* 2 in a clean text | Read only in damaged OCR. Origen is censured and is not used for any interpretive claim, so a clean text is not needed for this study |
| Augustine, *De sancta virginitate* 4 on Luke 1:34 | Not held; Bede, Bernard and Lapide name the resolve, and the reading does not need it |
| A comment by any author on Preface II's *sustinuit* | None found; the sense is the editor's lexical judgment (section 3.9) |
| The antiphons' manuscript seats (*Graduale*, antiphoners) | Not held; owner finding 5 rests on later witnesses |
| Sources of Preface II, the Prayer over the Offerings and Prayer after Communion | Not found (owner finding 6) |
| The Romans doxology's manuscript placement | Only as reflected by Chrysostom and Theodoret |
| Bede's homily on Luke 1:26–38 in the critical numbering (STU-019) | Revision of 9 December 2026. Verified: Migne prints it as *Homilia prima* of *Liber primus*, PL 94 from col. 9 (OCR lines 540–913), and the library's work record says the PL and CCSL numberings differ. Not verified: its number in Hurst's edition (CCSL 122, 1955) and in the Martin–Hurst English (Cistercian, 1991). A web search on 9 December 2026 returned secondary pages that give it as I.3 (one citing "CCL 122, 14–17"); neither edition was held or read, so the study should state that I.1 is Migne's number and give the column, and may give I.3 only as the critical edition's number reported, not checked. Revision of 10 December 2026: one reporting page is named, as an unverified secondary lead. The Saint Louis University *Sunday Web Site* page *Thoughts from the Early Church* for the Fourth Sunday of Advent, Year B (20 December 2020), `https://liturgy.slu.edu/4AdvB122020/theword_journey.html`, prints an English excerpt of this homily, from its opening to Christ's reign in the hearts of the elect (1:32–33), under the citation "Homily 3 on Advent: CCL 122, 14-17", with a credit to Edith Barnecut and a New City Press copyright of 1993. The live page returned an HTTP 403 challenge on 10 December 2026, as it had on 9 December; it was read in the Internet Archive's capture of 18 August 2024 (`http://web.archive.org/web/20240818195750/https://liturgy.slu.edu/4AdvB122020/theword_journey.html`, 14,302 bytes, SHA-256 `5c67bbd9f6fed4e2730f67717936d0ce698bf258521908e8b1df8472e5bb9b35`). It reports a place in the critical edition and does not establish it; CCSL 122 was not read. The study's citation of Migne's I.1 with its column stands. Registered by source registration on 10 December 2026 as restricted metadata and bound as binding 144, with the role *bibliographic* (section 11) |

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

Revision of 8 December 2026 (research stage, iteration 0 of run
`03c1de71eac2736a`). What this stage changed, and what source registration
has to do:

- **Changed bindings (re-pin).** The contexts of the Aquinas Parma XIV binding
  (58: no longer tagged to Reading 2, RES-014), Jerome on Isaiah 7:14 (56:
  *vocabis*, then *vocabit*, RES-013), Rupert (the *terra cordis nostri*
  support) and Bernard 4.8 (addressed to Mary; *Exspectamus et nos*). Loci keys
  were added, in each work's locus form, to Guéranger (32), *De civitate Dei*
  (38), *Super Romanos* (54), Lapide on Romans (55), Ambrose II.1–13 (67) and
  Bede on Luke (70); the *Enarrationes* binding (39) keeps its loci in notes,
  since its sermon divisions have no form in that work's pattern. Every row of
  `source-dispositions.toml` for these bindings needs the new digest, and the
  Aquinas rows must no longer present *In Isaiam* 45 as evidence for Reading 2.
- **New bindings 110–122**, each for a held source read here: Chrysologus
  (110), Athanasius (111), Augustine's *Quaestiones evangeliorum* (112), Sicard
  (113), Amalarius (114), Honorius and Beleth as negative searches (115, 116),
  Alphonsus (117), the PL 57 appendix sermon (118, not used) and the
  Clementine and Challoner verses for *sustinuit* (119–122). Each needs a
  disposition row.
- **To register.** Bede, *Homiliae*, Migne PL 94 (Internet Archive
  `patrologiaecursu0094mign`, public domain; receipt in section 5; the bytes
  are in the research scratch area). Read at *Homilia prima, In festo
  Annuntiationis* (Migne's order), OCR lines 537–912, PL 94 cols. 9 ff. Once
  registered, bind it as reception for Readings 1 and 2 at that homily, with the
  uses `interpretations.md` makes: 1:27 (*de domo David* of Mary too), 1:32–33
  (the house of Jacob the universal Church; his reign now in the hearts of the
  elect), 1:34 (*quo id ordine*; the prophet left the manner to the angel),
  1:35, 1:36 (*bene jam credenti*) and 1:38 (the application to his hearers,
  *ut fiat nobis secundum verbum ejus*). Until then those citations rest on an
  unbound source.
- **Still awaiting registration from context resolution.** The Book of
  Blessings Advent-wreath state of 8 December 2026 that `research/context.md`
  reads (SHA-256 `f6567b0909ac2264319712d2eb25e2a9c9a12a82bf28981caa04194983aaf155`,
  58,170 bytes). This stage did not read it again. (Registered since, and
  bound as binding 124; noted on 10 December 2026.)
- **For the shared owner, not this stage.** The owner's summary of Preface II
  gives "bore" for *sustinuit* (section 3.9). The study's rendering is
  "awaited", with "carried" as the second sense. (Its owner revised it on
  9 December 2026; see the revision of that date below.)
- **Provenance header of `source-dispositions.toml`.** It records iterations
  0 and 1 of the first run's registration and not the re-pins of its iteration
  2 (bindings 39, 46, 58, 81 and 109). The file is source registration's; the
  header should name that iteration and this one when the rows are re-pinned.
- **For the study author, not research.** The Eusebius scholium 033-2
  observation belongs to the study's text and is not repaired here.
- **Not changed.** No chronology input or output, no corpus file, no
  `review-dependencies.toml` path (checked against this record and still
  complete: the owner, the registry and the inventories this stage read are
  listed; the newly read sources are reached through their bindings).

Outcome, 8 December 2026 (source-registration stage, iteration 0 of run
`03c1de71eac2736a`), done by a Claude Code harness subagent (model
`claude-opus-5-5`, provider `claude`):

- **Bede, *Homiliae*, PL 94, registered.** The research scratch bytes were
  re-hashed (3,881,238 bytes, SHA-256 `518df376…`) and match the Internet
  Archive's own size, SHA-1 and MD5 for the file. The volume's title pages,
  read in the text layer, print 1862 (Paris, Migne), not the 1844 of the item
  metadata. Registered as a new edition of the library's existing work
  `work.bede.homiliae-evangelii` (`edition.bede.homiliae-evangelii.1862-migne-pl-94`),
  with the whole-volume OCR kept as a tracked public-domain artifact and
  entered as a container in the containment inventory (partial: only the
  genuine homilies are entered; the volume's other works are listed in its
  `unresolved` note and were not checked). Homilia prima of Liber primus was
  read whole again at lines 540–913, and every use `interpretations.md`
  makes of it (1:27, 1:32–33, 1:34, 1:35, 1:36, 1:38, including *ejus semper
  obsequiis omnia corporis nostri membra mancipemus* and *ut fiat nobis
  secundum verbum ejus*) was found there. Bound as binding 123 (reception).
  English: the library holds Bede's homilies in English only for homily I.4,
  in a restricted modern delivery. An Internet Archive search for an English
  of the homilies (2026-12-08, 19:12Z; queries on the title *homilies* with
  the creator *Bede*, on *homilies on the gospels* with *Bede* or *Beda*, and
  on *bede homily annunciation english*) returned no item, and a further query
  timed out; the search was not complete. No public-domain English of
  Homilia I.1 was identified, and none was acquired.
- **Advent-wreath state of 8 December 2026, registered from context
  resolution's receipt.** The page changes from request to request: three
  fetches by this stage at 19:05Z returned 58,161, 58,156 and 58,175 bytes
  with three other digests (a rotating sidebar), and nos. 1509–1540 read the
  same in each; they were hashed and deleted. The state context resolution
  read could therefore not be fetched again, and its bytes were not handed
  on, so this stage did not recompute its hash or size. It is registered as
  restricted, with context resolution's SHA-256 and size stated as theirs
  (`edition.catholic-church.de-benedictionibus.2026-12-08-catholic-culture-1989-us-transcription`),
  and bound as binding 124 (context). The 7 December state remains the
  evidence for the `advent-wreath` row.
- **Re-pins.** The changed uses were reread at their loci before the pins
  moved: Rupert III.6 in the PL 170 OCR (*fideles ejus in terra cordis nostri
  coelesti doctrina depluunt*, line 4229); Bernard 4.8 in its verified passage
  (*Exspectamus et nos, o Domina*; *Aperi, Virgo beata, cor fidei, labia
  confessioni, viscera Creatori*); Jerome on 7:14 in his verified passage
  (*o domus David, nunc a te appelletur Emmanuel*, then *potest intelligi et
  vocabit*). The other changed bindings (Guéranger 32, *De civitate Dei* 38,
  *Super Romanos* 54, Lapide on Romans 55, Aquinas Parma XIV 58, Ambrose 67,
  Bede on Luke 70) changed only by loci keys or by dropping Reading 2, and
  their rows' reasons were checked against those changes. The Aquinas
  *In Isaiam* rows now say they serve Reading 3 only. Every row of
  `source-dispositions.toml` carries its binding's current digest, and its
  provenance header now names the first run's iteration 2 and this stage.
- **Athanasius lead (binding 103).** Its context said the OCR had not been
  read; it now says the first run did not read it and that the revision's
  reading is bound as binding 111. It stays a catalog-only lead.
- **New rows for bindings 110–124.** Before pinning, each new binding's
  context was checked against its source: Chrysologus 140–144 (PL 52 OCR,
  lines 44588–45628), Sicard V.3, Amalarius IV.30, Augustine's *Quaestiones*
  II.1, Alphonsus pp. 54–55, the PL 57 appendix sermon (*Hodie impleta est
  illa prophetia*), and the Honorius and Beleth negative searches (replayed by
  validation). Deferred: Chrysologus 140–144 and Bede's homily (Luke
  1:26–38), Athanasius (Psalm 88:1–5, 27), Augustine (Luke 1:13–20), Sicard
  and Amalarius (Scripture reach unresolved), Alphonsus (Isaiah 45:8; no
  standing record). Rejected for the Catena: the PL 57 appendix sermon, whose
  attribution the editor doubts. Not commentary: the two negative searches,
  the four *sustinere* verse bindings and the new Advent-wreath state.
- **No passage was admitted and no Catena edge was added.** The new
  commentary is uncorrected OCR (or a remote OCR) with no checked
  transcription; each deferred row names what is still needed.
- **For owners outside this stage.** The author-standing registry has no row
  for Alphonsus Liguori (used as support only) or Peter of Celle (not used).
  The shared owner's summary of Preface II (*sustinuit* as "bore") is still
  the owner's to reconcile (section 3.9). (Both were acted on before the
  second revision run: the registry has a row for Alphonsus, Peter of Celle
  still has none, and the owner's summary now follows the Latin.)

Revision of 8 December 2026 (research stage, iteration 1 of run
`03c1de71eac2736a`, after the research review). What this stage changed, and
what source registration has to do:

- **Amalarius's censure (RES-015).** `src/sources/inventories/author-standing-v1.toml`
  records a censure of Amalarius of Metz by a synod held at Kiersy (Quierzy)
  in 838, for his opinion concerning the signification of the parts of the
  divided Host at Mass. Iteration 0 omitted it and used him as support for
  Reading 3. The censure is now recorded in section 3 and in the standing
  paragraph of `interpretations.md`, which count three censured writers. He
  is withdrawn from Reading 3's inference, its Entrance antiphon row, its
  moral sense, the *aperiatur terra* comparison and the editor-synthesis
  paragraph. His role in sections 3.6 and 3.8 is context only (*Rorate* sung
  as the Advent Vespers versicle), with no interpretive use. The application
  to the faithful's hearts rests on Rupert alone (PL 170 OCR, line 4229,
  reread: *fideles ejus in terra cordis nostri coelesti doctrina depluunt*),
  as support that does not carry it; the moral sense stays [synthesis].
- **The Romans doxology (RES-016, advisory).** Section 8's second-reading
  note now states what the generated row prints ("author and date
  uncertain") and its NABRE basis in `src/sources/chronology/orientation.yaml`.
  Reading 2 has a new limit, *Paul's doxology*. Chrysostom's attribution was
  reread in its verified passage (Hom. 27: "It is always a custom with Paul to
  conclude his exhortation with prayers and doxologies … And this he does
  here also"). Aquinas's was reread in the Corpus Thomisticum page for
  chapters 12–16, fetched again on 8 December 2026: its SHA-256 and size
  matched the registered artifact (`1c3db878…`, 220,864 bytes), and at
  cap. 16 l. 2 the apostle *finit epistolam cum gratiarum actione* and glosses
  *Evangelium meum* as *quod ego praedico*. The restricted bytes were deleted
  after reading. No chronology record or annotation changed.
- **Re-pin.** Binding 114 (Amalarius, *Liber officialis* IV.30) has a new
  context, and the reason on its disposition row
  `amalarius-liber-officialis-iv-30` now says he is censured and used as
  context only. The row's `binding_sha256` must move to the binding's new
  digest. Its disposition (`deferred`) and missing criteria are unchanged. No
  other binding changed, no source was added or registered, no passage was
  admitted and no Catena edge was added.

Outcome, 8 December 2026 (source-registration stage, iteration 1 of run
`03c1de71eac2736a`), done by a Claude Code harness subagent (model
`claude-opus-5-5`, provider `claude`):

- **Amalarius re-pinned.** *Liber officialis* IV.30 was reread in the
  tracked PL 105 OCR (re-hashed: SHA-256 `f6438466…`, 4,071,455 bytes, as
  registered), lines 131939–132110: *Rorate* is the versicle *qui canitur in
  vespertinali officio*; *ipsi perfecti sunt coeli … de Incarnatione Domini*;
  *aperta est terra, uterus scilicet sanctae Mariae virginis sine damno
  virginitatis*; *nunc multa corda fidelium ad vocem praedicatorum calefiunt,
  et germinant fidem rectam*. Binding 114's new context and the row's reason
  agree with that text and with the censure in the author-standing registry.
  The row `amalarius-liber-officialis-iv-30` now carries the binding's current
  digest; it stays deferred with no Scripture extent, because he expounds the
  versicle as sung in the Office.
- **Every other pin checked.** All 130 rows were compared with the current
  binding digests, source IDs and fingerprints; only the Amalarius row
  differed. No source was registered, since none was newly read: the Aquinas
  page fetched again by research matched the registered restricted artifact.
  No passage was admitted and no Catena edge was added.

Revision of 9 December 2026 (research stage, iteration 0 of the second revision
run `de812c4c88951050`). What this stage changed, and what source registration
has to do:

- **RES-017.** `interpretations.md` no longer credits Bernard with Mary's
  having read Isaiah 7:14, which only Ambrose and Bede say, nor Rupert with
  reading *aperiatur terra* of the faithful's hearts (section 3.7 and the
  Rupert row in 3.6 likewise). Bernard's binding (43) has a new context
  stating what 2.11 says and does not say. Rupert's binding (34) already said
  it correctly and is unchanged.
- **RES-018.** Honorius's Annunciation sermon and Peter of Celle's Sermo VI,
  each now read whole, have bindings of their own (125 and 126), and the
  negative-search bindings 115 and 116 describe the searches only; 115's
  wrong locus (line 114837, the index) is corrected in 125 to lines
  71256–71676. Suggested rows, for source registration to settle against the
  source: Honorius (125), `deferred` or `rejected`, relationship
  `direct-exegesis` (a festal sermon retelling the Annunciation), scripture
  extents Luke 1:26–33 and Isaiah 7:14 (quoted without comment on the sign),
  missing criteria `verified-transcription`, `passage-record` and a page-image
  collation, and a reason that names him an ecclesiastical writer, read and
  not used; Peter of Celle (126), `deferred`, relationship `direct-exegesis`
  (the sermon expounds Isaiah 7:14 as its theme), scripture extent Isaiah
  7:14, missing criteria `author-standing`, `work-registration` (PL 202's
  container entry names only Beleth's Summa), `verified-transcription` and
  `passage-record`. Neither supports a reading.
- **Two passages read from discover.** Augustine, *Quaestiones in
  Heptateuchum* 4.19 (binding 127), and Ambrose, *De Abraham* II.49 (binding
  128), both verified passages. Each is an analogue on another text (Numbers
  11; Genesis 15) that cites Luke 1:34; Augustine is added to the Luke 1:34
  difficulty in `interpretations.md`, Ambrose is recorded and not cited. Rows
  with `relationship = "analogue"` and their own Scripture extents
  (Numbers 11:21–23; Genesis 15:7–8) are for source registration to decide.
- **Re-pin.** Bindings 43, 115 and 116 have new contexts; 125–128 are new.
  The provenance header now records the first revision's research iteration 1
  (binding 114) and this stage (the research review's observation).
- **Preface II and standing.** Section 3.9, section 9 and `interpretations.md`
  follow the owner's revised summary; `production-review.md`'s 8 December
  note on the owner carries a dated remark. Alphonsus Liguori's new row is
  recorded (section 3.6).
- **For the study, concise study, homily and manifest, not research.** STU-017
  (the Preface note and map row, and the near phrase in three study sections),
  STU-018, STU-019 (section 10 gives what is and is not verified), STU-020,
  SYN-009 and HOM-001. Chrysostom's Homily 27 passage ends before the lemma on
  Romans 15:1, which bears out STU-018.
- **Not changed.** No chronology input or output, no shared owner, registry,
  inventory or corpus record, and no `review-dependencies.toml` path: the
  sources newly read are reached through their bindings.

Outcome, 9 December 2026 (source-registration stage, iteration 0 of the
second revision run `de812c4c88951050`), done by a Claude Code harness
subagent (model `claude-opus-5-5`, provider `claude`):

- **Re-pins.** Each changed binding was reread at its locus before its row
  moved. Bernard, *Missus est* 2.11, in its verified passage: *apertissime
  Isaias declaravit de Virgine et Deo, Gabriel tandem exhibuit ipsam,
  Virginem salutando*; nothing there says Mary had read the prophecy, and the
  admitted row's reason now says so. The Honorius and Beleth negative-search
  rows (115, 116) now describe the searches alone and point to the sermons'
  own rows; their zero-result receipts are replayed by validation.
- **Honorius, *In Annuntiatione* (binding 125).** Read whole in the PL 172
  OCR (SHA-256 `2ebfcb5f…`, as registered), from its heading at line 71256 to
  *Dominica de Passione Domini* at line 71677; line 114837 is the volume's
  index of the Speculum sermons. The binding's account holds: Luke 1:28 and
  1:31–33 quoted, the Visitation and Joseph's dream, the figures of the virgin
  birth (among them Gideon's fleece), Isaiah 7:14 quoted and not expounded, no
  Isaiah 45:8, nothing on the sign or on Mary's question, then Mary of Egypt.
  Row `honorius-speculum-in-annuntiatione`: deferred, `direct-exegesis`,
  extent Luke 1:26–33, missing `verified-transcription`,
  `natural-excerpt-boundary` and `passage-record`. Isaiah 7:14 is not given an
  extent, against research's suggestion, because he quotes it without
  expounding it.
- **Peter of Celle, Sermo VI (binding 126), corrected.** The PL 202 OCR
  (SHA-256 `22b781bf…`, as registered) was read from the sermon's heading at
  line 47029. Line 47257, where research stopped, is a running head ("SERMO
  VII. — IN VIG. NATIV. DOMINI", over column 654); the sermon continues to the
  heading of Sermo VII at line 47392. Its second half treats the sign of
  Isaiah 7:11–14 and reads Luke 1:34 as faith asking how for obedience, not
  from distrust; research's "no comment on the sign" did not hold. Binding
  126's locus and context, and the rows in sections 3.5 and 3.7, were
  corrected. Row `peter-of-celle-sermo-vi`: deferred, `direct-exegesis`,
  extents Isaiah 7:11–14 and Luke 1:34, missing `author-standing`,
  `work-registration`, `verified-transcription`, `natural-excerpt-boundary`
  and `passage-record`. He remains unused.
- **Not registered: Peter of Celle's sermons as a work.** Registering them on
  the library's pattern for a constituent of a Migne volume (work, edition and
  a segment over the PL 202 OCR) also requires the PL 202 entry in
  `src/sources/inventories/source-containment-v1.toml` to list the
  constituent, or `make check-sources` refuses the segment. That inventory is
  a review dependency of other providers' leaves, so this stage did not edit
  it; `work-registration` stays a missing criterion.
- **Admitted as analogues.** Augustine, *Quaestiones in Heptateuchum* 4.19
  (binding 127), and Ambrose, *De Abraham* II.49 (binding 128), were reread
  in their verified passages and already carry Catena edges (Numbers
  11:21–23 with Numbers 20:10–12, Luke 1:18–20 and 1:34–35; Genesis 15:7–8
  with Luke 1:34). Both rows are `admitted` through those passages. No new
  passage or edge was written.
- **Retrievals of 9 December 2026.** The Bede *In Lucam* wikitext research
  fetched again was re-hashed here (973,336 bytes, `116db0ca…`) and matches
  the registered remote artifact. An Internet Archive search at 12:14:57Z
  (`title:(homilies on the gospels) AND creator:(bede)`) returned no item, so
  no English of Bede's homilies was found or acquired. A fetch at 12:15:14Z of
  a Saint Louis University liturgy page for this Sunday (2020) returned an
  HTTP 403 challenge page (5,127 bytes); its content was not reached, it is
  not evidence, and nothing is registered. The secondary web pages research
  saw for the CCSL 122 number of Bede's homily (section 10) were not
  identified by URL or retained, so they cannot be registered; the number
  stays unverified there.
- **English for the new rows.** None was sought: neither sermon is used, and
  the two admitted analogues keep the English links their Catena records
  already have (Ambrose) or lack (Augustine).
- **Checks.** The `source-dispositions` handoff check and the research-phase
  check pass. In the shared working tree, `tools/source-library validate`,
  `source-reader structure --strict` (and `--check`) and `make check-sources`
  stop on a binding of another leaf under concurrent revision, not on this
  leaf; on a copy of the committed tree with only this leaf's research records
  changed, the library validates and the strict source projection is
  generated and checked current.

Revision of 10 December 2026 (research stage, iteration 0 of the third
revision run `5b57cb77a7471c9a`). What this stage changed, and what source
registration has to do:

- **RES-019.** `interpretations.md`'s Prayer after Communion rows in Readings
  1 and 3, which rendered the prayer's first clause in English, and Reading 2's
  row on its last clause, now describe what the prayer asks, keyed to the
  Latin. Section 9 now says only what was checked: the approved English was not
  read and nothing was compared with it (section 3.9).
- **RES-020.** The Entrance antiphon row of Reading 2 no longer says the
  registry has no standing record for Alphonsus Liguori; the registry's row
  `alphonsus-liguori` records him as a Doctor (1871). In
  `source-dispositions.toml` the row `alphonsus-novena-of-christmas-iii`
  (binding 117) drops the same clause and the `author-standing` criterion, and
  keeps its other grounds: a devotional application rather than an exposition,
  uncorrected OCR of a translation, and no checked transcription, excerpt
  boundary or passage record. Binding 117 is unchanged, so the row's pin
  stands. Source registration should confirm the row against the binding.
- **The Solemn Blessing.** Reading 2's row describes the second invocation
  from *in caritate efficaces*, as the owner's corrected row does, and says
  that the study's second interpretation does not take it up (the
  study-review observation). Section 3.9 records the Latin.
- **Honorius (binding 125).** Its context now names the furnace (Daniel 3)
  and Daniel's sealed den (Daniel 14), which the sermon's list of figures has
  after the stone cut without hands (PL 172 OCR, lines 71467–71504, read
  again). The research-review observation is borne out. The negative finding
  stands: no *Rorate*, no Isaiah 45:8. The binding has a new digest; the row
  `honorius-speculum-in-annuntiatione` needs it, and its reason should be
  checked against the fuller list.
- **New bindings 129–142**, all verified passages already in the library,
  read here: Cyril on Isaiah 1.4.21 and 4.2.17–19 (129–132), Chrysostom on
  Isaiah 7.5–7.6 (133–134), Lapide on 2 Kings 7:12–16 (135–138), Lapide on
  Isaiah 45:8 and the synopsis of Isaiah 7 (139–140), and the *Apologia David
  altera* 23 and 30 (141–142). Each needs a disposition row. Suggested, for
  source registration to settle against the source and the existing Catena
  edges: Cyril 1.4.21 (Isaiah 7:13–16), 4.2.17 (Isaiah 45:7–8) and 4.2.18
  (Isaiah 45:8), and Chrysostom 7.5 (Isaiah 7:11–14) and 7.6 (Isaiah
  7:14–16), `direct-exegesis` of an appointed verse, read and not used in a
  reading; Lapide on 2 Kings 7:12–16 and on Isaiah 45:8, `direct-exegesis`,
  support (on 2 Kings 7:14 he holds what his Hebrews 1:5 passage, already
  bound, holds); Cyril 4.2.19 (Isaiah 45:9–10) and the Isaiah 7
  synopsis, read and not used, with no exposition of an appointed verse; the
  *Apologia* 23 (2 Samuel 7:12–13 cited, of the Church) and 30 (Isaiah 7:14
  quoted only), read and not used. None is cited in the study or the homily.
- **Readings 1 and 3 and the new Fathers.** Cyril and Chrysostom agree with
  Reading 1's Communion row (the sign addressed to the house of David) and
  with Reading 3 (a sign above nature, God's act, the earth's sprout born of a
  woman); Cyril also addresses Reading 3's difficulty that Isaiah 45:8 is said
  to Cyrus. They are recorded in sections 3.6, 3.7 and 7 and in
  `interpretations.md` (*Revision of 10 December 2026*) and are not added to a
  reading's carriers in this revision, which repairs standing findings; the
  readings stand on the Fathers already cited.
- **To register.** (1) The USCCB readings page state of 10 December 2026
  that `research/context.md` lists (56,592 bytes, SHA-256
  `3f663810b3727c9591b4e399789a0b46e3cdb3d6411f893204e966ca17fa4d41`;
  restricted), read by context resolution; bind it as context beside the
  registered state of 3 December. (2) The Internet Archive capture of the
  Saint Louis University page *Thoughts from the Early Church*, Fourth Sunday
  of Advent B, 20 December 2020 (section 10: 14,302 bytes, SHA-256
  `5c67bbd9f6fed4e2730f67717936d0ce698bf258521908e8b1df8472e5bb9b35`;
  restricted, a New City Press copyright of 1993), as metadata only, bound as
  an unverified secondary lead for the critical number of Bede's homily
  (I.3, "CCL 122, 14-17"), not as a reception witness. The 2002 Missal fetched
  here matched its registered artifact and needs nothing.
- **Context record.** `research/context.md` said in four places that the
  shared owner's blessing row gave *sollicitos*; the owner was corrected after
  resolve-context wrote it, and those places now say so.
- **Not changed.** No chronology input or output (the record and annotations
  were regenerated for the owner's hash before this run, and this stage
  changed no input); no shared owner, registry, inventory or corpus record.
  `review-dependencies.toml` now also lists
  `src/sources/commentary/held-passage-review.yaml`, read for the negative
  result on Alphonsus's newly reviewed units.

Outcome, 10 December 2026 (source-registration stage, iteration 0 of the
third revision run `5b57cb77a7471c9a`), done by a Claude Code harness
subagent (model `claude-opus-5-5`, provider `claude`):

- **Honorius re-pinned (binding 125).** The sermon's list of figures was read
  again in the PL 172 OCR (SHA-256 `2ebfcb5f…`, as registered), lines
  71440–71510: after the stone cut without hands (Daniel 2) come the three
  youths in the furnace (Daniel 3: *Sic Spiritus sanctus beatam Virginem suo
  igne interius illuminans fecundavit*) and Daniel's den sealed with the
  king's ring (Daniel 14: *Sic Christus, non … virginei pudoris
  signaculo*, the OCR damaged at the verb), then the margin note *De Maria Aegyptiaca*. The binding's new
  context holds. The row `honorius-speculum-in-annuntiatione` carries the new
  digest, and its reason names the two figures with their chapters. Its
  disposition, extent and missing criteria are unchanged.
- **Alphonsus confirmed (binding 117).** The row
  `alphonsus-novena-of-christmas-iii` as research edited it agrees with the
  unchanged binding and with the Grimm text (lines 2499–2525: *Drop down dew,
  ye heavens*, with the footnote *Rorate, coeli … Isa. xlv. 8*), and with the
  registry row `alphonsus-liguori` (doctor). Its pin stands.
- **Rows for bindings 129–142, all admitted.** Each bound passage is a
  verified record in the library with an existing Catena edge in
  `src/sources/commentary/fragment-loci.yaml`, and each binding's context was
  checked against the passage text at the clauses it reports (for example
  Chrysostom 7.5, *Ἐὶ δὲ μὴ παρθένος ἦν, οὐδὲ σημεῖον ἦν*; Lapide on 2 Kings
  7:14, *De fide ergo est hunc locum intelligi de Christo*; Lapide on Isaiah
  45:8, *De Quinque hæres. cap. IV*). The rows admit them through those
  passages, with the edges' extents: Cyril 1.4.21 (Isaiah 7:13–16), 4.2.17
  (45:7–8), 4.2.18 (45:8) and 4.2.19 (45:8–10); Chrysostom 7.5 (7:11–14) and
  7.6 (7:14–16); Lapide on 2 Kings 7:12, 7:13, 7:14 and 7:15–16, on Isaiah
  45:8 and on the synopsis of Isaiah 7 (7:1–25); the *Apologia David altera*
  23 (2 Kings 7:12–13, with 3 Kings 3:5–12 and Psalm 126:1) and 30 (Isaiah
  7:14, with Hosea 13:7–8). All are `direct-exegesis` except *Apologia* 30,
  which quotes Isaiah 7:14 against an objection to the Incarnation without
  expounding it and is recorded as `doctrinal-illumination`. The Lapide rows
  on 2 Kings 7:13 and 7:15 note that the Lectionary omits those verses.
  No new passage or Catena edge was written.
- **Binding 132 corrected.** Its context said that Cyril 4.2.19 says nothing
  more of Isaiah 45:8. The passage opens on the closing clause of 45:8 in the
  Septuagint (*Ἐγώ εἰμι Κύριος ὁ Θεὸς ὁ κτίσας …*, "I am the Lord God who
  created you"), which he reads of the Son's self-emptying, before 45:9–10;
  the Catena edge's 45:8–10 is right. The context now says so and says that
  he has nothing on the dew, the clouds or the sprout. The study's use is
  unchanged (read and not used).
- **USCCB readings page, state of 10 December, registered (binding 143).**
  This stage fetched the page again at 15:12:37Z and received the same 56,592
  bytes (SHA-256 `3f663810…`) context resolution read. Read here: Fourth
  Sunday of Advent, Lectionary 11, the five citations, the response locator
  (2a), no "Or" alternative and the copyright notice. Registered as edition
  `edition.united-states-conference-of-catholic-bishops.daily-readings.2026-12-10-page-for-2026-12-20`
  with a restricted artifact, no payload retained, and bound as a
  currentness control beside the state of 3 December, which remains the
  evidence. Row `usccb-readings-2026-12-10`: not commentary.
- **Saint Louis University page registered (binding 144).** The research
  scratch bytes were re-hashed (14,302 bytes, `5c67bbd9…`, as the receipt
  says) and read: the excerpt runs from the homily's opening (*Exordium
  nostre redemptionis* in the PL 94 OCR, line 548, which the English follows)
  to Christ's reign in the hearts of the elect and in the heavenly homeland
  (Luke 1:26–33), under "Homily 3 on Advent: CCL 122, 14-17", credited to
  Edith Barnecut, New City Press 1993, *Journey with the Fathers*, Year B,
  pp. 16–17. Registered as a new work under `saint-louis-university`, with
  the Internet Archive capture as a dated edition and a restricted artifact,
  and bound with the role `bibliographic`: an unverified secondary report of
  the critical number (section 10), not a reception witness. Row
  `slu-thoughts-from-the-early-church-bede-ccsl-report`: rejected as a
  Catena candidate (`redistribution-rights`, `controlling-edition`,
  `passage-record`; extent Luke 1:26–33). It is the only English of Homilia
  I.1 this revision met; it is restricted, and no public-domain English was
  sought further.
- **Retrievals (section 5).** The 2002 Missal fetched by research on
  10 December was re-hashed here and matches its registered artifact; nothing
  is registered for it. The Saint Louis 403 pages and the Rochester 404 page
  are not evidence and are not registered.
- **Checks.** The `source-dispositions` handoff check passes (150 rows over
  144 bindings), as does the research-phase check in source mode with
  `--require-source-dispositions`. `tools/source-library validate` passes. The
  strict source projection was generated and checked current; a first check
  drifted only on a record another revision was registering in the shared
  tree at the same time, and a second generation and check were current.
  `make check-sources` stops at `check-publication-inventories`: the Claude
  publication inventory's hashes are stale for this leaf's research files,
  for the 1962 Advent IV leaf under concurrent revision and for files changed
  by the owner correction already committed; refreshing that inventory is not
  this stage's. Its other targets (containment, commentator inventories,
  commentary corpus, Catena accounting, chronology and generated documents)
  pass. The source-family migration check reports stale GPT inventory rows
  and a stale catalog snapshot; neither is this leaf's to settle.
