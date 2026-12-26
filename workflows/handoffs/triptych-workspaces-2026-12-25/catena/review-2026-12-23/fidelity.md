# Fidelity of what the reader is shown

Lane: fidelity. Read-only review of the published corpus (94,280 fragments, 379 works, 852 editions).
Files here: `sample.csv` (153 fragments, seed 20261223), `lev17-16-ai.png`, `rom9-5.png`, `rom9-5-open.png`, `rom9-5-open.json`.

## Method and limits

- Sample: 153 fragments, stratified by source family and testament, fetched from the same packs the page uses. Weighted by stratum size. Two small strata (113 fragments) were not sampled.
- Confidence intervals: Wilson, on the Kish effective sample size (97). One reader, no second rating. For long fragments I read the opening and the close (about 600 characters), not the whole, so mid-text faults are undercounted.
- Scans cover 93,931 fragments; 349 were not in the scan set.
- "Fact" below means counted or read. "Inference" is marked.
- NOT checked: the Lapide Latin outside those seven books (the scans I had for Leviticus to Joshua were too poor or a different printing); accuracy of the AI translations against their originals, sentence by sentence; Greek against page images; the Savage 1961 non-renewal search; whether the 1891 print that Lapide.org used differs from the 1866 print I compared with.

## Defect rates (sample, weighted to the corpus)

| Measure | Raw | Weighted | 95% CI |
|---|---|---|---|
| Serious text, label or extent defect | 22/153 | 15.7% | 9.8-24.2% |
| Serious or minor | 35/153 | 23.2% | 15.9-32.6% |
| OCR damage, moderate or worse | 12/153 | 8.5% | 4.4-15.7% |
| Slab or whole homily under a passing citation | 6/153 | 3.9% | 1.5-9.8% |
| Broken start or end | 6/153 | 4.8% | 2.0-11.0% |
| Ancient translation called "the author's own" | 5/153 | 2.7% | 0.9-8.1% |
| Linked verse is only a passing citation | 3/153 | 0.9% | 0.2-5.4% |

AI labelling and dates are left out of "serious" because they are counted exactly below. In the sample every fragment did at least cite its linked verse, and author and work were right in all 153. The faults cluster: 13 of the 20 Sophia Greek and Latin originals were serious, against 1 of 37 Lapide fragments (all three languages).

## Findings

### 1. Machine translation is not labelled where the reader looks. BLOCKER
- Fact: 43,914 of 50,836 translations (86.4%) credit an AI. English: 39,966 of 43,748. In 671 of the 1,334 chapters that have English commentary, all of it is AI.
- Fact: the header chip says "English translation" for these and for Savage or Pattison alike (`lev17-16-ai.png`). The voice filter also puts them together. The credit is in the last small line, after the text.
- Fact: a licence paragraph stands above the text. For 26,380 AI fragments it says nothing of AI (Lapide.org: "The publisher releases its HTML, Latin and English translations under CC0"); 1,874 have no licence paragraph.
- The edition records are candid. The page loses it.
- Consequence: a reader can quote a machine rendering as a scholar's.
- Fix (M): emit `translation_method` (`machine`, `human`, `unstated`) from the edition's translators in `scripts/_catena.py`; print "English, machine translation (Claude)" in `languageChip()` (`src/web/browser/catena/catena-model.js:119`); split the voice filter; sort human translations first.

