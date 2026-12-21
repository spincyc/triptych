# Independent Cold Review: *Guadalupe: tradición, imagen y recepción eclesial* (`es-US`)

- **Review date:** `2026-12-14`
- **Reviewer role:** Independent blind-reader cold reviewer (zero authoring history)
- **Reviewed publication:** `src/gemini/theology/es-us/mariology/guadalupe/`
- **Governing contracts:** `guidance/editorial.md`, `guidance/theology/mariology.md`, `guidance/web-editions.md`, `scripts/document_schema_checks/reference.py`

---

## Verdict: `REPAIR REQUIRED` → `REMEDIATED`

The independent blind-reader cold review found the monograph publication-strong in its primary-source fidelity, Catholic theological voice, historiography, scientific claim audit, acronym hygiene, and canonical taxonomy: **all 14 `spanishwitness` blocks passed verbatim forensic verification** against their primary Spanish (Torres Amat 1883–1884) and Latin (*ASS*/*AAS*/*vatican-la*) witnesses without English mediation, and voice, acronyms, historical balance, physical examination, and canonical distinctions were clean.

Four concrete blocking findings (`B1`–`B4`) and six minor polish items (`P1`–`P6`) were surfaced for surgical remediation before release.

---

## Blocking Findings (`B1`–`B4`)

### B1. Overclaimed `verified` states on restricted zero-payload artifacts in `research/source-bindings.toml`
- **File & lines:** `research/source-bindings.toml`, lines `370–387` (`notitiae-503-504` passage and segment), `448–456` (`lumen-gentium` AAS 57 passage), `466–474` (`dei-verbum` AAS 58 passage), and `509–516` (`usccb-2026` passage).
- **Issue:** Five bindings referencing restricted non-retained repository artifacts declared `states = ["cataloged", "acquired", "inspected", "verified"]` with `verified_on = "2026-12-14"`; `lumen-gentium` and `dei-verbum` listed sub-paragraph loci beyond their top-level passage bounds (`1-69` / `1-26`), and `usccb-2026` overstated what pp. 7–8 directly establish.
- **Disposition (`REMEDIATED`):**
  - Downgraded all five restricted non-retained bindings (`notitiae-503-504` passage & segment, `lumen-gentium` AAS 57, `dei-verbum` AAS 58, and `usccb-2026`) to `states = ["cataloged", "acquired"]` and removed `verified_on = "2026-12-14"`.
  - Restricted `loci` on `lumen-gentium` and `dei-verbum` AAS passages to `["1-69"]` and `["1-26"]`.
  - Narrowed `usccb-2026` `context` to what pp. 7–8 establish (2026 First Sunday of Advent anchor and liturgical cycle bounds, paired with independent calendar computation confirming Saturday, 12 December 2026 in the Second Week of Advent).
  - Noted explicitly on both `notitiae-503-504` bindings that they rely on the central repository's `2026-07-23` inspection of the restricted non-retained PDF.
  - Aligned `research/source-audit.md` lines `35–39` with these exact binding states.

