# Blind-Reader Cold Review — La Natividad del Señor (1962 Roman Rite, `es-US`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/06-nativity-of-the-lord`
- **Occasion audited:** *In Nativitate Domini* — All three Christmas Masses (Midnight, Dawn with St. Anastasia commemoration, Day), Friday 25 December 2026 (`roman-1962` universal calendar)
- **Editions audited:** Research study (`main.tex`, `sections/01`–`10`, reported 49 pp.), Concise comparative study (`synthesis.tex`, `sections/11`–`15`, reported 11 pp.), Homily & source note (`homily.tex`, `sections/20`–`21`, reported 5 pp.), plus `publication.toml`, `proper-components.toml`, `web-edition.toml`, `propers/verified.md`, and all files under `research/`.
- **Audit method:** Independent cold reading of all 17 `.tex` sections and all leaf manifests/records; automated verification via `scripts/_proper_study.py source-dispositions --mode source` (exit 0), `tools/check-content-preflight --edition leaf` (17/17 pass), and `tools/calendar-days` (`2026-12-25` through `2026-12-29`); direct character-by-character verification of all 15 Torres Amat Scripture blocks, all non-scriptural `spanishwitness` quotations, Patrologia Latina / Patrologia Graeca / CSEL / Corpus Thomisticum / Durandus / Schuster / Mame 1922 / AAS 52 / 1917–1983 CIC witnesses, and license metadata directly against `src/sources/` on disk. *(Note: No LaTeX compilation, PDF rendering, or headless browser visual capture was executed during this read-only review; page counts cited below reflect `web-edition.toml` and TeX source inspection.)*

## Executive Verdict & Finding Counts

**Verdict: HOLD — Requires Revision Before Publication.**

Although the study builds a serious, orthodox, structurally ambitious three-Mass Spanish (`es-US`) synthesis with zero *vosotros* forms, 15/15 verbatim Torres Amat Scripture blocks, accurate core 1960 rubric numbers for the feast day itself, and clean automated preflight results, cold verification directly against `src/sources/` uncovered **11 Blocking**, **12 Important**, and **8 Minor/Polish** defects—including a primary-source conflation of St. Leo's Tome (*Epistola XXVIII*) into *Sermo XXI*, fabricated Torres Amat scan-collation verification claims, invented/mistranslated clauses in all four reused quotations in `14-concise-commentary.tex` (including rendering Greek `ἄνωθεν` as *"desde abajo"* and inventing *"de la inmortalidad"* inside a Bede block quote), systematically wrong `PL 24` column numbers for St. Jerome, a factual error on the 1962 Christmas Octave formulary (29–31 December), postconciliar Mass-part leakage (*oraciones sobre las ofrendas*), an unattributed/misplaced St. Augustine *Enarratio in Ps. 101* paraphrase in the homily, and four unused patristic references in `21-homily-note.tex`. Furthermore, at **49 pp.** (`web-edition.toml`), `main.pdf` sits just 1 page below the 50-page ceiling and needs targeted trimming alongside these repairs.

| Severity | Count | Key Categories |
| --- | ---: | --- |
| **Blocking (`B1`–`B11`)** | **11** | Primary-source misquotation/invention (`B1`, `B2`), fabricated scan-collation & `verified` state inflation (`B3`, `B4`), wrong `PL 24` columns (`B5`), postconciliar leakage (`B6`), 1962 Octave formulary error (`B7`), missing `calendar-days` JSON (`B8`), numbered `\section{Referencias}` (`B9`), unused/omitted references & misplaced Augustine source in homily (`B10`), missing St. Anastasia bindings & incomplete Corpus Corporum credit (`B11`) |
| **Important (`I1`–`I12`)** | **12** | Sandbox/audit jargon (`I1`), unlabelled non-Torres-Amat inline `«...»` Scripture quotes (`I2`), missing dual psalm numbers (`I3`), `13-concise-themes.tex` prose walls & missing Fathers (`I4`), homily craft/Q&A/`ustedes` mismatch (`I5`), Spanish AI clichés & interpretive `lectura` (`I6`), closing roll calls & attribution bundling (`I7`), `07-lane` starred `\subsection*` TOC drop (`I8`), unexpanded `S.J.` & unbound `RG 124 e` (`I9`), Jerome lemma splice & Aquinas `ad 1` omission (`I10`), 49-page ceiling risk (`I11`), `synthesis.tex` layout guard (`I12`) |
| **Minor / Polish (`P1`–`P8`)** | **8** | Schuster p. 373 / Gregory VII phrasing (`P1`), `Verax` rendering & `Secretas` plural consistency (`P2`), Chrysostom 2nd-person singular vs. plural (`P3`), Mame 1922 p. 329 vs. p. 341 clarity (`P4`), `RG 69` vs. `RG 68 a` in `context.md` (`P5`), unified Leo quote cadence (`P6`), repeated abstinence/Octave recitations (`P7`), `proper-study-v1` informational note (`P8`) |

---

## Blocking Findings (`B1`–`B11`)

### B1. Primary-source misquotation: Leo's Tome (*Epistola XXVIII*) stitched into a block quotation attributed to *Sermo XXI*, cap. 2
- **Files & lines:**
  - `sections/04-lane-eternal-generation-and-logos.tex:58–59` (`{leon-serm-21-2-naturalezas}`)
  - `research/renderings.toml:241–250`
- **Current text (`04-lane:58–59`):**
  > `\begin{spanishwitness}{San León Magno, Sermo XXI in Nativitate Domini I, cap. 2 (traducción propia del latín)}{leon-serm-21-2-naturalezas}`
  > `...a fin de que, como convenía a nuestros remedios, uno y el mismo mediador entre Dios y los hombres, el hombre Cristo Jesús, pudiera morir por lo uno y no pudiera morir por lo otro.`
- **Proof on disk:** Direct verification of `src/sources/works/jacques-paul-migne/patrologia-latina-volume-54/editions/1881-paris-garnier/artifacts/ia-djvu-text-581056f8/patrologiaecursu0054mign_djvu.txt` at *Sermo XXI*, cap. II (`PL 54`, col. 192) reads:
  > `Salva igitur proprietate utriusque substantiae, et in unam coeunte personam, suscipitur a majestate humilitas, a virtute infirmitas, ab aeternitate mortalitas: et ad dependendum nostrae conditionis debitum, natura inviolabilis naturae est unita passibili, Deusque verus et homo verus, in unitatem Domini temperatur; ut quod nostris remediis congruebat, unus atque idem Dei hominumque mediator (I Tim. II, 5), et mori posset ex uno, et resurgere posset ex altero.`
  - The words `homo Christus Jesus, et mori posset ex uno, et mori non posset ex altero` do **not** occur in *Sermo XXI*, cap. 2; they belong to Leo's **Tome to Flavian (*Epistola XXVIII*, cap. 3, `PL 54`, col. 763)** (and a composite passage at col. 400). The first half of the block translates *Sermo XXI*, cap. 2 (`Deusque verus et homo verus in unitatem Domini temperatur`), while the closing clause silently substitutes the wording of *Epistola XXVIII*, cap. 3.
- **Concrete fix:** Correct `04-lane:59` directly from *Sermo XXI*, cap. 2 (`PL 54`, col. 192): replace `el hombre Cristo Jesús, pudiera morir por lo uno y no pudiera morir por lo otro.` with **`pudiera morir por lo uno y resucitar por lo otro.`** (and update `research/renderings.toml:241–250` accordingly).

