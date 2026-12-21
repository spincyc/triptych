# Production Remediation Review

- **Document:** `liturgy/roman-rite/1962/es-us/propers/temporal/06-nativity-of-the-lord` (`es-US`, Google Gemini)
- **Liturgical occasion:** La Natividad del Señor (*In Nativitate Domini*, Fiesta de primera clase con octava de segunda clase), viernes 25 de diciembre de 2026 (*Missale Romanum* de 1962, unificando las tres Misas: Medianoche / *In nocte*, Aurora / *In aurora* con conmemoración obligatoria de santa Anastasia, y Día / *In die* — 33 elementos propios)
- **Cold-review record:** `research/cold-review.md` (retained strictly untouched as the permanent independent blind-reader record)
- **Remediation date:** 2026-12-20
- **Status:** All **11 Blocking (`B1`–`B11`)**, **12 Important (`I1`–`I12`)**, and **8 Minor/Polish (`P1`–`P8`)** findings remediated and verified across all automated gates, 3-pass `pdflatex` proof builds, and Pandoc Markdown/HTML web audits.

---

## Blocking Findings Remediation (`B1`–`B11`)

- **`B1` — St. Leo the Great *Sermo XXI*, cap. 2 (`sections/04-lane-eternal-generation-and-logos.tex`, `research/renderings.toml`):**
  - *Before:* Closed `{leon-serm-21-2-naturalezas}` with wording drawn from Leo's Tome (*Epistola XXVIII*, cap. 3: *"el hombre Cristo Jesús, pudiera morir por lo uno y no pudiera morir por lo otro"*).
  - *After:* Restored exact translation of *Sermo XXI*, cap. II (`PL 54`, col. 192: `et mori posset ex uno, et resurgere posset ex altero`) -> **`pudiera morir por lo uno y resucitar por lo otro.`** and updated `research/renderings.toml`.

- **`B2` — All four reused `spanishwitness` quotations in `sections/14-concise-commentary.tex` and Leo quote in `sections/20-homily.tex`:**
  - *Before:* `{beda-in-luc-2-7-pan-camino}` invented *"de la inmortalidad"* and omitted intervening sentences without `[...]`; `{crisostomo-tit-5-3-casa}` mistranslated Greek `ἄνωθεν` as *"desde abajo"*; `{jeronimo-in-is-3-9-6-angel}` inverted Jerome's clause order and inserted *"tradujeron un solo título"*; `{leon-serm-21-3-dignidad}` diverged between `05:46` and `14:46`/`20:27`.
  - *After:* Enforced exact single-owner subset fidelity across all four blocks in `14-concise-commentary.tex` (removing *"de la inmortalidad"* and restoring `[...]` in Bede; correcting Chrysostom to **`desde lo alto`** matching `06:14`; restoring Jerome's exact syntax and wording from `06:34`; unifying `{leon-serm-21-3-dignidad}` across `05`, `14`, and `20`, and removing *"de la inmortalidad"* from Bede's summary in `research/interpretations.md`).

- **`B3` — Removed Advent-only Torres Amat scan-collation claims (`research/source-bindings.toml`, `research/source-dispositions.toml`, `sections/09-scope.tex`, `sections/15-concise-apparatus.tex`, `propers/verified.md`):**
  - *Before:* Bound `scan-collation-f5fb50f1` and `scan-corrections-26102476` as `verified` negative controls on Christmas verses.
  - *After:* Removed both Advent-only artifacts from `source-bindings.toml` and `source-dispositions.toml`, and stated transparently in `09-scope.tex`, `15-concise-apparatus.tex`, `propers/verified.md`, and the Torres Amat bindings that the Emendatio CC0 1.0 transcription has not undergone page-image scan collation for the Christmas pericopes.

- **`B4` — Downgraded `verified` state inflation on uncollated OCR/DjVu/machine-text/AI-transcribed witnesses (`research/source-bindings.toml`, `research/source-dispositions.toml`):**
  - *Before:* Marked Pustet 1862 OCR, 7 Torres Amat Emendatio USFM files, 3 Augustine *Enarrationes* Wikisource parts, Migne `PL 54` IA DjVu OCR, Durandus 1612 IA DjVu OCR, and Schuster Vol. 1 `isidore-machine-text` as `verified`.
  - *After:* Downgraded all 14 uncollated OCR/DjVu/machine-text/AI-transcription bindings to `states = ["cataloged", "acquired", "inspected"]` (removing `verified_on`), reserving `verified` strictly for visually collated passages and checked witnesses, and regenerated `research/source-dispositions.toml` (63/63 exact `binding_sha256` matches; `scripts/_proper_study.py source-dispositions --mode source` exit 0).

