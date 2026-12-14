# Independent Cold Review: *Los siete sacramentos* & *Los siete sacramentos en síntesis* (`es-US`)

- **Review date:** `2026-12-13`
- **Reviewer role:** Independent blind-reader cold reviewer (zero authoring history)
- **Reviewed publications:**
  - Canonical treatise: `src/gemini/theology/es-us/sacraments/`
  - Mechanically derived companion: `src/gemini/theology/es-us/sacraments-at-a-glance/`
- **Governing contracts:** `guidance/editorial.md`, `guidance/theology/sacramental-reference.md`, `guidance/web-editions.md`, `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`, `src/sources/inventories/liturgical-terms-es-us-v1.toml`

---

## Verdict: `REPAIR REQUIRED`

This is a strong, doctrinally sound, tradition-inhabiting U.S. Hispanic Catholic (`es-US`) sacramental treatise and 10-page companion whose primary-source discipline (100% verified Torres Amat study-text Scripture and direct Latin/Greek renderings without English mediation) and print pagination (strict 1-page summaries in both PDFs, zero rights-only overflow pages) are notably solid.

However, **seven concrete blocking defects** require surgical repair before release: a 16-time English calque (`crismata`) in the 24-Church initiation table, three raw English TeX label keys (`[app:initiation-table]`, `[app:seven-sacrament-matrix]`) leaking into the generated web edition, a Spanish conjugation error (`Conférase`), an English/French loanword tagged as Latin (`\latin{azymes}`), a grammatically truncated Latin encyclical title (`Arcanum Divinae` × 5), unexplained opaque abbreviations in the standalone 10-page companion (`SC`, `LG`, `Omnium`, `Pont. Praecepta`, `De concordia`, `Mitis Iudex`), and the omission of *Referencias* from the print PDF Table of Contents. All seven are localized and fast to fix without disturbing the treatise's strong prose architecture.

---

## Blocking Findings

### B1. Non-existent Spanish verb / English calque `crismata` (16 occurrences)
- **File & lines:** `src/gemini/theology/es-us/sacraments/sections/14-churches-initiation.tex`, lines 25, 26, 29, 30, 31, 38, 40, 42, 43, 44, 45, 46, 47, 48, 50, 51 (imported into both `sacraments.pdf` p. 53, `sacraments-at-a-glance.pdf` p. 10, and `sacraments.md` lines 1261–1283).
- **Issue:** Repeats *«El presbítero crismata...»*, calquing English *chrismates* into a non-existent Spanish verb *\*crismatar*. In standard Spanish (DLE/RAE and Catholic liturgical usage), the verb is **crismar** (3.ª pers. sing. presente: **crisma**), or the nominal phrase **confiere la Crismación** (which lines 33 and 35 of the same table already use naturally).
- **Concrete fix:** Replace all 16 occurrences of `crismata` with `crisma` (e.g., *«El presbítero crisma con \latin{myron} patriarcal...»* and *«el presbítero bautiza, crisma con \latin{myron} patriarcal...»*), which corrects the Spanish while preserving exact single-page table fit.

### B2. Raw English TeX label keys leaking into the generated web edition (`[app:initiation-table]`, `[app:seven-sacrament-matrix]`)
- **Files & lines:**
  - `sections/10-initiation-introduction.tex`, line 45 (`El apéndice~\ref{app:initiation-table}` → web `sacraments.md` line 47: `El apéndice [app:initiation-table]`)
  - `sections/12-confirmation.tex`, line 120 (`en el apéndice~\ref{app:initiation-table}` → web `sacraments.md` line 299: `en el apéndice [app:initiation-table]`)
  - `sections/40-synthesis.tex`, line 18 (`El apéndice~\ref{app:seven-sacrament-matrix}` → web `sacraments.md` line 948: `El apéndice [app:seven-sacrament-matrix]`)
