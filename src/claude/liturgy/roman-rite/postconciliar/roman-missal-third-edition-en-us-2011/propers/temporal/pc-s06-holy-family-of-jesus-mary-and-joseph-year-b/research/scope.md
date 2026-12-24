# Research scope — `PC-S06-B`, The Holy Family of Jesus, Mary and Joseph, Year B

Research stage of `proper-study` v24, run `87e69df1bbc191a8`, 23 December 2026,
iteration 0, seeded at commit `3e73679d11e48be8cf0720b93dc8f890823ca5c9`. Done
by a Claude Code harness subagent (model `claude-opus-5-6`, provider `claude`).
It continues two unfinished runs: the v22 run `d970b2ffa223b599` of 16 December
(model `claude-opus-5-5`) and the v23 run `58f4a59d93749888` of 23 December
(model `claude-opus-5-6`). Their readings of the sources are kept under their
dates; what each run added or corrected is listed at the end of section 1.
Iteration 1 of the same stage, on the same date and by the same model, repaired
the reasoning records after the first research review of this run, which asked
for changes. Iteration 2, begun the same evening, repaired one report, Basil on
the sign of Luke 2:34, after the second. The third research review accepted the
research with advisories. Iteration 3, on the same date and by the same model,
followed the first review of the study, which sent one finding back here.
Iteration 4, on 24 December, followed the fourth research review: it read every
bound author again, compared the texts at every appointed verse and added the
Church's teaching on husband and wife. The fifth review asked for one change, in
the report of Pius XI. Iteration 5, on the same date and by the same model, made
it and read again every text of Church teaching that the records cite. The sixth
review accepted the research with advisories. Iteration 6, on the same date and
by the same model, followed the second review of the study, which found two
wrong entries in the comparison of the texts. It corrected them and checked
every other entry. No review has yet accepted the research as it now stands.
This record states what was read, where, in what form, and what was not read.
Text control is in [`../propers/verified.md`](../propers/verified.md) and the
[owner](../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md),
which this stage read and did not change; the identity in
[`../instance/manifest.md`](../instance/manifest.md); the reasoning in
[`interpretations.md`](interpretations.md); source use in
[`source-bindings.toml`](source-bindings.toml).

`research/context.md`, as corrected on 23 December and again for the v24 run, was
read whole and is followed here. Iteration 2 of the research added Psalm 128:3 to
its differences of text and brought its last section up to date. On 16 December its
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
the Missal antiphons and orations, Sirach, Psalm 128 and Colossians 3:12–21; the
Year B readings and psalm, both Alleluia verses and the Gospel are "no text
held" in the calendar's finding aid, so that comparison did not test them. A
literal search of eight liturgical commentators' text layers for the
Purification, the Holy Family, the Gospel's incipits and the Communion antiphon
(section 3.11) went further.

What was read is listed in section 3 and bound in `source-bindings.toml`. Of the
held leads, these were not opened: Hugh (restricted), Rabanus and Alcuin on
Genesis, Jerome's *Hebrew Questions*, Bede *In princ. Gen.* (read at these
verses in iteration 4), Augustine's *Quaestiones in Heptateuchum* and
*Quaestiones evangeliorum*, Gregory's homilies, Cassiodorus, Peter Lombard,
Prosper, Theophylact, Ambrosiaster on Colossians, Origen's homilies except
Homily 17 on Luke, Theodoret except on Psalm 104, and Lapide on Colossians 3,
Hebrews 11 and Genesis, and on Luke 2 except at vv. 32, 35, 38, 39 and 51
(section 4). The readings each rest on Fathers and Doctors who were read; the
unopened leads are named so that a reviewer can see what a negative statement
here does not cover.

**What the v23 run added or corrected, 23 December.**

- *Read for the first time:* the *Catena aurea* on Luke 2:22–40; Ambrosiaster,
  *Quaestio* 77; Bellarmine on Psalms 104 and 127; Athanasius and Eusebius on
  both psalms; Theodoret on Psalm 104 (context only); Chrysostom's Homily 1 on
  Hebrews; Haydock on Psalm 104; First Paralipomenon 16; the Greek of Sirach 3,
  Psalm 104 and Baruch 3.
- *Corrected from the context:* the sung verses of Psalm 105, the Genesis
  titulus, the source of the shorter Colossians, and further places where the
  study text and the proclaimed text part.
- *The first review's findings, as answered in the v23 run.* RES-001: *Notitiae*
  44 and the ICEL Antiphonary, on which the owner's conclusions rest, are now
  bound. RES-002: the occasion of
  Psalm 104 is discussed in section 8. RES-003: Reading 3 no longer credits the
  first reading with the day of tribulation, which is Vulgate 3:17b and unread.

**What the v24 run added or corrected, 23 December.**

- *Witnesses read again.* Every witness marked *carrier* in section 3, and the
  supports that a reading names, was opened again and compared with what this
  record and `interpretations.md` say of it: the tracked passages, Bede's *In
  Lucam* on 2:16–17 and 2:22–40 and his Homilies I.6 and I.15, Cyril's Sermon
  III, the *Catena aurea* on 2:33–40, Aquinas on Hebrews 11, and Guéranger's page. They
  say what the records said, except as follows.
- *Chrysostom, Homily 8 on Colossians*, goes on from "be ye thankful" (3:15) to
  parents whose children die. He calls a mother who gives thanks a daughter of
  Abraham, and much later sets the child of another, who grieves, beside Isaac.
  The earlier records had missed this and gave the join of Colossians to
  Abraham's offering as the editor's only. It is now credited to him, in Reading
  3.
- *Chrysostom on Abram's fear.* Reading 3 had credited Homily 36 on Genesis with
  a fear that tests Abram's faith before the promise. He explains "Fear not" by
  the wealth Abram had just refused; the pain he describes is over
  childlessness. The trial of Abraham's endurance is in Homily 45. The row is
  corrected.
- *Chrysostom on Psalm 127* had been read in section 3 only. Sections 1, 2 and 4
  were read and bound. They agree with what was reported, and section 4 speaks
  directly of those who fear God and have no children, which Reading 1 had
  rested on Hilary and Bellarmine.
- *Lapide on Baruch 3:38* cites Hebrews 1:1 in his comment on the verse, for the
  love shown in the incarnation. He does not say that Paul has Baruch in view
  (section 14), and the join of the Communion antiphon to the Year B Alleluia is
  the editor's.
- *Reading 3 and the shorter Gospel.* The table said that the Prefaces and the
  Communion antiphon set the child's growth beside the cross. None of them names
  the cross. The row is corrected.
- *Psalm 127's setting.* Bellarmine and the notes Haydock reports place it with
  the exiles' return. Section 8 now says so.
- *Differences of text* found by context resolution (Genesis 15:1 and 15:2, Sirach
  3:15, Psalm 105:6, Colossians 3:12, the verb of Luke 2:38) are in
  `propers/verified.md`, and every use of those verses was checked (section 7).
- *The prayers* are described in the owner's present words, here, in
  `interpretations.md` and in `chronology-inputs.toml`, and the United States
  altar book is bound.
- *The three findings* were checked again. RES-001 and RES-003 are repaired:
  *Notitiae* 44 and the Antiphonary are bindings 103 and 104 with their own
  rows, and no record credits the first reading with anything in Vulgate 3:17b.
  RES-002 is answered in section 8, where First Paralipomenon 16 was read again.
- *The sweep* of this section was run again for every passage and for the
  formulary (hashes in the stage's result notes). It listed the same works, and
  again no commentator's locus shared an element with this Mass.

**What iteration 1 of the v24 run repaired, 23 December.** The review found the
texts, branches, sources and chronology sound and five faults in the reasoning.
The witnesses were read again at each place before the records were changed. Two
sources that the library held were added for the last point below: the Greek of
two scholia, and Jackson's English of Basil's letter.

- *Lapide on Baruch 3:38* (RES-001). `interpretations.md`, `propers/verified.md`
  and this section now say what section 14 says.
- *Lists of names* (RES-002). Each author is credited with his own clause: on
  the purification (Bede of Son and mother; Ambrose and Cyril of the Son), on
  Psalm 128 (Chrysostom and Bellarmine do not deny that household goods are
  promised), on the sword, and on Joseph's fatherhood, where Bede's first reason
  had been left out.
- *Two difficulties not tested* (RES-003). Hebrews 11:17–18 and the question how
  honour to a father bears on sins are in the difficulty test.
- *Colossians 3:18–19* (RES-004) has its own entry, and Reading 1 says how the
  verse is to be handled.
- *The sign of Luke 2:34* (RES-005). The *Catena aurea* prints senses that this
  record had denied. Its row, section 7 and Reading 3 are corrected.
- *Three smaller points* (RES-006 to RES-008): the two mothers of Chrysostom's
  Homily 8 on Colossians, the clause of Cyril's Sermon III taken from Mai, and
  Basil's reason for one person who falls and rises.
- *Basil on the sword of Luke 2:35*, which the review did not raise. The records
  said that he gives Mary a "doubt". The bound English says "turbulence" and
  "separation"; "some doubt" is another translator's word for the same Greek.
  Reading 3, the comparison, the test, section 3.8 and section 7 item 4 now give
  what he says and both translations.

**What iteration 2 of the v24 run repaired.** The second review found one fault
that had to be repaired.

- *Basil on the sign of Luke 2:34* (RES-010). The records said that he reads the
  sign as the cross and stopped there. He begins with the cross, goes on to a sign
  as pointing to something strange and hidden, and ends with Christ as the sign
  that is opposed. His letter was read again from section 6 to its end, with the
  whole of scholium 086-1 in Greek and English, and Cyril, Bede, Ambrose and the
  *Catena* on the same words. Reading 3 (claim, evidence, inference, two rows of
  the element table, senses, limits), the comparison, the test, the rows of
  section 3.8 and section 7 item 9 now report the whole. The Greek of 086-1 is
  bound (binding 141).
- *Smaller points* (RES-011 to RES-015). The roles of Ambrose and Bede on Luke 2
  name Reading 2; Coxe's Augustine is described as abridged (sections 3.3, 3.4, 6
  and 8); Psalm 128:3 joins the list of differences of text; section 8 says how to
  describe the row for Genesis 15:1–6; the last section of `research/context.md`
  is brought up to date.

**What iteration 3 of the v24 run repaired and added.** The first review of the
study found that the records set out four explanations of the sword of Luke 2:35
and never said what the Church holds of Mary's faith. The sources it named were
read whole at the place, and so were the witnesses that the study's other
repairs need.

- *Mary's faith at the cross* (STU-004). The Catechism (nos. 149, 165, 493 and
  964) and Aquinas (*Summa theologiae* III, q. 27, a. 4) are read. Reading 3
  (claim, evidence, inference, limits), the comparison, the test and section 7
  item 4 now say that her faith did not fail, and leave open only what the sword
  was and how much she foresaw. Lapide on Luke 2:35 was read in support, and
  Origen's Homily 17 for context, because Aquinas and Jackson's note both name
  him.
- *Verses the records covered thinly.* Bede on Luke 2:23, 2:24, 2:29–32 and
  2:36–39, and on 2:46, 2:51 and 2:52 beyond the Gospel; Ambrose on 2:23 (the
  two senses of the opened womb), on 2:36–38 and on 2:51 (II.65–66); Cyril on
  2:24, 2:32 and 2:52; Aquinas on the purification and the presentation (III, q.
  37, aa. 3–4) and on Ambrose's *aperuit* (III, q. 28, a. 2); the Catechism,
  nos. 529 and 531–532; Bernard on 2:51.
- *Statements of absence corrected.* Bede is not the only author read who says
  that neither the Son nor his mother was bound by the law: Aquinas says it too.
  The duty of children to parents is drawn from Christ's example by Ambrose and
  Bede, though on 2:51 and not on the Presentation. Bede does set Genesis 15
  beside the Presentation, though for the birds of 15:9 and not for the promise.
- *Smaller points* (RES-016 to RES-020). Bede on 2:39 is credited with his own
  explanation of what Luke leaves out; Cyril's "sharp pain" is "pain" in Payne
  Smith; the order of Chrysostom's rebuke and the mother's answer is put right;
  Ambrose's words in II.59 are given as said of whoever comes to the temple, not
  of Simeon only; and what Augustine says on Psalm 104:5, a verse not sung in
  the United States, is marked as such.
- *The altar book* (binding 132) was opened for two adjectives. The first draft
  of the study described the example in the Collect, and the Father in the
  Prayer after Communion, with the same adjectives that the approved English has
  there. A description in original words must choose others; the owner's own
  descriptions do.

**What iteration 4 of the v24 run repaired and added.** Three reviews had each
found a new omission of the same two kinds, so both kinds were searched for from
end to end.

*First: an author's other words on the same verse.* For every appointed verse on
which a reading turns, and every author who carries or supports a reading there,
all his bound passages were read again, and each whole bound work (the homily,
the chapter, the lecture, the article) was searched for its other mentions of
the verse. The table of authors and verses is a scratch receipt. What it
changed:

- *Bede.* Homily I.15 on Luke 2:34 (RES-021): the fall of one who has known the
  truth and turns back, and the graver contradiction by false brethren who deny
  the cross by their deeds. *In Lucam* on 2:35 has a like word on those who fall
  from belief in the Church. *In Lucam* on 2:21 sets the faith of Genesis 15:6
  and Isaac, *filius promissionis*, beside the circumcision of Jesus. *In Lucam*
  on 2:43–44, 2:46, 2:48 and 2:51, with the two purposes at 2:46 kept apart
  (RES-024), and on Simeon's fear (2:25). Homilies I.10 (on 2:21) and I.12 (on
  2:42–52) were read whole and are added to binding 42.
- *Ambrose* and Bede call Joseph *simulato patri* (on 2:51), and argue from the
  word "soul" at 2:35. Ambrose's *Hexameron* 5.62, a lead until now, was read:
  on 2:24 the true sacrifice of Christ is chastity of body and grace of spirit,
  in the turtle and the dove. No reading needs it.
- *A second pass by the library's verse index.* For every appointed verse the
  passages that the index gives to these authors were compared with the
  bindings, because the first pass had missed places in works bound for one
  section only. It found, and iteration 4 read and bound, *De Abraham* I.18–19,
  62, 66, 71–72, 77 and 79 and II.53 (with the full text of both books
  searched); Augustine, *Civ. Dei* XVI.26, *De cons. ev.* II.14–24 and on Psalms
  66 and 97; Chrysostom's Homily 49 on Genesis; Aquinas, *Super Col.* 3, l. 3;
  Ambrose's *Hexameron* 3.52; Ambrosiaster's *Quaestiones* 50 and 117; Challoner
  on Hebrews 11:8 and 11:19; and Bede, *In principium Genesis*, on Genesis
  15:1–6 and 21:1–5. What they changed: Chrysostom says, with Aquinas, that
  Sarah's barrenness prepared for the Virgin's childbearing; Ambrose reads the
  offering of Isaac of Christ's passion and joins the birds of Genesis 15:9 to
  Luke 2:22–24, as Bede does; Bede himself takes the stars of the nations; and
  Augustine explains the silence of Luke 2:39 before Bede. Aquinas on Luke 2:52
  (III, q. 12, a. 2) is added beside the Catechism in Reading 1. Bernard on the
  same verse (*Super missus est* 2.10) and Ambrose's *De Ioseph* 9 and *De
  paradiso* 20 were read and not used.
- *Cyril.* Sermon IV names Israel's stumbling and rising at 2:34, and the limit
  on polemic now names him. Sermon III has him obey in our place. Sermon V says
  why Mary spoke of Joseph as father.
- *Aquinas.* *Super Heb.* 11, l. 3, had not been read: Sarah's conceiving a
  figure of the birth from the Virgin. The whole tracked text of the *Summa*
  III, qq. 27–39, was searched for these verses and names, and every place found
  was read: q. 28, a. 1, ad 1, and q. 29, aa. 1–2 (Joseph called father, and a
  true marriage), q. 36, aa. 3, 5 and 6 (Simeon and Anna; the stars of Genesis
  15:5 and the Magi), q. 37, a. 1 with ad 2 (his obedience to be imitated), and
  a. 3, ad 1–4 (a second explanation of the opened womb; presented for us).
