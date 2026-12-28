# Independent Blind Native `es-US` Cold Review & Remediation Record

- **Target leaf:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/13-second-after-epiphany/`
- **Occasion:** Segundo Domingo después de Epifanía (*Dominica II post Epiphaniam*, II clase; domingo 17 de enero de 2027, *Missale Romanum* de 1962, pp. 43–45, nn. 296–305)
- **Review & remediation date:** 2026-12-28
- **Reviewer stance:** Independent blind native U.S. Hispanic Catholic (`es-US`) cold reviewer; read-only against the tracked repository. Neither sibling providers (`src/gpt/`, `src/claude/`), nor `postconciliar/`, nor Gemini's English `.tex` prose were read.
- **Initial Blind Verdict:** `REVISE_AND_RECHECK` (**6 Blocking** `B1`–`B6`, **4 Advisory** `A1`–`A4`).
- **Post-Remediation Status:** **ALL `B1`–`B6` and `A1`–`A4` RESOLVED AND RE-VERIFIED (`exit 0` across all gates and all three editions).**

---

## 1. Itemized Remediation Ledger

### Blocking Findings (`B1`–`B6`)

| ID | Cold-Review Finding | Remediation Applied & Primary Verification |
|---|---|---|
| **`B1`** | `tools/tpt check-content-preflight --check citation-format` failed (`exit 1`) on `synthesis` (11 errors) and `homily` (1 error) because neither satisfied `NUMBERING_STATED` in `scripts/_spanish_screens.py` (`13-concise-themes.tex:7` wrote `sigue la Vulgata`; `21-homily-note.tex:7` used brackets `[107]`). | Rewrote psalm-numbering declaration to exact screen-compliant phrasing (`La numeración de los salmos es la de la Vulgata (con la hebrea entre paréntesis...)`) in `sections/13-concise-themes.tex` and `sections/21-homily-note.tex`, and harmonized dual psalm citations across `12`, `13`, `14`, `15`, and `21`. Re-ran `tools/check-content-preflight` independently on `--edition research`, `--edition synthesis`, and `--edition homily` — **all three exited `0`**. |
| **`B2`** | St. Gregory of Nyssa *In Inscriptiones Psalmorum* was cited as Book I, cap. 9 (`1.9`, `passages/1-9.toml`) when all four quoted sentences appear verbatim in **Book I, cap. 5 (`1.5`, PG 44, cols. 449–452, `passages/1-5.toml`)**. | Corrected every locus to `libro I, cap. 5` (`I, 5` / `1.5`, PG 44, cols. 449–452) and rebound `source-bindings.toml`, `source-dispositions.toml` (`passage.gregory-of-nyssa.in-inscriptiones-psalmorum.2026-sophia-scriptura-pg44-greek.1-5`), `renderings.toml`, `research/scope.md`, `research/interpretations.md`, and `sections/{07,10,14,15}`. |
| **`B3`** | Unofficial English web transcription proxy (`osullivan-ecatholic2000`) and English URL printed for St. Robert Bellarmine even though checked public-domain **1874 Paris Vivès Latin originals** for Ps 65, Ps 106, and Ps 148 already exist in `src/sources/`. | Removed `osullivan-ecatholic2000` and `ecatholic2000.com` completely; bound both 1874 Paris Vivès Latin artifacts (`vol-1-checked-psalms-9d4c0839` for Ps 65; `vol-2-checked-psalms-b61ccb30` for Ps 106 & Ps 148) in `source-bindings.toml` (53 bindings) and `source-dispositions.toml` (`admitted`), verified all Bellarmine expositions against the Latin originals, added direct Latin rendering in `renderings.toml` (36 renderings), and updated `09-scope.tex`, `10-references.tex`, `15-concise-apparatus.tex`, and `research/scope.md`. |
| **`B4`** | `02-appointed-text.tex:31` and `propers/verified.md:23` claimed the three orations appear in full («texto íntegro» / «figuran íntegras») in the 8th-century Gelasian Appendix (Wilson 1894, p. 321), which prints **only incipits**. | Corrected `02-appointed-text.tex`, `propers/verified.md`, `10-references.tex`, `13-concise-themes.tex`, `15-concise-apparatus.tex`, and `research/scope.md` to state accurately that the three orations appear **in full** in the *Hadrianum* Supplement (Wilson 1915, p. 164, fol. 160r) and **by incipit** in the 8th-century Gelasian Appendix (Wilson 1894, p. 321; Gerbert, p. 19). |
| **`B5`** | `research/scope.md` contradicted `source-dispositions.toml` on `Agustín PL 36`, `PL 37`, and `Hilario Sabbatismus ES` and cited unbound `NPNF I.8`; `source-dispositions.toml` had a raw JSON dump in `src-18`'s `locus` and bare `"2"` in `src-36`; `15-concise-apparatus.tex:8` listed `PL 37` under block quotes; stale PNG `syn-10.png` showed pre-edit `láminas colacionadas`. | Reconciled `research/scope.md` 1:1 with `source-bindings.toml` and `source-dispositions.toml` (marking Agustín `PL 36`/`PL 37` and Hilario Sabbatismus ES `admitted`; removing phantom `NPNF I.8`); cleaned all `locus` strings in `source-dispositions.toml`; updated `15-concise-apparatus.tex` (`PL 36` block quote vs. `PL 37` indirect prose); rebuilt all three PDFs and visually inspected fresh PNGs (`syn-04.png`, `syn-10.png`, `syn-11.png`, `hom-3.png`) confirming `testimonios colacionados` and zero stale artifacts. |
| **`B6`** | Residual banned phrases/audit labels (`\textbf{Testigos principales}` in `14:83`, `recorte lleno de intención sacramental` in `03:81`, `luminosa` and `entrelazan` in `05:37,39`, `en un solo movimiento` in `14:77`), missing obligatory indirect-object clitic `les` in `20-homily.tex:11` (`Dios no pide a ustedes`), and Latin capitalization slip `divinis vegetati Sacramentis` (`14:33`). | Applied every plain Spanish rewrite (`\textbf{Autores principales}`, factual Communion description, `exposición ordenada y clara`, `ordena tres razones`, `reúnen...`, **`Dios no les pide`**, lowercase `divinis vegetati sacramentis`). Verified 0 remaining residuals across `sections/`. |

### Advisory Findings (`A1`–`A4`)

| ID | Advisory Item | Action Taken |
|---|---|---|
| **`A1`** | Balance concise study page 4 (`13-concise-themes.tex`, ~45% full). | Expanded `13-concise-themes.tex` with substantive liturgical exposition on the Introit/Offertory *omnis* → *universa* shift, *Hadrianum* Christmas-to-Epiphany Secret lineage, and *divinis vegetati sacramentis*. Visually confirmed on fresh `syn-04.png` (~70% balanced fill, keeping `synthesis.pdf` strictly at 11 pages with zero spill). |
| **`A2`** | Preachability polish in `20-homily.tex` (`el Gradual del Salmo ciento seis`, `luminoso`, `trabajo cansado`, external `un hogar hispano`). | Applied all four pulpit improvements while preserving natural spoken flow at **1,527 spoken words** (~10 min) across pp. 1–2 of `homily.pdf`. |
| **`A3`** | Terminological & apparatus polish (`unidades marginales` → `números marginales`, Introit `Gloria Patri` brackets, spell out `(cond.)`/`exps.`, add `, dominio público` to St. Athanasius PG 27). | Standardized `números marginales` across reader files, aligned bracketed expansions and unabbreviated terms, and added `, dominio público` to St. Athanasius `PG 27` across `09`, `10`, and `15`. |
| **`A4`** | Latin `i`/`j` orthography split between 10 propers (`propers.yaml`) and Trinity Preface (Mame 1922). | Preserved exact witness orthography and verified consistent scope transparency. |

---

## 2. Final Post-Remediation Gate Verification (`2026-12-28`, Locked `Markdown==3.11.4`)

All verification gates were executed on untouched final bytes with exit code `0`:

1. `tools/document-types refresh --leaf gemini/liturgy/roman-rite/1962/es-us/propers/temporal/13-second-after-epiphany` → **exit `0`** (`current`)
2. `tools/source-library validate --bindings .../research/source-bindings.toml` → **exit `0`** (`bindings=53`)
3. `python3 scripts/_proper_study.py source-dispositions --mode source --provider gemini --document ...` → **exit `0`** (`53` dispositions)
4. `tools/document-schema check --provider gemini --document ... --phase content --run-gates` → **exit `0`** (`1 documents, 3 outputs: 0 content schema errors`)
5. `tools/check-content-preflight --provider gemini --document ...` across **all three editions**:
   - `--edition research` → **exit `0`** (`36` Spanish block quotations / `36` renderings, `16/16` references, `citation-format` PASS, `spanish-verb-forms` PASS)
   - `--edition synthesis` → **exit `0`** (`8` Spanish block quotations / `36` renderings, `6/6` references, `citation-format` PASS, `spanish-verb-forms` PASS)
   - `--edition homily` → **exit `0`** (`5/5` references, `citation-format` PASS, `spanish-verb-forms` PASS)
6. `tools/tpt check-proper-components --provider gemini --document ... --edition research|synthesis|homily` → **all 3 exit `0`** (`Proper component manifests valid: 1.`)
7. `tools/print-document build` for `research` (**44 pp.**), `synthesis` (**11 pp.**), and `homily` (**3 pp.**) → **all 3 exit `0`** (zero LaTeX errors, zero colophon/orphan spill pages confirmed via fresh PNG inspection)
8. Canonical pinned-venv `tools/web-edition` (`Markdown==3.11.4`, `deflate==0.9.0`) on all 3 editions → **all 3 exit `0`**:
   - `13-second-after-epiphany.md`: **24,992** rendered words, SHA-256 `4718cfb0160efb66c3a6f45a33fad2f7e5f8b3cde0435c1670e95081afb376ed`, 0 bad tokens
   - `13-second-after-epiphany-synthesis.md`: **6,135** rendered words, SHA-256 `8266a5ce313c87295823c650f0749485619bf3ec56f1c3d01895107f0af67491`, 0 bad tokens
   - `13-second-after-epiphany-homily.md`: **2,108** rendered words, SHA-256 `4cd041e1c59b826afefc4fc3612ee24571973f0716370396a1122e01366b1885`, 0 bad tokens
9. `tools/check-web-edition` & `tools/check-generation-metadata` → **exit `0`** / **exit `0`**.
