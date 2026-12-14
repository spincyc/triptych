# Independent Cold Review: Postconciliar Advent Seasonal Handbook (`es-US`)

- **Document**: `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/seasons/advent` (`gemini`)
- **Title**: *En vela ante el Señor que viene: Manual de Adviento en el rito romano posconciliar*
- **Review date**: `2026-12-13`
- **Reviewer**: Independent Cold Reviewer (no authoring history on this leaf)
- **Verdict**: **`REPAIR REQUIRED`**

---

## Executive Assessment

This handbook is substantively strong, pastoral, and well-researched. Its U.S. Hispanic Catholic Spanish (`es-US`) reads naturally and reverently, maintains consistent *ustedes* address with zero *vosotros* leakage outside verbatim Torres Amat study blocks, respects all Spanish liturgical copyright boundaries (zero lines reproduced from the *Misal Romano* © 2014 USCCB–CEM / © 2017 USCCB, the Mexican *Leccionario*, or the *Liturgia de las Horas*; zero newly composed vocal prayers), and verifies cleanly across every mechanical preflight screen (`check-content-preflight`, `check-web-edition`, `check-generation-metadata`, `document-schema`). Every Sunday and weekday Lectionary reading across Cycles A, B, and C, the 17–24 December privileged ferias, all four Christmas Masses, all 18 Torres Amat study quotations, all Appendix B pre-1923 Latin liturgical witnesses, and all seven Advent calendar configurations verified accurately against primary repository sources.

However, independent line-by-line review against primary sources and editorial standards uncovered **eight blocking defects** that must be repaired before release: (1) a doctrinally erroneous Latin mistranslation of *Alma Redemptoris Mater* («Madre redentora del Salvador»), (2) a doubly false canonical claim about Hawaii and the Immaculate Conception, (3) an incorrect and self-contradictory confirmation date for the U.S. *Misal Romano* (`marzo de 2018` vs `1 de julio de 2016`), (4) a false and self-contradictory statement on Spanish *Leccionario* psalm numbering, (5) two Old Testament versification errors in Chapters 6–7, (6) three Spanish lexical/theological/logical slips (`abriendo una vela`, `estructura ... trinitaria`, `una de dos rutas` before three items), (7) an unused reference (*Spe salvi*) plus several body–Appendix A–*Referencias* mismatches, and (8) an unharmonized authoring seam between Chapters 1–8 and Chapters 9–10 / Appendices A–D that produces 16 PDF font warnings (`T1/lmr/m/scit`) and splits divine-pronoun capitalization, citation labels, and dash/macro conventions across the volume.

---

## Blocking Findings

### B-1. Mistranslation and doctrinally erroneous gloss of *Alma Redemptoris Mater*
- **Location**: `sections/04-misa-horas-e-iglesia-domestica.tex`, line 13
- **Issue**: Renders `\latin{Alma Redemptoris Mater}` as `(«Madre redentora del Salvador»)`. Latin *alma* (*almus, -a, -um*) means «nutricia», «bondadosa», «excelsa», or «santa», not «redentora», and *Redemptoris* means «del Redentor». Writing «Madre redentora del Salvador» mistranslates the Latin and makes a theologically erroneous assertion ("Mother who redeems the Savior").
- **Concrete fix**: Replace `(«Madre redentora del Salvador»)` with `(«Santa Madre del Redentor»)` or `(«Bondadosa Madre del Redentor»)`.

### B-2. Doubly false canonical statement on Hawaii and the Immaculate Conception
- **Location**: `sections/05-ley-disciplina-y-calendario-de-estados-unidos.tex`, line 29
- **Issue**: States that 8 December is a holy day of obligation in the United States `(salvo dispensa particular en las diócesis de la provincia de Hawái)`. Direct check against the USCCB Liturgical Calendar (`src/sources/works/united-states-conference-of-catholic-bishops/liturgical-calendar-dioceses-united-states/editions/2026/passages/christmas-handbook-pc-collation-miscellaneous-note-4.toml`, Miscellaneous Note 4) shows this is wrong on two counts:
  1. Hawaii is not an ecclesiastical province with multiple dioceses; it is a single diocese (**Diocese of Honolulu**, suffragan of the Ecclesiastical Province of San Francisco).
  2. By decree of the Bishop of Honolulu dated 23 March 1992 (implementing a 26 May 1990 CDWDS indult and NCCB *nihil obstat*), **Christmas and the Immaculate Conception (8 December)** are designated as the *only two* holy days of obligation in the State of Hawaii. Thus 8 December **is** obligatory in Hawaii rather than dispensed there.
- **Concrete fix**: Delete `(salvo dispensa particular en las diócesis de la provincia de Hawái)`. Either state cleanly that 8 December is obligatory across all U.S. dioceses (including the Diocese of Honolulu, which keeps only Christmas and the Immaculate Conception as holy days of obligation), reserving only particular dispensations granted by a diocesan bishop (as `95-acerca-de-este-libro.tex`, line 60 already states).

