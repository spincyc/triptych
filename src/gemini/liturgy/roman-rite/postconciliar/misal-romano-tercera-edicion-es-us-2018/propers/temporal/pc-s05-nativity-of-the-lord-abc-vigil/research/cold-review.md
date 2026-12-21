# Cold Review — La Natividad del Señor: Misa de la Vigilia (`PC-S05-ABC-VIGIL`, `es-US`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-vigil`
- **Celebration / Instance:** La Natividad del Señor: Misa de la Vigilia (*In Nativitate Domini, ad Missam in vigilia*), U.S. Lectionary No. 13, Thursday evening 24 December 2026 (Liturgical Year 2027, Sunday Cycle B / Weekday Cycle I; annual invariant readings A/B/C)
- **Editions & artifacts audited cold on disk:** `main.tex` + all 10 `sections/*.tex`; `synthesis.tex` + all 5 `sections/synthesis/*.tex`; `homily.tex` + both `sections/homily/*.tex`; `publication.toml`, `proper-components.toml`, `web-edition.toml`, `instance/manifest.md`, `propers/verified.md`, `research/{context.md, scope.md, interpretations.md, source-bindings.toml, source-dispositions.toml, renderings.toml, review-dependencies.toml, production-review.md, chronology-inputs.toml, chronology-table.tex}`; shared owner `shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`; and direct spot-checks against `src/sources/` (Torres Amat chapters & scan-collation artifacts, Robinson–Pierpont `ACT.csv`/`MAT.csv`, `propers.yaml`, Pustet 1862, Feltoe 1896 *Veronense*, gap-campaign comparisons, `IGMR`/`OLM`/`NUALC`/`USCCB Calendar 2027`, Sabbatismus, Díaz de Beyral, Sophia Scriptura Latin/Greek, The Latin Library, Corpus Thomisticum, and `edition.toml`/`artifact.toml` license records).
- **Verdict:** **HOLD / RETURN FOR REMEDIATION** — **8 Blocking (`B1`–`B8`), 8 Important (`I1`–`I8`), 6 Minor/Polish (`P1`–`P6`)**.

---

## Summary of Findings

| Severity | ID | Headline | Primary Locations |
| --- | --- | --- | --- |
| **Blocking** | `B1` | Copyrighted 2018 *Misal Romano* Nicene Creed quoted verbatim; unverified `IGMR n. 137` genuflexion & unqualified white vestments (`IGMR 346`) | `sections/80-resolucion-liturgica.tex:12,28`, `95-referencias.tex:5`, `synthesis/90-aparato.tex:11` |
| **Blocking** | `B2` | Withheld modern Collect clause reconstructed beyond attested 4-word incipit + reconstructed Prayer after Communion petition | `sections/30-comentario-detallado.tex:25,27,143`, `synthesis/10-inventario.tex:9`, `research/source-bindings.toml:219`, `source-dispositions.toml:268` |
| **Blocking** | `B3` | Fabricated/garbled Latin text and bogus `praevenimus/prevenimus` variant for Prayer over the Offerings (`Tanto nos`) | `sections/30-comentario-detallado.tex:109,111,113`, `95-referencias.tex:6`, `research/source-bindings.toml:201,210`, `source-dispositions.toml:246,257`, `production-review.md:14` |
| **Blocking** | `B4` | 11 phantom Torres Amat explanatory additions fabricated in prose + ≥11 misquoted / modern-Bible inline Scripture `«...»` quotations | `sections/30-comentario-detallado.tex:31,33,43,63,65,90,99,129`, `40-`:4,60, `50-`:6,20,34, `60-`:28, `90-alcance.tex:9`, `synthesis/30-temas.tex:23`, `synthesis/40-comentario.tex:27,37,43,55` |
| **Blocking** | `B5` | Fabricated Torres Amat facsimile scan-collation claims covering all 6 Vigil pericopes when only `Is 40, 5` is collated on disk | `research/source-bindings.toml:51-68`, `research/source-dispositions.toml:62-84` |
| **Blocking** | `B6` | False Byzantine Greek variant (`egeiren` vs `hegagen`) claimed for `Hch 13, 23`, contradicting `ACT.csv` on disk and `propers/verified.md:53` | `sections/30-comentario-detallado.tex:65`, `synthesis/40-comentario.tex:9`, `research/source-bindings.toml:84`, `source-dispositions.toml:103` |
| **Blocking** | `B7` | Broken `interpretive-pagination-v1` physical pagination in `synthesis.pdf` (`chronology` pp. 2–3) + false page reference (`p. 2`) | `proper-components.toml`, `sections/synthesis/90-aparato.tex:13`, `research/production-review.md:36-39` |
| **Blocking** | `B8` | Missing mandatory CC BY-SA 4.0 copyright holder (`Inversiones San Juan Diego`) in `synthesis/90-aparato.tex` + incomplete upstream attributions (`University of Leipzig` / `csel-dev`, `Corpus Corporum`, Wikisource URLs, false `"texto limpio"` for Díaz de Beyral) | `sections/95-referencias.tex:8-9`, `sections/synthesis/90-aparato.tex:12`, `sections/homily/90-nota.tex:16` |
| **Important** | `I1` | `synthesis/30-temas.tex` recaps the 3 interpretive lanes out of liturgical order and omits 4 of 13 inventoried units | `sections/synthesis/30-temas.tex:9-34` |
| **Important** | `I2` | `homily/10-homilia.tex` contradicts `90-nota.tex`'s `ustedes` register claim (1 indirect `ustedes`, body in `nosotros`) + life-inventory opening and stock clichés | `sections/homily/10-homilia.tex:4,6,12,18,24`, `sections/homily/90-nota.tex:4` |
| **Important** | `I3` | `instance/manifest.md` silently strips `"advisory"` and `"lectionary.note"` from JSON labelled `"Salida literal"` | `instance/manifest.md:32-36` |
| **Important** | `I4` | Unbound controlling liturgical authorities (`IGMR`, `OLM 65/66/69/80`, `USCCB Calendar 2027`, 3 gap-campaign comparisons), missing `OLM n. 80` for the shorter Gospel, and unextracted `IGMR n. 65` cited | `research/source-bindings.toml`, `sections/20-textos-senalados.tex:65`, `propers/verified.md:29` |
| **Important** | `I5` | Unbound / unused patristic and rubrical loci (`De consensu` II, 2–7 / 14–17; `In Lucam II`; `De nuptiis`; Cyril III, 4, 19; `ST` III, q. 31, a. 3; Chrysostom Hom. II; Augustine `Enarr.` §§5, 26–27, 29; unused `IGMR` numbers in `synthesis` and `homily`) | `sections/40-`:52, `50-`:36, `95-referencias.tex:8-9`, `synthesis/40-`:43, `synthesis/90-aparato.tex:11`, `homily/90-nota.tex:10` |
| **Important** | `I6` | Pervasive audit/workflow jargon (`retenido` ×16+, `colacionados`, `no portador`, `testigos`), banned Spanish AI metaphors (`teje`, `entretejen`, `nudos`, `punto de sutura`, `cierra el círculo`, `ancla`, `itinerario`, `sella`), self-narration, and compiler-intent prose | Across `sections/10-` through `90-`, `synthesis/10-,40-`, `homily/10-` |
| **Important** | `I7` | Unexpanded first-use acronym (`PL`) in `main.tex` and missing dual psalm numbering in `synthesis/40-comentario.tex` | `sections/30-comentario-detallado.tex:35`, `sections/synthesis/40-comentario.tex:73` |
| **Important** | `I8` | Unverified rubric detail (`con triple aclamación «Amén»` for Solemn Blessing n. 2) and 10 raw `.json` API URLs exposed in reader reference lists | `sections/30-comentario-detallado.tex:147`, `95-referencias.tex:8,10`, `synthesis/90-aparato.tex:12-13`, `homily/90-nota.tex:16` |
| **Minor/Polish** | `P1` | Missing `CC BY-SA 4.0` tag in 5 Sabbatismus box labels in `30-comentario-detallado.tex` | `sections/30-comentario-detallado.tex:17,35,81,94,105` |
| **Minor/Polish** | `P2` | Spelling drift on Jerome's Hebrew transcription (`Ephesi-ba` vs source `Epesi-ba`) | `sections/30-comentario-detallado.tex:33`, `synthesis/40-comentario.tex:27`, `production-review.md:22` |
| **Minor/Polish** | `P3` | Latin antiphon punctuation drift (commas in `20-` vs colons in `30-`/`60-`) | `sections/20-textos-senalados.tex:14,100` vs `30-`:7,127, `60-`:4,40 |
| **Minor/Polish** | `P4` | Grammatical person inconsistency (2sg rendered as plural `ustedes` vs singular `tú`) across `own-rendering` blocks | `research/renderings.toml` (`gregory-nyssa-moysis-2-367`, `ambrose-mysteriis-53`, `augustine-enarr-88-16-17`) |
| **Minor/Polish** | `P5` | Homily capitalization (`Los santos padres`), `escogió` phrasing, unexpanded `Creative Commons`, and Corpus Thomisticum editor credit | `sections/homily/10-homilia.tex:6,16`, `95-referencias.tex:9`, `synthesis/90-aparato.tex:12` |
| **Minor/Polish** | `P6` | `research/production-review.md` self-audit contains false clean-bill assertions contradicting the actual files on disk | `research/production-review.md:13-14,22,25,61` |

