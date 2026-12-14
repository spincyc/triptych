# Cold Review: Primer Domingo de Adviento (*Missale Romanum* de 1962, `es-US`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent/`
- **Editions reviewed:** Expansive Study (`main.tex`, `sections/01`–`09`), Concise Study (`synthesis.tex`, `sections/10`–`14`), Parish Homily (`homily.tex`, `sections/20`–`21`), manifests (`publication.toml`, `proper-components.toml`, `web-edition.toml`), research/quotation records (`research/renderings.toml`, `research/source-bindings.toml`, `propers/verified.md`), web Markdown outputs (all three editions), and compiled scratch PDFs (`main.pdf`, `synthesis.pdf`, `homily.pdf`).
- **Review date:** 2026-12-13
- **Reviewer stance:** Independent cold reviewer with zero authoring history on this leaf; the English counterpart's authored prose was not consulted.
- **Verdict:** **`REPAIR REQUIRED`**

---

## Executive Assessment

The leaf's foundational work is genuinely strong: the 1962 *Missale Romanum* Latin collation, rubrics (*I classis*, *Statio ad S. Mariam maiorem*, 29 November 2026 occurrence omitting St. Saturninus, violet vestments, no *Gloria*, Sunday *Alleluia* and *Credo* retained, Trinity Preface, *Ite, missa est*), dual Vulgate/Hebrew psalm numbering, Torres Amat public-domain study texts, and natural U.S. Hispanic Catholic Spanish (*ustedes*, zero *vosotros* outside verbatim Torres Amat witnesses, warm read-aloud homily cadence) all clear a high bar, and every automated check in `tools/tpt check-content-preflight` and `tools/tpt check-proper-components --phase content` passes.

However, cold inspection uncovered **seven blocking defects** across gates, rights/quotation integrity, reader-facing register, and print layout that must be repaired before release:

1. `web-edition.toml` fails `tools/check-web-edition`.
2. Three lines quote verbatim copyrighted USCCB–CEM *Misal Romano* Spanish Nicene Creed wording in guillemets inside a 1962 Latin-rite study.
3. One inline quotation translates an English-only witness (NPNF2-12 of St. Leo the Great) word-for-word into Spanish guillemets (plus two unattributed modern-Spanish Bible phrases in guillemets).
4. One `spanishwitness` block quotation (`ambrosio-lc-10-44`) silently omits a 15-word Latin sentence without `[...]` and alters `ergo` to `pero`.
5. The Sophia Scriptura CC BY-SA 4.0 license retained on the tracked CSEL 32/4 Ambrose artifact (`ambrosio-lc-10-42`) is omitted from `renderings.toml`, scope notices, and references.
6. Internal production/audit jargon (`testigos portadores` for `carrying_authors`, compliance self-narration), unexpanded abbreviations (`RG`, `RGMR`, `PL`, `PG`, `CSEL`, `AAS`), a non-Spanish borrowing (`Reprise`), and inconsistent English book titles (`The Sacramentary`, `The Liturgical Year`) appear in reader-facing prose.
7. Misplaced `\runninghead{...}` calls after `\section` / `\properlane` produce stale/wrong running heads on six PDF pages across `main.pdf` and `synthesis.pdf`.

---

## Blocking Findings

### B1. `web-edition.toml` fails `tools/check-web-edition`

- **Location:** `web-edition.toml`, line 7 (`inspected = ""`).
- **Issue:** Running `tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent` exits 1 with:
  > `web-edition error: liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent: the leaf must record all of inspected, inspected_by, inspection together`
  Under `guidance/web-editions.md` (§ Review), `inspected`, `inspected_by`, and `inspection` must either all be omitted (converter-verified only) or all three populated together (along with `[companions.synthesis]` and `[companions.homily]` if companions are inspected).
- **Concrete fix:** Either delete line 7 (`inspected = ""`) until a full web inspection is recorded, or populate all three fields (`inspected`, `inspected_by`, `inspection`) and companion inspection tables once repairs are verified, and confirm `tools/check-web-edition` exits 0.

### B2. Verbatim copyrighted USCCB–CEM *Misal Romano* Nicene Creed wording quoted in guillemets

- **Locations:**
  - `sections/03-detailed-commentary.tex`, line 175: `el \textit{Credo} confiesa en voz alta al Hijo que «bajó del cielo» y «de nuevo vendrá con gloria para juzgar a vivos y muertos».`
  - `sections/04-lane-eschatological.tex`, line 24: `el \textit{Credo} proclama explícitamente que Cristo «de nuevo vendrá con gloria para juzgar a vivos y muertos, y su reino no tendrá fin»`
  - `sections/05-lane-incarnational.tex`, line 27: `la profesión del \textit{Credo} («por nosotros los hombres y por nuestra salvación bajó del cielo, y por obra del Espíritu Santo se encarnó de María la Virgen y se hizo hombre»)`
