# Cold Review and Remediation Ledger

- **Leaf:** `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/seasons/christmas`
- **Review Date:** 2026-12-03
- **Initial Blind-Reader Verdict:** REVISE (7 blocking findings `BLK-001`–`BLK-007`; 5 advisories `ADV-001`–`ADV-005`)
- **Post-Remediation Status:** All 7 blocking findings and all 5 advisories remediated and verified across schema, preflight, web-edition conversion, print build, and full page-level visual inspection.

## Blocking Findings Remediated

- **`BLK-001` (Removal of copyrighted ICEL/CBCEW English liturgical wording):**
  - `sections/10-epiphany-of-the-lord.tex`: Replaced verbatim ICEL Epiphany Day Entrance Antiphon with the Latin incipit (*Ecce advenit Dominator Dominus*) and original-prose explanation.
  - `sections/04-mass-hours-home-and-law.tex`: Replaced verbatim ICEL Nicene Creed clause and Roman Canon *Communicantes* opening with the Latin Creed clause (*Et incarnatus est...*) and plain-prose descriptions; replaced verbatim ICEL 1975 *Liturgy of the Hours* gloss of *Alma Redemptoris Mater* with plain prose.
  - `sections/05-four-masses-of-the-nativity.tex`: Replaced near-verbatim ICEL Christmas Vigil Entrance Antiphon (*Hodie scietis*) with plain-prose summary referencing Exod 16:6–7.
  - `sections/09-days-before-epiphany-and-second-sunday.tex`: Removed quotation marks and rephrased NUALC no. 36 cleanly in original prose.
- **`BLK-002` (Epiphany Vigil Entrance Antiphon correction):**
  - `sections/10-epiphany-of-the-lord.tex`: Replaced the misattributed Second Sunday of Advent Communion text with the true Epiphany Vigil Entrance Antiphon (*Surge, Ierusalem, et circumspice ad orientem*, cf. Bar 5:5: rising to look eastward and behold her children gathered from the rising to the setting sun) and bound Douay-Rheims Baruch 5:5 (`pc-chr-074b`).
- **`BLK-003` (December 29 vestment color rubric correction):**
  - `sections/04-mass-hours-home-and-law.tex`: Removed the erroneous inclusion of St. Thomas Becket (Dec 29) under red vestments and stated explicitly that under GIRM nos. 346a and 355a the Mass remains of the Fifth Day within the Christmas Octave in white vestments even when St. Thomas Becket's Collect is used.
- **`BLK-004` (Replacement of unattributed AI-translated patristic quotations & correction of `pc-chr-089`):**
  - `sections/02-mystery-of-incarnation-and-manifestation.tex` & `sections/03-history-from-rome-to-third-edition.tex`: Replaced both unattributed English renderings of St. Gregory the Great's *Homily 8.1* with the verified public-domain Marquess of Bute (1908, p. 276) translations (`passage.gregory-the-great.homiliae-in-evangelia.1908-bute-winter.christmas-bethlehem` and `christmas-census`), bound as `pc-chr-097b` and `pc-chr-098b` and cited in `sections/99-references.tex`.
  - `sections/02-mystery-of-incarnation-and-manifestation.tex`: Removed the unattributed 66-word block translation of St. Ambrose's *Exposition of Luke* II.41; summarized his CSEL 32.4 pp. 63–64 contrasts cleanly in plain prose and quoted verbatim the verified 1843 Oxford *Catena Aurea* English sentence actually held in `ambrose-on-luke-2-7-2-41` (`pc-chr-089`), updating `research/source-audit.md` and `research/source-bindings.toml` to match.
- **`BLK-005` (Douay-Rheims 1899 Scripture fidelity):**
  - `sections/11-after-epiphany-and-baptism-of-the-lord.tex`: Fixed Luke 5:13 from `"I will. Be thou made clean."` (Matt 8:3) to exact Douay-Rheims Luke 5:13 `"I will. Be thou cleansed."`; restored complete Douay-Rheims Matt 3:15 `"Suffer it to be so now. For so it becometh us to fulfill all justice."`.
  - `sections/05-four-masses-of-the-nativity.tex`: Restored `"he saved us,"` verbatim inside the Douay-Rheims Titus 3:5 quotation.
- **`BLK-006` (Reconciliation of `scope.md`, `source-audit.md`, `source-bindings.toml`, and Cyril Luke 1:2 attribution):**
  - Added the verbatim St. Gregory of Nazianzus *Oration 38*, §1 opening quotation (`"Christ is born, glorify Him..."`) to Chapter 1 (`sections/01-entering-christmas-time.tex`).
  - Corrected St. Cyril of Alexandria's quotation (`"For the Word became capable of being seen..."`) from `Prologue` to `exposition on Luke 1:2` in `sections/06-octave-and-companions-of-christ.tex`, `sections/90-daily-course.tex`, `sections/99-references.tex`, `research/source-audit.md`, and `research/source-bindings.toml` (removing unused `cyril-on-luke-00-intro` binding).
  - Reconciled all chapter assignments, defining passages, and verbatim-vs.-summary claims across `research/scope.md`, `research/source-audit.md`, and `research/source-bindings.toml` (including Augustine *Tractate 2.16* eye-salve of clay and *Tractate 5* on the Baptist; Leo *Sermon 21* `"Christian, acknowledge thy dignity"` in Sec. 2/5 and *Sermons 31 & 36* in Sec. 10; Thérèse Christmas 1886 paraphrased in Sec. 4; 1962 comparison table in Ch. 3; 2026/2027 exemplar in App. C).
