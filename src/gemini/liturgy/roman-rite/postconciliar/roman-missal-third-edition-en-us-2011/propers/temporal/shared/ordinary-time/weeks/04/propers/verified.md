# Verified Missal Formulary Owner — Fourth Sunday in Ordinary Time (`PC-S30`, Week IV)

- **Shared formula identifier:** `weeks/04` (`PC-S30`, calendar key `ot-4`, temporal registry `pc-s30`; computable Ordinary Time owner `30 - 26 = 04` per `guidance/liturgy/postconciliar-propers-registry.md`)
- **Rite and edition family:** Roman Rite, postconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; U.S. English third typical edition, 2011, with the February 2021 USCCB Collect conclusion emendation)
- **Heading:** *Dominica IV per annum* / Fourth Sunday in Ordinary Time
- **Liturgical rank:** Sunday in Ordinary Time — Table of Liturgical Days, Part II, place 6 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 4, 43–44, 59). Displaced only by Solemnities and Feasts of the Lord (Part I, places 1–4; Part II, place 5); outranks obligatory and optional memorials on the General and Proper Calendars (including St. John Bosco, Priest, 31 January).
- **Liturgical color:** Green (Ordinary Time Sundays; note offline boundary: GIRM 346 is not extracted verbatim in `src/sources/`).
- **Cycle sharing:** Single proper Missal formulary shared across Sunday Lectionary Years A, B, and C (`PC-S30-A`, `PC-S30-B`, `PC-S30-C`) and available for weekdays of Week IV per Ordinary Time rubrics. Cycle-specific readings (`OLM` nn. 70–72), dated calendar occurrences, and daily-readings checks belong exclusively to the consuming dated leaves (`propers/temporal/pc-s30-fourth-sunday-in-ordinary-time-year-{a,b,c}`).
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-12-28 (offline collation bounds established strictly against tracked witnesses in `src/sources/`).

---

## 1. Controlling Editions, Witnesses, and Verification Bounds