---

## Blocking Findings (`B1`–`B8`)

### `B1` — Verbatim Copyrighted 2018 *Misal Romano* Creed Quotation, Unverified `IGMR n. 137` Genuflexion, and Unqualified White Vestments (`IGMR 346`)

- **Locations:**
  - `sections/80-resolucion-liturgica.tex:12`
  - `sections/80-resolucion-liturgica.tex:28`
  - `sections/95-referencias.tex:5`
  - `sections/synthesis/90-aparato.tex:11`
- **Verbatim quotes on disk:**
  - `sections/80-resolucion-liturgica.tex:12`:
    > `El color litúrgico (blanco) se verifica en el libro de altar y en el calendario diocesano. El \latin{Gloria in excelsis}, la homilía y la profesión de fe (Credo) son obligatorios por tratarse de una solemnidad (\work{IGMR} nn.~53 y 68); en el Credo se hace genuflexión en las palabras «y por obra del Espíritu Santo se encarnó de María, la Virgen, y se hizo hombre» (\work{IGMR} n.~137).`
  - `sections/80-resolucion-liturgica.tex:28`:
    > `\bid{pc-s05-vigil-creed-form} & \work{IGMR} nn.~68 y 137. & Obligatoria (alternativa permitida) & Profesión de fe & Credo obligatorio en solemnidad (con genuflexión en la Encarnación)...`
  - `sections/95-referencias.tex:5` and `sections/synthesis/90-aparato.tex:11`: both list `IGMR ... 137`.
- **Disk evidence & rule violation:**
  1. **Copyright violation:** `«y por obra del Espíritu Santo se encarnó de María, la Virgen, y se hizo hombre»` reproduces verbatim copyrighted Spanish liturgical text from the 2018 U.S. *Misal Romano* (`© 2014 USCCB / CEM`, `liturgical-spanish-us-rights-v1.toml` & `guidance/liturgical-text-publication-policy.md`).
  2. **Unverified `IGMR n. 137`:** Direct inspection of `src/sources/works/roman-missal/igmr/editions/` confirms `137.toml` does **not** exist in either the Latin or U.S. English extracted passages. Worse, `sections/80-resolucion-liturgica.tex:12,28` directly contradicts the leaf's own `propers/verified.md:64` (`El texto exacto de la rúbrica de genuflexión en el Credo (IGMR n. 137) no consta en extracto verificado en el archivo local; la obligación del Credo se apoya estrictamente en IGMR n. 68 verificado`) and `instance/manifest.md:55` (where `pc-s05-vigil-creed-form` cites ONLY `IGMR n. 68`).
  3. **Unqualified liturgical color (`blanco`):** `sections/80-resolucion-liturgica.tex:12` asserts `(blanco)` as a bare fact, contradicting both `propers/verified.md:65` (`color litúrgico en IGMR 346` unverified locally) and shared owner `shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md:12` (`Color litúrgico: Sin verificación local extraída en src/sources/ (IGMR 346 no extraído)`).
- **Concrete fix:**
  - In `sections/80-resolucion-liturgica.tex:12`, remove `(blanco)` (state simply: `El color litúrgico se verifica en el libro de altar y en el calendario diocesano`), delete the verbatim Spanish Creed quotation and the entire `IGMR n. 137` genuflexion clause (cite only `IGMR nn. 53 y 68` and direct readers to the altar Missal for rubrical gestures during the Profession of Faith).
  - In `sections/80-resolucion-liturgica.tex:28`, synchronize `pc-s05-vigil-creed-form` with `instance/manifest.md:55`: cite `IGMR n. 68` only and remove `(con genuflexión en la Encarnación)`.
  - Remove `137` from `sections/95-referencias.tex:5` and `sections/synthesis/90-aparato.tex:11`.

---

### `B2` — Withheld Modern Collect Clause Reconstructed Beyond Attested 4-Word Incipit + Reconstructed Prayer after Communion Petition

- **Locations:**
  - `sections/30-comentario-detallado.tex:25,27,143`
  - `sections/synthesis/10-inventario.tex:9`
  - `research/source-bindings.toml:219`
  - `research/source-dispositions.toml:268`
- **Verbatim quotes on disk:**
  - `sections/30-comentario-detallado.tex:25`:
    > `el sacerdote pronuncia la Oración colecta cuyo íncipit latino atestiguado es \latin{Deus, qui nos redemptionis nostrae annua exspectatione laetificas}.`
  - `sections/30-comentario-detallado.tex:27`:
    > `La colecta no invoca la Natividad como simple recuerdo afectivo de una infancia remota, sino como la \latin{redemptionis nostrae annua exspectatio}: la expectativa anual de nuestra redención que llena de gozo a la Iglesia.`
  - `sections/synthesis/10-inventario.tex:9`:
    > `Oración colecta & \latin{Deus, qui nos redemptionis} (\work{IGMR} n.~54; cuerpo retenido): expectativa anual de redención.`
  - `research/source-bindings.toml:219` & `research/source-dispositions.toml:268`:
    > `(Vigilia: Deus, qui nos redemptionis nostrae annua exspectatione laetificas; texto moderno retenido).`
  - `sections/30-comentario-detallado.tex:143` (on the withheld Prayer after Communion *Da nobis, quaesumus, Domine*):
    > `y pide que la gracia recibida en la vigilia sostenga su vida fiel al celebrar el nacimiento del Hijo de Dios.`
- **Disk evidence & rule violation:**
  - `src/sources/calendars/postconciliar/propers.yaml:4693` and the shared owner (`shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`) attest **only** the 4-word Latin incipit `Deus, qui nos redemptionis` (`rights-withheld`).
  - `src/sources/inventories/postconciliar-nativity-collects-comparison-20261023.toml` (bound by this leaf) explicitly states: `"No English or protected Latin body is retained."`
  - Printing the full 8-word opening clause `Deus, qui nos redemptionis nostrae annua exspectatione laetificas`, translating it (`la expectativa anual de nuestra redención que llena de gozo a la Iglesia`), and building commentary on `annua exspectatione laetificas` reconstructs withheld liturgical text from memory in direct violation of `guidance/liturgical-text-publication-policy.md` and `guidance/liturgy/postconciliar-propers.md`.
  - Similarly, `propers.yaml` marks `Da nobis, quaesumus, Domine` with `body_status = "removed"`; attributing a concrete petition (`pide que la gracia recibida en la vigilia sostenga su vida fiel al celebrar el nacimiento del Hijo de Dios`) reconstructs unprinted prayer content.
