# Cold Review and Remediation Record: Two Missals, One Sacrifice

- **Publication Leaf:** `gemini/liturgy/roman-rite/comparative/two-missals-one-sacrifice`
- **Review Date:** `2026-12-03`
- **Initial Independent Blind-Reader Verdict:** **REVISE (BLOCKING FINDINGS)** — 8 blocking findings (`BLK-001`–`BLK-008`) and 8 advisories (`ADV-001`–`ADV-008`)
- **Post-Remediation Status:** All 8 blocking findings and all 8 advisories resolved and re-verified across schema, preflight, web-edition, and print PDF gates.

---

## 1. Blocking Findings Remediated (`BLK-001`–`BLK-008`)

### `BLK-001` — Verbatim Copyrighted ICEL 2010/2011 English Phrases and Close Restricted Echoes
- **Finding:** Verbatim copyrighted ICEL 2010/2011 Order of Mass, Eucharistic Prayer, and GIRM English phrases appeared in `sections/03-synoptic-order-of-mass.tex` (lines 130, 132, 153, 155, 162, 163, 170, 174, 180) and `sections/04-lectionary-calendar-posture-language.tex` (line 31), alongside close echoes of restricted Vatican English in `sections/01-one-sacrifice.tex` (line 33, *Sacrosanctum Concilium* n. 47) and `sections/05-validity-and-canonical-discipline.tex` (line 29, Benedict XVI's 2007 Letter to the Bishops).
- **Remediation:**
  - Replaced every ICEL 2010/2011 phrase (*Benedictus es* gloss, *quod pro vobis tradetur*, *Hoc facite*, EP III *hoc sacrificium vivum et sanctum* and *Hostia nostrae reconciliationis*, EP IV *sacrificium tibi acceptabile*, *Quia tuum est regnum*, *Beati qui ad cenam Agni*, 2008 dismissal summaries, and *IGMR* n. 299 *quod expedit ubicumque possibile sit*) with original third-person analytical prose.
  - Replaced *Orate, fratres* / *Suscipiat Dominus* (`03:132`) and *Haec quotiescumque* (`03:155`) English renderings with verified public-domain Lasance (1945) wording (`ordo-oblatio-checked-english-v1`, `ordo-canon-checked-english-v1`).
  - Rewrote the *Sacrosanctum Concilium* n. 47 summary (`01:33`) and Benedict XVI Letter summary (`05:29`) in original prose without echoing copyrighted official Vatican English wording.

### `BLK-002` — Reversed Rubric for the 1962 *Gloria* in `M05`
- **Finding:** `sections/03-synoptic-order-of-mass.tex` (row `M05`) stated `"silent outside Advent, Septuagesima, Lent, and Requiems"`—the exact reverse of the 1962 rubric.
- **Remediation:** Corrected row `M05` to `"said or sung on Sundays outside Advent, Septuagesima, and Lent, and on feasts; omitted in penitential seasons and Requiems (1025; RGMR 431–432)"`.

### `BLK-003` — 1960 *Codex rubricarum* Factual and Locus Errors
- **Finding:**
  1. `sections/04` and `research/source-audit.md` grouped all four Ember Weeks as second-class ferias under `RGMR nn. 24–25`, overlooking that `n. 24` covers only Advent, Lent, and September while Pentecost Octave Ember Days share First Class rank within the Pentecost Octave (`n. 64`), and `n. 25` governs third-class ferias.
  2. `sections/04` and `research/source-audit.md` cited `n. 71` (Advent only) for all liturgical seasons rather than `nn. 71–78`.
  3. `sections/03` (`M06`) and `research/sequence-inventory.md` stated `"up to 3"` commemorations instead of three orations total (at most two commemorations under `RGMR nn. 111, 433–435`).
- **Remediation:** Corrected all three items consistently across `sections/03-synoptic-order-of-mass.tex`, `sections/04-lectionary-calendar-posture-language.tex`, `research/sequence-inventory.md`, and `research/source-audit.md`, and bound `AAS 52 (1960)` passages `n-111-a`, `n-91-tabella`, `n-507`, and 1962 `rubricae-generales-greater-litanies`.

### `BLK-004` — Five Verifiable Factual, Counting, and Canonical Errors
- **Finding:**
  1. `sections/04` counted `Nobis quoque peccatoribus` + `Per omnia saecula saeculorum` as six words instead of seven.
  2. `sections/05` introduced `"Three subsequent Holy See acts"` and then listed four items, folding the pastoral letter *Desiderio desideravi* into juridical implementing acts of *Traditionis custodes*.
  3. `sections/05` attributed the erection of the Priestly Fraternity of Saint Peter (FSSP) to *Ecclesia Dei* (2 July 1988) rather than the Pontifical Commission *Ecclesia Dei* decree of 18 October 1988 (Prot. N. 234/88).
  4. `sections/03` placed *Nobis quoque* inside `nn. 86–95` instead of `n. 96`.
  5. `sections/04` described all 1962 Solemn Mass sanctuary servers as strictly ordained or tonsured clerics rather than distinguishing major ordained ministers from minor functions customarily filled by lay male servers.
- **Remediation:** Fixed all five items cleanly (`seven words` with both Latin phrases named; separated the three juridical acts of 2021–2023 from *Desiderio desideravi* in a distinct paragraph; credited FSSP erection to PCED on 18 October 1988, Prot. N. 234/88; corrected `nn. 32, 86–87, 94–96`; distinguished ordained major ministers from lay male servers in 1962 parish Solemn Mass). Added exact dates for the 17 January 2019 motu proprio decommissioning PCED and the 2 July 2026 Dicastery for the Doctrine of the Faith decrees (Prot. N. 99/2009) concerning the 1 July 2026 consecrations.

### `BLK-005` — Source Overreaching on Gihr and Fortescue
- **Finding:** `sections/03` projected Gihr's general Section 17 exposition of the four ends of the Mass (`p. 134 n. 2`) onto the medieval Offertory cycle and Secret itself; `sections/02` applied Fortescue's `"private thanksgiving on the way back to the sacristy"` and 1570 admission to all three closing items rather than the Last Gospel specifically (`pp. 393–394`).
- **Remediation:** Rewrote `sections/03` so Gihr (`p. 134 and n. 2`) expounds the value and four ends of the Eucharistic Sacrifice broadly and cites the Tenth Sunday after Pentecost Secret to illustrate offerings becoming our spiritual remedy. Rewrote `sections/02` to align strictly with Fortescue `pp. 393–394` and `sections/03` (all three elements entered late; St. Pius V admitted the Last Gospel into the Mass itself after earlier medieval custom treated it as private thanksgiving on the way to the sacristy).

### `BLK-006` — Evidentiary Contradiction in Appendix A and Unbound/Uncited Citations
- **Finding:** `sections/90` claimed that catalog-only papal texts (*Mediator Dei*, *Magnum principium*, *Desiderio desideravi*) and acquired-only CIC 1983 Book IV `"were verified"`; several cited library passages (`IGMR`/`GIRM` nn. `28, 48, 51, 53, 54, 364, 394`; 2019 PCED motu proprio; 1988 FSSP erection decree; 2026 DDF decree and explanatory note) were unbound; uncited loci (`ST` III q. 79 and unused GIRM numbers) appeared in `sections/99-references.tex` and `research/source-audit.md`.
- **Remediation:**
  - Corrected `sections/90-scope-and-qualifications.tex` and `research/source-audit.md` so catalog-only and acquired-only sources are honestly disclosed without claiming local full-text verification.
  - Bound all 19 additional already-present library passages in `research/source-bindings.toml` with library-computed fingerprints (including the `IGMR`/`GIRM` loci, the 1988/2019/2026 canonical acts, the 1960/1962 rubric passages, and the verified Lasance Ordinary English passages).
  - Removed uncited `q. 79` from `sections/99-references.tex`, `research/source-audit.md`, and `research/source-bindings.toml`, stripped unused GIRM numbers from `sections/99-references.tex`, and added reference entries for the 1988 FSSP decree, 2019 PCED motu proprio, and 2026 DDF acts.

### `BLK-007` — Untranslated 1570 Roman Canon `massbox` and First-Use Latin Phrases
- **Finding:** The 70-word 1570 Roman Canon Latin `massbox` lacked an accompanying English translation and diplomatic modernization notice, and more than 30 first-use Latin liturgical phrases across Sections 2, 3, and 5 lacked inline English glosses.
- **Remediation:** Paired the 1570 Roman Canon excerpts in `sections/03` directly with the verified public-domain Lasance (1945, pp. 777, 784) English translation and explicitly noted modernized punctuation and omitted ceremonial cross marks. Added plain, non-ICEL inline translations for every first-use Latin liturgical title and prayer incipit across Sections 2, 3, and 5.

### `BLK-008` — Internal Repository, Pipeline, and Compliance-Narration Vocabulary
- **Finding:** Reader-facing prose and metadata contained internal or compliance-narration wording (`"rendered in Lasance's public-domain English witness as"`, `"verified through official remote deliveries rather than locally archived text copies"`, `"secondary digital reproduction"`, `"Following Triptych's editorial standard,"`, `"emended online edition notice 2021"`, `"A source-first comparative liturgical study"`, `"keeps historical and textual facts clear of partisan labels"`, `"without grading their pastoral prudence"`).
- **Remediation:** Replaced every instance across `publication.toml`, `sections/02`, `sections/03`, `sections/05`, `sections/90`, and `sections/99` with natural, ordinary book prose.

---

## 2. Advisories Remediated (`ADV-001`–`ADV-008`)

- **`ADV-001` (Aquinas `massbox` ellipsis and reply breaks):** Added `\textbf{(ad 1)}`, `\textbf{(ad 2)}`, `\textbf{(ad 3)}` labels, `\medskip` breaks, and exact `[...]` ellipses in `sections/01-one-sacrifice.tex` matching the Gutenberg English Dominican text of *ST* III, q. 83, a. 1, ad 1–3; expanded `source-bindings.toml` loci to include `III.83.1.reply-1` through `reply-3`.
- **`ADV-002` (Liturgical precision):** Specified `"Passiontide temporal Masses and Requiem Masses"` without editorial flourish (`03`); harmonized postconciliar Preface counts (`50 Prefaces` in the Order of Mass plus proper Prefaces) across TikZ, HTML fallback, synoptic table, prose, and Section 4 summary table; clarified `"Twenty-five manual signs of the cross made over the offerings"` (`03`); changed `\latin{berakoth}` to `\textit{berakoth}` (`03`).
- **`ADV-003` (House voice & diction):** Replaced `"deduplicated"`, `"Elevated to prescribed rite"`, `"corrects two common errors"`, `"crowned by"`, meta-syllabus line (`04:3`), `"treated in the next section"`, `"Within the verified documentary record through"`, and `"formulary"`/`"formularies"` in body prose with crisp, plain Catholic English.
- **`ADV-004` (Abbreviation expansion):** Expanded `\textit{Ritus serv.}` (`Ritus servandus in celebratione Missae`, Rite to Be Observed in the Celebration of Mass) in `sections/03` before its first table use.
- **`ADV-005` (Deduplication):** Gave the 2006 *pro multis* circular one canonical detailed home in Section 5.1 (brief historical pointer in Section 2) and the 2008 three added dismissal formulas one canonical detailed home in Section 3.7 (brief historical mention in Section 2).
- **`ADV-006` (Pagination, table columns, and TikZ hyphenation):** Removed the forced `\clearpage` before Section 3 so the Section 2 chronological table (now compact with wider `0.16\linewidth` date column) leaves no sparse trailing page; widened column 1 of the synoptic table (`0.15\linewidth`) and adjusted spacing to eliminate the single-row `M28` widow; set `align=flush left` and trimmed box headers in the TikZ diagram to eliminate mid-word hyphenation and broken number ranges.
- **`ADV-007` (Web Markdown headings and emphasis nesting):** Replaced `\paragraph{...}` subheadings in Section 5 with bold run-in sentences (eliminating `H3 -> H5` heading skips in web Markdown) and removed column-wide `\bfseries` in the synoptic table in favor of explicit `\textbf{...}` around non-italic labels (eliminating `**... *...***` emphasis collisions).
- **`ADV-008` (Research consistency):** Synchronized `research/scope.md` title/subtitle with `publication.toml`; resolved `M01`/`M02` `nn. 1017–1020` overlap in `research/sequence-inventory.md`; aligned `decree-fssp-liturgical-books-2022` `states` in `research/source-bindings.toml` with its inspected record and context.

---

## 3. Re-Verification Gate Summary (Post-Remediation)

| Gate | Command / Scope | Result |
| --- | --- | --- |
| Document-type sync | `tools/tpt document-types refresh` | PASS (`current`, exit 0) |
| Content schema | `tools/document-schema check --phase content` | PASS (`1 documents, 1 outputs: 0 content schema errors`, exit 0) |
| References cited | `tools/check-content-preflight --check references-used` | PASS (`40 entries, every one used in the body`, exit 0) |
| Source bindings | `tools/check-content-preflight --check bindings-valid` | PASS (`134 bindings, every id registered and every reviewed state fingerprinted as the library computes it`, exit 0) |
| House voice | `tools/check-content-preflight --check house-voice` | PASS (`9 reader-facing files, no sentence taking the guide, its apparatus or the repository as its subject`, exit 0) |
| Restricted rights | `tools/check-content-preflight --check restricted-not-reproduced` | PASS (`134 bound sources, 83 of them restricted, none reproduced`, exit 0) |
| Structural meta-labels | `tools/check-content-preflight --check structural-meta-labels` | PASS (`not in scope`, exit 0) |
| Web edition | `tools/web-edition` (pinned `python-markdown 3.10.3`) | PASS (exit 0; clean `H1–H3` heading hierarchy, zero `***` collisions, zero ICEL verbatim phrases) |
| Print PDF & layout | `tools/print-document build` + 150 DPI visual inspection | PASS (`26 pages`, `0 overfull hbox/vbox`, zero hyphenation inside TikZ diagram, zero `M28` widow, no sparse pre-Section-3 page) |
| Read-aloud prose | Body prose sentence-length audit (`sections/01–06`) | PASS (`432 sentences, 9 >=45 words = 2.1%`, below `<5%`) |

---

## 4. Sign-Off Pass 2 Remediation (`REM-001`)

- **`REM-001` (`research/edition-manifest.md`):** Synchronized `research/edition-manifest.md` with the post-remediation text and `source-bindings.toml`—updating 1960 *Codex rubricarum* seasonal/Ember loci (`nn. 71–78`, `n. 24`, `n. 64`, `n. 91`, `n. 111`, `n. 507`), Lasance checked Ordinary passages (`ordo-oblatio`, `ordo-canon`, `ordo-conclusio`), `IGMR`/`GIRM` cited numbers (`28, 48, 51, 53–54, 364, 394` alongside `43, 79, 365`), removing uncited `q. 79` from Aquinas, aligning catalog-only/acquired-only status labels for *Mediator Dei*, *Magnum principium*, *Desiderio desideravi*, and CIC Book IV with Appendix A.4 and `source-audit.md`, and adding the 1988 FSSP erection decree, 2019 PCED motu proprio, and 2026 DDF decree and explanatory note to Trail C.
- **Polish items:** Aligned `sections/05` (`"A separate decree and explanatory note..."`) with `sections/99`, refined `research/sequence-inventory.md` (`M27`, `"in the Octave of Easter and on Pentecost Sunday"`), and re-ran full schema, preflight, pinned-venv web edition, and print PDF verification cleanly.
