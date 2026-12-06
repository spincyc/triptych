# Edition Manifest — Postconciliar Roman Rite Altar Server Guides

## Governing Liturgical Editions & Territory

- **Edition-Locale Key:** `2008-latin-2011-us-english`
- **Territory & Jurisdiction:** Universal Roman Rite with United States of America adaptations (United States Conference of Catholic Bishops, USCCB), audited as of December 2026.
- **Primary Liturgical Law:**
  - *Missale Romanum ex decreto Sacrosancti Oecumenici Concilii Vaticani II instauratum*, *editio typica tertia* (2002), *reimpressio emendata* (2008): `src/sources/works/catholic-church/missale-romanum/editions/vatican-typica-tertia-reimpressio-emendata-2008/`.
  - *Institutio Generalis Missalis Romani* (GIRM):
    - Latin typical edition (2002): `src/sources/works/catholic-church/institutio-generalis-missalis-romani/editions/latin-missale-romanum-typica-tertia-2002/`
    - United States English adaptation (2011, emended 2021): `src/sources/works/catholic-church/institutio-generalis-missalis-romani/editions/english-us-2011-emended-2021/`
  - Congregation for Divine Worship and the Discipline of the Sacraments, *Redemptionis Sacramentum* (25 March 2004), specifically nn. 93 (Communion plate / paten) and 119 (purification of sacred vessels reserved to Priest, Deacon, or instituted acolyte).
  - *Caeremoniale Episcoporum* (1984 typical edition) — consulted for solemn ceremonial norms (incense, processions, Deacon ministry) where applicable to parish solemn celebrations.
  - USCCB Committee on Divine Worship, *Guidelines for Altar Servers* — consulted for U.S. parish training, posture, and ministerial practice.

## Pre-1931 Public-Domain Latin Witnesses (For Optional Unchanged Latin Dialogues)

To maintain strict compliance with `guidance/liturgical-text-publication-policy.md`, any unchanged ancient Latin liturgical dialogue printed in `shared/cue-reference.tex` (`Amen.`, `Kyrie, eleison.`, `Christe, eleison.`, `Dominus vobiscum.` / `Et cum spiritu tuo.`, `Gloria tibi, Domine.`, `Laus tibi, Christe.`, `Sursum corda.` / `Habemus ad Dominum.`, `Gratias agamus Domino Deo nostro.` / `Dignum et iustum est.`, `Deo gratias.`) is collated exclusively from tracked pre-1931 public-domain Missal witnesses:

| Witness ID | Repository Path | Role |
| --- | --- | --- |
| `mame-1922` | `src/sources/works/catholic-church/missale-romanum/editions/1922-tours-mame-editio-quarta-iuxta-typicam/` | Pre-1931 PD Roman Missal witness |
| `pustet-1862` | `src/sources/works/catholic-church/missale-romanum/editions/pustet-ratisbon-1862/` | Pre-1931 PD Roman Missal witness |
| `desclee-1889` | `src/sources/works/catholic-church/missale-romanum/editions/1889-tournai-desclee-leo-xiii-recognitum/` | Pre-1931 PD Roman Missal witness |

No 2010/2011 ICEL English text and no post-1929 newly composed Latin liturgical formulas are reproduced in this suite.

## Secondary Ceremonial Reference Controls

- Peter J. Elliott, *Ceremonies of the Modern Roman Rite: The Eucharist and the Liturgy of the Hours* (revised edition, San Francisco: Ignatius Press, 2005) — consulted solely as a secondary sanctuary-traffic and choreography control; wherever commentary differs from the GIRM or USCCB adaptations, the GIRM governs.