- **Concrete fix:**
  - Restrict the Collect everywhere (`30-comentario-detallado.tex:25,27`, `synthesis/10-inventario.tex:9`, `source-bindings.toml:219`, `source-dispositions.toml:268`) strictly to the attested 4-word incipit `Deus, qui nos redemptionis`, its rubrical placement after the *Gloria* (`IGMR 53–54`), and its long trinitarian conclusion (`IGMR 54`). Cut `nostrae annua exspectatione laetificas`, `redemptionis nostrae annua exspectatio`, and `expectativa anual de redención`.
  - In `30-comentario-detallado.tex:143`, remove the invented petition for `Da nobis, quaesumus, Domine`; limit the treatment strictly to its structural role under `IGMR n. 89` (closing the Liturgy of the Eucharist with the short conclusion after Communion).

---

### `B3` — Fabricated/Garbled Latin Text and Bogus Orthographic Variant for Prayer over the Offerings (`Tanto nos`)

- **Locations:**
  - `sections/30-comentario-detallado.tex:109,111,113`
  - `sections/95-referencias.tex:6`
  - `research/source-bindings.toml:201,210`
  - `research/source-dispositions.toml:246,257`
  - `research/production-review.md:14`
- **Verbatim quotes on disk:**
  - `sections/30-comentario-detallado.tex:109`: `\subsection*{Oración sobre las ofrendas (\latin{Tanto nos, quaesumus, Domine})}`
  - `sections/30-comentario-detallado.tex:111`:
    > `conservada con identidad textual en la tercera edición típica del \work{Missale Romanum} (salvo la variación ortográfica \latin{praevenimus}/\latin{prevenimus}): \latin{Tanto nos, quaesumus, Domine, propensiore famulatu haec praevenire concede sollemnia, quanto in his constare principium nostrae redemptionis ostendis}`
  - `sections/30-comentario-detallado.tex:113`:
    > `Primero, \latin{propensiore famulatu haec praevenire\dots{} sollemnia}: la vigilia no es un mero tiempo de espera pasiva, sino un «anticipar» estas solemnidades con un servicio litúrgico y espiritual tanto más solícito e inclinado hacia Dios.`
  - `research/source-bindings.toml:210` & `source-dispositions.toml:257`: `(identidad textual verificada salvo variación praevenimus/prevenimus)`.
  - `sections/95-referencias.tex:6`, `source-bindings.toml:201`, `source-dispositions.toml:246`, `production-review.md:14`: all swap `Tanto nos, Domine, quaesumus` to `Tanto nos, quaesumus, Domine`.
- **Disk evidence & rule violation:**
  - Direct inspection of `src/sources/works/sacramentarium-veronense/editions/feltoe-1896/.../text.tsv` (p. 162, n. 1245), `propers.yaml:4768`, and `gap-campaign-20261114-ordinary-christological-nativity-vigil-prayer-over-the-offerings-comparison.toml` proves the actual public-domain Latin text is:
    > `Tanto nos, Domine, quaesumus, promptiore servitio haec praecurrere concede sollemnia, quanto in his constare principium nostrae redemptionis ostendis. Per Christum.`
    (Indeed, `sections/20-textos-senalados.tex:89` prints this real Feltoe text accurately!)
  - `30-comentario-detallado.tex:111–113` hallucinated four Latin words (`quaesumus, Domine, propensiore famulatu ... praevenire`), then literally expounded the hallucinated words `propensiore famulatu haec praevenire` in line 113, AND fabricated a nonexistent orthographic variant `praevenimus/prevenimus` across prose, `source-bindings.toml`, and `source-dispositions.toml` (the comparison passage on disk records **zero** `praevenimus/prevenimus` variant—the word is `praecurrere`!).
- **Concrete fix:**
  - Replace the garbled Latin in `30-comentario-detallado.tex:109,111` with the verified Feltoe 1896 text (`Tanto nos, Domine, quaesumus, promptiore servitio haec praecurrere concede sollemnia, quanto in his constare principium nostrae redemptionis ostendis.`), matching `20-textos-senalados.tex:89`.
  - Rewrite `30-comentario-detallado.tex:113` to comment on the actual phrase `\latin{promptiore servitio haec praecurrere\dots{} sollemnia}` ("correr delante / anticipar estas solemnidades con un servicio tanto más pronto").
  - Remove the fabricated `praevenimus/prevenimus` claim and restore the true incipit `Tanto nos, Domine` (`Tanto nos, Domine, quaesumus`) in `30-comentario-detallado.tex:109,111`, `95-referencias.tex:6`, `source-bindings.toml:201,210`, `source-dispositions.toml:246,257`, and `production-review.md:14`.

---

### `B4` — 11 Fabricated Torres Amat "Adiciones Explicativas" in Prose + Misquoted / Modern-Bible Inline Scripture Quotations

- **Locations:**
  - Fabricated Torres Amat addition lists: `sections/30-comentario-detallado.tex:33,43,65,90`, `sections/90-alcance.tex:9`, `sections/synthesis/40-comentario.tex:27`
  - Misquoted / modern-Spanish-Bible inline `«...»` Scripture quotes: `sections/30-comentario-detallado.tex:31,63,65,90,99,129`, `sections/40-interpretacion-genealogia-davidica.tex:4,60`, `sections/50-interpretacion-misterio-nupcial.tex:6,20,34`, `sections/60-interpretacion-vigilia-a-gloria.tex:28`, `sections/synthesis/30-temas.tex:23`, `sections/synthesis/40-comentario.tex:37,43,55`
