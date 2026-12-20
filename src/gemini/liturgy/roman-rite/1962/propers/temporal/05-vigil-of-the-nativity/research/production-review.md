# Production Remediation Review

- **Document:** `liturgy/roman-rite/1962/propers/temporal/05-vigil-of-the-nativity` (`en-US`, Google Gemini)
- **Occasion:** Vigil of the Nativity of the Lord (*In vigilia Nativitatis Domini*, Thursday, 24 December 2026, 1962 *Missale Romanum*)
- **Remediation date:** 2026-12-20
- **Source of findings:** Independent blind-reader cold review in `research/cold-review.md` (left untouched as permanent review record)
- **Remediation status:** **ALL 6 Blocking (`B1`–`B6`), 4 Important (`I1`–`I4`), and 8 Minor (`M1`–`M8`) findings remediated and verified.**

---

## Blocking Findings (`B1`–`B6`)

### `B1` — Verbatim Collect (Lasance 1945) & Homily Quotation Fidelity
- **Remediated in:** `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex`, `sections/13-concise-themes.tex`, `sections/20-homily.tex`, `sections/21-homily-note.tex`.
- **Changes made:**
  - Replaced the altered/composite Collect quotations in `07`, `13`, and `20` with the exact verbatim Lasance & Walsh 1945 Collect (p. 133): `"O God, Who dost gladden us year by year with the expectation of our redemption, grant that we, who now with joy receive Thine only begotten Son as our Redeemer, may behold Him also without fear, when He cometh as our judge, our Lord Jesus Christ."`
  - Removed all quotation marks around non-Douay–Rheims English paraphrases of the adapted Introit/Gradual (`Hodie scietis`), Gradual verse (`Ps. 79:2–3`), and Septuagint Communion (`Is. 40:5`) in `20-homily.tex`, rendering them cleanly in indirect pastoral prose while keeping every quoted Scripture verse (Matt. 1:18–21, Rom. 1:3–6, Ps. 23:7) 100% verbatim Challoner Douay–Rheims.
  - Updated `21-homily-note.tex` so its textual/translation disclosure accurately distinguishes verbatim Challoner Douay–Rheims quotes, the verbatim Lasance 1945 Collect, and indirect prose summaries from the Latin Missal.

### `B2` — Chrysostom *Homilies on Romans* (`Homily I`) & Jerome *In Matthaeum* (`liber-1-2`)
- **Remediated in:** `sections/03`, `05`, `08`, `10`, `14`, `15`, `21`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, `research/source-dispositions.toml`.
- **Changes made:**
  - Corrected every citation of Chrysostom's exposition of Rom. 1:1–6 (including `horisthentos`'s five proofs and the humbling of imperial Rome) from `Homily II` / `Homilies I–II` to **`Homily I`** (`PG 60`), updated binding locus to `["1"]`, and dropped unused `homily-02` from `source-dispositions.toml`.
  - Replaced wrong Jerome *In Matthaeum* Catena passage IDs (`liber-1-18`..`21`, which cover Matt. 6–7) with the verified Matt. 1:17–25 passage ID **`passage.jerome.commentariorum-in-evangelium-matthaei.2026-sophia-scriptura-pl26-latin.liber-1-2`** (`loci = ["liber-1.2"]`, `PL 26:23c–26a`).

