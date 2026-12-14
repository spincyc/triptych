# Cold Review — Manual de Adviento del Rito Romano de 1962 (`es-US`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/1962/es-us/seasons/advent/`
- **Date:** `2026-12-13`
- **Reviewer:** Independent Cold Reviewer (zero authoring history on this leaf)
- **Target audience & register:** U.S. Hispanic Catholic Spanish (`es-US`, *ustedes*, zero *vosotros* outside verbatim historical quotes)
- **Verdict:** **`REPAIR REQUIRED`**

---

## Executive Assessment

The handbook's foundational architecture, pastoral warmth, native `es-US` Catholic prose, 1962 Latin collects/antiphons/hymns, calendar-configuration table, and web-edition conversion are strong. There is zero *vosotros* leakage in authored prose, zero invented Spanish vocal-prayer translations, zero English-mediated patristic block quotations, and accurate treatment of the 1962–1983 canonical transition on fasting, marriage closed times, and U.S. Dec 8 / Dec 12 pastoral context (including prudent deferral to diocesan notices without misstating Hawaii/Honolulu).

However, independent source-by-source, rubric-by-rubric, and build inspection identified **14 blocking findings** that must be repaired before publication: pre-1960 Breviary Second/Third Nocturn anachronisms that contradict Appendix C; several incorrect 1960 *Codex Rubricarum* citations and incomplete privileged-commemoration scopes; an impossible IV-class votive rubric for the *Missa Rorate* on Advent Saturdays; two calendar-date math errors in prose; a canonical attribution error in CIC 1917 c. 1252 § 2; missing CC BY-SA 3.0 / CC BY-SA 4.0 / CC BY 4.0 attributions paired with false Migne PL attributions for Latin Wikisource texts; `spanishwitness` quotation-fidelity and verse-range discrepancies; unrecorded modern-Spanish inline Scripture quotes contradicting the Torres Amat notice; an English false friend (`la oficina`), an ungrammatical date phrase (`entre hacia`), a polemical label (`Misa tradicional`) plus a defensive profile-guardrail leak; an unglossed `Alma Redemptoris Mater` missing its Spanish `Sentido` box in Appendix B; and print PDF defects (`Referencias` missing from `Índice`, 57 undefined `scit` font warnings, and 32+ badness-10000 table underfull warnings).

---

## Blocking Findings (`B1`–`B14`)

### 1962 Liturgy, Calendar & Canon Law

#### B1. Pre-1960 Breviary Second/Third Nocturn anachronisms imported into the 1962 Office (contradicting Appendix C) + verbatim duplicate St. Leo block
- **Locations:**
  - `sections/04-oracion-hogar-y-misericordia.tex:47`
  - `sections/06-primera-semana.tex:37`
  - `sections/08-tercera-semana.tex:37, 43, 46`
- **Issue:** Under the 1960 *Codex Rubricarum* (`RGBR nn. 162 a, 220 a–b`, `AAS 52, pp. 625, 634–635`) — which the handbook itself accurately cites in Appendix C (`sections/95-acerca-de-este-libro.tex:9`) — **all Sundays of Advent have a single nocturn of three lessons** (Lessons I–II from Isaiah; Lesson III from the Gospel homily, formerly Lesson VII). There is **no Second Nocturn**, **no Lesson VI of St. Leo**, and **no Third Nocturn** in the 1962 Sunday Office. Even the repository's own artifact metadata (`advent-primer-20261118-leo-ember-notice-checked-c2278eab/artifact.toml:21`) explicitly warns: *"UNDER THE 1960 RUBRICS THE SUNDAY SECOND NOCTURN IS NOT READ (R2, from AAS 52 nn. 162a, 220): this is a witness to Leo's text and to the pre-1960 Office, not to what the 1962 Office reads."*
  - `08:43` states in the present tense: *«Al concluir el segundo nocturno de los Maitines del domingo Gaudete, el Breviario lee la lección sexta tomada de san León Magno…»* — false for 1962. Moreover, `08:46` (`leon-ayuno-dic`) repeats word-for-word the exact same two sentences of St. Leo's *Sermo XIII* already quoted in `04:55–57` (`leon-sermo-13-pauperis`), violating `guidance/editorial.md`'s one-canonical-home rule.
  - `08:37` states: *«pasa al tercer nocturno de los Maitines de este domingo a través de la séptima homilía de san Gregorio Magno»* — in 1962 it is **Lesson III of the single nocturn** of Sunday Matins.
  - `04:47` states: *«sus sermones del décimo mes, que la Iglesia todavía lee en el Breviario durante el Adviento»* — inaccurate for the 1962 Breviary.
  - `06:37` writes *«en el tercer versículo del primer nocturno»* — since 1962 Sunday Matins has only one nocturn, *«en la primera lección de Maitines»* is clearer and avoids implying multiple nocturns.
- **Concrete fix:**
  1. In `04:47` and `08:43`, frame St. Leo's *Sermo XIII* / *Sermo 2 de jejunio decimi mensis* historically as part of the pre-1960 Roman Breviary (e.g., Pustet 1888, before the 1960 reduction of Sunday Matins to one nocturn under `RGBR nn. 162 a, 220`).
  2. In `08:46`, remove the two sentences already quoted verbatim in `04:56`, retaining only the Ember-week summons closing (*«El miércoles y el viernes ayunemos…»*) or cross-referencing Chapter 4 cleanly.
  3. In `08:37`, replace *«al tercer nocturno de los Maitines de este domingo»* with *«a la tercera lección de los Maitines de este domingo (RGBR n. 220 b)»*.
  4. In `06:37`, tighten *«en el tercer versículo del primer nocturno»* to *«en la primera lección de los Maitines»*.

#### B2. Incorrect 1960 *Codex Rubricarum* citations and incomplete privileged-commemoration rules
- **Locations:**
  - `sections/03-como-aprendio-la-iglesia-a-esperar.tex:68`
  - `sections/06-primera-semana.tex:53`
  - `sections/07-segunda-semana.tex:51`
  - `sections/09-temporas-de-invierno.tex:9`
  - `sections/10-cuarta-semana-y-grandes-antifonas.tex:69`
  - `sections/95-acerca-de-este-libro.tex:9`
  - `sections/99-referencias.tex:7`