- **Disk evidence (character-by-character verification against `src/sources/bibles/torres-amat/chapters/{Is/62, Ps/88, Acts/13, Matt/1, Is/40}.json` and `sections/20-textos-senalados.tex`):**
  1. **11 phantom Torres Amat additions that DO NOT EXIST on disk** (ironically, `propers/verified.md:48–56` audited the real additions accurately, yet `30-comentario-detallado.tex`, `90-alcance.tex`, and `synthesis/40-comentario.tex` ignored it and fabricated a completely different set):
     - **`Is 62`** (`30-`:33, `90-`:9, `synthesis/40-`:27): claims Torres Amat adds `«en el cielo»` (v. 3), `«sobre tus ruinas»` (v. 5), and `«como su esposo amantísimo»` (v. 5). **None of those phrases exist in `Is/62.json`** (v. 3 ends `en mano de tu Dios.`; v. 5 reads `Pues al modo que vive en paz y alegría un mancebo con la doncella que se escogió para esposa; así tus hijos morarán en tí: y como el gozo del esposo y de la esposa, así serás tú el gozo de tu Dios.`).
     - **`Sal 88 (89)`** (`30-`:43, `90-`:9): claims v. 5 reads `«su trono de generación en generación»` (actual `Ps/88.json` v. 5: `tu trono de generacion en generacion`) and claims v. 17 adds `«pues tú eres la gloria de su fuerza»` by splitting Vulgata v. 18 into v. 17 (**false**: `Ps/88.json` v. 17 is simply `Y todo el dia se regocijarán en tu Nombre, y mediante tu justicia serán ensalzados.`).
     - **`Hch 13`** (`30-`:65, `90-`:9): claims v. 16 adds `«de la ley de Moises»`, v. 23 reads `«ha sacado»`, and v. 25 adds `«y que ha de venir»`. **None exist in `Acts/13.json`** (v. 16 adds `pidiendo atencion`, v. 17 adds `con el poder soberano de su brazo`, v. 23 reads `ha hecho nacer ... para ser el Salvador de Israél`, and v. 25 has no `y que ha de venir`).
     - **`Mt 1`** (`30-`:90, `90-`:9): claims Torres Amat adds `«en la sucesión de los tiempos»` (v. 1), `«en su viudez»` (v. 6), `«por otro nombre»` (v. 11), and `«descendientes de David»` (v. 17). **None exist in `Matt/1.json`** (the real additions are `GENEALOGIA`, `de los Judíos` [vv. 11, 17], `como era` [v. 19], `en tu casa` [v. 20], `ó librarle` [v. 21], `ó tocado` [v. 25]).
  2. **Misquoted / modern-Spanish-Bible inline `«...»` Scripture quotes** (violating both Torres Amat fidelity and the ban on reproducing modern copyrighted Spanish Bible / Lectionary wording):
     - `30-`:31 (`Is 62, 1`): `«Por amor de Sion no callaré, y por amor de Jerusalem no descansaré, hasta que salga cual resplandor su Justo, y el Salvador de ella se encienda como una antorcha»` (actual Torres Amat: `Yo no me estaré pues callado, sin cesar rogaré á favor de Sion; por amor de Jerusalem no he de sosegar...`).
     - `30-`:63 & `40-`:4 (`Hch 13, 23`): `«de la estirpe de éste, Dios, según su promesa, ha sacado para Israel un Salvador, Jesús»` (modern Spanish Bible wording; actual Torres Amat: `Del linaje de éste ha hecho nacer Dios segun su promesa á Jesus para ser el Salvador de Israél`).
     - `30-`:90 (`Mt 1, 16`): `«Joseph esposo de María, de la cual nació Jesus, llamado el Cristo»` (actual: `Joseph, el esposo de María, de la cual nació Jesus, por sobrenombre Christo`).
     - `30-`:99 (`Mt 1, 18, 21`): `«El nacimiento de Jesu-Christo fué de esta manera»` and `«Jesús, porque él es el que ha de salvar á su pueblo de los pecados de ellos»` (actual: `Pero el nacimiento de Christo fué de esta manera` / `pues él es el que ha de salvar á su pueblo ó librarle de sus pecados`).
     - `30-`:129 (`Is 40, 5`): explicitly claims `reproducido en el texto de estudio de Félix Torres Amat («y verá toda carne á una lo que habló la boca del Señor»)` — contradicting `20-textos-senalados.tex:103` right before it (`y verán á una todos los hombres que la boca del Señor Dios es la que ha hablado por los profetas`).
     - `40-`:60 (`Sal 88, 29`): `«Por siempre le conservaré mi misericordia, y mi alianza con él será fiel»` (modern Spanish Bible; actual: `Eternamente le conservaré mi misericordia: y la alianza mia con él será estable.`).
     - `50-`:6 (`Is 62, 5`): `«como el esposo se goza con su esposa, así se gozará en ti tu Dios»` (modern Spanish Bible; actual: `y como el gozo del esposo y de la esposa, así serás tú el gozo de tu Dios.`).
     - `50-`:20 & `synthesis/40-`:37 (`Mt 1, 18-19`): `«Estando, pues, desposada su madre María con Joseph, antes que hubiesen vivido juntos, se halló haber concebido... Mas Joseph su esposo, como era justo, y no quisiese difamarla...»` (pseudo-archaic fabrication; actual: `Estando desposada su madre María con Joseph, sin que antes hubiesen estado juntos, se halló que habia concebido... Mas Joseph su esposo, siendo, como era, justo, y no queriendo infamarla...`).
     - `50-`:34 & `synthesis/40-`:43 (`Mt 1, 20`): `«Joseph, hijo de David, no temas recibir á María tu esposa»` / `«José, hijo de David, no temas recibir a María, tu esposa»` (modern Spanish Bible; actual: `Joseph hijo de David, no tengas recelo en recibir á María tu esposa en tu casa`).
     - `60-`:28 (`Sal 88, 16-17`): `«Dichoso el pueblo que sabe aclamar con júbilo: caminará, Señor, a la luz de tu rostro; en tu nombre se alegrará todo el día»` (modern Spanish Bible / Lectionary wording; actual Torres Amat: `Dichoso el pueblo que sabe alegrarse en tí.---Oh Señor, á la luz de tu rostro caminarán tus hijos, Y todo el dia se regocijarán en tu Nombre`).
     - `synthesis/30-`:23 & `synthesis/40-`:55 (`Mt 1, 21`): `«porque él salvará a su pueblo de sus pecados»` / `«le pondrás por nombre Jesús, porque él salvará a su pueblo de sus pecados»` (modern Spanish Bible wording).
- **Concrete fix:**
  - Replace every fabricated Torres Amat addition list in `30-comentario-detallado.tex:33,43,65,90`, `90-alcance.tex:9`, and `synthesis/40-comentario.tex:27` with the verified additions already audited in `propers/verified.md:48–56` (plus `Is 40, 5`: `todos los hombres` and `por los profetas`).
  - Audit every single inline `«...»` Scripture quotation across `main` and `synthesis`: either quote `20-textos-senalados.tex` (Torres Amat) verbatim or cast the reference in indirect prose without `«...»`. Never print modern Spanish Bible or Lectionary wordings inside quotation marks.

---

### `B5` — Fabricated Torres Amat Facsimile Scan-Collation Claims (`source-bindings.toml` #6–#7 & `source-dispositions.toml`)

- **Locations:**
  - `research/source-bindings.toml:51-68` (`scan-collation-f5fb50f1`, `scan-corrections-26102476`)
  - `research/source-dispositions.toml:62-84` (`es-control-006`, `es-control-007`)
- **Verbatim quotes on disk:**
  - `research/source-bindings.toml:51-58`:
    > `source_id = "artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.scan-collation-f5fb50f1"`
    > `loci = ["Ex.16.6-7", "Is.62.1-5", "Is.40.5", "Ps.88.4-29", "Acts.13.16-25", "Matt.1.1-25"]`
    > `note = "Colación contra facsímiles de la edición Montaner y Simón (1883-1884); ausencia de discrepancias de lectura en las perícopas de la Vigilia."`
  - `research/source-bindings.toml:60-68`: binds all 6 pericopes to `scan-corrections-26102476` with `note = "Registro de correcciones aplicadas tras colación de facsímiles; confirma el estado depurado de los capítulos señalados."`
- **Disk evidence:**
  - Direct inspection of `src/sources/bibles/torres-amat/editions/1883-barcelona-montaner-y-simon/artifacts/scan-collation-f5fb50f1/scan-collation.tsv` (191 rows) and its `artifact.toml` proves **ONLY `Is.40.5`** appears in the scan collation. **ZERO rows exist** for `Ex.16`, `Is.62`, `Ps.88`, `Acts.13`, or `Matt.1`.
  - The artifact's own `artifact.toml` explicitly warns: `"Verses not listed here have not been collated on the scans."`
  - Similarly, `scan-corrections-26102476/scan-corrections.tsv` contains only 3 rows (`Ps.79.15`, `Is.40.10`, `Mark.13.4`) — confirming no correction was required on `Is.40.5`, NOT that all 6 Vigil chapters were scan-collated.
- **Concrete fix:**
  - Restrict `loci` on `scan-collation-f5fb50f1` (and `es-control-006`) strictly to `["Is.40.5"]`, stating candidly that only `Is 40, 5` has been collated against the 1883–1884 scans while `Ex 16`, `Is 62`, `Sal 88`, `Hch 13`, and `Mt 1` rest on the uncollated Emendatio CC0 digital transcription.
  - Either drop `scan-corrections-26102476` or restrict its `loci` to `["Is.40.5"]` with an accurate note (`ninguna corrección registrada sobre Is 40, 5; las demás perícopas de la Vigilia aún no constan en la tabla de colación`). Record this exact boundary in `propers/verified.md`, `research/scope.md`, and `sections/90-alcance.tex`.

---

### `B6` — False Byzantine Greek Variant Claim (`egeiren` vs `hegagen`) for `Hch 13, 23` Contradicting `ACT.csv` on Disk

- **Locations:**
  - `sections/30-comentario-detallado.tex:65`
  - `sections/synthesis/40-comentario.tex:9`
  - `research/source-bindings.toml:84`
  - `research/source-dispositions.toml:103`
- **Verbatim quotes on disk:**
  - `sections/30-comentario-detallado.tex:65`:
    > `el control del texto griego en la edición bizantina de Robinson--Pierpont (2018) señala dos variantes célebres: en el v.~23, el texto mayoritario lee \emph{egeiren} («levantó» o «suscitó», paralelo al mismo verbo aplicado a David en el v.~22), mientras que los manuscritos alejandrinos y la Vulgata (\latin{eduxit}, seguido por Torres Amat: «ha sacado») leen \emph{hegagen} («trajo» o «condujo»)`
  - `sections/synthesis/40-comentario.tex:9`:
    > `(donde el texto griego bizantino de Robinson--Pierpont lee \emph{egeiren}, «levantó», frente al alejandrino \emph{hegagen} / \latin{eduxit}, «trajo» o «sacó»)`
  - `research/source-bindings.toml:84` & `source-dispositions.toml:103`: `(lectura bizantina egeiren vs. hegagen en v. 23...)`
