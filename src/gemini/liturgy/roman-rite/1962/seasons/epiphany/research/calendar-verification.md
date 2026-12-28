# 101-Year Calendar & Rubric Verification: 1962 Roman Rite *Tempus Epiphaniae* (2020–2120)

- **Document:** `gemini/liturgy/roman-rite/1962/seasons/epiphany` (*Keeping Epiphany: A Companion to the 1962 Roman Rite*)
- **Span Verified:** **101 consecutive Epiphany seasons** (`2020` through `2120`), covering **808 *Tempus Epiphaniae* liturgical days** (6 January through 13 January inclusive, RG 72 b), plus both boundary days: 5 January (closing *Tempus Nativitatis* at None inclusive and opening *Tempus Epiphaniae* at First Vespers) and 14 January (opening Time after Epiphany with St. Hilary of Poitiers or the Second Sunday after the Epiphany).
- **Rubric Engine Cross-Check:** All **7 possible 6 January weekday shapes** (1 representative season per shape × 11 days 5–15 January = **77 liturgical days**) were cross-checked directly against the repository's official 1962 rubric engine (`tools/calendar-days` + `tools/calendar-rubrics` executing `src/web/browser/liturgy/assembly-model.js` under Node, reading `src/sources/calendars/roman-1962/rubrics.yaml`; 36 of 36 solved cases verified).
- **Result:** **0 discrepancies / 77 representative days** (`exit 0`); **0 uncovered days and 0 ambiguous overlaps** across all 808 *Tempus Epiphaniae* days in Appendix A (`sections/90-daily-course.tex`).

---

## 1. Distribution of the Seven 6 January Weekday Shapes (2020–2120)

Because the Epiphany (6 January) is fixed on the solar calendar and the eight-day span 6–13 January never crosses 29 February, **the weekday of 6 January uniquely determines the entire structural shape of 1962 *Tempus Epiphaniae*** and the opening day of Time after Epiphany (14 January).

| 6 Jan Weekday | Seasons (2020–2120) | Rep. Year | Holy Family (Sun 7–13 Jan, row 14) | 13 Jan Baptism (II cl., row 14) | Sat BVM in 7–12 Jan (`Vultum tuum`, row 27) | Pre-HF Ferias (Epiphany Mass, row 28) | Post-HF Ferias (`In excelso throno`, row 28) | 11 Jan St. Hyginus (Comm.) | 14 Jan Transition |
|---|---:|---:|---|---|---|---|---|---|---|
| **Sunday** | **14** | `2030` | **Sun 13 Jan** | **OMITTED** (no comm.) | **Sat 12 Jan** | 5 (7–11 Jan) | **0** | Fri: Low comm. (Epiphany feria) | Mon: St. Hilary (III cl.) |
| **Monday** | **14** | `2020` | **Sun 12 Jan** | **Mon 13 Jan** | **Sat 11 Jan** | 4 (7–10 Jan) | **0** | **Sat: Low comm. (Sat BVM)** | Tue: St. Hilary (III cl.) |
| **Tuesday** | **14** | `2026` | **Sun 11 Jan** | **Tue 13 Jan** | **Sat 10 Jan** | 3 (7–9 Jan) | 1 (12 Jan) | **OMITTED (Sun Holy Family)** | Wed: St. Hilary (III cl.) |
| **Wednesday** | **15** | `2021` | **Sun 10 Jan** | **Wed 13 Jan** | **Sat 9 Jan** | 2 (7–8 Jan) | 2 (11–12 Jan) | Mon: Low comm. (*In excelso*) | Thu: St. Hilary (III cl.) |
| **Thursday** | **15** | `2022` | **Sun 9 Jan** | **Thu 13 Jan** | **Sat 8 Jan** | 1 (7 Jan) | 3 (10–12 Jan) | Tue: Low comm. (*In excelso*) | Fri: St. Hilary (III cl.) |
| **Friday** | **15** | `2023` | **Sun 8 Jan** | **Fri 13 Jan** | **Sat 7 Jan** | **0** | 4 (9–12 Jan) | Wed: Low comm. (*In excelso*) | Sat: St. Hilary (III cl.) |
| **Saturday** | **14** | `2024` | **Sun 7 Jan** | **Sat 13 Jan** | **NONE** (Sat is 13 Jan) | **0** | 5 (8–12 Jan) | Thu: Low comm. (*In excelso*) | **Sun: 2nd Sun after Epiph. (Hilary omitted)** |
| **TOTAL** | **101** | — | **101** | **87 kept / 14 omitted** | **87 Sat BVM / 14 NONE** | **213 days** | **219 days** | **87 Low comm. / 14 omitted** | **87 Hilary / 14 Epiph. II** |

