# Cold Review — La Natividad del Señor: Misa de la noche (`PC-S05-ABC-NIGHT`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-night`
- **Review date:** `2026-12-20`
- **Reviewer role:** Independent blind-reader cold reviewer (no authoring history; zero inspection of `src/gpt/` or `src/claude/`; primary sources audited directly against `src/sources/` on disk)
- **Overall verdict:** **BLOCKED — revisions required before acceptance**

| Severity | Count | Finding IDs |
| :--- | :---: | :--- |
| **Blocking** | **6** | `B1`, `B2`, `B3`, `B4`, `B5`, `B6` |
| **Important** | **10** | `I1`, `I2`, `I3`, `I4`, `I5`, `I6`, `I7`, `I8`, `I9`, `I10` |
| **Minor / Polish** | **5** | `P1`, `P2`, `P3`, `P4`, `P5` |

---

## Executive Summary

The three Spanish (`es-US`) documents (`main.tex`, `synthesis.tex`, `homily.tex`) show genuine theological depth, natural Catholic insider prose, clean Postconciliar terminology, zero *vosotros* leakage in authored prose or `own-rendering` blocks, verbatim Emendatio Torres Amat biblical text, accurate `Grata tibi sit, Domine` and prayer-conclusion attestations, honest offline boundaries for `bible.usccb.org/es` and `complementary-norm-canon-1246`, and passing mechanical gates (`tools/check-proper-components` and `tools/tpt check-content-preflight` across `leaf`, `research`, `synthesis`, and `homily`, all exiting `0`).

However, direct byte-level verification against `src/sources/` exposes **six Blocking defects** that automated preflights could not catch:

1. **Fabricated Torres Amat facsimile scan-collation claims (`B1`)** across five files (including reader-facing `sections/90-alcance.tex`), claiming zero errata on scan-collation artifacts whose own `artifact.toml` states they cover only 191 verses from Advent 1–2 (Year B) and zero Nativity Night verses.
2. **Fabricated primary-source disk checks in `research/production-review.md` (`B2`)**, claiming verification of St. Gregory of Nazianzus `Oratio 38, 1–2 (PG 36, griego)` (unbound, uncited, and explicitly declared omitted in `research/scope.md`) and of St. Ambrose `In Lucam II, 36–39 y 41` for the ox and ass of `Is 1, 3` (which belong to unbound/uncited II.42).
3. **Altered `published-translation` quotation of St. Irenaeus (`B3`)** (`irenaeus-ah-5-pref` drops `y firme`, inserts `y solo`, alters capitalization relative to the Sabbatismus Spanish artifact, and binds wrong locus `5.1.1`).
4. **Substantive Greek mistranslation (`B4`)** of the Byzantine *nomen sacrum* `α̅ν̅ω̅` (`ἀνθρώπῳ`, "digna del hombre / ser humano") misread as `ἄνω` ("seres superiores") in *Codex Zacynthius* `077-1`.
5. **Wrong CC BY 4.0 attribution (`B5`)** on the *Codex Zacynthius* Greek edition (crediting Houghton & Smith from the English edition instead of Kevern, Manafis, Myshrall & Houghton) and omitted editor **Michael W. Holmes** on CC BY 4.0 SBLGNT v1.2 across all three reference lists.
6. **Withheld modern Missal lexical leakage, unverified 2008 claims, undeclared source dependency, shared-owner boundary breach, and overly close clause-by-clause paraphrase of withheld prayers (`B6`)**.

All 21 findings below provide exact file paths, verified line numbers, verbatim quotes, source proof from `src/sources/`, and concrete fixes.

---

## Blocking Findings (`B1`–`B6`)

### B1. Fabricated Torres Amat facsimile scan-collation verification ("cero erratas") on uncollated passages

- **Locations:**
  - `research/source-bindings.toml:51-68` (binds `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.scan-collation-f5fb50f1` and `scan-corrections-26102476` with `loci = ["Ps.2.7", "Ps.95.1-13", "Is.9.2-7", "Tit.2.11-14", "Lk.2.1-14", "Jn.1.14"]`, `states = ["cataloged", "acquired", "inspected", "verified"]`, and contexts `"cero erratas en los pasajes de la Misa de la noche"` / `"cero erratas en Sal 2, Sal 95, Is 9, Tit 2, Lc 2 y Jn 1"`)
  - `research/source-dispositions.toml:65-85` (same false verification notes)
  - `propers/verified.md:37` (`"comprobados contra scan-collation-f5fb50f1 y scan-corrections-26102476 (cero erratas en Sal 2, Sal 95, Is 9, Tit 2, Lc 2 y Jn 1)"`)
  - `research/scope.md:7` (`"con ortografía de 1884 conservada y cero erratas de colación en los pasajes tratados"`)
  - `sections/90-alcance.tex:7` (`"transcripción digital de Emendatio bajo dedicación CC0~1.0, comprobada sin erratas en los pasajes citados"`)
- **Primary-source proof on disk:**
  - `src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/artifacts/scan-collation-f5fb50f1/artifact.toml` explicitly states: *"191 verses, 3 differing. Covers every verse the Claude First and Second Sundays of Advent (Year B) bind... **Verses not listed here have not been collated on the scans.**"*
  - Direct inspection of `scan-collation-f5fb50f1/scan-collation.tsv` and `scan-corrections-26102476/scan-corrections.tsv` confirms **zero** entries for `Sal 2:7`, `Sal 95:1-13`, `Is 9:2-7`, `Tit 2:11-14`, `Lc 2:1-14`, or `Jn 1:14`.
  - (Note: all 7 Torres Amat blocks in `sections/20-textos-senalados.tex` DO match the Emendatio TSV files verbatim; only the claim of facsimile scan-collation verification is fabricated.)
- **Concrete fix:**
  1. Either collate these 36 Nativity Night verses directly against the 1883–1884 Torres Amat page scans if available in `src/sources/` (registering a real scan-collation artifact), **or** remove the false loci and "cero erratas" claims from `source-bindings.toml`, `source-dispositions.toml`, `propers/verified.md`, `research/scope.md`, and `sections/90-alcance.tex`.
  2. State honestly in `propers/verified.md`, `research/scope.md`, and `sections/90-alcance.tex` that the passages match the Emendatio CC0 transcription verbatim, that `scan-collation-f5fb50f1` / `scan-corrections-26102476` were checked and record no entries for these chapters (so these verses have not yet been collated against facsimile page scans), and keep `loci` on those two artifacts strictly truthful (or remove their erroneous per-verse bindings).

---

### B2. Fabricated primary-source verification claims in `research/production-review.md`

- **Locations:**
  - `research/production-review.md:31` (under *"Control puntual de testigos en disco"*): `"San Gregorio Nacianceno, Oratio 38, 1–2 (PG 36, griego)."`
  - `research/production-review.md:28` (under *"Control puntual de testigos en disco"*): `"San Ambrosio de Milán, In Lucam II, 36–39 y 41 (CSEL 32/4, CC BY-SA 4.0): pesebre, buey y asno de Is 1, 3 y pobreza voluntaria (sin vínculo espurio con Jn 1)."`
