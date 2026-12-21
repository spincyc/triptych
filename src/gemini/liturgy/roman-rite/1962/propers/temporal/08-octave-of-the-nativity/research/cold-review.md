# Independent Blind-Reader Cold Review Report

- **Subject:** Octave of the Nativity of the Lord (*In octava Nativitatis Domini*, Friday, 1 January 2027) — 1962 Roman Rite English Three-Document Proper Guide (Gemini)
- **Leaf Path:** `src/gemini/liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity/`
- **Reviewed Artifacts:**
  - Canonical TeX sections `sections/01-opening.tex` through `sections/21-homily-note.tex` (all 17 files read in full)
  - Entrypoints & manifests: `main.tex`, `synthesis.tex`, `homily.tex`, `proper-components.toml`, `publication.toml`, `web-edition.toml`, `generation-metadata.tex`
  - Generated chronology projections: `generated/scriptural-date-location.tex`, `generated/scriptural-date-location-page.tex`, `research/chronology-table.tex`, `research/chronology-annotations.tex`
  - Source & audit records: `propers/verified.md`, `research/context.md`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, `research/review-dependencies.toml`
  - Compiled artifacts checked read-only: `.scratch/lanes/2027-01-01-1962-08-en/pdf/` (42 pp. expansive, 10 pp. concise, 4 pp. homily; `synthesis.aux` zref markers) and `.scratch/lanes/2027-01-01-1962-08-en/web/*.md`
  - Governing criteria: `guidance/editorial.md`, `guidance/liturgy/roman-1962-propers.md`, `guidance/liturgy/propers-three-documents.md`, `src/sources/inventories/author-standing-v1.toml`
- **Review Date:** 2026-12-21
- **Verdict:** **`REVISE`**

---

## Executive Verdict

The leaf has strong underlying liturgical, rubrical, and primary-source research: the 1962 calendar and rubrical framework (*In octava Nativitatis Domini*, I classis, Santa Maria in Trastevere, Nativity Preface, day Nativity *Communicantes* with St. Joseph, zero postconciliar crossover), the `carrying_authors` standing compliance and censure disclosures for Origen and Theodoret, the `sections/02-appointed-text.tex` Latin and Lasance 1945 / Douay–Rheims text control, and the structural geometry of the 10-page concise study (exact 4-page opening verified via `synthesis.aux` and `pdftotext`, followed by genuinely interleaved comparative commentary on p. 5) are solid.

However, independent blind review and direct primary-source verification uncovered **8 Blocking defects** that require revision before release:

1. **B1 — Fabricated quotation attributed to St. John Chrysostom** on Hebrews 1:1–2 (`sections/05-lane`, line 34, plus unsupported "weary athletes" / "tired runner" echoes).
2. **B2 — Unregistered, non-Lasance English translation quoted verbatim for the Nativity Preface** (`sections/07-lane`, line 46), violating received-prayer and rights rules.
3. **B3 — 18 raw Markdown `**...**` sequences inside 6 LaTeX `.tex` files**, printing literal asterisks into both compiled PDFs and escaped `\*\*` into both web Markdown files.
4. **B4 — Factual liturgical error in the Homily** (`sections/20-homily.tex`, line 19), falsely telling the congregation that the **Introit** sings *"All the ends of the earth have seen the salvation of our God"* (Ps. 97:3b is sung only twice, at Gradual and Communion; the Introit sings Is. 9:6 + Ps. 97:1).
5. **B5 — Two direct misrepresentations of St. Thomas Aquinas (*ST* III, q. 37, aa. 1–2)** against the Latin Corpus Thomisticum text (garbling Aquinas on Apollinarianism at `04-lane:18` and misreading *Orient* [Zech. 6:12] as "eternal origin from the Father" instead of the mystery of the Incarnation at `04-lane:56`, `08-comparison:31`, `14-concise-commentary:20`).
6. **B6 — Silently altered / stitched Douay–Rheims Scripture quotations** presented in verbatim double quotation marks (`06-lane:6` splicing `"Dearly beloved:"` and `": in Christ Jesus our Lord."` onto Challoner Tit. 2:11–15; `20-homily:13` altering Challoner Tit. 2:11–14 despite `21-homily-note:11` certifying verbatim reproduction).
7. **B7 — Unmarked own-rendering English quotations from Latin originals** (`03-detailed-commentary:30`, `06-lane:29`, `07-lane:24`, etc.), violating `guidance/editorial.md` (§ *Rights, quotation, and received prayer*) and contradicting `09-scope.tex:27` and `15-concise-apparatus.tex:9`.
8. **B8 — Pervasive house-voice, external-observer, audit-narration, unsupported compiler-intent, and plain-prose defects** across reader body sections, including the literally banned phrase `"Catholic theology teaches"` (`04-lane:6`), `"our verified sources"` (`06-lane:24`), repeated audit roll calls using the production term `"carry this interpretation directly"` (`04-lane:8`, `05-lane:8`, `06-lane:10`, `07-lane:8`), repeated `"synthesized here"` / `"every prayer and chant echoes"` closers (`04-lane:58`, `05-lane:40`, `06-lane:42`), unsupported `"deliberately"` compiler-intent claims (`05-lane:30`, `08-comparison:35`), reader directives `"Notice"` / `"Listen"` (`03-detailed-commentary:28, 38`, `20-homily:15`), rhetorical questions answered in the next breath, and second-wave AI praise-adjectives/metaphors.

Seven **Minor / Advisory** findings (M1–M7) are also documented below.

---

## Criterion-by-Criterion Evaluation

### 1. Theological, Liturgical & Exegetical Fidelity — **REVISE (Blocking defects B1, B4, B5)**

