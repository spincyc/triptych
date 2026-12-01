# Cold Review Record: *The Seven Sacraments* & *The Seven Sacraments at a Glance*

## 2026-11-28 Cold Review & Remediation

An independent cold review evaluated `src/gemini/theology/sacraments/` and its mechanically derived companion `src/gemini/theology/sacraments-at-a-glance/` against `guidance/editorial.md` and `guidance/theology/sacramental-reference.md`.

### Findings Addressed

1. **Factual, Attribution, and Precision Fixes:**
   - **Aquinas *ST* III, q. 66, a. 6 (`sections/11-baptism.tex`):** Replaced the erroneous claim that Aquinas treated Acts 2:38 ("in the name of Jesus Christ") as never omitting the Triune formula with Aquinas's actual teaching in *ST* III, q. 66, a. 6, corpus and *ad* 1–2 (special primitive apostolic dispensation to make Christ's Name revered, with the Trinity implied in Christ per St. Ambrose; explicit spoken Trinitarian invocation required for validity thereafter).
   - **Eucharistic *species* (`sections/13-eucharist.tex`):** Removed anachronistic `"chemical composition"` from the list of unaltered accidents cited to Aquinas and Trent, retaining their exact metaphysical terms (*species*, color, taste, texture, aroma, weight, nourishing power, dimensive quantity).
   - **Unleavened bread nuance (`sections/13-eucharist.tex`, `fragments/full-matrix.tex`, `summaries/eucharist.tex`):** Qualified the Eastern unleavened-bread reference so it respects particular Eastern liturgical books under CCEO c. 707 §1 rather than implying an exhaustive list.
   - **Schema column alignment (`summaries/anointing.tex`):** Moved the ordinary Latin incipit/descriptive prayer and Eastern prayers into column 3 (`Ordinary order`) and placed the deprecatory-form validity limit and emergency single-anointing rule in column 4 (`Extraordinary case or limit`), without introducing copyrighted ICEL English wording.
   - **Sacramental precision (`summaries/matrimony.tex`):** Replaced Trinitarian verb `co-inhere` with `are inseparably united`.
   - **Bibliography & audit reconciliation (`sections/90-references.tex`, `research/source-audit.md`):** Recorded Pope Melchiades under St. Thomas Aquinas (*ST* III, q. 72, a. 1), added Pope Alexander III's twelfth-century consent teaching, recorded St. Thomas *ST* III, q. 52, a. 7 on unbaptized infants, updated Trent Sess. XXII to `chs. 1–3`, and relocated edition/translation apparatus notes (Oxford 1842 *Catena Aurea* rendering of Bede's *pontificali benedictione*, CCC §§1300/1449 Vatican-web vs. USCCB variants, Vulgate/Greek verse numbering) from body prose into `90-references.tex`.

2. **Pedagogical Flow, De-Duplication, & Whole-Volume Harmonization:**
   - Removed the front-loaded seven-sacrament scholastic Latin triple (`sacramentum tantum / res et sacramentum / res tantum`) from `sections/10-initiation-introduction.tex`, introducing the three levels concretely through Baptism and the Eucharist first and leaving the complete sevenfold comparison to the terminal matrix, lexicon, and summaries.
   - Broke the mechanical 7-for-7 chapter skeleton (eliminating repeated 3-bullet triad dumps, forced `Contingent ends` filler, redundant recap tables in `13-eucharist.tex`, `20-healing-introduction.tex`, `21-penance.tex`, `22-anointing.tex`, `31-orders.tex`, `32-matrimony.tex`, and `40-synthesis.tex`), while preserving every required sacramental distinction from `guidance/theology/sacramental-reference.md`.
   - Gave East–West initiation timing one canonical narrative home in `sections/12-confirmation.tex` (with a concise cross-reference from `10-initiation-introduction.tex` and full 24-Church detail in `14-churches-initiation.tex`), eliminated duplicate Augustine Tr. 120.2 and post-baptismal concupiscence re-expositions, and removed the duplicate Cyril/John II authorship parenthetical from Chapters 12 and 13.
   - Harmonized internal headings to `\paragraph{...}` across all seven sacrament chapters (`11`–`32`), standardized terse Greek versification markers (`Gk`), and expanded opaque standalone abbreviations (`UR`, `LG`, `OE`, `SC`, `GS`, `FC`, `JPII (RP, MD)`, `Sacr. Ordinis`, `Ord. Sac.`, `Pont. Praec.`, `Rom. Cat.`, `Suppl.`) across all seven one-page summaries and `fragments/lexicon.tex` so `sacraments-at-a-glance` stands on its own without a bibliography.

