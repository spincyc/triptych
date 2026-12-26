# Independent Blind Cold Review: `history/es-us/biblical-translations/01-septuagint` (`BT-01`)

- **Publication:** `src/gemini/history/es-us/biblical-translations/01-septuagint` (*La Septuaginta: de la Torá griega de Alejandría al Antiguo Testamento de la Iglesia*)
- **Review date:** `2026-12-25`
- **Verdict:** **Hold pending remediation of 9 Blocking findings** (plus 7 Advisory recommendations for scholarly precision and whole-volume harmonization).
- **Scope checked:** All 13 canonical section files (`sections/00-cuestion.tex` through `sections/120-referencias.tex`), `main.tex`, `publication.toml`, `web-edition.toml`, `generation-metadata.tex`, `../account-format.tex`, all 5 research records (`research/{scope.md,source-audit.md,evidence-map.md,renderings.toml,source-bindings.toml}`), direct collation of all 8 `spanishwitness` blocks and inline biblical quotations against their tracked original Latin, Greek, Hebrew, and Spanish witnesses in `src/sources/works/`, automated checks (`tools/tpt check-content-preflight` and `tools/tpt source-library validate --bindings`), and static macro/shim verification against `src/common/preamble.tex`, `src/common/language-es-us.tex`, `scripts/web-shim.tex`, and `tools/web-edition` (`SHIM_LANGUAGE_OVERRIDES["es-US"]`).
- **Not checked in this lane:** Live `pdflatex` PDF rendering and `tools/tpt web-edition` HTML emission (read-only review lane; static macro/environment audit only).

---

## Executive Assessment Across the Four Mandatory Blind-Review Axes

1. **Historical, philological, and doctrinal substance:** Overall strong. The narrative handles Alexandria, *Aristeas* and the five-century growth of the legend, Qumran (`4QSam`ᵃ, `4QDeut`ʲ, `11QPs`ᵃ), Barthélemy's *kaige* revision (`8ḤevXIIgr`), the Three, Origen's *Hexapla*, the uncial pandects (`B`, `ℵ`, `A`), the fourfold canon, and the conciliar/magisterial boundary (Hippo, Carthage, Innocent I, Florence, Trent IV, Vatican I, Leo XIII, Pius XII, Vatican II *Dei Verbum* 22, PBC 2001) with notable balance and fidelity. However, five concrete factual/source-extent defects slipped through: a false Masoretic Hebrew verse number (`Sal 40, 6` instead of `Sal 40, 7`), a 200-year chronological error in the conclusion (`cuatro siglos` for the six-century span from the 3rd c. BC to the 4th c. AD pandects), an over-claim attributing an Emendatio verse-transcription omission to the printed 1883–1884 Torres Amat Bible, a fabricated `[\ldots]` inside contiguous verses of Torres Amat Ps 50:1–2, and an overstated claim about what `4QJer`ᵇ,ᵈ physically preserve.
2. **Primary-source witness fidelity and license compliance:** All 8 `spanishwitness` blocks have zero English mediation, zero restricted-source reproduction, and exact character-for-character verbatim fidelity for the 3 published/scriptural Spanish witnesses (`ester-11-1-torres-amat`, `isaias-7-14-torres-amat`, `agustin-ciudad-de-dios-18-43`). The 5 `own-rendering` blocks translate their tracked Latin/Greek witnesses directly and accurately (with one cross-section splice caveat on `leon-xiii-providentissimus-lxx`). However, `120-referencias.tex` has three serious record defects: it omits the mandatory **CC BY 4.0** attribution for **Open Scriptures Hebrew Bible (OSHB) / Westminster Leningrad Codex**, misattributes Augustine's CSEL 40/2 collation to the 2014 Leipzig `csel-dev` CC BY-SA 4.0 edition (which the bound artifact's `artifact.toml` explicitly disclaims) while hiding the Wikisource origin of Díaz de Beyral, and pads *Estudios críticos* with four unaudited works not cited in the body.
3. **Catholic insider voice & absence of AI clichés / secular apologetics:** Very good. Zero Spanish AI clichés (*arquitectura*, *bisagra*, *horizonte*, *en clave de*, *arco*, *columna vertebral*, etc.), zero secular-audience apologizing (*lector moderno*, *sin caer en magia*), zero banned strings (`eBible`, `latVUC`, `gloss:`, raw Greek/Hebrew Unicode, bare `\begin{quote}`), and a calm, reverent Catholic register throughout. One *vosotros* leak (`«vuestros maestros»` in `80:11`), one Anglocentric leftover (`las Biblias inglesas modernas` in `80:37`), and one editorial-apparatus aside inside 132 BC narrative (`30:7`) require remediation.
4. **Pedagogy, read-aloud cadence, and whole-volume harmonization:** The narrative arc is clear and readable aloud, but parallel-drafting seams between `00`–`50`, `60`–`70`, `80`–`90`, and `100`–`120` remain clearly visible: `80`–`90` break RAE *raya* spacing with unspaced English `---`, `80` drops `~` from 29 Scripture citations, `100`–`110` misuse `\latin{...}` for Greek, Hebrew, and German terms, and over a dozen proper nouns, titles, and edition names fluctuate across chapters.

