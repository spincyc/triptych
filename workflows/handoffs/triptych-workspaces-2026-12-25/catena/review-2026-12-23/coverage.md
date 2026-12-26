# Coverage review: commentary across all 73 books

Lane: completeness. Date: 2026-12-23. Read-only; nothing in the repository was changed.
The full table is `coverage.csv` in this directory (73 rows). A shorter form is in the appendix.

## Verdict

The breadth is real. Of 35,809 verses, 35,737 have at least one comment, and every book has some.
The depth is not yet what the headline counts suggest. One author, Cornelius a Lapide, supplies 47% of
the distinct comments, and 8,189 verses (23%) have no author earlier than 1500. The English is 83%
AI-only. Several of the greatest commentaries are already on disk but not on the page.
The largest gains now come from publishing held texts, not from finding new ones.

## How the figures were made

- Source: the published `index.json` and the 73 `books/*.json.gz` files served on port 8700. Register claims were not used.
- **Fragment**: one published record. An original and its English translation are two fragments.
- **Distinct passage**: fragments joined when the data pairs them through `english_versions`, or when they share a work, locator and primary verse range. This collapses languages and duplicate editions. It is my measure, not the project's.
- **Era**: by the work's date, or by the author's lifetime when undated. Ante-Nicene to 325, post-Nicene 326–749 (so Bede is here), medieval 750–1499, early modern from 1500.
- **Tradition**: by the author's language group, not the language of the text shown.
- **AI or human English**: by the credited translator. Uncredited translations are not counted as human.

## Reconciliation with `docs/catena-collection.md`

| Measure | Count |
|---|--:|
| Register "Fragments" column, summed | 105,428 |
| My per-book fragment counts, summed | 105,428 (every one of the 73 books matches) |
| Unique fragments | 94,280 |
| Sum of per-chapter counts in the index | 126,373 |
| Distinct passages, unique | 45,994 |
| Distinct passages, summed by book | 50,815 |
| Author labels / works / editions | 53 / 349 / 813 |

The three larger totals differ because a fragment that spans books or chapters is counted in each.
The register is arithmetically right. Its wording is not: see finding 5.

## Findings

### 1. Major: a quarter of the Bible has no commentator before 1500
**Evidence (fact).** 7,773 verses have only Lapide. Adding Challoner's notes makes 8,116 with only those two. 8,189 have no pre-1500 author. Lapide's share of distinct passages is 95% in 2 Esdras and Judith, 93% in 1 Esdras and Ecclesiasticus, 91% in 1 Machabees, 90% in Tobias, 87% in Esther, 84% in Wisdom, 81% in Proverbs, 2 Paralipomenon and 2 Machabees, 79% in Acts, and 71% in the Apocalypse. He is the largest author in 63 of 73 books.
**Consequence.** On these pages a "catena" is one Jesuit's commentary. A reader may take it for the voice of the tradition.
**Fix.** (a) Show an author count per chapter and say plainly when a chapter has one author. Size S. (b) Acquire ranks 2 and 3 below. Bede on Ezra–Nehemiah, Tobias, Proverbs and Samuel, with Rabanus on Machabees and Wisdom, covers books that hold 2,961 of the 7,773 Lapide-only verses. That is an upper bound, since neither author treats every verse. Size M.

### 2. Major: the best held commentaries are not published
**Evidence (fact).** Sizes are of the text artifacts on disk.

| Work | Held | Published now |
|---|---|---|
| Gregory, Moralia on Job, English, Oxford 1844–50 | 4,481 kB, public domain | 4 fragments |
| Augustine, Enarrationes, English, NPNF I/8 (abridged) | 5,029 kB, public domain | English on 67 of 150 psalms |
| Bellarmine on the Psalms, English, O'Sullivan 1866 | 2,161 kB, public domain | English on 64 of 150 psalms |
| Catena Aurea on Luke, Oxford | 2,106 kB (OCR) | 30 fragments, 20 of 1,151 verses |
| Catena Aurea on John, Oxford | 1,749 kB (OCR) | 0 of 879 verses |
| Lapide, human English (Mossman and others), 8 volumes | about 1 MB each (OCR) | a handful |
| Bede on Luke, PL 92 | 3,783 kB (OCR) | 45 passages |
| Bede on Acts, AI English, CC BY-SA 4.0 | 186 kB | 0 |
| Bede on the Apocalypse, Marshall 1878 | 334 kB | 8 English fragments |
| Bede, Gospel homilies, PL 94 | 3,881 kB (OCR) | 0 |