### 2. Some Lapide "Latin" is not Lapide's Latin. BLOCKER for the fragments concerned
- Fact: I compared the held Latin with the OCR of the 1866 Vivès print (archive.org `commentariainscr01lapi`, `commentariainscr13lapi`, `commentariainscr15lapi`). Most fragments match well: median three-word match 0.70-0.76 in Genesis, Exodus, Hosea, Joel, Amos, Daniel and Matthew, the shortfall being mostly OCR noise.
- Fact: a tail does not match. In Genesis and Exodus 19 of 1,495 fragments of 40+ words fall below 0.45, with other scans added. I read two of them beside the print:
  - `passage.cornelius-a-lapide.commentarius-in-exodum.lapide-org-latin.chapter-28-verse-36`: different wording and largely different content.
  - `passage.cornelius-a-lapide.commentarius-in-genesim.lapide-org-latin.chapter-1-verse-5`: same sense, other words ("In voce ... illuminat ... efficeret" for the print's "In verbo ... illustrat ... faceret").
  - Also low, not read in full: Exodus 28:39, 30:25, 30:26, 30:30, 30:32, 30:33; Genesis 2:1, 2:2, `chapter-2-the-tree-of-knowledge`, 50:2; Matthew 3:6.
- Inference: these were composed or back-translated by a model. The edition line says the publisher "made English first, then aligned its Latin markup". A different 1891 text is possible but unlikely; one page image settles it.
- Fact: English stands inside "Latin" text in 188 fragments, mostly headings. Some is body: `...commentarius-in-osee-prophetam.lapide-org-latin.chapter-7-verse-3` opens with English exposition; `...chapter-4-verse-13` changes from Latin to English midway. All are labelled "Latin - the author's own".
- Fact: publisher headings ("Versus 62: ...") open 15,614 Latin fragments as if they were Lapide's words.
- The Genesis edition note claims "zero English-in-Latin splices" and 100% verbatim text. That audit tested the publisher's file, not the print.
- Fix (M): hold the named fragments now; run a print-match check over all 20,129 Lapide Latin fragments and hold those below a set level until read; move publisher headings out of the text.

### 3. Ancient translations are called "the author's own". MAJOR
- Fact: 1,076 Latin fragments of Greek authors: Origen on Romans 186, Canticle 155, Numbers 143, Joshua 119, Matthew series 118, Leviticus 103, Psalms 36-38 69, Judges 41, 1 Kings 18, Isaiah 9, Canticle homilies 2; Didymus on the Catholic Epistles 70; Hesychius on Leviticus 31; Clement's Adumbrationes 12.
- Consequence: Rufinus or Jerome is quoted as Origen's own words, where the freedom of the translation is a known problem.
- Cause: `languages = ["la"]` in those `work.toml` files, read by `voice_of()` (`scripts/_catena.py:693`). Origen on Ezekiel and Luke are done correctly.
- Fix (S): set `languages = ["grc"]` and name the ancient translator in each edition.

### 4. Damaged OCR is published as verified text. MAJOR
- Fact: words outside the corpus vocabulary reach 5% or more in 1,665 of 7,733 Sophia Greek and 887 of 6,593 Sophia Latin fragments. The measure is rough: it flags some clean text and misses some bad text. Those of 30+ words are all marked "verified".
- Worst: Jerome on Jeremiah, CSEL 59 (384 fragments, 12.4% on average); Hesychius, Collectio (9.1%); Hilary on Matthew (7.5%); Didymus on Psalms (6.0%). Jerome on Isaiah, PL 24, is visibly garbled at 4.1%.
- The Jeremiah edition note says "roughly 85-90 percent of Reiter's text is captured". The page does not receive `notes`.
- Residue: "(??)" in 267 fragments; empty "()" where Hebrew or Greek was lost in 298.
- `guidance/catena.md` says raw OCR "remains discovery text".
- Fix (S, then L): emit an edition-level text-quality note and show it above the text; stop using "verified" for uncollated OCR; re-key or replace the four worst editions.

### 5. The date chain leaves out half the corpus and overstates precision. MAJOR
- Fact: 50,450 fragments (53.5%) read "Composition date not established", though many are well dated: all of Lapide, Bellarmine, 1 Clement, Bede on Mark and Luke, Gregory's Gospel homilies, Victorinus.
- Fact: 36,221 headers show one bare year where the record has a range or "circa". `composed_year()` takes the first year by design (`scripts/_catena.py:562`); that is right for sorting, wrong for display.
- Fact: 18 works have dated and undated fragments, so one work appears twice (`rom9-5.png`).
- Fix (M): keep the sort year, and also emit the `composed` string for display ("366-384"); give Lapide first-publication years, labelled as such; date the works in the table below.

### 6. Standing and disputed attribution are not shown. MAJOR
- Fact: `src/sources/inventories/author-standing-v1.toml` holds censures for Origen, Didymus and Theodoret and notes on Eusebius, Severian and Ambrosiaster. No catena source row carries any of it.
- Partial signal: 548 Origen and 292 Athanasius fragments say "under whose name the fragments/expositions are printed". Nothing on the page explains that Ambrosiaster (2,928) is an unknown author. I found no work named as pseudo-Chrysostom in the corpus; I did not test individual homilies for authenticity.
- The same author appears under two or three names (Origen; Bede and Bede the Venerable; Athanasius), which splits lists.
- Fix (M): join the registry to source rows in `scripts/_catena.py`; show one line under the author, with its source link; use one display name per author.

### 7. Fragments cut in mid-sentence. MAJOR
- Fact: 1,642 of 52,196 English and Spanish fragments end without a stop or start in lower case. Some of these are false alarms, for example "(v. 1)" openings in Prosper.
- Concentrated in Sophia English: Cyril on the Minor Prophets (219 of 551 end badly), Origen Selecta in Psalmos (153 of 274), Cyril on Isaiah (137 of 628), Gregory's Life of Moses (49 of 64). Example: `passage.cyril-of-alexandria.commentarius-in-xii-prophetas-minores.2026-sophia-scriptura-claude.12-2-3` ends "I will take you, then," and the rest is in `.12-2-5`.
- Fix (M): join or re-cut at sentence ends for these editions; add a warning to the validator.

### 8. Slabs and over-broad links. MAJOR
- Fact: 1,343 fragments have 4,000+ words. 371 fragments spanning 6+ chapters cause 14,880 of 126,373 placements (11.8%). `...commentarius-in-deuteronomium.lapide-org-claude.synopsis-praeceptorum-caeremonialia` (6,301 words) appears in all 34 chapters.
- Whole homilies stand under one passing citation: `...homilies-on-ephesians.english-npnf13-ccel-web-2026-09-05.homily-20` (9,316 words) under Gen 2:24; `...homilies-on-second-corinthians.migne-pg61-paris-1862.homily-02` under Jonah 3:10. The page has no pointer to the relevant paragraph in the six I checked.
- Fix (M): show book-wide pieces once, as introductions; give secondary extents a paragraph anchor and a "cites this verse" label.

### 9. Sabbatismus Spanish. MAJOR
- Fact: 2,897 fragments credit an organisation, with no named translator. The record says alignment "does not certify the translation's accuracy". At least 12 contain English sentences, e.g. `passage.jerome.commentarii-in-isaiam.2026-sabbatismus-spanish.7-21-8`. Mojibake in 15; literal asterisks in 435.
- Inference: machine translation by way of English. Not proven.
- Fix (S): label "translator and method not stated by the publisher"; hold the 12; clean the residue.

### 10. Duplicates. MINOR
- Fact: 714 groups (1,430 fragments) have identical text under two editions: Savage's Hexameron, Cain and Paradise, Haimo, McGuire's Nabuthae and others. Fix (S): publish one, cite both.

## Dates checked: 29 works or groups

"Agrees" means within the uncertainty of the source.

| Work | Page shows | Source gives | Result | Source |
|---|---|---|---|---|
| Lapide, Pauline Epistles | undated | printed 1614 | missing | A |
| Lapide, Pentateuch | undated | printed 1616 | missing | A |
| Bellarmine, Psalms | undated | Rome 1611 | missing | B |
| 1 Clement | undated | c. 95-96 | missing | C |
| Bede, Luke | undated | 709-716 | missing | D |
| Bede, Mark | undated | after 716 | missing | D |
| Bede, Apocalypse | 710 | 702-709 | later than source | D |
| Gregory, Gospel homilies | undated | 590-591 | missing | E |
| Gregory, Moralia | undated | 578-595 | missing | F |
| Victorinus, Apocalypse | undated | c. 260 | missing | G |
| Augustine, Galatians | undated | 394/5 | missing | H |
| Augustine, City of God | 413 | begun 413, books 20-22 in 426 | first year only | I |
| Augustine, Literal Genesis | 401 | 401-415 | first year only | I |
| Augustine, Harmony | 400 | 400 | agrees | I |
| Jerome, Galatians, Ephesians, Titus, Philemon | 386-387 | 387-388 | agrees | J |
| Jerome, Ecclesiastes | 388 | 389-390 | agrees | J |
| Jerome, Nahum, Micah, Zephaniah, Haggai, Habakkuk | 392 | 391-392 | agrees | J |
| Jerome, Jonah and Obadiah | 396 | 395 | agrees | J |
| Jerome, Hosea, Joel, Amos, Zechariah, Malachi | 406 | 406 | agrees | J |
| Jerome, Daniel | 407 | 408 | agrees | J |
| Jerome, Isaiah | 408 | 408-410 (chs 13-23 c. 398) | agrees | J |
| Jerome, Ezekiel | 410 | 410-415 | first year only | J |
| Jerome, Jeremiah | 414 | 415-420 | first year only | J |
| Basil, Hexaemeron | 370 | 378 | record itself says 370/378 | K |
| Ambrosiaster | 366 | 366-384 | first year only | L |
| Origen, Leviticus | 238 | 238-244 | first year only | M |
| Origen, Matthew | 244 | 246-248 | first year only | N |
| Chrysostom, Matthew and John | 390 | c. 390, c. 389 | agrees | O |
| Chrysostom, Romans | undated | c. 391 | missing | O |

Theodoret: Psalms 436 (source: before 436) and Octateuch 450 (source: c. 452-453) are close (P).

Sources: A catholic.com/encyclopedia/cornelius-cornelii-a-lapide. B library records for the 1611 Rome printing; first edition not confirmed. C newadvent.org/cathen/04012c.htm. D en.wikipedia.org/wiki/List_of_works_by_Bede. E muse.jhu.edu/article/247281 (review of Hurst). F en.wikipedia.org/wiki/Moralia_in_Job. G en.wikipedia.org/wiki/Victorinus_of_Pettau. H muse.jhu.edu/article/53129 (Plumer). I newadvent.org/cathen/02089a.htm. J newadvent.org/cathen/08341a.htm. K en.wikipedia.org/wiki/Hexaemeron_(Basil_of_Caesarea). L orca.cardiff.ac.uk/97767. M en.wikipedia.org/wiki/Homilies_on_Leviticus. N bkv.unifr.ch/en/works/cpg-1450. O newadvent.org/cathen/08452b.htm. P ccel.org/s/schaff/encyc/encyc11/htm/ii.xv.iv.htm. Several are reference works or search extracts, not current monographs; confirm before editing records. Lapide's later volumes (Isaiah, Gospels) were not confirmed.

## Rights checked: 16 editions

The word shown agreed with the artifact record in all 16: Savage 1961; Savage via HCF; McGuire 1927; O'Sullivan's Bellarmine; Lapide Genesis Spanish; Sabbatismus Ephesians and Isaiah; Zacynthius Greek and Houghton's English; Cyril on Isaiah Greek; Origen on John GCS 10; Ambrose on Psalms CSEL 64; Ambrosiaster 2 Corinthians PL 17; Augustine Harmony CSEL 43; Nabuthae ChatGPT; Bede Catholic Epistles ChatGPT. For a seventeenth, Chrysostom on Colossians, I did not find the artifact under the edition.

- "public-domain" is printed without "in the United States", which is what the records claim. MINOR, S.
- `ambrose.apologia-prophetae-david.2026-sophia-scriptura-claude` (81 fragments): the edition line says CC0, the artifact CC BY-SA 4.0. MINOR, S.
- The closing line prints only "licensed"; name the licence there. MINOR, S.

## Keep

- Verse linking: no wrong link in 153.
- The author, work, edition and source chain on every fragment, and the candid edition records.
- The licence paragraph and the source-language pairing.
- "Under whose name ... are printed", and "translator unidentified in this edition".
- Holding out damaged upstream units, as the Isaiah and Deuteronomy records do.
- Clean encoding: no replacement characters or stray URLs, one HTML entity.
- Challoner and most NPNF and human English fragments.

## First three changes

1. Label machine translation in the header and the filter (finding 1).
2. Correct "the author's own": the 1,076 ancient translations, and hold the Lapide Latin that fails a print match (findings 2 and 3).
3. Show date ranges and first-publication years, and put OCR and standing notes above the text (findings 4, 5 and 6).
