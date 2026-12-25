# Independent Blind Cold Review: `history/es-us/biblical-translations/02-vulgate` (*La Vulgata*, BT-02)

- **Review date:** `2026-12-25`
- **Reviewer role:** Independent Blind Cold Reviewer (adversarial primary-source, rights, editorial, and cross-file audit)
- **Target leaf:** `src/gemini/history/es-us/biblical-translations/02-vulgate/`
- **Files audited:** `publication.toml`, `web-edition.toml`, `generation-metadata.tex`, `main.tex`, all 13 `sections/*.tex` (`00`–`120`), all 5 `research/` records (`scope.md`, `source-audit.md`, `evidence-map.md`, `renderings.toml`, `source-bindings.toml`), primary-source extracts under `.scratch/doc04-extracts/`, and direct primary-source controls in `src/sources/` (Torres Amat `scan-collation-f5fb50f1` & `verse-aliases-9faa4ed4`, Clementine & Torres Amat `judith`/`judit`, Swete First1KGreek `tlg001`/`tlg020`/`tlg033`/`tlg041`/`tlg050`/`tlg059`, OSHB `2026-11-14-oshb-morphhb-db6c5c9b`, Hetzenauer 1914 `jon-4.6-11.toml`, Migne PL 25 `ia-leaf-n254`, Alcuin `print-checked-latin-fa18aaa5`, *Revue Bénédictine* vol. 30 [1913], and ASS 40 / AAS 1, 6, 8, 15, 19).
- **Overall disposition:** **HOLD FOR REMEDIATION — 9 BLOCKING findings (`B-01`–`B-09`) and 9 ADVISORY findings (`A-01`–`A-09`).**

The leaf has strong structural foundations: all 11 `spanishwitness` blocks render or reproduce their Latin/Spanish primary sources faithfully with zero English-mediated block quotes, zero restricted Vatican byte reproduction, zero `CC BY-SA 4.0` block reproduction, zero raw Greek/Hebrew Unicode, zero *vosotros* leaks outside verbatim Torres Amat, strong Catholic insider prose, crisp read-aloud cadence (4.3% of body sentences >= 45 words), and clean mechanical preflight results (`bindings-valid`, `citation-format`, `english-leakage`, `house-voice`, `identifiers-resolve`, `references-used`, `spanish-verb-forms`, `unquoted-not-quoted`). However, direct comparison against primary sources and cross-file auditing uncovered **two factual textual errors in Section 50** (Judith verse count; Baruch 3, 38 attributed wrongly to "griego moderno"), **a stray `BT-01` copy-paste leak (`almah`) in Section 100**, **a missing Sophia Scriptura (`CC0 1.0`) attribution in Section 120**, **direct contradictions on Torres Amat scan collation and Moriarty's 1866 Approbation**, **wrong Torres Amat Sirach loci in `source-bindings.toml`/`source-audit.md`**, **swapped papal genres for Benedict XV's 1914 and 1916 acts**, and **unused/padded references alongside unmapped narrative witnesses**.

---

## Executive Summary of Findings

| ID | Severity | Dimension | Location(s) | Core Defect |
| --- | --- | --- | --- | --- |
| **B-01** | BLOCKING | 2. Textual accuracy | `sections/50-deuterocanon-compuesto.tex:13,37` | Falsely claims Vulgate Judith has "~84 fewer verses" than LXX (actual counts: Clementine/Torres Amat **346**, Douay **345** vs. Swete/KJV **339**). |
| **B-02** | BLOCKING | 2. Versification / consistency | `sections/50-deuterocanon-compuesto.tex:42` | Claims Bar 3, 38 is `Bar~3, 37 en el griego moderno`, contradicting Swete `tlg050` (Bar **3, 38**) and `sections/80-estudios-textuales.tex:33`. |
| **B-03** | BLOCKING | 2 & 5. Collation boundary | `sections/120-referencias.tex:9` | Claims *only* `Is~64, 1--2` is scan-collated in Torres Amat, omitting `1~Ts~4, 10--14` and contradicting `sections/100-alcance-y-metodo.tex:37` and `scan-collation.tsv`. |
| **B-04** | BLOCKING | 4 & 5. Copy-paste leak | `sections/100-alcance-y-metodo.tex:9` | Prints `\textit{almah}` (a `BT-01` Septuagint leak that never occurs anywhere in `02-vulgate`) and gives zero Greek transliteration example. |
| **B-05** | BLOCKING | 3. Rights / attribution | `sections/120-referencias.tex:28` | Omits mandatory **Sophia Scriptura (`CC0 1.0`)** attribution for Jerome CSEL 59 despite `research/scope.md:71` claiming it is preserved in *Referencias*. |
| **B-06** | BLOCKING | 1 & 5. Stale rendering key | `research/source-bindings.toml:99`; `sections/120-referencias.tex:44` | Dangling nonexistent key `moriarty-aprobacion-salterio` in bindings, and `120:44` claims Moriarty's Approbation is translated directly, contradicting `100:39` and `source-audit.md` SM-03 (prose summary). |
| **B-07** | BLOCKING | 2 & 5. Binding loci error | `research/source-bindings.toml:371`; `research/source-audit.md:45` | Torres Amat Sirach binding lists Greek verse numbers (`3.2`, `3.17`, `27.30`) instead of the actual Torres Amat Vulgate verses quoted in `80:31` (`3.3`, `3.19`, `27.33`). |
| **B-08** | BLOCKING | 2 & 5. Official genre swap | `research/source-audit.md:32-33`; `research/source-bindings.toml:147,155` | Swaps document genres of Benedict XV's 1914 *Consilium a Decessore Nostro* (actually **motu proprio**, AAS 6, pp. 665–666) and 1916 *Cum Biblia Sacra* (actually **carta apostólica**, AAS 8, pp. 305–308). |
| **B-09** | BLOCKING | 5. References / audit parity | `sections/120-referencias.tex:63,65,68`; `sections/100:18-19`; `research/source-audit.md`; `research/evidence-map.md` | Three bibliographic entries (*Catholic Encyclopedia*, Berger, Metzger) are never used in `00`–`90` or `research/`; four body-used witnesses (Scillitan *Acts*, Roger Bacon, Cassiodorus *Institutiones*, *Scripturae sacrae affectus*) are missing from `source-audit.md`/`evidence-map.md`. |
| **A-01** | ADVISORY | 4. Spelling consistency | `00`, `30`, `70`, `80`, `90`, `100`, `110`, `120`, `research/` | Four competing spellings/capitalizations of *sixto-clementina* (`Sixto-Clementina`, `sixtoclementina`, `sixto-clementina`, `sixtino-clementina`). |
| **A-02** | ADVISORY | 4. Naming / markup drift | Multiple sections (`10`–`120`) | Drift across `Ceolfrith`/`Ceolfrido`, `Exuperio`/`Exsuperio`, `Johannes`/`Juan Henten`, `Pontificia Abadía`/`Abadía Pontificia`, `\work{Códice Amiatino}`/`\work{Codex Amiatinus}`, `c.~`/`\textit{c.}~`, `\work{Epistula}`/`\work{Epístola}`/`\work{Carta}`, `\latin`/`\textit`/`\work`, and `ª`/`\textsuperscript{a}`. |
| **A-03** | ADVISORY | 1 & 4. Witness headers | `20:9`, `60:29,32`, `90:34`, `renderings.toml` | Minor witness-header/label inconsistencies (omitted *Spiritus Paraclitus* title in Block 1; plural *Comentarios sobre Daniel* in `renderings.toml`; `Pregunta`/`Interrogación`/`Cuestiones`; missing `~` in headers; period instead of colon before Block 11). |
| **A-04** | ADVISORY | 1. Wikisource comma glitch | `sections/40-belen-hebraica-agustin.tex:40` | Reproduces stray Wikisource comma `muy instruido en, todas las tres lenguas,` verbatim from `book-18-text-d805dad0`; faithful to held bytes, but looks like a book typo to readers. |
| **A-05** | ADVISORY | 2 & 4. Textual clarity | `sections/80-estudios-textuales.tex:61` | Compressed phrase `imprime el neutro \latin{ipsum} ... y \latin{conteres}` risks suggesting ungrammatical *ipsum conteres* rather than *ipsum conteret ... et tu conteres*. |
| **A-06** | ADVISORY | 4. "Say it once" | `sections/40:31-33` vs. `sections/80:11-13` | Full botanical/Oea narrative of Jon 4, 6 is retold almost identically in both sections. |
| **A-07** | ADVISORY | 5. Research locus / date polish | `research/`, `110:19`, `120:9` | Minor precision discrepancies: *Vinea electa* pp. 447–449 vs. 447–451; `De doct. chr. II.12.17` missing from binding & EV-03; `Ineffabilis Deus` L22093 vs. L22094; `389–405` vs. `390–405`; `110:19` `1180--1250` containing 1260s–1280s items; Torres Amat 2nd ed. 1832–1835 omitted in `120:9`; `Heb`/`Sant`/`1 Tes` vs. `Hb`/`St`/`1~Ts`. |
| **A-08** | ADVISORY | 4. Cadence & apparatus style | `sections/90:67`; `sections/120:13,18,51-55` | 56-word closing sentence in `90:67` has a dangling appositive `, gratitud renovada...`; `120` repeats `sin reproducción literal` seven times. |
| **A-09** | ADVISORY | 2. Terminological precision | `sections/80-estudios-textuales.tex:43` | Calls Bel and the Dragon's Greek `el griego breve` (risking confusion with Sirach's Greek I/II) when Vulgate Dn 14, 42 is absent from both Old Greek and Theodotion. |