### B2. Fabricated clause, reversed syntax, and opposite-meaning Greek mistranslation across all four reused `spanishwitness` blocks in `14-concise-commentary.tex` (and divergent rendering in `20-homily.tex`)
- **Files & lines:**
  - `sections/14-concise-commentary.tex:15–16` (`{jeronimo-in-is-3-9-6-angel}` vs. `06-lane:34`)
  - `sections/14-concise-commentary.tex:27–28` (`{beda-in-luc-2-7-pan-camino}` vs. `05-lane:30`)
  - `sections/14-concise-commentary.tex:39–40` (`{crisostomo-tit-5-3-casa}` vs. `06-lane:14`)
  - `sections/14-concise-commentary.tex:45–46` (`{leon-serm-21-3-dignidad}` vs. `05-lane:46` and `20-homily.tex:27`)
- **Current text & proof on disk:** Automated preflight (`quotation-sources`) only verifies that each key exists in `renderings.toml`; it did not catch that all four reused keys in `14-concise-commentary.tex` print **different Spanish translations** from `05`/`06` and introduce three direct primary-source errors:
  1. **Invented words inside Bede quotation (`14:28`):** Prints `Es envuelto en pañales viles aquel que nos había de restituir la primera túnica de la inmortalidad.` Bede's verified Latin (`PL 92`, col. 331 C–D) reads only `Qui totum mundum vario vestit ornatu, pannis vilibus involvitur, ut nos stolam primam recipere valeamus`—there is **no** *"de la inmortalidad"* anywhere in Bede's sentence (accurately rendered `la primera túnica` in `05:30`). In addition, `14:28` silently drops the two intervening sentences (`Qui omnia fecit...` and `Cujus thronus caelum est...`) without `[...]` ellipses.
  2. **Opposite-meaning Greek mistranslation in Chrysostom (`14:40`):** Prints `la derriba hasta los cimientos y la edifica de nuevo desde abajo`. Chrysostom's Greek (`PG 62`, *Hom. V in Tit.*, n. 3, `complete-greek-homilies-3d29f0d8/source.txt`) reads: `ἀλλὰ μέχρι τῶν θεμελίων αὐτὴν καταλύσας, οὕτως ἄνωθεν ἀνίστησι καὶ ἀνακαινίζει· οὕτω καὶ αὐτὸς ἐποίησεν· οὐκ ἐπεσκεύασεν ἡμᾶς, ἀλλ’ ἄνωθεν κατεσκεύασε`. The Greek adverb **`ἄνωθεν`** means *"from above"* or *"anew / from the beginning"* (accurately translated `desde lo alto` / `desde arriba` in `06:14`), **never** *"desde abajo"* (*"from below"*).
  3. **Reversed syntax & inserted clause in Jerome (`14:16`):** Prints `En lugar de estos seis nombres, los Setenta tradujeron un solo título: «Ángel del gran consejo» [...] Aterrados, según supongo, por la majestad de estos nombres...`. Jerome's Latin (`PL 24`, col. 133–134) reads in the opposite order: `Qua nominum majestate perterritos LXX reor non esse ausos de puero dicere, quod aperte Deus appellandus sit, et caetera: sed pro his sex nominibus posuisse, quod in Hebraico non habetur, magni consilii angelum`. Inserting `"tradujeron un solo título"` and inverting the clause order breaks verbatim quotation fidelity (compare `06:34`, which follows Jerome's Latin faithfully).
  4. **Divergent wording under the same key (`14:46` and `20:27` vs. `05:46`):** Under `{leon-serm-21-3-dignidad}`, `05:46` prints `consorte de la naturaleza divina... antigua vileza... Recuerda`, whereas `14:46` and `20:27` print `partícipe de la naturaleza divina... antigua bajeza... Acuérdate`.
- **Concrete fix:** Enforce single-owner quotation fidelity: every excerpt in `14-concise-commentary.tex` and `20-homily.tex` that reuses a key from `research/renderings.toml` must reproduce an exact, faithful subset of the verified translation in `05`/`06` (with `[...]` marking any omitted intervening sentences), removing *"de la inmortalidad"* from Bede, correcting *"desde abajo"* to *"desde lo alto"* in Chrysostom, restoring Jerome's exact order and wording from `06:34`, and unifying `{leon-serm-21-3-dignidad}` across `05:46`, `14:46`, and `20:27`.

### B3. Fabricated Torres Amat scan-collation verification claims (`scan-collation-f5fb50f1` & `scan-corrections-26102476`)
- **Files & lines:**
  - `research/source-bindings.toml:323–341`
  - `research/source-dispositions.toml:406–426`
- **Current text (`source-bindings.toml:324–341`):**
  > `source_id = "artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.scan-collation-f5fb50f1"`
  > `states = ["cataloged", "acquired", "inspected", "verified"]`
  > `loci = ["Ps.2.7", "Is.9.6", "Luke.2.1-20", "John.1.1-14", "Tit.2.11-15", "Heb.1.1-12"]`
  > `context = "Registro de colación facsimilar de Torres Amat (Montaner y Simón, 1883-1884) consultado para verificar la integridad de las perícopas navideñas; control negativo confirmando ausencia de erratas pendientes sobre los versículos de Navidad."`
  - `scan-corrections-26102476` makes the parallel claim.
