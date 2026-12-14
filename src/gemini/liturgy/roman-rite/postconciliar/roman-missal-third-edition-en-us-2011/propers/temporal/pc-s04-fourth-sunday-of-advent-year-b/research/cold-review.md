# Independent Cold-Review Record and Remediation Disposition — Fourth Sunday of Advent, Year B (`PC-S04-B`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b` (`PC-S04-B`, Sunday, 20 December 2026)
- **Cold-review date:** 2026-12-14
- **Initial independent cold-review verdict:** `BLOCKING REMEDIATIONS REQUIRED` (14 blocking findings `B1`–`B14`; 4 non-blocking polish items)
- **Post-remediation status:** All 14 blocking findings (`B1`–`B14`) and all 4 non-blocking polish items remediated, primary-source verified on disk, rebuilt, and re-verified across all three editions (`research`, `synthesis`, `homily`) and web-edition outputs.

---

## 1. Blocking Findings (`B1`–`B14`) and Exact Dispositions

### `B1` — Altered Collect Quotation and ICEL Wording Leakage
- **Finding:** Quoted English Collect fragments/prayers appeared outside the labeled historical-antecedent slot at `sections/20-appointed-texts.tex:26` (in `10-opening.tex`, `40-lane-davidic-house.tex`, `50-lane-obedience-of-faith.tex`, `60-lane-hidden-mystery.tex`, `synthesis/20-overview.tex`, `synthesis/40-commentary.tex`), including synthetic second-person Collect text and an echo of ICEL's *"may by his Passion and Cross be brought to the glory of his Resurrection."*
- **Disposition (`RESOLVED`):** Removed every quoted English Collect phrase and ICEL cadence outside `sections/20-appointed-texts.tex:26` across `sections/{10-opening,20-appointed-texts,40-lane-davidic-house,50-lane-obedience-of-faith,60-lane-hidden-mystery}.tex`, `sections/synthesis/{20-overview,30-themes,40-commentary}.tex`, and `sections/homily/10-homily.tex`. Replaced with plain indirect prose describing what the verified Latin (*Gratiam tuam, quaesumus, Domine, mentibus nostris infunde...*) asks. Retained verbatim Eugene Cummiskey (1861, p. 52) strictly inside its labeled historical-antecedent slot at `sections/20-appointed-texts.tex:26`.

### `B2` — Withheld Postconciliar Latin Petition Leakage (*Sumpto pignore* and *Altari tuo*)
- **Finding:** `sections/20-appointed-texts.tex:120` echoed withheld *Sumpto pignore* wording (`"of the redemption now drawing near"`), and `sections/50-lane-obedience-of-faith.tex:28` echoed withheld *Altari tuo* wording (`"and yields them to God's transforming Spirit"`).
- **Disposition (`RESOLVED`):** Removed `"of the redemption now drawing near"` from `sections/20-appointed-texts.tex` and `"and yields them to God's transforming Spirit"` from `sections/50-lane-obedience-of-faith.tex`, restricting both prayers strictly to their verified public Latin incipits and liturgical roles.

### `B3` — Missing Required Creative Commons Attributions in References
- **Finding:** Four licensed digital editions lacked required Creative Commons credits in `sections/95-references.tex`, `sections/synthesis/90-apparatus.tex`, and `sections/homily/90-note.tex`: SBLGNT (CC BY 4.0), St. Jerome *Commentarii in Isaiam* Book III (CC BY-SA 4.0, distinct from Book XIII PL 24), Ambrosiaster (Sophia Scriptura, CC BY-SA 4.0), and Theodoret of Cyrus / Origen (Sophia Scriptura, CC0 1.0).
- **Disposition (`RESOLVED`):** Added complete, verified attributions across all applicable reference lists (`sections/95-references.tex`, `sections/synthesis/90-apparatus.tex`, and `sections/homily/90-note.tex`):
  1. **SBLGNT:** *Society of Biblical Literature and Logos Bible Software (2010), distributed by Faithlife (v1.2), CC BY 4.0*.
  2. **St. Jerome, *Commentarii in Isaiam*:** separated **Book III** (*Migne [1845], Corpus Corporum, and Latin Wikisource contributors [rev. 229788], CC BY-SA 4.0*) from **Book XIII** (*Vallarsi–Migne, Patrologia Latina, Vol. 24, Paris, 1865*).
  3. **Ambrosiaster** (*In Romanos* PL 17; *Quaestiones* CSEL 50): *Sophia Scriptura, CC BY-SA 4.0*.
  4. **Theodoret of Cyrus** (PG 80 & PG 82) and **Origen** (*In Romanos* PG 14): *Sophia Scriptura, CC0 1.0* (plus Cornelius a Lapide: *Lapide.org after Vivès, Paris, 1891; CC0 1.0*).