- **Proof on disk:**
  - **Gregory of Nazianzus:** `Oratio 38` is **not** bound in `research/source-bindings.toml`, **not** in `research/source-dispositions.toml`, **not** in `research/renderings.toml`, and **not** cited in any `.tex` file. Moreover, `research/scope.md:15` explicitly records that `Oratio 38` was **omitted** because only an English translation (Browne–Swallow) was available in the local library.
  - **Ambrose `In Lucam`:** Only `2.36` (covering §§36–38 in `passage.ambrose.expositio-evangelii-secundum-lucam.2026-sophia-scriptura-csel32-latin.2-36`) and `2.41` (`ambrose-expositio-lucae-2.41`) are bound. Neither §36–38 nor §41 mentions the ox and ass of `Is 1, 3` (which occur in `In Lucam II, 42`, unbound and uncited in the leaf), and `§39` is neither bound nor cited anywhere in the studies.
- **Concrete fix:**
  1. Remove the fabricated `San Gregorio Nacianceno, Oratio 38, 1–2 (PG 36, griego)` bullet from `research/production-review.md:31` and keep it strictly aligned with `research/scope.md:15` (omitted because no tracked Greek original was bound).
  2. Correct `research/production-review.md:28` to report accurately what was actually bound and verified: `In Lucam II, 36–38` (censo espiritual de la fe sin varas ni espada) and `II, 41` (pobreza voluntaria y trueque entre pesebre y altar), removing `II, 39` and `"buey y asno de Is 1, 3"`.

---

### B3. Altered (non-verbatim) `published-translation` quotation of St. Irenaeus (`irenaeus-ah-5-pref`) and wrong binding locus (`5.1.1`)

- **Locations:**
  - `sections/30-comentario-detallado.tex:226-228` (`spanishwitness` key `irenaeus-ah-5-pref`, labelled `traducción española de Sabbatismus, CC BY-SA 4.0`)
  - `sections/synthesis/40-comentario.tex:59-61` (same altered text)
  - `research/source-bindings.toml:770-774` (`loci = ["5.1.1"]`)
  - `research/source-dispositions.toml:1016-1025` (`loci = ["5.1.1"]`)
- **Primary-source proof on disk:**
  - `src/sources/works/irenaeus/adversus-haereses/editions/2026-sabbatismus-es-2026-11-14/artifacts/spanish-6d4d4642/source.txt` (`Libro V · Prefacio`) reads verbatim:
    > `siguiendo al único maestro verdadero y firme, el Verbo de Dios, Jesucristo nuestro Señor, que por su inmenso amor se hizo lo que somos nosotros, para perfeccionarnos de modo que seamos lo que es él mismo.`
  - Both `.tex` files print inside a block registered as `voice = "published-translation"` (`research/renderings.toml:465-471`):
    > `Siguiendo al único y solo verdadero Maestro, el Verbo de Dios, Jesucristo nuestro Señor, que por su inmenso amor se hizo lo que somos nosotros, para perfeccionarnos de modo que seamos lo que es Él mismo.`
  - This silently deletes `y firme`, inserts `y solo` (an apparent echo of English *"the only true and steadfast Teacher"* / *"one and only true Teacher"*), and alters capitalization (`Maestro`, `Él`). Under `guidance/editorial.md`, a `published-translation` quotation must reproduce its published witness verbatim.
  - Additionally, the passage is in the **Preface to Book V** (`5.pref`), not `5.1.1`.
- **Concrete fix:**
  1. Restore the verbatim Sabbatismus Spanish text in `sections/30-comentario-detallado.tex:227` and `sections/synthesis/40-comentario.tex:60`:
     `[…] siguiendo al único maestro verdadero y firme, el Verbo de Dios, Jesucristo nuestro Señor, que por su inmenso amor se hizo lo que somos nosotros, para perfeccionarnos de modo que seamos lo que es él mismo.` (using `[S]iguiendo` or `[\dots] siguiendo` if opening mid-sentence).
  2. Update `loci = ["5.1.1"]` to `loci = ["5.pref"]` in `research/source-bindings.toml:772` and `research/source-dispositions.toml`.

---

### B4. Substantive mistranslation of Greek *nomen sacrum* `α̅ν̅ω̅` (`ἀνθρώπῳ`) as `ἄνω` ("seres superiores") in *Codex Zacynthius* `077-1`

- **Locations:**
  - `sections/30-comentario-detallado.tex:187-189` (`spanishwitness` key `zacynthius-077-1`): `"para que, abandonando la vida propia de bestias, seamos devueltos a la inteligencia digna de los seres superiores."`
  - `sections/50-interpretacion-casa-del-pan.tex:10` (echoed in prose): `"y quiso devolvérnoslo así a la dignidad de la inteligencia espiritual."`
- **Primary-source proof on disk:**
  - `src/sources/works/greek-catena-compilers/catena-in-lucam-codex-zacynthius/editions/birmingham-greek-2-0-2020/passages/scholium-077-1.toml` reads:
    > `εὑρὼν γὰρ τὸν α̅ν̅ο̅ν̅ ἀποκτηνωθέντα ... ἵνα τὸν κτηνοπρεπῆ μεταμείψαντες βίον, εἰς τὴν α̅ν̅ω̅ πρέπουσαν ἀνακομισθῶμεν σύνεσιν`
  - In Greek patristic and majuscule manuscripts (including *Codex Zacynthius*), `α̅ν̅ο̅ν̅` = `ἄνθρωπον` and `α̅ν̅ω̅` (with supralinear *nomen sacrum* bar) is the standard contraction of dative singular **`ἀνθρώπῳ`** (*"befitting a human being"*), NOT the adverb `ἄνω` (*"above / higher beings"*). Cyril's entire point is the exact antithesis between `κτηνοπρεπῆ βίον` ("life befitting beasts") and `τὴν ἀνθρώπῳ πρέπουσαν σύνεσιν` ("the understanding befitting a **human being**").
- **Concrete fix:**
  1. Correct `sections/30-comentario-detallado.tex:188` to: `"para que, dejando atrás la vida propia de bestias, seamos restituidos a la inteligencia propia del ser humano"` (or `"digna del hombre"`).
  2. Align `sections/50-interpretacion-casa-del-pan.tex:10` (`"a la dignidad de la inteligencia verdaderamente humana"`).

---

### B5. Wrong CC BY 4.0 creator attribution on *Codex Zacynthius* Greek edition and missing editor (Michael W. Holmes) on CC BY 4.0 SBLGNT across all three editions

