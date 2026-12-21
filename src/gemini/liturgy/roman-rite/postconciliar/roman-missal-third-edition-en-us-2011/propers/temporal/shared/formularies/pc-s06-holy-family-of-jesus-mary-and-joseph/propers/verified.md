# Verified Missal Formulary Owner — The Holy Family of Jesus, Mary, and Joseph (`PC-S06`)

- **Shared formula identifier:** `pc-s06-holy-family-of-jesus-mary-and-joseph` (`PC-S06`, calendar key `holy-family`, temporal registry `pc-s06`)
- **Rite and edition family:** Roman Rite, postconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; U.S. English third typical edition, 2011, with the February 2021 USCCB Collect conclusion emendation)
- **Heading:** *Sanctae Familiae Iesu, Mariae et Ioseph* / The Holy Family of Jesus, Mary, and Joseph
- **Liturgical rank:** Feast of the Lord — Table of Liturgical Days, Part II, place 5 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 35(a), 59). Celebrated on the Sunday within the Octave of the Nativity (26–31 December), or on 30 December when no Sunday falls in that range (NUALC n. 35(a)). As a Feast of the Lord (place 5), it prevails over any occurring Feast of a Saint (place 7) when falling on 26–28 December.
- **Liturgical color:** Unverified offline in tracked GIRM records (no GIRM 346 passage is extracted in `src/sources/`; left as an explicit offline boundary).
- **Cycle sharing:** Single proper Missal formulary shared identically across Sunday Lectionary Years A, B, and C (`PC-S06-A`, `PC-S06-B`, `PC-S06-C`), as well as on the 30 December non-Sunday occurrence. Cycle-specific Lectionary appointments, dated calendar occurrences, and daily-readings checks belong exclusively to the consuming dated leaves (`propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-{a,b,c}`).
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-12-20 (offline collation bounds established strictly against tracked witnesses in `src/sources/`).

---

## 1. Controlling Editions, Witnesses, and Verification Bounds

