# Independent Cold Review — `07-sunday-within-octave-of-nativity` (`1962`, `es-US`, Gemini)

- **Reviewed leaf:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/07-sunday-within-octave-of-nativity`
- **Occasion:** *Dominica infra octavam Nativitatis Domini* (II class, Sunday 27 December 2026, *Missale Romanum* 1962, pp. 22–23)
- **Reviewer scope:** Cold audit of all three editions (`main.tex` / `sections/01–10`, `synthesis.tex` / `sections/11–15`, `homily.tex` / `sections/20–21`), `propers/verified.md`, `research/{context,scope,interpretations,production-review}.md`, `research/{source-bindings,source-dispositions,renderings,review-dependencies}.toml`, `web-edition.toml`, and `publication.toml`, directly collated against primary witnesses in `src/sources/`.
- **Summary verdict:** **DO NOT SHIP AS-IS.** Strong 1962 calendar/occurrence logic, faithful verbatim Torres Amat and published Spanish blocks, well-constructed homily cadence, and clean automated preflight (`check-proper-components --phase content` and `check-content-preflight --edition leaf` exit 0), **but blocked by 10 hard defects** (scrambled *Hadrianum* prayer attribution with fabricated liturgical narrative, composed Spanish vocal liturgical prayer in `«...»`, fabricated Dom Guéranger Collect summary and wrong pages, silent deletion of `Origenes, et` inside St. Thomas Aquinas's direct block quote, corrupted Latin `reciperemus` for `recipiamus` inside St. Augustine's direct block quote, authored biblical date outside `chronology.toml`, inflated `verified` states / uncollated raw-OCR block quotations / unbound `AAS 54`, unlabeled non-Torres-Amat inline Scripture quotes including a misquote of Torres Amat, missing mandatory CC BY-SA 4.0 Leipzig attribution for Ambrose *Apologia David*, and the external shared-template Page 2 chronology overflow in `synthesis.pdf`), plus **7 Important** and **5 Minor/Polish** findings.

| Severity | Count | Identifiers |
| --- | ---: | --- |
| **Blocking** | **10** | `B1`–`B10` |
| **Important** | **7** | `I1`–`I7` |
| **Minor / Polish** | **5** | `P1`–`P5` |

---

## Blocking Findings (`B1`–`B10`)

### `B1` — Scrambled *Hadrianum* Prayer Attribution (`p. 104, fol. 102v`) and Fabricated Liturgical-Theology Narrative

- **Direct primary-source verification on disk:** In `src/sources/works/catholic-church/sacramentarium-gregorianum-hadrianum/editions/wilson-1915/artifacts/pdf-text-layout-6ca97fd7/source.txt`:
  - The **Collect** (*Omnipotens sempiterne Deus, dirige actus nostros...*) stands **only** on **p. 16** (`ORATIO IN ALIA DOMINICA`, after the Octave of Christmas) and **p. 164 (fol. 159v)** (`VII. DOMINICA II. POST NATALE DOMINI` in the Supplement). Wilson's own index confirms: `dirige actus nostros, 16, 164.`
  - **p. 104 (fol. 102v)** (`SABBATUM AD SANCTUM PETRUM IN XII. LECTIONES`, September Ember Saturday) holds the **Secreta** (*Super oblata*: `Concede quaesumus omnipotens deus . ut oculis tue maiestatis munus oblatum...`), **not** the Collect (the first Collect on p. 104 is `Omnipotens sempiterne deus . qui per continentiam salutarem...`).
- **Defect locations & quotes:** Although `propers/verified.md` (L29, L35), `research/scope.md` (L10, L16), `research/interpretations.md` (L52), and `research/source-bindings.toml` (L247) recorded the witnesses accurately, **every reader-facing TeX file and `research/production-review.md` scrambled the prayer**, falsely attributing the **Collect** to September Ember Saturday (`p. 104, fol. 102v`) and building a fictional pastoral narrative around a "deliberate transplant" of seasonal-fast penitential prayers into Christmas:
  - `sections/03-detailed-commentary.tex` L21: *"en el Sacramentario Gregoriano Hadrianum (Wilson 1915, p. 104, fol. 102v) aparece como primera colecta del Sábado de las Témporas de septiembre (Sabbato in XII lectionibus), donde pide la rectitud moral de las obras al término del ayuno estacional."*
  - `sections/07-lane-midnight-word-exile-return-and-altar-purification.tex` L5, L47 (`\subsection{Las tres oraciones del altar: Témporas de septiembre y Domingo de Ramos en Navidad}`), L49 (*"la Colecta Omnipotens sempiterne Deus, dirige proviene del Sábado de las Témporas de septiembre [p. 104, fol. 102v]"*), L51 (*"Este trasplante deliberado de oraciones penitenciales y pasionales al corazón blanco de la Octava navideña..."*).
  - `sections/09-scope.tex` L7: *"p. 104 fol. 102v para la Colecta en el Sábado de Témporas de septiembre"*.
  - `sections/10-references.tex` L7 & `sections/15-concise-apparatus.tex` L10: cite `p. 104 (fol. 102v)` while omitting `p. 16` and `p. 164 (fol. 159v)`.
  - `sections/13-concise-themes.tex` L13: *"Procedente del Sábado de las Témporas de septiembre en el Hadrianum (p. 104, fol. 102v)..."*.
  - `research/production-review.md` L24: *"p. 104 (`fol. 102v`, September Ember Saturday Collect)"*.
- **Concrete fix:** Correct every locus across `03`, `07`, `09`, `10`, `13`, `15`, and `production-review.md`: assign the Collect to **p. 16** (`ORATIO IN ALIA DOMINICA`) and **p. 164 (fol. 159v)** (`Dominica II post Natale Domini`), assign **p. 104 (fol. 102v)** strictly to the **Secreta** (*Super oblata*, September Ember Saturday, echoing Palm Sunday p. 46, fol. 45), remove the fabricated Ember-Saturday Collect narrative and `trasplante deliberado` speculation, and update the subsection title in `07-lane` L47.

---

### `B2` — Composed Direct Spanish Translations of Liturgical Prayers in Quotation Marks (Received-Prayer Rule Violation)

- **Policy violated:** `guidance/editorial.md` (*Rights, quotation, and received prayer*) and `guidance/liturgy/roman-1962-propers.md` (*Published text in Spanish*) prohibit publishing newly composed or AI-translated Spanish texts of vocal liturgical prayers; where no public-domain received Spanish liturgical translation is held, only third-person descriptive exposition is permitted.
- **Defect locations & quotes:**
  - `sections/03-detailed-commentary.tex` L81 prints a verbatim composed second-person Spanish vocal translation of the Nativity Preface inside `«...»`: `«por el misterio del Verbo encarnado ha resplandecido a los ojos de nuestra mente una nueva luz de tu claridad, para que, mientras conocemos visiblemente a Dios, seamos arrebatados por él al amor de las realidades invisibles»`.
  - `sections/05-lane-fullness-of-time-and-adoption-of-sons.tex` L61 quotes a composed Spanish translation of the Collect's final clause inside `«...»`: `«en nombre de su Hijo amado merezcamos abundar en buenas obras»`.
  - Both directly contradict `sections/09-scope.tex` L8 (*"se exponen descriptivamente en español fiel sin componer fórmulas de oración vocal"*) and `sections/15-concise-apparatus.tex` L5 (*"sin componer oración vocal"*).
- **Concrete fix:** Replace both quoted prayer translations with unquoted third-person descriptive exposition (matching the sound approach in `sections/02-appointed-text.tex` L35 and L121), citing brief Latin clauses (`\latin{nova mentis nostrae oculis lux...}`, `\latin{in nomine dilecti Filii tui...}`) where helpful.

---

### `B3` — Fabricated Dom Prosper Guéranger Collect Summary & Wrong Page Citations (`The Liturgical Year`)

- **Direct primary-source verification on disk:** In `src/sources/works/prosper-gueranger/the-liturgical-year/editions/1868-english-duffy-volume-2-christmas-1/artifacts/ia-djvu-text-975e7e8e/liturgicalyear02gura_djvu.txt`:
  - The chapter for Sunday within the Octave of Christmas spans **pp. 374–381** (Mass proper pp. **375–380**; Vespers begins on **p. 381**), in *Christmas, Vol. I* (series vol. 2).
  - Guéranger's **Collect** commentary is on **p. 376** (p. 377 is the Epistle!). Its actual content is: *"In the Collect, the Church prays to be directed by that divine rule, which was taught us by our Saviour, the Sun of Justice, who shone upon us in order to enlighten and guide our steps in the path of good works."* It says **nothing** about the angels' song of good will in Bethlehem or Christmas peace.
  - Guéranger's **Postcommunion** commentary is on **p. 380** (p. 381 is Vespers).
- **Defect locations & quotes:**
  - `sections/03-detailed-commentary.tex` L23: *"Dom Prosper Guéranger, O.S.B. (The Liturgical Year, vol. 2, p. 377), observa que la Iglesia prolonga aquí el eco del beneplácito divino cantado por los ángeles en Belén, enseñando que la verdadera paz de Navidad consiste en conformar cada acción al querer del Padre por medio de su Hijo."* (Both page and content are wrong.)
  - `sections/03-detailed-commentary.tex` L97: cites `p. 381` for the Postcommunion instead of **p. 380**.
  - `sections/10-references.tex` L22, `sections/15-concise-apparatus.tex` L21, `research/interpretations.md` L52, `research/source-bindings.toml` L564, `research/source-dispositions.toml` L784, and `research/production-review.md` L19 cite the truncated range `pp. 377--381`.
- **Concrete fix:** Rewrite `03-detailed-commentary.tex` L23 to accurately summarize Guéranger p. 376 (the Church praying to be guided by the divine rule taught by our Saviour, the Sun of Justice, who enlightens and directs our steps in the path of good works); correct `03` L97 to `p. 380`; and fix the chapter/Mass range to `Christmas, Vol. I, pp. 374--381` (Mass `pp. 375--380`) across `10`, `15`, `interpretations.md`, `source-bindings.toml`, `source-dispositions.toml`, and `production-review.md`.

---

### `B4` — Silent Deletion of `Origenes, et` Inside Direct Block Quotation of St. Thomas Aquinas (`ST` III, q. 27, a. 4, ad 2)

- **Direct primary-source verification on disk:** In `src/sources/works/thomas-aquinas/summa-theologiae/editions/1903-leonine-pars-tertia-vol-11/artifacts/sth4027-text-9c530903/source.txt`:
  > `[III.27.4.reply-2] Ad secundum dicendum quod illud verbum Simeonis Origenes, et quidam alii doctores, exponunt de dolore quem passa est in Christi passione.`
- **Defect location & quote:** `sections/04-lane-sign-of-contradiction-and-sword-of-the-cross.tex` L66 silently omits `Origenes, et` without any ellipsis (`[...]`), rendering:
  > *"A lo segundo hay que decir que aquella palabra de Simeón la exponen algunos doctores acerca del dolor que padeció en la Pasión de Cristo."*
- **Why this blocks:** Silently doctoring a primary Doctor's direct quotation to erase his explicit historical citation of Origen alters the witness to smooth over the study's own critique of Origen's *infidelitatis gladius*.
- **Concrete fix:** Restore the exact rendering (`Orígenes y algunos otros doctores`) in `04-lane` L66, and add a brief sentence in the surrounding prose explaining how St. Thomas cites that reading in the context of the Virgin's maternal sorrow while expressly excluding all sin or defect of faith.

---

### `B5` — Corrupted Latin Citation (`reciperemus` for `recipiamus`) Inside St. Augustine's Direct Block Quotation (`In Galatas` § 30)

- **Direct primary-source verification on disk:** In `src/sources/works/augustine/epistolae-ad-galatas-expositio/editions/2026-09-05-wikisource-migne/artifacts/latin-text-3c30e01a/text.txt` (§ 30):
  > `Nec dixit, accipiamus; sed, recipiamus: ut significaret hoc nos amisisse in Adam, ex quo mortales sumus.`
- **Defect locations & quotes:**
  - `sections/05-lane-fullness-of-time-and-adoption-of-sons.tex` L46 & `sections/14-concise-commentary.tex` L46 (inside Augustine's direct `spanishwitness` block): *"Ni dijo «recibamos» (`\latin{accipiamus}`), sino «recobremos» (`\latin{reciperemus}`), para significar que esto lo habíamos perdido en Adán."*
  - Propagated to `sections/05-lane-fullness-of-time-and-adoption-of-sons.tex` L43, `research/renderings.toml` L242, and `research/interpretations.md` L28.
- **Why this blocks:** Augustine is commenting on his Old Latin/Itala present subjunctive **`recipiamus`** paired against `accipiamus`, not the Vulgate imperfect subjunctive `reciperemus`. Substituting `reciperemus` misquotes Augustine's Latin inside a direct quotation and creates an impossible tense mismatch inside his sentence.
- **Concrete fix:** Restore `\latin{recipiamus}` in `05-lane` L43 & L46, `14-concise-commentary.tex` L46, `research/renderings.toml` L242, and `research/interpretations.md` L28; if helpful, note in body prose that the Vulgate and 1962 Missal use the imperfect `reciperemus` with the same `re-` prefix.

---

### `B6` — Authored Biblical Composition Date Outside the Shared Chronology Corpus

- **Policy violated:** `guidance/liturgy/roman-1962-propers.md` and `guidance/scripture-chronology.md` §14 require every biblical date to come exclusively from the shared chronology corpus.
- **Defect location & quote:** `sections/03-detailed-commentary.tex` L27:
  > *"En el cuerpo de la Carta a los Gálatas, escrita hacia el año 49--55 d. C. para frenar la pretensión de algunos predicadores judaizantes..."*
- **Contradictions on disk:**
  - `generated/scriptural-date-location.tex` L63 gives Galatians' preferred corpus date as `A.D. 58` (with alternatives `A.D. 49--50`, `c. A.D. 53--54`, `A.D. 56`, `A.D. 57--58`); `49--55` appears nowhere in `chronology.toml`.
  - Directly contradicts `sections/09-scope.tex` L11 (*"Toda datación histórica o de composición de los libros bíblicos corresponde exclusivamente al cuadro cronológico compartido de la sección anterior, sin suplir fechas que las fuentes dejan abiertas"*).
  - Note: `check-content-preflight` missed this only because its screen checks English `A.D.`/`B.C.` tokens rather than Spanish `d. C.`.
- **Concrete fix:** Delete `"escrita hacia el año 49--55 d. C."` from `sections/03-detailed-commentary.tex` L27 (e.g., *"En el cuerpo de la Carta a los Gálatas —dirigida a frenar la pretensión..."*), leaving dating strictly to the generated chronology table.

---

### `B7` — Inflated `verified` States, Uncollated Raw-OCR Block Quotations, False 1962 Collation Claims & Unbound `AAS 54`

1. **Remote/unresolved 1962 PDF marked `verified` & false claim in `09-scope.tex`:** `research/source-bindings.toml` binding #1 (`artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`, `storage = "remote"`, `rights_status = "unresolved"`) declares `states = ["cataloged", "acquired", "inspected", "verified"]`, and `sections/09-scope.tex` L7 asserts *"Los diez elementos propios... están verificados sobre la edición típica del Missale Romanum de 1962"*. Yet `propers/verified.md` L15 and `research/scope.md` L27 explicitly admit that the remote PDF was not locally accessible and that the 7 scriptural propers were **not** visually collated against 1962 page images.
2. **Incipit-only passage misrepresented:** `research/source-bindings.toml` binding #4 (`christmas-handbook-1962-propers-collation`, L32) claims it *"verifica los diez propios y variantes litúrgicas de Dominica infra octavam Nativitatis Domini"*, whereas the actual passage record on disk is explicitly **incipit-level only** (`Introit, Collect, Gal. 4, 1-7, Luc. 2, 33-40` — omitting Gradual, Alleluia, Offertory, Secret, Communion, and Postcommunion).
3. **Uncollated raw-OCR artifacts marked `verified` and quoted as primary witnesses:** Bindings #25 (Pustet 1862 OCR), #30 (*Hadrianum* OCR), #31 (*Gelasianum* OCR), #47 (Bede PL 92 raw OCR), #67 (Schuster machine-text OCR), #68 (Guéranger raw OCR), #69 (Rupert PL 170 raw OCR), and #70 (Sicard PL 213 raw OCR) are all marked `verified` in `source-bindings.toml`, despite explicit warnings in their `artifact.toml` records (*"Wording quoted from it must be collated against the page images"*) and despite `research/source-dispositions.toml` simultaneously flagging #47, #67, #68, #69, and #70 with `missing_criteria = ["facsimile-collation-of-raw-ocr"]`. Worse, **Bede (#47 — whose OCR corrupts columns and drops `Verbum` completely)**, **Rupert (#69)**, and **Sicard (#70)** are printed as full direct `spanishwitness` block quotations (`04-lane` L59, `07-lane` L13, L17, L39, `14-concise-commentary` L23, L89) without facsimile collation.
4. **Unbound cited authority (`AAS 54, p. 873`) & unbound rubrics:** Eight section files (`01` L4, `02` L115, `03` L81, `09` L6, `10` L6, `13` L7, `15` L5/L10, `21` L5/L13) cite `AAS 54 (1962), p. 873` (*Novis hisce temporibus*, St. Joseph in the Canon), yet `passage.holy-see.acta-apostolicae-sedis.volume-54-1962.p-873` — which exists and is `verified` in `src/sources/` — is **missing from `research/source-bindings.toml`**. Likewise `RG 64`, `RG 95`, and `RG 119--122` are cited across all three editions without bound verified passage records in `source-bindings.toml`.
- **Concrete fix:** Downgrade uncollated OCR artifacts (#25, #30, #31, #47, #67–#70) and remote CMAA PDF (#1) in `source-bindings.toml` to honest states (`inspected`/`cataloged`); correct binding #4's notes to reflect incipit-only scope; state the open 7-proper 1962 collation limit candidly in `09-scope.tex` L7 and `15-concise-apparatus.tex` L5; either collate Bede, Rupert, and Sicard against facsimile page images into verified passages or convert their uncollated OCR block quotes to prose summary; bind `passage.holy-see.acta-apostolicae-sedis.volume-54-1962.p-873` (and reconcile `source-dispositions.toml` digests).

---

### `B8` — Unlabeled Non-Torres-Amat Inline Scripture Quotations in `«...»` & Misquotation of Torres Amat

- **Policy violated:** `guidance/liturgy/roman-1962-propers.md` and `guidance/editorial.md` prohibit presenting newly composed Spanish Scripture translations inside quotation marks (`«...»`) without attribution, where they masquerade as a published Spanish Bible; `sections/09-scope.tex` L8 also tells the reader that Spanish Scripture quotations reproduce Torres Amat.
- **Direct misquotation of Torres Amat:**
  - `sections/03-detailed-commentary.tex` L9 and `sections/13-concise-themes.tex` L11 quote Sab 18, 15 as `«cual terrible guerrero»`, whereas Torres Amat (`sections/02-appointed-text.tex` L19 and tracked TSV) prints **`cual terrible campeon`**.
- **Unlabeled composed full-verse / clause quotations in `«...»`:**
  - `sections/03-detailed-commentary.tex` L29 (full Gal 4, 4-5), L47 (`«más hermoso que los hijos de los hombres»`, vs Torres Amat `Tu eres el mas hermoso de los hijos de los hombres`), L65 (Lc 2, 39), L85 (full Mt 2, 20: `«Toma al niño y a su madre, y vete a la tierra de Israel: porque han muerto los que atentaban contra la vida del niño»`, vs Torres Amat `Levántate, toma al niño y á su madre, y vete á la tierra de Israel: porque ya murieron los que buscaban la vida del niño`).
  - `sections/04-lane-sign-of-contradiction-and-sword-of-the-cross.tex` L5 (full Lc 2, 34-35), L37 (`«todos ustedes se escandalizarán»` Mt 26, 31).
  - `sections/05-lane-fullness-of-time-and-adoption-of-sons.tex` L53 (full Gal 4, 6-7 in *ustedes* form, vs Torres Amat's *vosotros* text).
  - `sections/06-lane-royal-beauty-and-girded-humility.tex` L5 (Sal 44, 3; Sal 92, 1), L47 (Sal 92, 2).
  - `sections/07-lane-midnight-word-exile-return-and-altar-purification.tex` L23 & L33 (Mt 2, 20).
  - `sections/13-concise-themes.tex` L19 (Sal 44, 3).
- **Concrete fix:** Correct `«cual terrible guerrero»` to either unquoted prose glossing `\latin{durus debellator}` or verbatim Torres Amat (`«cual terrible campeon»`); convert all remaining full-verse and clause composed inline Scripture quotes (`03` L29/L47/L65/L85, `04` L5/L37, `05` L53, `06` L5/L47, `07` L23/L33, `13` L19) into unquoted indirect prose exposition or Latin glosses (`\latin{...}`).

---

### `B9` — Missing Mandatory CC BY-SA 4.0 Upstream Attribution (`OpenGreekAndLatin / University of Leipzig`) for St. Ambrose *Apologia prophetae David*

- **Direct license verification on disk:** `src/sources/works/ambrose/apologia-prophetae-david/editions/2026-sophia-scriptura-csel-32-2/artifacts/complete-normalized-43c79366/artifact.toml` (binding #44) requires attributing the upstream creator under CC BY-SA 4.0:
  > `Karl Schenkl, CSEL 32.2 (1897) printed text is public domain; the digital Latin text from OpenGreekAndLatin/csel-dev (University of Leipzig), presented on Sophia Scriptura, is licensed under CC BY-SA 4.0.`
- **Defect locations:** `sections/09-scope.tex` L9, `sections/10-references.tex` L13, and `sections/15-concise-apparatus.tex` L16 credit **only** `Sophia Scriptura` for *Apologia prophetae David* (attributing OpenGreekAndLatin / University of Leipzig solely to *De Patriarchis*).
- **Concrete fix:** Add `OpenGreekAndLatin/csel-dev (Universidad de Leipzig), presentado por Sophia Scriptura` to the *Apologia prophetae David* citation in `09-scope.tex` L9, `10-references.tex` L13, and `15-concise-apparatus.tex` L16.

---

### `B10` — External Print-Gate Blocker: Shared `es-US` Chronology Page-2 Overflow in `synthesis.pdf`

- **Observation:** In `synthesis.pdf`, the generated 19-row Spanish chronology table (`generated/scriptural-date-location-page.tex`) overflows page 2 by two lines onto page 3 (`triptych:concise:chronology:end` = p. 3), failing `tools/check-proper-components --phase artifacts`.
- **Honest scope distinction:** This is **not** a leaf authoring error — `sections/15-concise-apparatus.tex` properly avoids making any false `"p. 2"` claim, and `research/production-review.md` §3 reports the overflow transparently. It remains listed here as a release blocker because `synthesis.pdf` cannot pass the final print-artifact gate until the shared Spanish chronology page layout (`scripts/_proper_chronology_page.py` / `propers-format.tex`) is adjusted upstream.

---

## Important Findings (`I1`–`I7`)

### `I1` — `13-concise-themes.tex` Breaks the 120-Word Paragraph Ceiling (139 Words) & Delays Its Thesis Behind 236 Words of Rubric Mechanics

- **Defect locations:** `sections/13-concise-themes.tex` L5 (Paragraph 2: **139 word tokens** / 136 whitespace words — exceeding the 120-word ceiling in `guidance/liturgy/propers-three-documents.md` and refuting `research/production-review.md` L40's false report of `max para 115 words`) and L7 (Paragraph 3: 97 words).
- **Structural defect:** Both opening paragraphs (236 consecutive words, including Monday 28 December Holy Innocents vestments!) are spent on dense calendar/rubric mechanics before any thematic thesis is stated — violating `guidance/liturgy/propers-three-documents.md` (*"Open with a direct thesis"*) and `guidance/editorial.md` (*"calendar arithmetic and legal mechanics stay out of passages meant for reflection"*).
- **Concrete fix:** Open `13-concise-themes.tex` with a direct 1–2 sentence theological thesis naming the Sunday's unifying movement, compress the 2026 calendar/occurrence/vestment summary into a single ≤110-word paragraph (leaving Monday 28 December Holy Innocents to `15-concise-apparatus.tex` or a brief clause), and keep every paragraph strictly ≤115 words.

---

### `I2` — Unsupported Compiler-Intent Assertions (`deliberadamente` / `deliberada` / `deliberado`)

- **Policy violated:** `guidance/editorial.md` (*Plain prose*) forbids asserting unsupported liturgical compiler intent.
- **Defect locations & quotes:**
  - `sections/03-detailed-commentary.tex` L39: *"invierte deliberadamente el orden de los dos versículos"*.
  - `sections/03-detailed-commentary.tex` L51: *"una insistencia deliberada en el verbo de acción soberana"*.
  - `sections/07-lane-midnight-word-exile-return-and-altar-purification.tex` L51: *"Este trasplante deliberado de oraciones penitenciales y pasionales"* (also part of `B1`).
  - *(Note: `06-lane` L33 `sin cálculo deliberado` refers to spontaneous breath in Bellarmine's gloss on `eructavit`, not compiler intent, and is fine.)*
- **Concrete fix:** State the observable liturgical order and wording directly (*"invierte el orden de los dos versículos"*, *"reitera el verbo de acción soberana"*, *"la presencia de estas oraciones del Domingo de Ramos..."*).

---

### `I3` — Direct-Translation Accuracy & Silent-Omission Slips Inside `own-rendering` Block Quotations

Verified directly against tracked Latin/Greek artifacts on disk:
1. **Cornelius a Lapide (`sections/03-detailed-commentary.tex` L15, `lapide-in-sap-18-14-15`):** Silently drops without `[...]` both `vel verbo, id est per vindicem Sapientiam, ac per filium suum` and `et vindictam` from the tracked Latin (`per verbum suum... vel verbo, id est per vindicem Sapientiam, ac per filium suum... furorem et vindictam`).
2. **St. Jerome (`sections/05-lane-fullness-of-time-and-adoption-of-sons.tex` L40, `jeronimo-in-gal-2-elementa-mulier`):** Silently drops `κατὰ Ματθαῖον` from `in Evangelio κατὰ Ματθαῖον scriptum est: quando uxor appellatur Joseph (Luc, ii)`, softens `increpatur` (*"is rebuked/reproved"*) to `se dirige a ella`, and inserts `gran` into `Pretio empti estis` (`Han sido comprados a gran precio`, where the Latin has only `pretio`).
3. **St. Augustine (`sections/06-lane-royal-beauty-and-girded-humility.tex` L42, `agustin-enarr-sal-92-1-6`):** Shifts Augustine's singular rhetorical address `Vis esse sedes Dei? Para locum in corde tuo... Audi quid sibi paret Deus` into plural `¿Quieren ser sede de Dios? Preparen un lugar en su corazón... Escuchen qué prepara Dios para sí`. While `es-US` prose addresses readers in *ustedes*, changing a Father's singular *tu* (`corde tuo`) to plural inside a direct block quotation alters his text needlessly (contrast singular *tú* preserved in Basil, `04-lane` L48).
4. **St. Ambrose (`sections/06-lane-royal-beauty-and-girded-humility.tex` L30, `ambrosio-apologia-david-80`):** Translates `accedit ad euacuandum peccatum, quod humilitatem suscepit` as `se añade, para vaciar el pecado, el que asumió la humildad`, making the substantive clause `quod...` sound like a masculine relative pronoun (*"he who assumed"*).
- **Concrete fix:** Insert `[...]` or restore the omitted words in Lapide and Jerome; tighten Jerome's `increpatur` (`la reprende`) and drop `gran`; restore singular *tú* (`¿Quieres ser sede de Dios? Prepara un lugar en tu corazón...`) in Augustine's direct quote; render Ambrose's `quod` clearly as `el hecho de que asumió la humildad` (or `el haber asumido la humildad`).

---

### `I4` — Missing English Translator Credits & Work Titles in `15-concise-apparatus.tex` and `09-scope.tex`

- **Defect locations:**
  - `sections/15-concise-apparatus.tex` L21 writes `Dom Prosper Guéranger, O.S.B. (vol. 2, 1868, pp. 377--381) y Beato Alfredo Ildefonso Schuster, O.S.B. (vol. 1, 1924, pp. 388--390)`, omitting both English translators (**Dom Laurence Shepherd** and **Arthur Levelis-Marke**) and both work titles (*The Liturgical Year*, *The Sacramentary*).
  - `sections/09-scope.tex` L9 omits translator **Arthur Levelis-Marke** for Schuster (while crediting John O'Sullivan for Bellarmine and Dom Laurence Shepherd for Guéranger in the same sentence).
- **Concrete fix:** Add `trad. Arthur Levelis-Marke` in `09-scope.tex` L9 and include both titles and translators (`The Liturgical Year`, trad. Dom Laurence Shepherd; `The Sacramentary`, trad. Arthur Levelis-Marke) in `15-concise-apparatus.tex` L21.

---

### `I5` — Imprecise Origen Censure Statement in `04-lane` L19 vs. `author-standing-v1.toml` and `09-scope.tex` L10

- **Defect location & quote:** `sections/04-lane-sign-of-contradiction-and-sword-of-the-cross.tex` L19 states: *"especialmente en Alejandría hacia 231--232, en Roma y Alejandría en 400, en el edicto de Justiniano de 543 y en la tradición disputada de Constantinopla II en 553."*
- **Discrepancy:** Per `src/sources/inventories/author-standing-v1.toml` and `sections/09-scope.tex` L10, (a) the 231–232 Alexandrian synods under Demetrius were **disciplinary**, not doctrinal; (b) in 400, the synod was the **Council of Alexandria under Theophilus**, accompanied by Pope Anastasius's letter condemning Origenist propositions (not a "Council of Rome"); and (c) the 543 ecclesiastical censure was the **local Synod of Constantinople under Mennas** following Justinian's edict, not merely an imperial edict.
- **Concrete fix:** Align `04-lane` L19 strictly with `09-scope.tex` L10 and `author-standing-v1.toml`.

---

### `I6` — Postconciliar Phrase Echo in Homily (`20-homily.tex` L5) & Style / House-Voice Leaks in Body Prose

- **Homily Postconciliar echo:** `sections/20-homily.tex` L5 says: *"Incluso las oraciones que el sacerdote reza hoy sobre las ofrendas y después de la Comunión son las mismas que la Iglesia vuelve a rezar el Domingo de Ramos."* Even though pluralized phrasing bypassed the automated screen, `sobre las ofrendas` and `después de la Comunión` verbatim echo the two Postconciliar Missal titles (*Oración sobre las ofrendas*, *Oración después de la Comunión*) in `liturgical-terms-es-us-v1.toml`. Recast in pure 1962 idiom (e.g., *"la oración secreta del ofertorio y la poscomunión"* or *"las oraciones que el sacerdote reza en el ofertorio y tras la Comunión"*).
- **AI clichés, production jargon & external-observer voice in `main` and `synthesis`:**
  - Banned Spanish AI cliché `contrapunto` (`guidance/editorial.md`): `sections/05-lane-fullness-of-time-and-adoption-of-sons.tex` L5.
  - Banned *tejer / entrelazar* family and stock adjective `luminosa`: `sections/04-lane-sign-of-contradiction-and-sword-of-the-cross.tex` L5 (`entrelazan`, `luminosa`), `sections/07-lane-midnight-word-exile-return-and-altar-purification.tex` L27 (`luminosa`). *(Note: `03-detailed-commentary.tex` L90 `teje` faithfully translates Augustine's Latin `texit` and should stay.)*
  - Production working vocabulary (`diez elementos propios` / `cada elemento`): `sections/02-appointed-text.tex` L5, `sections/03-detailed-commentary.tex` L5, `sections/07-lane-midnight-word-exile-return-and-altar-purification.tex` L5, `sections/09-scope.tex` L7. Replace with `los diez propios`, `los cantos y oraciones`, or `cada propio`.
  - External-observer voice (`la doctrina católica rechaza`): `sections/04-lane-sign-of-contradiction-and-sword-of-the-cross.tex` L35, `sections/08-comparison.tex` L23, `sections/14-concise-commentary.tex` L21. Prefer insider voice (`la Iglesia rechaza` / `la fe de la Iglesia rechaza`).
  - Defensive `no pretende`: `sections/03-detailed-commentary.tex` L93 (*"la liturgia no pretende componer..."*).
  - Digital-OCR mechanics exposed in reader apparatus: `sections/09-scope.tex` L10 (*"frente a erratas tipográficas de la transcripción digital"*).
- **Concrete fix:** Clean up each phrase directly as indicated above.

---

### `I7` — Rubric Page-Number Slip for `RG 67` (`AAS 52, p. 607` Should Be `p. 606` / `pp. 606--607`)

- **Direct primary-source verification on disk:** `src/sources/works/holy-see/acta-apostolicae-sedis/editions/volume-52-1960/passages/christmas-handbook-1962-rg-67.toml` records **`RG 67` on `AAS 52, p. 606`** (whereas `RG 68–69` and `RG 72` stand on `p. 607`), and `christmas-handbook-1962-rg-111-b-d.toml` records **`RG 111 b` spanning `pp. 615--616`**.
- **Defect locations:** `sections/01-opening.tex` L4, `sections/13-concise-themes.tex` L5, `propers/verified.md` L10, `research/context.md` L22, `research/source-bindings.toml` L86, and `research/source-dispositions.toml` L114 cite `p. 607` for `RG 67` / `RG 67--69` (and `source-bindings.toml` cites `p. 616` alone for `RG 111 b`).
- **Concrete fix:** Update `p. 607` to `pp. 606--607` for `RG 67--69, 72 y 72 a` (`01`, `13`, `verified.md`, `context.md`), to `p. 606` for `RG 67` alone (`source-bindings.toml` L86, `source-dispositions.toml` L114), and to `pp. 615--616` for `RG 111 b`.

---

## Minor / Polish Findings (`P1`–`P5`)

1. **`P1` — Missing comma before `Deus` in bracketed Latin conclusion expansions (`02-appointed-text.tex` L32, L109, L135):** Bracketed expansions print `[Spiritus Sancti Deus, per omnia saecula saeculorum. Amen]`; standard *Missale Romanum* pointing places a comma before `Deus` (`in unitate Spiritus Sancti, Deus, per omnia saecula saeculorum. Amen.`).
2. **`P2` — Psalm 4 verse correspondence (`04-lane` L79):** `(cf. Sal 4, 7)` cites Vulgate verse 7 (*Signatum est super nos lumen vultus tui, Domine*); while the psalm number `4` matches in Vulgate and Hebrew, the Hebrew verse is `4, 6`. Adding `[Hebr. 4, 6]` keeps the numbering convention fully transparent.
3. **`P3` — Bound *Gelasianum* (Wilson 1894, binding #31) absent from reader-facing sections and `10-references.tex`:** Verified on disk (`source.txt`: `Gerb. p. 15. Item alia Dominica` uniting *Omnipotens... dirige*, *Concede... oculis*, and *Per huius...*) and cited in `propers/verified.md` and `research/scope.md`, but unused in `sections/03`, `07`, `09`, or `10-references.tex`. Either add a concise citation alongside *Hadrianum* pp. 16 & 164 or note its research-only role clearly.
4. **`P4` — Unbracketed mid-sentence trimming/recapitalization in `14-concise-commentary.tex`:** A few condensed `spanishwitness` excerpts (e.g., `agustin-in-gal-29-31` L46, `cirilo-in-lc-2-40` L85) silently trim or recapitalize clauses from their full `main.tex` counterparts; bracket any altered opening (`[...]` / `[C]uando`) consistently.
5. **`P5` — Missing exclamation marks on exclamative opener in homily (`20-homily.tex` L13):** *"Qué consuelo tan grande encierra esa verdad para ustedes..."* lacks `¡...` exclamation punctuation; either add `¡...` or recast declaratively (*"Un consuelo muy grande encierra esa verdad..."*).

---

## Verified-Clean Audit Summary

To avoid false positives and focus remediation strictly on real defects, the following elements were directly checked against disk and confirmed **clean**:

- **1960 *Codex rubricarum* & 2026 occurrence logic:** Second-class Sunday (`RG 91` row 15) prevails over St. John (`RG 91` row 16; not transferred, `RG 95`); St. John ordinary commemoration occurs in **Lauds, Conventual Masses, and Low Masses only** (`RG 108, 109, 111 b`), omitted in Vespers and non-conventual Sung/Solemn Masses; no separate Octave commemoration (`RG 64, 112 c`, 1962 p. 22 rubric); white vestments (`RG 119--122`, zero `RG 118` or `RG 120 a`); Holy Innocents on Monday 28 December 2026 wears **red** (`AAS 52 [1960], p. 709, cap. IV, n. 21 a--c`); `RG 72 / 72 a`; `RG 115 c` `Qui tecum`; Mame 1922 p. 329 Preface and p. 341 common `Communicantes`, 1962 `canon-communicantes` pp. 302–305 with St. Joseph; **zero** cross-family `postconciliar` artifacts; **exact char-for-char verbatim** `calendar-days` JSON in `research/context.md`.
- **Torres Amat & published Spanish translations:** All 8 Torres Amat blocks in `02-appointed-text.tex` match tracked TSV files verbatim (7 exact full-verse matches, 1 exact substring from Sal 92, 1b), with zero fabricated scan-collation claims and explicit study-text labeling; both published Spanish blocks (Irenaeus Sabbatismus CC BY-SA 4.0; Augustine *La Ciudad de Dios* XVII, 16 Díaz de Beyral) match tracked artifacts verbatim.
- **Classic patristic traps handled accurately:** Hilary (*In Matt.* cap. 2) strictly limited to the Gentile mission (not Israel's recall, properly separated from Rupert III, 23 and Sicard V, 8); Chrysostom (*In Matt.* IX, 5) accurately reports **two** returns to Nazareth; Jerome (*In Gal.* II, cols. 371a–373b) kept free of Gn 2, 22 (properly assigned to Augustine § 30); Cyril (*PG* 72, *kenosis* without *teratopoia*) cleanly separated from Schuster (p. 390, Nazareth workshop); Origen's `infidelitatis gladius` explicitly rejected.
- **Automated gates & disposition invariants:** `tools/check-proper-components --phase content` and `tools/check-content-preflight --edition leaf` both exited **0**. All **70/70** rows in `research/source-dispositions.toml` reconcile exact `binding_sha256`, `source_id`, `source_fingerprint`, and canonical extents, and all **40/40** admitted passages map onto canonical Catena edges (`_catena.load_edges`: 0 unmapped; note full-repo `scripts/_proper_study.py source-dispositions --mode source` was still running full-repository `_catena.validate` at handoff).
- **Formatting, acronyms, register & homily craft:** Unnumbered `\section*{Referencias}` in `10`, `15`, and `21`; all abbreviations (`RG`, `RGMR`, `AAS`, `PL`, `PG`, `CSEL`, `ST`, `LXX`, `O.S.B.`, `S.J.`, `CC BY-SA 4.0`, `CC BY 4.0`, `CC0 1.0`) expanded on first use in each standalone edition; zero *vosotros* forms outside verbatim Torres Amat; zero repo/sandbox jargon (`fuera de línea`, `carril`, `hoja`, `formulario`, `pórtico`, `nudo`, `itinerario`, `clave`, `horizonte`, `espejo`, templated lane `Alcances y límites`, or interpretive `lectura`). Homily (`20-homily.tex`): **1,590 spoken words** (matching `21-homily-note.tex`), warm *ustedes* address, thematic movement rather than a mechanical Missal tour, zero lectern imperatives, zero Q&A fragments, zero verbless openers, zero `«...»` quotes, zero unused references in `21-homily-note.tex`, and one unified closing invitation.
