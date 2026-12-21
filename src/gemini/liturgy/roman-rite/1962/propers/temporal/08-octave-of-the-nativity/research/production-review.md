# Production Remediation Review

- **Document:** `liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity` (`en-US`, Google Gemini)
- **Occasion:** Octave of the Nativity of the Lord (*In octava Nativitatis Domini*, first class, Station at Santa Maria in Trastevere; Friday, 1 January 2027, 1962 *Missale Romanum*)
- **Remediation date:** 2026-12-21
- **Source of findings:** Independent blind-reader cold review in `research/cold-review.md` (preserved verbatim as the permanent independent review record)
- **Remediation status:** **ALL 8 Blocking (`B1`–`B8`) and 7 Minor/Advisory (`M1`–`M7`) findings remediated and verified across all three editions, research/control files, compiled PDFs, web Markdown editions, and all verification gates.**

---

## 1. Blocking Findings (`B1`–`B8`)

### `B1` — Fabricated Quotation Attributed to St. John Chrysostom (Homily I on Hebrews)
- **Before:** `sections/05-lane-angel-of-great-counsel-and-final-speech-in-the-son.tex:34` printed a fabricated quotation (`"as if one should say to a combatant who is growing weary, 'Be of good cheer, the struggle is almost finished'"`), echoed as `"weary athletes"` (`08-comparison:12`, `14-concise-commentary:28`, `research/interpretations.md`, `research/scope.md`, `research/source-bindings.toml`) and `"tired runner"` (`20-homily:11`).
- **After:** Replaced with St. John Chrysostom's exact verified NPNF Series I, Vol. 14 text (`"whoever is spent in the conflict, when he hears of the end thereof, recovers his breath a little, knowing that it is the end indeed of his labors, but the beginning of his rest"`) in `05-lane`, and aligned all echoes across `01-opening`, `03-detailed-commentary`, `08-comparison`, `14-concise-commentary`, `20-homily`, `research/interpretations.md`, `research/scope.md`, and `research/source-bindings.toml` to Chrysostom's actual image (`"whoever is spent in the conflict"`).

### `B2` — Unregistered Non-Lasance English Translation Quoted Verbatim for the Nativity Preface
- **Before:** `sections/07-lane-fruitful-virginity-new-canticle-and-stational-memory.tex:46` quoted an unregistered later English translation (`"while we acknowledge Him as God seen by men, we may be drawn by Him to the love of things unseen"`).
- **After:** Replaced verbatim with the verified public-domain Lasance and Walsh 1945 wording (`p. 798`, matching `02-appointed-text.tex`): `"in order that, God becoming visible to us, we may be borne upward to the love of things invisible"`.

### `B3` — 18 Raw Markdown `**...**` Sequences Inside 6 LaTeX `.tex` Files
- **Before:** 18 raw `**...**` bold markers appeared across `04`, `05`, `06`, `07`, `08`, and `14`, rendering literal `**` in compiled PDFs and `\*\*` in web Markdown.
- **After:** Converted all 18 instances to proper LaTeX (`\textbf{...}` or plain prose). Verified `0` occurrences across `sections/*.tex`, `0` occurrences via `pdftotext` on all three compiled PDFs, and `0` escaped `\*\*` in all three rendered web Markdown files.

### `B4` — Factual Liturgical Error in the Homily (`sections/20-homily.tex:19`)
- **Before:** Claimed the choir sings `"All the ends of the earth have seen the salvation of our God"` (Ps. 97:3b) three times --- including at the Introit (which actually sings Is. 9:6 + Ps. 97:1, *Cantate Domino canticum novum*).
- **After:** Corrected `20-homily.tex` (and `21-homily-note.tex`) to state accurately that twice during this Mass the choir proclaims `"All the ends of the earth have seen the salvation of our God"`, answering the opening call to sing a new canticle for the Lord's wonders.

### `B5` — Two Direct Misrepresentations of St. Thomas Aquinas (*ST* III, q. 37, aa. 1–2)
- **Before:** `04-lane:18` claimed Aquinas's first cause of circumcision refuted Apollinarians `"who denied his rational soul"`; `04-lane:56`, `08-comparison:31`, and `14-concise-commentary:20` claimed Aquinas (`III.37.2.reply-1`) read *Orient* (Zech. 6:12) as Christ's `"eternal origin from the Father"`.
- **After:** Verified directly against Corpus Thomisticum Latin (`sth4027-text-9c530903`): corrected Apollinarians in `04-lane`, `14-concise-commentary`, `research/interpretations.md`, and `research/scope.md` to `"who claimed Christ's body was consubstantial with the Deity"` (`corpus Christi esse divinitati consubstantiale`), and corrected *Orient* (Zech. 6:12) across `04-lane`, `08-comparison`, `14-concise-commentary`, `research/interpretations.md`, and `research/scope.md` to refer to the **same mystery of the Incarnation** as *Emmanuel* (`ad incarnationis mysterium`, light rising in darkness to the upright of heart).