---

## Witness Verification Matrix (All 8 `spanishwitness` Blocks)

| Key | Location | Tracked Witness in `src/sources/` | Directness & Rights | Verdict |
| --- | --- | --- | --- | --- |
| `jeronimo-cuestiones-genesis` | `20:38–40` | Jerome, *Quaest. Hebr. in Gen.* Praef. (`quaestiones-latin-text-9924ed7b`, Migne PL 23, PD) | Direct own rendering from Latin; *ustedes* compliant; zero silent omissions | **Pass** |
| `prologo-siracida-vulgata` | `30:9–11` | Clementine Vulgate `Ecclus 1:1` (`verse-text-26-ecclesiasticus-47e0c32c`, PD), controlled against Swete `tlg034` row 3 | Direct own rendering from Latin (`los exhorto`); marks omission but uses literal `[...]` instead of `[\ldots]` | **Pass with fixes** (B-04 on Torres Amat over-claim/leak; B-09 on `[...]`) |
| `ester-11-1-torres-amat` | `30:19–21` | Torres Amat 1883–1884 `Esth 11:1` (`verse-text-19-ester-b6cc28fa`, PD / Emendatio CC0 1.0) | **Exact verbatim match**; preserves 1884 spelling | **Pass** (minor `~` in label: `Est~11, 1`) |
| `jeronimo-daniel-prefacio` | `50:25–27` | Jerome, *Comm. in Danielem* Praef. (`latin-text-3fe4ba4f`, Migne PL 25, PD) | Direct own rendering from Latin (`in editione Vulgata` accurately rendered `en la edición común`); zero omissions | **Pass** |
| `agustin-ciudad-de-dios-18-43` | `60:37–39` | Augustine, *La ciudad de Dios* XVIII, 43, trad. Díaz de Beyral (`book-18-text-d805dad0`, Wikisource, PD) | **Exact verbatim match** against tracked Wikisource text | **Pass with record fix** (B-03: disclose Wikisource transcription vs 1893 print in `100` & `120`) |
| `origenes-mateo-15-14` | `70:5–7` | Origen, *Comm. in Matt.* XV, 14 (`complete-normalized-a38bd2f0`, Migne PG 13 Greek, Sophia Scriptura CC0 1.0) | Direct own rendering from Greek; accurate syntax and technical terms (`óbelos`, `asteriscos`); zero omissions | **Pass** |
| `isaias-7-14-torres-amat` | `80:15–17` | Torres Amat 1883–1884 `Is 7:14` (`verse-text-27-isaias-9713dff8`, PD / Emendatio CC0 1.0) | **Exact verbatim match**; `os` permitted in verbatim Scripture; editorial gloss `ó Dios con nosotros` rightly explained | **Pass** (minor `~` in label: `Is~7, 14`) |
| `leon-xiii-providentissimus-lxx` | `90:32–34` | Leo XIII, *Providentissimus Deus* (`latin-text-e09062bc4caf`, Vatican Latin text of ASS 26, PD) | Direct own rendering from Latin; accurate translation | **Advisory** (A-02: `[\ldots]` bridges ~7,000 chars across two sections, leaving `sin embargo` without its Vulgate antecedent; drops `(De doct. chr., III, 4)`; disclose web transcription) |

---

## Blocking Findings

### B-01. Factual error in Hebrew Psalm verse number contradicting OSHB and `evidence-map.md`
- **Where:** `sections/80-estudios-textuales.tex:43`
- **Issue:** The text states: `En el Sal 39 (40), 7 (Sal 40, 6 en hebreo), el salmista declara que Dios no quiso sacrificio ni oblación, y el masorético continúa: \textit{oznayim karita li}.` Direct inspection of the bound Hebrew witness (`wlc-psalms-xml-f8ca52eb` / OSHB `Ps.xml`) confirms that `זֶבַח וּמִנְחָה לֹא־חָפַצְתָּ אָזְנַיִם כָּרִיתָ לִּי` stands at **`Ps.40.7`** (`Sal 40, 7`) in Hebrew because `Ps.40.1` is the superscription; `40, 6` is the KJV/English verse number (marked `KJV:Ps.40.6` in `Ps.xml`), whereas `Ps.40.6` in Hebrew is the preceding verse (`רַבּוֹת עָשִׂיתָ...`). This directly contradicts `research/source-audit.md` (`Sal 40, 7`), `research/source-bindings.toml` (`Ps 40, 7`), and `research/evidence-map.md` (`EV-10`), violating the Historical Accounts profile gate.
- **Fix:** Replace `(Sal 40, 6 en hebreo)` with `(Sal~40, 7 en hebreo; 40, 6 en ediciones que no numeran el título)` or simply `Sal~39 (40), 7` (since both Vulgate/LXX and Masoretic Hebrew number the superscription as v. 1 and place this verse at v. 7).

