# Production Remediation Review

- **Document:** `liturgy/roman-rite/1962/propers/temporal/12-baptism-of-the-lord` (`en-US`, Google Gemini)
- **Occasion:** Commemoration of the Baptism of Our Lord Jesus Christ (*In Commemoratione Baptismatis Domini Nostri Iesu Christi*, second-class feast of the Lord; Wednesday, 13 January 2027, 1962 *Missale Romanum*)
- **Remediation date:** 2026-12-21
- **Source of findings:** Independent blind-reader cold review preserved in `research/cold-review.md`
- **Remediation status:** **ALL 7 Blocking (`B1`–`B7`) and 4 Minor/Advisory (`M1`–`M4`) findings remediated and verified across all three editions, research/control records, compiled PDFs, web editions, and all repository validation gates (all exiting `0`).**

---

## 1. Blocking Findings Remediated (`B1`–`B7`)

### `B1` — Explicit Labelling of Study-Rendered Greek/Latin Quotations & Removal of Composed Chant Translation
- **Before:** Direct English quotations translated from Greek or Latin originals (Cyril PG 73, Jerome PL 24, Hilary PL 9, Gregory the Great PL 76, Bede PL 94, Sicard PL 213) stood in double quotation marks without inline `(this study's own English rendering)` markers or bibliographic notes, contradicting scope statements; `sections/07-lane` L6 placed a study-composed full-sentence translation of the adapted Alleluia/Communion chant inside quotation marks, and `02-appointed-text.tex` L57 used `(our translation: "with gifts")`.
- **After:**
  - Every retained direct English quotation rendered from Greek or Latin originals across `04-lane`–`07-lane` and `14-concise-commentary.tex` is explicitly labelled inline as `(this study's own English rendering)`. Secondary references across `01-opening.tex`, `03-detailed-commentary.tex`, `08-comparison.tex`, `13-concise-themes.tex`, and `20-homily.tex` use unmarked indirect paraphrase beside the cited Latin/Greek terms.
  - Added explicit bibliographic notes in `10-references.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex`, and aligned `09-scope.tex` and `15-concise-apparatus.tex` accurately with the implemented practice.
  - Removed the study-composed chant quotation at `07-lane` L6 (describing the adapted Latin chant in indirect prose) and replaced `(our translation: "with gifts")` in `02-appointed-text.tex` L57 (and unlabelled lexical glosses in `03`, `06`, `07`, `13`, `14`) with unmarked lexical prose.

### `B2` — Corrected Three Patristic Locus and Translator Attributions
1. **St. John Chrysostom, *Homilies on the Gospel of St. John* (NPNF I, Vol. 14):** Corrected all false `Homily XVIII` / `XVII–XVIII` citations on John 1:29–34 (including `"And I knew him not"` and the refutation of apocryphal childhood miracles) to **Homily XVII, §§ 1–3** (and § 3 specifically for childhood miracles) across `03`, `04`, `08`, `10`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml`.
2. **St. Ephrem the Syrian, *Hymns for the Feast of the Epiphany* (NPNF II, Vol. 13):** Corrected `trans. John Gwynn` / `trans. J. Gwynn` to **`trans. Albert Edward Johnston, ed. John Gwynn`** across `10-references.tex`, `14-concise-commentary.tex`, and `15-concise-apparatus.tex`.
3. **Sicard of Cremona, *Mitrale* (Migne PL 213):** Corrected `col. 236` and `cols. 235–238` to **PL 213, col. 239** (and `cols. 235–240, esp. col. 239` where spanning Book V, chs. 9–10) across `03`, `07`, `08`, `10`, `14`, `15`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml`.

### `B3` — Restored Character-for-Character Verbatim Challoner Douay–Rheims
- Restored exact fidelity to the bound `challoner-gutenberg-1581` TSV artifacts across `sections/02-appointed-text.tex`, `propers/verified.md`, and verbatim inline quotations (`01`, `04`, `05`, `07`, `13`, `14`, `20`):
  - `Matt. 2:2`: restored capital `East` (`in the East`).
  - `John 1:29–34`: restored all 10 exact Challoner punctuation and capitalization points (`coming to him; and he saith: Behold the Lamb of God. Behold him who taketh away... This is he of whom I said:... And I knew him not: ... from heaven; and he remained upon him. And I knew him not: but he who sent me to baptize with water said to me: He upon whom thou shalt see the Spirit descending and remaining upon him, ... And I saw: and I gave testimony that this is the Son of God.`).
  - `Ps. 71:2`: printed the complete verbatim verse (`...thy justice: To judge thy people with justice, and thy poor with judgment.`) with an explicit parenthetical note that the Introit verse sings the opening clause through `"thy justice"`.

