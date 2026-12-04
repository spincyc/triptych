# Independent Cold Review and Remediation Record

- **Document:** `src/gemini/theology/virtues/` (*The Virtues: An Aristotelian, Augustinian, and Thomistic Reference Work*)
- **Review date:** 2026-12-03
- **Initial cold-review disposition:** REVISE (12 blocking findings `BLK-001`–`BLK-012`; 8 advisories `ADV-001`–`ADV-008`)
- **Post-remediation status:** All 12 blocking findings and all 8 advisories remediated and re-verified across schema, content-preflight, web-edition, print-document, TeX log, and rendered PDF page inspection.

---

## 1. Blocking Findings Remediated (`BLK-001`–`BLK-012`)

| ID | Target Files | Finding | Remediation Applied |
| :--- | :--- | :--- | :--- |
| `BLK-001` | `web-edition.toml`, `appendices/95-synoptic-table.tex` | `check-web-edition` failed because `web-edition.toml` declared `eligibility = "eligible"` with `blocking_constructs = []` while Appendix B uses `\begin{landscape}`. | Updated `web-edition.toml` to the established wide-matrix contract (`eligibility = "conditional"`, `basis = "wide-matrix"`, `blocking_constructs = ["landscape"]`, concise `rationale`). Both `tools/tpt check-web-edition` and pinned-venv `tools/web-edition` now pass cleanly. |
| `BLK-002` | `appendices/95-synoptic-table.tex` | Unconditional `\multicolumn{5}{r}{\emph{Continued on next page}}\\\endfoot` appeared as a spurious first row inside the rendered web HTML table. | Wrapped the continuation footer inside `\ifdefined\TriptychPrintEdition ... \else \fi`. Verified `Continued on next page` still renders on print landscape pages 1–3 (`back-44.png`) and occurs `0` times in the built web Markdown. |
| `BLK-003` | `sections/02-theological-virtues.tex` | Faith's `\virtuedossier` argument #2 began with `Formal object: `, doubling the bold field label emitted by `format.tex`. | Removed the duplicate prefix; verified single `Formal object:` label in both PDF (`faith-08.png`) and built web Markdown (`0` doubled occurrences). |
| `BLK-004` | `sections/10-qualified-states-and-boundaries.tex` | Aristotelian *nemesis* was conflated with sorrow over undeserved suffering rather than following *ST* II–II, q. 30, a. 3, ad 2. | Defined *nemesis* strictly as grieving over undeserved prosperity and approving deserved punishment, attributing sorrow over undeserved suffering to pity (*misericordia*) in both prose and `\statedossier`, harmonized with `sections/08-residual-moral-virtues.tex`. |
| `BLK-005` | `sections/10-qualified-states-and-boundaries.tex`, `research/virtue-inventory.md` | Uninspected verbatim Ross translation quote (`"is a virtue or implies virtue"`, *NE* VIII.1) appeared in Friendship despite Books VIII–IX not being held in local standalone text. | Removed the uninspected quotation and paraphrased accurately from the directly inspected *Summa* mediation (*ST* II–II, q. 23, a. 1; q. 80, ad 2; q. 114, a. 1, ad 1); synchronized `research/virtue-inventory.md`. |
| `BLK-006` | `sections/07-temperance.tex`, `appendices/95-synoptic-table.tex`, `research/virtue-inventory.md`, `research/terminology-audit.md` | Humility's Defect and Excess flanks were inverted, placing Pride (*superbia*) on the defect side instead of the excess side (*ST* II–II, q. 162, a. 1, ad 2). | Swapped flanks across all four files: Defect-side (LEFT) now states no dedicated defect vice is named in q. 161 (improper self-abasement per *ST* II–II, q. 161, a. 1, ad 1 or false self-belittling crosses into irony, q. 113, or pusillanimity, q. 133); Excess-side (RIGHT) places Pride (*superbia*, *ST* II–II, q. 162, a. 1, ad 2). |
| `BLK-007` | `sections/05-justice.tex`, `sections/07-temperance.tex`, `appendices/95-synoptic-table.tex`, `research/virtue-inventory.md` | Vindication opposition cited *ST* II–II, q. 108, a. 1 instead of q. 108, a. 2, ad 3; Virginity Excess-side falsely cited *ST* II–II, q. 152, a. 2 for heretical condemnation of marriage. | Updated both Vindication flanks to *ST* II–II, q. 108, a. 2, ad 3. Revised Virginity's Excess-side across dossier, synoptic table, and inventory to note no dedicated excess vice is named in q. 152 (condemning marriage or bodily pleasure as intrinsically evil crosses into insensibility, q. 142, a. 1, or heresy contrary to the goodness of marriage affirmed at q. 152, a. 4). |
| `BLK-008` | `appendices/90-scope.tex` | Reader-facing Scope appendix blamed the 1920 Burns Oates printed edition for 2006 electronic transcription errors (`eustochia` and bracketed article headers). | Removed the erroneous attribution from `appendices/90-scope.tex`; electronic transcription notes remain strictly inside `research/source-audit.md` and `research/terminology-audit.md`. |
| `BLK-009` | `sections/02-theological-virtues.tex` | Unexpanded abbreviated Latin title `\emph{De doct.~chr.}` remained at two citations. | Replaced both occurrences with `\emph{On Christian Doctrine}`. |
| `BLK-010` | `sections/03`–`07`, `10`, `appendices/90-scope.tex`, `appendices/99-references.tex` | Internal profile vocabulary (`(Nested)` / `nested`, `Exclusion Boundaries`, pipeline/audit wording in Scope and References) leaked into reader-facing headings and prose. | Removed `(Nested)` / `nested` across all headings, Figure 1, web overview box, and prose (using *integral conditions*, *comprised within*, *included under*); renamed Section 10 / 10.2 to *Qualified States and Related Categories* / *Categories Distinct from Virtue*; rewrote Scope and References in ordinary scholarly book prose. |
| `BLK-011` | `sections/03-four-cardinal-virtues.tex` | Figure 1 TikZ Row 2 (`Temperance`) and Row 3 (`Prudence`) had uneven box heights and tight clearance above Row 4. | Standardized Row 2 `minimum height=1.42cm`, Row 3 `minimum height=4.05cm` (anchored at `y=-3.75`), and shifted Row 4 to `y=-8.40`. Visual inspection of rendered `fig1-11.png` confirms uniform alignment and generous white breathing room. |
| `BLK-012` | `research/cold-review.md` | Required cold-review and remediation record missing from `research/`. | Created this record documenting all blocking and advisory remediations and post-remediation verification outputs without raw session UUIDs or machine-local absolute paths. |

