# Production Review — Second Sunday of Advent, Year B (`PC-S02-B`)

- **Canonical leaf:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b`
- **Canonical shared Missal owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md`
- **Workflow run:** `proper-study` v20 (`run_id`: `573c2841e0ad0156`; workflow digest `81d5ea24d5b46f918fcf703ca2c7f13dd9b7154fa34b674219fac23785449f64`; seed commit `54efa3298667920f0a232c4ecc542e2b9e4b7f57`)
- **Stage completed:** `install-publication` (iteration `0`, source/HTML mode — no print export requested)
- **Occurrence verified:** Sunday, `2026-12-06` (Liturgical Year 2026–2027, Sunday Cycle B / Weekday Cycle I; Dioceses of the United States of America; fixed-date Optional Memorial of St. Nicholas omitted without commemoration under NUALC nn. 5, 14, 40, 44, 59–60 and IGMR n. 355)
- **Homily audience:** `adult parish assembly`
- **Appointed text completeness:** `rights-limited`
- **Validation date:** `2026-12-01` (UTC; research, initial authoring, and iteration `0` reviews completed `2026-11-30`)

---

## 1. Upstream Review Closure and Iteration Ledger

All five independent cold review stages passed with zero standing blocking findings and zero escalations (recorded in `evaluations/blocking-findings-v1.toml`):

| Review Stage | Iterations | Final Disposition | Standing Non-Blocking Record | Sealed Input Files | Sealed `review_inputs` SHA-256 |
| :--- | :---: | :---: | :--- | :---: | :--- |
| `research-review` (`proper-study-v5`, source mode) | 0–3 | `PASS` (iter `3`) | 2 advisories (`RES-012`, `RES-013`), 1 observation | 1,920 | `9b93164c69de7573ebb304ca29260c05b24ce4dc9a4204ffd2f61717b38342a5` |
| `study-review` (source mode) | 0–2 | `PASS` (iter `2`) | 1 accepted (`STU-011`), 4 advisories (`STU-001`–`STU-004`), 2 observations | 20 | `ef1bd172a93ba3da34f64be2753a348e4df7d76e9f423121f9d44e677c04a54e` |
| `synthesis-review` (source mode) | 0–4 | `PASS` (iter `4`) | 1 accepted (`SYN-013`), 0 advisories, 3 observations | 12 | `23426171783b21c808e6b3ca990b4e167b799fd72d5f2cb4d88159ffe3f539bd` |
| `homily-review` (source mode) | 0–3 | `PASS` (iter `3`) | 1 advisory (`HOM-007`), 0 observations | 7 | `e72ebe8a56ac7e3c7ef6737138259df6dd1f3f7308482a6fb1287342bc7cd83f` |
| `web-review` (source mode) | 0–1 | `PASS` (iter `1`) | 0 advisories, 2 observations | source + web | `e68c47dec1dc59ccb23c355d07ea4718f727f9909ec862ee855c3a5ae8effedb` |

### Summary of Upstream Revision Cycles

