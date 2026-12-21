# Independent Blind-Reader Cold Review — El Bautismo del Señor (Año B) (`PC-S10-B`)

- **Target Leaf:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s10-baptism-of-the-lord-year-b`
- **Shared Formulary Owner:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s10-baptism-of-the-lord/propers/verified.md`
- **Liturgical Occurrence:** Fiesta del Bautismo del Señor (*In Baptismate Domini*), Año B (Leccionario n. 21; domingo 10 de enero de 2027; cierre del Tiempo de Navidad)
- **Review Date:** 2026-12-21
- **Reviewer Role:** Independent blind-reader cold reviewer (zero-trust audit across all six dimensions)
- **Overall Verdict:** **FAIL — Remediation Required** (`7 Blocking`, `7 Important`, `5 Minor / Polish`)

---

## Executive Summary

The three-document study of **El Bautismo del Señor (Año B)** exhibits strong liturgical architecture, clean U.S. Hispanic `ustedes` register (zero *vosotros* leaks in authored prose or `own-rendering` blocks), verified calendar/precedence resolution for Sunday 10 January 2027, verbatim Torres Amat (1883–1884) block quotations, verbatim Sabbatismus Spanish quotations for St. Peter Chrysologus, accurate first-use acronym expansions across all three editions, and clean zero-overfull LaTeX builds (`main.pdf` 42 pp., `synthesis.pdf` 11 pp., `homily.pdf` 5 pp.).

However, deep primary-source verification uncovered **seven blocking defects** that prevent publication:
1. **B1:** Ten `own-rendering` blocks from Latin bypass **verified, tracked CC BY-SA 4.0 Spanish translations (`Sabbatismus`) already on disk** for St. Bede (*In Marcum*), St. Hilary (*In Matthaeum*), and St. Jerome (*In Isaiam*, *In Matthaeum*), while prose falsely asserts that only St. Peter Chrysologus has a published Sabbatismus Spanish witness.
2. **B2:** Over fifteen **inline `«...»` Scripture quotations** across `main` and `synthesis` are **not** verbatim Torres Amat and echo copyrighted modern Spanish / Mexican *Leccionario* phrasing (e.g., `«Éste es mi Hijo amado; escúchenlo»`, `«Tú eres mi Hijo amado; en ti me complazco»`, `«él los bautizará en el Espíritu Santo»`, `«Dios ungió con el Espíritu Santo y con poder a Jesús de Nazaret»`, `«alianza del pueblo y luz de las naciones»`).
3. **B3:** Severe **primary-source fidelity defects** in `own-rendering` blocks and exegetical prose: a mistranslation reversing St. Jerome's literal argument (`jerome-is-55-1`), two **reverse-order cross-section splices** (`chrysostom-acts-23`, `augustine-jn-5`), silent reconstruction of mid-word **Greek OCR lacunae** (`cyril-is-42-6-7`, `cyril-is-55-1-2`, `cyril-is-55-4-5`), widespread **unbracketed omissions** (including a ~210-word omission in `augustine-jn-6` printed in both `main` and `synthesis`), an interpolated adverb absent from tracked Migne Latin (`augustine-1jn-10`), an erroneous locus citation on St. Ambrose (`ambrose-lc-2-83` quotes `II, §91` under `II, §83`), and a factual misreading of Ambrose *De Mysteriis* §26 (`el vellón de Gedeón` instead of fire from heaven at Jerobaal's sacrifice, Jdg 6:21).
4. **B4:** `synthesis.pdf` **fails the `interpretive-pagination-v1` gate**: the generated 20-row chronology table overflows onto **pp. 2–3**, pushing `themes` to **pp. 4–5** and `commentary` to **p. 6** (with p. 3 ~75% blank and p. 5 ~50% blank).
5. **B5:** **USCCB Mexican *Leccionario* inaccuracy and unverified offline refrain assertions**: all three documents falsely state that the Mexican *Leccionario* is *"aprobado para (uso en) las diócesis de los Estados Unidos por la USCCB"* while omitting the official USCCB *"por motivos de permisos de impresión"* rationale (`liturgical-spanish-us-rights-v1.toml`), AND assert unverified Responsorial Psalm refrains and append `11b` to `Sal 29` (`11b` is absent from `propers.yaml` line 6314 and the Spanish USCCB page was never fetched).
6. **B6:** **Reference-list & attribution defects**: missing chronology bibliography credits (*The Catholic Encyclopedia* vols. 1, 4, 8, 9, 10, 14; *Douay-Rheims*; *NABRE*; Pontifical Biblical Commission 1912) in **both** `95-referencias.tex` and `synthesis/90-aparato.tex`; two unused works in `homily/90-nota.tex` (Clementine Vulgate and Wilson 1915 *Hadrianum*); banned internal repo/digitization strings (`eBible latvuc`, `es-torres-amat-1884`, `rev. ed91552c`, `byztxt/byzantine-majority-text`) printed to readers; and missing upstream URLs for Swete `First1KGreek` (`CC BY-SA 4.0`), Emendatio (`CC0 1.0`), and Corpus Thomisticum.
7. **B7:** `sections/synthesis/10-inventario.tex:9, 23` and `sections/synthesis/30-temas.tex:11, 35` omit the mandatory **uncollated antiphon disclosure** on the Entrance and Communion antiphons, printing only `consultar libro de altar`.

---

## Automated Verification & Build Ledger