### B2. Missing UNAM-IIH citation condition and JCB CC BY 4.0 credit line in `sections/99-referencias.tex`
- **File & lines:** `sections/99-referencias.tex`, lines `41` (Laso de la Vega 1649) and `46` (O'Gorman 1986/2019).
- **Issue:** The JCB CC BY 4.0 digitization of *Huei tlamahuiçoltica* omitted the required verbatim credit line (`Courtesy of the John Carter Brown Library`), and O'Gorman's *Destierro de sombras* omitted the UNAM-IIH digital edition citation conditions (`2.ª ed.`, `ISBN 968-837-840-4`, `D. R. © 2018, UNAM–Instituto de Investigaciones Históricas`, and electronic URL).
- **Disposition (`REMEDIATED`):**
  - Line `41` (Laso de la Vega): added verbatim credit line `crédito: «Courtesy of the John Carter Brown Library»`.
  - Line `46` (O'Gorman): added `2.\textsuperscript{a}~ed.`, `ISBN~968-837-840-4`, `D.\,R.~\copyright~2018, UNAM--Instituto de Investigaciones Históricas`, and `\url{http://www.historicas.unam.mx/publicaciones/publicadigital/libros/222c/destierro_sombras.html}`. Verified clean line wrapping (0 overfulls) in the rebuilt 25-page PDF and clean Markdown link rendering in the rebuilt web edition.

### B3. Audit/pipeline self-narration in reader-facing apparatus
- **Files & lines:** `sections/90-alcance-y-delimitaciones.tex:22` and `sections/99-referencias.tex:15–16, 25–31`.
- **Issue:** `90-alcance-y-delimitaciones.tex:22` carried internal inspection wording (`ni reconstruir citas textuales no inspeccionadas`), and `99-referencias.tex` repeated internal compliance tags (`expuesta doctrinalmente sin reproducción textual` on lines `15–16`; eight `expuesta/expuesto(s) sin reproducción textual` tags on lines `25–31`).
- **Disposition (`REMEDIATED`):**
  - Replaced `90-alcance-y-delimitaciones.tex:22` wording with `se exponen en prosa con fidelidad histórica y doctrinal, sin citas literales tomadas de traducciones intermedias al inglés.`
  - Removed `; expuesta doctrinalmente sin reproducción textual` from Nicea II and San Juan Damasceno (`99-referencias.tex:15–16`) and dropped all eight `expuesta/expuesto(s) sin reproducción textual` compliance tags (`99-referencias.tex:25–31`), retaining concise `derechos reservados` notices on modern copyrighted editions.

### B4. English false-friend calque (`reclamos`)
- **File & line:** `sections/04-la-sagrada-imagen-iconografia-y-examen-material.tex:74`.
- **Issue:** `Difundir reclamos infundados` calqued English *claims* (`reclamos` in Spanish means complaints/demands rather than assertions/claims).
- **Disposition (`REMEDIATED`):** Replaced `Difundir reclamos infundados` with `Difundir aseveraciones infundadas`.

---

## Polish Items (`P1`–`P6`)

1. **P1 (`sections/05-recepcion-eclesial-actos-pontificios-y-estatuto-canonico.tex:32`):** Tightened `"aclamaron a la Virgen del Tepeyac"` to `"invocaron a la Virgen Inmaculada, recordando en primer lugar su santuario guadalupano, con palabras de honda gratitud apostólica"` to reflect *ASS* 32, p. 699 accurately.
2. **P2 (`sections/06-liturgia-y-devocion-del-12-de-diciembre.tex:9`):** Replaced `el formulario propio aprobado por Benedicto~XIV` with `la Misa propia aprobada por Benedicto~XIV`.
3. **P3 (Read-aloud cadence — three extra-long periodic sentences):**
   - `sections/02-estratos-documentales-y-critica-historica.tex:41`: split García Icazbalceta's silence argument into three crisp sentences preserving every historical datum.
   - `sections/04-la-sagrada-imagen-iconografia-y-examen-material.tex:9`: split the Nicaea II sentence into two crisp sentences (latreía vs. timetikè proskýnesis; St. Basil and honor passing to the prototype).
   - `sections/06-liturgia-y-devocion-del-12-de-diciembre.tex:54`: split the 8–12 December 2026 Marian week description into three crisp sentences.
4. **P4 (`sections/99-referencias.tex:46`):** Removed the bare-name appendage `, consultado junto con los estudios críticos de Stafford Poole y Lisa Sousa` from O'Gorman's bibliographic entry, leaving Poole and Sousa contextualized in prose at `sections/02:43`.
5. **P5 (`research/source-audit.md:8` & `research/source-bindings.toml:16–33`):** Clarified concisely that `scan-collation-f5fb50f1` collated 191 Advent Year B verses (so Guadalupe Torres Amat verses rely on Emendatio's CC0 v1.0.0 transcription without Guadalupe-specific scan collation, while none of the three recorded corrections affects the Guadalupe verses).
6. **P6 (`sections/05-recepcion-eclesial-actos-pontificios-y-estatuto-canonico.tex:51` & `research/source-audit.md:21` & `research/source-bindings.toml:335`):** Matched *AAS* 4, pp. 641–642 verbatim (`«Santa Maria de Guadalupe, Esperanza nuestra, salva á nuestra patria» (según la grafía impresa de 1912)`) and tightened the *AAS* 4 artifact line range to `26992–27031`.

---

## Post-Remediation Verification Record (`2026-12-14`)

- **Print PDF build (`./tools/print-document build`):** **25 pages** (Letter, `612 x 792 pts`), exit `0`, **0 Overfull hboxes / 0 LaTeX warnings / 0 errors / 0 undefined references**. Visual inspection of rasterized pages (`page-21.png`, `page-23.png`, `page-24.png`, `page-25.png` at 150 DPI) confirmed the 10-row Synopsis still sits on a single page (PDF p. 21 / Arabic p. 19), the updated *Referencias* entries (including JCB CC BY 4.0 credit line and UNAM-IIH URL/copyright) wrap cleanly with zero margin overflow, and the terminal colophon sits cleanly on PDF p. 25 without a spill page.
- **Web edition (`./tools/web-edition` + HTML/Markdown audit + `./tools/check-web-edition`):** **16,177 rendered words**, **0 raw TeX macros**, **0 label leaks**, **0 empty `<th>`**, **40/40 fragment links resolved**, both Spanish `studybox` plate equivalents intact, updated `web-edition.toml` with Markdown SHA-256 `6d3dde8dbeb12c7aad24cc8ae35d6e8620f72497da4f0ad596b4d522adc079f1`.
- **Automated gates (all exited `0`):**
  - `./tools/document-types refresh --leaf gemini/theology/es-us/mariology/guadalupe` → `current`
  - `./tools/document-schema check --leaf gemini/theology/es-us/mariology/guadalupe` → `1 documents, 1 outputs: 0 source schema errors`
  - `./tools/check-generation-metadata --provider gemini --document theology/es-us/mariology/guadalupe` → `1 canonical record(s), 0 inherited record(s)`
  - `./tools/check-web-edition --provider gemini --document theology/es-us/mariology/guadalupe` → `1 eligible, 0 conditional, 0 ineligible`
  - `./tools/check-content-preflight --provider gemini --document theology/es-us/mariology/guadalupe` → all checks green (`54/54` bindings valid and fingerprinted; `14/14` `spanishwitness` blocks with zero English mediation; `30/30` references used; `12` restricted sources, `0` reproduced; `0` `vosotros`; `0` `english-leakage`, `house-voice`, `citation-format`, or `identifiers-resolve` defects).
