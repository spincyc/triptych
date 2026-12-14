# Cold Review — Tercer Domingo de Adviento (1962 Roman Rite, `es-US`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/03-third-sunday-of-advent/`
- **Editions reviewed:** Expansive Study (`main.tex` / `main.pdf`), Concise Study (`synthesis.tex` / `synthesis.pdf`), Parish Homily (`homily.tex` / `homily.pdf`), plus all three web editions and tracked research records.
- **Review date:** `2026-12-13`
- **Reviewer stance:** Independent cold review (zero prior authoring history on this leaf).
- **Verdict:** **`REPAIR REQUIRED`**

## Executive Rationale

The leaf's underlying 1962 liturgical scholarship, patristic and scholastic fidelity, direct translation from Latin and Greek originals (zero English-mediated block quotations), and overall U.S. Hispanic Catholic Spanish register — especially the warm, dignified spoken cadence of the parish homily — are strong. All automated schema, identity, web-edition eligibility, component, and content-preflight gates currently pass, and all three compiled PDFs avoid rights-only orphan final pages.

Nevertheless, **ten blocking defects** across rights attribution, Spanish liturgical terminology, *ustedes* consistency, internal pipeline/path leakage, print TOC and running-head integrity, concise-study pagination hygiene, interpretive-lane structure, abbreviation expansion, and homily discipline prevent publication without a focused repair pass.

---

## Blocking Findings

### B1. Missing Required CC BY-SA License Attributions for Two Licensed Digital Witnesses (All 3 Editions)
- **Files & lines:**
  - `sections/09-scope.tex:7`, `sections/10-references.tex:12–13`
  - `sections/15-concise-apparatus.tex:4,12–13`
  - `sections/21-homily-note.tex:16–17`
- **Issue:** An audit of every artifact bound in `research/source-bindings.toml` and `research/renderings.toml` shows that two Latin patristic witnesses used directly for `spanishwitness` renderings are **CC BY-SA licensed**, not public-domain raw scans:
  1. `artifact.augustine.in-iohannis-evangelium-tractatus.2026-sophia-scriptura-pl35-latin.complete-normalized-7305191e` — `rights_status = "licensed"`, **`license = "CC-BY-SA-4.0"`**, attribution: **Sophia Scriptura** (`https://sophiascriptura.com/fathers/augustine-tractatus-ioannem/read/`). Used directly for `agustin-trat-jn-4-9-bautismo` (`04-lane-hidden-presence.tex:38–40`) and `agustin-trat-jn-5-7-potestad` (`07-lane-stational-vigil.tex:29–31`, `14-concise-commentary.tex:47–49`), and cited in `21-homily-note.tex:17`.
  2. `artifact.gregory-the-great.homiliae-in-evangelia.wikisource-web-2026-09-17.complete-extracted-text-dc25dd69` — `rights_status = "licensed"`, **`license = "CC-BY-SA-3.0"`**, attribution: **Latin Wikisource** (contributor Mizardellorsa, `https://la.wikisource.org/wiki/Homiliarum_in_Evangelia`). Used directly for `gregorio-hom-7-1-elias`, `gregorio-hom-7-2-voz-camino`, `gregorio-hom-7-3-correa`, and `gregorio-hom-7-4-humildad` (`04-lane-hidden-presence.tex:12–32`, `14-concise-commentary.tex:41–43`), and cited in `21-homily-note.tex:16`.
  None of the three editions prints the required CC BY-SA 4.0 / CC BY-SA 3.0 attribution, contributor/project name, or source URL (`guidance/editorial.md` § *Rights, quotation, and received prayer*).