**Consequence.** Matthew and Mark have a complete Catena Aurea; Luke and John look as if Aquinas barely touched them.
**Fix.** Segment and link these first, in the order of the ranking. Size M each; Moralia L.

### 3. Major: Job is the weakest major book
**Evidence (fact).** 239 distinct passages for 1,070 verses. The median verse has one. 638 verses have a single author. All 72 verses in the whole Bible with nothing at all are in Job (for example 1:2, 3:2, 8:1-3, 18:1-4, 40:12-28, 41:2-24, 42:1-6, 42:13-16). Lapide did not write on Job, so nothing fills the gap.
**Consequence.** A reader who opens Job looking for the Moralia finds four extracts.
**Fix.** Publish the held Moralia. It comments on Job consecutively, so it should close all or nearly all of the 72 gaps (inference; not tested verse by verse). Size L. Haydock would then cover the rest.

### 4. Major: most of the English is AI translation, and the counts do not say so
**Evidence (fact).** By distinct passage: 83% AI-only English, 10% human English, 7% no English. 39,966 of 43,748 English translation fragments are AI. 26,795 verses (75%) have no human English. Two AI-translating hosts, Lapide.org and Sophia Scriptura, supply about 81% of all fragments. In 16 books human English is 5% or less.
**Consequence.** "Has English" overstates what a careful reader can rely on or quote. The owner's rule is that translation status is never overstated.
**Fix.** Count human and AI English separately in the register and index, and offer a filter. Size S–M. Pair the held Mossman volumes and Moralia to raise the human share. I did not review how the page labels each fragment; that belongs to another lane.

### 5. Major: the fragment count is about twice the number of comments
**Evidence (fact).** `docs/catena-collection.md:5` says the fragment column "counts distinct passages". It counts records: 94,280 unique fragments collapse to 45,994 distinct passages, a ratio of 2.05. Genesis shows 12,106 fragments and 5,110 passages. Within that:
- 700 surplus fragments in 698 exact-duplicate groups (Ambrose 451, Haimo 212, Augustine 28).
- 959 near-duplicates at 60% or more shared wording, counted within one passage and language.
- 688 fragments (195,000 words) lie wholly inside another fragment of the same edition. 538 are the Hexameron, shown both as whole homilies and as sections.
- 1,235 passages have two or more English editions. De Cain et Abel has up to five.
- One text appears twice under two spellings: `passage.gregory-the-great.homiliae-in-evangelia.wikisource-web-2026-09-17.20.1-15-luke-3` and `…20.1-14-luke-3`; also `…6.1-6-matt-11` and `…6.1-6-matthew-11`.

**Consequence.** Readers scroll past the same comment several times, and the collection claims about twice its real size.
**Fix.** Publish the distinct count beside the fragment count and correct line 5 (S). Remove the exact duplicates and contained parents (S–M). Group editions under one passage (M).

### 6. Major: Greek and Latin medieval commentary is nearly absent, and there is no Syriac
**Evidence (fact).** Medieval work is 3% or less of passages in 63 of 73 books. The exceptions are mostly Genesis (23%), Mark (19%) and Matthew (13%). Theophylact has 18 fragments. No Syriac author is published. Nothing is published from Nicholas of Lyra, Hugh of St Cher, Denis the Carthusian, the Glossa Ordinaria, Rupert's biblical works, Albert or Bonaventure's commentaries.
**Consequence.** The chain jumps from the Fathers to 1600.
**Fix.** Ranks 3, 5, 11 and 15 below.

### 7. Major: Lapide on 1 Peter cannot be used by verse
**Evidence (fact).** `passage.cornelius-a-lapide.commentarius-in-primam-sancti-petri-epistolam.lapide-org-claude.chapter-1-exposition` is 37,545 words on a whole chapter. Chapter 3 is 37,981. Across the collection, 763 fragments have 5,000 words or more and 71 have 10,000 or more. Gregory of Nyssa's entire *De hominis opificio* (36,450 words) hangs on Genesis 1:26-27.
**Consequence.** Clicking one verse returns a small book.
**Fix.** Split Lapide on 1 Peter by verse, as his other books already are (S–M). Then split everything over 5,000 words where the source has sections (M).

### 8. Major: Lapide is undated, so half the collection is outside the chronology
**Evidence (fact).** 50,450 fragments (53.5%) have no date; 45,907 of them are Lapide's. First-edition years for his volumes are known in the literature.
**Fix.** Record a sourced first-edition year for each Lapide work and show it as "first printed". Size S.

