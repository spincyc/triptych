# Production Self-Check and Post-Cold-Review Log — The Baptism of the Lord (Year B) (`PC-S10-B`)

- **Document:** `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s10-baptism-of-the-lord-year-b` (`en-US`, Google Gemini)
- **Occurrence:** Sunday, **10 January 2027** (Liturgical Year 2026–2027, Sunday Cycle B / Weekday Cycle I; Feast of the Lord, Table of Liturgical Days, Part II, place 5; NUALC nn. 33, 38, 59; closes Christmas Time; OLM 1981 n. 21; U.S. Lectionary Vol. I, No. 21)
- **Canonical shared Missal owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s10-baptism-of-the-lord/propers/verified.md`
- **Blind-review record (untouched):** `research/cold-review.md`
- **Post-remediation verification date:** `2026-12-20`

---

## 1. Three-Document Architecture & Compiled PDF Metrics (Post-Remediation)

Compiled via `tools/print-document build` (3-pass `pdflatex`, Latin Modern embedded fonts) into `.scratch/lanes/c6/pdfs-post-cold/`:

| Edition | Entrypoint | Physical Pages | Undefined Refs | Overfull `\hbox` > 15pt | Key Metrics |
| :--- | :--- | :-: | :-: | :-: | :--- |
| **Expansive Study** | `main.tex` | **37** (within 20–50 pp) | 0 | 0 (`max = 4.16pt`) | 16 ordered proper units covering both Lectionary No. 21 pre-Gospel paths, Year B Gospel (`Mark 1:7–11`), verbatim historical Mame 1922 Latin of the Alternative Collect (`Deus, cujus Unigenitus... Qui tecum.`) with Hadrianum comparison (`per eundem.`), 5-column liturgical branch table with 6 synchronized semantic branch IDs, 3 patristically verified interpretations, and `orientation-v4` chronology appendix. |
| **Concise Study** | `synthesis.tex` | **10** (within 10–12 pp) | 0 | 0 (`max = 0.00pt`) | `inventory` + `overview` + all 4 senses strictly on **Physical Page 1** (`\abspage{1}`, verified in `synthesis.aux` and rendered PNG `.scratch/lanes/c6/pdfs-post-cold/syn_p1-01.png`); `themes` spans pp. 4–5 (max **96 words** per paragraph, ≤ 2 consecutive paragraphs, author + short title only in prose); `commentary` genuinely interleaved across all three interpretations inside each shared question's bullets (starts p. 6); `References` split into 16 compact per-author bullets citing only sources used in `synthesis`. |
| **Parish Homily** | `homily.tex` | **4** (within 4–6 pp) | 0 | 0 (`max = 0.00pt`) | **1,522 spoken words** across 13 paragraphs (11.3–12.2 min at 125–135 wpm, 11.7 min at 130 wpm); 3 vivid named saints aloud (Gregory of Nazianzus, Cyril of Alexandria, Augustine) with Aquinas (*ST* III, q. 39, aa. 1 [quoting Ambrose *In Lucam* II] and 4), Ambrose (*De Mysteriis* §20), Eucherius (*Instructiones* 1.2), Bede (`1 John 5:8`), Jerome, Chrysostom (*In Acta* 23), and Basil carried in the preacher's own voice; `References` split into 12 compact per-author bullets with 1:1 attribution parity. |

### Concise Study `synthesis.aux` Physical Page Audit & Open Upstream Boundary
- `triptych:concise:inventory:start` = **p. 1**, `inventory:end` = **p. 1**
- `triptych:concise:overview:start` = **p. 1**, `sense:literal` = **p. 1**, `sense:allegorical` = **p. 1**, `sense:moral` = **p. 1**, `sense:anagogical` = **p. 1**, `overview:end` = **p. 1**
- `triptych:concise:chronology:start` = **p. 2**, `chronology:end` = **p. 3**
- `triptych:concise:themes:start` = **p. 4**, `themes:end` = **p. 5**
- `triptych:concise:commentary:start` = **p. 6**
- **Open upstream print-export boundary:** Because `PC-S10-B` appoints two complete four-role Lectionary paths plus the Year B Gospel and both scriptural antiphons, generated `research/chronology-table.tex` contains **20 orientation rows** rendered in `chronologysharedtable` (shared script threshold for compact `chronologypassagetable` is `> 24` rows), so the chronology spans **pp. 2–3**, shifting `themes` to pp. 4–5 and `commentary` to p. 6 while keeping total `synthesis.pdf` at **10 pages** and Page 1 cleanly within Physical Page 1. Because leaf scope forbids hand-editing generated `research/chronology-table.tex` or overriding shared template typography, this leaf honestly discloses that `interpretive-pagination-v1` single-page page-2 chronology compliance depends on an upstream shared-template adjustment outside leaf ownership.

---

## 2. Pandoc & Python Markdown 3.10.3 Web Edition Audit (Post-Remediation)

Converted via `tools/web-edition` and audited with pinned `Markdown 3.10.3` into `.scratch/lanes/c6/web-post-cold/` and recorded in `web-edition.toml` (`eligibility = "eligible"`):

| Edition | Rendered Words | Raw TeX Macros | Empty `<th>` | Fragment Links | Markdown SHA-256 |
| :--- | :-: | :-: | :-: | :-: | :--- |
| **`main`** | **20,913** | 0 | 0 | 1 / 1 resolved (`sec:date-location`) | `74ba4cc11716927a681edda61492400bb168bd9a433b468a3dcc68b7734c93c4` |
| **`synthesis`** | **5,474** | 0 | 0 | 2 / 2 resolved (`fn:1`, `fnref:1`) | `6e29a739464db681638336a8f1567dba4df5825e6284e692e2a87d793a443b53` |
| **`homily`** | **2,951** | 0 | 0 | 0 / 0 resolved | `246209cbc37e0991ec890ad1e8cd0066672954c574d57b6a5dbdc33957b8f114` |

---

## 3. Blind Cold-Review Remediation Ledger (`B1`–`B12`, `I1`–`I10`, `M1`–`M6`)

Every finding documented in `research/cold-review.md` was re-verified directly against source files on disk (extracts preserved in `.scratch/lanes/c6/remediation-verify.txt`) and remediated across the leaf:

- **Blocking (`B1`–`B12`):**
  - **`B1` (`1 John 5:6–8`):** Separated Bede (`PL 93`, `first-john-138` on `1 John 5:8` — anti-Docetic testimony of Spirit at baptism, blood/water flowing *vivaciter* from Christ's dead side, and bloody sweat in `Luke 22` washing the Church; noted printed lemma retains `in terra`), Eucherius (`Instructiones` 1.2 — omits heavenly triad, links to `John 19:30, 34` as baptism/martyrdom/spirit or Father/Passion/Holy Spirit), and Ambrose (`De Mysteriis` §20 — omits heavenly triad, `"For what is water without the cross of Christ?"`) across all three editions and research notes.
  - **`B2` (Nazianzen `Or. 39 §20`):** Corrected §20 everywhere to its actual closing moral exhortation citing `Is. 1:16` (walking as pure lights beside that great Light, receiving the One Ray from the Trinity).
  - **`B3` (Ambrose `De Mysteriis §§24, 26` & `In Lucam` II):** Corrected `§24` (Bethesda, `John 1:32–33`, Noah's dove) and `§26` (`Matt. 3:17`, `Ps. 28 [29]:3`, Gideon, Elijah's fire; removed Naaman/Red Sea), and explicitly credited `Expositio Evangelii secundum Lucam`, Book II (via Aquinas *ST* III, q. 39, a. 1) for Christ cleansing the waters by contact with his sinless flesh.
  - **`B4` (Cyril *In Isaiam* & *In Ioannem* II):** Added verified bindings for `3-5-18`, `3-5-21`, `5-2-16`; corrected `2.1.17` (`Is. 12:3–6`: life-giving Word drawn from apostolic/prophetic fountains, newly initiated believer entering apostolic ministry; removed false holy-baptism/`John 7:37–38` claim on `2.1.17`); removed `phōtismós` from `3.5.21`; replaced nonexistent `Gen. 6:3` in `In Ioannem` II with Cyril's actual citations (`Gen. 2:7`, `Gen. 3:19`, `Wis. 1:4–5`).
  - **`B5` (Bellarmine Ps. 28 [29]):** Corrected to Explanations 1–10 everywhere (removed nonexistent `Explanation 11` and unverified Latin `virtutem`/`in pace`), accurately representing literal rain, spiritual Day of Judgment (refraining from contradicting writers reading Noah's flood or baptism), the pious seven-sacrament tradition, and v. 11 strength against temptation + everlasting life.
  - **`B6` (Citations & bindings parity):** Bound Augustine `28.2` (`§§1–3, 10–11`; removed nonexistent `§9`); bound Aquinas `III.39.1.reply-2`, `III.39.3.reply-4`, `III.39.5.reply-1` and disclosed both *Opus Imperfectum* (`aa. 1, 3 [ad 4], 5, 6`) and Fulgentius (`a. 8, ad 2`); narrowed Chromatius strictly to `2.1–2` and Chrysostom John strictly to Homily 17; removed unbound/unused `IGMR 355`, `GIRM 63`, `GIRM 79`, and removed unused `Jerome In Isaiam IV`, `Catena Aurea 1:4–11`, and `Robinson–Pierpont Matt. 3 / Acts 10` from `synthesis/90-apparatus.tex`.
  - **`B7` (Mandatory CC license & work URLs):** Added complete CC BY-SA 4.0 (`https://creativecommons.org/licenses/by-sa/4.0/`), CC0 1.0 (`https://creativecommons.org/publicdomain/zero/1.0/`), and Sophia Scriptura work URLs across all three standalone reference lists (`95-references.tex`, `synthesis/90-apparatus.tex`, `homily/90-note.tex`).
  - **`B8` (Alternative Collect collation):** Printed Mame 1922 p. 51 strictly verbatim (`cujus`, `:`, `;`, `Qui tecum.`) in `20-appointed-texts.tex`; contrasted Hadrianum Wilson 1915 pp. 17–18 (`presta`/`agnouimus`, `per eundem.`, apparatus O `qui tecum uiuit`); removed `"word-for-word"` across all editions.
  - **`B9` (PG 27 catena qualification):** Qualified the Athanasian *Expositiones in Psalmos* (PG 27) as a catena transmitted under St. Athanasius's name (incorporating Eusebius, Origen, and St. Basil) everywhere, updating `90-scope.tex` to eleven Doctors of the Church alongside the Athanasian catena.
  - **`B10` (5-column Liturgical Branch Table & branch IDs):** Synchronized 6 stable semantic branch IDs (`br-entrance-communion-chants`, `br-opening-sprinkling`, `br-collect-vel`, `br-pre-gospel-path`, `br-preface-ep-coupling`, `br-monday-transfer-inactive`) across `instance/manifest.md`, `propers/verified.md`, and the 5-column table in `80-liturgical-resolution.tex` (using `\nolinkurl{...}` for clean zero-overfull wrapping), and corrected Monday-transfer wording to OLM 1981 n. 21's explicit single-reading weekday rubric.
  - **`B11` (Honest production review):** Rewrote this file truthfully reflecting the independent cold review and exact post-remediation measurements.
  - **`B12` (Zero pipeline/digitization jargon):** Eliminated every occurrence of `Unicode CSV`, `Project Gutenberg eBook 19950`, `electronic revision`, `digital Latin/Greek text`, `derivative`, and `calendar lead` from all reader-facing editions.