- **Locations:**
  - **Codex Zacynthius misattribution (13 locations across all 3 editions + research records):**
    - `sections/30-comentario-detallado.tex:165, 187, 193, 199, 213` (`ed.~Houghton y Smith, 2020, CC BY 4.0`)
    - `sections/synthesis/40-comentario.tex:31` (`ed.~Houghton y Smith, 2020, CC BY 4.0`)
    - `sections/95-referencias.tex:9` (`H.~A.~G.~Houghton y Catherine Smith, Codex Zacynthius: Catena Transcription, University of Birmingham, 2020, licencia CC BY 4.0`)
    - `sections/synthesis/90-aparato.tex:15` (`H.~A.~G.~Houghton y Catherine Smith, University of Birmingham, 2020, licencia CC BY 4.0`)
    - `sections/homily/90-nota.tex:16` (`H.~A.~G.~Houghton y Catherine Smith, Codex Zacynthius: Catena Transcription, University of Birmingham, 2020, licencia CC BY 4.0`)
    - `research/scope.md:21`, `research/production-review.md:27`, and `research/renderings.toml:327, 336, 345, 354, 363`
  - **SBLGNT v1.2 incomplete CC BY 4.0 attribution (all 3 reference lists):**
    - `sections/95-referencias.tex:7` — omits editor **Michael W. Holmes** (even though `research/scope.md:22` includes him!)
    - `sections/synthesis/90-aparato.tex:13` — omits editor **Michael W. Holmes** and `© 2010`
    - `sections/homily/90-nota.tex:15` — omits editor **Michael W. Holmes**, `© 2010`, and `Logos Bible Software`
- **Primary-source proof on disk:**
  - `src/sources/works/greek-catena-compilers/catena-in-lucam-codex-zacynthius/editions/birmingham-greek-2-0-2020/edition.toml` and `artifact.toml` explicitly state the required CC BY 4.0 credit for the **Greek** edition (`birmingham-greek-2-0-2020`):
    > **Codex Zacynthius Project, Rachel Kevern, Panagiotis Manafis, Amy C. Myshrall and H. A. G. Houghton, University of Birmingham (2020), CC BY 4.0.**
    ("H. A. G. Houghton and Catherine Smith" are the creators of the separate *English* TEI translation/electronic edition, NOT the Greek transcription bound here!)
  - `src/sources/works/society-of-biblical-literature/sbl-greek-new-testament/work.toml` and `THIRD_PARTY.md` credit **Michael W. Holmes (ed.)**, *The Greek New Testament: SBL Edition*, © 2010 Society of Biblical Literature and Logos Bible Software, distributed by Faithlife under CC BY 4.0.
- **Concrete fix:**
  1. Replace `Houghton y Smith` in all 13 *Codex Zacynthius* citations with the actual Greek edition credit: in the three `Referencias` lists (`95-referencias.tex:9`, `synthesis/90-aparato.tex:15`, `homily/90-nota.tex:16`), `scope.md:21`, and `production-review.md:27`, write `Codex Zacynthius Project (Rachel Kevern, Panagiotis Manafis, Amy C. Myshrall y H. A. G. Houghton, University of Birmingham, 2020, licencia CC BY 4.0)` (and concise `ed.~Kevern, Manafis, Myshrall y Houghton, 2020, CC BY 4.0` in `spanishwitness` labels and `renderings.toml`).
  2. Add `Michael W. Holmes (ed.)` and `© 2010 Society of Biblical Literature y Logos Bible Software` (distribuido por Faithlife, `https://github.com/Faithlife/SBLGNT`, CC BY 4.0) uniformly to `sections/95-referencias.tex:7`, `sections/synthesis/90-aparato.tex:13`, and `sections/homily/90-nota.tex:15`.

---

### B6. Withheld modern Missal lexical leakage, unverified 2008 claim, undeclared dependency (`postconciliar-proper-translations-v1.toml`), shared-owner boundary breach, and overly close paraphrase of withheld orations

- **Locations:**
  - **Leaked withheld modern Latin lexical variants + unverified `2002/2008` claims:**
    - `sections/30-comentario-detallado.tex:222`: `"—a diferencia de la recensión moderna, que omite tua gratia largiente—"` and `"—con Domini nostri Iesu Christi y pertinere, frente a las voces modernas Redemptoris nostri y pervenire—"`
    - `sections/90-alcance.tex:6`: `"Sus diferencias textuales respecto a las recensiones de 2002/2008 —como la cláusula tua gratia largiente en la antigua ofrenda del Veronense y las voces Domini nostri Iesu Christi y pertinere en su oración después de la Comunión—"`
    - `propers/verified.md:27, 30`: `"incluye tua gratia largiente, suprimido en 2002/2008"` and `"lee Domini nostri Iesu Christi y pertinere, distintos de las formas modernas (Redemptoris nostri, pervenire)"`
    - `research/context.md:15-16`: `"En la recensión moderna (2002/2008) se suprime la cláusula tua gratia largiente"` and `"La recensión moderna sustituye Domini nostri Iesu Christi por Redemptoris nostri y pertinere por pervenire"`
  - **Overly close clause-by-clause paraphrases of withheld prayers:**
    - `sections/20-textos-senalados.tex:29` (Collect): `"aludiendo a la claridad que ilumina esta noche santísima y pidiendo alcanzar en el cielo el gozo pleno del misterio reconocido aquí en la fe."`
    - `sections/20-textos-senalados.tex:79` (Prayer over the Offerings): `"presenta a Dios Padre la ofrenda festiva de esta noche, pidiendo que la celebración eucarística configure a la asamblea con Aquel en quien nuestra naturaleza humana permanece unida a Dios."` (tracks `hodiernae festivitatis oblatio ... in illius inveniamur forma, in quo tecum est nostra substantia` clause by clause)
    - `sections/20-textos-senalados.tex:98` (Prayer after Communion): `"suplica al Señor nuestro Dios que, al celebrar gozosamente el nacimiento del Redentor, una conducta digna nos conduzca a compartir su comunión eterna."` (tracks `qui Nativitatem Redemptoris nostri nos frequentare gaudemus, dignis conversationibus ad eius mereamur consortium pervenire` clause by clause, including the modern 2002 substitutions *Redentor* / *conduzca*)
- **Policy & source proof on disk:**
  - `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md` (the canonical shared formulary owner) does **not** record those Night lexical variants (`tua gratia largiente`, `Redemptoris nostri`, `pervenire`). Under `guidance/liturgy/postconciliar-propers.md:530`, the shared owner *"alone carries the formulary evidence, and is an explicit dependency, while the leaf restates none of it."*
  - Those lexical comparisons originate in `src/sources/inventories/postconciliar-proper-translations-v1.toml:4205-4252, 7214-7228`, which is **omitted** from `research/review-dependencies.toml`!
  - Worse, `postconciliar-proper-translations-v1.toml:7219` explicitly warns that `"The comparison is bounded to the directly inspected secondary digitally typeset 2002 reproduction; printed-2002 fidelity and correspondence to 2008 remain unresolved."` Asserting these substitutions for `"2002/2008"` therefore states an unverified claim as fact.
  - Under `guidance/liturgy/postconciliar-propers.md:173-174, 223-224`, withheld orations receive only their attested Latin incipit and a high-level description of what they ask, never close clause-by-clause paraphrase or lexical reconstruction of withheld modern text.
