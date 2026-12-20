# Verified Missal Formulary Owner — The Nativity of the Lord (`PC-S05`)

- **Shared formula identifier:** `pc-s05-nativity-of-the-lord` (`PC-S05`, calendar key `nativity`, singular registry `pc-12-25`, fixed date `12-25` with evening Vigil on `12-24`)
- **Rite and edition family:** Roman Rite, postconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; U.S. English third typical edition, 2011, with the February 2021 USCCB Collect conclusion emendation)
- **Heading:** *In Nativitate Domini* / The Nativity of the Lord — four distinct proper Mass formularies:
  1. *Ad Missam in vigilia* — Vigil Mass (`PC-S05-ABC-VIGIL`, Lectionary No. 13)
  2. *Ad Missam in nocte* — Mass during the Night (`PC-S05-ABC-NIGHT`, Lectionary No. 14)
  3. *Ad Missam in aurora* — Mass at Dawn (`PC-S05-ABC-DAWN`, Lectionary No. 15)
  4. *Ad Missam in die* — Mass during the Day (`PC-S05-ABC-DAY`, Lectionary No. 16)
- **Liturgical rank:** Solemnity of the Lord — Table of Liturgical Days, Part I, place 2 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 32–35, 59); Holy Day of Obligation in the United States (`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027`, artifact pp. 15–17).
- **Liturgical color:** Unverified offline in tracked GIRM records (no GIRM 346 passage is extracted in `src/sources/`; left as an explicit offline boundary).
- **Cycle sharing & Mass forms:** All four Mass formularies are invariant across Sunday Lectionary Years A, B, and C (`ABC` coverage marker). Each of the four Mass forms has its own consuming leaf under `propers/temporal/pc-s05-nativity-of-the-lord-abc-{vigil,night,dawn,day}`, which owns its Lectionary readings, Responsorial Psalm, Gospel Acclamation, and dated occurrence verification.
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-12-20 (offline collation bounds established strictly against tracked witnesses in `src/sources/`).

---

## 1. Controlling Editions, Witnesses, and Verification Bounds