- **Disk evidence:**
  - Direct inspection of `src/sources/bibles/robinson-pierpont/editions/2018-byzantine-textform/chapters/ACT.csv` at `13,23` reads:
    > `Τούτου ὁ θεὸς ἀπὸ τοῦ σπέρματος κατ᾽ ἐπαγγελίαν ἤγαγεν τῷ Ἰσραὴλ σωτηρίαν {NA σωτηρίαν > σωτῆρα Ἰησοῦν }·`
  - Robinson–Pierpont 2018 reads **`ἤγαγεν` (`hegagen`)** — **NOT `ἤγειρεν` (`egeiren`)**! The real variant recorded in `ACT.csv` at `13,23` is Byzantine **`σωτηρίαν`** («salvación») vs NA **`σωτῆρα Ἰησοῦν`** («un Salvador, Jesús»), which the leaf's own `propers/verified.md:53` reported accurately — directly contradicting `30-comentario-detallado.tex:65`, `synthesis/40-comentario.tex:9`, and `source-bindings.toml:84`! (And as noted in `B4`, Torres Amat reads `ha hecho nacer`, not `ha sacado`.)
- **Concrete fix:**
  - Replace the false `egeiren`/`hegagen` claim across `30-comentario-detallado.tex:65`, `synthesis/40-comentario.tex:9`, `source-bindings.toml:84`, and `source-dispositions.toml:103` with the actual `ACT.csv` variant at `Hch 13, 23` (Byzantine `σωτηρίαν`, «salvación», vs Alexandrian/NA and Vulgata `σωτῆρα Ἰησοῦν` / *Salvatorem Iesum*, «un Salvador, Jesús», while both traditions share `ἤγαγεν`), alongside the genuine `Τίνα` vs NA `Τί ἐμὲ` variant in v. 25, and correct the Torres Amat quote to `ha hecho nacer`.

---

### `B7` — Broken `interpretive-pagination-v1` Physical Pagination in `synthesis.pdf` + False Page Reference (`p. 2`)

- **Locations:**
  - `proper-components.toml` (declares `presentation_contract = "interpretive-pagination-v1"`)
  - `sections/synthesis/90-aparato.tex:13`
  - `research/production-review.md:36-39`
- **Disk evidence:**
  - `scripts/_proper_components.py:40-45` enforces hard page contracts for `interpretive-pagination-v1`: `inventory/overview/four-senses` on p. 1, `chronology:start = 2, chronology:end = 2`, `themes:start = 3, themes:end = 4`, `commentary:start = 5`.
  - `research/production-review.md:36-39` explicitly documents that `synthesis.pdf` broke this contract: `triptych:concise:chronology:start = p. 2, chronology:end = p. 3`, shifting `themes` to pp. 4–5 and `commentary` to p. 6. Production verification ran only `tools/check-proper-components --phase content` and skipped `--aux`.
  - Compounding the failure, `sections/synthesis/90-aparato.tex:13` falsely prints `Cronología bíblica (p.~2)`.
- **Concrete fix:**
  - Diagnose why the 20-row `orientation-v4` chronology table and its Spanish wrapper spill onto page 3 in `synthesis.pdf` (check page margins, heading spacing, or table typography in the Spanish synthesis wrapper so the chronology component lands strictly on physical page 2, `themes` on pp. 3–4, and `commentary` starting on p. 5). Verify cleanly with `tools/check-proper-components --aux` after recompiling `synthesis.pdf`, and ensure `sections/synthesis/90-aparato.tex:13` accurately matches the compiled page number.

---

### `B8` — Missing Mandatory CC BY-SA 4.0 Copyright-Holder Attribution (`Inversiones San Juan Diego`) and Incomplete Upstream Credits

- **Locations:**
  - `sections/synthesis/90-aparato.tex:12`
  - `sections/95-referencias.tex:8-9`
  - `sections/homily/90-nota.tex:16`
- **Disk evidence (verified against `edition.toml` / `artifact.toml` files and `THIRD_PARTY.md`):**
  1. **CC BY-SA 4.0 copyright-holder omission (`Inversiones San Juan Diego`):** CC BY-SA 4.0 §3(a)(1)(A)(i) requires naming the copyright holder of reproduced translations. `sections/synthesis/90-aparato.tex:12` reproduces Sabbatismus translations of Ambrose, Bernard, and Jerome but writes only `trad.~Sabbatismus`, completely omitting **`Inversiones San Juan Diego`**. Furthermore, `sections/95-referencias.tex:8-9` and `sections/homily/90-nota.tex:16` credit `Inversiones San Juan Diego` ONLY on Ambrose's entry and drop it on Jerome and Bernard.
  2. **Missing `OpenGreekAndLatin/csel-dev (University of Leipzig)` credit:** The `artifact.toml` for Ambrose's *Apologia David altera* (CSEL 32.2) credits `OpenGreekAndLatin/csel-dev (University of Leipzig)` under CC BY-SA 4.0; all three reference lists (`95-`:8, `synthesis/90-`:12, `homily/90-`:16) write only `Open Greek and Latin` and omit `University of Leipzig` / `OpenGreekAndLatin/csel-dev`.
  3. **Missing `Corpus Corporum (University of Zurich)` & Wikisource URLs:** Augustine's *Enarrationes in Psalmos* (`95-`:8, `synthesis/90-`:12, `homily/90-`:16) omits `Corpus Corporum (Universidad de Zúrich)` and the Latin Wikisource URL (`synthesis/90-`:12 and `homily/90-`:16 omit Wikisource altogether). Díaz de Beyral's 1893 *La ciudad de Dios* (`95-`:8, `synthesis/90-`:12) omits the Spanish Wikisource URL and Madrid publisher (`Librería de la Viuda de Hernando y C.ª`), and `95-referencias.tex:8` falsely describes it as `"texto limpio"`, contradicting its own `artifact.toml` on disk (`"The transcription carries visible errors. No editorial repairs or full image collation"`).
- **Concrete fix:**
  - Credit **`Inversiones San Juan Diego / Sabbatismus`** on every Sabbatismus citation (or once explicitly at the top of the Patristic/Doctor reference block if consolidated, and unambiguously in `synthesis/90-aparato.tex:12`, `95-referencias.tex:8-9`, and `homily/90-nota.tex:16`).
  - Add `OpenGreekAndLatin/csel-dev (Universidad de Leipzig)` to Ambrose *Apologia David altera* CSEL 32.2 across all three editions.
  - Add `Corpus Corporum (Universidad de Zúrich)` and the Latin Wikisource URL to Augustine *Enarrationes in Psalmos*; add the Madrid 1893 imprint and Spanish Wikisource URL to Díaz de Beyral, and delete the inaccurate phrase `"texto limpio"` from `95-referencias.tex:8`.

---

## Important Findings (`I1`–`I8`)

### `I1` — `sections/synthesis/30-temas.tex` Recaps the Three Lanes Instead of Following the Movement of the Mass and Omits 4 of 13 Inventoried Units