### B-02. Missing mandatory CC BY 4.0 attribution for Open Scriptures Hebrew Bible (OSHB) / Westminster Leningrad Codex
- **Where:** `sections/120-referencias.tex` (and `sections/100-alcance-y-metodo.tex:26`)
- **Issue:** `research/source-bindings.toml` binds three OSHB XML artifacts (`wlc-genesis-xml-0526e5c9`, `wlc-isaiah-xml-0807678d`, `wlc-psalms-xml-f8ca52eb`) licensed under **`CC-BY-4.0`**, and both `research/scope.md` (line 59) and `research/source-audit.md` (line 62) explicitly state that the attribution to the Open Scriptures Hebrew Bible Project (CC BY 4.0; WLC in public domain) is preserved in *Referencias*. Neither `120-referencias.tex` nor `100-alcance-y-metodo.tex` mentions OSHB or the Westminster Leningrad Codex anywhere. This violates `guidance/editorial.md` (*"Preserve every required third-party license attribution ... in the owning source record, local notice, and Referencias"*).
- **Fix:** Add an explicit bibliographic entry in `sections/120-referencias.tex` (*Fuentes bíblicas y ediciones críticas*) crediting the *Westminster Leningrad Codex* (dominio público; ed. Christopher V. Kimball) and the morphological markup of the *Open Scriptures Hebrew Bible Project* (Daniel Owens y David Troidl) under **CC BY 4.0** (`https://creativecommons.org/licenses/by/4.0/`), and mention it beside Swete in `sections/100-alcance-y-metodo.tex:26`.

### B-03. False attribution and hidden transcription status for Augustine's *De civitate Dei*
- **Where:** `sections/120-referencias.tex:39` and `sections/100-alcance-y-metodo.tex:24`
- **Issue:** Two distinct provenance misstatements appear in the same entry:
  1. `120-referencias.tex:39` credits the Latin collation for XVIII, 42–45 to `Emanuel Hoffmann, CSEL~40 (Viena, 1899--1900; dominio público; edición digital Open Greek and Latin, Universidad de Leipzig, 2014, \url{https://github.com/OpenGreekAndLatin/csel-dev}, CC BY-SA~4.0)`. In fact, the sole bound Latin artifact (`artifact.augustine.de-civitate-dei.hoffmann-csel40-2-harvard-1900.chapter-18-44-b80efec4`) covers **only XVIII, 44** (not 42–45), and its own `artifact.toml` explicitly states in `rights_basis`: *"Transcription of public-domain 1900 Latin print, **without a new translation or the 2014 electronic edition's wording as its source**"* (independently transcribed from the Harvard 1900 print scan on Internet Archive).
  2. Both `100-alcance-y-metodo.tex:24` and `120-referencias.tex:39` cite the printed 1893 Madrid edition (`Viuda de Hernando y C.ª, Biblioteca Clásica CLXXII--CLXXV, 1893`) without disclosing that the quoted Spanish text (`agustin-ciudad-de-dios-18-43`) comes from the uncollated Spanish Wikisource transcription (`book-18-text-d805dad0`), whose `edition.toml` warns that its copy text is unidentified and differs from the 1893 printing in spelling, punctuation, and wording (*"Use each as a distinct witness"*).
- **Fix:** Correct `120-referencias.tex:39` (and `100-alcance-y-metodo.tex:24`) to: (a) identify the consulted Spanish text honestly as the uncollated Spanish Wikisource transcription of Díaz de Beyral's translation (imprint Madrid: Viuda de Hernando y C.ª, 1893), and (b) attribute the Latin control accurately to Emanuel Hoffmann, *CSEL* 40/2 (Praga–Viena–Leipzig, 1900; dominio público, facsímil de Harvard en Internet Archive), verified specifically for XVIII, 44 — removing the erroneous Leipzig 2014 `csel-dev` CC BY-SA 4.0 attribution.