| Check / Tool | Scope | Result | Notes |
| :--- | :--- | :--- | :--- |
| `tools/tpt calendar-days day --calendar postconciliar --date 2027-01-10 --format json` | Calendar & precedence | **PASS** | Matches `instance/manifest.md` verbatim (`baptism-of-the-lord`, Feast of the Lord, Table II n. 5, Christmas Time, Sunday Cycle B, Weekday Cycle I, Epiphany 2027-01-03, OT begins 2027-01-11). |
| `tools/check-content-preflight` (`leaf`, `research`, `synthesis`, `homily`) | All 4 editions | **PASS (exit 0)** | 102 bindings valid; 59 `spanishwitness` blocks / 52 `renderings.toml` entries; 0 *vosotros* leaks; 0 restricted reproductions; 0 structural meta-labels; 0 printed source IDs. *(Automated screens do not catch inline non-TA guillemets, bypassed Sabbatismus works, own-rendering fidelity errors, or missing chronology credits.)* |
| `tools/check-proper-components --phase content` | Component manifest | **PASS (exit 0)** | Schema valid, though lane `carrying_authors` diverge from `sections/40–60` prose (**I3**). |
| `tools/check-generation-metadata` | Provenance | **PASS (exit 0)** | `unknown` canonical record valid, but `instance/manifest.md:5` contradicts it by claiming `proper-study v22` (**I1**). |
| `tools/document-schema check` | 3-doc schema | **PASS (exit 0)** | 1 document, 3 outputs, 0 source schema errors. |
| `tools/check-web-edition` | Web eligibility | **PASS (exit 0)** | Metadata valid, but live `tools/web-edition` reveals `main` HTML word count drift (`25,370` vs `25,463` in `web-edition.toml`) (**I2**). |
| `scripts/_proper_study.py source-dispositions --mode source` | Dispositions | **PASS (exit 0)** | 102 bound sources reconciled 1:1 with `source-bindings.toml`. |
| Out-of-tree `pdflatex` (2 passes each) | `main`, `synthesis`, `homily` | **BUILD PASS / GATE FAIL** | 0 TeX errors, 0 overfull boxes (`main.pdf` 42 pp., `synthesis.pdf` 11 pp., `homily.pdf` 5 pp.); **FAILS** `interpretive-pagination-v1` on `synthesis.pdf` (**B4**); TOC missing `Referencias` + 2-line header on `main.pdf` p. 2 + 11-line widow p. 3 on `homily.pdf` (**I5**). |
| Torres Amat block verification (11 blocks) | `20-textos-senalados.tex` | **PASS** | All 11 `spanishwitness` blocks match `src/sources/works/felix-torres-amat/.../*.tsv` verbatim (including `ta-sal-28-1-11` and `Mark.1.7–11` collated in `scan-collation.tsv`). |
| Sabbatismus block verification (3 blocks) | `30-comentario-detallado.tex`, `synthesis/40-comentario.tex` | **PASS** | All 3 Peter Chrysologus blocks match `spanish-paragraphs-040c0924/source.txt` verbatim (minor terminal punctuation closure only). |
| Host-path & environment-leak scan | All leaf files | **PASS** | Zero local host paths, temporary directory paths, or execution-environment strings anywhere in the leaf. |
| Acronym first-use expansion scan | `main`, `synthesis`, `homily` | **PASS** | `NUALC`, `OLM`, `IGMR`, `Vg.`, `LXX`, `CEPL`, `CEM`, `USCCB`, `NT`, `CC0 1.0`, `CC BY-SA 4.0`, `PL`, `PG`, `CSEL`, `ST`, `CPG` expanded on first use in every edition where they appear. |
| Homily spoken word count & pulpit norms | `sections/homily/10-homilia.tex` | **MOSTLY PASS** | Exact spoken count = **1,580 words** (matches `90-nota.tex:6`); natural cadence; 4 Fathers named naturally (Ambrosio, Cirilo, Agustín, Tomás); zero lectern imperatives, Q&A, demographic lists, hand-Communion assumptions, or `«...»` quotes; single unified closing invitation. Minor prose defects (`luminosa`, `el hecho de que`) noted under **I4**. |

---

## Blocking Findings (`B1`–`B7`)

### B1 — Bypass of 10 verified, tracked CC BY-SA 4.0 Sabbatismus Spanish translations already on disk, plus false uniqueness claim
- **Files & Lines:**
  - `research/renderings.toml` (entries `bede-mc-1-7-8`, `bede-mc-1-9-11`, `bede-mc-9-6`, `hilary-mt-2`, `jerome-is-12-4`, `jerome-is-42-1`, `jerome-is-42-5`, `jerome-is-55-1`, `jerome-is-55-10`, `jerome-mt-3-13-17`)
  - `sections/30-comentario-detallado.tex:8, 28, 48, 60, 76, 94, 144, 190, 220, 232, 244`
  - `sections/90-alcance.tex:13`
  - `sections/synthesis/40-comentario.tex:5`
  - `research/source-bindings.toml` & `research/source-dispositions.toml`
- **Issue:** Under `guidance/editorial.md`, `guidance/liturgy/postconciliar-propers.md`, and `workflows/fragments/proper-study/spanish-authoring-es.md`, a Spanish (`es-US`) study must prefer verified, tracked, open-licensed Spanish translations already held in `src/sources/` before composing `own-rendering` translations from Latin or Greek. Four tracked CC BY-SA 4.0 Sabbatismus Spanish editions (`Inversiones San Juan Diego / Sabbatismus`) with `states = ["cataloged", "acquired", "inspected", "verified"]` (`verified_on = "2026-12-16"`) already hold exact Spanish passage records covering **ten** of this leaf's `own-rendering` blocks:
  1. `bede-mc-1-7-8` (`30-comentario-detallado.tex:220`) → `passage.bede.in-marci-evangelium-expositio.2026-sabbatismus-es.mark-1-4-8`
  2. `bede-mc-1-9-11` (`30-comentario-detallado.tex:244`) → `passage.bede.in-marci-evangelium-expositio.2026-sabbatismus-es.mark-1-9-11`
  3. `bede-mc-9-6` (`30-comentario-detallado.tex:190`) → `passage.bede.in-marci-evangelium-expositio.2026-sabbatismus-es.mark-9-1-7`
  4. `hilary-mt-2` (`30-comentario-detallado.tex:232`) → `passage.hilary-of-poitiers.commentarius-in-matthaeum.2026-sabbatismus-spanish.2`
  5. `jerome-is-12-4` (`30-comentario-detallado.tex:144`) → `passage.jerome.commentarii-in-isaiam.2026-sabbatismus-spanish.4-12-4`
  6. `jerome-is-42-1` (`30-comentario-detallado.tex:48`) → `passage.jerome.commentarii-in-isaiam.2026-sabbatismus-spanish.12-42-1`
  7. `jerome-is-42-5` (`30-comentario-detallado.tex:60`) → `passage.jerome.commentarii-in-isaiam.2026-sabbatismus-spanish.12-42-5`
  8. `jerome-is-55-1` (`30-comentario-detallado.tex:76`) → `passage.jerome.commentarii-in-isaiam.2026-sabbatismus-spanish.15-55-1`
  9. `jerome-is-55-10` (`30-comentario-detallado.tex:94`) → `passage.jerome.commentarii-in-isaiam.2026-sabbatismus-spanish.15-55-10`
  10. `jerome-mt-3-13-17` (`30-comentario-detallado.tex:28`) → `passage.jerome.commentariorum-in-evangelium-matthaei.2026-sabbatismus-spanish.liber-1-6`
  - Furthermore, `sections/30-comentario-detallado.tex:8`, `sections/90-alcance.tex:13`, and `sections/synthesis/40-comentario.tex:5` falsely assert that *only* St. Peter Chrysologus is quoted from Sabbatismus's Spanish translation.