### `B4` — Eliminated All Process/Audit Self-Narration and Unsupported Compiler-Intent Claims in Body Prose
- Removed `"carry this interpretation directly from verified sources"` (`05-lane` L8), `"(this link across the liturgical prayers is an editorial synthesis...)"` (`05-lane` L40), `"Inspecting the Fathers directly... neither invented by modern editors..."` (`06-lane` L8), `"an editorial synthesis grounded directly in these verified patristic links"` (`06-lane` L42), the editorial-synthesis paragraph disclaimer at `07-lane` L8, `"(an editorial synthesis across the prayers)"` (`14-concise-commentary.tex`), and `"three deliberate changes"` (`02-appointed-text.tex` L57). Methodological scope boundaries remain strictly in `09-scope.tex`, `15-concise-apparatus.tex`, and `research/interpretations.md`.

### `B5` — Whole-Formulary 10-Element Coverage Across All Four Lanes & Interleaved Concise Commentary
- Extended each expansive lane (`04-lane`–`07-lane`) so all 10 declared `element_keys` (`introit`, `collect`, `lesson`, `gradual`, `alleluia`, `gospel`, `offertory`, `secret`, `communion`, `postcommunion`) contribute organically to that lane's unifying theological argument without artificial roll calls, preserving `proper-components.toml` unchanged for Spanish counterpart alignment.
- Reorganized `sections/14-concise-commentary.tex` around four cross-lane comparative questions where Interpretations I–IV actively engage the same propers side by side rather than walking sequentially through Lanes I–IV:
  1. *Why Did the Sinless Son Enter the Jordan, and What Did John Learn from the Dove?* (Lanes I, II, IV interleaved)
  2. *How Do the Epiphany Old Testament Chants and Lesson Belong Beside the River Jordan?* (Lanes III, IV, II, I interleaved)
  3. *Why Sing Twice of the Magi's Star Around the Jordan Gospel and Daily Altar?* (Lanes IV, II, III interleaved)
  4. *Inward Reformation and Heavenly Light Across the Three Roman Orations* (Lanes IV, I, II, III interleaved)

### `B6` — Deduplicated Expansive Study (`main.tex`) to One Canonical Home per Argument and Quotation
- Tightened `sections/03-detailed-commentary.tex` to a focused literal, textual, liturgical, and sacramentary baseline proper-by-proper without repeating patristic syntheses or signature block/inline quotations belonging to Lanes I–IV.
- Removed recycled direct quotations from `01-opening.tex` and `08-comparison.tex` (and from the Four Senses block in `07-lane`), giving each signature quotation (Ephrem, Cyril, Hilary, Gregory the Great, Gregory of Nazianzus, Jerome, Bede, Bellarmine, Leo) **one** canonical home inside its interpretive lane while keeping `main.pdf` cleanly at **39 pages** (within the 20–50 pp. target).

### `B7` — Rewrote `sections/20-homily.tex` as Unified, Preachable Parish Prose
- Recast `sections/20-homily.tex` (**1,595 spoken words**, est. 11.8–12.8 min at 125–135 wpm) in the preacher's own sustained voice around one unified exegetical arc moving from the Jordan waters to the daily Eucharistic altar and the ordinary road ahead.
- Reduced named ecclesiastical authorities from an 11-author relay to **4 organic patristic voices** (**St. Cyril of Alexandria**, **St. Augustine of Hippo**, **St. Bede**, and **St. Gregory the Great**), cut `"Now the whole pattern of today's Mass locks together"` and the stock `"home, your work, and every ordinary day ahead"` closing inventory, replaced bare `"Psalm 71"` aloud with `"today's psalm"`, and updated `sections/21-homily-note.tex` accordingly.

---

## 2. Minor / Advisory Notes Remediated (`M1`–`M4`)