---

## 2. Advisories Remediated (`ADV-001`–`ADV-008`)

- **`ADV-001` (Biblical book naming):** Harmonized Douay–Rheims naming throughout (`Isaias` / `Is` in Section 10; consistent parenthetical citation style across Sections 1, 7, and 10).
- **`ADV-002` (First-use glosses & prose polish):** Glossed `dulia` on first mention (`05-justice.tex`); paired `Prima Secundae` with its English expansion (`90-scope.tex`); added English titles for Cicero's *On Invention* (*De inventione*) and *On Duties* (*De officiis*) and Seneca's *On Clemency* (*De clementia*); replaced every informal `vs.` across body and appendices with plain prose (`rather than`, `contrasted with`).
- **`ADV-003` (Editorial self-narration):** Removed self-narrating commentary in `01-foundations.tex`, `08-residual-moral-virtues.tex`, and `10-qualified-states-and-boundaries.tex` so each sentence states the doctrine directly.
- **`ADV-004` (House voice & seminar clichés):** Replaced defensive/seminar phrasing across Sections 1, 4, 6, 7, and 11 with positive Catholic theological prose (e.g., `"The Church's moral teaching gathers and elevates three enduring traditions"`, `"reach their final fulfillment"`, `"broad genus"`).
- **`ADV-005` (Web overview hierarchy):** Reorganized the web `studybox` in `03-four-cardinal-virtues.tex` into a numbered 4-item list matching *"four major divisions"*, with the four cardinal families nested beneath item 2.
- **`ADV-006` (Sentence cadence & scriptural anchors):** Split heavy 55–85 word sentences across Sections 1, 4, 5, 7, and 10, and added verified Douay–Rheims Gospel anchors in Section 4 (Mt 10:16, bound in `source-bindings.toml`) and Section 5 (Mt 22:21, bound in `source-bindings.toml`).
- **`ADV-007` (Research record precision):** Corrected CSEL 40 *De civitate Dei* XV.22 Latin in `research/source-audit.md` (`definitio breuis et uera uirtutis ordo est amoris`) and synchronized Penance's classification in `research/virtue-inventory.md` (`Species of relative justice toward God, grouped among the annexed virtues of Justice; infused`).
- **`ADV-008` (Pagination & visual layout check):** Audited TOC page ii (`toc-03.png`) and Appendix B portrait lead-in (`back-43.png`) on the refreshed 49-page build; TOC page ii holds 14 balanced lines (Section 11.3 plus Appendices A–C) and Appendix B flows cleanly after A.6 before opening the 4-page balanced landscape Synoptic Table without adding sparse trailing pages or disturbing web-edition compatibility.

