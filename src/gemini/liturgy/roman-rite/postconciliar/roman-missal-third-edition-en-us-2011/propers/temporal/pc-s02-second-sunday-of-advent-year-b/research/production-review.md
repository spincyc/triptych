# Production Review — Second Sunday of Advent, Year B (`PC-S02-B`)

- **Canonical leaf:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b`
- **Canonical shared Missal owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md`
- **Workflow run:** `proper-study` v20 (`run_id`: `573c2841e0ad0156`; workflow digest `81d5ea24d5b46f918fcf703ca2c7f13dd9b7154fa34b674219fac23785449f64`; seed commit `54efa3298667920f0a232c4ecc542e2b9e4b7f57`)
- **Stage completed:** `build-artifacts` (iteration `0`, source/HTML mode — no print export requested)
- **Occurrence verified:** Sunday, `2026-12-06` (Liturgical Year 2026–2027, Sunday Cycle B / Weekday Cycle I; Dioceses of the United States of America; fixed-date Optional Memorial of St. Nicholas omitted without commemoration under NUALC nn. 5, 14, 40, 44, 59–60 and IGMR n. 355)
- **Homily audience:** `adult parish assembly`
- **Appointed text completeness:** `rights-limited`
- **Validation date:** `2026-11-30`

---

## 1. Upstream Review Closure and Iteration Ledger

All four upstream independent cold review stages passed with zero standing blocking findings and zero escalations (recorded in `evaluations/blocking-findings-v1.toml`):

| Review Stage | Iterations | Final Disposition | Standing Non-Blocking Record | Sealed Input Files | Sealed `review_inputs` SHA-256 |
| :--- | :---: | :---: | :--- | :---: | :--- |
| `research-review` (`proper-study-v5`, source mode) | 0–3 | `PASS` (iter `3`) | 2 advisories (`RES-012`, `RES-013`), 1 observation | 1,920 | `9b93164c69de7573ebb304ca29260c05b24ce4dc9a4204ffd2f61717b38342a5` |
| `study-review` (source mode) | 0–1 | `PASS` (iter `1`) | 4 advisories (`STU-001`–`STU-004`), 2 observations | 20 | `7f4e9dc87f37bfc458586ca718a6041bc15f79808c994469172bf06f29162711` |
| `synthesis-review` (source mode) | 0–3 | `PASS` (iter `3`) | 1 accepted (`SYN-013`), 0 advisories, 3 observations | 12 | `23426171783b21c808e6b3ca990b4e167b799fd72d5f2cb4d88159ffe3f539bd` |
| `homily-review` (source mode) | 0–2 | `PASS` (iter `2`) | 1 advisory (`HOM-007`), 0 observations | 7 | `e72ebe8a56ac7e3c7ef6737138259df6dd1f3f7308482a6fb1287342bc7cd83f` |

### Summary of Upstream Revision Cycles