- **Location:** `sections/synthesis/30-temas.tex:9-34`
- **Issue:** `guidance/liturgy/propers-three-documents.md` requires the concise study's `themes` section to walk through the Mass in an order the reader can track rather than recapping interpretive lanes, and `guidance/liturgy/postconciliar-propers.md` requires every inventoried unit to belong to a functional grouping or be identified as an independent/optional strand. Instead, `30-temas.tex` partitions the section by lane:
  - `1. Una estirpe de pecadores y el juramento inquebrantable a David` (Lane 1: Sal 88 + Hch 13 + Mt 1,1-17)
  - `2. Las bodas de Sión, la Virgen desposada y el esposo justo` & `3. El nombre nuevo de Jesús...` (Lane 2: Is 62 + Mt 1,18-25)
  - `4. De la vigilia vespertina al pan del cielo y a la gloria matutina` (Lane 3: Entrance Antiphon + Alleluia + Offerings + Communion — placing the Entrance Antiphon last!).
  - Worse, **4 of the 13 inventoried units** from `10-inventario.tex` are completely absent from `30-temas.tex`: **Oración colecta** (*Deus, qui nos redemptionis*), **Prefacios I–III / *Communicantes***, **Oración después de la Comunión** (*Da nobis*), and **Bendición solemne n. 2**.
- **Concrete fix:** Reorganize `30-temas.tex` into 3–4 thematic movements following the actual progression of the Vigil Mass (e.g., (1) Ritos iniciales: *Hodie scietis*, *Gloria*, Oración colecta; (2) Liturgia de la Palabra — promesa nupcial y promesa davídica: *Is 62*, *Sal 88 (89)*, *Hch 13*, *Crastina die*; (3) Evangelio — genealogía y hogar virginal: *Mt 1, 1-25* / *18-25*; (4) Liturgia Eucarística y conclusión: *Tanto nos*, Prefacios I–III / *Communicantes*, *Revelabitur*, *Da nobis*, Bendición solemne n. 2), preserving the ≤120-word paragraph ceiling and ≤2 consecutive prose paragraphs rule.

---

### `I2` — `sections/homily/10-homilia.tex` Contradicts `90-nota.tex`'s `ustedes` Claim and Contains a Banned Life-Inventory Opening & Stock Clichés

- **Locations:**
  - `sections/homily/90-nota.tex:4`
  - `sections/homily/10-homilia.tex:4,6,12,18,24`
- **Verbatim quotes & findings:**
  - `90-nota.tex:4` claims: `Emplea el registro pastoral natural en segunda persona del plural (\emph{ustedes}) propio del español estadounidense`. Yet across all 1,541 spoken words of `10-homilia.tex`, `ustedes` appears **only once** inside a third-person singular subject (`Cuando alguno de ustedes siente...`, line 12). Every direct congregational verb in the homily uses first-person plural `nosotros` (`traemos`, `sabremos`, `contemplaremos`, `acojamos`, `entremos`, `nuestras familias`). Either revise the homily to genuinely address the congregation in pastoral `ustedes` (e.g., mixed naturally with liturgical `nosotros` where the preacher stands with the assembly) or describe the homily's actual `nosotros` / inclusive-pastoral voice honestly in `90-nota.tex:4`.
  - `10-homilia.tex:4` opens with a textbook relatable life-inventory list (`el cansancio de las últimas semanas, el apuro de los preparativos, el trabajo de todo un año y, en muchos hogares, el recuerdo silencioso de quienes ya no se sientan a nuestra mesa o de heridas familiares que cuesta nombrar`), violating `guidance/liturgy/propers-three-documents.md` & `guidance/editorial.md`.
  - `10-homilia.tex:6` sets up a strawman contrast (`Si uno pensara que la Navidad es un cuento suave diseñado para hacernos olvidar...`).
  - `10-homilia.tex:18` uses stock homiletic phrasing (`deja esta noche una lección urgente para nuestras familias` and `sella en la tierra`).
  - `10-homilia.tex:24` resorts to a world-vs-church cliché (`cuando la noche ya cubre nuestras calles y el mundo corre entre luces pasajeras y prisas que no alcanzan a llenar el alma`).
- **Concrete fix:** Open directly from the Vigil liturgy (*Hodie scietis* / the threshold of the evening of 24 December) rather than a list of holiday fatigue and family troubles; cut the strawman in line 6, the cliché `lección urgente` / `sella` in line 18, and the `luces pasajeras y prisas` contrast in line 24; harmonize the spoken register (`ustedes` / `nosotros`) with `90-nota.tex:4` while keeping the spoken length within ~1,450–1,650 words and updating the exact word count in `90-nota.tex:6`.

---

### `I3` — `instance/manifest.md` Silently Strips Fields from JSON Labelled `"Salida literal"`

- **Location:** `instance/manifest.md:32-36`
- **Issue:** Line 32 introduces the two JSON blocks as `Salida literal del motor de calendario (tools/tpt calendar-days)`. Running `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-24 --format json` and `--date 2026-12-25 --format json` on disk returns both a top-level `"advisory"` string (`"Calendar-day resolution records one provisional 2026-12-24 day row; confirm against the published USCCB Ordo before relying on it."`) and `"lectionary":{"note":"...","sunday":"B","weekday":"I"}`. `instance/manifest.md:34,36` silently deleted both `"advisory"` and `"lectionary.note"` while presenting the edited JSON as literal verbatim output. (`ranked: false, appointed: null` on 2026-12-25 is faithfully recorded.)
- **Concrete fix:** Paste the exact, unedited JSON returned by `tools/tpt calendar-days` for both `2026-12-24` and `2026-12-25` (including `"advisory"` and `"lectionary.note"`), matching the `"Salida literal"` claim.

---

### `I4` — Unbound Controlling Liturgical Authorities (`IGMR`, `OLM 65/66/69/80`, `USCCB Calendar 2027`, Gap Comparisons), Missing `OLM n. 80`, and Unextracted `IGMR n. 65`

- **Locations:** `research/source-bindings.toml`, `sections/20-textos-senalados.tex:65`, `sections/30-comentario-detallado.tex:87`, `sections/80-resolucion-liturgica.tex:11-32`, `propers/verified.md:29`
- **Issue:**
  1. **Missing `OLM n. 80`:** `src/sources/works/roman-missal/ordo-lectionum-missae/.../praenotanda-80.toml` (*Circa formam longiorem vel breviorem*) is registered on disk and directly governs the pastoral choice between the long Gospel (`Mt 1, 1-25`) and the short Gospel (`Mt 1, 18-25`), yet the study never cites or binds `OLM n. 80` (even in `80-resolucion-liturgica.tex:27`, `pc-s05-vigil-gospel-form`, or `30-comentario-detallado.tex:87`!).
  2. **Unbound controlling passages relied upon in prose/tables:** `research/source-bindings.toml` binds only `IGMR 54, 77, 89, 90, 365 d` and `OLM 77`, omitting registered on-disk passages explicitly cited throughout `20-`, `30-`, `80-`, `95-`, and `propers/verified.md`: `IGMR 48, 51, 53, 61, 62, 64, 68, 74, 79, 87, 364, 365 a–c`; `OLM Praenotanda 65, 66, 69`; `USCCB Calendar 2027` (`christmas-handbook-pc-christmas-time-2026-2027`, `principal-celebrations-and-cycles`); and the three gap-campaign comparison passages (`entrance-antiphon-comparison`, `gospel-acclamation-comparison`, `communion-antiphon-comparison`).
  3. **Unextracted `IGMR n. 65` cited:** `sections/20-textos-senalados.tex:65` and `propers/verified.md:29` cite `IGMR n. 65` for the homily, but `65.toml` does not exist in `src/sources/works/roman-missal/igmr/editions/` (just like `137` and `346`).
- **Concrete fix:** Bind `OLM Praenotanda 65, 66, 69, 80`, the cited `IGMR` passages (`48, 51, 53, 61, 62, 64, 68, 74, 79, 87, 364, 365 a–c`), the `USCCB Calendar 2027` passages, and the 3 gap-campaign comparisons in `source-bindings.toml` and `source-dispositions.toml`; cite `OLM Praenotanda n. 80` explicitly on the long/short Gospel choice (`30-`:87, `80-`:27, `instance/manifest.md`); remove the unextracted `IGMR n. 65` citation from `20-textos-senalados.tex:65` and `propers/verified.md:29` (or note it honestly as unextracted locally).

---

### `I5` — Unbound and Unused Patristic / Rubrical Loci Across All Three Editions