- **Required Fix:** Replace all 10 `own-rendering` blocks with verbatim excerpts from their verified CC BY-SA 4.0 Sabbatismus Spanish passage records (verifying each against the Latin control, and keeping Latin `PL` controls alongside), update `research/renderings.toml`, `source-bindings.toml`, `source-dispositions.toml`, `95-referencias.tex`, and `synthesis/90-aparato.tex` with full `Inversiones San Juan Diego (Sabbatismus)` + `CC BY-SA 4.0` + canonical work URL attribution, and correct the uniqueness statements in `30-comentario-detallado.tex:8`, `90-alcance.tex:13`, and `synthesis/40-comentario.tex:5`.

---

### B2 — Non-Torres-Amat / modern-Spanish Scripture wording inside inline `«...»` guillemets (Copyright & Quotation Hygiene)
- **Files & Lines:**
  - `sections/10-apertura.tex:52`
  - `sections/30-comentario-detallado.tex:58, 86, 92, 142, 150, 160, 168, 188, 214, 216, 218, 248, 282, 284, 290`
  - `sections/40-interpretacion-teofania-trinitaria.tex:20, 24`
  - `sections/60-interpretacion-alianza-agua-sangre.tex:14, 18, 22`
  - `sections/synthesis/10-inventario.tex:17`
  - `sections/synthesis/40-comentario.tex:39`
- **Issue:** Every inline Spanish Scripture quotation inside `«...»` must be verbatim Torres Amat (1883–1884); modern Spanish translations and Mexican *Leccionario* phrasing must never appear inside quotation marks. Direct comparison against `src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/artifacts/verse-text-*/*.tsv` identified widespread non-Torres-Amat inline quotes, several echoing copyrighted modern Lectionary text:
  - `«Éste es mi Hijo amado; escúchenlo»` (`10-apertura.tex:52`, `30-comentario-detallado.tex:188`, `synthesis/10-inventario.tex:17`; also `«Éste es... escúchenlo»`, `40-interpretacion-teofania-trinitaria.tex:24`) — Torres Amat `Mc 9, 6`: `Éste es mi Hijo carísimo: escuchadle á él.`
  - `«Tú eres mi Hijo amado; en ti me complazco»` / `«Tú eres mi Hijo amado»` (`30-comentario-detallado.tex:214, 248`, `40-interpretacion-teofania-trinitaria.tex:24`) — Torres Amat `Mc 1, 11`: `Tú eres el Hijo mio querido: en tí es en quien me estoy complaciendo.`
  - `«él los bautizará en el Espíritu Santo»` (`30-comentario-detallado.tex:218`) — Torres Amat `Mc 1, 8`: `mas él os bautizará con el Espíritu Santo.`
  - `«Yo el Señor te he llamado en justicia, te he tomado por la mano y te he preservado; te he puesto como alianza del pueblo y luz de las naciones»` / `«alianza del pueblo y luz de las naciones»` (`30-comentario-detallado.tex:58`, `60-interpretacion-alianza-agua-sangre.tex:14`, `synthesis/40-comentario.tex:39`) — Torres Amat `Is 42, 6`: `Yo el Señor te he llamado por amor ó celo de la justicia, te he tomado por la mano, y te he preservado: te he puesto para ser el reconciliador del pueblo, y luz de las naciones:`.
  - `«Dios ungió con el Espíritu Santo y con poder a Jesús de Nazaret»` / `«ungiera con el Espíritu Santo y con poder»` (`30-comentario-detallado.tex:150`, `40-interpretacion-teofania-trinitaria.tex:20`) — Torres Amat `Hch 10, 38`: `con el Espíritu Santo, y su virtud á Jesus de Nazareth`.
  - `«el que vino con agua y con sangre; no solo con el agua, sino con el agua y con la sangre»` (`30-comentario-detallado.tex:160`; `60-interpretacion-alianza-agua-sangre.tex:18, 22`) — Torres Amat `1 Jn 5, 6`: `Jesu-Christo es el que vino á lavar nuestros pecados con agua y sangre: no vino con el agua solamente, sino con el agua y con la sangre.`
  - Additional non-verbatim Scripture guillemets: `«misericordias fieles de David»` (`30-comentario-detallado.tex:86`, TA `Is 55, 3`: `misericordias prometidas á David`), `«la gracia y la verdad vinieron por Jesucristo»` (`30-comentario-detallado.tex:86`, TA `Jn 1, 17`: `mas la gracia, y la verdad fué traida por Jesu-Christo`), `«mientras puede ser hallado»` (`30-comentario-detallado.tex:92`, TA `Is 55, 6`: `mientras pueda ser hallado`), `«que es el Señor de todos»` (`30-comentario-detallado.tex:150`, TA `Hch 10, 36`: `el cual es el Señor de todos`), `«el Espíritu, el agua y la sangre»` (`30-comentario-detallado.tex:168`, TA `1 Jn 5, 8`: `el Espíritu, y el agua, y la sangre`), `«Verdaderamente este hombre era Hijo de Dios»` and `«posando en él»` (`30-comentario-detallado.tex:216`, TA `Mc 15, 39`: `Verdaderamente que este hombre era Hijo de Dios`; `Mc 1, 10`: `posar sobre él mismo`), `«y permaneció sobre él»` (`30-comentario-detallado.tex:282`, TA `Jn 1, 32`: `y reposar sobre él`), `«insufló en su rostro aliento de vida»` (`30-comentario-detallado.tex:284`, TA `Gn 2, 7`: `inspiróle en el rostro un soplo ó espíritu de vida`), and `«yo necesito ser bautizado por ti»` (`30-comentario-detallado.tex:290`, TA `Mt 3, 14`: `¿Yo debo ser bautizado de tí`).
  - Separately, `30-comentario-detallado.tex:142` quotes Jerome inline inside `«...»` (`«el semillero del Evangelio procedió por los apóstoles, que eran de los judíos, de las fuentes de Israel»`) with wording that disagrees with the `spanishwitness` block two lines below (`que eran judíos, desde las fuentes de Israel`, line 145).
- **Required Fix:** Either quote verbatim Torres Amat inside `«...»` (preserving its exact text) or rewrite every reference in unquoted indirect prose without `«...»` — especially removing every modern Lectionary echo (`escúchenlo`, `Tú eres mi Hijo amado; en ti me complazco`, `bautizará en el Espíritu Santo`, `alianza del pueblo`, `con el Espíritu Santo y con poder`). Where explaining a literal Latin/Greek reading (e.g., Vulgate `in foedus populi`, Greek `ἐν πνεύματι ἁγίῳ`), cite the Latin/Greek term explicitly and state its literal sense in unquoted prose.