| Control Role | Registered Source ID | Exact Locator / SHA-256 | Verified Scope and Bounds |
| :--- | :--- | :--- | :--- |
| Target Latin edition (catalog lead) | `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | *Missale Romanum*, *editio typica tertia, reimpressio emendata* (2008) | Target typical edition; printed 2008 altar-book pages are not held in Git. |
| Secondary Latin Missal (2002) & Biblia Clerus leads | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944` (artifact pp. 268, 271); `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.bibliaclerus-gli-bdb12305` (`DOMINICA IV " PER ANNUM "`) | `postconciliar-missal-witness-links-v1.toml` (`ot-4`); `propers.yaml` (`ot-4`) | Confirms structural layout, Ordinary Time rubric 6 (p. 268), and two Communion Antiphon alternatives separated by *Vel* (p. 271). Secondary digital reproduction of 2002; correspondence with 2008 reprint unverified. |
| Collated public-domain Latin witness: Entrance Antiphon | `passage.triptych.postconciliar-latin-proper-editorial-projection.2026-11-24-historical-antiphons.saluos-nos-fac-domine-deus-8a23ea68-la` (Clementine Vulgate `Ps 105:47`, tracked verse TSV 1823) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-4`, `Entrance Antiphon`, `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`); verification `historical-antiphon-ot-4-main-entrance-antiphon-1` (secondary-2002 p. 271) | Complete public-domain Vulgate Latin compared word for word with 2002 digital Missal; 2008 reprint unverified. |
| Withheld Latin orations: Collect & Prayer over the Offerings | `edition.catholic-church.missale-romanum.vatican-typica-tertia-2002` (`body_status = "removed"`, `text_status: unavailable / rights-withheld`) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-4`, Collect & Prayer over the Offerings); `propers.yaml` (`ot-4`) | Both Latin prayer bodies are withheld under `rights-withheld` (`body_status = "removed"`). Only the incipits *Concede nobis, Domine Deus noster* and *Altaribus tuis* are recorded; neither Latin body nor ICEL English may be reproduced or reconstructed. |
| Collated public-domain Latin witnesses: Communion Antiphons (Options 1 & 2) | Option 1: `passage.catholic-church.missale-romanum.1889-tournai-desclee-leo-xiii-recognitum.old-antiphons-20261224-illumina-faciem-tuam-super-servum` (Desclée 1889 printed p. 74* / PDF p. 810, Mass for the sick, Communion); Option 2: `passage.triptych.postconciliar-latin-proper-editorial-projection.2026-11-24-historical-antiphons.beati-pauperes-spiritu-quoniam-ipsorum-89b1cfb4-la` (Clementine Vulgate `Mt 5:3–4`, TSV 94–95) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-4`, `Communion Antiphon`, occurrences 1 & 2, both `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`); `postconciliar-seasonal-collation-v1.toml` (ICEL Antiphonary p. 76 / printed p. 68 cue `Psalm 30:17-18` -> Hebrew `Psalm 31:17-18`) | Both *Vel* Communion Antiphons are independently collated word for word against 2002 digital Missal p. 271; 2008 reprint correspondence unverified. |
| Collated public-domain Latin witness: Prayer after Communion | `passage.catholic-church.missale-romanum.pustet-ratisbon-1862.gap-campaign-20261114-ordinary-christological-ot-4-main-prayer-after-communion` (Pustet 1862 printed p. 280 / artifact p. 366, *Sabbato in Albis*, Postcommunio); short conclusion Pustet 1862 p. 180 (`lent4-short-conclusion-20261112`) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-4`, `Prayer after Communion`, `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`); comparison `gap-campaign-20261114-ordinary-christological-ot-4-main-prayer-after-communion-comparison` (secondary-2002 p. 271) | Word-identical complete public-domain Latin body; target short conclusion `Per Christum.` separately witnessed in Pustet 1862 p. 180. |
| U.S. English Missal & ICEL Antiphonary leads | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` (artifact p. 76, printed p. 68) | Restricted metadata lead in `postconciliar-missal-witness-links-v1.toml` (`ot-4`) | Payloads restricted. No ICEL 2010/2011 English liturgical wording is reproduced, reconstructed, or closely paraphrased. |
| Rubrical & Lectionary controls | Verified IGMR nn. 51, 53, 54, 64, 68, 77, 89, 365; U.S. GIRM nn. 48, 51, 53, 61–64, 68, 74, 79, 87, 90, 364, 365(a)–(d); NUALC nn. 4, 43–44, 59; `Ordo lectionum Missae` (1981), `internet-archive-scan-pdf-ed4bc14e` artifact pp. 101–102, printed pp. 47–48, nn. 70–72 | Tracked passages in `src/sources/` and `src/sources/calendars/postconciliar/propers.yaml` (`ot-4`) | Confirms Gloria (IGMR 53), Creed (IGMR 68), Prefaces of Sundays in Ordinary Time I–VIII (`postconciliar:preface:ordinary-time-sundays-1` through `8`), EP I–IV, and two optional Communion Antiphons under Ordinary Time rubric 6. |

---

## 2. Missal-Owned Formulary Elements, Incipits, Boundaries, and Rights Dispositions

- **Entrance Antiphon — collated public-domain Latin witness *Salvos nos fac, Domine Deus noster* (`Ps 106 [Vg. 105]:47`, Clementine Vulgate TSV 1823):**
  `Salvos nos fac, Domine Deus noster, et congrega nos de nationibus: ut confiteamur nomini sancto tuo, et gloriemur in laude tua.`
  *(Public-domain Vulgate Latin compared word for word with 2002 digital Missal p. 271; ICEL 2010 English withheld. Study English uses Douay–Rheims Challoner Ps. 105:47 with non-proclaimed notice.)*
- **Penitential Act / Sprinkling:** Open choice on Sunday (Forms A/B/C or Sunday Blessing and Sprinkling of Water, GIRM 51).
- **Gloria:** Required (Sunday outside Advent and Lent; IGMR 53 / GIRM 53).
- **Collect — Latin body withheld (`body_status = "removed"`, `rights-withheld`); incipit only:**
  *Concede nobis, Domine Deus noster*
  *(Long conclusion governed by IGMR 54; Feb. 2021 USCCB English conclusion emendation applies; neither the modern Latin body nor ICEL English may be reproduced or reconstructed.)*
- **Creed:** Required (Sunday; IGMR 68 / GIRM 68). **Sequence:** Not applicable (GIRM 64).
- **Prayer over the Offerings — Latin body withheld (`body_status = "removed"`, `rights-withheld`); incipit only:**
  *Altaribus tuis*
  *(Short conclusion governed by IGMR 77; neither the modern Latin body nor ICEL English may be reproduced or reconstructed.)*
- **Preface & Eucharistic Prayer:** One of the eight **Prefaces of the Sundays in Ordinary Time** (I–VIII, `postconciliar:preface:ordinary-time-sundays-1..8`; exact 2008 Latin and ICEL English withheld offline), with open choice among Eucharistic Prayers I, II, III, or IV (EP IV retains its own invariant Preface, GIRM 365(d)).
- **Communion Antiphon (two alternatives separated by *Vel*, Ordinary Time rubric 6; BOTH collated public-domain Latin witnesses against 2002 digital Missal p. 271; ICEL 2010 English withheld):**
  - *Option 1 (`psalm-31-17-18`, Desclée 1889 p. 74* / PDF p. 810):*
    `Illumina faciem tuam super servum tuum, et salvum me fac in tua misericordia. Domine, non confundar, quoniam invocavi te.`
  - *Option 2 (`matthew-5-3-4`, Clementine Vulgate `Mt 5:3–4`, TSV 94–95):*
    `Beati pauperes spiritu: quoniam ipsorum est regnum cælorum. Beati mites: quoniam ipsi possidebunt terram.`
  *(Per Ordinary Time rubric 6, either may be chosen, preferring the one that accords with the Gospel of the Mass. Study English uses Douay–Rheims Challoner with non-proclaimed notice.)*
- **Prayer after Communion — collated public-domain Latin witness *Redemptionis nostrae munere vegetati* (Pustet 1862 p. 280 / artifact p. 366; conclusion p. 180):**
  `Redemptionis nostrae munere vegetati, quaesumus, Domine, ut hoc perpetuae salutis auxilio fides semper vera proficiat. Per Christum.`
  *(Short conclusion governed by IGMR 89; ICEL English withheld — describe plainly in original prose.)*
- **Concluding Rites:** Ordinary blessing or optional Solemn Blessing / Prayer over the People for Ordinary Time (GIRM 90).

---

## 3. Open Offline Collation Boundaries

1. Printed 2008 *reimpressio emendata* and 2011 U.S. Missal pages are not held in Git; all ICEL English wording remains withheld offline, and public-domain Latin witnesses establish the 2002 comparison without independently authenticating the 2008 reprint.
2. Both the **Collect** (*Concede nobis, Domine Deus noster*) and the **Prayer over the Offerings** (*Altaribus tuis*) carry `body_status = "removed"` (`rights-withheld`) in `postconciliar-proper-latin-provenance-v1.toml` and `propers.yaml`; only their incipits are held.
3. Exact wording of Prefaces of Sundays in Ordinary Time I–VIII and GIRM 66, 305, 313, 346 remain unextracted offline.
