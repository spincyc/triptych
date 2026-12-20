# Production Review & Cold-Review Remediation Log — The Nativity of the Lord: Mass during the Night (`PC-S05-ABC-NIGHT`)

- **Document ID:** `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-night`
- **Occasion:** Friday, 25 December 2026 — The Nativity of the Lord: Mass during the Night (U.S. Lectionary No. 14, invariant Years A, B, and C)
- **Independent review reference:** `research/cold-review.md` (untouched permanent record; 14 Blocking `B1`–`B14`, 6 Important `I1`–`I6`, 5 Minor `M1`–`M5`)
- **Remediation date:** 2026-12-20
- **Status:** All 25 findings (`B1`–`B14`, `I1`–`I6`, `M1`–`M5`) remediated and re-verified across all three editions, chronology outputs, bindings, PDFs, and Pandoc web editions.

---

## 1. Blocking Findings Remediated (`B1`–`B14`)

- **`B1` — Withheld liturgical body leakage & ICEL Embolism echo:**
  - Stripped all unattested body themes from *Gaudeamus omnes in Domino*, Prefaces of the Nativity I–III, Roman Canon proper Christmas *Communicantes*, and Optional Solemn Blessing n. 2 across `sections/10-opening.tex`, `20-appointed-texts.tex`, `30-detailed-commentary.tex`, `40-lane-light-and-king.tex`, `50-lane-house-of-bread.tex`, `60-lane-pedagogy-of-grace.tex`, `synthesis/30-themes.tex`, and `synthesis/40-commentary.tex`. Each unit now states strictly its verified incipit, heading, and rubrical place; pre-1970 Verona Preface VI (`Feltoe, pp. 162–163`) is attributed explicitly to its sixth-century witness.
  - Replaced the ICEL Embolism echo in `sections/homily/10-homily.tex` with plain indirect prose pointing to St. Paul's Christmas epistle (`Titus 2:13`).
- **`B2` — Incipit gloss smuggling & Hadrianum/Verona conflation:**
  - Restricted Latin incipit glosses strictly to printed incipit words (`Deus, qui hanc sacratissimam noctem`, *"O God, who ... this most sacred night"*; `Grata tibi sit, Domine`, *"May it be pleasing to you, O Lord"*).
  - Separated sixth-century Verona and eighth-century Hadrianum historical witnesses strictly from withheld 2002/2008 prayers across all three editions, `propers/verified.md`, `sections/20-appointed-texts.tex`, `sections/90-scope.tex`, and `sections/synthesis/90-apparatus.tex`, explicitly documenting modern differences (`cognovimus`/`agnovimus`, dropped `tua gratia largiente` in *Grata tibi sit*, and `Domini nostri Iesu Christi` -> `Redemptoris nostri` in *Da nobis*).
- **`B3` — Wrong liturgical prayer conclusions:**
  - Corrected all three Night Mass prayer conclusions across `sections/10-opening.tex`, `sections/20-appointed-texts.tex`, `sections/synthesis/10-inventory.tex`, `propers/verified.md`, and `research/context.md`: Collect takes **`Qui tecum`** (IGMR 54 second branch); Prayer over the Offerings and Prayer after Communion take **`Qui vivit et regnat in saecula saeculorum`** (IGMR 77 and 89 second branches).
- **`B4` — Missing legally required Creative Commons attributions:**
  - Added full required attributions across `sections/95-references.tex`, `sections/synthesis/90-apparatus.tex`, and `sections/homily/90-note.tex`:
    - *Codex Zacynthius* (`birmingham-houghton-2-0-2020`): `trans. H. A. G. Houghton, XML encoding by Catherine Smith, Codex Zacynthius Project, University of Birmingham (2020), CC BY 4.0`.
    - St. Hilary (*Tractatus super Psalmos*, CSEL 22), St. Jerome (*In Isaiam*, PL 24), Ambrosiaster (*In Titum*, PL 17), St. Ambrose (*In Lucam* II.36–39, CSEL 32.4), and St. Augustine (*Tractatus in Iohannem*, PL 35): `Sophia Scriptura, CC BY-SA 4.0`.
    - St. Jerome (*In Titum*): corrected from `PL 26` to `Inversiones San Juan Diego (Sabbatismus), San Pedro Sula, 2026, CC BY-SA 4.0` across body citations and all three reference lists.
    - Added `CC0 1.0` provider credits for Sophia Scriptura Greek texts (Cyril *In Isaiam* PG 70 and *In Ioannem* PG 73, Chrysostom *In Ioannem* PG 59, Theodoret *In Psalmos* PG 80) and `Lapide.org (CC0 1.0)` for Cornelius a Lapide.