- **Issue:** Because `\churchesInitiationPageHook` and `\sacramentMatrixPageHook` set `\label{...}` via `\refstepcounter{section}` rather than a `\section{...}` heading, Pandoc renders the targets as bare `<span>` anchors and prints the literal English keys `[app:initiation-table]` and `[app:seven-sacrament-matrix]` into reader-facing Spanish web prose. `check-content-preflight --check section-references` did not catch this because that check scopes only to schema-2 proper studies. Violates `guidance/web-editions.md` (§ Componentized proper guides: avoid bracketed label keys; name sections in words).
- **Concrete fix:** Name the appendix in plain Spanish prose (as `sections/10-initiation-introduction.tex` line 28 already does cleanly for the matrix and lexicon), or guard `\ref` inside a single-line `\ifdefined\TriptychPrintEdition ... \else ... \fi` branch, e.g.:
  - `sections/10-initiation-introduction.tex:45`: *«El apéndice sobre la iniciación cristiana en las veinticuatro Iglesias católicas expone frente a frente esta disciplina.»*
  - `sections/12-confirmation.tex:120`: *«recogidos Iglesia por Iglesia en el apéndice sobre la iniciación cristiana en las veinticuatro Iglesias católicas.»*
  - `sections/40-synthesis.tex:18`: *«La matriz comparativa de los siete sacramentos, en los apéndices finales, reúne los siete lado a lado para su consulta comparativa.»*

### B3. Spanish verb conjugation error `Conférase`
- **File & line:** `src/gemini/theology/es-us/sacraments/sections/12-confirmation.tex`, line 124 (*«Conférase a un recién nacido envuelto en lino blanco...»*).
- **Issue:** *Conferir* has an obligatory `e → ie` stem change in the present subjunctive (`confiera`). The form `Conférase` is ungrammatical.
- **Concrete fix:** Replace `Conférase` with `Confiérase`.

### B4. English/French word `azymes` tagged as Latin (`\latin{azymes}`)
- **File & lines:** `src/gemini/theology/es-us/sacraments/sections/13-eucharist.tex`, lines 113 and 126 (*«pan ázimo (\latin{azymes})»*).
- **Issue:** *Azymes* is English/French, not Latin. In Ecclesiastical Latin (and Greek) the term is `\latin{azyma}` (neuter plural) or `\latin{panis azymus}` (matching `\latin{artos}` in the same sentence).
- **Concrete fix:** Replace `\latin{azymes}` with `\latin{azyma}` (or `\latin{panis azymus}`) on both lines.

### B5. Ungrammatically truncated Latin encyclical title `\emph{Arcanum Divinae}` (5 occurrences)
- **Files & lines:**
  - `src/gemini/theology/es-us/sacraments/sections/32-matrimony.tex`, lines 31, 130, 135
  - `src/gemini/theology/es-us/sacraments/summaries/matrimony.tex`, lines 20, 27
- **Issue:** *Arcanum Divinae* truncates *Arcanum Divinae Sapientiae* on a hanging genitive adjective without its governing noun. Standard short form is *Arcanum*; full form is *Arcanum Divinae Sapientiae*.
- **Concrete fix:** Use `\emph{Arcanum Divinae Sapientiae}` in `sections/32-matrimony.tex` (lines 31, 130, 135) and `\emph{Arcanum Divinae Sapientiae}` (or `\emph{Arcanum}` if space requires) in `summaries/matrimony.tex` (lines 20, 27), re-verifying 1-page fit on p. 9 of `sacraments-at-a-glance.pdf` and p. 60 of `sacraments.pdf`.

### B6. Unexplained opaque abbreviations and minor citation/formula defects in standalone `sacraments-at-a-glance`
- **Files & lines:**
  - `summaries/eucharist.tex`, line 27: `\emph{SC}~47--48` (`SC` never expanded anywhere in `sacraments-at-a-glance` or in `fragments/lexicon.tex` line 44).
  - `summaries/penance.tex`, line 20 (`\emph{LG}~11`) and `summaries/orders.tex`, lines 20 & 27 (`\emph{LG}~10`, `\emph{LG}~10, 21, 29`): `LG` is absent from the abbreviations key in `fragments/lexicon.tex` line 44.
  - `summaries/orders.tex`, lines 26–28: `\emph{Supp.}~34--40`, `\emph{Sacr. Ordinis}`, `\emph{Ord. Sac.}`, **`\emph{Omnium}`** (never expanded to *Omnium in Mentem* anywhere in the 10-page companion), and **`\emph{Pont. Praecepta}`** (never expanded to *Pontificia Praecepta de clero uxorato orientali* anywhere in the companion).
  - `summaries/matrimony.tex`, lines 20 & 28: **`\emph{De concordia}`** (never expanded to *De concordia inter Codices*) and **`\emph{Mitis Iudex}`** (never expanded to *Mitis Iudex Dominus Iesus*).
  - `summaries/baptism.tex`, line 12: writes `«Nosotros bautizamos»` omitting `te` (cf. `sections/11-baptism.tex` line 76 and CDF *Responsum* 2020: `«Nosotros te bautizamos»`).
  - `summaries/penance.tex`, line 12: writes `Trento~XIV, c.~9` using `c.` (which denotes CIC/CCEO canons in the adjacent row) instead of `can.~9` / `canon~9` (used on line 32 and across all other summaries).
