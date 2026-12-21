# Verified Missal Formulary Owner — Solemnity of Mary, the Holy Mother of God (`PC-S07`)

- **Shared formula identifier:** `pc-s07-mary-holy-mother-of-god` (`PC-S07`, calendar key `mary-mother-of-god`, temporal registry `pc-s07`)
- **Rite and edition family:** Roman Rite, postconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; U.S. English third typical edition, 2011, with the February 2021 USCCB Collect conclusion emendation)
- **Heading:** *In Octava Nativitatis Domini — Sollemnitas Sanctae Dei Genetricis Mariae* / Solemnity of Mary, the Holy Mother of God (1 January)
- **Liturgical rank:** Solemnity — Table of Liturgical Days, Part I, place 3 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 35(f), 59). Fixed on 1 January, the Octave Day of the Nativity of the Lord, whether Sunday or weekday; Holy Day of Obligation in the dioceses of the United States (except when falling on Saturday or Monday under the 1991 USCCB complementary norm to c. 1246 §2; Friday 1 January 2027 carries the precept).
- **Liturgical color:** Unverified offline in tracked GIRM records (no GIRM 346 passage is extracted in `src/sources/`; left as an explicit offline boundary).
- **Cycle sharing:** Single proper Missal formulary with invariant annual readings across Sunday Lectionary Years A, B, and C (`PC-S07-ABC`, Lectionary No. 18). Dated occurrence resolution, Lectionary pericopes, and daily-readings checks belong exclusively to the consuming leaf (`propers/temporal/pc-s07-mary-holy-mother-of-god-abc`).
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-12-21 (offline collation bounds established strictly against tracked witnesses in `src/sources/`).

---

## 1. Controlling Editions, Witnesses, and Verification Bounds