- **Issue:** Those guillemetted Spanish clauses reproduce verbatim the copyrighted USCCB–CEM Spanish *Misal Romano, tercera edición* (© 2014) Nicene Creed without attribution or rights basis, violating `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` (*"The Spanish of the Misal Romano, tercera edición, for the dioceses of the United States is not published here on any surface"*) and `guidance/editorial.md` (§ Rights, quotation, and received prayer). Moreover, the 1962 *Missale Romanum* recites the *Credo* in Latin, not in the postconciliar Spanish translation.
- **Concrete fix:** Remove the verbatim Spanish Creed quotations in all three lines. Either cite the 1962 Latin Creed clauses with concise Spanish description (matching the treatment of the 1962 orations and Preface), or state the confessed articles in plain indirect Spanish prose without guillemets — e.g.:
  - `05-lane-incarnational.tex` l. 27: `la profesión del \textit{Credo}, que confiesa al Hijo descendido del cielo, encarnado de la Virgen María por obra del Espíritu Santo y hecho hombre`
  - `04-lane-eschatological.tex` l. 24: `el \textit{Credo} confiesa que Cristo volverá con gloria para juzgar a vivos y muertos y que su reino no tendrá fin`
  - `03-detailed-commentary.tex` l. 175: `el \textit{Credo} confiesa al Hijo descendido del cielo que volverá con gloria para juzgar a vivos y muertos`.

### B3. English-mediated Spanish quotation in guillemets from an English-only witness (plus two unattributed modern-Spanish Scripture quotations)

