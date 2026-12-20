# Verified Missal Formulary Owner — The Holy Family of Jesus, Mary, and Joseph (`PC-S06`)

- **Shared formula identifier:** `pc-s06-holy-family-of-jesus-mary-and-joseph` (`PC-S06`, calendar key `holy-family`, temporal registry `pc-s06`)
- **Rite and edition family:** Roman Rite, postconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; U.S. English third typical edition, 2011, with the February 2021 USCCB Collect conclusion emendation)
- **Heading:** *Sanctae Familiae Iesu, Mariae et Ioseph* / The Holy Family of Jesus, Mary, and Joseph
- **Liturgical rank:** Feast of the Lord — Table of Liturgical Days, Part II, place 5 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 35(a), 59). Kept on the Sunday within the Octave of the Nativity (26–31 December), or on 30 December when no Sunday falls in that range (NUALC n. 35(a)). Outranks Saint John, Apostle and Evangelist (Feast, place 7) when falling on 27 December (`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027`, artifact pp. 15–17).
- **Liturgical color:** Unverified offline in tracked GIRM records (no GIRM 346 passage is extracted in `src/sources/`; left as an explicit offline boundary).
- **Cycle sharing:** Single proper Missal formulary shared identically across Sunday Lectionary Years A, B, and C (`PC-S06-A`, `PC-S06-B`, `PC-S06-C`), and also on the December 30 non-Sunday occurrence. Cycle-specific readings (including the optional Year B reading set alongside the common Sirach/Colossians readings) and dated occurrence verification live in the consuming leaf (`pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`).
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-12-20 (offline collation bounds established strictly against tracked witnesses in `src/sources/`).

---

## 1. Controlling Editions, Witnesses, and Verification Bounds

| Control Role | Registered Source ID | Exact Locator / SHA-256 | Verified Scope and Bounds |
| :--- | :--- | :--- | :--- |
| Target Latin edition (catalog lead) | `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | *Missale Romanum*, *editio typica tertia, reimpressio emendata* (2008) | Target typical edition; printed 2008 pages not held in Git. |
| Secondary Latin Missal (2002) & Biblia Clerus leads | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`; `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.bibliaclerus-gla-3e228020` (*S. FAMILIAE IESU, MARIAE ET IOSEPH*); verified *Ordo Missae* passages | Biblia Clerus `gla.htm`; *Ordo Missae* pp. 303–308, 311–346 (Nativity Prefaces I–III `postconciliar:preface:nativity-1..3`), 347–366 | Restricted payloads not tracked in Git. All three proper orations (Collect, Prayer over the Offerings, Prayer after Communion) have `body_status = "removed"` in `postconciliar-proper-latin-provenance-v1.toml` and remain withheld offline. |
| U.S. English Missal, ICEL Antiphonary, and FDLC leads | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` (artifact p. 21); `artifact.federation-of-diocesan-liturgical-commissions.mystagogical-reflections.2012-2013-collects.collect-mystogogy-christmas` (artifact p. 3); U.S. 2011 General Index preview (`postconciliar:us2011:index:temporal:christmas.holy-family`, indexed body p. 39) | Restricted metadata leads in `postconciliar-missal-witness-links-v1.toml` and `missal-expected-targets-v1.toml` | Payloads are restricted. No ICEL 2010/2011 English liturgical wording is reproduced, reconstructed, or closely paraphrased. |
| Rubrical & calendar controls | Verified Latin IGMR nn. 53, 54, 68, 77, 89, 355; U.S. GIRM nn. 48, 51, 53, 61–64, 68, 74, 79, 87, 90, 364, 365(a)–(d); NUALC `complete-text`; USCCB 2027 Calendar `christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17); USCCB Daily Readings `2026-12-14-page-for-2026-12-27` (`lectionary-17-02d10071`, SHA-256 `02d100716572764fbd80e27d3cbc56597384ee86771e4327c1cbdabd4a1b9e63`) | Tracked passages and artifact metadata in `src/sources/` | Confirms Sunday, 27 December 2026 appointment (Lectionary 17, with Year B alternative, omitting Saint John), Gloria (Feast, IGMR 53), Creed (Sunday, IGMR 68), Nativity Prefaces I–III, and EP I–III compatibility (EP IV excluded by GIRM 365(d)). |

---

## 2. Missal-Owned Formulary Elements, Boundaries, and Rights Dispositions

