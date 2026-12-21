# Blind-Reader Cold Review: El Santísimo Nombre de Jesús (1962 Roman Rite, `es-US`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/09-most-holy-name-of-jesus`
- **Liturgical occasion audited:** Sunday 3 January 2027 — *Sanctissimi Nominis Iesu* (*Missale Romanum* 1962, pp. 34–36, marginal units 236–247; II classis, white)
- **Editions audited:** Full study (`main.tex`, `sections/01`–`10`), concise study (`synthesis.tex`, `sections/11`–`15`), parish homily (`homily.tex`, `sections/20`–`21`), plus `research/context.md`, `propers/verified.md`, `research/scope.md`, `research/source-bindings.toml`, `research/source-dispositions.toml`, `research/renderings.toml`, `research/chronology.toml`, `web-edition.toml`, and direct primary-source checks against `src/sources/` on disk.
- **Verdict:** **NOT READY FOR PUBLICATION (7 Blocking, 8 Important, 5 Minor/Polish).** Mechanical repository gates pass (`check-content-preflight`, `check-proper-components`, `document-schema`, out-of-tree PDF builds at 40 / 11 / 5 pp. with 0 overfull hboxes), and the overall theological architecture, 1962 calendar logic, Torres Amat blocks, and Sabbatismus *Sermones de tempore* blocks are strong. However, substantive defects remain in unverified rubric citations (`RG 119–122`), three uncollated OCR `spanishwitness` blocks with silent emendations and structural distortions, a wrong Migne column on Jerome (`PL 24 col. 756`), a doctrinal mistranslation in Chrysostom *In Phil.* 7, composed non-Torres-Amat Scripture and Postcommunion translations inside inline `«...»`, unused bound works/loci across all three reference lists (including SBLGNT everywhere and `Sal 85, 12` / Bernard *Circuncisión II* in the homily note), and two bypassed verified CC BY-SA 4.0 Spanish translations already tracked in `src/sources/`.

---

## Summary Counts

| Severity | Count | Identifiers |
|---|---:|---|
| **Blocking** | **7** | `B1`–`B7` |
| **Important** | **8** | `I1`–`I8` |
| **Minor / Polish** | **5** | `P1`–`P5` |

---

## Blocking Findings (`B1`–`B7`)

### `B1` — Unverified / unattested vestment rubric range `RG 119–122` repeated across 13 files
- **Locations:**
  - `sections/01-opening.tex:4` (`ornamentos blancos (\latin{RG} 119--122)`)
  - `sections/02-appointed-text.tex:155` (`ornamentos blancos (\latin{RG} 119--122)`)
  - `sections/09-scope.tex:6` (`\latin{RG} 17, 17 a, 72 a, 91 fila 14, 112 a--c y 119--122`)
  - `sections/10-references.tex:7` (`112 a--c y 119--122`)
  - `sections/13-concise-themes.tex:6` (`con ornamentos blancos (\latin{RG} 119--122)`)
  - `sections/15-concise-apparatus.tex:5,10` (`112 a--c y 119--122` / `112 a--c, 119--122`)
  - `sections/21-homily-note.tex:5,13` (`112 a--c y 119--122` / `112 a--c, 119--122`)
  - `research/context.md:20`, `propers/verified.md:8`, `research/scope.md:5`, `research/source-bindings.toml:40-41`, `research/source-dispositions.toml:45`, `research/production-review.md:10`.
- **Evidence on disk:** No verified passage in `src/sources/` attests `RG 119–122` (the only verified vestment-color passage under `volume-52-1960` is `RG 131` on rose vestments). `src/sources/calendars/roman-1962/rubrics.yaml:1451` attests only the chapter-level rubric range **`RG 117–132`** (*De coloribus paramentorum*). Because `segment.catholic-church.rubricae-breviarii-et-missalis-romani.latin-aas-52-1960.aas-52-1960-pages-597-740` is a restricted remote segment held strictly at `inspected` with no retained text bytes, claiming specific unverified numbers `RG 119–122` outruns the verified corpus.
- **Concrete fix:** Narrow every occurrence of `RG 119–122` across all 13 files to **`RG 117–132`** (*De coloribus paramentorum*, within *AAS* 52, pp. 597–685).