- *Chrysostom.* The bond of love in Colossians 3:14; the word "weaker" in Homily
  10; the harmony of Abraham and Sarah in Homily 45 on Genesis; hard words on
  Israel in Homily 1 on Hebrews, against which a limit is now set.
- *Augustine, Hilary, Bellarmine, Basil, Athanasius, Eusebius, Titus,
  Ambrosiaster, Lapide, Challoner, Bernard and Guéranger* were read again and
  agree with what the records say. The words from which Augustine, Hilary and
  Bellarmine argue on Psalms 104 and 127, and which are not proclaimed, are now
  listed.
- *The Catechism.* The whole English text on the Vatican's site was searched for
  the appointed verses, for the names in them, and for the Presentation and
  Nazareth. Nos. 144–149 (RES-023), 489, 706, 1819 and 2570–2572 bring Abraham,
  Sarah and Isaac to Christ and to Mary; nos. 2214–2218 quote Sirach 3 and
  Colossians 3:20; nos. 472–473, 527, 575, 583, 618, 711, 725, 1642, 2204 and
  2374 touch the verses more lightly. *Lumen gentium* 56–58 was read for the
  Presentation.
- *Statements of absence* were checked against all of these. Those on the join
  of Abraham's promise to the childhood of Christ, on the household readings and
  on Mary and Abraham are corrected in section 6 and in `interpretations.md`.

*Second: the differences of text.* The four texts were compared at every
appointed verse of both sets and both forms (`propers/verified.md`, findings 1–6
and 9). Luke 2:35 (RES-022) and seventeen smaller places are added, and
`interpretations.md` has a table of the words from which authors argue and which
the assembly does not hear. The sentence that no reading rests on the study
text's wording is withdrawn.

*The Church's teaching on Colossians 3:18* (RES-025) was sought at the Vatican's
site: Leo XIII, Pius XI, the Second Vatican Council, John Paul II, Francis and
the Catechism, each read whole at the place (section 7, item 10). *The count of
rows in section 5* (RES-026) now goes by iteration.

**What iteration 5 of the v24 run repaired.** The report of *Casti connubii*
74–76 gave what Pius XI grants and left out what he maintains (RES-027). It now
gives both. The same fault, a text reported up to a point and dropped before the
condition or conclusion that follows, was looked for in every text of Church
teaching the records cite; each was read again from the start of its argument to
the end (section 5). What that changed:

- *Leo XIII and Pius XI.* Reading 1 adds the mutual duties with which Leo XIII
  begins and the "in all things" with which he ends. For Pius XI it adds the
  liberty that he forbids, the wife's chief place in love, her directing the
  family if the husband neglects his duty, the "certain inequality" of no. 76
  and the proviso of no. 77. The statement that *Casti connubii* does not cite
  Colossians is corrected: note 24 cites Colossians 3:19.
- *The later teaching.* John Paul II keeps the word "head" and explains it by
  the husband's giving himself up. Francis's quotation of him is given to its
  end, the mutual subjection. The parents' authority in *Familiaris consortio*
  21 is one they cannot give up. The Council says nothing of headship in
  *Gaudium et spes* 48–50, and Reading 1 says so.
- *The Catechism.* No. 532 is reported to its end, with Holy Thursday and Adam's
  disobedience; no. 2218 with its "as much as they can"; no. 473 with the union
  to the Word; nos. 149 and 964 with their conclusions; no. 2571 as speaking of
  Abraham's hospitality.
- *A claim of "every".* The *Limits* of Reading 1 said that every one of these
  texts excludes ruling a wife as a servant. Four say so in words (Leo XIII;
  Pius XI, quoting him; John Paul II, quoting Ambrose; Francis), and they are
  now named.
- *Smaller points* (RES-028 to RES-030). The note that these texts wait for
  registration is gone. Bede on Luke 1:27 calls Joseph guardian and witness of
  Mary's virginity, and not of the child; that comment and the one on 3:23 are
  now among the loci of binding 41. This record's opening, the table in section
  5 and the last section of `research/context.md` are brought up to date.

**What iteration 6 of the v24 run repaired.** The second review of the study found
that two notes on the texts misreported them, and that the records had the same
errors (STU-014).

- *Colossians 3:20.* The records said that the Latin and Chrysostom's text have
  the children obey "in the Lord". Both Latin texts read *hoc enim placitum est
  in Domino*, and Chrysostom's text has the same order: "in the Lord" goes with
  "well pleasing". The statement had passed into the inference, the moral sense,
  a row and a table of Reading 1, and into the comparison. Each is reworded.
  Reading 1 does not lose by it: every text says that a child's obedience
  pleases the Lord.
- *Psalm 105:4.* The records gave the proclaimed text the sense of the *Nova
  Vulgata*, in which the Lord's power is sought beside him. The Clementine, the
  *Nova Vulgata* and the proclaimed text are now described one by one. No
  reading used the verse's strength.
- *Every other entry.* The Clementine, the *Nova Vulgata*, the Douay–Rheims and
  the proclaimed text, with Swete's Greek of Sirach and Psalm 104, were set side
  by side again at every appointed verse of both sets and both forms, each
  sentence construed, and each author's argument from a word read again in his
  own text. The prayers and antiphons were compared with the 2002 Latin and the
  altar book; the owner's descriptions agree with both. Several entries had
  given one text's words as another's, or left out a word.
  `propers/verified.md` finding 9 lists them. One bears on an author's argument:
  Bede argues from "visited" at Genesis 21:1, a word that the proclaimed text
  does not have. It is added to the table in `interpretations.md`.
- *Two reports made exact* (STU-016). Bede on Luke 2:32 gives as a reason for
  Israel's glory that Christ came from Israel, and not Cyril only. Ambrose
  (II.58) says that Simeon sought not his own grace but his people's.
- The opening of `interpretations.md` now names iterations 5 and 6 (RES-031).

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
(section 5); the other *Nova Vulgata* readings were context resolution's until
iterations 4 and 6 of the research read every appointed verse. The Greek was
read on 23 December in Swete's edition, in the library's tracked verse text:
Sirach 3:1–21, Psalm 104:1–9 and Baruch 3:35–38.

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
of Psalm 104 only. Two writers whom the sweep listed are censured: **Origen**
(the Alexandrian synods under Demetrius, 231–232; the Council of Alexandria
under Theophilus, 400; the synod of Constantinople under Mennas, 543) and
**Theodoret of Cyrus** (the Second Council of Constantinople, 553). Both supply
structural or contextual evidence only, and no reading here is set against
either of them. Of Origen only Homily 17 on Luke, in Jerome's Latin, and the
extracts in the *Catena aurea* were read; of Theodoret only Psalm 104:1–15.
Bernard of Clairvaux, a Doctor, is support here. The Catechism is official
teaching and has no standing row; its role is **teaching**.

### 3.1 First reading, principal set — Sirach 3:2–6, 12–14 (Vulgate 3:3–7, 14–17a)

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Lapide | *In Ecclesiasticum* 3:3, 3:4–5 (Lapide.org English) and 3:16 (Latin, Vivès 1891, IX, pp. 120–121) | God transferred his honour and authority to parents as his vicars; keeps the Clementine *Qui diligit Deum* and explains it as loving God by honouring parents, reporting the Syriac "he who honours his father, his sins will be forgiven"; the third reading of 3:16, which he prefers, concerns the mother’s harshness patiently borne | support; textual witness (section 7) |
| Catechism of the Catholic Church | No. 2218, English (Vatican website) | Quotes Sirach 3:2–6 and 3:12–13 and 16 for the duty of grown children to support aged parents, and with them the promise that whoever honours his father atones for sins; it does not explain the promise | teaching, Reading 1 |
| Bede | Hom. I.15, *In Purificatione*, PL 94 (OCR lines 5247 and 5258–5571) | Quotes Ecclus 3:20, *Quanto magnus es* (in his form *tanto humilia te in omnibus*), of Mary, who above the law by privilege submitted to it as an example of humility | carrier for the join to the Gospel, Reading 1; the verse is outside the reading |
| Hilary | *Tract. in Ps.* 127 | Not on Sirach; analogue for the fear of the Lord and the household (3.3) | analogue |
| Rabanus Maurus, Lyra, Denis | — | Not registered | lead |
| Hugh of Saint-Cher | — | Restricted, not read | lead |

The Greek (Swete) honours the father at 3:3, where its verb, "atones", is the
proclaimed text's, and names no mother at 3:14; it has no equivalent, in that
text, of the clause the *Ordo* takes for its titulus (`propers/verified.md`
finding 1).

No Father's comment on Sirach 3:2–6, 12–14 is held. Every reading treats the
first reading's own sense from its words and Lapide's support, and says so.

### 3.2 First reading, Year B — Genesis 15:1–6; 21:1–3

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Ambrose | *De Abraham* I.18–21, 62, 66, 71–72, 77, 79; II.48, 53; Migne PL 14, Latin (passages; all but I.20–21 and II.48 read in iteration 4) | The heir *qui exierit de te* is Isaac and, through him, Christ, Abraham's son (Matthew 1:1); the stars are a posterity sharing the resurrection; Abraham believed *Christum sibi per susceptionem corporis haeredem futurum* (John 8:56) and sought no reason; he desired the Church's free offspring. The Lord is quick to promise and gives much (I.18). Sarah's laughter said of the angels' joy over a sinner redeemed (I.62). On Genesis 22: God did not want the son slain but tried the father's love (I.66); Isaac the type of Christ about to suffer, who carried the wood as Christ his cross; the ram is Christ, whose day Abraham saw there (I.71–72, 77). The promise of the stars is the first of three blessings (I.79). The turtle and dove of Genesis 15:9 explained by Luke 2:22–24 (II.53) | carrier, Reading 2 |
| Augustine | *Civ. Dei* XVI.23, 26, 31, 32, Dods (passages) | Faith reckoned before circumcision; Isaac named for laughter, Sarah's of joy; Abraham believed the son would rise again; in Isaac the children of the promise are gathered in Christ; a son promised of an old man and a barren old woman signifies grace and not nature (26) | carrier, Reading 2 |
| John Chrysostom | *Hom. in Gen.* 36 and 45, English from the Greek (passages) | Faith takes courage in the power of him who promised when the promise does not follow human sequence; Sarah, barren and old, bears by grace what nature forbade. "Fear not" (15:1) is said to a man who has just refused a king's wealth, and the reward is a promised one; his complaint shows the pain of childlessness, without vexation (36). God tried his endurance in every way before he brought the promise to effect (45, end). The same homily, on Genesis 20, commends the harmony of Abraham and Sarah to husbands and wives | carrier, Reading 2; for the grief and the trial, Reading 3 |
| Bede | *In Luc.* I on 2:21 (wikitext line 193, and the collated 1862 printing, binding 198); Hom. I.10 (PL 94, OCR lines 3418–3742) | Genesis 15:6 is said of Abraham while uncircumcised; Isaac, *quasi filius promissionis*, the first circumcised on the eighth day, as Jesus was; those who are Christ's are Abraham's seed and heirs (Galatians 3:29) | carrier, Reading 2 |
| Bede | *In principium Genesis* IV, on 15:1–6 and 21:1–5, PL 91, Latin (passages), read in iteration 4 | 15:1–3: the reward is for all the love with which he had served God, and Abram asks without doubting; God promises him the reward he sought. 15:4: said of Isaac and his seed. 15:5: the stars are the elect, of Abraham's stock and also of us, gathered from the whole world (Galatians 3:29; Matthew 8:11). 15:6: a faith not idle but working by love, ready to offer the son. 21:1–2: Sarah "visited", as one who was languishing, when nature had no hope, as the children of the promise are saved by grace. 21:3–5: Isaac, "laughter", names the joy Christ promises; circumcised on the eighth day in figure of the resurrection | carrier, Reading 2 |
| John Chrysostom | *Hom. in Gen.* 49, English from the Greek (passage), read in iteration 4 | On Isaac's generations, with Hebrews 11:17–19: the resolve was complete and the sheep fulfilled the sacrifice; God did not will Isaac slain, but trained his father's obedience. The barrenness of Sarah, Rebecca and Rachel was for the sake of the Virgin's childbearing, that it might be believed | carrier, Reading 2 |
| Ambrosiaster | *Quaestiones* 50 and 117, CSEL 50 (passages) | Isaac promised in figure of Christ, circumcision a sign until he came; Abraham believed God against nature | support, Reading 2 |
| Catechism of the Catholic Church | Nos. 146, 489, 706, 1819, 2374, 2570–2572, English (Vatican website) | 146: Genesis 15:6, Abraham father of all who believe; 489: Sarah's conceiving (21:1–2) prepared for Mary's mission; 706: Abraham's progeny "will be Christ himself"; 1819: hope blessed in Isaac and purified by the trial; 2374: Abraham's words at 15:2, of the pain of childless couples; 2571: his hospitality at Mamre foreshadows the annunciation of the true Son of the promise | teaching, Reading 2 |
| Rabanus, Alcuin, Jerome, Augustine's *Quaestiones*, Lapide | held | Not opened | lead |
| Theodoret | *Quaest. in Oct.* | Censured; not opened | lead |

### 3.3 Responsorial psalm, principal set — Psalm 128 (127):1–2, 3, 4–5

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Augustine | *En. in Ps.* 127, §§1–5, in Coxe's abridgment of the Oxford translation, which prints ellipses in §§2–5 (passages) | The many who fear the Lord are one in Christ; "thy wife" is the Church, the sides of the house those who cling to Christ; the wife and the children are the same; Mary was among the sides of his House not by kinship of flesh but because she heard the word of God and kept it | carrier, Reading 1, for the ecclesial sense |
| John Chrysostom | *Expositio in Ps.* 127, sections 1–4, whole, the library's English of PG 55 (passages; section 3 read on 16 December, the rest in the v24 run) | Worldly happiness needs many things at once, a good wife and children among them, and any one can overturn it; the blessedness of fearing God has its root above (1). Fear must be joined to walking in his ways, and the ways are many: virginity, marriage, widowhood, almsgiving, repentance (2). Many who fear God have lived childless, and he may have given them something greater; children and peace were the prizes then, heaven is now (4). The household's goods are given over and above to those still led by sense; the reward of those who fear God is not only these, and the chief things are the fear itself and the unseen goods (3). God promised the good things of that time, and peace above all, for "all the days", as far as it depended on him, and the people cut the gift off by their own wickedness (4) | carrier, Reading 1, for the literal sense received as addition |
| Hilary | *Tract. in Ps.* 127, CSEL 22 (passage), whole | The fear of the Lord is never left alone in Scripture; if domestic blessings were the whole blessedness, Abraham, whose wife was barren and whose son he was told to offer, and Jacob, mourning Joseph, would have lacked it, and virginity would have no blessing; the wife is wisdom | carrier, Readings 1 and 2 |
| Robert Bellarmine | Ps 127, explanations 1–3 and 4–6, O'Sullivan's abridged English (passages) | The prophet teaches the exiles returning to their country how to live (section 8). The fear that never falls from grace; happiness not in great riches; the promise is not barred when a just man is robbed of his labour's fruit, since God gives him something better. The blessings of the man who fears God are counted one by one: a fruitful wife a blessing "to a certain extent", which God withheld from Abraham and Sarah, Isaac and Rebecca, Zachary and Elizabeth, as he gave the greater gift of virginity to the Blessed Virgin, John the Baptist and Joseph; children taught from infancy to fear God; also of spiritual children | carrier, Reading 1, for the literal sense received as a lesser blessing |
| Athanasius | *Expositiones in Psalmos* 127, English (passage; under his name) | To the one who fears the Lord a good wife is given; the good things of Jerusalem are spiritual | support |
| Eusebius | *Comm. in Ps.* 127:1–3, English (passage) | Even by the letter these things are given "as to one imperfect"; not wife and children simply, but a wife like a vine and children like olive plants | support |
| Haydock | Notes on Ps 127, with Calmet, Ferrand, Moller and Berthier (page image, printed p. 790) | The setting: section 8 | historical note only |
| Ambrose | *Hexameron* 3.52, CSEL 32.1 (passage), read in iteration 4 | On v. 3, morally: that the hearer may be praised with a bounty like the fruitful vine's | support; no reading needs it |
| Ambrose | *De Nabuthae* 24 | Held fragment on v. 3; not opened | lead |
| Cassiodorus, Prosper, Lombard | held | Not opened | lead |
| Theodoret | held | Censured; not opened | lead |

