# Verified Missal Formulary Owner — Fifth Sunday in Ordinary Time (`PC-S31`, Week V)

- **Shared formula identifier:** `weeks/05` (`PC-S31`, calendar key `ot-5`, temporal registry `pc-s31`; computable Ordinary Time owner `31 - 26 = 05` per `guidance/liturgy/postconciliar-propers-registry.md`)
- **Rite and edition family:** Roman Rite, postconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; U.S. English third typical edition, 2011, with the February 2021 USCCB Collect conclusion emendation)
- **Heading:** *Dominica V per annum* / Fifth Sunday in Ordinary Time
- **Liturgical rank:** Sunday in Ordinary Time — Table of Liturgical Days, Part II, place 6 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 4, 43–44, 59). Displaced only by Solemnities and Feasts of the Lord (Part I, places 1–4; Part II, place 5); outranks obligatory and optional memorials on the General and Proper Calendars (no General or U.S. Proper Memorial falls on 7 February).
- **Liturgical color:** Green (Ordinary Time Sundays; note offline boundary: GIRM 346 is not extracted verbatim in `src/sources/`).
- **Cycle sharing:** Single proper Missal formulary shared across Sunday Lectionary Years A, B, and C (`PC-S31-A`, `PC-S31-B`, `PC-S31-C`) and available for weekdays of Week V per Ordinary Time rubrics. Cycle-specific readings (`OLM` nn. 73–75), dated calendar occurrences, and daily-readings checks belong exclusively to the consuming dated leaves (`propers/temporal/pc-s31-fifth-sunday-in-ordinary-time-year-{a,b,c}`).
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-12-28 (offline collation bounds established strictly against tracked witnesses in `src/sources/`).

---

## 1. Controlling Editions, Witnesses, and Verification Bounds