### `B2` — Three `\begin{spanishwitness}` `own-rendering` blocks quote directly from uncollated, heavily OCR-corrupted DjVuTXT / book-OCR artifacts — with silent emendations, unmarked omissions, and sentence reordering
- **Locations & primary-source evidence on disk:**
  1. **`beda-hom-10-abraham-octava`** — `sections/04-lane-circumcision-name-and-saving-blood.tex:27`, `research/renderings.toml:129-137`, `research/source-bindings.toml:370`, `research/source-dispositions.toml:462-471`.
     - Sourced from `artifact.bede.homiliae-evangelii.1862-migne-pl-94.ia-djvu-ocr-518df376` (`states = inspected`; `source-dispositions.toml:471` explicitly lists `missing_criteria = ["facsimile-collation-of-raw-ocr", ...]`).
     - Raw OCR on disk (`patrologiaecursu0094mign_djvu.txt`) is severely garbled (`corruptibile` for `incorruptibile`, `selas` for `aetas`, `paler`, `estenus`, `inhz»rentem`, `magnz2`). The translation silently emended `corruptibile` to `ya incorruptible` without facsimile collation.
     - **Additional fidelity defects inside the block:** (a) Bede's Latin reads `oporteat eos salvos fieri` (3rd pl., "en el que deban salvarse"), altered to 1st pl. `debamos salvarnos`; (b) silently drops two full clauses (`non ultra corpus, quod corrumpitur, aggravat animam; non terrena inhabitatio deprimit sensum multa cogitantem, sed`) **without `[...]`**; (c) shifts present `laetificat` / `sublevat` to future `alegrará` / `elevará`.
  2. **`tomas-in-flp-2-lect-3-sujecion`** — `sections/05-lane-exalted-name-and-universal-confession.tex:39`, `research/renderings.toml:209-217`, `research/source-bindings.toml:434-440`, `research/source-dispositions.toml:555-562`.
     - Sourced from `artifact.thomas-aquinas.in-omnes-pauli-epistolas-commentaria.dessain-volume-2-1857.book-ocr-2b7b11dc` (`states = inspected`; the artifact's own record warns `this OCR remains a finding aid`; `source-dispositions.toml:561` lists `missing_criteria = ["facsimile-collation-of-raw-ocr", ...]`). Raw OCR (`source.txt`) is heavily corrupted (`reddiditfuturnm` for `credidit futurum`, `P9, 86.`, `sobjectione`, `Yolnntarie`, `Djcmonce`). Note that the three other editions of *Super Philippenses* in `src/sources/` (`2026-10-06-latin-corpusthomisticum`, `1978-biblia-clerus-es`, `2008-verbo-encarnado-es`) are all `rights_status = "restricted"`.
     - **Additional fidelity defects inside the block:** (a) **reorders Aquinas's text** inside a verbatim block by moving `Prima autem est Ambrosii` (which follows Augustine's exposition in Latin) up into the first clause (`esta es la exposición de Ambrosio`); (b) silently omits `quod est reverentiam exhibere` **without `[...]`**; (c) collapses two separate sentences (`Et ponitur signum pro signato. (Ps. 96.) Adorate eum omnes angeli ejus. Item quod...` and `et sancti`) **without `[...]`**.
  3. **`bernardo-cant-15-oleum`** — `sections/07-lane-eucharistic-invocation-and-predestined-names.tex:41`, `research/renderings.toml:299-307`, `research/source-bindings.toml:407-413`, `research/source-dispositions.toml:516-523`.
     - Sourced from `artifact.jacques-paul-migne.patrologia-latina-volume-183.1854-paris.ia-djvu-text-44995734` (`states = inspected`; `source-dispositions.toml:522` lists `missing_criteria = ["facsimile-collation-of-raw-ocr", ...]`). Raw DjVuTXT (`pl-183-djvu.txt`) is badly garbled (`De colo in Ju-Yam`, `teri am`, `loto`, `lerrasque`, `solióavit`, `czcos`, `3erenum`, `Jasus`).
     - **Additional fidelity defect inside the block:** silently drops `Nunquid non ignem sparsit` **without `[...]`**, fusing two distinct rhetorical questions (`Quomodo lux ista... illuminavit? Nunquid non ignem sparsit, cum ait: In nomine...`) into one sentence.
- **Concrete fix:** Convert all three uncollated OCR blocks into accurate **prose expositions without `\begin{spanishwitness}` block quotes** (and remove their entries from `research/renderings.toml`), OR formally add facsimile-collated verified Latin passages to `src/sources/` first and re-translate cleanly with exact order, grammar, and explicit `[...]` omission marks.

### `B3` — Wrong Migne column for St. Jerome, *Commentarii in Isaiam* XVII (`PL 24, col. 756` instead of `cols. 641b–641c`)
- **Locations:**
  - `sections/06-lane-covenant-gathering-and-paternal-name.tex:31` (`\work{PL} 24, col. 756`)
  - `sections/10-references.tex:15` (`\work{PL} 24, París, 1845, col. 756`)
  - `research/renderings.toml:255` (`Migne PL 24 [1845], col. 756`)
- **Evidence on disk:** St. Jerome's *Commentarii in Isaiam* in `PL 24` ends at **col. 678c** (`edition.toml`: `PL 24:19a–678c`). The tracked verified passage record `passage.jerome.commentarii-in-isaiam.2026-sophia-scriptura-pl24-latin.17-63-15` explicitly cites **`PL 24:641b–641c`**. The author misread Vallarsi's inline page numeral `756` embedded inside the normalized text (`recedit 756 et fortitudo Dei`) as a Migne column.
- **Concrete fix:** Replace `col. 756` with **`cols. 641b--641c`** (or `cols. 641--642`) in all three files (and see `B7` regarding the verified Sabbatismus Spanish edition).