- **What passed:**
  - **1962 rubrical & canonical fidelity:** 1 January *In octava Nativitatis Domini*, *I classis*, *Statio ad S. Mariam trans Tiberim*, 1960 *Codex rubricarum* renaming and elevation (`RG 67`, `Variationes` cap. I, nn. 6 a, 12 a, `AAS` 52, pp. 606, 686, 706–707), white vestments (`RG 72 a`, `RG 117–132` [119–122]), *Gloria Patri* (`RGMR 427–429`), *Gloria in excelsis* (`RGMR 431`), *Credo* (`RGMR 475 b, d`), Preface of the Nativity (`RGMR 484 a`), proper Nativity *Communicantes* in day wording (*diem sacratissimum... quo...*) incorporating the 13 November 1962 St. Joseph insertion (`AAS` 54 [1962], p. 873; `RGMR 501`), common *Hanc igitur*, *Ite, missa est* (`RGMR 507`), Last Gospel John 1:1–14 (`RGMR 509–510`), no competing feast or commemoration on Friday, 1 January 2027, and zero postconciliar calendar, lectionary, prayer, or rubrical crossover.
  - **Author standing & censures:** Every `carrying_authors` entry in `proper-components.toml` was checked against `src/sources/inventories/author-standing-v1.toml` and verified compliant (`father`: Ambrose, Augustine, Bede, Cyril of Alexandria, Jerome, John Chrysostom, Leo the Great; `doctor`: Alphonsus Liguori, Bernard of Clairvaux, Robert Bellarmine, Thomas Aquinas; `blessed`: Alfredo Ildefonso Schuster — every lane has ≥ 2 Fathers/Doctors). Origen of Alexandria (`ecclesiastical-writer`, censures 231–232, 400, 543, disputed 553 status) and Theodoret of Cyrus (`ecclesiastical-writer`, 553 Three Chapters censure after Chalcedon 451 restoration) are excluded from `carrying_authors`, accurately disclosed in `09-scope.tex` and `15-concise-apparatus.tex`, and cited strictly in supporting roles never touching any censured point.
  - **Genuine patristic divergences preserved:** Titus 2:13 (Chrysostom & Jerome vs. Ambrosiaster), Is. 9:6 (Jerome's six Hebrew names & critique of LXX hesitation vs. Cyril's Johannine reading of LXX), Luke 2:21 eighth day (Ambrose/Cyril Baptism-Resurrection vs. Bede's eighth eschatological age vs. Bernard/Rupert crown & octave), Tit. 2:14 *periousios* (Chrysostom vs. Jerome's Septuagint *segullah* search), and Pss. 97/88 justice & mercy (Augustine vs. Bellarmine).
- **What failed (Blocking):**
  - **B1** (fabricated Chrysostom quotation in `05-lane:34`), **B4** (Introit falsely said to sing *Viderunt omnes fines terrae* in `20-homily:19`), and **B5** (two direct errors in representing Aquinas *ST* III, q. 37, aa. 1–2 at `04-lane:18, 56`, `08-comparison:31`, `14-concise-commentary:20`). Also see **B8** regarding lane-opening author roll calls crediting all listed authors with carrying the whole-Mass interpretation (`04-lane:8`, etc.) and **M7** on wording of 1917 CIC obligation status on 1 January 2027 in `13-concise-themes:5` and `11-concise-inventory:4`.

### 2. Text Control & Rights — **REVISE (Blocking defects B2, B6, B7)**

- **What passed:**
  - `sections/02-appointed-text.tex` was checked verbatim against `src/sources/calendars/roman-1962/propers.yaml`, Pustet Ratisbon 1862 (pp. 30–31, lines 16574–16674), Tours Mame 1922, Douay–Rheims Challoner (`challoner-gutenberg-1581` `.tsv` files in Vulgate psalm numbering: `Ps 97`, `Ps 88`), and all five Lasance & Walsh 1945 verified witness records:
    - Collect: verbatim match to Lasance p. 1403 Saturday BVM Mass II donor (`receiving-jan1-pointing-reuse-20261026-publication`), properly avoiding Lasance's p. 167 masculine *ipsum... per quem* misprint.
    - Secret: verbatim match to Lasance p. 205 Septuagesima donor (`resume-orations-phase2-2026-10-23-publish-octava-nativitatis-domini--main--secret--all--1`).
    - Postcommunion: verbatim match to Lasance p. 169 own Jan 1 appointment (`resume-lexical-resume-20261025-jan1-final-publish-octava-nativitatis-domini--main--postcommunion--all--1`).
    - Nativity Preface: verbatim match to Lasance p. 798 (`english-completion-20261029-ordinary-prefaces-complete-a-en/text.tsv`), disclosing the `"dominions and powers"` variant for *Thronis et Dominationibus*.
    - Nativity *Communicantes* Day Head: verbatim match to Lasance pp. 799–800 (`proper-communicantes-heads-en-20261026-57552729/text.tsv`), marking `[(night) omitted]` and noting the pre-1962 omission of St. Joseph.
  - Zero copyrighted Bible (RSV, NRSV, NABRE, Knox, JB/NJB, Grail) or ICEL text found.
  - Zero AI-translated (`sophia-scriptura-claude*` / `lapide-org-claude*`) or restricted source artifacts bound or cited.
- **What failed (Blocking):**
  - **B2:** `sections/07-lane:46` quotes a non-Lasance, unregistered English translation of the Nativity Preface in double quotation marks (`"while we acknowledge Him as God seen by men, we may be drawn by Him to the love of things unseen"`), not present anywhere in `src/sources/`.
  - **B6:** `sections/06-lane:6` and `sections/20-homily:13` silently alter Challoner Douay–Rheims Tit. 2:11–15/14 inside verbatim quotation marks (contradicting `21-homily-note:11`).
  - **B7:** Unmarked own-rendering English quotations from PL 26 Jerome and PL 38 Augustine inside quotation marks (`03-detailed-commentary:18, 30`, `06-lane:29`, `07-lane:24`, `13-concise-themes:11`, `14-concise-commentary:42`), contradicting `09-scope.tex:27` and `15-concise-apparatus.tex:9`.

### 3. House Voice & Plain Prose (`guidance/editorial.md`) — **REVISE (Blocking defect B8)**

- Although `tools/tpt check-content-preflight --check house-voice` and `--check structural-meta-labels` pass across `research`, `synthesis`, and `homily` editions, `guidance/editorial.md` explicitly warns that the lexical screen is partial by construction and cannot replace human cold review.
- Manual cold reading caught serious house-voice and plain-prose defects documented under **B8** below: the exact prohibited external-observer phrase `"Catholic theology teaches"` (`04-lane:6`), audit narration (`"our verified sources"` at `06-lane:24`), production vocabulary (`"carry this interpretation directly"` across all 4 lanes), mechanical `"a whole-Mass connection/bridge synthesized here"` + coverage roll-call closers (`04-lane:58`, `05-lane:40`, `06-lane:42`), unsupported `"deliberately"` compiler-intent claims (`05-lane:30`, `08-comparison:35`), reader-instruction verbs `"Notice"` and `"Listen"` (`03-detailed-commentary:28, 38`, `20-homily:15`), rhetorical questions answered in the next breath (`06-lane:18`, `20-homily:3`), and pervasive AI praise-adjectives and inflated metaphors.

