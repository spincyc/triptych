# Blind-Reader Cold Review: La Sagrada Familia de Jesús, María y José (1962, `es-US`)

- **Target leaf:** `/home/ksh/git/worktrees/gemini/triptych/propers/spincyc/triptych/src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/11-holy-family`
- **Occasion audited:** First Sunday after the Epiphany, Sunday 10 January 2027 (*Sanctae Familiae Iesu, Mariae, Ioseph*, II class, *Missale Romanum* 1962, pp. 39–40)
- **Audit date:** 2026-12-20
- **Overall verdict:** **Revisions required before approval** — **7 Blocking (`B1`–`B7`)**, **7 Important (`I1`–`I7`)**, **6 Minor/Polish (`P1`–`P6`)**.

The study has a genuinely strong liturgical and doctrinal core: its 1960 *Codex rubricarum* / 1962 calendar reasoning, all nine Félix Torres Amat blocks, all three Sabbatismus Spanish blocks, Chrysostom Hom. VIII–IX direct Greek translations, Bede OCR prose discipline, and *vosotros*-free U.S. Spanish prose are largely accurate and pass every automated `tpt` gate. However, direct on-disk collation uncovered a severe cross-psalm silent splice in Augustine (*In Ps. 80 [81]* spliced into *In Ps. 83 [84]* with wrong section numbers), composed Spanish liturgical prayer and non-Torres-Amat Scripture translations printed inside guillemets (`«...»`), missing CC BY 4.0 / CC BY-SA 4.0 / CC0 1.0 URLs and a raw JSON endpoint in the reference lists, an inflated `verified` state on the remote uninspected 1962 CMAA facsimile, postconciliar terminology (`Plegaria Eucarística`, `antífona de Comunión`), pervasive body-prose audit banners (`testigo de apoyo`, `segmento pp. 597--740`), an unverified 1920 English Benziger footnote attributed to Aquinas's Latin *ST* III q. 37 a. 3 ad 2, and craft weaknesses in `13-concise-themes.tex` and `20-homily.tex`.

---

## Blocking (`B1`–`B7`)

### `B1` — Cross-psalm silent splice and wrong section numbers in St. Augustine's *Enarrationes in Psalmos* (`agustin-enarr-sal-83-1-lagares` and `agustin-enarr-sal-83-8-9-muro`)

- **Files & lines:**
  - `sections/05-lane-fathers-house-and-eternal-tabernacles.tex:11, 13, 17`
  - `sections/03-detailed-commentary.tex:17, 143, 145`
  - `sections/10-references.tex:14`
  - `sections/14-concise-commentary.tex:43, 45`
  - `sections/15-concise-apparatus.tex:18`
  - `sections/21-homily-note.tex:18`
  - `research/renderings.toml:187, 197`, `research/scope.md:9`, `research/source-bindings.toml:357`, `research/source-dispositions.toml:513`
- **Direct on-disk evidence (`src/sources/works/augustine/enarrationes-in-psalmos/editions/latin-migne-corpus-corporum-wikisource-web-2026-09-05/artifacts/wikisource-part-9-latin-text/enarrationes-part-9.txt`):**
  1. **Cross-psalm splice in `agustin-enarr-sal-83-1-lagares` (`05-lane:13`):** The block is titled `In Psalmum 83 (84), \S\S\ 1 y 3`, yet:
     - Its opening two sentences — *«Reciban, pues, los lagares como misterio de la Iglesia que ahora se realiza. En los lagares advertimos tres cosas: la presión, y a partir de la presión dos resultados: uno que ha de guardarse y otro que ha de desecharse.»* — come verbatim from **Line 4**, which belongs to **`IN PSALMUM LXXX` (Sal 80 [81]), § 1** (*«Ergo accipite torcularia mysterium Ecclesiae, quod nunc agitur. In torcularibus animadvertimus quaedam tria: pressuram, et de pressura quaedam duo; unum recondendum, alterum projiciendum.»*).
     - Its middle two sentences (*«Esto acontece en los deseos carnales... las Iglesias de Dios en este tiempo se llaman lagares.»*) jump silently across psalm boundaries into **Line 54 (`IN PSALMUM LXXXIII` [Sal 83 (84)], § 1)**.
     - Its final two sentences (*«Puestos aquí, pronunciemos esta voz... «¡Cuán amadísimas son tus tiendas, Señor de los ejércitos!»... por el cauce del deseo.»*) come from **Line 58 (`In Psalmum 83 [84], § 5`)**, NOT § 3!
     - **§ 3 (Line 56)** (*«In pressuris autem constituti, ad hoc conterimur...»*) is never quoted anywhere in the study. Moreover, `05-lane:11` quotes the title `In finem pro torcularibus` from Psalm 80 (81) Line 4; Psalm 83 (84) Line 54 opens simply with `Pro torcularibus`.
  2. **Unused/wrong section number in `agustin-enarr-sal-83-8-9-muro` (`03-detailed-commentary.tex:143, 145` and `14-concise-commentary.tex:43, 45`):** Both boxes and every reference list cite `\S\S\ 8--9`, yet **every single quoted clause** — from *«Beati qui habitant in domo tua.» Domum tuam si habueris, pauper es... domui Dei murus ipse Deus est* through *Omnium enim actionum humanarum mater necessitas* to *Hoc erit totum negotium nostrum, sine defectu Alleluia* — lies strictly inside **Line 61 (`In Psalmum 83 [84], § 8`)**. **§ 9 (Line 62)** begins *«9. [«vers.» 6, 7.] Sed quomodo illuc veniemus? «Beatus vir cujus est susceptio ejus abs te, Domine.»»* and is never quoted or summarized anywhere across the three editions.
- **Concrete fix:**
  1. Remove the two sentences from *In Psalmum 80 (81), § 1* out of `agustin-enarr-sal-83-1-lagares` (or quote *In Ps. 80 [81], § 1* separately with its own attribution), replace them with authentic opening lines from *In Psalmum 83 (84), § 1* (Line 54), and correct all citations of `§§ 1 y 3` to **`§§ 1 y 5`** (updating `03-detailed-commentary.tex:17` from `§ 3` to `§ 5` as well).
  2. Change every citation of `§§ 8--9` to **`§ 8`** across `03-detailed-commentary.tex:143, 145`, `05-lane:17`, `10-references.tex:14`, `14-concise-commentary.tex:43, 45`, `15-concise-apparatus.tex:18`, `21-homily-note.tex:18`, `research/renderings.toml:197`, `research/scope.md:9`, `research/source-bindings.toml:357` (`loci = ["83.1, 83.5, 83.8"]`), and `research/source-dispositions.toml:513`.

---

### `B2` — Composed Spanish translations of liturgical prayers printed inside quotation marks (`«...»`)

