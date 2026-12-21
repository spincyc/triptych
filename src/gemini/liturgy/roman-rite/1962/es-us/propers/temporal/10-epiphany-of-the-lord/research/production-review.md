# Production Self-Review & Cold-Review Remediation Log

- **Document:** `liturgy/roman-rite/1962/es-us/propers/temporal/10-epiphany-of-the-lord` (`es-US`, Google Gemini)
- **Celebration & Dated Occasion:** La Epifanía del Señor (*In Epiphania Domini*, I clase, *Statio ad S. Petrum*, *Missale Romanum* de 1962, pp. 37--38, nn. 251--260; miércoles 6 de enero de 2027, Calendario Romano General universal)
- **Initial production date:** 2026-12-21
- **Cold-review remediation date:** 2026-12-21 (remediating all 9 Blocking findings and all 6 Advisory findings recorded in untouched `research/cold-review.md`)
- **Leaf path:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/10-epiphany-of-the-lord`

---

## 1. Cold-Review Remediation Ledger (`B1`--`B9`, `A1`--`A6`)

Every finding recorded in `research/cold-review.md` (preserved verbatim as archived) was verified directly against tracked primary witnesses in `src/sources/` and resolved across all three editions (`main`, `synthesis`, `homily`), manifests, and research files:

### Blocking Findings (`B1`--`B9`)

| ID | Before (Cold-Review Defect) | After (Verified Remediation) |
| --- | --- | --- |
| **`B1`** | Epiphany Preface falsely restricted *in festo tantum* and cited as `RGMR 484` (actually Nativity Preface); `RG 64--66` (*De octavis*) conflated with `RG 72` (*Tempus Epiphaniae*) across occasion lines, body prose, apparatus, and bindings. | Corrected occasion lines in `publication.toml` and refreshed `main.tex`, `synthesis.tex`, and `homily.tex` via `tools/tpt document-types refresh` to `(Prefacio propio de la Epifanía y \textit{Communicantes} propio \textit{in festo tantum})`. Across `sections/01, 02, 03, 09, 10, 13, 15, 21`, `propers/verified.md`, `research/context.md`, and `research/source-bindings.toml`: separated `RG 72` / `72 b` (*AAS* 52, p. 607: *Tempus natalicium* and *Tempus Epiphaniae*, 6--13 Jan) from `RG 64--66` (*De octavis*, *Missale Romanum* 1962, p. XV / *AAS* 52, p. 606, newly bound via `rubricae-generales-octavae`); replaced `RGMR 484` with **`RGMR 485`** (1962 pp. 285--286, n. 1074: Preface proper on 6 Jan and 13 Jan, *de Tempore* 7--13 Jan), restricting only the proper *Communicantes* (`RGMR 501`; p. 285 n. 1074, p. 304 n. 1094) *in festo tantum*; removed misapplied `christmas-handbook-1962-rgmr-484` binding. |
| **`B2`** | 1962 Postcommunion printed `ut quae sollemni` with fabricated *Hadrianum* contrast on `solemni`/`sollemni`; *Communicantes* printed `Genitricis` and omitted comma after `Unigenitus tuus,`; 1 Cro 29, 11 added `est enim`. | Collated directly against `repair-2-orations-bd3c92ec.txt`, `christological-orations-a1c65ca5.txt`, and `proper-communicantes-four-heads-20261026-1e80c25b/text.tsv`: fixed Postcommunion to exact `ut, quae solemni celebramus officio, purificatae mentis intellegentia consequamur. Per Dominum.` across `sections/02, 03, 07, 09, 13, 14, 15`, `propers/verified.md`, `research/context.md`, and `research/source-bindings.toml`, removing all fabricated `sollemni` contrasts while retaining the real `intellegentia` vs. 1922 Mame `intelligentia` distinction; fixed *Communicantes* to `quo Unigenitus tuus, ... Genetricis`; fixed 1 Cro 29, 11 to `tuum, Domine, regnum`. |
| **`B3`** | `sections/02, 03`, `research/renderings.toml`, and `research/source-bindings.toml` falsely claimed the *Vulgata Clementina* omits `Jerusalem` at Is 60, 1. | Re-verified `verse-text-27-isaias-0eb1c68d/27-isaias.tsv` (`Surge, illuminare, Jerusalem...`) and corrected all four files (plus `13-concise-themes.tex`) to state accurately that the vocative *Ierusalem* — absent in Hebrew and St. Jerome's *In Isaiam* XVII lemma — entered from the Septuagint and appears in both the *Vulgata Clementina* and the 1962 *Missale Romanum*. |
| **`B4`** | Chrysostom Marcion / Bethlehem house of bread / Herod-unworthy communicants / gold-to-the-needy excerpts attributed to `Homilia VIII, § 5` (actually wholly in **Homily VII**, `homily-07.toml`, Field 7.3--7.5 / PG 57 §§ 4--5), and `crisostomo-hom-mt-6-2-3` omitted § 1; Aquinas `ST III, q. 36` label omitted `a. 7 s. c.`, `renderings.toml` falsely cited `a. 8 ad 4`, and `04-lane` truncated `ut Augustinus dicit` and attributed Augustine's sentence to St. Thomas. | Corrected Chrysostom citations across `sections/04, 05, 08, 10, 14, 15, 21`, `research/renderings.toml` (`crisostomo-hom-mt-6-2-3` → `Homilia VI, §§ 1-3`; renamed `crisostomo-hom-mt-7` → `Homilia VII, §§ 4-5` / Field `§§ 7.3-7.5`), `research/interpretations.md`, and `research/source-bindings.toml` (dropping uncited `homily-08`). Aligned Aquinas in `04-lane` and `renderings.toml` to `ST III, q. 36, a. 7 s. c. y co., y a. 8 ad 3`, restored `, como dice san Agustín en un sermón de la Epifanía` inside the block quote, and attributed it accurately in L53 to san Agustín recogido por santo Tomás. |
| **`B5`** | Cyril *In Malachiam* § 34 Greek genitive absolute `ἐνιέντος Χριστοῦ` mistranslated as `en la mente y en el corazón enviados por Cristo` in `07-lane`. | Corrected in `sections/07-lane-dominator-purified-mind-and-returning-by-another-way.tex` to `cuando, infundiéndolo Cristo, penetra en la mente y en el corazón, limpia entonces toda mancha del pecado`. |
| **`B6`** | Pandoc consumed leading `[M]` in `14-concise-commentary.tex` (`ireneo-adv-haer-3-9-2`) and emitted corrupted `> ostraron` in `web/synthesis.md`; raw ASCII straight apostrophes `'...'` in `03-detailed-commentary.tex` (`jeronimo-in-mal-3-1`) rendered backwards `’` in `web/main.md`. | Started `14-concise-commentary.tex` Irenaeus block cleanly at the verbatim Sabbatismus sentence opening `Y Mateo dice que los Magos... mostraron por los dones...` (zero leading bracket); replaced raw ASCII `'...'` in `03-detailed-commentary.tex` with proper typographical `“...”`. Rebuilt web Markdown and verified `ostraron_bug = False` and `bad_open_quote = []` across all 3 editions. |
| **`B7`** | Internal repository, digitization, pipeline, and audit vocabulary (`eBible latvuc`, `OCR`, `research/renderings.toml`, `cmaa-facsimile-pdf`, `sesión sin red`, `AI158/0391`, `agrees`, `farant/lapide`, `rev. acc0fb6b`, `este estudio`, `testigo de apoyo`) leaked into `07-lane`, `09-scope`, `10-references`, `14-concise-commentary`, and `15-concise-apparatus`. | Purged every internal slug, commit hash, file path, scan-collation code, session-mechanics reference, `OCR`, `este estudio`, and `testigo de apoyo` label from all reader-facing sections, keeping technical verification audit details strictly in `propers/verified.md`, `research/scope.md`, and `research/source-bindings.toml`, and expressing Theodoret's 553 historical caveat and the pending 1962 page-image check in clean book-style Spanish prose. |
| **`B8`** | 15 untranslated English book titles (*The Sacramentary*, *The Liturgical Year*, *Commentary on the Book of Psalms*) in Spanish body prose; 7 *lectura* collisions with Mass readings; banned clichés (`entrelaza`, `doble fecundidad`, `luminosa`/`luminoso`, `formulario`, `glosa`/`glosas`); postconciliar `la oración después de la Comunión` (and `oración secreta`) in `20-homily.tex`. | Used original/Spanish titles (*Liber Sacramentorum*, *El Año Litúrgico*, *Comentario sobre los Salmos* / *Explanatio in Psalmos*) in all body prose while recording the consulted public-domain English translations cleanly in *Alcance* / *Referencias*; eliminated all 7 *lectura* collisions (plus `variante` in `09-scope`); purged all flagged clichés and jargon; replaced postconciliar terminology in `20-homily.tex` with exact 1962 Mass-part names (`la Secreta`, `la Poscomunión`). |
| **`B9`** | Unexpanded `ANF` in `synthesis` (and pre-expansion use in `main`); uncited `*Hadrianum*` and `Sal 71 (72), 1--2 y 10--11` in `21-homily-note.tex`; uncited `RGMR 507`, `Crisólogo CLVIII` (and `CLVII` in `synthesis`), and `Ambrosio §§ 43, 46--48` in `10-references.tex` and `15-concise-apparatus.tex`; inflated Jerome label (`Is 60, 1-3 y 6`) in `14-concise-commentary.tex`. | Expanded `Ante-Nicene Fathers (ANF)` on first use in both `09-scope.tex` and `15-concise-apparatus.tex`; removed uncited `*Hadrianum*` and `Sal 71 (72)` from `21-homily-note.tex`; removed uncited `RGMR 507` (and unused binding), `Crisólogo CLVIII` (aligning `main` to `CLVI--CLVII` and `synthesis` to `CLVI`), and `Ambrosio §§ 43, 46--48` (aligning to `§§ 44--45` across text, references, renderings, and bindings); fixed `14-concise-commentary.tex` Jerome attribution to `sobre Is 60, 1-2`. |

### Advisory / Minor Findings (`A1`--`A6`)

| ID | Before | After (Verified Remediation) |
| --- | --- | --- |
| **`A1`** | Bellarmine Psalm 71 explanation numbering offset (`9--14` / `9--12` omitted exp. 13 and shifted vv. 10--11). | Corrected across `06-lane`, `14-concise-commentary`, `10-references`, `15-concise-apparatus`, `research/scope.md`, and `research/source-bindings.toml` to **`exps. 1, 9--11 y 13`** (mapping exps. 9--10 to Vulgate vv. 10--11, exp. 11 to v. 12, and exp. 13 to v. 14). |
| **`A2`** | Unbracketed `chrematisthentes` in Jerome (`07-lane`) and unbracketed capitalization `La` + `§ 5` slip in Leo *Sermón XXXIII* (`06-lane`). | Bracketed `[\emph{chrematisthentes}]` in `07-lane`; started Leo *Sermón XXXIII* (`06-lane`) cleanly at the verbatim Sabbatismus sentence opening `Se turba Herodes...` and corrected the section range to `§§ 2--4`. |
| **`A3`** | Minor 1962 Latin punctuation/capitalization in Collect (`Stella duce`, `Per eundem Dominum.`) and Secret (`Iesus Christus Filius tuus... Qui tecum vivit et regnat in unitate`), Is 60, 5 variant (`Pustet 1862`), and Rupert *PL* 170 columns (`85--87`). | Aligned Collect and Secret verbatim to the 1962 editorial projections in `02-appointed-text.tex`, documented the Is 60, 5 Pustet 1862 variant in `02-appointed-text.tex`, `09-scope.tex`, and `propers/verified.md`, and corrected Rupert *De divinis officiis* III, 24 to `PL 170, cols. 84--88` across `07`, `10`, `15`, `research/scope.md`, and `research/source-bindings.toml`. |
| **`A4`** | Stacked 3-Father paragraph, mild oral cue/cliché touches, and 2-line print widow on `homily.pdf` p. 3. | Let the preacher carry Chrysologus's antithesis directly in paragraph 3 (retaining attribution in `21-homily-note.tex`), softened all four flagged cues/clichés, tightened spoken text to **1,491 spoken words** (matching `21-homily-note.tex`), and condensed `21-homily-note.tex` cleanly so `homily.pdf` settles on **3 full, balanced pages** (2 full two-column spoken pages ending at `Amén.` + 1 full notes/references/colophon page). |
| **`A5`** | 17 `Underfull \hbox` warnings (including `badness 10000`) from long URLs in `Referencias`. | Wrapped the reference lists in `10-references.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex` in `{\raggedright ...}`, eliminating all URL badness warnings (0 bad underfulls in `synthesis.log` and `homily.log`; `main.log` reduced to 6 minor narrow-cell table wraps in `01-opening.tex`, 0 in `10-references.tex`). |
| **`A6`** | Scratch PDFs compiled manually instead of via `tools/print-document build`. | Rebuilt all three PDFs via `tools/print-document build` (`HOME=/tmp`) verifying `ModDate`, `Última revisión` stamp (`uncommitted sources` prior to commit), PDF anchors, and settled-aux checks. |

---

## 2. Post-Remediation Compiled PDFs & Web Editions

### Compiled PDFs (via `tools/print-document build`, `HOME=/tmp`, 0 Errors / 0 Undefined Refs / 0 Overfull `\hbox`)

| Edition | Pages | Contract Target | `ModDate` | Pagination & Log Audit |
| --- | ---: | --- | --- | --- |
| Expansive Study (`main.tex`) | **39** | 20--50 pp. | `Mon Dec 21 13:47:11 2026 CST` | 0 errors, 0 overfull `\hbox`, 0 undefined refs, 0 URL underfulls in `10-references.tex`; `Última revisión` stamp present. |
| Concise Comparative Study (`synthesis.tex`) | **11** | 10--12 pp. | `Mon Dec 21 13:48:10 2026 CST` | 0 errors, 0 overfull `\hbox`, 0 `badness 10000` underfull `\hbox`, 0 undefined refs; exact `interpretive-pagination-v1`: `inventory` + `overview` + 4 senses = **p. 1**, `chronology` = **p. 2**, `themes` = **pp. 3--4**, `commentary:start` = **p. 5**. |
| Parish Homily (`homily.tex`) | **3** | 3--6 pp. | `Mon Dec 21 13:51:30 2026 CST` | **1,491 spoken words** (exact match to `21-homily-note.tex`); 0 errors, 0 overfull `\hbox`, 0 `badness 10000` underfull `\hbox`; 2 full two-column spoken pages (ending at `Amén.` on p. 2) + 1 full notes/references/colophon page on p. 3. |

### Web Editions (Refreshed & Audited, Recorded in `web-edition.toml`)

| Edition | Rendered Words | Raw TeX / MathML / Empty `<th>` | `> ostraron` / Backwards `’` | Markdown SHA-256 |
| --- | ---: | :---: | :---: | --- |
| Main (`10-epiphany-of-the-lord`) | **20,113** | 0 / 0 / 0 | 0 / 0 | `ce4ed97761fa37fd94b61dca812e42a698547aec4f6c4badba65002e3ac12580` |
| Synthesis (`10-epiphany-of-the-lord-synthesis`) | **5,969** | 0 / 0 / 0 | 0 / 0 | `2b386080cf56c377ad6a6e11417b9ae4603e01f1912969b49124fb8bf7681b73` |
| Homily (`10-epiphany-of-the-lord-homily`) | **2,052** | 0 / 0 / 0 | 0 / 0 | `41c302e896c7f81de16429a175c5b01fd67c9ed8e9bc2a7e5a73abfea2014b4f` |

---

## 3. Post-Remediation Verification Gate Results (All Exit 0)

1. `tools/print-document build --document publication:gemini/liturgy/roman-rite/1962/es-us/propers/temporal/10-epiphany-of-the-lord --edition {main,synthesis,homily} --output-format pdf` — **EXIT 0** (all 3 editions)
2. `tools/check-proper-identity --document liturgy/roman-rite/1962/es-us/propers/temporal/10-epiphany-of-the-lord` — **EXIT 0** (`Identity 10 is registered in the roman-1962 calendar`)
3. `tools/check-proper-components --provider gemini --document ... --phase scope` — **EXIT 0** (`Proper component manifests valid: 1.`)
4. `tools/check-proper-components --provider gemini --document ... --phase content` — **EXIT 0** (`Proper component manifests valid: 1.`)
5. `tools/check-proper-components --provider gemini --document ... --phase artifacts --build-root ... --aux ...` — **EXIT 0** (`Proper component manifests valid: 1.`)
6. `tools/check-generation-metadata --provider gemini --document ...` — **EXIT 0** (`1 canonical record(s), 0 inherited record(s)`)
7. `tools/document-schema check --provider gemini --document ...` — **EXIT 0** (`1 documents, 3 outputs: 0 source schema errors.`)
8. `tools/check-web-edition --provider gemini --document ...` — **EXIT 0** (`1 eligible, 0 conditional, 0 ineligible.`)
9. `scripts/_proper_study.py source-dispositions --provider gemini --document ... --mode source` — **EXIT 0** (`63/63` bindings reconciled 1:1 with exact `binding_sha256` and canonical Vulgate extents)
10. `tools/tpt proper-chronology record --provider gemini --document ... --check` — **EXIT 0** (`current with the chronology corpus`)
11. `tools/tpt proper-chronology annotations --provider gemini --document ... --check` — **EXIT 0** (`current with the chronology corpus`)
12. `tools/check-content-preflight --provider gemini --document ... --edition leaf` — **EXIT 0** (63/63 bindings valid, 40 block quotes / 31 renderings, 0 English-mediated quotes, 0 *vosotros* leaks, 0 house-voice violations, 0 English leakage, 29/29 references used)
13. `tools/check-content-preflight --provider gemini --document ... --edition research` — **EXIT 0**
14. `tools/check-content-preflight --provider gemini --document ... --edition synthesis` — **EXIT 0** (8 block quotes / 31 renderings, 6/6 references used)
15. `tools/check-content-preflight --provider gemini --document ... --edition homily` — **EXIT 0** (0 block quotes, 5/5 references used)