### B-3. Incorrect and self-contradictory confirmation date for the U.S. *Misal Romano, tercera edición*
- **Locations**:
  - `sections/95-acerca-de-este-libro.tex`, line 9
  - `sections/99-referencias.tex`, line 13
  - `research/scope.md`, line 11
- **Issue**: All three lines state that the Congregation for Divine Worship and the Discipline of the Sacraments confirmed the U.S. *Misal Romano, tercera edición* (`Prot. n. 170/14`) in **«marzo de 2018»**. This directly contradicts `sections/03-historia-hasta-la-tercera-edicion.tex`, line 49, and the repository's verified rights and designator records (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`, lines 63–65, 133; `src/sources/inventories/missal-designators-v1.toml`, line 244), which establish that CDWDS confirmation `Prot. n. 170/14` was granted on **1 July 2016** (*1 de julio de 2016*), with permitted use from Pentecost 2018 and mandatory use from 2 December 2018.
- **Concrete fix**: Replace `marzo de 2018` with **`1 de julio de 2016`** in `sections/95-acerca-de-este-libro.tex:9`, `sections/99-referencias.tex:13`, and `research/scope.md:11`.

### B-4. Factually incorrect and self-contradictory description of *Leccionario* psalm numbering
- **Location**: `sections/95-acerca-de-este-libro.tex`, line 27
- **Issue**: Explains the dual psalm notation `Sal 79 (80)` by calling the parenthetical second number `el número de la Biblia hebrea y del \emph{Leccionario} moderno`. That is false for the Latin *Ordo Lectionum Missae*, the Mexican *Leccionario*, and the USCCB Spanish readings pages (`bible.usccb.org/es`), which print the **liturgical (Greek/Vulgate) psalm numbering** (`Salmo 79`, verified in `src/sources/inventories/liturgical-terms-es-us-v1.toml`, line 348). It also directly contradicts `sections/01-entrar-en-el-tiempo.tex`, line 22, which correctly states that the first number is `la numeración litúrgica de la Vulgata (empleada también por Torres Amat y por la página en español de la USCCB), seguida entre paréntesis por la numeración hebrea`.
- **Concrete fix**: Rewrite `sections/95-acerca-de-este-libro.tex:27` so it matches Section 1 and the actual books: first the liturgical numbering of the Vulgate and Septuagint (used by Torres Amat, the Fathers, the *Ordo Lectionum Missae*, and the Spanish USCCB readings), and in parentheses the Hebrew numbering (used in many modern Bibles and in the English U.S. Lectionary).

### B-5. Two Old Testament versification errors in body prose
- **Locations**:
  - `sections/07-segunda-semana-y-fiestas-marianas.tex`, line 59
  - `sections/06-primera-semana.tex`, line 13
- **Issues**:
  1. **`07`:59 (Our Lady of Guadalupe, First Reading)**: Prints `Zac 2, 14--17 (en la numeración de la Vulgata y hebrea, Zac 2, 10--13: ...)`. In the Hebrew Masoretic Text, Nova Vulgata, and *Leccionario*, «Alégrate y regocíjate, hija de Sion» is **`Zac 2, 14–17`**, *not* `2, 10–13`. Only the Vulgate / Septuagint / Torres Amat (`43-zacarias.tsv`) and English Bibles following Vulgate versification number it `2, 10–13`. This also contradicts the handbook's own table in `sections/95-acerca-de-este-libro.tex`, line 50.
  2. **`06`:13 (First Sunday of Advent, Cycle B, First Reading)**: Prints `Is 63, 16b--17. 19b; 64, 2b--7 (en la Vulgata y Torres Amat: Is 63, 16--17. 19; 64, 1--8)`. Direct collation against Torres Amat (`27-isaias.tsv`) confirms that Hebrew `63, 19b` equals Vulgate/Torres Amat **`64, 1`** (not `63, 19`), and Hebrew `64, 1` (= Vulgate/Torres Amat `64, 2`) is skipped by the Lectionary. The true Vulgate/Torres Amat equivalent is **`Is 63, 16–17; 64, 1. 3–8`** (which `95-acerca-de-este-libro.tex:42` and `90-recorrido-diario.tex:29` already give).
- **Concrete fix**:
  - In `sections/07-segunda-semana-y-fiestas-marianas.tex:59`, replace `(en la numeración de la Vulgata y hebrea, Zac 2, 10--13:` with `(en la Vulgata y Torres Amat: Zac 2, 10--13;`.
  - In `sections/06-primera-semana.tex:13`, replace `(en la Vulgata y Torres Amat: Is 63, 16--17. 19; 64, 1--8)` with `(en la Vulgata y Torres Amat: Is 63, 16--17; 64, 1. 3--8)`.