- **Issue:** Primary verification against `AAS 52 (1960)` extracts in `src/sources/works/holy-see/acta-apostolicae-sedis/editions/volume-52-1960/passages/` shows multiple misattributed rubric numbers and truncated commemoration rules:
  1. `06:53` cites **`RGBR n. 162 a`** for omitting the *Te Deum* in Advent Matins. `RGBR n. 162 a` (`AAS 52, p. 625`) defines one-nocturn 3-lesson Sunday Matins; the *Te Deum* rubric is **`RGBR n. 237`** (`AAS 52, p. 637`).
  2. `09:9` cites **`RG nn. 110--111`** for St. Eusebius (16 Dec, III class) receiving an ordinary commemoration only at Low/Conventual Mass. Actual **`RG n. 110`** governs the inseparable commemoration of Sts. Peter and Paul! The rule for ordinary commemorations at Lauds and Low/Conventual Mass (and cap on II-class days) is **`RG n. 108`** and **`RG n. 111 c`**.
  3. `09:9` cites **`RG nn. 109 e, 111 a`** for Ember Days commemorated on St. Thomas Apostle (21 Dec, II class) and restricts it to *«en la Misa y en Laudes»*. Actual `RG n. 111 a` governs **I-class** days, not II-class feasts (**`RG n. 111 c`**); and because Ember Days and late-Advent ferias carry a **privileged** commemoration (`RG n. 109 e`), under **`RG n. 108`** the commemoration is made at **Lauds, Vespers (carrying *O Oriens*!), and all Masses** — not only Mass and Lauds. (Likewise in `10:69`, `RG n. 111 a` applies to the parenthetical IV Sunday omitting St. Thomas, whereas `RG nn. 108, 109 e, 111 c` govern St. Thomas commemorating the 21 Dec feria / Ember Day.)
  4. `07:51` states that when 8 Dec falls on the II Sunday of Advent, the Sunday receives *«una única conmemoración privilegiada en la Misa y en Laudes (RG nn. 15, 109 a y 111 a)»*. Under **`RG nn. 108, 109 a, 111 a`**, a privileged commemoration is made at **Lauds, Vespers, and all Masses** (not only Mass and Lauds).
  5. `95:9` cites **`RG nn. 15, 111 a`** for *«la ausencia de Primeras Vísperas en fiestas de santos de segunda clase»*. Neither `RG n. 15` (precedence of I-class Sundays and Immaculate Conception) nor `RG n. 111 a` (one privileged commemoration on I-class days) addresses First Vespers of II-class feasts. *(Note: this same mis-citation appears in `guidance/liturgy/roman-1962-seasonal-handbooks.md:145–146`; verify the exact First Vespers rubric in `AAS 52` before citing a number.)*
  6. `03:68` and `06:53` attribute *«sin Alleluia ni Tracto»* on Advent ferias to `RGMR n. 299`. Actual `RGMR n. 299` assigns the preceding Sunday's Mass to Advent ferias outside Ember Days; the omission of *Alleluia* (without Tract) is prescribed by the ferial rubrics of the *Proprium de Tempore* before each Advent Sunday's *Alleluia* (and the *RGMR* rules on graduals/tracts).
- **Concrete fix:** Correct each rubric citation above (`RGBR n. 237` in `06:53`; `RG nn. 108, 109 a, 111 a` + *"en todas las Misas, en Laudes y en Vísperas"* in `07:51`; `RG nn. 108, 111 c` and `RG nn. 108, 109 e, 111 c` + *"en todas las Misas, en Laudes y en Vísperas"* in `09:9`; clarify `10:69`; verify and replace `RG nn. 15, 111 a` in `95:9`; clarify `RGMR n. 299` vs ferial rubrics of the *Proprium de Tempore* in `03:68` and `06:53`), and sync the list of cited rubric numbers in `sections/99-referencias.tex:7` (removing misused `RG n. 110` and adding `RG n. 108`, `RG n. 111 c`, `RGBR n. 237`).

#### B3. Self-contradictory 1962 rubric calling *Missa Rorate* a "IV-class votive Mass" on Advent Saturdays
- **Location:** `sections/09-temporas-de-invierno.tex:49`
- **Issue:** Line 49 writes: *«Revestida de blanco en los sábados de Adviento en que las rúbricas permiten una Misa votiva de cuarta clase —nunca en el Sábado de Témporas ni en una fiesta de rango superior—»*. Under `RG n. 25 b` (`AAS 52, p. 600`) and `RG n. 91` row 25, every non-Ember Advent weekday through 16 Dec is a **III-class feria** (and 17–23 Dec and Ember Days are **II-class ferias**, row 18). Under `RGMR n. 387` (`AAS 52, p. 662`), *«Missa votiva IV classis est Missa votiva quae celebrari potest tantum diebus liturgicis IV classis.»* Because there are **zero IV-class days in Advent**, a IV-class votive Mass is **never** permitted on any Advent Saturday (see also `src/sources/calendars/roman-1962/rubrics.yaml:781–785`). Under 1962 rubrics, *Missa de S. Maria in sabbato I* (*Rorate*) can only be celebrated in Advent as a **III-class (or II-class) votive Mass** (`RGMR n. 384`, e.g., by legitimate indult or authorized III-class votive occasion on III-class Advent days through 16 Dec).
- **Concrete fix:** Rewrite `09:49` to state accurately that because Advent weekdays are III-class (through 16 Dec) or II-class (Ember Days and 17–23 Dec) ferias, IV-class votive Masses (`RGMR n. 387`) and the ordinary Saturday Office of Our Lady do not occur in Advent; consequently, the *Missa Rorate* is celebrated in Advent only when legitimate indult or a permitted III-class votive occasion allows it (`RGMR n. 384`), never on Ember Saturday or on a feast of higher rank.

#### B4. Calendar-date arithmetic errors in body prose
- **Locations:**
  - `sections/07-segunda-semana.tex:43`
  - `sections/90-recorrido-diario.tex:6`
- **Issue:**
  1. `07:43` reads: *«En el corazón de la Segunda Semana —o al final de la Primera, cuando el Adviento comienza el 27 o el 28 de noviembre— resplandece el 8 de diciembre…»*. This is **exact inverse** of the calendar arithmetic:
     - When Advent I = **27 Nov**, 8 Dec is **Thursday of Week II** (day 11); when Advent I = **28 Nov**, 8 Dec is **Wednesday of Week II** (day 10).
     - 8 Dec falls at the **end of Week I** when Advent I = **2 Dec** (Saturday 8 Dec, day 6) or **3 Dec** (Friday 8 Dec, day 5).
  2. `90:6` describes Tramo I as containing Week III days before 17 Dec: *«(entre cero y cinco días según la configuración del año…)»*. Checking all 7 configurations: when Advent I = 27 Nov, III Sunday is 11 Dec, yielding **6 days** before 17 Dec (Sun 11, Mon 12, Tue 13, Wed 14, Thu 15, Fri 16 Dec). The true range is **0 to 6 days** (0 days for Advent I = 3 Dec; 6 days for Advent I = 27 Nov).