- **Locations:**
  - `sections/40-interpretacion-genealogia-davidica.tex:52`
  - `sections/50-interpretacion-misterio-nupcial.tex:36`
  - `sections/95-referencias.tex:8-9`
  - `sections/synthesis/40-comentario.tex:43`
  - `sections/synthesis/90-aparato.tex:11`
  - `sections/homily/90-nota.tex:10`
- **Specific mismatches verified on disk:**
  1. **Augustine, *De consensu evangelistarum*:** Only `2-8-13` is bound in `source-bindings.toml:551`. Yet `40-`:52 cites `II, 2--7` (for content actually found inside `2-8-13`!), `50-`:36 & `synthesis/40-`:43 cite `II, 2` (mediated via Aquinas `ST` III, q. 29, a. 2, not directly inspected), and `95-referencias.tex:8` prints `II, 2--17` (`II, 14–17` is neither bound nor cited anywhere in prose!).
  2. **Unbound mediated citations presented as direct citations:** `50-`:36 cites `san Agustín (De consensu evangelistarum II, 2; De nuptiis et concupiscentia) y de san Ambrosio (In Lucam II)` directly, though none of those three loci are bound or listed in `95-referencias.tex` (they appear only as references inside Aquinas `ST` III, q. 29, a. 2).
  3. **Listed in `95-referencias.tex` but NEVER cited in `main.tex` prose:** Cyril of Alexandria `Commentarius in Isaiam III, 4, 19` (also unbound—only `3-4-20` is bound), Aquinas `ST III, q. 31, a. 3` (also unbound), Chrysostom `Homiliae in Matthaeum II`, and Augustine `Enarrationes in Psalmos 88 (89), §§5, 26--27, 29`.
  4. **Listed in `synthesis/90-aparato.tex:11` but NEVER cited in `synthesis` prose:** `IGMR nn. 48, 79, 87, 137`.
  5. **Listed in `homily/90-nota.tex:10` but unused in `homily/10-homilia.tex`:** `IGMR nn. 68, 90` (neither the Creed nor the Solemn Blessing is mentioned in the homily).
- **Concrete fix:** Correct `40-`:52 to `De consensu evangelistarum II, 8--13`; qualify `50-`:36 & `synthesis/40-`:43 explicitly as `citados por santo Tomás en ST III, q. 29, a. 2` (or bind the direct passages); prune every unused locus from `95-referencias.tex`, `synthesis/90-aparato.tex`, and `homily/90-nota.tex` so the reference lists match actual body usage 1:1.

---

### `I6` — Pervasive Audit/Workflow Jargon, Banned Spanish AI Metaphors, Self-Narration, and Compiler-Intent Framing

- **Locations & verbatim hits (violating `guidance/editorial.md`, `workflows/fragments/proper-study/spanish-authoring-es.md`, and `workflows/fragments/proper-study/review-es.md`):**
  1. **Audit / pipeline jargon in reader-facing body prose:**
     - `retenido` / `retenidas` / `retenidos` (rights-workflow jargon, **16+ occurrences** in reader prose): `10-apertura.tex:16,24,26,27`; `20-textos-senalados.tex:4,24,92,110,115`; `30-comentario-detallado.tex:121,147`; `synthesis/10-inventario.tex:9,19,20`; `synthesis/40-comentario.tex:59`; `90-alcance.tex:7`; `95-referencias.tex:5`. (Replace in body prose with natural Spanish: `no se reproduce aquí por derechos de autor` / `se consulta en el Misal de altar`.)
     - `colacionados`: `20-textos-senalados.tex:4` (`testigos históricos colacionados` — replace with `ediciones históricas de dominio público` / `cotejadas`).
     - Internal schema term `no portador` / `no portadores` (literal calque of `carrying_authors`): `40-interpretacion-genealogia-davidica.tex:40,52`; `synthesis/40-comentario.tex:21`; `90-alcance.tex:13`; `95-referencias.tex:10`. (Replace with plain Spanish: `testimonio histórico complementario` / `fuente auxiliar`.)
     - Textual-criticism term of art `testigos` used heavily in body prose for Fathers/editions: `20-`:4, `30-`:90, `40-`:52, `70-`:17, `synthesis/40-`:21,61. (Use `Padres`, `autores`, `manuscritos`, or `ediciones`.)
  2. **Banned AI clichés & stock Spanish metaphors:**
     - `teje` (`50-`:4), `entretejen` (`synthesis/40-`:5)
     - `nudos históricos` (`synthesis/40-`:21), `punto de sutura` (`synthesis/40-`:61)
     - `cierra el círculo` (`50-`:60), `ancla` (`70-`:31), `itinerario` (`60-`:6), `sella` (`30-`:143, `homily/10-`:18)
  3. **Self-narration & compiler-intent framing:**
     - `30-comentario-detallado.tex:3`: `no constituyen una colección dispersa de citas navideñas, sino una progresión litúrgica rigurosamente ordenada` — directly violates `guidance/editorial.md` ("The formulary is a compilation, not a composition with a single designer's intent").
     - `10-apertura.tex:8`: `que guían todo este estudio`
     - `70-comparacion.tex:17`: `que estas páginas mantienen abiertamente a la vista`
     - `90-alcance.tex:7`: `en estas páginas`
     - `synthesis/40-comentario.tex:5`: `este comentario reúne las tres líneas interpretativas`
- **Concrete fix:** Do a focused Spanish prose pass removing every occurrence above, replacing workflow/audit jargon with idiomatic ecclesiastical Spanish, removing self-referential work-as-subject phrases, and recasting `30-comentario-detallado.tex:3` to describe the texts as received in the Vigil formulary rather than attributing a "rigorously ordered progression" to a compiler.

---

### `I7` — Unexpanded First-Use Acronym (`PL`) in `main.tex` and Missing Dual Psalm Numbering in `synthesis/40-comentario.tex`

- **Locations:**
  - `sections/30-comentario-detallado.tex:35` vs `sections/30-comentario-detallado.tex:47`
  - `sections/synthesis/40-comentario.tex:73`
- **Issue:**
  - In `main.tex`, `PL` first appears unexpanded at `30-comentario-detallado.tex:35` (`cotejado con PL 24`) twelve lines before it is expanded at line 47 (`\work{Patrologia Latina} [PL], vol.~37`). (All other major acronyms — `IGMR`, `OLM`, `NUALC`, `USCCB`, `CEM`, `CEPL`, `LXX`, `PG`, `CSEL`, `ST` — are properly expanded on first use across `main`, `synthesis`, and `homily`.)
  - `sections/synthesis/40-comentario.tex:73` prints `san Agustín, \work{Enarr. in Ps.} 88, §§16--17` without dual numbering `(89)` (every other psalm citation in all three editions preserves `Sal 88 (89)`).
- **Concrete fix:** Move the first-use expansion `\work{Patrologia Latina} [PL]` to `30-comentario-detallado.tex:35` (and leave plain `PL 37` at line 47); change `Enarr. in Ps. 88, §§16--17` to `Enarr. in Ps. 88 (89), §§16--17` in `synthesis/40-comentario.tex:73`.

---

### `I8` — Unverified Rubric Detail for Solemn Blessing n. 2 (`con triple aclamación «Amén»`) and Raw `.json` API URLs in Reader Reference Lists

- **Locations:**
  - `sections/30-comentario-detallado.tex:147`
  - `sections/95-referencias.tex:8,10` (10 raw `.json` URLs)
  - `sections/synthesis/90-aparato.tex:12-13` (10 raw `.json` URLs)
  - `sections/homily/90-nota.tex:16` (3 raw `.json` URLs)
- **Issue:**
  - `sections/30-comentario-detallado.tex:147` asserts `Al permitir esta bendición solemne con triple aclamación «Amén»`, a structural detail not verified in any extracted source on disk (`IGMR 90` does not state this, and Solemn Blessing n. 2 is withheld/unextracted).
  - Across all three reference lists, 10 Sophia Scriptura citations link readers to raw machine-readable JSON API endpoints (`https://sophiascriptura.com/data/idx/text/*.json`) instead of human-readable reading URLs (`/fathers/.../read/`), even while Cyril, Chrysostom, and Theodoret in the very same lists use human-readable `/fathers/.../read/` URLs.