- **Research and source registration (`research` / `source-registration` iters 0–3, `research-review` iters 0–3):** Iter 0 (`CHANGES_REQUIRED`: 5 blocking, 1 advisory) and iter 1 (`CHANGES_REQUIRED`: 3 blocking, 2 advisories) were repaired and passed at iter 2 (`PASS`: 0 blocking, 1 advisory `RES-011`). Following `study-review` iter 0 (which routed 4 research-owned defects `STU-001`–`STU-004` back to `research`), iter 3 synchronized primary-source bounds across `research/interpretations.md`, `research/scope.md`, `research/source-bindings.toml` (142 bindings), and `research/source-dispositions.toml` (146 rows), verified 17 same-family external dependencies in `research/review-dependencies.toml`, and passed cold `research-review` iter 3 (`PASS`: 0 blocking, 2 advisories `RES-012`–`RES-013`, 1 observation). Research inputs remained untouched through the subsequent post-`web-review` repair cycle.
- **Expansive study (`author-study` iters 0–2, `study-review` iters 0–2):** Iter 0 returned `CHANGES_REQUIRED` (8 blocking: 4 research-owned `STU-001`–`STU-004` and 4 study-owned `STU-005`–`STU-008`; 2 advisories `STU-009`–`STU-010`). After research iter 3 passed, `author-study` iter 1 synchronized all study sections with repaired research and passed `study-review` iter 1 (`PASS`: 0 blocking, 4 advisories `STU-001`–`STU-004`, 2 observations). Following `build-artifacts` iter 0, `artifact-gates` iter 0, and `generate-web` iter 0, cold `web-review` iter 0 returned `CHANGES_REQUIRED` with two study-owned blocking findings (`WEB-001` on `Appendix~\ref{sec:date-location}` and `WEB-002` on internal production/audit phrasing across six sections) plus 2 observations. `author-study` iter 2 surgically repaired `WEB-001` and `WEB-002` across `sections/10-opening.tex`, `sections/20-appointed-texts.tex`, `sections/30-detailed-commentary.tex`, `sections/60-lane-incarnate-word.tex`, `sections/80-liturgical-resolution.tex`, and `sections/90-scope.tex` without altering research files, manifests, generated files, or companion sections, and passed cold `study-review` iter 2 (`PASS`: 0 blocking, 1 accepted `STU-011` on inherited Nah. 1:9 wording matching `SYN-013`, 4 advisories `STU-001`–`STU-004`, 2 observations).
- **Concise study (`derive-synthesis` iters 0–4, `synthesis-review` iters 0–4):** Iter 0 (`CHANGES_REQUIRED`: 5 blocking, 2 advisories), iter 1 (`CHANGES_REQUIRED`: 2 blocking, 1 advisory), and iter 2 (`CHANGES_REQUIRED`: 1 blocking `SYN-011`, 1 advisory `SYN-012`) converged cleanly in iter 3, passing `synthesis-review` iter 3 (`PASS`: 0 blocking, 1 accepted `SYN-013`, 3 observations). Following `study-review` iter 2, `derive-synthesis` iter 4 audited all five concise sections and live web conversion against the updated expansive study, verified zero defects and zero drift, preserved `sections/synthesis/*.tex` byte-exact, and passed cold `synthesis-review` iter 4 (`PASS`: 0 blocking, 1 accepted `SYN-013`, 0 advisories, 3 observations).
- **Standalone homily (`derive-homily` iters 0–3, `homily-review` iters 0–3):** Iter 0 (`CHANGES_REQUIRED`: 3 blocking, 2 advisories) and iter 1 (`CHANGES_REQUIRED`: 1 blocking `HOM-006`) were repaired cleanly in iter 2, passing `homily-review` iter 2 (`PASS`: 0 blocking, 1 advisory `HOM-007`). Following `synthesis-review` iter 4, `derive-homily` iter 3 audited both homily sections and live web conversion against both reviewed studies, verified zero defects and zero drift, preserved `sections/homily/*.tex` byte-exact, and passed cold `homily-review` iter 3 (`PASS`: 0 blocking, 1 carried advisory `HOM-007`, 0 observations).

---

## 2. Three Declared Source Outputs and Measured Word Counts

One canonical `publication.toml` leaf (`type = "proper-study-v1"`) with schema-2 `proper-components.toml` (`appointed_text_completeness = "rights-limited"`, `format_contract = "propers-format-v1"`, `presentation_contract = "interpretive-pagination-v1"`, `authority_contract = "authority-standing-v1"`, `chronology_presentation = "orientation-v3"`) owns all twelve appointed elements, three interpretive lanes (`penitential-highway-confession`, `two-advents-mercy-judgment`, `incarnate-word-catholic-gathering`), shared `generation-metadata.tex` (`gemini-4-neon`, `effort=high`), `web-edition.toml` (`eligibility = "eligible"`), and all three declared outputs:

### 2.1 Expansive Study (`main.tex` — bare document ID)

