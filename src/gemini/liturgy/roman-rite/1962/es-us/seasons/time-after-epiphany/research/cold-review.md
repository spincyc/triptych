# Independent Blind Native `es-US` Cold Review: *Vivir el Tiempo después de Epifanía* (1962 Roman Rite)

- **Target leaf:** `src/gemini/liturgy/roman-rite/1962/es-us/seasons/time-after-epiphany/`
- **Review date:** 2026-12-28
- **Reviewer stance:** Independent blind native U.S. Hispanic Catholic (`es-US`) cold review against `guidance/editorial.md`, `guidance/liturgy/roman-1962-seasonal-handbooks.md`, `guidance/liturgical-text-publication-policy.md`, `guidance/liturgy/calendar-computation.md`, `workflows/fragments/proper-study/spanish-authoring-es.md`, `workflows/fragments/proper-study/review-es.md`, `src/sources/inventories/liturgical-terms-es-us-v1.toml`, primary witnesses under `src/sources/`, `tools/calendar-days`, `tools/tpt check-content-preflight`, and the rendered web Markdown (`.scratch/lane-1962-after-epiphany-es/web-verified/.../time-after-epiphany.md`) and PDF preview pages. No files under `src/gpt/`, `src/claude/`, `postconciliar/`, or Gemini's English 1962 seasonal handbook were consulted.
- **Overall Verdict:** **`REVISE`** (6 Blocking findings `B1`–`B6`; 6 Advisory findings `A1`–`A6`).

---

## Executive Summary

This is an impressive, deeply researched, genuinely Catholic U.S. Spanish (`es-US`) seasonal handbook (~32,150 TeX words across 16 sections; 40,779 rendered words in Markdown). Its 1962 Missal Collect texts and page citations, Gregorian calendar computations for 2026–2036 and 2020–2120, Candlemas and Conversion of St. Paul rubrics, Compline-only Marian antiphon transition, Torres Amat and Sabbatismus verbatim fidelity, direct Greek/Latin patristic translations, and warm *ustedes* Catholic insider voice are unusually strong.

However, independent verification against primary sources in `src/sources/` and the rendered web Markdown uncovered **six blocking defects (`B1`–`B6`)** that must be corrected before publication:

1. **`B1`** — Shifted Roman Breviary Matins Pauline Epistles across Sundays II–VI in Appendix A (off by one to two weeks, omitting 1–2 Timothy, Titus, Philemon, and Hebrews) plus an inaccurate claim in Chapter 1 that St. Bede provides Sunday Matins homilies in this season.
2. **`B2`** — Three calendar/rubrical errors in Appendix A (`90-recorrido-diario.tex`): an impossible `11--17 feb.` window for the Sixth Sunday after Epiphany (max is 15 Feb), a broken `8 al 21 feb.` range for *Santa María en sábado III* (omits Saturday 3 Feb and includes 8–12 Feb, which are all III-class feasts), and a direct contradiction of Chapter 5 claiming 14–17 Jan can be green ferias taking *In excelso throno* (14–17 Jan are always III-class feasts).
3. **`B3`** — Five raw Markdown backticks (`` `P` ``, `` `P = 28` ``, `` `P - 24` ``, `` `P = 23` ``) inside LaTeX in Chapter 8 (`08-quinto-y-sexto-domingos-y-domingos-reanudados.tex`), rendering as malformed double opening single quotes (`‘P‘`, `‘P = 28‘`, `‘P - 24‘`, `‘P = 23‘`) in both Markdown and PDF.
4. **`B4`** — Incorrect *Codex Rubricarum* sub-letter citation (`RGBR 162 a` and `RGBR 220`, which govern **Sundays** only) applied to III-class feasts such as St. Scholastica (governed by `RGBR 169` and `RGBR 221`, Ordinary Office).
5. **`B5`** — Misattributed Durandus *Rationale* locus (`lib. VI, cap. 2, fol. 256v` actually discusses *Advent*, not Candlemas or Septuagesima) and an unbound, unverified theological attribution to St. Alphonsus Liguori in Chapter 9.
6. **`B6`** — Explicit audit/collation leakage (`cotejado palabra por palabra`, production/no-composition recitations, and a full methodology/rights `studyframe` placed inside Chapter 1), banned Spanish AI clichés and *lectura* collision (`luminosa lectura`, five uses of `luminoso/a`, `esculpió`, `claves`), book self-narration, and inline edition/page strings in body chapters.

None of these requires structural rewriting; all six can be repaired cleanly and surgically.

---

## Blocking Findings (`B1`–`B6`)

### `B1` — Shifted Roman Breviary Matins Pauline Epistle schedule (Sundays II–VI) and erroneous St. Bede Sunday homily attribution

- **Severity:** Blocking (factual / 1962 Breviary error)
- **Locations:**
  - `sections/90-recorrido-diario.tex`, Cuadro 1, lines 29–37 (rows for *Segundo Domingo* through *Sexto Domingo después de Epifanía*)
  - `sections/01-entrar-en-el-tiempo-despues-de-epifania.tex`, line 44
