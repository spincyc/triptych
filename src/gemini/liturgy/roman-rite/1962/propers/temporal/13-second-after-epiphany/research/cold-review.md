# Blind Cold Review and Remediation Record — Second Sunday after the Epiphany (*Dominica II post Epiphaniam*, 1962)

- **Leaf:** `gemini/liturgy/roman-rite/1962/propers/temporal/13-second-after-epiphany`
- **Cold Review Date:** 2026-12-28
- **Initial Independent Blind Cold-Review Verdict:** `REVISE_AND_RECHECK` (7 Blocking findings `B1`–`B7`, 6 Advisory findings `A1`–`A6` from independent blind cold review; plus 1 Blocking mechanical `tools/web-edition` finding `B8` detected under the workspace pinned venv).
- **Remediation Date:** 2026-12-28
- **Post-Remediation Status:** All 8 Blocking findings (`B1`–`B8`) and all 6 Advisory findings (`A1`–`A6`) fully remediated against primary sources in `src/sources/` and re-verified on final untouched bytes across all content, schema, binding, print, and official pinned-venv web-edition gates.

---

## 1. Blocking Findings (`B1`–`B8`) and Applied Fixes

### `B1` — Fabricated / Misattributed Honorius of Autun Citation (*Gemma animae* III.68)
- **Finding:** *Gemma animae* III.68 (PL 172, col. 661) treats Lenten catechumen readings (*De duabus lectionibus*), not Epiphany/Cana, and the antiphon *Hodie caelesti sponso* does not appear in PL 172.
- **Remediation:** Removed Honorius Augustodunensis completely from `proper-components.toml` (Lane IV `authors`), `sections/07-lane-one-body-diverse-gifts-and-catholic-jubilation.tex`, `sections/08-comparison.tex`, `sections/10-references.tex`, `sections/14-concise-commentary.tex`, `sections/15-concise-apparatus.tex`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml` (removed former binding #62), and `research/source-dispositions.toml`. Lane IV remains carried by six Fathers/Doctors plus three verified supporting witnesses (Theodoret on Rom. 12, Cornelius a Lapide, Dom Prosper Guéranger).

### `B2` — Chrysostom *Homilies on Romans* XXII Misattribution on Rom. 12:16
- **Finding:** `sections/07` attributed to Chrysostom on Rom. 12:16 that Christ "walked among fishermen and stooped even to wash Judas's feet" (and `research/interpretations.md` read "as Christ kissed Judas"). Direct verification in NPNF I.11 (`ccel-text-8bdb50c6`) confirmed that the Judas illustration belongs to *Homily XXI* (almsgiving) and speaks of Christ kissing Judas, whereas *Homily XXII* on Rom. 12:16 urges associating personally with the lowly because *"there is no rich and poor in Christ,"* reaching out a hand *"not by means of others, but in thine own person, as a father taking care of a child, as the head taking care of the body."*
- **Remediation:** Replaced the erroneous Judas clause in `sections/07-lane-one-body-diverse-gifts-and-catholic-jubilation.tex` and `research/interpretations.md` (and reflected the exact *Homily XXII* language in `sections/14-concise-commentary.tex`) with Chrysostom's verified verbatim *Homily XXII* exposition of Rom. 12:16.

### `B3` — Gregorian *Hadrianum* (Wilson 1915) Loci & Papal Proper vs. Supplement Conflation (and Old Gelasian Page Number)
- **Finding:** The Christmas Day Mass Secret (*In Natale Domini ad Sanctum Petrum*, *Super oblata*) stands on **p. 11, fol. 15r** of Wilson 1915 (not p. 13, which is St. Stephen), inside the **papal Gregorian *Hadrianum* proper** (spelling *noua unigeniti tui natiuitate*), whereas *VIIII. Dominica II post Theophania* stands wholly on **p. 164, fol. 160r** (not pp. 164–165 / fol. 160v, which is *Dominica III*) inside the **Supplement to the *Hadrianum*** (after the *Hucusque* preface, p. 145). In addition, the Old Gelasian eighth-century Appendix stands on Wilson 1894 **p. 321** (Gerbert p. 19).
- **Remediation:** Verified every line directly in `pdf-text-layout-6ca97fd7` (lines 2809–2860 and 10487–10505) and `historical-book-ocr-e4500b54` (p. 321), and corrected every occurrence across `propers/verified.md`, `research/scope.md`, `research/source-bindings.toml`, `research/source-dispositions.toml`, `sections/01`, `02`, `03`, `09`, `10`, `13`, `14`, and `15`.

### `B4` — Source Bindings, Source Dispositions, Unused Theodoret PG 80, Unbound *De Civitate Dei* X.6, and Bede PL 94 Numbering
- **Findings:**
  1. `research/source-dispositions.toml` had 20 mid-word truncated `locus` strings and 12 collapsed multi-loci entries.
  2. Theodoret of Cyrus *Interpretatio in Psalmos* (PG 80) was bound and listed in Lane IV, Scope, and References without substantive engagement in the prose.
  3. Augustine *De Civitate Dei* X.6 appeared in `research/scope.md` and `research/interpretations.md` despite being unbound and unused.
  4. Bede's homily was cited as *Homilia XIV* / *Hom. I.14* in PL 94, whereas in Migne PL 94 (cols. 68–74) it is numbered ***Homilia XIII*** (= CCSL 122 *Hom. I.14*).
  5. Default `source-dispositions` print-closure mode checks 3 unhydrated external PDF ancestors (shared with sibling exemplar `12-baptism-of-the-lord`).
- **Remediation:**
  1. Rebuilt `research/source-dispositions.toml` cleanly across all **60** final bindings using `scripts/_proper_study.py`'s `binding_digest()`, giving complete non-truncated `locus` descriptions for every passage binding and full `; `-joined loci for every multi-locus binding (33 `not-commentary`, 17 `admitted` across 32 verified Catena `passage_ids`, 10 `deferred`).
  2. Removed unused Theodoret PG 80 (*Interpretatio in Psalmos*) cleanly from `research/source-bindings.toml`, `research/source-dispositions.toml`, `research/scope.md`, `sections/07`, `09`, `10`, and `15` (retaining Theodoret strictly on Romans 12 where actively quoted).
  3. Removed unbound/unused Augustine *De Civitate Dei* X.6 from `research/scope.md` and `research/interpretations.md`.
  4. Standardized Bede's citation everywhere (`source-bindings.toml`, `source-dispositions.toml`, `research/scope.md`, `research/interpretations.md`, `sections/05`, `06`, `08`, `10`, `14`, `15`, `21`) to *Homilia XIII* (Migne PL 94, cols. 68–74; CCSL 122, *Hom. I.14*).
  5. Confirmed `source-dispositions --mode source` and `_proper_study.py check --phase content --mode source` pass with exit 0, and explicitly recorded the three unhydrated remote PDF ancestors shared with exemplar `12-baptism-of-the-lord` in `research/production-review.md` and below.

### `B5` — Internal Pipeline / Repository Vocabulary on Reader-Facing Surfaces
- **Finding:** `sections/09-scope.tex`, `sections/15-concise-apparatus.tex`, and `sections/21-homily-note.tex` contained internal pipeline/repository phrases (`not locally hydrated`, `locally verified`, `locally tracked repository files`, `offline ... without live network requests`, `registered page-image collations`, `Every interpretive lane`).
- **Remediation:** Rewrote the affected paragraphs in `sections/09-scope.tex`, `sections/15-concise-apparatus.tex`, and `sections/21-homily-note.tex` into natural scholarly book prose and verified via regex audit across all `sections/*.tex` that zero internal pipeline/repository tokens remain.

### `B6` — Unexpanded Abbreviations on First Use in Independent Editions
- **Finding:** `RG` was unexpanded on Page 1 of `synthesis.tex` (`sections/11-concise-inventory.tex`), and `\work{AH}` and `\work{Gen.~litt.}` were unexpanded in `sections/08-comparison.tex` and `sections/14-concise-commentary.tex`.
- **Remediation:** Expanded `RG` on Page 1 of `synthesis.tex` (`1960 General Rubrics (RG) 111 b`), replaced `\work{AH}` with `\work{Against Heresies}` in `sections/08` and `14`, replaced `\work{Gen.~litt.}` with `\work{De Genesi ad litteram}` in `sections/14`, and ensured all series abbreviations (`PG`, `PL`, `NPNF`, `CSEL`, `ANF`, `CCSL`) expand on first use in `synthesis.tex`.

### `B7` & `B8` — Official Pinned-Venv `tools/web-edition` Failure (`proper-*` Anchor) & Missing Pinned Receipts
- **Findings:**
  - `B8`: Running official `tools/web-edition` under the workspace pinned venv failed with `undeclared schema-2 rendered proper anchor(s): proper-by-proper-textual-and-liturgical-grounding` because `sections/03-detailed-commentary.tex` began its heading with `Proper-by-Proper...`.
  - `B7`: `web-edition.toml` lacked canonical `tools/web-edition` receipts generated under the workspace pinned venv (`/home/ksh/git/worktrees/gemini/triptych/propers/.scratch/venv/bin`, `Markdown==3.11.4`, `deflate==0.9.0`).
- **Remediation:**
  - Renamed `\section{Proper-by-Proper Textual and Liturgical Grounding}` in `sections/03-detailed-commentary.tex` to `\section{Detailed Commentary on Each Proper}` (`\runninghead{Detailed Commentary}`), matching sibling exemplar `12-baptism-of-the-lord`.
  - Executed official `tools/web-edition --provider gemini --output .scratch/lane-1962-13-en/web-verified liturgy/roman-rite/1962/propers/temporal/13-second-after-epiphany` under the pinned workspace venv (`Markdown==3.11.4`, `deflate==0.9.0`): **exit 0**.
  - Executed the canonical `tools/web-edition` converter (`we.convert_markdown` / `we.edition_selection`) under the same pinned venv for `synthesis` and `homily`, audited all three rendered Markdown and HTML outputs (0 raw TeX macros, 0 empty `<th>`, 100% resolved fragment links: 71/71 main, 17/17 synthesis, 3/3 homily), and updated `web-edition.toml` with the final SHA-256 digests and rendered word counts.

---

## 2. Advisory Findings (`A1`–`A6`) and Applied Refinements

- **`A1` (Homily Preachability & Plain Prose Register):** Replaced all six lecturer imperatives in `sections/20-homily.tex` (`Pause over`, `Look next`, `And notice`, `Listen again`, `And notice the exact phrase`, `And look`), replaced `"on a Tuesday afternoon"` with `"in ordinary parish life"`, reduced Chrysostom name-stacking in ¶10 (naming Chrysostom once on cheerfulness and voicing the envy and persecutor counsel directly as the preacher), and pruned `"Notice"`, `"See with what"`, `"striking"`, `"ironclad"`/`"airtight"`/`"unimpeachable"`, `"in miniature"`, `"cohere without flattening real patristic debate"`, and text-as-agent `"responds"`/`"answering"` across `sections/01`–`15`.
- **`A2` (Jargon & *Metretes* Harmonization):** Removed `"carrying"` before `"Fathers"` (`sections/04`, `06`), replaced `"formulary"` in reader body prose with `"Mass"` (`sections/01`, `03`, `04`, `05`, `07`), and harmonized `sections/03` (`roughly nine to ten gallons`) with `sections/20` (`twenty or thirty gallons` for two or three measures).
- **`A3` (Chrysostom `"watery"` Quotation Precision):** Verified NPNF I.14 *Homily XXII* § 3 (`ccel-text-e26f55f8`) contains zero occurrences of `"watery"` and reads verbatim `"men who in nothing differ from water, so cold, and weak, and unsettled"`. Quoted that verbatim phrase in `sections/06` and `sections/14` and used unquoted `"cold, unsettled wills"` in `sections/06` (Moral), `08`, `14` (table), `20`, and `21`.
- **`A4` (Theodoret Rom. 12:9 Alignment):** Replaced the Greek *kollomenoi* gloss in `sections/07` (and removed `+ PG 82 Greek` in `research/scope.md`) with Theodoret's bound English wording (`complete-commentary-c6dbdc29`): *"to the performance of good deeds bids us closely be connected, our affections serving thereto as it were a cement."*
- **`A5` (`01-opening.tex` & `14-concise-commentary.tex` Tightening):** Tightened the four preview bullets in `sections/01-opening.tex` to crisp two-sentence orientation and trimmed long series parentheticals from body prose in `sections/14-concise-commentary.tex` while keeping `synthesis.pdf` squarely at 10 physical pages.
- **`A6` (Homily `\vbox` & Colophon-Spill Audit):** Recompiled all three PDFs after remediation and inspected final-pass `.log` files and rendered PNG previews (`hom-1..4.png`, `syn-01..05.png`, `syn-09..10.png`, `main-36..37.png`). Result: **0 overfull `\hbox`**, **0 overfull `\vbox`** across all three PDFs (including `homily.pdf`, where both minor `\vbox` warnings disappeared), **0 undefined references**, and **0 colophon-only spill pages** across all three editions.

---

## 3. Post-Remediation Verification Receipts

- `tools/proper-chronology record ... --check` & `annotations ... --presentation orientation-v4 --check`: **exit 0**
- `tools/document-types refresh --leaf gemini/.../13-second-after-epiphany`: **exit 0** (`current`)
- `tools/source-library validate --bindings .../research/source-bindings.toml`: **exit 0** (`bindings=60`)
- `python3 scripts/_proper_study.py source-dispositions --mode source`: **exit 0** (`60` dispositions: `33 not-commentary`, `17 admitted` / `32` verified Catena `passage_ids`, `10 deferred`; default print-closure mode shares the 3 unhydrated external PDF ancestors noted in `research/production-review.md`)
- `python3 scripts/_proper_study.py check --phase content --mode source --require-presentation --require-format --require-authority --require-orientation-v4 --require-source-dispositions`: **exit 0**
- `tools/check-content-preflight`: **exit 0** (`60` bindings, `45` references all used, `0` house-voice/meta-label defects)
- `tools/check-generation-metadata`: **exit 0**
- `tools/check-web-edition`: **exit 0**
- `tools/document-schema check --phase content --run-gates`: **exit 0**
- `tools/print-document build` (`research` 37 pp., `synthesis` 10 pp., `homily` 4 pp.) + `tools/check-proper-components --phase artifacts --aux`: **exit 0** on all three editions
- Official pinned-venv `tools/web-edition` (`Markdown==3.11.4`, `deflate==0.9.0`): **exit 0** on `main` (`a3921deece0a94ab2498ed16ce12eb4ddeef448d12a828e2c8a0ffb57e847397`), `synthesis` (`cca3013dd66f739a92a3de46689db33600a276eee0985a09453c15dc387bfbe1`), and `homily` (`09d6c4b952dede37d860f655e6d4d3e3739b02e217163c884d80f15351cfd609`).