- **Concrete fix:**
  1. In `07:43`, replace *«el 27 o el 28 de noviembre»* with *«el 2 o el 3 de diciembre»*.
  2. In `90:6`, replace *«entre cero y cinco días»* with *«entre cero y seis días»*.

#### B5. Canonical error attributing U.S. partial-abstinence indult on Ember Wednesdays/Saturdays to universal law in CIC 1917 c. 1252 § 2
- **Location:** `sections/05-penitencia-confesion-y-ley.tex:43`
- **Issue:** Line 43 writes: *«En 1962, el derecho universal vigente era el Codex Iuris Canonici de 1917. Bajo el canon 1252 (§§ 1, 2 y 4), las Témporas de invierno (miércoles, viernes y sábado tras el Tercer Domingo de Adviento) obligaban al ayuno y a la abstinencia (abstinencia completa el viernes; en miércoles y sábado de Témporas se permitía carne una vez al día en la comida principal)»*. Verified against `canon-1252-paragraph-2.toml` in `src/sources/works/`, universal law in `Can. 1252 § 2` prescribed **both full abstinence and fast on ALL three Ember Days** (*«Lex abstinentiae simul et ieiunii servanda est … et feriis Quatuor Temporum»*). Allowing meat once at the principal meal on Ember Wednesdays and Saturdays (*partial abstinence*) was a particular U.S. indult / 1951 U.S. bishops' uniform fast-and-abstinence regulation, **not** universal law under CIC 1917 c. 1252 § 2.
- **Concrete fix:** State accurately that universal law under CIC 1917 c. 1252 § 2 required both fast and abstinence on all three Ember Days (Wednesday, Friday, Saturday) and on the Christmas Vigil; either omit the unverified U.S. partial-abstinence detail or verify and cite the particular U.S. indult separately from universal law.

---

### Rights, Attribution & Quotation Fidelity

#### B6. Missing required CC BY-SA 3.0 / CC BY-SA 4.0 / CC BY 4.0 attributions AND false attribution of Latin Wikisource editions to Migne PL 76 & PL 24
- **Locations:**
  - `sections/07-segunda-semana.tex:17` (`gregorio-hom-6-1`)
  - `sections/09-temporas-de-invierno.tex:25` (`jeronimo-is-7-14`) and `09:79` (`gregorio-hom-20-1`)
  - `sections/95-acerca-de-este-libro.tex:20`
  - `sections/99-referencias.tex:27, 53, 57, 62`
  - `research/renderings.toml:407–415, 507–515, 557–565`
- **Issue:** Auditing all 196 bindings in `research/source-bindings.toml` against `artifact.toml` / `edition.toml` / `THIRD_PARTY.md` revealed **three licensed third-party works** whose mandatory license and contributor attributions are completely absent, and two of which are falsely cited as public-domain Migne editions:
  1. **St. Gregory the Great, *Homiliae in Evangelia* VI, VII, XX** (`07:17`, `08:37`, `09:79`, `99:53`, `renderings.toml:407–415, 557–565`): Bound to `edition.gregory-the-great.homiliae-in-evangelia.wikisource-web-2026-09-17` (`rights_status = "licensed"`, `license = "CC-BY-SA-3.0"`). Its `edition.toml` explicitly states: *"The source index explicitly lists its edition and source as unknown. This is a dated Latin electronic witness, not a certified Migne transcription"*, and `20.1-15-luke-3.toml` notes *"no PL 76 facsimile collation is claimed"* and specifies attribution: **`Gregorius Magnus and Latin Wikisource contributors, including Mizardellorsa, Homiliarum in Evangelia, CC BY-SA 3.0`** (cf. `THIRD_PARTY.md:301–314`). Yet `07:17`, `09:79`, `99:53`, and `renderings.toml` falsely label these passages as **`PL 76` / `Migne, Patrologia Latina, vol. 76, París, 1878; dominio público`** with zero Wikisource or CC BY-SA 3.0 attribution.
  2. **St. Jerome, *Commentarii in Isaiam* III on Is 7, 14** (`09:25`, `99:57`, `renderings.toml:507–515`): Bound to `passage.jerome.commentarii-in-isaiam.2025-03-14-wikisource-migne-book-3.isaiah-7-14` (`rights_status = "licensed"`, `license = "CC-BY-SA-4.0"`, rev. 229788, Latin Wikisource contributors after Corpus Corporum & Migne 1845). Cited in `99:57` only as `Migne, Patrologia Latina, vol. 24, 1865; dominio público` with zero Wikisource or CC BY-SA 4.0 attribution.
  3. **SBL Greek New Testament v. 1.2** (`99:27`): Bound to `artifact.society-of-biblical-literature.sbl-greek-new-testament.faithlife-v1.2-c4d241a.luke-main-102d65ec` (`rights_status = "licensed"`, `license = "CC-BY-4.0"`, Michael W. Holmes, © 2010 Society of Biblical Literature & Logos Bible Software; cf. `THIRD_PARTY.md:256–265`). Listed in `99:27` with zero editor, copyright holder, or CC BY 4.0 attribution.
  4. In addition, `95:20` claims that *all* patristic blocks come from *«ediciones históricas o críticas en dominio público»* (contradicted by items 1–2 above), and `99:62` labels Corpus Thomisticum `dominio público` without distinguishing the public-domain 1903 Leonine Latin text from the copyrighted Corpus Thomisticum digital wrapper.
- **Concrete fix:**
  1. Either re-collate Gregory Homilies VI, VII, XX and Jerome Book III directly against verified public-domain Migne PL 76 / PL 24 facsimile artifacts (updating `source-bindings.toml` and `renderings.toml`), **OR** keep the Wikisource editions, stop attributing Gregory VI/VII/XX to `PL 76`, add the exact required CC BY-SA 3.0 and CC BY-SA 4.0 attributions in `99-referencias.tex` (and `THIRD_PARTY.md` alignment), and qualify `95:20` (*«en dominio público o bajo licencias abiertas compatibles»*).
  2. In `99:27`, add the required SBLGNT attribution (*The Greek New Testament: SBL Edition*, ed. Michael W. Holmes, © 2010 Society of Biblical Literature y Logos Bible Software, licencia CC BY 4.0) — or remove the SBLGNT binding if only Robinson–Pierpont (public domain) is used.
  3. In `99:62`, specify `ed. Leonina (1903), texto latino en dominio público consultado en Corpus Thomisticum`.