- **Evidence from primary witness (`Breviarium Romanum, Pars Hiemalis`, Pustet 1888, pp. 274–315; weekly *Incipit* sequence unchanged in 1962 per `RGBR 213` and `220 a`):**
  - The Roman Breviary assigns the Pauline Epistles in the weeks after Epiphany as follows:
    - **Semana I** (Dom. I después de Epifanía; anticipada al sáb. 12 ene. cuando el 13 ene. cae en domingo por `RGBR 213`): **1 Corintios** (*Incipit Epistola prima ad Corinthios*, p. 274).
    - **Semana II** (Segundo Domingo): **2 Corintios** (*Incipit Epistola secunda ad Corinthios*, p. 285).
    - **Semana III** (Tercer Domingo): **Gálatas** (desde el domingo, p. 294) y **Efesios** (en la segunda mitad de la semana, p. 299).
    - **Semana IV** (Cuarto Domingo): **Filipenses** (desde el domingo, p. 299), seguida de **Colosenses**, **1 Tesalonicenses** y **2 Tesalonicenses**.
    - **Semana V** (Quinto Domingo): **1 Timoteo** (desde el domingo, p. 307), seguida de **2 Timoteo**, **Tito** y **Filemón**.
    - **Semana VI** (Sexto Domingo): **Hebreos** (*Incipit Epistola ad Hebraeos*, p. 313).
  - In `90-recorrido-diario.tex` Cuadro 1, every Sunday from II through VI is shifted off by one or two weeks (`1 Cor 1--16` on II, `2 Cor 1--13` on III, `Gál 1--6` on IV, `Ef 1--6` on V, `Flp, Col o 1 Tes` on VI), omitting 1–2 Timothy, Titus, Philemon, and Hebrews entirely.
  - Furthermore, `01-entrar.tex` line 44 states: *«En los domingos, las homilías de san Agustín, san Jerónimo y san Beda comentan el mismo Evangelio proclamado en la Misa»*. Checked in Pustet 1888 (pp. 285–315), the III Nocturn Gospel homilies (Lesson III in 1962 under `RGBR 220 b`) for all five Sundays II–VI after Epiphany are exclusively **san Agustín** (Domingos II y V) and **san Jerónimo** (Domingos III, IV y VI); **san Beda** does not appear on any of these Sundays.
- **Required fix & plain Spanish rewrites:**
  - In `90-recorrido-diario.tex` Cuadro 1:
    - Segundo Domingo: `\textit{Maitines:} 2~Cor~1--13.`
    - Tercer Domingo: `\textit{Maitines:} Gál~1--6 y Ef~1--6.`
    - Cuarto Domingo: `\textit{Maitines:} Flp, Col y 1--2~Tes.`
    - Quinto Domingo: `\textit{Maitines:} 1--2~Tim, Tit y Flm.`
    - Sexto Domingo: `\textit{Maitines:} Hb~1--13.`
  - In `01-entrar.tex` line 44:
    > Al mismo tiempo, el \work{Breviarium Romanum} despliega en Maitines el curso de las cartas de san Pablo —desde la Primera y la Segunda a los Corintios hasta Gálatas, Efesios, Filipenses, Colosenses, Tesalonicenses, las epístolas pastorales y Hebreos, según la duración del invierno—. En los domingos del tiempo, las homilías de san Agustín y san Jerónimo comentan el mismo Evangelio proclamado en la Misa...

---

### `B2` — Calendar window errors and direct Jan 14–17 feria contradiction in Appendix A (`90-recorrido-diario.tex`)

- **Severity:** Blocking (computus & 1962 calendar errors directly contradicting body chapters)
- **Locations:**
  - `sections/90-recorrido-diario.tex`, line 35 (Cuadro 1, row *Sexto Domingo después de Epifanía*)
  - `sections/90-recorrido-diario.tex`, line 39 (Cuadro 1, row *Santa María en sábado III*)
  - `sections/90-recorrido-diario.tex`, lines 13 and 27 (step 3 and Cuadro 1, row *Misa del Primer Domingo*)