- **`BLK-007` (Removal of defensive guardrail leaks and pipeline vocabulary):**
  - `sections/02-mystery-of-incarnation-and-manifestation.tex`: Deleted `"Luke uses different Greek verbs in the two scenes, yet"`.
  - `sections/04-mass-hours-home-and-law.tex`: Deleted `"Every practical claim about obligation and penance depends on the governing body of law, territory, and date."`.
  - `sections/95-about-this-book.tex`: Rewrote lines 19 and 58 in plain book prose without `"verified programmatically"`, `"territorial branch comparisons"`, or `"not held in an unrestricted 2008 altar-Missal exemplar"`.
  - `sections/01-entering-christmas-time.tex`: Removed `"The pages ahead therefore explain the official postconciliar prayers and readings in original prose"` self-narration.

## Advisories Remediated

- **`ADV-001` (Abbreviation expansion & inline Latin translations):** Expanded `BVM` to `Blessed Virgin Mary` and translated *Vultum tuum* ("Thy countenance") in `03`; replaced unexpanded `OT`/`HF` in tables in `90` and `95` with `Ord. Time` and `Holy Family`; expanded `CSEL` on first use in `02`; added inline translations for *Tanto nos, Domine*, *Praesta, misericors Deus*, *Octava Domini*, *Tempus Nativitatis*, *Tempus Epiphaniae*, *Post partum*, *Benedictus*, *Magnificat*, *Te Deum*, *Claritas Dei illuminavit*, *Crudelis Herodes*, and *O sola magnarum urbium*.
- **`ADV-002` (House-voice polish):** Removed coaching imperatives (`03`, `07`, `09`, `11`, `95`), replaced all 5 prose exclamation marks (`09`, `11`) with periods, removed post-quote closing maxim (`08`) and trimmed aphorisms (`07`), removed `this handbook` (`95`), and changed `public domain/historical witness` to `historical edition` (`99`).
- **`ADV-003` (Rubrical precision & home-prayer usability):** Clarified 1962 *Tempus Epiphaniae* ending Jan 13 (`02`); cited Missal Christmas Octave rubrics and Jan 1 in *Gloria* sentence (`04`); cited OLM nn. 14–16 for Christmas Day pastoral rubric (`05`); noted Jan 3 Holy Name displacement when Epiphany falls on Sunday Jan 3 (`09`); noted omission of Creed and choice of First or Second Reading on weekday Feasts of Holy Family (Fri Dec 30) and Baptism (Mon Jan 8/9) (`07`, `11`); added concise notes in Appendix B (`92`) explaining choir-pause asterisks (`*`) and abbreviated Trinitarian collect endings.
- **`ADV-004` (Douay-Rheims punctuation & St. Augustine *Tractate 5*):** Aligned exact Douay-Rheims 1899 punctuation in John 1:14 (`05`), Heb 13:8 (`08`), Mark 6:50 (`11`), and *Nunc dimittis* verse-initial capitalization (`92`), and added a verified verbatim quotation from St. Augustine's *Tractate 5 on John* to Chapter 9 (`09`).
- **`ADV-005` (Web-edition stanza breaks & full visual verification):** Converted stanza breaks inside `massbox` in `92-received-prayers.tex` to clean paragraph breaks (with `before upper={\setlength{\parskip}{0.38em}\setlength{\parindent}{0pt}}` in `format.tex`) so Markdown web editions render separate stanzas cleanly while preserving compact print typography; verified all 43 rendered PDF pages visually after rebuilding.

## Post-Remediation Verification Summary

- **`tools/tpt document-types refresh --check`:** EXIT 0 (`current`).
- **`tools/document-schema check --phase content`:** EXIT 0 (`1 documents, 1 outputs: 0 content schema errors`).
- **`tools/tpt check-generation-metadata`:** EXIT 0 (`1 canonical record(s), 0 inherited record(s)`).
- **`tools/tpt check-web-edition`:** EXIT 0 (`1 eligible, 0 conditional, 0 ineligible`).
- **`tools/web-edition` (pinned Python 3 / `markdown==3.10.3` environment):** EXIT 0 (site-rendered quotation audit passed; Appendix B hymn stanzas render cleanly as separate paragraphs).
- **`tools/check-content-preflight`:** EXIT 0 (`bindings-valid`: 110 bindings, every id registered and fingerprinted; `references-used`: 35 entries, every one used in the body; `house-voice`: 16 reader-facing files, clean; `restricted-not-reproduced`: 110 bound sources, 36 restricted, none reproduced; `identifiers-resolve`: clean; `unquoted-not-quoted`: clean).
- **`tools/print-document build` & LaTeX log audit:** EXIT 0; 43-page PDF (`70 contents lines, 15 bookmarks, every one on its own anchor`), 0 `Overfull \hbox`/`\vbox`, 0 LaTeX warnings; all 43 pages visually inspected via rendered PNGs (clean final page with colophon fitting without orphan overflow).
- **Hygiene scan:** 0 raw UUIDs, 0 machine home paths, and 0 forbidden ICEL/CBCEW strings across the entire leaf.