### 3.4 Responsorial psalm, Year B — Psalm 105 (104), cited 1–2, 3–4, 5–6, 8–9, sung 1–2, 3–4, 6–7, 8–9; response 7a, 8a

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Augustine | *En. in Ps.* 104, §§1–6, in Coxe's abridgment of the Oxford translation, which prints ellipses in every section but §4 (passages) | The psalm opens with praise; "seek his face evermore": faith has found him, hope seeks him, love seeks him the more; on v. 5, not sung in the United States, the God of Abraham, Isaac and Jacob; v. 7, sung whole in the United States: not the God of the Jews only, because the Church, where his judgments are preached, is in all the world; how a covenant over a land can be everlasting | carrier, Reading 2 |
| Robert Bellarmine | Ps 104, explanations 1, 3–4, 7–8, 9–12, O'Sullivan's abridged English (passages) | V. 4, citing Augustine: they who seek his face have found him by faith and seek him still by hope and desire. Vv. 7–8: the everlasting compact with Abraham fulfilled in Christ. Vv. 9–12: the promises to the patriarchs, a figure of the kingdom of heaven | carrier, Reading 2, for vv. 7–8 |
| Eusebius | *Comm. in Ps.* 104, English (passages) | The covenant word is that all nations be blessed in Abraham's seed, fulfilled through Christ | support, Reading 2 |
| Athanasius | *Expositiones in Psalmos* 104, English (passage; under his name) | The Spirit bids the apostles make God's works known among the nations | support |
| Haydock | Note on Ps 104, with Berthier and Calmet (passage; page image of the Loreto facsimile, printed p. 769) | The occasion: section 8 | historical note only |
| Theodoret | *Interp. in Ps.* 104:1–15 (passage) | Refers the oath to Genesis 22 | context only (censured) |
| Cassiodorus, Prosper, Lombard | held | Not opened | lead |

### 3.5 Second reading, principal set — Colossians 3:12–21 or 3:12–17

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| John Chrysostom | *Hom. in Col.* 8, 9, 10, NPNF (passages) | "Put on" as God's elect; forbear and forgive as Christ forgave; love the bond that holds the virtues together, like the ropes of a ship and the beams of a house; the peace of God as umpire in the contest of the thoughts; on "be ye thankful", the mother who gives thanks at her child's death has become the daughter of Abraham. Much later in the homily, after the passage on amulets, he rebukes another mother, who says she is too weak to bear her loss: her child is no more beautiful than Isaac, also an only son; and he adds, "Weep: I do not forbid thee", so long as she says and does nothing blasphemous (8). Psalms for the household rather than histories; do everything in the Lord's name, giving thanks before and after (9). The reciprocal commands. Wives (3:18): subject for God's sake, which is not the subjection due to a master nor that of nature alone; the husband's part is to love, and he is not to act the despot, though nature gives him an authority; it adorns her, and love makes the "weaker" party endurable. Children: his text of 3:20 is "this is well-pleasing in the Lord", and he hears in "in the Lord" a law for their obedience, given first because it pleases God and not only from nature. Fathers, who are not to make their children contentious (10) | carrier, Readings 1 and 3 |
| Thomas Aquinas | *Super Col.* 3, l. 4, Thompson English and Marietti Latin (passages) | Wives (3:18): the subjection is ordained by divine law (Genesis 3:16; 1 Corinthians 14:34), because ruling belongs to reason and men have more of it; "in the Lord", because all is referred to God as end. Husbands: love is natural, since the two are in a way one; no bitterness. Children obey in what is not against God. The law of charity does not remove the law of nature but perfects it, by which the child is under the father's care; *ut non pusillo animo fiant*, because men keep the impression of childhood | carrier, Reading 1 |
| Thomas Aquinas | *Super Col.* 3, l. 3, Thompson English and Marietti Latin (passages), read in iteration 4 | On 3:12–17: the virtues are the clothing of the elect; one who forgives bears no rancour, though punishment may be needed; charity informs all the virtues and is their bond; from it comes peace, which here is the peace Christ made between God and man; let the word dwell not a little but abundantly | carrier, Reading 1 |
| Leo XIII; Pius XI | *Arcanum* 11, Latin (tracked) and English (Vatican website, and the public-domain printing of 1903); *Casti connubii* 23, 26–29 and 74–77, English (Vatican website) | Both: the husband the chief of the family and the wife's head; she must be subject and obey, not as a servant but as a companion, with love to guide both. Pius XI: the subjection takes away neither her liberty nor her dignity, and does not bind her to what is against right reason; it forbids a liberty that does not care for the family; it varies in degree and manner, and she directs the family if he neglects his duty, but the family's structure must stay. He rejects the claims that it is unworthy of human dignity and that the rights of husband and wife are equal: they have the same rights in what belongs to the dignity of the soul and to the marriage contract, and in other things there must be "a certain inequality and due accommodation" for the good, order and unity of the family (74–76). The wife's civil rights are to be adapted to the times within that order (77). Both argue from Ephesians 5:22–24; neither cites Colossians 3:18, and Pius XI cites Colossians 3:19 in his note 24, on the husband's love | teaching, Reading 1 |
| Second Vatican Council | *Gaudium et spes* 48–50, English (Vatican website) | Mutual self-giving, on the model of Christ's union with the Church; the equal personal dignity of wife and husband; children who stand by their parents in old age. No citation of Colossians 3:18, and nothing in these numbers on headship or the wife's subjection | teaching, Reading 1 |
| John Paul II | *Mulieris dignitatem* 24 with note 49 and *Familiaris consortio* 21–22 and 25, English (Vatican website) | The subjection of Ephesians 5:22 to be understood in a new way, as mutual, out of reverence for Christ; the husband is "head" so that he may give himself up for his wife; note 49 names Colossians 3:18. *Familiaris consortio* cites Colossians 3:20–21 for the exchange between parents and children, in which the parents' authority is a service, asks of the husband respect for the equal dignity of his wife, and quotes Ambrose to him: "You are not her master, but her husband" | teaching, Reading 1 |
| Francis | *Amoris laetitia* 156, English (Vatican website, PDF) | Rejects every form of sexual submission and improper readings of Ephesians 5:22, whose revealed message he distinguishes from the cultural categories of its time; quotes John Paul II's catechesis of 11 August 1982, that love excludes a servant's or a slave's subjection and is a gift of self which is also a mutual subjection | teaching, Reading 1 |
| Catechism of the Catholic Church | Nos. 1642, 2204, 2214–2220, English (Vatican website) | 1642: the grace of the sacrament enables spouses to be subject to one another; 2204: Colossians 3:18–21 among the texts that show the family's importance in the Church; 2217: Colossians 3:20, with the limit of conscience, and obedience that ends where respect does not | teaching, Reading 1 |
| Lapide | held, verse by verse | Not opened | lead |
| Ambrosiaster | PL 17, verse by verse | Held; not opened | lead |
| Theodoret | held | Censured; not opened | lead |

### 3.6 Second reading, Year B — Hebrews 11:8, 11–12, 17–19

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| John Chrysostom | *Hom. in Heb.* 23 and 25, Gardiner (passages) | "By faith also Sarah herself", Sarah as subject; her laughter of unbelief and her fear of faith (23). In the offering of Isaac "faith opposed faith, and command promise", by human reckoning; by faith they were in harmony, because he who had believed that God gave a child from a dead womb believed that he would raise the child once slain. God tried him not to learn but to show others. Abraham did not measure God's power by human reasoning; he received Isaac back "in a figure", by the ram slain in his stead; here it is the Son of God who is slain (25) | carrier, Reading 2 |
| Augustine | *Civ. Dei* XVI.32, Dods (passage) | Abraham was tried to prove his obedience and make it known to the world, not to God; he could never believe that God delighted in human sacrifices, yet the command was to be obeyed, not disputed. Hebrews 11:17–19 explained: he believed the son would be restored, because of "in Isaac shall thy seed be called"; in the similitude of him who spared not his own Son; Isaac carries the wood as the Lord his cross; the ram is Jesus | carrier, Reading 2 |
| Thomas Aquinas | *Super Heb.* 11, l. 4, Corpus Thomisticum (restricted artifact, read in scratch) | How he could will to slay an innocent without sin: God has authority over death and life, wrongs no one in taking a life, and could command it. God tries a man so that he and others may know him, not to learn. Since no other child could be hoped for from Sarah, to believe both promise and command was to believe in resurrection. Abraham believed God could raise the dead, the greatest argument of faith; *parabola, idest figura, Christi futuri*: the ram the humanity on the cross, Isaac the divinity | carrier, Reading 2 |
| Thomas Aquinas | *Super Heb.* 11, l. 3 (the same restricted artifact, read in scratch in iteration 4) | On 11:8–12. *Qui vocatur*: called by God and named among men; faith forms us to obey God about things unseen. Sarah first doubted and then believed. All the miraculous conceptions of the Old Testament were figures of the greatest miracle, in Christ's incarnation, and Scripture shows the Virgin's childbearing by that of the barren Sarah, Hannah and Elizabeth; the figure falls short, since Sarah conceived by human seed. The stars are the good, the sand the wicked | carrier, Reading 2; the last point is not used |
| Catechism of the Catholic Church | Nos. 144–147, 2572, English (Vatican website) | Abraham the model of the obedience of faith, Mary its most perfect embodiment; Hebrews 11:8, 11 (Sarah was given to conceive) and 17; in offering Isaac Abraham is conformed to the Father who will not spare his Son | teaching, Readings 2 and 3 |
| Challoner | Notes on 11:8 and 11:19 (passages), read in iteration 4 | 11:8: "or, Abraham being called"; 11:19: a figure of Christ, slain and coming to life again | support, Reading 2 |
| Lapide | held | Not opened | lead |

### 3.7 Alleluia verses — Colossians 3:15a, 16a; Hebrews 1:1–2

Colossians 3:15–16: Chrysostom, Hom. 8 and 9 (3.5). Hebrews 1:1–2: Chrysostom's
Homily 1 on Hebrews (Gardiner; passage) was read. To the fathers God sent
prophets, "to us the Son"; the last days are the time "when there was no
expectation of deliverance". It carries Reading 2's use of the verse; the join
to Abraham's promise is synthesis, as is every use of the verse in the other two
readings. The Catechism (no. 65), with John of the Cross on the verse, says that
God has said everything in his Son. Lapide on 1:1–2 is held and was not opened.