- **Research and source registration (`research` / `source-registration` iters 0–3, `research-review` iters 0–3):** Iter 0 (`CHANGES_REQUIRED`: 5 blocking, 1 advisory) and iter 1 (`CHANGES_REQUIRED`: 3 blocking, 2 advisories) were repaired and passed at iter 2 (`PASS`: 0 blocking, 1 advisory `RES-011`). Following `study-review` iter 0 (which routed 4 research-owned defects `STU-001`–`STU-004` back to `research`), iter 3 synchronized primary-source bounds across `research/interpretations.md`, `research/scope.md`, `research/source-bindings.toml` (142 bindings), and `research/source-dispositions.toml` (146 rows), verified 17 same-family external dependencies in `research/review-dependencies.toml`, and passed cold `research-review` iter 3 (`PASS`: 0 blocking, 2 advisories `RES-012`–`RES-013`, 1 observation).
- **Expansive study (`author-study` iters 0–1, `study-review` iters 0–1):** Iter 0 returned `CHANGES_REQUIRED` (8 blocking: 4 research-owned `STU-001`–`STU-004` and 4 study-owned `STU-005`–`STU-008`; 2 advisories `STU-009`–`STU-010`). After research iter 3 passed, `author-study` iter 1 synchronized all study sections with repaired research and cleared all carried study findings and advisories, passing `study-review` iter 1 (`PASS`: 0 blocking, 4 advisories `STU-001`–`STU-004`, 2 observations).
- **Concise study (`derive-synthesis` iters 0–3, `synthesis-review` iters 0–3):** Iter 0 (`CHANGES_REQUIRED`: 5 blocking, 2 advisories), iter 1 (`CHANGES_REQUIRED`: 2 blocking, 1 advisory), and iter 2 (`CHANGES_REQUIRED`: 1 blocking `SYN-011`, 1 advisory `SYN-012`) converged cleanly in iter 3, passing `synthesis-review` iter 3 (`PASS`: 0 blocking, 1 accepted finding `SYN-013` on inherited Nah. 1:9 wording, 3 observations).
- **Standalone homily (`derive-homily` iters 0–2, `homily-review` iters 0–2):** Iter 0 (`CHANGES_REQUIRED`: 3 blocking, 2 advisories) and iter 1 (`CHANGES_REQUIRED`: 1 blocking `HOM-006`) were repaired cleanly in iter 2, passing `homily-review` iter 2 (`PASS`: 0 blocking, 1 advisory `HOM-007`).

---

## 2. Three Declared Source Outputs and Measured Word Counts

One canonical `publication.toml` leaf (`type = "proper-study-v1"`) with schema-2 `proper-components.toml` (`appointed_text_completeness = "rights-limited"`, `format_contract = "propers-format-v1"`, `presentation_contract = "interpretive-pagination-v1"`, `authority_contract = "authority-standing-v1"`, `chronology_presentation = "orientation-v3"`) owns all twelve appointed elements, three interpretive lanes (`penitential-highway-confession`, `two-advents-mercy-judgment`, `incarnate-word-catholic-gathering`), shared `generation-metadata.tex` (`gemini-4-neon`, `effort=high`), `web-edition.toml` (`eligibility = "eligible"`), and all three declared outputs:

### 2.1 Expansive Study (`main.tex` — bare document ID)

| Component Key | File | Words (`wc -w`) | Role |
| :--- | :--- | :---: | :--- |
| `opening` | `sections/10-opening.tex` | 950 | Opening framing and complete 12-part `maptable` |
| `appointed-text` | `sections/20-appointed-texts.tex` | 2,441 | Standing study-English notice, Clementine Vulgate and Douay–Rheims study texts, rights-safe Missal locators, and 12 unique `\label{proper-<element-key>}` anchors |
| `proper-treatment` | `sections/30-detailed-commentary.tex` | 3,286 | Passage-by-passage literal, textual, and patristic/Doctoral exposition |
| `lane-penitential-highway` | `sections/40-lane-penitential-highway.tex` | 1,692 | Interpretation 1: *Confession of Sin as the Justice That Clears the Lord's Highway* (`fourSenses`; carrying authors: Augustine of Hippo, Bede, John Chrysostom, Leo the Great) |
| `lane-two-advents` | `sections/50-lane-two-advents.tex` | 1,811 | Interpretation 2: *One Lord in Two Comings: The Humble Shepherd and the Judge of the Renewed Cosmos* (`fourSenses`; carrying authors: Jerome, Gregory the Great, Augustine of Hippo, Cyril of Jerusalem, Robert Bellarmine) |
| `lane-incarnate-word` | `sections/60-lane-incarnate-word.tex` | 1,699 | Interpretation 3: *One Spirit, One Incarnate Son, and One Church Gathered from East and West* (`fourSenses`; carrying authors: Cyril of Alexandria, Thomas Aquinas, Bede, Ambrose of Milan) |
| `comparison` | `sections/70-comparison.tex` | 621 | Concluding cross-interpretation comparison and `comparisontable` |
| `chronology-appendix` | `generated/scriptural-date-location.tex` | generated | Generated `orientation-v3` table and evidence notes (`\label{sec:date-location}`) |
| `liturgical-resolution` | `sections/80-liturgical-resolution.tex` | 823 | `Appendix: Liturgical Resolution` and controlled semantic branches |
| `scope-qualifications` | `sections/90-scope.tex` | 864 | `Appendix: Scope and Qualifications` |
| `references` | `sections/95-references.tex` | 927 | `\section*{References}` (16 entries) |