### `B4` — Doctrinal mistranslation, interpolated word, and unmarked omissions in verified-source `own-rendering` blocks
- **Locations & primary-source evidence on disk:**
  1. **`crisostomo-in-flp-7-oikonomia`** (`sections/05-lane-exalted-name-and-universal-confession.tex:11`):
     - Closing Greek clause: `ὅτι ἄλλον ἡμῖν τοιοῦτον ἔδειξεν ἐξ αὐτοῦ, πλὴν τοῦ Πατέρα εἶναι` ("porque nos mostró otro tal procedente de sí, salvo el ser Padre").
     - Current Spanish: **`porque engendró de sí a otro tal sin mengua alguna`** — conflates the clause with the preceding sentence (`ὅτι τοιοῦτον ἐγέννησεν οὐδὲν αὐτοῦ λειπόμενον`) and erases Chrysostom's explicit Trinitarian distinction (`πλὴν τοῦ Πατέρα εἶναι`, the Father's personal property).
     - Also shifts 3rd pl. `Ἂν μὲν οὖν περὶ τοῦ σαρκωθέντος ταῦτα ἔλεγον` ("si dijeran [los herejes]") to 2nd pl. `Si dicen`, and 2nd sg. `Ὁρᾷς` to plural `¿Ven`.
  2. **`crisostomo-in-hch-10-parrhesia`** (`sections/05-lane-exalted-name-and-universal-confession.tex:27`):
     - Inserts **`hoy`** (`«Si hoy somos juzgados...»`) where Chrysostom's Greek lemma (`Εἰ ἡμεῖς ἀνακρινόμεθα ἐπὶ εὐεργεσίᾳ ἀνθρώπου ἀσθενοῦς`) omits `σήμερον`.
     - Silently deletes four intervening sentences (`ἐν τίνι οὗτος σέσωσται... Οὐκ ἡμεῖς ἐποιήσαμεν`) without placing `[...]` outside the inner Scripture quotation.
  3. **`tomas-st-iii-37-1-2-nombre`** (`sections/04-lane-circumcision-name-and-saving-blood.tex:59`):
     - Silently omits `quasi ante circumcisionem perfectum esse non habuerint` in `a. 2, ad 3` without `[...]`.
     - Splices two distinct articles (`a. 1` and `a. 2`) into a single `\begin{spanishwitness}` block.
- **Concrete fix:** Correct the final clause of Chrysostom *In Phil.* 7 to `porque nos mostró otro tal procedente de sí, salvo el ser Padre` (and restore `si dijeran` / `¿Ves`); remove `hoy` from Chrysostom's lemma on Acts 4 and place `[...]` outside the inner quote where sentences are skipped; restore or mark with `[...]` the omitted clause in `ST III, q. 37, a. 2, ad 3` and separate `a. 1` and `a. 2` into distinct witness blocks (or explicitly indicate the article break).