### B-6. Lexical, theological, and logical slips in reader-facing Spanish prose
- **Locations**:
  - `sections/04-misa-horas-e-iglesia-domestica.tex`, line 33
  - `sections/09-del-17-al-24-de-diciembre-y-cuarta-semana.tex`, line 28
  - `sections/01-entrar-en-el-tiempo.tex`, line 9
- **Issues**:
  1. **`04`:33**: `Quien vive solo puede unir su oración al ritmo universal de la Iglesia abriendo una vela a la hora de Vísperas` — Spanish lexical blunder («opening a candle»). Must be **`encendiendo una vela`**.
  2. **`09`:28**: `Cada antífona sigue una estructura sobria y trinitaria en su impulso` — misuses *trinitaria* (pertaining to the Three Persons of the Blessed Trinity) for a **three-part literary pattern** (vocative title, biblical expansion, *veni* petition) addressed solely to Christ. Must be **`tripartita`** (or «en tres partes»).
  3. **`01`:9**: `conviene elegir una de dos rutas y mantenerse fiel a ella sin agobio:` is followed immediately by **three** bulleted routes (lines 12–14).
- **Concrete fix**: Correct `abriendo una vela` → `encendiendo una vela` (`04`:33); `trinitaria` → `tripartita` (`09`:28); and `una de dos rutas` → `una de estas rutas` (or `la ruta que mejor corresponda a su punto de partida`) (`01`:9).

### B-7. Unused references and body / Appendix A / *Referencias* misalignment
- **Locations**:
  - `sections/99-referencias.tex`, lines 7, 9, 14, 40, 42, 54
  - `sections/90-recorrido-diario.tex`, lines 3, 35, 39, 41, 77, 87, 123, 125, 145, 157, 159
  - `research/source-bindings.toml`, lines 178–183
- **Issues**:
  1. **Unused entries in *Referencias* (violates `guidance/editorial.md`, Alpha publication gate)**: `99-referencias.tex:9` lists **Benedicto XVI, *Spe salvi* (30 de noviembre de 2007)** (and `source-bindings.toml:178–183` claims it supports «Secciones 2 y 4»), yet neither Benedict XVI nor *Spe salvi* appears anywhere in `sections/01`–`95` (it slipped past the automated `references-used` check only via generic words). Likewise, `99-referencias.tex:40` lists Augustine *Sermo 191, 1* and line 42 lists Ambrose *Exp. in Luc. II, 42*, neither of which is cited anywhere in the body or appendices.
  2. **Unfulfilled promise in Appendix A (`90`:3)**: Appendix A states that every entry offers `una lectura patrística o espiritual comentada en este manual`, yet six table entries point to patristic loci never discussed or mentioned in Chapters 1–10: Augustine *Enarr. in Ps.* 84, 9 (`90`:35, 77); Jerome *In Is.* 35 (`90`:39, 77) and *In Is.* 61 (`90`:41); Aquinas *Super Is.* 35 (`90`:39); Gregory the Great *Hom. in Evang.* VII, 1–2 (`90`:41, 87); Bede *In Luc.* 1, 46 (`90`:123); Bernard *Super Missus est* II, 7. 9 (`90`:125). In addition, three sanctoral rows (`90`:145, 157, 159 — St. Francis Xavier, St. Lucy, St. John of the Cross) send readers to `sección 5` for a reading, whereas Section 5 only names their dates in a single list sentence (`05`:31).
  3. **Works cited in the body omitted from *Referencias***:
     - Paul VI, Apostolic Constitution *Missale Romanum* (3 April 1969, cited `03`:43) — omitted from `99`:7.
     - CDWDS, *Liturgiam authenticam* (2001, cited `03`:49) — omitted from `99`:13.
     - *Catecismo de la Iglesia Católica* (cited `04`:37) — omitted from `99`.
     - USCCB Complementary Norm on c. 1246 § 2 (1991/1992, cited `05`:29) — omitted from `99`:14.
     - St. Augustine, *Tratado sobre el Evangelio de Juan* IV, 1 and 7 (cited `08`:53) — omitted from `99`:40.
     - St. Leo the Great, *Sermones* 12, 4; 16, 2; 17, 1–2; 19, 2–3 (cited `08`:63) — omitted from `99`:54.
- **Concrete fix**:
  - Either integrate a genuine, verified discussion of *Spe salvi* into Chapter 2 or remove `99-referencias.tex:9` and its binding (`source-bindings.toml:178–183`). Remove uncited loci (`Sermo 191, 1`, `Exp. in Luc. II, 42`) from `99-referencias.tex`.
  - Add the six omitted body-cited works to `99-referencias.tex`.
  - Align Appendix A (`90-recorrido-diario.tex`) with Chapters 1–10: either reword `90`:3 (`una lectura patrística o espiritual sugerida o comentada en este manual`) so external located readings are clearly distinguished from those commented on in the body, or swap un-discussed loci for those expounded in Chapters 2–10; and replace the empty `sección 5` pointers on Dec 3, 13, and 14 with real Scripture/spiritual pointers.

