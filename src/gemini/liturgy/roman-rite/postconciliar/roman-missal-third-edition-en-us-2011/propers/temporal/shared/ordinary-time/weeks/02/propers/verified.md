# Verified Missal Formulary Owner — Second Sunday in Ordinary Time (`PC-S28`, Week II)

- **Shared formula identifier:** `weeks/02` (`PC-S28`, calendar key `ot-2`, temporal registry `pc-s28`; computable Ordinary Time owner `28 - 26 = 02` per `guidance/liturgy/postconciliar-propers-registry.md`)
- **Rite and edition family:** Roman Rite, postconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; U.S. English third typical edition, 2011, with the February 2021 USCCB Collect conclusion emendation)
- **Heading:** *Dominica II per annum* / Second Sunday in Ordinary Time
- **Liturgical rank:** Sunday in Ordinary Time — Table of Liturgical Days, Part II, place 6 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 4, 43–44, 59). Displaced only by Solemnities and Feasts of the Lord (Part I, places 1–4; Part II, place 5); outranks obligatory and optional memorials on the General and Proper Calendars (including St. Anthony, Abbot, 17 January).
- **Liturgical color:** Green (Ordinary Time Sundays; note offline boundary: GIRM 346 is not extracted verbatim in `src/sources/`).
- **Cycle sharing:** Single proper Missal formulary shared across Sunday Lectionary Years A, B, and C (`PC-S28-A`, `PC-S28-B`, `PC-S28-C`) and available for weekdays of Week II per Ordinary Time rubrics. Cycle-specific readings (`OLM` nn. 64–66), dated calendar occurrences, and daily-readings checks belong exclusively to the consuming dated leaves (`propers/temporal/pc-s28-second-sunday-in-ordinary-time-year-{a,b,c}`).
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-12-28 (offline collation bounds established strictly against tracked witnesses in `src/sources/`).

---

## 1. Controlling Editions, Witnesses, and Verification Bounds