### `B3` — Augustine PL 36 Witness for Ps. 67 [68] § 18, Origen Standing/Censures, and Narrowed Origen Locus (`Book I, § 5`)
- **Remediated in:** `sections/03`, `05`, `08`, `09`, `10`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, `research/source-dispositions.toml`.
- **Changes made:**
  - Bound the tracked Latin Migne PL 36 witness (`artifact.augustine.enarrationes-in-psalmos.latin-migne-corpus-corporum-wikisource-web-2026-09-05.wikisource-part-7-latin-text`, `sha256:7289d79f8428d23775869d315a8ae28bd3ef0462eb7dff0a8cf2185380c6c43c`, `loci = ["67.18"]`) containing `"cum sit unus atque idem"`, removed erroneous `67.1` from the NPNF8 binding, and cited **`Ps. 67 [68], § 18, PL 36`** across `03`, `05`, `08`, `09`, `10`, `14`, `15`.
  - Aligned Origen's standing/censure note (`09-scope.tex`, `15-concise-apparatus.tex`, `research/scope.md`, `source-bindings.toml`) strictly with `author-standing-v1.toml` (Council of Alexandria, 400; local synod of Constantinople under Mennas, 543; conciliar status of the 553 anathemas disputed).
  - Narrowed all Origen Rom. 1:3–4 references from `§§ 4–5` to **`Book I, § 5`** (`loci = ["1.5"]`, dropping `1-4`) and removed the `anima Iesu` mediation clauses at `03` and `05` so Origen is cited strictly for `destinatus` vs. `praedestinatus`.

### `B4` — Early Sacramentary Quotations, Veronese Mass VIII Page, and Lasance Endings
- **Remediated in:** `sections/07`, `09`, `10`, `research/scope.md`, `research/source-bindings.toml`.
- **Changes made:**
  - Removed spurious `quaesumus` from Old Gelasian I.i (`07`, restoring `natalitia`) and Veronese Section XL, Mass V (`07`).
  - Corrected Veronese Mass VIII page citation from `p. 162` to **`p. 164`** (`Section XL, Mass V, p. 162, and Mass VIII, p. 164`) across `07`, `09`, `10`, `research/scope.md`, and `source-bindings.toml`.
  - Corrected `09-scope.tex` Lasance abbreviated hand-missal endings to **`("Who with thee.", "Who with Thee.", "Through the same.")`**.

### `B5` — Deletion of Ten-Proper Closing Roll Calls, Audit-Jargon Cleanup, and Editorial Register Polish
- **Remediated in:** `sections/02`, `03`, `04`, `05`, `06`, `07`, `09`.
- **Changes made:**
  - Deleted all four closing ten-proper certification roll-call paragraphs (`04`, `05`, `06`, `07`), replacing each with a natural, concise theological closing sentence drawn directly from the lane's own argument.
  - Stripped internal audit/digitization leakage (`checked extracts`, `checked text`, `verified Latin or Greek text`, `verified commentaries`, `collation details`).
  - Removed all five repeated body self-narration tags `(in this study's own English of the Latin/Greek, ...)` in `04` and `05` (keeping the single disclosure in `09-scope.tex` and `15-concise-apparatus.tex`).
  - Removed lectern imperatives (`Notice` in `03`), text-as-agent `answering` (`04`), and `weave` metaphor (`06`).

### `B6` — Homily Craft Remediation (`sections/20-homily.tex`)
- **Remediated in:** `sections/20-homily.tex`, `sections/21-homily-note.tex`.
- **Changes made:**
  - Removed all lectern imperatives (`Listen again`, `Notice`) and all guided-tour proper labels (`at the Offertory`, `In the Gradual`, `In the Secret`, `At Communion`, `And after Communion`).
  - Rewrote paragraph 13 so the altar mystery flows continuously without marching mechanically through labeled propers.
  - Collapsed paragraph 14's four stacked closing assignments into **one** unified, text-earned pastoral invitation rooted in St. Joseph's charitable silence, honest confession to the Saviour named Jesus, and drawing fresh breath at the altar before Midnight.
  - Mechanical spoken word count: **1,504 spoken words** (11.1–12.0 min at 125–135 wpm; updated in `21-homily-note.tex`).

---

## Important Findings (`I1`–`I4`)