---

### B3 — Severe primary-source fidelity defects in `own-rendering` blocks and exegetical prose
Word-for-word comparison of all 38 `own-rendering` blocks against their tracked Latin/Greek originals in `src/sources/` revealed six distinct classes of fidelity breakdown:

1. **Mistranslation reversing Jerome's argument (`jerome-is-55-1`, `sections/30-comentario-detallado.tex:76`):**
   - Tracked Latin (`15-55-1.toml`, PL 24): `Mirumque in modum emunt aquas absque pecunia; et non bibunt eas, sed comedunt.` ("y **no** las beben, sino que las comen" — Jerome immediately criticizes scribes who altered *comedite* to *bibite*).
   - Rendered text: `y no solo las beben sino que las comen` — inserting `solo` inverts Jerome's point. Also silently omits `et pecuniis` and `qui pro vobis effundetur in remissionem peccatorum` without `[...]`. *(Will also be superseded by Sabbatismus under B1.)*
2. **Two reverse-order cross-section splices disguised with `[...]`:**
   - **`chrysostom-acts-23` (`sections/30-comentario-detallado.tex:154`):** Splices a sentence from Chrysostom's *later* recapitulation (`Εἰ γὰρ μάγους οὐ περιεῖδεν...`, which occurs *after* his commentary on Acts 10:38) *ahead of* Acts 10:38 inside a single quotation block separated only by `[...]`, inverting the structure of Homily XXIII. Also inserts `desean creer` where the Greek clause reads only `καὶ βουλομένους` (`πιστεῦσαι` appears in the following sentence).
   - **`augustine-jn-5` (`sections/30-comentario-detallado.tex:292`):** Places Paragraph 11 (`Quid est quod didicit? Ipse repetat...`) *before* `[...]` and pastes Paragraph 9 (`Nemo Apostolorum dixit, Baptismus meus...`) *after* it. Also interpolates `El que me envió` into `Ipse mihi dixit, inquit` and clashes grammatical number (`No los engañen, pues, oh paloma... Paloma, reconoce`).
3. **Silent reconstruction of mid-word OCR lacunae in uncollated Greek PG 70 witnesses:**
   - **`cyril-is-42-6-7` (`sections/30-comentario-detallado.tex:66`):** Tracked Greek (`3-5-21.toml`) breaks off mid-word due to OCR truncation (`...καὶ ἐξ οἴχου φυλακῆς καθ-`), yet the rendering silently supplies unattested reconstructed Greek (`lo muestra al decir: «sacar de las cadenas a los encadenados y de la casa de prisión a los sentados en tinieblas»`) with no disclosure or bracketed ellipsis.
   - **`cyril-is-55-1-2` (`sections/30-comentario-detallado.tex:82`):** Tracked Greek (`5-2-13.toml`) reads `τοῖς Ἰουδαίοις [διελέ]γετο` ("a los judíos"), misrendered as `a todos`; drops `Πλεισταχοῦ` ("En muchísimos lugares"); and silently supplies `Acérquese, pues, a Cristo` across an OCR lacuna (`… τῷ Χριστῷ`).
   - **`cyril-is-55-4-5` (`sections/30-comentario-detallado.tex:88`):** Silently bridges an OCR lacuna in `5-2-16.toml` (`αὐτὸν οὖν, ὅτι`).
   - More broadly, the Sophia Scriptura PG Greek editions of Cyril (*In Isaiam*, *In Ioannem*), Basil (*Homiliae in Psalmos*), and Chrysostom (*Acts*, *Matthew*, *John*) are documented in their `edition.toml`/`artifact.toml` records as uncorrected archive.org/BSB OCR transcriptions containing visible garbling (`ἀ.1.1`, `φοδούμενος`, `ἀχρόδυστός`, truncated lines). Any quotation touching a damaged or truncated OCR span must either be collated against a print facsimile or summarized in prose rather than silently completed inside `spanishwitness`.
4. **Systematic unbracketed omissions inside `spanishwitness` blocks:**
   - **`augustine-jn-6` (`sections/30-comentario-detallado.tex:298` AND `sections/synthesis/40-comentario.tex:61`):** Silently omits ~210 Latin words (Acts 2 Pentecost narration, St. Stephen's martyrdom, and Christ's prayer from the cross) between `super discipulos congregatos.` and `Ergo ne Spiritu sanctificati...` with **no `[...]`**!
   - **`aquinas-st-3-39-5` (`sections/30-comentario-detallado.tex:262`):** Silently omits three intervening Latin clauses/sentences in `[III.39.5.corpus]` (`unde et baptizati fidem profitentur, et Baptismus dicitur fidei sacramentum`; `Et ad hoc significandum, Christo baptizato aperti sunt caeli`; `Unde baptizato Christo aperti sunt caeli, ut ostenderetur quod baptizatis patet via in caelum`) without `[...]`, plus drops `Luc. III`.
   - **`chrysostom-mt-12` (`sections/30-comentario-detallado.tex:16`):** Silently omits a 23-word intervening clause (`καὶ τῶν ἀκροατῶν ἕκαστος ... διά τε τὰ εἰρημένα ἅπαντα`) without `[...]`.
   - **`athanasius-catena-ps-28` (`sections/30-comentario-detallado.tex:122`):** Silently omits 4 intervening sentences between `Φωνὴ Κυρίου ἐπὶ τῶν ὑδάτων.` and `Τὴν γενομένην φησὶν ἐν τῷ Ἰορδάνῃ...` without `[...]`.
   - **`cyril-is-42-1` (`sections/30-comentario-detallado.tex:54`):** Silently omits 12 intervening words (`ὅτι καὶ ὡραῖος κάλλει παρὰ τοὺς υἱοὺς τῶν ἀνθρώπων, καὶ παραδεκτὸς ὡς`) without `[...]`.
   - **`jerome-is-55-10` (`sections/30-comentario-detallado.tex:94`):** Silently omits an entire intervening sentence (`Qui de ore procedere dicitur... per nostra verba discamus.`) without `[...]`.
   - **`bede-mc-9-6` (`sections/30-comentario-detallado.tex:190`):** Silently omits `, ut alius evangelista commemorat,` without `[...]`.
   - **`bede-1jn-5-8` (`sections/30-comentario-detallado.tex:176`):** Silently omits `, et testimonio veritatis fuit congruum,` and `post mortem` without `[...]`.
   - Minor unbracketed omissions also occur in `jerome-is-42-1` (`sive contractum`), `hilary-mt-2` (`ablutionis`), and `aquinas-st-3-39-1` (`in sermone de Epiphania`).