- **Verified evidence (Gregorian computus over all 35 common/leap Easters, `tools/calendar-days`, and `src/sources/calendars/roman-1962/propers.yaml`):**
  1. **Impossible dates for the Sixth Sunday (`line 35`):** prints `(II cl., verde; 11--17 feb. solo en 7 años de 2020--2120; casi siempre reanudado en nov.)`. Because the latest possible Septuagesima is 21 Feb (common year, Easter 25 Apr) or 22 Feb (leap year, Easter 25 Apr), the Sixth Sunday after Epiphany can only fall **11–14 February** in common years (and throughout 2020–2120) and at latest **15 February** in a leap year with Easter on 25 April (as Chapter 8, line 3 correctly states). It can **never** fall on 16 or 17 February.
  2. **Broken range for *Santa María en sábado III* (`line 39`):** prints `(IV cl., blanco; sáb. libres del 8 al 21 feb.)`. This both **omits Saturday 3 February** (which *is* a free Saturday for *Salve, sancta parens*, occurring 9 times in 2020–2120 — e.g. `2052-02-03`, confirmed via `calendar-days` and stated in Ch. 11 line 66 and App. A line 14) and **falsely starts on 8 February**, whereas 8–12 February are **never** free Saturdays (every date from 4 to 12 Feb is a III-class feast: John of Matha, Cyril of Alexandria, Scholastica, Lourdes, Seven Holy Founders).
  3. **False Jan 14–17 ferias (`lines 13 & 27`):** line 27 says `(IV cl., verde; ferias 14--17 ene. antes del II Dom., o vie. 18 ene. cuando 13 ene. es dom.)`, and line 13 says `si el 14--17 de enero es anterior al Segundo Domingo, se repite la Misa del Primer Domingo (In excelso throno, salvo que el 13 de enero haya sido domingo, en cuyo caso los días 14--17 son fiestas propias y el 18 de enero recibe In excelso throno)`. This directly contradicts Chapter 5 (`05-dias-iniciales.tex`, lines 7–13) and the 1962 calendar: **14–17 January are ALWAYS III-class feasts** (St. Hilary, St. Paul the Hermit, St. Marcellus I, St. Anthony Abbot) in every year, never IV-class green ferias! Across all 7 weekday possibilities for 13 January, **Friday 18 January (when 13 January falls on Sunday)** is the sole ferial day in the entire 1962 calendar that takes the green ferial Mass *In excelso throno* (when 13 Jan is Monday, 18 Jan is Saturday — *Santa María en sábado II*).
- **Required fix & plain Spanish rewrites:**
  - Line 35: `(II cl., verde; 11--15 feb.; solo en 7 años de 2020--2120, del 11 al 14 feb.; casi siempre reanudado en nov.)`
  - Line 39: `(IV cl., blanco; sáb. 3 feb. y sáb. libres del 13 al 21 feb.)`
  - Line 27: `(IV cl., verde; únicamente el vie. 18 ene. cuando el 13 ene. cae en domingo)`
  - Line 13: remove the erroneous `si el 14--17 de enero es anterior al Segundo Domingo...` clause and state simply: *«en las ferias libres sin fiesta de tercera clase (como el 18 y 19 de enero y los días 3 y 13--21 de febrero), de lunes a viernes se repite la Misa del domingo precedente en color verde (o, cuando el 13 de enero cayó en domingo, el viernes 18 de enero toma la Misa del Primer Domingo, \latin{In excelso throno})»*.

---

### `B3` — Raw Markdown backticks in LaTeX rendering as malformed quotes (`‘P‘`) in Chapter 8