### `B4` — Corrupted St. Leo the Great *Tome to Flavian* Quote and Wrong Section Number
- **Finding:** St. Leo's *Letter XXVIII (Tome to Flavian)* was misnumbered as `§4` instead of `§3`, and its quotation altered `"not die with the other"` into `"rise again with the other"`.
- **Disposition (`RESOLVED`):** Re-verified tracked NPNF 2-12 (`ccel-text-7bb1db6e`) directly on disk. Corrected `Letter XXVIII, §4` to **`Letter XXVIII (Tome to Flavian), §3`** everywhere (`sections/{30-detailed-commentary,60-lane-hidden-mystery,95-references}.tex`, `sections/synthesis/{30-themes,40-commentary,90-apparatus}.tex`, `sections/homily/90-note.tex`, `research/{scope.md,interpretations.md,source-bindings.toml,source-dispositions.toml}`). Restored the verbatim NPNF 2-12 quotation (`"for the paying off of the debt belonging to our condition inviolable nature was united with [passible] nature, so that, as suited the needs of our case, one and the same Mediator between God and men, the Man Christ Jesus, could both die with the one and not die with the other"`), explaining Christ's Resurrection triumph in editorial prose, and removed the unreferenced `Ep. 28.4` checked binding.

### `B5` — Ambrosiaster *Quaestiones* q. 51 and St. Thomas Aquinas *ST* III q. 30 a. 4 ad 2
- **Finding:** Ambrosiaster's *Quaestiones*, q. 51 was mischaracterized as commenting on Gabriel's greeting (`Luke 1:29`) and attributing Mary's wonder to the greatness of the gift, blurring what Ambrosiaster actually wrote with St. Thomas Aquinas's own harmonization.
- **Disposition (`RESOLVED`):** Re-verified tracked `q-051.toml` and `tertia-q30-text-fb2d3ba8` on disk. Updated `sections/{30-detailed-commentary,50-lane-obedience-of-faith,70-comparison}.tex`, `sections/synthesis/40-commentary.tex`, `sections/homily/90-note.tex`, `research/{scope.md,interpretations.md,source-bindings.toml,source-dispositions.toml}` to state accurately that Ambrosiaster (`Quaestiones`, q. 51, cited by Aquinas under St. Augustine's name at *ST* III, q. 30, a. 4, ad 2) comments on **Luke 1:34–35** (Mary's hesitation over the possibility of conceiving without a man), and that **St. Thomas himself** harmonizes Ambrosiaster with St. Ambrose by distinguishing a doubt of wonder from a doubt of unbelief.

### `B6` — Cornelius a Lapide *In 2 Regum* 7:12 vs. 7:13–16
- **Finding:** The single bound passage `chapter-7-verse-12.toml` argues strictly for Solomon's succession on v. 12 (against St. Augustine) and makes no Christological claim.
- **Disposition (`RESOLVED`):** Inspected and bound all four already-admitted local Catena passages (`chapter-7-verse-12`, `13`, `14`, `15` [covering vv. 15–16]) in `research/source-bindings.toml` and `research/source-dispositions.toml`. Updated `sections/{30-detailed-commentary,40-lane-davidic-house,70-comparison,95-references}.tex`, `sections/synthesis/{40-commentary,90-apparatus}.tex`, and `research/{scope.md,interpretations.md}` to report accurately that Lapide differs from Augustine on **v. 12** by defending a literal reference to Solomon's full reign after David's death, while converging with Augustine across **vv. 13–16** by reading Solomon allegorically as Christ building the Church as God's eternal kingdom and restricting sin-chastisement to Christ's sinful members.