- **Expansive substantive exposition (`10`, `30`, `40`, `50`, `60`, `70`):** **10,059 words** (`wc -w`, including markup and tables).
- **All authored expansive sections (`10`–`95`):** **15,114 words** (`wc -w`).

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
- **Combined total across all 17 authored `.tex` files:** **24,804 words** (`wc -w`).
- **Rendered print page counts:** Not applicable — this is a source/HTML run (`--mode source`) with no print export requested; no PDFs, auxiliary build logs, Poppler outputs, raster receipts, `research/artifacts.json`, or installed PDF mirrors were created or reviewed.

---

## 3. Source Validation and Recorded Source Identities (`build-artifacts`, Iteration 0)

Validated all three declared outputs (`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b`, `...-synthesis`, and `...-homily`) under one `publication.toml` owner in source/HTML mode without modifying any sealed upstream prose, evidence, manifest, chronology, generated, or source-library file.

### Automated Validation Checks

All source, schema, component, chronology, metadata, and seal-integrity checks passed with exit code `0`:

- `tools/document-schema check --provider gemini --document liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b --phase content --run-gates` — `PASS` (`1 documents, 3 outputs: 0 content schema errors`, running owning `generation`, `proper-components`, and `proper-content` gates).
- `tools/document-schema identities --provider gemini --document liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b` — `PASS` (`status: "ok"`).
- `python3 scripts/_proper_study.py check --provider gemini --document liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b --date 2026-12-06 --phase artifacts --require-presentation --require-format --require-authority --require-orientation --require-orientation-v3 --mode source` — `PASS`.
- `tools/tpt document-types refresh --check --leaf gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b` — `PASS` (`current`).
- `tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b` — `PASS` (`1 canonical record(s), 0 inherited record(s)`).
- `tools/check-web-edition --provider gemini --document liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b` — `PASS` (`1 eligible, 0 conditional, 0 ineligible`).
- **Upstream review seal integrity:** Live `scripts/_proper_study.py seal` outputs for `research` (`proper-study-v5`, `--mode source`), `study`, `synthesis`, and `homily` verified 100% byte-identical against the accepted `review_inputs` records of `research-review` (iter `3`), `study-review` (iter `1`), `synthesis-review` (iter `3`), and `homily-review` (iter `2`) after writing `research/production-review.md` (`production-review.md` is excluded as an operational record from review and source-identity seals).

### Recorded Source Identities (`tools/document-schema identities`)

| Scope / Output | Entrypoint / Role | SHA-256 | Inputs |
| :--- | :--- | :--- | :---: |
| `content` | Canonical source graph (`src/common/*`, entrypoints, generated pages, sections, manifests, `web-edition.toml`) | `0d29b7a39b6480d012493bc8dee580c9ce56892ef799244c41cd73d303937927` | 31 |
| `evidence` | Audit, binding metadata, and controlling source-record ancestry | `e4a9be3128d25ea63d9a41f87f866ef717079254d0aa9e2cfe1ab00a287f7e42` | 332 |
| `render` | Content plus shared typesetting, schema, projection, and conversion inputs | `845546dd43f39c54fb8e955d0995c7760da5680359c0d7559113bc11344851d8` | 1,816 |
| `outputs.canonical` | `main.tex` (bare document ID) | `5270bf592b72b162cd14fcccf8637ca7cafd7946787f60e33057fae190e34814` | 2,105 |
| `outputs.synthesis` | `synthesis.tex` (`-synthesis`) | `f655309a2464f35a0864aa6cb7fd9b9158c38c515043238e73da79ea015f833d` | 2,105 |
| `outputs.homily` | `homily.tex` (`-homily`) | `8ddd90689160c76e1c17bbdef9ae2dc931fcab4772788b5e4750fd928ba69d8f` | 2,105 |