3. **Catholic Voice, Read-Aloud Cadence, & AI-Jargon Removal:**
   - Purged AI/audit phrasing (`sevenfold organism`, `Teleological Architecture`, `Logic of`, `nested realities/layers`, `four ordered horizons`, `theological grammar`, `gloss`, `Architectural Ownership`, `luminous`, `unmistakable`, `converging`, `seamlessly`, `illuminates`, `triptych`).
   - Replaced detached third-person institutional framing (`Catholic theology distinguishes`, `A faithful Catholic account must honor`) and minor defensive edges (`21-penance.tex` Cyprian plague-deacon tangent; `22-anointing.tex` `natural pharmacy` / `magical way`; `30-communion-introduction.tex` `casts no shadow`) with affirmative, tradition-inhabiting Catholic exposition while keeping every defined dogma firm and clear.
   - Broke long, em-dash-crowded sentences across all eleven body chapters for lectern read-aloud clarity and removed internal audit leaks (`AAS` / `PG` strings, Vatican-web vs. USCCB copy-editing notes, verse-numbering lectures) from devotional and theological prose.

### Open Shared-Infrastructure Note

- `summary-preamble.tex` retains the shared table-environment names and header labels (`Axis`, `Witness class`, `Principal loci`, `Controlling claim`) matched verbatim in repository-shared `scripts/web-shim.tex` (lines 328–346, shared across providers). Updating those four headers cleanly requires a coordinated repository-level change across `scripts/web-shim.tex` and all providers' `summary-preamble.tex` files so print and web output stay aligned.

### 2026-11-28 Blind-Reader Verification Follow-Up

A blind-reader verification pass confirmed the voice, patristic depth, doctrinal accuracy, and print layout, and flagged three small polish clusters, all resolved:

1. **Scope & References hygiene (`sections/91-scope-terms-qualifications.tex`, `sections/90-references.tex`):** Replaced `"CCEL"` and web-revision narration with full nineteenth-century public-domain series titles; removed raw Git filenames (`LICENSE`, `THIRD_PARTY.md`) and duplication of `\TriptychRightsNotice` in favor of referring to the closing colophon; corrected the 1899 `CSEL 40` edition tag to `public domain`; trimmed `"verified satisfaction passage quoted verbatim"`; removed the uncited 2010 `Scheda informativa` entry.
2. **Abbreviation expansion (treatise & companion):** Expanded `B--C--E` / `B, then E/C` inline in `11-baptism.tex`, `13-eucharist.tex`, and `summaries/baptism.tex`; expanded `ST`, `CCC`, `CIC`, `CCEO`, `DS`, `OE`, `SC`, `CDF`, and `AAS` on first use in the treatise; added a concise Abbreviations key to `fragments/lexicon.tex` so `sacraments-at-a-glance` carries zero unexpanded acronyms across its 10 pages.
3. **In-sentence glosses & Pandoc TeX hygiene:** Glossed `sui iuris`, `myron`, `impanation`, `mustum`, `editio typica`, `Omnis utriusque sexus`, `Ordo Paenitentiae`, `Pascite gregem Dei`, and `sanated` cleanly on first use; moved continuation prose after `\end{quotation}` onto fresh lines at `13-eucharist.tex`; removed the syllabus-like forward pointer in `10-initiation-introduction.tex`.

