# Production Self-Check & Post-Cold-Review Remediation Log — The Holy Family of Jesus, Mary, and Joseph (Year B) (`PC-S06-B`)

- **Document:** `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b` (`en-US`, Google Gemini)
- **Occurrence:** Sunday, **27 December 2026** (Liturgical Year 2026–2027, Sunday Cycle B / Weekday Cycle I; Feast of the Lord, Table Part II place 5, displacing St. John, Apostle and Evangelist, Feast, place 7, omitted without commemoration; OLM 1981 n. 17; U.S. Lectionary Vol. I, No. 17)
- **Canonical shared Missal owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md`
- **Production & remediation date:** `2026-12-20`
- **Review status:** Independent blind-reader cold review (`research/cold-review.md`, untouched) received; **all 24 findings (`B1`–`B9`, `I1`–`I9`, `M1`–`M6`)** remediated and re-verified across the complete verification suite below.

---

## 1. Three-Document Architecture & Compiled PDF Metrics (Post-Remediation)

Compiled via `tools/print-document build` and 3-pass `pdflatex` (Latin Modern embedded Type 1 fonts) into `.scratch/lanes/b8/final-pdfs-post-cold/` and `.scratch/lanes/b8/texaudit/`:

| Edition | Entrypoint | Physical Pages | Undefined Refs | Overfull `\hbox` > 15pt | Key Metrics |
| :--- | :--- | :-: | :-: | :-: | :--- |
| **Expansive Study** | `main.tex` | **41** (within 20–50 pp) | 0 | 0 (`max = 0.0pt`) | 18 ordered proper units (both Lectionary No. 17 four-part paths plus explicit `second-reading-common-short` [`Col. 3:12–17`] and `gospel-short` [`Luke 2:22, 39–40`]); 3 patristically grounded interpretations; 14 semantic liturgical branches; complete `orientation-v4` chronology appendix. |
| **Concise Study** | `synthesis.tex` | **11** (within 10–12 pp) | 0 | 0 (`max = 1.12pt`) | `inventory` + `overview` + all 4 senses strictly on **Physical Page 1** (`\abspage{1}`); `themes` spans 2 pages (pp. 4–5, **max 107 Pandoc words / 99 raw whitespace / 118 raw alphanumeric tokens** per paragraph, ≤ 2 consecutive paragraphs); `commentary` interleaved across 3 cross-proper questions + `comparisontable` (starts p. 6). |
| **Parish Homily** | `homily.tex` | **4** (within 4–6 pp) | 0 | 0 (`max = 0.0pt`) | **1,522 spoken words** (identical across raw whitespace and Pandoc plain text; 11.3–12.2 min at 125–135 wpm) across 11 paragraphs; 3 vivid named saints aloud (Chrysostom, Augustine, Hilary) with Cyril, Bede, Ambrose, and Aquinas carried in the preacher's own voice; pruned References strictly matching spoken usage. |

### Concise Study `synthesis.aux` Physical Page Audit & Print-Export Boundary (`B6`)
- `triptych:concise:inventory:start` = **p. 1**, `inventory:end` = **p. 1**
- `triptych:concise:overview:start` = **p. 1**, `sense:literal` = **p. 1**, `sense:allegorical` = **p. 1**, `sense:moral` = **p. 1**, `sense:anagogical` = **p. 1**, `overview:end` = **p. 1**
- `triptych:concise:chronology:start` = **p. 2**, `chronology:end` = **p. 3**
- `triptych:concise:themes:start` = **p. 4**, `themes:end` = **p. 5**
- `triptych:concise:commentary:start` = **p. 6**
- **Open upstream print-export boundary (`B6` & `M6`):** Because `PC-S06-B` appoints two complete four-role Lectionary paths plus explicit shorter forms (`second-reading-common-short` and `gospel-short`), auto-generated `research/chronology-table.tex` contains **23 orientation rows across 15 passage groups**. In `scripts/_proper_chronology.py`, the threshold switching from `chronologysharedtable` to the compact `chronologypassagetable` is `> 24` rows, so this 23-row dual-path table spans **pp. 2–3**, shifting `themes` to pp. 4–5 and `commentary` to p. 6 (while total `synthesis.pdf` stays at **11 pages**, cleanly within 10–12 pp, and Page 1 fits `inventory` + `overview` + all 4 senses cleanly). Because leaf verification rules forbid hand-editing generated `research/chronology-table.tex`, dropping appointed Scripture citations, or overriding shared template typography, this leaf does **not** certify print-export `interpretive-pagination-v1` page-2 compliance for chronology; collapsing pp. 2–3 onto page 2 requires an upstream shared-template adjustment outside leaf ownership.
- **Open upstream chronology-corpus gap (`M6`):** Auto-generated `generated/scriptural-date-location.tex` reports `First Reading (Year B): Gen. 15:1–6` as `Textual attestation: A.D. 1598` (Sixto-Clementine Vulgate) because the shared chronology corpus currently lacks a narrated-event or composition entry for `Gen. 15:1–6`. Left unedited in generated files per contract and flagged upstream for a future shared chronology-corpus enhancement.

---

## 2. Pandoc Web Edition Audit (Post-Remediation)

Converted via `tools/web-edition` into `.scratch/lanes/b8/web/` and recorded in `web-edition.toml` (`eligibility = "eligible"`, zero sandbox/environment phrasing):

| Edition | Rendered Words | Raw TeX Macros | Empty `<th>` | Fragment Links | Markdown SHA-256 |
| :--- | :-: | :-: | :-: | :-: | :--- |
| **`main`** | **22,656** | 0 | 0 | 2 / 2 resolved | `a3f203b512e3005950e25e43f4a5dc2cd62efdce14471cd1c709205d6686eedf` |
| **`synthesis`** | **6,043** | 0 | 0 | 0 / 0 resolved | `a663b367c518abebc05cbbc4a1853e1487a18e2d70dd67123a1ab41443b93af8` |
| **`homily`** | **2,481** | 0 | 0 | 0 / 0 resolved | `d82b9851781d375161bf065367c0e7cf100f859eacb505cbc60bb20efa12c696` |

---

## 3. Complete Cold-Review Remediation Ledger (`B1`–`B9`, `I1`–`I9`, `M1`–`M6`)

Every finding in `research/cold-review.md` was verified against primary sources on disk and remediated cleanly (with `research/cold-review.md` left completely untouched):

### Blocking Findings (`B1`–`B9`)

| ID | Before (Cold-Review Defect) | After (Verified Remediation) |
| :--- | :--- | :--- |
| **`B1`** | `sections/30-detailed-commentary.tex` and `sections/synthesis/40-commentary.tex` attributed a citation of Bede's Homily XV to Aquinas *ST* III, q. 37, a. 4. | Re-inspected `pg19950-body-4597132e` on disk: credited Aquinas's two citations of Bede's Homily XV accurately to **`a. 3, ad 4`** (on the poor man's birds), and grounded **`a. 4`** accurately in **`James 4:6`** (*"God giveth grace to the humble"*) and **`Lev. 12:2`** (*"without receiving seed"*, `a. 4, ad 2`) across `30`, `40`, `95`, `synthesis/40`, `synthesis/90`, and `research/scope.md` / `interpretations.md`. |
| **`B2`** | `sections/synthesis/40-commentary.tex`, `60-lane-household-and-altar.tex`, `30-detailed-commentary.tex`, `95-references.tex`, `research/scope.md`, and binding 94 claimed Chrysostom *Sermones in Genesim* 8.2 cited `Bar. 3:29–37` / read `Bar. 3:38` of the Incarnation (with wrong PG 54 year `1862`). | Re-inspected `8.2.toml` (PG 54 [1859], cols. 618–620): removed Chrysostom from witnesses reading `Bar. 3:38` of the Incarnation across all editions; accurately reported that `Sermon 8.2` quotes `Bar. 3:12, 22–23, 29, 36–37` (LXX `3:35–36`) praising the written Mosaic Law entrusted to Jacob and Israel, pivots directly to **`Heb. 1:1–2`** (the Year B Gospel Acclamation), and concludes by urging families to invite Christ to their home dinner table; corrected PG 54 year to `1859` across TeX, research, and bindings/dispositions. |
| **`B3`** | Bede *Homiliae Evangelii* I.15 PL 94 columns used OCR-corrupted numerals (`cols. 79–85`, `col. 81` for Sir. 3/Gen. 15:9, `col. 80` for altar, `col. 83` for Mary's sword). | Corrected every PL 94 column citation across all three editions, research docs, and bindings/dispositions to verified column parity: **`cols. 79–83`** (full homily), **`col. 80`** (Sirach 3 and Abraham `Gen. 15:9`), **`cols. 80–81`** (*ad altare sanctum salutari hostia...*), and **`col. 82`** (*nullatenus ambigebat*). |
| **`B4`** | `sections/30-detailed-commentary.tex` (and `research/interpretations.md`) leaked internal passage slug `\work{luke-02-40-47}`. | Replaced with `Greek catena fragments on \mbox{Luke~2:40} in PG~72`. |
| **`B5`** | Unlabeled own English renderings of Latin-only Ambrose *In Lucam* II.59 (`quibusdam fidei suae bracchiis`) and *Sacramentarium Veronense* (`magnificum nostrae commercium reparationis`) appeared inside quotation marks. | Removed quotation marks across `20`, `30`, `50`, `synthesis/40`, `homily/10`, `homily/90`, and `research/interpretations.md`, rendering both cleanly in plain prose alongside their verified Latin (`the arms of his faith`, `the magnificent exchange of our restoration`). |
| **`B6`** | `web-edition.toml` leaked `"inside sandbox"`, and `research/production-review.md` needed explicit print-export non-certification for the dual-path chronology page-2 spillover. | Removed all sandbox/environment phrasing from `web-edition.toml` and recorded the dual-path 23-row chronology spillover (pp. 2–3) candidly as an open upstream shared-template print-export boundary above. |
| **`B7`** | Cited `USCCB Liturgical Calendar 2023` (`christmas-handbook-pc-christmas-time-2022-2023`) was absent from `research/source-bindings.toml` / `source-dispositions.toml`, and uncited `De Abraham II.47, 75` appeared in `research/scope.md` and `research/interpretations.md`. | Added verified binding and disposition `official-usccb-2023-christmas` (`141` bindings / `141` dispositions matching 1:1) and removed uncited `II.47, 75` from `research/scope.md` and `research/interpretations.md` (retaining cited `I.18–21, 62; II.48`). |
| **`B8`** | `sections/synthesis/30-themes.tex` paragraphs 9 (`Ps. 128`, 127 ws / 133 rx) and 17 (`Luke 2:22–40`, 134 ws / 152 rx) exceeded the 120-word paragraph ceiling. | Rebalanced and tightened `sections/synthesis/30-themes.tex` across 2 clean pages (pp. 4–5): **every single prose paragraph is strictly ≤ 107 Pandoc words** (max `raw_ws = 99`, `pandoc_ws = 107`, `pandoc_rx = 115`, `raw_rx = 118`), with ≤ 2 consecutive prose paragraphs per subsection. |
| **`B9`** | Leaf files duplicated Missal-owner evidence/locators (`body_status = "removed"`, `Ordo Missae` pages, `GIRM 346`), and failed to disclose `propers.yaml`'s unread-lead caveat for Entrance & Communion Antiphons. *(Shared owner updated separately outside leaf write scope.)* | Stripped duplicated Missal-owner evidence/locators from `instance/manifest.md`, `propers/verified.md`, `research/context.md`, `research/scope.md`, and `research/chronology-inputs.toml` (pointing strictly to the shared owner), and explicitly disclosed across leaf research records and `10`, `20`, `30`, `80`, `90`, `synthesis/10`, `synthesis/30`, `synthesis/90`, and `homily/90` that the Entrance and Communion Antiphon incipits stand as uncollated calendar leads pending direct 2002/2008 Latin Missal collation. |

### Important Findings (`I1`–`I9`)

| ID | Before (Cold-Review Defect) | After (Verified Remediation) |
| :--- | :--- | :--- |
| **`I1`** | Spoken homily word count discrepancy (`1,579` claimed vs. `1,553–1,563` actual). | Recomputed post-revision `sections/homily/10-homily.tex` via both raw whitespace and Pandoc plain text: exact **1,522 spoken words** (identical across both counters; 11.3–12.2 min at 125–135 wpm), synchronized across `sections/homily/90-note.tex`, `web-edition.toml`, and this log. |
| **`I2`** | Three wording slips: Ambrose *In Lucam* II.62–63 `"plus four"`; Hilary `\work{panis uiui}`; altered DR infinitive inside quotes in `40-lane-lawgiver-under-law.tex`. | Fixed all three: Ambrose now reports literal `\work{septem duodecades et duae quadragesimae}` (`seven twelves and two forties`, no `"plus four"`); Hilary prints `\work{panis scilicet uiui}` across `30`, `60`, `synthesis/40`, `scope.md`, `interpretations.md`, and binding; `40-lane-lawgiver-under-law.tex` paraphrases `Luke 2:40` cleanly without quotation marks. |
| **`I3`** | `research/chronology-inputs.toml` omitted explicit shorter-form elements (`Col. 3:12–17` and `Luke 2:22, 39–40`). | Declared explicit `second-reading-common-short` (`Colossians 3:12-17`), `gospel-long` (`Luke 2:22-40`), and `gospel-short` (`Luke 2:22, 39-40`) across `research/chronology-inputs.toml`, `proper-components.toml` (18 keys), `instance/manifest.md`, `propers/verified.md`, `research/context.md`, and matching schema-2 anchors in `sections/20-appointed-texts.tex`; regenerated `chronology.toml`, `chronology-annotations.tex`, `chronology-table.tex`, and `generated/scriptural-date-location.tex`. |
| **`I4`** | Unexpanded `CC0 1.0`, `Heb.` acronym collision in `synthesis/90`, missing `Corporation` in `synthesis/10` ICEL, missing Marietti 1929 `CC BY 4.0` notice. | Expanded `Creative Commons Zero 1.0 Universal [CC0 1.0]` on first use in all three standalone editions (`95`, `synthesis/90`, `homily/90`); fixed `International Commission on English in the Liturgy Corporation (ICEL)` in `synthesis/10`; replaced `Heb.` with `Hebrew` on all psalm notes in `synthesis/90`; added explicit `CC BY 4.0` credit for the 2026 Institute for Colossians Studies digital Latin transcription of Marietti 1929 across all three reference lists. |
| **`I5`** | Process/audit phrasing (`"in our verified... collections"`, `"verified witnesses"`) in reader prose and pre-1970 `"offertory oration"` / `"postcommunion"` slips. | Rewrote Sirach 3 negative plainly (`"No continuous patristic commentary on Sirach 3 survives from antiquity"`); removed all `"verified"` process self-narration from `20`, `30`, `70`, `90`, `synthesis/30`, and `synthesis/90`; replaced pre-1970 terms in `10` and `20` with strictly Postconciliar `"Prayer over the Offerings"` and `"Prayer after Communion"`. |
| **`I6`** | Single-numbered psalms appeared across `main` and `synthesis`. | Standardized dual Hebrew/Vulgate psalm numbering across `30`, `40`, `50`, `60`, `80`, `95`, `synthesis/20`, `synthesis/30`, `synthesis/40`, and `synthesis/90`, including explicit system tags on Brenton (`LXX/Vulgate Ps. 104, 127`) and RV (`Hebrew Ps. 105, 128`). |
| **`I7`** | Homily named 7 saints aloud across 8 of 11 paragraphs, included `"Sixteen centuries ago"`, repeated listener-inventory vignettes across paras 1, 9, and 10, and implied the assembly sang Challoner's Psalm 128. | Reduced aloud named saints to **3 vivid witnesses** (Chrysostom, Augustine, Hilary) while carrying Cyril, Bede, Ambrose, and Aquinas naturally in the preacher's own voice; removed `"Sixteen centuries ago"`; eliminated duplicated demographic inventories across paras 1, 9, and 10; introduced Psalm 128 naturally (`"when we hear the psalm appointed for this feast..."`). |
| **`I8`** | Text-as-agent verb `"answers"` in `synthesis/40` plus repetitive `"anchors"`, `"frame"`, `"governs"`, `"orders"`, and `"carries that psalm one step further"`. | Replaced every instance across `20`, `40`, `70`, `synthesis/20`, `synthesis/30`, `synthesis/40`, `homily/10`, and `homily/90` with plain human/textual verbs. |
| **`I9`** | `sections/homily/90-note.tex` listed unused works (`Ambrose De Abraham`, `Augustine City of God XVI.31–32`, `Chrysostom Homilies on Hebrews 23, 25`, `Aquinas ST II-II q. 101 & III q. 37`) and over-broad loci. | Pruned `sections/homily/90-note.tex` References strictly to the exact works and narrowed loci drawn upon in `10-homily.tex` (`Ambrose In Lucam II.58–59`, `Augustine Ps. 128 [Vg. 127] §§1–7` & `City of God XVIII.33`, `Bede Hom. I.15 cols. 79–83`, `Cyril Sermons III & V`, `Hilary Ps. 127 [Hebrew 128] §10`, `Chrysostom Hom. in Col. 8–9`, `Aquinas Super Col. 3.4`). |

### Minor / Polish Findings (`M1`–`M6`)

| ID | Before (Cold-Review Defect) | After (Verified Remediation) |
| :--- | :--- | :--- |
| **`M1`** | Altered case/punctuation in DR `Ecclus. 3:14–15` quote in `homily/10`. | Quoted Challoner `Ecclus. 3:14–15` strictly verbatim through `"for the relieving of the father shall not be forgotten."` |
| **`M2`** | Duplicated full verbatim quotations across `30` and lanes `40`/`60`, plus unmarked `\emph{all}` inside quotes. | Retained canonical verbatim quotations in `30-detailed-commentary.tex` and synthesized concisely in `40`/`60`; removed unmarked `\emph{all}` inside quotation marks in `30` and `60`. |
| **`M3`** | Digitization phrasing (`"Gutenberg text"`, `"retained verbatim"`) in `sections/20-appointed-texts.tex`. | Replaced with `"The historical Challoner printing sets lowercase ``lord'' in v. 4."` |
| **`M4`** | Literal UTF-8 `7×12` in `sections/synthesis/40-commentary.tex`. | Replaced with `"seven times twelve"`. |
| **`M5`** | Migne PG 53–54 year cited as `1862` instead of `1859–1862` (and PG 54 as `1862` instead of `1859`). | Harmonized PG 53–54 to `1859–1862` and PG 54 to `1859` across `30`, `95`, `synthesis/90`, and `research/scope.md`. |
| **`M6`** | Upstream shared-chronology gap for `Gen. 15:1–6` (`Textual attestation: A.D. 1598`). | Left generated `generated/scriptural-date-location.tex` untouched and flagged upstream in §1 above. |

---

## 4. Complete Post-Remediation Verification Suite

All mandatory deterministic leaf-level gates re-executed cleanly with **exit 0**:
1. `tools/proper-chronology record` & `annotations --presentation orientation-v4 --write` — **PASS (exit 0)**
2. `tools/document-types refresh --leaf gemini/<DOC>` — **PASS (exit 0)**
3. `scripts/_proper_study.py source-dispositions --provider gemini --document <DOC> --mode source` — **PASS (exit 0)**
4. `tools/print-document build` & 3-pass `pdflatex` (`main` 41 pp, `synthesis` 11 pp, `homily` 4 pp; 0 errors, 0 undefined refs, 0 overfull > 15pt) — **PASS (exit 0)**
5. `tools/check-proper-components --provider gemini --document <DOC> --phase content` — **PASS (exit 0)**
6. `tools/check-generation-metadata --provider gemini --document <DOC>` — **PASS (exit 0)**
7. `tools/document-schema check --leaf gemini/<DOC>` — **PASS (exit 0)**
8. `tools/check-web-edition --provider gemini --document <DOC>` — **PASS (exit 0)**
9. `tools/check-content-preflight --provider gemini --document <DOC>` on ALL FOUR editions (`--edition leaf`, `--edition research`, `--edition synthesis`, `--edition homily`) — **ALL 4 PASS (exit 0)**