### 3.8 Gospel — Luke 2:22–40 or 2:22, 39–40

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Ambrose | *In Luc.* II.55–62, CSEL 32 (2.55) and Migne (II.56–62), Latin (passages) | The child *factus est … sub lege, ut eos qui sub lege essent lucrifaceret*; the law a type; *omne masculum adaperiens uuluam* (Schenkl) fulfilled in him alone: no union opened the Virgin's womb (II.56); he alone opens the Church's hidden womb to bear God's peoples, and he opened his mother's, *ut immaculatus exiret* (II.57); every age and both sexes bear witness, and Simeon is just because he sought not his own grace but his people's (*qui non suam, sed populi gratiam requirebat*, II.58); *accipiat in manibus Verbum Dei*; the Lord come as judge discerning the just and the unjust (2:34), with nothing on the sign; *Nec littera, nec historia docet* that Mary died by the sword: her prudence was *haud ignaram mysterii coelestis*, and the sword is the living word of God (Hebrews 4:12), with nothing on the cross or on when the sword came; the virgin, the married woman and the widow all prophesy, and Anna by her widowhood and conduct is worthy to announce the Redeemer of all | carrier: Reading 1 (II.55–57), Reading 2 (II.58–59, 62), Reading 3 (II.59–62) |
| Ambrose | *In Luc.* II.63 (Migne) | On 2:42–46: he who according to the flesh was filled with the wisdom of God and grace | support, Reading 1 |
| Ambrose | *In Luc.* II.65–66 (Migne; passages) | On 2:51, not read at this Mass: *Quid enim magister virtutis, nisi officium pietatis impleret?*; his subjection is devotion and not weakness; *Disce quid parentibus tuis debeas*; a mother's sufferings, a father's anxious work; why does his father's life seem too long to an undutiful son? | carrier, Reading 1 (from 2:51 only) |
| Ambrose | *De interpellatione* 4.16, CSEL 32.2 (passage) | *Maria, cuius animam gladius dei transit et diuidit* | support, Reading 3 |
| Bede | *In Luc.* I, PL 92 cols. 341–350, with 316 and 361 for 1:27 and 3:23 (wikitext, registered remote, read in scratch) | 2:22: neither the Son nor the mother needed victims; *legi est sponte subjecta* so that we might be loosed; 2:23: all the firstborn were figures of him; "opening the womb" follows the usual way of speaking of birth, and he came forth from the closed womb; mystically, he alone opened the womb of the virgin Church; the firstborn were redeemed at five shekels; 2:24: the offering of Leviticus 12 for the infant, the poor man's, which he willed to be given *pro se*; 2:33: Luke calls Joseph father because people commonly thought so, which guarded Mary's good name, and he may also be called so by the marriage bond; 2:34: fall to those who stumble, rising to those who believe; the sign is faith in the cross; 2:35: *Nulla docet historia* that Mary died by the sword; the sword is grief at the passion; though she did not doubt he would overcome death, she could not see him crucified without grief; the Church's soul is pierced still; 2:40: *Notanda distinctio verborum*: he grew in that he had put on human frailty, and as eternal Word needed neither growth nor strengthening. On 2:25–32: every age and both sexes, and Simeon *justus et timoratus*, bear witness to the child; one light prepared for both peoples, the glory rather of Israel, who had long hoped for him and from whom he came as foretold (*cui diu speratus, et ex quo praenuntiatius advenit*), and the revelation of the Gentiles, who are named first because all Israel will be saved when their fullness has come in (Romans 11:25–26). On 2:36–38: Anna worthy by life and age to bear witness; mystically the Church, widowed for the present. On 2:39: Luke left out what he knew Matthew had told, the flight to Egypt and the return to Nazareth after Herod's death. On 2:40 he says nothing of the parents' upbringing. Read again whole in iteration 4 (section 1, end): 2:25, justice is hardly kept without fear; 2:28, Simeon's arms figure the works of the law giving way to grace; 2:35, iron kills the body and not the soul, Joseph's iron (Psalm 104:18), and more in the Church who fall from belief than rise. Beyond the Gospel: 1:27, a husband given to be guardian and witness of her virginity (*integerrimae virginitatis custos pariter ac testis*), the third of four reasons why she was betrothed; 2:21 (section 3.2); 2:43–44, *tanta parentum cura nutritus*; 2:46, God was not ashamed to listen, so that the young should not be ashamed to learn, and the boy chose to be taught by asking, so that no weak person should dare to teach; 2:48, Joseph father for his *ministerium … et affectum*; 2:51, *humanae illorum erga eum sedulitatis non ingratus*, and by his example we may know what we owe our parents, though he deferred *simulato patri*; 2:52, he advanced as man, and as God had no need of it; 3:23, Joseph called father *non vere, sed putative* | carrier: Reading 1 (2:22–24, 33, 40; 2:51 beyond the Gospel), Reading 2 (2:25–32, 36–38, 40), Reading 3 (2:34–35) |
| Bede | Hom. I.15, *In Purificatione*, PL 94 (OCR) | Those who owed the law nothing submitted to it; Mary, above the law by singular privilege, *legalibus subdi non refugit* for an example of humility; Abraham offered the same birds long before the law (Genesis 15:9, after the Year B reading stops); Simeon and Anna figure the synagogue; the sword the affect of the passion: she did not doubt he would rise as God, yet grieved that her flesh's son should die. *On 2:34*: that he is set for the rising is gladly heard, but the fall sounds no less terrible: unhappy is the one who has known the glory of the resurrection and falls the worse, and we must do the good we have learned, lest 2 Peter 2:21 be said of us. The sign is the Lord's cross, contradicted by many Jews and Gentiles from outside, and, what is graver, by false brethren who profess it and by their deeds deny God (Titus 1:16). *On the thoughts*: at the word read or preached some still hear and do, and others scorn. The baptized come to the altar as he was brought to the Temple after his circumcision; the whole Church will enter the heavenly Jerusalem | carrier, Readings 1, 2 (Simeon and Anna the synagogue) and 3 |
| Bede | Hom. I.10, on the Circumcision (OCR lines 3418–3742), and Hom. I.12, on Luke 2:42–52 (OCR lines 4141–4440), PL 94; read whole in iteration 4 | I.10: Galatians 4:4–5, Abraham's seed and heirs. I.12: he kept the law that he gave; his being subject to his parents a sign of true humanity and an example of humility; the learned not to look down on simpler brethren; he showed by degrees the wisdom of which he was full | carrier, Readings 1 and 2, from verses not read at this Mass |
| Cyril of Alexandria | *Comm. in Luc.*, Sermons III (on 2:21 and, outside the verified extract, 2:22–24), IV, V (opening), Payne Smith (passages and artifact) | The Lawgiver subject with us to his own law, to redeem those under it (III, on 2:21); presented to the Father in our estate and obedient to the shadows of the law (IV). The clause of Sermon III that numbers him among the firstborn stands in the part taken from Mai (section 12) and carries nothing. The turtle and the dove, offered "as the firstborn and a male" (III, in the verified passage); the light of the Gentiles, and the glory of Israel in the remnant saved and because Christ came of them according to the flesh (IV, on 2:32); Simeon's sign is the cross; unbelievers fall on the stone, believers rise; the sword the pain of seeing him crucified, "not knowing at all that He would be more mighty than death", no wonder when the apostles too were of little faith; growth belongs to the human nature, the Word showing his wisdom by degrees and receiving no fresh supply (V, which says nothing of the parents' part). Also, read again in iteration 4: he obeyed in our place (Romans 5:19) and offered himself to offer us to the Father (III); at 2:34 Israel stumbled and fell through unbelief, but many rose again (IV); Mary said "thy father" because of what the Jews would suspect (V, on 2:48) | carrier, Readings 1, 2 and 3 |
| Cyril | Codex Zacynthius scholia 083-2, 086-2, 086-3, 087-2, Houghton English (passages) | A virgin needs no purification; the stone of stumbling; the sign the cross; the sword the temptation, or the passion itself | carrier, Reading 3; 083-2, Reading 1 |
| Basil | Epistle 260, sections 6–9, in Jackson's English, and the three extracts of it in scholia 086-1, 087-1 and 088-1, Greek and Houghton's English (passages) | The fall and rising are of the same persons, and not of some and others, because the unbeliever has never stood and has nowhere to fall from. On the sign, three steps. In Scripture a sign is properly a cross, from Moses' serpent. A sign points to something strange and hidden, seen by some and understood by others: another sense of the word in Jackson ("Or else"), an explanation of the cross in Houghton ("This is a sign"). And people do not stop quarrelling over the Lord's incarnation: whether he took a body, whether it could suffer, whether it was earthly or heavenly, whether he began from Mary; for this reason he, Christ, is the sign that is opposed. The sword is the testing word; at the passion every soul was put to a kind of judging; a turbulence would be about Mary's soul, and some διάκρισις would touch even her, taught from above (Houghton "a separation", Jackson "some doubt"); after the scandal of the cross, on the disciples and on her, a swift healing would strengthen their hearts in faith. Bindings 49, 52, 54 and 138–141 | carrier, Reading 3 (material disagreement, section 7) |
| Augustine | *De cons. ev.* II.2–3, CSEL 43 (passage) | Luke calls both *parentes* and says *pater eius et mater*; Joseph is Christ's father by marriage without carnal union, more closely than by adoption | carrier, Reading 1 |
| Augustine | *De cons. ev.* II.14–24, CSEL 43 (passages), read in iteration 4 | On 2:39: each evangelist joins what he tells as if nothing were left out; Luke passes over Egypt, and Matthew the Temple (14–17). Herod may not have acted at once; the words of Simeon and Anna, spread about, would have roused him, and Joseph was warned to flee (18–24) | carrier, Reading 1, for the limit on 2:39 |
| Augustine | *En. in Ps.* 97, §2, and 66, §5, Coxe (passages), read in iteration 4 | On 2:28–30: the salvation Simeon saw is Christ, made known to all the nations; the Word weak in the old man's hands | carrier, Reading 2 |
| Titus of Bostra | Scholium 083-1 | He was clean not by cleansing; the offering for one who needed none | support, Reading 1 |
| Challoner | Note on 2:34 | Ruin to the wilfully blind, resurrection to those who believe | support, Reading 3 |
| Guéranger | Purification Mass (section 3.11) | Admiration at the fidelity of the Child and his Mother to the Law | liturgical, Reading 1 |
| Ambrosiaster | *Quaestio* 77, CSEL 50, Latin (passage) | Those who seemed to stand by observance of the law fall, those of no standing in it rise by believing; Mary too would doubt at the Lord's death, *ita tamen, ut resurrectione firmaretur*; the doubt passed through and did not settle, for to doubt of God or Christ is death | support, Reading 3; not followed as to a failure of faith (section 7, item 4) |
| Thomas Aquinas | *Summa theologiae* III, q. 27, a. 4, obj. 2, corpus and ad 2, Latin (Corpus Thomisticum) and English (Dominican Fathers) | Objection: the *Quaestiones*, under Augustine's name, say that she doubted at the Lord's death, and to doubt of faith is a sin. Corpus: she committed no actual sin, mortal or venial. Reply: the sword is taken as sorrow, or (Ambrose) as her prudence, or as doubt, but a doubt *admirationis et discussionis* and not *infidelitatis*; he cites Basil's letter, *animo fluctuabat* | carrier, Reading 3, for how the word "doubt" is to be understood |
| Thomas Aquinas | *Summa theologiae* III, q. 37, aa. 3–4, Latin (passages); q. 28, a. 2, obj. 1 and ad 1, Latin and English | Two precepts: a sacrifice after any birth (Leviticus 12), and the firstborn's (Exodus 13). Neither Christ nor his mother was bound; both kept the law, for humility and obedience, to approve it, and to leave no ground for calumny. Ambrose's *aperuit* is answered with Bede: the opening is the child's coming forth, not the loss of virginity | carrier, Reading 1 |
| Thomas Aquinas | *Summa theologiae* III, q. 28, a. 1, ad 1; q. 29, aa. 1–2; q. 36, aa. 3, 5 and 6; q. 37, a. 1, corpus and ad 2, a. 3, ad 1–4, and a. 4, ad 1, Latin (the same tracked artifact), read in iteration 4 | Joseph is called father on Bede's and on Augustine's reason, and *quasi nutritius*; the marriage was true, and its spouses serve one another in bringing up the child. Christ shown to every condition of people, Simeon and Anna among them, with Colossians 3:11; the just in the Temple figure the fullness of the Jews after that of the Gentiles; with Augustine, Abraham's offspring compared to the stars (Genesis 15:5) is born of faith, and the Gentiles, brought by a star, become his seed through Christ. Circumcised to show that he was of Abraham's race and to commend obedience; his keeping of the precept is to be imitated by our keeping what is commanded now. Under Gregory of Nyssa's name, the opened womb said of him alone, before whom nothing had entered it; presented for us, that we may learn to present ourselves; the true victim willed the legal ones; the poor man's offering, with the senses of the turtle and the dove | carrier, Readings 1 and 2 |
| Thomas Aquinas | *Summa theologiae* III, q. 12, a. 2, ad 1, Latin (passage), with the corpus, read in iteration 4 | On 2:52: Christ's infused and beatific knowledge did not grow; his acquired knowledge did, little by little | support, Reading 1 |
| Second Vatican Council | *Lumen gentium* 56–58, English (Vatican website) | Mary's union with her Son shown when she presented him, "making the offering of the poor", and heard Simeon foretell the sign and the sword that would pierce the mother's soul; her pilgrimage of faith to the cross | teaching, Readings 1 and 3 |
| Catechism of the Catholic Church | Nos. 144, 149, 165, 472–473, 489, 493, 527, 529, 531–532, 618 and 964, and nos. 575, 583, 711 and 725, English (Vatican website) | 144: Mary the most perfect embodiment of the obedience of faith; 472–473: a true human knowledge that could grow; 527: the circumcision a sign of descent from Abraham and submission to the law; 575: his deeds a "sign of contradiction", more so for the authorities than for the ordinary people; 583: presented in the Temple, which he revered; 618: Mary associated more intimately than any other in the mystery of his suffering (note to Luke 2:35); 711 and 725: Simeon and Anna among the poor who wait and the humble who first accept him; 149: Mary's faith never wavered, to her last ordeal at the cross (with a note to Luke 2:35); 165: the "night of faith"; 493: free of every personal sin; 964: she persevered in union with her Son unto the cross; 529: the Presentation, light and glory, the sign spoken against, the "sword of sorrow" that announces the oblation of the cross; 531–532: obedience at Nazareth, which fulfils the fourth commandment perfectly | teaching, Readings 1, 2 and 3 |
| Lapide | *In Lucam* on 2:35 and 2:51, Latin and the library's English (passages); 2:32, 38 and 39 read and not used | 2:35: to take the sword as a doubt of faith is an error, unworthy of the Mother of God and against the common mind of the Church; some excuse the authors as meaning wonder; his own sense, the torments of Christ and the contradiction. 2:51: Christ subject to his parents as an example to children | support, Readings 1 and 3 |
| Bernard | *Homiliae super Missus est* 1.8, PL 183 (passage) | On 2:51: God subjects himself to men, *et tu dominari gestiens hominibus*; learn to obey | support, Reading 1 (from 2:51 only) |
| *Catena aurea* | On Luke 2:22–40, Oxford English (OCR of the printed volume, pp. 79–95) | Extracts of Athanasius, Gregory of Nyssa, Ambrose, Cyril, Bede, Augustine, Basil, Photius, Chrysostom, Origen and others. *On the sign (2:34, p. 90)* it prints two extracts of Basil. The first is his cross, from Moses' serpent, worded more flatly than in the letter ("The sign which is spoken against is called in Scripture, the cross"). The second is part of his next step: "For a sign betokens something marvellous and mysterious, which is seen indeed by the simple minded"; it leaves out those who understand, the quarrels over the incarnation and his conclusion that Christ is the sign. Between the two stands an extract under Gregory of Nyssa's name, which the editors mark as not found in his works. It says that the sign is honoured by Christians and thought absurd by others, and then that perhaps Christ himself is termed a sign, as having a supernatural existence and as the author of signs. From Origen (censured; context only) it has that everything written of Christ is a sign spoken against by unbelievers. *On the fall and rising (pp. 88–90)* it also has, under Gregory's name and unfound, a fall to the very lowest for those of Israel who would not receive Christ, and, from a named homily of his, a fall for those offended at the lowliness of his coming in the flesh; from Origen, both the two groups and, as the deeper sense, one person whose sin falls so that he may rise. *On the light and glory (2:32)* it has Athanasius (unfound), Cyril, Gregory of Nyssa and Bede. *On the return to Nazareth (2:39, pp. 94–95)* it has Bede's answer, Augustine on Joseph's going into Galilee, and a Greek extract that puts the return to Nazareth before the flight to Egypt. *On the sword (2:35, pp. 90–91)* it has no sense beyond those in section 7. *On the thoughts revealed (p. 91)* it has more than Bede: under Gregory's name and unfound, that the words mark what followed and not a purpose, or that doubts at the passion are corrected by the resurrection, or that the thoughts are enlightened; and from Origen, that evil thoughts are laid open so that Christ may slay them. No reading uses any of these further senses; Basil is read from his letter. It prints part of Ambrosiaster's *Quaestio* 77 as Augustine's, *De Nov. et Vet. Test.* 73 | finding aid; checks the range of readings, carries nothing |
| Origen | *Hom. in Luc.* 17, Jerome's Latin (passage) | Censured; read to check two reports of him. On the sword he asks whether the Mother of the Lord was free of the scandal that struck the apostles, and says *pertransibit infidelitatis gladius, et ambiguitatis mucrone ferieris* | context only |
| Origen | *Hom. in Luc.* 14–16 and 18–20 | Censured; not opened, except as extracts in the *Catena* | lead |
| Ambrose | *Hexameron* 5.62, CSEL 32.1 (passage), read in iteration 4 | On the birds of Luke 2:24, which he sets at the circumcision: the true sacrifice of Christ is chastity of body and grace of spirit, the turtle's and the dove's; the turtle an example to widows | context; no reading uses it |
| Gregory; Augustine, *Quaest. ev.* | held | Not opened | lead |

### 3.9 Entrance antiphon — Luke 2:16, with *pastores* from v. 15

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Ambrose | *In Luc.* II.53 (Migne) | *Vides festinare pastores; nemo enim cum desidia Christum requirit*; the shepherds believed the angel; from the shepherds Mary gathers faith | carrier, Reading 1 |
| Bede | *In Luc.* I on 2:16–17 (passage, Paris 1862 printing); Hom. I.6, *In aurora Nativitatis* (PL 94, lines 2049–2175) | *Neque enim cum desidia Christi est quaerenda praesentia*; they found him because they ran with unfeigned faith; let us hasten, not with our feet but by progress in good works | carrier, Reading 1 |
| Origen | *Hom. in Luc.* 13 | Censured; not opened | lead |

### 3.10 Communion antiphon — Baruch 3:38, with *Deus noster* from v. 36

