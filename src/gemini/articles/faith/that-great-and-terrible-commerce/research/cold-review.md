# Blind-Reader Cold Review and Remediation Record

- **Publication:** `gemini/articles/faith/that-great-and-terrible-commerce`
- **Review Date:** `2026-11-29`
- **Initial Independent Cold-Review Disposition:** `REVISE` (10 blocking findings, 7 advisory polish items)
- **Remediation Date:** `2026-11-29`
- **Post-Remediation Verification Status:** All 10 blocking findings and all 7 advisory items remediated and verified across source, schema, preflight, web-edition, and print gates (pending independent cold-reviewer re-check to `PASS`).

---

## Blocking Findings and Remediations

| # | Cold-Review Finding | Location(s) | Exact Remediation Applied |
| --- | --- | --- | --- |
| 1 | Interpolated `"to"` inside verbatim St. Gregory of Nazianzus *Oration* 2.95 quotation (`or to clothe myself`) | `sections/05-the-terrible-mediation.tex` | Verified against NPNF II.7 (`ccel-text-56d84cfa`, L24749) and removed interpolated `to`; quote now reads verbatim `or clothe myself with the garb and name of priest`. |
| 2 | St. Augustine *Sermo* 185.1 closing cadence counted as `seven` conditional sentences instead of `six` | `sections/02-the-wondrous-exchange.tex` | Recounted checked PL 38 lines (`In aeternum...` through `Perisses, nisi venisset`, L12–17) and corrected `seven` to `six`. |
| 3 | St. John Chrysostom's *phrikodestate* ("most awful," literally "most terrifying") misattributed to Hom. 82.5 modifying the altar rather than Hom. 82.1 modifying the table | `sections/04-the-altar-and-the-sacrifice.tex`, `research/source-bindings.toml`, `sections/99-references.tex`, `sections/85-positions-synopsis.tex`, `research/scope.md`, `research/source-audit.md` | Verified against NPNF I.10 (`ccel-text-adb8f1c9`, L45363–45364 and fn. 2947 at L45776); corrected prose to cite Hom. 82.1 modifying `"another most awful table"` before quoting Hom. 82.5, and updated endnote, synopsis, bindings, audit, scope, and references to cite Hom. 82.1 alongside 82.5. |
| 4 | Conflated St. Leo the Great *Sermo* 17.2 (col. 181) with *Sermo* 8 (*De Collectis III*, col. 160; misnamed `Sermo 10` in `scope.md`) and blurred Leo's actual point about the poor | `sections/07-living-the-exchange.tex`, `research/scope.md`, `research/source-audit.md`, `research/source-bindings.toml`, `sections/99-references.tex`, `sections/85-positions-synopsis.tex` | Verified PL 54 col. 160 (L10529–10536); bound `column-160` in `source-bindings.toml`, replaced `Sermo 10` with `Sermo 8` in `scope.md`, added *Sermo* 8 to `source-audit.md`, `85-positions-synopsis.tex`, and `99-references.tex`, and revised `07-living-the-exchange.tex` to state Leo's exact point in *Sermo* 8 (that even the poor gain spiritual profit in this *misericordiae commercium* when giving willingly from modest means without grief, distinct from *Sermo* 17.2). |
| 5 | Unbound Latin phrases printed in prose/notes (`et ideo victor, quia victima` / `et ideo sacerdos, quia sacrificium` in `03`; `Deus factus est homo, ut homo fieret Deus` in `02` endnote) | `sections/03-the-terrible-price.tex`, `sections/02-the-wondrous-exchange.tex` | Removed both unbound Latin parentheticals from `03` (Pilkington's verified English block quote directly above carries the antithesis); replaced unbound Latin in `02` endnote with Aquinas's verified English `"God was made man, that man might be made God"` from `pg19950`. |
| 6 | Bibliographic, page-number, and translator errors: Fray Luis *Hijo de Dios* (`p. 64` → `p. 65`), *Cordero* (`pp. 242--243` → `p. 243`), Onís edition years (`1914` → `1914--1922`, Vol. II `1917`, Vol. III `1922`); Ephrem translators; Chrysostom *1 Cor.* translator | `sections/02-the-wondrous-exchange.tex`, `sections/03-the-terrible-price.tex`, `sections/90-scope-method-qualifications.tex`, `sections/99-references.tex`, `research/source-audit.md`, `research/source-bindings.toml` | Verified Onís `edition.toml` and page headers (L2357 `p. 65`, L9286 `p. 243`) and updated all dates/pages across body notes, scope appendix, references, audit, and bindings. Credited Ephrem Hymns I & IV to J. B. Morris (rev. John Gwynn) and Hymn XVI to A. Edward Johnston (ed. John Gwynn), and Chrysostom *1 Corinthians* to the Oxford Translation revised with additional notes by Talbot W. Chambers. |
| 7 | Authority-grading table conflated Vatican II conciliar teaching with `Dogma` and blurred the 1566 *Roman Catechism* under `Patristic Witness` | `sections/85-positions-synopsis.tex` | Renamed Table 1 columns to `Scripture and Magisterium` and `Liturgy, Fathers, and Doctors`; added `Luke 22:19; 1 Cor 10:16` to Row 4; explicitly labeled Trent as `Dogma` and *Roman Catechism* / Vatican II as `Conciliar and catechetical teaching` in Rows 4–5; kept Fathers and Doctors cleanly in Column 3. |
| 8 | Reader-facing digitization, OCR, Gutenberg, and pipeline vocabulary leaked into endnotes, Scope Appendix, and References | `sections/02`, `03`, `04`, `05`, `06`, `90-scope-method-qualifications.tex`, `99-references.tex` | Removed all reader-facing occurrences of `digitized`, `scanning slips`, `transcription slip`, `electronic`, `Gutenberg text`, `verified Corpus Thomisticum witness`, `Latin control`, `checked English`, `facsimile-checked`, `verified word for word`, and `verified nonrenewal` (`copyright nonrenewal`). Retained full technical OCR/digitization audit detail solely in `research/source-audit.md`. |
| 9 | Fourteen pointing imperatives (`Notice`, `Look at`, `Stop over`, `Read that`, `Watch`, `Hear`), three next-breath self-answered Q&As, and three non-lexical stress italics | `sections/02`, `03`, `04`, `05`, `06`, `07` | Rewrote all 14 pointing imperatives into direct declarative prose, converted all 3 next-breath Q&As (`03:43`, `05:43–45`, `07:45`) into direct declarative reasoning, and removed all 3 non-lexical stress-italic clauses (`03:29`, `03:65`, `07:13`). |
| 10 | Alignment gaps across `scope.md`, `source-audit.md`, `source-bindings.toml`, and `99-references.tex` (Challoner quoted vs. cited Scripture list; unbound Fourth Sunday after Easter Secret; `Sermo 10` ghost reference) | `sections/99-references.tex`, `research/scope.md`, `research/source-audit.md`, `research/source-bindings.toml` | Separated directly quoted vs. cited Challoner DR Scripture books in `99-references.tex`; bound Lasance Fourth Sunday after Easter Secret (`verify-easter-4--main--secret--all--1`, p. 575) plus 1962 textual control (`temporal-easter-4-orations`, p. 346, non-reproduced) in `source-bindings.toml`, `source-audit.md`, and `99-references.tex`; aligned St. Leo *Sermo* 8 across all four records. |

---

## Advisory Polish Items Remediated

1. **Normalization & orthography precision:** Declared Latin punctuation and capitalization normalization alongside ligature normalization in `04` endnote (`Deus, qui humanae substantiae`); restored exact source spellings `sant Augustin` (`02`), `immaculatam Hostiam` (`04`), and `domum patris mei` (`06`); corrected `In Defense` → `In Defence` (`05` and `99`).
2. **Pseudo-Ambrose attribution:** Corrected `04` endnote on Aquinas's citation of Hebrews 10:1 (`ST` III, q. 83, a. 1, ad 1) to identify a medieval commentary on Hebrews associated with Alcuin's school (removing erroneous reference to Ambrosiaster).
3. **Easter Thursday page number:** Added `p. 557` for Lasance's Easter Thursday Postcommunion in `01`, `04`, `99`, and `source-audit.md`.
4. **First-use glosses:** Concisely explained `mensa` ("the altar table", `01`), `passible` ("flesh capable of suffering", `01`), and the Donatist error ("the Donatist claim that a minister's sin voids the sacraments", `05`) on first use.
5. **Trimmed roadmap and backward self-references:** Tightened the close of `01` to drop the section-by-section roadmap preview; removed `, as seen in the Nativity liturgy,` (`04`) and `Recall how...` plus the third mention of trembling angels (`07`).
6. **Divine pronoun uniformity and PDF subject accent:** Lowercased `One` → `one` (`01`); accented `Fray Luis de León` in `publication.toml` `pdfsubject` (verified clean in `document-types refresh` and `pdflatex`).
7. **Zero ≥45-word original prose sentences:** Split the two 45-word Vatican II paraphrase sentences (`04` and `05`) as well as two long remediation sentences (`01` and `07`), reducing non-quoted body prose sentences ≥45 words to 0 out of 543 sentences (0.00%; average body sentence length 22.6 words).

---

## Post-Remediation Verification Summary

All local verification gates were re-run after remediation on `2026-11-29` and exited `0`:

- `tools/tpt document-types refresh --leaf gemini/articles/faith/that-great-and-terrible-commerce`: regenerated `main.tex` cleanly with UTF-8 `Fray Luis de León` in `pdfsubject`.
- `tools/document-schema check --phase content --provider gemini --document articles/faith/that-great-and-terrible-commerce`: `1 documents, 1 outputs: 0 content schema errors.`
- `tools/check-generation-metadata --provider gemini --document articles/faith/that-great-and-terrible-commerce` and `--pdf`: `Generation metadata valid: 1 canonical record(s), 0 inherited record(s).`
- `tools/check-content-preflight --provider gemini --document articles/faith/that-great-and-terrible-commerce`:
  - `bindings-valid`: **74 bindings**, every id registered and every reviewed state fingerprinted as computed by the library.
  - `house-voice`: 11 reader-facing files, zero violations.
  - `references-used`: 21 entries, every one used in the body.
  - `restricted-not-reproduced`: 74 bound sources, 8 restricted, none reproduced.
  - `unquoted-not-quoted`: 0 declared unquoted, none attributed a quotation.
- `tools/check-web-edition --provider gemini --document articles/faith/that-great-and-terrible-commerce` & `tools/web-edition`: eligible, 128,863 bytes / 808 lines / 46 headings, 0 raw LaTeX leaks.
- `tools/print-document build` & `make doc`: **33 pages** (`612 x 792 pts`), `36 contents lines, 11 bookmarks, every one on its own anchor`, **0 `Overfull \hbox`**, **0 `Overfull \vbox`**, 0 `LaTeX Warning:` lines, UTF-8 `Fray Luis de León` verified in `pdfinfo` `Subject`.
- Visual PNG review (`pdftoppm -png -r 140`): verified pages 1, 2, 15, 17, 23, 25–33 (title, TOC, modified body pages, Endnotes 1–89, Synopsis Tables 1–2, Scope Appendix, References, and colophon) with zero overflow, clipping, or widow/orphan defects.