- **Files & lines:**
  - `sections/03-detailed-commentary.tex:23`: `«consagró la vida doméstica con virtudes inefables»` (Collect)
  - `sections/03-detailed-commentary.tex:121`: `«víctima de propiciación»` (Secret)
  - `sections/03-detailed-commentary.tex:123` and `sections/07-lane-altar-presentation-and-descent-to-nazareth.tex:27`: `«en la sustancia de nuestra mortalidad»` and `«la nueva luz de su inmortalidad»` (Preface of the Epiphany)
  - `sections/03-detailed-commentary.tex:125` and `sections/07-lane-altar-presentation-and-descent-to-nazareth.tex:29`: `«la gloriosa siempre Virgen María, Madre de Dios y Señor nuestro Jesucristo»` and `«bienaventurado José, Esposo de la misma Virgen»` (Common *Communicantes* of the Roman Canon)
  - `sections/03-detailed-commentary.tex:141`: `que «en la hora de nuestra muerte, saliendo a nuestro encuentro tu gloriosa Virgen Madre junto con el bienaventurado José, merezcamos ser recibidos por ti en las moradas eternas» (\latin{in hora mortis nostrae, ...})` (full composed Spanish translation of the Postcommunion petition in `«...»`)
  - `sections/04-lane-hidden-king-and-subjection-of-piety.tex:21`: `«consagró la vida doméstica con virtudes inefables»` (Collect)
  - `sections/07-lane-altar-presentation-and-descent-to-nazareth.tex:5`: `«víctima de placación»` (Secret)
- **Why this blocks:** `guidance/editorial.md` (§ *Rights, quotation, and received prayer*) and `guidance/liturgy/roman-1962-propers.md` (§ *Published text in Spanish (es-US)*) prohibit presenting newly composed Spanish liturgical prayer translations as quoted vernacular prayer texts in `«...»`. This also directly contradicts the leaf's own statements in `sections/02-appointed-text.tex:7`, `sections/09-scope.tex:8`, `propers/verified.md:27`, and `research/production-review.md:16` (*«Las oraciones compuestas se exponen descriptivamente en prosa sin comillas de cita textual»*).
- **Concrete fix:** Remove guillemets around all composed Spanish translations of the Collect, Secret, Epiphany Preface, *Communicantes*, and Postcommunion in every line listed above, keeping them in plain descriptive Spanish prose paired with the italicized Latin (`\latin{...}`), exactly as `02-appointed-text.tex` already does cleanly.

---

### `B3` — Unattributed composed / modern non-Torres-Amat Spanish Scripture quotes printed inline inside `«...»`