| Control Role | Registered Source ID | Exact Locator / SHA-256 | Verified Scope and Bounds |
| :--- | :--- | :--- | :--- |
| Target Latin edition (catalog lead) | `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | *Missale Romanum*, *editio typica tertia, reimpressio emendata* (2008) | Target typical edition; printed 2008 altar-book pages are not held in Git. |
| Secondary Latin Missal (2002) & Biblia Clerus leads | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944` (artifact pp. 268–270); `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.bibliaclerus-gli-bdb12305` (`DOMINICA II " PER ANNUM "`) | `postconciliar-missal-witness-links-v1.toml` (`ot-2`); `propers.yaml` (`ot-2`) | Confirms structural layout, Ordinary Time rubric 6 (p. 268), and two Communion Antiphon alternatives separated by *Vel* (pp. 269–270). Secondary digital reproduction of 2002; correspondence with 2008 reprint is not independently authenticated from printed 2008 scans. |
| Collated public-domain Latin witness: Entrance Antiphon | `Missale Romanum` (Tournai: Desclée, 1889), printed p. 52 (Second Sunday after Epiphany, Introit) | `src/sources/calendars/postconciliar/propers.yaml` (`ot-2`, Entrance Antiphon); `postconciliar-seasonal-collation-v1.toml` (`ot-2`, ICEL Antiphonary artifact p. 75 / printed p. 67 cue `Psalm 65:4` converted to Hebrew `Psalm 66:4`) | Compared word for word with the 2002 digital Missal (artifact p. 269); 2008 reprint correspondence unverified. |
| Collated public-domain Latin witness: Collect | `passage.catholic-church.missale-romanum.pustet-ratisbon-1862.gap-campaign-20261114-held-v5-ot-2-main-collect` (Pustet 1862 printed p. 37 / artifact p. 123, *Dominica II post Epiphaniam*, Oratio) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-2`, `Collect`, `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`); comparison `gap-campaign-20261114-held-v5-ot-2-main-collect-comparison` (secondary-2002 p. 269) | Word-identical complete public-domain Latin body and conclusion (`Per Dominum.`). |
| Collated public-domain Latin witness: Prayer over the Offerings | `passage.catholic-church.missale-romanum.pustet-ratisbon-1862.gap-campaign-20261114-ordinary-christological-ot-2-main-prayer-over-the-offerings` (Pustet 1862 printed p. 331 / artifact p. 417, *Secreta* of *Dominica IX post Pentecosten*); short conclusion `passage.catholic-church.missale-romanum.pustet-ratisbon-1862.lent4-short-conclusion-20261112` (p. 180) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-2`, `Prayer over the Offerings`, `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`); comparison `gap-campaign-20261114-ordinary-christological-ot-2-main-prayer-over-the-offerings-comparison` (secondary-2002 p. 269) | Word-identical complete public-domain Latin body (historically the Secret of the 9th Sunday after Pentecost); target short conclusion `Per Christum.` separately witnessed in Pustet 1862 p. 180. |
| Collated public-domain Latin witness: Prayer after Communion | `passage.catholic-church.sacramentarium-veronense.feltoe-1896.gap-campaign-20261114-ordinary-christological-ot-2-main-prayer-after-communion` (Feltoe 1896, *Sacramentarium Leonianum [Veronense]*, printed p. 134 / artifact p. 158, *Mense Septembri, XIIII. Item alia*, 4th prayer); short conclusion Pustet 1862 p. 180 | `postconciliar-proper-latin-provenance-v1.toml` (`ot-2`, `Prayer after Communion`, `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`); comparison `gap-campaign-20261114-ordinary-christological-ot-2-main-prayer-after-communion-comparison` (secondary-2002 p. 270) | Word-identical complete public-domain Latin body (expanding Verona manuscript abbreviations `Spm`, `Dne`); target short conclusion `Per Christum.` separately witnessed in Pustet 1862 p. 180. |
| U.S. English Missal & ICEL Antiphonary leads | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` (artifact p. 75, printed p. 67) | Restricted metadata lead in `postconciliar-missal-witness-links-v1.toml` | Payloads restricted. No ICEL 2010/2011 English liturgical wording is reproduced, reconstructed, or closely paraphrased. |
| Rubrical & Lectionary controls | Verified IGMR nn. 51, 53, 54, 64, 68, 77, 89, 365; U.S. GIRM nn. 48, 51, 53, 61–64, 68, 74, 79, 87, 90, 364, 365(a)–(d); NUALC nn. 4, 43–44, 59; `Ordo lectionum Missae` (1981), `internet-archive-scan-pdf-ed4bc14e` artifact p. 99, printed p. 45, nn. 64–66 | Tracked passages in `src/sources/` and `src/sources/calendars/postconciliar/propers.yaml` (`ot-2`) | Confirms Gloria (Sunday outside Advent/Lent, IGMR 53), Creed (Sunday, IGMR 68), Prefaces of Sundays in Ordinary Time I–VIII (`postconciliar:preface:ordinary-time-sundays-1` through `8`, EP I–IV all permitted when choosing among Sunday Ordinary Time prefaces or EP IV's own preface per GIRM 365(d)), and two optional Communion Antiphons under Ordinary Time rubric 6. |

---

## 2. Missal-Owned Formulary Elements, Incipits, Boundaries, and Rights Dispositions

- **Entrance Antiphon — collated public-domain Latin witness *Omnis terra adoret te* (`Ps 66 [Vg. 65]:4`):**
  `Omnis terra adoret te, Deus, et psallat tibi; psalmum dicat nomini tuo, Altissime.`
  *(Public-domain Latin from Desclée 1889 p. 52 compared word-for-word with 2002 digital Missal p. 269; ICEL 2010 English withheld. Study English uses Douay–Rheims Challoner Ps. 65:4 with non-proclaimed notice.)*
- **Penitential Act / Sprinkling:** Open choice on Sunday (Forms A/B/C or Sunday Blessing and Sprinkling of Water, GIRM 51).
- **Gloria:** Required (Sunday outside Advent and Lent; IGMR 53 / GIRM 53).
- **Collect — collated public-domain Latin witness *Omnipotens sempiterne Deus, qui caelestia* (Pustet 1862 p. 37 / artifact p. 123):**
  `Omnipotens sempiterne Deus, qui caelestia simul et terrena moderaris, supplicationes populi tui clementer exaudi, et pacem tuam nostris concede temporibus. Per Dominum.`
  *(Long conclusion governed by IGMR 54; Feb. 2021 USCCB English conclusion emendation applies; ICEL English withheld — describe plainly in original prose without echoing ICEL.)*
- **Creed:** Required (Sunday; IGMR 68 / GIRM 68). **Sequence:** Not applicable (GIRM 64).
- **Prayer over the Offerings — collated public-domain Latin witness *Concede nobis, quaesumus* (Pustet 1862 p. 331 / artifact p. 417; conclusion p. 180):**
  `Concede nobis, quaesumus, Domine, haec digne frequentare mysteria, quia, quoties huius hostiae commemoratio celebratur, opus nostrae redemptionis exercetur. Per Christum.`
  *(Short conclusion governed by IGMR 77; ICEL English withheld — describe plainly in original prose.)*
- **Preface & Eucharistic Prayer:** One of the eight **Prefaces of the Sundays in Ordinary Time** (I–VIII, `postconciliar:preface:ordinary-time-sundays-1..8`; exact 2008 Latin and ICEL English withheld offline), with open choice among Eucharistic Prayers I, II, III, or IV (EP IV retains its own invariant Preface, GIRM 365(d)).
- **Communion Antiphon (two alternatives separated by *Vel*, Ordinary Time rubric 6; exact 2002/2008 Latin wording and ICEL 2010 English uncollated / withheld):**
  - *Option 1 (`psalm-23-5`):* incipit *Parasti in conspectu meo mensam* (`Ps 23 [Vg. 22]:5`).
  - *Option 2 (`1-john-4-16`):* incipit *Nos cognovimus et credidimus* (`1 Jn 4:16`).
  *(Per Ordinary Time rubric 6, either may be chosen, preferring the one that accords with the Gospel of the Mass. Both antiphon wordings remain uncollated in `propers.yaml`; study English uses Douay–Rheims Challoner with non-proclaimed notice.)*
- **Prayer after Communion — collated public-domain Latin witness *Spiritum nobis* (Verona/Leonian Sacramentary, Feltoe 1896 p. 134 / artifact p. 158; conclusion Pustet 1862 p. 180):**
  `Spiritum nobis, Domine, tuae caritatis infunde, ut, quos uno caelesti pane satiasti, una facias pietate concordes. Per Christum.`
  *(Short conclusion governed by IGMR 89; ICEL English withheld — describe plainly in original prose.)*
- **Concluding Rites:** Ordinary blessing or optional Solemn Blessing / Prayer over the People for Ordinary Time (GIRM 90).

---

## 3. Open Offline Collation Boundaries

1. Printed 2008 *reimpressio emendata* and 2011 U.S. Missal pages are not held in Git; all ICEL English wording remains withheld offline, and public-domain Latin witnesses establish the 2002 comparison without independently authenticating the 2008 reprint.
2. Both Communion Antiphon wordings (*Parasti in conspectu meo mensam* and *Nos cognovimus et credidimus*) remain uncollated against the Missal beyond structural confirmation of the two *Vel* alternatives on secondary-2002 pp. 269–270.
3. Exact wording of Prefaces of Sundays in Ordinary Time I–VIII and GIRM 66, 305, 313, 346 remain unextracted offline.
