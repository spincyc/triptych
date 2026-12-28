# Production Review — Second Sunday after the Epiphany (*Dominica II post Epiphaniam*, 1962)

- **Leaf:** `gemini/liturgy/roman-rite/1962/propers/temporal/13-second-after-epiphany`
- **Dated Context:** Sunday, 17 January 2027, Universal General Roman Calendar (*Dominica II post Epiphaniam*, II classis, green vestments, no printed Roman station; St. Anthony, Abbot [III classis] omitted without commemoration under `RG 91` row 15 vs. row 24 and `RG 111 b` / `RGMR 434`; final Sunday after Epiphany before Septuagesima Sunday on 24 January 2027 due to early Easter on 28 March 2027).
- **Review Date:** 2026-12-28 (post-blind-cold-review final production verification; complete blind cold-review remediation record logged in `research/cold-review.md`).

## 1. Three-Document Metrics, Print Diagnostics, and Web-Edition Receipts

| Edition | Entrypoint | Rendered Words (PDF / MD / HTML) | Physical PDF Pages | Overfull `\hbox` / `\vbox` | Undefined Refs | Colophon Spill | `check-proper-components` (`artifacts`) | Official `tools/web-edition` Markdown SHA-256 |
|---|---|---:|---:|---:|---:|---|---|---|
| **Expansive Study** (`research`) | `main.tex` | 23,241 / 23,091 / 23,739 | **37** (floor 20–50) | 0 / 0 | 0 | None (p. 37 half-page Refs + colophon) | **PASS** (exit 0) | `a3921deece0a94ab2498ed16ce12eb4ddeef448d12a828e2c8a0ffb57e847397` |
| **Concise Study** (`synthesis`) | `synthesis.tex` | 5,943 / 6,039 / 6,189 | **10** (target 10–12) | 0 / 0 | 0 | None (p. 10 full Refs + colophon) | **PASS** with `--aux` (exit 0) | `cca3013dd66f739a92a3de46689db33600a276eee0985a09453c15dc387bfbe1` |
| **Spoken Homily** (`homily`) | `homily.tex` | 2,828 / 2,839 / 2,879 (**1,547** spoken) | **4** | 0 / 0 | 0 | None (p. 4 Refs + colophon) | **PASS** with `--aux` (exit 0) | `09d6c4b952dede37d860f655e6d4d3e3739b02e217163c884d80f15351cfd609` |

### Concise Comparative Study Physical-Page Markers (`synthesis.aux`)
Verified mechanically via `tools/check-proper-components --edition synthesis --phase artifacts --aux ...` and visually via rendered page previews (`syn-01.png` through `syn-05.png`, `syn-09.png`, `syn-10.png`):
- **Page 1:** `inventory:start` (1), `inventory:end` (1), `overview:start` (1), `sense:literal` (1), `sense:allegorical` (1), `sense:moral` (1), `sense:anagogical` (1), `overview:end` (1).
- **Page 2:** `chronology:start` (2), `chronology:end` (2) — generated `generated/scriptural-date-location-page.tex` only.
- **Pages 3–4:** `themes:start` (3), `themes:end` (4) — `The Propers: Themes and Movement` filling p. 3 and ~80% of p. 4 cleanly before `\clearpage`.
- **Page 5+:** `commentary:start` (5) — interleaved comparative commentary + comparison table + scope & references closing cleanly on p. 10 with zero colophon spill.

### Spoken Homily Page Check (`hom-1.png` through `hom-4.png`)
- **Pages 1–2:** Spoken homily (**1,547 spoken words**, 11.5–12.4 min at 125–135 wpm) filling two balanced two-column pages with zero overfull `\hbox` and zero overfull `\vbox` warnings (`A6` fully resolved).
- **Pages 3–4:** `Note on Sources and Delivery` and `References` + colophon closing cleanly on ~65% of p. 4 with zero colophon spill.

## 2. Source Bindings, Dispositions, and Authority Standing Audit

- **Total Bound Witnesses (`research/source-bindings.toml`):** **60** (verified by `tools/source-library validate --bindings ...` with exit 0).
- **Source Dispositions (`research/source-dispositions.toml`):** **60** entries covering 100% of bindings, with zero mid-word truncated `locus` strings and every multi-loci binding represented in full (`; `-joined):
  - **33 `not-commentary`** controls (6 Vatican 1962 official controls, 4 AAS 52 rubric controls, 4 pre-1931 Missals Pustet 1862 & Tours Mame 1922, 5 Triptych editorial projections, 2 early Roman sacramentaries Supplement to the Gregorian *Hadrianum* / papal *Hadrianum* proper & Old Gelasian Appendix, 6 Lasance–Walsh 1945/1946 English controls, 3 Clementine Vulgate & 3 Douay–Rheims Challoner Bible controls).
  - **17 `admitted`** Catena commentary witnesses (carrying **32 verified Catena `passage_ids`** across Augustine, Chrysostom, Cyril of Alexandria, Gaudentius of Brescia, Hilary of Poitiers, Athanasius of Alexandria, Gregory of Nyssa, Robert Bellarmine, Thomas Aquinas [*Super Ioannem* 2.1], Theodoret of Cyrus [Romans 12], Cornelius a Lapide, and Richard Challoner).
  - **10 `deferred`** locally inspected commentary witnesses (Augustine NPNF I.7, Chrysostom NPNF I.14 & I.11, Irenaeus ANF I, Bede PL 94 *Homilia XIII* [= CCSL 122 *Hom. I.14*], Aquinas *Catena Aurea* 1874 & *Summa Theologiae* Tertia Pars, Bl. Schuster Vol. 1, Dom Guéranger Vol. 3, Sicard of Cremona PL 213).