- **`I1` (1962 rubric precision):** Bound `passage.acta-papal-archives.aas.050.1958-acta-aas-050.instructio-de-musica-sacra-n-83` (`sha256:c89b0da27ea8af71b3a901ae92f09be92fe16d4984146ecdcfca6b343ed7f8d2`) and cited **`nn. 81 a, 83 c`** (`AAS 50, pp. 654–655`) separating the Advent organ prohibition (`n. 81 a`) from vocal accompaniment (`n. 83 c`); replaced `RG 109` with **`RG 30`** (`30, 30 a`) for excluding commemorations on a first-class Vigil across `09`, `10`, `15`, `21`, `research/context.md`, and `source-bindings.toml` (dropping uncited `aas-52-rg-109`).
- **`I2` (Jerome PL 24 columns & Ambrosiaster URL):** Updated Jerome *In Isaiam* Book XI across `03`, `06`, `10`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, and `source-bindings.toml` to **`PL 24 (1845), cols. 415–417`** (`415a–417b`); replaced the raw JSON URL for Ambrosiaster in `10` and `15` with `https://sophiascriptura.com/fathers/ambrosiaster-romanos/`.
- **`I3` (`ST III, q. 29, a. 2` & `21-homily-note.tex` References):** Narrowed Aquinas *Summa Theologiae* references in `04`, `08`, `10`, `research/scope.md`, `research/interpretations.md`, and `source-bindings.toml` to **`III, q. 29, a. 1`** and **`q. 37, a. 2`** (matching `14` and `15`). Reconciled `21-homily-note.tex` `References` strictly to works informing the homily and its note (adding `RG 30, 30 a` and `n. 83 c`, removing unused companion-study-only entries for Hilary, Jerome *In Isaiam*, and Rupert).
- **`I4` (Compiled PDFs, `interpretive-pagination-v1`, & truthful `web-edition.toml`):** Rebuilt all three PDFs in `.scratch/lanes/a3/pdf/`:
  - `main.pdf`: **40 pages** (20–50 pp target; 23/23 anchors verified)
  - `synthesis.pdf`: **10 pages** (10–12 pp target; `check-proper-components --aux` verified: inventory + overview + all 4 senses on p. 1, chronology on p. 2, themes on pp. 3–4, commentary starting on p. 5; 5/5 anchors verified)
  - `homily.pdf`: **4 pages** (4–6 pp target; 2/2 anchors verified)
  - Re-ran Pandoc + site-renderer conversion in `.scratch/lanes/a3/web/` and refreshed `web-edition.toml` with exact post-remediation Markdown SHA-256 hashes, rendered word counts (`25001`, `6352`, `3080`), and truthful inspection metadata.

---

## Minor / Polish Items (`M1`–`M8`)

- **`M1`:** Fixed all five Challoner Douay–Rheims punctuation/spelling slips (`Ex. 16:15` comma in `03`, `Matt. 1:21` period in `03`/`04`, `Ex. 16:7` `And` in `06`, `Rom. 1:3` comma in `20`, `Ps. 79:2` `cherubims` in `20`).
- **`M2`:** Replaced unexpanded `LXX` with `Septuagint` in `01:32` and trimmed redundant `[ST]`, `[PL]`, `[PG]`, `[NPNF]` re-expansions in `04`, `06`, `07`.
- **`M3`:** Changed `"fearless friends"` to `"behold without fear"` in `11-concise-inventory.tex`.
- **`M4`:** Changed `"First Vespers / Midnight Mass"` to `"Midnight Mass"` for the Christmas Preface boundary in `research/context.md`.
- **`M5`:** Unblended the Gradual verse quote in `13-concise-themes.tex` to verbatim Challoner Douay–Rheims with Roman Psalter `appare` noted cleanly.
- **`M6`:** Tightened `01` (`"two sharp contrasts meet the believer at prayer"`) and `05` (`"draws a pointed pastoral lesson for the Church in Rome on Christmas Eve"`).
- **`M7`:** Audited all quotes in `20-homily.tex` against Challoner Douay–Rheims and Lasance 1945 and aligned `21-homily-note.tex`.
- **`M8`:** Recomputed all 58 `binding_sha256` digests in `research/source-dispositions.toml` and verified all automated gates (`proper-chronology`, `document-types refresh`, `check-proper-components`, `check-generation-metadata`, `document-schema check`, `check-web-edition`, `check-pdf-anchors`, and `check-content-preflight --edition leaf`) exit 0.
