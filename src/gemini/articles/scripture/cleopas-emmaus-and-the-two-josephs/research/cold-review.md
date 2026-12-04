# Blind-Reader Cold Review and Remediation Log

**Document:** `articles/scripture/cleopas-emmaus-and-the-two-josephs`  
**Date:** 2026-12-03  
**Outcome of Initial Cold Review:** Revise (5 blocking findings, 9 advisories)  
**Remediation Status:** All 5 blocking findings (`BLK-001`--`BLK-005`) and all 9 advisories (`ADV-001`--`ADV-009`) resolved and re-verified against primary witnesses, preflight gates, pinned web-edition rendering, and rebuilt print PDF pages.

## Blocking Findings Remediated

### `BLK-001` — Collected-Works Attribution in *Nicene and Post-Nicene Fathers*, Second Series, Vol. 13
- **Finding:** Stopford's *Nisibene Hymns* selection in *Nicene and Post-Nicene Fathers*, Second Series, Vol. 13 omits Hymns XLIII--LI; the passage on Moses carrying Joseph's bones forty years through the wilderness belongs to **Aphrahat the Persian Sage, *Demonstration VIII: Of the Resurrection of the Dead*, §8** (translated by John Gwynn in the same volume).
- **Remediation:** Verified both texts directly in `src/sources/works/nicene-and-post-nicene-fathers/series-2-volume-13/`. Re-attributed the Joseph-bones passage accurately to **Aphrahat, *Demonstration VIII*, §8** (John Gwynn translation) in `sections/04-joseph-of-egypt-type-of-christ.tex` and added the verified genuine **St. Ephrem the Syrian** passage from ***Hymns on the Nativity*, Hymn III** (J. B. Morris translation, revised by John Gwynn) contrasting Joseph's emptied barns with the "One true Sheaf" who broke the New Bread of Heaven. Synchronized `sections/04`, `80`, `90`, `95`, `research/scope.md`, `research/source-audit.md`, and `research/source-bindings.toml`.