---

## 4. Source Limits, Rights Bounds, and Remaining Limitations

1. **Rights discipline (`rights-limited`):** Zero copyrighted ICEL 2011 U.S. English Missal texts, protected modern Latin prayer bodies of the *Missale Romanum* (2002/2008), or copyrighted CCD/NABRE and Revised Grail / Abbey Psalms U.S. Lectionary texts are reproduced or closely paraphrased. English Scripture quotations use public-domain Douay–Rheims (Challoner) explicitly labeled as non-proclaimed study English, with Sixto-Clementine Vulgate Latin and public-domain Brenton Septuagint, KJV, and 1895 Revised Version textual controls. Old Gelasian prayers (*Festinantes*, Wilson 1894, p. 219; *Placare, Domine*, p. 214) are marked strictly as historical antecedents, and the revised Gregorian Hadrianum *Ad complendum* (*Repleti cibo*, Wilson 1915, p. 113) is never substituted for the modern Prayer after Communion.
2. **Reception boundaries and attribution controls:** Medieval and modern liturgical commentators (Rupert of Deutz, Sicard of Cremona, Honorius Augustodunensis, William Durandus, Dom Prosper Guéranger, and Blessed Alfredo Ildefonso Schuster) are cited solely on the three texts shared with the postconciliar Advent II Mass (*Populus Sion*, *Placare, Domine*, and *Ierusalem, surge*), with zero non-shared elements imported. Bounded negative results (no complete patristic commentary on Baruch in consulted editions; Origen's *Homilies on Ezekiel* 13.2 quoting Isa. 51:17 rather than Bar. 5:5; excluded Ordinary Time *Omnipotens et misericors Deus* passages; Greek catena attribution cautions on Cyril of Alexandria's Sermon 6 weighed beside Chrysostom's Homily X.3 against Syriac Sermons 10–11; Jerome *Ep.* 57 mediated via *Catena Aurea*) remain explicitly disclosed in `sections/90-scope.tex`, `sections/synthesis/90-apparatus.tex`, and `sections/homily/90-note.tex`.
3. **Open offline collation boundaries:** Direct visual collation against printed liturgical books remains open for the December 6, 2026 entry of the USCCB *Liturgical Calendar 2027*, U.S. Lectionary Nos. 5 and 174, OLM (1981) n. 5 (p. 6), printed 2002/2008 *Missale Romanum* altar-book correspondence for *Dominica II Adventus*, modern *Populus Sion*, *Ierusalem, surge*, *Repleti cibo*, Preface I of Advent (heading, date-boundary rubric, and body), the optional Solemn Blessing for Advent, uncollated GIRM norms, and a standalone edition of St. Jerome's *Epistula* 57.
4. **Non-blocking standing records:** One accepted non-misleading quotation slip (`SYN-013`), seven minor advisories (`RES-012`, `RES-013`, `STU-001`–`STU-004`, `HOM-007`), and six observations remain recorded in `evaluations/blocking-findings-v1.toml` for any future upstream revision; none is blocking and no upstream file was altered during `build-artifacts`.
5. **Explicit identity and downstream stage limitations:** Source identity does not establish semantic or rendered review acceptance; evidence identity covers audit/binding metadata and controlling source-record ancestry rather than external witness payload verification. No print PDF export or visual review has been built or claimed. Canonical HTML web conversion, independent cold web review, release-record installation, and terminal publication gates remain downstream workflow stages (`generate-web`, `web-review`, `install-publication`, `publication-gates`).