#### B7. Quotation fidelity and verse-citation errors in `spanishwitness` blocks
- **Locations:**
  - `sections/04-oracion-hogar-y-misericordia.tex:22` (`atanasio-marcelino-10`)
  - `sections/92-oraciones-recibidas.tex:368–370` & `sections/90-recorrido-diario.tex:52` (`ta-sal-79-2-20`)
  - `sections/12-belen-y-la-noche-santa.tex:28` (`crisostomo-mt-7`)
  - `sections/92-oraciones-recibidas.tex:352–353` (`ta-lc-1-46-55`)
- **Issue:**
  1. **`atanasio-marcelino-10` (`04:22`):** Direct comparison against the bound Greek text (`PG 27, col. 20`) shows TWO fidelity defects: (a) it silently omits the clause `ἐξ ὧν γινώσκειν δύναται τὰς τῶν βασιλέων καὶ τὰς τῶν ἁγίων πράξεις` without `[...]`; and (b) it replaces Athanasius's actual closing Greek sentence (`Ἐν δὲ τῇ βίβλῳ τῶν Ψαλμῶν, πρὸς τῷ ταῦτα μανθάνειν τὸν ἀκούοντα, ἔτι καὶ τὰ κινήματα τῆς ἑαυτοῦ ψυχῆς ἐν αὐτῇ κατανοεῖ καὶ διδάσκεται… δύναται πάλιν ἐκ ταύτης ἔχεσθαι τὴν εἰκόνα τῶν λόγων`) with a free paraphrase (*«en cambio, en los Salmos cada uno aprende incluso con qué palabras ha de hablarle a Dios»*). A `spanishwitness` block labeled `traducción propia del griego` must faithfully translate the witness and mark omissions explicitly with `[...]`.
  2. **`ta-sal-79-2-20` (`92:368–370`) & `90:52`:** The header cites `Sal 79 (80), 2-4. 15-20`, yet the quoted Torres Amat block **omits verse 17** (*«Ella ha sido entregada á las llamas…»*) via `[...]`.
  3. **`crisostomo-mt-7` (`12:28`):** Silently omits `τὸν Ἰουδαϊκὸν λαὸν` before `τὴν ταραττομένην πόλιν` without `[...]`.
  4. **`ta-lc-1-46-55` (`92:352`):** Omits the narrative opening of v. 46 (*«Entonces María dijo:»*); should be cited as `Lc 1, 46b--55`.
- **Concrete fix:**
  1. Re-translate `atanasio-marcelino-10` (`04:22`) faithfully from `PG 27, col. 20`, either restoring the omitted clause and rendering the actual Greek conclusion (*«percibe en él los movimientos de su propia alma y aprende…»*) or marking any omitted span with `[...]`.
  2. Change the reference in `92:368` and `90:52` to `Sal 79 (80), 2--4. 15--16. 18--20` (or restore verse 17 from Torres Amat TSV).
  3. In `12:28`, insert `[...]` or render `al pueblo judío` verbatim from the Greek (`Hom. VII in Matt.`).
  4. In `92:352`, cite `Lc 1, 46b--55`.

#### B8. Unrecorded inline modern-Spanish Scripture quotations in guillemets contradicting the Torres Amat standing notice
- **Locations:**
  - Notice: `sections/01-entrar-en-la-vigilia.tex:28`, `sections/95-acerca-de-este-libro.tex:18`
  - Contradicting inline quotes: `sections/05-penitencia-confesion-y-ley.tex:9`, `sections/06-primera-semana.tex:21`, `sections/08-tercera-semana.tex:13, 29`
- **Issue:** `01:28` and `95:18` explicitly state: *«Todas las citas bíblicas textuales/literales impresas en español en este manual —incluidos los pasajes evangélicos, las lecturas proféticas y los salmos— proceden de la Sagrada Biblia traducida de la Vulgata latina por Félix Torres Amat (1883--1884)»*. However, several inline Scripture passages printed in guillemets (`«…»`) with no Latin incipit beside them are **not** Torres Amat at all, but unrecorded modern *ustedes* translations:
  - `05:9`: `«hagan frutos dignos de penitencia»` (Lc 3, 8)
  - `06:21`: `«Al ver que comienzan a suceder estas cosas, alcen la cabeza, porque se acerca su redención»` (Lc 21, 28)
  - `08:13`: `«Bienaventurados los que lloran»` y `«¡Ay de los que ahora ríen!»` (Lc 6, 21. 25)
  - `08:29`: `«Yo soy la voz del que clama en el desierto: enderecen el camino del Señor»` y `«En medio de ustedes está uno a quien no conocen»` (Jn 1, 23. 26)
- **Concrete fix:** Either convert those four inline Scripture references into indirect-speech paraphrases without guillemets (or quote Torres Amat verbatim), **and** refine the standing notice in `01:28` and `95:18` so it clearly distinguishes verbatim block Scripture quotations (Torres Amat 1883–1884) from brief explanatory glosses placed in parentheses after Latin liturgical incipits (`06:7`, `08:3, 39`, `09:13, 15, 53`, `10:31`, `11:3, 7`).

---

### Native U.S. Hispanic Catholic Spanish & Editorial Voice

#### B9. Glaring English false friend: `"la oficina"` for the Divine Office
- **Location:** `sections/11-vigilia-de-navidad.tex:7`
- **Issue:** Line 7 reads: *«las rúbricas de 1960 fijaron **la oficina** y la Misa íntegras de la Vigilia»*. In Spanish, *oficina* means a business office/workplace; the Divine Office is strictly masculine **`el Oficio`**.
- **Concrete fix:** Replace `la oficina y la Misa íntegras de la Vigilia` with **`el Oficio y la Misa íntegros de la Vigilia`**.

#### B10. Ungrammatical Spanish double preposition `"entre hacia 460 y 490"`
- **Location:** `sections/03-como-aprendio-la-iglesia-a-esperar.tex:15`
- **Issue:** Line 15 reads: *«san Perpetuo, obispo de Tours **entre hacia 460 y 490**»*. Stacking *entre* + *hacia* is ungrammatical in Spanish.
- **Concrete fix:** Replace with `obispo de Tours hacia 460--490` or `obispo de Tours entre c.\ 460 y 490`.

#### B11. Polemical label `"Misa tradicional"` in author's voice & defensive profile-guardrail leak in Christmas meditation
- **Locations:**
  - `sections/01-entrar-en-la-vigilia.tex:14`
  - `sections/12-belen-y-la-noche-santa.tex:33`
- **Issue:**
  1. `01:14` writes: *«Si asisten a la Misa tradicional y desean seguir el Oficio en casa»*. `guidance/editorial.md:50–54` explicitly directs authors to avoid live polemical labels (*"Traditional Latin Mass"*) and name the rite by its book and date.
  2. `12:33` interrupts the Christmas meditation with: *«Conviene apreciar este paralelo en su nivel propio: en el texto griego original de san Lucas no se repiten los mismos verbos en ambas escenas…»*. This almost verbatim reproduces the exact anti-pattern prohibited by `guidance/editorial.md:148–152` (*"Defensive profile-guardrail leaks: Never paste an internal profile guardrail verbatim into body prose as a nervous caveat — for example, interrupting a meditation to remind the reader that two Gospels use different Greek verbs"*).