| Control Role | Registered Source ID | Exact Locator / SHA-256 | Verified Scope and Bounds |
| :--- | :--- | :--- | :--- |
| Target Latin edition (catalog lead) | `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | *Missale Romanum*, *editio typica tertia, reimpressio emendata* (2008) | Target typical edition; printed 2008 altar-book pages are not held in Git. |
| Secondary Latin Missal (2002) & Biblia Clerus leads | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944` (artifact pp. 268, 271–272); `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.bibliaclerus-gli-bdb12305` (`DOMINICA V " PER ANNUM "`) | `postconciliar-missal-witness-links-v1.toml` (`ot-5`); `propers.yaml` (`ot-5`) | Confirms structural layout, Ordinary Time rubric 6 (p. 268), and two Communion Antiphon alternatives separated by *Vel* (pp. 271–272). Secondary digital reproduction of 2002; correspondence with 2008 reprint unverified. |
| Collated public-domain Latin witness: Collect | `passage.catholic-church.missale-romanum.pustet-ratisbon-1862.gap-campaign-20261114-ordinary-christological-ot-5-main-collect` (Pustet 1862 printed p. 42 / artifact p. 128, *Dominica V post Epiphaniam*, Oratio) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-5`, `Collect`, `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`); comparison `gap-campaign-20261114-ordinary-christological-ot-5-main-collect-comparison` (secondary-2002 p. 272) | Word-identical complete public-domain Latin body and conclusion (`Per Dominum.`). |
| Source-based Latin study reconstruction: Prayer over the Offerings | `passage.triptych.ordinarytime-offerings-historical-adaptations.2026-11-12.ot-5-complete-la`; donor `passage.catholic-church.sacramentarium-gelasianum-vetus.wilson-1894.ordinarytime-ot-5-whole-text-20261112` (Wilson 1894 *Sacramentarium Gelasianum Vetus* printed p. 37 / AP130, *Feria vii Hebdom. tertia / Secreta*); short ending/response Lasance 1945 p. 217 (`english-completion-20261029-postconciliar-opening2-lasance-conclusion217-d85c36fb`) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-5`, `Prayer over the Offerings`, `relationship = "source-based-latin-study-reconstruction"`, `publication_status = "permitted"`, `publication_basis = "qualified-nonoriginal-adaptation"`) | Individually reviewed finite study reconstruction from one complete Gelasian prayer plus separately witnessed short conclusion/response. Explicitly non-official; 2002 printed and 2008 correspondence unestablished. |
| Collated public-domain Latin witnesses: Communion Antiphons (Options 1 & 2) | Option 1: `passage.catholic-church.missale-romanum.1889-tournai-desclee-leo-xiii-recognitum.old-antiphons-20261224-confiteantur-domino-misericordiae-ejus-et` (Desclée 1889 printed p. 173* / PDF p. 909, 19 July, St. Vincent de Paul, Communion); Option 2: `passage.triptych.postconciliar-latin-proper-editorial-projection.2026-11-24-historical-antiphons.beati-qui-lugent-quoniam-ipsi-33622c99-la` (Clementine Vulgate `Mt 5:5–6`, TSV 96–97) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-5`, `Communion Antiphon`, occurrences 1 & 2, both `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`) | Both *Vel* Communion Antiphons are independently collated word for word against 2002 digital Missal p. 272; 2008 reprint correspondence unverified. |
| Withheld Latin oration: Prayer after Communion | `edition.catholic-church.missale-romanum.vatican-typica-tertia-2002` (`body_status = "removed"`, `text_status: unavailable / rights-withheld`) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-5`, Prayer after Communion); `propers.yaml` (`ot-5`) | Latin body withheld under `rights-withheld` (`body_status = "removed"`). Only the incipit *Deus, qui nos de uno pane* is recorded; neither the modern Latin body nor ICEL English may be reproduced or reconstructed. |
| U.S. English Missal & ICEL Antiphonary leads | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` (artifact p. 77, printed p. 69) | Restricted metadata lead in `postconciliar-missal-witness-links-v1.toml` (`ot-5`); `postconciliar-seasonal-collation-v1.toml` (cue `Psalm 94:6-7` -> Hebrew `Psalm 95:6-7`) | Payloads restricted. No ICEL 2010/2011 English liturgical wording is reproduced, reconstructed, or closely paraphrased. |
| Rubrical & Lectionary controls | Verified IGMR nn. 51, 53, 54, 64, 68, 77, 89, 365; U.S. GIRM nn. 48, 51, 53, 61–64, 68, 74, 79, 87, 90, 364, 365(a)–(d); NUALC nn. 4, 43–44, 59; `Ordo lectionum Missae` (1981), `internet-archive-scan-pdf-ed4bc14e` artifact p. 103, printed p. 49, nn. 73–75 | Tracked passages in `src/sources/` and `src/sources/calendars/postconciliar/propers.yaml` (`ot-5`) | Confirms Gloria (IGMR 53), Creed (IGMR 68), Prefaces of Sundays in Ordinary Time I–VIII (`postconciliar:preface:ordinary-time-sundays-1` through `8`), EP I–IV, and two optional Communion Antiphons under Ordinary Time rubric 6. |

---

## 2. Missal-Owned Formulary Elements, Incipits, Boundaries, and Rights Dispositions

- **Entrance Antiphon — uncollated lead *Venite, adoremus Deum* (`Ps 95 [Vg. 94]:6–7`):**
  *(Exact 2002/2008 Missal Latin wording and ICEL 2010 English withheld / uncollated in `propers.yaml`; study English uses Douay–Rheims Challoner Ps. 94:6–7 with non-proclaimed notice.)*
- **Penitential Act / Sprinkling:** Open choice on Sunday (Forms A/B/C or Sunday Blessing and Sprinkling of Water, GIRM 51).
- **Gloria:** Required (Sunday outside Advent and Lent; IGMR 53 / GIRM 53).
- **Collect — collated public-domain Latin witness *Familiam tuam, quaesumus, Domine* (Pustet 1862 p. 42 / artifact p. 128):**
  `Familiam tuam, quaesumus, Domine, continua pietate custodi, ut, quae in sola spe gratiae caelestis innititur, tua semper protectione muniatur. Per Dominum.`
  *(Long conclusion governed by IGMR 54; Feb. 2021 USCCB English conclusion emendation applies; ICEL English withheld — describe plainly in original prose without echoing ICEL.)*
- **Creed:** Required (Sunday; IGMR 68 / GIRM 68). **Sequence:** Not applicable (GIRM 64).
- **Prayer over the Offerings — source-based Latin study reconstruction *Domine Deus noster, qui has potius creaturas* (`ot-5-complete-la`, Gelasian Sacramentary Wilson 1894 p. 37 / AP130; ending Lasance 1945 p. 217):**
  `Domine Deus noster, qui has potius creaturas ad fragilitatis nostrae subsidium condidisti, tribue, quaesumus, ut etiam aeternitatis nobis fiant sacramentum. Per Christum Dominum nostrum. R. Amen.`
  *(Short conclusion governed by IGMR 77; study reconstruction only — NOT an official Missal text and supplies no authority for liturgical use; ICEL English withheld — describe plainly in original prose.)*
- **Preface & Eucharistic Prayer:** One of the eight **Prefaces of the Sundays in Ordinary Time** (I–VIII, `postconciliar:preface:ordinary-time-sundays-1..8`; exact 2008 Latin and ICEL English withheld offline), with open choice among Eucharistic Prayers I, II, III, or IV (EP IV retains its own invariant Preface, GIRM 365(d)).
- **Communion Antiphon (two alternatives separated by *Vel*, Ordinary Time rubric 6; BOTH collated public-domain Latin witnesses against 2002 digital Missal p. 272; ICEL 2010 English withheld):**
  - *Option 1 (`psalm-107-8-9`, Desclée 1889 p. 173* / PDF p. 909):*
    `Confiteantur Domino misericordiae eius, et mirabilia eius filiis hominum, quia satiavit animam inanem, et animam esurientem satiavit bonis.`
  - *Option 2 (`matthew-5-5-6`, Clementine Vulgate `Mt 5:5–6`, TSV 96–97):*
    `Beati qui lugent: quoniam ipsi consolabuntur. Beati qui esuriunt et sitiunt justitiam: quoniam ipsi saturabuntur.`
  *(Per Ordinary Time rubric 6, either may be chosen, preferring the one that accords with the Gospel of the Mass. Study English uses Douay–Rheims Challoner with non-proclaimed notice.)*
- **Prayer after Communion — Latin body withheld (`body_status = "removed"`, `rights-withheld`); incipit only:**
  *Deus, qui nos de uno pane*
  *(Short conclusion governed by IGMR 89; neither the modern Latin body nor ICEL English may be reproduced or reconstructed.)*
- **Concluding Rites:** Ordinary blessing or optional Solemn Blessing / Prayer over the People for Ordinary Time (GIRM 90).

---

## 3. Open Offline Collation Boundaries

1. Printed 2008 *reimpressio emendata* and 2011 U.S. Missal pages are not held in Git; all ICEL English wording remains withheld offline, and public-domain Latin witnesses establish the 2002 comparison without independently authenticating the 2008 reprint.
2. The Entrance Antiphon (*Venite, adoremus Deum*) remains uncollated against the Missal; the Prayer after Communion (*Deus, qui nos de uno pane*) carries `body_status = "removed"` (`rights-withheld`), holding its incipit only.
3. The Prayer over the Offerings Latin carrier is a qualified source-based study reconstruction from Wilson 1894 (`ot-5-complete-la`), not an authenticated transcription of the 2002/2008 Missal.
4. Exact wording of Prefaces of Sundays in Ordinary Time I–VIII and GIRM 66, 305, 313, 346 remain unextracted offline.
