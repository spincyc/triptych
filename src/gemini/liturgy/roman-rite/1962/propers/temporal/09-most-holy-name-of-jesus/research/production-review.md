# Production Self-Check & Post-Cold-Review Remediation Log

- **Document:** `liturgy/roman-rite/1962/propers/temporal/09-most-holy-name-of-jesus` (`en-US`, Google Gemini)
- **Occasion:** The Most Holy Name of Jesus (*Sanctissimi Nominis Iesu*, 2nd class; Sunday, 3 January 2027, 1962 *Missale Romanum*, *Proprium de tempore*, *Tempus Nativitatis*, printed pp. 34–36)
- **Review dates:** Initial production 2026-12-20; post-cold-review remediation 2026-12-20 (remediating every finding in untouched `research/cold-review.md`)
- **Document type & contracts:** `proper-study-v1` (schema 2 `proper-components.toml`, `appointed_text_completeness = "complete"`, `format_contract = "propers-format-v1"`, `presentation_contract = "interpretive-pagination-v1"`, `authority_contract = "authority-standing-v1"`, `chronology_presentation = "orientation-v4"`).

---

## 1. Liturgical, Rubrical, and Textual Verification

- **Calendar occurrence (`2027-01-03`):** Confirmed via `tools/tpt calendar-days day --calendar roman-1962 --date 2027-01-03 --format json` (verbatim JSON recorded in `research/context.md`). Sunday occurring between 2 and 5 January perpetually receives *Sanctissimi Nominis Iesu* (2nd-class Feast of the Lord; `RG 17`, `RG 17 a`, `RG 91` row 14, `RG 72 a`, `RG 112 a–c`, AAS 52 [1960], pp. 598–599, 607, 611, 616) with zero commemoration of the Sunday and zero universal sanctoral commemoration (`Calendarium`, AAS 52, p. 686).
- **Variable Ordinary:** White vestments (`RG 119–122`), *Gloria Patri* (`RGMR 427–429`), *Gloria in excelsis* (`RGMR 431–432`), Christmastide Alleluia (*Laudem Domini*, Ps. 144 [145]:21; votive Tract and Paschal double Alleluia out of season), *Credo* (`RGMR 475 a, c`), festive closing *alleluia* at Offertory and Communion, silent Secret except close (`RGMR 480–481`), **Preface of the Nativity** (*Praefatio de Nativitate, ratione temporis*, p. 35; `RGMR 484 b` for 2–5 January), **common *Communicantes*** and **common *Hanc igitur*** (`RGMR 501`; proper Nativity *Communicantes* ends 1 January inclusive, Canon p. 304 and Preface footer p. 284), *Ite, missa est* (`RGMR 507`), Last Gospel John 1:1–14 (`RGMR 509–510`).
- **Appointed Latin & Historical English Study Texts:**
  - All three proper orations (Collect, Secret, Postcommunion) match the registered 1962 Vatican typical edition page-image collation (`temporal-most-holy-name-of-jesus-orations`) paired under `17 U.S.C. § 103(b)` with Pustet Ratisbon 1862 (pp. 378–379; OCR defect `susrinere` disclosed beside verified 1962 `suscipere` and Cummiskey `"to receive"`).
  - Historical English orations and Nativity Preface quote Eugene Cummiskey, *The Roman Missal for the Use of the Laity* (Philadelphia, 1861, pp. 95–97, xxviii–xxx), strictly verbatim (with Lasance 1945 tracked OCR pp. 169–173 vs. verified passages `[17]`–`[21]` documented accurately in `research/scope.md`).
  - All seven scriptural elements quote Challoner Douay–Rheims strictly verbatim (including exact Phil. 2:9 punctuation and moving `, alleluia` outside Challoner Ps. 85:5 and Ps. 85:10 quotes), with every direct English rendering from Latin or Greek explicitly marked `(our translation)` and every patristic/liturgical psalm dual-numbered (`Ps. 85 [86]`, `Ps. 105 [106]`, `Ps. 144 [145]`, `Ps. 39 [40]:13`, `2 Kings [2 Sam.] 7:27`).

---

## 2. Post-Cold-Review Remediation Log (`B1`–`B9`, `I1`–`I10`, `M1`–`M7`)