- **Concrete fix:**
  1. In `01:14`, replace `la Misa tradicional` with **`la Misa según el Misal de 1962`** (or `la Misa en el rito romano de 1962`).
  2. In `12:33`, present the manger/tomb parallel naturally at the level of actions and concrete gestures without lecturing the reader on Greek lexical non-identity (if you wish to preserve the Greek collation check and keep SBLGNT/Robinson–Pierpont used, place a concise textual note in Appendix C, `95:10`).

#### B12. `Alma Redemptoris Mater` never glossed in Spanish and missing its `Sentido` box in Appendix B (plus other unglossed Latin incipits/verses)
- **Locations:**
  - `sections/01-entrar-en-la-vigilia.tex:22` (first mention of `Alma Redemptoris Mater`)
  - `sections/92-oraciones-recibidas.tex:249–267` (`massbox` for `Alma Redemptoris Mater` and `Gratiam tuam`)
  - Other unglossed Latin texts: `sections/12-belen-y-la-noche-santa.tex:7` (full verse `Dominus dixit ad me: Filius meus es tu, ego hodie genui te`), `07:3` (`Populus Sion`), `07:43` (`Gaudens gaudebo in Domino`, `Et te in Conceptione immaculata`), `08:25` (`Qui sedes, Domine`, `Excita, Domine, potentiam tuam`), `09:49` (`Missa de S. Maria in sabbato I`), `09:75` (`Veni, et ostende nobis`, `A summo caelo`, `Qui regis Israel`).
- **Issue:** Every other `massbox` in `92-oraciones-recibidas.tex` provides a Spanish `\textbf{Sentido ...:}` or `\textbf{Guía para orarla:}`, **except** `Alma Redemptoris Mater` (`92:249–267`), which jumps straight from Latin to a `Nota litúrgica` about Christmas without explaining the antiphon or the *Gratiam tuam* collect. Furthermore, `Alma Redemptoris Mater` is **never glossed in Spanish anywhere in the book** — risking reader confusion on *Alma* (Latin *almus*, «bondadosa / nutricia / santa», never «alma» = soul; and *Redemptoris Mater* = **«Madre del Redentor»**, never «redentora»). Similarly, `12:7` quotes an entire Latin psalm verse with no Spanish gloss.
- **Concrete fix:**
  1. Gloss `Alma Redemptoris Mater` on first use in `01:22` as **«Bondadosa Madre del Redentor»** (or «Santa Madre del Redentor»).
  2. Add a concise `\noindent\textbf{Sentido de la antífona y la colecta:}` paragraph inside the `massbox` at `92:265` before `Nota litúrgica`, explaining the Marian antiphon (*Bondadosa Madre del Redentor, puerta abierta del cielo y estrella del mar*) and the *Gratiam tuam* collect.
  3. Add concise Spanish glosses in parentheses for the remaining unglossed Latin psalm/chant texts on first use, especially `12:7` (*«El Señor me ha dicho: Tú eres mi Hijo, yo te he engendrado hoy»*).

---

### Print PDF & Build Defects

#### B13. Print PDF `Índice` (`main.toc`) completely omits `Referencias`
- **Location:** `sections/99-referencias.tex:1`
- **Issue:** Line 1 uses `\section*{Referencias}\label{app:referencias}` without adding an entry to the table of contents. Verified directly in `main.toc` and `pdftotext` of page `i` of `.scratch/phase2/hb-tlm-adv/pdf-out/main.pdf`: the printed `Índice` stops at `C Acerca de este libro (39)` and omits `Referencias` (pp. 41–44).
- **Concrete fix:** Immediately after `\section*{Referencias}\label{app:referencias}`, add `\phantomsection\addcontentsline{toc}{section}{Referencias}` (keeping the unnumbered heading while making `Referencias` appear in the print PDF `Índice` without altering Pandoc web output).

#### B14. 57 `LaTeX Font Warning: Font shape T1/lmr/m/scit undefined` warnings and 32+ `Underfull \hbox` (badness 10000) table warnings in `main.log`
- **Locations:**
  - `format.tex` (and `src/common/language-es-us.tex` interaction with `spanishwitness`)
  - `sections/05-penitencia-confesion-y-ley.tex:47`
  - `sections/90-recorrido-diario.tex:23, 79`
  - `sections/95-acerca-de-este-libro.tex:27`
  - End of document (`main.tex:68` / `generation-metadata.tex`)
- **Issue:** Inspecting `.scratch/phase2/hb-tlm-adv/pdf-out/main.log` revealed:
  1. **57** `LaTeX Font Warning: Font shape 'T1/lmr/m/scit' undefined / using 'T1/lmr/m/sc' instead` warnings — triggered on every `spanishwitness` header containing `\work{...}` or `\latin{...}` because `language-es-us.tex` sets the witness label inside `\textsc{#1}` while Latin Modern lacks small-caps italic (`scit`).
  2. **32+** `Underfull \hbox` warnings (most at **badness 10000**) across all four `longtable` tables (`05:47`, `90:23`, `90:79`, `95:27`), caused by narrow justified `p{...}` columns without ragged-right alignment, plus 1 `Underfull \hbox (badness 10000)` at the end-of-document metadata block.
- **Concrete fix:**
  1. In `format.tex`, guarded strictly inside `\ifdefined\TriptychPrintEdition ... \fi` (so `web-shim.tex` is never overridden in web builds, respecting `guidance/web-editions.md:328`), style the `spanishwitness` label either with `\small\bfseries` (upright + bold-italic work titles, matching clean Spanish book typography) or by mapping `\let\textit\textsl` inside `\scshape` (Latin Modern provides `T1/lmr/m/scsl`).
  2. Change narrow `p{...}` columns in `05:47`, `90:23`, `90:79`, and `95:27` to `>{\raggedright\arraybackslash}p{...}` (explicitly Pandoc-safe per `guidance/web-editions.md:255`).
  3. Inspect the trailing `\par` / newline in the final rights colophon (`main.tex:68` / `generation-metadata.tex`) to clear the lone end-of-document `Underfull \hbox (badness 10000)`.

---

## Polish / Non-Blocking Suggestions (`P1`–`P5`)

