# Production Remediation Review

- **Document:** `liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord` (`en-US`, Google Gemini)
- **Occasion:** The Epiphany of the Lord (*In Epiphania Domini*, first class, *Statio ad S. Petrum*; Wednesday, 6 January 2027, 1962 *Missale Romanum*)
- **Remediation date:** 2026-12-21
- **Source of findings:** Independent blind-reader cold review archived untouched at `research/cold-review.md`
- **Remediation status:** **ALL 11 Blocking findings (`F1`–`F7`, `F10`, `F12`–`F14`, `F19`), ALL 9 Advisory notes (`F8`, `F9`, `F11`, `F15`–`F18`, `F20`), plus a verified translator correction on St. Augustine, *De Civitate Dei*, XVIII.35 (George Wilson, ed. Marcus Dods, 1871) remediated and verified across all three editions, research/control records, compiled PDFs, web editions, and all verification gates.**

---

## 1. Blocking Findings Remediated (`F1`–`F7`, `F10`, `F12`–`F14`, `F19`)

### `F1` — Per-Author Attribution & Concise Openings Across All Four Lanes (`04`–`07`, L8)
- Replaced the 115–171-word periodic openings across `sections/04`–`07` with crisp, read-aloud sentences crediting every Father, Doctor, and liturgical commentator strictly with the exact biblical passage or prayer he actually expounded (e.g., separating biblical expositors of Matt. 2:11 from the *Hadrianum* Secret, Rupert of Deutz, and Bl. Schuster in `05`; separating Is. 60 expositors from Ps. 71 expositors and Justin Martyr in `06`; separating Mal. 3:1 expositors from Matt. 2:12 expositors and whole-Mass commentators in `07`; and explicitly noting Augustine's *Contra Faustum* II via Aquinas alongside *De consensu* II in `04`), moving edition/series details cleanly to *References*.

### `F2` — Removed Unbound `Cornelius a Lapide, In Isaiam, 60:1, 6`
- Removed the unbound, unverified reference at `sections/03-detailed-commentary.tex:26` so every primary citation in the leaf maps strictly to a bound, verified witness in `research/source-bindings.toml` and `sections/10-references.tex`.

### `F3` — Corrected Three Gregorian *Hadrianum* (Wilson 1915, p. 17) Inaccuracies
- Corrected the p. 17 heading from `IN THEOPHANIA` to **`VIII. IDUS IANUARIAS. ID EST .VI. DIE MENSIS IANUARII EPYPHANIA AD SANCTUM PETRUM`** (running head **`EPIPHANIA DOMINI`**) across `propers/verified.md`, `research/scope.md`, `research/source-bindings.toml`, `research/source-dispositions.toml`, `sections/02-appointed-text.tex`, `sections/03-detailed-commentary.tex`, `sections/09-scope.tex`, `sections/10-references.tex`, and `sections/15-concise-apparatus.tex`.
- Removed `"word-for-word"` on the *Hadrianum* Epiphany Preface (`03`, `02`, `09`, `propers/verified.md`, `research/scope.md`), recording the *Hadrianum*'s exact reading `in noua nos inmortalitatis sue luce reparauit` (against 1962 and Tours Mame 1922, p. 330, which omit `in`).
- Corrected `sollemni` -> single-l **`solemni`** in `propers/verified.md` (aligned with Wilson p. 17 and 1962 p. 38).

### `F4` — Corrected Bl. Schuster Pope John I Citation to **p. 81**
- Corrected the page reference for Bl. Alfredo Ildefonso Schuster's account of the Byzantines greeting Pope John I with *Ecce advenit* from `pp. 401–402` to **p. 81** (*The Lateran Musical "Schola"*), keeping `pp. 401–404` for Epiphany's Vatican station and Mass commentary across `03`, `07`, `08`, `10`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml`.

### `F5` — Aligned St. John Chrysostom English Quotations With Exact Bound Translations
- **Homily VI (`04`, `08`, `14`):** Quoted NPNF I, Vol. 10 verbatim (`"not a star at all, as it seems at least to me, but some invisible power transformed into this appearance"`), explicitly crediting `"of some power endowed with reason"` and `"some invisible force made visible under the form of a star"` to the English Dominican translation of St. Thomas Aquinas (*ST* III, q. 36, a. 7).
- **Homilies VII and VIII (`05`, `08`, `14`):** Replaced Oxford *Catena Aurea* wording misattributed to NPNF I.10 with verbatim NPNF I, Vol. 10 and accurately separated **Homily VII** (`"Shame upon Marcion, shame upon Paul of Samosata, for refusing to see what those wise men saw,---the forefathers of the Church... the swaddling clothes and the manger... such gifts as were meet to be offered to God"`) from **Homily VIII** (Mary holding the Child on her knees, `"free from Judaical grossness..."`, and `"not to seek an account of what is enjoined"`).

### `F6` — Untangled St. Cyril of Alexandria and Theodoret of Cyrus on Malachi 3:1
- Verified directly against the tracked Greek texts (`PG 72` and `PG 81`) and cleanly separated across `01`, `03`, `07`, `08`, `09`, `14`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml`:
  - **St. Cyril of Alexandria (*In Malachiam* 3:1, PG 72, §§ 32–33):** Identifies the sent messenger with John the Baptist, unfolds "his temple" as Christ's all-holy assumed body from the Virgin (complete man of soul and body), Jerusalem, and in type the Church, and links "the angel of the covenant" to Isaiah 9:6 (Septuagint: "Angel of Great Counsel"). Removed the mislocated Zechariah 11 `"wolves in sheep's clothing"` phrase completely.
  - **Theodoret of Cyrus (*In Malachiam* 3:1, PG 81 — supporting, anti-Cyrilline writings condemned in 553):** Explicitly cites John 2:19–21 on Christ's body as temple and 1 Corinthians 3:13 alongside Matt. 3:11 on Mal. 3:2–3's purifying fire.

### `F7` — Qualified Secondary Mediation of St. Augustine *Contra Faustum* II
- Explicitly attributed `St. Augustine (Contra Faustum, II, as quoted by Aquinas in the same article)` at `sections/08-comparison.tex:29` (matching `04-lane`) so no unbound secondary work appears as a direct primary citation.

### `F10` — Restored 100% Byte-Exact Verbatim Challoner Douay–Rheims Text
- Audited mechanically against every bound `.tsv` artifact in `challoner-gutenberg-1581` and restored exact capitalization and punctuation across `propers/verified.md`, `sections/02-appointed-text.tex`, `sections/03-detailed-commentary.tex`, and `sections/20-homily.tex`:
  - Mal. 3:1: `Behold, he cometh,`
  - Ps. 71:2a: `O God, and to the king's son thy justice:`
  - Matt. 2:1–12 (Gospel, Alleluia, Communion, Homily): `East` capitalized in vv. 1, 2, 9; `to Jerusalem, Saying:`; `calling the wise men learned` (no comma after `wise men`); `come and adore him` (v. 8); `adored him: and opening` (v. 11).

### `F12` — Removed Editorial-Synthesis Self-Narration in Body Prose
- Deleted the prohibited process self-narration (`"weaving ... is editorial synthesis built upon their verified exegesis"`) from `sections/07-lane-dominator-purified-mind-and-returning-by-another-way.tex:8`, keeping body prose strictly declarative and preserving source-scope records in `research/interpretations.md` and `sections/21-homily-note.tex`.

### `F13` & `F14` — Plain Prose, Concrete Subjects, and Register Cleanup
- Removed unsupported compiler/author intent (`"how carefully the Roman liturgy binds"`, `"deliberately alters"`, `"deliberately outrun"`, `"deliberate silence"`).
- Removed abstract grammatical agents (`"dramatizes"`, `"streams ... converge"`, `"inward arc"`, `"into one arc"`, `"Every strand ... comes to rest"`, `"guards against sterile externalism"`, `"A final arc binds"`).
- Eliminated banned reader-pointer imperatives (`"Notice that"`, `"Look closely"`, `"Look at"`), AI clichés (`"clicks into luminous focus"`, `"confront this riddle head-on"`, `"head-on"`, `"apologetic hammer"`, `"breathtaking"`), strawman antitheses (`07:6`, `13:11`), emphasis italics (`\emph{explicitly quotes}`, `\emph{not}`, `\emph{was}`), and closing restating maxims (`05:42`, `07:40`, `13:11`, `20:13,17`), letting primary liturgical and patristic voices hold the final word.

### `F19` — Completed Homily Source Attribution for Bethlehem = "House of Bread"
- Added St. Peter Chrysologus (*Sermon CLVI*, PL 52: `Bethlehem, fratres, Hebraice domus panis vocatur`) to both the *Relation to the reviewed studies* paragraph and the *References* list of `sections/21-homily-note.tex`.

### Bonus Verification & Post-Review Precision Fixes
- **St. Augustine, *De Civitate Dei*, Book XVIII.35 Translator:** Confirmed directly in the bound T. & T. Clark 1871 prefatory note (`city-of-god-volume-1.txt`, lines 62–64) that Books IV, XVII, and XVIII were translated by **Rev. George Wilson**, edited by Marcus Dods. Updated every citation across `03`, `07`, `09`, `10`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml` to `trans. George Wilson, ed. Marcus Dods (Edinburgh: T. & T. Clark, 1871)`.
- **Chrysostom Homily VII vs. Homily VIII:** Separated **Homily VII** (`"Shame upon Marcion..."` / swaddling clothes and manger) cleanly from **Homily VIII** (`"free from Judaical grossness..."`, Mary holding the Child on her knees, and obedience without demanding an account) across `05`, `08`, and `14`.
- **`RGMR 485` vs. `RGMR 484` & Vulgate 1 Par. 29:11:** Replaced `RGMR 484–485` with **`RGMR 485`** (Epiphany Preface, as distinct from `RGMR 484` governing the Nativity Preface through 5 January) across `02`, `09`, `10`, `15`, `21`, `propers/verified.md`, `research/context.md`, and `research/source-bindings.toml` / `source-dispositions.toml`; verified `Genetricis` in the 1962 *Communicantes* and corrected Vulgate 1 Par. 29:11 from `tuum est, Domine, regnum` to exact Clementine `tuum, Domine, regnum` (`02`, `03`, `propers/verified.md`).

---

## 2. Advisory Notes Addressed (`F8`, `F9`, `F11`, `F15`–`F18`, `F20`)

- **`F8`:** Quoted St. John Chrysostom Homily VII's Micah 5:2 wording verbatim from NPNF I, Vol. 10 (`"His goings forth are from of old, from everlasting"`) in `03` and `04`.
- **`F9`:** Replaced untethered trailing author lists in `01-opening.tex` bullets 3–4 with concise statements of each supporting author's actual contribution.
- **`F11`:** Added explicit original-language tags (`our translation from the Latin` / `our translation from the Greek`) across all inline own translations in `02`, `03`, `04`, `05`, `06`, `07`, and `14`.
- **`F15`:** Removed in-body apparatus signposts (`(full rubric citations stand in Scope and Qualifications)` and `(whose 553 Three Chapters censure is recorded/disclosed/noted in Scope and Qualifications)`) in `01`, `03`, `07`, and `14`, stating Theodoret's 553 condemnation concisely inline in plain words.
- **`F16`:** Deduplicated verbatim patristic quotations between `03-detailed-commentary.tex` and `04`–`07`, giving each full quotation one canonical home in its primary lane and summarizing briefly in `03`.
- **`F17`:** Replaced the Page 1 rubric recap and `"Across ten propers"` in `13-concise-themes.tex:5` with a direct, substantive two-sentence theological thesis launching immediately into the Mass's movement.
- **`F18`:** Strengthened cross-lane interplay in `14-concise-commentary.tex`, connecting Jerusalem's idle scribes (Micah 5:2) in subsection 1 directly to the Postcommunion's contrast between *solemni officio* and *purificatae mentis intellegentia* in subsection 4.
- **`F20`:** Recast the brief third-person slip in `20-homily.tex:21` into consistent direct `"we"` address; recomputed exact spoken word count (**1,523 spoken words**, 11.3–12.2 min at 125–135 wpm, 11.7–12.7 at 120–130 wpm) and updated `21-homily-note.tex`.

---

## 3. Post-Remediation Artifacts & Verification Gates (All Exit 0)

### Compiled PDFs (2-Pass `pdflatex`, 0 Errors / 0 Undefined Refs / 0 Overfull `\hbox`)
| Edition | Pages | Contract Target | Pagination & Notes |
| --- | ---: | --- | --- |
| Expansive Study (`main.tex`) | **38** | 20–50 pp. | Zero LaTeX warnings. |
| Concise Comparative Study (`synthesis.tex`) | **10** | 10–12 pp. | Exact `interpretive-pagination-v1` `.aux` anchors verified by `check-proper-components --phase artifacts` (inventory + overview + 4 senses p. 1, chronology p. 2, themes pp. 3–4, commentary p. 5+, apparatus pp. 8–10). Zero LaTeX warnings. |
| Parish Homily (`homily.tex`) | **4** | 4–6 pp. | **1,523 spoken words** (11.3–12.2 min at 125–135 wpm). Zero LaTeX warnings. |

### Web Editions (Site Renderer `_markdown_render.py`, Pinned Python-Markdown `3.10.3`)
| Edition | Rendered Words | Fragment Links | Raw TeX / Empty `<th>` | Markdown SHA-256 |
| --- | ---: | :---: | :---: | --- |
| Main (`10-epiphany-of-the-lord`) | **23,159** | 16 / 16 | 0 / 0 | `fffb4c03a726da3475916538680d4b6fcbc0d9492f84ff54ae2a97775930db11` |
| Synthesis (`10-epiphany-of-the-lord-synthesis`) | **5,976** | 5 / 5 | 0 / 0 | `b934c61bdb1a5cf0e736f567839ffd1d019f644d9fc8dde5bd4d17fede6cf760` |
| Homily (`10-epiphany-of-the-lord-homily`) | **2,896** | 2 / 2 | 0 / 0 | `76e8a32f52e0d82478a57d6685feaf59c9ba0d3a149ffcec32ed83724ec5bb87` |

### Mandatory Automated Gates (Verified Post-Remediation)
- `tools/tpt document-types refresh --leaf gemini/liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord` — **EXIT 0**
- `tools/check-proper-identity --document liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord` — **EXIT 0**
- `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord --phase scope` — **EXIT 0**
- `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord --phase content` — **EXIT 0**
- `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord --phase artifacts --build-root <build-root> --aux <synthesis.aux>` — **EXIT 0**
- `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord` — **EXIT 0**
- `tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord` — **EXIT 0**
- `tools/document-schema check --provider gemini --document liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord` — **EXIT 0**
- `tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord` — **EXIT 0**