- **Zero AI-Translated Editions:** Every `*-claude` edition in `src/sources/` was excluded.
- **Authority Standing Compliance:** Every lane is carried by 5–8 eligible Fathers, Saints, Doctors, or Blesseds per `author-standing-v1.toml`. Theodoret of Cyrus is used strictly in a supporting role on Romans 12 with explicit disclosure of the A.D. 553 Three Chapters censure in `research/scope.md`, `sections/09-scope.tex`, and `sections/15-concise-apparatus.tex`.
- **Verified Negative Findings Enforced:** St. Athanasius skips Ps. 106 (107):20 and is cited on Ps. 106 solely for vv. 1–19 and 22; St. Thomas Aquinas's *Super Romanos* chapters 12–16 was not consulted and is not cited.

## 3. Editorial & Cold-Review Fixes Applied

See `research/cold-review.md` for the full itemized audit of all blocking (`B1`–`B8`) and advisory (`A1`–`A6`) remediations, including:
1. Removed Honorius of Autun (*Gemma animae* III.68 misattribution) completely across all editions, manifests, bindings, and dispositions (`B1`).
2. Corrected Chrysostom on Rom. 12:16 (*Homily XXII*: *"there is no rich and poor in Christ"*, *"as a father taking care of a child, as the head taking care of the body"*, removing the erroneous Homily XXI Judas foot-washing conflation) (`B2`).
3. Corrected Gregorian *Hadrianum* citations throughout (Christmas Day Secret in papal *Hadrianum* proper, Wilson 1915 p. 11, fol. 15r; *Dominica II post Theophania* wholly on p. 164, fol. 160r inside the Supplement after *Hucusque*) and Old Gelasian Appendix (`Wilson 1894, p. 321; Gerbert p. 19`) (`B3`).
4. Eliminated all mid-word truncations and collapsed multi-loci in `source-dispositions.toml`; removed unused Theodoret PG 80 (*Interpretatio in Psalmos*) and unbound Augustine *De Civitate Dei* X.6; corrected Bede PL 94 numbering to *Homilia XIII* (CCSL 122 *Hom. I.14*) (`B4`).
5. Scrubbed all internal pipeline/repository/hydration vocabulary from reader-facing sections (`B5`) and expanded `RG`, `Against Heresies`, and `De Genesi ad litteram` on first use in independent editions (`B6`).
6. Renamed `sections/03-detailed-commentary.tex` heading to `Detailed Commentary on Each Proper` so Pandoc no longer emits an undeclared `proper-*` anchor (`B8`), and verified all three editions via the official pinned-venv `tools/web-edition` pipeline (`Markdown==3.11.4`, `deflate==0.9.0`, exit 0, 0 raw TeX macros, 0 empty `<th>`, 100% resolved fragment links) (`B7`).
7. Applied all six advisory refinements (`A1`–`A6`): natural spoken openings and parish diction in `20-homily.tex` (with exact `1,547` spoken words and 0 `\vbox` warnings), harmonized *metretes* conversion (`9–10 gallons` / `20–30 gallons`), verbatim Chrysostom NPNF I.14 (*"so cold, and weak, and unsettled"*) and Theodoret Rom. 12:9 (*"our affections serving thereto as it were a cement"*), tighter `01-opening.tex` lane previews, and cleaner citations in `14-concise-commentary.tex`.

## 4. Offline Environment & Verification Boundaries

- **Offline Sandbox Execution:** All source verification ran offline against locally tracked files under `src/sources/` with zero live network calls.
- **Source-Dispositions Mode (`--mode source` vs. Default Print-Closure):** `python3 scripts/_proper_study.py source-dispositions --mode source` and `scripts/_proper_study.py check --phase content --mode source ...` pass with exit 0. Default print-closure mode checks three unhydrated remote PDF ancestors (`ia-pdf-96fd93c7` for Hadrianum Wilson 1915, Tours Mame 1922 common *Communicantes* pages PDF, and Lasance 1945 Trinity Preface text-regions PDF) shared with sibling exemplar `12-baptism-of-the-lord`; in an offline checkout those remote facsimile PDFs remain externalized while all derived text/collation witnesses bound in `source-bindings.toml` are locally verified.
- **TeX Live User Format/Map Tree:** Because the sandbox mounts `/var/lib/texmf` read-only, `pdflatex.fmt` and `pdftex.map` were generated into writable `/tmp/texmf-var` (`TEXMFVAR=/tmp/texmf-var TEXMFCONFIG=/tmp/texmf-config`) for `tools/print-document build`. All three print PDFs compiled cleanly with exit 0.
- **Official Web-Edition Verification:** Executed via `/home/ksh/git/worktrees/gemini/triptych/propers/.scratch/venv/bin` (`Markdown==3.11.4`, `deflate==0.9.0`) with exit 0 on `tools/web-edition` for `main` and canonical `we.convert_markdown` / `we.edition_selection` verification for `synthesis` and `homily`; headless Chromium viewport capture remains unavailable in the offline sandbox.