- **`M1` (Is. 60:4 `in latere sugent` vs. `de latere surgent`):** Corrected `06-lane` L37 (and aligned `03` and `14`) to state accurately that `in latere sugent` is St. Jerome's Hebrew-based lemma in *Commentarii in Isaiam* Book XVII (PL 24), whereas both the Clementine Vulgate and the Roman Missal read `de latere surgent` (`"rise up at thy side"`).
- **`M2` (`13-concise-themes.tex` opening and closing):** Replaced the repeated calendar/rubric opener on page 3 with a direct two-sentence substantive thesis, and replaced the bare ending author list on page 4 with a substantive concluding paragraph (*One Mystery Under Four Classical Questions*), preserving exact `themes:start` (p. 3) and `themes:end` (p. 4) pagination.
- **`M3` (Plain-prose & MathML polish):** Removed `"pivots decisively"`, `"unlock the heart of the feast"`, `"one of the towering landmarks of Catholic sacramental theology"`, `"Where the two Doctors converge is breathtaking"`, `"unlocks the exact design of 13 January's liturgy"`, and `"Most strikingly of all"`; adjusted `04-lane` L8 and `05-lane` L8 framing; replaced `3$\times$10` in `08-comparison.tex` with `three times ten`; removed the body-prose cross-reference to *Scope and Qualifications* in `07-lane` L40; and replaced `"untracked Latin, Greek, or Syriac editions"` in `09-scope.tex` with `"unconsulted Latin, Greek, or Syriac editions"`.
- **`M4` (Research-record honesty & Preface typo):** Replaced `propers/retrieved.txt` with the genuine unedited raw OCR pull directly from Pustet 1862 (`lines 16923–16994, 17054–17060, 17079–17083, 17294–17368`) alongside the Mame 1922 Preface; corrected `research/scope.md` L16 Epiphany Preface Latin to `nova nos immortalitatis suae luce reparavit` (noting Gregorian *Hadrianum* p. 17's `in nova nos inmortalitatis sue luce reparavit`).

---

## 3. Post-Review Cross-Check Precision Patch (2026-12-21)

Following a cross-check during the Spanish counterpart cold review, three additional precision corrections were applied and verified:
- **`RGMR 485` (Epiphany Preface) vs. `RGMR 484` (Nativity Preface):** Replaced every Epiphany Preface citation of `RGMR 484` (which governs the Nativity Preface at *AAS* 52, p. 678) with **`RGMR 485`** across `02-appointed-text.tex`, `09-scope.tex`, `10-references.tex`, `15-concise-apparatus.tex`, `21-homily-note.tex`, `propers/verified.md`, `research/context.md`, `research/scope.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml`.
- **1962 seasonal terminology hygiene:** Replaced all occurrences of postconciliar `"ordinary time"` across `09-scope.tex`, `14-concise-commentary.tex`, and `research/context.md` with 1962-faithful phrasing (`the season after the Epiphany` / `the days after Epiphany`).
- **Cornelius a Lapide, *In 1 Paralipomenon*, cap. 29:** Restricted every citation across `03`, `06`, `10`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml` strictly to the verses actually commented in the tracked text (**vv. 2, 5–6, 17**, on David's willing and sincere offerings for the house of God, noting he skips vv. 7–16) and removed any attribution to vv. 11–12.

---

## 4. Post-Remediation Artifacts & Verification Metrics

| Edition | PDF Pages | Overfull `\hbox` | Rendered Markdown Words | Resolved Anchors | Markdown SHA-256 |
|---|---:|---:|---:|---:|---|
| Expansive study (`main`) | 39 | 0 | 23,810 | 16 / 16 | `32579b0c31cecbabf09ac426e3080e6255439e64a07d5e87911722a804bb03b6` |
| Concise study (`synthesis`) | 10 | 0 | 5,949 | 5 / 5 | `2e443f80ac57ab5b60528a73c12f2e5323c81094c261ae7d620d0bec87711711` |
| Parish homily (`homily`) | 5 | 0 | 2,866 (1,595 spoken) | 2 / 2 | `15684b63aac0613e08968199b4fc474124d4808e346295c9a3828b90b977ceff` |

- **Concise pagination (`synthesis.aux`):** `inventory` p. 1, `overview` + all four senses p. 1, `chronology` p. 2, `themes` pp. 3–4, `commentary:start` p. 5.
- **Web rendering audit:** Pinned `Python-Markdown 3.10.3` via `scripts/_markdown_render.py` (`0` raw TeX macros, `0` empty table headers, `0` broken fragment links; no headless Chromium viewport capture inside offline sandbox).
- **All validation gates verified post-remediation (exit code `0`):** `tools/tpt document-types refresh`, `tools/check-proper-identity`, `tools/check-proper-components` (`scope`, `content`, `artifacts`), `tools/check-content-preflight` (full `leaf`, plus `research`, `synthesis`, and `homily`), `tools/check-generation-metadata`, `tools/document-schema check`, `tools/check-web-edition`, and `python3 scripts/_proper_study.py source-dispositions --mode source`.