### `B7` — Fabricated `Prov. 3:19` Attribution to Theodoret of Cyrus
- **Finding:** `Prov. 3:19` was falsely attributed to Theodoret in `Interpretatio in Romanos` (`chapter-14-verse-19.toml`).
- **Disposition (`RESOLVED`):** Re-verified the Greek text of `chapter-14-verse-19.toml` on disk. Removed **`Prov. 3:19`** from every file (`sections/{30-detailed-commentary,60-lane-hidden-mystery,95-references}.tex`, `sections/synthesis/{30-themes,40-commentary,90-apparatus}.tex`, `research/{interpretations.md,source-bindings.toml,source-dispositions.toml}`) and reported Theodoret's actual argument: Scripture names Christ not merely wise but Wisdom itself (`1 Cor. 1:24`) alongside `1 Tim. 6:16` (*"who only hath immortality"*).

### `B8` — Restricted New Advent Psalm 89 Artifact Claimed as Inspected on Disk
- **Finding:** `artifact.augustine.enarrationes-in-psalmos.2026-12-02-new-advent.psalm-89-9a32425f` is `storage = "restricted"` with zero local payload bytes and was erroneously listed as locally inspected/deferred.
- **Disposition (`RESOLVED`):** Downgraded `psalm-89-9a32425f` to `role = "lead"`, `states = ["cataloged"]`, `disposition = "lead"` in `research/source-bindings.toml` and `research/source-dispositions.toml`, and noted its uninspected lead status in `research/scope.md`. Bound the seven locally verified, already-admitted Latin passages (`passage.augustine.enarrationes-in-psalmos.latin-migne-corpus-corporum-wikisource-web-2026-09-05.88-sermo-i-{2,3,4,5,27,28,29}`) alongside the locally verified Oxford/Coxe English passage (`1888-oxford-coxe.psalm-88-sermo-i-3`, which directly cites `Rom. 15:8–9`) and admitted `De civitate Dei` XVII.8–9. Updated all Psalm 88/89 section citations to **`Sermon I, §§2–5, 27–29`** across all three editions.

