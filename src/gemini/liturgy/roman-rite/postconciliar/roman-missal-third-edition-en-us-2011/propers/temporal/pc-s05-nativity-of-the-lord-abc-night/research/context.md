# Context Resolution — The Nativity of the Lord: Mass during the Night (`PC-S05-ABC-NIGHT`)

## 1. Publication Mode and Production-Plan Authorization

- **Production-plan authorization:** Checked `guidance/liturgy/propers-production-plan.md` (authorized on **2026-12-20** for provider `gemini` and permanent identity `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-night` (`PC-S05-ABC-NIGHT`) for Friday, **25 December 2026**, under the three-document contract).
- **Publication mode:** Standard postconciliar three-document mode with **`appointed_text_completeness = "rights-limited"`** (derived canonical print label `Research PDF`, with companions `-synthesis` and `-homily`).
- **Liturgical-family and provider independence:** Independent Gemini postconciliar production under `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/`. Borrows nothing from any GPT or Claude leaf or from the 1962 Roman Rite calendar family.
- **Target homily audience:** `adult parish assembly`.

---

## 2. Exact Proper Identity, Governing Books, Territory, and Shared Owner

- **Permanent parent / formula key:** `PC-S05` / `PC-S05-ABC-NIGHT` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Full publication slug:** `pc-s05-nativity-of-the-lord-abc-night`.
- **Canonical leaf directory:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-night`.
- **Edition-locale key & territory:** `roman-missal-third-edition-en-us-2011` — Dioceses of the United States of America (`en-US`).
- **Edition-locale registry adoption:** Adopted in `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/registry/formula-dispositions.md` (with dated occurrence recorded in `propers/registry/occurrences-2026.md`).
- **Canonical shared Missal formulary owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md` (registry-fixed path for `PC-S05`, created before this leaf).
  - **Ownership boundary:** That shared owner alone carries Missal formulary collation across all four Christmas Mass forms, witness checksums, 2008 *Notitiae* variation bounds, rights audit, and the collated public-domain Latin body for the Night Mass Entrance Antiphon (`Ps 2:7`, *Dominus dixit ad me*). This leaf references that owner (`instance/manifest.md`, `propers/verified.md`, `research/review-dependencies.toml`) rather than duplicating its collation.
- **Governing liturgical books:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008).
  2. *The Roman Missal*, Third Typical Edition (ICEL English, confirmed for the dioceses of the United States of America, 2011; U.S. Collect conclusion emendation effective 17 February 2021).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 14** (Mass during the Night, invariant across Years A, B, and C); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 14**.
  4. *Institutio Generalis Missalis Romani* (2002) / *General Instruction of the Roman Missal* (U.S., 2011, emended 2021); *Normae universales de anno liturgico et de calendario* (NUALC); *Codex Iuris Canonici* (1983), cc. 1246–1251.

---

## 3. Civil Date, Cycle, and Occurrence Resolution (`2026-12-25`)

- **Requested civil date:** Friday, **25 December 2026** (`2026-12-25`).
- **Liturgical year and cycle calculation:**
  - Liturgical year 2026–2027 begins at Evening Prayer I of the First Sunday of Advent (`2026-11-29`) and runs through Saturday, `2027-11-27` (ending civil year `Y = 2027`).
  - **Sunday Lectionary cycle:** `2027 mod 3 = 2` -> **Year B** (non-governing for this Solemnity because Lectionary No. 14 is invariant across Years A, B, and C, marked `ABC`).
  - **Independent weekday Lectionary cycle:** `Y = 2027` (odd) -> **Year I** (OLM *Praenotanda* nn. 65, 69; non-governing on Solemnities and in Christmas Time).
