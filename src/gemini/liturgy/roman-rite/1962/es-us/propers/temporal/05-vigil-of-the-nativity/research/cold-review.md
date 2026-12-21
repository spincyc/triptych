# Cold Review — La Vigilia de la Natividad del Señor (`es-US`, 1962 Roman Rite)

- **Target leaf:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/05-vigil-of-the-nativity`
- **Audited editions:** Expansive study (`main.tex`, `sections/01`–`10`, compiled 42 pp.), concise study (`synthesis.tex`, `sections/11`–`15`, compiled 11 pp.), homily (`homily.tex`, `sections/20`–`21`, compiled 4 pp.), plus `propers/verified.md`, `research/{context,scope,interpretations,production-review}.md`, `research/{source-bindings,source-dispositions,renderings,chronology}.toml`, `proper-components.toml`, `publication.toml`, `web-edition.toml`, and rendered web artifacts.
- **Audit date:** 2026-12-20
- **Verdict:** **REVISE BEFORE PUBLICATION** — **6 Blocking (`B1`–`B6`), 7 Important (`I1`–`I7`), 5 Minor/Polish (`P1`–`P5`).**

The core scholarship, direct Latin/Greek translation discipline, Torres Amat verbatim fidelity, 1962 rubric numbering, Origen censure disclosure, Spanish *ustedes* purity, and overall homily preaching voice are unusually strong. Every finding below is verified directly against the leaf files and the underlying primary artifacts under `src/sources/`.

---

## Blocking Findings (`B1`–`B6`)

### `B1` — Postconciliar liturgical terminology in 1962 Roman Rite editions (`oración colecta`, `solemnidad`)
- **Locations & quotes:**
  - `sections/20-homily.tex:13`: `De ahí brota la oración colecta con que comenzamos esta Misa.`
  - `sections/02-appointed-text.tex:144`: `inmediatamente después de las ferias mayores de Adviento del 22 y 23 de diciembre y antes de la solemnidad del viernes 25.`
  - `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:9`: `al crecer la solemnidad de la Navidad tras los concilios de Éfeso y Calcedonia [...] antes de inaugurar las solemnidades nocturnas.`
  - `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:11`: `una solemnidad con dos Misas vigiliares`
- **Why blocking:** Under `src/sources/inventories/liturgical-terms-es-us-v1.toml` (`[[mass_parts_1962]]` vs. `[[mass_parts]]`) and `guidance/liturgy/roman-1962-propers.md`, `oración colecta` is the postconciliar IGMR name (1962 uses **la Colecta**) and `solemnidad` is postconciliar rank terminology (1962 Christmas is **la fiesta de primera clase** / *In Nativitate Domini*, I clase).
- **Concrete fix:**
  - `sections/20-homily.tex:13`: `De ahí brota la Colecta con que comenzamos esta Misa.`
  - `sections/02-appointed-text.tex:144`: `y antes de la fiesta de primera clase del viernes 25.`
  - `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:9, 11`: Replace `la solemnidad de la Navidad` with `la fiesta de la Navidad`, `las solemnidades nocturnas` with `los oficios nocturnos` (or `las celebraciones nocturnas`), and `una solemnidad con dos Misas vigiliares` with `una fiesta con dos Misas vigiliares`.

### `B2` — English-to-Spanish calque / false friend (`mesa de precedencia`) in `01-opening.tex`
- **Location & quote:**
  - `sections/01-opening.tex:4`: `En la mesa de precedencia de 1960 (\latin{RG} 91, fila 5; \work{AAS} 52, pp. 610--612), esta Vigilia ocupa un lugar tan elevado...`
- **Why blocking:** Translates English *"Table of Precedence"* (`Tabella praecedentiae`) as `mesa` (dining table / desk) instead of **`tabla de precedencia`** (which `sections/02-appointed-text.tex:144` and `research/context.md:8` already use correctly).
- **Concrete fix:** Change `En la mesa de precedencia de 1960` to `En la tabla de precedencia de 1960`.

### `B3` — Factual primary-source locus & wording errors across Ancient Sacramentaries and Migne *Patrologia Latina*
Forensic verification directly against the bound artifacts in `src/sources/` uncovered five concrete locus/text errors repeated across all three editions and the research apparatus:

1. **Old Gelasian Sacramentary (`Wilson 1894`): wrong section number `I.v` instead of `I.iv` (9 files)**
   - **Locations:** `sections/03-detailed-commentary.tex:77`, `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:45`, `sections/10-references.tex:7`, `propers/verified.md:92`, `research/context.md:47`, `research/scope.md:16`, `research/interpretations.md:53`, `research/source-bindings.toml:160`, `research/source-dispositions.toml:213`.
   - **Primary-source proof (`sacramentarium-gelasianum-vetus`, Wilson 1894, `historical-book-ocr-e4500b54`, lines 5764–5798):** At the top of p. 5, Wilson's running head prints `[I. v.] ROMANAE ECCLESIAE. 5`, but lines 5766–5769 (`Postcommun. Da nobis, Domine, quaesumus, ipsius recensita nativitate vegetari cuius caelesti mysterio et pascimur et potamur...`) belong to **Section `I.iv`** (*Item in Natale Domini. In Die.*); Section **`I.v`** (`V. ITEM ORATIONES DE NATALI DOMINI`) does not open until line 5796 halfway down p. 5.
   - **Fix:** Change `I.v` to **`I.iv`** (p. 5) in all nine files.

2. **Gregorian *Hadrianum* (`Wilson 1915`, p. 9): 1962 word order projected onto the *Hadrianum* Postcommunion**
   - **Locations & quotes:** `sections/03-detailed-commentary.tex:77` (`En el Sacramentario Gregoriano \work{Hadrianum} (Wilson 1915, p. 9, \latin{Ad complendum})... \latin{Da nobis, quaesumus, Domine: unigeniti Filii tui recensita nativitate respirare...}`); `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:45` (same).
   - **Primary-source proof (`sacramentarium-gregorianum-hadrianum`, Wilson 1915, `pdf-text-layout-6ca97fd7`, lines 2720–2721):** The *Hadrianum* reads **`Da nobis domine quaesumus unigeniti filii tui recensita natiuitate respirare`** (`domine` before `quaesumus`, matching Veronense and Gelasian `I.iv`), not `Da nobis, quaesumus, Domine:`.
   - **Fix:** Quote the *Hadrianum*'s exact `Da nobis, Domine, quaesumus...` when citing Wilson 1915, noting that the 1962 Missal transposes to `Da nobis, quaesumus, Domine:`.

3. **San Bernardo de Claraval, *Sermo III in Vigilia Nativitatis Domini* (`PL 183`): wrong column numbers (`95–96` / `95D` instead of `96–97` / `96`)**
   - **Locations:** `sections/06-lane-manna-from-heaven-and-eternal-morning.tex:31` (`\S\S\ 3--5; \work{PL} 183, cols. 95--96`); `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:45` (`\S\ 5; \work{PL} 183, col. 95D`); `sections/10-references.tex:17` (`cols. 88--89, 94--96 y 113--114`); `sections/14-concise-commentary.tex:63` (`\S\S\ 4--5; \work{PL} 183, cols. 95--96`); `sections/15-concise-apparatus.tex:22` (`cols. 88--89, 94--96 y 114`); `sections/21-homily-note.tex:19` (`cols. 88--89, 95--96 y 114`); `research/renderings.toml:255` (`cols. 95-96`); `research/scope.md:7, 8, 10, 15, 16`; `research/source-dispositions.toml:468`.
   - **Primary-source proof (`patrologia-latina-volume-183`, Paris 1854, `ia-djvu-text-44995734`, lines 7913–8187):** Page `95–96` opens at L7970 (`§ 2` at L7976 and `§ 3` at L8035 in col. 95; `§ 4 Scientia autem ista` at L8084 and `§ 5 Hic jam respirare incipit` at L8114 in **col. 96**). Page `97–98` opens at L8156 (`IN VIGILIA NATIVITATIS DOMINI SERMO III.` / `98` at L8162), and the entire `sub dio` / three-winds passage (`esse sub dio... carni, diabolo et mundo`, L8169–8183) stands in **col. 97**.
   - **Fix:** Update *Sermo III* column ranges to **`cols. 94–97`** (§§ 1–5), **`cols. 95–97`** (§§ 3–5), **`cols. 96–97`** (§§ 4–5), and **`col. 96`** (for `respirare` in `07-lane:45` and `scope.md:8, 16`). Also tighten `scope.md:7` (*Sermo I* ends in col. 89 before *Sermo II* begins at L7508, so `cols. 87–89`, not `87–90`) and `10-references.tex:17` (*Sermo VI, §§ 8–10* begins in col. 112, `cols. 112–114`).

4. **Ruperto de Deutz, *De divinis officiis* III, cap. 13 (`PL 170`): wrong upper column bound (`69–72` instead of `69–71` / `69–70`)**
   - **Locations:** `sections/10-references.tex:16`, `sections/15-concise-apparatus.tex:21`, `research/scope.md:7, 15` (`cols. 69--72`).
   - **Primary-source proof (`de-divinis-officiis`, `ia-djvu-ocr-2e2ca850`, lines 4618–4781):** `CAPUT XIII` runs across cols. **69–70** (L4618–4773) and finishes at the very top of col. **71** (`L4774: 71 RUPERTI ABBATIS TUITIENSIS 72`, `L4781: CAPUT XIV.`). Column **72** is entirely Caput XIV. Moreover, the body sections (`03:13`, `06:17`, `14:61`, `renderings.toml:264`) already cite `cols. 69--70`, contradicting the References.
   - **Fix:** Change `cols. 69--72` to **`cols. 69--71`** (whole chapter) or **`cols. 69--70`** (quoted/cited range).

5. **San Pedro Crisólogo, *Sermones CXLV* y *CXLVI* (`PL 52`): inaccurate column spans on quoted passages**
   - **Locations:** *Sermo CXLV* cited as `cols. 588--590` (`03:53`, `04:45`, `14:25`, `21:18`, `renderings.toml:97`); *Sermo CXLVI* cited as `cols. 592--594` (`04:53`, `14:25`, `renderings.toml:106`).
   - **Primary-source proof (`1894-garnier-migne-pl-52`, `patrologiaecursu0052mign_djvu.txt`, lines 45629–46080):** *Sermo CXLV* runs `cols. 588–591` as a whole, and its quoted passage (`Penes Deum... clamabit Deus, respondebit angelus`, L45645–45708) lies strictly in **`cols. 588–589`**. *Sermo CXLVI* runs `cols. 591–594` as a whole, and its quoted passage (`Cum desponsata esset... ut jam tunc Ecclesia Christi sponsa signetur`, L45938–46005) lies strictly in **`cols. 592–593`**.
   - **Fix:** Cite **`cols. 588–589`** for the quoted excerpt of *Sermo CXLV* (whole sermon `cols. 588–591`), and **`cols. 592–593`** for the quoted excerpt of *Sermo CXLVI* (whole sermon `cols. 591–594`).

### `B4` — Two separate Bernard sermons (25 columns apart) spliced into one `spanishwitness` block with bare `[...]`
- **Locations:** `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:21–23` (`bernardo-vigilia-1-5-6-belen`) and `research/renderings.toml:278–284`.
- **What is wrong:** Lines 21–23 combine *Sermo I, §§ 5–6* (`PL 183, cols. 88–89`, L7415–7442: `A la izquierda tiene riquezas... y Judá suena «confesión».`) and *Sermo VI, § 10* (`PL 183, col. 114`, L9809–9816: `Donde esté la Palabra del Señor... sino estable y confirmado.`) inside a single `\begin{spanishwitness}` block separated only by `[...]`. That typography presents two different sermons 25 columns apart as a single excerpt with an internal ellipsis.
- **Concrete fix:** Split `bernardo-vigilia-1-5-6-belen` into two separate `spanishwitness` blocks (one for *Sermo I, §§ 5–6*, `PL 183, cols. 88–89`; one for *Sermo VI, § 10*, `PL 183, col. 114`) with a brief transitional sentence between them, and register both keys in `research/renderings.toml`.

### `B5` — Five patristic psalm citations in `main.tex` lack dual Hebrew numbering
- **Locations & quotes:**
  - `sections/03-detailed-commentary.tex:15`: `(\work{Explanatio in Psalmos}, Sal 23, exp. 1)`
  - `sections/03-detailed-commentary.tex:37`: `(\work{Explanatio in Psalmos}, Sal 79, exps. 1--2)`
  - `sections/03-detailed-commentary.tex:61`: `(\work{Explanatio in Psalmos}, Sal 23, exps. 7--10)`
  - `sections/05-lane-son-of-david-and-power-of-resurrection.tex:57`: `(\work{Explanatio in Psalmos}, Sal 23, exps. 1--2 y 7--10)` and `(\work{Explanatio}, Sal 79, exps. 1--2)`
- **Why blocking:** Violates the Spanish dual-numbering standard (`workflows/fragments/proper-study/spanish-authoring-es.md`), contradicts the study's own rule in `sections/01-opening.tex:21`, and is inconsistent with `sections/14-concise-commentary.tex:47` (which writes `Sal 23 [24]`). Also fix the matching unbracketed cells in `research/scope.md:7, 10, 13`.
- **Concrete fix:** Change all five occurrences in `03-detailed-commentary.tex` and `05-lane` to `Sal 23 [24]` and `Sal 79 [80]` (using brackets inside parentheses).

### `B6` — Concise study (`synthesis.tex`) violates `≤ 2` consecutive prose paragraphs AND leaves Page 4 ~70% empty
- **Locations:** `sections/13-concise-themes.tex:17–21` and the independently compiled `synthesis` PDF (11 pages).
- **Evidence:**
  - Under `\subsection{Carne de David, poder de Resurrección y el Nombre de Jesús}` (`13-concise-themes.tex:17–21`), **three consecutive prose paragraphs** appear without a subhead, display, or table break (Epístola 107w, Gradual/Aleluya 85w, Evangelio 109w), breaching the hard limit of **at most 2 consecutive prose paragraphs** in `guidance/liturgy/propers-three-documents.md`.
  - In the independently built 11-page `synthesis` PDF (`tools/print-document`), Pages 1 (539w: inventory + overview + 4 senses) and 2 (380w: scriptural date-location table) fit cleanly and Page 5 opens `14-concise-commentary.tex` cleanly, **but Page 3 holds 707 words while Page 4 holds only 214 words** (two paragraphs under `\subsection{Puertas abiertas, gloria revelada y respiro en el altar}` followed by ~70% blank page before `\clearpage`).
- **Concrete fix:** Rebalance `sections/13-concise-themes.tex` across pp. 3–4 (adding one clean thematic `\subsection` break so no run ever exceeds 2 consecutive prose paragraphs, and keeping all paragraphs ≤ 120 words while distributing content evenly so Page 4 sits at ~450–550 words rather than 214 words, verifying that `14-concise-commentary.tex` still opens at the top of p. 5).

---

## Important Findings (`I1`–`I7`)

### `I1` — Lexical slips and unbracketed omissions inside `own-rendering` `spanishwitness` blocks
Direct sentence-by-sentence collation against the bound Latin/Greek texts in `src/sources/` caught five local precision lapses:
1. **Cornelio a Lápide, *In Romanos* 1, 4 (`sections/05-lane:30` & `sections/14-concise-commentary.tex:41`, `lapide-in-rm-1-4-horisthentos`):**
   - `complete-reading-text-0bde5c7c` L359 reads `ut hic homo assumeretur a Filio Dei, illique hypostatice uniretur`, rendered **`asumido por el Verbo`** in both `05-lane:30` and `14-concise-commentary.tex:41`. Substituting `el Verbo` for `Filio Dei` alters Lapide's exact Christological noun. Fix to **`asumido por el Hijo de Dios`**.
   - L356 reads `quod apte et plane Syrus et Graeci vertunt` and `Secundo, rectius et profundius noster Interpres, quidquid obstrepat Calvinus, Graecum ὁρισθέντος vertit`; `05-lane:30` silently drops `Syrus et` and `quidquid obstrepat Calvinus` without `[...]`. Either render them (`el siríaco y los griegos`; `por más que proteste Calvino`) or mark the omission with `[...]`.
2. **San Jerónimo, *In Isaiam* XI (`sections/06-lane:42`, `jeronimo-in-is-11-40-5-6`):**
   - `complete-normalized-431d312b` L386 reads `non praedicetur in Jerusalem, sed in solitudine Ecclesiae`, rendered `no se predican solo en Jerusalén, sino en la soledad de la Iglesia`. Inserting `solo` softens Jerome's actual `non ... sed` contrast. Remove `solo`.
3. **San Pedro Crisólogo, *Sermo CXLVI* (`sections/04-lane:54`, `crisologo-serm-146-esposa-madre`):**
   - `PL 52` L45941 reads `si mater, non sponsa; si sponsa, non adhuc mater`, rendered `Si es madre, no es solo desposada; si es desposada, aún no es madre`. Remove the interpolated `solo` (`Si es madre, no es desposada`).
4. **San Agustín, *Enarr. in Ps. 23 (24)* (`sections/05-lane:54` & `sections/14-concise-commentary.tex:45`, `agustin-enarr-sal-23-7-10`):**
   - `enarrationes-part-3.wiki` L117 reads `Tollite portas principes vestri` (African/Old Latin lemma), rendered `«Alcen sus puertas, príncipes»` (blending the Roman Missal's `vestras` into Augustine's lemma). Note or match Augustine's lemma cleanly.
5. **Old Gelasian `I.i` rubric (`sections/07-lane:11`):**
   - Quotes `\latin{In Vigiliis Natalis Domini. Ad Nonam}`; Wilson 1894 p. 1 (`L5499–5501`) prints **`Orationes et Preces in Vigiliis Natalis Domini. Ad Nonam.`**

### `I2` — Homily (`20-homily.tex`) read-aloud fragments and four-way closing exhortation stack
The homily (`sections/20-homily.tex`, 1,542 spoken words) is largely natural, dignified adult U.S. Hispanic preaching with zero lectern imperatives, zero Q&A fragments, zero Missal tour, and zero modern non-Torres-Amat Scripture quotes in `«...»`. Three localized craft faults need fixing:
- `sections/20-homily.tex:23`: `Volver a respirar.` — standalone verbless emphatic fragment (explicitly forbidden by `guidance/editorial.md`: *"No emphatic fragments"*, *"verbless fragments fail read-aloud"*). Merge into a complete sentence (e.g., `Volver a respirar es lo que más necesita el alma herida por el pecado y el temor servil del juicio...`).
- `sections/20-homily.tex:25`: `Porque en esta mesa ya comienza Belén.` — standalone subordinate-clause fragment opening a new paragraph. Recast as a full sentence (`En esta mesa ya comienza Belén, que significa «casa de pan», recordaba san Bernardo.`).
- `sections/20-homily.tex:27`: Closing paragraph bundles **four** distinct exhortations in a row (`Llevemos hoy a nuestras casas...`, `Si alguna culpa oprime la conciencia, busquemos el perdón de la confesión...`, `Acerquémonos con fe a este altar...`, `custodiemos con ambas manos... y dejemos...`). Per `guidance/liturgy/propers-three-documents.md` (*"One practicable response may close the application; it comes from the text and is said once, in ordinary words"*), distill the closing into one concrete, unhurried pastoral invitation, then update the exact spoken word count in `sections/21-homily-note.tex:6`.

### `I3` — Expansive study (`01`–`07`) house-voice & structural anti-patterns
- **Book-roadmap self-narration (`sections/01-opening.tex:21`):** `Las páginas siguientes ofrecen primero los textos completos del Misal de 1962 junto con el texto bíblico de estudio en español; pasan luego a un examen detallado de cada uno de los diez elementos; despliegan a continuación cuatro interpretaciones complementarias... y cierran con una comparación directa, el cuadro cronológico bíblico y el aparato de fuentes.` — explicitly prohibited by `guidance/editorial.md` (*"Never narrate the structure of the piece"*). Delete this sentence and let the opening end on the psalm-numbering note (or move the psalm-numbering note earlier and close on the vigil mystery).
- **Audit-procedure leakage in body prose (`sections/02-appointed-text.tex:5`):** `Las tres oraciones presidenciales (Colecta, Secreta y Poscomunión) y el Aleluya condicional con su rúbrica dominical cuentan con verificación visual directa sobre la edición típica de 1962...` — editorial collation methodology belongs exclusively in `09-scope.tex` (where it is already stated at `09-scope.tex:7`), not in body prose introducing the Mass texts.
- **Element-by-element closing roll calls (`sections/04-lane:65`, `05-lane:59`, `06-lane:49`):** Each lane concludes with a compressed one-sentence roll call naming every Mass proper (`Introito`, `Gradual`, `Colecta`, `Epístola`, `Aleluya`, `Comunión`, `Poscomunión`) — an explicit anti-pattern in `guidance/liturgy/propers-three-documents.md` § "The expansive study".
- **Four identical self-narrating `\subsection{Alcances y límites de esta interpretación}` blocks (`04-lane:67–69`, `05-lane:61–63`, `06-lane:51–53`, `07-lane:47–49`):** Every lane stamps the same templated meta-subsection in which the lane itself is the grammatical subject praising its own merits (`ofrece la exposición más penetrante`, `da razón cabal`, `ofrece la explicación más honda`, `revela la sabiduría pedagógica`) and delegating uncovered topics to sibling lanes. Move any genuine comparative scoping into `08-comparison.tex` (which already synthesizes cross-lane boundaries cleanly) and close each lane on the substance itself before `\begin{fourSenses}`.

### `I4` — Interpretive `lectura`, Spanish AI clichés, and pipeline/apparatus leaks in reader-facing text
- **Interpretive `lectura` collision:** `sections/03-detailed-commentary.tex:53` (`lectura cercana a la humildad reverente subrayada luego por el beato Schuster`). Prohibited in Spanish liturgical studies (`workflows/fragments/proper-study/spanish-authoring-es.md` / `review-es.md`) because `lectura` designates the liturgical lessons; replace with `interpretación` or `explicación`.
- **Spanish AI clichés / stock metaphors (`review-es.md`):**
  - `sections/04-lane:27`: `\subsection{El nudo de Levítico 5...}` → `\subsection{La dificultad de Levítico 5...}`
  - `sections/04-lane:29`: `una divergencia genuina y fecunda` → `una divergencia real`
  - `sections/04-lane:45`: `una síntesis luminosa que ilumina` (cliché + pleonasm!) → `una síntesis precisa que esclarece`
  - `sections/05-lane:63`: `el tejido litúrgico-estacional` → `el marco litúrgico y estacional` (or remove with `Alcances y límites` per `I3`)
  - `sections/06-lane:17`: `el hilo secreto que enlaza` → `el vínculo tipológico que une`
  - `sections/14-concise-commentary.tex:93`: `culmina este itinerario en el altar` → `culmina esta preparación en el altar`
- **Typesetting & pipeline jargon in reader-facing apparatus:**
  - `sections/09-scope.tex:8, 9` and `sections/15-concise-apparatus.tex:5`: `citas bíblicas en bloque` / `citas en bloque` → `citas bíblicas` / `citas patrísticas y teológicas`.
  - `sections/10-references.tex:20, 22, 23`, `sections/15-concise-apparatus.tex:23, 25, 26`, `sections/21-homily-note.tex:20`: `(resumido en prosa)` printed verbatim as a guardrail tag inside bibliography entries. The prose-summary policy is already stated cleanly in the scope notes (`09-scope.tex:9`, `15-concise-apparatus.tex:5`); strip `(resumido en prosa)` from all seven bibliography items.

### `I5` — `web-edition.toml` leaks sandbox jargon (`inside sandbox`)
- **Locations & quote:** `web-edition.toml:10, 15, 20`: `(no headless Chromium viewport capture inside sandbox)`.
- **Concrete fix:** Remove `inside sandbox` from all three `inspection` strings (e.g., `HTML and Markdown output audited directly without headless Chromium viewport capture`). After fixing the `.tex` defects in this review, re-render the web Markdown/HTML editions and update the `rendered words` counts and Markdown `SHA-256` digests in `web-edition.toml` so they match the revised sources byte-for-byte.

### `I6` — Missing Common Preface witness (`Cummiskey 1861`) in `09-scope.tex` / `10-references.tex` & Collect no. 99 provenance misstatement
- **Omitted witness:** `passage.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861.praefatio-communis` is bound in `research/source-bindings.toml:143` and cited in `propers/verified.md:95` as the public-domain Latin witness for the Common Preface printed in `02-appointed-text.tex:114–116`, yet `09-scope.tex` and `10-references.tex` omit Cummiskey 1861 altogether. Add Cummiskey 1861 (Filadelfia, 1861, p. xxviii) to `09-scope.tex:7` and `10-references.tex:6`.
- **Collect no. 99 provenance misstatement:** `research/source-bindings.toml:18–21`, `research/source-dispositions.toml:24–27`, and `propers/verified.md:11` attribute visual verification of **Collect no. 99** + Secret no. 105 + Postcommunion no. 107 to `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-vigil-nativity-lord-orations`. On disk (`temporal-vigil-nativity-lord-orations.toml:7`), that passage's `locus` records **only** Secret no. 105 and Postcommunion no. 107; Collect no. 99's 1962 page-image collation is recorded in `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` (lines 13501–13525) and `src/sources/calendars/roman-1962/propers.yaml`. Correct the `context` / `locus` wording in `source-bindings.toml`, `source-dispositions.toml`, and `verified.md`.

### `I7` — Reference-list & heading inconsistencies across `10`, `15`, and `21`
- `sections/10-references.tex:3` uses `\section{Referencias}` (unstarred/numbered), whereas `sections/15-concise-apparatus.tex:7` and `sections/21-homily-note.tex:11` use `\section*{Referencias}` (matching `propers-three-documents.md`). Standardize to `\section*{Referencias}`.
- `sections/15-concise-apparatus.tex:10` lists `Tours (Mame, 1922)` in References even though `synthesis` (`11`–`15`) never cites Mame 1922 in body or scope (`15:5` mentions only Ratisbona 1862 and Tournai 1889), and cites the blanket range `RGMR 427--510` where `synthesis` cites only `RGMR 431--432, 475--476, 482, 498`. Trim `15-concise-apparatus.tex:10` (and `:5`) to what `synthesis` actually uses.
- `sections/15-concise-apparatus.tex:23, 25, 26` and `sections/21-homily-note.tex:20` omit the English translators (`trad. John O'Sullivan`, `trad. Dom Laurence Shepherd`, `trad. Arthur Levelis-Marke`) that `sections/10-references.tex:20, 22, 23` properly include. Add them for uniform bibliographic fidelity across all three standalone editions.