| Control Role | Registered Source ID | Exact Locator / SHA-256 | Verified Scope and Bounds |
| :--- | :--- | :--- | :--- |
| Target Latin edition (catalog lead) | `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | *Missale Romanum*, *editio typica tertia, reimpressio emendata* (2008) | Target typical edition. Printed 2008 altar-book pages for *In Nativitate Domini* are not held in Git; full 2002-to-2008 equivalence remains unverified offline. |
| 2008 *reimpressio emendata* status & *Ordo Missae* variations | `passage.holy-see.reimpressio-emendata-missalis-romani-notice-2008.italian-notitiae-503-504.edition-status`; `passage.holy-see.variationes-et-additiones-missalis-romani-2008.latin-notitiae-503-504.ordo-missae` | *Notitiae* 44 (2008), nn. 503–504, printed pp. 367, 371–372/384–385 (`official-pdf-74c8d174`, SHA-256 `74c8d1740284984d0f4d64b2223edf805dadfa55aec8a92f8cfba9ab901eca0f`) | Restricted PDF not distributed in Git; verified passages govern *Ordo Missae* variations and solemn-blessing rubric. |
| Secondary Latin Missal (2002) & Biblia Clerus leads | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`; `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.bibliaclerus-gla-3e228020`; verified *Ordo Missae* passages `ordo-missae-ritus-initiales-et-liturgia-verbi`, `ordo-missae-praefationes`, `ordo-missae-prex-eucharistica-i`, `ordo-missae-preces-eucharisticae-ii-iv`, `ordo-missae-ritus-communionis-et-conclusionis` | Biblia Clerus `gla.htm` (*Ad Missam in vigilia*, *in nocte*, *in aurora*, *in die*); *Ordo Missae* pp. 303–308, 311–346 (Nativity Prefaces I–III `postconciliar:preface:nativity-1..3`), 347–366 (EP I proper *Communicantes* for the Nativity), 366–371 (Solemn Blessing n. 2 *In Nativitate Domini*, `postconciliar:2002:solemn-blessings:2`, artifact p. 371) | Restricted payloads not tracked in Git. Structural appointments, Prefaces I–III, Roman Canon proper *Communicantes*, and Solemn Blessing n. 2 are confirmed in verified *Ordo Missae* passages and `missal-expected-targets-v1.toml`; uncollated modern Latin prayer bodies remain withheld. |
| U.S. English Missal, ICEL Antiphonary, and FDLC leads | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` (artifact pp. 20–21); `artifact.federation-of-diocesan-liturgical-commissions.mystagogical-reflections.2012-2013-collects.collect-mystogogy-christmas` (artifact p. 2); U.S. 2011 General Index preview (`postconciliar:us2011:index:temporal:christmas.nativity`, indexed body p. 35) | Restricted metadata leads in `postconciliar-missal-witness-links-v1.toml` and `missal-expected-targets-v1.toml` | Payloads are restricted. No ICEL 2010/2011 English liturgical wording is reproduced, reconstructed, or closely paraphrased. |
| Rubrical & calendar controls | `passage.catholic-church.institutio-generalis-missalis-romani.latin-missale-romanum-typica-tertia-2002.{53,68,355,legacy-study-review-20261112-54,legacy-study-review-20261112-77,modern-short-conclusions-20261112-89}`; `passage.catholic-church.institutio-generalis-missalis-romani.english-us-2011-emended-2021.{48,51,53,61,62,63,64,68,74,79,87,90,364,365-a,365-b,365-c,365-d}`; `passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`; `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` | Verified IGMR/GIRM/NUALC passages and USCCB 2027 Calendar artifact pp. 15–17 | Confirms Gloria (IGMR 53), Creed (IGMR 68 — with the Christmas genuflection rubric at *Et incarnatus est* noted strictly where witnessed in `ordo-missae` / `rubrics.yaml`), Prefaces I–III (`postconciliar:preface:nativity-1..3`), EP I–III compatibility (EP IV excluded by GIRM 365(d)), and the four Christmas Masses (Lectionary 13–16) on Friday, 25 December 2026. |
| Collated public-domain Latin witnesses | `postconciliar-proper-latin-provenance-v1.toml` (`nativity` entries): Pustet Ratisbon 1862 (`gap-campaign-20261114-ordinary-christological-nativity-*`), Feltoe 1896 *Sacramentarium Veronense* (`nativity-vigil-prayer-over-the-offerings`, `nativity-day-prayer-after-communion`), Lasance 1945 (`acclamation-dies-sanctificatus-historical-latin-20261112`), Clementine Vulgate editorial projection (`dominus-dixit-ad-me-filius-63dcb5bc-la`) | Tracked verified passages in `src/sources/works/` | Supply the 10 collated, `permitted` public-domain Latin units itemized below; all remaining 12 modern Latin units remain `body_status = "removed"` / withheld. |

---

## 2. Collated Public-Domain Latin Units vs. Rights-Withheld Units across the Four Forms

Under `postconciliar-proper-latin-provenance-v1.toml`, **10** Latin units across the four Nativity forms have collated, `permitted` (`public-domain`) Latin witnesses, while **12** units remain `body_status = "removed"` (withheld). All ICEL 2010/2011 English liturgical wording is withheld (`rights-limited`).

### A. Vigil Mass (`PC-S05-ABC-VIGIL`, Lectionary 13)
- **Entrance Antiphon (`Ex 16:6–7`, collated/permitted):** `Hodie scietis, quia veniet Dominus, et salvabit nos: et mane videbitis gloriam ejus.` (Pustet 1862 printed p. 14 / artifact p. 100, `gap-campaign-20261114-ordinary-christological-nativity-vigil-entrance-antiphon`).
- **Collect:** Withheld (`body_status = "removed"`). Do not reconstruct or quote ICEL wording.
- **Gospel Acclamation (collated/permitted):** `Crastina die delebitur iniquitas terrae: et regnabit super nos Salvator mundi.` (Pustet 1862 printed p. 15 / artifact p. 101, `gap-campaign-20261114-ordinary-christological-nativity-vigil-gospel-acclamation`).
- **Prayer over the Offerings (collated/permitted):** `Tanto nos Dñe quaesumus promptiore servitio haec praecurrere concede sollemnia quanto in his constare principium nostrae redemptionis ostendis per.` (Feltoe 1896 *Sacramentarium Veronense* printed p. 162 / artifact p. 186, `gap-campaign-20261114-ordinary-christological-nativity-vigil-prayer-over-the-offerings`; short conclusion governed by IGMR 77).
- **Communion Antiphon (`Is 40:5`, collated/permitted):** `Revelabitur gloria Domini: et videbit omnis caro salutare Dei nostri.` (Pustet 1862 printed p. 15 / artifact p. 101, `gap-campaign-20261114-ordinary-christological-nativity-vigil-communion-antiphon`).
- **Prayer after Communion:** Withheld (`body_status = "removed"`).

### B. Mass during the Night (`PC-S05-ABC-NIGHT`, Lectionary 14)
- **Entrance Antiphon (`Ps 2:7`, collated/permitted):** `Dominus dixit ad me: Filius meus es tu; ego hodie genui te.` (Clementine Vulgate editorial projection, `dominus-dixit-ad-me-filius-63dcb5bc-la`).
- **Entrance Antiphon (alternative):** Withheld (`body_status = "removed"`).
- **Collect, Prayer over the Offerings, Prayer after Communion:** All three withheld (`body_status = "removed"`).
- **Communion Antiphon:** Scriptural appointment `Jn 1:14` (`propers.yaml`); ICEL English withheld; supply Douay–Rheims study English with non-proclaimed notice.

### C. Mass at Dawn (`PC-S05-ABC-DAWN`, Lectionary 15)
- **Entrance Antiphon (`Is 9:1, 5; Lk 1:33`, collated/permitted):** `Lux fulgebit hodie super nos: quia natus est nobis Dominus: et vocabitur Admirabilis, Deus, Princeps pacis, Pater futuri saeculi: cujus regni non erit finis.` (Pustet 1862 printed pp. 17–18 / artifact pp. 103–104, `gap-campaign-20261114-ordinary-christological-nativity-dawn-entrance-antiphon`; in `Notitiae` 44 [2008], p. 370, the 2008 *Variationes* notes the biblical citation adjustment `Cf. Is 9,1.5`).
- **Collect, Prayer over the Offerings, Communion Antiphon (`Zech 9:9`), Prayer after Communion:** Modern Latin bodies withheld (`body_status = "removed"`); supply Douay–Rheims study English for `Zech 9:9` with non-proclaimed notice. For the Dawn Communion Antiphon (*Exsulta, filia Sion*), `postconciliar-proper-translations-v1.toml` records that the secondary 2002 Missal reads *veniet* against Pustet 1862 printed p. 19 *venit* (with orthographic *Exulta/Exsulta*, *Jerusalem/Ierusalem*).

### D. Mass during the Day (`PC-S05-ABC-DAY`, Lectionary 16)
- **Entrance Antiphon (`Is 9:5`, collated/permitted):** `Puer natus est nobis, et filius datus est nobis: cujus imperium super humerum ejus: et vocabitur nomen ejus, magni consilii Angelus.` (Pustet 1862 printed p. 19 / artifact p. 105, `gap-campaign-20261114-ordinary-christological-nativity-day-entrance-antiphon`).
- **Collect, Prayer over the Offerings:** Withheld (`body_status = "removed"`).
- **Gospel Acclamation (collated/permitted):** `Dies sanctificatus illuxit nobis: venite, gentes, et adorate Dominum: quia hodie descendit lux magna super terram.` (Lasance 1945 printed p. 145, `acclamation-dies-sanctificatus-historical-latin-20261112`).
- **Communion Antiphon (`Ps 98:3`, collated/permitted):** `Viderunt omnes fines terrae salutare Dei nostri.` (Pustet 1862 printed p. 20 / artifact p. 106, `gap-campaign-20261114-ordinary-christological-nativity-day-communion-antiphon`).
- **Prayer after Communion (collated/permitted):** `Praesta misericors Ds̄ ut natus hodie Salvator mundi sicut Divinae nobis generationis est Auctor ita et inmortalitatis sit ipse Largitor per.` (Feltoe 1896 *Sacramentarium Veronense* printed p. 164 / artifact p. 188, `gap-campaign-20261114-ordinary-christological-nativity-day-prayer-after-communion`; short conclusion governed by IGMR 89).

### E. Shared Ordinary & Structural Controls across All Four Forms
- **Gloria:** Required (Solemnity; IGMR 53 / GIRM 53).
- **Creed:** Required (Solemnity; IGMR 68 / GIRM 68).
- **Sequence:** Not applicable (GIRM 64).
- **Prefaces:** Three Prefaces of the Nativity of the Lord (`postconciliar:preface:nativity-1`, `-2`, `-3`, artifact pp. 311–346); exact wording withheld offline.
- **Eucharistic Prayer:** Open choice among EP I (Roman Canon, carrying a proper *Communicantes* for the Nativity), EP II (with proper Preface, GIRM 365(b)), or EP III (GIRM 365(c)); EP IV is excluded because the Solemnity has proper Prefaces (GIRM 365(d)).
- **Concluding Rites:** Optional Solemn Blessing n. 2 (*In Nativitate Domini*, `postconciliar:2002:solemn-blessings:2`, artifact p. 371; GIRM 90); exact text withheld offline.

---

## 3. Open Offline Collation Boundaries

1. Printed 2008 *reimpressio emendata* altar-book pages and ICEL 2011 U.S. Missal pages are not held in Git; full 2002-to-2008 correspondence and all ICEL English wording remain withheld/unverified offline.
2. The 12 withheld modern Latin oration/antiphon bodies listed above must never be reconstructed from memory or imported from the 1962 Missal.
3. USCCB Daily Readings HTML pages for 24–25 December 2026 are not cached in `src/sources/works/united-states-conference-of-catholic-bishops/daily-readings/`; occurrence and Lectionary numbers 13–16 are verified from `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` and `src/sources/calendars/postconciliar/propers.yaml`.
4. GIRM 66, 305, 313, 346 (vestment color), and exact Nativity Preface / Solemn Blessing texts remain unextracted offline.