- **Concrete fix:** Add explicit CC BY-SA 4.0 (Sophia Scriptura, URL) and CC BY-SA 3.0 (Wikisource en latín, colaborador Mizardellorsa, URL) attributions in `sections/10-references.tex:12–13`, `sections/15-concise-apparatus.tex:12–13`, and `sections/21-homily-note.tex:16–17`, with a brief notice in `sections/09-scope.tex:7` and `sections/15-concise-apparatus.tex:4`. (Alternatively, for St. Gregory, if the renderings are verified exclusively against the tracked public-domain Migne PL 76 witness `ia-djvu-text-13c0bbad`, update `research/renderings.toml` and `research/source-bindings.toml` to cite PL 76 alone; for St. Augustine's *Tractatus*, Sophia Scriptura is the sole held normalized Latin text and MUST carry CC BY-SA 4.0 attribution.)

### B2. Pervasive `lectura` Collision Between Interpretive Lanes and Mass Readings (`main.tex` & `homily.tex`)
- **Files & lines:**
  - `sections/04-lane-hidden-presence.tex:1–2,60,64,66` (`\runninghead{Lectura 1: ...}`, `\properlane{hidden-presence}{Primera lectura: ...}`, `esta lectura`)
  - `sections/05-lane-joy-under-trial.tex:1–2,6,34,38,40` (`Lectura 2`, `Segunda lectura: ...`, `la primera lectura`, `esta lectura`)
  - `sections/06-lane-ordered-joy.tex:1–2,48,52,54` (`Lectura 3`, `Tercera lectura: ...`, `esta lectura`)
  - `sections/07-lane-stational-vigil.tex:1–2,6,37,41,43,47` (`Lectura 4`, `Cuarta lectura: ...`, `Las tres primeras lecturas`, `La lectura litúrgica`, `esta cuarta lectura`, `esta lectura`)
  - `sections/08-comparison.tex:1,2,4,6,15` (`cuatro lecturas`, `Lecturas 1 y 4`, `Lectura 2`, `Lectura 3`, `ninguna lectura`)
  - `sections/21-homily-note.tex:7` (`la primera lectura patrística`)
- **Issue:** In U.S. Hispanic Catholic usage (`src/sources/inventories/liturgical-terms-es-us-v1.toml`), *Primera lectura* and *Segunda lectura* are the standard liturgical names for the Mass's biblical readings. Naming the study's interpretive lanes `Primera lectura` through `Cuarta lectura`, `Lectura 1–4`, and `esta lectura` directly violates `guidance/editorial.md` and `guidance/liturgy/propers-three-documents.md` ("never 'reading' for one of a study's interpretations, which collides with the Mass's own readings").
- **Concrete fix:** Replace `Primera/Segunda/Tercera/Cuarta lectura`, `Lectura 1–4`, `cuatro lecturas`, and `esta lectura` across all lane headings, running heads, comparison-table headers, body prose, and `21-homily-note.tex:7` with `Primera/Segunda/Tercera/Cuarta interpretación` (or `Interpretación 1–4`, `cuatro interpretaciones`, `esta interpretación`, `esta perspectiva`).
- **Plain Spanish rewrite (example 1 — `sections/04-lane-hidden-presence.tex:1–2` and `08-comparison.tex:1–4`):**
  > `\runninghead{Interpretación 1: La presencia oculta y la humildad}`
  > `\properlane{hidden-presence}{Primera interpretación: La presencia oculta del Señor y la humildad de la voz}`
  >
  > `\runninghead{Comparación de las cuatro interpretaciones}`
  > `\section{Síntesis comparativa de las cuatro interpretaciones}`
  > Las cuatro interpretaciones precedentes no compiten entre sí como hipótesis incompatibles, sino que iluminan aspectos distintos y complementarios del mismo formulario de 1962.

### B3. Forbidden *vosotros* Pronoun (`os salvará`) Inside an Author's `own-rendering` Quotation (`main.tex` & `synthesis.tex`)
- **Files & lines:**
  - `sections/05-lane-joy-under-trial.tex:29` (`jeronimo-in-is-10-35-4`)
  - `sections/14-concise-commentary.tex:74` (`jeronimo-in-is-10-35-4`)
- **Issue:** Inside the author's own Spanish rendering from Latin (`traducción propia del latín`) of St. Jerome, *In Isaiam* X, cap. 35, the text prints:
  `«Él mismo vendrá y os salvará», a quienes se dice «No teman»; o bien «nos salvará»...`
  Unlike verbatim Torres Amat citations, an `own-rendering` MUST follow U.S. Hispanic *ustedes* Spanish (`guidance/liturgy/postconciliar-propers.md` § *Published text in Spanish (es-US)*; `workflows/fragments/proper-study/review-es.md`). Here `os salvará` also clashes ungrammatically with `«No teman»` four words later. (`check-content-preflight --check spanish-verb-forms` missed this because it excludes `spanishwitness` blocks.)
- **Concrete fix & plain Spanish rewrite (`05-lane-joy-under-trial.tex:29` & `14-concise-commentary.tex:74`):**
  > «Él mismo vendrá y **los salvará**», a quienes se dice «No teman»; o bien «nos salvará», para que los apóstoles digan que tienen la salvación en común con los creyentes.

### B4. Internal Repository, Pipeline, File-Path, Macro-Name, and Raw-OCR Line-Number Leaks in Reader-Facing Prose (All Studies)
- **Files & lines:**
  - `sections/02-appointed-text.tex:6` (`Puesto que el archivo de fuentes no dispone de ningún misal manual...`)
  - `sections/02-appointed-text.tex:139` (`el facsímil íntegro del Caeremoniale Episcoporum de 1948 permanece como testigo remoto no inspeccionado localmente`)
  - `sections/06-lane-ordered-joy.tex:46` (`expuesto aquí analíticamente a partir de la edición inglesa de O'Sullivan, única disponible localmente en el archivo de fuentes`)
  - `sections/07-lane-stational-vigil.tex:10,37` (`por disponerse localmente solo de su traducción inglesa de 1924`; `por existir localmente solo su edición inglesa`)
  - `sections/09-scope.tex:6–7,9–10` (`el archivo de fuentes`; `(\latin{spanishwitness})`; `\texttt{src/sources/works/}`; `\texttt{research/renderings.toml}`; `verificado directamente en las líneas 18643--18842 del texto rastreado`; `Límites de archivo en entorno sin conexión`; `permanece remoto sin inspeccionar`; `dos obras patrísticas remotas no inspeccionadas localmente`; `\texttt{research/chronology.toml}`)
  - `sections/10-references.tex:22` (`consultado analíticamente en las líneas 18643--18842`)
  - `sections/13-concise-themes.tex:29` (`al no existir en el repositorio ningún misal manual de 1962 en español en dominio público`)
  - `sections/15-concise-apparatus.tex:4,22` (`al no existir en el repositorio`; `Todos los bloques \latin{spanishwitness}`; `\texttt{research/renderings.toml}`; `(líneas 18643--18842 verificadas)`; `por existir localmente únicamente en traducción inglesa`; `permanece remoto`; `líneas 18643--18842, consultado analíticamente`)
- **Issue:** Reader-facing prose, scope appendices, and bibliographies expose internal repository paths (`src/sources/works/`, `research/renderings.toml`, `research/chronology.toml`), LaTeX environment names (`spanishwitness`), raw OCR line ranges (`líneas 18643--18842`), and internal tooling jargon (`el repositorio`, `archivo de fuentes`, `texto rastreado`, `testigo remoto`, `entorno sin conexión`, `localmente`). This directly violates `guidance/editorial.md` ("Never expose internal filenames, repository paths, macros, OCR line numbers, or workflow infrastructure in reader-facing prose").
- **Concrete fix:** Keep OCR line numbers (`18643–18842`) and repo paths strictly inside `research/scope.md` and `research/source-bindings.toml`. In reader-facing sections, cite published book loci (e.g., Schuster, vol. 1, pp. 325–329) and state edition/source bounds in natural published-book Spanish.
- **Plain Spanish rewrite (example 2 — `sections/02-appointed-text.tex:139` and `sections/09-scope.tex:7`):**
  > `02-appointed-text.tex:139`: No se formula aquí ninguna afirmación rubricística sobre el ornato de flores en el altar, pues el \work{Codex rubricarum} no trata ese punto y en este estudio no se ha consultado la edición completa del \work{Caeremoniale Episcoporum} de 1948.
  >
  > `09-scope.tex:7`: Todas las citas patrísticas y escolásticas en bloque son traducciones propias directas desde las ediciones latinas o griegas verificadas, sin recurrir a traducciones intermedias desde el inglés. Las obras de san Roberto Belarmino (\work{Explanatio in Psalmos}, trad. inglesa de J. O'Sullivan), el beato Ildefonso Schuster (\work{The Sacramentary}, vol. 1, pp. 325--329, Londres: Burns Oates \& Washbourne, 1924) y Dom Prosper Guéranger (\work{The Liturgical Year}, vol. 1, pp. 206--215, Dublín: Duffy, 1870) se consultaron únicamente en traducción inglesa; por rigor filológico, su pensamiento se expone de forma analítica en prosa española sin ofrecer citas traducidas desde el inglés.

### B5. Missing Major Sections in `main.pdf` Table of Contents (`sections/09-scope.tex:2` & `sections/10-references.tex:2`)
- **Files & lines:** `sections/09-scope.tex:2`, `sections/10-references.tex:2`
- **Issue:** Both terminal sections use starred headings (`\section*{Apéndice: Alcance y salvedades}` and `\section*{Referencias}`) without `\addcontentsline`. Verified in `main.pdf` p. 1 (`Índice`): neither the Scope Appendix (p. 30) nor References (p. 31) appears in the Table of Contents or PDF outline, violating `guidance/editorial.md` ("Keep that appendix concise and linked from the contents").
- **Concrete fix:** Change `\section*{Apéndice: Alcance y salvedades}` to `\section{Apéndice: Alcance y salvedades}` and `\section*{Referencias}` to `\section{Referencias}`. Because `src/common/propers-format.tex:12` sets `\setcounter{secnumdepth}{0}`, unstarred `\section{...}` stays visually unnumbered while populating both the TOC and PDF bookmarks, and `tools/check-content-preflight:494–495` explicitly accepts `\\section\*?\{Referencias\}`.

### B6. Running Heads Bleed Onto Preceding Pages in Both `main.pdf` (p. 23) and `synthesis.pdf` (p. 9)
- **Files & lines:**
  - `sections/07-lane-stational-vigil.tex:1` (causes `main.pdf` **p. 23**, which contains the closing paragraphs and four-senses list of *Tercera lectura* / `06-lane-ordered-joy.tex`, to display the wrong running head **`Lectura 4: La estación de San Pedro y las Témporas`** before Lane 4 starts at the top of p. 24).
  - `sections/15-concise-apparatus.tex:1` (causes `synthesis.pdf` **p. 9**, which is wholly `14-concise-commentary.tex` / *Cuestiones interpretativas cruzadas*, to display the wrong running head **`Alcance y referencias`** before the apparatus starts at the top of p. 10).
- **Root cause:** `src/common/propers-format.tex:52` defines `\runninghead{#1}` with an immediate `\markright{#1}`. When `\runninghead` sits immediately before `\properlane`/`\section` *without* a preceding `\clearpage`, TeX emits the mark on the bottom of the prior page before breaking to the next page for the heading.
- **Concrete fix:** Insert `\clearpage` before `\runninghead{...}` at the top of `sections/07-lane-stational-vigil.tex` (and check all other `\section`/`\properlane` boundaries in `main.tex` after recompiling) and at the top of `sections/15-concise-apparatus.tex`. After recompiling, re-verify every page's running head in `main.pdf` and `synthesis.pdf` and confirm `synthesis.pdf` stays within 10–12 pp. with zero rights-only orphan final page (see also P7).

### B7. Displaced Apparatus on Physical Page 4 of `synthesis.pdf` (`sections/13-concise-themes.tex:29`)
- **File & lines:** `sections/13-concise-themes.tex:29`
- **Issue:** Page 4 (*El movimiento de la Misa: alegría mandada y humildad vigilante*) closes with a pure source-rights/edition-boundary paragraph (`Todos los pasajes bíblicos de la celebración se estudian sobre el latín verificado de 1962... al no existir en el repositorio ningún misal manual de 1962 en español...`), duplicating `sections/15-concise-apparatus.tex:4`. This violates `guidance/liturgy/roman-1962-propers.md` ("This section contains only source-grounded claims and must earn its extent through real synthesis rather than repetition... or displaced apparatus; all other work-wide bounds, source limits, rights... only in the terminal apparatus").
- **Concrete fix:** Delete line 29 from `sections/13-concise-themes.tex`. Keep the complete standing Torres Amat notice (including the explicit negative clause "y no una traducción litúrgica oficial del Misal Romano de 1962", currently missing from `15-concise-apparatus.tex:4`) cleanly in `sections/15-concise-apparatus.tex:4` (and if Torres Amat is first referenced on p. 1 in `11-concise-inventory.tex`, keep a one-line footnote/parenthetical label there). Replace the removed lines on p. 4 with substantive synthesis of the Mass's progression only if needed to balance the 2-page spread of pp. 3–4 (`triptych:concise:themes:start`–`end`).

### B8. Formulaic Closing Roll Calls in All Four Interpretive Lanes (`04`–`07`) + Medieval Other-Mass Readings Named Inside Lane 2 (`05-lane-joy-under-trial.tex:32`)
- **Files & lines:**
  - `sections/04-lane-hidden-presence.tex:60–62`
  - `sections/05-lane-joy-under-trial.tex:32,34–36`
  - `sections/06-lane-ordered-joy.tex:48–50`
  - `sections/07-lane-stational-vigil.tex:41–43`
- **Issue:**
  1. All four interpretive lanes end with an identical formulaic subsection `\subsection{Aporte conjunto del formulario y alcances de esta lectura}` whose opening paragraph performs a bolded element-by-element roll call (`El \textbf{Introito} y la \textbf{Epístola}... La \textbf{Colecta}... El \textbf{Gradual} y el \textbf{Aleluya}... El \textbf{Evangelio}... El \textbf{Ofertorio}... la \textbf{Secreta}... la \textbf{Comunión}... y la \textbf{Poscomunión}...`) asserting whole-formulary coherence (`todos los elementos del Propio convergen sin forzamientos`, `adquiere una coherencia recia`, `funcionan como una liturgia de paso`). This directly violates `guidance/liturgy/propers-three-documents.md` ("Do not open or close an interpretation by declaring that every element takes its place in one movement, and do not certify coverage with a closing roll call that gives each text a part").
  2. In addition, `sections/05-lane-joy-under-trial.tex:32` includes: `aunque debe mantenerse siempre la cautela metodológica de no extender sus comentarios de 1 Cor 4 y Mt 11 a las lecturas propias de 1962.` This violates BOTH `propers-three-documents.md` ("The readings [interpretations], the concise study and the homily do not mention his other Gospel, his other chants or the Mass they belonged to") AND `editorial.md` (no process/methodological-caution narration in body prose).
- **Concrete fix:** Remove the four formulaic bolded roll-call paragraphs (weaving any substantive insight about minor elements organically into each lane's analytical body and retaining only the genuine "alcances y límites" critical evaluation). Delete the `cautela metodológica` / `1 Cor 4` / `Mt 11` clause from `05-lane-joy-under-trial.tex:32` (that partial-match boundary belongs solely in `research/scope.md` and one concise sentence of `09-scope.tex:8`).

### B9. Unexpanded Abbreviations on First Use Across All Three Independent Editions
- **Files & lines:**
  - `main.tex`: `RGMR` (`02-appointed-text.tex:25`), `RG` (`02-appointed-text.tex:34`), `AAS` (`02-appointed-text.tex:134`), `FSSP` (`02-appointed-text.tex:134`), `PL` (`03-detailed-commentary.tex:64`) — none expanded before `10-references.tex` (and `RG` / `RGMR` are never expanded at all in `main.tex`!).
  - `synthesis.tex`: `RG` (`13-concise-themes.tex:5`), `AAS` (`13-concise-themes.tex:5`), `RGMR` (`13-concise-themes.tex:15`), `PL` (`14-concise-commentary.tex:83`), `PG` (`15-concise-apparatus.tex:14`) — NEVER expanded anywhere in the concise edition.
  - `homily.tex`: `AAS`, `RG` (`21-homily-note.tex:14`), `PL` (`21-homily-note.tex:16`), `PG` (`21-homily-note.tex:18`) — NEVER expanded anywhere in the homily edition.
- **Issue:** Violates `guidance/editorial.md` (every unfamiliar abbreviation must be expanded on first use within each independent publication).
- **Concrete fix:** Expand each abbreviation on first use inside EACH edition: *Rubricae generales* (`RG`), *Rubricae generales Missalis Romani* (`RGMR`), *Acta Apostolicae Sedis* (`AAS`), Fraternidad Sacerdotal de San Pedro (`FSSP`), *Patrologia Latina* (`PL`), and *Patrologia Graeca* (`PG`).

### B10. Parish Homily: Lifestyle Inventory (`20-homily.tex:17`) + Scripture Attribution Mismatch & Silent Clause Omission (`20-homily.tex:11`, `21-homily-note.tex:8`)
- **Files & lines:** `sections/20-homily.tex:11,17`, `sections/21-homily-note.tex:8` (and parallel unattributed guillemet Scripture lines in `sections/13-concise-themes.tex:19,21`)
- **Issue:**
  1. **Lifestyle inventory (`20-homily.tex:17`):** `cuando el cansancio del año, la preocupación por la familia, la salud, el trabajo o las heridas que todavía duelen no desaparecen solo porque se enciendan luces en las calles` is a textbook relatable lifestyle inventory ("family, health, work, street lights in December"), explicitly prohibited by `guidance/editorial.md` and `guidance/liturgy/propers-three-documents.md` ("no relatable inventory of the listeners' lives").
  2. **Silent clause omission inside guillemets (`20-homily.tex:11`):** Quotes Jn 1, 26-27 continuously inside `«...»` as `«Yo bautizo con agua; pero en medio de ustedes ha estado uno a quien no conocen. Él es el que viene detrás de mí, a quien yo no soy digno de desatar la correa de su sandalia»`, silently dropping `qui ante me factus est` (*que ha sido antepuesto a mí* / *que existía antes que yo*) without an ellipsis or paraphrase break.
  3. **Inaccurate Scripture attribution (`21-homily-note.tex:8`):** States `Las referencias escriturísticas remiten al texto latino verificado de 1962 y al texto bíblico de estudio en dominio público de Félix Torres Amat (1883--1884)`. In reality, none of the spoken *ustedes* Scripture lines inside `«...»` in `20-homily.tex` (nor `13-concise-themes.tex:19,21`) come from Torres Amat (which uses archaic *vosotros* Spanish); they are the author's own renderings from the 1962 Latin (clean of copyrighted Mexican *Leccionario* phrasing, which is good, but unlabelled and misattributed to Torres Amat!).
- **Concrete fix:**
  1. Replace the lifestyle inventory in `20-homily.tex:17` with Paul's and Chrysostom's concrete biblical/theological argument (plain Spanish rewrite below).
  2. In `20-homily.tex:11`, either include the omitted clause (`que existía antes que yo` / `que me ha precedido`) or break the quote into indirect preaching prose.
  3. In `21-homily-note.tex:8`, state transparently that the spoken *ustedes* scriptural citations in the homily are the homily's own pastoral renderings from the verified 1962 Latin (not Torres Amat and not the copyrighted Mexican *Leccionario*), while Torres Amat (1883–1884) serves as the public-domain reference study text; and in `13-concise-themes.tex:19,21`, either paraphrase Jn 1, 19-26 in analytical prose without verbatim guillemets or register/label any `own-rendering` quotes consistently with `research/renderings.toml`.
- **Plain Spanish rewrite (example 3 — `sections/20-homily.tex:17`):**
  > Ahora podemos volver a la Epístola a los Filipenses y escucharla con oídos nuevos. San Pablo no escribe «alégrense siempre en el Señor» desde un palacio ni desde el desahogo; escribe encadenado, en medio de la oposición y la prueba, a una comunidad que también conoce la aflicción. Hace siglos, san Juan Crisóstomo se planteaba la objeción que nace casi instintivamente al oír este mandato en medio del dolor humano: ¿cómo puede mandar Pablo «alégrense siempre», si Cristo mismo dijo «bienaventurados los que lloran»?

---

## Polish / Non-Blocking Suggestions

1. **P1 — Stale/mismatched rendering keys in `research/source-bindings.toml` (Audit-record hygiene, recommended in the same repair pass):** Twelve rendering keys referenced inside `context = "..."` strings in `research/source-bindings.toml` do not match the actual keys in `research/renderings.toml`:
   - Line 393: `gregorio-hom-7-1-humildad`, `gregorio-hom-7-2-voz-verbo`, `gregorio-hom-7-3-correa-misterio`, `gregorio-hom-7-4-custodia` (actual keys: `gregorio-hom-7-1-elias`, `gregorio-hom-7-2-voz-camino`, `gregorio-hom-7-3-correa`, `gregorio-hom-7-4-humildad`).
   - Line 429: `crisostomo-hom-flp-14-gozo`, `crisostomo-hom-flp-14-mansedumbre`, `crisostomo-hom-flp-14-paz` (actual keys: `crisostomo-hom-flp-14-1-gozo`, `crisostomo-hom-flp-14-1-2-paz`).
   - Line 472: `tomas-super-flp-4-gozo-modestia`, `tomas-super-flp-4-cercania-paz` (actual keys: `tomas-super-flp-4-1-gozo`, `tomas-super-flp-4-1-oracion-paz`).
   - Line 489: `tomas-super-jn-1-26-en-medio` (actual key: `tomas-super-jn-1-13-en-medio`).
   - Line 506: `tomas-super-is-35-4` (actual key: `tomas-super-is-35-3-6`).
   - Line 564: `lapide-in-jn-1-22` (Cornelio a Lápide is cited analytically without a `spanishwitness` block; remove the nonexistent rendering-key claim).
2. **P2 — Near-verbatim Credo overlap (`sections/13-concise-themes.tex:21`):** `confesando explícitamente al Verbo que por nuestra salvación bajó del cielo y se encarnó` echoes seven consecutive words (`por nuestra salvación bajó del cielo`) of the Spanish Nicene Creed in the *Misal Romano*. Reword in purely analytical prose (e.g., `confesando al Verbo eterno que descendió del cielo y asumió nuestra carne para salvarnos`) to stay well clear of copyrighted *Misal Romano* wording.
3. **P3 — En-dash typo (`sections/02-appointed-text.tex:140`):** `(\latin{RGMR} 507)-- y concluye` uses `--` (en-dash) instead of `—` (em-dash), printing `(RGMR 507)– y` in both PDF and web editions. Change to `(\latin{RGMR} 507)— y concluye`.
4. **P4 — Translation-register polish in two Augustine `spanishwitness` blocks:**
   - `sections/04-lane-hidden-presence.tex:39` (`agustin-trat-jn-4-9-bautismo`): `De ahí debe ver su santidad` translates Augustine's congregational honorific *Sanctitas vestra*, which in modern Spanish sounds ambiguously like "His Holiness (the Pope)"; gloss or render as `su santa asamblea [Sanctitas vestra]` (and modernize archaic enclitic `Respondióles` to `Les respondió`).
   - `sections/04-lane-hidden-presence.tex:45` (`agustin-enarr-sal-79-2-3`): `Nam infirmus eras` is rendered `Porque parecías débil` (anticipating `videbaris` in the next clause); `Porque eras débil` / `Porque te hiciste débil` tracks the Latin contrast more sharply.
5. **P5 — Homily read-aloud diction polish (`sections/20-homily.tex`):**
   - Line 1: `Al entrar hoy en la Iglesia` — lowercase `en la iglesia` when referring to the parish church building upon entering.
   - Line 13: `cuando el corazón se tranca con lo que san Gregorio llamaba los cerrojos de los vicios` — `se tranca` is a colloquial regionalism slightly jarring beside `los cerrojos de los vicios`; `se cierra` or `queda cerrado con llave` keeps the dignified parish register consistent.
   - Lines 9, 13, 21: Three congregation-directive openers (`Fíjense`, `Escuchen bien`, `Miren además`) are natural in Hispanic preaching, though trimming one reduces repetition (`guidance/editorial.md` caution against leaning on "notice/listen" cues).
6. **P6 — Repeated house-style metaphors:** Trim overuse of `arquitectura`/`arquitectónico` (`01-opening.tex:1,2,10`; `03-detailed-commentary.tex:26`; `04-lane-hidden-presence.tex:64`; `06-lane-ordered-joy.tex:6,46`; `08-comparison.tex:15`), `matriz` (`04-lane-hidden-presence.tex:64`; `07-lane-stational-vigil.tex:12`; `08-comparison.tex:15`; `14-concise-commentary.tex:83`), `horizonte` (`13-concise-themes.tex:27`; `14-concise-commentary.tex:83`), and `nudo(s)` (`03-detailed-commentary.tex:38,40`; `08-comparison.tex:6`; `14-concise-commentary.tex:5,37`).
7. **P7 — Tight 2-line spill on `synthesis.pdf` p. 11 & standing Torres Amat notice in `15-concise-apparatus.tex:4`:** Page 11 currently holds only the final 2-line bullet of `Referencias` (`Testigos medievales acotados...`) plus the revision stamp and rights notice. When adding `\clearpage` before `15-concise-apparatus.tex` (B6) and restoring the negative clause of the Torres Amat standing notice in `15-concise-apparatus.tex:4` ("y no una traducción litúrgica oficial del Misal Romano de 1962"), rebalance `14-concise-commentary.tex` / `15-concise-apparatus.tex` slightly so the final page of `synthesis.pdf` carries a full, comfortable share of apparatus content within the 10–12 pp. target.
8. **P8 — Medieval lectionary history boundary in `sections/03-detailed-commentary.tex:14,46`:** Unlike `05-lane-joy-under-trial.tex:32` (blocking B8), briefly noting the historical lectionary swap of `Jn 1, 19-28` and `Mt 11, 2-10` in the expansive study's detailed commentary (`03-detailed-commentary.tex:46`) falls inside the expansive study's lectionary-history allowance (`propers-three-documents.md`), so it is non-blocking; still, trimming `1 Cor 4` (`03-detailed-commentary.tex:14`) keeps the focus strictly on this formulary's own texts.
9. **P9 — Provenance stamp (`generation-metadata.tex`):** `\AIGenerationProvenance{unknown}{unknown}{unknown}{unknown}{unknown}{unknown}` passes `tools/check-generation-metadata`, but causes `tools/check-content-preflight --check section-references` to report `not in scope: the leaf does not state proper-study v21 or later`. Confirm the release pipeline stamps final provenance metadata before publication.

---

## Verification Summary

### 1. Native U.S. Hispanic Catholic Spanish (`es-US`) Across All 3 Editions
- **Register & grammar:** Natural, dignified, idiomatic U.S. Hispanic Catholic Spanish across all 17 TeX files; consistent *ustedes* in authorial prose and homily, with ONE blocking *vosotros* slip (`os salvará`) inside `own-rendering` `jeronimo-in-is-10-35-4` (B3). All other *vosotros* forms (`02-appointed-text.tex:18,44,82,118`) appear strictly inside verbatim Torres Amat public-domain blocks.
- **Terminology & punctuation:** Proper guillemets `«...»` with nested `“...”`, proper Spanish biblical citations (`Flp 4, 4-7`, `Jn 1, 19-28`, `Is 35, 4`), dual Vulgate/Hebrew psalm numbering (`Sal 79 [80]`, `Sal 84 [85]`) with system declared in all three editions, standard Spanish liturgical terms (`Introito`, `Colecta`, `Epístola`, `Gradual`, `Aleluya`, `Evangelio`, `Ofertorio`, `Secreta`, `Comunión`, `Poscomunión`, `Témporas`), ZERO false friends (`realizar`, `eventualmente`, `asistir`, `aplicar`, `soportar`, `actualmente`) and ZERO English calques/word-order translationese. Major Spanish terminology blocker is the `lectura` lane/reading collision (B2); minor stylistic issues noted in P3–P6.
- **Homily read-aloud evaluation (`sections/20-homily.tex`):** Verified **1,653 spoken words** (matching `21-homily-note.tex:6`, within the 1,300–1,700 word target; ~11–12 min read aloud). Strong preaching flow, clear single pastoral arc (Gregory + Augustine on hidden presence/humility → Chrysostom on joy under trial → Is 35, 4 & Postcommunion toward Ember Week), zero manufactured clerical persona, zero newly composed vocal prayers, zero stage/lectern directions, zero copyrighted Mexican *Leccionario* or *Misal Romano* wording. Requires fixing the lifestyle inventory in line 17, the silent clause omission in line 11, and the attribution wording in `21-homily-note.tex:8` (B10), plus minor diction polish (P5).

### 2. 1962 Liturgical, Doctrinal & Historical Accuracy
- **1962 *Missale Romanum* collation:** All ten propers in `sections/02-appointed-text.tex` verified word-for-word against `src/sources/calendars/roman-1962/propers.yaml` (lines 955–1073) and `propers/verified.md`, including marginal unit numbers (`unidades 21–30`), Introit `enim`, Gradual inverted psalm order, Alleluia `ut salvos facias nos`, Offertory `Sal 84, 2-3a` stopping before `operuisti`, Communion vocative `pusillanimes` vs. Pustet 1862 `pusillanimis` and `noster`/`nos` omission of `ultionem adducet retributionis`, and the three composed orations (`Aurem tuam`, `Devotionis nostrae`, `Imploramus, Domine`). All three orations are expounded faithfully in descriptive Spanish prose without inventing Spanish vocal-prayer translations.
- **Rubrics for Sunday 13 December 2026:** Verified accurately under the 1960 *Codex rubricarum* (`RG` 11 a, 15, 91, 95, 109, 111 a, 128 a, 131, 137; `RGMR` 299, 431–432, 475–476, 480–481, 494 b, 500–501, 507, 509–510) and 1958 *Instructio de musica sacra* (nn. 81 a, 83 b): I class Sunday, *Statio ad S. Petrum*, St. Lucy (III class) impeded and omitted without commemoration or transfer, rose vestments permitted (violet default), dalmatic/tunicella in solemn Mass (explicitly noting 1960 abolition of folded chasubles), organ/harmonium solo permitted, NO unverified altar-flower rubric asserted, no *Gloria*, Sunday *Alleluia*/*Credo*/Trinity Preface/`Ite, missa est`/Last Gospel, ferial resumption on Dec 14, 15, 17 alternating with Winter Ember Days on Dec 16, 18, 19.
- **Patristic, scholastic & historical accuracy:**
  - St. Jerome's *In Isaiam* locus (`lib. X, cap. 35`, PL 24, cols. 387–390) verified directly against `pl-24-1865-djvu.txt` lines 26470–26615: Isaiah 35 indeed closes Book X (`LIBER UNDECIMUS` begins at line 26595; line 26491's running header `LIB. XI` is Migne's printer typo).
  - Bl. Ildefonso Schuster's *The Sacramentary* verified directly in `src/sources/works/ildefonso-schuster/.../source.txt` lines **18643–18842** (*The Third Sunday of Advent*, vol. 1, pp. 325–329); kept analytical without English-mediated block quotation.
  - Amalarius of Metz (*Liber officialis* III, 40) properly restricted to the antiquity of omitting the *Gloria* in Advent, with explicit disclosure of the **838 Synod of Quierzy** censure (`07-lane-stational-vigil.tex:37`, `09-scope.tex:8`, `10-references.tex:24`).
  - Medieval partial-match commentators (Durandus, Rupert of Deutz, Sicard) restricted to shared elements (with the lone lane-leakage violation flagged in B8).
  - Zero secondhand citation of unheld remote works (Chrysostom *Hom. in Ioannem* 16–17, Cyril of Alexandria *In Ioannem* I, 1948 *Caeremoniale Episcoporum* facsimile).

### 3. Rights, Quotations & Spot-Checked Witnesses
Thirteen `spanishwitness` blocks (5 Torres Amat `scripture-study-text` + 8 Latin/Greek `own-rendering` blocks) were spot-checked directly against underlying files in `src/sources/works/` (extracts archived in `.scratch/phase2/review-tlm-03/spotcheck-batch{1,2,3}.txt`):

| Rendering key | Witness & language | File checked in `src/sources/works/` | Result |
|---|---|---|---|
| `ta-flp-4-4-6` / `ta-flp-4-4-7` | Torres Amat (1883–84), Spanish | `emendatio-tsv` (Phil 4:4–7) | Exact character-for-character match |
| `ta-sal-79-2-3` | Torres Amat (1883–84), Spanish | `emendatio-tsv` (Ps 79:2–3) | Exact character-for-character match |
| `ta-sal-84-2` / `ta-sal-84-2-3` | Torres Amat (1883–84), Spanish | `emendatio-tsv` (Ps 84:2–3) | Exact character-for-character match |
| `ta-jn-1-19-28` | Torres Amat (1883–84), Spanish | `emendatio-tsv` (Jn 1:19–28) | Exact character-for-character match |
| `ta-is-35-4` | Torres Amat (1883–84), Spanish | `emendatio-tsv` (Is 35:4) | Exact character-for-character match |
| `gregorio-hom-7-1-elias`..`4-humildad` | Gregory the Great, *Hom. in Ev.* I.7 (Latin) | Latin Wikisource + Migne PL 76 | Faithful direct Latin rendering; **missing CC BY-SA 3.0 attribution** (B1) |
| `agustin-trat-jn-4-9-bautismo` & `5-7-potestad` | Augustine, *Tract. in Io.* IV.9, V.7 (Latin) | Sophia Scriptura PL 35 | Faithful direct Latin rendering; **missing CC BY-SA 4.0 attribution** (B1); `su santidad` polish (P4) |
| `agustin-enarr-sal-79-2-3` & `84-5-16` | Augustine, *Enarr. in Ps.* 79.2–3, 84.5/16 (Latin) | PL 36 & PL 37 | Faithful direct Latin rendering; minor `parecías débil` polish (P4) |
| `crisostomo-hom-flp-14-1-gozo` & `1-2-paz` | John Chrysostom, *In Phil.* hom. 14 (Greek) | Migne PG 62 | Faithful direct Greek rendering (zero English mediation) |
| `jeronimo-in-is-10-35-4` | Jerome, *In Isaiam* X, cap. 35 (Latin) | Migne PL 24, col. 389 | Faithful direct Latin rendering EXCEPT forbidden `os salvará` (B3) |
| `tomas-super-flp-4-1-*`, `jn-1-13`, `is-35-3-6` | Aquinas, *Super Phil.*, *Super Io.*, *Super Is.* (Latin) | Dessain 1857 / Bettinelli 1745 / Parma 1863 | Faithful direct Latin rendering |
| `buenaventura-in-jn-1-52-56` | Bonaventure, *In Io.* I, nn. 52, 56 (Latin) | Quaracchi 1893, t. 6, p. 258 | Faithful direct Latin rendering |
| `leon-serm-12-4-ayuno` & `casiodoro-exp-sal-84` | Leo the Great *Serm.* 12.4; Cassiodorus *In Ps. 84* (Latin) | PL 54 / Corpus Corporum | Faithful direct Latin rendering |

### 4. Mechanical Gates, Web Editions & Print PDF Inspection
- **Mechanical checks (all exited 0):**
  - `tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/03-third-sunday-of-advent` → PASS (`1 eligible`; `web-edition.toml` has `reviewed = "2026-12-13"`, no invalid empty `inspected = ""`).
  - `tools/check-proper-identity --document liturgy/roman-rite/1962/es-us/propers/temporal/03-third-sunday-of-advent` → PASS.
  - `tools/check-generation-metadata` → PASS (with `unknown` provenance noted in P9).
  - `tools/document-schema check` → PASS (1 document, 3 outputs, 0 errors).
  - `tools/check-proper-components --phase content` and `--phase artifacts` (verified against copies of compiled PDFs/aux/logs in `.scratch/phase2/review-tlm-03/build-root`) → PASS.
  - `tools/check-content-preflight` (whole-leaf + per-edition `research`, `synthesis`, `homily`) → PASS across all active checks (`bindings-valid`: 76 bindings; `quotation-sources`: 34 blocks across 25 renderings; `references-used`, `english-leakage`, `spanish-verb-forms`, `citation-format`, `house-voice`, `chronology-*`, `restricted-not-reproduced`, `unquoted-not-quoted`, `structural-meta-labels`, `relation-coverage`, `identifiers-resolve`).
- **Web editions converted & inspected** (in `.scratch/phase2/review-tlm-03/web/...`):
  - `03-third-sunday-of-advent.md` (120,036 chars), `03-third-sunday-of-advent-synthesis.md` (37,165 chars), `03-third-sunday-of-advent-homily.md` (13,801 chars).
  - Zero broken TeX macros, zero raw Markdown `*...*` or `---` leaks in `pdfsubject`/headers, zero raw `[sec:...]`/`[proper-...]` labels, zero stray English text outside the declared chronology-table notice, all 16 canonical anchors intact (`proper-introit`..`proper-postcommunion`, 4 `lane-*`, `sec:date-location`, `sec:date-location-evidence`), Spanish rights notice and revision timestamp present. (Carries forward the source-level en-dash typo `(RGMR 507)– y` from P3.)
- **Compiled PDFs inspected** (`.scratch/phase2/tlm-03/pdf/` via `pdfinfo`, `pdftotext -layout`, `.aux`, and `.log`):
  - **Page counts:** `main.pdf` = **33 pp.** (target 20–50 pp.); `synthesis.pdf` = **11 pp.** (target 10–12 pp.); `homily.pdf` = **4 pp.** (3 pp. spoken homily + p. 4 note/references/rights).
  - **Rights-only orphan pages:** **ZERO** across all three PDFs (`main.pdf` p. 33 holds 11 reference items + notice; `synthesis.pdf` p. 11 holds 1 reference bullet + notice [tight spill flagged in P7]; `homily.pdf` p. 4 holds the full note, references, and notice).
  - **LaTeX logs:** Zero overfull/underfull hbox, undefined-reference, or multiply-defined-label warnings across all three `.log` files.
  - **Concise study `interpretive-pagination-v1` boundaries (`synthesis.aux`):** `inventory` p. 1–1, `overview` (4 senses) p. 1–1, `chronology` p. 2–2, `themes` p. 3–4, `commentary` p. 5–9 (all boundaries conform; displaced apparatus on p. 4 flagged in B7).
  - **Print defects detected:** Missing `Apéndice: Alcance y salvedades` and `Referencias` in `main.pdf` TOC (B5); wrong running head on `main.pdf` p. 23 and `synthesis.pdf` p. 9 (B6).


---

## 2026-12-13 Remediation Record

All ten blocking findings (**B1–B10**) and all nine polish items (**P1–P9**) identified above were resolved on 2026-12-13 without altering the independent reviewer's original report above or stamping `inspected` in `web-edition.toml`:

- **B1 (CC BY-SA license attributions):** Added explicit Creative Commons Atribución-CompartirIgual 4.0 Internacional (`CC BY-SA 4.0`, Sophia Scriptura + source and license URLs) for St. Augustine's *In Iohannis Evangelium Tractatus* and Creative Commons Atribución-CompartirIgual 3.0 sin adaptar (`CC BY-SA 3.0`, Wikisource en latín, contributor Mizardellorsa + source and license URLs) for St. Gregory the Great's *Homiliae in Evangelia* VII across all three editions (`09-scope.tex`, `10-references.tex`, `15-concise-apparatus.tex`, `21-homily-note.tex`) and in `research/renderings.toml`.
- **B2 (`lectura` lane collision):** Replaced `Primera/Segunda/Tercera/Cuarta lectura`, `Lectura 1–4`, `esta lectura`, `cuatro lecturas`, and `primera lectura patrística` across `03`–`08`, `14`, and `21-homily-note.tex` with `Primera/Segunda/Tercera/Cuarta interpretación`, `Interpretación 1–4`, `esta interpretación`, `cuatro interpretaciones`, and `primera interpretación patrística`.
- **B3 (*vosotros* clitic inside `own-rendering`):** Corrected `os salvará` → `los salvará` inside `jeronimo-in-is-10-35-4` in both `sections/05-lane-joy-under-trial.tex` and `sections/14-concise-commentary.tex`.
- **B4 (Internal path, macro, OCR-line, and tooling-jargon leaks):** Scrubbed all internal repo paths, filenames, LaTeX environment names, OCR line ranges (`18643–18842`), and pipeline terms from reader-facing TeX (`02`, `06`, `07`, `09`, `10`, `13`, `15`), citing Bl. Schuster strictly by published pages (`vol. 1, pp. 325–329`) in reader-facing text while preserving OCR line verification in `research/scope.md` and `research/source-bindings.toml`.
- **B5 (Missing TOC entries in `main.pdf`):** Changed `\section*{Apéndice: Alcance y salvedades}` (`09-scope.tex`) and `\section*{Referencias}` (`10-references.tex`) to unstarred `\section{...}` so both appear in `main.pdf`'s `Índice` (p. 1) and PDF outline while remaining visually unnumbered.
- **B6 (Running-head bleed):** Inserted `\clearpage` before `\runninghead{...}` in `02`, `03`, `04`, `05`, `06`, `07`, `08`, `09`, `10`, and `15-concise-apparatus.tex`, and tightened lane running heads to single-line width; verified via `pdftotext -layout` across all 36 pages of `main.pdf` and all 11 pages of `synthesis.pdf` that zero running heads bleed onto preceding pages.
- **B7 (Displaced apparatus on `synthesis.pdf` p. 4):** Deleted the displaced source-rights paragraph from `13-concise-themes.tex`, replaced it with substantive liturgical synthesis of the Sunday-to-Ember-Week transition (preserving `triptych:concise:themes` across pp. 3–4), and ensured `15-concise-apparatus.tex` prints the complete standing Torres Amat notice (`y no como una traducción litúrgica oficial del Misal Romano de 1962`).
- **B8 (Formulaic closing roll calls & medieval other-Mass readings):** Removed all four bolded element-by-element roll-call paragraphs from `04`–`07` (replacing them with concise `Alcances y límites de esta interpretación` evaluations) and deleted the `cautela metodológica` / `1 Cor 4` / `Mt 11` clause from `05-lane-joy-under-trial.tex`.
- **B9 (Unexpanded abbreviations):** Expanded `RG` (*Rubricae generales*), `RGMR` (*Rubricae generales Missalis Romani*), `AAS` (*Acta Apostolicae Sedis*), `FSSP` (Fraternidad Sacerdotal de San Pedro), `PL` (*Patrologia Latina*), and `PG` (*Patrologia Graeca*) on first use inside each independent edition (`main`, `synthesis`, `homily`).
- **B10 (Homily lifestyle inventory, silent omission, and Scripture attribution):** Removed the relatable December lifestyle inventory in `20-homily.tex`, restored `el que me ha precedido` (`qui ante me factus est`) inside the Jn 1, 26–27 quotation, updated the exact spoken word count to **1,634 palabras** in `21-homily-note.tex`, transparently documented that spoken *ustedes* Scripture citations in the homily are pastoral renderings from the 1962 Latin while Torres Amat serves as the public-domain reference study Bible, and paraphrased Jn 1, 19–26 cleanly without unlabelled *ustedes* guillemets in `13-concise-themes.tex`.
- **P1–P9 (Polish):** Fixed all 12 stale rendering keys in `research/source-bindings.toml` and recomputed synchronized `binding_sha256` digests in `research/source-dispositions.toml` (P1); reworded the 7-word Credo overlap in `13-concise-themes.tex` (P2); fixed the en-dash typo at `02-appointed-text.tex:140` (P3); refined Augustine's *Sanctitas vestra* and *Nam infirmus eras* in `04-lane-hidden-presence.tex` (P4); polished homily diction (`en la iglesia`, `queda cerrado`, trimmed repeated directive cues) in `20-homily.tex` (P5); trimmed repeated `arquitectura`/`matriz`/`horizonte`/`nudo` metaphors (P6); rebalanced final pages so `main.pdf` = 36 pp., `synthesis.pdf` = 11 pp. (6 reference items + notice on p. 11), and `homily.pdf` = 4 pp. (zero trailing spill) (P7); trimmed `1 Cor 4` in `03-detailed-commentary.tex` (P8); and confirmed `generation-metadata.tex` matches `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent/generation-metadata.tex` verbatim (P9).