- **Files & lines:**
  - `sections/01-opening.tex:8`: `«Verdaderamente tú eres Rey escondido, Dios de Israel Salvador»`
  - `sections/03-detailed-commentary.tex:27`, `sections/06-lane-household-of-charity-peace-and-the-name.tex:9`, `sections/13-concise-themes.tex:17`: `«como escogidos de Dios, santos y amados»` / `«escogidos de Dios, santos y amados»` (Torres Amat Col 3, 12: `como escogidos que sois de Dios, santos, y amados`)
  - `sections/03-detailed-commentary.tex:41`: `«en el nombre del Señor Jesucristo»` (Torres Amat Col 3, 17: `en nombre de nuestro Señor Jesu-Christo`)
  - `sections/03-detailed-commentary.tex:55`: `«Verdaderamente tú eres Dios escondido, Dios de Israel, salvador»` (Torres Amat Is 45, 15: `Verdaderamente eres tú un Dios escondido ó invisible, Dios de Israél, Salvador nuestro.`)
  - `sections/03-detailed-commentary.tex:89` and `sections/04-lane-hidden-king-and-subjection-of-piety.tex:27`: `«Y Jesús crecía en sabiduría, en edad y en gracia delante de Dios y de los hombres»` (Torres Amat Lc 2, 52: `Jesus entre tanto crecia en sabiduría, en edad, y en gracia delante de Dios y de los hombres.`)
  - `sections/03-detailed-commentary.tex:99`: `«Llevaron a Jesús sus padres a Jerusalén para presentarlo al Señor»` (Torres Amat Lc 2, 22: `llevaron al niño á Jerusalem para presentarle al Señor,`)
  - `sections/03-detailed-commentary.tex:107`: `«Todo varón que abra el seno materno será llamado santo para el Señor»` (Torres Amat Lc 2, 23: `Todo varon que nazca el primero, será consagrado al Señor:`)
  - `sections/03-detailed-commentary.tex:129`: `«Descendió Jesús con ellos, y vino a Nazaret, y les estaba sujeto»` (Torres Amat Lc 2, 51: `En seguida se fué con ellos, y vino á Nazareth: y les estaba sujeto.`)
  - `sections/04-lane-hidden-king-and-subjection-of-piety.tex:11`: `«¿Por qué me buscaban? ¿No sabían que debo estar en las cosas de mi Padre?»` (composed *ustedes* verse; Torres Amat Lc 2, 49: `¿Cómo es que me buscabais? ¿No sabiais que yo debo emplearme en las cosas que miran al servicio de mi Padre?`)
  - `sections/05-lane-fathers-house-and-eternal-tabernacles.tex:27`: `«tu padre y yo llenos de aflicción te hemos andado buscando»` (silently modernizes Torres Amat's `afliccion`)
  - `sections/06-lane-household-of-charity-peace-and-the-name.tex:25`: `«todo cuanto hagan... en el nombre del Señor»` and `«Hijos, obedezcan a sus padres en todo, porque esto agrada al Señor»` (composed *ustedes* verses; Torres Amat Col 3, 20: `Hijos, obedeced á vuestros padres en todo: porque esto es agradable al Señor.`)
  - `sections/13-concise-themes.tex:19`: `«Una sola cosa pedí al Señor... habitar en la casa del Señor todos los días de mi vida»` (Torres Amat Sal 26, 4: `Una sola cosa he pedido al Señor, esta solicitaré; y es, el que yo pueda vivir en la Casa del Señor todos los dias de mi vida`)
- **Why this blocks:** Under `guidance/liturgy/roman-1962-propers.md` and `guidance/liturgy/postconciliar-propers.md` (§ *Published text in Spanish (es-US)*), Spanish Scripture placed in quotation marks (`«...»`) must match the declared public-domain Spanish study witness (Félix Torres Amat) verbatim, or be explicitly presented as an unquoted paraphrase/gloss of the Latin/Greek in prose. Presenting unmarked modern *ustedes* translations inside guillemets mimics an uncited Spanish lectionary and contradicts the leaf's declared reliance on Torres Amat. (By contrast, `sections/20-homily.tex` follows the rule cleanly by using indirect discourse throughout with zero `«...»` Scripture quotes.)
- **Concrete fix:** Either remove `«...»` and phrase these Scripture references as indirect discourse or unquoted Spanish glosses paired with the Latin (`\latin{...}`), OR — where an explicit inline quotation is wanted in `main.tex` — quote Torres Amat verbatim (preserving exact orthography, e.g., `afliccion`). Where a gloss of the Latin liturgical adaptation is necessary (e.g., `Rex absconditus`, `Descendit`, `LXX` Is 45, 15), render it cleanly as an explicit parenthetical translation of the cited Latin/Greek clause without posing as a freestanding Spanish Bible verse.

---

### `B4` — Incomplete Creative Commons attribution and raw JSON API URL in `10-references.tex` and `15-concise-apparatus.tex`

- **Files & lines:**
  - `sections/10-references.tex:11, 18`
  - `sections/15-concise-apparatus.tex:14, 15, 17, 18, 19, 21, 22, 24`
- **Direct on-disk evidence:**
  1. **Missing required CC BY 4.0 work URL for Thomas Aquinas, *Super Colossenses*:** `edition.toml` and `THIRD_PARTY.md:2044` for `artifact.thomas-aquinas.super-colossenses.2026-institute-colossians-studies-thompson-english.complete-reading-42a5ccfa` (`CC-BY-4.0`) require credit including the source URL `https://colossiansinstitute.com/2026/09/06/thomas-aquinas/` (and note the 1929 Marietti printing). Both `10-references.tex:18` and `15-concise-apparatus.tex:22` **omit the work URL** completely (and omit *Marietti*).
  2. **Missing Creative Commons license URLs throughout `15-concise-apparatus.tex`:** Every standalone edition must carry complete CC BY-SA 4.0 / CC BY 4.0 / CC0 1.0 attribution. In `15-concise-apparatus.tex`, lines 14 (Ambrose CC BY-SA 4.0), 15 (Ambrosiaster CC BY-SA 4.0), 17 (Jerome PL 24 and Sabbatismus CC BY-SA 4.0), 18 (Augustine part 3 CC BY-SA 4.0), 19 (Cyril PG 70 & PG 72 CC0 1.0), 21 (Bernard Sabbatismus CC BY-SA 4.0), and 24 (Cornelius a Lapide CC0 1.0) print the bare license tag without the required license URL (`https://creativecommons.org/licenses/by-sa/4.0/` or `https://creativecommons.org/publicdomain/zero/1.0/`).
  3. **Raw internal JSON API endpoint instead of public work URL for Ambrosiaster:** Both `10-references.tex:11` and `15-concise-apparatus.tex:15` print `https://sophiascriptura.com/data/idx/text/ambrosiaster-colossenses.json` instead of the canonical public work page `https://sophiascriptura.com/fathers/ambrosiaster-colossenses/` recorded in `edition.toml`, `artifact.toml` (`rights_basis`), and `THIRD_PARTY.md:2447`.
  4. **Sophia Scriptura `/read/` vs canonical work-page URLs:** Check Ambrose (`10-references.tex:10`, `15-concise-apparatus.tex:14`, `21-homily-note.tex:15`), Jerome (`10:13`, `15:17`), and Cyril Luke (`10:15`, `15:19`): while `artifact.toml` `source_url` records `/read/`, `edition.toml`, `artifact.toml` `rights_basis`, and `THIRD_PARTY.md:2287, 2361, 2371` all link the canonical work page without `/read/` (`https://sophiascriptura.com/fathers/ambrose-expositio-lucam/`, `.../jerome-commentarii-isaiam/`, `.../cyril-alexandria-commentarius-lucam/`). Using the verified canonical work pages eliminates any `/read/` 404 risk on single-view works.
- **Concrete fix:**
  - Add `https://colossiansinstitute.com/2026/09/06/thomas-aquinas/` (and note `Marietti, 1929`) to both `10-references.tex:18` and `15-concise-apparatus.tex:22`.
  - Add `\url{https://creativecommons.org/licenses/by-sa/4.0/}` and `\url{https://creativecommons.org/publicdomain/zero/1.0/}` to every CC BY-SA 4.0 and CC0 1.0 entry in `15-concise-apparatus.tex` (lines 14, 15, 17, 18, 19, 21, 24).
  - Replace `https://sophiascriptura.com/data/idx/text/ambrosiaster-colossenses.json` with `https://sophiascriptura.com/fathers/ambrosiaster-colossenses/` in `10-references.tex:11` and `15-concise-apparatus.tex:15`, and align the other Sophia Scriptura URLs to the canonical `/fathers/<slug>/` work pages verified in `THIRD_PARTY.md`.

---

### `B5` — Inflated `verified` evidence state on the remote uninspected 1962 CMAA facsimile in `research/source-bindings.toml`

- **Files & lines:** `research/source-bindings.toml:8–15` (contradicting `propers/verified.md:22`, `research/scope.md:32`, and `sections/09-scope.tex:7`).
- **Quote (`research/source-bindings.toml:8–15`):**
  ```toml
  [[bindings]]
  source_id = "artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf"
  role = "official-control"
  states = ["cataloged", "acquired", "inspected", "verified"]
  loci = ["Proprium de tempore, Sanctae Familiae Iesu, Mariae, Ioseph, pp. 39-40 (PDF pp. 120-121, unidades 261-272)"]
  context = "Facsímil de control de la edición típica del Missale Romanum de 1962 (storage = remote); consultado mediante actas visuales registradas de oraciones, conclusiones, Prefacio y Canon."
  ```
- **Why this blocks:** `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf` has `storage = "remote"` and was not locally acquired or opened in this session. `propers/verified.md:22`, `research/scope.md:32`, and `sections/09-scope.tex:7` candidly state that the seven scriptural Latin propers (units 261, 263, 264, 265, 268, 269, 271) remain pending fresh visual inspection on pp. 39–40. Under `guidance/sources.md` (§ *Research and verification states*: *"These labels are cumulative only when the record actually establishes each one... checking one passage is not examination of a work"*), binding the entire remote facsimile artifact at `states = ["cataloged", "acquired", "inspected", "verified"]` over all `unidades 261-272` inflates verification beyond what was checked. The five separately bound `passage.*` records (bindings #2–#6) already carry the `verified` state for the visually checked orations, rubricae, prefaces, and *Communicantes*.
- **Concrete fix:** Downgrade binding #1 (`cmaa-facsimile-pdf`) to `states = ["cataloged"]` (or remove the redundant whole-artifact binding and retain the five verified `passage.*` bindings #2–#6), and restrict any locus note on it so it never asserts optical verification of units 261, 263, 264, 265, 268, 269, and 271. Recompute its `binding_sha256` in `research/source-dispositions.toml`.

---

### `B6` — Postconciliar liturgical terminology leakage (`Plegaria Eucarística`, `antífona de Comunión`) in a pure 1962 Roman Rite study

- **Files & lines:**
  - `sections/03-detailed-commentary.tex:125`: `queda así unido en el corazón mismo de la Plegaria Eucarística ante el sacrificio del Hijo.`
  - `sections/07-lane-altar-presentation-and-descent-to-nazareth.tex:29`: `Así, el altar reproduce en el corazón mismo de la Plegaria Eucarística la comunión de la Sagrada Familia...`
  - `sections/03-detailed-commentary.tex:129`: `Al recibir el Cuerpo del Señor, la antífona de Comunión extrae una única frase del Evangelio recién proclamado`
  - `sections/07-lane-altar-presentation-and-descent-to-nazareth.tex:33`: `la Iglesia canta la antífona de Comunión: \latin{Descendit Iesus cum eis...}`
- **Why this blocks:** In the 1962 *Missale Romanum*, there is no plural category *Prex Eucharistica* (*Plegaria Eucarística* is postconciliar terminology introduced after Vatican II); the 1962 Missal has solely the **Canon Romano** / **Canon de la Misa** (*Canon Missae*). Likewise, `la antífona de Comunión` is literally the postconciliar IGMR n. 269 phrasing (`src/sources/inventories/liturgical-terms-es-us-v1.toml:167`), whereas the 1962 Missal heading `Communio` is **`la Comunión`** (`liturgical-terms-es-us-v1.toml:248`).
- **Concrete fix:** Replace `la Plegaria Eucarística` with **`el Canon Romano`** (or **`el Canon de la Misa`**) in `03-detailed-commentary.tex:125` and `07-lane:29`; replace `la antífona de Comunión` with **`la Comunión`** (or **`el canto de Comunión`**) in `03-detailed-commentary.tex:129` and `07-lane:33`.

---

### `B7` — Pervasive audit jargon and source-role banner leakage in reader-facing body prose

- **Files & lines:**
  - **Source-role guardrail banners in body prose (15 occurrences):**
    - `sections/03-detailed-commentary.tex:69`: `—testigo de apoyo en este estudio—`
    - `sections/03-detailed-commentary.tex:85`: `—testigo de apoyo transmitido en la \work{Catena Aurea}—`
    - `sections/03-detailed-commentary.tex:87`: `—citados estrictamente como testigos secundarios sobre este Evangelio compartido con \latin{In excelso throno}—`
    - `sections/04-lane-hidden-king-and-subjection-of-piety.tex:9`: `—testigo de apoyo en este estudio—`
    - `sections/04-lane-hidden-king-and-subjection-of-piety.tex:11`: `—testigo de apoyo recogido en la \work{Catena Aurea} de santo Tomás—`
    - `sections/04-lane-hidden-king-and-subjection-of-piety.tex:21`: `—citado aquí como testigo de apoyo sobre el Evangelio compartido—`
    - `sections/05-lane-fathers-house-and-eternal-tabernacles.tex:27`: `citado aquí como testigo de apoyo estrictamente en sus observaciones exegéticas no censuradas`
    - `sections/05-lane-fathers-house-and-eternal-tabernacles.tex:33`: `—estos dos últimos como testigos de apoyo sobre el Evangelio compartido—`
    - `sections/06-lane-household-of-charity-peace-and-the-name.tex:13`: `, testigo de apoyo que lee \latin{vinculum unitatis},`
    - `sections/07-lane-altar-presentation-and-descent-to-nazareth.tex:18`: `testigo de apoyo con declaración explícita de estatus en el apartado de alcance` *(explicitly cites the internal review structure inside a commentary bullet!)*
    - `sections/08-comparison.tex:23`: `testigo de apoyo con declaración de estatus`
    - `sections/14-concise-commentary.tex:17`: `—testigo de apoyo preservado en la \work{Catena Aurea}—`
    - `sections/14-concise-commentary.tex:25`: `testigo de apoyo sobre Lc 2, 42-52`
    - `sections/14-concise-commentary.tex:51`: `citado aquí estrictamente como testigo de apoyo en sus notas exegéticas no censuradas`
    - `sections/14-concise-commentary.tex:57`: `—testigos de apoyo sobre Lc 2, 42-52—`
    - `sections/14-concise-commentary.tex:71`: `; testigo de apoyo`
    - `sections/14-concise-commentary.tex:93`: `; testigo de apoyo`
  - **Repository segment-container jargon (`segmento pp. 597--740`) in reader-facing prose and apparatus:**
    - `sections/13-concise-themes.tex:5` (very first sentence of *Temas y movimiento*!): `\work{AAS} 52 [1960], pp. 597--685, en el segmento pp. 597--740`
    - `sections/09-scope.tex:6`, `sections/10-references.tex:6`, `sections/15-concise-apparatus.tex:5, 10`, `sections/21-homily-note.tex:5`.
  - **Pipeline / OCR audit phrasing in reader-facing appendices:**
    - `sections/09-scope.tex:9`: `obras resumidas en prosa`, `capas digitales de reconocimiento óptico sin colación facsimilar`
    - `sections/15-concise-apparatus.tex:5`: `de reconocimiento óptico sin colación`
- **Why this blocks:** `guidance/editorial.md` (§ *Natural, authentically Catholic Spanish prose (es-US)*) explicitly commands: *"Never leak repository paths, collation notes, source-role banners, or defensive guardrail recitations (e.g., ... `testigos principales / testigos de apoyo`, `estrictamente en las antífonas compartidas`, ...) into body prose, concise studies, or homilies; record verification bounds and historical censures once, concisely, in the scope appendix or Referencias."* Furthermore, `en el segmento pp. 597--740` exposes the repo's internal container-record name (`segment...aas-52-1960-pages-597-740`, whose pp. 730–740 are unrelated acts and an index), which means nothing to a Catholic reader.
- **Concrete fix:**
  - Strip all `testigo de apoyo`, `testigos secundarios`, and `declaración explícita de estatus` parentheticals from body prose in `03`, `04`, `05`, `06`, `07`, `08`, and `14`. Keep concise, natural historical context where relevant (e.g., noting naturally that Guéranger and Schuster wrote on the shared Gospel of *In excelso throno*, and recording Origen's historical censures and supporting-witness boundaries once, cleanly, in `09-scope.tex` and `15-concise-apparatus.tex`).
  - Delete `en el segmento pp. 597--740` / `(segmento pp. 597--740)` from all six reader-facing files (`09`, `10`, `13`, `15`, `21`) — simply cite `\work{AAS} 52 (1960), pp. 597--685`.
  - Rephrase `capas digitales de reconocimiento óptico sin colación facsimilar` / `obras resumidas en prosa` in `09-scope.tex:9` and `15-concise-apparatus.tex:5` into natural reader-facing Spanish (e.g., *«ediciones inglesas o transcripciones digitales aún no cotejadas con facsímil se exponen solo en prosa»*).

---

## Important (`I1`–`I7`)

### `I1` — 1920 English Benziger editorial footnote (`[*Athanasius, on Luke 2:23]`) misattributed to Aquinas's Latin *ST* III, q. 37, a. 3 ad 2

- **Files & lines:**
  - `sections/03-detailed-commentary.tex:111`: `En el texto latino de la \work{Summa Theologiae} (III, q. 37, aa. 3--4), santo Tomás de Aquino reúne la herencia patrística sobre esta ofrenda: cita a san Gregorio de Nisa ...; recoge la enseñanza de san Atanasio de que Cristo fue presentado por nosotros para enseñarnos a presentarnos a Dios...`
  - `sections/07-lane-altar-presentation-and-descent-to-nazareth.tex:5, 17`: `Siguiendo a san Atanasio de Alejandría (a. 3 ad 2), explica que Cristo fue presentado al Señor por causa nuestra...`
  - `sections/14-concise-commentary.tex:79`: `santo Tomás de Aquino (\work{ST} III, q. 37, aa. 3--4, texto latino) reúne a san Gregorio de Nisa sobre el sello virginal intacto de María, a san Atanasio sobre aprender a presentarnos a Dios y a Orígenes contra el dualismo marcionita`
  - `research/scope.md:12`, `research/source-bindings.toml:381`, `proper-components.toml:506, 518`
- **Direct on-disk evidence:**
  - In `src/sources/works/thomas-aquinas/summa-theologiae/editions/2026-12-09-latin-corpusthomisticum-tertia-27-39/artifacts/sth4027-text-9c530903/`, **St. Athanasius is not named anywhere in Latin *ST* III, q. 37** (`[III.37.3.reply-2]` echoes the passage anonymously: *«Ad secundum dicendum quod, sicut filius Dei non propter seipsum factus est homo et circumcisus in carne... sic propter nos sistitur domino, ut discamus Deo praesentare nosipsos.»*).
  - The bracketed attribution `[*Athanasius, on Luke 2:23]` appears solely in the 1920 Benziger English edition (`pg19950`) — the exact type of modern editorial footnote that `research/scope.md:33` and `sections/09-scope.tex:9` explicitly promised not to attribute to Aquinas's text!
  - Where Aquinas *does* name Athanasius for that exact teaching is in **`Catena Aurea in Lucam` (Oxford 1843, p. 80)** (under `ATHAN.`, with an Oxford footnote tracing it to Montfaucon's 1707 *Collectio Patrum*).
- **Concrete fix:** Attribute the Athanasius identification truthfully to Aquinas's **`Catena Aurea in Lucam` (p. 80)** (noting that in Latin *ST* III, q. 37, a. 3 ad 2 Aquinas adopts the same reasoning without naming Athanasius), add St. Athanasius to the parenthetical witness list of *Catena Aurea* in `10-references.tex:18` and `15-concise-apparatus.tex:22` (which justifies keeping `pp. 79--82`), and reassess whether Athanasius belongs in `carrying_authors` of Lane 4 (`proper-components.toml:518`) when his only appearance in Lane 4 is a single indirect *Catena Aurea* excerpt.

---

### `I2` — Unused works, mismatched page ranges, and over-broad loci across all three reference lists (`10`, `15`, `21`) and `renderings.toml`

- **Files & lines:**
  1. `sections/10-references.tex:10` (Ambrose): lists unused **`II.55`** (`main` cites only `II.56--57`, `II.63--65`, and `VIII.74`) and attaches **`pp. 428--429`** (which is exclusively `VIII.74`) to the entire list including Book II (`CSEL 32.4`, pp. 71–77).
  2. `sections/10-references.tex:9` (Athanasius): lists `Sal 83 (84), 1--5` (only `2--5` used); `10-references.tex:15` (Cyril *In Lucam*): lists `Lc 2, 22-24 y 40-52` (only `22-24`, `49`, and `52` used).
  3. `sections/10-references.tex:18` and `sections/15-concise-apparatus.tex:22` (*Catena Aurea in Lucam*): both list **`pp. 79--82`** (unused in prose until `I1` is fixed!) and list **san Gregorio de Nisa** inside *Catena Aurea*, even though Gregory of Nyssa is cited exclusively via Latin `ST III, q. 37, a. 3 ad 1` in both `main.tex` and `synthesis.tex`.
  4. `sections/15-concise-apparatus.tex:12` (Origen): lists **`Homiliae in Lucam XIV y XVIII--XX`**, although `Hom. XVIII` is never cited anywhere in `synthesis.tex` and `Hom. XIV` is never cited by homily number in `synthesis.tex` (`14-concise-commentary.tex:79` only mentions Orígenes via Aquinas `ST III, q. 37`).
  5. `sections/15-concise-apparatus.tex:5, 11` (Félix Torres Amat): the scope paragraph claims Torres Amat `figura solo como texto bíblico de estudio` and line 11 lists it in `Referencias`, yet `synthesis.tex` (`sections/11`–`14`) never quotes or cites Torres Amat once.
  6. `sections/15-concise-apparatus.tex:25` (Guéranger): lists `pp. 159--161`, whereas `14-concise-commentary.tex:57` cites only `pp. 160--161`.
  7. `sections/21-homily-note.tex:13` (*Prefacio de la Epifanía*): listed in homily `Referencias` even though `20-homily.tex` never mentions or alludes to the Preface of the Epiphany (only the white vestments prolonging Epiphany's light in ¶1); also `21-homily-note.tex:18` cites Augustine `§§ 8--9` when `§ 9` is unused (`B1`).
  8. `research/renderings.toml:247–256` (`origenes-in-lc-14-19-20-templo`): key, `locus`, and `notes` falsely claim the rendering covers **`Homilía XIV`** (`unidad del Dios de la Ley y del Evangelio`), whereas the rendered block in `05-lane:29` and `14-concise-commentary.tex:53` contains exclusively Homilies XIX and XX.
  9. `sections/14-concise-commentary.tex:21`: box title labels the abridged Ambrose block `II.63--65`, though the excerpt drops `II.63` entirely and prints only **`II.64--65`**.
- **Concrete fix:** Reconcile every single reference entry and locus across `10-references.tex`, `15-concise-apparatus.tex`, `21-homily-note.tex`, `14-concise-commentary.tex:21`, and `research/renderings.toml:247–256` so every listed work, homily, section, and page range matches what is actually used in that standalone edition — nothing missing, nothing unused.

---

### `I3` — `13-concise-themes.tex` fails `propers-three-documents.md` craft standards for *Themes and Movement*

- **Files & lines:** `sections/13-concise-themes.tex:1–33` (901 words across 10 prose paragraphs).
- **Evidence:**
  1. **Rubric-code throat-clearing instead of an opening thesis (`lines 5–7`):** The opening two paragraphs are saturated with raw rubric citations (`RG 17 b, 72 b y 91 fila 14 frente a la fila 15`, `RG 112 b--c`, `AAS 47`, `RG 117--132`, `RGMR 427--429, 431, 475 a y c, 485 b, 501`, `AAS 54`) rather than opening with the theological question of the feast (`guidance/editorial.md` § *Weigh the subject*, § *Read it aloud*).
  2. **Zero Fathers or Doctors named anywhere in `13-concise-themes.tex`:** Across all four subsections (pp. 4–5), not a single patristic or scholastic witness appears — not Jerome or Cyril on *Rex absconditus*, not Ambrose or Bernard on *pietatis subiectio*, not Augustine on `tabernacula` / `domus`, not Chrysostom on `syndesmos` / `brabeueto`, not Cyril or Aquinas on the Presentation, not Bede on *descendit*. Instead, `13-concise-themes.tex` paraphrases the ten Mass elements sequentially (`Introito` → `Colecta` → `Epístola` → `Gradual` → `Aleluya` → `Evangelio` → `Ofertorio` → `Secreta` → `Comunión` → `Poscomunión`), repeating `11-concise-inventory.tex` at paragraph length.
- **Why this matters:** `guidance/liturgy/propers-three-documents.md` (§ *The first four pages*) requires *Themes and Movement* to be *"a full argument, filled with textual detail and the Fathers' reasoning — what each text says, keeps and omits, and who reads it how — carried across the movement of the Mass,"* while preserving ≤120 words per paragraph and ≤2 consecutive prose paragraphs.
- **Concrete fix:** Move the dense rubric catalogue into a brief single sentence (or leave the full `RG`/`RGMR` roster in `15-concise-apparatus.tex`), open directly with the paradox of the *Rex absconditus* entering the Nazareth workshop and the altar, and weave the key Fathers' concrete textual insights (Jerome, Cyril, Ambrose, Augustine, Chrysostom, Bede, Bernard, Aquinas) directly into the four thematic movements while keeping the clean paragraph cadence (≤120w, ≤2 consecutive paragraphs) so pages 4–5 hold cleanly.

---

### `I4` — `20-homily.tex` drifts toward a sequential Missal tour and patristic authority parade

- **Files & lines:** `sections/20-homily.tex:1–33` (1,576 spoken words, 17 paragraphs).
- **Evidence:** While the prose is warm, idiomatic U.S. Spanish with genuine `ustedes` address, zero lectern imperatives, zero Q&A fragments, zero demographic lists, zero non-Torres-Amat `«...»` quotes, and one unified closing invitation, its structural spine walks nearly element-by-element through the Mass (`Aleluya` ¶1–2 → `Evangelio` ¶3–9 → `Epístola` ¶10–13 → `Ofertorio + Secreta + Canon` ¶14 → `Comunión` ¶15 → `Salmo + Poscomunión` ¶16–17) and stacks **six named Fathers in a row** (`san Beda el Venerable` ¶7, `san Ambrosio de Milán` ¶7, `san Basilio Magno` ¶8, `san Bernardo de Claraval` ¶9, `san Juan Crisóstomo` ¶11–13, `san Agustín` ¶16) accompanied by lecture-style academic stage directions:
  - Line 13: `San Beda el Venerable comentaba hace más de mil doscientos años que...`
  - Line 21: `Predicando en el siglo cuarto sobre este pasaje, san Juan Crisóstomo...`
  - Line 23: `En el griego original, esa palabra evoca al árbitro...`
  - Line 25: `En su homilía siguiente, san Juan Crisóstomo se dirigía...`
  - Line 31: `San Agustín nos recuerda comentando el salmo de esta Misa...`
- **Why this matters:** `guidance/liturgy/propers-three-documents.md` (§ *The homily*) warns against walking the Mass in sequence or turning the pulpit into a scholarly patristic roll call. Six named Fathers with century/homily-sequence markers in a 10-minute homily feels closer to an oralized study guide than a single burning Sunday sermon.
- **Concrete fix:** Trim the named patristic roster to 2–3 deeply integrated voices (for instance, St. Bernard's shock at God obeying in Nazareth, St. John Chrysostom's concrete domestic charity/umpire peace, and St. Augustine's house whose wall is God himself), absorb Bede/Ambrose/Basil naturally into the preacher's own pastoral voice without dropping dates or homily numbers (`hace más de mil doscientos años`, `en el siglo cuarto`, `en su homilía siguiente`, `en el griego original`), and restructure around one unified arc rather than checking off every Mass proper in sequence. Update `21-homily-note.tex` to match the final spoken word count and exact reduced reference list.

---

### `I5` — Unexpanded acronyms on first use in standalone editions (`CC BY-SA 4.0`, `Sent.`, `CC0 1.0`)

- **Files & lines:**
  - `CC BY-SA 4.0` unexpanded on first use in `main.tex`: `sections/03-detailed-commentary.tex:59, 133` and `04-lane:31` (not expanded until `09-scope.tex:9`).
  - `CC BY-SA 4.0` unexpanded on first use in `synthesis.tex`: `sections/14-concise-commentary.tex:13, 29, 89` (not expanded until `15-concise-apparatus.tex:5`).
  - `Sent.` unexpanded in BOTH standalone editions: `sections/03-detailed-commentary.tex:95`, `04-lane:35`, `08-comparison.tex:22`, and `14-concise-commentary.tex:33` (`\work{Sent.} III, d. 14`).
  - `CC0 1.0` partially expanded in `sections/02-appointed-text.tex:7`: writes `Creative Commons [\work{CC0 1.0}]` without `Cero 1.0`.
- **Why this matters:** `guidance/editorial.md` (§ *Translate in the sentence and expand abbreviations*) requires every abbreviation to be expanded on first use within each standalone document.
- **Concrete fix:** Expand `\work{Scriptum super libros Sententiarum} (\work{Sent.})` on first use in `03-detailed-commentary.tex:95` and `14-concise-commentary.tex:33`; expand `Creative Commons Cero 1.0 (\work{CC0 1.0})` in `02-appointed-text.tex:7`; and either expand `Creative Commons Atribución-CompartirIgual 4.0 (\work{CC BY-SA 4.0})` at first appearance in `03-detailed-commentary.tex:59` and `14-concise-commentary.tex:13` or place license tags cleanly in `Referencias` while keeping box captions clean.

---

### `I6` — Unqualified attribution of *Expositiones in Psalmos* (PG 27) to St. Athanasius without noting transmitted/catena authorship

- **Files & lines:** `sections/03-detailed-commentary.tex:11`, `05-lane:19`, `09-scope.tex:10`, `10-references.tex:9`, `14-concise-commentary.tex:47`, `15-concise-apparatus.tex:13`, `research/scope.md:5`.
- **Direct on-disk evidence:** Both `src/sources/inventories/author-standing-v1.toml:803` (*«Athanasius of Alexandria, under whose name the expositions are printed»*) and `THIRD_PARTY.md:2325` (*«Athanasius of Alexandria (printed attribution, CPG 2140), Expositiones in Psalmos»*) explicitly distinguish the printed/transmitted attribution of PG 27 (a Byzantine catena tradition partly incorporating Eusebius and Origen) from undisputed authentic treatises of Athanasius. The study cites PG 27 unconditionally as St. Athanasius of Alexandria with no brief caveat in `09-scope.tex` or `research/scope.md`.
- **Concrete fix:** Add one concise sentence in `sections/09-scope.tex` (and `research/scope.md` / `15-concise-apparatus.tex`) noting that *Expositiones in Psalmos* (PG 27, CPG 2140) is transmitted in the patristic catena tradition under the printed name of St. Athanasius of Alexandria.

---

### `I7` — Metadata discrepancies across `proper-components.toml`, `source-bindings.toml`, and `source-dispositions.toml`

- **Files & lines:**
  1. **`proper-components.toml` omits cited lane authors:**
     - Lane 1 (`proper-components.toml:420–430`): omits **Bede**, who is explicitly cited in `04-lane:29` (*«San Beda (\work{Homilia XII}; \work{PL} 94, cols. 67--68)»*).
     - Lane 2 (`proper-components.toml:452–466`): omits **Alfredo Ildefonso Schuster**, who is explicitly cited in `05-lane:33`.
     - Lane 4 (`proper-components.toml:500–520`): omits **Cornelius a Lapide**, who is explicitly cited in `07-lane:33`.
  2. **`research/source-bindings.toml:266` (Ambrose `loci`):** Lists `["2.56", "2.63", "2.64", "2.65", "8.74"]`, omitting **`"2.57"`** even though `03-detailed-commentary.tex:109` directly translates II.57 (`source.txt` line 111).
  3. **`research/source-dispositions.toml:402` (Ambrose `passage_ids`):** Admits `2-63` and `8-73`, omitting the existing verified Catena passage `passage.ambrose.expositio-evangelii-secundum-lucam.2026-sophia-scriptura-csel32-latin.2-55` (which directly covers lines 109–111, i.e., II.55–57!).
  4. **`research/source-dispositions.toml:628` (Ambrosiaster `passage_ids`):** Lists `3-8` and `3-17` alongside `3-14` and `3-16`, even though the study never cites Ambrosiaster on Col 3:8 or Col 3:17.
- **Concrete fix:** Add Bede (Lane 1), Schuster (Lane 2), and Cornelius a Lapide (Lane 4) to `authors` in `proper-components.toml` (keeping Schuster and Cornelius a Lapide outside `carrying_authors`); add `"2.57"` to Ambrose's `loci` in `source-bindings.toml:266`; add Ambrose `2-55` and drop unused Ambrosiaster `3-8` / `3-17` in `source-dispositions.toml` (refreshing affected `binding_sha256` hashes).

---

## Minor / Polish (`P1`–`P6`)

### `P1` — Translation precision details in four `own-rendering` blocks
- **`agustin-enarr-sal-26-7-casa` (`03-detailed-commentary.tex:47`, `14-concise-commentary.tex:39`):** Augustine's Latin reads *«Hoc ergo dixit ad Dominum, Concupivi hanc, Unam petii, Hanc requiram.»* The Spanish (`Por eso dijo al Señor: «Una sola cosa pedí al Señor, esta buscaré».`) silently drops `Concupivi hanc` without `[...]` and repeats `al Señor` inside the guillemets. Restore `«Esta deseé, una sola cosa pedí, esta buscaré»` (or insert `[...]`).
- **`ambrosio-in-lc-2-63-65-piedad` (`03-detailed-commentary.tex:81`, `14-concise-commentary.tex:21`):** Ambrose's Old Latin lemma in CSEL 32.4 (`source.txt` line 118) has present-tense `nescitis` (`¿No saben...?`), rendered as Vulgate imperfect `¿No sabían...?`. Matching `¿No saben` preserves Ambrose's actual Latin text.
- **`agustin-enarr-sal-83-1-lagares` (`05-lane:13`):** In Line 58 (`In Ps. 83 § 5`), `Ergo in pressuris tentationum constituti` is compressed to `Puestos aquí` (omitting `en las presiones de las tentaciones`). Render in full when repairing `B1`.
- **`origenes-in-lc-14-19-20-templo` (`05-lane:29`, `14-concise-commentary.tex:53`):** Migne PL 26 (`homiliae-in-lucam.txt`) prints `Non invenerunt inter cognatos` twice (`quia divina majora erant notitia scientiaque mortali`); rendering the second clause `ni entre los conocidos` aligns sensibly with Luke 2:44 (`inter cognatos et notos`) and the following `notitia`, and deserves a brief note in `research/renderings.toml`.

### `P2` — Isolated AI clichés and unsupported compiler-intent phrasing
- `sections/03-detailed-commentary.tex:29`: `despliega una gradación deliberada` → drop unsupported `deliberada` (`despliega una gradación`).
- `sections/03-detailed-commentary.tex:69`: `añade dos precisiones luminosas` → replace evaluative cliché `luminosas` with concrete phrasing (e.g., `añade dos precisiones: una filológica y otra eucarística`).
- `sections/07-lane:5` (`traza un puente directo`), `07-lane:29` (`sella la unidad litúrgica`), `08-comparison.tex:5` (`trabazón doctrinal rigurosa`), and editorial repetition of `traba`/`traban` (`06-lane:31`, `12-concise-overview.tex:6` — keep `las vigas que la traban` inside Chrysostom's direct Greek rendering of `ἱμαντώσεις`, vary elsewhere).

### `P3` — Dense inline rubric citations front-loaded in `01-opening.tex:4–6`
- Like `13-concise-themes.tex:5–7`, the first two paragraphs of `sections/01-opening.tex` stack heavy parenthetical rubric codes (`RG 72`, `72 b`, `AAS 52 p. 607`, `RG 91 fila 14 frente a fila 15`, `RG 17 b`, `112 b--c`, `AAS 47`, `RG 117--132`, `RGMR 431`, `475 a y c`, `485 b`, `501`, `AAS 54`) before reaching the feast's mystery in line 8. Moving the full legal-citation string into a clean opening rubric table or leaving the exhaustive parenthetical list to `09-scope.tex` will make the opening far more readable aloud.

### `P4` — Moderate duplication between `03-detailed-commentary.tex` and `04–07` lanes
- Several patristic analyses (Ambrose II.64–65, Cyril PG 70/72, Aquinas *ST* III q. 12 a. 2 & q. 37 aa. 3–4, Chrysostom Hom. VIII, Ambrosiaster `vinculum unitatis`, Bede `arcem tanti mysterii`) are expounded at paragraph length in `03-detailed-commentary.tex` and repeated substantially in `04–07`. Tightening `03` around element-level textual/liturgical mechanics and letting `04–07` carry the thematic synthesis would remove noticeable repetition.

### `P5` — Stale verification claims in `research/production-review.md`
- Once `B1`–`B7` and `I1`–`I7` are resolved, update `research/production-review.md`, which currently claims zero guillemets around liturgical prayers (`line 16`, contradicted by `B2`), complete open-license attributions in `10` and `15` (`line 18`, contradicted by `B4`), and zero unused works in `21-homily-note.tex` (`line 12`, contradicted by `I2`).

### `P6` — Minor page-range inconsistency for Schuster (`pp. 405--407` vs `pp. 406--407`)
- `sections/09-scope.tex:10` and `research/scope.md:29` write `pp. 405--407`, whereas `10-references.tex:21`, `15-concise-apparatus.tex:25`, and `source-bindings.toml:484` write `pp. 406--407` (p. 405 is the heading/Introit of *In excelso throno*; Lc 2, 42-52 commentary is on pp. 406–407). Standardize on `pp. 406--407`.

---

## Explicitly Verified Clean & Audit Bounds

### Verified directly on disk and passing
1. **1960 *Codex rubricarum* & 2027 calendar accuracy:**
   - Exact verbatim JSON output of `tools/tpt calendar-days day --calendar roman-1962 --date 2027-01-10 --format json` confirmed in `research/context.md:16`.
   - 2nd-class Feast of the Lord (`RG 91` row 14 over Sunday row 15), zero Sunday commemoration (`RG 17 b`, `RG 112 b–c`, *Cum nostra hac aetate* `AAS 47 [1955], p. 220`), white vestments under verified **`RG 117–132`** (zero unverified `RG 118` or `RG 119–122` citations), `AAS 52 (1960), pp. 597–685` segment kept strictly at `inspected` (never inflated to `verified`), Epiphany Preface (`RGMR 485 b`, Mame 1922 p. 330), common *Communicantes* with St. Joseph (`RGMR 501`, `AAS 54 [1962], p. 873` restricted source with 0 bytes retained/reproduced, Mame 1922 p. 341), and prayer conclusions (`RG 115 d` for Collect/Postcommunion; `RG 115 b` for Secret *Per eundem...* verified verbatim against `temporal-holy-family-orations.toml`, Mame 1922 p. 502, and `christmas-handbook-1962-rg-115-a-c.toml`).
2. **Primary-source blocks verified verbatim / faithful:**
   - All **9 Félix Torres Amat blocks** in `sections/02-appointed-text.tex` match `src/sources/bibles/torres-amat/chapters/` character-for-character (`EXACT=True`), and all editorial glosses flagged in `02-appointed-text.tex:49, 81, 95` are real printed Torres Amat text (zero fabricated scan-collation claims).
   - All **3 Sabbatismus published Spanish blocks** (`jeronimo-in-is-45-15-escondido`, `bernardo-missus-1-7-8-obediencia`, `bernardo-missus-2-sabiduria`) match `src/sources/` verbatim across `main.tex` and `synthesis.tex` and track PL 24 / PL 183 accurately.
   - Direct Greek/Latin `own-rendering` blocks for **Chrysostom Hom. VIII–IX** (no fabricated monk quote), **Ambrose II.56–57, II.63–65, VIII.74**, **Cyril PG 70 & PG 72**, **Athanasius PG 27**, **Ambrosiaster PL 17**, **Aquinas *ST* III q. 37 aa. 3–4**, **Origen Hom. XIX–XX**, and **Cornelius a Lapide Is 45:15** translate directly from tracked original-language files (with only the minor details in `B1`, `I2`, and `P1`).
   - **Bede *Homilia XII* (`PL 94 cols. 63–68`)** raw DjVuTXT OCR is strictly summarized in prose (zero `spanishwitness` block quotations); **Aquinas *ST* III q. 12 a. 2** preserves `ut quibusdam videtur` without attributing the 1920 English bracketed footnote to Aquinas; **Guéranger (pp. 159–161)** and **Schuster (pp. 406–407)** are strictly bounded to Lc 2, 42-52 and excluded from `carrying_authors`; **Origen's** standing/censures match `author-standing-v1.toml` and he is excluded from `carrying_authors`; **Epiphanius** is not falsely claimed in `author-standing-v1.toml` and is excluded from `carrying_authors`.
3. **Spanish (`es-US`), structure, and automated checks:**
   - Zero *vosotros*/*vuestro*/*os* forms in prose or any of the 16 `own-rendering` blocks (appearing solely inside quoted Torres Amat Scripture blocks).
   - Zero occurrences of `oración colecta`, `oración sobre las ofrendas`, `oración después de la Comunión`, `primera lectura`, or `solemnidad` for 1962 (`solemnidad` appears solely inside Torres Amat Lc 2, 42).
   - Dual psalm numbering (`Sal 26 [27]`, `Sal 83 [84]`) applied consistently across every `.tex` psalm citation.
   - Zero authored biblical dates outside the generated `chronology.toml` tables; unnumbered `\section*{Referencias}` in all three editions (`10`, `15`, `21`); zero closing roll calls or templated `Alcances y límites` subsections in lanes `04–07`.
   - `sections/13-concise-themes.tex` prose paragraph lengths independently verified at 75–107 words (all ≤120w, max 2 consecutive per subsection); `sections/20-homily.tex` spoken word count independently verified at **1,576 words** (matches `21-homily-note.tex`).
   - Read-only CLI validators executed and passed: `tools/tpt check-content-preflight` (all four scopes: `research`, `synthesis`, `homily`, `leaf`), `tools/tpt check-proper-components --phase content` (`1 valid`), `tools/tpt check-web-edition` (`1 eligible`), `tools/tpt check-generation-metadata` (`1 canonical`), and `tools/tpt document-schema check --phase content` (`0 content schema errors`).

### Audit bounds (what was NOT independently re-executed)
- **PDF compilation & visual page inspection:** Because `make` generates edition revision stamps (`*.revision.tex`) and writes compiled PDFs/auxiliary files under `build/`, PDF compilation was not re-run via `make` under this read-only audit scope. Consequently, the rendered page counts (`41 / 12 / 5` pp.), zero-overfull claims, and `synthesis.aux` zref anchors (`inventory`/`overview` p. 1, `chronology` pp. 2–3, `themes` pp. 4–5, `commentary` p. 6+) reported in `research/production-review.md`, as well as the rendered HTML/Markdown SHA-256 hashes in `web-edition.toml`, were audited at the source-text level only and remain to be re-verified by `make` after the fixes above are applied.
