# Production Self-Check & Cold-Review Remediation Log

- **Document:** `liturgy/roman-rite/1962/propers/temporal/11-holy-family` (`en-US`, Google Gemini)
- **Occasion:** The Holy Family of Jesus, Mary, and Joseph (*Sanctae Familiae Iesu, Mariae, Ioseph*, second-class Feast of the Lord, no printed Roman station; First Sunday after the Epiphany, Sunday, 10 January 2027, 1962 *Missale Romanum*)
- **Remediation date:** 2026-12-21
- **Status:** Complete three-document publication suite remediated against every Blocking (`B1`–`B7`), Important (`I1`–`I6`), and Minor/Polish (`M1`–`M5`) finding in `research/cold-review.md` (left untouched), recompiled, re-audited, and verified across every mandatory gate (**all exit 0**).

---

## 1. Blind-Reader Cold Review Remediation Log (`B1`–`B7`, `I1`–`I6`, `M1`–`M5`)

### Blocking Findings (`B1`–`B7`)

| ID | Before (Cold-Review Defect) | After (Remediated & Verified On Disk) |
| --- | --- | --- |
| **B1** | Fabricated/conflated Chrysostom Hom. IX quotes (`"I am not one of the monks..."`, `"Hear, I entreat you..."`, `"no demon will dare approach"`) in `03`, `06`, `14`, `20`, `research/interpretations.md`, and `research/source-bindings.toml`. | Replaced every quote across `03`, `06`, `14`, `20`, `research/interpretations.md`, and `research/source-bindings.toml` with verbatim NPNF I.13 text directly verified in `src/sources/works/john-chrysostom/homilies-on-colossians/editions/2026-09-05-ccel-web/passages/9.col-3.16-17.toml` (`"Hearken ye, as many as are worldly, and have the charge of wife and children..."`, `"Hearken, I entreat you, all ye that are careful for this life, and procure books that will be medicines for the soul"`, `"Do all in the Name of the Lord, and all shall be prospered to thee"`, `"If thou chant this incantation with faith, thou wilt drive away both diseases and demons"`). |
| **B2** | Fabricated Guéranger (`pp. 159–161`) and Schuster (`pp. 405–407`) claims (dryness/consolation, 18-year preparation for Calvary, Mary nursing sayings, Schuster p. 407 echoing Basil) and hollow `carrying_author` status for Schuster in Lanes I and IV. | Removed all fabricated claims across `04`, `05`, `07`, `13`, `14`, `research/source-bindings.toml`, and `research/interpretations.md`; bounded Guéranger (`pp. 160–161`) and Schuster (`pp. 406–407`) strictly to what appears on disk (Mary's sorrow/non-comprehension anticipating Calvary; Schuster p. 406's single sentence on *Et erat subditus illis* summing ages 12 to 30). Removed Schuster from `carrying_authors` in `proper-components.toml` Lanes I & IV and updated `09`, `15`, `research/scope.md`, and `research/interpretations.md` to match. |
| **B3** | Unverified vestment sub-range `RG 119–122` cited across 10 locations (`01`, `09`, `10`, `15`, `21`, `propers/verified.md`, `research/context.md`, `research/production-review.md`). | Removed every `RG 119–122` / `(119–122 white)` mention leaf-wide; cited only the verified on-disk chapter span `RG 117–132` (*De coloribus paramentorum*) alongside `RG 72 b` (*Tempus Epiphaniae*) and the 1962 calendar appointment. |
| **B4** | Altered Ambrose quote (`"reputed father"` omitting *Catena Aurea*), altered Cyril Sermon V quote, Cyril *Catena Aurea* pp. 81–82 conflated with Payne Smith Sermon III, Aquinas translator footnote misattributed as Aquinas text (`Bl. Albert` anachronism), and wrong Bede PL 94 locus (`Hom. I.19`, `col. 106–108`) + mountain/valley paraphrase. | Restored verbatim `"His pretended father"` (citing *Catena Aurea* p. 103 alongside `Expositio in Lucam` II.65, noting Bede p. 102's echo); restored verbatim Cyril Sermon V (`"because the divine nature revealed its own wisdom in proportion to the measure of the bodily growth"`); credited `"Oh the depth..."` exclusively to *Catena Aurea* pp. 81–82 and cited Payne Smith Sermon III verbatim (`"we have seen Him Who as God is the Legislator, subject to His own decrees"`); corrected `04-lane` so Aquinas writes `"as appears to some"` while the English Dominican translators identify St. Albert the Great, Alexander of Hales, and St. Bonaventure; corrected Bede PL 94 across `03`, `07`, `08`, `10`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml` to `Homilia XII (In Dominica prima post Epiphaniam), PL 94, cols. 63–68 (specifically cols. 66–67)` reflecting *arcem tanti mysterii* / *ad inferiora conversationis eorum*. |
| **B5** | Backwards `RG 115 b` description in `research/context.md`; 5 overstated contexts in `research/source-bindings.toml`; unbound Ambrose Book VIII (`8-73`); false `author-standing-v1.toml` carrying-author claim for St. Epiphanius in `research/scope.md` and `research/interpretations.md`. | Fixed `RG 115 b` in `research/context.md` (Secret mentions the Son via *Placationis hostiam*/*Deiparae*, triggering *Per eundem*); narrowed all 5 overstated contexts in `research/source-bindings.toml` (`temporal-holy-family-orations` `pp. 39-40`, `rubricae-generales-missalis` exact extracted numbers, `praefationes` OCR running heads `pp. 223-298`, `rg-17` clause `a` + closing rule with `17 b` pointed to `propers.yaml`/`rubrics.yaml`, `cum-nostra` `tit. II nn. 11, 15`); bound `passage.ambrose.expositio-evangelii-secundum-lucam.2026-sophia-scriptura-csel32-latin.8-73` in `source-bindings.toml` and `source-dispositions.toml`; removed Epiphanius from the `author-standing-v1.toml` carrying-author list in `research/scope.md` and `research/interpretations.md`. |
| **B6** | Unlabeled own English translations of Greek/Latin witnesses and adapted Latin propers placed inside quotation marks across `03`–`08`, `13`, and `14`. | Replaced every unlabeled own translation (Swete LXX Prov. 23:24 & Is. 45:15, Jerome `In Isaiam`, Cyril `In Isaiam`, Lapide `In Isaiam`, Athanasius `Ps. 83`, Origen `Hom. in Luc.`, Ambrosiaster `In Col.`) either with clean indirect prose retaining key Latin/Greek terms or explicit `(our translation)` labeling; restored verbatim Lasance (1945) wording or explicit literal-Latin markers wherever quoting Secret, Postcommunion, Offertory, or Communion. |
| **B7** | Numbered `\section{References}` in `10`, `15`, and `21`; unused Bede `Homiliae Evangelii` PL 94 and uncited Lasance (including unused `p. 179`) in `21-homily-note.tex`. | Converted `\section{References}` to unnumbered `\section*{References}` in `sections/10-references.tex`, `sections/15-concise-apparatus.tex`, and `sections/21-homily-note.tex`; deleted Bede `Homiliae Evangelii` PL 94 from `21-homily-note.tex`; explicitly credited Lasance & Walsh (1945, `pp. 181–182, 800–801`) for the Preface and Postcommunion paraphrases and dropped unused `p. 179`. |

### Important Findings (`I1`–`I6`)

| ID | Before | After |
| --- | --- | --- |
| **I1** | Postconciliar `"Communion antiphon"` in `03`, `07`, and `21`. | Replaced all 3 occurrences with `Communion` or `Communion verse` (0 occurrences remaining leaf-wide). |
| **I2** | Lane-recap `\subsection*{Four Interpretive Readings}` (>120 words, name-stacking) in `13-concise-themes.tex`; missing Hebrew psalm numbers in `12-concise-overview.tex`, `02-appointed-text.tex`, and `09-scope.tex`. | Replaced `\subsection*{Four Interpretive Readings}` with `\subsection*{From the Altar Rail to Eternal Tabernacles}` closing pp. 3–4 along the Mass movement (Communion to Postcommunion) and trimmed name-stacking; added Hebrew psalm numbers across `12-concise-overview.tex`, `02-appointed-text.tex`, and `09-scope.tex`. |
| **I3** | House-voice leaks (`"reading"`, `"represents our synthesis"`, speculative compiler-intent claims in `03:4` and `06:6`, `"Anchored in the Name"`, `"lens"`, `"anchors"`, `"underscores"`, `"toolkit"`, text-as-agent verbs). | Replaced `"reading"` with `"interpretation"`; deleted `"represents our synthesis"`; rewrote `03:4` and `06:6` around observable textual juxtapositions (noting `Col. 3:12–17` is shared with the Fifth Sunday after the Epiphany); renamed Interpretation III to `Ordered in the Name` across `01`, `06`, `08`, and `research/interpretations.md`; removed all flagged clichés and text-as-agent verbs. |
| **I4** | Bloated ~1,375-word `21-homily-note.tex` pushing `homily.pdf` to 5 pages. | Condensed `21-homily-note.tex` cleanly to a compact preacher's note citing only the 8 Fathers/Doctors spoken aloud and 10 directly used references, and tightened `20-homily.tex` cleanly to **1,476 spoken words**, bringing `homily.pdf` to a crisp **4 pages** (spoken body balanced cleanly on pp. 1–2; note, references, metadata, and rights notice on pp. 3–4). |
| **I5** | Overbroad `AAS 52 (1960), pp. 597–740` for `RG`/`RGMR`. | Narrowed to `AAS 52 (1960), pp. 597–685 (within pp. 597–740)` across `09`, `10`, `15`, `21`, and `research/context.md`. |
| **I6** | Inaccurate `"Zero storage = 'restricted' artifacts"` statement in `research/scope.md`. | Amended `research/scope.md` to state accurately that 1 bound passage (`AAS 54 [1962], p. 873`) rests on a `storage = "restricted"` PDF artifact with zero restricted bytes reproduced. |

### Minor / Polish Findings (`M1`–`M5`)

| ID | Before | After |
| --- | --- | --- |
| **M1** | Swete LXX CC BY-SA 4.0 omitted `University of Leipzig` in `10` and `15`. | Added `University of Leipzig` alongside `Harvard College Library` and `Digital Divide Data` in `sections/10-references.tex`, `sections/15-concise-apparatus.tex`, and `research/source-bindings.toml`. |
| **M2** | Aquinas `ST` III Gutenberg 19950 inferred `London, 1920` contrary to `edition.toml`. | Replaced with `New York: Benziger Brothers, ed. David McClamrock, Project Gutenberg 19950` across `09`, `10`, `15`, `21`, and `research/source-bindings.toml`. |
| **M3** | Bare `Book VIII` citation for St. Ambrose. | Updated to `Book VIII, §§ 73–79` (`§ 74`, CSEL 32.4:428–429) across `06`, `08`, `10`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, and `research/source-bindings.toml`. |
| **M4** | Unused Athanasius `Ps. 26` locus in bindings/dispositions. | Removed unused `Ps. 26` from the Athanasius binding and disposition (`Ps. 83` only). |
| **M5** | Pre-remediation `web-edition.toml` and `research/production-review.md`. | Recompiled all three PDFs, re-ran Pandoc/Python-Markdown web audit, refreshed `web-edition.toml` (without headless Chromium viewport capture), and logged all verified post-remediation metrics below. |

---

## 2. Post-Remediation Compiled PDFs & Visual / Pagination Audit

All three editions compiled cleanly with 3-pass `pdflatex` (`HOME=/tmp`), **0 LaTeX errors**, **0 undefined references/reruns**, and **0 overfull `\hbox` > 15pt**:

| Edition | Pages | Contract Target | Max Overfull | Pagination & Visual Notes |
| --- | ---: | --- | ---: | --- |
| Expansive Study (`main.tex`) | **39** | 20–50 pp. | 13.68pt | Complete 10-proper texts, element commentary, 4 interpretive lanes, comparison & 5 divergences, chronology, scope, unnumbered references. |
| Concise Comparative Study (`synthesis.tex`) | **10** | 10–12 pp. | 0.00pt | Exact `interpretive-pagination-v1` `.aux` anchors verified visually on rendered PNGs pp. 3–5: `inventory` + `overview` + 4 senses on **p. 1**, `chronology` on **p. 2**, `themes` cleanly balanced on **pp. 3–4**, interleaved `commentary` starting on **p. 5**, unnumbered references. |
| Parish Homily (`homily.tex`) | **4** | 4–6 pp. | 0.00pt | **1,476 spoken words** (10.9–11.8 min at 125–135 wpm; 11.4–12.3 at 120–130 wpm), visually verified across rendered PNGs pp. 1–4: entire spoken homily balanced cleanly on **pp. 1–2** with zero widow spillover; compact preacher's note + 10 directly used unnumbered references + metadata + rights notice on **pp. 3–4**. |

---

## 3. Post-Remediation Web Editions Audit (Pinned Python-Markdown `3.10.3`)

Converted via the repository's `tools/web-edition` pipeline (`product_record`) and audited in HTML/Markdown (without headless Chromium viewport capture); every abbreviation (`RG`, `RGMR`, `AAS`, `PL`, `PG`, `CSEL`, `NPNF`, `LXX`, `ST`, `O.S.B.`, `U.S.C.`, `CC BY-SA 4.0`, `CC BY 4.0`, `CC0 1.0`) verified expanded on first use in each standalone edition:

| Edition | Rendered Words | Fragment Links | Raw TeX / Empty `<th>` | Markdown SHA-256 |
| --- | ---: | :---: | :---: | --- |
| Main (`11-holy-family`) | **25,046** | 65 / 65 | 0 / 0 | `bd2d5da9cd88476336d82b5f8a8833e1143c5a2690a8375766c7a7327954f7da` |
| Synthesis (`11-holy-family-synthesis`) | **5,765** | 18 / 18 | 0 / 0 | `a3a7f044aa0cd5774d48f7fb24c28493234bd3cd03f21a8cec8268140ced5d59` |
| Homily (`11-holy-family-homily`) | **2,496** | 3 / 3 | 0 / 0 | `20f3361df2ab4c688d23058e17454c538e587412af2385209befb72caec57531` |

---

## 4. Full Verification Gate Summary (Post-Remediation — All Exit 0)

1. `tools/proper-chronology record --provider gemini --document liturgy/roman-rite/1962/propers/temporal/11-holy-family --check` — **EXIT 0**
2. `tools/proper-chronology annotations --provider gemini --document liturgy/roman-rite/1962/propers/temporal/11-holy-family --presentation orientation-v4 --check` — **EXIT 0**
3. `tools/document-types refresh --leaf gemini/liturgy/roman-rite/1962/propers/temporal/11-holy-family` — **EXIT 0**
4. `scripts/_proper_study.py source-dispositions --provider gemini --document liturgy/roman-rite/1962/propers/temporal/11-holy-family --mode source` — **EXIT 0** (`59` bound sources reconciled 1:1)
5. 3-pass `pdflatex` compilation (`main.tex` = 39 pp., `synthesis.tex` = 10 pp., `homily.tex` = 4 pp.) — **EXIT 0**
6. `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/propers/temporal/11-holy-family --phase content` and `--phase artifacts --build-root <scratch-build-root>` — **EXIT 0**
7. `tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/1962/propers/temporal/11-holy-family` — **EXIT 0**
8. `tools/document-schema check --leaf gemini/liturgy/roman-rite/1962/propers/temporal/11-holy-family` — **EXIT 0**
9. `tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/propers/temporal/11-holy-family` — **EXIT 0** (`1 eligible, 0 conditional, 0 ineligible.`)
10. `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/propers/temporal/11-holy-family` across all four editions (`--edition leaf` [54/54 refs], `--edition research` [23/23 refs], `--edition synthesis` [21/21 refs], `--edition homily` [10/10 refs]; 59 bound sources, 1 restricted, 0 reproduced) — **ALL FOUR EXIT 0**