- **Concrete fix:** Delete `con triple aclamación «Amén»` from `30-comentario-detallado.tex:147`; replace all raw `/data/idx/text/*.json` links in `95-referencias.tex`, `synthesis/90-aparato.tex`, and `homily/90-nota.tex` with the corresponding human-readable Sophia Scriptura work/reading URLs (verifying each against its `edition.toml` / `artifact.toml` metadata).

---

## Minor / Polish Findings (`P1`–`P6`)

- **`P1` — Inconsistent `CC BY-SA 4.0` tag in Sabbatismus witness headers:** `sections/30-comentario-detallado.tex:17,35,81,94,105` print `(trad. Sabbatismus)` without `CC BY-SA 4.0`, whereas `40-`, `50-`, `60-`, and `synthesis/40-` consistently include `CC BY-SA 4.0`. Add `CC BY-SA 4.0` (and `Inversiones San Juan Diego / Sabbatismus` on first occurrence) for consistency.
- **`P2` — Spelling drift on Jerome's Hebrew transcription (`Ephesi-ba` vs `Epesi-ba`):** Jerome `PL 24`, Sabbatismus (`17-62-4` L1442), `research/scope.md`, and `research/interpretations.md` spell `Epesi-ba`, while `sections/30-comentario-detallado.tex:33`, `sections/synthesis/40-comentario.tex:27`, and `research/production-review.md:22` print `Ephesi-ba`. Standardize to `Epesi-ba`.
- **`P3` — Punctuation drift on Latin antiphons (`20-` vs `30-`/`60-`):** `sections/20-textos-senalados.tex:14,100` uses commas (`salvabit nos, et mane`, `gloria Domini, et videbit` per `propers.yaml`), while `sections/30-comentario-detallado.tex:7,127` and `sections/60-interpretacion-vigilia-a-gloria.tex:4,40` use colons (`salvabit nos: et mane`, `gloria Domini: et videbit` per Pustet 1862). Standardize across sections.
- **`P4` — Second-person grammatical inconsistency in `own-rendering` blocks:** `gregory-nyssa-moysis-2-367` (Greek `Νοεῖς`, 2sg), `ambrose-mysteriis-53` (Latin `quaeris`, 2sg), and `augustine-enarr-88-16-17` (Latin `gaudeas`/`tuum`/`te`, 2sg) shift 2nd-person singular Latin/Greek into plural `ustedes`, while `augustine-sermo-185-1` and `augustine-enarr-88-4` preserve 2nd-person singular `tú`. Standardize to faithful singular `tú` where the Latin/Greek original is 2nd-person singular (preserving `ustedes` where the original is 2nd-person plural).
- **`P5` — Homily capitalization & reference polish:** `sections/homily/10-homilia.tex:16` prints lowercase `Los santos padres` (capitalize `Los santos Padres` to match `main`/`synthesis`); line 6 `las lecturas que la Iglesia escogió` reads mildly like editorial-intent narration (prefer `las lecturas que resuenan esta tarde de Nochebuena`). Expand `Creative Commons` once before `CC0` / `CC BY-SA` in each standalone edition, and add Corpus Thomisticum editorial credit (`Enrique Alarcón`, sobre el texto de `Roberto Busa SJ`) on the Aquinas entries in `95-referencias.tex:9` and `synthesis/90-aparato.tex:12`.
- **`P6` — `research/production-review.md` self-audit contains inaccurate clean-bill assertions:** Line 13 claims `ZERO reconstructions` (falsified by `B2`), line 14 repeats the swapped incipit `Tanto nos, quaesumus, Domine` (falsified by `B3`), line 22 repeats `Ephesi-ba` (`P2`), line 25 claims `0 banned AI/editorial/audit terms` and `full first-use acronym expansion` (falsified by `I6`, `I7`), and line 61 cites `source_dispositions(..., metadata_only=True)` rather than the full `--mode source` check. Refresh `production-review.md` after remediating `B1`–`B8` and `I1`–`I8`.

---

## Verified Clean / What Passed on Disk

To avoid unnecessary rework during remediation, the following areas were audited directly against `src/sources/` and passed cleanly:

1. **Automated disposition & state-inflation checks:**
   - `python3 scripts/_proper_study.py source-dispositions --provider gemini --document liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-vigil --mode source` exited `0`.
   - All 92 `research/source-bindings.toml` records were verified against disk for `states` inflation (`verified` vs `inspected`): **0 inflated states**.
   - `tools/check-content-preflight` passed all checks on `--edition leaf` and `--edition research` (covering `bindings-valid`, `chronology-record-current`, `chronology-annotations-current`, `chronology-claims-supported`, `citation-format`, `english-leakage`, `identifiers-resolve`, `quotation-sources`, `relation-coverage`, `restricted-not-reproduced`, `spanish-verb-forms`, `structural-meta-labels`, `unquoted-not-quoted`).
2. **All 7 Torres Amat block quotations in `sections/20-textos-senalados.tex`:** Verified character-for-character against `src/sources/bibles/torres-amat/chapters/{Ex/16, Is/62, Ps/88, Acts/13, Matt/1, Is/40}.json` — **all 7 blocks are 100% verbatim exact** (including `Is 40, 5` and all historical 1884 orthography).
3. **All 12 `published-translation` patristic/doctor `spanishwitness` blocks (Sabbatismus & Díaz de Beyral):** Verified verbatim against tracked files on disk — **all 12 exact**.
4. **All 25 `own-rendering` patristic/doctor `spanishwitness` blocks:** Checked side-by-side against their tracked Latin/Greek originals on disk — **all 25 are genuinely direct Spanish translations from Latin/Greek** with zero English mediation and zero invented clauses. Specifically verified as accurate:
   - Ambrosiaster `q. 85` cleanly separated from Hilary/Jerome (does not mention Athaliah or Jezebel).
   - Ambrose *In Lucam* III, 1, 17, 30, 36; Gregory of Nyssa `PG 44, cols. 367–368`; Jerome *In Isaiam* XVII.62.4–5 & XI.40.3–5; Chrysostom *In Matthaeum* Hom. III (`τὴν φύσιν τὴν ἐκπορνεύσασαν`, not calling the Church a harlot), IV, V (restricted to `ἕως`, while Jerome/Aquinas carry `primogenitus`); Eusebius `q. 1` (verified on disk to cite Ignatius of Antioch) & `q. 4`; Theodoret 553 Three Chapters censure properly distinguished from his Psalter commentary.
5. **Core U.S. Hispanic Postconciliar conventions & boundaries:**
   - **Zero** *vosotros* / *vuestro* / *os* forms in own Spanish prose and all 25 `own-rendering` blocks (appearing only inside verbatim 1884 Torres Amat and historical published translations).
   - **Zero** 1962 Mass-part leakage (`poscomunión`, `secreta`, `introito`, `epístola` for Second Reading).
   - Consistent U.S. Hispanic expansion **`Instrucción General del Misal Romano (IGMR)`** (zero `Ordenación`).
   - Exact **NUALC** rank (`Parte I, n. 2`), exact **Mexican *Leccionario* responsorial-psalm caveat**, consistent **offline `bible.usccb.org/es` boundary**, and **14/14 branch IDs** in `80-resolucion-liturgica.tex` matching `instance/manifest.md` 1:1.
6. **Concise study & homily structural strengths:**
   - `synthesis/40-comentario.tex` genuinely interleaves the three interpretations around four shared exegetical/liturgical questions (not lane-by-lane recaps).
   - `synthesis/30-temas.tex` meets the paragraph-length ceiling (max 112 words, all ≤120 words) and never exceeds two consecutive prose paragraphs.
   - `homily/10-homilia.tex` is exactly **1,541 spoken words** (matching `homily/90-nota.tex:6` exactly), with **zero** lectern imperatives (`Escuchen`, `Miren`, `Fíjense`, `Piensen`), **zero** Q&A fragments, **zero** Communion-in-the-hand assumptions, and **zero** modern Spanish Scripture quotes in `«...»`.
