# Blind-Reader Cold Review — The Holy Family of Jesus, Mary, and Joseph (Year B) (`PC-S06-B`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`
- **Formula identity & occurrence:** `PC-S06-B` (U.S. Lectionary No. 17; Feast of the Lord, Table of Liturgical Days, Part II, place 5; Sunday, 27 December 2026; Liturgical Year 2026–2027, Sunday Cycle B / Weekday Cycle I; Saint John, Apostle and Evangelist omitted without commemoration)
- **Review date:** `2026-12-20`
- **Review verdict:** **REVISIONS REQUIRED (NOT RELEASE-READY)** — **9 Blocking (`B1`–`B9`)**, **9 Important (`I1`–`I9`)**, **6 Minor/Polish (`M1`–`M6`)** findings.

---

## Executive Summary & Verified Strengths

The three-document study exhibits real theological depth, strong rights hygiene on copyrighted liturgical English, and solid structural coverage of Year B's dual Lectionary No. 17 paths:

- **Zero ICEL / CCD / NABRE / Grail copyright leakage:** Direct probes and line-by-line inspection across all three editions confirm zero reproduction, reconstruction, or close paraphrase of ICEL 2010/2011 prayers/antiphons, CCD/NABRE/Grail Lectionary texts, Nativity Prefaces I–III, Roman Canon proper *Communicantes*, or Optional Solemn Blessing n. 2. Pre-1970 Holy Family prayers are never substituted.
- **Verbatim Douay–Rheims (Challoner) study blocks:** Every verse in the `englishwitness` blocks of `sections/20-appointed-texts.tex` (`Luke 2:16`, `Ecclus 3:3–7, 14–17a`, `Gen 15:1–6; 21:1–3`, `Ps 127:1–5`, `Ps 104:1–9`, `Col 3:12–21`, `Heb 11:8, 11–12, 17–19`, `Col 3:15a, 16a`, `Heb 1:1–2`, `Luke 2:22–40`, `Bar 3:36–38`) matches `src/sources/bibles/douay-rheims/` verbatim, accompanied by standing non-proclaimed notices. Clementine Vulgate, Brenton LXX, 1895 Revised Version, and Robinson–Pierpont Byzantine Greek (`LUK.csv`) controls also check out accurately.
- **Calendar arithmetic & verbatim `calendar-days` JSON:** `tools/calendar-days day --calendar postconciliar --date 2026-12-27 --format json` matches the JSON quoted in `instance/manifest.md` and `research/context.md` character-for-character (`ranked = false`, `appointed = null`, `sunday = "B"`, `weekday = "I"`). Precedence (place 5 over Saint John place 7), Gloria (IGMR 53), Sunday Creed (IGMR 68), prayer conclusion rules (IGMR 54, 77, 89), and EP I–III / EP IV exclusion (GIRM 365a–d) are accurately stated.
- **No AI-translated or restricted-as-verified patristic bindings:** All 140 bindings in `research/source-bindings.toml` match `research/source-dispositions.toml` 1:1, with zero `sophia-scriptura-claude` or `chatgpt` editions bound; all carrying authors (Cyril of Alexandria, Bede, Thomas Aquinas, Ambrose, Chrysostom, Augustine, Hilary of Poitiers) are uncensured Fathers and Doctors (`author-standing-v1.toml`), with Ambrosiaster and Cornelius a Lapide kept strictly as supporting ecclesiastical writers.
- **Genuine patristic breadth and three distinct interpretations:** The core quotations from Cyril (*Payne Smith*), Chrysostom (*Hom. in Col.* 8–10, *Hom. in Heb.* 1, 23, 25, *Hom. in Gen.* 36 & 45, *Exp. in Ps.* 127.1 & 4), Augustine (*Enarr. in Ps.* 104 & 127, *City of God* XVI.23, 31–32 & XVIII.33), Bellarmine (*Ps.* 104 & 127), Aquinas (*Super Col.* 3.3–4, *ST* II-II q. 101), Rabanus Maurus, Ambrosiaster, and Cornelius a Lapide were verified on disk and support three coherent, complementary interpretations.
- **Deterministic gates checked during review:** `tools/check-proper-components --phase content`, `tools/check-web-edition`, `tools/check-generation-metadata`, `tools/document-schema check`, and `tools/check-content-preflight` (verified on `leaf` and `research` editions) exit 0. (`tools/web-edition` could not be re-executed directly in the review environment due to system Python Markdown `3.11.4` vs. locked `3.10.3`; Pandoc plain conversions of `10-homily.tex` and `30-themes.tex` were run directly.)

However, forensic cold checking against tracked primary sources on disk and house editorial rules uncovered **9 Blocking**, **9 Important**, and **6 Minor** defects that must be repaired before release.

---

## Blocking Findings (`B1`–`B9`)