### 9. Minor to major: verse reach is broad rather than exact
**Evidence (fact).** Only 26,069 verses (73%) have a comment on a range of five verses or fewer. The rest are reached only through wide ranges. Weakest: 1 Paralipomenon 181 of 940, Job 202 of 1,070, 2 Paralipomenon 195 of 822, 1 Esdras 96 of 280, 2 Esdras 143 of 404. Attention is also very uneven: Genesis 1:26 has 162 passages against a Genesis median of 9.
**Fix.** Label comments that cover a wide range as such, and sort exact matches first (S). Haydock supplies verse-level notes where they are missing.

### 10. Minor: leads include works already shown
**Evidence.** 7,360 lead rows name 343 distinct works. By a name-matching estimate about a quarter name a work shown in the same chapter, such as Theodoret on the Psalms (126 chapters) and the Enarrationes (76). The page admits this (`src/web/browser/catena/catena.js:1152-1158`) under a heading that says "the acquisition list" (`:1150`).
**Fix.** Subtract works with a fragment in that chapter when building the list. Size S.

### 11. Minor: author names are split
**Evidence (fact).** "Bede" and "Bede the Venerable"; three Origen labels; two Athanasius labels. In the leads, "Basil of Caesarea" and "Basil the Great".
**Consequence.** An author filter silently omits part of an author.
**Fix.** Display one name per author id. Size S.

### 12. Minor: some books have much original-language text without English
**Evidence (fact).** Genesis 31%, Exodus 27%, Judges 20%, Deuteronomy 18%, 2 Thessalonians 15%. The main works are Haimo on Genesis (795 passages), Augustine's Locutiones (677) and Quaestiones in Heptateuchum (646), Angelomus (341) and Alcuin (252).
**Fix.** Give a "Latin only" label in the count. Look for English for the Quaestiones first. Size M.

## Named commentaries: held or not

| Work | Status | Source if missing |
|---|---|---|
| Catena Aurea, Matthew and Mark | Complete | |
| Catena Aurea, Luke and John | Held, almost unpublished | Cleaner HTML: https://isidore.co/aquinas/CALuke.htm (1.6 MB) and https://isidore.co/aquinas/CAJohn.htm (1.77 MB, Latin and English). Newman's Oxford text is PD; the prooemium and bracketed parts of John are by Joseph Kenny, a modern translator, so leave them out unless cleared |
| Aquinas on Matthew, John, Romans to Hebrews, Job, Psalms, Isaiah | Almost nothing except Colossians | No clearly PD English found. Latin of Paul is held (Dessain 1857) |
| Bede | Mark, Catholic Epistles, Genesis strong. No work record for Samuel, Ezra–Nehemiah, Tobias, Proverbs, Song, Habacuc | HCF Writings-Database, below |
| Gregory, Moralia | Held, 4 fragments | |
| Gregory on Ezekiel | 1 record, unpublished | HCF, 865 kB AI or uncredited English |
| Gregory on the Gospels | 46 fragments | Latin and Spanish held; HCF English 713 kB |
| Augustine, Enarrationes | Partly published | Sophia Scriptura, 3,260 passages, Latin and CC0 AI English |
| Augustine, 1 John and John | Well held | |
| Chrysostom, NT homilies | Effectively complete | |
| Theophylact | 18 fragments | HCF, every NT book except the Apocalypse |
| Oecumenius | Held Greek, blocked by standing | HCF English by John Litteral |
| Andrew of Caesarea | Record only | HCF English from Schmid 1955, released to the public domain 2026-12-02 (it rests on a 1955 critical text, so review that). The FOTC 123 translation is in copyright |
| Haydock | Held OCR, unpublished, no standing row | Clean 1859 text: https://johnblood.gitlab.io/haydock/ (EPUB 7.3 MB). The transcriber expanded abbreviations and names, so disclose that |
| Bellarmine on the Psalms | Partly published | |
| Ephrem | Exegesis absent | Sophia: Genesis 49, Exodus 28, Diatessaron 139, Paul about 100 passages |
| Aphrahat | Absent, no standing row | Sophia: 447 passages |
| Origen | Psalms, Matthew, Romans, Song, Jeremiah, Numbers, Joshua, John and others held | Sophia: homilies on Genesis and on Exodus (80), other fragments |
| Hilary on Matthew and Psalms | Well held | |
| Cassiodorus on the Psalms | 21 fragments on 3 psalms | No open full text verified |
| Rupert of Deutz | Liturgical work only | Not verified |
| Bernard on the Song | Record only | Eales translation, archive.org `LifeWorksOfSBernardClairvauxV4` (2.1 MB text, PD mark) |
| Nicholas of Lyra, Glossa Ordinaria, Hugh of St Cher | Absent | No openly licensed text found. Gloss-e states no open licence that I could find |
| Denis the Carthusian | Absent | Opera omnia 1896– scans on archive.org; Latin, needs OCR work |