- **`B5` — Corrected `PL 24` column numbers for St. Jerome *Commentarii in Isaiam* III across all 9 files:**
  - *Before:* Cited `PL 24, cols. 125–127` (Is 9, 2) and `cols. 129–131` (Is 9, 6).
  - *After:* Updated every occurrence across `sections/06`, `08`, `10`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, `research/renderings.toml`, `research/source-bindings.toml`, and `research/source-dispositions.toml` to **`PL 24, cols. 128–130`** (Is 9, 2) and **`cols. 132–134`** (Is 9, 6).

- **`B6` — Eliminated postconciliar Mass-part leakage (`sections/05-lane-manger-bread-and-sacred-exchange.tex`):**
  - *Before:* `Las tres oraciones sobre las ofrendas de Navidad`.
  - *After:* **`Las tres Secretas de Navidad`**.

- **`B7` — Corrected 1962 Christmas Octave formulary for 29–31 December (`sections/02-appointed-text.tex`, `research/context.md`):**
  - *Before:* Described 29–31 December as using *"la Misa del Día"*.
  - *After:* Accurately documented the hybrid Octave formulary **`Diebus infra octavam Nativitatis Domini` (`Puer natus est`, pp. 28–29)** — Day Mass chants and orations paired with Dawn Mass readings (`Tit 3, 4-7` and `Lc 2, 15-20`) — plus the commemorations of St. Thomas of Canterbury (29 Dec) and St. Sylvester I (31 Dec) under `RG 68 d–e`.

- **`B8` — Added verbatim `tools/calendar-days` JSON outputs (`research/context.md`):**
  - *Before:* Zero `calendar-days` JSON blocks in `research/context.md`.
  - *After:* Appended verbatim JSON outputs of `tools/calendar-days day --calendar roman-1962 --date <DATE> --format json` for `2026-12-25` through `2026-12-29` (preserving the `advisory` string verbatim).

- **`B9` — Fixed bibliography heading macro (`sections/10-references.tex`):**
  - *Before:* `\section{Referencias}`.
  - *After:* **`\section*{Referencias}`**.

- **`B10` — Reconciled Homily and Concise references and corrected Augustine eternity locus (`sections/20-homily.tex`, `sections/21-homily-note.tex`, `sections/15-concise-apparatus.tex`):**
  - *Before:* Four unused works listed in `21-homily-note.tex` (Hilary, Jerome, Chrysostom `PG 59`/`PG 55`, Augustine *Tract. in Io.* `PL 35`); St. Bede and St. Thomas Aquinas used in `20` but omitted from `21`; `20:5` paraphrased *Enarr. in Ps. 101 (102)* Sermo II n. 10 without citing it; `15:14` listed unused Chrysostom *Expositio in Psalmos* (`PG 55`).
  - *After:* Removed all four unused entries from `21-homily-note.tex` and added **St. Bede** (`PL 92`, col. 331 C–D) and **St. Thomas Aquinas** (*ST* III, q. 83, a. 2, ad 2); replaced the *In Ps. 101* paraphrase in `20-homily.tex` with St. Augustine's bound and cited *In Ps. 109 (110)*, n. 16 teaching (`la eternidad no tiene «cuándo»`); removed unused `Expositio in Psalmos` (`PG 55`) from `15-concise-apparatus.tex`.

- **`B11` — Bound remaining verified St. Anastasia collation passages & completed Corpus Corporum credit (`research/source-bindings.toml`, `research/source-dispositions.toml`, `propers/verified.md`, `sections/09`, `10`, `15`, `21`):**
  - *Before:* Only `christmas-dawn-anastasia-collect` bound; Corpus Corporum / University of Zurich credit missing or incomplete across `10`, `15`, and `21`.
  - *After:* Bound verified `christmas-dawn-anastasia-secret` (`n. 127`, `sha256:f47f44d4...`) and `christmas-dawn-anastasia-postcommunion` (`n. 130`, `sha256:53000042...`); credited **`Corpus Corporum de la University of Zurich vía Wikisource latina`** consistently across `09`, `10`, `15`, and `21`.

---

## Important Findings Remediation (`I1`–`I12`)