### 4. Three-Document Contract, Distinctness & Mechanical Render — **REVISE (Blocking defect B3; Advisory M5, M6, M7)**

| Output | Target Extent | Observed Extent | Mechanical / Structural Check | Judgment |
|---|---|---|---|---|
| **Expansive Study** (`main.tex`) | 20–50 pp. (~6,000–10,000+ words) | **42 pp.** (~24,259 words total; ~21,543 body) | `check-proper-components --phase content` & `artifacts` PASS; **FAILS rendering** due to 14 raw `**` Markdown pairs in PDF & `.md` (**B3**). | Distinct 4 lanes with genuine reasoning and distinct 4 senses; requires fixing **B1, B2, B3, B5, B6, B7, B8** and trimming triple repetition across `03`, `04–07`, `08` (**M6**). |
| **Concise Study** (`synthesis.tex`) | 10–12 pp. (~3,200–4,500 words); exact 4-p. opening + interleaved commentary p. 5 | **10 pp.** (~5,431 words total; ~4,145 before apparatus). `synthesis.aux` & `pdftotext` confirm: p. 1 inventory+4 senses, p. 2 generated chronology, pp. 3–4 themes, p. 5 commentary start. | Zero new source claims; passage-to-occurrence/place/date lookup on Page 2 **PASSES** (verified below). **FAILS rendering** due to 4 raw `**` Markdown pairs in PDF & `.md` (**B3**). | Genuinely interleaved comparative commentary from p. 5; requires fixing **B3, B5, B7, B8** and minor historical phrasing (**M7**). |
| **Homily** (`homily.tex`) | 1,300–1,700 spoken words, continuous preachable prose | **4 pp.** (~1,569–1,593 spoken words in `20-homily.tex`) | Continuous prose without headers/stage directions; no raw `**`. | **FAILS** on factual liturgical error (**B4**), silently altered Scripture quote contradicting note (**B6**), and register defects (`"Listen closely"`, `"Notice"`, `"tired runner"`, proper-by-proper walk-through — **B1, B8, M5**). |

**Concise Page 2 (`Scriptural Date and Location`) Lookup Verification (Required by `propers-three-documents.md`):**
Performed directly on `pdftotext -f 2 -l 2` of the compiled 10-page concise PDF (`research/chronology-table.tex` / `generated/scriptural-date-location-page.tex`, `orientation-v4`):
- **Offertory: Ps. 88:12,15 (Vg.; Heb. 89):** Historical setting — Jerusalem falls under Sedecias (occasion unknown; dates are for the fall) → Preferred: A.M. 3416 (Haydock reporting Ussher); alts: B.C. 586, 587, 588. Composition: Psalms → Before c. 165 B.C.
- **Introit: Ps. 97:1 / Gradual: Ps. 97:3–4,2 / Communion: Ps. 97:3 (Vg.; Heb. 98):** Traditional attribution — David's reign, Hebron then Jerusalem → c. 1055–1015 B.C. (Corbett also reports 30–50 yrs later); Historical setting → Occasion date unresolved; Composition: Psalms → Before c. 165 B.C.; Prophetic referent: Nativity of Our Lord, Bethlehem → Proposals span c. B.C. 7–3.
- **Introit: Is. 9:6:** Traditional attribution — Isaiah's ministry, Judah and Jerusalem → B.C. 740–701.
- **Gospel: Luke 2:21:** Narrated event — Circumcision of Our Lord, named Jesus before journey to Jerusalem → Preferred: After eight days were accomplished; alt: On the eighth day. Composition: Luke → Disputed: c. A.D. 70; Before Acts and the end of Paul's Roman imprisonment.
- **Epistle: Tit. 2:11–15:** Composition: Epistle to Titus → A.D. 66.
- **Alleluia: Heb. 1:1–2:** God spoke through the prophets and now speaks through his Son; Composition: Epistle to the Hebrews → A.D. 63–64.
- **Outcome:** **PASS.** Every appointed passage appears once per component in canonical order, `Vg.`/`Heb.` is explained once, narrated event/attribution/composition/prophetic referent remain cleanly separated, and the page fits legibly on physical page 2 alone.

---

## Blocking Findings (Must Fix Before Release)

### B1. Fabricated Quotation Attributed to St. John Chrysostom (Homily I on Hebrews)
- **Locations:**
  - `sections/05-lane-angel-of-great-counsel-and-final-speech-in-the-son.tex:34`
  - Related unsupported embroidery in `sections/08-comparison.tex:12` (`"weary athletes"`), `sections/14-concise-commentary.tex:28` (`"weary athletes"`), and `sections/20-homily.tex:11` (`"a tired runner"`).
- **Defect:** `05-lane` line 34 prints:
  > `St.~Paul reminds them that the long contest is nearly over --- ``as if one should say to a combatant who is growing weary, `Be of good cheer, the struggle is almost finished' '' --- because ``the end of the days'' marks ``the end indeed of his labors, but the beginning of his rest.''`
  Direct inspection of `src/sources/works/nicene-and-post-nicene-fathers/series-1-volume-14/editions/2026-12-03-ccel-web/artifacts/ccel-text-e26f55f8/source.txt` (Homily I on Hebrews, §2) confirms Chrysostom **never** wrote `"as if one should say to a combatant who is growing weary, 'Be of good cheer, the struggle is almost finished'"` (nor does he mention "athletes" or a "runner" here). The actual NPNF I.14 wording is:
  > `"What then is it which he says? That whoever is spent in the conflict, when he hears of the end thereof, recovers his breath a little, knowing that it is the end indeed of his labors, but the beginning of his rest."`
- **Required Fix:** Delete the fabricated quotation in `05-lane:34` and quote Chrysostom's actual words (`"whoever is spent in the conflict, when he hears of the end thereof, recovers his breath a little, knowing that it is the end indeed of his labors, but the beginning of his rest"`). Replace `"weary athletes"` (`08-comparison:12`, `14-concise-commentary:28`) and `"tired runner"` (`20-homily:11`) with Chrysostom's actual image ("whoever is spent in the conflict" / "one weary in the struggle").

