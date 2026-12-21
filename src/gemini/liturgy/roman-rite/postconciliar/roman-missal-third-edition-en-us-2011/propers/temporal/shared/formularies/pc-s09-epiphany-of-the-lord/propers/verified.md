# Verified Missal Formulary Owner — The Epiphany of the Lord (`PC-S09`)

- **Shared formula identifier:** `pc-s09-epiphany-of-the-lord` (`PC-S09`, calendar key `epiphany`, singular registry `pc-01-06`, transferred in the dioceses of the United States to the Sunday falling between 2 January and 8 January inclusive)
- **Rite and edition family:** Roman Rite, postconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; U.S. English third typical edition, 2011, with the February 2021 USCCB Collect conclusion emendation)
- **Heading:** *In Epiphania Domini* / The Epiphany of the Lord — *Ad Missam in vigilia* (`PC-S09-ABC-VIGIL`) and *Ad Missam in die* (`PC-S09-ABC-DAY`, Lectionary No. 20)
- **Liturgical rank:** Solemnity of the Lord — Table of Liturgical Days, Part I, place 2 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 7, 37, 59). Where Epiphany is not observed as a Holy Day of Obligation on 6 January (as in the dioceses of the United States of America), it is transferred to the Sunday falling between 2 January and 8 January inclusive (NUALC n. 7(a)).
- **Liturgical color:** Unverified offline in tracked GIRM records (no GIRM 346 passage is extracted in `src/sources/`; left as an explicit offline boundary).
- **Cycle sharing & Mass forms:** Invariant annual readings across Sunday Lectionary Years A, B, and C (`ABC` coverage marker). Dated occurrence verification, Lectionary pericopes, and daily-readings checks belong exclusively to the consuming leaf (`propers/temporal/pc-s09-epiphany-of-the-lord-abc-day`); `PC-S09-ABC-VIGIL` remains closed.
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-12-20 (offline collation bounds established strictly against tracked witnesses in `src/sources/`).

---

## 1. Controlling Editions, Witnesses, and Verification Bounds