**Not named in the brief, but worth having.** John MacEvilly, Archbishop of Tuam (d. 1902), wrote an original English commentary on the whole New Testament except the Apocalypse. The Internet Archive marks the scans "not in copyright". MacEvilly does not appear in any of the project's 73 queues.

## The HCF Writings-Database: valuable, but screen each file

Source: https://github.com/HistoricalChristianFaith/Writings-Database. The project already uses it for Bede on Genesis and for Ambrose. I read its file list and sampled headers.

- The README says every work is in the public domain. The repository has no licence file that GitHub recognises.
- **That claim fails for at least one file.** Theophylact on Matthew is headed "Please buy the printed copy" from Chrysostom Press. Do not use it.
- Aquinas on Job credits Brian Mulladay. The other Aquinas files were imported from aquinas.cc. Bernard on the Song is credited only to clerus.org. Treat all of these as not cleared.
- Theophylact on the other books was committed as "translate theophylact of ohrid" with no translator, model or source text named. Ask or establish provenance before display.
- Bede's files say they are translated from Migne; the README says ChatGPT did this. The project already has a label for that.
- "Codex Veronensis, Commentary on Job" (106,000 words) looks Arian from its preface. Do not use it to fill Job.
- Gregory on 1 Kings (1,561 kB) has disputed authorship. That is from general knowledge; I did not check it here.

## Top 15 acquisitions, by reader value for the effort

Fragment counts are my estimates unless a source count is given. "Held" means on disk now.

| # | Work | Why | Source and format | Size | Expected fragments | Effort |
|--:|---|---|---|---|--:|---|
| 1 | Gregory, Moralia on Job | Repairs the weakest book, in human English | Held. Bliss, Oxford 1844–50, PD | 4.5 MB | 1,300–1,800 | L |
| 2 | Haydock, whole Bible | Verse notes on every book, human English, citing the Fathers | johnblood HTML by chapter, notes marked "Ver. N." 1859 ed.; Haydock died 1849 | 7.3 MB EPUB | 25,000–35,000 | M, plus a standing decision |
| 3 | Bede on Samuel, Ezra–Nehemiah, Tobias, Proverbs, Song, Habacuc; Rabanus on Wisdom and 1–2 Machabees | Breaks the Lapide monopoly where it is worst | HCF HTML; Bede by ChatGPT from Migne, Rabanus by John Litteral | 2.1 MB + 1.0 MB | 2,000–3,000 | M |
| 4 | Catena Aurea on John and Luke | Completes the four Gospels | Held OCR, or cleaner isidore.co HTML | 3.9 MB | 250–300 | M |
| 5 | Theophylact on the NT, without Matthew | One Greek medieval voice through 25 books; already eligible | HCF HTML by chapter | 4.5 MB | 3,000–4,000 | M, after provenance |
| 6 | Augustine, Enarrationes, complete | The central psalm commentary | Sophia Markdown, Latin and CC0 AI English; NPNF English held | 3,260 passages | up to 6,500 | M |
| 7 | Bellarmine, remaining 86 psalms | Human English, already begun | Held, O'Sullivan 1866 | 2.2 MB in all | about 1,400 | S–M |
| 8 | MacEvilly on the NT except the Apocalypse | Human English, verse by verse | archive.org text: `anexpositionofth01maceuoft`, `…02…`, `gospelanalysis00maceuoft`, `ofgospexposition00macerich`, `expositionofgosp00maceuoft`, `expositionofacts00maceuoft`; HTML at ecatholic2000.com | about 9.9 MB OCR | about 7,000 | M–L, plus standing |
| 9 | Mossman's human English of Lapide | Human text beside existing AI text on the Gospels, 1 Corinthians and 1–3 John | Held OCR, Grant 1908 | about 8 MB | about 5,000 | L |
| 10 | Cyril of Alexandria: Psalms, Luke, Glaphyra, De adoratione, NT fragments | A major Greek exegete, thin outside John and the Prophets | Sophia, CC0 English | about 2,250 passages | 4,500 | M |
| 11 | Ephrem, then Aphrahat | First Syriac voices | Sophia, CC0 English; Ephrem from older Latin versions, and the Pauline set is of doubtful authorship | about 320 + 447 passages | 1,500 | S for Ephrem; Aphrahat needs standing |
| 12 | Apocalypse set: Andrew, Bede (Marshall), Oecumenius, Berengaudus | The book is 71% Lapide | HCF English; Marshall is held | 325, 334, 585 and 715 kB | 600–900 | M, plus standing for three |
| 13 | Origen on Genesis and Exodus, Jerome's Commentarioli, Didymus on Proverbs, Augustine on Romans and the Gospel questions | Fills named patristic gaps | Sophia, CC0 English | about 550 passages | 1,100 | S–M |
| 14 | Bernard on the Song (Eales); Gregory on Ezekiel and the Gospels | Classic spiritual exegesis | archive.org 2.1 MB PD; HCF 865 and 713 kB | 3.7 MB | 600–900 | M |
| 15 | Piconio on Paul and Maldonatus on Matthew, both human English 1888–90 | Good Catholic literal exegesis | archive.org: `anexpositionofth01apicuoft`, `…02apicouoft`; `acommentarygospe01malduoft`, `…02…`. All marked not in copyright | about 1.5 + 2.6 MB | about 3,000 | M, plus standing |