Every finding recorded in `research/cold-review.md` (which remains completely untouched) has been remediated and verified on disk:

### Blocking Findings (`B1`–`B9`)
- **`B1` (Restricted Binding #4 state inflation & unverified `RG 120 a`):**
  - *Before:* Binding #4 (`segment.catholic-church.rubricae-breviarii-et-missalis-romani.latin-aas-52-1960.aas-52-1960-pages-597-740`) claimed `states = ["cataloged", "acquired", "inspected", "verified"]` with `verified_on`; prose and audit files asserted `RG 119–120, specifically RG 120 a`.
  - *After:* Downgraded Binding #4 in `research/source-bindings.toml` and `research/source-dispositions.toml` to `states = ["cataloged", "acquired", "inspected"]` (no `verified_on`), and replaced `RG 119–120, specifically RG 120 a` with `RG 119–122` across `sections/09-scope.tex`, `sections/10-references.tex`, `sections/15-concise-apparatus.tex`, `sections/21-homily-note.tex`, `propers/verified.md`, `research/context.md`, and this review.
- **`B2` (Misstated `RG 111 c` rule and wrong AAS 52 page `p. 616`):**
  - *Before:* Cited `RG 111 c` (which is on AAS 52 p. 615 and allows one commemoration on 2nd-class days) as mandating zero commemoration of the Sunday across 11 locations; Binding #8 used key `aas-52-rg-111-112`.
  - *After:* Removed `RG 111 c` from zero-commemoration statements across all 11 files, citing `RG 17`, `RG 17 a` (pp. 598–599), and `RG 112 a–c` (p. 616); renamed Binding #8 key to `aas-52-rg-112-a-c`.
- **`B3` (Bloated 1,379-word `sections/21-homily-note.tex` with ~20 unused references inflating `homily.pdf` to 6 pages):**
  - *Before:* `sections/21-homily-note.tex` ran to 1,379 prose/citation words with 16 bibliography bullets padded by "silent background" filler, pushing `homily.pdf` to 6 pages (3,388 web rendered words).
  - *After:* Rewrote `sections/21-homily-note.tex` cleanly to **349 prose words** before `\section*{References}` with **8 lean reference bullets** citing ONLY witnesses actually used in `sections/20-homily.tex` (1962 Missal/rubrics/1913 decree, Clementine/Challoner/Cummiskey p. 95, Alphonsus & Guéranger, Augustine, Bernard, Cyril *Luke* III, Chrysostom *Phil.* VII & *Acts* X, Bl. Schuster). Reduced `homily.pdf` cleanly to **4 pages** (2,348 web rendered words; `--edition homily` preflight confirmed `8 entries, every one used in the body`).
- **`B4` (Incomplete CC BY-SA 4.0 and translator/editor credits in `10`, `15`, `21`):**
  - *Before:* Swete `First1KGreek` omitted `University of Leipzig` (and `Open Greek and Latin` in `15`/`21`); Augustine NPNF omitted `A. Cleveland Coxe` and `Oxford translation`; Ambrose CSEL 32.4 omitted `Karl Schenkl` and `Vienna: F. Tempsky, 1902`.
  - *After:* Restored full required attributions in `sections/10-references.tex` and `sections/15-concise-apparatus.tex` (and Augustine Coxe/Oxford/Schaff in `sections/21-homily-note.tex`, where unused Swete and Ambrose were removed under `B3`), and updated `research/scope.md`.
- **`B5` (Wrong publication city `Mechlin` for Aquinas *In Philippenses* 1857):**
  - *Before:* Printed `Mechlin: H. Dessain, 1857` in `10`, `15`, and `21`.
  - *After:* Corrected *Leodii* to `Liège: H. Dessain, 1857` in `sections/10-references.tex`, `sections/15-concise-apparatus.tex`, and `research/scope.md` (and removed unused Aquinas from `21-homily-note.tex`).
- **`B6` (Fabricated/conflated details attributed to St. Bernard *Homily III on Missus Est*):**
  - *Before:* Attributed "Joshua son of Nun", "Joshua son of Josedech (who rebuilt a stone temple)", and "not a shadow, but full truth" to *Missus Est* III in `04-lane`, `research/interpretations.md`, and Binding #48.
  - *After:* Rewrote `sections/04-lane-circumcision-name-and-saving-blood.tex`, `sections/14-concise-commentary.tex`, `research/interpretations.md`, and Binding #48 to accurately report Bernard's *Missus Est* III (two earlier rulers in Israel bearing the name *Jesus* — one leading the people home from Babylon, the other bringing them into the land of promise — who could not save from sin or lead into the land of the living) and accurately cite *First Sermon for the Circumcision*, p. 426, for `"not the shadow but the truth of a great name"`.
- **`B7` (Numbered `\section{References}` and unused references/loci in `10`, `15`, `21`):**
  - *Before:* All three editions used numbered `\section{References}`; `10` and `15` cited Bernard's unused *Octave Sermon* (`pp. 435–436`) and unused `SBLGNT`; `15` listed unused Pustet 1862 and Tournai 1889.
  - *After:* Switched `10-references.tex` (with `\phantomsection\addcontentsline{toc}{section}{References}`), `15-concise-apparatus.tex`, and `21-homily-note.tex` to unnumbered `\section*{References}`; narrowed Bernard to `First and Second Sermons for the Circumcision, pp. 425–434` across `10`, `15`, `21`, `research/scope.md`, and Binding #47; cited a concrete SBLGNT Luke 2:21 Greek reading (`auton` vs. Vulgate `puer`) in `sections/02-appointed-text.tex` for `main.tex` while removing unused SBLGNT, Pustet 1862, and Tournai 1889 from `15-concise-apparatus.tex` and `21-homily-note.tex`.
- **`B8` (Postconciliar `Communion antiphon` leakage):**
  - *Before:* Appeared 8 times across `03`, `05`, `06`, `08`, `14`, and `research/interpretations.md`.
  - *After:* Replaced all 8 occurrences with `Communion` or `Communion verse` (regex verified 0 hits across all 17 `.tex` files and research notes).
- **`B9` (Unlabeled own translations and silently altered Challoner quotes inside `"..."`):**
  - *Before:* Unlabeled own renderings of LXX Is. 63:16/18, `\latin{in gloria tua}`, and Introit Phil. 2:10 appeared in double quotes; Phil. 2:9 had altered punctuation; `, alleluia` sat inside Challoner Ps. 85:5 and Ps. 85:10 quotes.
  - *After:* Explicitly marked every direct Latin/Greek rendering `(our translation)` or recast into indirect prose; restored exact Challoner Phil. 2:9 (`"For which cause, God also hath exalted him and hath given him a name which is above all names:"`); moved `, alleluia` outside the closing quotation marks of Challoner Ps. 85:5 and Ps. 85:10 across `01`–`08` and `14`.

### Important Findings (`I1`–`I10`)
- **`I1` (Unbound 13 November 1962 St. Joseph *Communicantes* decree):** Removed the unbound parenthetical assertion from `02-appointed-text.tex`, `03-detailed-commentary.tex`, `09-scope.tex`, `propers/verified.md`, and `research/context.md`.
- **`I2` (Three factual slips):** Corrected `Valentinian` to `Valentinus` in `03`, `04`, `14`, `research/interpretations.md`, and Binding #51; corrected Bl. Schuster p. 324 in `03-detailed-commentary.tex` to `"uttered by Pilate when he sentenced the Saviour to death"`; corrected `Rufinus/Jerome` to `Jerome` for Origen's *Homilies on Luke* in `research/scope.md`.
- **`I3` (Dual psalm numbering):** Added Vulgate/Hebrew dual numbering (`Ps. 85 [86]`, `Ps. 105 [106]`, `Ps. 144 [145]`, `Ps. 39 [40]:13`, and `2 Kings [2 Sam.] 7:27`) across all three editions (`01`–`15`, `21`), and removed the spoken bare numeric label `"with Psalm 85"` from `sections/20-homily.tex`.
- **`I4` (First-use abbreviation expansion):** Verified every abbreviation (`RG`, `RGMR`, `AAS`, `PL`, `PG`, `CSEL`, `NPNF`, `LXX`, `ST`, `O.S.B.`, `O.Cist.`, `C.SS.R.`, `S.J.`, `SBL`/`SBLGNT`, `U.S.C.`, `IHS`, `CC BY-SA 4.0`, `CC BY 4.0`, `CC0 1.0`) is expanded on first use in every standalone edition where it appears, and spelled out `Sacred Congregation of Rites` cleanly.
- **`I5` (Homily craft in `sections/20-homily.tex`):** Eliminated the rhetorical Q&A in paragraph 9 (recast into declarative prose); removed Missal-apparatus labels (`"Christmas Preface"`, `"alleluia crowns our chants"`, `"with Psalm 85"`, `"Commenting on our Offertory"`, `"Our opening Collect"`); absorbed St. Cyril's eighth-day Baptism, Augustine's anti-Donatist catholicity, and Bernard/Alphonsus's light–food–medicine triad seamlessly into plain preacher's voice (leaving 4 well-spaced named authorities: Chrysostom, Bernard, Augustine, Bl. Schuster); folded the standalone 28-word punchline into paragraph 3; removed sentence-initial `"Because..."` cadence; detached `"with his hands bound"` from Chrysostom's recollection; tightened spoken length from 1,604 to **1,538 spoken words**, eliminating a 2-line widow on page 3 and settling the entire spoken homily cleanly on pages 1–2.
- **`I6` (House voice, clichés, text-as-agent, digitization jargon):** Removed `"collation details"`, `"optical text"`, all 8 `"electronic text(s)"`, `"Gutenberg 19950"` (replaced with `New York: Benziger Brothers, 1920`), `"Seen through this lens"`, `"anchors"`/`"anchored"`, `"underscores"`, and text-as-agent verbs (`Turns`/`Joins`, `answers`, `binds`, `translates`, `seals`, `halts`, `crowns`) across all 17 `.tex` files (automated regex hygiene check: 0 hits).
- **`I7` (Grammatical splice in `14-concise-commentary.tex`):** Changed `sanctifies "not only on the oblations..."` to `is invoked "not only on the oblations..."`.
- **`I8` (Closing index-like paragraph in `13-concise-themes.tex`):** Replaced the parenthetical `(I)`–`(IV)` index catalog with a crisp 100-word prose transition (`\subsection*{Four Questions Opening the Propers}`) with dual psalm numbering; every paragraph in `13-concise-themes.tex` is `≤ 118 words` (`105, 114, 69, 114, 118, 111, 116, 100`).
- **`I9` (Catena-only reliance for St. Epiphanius and St. Athanasius):** Added explicit disclosure in `sections/09-scope.tex`, `sections/15-concise-apparatus.tex`, and `research/scope.md` that Epiphanius and Athanasius are cited solely via St. Thomas's *Catena Aurea: Luke* (pp. 76–78).
- **`I10` (Refresh `web-edition.toml`, `research/scope.md`, and `research/production-review.md`):** Documented Lasance 1945 OCR pp. 169–173 vs. verified Cummiskey/Lasance passages in `research/scope.md`; regenerated all three PDFs and Pandoc/HTML web editions; refreshed `web-edition.toml` and this log with exact post-remediation counts and SHA-256 digests.

### Minor / Polish Findings (`M1`–`M7`)
- **`M1`:** Tightened `research/interpretations.md` to cite Bernard's own threefold witness (the Angel of the great counsel as internal Witness looking to the heart, the community, and his ministers/superiors) rather than translator footnote wording.
- **`M2`:** Added a one-line pagination note in `research/scope.md` explaining the Dessain 1857 OCR print glitch (`384` for printed page `381`).
- **`M3`:** Added dual `Ps. 85 (86):10`, `Swete, Vol. 2, 1896`, and `(our translation)` for `ho megas` in `sections/02-appointed-text.tex`.
- **`M4`:** Trimmed redundant full-verse Challoner repetitions across `01`, `03`, and `04`–`07` to clause-level quotations while retaining the complete appointed text in `02-appointed-text.tex`.
- **`M5`:** Trimmed duplicated Nativity Preface/*Communicantes* rubric rationale in `02-appointed-text.tex` to a concise operational cue.
- **`M6`:** Updated `propers/verified.md` and `research/context.md` in lockstep with `B1` (`RG 119–122`) and `B2` (removal of `RG 111 c`).
- **`M7`:** Trimmed repeated inline translator/publisher strings in `sections/14-concise-commentary.tex` already recorded in `sections/15-concise-apparatus.tex`.

---

## 3. Typeset PDF, Pagination, Homily, and Web-Edition Verification

- **Three-pass `pdflatex` compilation (workspace scratch build root `.scratch/lanes/c3/build`):** **Zero errors, zero undefined references, zero missing characters, zero overfull boxes across all three PDFs:**
  - **Expansive Study (`main.tex`):** **39 pages** (target 20–50 pp.; completely clean log).
  - **Concise Study (`synthesis.tex`):** **11 pages** (target 10–12 pp.; completely clean log). Physical page 1 settles `inventory`, `overview`, and all four senses (`literal`, `allegorical`, `moral`, `anagogical`). `sections/13-concise-themes.tex` occupies exactly 2 pages (`pp. 4–5`), with every paragraph `≤ 118 words` and `≤ 2` consecutive prose paragraphs per subsection. `sections/14-concise-commentary.tex` interleaves Interpretations I–IV across four cross-proper questions (`pp. 6–10`).
    - *Upstream chronology-table pagination constraint (unchanged, outside leaf ownership):* Because this Mass appoints 9 distinct biblical passages, `tools/proper-chronology annotations --presentation orientation-v4` deterministically emits **20 orientation rows**; `scripts/_proper_chronology.py` triggers compact `chronologypassagetable` only above 24 rows, so the 3-line boilerplate footnote of generated `generated/scriptural-date-location-page.tex` spills from p. 2 onto p. 3 (`chronology:start` = p. 2, `chronology:end` = p. 3). Generated chronology files and shared templates remain untouched.
  - **Parish Homily (`homily.tex`):** **4 pages** (target 4–6 pp.; completely clean log; spoken body cleanly fills pages 1–2 with zero widow spill, `Note on Sources and Delivery` + 8-item `References` fill page 3, generation metadata and rights notice close page 4). Spoken body: **1,538 spoken words** (11.4–12.3 min at 125–135 wpm; 11.8–12.8 min at 120–130 wpm), matching `sections/21-homily-note.tex` verbatim.
- **Pandoc & Site-Renderer Web Audit (`.scratch/lanes/c3/web/`):**
  - `main`: **24,168** rendered words, 16/16 fragment links resolved, 0 raw TeX macros, 0 empty table headers, Markdown SHA-256 `fbd73d8c48078aa8be6198a2ab47cf35ce320b02ffc0383cb500a2522b961d2f`.
  - `synthesis`: **6,031** rendered words, 5/5 fragment links resolved, 0 raw TeX macros, 0 empty table headers, Markdown SHA-256 `226edffd3a7169a64fff41e8df5d4daab9fac924c78421600a2b382e3e0d1cb6`.
  - `homily`: **2,348** rendered words (**1,538** spoken words), 2/2 fragment links resolved, 0 raw TeX macros, 0 empty table headers, Markdown SHA-256 `72df84b33b2c5d43f2733a51460b4a487db6fefeac716a743706ddb5073fa4b2`.

---

## 4. Final Verification Gate Summary (Post-Remediation)

- `tools/proper-chronology record --check` & `annotations --presentation orientation-v4 --check`: **PASS (exit 0)**
- `tools/document-types refresh --leaf gemini/liturgy/roman-rite/1962/propers/temporal/09-most-holy-name-of-jesus`: **PASS (exit 0)**
- `scripts/_proper_study.py source-dispositions --mode source`: **PASS (exit 0)** (59 bindings reconciled 1:1; restricted Binding #4 cleanly at `inspected`)
- `tools/check-proper-components --phase content`: **PASS (exit 0)**
- `tools/check-proper-components --phase artifacts --edition research` (39 pp.) & `--edition homily` (4 pp.): **PASS (exit 0)**
- `tools/check-generation-metadata`: **PASS (exit 0)**
- `tools/document-schema check`: **PASS (exit 0)**
- `tools/check-web-edition`: **PASS (exit 0)**
- `tools/check-content-preflight --edition leaf`: **PASS (exit 0)** (`50 entries, every one used in the body`)
- `tools/check-content-preflight --edition research`: **PASS (exit 0)** (`24 entries, every one used in the body`)
- `tools/check-content-preflight --edition synthesis`: **PASS (exit 0)** (`18 entries, every one used in the body`)
- `tools/check-content-preflight --edition homily`: **PASS (exit 0)** (`8 entries, every one used in the body`)