| Control Role | Registered Source ID | Exact Locator / SHA-256 | Verified Scope and Bounds |
| :--- | :--- | :--- | :--- |
| Target Latin edition (catalog lead) | `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | *Missale Romanum*, *editio typica tertia, reimpressio emendata* (2008) | Target typical edition; printed 2008 altar-book pages are not held in Git. |
| Secondary Latin Missal (2002) & Biblia Clerus leads | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`; `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.bibliaclerus-glb-146b4963` (*Ad Missam in die*); verified *Ordo Missae* passages | Biblia Clerus `glb.htm`; *Ordo Missae* pp. 303–308, 311–346 (Preface of the Epiphany `postconciliar:preface:epiphany-1`), 347–366 (EP I proper *Communicantes* for the Epiphany), 366–370; Solemn Blessing n. 4 *In Epiphania Domini* (`postconciliar:2002:solemn-blessings:4`, artifact p. 372) | Restricted payloads not tracked in Git. Structural appointments, Epiphany Preface, Roman Canon proper *Communicantes*, and Solemn Blessing n. 4 are confirmed in verified *Ordo Missae* passages and `missal-expected-targets-v1.toml`. |
| Collated public-domain Latin witnesses for all three Day orations | `passage.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.gap-campaign-20261114-held-v5-epiphany-day-collect` (Mame 1922 p. 47 / artifact p. 161); `...advent-christmas-epiphany-day-prayer-over-the-offerings` (Mame 1922 pp. 48–49 / artifact pp. 162–163); `...advent-christmas-epiphany-day-prayer-after-communion` (Mame 1922 p. 52 / artifact p. 166) | `postconciliar-proper-latin-provenance-v1.toml` (`epiphany` / `Mass during the Day`: all three orations `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`) | Supply all three verified public-domain Latin oration bodies for *Ad Missam in die* under 17 U.S.C. § 103(b), with postconciliar conclusions governed by IGMR 54, 77, and 89. Vigil Mass orations remain withheld (`body_status = "removed"`). |
| U.S. English Missal, ICEL Antiphonary, and FDLC leads | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` (artifact p. 24); `artifact.federation-of-diocesan-liturgical-commissions.mystagogical-reflections.2012-2013-collects.collect-mystogogy-christmas` (artifact p. 5); U.S. 2011 General Index preview (`postconciliar:us2011:index:temporal:christmas.epiphany`, indexed body p. 49) | Restricted metadata leads in `postconciliar-missal-witness-links-v1.toml` and `missal-expected-targets-v1.toml` | Payloads are restricted. No ICEL 2010/2011 English liturgical wording is reproduced, reconstructed, or closely paraphrased. |
| Calendar & antiphon collation warning | `src/sources/calendars/postconciliar/propers.yaml` (`epiphany` / `day`); `src/sources/inventories/postconciliar-seasonal-collation-v1.toml` | `propers.yaml` `epiphany` notes and proper incipits | Explicitly records that **the Entrance Antiphon (*Ecce advenit Dominator Dominus*) and Communion Antiphon (*Vidimus stellam eius in Oriente*) were NOT read from the Missal and remain uncollated model-generated leads** (see `postconciliar-seasonal-collation-v1.toml`). |
| Rubrical controls | Verified IGMR nn. 53, 54, 68, 77, 89, 355; U.S. GIRM nn. 48, 51, 53, 61–64, 68, 74, 79, 87, 90, 364, 365(a)–(d); NUALC `complete-text` | Tracked passages in `src/sources/` | Confirms Gloria and Creed required (Solemnity, IGMR 53, 68), Epiphany Preface (`epiphany-1`), EP I–III compatibility (EP IV excluded by GIRM 365(d)), and prayer conclusion rules (IGMR 54, 77, 89). |

---

## 2. Missal-Owned Formulary Elements (*Ad Missam in die*, `PC-S09-ABC-DAY`)

- **Entrance Antiphon — calendar lead *Ecce advenit Dominator Dominus* (`Mal 3:1; 1 Chr 29:12`):** Listed in `propers.yaml` and indexed in ICEL 2010 Antiphonary (artifact p. 24), **explicitly flagged in `propers.yaml` and `postconciliar-seasonal-collation-v1.toml` as NOT read from the Missal (uncollated lead)**. Exact 2002/2008 Latin wording and ICEL 2010 English withheld; disclose the uncollated-lead boundary and supply Douay–Rheims study English for `Mal 3:1` and `1 Chr 29:12` with non-proclaimed notice.
- **Gloria:** Required (Solemnity; IGMR 53 / GIRM 53).
- **Collect — incipit *Deus, qui hodierna die Unigenitum tuum* (collated/permitted public-domain Latin witness, Mame 1922 p. 47 / artifact p. 161):**
  `Deus, qui hodierna die Unigenitum tuum gentibus stella duce revelasti: concede propitius; ut, qui jam te ex fide cognovimus, usque ad contemplandam speciem tuae celsitudinis perducamur. Per eumdem Dominum nostrum Jesum Christum.` (Postconciliar long conclusion governed by IGMR 54; Feb. 2021 USCCB English conclusion emendation applies; ICEL English withheld — describe plainly in original prose without echoing ICEL.)
- **Creed:** Required (Solemnity; IGMR 68 / GIRM 68).
- **Sequence:** Not applicable (GIRM 64).
- **Prayer over the Offerings — incipit *Ecclesiae tuae, quaesumus, Domine* (collated/permitted public-domain Latin witness, Mame 1922 pp. 48–49 / artifact pp. 162–163):**
  `Ecclesiae tuae, quaesumus, Domine, dona propitius intuere: quibus non jam aurum, thus et myrrha profertur; sed quod eisdem muneribus declaratur, immolatur et sumitur, Jesus Christus Filius tuus Dominus noster: Qui tecum.` (Short conclusion governed by IGMR 77; ICEL English withheld.)
- **Preface:** Preface of the Epiphany (`postconciliar:preface:epiphany-1`, artifact pp. 311–346); exact wording withheld offline.
- **Eucharistic Prayer:** Open choice among EP I (Roman Canon, carrying proper *Communicantes* for the Epiphany), EP II, or EP III; EP IV excluded by GIRM 365(d).
- **Communion Antiphon — calendar lead *Vidimus stellam eius in Oriente* (`Mt 2:2`):** Listed in `propers.yaml` and indexed in ICEL 2010 Antiphonary (artifact p. 24), **explicitly flagged in `propers.yaml` and `postconciliar-seasonal-collation-v1.toml` as NOT read from the Missal (uncollated lead)**. Exact 2002/2008 Latin and ICEL 2010 English withheld; disclose the uncollated-lead boundary and supply Douay–Rheims study English with non-proclaimed notice.
- **Prayer after Communion — incipit *Caelesti lumine, quaesumus, Domine* (collated/permitted public-domain Latin witness, Mame 1922 p. 52 / artifact p. 166):**
  `Caelesti lumine, quaesumus, Domine, semper et ubique nos praeveni: ut mysterium, cujus nos participes esse voluisti, et puro cernamus intuitu, et digno percipiamus affectu. Per.` (Short conclusion governed by IGMR 89; ICEL English withheld.)
- **Concluding Rites:** Optional Solemn Blessing n. 4 (*In Epiphania Domini*, `postconciliar:2002:solemn-blessings:4`, artifact p. 372; GIRM 90); exact text withheld offline. (Optional Proclamation of the Date of Easter and the Moveable Feasts after the Gospel is recorded only where verified in `src/sources/works/united-states-conference-of-catholic-bishops/announcement-of-easter-and-the-moveable-feasts/`.)

---

## 3. Open Offline Collation Boundaries

1. Printed 2008 *reimpressio emendata* and 2011 U.S. Missal pages are not held in Git; all ICEL English wording remains withheld.
2. As recorded in `propers.yaml` and `postconciliar-seasonal-collation-v1.toml`, the Entrance Antiphon (*Ecce advenit Dominator Dominus*) and Communion Antiphon (*Vidimus stellam eius in Oriente*) were NOT read from the Missal and remain uncollated leads; exact 2002/2008 Latin texts of the Epiphany Preface, proper *Communicantes*, and Solemn Blessing n. 4 are not extracted in `src/sources/`.
3. GIRM 66, 305, 313, 346 (vestment color) remain unextracted offline.