*Exact partition check across all 808 days of 6–13 January (101 seasons × 8 days):*
`101 Epiphany Days + 101 Feasts of the Holy Family + 87 Commemorations of the Baptism + 87 Saturdays of Our Lady + 213 Pre-Sunday Epiphany Ferias + 219 Post-Sunday In excelso throno Ferias = 808 days` (exact partition; zero gaps, zero overlaps).

*Exact partition check on 11 January (St. Hyginus) across 101 seasons:*
`14 Low comm. under Epiphany feria (6 Jan = Sun) + 14 Low comm. under Our Lady on Saturday (6 Jan = Mon) + 59 Low comm. under In excelso throno feria (6 Jan = Wed–Sat: 15 + 15 + 15 + 14) + 14 Omitted under Holy Family Sunday (6 Jan = Tue) = 101 seasons`.

### Exact Year Lists for All Seven Shapes (2020–2120)

- **6 Jan = Sunday (14):** 2030, 2036, 2041, 2047, 2058, 2064, 2069, 2075, 2086, 2092, 2097, 2104, 2109, 2115.
- **6 Jan = Monday (14):** 2020, 2025, 2031, 2042, 2048, 2053, 2059, 2070, 2076, 2081, 2087, 2098, 2110, 2116.
- **6 Jan = Tuesday (14):** 2026, 2032, 2037, 2043, 2054, 2060, 2065, 2071, 2082, 2088, 2093, 2099, 2105, 2111.
- **6 Jan = Wednesday (15):** 2021, 2027, 2038, 2044, 2049, 2055, 2066, 2072, 2077, 2083, 2094, 2100, 2106, 2112, 2117.
- **6 Jan = Thursday (15):** 2022, 2028, 2033, 2039, 2050, 2056, 2061, 2067, 2078, 2084, 2089, 2095, 2101, 2107, 2118.
- **6 Jan = Friday (15):** 2023, 2034, 2040, 2045, 2051, 2062, 2068, 2073, 2079, 2090, 2096, 2102, 2108, 2113, 2119.
- **6 Jan = Saturday (14):** 2024, 2029, 2035, 2046, 2052, 2057, 2063, 2074, 2080, 2085, 2091, 2103, 2114, 2120.

---

## 2. Critical Rubrical Collisions Verified Against `tools/calendar-rubrics`

1. **5 January Dusk Handoff (RG 72 a–b):** *Tempus Nativitatis* closes at None inclusive of 5 January; First Vespers of the Epiphany opens *Tempus Epiphaniae*. The historical Vigil of the Epiphany was abolished by *Cum nostra hac aetate* (23 March 1955, tit. II n. 9) and RG 30–32.
2. **6 January Epiphany of the Lord (I cl., row 3):** Fixed, never displaced, admits no commemoration (RG 111 a). Sole day of the year using the proper Epiphany *Communicantes* (*in festo tantum*, 1962 Missal p. 285 n. 1074, p. 304 n. 1094; RGMR 501).
3. **7–12 January Pre-Sunday vs. Post-Sunday Ferias (IV cl., row 28, White):** Because *Cum nostra hac aetate* (tit. II n. 11, 15) and RG 64 suppressed the Octave of the Epiphany, Monday–Friday weekdays in 7–12 January are IV-class ferias vested in **white** (RG 119 a). Under the 1962 Missal's explicit rubric (printed p. 39–40):
   - **Before Holy Family Sunday:** Mass of the Epiphany (*Ecce advenit*), with *Gloria* and Epiphany Preface (*tamquam de Tempore*), without Creed and without proper *Communicantes*.
   - **After Holy Family Sunday:** Mass of the First Sunday after the Epiphany (*In excelso throno*, printed pp. 40–42), with *Gloria* (because within Epiphanytide!) and Epiphany Preface, without Creed and without proper *Communicantes*.
