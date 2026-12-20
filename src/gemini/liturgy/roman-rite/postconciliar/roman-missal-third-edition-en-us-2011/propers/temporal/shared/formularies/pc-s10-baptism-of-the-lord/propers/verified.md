# Verified Missal Formulary Owner — The Baptism of the Lord (`PC-S10`)

- **Shared formula identifier:** `pc-s10-baptism-of-the-lord` (`PC-S10`, calendar key `baptism-of-the-lord`, temporal registry `pc-s10`)
- **Rite and edition family:** Roman Rite, postconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; U.S. English third typical edition, 2011, with the February 2021 USCCB Collect conclusion emendation)
- **Heading:** *In Baptismate Domini* / The Baptism of the Lord
- **Liturgical rank:** Feast of the Lord — Table of Liturgical Days, Part II, place 5 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 33, 38, 59). Closes Christmas Time; celebrated on the Sunday after 6 January, or on the following Monday when a Sunday-transferred Epiphany falls on 7 or 8 January (NUALC n. 38). In 2027, because U.S. Epiphany falls on Sunday, 3 January 2027, the Baptism of the Lord falls on **Sunday, 10 January 2027** (`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027`, artifact pp. 15–17).
- **Liturgical color:** Unverified offline in tracked GIRM records (no GIRM 346 passage is extracted in `src/sources/`; left as an explicit offline boundary).
- **Cycle sharing:** Single proper Missal formulary shared identically across Years A, B, and C (`PC-S10-A`, `PC-S10-B`, `PC-S10-C`), and on the Monday transfer occurrence. Cycle-specific readings (Year B alternative `Is 55:1–11` / `Is 12:2–3, 4bcd, 5–6` / `1 Jn 5:1–9` / `Mk 1:7–11` alongside the common Year A option `Is 42:1–4, 6–7` / `Ps 29` / `Acts 10:34–38`) and dated occurrence verification live in the consuming leaf (`pc-s10-baptism-of-the-lord-year-b`).
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-12-20 (offline collation bounds established strictly against tracked witnesses in `src/sources/`).

---

## 1. Controlling Editions, Witnesses, and Verification Bounds

| Control Role | Registered Source ID | Exact Locator / SHA-256 | Verified Scope and Bounds |
| :--- | :--- | :--- | :--- |
| Target Latin edition (catalog lead) | `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | *Missale Romanum*, *editio typica tertia, reimpressio emendata* (2008) | Target typical edition; printed 2008 pages not held in Git. |
| Secondary Latin Missal (2002) & Biblia Clerus leads | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`; `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.bibliaclerus-glb-146b4963` (*IN BAPTISMATE DOMINI*); verified *Ordo Missae* passages | Biblia Clerus `glb.htm`; Proper Preface of the Baptism of the Lord (`postconciliar:2002:preface-index:b-3`, `Index praefationum B-3`, indexed printed body p. 191, temporal body artifact p. 121 web line 5488) | Restricted payloads not tracked in Git. Primary Collect (`occurrence = 1`), Prayer over the Offerings, and Prayer after Communion remain `body_status = "removed"` / withheld. Proper Preface `b-3` is confirmed structurally. |
| Collated public-domain Latin witness for Alternative Collect (`occurrence = 2`) | `passage.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.gap-campaign-20261114-advent-christmas-baptism-of-the-lord-main-collect` (Mame 1922 printed p. 51 / artifact p. 165) | `postconciliar-proper-latin-provenance-v1.toml` (`baptism-of-the-lord`, `Collect`, `occurrence = 2`: `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`) | Supplies the verified public-domain Latin body of the Alternative Collect (*Deus, cujus Unigenitus in substantia nostrae carnis apparuit*) under 17 U.S.C. § 103(b). |
| U.S. English Missal, ICEL Antiphonary, and FDLC leads | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` (artifact p. 26); `artifact.federation-of-diocesan-liturgical-commissions.mystagogical-reflections.2012-2013-collects.collect-mystogogy-christmas` (artifact p. 6); U.S. 2011 General Index preview (`postconciliar:us2011:index:temporal:christmas.baptism`, indexed body p. 64) | Restricted metadata leads in `postconciliar-missal-witness-links-v1.toml` and `missal-expected-targets-v1.toml` | Payloads are restricted. No ICEL 2010/2011 English liturgical wording is reproduced, reconstructed, or closely paraphrased. |
| Rubrical & calendar controls | Verified IGMR nn. 53, 54, 68, 77, 89, 355; U.S. GIRM nn. 48, 51, 53, 61–64, 68, 74, 79, 87, 90, 364, 365(a)–(d); NUALC `complete-text`; USCCB 2027 Calendar `christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17); USCCB Daily Readings `2026-12-14-page-for-2027-01-10` (`lectionary-21-bf48bc75`, SHA-256 `bf48bc75c50db371ddaecf20cb6a63b1ecb927e47e7039a2327cc634abfc1962`) | Tracked passages and artifact metadata in `src/sources/` | Confirms Sunday, 10 January 2027 appointment (Lectionary 21, Year B alternative `Is 55:1–11` / `1 Jn 5:1–9` / `Mk 1:7–11`), Gloria (Feast, IGMR 53), Creed (Sunday, IGMR 68), Proper Preface (`b-3`), and EP I–III compatibility (EP IV excluded by GIRM 365(d)). |