### `B9` — Translator Credits, Page Numbers, Verse Citations, Bernard Homily III, Durandus, and Unlabeled Own Renderings
- **Finding:** Multiple citation/attribution inaccuracies: Ryder/Newman vs. Dalgairns (`Catena Aurea in Lucam`); Wilson/Dods (`De civitate Dei` XVII); Schuster page numbers (pp. 352–353 & 355); Guéranger page numbers (pp. 246–247); Cyril of Jerusalem verses (`Ps. 132 [Vg. 131]:11` and `Ps. 89 [Vg. 88]:29, 36–37`, not `Ps. 89:4`); verbatim quotes for Irenaeus V.19.1, Chrysostom XXVII, and Bernard I.5 (Luddy); unbound Bernard Homily III; Durandus misattributed Gideon's fleece and *Ecce Virgo*; unlabeled English quotation marks on own renderings of Peter Chrysologus, Theodoret, and Ambrose II.7.
- **Disposition (`RESOLVED`):** Verified every single work on disk and remediated across all three editions and research files:
  - Credited **Thomas Dudley Ryder (ed. John Henry Newman)** for Oxford *Catena Aurea in Lucam* (1843) and **George Wilson (ed. Marcus Dods)** for *De civitate Dei* Book XVII (1871).
  - Updated **Schuster** (*The Sacramentary*, Vol. 1, 1924) to **pp. 352–353** (*Rorate* & Gideon's fleece, `Judg. 6:36–40`) and **p. 355** (*Ecce Virgo / Emmanuel*).
  - Updated **Guéranger** (*The Liturgical Year*, Vol. 1, 1870) to **pp. 246–247** (*Rorate* on Fourth Sunday of Advent).
  - Corrected **St. Cyril of Jerusalem** (*Catechesis XII*, §23) to **`Ps. 132 (Vulgate 131):11`** and **`Ps. 89 (Vulgate 88):29, 36–37`**.
  - Restored verbatim quotes for **Irenaeus** V.19.1 (`"the patroness (advocata) of the virgin Eve"`), **Chrysostom** XXVII (`"by an easy and compendious way"`), and **Bernard** I.5 (Luddy 1921, p. 62: `"although she was pleasing on account of her virginity, still it was her humility that made her a mother"`).
  - Bound already-admitted **St. Bernard** PL 183 **`3.9`** (`Homily III, §9`, cols. 75–76) on Mary's virgin modesty, fortitude, and prudence at `Luke 1:29`, narrowing citations from `III.1–9` to `III.9`.
  - Corrected **William Durandus** (*Rationale*, Book VI, ch. VIII, fol. 168v–169r) strictly to *Rorate, caeli* (distinguishing dew *ros* from rain *pluvia* and citing `Ps. 72 [Vulgate 71]:6`), removing Gideon's fleece (assigned accurately to Bernard II.7 and Schuster pp. 352–353) and *Ecce Virgo*.
  - Replaced unlabeled English quotation marks on own renderings of Peter Chrysologus (*Sermo 140*), Theodoret (*In Rom.* PG 82), and Ambrose (*Exp. Luc.* II.7) with clean indirect prose, noting direct paraphrase from Latin/Greek in References.

### `B10` — Liturgical Terminology and `research/context.md` Finding-Aid Record
- **Finding:** `sections/20-appointed-texts.tex:104` misnamed December 17–24 `"the final octave before Christmas"`, Preface II date-boundary note needed alignment with the shared owner's open print-edition boundary, and `research/context.md:38` recorded stale `ranked = false, appointed = null`.
- **Disposition (`RESOLVED`):** Replaced `"the final octave before Christmas"` with `"the late-Advent days before Christmas (December~17--24)"`; aligned Preface II's printed heading/rubric verification notice cleanly inside the terminal Scope appendices (`sections/90-scope.tex`, `sections/synthesis/90-apparatus.tex`); updated `research/context.md` and `instance/manifest.md` to match the verified CLI JSON output (`ranked = true`, `appointed = "advent-4"`).

### `B11` — Removal of Workflow, Audit, Collation, and `non-carrying` Jargon from Reader Prose
- **Finding:** Reader-facing prose contained internal workflow/audit labels (`non-carrying`, `supporting witness`, `word-for-word identical`, `without guessing`, `collated against printed altar books`, `roughly three-fifths`, `twelve variable parts`, etc.).
- **Disposition (`RESOLVED`):** Purged every instance of `non-carrying`, `supporting witness`, collation metrics, and element-count self-narration across all three editions (`main`, `synthesis`, `homily`). Theodoret is introduced simply as a fifth-century bishop and ecclesiastical writer with plain mention of his 553 Three Chapters censure; body prose uses natural rights notices (*"Modern Latin and English texts remain under copyright and are omitted here."*), confining print-edition verification bounds strictly to the terminal Scope appendices.

### `B12` — Abbreviations and Untranslated Latin Across Independent Editions
- **Finding:** Undefined `RV` and unexplained `Communicantes`/`Hanc igitur` plus unglossed `fiat` in `main`; `Heb.` collision (`Heb. 89` vs. Epistle to the Hebrews) and unglossed `Gloria`, `feria`, `Ave`, `fiat` in `synthesis`; untranslated `NUALC`/`IGMR` and unglossed `Quomodo`/`fiat` in `homily`.
- **Disposition (`RESOLVED`):** Defined `(RV)` on first use (`sections/20-appointed-texts.tex:52`), glossed `fiat` ("let it be done") at `10-opening.tex:6`, and briefly explained `Communicantes` and `Hanc igitur` at `20-appointed-texts.tex:104`. Fixed `Hebrew~89` at `sections/synthesis/90-apparatus.tex:49` and glossed `Gloria`, `feria`, `fiat`, and `Ave` on first use in `synthesis`. Added English translations for `NUALC` and `IGMR` and glossed `Quomodo` ("How") and `fiat` ("let it be done") in `sections/homily/90-note.tex`.

### `B13` — Shared-Owner Separation in Leaf Audit Records
- **Finding:** Leaf records (`instance/manifest.md`, `propers/verified.md`, `research/context.md`, `research/scope.md`) restated Missal collation evidence, checksums, variation bounds, `0.58` coverage, and unextracted GIRM lists owned by `shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md`.
- **Disposition (`RESOLVED`):** Trimmed all duplicated Missal edition collation details, checksums, variation audits, `0.58` coverage figures, and unextracted GIRM lists from `instance/manifest.md`, `propers/verified.md`, `research/context.md`, and `research/scope.md`, pointing cleanly to the shared formulary owner as sole authority.

### `B14` — Homily Spoken Prose and Word-Count Refresh
- **Finding:** `sections/homily/10-homily.tex` lines 13, 19, and 23–25 contained stage-cue verbs (`Notice`, `Think`, `listen`), a rhetorical Q&A answered immediately with a standalone `Because...` fragment, and text-as-agent (`the liturgy refuses`).
- **Disposition (`RESOLVED`):** Rewrote lines 13, 19, and 23–25 into warm, seamless spoken preaching free of stage cues, rapid Q&A, standalone fragments, text-as-agent verbs, and ICEL echoes. Recounted the spoken text programmatically (**1,558 spoken words**, 15 paragraphs; ~11.5–12.5 minutes at 125–135 wpm) and refreshed `sections/homily/90-note.tex`.

---

## 2. Non-Blocking Polish Items and Exact Dispositions

1. **AI/seminar metaphors and text-as-agent verbs (`main`, `synthesis`, `homily`):** Replaced every flagged metaphor (`horizon`, `pivot`, `bookend`, `spine`, `decisive hinge`, `arc`, `glosses`/`glossing`) and text-as-agent phrase (`refuses to stop/celebrate/linger/turn`, `Responsorial Psalm answers`, `deliberately echoes`, `Catholic consensus`) across all three editions.
2. **Concise study paragraph breaks (`sections/synthesis/30-themes.tex`):** Broke all six long paragraphs into shorter, more readable paragraphs (14 paragraphs total across pages 3–4) while verifying `interpretive-pagination-v1` page boundaries.
3. **Homily closing imagery (`sections/homily/10-homily.tex`):** Tightened line 27's life-inventory into a single image tied directly to David's cedar house and revised `"will be placed into our hands"` (line 29) to `"will be given to us"`.
4. **Full post-remediation build, gate, and web-edition verification:** Recorded below.

---

## 3. Post-Remediation Verification Results

- **Source bindings & dispositions:** 152 bound sources (`research/source-bindings.toml`, `research/source-dispositions.toml`), including 57 restricted/uninspected leads (none reproduced) and newly admitted local passages for St. Augustine (*Enarrationes in Psalmos* 88 Sermo I `§§2–5, 27–29`), Cornelius a Lapide (*In 2 Regum* `7:13–15`), and St. Bernard (*Super "Missus est"* `3.9`).
- **PDF builds (`/home/ksh/git/worktrees/gemini/triptych/spanish/.scratch/wave2-1a/pc-s04-en/build/`):**
  - **Expansive study (`research`):** **33 US Letter pages** (`612 x 792 pts`), **0 LaTeX warnings**, **0 overfull boxes**.
  - **Concise study (`synthesis`):** **11 US Letter pages** (`612 x 792 pts`), **0 LaTeX warnings**, **0 overfull boxes**, `interpretive-pagination-v1` **PASS** (inventory + all four senses on p. 1, chronology on p. 2, themes on pp. 3–4, commentary starting p. 5).
  - **Homily (`homily`):** **4 US Letter pages** (`612 x 792 pts`), **0 LaTeX warnings**, **0 overfull boxes**, **1,558 spoken words** across 15 paragraphs (~11.5–12.5 minutes at 125–135 wpm).
- **Mandatory verification gates (all exit 0):**
  - `./tools/document-types refresh --check`: **PASS** (exit 0)
  - `./tools/check-content-preflight --edition research`: **PASS** (exit 0; 18 reference entries / 40 loci verified, 91 structural labels clean, 0 restricted reproduced)
  - `./tools/check-content-preflight --edition synthesis`: **PASS** (exit 0; 17 reference entries / 38 loci verified, 42 structural labels clean, 0 restricted reproduced)
  - `./tools/check-content-preflight --edition homily`: **PASS** (exit 0; 3 reference entries verified, 8 structural labels clean, 0 restricted reproduced)
  - `./tools/check-proper-components --phase content`: **PASS** (exit 0; `Proper component manifests valid: 1`)
  - `./tools/check-proper-components --phase artifacts --edition synthesis`: **PASS** (exit 0; `Proper component manifests valid: 1`)
  - `./tools/document-schema check`: **PASS** (exit 0; `1 documents, 3 outputs: 0 source schema errors`)
  - `./tools/check-generation-metadata`: **PASS** (exit 0; `1 canonical record(s), 0 inherited record(s)`)
  - `./tools/check-proper-identity`: 1962-only validator (confirmed via `--help` and `--calendar postconciliar` refusal; postconciliar identity validated via `document-schema` & `check-proper-components`).
  - Web-edition conversion & audit (`.scratch/venv/bin/python ./tools/check-web-edition` + `./tools/web-edition`): **PASS** (exit 0; 1 eligible; rendered HTML/MD verified with **0 raw TeX commands**, **0 empty `<th>` cells**, **58/58 internal fragment links valid**).