### B-04. Unbounded negative claim on the 1883–1884 Torres Amat edition and editorial-apparatus leak in 132 a. C. narrative
- **Where:** `sections/30-profetas-y-escritos.tex:7`, `sections/100-alcance-y-metodo.tex:24`, `sections/120-referencias.tex:9`
- **Issue:** All three passages assert that the Prologue of Sirach is absent from the 1883–1884 Torres Amat Bible itself (`ausente de la Biblia de Félix Torres Amat (1883--1884)` in `30:7`; `falta en esa edición` in `100:24`; `sin el prólogo del Eclesiástico` in `120:9`). Only Emendatio's digital verse transcription (`26-eclesiastico.tsv` / `usfm-26-sir-2051319d`) was inspected, and `edition.toml` explicitly states that *"the translator's notes, chapter summaries and headings are not transcribed"*. Claiming absence from the printed 1883–1884 edition exceeds the inspected artifact's extent, violating `guidance/sources.md` (*"A negative claim may only be as wide as the extent the record states"*). In addition, interrupting the 132 a. C. narrative in `30:7` with `—aunque ausente de la Biblia de Félix Torres Amat (1883--1884)—` leaks editorial source-selection apparatus into historical body prose (`guidance/editorial.md`).
- **Fix:** Remove the parenthetical about Torres Amat from `30-profetas-y-escritos.tex:7` (simply state `Conservado en manuscritos griegos y en la Vulgata latina, su prólogo expone...`). In `100-alcance-y-metodo.tex:24` and `120-referencias.tex:9`, qualify accurately that the Emendatio digital transcription of Eclesiástico omits the unnumbered Prologue (`la transcripción digital de Eclesiástico omite el prólogo...`).

### B-05. 200-year chronological error in the conclusion (`cuatro siglos` for a six-century span)
- **Where:** `sections/90-ediciones-y-conclusion.tex:38, 40, 42`
- **Issue:** The concluding subsection is titled `Una sola biblioteca a través de cuatro siglos` and states that the passage from the 3rd-century BC Greek Torah to the Church's Septuagint — explicitly traced in the same paragraph through Origen (3rd c. AD) and the 4th-century AD uncial pandects — `se cumplió en cuatro siglos` (`90:40`) and calls it `Esa historia de cuatro siglos` (`90:42`). From the 3rd century BC (~280–250 BC) to the 4th century AD (~350 AD) is **six centuries** (~600–630 years), not four. Only the Jewish translation/composition span up to the 1st century AD covers three to four centuries.
- **Fix:** Distinguish the two spans cleanly: either frame `90:38–42` around the **six centuries** from Ptolemaic Alexandria to the 4th-century Christian pandects (`seis siglos`), or restrict `cuatro siglos` explicitly to the translation and revision period from the 3rd century BC to the 1st century AD before describing Origen and the 4th-century codices.

### B-06. *Vosotros* leak (`«vuestros maestros»`) outside a published Spanish translation
- **Where:** `sections/80-estudios-textuales.tex:11`
- **Issue:** `San Justino Mártir, en el \work{Diálogo con Trifón} (caps.~68 y~71), responde a «vuestros maestros» sobre este punto.` Justin Martyr is `cataloged` only (no published Spanish translation is used), so `«vuestros maestros»` is the study's own Spanish phrasing and violates `guidance/editorial.md` (§ Natural, authentically Catholic Spanish prose: *ustedes* in all own prose and own renderings; `check-content-preflight --check spanish-verb-forms` scans verbs only and did not catch the possessive).
- **Fix:** Replace `a «vuestros maestros»` with `a «sus maestros»` (or paraphrase cleanly without quotation marks: `a los maestros de Trifón`).

### B-07. Fabricated omission ellipsis `[\ldots]` in a contiguous verbatim Torres Amat quotation & Anglocentric Bible reference contradicting `evidence-map.md`
- **Where:** `sections/80-estudios-textuales.tex:37`
- **Issue:**
  1. The inline quotation of Torres Amat Ps 50:1–2 prints `«Para el fin: Salmo de David; [\ldots] Cuando despues que pecó con Bethsabée, vino á él el Profeta Nathán»`. Direct verification of `21-salmos.tsv` shows `Ps 50 1` ends `Para el fin: Salmo de David;` and `Ps 50 2` begins immediately `Cuando despues que pecó con Bethsabée, vino á él el Profeta Nathán.` Nothing is omitted between v. 1 and v. 2; `[\ldots]` falsely signals an excision in a verbatim witness.
  2. The next sentence states `el Sal 51, 3 en hebreo y el Sal 51, 1 en las Biblias inglesas modernas`. Addressing `es-US` Spanish readers via *"modern English Bibles"* is a residual English-edition perspective and conflicts with `research/evidence-map.md` (`EV-15`: `tradicional protestante 51, 1`).
- **Fix:** Remove `[\ldots]` from the Ps 50:1–2 quotation (`«Para el fin: Salmo de David; Cuando despues que pecó con Bethsabée, vino á él el Profeta Nathán»`, optionally separating vv. 1 and 2 with a slash `/` if illustrating the verse break). Replace `las Biblias inglesas modernas` with an accurate Spanish-reader phrasing (e.g., `en las traducciones modernas que no numeran los encabezamientos, como la Reina-Valera y gran parte de las versiones contemporáneas`) and synchronize `research/evidence-map.md` (`EV-15`).