- **Concrete fix:**
  1. Remove the withheld modern lexical variants (`Redemptoris nostri`, `pervenire`, `"suprimido en 2002/2008"`) from `sections/30-comentario-detallado.tex:222`, `sections/90-alcance.tex:6`, `propers/verified.md:27, 30`, and `research/context.md:15-16` (and `source-bindings.toml:423`). State simply that the sixth-century *Veronense* and eighth-century *Hadrianum* prayers are historical antecedents distinct from the withheld modern redactions of the *Missale Romanum* and *Misal Romano* (without quoting withheld modern replacements or claiming 2008 collation outside the shared owner). If any divergence record from `postconciliar-proper-translations-v1.toml` is kept in research notes, declare `src/sources/inventories/postconciliar-proper-translations-v1.toml` in `research/review-dependencies.toml` and preserve its `2008 unresolved` boundary.
  2. Rewrite `sections/20-textos-senalados.tex:29, 79, 98` at the same safe, thematic level already achieved in `sections/10-apertura.tex:17, 23, 26` — stating the liturgical function and general theological petition (e.g., for the Offerings: *"presenta al Padre los dones de la fiesta nocturna en torno al intercambio eucarístico que une nuestra humanidad a Cristo"*; for After Communion: *"pide que la celebración navideña del altar fructifique en una vida cristiana digna ordenada a la comunión eterna con Cristo"*) without mirroring the Latin clauses or modern lexical variants.

---

## Important Findings (`I1`–`I10`)

### I1. Wrong printed page number for *Sacramentarium Gregorianum Hadrianum* (`p. 67` PDF page cited as printed `p. 9`) across 7 files

- **Locations:**
  - `research/source-bindings.toml:415` (`context` says `ed. Wilson 1915, p. 67`, directly contradicting its own `loci` on line 412: `printed 9`!)
  - `research/context.md:13` (`ed. H. A. Wilson, 1915, p. 67`)
  - `sections/30-comentario-detallado.tex:34` (`ed.~H.~A.~Wilson, 1915, p.~67`)
  - `sections/90-alcance.tex:6` (`ed.~H.~A.~Wilson, 1915, p.~67`)
  - `sections/95-referencias.tex:8` (`ed.~H.~A.~Wilson, Londres, 1915, p.~67`)
  - `sections/synthesis/40-comentario.tex:99` (`ed.~Wilson, p.~67`)
  - `sections/synthesis/90-aparato.tex:14` (`ed.~Wilson, 1915, p.~67`)