- **`I1` — Eliminated environment, disposition, and audit jargon (`web-edition.toml`, `02`, `07`, `09`, `10`, `14`, `15`):** Replaced the execution-environment wording in `web-edition.toml` with `performed in this offline environment`; deleted every `(resumida en prosa)` from `10` and `15`; rewrote `09:8` and `15:5` in natural book-Spanish; stripped audit narration from `02:4`; trimmed inline publisher/city/year imprints out of prose in `07` and `14`.
- **`I2` — Eliminated unlabelled non-Torres-Amat `«...»` Scripture quotes (`01`, `04`, `06`, `08`, `13`, `14`):** Converted ad-hoc inline biblical paraphrases to clean indirect discourse without guillemets (reserving `«...»` strictly for verbatim Torres Amat study texts and patristic quotations).
- **`I3` — Restored dual Vulgate/Hebrew psalm numbering (`04`, `06`, `08`, `14`, `research/scope.md`, `research/interpretations.md`):** Added `(89)`, `(93)`, `(96)`, `(98)`, `(110)`, `(118)` across every patristic, table, and research psalm citation from Ps 9 to Ps 147.
- **`I4` — Rewrote `sections/13-concise-themes.tex`:** Condensed the opening apparatus recap to a single 102-word thesis paragraph; enforced strictly `≤2` consecutive prose paragraphs in every division (`consec=1` or `2` everywhere) with every paragraph `≤113` words; wove concrete patristic reasoning (Hilary, Augustine, Gregory, Bede, Chrysostom, Ambrose, Jerome, Aquinas, Durandus, Schuster) throughout all three Masses.
- **`I5` — Upgraded `sections/20-homily.tex` & `sections/21-homily-note.tex`:** Removed both Q&A transitions (`20:19`, `20:21`); added natural U.S. Hispanic `ustedes` pastoral direct address (`sus familias`, `sus trabajos`, `sus almas`, `Acérquense... lleven... a sus casas y a su trabajo`); removed the meta-announcer before the closing call; explicitly attributed `nadie busca a Cristo con pereza` to St. Ambrose (`20:23`); aligned `21-homily-note.tex` honestly with actual `ustedes` usage and updated exact spoken word count (**1,555 words**).
- **`I6` — Removed Spanish AI clichés and interpretive `lectura` (`04`, `06`, `07`, `08`, `13`, `14`, `20`):** Replaced `vertebra`, `itinerario`, `espejo`, `claves`, `arco histórico`, `entrelazan`, `en clave...`, `gozo fecundo`, `sella`, `umbral`, and every non-liturgical `lectura` with direct theological Spanish.
- **`I7` — Removed closing roll calls (`04`, `05`) and unbundled Lane IV attribution (`07`):** Deleted `04:84` and `05:56`; rewrote `07:6` crediting Gregory, Aquinas, Durandus, Schuster, and Guéranger individually with each writer's own contribution.
- **`I8` — Restored numbered subsections in `07-lane`:** Converted all four `\subsection*` headings to numbered `\subsection` and standardized the final heading to `\subsection{Los cuatro sentidos según la Interpretación IV}`.
- **`I9` — Expanded `S.J.` in `main.tex` & bound AAS 52 *Variationes* (`10-references.tex`, `02`, `09`, `15`, `research/context.md`, `source-bindings.toml`):** Expanded `de la Compañía de Jesús (S.J.)` in `10-references.tex`; bound verified `christmas-handbook-1962-hist-variationes-proprio-de-tempore-christmas` (`AAS 52`, p. 709, `sha256:79d06f38...`) and cited `Variationes in Proprio de Tempore, n. 21 (AAS 52, p. 709)` alongside `RG 124 e`.
- **`I10` — Fixed Jerome *In Zach.* II tail (`06`) & Aquinas `ad 1` header (`04`):** Replaced the out-of-sequence biblical lemma tail in `{jeronimo-in-zac-2-9-9-rey}` with Jerome's actual commentary sentence (`Non erunt praelia, omnibus Christi adventu et nativitate pacatis`); updated `{tomas-st-iii-35-2-7-natividades}` attribution to `Summa Theologiae III, q. 35, a. 2 y a. 7 (cuerpo y ad 1)`.
- **`I11` — Executed `main.pdf` Page-Budget Tightening Plan:** Tightened `03-detailed-commentary.tex` (removing pre-argued patristic and prayer duplication), deleted roll calls in `04`/`05`, and consolidated repeated canon/Octave recitations in `01`/`07`, reducing `main.pdf` from **49 pp. -> 47 pp.** (comfortably inside the 20–50 pp. envelope).
- **`I12` — Verified `synthesis.pdf` layout integrity after `13`/`14` revisions:** Re-compiled `synthesis.pdf` in 3 passes; confirmed **11 pp.** total, `inventory` + `overview` + 4 senses strictly on `\abspage{1}`, chronology on pp. 2–3, `themes` strictly on pp. 4–5 (max 113 words/para, max 2 consecutive paras), and `commentary` starting on p. 6.