| Control Role | Registered Source ID | Exact Locator / SHA-256 | Verified Scope and Bounds |
| :--- | :--- | :--- | :--- |
| Target Latin edition (catalog lead) | `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | *Missale Romanum*, *editio typica tertia, reimpressio emendata* (2008), incorporating *Notitiae* 44 (2008) pp. 369–370 variations | Target typical edition; printed 2008 altar-book pages are not held in Git. |
| Secondary Latin Missal (2002) & Biblia Clerus leads | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944` (artifact pp. 110–111; expected-target row `pc2002-temporal-mary-mother-of-god`); `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.bibliaclerus-glb-146b4963` (`glb.htm#fk`, *SOLLEMNITAS SANCTAE DEI GENETRICIS MARIAE*); verified *Ordo Missae* passages | *Ordo Missae* pp. 303–308, 311–346 (`postconciliar:preface:mary-1`, *Praefatio I de beata Maria Virgine — Et te in sollemnitate*), 347–366 (EP I proper Christmas Octave *Communicantes*), 366–370; Solemn Blessing n. 3 *Initio anni* (`postconciliar:2002:solemn-blessings:3`, artifact p. 371) | Restricted payloads not tracked in Git. Structural appointments, Preface I of the BVM, Christmas Octave *Communicantes* in EP I, and Solemn Blessing n. 3 are confirmed in verified *Ordo Missae* records and `missal-expected-targets-v1.toml`. |
| Collated public-domain Latin witnesses for both Entrance Antiphons and Collect | `passage.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.gap-campaign-20261114-advent-christmas-mary-mother-of-god-main-entrance-antiphon` (Mame 1922 p. 49* / artifact p. 927); `...entrance-antiphon-alternative` (Mame 1922 p. 21 / artifact p. 135); `passage.catholic-church.missale-romanum.pustet-ratisbon-1862.gap-campaign-20261114-advent-christmas-mary-mother-of-god-main-collect` (Pustet 1862 p. 30 / artifact p. 116) | `postconciliar-proper-latin-provenance-v1.toml` (`mary-mother-of-god`: Entrance Antiphon, Entrance Antiphon alternative, and Collect all `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`) | Supply exact verified public-domain Latin bodies under 17 U.S.C. § 103(b), including the official 2008 Collect text (*per quam meruimus auctorem vitae suscipere...*) and *Notitiae* 44 (2008) citation update (`Is 9:1, 5`). Prayer over the Offerings and Prayer after Communion remain withheld (`body_status = "removed"`). |
| U.S. English Missal, ICEL Antiphonary, and FDLC leads | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` (artifact p. 22); `artifact.federation-of-diocesan-liturgical-commissions.mystagogical-reflections.2012-2013-collects.collect-mystogogy-christmas` (artifact p. 4); U.S. 2011 General Index preview (`postconciliar:us2011:index:temporal:christmas.mary`, indexed body p. 44) | Restricted metadata leads in `postconciliar-missal-witness-links-v1.toml` and `missal-expected-targets-v1.toml` | Payloads are restricted. No ICEL 2010/2011 English liturgical wording is reproduced, reconstructed, or closely paraphrased. |
| Calendar & antiphon collation warning | `src/sources/calendars/postconciliar/propers.yaml` (`mary-mother-of-god`, `pc-s07`) | `propers.yaml` `mary-mother-of-god` notes | Explicitly records that while Lectionary citations were read from OLM (1981) n. 18 (artifact p. 68 / printed p. 14) and both Entrance Antiphons and the Collect carry collated 2026-11-14 public-domain Latin bodies, **the Communion Antiphon (*Iesus Christus heri et hodie*, `Heb 13:8`) was NOT read from the Missal and remains an uncollated model-generated lead**. |
| Rubrical controls | Verified IGMR nn. 53, 54, 68, 77, 89, 355; U.S. GIRM nn. 48, 51, 53, 61–64, 68, 74, 79, 87, 90, 364, 365(a)–(d); NUALC `complete-text` | Tracked passages in `src/sources/` | Confirms Gloria and Creed required (Solemnity, IGMR 53, 68), BVM Preface I, EP I–III compatibility (EP IV excluded by GIRM 365(d)), and prayer conclusion rules (IGMR 54, 77, 89). |

---

## 2. Missal-Owned Formulary Elements (`PC-S07-ABC`)

- **Entrance Antiphon — Option 1 (*Salve, sancta Parens*, Sedulius; collated/permitted public-domain Latin, Mame 1922 p. 49* / artifact p. 927):**
  `Salve, sancta Parens, enixa puerpera Regem, qui caelum terramque regit in saecula saeculorum.` (ICEL English withheld; describe plainly in original prose without echoing ICEL. Appointed as an alternative [*Vel*] pair with Option 2.)
- **Entrance Antiphon — Option 2 (*Lux fulgebit hodie super nos*, `Is 9:1, 5; Lk 1:33` [*Notitiae* 44 (2008) p. 370 citation update]; collated/permitted public-domain Latin, Mame 1922 p. 21 / artifact p. 135):**
  `Lux fulgebit hodie super nos, quia natus est nobis Dominus; et vocabitur admirabilis, Deus, Princeps pacis, Pater futuri saeculi: cuius regni non erit finis.` (ICEL English withheld; supply Douay–Rheims study English for underlying Scripture verses with non-proclaimed notice.)
- **Gloria:** **Required** (Solemnity; IGMR 53 / GIRM 53).
- **Collect — incipit *Deus, qui salutis aeternae* (collated/permitted public-domain Latin, Pustet 1862 p. 30 / artifact p. 116, matching the 2008 emended text):**
  `Deus, qui salutis aeternae, beatae Mariae virginitate fecunda, humano generi praemia praestitisti, tribue, quaesumus, ut ipsam pro nobis intercedere sentiamus, per quam meruimus auctorem vitae suscipere, Dominum nostrum Iesum Christum, Filium tuum. Qui tecum.` (Long conclusion governed by IGMR 54; Feb. 2021 USCCB English conclusion emendation applies; ICEL English withheld — describe plainly without echoing ICEL.)
- **Profession of Faith (Creed):** **Required** (Solemnity; IGMR 68 / GIRM 68).
- **Sequence:** Not applicable (GIRM 64).
- **Prayer over the Offerings — incipit *Deus, qui bona cuncta inchoas* (`body_status = "removed"`):** Incipit recorded in `propers.yaml`; no public-domain Latin antecedent admitted in `postconciliar-proper-latin-provenance-v1.toml` and ICEL English withheld. Short conclusion governed by IGMR 77. Do not reconstruct wording or import the 1962 Secret (*Muneribus nostris*).
- **Preface:** Preface I of the Blessed Virgin Mary (`postconciliar:preface:mary-1`, *Et te in sollemnitate*, Missale Romanum 2002 digital PDF p. 111 / *Ordo Missae* pp. 311–346); exact wording withheld offline.
- **Eucharistic Prayer:** Open choice among EP I (Roman Canon, with the proper Christmas Octave *Communicantes* on the Octave Day), EP II, or EP III; EP IV excluded by GIRM 365(d).
- **Communion Antiphon — calendar lead *Iesus Christus heri et hodie* (`Heb 13:8`):** Listed in `propers.yaml` and indexed in ICEL 2010 Antiphonary (artifact p. 22), **explicitly flagged in `propers.yaml` as NOT read from the Missal (uncollated model-generated lead)**. Exact 2002/2008 Latin and ICEL English withheld; disclose the uncollated-lead boundary and supply Douay–Rheims study English for `Heb 13:8` with non-proclaimed notice.
- **Prayer after Communion — incipit *Sumpsimus, Domine, laeti* (`body_status = "removed"`):** Incipit recorded in `propers.yaml`; no public-domain Latin antecedent admitted in `postconciliar-proper-latin-provenance-v1.toml` and ICEL English withheld. Short conclusion governed by IGMR 89. Do not reconstruct wording or import the 1962 Postcommunion (*Haec nos communio*).
- **Concluding Rites:** Ordinary blessing or optional Solemn Blessing n. 3 (*Initio anni*, `postconciliar:2002:solemn-blessings:3`, artifact p. 371; GIRM 90); exact wording withheld offline.

---

## 3. Open Offline Collation Boundaries

1. Printed 2008 *reimpressio emendata* and 2011 U.S. Missal pages are not held in Git; all ICEL English wording remains withheld.
2. Prayer over the Offerings (*Deus, qui bona cuncta inchoas*) and Prayer after Communion (*Sumpsimus, Domine, laeti*) carry `body_status = "removed"` in `postconciliar-proper-latin-provenance-v1.toml` and have no locally published Latin text.
3. As recorded in `propers.yaml`, the Communion Antiphon (*Iesus Christus heri et hodie*, `Heb 13:8`) was NOT read from the Missal and remains an uncollated lead; exact texts of BVM Preface I, proper Christmas Octave *Communicantes*, Solemn Blessing n. 3, and GIRM 66, 305, 313, 346 (vestment color) remain unextracted offline.