### `B6` — Silently Altered / Stitched Douay–Rheims Scripture Quotations
- **Before:** `06-lane:6` stitched liturgical `"Dearly beloved:"` and `": in Christ Jesus our Lord."` inside Challoner Tit. 2:11–15 quotation marks; `20-homily:13` dropped `"For"` and altered Challoner's punctuation/capitalization in Tit. 2:11–14 despite `21-homily-note:11` certifying verbatim Challoner reproduction.
- **After:** Restored character-for-character verbatim Challoner Douay–Rheims Tit. 2:11–15/14 text in both `06-lane` (noting the liturgical vocative *Carissime* and closing *in Christo Iesu Domino nostro* cleanly outside quotation marks) and `20-homily`.

### `B7` — Unmarked Own-Rendering English Quotations from Latin Originals
- **Before:** Unmarked English translations from PL 26 Jerome (`03:30`, `06:29`), PL 38 Augustine (`03:18`, `07:24`, `13:11`, `14:42`), and Old Latin Introit/Alleluia phrases appeared inside quotation marks without inline labels, contradicting `09-scope.tex` and `15-concise-apparatus.tex`.
- **After:** Converted Augustine PL 38 phrases (*Sermones 185.1, 191.1*) to unmarked indirect paraphrase alongside the cited Latin (`Perisses, nisi venisset`; `factus est in matre quam fecerat`), harmonized Jerome PL 26 with explicit inline `(in this study's own rendering of the Latin)` marking, and marked every remaining own-rendering of adapted liturgical Latin and Ambrose CSEL 32.4 inline where it stands.

### `B8` — House-Voice, External-Observer, Audit-Narration, Compiler-Intent, and Plain-Prose Violations
- Replaced `"Catholic theology teaches"` (`04-lane:6`) with `"the Church teaches"`.
- Replaced `"our verified sources preserve..."` (`06-lane:24`) with `"fourth-century commentators take two distinct grammatical paths on this verse"`.
- Removed all four lane-opening audit roll-call paragraphs using `"carry this interpretation directly"` and `"Supporting ... testimony"` (`04`, `05`, `06`, `07`), introducing every Father, Doctor, and liturgical writer naturally where his own argument enters.
- Removed all `"--- a whole-Mass connection/bridge synthesized here ---"` meta-labels and `"every prayer and chant echoes"` / `"illumines every adjacent prayer"` coverage roll calls (`04`, `05`, `06`).
- Removed unsupported compiler-intent adverbs (`"deliberately"`, `"exercises deliberate pastoral selectivity"`) in `05-lane` and `08-comparison`.
- Removed reader directives (`"Notice"`, `"Listen"`) in `03-detailed-commentary` and `20-homily`, next-breath rhetorical questions (`06-lane`, `20-homily`), AI praise-adjectives (`"surgical precision"`, `"luminous"`, `"unmatched... brilliance"`, `"unforgettable"`, `"staggering social sweep"`, `"extraordinary liturgical design"`, `"bracing directness"`), seminar metaphors (`"braids together"`, `"carved inscription"`, `"Marian pillars"`, `"prophetic splendor funnels into"`, `"Marian envelope"`), and closing maxims / stock contrasts.

---

## 2. Minor and Advisory Findings (`M1`–`M7`)