After these, Denis the Carthusian or Nicholas of Lyra would give a complete medieval commentary on the whole Bible. Either is a long Latin OCR project (XL) and should not come first.

**Standing decisions needed from the owner:** Haydock, MacEvilly, Piconio, Maldonatus, Andrew of Caesarea, Oecumenius, Arethas, Aphrahat, Berengaudus. The existing register gives none of them a row, so nothing of theirs can be displayed.

## What is good and must be kept

- Every verse except 72 has something, and all 73 books had a dated catalogue search.
- The register's arithmetic is exact in every book.
- The Psalms: 38 authors, median 29 passages a verse, no single-author verse. This is the model.
- Strong author ranges in Matthew, John, Genesis, Luke, Isaiah, Romans and 1 Corinthians.
- Originals stand beside translations with stable ids, which made this audit possible.
- Complete or near-complete: Chrysostom on the NT, Jerome on the Prophets and Matthew, Theodoret, Cyril on Isaiah, the Minor Prophets and John, Hilary, Augustine on John and 1 John, Ambrosiaster.
- The rule that an author needs a reviewed standing before display, and that leads are kept apart from held texts.

## Checked and not checked

**Checked:** all 73 published book files; all text packs for size and duplication; the held-text directories for the named authors; Sophia's work list and licence; archive.org rights marks and text sizes; the HCF file list and sampled headers; that the johnblood, isidore.co, ecatholic2000 and GitHub addresses opened. For archive.org I read item metadata, not the texts.

**Not checked:**
- Whether texts are accurate or linked to the right verse.
- How the page labels AI translation.
- Whether the 1961 Savage translation of Ambrose, which is displayed, is clear of US copyright renewal. This deserves a check by the rights lane.
- The real segmentation effort for any source. Efforts are judgements.
- Whether every HCF file's "public domain" label is true. I sampled about 30 of several hundred.
- Full-text sources for Cassiodorus, Rupert, Lyra and the Glossa in Migne scans.
- `tools/tpt commentary-work-index queue --book Job` gave no output in 170 seconds on the loaded host, so I read the files directly.

**Estimates, not measurements:** the lead-overlap figure, expected fragment counts, and near-duplicate totals (which depend on the 60% threshold).

## Appendix: the 73 books

"≤5v" is the number of verses with a comment on a range of five verses or fewer. "Distinct" is distinct passages.
"None" under English means original language only. No book has any Syriac author.