5. **Interpolated word absent from tracked Migne Latin (`augustine-1jn-10`, `sections/30-comentario-detallado.tex:164`):**
   - Tracked Latin (`homily-10`, PL 35): `Tanto plus errat, quanto praeter viam currit.`
   - Rendered text: `cuanto más rápido corre fuera del camino, tanto más se extravía` — supplies `más rápido` (`celerius`/`velocius`), absent from the tracked Migne witness.
6. **Locus misattribution and factual misreading in St. Ambrose:**
   - **`ambrose-lc-2-83` (`sections/30-comentario-detallado.tex:226`, `sections/synthesis/40-comentario.tex:25`, `sections/95-referencias.tex:36`, `sections/synthesis/90-aparato.tex:30`):** Passage record `2-83.toml` spans CSEL 32.4 **Book II, §§83–95** (lines 137–149). The first sentence (`baptizatus ergo est dominus...`) comes from **§83** (line 137), while the second and third sentences (`nemo refugiat...`, `unus enim mersit...`) come from **§91** (line 145). Citing the whole excerpt solely as `II, §83` misstates the locus across `main` and `synthesis`.
   - **`ambrose-myst-26` (`sections/30-comentario-detallado.tex:274, 276`):** The Latin reads `ad Hierobaal preces ignis descenderit de coelo` ("ante las plegarias de Jerobaal descendió fuego del cielo" — referring to **Judges 6:21**, fire consuming Gideon's/Jerobaal's offering). Line 276 silently replaces `Jerobaal` with `Gedeón` without brackets (`Jerobaal [Gedeón]`), and the introductory prose at **line 274** misreads the passage as **`el vellón de Gedeón`** (Judges 6:36–40, which involves dew, not fire!).
- **Required Fix:** Correct every single defect above: restore source order in `chrysostom-acts-23` and `augustine-jn-5`; insert `[...]` at every genuine omission (or restore the omitted words); never reconstruct truncated OCR text inside `spanishwitness` (summarize damaged Cyril loci in prose or stop cleanly before the lacuna); remove `más rápido` from `augustine-1jn-10`; cite Ambrose *In Lucam* as `II, §§83 y 91`; and correct `30-comentario-detallado.tex:274` from `el vellón de Gedeón` to the sacrificial fire at Jerobaal's (Gideon's) prayer (Jdg 6:21), bracketing `[Gedeón]` in line 276.

---

### B4 — `synthesis.pdf` fails `interpretive-pagination-v1` gate (Chronology overflows onto p. 3)
- **Files & Lines:** `generated/scriptural-date-location-page.tex`, `research/chronology-table.tex`, `synthesis.tex`, `sections/synthesis/30-temas.tex`
- **Issue:** Out-of-tree compilation (`synthesis.aux` zlabels and raster PNGs) confirms:
  - `triptych:concise:inventory` & `overview` + 4 senses: **p. 1** (PASS)
  - `triptych:concise:chronology:start` = **p. 2**, `triptych:concise:chronology:end` = **p. 3** (**FAIL** — 2 of the 20 rows spill onto p. 3, leaving p. 3 ~75% empty)
  - `triptych:concise:themes:start` = **p. 4**, `themes:end` = **p. 5** (**FAIL** — pushed off pp. 3–4, leaving p. 5 ~50% empty)
  - `triptych:concise:commentary:start` = **p. 6** (**FAIL** — pushed off p. 5).
  - `research/production-review.md` acknowledges that `tools/check-proper-components --phase artifacts` fails on this exact gate.
- **Required Fix:** Resolve the chronology-table overflow so `chronology` fits cleanly on **p. 2** (`chronology:start` = `chronology:end` = 2), restoring `themes` to **pp. 3–4** and `commentary:start` to **p. 5** (verifying `tools/check-proper-components --phase artifacts` passes with exit code 0). If the 20-row double-path chronology genuinely cannot fit on a single page under standard generated styling, consult the chronology layout / compact-table options rather than shipping a failing `interpretive-pagination-v1` build.

---

### B5 — False USCCB Mexican *Leccionario* "approval" claim, omission of the USCCB "printing permissions" caveat, and unverified offline Responsorial Psalm refrain assertions (`Sal 29, 11b`)
- **Files & Lines:**
  - False approval / incomplete caveat: `sections/10-apertura.tex:11`, `sections/20-textos-senalados.tex:13, 73, 88`, `sections/80-resolucion-liturgica.tex:17, 24`, `sections/90-alcance.tex:11`, `sections/95-referencias.tex:22`, `sections/synthesis/10-inventario.tex:5`, `sections/synthesis/90-aparato.tex:12, 23`, `sections/homily/90-nota.tex:10, 19`, `instance/manifest.md:18`
  - Unverified `11b` & refrain assertions: `sections/10-apertura.tex:9, 35`, `sections/20-textos-senalados.tex:71, 73, 88`, `sections/30-comentario-detallado.tex:98`, `sections/80-resolucion-liturgica.tex:15`, `sections/synthesis/10-inventario.tex:13`, `propers/verified.md:19`, `research/chronology-inputs.toml:55`
- **Issue:**
  1. Per `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` (lines 166–184), there is **no** U.S. Spanish Lectionary; the 2025 USCCB Guidelines permit any bishops'-conference-approved and Holy See-confirmed Spanish edition; and the USCCB's Spanish daily-readings pages use the Mexican *Leccionario* (CEM/CEPL) under permission with the explicit notice that **by reason of printing permissions (*por motivos de permisos de impresión*)**, the responsorial psalms posted online are those of Mexico and a parish may hear a different text. Describing the Mexican *Leccionario* as *"aprobado para (uso en) las diócesis de los Estados Unidos por la USCCB"* is inaccurate, and every single mention in the leaf drops the *"por motivos de permisos de impresión"* rationale.
  2. `src/sources/calendars/postconciliar/propers.yaml` line 6314 (verified at 200 dpi from OLM 1981) appoints `Psalm 29:1a, 2, 3ac-4, 3b, 9b-10` — **`11b` is NOT in `propers.yaml`**. Furthermore, the USCCB Spanish daily-readings page for 10 January 2027 was **not** consulted offline. Asserting `11b` and stating the exact liturgical refrains in `20-textos-senalados.tex:73` (`El estribillo litúrgico toma el v. 11b, suplicando o proclamando que el Señor bendice a su pueblo con la paz`) and `:88` (`cuyo estribillo procede del v. 3 sobre sacar agua con gozo de las fuentes de la salvación`) introduces unverified offline refrain claims that contradict both `propers.yaml` and the leaf's own offline-limit disclosure.