| Component Key | File | Words (`wc -w`) | Role |
| :--- | :--- | :---: | :--- |
| `opening` | `sections/10-opening.tex` | 988 | Opening framing, `\hyperref[sec:date-location]{Scriptural Date and Location}` link, and complete 12-part `maptable` |
| `appointed-text` | `sections/20-appointed-texts.tex` | 2,469 | Standing study-English notice, Clementine Vulgate and Douay–Rheims study texts, rights-safe Missal locators, and 12 unique `\label{proper-<element-key>}` anchors |
| `proper-treatment` | `sections/30-detailed-commentary.tex` | 3,313 | Passage-by-passage literal, textual, and patristic/Doctoral exposition |
| `lane-penitential-highway` | `sections/40-lane-penitential-highway.tex` | 1,692 | Interpretation 1: *Confession of Sin as the Justice That Clears the Lord's Highway* (`fourSenses`; carrying authors: Augustine of Hippo, Bede, John Chrysostom, Leo the Great) |
| `lane-two-advents` | `sections/50-lane-two-advents.tex` | 1,811 | Interpretation 2: *One Lord in Two Comings: The Humble Shepherd and the Judge of the Renewed Cosmos* (`fourSenses`; carrying authors: Jerome, Gregory the Great, Augustine of Hippo, Cyril of Jerusalem, Robert Bellarmine) |
| `lane-incarnate-word` | `sections/60-lane-incarnate-word.tex` | 1,692 | Interpretation 3: *One Spirit, One Incarnate Son, and One Church Gathered from East and West* (`fourSenses`; carrying authors: Cyril of Alexandria, Thomas Aquinas, Bede, Ambrose of Milan) |
| `comparison` | `sections/70-comparison.tex` | 621 | Concluding cross-interpretation comparison and `comparisontable` |
| `chronology-appendix` | `generated/scriptural-date-location.tex` | generated | Generated `orientation-v3` table and evidence notes (`\label{sec:date-location}`) |
| `liturgical-resolution` | `sections/80-liturgical-resolution.tex` | 838 | `Appendix: Liturgical Resolution` and controlled semantic branches |
| `scope-qualifications` | `sections/90-scope.tex` | 868 | `Appendix: Scope and Qualifications` |
| `references` | `sections/95-references.tex` | 927 | `\section*{References}` (16 entries) |

- **Expansive substantive exposition (`10`, `30`, `40`, `50`, `60`, `70`):** **10,117 words** (`wc -w`, including markup and tables).
- **All authored expansive sections (`10`–`95`):** **15,219 words** (`wc -w`).

### 2.2 Concise Study (`synthesis.tex` — `-synthesis`)

| Component Key | File | Words (`wc -w`) | Role & Presentation Markers |
| :--- | :--- | :---: | :--- |
| `concise-inventory` | `sections/synthesis/10-inventory.tex` | 265 | Opening 12-part inventory (`triptych:concise:inventory:start`/`:end`) |
| `concise-overview` | `sections/synthesis/20-overview.tex` | 265 | Four-row overview (`triptych:concise:overview:start`, `:sense:literal`, `:sense:allegorical`, `:sense:moral`, `:sense:anagogical`, `:overview:end`) |
| `concise-chronology` | `generated/scriptural-date-location-page.tex` | generated | Generated `orientation-v3` `Scriptural Date and Location` sheet (`triptych:concise:chronology:start`/`:end`; references `research/chronology-annotations.tex` and `research/chronology-table.tex`) |
| `concise-themes` | `sections/synthesis/30-themes.tex` | 1,259 | *The Propers: Themes and Movement* (`triptych:concise:themes:start`/`:end`) |
| `concise-commentary` | `sections/synthesis/40-commentary.tex` | 3,419 | Standalone interleaved commentary across cross-proper questions and `comparisontable` (`triptych:concise:commentary:start`) |
| `concise-apparatus` | `sections/synthesis/90-apparatus.tex` | 1,018 | Concise `Appendix: Scope and Qualifications` and `\section*{References}` (15 entries) |

- **Concise substantive prose (`10`, `20`, `30`, `40`):** **5,208 words** (`wc -w`; themes and commentary `30` + `40`: **4,678 words**).
- **All authored concise sections (`10`–`90`):** **6,226 words** (`wc -w`).

### 2.3 Standalone Homily (`homily.tex` — `-homily`)

| Component Key | File | Words (`wc -w`) | Role |
| :--- | :--- | :---: | :--- |
| `homily-spoken` | `sections/homily/10-homily.tex` | 1,471 | Continuous verbatim spoken homily for an adult parish assembly inside `\begin{properhomily}` (15 paragraphs; no headings, footnotes, outlines, or inline apparatus) |
| `homily-note` | `sections/homily/90-note.tex` | 1,993 | Terminal `Note on Sources and Delivery` and `\section*{References}` (13 entries) |

