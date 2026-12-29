# Verified Missal Formulary Owner — Third Sunday in Ordinary Time (`PC-S29`, Week III)

- **Shared formula identifier:** `weeks/03` (`PC-S29`, calendar key `ot-3`, temporal registry `pc-s29`; computable Ordinary Time owner `29 - 26 = 03` per `guidance/liturgy/postconciliar-propers-registry.md`)
- **Rite and edition family:** Roman Rite, postconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; U.S. English third typical edition, 2011, with the February 2021 USCCB Collect conclusion emendation)
- **Heading:** *Dominica III per annum* / Third Sunday in Ordinary Time
- **Liturgical rank:** Sunday in Ordinary Time — Table of Liturgical Days, Part II, place 6 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 4, 43–44, 59). Displaced only by Solemnities and Feasts of the Lord (Part I, places 1–4; Part II, place 5); outranks obligatory and optional memorials on the General and Proper Calendars (including St. Francis de Sales, Bishop and Doctor of the Church, 24 January).
- **Liturgical color:** Green (Ordinary Time Sundays; note offline boundary: GIRM 346 is not extracted verbatim in `src/sources/`).
- **Cycle sharing:** Single proper Missal formulary shared across Sunday Lectionary Years A, B, and C (`PC-S29-A`, `PC-S29-B`, `PC-S29-C`) and available for weekdays of Week III per Ordinary Time rubrics. Cycle-specific readings (`OLM` nn. 67–69), dated calendar occurrences, and daily-readings checks belong exclusively to the consuming dated leaves (`propers/temporal/pc-s29-third-sunday-in-ordinary-time-year-{a,b,c}`).
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-12-28 (offline collation bounds established strictly against tracked witnesses in `src/sources/`).

---

## 1. Controlling Editions, Witnesses, and Verification Bounds