- **Required Fix:**
  - Replace every *"Leccionario mexicano aprobado para (uso en) las diócesis de los Estados Unidos por la USCCB"* phrase with accurate `liturgical-spanish-us-rights-v1.toml` wording: there is no U.S. Spanish Lectionary; U.S. dioceses may use a conference-approved, Holy See-confirmed Spanish *Leccionario* (commonly Mexico's CEM/CEPL edition, used by the USCCB's Spanish daily-readings site under permission), and **por motivos de permisos de impresión** (*by reason of printing permissions*), the responsorial psalm on the USCCB site follows Mexico's edition and may differ from what a given parish proclaims.
  - Remove `11b` from the verified OLM/propers.yaml citation (or verify it explicitly against OLM 1981 / an inspected primary witness and document the refrain discrepancy transparently without asserting an unverified Mexican *Leccionario* refrain offline).

---

### B6 — Missing chronology bibliography credits, unused works in `homily/90-nota.tex`, banned internal repo strings, and missing upstream CC URLs
- **Files & Lines:**
  - `sections/95-referencias.tex:11–14, 52` (and missing chronology bibliography)
  - `sections/synthesis/90-aparato.tex:19–22, 45` (and missing chronology bibliography)
  - `sections/homily/90-nota.tex:17–20, 24`