| Liturgical Unit | Scriptural / Composed Status | Controlling Locator & Collation State | Rights Disposition & Study-Text Rule |
| :--- | :--- | :--- | :--- |
| **Entrance Antiphon** | Scriptural (`Luke 2:16`) | Structural appointment confirmed in `propers.yaml` and ICEL 2010 Antiphonary (artifact p. 21); exact 2002/2008 Latin wording and ICEL 2010 English withheld. | Supply public-domain Douay–Rheims study English for `Luke 2:16` with explicit non-proclaimed notice; U.S. GIRM 48 governs sung options / recitation. |
| **Penitential Act / Sprinkling** | Order-of-Mass variable unit | *Ordo Missae* nn. 3–6; U.S. GIRM 51 permits Sunday Blessing and Sprinkling of Water when celebrated on a Sunday (applicable on Sunday, 27 December 2026). | Open rubrical choice (Forms A/B/C or Sunday Sprinkling). |
| **Gloria** | **Required** | IGMR 53 / GIRM 53 (Sundays outside Advent and Lent; Feasts). | Required by universal rubric. |
| **Collect** | Composed oration (**withheld / `body_status = "removed"`**) | `postconciliar-proper-latin-provenance-v1.toml` records `body_status = "removed"` (no collated public-domain Latin body admitted); ICEL 2011 English restricted (FDLC artifact p. 3; Feb. 2021 USCCB conclusion emendation applies). | Both modern Latin and ICEL English are withheld. Do not reconstruct wording or import the 1962 Holy Family Collect (*Domine Iesu Christe, qui Mariae et Ioseph subditus*). |
| **Sequence** | **Not applicable** | GIRM 64. | Not applicable. |
| **Profession of Faith (Creed)** | **Required** (on Sunday) | IGMR 68 / GIRM 68 (required on Sundays and Solemnities; applicable on Sunday, 27 December 2026). | Required on Sunday; choice between Nicene and Apostles' Creed open. |
| **Offertory Chant** | Order-of-Mass chant slot | GIRM 74. | Open rubrical choice. |
| **Prayer over the Offerings** | Composed oration (**withheld / `body_status = "removed"`**) | `postconciliar-proper-latin-provenance-v1.toml` records `body_status = "removed"`; short conclusion governed by IGMR 77. | Both modern Latin and ICEL English withheld; do not reconstruct or import 1962 Secret. |
| **Preface** | Prefaces of the Nativity I–III (`postconciliar:preface:nativity-1..3`) | *Ordo Missae* `praefationes` (artifact pp. 311–346); GIRM 364–365. Exact wording unextracted offline. | Structural role only; exact wording withheld. |
| **Eucharistic Prayer** | Open choice coupled to Nativity Preface | GIRM 365(a)–(d): EP I (Roman Canon, with Nativity *Communicantes* within the Octave), EP II, or EP III; EP IV excluded (GIRM 365(d)). | Open rubrical choice among EP I–III. |
| **Communion Antiphon** | Scriptural (`Baruch 3:38`) | Structural appointment confirmed in `propers.yaml` and ICEL 2010 Antiphonary (artifact p. 21); exact 2002/2008 Latin and ICEL English withheld. | Supply Douay–Rheims study English for `Baruch 3:38` with non-proclaimed notice; GIRM 87 governs sung options / recitation. |
| **Prayer after Communion** | Composed oration (**withheld / `body_status = "removed"`**) | `postconciliar-proper-latin-provenance-v1.toml` records `body_status = "removed"`; short conclusion governed by IGMR 89. | Both modern Latin and ICEL English withheld; do not reconstruct or import 1962 Postcommunion. |
| **Concluding Rites** | Ordinary blessing (optional Solemn Blessing of the Nativity *ad libitum*) | GIRM 90; `postconciliar:2002:solemn-blessings:2` (artifact p. 371); exact wording withheld offline. | Optional branch; text withheld. |

---

## 3. Open Offline Collation Boundaries

1. Printed 2008 *reimpressio emendata* and 2011 U.S. Missal pages are not held in Git; none of the three proper orations has an admitted public-domain Latin witness in `postconciliar-proper-latin-provenance-v1.toml`.
2. Restricted bytes of USCCB Daily Readings `122726.cfm` (`lectionary-17-02d10071`) are not tracked in Git; Year B reading choices (common `Sir 3:2–6, 12–14` / `Ps 128` / `Col 3:12–21` vs. Year B alternative `Gen 15:1–6; 21:1–3` / `Ps 105` [Vg. 104] / `Heb 11:8, 11–12, 17–19`, with Gospel `Lk 2:22–40` or shorter `Lk 2:22, 39–40`) rest on `src/sources/calendars/postconciliar/propers.yaml` and `christmas-handbook-pc-christmas-time-2026-2027`.
3. GIRM 66, 305, 313, 346 (vestment color) remain unextracted offline.