- **`M1` (Bernard quote trim):** Restored St. Bernard's exact Browne & Nolan 1921 p. 432 wording (`"called, but not given"`) across `03`, `04`, `14`, `research/interpretations.md`, `research/scope.md`, and `research/source-bindings.toml`.
- **`M2` (Bellarmine's explicit attribution to Augustine):** Noted across `01`, `03`, `07`, `08`, and `14` that St. Robert Bellarmine (Ps. 97, exp. 1) explicitly repeats St. Augustine's line that Christ conquered the world `"not by the sword but by the cross"`.
- **`M3` (Ambrose Book II.55 vs. VII.6 precision):** Verified and cited St. Ambrose's direct commentary on Luke 2:21–23 (`Expositio in Lucam`, II.55, CSEL 32.4 — both linking *puer* to Is. 9:6 and stating that the eighth day of circumcision prefigured the future purging of all guilt in the age of the Resurrection) alongside Book VII.6 (explicitly noting its Luke 9:28 Transfiguration context, `octaua enim die facta est resurrectio`) across `03`, `04`, `08`, `09`, `10`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml` (admitting tracked passage `2-55`).
- **`M4` ("Shortest Gospel" refrain & Holy Name sharing):** Stated once per document (`01`/`02`, `13`, `20`) and noted in `01`, `02`, `03`, `11`, `13`, and `21` that Luke 2:21 is shared identically with the Feast of the Most Holy Name of Jesus (*Ssmi Nominis Iesu*).
- **`M5` (Homily tightened into genuine parish proclamation):** Dropped minor proper labels (`Introit`, `Alleluia`, `Gradual`, `Offertory`, `Collect`) from `sections/20-homily.tex`, reduced aloud patristic citations to four natural voices (Bernard, Cyril, Chrysostom, Augustine), updated `21-homily-note.tex` to record the exact recomputed spoken length (**1,608 spoken words** across both whitespace and regex tokenization; 11.9–12.9 min at 125–135 wpm; 12.4–13.4 at 120–130 wpm), and preserved a clean continuous spoken arc.
- **`M6` (Threefold repetition trimmed in `03-detailed-commentary.tex`):** Tightened `03-detailed-commentary.tex` to focus on literary setting, liturgical variants, sacramentary lineage, and concise patristic landmarks while leaving full expositions to `04`–`07`, trimming the expansive study from 42 to **38 pages**.
- **`M7` (1917 CIC historical tense & concise author attribution):** Updated `11-concise-inventory.tex` and `13-concise-themes.tex` to historical past tense (`"stood among the universal holy days of obligation under the 1917 Code of Canon Law in force when the 1962 Missal was promulgated"`) and refined the four bullet summaries in `13-concise-themes.tex` so every author is credited only with passages he expounds.

---

## 3. Post-Remediation Artifacts & Verification Gates (All Exit 0)

### Compiled PDFs (Built via `tools/print-document`, 0 Errors / 0 Undefined Refs / 0 Overfull `\hbox` / 0 `**` in `pdftotext`)
| Edition | Pages | Contract Target | Pagination & Audit Status |
| --- | ---: | --- | --- |
| Expansive Study (`main.tex`) | **38** | 20–50 pp. | Zero LaTeX warnings; `0` literal `**` in `pdftotext`. |
| Concise Comparative Study (`synthesis.tex`) | **10** | 10–12 pp. | Exact `interpretive-pagination-v1` `.aux` anchors: `inventory` + `overview` + 4 senses on **p. 1**, `chronology` on **p. 2**, `themes` on **pp. 3–4**, `commentary` starting on **p. 5**; `0` literal `**` in `pdftotext`. |
| Parish Homily (`homily.tex`) | **5** | 4–6 pp. | **1,608 spoken words** (11.9–12.9 min at 125–135 wpm); zero LaTeX warnings; `0` literal `**` in `pdftotext`. |

### Web Editions (Pinned Python-Markdown `3.10.3`)
| Edition | Rendered Words | Fragment Links | Raw TeX / `\*\*` / Empty `<th>` | Markdown SHA-256 |
| --- | ---: | :---: | :---: | --- |
| Main (`08-octave-of-the-nativity`) | **23,016** | 72 / 72 | 0 / 0 / 0 | `b763dc33b46b91ade355cb1271cb1393ae5b2039375bd3727e0de067da60c249` |
| Synthesis (`08-octave-of-the-nativity-synthesis`) | **6,133** | 18 / 18 | 0 / 0 / 0 | `70d97768ca86be15287c69c7ebb3d126e89a3063ea06b7b1e4d6a985f84f90d4` |
| Homily (`08-octave-of-the-nativity-homily`) | **3,047** | 3 / 3 | 0 / 0 / 0 | `100978d062a1947d327a8000017e2cd6fd8deb5fe639128d6913dda8d6a720d2` |

### Mandatory Automated Gates (All Exit 0 Post-Remediation)
1. `tools/tpt document-types refresh --leaf gemini/liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity` — **EXIT 0** (`current`)
2. `tools/check-proper-identity --document liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity` — **EXIT 0**
3. `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity --phase scope` — **EXIT 0**
4. `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity --phase content` — **EXIT 0**
5. `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity --phase artifacts --build-root <build-root> --aux <synthesis.aux>` — **EXIT 0**
6. `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity` — **EXIT 0**
7. `tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity` — **EXIT 0**
8. `tools/document-schema check --provider gemini --document liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity` — **EXIT 0**
9. `tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity` — **EXIT 0**