### B-8. Unharmonized authoring seam (Chapters 1–8 vs Chapters 9–10 & Appendices A–D) and 16 PDF font warnings
- **Locations**: `sections/09-del-17-al-24-de-diciembre-y-cuarta-semana.tex`, `sections/10-el-umbral-de-belen.tex`, `sections/90-recorrido-diario.tex`, `sections/92-oraciones-recibidas.tex`, `sections/95-acerca-de-este-libro.tex`, `sections/99-referencias.tex`
- **Issue**: Under `guidance/editorial.md` (lines 553–557, 840), multi-part drafts require a whole-volume harmonization pass unifying quotation labels, biblical book names, divine pronoun capitalization, and clean TeX log hygiene. Chapters 9–10 and Appendices A–D exhibit an unharmonized split from Chapters 1–8:
  1. **16 `LaTeX Font Warning: Font shape T1/lmr/m/scit undefined`** in `main.log`: `language-es-us.tex` sets the `spanishwitness` header `#1` in `\textsc{...}`. While Chapters 2–8 put plain Spanish titles in `#1` (zero warnings), `09` (7 blocks), `10` (7 blocks), and `92`:252 (`(\latin{Magnificat})`) nest `\work{...}` or `\latin{...}` inside `#1`, requesting nonexistent italic small caps in Latin Modern.
  2. **Divine pronoun capitalization**: Chapters 1–8 consistently use lowercase `él` / `aquel` (e.g., `02`:26, `07`:30, `07`:36, `08`:47, 50, 56, 66), whereas `09` (lines 34, 36, 69), `10` (lines 29, 33, 39, 43, 49), and `92` (line 48) capitalize `Él` / `Aquel`.
  3. **Quotation header style**: Chapters 2–8 use `Biblia de Torres Amat (texto de estudio), Isaías 11, 1--2` and Spanish patristic titles (`Exposición del Evangelio según san Lucas`); `09`, `10`, and `92` switch to `Sagrada Biblia, trad.\ Félix Torres Amat (1884), Is 45, 8; texto de estudio en dominio público` and Latin patristic titles (`Expositio Evangelii secundum Lucam`).
  4. **Typography, macros, and abbreviations**: Chapters 1–8 use TeX en-dashes `--` in verse ranges (148 occurrences, 0 hyphens), `\work{...}` for book titles (0 `\emph`), `\sourceurl{...}{...}`, `Nm` (`08`:61), `cfr.`, and official Spanish liturgical titles (`Oración colecta`, `Antífona de la Comunión`); `09`–`99` switch to ASCII hyphens `-` in verse ranges (155 occurrences) mixed with Unicode `–`, mix `\emph{Leccionario}` / `\emph{Misal Romano}` / `\emph{Sagrada Biblia}` with `\work{...}`, use `Núm` (`90`:89), `cf.` (`99`:12), and raw `\url{https://bible.usccb.org/es}` (`90`:3, `95`:10).
- **Concrete fix**: Run a whole-volume harmonization pass:
  - Remove `\work{...}` and `\latin{...}` from `spanishwitness` `#1` arguments in `09`, `10`, and `92` (eliminating all 16 `T1/lmr/m/scit` font warnings) and standardize one uniform Spanish header format across all 49 `spanishwitness` blocks.
  - Standardize divine pronouns to lowercase `él` / `aquel` throughout (matching Chapters 1–8 and RAE *Ortografía* 2010).
  - Standardize verse ranges to `--`, book titles to `\work{...}`, abbreviations (`Nm`, `cfr.`), Mass-part capitalization, and links to `\sourceurl{https://bible.usccb.org/es}{bible.usccb.org/es}`.

---

## Polish / Non-Blocking Suggestions