### B2. Unregistered, Non-Lasance English Translation Quoted Verbatim for the Nativity Preface
- **Location:** `sections/07-lane-fruitful-virginity-new-canticle-and-stational-memory.tex:46`
- **Defect:** Line 46 quotes the Nativity Preface inside double quotation marks as:
  > ``so that ``while we acknowledge Him as God seen by men, we may be drawn by Him to the love of things unseen.'' ``
  This wording does not appear anywhere in `src/sources/`. It is **not** Lasance & Walsh 1945 (whose verified text printed in `02-appointed-text.tex:133` reads `"in order that, God becoming visible to us, we may be borne upward to the love of things invisible"`), and instead matches an unregistered (and potentially copyrighted) later hand-missal translation (e.g., St. Andrew / Baronius / Angelus Press).
- **Required Fix:** Replace with the verified Lasance & Walsh 1945 wording already printed in `02-appointed-text.tex:133` (`"in order that, God becoming visible to us, we may be borne upward to the love of things invisible"`) or paraphrase indirectly without quotation marks.

### B3. Raw Markdown `**...**` Asterisks in Six LaTeX `.tex` Files Printing Literally into PDF and Web Outputs
- **Locations (18 instances across 6 files):**
  - `sections/04-lane-eighth-day-circumcision-and-saving-name.tex:35, 37, 39`
  - `sections/05-lane-angel-of-great-counsel-and-final-speech-in-the-son.tex:24, 26`
  - `sections/06-lane-pedagogy-of-grace-and-cleansed-people.tex:32`
  - `sections/07-lane-fruitful-virginity-new-canticle-and-stational-memory.tex:32, 34, 36`
  - `sections/08-comparison.tex:29, 31, 33, 35` (two pairs on L35), `37`
  - `sections/14-concise-commentary.tex:13, 20, 34, 36`
- **Defect:** Raw Markdown bold syntax (`**...**`) was left inside `.tex` files. `pdftotext` confirms literal `**` strings rendered onto the pages of both the 42-page expansive PDF (14 lines) and 10-page concise PDF (4 lines), and the generated web Markdown carries 14 and 4 literal `\*\*` escapes respectively.
- **Required Fix:** Convert every `**...**` to proper LaTeX (`\textbf{...}` or plain unbolded prose where bold run-ins clutter the page), rebuild PDF and web outputs, and update `web-edition.toml` inspection hashes.

### B4. Factual Liturgical Error in the Homily: Introit Falsely Claimed to Sing *Viderunt omnes fines terrae*
- **Location:** `sections/20-homily.tex:19`
- **Defect:** Line 19 states:
  > `Three times today --- in the Introit, Gradual, and Communion --- the choir sings: ``All the ends of the earth have seen the salvation of our God.''`
  In the 1962 Missal (`02-appointed-text.tex`), the **Introit** sings Is. 9:6 (*Puer natus est nobis*) with **Ps. 97:1** (*Cantate Domino canticum novum: quia mirabilia fecit*). Only the **Gradual** and **Communion** (**twice**, not three times) sing *Viderunt omnes fines terrae salutare Dei nostri* (Ps. 97:3b).
- **Required Fix:** Correct line 19 to state accurately either that the choir sings Psalm 97 three times (opening with the new canticle at the Introit, and twice proclaiming `"All the ends of the earth have seen the salvation of our God"` at the Gradual and Communion) or simply refer to the Gradual and Communion without misquoting the Introit.

### B5. Two Direct Misrepresentations of St. Thomas Aquinas (*ST* III, q. 37, aa. 1–2)
- **Locations:**
  - `sections/04-lane-eighth-day-circumcision-and-saving-name.tex:18`
  - `sections/04-lane-eighth-day-circumcision-and-saving-name.tex:56`, `sections/08-comparison.tex:31`, `sections/14-concise-commentary.tex:20`
- **Defects (verified against `src/sources/works/thomas-aquinas/summa-theologiae/editions/2026-12-09-latin-corpusthomisticum-tertia-27-39/artifacts/sth4027-text-9c530903/source.txt`):**
  1. **On Apollinarians (`04-lane:18`):** Says Aquinas's first cause of circumcision refutes `"the Apollinarians who denied his rational soul"`. Aquinas (`[III.37.1.corpus]`) actually writes: `contra Apollinarium, qui dixit corpus Christi esse divinitati consubstantiale` ("against Apollinarius, who said Christ's body was consubstantial with the Deity" — following Epiphanius, which `03-detailed-commentary.tex:50` states accurately). Physical circumcision proves true human flesh, not a rational soul.
  2. **On *Orient* / Zech. 6:12 (`04-lane:56`, `08-comparison:31`, `14-concise-commentary:20`):** Claims Aquinas (`ST` III, q. 37, a. 2, ad 1) says `*Orient* (Zech. 6:12) signifies his eternal *origin* from the Father`. Aquinas (`[III.37.2.reply-1]`) actually writes: `Quod vero dicitur, ecce vir, oriens nomen eius, ad idem refertur ad quod primum, scilicet ad incarnationis mysterium, secundum quod exortum est in tenebris lumen rectis corde` — *Orient* refers **to the same thing as the first (*Emmanuel*), namely the mystery of the Incarnation** (light rising in darkness to the upright of heart), **not** eternal origin from the Father.
- **Required Fix:** Correct both points against `[III.37.1.corpus]` and `[III.37.2.reply-1]` across `04-lane`, `08-comparison`, and `14-concise-commentary` (and `research/interpretations.md` if refreshed).

### B6. Silently Altered / Stitched Scripture Quotations Claimed Verbatim from Douay–Rheims
- **Locations:**
  - `sections/06-lane-pedagogy-of-grace-and-cleansed-people.tex:6`
  - `sections/20-homily.tex:13` and `sections/21-homily-note.tex:11`
- **Defect:**
  - `06-lane:6` encloses Tit. 2:11–15 inside continuous double quotes opening `"Dearly beloved: The grace of God..."` and closing `"These things speak and exhort: in Christ Jesus our Lord."` — silently replacing Challoner's `"For the grace..."` and `"and rebuke with all authority. Let no man despise thee."` with unattributed liturgical wording (and altering capitalization/punctuation) as though it were a single published English Bible quotation.
  - `20-homily:13` quotes Tit. 2:11–14 dropping `"For"` (`"The grace..."`) and altering Challoner's punctuation (`: Instructing` → `, instructing`; `, Looking` → `, looking`; `. Who` → `: Who`; adding a comma before `and might cleanse`), directly contradicting `21-homily-note:11` (`"Direct Scripture quotations (Luke~2:21; Tit.~2:11--14; Ps.~97~[98]:3; Ps.~88~[89]:15a) follow the public-domain Douay--Rheims Bible (Challoner revision, Vulgate psalm numbering) verbatim"`).