- **Severity:** Blocking (rendering corruption in both Web Markdown and PDF)
- **Locations:** `sections/08-quinto-y-sexto-domingos-y-domingos-reanudados.tex`, lines 49, 51, 63, 64, and 65:
  - Line 49: `` (`P`, contando desde... ``
  - Line 51: `` Cuando `P` es mayor que veinticuatro ``
  - Line 63: `` (`P = 28`) ``
  - Line 64: `` como `P - 24` nunca excede de cuatro ``
  - Line 65: `` (`P = 23`) ``
- **Verified evidence:** In the generated web Markdown (`time-after-epiphany.md`), Pandoc converts LaTeX backticks into curly opening single quotation marks, printing literal **`‘P‘`**, **`‘P = 28‘`**, **`‘P - 24‘`**, and **`‘P = 23‘`** (and `pdflatex` likewise typesets two opening single quotes). Meanwhile `95-acerca-de-este-libro.tex` properly uses math mode (`$P=26$`), which renders cleanly as `*P* = 26`.
- **Required fix:** Replace all five backtick expressions with `$P$`, `$P = 28$`, `$P - 24$`, and `$P = 23$` (consistent with Appendix C).

---

### `B4` — Wrong `Codex Rubricarum` (`RGBR`) citations for III-class feasts (St. Scholastica)

- **Severity:** Blocking (rubrical citation error against `AAS 52`)
- **Locations:**
  - `sections/11-santos-de-febrero-lourdes-y-sabados-marianos.tex`, line 37 (`En el Breviarium Romanum de 1962, al tratarse de una fiesta de tercera clase, Maitines consta de un solo Nocturno de tres lecciones (RGBR 162 a)`)
  - `sections/03-como-roma-formo-el-tiempo-despues-de-epifania.tex`, line 38 (`conforme a las Rúbricas Generales del Breviario Romano (RGBR 162 a y 220), en los domingos después de Epifanía y en todas las fiestas de tercera clase (como santa Escolástica el 10 de febrero)...`)
  - `sections/95-acerca-de-este-libro.tex`, line 7 (lists `162, 169, 213, 220, 238--239 y 268`, omitting `221`) and `sections/99-referencias.tex`, line 9 (lists `RGBR 162 a, 213, 220, 221 a`, omitting `169`)
- **Verified evidence (`AAS 52`, pp. 625, 627, 634–635; verified in `rubricae-generales-breviarii-n-162-a.toml`, `n-220.toml`, and `n-221-a.toml`):**
  - `RGBR 162 a` governs strictly **all Sundays** except Easter and Pentecost (`dominicae omnes, praeter dominicas Paschatis et Pentecostes`), and `RGBR 220` governs strictly the **Sunday Office** (`In Officio dominicali`).
  - III-class feasts (such as St. Scholastica on 10 Feb) take the **Ordinary Office** (*Officium ordinarium*) of one Nocturn and three lessons under **`RGBR 169`** (AAS 52, p. 627) and **`RGBR 221`** (AAS 52, p. 635; where `221 a` gives Lessons I–II from Scripture and `221 b` gives Lesson III from the saint's life).
- **Required fix & plain Spanish rewrites:**
  - `11-santos-de-febrero.tex` line 37: replace `(RGBR 162 a)` with `(RGBR 169 y 221)`.
  - `03-como-roma-formo.tex` line 38: cite `(RGBR 162 a y 220 para los domingos; RGBR 169 y 221 para las fiestas de tercera clase)`.
  - Harmonize `95-acerca-de-este-libro.tex` line 7 (add `221`) and `99-referencias.tex` line 9 (add `169` and `221`).

---

### `B5` — Erroneous Durandus *Rationale* locus (`VI, 2`, on Advent) and unbound St. Alphonsus Liguori claim

- **Severity:** Blocking (source-locus error + unbound/unverified named-author theological claim)
- **Locations:**
  - `sections/99-referencias.tex`, line 32 (`Durando, Guillermo. Rationale divinorum officiorum, lib. VI, cap. 2 (ed. 1568 y Lyon: Tomus Secundus, 1612, fol. 256v; dominio público)`) and `research/scope.md`, line 21
  - `sections/03-como-roma-formo-el-tiempo-despues-de-epifania.tex`, lines 25 and 29
  - `sections/09-la-candelaria-purificacion-y-presentacion.tex`, line 59 (`Como subraya también san Alfonso María de Ligorio en su meditación sobre la Presentación, en aquel instante María no entregó únicamente dos palomas: ofreció al Padre eterno al Cordero mismo cuya sangre redimiría al mundo, aceptando ya en su corazón la espada anunciada por Simeón.`)
- **Verified evidence:**
  - Checking `src/sources/works/william-durandus/rationale-divinorum-officiorum/editions/1612-lyon-tomus-secundus/artifacts/vi.2-alleluia-checked-text-98dc544c/durandus-rationale-vi-2-alleluia.txt` reveals that **Book VI, Chapter 2 (`fol. 256v`) is about *Advent*** (`Sed quare Allelu-ja, non tacetur hoc tempore, cùm sit canticum lætitiæ, nam in aduentu est ieiunium...`), NOT Candlemas and NOT Septuagesima! In the bound 1568 composite witness (`ia-djvu-ocr-2bd5ccb5`), *De Purificatione* stands in Book VII (and *De Septuagesima* is Book VI, cap. 24). Citing `lib. VI, cap. 2, fol. 256v` for Candlemas and Septuagesima imports an Advent locus that does not support either claim in Chapter 3.
  - St. Alphonsus Liguori (`09-la-candelaria.tex` line 59) is completely absent from `research/source-bindings.toml`, `research/source-audit.md`, and `sections/99-referencias.tex`, and cites no work title or locus. Under `guidance/editorial.md` (§ "Evidence and claims"), named-author attributions must rest on an identified, verified locus.
- **Required fix:**
  - Verify the actual Septuagesima (*De Septuagesima*, VI, 24) and Purification (*De Purificatione*, VII, 7) passages in the bound 1568 Durandus artifact (`ia-djvu-ocr-2bd5ccb5`) and cite those verified loci in `99-referencias.tex` (and `research/scope.md`), removing the Advent `VI, 2` / `fol. 256v` binding and citation; if either claim is not verified in the 1568 Durandus text, narrow the attribution to the witness that actually states it (e.g., Dom Guéranger for the pre-1960 purple candle blessing).
  - For St. Alphonsus Liguori in `09-la-candelaria.tex` line 59, either acquire/bind the exact locus from *Las glorias de María* (or the Purification discourse) and list it in `99-referencias.tex`, or rewrite the sentence cleanly in the handbook's own theological voice grounded in Lc 2, 22–35 and the already-cited Fathers without the unverified attribution.

---

### `B6` — Audit/collation leakage on reader surfaces, Chapter 1 methodology box, banned Spanish AI clichés / *lectura* collision, self-narration, and inline edition/page clutter

- **Severity:** Blocking (violates `guidance/editorial.md` § "Reader-first structure", § "State the finding", § "Write to the reader with gravity and wonder", § "Natural, authentically Catholic Spanish prose (es-US)", and `workflows/fragments/proper-study/review-es.md`)
- **Locations & specific defects:**
  1. **Explicitly banned collation/audit leakage:**
     - `sections/92-oraciones-recibidas.tex`, line 7: `el Prefacio de la Santísima Trinidad cotejado palabra por palabra en la edición Mame de Tours de 1922, pp. 335--336` — explicitly banned by `review-es.md` (*verificado/cotejado palabra por palabra*).
     - `sections/01-entrar-en-el-tiempo-despues-de-epifania.tex`, lines 46–49 (`\begin{studyframe}`): inserts a full production/rights/collation manifesto into Chapter 1 (*«Al no disponerse en dominio público de un misal manual español de 1962 verificado... cotejada con el Missale Romanum de 1962, el de Tours (Mame, 1922) y el Breviarium Romanum de Ratisbona (Pustet, 1888)... sin componer ni traducir oraciones vocales nuevas»*), violating both *Reader-first structure* (work-wide rights/method bounds belong in *Acerca de este libro*) and *State the finding, not the process*. Moreover, the example Torres Amat gloss cited there (`«de los santos ó fieles»`) does not occur in this volume (real examples from this book include `«al Christo ó ungido del Señor»` in Lc 2, 26 or `«la palabra de Christo ó su doctrina»` in Col 3, 16).
     - `sections/92-oraciones-recibidas.tex`, line 3 and `sections/95-acerca-de-este-libro.tex`, lines 14 & 18: guardrail recitations (`sin componer ni traducir artificialmente oraciones vocales`; `se exponen en prosa analítica propia`) leak internal workflow vocabulary (`expuesto analíticamente` / no-composition rule) onto reader surfaces.
  2. **Banned Spanish AI jargon and *lectura* collision:**
     - `sections/08-quinto-y-sexto-domingos-y-domingos-reanudados.tex`, line 45: `¡Qué luminosa lectura para los días sencillos del invierno y del otoño!` — collides *lectura* (interpretation vs Mass reading) AND repeats the overused *luminoso/luminosa* tic, which appears **five times** in body prose (`02:7 progresión luminosa`, `02:21 cuadro luminoso`, `07:19 paradoja luminosa`, `08:45 luminosa lectura`, `11:3 ritmo luminoso`).
     - `sections/03-como-roma-formo-el-tiempo-despues-de-epifania.tex`, line 43: `Conocida la historia que esculpió estas semanas, pasemos ahora a la práctica diaria:` — synthetic *esculpir* cliché plus book self-narration (`pasemos ahora`).
     - `sections/07-cuarto-domingo-la-tempestad-calmada.tex`, line 41: `añade dos claves que la liturgia recogió` — AI cliché (`claves`).
  3. **Book self-narration & inline edition/page clutter in body chapters (01–12):**
     - Self-narration: `01-entrar.tex:20` (`según las reglas que examinaremos en el Capítulo 8`), `01-entrar.tex:46` (`En el recuadro siguiente se resume el criterio práctico... en todo el volumen`), `01-entrar.tex:52` (`Entremos ahora en la teología`), `02-el-senor.tex:33` (`que veremos en el Capítulo 3`), `03-como-roma.tex:43` (`pasemos ahora a la práctica diaria`), `10-santoral-de-enero.tex:61` (`a lo largo de todo este manual`).
     - Inline edition/publisher/page strings inside body prose and `spanishwitness` captions: `04-oracion-hogar.tex:11` (`ed. P. Silverio de Santa Teresa, Burgos, 1915, p. 169`), `09-la-candelaria.tex:49` (`Breviarium Romanum, Pustet, 1888, Lección VII, p. 469`), `10-santoral-de-enero.tex:23,25` (`1888, pp. 438--439`), `11-santos-de-febrero.tex:9,11,34,38,68,69` (`Pustet, 1888, pp. 463--464`, `p. 473`, `pp. 486--487`, `pp. [44]--[45]`, `pp. [45]--[46]`, `p. [41]`). Per `editorial.md` (§ "Cite like a book"), body prose and witness headers should give short author, work, and locus (*San Ambrosio de Milán, De Virginibus, Lib. I, cap. 2; traducción propia del latín*), leaving publisher, year, and page numbers to *Referencias* and Appendix B.

---

## Advisory Findings (`A1`–`A6`)

### `A1` — Bibliographic precision for St. Thérèse of Lisieux, Scripture abbreviation `Stg`, and one false friend (`asistir`)
- `sections/99-referencias.tex`, line 46: lists the French title *Histoire d'une âme* with the English translation edition `ed. T. N. Taylor, Londres: Burns and Oates, 1912` (*Saint Thérèse of Lisieux, the Little Flower of Jesus*). Clarify that Taylor 1912 is the English edition consulted, or cite the French original once bound.
- `sections/90-recorrido-diario.tex`, line 135: prints `Stg~1, 12--18` (a Protestant/RVR abbreviation not in `src/sources/inventories/liturgical-terms-es-us-v1.toml` `[[books]]`); change to Catholic Spanish `Sant~1, 12--18`.
- `sections/90-recorrido-diario.tex`, line 77: `para asistir a los presos` is a slight English calque (*assist*); prefer `para socorrer a los presos` or `para ayudar a los presos`.
- `sections/90-recorrido-diario.tex`, lines 65, 73, 115: suggestions to read St. Augustine's sermons on St. Vincent, the *Martirio de san Policarpo*, and St. Peter Damian's *Vida de san Romualdo* are warm and fitting, though adding verified short loci (e.g., *Martirio de san Policarpo*, cap. 9) or framing them cleanly as traditional hagiographical readings keeps the table's "usable locus" promise consistent.

### `A2` — Minor textual and orthographic consistency across Latin headers and quotes
- `sections/07-cuarto-domingo-la-tempestad-calmada.tex`, line 43 (`jeronimo-mt-8-24-26`): silently drops the editorial marker `(Vers. 26.)` from Sabbatismus's verbatim Spanish text. Restoring `(Vers. 26.)` or marking the omission keeps verbatim witness discipline spotless.
- `sections/92-oraciones-recibidas.tex`, line 620 (`torres-amat-lc-1-46-55`, Magnificat): ends without a period (`por los siglos de los siglos`), mirroring an absent period in Emendatio's TSV. Consider adding `[.]` or a final period so readers do not mistake it for accidental truncation.
- Standardize capitalization of *Salve, sancta parens* vs *Salve, sancta Parens* across `01-entrar.tex:44`, `03-como-roma.tex:39`, `11-santos-de-febrero.tex:19,69`, `90-recorrido-diario.tex:39`, and `92-oraciones-recibidas.tex:119`.
- Add a one-sentence note in Appendix C explaining that Breviary Latin texts preserve Pustet 1888's `coeli`/`coelorum`/`foecunda`/`eumdem` orthography alongside the 1962 Missal's `caelorum`/`fecunda`/`eundem`.

### `A3` — Reduce `formulario` repetitions in Chapter 8 and `Conviene...` sentence openers
- `formulario` / `formularios` appears 9 times in body prose (5 times in `08-quinto-y-sexto.tex`, lines 49–65). Replacing most occurrences with *la Misa* / *las Misas dominicales* improves read-aloud warmth per `spanish-authoring-es.md`.
- `Conviene recordar / evitar / conocer / contemplar` recurs five times across Chapters 1, 3, 5, 8, and 10; varying those openings will make the cadence even cleaner.

### `A4` — Fresh-reader walkthrough clarification on Monday 3 February after a Sunday Candlemas
- On **Monday 3 Feb 2031**, Appendix A Cuadro 2 says `Feria: Misa del domingo precedente`, which could momentarily confuse a reader into thinking they repeat Candlemas (2 Feb) rather than the displaced Fourth Sunday. Adding a short parenthetical on the 3 February row — `Misa del domingo precedente (del IV Domingo, incluso cuando el 2 de febrero cayó en domingo)` — makes the overlap route self-contained at the point of use.

### `A5` — Synchronize `research/scope.md` after fixing `B1`, `B4`, and `B5`
- Update `research/scope.md` line 21 to remove the erroneous `Rationale VI, 2` reference once `B5` is fixed, and note `RGBR 169` and `221` consistently across `research/calendar-verification.md`, `sections/95-acerca-de-este-libro.tex`, and `sections/99-referencias.tex`.

### `A6` — Let major patristic quotations have the last word
- Trim 2–3 brief restating sentences that echo a quotation the reader just finished — notably `01-entrar.tex` line 38 immediately after St. Augustine's *Tract. VIII, 1* on water-to-wine in the vines, and `06-tercer-domingo.tex` line 27 immediately after St. John Chrysostom's closing sentence on «a nadie».

---

## Verified Strengths (Independently Checked and Passed)

1. **1962 Missal rubrics & sanctoral details:** Conversion of St. Paul (no Creed under `RGMR 475 e`, Preface of Apostles, inseparable commemoration of St. Peter *sub unica conclusione* with no spurious `Per Dominum.`); Candlemas (II-class Feast of the Lord, white cope `RG 120 b`, weekday Creed `RGMR 475 c`, Sunday `475 a`, Nativity Preface `RGMR 484 a, 495`, omission of prayers at foot of altar `RGMR 424`, *Alleluia*/*Tract* alternation); Compline-only Marian antiphon switch (`RGBR 268`, 1 Feb / 2 Feb); resumed Sundays & `P = 23` (`RG 18`, zero pre-1955 Saturday anticipation); III-class saints yielded on Sunday (`RG 91` rows 15 & 24, `111 b`, `114`); Septuagesima Eve; St. Martina (`Eclo 51, 1-8. 12`), St. Scholastica (`2 Cor 10, 17-18; 11, 1-2`, p. 473), Our Lady of Lourdes (`Et te in Conceptione Immaculata`, p. 474); Egeria (`cap. 26`); *Benedictus* (`sicut locutus est`).
2. **Gregorian Computus:** 7-day Easter 25 Mar years (`2035`, `2046`, `2103`; `2108` distinguished as Easter 1 Apr, 15 days), leap-year 3rd-Sunday threshold (`31 March`, verified in `2024`), all five 0-Sunday Easter cases, all 11 worked rows `2026–2036`, and all 2020–2120 frequency counts verified 100% exact.
3. **1962 Latin Prayers & Appendix A/B completeness:** All 43+ Collects, conclusions, Missal page numbers, Candlemas prayers/chants, Trinity Preface, five Breviary hymns, two Marian antiphons, and *Dixit Dominus ad Adam* verified word-for-word against `propers.yaml`, Mame 1922, and Pustet 1888; 100% Appendix A → B coverage with disambiguated shared incipits; zero copyrighted Spanish hand-missal reproductions and zero invented Spanish vocal prayers.
4. **Primary-source & `spanishwitness` fidelity:** 43/43 `spanishwitness` blocks mapped 1:1 to `research/renderings.toml` (18 verbatim Torres Amat, 4 verbatim `published-translation` with full CC BY-SA 4.0 attributions, 21 direct Latin/Greek `own-rendering` blocks with zero English mediation and zero *vosotros* leaks).
5. **Authentic `es-US` Catholic prose & Web/PDF rendering:** Warm, reverent U.S. Hispanic Catholic *ustedes* voice, zero «Tiempo Ordinario» projection, clean stanza-separated hymns, zero raw TeX macros, zero empty `<th>`, all 11 calendar years `2026–2036` intact.

---

## 2026-12-28 Remediation Record

All six blocking findings (**B1–B6**) and all six advisory findings (**A1–A6**), plus one additional rubric-consistency cleanup (`RGMR 298` removed in Chapter 8 so resumed Sundays cite strictly bound `RG 18`), were repaired directly against primary witnesses in `src/sources/` and re-verified across all eight mandatory gates:

| ID | Summary of Remediation | Modified Files & Primary Verification |
|---|---|---|
| **B1** | Corrected Cuadro 1 Roman Breviary Matins Pauline Epistle cycle across Sundays II–VI (`II: 2 Cor 1--13`, `III: Gál 1--6 y Ef 1--6`, `IV: Flp, Col y 1--2 Tes`, `V: 1--2 Tim, Tit y Flm`, `VI: Hb 1--13`), expanded the Chapter 1 Pauline cycle summary, and removed St. Bede from Sunday Matins Gospel homilists (leaving strictly St. Augustine [II, V] and St. Jerome [III, IV, VI]). | `sections/90-recorrido-diario.tex`, `sections/01-entrar-en-el-tiempo-despues-de-epifania.tex` (verified against `Breviarium Romanum, Pars Hiemalis`, Pustet 1888, pp. 274–315). |
| **B2** | Corrected Sixth Sunday date window (`11--15 feb.; solo en 7 años de 2020--2120, del 11 al 14 feb.`), fixed *Santa María en sábado III* range (`sáb. 3 feb. y sáb. libres del 13 al 21 feb.`), and removed the contradictory claim that 14–17 Jan can be green IV-class ferias taking *In excelso throno* (`únicamente el vie. 18 ene. cuando el 13 ene. cae en domingo`). | `sections/90-recorrido-diario.tex` (verified against `tools/calendar-days` and `src/sources/calendars/roman-1962/propers.yaml`). |
| **B3** | Replaced all five raw backtick expressions (`` `P` ``, `` `P = 28` ``, `` `P - 24` ``, `` `P = 23` ``) with LaTeX math mode (`$P$`, `$P = 28$`, `$P - 24$`, `$P = 23$`) and removed the unbound `RGMR 298` reference so resumed Sundays cite strictly `RG 18`. Verified clean rendering (`*P*`, `*P* − 24`, `*P* = 23`, zero `‘P‘`, zero raw `$`, zero non-footer backticks) in both PDF and web Markdown. | `sections/08-quinto-y-sexto-domingos-y-domingos-reanudados.tex`. |
| **B4** | Corrected III-class feast Matins citations from Sunday-only `RGBR 162 a` / `220` to Ordinary-Office **`RGBR 169` and `RGBR 221`** across St. Scholastica, Chapter 3, Appendix C, Appendix D, and research notes. | `sections/11-santos-de-febrero-lourdes-y-sabados-marianos.tex`, `sections/03-como-roma-formo-el-tiempo-despues-de-epifania.tex`, `sections/95-acerca-de-este-libro.tex`, `sections/99-referencias.tex`, `research/scope.md`, `research/calendar-verification.md` (verified against `AAS 52`, pp. 625, 627, 634–635). |
| **B5** | Dropped the misattributed Advent Durandus binding (`vi.2-alleluia-checked-text-98dc544c`, fol. 256v) from `source-bindings.toml` (145 → **144** bindings), `source-audit.md`, `scope.md`, and `99-referencias.tex`; verified actual **1568 Durandus** loci (`ia-djvu-ocr-2bd5ccb5`) — **Lib. VI, cap. 24 (*De dominica Septuagesimae*)** for the 70-year Babylonian exile / silent harps and **Lib. VII, cap. 7 (*De Purificatione S. Mariae*)** for Candlemas wax/wick/flame symbolism (attributing pre-1960 purple candle-blessing vestments strictly to Dom Guéranger). Removed the unbound St. Alphonsus Liguori attribution in Ch. 9, rewriting the sentence cleanly in the handbook's own theological voice grounded in `Lc 2, 34--35`. | `sections/03-como-roma-formo-el-tiempo-despues-de-epifania.tex`, `sections/09-la-candelaria-purificacion-y-presentacion.tex`, `sections/99-referencias.tex`, `research/scope.md`, `research/source-audit.md`, `research/source-bindings.toml`. |
| **B6** | Removed `cotejado palabra por palabra` (`92`) and internal no-composition / analytical-prose guardrail recitations (`92`, `95`); replaced Ch. 1's rights/collation `studyframe` with a brief devotional reader guide citing a real Torres Amat gloss from this volume (`«al Christo ó ungido del Señor»` in `Lc 2, 26`) while keeping bibliographic/rights apparatus solely in Appendix C; eliminated `¡Qué luminosa lectura` (`08`), all 5 body-prose `luminoso/a` tics (`02`, `04`, `07`, `08`, `11`), `esculpió` (`03`), `claves` (`07`), all syllabus self-narration (`01`, `02`, `03`, `10`), and all inline edition/publisher/page clutter from body chapters and `spanishwitness` captions (`04`, `09`, `10`, `11`). | `sections/01`, `02`, `03`, `04`, `07`, `08`, `09`, `10`, `11`, `92`, `95`. |
| **A1** | Clarified St. Thérèse of Lisieux reference (`Histoire d'une âme`, consultada en la edición inglesa de T. N. Taylor, *Sœur Thérèse of Lisieux, the Little Flower of Jesus*, 1912) in `99`; corrected `Stg 1, 12--18` → **`Sant 1, 12--18`** and false friend `asistir a los presos` → **`socorrer a los presos`** in `90`; added `cap. 9` to *Martirio de san Policarpo* and framed traditional hagiographical readings cleanly in `90`. | `sections/99-referencias.tex`, `sections/90-recorrido-diario.tex`. |
| **A2** | Restored verbatim `(Vers. 26.)` in `jeronimo-mt-8-24-26` (`07`); closed Torres Amat's *Magnificat* with `[.]` (`92`); harmonized `\latin{Salve, sancta parens}` lowercase everywhere (`01`, `03`, `11`, `90`, `92`); added Pustet 1888 vs. 1962 Missal `coeli`/`caelorum` orthography note in Appendix C (`95`). | `sections/01`, `03`, `07`, `11`, `90`, `92`, `95`. |
| **A3** | Reduced repeated `formulario`/`formularios` in body prose (`02`, `03`, `08`, `11`) and varied `Conviene...` sentence openers (`03`, `08`, `10`). | `sections/02`, `03`, `08`, `10`, `11`. |
| **A4** | Added self-contained parenthetical `(del IV Domingo, incluso cuando el 2 de febrero cayó en domingo)` on the 3 February row in Appendix A Cuadro 2. | `sections/90-recorrido-diario.tex`. |
| **A5** | Synchronized `research/scope.md` and `research/calendar-verification.md` with repaired `B1`, `B4`, and `B5` references. | `research/scope.md`, `research/calendar-verification.md`. |
| **A6** | Trimmed restating closing sentences right after St. Augustine (*Tract. VIII, 1*, `01`) and St. John Chrysostom (*Rom. XXII*, `06`) so the Fathers have the last word. | `sections/01-entrar-en-el-tiempo-despues-de-epifania.tex`, `sections/06-tercer-domingo-el-leproso-y-el-centurion.tex`. |

---

## Post-Remediation Verification Receipts (All 8 Mandatory Gates Passed, Exit 0)

- **`tools/document-types refresh --leaf gemini/liturgy/roman-rite/1962/es-us/seasons/time-after-epiphany`:** PASS (exit `0`, `current`).
- **`tools/source-library validate --bindings src/gemini/liturgy/roman-rite/1962/es-us/seasons/time-after-epiphany/research/source-bindings.toml`:** PASS (exit `0`, **`144` bindings** valid).
- **`tools/document-schema check --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/time-after-epiphany --phase content --run-gates`:** PASS (exit `0`, zero drift).
- **`tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/time-after-epiphany`:** PASS (exit `0`; `bindings-valid`: 144/144; `quotation-sources`: 43/43; `references-used`: 27/27; `restricted-not-reproduced`: 12/144 restricted, none reproduced; `spanish-verb-forms`: 17 reader-facing files & 21 own renderings clean; `english-leakage`, `citation-format`, `house-voice`, `identifiers-resolve`, `unquoted-not-quoted` all clean).
- **`tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/time-after-epiphany`:** PASS (exit `0`, `1 canonical record(s), 0 inherited record(s)`).
- **`tools/print-document build --document publication:gemini/liturgy/roman-rite/1962/es-us/seasons/time-after-epiphany --out .scratch/lane-1962-after-epiphany-es/print`:** PASS (exit `0`; `time-after-epiphany--47fa4f752638ae3a.pdf`, **62 pages**, 0 LaTeX errors, 0 unresolved `??` cross-references, `D Referencias` present in `Índice`, clean Ch. 8 math rendering, final page holds closing bibliography + colophon with no orphan rights page).
- **`tools/web-edition --provider gemini --output .scratch/lane-1962-after-epiphany-es/web-verified liturgy/roman-rite/1962/es-us/seasons/time-after-epiphany`:** PASS (exit `0`; **40,525 rendered words** [`39,556` prose words]; SHA-256 **`dcdc6621f88c66ec974d54d3e91b782ac5b8228d915896e85c911c8dc8b64f47`**; 0 raw TeX macros, 0 empty `<th>`, 46/46 fragment links resolved across 16 anchors, all 11 calendar years `2026–2036` intact, 0 non-footer backticks, 0 raw `$`, clean stanza-separated hymns).
- **`tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/time-after-epiphany`:** PASS (exit `0`; `web-edition.toml` SHA-256 and word counts match the verified Markdown artifact byte-for-byte).