1. **P1 — Expand scholarly abbreviations on first use & standardize `spanishwitness` headers ("Cite like a book")**
   - **Locations:** `02:5` (`PL`), `03:9` (`Mansi`), `03:17` (`MGH`), `03:67` (`AAS`), `03:68` (`RG`, `RGBR`, `RGMR` — never expanded anywhere in the volume), `04:5` (`PG`), `05:49` (`CIC`, `USCCB`), `06:45` (`CSEL` — never expanded anywhere), `99:19` (`NCCB`), `99:27` (`SBL`).
   - **Suggestion:** Per `guidance/editorial.md:488–496`, expand unfamiliar acronyms on first use (especially `RG`, `RGBR`, `RGMR` at `03:68`, `CIC` and `USCCB` before the table at `05:49`). In body `spanishwitness` headers, use a uniform, book-style label (`Autor, \work{Obra} locus; traducción propia del latín/griego`) and move archive/series details (`PL 183, col. 35`, `PG 62`, `CSEL 32, 4`, `MGH, Arndt 1884`) to `99-referencias.tex`. This also removes the current inconsistency where some witness headers list columns/pages (`02:5`, `03:9, 17`, `04:55`) while others omit them (`04:5`, `06:45`, `07:17`, `09:25, 79`).

2. **P2 — Use en-dashes (`--`) consistently in biblical verse ranges**
   - **Locations:** 76+ occurrences across `01`, `02`, `06`–`11`, `90`, `92`, `99` (e.g., `Mt~20, 6-14`, `Lc~21, 25-33`, `Rm~13, 11-14`), whereas `92:306` uses `Is~64, 5--10` and all page/date/canon ranges use `--`.
   - **Suggestion:** Standardize all biblical verse ranges to en-dashes (`--`), e.g., `Rm~13, 11--14`, matching page, date, and canon ranges throughout the volume.

3. **P3 — Standardize divine pronoun capitalization (`Él` vs `él`)**
   - **Locations:** Capitalized `Él` in `02:16, 19, 44`, `07:18`, `08:34, 46`, `09:26, 44`, `12:16, 38, 44`, `92:27, 79, 125`; lowercase `él` in `12:22` (and lowercase `su/sus/lo/le/sí` everywhere).
   - **Suggestion:** Following RAE *Ortografía* (2010) and consistent house style, standardize authored prose and `own-rendering` blocks to lowercase `él` (leaving verbatim Torres Amat quotes untouched).

4. **P4 — Align Appendix A (`90-recorrido-diario.tex`) cleanly with body chapters and liturgical offices**
   - **Locations:**
     - `90:102` (23 Dec): Assigns `San Alfonso de Ligorio, Novena de Navidad III--V`, though St. Alphonsus is never introduced or discussed anywhere in Chapters 01–12. Either introduce him briefly in Chapter 10/11 or assign a Father covered in Chapters 10–11.
     - `90:36` (Lunes Sem. I): Lists `San Ambrosio, Exp. in Luc. II, 42--43`, while Chapter 6 (`06:45`) only quotes/discusses `II, 42`.
     - `90:36, 50, 64` (Mondays of Weeks I–III): Labels `Is 1, 1-9`, `Is 11, 1-10`, `Is 26, 1-6` as `(Maitines)` — those are the **Sunday** Matins Isaiah openings, not Monday's Matins; label `(Maitines del domingo / hogar)` or `(curso de Isaías)`.
     - `90:98` (21 Dec) & `90:102` (23 Dec): `O Oriens + Benedictus` and `O Emmanuel + Rorate, caeli` omit mentioning that the Great O Antiphons belong to Vespers with the *Magnificat* (unlike 17–20 and 22 Dec).
     - `90:12`: Subheading says `(30 nov -- 24 dic)`, yet the bullet list omits 30 Nov (San Andrés) and 13 Dec (Santa Lucía); either add brief bullets or match the subheading to the 4 listed dates.
     - `90:60`: Uses `\latin{Ángelus}` (with Spanish accent inside `\latin{}`) instead of `\emph{Ángelus}` used everywhere else (`04:28, 39`, `07:64`, `92:3, 247, 269`).

5. **P5 — Minor editorial phrasing and precision refinements**
   - `01:24`: *«Dado que no existe un misal manual en español de 1962 en dominio público disponible para este estudio»* reads slightly self-narrating and overstates (*no existe*); tighten to match `95:17` (*«Al no disponerse de un misal en español de 1962 en dominio público…»*).
   - `03:37`: Replace filler opener *«Es importante observar que en estos sermones san León…»* with direct assertion (*«En estos sermones, san León…»*, per `guidance/editorial.md:250`).
   - `09:75`: When summarizing Ember Saturday's `forma brevior`, note that it also retains the first Collect (*Deus, qui conspicis*) and first Gradual (*A summo caelo*), not only the Introit, first lesson, second Collect, Epistle, Tract, and Gospel.
   - `11:24` (`crisostomo-mt-4`): `ἀριστοκρατούμενοι` rendered as `gobernados por jueces` is interpretive; `"bajo un gobierno aristocrático"` (or `"en aristocracia"`) is closer to Chrysostom's Greek.
   - `92:313` (`O magnum mysterium`): Note briefly in Appendix C (`95:9`) that the abbreviated repetendum `Beata.` in Pustet 1888 p. 183 is expanded from the same witness (`guidance/editorial.md:685`).
   - `95:10`: If keeping `SBL Greek New Testament` and `Robinson--Pierpont` in `99:27`, briefly name them in `95:10` (e.g., for the Greek check of Lc 2, 7 / 23, 53 moved out of `12:33`).

---

## Verification Summary

### 1. Native U.S. Hispanic Catholic Spanish (`es-US`) & Register
- **Strengths:** Natural, dignified, pastorally warm *ustedes* Spanish throughout all 16 sections (`0` instances of *vosotros* in authored prose; historical `vosotros` preserved faithfully inside verbatim Torres Amat 1883–1884 quotations only). Guillemets `«…»` with nested `“…”` used properly; proper Spanish biblical abbreviations and dual Vulgate (Hebrew) psalm numbering (`Sal 24 (25)`, `Sal 79 (80)`, `Sal 18 (19)`). Zero AI jargon or meta-audit phrasing (`tools/check-content-preflight` `house-voice`, `english-leakage`, and `spanish-verb-forms` all passed).
- **Defects found:** Logged under **B8** (inline modern-Spanish quotes), **B9** (`la oficina`), **B10** (`entre hacia`), **B11** (`Misa tradicional` + guardrail leak), **B12** (unglossed `Alma Redemptoris Mater` + `12:7` Latin verse), and **P1–P3, P5**.