- **Required Fix:** In `06-lane:6`, either quote Challoner Douay–Rheims verbatim (starting `"For the grace..."`) and note the liturgical incipit *Carissime* and closing *in Christo Iesu Domino nostro* outside the quotation marks, or summarize indirectly. In `20-homily:13`, quote Challoner Tit. 2:11–14 verbatim (or bracket/paraphrase cleanly and update `21-homily-note:11` truthfully).

### B7. Unmarked Own-Rendering English Quotations from Latin Originals
- **Locations:**
  - `sections/03-detailed-commentary.tex:18, 30`
  - `sections/06-lane-pedagogy-of-grace-and-cleansed-people.tex:29`
  - `sections/07-lane-fruitful-virginity-new-canticle-and-stational-memory.tex:24`
  - `sections/13-concise-themes.tex:11`; `sections/14-concise-commentary.tex:42`
- **Defect:** `guidance/editorial.md` (§ *Rights, quotation, and received prayer*) requires that any English quotation translated directly from a Latin or Greek original be **explicitly identified where it stands** as the work's own rendering (e.g., `"in this study's own rendering of the Latin"`). `03-detailed-commentary:30` prints a 40-word English quotation of St. Jerome's PL 26 *In Titum* (`"Where is the serpent Arius? Where is the viper Eunomius? Jesus Christ is called the great God and Saviour..."`) without marking it as this study's own rendering (and `06-lane:29` gives a slightly different unmarked wording, `"Where is that serpent Arius?..."`). Similarly, `03-detailed-commentary:18`, `07-lane:24`, `13-concise-themes:11`, and `14-concise-commentary:42` place unmarked English renderings of St. Augustine's PL 38 *Sermones* 185 and 191 (`"You would have perished, had he not come"`, `"made in the mother whom he had made"`) in quotation marks. This directly contradicts `09-scope.tex:27` and `15-concise-apparatus.tex:9`, which claim all Latin/Greek originals are either paraphrased indirectly or marked inline as this study's own rendering.
- **Required Fix:** Either mark each direct own-rendering quotation inline where it stands (and harmonize Jerome's two English wordings across `03` and `06`), or remove quotation marks and paraphrase indirectly in plain prose (keeping the Latin phrase with an inline translation where helpful, as `07-lane:24` already partially does).

### B8. House-Voice, External-Observer, Audit-Narration, Compiler-Intent, and Plain-Prose Violations (`guidance/editorial.md` & `propers-three-documents.md`)
- **Locations & Concrete Defects:**
  1. **External third-person institutional voice (exact prohibited phrase):**
     - `sections/04-lane-eighth-day-circumcision-and-saving-name.tex:6`: `"and, as Catholic theology teaches from St.~Paul and the Fathers"` — `"Catholic theology teaches"` is explicitly banned by name in `guidance/editorial.md` (§ *Speaking from within the tradition*). Replace with insider prose (`"as the Church teaches from St. Paul and the Fathers"`).
  2. **Audit / research narration and production vocabulary in reader body prose:**
     - `sections/06-lane-pedagogy-of-grace-and-cleansed-people.tex:24`: `"and our verified sources preserve a genuine patristic divergence that enriches our understanding of the text."` — self-referential audit narration (`"our verified sources"`). Rewrite with the texts/Fathers as subject (`"fourth-century commentators take two distinct grammatical paths on this verse"`).
     - `sections/04-lane:8`, `05-lane:8`, `06-lane:10`, `07-lane:8`: All four lanes open with an audit-style roster using the production term of art **"carry this interpretation directly"** (`"Six Fathers and Doctors of the Church --- ... --- carry this interpretation directly from Luke~2:21 across the whole day's liturgy"`; `"Five authoritative writers carry this interpretation directly"`; `"Two supreme Fathers of East and West carry this interpretation directly"`; `"Four authoritative writers carry this interpretation directly"`) followed by `"Supporting patristic testimony..."` / `"two valuable supporting voices"` / `"Supporting historical and liturgical testimony"`. This leaks `carrying_authors` audit machinery into reader prose AND violates `propers-three-documents.md` (`"a sentence of the form 'these Fathers carry it: <thesis>' credits each with the whole synthesis, which none of them may hold"` — e.g., St. Alphonsus Liguori does not expound the whole day's liturgy). Introduce each witness naturally where his own argument enters.
     - `sections/04-lane:58`, `05-lane:40`, `06-lane:42`: Repeated mechanical synthesis tag + coverage roll call (`"--- a whole-Mass connection synthesized here from Bernard, Aquinas, and Dom Guéranger --- every prayer and chant echoes that saving Name"`; `"--- a whole-Mass bridge synthesized from these patristic expositions and Bl. Schuster's stational commentary --- this theme illumines every adjacent prayer"`; `"--- a whole-Mass connection synthesized from these commentators --- the verbal and spiritual bridge from the lectern to the altar is unmistakable"`). Violates `editorial.md` (labelling the editor's synthesis in the body / repeating a fixed tic / asserting that every text echoes one theme) and `propers-three-documents.md` (no closing coverage roll call certifying every element's part). State each cross-proper inference plainly in ordinary words where it arises, without announcing `"synthesized here"` or claiming `"every prayer and chant echoes"`.
  3. **Unsupported compiler-intent assertions:**
     - `sections/05-lane-angel-of-great-counsel-and-final-speech-in-the-son.tex:30`: `"Here the liturgy deliberately drops the second adverb (\latin{multisque modis})"`
     - `sections/08-comparison.tex:35`: `"while the Roman liturgy itself exercises deliberate pastoral selectivity... and the Roman Missal deliberately omits verse~15b's personal disciplinary charge"`
     Neither cites any historical witness establishing a compiler's intention. State plainly what the Missal keeps and omits (`"drops"`, `"omits"`).
  4. **Directives to the reader (`Notice`, `Listen`) and questions answered in the next breath:**
     - `sections/03-detailed-commentary.tex:28` (`"Notice also the severe verb"`), `03-detailed-commentary.tex:38` (`"Notice the pivotal Latin noun"`), `sections/20-homily.tex:15` (`"Listen closely to St.~Paul's verb"`, `"Notice where Chrysostom aims his sharpest arrow"`).
     - `sections/06-lane:18` (`"Why did Paul say denying rather than merely 'avoiding'? Because Christian conversion..."`), `sections/20-homily:3` (`"Why does the Church meet New Year's Day with that brief, painful verse? Because human resolutions rarely outlast January..."`).
     Explicitly prohibited by `guidance/editorial.md` (§ *Say what the texts say, plainly*).
  5. **Inflated AI praise-adjectives, synthetic metaphors, and closing-sentence maxims / strawman contrasts:**
     - Praise-adjectives & seminar metaphors: `"braids together"` (`03:4`), `"carved inscription"` (`03:52`), `"surgical precision"` (`04:27`), `"luminous Old Testament figure"` (`04:35`), `"luminous line"` (`07:34`), `"unmatched pastoral and doctrinal brilliance"` (`05:32`), `"unforgettable"` (`03:30`, `04:45`, `05:32`, `06:36`), `"staggering social sweep"` (`06:14`), `"extraordinary liturgical design"` + `"Marian pillars"` (`07:6`), `"bracing directness"` (`07:24`), `"prophetic splendor funnels into"` (`13:21`), `"Marian envelope"` (`13:27`, `14:64`).
     - Closing maxims & stock `"not X, but Y"` contrasts: `04-lane:39` (`"not as a tired repetition, but as a crown set upon the Nativity"`), `05-lane:34` (`"not abstract chronology, but tender pastoral encouragement"`), `06-lane:42` (`"What grace teaches in the Epistle and circumcision figures in the Gospel, the Eucharistic Sacrifice actually accomplishes in the soul"`), `20-homily:5` (`"proving that obedience and sacrifice are not interruptions of Christmas joy, but the heart of his love"`).
- **Required Fix:** Run a disciplined plain-prose editorial pass across `01`, `03`–`08`, `13`–`14`, and `20` eliminating every item listed above so that the facts and patristic arguments carry their own gravity without meta-tags, praise-adjectives, or audit rosters.

---

## Minor / Advisory Findings

### M1. Minor Quote Trim in St. Bernard of Clairvaux (*Second Sermon for the Circumcision*)
- **Locations:** `sections/03-detailed-commentary.tex:55`, `sections/04-lane-eighth-day-circumcision-and-saving-name.tex:45`, `sections/14-concise-commentary.tex:20`
- **Note:** All three place `` ``called, not given'' `` in quotation marks. The inspected witness (`Browne & Nolan 1921`, p. 432) reads `"It was called, but not given."` Restore `"called, but not given"` or paraphrase without quotation marks.

### M2. St. Robert Bellarmine's Explicit Attribution to St. Augustine
- **Locations:** `sections/01-opening.tex:14`, `sections/03-detailed-commentary.tex:14`, `sections/07-lane:34`, `sections/08-comparison.tex:22`, `sections/14-concise-commentary.tex:44`
- **Note:** The quotation `"not by the sword but by the cross"` is credited solely to St. Robert Bellarmine, whereas Bellarmine (`O'Sullivan 1866`, Ps. 97, exp. 1) explicitly writes `"and, finally, as St. Augustine says, conquered the world, not by the sword but by the cross."` Mentioning that Bellarmine repeats St. Augustine's line makes the attribution exact.

### M3. Contextual Locus Precision for St. Ambrose (*Expositio in Lucam* VII.6 vs. Book II)
- **Locations:** `sections/03-detailed-commentary.tex:52`, `sections/04-lane:35`, `sections/14-concise-commentary.tex:15`
- **Note:** The exact phrase `octava enim die facta est resurrectio` (CSEL 32.4 spells `octaua`) stands genuinely at *Expositio in Lucam* VII.6, where Ambrose expounds Luke 9:28 ("about eight days after," the Transfiguration). In Book II of the exact same tracked artifact, commenting directly on Luke 2:21–23, Ambrose writes `eo per octauum circumcisionis diem culpae totius futura purgatio resurrectionis praefigurabatur aetate` ("by the eighth day of circumcision the future purging of all guilt in the age of the resurrection was prefigured"). Citing Book II alongside VII.6 (or noting VII.6's context) prevents readers from assuming VII.6 is Ambrose's direct commentary on Luke 2:21.

### M4. Repetitive "Shortest Gospel in the Entire Roman Missal" Refrain & Holy Name Sharing
- **Locations:** `sections/01-opening.tex:3`, `02-appointed-text.tex:77`, `04-lane:6`, `11-concise-inventory.tex:12`, `13-concise-themes.tex:21`, `14-concise-commentary.tex:9`, `20-homily.tex:1`
- **Note:** Checking `src/sources/calendars/roman-1962/propers.yaml` confirms Luke 2:21 is indeed a single-verse Gospel — shared identically with the Feast of the Most Holy Name of Jesus (*Ssmi Nominis Iesu*). Repeating `"the shortest Gospel in the entire Roman Missal"` seven times across the leaf turns a helpful factual detail into a refrain (`editorial.md` § *Say it once*); state it clearly once per document and note its sharing with the Holy Name where appropriate.

### M5. Homily Proper-by-Proper Inventory & Preacher's Own Voice (`sections/20-homily.tex`)
- **Locations:** `sections/20-homily.tex:1–21`, `sections/21-homily-note.tex:4`
- **Note:** At ~1,569–1,593 spoken words, the length hits the 1,300–1,700 target cleanly. However, the spoken text marches sequentially through virtually every proper by liturgical name (Introit, Gospel, Alleluia, Epistle, Collect, Gradual, Offertory, Secret, Communion, Postcommunion) and names six Fathers/Doctors aloud (Bernard, Alphonsus, Cyril, Chrysostom, Leo, Augustine). Under `propers-three-documents.md` (§ *The homily*: `"Let the larger research inform the whole without reciting an inventory of every minor proper"`, `"Gloss only what a congregation that hears this Mass every year would not know; explaining the Gradual to it is condescension"`), dropping minor proper labels ("That is why the Alleluia stops us...", "in the Introit, Gradual, and Communion", "when the Offertory proclaims") and letting the preacher carry one tighter exegetical thread in plain speech will elevate the homily from a skillful study-condensation into true parish proclamation. Recompute the exact spoken word count in `21-homily-note.tex:4` after fixing **B4**, **B6**, and **B8**.

### M6. Heavy Threefold Repetition Inside the Expansive Study
- **Locations:** `sections/03-detailed-commentary.tex` (5,377 words) vs. `sections/04–07` (9,871 words) vs. `sections/08-comparison.tex` (1,963 words)
- **Note:** Major patristic arguments (Bernard's sixfold "oil poured out" mapping, Jerome's `PHELE/IOES/EL/GIBBOR` & Seventy shrinking from calling a Child God, Chrysostom's charioteer, Augustine's *salutare* = Simeon's Infant, Bellarmine's civic advice to rulers, Schuster's Pantheon-to-Trastevere history) are narrated at length in `03-detailed-commentary.tex`, narrated again in `04–07`, and summarized a third time in `08-comparison.tex` (making the expansive PDF 42 pages). Under `guidance/editorial.md` (§ *Say it once*) and `propers-three-documents.md` ("Give each substantial argument one fullest home"), trimming `03-detailed-commentary.tex` so it establishes literary context, liturgical adaptations, and concise reception landmarks while leaving the fullest theological exposition to `04–07` would tighten the expansive study considerably (still comfortably inside 20–50 pp.).

### M7. Historical Tense on 1917 CIC Obligation & Author-List Shorthand in Concise Themes
- **Locations:** `sections/11-concise-inventory.tex:4`, `sections/13-concise-themes.tex:5, 31–36`
- **Note:** `13-concise-themes.tex:5` says Friday, 1 January 2027 `"keeps universal holy day of obligation status under the 1917 Code of Canon Law"` (and `11-concise-inventory.tex:4` says `"1 January 2027: ... universal holy day of obligation (1917 Code of Canon Law)"`). Because the 1917 Code was superseded on 27 November 1983 (as `09-scope.tex:9` and `15-concise-apparatus.tex:7` rightly state), rephrase concisely so 2027 obligation is not misstated as governed *presently* by the 1917 Code (`"stood among the universal holy days of obligation in the 1917 Code of Canon Law in force when the 1962 Missal was promulgated"`). Also, `13-concise-themes.tex:31–36` lists bare author stacks per interpretation (e.g., `"Cyril of Alexandria, Bernard, Aquinas, Bede, Ambrose, and Alphonsus on Luke 2:21 and Is. 9:6"`), where Alphonsus did not comment on Is. 9:6 in our cited locus; tighten to credit only what each author expounds.

---

## Verified Primary-Source Spot-Check Table (12 Direct Source Checks)

Every row below was checked directly against the tracked files under `src/sources/` on 2026-12-21:

| # | Author / Source & Cited Locus | File Checked on Disk (`src/sources/...`) | Claim / Quote in Study | Outcome |
|---|---|---|---|---|
| 1 | **1962 Missal / Pustet 1862** (pp. 30–31) & `propers.yaml` — Collect, Secret, Postcommunion, 7 Scriptural Propers | `calendars/roman-1962/propers.yaml` (L28906–29070); `works/catholic-church/missale-romanum/editions/pustet-ratisbon-1862/artifacts/missale-romanum-1862-text-f34bc7cf/missale-romanum-1862-text.txt` (L16573–16674) | Full Latin texts in `02-appointed-text.tex` | **MATCH** (wording, liturgical adaptations, and 1962 orthography verified) |
| 2 | **Lasance & Walsh (1945)** — Collect p. 1403, Secret p. 205, Postcommunion p. 169, Preface p. 798, *Communicantes* pp. 799–800 | `works/francis-xavier-lasance/the-new-roman-missal/editions/benziger-revised-1945/artifacts/{receiving-jan1-pointing-reuse-20261026-2804f73c, resume-orations-phase2-2026-10-23-5a4e83f7, resume-lexical-resume-20261025-jan1-final-262d464a, english-completion-20261029-ordinary-prefaces-complete-a-en, proper-communicantes-heads-en-20261026-57552729}/` | `02-appointed-text.tex` English witnesses vs. `07-lane:46` Preface quote | **`02-appointed-text`: EXACT MATCH; `07-lane:46`: FAIL (B2)** — quotes unregistered non-Lasance text |
| 3 | **Douay–Rheims (Challoner)** — Is. 9:6; Pss. 97:1–4, 88:12,15; Tit. 2:11–15; Heb. 1:1–2; Luke 2:21 | `works/english-college-of-douay/douay-rheims-bible/editions/challoner-gutenberg-1581/artifacts/verse-text-{27-isaias,21-psalms,49-luke,63-titus,65-hebrews}-*/` | `02-appointed-text.tex` vs. `06-lane:6` & `20-homily:13` | **`02-appointed-text`: EXACT MATCH; `06-lane:6` & `20-homily:13`: FAIL (B6)** — silently altered inside quotes |
| 4 | **St. Bernard of Clairvaux**, *First & Second Sermons for Circumcision* (Browne & Nolan 1921, pp. 423–434) | `works/bernard-of-clairvaux/st-bernards-sermons-for-the-seasons-volume-1/editions/1921-dublin-browne-and-nolan/artifacts/ia-djvu-text-a66ad9a3/stbernardssermon0001prie_y4z3_djvu.txt` | `"abridged"`, Lev. 21:11, eighth day crown & 8th beatitude (p. 431), `"called, not given"` (p. 432), `"oil poured out"` across 6 titles of Is. 9:6 (pp. 432–434) | **MATCH WITH MINOR TRIM (M1)** — p. 432 reads `"It was called, but not given."` |
| 5 | **St. Cyril of Alexandria**, *Commentary on Luke*, Sermon III (Payne Smith 1859, pp. 18–22) & *In Isaiam* I (PG 70) | `works/cyril-of-alexandria/commentary-on-luke/.../cyril-on-luke-01-sermons-01-11.txt`; `works/cyril-of-alexandria/commentarius-in-isaiam/.../source.txt` | Legislator under his own decrees, Joshua ("Jesus of old") stone knives across Jordan, eighth day; PG 70 Manichaeans, Cross/arm on shoulder, John 3:33–34 & 15:15, *hygieia* = Resurrection | **EXACT MATCH** |
| 6 | **St. John Chrysostom**, *Homilies on Titus*, Homily V (NPNF I.13) | `works/nicene-and-post-nicene-fathers/series-1-volume-13/.../source.txt` | `"two appearings"`, `"Ungodliness relates to doctrines, worldly lusts to a wicked life"`, charioteer & gentle horse on avarice, `"Where are those who say that the Son is inferior to the Father?"`, `"selected from the rest, and having nothing in common with them"` | **EXACT MATCH** |
| 7 | **St. John Chrysostom**, *Homilies on Hebrews*, Homily I (§§1–2, NPNF I.14) | `works/nicene-and-post-nicene-fathers/series-1-volume-14/.../source.txt` | `"They had Moses for their teacher, we, Moses' Lord"`, `"whoever is spent in the conflict..."`, `"in [His] Son" = "through"` **vs.** `05-lane:34` `"as if one should say to a combatant who is growing weary, 'Be of good cheer, the struggle is almost finished'"` | **PARTIAL / FAIL (B1)** — `"combatant... Be of good cheer, the struggle is almost finished"` is **fabricated** |
| 8 | **St. Thomas Aquinas**, *Summa Theologiae* III, q. 37, aa. 1–2 (Latin) & *Catena Aurea in Lucam* (Oxford 1843, pp. 76–79) | `works/thomas-aquinas/summa-theologiae/.../sth4027-text-9c530903/source.txt`; `works/thomas-aquinas/catena-aurea-in-lucam/.../source.txt` | 7 causes, ad 1 (ceased at Passion), Bede/Ambrose/Epiphanius/Athanasius/Origen in *Catena Aurea* **vs.** Apollinarians (`04-lane:18`) & *Orient* (`04-lane:56`, `08:31`, `14:20`) | **PARTIAL / FAIL (B5)** — Aquinas says `corpus Christi esse divinitati consubstantiale` (not "denied rational soul") and `oriens` refers to the **Incarnation** (not "eternal origin from the Father") |
| 9 | **St. Jerome**, *In Isaiam* III (PL 24) & *In Titum* (PL 26) | `works/jerome/commentarii-in-isaiam/.../source.txt`; `works/jerome/commentariorum-in-epistolam-ad-titum/.../source.txt` | `PHELE`, `IOES`, `EL`, `GIBBOR`, Seventy shrinking from calling a child `Deus`, Cross & strong arm; `Ubi est serpens Arius? ubi Eunomius coluber?`, `periousios` / `SGOLLA` in Deut. 7:6 & Ps. 134:4 | **CONTENT MATCH / MARKING FAIL (B7)** — direct English renderings in quotes lack required inline own-rendering labels |
| 10 | **St. Augustine**, *Enarr. in Pss.* 97 & 88 (NPNF I.8) & *Sermones* 185.1, 191.1 (PL 38) | `works/augustine/enarrationes-in-psalmos/.../source.txt`; `works/augustine/sermo-{185,191}/.../185.1.txt, 191.1.txt` | `"The new man knoweth this..."`, `"This very right hand, this very arm, this very salvation..."`, `"strong is the unity of Christ"`, `"I should fear the preparation of Thy seat..."`, `Perisses, nisi venisset`, `factus est in matre quam fecerat` | **CONTENT MATCH / MARKING FAIL (B7)** — PL 38 English quotes unmarked as own renderings |
| 11 | **St. Robert Bellarmine**, *Commentary on the Book of Psalms*, Pss. 97 & 88 (O'Sullivan 1866) | `works/robert-bellarmine/commentary-on-the-book-of-psalms/.../text.txt` | `"to worship the crucified"`, `"not by the sword but by the cross"`, `"not by the spear or the sword"`, `"actual faith, united with knowledge, that moves the will to love and to desire"`, `"to prevent rather than to punish crime"` | **MATCH WITH ATTRIBUTION NUANCE (M2)** — Bellarmine cites St. Augustine for `"not by the sword but by the cross"` |
| 12 | **St. Leo the Great** (Sermons XXI, XXII, XXIV, NPNF II.12), **Ambrosiaster** (PL 17), **Theodoret** (PG 82), **St. Ambrose** (CSEL 32.4), **St. Alphonsus** (Grimm 1886, pp. 316–317), **Bl. Schuster** (1924, pp. 395–398), **Hadrianum** (Wilson 1915, p. 16), **Sicard** (PL 213), **Beleth** (PL 202), **Rupert** (PL 170) | Respective tracked artifacts under `src/sources/works/` | Leo `"birthday of the Life"`, `"royal Virgin"`, `"condescension of Pity not the failing of Power"`, Heb. 1:1; Ambrosiaster `in quo Dei Patris videbitur potestas et gloria`; Theodoret *polymeros*/*polytropos* & Vineyard; Ambrose `octaua enim die facta est resurrectio`; Alphonsus pp. 316–317; Schuster `"scattered rays... Sun of Justice"`; Hadrianum fol. 19v; Sicard V.7; Beleth cap. 71; Rupert *diapason* | **MATCH** (see **M3** for Ambrose VII.6 vs. Book II context nuance) |

---

## Revision Checklist for the Authoring Lane

1. Remove the fabricated Chrysostom quotation in `05-lane:34` and replace `"weary athletes"` / `"tired runner"` across `08-comparison`, `14-concise-commentary`, and `20-homily` with Chrysostom's real text (**B1**).
2. Replace the unauthorized Nativity Preface quotation in `07-lane:46` with Lasance 1945 or indirect prose (**B2**).
3. Replace all 18 raw Markdown `**...**` instances in `04`, `05`, `06`, `07`, `08`, and `14` with valid LaTeX, rebuild PDFs and web Markdown, and refresh `web-edition.toml` (**B3**).
4. Fix the factual Introit error in `20-homily:19` (**B4**).
5. Correct Aquinas *ST* III, q. 37, a. 1 (`corpus Christi esse divinitati consubstantiale`) at `04-lane:18` and *ST* III, q. 37, a. 2, ad 1 (*Orient* = mystery of the Incarnation) at `04-lane:56`, `08-comparison:31`, and `14-concise-commentary:20` (**B5**).
6. Stop presenting altered/stitched Tit. 2:11–15/14 text in double quotes as verbatim Douay–Rheims in `06-lane:6` and `20-homily:13` (**B6**).
7. Mark all direct English translations from PL 26 Jerome and PL 38 Augustine inline as this study's own rendering, or convert them to indirect paraphrase (**B7**).
8. Remove `"Catholic theology teaches"`, `"our verified sources"`, `"carry this interpretation directly"` roll calls, `"synthesized here"` / `"every prayer and chant echoes"` closers, unsupported `"deliberately"` compiler-intent claims, `"Notice"` / `"Listen"` directives, next-breath rhetorical questions, and AI praise-adjectives/clichés across all reader-facing sections (**B8**).
9. Address minor/advisory items **M1–M7** where practical during the same pass, especially tightening `20-homily.tex` and re-verifying the spoken word count in `21-homily-note.tex`.