- **Proof on disk:** `passage.catholic-church.sacramentarium-gregorianum-hadrianum.wilson-1915.english-completion-20261029-postconciliar-phase3-temporal-nativity-night-collect-all-1-source.toml` records `locus = "... printed 9"` and `artifact_page_ranges = [[67, 67]]`. Page 67 is the **PDF page** (after Wilson's Roman-numeral introduction); printed page 67 of Wilson 1915 is in Lent/Holy Week, not Christmas!
- **Concrete fix:** Replace `p. 67` / `p.~67` with **`p. 9`** / **`p.~9`** (or `p. 9 [PDF p. 67]` in `source-bindings.toml` / `context.md`) in all seven files.

---

### I2. Uncorrected DjVuTXT OCR layers quoted for St. Leo (`PL 54`) and St. Bede (`PL 92`) without page-image verification + inaccurate `PL 54` column spans

- **Locations:**
  - `research/source-bindings.toml:617` (`artifact.bede.in-lucae-evangelium-expositio.latin-migne-pl92-1862.ia-djvu-text-2681d6ae`, without binding `ia-pdf-832f5281`)
  - `research/source-bindings.toml:752` (`artifact.jacques-paul-migne.patrologia-latina-volume-54.1881-paris-garnier.ia-djvu-text-581056f8`, without binding `ia-pdf-c8a9f9ec`)
  - `sections/60-interpretacion-pedagogia-de-la-gracia.tex:20`, `sections/synthesis/40-comentario.tex:91`, `research/renderings.toml:396`: cite `Sermo XXI, 3` as **`PL 54, col. 192--194`**
  - `sections/95-referencias.tex:9`: cites `Sermones XXI, 1--3; XXII, 1--2` as **`PL 54, col. 190--195`**
- **Proof on disk:**
  - Both `ia-djvu-text-2681d6ae/artifact.toml` (Bede) and `ia-djvu-text-581056f8/artifact.toml` (Leo) explicitly warn that the DjVuTXT file is uncorrected OCR and state: *"Wording quoted from it must be collated against the page images of `ia-pdf-832f5281` / `ia-pdf-c8a9f9ec`."* Indeed, Bede's DjVuTXT is heavily garbled (`oinalis auro straio- rii<`, `llerodi`, `533` for `335`).
  - Direct verification in `patrologiaecursu0054mign_djvu.txt` shows **`Sermo XXI, 3` ends at the top of col. 193** (`SERMO XXII` begins on **col. 193**, and `Cap. I` is **col. 194**; `Cap. II`, containing `invisibilis in suis, visibilis factus est in nostris`, spans **col. 195–196**). Thus `col. 192--194` spills into `Sermo XXII`, and `col. 190--195` truncates `Sermo XXII, 2` before col. 196.
- **Concrete fix:**
  1. Verify the quoted wording of Bede (`Lc 2:7 primogenitus`, `Lc 2:12`, `Lc 2:14 Herodes`) and Leo (`Serm. XXI, 1–3`, `XXII, 2`, `LIV, 4`) against the tracked PDF facsimiles (`ia-pdf-832f5281` and `ia-pdf-c8a9f9ec`) and bind those PDF artifacts in `research/source-bindings.toml`.
  2. Correct `Sermo XXI, 3` from `col. 192--194` to **`col. 192--193`** in `sections/60:20`, `sections/synthesis/40:91`, and `research/renderings.toml:396`, and update `sections/95-referencias.tex:9` from `col. 190--195` to **`col. 190--196`** (and `source-bindings.toml:754` loci to include `column-193`, `column-195`, `column-196`).

---

### I3. Quotation-boundary and rendering-metadata inaccuracies (`cyril-jn-1-9`, `zacynthius-079-1-2`, `augustine-ps-95-14`)

- **Locations:**
  - `sections/30-comentario-detallado.tex:251` and `sections/synthesis/40-comentario.tex:108` (`cyril-jn-1-9`): `"En todos, pues, plantó su tienda el Verbo por medio de uno solo, para que todos, contenidos en Él, seamos reconciliados con el Padre en un solo cuerpo."`
  - `research/renderings.toml:351-358` (`zacynthius-079-1-2`): binds only `original_source_id = "...scholium-079-1"` while quoting both `079-1` and `079-2`.
  - `sections/synthesis/40-comentario.tex:81` (`augustine-ps-95-14`): label reads `Enarrationes in Psalmos 95 (96), 2 y 14`, but the quoted text contains **only §14** (nothing from §2).
- **Proof on disk:**
  - In `passage.cyril-of-alexandria.commentary-on-john.2026-sophia-scriptura-pg73-74-greek.book-01-john-01-14-15`, `Ἐν πᾶσι τοιγαροῦν ὁ Λόγος ἐσκήνωσε δι᾽ ἑνὸς` and `ἵνα πάντας ἔχων ἐν ἑαυτῷ, ἀποκαταλλάξῃ πάντας ἐν ἑνὶ σώματι πρὸς τὸν Πατέρα` are separated by ~120 words and a new sentence (`σκηνοῖ δὲ ὁ Λόγος ἐν πᾶσιν...`), yet the block joins them with no `[\dots]` ellipsis and changes Cyril's 3rd-person `πάντας` ("reconcilie a todos") into 1st-person plural (`seamos reconciliados`).
- **Concrete fix:**
  1. Insert `[\dots]` between the two non-adjacent clauses in `cyril-jn-1-9` (`sections/30:251` and `synthesis/40:108`) and translate Cyril's actual syntax faithfully (`"para que, teniéndonos/teniendo a todos en sí mismo, reconcilie a todos con el Padre en un solo cuerpo"`).
  2. Split `zacynthius-079-1-2` into two renderings (`zacynthius-079-1` and `zacynthius-079-2`) so each `original_source_id` points accurately to its passage witness.
  3. Change the label at `sections/synthesis/40-comentario.tex:81` from `95 (96), 2 y 14` to **`95 (96), 14`**.

---

### I4. Unused reference entries and unbound/unlisted cited loci across all three standalone editions

- **Locations:**
  - **`main` (`sections/95-referencias.tex` vs body):**
    - `95-referencias.tex:7` lists `Tit 2, 11-15` under Scripture, though the body never cites `Tit 2, 15` as a Scripture passage (only Ambrosiaster's commentary covers `2, 11-15`).
    - `95-referencias.tex:9` lists `San Cirilo de Alejandría, Commentarius in Isaiam I, 5, 18 y 20--22`, `San Ambrosio ... II, 36--39 y 41`, and `San León Magno, Sermones ... XXII, 1--2` — **`I, 5, 18`**, **`II, 39`**, and **`Sermo XXII, 1`** are never cited anywhere in `main`.
    - Conversely, `sections/40-interpretacion-luz-y-rey.tex:16` cites `San Agustín ... sobre el Salmo 95 (PL 37, §§2--6 y 14)` (specifically summarizing §6's *"omnes dii Gentium daemonia / Dominus autem caelos fecit"*), yet neither `research/source-bindings.toml:529` (`loci = ["95.2", "95.9", "95.14"]`) nor `sections/95-referencias.tex:9` (`§§2, 9 y 14`) binds or lists `§§3–6`.
  - **`synthesis` (`sections/synthesis/90-aparato.tex` vs body):**
    - `synthesis/90-aparato.tex:14` lists `CIC (1983, cc. 905, 1246, 1251)` — **`c. 905` is never mentioned anywhere in `synthesis`**.
    - `synthesis/90-aparato.tex:15` lists `San Cirilo ... In Isaiam I, 5, 18 y 20--22` and `San Ambrosio, In Lucam II, 36--39 y 41` — neither **`I, 5, 18`** nor **`II, 39`** is cited anywhere in `synthesis`.
    - `synthesis/30-temas.tex:33` and `synthesis/90-aparato.tex:15` list Augustine `Enarr. in Ps. 95, §§2, 9 y 14`, but **`§9`** (offering of the contrite heart in the courts) is never explained in `synthesis`.
  - **`homily` (`sections/homily/90-nota.tex` vs `10-homilia.tex`):**
    - `homily/90-nota.tex:16` lists **`San Ireneo de Lyon, Contra las herejías V, Prefacio`**, which is never mentioned or quoted in `homily/10-homilia.tex` (nor even in `homily/90-nota.tex:9`).
    - `homily/90-nota.tex:16` lists `Cornelio a Lápide, In Titum 2, 11-13` without listing St. Bernard (whose triad `sobrie/iuste/pie` Lapide transmits and which `10-homilia.tex:18` uses).
- **Why automated preflight missed this:** `references-used` exited `0` only because each reference list packs 10–20 works into 2–5 giant `\item` paragraphs (see `P5`), masking individual unused works/loci from work-level matching. Under `guidance/liturgy/propers-three-documents.md:632-641`, every locus named in a study's `Referencias` must actually be used in that document.
- **Concrete fix:** Remove every uncited locus (`Cyril I, 5, 18`, `Ambrose II, 39`, `Leo XXII, 1`, `Tit 2, 15` in Scripture bullet; `CIC c. 905` and Augustine `§9` in `synthesis`; unused `San Ireneo` in `homily`), and bind/list Augustine `Enarr. in Ps. 95 (96), §6` (or `§§2--6, 9 y 14`) honestly in `source-bindings.toml:529` and `95-referencias.tex:9` to match `40-interpretacion-luz-y-rey.tex:16`.

---

### I5. Missing dual psalm numbering (`Sal 95 (96)`) in six reader-facing loci

- **Locations:**
  1. `sections/30-comentario-detallado.tex:90`: `\work{Enarr. in Ps.} 95, §9`
  2. `sections/40-interpretacion-luz-y-rey.tex:16`: `sobre el Salmo~95 (PL~37, §§2--6 y 14)`
  3. `sections/60-interpretacion-pedagogia-de-la-gracia.tex:14`: `\work{Enarrationes in Psalmos} 95, §§2, 9 y 14`
  4. `sections/60-interpretacion-pedagogia-de-la-gracia.tex:14`: `Sal 95, 13, PG~80`
  5. `sections/synthesis/30-temas.tex:33`: `\work{Enarrationes in Psalmos} 95, §§2, 9 y 14`
  6. `sections/synthesis/90-aparato.tex:15` (two instances): `\work{Enarr. in Ps.} 95, §§2, 9 y 14` and `\work{In Ps.} 95, 13`
- **Rule:** `workflows/fragments/proper-study/spanish-authoring-es.md:26` and `review-es.md:67` require dual psalm numbering (*Sal 95 (96)*) throughout reader-facing Spanish prose and patristic citations (and `research/production-review.md:36` explicitly claims *"numeración doble de salmos en toda cita patrística"*).
- **Concrete fix:** Add `(96)` (or `[96]` inside parentheses) at all six locations above.

---

### I6. Banned Spanish AI clichés and internal audit/collation jargon in reader-facing prose

- **Locations:**
  - **Explicitly banned Spanish AI metaphors** (`workflows/fragments/proper-study/spanish-authoring-es.md:38-49`, `review-es.md:22-27`):
    - `sections/30-comentario-detallado.tex:38`: **`pórtico`** (`"el pórtico profético de la noche de Navidad"`)
    - `sections/30-comentario-detallado.tex:169`: **`teje`** (`"san Beda teje la letanía de las antítesis salvíficas"`)
    - `sections/50-interpretacion-casa-del-pan.tex:14`: **`contrapunto`** (`"prolonga ese contrapunto"`)
    - `sections/synthesis/40-comentario.tex:5`: **`entrelazan`** (`"se entrelazan alrededor de cuatro preguntas concretas"`)
    - Recurring `sella` / `cierra el círculo` / `cierra el recorrido` closure clichés: `sections/60:18`, `sections/synthesis/30:36`, `sections/synthesis/40:35, 101, 115`.
  - **Internal audit/repository/collation jargon in reader body prose** (`spanish-authoring-es.md:59-67`, `review-es.md:28-35`):
    - `sections/10-apertura.tex:15` and `sections/20-textos-senalados.tex:4`: **`cuerpo latino colacionado`** and **`conforme al registro compartido del propio de la Natividad`**
    - `sections/20-textos-senalados.tex:11`: **`proyección editorial de la Vulgata Clementina registrada en el documento compartido del propio de Navidad`**
- **Concrete fix:** Replace each banned cliché and audit term with plain, classic Catholic Spanish:
  - `30:38`: `"por qué abre la proclamación profética de la noche de Navidad"`
  - `30:169`: `"san Beda despliega la serie de antítesis salvíficas"`
  - `50:14`: `"prolonga ese contraste"`
  - `synthesis/40:5`: `"confluyen en torno a cuatro preguntas concretas"`
  - `10:15`, `20:4, 11`: `"único texto latino en dominio público de esta Misa"` / `"tomado de la Vulgata Clementina"` (leaving registry/shared-owner collation language strictly in `instance/manifest.md` and `propers/verified.md`).

---

### I7. Incomplete CC BY-SA 4.0 credit on Swete (`First1KGreek`), imprecise license/catena note on Athanasius `PG 27`, and uncited Latin *Communicantes* phrase in `instance/manifest.md`

- **Locations:**
  - `sections/95-referencias.tex:7`, `sections/synthesis/90-aparato.tex:13`, `sections/homily/90-nota.tex:15`: Swete LXX credit names only `Open Greek and Latin / First1KGreek` (`CC BY-SA 4.0`).
  - `sections/95-referencias.tex:9`, `sections/synthesis/90-aparato.tex:15`, `sections/homily/90-nota.tex:16`, `research/scope.md:24`: Athanasius `Expositiones in Psalmos` (`PG 27`) is credited as `Sophia Scriptura, CC0 1.0`.
  - `instance/manifest.md:59`: prints Latin `*noctem sacratissimam celebrantes*` for the modern proper *Communicantes* without citing a public-domain witness (and the shared owner does not print that Latin phrase).
- **Proof on disk:**
  - `src/sources/works/henry-barclay-swete/.../artifact.toml` and `THIRD_PARTY.md` credit **Harvard College Library** (digital publisher) and **Digital Divide Data** (OCR correction/TEI encoding) under `CC BY-SA 4.0` (Open Greek and Latin / First1KGreek).
  - `artifact.athanasius.expositiones-in-psalmos.2026-sophia-scriptura-pg27-greek.../artifact.toml` has `rights_status = "public-domain"` (Bavarian State Library OCR of Migne PG 27; only Sophia Scriptura's structured metadata/markup is CC0 1.0), and its `edition.toml` explicitly flags that *Expositiones in Psalmos* in PG 27 is a **compiled catena** containing Eusebius, Origen, and later material alongside Athanasius.
  - `Communicantes et noctem sacratissimam celebrantes` is attested verbatim in the public-domain *Sacramentarium Gregorianum Hadrianum* (Wilson 1915, printed p. 10), so it is not withheld modern composition — it merely needs to be attributed to its public-domain *Hadrianum* witness (or kept purely descriptive in `instance/manifest.md:59`).
- **Concrete fix:**
  1. Add `Harvard College Library / Digital Divide Data` to Swete's CC BY-SA 4.0 attribution in all three `Referencias` lists.
  2. Note concisely in `research/scope.md` and `sections/90-alcance.tex` (and `95-referencias.tex:9`) that Migne `PG 27` (`Expositiones in Psalmos`, dominio público; estructurado por Sophia Scriptura, CC0 1.0) transmits a traditional catena under St. Athanasius's name.
  3. In `instance/manifest.md:59`, either remove the Latin phrase `*noctem sacratissimam celebrantes*` (matching the shared owner's purely descriptive *"Communicantes propio de Navidad"*) or explicitly cite its public-domain historical witness (*Hadrianum*, Wilson 1915, p. 10).

---

### I8. First-use acronym expansion gaps in standalone `main`, `synthesis`, and `homily`

- **Locations:**
  - **`main`:** `CC BY 4.0` first appears unexpanded in `sections/30-comentario-detallado.tex:165` (`spanishwitness` label), before being expanded in `sections/95-referencias.tex:7`. `CC BY-SA 4.0` first appears unexpanded at `sections/30-comentario-detallado.tex:226`, before being expanded in `sections/90-alcance.tex:8`.
  - **`synthesis`:** `CC BY 4.0` first appears unexpanded at `sections/synthesis/40-comentario.tex:31` (expanded only at `90-aparato.tex:13`), and `CC BY-SA 4.0` first appears unexpanded at `sections/synthesis/40-comentario.tex:59` (expanded only at `90-aparato.tex:7`).
  - **`homily`:** `CC0 1.0` appears at `sections/homily/90-nota.tex:15` slightly before `Creative Commons` is spelled out later in the same bullet.
- **Concrete fix:** Expand `Creative Commons Atribución 4.0 Internacional (CC BY 4.0)` and `Creative Commons Atribución-CompartirIgual 4.0 Internacional (CC BY-SA 4.0)` at their first occurrence in `main` (`30:165`, `30:226`) and `synthesis` (`40:31`, `40:59`), and write `dedicación al dominio público Creative Commons CC0 1.0` at `homily/90-nota.tex:15`.

---

### I9. Pronoun-register shift (`tú`/`ustedes`) inside `own-rendering` block `ambrose-lc-2-36-38` and inconsistent singular/plural policy across `own-rendering` blocks

- **Locations:**
  - `sections/30-comentario-detallado.tex:156` (`ambrose-lc-2-36-38`): `"Nada temas en este censo de terrible, nada duro, nada triste: solo la fe sella a cada uno. ¿Quieren escuchar quiénes son los censores de Cristo?"`
  - Compare `sections/30-comentario-detallado.tex:184` / `sections/synthesis/40-comentario.tex:54` (`ambrose-lc-2-41`): converts Ambrose's 2nd-person singular `ut tu` to plural `ustedes` (`"para que cada uno de ustedes pueda llegar a ser adulto perfecto… para que estén en el altar"`), while `zacynthius-079-1-2` (`30:200`), `augustine-tract-2-16` (`30:239`), `cyril-jn-1-9` (`30:251`), and `leo-serm-21-3` (`60:21`) preserve the original Latin/Greek 2nd-person singular (`tú`).
- **Proof on disk:** In Ambrose `In Lucam II, 37` (`passage.ambrose...2-36`), **both** verbs are 2nd-person singular: `nihil hic terribile uerearis` ("Nada temas") and `uis audire qui sint Christi censitores?` ("¿Quieres escuchar...?"). Switching from singular `temas` to plural `Quieren` in two adjacent sentences of one quotation breaks internal voice consistency.
- **Concrete fix:** Keep singular `¿Quieres escuchar quiénes son los censores de Cristo?` in `ambrose-lc-2-36-38` (matching `Nada temas` and Ambrose's singular `uis`), and adopt one consistent policy across `own-rendering` blocks: preserve 2nd-person singular `tú` where the Latin/Greek Father addresses an individual singular interlocutor (`ambrose-lc-2-36-38`, `ambrose-lc-2-41` [`ut tu` -> `"para que tú..."`], `leo-serm-21-3`, `augustine-tract-2-16`, `zacynthius-079-1-2`), and use `ustedes` wherever the original addresses hearers in the plural (`chrysostom-tit-5-grace`, `augustine-ps-95-2`).

---

### I10. Homily craft, attribution, and modern-Lectionary echo fixes (`sections/homily/10-homilia.tex`)

- **Locations:**
  1. `sections/homily/10-homilia.tex:18`: `"¿Por qué la Iglesia nos habla de conversión, de sobriedad y de juicio precisamente en la noche del nacimiento de Jesús? San Juan Crisóstomo respondía con enorme claridad al comentar estas palabras de san Pablo."` — This is a rhetorical Q&A transition (contradicting `research/production-review.md:50`, which claims *"sin bloques de preguntas y respuestas retóricas"*).
  2. `sections/homily/10-homilia.tex:18`: `"Nos enseña a vivir con sobriedad en nuestro propio corazón —y Crisóstomo recordaba que la sobriedad nos libera tanto de la codicia y del apego desordenado al dinero como de los pecados de la carne—, a obrar con justicia hacia el prójimo y a caminar con piedad filial delante de Dios."` — Direct verification of Chrysostom `Hom. in Titum V` (`PG 62`) confirms he teaches that *sophrosýne* combats both greed and impurity, **not** the three-part mapping (`self / neighbor / God`), which comes from **St. Bernard via Cornelius a Lapide** (`In Titum 2, 11-13`). Weaving that triad into Chrysostom's paragraph implicitly credits Chrysostom with Bernard's schema while `homily/90-nota.tex:16` lists Lapide without naming Bernard.
  3. `sections/homily/10-homilia.tex:22`: `"y el ejército celestial cantó paz en la tierra a los hombres que Dios ama."` — While indirect speech (not inside `«...»`) and faithful in sense to `εὐδοκίας` (`rāṣôn`), *"paz en la tierra a los hombres que Dios ama"* closely echoes modern copyrighted Spanish *Leccionario* / *Misal* (*Gloria*: *"a los hombres que ama el Señor"*) rather than Torres Amat (*"de buena voluntad"*) or neutral explanatory phrasing.
- **Concrete fix:**
  1. Recast line 18 declaratively without a rhetorical Q&A turn: `"Al comentar estas palabras de san Pablo, san Juan Crisóstomo explicaba con enorme claridad por qué la Iglesia nos habla de conversión, de sobriedad y de juicio en la noche misma del nacimiento de Jesús."`
  2. Keep the parenthetical clearly Chrysostom's, and either attribute the three-part ordering cleanly in `homily/90-nota.tex:16` (listing St. Bernard via Cornelius a Lapide) or avoid phrasing it as part of Chrysostom's own sentence.
  3. Change `"paz en la tierra a los hombres que Dios ama"` at line 22 to `"paz en la tierra a los hombres que acogen el beneplácito divino"` (or `"a los hombres de buena voluntad, amados gratuitamente por Dios"`), staying safely clear of modern Spanish *Leccionario*/*Misal* phrasing while keeping spoken word count within 1,450–1,650 words and updating the exact count in `homily/90-nota.tex:7` and `production-review.md:50`.

---

## Minor / Polish Findings (`P1`–`P5`)

### P1. Duplicate-word typo `como como` in two reader-facing files and `research/interpretations.md`

- **Locations:**
  - `sections/40-interpretacion-luz-y-rey.tex:14`: `"tanto como la cruz que Cristo cargó como como la fortaleza del brazo divino"`
  - `sections/synthesis/40-comentario.tex:23`: `"tanto como la cruz portada como como el brazo divino"`
  - `research/interpretations.md:17`: `"como como"`
- **Concrete fix:** Change to `"tanto la cruz que Cristo cargó como la fortaleza del brazo divino"` (`40:14`) and `"tanto la cruz portada como el brazo divino"` (`synthesis/40:23`, and repair `interpretations.md:17`).

### P2. Typographic mismatch describing Torres Amat's `PARVULITO` emphasis

- **Locations:** `sections/20-textos-senalados.tex:34` and `sections/synthesis/40-comentario.tex:23` write `imprime \textsc{parvulito} en mayúsculas` (rendering small caps in prose while calling it all-caps, whereas the `ta-is-9-2-7` block prints `PARVULITO` in all caps).
- **Concrete fix:** Write either `imprime «PARVULITO» en mayúsculas` or `imprime \textsc{parvulito} en versalitas` consistently.

### P3. Closer Latin nuance on `iniuriis tuis` in `ambrose-lc-2-41`

- **Location:** `sections/30-comentario-detallado.tex:184` and `sections/synthesis/40-comentario.tex:54`: `Plus ergo debeo, Domine Iesu, iniuriis tuis…` rendered as `"Más debo, por tanto, Señor Jesús, a tus humillaciones…"`.
- **Concrete fix:** `"a tus afrentas"` (or `"a tus injurias"`) keeps closer to Ambrose's legal/passion term `iniuriis` and harmonizes with `afrentas` (`contumeliis`) in `leo-serm-54-4` (`30:234`).

### P4. Explicit Spanish note on English chronology corpus entries in `95-referencias.tex`

- **Location:** `sections/95-referencias.tex:11` (`Fuentes de cronología bíblica`) lists English reference works (*The Catholic Encyclopedia*, *Douay-Rheims*, *New American Bible, Revised Edition*).
- **Concrete fix:** Add one parenthetical clause (`"procedentes del corpus cronológico compartido del proyecto, actualmente en inglés"`) matching the notice already generated in `generated/scriptural-date-location.tex:9`.

### P5. Dense multi-work `\item` bullets in all three `Referencias` lists

- **Locations:** `sections/95-referencias.tex:6-12`, `sections/synthesis/90-aparato.tex:12-16`, `sections/homily/90-nota.tex:14-17`.
- **Concrete fix:** Break the single giant `Padres de la Iglesia` bullet into per-author or smaller sub-bullets; this improves reader scanability and allows `tools/tpt check-content-preflight --check references-used` to verify each author's loci individually.

---

## Mandatory Cold-Review Protocol Checks (`guidance/liturgy/propers-three-documents.md`)

### 1. Consequential textual-difficulty test against cited primary witnesses
- **`Sal 2, 7` (*hodie*):** Verified directly against Athanasius `PG 27` (`ei` = eternal generation; `hodie` = temporal birth in the flesh) and Hilary `CSEL 22` (`2.23`, `2.27`, `2.30` — citing `Hch 13, 33`, `hodie` = Resurrection). Reasoning accurately preserved and contrasted without artificial harmonization.
- **`Is 9, 3` (*ketib/qere*) & `Is 9, 6` (six Hebrew titles vs. LXX):** Verified against Jerome `In Isaiam III` (`PL 24` — `in abscondita manu` verified with zero invented Midianite details; six separated Hebrew titles `Phele, Ioes, El, Gibbor...`) and Cyril `In Isaiam I, 5, 20–22` (`PG 70` — `paidíon` vs. Manichaeans/Docetists; LXX `Μεγάλης βουλῆς ἄγγελος`). Accurately developed.
- **`Tit 2, 11–14` (`ἐπεφάνη`, `παιδεύουσα`, Granville Sharp article, `περιούσιον`/`segullāh`):** Verified against Chrysostom `Hom. in Titum V` (`PG 62`), Jerome `In Titum 2, 12` (`PL 26`), Ambrosiaster `PL 17`, and Cornelius a Lapide (`Lapide.org`). Reasoning solid; minor homily attribution overlap noted in `I10`.
- **`Lc 2, 1–14` (`primogenitum`, `φάτνη`, `077-1`, `078-2`, `εὐδοκίας` vs. `εὐδοκία`):** `078-2` (abolition of Eve's curse strictly as childbirth into death, not speculative absence of physical pain) and Lapide `Lc 2, 14` (`rāṣôn`, bipartite genitive vs. Byzantine tripartite nominative) verified verbatim and accurately argued; **failed** on `077-1` `α̅ν̅ω̅` (`B4`).

### 2. Concise-study standalone recovery & physical pagination check
- **Standalone recovery:** Reading `sections/synthesis/30-temas.tex` and `40-comentario.tex` alone cleanly recovers all three interpretive lanes' distinct controlling questions, textual mechanisms, and patristic contrasts, genuinely interleaved across four cross-proper questions rather than sequential lane recaps.
- **Physical pagination & prose density:** Verified `zref` markers in `10-inventario.tex` + `20-panorama.tex` (four senses `Literal`, `Alegórico`, `Moral`, `Anagógico`), `generated/scriptural-date-location-page.tex` (p. 2), `30-temas.tex` (all prose paragraphs ≤ 101 words, ≤ 2 consecutive prose paragraphs before a bulleted callout), and `40-comentario.tex` (p. 5+); `production-review.md` records compiled `synthesis.pdf` at 11 pages matching `interpretive-pagination-v1`.

### 3. Concise-study generated Date & Location table lookup test
Verified concrete passage-to-occurrence/place/date lookups directly on `research/chronology-inputs.toml`, `research/chronology-annotations.tex`, `research/chronology-table.tex`, and `generated/scriptural-date-location.tex`:
- **First Reading (`Isaiah 9:2-7`, `system = "vulgate"`):** Maps cleanly to *Traditional attribution: Isaiah's ministry; Judah and Jerusalem* → `B.C. 740–701` (preferred; *Catholic Encyclopedia* Vol. 8, 1910).
- **Responsorial Psalm (`Psalm 96:1-2a, 2b-3, 11-12, 13`, `system = "hebrew"`):** Rendered with explicit dual numbering `Ps. 95:1--3 / 11 / 12--13 (Vg.; Heb. 96)`, clearly keeping distinct *Traditional attribution* (David's reign, Hebron/Jerusalem, `c. 1055–1015 B.C.`, disputed), *Superscription setting* (second Temple by Zorobabel, Temple at Jerusalem, `B.C. 537`, preferred), *Composition* (`Before c. 165 B.C.`), and *Prophetic referent* (Nativity of Our Lord, Bethlehem, `Proposals span c. B.C. 7–3`, disputed).
- **Gospel (`Luke 2:1-14`) & Gospel Acclamation (`Luke 2:10-11`):** Keep *Narrated event* (`Proposals span c. B.C. 7–3`, disputed) visibly separate from *Composition* (`c. A.D. 70` vs. *Before Acts and the end of Paul's Roman imprisonment*, PCB 1912, disputed).
- **Second Reading (`Titus 2:11-14`) & Communion Antiphon (`John 1:14`):** Cleanly resolved (`A.D. 66` preferred; `John` Ephesus traditionally `c. A.D. 90–100` / `A.D. 96–100` disputed, final formation `A.D. 90–100` preferred). **Lookup outcome: PASS.**

---

## Verification Ledger — Audited Items Confirmed Clean (Do Not Regress During Repair)

- **Attested Latin incipits & conclusions (`src/sources/calendars/postconciliar/propers.yaml`):** `Dominus dixit ad me` (only public-domain Latin body printed), `Gaudeamus omnes in Domino` (`Vel`), `Deus, qui hanc sacratissimam noctem` (`Qui tecum`, IGMR 54), **`Grata tibi sit, Domine`** (zero instances of `Accepta`; `Qui vivit et regnat in saecula saeculorum`, IGMR 77), `Verbum caro factum est`, `Da nobis, quaesumus, Domine Deus noster` (`Qui vivit et regnat in saecula saeculorum`, IGMR 89), Prefaces I–III (PE IV excluded, IGMR 365d), Solemn Blessing n. 2 (IGMR 90).
- **Calendar, canon law, and offline boundaries:** Exact verbatim `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` output (`ranked: false`, `appointed: null`) in `instance/manifest.md:41`; `complementary-norm-canon-1246` strictly `role = "lead"` and `states = ["cataloged"]`; holy day of obligation (`CIC 1983 c. 1246 §1`, `USCCB Liturgical Calendar 2027 pp. 15–17`) and Friday abstinence lifted by solemnity (`CIC c. 1251`); Mexican *Leccionario* psalm caveat and offline `bible.usccb.org/es/bible/lecturas/122526.cfm` limit accurately recorded.
- **Torres Amat biblical text verbatim fidelity:** All 7 Scripture blocks (`ta-sal-2-7`, `ta-is-9-2-7`, `ta-sal-95-1-13`, `ta-tit-2-11-14`, `ta-lc-2-10-11`, `ta-lc-2-1-14`, `ta-jn-1-14`) match the tracked Emendatio TSV files verbatim, and all italic translator glosses (including `Lc 2, 2` `"que despues fué"` and `Sal 95 [96], 13` `"gobernar"`) are explicitly audited.
- **Zero English-mediated patristic translations:** All 39 `own-rendering` blocks were audited directly against tracked Greek/Latin originals on disk (`PG 27`, `CSEL 22`, `PL 24`, `PG 70`, `PL 183`, `PL 37`, `PG 80`, `PG 62`, `PL 17`, `Lapide.org`, `PL 26`, `PL 76`, `CSEL 32/4`, `PL 92`, *Codex Zacynthius* Greek, `PL 54`, `PL 35`, `PL 38`, `PG 73–74`, `PG 59`), with St. Leo `Serm. LIV, 4` explicitly identified as a Passion sermon and Theodoret restricted exclusively to `Sal 95 (96), 13` with the Constantinople II (553) note.
- **Pure Postconciliar Spanish (`es-US`) & Homily baseline:** Zero *vosotros*/*vuestro*/*os* in authored prose or `own-rendering` blocks; zero 1962 Mass-part leakage (`poscomunión`, `secreta`, `introito`, `epístola`); zero interpretive-lane `lectura` collisions; `homily/10-homilia.tex` exact spoken word count **1,577 words** (matches `90-nota.tex:7` and `production-review.md:50`), zero lectern imperatives (`Escuchen`, `Miren`, `Fíjense`, `Piensen`), zero life-inventory lists, zero Communion-in-the-hand assumption, and zero modern Spanish Scripture or Embolism quotations inside `«...»`.
- **Mechanical gates (re-verified read-only):** `tools/check-proper-components` (`exit 0`) and `tools/tpt check-content-preflight` across `--edition leaf`, `research`, `synthesis`, and `homily` (all `exit 0`).