- **Issue:**
  1. **Missing chronology bibliography credits (both `main` and `synthesis`):** `generated/scriptural-date-location.tex` and `generated/scriptural-date-location-page.tex` print 20 orientation rows sourced from **The Catholic Encyclopedia** (vols. 1, 4, 8, 9, 10, 14; New York: Robert Appleton Company, 1907–1912), **Douay-Rheims Bible (Challoner)**, **New American Bible, Revised Edition (NABRE)**, and the **Pontifical Biblical Commission** (*De auctore, de tempore compositionis et de historica veritate Evangeliorum secundum Marcum et secundum Lucam*, 26 June 1912). Neither `sections/95-referencias.tex` nor `sections/synthesis/90-aparato.tex` credits any of these sources.
  2. **Unused works in `sections/homily/90-nota.tex`:**
     - Line 20 cites `H. A. Wilson, ed., Sacramentarium Gregorianum Hadrianum (Londres, 1915, pp. 17--18)` — never used in `sections/homily/10-homilia.tex` or `90-nota.tex` prose.
     - Line 18 cites `Iglesia Católica, Biblia Sacra Vulgata Clementina` — never used in `sections/homily/10-homilia.tex` (the homily's sole original-language allusion at `:10` is the Greek verb *rasgarse*, `σχιζομένους`/`ἐσχίσθη`, from Robinson–Pierpont Greek, not Vulgate `apertos`).
  3. **Banned internal repo/digitization strings printed to readers (`guidance/editorial.md`):**
     - `eBible \texttt{latvuc}` (`95-referencias.tex:12`, `synthesis/90-aparato.tex:20`, `homily/90-nota.tex:18`)
     - `\texttt{es-torres-amat-1884}` (`95-referencias.tex:11`, `synthesis/90-aparato.tex:19`, `homily/90-nota.tex:17`)
     - `rev. \texttt{ed91552c}` (`95-referencias.tex:13`, `synthesis/90-aparato.tex:21`)
     - `\texttt{byztxt/byzantine-majority-text}` (`95-referencias.tex:14`, `synthesis/90-aparato.tex:22`)
  4. **Missing upstream source URLs:** Swete's `First1KGreek` (`CC BY-SA 4.0`, `95-referencias.tex:13`, `synthesis/90-aparato.tex:21`) omits its upstream repository URL (`https://github.com/OpenGreekAndLatin/First1KGreek`); Emendatio (`CC0 1.0`) omits `https://emendatio.reverdin.eu/`; Corpus Thomisticum omits `https://www.corpusthomisticum.org/`. *(Note: all Sophia Scriptura URLs, Wikisource URL + `?action=history`, Latin Library URL, and Sabbatismus Chrysologus URL were verified clean with zero `/read/` suffixes and zero raw `.json` endpoints.)*
- **Required Fix:** Add a dedicated chronology-sources subsection/group to both `95-referencias.tex` and `synthesis/90-aparato.tex`; remove unused `Wilson 1915` and `Vulgata Clementina` from `homily/90-nota.tex`; strip all internal slugs/hashes/repo paths from reader-facing text; and add canonical upstream URLs for `First1KGreek`, Emendatio, and Corpus Thomisticum (plus the 4 newly added Sabbatismus Spanish editions from **B1**).

---

### B7 — Missing uncollated antiphon disclosure on `synthesis` p. 1 (`10-inventario.tex`) and `30-temas.tex`
- **Files & Lines:** `sections/synthesis/10-inventario.tex:9, 23`; `sections/synthesis/30-temas.tex:11, 35`
- **Issue:** `propers.yaml` and `postconciliar-seasonal-collation-v1.toml` explicitly flag both the Entrance Antiphon (*Baptizato Domino*) and the Communion Antiphon (*Ecce de quo dicebat Ioannes*) as **not read directly from the Missal (uncollated leads)**. While `main` (`10-apertura.tex:15, 71`, `20-textos-senalados.tex:11, 17, 166`, `90-alcance.tex:11`) and `synthesis/90-aparato.tex:12` disclose this properly, `sections/synthesis/10-inventario.tex:9, 23` and `sections/synthesis/30-temas.tex:11, 35` say only `consultar libro de altar` / `texto oficial en el libro de altar`, concealing their uncollated status from any reader of pp. 1–5.
- **Required Fix:** Explicitly disclose `no comprobada en el Misal; consultar libro de altar` on **both** the Entrance Antiphon and Communion Antiphon in `sections/synthesis/10-inventario.tex:9, 23` (and concisely in `synthesis/30-temas.tex:11, 35`).

---

## Important Findings (`I1`–`I7`)

### I1 — Provenance contradiction between `instance/manifest.md` and `generation-metadata.tex`
- **Files & Lines:** `instance/manifest.md:5` vs. `generation-metadata.tex:1`
- **Issue:** `generation-metadata.tex:1` honestly records `\AIGenerationProvenance{unknown}{unknown}{unknown}{unknown}{unknown}{unknown}` (as required for a direct agent-authored leaf), and `check-content-preflight` confirms the leaf does not declare a governed `proper-study v21+` run. Yet `instance/manifest.md:5` claims the leaf was produced *"bajo el contrato de tres documentos proper-study v22"*.
- **Required Fix:** Remove the false `proper-study v22` workflow claim from `instance/manifest.md:5` so it accurately reflects a direct agent-authored leaf aligned with `generation-metadata.tex`.

### I2 — Stale `web-edition.toml` and `research/production-review.md` audit metrics
- **Files & Lines:** `web-edition.toml:10, 15, 20`; `research/production-review.md`
- **Issue:** Out-of-tree conversion with `tools/web-edition` and locked `Markdown 3.10.3` produced `25,370` HTML-stripped words (`25,366` raw Markdown words) for `main`, contradicting `25463 rendered words` in `web-edition.toml:10` (a 93-word discrepancy showing `main` was edited after `web-edition.toml` was written; `synthesis` = `5,601` and `homily` = `2,487` still match HTML-stripped counts, while all three Markdown SHA-256 hashes differ because uncommitted sources stamp the live UTC revision timestamp).
- **Required Fix:** After completing all remediation edits, re-run `tools/web-edition` (out-of-tree or in final build) and refresh word counts, link audits, and hashes in `web-edition.toml` and `research/production-review.md`.

### I3 — Lane `carrying_authors` mismatch between `proper-components.toml` and `sections/40–60`
- **Files & Lines:** `proper-components.toml` vs. `sections/40-interpretacion-teofania-trinitaria.tex:10`, `sections/50-interpretacion-consagracion-aguas.tex:10`, `sections/60-interpretacion-alianza-agua-sangre.tex:10`
- **Issue:** Every single interpretive lane's declared `carrying_authors` in `proper-components.toml` disagrees with the principal-witness roster stated in the corresponding section:
  - Lane 1: `proper-components.toml` has **Bede** carrying / Aquinas support; `40-interpretacion-teofania-trinitaria.tex:10` has **Aquinas** principal / Bede accompanying.
  - Lane 2: `proper-components.toml` has **Aquinas** carrying (5 authors); `50-interpretacion-consagracion-aguas.tex:10` names 6 voices adding **Cyril & Augustine** and demoting Aquinas to backing.
  - Lane 3: `proper-components.toml` has **Augustine** carrying; `60-interpretacion-alianza-agua-sangre.tex:10` names **Eucherius** principal and demotes Augustine to accompanying.
- **Required Fix:** Reconcile `proper-components.toml` and `sections/40`, `50`, `60` so each lane's principal and supporting witnesses match verbatim.

### I4 — 1962 terminology leakage (`ofertorio`), audit/process jargon, and banned AI clichés/calques in reader-facing prose
- **Files & Lines:**
  - **1962 leakage:** `sections/80-resolucion-liturgica.tex:24` (`ofertorio`) and `instance/manifest.md:64` (`ofertorio`) — `liturgical-terms-es-us-v1.toml:269–271` classifies *Ofertorio* solely under `[[mass_parts_1962]]`; use postconciliar `presentación de los dones` / `preparación de las ofrendas` (`IGMR 74`).
  - **Mechanical counting & audit/apparatus jargon in reader prose:**
    - `las dieciséis unidades` / `dieciséis elementos propios` / `las dieciséis piezas de hoy` / `Cinco testigos principales` (`sections/10-apertura.tex:11, 79`, `20-textos-senalados.tex:7`, `40-interpretacion-teofania-trinitaria.tex:10`, `60-interpretacion-alianza-agua-sangre.tex:10`, `synthesis/30-temas.tex:7`, `synthesis/40-comentario.tex:5`).
    - `glosas` / `glosa` (`sections/20-textos-senalados.tex:13, 55, 128`); `expuesto en prosa propia` (`sections/90-alcance.tex:12`); mechanical repetition of `testigo(s)` as audit jargon (`20-textos-senalados.tex:9`, `40-interpretacion-teofania-trinitaria.tex:10`, `60-interpretacion-alianza-agua-sangre.tex:10`, `90-alcance.tex:12–14`, `synthesis/40-comentario.tex:29`).
  - **Banned AI clichés & calques (`guidance/editorial.md`, `workflows/fragments/proper-study/spanish-authoring-es.md`):**
    - `el hecho de que` (explicitly banned calque): `sections/30-comentario-detallado.tex:177`, `sections/synthesis/40-comentario.tex:56`, `sections/homily/10-homilia.tex:16`.
    - `vertebran` (banned *eje vertebrador* / *columna vertebral* family): `sections/50-interpretacion-consagracion-aguas.tex:10` and `sections/synthesis/30-temas.tex:24`.
    - `Lejos de reducir la escena a un mero ejemplo` (banned defensive framing): `sections/50-interpretacion-consagracion-aguas.tex:8`.
    - `luminosa` cliché: `sections/30-comentario-detallado.tex:200` (`razón histórica luminosa`) and `sections/homily/10-homilia.tex:8` (`una sentencia luminosa`).
- **Required Fix:** Replace `ofertorio` with postconciliar `IGMR 74` terminology; recast unit counts and audit jargon into natural Catholic theological prose; eliminate every instance of `el hecho de que`, `vertebran`, `Lejos de... mero`, and `luminosa`.

### I5 — Typography & visual layout defects in `main.pdf` and `homily.pdf`
- **Files & Lines:** `sections/95-referencias.tex:5`, `sections/10-apertura.tex:5`, `sections/homily/10-homilia.tex`
- **Issue:** Visual inspection of rasterized pages (`main_first-01.png`, `main_first-02.png`, `homily-3.png`, `homily-5.png`) identified three layout defects:
  1. `sections/95-referencias.tex:5` lacks `\phantomsection\addcontentsline{toc}{section}{Referencias}`, so **Referencias is absent from the Table of Contents** of `main.pdf`.
  2. `sections/10-apertura.tex` declares no short `\runninghead{...}`, causing its long section title to wrap onto **two lines** in the running header of `main.pdf` p. 2.
  3. `homily.pdf` pushes only ~11 lines of spoken prose onto **p. 3**, creating an unbalanced widow page before the Notes open on p. 4 (and p. 5 carries only 3 bullets + colophon).
- **Required Fix:** Add `\phantomsection\addcontentsline{toc}{section}{Referencias}` to `sections/95-referencias.tex`; add a concise `\runninghead{Apertura y recorrido}` (or similar) to `sections/10-apertura.tex`; tighten ~50–80 words or paragraph breaks in `sections/homily/10-homilia.tex` so the spoken homily finishes cleanly near the bottom of p. 2 (keeping the spoken count within the 1,400–1,600 target range and updating `90-nota.tex:6` accordingly).

### I6 — Unnecessary 2sg-to-2pl person shift (`tú` → `ustedes`) in direct Latin patristic translations
- **Files & Lines:** `sections/30-comentario-detallado.tex:22` (`chromatius-mt-2-2`), `:182` (`ambrose-myst-20`), `:276` (`ambrose-myst-26`), `:292` (`augustine-jn-5`); `sections/synthesis/40-comentario.tex:11` (`chromatius-mt-2-2`)
- **Issue:** `guidance/editorial.md` bans Peninsular 2pl *vosotros* in U.S. Spanish (`es-US`), **not** singular *tú*. Converting St. Ambrose's singular mystagogical address to the individual neophyte (`legisti`, `detrahas`, `debeas`, `tibi`, `tibi`) and St. Chromatius's singular imperative (`Vide igitur`) into plural *ustedes* (`han leído`, `suprimen`, `deban`, `les`, `Vean`) unnecessarily alters the original grammatical number and directly causes the awkward internal person clash in `augustine-jn-5` (`No los engañen, pues, oh paloma... Paloma, reconoce`).
- **Required Fix:** Restore faithful singular `tú` (`has leído`, `suprimes`, `debas`, `te`, `Mira`, `No te engañen, oh paloma`) wherever the Latin original uses 2sg, reserving `ustedes` for Latin/Greek 2pl (`vos`, `ὑμεῖς`).

### I7 — Incomplete pseudo-attribution disclosure for the *Opus Imperfectum in Matthaeum* in Aquinas `ST III, q. 39, a. 1, co.`
- **Files & Lines:** `sections/30-comentario-detallado.tex:254–256`; `sections/90-alcance.tex:14`
- **Issue:** `sections/90-alcance.tex:14` accurately notes that Aquinas's Chrysostom citation in `ST III, q. 39, a. 3, ad 4` derives from the *Opus Imperfectum in Matthaeum* (and `De fide ad Petrum` in `a. 8, ad 2` belongs to St. Fulgentius of Ruspe), yet `sections/30-comentario-detallado.tex:256` directly quotes `ST III, q. 39, a. 1, co.` attributing `aunque Cristo no era pecador, asumió sin embargo una naturaleza sometida al pecado...` to `el mismo Crisóstomo sobre san Mateo` — which **also** comes from the *Opus Imperfectum in Matthaeum* (Homily 4 on Mt 3:13), not authentic St. John Chrysostom.
- **Required Fix:** Extend the attribution note in `sections/90-alcance.tex:14` (and `sections/30-comentario-detallado.tex:254`) to cover both `a. 1, co.` and `a. 3, ad 4`.

---

## Minor / Polish Findings (`P1`–`P5`)

- **P1 — Unmatched dual psalm number inside Sabbatismus quotation (`sections/30-comentario-detallado.tex:39`):** St. Peter Chrysologus's Sabbatismus block prints `(Sal 29,3)` without its Vulgate counterpart; add an editorial bracket `[Vg. 28, 3]` or clarify in the introductory sentence.
- **P2 — `sections/synthesis/30-temas.tex` bullet density and second-page balance:** The three `itemize` blocks pack 191, 131, and 102 words into two bullets each (~95 words per bullet in block 1) while leaving ~50% blank space at the bottom of the second page (`synth-05.png`). Once `chronology` fits on p. 2 (**B4**), rebalance prose and bullets across pp. 3–4.
- **P3 — Slight condensation in `augustine-cons-2-31` (`sections/30-comentario-detallado.tex:250`):** `quilibet euangelistarum caelestis uocis etiam uerba tenuerit, alios ad eandem sententiam familiarius explicandam uerba uariasse` is compressed to `cualquiera que haya sido la forma verbal recogida por cada evangelista, todos transmitieron el mismo sentido`, softening Augustine's specific point that one Evangelist may have kept the exact words while the others varied the wording to clarify the sense. Render faithfully.
- **P4 — Over-broad Torres Amat locus list in `sections/homily/90-nota.tex:17`:** Lists full pericope ranges (`Is 12, 2-6`, `1 Jn 5, 1-9`, `Jn 1, 29. 32. 34`) as Torres Amat study loci even though `10-homilia.tex` never quotes Torres Amat verbatim and only briefly alludes to `Is 12, 3` and `1 Jn 5, 6`. Keep the study-backdrop wording clear and accurate once `Vulgata` and `Wilson 1915` are removed (**B6**).
- **P5 — Orthographic consistency between 2002 `cuius` and Mame 1922 `cujus`:** `sections/10-apertura.tex:9` writes `Deus, cuius Unigenitus` (2002 *Missale Romanum* orthography) whereas `10-apertura.tex:23` and `20-textos-senalados.tex:9` write `Deus, cujus Unigenitus` (Mame 1922 orthography). The distinction is accurate (and zero Mame 1922 vs. 2002 conclusion conflation occurs — both read `Qui tecum.`, accurately contrasted with Wilson 1915 `per eundem.` / manuscript `O` `qui tecum uiuit`), so simply note the `i/j` orthographic difference explicitly where Mame 1922 is introduced (`20-textos-senalados.tex:30`) to prevent reader confusion.

---

## Summary of Cleanly Verified Controls (No Action Needed)

- **Calendar & Shared Formulary:** Sunday 10 January 2027, Cycle B / Weekday Cycle I, Feast of the Lord (Table II n. 5; NUALC nn. 33, 38, 59), Monday-transfer rubric properly marked inactive; shared Missal formulary ownership (`shared/formularies/pc-s10-baptism-of-the-lord/propers/verified.md`) cleanly respected without duplication.
- **Missal Prayer & Preface Controls:** Zero copyrighted 2018 *Misal Romano* / ICEL / CCD / Creed wording reproduced; Mame 1922 (`p. 51`) vs. Wilson 1915 (`pp. 17–18`) accurately distinguished with zero conclusion/clause conflation; Preface `b-3` (`Index praefationum B-3`, printed p. 191, artifact p. 121) and EP I–III / IV-exclusion (`IGMR 364, 365a–d`) accurately stated with no secondary PDF page misreported as a printed Missal page; unextracted `IGMR 346` vestment color cleanly deferred to the altar book everywhere.
- **Zero English-Mediated Patristics & Zero Unauthored Chronology Dates:** All 38 `own-rendering` blocks derive from Latin/Greek witnesses (never English intermediaries), and zero biblical dates are authored outside the generated chronology tables.
- **Zero *vosotros* & Clean Homily Pulpit Register:** Zero *vosotros*/*vuestro*/*os* leaks in authored Spanish or `own-rendering` blocks; homily spoken count (`1,580` words) matches `90-nota.tex:6` verbatim with strong pastoral cadence and a single unified closing invitation.