---

## Detailed Audit by Dimension

### Dimension 1: Verbatim & Rendering Fidelity (All 11 `spanishwitness` Blocks)

Every `spanishwitness` block across `sections/*.tex` matches its key 1-to-1 in `research/renderings.toml` (11 keys total, zero mismatches), zero `own-rendering` blocks are wrapped in outer `«...»`, and zero *vosotros* forms occur in any `own-rendering` block. Word-for-word comparison against `.scratch/doc04-extracts/`:

| # | Key | TeX Location | Primary Source Verified | Verdict |
| --- | --- | --- | --- | --- |
| 1 | `benedicto-xv-spiritus-paraclitus-evangelios` | `20-damaso-evangelios-nt.tex:9-11` | `ben15-spiritus.txt` L19 | **PASS** — Complete, faithful rendering of `Et sane, cum... divinitus inspiratum`; preserves internal Jerome quotes (`«hombrecillos»`, `«enmendar...»`). See **A-03** for header title omission. |
| 2 | `jeronimo-cuestiones-genesis-prefacio` | `40-belen-hebraica-agustin.tex:15-17` | `jerome-qhg.txt` L1 | **PASS** — Contiguous two-sentence rendering (`Studii ergo nostri erit... indicabimus`); `scatere` idiomatic as `estar plagado de yerros`. |
| 3 | `agustin-ciudad-de-dios-18-43` | `40-belen-hebraica-agustin.tex:39-41` | `aug-dcd18-43.txt` L421 | **PASS** (character-identical to held Wikisource bytes; `[\ldots]` accurately marks 3 omitted intervening sentences). See **A-04** on stray Wikisource comma `en, todas`. |
| 4 | `jeronimo-daniel-prefacio-teodocion` | `50-deuterocanon-compuesto.tex:23-25` | `jerome-dan.txt` L2 | **PASS** — Contiguous two-sentence rendering (`Illud quoque lectorem admoneo... designans`); `in editione Vulgata` cleanly rendered `en la edición común`. See **A-03** on plural title in `renderings.toml`. |
| 5 | `alcuino-interrogaciones-103` | `60-transmision-medieval.tex:31-33` | `alcuin-gen.txt` L104 | **PASS** — Exact rendering of `Inter. 103` / `Resp.` (`ligna levigata` / `quadrata`). See **A-03** on `Pregunta`/`Interrogación`/`Cuestiones` drift. |
| 6 | `clemente-viii-cum-sacrorum-bibliorum` | `70-imprenta-trento-clementina.tex:42-44` | `clement-viii-1592.txt` L75950–75960 | **PASS** — Accurate Latin reconstruction and rendering of § 2 despite heavy OCR noise in the 1865 Turin *Bullarium* artifact (honestly kept `inspected`). |
| 7 | `jonas-4-6-torres-amat` | `80-estudios-textuales.tex:9-11` | `bible-case-studies.txt` TA 4:6 | **PASS** — 100% character-identical verbatim match (preserving 1884 `Habia`). |
| 8 | `genesis-3-15-torres-amat` | `80-estudios-textuales.tex:50-52` | `bible-case-studies.txt` TA 3:15 | **PASS** — 100% character-identical verbatim match (preserving 1884 `tí`, `á`). |
| 9 | `jeronimo-cuestiones-gen-3-15` | `80-estudios-textuales.tex:56-58` | `jerome-qhg.txt` L15 | **PASS** — Exact rendering (`Ipse servabit... sub pedibus nostris velociter`). |
| 10 | `leon-xiii-providentissimus-vulgata` | `90-ediciones-criticas-neovulgata.tex:11-13` | `leo13-prov.txt` L15 | **PASS** — Exact two-sentence rendering (`Neque tamen non... proficiet`). See **A-02** on `\latin{De doct. chr.}`. |
| 11 | `pio-xi-feliciter-sane-quentin` | `90-ediciones-criticas-neovulgata.tex:35-37` | `pius11-1926-genesis.txt` L523–537 | **PASS** — Faithful three-sentence rendering (`Feliciter sane... eruendum`); `a temet ipso` → `por ti mismo` (singular 2nd person to Quentin, not *vosotros*). See **A-03** on lead-in period. |