| Book | Verses | ≤5v | Fragments | Distinct | Authors | Median/verse | English: human/AI/none % | Era: ante/post/med/mod % | Greek/Latin % | Largest author % | Single-author verses |
|---|--:|--:|--:|--:|--:|--:|---|---|---|---|--:|
| Genesis | 1530 | 1320 | 12106 | 5110 | 36 | 9.0 | 14/52/31 | 2/52/23/23 | 11/89 | Cornelius a Lapide 21 | 80 |
| Exodus | 1211 | 910 | 3903 | 1664 | 28 | 6 | 8/64/27 | 2/38/7/53 | 12/88 | Cornelius a Lapide 50 | 224 |
| Leviticus | 858 | 645 | 2844 | 1138 | 19 | 7.0 | 4/82/14 | 10/22/1/67 | 17/83 | Cornelius a Lapide 65 | 0 |
| Numbers | 1288 | 739 | 3322 | 1338 | 25 | 5.0 | 5/81/14 | 12/21/1/66 | 18/82 | Cornelius a Lapide 62 | 365 |
| Deuteronomy | 959 | 619 | 2100 | 870 | 24 | 7 | 10/73/18 | 3/34/1/61 | 13/87 | Cornelius a Lapide 56 | 470 |
| Joshua | 658 | 373 | 1116 | 604 | 19 | 9.0 | 6/81/14 | 20/20/2/58 | 26/74 | Cornelius a Lapide 53 | 143 |
| Judges | 618 | 374 | 974 | 577 | 12 | 6.0 | 9/71/20 | 7/27/1/65 | 13/87 | Cornelius a Lapide 56 | 278 |
| Ruth | 85 | 51 | 122 | 67 | 7 | 4 | 9/79/12 | 0/21/1/78 | 7/93 | Cornelius a Lapide 72 | 2 |
| 1 Samuel | 811 | 518 | 1348 | 702 | 20 | 3 | 10/88/2 | 5/19/0/75 | 20/80 | Cornelius a Lapide 67 | 221 |
| 2 Samuel | 695 | 320 | 937 | 456 | 14 | 2 | 11/86/3 | 1/29/1/69 | 14/86 | Cornelius a Lapide 60 | 160 |
| 1 Kings | 817 | 443 | 1244 | 600 | 16 | 2 | 13/83/4 | 1/24/1/74 | 15/85 | Cornelius a Lapide 66 | 218 |
| 2 Kings | 719 | 337 | 846 | 449 | 11 | 2 | 12/82/5 | 0/22/1/77 | 13/87 | Cornelius a Lapide 67 | 247 |
| 1 Chronicles | 940 | 181 | 428 | 228 | 11 | 3.0 | 14/84/3 | 0/6/2/92 | 4/96 | Cornelius a Lapide 79 | 274 |
| 2 Chronicles | 822 | 195 | 468 | 247 | 9 | 2.0 | 7/89/4 | 0/11/1/88 | 7/93 | Cornelius a Lapide 81 | 140 |
| Ezra | 280 | 96 | 220 | 113 | 4 | 2.0 | 6/93/1 | 0/1/1/98 | 0/100 | Cornelius a Lapide 93 | 270 |
| Nehemiah | 404 | 143 | 304 | 155 | 4 | 2.0 | 4/96/0 | 1/1/0/99 | 1/99 | Cornelius a Lapide 95 | 394 |
| Tobit | 298 | 150 | 335 | 171 | 4 | 3.0 | 4/96/0 | 0/6/0/94 | 0/100 | Cornelius a Lapide 90 | 213 |
| Judith | 346 | 166 | 339 | 173 | 4 | 2.5 | 4/96/0 | 0/1/0/99 | 0/100 | Cornelius a Lapide 95 | 308 |
| Esther | 275 | 146 | 332 | 176 | 5 | 3 | 3/88/9 | 0/1/9/90 | 0/100 | Cornelius a Lapide 87 | 126 |
| Job | 1070 | 202 | 501 | 239 | 20 | 1.0 | 26/70/4 | 23/54/4/18 | 27/73 | Ambrose of Milan 26 | 638 |
| Psalms | 2527 | 1583 | 6153 | 3267 | 38 | 29 | 27/65/8 | 13/69/2/17 | 48/52 | Augustine of Hippo 12 | 0 |
| Proverbs | 915 | 907 | 2110 | 1042 | 21 | 5 | 5/94/1 | 10/8/1/82 | 11/89 | Cornelius a Lapide 81 | 185 |
| Ecclesiastes | 222 | 222 | 616 | 302 | 15 | 5.0 | 8/91/1 | 6/17/1/77 | 10/90 | Cornelius a Lapide 73 | 0 |
| Song of Songs | 116 | 116 | 824 | 420 | 14 | 12.0 | 11/88/1 | 40/23/2/35 | 54/46 | Origen 39 | 0 |
| Wisdom | 439 | 409 | 842 | 457 | 13 | 3 | 8/90/1 | 1/8/1/91 | 1/99 | Cornelius a Lapide 84 | 380 |
| Sirach | 1592 | 1516 | 2483 | 1428 | 15 | 14.0 | 4/95/1 | 0/3/1/96 | 0/100 | Cornelius a Lapide 93 | 1485 |
| Isaiah | 1292 | 1268 | 6242 | 3007 | 30 | 20.0 | 5/93/1 | 2/55/1/42 | 33/67 | Cornelius a Lapide 39 | 0 |
| Jeremiah | 1363 | 1194 | 3947 | 1957 | 20 | 12 | 5/95/0 | 8/39/0/52 | 26/74 | Cornelius a Lapide 48 | 5 |
| Lamentations | 154 | 146 | 400 | 201 | 7 | 6.0 | 3/97/0 | 0/21/1/77 | 20/80 | Cornelius a Lapide 76 | 22 |
| Baruch | 213 | 162 | 359 | 187 | 7 | 5 | 4/95/1 | 1/21/1/78 | 21/79 | Cornelius a Lapide 74 | 74 |
| Ezekiel | 1272 | 1182 | 3908 | 1981 | 15 | 11.0 | 5/94/0 | 5/37/0/58 | 24/76 | Cornelius a Lapide 53 | 0 |
| Daniel | 531 | 462 | 1841 | 956 | 17 | 13 | 9/91/1 | 12/46/1/42 | 32/68 | Cornelius a Lapide 34 | 0 |
| Hosea | 198 | 198 | 1194 | 536 | 14 | 8.0 | 7/92/1 | 2/59/1/38 | 38/62 | Cornelius a Lapide 32 | 0 |
| Joel | 73 | 73 | 324 | 150 | 11 | 7 | 7/93/0 | 1/59/0/40 | 37/63 | Cornelius a Lapide 36 | 0 |
| Amos | 147 | 147 | 725 | 263 | 13 | 7 | 11/89/0 | 1/70/0/29 | 46/54 | Cyril of Alexandria 26 | 0 |
| Obadiah | 21 | 21 | 129 | 60 | 9 | 7 | 5/93/2 | 2/55/2/42 | 35/65 | Cornelius a Lapide 38 | 0 |
| Jonah | 48 | 48 | 345 | 135 | 12 | 8.5 | 13/86/1 | 2/66/1/31 | 32/68 | Jerome 30 | 0 |
| Micah | 104 | 104 | 602 | 279 | 14 | 8.0 | 15/84/1 | 2/54/0/44 | 41/59 | Cornelius a Lapide 31 | 0 |
| Nahum | 47 | 47 | 299 | 128 | 9 | 7 | 10/90/0 | 0/64/0/36 | 42/58 | Cornelius a Lapide 27 | 0 |
| Habakkuk | 56 | 56 | 372 | 182 | 12 | 8.0 | 16/81/2 | 1/55/2/42 | 36/64 | Cornelius a Lapide 30 | 0 |
| Zephaniah | 53 | 53 | 299 | 143 | 10 | 7 | 6/93/1 | 2/55/0/43 | 41/59 | Cornelius a Lapide 38 | 0 |
| Haggai | 38 | 38 | 176 | 80 | 8 | 7.0 | 9/91/0 | 0/55/0/45 | 30/70 | Cornelius a Lapide 42 | 0 |
| Zechariah | 211 | 209 | 1070 | 521 | 16 | 8 | 13/87/0 | 3/49/0/48 | 33/67 | Cornelius a Lapide 36 | 0 |
| Malachi | 55 | 55 | 394 | 187 | 17 | 8 | 14/84/2 | 5/56/1/38 | 42/58 | Cornelius a Lapide 31 | 0 |
| 1 Maccabees | 929 | 447 | 887 | 460 | 5 | 2 | 9/91/0 | 0/1/0/98 | 0/100 | Cornelius a Lapide 91 | 837 |
| 2 Maccabees | 558 | 305 | 625 | 334 | 8 | 2.0 | 14/86/0 | 1/8/0/92 | 1/99 | Cornelius a Lapide 81 | 461 |
| Matthew | 1070 | 1060 | 5706 | 2882 | 38 | 16.0 | 22/74/4 | 15/34/13/38 | 24/76 | Cornelius a Lapide 34 | 0 |
| Mark | 677 | 404 | 1181 | 585 | 24 | 5 | 28/71/1 | 2/43/19/36 | 9/91 | Cornelius a Lapide 33 | 0 |
| Luke | 1151 | 904 | 3802 | 1878 | 35 | 6 | 29/62/7 | 9/52/6/33 | 34/66 | Cornelius a Lapide 30 | 3 |
| John | 879 | 838 | 4046 | 1993 | 38 | 27 | 11/84/4 | 13/41/3/43 | 31/69 | Cornelius a Lapide 40 | 0 |
| Acts | 1004 | 837 | 2168 | 1089 | 28 | 7.0 | 6/91/3 | 1/17/2/81 | 11/89 | Cornelius a Lapide 79 | 1 |
| Romans | 433 | 433 | 2761 | 1376 | 27 | 13 | 12/84/3 | 14/56/2/28 | 34/66 | Cornelius a Lapide 24 | 0 |
| 1 Corinthians | 437 | 437 | 2604 | 1252 | 29 | 9 | 13/83/3 | 3/62/2/33 | 25/75 | Cornelius a Lapide 29 | 0 |
| 2 Corinthians | 255 | 255 | 1518 | 712 | 20 | 9 | 11/86/3 | 1/60/2/37 | 21/79 | Cornelius a Lapide 35 | 0 |
| Galatians | 149 | 149 | 1500 | 709 | 19 | 13 | 7/81/12 | 1/75/2/22 | 15/85 | Cornelius a Lapide 21 | 0 |
| Ephesians | 155 | 155 | 1551 | 633 | 21 | 10 | 10/71/2 | 1/72/1/26 | 15/85 | Cornelius a Lapide 24 | 0 |
| Philippians | 104 | 104 | 673 | 321 | 19 | 8.0 | 15/78/7 | 1/60/3/36 | 19/81 | Cornelius a Lapide 33 | 0 |
| Colossians | 95 | 95 | 609 | 282 | 21 | 8 | 22/76/2 | 2/57/8/33 | 29/71 | Cornelius a Lapide 31 | 0 |
| 1 Thessalonians | 89 | 88 | 399 | 199 | 15 | 8 | 18/74/8 | 1/54/3/42 | 33/67 | Cornelius a Lapide 41 | 0 |
| 2 Thessalonians | 47 | 47 | 248 | 131 | 14 | 8 | 11/74/15 | 3/44/11/42 | 24/76 | Cornelius a Lapide 37 | 0 |
| 1 Timothy | 113 | 113 | 709 | 314 | 19 | 8 | 16/80/3 | 1/59/2/38 | 29/71 | Cornelius a Lapide 35 | 0 |
| 2 Timothy | 83 | 83 | 425 | 199 | 16 | 7 | 13/82/4 | 1/55/3/41 | 28/72 | Cornelius a Lapide 39 | 0 |
| Titus | 46 | 46 | 251 | 110 | 10 | 7.0 | 8/89/2 | 0/59/2/39 | 14/86 | Cornelius a Lapide 37 | 0 |
| Philemon | 25 | 25 | 164 | 73 | 7 | 7 | 5/92/3 | 0/73/3/25 | 32/68 | Theodoret of Cyrus 26 | 0 |
| Hebrews | 303 | 297 | 1203 | 559 | 24 | 4 | 20/76/4 | 2/35/3/60 | 31/69 | Cornelius a Lapide 53 | 0 |
| James | 108 | 108 | 362 | 279 | 15 | 5.0 | 9/85/6 | 0/55/2/43 | 6/94 | Cornelius a Lapide 41 | 0 |
| 1 Peter | 105 | 88 | 335 | 225 | 18 | 5 | 13/73/13 | 3/84/4/9 | 14/86 | Bede the Venerable 59 | 1 |
| 2 Peter | 61 | 61 | 282 | 176 | 9 | 6 | 4/88/9 | 1/53/3/44 | 1/99 | Bede the Venerable 43 | 0 |
| 1 John | 105 | 105 | 599 | 380 | 15 | 7 | 14/82/4 | 1/60/1/38 | 10/90 | Bede the Venerable 42 | 0 |
| 2 John | 13 | 13 | 74 | 38 | 6 | 7 | 47/47/5 | 3/34/0/63 | 8/92 | Cornelius a Lapide 55 | 1 |
| 3 John | 14 | 14 | 84 | 39 | 5 | 6.0 | 46/49/5 | 0/41/0/59 | 3/97 | Cornelius a Lapide 51 | 0 |
| Jude | 25 | 25 | 140 | 77 | 9 | 6 | 16/78/6 | 1/48/1/49 | 6/94 | Bede the Venerable 36 | 0 |
| Revelation | 405 | 389 | 1079 | 564 | 17 | 8 | 12/85/2 | 15/6/1/77 | 1/99 | Cornelius a Lapide 71 | 182 |