- **`B5` — Restricted USCCB Canon 1246 artifact:**
  - Downgraded `artifact.united-states-conference-of-catholic-bishops.complementary-norm-canon-1246.english-usccb-web-2026-11-30.html-6db87f62` to `role = "lead"`, `states = ["cataloged"]`, `disposition = "lead"` in `research/source-bindings.toml` and `research/source-dispositions.toml`, and removed unverified Complementary Norm claims from reader-facing sections (`80-liturgical-resolution.tex`, `95-references.tex`, `synthesis/90-apparatus.tex`, `homily/90-note.tex`), grounding the U.S. Holy Day of Obligation on 1983 CIC c. 1246 §1 and the verified USCCB *Liturgical Calendar* for 2027 (pp. 15–17).
- **`B6` — Pope St. Gregory the Great (Bute 1908 quote & *Moralia* XXVIII):**
  - Replaced the synthetic quotation in `sections/50-lane-house-of-bread.tex` with the exact verbatim Bute (1908, p. 276) rendering from `christmas-bethlehem.toml`.
  - Corrected *Moralia* XXVIII across `sections/30-detailed-commentary.tex`, `sections/synthesis/30-themes.tex`, `sections/synthesis/40-commentary.tex`, `research/interpretations.md`, and `research/source-bindings.toml` to reflect `gregory-on-luke-2-14.toml` (the angels' voices of gladness accord with our redemption as they behold our acceptance and rejoice that their heavenly number is completed).
- **`B7` — Ambrosiaster, Gideon (`Judg 7`), and Ambrose `II.36`:**
  - Reassigned the `sobrie/juste/pie` triad (soberly toward self, justly toward neighbor, godly toward God) accurately to **Cornelius a Lapide quoting St. Bernard** (`chapter-2-verse-11.toml`), and reported Ambrosiaster's actual *In Titum* exegesis (`2-11.toml`: confessing the Creator in the unity of the Trinity and joining faith with good works).
  - Removed the unattested Gideon 300-men/torches/earthen-jars allegory from Jerome and Cyril across all editions, reporting Jerome's actual `in abscondita manu` ("without an army and without bloodshed, by a hidden hand") and Cyril's Gideon delivering Israel from Midianite extortion.
  - Removed every false claim that Ambrose `In Lucam II.36` pairs `Luke 2` with `John 1:1–14` (across `50-lane-house-of-bread.tex`, `90-scope.tex`, `95-references.tex`, `synthesis/40-commentary.tex`, `synthesis/90-apparatus.tex`, `research/interpretations.md`, and `research/source-bindings.toml`), reporting Ambrose's actual spiritual census (`II.36–39`) and manger-to-altar antitheses (`II.41`).
- **`B8` — *Codex Zacynthius* `078-2`/`079-2` and *Catena Aurea* (Jerome, Bede, Maximus):**
  - Inspected and admitted `scholium-078-2` and `scholium-079-2` in `research/source-bindings.toml` and `research/source-dispositions.toml` with verified SHA-256 digests and accurate summaries (`078-2`: shepherds as spiritual pastors and Emmanuel releasing Eve from grief of mortal childbearing; `079-2`: beholding in our poverty the rich God glorified by holy angels). Removed the false painless-birth claim on `078-2`.
  - Confined Jerome `jerome-on-luke-2-7.toml` strictly to Mary acting as `"both mother and midwife"` without a midwife (leaving `primogenitum`/perpetual virginity strictly to Cyril `076-1`).
  - Corrected Bede (`bede-on-luke-2-6-7-house-of-bread.toml`) to hearers taking `"of the flour of the word"` to become `"a house of eternal bread"`, where Christ is daily `"conceived by faith, born by baptism"`.
  - Separated Bede (`bede-on-luke-2-12.toml`: contrasting poor swaddling clothes and manger with Tyrian purple and gilded couches) from Maximus of Turin (`maximus-on-luke-2-12.toml`: contrasting mean swaddling clothes and manger with singing angels and the new star in heaven).
- **`B9` — Augustine (`Ps 95/96`), Gregory of Nazianzus (`Or. 38`), and Leo (`Sermon LIV`):**
  - Replaced misquoted `Ps 98 §1` with verified `Ps 95 §2` (`"The lust of the flesh singeth the old song: the love of God singeth the new"`) across all editions.
  - Quoted Augustine `Ps 96 §14` verbatim (`"He came at first, and will come again"`) and noted accurately across all editions (including `homily/10-homily.tex` and `90-note.tex`) that Augustine applies the first coming to Christ coming in his Church and preachers, while Theodoret and Bellarmine apply the doubled verb directly to Incarnation and Judgment.
  - Restored Browne & Swallow's exact `"for Him Who is of heaven and then of earth"` (`Or. 38` §1) and stripped unattested `"thick"` from §13 everywhere, citing Browne & Swallow's actual wording (`took on flesh`; `"He Who gives riches becomes poor"`).
  - Explicitly identified Pope St. Leo the Great's `Sermon LIV` §4 as a Passion sermon (`On the Passion, III`) echoing Christmas's wondrous exchange alongside Christmas Sermons XXI and XXII.
- **`B10` — Unlabeled own translations inside quotation marks:**
  - Converted project renderings of Hilary `CSEL 22` and Jerome *In Titum* (`Ubi est serpens Arius?...`) into plain indirect prose without double quotation marks across `30-detailed-commentary.tex`, `40-lane-light-and-king.tex`, and `synthesis/40-commentary.tex`.
- **`B11` — Wrong versification in `research/chronology-inputs.toml`:**
  - Updated `first-reading` to `{ ref = "Isaiah 9:2-7", citation = "Isaiah 9:2-7", system = "vulgate", kind = "appointed" }` (matching canonical `Is.9.2`–`Is.9.7` = Hebrew/OLM `Isaiah 9:1–6`, excluding unappointed Vulgate `9:1` and including appointed `9:7`; note `proper-chronology` restricts `system = "hebrew"` to Psalms). Regenerated `research/chronology.toml`, `research/chronology-annotations.tex`, `research/chronology-table.tex`, and `generated/scriptural-date-location.tex` via `proper-chronology` and `document-types refresh`.
- **`B12` — CLI JSON report, Bl. Schuster pages, and 2002 `Ordo Missae` ranges:**
  - Recorded exact verbatim output of `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` (`ranked = false`, `appointed = null`, collapsed via `rubrics.yaml`, NUALC 59, and USCCB 2027 Calendar) in `instance/manifest.md` and `research/context.md`.
  - Corrected Bl. Schuster Vol. 1 page ranges throughout (`pp. 361–365` vigil, `p. 365` Introit, `pp. 365–366` Collect, `p. 366` Epistle, `pp. 366–367` Gospel, `p. 367` Secret, `p. 368` Postcommunion).
  - Corrected 2002 `Ordo Missae` Eucharistic Prayer I range to `pp. 347–354` (and `Ritus communionis et conclusionis` to `pp. 366–370`, attributing Solemn Blessing n. 2 p. 371 to `missal-expected-targets-v1.toml` in audit files).
- **`B13` — Homily register (`sections/homily/10-homily.tex` & `90-note.tex`):**
  - Rewrote `sections/homily/10-homily.tex` to eliminate all 8 stage-cue commands, the Q&A `Because...` fragment, both relatable life-inventory lists, the presumptive `"into our hands"` posture (now `"offering himself to us"`), and the ICEL Embolism echo (`B1`), while aligning Augustine `Ps 96 §14` accurately (`B9`).
  - Programmatically recounted spoken prose: **1,500 spoken words** across 14 paragraphs (**11.1 to 12.0 minutes** at 125–135 wpm; ~11.5 minutes at 130 wpm), updated in `sections/homily/90-note.tex`, fitting cleanly on 2 full two-column pages with zero overflow (`4` total PDF pages).
- **`B14` — Production/audit jargon and missing inline glosses/abbreviation expansions:**
  - Purged `carrying Fathers`, `supporting role`, `carrying authority`, `collated public-domain Latin`, `unverified offline`, `unextracted offline`, `digital PDF`, and `artifact pp.` from reader prose across all three editions.
  - Replaced bare `LXX` with `Septuagint` in `synthesis`, added inline English glosses for every Latin and Greek term on first use independently in `main`, `synthesis`, and `homily` (including `populus periousios`, `Gloria`, `Communicantes`, `Codex Iuris Canonici`, `Graduale`, `ketib`/`qere`, `Admirabilis...`, `Phele/Ioes/El/Gibbor`, `epephane`, `Illuxit`, `Ordo Missae`, `magnificum nostrae commercium reparationis`, `exspectantes beatam spem`, and all Latin prayer incipits).

---

## 2. Important (`I1`–`I6`) and Minor (`M1`–`M5`) Findings Remediated

- **`I1`:** Reconciled `research/interpretations.md` (and `sections/60`, `70`, `synthesis/40`) with Lapide `chapter-2-verse-14.toml` (Origen, Chrysostom, and Cyril among Greek witnesses reading genitive `εὐδοκίας` alongside the Vulgate; Athanasius, Basil, Gregory of Nyssa, and others reading nominative `εὐδοκία`; Payne Smith's Syriac rendering of Cyril *Sermon 2*).
- **`I2`:** Split and tightened all paragraphs in `sections/synthesis/30-themes.tex` to **≤ 118 words** (12 paragraphs: `104, 118, 91, 105, 110, 93, 117, 76, 68, 118, 118, 72` words; maximum `118`), preserving exact `interpretive-pagination-v1` markers (inventory + overview p. 1, chronology p. 2, themes pp. 3–4, commentary p. 5; 11 pages total, 0 warnings).
- **`I3`:** Dropped Theodoret of Cyrus from `Ps 2:7` across `proper-components.toml`, `research/source-bindings.toml`, `research/source-dispositions.toml`, and all three editions; cited strictly as a secondary witness on `Ps 95:13`.
- **`I4`:** Replaced AI/seminar metaphors (`hinge of the psalm`, `royal and solar arc`, `unbroken arc`, `dead center`) and text-as-agent verbs (`carries that light`, `seals the exchange`, `refuses to treat`, `bridges those two appearings`, `govern the movement`, `answers Isaiah`) with plain concrete subjects and verbs.
- **`I5`:** Tightened `sections/30-detailed-commentary.tex` into a crisp unit-by-unit exegetical foundation while reserving the richest synthetic patristic development for Sections 4–6 (`main.pdf` reduced cleanly from 35 pp to 33 pp without verbatim duplication).
- **`I6`:** Rebuilt all three PDFs (3 passes each, 0 warnings, 0 overfull boxes), re-ran Pandoc web-edition conversion and site-renderer HTML audit across all three editions, and refreshed `web-edition.toml` with updated SHA-256 digests and rendered word counts.
- **`M1`:** Corrected Brenton Septuagint Isaiah numbering to `Isa. 9:1–6` in `sections/95-references.tex` and `sections/synthesis/90-apparatus.tex`.
- **`M2`:** Corrected 1895 Revised Version `Isa. 9:6` count to **five** names in `sections/30-detailed-commentary.tex`.
- **`M3`:** Corrected Augustine `Tractate 2.16` (`collyrium de terra / de pulvere`) from `"clay"` to `"earth and dust"` across all editions and audit files.
- **`M4`:** Replaced `"braced, sober words"` with `"bracing clarity"` in `sections/homily/10-homily.tex`.
- **`M5`:** Noted Bl. Schuster's pre-1970 Epistle extent (`Titus 2:11–15`, p. 366) vs. postconciliar `Titus 2:11–14` in `30-detailed-commentary.tex`, `90-scope.tex`, `95-references.tex`, `synthesis/90-apparatus.tex`, and `research/interpretations.md`.

---

## 3. Post-Remediation Verification Summary

- **Compiled PDFs (3 passes each, US Letter, 0 LaTeX warnings, 0 overfull boxes):**
  - `main.pdf`: **33 pages** (target 20–50 pp)
  - `synthesis.pdf`: **11 pages** (target 10–12 pp; `interpretive-pagination-v1`: inventory/overview p. 1, chronology p. 2, themes pp. 3–4, commentary p. 5)
  - `homily.pdf`: **4 pages** (target 4–6 pp; 1,500 spoken words across 2 balanced two-column pages + 2 pages Source & Delivery Note / References / Metadata)
- **Web-edition conversion & HTML audit (`web-edition.toml` updated):**
  - `main`: 19,918 rendered words, 13/13 fragment links resolved, 0 raw TeX, 0 empty `<th>`, SHA-256 `9b3dac5e2cba4c1b105dc8689c229370c7cd80fcedf947d5f4edbe7251406410`
  - `synthesis`: 6,780 rendered words, 2/2 fragment links resolved, 0 raw TeX, 0 empty `<th>`, SHA-256 `4257179e6c68fcf8bd7ab3d1ba987cebe82e69f5fc13c97f5feba27d375102d8`
  - `homily`: 3,041 rendered words, 0/0 fragment links resolved, 0 raw TeX, 0 empty `<th>`, SHA-256 `aa90c0566d288e186145c9ab9ecc618097956b924d40a3dec604b46d52bfec02`
- **Source bindings & dispositions:** 114 bindings / 114 dispositions (`113` verified/admitted, `1` cataloged lead `html-6db87f62`), `binding_index` and `binding_sha256` synchronized.