- **Locations:**
  - `sections/03-detailed-commentary.tex`, line 160: `san León Magno (\work{Sermón XVII}, 1), que exhorta a aprovechar el ayuno de diciembre y la limosna para que «del suelo de nuestro corazón brote el germen de la justicia y el fruto de la caridad»`
  - Secondary inline instances:
    - `sections/03-detailed-commentary.tex`, line 66: `«se ha manifestado la bondad y el amor de Dios nuestro Salvador» (Tt 3, 4)` (does not match Torres Amat's `ha manifestado su benignidad, y amor para con los hombres`; neither Titus nor John is bound in Torres Amat).
    - `sections/05-lane-incarnational.tex`, line 21: `«tanto amó Dios al mundo que entregó a su Hijo unigénito» (Jn 3, 16)` (does not match Torres Amat's `amó tanto Dios al mundo, que no paró hasta dar á su Hijo unigénito`).
    - `sections/03-detailed-commentary.tex` l. 18, `sections/04-lane-eschatological.tex` l. 19, `sections/13-concise-commentary.tex` l. 17: `«espinas y abrojos»` attributed to Bellarmine (whose tracked witness is English-only O'Sullivan: `“briers and thorns”`).
- **Issue:** In `src/sources/`, St. Leo's *Sermo* XVII, 1 (`passage.nicene-and-post-nicene-fathers.series-2-volume-12.new-york-1895.leo-sermo-17.1`) is held **only in English** (*"that from the ground of our heart also may spring the germ of righteousness and the fruit of love"*). Putting a word-for-word Spanish rendering of that English translation into guillemets violates `guidance/editorial.md` (§ Rights, quotation, and received prayer: *"Never render a translation: a rendering made from an English, French or other modern version is neither the author's words nor any published witness, and it is refused even where no translation into the publication's language exists"*) and contradicts `sections/08-scope.tex` line 18. Likewise, quoting unattributed modern-Spanish Bible wording for Tt 3, 4 and Jn 3, 16 risks reproducing copyrighted modern Spanish Scripture translations.
- **Concrete fix:**
  - In `03-detailed-commentary.tex` line 160, remove the guillemets and paraphrase in analytical prose (as `06-lane-conversion.tex` line 25 already does cleanly): `exhorta a unir el ayuno de diciembre y la limosna para que en la tierra del corazón germinen la justicia y la caridad`.
  - In `03-detailed-commentary.tex` line 66 and `05-lane-incarnational.tex` line 21, either paraphrase indirectly without guillemets or bind and quote Torres Amat / Vulgate explicitly.
  - Drop quotation marks around Bellarmine's `espinas y abrojos` in `03` l. 18, `04` l. 19, and `13` l. 17.

### B4. Silent 15-word omission and altered connective inside `spanishwitness` quotation `ambrosio-lc-10-44`

- **Locations:** `sections/03-detailed-commentary.tex`, line 109; `research/renderings.toml`, lines 140–147.
- **Issue:** The bound Latin witness (`passage.ambrose.expositio-evangelii-secundum-lucam.latin-migne-corpus-corporum-web-2026-07-25.luke-21-29`, Migne PL 15) reads:
  > *Duplicem igitur habet figuram **haec** ficulnea, vel cum dura mitescunt, vel cum peccata luxuriant. ... Fructum mihi ficulneae agricolae Evangelici (Luc. XIII, 9) cultura promittit, **desperare non debemus, si foliis ficulneae peccatores se tamquam fraudis veste texerunt, ut conscientiam velarent: ergo** folia suspecta sine fructu. Tales vestes paradisi exsules habent (Gen. III, 7).*
  The printed Spanish block quotation reads:
  > *«Doble figura tiene, por tanto, **aquí** la higuera... El cultivo del labrador evangélico me promete el fruto de la higuera; **pero** son sospechosas las hojas sin fruto. Tales vestiduras llevan los desterrados del paraíso.»*
  An entire 15-word clause (`desperare non debemus... ut conscientiam velarent:`) is silently deleted without `[...]`, and `ergo` ("por tanto") is changed to `pero` to conceal the seam. Additionally, the translation renders CSEL 32/4's `hic` (*aquí*) while `renderings.toml` binds PL 15's `haec` (*esta*).
- **Concrete fix:** Either restore the omitted clause verbatim from the Latin (`...me promete el fruto de la higuera; no debemos desesperar si los pecadores se cubrieron con hojas de higuera como vestidura de engaño para ocultar su conciencia: por tanto, son sospechosas las hojas sin fruto.`) or mark the cut explicitly (`...me promete el fruto de la higuera [...] por tanto, son sospechosas las hojas sin fruto.`), and align `esta higuera` (`haec`) vs. `aquí la higuera` (`hic`) with the witness bound in `research/renderings.toml`.

### B5. Missing CC BY-SA 4.0 attribution for Ambrose's Sophia Scriptura CSEL 32/4 artifact (`ambrosio-lc-10-42`)

- **Locations:** `research/renderings.toml` (lines 131–138), `sections/08-scope.tex` (line 18), `sections/09-references.tex` (line 7), `sections/14-concise-apparatus.tex` (lines 4, 11), `sections/21-homily-note.tex` (line 13).
- **Issue:** The tracked artifact `src/sources/works/ambrose/expositio-evangelii-secundum-lucam/editions/2026-sophia-scriptura-csel32-latin/artifacts/complete-normalized-de3e03d6/artifact.toml` declares `rights_status = "licensed"` and `license = "CC-BY-SA-4.0"` (*"the digitized Latin text delivered on Sophia Scriptura is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0), which Triptych retains on tracked Latin artifacts and passages"*). Whereas the leaf properly attributes Gregory's Wikisource CC BY-SA 3.0 transcription in all five places, it omits the Sophia Scriptura CC BY-SA 4.0 credit for `ambrosio-lc-10-42` (used as a block quotation in both the Expansive and Concise studies and cited in the Homily note).
- **Concrete fix:** Add `notes = "El texto latino digitalizado de CSEL 32/4 en Sophia Scriptura está bajo licencia CC BY-SA 4.0."` to `ambrosio-lc-10-42` in `research/renderings.toml`, and add concise Sophia Scriptura / CC BY-SA 4.0 attribution in `08-scope.tex` l. 18, `09-references.tex` l. 7, `14-concise-apparatus.tex` ll. 4 & 11, and `21-homily-note.tex` l. 13.

### B6. Internal production jargon, compliance self-narration, unexpanded abbreviations, and foreign/English leakage in reader-facing prose

- **Locations & concrete defects:**
  1. **Internal manifest calque `testigos portadores` (`carrying_authors`)** — `sections/04-lane-eschatological.tex` l. 4, `sections/05-lane-incarnational.tex` l. 4, `sections/06-lane-conversion.tex` l. 4 (`Sus testigos portadores son...`). Violates `guidance/editorial.md` (§ Use the reader's words: no `"witness"` as a term of art or production vocabulary) and `workflows/fragments/proper-study/review-es.md` (unnatural translationese). Also credits the entire lane thesis to a list of authors (`propers-three-documents.md` ll. 243–246).
     - *Plain Spanish rewrite (`04-lane-eschatological.tex` l. 4):* Replace `Sus testigos portadores son san Gregorio Magno... acompañados en puntos precisos del léxico y de la liturgia por Cornelio a Lápide y Guillermo Durando. Ninguno de estos Padres comentó las diez piezas como un libro cerrado, pero...` with: `San Gregorio Magno y san Cirilo de Alejandría exponen el Evangelio de san Lucas desde la venida gloriosa del Señor; san Beda el Venerable precisa, con san Agustín, la renovación del cielo y de la tierra; y san Juan Crisóstomo, san León Magno y san Roberto Belarmino —junto con observaciones léxicas y litúrgicas de Cornelio a Lápide y Guillermo Durando— urgen el despertar moral y el desprendimiento en la Epístola y los salmos.`
  2. **Front-loaded compliance/process self-narration** —
     - `sections/01-opening.tex` l. 31 (`Conviene advertir desde el comienzo un límite histórico importante. ... Al reunir sus voces en cada línea interpretativa, se atribuye a cada testigo únicamente la cláusula que él mismo comentó, y se muestra cómo la arquitectura de la Misa romana entrelaza esas doctrinas...`) front-loads methodological apparatus on page 2 and narrates editorial compliance (`editorial.md` § Reader-first structure, § State the finding, not the process that produced it).
     - `sections/01-opening.tex` l. 23 (`las páginas siguientes recorren primero los textos íntegros...`) narrates the book's own plan (`editorial.md` § Let the work disappear).
     - `sections/13-concise-commentary.tex` l. 5 (`En lugar de repetir la exposición pieza por pieza o aislar cada escuela en compartimentos estancos, las cinco preguntas siguientes cruzan el formulario completo...`) narrates the workflow's interleaving rule to the reader; delete this meta-paragraph and open directly with the first question.
  3. **Non-Spanish borrowing `Reprise` on Concise Study page 1** — `sections/10-concise-inventory.tex`, line 14: `Reprise de la confianza del Introito al presentar los dones del sacrificio sobre el altar.` (*Reprise* is French/English, not Spanish.)
     - *Plain Spanish rewrite:* `Retoma la confianza del Introito al presentar los dones del sacrificio sobre el altar.`
  4. **English book titles in Expansive Study body prose** — `sections/03-detailed-commentary.tex` ll. 24, 128, 152, 173; `sections/05-lane-incarnational.tex` ll. 8, 26; `sections/06-lane-conversion.tex` ll. 4, 12, 20, 24, 25 print `\work{The Sacramentary}` and `\work{The Liturgical Year}` in Spanish body sentences, whereas the Concise Study (`12-concise-themes.tex` ll. 21, 27; `13-concise-commentary.tex` ll. 79, 87) properly uses `\work{Liber Sacramentorum}` and `\work{El año litúrgico}` and notes the consulted English translation once in `Referencias`.
     - *Concrete fix:* Use `\work{Liber Sacramentorum}` and `\work{El año litúrgico}` throughout the Expansive Study body, and record the English edition once in `sections/09-references.tex` lines 14 & 20 (matching `14-concise-apparatus.tex` lines 18 & 24).
  5. **Unexpanded abbreviations in independent editions** (`editorial.md` l. 488) —
     - `RG` and `RGMR` appear without expansion in the Expansive Study (`03-detailed-commentary.tex` ll. 174, 176; `08-scope.tex` ll. 6, 8) and `RGMR` appears completely unexpanded in the Concise Study (`13-concise-commentary.tex` l. 99).
     - `PL`, `PG`, `CSEL`, and `AAS` are never expanded in `09-references.tex`, `14-concise-apparatus.tex`, or `21-homily-note.tex`.
     - *Concrete fix:* Expand *Rubricae generales* (`RG`) and *Rubricae generales Missalis Romani* (`RGMR`) at first use in both the Expansive Study and the Concise Study (or spell out in body prose, e.g., `rúbricas generales del Misal, n. 507`), and expand `PL` (*Patrologia Latina*), `PG` (*Patrologia Graeca*), `CSEL` (*Corpus Scriptorum Ecclesiasticorum Latinorum*), and `AAS` (*Acta Apostolicae Sedis*) on first use in each edition's references.

### B7. Misplaced `\runninghead{...}` after `\section` / `\properlane` produces wrong running heads in `main.pdf` and `synthesis.pdf`

- **Locations:** `sections/01-opening.tex` (ll. 1–2), `02-appointed-text.tex` (ll. 1–2), `03-detailed-commentary.tex` (ll. 1–2), `04-lane-eschatological.tex` (ll. 1–2), `05-lane-incarnational.tex` (ll. 1–2), `06-lane-conversion.tex` (ll. 1–2), `07-comparison.tex` (ll. 1–2), `08-scope.tex` (ll. 1–2), `12-concise-themes.tex` (ll. 2–3), `13-concise-commentary.tex` (ll. 2–3).
- **Issue:** In `src/common/propers-format.tex` (lines 52–63), `\sectionmark` consumes `\tptshortheadtext` set by `\runninghead{...}`. Placing `\runninghead{...}` *after* `\section{...}` or `\properlane{...}` causes `\sectionmark` to fire with the *previous* section's short title (or the full unshortened heading), resulting in visibly wrong running heads in the compiled PDFs:
  - `main.pdf` p. 20 (opens *Segunda interpretación*) prints **`Vigilancia escatológica`**;
  - `main.pdf` p. 23 (opens *Tercera interpretación*) prints **`Encarnación y fruto virginal`**;
  - `main.pdf` pp. 2 and 30 print the full unshortened headings instead of `El formulario` / `Alcance y testigos`;
  - `synthesis.pdf` p. 5 (opens *Cinco preguntas clave* after `\clearpage`) prints **`Unidad del formulario`**;
  - `synthesis.pdf` p. 3 prints the full unshortened title `Unidad y tensión del Primer Domingo de Adviento` instead of `Unidad del formulario`.
- **Concrete fix:** Move `\runninghead{...}` *above* `\section{...}` / `\properlane{...}` in every non-starred section file (matching `generated/scriptural-date-location-page.tex` lines 6–7), and recompile to verify every page's running head.

---

## Polish / Non-Blocking Suggestions

### P1. Precision on St. Augustine's conversion (*Confessions* VIII, 12, 29) in `sections/20-homily.tex`

- **Location:** `sections/20-homily.tex`, line 19; `sections/21-homily-note.tex`, line 12.
- **Suggestion:** Line 19 quotes Rm 13, 13–14a (`...sino revístanse del Señor Jesucristo`) and immediately adds `No necesitó leer más`, which leaves the impression that Augustine stopped at v. 14a; in fact (`Confesiones` VIII, 12, 29, as noted in `research/scope.md` l. 38), Augustine read through the end of v. 14 (`et carnis curam ne feceritis in desideriis`), which the 1962 Epistle omits. Reword cleanly: `leyó estas líneas de san Pablo hasta el final del versículo —dejando atrás las comilonas, la impureza y las envidias para revestirse del Señor Jesucristo y no fomentar los deseos de la carne— y no necesitó leer más.` Also, `«mañana, mañana»` (`cras et cras`) comes from `Confesiones` VIII, 12, 28 (one section earlier); either expand the reference in `21-homily-note.tex` l. 12 to `Confesiones VIII, 12, 28--29` (after binding VIII, 12, 28 if quoted) or drop the quotation marks around `mañana, mañana`.

### P2. Remove unmotivated defensive guardrail leaks (`no un terremoto` and Schuster-vs-Bernard disclaimers)

- **Locations:** `sections/03-detailed-commentary.tex` l. 90 (`una ráfaga de tormenta, no un terremoto`); `sections/06-lane-conversion.tex` l. 4 (`Aquí conviene precisar con rigor el aporte propio de cada autor: la lectura eucarística... es distinta de la doctrina monástica...`); `sections/08-scope.tex` l. 20; `sections/12-concise-themes.tex` l. 27; `sections/14-concise-apparatus.tex` l. 4.
- **Suggestion:** No text in the Spanish editions calls Gregory's storm an earthquake, so denying it in running commentary (`03` l. 90) and without naming Schuster's slip (`08` l. 20, `14` l. 4) reads as an internal review-checklist leak (`editorial.md` § Defensive profile-guardrail leaks, § Deny only what someone holds). In `03` l. 90 write simply `un vendaval repentino (\textit{subito turbine})`; in `08` l. 20 either name Schuster's slip explicitly so the reader sees why the clarification exists, or omit the unexplained negative from `14` l. 4. Similarly, present Schuster's Eucharistic commentary and Bernard's middle coming side by side without repeatedly announcing that they are not being confused.

### P3. Eliminate `"lectura"` collision with Mass readings and overused `"arquitectura"` metaphor

- **Locations:**
  - `"lectura"` for an interpretive lane: `04` l. 33; `05` ll. 4 (`Si la primera lectura entra en el formulario...`), 10, 14, 32, 36; `06` ll. 8, 30, 34; `07` l. 19; `12` ll. 19, 25; `13` ll. 41, 73, 81, 87, 99; `21` l. 6.
  - `"arquitectura"` / `"arquitectónica"` metaphor: `01` l. 31, `03` l. 24, `05` l. 8, `07` l. 4, `12` l. 7.
- **Suggestion:** Per `editorial.md` (§ Use the reader's words), `"reading"` / `"lectura"` collides with the Mass's own readings (especially acute in `05` l. 4, *"Si la primera lectura..."*). Replace with `interpretación` or `clave`, and replace `arquitectura` with plain Spanish nouns (`estructura`, `unidad`, `disposición`, `orden`). Also soften the slightly outside-observer openers `Para el oído moderno` (`04` l. 8) and `Un lector apresurado podría suponer` (`12` l. 5).

### P4. Vary the three interpretive lanes' structure instead of identical bulleted 10-element roll calls

- **Locations:** `sections/01-opening.tex` ll. 26–28; `sections/04-lane-eschatological.tex` ll. 14–25; `sections/05-lane-incarnational.tex` ll. 16–28; `sections/06-lane-conversion.tex` ll. 14–26.
- **Suggestion:** All three lanes share an identical four-subsection skeleton whose second subsection is a 6–7 bullet roll call walking through all ten elements (`propers-three-documents.md` ll. 350–357 cautions against formulaic coverage roll calls). Weaving elements directly into flowing paragraphs where each lane's argument actually uses them — and replacing the long `Guiada por [7–9 authors]` parenthetical stacks in `01-opening.tex` ll. 26–28 with brief plain summaries — will elevate the Expansive Study's pedagogical variety.

### P5. Homily read-aloud tightening, closing person, and numeric formatting

- **Locations:** `sections/20-homily.tex` ll. 15, 21–27, 29; `sections/21-homily-note.tex` l. 4.
- **Suggestion:**
  - Lines 21–27 cite four additional Doctors/Fathers (Aquinas, Ambrose, Cyril, Augustine — three in line 23 alone) while touring Introit, Collect, Alleluia, Communion, Secret, and Postcommunion in rapid succession. Speaking Aquinas's, Cyril's, and Ambrose's insights in the preacher's own plain voice (keeping Gregory, Chrysostom, and Augustine as the named spoken voices) will make the homily breathe even more naturally from the pulpit (`propers-three-documents.md` ll. 571–581).
  - Line 15: `cualquier padre o madre trabajador` → `cualquier padre o madre que madruga para trabajar` (smoother gender agreement and rhythm).
  - Line 29: shift the closing sentence from third person (`Quien lo recibe hoy... podrá alzar...`) to inclusive first-person plural (`Si lo recibimos hoy con el corazón despierto, podremos alzar mañana la cabeza sin miedo, porque nuestra redención está cerca`).
  - `21-homily-note.tex` l. 4: `1.626 palabras` → `1626 palabras` (RAE 2010 omits thousands separators in 4-digit numbers, and in `es-US` a period can look like a decimal point).

### P6. Minor citation, translation, and print-pagination polish

- **Bellarmine Psalm 79 (80) locus (`03` l. 22, `09` l. 18, `13` l. 35, `14` l. 22):** cites `Sal 79 (80), 1--3` while `source-bindings.toml` l. 580 and `research/scope.md` l. 27 correctly cite Vulgate `Sal 79 (80), 2--4` (Bellarmine's explanations 1–3 correspond to Vulgate vv. 2–4, since v. 1 is the superscription). Align to `Sal 79 (80), 2--4` (or `explicaciones 1--3`).
- **Minor own-rendering nuances:** in `agustin-sal-84-9` (`03` l. 63), `quia dicimus illi` is more literally `porque le decimos` (currently `como le decimos`); in `durando-rationale-vi-2` (`03` l. 55), `“Gloria en las alturas a Dios”` reads slightly literally for Latin `Gloria in excelsis Deo` (retaining `\textit{Gloria in excelsis Deo}` or `“Gloria a Dios en las alturas”` reads more naturally in Spanish).
- **Verse-range dash consistency:** standardize hyphens (`1-3`, `11-14a`, `25-33`) vs. en-dashes (`1--4`, `25--33`) across `01`–`14` (Spanish liturgical citation style favors hyphens: *Is 63, 16b-17. 19b*).
- **Print polish (`main.pdf`):** Page 27 carries only a 5-line closing paragraph of *Comparación* (87 words) before `\clearpage`, and page 32 carries only the final bibliography item (Aquinas) above the revision/rights colophon (119 words). Neither forces a rights-only page, and both are non-blocking, but tightening `07-comparison.tex` slightly would eliminate the sparse page 27. Note also that the scratch PDFs carry a synthetic `2026-12-13T00:00:00Z` timestamp; final print builds after commit should use `tools/print-document` so the Git-derived revision stamp is embedded.

---

## Verification Summary

| Audit Axis | Scope Checked | Result |
| --- | --- | --- |
| **Native `es-US` Spanish across all 3 editions** | All 15 `sections/*.tex` files + `publication.toml` | Natural, dignified U.S. Hispanic Catholic register overall; *ustedes* throughout, zero *vosotros* outside verbatim Torres Amat witnesses; guillemets `«...»` with `“...”` nested verified balanced; all psalms carry dual Vulgate/Hebrew numbering; `\section*{Referencias}` in all 3 editions. **Blocked** by B2, B3, B6 (`testigos portadores`, `Reprise`, English book titles in Expansive Study, unexpanded `RG`/`RGMR`/`PL`/`PG`/`CSEL`/`AAS`). |
| **Homily (`20-homily.tex`, `21-homily-note.tex`)** | Full read-aloud audit + word count | Verified **1,626 spoken words** (squarely in the 1,300–1,700 word / 10–12 min range), continuous natural parish preaching, zero invented vocal prayers, zero lectern/meta notes in body. Minor polish items only (P1, P5) plus Ambrose CC BY-SA 4.0 credit & abbreviation expansion in `21-homily-note.tex` (B5, B6). |
| **1962 Liturgical, Doctrinal & Historical Accuracy** | All 10 propers + Trinity Preface + rubrics + patristic/scholastic claims | Latin propers verified word-for-word against 1962 collation records and registered pre-1931 witnesses (`exspectant`, `demonstra mihi` vs. `notas fac mihi`, Epistle 57 words ending at `Dominum Iesum Christum`, Communion omitting `Etenim`, Postcommunion `ut reparationis`, Trinity Preface). Rubrics for 29 Nov 2026 (*I classis*, *Statio ad S. Mariam maiorem*, omission of St. Saturninus, violet, no *Gloria*, Sunday *Alleluia*/*Credo*/Trinity Preface, *Ite, missa est*) accurate. Gregory's *subito turbine*, Chrysostom, Cyril, Ambrose, Augustine, Bede, Aquinas (`erectio mentis` / `ascensus intellectus`, `viae` vs. `semitae`), Bernard, Durandus, Sicard, Rupert, Beleth, Schuster accurately handled; medieval alternative-Gospel note properly confined to `08-scope.tex` and `research/scope.md`. |
| **Rights, Quotations & Primary-Source Spot-Check** | All 7 Torres Amat blocks + 13 `own-rendering` blocks checked directly against `src/sources/works/` | **Torres Amat** (Sal 24, 1-4; Rm 13, 11-14; Sal 84, 8 & 13; Lc 21, 25-33): exact character-for-character match to registered TSVs; standing study-text notice present at first appearance (`02-appointed-text.tex` l. 4) and `08-scope.tex` l. 12. **Original-language own renderings** checked directly against Latin/Greek witnesses: `tomas-sal-24-4` (Parma 14), `crisostomo-rm-13-12` & `13-14` (Greek PG 60), `durando-rationale-vi-2` (Latin Lyon 1612), `agustin-sal-84-9`, `84-13`, `84-15` (Latin PL 37) & `sermo-185-1` (Latin PL 38), `gregorio-hom-1-1`, `1-3`, `1-4` (Latin PL 76 / Wikisource CC BY-SA 3.0), `cirilo-lc-21-27` (Greek PG 72), `ambrosio-lc-10-42` (Latin CSEL 32/4), `bede-lc-21-33` (Latin PL 92), `bernardo-missus-est-1-3` (Latin PL 183) — all faithful direct renderings from Latin/Greek. **Blocked** by B2 (verbatim Spanish *Misal Romano* Creed), B3 (inline English-mediated Leo XVII, 1 quote), B4 (silent omission in `ambrosio-lc-10-44`), and B5 (missing Sophia Scriptura CC BY-SA 4.0 credit on `ambrosio-lc-10-42`). |
| **Preflight & Manifest Gates** | `check-content-preflight --edition leaf`, `check-proper-components --phase content`, `check-web-edition` | `check-content-preflight` (all 16 checks, including `spanish-verb-forms`, `english-leakage`, `citation-format`, `quotation-sources`, `bindings-valid`, `chronology-*`, `references-used`) **PASSED**; `check-proper-components --phase content` **PASSED**; `check-web-edition` **FAILED** on `inspected = ""` (B1). |
| **Web-Edition Output (All 3 Editions)** | Existing `01-first-sunday-of-advent.md` + fresh conversions of `synthesis.md` & `homily.md` into `.scratch/phase2/review-tlm-01/web/` | All three editions convert cleanly with Pandoc + full fidelity audits; zero leaked TeX macros, clean Spanish headers/tables/colophons, all 10 `proper-*` + 3 `lane-*` + `sec:date-location` anchors verified intact in `01-first-sunday-of-advent.md`. (Informational note: shared `scripts/web-shim.tex` renders `\Vsign{}` as plain `V ` in web Markdown, and the generated chronology table carries English rows with its required Spanish disclosure note.) |
| **Compiled PDFs** | `pdfinfo`, `pdftotext`, `synthesis.aux`, and `.pass2.log` for `main.pdf`, `synthesis.pdf`, `homily.pdf` | Zero LaTeX errors or overfull/underfull hbox warnings. Page counts clean: `main.pdf` **32 pp.** (target 20–50), `synthesis.pdf` **10 pp.** (target 10–12), `homily.pdf` **4 pp.** (3 pp. spoken + 1 p. note/references/colophon). `synthesis.aux` proves exact Concise Study pagination: `inventory` + `overview` (all 4 senses) p. 1, `chronology` p. 2, `themes` pp. 3–4 (709 + 670 words), `commentary` p. 5+. No rights-only final pages. **Blocked** by B7 (stale/wrong running heads on `main.pdf` pp. 2, 20, 23, 30 and `synthesis.pdf` pp. 3, 5). |


---

## 2026-12-13 Remediation Record

All seven blocking findings (**B1–B7**) and all six polish items (**P1–P6**) were resolved without altering any files outside `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent/` and `.scratch/phase2/tlm-01/`:

- **B1 (`web-edition.toml`):** Removed `inspected = ""` (retaining `reviewed = "2026-12-13"` until post-commit web inspection). `tools/check-web-edition` now exits 0 (`1 eligible, 0 conditional, 0 ineligible`).
- **B2 (Creed wording):** Removed all three verbatim postconciliar USCCB–CEM Spanish Nicene Creed quotations (`03-detailed-commentary.tex`, `04-lane-eschatological.tex`, `05-lane-incarnational.tex`), replacing them with 1962 Latin phrases and plain indirect Spanish prose without guillemets.
- **B3 (English-mediated & unattributed inline quotations):** Paraphrased St. Leo the Great *Sermo* XVII, 1 (`03-detailed-commentary.tex`), Tt 3, 4 (`03-detailed-commentary.tex`), Jn 3, 16 (`05-lane-incarnational.tex`), and St. Robert Bellarmine's *espinas y abrojos* (`03`, `04`, `13`) in indirect Spanish prose without guillemets.
- **B4 (`ambrosio-lc-10-44`):** Restored the full 15-word Latin clause verbatim in `03-detailed-commentary.tex`, aligned `esta higuera` (`haec`) with the bound Migne PL 15 witness, and rendered `ergo` faithfully as `por tanto`.
- **B5 (Sophia Scriptura CC BY-SA 4.0 attribution):** Recorded the CC BY-SA 4.0 license for Ambrose CSEL 32/4 (`ambrosio-lc-10-42`) in `research/renderings.toml`, `08-scope.tex`, `09-references.tex`, `14-concise-apparatus.tex`, and `21-homily-note.tex`.
- **B6 (Reader-facing register, foreign leakage & abbreviations):** Replaced `testigos portadores` (`04`, `05`, `06`) with natural Spanish attribution of each author's actual commentary; removed process self-narration from `01-opening.tex` (moving the patristic scope note concisely to `08-scope.tex`) and deleted the workflow meta-paragraph in `13-concise-commentary.tex`; replaced `Reprise` with `Retoma` in `10-concise-inventory.tex`; standardized `\work{Liber Sacramentorum}` and `\work{El año litúrgico}` across Expansive body prose (`03`, `05`, `06`), noting consulted English editions once in `09-references.tex`; expanded `RG` (*Rubricae generales*), `RGMR` (*Rubricae generales Missalis Romani*), `AAS` (*Acta Apostolicae Sedis*), `PL` (*Patrologia Latina*), `PG` (*Patrologia Graeca*), and `CSEL` (*Corpus Scriptorum Ecclesiasticorum Latinorum*) on first use in every edition.
- **B7 (Running heads):** Moved `\runninghead{...}` before `\section` / `\properlane` across `01`–`09`, `12`–`14`, and `21` (with clean `\clearpage` before `03` and `08` where the section already broke to the next page), eliminating every stale running head in `main.pdf` (31 pp.) and `synthesis.pdf` (10 pp.), verified page-by-page via `pdftotext`.
- **P1–P6 (Polish):** Refined Augustine's conversion in `20-homily.tex` (reading through the end of Rm 13, 14 without quoting VIII, 12, 28); removed unmotivated defensive guardrail leaks (`03`, `06`, `12`, `14`) and named Schuster's slip cleanly in `08-scope.tex`; replaced ambiguous `lectura` (for interpretive lanes) with `interpretación`/`clave`, trimmed `arquitectura`, and softened `Para el oído moderno` / `Un lector apresurado`; replaced formulaic 10-element bullet roll calls in `04`, `05`, and `06` with varied flowing thematic prose and trimmed author stacks in `01-opening.tex`; reduced named-Father stacking in `20-homily.tex`, smoothed `cualquier padre o madre que madruga para trabajar`, shifted the closing sentence to inclusive first-person plural, and updated `21-homily-note.tex` to `1625 palabras` (no thousands separator); aligned Bellarmine's Ps 79 (80) citation to vv. 2-4, standardized Scripture verse-range hyphens, refined `porque le decimos` (`agustin-sal-84-9`) and `“Gloria a Dios en las alturas”` (`durando-rationale-vi-2`), and tightened `07-comparison.tex` (`main.pdf` now 31 pp.).