- **Audience, spoken count, and pace estimate:** Adult parish assembly; **1,471 spoken words** (`1,471` `wc -w` tokens across 15 paragraphs), yielding an estimated speaking duration of **10.5 to 11.8 minutes** at an unhurried parish pace of 125–140 words per minute (about **11.3 minutes** at 130 wpm). This is a word-count pace estimate, not a timed human delivery or audible rehearsal. Concludes as spoken preaching without composing a new liturgical prayer.
- **Decisive textual detail (exegetical turn):** Placing Mark 1:4–5 beside Mark 1:8 (John preaching repentance unto forgiveness in water that cannot remit sin, pointing to the Spirit-Baptizer) together with St. Augustine's direct link at Ps. 85 (Vg. 84):12, 14 (honest confession as truth springing out of fallen earth and forerunner-justice clearing John's road) and set beside 2 Pet. 3:8–14 and *Placare, Domine*'s renunciation of human merit overturns the assumption that Advent means proving oneself worthy before God arrives, leading to candid confession, trust in unmerited mercy, and renewed peace.
- **Combined total across all 17 authored `.tex` files:** **24,909 words** (`wc -w`).
- **Rendered print page counts:** Not applicable — this is a source/HTML run (`--mode source`) with no print export requested; no PDFs, auxiliary build logs, Poppler outputs, raster receipts, `research/artifacts.json`, or installed PDF mirrors were created or reviewed.

---

## 3. Source Validation and Recorded Source Identities (`build-artifacts`, Iteration 1)

Re-validated all three declared outputs (`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b`, `...-synthesis`, and `...-homily`) under one `publication.toml` owner in source/HTML mode following the `WEB-001` / `WEB-002` study repairs and fresh dependent cold reviews (`study-review` iter `2`, `synthesis-review` iter `4`, `homily-review` iter `3`), without modifying any sealed upstream prose, evidence, manifest, chronology, generated, or source-library file.

### Automated Validation Checks

All source, schema, component, chronology, metadata, and seal-integrity checks passed with exit code `0`:

- `tools/document-schema check --provider gemini --document liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b --phase content --run-gates` — `PASS` (`1 documents, 3 outputs: 0 content schema errors`, passing all three owning external gates: `generation` [1 canonical record], `proper-components` [1 manifest valid], and `proper-content` [`tools/check-content-preflight`: 142 bindings valid, 59 restricted sources non-reproduced, 1 unquoted source unquoted, 7 scriptural elements / 14 corpus assertions / 11 orientation rows current, 24 reader-facing files clear of `house-voice`, 143 headings/labels clear of structural meta-labels, 44 of 44 reference entries used, 3 lanes with all 4 senses]).
- `tools/document-schema identities --provider gemini --document liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b` — `PASS` (`status: "ok"`).
- `python3 scripts/_proper_study.py check --provider gemini --document liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b --date 2026-12-06 --phase artifacts --require-presentation --require-format --require-authority --require-orientation --require-orientation-v3 --mode source` — `PASS`.
- `tools/tpt document-types refresh --check --leaf gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b` — `PASS` (`current`).
- `tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b` — `PASS` (`1 canonical record(s), 0 inherited record(s)`).
- `tools/check-web-edition --provider gemini --document liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b` — `PASS` (`1 eligible, 0 conditional, 0 ineligible`).
- **Upstream review seal integrity:** Live `scripts/_proper_study.py seal` outputs for `research` (`proper-study-v5`, `--mode source`), `study`, `synthesis`, and `homily` verified 100% byte-identical against the accepted `review_inputs` records of `research-review` (iter `3`), `study-review` (iter `2`), `synthesis-review` (iter `4`), and `homily-review` (iter `3`) after updating `research/production-review.md` (`production-review.md` is excluded as an operational record from review and source-identity seals).

### Recorded Source Identities (`tools/document-schema identities`)