1. ***Sacrosanctum Concilium* locus for the two «hinges» (`sections/04-misa-horas-e-iglesia-domestica.tex`, line 13)**: Cite `SC, nn. 83, 89 y 100` (where n. 89 explicitly designates Lauds and Vespers as the two *cardines* / «quicios» and n. 100 invites lay participation) instead of `SC, n. 91` (which treats multi-week Psalter distribution and is already accurately cited in `03`:39).
2. **Nuance on Masses for the Dead during 17–24 December (`sections/09-del-17-al-24-de-diciembre-y-cuarta-semana.tex`, line 7)**: `no puede sustituirse por Misas votivas ni por Misas de difuntos que no sean exequiales` slightly overstates IGMR n. 381; on rank-9 privileged ferias, daily Masses for the Dead are excluded, while Masses upon receiving news of a death, for final burial, and on the first anniversary remain permitted alongside the Funeral Mass. Consider «ni por Misas cotidianas de difuntos».
3. **Fourth Sunday Lectionary numbers and Gospel Acclamation (`sections/09-del-17-al-24-de-diciembre-y-cuarta-semana.tex`, lines 40–94)**: Add `Leccionario 10, 11, 12` and the Fourth Sunday *Aclamación antes del Evangelio* (Cycle A: *Ecce virgo concipiet*, Mt 1, 23; Cycles B–C: *Ecce ancilla Domini*, Lc 1, 38) to match the completeness of Chapters 6–8.
4. **Web-edition numbered `\ref` links (`sections/90-recorrido-diario.tex`, lines 143, 145, 151, 153, 157, 159)**: Because web headings in `advent.md` are unnumbered (`## De Zaragoza...`), `\ref{sec:historia}` renders as `sección [3](#sec:historia)` without a visible section number on the target heading (see `guidance/web-editions.md`, lines 465–466). Naming the section by title (e.g., *el capítulo sobre la historia del Adviento*) reads cleanly on both web and print.
5. **Precision on Guadalupe in the General Roman Calendar (`sections/05-ley-disciplina-y-calendario-de-estados-unidos.tex`, line 30)**: Change `Calendario Romano General (2002)` to `Calendario Romano General (decretada en 2002 e incorporada en la reimpresión enmendada de 2008)` to align with `03`:47 and `Notitiae` 44 (2008), p. 369.
6. **Malachi 3, 20 versification cue (`sections/09-del-17-al-24-de-diciembre-y-cuarta-semana.tex`, line 35; `sections/92-oraciones-recibidas.tex`, line 41)**: Add `[Vulg. 4, 2]` beside `Mal 3, 20` (for *O Oriens*), matching how `Mal 3, 1–4. 23–24 [Vulg. 3, 1–4; 4, 5–6]` is cued in `09`:20, `90`:125, and `95`:48.
7. **Minor fidelity adjustments in patristic `own-rendering` blocks**:
   - `sections/07-segunda-semana-y-fiestas-marianas.tex`, line 52 (Ambrose, *Exp. in Luc.* II, 16): Latin uses singular throughout (`Vide humilitatem, vide devotionem ... Habes obsequium, vides votum`), whereas the Spanish shifts from plural `Miren... miren` to singular `Tienes... ves`. Unifying to singular (`Mira... mira... Tienes... ves`) matches the Latin.
   - Insert `[...]` (or restore the omitted short phrase) for four unmarked internal omissions found in spot-checks: `04`:18 (Athanasius, *Ep. ad Marcellinum* 10, omitting the clause on histories of kings and saints), `07`:36 (Augustine, *Enarr. in Ps.* 84, 15, omitting two clauses in the parallel list), `08`:36 (Chrysostom, *Hom. in Phil.* 14, omitting `οὐ τοὺς ἁπλῶς πενθοῦντας...`), and `10`:43 (Bede, *In Luc.* 2, 7, omitting `quasi sancta animalia`).
8. **Light stylistic de-cliché (`02`:5, 14; `06`:69; `09`:3, 11)**: Trim repeated structural metaphors (`bisagra`, `arquitectura`) and replace `una decisión sobria y verificable` (`06`:69) with a warmer pastoral word (`concreta` or `sencilla`).
9. **Ragged-right table columns in Appendix A (`sections/90-recorrido-diario.tex`, lines 16, 54, 102, 132)**: `main.log` shows 33 `Underfull \hbox` warnings (many badness 10000) in the narrow justified `p{...}` columns of Appendix A (e.g., wide word gaps on PDF p. 28). Using `>{\raggedright\arraybackslash}p{...}` improves print legibility and remains fully supported by `tools/web-edition` (`guidance/web-editions.md`, line 256).
10. **Acronym expansion and Spanish abbreviation in *Referencias* (`sections/99-referencias.tex`, lines 14, 15, 42)**: Expand `NCCB` (line 14) and `CSEL` (line 42) on first use, and replace English/Latin `qq.~813–820` (line 15) with Spanish `preguntas~813–820` (matching `04`:37).
11. **`cataloged`-only state of papal `vatican-es` control bindings (`research/source-bindings.toml`, lines 136–191)**: Six papal `vatican-es` HTML artifacts carry only `states = ["cataloged"]` (no verified fingerprint). Because they are only summarized/cited and never quoted verbatim, this does not violate rights rules, though inspecting and verifying the five retained papal controls (after disposing of unused *Spe salvi*) would tighten provenance completeness.

---

## Verification Summary