- **Computed finding aid:** `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` returns:
  - `year = 2027`, `season = "christmas"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `ranked = false`, `appointed = null`, `commemorations = []`, `unresolved = []`.
  - `candidates`: `nativity` and `nativity-lord` (unranked in the calendar-days JSON; collapsed as one celebration in `src/sources/calendars/postconciliar/rubrics.yaml` under `same_celebration`, and resolved by NUALC nn. 32–35, 59–60 and the USCCB 2027 Calendar).
- **Precedence, Mass-form relationship, and canonical obligations:**
  - Under NUALC nn. 32–35, 59–60 (`passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`), the Nativity of the Lord holds **Table of Liturgical Days, Part I, place 2** (the four greatest solemnities of the Lord), yielding to no competing day.
  - The Roman Missal provides four distinct proper Mass formularies for the Solemnity — Vigil (No. 13), Night (No. 14), Dawn (No. 15), and Day (No. 16). This leaf studies **Mass during the Night** (`PC-S05-ABC-NIGHT`, No. 14).
  - **Holy Day of Obligation and Friday penance:** Under 1983 CIC c. 1246 §1 and the dated USCCB *Liturgical Calendar 2027* witness (artifact pp. 15–17; the USCCB Complementary Norm on c. 1246 §2 HTML artifact is cataloged as a restricted lead only), the Nativity of the Lord is a Holy Day of Obligation in the United States, fulfilled at any of the four Christmas Mass formularies from the evening of 24 December through 25 December (c. 1248 §1). Because Friday, 25 December 2026 is a Solemnity, Friday abstinence and Friday penance are lifted (1983 CIC c. 1251).
- **Open offline boundaries:** USCCB Daily Readings HTML for `2026-12-25` is not cached locally; GIRM 137 (Creed genuflection) and GIRM 346 (vestment color) are not extracted in `src/sources/`.

---

## 4. Complete Ordered Text-Bearing Element Inventory

Every text-bearing variable element of `PC-S05-ABC-NIGHT` in liturgical order, synchronized with `proper-components.toml`, `chronology-inputs.toml`, and `instance/manifest.md`:

| Order | Planned Key | Liturgical Place | Textual Unit | Exact Locus / Identifier | Owner | Status & Alternative Branches |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Introductory Rites | Entrance Antiphon | *Dominus dixit ad me* (`Ps 2:7`; collated public-domain Latin in shared owner) | Shared Missal owner | `required` unless replaced by Missal *Vel* alternative or permitted U.S. sung option (`pc-s05-night-entrance-chant`, GIRM 48); ICEL English withheld. |
| 2 | `entrance-antiphon-alternative` | Introductory Rites | Entrance Antiphon (Alternative) | *Gaudeamus omnes in Domino* (*Vel* Missal option) | Shared Missal owner | `appointed alternative` (`pc-s05-night-entrance-chant`); modern Latin and ICEL English withheld. |
| — | *(Order of Mass)* | Introductory Rites | Penitential Act | *Ordo Missae* nn. 3–6; GIRM 51 | Order of Mass | `permitted` branch (`pc-s05-night-penitential-act`): Forms A, B, or C. |
| — | *(Order of Mass)* | Introductory Rites | *Gloria in excelsis* | IGMR / GIRM 53 | Order of Mass | `required` on the Solemnity (`pc-s05-night-gloria`). |
| 3 | `collect` | Introductory Rites | Collect | *Deus, qui hanc sacratissimam noctem* (Missal audit in shared owner) | Shared Missal owner | `required`; single appointed Collect (long conclusion, `Qui tecum` branch of IGMR 54; Feb. 2021 U.S. English emendation); modern Latin and ICEL English withheld. |
| 4 | `first-reading` | Liturgy of the Word | First Reading | **Isaiah 9:1–6** (OLM/Hebrew = Vulgate/DR **Isaiah 9:2–7**; OLM 1981 n. 14, artifact pp. 65–66) | Lectionary No. 14 (this leaf) | `required`; single invariant form across Years A, B, and C (`pc-s05-night-lectionary-readings`; no shorter form). |
| 5 | `responsorial-psalm` | Liturgy of the Word | Responsorial Psalm | **Psalm 96 (Vg. 95):1–2a, 2b–3, 11–12, 13** (OLM 1981 n. 14) | Lectionary No. 14 (this leaf) | `required` primary psalm (`pc-s05-night-responsorial-psalm`; sung *Graduale* options permitted under GIRM 61; exact U.S. refrain text withheld/unverified offline). |
| 6 | `second-reading` | Liturgy of the Word | Second Reading | **Titus 2:11–14** (OLM 1981 n. 14) | Lectionary No. 14 (this leaf) | `required`; single invariant form (`pc-s05-night-lectionary-readings`; no shorter form). |
| — | *(Order of Mass)* | Liturgy of the Word | Sequence | GIRM 64 | Order of Mass | `not applicable` on the Nativity (`pc-s05-night-sequence`). |
| 7 | `gospel-acclamation` | Liturgy of the Word | Gospel Acclamation | **Alleluia** — **Luke 2:10–11** (OLM 1981 n. 14) | Lectionary No. 14 (this leaf) | `required` (outside Lent Alleluia is used, GIRM 62; exact U.S. Lectionary wording withheld). |
| 8 | `gospel` | Liturgy of the Word | Gospel | **Luke 2:1–14** (OLM 1981 n. 14) | Lectionary No. 14 (this leaf) | `required`; continuous 14-verse Nativity pericope (`pc-s05-night-lectionary-readings`; no shorter form). |
| — | *(Order of Mass)* | Liturgy of the Word | Homily, Creed, Universal Prayer | IGMR/GIRM 68; *Ordo Missae* pp. 303–308 | Order of Mass | Homily and Universal Prayer `required`; Creed `required` with `permitted` Apostles' Creed option (`pc-s05-night-creed-form`). |
| — | *(Order of Mass)* | Liturgy of the Eucharist | Offertory Chant | GIRM 74 | Order of Mass | `permitted` open U.S. chant options (`pc-s05-night-offertory-chant`); no Missal proper printed. |
| 9 | `prayer-over-the-offerings` | Liturgy of the Eucharist | Prayer over the Offerings | *Grata tibi sit, Domine* (Missal audit in shared owner) | Shared Missal owner | `required`; single prayer (short conclusion, `Qui vivit` branch of IGMR 77); modern Latin and ICEL English withheld. |
| 10 | `preface-of-the-nativity` | Liturgy of the Eucharist | Prefaces of the Nativity I–III (coupled with Eucharistic Prayer) | **Prefaces of the Nativity I–III** (`postconciliar:preface:nativity-1`, `-2`, `-3`, artifact pp. 311–346; Missal audit in shared owner) | Shared Missal owner | `required` proper Preface slot, coupled (`pc-s05-night-preface-and-ep`) with open choice of EP I (carrying the proper Christmas *Communicantes*, *Ordo Missae* pp. 347–354), EP II (with proper Preface), or EP III; **EP IV excluded** (GIRM 365(d)). |
| 11 | `communion-antiphon` | Communion Rite | Communion Antiphon | *Verbum caro factum est* (`Jn 1:14`; Missal audit in shared owner) | Shared Missal owner | `required` unless replaced by a permitted U.S. sung option (`pc-s05-night-communion-chant`, GIRM 87); modern wording withheld. |
| 12 | `prayer-after-communion` | Communion Rite | Prayer after Communion | *Da nobis, quaesumus, Domine Deus noster* (Missal audit in shared owner) | Shared Missal owner | `required`; single prayer (short conclusion, `Qui vivit` branch of IGMR 89); modern Latin and ICEL English withheld. |
| 13 | `solemn-blessing-nativity` | Concluding Rites | Optional Solemn Blessing for the Nativity | GIRM 90; `postconciliar:2002:solemn-blessings:2` (*In Nativitate Domini*, `missal-expected-targets-v1.toml` artifact p. 371; Missal audit in shared owner) | Shared Missal owner / Order of Mass | `permitted` *ad libitum* enrichment of the required final blessing (`pc-s05-night-solemn-blessing`); modern wording withheld. |

**Complete semantic branch list (synchronized with `instance/manifest.md`):**
`pc-s05-night-mass-form-selection`, `pc-s05-night-entrance-chant`, `pc-s05-night-penitential-act`, `pc-s05-night-gloria`, `pc-s05-night-lectionary-readings`, `pc-s05-night-responsorial-psalm`, `pc-s05-night-sequence`, `pc-s05-night-creed-form`, `pc-s05-night-offertory-chant`, `pc-s05-night-preface-and-ep`, `pc-s05-night-communion-chant`, `pc-s05-night-solemn-blessing`, `pc-s05-night-friday-penance`.

---

## 5. Lawful Study-Text Routes and Rights Boundaries

- **Prohibited reproductions:** No ICEL 2010/2011 *Roman Missal* English, no CCD/USCCB *Lectionary for Mass* (NAB/NABRE) English, no GIA/Conception Abbey Revised Grail psalmody, and no withheld modern Latin prayer or antiphon bodies (*Gaudeamus omnes in Domino*, *Deus, qui hanc sacratissimam noctem*, *Grata tibi sit, Domine*, Prefaces of the Nativity I–III, *Da nobis, quaesumus, Domine Deus noster*, Solemn Blessing n. 2) may be reproduced, reconstructed, or closely paraphrased.
- **Public-domain Entrance Antiphon Latin:** Only the collated public-domain Latin body for `Ps 2:7` (*Dominus dixit ad me: Filius meus es tu; ego hodie genui te.*) is printed verbatim as the Missal Latin text, owned in `shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`. Ancient Verona and Gregorian Hadrianum sacramentary prayers are discussed strictly as historical liturgical antecedents illuminating theology, never presented as modern proclaimed prayers.
- **Public-domain Scripture study text:** Tracked **Douay–Rheims (Challoner)** (`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`) with the mandatory standing notice that it is a public-domain study translation and not the approved proclaimed English of the U.S. *Lectionary for Mass*. Tracked **Clementine Vulgate**, **Revised Version (1895)**, **Brenton Septuagint**, **SBL Greek New Testament (Luke)**, and **Robinson–Pierpont Byzantine Greek (Luke, John)** serve as textual and translational controls.