- **Issue:** Violates `guidance/editorial.md` (expand every unfamiliar abbreviation inside each independent edition) and `guidance/theology/sacramental-reference.md` (§ Profile gate).
- **Concrete fix:**
  1. Either expand `\emph{SC}` and `\emph{LG}` in `fragments/lexicon.tex` line 44 (`\emph{SC} = \emph{Sacrosanctum Concilium}; \emph{LG} = \emph{Lumen Gentium};`) or spell out both titles in `summaries/eucharist.tex`, `summaries/penance.tex`, and `summaries/orders.tex` (as `anointing.tex` and `matrimony.tex` already do).
  2. In `summaries/orders.tex` lines 26–28, expand `\emph{Supp.}` → `\emph{Supplementum}`, `\emph{Sacr. Ordinis}` → `\emph{Sacramentum Ordinis}`, `\emph{Ord. Sac.}` → `\emph{Ordinatio Sacerdotalis}`, `\emph{Omnium}` → `\emph{Omnium in Mentem}`, and `\emph{Pont. Praecepta}` → `\emph{Pontificia Praecepta}` (or add *Pontificia Praecepta* / *Omnium in Mentem* clearly, keeping 1-page fit).
  3. In `summaries/matrimony.tex` lines 20 & 28, expand `\emph{De concordia}` → `\emph{De concordia inter Codices}` and `\emph{Mitis Iudex}` → `\emph{Mitis Iudex Dominus Iesus}` (confirming 1-page fit).
  4. In `summaries/baptism.tex` line 12, restore `«Nosotros te bautizamos»`; in `summaries/penance.tex` line 12, change `Trento~XIV, c.~9` to `Trento~XIV, can.~9`.

### B7. *Referencias* missing from the print PDF Table of Contents
- **File & line:** `src/gemini/theology/es-us/sacraments/sections/90-references.tex`, line 1 (`\section*{Referencias}`).
- **Issue:** Because `\section*{Referencias}` is starred without an explicit TOC entry, pages 43–45 (*Referencias*) do not appear in the print PDF's *Índice* (`sacraments.pdf` p. ii jumps directly from section 11.3 on p. 42 to Appendix A on p. 46), even though `## Referencias` is linked in the web edition's `[TOC]`.
- **Concrete fix:** Add `\phantomsection\addcontentsline{toc}{section}{Referencias}` directly beneath `\section*{Referencias}` (verifying that `tools/check-content-preflight --check references-used` continues to pass).

---

## Polish / Non-Blocking Suggestions

1. **Missing `\par` before closing brace in three small-font landscape footnotes (inflated ~12pt line spacing on 5.4–6.35pt text):**
   - `fragments/full-matrix.tex` lines 58–59, `fragments/lexicon.tex` lines 43–44, and `sections/14-churches-initiation.tex` lines 57–58 all close `{\fontsize{...}{...}\selectfont\noindent ...}` without `\par` inside the group. Visual inspection of `sacraments-at-a-glance.pdf` pp. 1, 2, and 10 confirms that TeX applies the outer paragraph `\baselineskip`, creating visibly double-spaced footnote lines. Adding `\par` before `}` fixes the leading cleanly and adds vertical margin above the colophon on p. 10.
2. **Eastern Matrimony crowning generalization (`fragments/full-matrix.tex` line 52; `summaries/matrimony.tex` line 13):**
   - Both cells state that the East confers *la Coronación* without qualification. While crowning belongs to Byzantine, Coptic, Ethiopian, West Syriac, Maronite, and Armenian rites, East Syriac (Chaldean and Syro-Malabar) rites do not crown the spouses (`sections/32-matrimony.tex` line 104 already gets this right: *«en la tradición bizantina y ritos hermanos esta bendición culmina en la solemne Coronación»*). Aligning both cells to *«bendición sagrada (en muchos ritos, Coronación)»* removes the over-generalization.