### 1. Spanish Voice, Register & Pastoral Accuracy (`es-US`)
- **Automated screens (`tools/check-content-preflight`)**: All applicable screens passed — `spanish-verb-forms` (0 *vosotros* violations across 15 reader-facing files), `english-leakage` (0 violations), `citation-format` (0 violations), `house-voice` (0 violations), `quotation-sources` (49/49 `spanishwitness` blocks matched to `research/renderings.toml`, 0 English-mediated renderings), `restricted-not-reproduced` (0 reproductions across 34 restricted sources), `bindings-valid` (140/140 registered and properly fingerprinted).
- **Manual prose & pastoral reading**: Natural, dignified U.S. Hispanic Catholic register throughout (`ustedes`, guillemets `«...»`, zero secular-audience apologetics or internal pipeline jargon). Strong authentic pastoral grounding for U.S. Hispanic families (Immaculate Conception as U.S. Patroness, Our Lady of Guadalupe Feast and *Mañanitas* carefully distinguished from Sunday precedence when Dec 12 coincides with Gaudete Sunday, *Las Posadas* and empty manger clearly distinguished from liturgical rites, U.S. 2018 *Misal Romano* and Mexican *Leccionario* provenance explained clearly). Defect exceptions recorded under B-1, B-6, and B-8.

### 2. Liturgical, Historical, Doctrinal & Canonical Accuracy
- **Verified correct**:
  - Double character of Advent (`NUALC` n. 39), 16/17 December hinge (`NUALC` nn. 40–42), privileged ferias rank 9 (`IGMR` n. 355a), and Advent Prefaces I (*De duobus adventibus Christi*) and II (*De duplici exspectatione Christi*).
  - Liturgical sobriety: *Gloria* omitted on Advent Sundays/ferias and sung on solemnities/feasts (`IGMR` n. 53); *Alleluia* retained (`IGMR` n. 62); moderation of flowers and instruments (`IGMR` nn. 305, 313); violet vestments with rose permitted on Gaudete Sunday (`IGMR` n. 346).
  - Historical witnesses: Council of Saragossa (c. 380, c. 4), Perpetual fast in Gregory of Tours (*Hist. Franc.* X, 31), Tours (567) and Mâcon (581/583, c. 9), Veronense/Gelasiano/Hadrianum sacramentaries, Amalarius (*Lib. off.* III, 40), Hartker Antiphoner, *Sacrosanctum Concilium*, *Mysterii paschalis*, *Missale Romanum* (1969/1970/2002/2008), *Laudis canticum* (1970), and 2019 Our Lady of Loreto inscription.
  - All Sunday Cycles A/B/C readings, all 17 Weeks I–III weekdays (`OLM` nn. 175–191, including why no Saturday of Week III exists), all 8 fixed ferias 17–24 Dec (`OLM` nn. 193–200), all 4 Christmas Masses, and principal December feasts/memorials verified against `src/sources/calendars/postconciliar/propers.yaml`.
  - All seven Advent calendar configurations (`95`:81–93) and every example year (`2020–2030`) verified arithmetically with Python `datetime`.
  - CIC 1983 (cc. 1246, 1249–1253), 1966 USCCB Pastoral Statement, 1983/1984 Complementary Norm on cc. 1252–1253, and the 23 January 2025 DCDDS Note (`Prot. n. 51/25`) on non-transfer of precept accurately stated.
- **Errors found**: B-1 (*Alma Redemptoris Mater* gloss), B-2 (Hawaii / Honolulu), B-3 (*Misal Romano* confirmation date), B-4 (*Leccionario* psalm numbering), B-5 (Zac 2 and Is 63–64 versification), B-6 (`trinitaria` for O-Antiphon structure).