4. **Saturdays in 7–12 January — Our Lady on Saturday (IV cl., row 27, White):** Occurs in 87 of 101 years (all shapes except 6 Jan = Saturday). Outranks the IV-class feria (RG 78, RG 91 row 27, RGMR 270, 515 b), taking *Vultum tuum* (1962 pp. [44]–[45]) with *Gloria* and the **proper BVM Preface (*Et te in veneratione*)** because the Epiphany Preface rubric on p. 285 (*tamquam de Tempore diebus a 7 ad 13 ianuarii*) has no octave override over Masses that possess a proper Preface of their own (contrast RGMR 484 b for 26–31 Dec).
5. **11 January Commemoration of Pope St. Hyginus:** Ordinary commemoration in Low Mass (and conventual Mass; omitted in non-conventual Sung Mass, RG 108, RGMR 434 a) using the Common of Supreme Pontiffs (*Gregem tuum*, 1962 p. 42, nos. 283–285). On **Sunday 11 January** (14/101 seasons, 6 Jan = Tuesday, e.g. `2026-01-11`), Holy Family (row 14 taking Sunday rights) **omits St. Hyginus completely even in Low Mass** (RG 16 a, RG 111 b).
6. **Sunday 13 January Collision — Holy Family Displaces Baptism Outright (14/101 seasons, 6 Jan = Sunday, e.g. `2030-01-13`, `2036-01-13`):** The printed rubric of the 1962 Missal at 13 January (p. 42, solved case `holy-family-omits-the-baptism-on-13-january`) appoints the Feast of the Holy Family with **no commemoration of either the Baptism of the Lord or the First Sunday after Epiphany**.
7. **14 January Opening of Time after Epiphany:** On Monday–Saturday (87/101 seasons), **St. Hilary of Poitiers** (III cl., White, + Low Mass comm. St. Felix of Nola, 1962 p. 442). When **6 Jan = Saturday** (14/101 seasons, e.g. `2024-01-14`, `2029-01-14`, `2035-01-14`), 14 January is already the **Second Sunday after the Epiphany** (*Omnis terra*, II cl., Green, Cana Gospel John 2:1–11), omitting St. Hilary and St. Felix altogether.

---

## 3. Worked Calendar Table: 2026–2036

| Civil Year | 6 Jan Weekday | Holy Family Sunday | Sat BVM (7–12 Jan) | 11 Jan St. Hyginus | 13 Jan Baptism of the Lord | 14 Jan Opening of Time after Epiphany |
|---:|---|---|---|---|---|---|
| **2026** | Tuesday | Sun 11 Jan | Sat 10 Jan | **Omitted (Sun)** | Tue 13 Jan | Wed: St. Hilary (III cl.) |
| **2027** | Wednesday | Sun 10 Jan | Sat 9 Jan | Mon (Low comm., *In excelso*) | Wed 13 Jan | Thu: St. Hilary (III cl.) |
| **2028** | Thursday | Sun 9 Jan | Sat 8 Jan | Tue (Low comm., *In excelso*) | Thu 13 Jan | Fri: St. Hilary (III cl.) |
| **2029** | Saturday | Sun 7 Jan | **None** | Thu (Low comm., *In excelso*) | Sat 13 Jan | **Sun: 2nd Sun after Epiph. (Green)** |
| **2030** | Sunday | **Sun 13 Jan** | Sat 12 Jan | Fri (Low comm., Epiphany feria) | **Omitted (Holy Family)** | Mon: St. Hilary (III cl.) |
| **2031** | Monday | Sun 12 Jan | **Sat 11 Jan** | **Sat (Low comm., Sat BVM)** | Mon 13 Jan | Tue: St. Hilary (III cl.) |
| **2032** | Tuesday | Sun 11 Jan | Sat 10 Jan | **Omitted (Sun)** | Tue 13 Jan | Wed: St. Hilary (III cl.) |
| **2033** | Thursday | Sun 9 Jan | Sat 8 Jan | Tue (Low comm., *In excelso*) | Thu 13 Jan | Fri: St. Hilary (III cl.) |
| **2034** | Friday | Sun 8 Jan | Sat 7 Jan | Wed (Low comm., *In excelso*) | Fri 13 Jan | Sat: St. Hilary (III cl.) |
| **2035** | Saturday | Sun 7 Jan | **None** | Thu (Low comm., *In excelso*) | Sat 13 Jan | **Sun: 2nd Sun after Epiph. (Green)** |
| **2036** | Sunday | **Sun 13 Jan** | Sat 12 Jan | Fri (Low comm., Epiphany feria) | **Omitted (Holy Family)** | Mon: St. Hilary (III cl.) |
