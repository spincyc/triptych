# Post-Cold-Review Production Remediation Record — The Nativity of the Lord: Mass at Dawn (`PC-S05-ABC-DAWN`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn`
- **Shared formulary owner (read-only from this leaf):** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`
- **Cold review addressed:** `research/cold-review.md` (left untouched as permanent independent review record)
- **Remediation date:** 2026-12-20
- **Post-remediation verdict:** **ALL 10 Blocking (`B1`–`B10`), 6 Important (`I1`–`I6`), and 6 Minor (`M1`–`M6`) findings remediated and verified across all three editions (`main`, `synthesis`, `homily`) and research records; 100% exit 0 across every mandatory validator and artifact build.**

---

## 1. Point-by-Point Remediation Log

### Blocking Findings (`B1`–`B10`)

- **`B1` (ICEL openings & clause-by-clause reconstructions of Collect and Prayer over the Offerings):**
  - Removed every verbatim ICEL opening (`"Grant, we pray, almighty God"`, `"May our offerings, we pray, O Lord"`) and every clause-by-clause reconstruction of the withheld Collect (*Da, quaesumus, omnipotens Deus*) and Prayer over the Offerings (*Munera nostra, quaesumus, Domine*) across `sections/10-opening.tex`, `20-appointed-texts.tex`, `30-detailed-commentary.tex`, `40-lane-dawn-light-meek-king.tex`, `50-lane-unmerited-goodness-laver.tex`, `60-lane-shepherds-haste-mary-heart.tex`, `70-comparison.tex`, `sections/synthesis/{10-inventory,20-overview,30-themes,40-commentary}.tex`, `sections/homily/10-homily.tex`, and `research/interpretations.md`.
  - Restricted both prayers strictly to their verified Latin incipits, rubrical role, conclusion rules (IGMR 54, 77), and explicit notice that modern Latin and English texts remain under copyright and are omitted.

- **`B2` (Unverified petition/thematic claims for withheld Prayer after Communion and Nativity Prefaces I–III):**
  - Removed all unattested petition claims (*"steady devotion and understanding"*, *"persevering devotion"*) for *Da nobis, Domine, Filii tui nativitatem* and all unattested thematic summaries (*"new light and wondrous/heavenly exchange"*) for Prefaces of the Nativity I–III across `main`, `synthesis`, `homily`, and `research/interpretations.md`.
  - Restricted both strictly to attested facts: Latin incipit and short conclusion (IGMR 89) for the Prayer after Communion, and verified count and Eucharistic Prayer coupling (EP I with proper *Communicantes*, EP II, EP III; EP IV excluded under GIRM 365d) for Nativity Prefaces I–III.

- **`B3` (Unattributed project-own *Lux fulgebit* translation, *Exsulta, filia Sion* vs. `Zech 9:9` conflation, and `venit`/`veniet` ledger citation):**
  - Replaced unattributed project-own English renderings of *Lux fulgebit* in `sections/synthesis/10-inventory.tex`, `sections/synthesis/30-themes.tex`, and `sections/homily/10-homily.tex` with explicitly attributed Fr. Lasance (1945, p. 140) historical antecedent English (in `synthesis`) and natural indirect pastoral prose (in `homily`).
  - Distinguished the abbreviated Dawn Communion Antiphon (*Exsulta, filia Sion*, `"Exult, daughter of Sion"`, modern text withheld) from the fuller prophetic verse of `Zech 9:9` (`"he is poor"` / LXX `"meek"` and colt clause) across `main`, `synthesis`, `homily`, `propers/verified.md`, and `research/interpretations.md`.
  - Corrected the `venit`/`veniet` inventory citation in `propers/verified.md` and `research/scope.md` from `postconciliar-proper-latin-provenance-v1.toml` to `postconciliar-proper-translations-v1.toml` (lines 15413–15414).

- **`B4` (Mandatory `CC BY-SA 4.0` attribution for Jerome *In Epistolam ad Titum*, Sabbatismus 2026):**
  - Added full `CC BY-SA 4.0` attribution for the Sabbatismus pocket Latin edition (2026) in `sections/95-references.tex`, `sections/synthesis/90-apparatus.tex`, and `sections/homily/90-note.tex`.

- **`B5` (Unbound Wilson 1915 Hadrianum & Wilson 1894 Gelasianum sacramentaries):**
  - Removed the unbound Wilson 1915 and Wilson 1894 bibliography entries and second-hand sacramentary variant claims (`ut qui` vs. `ut dum`) from `sections/95-references.tex`, `sections/20-appointed-texts.tex`, and `research/interpretations.md`.

- **`B6` (Rupert of Deutz *De div. off.* III.21 & St. Cyril of Alexandria *Luke* Sermon II / *In Isaiam* I.5):**
  - Re-read all three primary texts directly on disk and replaced every unattested claim across `main`, `synthesis`, `homily/90-note.tex`, `research/scope.md`, `research/interpretations.md`, and `research/source-bindings.toml`:
    - **Rupert III.21 (PL 170 cols. 80–82):** Grounded strictly in the shepherds' *Transeamus usque Bethlehem*, holy pastors rejoicing in *Lux fulgebit* over Bethlehem's Bread (*domus panis*), and *Exsulta, filia Sion* applied to the Hebrew Church (Eph. 2) whose firstfruits were the Bethlehem shepherds.
    - **Cyril, *Luke* Sermon II (Payne Smith pp. 13–18):** Removed `"without dread"` / `"laid aside terror"`; restored Cyril's verified typological argument that Christ reveals himself first to shepherds so spiritual shepherds may preach him to the rest, just as those watchmen learned the mystery from angels and ran to tell their fellows.
    - **Cyril, *In Isaiam* I.5 (`1-5-18.toml`, PG 70):** Removed `"humbled Galilee vs. proud capitals/imperial splendor"`; restored Cyril's verified `Matt 4:13–22` exposition of Christ dwelling in Capernaum in Zebulun and Naphtali, calling the fishermen, and enlightening the Gentiles.

- **`B7` (St. Ambrose *Exp. Luc.* II.50–54 verse context, section numbers, and unlabeled own renderings):**
  - Restored exact sectioning and verse context across all editions and research files: `II.50` = `Luke 2:8` (`ecclesiae surgentis exordium`, shepherds watching flocks by night as bishops/pastors); `II.53` = `Luke 2:15–18` (`nemo enim cum desidia Christum requirit`, `cum caro Domini videtur, Verbum videtur, quod est Filius`, `simplicitas enim quaeritur, non ambitio desideratur`, Mary gathering faith from the shepherds); `II.54` = `Luke 2:19` (`argumenta fidei conferebat in corde`); updated CSEL 32.4 references to `II.50–54` covering `Luke 2:8–20`.
  - Eliminated all unlabeled English quotation marks on own translations of Ambrose in favor of indirect prose paired with exact Latin citations.

- **`B8` (St. Athanasius `Ps 96`, Cornelius a Lapide `Lk 2:19`, St. Augustine *City of God* XVIII translator, and St. Thomas Aquinas *ST* III q. 36):**
  - Corrected **Athanasius** (`96.toml`, PG 27) across all editions: Apostles and Evangelists apply to **v. 4 (`lightnings`)**, not v. 6 (`heavens`, which belongs to Augustine §10).
  - Corrected **Cornelius a Lapide** (`In Lucam` 2:19) across all editions: explicitly reported his rejection of Bede's appeal to prophetic oracles (`non oracula Prophetarum de Christo, ut vult Beda`) in favor of Ambrose (comparing the shepherds' report with Gabriel, Elizabeth, Zechariah, and Mary's own experience).
  - Corrected **Augustine, *The City of God* XVIII.35** translator credit to **trans. George Wilson, ed. Marcus Dods (1871)** in `sections/95-references.tex`, `sections/synthesis/90-apparatus.tex`, and `research/scope.md`.
  - Separated **Aquinas, *Summa Theologiae* III, q. 36, aa. 1, 3–5** cleanly: `a. 3 corpus` (`Augustine, Sermon 32 de Tempore`: shepherds Israelites, Magi Gentiles), `a. 3 ad 1–2` (`Augustine, Sermon 30 de Tempore`: firstfruits of the Jews under `1 Cor 1:27`), `a. 3 ad 4` (types of the Doctors of the Church), and `aa. 4–5` (manifestation through creatures and angels). Expanded `research/source-bindings.toml` #55 loci to `["III.2.11.corpus", "III.36.1.corpus", "III.36.3.corpus", "III.36.3.reply-1", "III.36.3.reply-2", "III.36.3.reply-4", "III.36.4.corpus", "III.36.5.corpus"]`.

- **`B9` (Spoken Homily preaching standards):**
  - Rewrote `sections/homily/10-homily.tex` to eliminate all stage-cue imperatives (`Listen closely`, `Notice`, `You may wonder`, `Pause over`, `Look first`, `Then look`), removed `"First... Second..."` lecture outlines, removed withheld-prayer reconstructions (Collect light-into-works and Offerings earthly-to-divine clauses), replaced project-own *Lux fulgebit* translation with natural indirect pastoral prose, and distinguished Zechariah's prophecy of the poor King accurately from the Dawn Communion Antiphon.
  - Recounted spoken prose programmatically (**1,558 spoken words** across 16 paragraphs; ~11.5–12.5 minutes at 125–135 wpm, ~12.0 minutes at 130 wpm) and updated `sections/homily/90-note.tex`.

- **`B10` (Internal production, audit, and digitization leakage):**
  - Removed all occurrences of `non-carrying`, `supporting witness`, `artifact pp.`, `cached locally`, `unextracted`, `OCR`, `collated`, `word-identical`, and `lead` across every reader-facing surface in `main`, `synthesis`, and `homily` (including Scope and *References*).

---

### Important Findings (`I1`–`I6`) & Minor Polish (`M1`–`M6`)

- **`I1` (Duplication between `30-detailed-commentary.tex` and interpretive lanes `40`–`60`):** Refactored `sections/30-detailed-commentary.tex` into concise textual, structural, and liturgical groundwork so each major patristic argument has one fullest home in its governing lane (bringing `main.pdf` cleanly from 33 pp / 19,072 rendered words to **30 pp / 16,688 rendered words** without losing a single primary witness).
- **`I2` (Abbreviations, `Heb.` collision, and untranslated Latin):** Changed `Heb.~97` to `Hebrew~97` across all editions to eliminate collision with `Heb.~11:1`; expanded `Summa Theologiae` and `Vulgate (Vg.)` on first use in each independent edition; glossed every flagged Latin term (`Institutio Generalis Missalis Romani`, `Praenotanda`, `ad libitum`, `Nova Vulgata`, `Gloria`, `Graduale`, `Communicantes`, `In Nativitate Domini`, `Ad Missam in aurora`, `rectus corde`, `terra restituta, caro resuscitata`, `Pax Romana`, `Misericordia est, non impotentia`, `Salvator`, `Quaesita civitas`, `Exsulta, filia Sion`, and bare lexical glosses for withheld Latin incipits).
- **`I3` (Shared-owner separation boundary):** Updated `propers/verified.md` and `research/scope.md` so Missal variation ownership points explicitly to `shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`. Because `shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md` lies outside this leaf's exclusive write ownership, it was not edited here; coordinator follow-up is flagged to add the *Notitiae* 44 (2008) p. 370 citation adjustment (`Cf. Is 9,1.5`) and Pustet 1862 p. 19 `venit` vs. 2002 `veniet` note to the shared owner.
- **`I4` (Compiler-intent claims & seminar metaphors):** Removed `"deliberate theological weld"`, `"welds"`, `"deliberately conflates"`, `"locks"`, `"one arc"`, `"Bede's final horizon"`, `"lens"`/`"lenses"`, `"textual pressure"`, `"framework"`, and `"formulary"` from reader-facing body prose across `main` and `synthesis`.
- **`I5` (`synthesis/30-themes.tex` paragraph density, pagination, and label consistency):** Corrected `"Prayer over Offerings"` -> `"Prayer over the Offerings"` in `sections/synthesis/10-inventory.tex`; tightened and split `sections/synthesis/30-themes.tex` into 13 crisp paragraphs (body prose ≤115 words per paragraph) fitting strictly on **physical pages 3–4** (`themes:end` on p. 4, `commentary:start` on p. 5, total `synthesis.pdf` = **11 pages**).
- **`I6` (Augustine `Enarr. in Ps. 96` §4 vs. §5):** Separated §4 on v. 1 (`Misericordia est, non impotentia`, humility as mercy rather than powerlessness) from §5 on v. 2 (`Nubes et caligo`, clouds shrouding Christ for the proud who refuse to see under `John 9:39`) across `main`, `synthesis`, and research notes.
- **`M1`–`M6`:** Fixed `πραΰς` -> `praus` (`20-appointed-texts.tex`); restored Oxford *Catena Aurea* brackets `[the child; but]` and `i. e.` / `i.e.` on Bede; fixed Douay–Rheims `Titus 3:5–6` period and `2 Cor 8:9` comma; harmonized `Phil. 3:5–6`; added `CC0 1.0` credits for Sophia Scriptura Greek (Cyril PG 70/71–72, Gregory of Nyssa PG 44, Theodoret PG 80/81) and Lapide.org (`95-references.tex`, `synthesis/90-apparatus.tex`, `homily/90-note.tex`); replaced `"Notice how..."` in `20-appointed-texts.tex`; tightened homily phrasing (`M5`) and refreshed `web-edition.toml` SHA-256 digests and rendered word counts (`M6`). Also removed `\mbox{}` from `80-liturgical-resolution.tex:21` to clear a 67pt overfull hbox in `main.pdf`.

---

## 2. Post-Remediation Verification Summary (All Exit 0)

| Gate / Build Check | Result | Key Metrics |
| :--- | :---: | :--- |
| `tools/proper-chronology record --check` | **PASS (0)** | 7 scriptural elements, 19 corpus assertions current |
| `tools/proper-chronology annotations --check` | **PASS (0)** | 15 projected candidates current |
| `tools/document-types refresh --check` | **PASS (0)** | `current` |
| `tools/check-proper-components --phase content` | **PASS (0)** | 1 valid manifest |
| `tools/check-proper-components --phase artifacts` (`research`, `synthesis --aux`, `homily`) | **PASS (0)** | All 3 editions pass; `synthesis` `interpretive-pagination-v1` verified (p. 1 inventory/overview, p. 2 chronology, pp. 3–4 themes, p. 5 commentary start) |
| `tools/check-generation-metadata` | **PASS (0)** | 1 canonical record valid |
| `tools/document-schema check` | **PASS (0)** | 1 document, 3 outputs, 0 source schema errors |
| `tools/check-web-edition` | **PASS (0)** | 1 eligible, 0 conditional, 0 ineligible |
| `tools/check-content-preflight` (`leaf`, `research`, `synthesis`, `homily`) | **PASS (0)** | All 4 scopes pass: 109 bindings, 39 restricted none reproduced, 0 house-voice violations, 0 unused references, 0 unquoted quoted |
| `pdflatex` (3 passes each: `main`, `synthesis`, `homily`) | **PASS (0)** | `main.pdf`: **30 pp** (0 overfull); `synthesis.pdf`: **11 pp** (target 10–12 pp); `homily.pdf`: **5 pp** (1,558 spoken words) |
| Pandoc Web Edition Conversion (`audit_web.py`) | **PASS (0)** | 0 raw TeX macros, 0 empty `<th>`, all fragment links resolved (`main`: 16,688 words; `synthesis`: 6,718 words; `homily`: 2,847 words; `web-edition.toml` refreshed) |