---

## 2. Missal-Owned Formulary Elements, Boundaries, and Rights Dispositions

- **Entrance Antiphon:** Scriptural appointment `Mt 3:16–17` (`propers.yaml`, ICEL 2010 Antiphonary artifact p. 26). Exact 2002/2008 Latin and ICEL 2010 English withheld; supply Douay–Rheims study English with non-proclaimed notice.
- **Penitential Act / Sprinkling:** Open choice on Sunday (Forms A/B/C or Sunday Blessing and Sprinkling of Water, GIRM 51).
- **Gloria:** Required (Feast; IGMR 53 / GIRM 53).
- **Collect (primary, `occurrence = 1`):** Withheld (`body_status = "removed"`). Do not reconstruct wording or quote ICEL English.
- **Alternative Collect (`occurrence = 2`, collated/permitted public-domain Latin witness, Mame 1922 p. 51 / artifact p. 165):**
  `Deus, cujus Unigenitus in substantia nostrae carnis apparuit: praesta, quaesumus; ut per eum, quem similem nobis foris agnovimus, intus reformari mereamur: Qui tecum.` (Long conclusion governed by IGMR 54; Feb. 2021 USCCB English conclusion emendation applies; ICEL English withheld — describe plainly in original prose.)
- **Creed:** Required when celebrated on Sunday (IGMR 68 / GIRM 68; applicable on Sunday, 10 January 2027).
- **Sequence:** Not applicable (GIRM 64).
- **Prayer over the Offerings:** Withheld (`body_status = "removed"`); short conclusion governed by IGMR 77.
- **Proper Preface:** Proper Preface of the Baptism of the Lord (`postconciliar:2002:preface-index:b-3`, indexed printed body p. 191, temporal body artifact p. 121); exact wording withheld offline.
- **Eucharistic Prayer:** Open choice among EP I (Roman Canon, no proper *Communicantes* on the Baptism of the Lord), EP II, or EP III; EP IV excluded because the Feast carries a Proper Preface (GIRM 365(d)).
- **Communion Antiphon:** Scriptural appointment `Jn 1:32, 34` (`propers.yaml`, ICEL 2010 Antiphonary artifact p. 26). Exact 2002/2008 Latin and ICEL 2010 English withheld; supply Douay–Rheims study English with non-proclaimed notice.
- **Prayer after Communion:** Withheld (`body_status = "removed"`); short conclusion governed by IGMR 89.
- **Concluding Rites:** Ordinary blessing (GIRM 90).

---

## 3. Open Offline Collation Boundaries

1. Printed 2008 *reimpressio emendata* and 2011 U.S. Missal pages are not held in Git; all ICEL English wording and the primary Collect, Prayer over the Offerings, Prayer after Communion, and Proper Preface wording remain withheld offline.
2. GIRM 66, 305, 313, 346 (vestment color) remain unextracted offline.