| Scope / Output | Entrypoint / Role | SHA-256 | Inputs |
| :--- | :--- | :--- | :---: |
| `content` | Canonical source graph (`src/common/*`, entrypoints, generated pages, sections, manifests, `web-edition.toml`) | `2d9957c31ac0a9852928f2366c264478122e1f4906cc9d3d3d86117a17053115` | 31 |
| `evidence` | Audit, binding metadata, and controlling source-record ancestry (unchanged from iter `0`) | `e4a9be3128d25ea63d9a41f87f866ef717079254d0aa9e2cfe1ab00a287f7e42` | 332 |
| `render` | Content plus shared typesetting, schema, projection, and conversion inputs | `e499846bf91c06967a8be4843bba344d643bcebcea4d33aa560b761431b9e118` | 1,816 |
| `outputs.canonical` | `main.tex` (bare document ID) | `0add1c430b665457c975d7ae167e7228abbc04365301c4df72cf6b35eeec6419` | 2,105 |
| `outputs.synthesis` | `synthesis.tex` (`-synthesis`) | `d089b042ed58509ba23da9eb79eb3cc3b1b0ea0e9f9678d8c90b8e5b6460bcba` | 2,105 |
| `outputs.homily` | `homily.tex` (`-homily`) | `0f4a09fcdaf313e568332833973fd1a33a496b318985838c6145360ced9fe910` | 2,105 |

---

## 4. Source Limits, Rights Bounds, and Remaining Limitations