---

## Minor / Polish Findings (`P1`–`P5`)

### `P1` — CC BY-SA 4.0 and Leonine Aquinas bibliographic polish
- `sections/10-references.tex:13` and `sections/15-concise-apparatus.tex:18` properly credit Augustine's Wikisource Latin part 3 (CC BY-SA 4.0) with Corpus Corporum + Latin Wikisource contributors + page URL + `?action=history` + CC BY-SA 4.0 license URL. Adding the revision/retrieval date (`rev. 22 de marzo de 2025; consulta 12 de diciembre de 2026`, per `artifact.toml`) completes the Wikimedia attribution record.
- `sections/10-references.tex:18` and `sections/15-concise-apparatus.tex:22` can add `(Roma, 1903; texto digital en Corpus Thomisticum)` for the Leonine *Summa Theologiae* matching `research/renderings.toml:125`.

### `P2` — `13-concise-themes.tex` reads as a sequential 1-to-1 Mass-part walk
- Even apart from `B6`, `sections/13-concise-themes.tex` bolds each of the ten Mass parts in strict liturgical sequence (`Introito`, `Colecta`, `Epístola`, `Gradual`, `Aleluya`, `Evangelio`, `Ofertorio`, `Secreta`, `Prefacio común`, `Comunión`, `Poscomunión`), partially duplicating `11-concise-inventory.tex`. While rebalancing pp. 3–4 for `B6`, weaving recurring motifs across Mass parts (e.g., the doubled `Hodie scietis`, the `Sal 23 [24]` frame linking Introit and Offertory, and the `Redemptorem`/`iudicem`–`respirare` arc) will elevate pp. 3–4 into a true thematic synthesis.