### B-08. Unaudited / body-uncited modern works padded into `120-referencias.tex` (and audit omissions)
- **Where:** `sections/120-referencias.tex:17, 38, 59–62`, `sections/100-alcance-y-metodo.tex:17`, `research/source-audit.md`, `research/evidence-map.md`
- **Issue:** Four modern reference entries in `120-referencias.tex:59–62` — Fernández Marcos (1998), Tov (2012, 2015), Jobes & Silva (2015), and Ulrich (2015) — are never cited in the body (`00`–`90`), never listed in `research/source-audit.md` or `research/evidence-map.md`, and never bound in `research/source-bindings.toml`. They cleared `references-used` only because `100-alcance-y-metodo.tex:17` drops those five authors' names in a parenthetical list. Conversely, two works actually cited in the body — `La Biblia griega. Septuaginta` (Fernández Marcos & Spottorno, Sígueme 2008–2015, cited at `90:24`, `100:16`, `110:38`, `120:17`) and Jerome's Vulgate *Prefacio a Daniel* (`50:29`) — are omitted from `research/source-audit.md` (and Jerome's *Prefacio a Daniel* is also missing from `120-referencias.tex:38`).
- **Fix:** Under `guidance/editorial.md` (*"cite only sources actually used"*), remove from `100:17` and `120:59–62` any modern textbook not actually consulted and audited for specific claims (or audit and bind the exact loci relied upon), and add `La Biblia griega. Septuaginta` (2008–2015) and Jerome's *Prefacio a Daniel* (PL 28) to `research/source-audit.md` (and *Prefacio a Daniel* to `120:38`).

### B-09. Systemic Spanish typography, semantic-macro, and non-breaking-space inconsistencies across drafting seams
- **Where:** `sections/30-profetas-y-escritos.tex`, `sections/80-estudios-textuales.tex`, `sections/90-ediciones-y-conclusion.tex`, `sections/100-alcance-y-metodo.tex`, `sections/110-cronologia.tex`, `sections/120-referencias.tex`
- **Issue:** Parallel drafting left three mechanical formatting seams across the 13 sections:
  1. **RAE *raya* spacing violated in `80` and `90`:** Sections `00`–`50` use RAE-spaced Unicode ` —...— ` and `60`–`70` use RAE-spaced ASCII ` ---...--- `, whereas `80:3, 67` and `90:12, 20, 22, 42` use **unspaced English em-dashes** (`palabra---inciso---palabra`, 6 pairs), violating RAE Spanish orthography.
  2. **Semantic `\latin{...}` misused for Greek, Hebrew, and German terms:** Throughout `00`–`90`, `\latin{...}` marks Latin and `\textit{...}` marks Greek, Hebrew, and German. Sections `100` (`lines 7, 17, 22, 30`) and `110` (`lines 13, 15, 17, 37`) instead wrap Greek (`hoi hebdomekonta`, `kaige`, `parthenos`, `Kyrios`), Hebrew (`almah`), and German (`Vorlage`, `Vorlagen`) in `\latin{...}`, and `100:22` misclassifies German `Vorlage` as a Greek/Hebrew transliteration.
  3. **Dropped `~` non-breaking spaces and dash/ellipsis drift:** `80-estudios-textuales.tex` omits `~` in **29 Scripture citations** (`Is 7, 14`, `Mt 1, 23`, `Sal 9 (10), 22`, `Sal 50 (51), 3`, `Sal 39 (40), 7`, `Heb 10, 5`, `Est 11, 1`, `Dn 3, 24--90`, etc.), plus `30:19` (`Est 11, 1`), `80:11` (`siglo~II d.~C.`), `90:12` (`Génesis 1--46`), and `90:40` (`siglo~III a.~C.`). Verse ranges use a single hyphen `-` instead of `--` at `110:15` (`Am~9, 11-12`) and `120:8` (`Dn~3, 24-90`). Ellipsis uses literal `[...]` at `30:10` vs `[\ldots]` at `90:33`.
- **Fix:** Run a unified harmonization pass across all 13 sections: standardize all parenthetical *rayas* to RAE-spaced `—` (closing punctuation attached without space: ` —inciso—, `); replace `\latin{...}` on Greek/Hebrew/German terms in `100` and `110` with `\textit{...}` and separate German `Vorlage` from Greek/Hebrew in `100:22`; restore `~` across all Scripture and era citations in `30`, `80`, and `90`; fix `-` to `--` in `110:15` and `120:8`; and replace `[...]` with `[\ldots]` in `30:10`.

---

## Advisory Findings

### A-01. Overstatement of what `4QJer`ᵇ and `4QJer`ᵈ physically preserve
- **Where:** `sections/40-qumran-y-la-vorlage.tex:11` (and `research/evidence-map.md`, `EV-07`)
- **Issue:** Immediately after paragraph 9 discusses the relocation of the Oracles against the Nations after Jer 25:13, paragraph 11 states that `4QJer`ᵇ and `4QJer`ᵈ agree with the Septuagint `tanto en su texto más breve (omitiendo versículos del capítulo~10 justo donde el griego los omite) como en la disposición de sus secciones`. In reality, `4QJer`ᵇ (`4Q71`) preserves only Jer 9:22–10:21 (establishing the shorter text and the LXX transposition of 10:9 before 10:5b), and `4QJer`ᵈ (`4Q72a`) preserves only Jer 43:2–10 (shorter text); neither fragment covers Jer 25 or the Oracles against the Nations.
- **Recommendation:** Narrow `en la disposición de sus secciones` to `en la ordenación de sus versículos (como la transposición en el capítulo~10)` so extant Qumran physical evidence is kept distinct from critical inference about the Oracles.

### A-02. Cross-section splice and silent omission in `leon-xiii-providentissimus-lxx`
- **Where:** `sections/90-ediciones-y-conclusion.tex:33`, `sections/100-alcance-y-metodo.tex:24`, `sections/120-referencias.tex:48`
- **Issue:** In `leon-xiii-providentissimus-lxx`, the single `[\ldots]` bridges roughly 7,000 characters across two separate parts of *Providentissimus Deus* (historical retrospect of 16th-century editions → seminary interpretation directive), causing `sin embargo` (`Neque tamen`) to lose its immediate Latin antecedent (Trent's decree on the Vulgate in the preceding sentence), and silently drops the parenthetical `(De doct. chr., III, 4)` printed in the Vatican Latin text. Additionally, `100:24` and `120:48` cite `ASS 26` without noting that the inspected witness is the uncollated Vatican website Latin transcription (`vatican.va`).
- **Recommendation:** Either split the passage into two concise quotations or include the immediately preceding sentence on the Vulgate so `sin embargo` retains its true referent; preserve or note the omission of `(De doct. chr., III, 4)`; and record the Vatican web transcription of ASS 26 in `100` and `120`.

### A-03. Unqualified priority claim for *La Biblia griega. Septuaginta* (2008–2015)
- **Where:** `sections/110-cronologia.tex:38`
- **Issue:** Calls the Fernández Marcos & Spottorno edition `primera versión española íntegra desde el griego`. Father Guillermo Jünemann completed a Spanish Old Testament translation directly from the Greek Septuagint in 1928–1932 (published posthumously in full in 1992).
- **Recommendation:** Qualify `110:38` as `primera traducción crítica española moderna íntegra desde el griego` (matching the restrained phrasing of `90:24`).

### A-04. Non-exhaustive list of pending Göttingen *Septuaginta* volumes
- **Where:** `sections/90-ediciones-y-conclusion.tex:24`, `sections/100-alcance-y-metodo.tex:30`, `sections/110-cronologia.tex:36`
- **Issue:** Unlike `research/scope.md:57` (`volúmenes históricos como Josué, Jueces, Reinos y 1 Crónicas`), the three `.tex` passages drop `como`, making the four historical books read as an exhaustive list when volumes such as Proverbs and Song of Songs also remain pending.
- **Recommendation:** Restore `entre otros, Josué, Jueces, Reinos y 1~Crónicas` (or `volúmenes históricos como...`).

### A-05. Completeness and transparency gaps in `120-referencias.tex` and `research/source-audit.md`
- **Where:** `sections/120-referencias.tex:10, 33, 38, 45`, `research/source-audit.md:25`
- **Issue:**
  - **Mansi, *Sacrorum Conciliorum Collectio*, Tomus III** (`SM-01`, bound as `official-control` for Hippo 393, Carthage 397/419, and Innocent I 405) is missing from `120:45`.
  - **San Cirilo de Jerusalén (`120:33`)** omits Migne PG 33 and the Sophia Scriptura CC0 1.0 attribution promised in `research/scope.md:59` and `research/source-audit.md:63`.
  - **San Jerónimo (`120:38`)** omits the Corpus Corporum / Wikisource web-transcription status for Migne PL 23 and PL 25 (already honestly recorded in `source-audit.md`).
  - `120:10` prints a raw 40-character GitHub commit hash URL (`ed91552c...`) in reader-facing *Referencias*; a clean repository URL plus attribution reads more naturally like a book while preserving CC BY-SA 4.0 compliance.
  - `research/source-audit.md:25` (`SP-04`) has a minor typo `PG/PL cols. 491–494` for Jerome's Latin *In Danielem* (should be `PL 25`).

### A-06. Minor historical, manuscript, and textual precisions in body prose
- **P. Fouad 266 (`10:17`):** Reads `con extensas columnas de Génesis y Deuteronomio`. Genesis (`P. Fouad 266a` / Rahlfs 942) survives only in small fragments, whereas the extensive columns with the square-script Tetragrammaton are Deuteronomy (`P. Fouad 266b` / Rahlfs 848). Clarify: `con fragmentos de Génesis y extensas columnas de Deuteronomio`.
- **Jerome and Theodotion's Daniel (`80:57`):** Reads `conservó el texto griego de Teodoción`. Jerome kept Theodotion's sections *in Latin translation* (marked with obeli) inside his Latin Bible; reword to `conservó en su traducción latina las secciones tomadas de Teodoción`.
- **`11QPs`ᵃ discovery vs. publication (`80:39`):** Reads `En 1956, el rollo de los Salmos de la cueva~11 de Qumrán (11QPs\textsuperscript{a}) reveló...`. Discovered in 1956, unrolled in 1961, and published in 1965 (J. A. Sanders); clarifying `hallado en 1956 y publicado en 1965` is more exact.
- **Swete revised edition dates (`90:20`, `110:35`):** Reads `revisiones 1901--1912`, contradicting `vol.~II, 1896` in `120:10`. Change to `revisiones 1895--1912`.
- **Unflagged flattened Torres Amat glosses (`40:19`, `80:47`):** Just as `80:19` clarifies `«ó Dios con nosotros»` in Is 7, 14, note briefly that `«de Chanaan»` in Dt 32, 8 (`40:19`) and `«mortal»` in Heb 10, 5 (`80:47`) are explanatory glosses of Torres Amat not present in the Hebrew, Greek, or Latin.
- **Colophon date and witness (`110:12`):** Harmonize `78~a.~C.` with `78/77~a.~C.` (`30:23`, `evidence-map.md`) and list `Ester griego (Vulgata Est~11, 1)` rather than `Vulgata Est~11, 1` alone.
- **Web-fragile appendix reference and unexpanded series code (`110:3`, `100:7`):** Replace `del Apéndice~A` (`110:3`, fragile in Pandoc HTML) with `del apéndice «Alcance, método y coordenadas históricas»`, and expand bare `BT-02` (`100:7`) to `el volumen hermano dedicado a la Vulgata (BT-02)`.

### A-07. Remaining whole-volume harmonization & light Spanish polish
Standardize the following variants across `sections/00`–`120` and `research/`:

| Variant A | Variant B / C | Recommended Unified Form |
| --- | --- | --- |
| `Áquila` (`20`, `50`, `110`) | `Aquila` (`60:15,19`, `70:3,18`, `80:11`) | `Áquila` in Spanish prose (keep `Aquila` in French title *Les Devanciers d'Aquila*) |
| `Sobre pesas y medidas` (`20:30,52`) | `Sobre pesos y medidas` (`50:17`, `110:24`, `120:35`) | `Sobre pesos y medidas` (or `pesas y medidas`, one form throughout) |
| `\latin{Vetus Latina}` (`60:23,27,31`) | `Latina antigua` (`80:45`, `90:3`) / `Antigua Latina` (`100:7`) | Introduce `\latin{Vetus Latina}` («Antigua Latina») once; use one form thereafter |
| `Vulgata clementina` (`30`, `100`, `110`, `120`) | `Vulgata Sixto-Clementina` / `Sixto-Clementina` (`80`); `1598` (`100:24`) vs `1592/1598` (`110`, `120`) | `Vulgata clementina` (o `Sixto-Clementina`), dated `1592/1598` consistently |
| `Neovulgata` (`80`, `100`, `110`) | `Nova Vulgata` (`120:8`, `research/`) | `Nova Vulgata` (or `Neovulgata` in prose, matching `120:8`) |
| `Fayum` (`10:7`) | `Fayún` (`100:5`) | `Fayum` (matches `research/scope.md`) |
| `koine` (`10:3`, `70:36`) | `koiné` (`30:30`) | `koiné` (standard Spanish accentuation) |
| `Salterio Galicano` (`30:33`) | `Salterio galicano` (`80`, `90`, `100`) | `Salterio galicano` |
| `Cueva~4` (`40:5,11,15,19`) | `cueva~4`/`7`/`11` (`10:13,17`, `80:39`) | `cueva~4` / `cueva~7` / `cueva~11` (RAE lowercase for generic geographic nouns) |
| `tres jóvenes` / `dragón` (`50:23`) | `Tres Jóvenes` / `Dragón` (`80:55,57`) | One capitalization consistently (e.g. `Tres Jóvenes` / `Dragón` as section titles, or lowercase) |
| `cap.~II` (`90:28`) | `cap.~2` (`120:47`) | `cap.~II` (matches *Dei Filius* original `CAPUT II`) |
| `Hexapla` / `Siro-Hexapla` (`.tex`) | `Héxaplas` / `Siro-Héxapla` (`research/`) | Harmonize `research/` with `.tex` (`Hexapla` / `Siro-Hexapla`) |
| `arom` (`50:15`, Jerome's form) | `arum` (`research/source-audit.md`, `source-bindings.toml`) | Note Masoretic `arum` (Jerónimo transcribe `arom`) |
| `Escrituras Sagradas` (`90:36`, `120:50`, exact Vatican Spanish title) | `Sagradas Escrituras` (`research/scope.md:53`, `source-audit.md:57`) | `Escrituras Sagradas` (matches the official Vatican title) |

Additional light prose polish:
- Restore natural Spanish definite articles before codex names in `80:63` (`El Sinaítico (S) y el Alejandrino (A)... El Vaticano (B)`), `90:18` (`del Sinaítico, el Alejandrino y el de Efrén`), and `90:20` (`con el Alejandrino o el Sinaítico`), matching `70:50`.
- Replace `sigue siendo elusiva` (`70:36`, slight anglicism) with `sigue siendo difícil de aislar` or `escurridiza`.
- Replace `aplana en redonda` (`100:24`) with `reproduce en letra redonda sin distinguir`.
- Tighten the slight repetition in `10:13` (`procedente de la cueva~4 de Qumrán —designado 4QLXXLev^b, donde «4Q» identifica la cuarta cueva de Qumrán—` → `procedente de la cueva~4 de Qumrán —sigla 4QLXXLev^b—`).


---

## Disposición de correcciones (2026-12-25)

Los **9 hallazgos bloqueantes (B-01–B-09)** y las **7 recomendaciones (A-01–A-07)** fueron remediados y reverificados el 25 de diciembre de 2026:

- **B-01:** Corregido el versículo hebreo del Salmo 39 (40), 7 en `sections/80-estudios-textuales.tex` (`Sal 40, 7` en el texto hebreo masorético, que numera el encabezamiento como v. 1; `Sal 40, 6` en ediciones que no numeran el título), verificado contra OSHB `Ps.xml`.
- **B-02:** Añadida la atribución obligatoria `CC BY 4.0` para Open Scriptures Hebrew Bible (OSHB) / Westminster Leningrad Codex en `sections/100-alcance-y-metodo.tex` y `sections/120-referencias.tex`.
- **B-03:** Eliminada la atribución errónea a Leipzig 2014 `csel-dev` (`CC BY-SA 4.0`) sobre *De civitate Dei*; documentado con precisión el control latino en dominio público de Hoffmann CSEL 40/2 (1900, ejemplar de Harvard) para XVIII, 44 y la transcripción web no cotejada de Wikisource atribuida a José Cayetano Díaz de Beyral (1893).
- **B-04:** Acotada la ausencia del Prólogo del Sirácida estrictamente a la transcripción digital de Emendatio (`26-eclesiastico.tsv`) sin afirmar su ausencia en los volúmenes impresos de 1883–1884, y retirado el inciso editorial del párrafo narrativo de `sections/30-profetas-y-escritos.tex`.
- **B-05:** Corregida la aritmética en `sections/90-ediciones-y-conclusion.tex` y `research/scope.md` de `cuatro siglos` a `seis siglos` para el arco del siglo III a. C. al siglo IV d. C.
- **B-06:** Eliminado el rastro de *vosotros* (`«vuestros maestros»`) en `sections/80-estudios-textuales.tex` (`los maestros de Trifón`).
- **B-07:** Suprimida la elipsis inexistente `[\ldots]` entre los versículos contiguos Sal 50, 1 y Sal 50, 2 en la cita de Torres Amat y sustituida la referencia anglocéntrica por ediciones hispanas/modernas que no numeran los títulos de los salmos (como Reina-Valera).
- **B-08:** Alinearon 1-a-1 `sections/120-referencias.tex` (41 entradas, 41/41 citadas) y `research/source-audit.md` (incluyendo *La Biblia griega. Septuaginta* de Sígueme, el *Prefacio a Daniel* de san Jerónimo y la auditoría de los cuatro manuales críticos secundarios).
- **B-09 y A-01–A-07:** Unificada la puntuación de rayas conforme a la RAE (`---...---` con espacio exterior), `\textit{...}` para términos griegos/hebreos/alemanes y `\latin{...}` solo para latín, espacios irrompibles `~` y guiones `--`, estrechamiento de `4QJer`ᵇ/ᵈ en `sections/40` y `EV-07`, recorte contiguo del bloque de León XIII (línea 15 de `Providentissimus Deus`), precisión sobre Jünemann (1928–1932/1992), Gotinga (`entre otros`), Mansi III / Cirilo / Jerónimo / P. Fouad 266 / `11QPs`ᵃ / Swete `1895--1912`, glosas de Torres Amat y armonización ortográfica completa del volumen.

**Reverificación:** `tools/document-schema check --run-gates` (0 errores), `tools/check-generation-metadata` (válido), `tools/check-web-edition` (válido), `tools/check-content-preflight` (salida 0: 63/63 bindings, 8/8 `spanishwitness`, 41/41 `references-used`, 0 errores en `spanish-verb-forms`, `citation-format`, `english-leakage`, `house-voice`, `identifiers-resolve`, `restricted-not-reproduced`), y `make check-site-languages` (69/69 OK).