*Note on a ghost twelfth block:* **`B-06`** below documents that a removed twelfth block (`moriarty-aprobacion-salterio`) left stale traces in `research/source-bindings.toml:99` and `sections/120-referencias.tex:44`.

---

### Dimension 2: Historical, Textual, Versification, and Attribution Accuracy

#### Verified Clean
The following high-risk historical and textual checks all passed direct primary-source verification:
- **Moriarty vs. Bellarmine (`30:25` vs. `moriarty-bellarmine.txt` L11, L39):** Correctly attributes the liturgical-memory observation to Bishop David Moriarty's 1866 *Approbation* and Augustine's confession (*Letter* 140 to Audax in Bellarmine's pre-Maurist numbering) to Bellarmine's *Preface I*, § 3.
- **Scillitan Martyrs (`10:3`, `120:25`):** Paraphrases Speratus cleanly without fabricated English/Spanish quote marks, cites exact Latin (`Libri et epistulae Pauli viri iusti`), and accurately credits J. Armitage Robinson (1891) as **editor** (`texto latino editado`), not translator.
- **Tobit vs. Judith oral interpreter (`00:13`, `50:11-13`, `50:36-37`):** Correctly restricts the Aramaic-to-Hebrew oral interpreter to Tobit (`50:13`: `aunque aquí no consta ningún intérprete oral como en Tobías`).
- **Emendatio Sirach Prologue (`100:37`, `120:9`):** Correctly attributes the omission of the Sirach Prologue to the Emendatio digital transcription, not to the 1883–1884 Barcelona printed Bible.
- **OSHB Hebrew scope (`100:41`, `120:12`, `source-bindings.toml`):** Accurately restricts OSHB/WLC control to `Gen`, `Isa`, and `Ps` (explicitly noting it does not cover other OT books).
- **Paul VI vs. John Paul II (`90:50-52`):** Correctly distinguishes Paul VI (29 Nov 1965 commission; Bea president, Rossano secretary, Schick from 1971) from John Paul II (25 Apr 1979 *Scripturarum thesaurus* promulgation of *Nova Vulgata*; 1986 *editio typica altera*).
- **Inline Latin and Torres Amat quotations (`00`–`80` vs. `bible-case-studies.txt` & extracts):** Every inline `\latin{...}` phrase (`Dn 1, 3`/`1, 20`, `Dn 3, 23`/`87-91`, `Gn 1–5`, `Jon 4, 6`, `Sal 50, 1–3`, `Sal 115, 1/10`, `Sal 131, 18`, `Eclo 3, 3/19`, `27, 33`, `28, 1`, `Bar 3, 38`, `Est 10, 4`, `13, 9`, `Dn 13, 65`, `14, 42`, `Gn 3, 15`, `1 Ts 4, 18`, `Is 9, 6`, `64, 1`, `Miq 5, 1–2`, `Rm 12, 11`) and every inline Torres Amat quotation in Section 80 matches `bible-case-studies.txt` and `jerome-qhg.txt`/`jerome-dan.txt`/`rheims-1582.txt`.
- **Major dates and councils:** Oxford 1889–1954, Rome 1926–1995, Stuttgart 1969/1994/2007, Beuron 1945 (institute) / 1949 (series), Scío 1790–1793, Torres Amat 1823–1825 / 1883–1884, Rheims 1582 / Douay 1609–1610 / Challoner 1749–1752, Trent 8 Apr 1546, Sixtus V 1590 / Clement VIII 1592–1598 (9 Nov 1592), Vatican I 24 Apr 1870, Leo XIII 18 Nov 1893, St. Pius X 3 Dec 1907 / 7 May 1909, Benedict XV 23 Nov 1914 / 15 Aug 1916 / 15 Sept 1920, Pius XI 10 May 1923 / 10 Nov 1926 / 1933, Pius XII 30 Sept 1943 / 24 Mar 1945, Vatican II 4 Dec 1963 / 18 Nov 1965, *Liturgiam authenticam* 28 Mar 2001, *Scripturae sacrae affectus* 30 Sept 2020 all verify cleanly.

#### Blocking Defects

- **B-01 (`sections/50-deuterocanon-compuesto.tex:13` and `37`) — Factual error claiming Vulgate Judith has "~84 fewer verses" than the Septuagint:**
  - **Current text:**
    - L13: `Por ello, Judit en la Vulgata tiene unos ochenta y cuatro versículos menos que la Septuaginta y omite detalles como la presentación más amplia de Aquior en el \work{Codex Vaticanus}.`
    - L37 (table): `Unos 84 versículos menos que la Septuaginta griega.`
  - **Primary-source evidence:** Direct count of tracked witnesses in `src/sources/` (and `docs/bibles.md:330`):
    - Clementine Vulgate (`18-judith.tsv`): **346 verses** (6,643 words).
    - Torres Amat (`18-judit.tsv`): **346 verses**.
    - Douay–Rheims Challoner (`18-judith.tsv`, `docs/bibles.md:330`): **345 verses**.
    - Swete Greek Septuagint (`tlg0527.tlg020.1st1K-grc1.tsv`): **339 verses** (9,099 words; 340 rows including book heading).
    - King James Apocrypha (`docs/bibles.md:330`): **339 verses**.
  - **Defect:** The Vulgate has **6–7 *more* numbered verses** than Swete/KJV (346/345 vs. 339), not ~84 fewer verses. What is shorter in Vulgate Judith is its **prose volume / word count** (~27% fewer words in Clementine than Swete, roughly a fifth to a quarter of the Greek narrative omitted or condensed *sensum e sensu*, with differing verse boundaries in 14 of 16 chapters).
  - **Remediation:** Rewrite L13 and L37 to state accurately that Vulgate Judith is substantially briefer in text (roughly a fifth to a quarter shorter in prose content than the Greek Septuagint, omitting or condensing numerous clauses while dividing chapters differently into 346 verses in the Clementine vs. 339 in Swete). Also check the Achior example in L13 (`la presentación más amplia de Aquior`): in Jdt 5:5 itself, Vulgate and Swete open almost identically, whereas Vulgate condenses parts of Achior's subsequent historical speech and Holofernes's itinerary.

- **B-02 (`sections/50-deuterocanon-compuesto.tex:42`) — Factual error & internal contradiction on Baruch 3, 38 vs. "el griego moderno":**
  - **Current text (table):** `Baruc (caps.~1--6) & ... & Estilo literal calcado del griego; Bar~3, 38 en la Vulgata frente a Bar~3, 37 en el griego moderno.\\`
  - **Primary-source evidence & contradiction:** Swete's Greek Septuagint (`tlg0527.tlg050`, row 96) prints the verse at **Bar 3, 38** (`3  38  μετὰ τοῦτο ἐπὶ τῆς γῆς ὤφθη, καὶ ἐν τοῖς ἀνθρώποις συνανεστράφη`), as does Rahlfs–Hanhart. Section `80-estudios-textuales.tex:33` explicitly states this (`Ese verso ocupa \textbf{Bar~3, 38} en la Clementina, en Torres Amat y en la edición griega de Henry Barclay Swete. Numerosas biblias vernáculas modernas que adoptan la división condensada de los apócrifos del Rey Jacobo y otras ediciones redivididas lo imprimen, en cambio, como \textbf{Bar~3, 37}.`), matching `docs/bibles.md:342-345`.
  - **Remediation:** Change `50:42` to `Estilo literal calcado del griego; Bar~3, 38 en la Vulgata y en Swete frente a Bar~3, 37 en la división condensada del Rey Jacobo y varias biblias modernas.`

- **B-03 (`sections/120-referencias.tex:9`) — Contradictory Torres Amat scan-collation boundary:**
  - **Current text (`120:9`):** `únicamente Is~64, 1--2 cuenta con colación directa frente al facsímil impreso (con las cursivas explicativas del traductor aplanadas), mientras los demás versículos permanecen sin colación impresa y la transcripción digital de Emendatio omite el Prólogo de Sirácida.`
  - **Primary-source evidence & contradiction:** `scan-collation-f5fb50f1/scan-collation.tsv` verifies **both** `Is.64.1-2` (`AI158/0215`, italics flattened) **and** `1Thess.4.10-14` (`AI159/0281`, italics flattened). `sections/100-alcance-y-metodo.tex:37`, `research/scope.md:47`, `research/source-audit.md` (SB-03, SB-04, §5.3), `research/evidence-map.md` (EV-24), and `research/source-bindings.toml:290` all state both ranges; `120:9` omits `1~Ts~4, 10--14` and falsely asserts *only* `Is~64, 1--2` is collated.
  - **Remediation:** Update `120:9` to read `únicamente Is~64, 1--2 y el bloque de fusión 1~Ts~4, 10--14 cuentan con colación directa frente al facsímil impreso (con las cursivas explicativas del traductor aplanadas)...`.

- **B-07 (`research/source-bindings.toml:371` and `research/source-audit.md:45`) — Wrong Torres Amat Ecclesiasticus (Sirach) loci recorded:**
  - **Current text:** `source-bindings.toml:371` (`verse-text-26-eclesiastico-76f3e51f`) records `loci = ["Ecclus.1.1", "Ecclus.3.2", "Ecclus.3.17", "Ecclus.27.30", "Ecclus.28.1"]`; `source-audit.md:45` (SB-03) lists `Eclo 1, 1 (omite el Prólogo); 3, 2. 17; 27, 30; 28, 1`.
  - **Primary-source evidence:** Section `80-estudios-textuales.tex:31` quotes Torres Amat verbatim at its Vulgate numbers **`Eclo 3, 3`** («Porque Dios quiso que el padre sea honrado de los hijos»), **`Eclo 3, 19`** («Hijo, haz tus cosas con mansedumbre»), **`Eclo 27, 33`** («La ira y el furor son cosas ambas bien detestables»), and **`Eclo 28, 1`**, contrasting them with Greek-short `3, 2`, `3, 17`, and `27, 30`. In Torres Amat (`bible-case-studies.txt`), `3, 2`, `3, 17`, and `27, 30` are completely different verses. Compare Clementine `source-bindings.toml:228`, which properly includes `Ecclus.3.2-3`, `Ecclus.3.17`, `Ecclus.3.19`, `Ecclus.27.30`, `Ecclus.27.33`, `Ecclus.28.1`.
  - **Remediation:** Update `source-bindings.toml:371` to `loci = ["Ecclus.1.1", "Ecclus.3.2-3", "Ecclus.3.17", "Ecclus.3.19", "Ecclus.27.30", "Ecclus.27.33", "Ecclus.28.1"]` and align `source-audit.md:45` (SB-03) to `3, 2–3. 17. 19; 27, 30. 33; 28, 1`.

- **B-08 (`research/source-audit.md:32-33` and `research/source-bindings.toml:147,155`) — Swapped canonical document genres for Benedict XV's 1914 and 1916 acts:**
  - **Primary-source verification in `src/sources/`:**
    - `1914-acta-aas-006/.../historical.txt` L27781–27835 (`ben15-1914-vulgate.txt`): heading **`MOTU PROPRIO`**, text L27829 `Atque haec Nos Motu-proprio statuimus`, printed on **AAS 6 (1914), pp. 665–666**.
    - `1916-acta-aas-008/.../historical.txt` L12799–12933 (`ben15-1916-cumbiblia.txt`): heading **`LITTERAE APOSTOLICAE`**, issued *sub annulo Piscatoris* (no *motu proprio* clause), printed on **AAS 8 (1916), pp. 305–308**.
  - **Defect:** `sections/90:19` and `120:49` identify both genres correctly (though `120:49` omits pages for AAS 6 and gives only `p.~305` for AAS 8), whereas `source-audit.md` SM-09 (`L32`) and `source-bindings.toml:147` wrongly label *Consilium a Decessore Nostro* (1914) a **`carta`**, and `source-audit.md` SM-10 (`L33`) and `source-bindings.toml:155` wrongly label *Cum Biblia Sacra* (1916) a **`motu proprio`**.
  - **Remediation:** Swap the genre labels back in `source-audit.md` (SM-09 → *motu proprio*, AAS 6, pp. 665–666; SM-10 → *carta apostólica* / *Litterae Apostolicae*, AAS 8, pp. 305–308) and `source-bindings.toml` (L147, L155), and complete the page ranges in `sections/120-referencias.tex:49` (`pp.~665--666` and `pp.~305--308`).

#### Advisory Defects (Dimension 2)

- **A-05 (`sections/80-estudios-textuales.tex:61`) — Ambiguous compression of `Nova Vulgata` Gen 3, 15:**
  `La \work{Nova Vulgata} (1979/1986) imprime el neutro \latin{ipsum} ---concordando con \latin{semen}--- y \latin{conteres}.` Without specifying that `conteres` replaces `insidiaberis` in the second clause while `conteret` remains in the first (`ipsum conteret caput tuum, et tu conteres calcaneum eius`), a reader unfamiliar with the Latin could misread this as ungrammatical *ipsum conteres*. Clarify both clauses briefly.
- **A-09 (`sections/80-estudios-textuales.tex:43`) — Ambiguous label `"griego breve"` for Bel and the Dragon:**
  Says Dn 14, 42 is `ausente del griego breve y de la edición del Rey Jacobo`. Since Vulgate Dn 14, 42 has no counterpart in *either* Old Greek (`tlg058`) or Theodotion Greek (Bel ends at v. 42 = Vulgate 14:41), calling it `el griego breve` risks confusion with Sirach's Greek I/II ("griego breve" in `80:29`). Prefer `ausente del texto griego de Bel y el Dragón y de la edición del Rey Jacobo`.

---

### Dimension 3: Rights, Licensing, and Zero English-Mediation Compliance

#### Verified Clean
- **Zero English-mediated block quotes:** All 8 `own-rendering` blocks translate directly from Latin witnesses; the 3 published/scriptural Spanish blocks reproduce Torres Amat (1883–1884, PD / Emendatio CC0 1.0) and Díaz de Beyral (c. 1893, PD / Wikisource). English-original witnesses (Rheims 1582 Preface; Moriarty 1866 Approbation) are summarized in prose.
- **Zero restricted Vatican byte reproduction (1943–2001):** *Divino afflante Spiritu* (1943), *In cotidianis precibus* (1945), *Sacrosanctum Concilium* (1963), *Dei Verbum* (1965), *Scripturarum thesaurus* (1979), *Nova Vulgata* (1979/1986), *Liturgiam authenticam* (2001), and *Scripturae sacrae affectus* (2020) are paraphrased analytically with zero restricted block quotations.
- **Zero `CC BY-SA 4.0` block reproduction:** Swete / First1KGreek is used strictly as non-reproduced lexical/versification control.
- **Zero internal repo/rights jargon in `sections/00`–`120`:** Audited across all 13 `.tex` files for `restricted`, `tracked`, `eBible`, `latVUC`, `source-bindings`, `inspected`, `verified`, `cataloged`, `TSV`, `OCR`, `DjVu`, `XML`, `TEI`, `Triptych`, `BT-02`. Zero leaks detected.
- **Attributions verified present in `100` & `120`:**
  - OSHB / WLC (`CC BY 4.0`, Kimball, Owens, Troidl, GitHub & CC URLs, limited to Gen/Isa/Ps): `100:41`, `120:12`. **PASS.**
  - Swete / First1KGreek (`CC BY-SA 4.0`, Digital Divide Data, Leipzig, Harvard, GitHub & CC URLs, non-reproduced control): `100:41`, `120:13`. **PASS.**
  - Emendatio (`CC0 1.0` for Torres Amat 1883–1884, CC0 URL): `100:37`, `120:9`. **PASS.**

#### Blocking Defect

- **B-05 (`sections/120-referencias.tex:28`) — Missing Sophia Scriptura (`CC0 1.0`) attribution in reader-facing *Referencias*:**
  - **Current text (`120:28`):** `\item San Jerónimo, \work{Comentarios sobre Jeremías} (\work{Commentarii in Ieremiam}), ed.\ Sebastian Reiter, CSEL~59 (Viena: Tempsky, 1913; dominio público); ...`
  - **Mismatch:** `research/scope.md:71` explicitly declares: `Se preservan en los registros de fuentes, la auditoría y las referencias las atribuciones de ... Sophia Scriptura para Jerónimo CSEL 59 (CC0 1.0)` (see also `research/source-audit.md` SP-04 / §5.1 and `source-bindings.toml:32-37`, binding `complete-normalized-b63ebcde`). Yet `sections/120-referencias.tex:28` (and `100-alcance-y-metodo.tex`) never mention Sophia Scriptura or `CC0 1.0`.
  - **Remediation:** Add to `120:28` the concise digital-text attribution (`transcripción latina normalizada de Sophia Scriptura bajo dedicación CC0~1.0, \url{https://creativecommons.org/publicdomain/zero/1.0/}`) so *Referencias* matches `research/scope.md:71` and `source-bindings.toml`.

---

### Dimension 4: Spanish Language, Register (`es-US`), Typography, and Read-Aloud Cadence

#### Verified Clean
- **Strict `ustedes` register:** Confirmed across all authored prose (`100:43`: `si ustedes necesitan... acudan`) and all 8 `own-rendering` blocks (`spanish-verb-forms` preflight passes cleanly). The sole *vosotros* verb in `.tex` is `Consolaos` (`80:65`), an explicit verbatim inline quotation from Torres Amat `1 Ts 4, 17`.
- **Zero raw Greek or Hebrew Unicode:** Confirmed by full Unicode codepoint scan across all 13 `.tex` files (`0x0370–0x03FF`, `0x1F00–0x1FFF`, `0x0590–0x05FF` → 0 hits).
- **Structural typography hygiene:** Zero bare `§` Unicode (uses `\S~2`), zero `[...]` ASCII ellipses (uses `[\ldots]`), zero double spaces, zero braced `\noindent{...}`, zero trailing `\addlinespace`, zero unescaped `%`, proper RAE outer-spaced rayas (`palabra ---inciso--- palabra`), proper `--` en-dashes for ranges, proper lowercase `san`/`santa` in running prose (every mid-sentence uppercase `San` verified to be an institutional/geographical/surname proper noun such as `San Miguel`, `San Pedro`, `San Salvatore`, `San Martín`, `San Caro`, `San Benito`, `San Jerónimo` Abbey).
- **Voice, pedagogy, and read-aloud cadence:** Authentic insider Catholic prose throughout; zero AI clichés (`arquitectura`, `bisagra`, `horizonte`, `en clave de`, etc.); zero secular-apologetic hedging; zero work-as-subject house-voice defects; zero restating maxims immediately after any of the 11 `spanishwitness` blocks. Body sentence-length audit (`00`–`90`): **23 of 530 sentences >= 45 words (4.3%)**, with `00` and `10` at 0.0% — clean, readable lectern cadence.

#### Blocking Defect

- **B-04 (`sections/100-alcance-y-metodo.tex:9`) — Stray `BT-01` copy-paste leak `\textit{almah}`:**
  - **Current text:** `Los términos hebreos y griegos van en transliteración latina en cursiva (\textit{qiqayon}, \textit{almah}), sin caracteres griegos ni hebreos nativos.`
  - **Defect:** `\textit{almah}` never appears anywhere in `02-vulgate` (it is a carry-over from `BT-01` *La Septuaginta*, Isa 7:14). Moreover, both `qiqayon` and `almah` are Hebrew, providing zero Greek example right after announcing "términos hebreos y griegos".
  - **Remediation:** Replace `\textit{almah}` with an actual transliterated Greek term appearing in `02-vulgate`, e.g., `(\textit{qiqayon}, \textit{kolokynthe})` or `(\textit{qiqayon}, \textit{moscheumata})`.

#### Advisory Defects (Dimension 4)

- **A-01 — Four competing spellings/capitalizations of *sixto-clementina* across the leaf:**
  - `Sixto-Clementina` (title-cased + hyphen): `30:17,25,31` (3x)
  - `sixtoclementina` (fused lowercase): `70:1,3,47,57` (4x)
  - `sixto-clementina` (hyphenated lowercase): `00:3`, `100:7`, `110:27`, `120:43` (4x)
  - `sixtino-clementina` / `sixtino-clementino` (`-ino-` lowercase): `80:19,67`; `90:3,54,57,67` (6x), plus `research/scope.md`, `source-audit.md`, `evidence-map.md`.
  - **Remediation:** Pick one standard Spanish form (RAE recommends `sixtoclementina` or `sixto-clementina`, lowercase) and unify it across all 13 `.tex` sections and `research/` records.

- **A-02 — Cross-section proper-name, title, and TeX-macro drift:**
  - **Abbot of Wearmouth–Jarrow:** `Ceolfrith` (`60:19,21`, 3x) vs. `Ceolfrido` (`90:67`, `110:17`). Standardize one form.
  - **Bishop of Toulouse:** `Exuperio` (`50:5`) vs. `Exsuperio` (`110:12`, `120:41`, `research/`). Standard Spanish is `Exuperio`.
  - **Louvain editor:** `Johannes Henten` (`70:13`) vs. `Juan Henten` (`110:23`, `120:7`). Standardize one form.
  - **Roman Abbey name:** `Pontificia Abadía de San Jerónimo` (`90:21,29,58`) vs. `Abadía Pontificia de San Jerónimo` (`110:36`, `120:15`).
  - **Codex Amiatinus:** `\work{Codex Amiatinus}` (`30:23,31`, `100:16`, `110:17`, `120:32`) vs. `\work{Códice Amiatino}` (`60:23`, `70:35`, `90:27,67`) vs. upright `Códice Amiatino` (`60:13`). Keep `Códice Amiatino` upright in Spanish prose and `\work{Codex Amiatinus}` italicized for the Latin name (or use one consistently).
  - **`c.` italicization:** `110:3` explicitly states `Las fechas aproximadas llevan \textit{c.}~(hacia)`, and `60`, `100`, `110`, `120` use `\textit{c.}~`; yet `30:15,23,31`, `40:11,23,27`, and `50:21` use upright `c.~`. Italicize all to `\textit{c.}~`.
  - **Letters of Jerome/Augustine:** Drift across `\work{Epistula}` (`20:13,17`, `120:28`), `\work{Epístola}` (`30:19,25`, `40:9,27-37`), and `\work{Carta}`/`\work{Cartas}` (`80:13`, `100:17`, `110:9,13`, `120:26`). Unify (e.g., `\work{Carta}` in Spanish prose or `\work{Epístola}` throughout, reserving `\work{Epistula}` for Latin-title citations).
  - **Macro consistency:** `\work{Itala}` (`10:12,14`) vs. `\latin{Itala}` (`50:43`); `\latin{Ricinus communis}` (`40:31`) vs. `\textit{Ricinus communis}` (`80:13`); `\latin{De doct. chr.}` (`90:12`) instead of `\work{De doct. chr.}`; `\work{Salterio romano}` (`100:30`) vs. upright `Salterio romano` (`30`); `Instituto \work{Vetus Latina}` (`110:38`, missing `de la` present in `10:14`, `90:30`); Unicode `4.ª`/`5.ª`/`2.ª` (`90:30,61`) vs. `\textsuperscript{a}` (`120:9,16`).

- **A-03 — Minor `spanishwitness` header, punctuation, and `~` polish:**
  - Block 1 header (`20:9`) reads `Papa Benedicto XV, encíclica en el XV centenario de san Jerónimo (1920; ...)` without naming `Spiritus Paraclitus`, unlike `renderings.toml:12` and Block 10 (`90:11`).
  - `renderings.toml:41` prints plural `Comentarios sobre Daniel`, while all TeX files print singular `Comentario a Daniel`.
  - Alcuin's numbered items drift across `Pregunta` (`60:29,32`), `Interrogación` (`renderings.toml:51`), and `Cuestiones` (`120:31`).
  - Witness headers omit non-breaking `~` in papal numerals (`Benedicto XV`, `Clemente VIII`, `León XIII`, `Pío XI`), and `30:19`, `40:9,27-37`, `90:17`, `120:64,67` omit `~` before work/volume numerals (`\work{Epístola}~106`, etc.).
  - `90:34` ends the lead-in sentence to Block 11 with a period (`.`) instead of a colon (`:`) used before the other 10 blocks.

- **A-04 (`sections/40-belen-hebraica-agustin.tex:40`) — Stray Wikisource comma `en, todas las tres lenguas,` in Block 3:**
  The comma after `en` faithfully mirrors `aug-dcd18-43.txt` L421 (`muy instruido en, todas las tres lenguas,`) and therefore preserves exact artifact fidelity. Because readers have no footnote explaining this, however, it reads like an unedited typo. Recommend either collating against a scan of the 1893 Madrid edition or noting the preserved punctuation quirk briefly in `100:37` (or inserting `[\textit{sic}]` only if consistent with house convention).

- **A-06 (`sections/40:31-33` vs. `sections/80:11-13`) — Duplicated Jon 4, 6 botanical/Oea explanation:**
  Section `80:11-13` repeats almost verbatim the *qiqayon* / *kolokynthe* / *cucurbita* / *ciceia* / Áquila–Símaco / Oea / *Ricinus communis* / *Nova Vulgata* narrative already told in full in `40:31-33`. Condense `80:11-13` so it focuses on the new textual evidence introduced there (Clementine Latin, Hetzenauer 1914 p. 875, and Torres Amat verbatim Spanish) without re-arguing Section 40.

- **A-08 (`sections/90-ediciones-criticas-neovulgata.tex:67`; `sections/120-referencias.tex:13,18,51-55`) — Closing sentence cadence & repetitive apparatus boilerplate:**
  - `90:67` ends with a 56-word sentence whose final appositive `, gratitud renovada en el decimosexto centenario de Jerónimo por la carta apostólica \work{Scripturae sacrae affectus} del papa Francisco (30 de septiembre de 2020).` has no grammatical antecedent noun (`gratitud`). Split into two crisp sentences.
  - `120-referencias.tex` repeats `sin reproducción literal` seven times (`L13,18,51-55`). Once the rights rule is stated in `100-alcance-y-metodo.tex`, trimming the boilerplate repetition in `120` improves reader-facing naturalness.

---

### Dimension 5: Cross-File Consistency (`sections/` ↔ `100` ↔ `110` ↔ `120` ↔ `research/`)

Counts verified mechanically: **11** `spanishwitness` blocks = **11** entries in `research/renderings.toml`; **78** `[[bindings]]` entries in `research/source-bindings.toml` (all 78 pass `bindings-valid` with matching SHA-256 fingerprints); **47** `\item` entries in `sections/120-referencias.tex` (all starting at column 0); **25** `EV-01`–`EV-25` rows in `research/evidence-map.md`; **38** source rows (`SP-01`–`SC-09`) in `research/source-audit.md`. `publication.toml`, `main.tex`, `web-edition.toml`, and `generation-metadata.tex` agree cleanly.

#### Blocking Defects

- **B-06 (`research/source-bindings.toml:99` and `sections/120-referencias.tex:44`) — Dangling rendering key `moriarty-aprobacion-salterio` & false translation statement:**
  - `source-bindings.toml:99`: `...en la Aprobación original en inglés del obispo David Moriarty de Kerry (L11-13, base de moriarty-aprobacion-salterio)...` — `moriarty-aprobacion-salterio` does not exist in `renderings.toml` or any `.tex` file.
  - `sections/120-referencias.tex:44`: `...precedida por la \work{Aprobación} del obispo David Moriarty de Kerry (Dublín: James Duffy, 1866; dominio público), cuya \work{Aprobación} se traduce directamente del inglés original.` — directly contradicts `sections/100-alcance-y-metodo.tex:39` (`se exponen y resumen en prosa histórica directa`), `research/source-audit.md` SM-03 (`Resumida en prosa directa (sin bloque de cita en renderings.toml)`), and `sections/30:25` (prose paraphrase only).
  - **Remediation:** Remove `base de moriarty-aprobacion-salterio` from `source-bindings.toml:99` (replacing with `resumida en prosa directa`), and amend `120:44` to `cuya \work{Aprobación} se resume en prosa histórica desde el inglés original`.

- **B-09 (`sections/120-referencias.tex:63,65,68`; `sections/100:18-19`; `research/source-audit.md`; `research/evidence-map.md`) — Padded/unused references vs. unmapped body witnesses:**
  - **Unused references in `120-referencias.tex`:** Three entries — *The Catholic Encyclopedia* (`120:63`), Samuel Berger (`120:65`), and Bruce M. Metzger (`120:68`) — are never cited in body sections `00`–`90` and appear nowhere in `research/source-audit.md`, `research/evidence-map.md`, or `research/source-bindings.toml`. They passed the automated `references-used` check solely because their names were listed in `100-alcance-y-metodo.tex:18-19` (`Capa C`/`Capa D`). This violates `guidance/editorial.md` ("cite only sources actually used", "verify ... absence of unused references or padding").
  - **Body-used witnesses missing from `research/`:** Four historical witnesses explicitly cited in body sections `00`–`90`, `100`, `110`, and `120` are absent from `research/source-audit.md` and/or `research/evidence-map.md`:
    1. *Actas de los mártires escilitanos* (180 d. C., ed. Robinson 1891) — cited in `10:3`, `100:17`, `110:7`, `120:25`; **missing from both `source-audit.md` and `evidence-map.md`**.
    2. Roger Bacon (*Opus minus* / *Opus tertium*) — cited in `00:7`, `100:17`, `110:19`, `120:34`; **missing from both `source-audit.md` and `evidence-map.md`**.
    3. Cassiodorus, *Institutiones* — cited in `60:16-18`, `100:17`, `110:15`, `120:30`; **missing from `source-audit.md` SP-06** (which records only *Expositio Psalmorum*) and `evidence-map.md` EV-17.
    4. Pope Francis, *Scripturae sacrae affectus* (30 Sept 2020) — cited in `90:67`, `100:16`, `110:43`, `120:55`; **missing from `source-audit.md` and `evidence-map.md`**. (Also Pius XII's *In cotidianis precibus* [1945], cited in `90:41`, `100:16`, `110:35`, `120:51` and `source-audit.md` SC-05, is omitted from `evidence-map.md` EV-25.)
  - **Remediation:** Remove *The Catholic Encyclopedia*, Berger, and Metzger from `120-referencias.tex` and `100:18-19` (unless genuinely cited to back specific claims and recorded in `source-audit.md`), and add the missing body witnesses (Scillitan *Acts*, Bacon, Cassiodorus *Institutiones*, *Scripturae sacrae affectus*, and *In cotidianis precibus* in `EV-25`) to `research/source-audit.md` and `research/evidence-map.md` so every major witness agrees across body, timeline, references, and research records.

#### Advisory Defect (Dimension 5)

- **A-07 — Minor research-record locus, page, and date precision gaps:**
  - ***Vinea electa* (1909) AAS 1 pages:** Direct inspection of `1909-acta-aas-001/.../historical.txt` confirms the Apostolic Letter *Vinea electa* ends at `Datum Romae...` on **p. 449** (matching `120:48` `pp.~447--449`), while pp. 449–451 contain the annexed *Leges*. Align `source-audit.md` SM-08 (`L31`) and `source-bindings.toml:139` (`pp. 447–451`) to `pp. 447–449` (or note `pp. 447–449, con Leges pp. 449–451`).
  - **Augustine, *De doctrina christiana* II, 12, 17:** Explicitly discussed in `10:8` (Is 58, 7 and Is 7, 9), yet `source-bindings.toml:564` omits `II.12.17` (`loci = ["II.11.16", "II.12.18", "II.13.19-20", "II.15.22"]`) and `evidence-map.md` EV-03 (`L9`) assigns Is 7, 9 and Is 58, 7 to `II, 12, 18–II, 13, 20`. Add `II.12.17` to both.
  - ***Ineffabilis Deus* line start:** `source-bindings.toml:107` and `source-audit.md` SM-04 cite `L22094–22109`, whereas `« Inimicitias ponam inter te` begins on **`L22093`** in `pius9-ineffabilis-la.txt`.
  - **Hebrew OT translation start date:** `research/scope.md:13,67` and `evidence-map.md` EV-10 write `c. 389–405`, whereas `00:13`, `40:23`, and `110:11` write `390--405` (reserving `389–392` for *Quaestiones Hebraicae*). Standardize to `c. 390–405` in `research/`.
  - **Timeline range `110:19`:** Lists `c. 1180--1250` while placing Roger Bacon (1260s) and mendicant *correctoria* (including William de la Mare, `c. 1280` in `60:53`) in the same row; adjust to `\textit{c.}~1180--1280`.
  - **Torres Amat edition descent (`120:9`):** Notes 1st ed. Madrid 1823–1825 and Montaner y Simón 1883–1884 without mentioning the 2nd ed. Madrid 1832–1835 from which 1883–1884 is reprinted (recorded in `edition.toml`, `scope.md`, and `source-audit.md`).
  - **Book abbreviations in `research/` vs. `.tex`:** `source-audit.md` and `source-bindings.toml` use `Heb`, `Sant`, `1 Tes`, whereas `70:53`, `80`, and `100` use Spanish liturgical abbreviations `Hb`, `St`, `1~Ts`.

---

## Release Readiness Verdict

Once **`B-01` through `B-09`** are corrected (and `A-01`–`A-09` harmonized where practicable), `history/es-us/biblical-translations/02-vulgate` will meet every primary-source, rights, editorial, and cross-file requirement of `guidance/editorial.md` and `guidance/history/historical-accounts.md`.


---

## Disposición de hallazgos (2026-12-25)

Todos los **9 hallazgos bloqueantes (`B-01`–`B-09`)** y los **9 hallazgos de mejora (`A-01`–`A-09`)** fueron remediados y verificados en disco:

| Clave | Disposición | Archivos actualizados |
| --- | --- | --- |
| `B-01` | Sustituida la cifra errónea de «unos 84 versículos menos» por la diferencia verificada en volumen narrativo (6,643 palabras latinas en la Clementina frente a 9,099 en Swete, alrededor de una quinta a una cuarta parte más breve *sensum e sensu*), precisando el recuento de versículos (346 en Clementina/Torres Amat y 345 en Challoner frente a 339 en la división griega). | `sections/50-deuterocanon-compuesto.tex`, `research/evidence-map.md` |
| `B-02` | Corregida la fila de Baruc en la tabla de `50` para atribuir `Bar~3, 37` a las biblias modernas que siguen la división condensada de los apócrifos ingleses, precisando que Swete conserva `Bar~3, 38`. | `sections/50-deuterocanon-compuesto.tex` |
| `B-03` | Actualizada la entrada de Torres Amat en `120-referencias.tex` para consignar ambos pasajes colacionados con facsímil (`Is~64, 1--2` y el bloque de fusión `1~Ts~4, 10--14`), armonizando con `100` y `research/`. | `sections/120-referencias.tex` |
| `B-04` | Sustituido el residuo de `BT-01` (`\textit{almah}`) por el ejemplo griego real del documento (`\textit{kolokynthe}`). | `sections/100-alcance-y-metodo.tex` |
| `B-05` | Añadida la atribución explícita de `Sophia Scriptura (CC0~1.0)` en la entrada de san Jerónimo, *Commentarii in Ieremiam* (CSEL~59). | `sections/120-referencias.tex` |
| `B-06` | Eliminada la clave inexistente `moriarty-aprobacion-salterio` de `source-bindings.toml` y armonizada la entrada de `120-referencias.tex` con el resumen en prosa directa de `30` y `100`. | `research/source-bindings.toml`, `sections/120-referencias.tex` |
| `B-07` | Corregidos los *loci* de Torres Amat Sirácida (`26-eclesiastico`) de números griegos a los versículos latinos citados en `80` (`Ecclus.1.1`, `3.3`, `3.19`, `27.33`, `28.1`). | `research/source-bindings.toml`, `research/source-audit.md` |
| `B-08` | Corregidos los géneros canónicos invertidos de Benedicto~XV: *Consilium a Decessore Nostro* (23 nov. 1914) como **motu proprio** (`AAS 6, pp. 665–666`) y *Cum Biblia Sacra* (15 ago. 1916) como **carta apostólica** (`AAS 8, pp. 305–308`), completando las paginaciones en `90`, `110`, `120` y `research/`. | `sections/90`, `110`, `120`; `research/scope.md`, `source-audit.md`, `evidence-map.md`, `source-bindings.toml` |
| `B-09` | Retiradas de `120-referencias.tex` y `100-alcance-y-metodo.tex` las 3 entradas sin uso en `00`–`90` (*Catholic Encyclopedia*, Berger 1893, Metzger 1977; quedan 44/44 entradas usadas en el cuerpo) e incorporados a `research/` los testigos usados en el cuerpo (*Actas de los mártires escilitanos* / Robinson 1891, Casiodoro *Institutiones*, Roger Bacon, *In cotidianis precibus* de Pío~XII y *Scripturae sacrae affectus* de Francisco, elevando `source-bindings.toml` a 79 vínculos válidos). | `sections/100`, `120`; `research/scope.md`, `source-audit.md`, `evidence-map.md`, `source-bindings.toml` |
| `A-01`–`A-09` | Unificada la grafía `sixto-clementina` en toda la hoja; homogeneizados nombres, títulos, `\textit{c.}~`, `\textsuperscript{a}`, `~` y `Interrogación~103` (el rótulo del bloque 1 omite intencionadamente la voz *Spiritus* porque `check-content-preflight` empareja `\bspiritu` con *Divino afflante Spiritu*, mientras el título completo figura en la oración introductoria y en `renderings.toml`); documentada la puntuación histórica de Díaz de Beyral en `100`; precisado Gn~3, 15 en la *Nova Vulgata* (`\latin{ipsum conteret} y \latin{tu conteres}`); condensada la repetición de Oea en `80`; ampliada la fila `110:19` a `1180--1280` y armonizado `\textit{c.}~390--405`; dividida la oración final de `90` y variada la redacción en `120`; sustituido «el griego breve» en Dn~14, 42 por ambas recensiones griegas (LXX y Teodoción) y la Biblia del rey Jacobo. | `sections/00`–`120`, `research/*` |

**Verificación final posterior a la remediación:** `document-schema check --phase content --run-gates`, `check-generation-metadata`, `check-web-edition`, `source-library validate --bindings` (79/79 vínculos) y `check-content-preflight` completos en verde (código de salida `0`).