### `B1` — False primary-source attribution to St. Thomas Aquinas (*ST* III, q. 37, a. 4) on citing Bede's Homily XV
- **Locations:**
  - `sections/30-detailed-commentary.tex:81`: `"Mary underwent purification not because she contracted any stain, but out of humility and compliance with the Law's public order, explicitly citing Bede's Homily XV (a. 4)."`
  - `sections/synthesis/40-commentary.tex:11`: `"St. Thomas Aquinas (ST III, q. 37, aa. 1, 3–4) confirms these reasons systematically, citing Bede on Mary's unstained humility."`
- **Primary-source evidence (`artifact.thomas-aquinas.summa-theologiae.english-dominicans-gutenberg-tertia-2006.pg19950-body-4597132e`):** Direct inspection of the entire text of *ST* III, q. 37, a. 4 (`FOURTH ARTICLE [III, Q. 37, Art. 4]`) shows **zero** citations of Bede. Article 4 cites `QQ. 27, 28`, `Lev. 12:2–4`, `Luke 2:22`, `James 4:6`, `I-II, Q. 102, A. 5`, and `Q. 103, A. 2`. Aquinas cites `Bede, Hom. xv in Purif.` twice in **`a. 3`** (on the offering of two turtledoves or two young pigeons), and `Bede, Hom. x in Evang.` in **`a. 1`** (on circumcision) — never in `a. 4`.
- **Concrete fix:** Correct `sections/30-detailed-commentary.tex:81` and `sections/synthesis/40-commentary.tex:11` so Bede's Homily XV is credited to Aquinas's treatment of the poor man's offering in **`a. 3`**, while `a. 4` accurately reports Aquinas grounding Mary's voluntary purification in `James 4:6` and `Lev. 12:2` ("without receiving seed").

### `B2` — Misrepresentation of St. John Chrysostom's *Sermones in Genesim* 8.2 on Baruch 3:38 (LXX 3:37) and erroneous verse range / Migne date
- **Locations:**
  - `sections/synthesis/40-commentary.tex:39`: `"Augustine (City of God, XVIII.33, noting Jeremiah/Baruch ascription), Chrysostom (Sermones in Genesim, 8.2), and Lapide (In Baruch, 3:38) read it of God incarnate conversing familiarly with men"`
  - `sections/30-detailed-commentary.tex:105`, `sections/95-references.tex:22`, `research/scope.md:34`, `research/source-bindings.toml` (binding 94), `research/source-dispositions.toml` (`patristic-chrys-serm-gen-8-2`): `"cites Bar. 3:12, 22–23, 29–37"` and `"Migne, PG 54 (Paris, 1862)"`.