### 3. Rights, Quotations & Primary-Source Spot-Checks
- **Rights compliance**: Zero lines reproduced or reconstructed from copyrighted *Misal Romano* (© 2014 USCCB–CEM / © 2017 USCCB), Mexican *Leccionario* (© CEM), or *Liturgia de las Horas*; zero newly composed vocal prayers. Torres Amat study-text notice appears prominently in Section 1 (`studyframe`), Appendix B (`92`:3, 250), and Appendix C (`95`:20).
- **Direct witness verification (33+ quotations checked against `src/sources/works/`)**:
  - **Torres Amat (`scripture-study-text`)**: All **18 of 18** `spanishwitness` blocks verified programmatically character-for-character against `src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/artifacts/*/*.tsv` — **18/18 exact matches** (preserving 1884 orthography verbatim).
  - **Patristic & conciliar `own-rendering` spot-checks (14 checked directly against Latin/Greek primary witnesses)**:
    1. `zaragoza-380-c4` (`mansi/.../tomus-3-coll-633-635.toml`, Latin): exact, direct rendering.
    2. `atanasio-marcelino-10` (`athanasius-of-alexandria/.../10.toml`, Greek PG 27): faithful direct rendering from Greek (minor unmarked omission noted in Polish #7).
    3. `crisostomo-rom-24` (`john-chrysostom/.../homily-24.toml`, Greek PG 60): faithful direct rendering.
    4. `gregorio-hom-1-1-5` (`gregory-the-great/.../1.1.toml` & `1.5.toml`, Latin PL 76): faithful direct rendering.
    5. `agustin-sal-84-15` (`augustine/.../84-15.toml`, Latin PL 37): faithful direct rendering (minor unmarked omission noted in Polish #7).
    6. `ambrosio-lc-2-16` (`ambrose/.../book-2-section-16.toml`, Latin PL 15): faithful direct rendering (singular/plural shift noted in Polish #7).
    7. `crisostomo-flp-14` (`john-chrysostom/.../14.toml`, Greek PG 62): faithful direct rendering (minor unmarked omission noted in Polish #7).
    8. `tomas-flp-4-4` (`thomas-aquinas/.../philippians-4-4-7.toml`, Latin Dessain 1857): faithful direct rendering.
    9. `leon-ayuno-dic` (`breviarium-romanum/.../advent-primer-20261118-leo-ember-notice.toml`, Latin Pustet 1888): faithful direct rendering.
    10. `jeronimo-is-45-8` & `jeronimo-is-7-14` (`jerome/.../isaiah-45-8.toml` & `isaiah-7-14.toml`, Latin PL 24): faithful direct renderings.
    11. `bernardo-missus-4-8` (`bernard-of-clairvaux/.../4.8.toml`, Latin PL 183): faithful, eloquent direct rendering.
    12. `ambrosio-lc-2-26` (`ambrose/.../ambrose-expositio-lucae-2.26.toml`, Latin CSEL 32.4): exact direct rendering (including faithful preservation of Latin *uides* / *uos*).
    13. `gregorio-hom-8-1-manger` (`gregory-the-great/.../8.1-manger.toml`, Latin PL 76): exact direct rendering.
    14. `beda-lc-2-7` (`bede/.../i-lk-2.7.toml`, Latin PL 92) & `leon-nativitate-1-iv/vi` (Pustet 1888): faithful direct renderings (minor omission in Bede noted in Polish #7).
    - **Zero evidence of English mediation** in any checked `own-rendering`.
  - **Appendix B pre-1923 Latin liturgical witnesses**: All 7 O Antiphons, all 3 Advent hymns, *Alma Redemptoris Mater*, *Gratiam tuam* (verified against both Pustet 1888 and Mame 1922 p. 4), *Rorate, coeli* versicle and prose (Guéranger 1870), *O magnum mysterium*, *O admirabile commercium*, and the *Kalenda* (Propaganda Fide 1902) verified verbatim against the held text artifacts in `src/sources/works/`.

### 4. Web-Edition & Print (PDF) Inspection
- **Web edition (`tools/web-edition`)**: Converted cleanly to `.scratch/phase2/review-hb-no-adv/web/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/seasons/advent.md` (1,120 lines; `check-web-edition` valid, `eligibility = "eligible"`, `contents = true`). Inspected end-to-end:
  - Zero broken TeX macros, zero stray English UI strings, clean `[TOC]`, clean Spanish Markdown tables (4 tables in Appendix A, 2 tables in Appendix C), clean blockquotes separated by `<!-- end of quotation -->`, localized Spanish revision stamp and `Reutilización y derechos` CC BY 4.0 colophon present at end.
  - Anchor integrity verified (`#sec:historia`, `#sec:ley-calendario`, `#sec:semana-2`, `#sec:semana-4`, `#sec:umbral-belen`, `#app:recorrido-diario`, `#app:oraciones`, `#app:acerca`, `#app:referencias`), noting Polish #4 on numbered `\ref` labels against unnumbered web headings.
- **PDF inspection**: Inspected `.scratch/phase2/hb-no-adv/pdf/main.pdf` and `main.log` (note: fresh `tools/print-document build` failed in sandboxed `mktexfmt` because `pdflatex.fmt` was not prebuilt in our writable `TEXMFVAR`, while the existing build at `hb-no-adv/pdf/main.pdf` matches the latest 17:19 section edits):
  - **43 pages** (title page + 1-page Roman `Índice` + 41 Arabic pages), **0 `Overfull \hbox`**, **0 undefined references**, final-page Spanish rights colophon sits cleanly on p. 41 beneath the closing two *Referencias* entries (no rights-only spill page).
  - **16 `LaTeX Font Warning: Font shape T1/lmr/m/scit undefined`** (reported in B-8) and **33 `Underfull \hbox` warnings** concentrated in Appendix A narrow tables (reported in Polish #9).


---

## 2026-12-13 Remediation Record

All eight blocking findings (B-1 through B-8) and all eleven polish suggestions from the independent cold review above have been resolved without touching the original review text:

- **B-1 (`sections/04-misa-horas-e-iglesia-domestica.tex`)**: Replaced the erroneous gloss `(«Madre redentora del Salvador»)` with `(«Santa Madre del Redentor»)`.
- **B-2 (`sections/05-ley-disciplina-y-calendario-de-estados-unidos.tex`, `sections/95-acerca-de-este-libro.tex`, `research/source-bindings.toml`)**: Removed the erroneous Hawaii exception clause; accurately stated that 8 December is obligatory across all U.S. dioceses — including the Diocese of Honolulu (which under its bishop's 23 March 1992 decree observes Christmas and the Immaculate Conception as its only two holy days of obligation) — reserving only particular dispensations by the diocesan bishop, and bound the 2026 USCCB Calendar Miscellaneous Note 4 and the 1991/1992 c. 1246 complementary norm.
- **B-3 (`sections/95-acerca-de-este-libro.tex`, `sections/99-referencias.tex`, `research/scope.md`)**: Corrected the CDWDS confirmation date of the U.S. Spanish *Misal Romano, tercera edición* (`Prot. n. 170/14`) from `marzo de 2018` to **`1 de julio de 2016`** across all files, matching Section 3 and the tracked rights inventory.
- **B-4 (`sections/95-acerca-de-este-libro.tex`)**: Rewrote the psalm-numbering explanation to match Section 1 and `liturgical-terms-es-us-v1.toml` (liturgical Vulgate/Septuagint number first — Torres Amat, Fathers, Latin *Ordo Lectionum Missae*, Mexican *Leccionario*, and USCCB Spanish readings — followed by the Hebrew number in parentheses).
- **B-5 (`sections/06-primera-semana.tex`, `sections/07-segunda-semana-y-fiestas-marianas.tex`)**: Corrected `07`:59 to `(en la Vulgata y Torres Amat: Zac 2, 10--13;` and `06`:13 to `(en la Vulgata y Torres Amat: Is 63, 16--17; 64, 1. 3--8)`.
- **B-6 (`sections/01`, `04`, `09`)**: Fixed `abriendo una vela` → `encendiendo una vela` (`04`:33), `trinitaria` → `tripartita` (`09`:28), and `una de dos rutas` → `la ruta que mejor corresponda a su punto de partida` (`01`:9).
- **B-7 (`sections/99-referencias.tex`, `sections/90-recorrido-diario.tex`, `research/source-bindings.toml`, `research/source-audit.md`)**: Removed unused *Spe salvi*, Augustine *Sermo 191, 1*, and Ambrose *Exp. in Luc. II, 42* from *Referencias*, `source-audit.md`, and `source-bindings.toml`; added the six body-cited works (*Missale Romanum* 1969, *Liturgiam authenticam* 2001, *Catecismo de la Iglesia Católica* n. 2447, USCCB c. 1246 complementary norm + Honolulu Note 4, Augustine *In Ioann.* IV, 1 & 7, and Leo *Sermones* 12, 16, 17, 19) to *Referencias*, `source-audit.md`, and `source-bindings.toml` (150 total bindings); clarified Appendix A's opening sentence to distinguish body-commented from complementary (`compl.`) patristic readings and replaced the empty Section 5 pointers on Dec 3, 13, and 14 with substantive spiritual/patristic pointers.
- **B-8 (whole-volume harmonization across `sections/01`–`99`)**: Removed all `\work{...}` and `\latin{...}` nesting from `spanishwitness` `#1` labels in `09`, `10`, and `92`, standardizing one plain Spanish header format across all 49 `spanishwitness` blocks (eliminating all 16 `T1/lmr/m/scit` PDF font warnings); unified divine pronouns to lowercase `él`/`aquel`, verse/number ranges to `--`, book titles to `\work{...}`, links to `\sourceurl{https://bible.usccb.org/es}{bible.usccb.org/es}`, abbreviations to `Nm` and `cfr.`, and changed `99-referencias.tex` to `\section{Referencias}` for a clean `D Referencias` TOC entry.
- **Polish #1–#11**: Updated `SC` citation in `04`:13 to `nn. 83, 89 y 100`; refined IGMR n. 381 nuance on daily Masses for the dead in `09`:7; added Fourth Sunday Lectionary nn. 10–12 and Gospel Acclamations in `09`; replaced numeric `\ref` links in Appendix A (`90`) with named chapter references for clean web rendering; specified Guadalupe's 2002 decree and 2008 *reimpressio emendata* incorporation in `05`:30; added `[Vulg. 4, 2]` beside `Mal 3, 20` in `09` and `92`; unified Ambrose II, 16 to singular (`Mira... Tienes/ves`) and restored/marked internal omissions in Athanasius (`04`), Augustine (`07`), Chrysostom (`08`), and Bede (`10`); trimmed repeated `bisagra`/`arquitectura`/`verificable` phrasing (`02`, `06`, `09`); switched Appendix A and C `longtable` columns to `>{\raggedright\arraybackslash}p{...}` to clear underfull hbox warnings; expanded `NCCB` and `CSEL` and replaced `qq.` with `preguntas` in `99`; and cleaned up `source-bindings.toml` (retaining `states = ["cataloged"]` only where the repository's restricted artifact records carry no `sha256` hash).