| Control Role | Registered Source ID | Exact Locator / SHA-256 | Verified Scope and Bounds |
| :--- | :--- | :--- | :--- |
| Target Latin edition (catalog lead) | `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | *Missale Romanum*, *editio typica tertia, reimpressio emendata* (2008) | Target typical edition; printed 2008 altar-book pages are not held in Git. |
| Secondary Latin Missal (2002) & Biblia Clerus leads | `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944` (artifact pp. 268, 270–271); `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.bibliaclerus-gli-bdb12305` (`DOMINICA III " PER ANNUM "`) | `postconciliar-missal-witness-links-v1.toml` (`ot-3`); `propers.yaml` (`ot-3`) | Confirms structural layout, Ordinary Time rubric 6 (p. 268), and two Communion Antiphon alternatives separated by *Vel* (p. 270). Secondary digital reproduction of 2002; correspondence with 2008 reprint is not independently authenticated from printed 2008 scans. |
| Collated public-domain Latin witness: Collect | `passage.catholic-church.missale-romanum.pustet-ratisbon-1862.gap-campaign-20261114-held-v5-ot-3-main-collect` (Pustet 1862 printed p. 27 / artifact p. 113, *Dominica infra Octavam Nativitatis Domini*, Oratio); conclusion cue Pustet 1862 p. 55 / AP141 (`gap-campaign-20261114-lent-holyweek-conclusion-per-dominum-cue-p55`) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-3`, `Collect`, `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`); comparison `gap-campaign-20261114-held-v5-ot-3-main-collect-comparison` (secondary-2002 p. 270) | Word-identical complete public-domain Latin body; target long conclusion cue `Per Dominum.` separately witnessed in Pustet 1862 p. 55 (witness prints `Qui tecum vivit.`). |
| Source-based Latin study reconstruction: Prayer over the Offerings | `passage.triptych.ordinarytime-offerings-historical-adaptations.2026-11-12.ot-3-complete-la`; donor `passage.catholic-church.sacramentarium-veronense.feltoe-1896.ordinarytime-ot-3-whole-text-20261112` (Feltoe 1896 printed p. 68 / AP92, *XX. Item alia*, 3rd prayer); short ending/response Lasance 1945 p. 217 (`english-completion-20261029-postconciliar-opening2-lasance-conclusion217-d85c36fb`) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-3`, `Prayer over the Offerings`, `relationship = "source-based-latin-study-reconstruction"`, `publication_status = "permitted"`, `publication_basis = "qualified-nonoriginal-adaptation"`) | Individually reviewed finite study reconstruction from one complete Verona prayer (`Hostias oblatas => Munera nostra`, `quas => quae`, `efficias salutares => salutaria fore concede`) plus separately witnessed short conclusion/response. Explicitly non-official; 2002 printed and 2008 correspondence unestablished. |
| Collated public-domain Latin witness: Prayer after Communion | `passage.catholic-church.missale-romanum.pustet-ratisbon-1862.gap-campaign-20261114-ordinary-christological-ot-3-main-prayer-after-communion` (Pustet 1862 printed p. 284 / artifact p. 370, *Dominica II post Pascha*, Postcommunio); short conclusion Pustet 1862 p. 180 (`lent4-short-conclusion-20261112`) | `postconciliar-proper-latin-provenance-v1.toml` (`ot-3`, `Prayer after Communion`, `provenance_status = "collated"`, `publication_status = "permitted"`, `publication_basis = "public-domain"`); comparison `gap-campaign-20261114-ordinary-christological-ot-3-main-prayer-after-communion-comparison` (secondary-2002 pp. 270–271) | Word-identical complete public-domain Latin body; target short conclusion `Per Christum.` separately witnessed in Pustet 1862 p. 180. |
| U.S. English Missal & ICEL Antiphonary leads | `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf` (artifact p. 76, printed p. 68) | Restricted metadata lead in `postconciliar-missal-witness-links-v1.toml` (`ot-3`); `postconciliar-seasonal-collation-v1.toml` (cue `Psalm 95:1, 6` converted to Hebrew `Psalm 96:1, 6`) | Payloads restricted. No ICEL 2010/2011 English liturgical wording is reproduced, reconstructed, or closely paraphrased. |
| Rubrical & Lectionary controls | Verified IGMR nn. 51, 53, 54, 64, 68, 77, 89, 365; U.S. GIRM nn. 48, 51, 53, 61–64, 68, 74, 79, 87, 90, 364, 365(a)–(d); NUALC nn. 4, 43–44, 59; `Ordo lectionum Missae` (1981), `internet-archive-scan-pdf-ed4bc14e` artifact p. 100, printed p. 46, nn. 67–69 | Tracked passages in `src/sources/` and `src/sources/calendars/postconciliar/propers.yaml` (`ot-3`) | Confirms Gloria (IGMR 53), Creed (IGMR 68), Prefaces of Sundays in Ordinary Time I–VIII (`postconciliar:preface:ordinary-time-sundays-1` through `8`), EP I–IV, and two optional Communion Antiphons under Ordinary Time rubric 6. |

---

## 2. Missal-Owned Formulary Elements, Incipits, Boundaries, and Rights Dispositions

- **Entrance Antiphon — uncollated lead *Cantate Domino canticum novum* (`Ps 96 [Vg. 95]:1, 6`):**
  *(Exact 2002/2008 Missal Latin wording and ICEL 2010 English withheld / uncollated in `propers.yaml`; study English uses Douay–Rheims Challoner Ps. 95:1, 6 with non-proclaimed notice.)*
- **Penitential Act / Sprinkling:** Open choice on Sunday (Forms A/B/C or Sunday Blessing and Sprinkling of Water, GIRM 51).
- **Gloria:** Required (Sunday outside Advent and Lent; IGMR 53 / GIRM 53).
- **Collect — collated public-domain Latin witness *Omnipotens sempiterne Deus, dirige actus nostros* (Pustet 1862 p. 27 / artifact p. 113; conclusion p. 55):**
  `Omnipotens sempiterne Deus, dirige actus nostros in beneplacito tuo, ut in nomine dilecti Filii tui mereamur bonis operibus abundare. Per Dominum.`
  *(Long conclusion governed by IGMR 54; Feb. 2021 USCCB English conclusion emendation applies; ICEL English withheld — describe plainly in original prose without echoing ICEL.)*
- **Creed:** Required (Sunday; IGMR 68 / GIRM 68). **Sequence:** Not applicable (GIRM 64).
- **Prayer over the Offerings — source-based Latin study reconstruction *Munera nostra, Domine, suscipe placatus* (`ot-3-complete-la`, Verona Sacramentary Feltoe 1896 p. 68 / AP92; ending Lasance 1945 p. 217):**
  `Munera nostra, Domine, suscipe placatus, quae sanctificando nobis, quaesumus, salutaria fore concede. Per Christum Dominum nostrum. R. Amen.`
  *(Short conclusion governed by IGMR 77; study reconstruction only — NOT an official Missal text and supplies no authority for liturgical use; ICEL English withheld — describe plainly in original prose.)*
- **Preface & Eucharistic Prayer:** One of the eight **Prefaces of the Sundays in Ordinary Time** (I–VIII, `postconciliar:preface:ordinary-time-sundays-1..8`; exact 2008 Latin and ICEL English withheld offline), with open choice among Eucharistic Prayers I, II, III, or IV (EP IV retains its own invariant Preface, GIRM 365(d)).
- **Communion Antiphon (two alternatives separated by *Vel*, Ordinary Time rubric 6; exact 2002/2008 Latin wording and ICEL 2010 English uncollated / withheld):**
  - *Option 1 (`psalm-34-6`):* incipit *Accedite ad Dominum* (`Ps 34 [Vg. 33]:6`).
  - *Option 2 (`john-8-12`):* incipit *Ego sum lux mundi* (`Jn 8:12`).
  *(Per Ordinary Time rubric 6, either may be chosen, preferring the one that accords with the Gospel of the Mass. Study English uses Douay–Rheims Challoner with non-proclaimed notice.)*
- **Prayer after Communion — collated public-domain Latin witness *Praesta nobis, quaesumus, omnipotens Deus* (Pustet 1862 p. 284 / artifact p. 370; conclusion p. 180):**
  `Praesta nobis, quaesumus, omnipotens Deus, ut, vivificationis tuae gratiam consequentes, in tuo semper munere gloriemur. Per Christum.`
  *(Short conclusion governed by IGMR 89; ICEL English withheld — describe plainly in original prose.)*
- **Concluding Rites:** Ordinary blessing or optional Solemn Blessing / Prayer over the People for Ordinary Time (GIRM 90).

---

## 3. Open Offline Collation Boundaries

1. Printed 2008 *reimpressio emendata* and 2011 U.S. Missal pages are not held in Git; all ICEL English wording remains withheld offline, and public-domain Latin witnesses establish the 2002 comparison without independently authenticating the 2008 reprint.
2. The Entrance Antiphon (*Cantate Domino canticum novum*) and both Communion Antiphon alternatives (*Accedite ad Dominum* and *Ego sum lux mundi*) remain uncollated against the Missal beyond structural confirmation of the two *Vel* alternatives on secondary-2002 p. 270.
3. The Prayer over the Offerings Latin carrier is a qualified source-based study reconstruction from Feltoe 1896 (`ot-3-complete-la`), not an authenticated transcription of the 2002/2008 Missal.
4. Exact wording of Prefaces of Sundays in Ordinary Time I–VIII and GIRM 66, 305, 313, 346 remain unextracted offline.
