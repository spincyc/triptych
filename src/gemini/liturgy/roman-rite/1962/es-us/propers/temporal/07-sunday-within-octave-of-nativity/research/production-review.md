# Production Self-Review & Cold-Review Remediation Log

- **Document:** `liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity` (`es-US`, Google Gemini)
- **Occasion:** El Domingo dentro de la Octava de la Natividad del Señor (*Dominica infra octavam Nativitatis Domini*, II clase; domingo 27 de diciembre de 2026, *Missale Romanum* de 1962, pp. 22--23)
- **Initial production date:** 2026-12-20
- **Cold-review remediation date:** 2026-12-21 (remediating all findings in untouched `research/cold-review.md`)
- **Leaf path:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity`

---

## 1. Cold-Review Remediation Ledger (`B1`--`B10`, `I1`--`I7`, `P1`--`P5`)

Every finding recorded in `research/cold-review.md` (preserved untouched) has been verified directly against tracked primary witnesses on disk and remediated inside this leaf root (with `B10` transparently documented as an upstream shared-template layout constraint outside leaf write scope):

### Blocking Findings (`B1`--`B10`)

| ID | Before (Cold-Review Defect) | After (Verified Remediation) |
| --- | --- | --- |
| **`B1`** | Scrambled *Hadrianum* attribution: Collect falsely assigned to Sept. Ember Saturday (`p. 104, fol. 102v`) with fabricated "deliberate transplant" narrative in `sections/03, 07, 09, 10, 13, 15` and `production-review.md`. | Verified on disk against `sacramentarium-gregorianum-hadrianum/editions/wilson-1915`: Collect (*Omnipotens sempiterne Deus, dirige*) stands on **p. 16** (`ORATIO IN ALIA DOMINICA`) and **p. 164 (fol. 159v)** (`Dominica II post Natale Domini`), matching *Gelasianum* (Wilson 1894, p. 320, `Gerb. p. 15`); **p. 104 (fol. 102v)** holds the **Secreta** (*Super oblata*, Sept. Ember Saturday, paralleling Palm Sunday p. 46, fol. 45). Corrected across `sections/03, 07, 09, 10, 13, 15`, `propers/verified.md`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and this review; renamed `07-lane` subsection and removed speculative transplant narrative. |
| **`B2`** | Composed Spanish vocal translations of Nativity Preface (`sections/03` L81) and Collect final clause (`sections/05` L61) printed in `«...»`. | Converted both to unquoted third-person descriptive Spanish exposition citing brief Latin clauses (`\latin{...}`), honoring the received-prayer rule across all editions. |
| **`B3`** | Fabricated Guéranger Collect summary (`sections/03` L23: angels' song at Bethlehem on wrong `p. 377`), wrong Postcommunion page (`p. 381`), and truncated chapter range (`pp. 377--381`). | Verified directly against `prosper-gueranger/the-liturgical-year/editions/1868-english-duffy-volume-2-christmas-1`: chapter spans **`Christmas, Vol. I`, pp. 374--381** (Mass **pp. 375--380**); Collect is **p. 376** (divine rule taught by our Saviour, the Sun of Justice, guiding our steps in the path of good works); Postcommunion is **p. 380**. Corrected across `sections/03, 07, 09, 10, 14, 15`, `research/interpretations.md`, `research/source-bindings.toml`, `research/source-dispositions.toml`, and this log. |
| **`B4`** | Silent deletion of `Origenes, et` inside St. Thomas Aquinas's direct block quotation (`ST` III, q. 27, a. 4, ad 2) in `sections/04-lane` L66. | Restored exact `Orígenes y algunos otros doctores` in `sections/04-lane` and `sections/14-concise-commentary` (`tomas-st-iii-27-4-ad2`), with surrounding explanatory prose clarifying how St. Thomas cites that attenuated tradition on maternal sorrow while strictly excluding all defect of faith or sin. |
| **`B5`** | Corrupted Latin `\latin{reciperemus}` substituted for St. Augustine's Old Latin `\latin{recipiamus}` inside `agustin-in-gal-29-31` (`sections/05`, `sections/14`, `research/renderings.toml`, `research/interpretations.md`). | Restored exact `\latin{recipiamus}` in `sections/05`, `sections/14`, `research/renderings.toml`, and `research/interpretations.md`, noting in surrounding prose that the Vulgate and 1962 Missal use imperfect `\latin{reciperemus}` with the same `re-` prefix. |
| **`B6`** | Authored biblical composition date (`escrita hacia el año 49--55 d. C.`) in `sections/03-detailed-commentary.tex` L27 outside the shared chronology corpus. | Deleted the authored date completely so biblical dating rests exclusively on the shared generated chronology table. |
| **`B7`** | Inflated `verified` states on remote CMAA PDF (#1) and uncollated raw-OCR artifacts (#25, #30, #31, #47, #67--#70); overstated incipit-only binding #4; uncollated raw-OCR block quotes of Bede, Rupert, and Sicard; unbound `AAS 54 (1962), p. 873`; overstatement in `09-scope.tex` L7. | Downgraded #1 to `role = "lead"`, `states = ["cataloged"]` (removing `source_fingerprint` and `verified_on`, with matching `lead` disposition) and #25, #30, #31, #47, #67--#70 to `["cataloged", "acquired", "inspected"]` (removing `verified_on`); corrected #4 notes to incipit-only scope; **added verified binding #71** (`passage.holy-see.acta-apostolicae-sedis.volume-54-1962.p-873`) and reconciled all **71/71** rows in `research/source-dispositions.toml`; converted Bede, Rupert, and Sicard uncollated raw-OCR blocks in `sections/04, 07, 08, 14` to indirect Spanish prose and removed their 4 uncollated keys from `research/renderings.toml` (37 verified/collated keys remain); stated the 7-proper 1962 facsimile collation boundary candidly in `sections/09-scope.tex` and `sections/15-concise-apparatus.tex`. |
| **`B8`** | Misquotation of Torres Amat Sab 18, 15 (`«cual terrible guerrero»` for `«cual terrible campeon»`) and unlabeled composed inline Scripture quotes in `«...»` across `sections/03, 04, 05, 06, 07, 13`. | Corrected Sab 18, 15 (`«cual terrible campeon»` / `\latin{durus debellator}`) and converted every unlabeled inline Scripture clause (`03`, `04`, `05`, `06`, `07`, `08`, `13`) into unquoted prose exposition or explicit Latin glosses (`\latin{...}`). |
| **`B9`** | Missing mandatory CC BY-SA 4.0 upstream attribution (`OpenGreekAndLatin/csel-dev`, University of Leipzig) for St. Ambrose *Apologia prophetae David* (`CSEL` 32.2). | Added explicit `OpenGreekAndLatin/csel-dev (Universidad de Leipzig), presentado por Sophia Scriptura` CC BY-SA 4.0 credit in `sections/09-scope.tex`, `sections/10-references.tex`, `sections/15-concise-apparatus.tex`, `research/source-bindings.toml` (#44), and `research/renderings.toml` (`ambrosio-apologia-david-80`). |
| **`B10`** | Upstream shared-template Page 2 chronology overflow in `synthesis.pdf` (`triptych:concise:chronology:end` = p. 3 by 2 lines). | Outside exclusive leaf write scope (`scripts/_proper_chronology.py`, `scripts/_proper_chronology_page.py`, `src/common/chronology-table.tex` untouched). Documented transparently in § 3 below; no false `"p. 2"` claim exists in reader prose. |

### Important Findings (`I1`--`I7`)

| ID | Before | After (Verified Remediation) |
| --- | --- | --- |
| **`I1`** | `sections/13-concise-themes.tex` opened with 236 words of rubric mechanics and a 139-word paragraph exceeding the 120-word ceiling. | Now opens immediately with a 78-word direct theological thesis naming the Sunday's unifying movement, followed by a compact 111-word 2026 liturgical summary (leaving Monday 28 Dec Holy Innocents to `15-concise-apparatus.tex` and stating Vulgate/Hebrew psalm numbering). Every paragraph in `13-concise-themes.tex` is strictly **≤ 111 words** (both whitespace and regex word tokens; range 61--111 words), with ≤ 2 consecutive paragraphs per subsection across exactly 2 physical pages. |
| **`I2`** | Unsupported compiler-intent assertions (`deliberadamente`, `deliberada`, `trasplante deliberado`) in `sections/03` L39/L51 and `sections/07` L51. | Replaced with direct observable descriptions of liturgical order, lexical recurrence, and shared Roman prayer history (retaining only Bellarmine's `sin cálculo deliberado` on spontaneous breath in `06-lane` L33). |
| **`I3`** | Direct-translation accuracy and silent-omission slips in Lapide (`03` L15), Jerome (`05` L40), Augustine (`06` L42 & `14` L61), and Ambrose (`06` L30). | Restored omitted phrases in Lapide (`vel verbo...`, `et vindictam`) and Jerome (`en el Evangelio según san Mateo`, `la reprende`, `comprados por un precio`); restored singular *tú* (`¿Quieres ser trono de Dios? Prepara en tu corazón... Escucha...`) in Augustine's direct quote (`06` & `14`); rendered Ambrose's substantive `quod` clause accurately as `el hecho de que asumió la humildad`. |
| **`I4`** | Missing English translator credits and work titles for Guéranger and Schuster in `sections/15-concise-apparatus.tex` L21 and Schuster in `sections/09-scope.tex` L9. | Added full titles and translators (`The Liturgical Year`, trad. Dom Laurence Shepherd; `The Sacramentary`, trad. Arthur Levelis-Marke) in both `09-scope.tex` and `15-concise-apparatus.tex`. |
| **`I5`** | Imprecise Origen censure summary in `sections/04-lane` L19 compared to `author-standing-v1.toml` and `09-scope.tex`. | Aligned `04-lane` L19 strictly with `author-standing-v1.toml` (disciplinary Alexandrian synods 231--232 under Demetrius; Council of Alexandria 400 under Theophilus + Pope Anastasius's letter; local Synod of Constantinople 543 under Mennas following Justinian's edict; debated conciliar status of 553 anathemas). |
| **`I6`** | Postconciliar phrase echo (`sobre las ofrendas y después de la Comunión`) in `sections/20-homily.tex` L5; style/voice slips (`contrapunto`, `luminosa`, `entrelazan`, `elementos propios`, `doctrina católica rechaza`, `no pretende`, OCR-mechanics note in `09-scope.tex`). | Recast `20-homily.tex` L5 in pure 1962 idiom (`la oración secreta del ofertorio y la poscomunión`, also tightening `sobre las ofrendas` echoes in `02`, `07`, `13`); eliminated every flagged cliché, working-jargon term, external-observer phrase (`Iglesia rechaza`), defensive phrasing, and digital-OCR mechanics leak across all sections. |
| **`I7`** | `RG 67` cited as `AAS 52, p. 607` (actually `p. 606`, with `RG 68--69, 72` on `p. 607`) and `RG 111 b` cited as `p. 616` alone (spans `pp. 615--616`). | Updated to `pp. 606--607` for `RG 67--69, 72 y 72 a` (`sections/01, 13`, `propers/verified.md`, `research/context.md`), `p. 606` for `RG 67` (`source-bindings.toml` #10, `source-dispositions.toml`), and `pp. 615--616` for `RG 111 b` (`source-bindings.toml` #17, `source-dispositions.toml`). |

### Minor / Polish Findings (`P1`--`P5`)

| ID | Before | After (Verified Remediation) |
| --- | --- | --- |
| **`P1`** | Missing comma before `Deus` in bracketed Latin prayer conclusions (`02-appointed-text.tex` L32, L109, L135). | Corrected all three bracketed expansions to `[... Spiritus Sancti, Deus, per omnia saecula saeculorum. Amen]`. |
| **`P2`** | `Sal 4, 7` in `04-lane` L79 lacked Hebrew verse correspondence. | Added `[Hebr. 4, 6]` alongside `Sal 4, 7`. |
| **`P3`** | Bound *Gelasianum* (Wilson 1894, p. 320, `Gerb. p. 15`) unused in reader-facing sections. | Cited cleanly alongside *Hadrianum* pp. 16 & 164 in `sections/03, 07, 09, 10, 13, 15`. |
| **`P4`** | Unbracketed mid-sentence trimming/recapitalization in condensed `spanishwitness` excerpts in `14-concise-commentary.tex`. | Audited all 9 retained concise block quotations word-for-word against `sections/04--07`, bracketing every trimmed/recapitalized opening (`[...]`, `[A]firmamos`, `[E]n`, `[N]o`, `[L]os`) and completing truncated tails cleanly. |
| **`P5`** | Missing exclamation punctuation on exclamative opener in `20-homily.tex` L13 (`Qué consuelo tan grande...`). | Recast cleanly in declarative form (`Un consuelo muy grande encierra esa verdad para ustedes...`) and tightened ~45 words overall so `homily.pdf` eliminates its 4-line orphan page 3 and settles on **3 full balanced pages** (**1,493 spoken words**, matching `21-homily-note.tex`). |

---

## 2. Post-Remediation Compiled PDFs & Web Editions

### Compiled PDFs (via `tools/print-document build`, `HOME=/tmp`, 0 Errors / 0 Undefined Refs / 0 Overfull `\hbox`)

| Edition | Pages | Contract Target | Status & Pagination Notes |
| --- | ---: | --- | --- |
| Expansive Study (`main.tex`) | **44** | 20--50 pp. | Final page 92% full (44 lines vs. 48 on p. 43); 0 errors, 0 overfull `\hbox`, 0 undefined refs. |
| Concise Comparative Study (`synthesis.tex`) | **12** | 10--12 pp. | Page 1 exact (`inventory` + `overview` + all 4 senses on **p. 1**); `themes` occupies exactly 2 pages (`pp. 4--5`, max paragraph **111 words**); `commentary` fills `pp. 6--10`; apparatus & references fill `pp. 11--12` (final page 83% full, 38 lines); 0 errors, 0 overfull `\hbox`. **Upstream shared-template Page 2 blocker (`B10`) documented in § 3.** |
| Parish Homily (`homily.tex`) | **3** | 3--6 pp. | **1,493 spoken words** (matching `sections/21-homily-note.tex`); zero orphan tail — 2 full two-column spoken pages (84 + 90 lines) + 1 full notes/references/rights page (40 lines); 0 errors, 0 overfull `\hbox`. |

### Web Editions (Refreshed `tools/web-edition` + `Python-Markdown` Audit, Recorded in `web-edition.toml`)

| Edition | Rendered Words | Fragment Links | Raw TeX / Empty `<th>` | Markdown SHA-256 |
| --- | ---: | :---: | :---: | --- |
| Main (`07-sunday-within-octave-of-nativity`) | **25,110** | 11 / 11 | 0 / 0 | `2ec282462a1428c2de38bea168e8f93531b7545bc2b28fa9e7bbf3ed19539924` |
| Synthesis (`07-sunday-within-octave-of-nativity-synthesis`) | **5,958** | 0 / 0 | 0 / 0 | `95de5638ae986b0b7399564748547674f9a1f87627ae3f54afce8b9f5ebe5924` |
| Homily (`07-sunday-within-octave-of-nativity-homily`) | **2,151** | 0 / 0 | 0 / 0 | `2208b52c9ee0112ea0041731498ae555431c60e2d866fa44a6e1c3d1e2f970c9` |

---

## 3. Post-Remediation Verification Gates & Upstream `B10` Note

### Leaf-Owned Gates (All Verified Exit 0)

1. `tools/proper-chronology record --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity --check` — **EXIT 0** (`current`)
2. `tools/proper-chronology annotations --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity --presentation orientation-v4 --check` — **EXIT 0** (`current`)
3. `tools/document-types refresh --leaf gemini/liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity` — **EXIT 0** (`current`)
4. `scripts/_proper_study.py source-dispositions --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity --mode source` — **EXIT 0** (`71/71` bindings reconciled 1:1)
5. `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity --phase content` — **EXIT 0** (`Proper component manifests valid: 1.`)
6. `tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity` — **EXIT 0** (`1 canonical record(s), 0 inherited record(s)`)
7. `tools/document-schema check --leaf gemini/liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity` — **EXIT 0** (`1 documents, 3 outputs: 0 source schema errors.`)
8. `tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity` — **EXIT 0** (`1 eligible, 0 conditional, 0 ineligible.`)
9. `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity` — **EXIT 0** across all four editions (`--edition leaf`, `--edition research`, `--edition synthesis`, `--edition homily`; 71 bindings [1 restricted `AAS 54` passage with 0 restricted bytes reproduced], 37 verified/collated renderings in `main.tex`, 9 condensed renderings in `synthesis.tex`, 0 English-mediated patristic quotations, 0 `vosotros` outside verbatim Torres Amat, 0 house-voice errors).

### Upstream Shared-Template Blocker (`B10` — Outside Exclusive Leaf Root)

- `tools/check-proper-components --phase artifacts` continues to fail solely on the shared repo-generated Spanish Page 2 chronology projection (`generated/scriptural-date-location-page.tex` + `research/chronology-table.tex`): this Mass generates **19 orientation rows** (below the `> 24` compact threshold in `scripts/_proper_chronology.py:1949`), and the 4-line Spanish footnote in `scripts/_proper_chronology_page.py` pushes 2 lines onto page 3 (`triptych:concise:chronology:end` = `\abspage{3}`, moving `themes` to pp. 4--5 and `commentary` to p. 6). Because shared template scripts lie outside this leaf's exclusive write scope, they were not modified; resolving that 2-line shared `es-US` chronology-page overflow upstream will drop `synthesis.pdf` from 12 pages to **11 pages** with exact `p. 1 / p. 2 / pp. 3--4 / p. 5+` anchors.