- **Proof on disk:** Direct inspection of `src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/artifacts/scan-collation-f5fb50f1/artifact.toml` explicitly states that this collation covers **only 191 verses from the First and Second Sundays of Advent (Year B)** plus 5 chapter-numbering deltas, and warns verbatim: *"Verses not listed here have not been collated on the scans."* Programmatic scanning of `scan-collation.tsv` confirmed **zero** Christmas verses (`Ps 2:7`, `Is 9:6`, `Luke 2:1-20`, `John 1:1-14`, `Tit 2:11-15`, `Heb 1:1-12`) appear in the file. Claiming `verified` status and a *"control negativo"* on Christmas verses from an Advent-only collation file is a fabrication.
- **Concrete fix:** Remove `scan-collation-f5fb50f1` and `scan-corrections-26102476` from `research/source-bindings.toml` and `research/source-dispositions.toml` (they do not cover this leaf's pericopes), and record honestly in `09-scope.tex` / `research/source-bindings.toml` that the Emendatio USFM Torres Amat transcription (`CC0 1.0`) has **not** undergone scan-page collation for the Christmas pericopes.

### B4. Systematic inflation of `verified` states on uncollated OCR, DjVu, machine-text, and AI-transcribed artifacts
- **Files & lines:** `research/source-bindings.toml` — bindings `[15]` (L128, Pustet 1862 OCR `missale-romanum-1862-text-f34bc7cf`), `[30–36]` (L259–321, Torres Amat Emendatio USFM files), `[48–50]` (L425–450, Augustine *Enarrationes* Wikisource parts 9–11), `[54]` (L479, Migne `PL 54` IA DjVu OCR `ia-djvu-text-581056f8`), `[58]` (L514, Durandus 1612 Lyon IA DjVu OCR `ia-djvu-ocr-b9b266dd`), `[61]` (L543, Schuster Vol. 1 `isidore-machine-text-e78f3515`).
- **Proof on disk:** Under `guidance/sources.md`, *"An OCR, normalized text, search index, or finding aid remains a discovery aid unless separately verified as the profile requires."* Direct inspection of these artifacts confirms they are uncollated OCR/machine texts:
  - `ia-djvu-text-581056f8` (`PL 54`) contains raw OCR corruptions throughout (`cternitate`, `fedire`, `passibiliyutquod`, `1098` for `198`).
  - `ia-djvu-ocr-b9b266dd` (Durandus 1612) contains heavy early-modern OCR noise (`milfa`, `Euargeiiu`, `2ercrna`, `14` for `24`).
  - `isidore-machine-text-e78f3515` (Schuster Vol. 1) is an OCR-layer extraction with pervasive kerning splits (`The Sacra trient ary`, `u n d erfo o t`).
  - `augustine.enarrationes-in-psalmos` `edition.toml` explicitly states: *"not a collation against the printed column."*
  - `felix-torres-amat` Emendatio `edition.toml` explicitly states: *"Treat the transcription as a careful AI transcription, not a collated edition... residual rate of 0.54 faults per 1,000 words."*
- **Concrete fix:** Downgrade the `states` of all uncollated OCR/DjVu/machine-text/AI-transcription bindings listed above from `["cataloged", "acquired", "inspected", "verified"]` to `["cataloged", "acquired", "inspected"]` (removing `verified_on`), reserving `verified` strictly for visually collated passages, checked-text transcriptions, and verified primary witnesses. Update `research/source-dispositions.toml` to stay synchronized and re-run `scripts/_proper_study.py source-dispositions --mode source`.

### B5. Wrong `PL 24` column numbers for St. Jerome *Commentarii in Isaiam* III across the entire leaf
- **Files & lines:**
  - `sections/06-lane-grace-regeneration-and-shepherds-watch.tex:32`
  - `sections/08-comparison.tex:30`
  - `sections/10-references.tex:13`
  - `sections/14-concise-commentary.tex:13`
  - `sections/15-concise-apparatus.tex:15`
  - `research/scope.md:23`
  - `research/renderings.toml:327`
  - `research/source-bindings.toml:401`
  - `research/source-dispositions.toml:511`
- **Current text:** Consistently cites `PL 24, cols. 125--127 y 129--131` (for Is 9, 2 and Is 9, 6 respectively).
- **Proof on disk:** Direct inspection of `src/sources/works/jerome/commentarii-in-isaiam/editions/2026-sophia-scriptura-pl24-latin/artifacts/complete-normalized-431d312b/source.txt` (which preserves Migne's inline `PL 24` column numbers) proves:
  - **Is 9, 2** (`Populus qui ambulabat in tenebris`) begins immediately after inline marker **`128`** and continues across **`130`** (`ab Assyriis captae 130 sunt`): true columns are **`PL 24, cols. 128–130`** (not `125–127`).
  - **Is 9, 6** (`Parvulus enim natus est nobis`) begins immediately after inline marker **`132`**, and the quoted passage `Qua nominum majestate perterritos LXX... Magni consilii angelum... apostolis et apostolicis viris, 134 et sanitatem dogmatum suorum` stands in **`PL 24, cols. 132–134`** (not `129–131`).
  - *(Verified positive check: for Jerome's *Commentarii in Zachariam* II on Zac 9, 9, `edition.toml` gives total span `PL 25:1485a–1616c` and `Exsulta satis` stands at 53.1% of the file—matching `PL 25, cols. 1553–1556`, though `source.txt` strips inline column markers.)*
- **Concrete fix:** Update every occurrence of `PL 24, cols. 125--127` to **`PL 24, cols. 128--130`** and every occurrence of `PL 24, cols. 129--131` to **`PL 24, cols. 132--134`** across all 9 files listed above.

### B6. Postconciliar Mass-part leakage (`oraciones sobre las ofrendas`) in a 1962 Roman Rite study
- **Files & lines:** `sections/05-lane-manger-bread-and-sacred-exchange.tex:36`
- **Current text:**
  > `Las tres oraciones sobre las ofrendas de Navidad traducen esta teología del pesebre al lenguaje exacto del sacrificio eucarístico.`
- **Proof:** Both `guidance/liturgy/roman-1962-propers.md` and `src/sources/inventories/liturgical-terms-es-us-v1.toml` forbid importing postconciliar (1970/2002) Mass-part labels (`Oración colecta`, `Oración sobre las ofrendas`, `Oración después de la Comunión`) into a 1962 study. The 1962 Spanish term is **`Secreta`** / **`Secretas`**.
- **Concrete fix:** Replace `Las tres oraciones sobre las ofrendas de Navidad` with **`Las tres Secretas de Navidad`**.

### B7. Factual error on the 1962 Christmas Octave formulary for 29–31 December (hybrid Octave Mass, NOT "la Misa del Día")
- **Files & lines:**
  - `sections/02-appointed-text.tex:421`
  - `research/context.md:48`
- **Current text:**
  - `02-appointed-text.tex:421`: `del 29 al 31 de diciembre, días dentro de la Octava con la Misa del Día`
  - `research/context.md:48`: `Días dentro de la Octava de la Natividad (II clase, blanco; usando la Misa del Día con conmemoración de santo Tomás de Canterbury el 29 de diciembre y de san Silvestre I el 31 de diciembre)`
- **Proof on disk:** `src/sources/calendars/roman-1962/propers.yaml` lines 1971–2030 (`fifth-day-within-octave`, `sixth-day-within-octave`, `seventh-day-within-octave`, visually collated on 1962 CMAA facsimile pp. 28–31, nn. 206, 219A, 219B) establishes that `Diebus infra octavam Nativitatis Domini` (pp. 28–29) is a **hybrid Octave formulary**: it takes the **Day Mass chants and orations (`Puer natus est`)** paired with the **Dawn Mass readings (`Tit 3, 4-7` and `Lc 2, 15-20`)**—*not* `Heb 1, 1-12` and `Jn 1, 1-14`! In addition, `02-appointed-text.tex:421` omits the appointed commemorations of St. Thomas of Canterbury (29 Dec) and St. Sylvester I (31 Dec) (`RG 68 d–e`).
- **Concrete fix:** Revise both `02-appointed-text.tex:421` and `research/context.md:48` to state accurately that 29–31 December use the **propio de los días dentro de la Octava (`Puer natus est`, pp. 28–29)**—cantos y oraciones de la Misa del Día con la Epístola (`Tit 3, 4-7`) y el Evangelio (`Lc 2, 15-20`) de la Misa de la Aurora—junto con las conmemoraciones de santo Tomás de Canterbury (29 de diciembre) y san Silvestre I (31 de diciembre) conforme a `RG 68 d–e`.

### B8. Missing verbatim `calendar-days` JSON output in `research/context.md`
- **Files & lines:** `research/context.md` (lines 1–49; entire file checked)
- **Defect:** `research/context.md` contains zero `calendar-days` JSON output, violating `guidance/liturgy/roman-1962-propers.md` (which requires capturing the verbatim JSON output of `tools/calendar-days` for the studied occasion in `research/context.md`).
- **Concrete fix:** Append a fenced `json` block in `research/context.md` containing the exact verbatim output of `tools/calendar-days day --calendar roman-1962 --date 2026-12-25 --format json` (and, because `context.md` explicitly details 26–29 December occurrence, include the verbatim JSON outputs for `2026-12-26`, `2026-12-27`, `2026-12-28`, and `2026-12-29` as well, preserving the `advisory` string verbatim).

### B9. Numbered `\section{Referencias}` instead of required unnumbered `\section*{Referencias}`
- **Files & lines:** `sections/10-references.tex:2`
- **Current text:** `\section{Referencias}`
- **Proof:** `guidance/liturgy/roman-1962-propers.md` and `guidance/liturgy/postconciliar-propers.md` require the bibliography in `main.tex` to use the unnumbered heading `\section*{Referencias}` (consistent with `15-concise-apparatus.tex:7` and `21-homily-note.tex:11`).
- **Concrete fix:** Change line 2 of `sections/10-references.tex` from `\section{Referencias}` to **`\section*{Referencias}`**.

### B10. Unused references, omitted used sources, and misattributed Augustine eternity paraphrase across `20-homily.tex`, `21-homily-note.tex`, and `15-concise-apparatus.tex`
- **Files & lines:**
  - `sections/20-homily.tex:3, 5, 13, 19, 27`
  - `sections/21-homily-note.tex:7, 17, 19, 20, 21`
  - `sections/15-concise-apparatus.tex:14`
- **Defects verified on disk:**
  1. **Four whole patristic works listed in `21-homily-note.tex` are NEVER used in `20-homily.tex`:**
     - St. Hilary of Poitiers, *Tractatus super Psalmos*, *In Ps. II* (`21:17`; line 7 offers only a vague cover phrase `y el trasfondo patrístico de san Hilario de Poitiers y san Jerónimo`)
     - St. Jerome, *Commentarii in Isaiam* III & *Commentarii in Zachariam* II (`21:20`)
     - St. John Chrysostom, *Homiliae in Ioannem* (`PG 59`) and *Expositio in Psalmos* (`PG 55`) (`21:19`; only *Hom. V in Titum* `PG 62` is used in `20:21`)
     - St. Augustine, *In Iohannis Evangelium Tractatus* I–II (`PL 35`) (`21:21`; neither the inner-word analogy nor the wood-of-the-Cross image appears in `20-homily.tex`)
  2. **Three sources ACTUALLY used in `20-homily.tex` are OMITTED from `21-homily-note.tex`:**
     - **St. Bede the Venerable** (*In Lucae Evangelium Expositio* I, `PL 92`, col. 331 C–D): supplies the exact phrase **`el Pan de los Ángeles`** twice (`20:13, 27`).
     - **St. Thomas Aquinas** (*ST* III, q. 83, a. 2, ad 2): supplies the **`tres nacimientos inseparables`** frame governing the entire homily (`20:3, 19`).
     - **St. Augustine, *Enarratio in Psalmum 101 (102)*, Sermo II, n. 10 (misattributed to Ps 2, 7 in `20:5` and uncited everywhere!):** `20-homily.tex:5` says:
       > `San Agustín comprendió que ese «hoy» no marca una fecha en el almanaque. En la eternidad, predicaba a su pueblo, nada se hunde en el pasado como si hubiera dejado de ser, ni aguarda en el futuro como si aún no existiera; todo permanece abierto en un presente indivisible.`
       Direct disk verification in `wikisource-part-11-latin-text/enarrationes-part-11.txt` proves this is a near-verbatim rendering of Augustine's ***Enarratio in Psalmum 101 (102)*, Sermo II, n. 10** (*`ibi nihil est praeteritum, quasi jam non sit; nihil est futurum, quasi nondum sit`*)—**not** *In Ps. 109 (110)* n. 16 (the only *Enarratio* cited in `21-homily-note.tex:21`, which says `aeternitas non habet quando`) and **not** *In Ps. 2*! *Enarratio in Ps. 101 (102)* is not cited in `21-homily-note.tex`, `10-references.tex`, or `research/source-bindings.toml` loci.
  3. **One unused work in `15-concise-apparatus.tex`:** Line 14 lists Chrysostom's *Expositio in Psalmos* (`PG 55`), which is **never cited or used** anywhere in `synthesis.tex` (`sections/11`–`14`).
- **Concrete fix:**
  - In `21-homily-note.tex`, delete all four unused entries (Hilary, Jerome, Chrysostom `PG 59`/`PG 55`, Augustine *Tractatus* `PL 35`, and the cover phrase in line 7), and add **St. Bede** (`PL 92`, col. 331 C–D) and **St. Thomas Aquinas** (*ST* III, q. 83, a. 2, ad 2).
  - For `20-homily.tex:5`, either replace the *In Ps. 101* paraphrase with Augustine's actual *In Ps. 109 (110)*, n. 16 thought (`la eternidad no tiene «cuándo»`, already bound and cited in `21:21`) OR explicitly add *Enarratio in Ps. 101 (102)*, Sermo II, n. 10 to `source-bindings.toml` (under `wikisource-part-11-latin-text`, where it already sits on disk), `10-references.tex`, and `21-homily-note.tex` (and avoid implying Augustine uttered that sentence while preaching on Ps 2, 7).
  - In `15-concise-apparatus.tex:14`, delete *Expositio in Psalmos* (`PG 55`) and its Sophia Scriptura URL (since `synthesis.tex` does not use it).

### B11. Missing verified St. Anastasia collation bindings (`nn. 127, 130`) & incomplete Corpus Corporum / University of Zurich attribution
- **Files & lines:**
  - `research/source-bindings.toml:85` (only `christmas-dawn-anastasia-collect` bound; Secret & Postcommunion absent) vs. collation claims in `02-appointed-text.tex:4`, `09-scope.tex:6`, `15-concise-apparatus.tex:5`, and `propers/verified.md:11`
  - `sections/10-references.tex:14`, `sections/15-concise-apparatus.tex:16`, `sections/21-homily-note.tex:21`
- **Proof on disk:**
  1. All four text/scope sections claim visual collation on 1962 for St. Anastasia's **Collect, Secret, and Postcommunion (`nn. 120, 127 y 130`)**, yet `source-bindings.toml` binds only `christmas-dawn-anastasia-collect` (`n. 120`). Both remaining visually verified passages already exist on disk at `src/sources/works/catholic-church/missale-romanum/editions/vatican-typica-1962/passages/christmas-dawn-anastasia-secret.toml` (`n. 127`, p. 20, PDF p. 101) and `christmas-dawn-anastasia-postcommunion.toml` (`n. 130`, p. 20, PDF p. 101) and must be bound.
  2. For St. Augustine's *Enarrationes in Psalmos* (`wikisource-part-9/10/11-latin-text`, whose `edition.toml` names `University of Zurich Corpus Corporum` and derives from CC BY-SA 4.0 Latin Wikisource pages), `10-references.tex:14` writes only `Corpus Corporum / Wikisource latina`—omitting **`University of Zurich`** and upstream URL/credit—while `15-concise-apparatus.tex:16` and `21-homily-note.tex:21` omit `Corpus Corporum / University of Zurich` entirely.
- **Concrete fix:**
  - Add `passage.catholic-church.missale-romanum.vatican-typica-1962.christmas-dawn-anastasia-secret` and `passage.catholic-church.missale-romanum.vatican-typica-1962.christmas-dawn-anastasia-postcommunion` to `research/source-bindings.toml` and `research/source-dispositions.toml` with verified fingerprints.
  - Credit `Corpus Corporum (University of Zurich) / Wikisource latina` consistently across `10-references.tex:14`, `15-concise-apparatus.tex:16`, and `21-homily-note.tex:21` (with the Latin Wikisource / Corpus Corporum attribution matching the registered `edition.toml`).

---

## Important Findings (`I1`–`I12`)

### I1. Audit, sandbox, and disposition jargon leaked into `web-edition.toml` and reader-facing `.tex` files
- **Files & lines:**
  - `web-edition.toml:10, 15, 20`: `no headless Chromium viewport capture inside sandbox` (3 occurrences of `inside sandbox`).
  - `sections/10-references.tex:19, 21, 22, 23` & `sections/15-concise-apparatus.tex:19`: `(resumida en prosa)` (5 occurrences of internal source-disposition terminology in published bibliographies).
  - `sections/09-scope.tex:8` & `sections/15-concise-apparatus.tex:5`: `citas en bloque`, `prosa analítica española` (internal rule-compliance language).
  - `sections/02-appointed-text.tex:4`: Collation/audit narration placed at the opening of the liturgical texts (`verificados directamente sobre la edición típica de 1962 y los misales en dominio público...`).
  - `sections/07-lane-three-stations-and-threefold-nativity.tex:6, 25` & `sections/14-concise-commentary.tex:53`: Full bibliographic imprints dumped inline in analytical prose (`Londres, 1924, pp. 361--377`, `Lyon, 1612, pp. 176--177`, `Dublín, 1868, pp. 141 y 143--144`).
- **Concrete fix:**
  - Replace `inside sandbox` in `web-edition.toml` with plain factual wording (e.g., `no headless Chromium viewport capture performed in this offline environment`).
  - Delete every `(resumida en prosa)` from `10-references.tex` and `15-concise-apparatus.tex`.
  - Rewrite `09-scope.tex:8` and `15-concise-apparatus.tex:5` in natural book-Spanish (e.g., `Las citas patrísticas y medievales están traducidas directamente del latín o del griego; las obras consultadas en ediciones inglesas en dominio público se exponen únicamente en el comentario, sin citarlas textualmente.`).
  - Move the verification/collation sentence out of `02-appointed-text.tex:4` (it is already in `09-scope.tex:6`), opening `02` with a clean two-line introduction to the three Mass formularies.
  - Trim publisher/city/year imprints out of body prose in `07-lane` and `14-concise-commentary` (keep short work/book/chapter/section/page citations inline; full imprints belong in `Referencias`).

### I2. Unlabelled non-Torres-Amat Spanish Scripture wording inside `«...»` guillemets across body prose
- **Files & lines:**
  - `sections/01-opening.tex:15, 19, 23` (`«Tú eres mi hijo, yo te engendré hoy»`, `«En los resplandores de los santos, del seno antes del lucero te engendré»`)
  - `sections/04-lane-eternal-generation-and-logos.tex:28, 34, 40` (`«hecho tanto más excelente que los ángeles...»`, `«Tu trono, oh Dios, permanece por los siglos de los siglos»`, `«Tú en el principio, Señor, fundaste...»`)
  - `sections/08-comparison.tex:32` & `sections/14-concise-commentary.tex:35` (`«por las obras de justicia que nosotros hubiésemos hecho»`, `«seguidor de buenas obras»` — Torres Amat reads `á causa de las obras de justicia que nosotros hubiésemos hecho` and `celoso de las buenas obras`)
  - `sections/13-concise-themes.tex:15` & `sections/14-concise-commentary.tex:9, 11` (`«desde las entrañas antes del lucero te engendré»`, `«Hijo mío eres tú, yo te he engendrado hoy» (Sal 2, 7)` — applying Heb 1, 5 wording to Sal 2, 7! — and `«hecho tanto superior a los ángeles»`)
- **Defect:** `09-scope.tex:7` states that Spanish Scripture quotations follow Torres Amat verbatim, yet prose sections repeatedly put ad-hoc Latin renderings inside `«...»` without either matching Torres Amat or phrasing them in indirect discourse.
- **Concrete fix:** Either align every inline `«...»` Scripture quotation verbatim with the verified Torres Amat text already printed in `02-appointed-text.tex` (for example, `«Tú eres mi hijo; yo te he engendrado hoy»` for Sal 2, 7; `«celoso de las buenas obras»` for Tit 2, 14), or convert short thematic echoes into indirect prose without guillemets (while keeping explicit Latin phrases in `\latin{...}` where the Vulgate wording itself is under discussion).

### I3. Missing dual psalm numbering (Vulgate + Hebrew) on patristic and table psalm citations
- **Files & lines:**
  - `sections/04-lane-eternal-generation-and-logos.tex:24` (`Salmo 109`)
  - `sections/06-lane-grace-regeneration-and-shepherds-watch.tex:52` (`Salmo 92`, `Salmo 117, 22--27`, `Salmo 97`)
  - `sections/08-comparison.tex:9, 17, 18` (`\work{In Ps.} 109`, `\work{In Ps.} 97`, `Sal 92, 97 y 117`)
  - `sections/14-concise-commentary.tex:60, 68` (`\work{Ps.} 109`, `\work{Ps.} 97`)
  - `research/scope.md:16, 21, 23, 27–30, 36, 39, 44` & `research/interpretations.md:46`
- **Defect:** Under `guidance/liturgy/roman-1962-propers.md` and prompt #4, every psalm citation from Ps 9 to Ps 147—including patristic citations—must carry dual Vulgate/Hebrew numbering (`Sal 92 [93]`, `Sal 97 [98]`, `Sal 109 [110]`, `Sal 117 [118]`).
- **Concrete fix:** Add the Hebrew equivalent in parentheses or brackets (`(93)`, `(98)`, `(110)`, `(118)`, or `[93]`, `[98]`, `[110]`, `[118]` inside parenthetical citations) to every instance listed above.

### I4. `13-concise-themes.tex` structural & substantive defects (consecutive-paragraph ceiling broken throughout; opens with apparatus instead of thesis; zero Fathers named)
- **Files & lines:** `sections/13-concise-themes.tex:5–35`
- **Defects:**
  1. **Violates `≤2 consecutive prose paragraphs` in every single division:** Lines 5–9 have **3** consecutive paragraphs before the first subheading; lines 13–17 have **3** under Medianoche; lines 21–25 have **3** under Aurora; lines 29–35 have **4** under Día.
  2. **Apparatus opening instead of theological thesis:** Lines 5–9 spend three full paragraphs recapping the 2026 date, class, octave, trination canon, Friday abstinence, psalm-numbering convention, vestments, Creed, Preface, and Last Gospel—nearly all of which are already printed in `11-concise-inventory.tex` on page 1 and `15-concise-apparatus.tex` at the end.
  3. **Zero Fathers named:** Across the entire 2-page `Themes and Movement` section, **not a single Church Father or Doctor is named**, violating `guidance/liturgy/propers-three-documents.md` (*"Fill them with textual detail and the Fathers' reasoning — what each text says, keeps and omits, and who reads it how"*).
- **Concrete fix:** Cut lines 5–9 down to **one** crisp opening thesis paragraph stating the doctrinal movement of the three Christmas Masses (folding only the essential Friday-abstinence/trination link briefly if needed). Under each of the three Mass subheadings (`Medianoche`, `Aurora`, `Día`), enforce `≤2` consecutive prose paragraphs (using a compact bulleted or run-in thematic/liturgical checkpoint or clean subsection break) and weave in concrete patristic reasoning (e.g., Hilary/Augustine on `hodie` and `ex utero`, Gregory/Bede on Bethlehem and the manger, Chrysostom/Ambrose on `Tit 3` and the shepherds, Jerome on `Is 9, 6` LXX vs. Hebrew, Schuster/Aquinas on the Roman stations and triple nativity) while keeping every paragraph `≤120` words and keeping `synthesis.pdf` at 10–12 pp.

### I5. `20-homily.tex` craft defects: Q&A rhetorical fragments, near-absent `ustedes` address contradicting `21-homily-note.tex`, meta-announcer before closing response, and unattributed Ambrose maxim
- **Files & lines:**
  - `sections/20-homily.tex:1, 19, 21, 23, 29`
  - `sections/21-homily-note.tex:8`
- **Defects:**
  1. **Q&A fragments answered in the next breath:**
     - `20:19`: `Si Dios se ha inclinado así para desposar nuestra carne, ¿qué fruto pide hoy su tercer nacimiento, el nacimiento por la gracia en nuestra propia vida? San Pablo escribe a Tito...`
     - `20:21`: `¿Por qué necesitábamos nacer de nuevo en vez de un leve retoque exterior? San Juan Crisóstomo lo explicaba con una imagen...`
     Both break spoken-preaching flow with didactic Q&A transitions.
  2. **Nominal-only `ustedes` address vs. `21-homily-note.tex:8` claim:** The entire 1,550-word homily contains only **one** occurrence of `ustedes` (`20:21`: `en ustedes y en mí`), and the closing call (`20:29`) remains entirely in 1st-person plural (`acerquémonos... llevemos`). Yet `21-homily-note.tex:8` asserts `Todas las evocaciones escriturísticas habladas en español de ustedes se integran en discurso indirecto pastoral`—even though **zero** `ustedes` verb or pronoun forms appear in any Scripture echo!
  3. **Stiff meta-announcer before closing response (`20:29`):** `Ante tanta misericordia cabe una respuesta concreta: acerquémonos hoy a este altar...` telegraphs *"here comes the concrete response"* instead of simply delivering the concrete invitation directly to the congregation.
  4. **Unattributed patristic maxim (`20:23`):** `Nadie busca a Cristo con pereza` translates St. Ambrose (*In Luc.* II, 53: `nemo enim pigre quaerit Christum`) without naming Ambrose in the homily, even though `21-homily-note.tex:7, 18` cites Ambrose as a preached source.
- **Concrete fix:**
  - Recast the two Q&A questions in `20:19` and `20:21` as direct declarative transitions (`Ese abajamiento de Dios no nos deja intactos: san Pablo escribe a Tito...`; `No bastaba un leve retoque exterior, como explicaba san Juan Crisóstomo...`).
  - Bring natural, warm U.S. Hispanic **`ustedes`** direct address into the application and closing invitation (`20:27–29`, e.g., `Acérquense hoy a este altar... lleven...`), remove the meta-announcer `Ante tanta misericordia cabe una respuesta concreta:`, and align `21-homily-note.tex:8` accurately with how `ustedes` is actually used (not claiming `ustedes` in Scripture echoes where none exist).
  - Attribute `Nadie busca a Cristo con pereza` naturally to St. Ambrose in `20:23` (`como decía san Ambrosio, nadie busca a Cristo con pereza`).
  - Re-count spoken words in `20-homily.tex` after edits (target 1,450–1,650 words) and update the exact number in `21-homily-note.tex:6`.

### I6. Spanish AI clichés and interpretive `lectura` across all three editions
- **Files & lines:**
  - **AI clichés:**
    - `06-lane:46` (`vertebra`)
    - `07-lane:21` (`itinerario`, `espejo`), `07-lane:25` (`añade dos claves medievales`), `07-lane:31` (`completa el arco histórico`, `entrelazan`), `07-lane:43` (`entrelazamiento`)
    - `08-comparison.tex:31` (`en clave dogmática`), `08-comparison.tex:35` (`gozo fecundo`)
    - `13-concise-themes.tex:33` (`sella las tres Misas`)
    - `14-concise-commentary.tex:25` (`en clave sacramental`), `14-concise-commentary.tex:53` (`reconstruye el itinerario`, `sella al amanecer`, `umbral de la Octava`)
    - `20-homily.tex:1` (`cruzado el umbral del tiempo`)
  - **Interpretive `lectura` (outside liturgical Scripture reading):**
    - `04-lane:24` (`segunda lectura profética`)
    - `07-lane:4` (`Ninguna lectura meramente abstracta`)
    - `08-comparison.tex:18` (`lectura pascual`)
    - `14-concise-commentary.tex:69` (`lectura pascual`), `14-concise-commentary.tex:73` (`doble lectura tomista`)
- **Concrete fix:** Replace every instance with concrete, classic theological Spanish: `ordena`/`articula` (not `vertebra`), `recorrido estacional`/`orden`/`reflejo` (not `itinerario`/`espejo`), `dos principios`/`dos criterios` (not `claves`), `completa la secuencia histórica`/`enlazan`/`correspondencia` (not `arco histórico`/`entrelazan`), `desde la dogmática`/`sacramentalmente` (not `en clave...`), `culmina`/`cierra`/`inicio de la Octava` (not `sella`/`umbral`), `entrado en el tiempo` (not `cruzado el umbral del tiempo`), and `exposición`/`sentido`/`exégesis` (not interpretive `lectura`).

### I7. Closing roll-call summaries in Lanes I–II & attribution bundling in Lane IV
- **Files & lines:**
  - `sections/04-lane-eternal-generation-and-logos.tex:84` (`Bajo esta primera luz, cada pieza de las tres Misas halla su centro cristológico...`)
  - `sections/05-lane-manger-bread-and-sacred-exchange.tex:56` (`Bajo esta segunda interpretación, las ofrendas y los cantos de las tres Misas convergen...`)
  - `sections/07-lane-three-stations-and-threefold-nativity.tex:6` (`El beato Alfredo Ildefonso Schuster (...), santo Tomás de Aquino (...) y san Gregorio Magno (...) sostienen esta interpretación...`)
- **Defect:** `04:84` and `05:56` are templated closing roll calls that re-list all Mass parts right before the four-senses block (contrary to `guidance/editorial.md` and `propers-three-documents.md`), while `07:6` credits three authors from the 6th, 13th, and 20th centuries collectively with *"holding this interpretation"* instead of naming each author's distinct contribution.
- **Concrete fix:** Delete the closing roll-call paragraphs `04:84` and `05:56` (also saving ~300 words / ~0.7 pp. toward the 50-page ceiling). Rewrite `07:6` so each witness is credited strictly with his own contribution (Gregory's eyewitness testimony to the three papal Masses, Aquinas's theological account of the triple nativity, Durandus's three ages and Gospel pairing, Schuster's stational archaeology, and Guéranger's devotional synthesis).

### I8. Starred `\subsection*` headings in `07-lane` excluded from the Table of Contents
- **Files & lines:** `sections/07-lane-three-stations-and-threefold-nativity.tex:8, 19, 33, 39`
- **Defect:** Lanes I–III (`04`, `05`, `06`) use numbered `\subsection{...}` and `\subsection{Los cuatro sentidos según la Interpretación I/II/III}`, whereas Lane IV (`07`) uses starred `\subsection*{...}` and generic `\subsection*{Los cuatro sentidos de la Escritura}`, omitting all four subsections of Lane IV from the TOC and breaking structural symmetry.
- **Concrete fix:** Change all four `\subsection*{...}` commands in `07-lane` to `\subsection{...}`, and rename line 39 to `\subsection{Los cuatro sentidos según la Interpretación IV}`.

### I9. Unexpanded acronym (`S.J.`) in `main.tex` & missing AAS 52 *Variationes* binding for Holy Innocents (`28 Dec`)
- **Files & lines:**
  - `sections/10-references.tex:21` (`San Roberto Belarmino, S.J.` — never expanded in `main.tex`, whereas `15-concise-apparatus.tex:20` expands `Compañía de Jesús (S.J.)`)
  - `sections/02-appointed-text.tex:421`, `sections/10-references.tex:6`, `sections/15-concise-apparatus.tex:5, 11`, `research/context.md:47`, `research/source-bindings.toml`
- **Defect:**
  1. First-use acronym expansion is required independently in each standalone edition; `S.J.` is unexpanded in `main.tex`.
  2. `RG 124 e` is cited across the leaf for Holy Innocents' red vestments (*Gloria* and *Alleluia* in 1962), yet `RG 124 e` is not bound as a verified AAS 52 passage in `source-bindings.toml`. Meanwhile, the exact verified AAS 52 passage on disk establishing Holy Innocents' 1962 red vestments, *Te Deum*, *Gloria*, and *Alleluia*—`passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-hist-variationes-proprio-de-tempore-christmas` (*Variationes in Proprio de Tempore*, cap. IV, n. 21, `AAS 52`, p. 709)—was left unbound.
- **Concrete fix:** Expand `de la Compañía de Jesús (S.J.)` in `10-references.tex:21` (matching `15:20`), bind `christmas-handbook-1962-hist-variationes-proprio-de-tempore-christmas` in `source-bindings.toml` / `source-dispositions.toml`, and cite `Variationes in Proprio de Tempore, n. 21 (AAS 52, p. 709)` alongside `RG 124 e`.

### I10. Out-of-sequence biblical lemma splice in Jerome *In Zach.* II (`06:42`) & merged articles without `ad 1` in Aquinas (`04:80`)
- **Files & lines:**
  - `sections/06-lane-grace-regeneration-and-shepherds-watch.tex:42` (`{jeronimo-in-zac-2-9-9-rey}`)
  - `sections/04-lane-eternal-generation-and-logos.tex:80–81` (`{tomas-st-iii-35-2-7-natividades}`)
- **Proof on disk:**
  1. In `06:42`, the final sentence `[...] «Y destruiré la cuadriga de Efraím y el caballo de Jerusalén, y será quebrado el arco de guerra, y hablará paz a las naciones».` reproduces the continuous biblical lemma that appears **before** Jerome's exposition (`Hanc prophetiam... Exsultat ergo Sion...`) in `jerome.commentarii-in-zachariam/.../source.txt`, splicing an earlier lemma onto the end of his commentary on v. 9 (where Jerome comments on `quadrigam`, `equum`, `arcus belli`, and `loquetur pacem` in separate sentences across a long paragraph).
  2. In `04:80–81`, `{tomas-st-iii-35-2-7-natividades}` combines *ST* III, q. 35, a. 2 (`corpus`), a. 7 (`corpus`), and a. 7 **`ad 1`** (`convenienter Bethlehem elegit nativitati, Ierusalem vero passioni`) without citing `ad 1` in the attribution header.
- **Concrete fix:** In `06:42`, replace the misplaced lemma tail with Jerome's actual commentary sentence from the same locus (`Et interim secundum litteram haec loquitur: Non erunt praelia, omnibus Christi adventu et nativitate pacatis... Et loquetur pacem gentibus...`) or end the block cleanly after `«Aprendan de mí, que soy manso y humilde de corazón»`. In `04:80`, update the attribution to `Summa Theologiae III, q. 35, a. 2 y a. 7 (cuerpo y ad 1)`.

### I11. `main.pdf` page-budget danger (49 pp. — 1 page below the 50-page ceiling)
- **Files & lines:** `web-edition.toml:10` (`49 pp`, `29,467` rendered words; authored TeX plain text `24,826` words across `01`–`10`).
- **Risk:** Adding the missing St. Anastasia bindings/text clarifications, Corpus Corporum attribution, `S.J.` expansion, Octave hybrid correction, and Jerome/Leo fixes risks pushing `main.pdf` to 50–51 pp. (breaching the 20–50 pp. envelope).
- **Concrete fix:** Apply the **Page-Budget Tightening Plan** at the end of this review (primarily trimming duplication in `03-detailed-commentary.tex` and removing closing roll calls in `04`/`05` and repeated abstinence/Octave recitations in `01`/`07`) to recover **2–4 pages** and settle `main.pdf` safely at **45–47 pp.**

### I12. `synthesis.pdf` layout guard during `13-concise-themes.tex` revision
- **Files & lines:** `sections/11-concise-inventory.tex`, `sections/12-concise-overview.tex`, `sections/13-concise-themes.tex`, `sections/14-concise-commentary.tex`, `sections/15-concise-apparatus.tex` (`web-edition.toml:15`: `11 pp, Page 1 inventory+overview settled on abspage 1`).
- **Defect / guard:** Rewriting `13-concise-themes.tex` (`I4`) and restoring faithful quotation subsets in `14-concise-commentary.tex` (`B2`) will shift line counts. Verify after re-compilation that: (a) `11`+`12` remain strictly on p. 1, (b) the 68-row chronology remains on pp. 2–3, (c) `13-concise-themes.tex` stays strictly within pp. 4–5 with `≤2` consecutive prose paragraphs and `≤120` words per paragraph, and (d) total `synthesis.pdf` remains strictly inside **10–12 pp.**

---

## Minor / Polish Findings (`P1`–`P8`)

### P1. Schuster page citation (`p. 372` vs. `p. 373`) & Gregory VII station phrasing
- **Files & lines:** `sections/07-lane-three-stations-and-threefold-nativity.tex:16`; `sections/14-concise-commentary.tex:53`
- **Proof on disk:** In Schuster, *The Sacramentary*, Vol. 1 (`isidore-machine-text-e78f3515/source.txt`), *The Third Mass—in Daylight* starts on **p. 373** (not p. 372), and reads: *"Up to the time of Gregory VII (1073–85) the third Christmas station was held, as was usual in Rome on very solemn days, at St Peter's... in those troublous times when the Pope was actually torn from the altar ad praesepe... caused the Liberian Basilica to be preferred as being nearer to the Lateran."* Saying `devolvió la tercera estación a Santa María la Mayor` (`07:16`) implies Santa María la Mayor was the older site (when St. Peter's was older!), and `trasladado luego... por san Gregorio VII` (`14:53`) slightly overstates Gregory VII's personal decree.
- **Concrete fix:** Change `p. 372` to **`p. 373`** in `07:16` and phrase both places accurately: `trasladada después de la época de san Gregorio VII (1073–1085) a Santa María la Mayor` / `fijó después la tercera estación en Santa María la Mayor`.

### P2. Minor lexical polish in Leo *Sermo XXII*, cap. 3 (`05:40`)
- **Files & lines:** `sections/05-lane-manger-bread-and-sacred-exchange.tex:40` (`{leon-serm-22-3-justicia}`)
- **Note:** `Verax namque misericordia Dei` (`PL 54`, col. 196) is rendered `La verdadera misericordia de Dios` (`Verax` = *"veraz"* / *"verdadera"*); `novos homo sic contemperatus est veteri` is rendered `se unió`. Both are acceptable, though `La veraz misericordia de Dios` captures Leo's nuance (*truthful/just* mercy) more sharply.

### P3. Chrysostom *Hom. XI in Ioannem* 2nd-person singular rendered as plural (`04:53`)
- **Files & lines:** `sections/04-lane-eternal-generation-and-logos.tex:53` (`{crisostomo-jn-11-2-carne}`)
- **Note:** Greek `ὅταν ἀκούσῃς... μὴ θορυβηθῇς, μηδὲ καταπέσῃς` (`PG 59`) is 2nd-person singular (*"cuando escuches... no te turbes ni desfallezcas"*), rendered as plural `cuando escuchen... no se turben ni desfallezcan`. Acceptable in `es-US`, or can be kept literally singular (`cuando escuches...`) to distinguish it from Chrysostom's genuine plural addresses (`¿Ven ustedes...?` in *Hom. II in Heb.*).

### P4. Clarifying Mame 1922 `p. 329` vs. `p. 341` for the Christmas *Communicantes*
- **Files & lines:** `research/context.md:31`; `propers/verified.md:13`; `sections/10-references.tex:8`
- **Verified nuance on disk:** Inspection of `ordinary-proper-canon-la-20261026-34961eae/text.tsv` and `coldrev-1962-ordinary-praefatio-de-nativitate.toml` confirms that in Tours Mame (1922), **both** the *Praefatio de Nativitate* and the proper Christmas *Communicantes* head (*Infra Actionem*) are printed on **p. 329 (PDF p. 443)**, whereas the **common** *Communicantes* inside the Canon stands on **p. 341 (PDF p. 455)**. Adding a brief parenthetical—`Mame 1922, p. 329 (Prefacio y cabeceras propias de Infra Actionem; Canon común en p. 341)`—prevents any ambiguity with the Canon pagination.

### P5. Rubric citation precision for 26 and 27 December in `research/context.md` and `02-appointed-text.tex`
- **Files & lines:** `research/context.md:45`; `sections/02-appointed-text.tex:421`
- **Note:** `research/context.md:45` cites `RG 69, 108–111` for St. Stephen (26 Dec), whereas `RG 69` governs Sunday within the Octave (27 Dec) and **`RG 68 a`** governs St. Stephen (with `RG 109 c` defining the Octave commemoration as privileged). Similarly, `02:421` cites `RG 91--92, 107--108 y 111 b` for 27 Dec and can cleanly add `RG 69` and `RG 109`.

### P6. Unifying `{leon-serm-21-3-dignidad}` lexical register when resolving `B2`
- **Files & lines:** `sections/05-lane-manger-bread-and-sacred-exchange.tex:46`; `sections/14-concise-commentary.tex:46`; `sections/20-homily.tex:27`
- **Note:** When unifying `{leon-serm-21-3-dignidad}` under `B2`, preferring `partícipe de la naturaleza divina... antigua bajeza... Acuérdate` (or `consorte... vileza... Recuerda` uniformly) across all three editions will give natural spoken clarity in the homily without sacrificing literal fidelity to `consors` / `vilitatem` / `Memento`.

### P7. Repeated verbatim recitation of the 2026 Friday abstinence canons and Octave calendar across `main.tex`
- **Files & lines:** `sections/01-opening.tex:8`; `sections/02-appointed-text.tex:421`; `sections/07-lane-three-stations-and-threefold-nativity.tex:37`
- **Note:** All three sections repeat the full citation chain (`1917 CIC c. 1252 § 4`, `c. 1247 § 1`, `1983 CIC c. 1251`) and the day-by-day Octave listing (26–31 Dec, 1 Jan). Keeping the full rubrical/canonical summary in `02:421` and concise cross-references in `01:8` and `07:37` improves readability and reclaims space.

### P8. `proper-study-v1` schema informational note
- **Files & lines:** `publication.toml:18`
- **Note:** `tools/check-content-preflight --edition leaf` reports `section-references: not in scope: the leaf does not state proper-study v21 or later`. No defect (matches the repository's current `proper-study-v1` template), recorded solely for completeness.

---

## Verified-Clean / Passed-on-Disk Checklist

The following high-risk items were audited directly on disk and verified **clean** (preserve intact during revisions):
1. **1960 *Codex rubricarum* & canon law core numbers for 25 December:** White vestments (`RG 119–120`, never `RG 118` or `RG 124` for Christmas), Nativity Preface (`RGMR 484 a–b`, never `494 a`), Day Mass Last Gospel omitted (`RGMR 510 b`, never `510 a`; Midnight & Dawn retain Jn 1:1–14 under `RGMR 509`), trination (`1917 CIC c. 806 § 1`, never `RGMR 518 b`), Creed *Et incarnatus est* genuflection (`RGMR 518 b`) & Day Gospel genuflection (`RGMR 522 b`), Friday abstinence cessation (`1917 CIC c. 1252 § 4` / `c. 1247 § 1` vs. `1983 CIC c. 1251`, without misapplying postconciliar `solemnidad` to 1962), Sunday 27 Dec 2026 St. John commemoration at Low and Conventual Masses (`RG 108`), and 13 Nov 1962 St. Joseph Canon insertion (`AAS 54`, p. 873).
2. **All 15 Torres Amat block quotations in `02-appointed-text.tex`:** Verified character-for-character verbatim against the tracked Emendatio TSV files in `src/sources/works/felix-torres-amat/` (15/15 exact matches).
3. **Core Latin propers (`02-appointed-text.tex` & `propers/verified.md`):** All nine principal Christmas orations, the three St. Anastasia commemoration prayers (`Da, quaesumus...`, `Accipe, quaesumus...`, `Satiasti, Domine...`), *Dies sanctificatus*, *Praefatio de Nativitate*, and the Midnight/Dawn-Day *Communicantes* heads match Mame 1922 / `propers.yaml` without Latin corruption.
4. **Verified faithful direct Latin/Greek translations (outside `B1`, `B2`, `I10`):** Hilary *In Ps. II*, Augustine *In Ps. 109 (110)* n. 16, *Tract. in Io.* I n. 8 & II n. 2, *Serm.* 185 & 191, *In Ps. 97 (98)* nn. 1 & 3; Chrysostom *Hom. I–II in Heb.*, *Hom. XI in Ioannem* n. 2, *Hom. V in Tit.* nn. 1 & 3 (in `06:14`); Gregory *Hom. VIII* nn. 1–2 (including Lot, Josue, and Apoc 22:9); Cyril *In Luc.* 2, 7; Bede *In Luc.* I (in `05:30`); Ambrose *In Luc.* II nn. 50–55; Leo *Sermo XXII* cap. 3 & *Sermo XXVII* cap. 4; Durandus *Rationale* VI, cap. XIII, nn. 17 & 21 (verified against Lyon 1612 pp. 176–177).
5. **Spanish register & open licenses (except `B11` Corpus Corporum credit):** Zero *vosotros*/*vuestro*/*os* anywhere in the leaf; `Mizardellorsa` + Latin Wikisource URL (`CC BY-SA 3.0`), `University of Leipzig / Open Greek and Latin`, Sophia Scriptura URLs cleanly without `/read/`, and `CC0 1.0` properly credited across `10`, `15`, and `21`.
6. **Concise study & homily safeguards:** `15-concise-apparatus.tex` contains **no** false `"p. 2"` chronology reference; `20-homily.tex` matches its stated spoken word count (**1,550 words** exact), contains **zero** lectern imperatives (`Escuchen`, `Miren`, `Fíjense`, `Piensen`), **zero** demographic/life-inventory lists, **zero** sequential Missal tour, and **zero** modern copyrighted Scripture quotations inside `«...»`.
7. **Automated tools:** `scripts/_proper_study.py source-dispositions --mode source` exits `0`; `tools/check-content-preflight --edition leaf` passes all 17 checks.

---

## `main.pdf` Page-Budget Tightening Plan (49 pp. → Target 45–47 pp.)

`main.pdf` currently stands at **49 pp.** (`web-edition.toml:10`, authored plain word count `24,826` words), leaving only 1 page of headroom below the 50-page ceiling. Applying the fixes above without tightening risks pushing `main.pdf` to 50–51 pp. The following surgical cuts remove genuine duplication without losing a single primary witness, rubric, or theological argument:

| Target Section | Current Plain Words | Duplication / Bloat Identified | Concrete Cut | Est. Savings |
| --- | ---: | --- | --- | ---: |
| `03-detailed-commentary.tex` | 3,043 | Re-explains every oration already summarized under each Latin prayer in `02-appointed-text.tex`, and pre-summarizes Hilary (Sal 2), Augustine (Sal 92/97/109), Cyril (*primogenitus*), Chrysostom (Sal 117), and Schuster (St. Anastasia, *Dies sanctificatus*) that are treated in full with block quotes in `04`–`07`. | Tighten `03` into a crisp, non-duplicative element-by-element liturgical and biblical walkthrough (~2,100–2,250 words), cross-referencing `04`–`07` instead of pre-arguing patristic exegesis twice. | **~800–950 w (~1.8–2.2 pp.)** |
| `04-lane` (`L84`) & `05-lane` (`L56`) | 3,377 / 2,516 | Closing roll-call summary paragraphs (`I7`) duplicating both the lane body and the immediately following four-senses block. | Delete `04:84` and `05:56` outright. | **~300 w (~0.7 pp.)** |
| `01-opening.tex` (`L8`), `02-appointed-text.tex` (`L4`), `07-lane` (`L37`) | 1,534 / 6,435 / 2,486 | Threefold repetition of the full 2026 Friday-abstinence canon chain and day-by-day Octave calendar (`P7`), plus audit narration in `02:4` (`I1`) and verbose inline imprints in `07:6, 25` (`I1`). | Keep full canon/Octave detail once in `02:421`; trim `01:8` and `07:37` to concise 2-line callbacks; remove `02:4` collation recap and inline publisher imprints in `07`. | **~250–350 w (~0.6–0.8 pp.)** |
| **Total Net Reclaimed** | — | — | — | **~1,350–1,600 w (~3.0–3.7 pp.)** |

**Projected post-revision length:** **~45–47 pp.**, comfortably inside the 20–50 pp. target with zero risk of crossing 50 pp. even after adding the St. Anastasia passages, Corpus Corporum attribution, and `S.J.` expansion.