| Control Role | Registered Source ID | Exact Locator / SHA-256 | Verified Scope and Bounds |
| :--- | :--- | :--- | :--- |
| Target Latin edition (catalog lead) | `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | *Missale Romanum*, *editio typica tertia, reimpressio emendata* (2008) | Target typical edition; printed 2008 altar-book pages are not held in Git. |
| Secondary Latin Missal (2002) & Biblia Clerus leads | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`; `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.bibliaclerus-gla-3e228020` (*S. FAMILIAE IESU, MARIAE ET IOSEPH*); verified *Ordo Missae* passages | Biblia Clerus `gla.htm`; *Ordo Missae* pp. 303–308, 311–346 (Nativity Prefaces I–III `postconciliar:preface:nativity-1..3`), 347–366, 366–370 | Restricted payloads not tracked in Git. All three proper orations (Collect, Prayer over the Offerings, Prayer after Communion) carry `body_status = "removed"` in `postconciliar-proper-latin-provenance-v1.toml` and remain withheld offline. |
| U.S. English Missal, ICEL Antiphonary, and FDLC leads | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` (artifact p. 21); `artifact.federation-of-diocesan-liturgical-commissions.mystagogical-reflections.2012-2013-collects.collect-mystogogy-christmas` (artifact p. 3); U.S. 2011 General Index preview (`postconciliar:us2011:index:temporal:christmas.holy-family`, indexed body p. 39) | Restricted metadata leads in `postconciliar-missal-witness-links-v1.toml` and `missal-expected-targets-v1.toml` | Payloads are restricted. No ICEL 2010/2011 English liturgical wording is reproduced, reconstructed, or closely paraphrased. |
| Calendar & antiphon collation warning | `src/sources/calendars/postconciliar/propers.yaml` (`holy-family`, `pc-s06`); `src/sources/inventories/postconciliar-seasonal-collation-v1.toml` | `propers.yaml` `holy-family` notes and proper incipits | Explicitly records that while Lectionary citations were read from OLM (1981) n. 17, **the Entrance Antiphon and Communion Antiphon of this Mass were NOT read from the Missal and remain uncollated model-generated leads**. |
| Rubrical controls | Verified Latin IGMR nn. 53, 54, 68, 77, 89, 355; U.S. GIRM nn. 48, 51, 53, 61–64, 68, 74, 79, 87, 90, 364, 365(a)–(d); NUALC `complete-text` | Tracked passages in `src/sources/` | Confirms Gloria (Feast, IGMR 53), Creed when celebrated on Sunday (IGMR 68), Nativity Prefaces I–III, EP I–III compatibility (EP IV excluded by GIRM 365(d)), and prayer conclusion rules (IGMR 54, 77, 89). |

---

## 2. Missal-Owned Formulary Elements, Incipits, Boundaries, and Rights Dispositions

| Liturgical Unit | Scriptural / Composed Status & Calendar Incipit | Controlling Locator & Collation State | Rights Disposition & Study-Text Rule |
| :--- | :--- | :--- | :--- |
| **Entrance Antiphon** | Scriptural lead: *Venerunt pastores festinantes* (`Luke 2:16`) | Listed in `propers.yaml` (`holy-family`) and indexed in ICEL 2010 Antiphonary (artifact p. 21), **explicitly flagged in `propers.yaml` and `postconciliar-seasonal-collation-v1.toml` as NOT read from the Missal (uncollated model-generated lead)**; modern Latin and ICEL English withheld. | Disclose the uncollated-lead boundary explicitly; supply public-domain Douay–Rheims study English for `Luke 2:16` with non-proclaimed notice; U.S. GIRM 48 governs sung options / recitation. |
| **Penitential Act / Sprinkling** | Order-of-Mass variable unit | *Ordo Missae* nn. 3–6; U.S. GIRM 51 permits Sunday Blessing and Sprinkling of Water when celebrated on a Sunday. | Open rubrical choice (Forms A/B/C, or Sunday Sprinkling on Sunday occurrences). |
| **Gloria** | **Required** | IGMR 53 / GIRM 53 (Feasts and Sundays outside Advent and Lent). | Required by universal rubric. |
| **Collect** | Composed oration — incipit: *Deus, qui praeclara nobis* (**withheld / `body_status = "removed"`**) | `propers.yaml` records the incipit; `postconciliar-proper-latin-provenance-v1.toml` records `body_status = "removed"` (no collated public-domain Latin body admitted); ICEL 2011 English restricted (FDLC artifact p. 3; Feb. 2021 USCCB conclusion emendation applies; IGMR 54). | Both modern Latin and ICEL English are withheld. Do not reconstruct wording or import the 1962 Holy Family Collect (*Domine Iesu Christe, qui Mariae et Ioseph subditus*). |
| **Sequence** | **Not applicable** | GIRM 64. | Not applicable. |
| **Profession of Faith (Creed)** | **Required on Sunday occurrences** | IGMR 68 / GIRM 68 (required on Sundays and Solemnities; omitted on the 30 December weekday occurrence). | Required on Sunday; choice between Nicene and Apostles' Creed open. |
| **Offertory Chant** | Order-of-Mass chant slot | GIRM 74. | Open rubrical choice. |
| **Prayer over the Offerings** | Composed oration — incipit: *Hostiam tibi placationis offerimus* (**withheld / `body_status = "removed"`**) | `propers.yaml` records the incipit; `postconciliar-proper-latin-provenance-v1.toml` records `body_status = "removed"`; short conclusion governed by IGMR 77. | Both modern Latin and ICEL English withheld; do not reconstruct or import 1962 Secret. |
| **Preface** | Prefaces of the Nativity I–III (`postconciliar:preface:nativity-1..3`) | *Ordo Missae* `praefationes` (artifact pp. 311–346); GIRM 364–365. Exact wording unextracted offline. | Structural role only; exact wording withheld. |
| **Eucharistic Prayer** | Open choice coupled to Nativity Preface | GIRM 365(a)–(d): EP I (Roman Canon, with Nativity *Communicantes* within the Octave), EP II, or EP III; EP IV excluded (GIRM 365(d)). | Open rubrical choice among EP I–III. |
| **Communion Antiphon** | Scriptural lead: *Deus noster in terris visus est* (`Baruch 3:38`) | Listed in `propers.yaml` (`holy-family`) and indexed in ICEL 2010 Antiphonary (artifact p. 21), **explicitly flagged in `propers.yaml` and `postconciliar-seasonal-collation-v1.toml` as NOT read from the Missal (uncollated model-generated lead)**; modern Latin and ICEL English withheld. | Disclose the uncollated-lead boundary explicitly; supply Douay–Rheims study English for `Baruch 3:38` with non-proclaimed notice; GIRM 87 governs sung options / recitation. |
| **Prayer after Communion** | Composed oration — incipit: *Quos caelestibus reficis sacramentis* (**withheld / `body_status = "removed"`**) | `propers.yaml` records the incipit; `postconciliar-proper-latin-provenance-v1.toml` records `body_status = "removed"`; short conclusion governed by IGMR 89. | Both modern Latin and ICEL English withheld; do not reconstruct or import 1962 Postcommunion. |
| **Concluding Rites** | Ordinary blessing (optional Solemn Blessing of the Nativity *ad libitum*) | GIRM 90; `postconciliar:2002:solemn-blessings:2` (artifact p. 371); exact wording withheld offline. | Optional branch; text withheld. |

---

## 3. Open Offline Collation Boundaries

1. Printed 2008 *reimpressio emendata* and 2011 U.S. Missal pages are not held in Git; none of the three proper orations has an admitted public-domain Latin witness in `postconciliar-proper-latin-provenance-v1.toml`.
2. As recorded in `src/sources/calendars/postconciliar/propers.yaml` and `postconciliar-seasonal-collation-v1.toml`, the Entrance Antiphon (*Venerunt pastores festinantes*, `Luke 2:16`) and Communion Antiphon (*Deus noster in terris visus est*, `Baruch 3:38`) were NOT read from the Missal and remain uncollated leads pending direct Missal page collation.
3. GIRM 66, 305, 313, 346 (vestment color), and exact Nativity Preface / *Communicantes* / Solemn Blessing texts remain unextracted offline.
