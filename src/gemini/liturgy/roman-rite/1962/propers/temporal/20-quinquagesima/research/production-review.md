# Production Review — Quinquagesima Sunday (*Dominica in Quinquagesima*, 1962)

- **Leaf:** `gemini/liturgy/roman-rite/1962/propers/temporal/20-quinquagesima`
- **Dated Context:** Sunday, 7 February 2027, Universal General Roman Calendar (*Dominica in Quinquagesima*, II classis, violet vestments, *Statio ad S. Petrum* [St. Peter's Basilica]; closes *Tempus Septuagesimae* three days before Ash Wednesday [10 February 2027] on the path to Easter [28 March 2027]; St. Romuald, Abbot [7 February, III classis] omitted without commemoration under `RG 91` row 15 vs. row 24, `RG 109`, and `RG 111 b`; *Gloria Patri* retained at Introit [`RGMR 427–429`]; no *Gloria in excelsis* [`RGMR 431–432`]; no *Alleluia*, replaced by Tract *Jubilate Deo*; *Credo* said [`RGMR 475 a`]; Preface of the Most Holy Trinity [1962 p. 55 rubric; p. 293, n. 1082; `RGMR 484`]; common *Communicantes* naming St. Joseph [p. 302, n. 1090; `RGMR 501`; AAS 54 (1962), p. 873]; dismissal ***Ite, missa est*** even without *Gloria* under `RGMR 507` [AAS 52 (1960), pp. 680–681]; Last Gospel John 1:1–14 [`RGMR 509–510`]).
- **Review Date:** 2026-12-29 (post-blind-cold-review remediation complete; see `research/cold-review.md`).

## 1. Three-Document Metrics, Print Diagnostics, and Web-Edition Receipts

| Edition | Entrypoint | Rendered Words (PDF / MD / HTML) | Physical PDF Pages | Overfull `\hbox` / `\vbox` | Final Undefined Refs | Colophon Spill | `check-proper-components` (`artifacts`) | Official `tools/web-edition` Markdown SHA-256 |
|---|---|---:|---:|---:|---:|---|---|---|
| **Expansive Study** (`research`) | `main.tex` | 22,562 / 22,559 / 22,872 | **37** (floor 20–50) | 0 / 0 | 0 | None (p. 37 Refs + colophon, ~85% full) | **PASS** with `--aux` (exit 0) | `6e34b7524ed700752e894561b7c01b36809e94aa349b66b5313d4f2b4c71a4e5` |
| **Concise Study** (`synthesis`) | `synthesis.tex` | 5,868 / 5,998 / 6,076 | **10** (target 10–12) | 0 / 0 | 0 | None (p. 10 Refs + colophon, ~54% full) | **PASS** with `--aux` (exit 0) | `3dbfeaac71148acc4424b72277df097e55df41b295a62907bd796f3000ea949f` |
| **Spoken Homily** (`homily`) | `homily.tex` | 2,805 / 2,813 / 2,845 (**1,420** spoken) | **4** | 0 / 0 | 0 | None (p. 4 Refs + colophon, ~86% full) | **PASS** with `--aux` (exit 0) | `1ce38323ea1c368ea578e912ff9cb46cb23a90ea7e5200b20b66016c817927b0` |

### Concise Comparative Study Physical-Page Markers (`synthesis.aux`)
Verified mechanically via `tools/check-proper-components --edition synthesis --phase artifacts --aux ...` (exit 0) and visually across ALL 10 rendered page previews (`.scratch/lane-1962-20-en/pages/synthesis/page-01.png` through `page-10.png`):
- **Page 1:** `inventory:start` (1), `inventory:end` (1), `overview:start` (1), `sense:literal` (1), `sense:allegorical` (1), `sense:moral` (1), `sense:anagogical` (1), `overview:end` (1).
- **Page 2:** `chronology:start` (2), `chronology:end` (2) — generated `generated/scriptural-date-location-page.tex` only.
- **Pages 3–4:** `themes:start` (3), `themes:end` (4) — `The Propers: Themes and Movement` filling p. 3 and ~84% of p. 4 cleanly before `\clearpage`.
- **Pages 5–8:** `commentary:start` (5) — interleaved comparative commentary + `The Four Interpretations Compared` table finishing cleanly near the foot of p. 8 (with `Comparative Commentary` running head preserved on p. 8) before `\clearpage`.
- **Pages 9–10:** `Scope and Qualifications` and `References` sharing the unified `Scope and References` running head across both pages + metadata + rights notice closing cleanly ~54% down p. 10 with zero colophon spill.

### Spoken Homily Page Check (`.scratch/lane-1962-20-en/pages/homily/page-1.png` through `page-4.png`)
- **Pages 1–2:** Spoken homily (**1,420 spoken words**, 10.5–11.4 min at 125–135 wpm; 10.9–11.8 min at 120–130 wpm) filling two balanced two-column pages with 0 Overfull `\hbox` and 0 Overfull `\vbox`.
- **Pages 3–4:** `Note on Sources and Delivery` and `References` (with Latin Wikisource CC BY-SA 3.0 attribution for St. Gregory) + metadata + rights notice closing cleanly ~86% down p. 4 with zero colophon spill.

## 2. Source Bindings, Dispositions, Rights & Authority Standing Audit

- **Total Bound Witnesses (`research/source-bindings.toml`):** **71** mechanically fingerprinted entries verified directly against tracked `src/sources/` files (zero `*-claude` AI translations, zero `sermonindex-ai` files, zero `ecatholic2000` proxies). All CC BY-SA 4.0 (Ambrose CSEL 32, Ambrose CSEL 62 OpenGreekAndLatin/Univ. of Leipzig, Augustine CSEL 43, Hilary CSEL 22, Ambrosiaster PL 17) and CC BY-SA 3.0 (Gregory Latin Wikisource EPUB) attributions and exact Sophia Scriptura URLs verified directly against `artifact.toml` records.
- **Source Dispositions (`research/source-dispositions.toml`):** **71** entries covering 100% of bindings with synchronized `binding_sha256` digests, validated exit 0 by `python3 scripts/_proper_study.py source-dispositions --mode source --provider gemini --document liturgy/roman-rite/1962/propers/temporal/20-quinquagesima`.
- **Independently Verified Rubric Correction (`RGMR 507`):** Verified directly in `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-missalis-n-507` (AAS 52 [1960], pp. 680–681) that the 1960 *Codex rubricarum* prescribes ***Ite, missa est*** at the close of Quinquagesima Sunday Mass even without *Gloria in excelsis*.
- **Verified Pustet 1862 Collation Note:** In the digitized 1862 Ratisbon printing (p. 51), a column line-break drops the opening syllable of *delicta* in the Secret; confirmed verbatim across the 1962 typical edition (p. 55, no. 373), Vatican 1604, Venice 1570, Desclée 1889, and the Gregorian *Hadrianum* (Wilson 1915, p. 26).
- **Authority Standing Compliance:** Each of the four interpretive lanes is carried by eligible Fathers, Saints, Doctors, and Blessed per `author-standing-v1.toml`. Theodoret of Cyrus is cited strictly for grammatical and philological support on 1 Cor. 13 and Ps. 99 with first-citation disclosure of the A.D. 553 Three Chapters condemnation.

## 3. Independent Blind Cold Review Remediation Summary

All **6 Blocking (`B1`–`B6`)** and **6 Advisory (`A1`–`A6`)** findings from `.scratch/reviews/cold-review-1962-20-en.md` were fully remediated, rebuilt, visually re-inspected across all modified pages, and re-gated cleanly. Full item-by-item remediation details and verification receipts are recorded in `research/cold-review.md`.

## 4. Offline Environment & Cleanliness

- All builds, visual inspections, and web-edition audits ran offline under the pinned workspace venv (`Markdown 3.11.4`, `deflate 0.9.0`) with `TEXMFVAR=/tmp/texmf-var TEXMFCONFIG=/tmp/texmf-config`. Built PDFs, web outputs, and rendered PNGs remain strictly in `.scratch/lane-1962-20-en/`; zero temporary build artifacts remain inside `src/gemini/`.