3. **Canonical nuances (non-erroneous, worth tightening):**
   - `sections/32-matrimony.tex` lines 90, 104, 111 & `summaries/matrimony.tex` line 13: `CIC c. 1108 §3` (*De concordia inter Codices*, 2016) requires a priest whenever an Eastern party marries, *sive catholicam sive acatholicam* (Eastern Catholic or Eastern non-Catholic/Orthodox), not only Eastern Catholics.
   - `sections/22-anointing.tex` line 76: `CIC c. 1003 §2` permits another priest to administer Anointing licitly *por causa razonable* (`ex rationabili causa`) with the reasonably presumed consent of the priest entrusted with the care of souls (broader than *en caso de necesidad* and *del párroco* alone).
   - `sections/31-orders.tex` line 91: `CCEO c. 180 3°` strictly requires episcopal candidates not to be bound by a marriage bond (`matrimonii vinculo non ligatus`, encompassing unmarried celibates and widowers).
   - `sections/31-orders.tex` line 89: Grouping the Ethiopian and Eritrean Catholic Churches unconditionally with Coptic, Syro-Malabar, and Syro-Malankar mandatory priestly celibacy flattens Ge'ez-rite pastoral nuance (where celibacy became predominant via historical discipline/Latinization rather than universal immemorial prohibition).
4. **Uniform TeX dash markup (`sections/13-eucharist.tex` line 113):**
   - Line 113 uses raw Unicode `—como la armenia y la maronita, según sus libros litúrgicos—` where every other chapter uses TeX `---...---`. Standardize to `---...---`.