### `P3` — Inline alignment of `RGMR` rubric numbers in `09-scope.tex` and `10-references.tex`
- `sections/09-scope.tex:6` and `sections/10-references.tex:6` list `RGMR 480--481`, `494 b`, and `505` even though `main.tex`'s body cites `RGMR 427--429, 431--432, 475--476, 482, 498, 500--501, 507, 509--510` (and omits `480--481`, `494 b`, `505` inline). Either cite `480--481` on the Secret, `494 b` on the Sunday Trinity Preface contrast, and `505` on the single Postcommunion in `02-appointed-text.tex`, or trim the apparatus list to match inline citations.

### `P4` — Trailing 154-word spill onto Page 4 of `homily.pdf`
- In the independently built 4-page `homily` PDF, the entire 1,542-word homily sits cleanly on pp. 1–2, and `21-homily-note.tex` opens cleanly on p. 3, spilling only two Reference bullets and the CC BY 4.0 colophon (154 words) onto p. 4. Tightening `21-homily-note.tex` slightly (removing `(resumido en prosa)` and trimming minor repetition) would allow the entire Homily edition to finish cleanly on 3 well-balanced pages.

### `P5` — Spanish `Aleluya` wrapped in `\latin{...}`
- `sections/01-opening.tex:4` (`omisión del \latin{Aleluya}`) and `sections/02-appointed-text.tex:144` (`se omite el \latin{Aleluya}`) wrap the Spanish spelling `Aleluya` in `\latin{...}` (reserved for Latin words like `\latin{Alleluia}`). Use plain `Aleluya` in Spanish prose (matching `02-appointed-text.tex:72` and `13-concise-themes.tex:7`) or `\latin{Alleluia}` when referring directly to the Latin chant.