### `BLK-002` — Verbatim Challoner Douay--Rheims Quotations
- **Finding:** Four English Scripture quotations diverged slightly from the tracked Challoner Douay--Rheims verse text (Gen 45:1, Acts 7:13, Gen 50:20, and 1 Cor 10:17).
- **Remediation:** Verified every verse directly against `src/sources/works/english-college-of-douay/douay-rheims-bible/editions/challoner-gutenberg-1581/` and restored verbatim Challoner readings:
  - **1 Cor 10:17** (`sections/02`): `"For we, being many, are one bread, one body"` (restoring Challoner's commas).
  - **Acts 7:13** (`sections/06`): `"And at the second time, Joseph was known by his brethren: and his kindred was made known to Pharao"` (distinguishing literal Greek gloss inline).
  - **Gen 50:20** (`sections/06` and `sections/80` Table A.3): full verbatim clause `"You thought evil against me: but God turned it into good, that he might exalt me, as at present you see, and might save many people."`
  - **Gen 45:1** (`sections/06`): `"and no stranger be present at their knowing one another"` (citing Vulgate *agnitioni mutuae* parenthetically).

### `BLK-003` — St. Augustine Sermon Locus (`sections/01`)
- **Finding:** Both `"O discipuli, sperabatis; ergo jam non speratis? Ecce Christus vivit, et spes mortua est in vobis!"` and `"Ambulabant mortui cum vivente, ambulabant mortui cum ipsa vita"` belong to St. Augustine's ***Sermon 235*, §§2--3** (*Patrologia Latina* 38, cols. 1118--1119), not *Sermon 234*, §2.
- **Remediation:** Verified both sermons directly in the tracked Migne *Patrologia Latina* 38 witness; corrected body text and Endnote 9 in `sections/01-strangers-on-the-emmaus-road.tex` to cite *Sermon 235*, §§2--3 accurately (retaining verified *Sermon 234*, §2 citations at `01:20` and `02:44`).

### `BLK-004` — Closing Rhetoric, Defensive Meta-Narration, and Recycled Quote (`sections/06` and `07`)
- **Finding:** `sections/06` included a self-conscious methodology sentence after the negative patristic finding; `sections/07` contained staged skepticism, compliance narration, and recycled Augustine *Sermon 235* §3 and "unnamed seat" motifs from Section 2.
- **Remediation:** Tightened `sections/06` to move directly from the plain negative finding into the typological reading. Rewrote `sections/07-holding-history-and-wonder-together.tex` completely without compliance narration or recycled images, uniting St. Ephrem's "One true Sheaf," the Sunday Liturgy of Word and Altar, and a fresh, previously unquoted Eastertide charge from **St. Augustine, *Sermon 235*, §3** (*Patrologia Latina* 38, col. 1119: *"Hold the guest, if you wish to recognize the Saviour..."*).

### `BLK-005` — Complete Source Bindings, Liturgical Witness for Psalm 104:21, and Research Records
- **Finding:** Several cited biblical books/loci (`1 Cor 10:17`, `2 Pet 1:1`, and secondary loci in Matthew, Luke, John, and Acts) and the liturgical witness for Psalm 104:21 on St. Joseph needed explicit bindings, and `research/scope.md` and `research/cold-review.md` needed full alignment.
- **Remediation:**
  - Added 6 new bindings in `research/source-bindings.toml` (53 total): Challoner Douay--Rheims and Clementine Vulgate `1 Corinthians` (`1Cor.10.17`) and `2 Peter` (`2Pet.1.1`), Robinson--Pierpont `2 Peter` (`2 Pet 1:1`, *Symeōn Petros*), and the tracked **1888 Pustet *Breviarium Romanum* (*Pars Hiemalis*)** witnessing the Vespers versicle on the Feast of St. Joseph (19 March: *Constituit eum dominum domus suae*).
  - Completed all cited loci across Genesis, Matthew, Luke, John, Acts, and Bede (`Book II`, `Lc.6.15`).
  - Synchronized `sections/05`, `sections/90`, `sections/95`, `research/scope.md`, and `research/source-audit.md`, and recorded this log in `research/cold-review.md`.

## Advisories Remediated (`ADV-001`--`ADV-009`)

- **`ADV-001` (Appendix A table gutters):** Set `\setlength{\tabcolsep}{6pt}` locally around Tables A.2--A.4 in `sections/80-lexicon-and-witness-register.tex` and trimmed verbose table cells so column gutters stay clean and uncrowded with zero overfull boxes.
- **`ADV-002` (Pipeline terminology and raw tags):** Removed raw repository tags (`v1.2`, `v6.12`) and digitization/pipeline wording (`digitized`, bare `transcription`) across `sections/80`, `90`, and `95`; described MorphGNT plainly and named First1KGreek and Wikisource cleanly for Creative Commons Attribution-ShareAlike 4.0 attribution.
- **`ADV-003` (House voice and audit vocabulary):** Removed self-narrating transitions (`02`, `03`, `06`), eliminated audit jargon (`Evidentiary Register`, `five evidentiary strata`, `Principal Witnesses`, `The historical footing is therefore clear`, triple `convergence`, `literal English glosses`), and fixed the back-to-back `holds` repetition in `01`.
- **`ADV-004` (Latin completeness and Hegesippus title):** Restored `principaliumque thesaurorum suorum custodem elegit` in the Latin *Quemadmodum Deus* note (`05`), distinguished Jerome's "five volumes" (*De viris illustribus* ch. 22) from Eusebius's Greek title *Hypomnēmata* / *Memoirs* (*Ecclesiastical History* IV.22.1) in `03`, and cut the redundant closing sentence of `03` line 41.
- **`ADV-005` (Verbatim quote de-duplication):** Summarized John 19:25 in `03` opening while reserving the full verbatim quotation for Subsection 3.2; tightened the echoed Luke 24:26 allusion in `06`.
- **`ADV-006` (Liturgical gloss):** Glossed *Missale Romanum* (*Roman Missal*) on first appearance (`02`).
- **`ADV-007` (Orphan-heading protection):** Added `\Needspace{8\baselineskip}` guards ahead of Subsections 2.3 and 5.2 so lead-in lines stay bound to their blockquotes.
- **`ADV-008` (Plate II web description accuracy):** Updated Plate II's web `studybox` (`06`) and `research/artwork-audit.md` to match the rendered illustration accurately (two woven baskets brimming with wheat grain and a tall clay jar holding upright sheaves of wheat).
- **`ADV-009` (Bede witness & Scope deduplication):** Added **St. Bede's** eighth-century witness on Luke 6:15 (*In Lucam* Book II, *Patrologia Latina* 92, col. 400: Cleophas brother of Joseph and father of Symeon) in `03` to bridge St. Jerome and Cornelius a Lapide; combined the two non-ecclesiastical-approbation disclaimers in `90-scope.tex` into a single concise statement.