### `B5` — Composed Spanish Postcommunion clause and numerous composed non-Torres-Amat Scripture translations inside inline `«...»` guillemets
- **Locations & evidence on disk:**
  - **Composed liturgical-prayer translation in `«...»`:** `sections/03-detailed-commentary.tex:67` prints **`«bajo el glorioso Nombre de Jesús»`** (rendering the Postcommunion's `sub glorioso nomine Iesu` inside quotation marks, directly breaching the rule against composed Spanish liturgical-prayer wording in `«...»`).
  - **Composed non-Torres-Amat Scripture translations in `«...»`** (contradicting `research/scope.md:7`'s claim that *"Todas las citas bíblicas en español siguen literalmente la Sagrada Biblia de Félix Torres Amat"*, and often appearing without any Latin/Greek lemma beside them):
    - `sections/03-detailed-commentary.tex:33`: `«porque Abraham no nos conoció e Israel nos ignoró»` (Torres Amat reads: `porque Abraham no nos conoció, é Israél no supo nada de nosotros.`).
    - `sections/03-detailed-commentary.tex:43`: `«se cumplieron los ocho días para que fuese circuncidado»` (TA: `Llegado el dia octavo en que debia ser circuncidado el niño:`).
    - `sections/03-detailed-commentary.tex:47`: `«Te alabaré, Señor Dios mío, con todo mi corazón, y glorificaré tu Nombre eternamente»` (TA: `Alabarte he, oh Señor, Dios mio, con todo mi corazon, y glorificaré eternamente tu Nombre:`).
    - `sections/03-detailed-commentary.tex:49`: `«rico en misericordia con cuantos te invocan»` (TA: `de gran clemencia para con todos los que te invocan.`).
    - `sections/03-detailed-commentary.tex:67`: `«alégrense de que sus nombres estén escritos en los cielos»` (Lc 10, 20 — composed modern `ustedes` Spanish in `«...»`, not TA).
    - `sections/04-lane-circumcision-name-and-saving-blood.tex:83`: `«no hecha por mano humana»` (Col 2, 11-12 — composed in `«...»`).
    - `sections/05-lane-exalted-name-and-universal-confession.tex:5`: `«en el nombre de Jesús se doble toda rodilla en el cielo, en la tierra y en los abismos»` (TA: `al nombre de Jesus... en el infierno`).
    - `sections/05-lane-exalted-name-and-universal-confession.tex:9`: `«existiendo en forma de Dios, no consideró usurpación ser igual a Dios»` and `«tomó forma de siervo»` (Flp 2, 6-7 — composed without Greek/Latin lemma).
    - `sections/06-lane-covenant-gathering-and-paternal-name.tex:17`: `\subsection{«Todas las naciones que hiciste»...}` (TA: `Las naciones todas cuantas criaste`).
    - `sections/06-lane-covenant-gathering-and-paternal-name.tex:31`, `sections/08-comparison.tex:31`, `sections/14-concise-commentary.tex:40,42`: standalone composed Spanish quotes of Is 63, 16 (`«Abraham no nos conoció e Israel nos ignoró»`, `«Tú, Señor, eres nuestro Padre y nuestro Redentor: desde la eternidad es tu nombre»`, `«desde la eternidad es tu nombre»`).
    - `sections/07-lane-eucharistic-invocation-and-predestined-names.tex:31`: `«Te alabaré, Señor Dios mío, con todo mi corazón... y libraste mi alma del abismo profundo»` (composed Spanish in `«...»`, no Latin lemma).
    - `sections/13-concise-themes.tex:36`: `«suave, manso y rico en misericordia con cuantos lo invocan»` (composed Spanish in `«...»`, no Latin lemma).
    - Additionally, `sections/08-comparison.tex:20` prints `«Salvación de toda nación» (Cirilo)` in quotes, whereas Cyril's rendered text (`04-lane:11`) reads `«Salvación del pueblo»` and `de toda nación` separately.
- **Concrete fix:** Remove `«...»` from the Postcommunion phrase (`03-detailed-commentary.tex:67`, either stating it in descriptive prose or quoting the Latin `\latin{sub glorioso nomine Iesu}`). For all inline Spanish Scripture references outside explicit literal glosses paired immediately with a quoted Latin/Greek lemma, remove `«...»` and express them in clean indirect prose (or quote Torres Amat verbatim where appropriate). Fix `08-comparison.tex:20` to `«Salvación del pueblo» para toda nación (Cirilo)`.

### `B6` — Unused bound works and unused loci across all three reference lists (`10`, `15`, `21`), plus missing `First1KGreek` source URL under CC BY-SA 4.0
- **Locations & evidence on disk:**
  1. **Completely unused work — SBLGNT v1.2 (Michael W. Holmes, Luke):** Bound in `research/source-bindings.toml:266`, mentioned in `sections/09-scope.tex:9`, `sections/15-concise-apparatus.tex:5`, `research/scope.md:11`, and listed in `sections/10-references.tex:10` and `sections/15-concise-apparatus.tex:11` — yet **zero** Greek wording or textual remarks from Luke 2:21 / SBLGNT are used anywhere in the body of `main.tex` or `synthesis.tex`.
  2. **Unused loci in `sections/10-references.tex`:**
     - Line 12: St. Ambrose `libro II, §§ 55--57` — body (`04-lane:17,19`) cites and quotes only **`§§ 55--56`**; `§ 57` is never used.
     - Line 16: St. Augustine `In Psalmum LXXXV (86), §§ 1, 7--9, 13--14 y 17` — body (`06-lane:19`, `07-lane:17-33`) uses only **`§§ 1, 7--8, 13--14 y 17`**; `§ 9` is never used.
  3. **Unused works/loci in `sections/15-concise-apparatus.tex`:**
     - Line 11: SBLGNT v1.2 (unused).
     - Line 13: Ambrose `§ 57` (unused).
     - Line 21: Cornelius a Lapide `Hch 4` — `synthesis.tex` (`11`–`14`) uses Lapide only on `Lc 2`, `Flp 2`, and `Is 63`; `In Acta` (Hch 4) never appears in `synthesis.tex`.
     - Lines 5 & 10: `RGMR 427--430, 480--481, 507, 509--510` and the Pustet 1862 (`susrinere`) / Tournai 1889 (`infulsit`) apparatus are copied from `main.tex` even though `11`–`14` cite only `RGMR 431--432, 475, 484 b, 501` and never print the Latin proper bodies.
  4. **Unused loci and unquoted source in `sections/21-homily-note.tex`:**
     - Lines 13 & 14: Cites **`Sal 85 (86), 12`** (in both the Missal item and the Torres Amat item) — **`Sal 85, 12` is NEVER evoked anywhere in `sections/20-homily.tex`** (`20-homily.tex` evokes only Sal 85, 5 and Sal 85, 9-10).
     - Line 18: Cites St. Bernard `Sermones del tiempo litúrgico (Circuncisión I y II)` — **`Sermón II` is NEVER used in `20-homily.tex`** (only `Sermón I`, `Missus Est III`, and `Cantica XV` are used).
     - Line 14: Lists Félix Torres Amat as a standalone reference even though `20-homily.tex` contains zero Torres Amat quotations (and line 7 explicitly declares that all biblical echoes are indirect discourse from 1962 Latin).
  5. **Incomplete CC BY-SA 4.0 attribution for Swete `First1KGreek`:** Neither `sections/10-references.tex:10` nor `sections/15-concise-apparatus.tex:11` includes the required source URL (`https://github.com/OpenGreekAndLatin/First1KGreek`, or the exact commit tree `.../tree/ed91552c52530c8f5a3ddf2dd7...` recorded in `THIRD_PARTY.md`).
- **Concrete fix:** Remove SBLGNT from `source-bindings.toml`, `source-dispositions.toml`, `research/scope.md`, `09-scope.tex`, `10-references.tex`, and `15-concise-apparatus.tex` (unless Luke 2:21 Greek is genuinely discussed in body prose). Prune every unused locus/work from all three reference lists (`10`: Ambrose `§§ 55--56`, Augustine `§§ 1, 7--8, 13--14 y 17`; `15`: drop Lapide `Hch 4`, Ambrose `§ 57`, unused `RGMR` numbers, and unused Pustet/Tournai prose; `21`: drop `Sal 85, 12`, drop Bernard `Circuncisión II`, and remove the unused Torres Amat reference entry). Add the `First1KGreek` repository URL to Swete's CC BY-SA 4.0 credit in `10-references.tex` and `15-concise-apparatus.tex`.

### `B7` — Verified, open-licensed (CC BY-SA 4.0) published Spanish translations already tracked in `src/sources/` were bypassed without disclosure for Bernard (*Missus Est* III) and Jerome (*In Isaiam* XVII)
- **Locations:** `sections/04-lane-circumcision-name-and-saving-blood.tex:51-53` (`bernardo-missus-est-3-dos-jesus`), `sections/06-lane-covenant-gathering-and-paternal-name.tex:31-33` (`jeronimo-in-is-17-63-16-patriarcas`), `research/renderings.toml:139-147, 250-258`, `research/source-bindings.toml`.
- **Evidence on disk:** Spanish-edition policy (`guidance/editorial.md`, `guidance/liturgy/postconciliar-propers.md`) requires checking `src/sources/` for registered, open-licensed published Spanish translations before writing `own-rendering` blocks. Both exact loci ALREADY exist in `src/sources/` as `verified` CC BY-SA 4.0 Sabbatismus Spanish passages:
  - `passage.bernard-of-clairvaux.homiliae-super-missus-est.2026-sabbatismus-es.3.11` (`https://www.sabbatismus.com/san-bernardo-de-claraval/de-laudibus-virginis-matris/`, CC BY-SA 4.0).
  - `passage.jerome.commentarii-in-isaiam.2026-sabbatismus-spanish.17-63-15` (`https://www.sabbatismus.com/san-jeronimo-de-estridon/commentarium-in-isaiam/`, CC BY-SA 4.0).
- **Concrete fix:** Adopt both verified Sabbatismus Spanish passages verbatim as `published-translation` blocks (keeping the tracked Latin passages as original-language controls and crediting `© Inversiones San Juan Diego (Sabbatismus), 2026`, exact work URL, and CC BY-SA 4.0 in `10-references.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex` as applicable) — OR explicitly inspect, bind, and record in `research/scope.md` and `research/renderings.toml` why an `own-rendering` was preferred.

---

## Important Findings (`I1`–`I8`)

### `I1` — Overstated *Codex rubricarum* page span (`AAS 52, pp. 597–740` vs `pp. 597–685`), unsourced organ/flowers claim, and OCR binding for `AAS 5 (1913)`
- **Locations:**
  - `pp. 597--740`: `sections/09-scope.tex:6`, `sections/10-references.tex:7`, `sections/15-concise-apparatus.tex:5,10`, `research/scope.md:5`, `research/source-bindings.toml:41`.
  - `órgano festivo y flores en el altar`: `sections/02-appointed-text.tex:155`, `research/context.md:20`.
  - `AAS 5 (1913)` raw OCR binding: `research/source-bindings.toml:127` (`artifact.acta-papal-archives.aas.005.historical-text-3e38ed09`).
- **Evidence on disk:** `segment.catholic-church.rubricae-breviarii-et-missalis-romani.latin-aas-52-1960.aas-52-1960-pages-597-740.toml` states explicitly that the *Codex rubricarum* ends at n. 530 on **p. 685** (pp. 686–729 are *Calendarium* and *Variationes*; pp. 730–740 are *Declaratio*, *Ordinationes*, and issue *Index*). Meanwhile, no ceremonial authority (`Caeremoniale Episcoporum` / `De musica sacra`) is bound for organ and altar flowers. For `AAS 5 (1913)`, verified microfilm passages (`christmas-handbook-1962-hist-...`) already exist in `src/sources/` and should be bound instead of the uncollated OCR artifact.
- **Concrete fix:** Cite `AAS 52 (1960), pp. 597–685` for the *Codex rubricarum* (and `p. 686` separately for the *Calendarium*). Drop the unsourced `órgano festivo y flores en el altar` clause unless backed by a bound 1962 rubric authority. Bind the verified `AAS 5 (1913)` passages instead of the raw OCR artifact.

### `I2` — `research/scope.md` omits the mandatory passage-by-passage reception matrix
- **Locations:** `research/scope.md:1-17`.
- **Evidence on disk:** `guidance/liturgy/roman-1962-propers.md:290, 643` requires every new guide to maintain a complete **passage-by-passage reception matrix** in `research/scope.md` detailing each appointed proper, corpora searched, claim roles, material negative results, and unretained/rejected sources (plus a dedicated heading for Dom Guéranger's pre-1913 arrangement per `guidance/liturgy/propers-three-documents.md:306`). Currently `research/scope.md` is a 17-line narrative summary with no matrix.
- **Concrete fix:** Add the complete passage-by-passage reception matrix for all 10 propers + Nativity Preface, corpora checked, negative results, and Guéranger's pre-1913 mapping to `research/scope.md`.

### `I3` — Overstated Aquinas *ST* III.37 edition claim, inaccurate LXX attribution on Cyril *In Isaiam* V, and two minor person/number shifts in `own-rendering` blocks
- **Locations & evidence on disk:**
  1. `sections/04-lane-circumcision-name-and-saving-blood.tex:57`, `sections/10-references.tex:20`, `sections/15-concise-apparatus.tex:19`, `research/scope.md:11`, `research/source-bindings.toml:420` call the Corpus Thomisticum web text `edición leonina` / `latín leonino`, whereas `edition.thomas-aquinas.summa-theologiae.latin-corpusthomisticum-tertia-27-39-2026-12-09/edition.toml` warns explicitly: *"the transcription was not collated against the printed Leonine volume."*
  2. `sections/06-lane-covenant-gathering-and-paternal-name.tex:37` calls `«desde el principio tu Nombre ha sido invocado sobre nosotros»` **"la cláusula griega de los Setenta"**. Swete LXX Is 63:16 (`tlg0527.tlg048`) reads `ἀπʼ ἀρχῆς τὸ ὄνομά σου ἐφʼ ἡμᾶς ἐστιν` ("está sobre nosotros", accurately quoted at `06-lane:29`); `ἐπεκλήθη` ("ha sido invocado") is Cyril's echo of Is 63:19, not the LXX text of v. 16.
  3. `sections/04-lane-circumcision-name-and-saving-blood.tex:19` (`ambrosio-in-lc-2-55-octavo`): translates 2nd sg. `vides` as plural `Ven`; `sections/06-lane-covenant-gathering-and-paternal-name.tex:39` (`cirilo-in-is-5-63-16-padre`): translates 2nd sg. `ὀρθῶς συνήσεις` as 3rd sg. `entenderá rectamente`.
- **Concrete fix:** Qualify Corpus Thomisticum accurately as *"texto electrónico de Corpus Thomisticum basado en la edición leonina de 1903 (sin cotejo sobre el impreso)"*. Clarify in `06-lane:37` that Cyril blends the LXX of Is 63:16 (`está sobre nosotros`) with v. 19 (`ha sido invocado`). Align `vides` (`Ves`) and `ὀρθῶς συνήσεις` (`entenderás rectamente`, or `se entenderá` if deliberately generalizing) with the Latin/Greek syntax.

### `I4` — Sophia Scriptura URL inconsistency (`/read/` fetch paths vs canonical work URLs in `THIRD_PARTY.md`)
- **Locations:** `sections/10-references.tex:11,12,14,15,17`, `sections/15-concise-apparatus.tex:12,13,15,16,18`, `sections/21-homily-note.tex:15,17`.
- **Evidence on disk:** For Ambrose (`ambrose-expositio-lucam`), Jerome (`jerome-commentarii-isaiam`), and Cyril Luke (`cyril-alexandria-commentarius-lucam`), `THIRD_PARTY.md` and `edition.toml` record ONLY the canonical work index URLs (`https://sophiascriptura.com/fathers/<slug>/`), without `/read/`. The leaf appends `/read/` on five Sophia Scriptura items while omitting `/read/` on Ambrosiaster (`.../ambrosiaster-philippenses/`). In `15-concise-apparatus.tex:18`, Cyril *In Isaiam* states `CC0 1.0` without placing the CC0 URL directly alongside it (deferring the link to the end of the item).
- **Concrete fix:** Standardize all Sophia Scriptura links across `10-references.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex` to the verified canonical work URLs recorded in `THIRD_PARTY.md` (`https://sophiascriptura.com/fathers/<slug>/`) with exact CC BY-SA 4.0 / CC0 1.0 URLs beside each licensed work.

### `I5` — Postconciliar term leakage (`liturgia eucarística`), missing dual psalm numbering, and unexpanded first-use acronyms
- **Locations & evidence on disk:**
  1. **Postconciliar leakage:** `sections/13-concise-themes.tex:36` uses **`liturgia eucarística`** (1970 *Novus Ordo* structural label, not 1962 Roman Rite usage).
  2. **Missing dual psalm numbering:** `sections/06-lane-covenant-gathering-and-paternal-name.tex:19` writes `(\work{In Psalmum LXXXV Enarratio}, \S\S\ 13--14; \work{PL} 37)` and `(Swete, vol. 2, Sal 85, 10: ...)` — **`Sal 85, 10` lacks `[86]`** and `LXXXV` lacks `(86)`. Also `propers/verified.md:22` writes `Sal 105, 47` without `[106]`.
  3. **Unexpanded first-use acronyms per standalone edition:**
     - `main.tex`: **`CC BY-SA 4.0`** first appears unexpanded at `sections/04-lane-circumcision-name-and-saving-blood.tex:37` (not expanded until `09-scope.tex:9`); **`First1KGreek`** first appears unexpanded at `sections/09-scope.tex:9` (not expanded until `10-references.tex:10`).
     - `synthesis.tex`: **`First1KGreek`** is never expanded (`15-concise-apparatus.tex:11`), and **`SBLGNT`** is never expanded (`15-concise-apparatus.tex:5,11`; remove per `B6`).
     - Internal locale code **`(es-US)`** appears in reader-facing prose at `sections/09-scope.tex:8`.
- **Concrete fix:** Replace `liturgia eucarística` with `el Ofertorio y el sacrificio del altar`. Add `[86]` to `Sal 85 [86], 10` and `(86)` to `In Psalmum LXXXV (86)` at `06-lane:19` (and `[106]` in `verified.md:22`). Remove the unexpanded `CC BY-SA 4.0` tag from the `04-lane:37,43` witness captions (or expand it on first use), expand `First Thousand Years of Greek (First1KGreek)` on first use in both `main.tex` and `synthesis.tex`, and replace `(es-US)` in `09-scope.tex:8` with natural Spanish (`en español`).

### `I6` — Audit/process narration, internal unit/collation jargon, and minor awkward phrasing in reader-facing text
- **Locations:**
  - `sections/02-appointed-text.tex:5` (`diez elementos propios`, `unidades marginales 236--247`), `03-detailed-commentary.tex:5` (`diez elementos`), and `02-appointed-text.tex:10,29,38,51,69,83,97,114,132,145` (`unidad 236`...`247`, plus `verificación visual directa sobre 1962` inside body `\properlocus` headers on lines 29, 114, 145).
  - `sections/09-scope.tex:7,9`, `sections/10-references.tex:20`, `sections/15-concise-apparatus.tex:5`: heavy audit narration (`deterioro de reconocimiento óptico como susrinere`, `registro incipitario`, `obras resumidas en prosa`, `consultada en prosa únicamente para...`, `en prosa española sin comillas`).
  - `sections/05-lane-exalted-name-and-universal-confession.tex:5` (`primera línea interpretativa`), `06-lane:5` (`tercera gran línea`), `07-lane:5` (`cuarta gran vía`), `08-comparison.tex:5` (`cuatro líneas tradicionales`, `cuatro vías`).
  - `sections/02-appointed-text.tex:125`: `sigue las ediciones históricas de Tournai (1889)` (plural for a single 1889 printing).
  - `sections/02-appointed-text.tex:146`: `la Iglesia ruega sola a Dios` (reads awkwardly as "prays lonely" instead of "esta oración se dice sola, sin conmemoraciones").
- **Concrete fix:** Replace `elementos` with `propios` (or `cantos, lecturas y oraciones`), drop `verificación visual directa sobre 1962` from body `\properlocus` lines (retaining terse textual-verification notes only in `09-scope.tex`), remove OCR/prose-summary mechanics (`susrinere`, `consultada en prosa únicamente para...`) from `10-references.tex` and `15-concise-apparatus.tex`, replace `línea interpretativa` / `vía` with `interpretación` / `tradición`, fix `la edición histórica de Tournai (1889)`, and reword `la Iglesia ruega sola` to `esta oración se dice sola`.

### `I7` — Homily (`sections/20-homily.tex`) hands nearly every paragraph to a named authority (11 authority mentions across 7 consecutive middle paragraphs)
- **Locations:** `sections/20-homily.tex:11` (Bernardo, Cirilo), `13` (Schuster), `15` (Crisóstomo), `19` (Agustín x2), `21` (Agustín), `23` (Bernardo), `25` (Alfonso x2, Schuster).
- **Evidence on disk:** `guidance/liturgy/propers-three-documents.md:604` (and `guidance/editorial.md:437`) states directly: *"The preacher's voice carries the argument... a speech that hands every point to an authority is a lecture assembled from quotations, however plain its sentences."* Although `20-homily.tex` avoids lectern imperatives, Q&A fragments, demographic lists, sequential Missal tours, and modern non-TA `«...»`, handing 7 consecutive paragraphs to 6 different named saints/blessed (11 mentions in 1,513 words) gives the middle of the homily the cadence of an annotated seminar talk rather than a parish homily preached from the altar.
- **Concrete fix:** Let the preacher's direct pastoral voice carry the exegesis of Luke 2:21, Acts 4:8–12, and Psalm 85 (86), retaining at most 2–3 natural, resonant named attributions (e.g., St. Augustine on God's meekness toward distracted prayer and St. Bernard on the Name as oil poured out) while absorbing the remaining patristic and spiritual insights directly into the homily's own proclamation (still documenting every underlying source accurately in `21-homily-note.tex`).

### `I8` — Concise study (`13-concise-themes.tex` & `14-concise-commentary.tex`) craft: dense rubric opening in `13` and largely sequential lane mapping in `14`
- **Locations:** `sections/13-concise-themes.tex:6-8`, `sections/14-concise-commentary.tex:6-52`.
- **Evidence on disk:**
  1. `13-concise-themes.tex:6` opens with a 102-word wall of 14 parenthetical rubric citations (`RG 17, 17 a, 72 a, 91 fila 14, AAS 52, pp. 598--599, 607 y 611, RG 112 a--c, Calendarium p. 686, RG 119--122, RGMR 431--432, 475, 484 b, 501`) followed by a 90-word historical paragraph (`L8`), delaying the theological movement of the Mass.
  2. In `14-concise-commentary.tex`, subsections 1–5 largely mirror Lanes I, II, II+III, III, and IV in order (with brief one-sentence glances to Lane IV in Q1, Q2, and Q4), and embed mechanical parenthetical Roman numerals `(IV)`, `(III)` inside running sentences (`L12, L26, L34, L44`).
- **Concrete fix:** Compress the opening rubrical/historical facts of `13-concise-themes.tex` into a crisp 2–3 sentence lead-in (shifting detailed rubric lists to `15-concise-apparatus.tex`) so the section opens immediately on the feast's liturgical movement. Deepen the cross-lane dialogue in `14-concise-commentary.tex` (especially weaving Lane I's blood/circumcision and Lane II's Christology into Q4–Q5) and remove mid-sentence parenthetical lane tags `(III)` / `(IV)`.

---

## Minor / Polish Findings (`P1`–`P5`)

### `P1` — Residual AI cliché metaphors in body prose
- **Locations:** `sections/03-detailed-commentary.tex:43` (`sella`), `59` (`cierra el círculo`); `sections/04-lane-circumcision-name-and-saving-blood.tex:5` (`tejido doctrinal`), `47` (`Al hilo de`); `sections/05-lane-exalted-name-and-universal-confession.tex:5` (`vertebran`); `sections/07-lane-eucharistic-invocation-and-predestined-names.tex:39` (`El hilo contemplativo`); `sections/13-concise-themes.tex:36` (`pulso continuo`); `sections/14-concise-commentary.tex:16` (`tiende el puente decisivo`), `52` (`sellan este camino`).
- **Fix:** Substitute concrete, plain liturgical verbs and nouns (*confirma*, *concluye*, *doctrina*, *en este mismo sermón*, *sostienen*, *tradición*, *une*, *culminan*).

### `P2` — Slightly stock opening phrase on the homily's closing resolution
- **Location:** `sections/20-homily.tex:27` (`Lleven con ustedes al comenzar este año una sola resolución serena y constante:`).
- **Fix:** The closing invitation itself is unified and grounded in the Mass, so simply replace the slightly formulaic *"Lleven con ustedes... una sola resolución"* opener (cf. `propers-three-documents.md:621`) with a direct exhortation (e.g., *Al comenzar este año, hagamos del Nombre de Jesús la respiración diaria de nuestra casa y de nuestro corazón*).

### `P3` — Tighten `sections/21-homily-note.tex` and re-sync exact spoken word count after editing `20-homily.tex`
- **Location:** `sections/21-homily-note.tex:4-8`.
- **Fix:** After revising `20-homily.tex` (`I7`, `P2`) and pruning unused entries (`B1`, `B6`), recount spoken words in `20-homily.tex` so line 6 matches the exact word count 1-to-1, and trim the pre-References bullets from ~299 words to ~180–220 lean words.

### `P4` — Remove inline image-verification tag in Lane 1 body prose
- **Location:** `sections/04-lane-circumcision-name-and-saving-blood.tex:51` (`\work{PL} 183, texto latino verificado sobre imagen`).
- **Fix:** Remove the workflow tag `texto latino verificado sobre imagen` from body prose (especially if switching to the verified Sabbatismus Spanish passage per `B7`). Keep the catena-only provenance disclosure for Epiphanius and Athanasius (`04-lane:61`), which is substantive and required.

### `P5` — Refresh `web-edition.toml` word counts and Markdown SHA-256 hashes after fixes
- **Location:** `web-edition.toml:10,15,20`.
- **Fix:** Re-export web editions and update rendered word counts, SHA-256 hashes, and inspection records after resolving `B1`–`B7` and `I1`–`I8`.

---

## Verification Ledger (Items Checked on Disk and Confirmed Clean)

1. **1962 Calendar & Core Rubrics:** Live `tools/tpt calendar-days day --calendar roman-1962 --date 2027-01-03 --format json` matches `research/context.md` byte-for-byte; zero Sunday commemoration accurately grounded in `RG 17`, `RG 17 a` (*AAS* 52, pp. 598–599) and `RG 112 a–c` (p. 616) without misstating `RG 111 c`; zero saint on 3 Jan verified in 1962 *Calendarium* (p. 686); restricted `aas-52` segment kept strictly at `inspected`; Nativity Preface (`RGMR 484 b`, 2–5 Jan) and common *Communicantes*/*Hanc igitur* after 1 Jan (`RGMR 501`) accurately stated; zero unbound 13 Nov 1962 St. Joseph decree.
2. **Latin Proper Texts (`02-appointed-text.tex`):** All 10 proper bodies and the Nativity Preface verified word-for-word against `src/sources/calendars/roman-1962/propers.yaml`, Pustet 1862, Clementine Vulgate, and Tournai 1889 (`infulsit`; `suscipere` vs Pustet OCR `susrinere`; 1962 Secret long conclusion ending `...in unitate`).
3. **Torres Amat & Sabbatismus *Sermones de tempore* Verbatim Checks:** All 10 Torres Amat `spanishwitness` blocks in `02-appointed-text.tex` match `src/sources/works/felix-torres-amat/...` character-for-character with zero fabricated facsimile-collation claims and proper `, aleluya` separation outside `»`. Both Sabbatismus `published-translation` blocks (`bernardo-circ-1-misterio`, `bernardo-circ-2-sangre`) match `spanish-3f8a92f0/source.txt` character-for-character with exact work URL (`https://www.sabbatismus.com/san-bernardo-de-claraval/sermones-de-tempore/`) and CC BY-SA 4.0 credit.
4. **English-Only Works & Doctrinal / Historical Checkpoints:** Schuster (vol. 3, pp. 323–327), Guéranger (vol. 3, pp. 259–261), Alphonsus Liguori (Med. VIII, pp. 255–258), Bellarmine (Ps 8, 85, 105, 144), Augustine NPNF (Ps 8, 144), and Oxford *Catena Aurea* (1843, pp. 76–79) are verified accurate against disk and summarized strictly in prose without block quotes. Confirmed accurate: Bernard *Missus Est* III (two OT Joshuas without invented names or stone temple); *"no la sombra de un gran nombre, sino su verdad"* in *Sermón I de la Circuncisión*; `Valentino` (not `Valentiniano`); Schuster p. 324 (Pilate *uttered* the Name at sentencing, not *titulus*); St. Jerome named alone as Latin translator of Origen *In Lucam* Hom. XIV; Origen's censures (231–232, 400, 543, disputed 553) match `author-standing-v1.toml` and his universalism on Flp 2, 10 is refuted via Aquinas; catena-only disclosure for Epiphanius and Athanasius; Dessain 1857 placed at **Lieja (`Leodii`)**; zero authored biblical dates outside `research/chronology.toml`.
5. **Spanish Register, Layout, & Homily Mechanics:** Zero *vosotros*/*vuestro*/*os* or 2nd-pl verb forms in body prose or `own-rendering` blocks; unnumbered `\section*{Referencias}` in all three documents (`10`, `15`, `21`); out-of-tree 3-pass `pdflatex` compilation verified 0 overfull hboxes and 0 warnings across `main.tex` (40 pp.), `synthesis.tex` (11 pp.: inventory + 4 senses strictly p. 1, 20-row chronology pp. 2–3 with zero false `p. 2` claim, themes pp. 4–5 with max 102 words/paragraph and ≤2 consecutive prose paragraphs, commentary starting p. 6; `check-proper-components --aux` passed), and `homily.tex` (5 pp.: exact 1,513 spoken words matching `21-homily-note.tex`, warm `ustedes`, zero lectern imperatives, zero Q&A fragments, zero demographic/life-inventory lists, zero sequential Missal tour, zero non-TA `«...»`, one unified closing invitation).
