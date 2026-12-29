# Production Verification Log — Fourth Sunday in Ordinary Time, Year B (`PC-S30-B`)

- **Document:** `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s30-fourth-sunday-in-ordinary-time-year-b` (`en-US`, Google Gemini)
- **Occurrence:** Sunday, **31 January 2027** (Liturgical Year 2026–2027, Sunday Cycle B / Weekday Cycle I; Sunday in Ordinary Time, Table of Liturgical Days, Part II, place 6; NUALC nn. 4, 43–44, 59; completely omits Obligatory Memorial of St. John Bosco, Priest, Jan. 31, Part III, place 10; OLM 1981 n. 71; U.S. Lectionary Vol. I, No. 71)
- **Canonical shared Missal owner (read-only):** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/ordinary-time/weeks/04/propers/verified.md`
- **Verification date:** `2026-12-29`

## 1. Three-Document Architecture & Compiled PDF Metrics

Built via `tools/print-document build` into `.scratch/lane-pc-s30-b-en/build-{research,synthesis,homily}/`:

| Edition | Entrypoint | Physical Pages | Undefined Refs | Overfull `\hbox`/`\vbox` | Key Metrics |
| :--- | :--- | :-: | :-: | :-: | :--- |
| **Expansive Study** | `main.tex` | **40** (within 20–50 pp.) | 0 | 0 | 12 proper elements (Collect *Concede nobis, Domine Deus noster* and Prayer over Offerings *Altaribus tuis* strictly incipit-only under `rights-withheld`; all 4 collated PD Latin chants/Postcommunion faithfully presented), 6 synchronized semantic branch IDs, 3 patristic/doctoral interpretations (6, 6, and 10 carrying canonized authors), `orientation-v4` chronology appendix, 19,562 plain body words / 22,949 `pdftotext` words; pp. 39–40 visually inspected with substantive bibliography + colophon and zero rights-only spill. |
| **Concise Synthesis** | `synthesis.tex` | **12** (within 10–12 pp.) | 0 | 0 | All 12 rendered PNG pages (`syn-01..syn-12`) visually inspected post-remediation: Page 1 holds complete `inventory` (clean `\textsuperscript{*}`/`\textsuperscript{**}`) + footnote + `overview` + all 4 senses cleanly; `themes` fills 2 exact balanced pages (pp. 4–5); `commentary` interleaves all 3 interpretations across 3 shared exegetical questions + comparison table (pp. 6–10); p. 12 holds substantive references + colophon with zero rights-only spill; 5,209 plain body words / 6,799 `pdftotext` words. |
| **Parish Homily** | `homily.tex` | **4** (within 3–4 pp.) | 0 | 0 | **1,494 spoken words** across 13 paragraphs (11.1–12.0 min at 125–135 wpm, 11.5 min at 130 wpm); all 4 rendered PNG pages (`hom-1..hom-4`) visually inspected post-remediation: spoken body seats cleanly across pp. 1–2 with zero orphan spill, *Note on Sources and Delivery* fills p. 3, and *References* + colophon fill p. 4 cleanly; 2,678 `pdftotext` words. |

### Concise Synthesis `synthesis.aux` Physical Page Markers & Open Upstream Boundary
- `triptych:concise:inventory:start` = **p. 1**, `inventory:end` = **p. 1**
- `triptych:concise:overview:start` = **p. 1**, `sense:literal` = **p. 1**, `sense:allegorical` = **p. 1**, `sense:moral` = **p. 1**, `sense:anagogical` = **p. 1**, `overview:end` = **p. 1**
- `triptych:concise:chronology:start` = **p. 2**, `chronology:end` = **p. 3**
- `triptych:concise:themes:start` = **p. 4**, `themes:end` = **p. 5**
- `triptych:concise:commentary:start` = **p. 6**
- `@abspage@last` = **12**
- **Open upstream print-export boundary:** Because `PC-S30-B` appoints 8 scriptural elements whose central corpus projection deterministically generates **28 orientation rows across 12 passage groups** (`Deut. 18:15–20` yields 11 rows across 4 passage groups, plus 3 Psalms and 3 New Testament passages), generated `research/chronology-table.tex` switches to the shared compact `chronologypassagetable` (`src/common/chronology-passage-table.tex`, `\fontsize{9.5}{11.5}`), which spans p. 2 plus 6 lines (Mark 1:21–28 and 1 Cor 7:32–35) on p. 3, shifting `themes` to pp. 4–5 (2 exact pages) and `commentary` to p. 6 while keeping total `synthesis.pdf` at **12 pages** (within 10–12 pp.) and Page 1 strictly locked. Because leaf scope forbids hand-editing generated `research/chronology-table.tex`, dropping appointed Scripture citations, or editing `src/common/chronology-passage-table.tex`, single-page p. 2 chronology compliance depends on an upstream shared-template adjustment outside leaf ownership.

## 2. Canonical Web-Edition Conversion Audit (Python Markdown 3.11.4)

| Edition | Rendered Words | `TRIPTYCHSPANCELL` | Fenced `:::` | `<math>` | Raw TeX | Empty `<th>` | Markdown SHA-256 |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| **`research`** | **22,702** | 0 | 0 | 0 | 0 | 0 | `8547ce7fabcc3cdb3c09b29c3e43ca5a86e858de0e2ff085bea34b1dc62479e3` |
| **`synthesis`** | **6,948** | 0 | 0 | 0 | 0 | 0 | `58636eda067d54b191005128599417796c5bbfd43cc5acfca6239667ee27d69b` |
| **`homily`** | **2,677** | 0 | 0 | 0 | 0 | 0 | `e2ac24c621c3bc5ef0ff86320d5d5dc30b4fb353f9a93792cef79381bdbc44e7` |

## 3. Rights, Bindings, and Mandatory Gate Results

- **Source bindings & dispositions:** **127** validated bindings matching 127 dispositions 1:1 (`tools/source-library validate --bindings ...` PASS, exit 0; zero AI translations; zero `ecatholic2000` proxies; 27 restricted sources bound strictly as catalog leads or controls with zero restricted text reproduced).
- **Rights-withheld boundary:** Collect (*Concede nobis, Domine Deus noster*) and Prayer over the Offerings (*Altaribus tuis*) are strictly cited by Latin opening words and rubrical conclusion rules only, with zero reconstruction, translation, or paraphrase of withheld bodies. All Scripture English uses public-domain Douay–Rheims (Challoner) strictly as study English with explicit non-proclaimed notice; zero ICEL 2010/2011 English or NABRE/CCD Lectionary phrasing appears anywhere.