- **Primary-source evidence (`passage.john-chrysostom.sermones-in-genesim-octo.2026-migne-reading-room-pg54-greek.8.2`):** Direct reading of the full Greek text of `8.2.toml` proves three errors:
  1. Chrysostom quotes **LXX `Bar. 3:12, 22–23, 29, 35–36`** (= Vulgate `Bar. 3:12, 22–23, 29, 36–37`, stopping at `καὶ ἔδωκεν αὐτὴν Ἰακὼβ τῷ παιδὶ αὐτοῦ, καὶ Ἰσραὴλ τῷ ἠγαπημένῳ ὑπ' αὐτοῦ`). He does **not** quote vv. `30–34`, and he **never quotes `Bar. 3:38` (LXX `3:37`, `ὤφθη / συνανεστράφη`)**.
  2. Chrysostom explicitly reads the Baruch passage (under Jeremiah's name) as praising the **written Mosaic Law** (`τὸν νόμον λέγων`) entrusted to Israel, before pivoting immediately to **`Heb. 1:1–2`** (`Πολυμερῶς καὶ πολυτρόπως... ἐλάλησεν ἡμῖν ἐν Υἱῷ`). Claiming in `sections/synthesis/40-commentary.tex:39` that Chrysostom reads `Bar. 3:38` *"of God incarnate conversing familiarly with men"* fabricates an exegesis he does not make.
  3. Migne PG 54 was published in **1859** (as recorded in the edition's own artifact metadata), not `1862`.
- **Concrete fix:** Remove Chrysostom from the witnesses reading `Bar. 3:38` of the Incarnation in `sections/synthesis/40-commentary.tex:39`; state accurately in `30-detailed-commentary.tex:105`, `50-lane-children-of-promise.tex:32`, `60-lane-household-and-altar.tex:31`, `synthesis/30-themes.tex:37`, `95-references.tex:22`, `synthesis/90-apparatus.tex:36`, `research/scope.md:34`, and bindings/dispositions that Chrysostom cites `Bar. 3:12, 22–23, 29, 36–37` (LXX `3:35–36`) on God's gift of the Law/Wisdom to Jacob and Israel and links it directly to `Heb. 1:1–2` (the Year B Gospel Acclamation!); correct Migne PG 54 year to `1859`.

### `B3` — Systemic Migne PL 94 column-number errors for St. Bede's *Homiliae Evangelii* I.15 (*In Purificatione*) from misreading DjVu OCR typos
- **Locations:**
  - **Homily span cited as `cols. 79–85` instead of `cols. 79–83`:** `sections/30-detailed-commentary.tex:74`, `sections/95-references.tex:16`, `sections/synthesis/30-themes.tex:35`, `sections/synthesis/90-apparatus.tex:30`, `sections/homily/90-note.tex:21`, `research/scope.md:33`, `research/interpretations.md:16`, `research/source-bindings.toml` (binding 77), `research/source-dispositions.toml` (`patristic-bede-hom15`).
  - **Sirach 3 (`Quanto magnus es...`) and Abraham (`Gen. 15:9`) cited as `col. 81` instead of `col. 80`:** `sections/30-detailed-commentary.tex:18`, `sections/40-lane-lawgiver-under-law.tex:22`, `sections/50-lane-children-of-promise.tex:24`, `research/scope.md:27`.
  - **Eucharistic altar (`ad altare sanctum salutari hostia...`) cited as `col. 80` instead of `cols. 80–81`:** `sections/40-lane-lawgiver-under-law.tex:28`, `sections/60-lane-household-and-altar.tex:31`.
  - **Mary's sword (`quem licet resurrecturum... nullatenus ambigebat`) cited as `col. 83` instead of `col. 82`:** `sections/30-detailed-commentary.tex:88`, `sections/60-lane-household-and-altar.tex:24`, `sections/synthesis/40-commentary.tex:38`, `research/scope.md:33`.
- **Primary-source evidence (`artifact.bede.homiliae-evangelii.1862-migne-pl-94.ia-djvu-ocr-518df376`):** Inspecting consecutive Migne page spreads in `patrologiaecursu0094mign_djvu.txt` confirms unbroken paired column spreads (`79|80` → `81|82` → `83|84` → `85|86` → `87|88`). The DjVu OCR corrupted `82` as `83` (`81 SECT. I. HOMILIAE ... 83`) and corrupted `83` as `85` (`85 BEDAE VENERABILIS...`), where Homily XV closes (`Amen.`) and `HOMILIA XVI` opens inside **col. 83** (followed one page later by `85 ... 86`). The author copied the OCR-corrupted column numerals directly without verifying column parity: `Quanto magnus es` and `Abraham` stand in **col. 80**, `ad altare` / `sanctum salutari hostia...` spans **cols. 80–81**, `nullatenus ambigebat` stands in **col. 82**, and Homily XV ends in **col. 83** (`cols. 79–83`).
- **Concrete fix:** Correct every PL 94 column citation for Bede Homily I.15 across all three editions and research records (`cols. 79–83`; `col. 80` for Sirach 3 and Abraham; `cols. 80–81` for *ad altare sanctum...*; `col. 82` for *nullatenus ambigebat*).

### `B4` — Internal repository passage slug (`luke-02-40-47`) leaked into reader-facing body prose
- **Location:** `sections/30-detailed-commentary.tex:95`:
  > `St.~Cyril of Alexandria (Sermon~V, Payne Smith, pp.~29--31; Greek PG~72, \work{luke-02-40-47})`
- **Defect:** `luke-02-40-47` is an internal Triptych passage filename slug (`passage.cyril-of-alexandria.commentary-on-luke.2026-sophia-scriptura-pg72-greek.luke-02-40-47`), not a Migne PG 72 column number or work title. Violates `guidance/editorial.md` § Say what the texts say, plainly ("Keep internal repository, digitization, pipeline, and QA vocabulary out of every reader-facing surface").
- **Concrete fix:** Replace `\work{luke-02-40-47}` with a scholarly locus (e.g., `Greek catena fragments on Luke~2:40 in PG~72`).

### `B5` — Unlabeled own English translations of Latin-only witnesses placed inside quotation marks (`"..."`)
- **Locations:**
  1. **St. Ambrose, *In Lucam* II.59 (`quibusdam fidei suae bracchiis`):** bound only in Schenkl CSEL 32.4 Latin and described in `sections/95-references.tex:12` as *"paraphrased directly from the Latin"*, yet placed inside quotation marks without own-rendering disclosure in:
     - `sections/30-detailed-commentary.tex:84`: `` ``certain arms of faith'' (\work{quibusdam fidei suae bracchiis})``
     - `sections/50-lane-children-of-promise.tex:26`: `` ``certain arms of faith'' (\work{quibusdam fidei suae bracchiis}, II.58--59)``
     - `sections/50-lane-children-of-promise.tex:40`: `` ``arms of faith''``
     - `sections/synthesis/40-commentary.tex:26`: `` ``certain arms of faith'' (\work{quibusdam fidei suae bracchiis})``
     - `sections/homily/10-homily.tex:7`: `` ``arms of faith,'' as Saint Ambrose puts it``
     - `sections/homily/90-note.tex:9`: ``Simeon's ``arms of faith,''``
  2. ***Sacramentarium Veronense* (`magnificum nostrae commercium reparationis`):** bound only in Feltoe 1896 Latin, yet quoted in English without own-rendering disclosure in:
     - `sections/20-appointed-texts.tex:154`: `` ``magnificent exchange of our restoration'' (\work{magnificum nostrae commercium reparationis})``
     - `sections/30-detailed-commentary.tex:101`: `` ``magnificent exchange of our restoration'' (\work{magnificum nostrae commercium reparationis})``
     - `sections/50-lane-children-of-promise.tex:32`: `` ``magnificent exchange''``
- **Defect:** Violates `guidance/editorial.md` § Rights, quotation, and received prayer: English wording inside quotation marks must be either an identified published translation or explicitly labeled as the study's own rendering where it stands and in `References`.
- **Concrete fix:** Either remove quotation marks and render as natural plain-prose paraphrase alongside the Latin (e.g., *with the arms of his faith*; *the magnificent exchange of our restoration*), or explicitly label each quoted phrase as this study's own rendering of the Latin both inline and in all three `References` sections.

### `B6` — Sandbox/environment leak in `web-edition.toml` and unresolved `interpretive-pagination-v1` print-page contract violation
- **Locations:**
  - `web-edition.toml:10, 15, 20`: repeats `"no headless Chromium viewport capture inside sandbox"` in tracked publication metadata.
  - `web-edition.toml:15` & `research/production-review.md:17, 25–28`: reports that `synthesis.tex` places `chronology` across **pages 2–3**, pushing `themes` to **pages 4–5** and `commentary` to **page 6**.
- **Defect:**
  1. Printing `"inside sandbox"` in tracked `web-edition.toml` violates `AGENTS.md` and `guidance/editorial.md` (zero sandbox/environment/pipeline leaks in tracked metadata).
  2. `proper-components.toml:4` declares `presentation_contract = "interpretive-pagination-v1"`. Under `guidance/liturgy/propers-three-documents.md` § Declared presentation and physical-page evidence, print-export gates require `inventory` + `overview` on **p. 1**, `chronology` on **p. 2 alone**, `themes` on **pp. 3–4**, and `commentary` starting on **p. 5**. Although `scripts/_proper_chronology.py:1949` genuinely triggers the compact `chronologypassagetable` only at `len(found.orientation_rows) > 24` (while this dual-path feast produces 18 rows), a print build whose `synthesis.aux` spills chronology onto page 3 does **not** conform to `interpretive-pagination-v1`.
- **Concrete fix:** Strip `"inside sandbox"` (and internal build-environment details) from `web-edition.toml:10, 15, 20`; record the dual-path chronology page-2 spillover cleanly as an open upstream print-export blocker awaiting shared-template resolution (without hand-editing generated `research/chronology-table.tex` or certifying the print build as compliant with `interpretive-pagination-v1`).

### `B7` — Cited controlling authorities absent from `research/source-bindings.toml` and `research/source-dispositions.toml`
- **Locations:**
  1. **USCCB *Liturgical Calendar 2023*** (`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2023.christmas-handbook-pc-christmas-time-2022-2023` — exists on disk): cited as a verified authority in `instance/manifest.md:49–50`, `propers/verified.md:46`, `research/context.md:34`, `research/scope.md:16`, `sections/20-appointed-texts.tex:77`, `sections/80-liturgical-resolution.tex:20–21`, `sections/95-references.tex:10`, and `sections/synthesis/90-apparatus.tex:24`, yet **completely omitted** from `research/source-bindings.toml` and `research/source-dispositions.toml`.
  2. **St. Ambrose, *De Abraham* II.47 and II.75** (`passage.ambrose.de-abraham.1845-migne-pl-14.2.47` and `.2.75` — both exist on disk): cited in `research/scope.md:28` and `research/interpretations.md:36`, yet **omitted** from `research/source-bindings.toml` and `research/source-dispositions.toml` (which bind only `2.48`).
- **Defect:** Violates `guidance/liturgy/propers-three-documents.md` § Research before interpretation (every source actually read or used requires a registered binding and explicit disposition).
- **Concrete fix:** Add verified bindings and dispositions for `USCCB 2023` (`christmas-handbook-pc-christmas-time-2022-2023`), and either bind/dispose `De Abraham 2.47` and `2.75` or remove `II.47, 75` from `research/scope.md:28` and `research/interpretations.md:36` (since the TeX prose only cites `II.48`).

### `B8` — Concise study `sections/synthesis/30-themes.tex` violates the 120-word paragraph ceiling twice (contradicting `production-review.md`)
- **Locations:**
  - `sections/synthesis/30-themes.tex:19` (`Ps. 128 (Vg. 127):1–5 divides patristic witnesses productively...`): **127 whitespace words / 133 regex words** (exceeds 120-word cap).
  - `sections/synthesis/30-themes.tex:35` (`Both paths converge on Luke 2:22–40...`): **134 whitespace words / 152 regex words** (even raw Pandoc plain text with `\work{...}` stripped is 131 words; far exceeds 120-word cap).
  - `research/production-review.md:17`: falsely claims `"every paragraph ≤ 114 words"`.
- **Defect:** Direct violation of `guidance/liturgy/postconciliar-propers.md` § Synthesis, commentary, and proposals (`"No prose paragraph exceeds 120 words and no unstructured prose run exceeds two paragraphs"`), coupled with an inaccurate production-audit claim.
- **Concrete fix:** Tighten both paragraphs in `sections/synthesis/30-themes.tex` to ≤ 115 actual rendered words (splitting subsection 5 if helpful so each subsection stays ≤ 2 prose paragraphs and `30-themes.tex` stays cleanly at two pages) and update `research/production-review.md` with verified counts.

### `B9` — Shared-owner separation violated in both directions, and `propers.yaml`'s unread-lead caveat for Entrance & Communion Antiphons concealed
- **Locations:**
  - **Shared owner polluted with leaf-specific 2026-12-27 occurrence and Year B readings:** `../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md:21, 30, 34, 48` embeds `2026-12-27`, `USCCB Daily Readings 122726.cfm`, `"applicable on Sunday, 27 December 2026"`, and `"Year B reading choices"` into the cycle-independent `PC-S06` Missal formulary owner.
  - **Shared owner omits the five Latin incipits while the leaf attributes them to the shared owner and duplicates Missal owner-level collation details:** `../shared/formularies/.../verified.md` never prints *Venerunt pastores festinantes*, *Deus, qui praeclara nobis*, *Hostiam tibi placationis offerimus*, *Deus noster in terris visus est*, or *Quos caelestibus reficis sacramentis*, while the leaf (`instance/manifest.md:14`, `propers/verified.md:4, 21, 33, 35, 36`, `research/context.md:41–57`) claims the shared owner owns them and duplicates Missal-owned `body_status = "removed"`, `postconciliar:preface:nativity-1..3`, `postconciliar:2002:solemn-blessings:2`, `Ordo Missae` page locators, and `GIRM 346` boundaries — contrary to `guidance/liturgy/postconciliar-propers.md` § Identity, registry, and ownership ("it must not restate the owner's edition evidence, locators, checksums, variation audit, element boundaries, or analytic summaries in its own words").
  - **Concealed unread-lead status of Entrance & Communion Antiphons:** `src/sources/calendars/postconciliar/propers.yaml:5160–5163` explicitly warns: `"The Communion Antiphon and the Entrance Antiphon of this Mass were NOT read: the Missal prints them, the Ordo does not, and they are still model-generated leads."` Neither `postconciliar-seasonal-collation-v1.toml` nor any tracked passage recovers those Latin antiphons, and `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` is `storage = "remote"` / `rights_status = "restricted"` (`lead` only in `source-bindings.toml`). Yet `shared/.../verified.md:29, 39` claims `"Structural appointment confirmed in propers.yaml and ICEL 2010 Antiphonary (artifact p. 21)"`, and `sections/20-appointed-texts.tex:8, 160` and `propers/verified.md` never disclose that `propers.yaml` marks the two Latin antiphon incipits as unread leads rather than directly read from the 2002/2008 Latin Missal.
- **Concrete fix:** (1) Cleanly divide owner vs. leaf records: put the five Latin incipits and the exact `propers.yaml` unread-lead status into the shared owner, remove `2026-12-27` / Year B Lectionary items from the shared owner, and strip duplicated Missal-owner status/locators (`body_status = "removed"`, `Ordo Missae` pages, `GIRM 346`) from leaf `propers/verified.md` and `instance/manifest.md`; (2) disclose in `propers/verified.md`, `research/scope.md`, and `sections/90-scope.tex` that `propers.yaml` flags the two Latin antiphon incipits as unread leads pending direct 2002/2008 Latin Missal collation.

---

## Important Findings (`I1`–`I9`)

### `I1` — Spoken homily word count discrepancy (`1,579` claimed vs. `1,553`–`1,563` actual)
- **Locations:** `sections/homily/90-note.tex:5` (`"1,579 spoken words"`), `web-edition.toml:20` (`"1579 spoken words"`), `research/production-review.md:19` (`"1,579 spoken words"`).
- **Evidence:** Direct counts of `sections/homily/10-homily.tex` yield **1,552** raw whitespace tokens, **1,553** Pandoc plain whitespace words, and **1,563** alphanumeric/em-dash-split words — 16–26 words below the claimed `1,579` (though well inside the 1,300–1,700 spoken-word range).
- **Concrete fix:** Recompute the exact spoken word count of `sections/homily/10-homily.tex` after homily revisions and synchronize `90-note.tex`, `web-edition.toml`, and `production-review.md`.

### `I2` — Patristic and scriptural wording slips (Ambrose on Anna's 84 years; Hilary on `panis scilicet uiui`; altered Douay–Rheims verb tense inside quotes)
- **Locations:**
  1. `sections/30-detailed-commentary.tex:93`: claims St. Ambrose (*In Lucam* II.62–63) notes `"seven times twelve, and twice forty plus four"`. On disk (`passage.ambrose.expositio-evangelii-secundum-lucam.2026-sophia-scriptura-csel32-latin.2-58`), Ambrose literally writes `quia et septem duodecades et duae quadragesimae sacrum uidentur numerum designare` ("both seven twelves and two forties") — with **no** `"plus four"`. Report Ambrose's actual Latin accurately without silently mending his arithmetic.
  2. `sections/30-detailed-commentary.tex:42`, `sections/60-lane-household-and-altar.tex:14, 37`, `sections/synthesis/40-commentary.tex:37`: prints `\work{panis uiui}` as contiguous Latin. On disk (`ps-127.toml`), Hilary writes `panis scilicet uiui` ("namely, of the living bread"). Quote `\work{panis scilicet uiui}` accurately.
  3. `sections/40-lane-lawgiver-under-law.tex:24`: `"Addressing how the eternal Wisdom of God could ``grow and wax strong, full of wisdom,''"` alters Douay–Rheims's past tense (`"grew and waxed strong, full of wisdom"`, Luke 2:40) to infinitive inside quotation marks. Either paraphrase without quotes or quote verbatim.

### `I3` — `research/chronology-inputs.toml` omits explicit appointed shorter-form labels (`Col 3:12–17` and `Luke 2:22, 39–40`)
- **Locations:** `research/chronology-inputs.toml:58–63` (`second-reading-common` lists only `Colossians 3:12-21`) and `90–95` (`gospel` lists only `Luke 2:22-40`).
- **Defect:** Under `guidance/liturgy/propers-three-documents.md` § A table that locates the passage (`"name long and short forms and response roles explicitly"`), both appointed shorter alternatives — especially `Luke 2:22, 39–40`, which omits the Presentation narrated event (`vv. 23–38`) — should be explicitly accounted for alongside the long forms when reconciling the chronology table with the shared-template page-2 fix (`B6`).

### `I4` — Unexpanded `CC0 1.0` across all three editions, `Heb.` acronym collision, missing `Corporation` in `synthesis` `ICEL`, and Marietti 1929 `CC BY 4.0` notice
- **Locations:**
  - `CC0 1.0` is never expanded in `sections/95-references.tex:18, 22, 30`, `sections/synthesis/90-apparatus.tex:32, 36, 44`, or `sections/homily/90-note.tex:21`. Expand on first use in each standalone edition (e.g., `Creative Commons Zero 1.0 Universal [CC0 1.0]`).
  - `sections/synthesis/10-inventory.tex:23`: expands `ICEL` as `International Commission on English in the Liturgy (ICEL)`, missing `Corporation` (compare `synthesis/90-apparatus.tex:9`).
  - `sections/synthesis/90-apparatus.tex:34`: uses `Heb.` for `Hebrew` (`Ps. 127 (Heb. 128)`) after `10-inventory.tex:10` used `Heb.` for `Hebrews`. Spell out `Hebrew~128` as in `95-references.tex:20` and `homily/90-note.tex:21`.
  - `sections/95-references.tex:28`, `sections/synthesis/90-apparatus.tex:42`, `sections/homily/90-note.tex:21`: note cleanly that the 2026 Institute for Colossians Studies digital Latin transcription of Marietti 1929 (`edition.thomas-aquinas.super-colossenses.2026-institute-colossians-studies-marietti-1929-latin`) is likewise licensed under `CC BY 4.0` (credited to Phil Thompson / Institute for Colossians Studies).

### `I5` — Audit/self-narration phrasing in reader prose (`"in our verified... collections"`) and pre-1970 terminology slip (`"postcommunion"`)
- **Locations:**
  - Reader-facing process/audit phrasing (`guidance/editorial.md` § State the finding, not the process that produced it):
    - `sections/30-detailed-commentary.tex:4` (`"verified patristic, Doctoral, and historical ecclesiastical reception"`), `16` (`"As verified in the Appointed Texts section"`), `18` (`"No continuous ancient patristic commentary on Sirach 3 survives in our verified Greek or Latin patristic collections, a boundary noted plainly here."`), `84` (`"on which our verified patristic witnesses preserve"`).
    - `sections/70-comparison.tex:17` (`"divide the verified witnesses directly"`).
    - `sections/90-scope.tex:12` (`"in our verified Greek or Latin patristic sources"`).
    - `sections/synthesis/30-themes.tex:17` (`"in our verified collections"`) and `sections/synthesis/90-apparatus.tex:15` (`"in our verified collections"`).
  - Pre-1970 liturgical naming slip in postconciliar copy: `sections/10-opening.tex:27` (`"Proper offertory oration"`), `10-opening.tex:30` (`"Proper postcommunion oration"`), `sections/20-appointed-texts.tex:170` (`"this postcommunion prayer"`).
- **Concrete fix:** Rewrite the Sirach 3 negative in the evidence's own voice (*"No continuous patristic commentary on Sirach 3 survives from antiquity"*, keeping search bounds in the Scope appendix); strip `"our verified"` / `"verified witnesses"` from body prose; use strictly Postconciliar names (*"Prayer over the Offerings"*, *"Prayer after Communion"*).

### `I6` — Inconsistent dual psalm numbering across `main` and `synthesis`
- **Locations:** Although `sections/30-detailed-commentary.tex:4` asserts `"Every psalm citation pairs Hebrew and Vulgate numbers"`, over thirty citations across `main` and `synthesis` print only one numbering:
  - `sections/30-detailed-commentary.tex:36, 38, 42, 46` (Bellarmine `Ps. 127`, Chrysostom `Ps. 127`, Hilary `Ps. 127`, Bellarmine `Ps. 104`);
  - `sections/40-lane-lawgiver-under-law.tex:12, 33, 41`; `sections/50-lane-children-of-promise.tex:14, 28, 37, 39, 40`; `sections/60-lane-household-and-altar.tex:4, 10, 14, 36, 37, 44`;
  - `sections/95-references.tex:8` (Brenton `Ps. 104, 127`; RV `Ps. 105, 128` without system tags);
  - `sections/synthesis/20-overview.tex:3, 4, 6`; `sections/synthesis/30-themes.tex:7, 15, 19, 31`; `sections/synthesis/40-commentary.tex:12, 25, 31, 37, 50, 51, 52, 58`; `sections/synthesis/90-apparatus.tex:40`.
- **Concrete fix:** Pair Hebrew and Vulgate numbers consistently on every psalm citation (using `Ps. 128 [Vg. 127]` / `Ps. 105 [Vg. 104]` for liturgical references and `Ps. 127 [Heb. 128]` / `Ps. 104 [Heb. 105]` for Vulgate-numbered commentaries), or qualify `30-detailed-commentary.tex:4` accurately after standardizing first/key mentions.

### `I7` — Homily craft: stacked patristic attributions (7 saints across 8 of 11 paragraphs), historical date in spoken text, and repeated listener-inventory vignettes
- **Locations:** `sections/homily/10-homily.tex`
  1. **Authority stacking & historical credential in speech:** Seven saints are named aloud across paragraphs 3, 4, 5, 7, 8, 9, and 10 (Cyril, Bede ×3, Ambrose, Aquinas, Chrysostom ×3, Augustine, Hilary), with paragraph 9 adding `"Sixteen centuries ago, Saint Augustine preached..."`. Under `guidance/liturgy/propers-three-documents.md` § The homily, *"dates and credentials of authorities belong in the note"* and *"a speech that hands every point to an authority is a lecture assembled from quotations, however plain its sentences."*
  2. **Repeated listener-inventory vignettes:** Paragraph 1 (`"an aging parent whose memory is slipping, a strained relationship that heals slowly, a couple carrying childlessness, or a widow sitting down to supper beside an empty chair"`), Paragraph 9 (`"for the parishioner who never married, for the couple whose prayers for children went unanswered, or for the widower walking home to an empty house"`), and Paragraph 10 (`"large or small, joyful or bruised, married or widowed or single"`). Repeating the demographic list three times — especially `"beside an empty chair"` / `"to an empty house"` twice — drifts into the prohibited *"relatable inventory of the listeners' lives"* pattern.
  3. **Challoner phrasing vs. sung psalm:** Paragraph 9 calls Challoner's `"Thy wife as a fruitful vine..."` `"the familiar verses of Psalm 128"` that `"we sing"`. Without ever reproducing copyrighted Grail/NABRE wording, introduce the image naturally (*"the psalm we heard today"*) rather than implying the congregation sang Challoner's archaic pronouns.
- **Concrete fix:** Let the preacher's own plain voice carry Cyril, Bede, Ambrose, and Aquinas without naming every authority aloud (keeping 2–3 vivid named anchors such as Augustine on St. Felix, Chrysostom's ship/house image, and Hilary's Table of the Living Bread, while keeping all credits in `90-note.tex`); remove `"Sixteen centuries ago"`; cut the duplicated listener-inventory lists so each reality arises once directly from the text. *(Note: the homily cleanly passes checks for zero lectern imperatives, zero Q&A `Because...` fragments, zero Communion-in-the-hand assumption, and zero withheld-prayer reconstructions.)*

### `I8` — Text-as-agent and repetitive `"answers"` / `"anchors"` / `"frame"` / `"governs"` idioms
- **Locations:**
  - `sections/synthesis/40-commentary.tex:35`: `"\emph{One Body Around the Lord's Table} answers through Augustine, Hilary of Poitiers, and Chrysostom"` — uses the exact flagged verb **`answers`** (`guidance/editorial.md` § Say what the texts say, plainly & § Write to the reader with gravity and wonder).
  - Recurring text/interpretation-as-agent idioms: `sections/synthesis/40-commentary.tex:7` (`"anchor... frame"`), `16` (`"frame"`), `42` (`"anchors"`), `52` (`"Central anchor:"`); `sections/synthesis/30-themes.tex:35` (`"widow Anna anchors every vocation"`); `sections/synthesis/20-overview.tex:3` (`"Colossians orders charity and family duty"`); `sections/20-appointed-texts.tex:59` (`"govern"`), `99` (`"frame"`); `sections/40-lane-lawgiver-under-law.tex:24` (`"governs"`); `sections/70-comparison.tex:12` (`"governs"`), `16` (`"textual anchor"`); `sections/homily/10-homily.tex:19` (`"carries that psalm one step further"`).
- **Concrete fix:** Replace `"answers"`, `"anchors"`, `"frame"`, `"governs"`, and `"orders"` with plain human/textual verbs stating what the Scripture says and what each Father teaches.

### `I9` — Unused works and over-broad loci listed in `sections/homily/90-note.tex` References
- **Location:** `sections/homily/90-note.tex:21` lists **St. Ambrose *De Abraham* I.18–21, 62**, **St. Augustine *City of God* XVI.31–32**, **St. John Chrysostom *Homilies on Hebrews* 23, 25**, and **St. Thomas Aquinas *ST* II-II, q. 101 & III, q. 37**, none of which are quoted, cited, or substantively drawn upon in `sections/homily/10-homily.tex`; it also lists `Ambrose II.50–63` (only `II.58–59` is used) and `Chrysostom, Homilies on Colossians, 8–10` (only `8–9` is used).
- **Concrete fix:** Prune `sections/homily/90-note.tex` References strictly to works and loci actually used by `10-homily.tex` (`guidance/editorial.md`: *"cite only sources actually used"*).

---

## Minor / Polish Findings (`M1`–`M6`)

- **`M1` — Altered case/punctuation in Douay–Rheims quote (`sections/homily/10-homily.tex:13`):** Prints ``; and if his understanding fail, have patience with him, and despise him not when thou art in thy strength.''`` where Challoner reads ``; And if... in thy strength: for the relieving of the father shall not be forgotten.`` Either preserve exact punctuation/ellipsis or paraphrase naturally.
- **`M2` — Duplicated full block quotations across `30-detailed-commentary.tex` and lanes `40`/`60`, plus unmarked added emphasis (`\emph{all}`):** Verbatim quotations from Augustine (St. Felix; Mary among the sides of His House), Chrysostom (*Hearken ye, as many as are worldly...*), and Cyril (*Legislator, subject to His own decrees*) are repeated word-for-word in both `30-detailed-commentary.tex` and `40`/`60` (`guidance/editorial.md` § Whole-volume harmonization prefers one canonical home per major quotation). Also mark or remove `\emph{all}` inside verbatim quotation marks at `30-detailed-commentary.tex:38` and `60-lane-household-and-altar.tex:10`.
- **`M3` — Digitization vocabulary in reader body (`sections/20-appointed-texts.tex:73`):** `"(Note: Challoner's Gutenberg text prints lowercase ``lord'' in v. 4, retained verbatim above.)"` leaks digitization phrasing (`"Gutenberg text"`, `"retained verbatim"`). Rewrite plainly (e.g., *"The historical Challoner printing sets lowercase `lord' in v. 4"*) or move to apparatus.
- **`M4` — Raw Unicode multiplication sign in TeX (`sections/synthesis/40-commentary.tex:26`):** `7×12` uses literal UTF-8 `×` instead of `$7 \times 12$` or words (`seven times twelve`). Use words or explicit LaTeX math for portable compilation.
- **`M5` — Migne PG 53–54 publication year (`sections/30-detailed-commentary.tex:28`, `sections/95-references.tex:22`):** Harmonize PG 53–54 to `1859–1862` (and PG 54 specifically to `1859`, matching tracked metadata).
- **`M6` — Upstream shared-chronology gap for `Gen. 15:1–6` (`generated/scriptural-date-location.tex:18–20`):** The generated chronology appendix currently displays `First Reading (Year B): Gen. 15:1–6` → `Textual attestation: A.D. 1598` (1598 Clementine Vulgate) because the shared chronology corpus lacks a narrated-event or composition entry for `Gen. 15:1–6`. Do **not** hand-edit generated leaf files; flag upstream for a future shared chronology-corpus enhancement.

---

## Summary Count Table

| Category | Count | IDs |
| :--- | :-: | :--- |
| **Blocking** | **9** | `B1`–`B9` |
| **Important** | **9** | `I1`–`I9` |
| **Minor / Polish** | **6** | `M1`–`M6` |
| **Total** | **24** | — |