---

## 3. Post-Remediation Verification Summary

1. **`tools/tpt document-types refresh --leaf gemini/theology/virtues --check`**: `gemini/theology/virtues: current` (exit 0).
2. **`tools/document-schema check --phase content --leaf gemini/theology/virtues`**: `1 documents, 1 outputs: 0 content schema errors` (exit 0; all 51 counted inventory entries match Appendix B 1-for-1).
3. **`tools/check-content-preflight --provider gemini --document theology/virtues`**: exit 0 across all applicable checks:
   - `bindings-valid`: `50 bindings, every id registered and every reviewed state fingerprinted as the library computes it`
   - `references-used`: `16 entries, every one used in the body`
   - `house-voice`: `15 reader-facing files, no sentence taking the guide, its apparatus or the repository as its subject`
   - `restricted-not-reproduced`: `50 bound sources, 9 of them restricted, none reproduced`
   - `unquoted-not-quoted`: `0 sources declared unquoted, none attributed a quotation`
   - `identifiers-resolve`: `the leaf prints no source identifier`
4. **`tools/tpt check-web-edition --provider gemini --document theology/virtues`**: `Web-edition declarations valid: 0 eligible, 1 conditional, 0 ineligible` (exit 0).
5. **Pinned-venv `tools/web-edition --provider gemini --output .scratch/w4-virtues/web theology/virtues`**: exit 0 (`202,398` bytes Markdown written); verified `0` occurrences of `Continued on next page`, `0` doubled `Formal object:` prefixes, corrected Humility and Virginity rows, and clean 4-division overview box.
6. **`tools/print-document build --document publication:gemini/theology/virtues --out .scratch/w4-virtues/print` + full TeX log audit**: `owning_build: pass`, **49 pages**, **`0` overfull `\hbox`**, **`0` overfull `\vbox`**, **`0` undefined references**. Visual inspection of rendered PNGs (`toc-02`, `toc-03`, `faith-07`, `faith-08`, `fig1-11`, `back-44`, `back-47`, `back-49`) confirmed uniform Figure 1 geometry, crisp dossiers, print continuation footer, corrected synoptic rows, and compact final colophon.
7. **Sanitization check:** Regex audit confirmed `0` raw session UUIDs and `0` machine-local home paths across all files in `src/gemini/theology/virtues/`.