1. **Rights discipline (`rights-limited`):** Zero copyrighted ICEL 2011 U.S. English Missal texts, protected modern Latin prayer bodies of the *Missale Romanum* (2002/2008), or copyrighted CCD/NABRE and Revised Grail / Abbey Psalms U.S. Lectionary texts are reproduced or closely paraphrased. English Scripture quotations use public-domain Douay–Rheims (Challoner) explicitly labeled as non-proclaimed study English, with Sixto-Clementine Vulgate Latin and public-domain Brenton Septuagint, KJV, and 1895 Revised Version textual controls. Old Gelasian prayers (*Festinantes*, Wilson 1894, p. 219; *Placare, Domine*, p. 214) are marked strictly as historical antecedents, and the revised Gregorian Hadrianum *Ad complendum* (*Repleti cibo*, Wilson 1915, p. 113) is never substituted for the modern Prayer after Communion.
2. **Reception boundaries and attribution controls:** Medieval and modern liturgical commentators (Rupert of Deutz, Sicard of Cremona, Honorius Augustodunensis, William Durandus, Dom Prosper Guéranger, and Blessed Alfredo Ildefonso Schuster) are cited solely on the three texts shared with the postconciliar Advent II Mass (*Populus Sion*, *Placare, Domine*, and *Ierusalem, surge*), with zero non-shared elements imported. Bounded negative results (no complete patristic commentary on Baruch in consulted editions; Origen's *Homilies on Ezekiel* 13.2 quoting Isa. 51:17 rather than Bar. 5:5; excluded Ordinary Time *Omnipotens et misericors Deus* passages; Greek catena attribution cautions on Cyril of Alexandria's Sermon 6 weighed beside Chrysostom's Homily X.3 against Syriac Sermons 10–11; Jerome *Ep.* 57 mediated via *Catena Aurea*) remain explicitly disclosed in `sections/90-scope.tex`, `sections/synthesis/90-apparatus.tex`, and `sections/homily/90-note.tex`.
3. **Open printed-book collation boundaries:** Direct verification against printed official liturgical books remains open for the December 6, 2026 entry of the USCCB *Liturgical Calendar 2027*, U.S. Lectionary Nos. 5 and 174, OLM (1981) n. 5 (p. 6), printed 2002/2008 *Missale Romanum* altar-book correspondence for *Dominica II Adventus*, modern *Populus Sion*, *Ierusalem, surge*, *Repleti cibo*, Preface I of Advent (heading, date-boundary rubric, and body), the optional Solemn Blessing for Advent, uncollated GIRM norms, and a standalone edition of St. Jerome's *Epistula* 57.
4. **Non-blocking standing records:** Two accepted non-misleading secondary-quotation slips (`STU-011` and `SYN-013`), seven minor advisories (`RES-012`, `RES-013`, `STU-001`–`STU-004`, `HOM-007`), and eight non-blocking observations (six upstream plus two `web-review` iteration `1` observations on shared chronology-projection and guidance files outside this leaf's authored prose) remain recorded in `evaluations/blocking-findings-v1.toml`; zero blocking findings and zero escalations stand from any of the five cold reviews.
5. **Explicit identity and review-scope limitations:** Source identity does not establish semantic or rendered review acceptance; evidence identity covers audit/binding metadata and controlling source-record ancestry rather than external witness payload verification. Independent cold web review covered the canonical expansive study conversion in a standalone preview wrapped with `site.css` and `publication-reader.css` (without the full `tools/public-alpha` site toolbar/JS navigation installed at review time); the `-synthesis` and `-homily` companion readers pass all converter fidelity checks (`3 reader output(s), 0 figure(s)`) and remain converter-verified only. No print PDF export or print visual review has been built or claimed.

---

## 5. Canonical Web Conversion, Independent Cold Web Review, and Publication Installation (`generate-web` Iter 1, `web-review` Iter 1, `install-publication` Iter 0)

### 5.1 Artifact Gates and Canonical Web Conversion (`artifact-gates` Iter 1, `generate-web` Iter 1 — `PASS`)

- **`artifact-gates` (iteration `1` — `PASS`):** Confirmed source output contract, live document-type assembly, and byte-exact parity across all four upstream cold-review seals (`research-review` iter `3`, `study-review` iter `2`, `synthesis-review` iter `4`, `homily-review` iter `3`).
- **Committed source revisions (`uncommitted: false` across all three declared outputs):**
  - Canonical expansive study: commit `b4310c75188369cadc611f70511baafed650d38c` (derived revision `2026-12-01T00:59:41Z`).
  - Concise study (`-synthesis`) and standalone homily (`-homily`): commit `c4d4382227a45905437d976e82228f8cb0a16813` (derived revision `2026-11-30T23:21:18Z`).
- **Reviewed web conversion and receipt:** Converted `build/web/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b.md` (`551` lines, `114,860` bytes; SHA-256 `623c8b5033ee198708c2efe5493942bad19df39d882ac19c926bd931c8450901`) and recorded the matching receipt in `research/web-artifact.json` via `scripts/_proper_study.py snapshot-web`.

### 5.2 Independent Cold Web Review (`web-review`, Iteration 1 — `PASS`, `0` Blocking / `0` Advisory Findings)

- **Scope and method:** Independent cold review of `build/web/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b.md` (`sha256:623c8b5033ee198708c2efe5493942bad19df39d882ac19c926bd931c8450901`, matching `research/web-artifact.json` and sealed `REVIEW_INPUTS`) compared word-for-word against canonical TeX sources (`main.tex`, `sections/10`–`95`, expanded `generated/scriptural-date-location.tex`, `research/chronology-table.tex`, and `research/chronology-annotations.tex`), retrieved Scripture, and rights-limited records; rendered HTML under locked `Markdown==3.10.3` (`scripts/_markdown_render.py` and `scripts/_web_reader_markup.py`); and inspected a standalone headless Chromium preview with `release/public-alpha/assets/site.css` and `src/web/browser/shared/publication-reader.css` across `1280px`, `760px`, `500px`, and `375px` viewports.
- **Verified findings and checks:** Confirmed full closure of both iteration `0` blocking findings (`WEB-001`: all 3 chronology links render cleanly as `[Scriptural Date and Location](#sec:date-location)` with zero `Appendix 8` instances; `WEB-002`: zero occurrences of `offline`, audit-tag `lead`, `page-image`, or `visual confirmation` across `sections/10`, `20`, `30`, `60`, `80`, and `90`); `18,361/18,361` word parity (`0` diff hunks); `57` unique-ID headings (`H1`–`H3`); all `12` schema-2 `#proper-*` anchors and `3` `#lane-*` anchors; semantic four-senses `<dl>` lists across all three interpretations; `4` clean tables and `9` blockquotes without TeX debris, literal backslashes, empty/nested bold, or exposed model/run metadata; all `14` internal links plus the CC BY 4.0 link resolving cleanly; exact derived revision timestamp (`2026-12-01T00:59:41Z`) and verbatim `\TriptychRightsNotice` colophon; zero page-level horizontal overflow across `1280px`/`760px`/`500px`/`375px` and clean stacked reflow of `#sec:date-location` at `760px`/`375px`. Recorded `0` blocking findings, `0` advisory findings, and `2` non-blocking observations outside this leaf's authored prose.

### 5.3 Publication Installation and Pre-Checkpoint Verification (`install-publication`, Iteration 0)

1. **Fresh conversion parity confirmed:** Re-converting the canonical expansive study from current committed sources into isolated scratch reproduced `build/web/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b.md` byte-for-byte (`sha256:623c8b5033ee198708c2efe5493942bad19df39d882ac19c926bd931c8450901`, `0` byte differences, matching `research/web-artifact.json`).
2. **Inspection recorded in `web-edition.toml`:** Added only `inspected = "2026-12-01"`, `inspected_by`, and `inspection` recording the passed cold `web-review` iteration `1` (exact conversion SHA-256, method, viewports, standalone preview limit, and companion converter-verified-only status), leaving `schema`, `record_type`, `document`, `eligibility`, `blocking_constructs`, and `reviewed` completely untouched and adding no unreviewed `[companions.*]` tables.
3. **Three per-publication alpha release records created (`tools/release-bindings add-publication`):**
   - `release/publications/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b.json`
   - `release/publications/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b-synthesis.json`
   - `release/publications/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b-homily.json`
   Each records only `status = "alpha"` and `authorization = "perpetual-public-repository-2026"`, with `schema_version = 1`, output `id`, and `catalog = "library/novus-ordo-liturgy.md"` derived by `scripts/_document_schema.py`.
4. **Catalog wired (`library/novus-ordo-liturgy.md`):** Updated only the `Gemini` cell of row `**Second Sunday of Advent**` with `Year B: [Full Study Guide] · [Synthesis] · [Homily]` HTML reader links in manifest order (zero absent PDF links, zero extra companion rows, ChatGPT/Claude cells and all other rows preserved untouched) and added the single provider-qualified canonical marker `<!-- triptych-publication-id: gemini:liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b -->`.
5. **Pre-checkpoint validations passed (exit `0` prior to browser-products recording):**
   - `tools/document-schema check --provider gemini --document ... --phase content --run-gates` — `1 documents, 3 outputs: 0 content schema errors`.
   - `tools/document-schema identities --provider gemini --document ...` — `status: "ok"`, `render` SHA-256 `e499846bf91c06967a8be4843bba344d643bcebcea4d33aa560b761431b9e118` unchanged.
   - `scripts/_edition_revision.py show` — `uncommitted: false` on canonical (`b4310c7518`, `2026-12-01T00:59:41Z`), `-synthesis`, and `-homily` (`c4d4382227`, `2026-11-30T23:21:18Z`).
   - `tools/tpt check-web-edition --provider gemini --document ...` — `1 eligible, 0 conditional, 0 ineligible`.
   - `tools/tpt web-edition check --leaf gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b` — `3 reader output(s), 0 figure(s)`.
   - `tools/tpt document-library check --provider gemini --document ...` — `1 work, 1 document, 3 issues`, `3/3` titles verified against current source declarations, browser model replayed, `0` drift.
   - `python3 scripts/_proper_study.py check --provider gemini --document ... --date 2026-12-06 --phase publication --require-presentation --require-format --require-authority --require-orientation --require-orientation-v3 --mode source` — `PASS`.
6. **Final mechanical checkpoint sequence (executed immediately after finalizing this file):** Because `research/production-review.md` lies inside `src/gemini/` and enters the canonical input keys of `src/sources/inventories/gemini-publications-v1.toml` and multiple browser-product families, this audit file is finalized prior to refreshing `gemini-publications-v1.toml` (`tools/tpt source-inventory refresh` + `check`), recording and verifying complete two-cold-build browser products (`tools/browser-products record` + `check`), refreshing scoped release bindings (`tools/tpt release-bindings refresh --adopt-new-site-sources` + `make check-release-bindings`), and verifying all five terminal `publication-gates` checks and all five review seals against `state.json`. Those final mechanical checkpoint outcomes are verified and reported directly in the `install-publication` stage result rather than claimed prospectively here. No print export was requested and no PDF was built, installed, or tracked.