| Witness | Locus and form | What it says there | Role |
| --- | --- | --- | --- |
| Augustine | *Civ. Dei* XVIII.33, Dods (passage) | Cites Baruch 3:36–38, as Jeremiah's or his secretary's, among the prophecies of Christ | carrier (for the verse's Christological sense), Readings 1 and 2 |
| Lapide | *In Baruch* 3:38 (passage) | Rejects the reading of Sinai; God, who is wisdom, seen in the flesh; lists Fathers who used the verse against the Arians; after Bernard's words on the love Christ showed in taking flesh, *Huc alludit S. Paulus, Hebr. I, 1* (section 14) | support |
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
- Held and not opened: the leads in section 3; Cassiodorus on both psalms;
  Lapide on Genesis, Colossians and Hebrews, and on Luke 2 outside the verses
  named in section 1.
- The Hebrew of Sirach, and any apparatus to its Greek.
- Bellarmine's Latin on Psalms 104 and 127: only O'Sullivan's abridged English
  was read, except that the library's Latin excerpt on 104:4 is registered.
- The printed United States Lectionary, and an altar-book printing with an
  established publisher. Context resolution read the formulary, the Prefaces and
  the *Communicantes* in the library's third-party file of the 2011 altar book
  (binding 132), whose publisher and transmission are unauthenticated. Research
  opened it in iteration 3 for the Collect and the Prayer after Communion only.

## 5. Retrievals

| Source | URL | Retrieved | Size and SHA-256 | Status |
| --- | --- | --- | --- | --- |
| Bede, *In Lucam*, wikitext of all six books | `https://la.wikisource.org/w/index.php?title=In_Evangelium_S._Lucae_(Beda)&action=raw` | 2026-12-16T17:25:35Z, HTTP 200 | 973,336 bytes, `116db0ca16f41a0388e3dd3ba08624dc14da88cdb079d3d2efaa73b604247d8a` | Registered remote artifact; bytes match; read in scratch, not retained in the checkout |
| *Nova Vulgata*, Sirach | `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_ecclesiasticus_lt.html` | 2026-12-16T17:32:03Z, HTTP 200 | 171,549 bytes, `8b4dc5819d84e510a7153d386c43724498f0dd0e6e2e760722e6a20de2e8543b` | The same bytes context resolution read; chapter 3 read. Registered at source registration (section 12) |
| Aquinas, *Super Heb.* 11 | `https://www.corpusthomisticum.org/che11.html` | 2026-12-16T17:35:09Z, HTTP 200 | 205,071 bytes, `66e8bbc40821cc53fd10f9f0b76ef762a6853038982ff5ad47c58b872e5302f8` | Registered restricted artifact; bytes match; lecture 4 read; not retained |
| Haydock, *Douay-Rheims with Haydock Commentary* (Loreto facsimile), page image of printed p. 769 | `https://archive.org/download/haydock-douay-rheims-catholic-bible/page/n804_w2400.jpg` | 2026-12-23T14:41Z, HTTP 200 | 1,483,063 bytes, `99f825dc052203400110a285665112d81ee25a5a5052fae2b75615dc2db0c871` | Registered at source registration (section 13) as a page image, with a passage for the note. It was also read against the registered text layer, whose bytes were fetched again and match `7c3d4a79…` |
| Bede, *In Lucam*, and Aquinas, *Super Heb.* 11 | as above | 2026-12-23T22:35Z, HTTP 200 (v24 run) | The same sizes and hashes as above | Read again; the restricted page was deleted from scratch |
| Haydock, text layer of the same item | `https://archive.org/download/haydock-douay-rheims-catholic-bible/Haydock%20Douay-Rheims%20Catholic%20Bible_djvu.txt` | 2026-12-23T22:38Z, HTTP 200 (v24 run) | 15,770,696 bytes, `7c3d4a79dc523dc7b74a56cce71fb47c84a60524faf6fa5ed047f3ab49a58002` | Registered remote artifact; bytes match; Psalm 127 read |
| Aquinas, *Super Heb.* 11 | as above | 2026-12-23, HTTP 200 (v24 run, iteration 1) | The same size and hash as above | Lecture 4 read again for 11:17–18; deleted from scratch |
| Haydock, page image of printed p. 790 | `https://archive.org/download/haydock-douay-rheims-catholic-bible/page/n825_w2400.jpg` | 2026-12-23T22:43Z, HTTP 200 (v24 run) | 1,547,611 bytes, `ae86732aaf4c8bae64b0935333ad9f8019de1037e71c13e99df407a8f12d4778` | Read beside the text layer. The library had held this page image since 9 November 2026; it is bound at source registration (section 14) |
| Basil, *Letter 260*, Spanish (Arnaldos) | `https://www.mercaba.es/teologia/cartas_de_basilio.htm` | 2026-12-23T23:54Z, HTTP 200 (v24 run, iteration 1) | 1,092,792 bytes, `a523a616bb38bd47e63503bae313be917eaeec9fb46021387119a5f85ad2e752` | Registered restricted artifact; bytes match; section IX read beside the Greek; deleted from scratch; not bound, since nothing rests on it |
| *Nova Vulgata*, Psalms | `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_psalmorum_lt.html` | 2026-12-24T00:20Z, HTTP 200 (v24 run, iteration 2) | 269,126 bytes, `e508ed1c4add8cd5f6962fcfaa6c70848023553307eb95ba1d9b62ed3575fb42` | Registered restricted artifact; bytes match; Psalm 127 (128):3 read; deleted from scratch |
| Catechism, nos. 144–149 | `https://www.vatican.va/archive/ENG0015/__PV.HTM` | 2026-12-24T05:23Z, HTTP 200 (v24 run, iteration 3) | 8,403 bytes, `7b60dcfabf72a1f8959cc8e09e54eae4e20ad45c9dceec42bec1e25c25583fa3` | Restricted; no. 149 read. Registered at source registration (section 17) |
| Catechism, nos. 153–165 | `https://www.vatican.va/archive/ENG0015/__PX.HTM` | the same | 17,574 bytes, `6583a07e3d02fdd83e0b31392a2e2af12ffb6c97ea88d81ff3a624a33fb018e8` | Restricted; no. 165 read. Registered as above |
| Catechism, nos. 512–570 | `https://www.vatican.va/archive/ENG0015/__P1L.HTM` | the same | 66,855 bytes, `bf260107…` | Registered restricted artifact; bytes match; nos. 529–533 read |
| Catechism, no. 964 | `https://www.vatican.va/archive/ENG0015/__P2C.HTM` | the same | 14,855 bytes, `779e21c8…` | Registered restricted artifact; bytes match |
| Catechism, no. 493 | `https://www.vatican.va/archive/ENG0015/__P1K.HTM` | the same | 29,247 bytes, `922e7da3…` | Registered restricted artifact; bytes match |
| Bede, *In Lucam* | as above | 2026-12-24T05:25Z, HTTP 200 (v24 run, iteration 3) | The same size and hash as above | Read again on 2:22–52 |
| Roman Missal, United States altar book (third-party file) | as registered (binding 132) | 2026-12-24, HTTP 200 (v24 run, iteration 3) | 56,408,992 bytes, `1cf11339…` | Registered restricted artifact; bytes match; two orations read; deleted from scratch |
| Catechism, nos. 144–149, read whole | `https://www.vatican.va/archive/ENG0015/__PV.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 8,403 bytes, `7b60dcfa…` | Registered restricted artifact (binding 156); bytes match |
| Catechism, the page with nos. 484–511; no. 489 read | `https://www.vatican.va/archive/ENG0015/__P1K.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 29,247 bytes, `922e7da3…` | Registered (binding 150); bytes match |
| Catechism, the page with nos. 472–473; those read | `https://www.vatican.va/archive/ENG0015/__P1J.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 29,394 bytes, `bdc270ea…` | Registered; bytes match; binding 158 |
| Catechism, the page with no. 618; no. 618 read | `https://www.vatican.va/archive/ENG0015/__P1O.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 39,068 bytes, `6b6ac0af…` | Registered; bytes match; binding 159 |
| Catechism, the page with nos. 2373–2374; those read | `https://www.vatican.va/archive/ENG0015/__P86.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 21,039 bytes, `2f877060…` | Registered; bytes match; binding 160 |
| Catechism, no. 65 | `https://www.vatican.va/archive/ENG0015/__PH.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 6,936 bytes, `63d10180…` | Registered; bytes match; binding 161 |
| Catechism, the page with nos. 575 and 583; those read | `https://www.vatican.va/archive/ENG0015/__P1N.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 28,226 bytes, `754db478f7fb7087000876466297f50d9ab36f2a9df9574e533accf319a7d836` | Restricted; registered at source registration (section 18), binding 199 |
| Catechism, the page with nos. 705–706 and 711; those read | `https://www.vatican.va/archive/ENG0015/__P22.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 17,801 bytes, `7964ca4f884551035613662679a179aad4e0941686ec380e7514594495387577` | Restricted; registered at source registration (section 18), binding 200 |
| Catechism, the page with nos. 724–726; those read | `https://www.vatican.va/archive/ENG0015/__P23.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 16,780 bytes, `7dbd841235e032a6defb6e4a7bed6dfcf55cc7a99d0213ecc4298df9de8facbf` | Restricted; registered at source registration (section 18), binding 201 |
| Catechism, the page with no. 1642; nos. 1641–1642 read | `https://www.vatican.va/archive/ENG0015/__P54.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 8,486 bytes, `f69c83638b2c2d4a41b6f47885524bc5609f56ff35c8dbe46f868e003e7018ff` | Restricted; registered at source registration (section 18), binding 202 |
| Catechism, the page with no. 1819; no. 1819 read | `https://www.vatican.va/archive/ENG0015/__P66.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 18,996 bytes, `c31461fddf5af72fa6e304a62b607dddcfd4483b61031134574d5419c7327306` | Restricted; registered at source registration (section 18), binding 203 |
| Catechism, nos. 2201–2206 | `https://www.vatican.va/archive/ENG0015/__P7S.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 6,269 bytes, `0eb04d420ba2d60f96515aa8c1fcbe9a6f82f36da9209755e7abab8b59003924` | Restricted; registered at source registration (section 18), binding 204 |
| Catechism, the page with nos. 2214–2220; those read | `https://www.vatican.va/archive/ENG0015/__P7U.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 17,010 bytes, `121c93a71c17a1ac8aa5da8a1f96c1e0a16695b008de3f342dbb849e3542f090` | Restricted; registered at source registration (section 18), binding 205 |
| Catechism, the page with nos. 2570–2573; those read | `https://www.vatican.va/archive/ENG0015/__P91.HTM` | 2026-12-24T06:13–06:18Z, HTTP 200 (v24 run, iteration 4) | 25,419 bytes, `5eeabbeeb9c3617e500418710a3b1a459478e70ef8494d69c036f512cdfc145b` | Restricted; registered at source registration (section 18), binding 206 |
| Second Vatican Council, *Lumen gentium*, English | `https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19641121_lumen-gentium_en.html` | 2026-12-24T06:18Z, HTTP 200 (v24 run, iteration 4) | 204,167 bytes, `7e0dccd5…` | Registered restricted artifact of 29 September 2026; bytes match; nos. 56–58 read; binding 162 |
| Second Vatican Council, *Gaudium et spes*, English | `https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19651207_gaudium-et-spes_en.html` | the same | 238,757 bytes, `23b935b9…` | Registered restricted artifact; bytes match; nos. 48–50 read; binding 163 |
| Pius XI, *Casti connubii*, English | `https://www.vatican.va/content/pius-xi/en/encyclicals/documents/hf_p-xi_enc_19301231_casti-connubii.html` | 2026-12-24T06:13Z, HTTP 200 (v24 run, iteration 4) | 146,868 bytes, `cbe0128101a32f44869edb8356628d92b4297a442590902c129eac2e23e62348` | Restricted; the bytes registered at source registration (section 18); nos. 26–30 and 74–77 read; binding 164 |
| Leo XIII, *Arcanum*, English | `https://www.vatican.va/content/leo-xiii/en/encyclicals/documents/hf_l-xiii_enc_10021880_arcanum.html` | the same | 85,434 bytes, `6d6c222cdd633f6b8349b4ed296b29d755b4bbe80cf2186258649ce59a91e14d` | Restricted; the bytes registered at source registration (section 18), binding 209; nos. 9–12 read, beside the tracked Latin of the paragraph on husband and wife, which is binding 165 |
| John Paul II, *Familiaris consortio*, English | `https://www.vatican.va/content/john-paul-ii/en/apost_exhortations/documents/hf_jp-ii_exh_19811122_familiaris-consortio.html` | the same | 293,209 bytes, `bd63b9933c9853358afaab2a006650162f1f4335568ba19aaa0eb4ae8bb54630` | Restricted; the bytes registered at source registration (section 18); nos. 21–22 and 25 read, with note 60; binding 166 |
| John Paul II, *Mulieris dignitatem*, English | `https://www.vatican.va/content/john-paul-ii/en/apost_letters/1988/documents/hf_jp-ii_apl_19880815_mulieris-dignitatem.html` | the same | 216,571 bytes, `a7218c2daa28c2e5f10ac577b2a7c8439d90e57f02e3f17e0523ffba2c6f3c31` | Restricted; registered at source registration (section 18), binding 207. No. 24 read whole, with note 49 |
| Francis, *Amoris laetitia*, English PDF | `https://www.vatican.va/content/dam/francesco/pdf/apost_exhortations/documents/papa-francesco_esortazione-ap_20160319_amoris-laetitia_en.pdf` | the same | 1,330,556 bytes, `b2d37a6f684f1938bd4d60d64221eb8767170fb4587773856e6b0e26301e59d4` | Restricted; registered at source registration (section 18), binding 208. The English page registered earlier is only an index that leads to this file. Nos. 154, 156 and 269 read |
| *Nova Vulgata*: Luke, Psalms, Genesis, Sirach, Colossians, Hebrews | the addresses of the registered states | 2026-12-24T06:15Z, HTTP 200 (v24 run, iteration 4) | `e87c89af…`, `e508ed1c…`, `c7a864d1…`, `8b4dc581…`, `377d2812…`, `35c3de46…` | Registered restricted artifacts; bytes match; every appointed verse read |
| Readings page of 27 December 2026 | the Internet Archive capture named in `research/context.md` | 2026-12-24, HTTP 200 (v24 run, iteration 4) | 67,463 bytes, `347ec554…` | The raw page; the registered restricted text (8,953 bytes, `02d10071…`), extracted from it as its record prescribes, matches; compared verse by verse; deleted from scratch |
| Bede, *In Lucam*; Aquinas, *Super Heb.* 11 | as above | 2026-12-24T06:12Z, HTTP 200 (v24 run, iteration 4) | The same sizes and hashes as above | Read again: Bede on 2:16–52 and at other places where he returns to these verses; Aquinas, lectures 3 and 4 |
| Pius XI, *Casti connubii*, English | as above | 2026-12-24T07:14Z, HTTP 200 (v24 run, iteration 5) | 147,287 bytes, `6318da9b1d50ba92ff88b2486b2556bc00d0b9f00083b85bfc5f9226c955cd77` | Not the registered bytes: the page now carries a tag-manager script and a changed script address. The registered bytes (146,868, `cbe01281…`) were fetched from the Internet Archive's capture `20261124025817` of the same address, and the text of the two is identical. Nos. 23–30 and 72–78 read, with note 24; deleted from scratch |
| *Arcanum*, *Familiaris consortio*, *Mulieris dignitatem*, *Amoris laetitia* (PDF), *Lumen gentium* and *Gaudium et spes*, English | as above | 2026-12-24T07:14–07:15Z, HTTP 200 (v24 run, iteration 5) | The same sizes and hashes as above | Registered restricted artifacts; bytes match. Read again: *Arcanum* 9–12; *Familiaris consortio* 21–22 and 25; *Mulieris dignitatem* 23–24, with note 49; *Amoris laetitia* 153–157 and 268–270; *Lumen gentium* 56–58; *Gaudium et spes* 48–50; deleted from scratch |
| Catechism, the seventeen pages listed above | as above | the same | The same sizes and hashes as above | Registered restricted artifacts; bytes match. Read again at every number that Readings 1–3 and section 3 cite; deleted from scratch |
| Bede, *In Lucam* | as above | read 2026-12-24 (v24 run, iteration 5) from the copy fetched on 23 December | The same size and hash as above | Read on 1:27, 2:51 and 3:23 |
| *Nova Vulgata*: Luke, Psalms, Genesis, Sirach, Baruch, Colossians, Hebrews | the addresses of the registered states | 2026-12-24T08:17Z, HTTP 200 (v24 run, iteration 6) | `e87c89af…`, `e508ed1c…`, `c7a864d1…`, `8b4dc581…`, `b09e9ca6…`, `377d2812…`, `35c3de46…` | Registered restricted artifacts; bytes match; every appointed verse read beside the other texts; deleted from scratch |
| Readings page of 27 December 2026 | the Internet Archive capture named in `research/context.md` | the same | 67,463 bytes, `347ec554…` | The raw page; the registered restricted text (8,953 bytes, `02d10071…`), extracted from it as its record prescribes, matches; every appointed verse read; deleted from scratch |
| *Missale Romanum* (2002) and the United States altar book (third-party files) | as registered | 2026-12-24, HTTP 200 (v24 run, iteration 6) | 3,333,382 bytes, `0b458944…`; 56,408,992 bytes, `1cf11339…` | Registered restricted artifacts; bytes match; the formulary, the three Prefaces and the *Communicantes* read beside the owner's descriptions; deleted from scratch |
| *Ordo lectionum Missae* (1981) | as registered | the same | `ed4bc14e…` | Registered restricted artifact; bytes match; no. 17 read on the page images; deleted from scratch |
| Aquinas, *Super Heb.* 11 | as above | the same | 205,071 bytes, `66e8bbc4…` | Registered restricted artifact; bytes match; read on 11:8, 11:11 and 11:17–19; deleted from scratch |
| Bede, *In Lucam* | as above | read 2026-12-24 (v24 run, iteration 6) from a copy fetched on 24 December | The same size and hash as above | Read on 2:22–40 |

The times are in universal time. The rows marked iteration 3 were read on 23
December by local date, and those marked iterations 4, 5 and 6 on 24 December.
Every other source was read in the tracked library. The discover and formulary
outputs are receipts kept in scratch, listed with their hashes in the stage's
result notes. The pages fetched in iterations 4, 5 and 6 were deleted after
reading; the rows above keep their sizes and hashes.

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
  Sirach 3:20 (outside the reading). The Catechism quotes the reading's own
  verses (no. 2218) under the commandment that Christ fulfilled at Nazareth (no.
  532), and does not name the Presentation there. Bounded by the witnesses read.
- *No witness read draws the household duties of Colossians 3:18–21 from the
  Presentation.* Ambrose, Bede and the Catechism draw what children owe their
  parents from Luke 2:51, which this Mass does not read; the Catechism quotes
  Colossians 3:20 for the same commandment (no. 2217). Aquinas (III, q. 37, a.
  1, ad 2) draws from the circumcision a general duty to keep what is commanded
  us.
- *No witness read sets the promise of Genesis 15:1–6 beside Luke 2:22–40.* Bede
  (Hom. I.15) and Ambrose (*De Abraham* II.53) join the birds of Genesis 15:9 to
  it, and Bede, on 2:21, one verse before the Gospel, sets Genesis 15:6 and
  Isaac beside Jesus. Chrysostom (Hom. Gen. 49), Aquinas (*Super Heb.* 11, l. 3)
  and the Catechism (no. 489) join Sarah's conceiving to the Virgin's. The
  Catechism compares Abraham's faith with Mary's (nos. 144–149) and there notes
  Luke 2:35. Aquinas (III, q. 36, a. 5), with Augustine, joins the stars of
  Genesis 15:5 to the Magi, in an article that also speaks of Simeon and Anna.
  None says that the child whom Simeon holds is the heir of Genesis 15. Bounded
  by the witnesses read and by the search of the Catechism (section 1).
- *No witness read speaks, on Luke 2:40, of Mary and Joseph bringing the child
  up.* Bounded by Bede and Cyril on the verse. On 2:43–44, outside the Gospel,
  Bede speaks of the care of the parents by whom he was brought up, and Aquinas,
  without that verse, of Joseph as *nutritius* (III, q. 29, a. 1; q. 37, a. 2).
- *No witness read joins Genesis 21:8, Crevit puer, to Luke 2:40.* Bounded by
  the witnesses read on Genesis 21 (Augustine XVI.31; Chrysostom Hom. 45).
- *No commentator read, except Haydock and those he reports, names an occasion for
  Psalm 104.* Bounded by Augustine (§§1–6, as far as Coxe's abridged text
  prints them), Bellarmine (explanations 1–12, in abridgment), Athanasius,
  Eusebius and Theodoret at vv. 1–15.
- *No commentator read, except Bellarmine, Haydock and those Haydock reports,
  names a setting for Psalm 127.* Bounded by Augustine (§§1–5, as far as
  Coxe's abridged text prints them), Hilary (whole), Chrysostom (whole),
  Athanasius and Eusebius.
- *Augustine in Coxe's edition.* It condenses the Oxford translation and marks
  what it leaves out with ellipses: in Psalm 127, §§2–5, and in Psalm 104, §§1–3,
  5 and 6. What Augustine says in the omitted matter was not read, so no negative
  statement here covers it. His Latin was not read.

## 7. Material disagreement and complementary difference

1. **Sirach 3 in two Latin texts** (`propers/verified.md` finding 1). The
   Clementine and Douay–Rheims (here in Challoner's English) read at Vulgate 3:4
   "He that loveth God, shall obtain pardon for his sins" and at 3:16 "good
   shall be repaid to thee for the sin of thy mother"; the *Nova Vulgata* reads
   *Qui honorat patrem* and *nam pro peccatis ipsa plantabitur*. The proclaimed
   text goes with the *Nova Vulgata* in naming the father at 3:4 and no mother
   at 3:16, but has "atones" with the Greek, where the *Nova Vulgata* has
   *exorabit*. Lapide keeps the Clementine and reconciles it with the Syriac. A
   study must not build on the Clementine's "loveth God" or "sin of thy mother".
   Swete's Greek too honours the father at 3:4 and names no mother at 3:16. At
   3:15 the Greek does not decide in the same way: it has "in all thy strength",
   as the Clementine and the Douay–Rheims do, where the *Nova Vulgata* and the
   proclaimed text have "all the days of his life" (finding 1). So the Greek may
   not be cited as supporting the proclaimed text throughout.
2. **Psalm 128's household: literal or ecclesial.** Augustine reads the wife and
   children as the Church; Chrysostom keeps them literal, as additions to the
   fear of God; Hilary argues from Abraham that they cannot be the blessedness
   itself and reads the wife as wisdom; Bellarmine keeps them literal, a lesser
   blessing than the virginity of Mary and Joseph. The four agree that something
   greater than household goods is set before those who fear God. They do not
   agree that such goods are not promised: Chrysostom calls them a promise and
   the prizes of that time, and Bellarmine counts them among the blessings of
   the man who fears God. Reading 1 keeps all four, and follows Chrysostom and
   Bellarmine when it speaks of the home.
3. **Luke 2:34, the fall and the rising.** Ambrose: the Lord judges the merits
   of the just and the unjust. Cyril and Bede: unbelievers fall on the stone,
   believers rise. Basil (Epistle 260): the same persons fall and rise, the
   worse in them falling, the better rising. He rejects the two groups, because
   an unbeliever has never stood and has nowhere to fall from. These are
   different readings of *multorum*; Reading 3 keeps them apart. Bede's homily
   (I.15) adds a fourth: the one who falls has known the truth and turns back,
   and the warning is to the Christian who hears. It differs from Basil's one
   person, whose fall is for his good, and from Bede's own two groups in *In
   Lucam*. The homily is read in uncorrected OCR; the sense of these lines is
   clear, and short phrases only are quoted from them, where the OCR's slips are
   plain.
4. **Luke 2:35, the sword and Mary's knowledge.** Ambrose: the sword is the word
   of God; Mary's prudence is *haud ignara mysterii coelestis*. Bede: the sword
   is grief at the passion, and she did not doubt that he would overcome death.
   Cyril: the sword is the pain of seeing him crucified, not yet knowing that he
   would be mightier than death. Basil: the sword is the word that tests; at the
   passion a turbulence (σάλος) would be about her soul and some διάκρισις would
   touch even her, and after the scandal of the cross a swift healing would
   strengthen her heart, with the disciples', in faith. On whether Mary knew of
   the resurrection beforehand Bede and Cyril disagree; Basil does not say.
   Whether he gives her a doubt depends on διάκρισις, which stands twice in the
   passage: Houghton has "judgement" and then "a separation", Jackson "a kind of
   searching" and then "some doubt". The registered Spanish translation agrees
   with Jackson ("alguna duda"), and follows him so closely, to a misprinted
   verse number, that it is not counted as a second voice. The healing of a
   scandal, which strengthens faith, favours a sense near doubt, but that is
   this record's inference. `interpretations.md` therefore reports the word and
   both translations. Ambrosiaster says outright that she would doubt
   (*dubitaret*). Jackson's note 3166 reports that the Benedictine editor
   objected to Basil's interpretation as an error and supposed that it came from
   Origen's homilies on Luke; that editor was not read. Homily 17, read since,
   does say on this verse that Mary would be pierced by the sword of unbelief
   and wounded by the point of uncertainty, and it stands close to Basil in
   several turns. Aquinas reports Origen among those who take the sword as
   sorrow; the homily, in Jerome's Latin, does not bear that out, and the report
   is not repeated in a reading. Origen is censured and is used for context
   only. *What the Church holds.* The four Fathers are not four opinions on
   whether her faith failed. The Catechism (no. 149, with a note to this verse)
   teaches that it never wavered (and the same page, nos. 144–148, makes Mary
   the most perfect embodiment of the obedience of faith whose model is
   Abraham), and Aquinas (III, q. 27, a. 4) that she committed no actual sin; he
   understands the doubt of which some speak as wonder and inward debate, and
   cites Basil's letter for it. He quotes Basil in a Latin paraphrase and does
   not discuss διάκρισις. Reading 3 therefore excludes a failure of faith. It
   leaves open what the sword was and how much she foresaw, and prefers none of
   the four on those points.
5. **Hebrews 11:19, *in parabolam*.** Chrysostom: by the ram, a figure;
   Augustine: in the similitude of Christ, Isaac carrying the wood, the ram
   Christ; Aquinas: the ram the humanity crucified, Isaac the divinity unharmed.
   Ambrose, on Genesis 22 and not on this verse: Isaac the type of Christ about
   to suffer, and the ram Christ. Complementary, with different correspondences
   (Reading 2).
6. **Hebrews 11:11, the subject.** Sarah (Clementine, Douay–Rheims, Chrysostom)
   or Abraham (*Nova Vulgata*, the United States text). Reading 2 does not rest
   on either.
7. **Luke 2:22, *ejus* or *eorum*.** Bede reads *ejus* and answers that Mary
   needed no purification; the plural is the proclaimed text. Not a disagreement
   among authors; a textual difference between the study text and the Lectionary.
8. **Other places where the study text and the proclaimed text part.** They are
   all stated in `propers/verified.md` (findings 1–6 and 9). Several could
   change an argument. *Luke 2:35:* "soul" is in the Latin and the Douay–Rheims
   and not in the proclaimed text, which also sets the words on the sword
   between dashes, as the *Nova Vulgata* does. Ambrose and Bede argue from
   "soul"; Ambrose and Basil have the sword reveal the hearts, where the
   proclaimed order has the child and the sign do so. *Genesis 15:1:* heard in
   the Douay–Rheims, God may seem to be Abram's reward. No author read here
   takes it so at the loci read, and no reading here uses it. *Psalm 128:1–3 and
   5, Psalm 105:8, Colossians 3:13 and 15, Hebrews 11:8, 11 and 18, Luke 2:25
   and 2:40, Genesis 15:2 and 21:1:* an author argues from a word that the
   assembly does not hear. The table at the head of `interpretations.md` names
   him and the word. *Colossians 3:20:* the Latin and Chrysostom's text have
   "well-pleasing in the Lord", the Douay–Rheims and the proclaimed text "to the
   Lord". Chrysostom comments on the phrase, but no text tells the children to
   obey "in the Lord", and what he draws from it is given as his. *The rest*
   (Sirach 3:15, Genesis 15:6 and 21:2, Psalm 105:4 and 105:6, Colossians 3:12
   and 3:16, Hebrews 11:17, Luke 2:29, 2:34, 2:37 and 2:38, with the small
   points of Sirach 3:17, Hebrews 1:1 and Luke 2:25 on the Spirit) change no
   argument used here, and are to be noted at the verse.
9. **Luke 2:34, the sign.** Cyril: the cross. Bede: the faith of the cross.
   Basil: a sign in Scripture is properly a cross; a sign points to something
   strange and hidden; and because people do not stop quarrelling over the
   Lord's incarnation, he is the sign that is opposed. Ambrose says nothing of
   it (II.60–61). Cyril, Bede and Basil share the cross. Basil goes further, and
   with him the one contradicted is Christ himself. Bede's homily (I.15) says
   who contradicts: Jews and Gentiles from outside, and, what is graver, false
   brethren who profess the cross and deny it by their deeds (Titus 1:16). *How
   Basil's second step stands to his first* is not settled. Jackson, who
   translates the letter, has "Or else a sign is indicative of something strange
   and obscure seen by the simple but understood by the intelligent". Houghton,
   who translates the scholium, has "This is a sign indicative of something
   strange and obscure, seen by them but understood only by those who are ready
   for understanding". The Greek of the scholium (binding 141) has ο σημειον
   εστιν, printed without accents. This record takes ο as the relative, "which
   is a sign", said of the cross just named; that goes with Houghton. "Or else"
   would answer to a different word, so the letter's own text may differ here.
   That Greek was not read. The Greek of the conclusion, δια τουτο εις σημειον
   αντιλεγομενον, has no subject or verb of its own. Both translators supply "he
   is", from the sentence that brings in the sign: ουτος ουν εις πτωσιν και
   αναστασιν πολλων· εις δε σημειον αντιλεγομενον. The *Catena*'s other senses
   (section 3.8) are an unidentified extract, which also suggests that Christ is
   a sign but for another reason, and Origen's; Reading 3 rests on neither.
10. **Colossians 3:18, the ground of the command.** Chrysostom: for God's sake,
    not as to a master nor by nature alone, though he also speaks of an order
    and an authority from nature; the husband must love. Aquinas: divine law,
    and men's greater share of reason. They agree that husband and wife are both
    bound. Reading 1 takes the first of Chrysostom's grounds and does not take
    Aquinas's argument. Neither author, in these places, speaks of husbands and
    wives as subject to one another. *What the Church teaches* was read in
    iteration 4 (section 3.5). Leo XIII and Pius XI teach a headship of the
    husband and a subjection of the wife that is a companion's and not a
    servant's. Pius XI recognizes the same rights for both in what belongs to
    the dignity of the soul and to the marriage contract, and requires "a
    certain inequality and due accommodation" in other things. The Second
    Vatican Council teaches the equal dignity and mutual gift of the spouses.
    John Paul II, with Colossians 3:18 in his note, says that the subjection is
    to be understood as mutual and that the husband is head in giving himself
    up; Francis quotes an earlier catechesis of his on a mutual subjection. Both
    ways of speaking are reported in `interpretations.md`. How they stand
    together is not settled here: *Mulieris dignitatem* 24, *Amoris laetitia*
    156 and the Catechism's no. 1642 do not mention what Leo XIII and Pius XI
    say of it. The two pontificates' texts on mutual subjection that Reading 1
    uses are registered and bound (section 18).
11. **Luke 2:39 beside Matthew 2.** Bede: Luke left out what he knew Matthew had
    told; the Lord was afterwards carried to Egypt and came to Nazareth when
    Herod was dead. A Greek extract in the *Catena* has the return to Nazareth
    first and the flight later. The order differs. No reading turns on it, and
    `interpretations.md` says how a document should speak of the journey.
12. **Luke 2:22–24, the birds.** The letter of Leviticus 12 and Aquinas give
    them to the end of the purification after any birth; Cyril says that they
    were offered "as the firstborn and a male"; Bede, that they were given for
    the child. None calls them the firstborn's price, which Bede puts at five
    shekels. Aquinas adds that he willed legal victims to be offered for him who
    was the true victim (q. 37, a. 3, ad 3).
13. **Hebrews 11:17–18, the command and the promise.** Chrysostom: they agree by
    faith in the God who raises the dead. Augustine: God did not delight in
    human sacrifice, and was to be obeyed. Aquinas: God has authority over life
    and death. Ambrose and Chrysostom (Hom. Gen. 49): God did not will the son's
    death. Complementary; Reading 2 uses them all, each for his own point.

## 8. Chronology

`research/chronology-inputs.toml` was written from the manifest and verified
record. On 23 December 2026 the Psalm 105 entry was corrected, and `tools/tpt
proper-chronology record --write` and `annotations --presentation orientation-v4
--write` were run again against the current corpus. Every appointed locus has a
row: Luke 2:16 and the antiphon's basis 2:15; Ecclus 3:3–7, 14–17 (the Vulgate
numbering of the Lectionary's Sirach); Genesis 15:1–6 and 21:1–3; Psalm 127:1–5
(Vulgate; its title, which the Clementine prints inside v. 1, is inside the
query for v. 1) and 104:1–9 (vv. 1–6 and 8–9 as cited, v. 7 as sung and in the
response, v. 5 cited though not sung in the United States, and v. 1's *Alleluja*
title, inside the query for v. 1); Colossians 3:12–21 (and 3:12–17, and 3:15–16
for the Alleluia); Hebrews 11:8, 11–12, 17–19 and 1:1–2; Luke 2:22–40 and 2:22,
39–40; Baruch 3:38 and the antiphon's basis 3:36. Inspected outcomes: the Gospel
and the Entrance antiphon are dated (Luke's composition; the Presentation and
the Nativity as narrated events); Genesis is nonuniform (21:1–3 carries the
birth of Isaac, 15:1–6 only textual attestation), so no element-wide date is
printed for it; the Sirach, the psalms, the epistles and Baruch carry
composition or final-formation only, and both psalms print "Occasion date
unresolved". The v24 run changed only the descriptions of the seven composed
texts in the inputs, and generated the record, the annotations and the table
again after its last edit to a sealed file. Luke 2:39–40, the return to
Nazareth, is a narrated event without a date. The seven composed elements carry
their non-scriptural reasons. The Sirach row prints the Vulgate verse numbers
only.

**How to describe the row for Genesis 15:1–6.** Its only entry is "Textual
attestation … A.D. 1598". That is the date of a printed edition, the Clementine
Vulgate, in which the passage stands. It is not the date of the promise to Abram,
and it is not the date at which the passage was written; the page dates neither.
A study that refers to the row should say so in plain words, and should not set
1598 beside the birth of Isaac (Genesis 21:1–3) as if both were dates of events.
The corpus has no entry for the promise as a narrated event and none for the
composition of Genesis that reaches this passage. Whether to add one is a matter
for the corpus's owner; the shared corpus was not changed.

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
- *Augustine* (§§1–6, as Coxe's abridgment prints them), *Bellarmine*,
  *Athanasius*, *Eusebius* and *Theodoret* on the verses name no occasion.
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

**The setting of Psalm 127 (128).** The page gives no occasion here either, and
the evidence read does not supply a date.

- *The title*, "A gradual canticle", names neither an author nor an occasion.
- *Bellarmine* (explanation 1): the prophet teaches the exiles, on their return to
  their country, how to live so as not to be made captives again. He speaks of
  David as the author (explanation 2), so for him this is a prophet's
  instruction to people of a later age, not a statement of when it was written.
- *Haydock* (printed p. 790) reports that the psalm is a sequel to the one before
  it (Calmet) and promises happiness to the captives at their return if they are
  faithful (with a reference to 2 Esdras 9:38; Ferrand); and that it is "a sort
  of epithalamium", a marriage song (Moller).
- *Athanasius* hears it as said of those who believed after the apostles were
  appointed, and *Eusebius* of the calling of the nations. These are what the
  psalm is taken to foretell, not occasions of its composition.
- *Augustine* (in Coxe's abridgment), *Hilary* and *Chrysostom*, at the places
  read, name no occasion.
  Chrysostom says only that the people longed for peace because a long war had
  worn them down (section 4).

A study may say that some commentators hear the psalm addressed to the exiles
come home. It should name them, and print no date. The shared corpus was not
changed.

## 9. Rights

The approved United States English of the Missal and the Lectionary is not
retained or reproduced. Scripture is quoted from the public-domain Douay–Rheims
and Clementine; the *Nova Vulgata* only in short phrases for collation. The
orations, Prefaces and *Communicantes* are named by Latin incipit and described
in original words (owner). Of reception, quoted Latin comes from public-domain
printings (Migne, Schenkl, the Clementine); English quotations from NPNF, Payne
Smith, Dods and Coxe are public domain. The library's English of Chrysostom on
Psalm 127 and of Lapide are model translations held in the library; they are
paraphrased, not quoted. Houghton's English of the Codex Zacynthius scholia and
Thompson's of Aquinas on Colossians are used under the library's records and
paraphrased, with a few words of Houghton's quoted (CC BY 4.0). The Corpus
Thomisticum text is restricted; two short phrases are quoted. Guéranger's
English is public domain, as is the Dominican Fathers' English of the *Summa*.
The Catechism is under copyright and is quoted in short phrases, with two
sentences of no. 149. So are the documents of the Council and of the popes on
the Vatican's site, which are quoted in short phrases only; *Arcanum* may also be
quoted from its public-domain English of 1903. The Latin of Lapide and Bernard
comes from public-domain printings; the digital text of Origen's Homily 17 is
CC BY-SA 4.0, and a few words are quoted.

## 10. Unresolved leads, with outcomes

| Lead | Outcome |
| --- | --- |
| The 1922 Mame passage record of the 1921 Holy Family orations (printed p. 500) | Located, not read. Whether the present Prayer over the Offerings and Prayer after Communion revise the 1921 Secret and Postcommunion is for the owner's next audit, from the page image |
| Literal-search hits in Schuster vol. 3, Durandus, Rupert, Sicard, Beleth, Honorius and Amalarius (section 3.11) | Not read; each may comment on the Purification Gospel or the Christmas-octave Sunday, which share verses with this Gospel. Amalarius is censured (Quierzy, 838) and could supply context only |
| The shorter Colossians and the Psalm 105 strophe in the printed United States Lectionary | The calendars' own note and Just's comparison place the shorter Colossians in the 1998 edition; for the Psalm 105 strophe there is Just's comparison and the readings page (`research/context.md`). The printed page was not seen |
| The Greek of Sirach 3 | Read on 23 December in Swete's text; at 3:3 and 3:14 it stands with the proclaimed text, and at 3:13 with the Clementine (`propers/verified.md` finding 1) |
| Origen, *Hom. in Luc.* 13–16 and 18–20; Theodoret on Baruch, Colossians, Hebrews, Psalm 127 | Censured; not opened |
| Cassiodorus, Prosper, Lombard on the psalms; Lapide on Colossians, Hebrews and Genesis, and on the verses of Luke 2 not named in section 1 | Held, not opened. The readings rest on Fathers and Doctors read at the same places; what these would add was not tested |
| Petavius, *De incarnatione* XIV.1, and the Benedictine note on Basil's Letter 260, both named in Jackson's note 3166 | Not sought. They would show how later Catholic writers answered Basil. The Catechism and Aquinas settle what the reading needs |
| Church teaching on husband and wife, for Colossians 3:18 | Sought and read in iteration 4 at the Vatican's site (sections 3.5 and 5). All of them are registered and bound (bindings 163–166, 202, 204, 205 and 207–210; section 18). The catechesis of 11 August 1982 was read only as *Amoris laetitia* quotes it. The *Catechism of the Council of Trent* on marriage and Pius XII's addresses to spouses were not sought |
| The Greek of Basil's Letter 260, section 8, in a printed edition of the letter | Not read. It would show whether the letter, like the scholium, joins "something strange and obscure" to the cross, or offers it as another sense (section 7, item 9). No claim turns on it |
| Augustine's Latin on Psalms 104 and 127, where Coxe abridges | Not read (section 6) |
| Bellarmine's Latin on Psalm 127:3, where he names Mary and Joseph | Not read; the claim rests on O'Sullivan's abridged English. The Vivès facsimile (vol. II) is registered as remote and would settle the wording |

## 11. What source registration has to do

From iteration 6 of the research of the v24 run, done (section 20):

1. Review bindings 16, 31, 75, 77, 100 and 108, whose contexts research
   corrected or completed, and their rows, which it re-pinned. No source, locus,
   state, fingerprint or disposition changed, and no binding or row was added.

From iteration 5 of the research of the v24 run, both done (section 19):

1. Review bindings 41, 164, 206 and 207, whose contexts research corrected or
   completed, with the loci of 41 (Luke 1:27 and 3:23) and 164 (no. 23), and
   their rows: the four rows of binding 41 re-pinned, one more written for it,
   and the rows of 164, 206 and 207 re-pinned (240 rows for 210 bindings). No
   source, state or fingerprint changed.
2. The Vatican's site was not serving the registered bytes of *Casti connubii*
   when research fetched it again (section 5). The text is the same, and the
   registered bytes can be had from the Internet Archive's capture
   `20261124025817`. Decide whether the library's record should name that
   capture.

From iteration 4 of the research of the v24 run, items 1–3 done and item 4 open
(section 18):

1. Register, as metadata only (restricted), and bind as official teaching: the
   eight pages of the Catechism marked in section 5 as not held (`__P1N`,
   `__P22`, `__P23`, `__P54`, `__P66`, `__P7S`, `__P7U`, `__P91`), in
   `edition.catholic-church.catechism.english-vatican-archive-2003`; John Paul
   II, *Mulieris dignitatem*, English; and the English PDF of Francis, *Amoris
   laetitia*, beside the index page that the library holds. Reading 1 rests on
   `__P7U` (nos. 2217–2218), `__P54` (no. 1642), *Mulieris dignitatem* 24 and
   *Amoris laetitia* 156; Reading 2 on `__P22` (no. 706) and `__P91` (nos.
   2571–2572). The others are supporting.
2. The registered English records of *Casti connubii* and *Familiaris consortio*
   name an address and carry no hash, so bindings 164 and 166 are leads. Section
   5 has the size and hash of what was read. Register the bytes, then make both
   official teaching. The English of *Arcanum* is in the same state; its Latin
   is bound (165).
3. Review the new bindings 158–198 and their rows, the new rows for bindings 41,
   42, 80 and 144 (226 rows for 198 bindings), and the rows re-pinned for the
   bindings that the header of `source-bindings.toml` names for this iteration.
   Binding 95 (Ambrose, *Hexameron* 5.62) is no longer a lead.
4. Consider passage records for Bede's Homily I.15 on Luke 2:34–35, once its
   columns are collated with the page images (the OCR misreads several words),
   and for Aquinas, *Summa* III, q. 28, a. 1, ad 1, q. 36, aa. 3 and 6, q. 37,
   a. 3, ad 1, and q. 37, a. 4, ad 1. The other replies read there have records
   already.

From iteration 3 of the research of the v24 run, all done (section 17):

1. Register, as metadata only (restricted), the two pages of the Catechism that
   the library did not hold: nos. 144–149 (`__PV.HTM`) and the page with no. 165
   (`__PX.HTM`), in the edition that already holds `__P1L` and `__P2C`,
   `edition.catholic-church.catechism.english-vatican-archive-2003`. Bind both
   and write their rows. Reading 3 rests on no. 149. Only no. 165's phrase
   "night of faith" comes from the second.
2. Review the new bindings 142–155 and their 17 rows, and the new row for Bede
   on Luke 2:46–52 (binding 41): 163 rows for 155 bindings.
3. Review the rows re-pinned for bindings 29, 30, 35, 41 (two rows), 42 (two
   rows), 44 (two rows), 45, 46, 68, 73, 92, 112 and 132, whose contexts
   research completed or corrected. No source, state or fingerprint of an
   existing binding changed; the loci of binding 41 were extended to what was
   read.
4. Consider passage records for Aquinas, *Summa* III, q. 27, a. 4 (second
   objection, corpus and second reply) and q. 28, a. 2 (first objection and
   reply), in the tracked Latin and English.

From iteration 2 of the research of the v24 run, all done (section 16):

1. Review the new binding 141, the Greek of scholium 086-1, and its row. The
   passage is held and carries its canonical edge at Luke 2:34. That makes 145
   rows for 141 bindings.
2. Review the rows re-pinned for bindings 16, 31, 32, 35, 41 (two rows), 49, 112
   and 140. Research completed or corrected their contexts and changed no source,
   locus, state or fingerprint.
3. Complete the description of the passage record for Basil's Letter 260,
   sections 6–9. Its `context` says "the sign is the cross" and leaves out that
   Christ is the sign that is opposed. The passage's text is whole and right.

From iteration 1 of the research of the v24 run, 23 December 2026, done (section
15): review the rows re-pinned for bindings 44, 48, 49, 52, 54, 58, 73, 75, 76,
77, 79, 80, 84 and 112. Research corrected or completed their contexts and
changed no source, locus, state or fingerprint. Review also the three bindings
and rows it added: 138 and 139, the Greek of scholia 087-1 and 088-1, whose
passages carry canonical edges at Luke 2:35; and 140, Jackson's English of
Basil's Letter 260, sections 6–9, in the library's tracked copy of the volume,
which research left deferred for want of a passage record. That makes 144 rows
for 140 bindings; the counts in section 14 are those of the stage it describes.

From the research of the v24 run, 23 December 2026, both done (section 14):

1. Review the rows for bindings 132 (the United States altar book) and 133–135
   (Chrysostom on Psalm 127, sections 1, 2 and 4), for `haydock-ps-127-setting`,
   and the rows re-pinned for bindings 15, 73, 81, 86, 113 and 118, all of which
   research wrote.
2. Register the page image of Haydock's p. 790 (section 5) as p. 769 was
   registered, or leave the note at the text layer. Nothing in a reading rests
   on it. The image proved to be held already.

From the research of the v23 run, 23 December 2026, all done (section 13):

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
was made; the existing one is bound. `context.md` then listed this state as not in the
library; it has since been corrected.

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

## 14. Source registration of the v24 run, 23 December 2026

Done by the source-registration stage (iteration 0) of the v24 run
`87e69df1bbc191a8`. No source text passed through a model.

**The page image of Haydock's p. 790 was already held.** Its 1,547,611 bytes and
SHA-256 are those of
`artifact.george-leo-haydock.douay-rheims-with-haydock-commentary.2014-loreto-feeney-memorial.page-825-ae86732a`,
registered on 9 November 2026 for the note on Psalm 129. No second record was
made; the existing one is bound (binding 136). The notes on Psalm 127 were read
in the image and say what section 8 reports. No passage record was made for
them: a passage controlled by this image would need a page count that its record
does not state, and changing the record would unsettle another guide's binding.
The printed citation is 2 Esdras 9:38; the optical layer has "ix. 88".

**The rows research wrote.** Those for bindings 15, 73, 81, 86, 113, 118 and
132–135 were compared with their witnesses. The Nova Vulgata page of Luke and the
third-party file of the altar book were fetched again, matched their registered
hashes, and were deleted after the bound verses of Luke and the pages and headings
of the altar book had been checked. All the rows stand
except these:

- *Lapide on Baruch 3:38* (binding 86). The records said that Paul alludes to
  the verse in Hebrews 1:1. In Lapide's Latin, *Huc alludit S. Paulus, Hebr. I,
  1* follows a quotation of Bernard on the Word made flesh and the love Christ
  showed us, and Titus 3:4 and 2:11 come next. Paul is said to allude to that
  love, or to the coming in the flesh; Lapide does not say that he has Baruch in
  view. The context and the row are corrected, and the Latin is bound (binding
  137). `interpretations.md` and `propers/verified.md` had the older wording
  when this stage ended; iteration 1 of the research corrected both (section 1).
- *Haydock on Psalm 127* (binding 113). The row for the optical layer is rejected
  in favour of the page image, as the row for Psalm 104 was.

**One older context corrected.** Augustine, *Civ. Dei* XVIII.33 (binding 59),
quotes Baruch from "This is my God", which is 3:36 in the Vulgate numbering, not
3:35.

**Dispositions.** `source-dispositions.toml` has 141 rows for the 137 bindings:
80 admitted, 9 deferred, 3 rejected, 42 not commentary and 7 leads. Every
admitted passage has its canonical Scripture edge, and none was added or changed.
The deferred rows are those of sections 12 and 13, with one more:

| Key | Witness | Candidate extent | Missing |
| --- | --- | --- | --- |
| `haydock-ps-127-proposed-settings` | Haydock, notes to Psalm 127 | Psalm 127:1–6 | author standing, publishable controller, verified transcription, passage record |

The library still has no checked text of Bede on Luke 2:22–40 or of his Homilies
I.6 and I.15, none of Guéranger's Purification page, and no publishable text of
Aquinas on Hebrews 11, so those rows remain deferred for the reasons given.

**Checks.** On 2026-12-23, on the final source records, `tools/source-library
validate --bindings` passed for this leaf's 137 bindings, and the
source-dispositions handoff check and the research-phase check passed in source
mode. `tools/source-library validate` for the whole library did not pass. It
reported nothing in this leaf or in any record it binds. It reported one stale
fingerprint in the leaf for Mary, Mother of God (its `bindings[70]`), and nine
files, eight page images and one PDF, that Git ignores and this checkout does not
hold. No record under `src/sources/` was added or changed. The derived registers
and the publication inventory were not refreshed.

## 15. Source registration of the v24 run, iteration 1, 23 December 2026

Done by the source-registration stage (iteration 1) of the v24 run
`87e69df1bbc191a8`. No source text passed through a model.

**The rows research changed.** Those for bindings 44, 48, 49, 52, 54, 58, 73, 75,
76, 77, 79, 80, 84 and 112, and the new rows for 138–140, were compared with
their witnesses. Aquinas on Hebrews 11 was fetched again, matched its registered
hash (205,071 bytes, `66e8bbc4…`), was read at lecture 4 and deleted. Every
binding names the witness that was read, and every context says what it says. No
binding was changed.

**A new admitted excerpt.** The library had a work record for Basil's Letter 260
to Optimus and the whole letter in Jackson's English, in its tracked copy of
the 1895 volume, but no English edition or passage of the letter itself. It now
has both. Sections 6–9, the end of the letter, are
`passage.basil-of-caesarea.epistula-ad-optimum-260.1895-edinburgh-npnf-ccel.sections-6-9`,
transcribed from the tracked bytes (lines 37592–37657), with its canonical edge
at Luke 2:34–35 and Hebrews 4:12 in
`src/sources/commentary/fragment-loci/Luke.yaml`. The bounds are the letter's
own: section 6 opens Optimus's second question and section 9 closes the letter.
The edge gives the date 377, which is where Jackson's note 3143 places the
letter. The edges of the three scholia from the same letter give no date and
were not changed.

**Dispositions.** `source-dispositions.toml` has 144 rows for the 140 bindings:
83 admitted, 9 deferred, 3 rejected, 42 not commentary and 7 leads. The deferred
rows are those of sections 12–14.

**Checks.** On 2026-12-23, on the final records, `tools/source-library validate
--bindings` passed for this leaf's 140 bindings, and so did the
source-dispositions handoff check in source mode, which tests the new edge
through the Catena. `tools/source-library validate` for the whole library was run
once, before the last edit. It found faults in the line divisions of the new
passage's transcription; these were corrected, with no change of wording, and the
library's own record checks then passed on the new records and their volume. The
whole-library command was not run again. Its other errors were those of
section 14: the stale pin in the leaf for Mary, Mother of God, and nine files
that Git ignores. The registers that count Catena fragments
(`docs/catena-collection.md`, `docs/septuagint-index.md`) and the source and
publication inventories were not refreshed.

## 16. Source registration of the v24 run, iteration 2, 23 December 2026

Done by the source-registration stage (iteration 2) of the v24 run
`87e69df1bbc191a8`. No source text passed through a model.

**The rows research changed.** Those for bindings 16, 31, 32, 35, 41 (two rows),
49, 112 and 140, and the new row for 141, were compared with their witnesses:
Ambrose, Bede, scholium 086-1 in Greek and in Houghton's English, section 8 of
Jackson's English, and page 90 of the *Catena*. The *Nova Vulgata* page of the
Psalms was fetched again, matched its registered hash, was read at Psalm 127
(128):1–3 and at the end of the verse on the covenant with Abraham, and was
deleted. Every binding names the witness that was read, and every context says
what it says. The context of binding 16 gave the date of research's reading as
24 December, which is the date in universal time and not the local date used
elsewhere here; it now names the iteration instead, and its row was re-pinned.

**The passage record for Basil's Letter 260, sections 6–9.** Its description said
only that the sign is the cross. It now gives all that Basil says of the sign,
ending with Christ as the sign that is spoken against, and its notes give
Houghton's "This is a sign" beside Jackson's "Or else". The text, lines and
canonical edge are unchanged. No record was created: the Greek of scholium 086-1
was already held, with its edge at Luke 2:34.

**Dispositions.** `source-dispositions.toml` has 145 rows for the 141 bindings:
84 admitted, 9 deferred, 3 rejected, 42 not commentary and 7 leads.

**Checks.** On 2026-12-23, on the final source records, `tools/source-library
validate --bindings` passed for this leaf's 141 bindings, and the
source-dispositions handoff check passed in source mode. `tools/source-library
validate` for the whole library, run once after the last of those edits, did not
pass. Its ten errors are those of section 14, the stale pin in the leaf for Mary,
Mother of God, and nine files that Git ignores; none is in this leaf or in a
record it binds. The derived registers and inventories were not refreshed.

## 17. Source registration of the v24 run, iteration 3, 23 December 2026

Done by the source-registration stage (iteration 3) of the v24 run
`87e69df1bbc191a8`. No source text passed through a model.

**Two pages of the Catechism.** Neither was in the library. Both were fetched
again and matched the size and hash that research recorded:

| Record, in `edition.catholic-church.catechism.english-vatican-archive-2003` | Bytes and SHA-256 | What was read |
| --- | --- | --- |
| `…vatican-eng0015-pv-html-7b60dcfa` | 8,403, `7b60dcfa…` | Nos. 144–149, the whole page; no. 149 and its note to Luke 2:35 |
| `…vatican-eng0015-px-html-6583a07e` | 17,574, `6583a07e…` | Nos. 153–165, the whole page; no. 165 and its note 52 |

Both are restricted: identified by hash and extent, with no bytes retained. They
are bindings 156 and 157, each with a row as official teaching and not
commentary. The scratch copies were deleted.

**The rows research changed.** The new bindings 142–155, the row for Bede on Luke
2:46–52, and the rows re-pinned for bindings 29, 30, 35, 41, 42, 44, 45, 46, 68,
73, 92 and 112 were compared with their witnesses. The Catechism pages for nos.
493, 529–533 and 964 were fetched again, matched their registered hashes and were
deleted. Every one of these bindings names the witness that was read, and every
context says what it says; none was changed. The altar book of binding 132 was
not opened again: its row was read against the binding only. The row for Bede on
2:46–52 now gives the lines and columns of the three comments (wikitext lines
237–247, PL 92, cols. 349–350).

**Five new passages of Aquinas.** Three complete replies of the *Summa
theologiae*, Part III, have passage records and canonical edges in
`src/sources/commentary/fragment-loci/Luke.yaml`, each controlled by the artifact
already bound:

| Reply | Edge | Witnesses |
| --- | --- | --- |
| Q. 27, a. 4, ad 2 | Luke 2:35 | Latin (Corpus Thomisticum), English (Dominican Fathers) |
| Q. 28, a. 2, ad 1 | Luke 2:23 | the same |
| Q. 37, a. 4, ad 2 | Luke 2:22; Leviticus 12:2 | Latin |

The records for q. 27 say that Aquinas's report of Origen does not match Origen's
homily. The objections and corpora read with the first two replies have rows of
their own. Those of q. 27 are rejected for the shared corpus, because they expound
no verse, and stay as this study's evidence. Those of q. 28 are deferred on Isaiah
7:14, for want of a passage record.

**Dispositions.** `source-dispositions.toml` has 169 rows for the 157 bindings:
98 admitted, 12 deferred, 5 rejected, 47 not commentary and 7 leads.

**Checks.** On 2026-12-23, on the final source records, `tools/source-library validate
--bindings` passed for this leaf's 157 bindings, and so did the
source-dispositions handoff check and the research-phase check in source mode and
the content preflight. The Catena's own check of every fragment passed; one
sentence describing an English version was reworded after it began, and the
handoff check passed on the final wording. `tools/source-library validate` for the
whole library, run once after the last edit to a source record, did not pass. Its
ten errors are those of section 14, the stale pin in the leaf for Mary, Mother of
God, and nine files that Git ignores; none is in this leaf or in a record it
binds. The registers that count Catena fragments (`docs/catena-collection.md`,
`docs/septuagint-index.md`) and the source and publication inventories were not
refreshed.

## 18. Source registration of the v24 run, iteration 4, 24 December 2026

Done by the source-registration stage (iteration 4) of the v24 run
`87e69df1bbc191a8`. No source text passed through a model.

**Church teaching registered.** The library held the bytes of none of these. Each
was fetched again on 24 December 2026 and matched the size and hash that research
recorded in section 5:

| Source | Record | Binding |
| --- | --- | --- |
| Catechism, nos. 574–591 | `…vatican-eng0015-p1n-html-754db478` | 199 |
| Catechism, nos. 702–716 | `…vatican-eng0015-p22-html-7964ca4f` | 200 |
| Catechism, nos. 717–730 | `…vatican-eng0015-p23-html-7dbd8412` | 201 |
| Catechism, nos. 1638–1642 | `…vatican-eng0015-p54-html-f69c8363` | 202 |
| Catechism, nos. 1812–1829 | `…vatican-eng0015-p66-html-c31461fd` | 203 |
| Catechism, nos. 2201–2206 | `…vatican-eng0015-p7s-html-0eb04d42` | 204 |
| Catechism, nos. 2214–2231 | `…vatican-eng0015-p7u-html-121c93a7` | 205 |
| Catechism, nos. 2568–2589 | `…vatican-eng0015-p91-html-5eeabbee` | 206 |
| *Casti connubii*, English | `…2026-10-26-vatican-en.official-html-cbe01281` | 164 |
| *Familiaris consortio*, English | `…2026-10-26-vatican-en.official-html-bd63b993` | 166 |
| *Mulieris dignitatem*, English | `…2026-12-24-vatican-en.official-html-a7218c2d` | 207 |
| *Amoris laetitia*, English PDF | `…2026-10-26-vatican-en.official-pdf-b2d37a6f` | 208 |
| *Arcanum*, English | `…2026-10-26-vatican-en.official-html-6d6c222c` | 209 |

The Catechism's pages are in
`edition.catholic-church.catechism.english-vatican-archive-2003`. *Mulieris
dignitatem* is a new work in the library; the other papal texts stand beside the
records that named only their addresses. All thirteen are restricted: identified
by hash and extent, with no bytes retained. The scratch copies were deleted.

**A text that may be quoted.** The library already held the English of *Arcanum*
printed by Benziger in 1903, tracked and in the public domain. The paragraph on
husband and wife reads there as it does in the Vatican's no. 11, apart from
quotation marks and the form of the notes. It is binding 210.

**What the texts say.** Each was read at the places its binding names. They say
what sections 3 and 7 report. One thing is added to the context of binding 164:
*Casti connubii* 76, after affirming equality in the rights that belong to the
dignity of the soul and to the marriage contract, says that in other things there
must be "a certain inequality and due accommodation".

**What was corrected.** The bindings and rows that iteration 4 of the research
changed or added were compared with their witnesses.

- Binding 46 is a passage that stops at the opening of Cyril's Sermon V, yet its
  context reported what he says on Luke 2:48. Those words are in the same
  sermon at lines 197–207 of the artifact of binding 44. They are now bound
  there, with a deferred row for Luke 2:42–49.
- The row for Aquinas, *Summa* III, q. 29, aa. 1–2, gave Matthew 1:18–20 as the
  text the corpora expound. They quote and expound Matthew 1:20.

The other contexts and rows stand.

**Left open.** No passage record was made for Bede's Homily I.15 or for the
replies of Aquinas in section 11, item 4. Each has a deferred row that names what
is missing. The study may cite them from the bound artifacts.

**Dispositions.** `source-dispositions.toml` has 239 rows for the 210 bindings:
138 admitted, 21 deferred, 6 rejected, 68 not commentary and 6 leads.

**Checks.** On 24 December 2026, `tools/source-library validate --bindings`
passed for this leaf's 210 bindings, and so did the source-dispositions handoff
check, the research-phase check in source mode and the content preflight.
`tools/source-library validate` for the whole library, run once after the last
edit to a source record, did not pass. Its ten errors are those of section 14, the
stale pin in the leaf for Mary, Mother of God, and nine files that Git ignores;
none is in this leaf or in a record it binds. The source and publication
inventories were not refreshed.

## 19. Source registration of the v24 run, iteration 5, 24 December 2026

Done by the source-registration stage (iteration 5) of the v24 run
`87e69df1bbc191a8`. No source text passed through a model. No source, binding or
passage was added.

**The bindings that research changed.** Each witness was fetched again, matched
its registered size and hash, and was read at the places its binding names.

- *Binding 41*, Bede on Luke 1:27 and 3:23. The context is right. The words on
  3:23 at line 303 stand in column 361 of PL 92, not 360–361, and the comment on
  that verse begins at line 301; the row now says both. The row stays deferred.
  The library's checked transcriptions of the 1862 printing have Luke 1:32–33,
  2:7, 2:13–21 and 4:22, and neither of these places.
- *Binding 164*, *Casti connubii* 23, 26–30 and 74–77, with notes 24 and 29. The
  context is right.
- *Binding 206*, Catechism 2570–2573, and *binding 207*, *Mulieris dignitatem* 24
  with note 49. Both contexts are right, and their rows stand.

**The two states of the *Casti connubii* page.** At 07:25Z the Vatican's address
again served 147,287 bytes, `6318da9b…`. The Internet Archive's capture
`20261124025817`, taken in its raw form and decoded, is the registered 146,868
bytes, `cbe01281…`. The two differ only in a tag-manager script and the address of
one script file; their text is the same, so the second state is not registered.
The captures of 16 October and 24 November hold the registered state, and those
of 21 October and 14 November the other: the address has served both by turns. The
artifact record keeps the Vatican's address and now names the capture in its
provenance. That changed its fingerprint, so binding 164 and its row were pinned
again. The scratch copies were deleted.

**Dispositions.** `source-dispositions.toml` has 240 rows for the 210 bindings:
138 admitted, 22 deferred, 6 rejected, 68 not commentary and 6 leads.

**Checks.** On 24 December 2026, on the final source records, `tools/source-library
validate --bindings` passed for this leaf's 210 bindings, and so did the
source-dispositions handoff check, the chronology checks, the research-phase check
in source mode and the content preflight. `tools/source-library validate` for the
whole library, run once after the last edit to a source record, did not pass. Its
ten errors are those of section 14, the stale pin in the leaf for Mary, Mother of
God, and nine files that Git ignores; none is in this leaf or in a record it
binds. The source and publication inventories were not refreshed.

## 20. Source registration of the v24 run, iteration 6, 24 December 2026

Done by the source-registration stage (iteration 6) of the v24 run
`87e69df1bbc191a8`. No source, binding, row or passage was added, and no source
record was changed.

**The bindings that research changed.** Each binding names the witness that was
read. The restricted pages were fetched again and matched their registered sizes
and hashes; the others are held in the library.

- *Binding 16*, the *Nova Vulgata* on Psalms 127:1–5 and 104:1–9. The context is
  right: at 104:4 it has *Quaerite Dominum et potentiam eius*, where the
  Clementine has *confirmamini* and the proclaimed text names the Lord's strength
  without making it a second thing to seek.
- *Binding 31*, Ambrose II.58. The context and the row's new reason are right.
- *Binding 75*, Chrysostom's Homily 10, read at 3:18–21. What it reports is right.
  Its clause on 3:20 could be read in two ways, and now gives his point in full:
  that we should act first from what pleases God and not from nature only. The row
  was pinned again.
- *Binding 77*, Aquinas on Colossians 3, lecture 4. The context and the row's new
  reason are right. He glosses the phrase *id est, in lege Domini*.
- *Binding 100*, the *Nova Vulgata* on Colossians 3:12–21. The context is right: at
  3:20 *in Domino* follows *placitum est*, as in the Clementine.
- *Binding 108*, Swete's Greek of Sirach 3:1–21. The context is right, and so is
  what it says there of the *Nova Vulgata*, the Clementine and the proclaimed
  text.

**The readings page.** Section 5 had said that the raw page in the Internet
Archive's capture was the registered artifact. What is registered is the text
extracted from it. The extraction was made again and gave the registered 8,953
bytes and hash, and the two rows now say so. The scratch copies were deleted.

**Dispositions.** `source-dispositions.toml` has 240 rows for the 210 bindings:
138 admitted, 22 deferred, 6 rejected, 68 not commentary and 6 leads. No
disposition, missing criterion or extent changed.

**Checks.** On 24 December 2026, on the final records, `tools/source-library
validate --bindings` passed for this leaf's 210 bindings, and so did the
source-dispositions handoff check, the chronology checks, the research-phase check
in source mode and the content preflight. `tools/source-library validate` for the
whole library was not run again, because nothing under `src/sources/` changed; its
last result is in section 19. The source and publication inventories were not
refreshed.