5. **Minor citation/numbering consistency:**
   - `sections/13-eucharist.tex` line 133 (`Jn~6, 57`) and `summaries/eucharist.tex` lines 19 (`Jn~6, 55`) & 24 (`Jn~6, 48--59`): add the Greek verse equivalents `[gr.~6, 56]`, `[gr.~6, 54]`, and `(gr.~6, 48--58)` for 100% uniformity with lines 17, 19, 23, and 137 of `13-eucharist.tex`.
   - `sections/32-matrimony.tex` line 39: `san Beda (\emph{In Marci evangelium}~10)` → `san Beda (\emph{In Marci evangelium expositio}, sobre Mc~10, 2--12)` to match `22-anointing.tex` line 34 and `90-references.tex` line 25.
   - `summaries/matrimony.tex` line 25: `Crisóstomo (\emph{Ef.}~XX)` → `(\emph{Ef.}~20)` (Arabic numerals are used everywhere else for Chrysostom's homilies).
6. **Tighter rendering of `pravitas` in `agustin-de-genesi-9-7-12` (`sections/32-matrimony.tex` line 73):**
   - `incontinentiae regitur pravitas` is rendered *«se gobierna la fragilidad de la incontinencia»*; *«el desorden de la incontinencia»* matches Latin `pravitas` more closely without softening Augustine.
7. **Internal audit note mismatch in `research/source-audit.md` line 21:**
   - `source-audit.md` line 21 states that `beda-in-marcum-2-6` retains `pontificali benedictione` as *«bendición pontificia»*, whereas `sections/22-anointing.tex` line 35 sensibly renders it *«bendición episcopal»* (avoiding the modern Spanish false friend *pontificia* = papal). Update `source-audit.md` line 21 to match the actual translation.
8. **Scope-appendix AI-assistance phrasing (`sections/91-scope-terms-qualifications.tex` line 28):**
   - Line 28 prints *«Esta obra es una ayuda de estudio teológico elaborada con asistencia de inteligencia artificial.»* While this mirrors the English counterpart (`src/gemini/theology/sacraments/sections/91-scope-terms-qualifications.tex:28`), `guidance/editorial.md` (§ Use the reader's words, lines 403–408) instructs against printing strings such as *"Prepared with AI assistance"* even in scope appendices. Flagging for house-policy alignment across languages.
9. **Minor visual proximity in `summaries/matrimony.tex` line 20:**
   - On p. 9 of `sacraments-at-a-glance.pdf` and p. 60 of `sacraments.pdf`, `Armonía Oriente–Occidente (De concordia).` sits close to `La virginidad es superior` in the adjacent column; adjusting wording when fixing B6 will also tidy this spacing.

---

## Verification Summary

### 1. Native U.S. Hispanic Catholic Spanish (`es-US`) & Four Editorial Cold-Review Axes
- **Authentic Catholic voice & register:** Read all 14 files in `sections/*.tex`, both `fragments/*.tex`, all 7 `summaries/*.tex`, `publication.toml`, `format.tex`, `summary-preamble.tex`, and `sacraments-at-a-glance/main.tex`. The prose is clear, grave, liturgical, and tradition-inhabiting from start to finish.
- **Zero `vosotros` leakage:** Automated scan and manual read confirmed **0** `vosotros` pronouns, possessives, clitics, verb endings, or imperatives in the treatise's own Spanish; `vosotros` appears strictly inside verbatim 1883–1884 Torres Amat quotations (`spanishwitness` and `«...»`).
- **Four mandatory `editorial.md` axes:**
  1. *AI-jargon / pipeline leakage:* Clean throughout the body and *References*; only the single scope-appendix line noted in Polish #8 (*elaborada con asistencia de inteligencia artificial*) and the raw TeX web label keys in B2 require attention.
  2. *Secular-audience apologetics / hedging:* None detected; doctrines, patristic typologies, and canonical norms are confessed directly from within the faith.
  3. *Authentic Catholic voice & `es-US` naturalness:* Consistently strong except for the 16 occurrences of `crismata` (B1), `Conférase` (B3), `\latin{azymes}` (B4), and `Arcanum Divinae` (B5).
  4. *Pedagogy, read-aloud cadence, typography:* Concrete-before-taxonomy progression (opening every section in Scripture and liturgy before scholastic synthesis), clean guillemets `«...»`, proper Spanish comma Scripture citations (`Is 11, 1-3`; `Jn 6, 51-52. 54-57`), dual psalm numbering (`Salmo 109 (110), 4`, `Salmo 40 (41), 5`, `Sal 50 [51], 3-4`) with Vulgate numbering explicitly declared, and natural read-aloud sentence rhythm.

### 2. Doctrinal, Liturgical, Canonical & 24-Church Accuracy
- **Seven-sacrament completeness:** Every chapter, the master matrix, and every 1-page summary accurately states matter/quasi-matter, form, subject, minister (ordinary & extraordinary, intention, jurisdiction where applicable), *res et sacramentum*, *res tantum*, exact ontological change (consistently guarding the boundary between Eucharistic transubstantiation, consecratory words, and unaltered accidents), and primary, intrinsic secondary, contingent, and ultimate ends.
- **Canon law (1983 CIC & 1990 CCEO + post-1983 reforms):** Independently checked cited canons across both Codes, including *Omnium in Mentem* (2009: CIC cc. 1008–1009 §3, 1086 §1, 1117, 1124), *Mitis Iudex Dominus Iesus* / *Mitis et misericors Iesus* (2015), *De concordia inter Codices* (2016: CIC cc. 1108 §3, 1127 §1), *Spiritus Domini* / *Antiquum ministerium* (2021: CIC c. 230 §1), *Pascite gregem Dei* (2021: revised Book VI penal canons **c. 1386 §1** [seal of confession] and **c. 1387** [episcopal consecration without pontifical mandate]), and CCEO cc. 27–28, 55, 151–155, 174, 180, 373–375, 394, 675–866 (including c. 713 §2 Eucharistic fast by particular law, c. 804 sacred orders impediment, c. 862 non-consummated dissolution, cc. 863–866 separation).
- **24 Catholic Churches *sui iuris* (`sections/14-churches-initiation.tex`):** Verified against `scheda-informativa-chiese-cattoliche-orientali-2010` and `multum-fructum` (AAS 107, 2015, p. 246). Complete and arithmetically exact:
  - By tradition: `1 Latina + 3 Alejandrinas + 3 Antioquenas + 1 Armenia + 2 Caldeas + 14 Bizantinas = 24`.
  - By juridical rank: `1 Latina + 6 Patriarcales + 4 Arzobispales mayores + 5 Metropolitanas sui iuris + 8 Otras Iglesias sui iuris = 24`, reflecting post-2015 Eritrea & Hungary elevations and post-2018/2023 eparchial/administrative updates (Strumica-Skopie, Ruski Krstur, Sofia, Belarus Apostolic Administration).

### 3. Rights, Quotations & Primary-Source Spot-Checks
- **`research/renderings.toml` & `research/source-bindings.toml`:** Exact 38-for-38 1:1 bijection between `spanishwitness` blocks in `sections/*.tex` and `renderings.toml`. `tools/check-content-preflight` passed all 17 checks on `theology/es-us/sacraments` (119 bindings verified and fingerprinted; 54 restricted sources, 0 reproduced; 39/39 references used; 38/38 quotations resolved with zero English mediation). On `theology/es-us/sacraments-at-a-glance`, all 34 inherited bindings and Spanish screens passed (with expected `references-used`/`unquoted-not-quoted` non-applicability because the prose-free companion carries no *Referencias* section).
- **Direct file-level verification against `src/sources/works/`:**
  - **Torres Amat `scripture-study-text` (all 21 block quotes + 19 inline quotes checked against TSV payloads):** 100% character-for-character verbatim to the 1883–1884 Montaner y Simón text (preserving 1884 orthography, with `\ldots\` marking omitted verses in 6 multi-verse spans). Explicit study-text notice appears in the opening footnote (`10-initiation-introduction.tex:4`), in every `spanishwitness` header, in `90-references.tex:6`, and in `91-scope-terms-qualifications.tex:16`.
  - **Latin & Greek `own-rendering` block quotes (all 17 checked directly against their underlying Latin/Greek files in `src/sources/works/`):**
    - Verified Latin originals: Ambrose *De mysteriis* IV, 20; VII, 42; IX, 50. 52. 54 (`de-mysteriis.txt`); Augustine *De civitate Dei* X, 6 (`CSEL40_1.xml` lines 20155–20159) and XIV, 21 (`CSEL40_2.xml`), *De Genesi ad litteram* IX, 7, 12 (`de-genesi-ad-litteram.txt`); Lateran IV *Firmiter credimus* (`firmiter-historical-latin`); Aquinas *ST* III, q. 84, a. 6 corpus (`sth4084-text`); Trent Sess. XIV cap. 3 & Sess. XXIV can. 10 (`passages/`); Bede *In Marci evangelium expositio* II, 6 (`latin-text-b8197766`); Leo XIII *Apostolicae curae* (both quotes) & *Arcanum Divinae Sapientiae* (`vatican-la`).
    - Verified Greek originals: John Chrysostom *In Matthaeum* Hom. 82, 5 (Field Greek), *In 1 Cor.* Hom. 24, 2 (PG 61 Greek), and *In Ephesios* Hom. 20 (PG 62 Greek).
    - Every single rendering is directly translated from its Latin or Greek original with zero English mediation and explicitly labeled *traducción propia del latín* / *traducción propia del griego*.
- **Rights boundary compliance:** Zero copyrighted modern Spanish *Misal Romano* (2018), *Leccionario* (CEM), *Ritual*, or *CEC* verbatim bulk reproduction (essential liturgical formulas appear solely in their official Latin `editio typica` wording with indirect Spanish exposition). Zero newly composed vocal prayers.

### 4. Web-Edition & Compiled Print PDF Inspection
- **Web edition (`tools/web-edition` regenerated to scratch dir):** Matches the existing build byte-for-byte (save revision timestamp). Clean Pandoc output with **0** raw TeX backslashes, **0** stray English UI/table headers, properly paired `<!-- triptych:wide -->` markers around all three landscape appendices, properly localized Spanish summary headers, Spanish revision line, and Spanish CC BY 4.0 rights colophon. Only defect found: the 3 raw label keys in B2 (`[app:initiation-table]` × 2, `[app:seven-sacrament-matrix]` × 1).
- **Compiled PDFs (`pdfinfo`, `pdftotext`, TeX `.log`, and PNG visual inspection):**
  - `sacraments.pdf`: **60 pages** (Letter), 0 errors, 0 overfull hboxes (1 benign underfull hbox on p. 60). Strict 1-page boundaries verified for all 7 summaries (Appendices D–J = pp. 54–60), with the final Matrimony summary, revision timestamp, and rights colophon fitting cleanly on p. 60 without a spill page. Missing *Referencias* entry in TOC (B7).
  - `sacraments-at-a-glance.pdf`: **10 pages** (landscape pp. 1, 2, 10; portrait pp. 3–9), 0 errors, 0 overfull/underfull warnings. Strict 1-page boundaries verified for all 7 summaries (pp. 3–9), with inherited revision timestamp and rights colophon fitting cleanly on p. 10 without a spill page. Visual inspection of pp. 1, 2, 3, 9, 10 confirmed high legibility and surfaced Polish #1 (missing `\par` on the three small-font landscape footnotes) and Polish #9; English hyphenation patterns remain a known shared limitation documented in `src/common/language-es-us.tex`.
- **Schema & metadata gates:** `tools/document-schema check`, `tools/check-web-edition`, and `tools/check-generation-metadata` all exited `0` for both leaves.

---

## 2026-12-13 Remediation Record

All seven blocking findings (B1–B7) and all nine polish items (P1–P9) were remediated and re-verified on `2026-12-13`:

- **B1 (`crismata` → `crisma`):** Replaced all 16 occurrences of `crismata` with standard Spanish `crisma` in `sections/14-churches-initiation.tex`.
- **B2 (raw web label leaks):** Replaced `\ref{app:initiation-table}` (`sections/10-initiation-introduction.tex:45`, `sections/12-confirmation.tex:120`) and `\ref{app:seven-sacrament-matrix}` (`sections/40-synthesis.tex:18`) with plain Spanish appendix names; confirmed `0` `[app:...]` strings in regenerated `sacraments.md`.
- **B3 (`Conférase` → `Confiérase`):** Corrected stem-changing subjunctive in `sections/12-confirmation.tex:124`.
- **B4 (`\latin{azymes}` → `\latin{azyma}`):** Replaced both occurrences in `sections/13-eucharist.tex:113, 126`.
- **B5 (`Arcanum Divinae`):** Expanded to `\emph{Arcanum Divinae Sapientiae}` in `sections/32-matrimony.tex:31, 130, 135` and `summaries/matrimony.tex:27`, and standard short form `\emph{Arcanum}` in `summaries/matrimony.tex:20`.
- **B6 (companion abbreviations, formula, canon label):** Added `\emph{SC}` (*Sacrosanctum Concilium*) and `\emph{LG}` (*Lumen Gentium*) to the abbreviations key in `fragments/lexicon.tex:44`; expanded `De sacerdotio`, `Supplementum`, `Sacramentum Ordinis`, `Ordinatio Sacerdotalis`, `Omnium in Mentem`, and `Pontificia Praecepta (2014)` in `summaries/orders.tex:25–28`; expanded `Mitis Iudex Dominus Iesus` and `De concordia inter Codices` in `summaries/matrimony.tex:20, 28`; restored `«Nosotros te bautizamos»` in `summaries/baptism.tex:12`; changed `Trento~XIV, c.~9` to `Trento~XIV, can.~9` in `summaries/penance.tex:12`.
- **B7 (*Referencias* in print TOC):** Added `\phantomsection\addcontentsline{toc}{section}{Referencias}` beneath `\section*{Referencias}` in `sections/90-references.tex`; verified *Referencias* appears in `sacraments.pdf` TOC and `tools/web-edition` strips both commands cleanly with zero stray TeX.
- **P1–P9 (polish):** Added `\par` before `}` on all three landscape footnotes (`fragments/full-matrix.tex`, `fragments/lexicon.tex`, `sections/14-churches-initiation.tex`); aligned Eastern Matrimony phrasing across `full-matrix.tex` and `summaries/matrimony.tex` (*bendición sagrada*, con Coronación en muchos ritos); tightened the four canonical nuances (`CIC c. 1108 §3` *católica o acatólica* in `32-matrimony.tex` and `summaries/matrimony.tex`; `CIC c. 1003 §2` *por causa razonable* and priest with care of souls in `22-anointing.tex:76`; `CCEO c. 180, 3°` *no ligados por vínculo matrimonial —célibes o viudos—* in `31-orders.tex:91`; Ge'ez celibacy nuance in `31-orders.tex:89`); standardized `---...---` in `13-eucharist.tex:113`; added Greek verse markers to `13-eucharist.tex:133` and `summaries/eucharist.tex:19, 24`, tightened Bede in `32-matrimony.tex:39`, and changed `Ef. XX` → `Ef. 20` in `summaries/matrimony.tex:25`; tightened `pravitas` to `el desorden de la incontinencia` in `32-matrimony.tex:73`; aligned `research/source-audit.md:21` to `«bendición episcopal»`; revised `sections/91-scope-terms-qualifications.tex:28` per `guidance/editorial.md:403–408`; tidied column spacing and 1-page fit on `summaries/matrimony.tex`.