### 2. 1962 Liturgical, Historical, Doctrinal & Canonical Accuracy
- **Verified accurate:**
  - All 7 Advent calendar configurations across 2020–2120 (`95:38–50`) independently recomputed in Python and confirmed 100% accurate (day counts, Ember dates, IV Sunday/Vigil collisions, 8 Dec / II Sunday collision, 30 Nov / 13 Dec / 21 Dec omissions & commemorations).
  - Roman stations verified against 1962 *Missale Romanum* (`propers.yaml`), including Christmas Day *Statio ad Sanctam Mariam Majorem* (p. 20), Vigil of Christmas *Alleluia: Crastina die* only on Sunday (`propers.yaml:29938–29946`), *Ite, missa est* (`RGMR n. 507`), organ/flowers (`De musica sacra nn. 81 a, 83`), Dec 3, 1959 Vigil-fast anticipation (`AAS 51, p. 918`), 1966 USCCB *Pastoral Statement* (nn. 7, 17, 22–25) & 1983/1984 Complementary Norm, and Dec 12 Guadalupe distinction between 1962 universal calendar and U.S. Hispanic / postconciliar life.
  - Hawaii/Honolulu Dec 8 check: Not mentioned in the handbook; U.S. Dec 8 obligation is stated accurately (`05:64`, `07:51`, `95:55`) with appropriate deferral to local diocesan notices.
  - Zero newly composed vocal prayers and zero invented Spanish vocal-prayer translations; all Latin collects, Great O Antiphons, *Creator alme siderum*, *Alma Redemptoris Mater*, *Ángelus*, *Rorate, caeli*, *O magnum mysterium*, *Kalenda*, *Magnificat*, and *Benedictus* (including `sicut locutus est` restoration) checked against `propers.yaml`, Pustet 1888, Propaganda Fide 1902, Solesmes 1903, and Raccolta 1910.
- **Defects found:** Logged under **B1–B5**.

### 3. Rights, Quotations & Source Spot-Checks
- **Inventory & preflight audit:** `research/renderings.toml` contains 71 entries (20 `scripture-study-text` + 51 `own-rendering`), matching all 71 `spanishwitness` blocks 1:1. `research/source-bindings.toml` binds 196 unique source IDs; all resolve cleanly, and none of the 23 bound restricted works are reproduced verbatim. All 42 entries in `99-referencias.tex` correspond to cited works in the body (note minor `95:10` / `99:27` alignment in **P5**).
- **18+ `spanishwitness` blocks spot-checked directly against underlying files in `src/sources/works/`:**
  - *Torres Amat TSV (7+ blocks):* `ta-rm-13-11-14a`, `ta-mt-11-2-6`, `ta-is-7-14`, `ta-is-1-16-18`, `ta-ap-22-20`, `ta-lc-1-68-79` verified verbatim; `ta-sal-79-2-20` and `ta-lc-1-46-55` flagged in **B7**.
  - *Direct Latin/Greek `own-rendering` (15+ blocks):* `bernardo-adv-5-1`, `zaragoza-380-c4`, `crisostomo-ef-20`, `benito-regla-20`, `trento-sess-24-c10`, `pio-ix-ineffabilis-deus`, `tomas-st-iii-30-1`, `ambrosio-lc-2-41`, `leon-nativitate-1-vi`, `crisostomo-flp-14`, `crisostomo-rom-24`, `crisostomo-mt-4` (**P5**), `agustin-sermo-293-3`, `tomas-flp-4-4` verified faithful to Latin/Greek with zero English mediation; `gregorio-hom-6-1`, `gregorio-hom-20-1`, `jeronimo-is-7-14` textually faithful to their Latin Wikisource witnesses but flagged for false Migne attribution and missing CC BY-SA licenses in **B6**; `atanasio-marcelino-10` and `crisostomo-mt-7` flagged in **B7**; `leon-ayuno-dic` flagged for verbatim duplication with `leon-sermo-13-pauperis` in **B1**.

### 4. Mechanical Preflight, Web-Edition & Print PDF Inspection
- **`tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/advent`:** **PASS** (`1 eligible, 0 conditional, 0 ineligible`).
- **`tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/advent`:** **PASS** (all checks exited 0).
- **Web Markdown (`advent.md`, regenerated into `.scratch/phase2/review-hb-tlm-adv/web-out/...` and diffed against existing build):** **PASS** — 1,287 lines (170,951 bytes), 0 broken TeX macros, 0 raw `[...]` labels, 0 stray English UI strings, 70 headings with intact anchors, clean Markdown tables and witness blockquotes, Spanish revision stamp and rights colophon intact.
- **Compiled PDF (`.scratch/phase2/hb-tlm-adv/pdf-out/main.pdf`, `main.log`, `main.toc`):** 46 physical pages (title + `i` + 1–44, US Letter), clean Spanish PDF metadata, **no rights-only orphan final page** (p. 44 contains 7 reference items + revision stamp + rights colophon), **BUT FAILED** on `Índice` completeness (**B13**: `Referencias` missing from `main.toc`) and LaTeX log cleanliness (**B14**: 57 undefined `T1/lmr/m/scit` font warnings + 32+ badness-10000 `Underfull \hbox` table warnings).


---

## 2026-12-13 Remediation Record

All 14 blocking findings (**B1–B14**) and all 5 polish groups (**P1–P5**) reported above were repaired on `2026-12-13` without modifying the reviewer's original text:

- **B1 (1960 Breviary Nocturns & duplicate St. Leo block):** Reframed St. Leo's tenth-month fast sermons (`04:47`, `08:43`) as pre-1960 Breviary Second Nocturn lessons prior to `RGBR nn. 162 a, 220`; replaced `08:46` (`leon-ayuno-dic`) with the non-duplicate closing Ember-week summons from Pustet 1888 pp. 153–154; updated `08:37` to Lesson III of Sunday Matins (`RGBR n. 220 b`) and `06:37` to «la primera lección de los Maitines».
- **B2 (1960 *Codex Rubricarum* citations & privileged commemorations):** Corrected *Te Deum* omission to `RGBR n. 237` (`06:53`); corrected St. Eusebius to `RG nn. 108, 111 c` (`09:9`) and St. Thomas / Ember Days to `RG nn. 108, 109 e, 111 c` in all Masses, Lauds, and Vespers carrying *O Oriens* (`09:9`, `10:69`); expanded 8 Dec / II Sunday privileged commemoration to all Masses, Lauds, and Vespers (`RG nn. 15, 108, 109 a, 111 a`, `07:51`); replaced the misattributed First Vespers citation in `95:9` with verified 1960 Breviary and Missal rubrics (`RGBR nn. 162 a, 213, 220 b, 222 a, 237`; `RG nn. 30 a, 108, 109, 111 a, 111 c`); distinguished `RGMR n. 299` from ferial *Proprium de Tempore* *Alleluia*/Tract rubrics (`03:68`, `06:53`); synced `99:7` and bound all 7 additional verified `AAS 52` rubric passages in `research/source-bindings.toml` (203 bindings total).
- **B3 (*Missa Rorate* class):** Rewrote `09:49` to reflect that Advent has zero IV-class days (`RG n. 25 b`, `RG n. 91`, `RGMR n. 387`) and that *Missa Rorate* occurs in Advent only by legitimate indult or permitted III-class votive occasion through 16 Dec (`RGMR n. 384`), never on Ember Saturday or higher feasts.
- **B4 (Calendar-date math):** Corrected `07:43` to `el 2 o el 3 de diciembre` and `90:6` to `entre cero y seis días`.
- **B5 (CIC 1917 c. 1252 § 2):** Corrected `05:43` so universal law requires both fast and abstinence on all three Ember Days and the Christmas Vigil, distinguishing particular regional indults from universal law.
- **B6 (CC BY-SA / CC BY attributions & Migne accuracy):** Removed false `PL 76` / `PL 24` labels from Latin Wikisource witnesses (`07:17`, `09:25, 79`, `research/renderings.toml`); added explicit CC BY-SA 3.0 (Gregory Homilies VI, VII, XX, crediting Gregorius Magnus and Latin Wikisource contributors including Mizardellorsa), CC BY-SA 4.0 (Jerome *Commentaria in Isaiam* III, rev. 229788 after Corpus Corporum / Migne 1845), CC BY 4.0 (*The Greek New Testament: SBL Edition* v. 1.2, ed. Michael W. Holmes, copyright 2010 SBL & Logos Bible Software), and 1903 Leonine / Corpus Thomisticum attributions (`99:27, 53, 57, 62`); updated `95:20` and `research/source-audit.md`.
- **B7 (Quotation fidelity & verse ranges):** Re-translated `atanasio-marcelino-10` (`04:22`) faithfully from Greek `PG 27, col. 20`; restored `al pueblo judío` (`τὸν Ἰουδαϊκὸν λαὸν`) in `crisostomo-mt-7` (`12:28`); updated `ta-sal-79-2-20` to `Sal 79 (80), 2--4. 15--16. 18--20` (`92:368`, `90:52`, `renderings.toml`) and `ta-lc-1-46-55` to `Lc 1, 46b--55` (`92:352`, `renderings.toml`).
- **B8 (Inline Scripture quotes & notice):** Converted inline non-Torres-Amat Scripture quotes in `05:9`, `06:21`, `08:13, 29` to indirect-speech paraphrases without guillemets and refined the Torres Amat notice (`01:28`, `95:18`) to distinguish verbatim block quotations from parenthetical Latin chant glosses.
- **B9–B11 (Spanish idiom & house voice):** Fixed `la oficina` → `el Oficio y la Misa íntegros` (`11:7`), `entre hacia 460 y 490` → `hacia 460--490` (`03:15`), `la Misa tradicional` → `la Misa según el Misal de 1962` (`01:14`), and removed the defensive Greek-verb caveat from `12:33` (moving a concise textual collation note to Appendix C `95:10`).
- **B12 (Glosses & Appendix B `Sentido`):** Glossed `Alma Redemptoris Mater` («Bondadosa Madre del Redentor») at `01:22`, added `\textbf{Sentido de la antífona y la colecta:}` inside the `massbox` at `92:266`, and added concise Spanish glosses for `12:7` (*Dominus dixit ad me...*), `07:3, 43`, `08:25`, `09:49, 75`.
- **B13 (`Referencias` in print `Índice`):** Added `\phantomsection\addcontentsline{toc}{section}{Referencias}` in `sections/99-referencias.tex:2`; confirmed `Referencias` appears in `main.toc` (p. 42) and printed `Índice`.
- **B14 (PDF font & table underfull warnings):** Removed `\work{}`/`\latin{}` from all `spanishwitness` attribution headers (eliminating all 57 `T1/lmr/m/scit undefined` warnings → **0**) and applied `>{\raggedright\arraybackslash}p{...}` across all `longtable` columns (`05:47`, `10:41`, `90:23, 79`, `95:27`; eliminating all 32+ table `Underfull \hbox` warnings → **0**).
- **P1–P5 (Polish):** Expanded `AAS`, `RG`, `RGBR`, `RGMR`, `CIC`, `USCCB`, `NCCB`, `CSEL`, `SBL` on first use and standardized book-style `spanishwitness` labels; unified all biblical verse ranges to en-dashes (`--`); standardized mid-sentence divine pronouns to lowercase `él`; aligned Appendix A (`90-recorrido-diario.tex`: introduced St. Alphonsus in Ch. 10, Ambrose `II, 42`, `(curso de Isaías)`, `O Oriens`/`O Emmanuel` *Magnificat* notes, 30 Nov & 13 Dec bullets, `\emph{Ángelus}`); applied all P5 refinements (`01:24`, `03:37`, `09:75` `forma brevior`, `11:24` `bajo un gobierno aristocrático`, `95:9` `Beata.` expansion note, `95:10` Greek collation note).

### Post-Remediation Gate Results (`2026-12-13`)
- `tools/tpt document-types refresh --check --leaf src/gemini/liturgy/roman-rite/1962/es-us/seasons/advent`: **PASS** (`current`)
- `tools/document-schema check --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/advent`: **PASS** (`0 source schema errors`)
- `tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/advent` (+ `--pdf` check): **PASS** (`1 canonical record(s)`)
- `tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/advent`: **PASS** (`1 eligible`)
- `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/advent`: **PASS (exit 0)** — **203** canonical bindings (`bindings-valid`), **71** Spanish block quotations / **71** renderings (`quotation-sources`), **42** references (`references-used`), 23 restricted sources with 0 reproduced (`restricted-not-reproduced`), 0 errors on `spanish-verb-forms`, `english-leakage`, `citation-format`, `house-voice`, `identifiers-resolve`, `unquoted-not-quoted`.
- `tools/web-edition` (`advent.md`): **PASS (exit 0)** — 171,384 chars, **0** stray TeX macros, clean Spanish callouts, tables, and colophon.
- 2-pass `pdflatex` (`main.pdf`): **PASS (exit 0)** — **46 pages** (title + `i` + 1–44, 623,749 bytes), `Referencias` present in `Índice` (`main.toc`), **0** errors, **0** LaTeX warnings, **0** font warnings (down from 57), **0** overfull hboxes, **0** table underfull warnings (down from 32+; only the shared `preamble.tex` metadata line `2--69` remains), balanced final page (p. 44 / physical p. 46 carries 13 reference items + Spanish revision stamp + CC BY 4.0 colophon).
