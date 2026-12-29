# Production Review — Domingo de Septuagésima (`18-septuagesima`, 1962 `es-US`)

- **Document:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/18-septuagesima/`
- **Provider / Contract:** `gemini` · `proper-study-v1` · `schema = 2` · `format_contract = "propers-format-v1"` · `presentation_contract = "interpretive-pagination-v1"` · `authority_contract = "authority-standing-v1"` · `chronology_presentation = "orientation-v4"`
- **Liturgical occasion:** *Dominica in Septuagesima*, II classis (*Statio ad S. Laurentium extra muros*), Sunday 24 January 2027 (Easter 28 March 2027; `RG 73`, `RG 111 b`, `RG 128 a–b`, `RGMR 507` *Ite, missa est*, Trinity Preface, common *Communicantes* with St. Joseph).
- **Review date:** 2026-12-29 (post-blind-cold-review remediated build).
- **Source & rendering inventory:** **59** validated source bindings (`research/source-bindings.toml`), **59** matched source dispositions (`research/source-dispositions.toml`, 59/59 `binding_sha256` synced 1:1), **40** registered renderings (`research/renderings.toml`: 7 Torres Amat `scripture-study-text`, 10 Sabbatismus CC BY-SA 4.0 `published-translation`, 23 direct Greek/Latin `own-rendering`) backing **45** `spanishwitness` blocks (40 in `research`, 5 in `synthesis`, 0 in `homily`). Zero English-mediated translations, zero AI translations, zero banned proxy sources, **14/14** Sabbatismus blocks exact-matched with explicit `[...]` at every omission point.

---

## Final Edition Metrics, Print Inspection, and Artifact Hashes

All build artifacts, PDFs, PNGs, and web Markdowns were generated strictly under `.scratch/lane-1962-18-es/` (`pdf-remediated/`, `pages-remediated/`, `web-remediated/`), leaving zero build outputs inside `src/gemini/`.

| Edition | Pages | Overfull hboxes | TeX Words | Rendered Web Words | Print PDF SHA-256 | Web Markdown SHA-256 | Visual Inspection |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Expansive study (`research`)** | **45** | **0** | 22,780 total (18,336 expository) | 25,557 | `c2f448b5e99ce7bb4f730219a1cfbf1bfd2c36ff54df81a0e412ceb8ee5730a8` | `5abeaa6ef9ca161ac2d48099060f39d7563ecf647e9aade8d975329babb4aff2` | Tail pp. 43–45 inspected via PNGs; balanced final p. 45 with bibliographic entries, revision stamp, and rights colophon; zero spill. |
| **Concise study (`synthesis`)** | **10** | **0** | 4,671 total (`Temas y movimiento`: 1,364) | 5,817 | `4357504ff3580de167b3289bbab7435681bb5d1f783eaa777aa31612b9945170` | `452b54eb8e32d16a6dcd249c3a41cf78f9fd0d6723031cb41fad189b8c4e5afd` | All 10 pages inspected via PNGs: p. 1 inventory/overview locked cleanly; generated 23-row chronology table spans pp. 2–3 (upstream shared-template boundary); `Temas y movimiento` fills pp. 4–5 cleanly (~92% full on p. 5); comparative commentary + intact table on pp. 6–9; full apparatus, CC license URLs, revision stamp, and rights colophon cleanly on p. 10. |
| **Homily (`homily`)** | **3** | **0** | **1,515 spoken** (2,004 total w/ note & refs) | 2,296 | `26e51c2f783d042823df09eee4583fe7dfd3035a1816d2933e4f3a555e19ca96` | `fcd6f6dedeb2fac5731ddfc65508a2d0b6ed729f7ad7384f771828d92c8bca39` | All 3 pages inspected via PNGs: balanced 2-column spoken homily across pp. 1–2 (inside 1,300–1,700 spoken-word range); clean p. 3 note, references (`Sal 91` removed, all CC license URLs intact), revision stamp, and rights colophon. |

### Web Conversion Fidelity Audit (`web-remediated/{main,synthesis,homily}.md`)

- **Proper anchors (`main.md`):** All 10 declared anchors present (`proper-introit`, `proper-collect`, `proper-epistle`, `proper-gradual`, `proper-tract`, `proper-gospel`, `proper-offertory`, `proper-secret`, `proper-communion`, `proper-postcommunion`).
- **Conversion leaks across all 3 editions:** `0` `TRIPTYCHSPANCELL`, `0` fenced `:::` divs, `0` raw TeX macros, `0` empty HTML `<th>` or Markdown table headers, `0` `<math>`/MathML, `0` unresolved fragment links.

---

## Verification Gate Summary

| Gate | Command / Scope | Exit Code | Notes |
| --- | --- | --- | --- |
| Document types | `tools/document-types refresh --check --leaf gemini/liturgy/roman-rite/1962/es-us/propers/temporal/18-septuagesima` | **0** | `current` |
| Source library | `tools/source-library validate --bindings .../research/source-bindings.toml` | **0** | `bindings=59` valid |
| Source dispositions | `python3 scripts/_proper_study.py source-dispositions --provider gemini --document ... --mode source` | **0** | 59/59 `binding_sha256` matched 1:1 |
| Document schema | `tools/document-schema check --provider gemini --document ...` | **0** | `1 documents, 3 outputs: 0 source schema errors` |
| Proper components (`content`) | `tools/check-proper-components --provider gemini --document ... --phase content` | **0** | `Proper component manifests valid: 1` |
| Proper components (`artifacts` — `research`) | `tools/check-proper-components ... --phase artifacts --edition research` | **0** | Passes all research artifact checks |
| Proper components (`artifacts` — `homily`) | `tools/check-proper-components ... --phase artifacts --edition homily` | **0** | Passes all homily artifact checks |
| Proper components (`artifacts` — `synthesis`) | `tools/check-proper-components ... --phase artifacts --edition synthesis` | **1** (known upstream boundary) | Fails solely on `triptych:concise:chronology:end must resolve to physical page 2`: the generated 23-row `orientation-v4` table spans pp. 2–3 under shared `src/common/chronology-table.tex` (no leaf preamble hack added; consistent with `18-septuagesima` EN / `pc-s06` / `pc-s10` precedent). Leaf-owned `Temas y movimiento` fills two balanced full pages cleanly (pp. 4–5). |
| Content preflight (`leaf`) | `tools/check-content-preflight --provider gemini --document ...` | **0** | All checks clean (59 bindings, 45 blocks / 40 renderings, 25 references, 0 *vosotros*, 0 English leakage, 0 house-voice violations) |
| Content preflight (`research`) | `tools/check-content-preflight ... --edition research` | **0** | All checks clean (40 blocks, 14 references / 16 loci) |
| Content preflight (`synthesis`) | `tools/check-content-preflight ... --edition synthesis` | **0** | All checks clean (5 blocks, 6 references / 2 loci) |
| Content preflight (`homily`) | `tools/check-content-preflight ... --edition homily` | **0** | All checks clean (0 blocks, 5 references) |
| Web edition declaration | `tools/check-web-edition --provider gemini --document ...` | **0** | `1 eligible, 0 conditional, 0 ineligible` |
| Generation metadata | `tools/check-generation-metadata --provider gemini --document ...` | **0** | `1 canonical record(s), 0 inherited record(s)` |