- **Important (`I1`–`I10`) & Minor (`M1`–`M6`):**
  - **`I1`:** Credited Victor of Antioch (via *Catena Aurea*) for the servant-station remark on `Mark 1:7` and Bede (following Gregory the Great) for levirate shoe-loosing and the Incarnation bond; disentangled Bede (`non habet fel`, quenching Eden's sword), Nazianzen (`§16` honoring body & Noah's dove), and Augustine (`Tractates 5–6` olive branch of charity, raven seeking its own — removed `"feeds on carrion"`); corrected Jerome `15.55.10` (`panem doctrinae evangelicae`, not Eucharistic altar) and `4.12.4` (watchtower Church offering acceptable sacrifice and fatted calf).
  - **`I2`:** Fixed all six inline Scripture quotations/glosses to exact Challoner Douay–Rheims verbatim (`Mark 1:4`, `Is. 42:1`, `Is. 55:1`, `Acts 10:36`, all `1 John 5:6` quotes without comma after `only`, and unquoted paraphrase of `Baptizato Domino`).
  - **`I3`:** Replaced numbered `Section 2... Section 10` roll call in `10-opening.tex` with unnumbered prose matching exact section order.
  - **`I4`:** Split grouped mega-bullets in `synthesis/90-apparatus.tex` (16 clean bullets) and `homily/90-note.tex` (12 clean bullets) while keeping `synthesis.pdf` at 10 pp and `homily.pdf` at 4 pp.
  - **`I5`:** Restructured `synthesis/40-commentary.tex` so all three interpretations genuinely interleave inside each shared question's bullets.
  - **`I6`:** Cleaned `synthesis/30-themes.tex` to "Cite like a book" (author + short work title only in running prose; all bibliographic apparatus moved to `90-apparatus.tex`).
  - **`I7` & `I8`:** Replaced composite 8–9 author roll calls and formulaic closing Mass recaps (`10-opening`, `40`, `50`, `60`) and purged all AI clichés (`anchor`, `two opposite errors`, `keystone`, `center of gravity`, `horizon`) and text-as-agent verbs (`seals`, `crowns`).
  - **`I9`:** Defined `Vulgate [Vg.]` on first use in `main` (`20-appointed-texts.tex`), spelled out `New Testament` (zero bare `NT`), standardized `NPNF, Series 1/2`, and verified first-use expansion of every abbreviation in each standalone edition.
  - **`I10` & `M5`:** Removed the three-venue triad in `homily/10-homily.tex`, corrected `creche` to `cr\`eche`, synchronized `90-note.tex` to exact **1,522 spoken words**, credited Aquinas `ST` III, q. 39, a. 1 (quoting Ambrose *In Lucam* II) alongside Ambrose `De Mysteriis §20`, Eucherius `1.2`, and Bede `1 John 5:8` (disclosing the preacher's Eucharistic synthesis), and removed unused Chrysostom `Hom. on John 17 §2`.
  - **`M1`–`M4`:** Added `11b` to `responsorial-psalm-common` in `research/chronology-inputs.toml` (regenerated `chronology.toml` & `chronology-annotations.tex`), replaced `(notice John's singular...)` in `30-detailed-commentary.tex`, removed `derivative`, and unified modern `cuius` vs. verbatim Mame 1922 `cujus`.

---

## 4. Source Bindings & Complete Mandatory Verification Suite (Post-Remediation)

- **Source bindings & dispositions (`120` bindings / `120` dispositions matching 1:1):** `50` admitted Catena passages, `11` deferred artifact-level commentary witnesses with validated Vulgate `scripture_extents`, `53` non-commentary biblical/rubrical/historical Missal witnesses, and `6` catalog-only restricted/remote leads (zero restricted artifacts bound as verified; zero `sophia-scriptura-claude` or `hcf-chatgpt` bindings).
- **Mandatory deterministic gates (all executed cleanly on final untouched bytes with exit 0):**
  1. `tools/proper-chronology record --check` & `annotations --presentation orientation-v4 --check` — **PASS (exit 0)**
  2. `tools/document-types refresh --leaf gemini/<DOC>` — **PASS (exit 0)**
  3. `scripts/_proper_study.py source-dispositions --provider gemini --document <DOC> --mode source` — **PASS (exit 0)**
  4. 3-pass `pdflatex` via `tools/print-document build` (`main` 37 pp, `synthesis` 10 pp, `homily` 4 pp; 0 errors, 0 undefined refs, 0 overfull > 15pt) — **PASS (exit 0)**
  5. `tools/check-proper-components --provider gemini --document <DOC> --phase content` — **PASS (exit 0)**
  6. `tools/check-generation-metadata --provider gemini --document <DOC>` — **PASS (exit 0)**
  7. `tools/document-schema check --leaf gemini/<DOC>` — **PASS (exit 0)**
  8. `tools/check-web-edition --provider gemini --document <DOC>` — **PASS (exit 0)**
  9. `tools/check-content-preflight --provider gemini --document <DOC>` on ALL FOUR editions (`--edition leaf`, `--edition research`, `--edition synthesis`, `--edition homily`) — **ALL 4 PASS (exit 0)**