---

## Minor / Polish Findings Remediation (`P1`–`P8`)

- **`P1`:** Corrected Schuster Vol. 1 third-Mass citation from `p. 372` -> **`p. 373`** and refined Gregory VII phrasing (`fijada después de la época de san Gregorio VII en Santa María la Mayor`) across `07`, `14`, `research/context.md`, and `research/interpretations.md`.
- **`P2`:** Sharpened Leo *Sermo XXII*, cap. 3 (`05`) `Verax namque misericordia Dei` -> **`La veraz misericordia de Dios`**.
- **`P3`:** Preserved Chrysostom's genuine Greek 2nd-person singular in `{crisostomo-jn-11-2-carne}` (`04`: `cuando escuches... no te turbes ni desfallezcas`).
- **`P4`:** Clarified Mame 1922 pagination (`p. 329 para el Prefacio de Navidad y cabeceras propias de Infra Actionem; Canon común en p. 341`) across `10`, `15`, `propers/verified.md`, `research/context.md`, and `research/source-bindings.toml`.
- **`P5`:** Updated 26–27 Dec rubric references to **`RG 68 a, 109 c`** (St. Stephen) and **`RG 69, 91–92, 107–109, 111 b`** (Sunday within the Octave) in `02-appointed-text.tex` and `research/context.md`.
- **`P6`:** Unified `{leon-serm-21-3-dignidad}` wording (`partícipe de la naturaleza divina... antigua bajeza... Acuérdate`) identically across `05`, `14`, and `20`.
- **`P7`:** Consolidated full 2026 Friday abstinence canons and day-by-day Octave schedule once in `02-appointed-text.tex` with concise callbacks in `01-opening.tex` and `07-lane`.
- **`P8`:** Noted `proper-study-v1` schema informational behavior (`section-references: not in scope`), no defect.

---

## Final Verification Gate Summary (Post-Remediation, All Exit 0)

| Gate / Build Check | Result | Details |
| --- | --- | --- |
| `tools/proper-chronology record --check` | **PASS (0)** | `research/chronology.toml` current (20 scriptural elements, 60 corpus assertions) |
| `tools/proper-chronology annotations --presentation orientation-v4 --check` | **PASS (0)** | `chronology-annotations.tex` & `chronology-table.tex` current (68 rows, 41 candidates) |
| `tools/document-types refresh` | **PASS (0)** | Leaf current |
| `scripts/_proper_study.py source-dispositions --mode source` | **PASS (0)** | 63/63 bindings reconciled with exact `binding_sha256` |
| 3-pass `pdflatex` proof builds (`.scratch/lanes/b3/`) | **PASS (0)** | `main.pdf`: **47 pp**; `synthesis.pdf`: **11 pp** (`inventory`+`overview`+4 senses on `\abspage{1}`, `themes` pp. 4–5); `homily.pdf`: **5 pp** (**1,555** spoken words); 0 overfull > 15pt (max 0.00pt); 0 undefined refs |
| `tools/check-proper-components --phase content --aux` | **PASS (0)** | `Proper component manifests valid: 1.` |
| `tools/check-generation-metadata` | **PASS (0)** | `1 canonical record(s), 0 inherited record(s)` |
| `tools/document-schema check` | **PASS (0)** | `1 documents, 3 outputs: 0 source schema errors.` |
| `tools/check-web-edition` | **PASS (0)** | `1 eligible, 0 conditional, 0 ineligible` |
| Pandoc + Markdown/HTML audit (`.scratch/lanes/b3/web/`) | **PASS (0)** | `main`: **27,489 w** (`00f98c90...`, 90/90 links); `synthesis`: **5,993 w** (`1f06e06b...`); `homily`: **2,466 w** (`a431c8f0...`); 0 unresolved links, 0 raw TeX macros, 0 empty `<th>` |
| `tools/check-content-preflight --edition leaf` | **PASS (0)** | 63 bindings, 39 renderings (43 blocks), 0 vosotros, 0 English leakage, 0 house-voice violations |
| `tools/check-content-preflight --edition research` | **PASS (0)** | 39 blocks, 18 references-used, all held loci cited |
| `tools/check-content-preflight --edition synthesis` | **PASS (0)** | 4 blocks, 10 references-used, Spanish citation format clean |
| `tools/check-content-preflight --edition homily` | **PASS (0)** | 10 references-used (all 10 actually preached/cited), 0 unused |