---

## Verified-Clean Audit Summary (Checked Directly on Disk)

- **Torres Amat verbatim fidelity:** All 7 Spanish biblical study blocks in `sections/02-appointed-text.tex` (`Ex 16, 6-7`, `Sal 23 [24], 1`, `Rm 1, 1-6`, `Sal 79 [80], 2-3`, `Mt 1, 18-21`, `Sal 23 [24], 7`, `Is 40, 5`) match the bound `verse-text-*.tsv` and `chapters/*.json` files in `src/sources/bibles/torres-amat/` character-for-character (zero silent modernizations; zero scan-collation discrepancies on these verses).
- **1962 Latin propers & 1960 rubrics:** All 10 Latin propers and the Common Preface match `propers.yaml`, `Pustet 1862`, `Tournai 1889`, `Mame 1922`, `Cummiskey 1861`, and the 1962 visual collation records. Every cited `RG` (`30, 30 a, 71, 91 fila 5, 112 c, 128 a, 137`) and `RGMR` (`427–429, 431–432, 475–476, 480–482, 484, 494 b, 498, 500–501, 505, 507, 509–510`) number and `Instructio de musica sacra` citation (`nn. 81 a, 83 c; AAS 50, p. 654`) verified accurate against `AAS 52` and `roman-1962-ordo-missae-v1.toml`.
- **Direct Latin/Greek translation discipline:** All 22 `own-rendering` `spanishwitness` blocks were checked directly against their bound Latin/Greek artifacts on disk (`Jerome`, `Hilary`, `Aquinas`, `Chrysostom` Greek, `Peter Chrysologus`, `Origen` Rufinus Latin, `Ambrosiaster`, `Lapide`, `Augustine` Latin parts 3/7/8, `Bernard` PL 183, `Rupert` PL 170, `Cyril` Greek) — genuinely rendered from the original languages with zero English mediation (modulo the five small lexical/omission slips noted in `I1` and the sermon splice in `B4`). Bellarmine (1866), Schuster (1924), and Guéranger (1870) are summarized strictly in Spanish prose without English-mediated quotations.
- **Origen ecclesiastical standing disclosure:** Accurate and complete in `03-detailed-commentary.tex:31`, `05-lane:17`, `09-scope.tex:10`, `14-concise-commentary.tex:37`, and `15-concise-apparatus.tex:5`, matching `author-standing-v1.toml` (Alexandria 231–232 disciplinary, Alexandria 400, Constantinople 543, disputed conciliar status of 553; restricted strictly to the uncensured grammatical note in Rom 1:4).
- **Spanish `es-US` *ustedes* purity & first-use acronym expansions:** Zero *vosotros* / *vuestro* / *os* leaks in prose or any of the 22 own renderings across all 17 `.tex` files. All acronyms (`RG`, `RGMR`, `AAS`, `PL`, `PG`, `LXX`, `ST`, `S.J.`, `O.S.B.`, `CC0`, `CC BY-SA`) are expanded on first use independently in each of the three standalone editions (`main`, `synthesis`, `homily`).
- **Homily (`20-homily.tex`) baseline metrics:** Exact spoken word count = **1,542 words** (exact match to `21-homily-note.tex:6`), zero lectern imperatives (`Escuchen`, `Miren`, `Fíjense`, `Piensen`, `Deténganse`), zero Q&A fragments, zero sequential Missal tour, zero generic life-inventory lists, zero modern non-Torres-Amat Scripture quotes in `«...»`, zero untranslated Latin.
- **Concise study (`14-concise-commentary.tex`) interleaving:** Genuinely interleaved around 5 cross-cutting questions with zero sequential lane recaps and zero sacramentary/stational archaeology leakage.
- **Mechanical validators & PDF builds:** `check-proper-components --phase content`, `check-generation-metadata`, `document-schema check`, `check-web-edition`, and `check-content-preflight --edition leaf` (all 17 checks) all exited clean; all three PDFs (`research` 42 pp., `synthesis` 11 pp., `homily` 4 pp.) built cleanly via `tools/print-document`.
- **Web-edition integrity:** `.scratch/lanes/b1/web-final2/{main,synthesis,homily}.md` match the SHA-256 digests in `web-edition.toml` byte-for-byte with zero raw TeX macros, zero empty `<th>`, zero broken fragment links, all 10 `proper-*` anchors present, and localized Spanish CC BY 4.0 rights notice (must be refreshed after applying the fixes above).
