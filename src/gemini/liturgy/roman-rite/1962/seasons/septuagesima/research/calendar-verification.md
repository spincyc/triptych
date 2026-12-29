# Calendar Verification — Keeping Septuagesima (1962 Roman Rite)

## Method & Engine

Every calendar date, precedence outcome, Sunday displacement, Apostle Sunday commemoration, leap-year (*bissextus*) shift, and 101-year count in this handbook was derived programmatically using the repository's canonical 1962 calendar and rubric engine:
- `tools/calendar-days structure --calendar roman-1962 --first 2020 --last 2120`
- `tools/calendar-rubrics structure --calendar roman-1962`
- `src/web/browser/liturgy/assembly-model.js` executed across all **101 consecutive seasons (2020–2120)** via `.scratch/lane-1962-septuagesima-en/audit_calendar.js` (output archived in `.scratch/lane-1962-septuagesima-en/calendar_101yr.txt`), plus extreme Easter check for 2285 (Easter 22 March).

**Total days audited (2020–2120):** `1,717` liturgical days (`101 × 17`), **`0` unsettled days**.

## 2026–2036 Eleven-Year Worked Table

| Year | Easter | Septuagesima | Sexagesima | Quinquagesima | Shrove Tue | Ash Wed | Major II-cl. / Anchor Feasts in Season |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **2026** | 5 Apr | 1 Feb | 8 Feb | 15 Feb | 17 Feb | 18 Feb | 2 Feb Candlemas (Mon) |
| **2027** | 28 Mar | 24 Jan | 31 Jan | 7 Feb | 9 Feb | 10 Feb | 25 Jan Conv. St. Paul (Mon); 2 Feb Candlemas (Tue) |
| **2028\*** | 16 Apr | 13 Feb | 20 Feb | 27 Feb | 29 Feb | 1 Mar | 22 Feb Chair of St. Peter (Tue); 25 Feb St. Matthias (Fri, leap) |
| **2029** | 1 Apr | 28 Jan | 4 Feb | 11 Feb | 13 Feb | 14 Feb | 2 Feb Candlemas (Fri) |
| **2030** | 21 Apr | 17 Feb | 24 Feb | 3 Mar | 5 Mar | 6 Mar | 22 Feb Chair (Fri); 24 Feb St. Matthias comm. on Sexagesima Sun. |
| **2031** | 13 Apr | 9 Feb | 16 Feb | 23 Feb | 25 Feb | 26 Feb | 22 Feb Chair (Sat); 24 Feb St. Matthias (Mon) |
| **2032\*** | 28 Mar | 25 Jan | 1 Feb | 8 Feb | 10 Feb | 11 Feb | 2 Feb Candlemas (Mon) |
| **2033** | 17 Apr | 13 Feb | 20 Feb | 27 Feb | 1 Mar | 2 Mar | 22 Feb Chair (Tue); 24 Feb St. Matthias (Thu) |
| **2034** | 9 Apr | 5 Feb | 12 Feb | 19 Feb | 21 Feb | 22 Feb | No II-cl. feast inside season |
| **2035** | 25 Mar | 21 Jan | 28 Jan | 4 Feb | 6 Feb | 7 Feb | 25 Jan Conv. St. Paul (Thu); 2 Feb Candlemas (Fri) |
| **2036\*** | 13 Apr | 10 Feb | 17 Feb | 24 Feb | 26 Feb | 27 Feb | 22 Feb Chair (Fri); 25 Feb St. Matthias (Mon, leap) |

\* Leap year: 24 February is an open violet feria, St. Matthias moves to 25 February, and St. Gabriel of Our Lady of Sorrows moves to 28 February (`Missale Romanum 1962, Kalendarium p. XLVI; AAS 52 p. 713`).

## Detailed 2027 Worked Season (Easter 28 March 2027)

- **Sat 23 Jan (Eve):** St. Raymond of Peñafort (III cl., comm. St. Emerentiana) through None; First Vespers of Septuagesima (Violet, double *Alleluia* farewell) opens *Tempus Septuagesimae*.
- **Sun 24 Jan:** Septuagesima Sunday (II cl., Violet; omits St. Timothy).
- **Mon 25 Jan:** Conversion of St. Paul (III cl., White; inseparable comm. St. Peter *sub unica conclusione*; Tract *Tu es vas*; Apostles Preface; no Creed).
- **Tue 26 Jan:** St. Polycarp (III cl., Red).
- **Wed 27 Jan:** St. John Chrysostom (III cl., White).
- **Thu 28 Jan:** St. Peter Nolasco (III cl., White; comm. St. Agnes *secundo*).
- **Fri 29 Jan:** St. Francis de Sales (III cl., White).
- **Sat 30 Jan:** St. Martina (III cl., Red; ends at None before First Vespers of Sexagesima).
- **Sun 31 Jan:** Sexagesima Sunday (II cl., Violet; omits St. John Bosco).
- **Mon 1 Feb:** St. Ignatius of Antioch (III cl., Red; final night of *Alma Redemptoris Mater* at Compline).
- **Tue 2 Feb:** Purification of the B.V.M. / Candlemas (II cl. Feast of Lord, White; Tract *Nunc dimittis*; Creed; Nativity Preface; Compline begins *Ave Regina caelorum*).
- **Wed 3 Feb:** Violet Feria of Sexagesima (IV cl., Violet; no *Gloria*, no Creed, Common Preface, no Tract; Low Mass comm. St. Blaise).
- **Thu 4 Feb:** St. Andrew Corsini (III cl., White).
- **Fri 5 Feb:** St. Agatha (III cl., Red; Tract *Qui seminant*).
- **Sat 6 Feb:** St. Titus (III cl., White; comm. St. Dorothy; ends at None before First Vespers of Quinquagesima).
- **Sun 7 Feb:** Quinquagesima Sunday (II cl., Violet; omits St. Romuald).
- **Mon 8 Feb:** St. John of Matha (III cl., White).
- **Tue 9 Feb (Shrove Tuesday):** St. Cyril of Alexandria (III cl., White; comm. St. Apollonia). Season closes after Compline.
- **Wed 10 Feb (Threshold):** Ash Wednesday (I cl. Feria, Violet; opens Lent at Matins).

## 101-Year Exact Partition (2020–2120: 1,717 Days, 0 Unsettled)

| Precedence Row / Basis | Days | Breakdown |
| :--- | ---: | :--- |
| `row-14-second-class-feast-of-the-lord` | 41 | Purification (2 Feb): 33 weekdays + **8 Sunday displacements** (Septuagesima 4×: 2042, 2048, 2053, 2110; Sexagesima 4×: 2059, 2070, 2081, 2116 — Sunday completely omitted without transfer or commemoration, `RG 16 a; 112 b`). |
| `row-15-sunday` | 295 | Septuagesima 97, Sexagesima 97, Quinquagesima 101 (exact sum with 8 Sunday Candlemas displacements = `303 = 101 × 3`). |
| `row-16-universal-second-class-feast` | 80 | Chair of St. Peter (22 Feb): 46 weekdays; St. Matthias: 34 weekdays (24 common-year 24 Feb + 10 leap-year 25 Feb). |
| `row-24-universal-third-class-feast` | 664 | Universal III-cl. winter feasts from 22 Jan through 9 Mar. |
| `row-27-our-lady-on-saturday` | 92 | Saturday Office/Mass of Our Lady (*Salve, sancta Parens*, Tract *Gaude, Maria Virgo*). |
| `row-28-feria` | 545 | Violet IV-cl. seasonal ferias (Septuagesima formulary 184, Sexagesima 245, Quinquagesima 116; no Tract!). |
| **Total** | **1,717** | `41 + 295 + 80 + 664 + 92 + 545 = 1,717`. |

**Second-class Apostle Sunday Commemorations (15 occurrences in 2020–2120; `RG 16 b; 111 b; RGMR 434 b`):**
- **Chair of St. Peter (22 Feb, 6×):** Sexagesima in `2060, 2071, 2082`; Quinquagesima in `2088, 2093, 2099`.
- **St. Matthias (9×):** Common-year 24 Feb on Sexagesima (`2030, 2041, 2109`) and Quinquagesima (`2047, 2058, 2069, 2115`); leap-year 25 Feb on Sexagesima (`2052`) and Quinquagesima (`2120`).

## Theoretical 35-Easter Gregorian Bounds

- **Earliest common year (Easter 22 March, e.g., 1818, 2285):** Septuagesima Sunday = 18 January; Shrove Tuesday = 3 February; Ash Wednesday = 4 February. Every date from 24 January (the earliest Saturday inside Septuagesima) through 2 February carries a universal II-cl. or III-cl. feast, so every free Saturday inside Septuagesima across all years falls between 3 February and 5 March and takes *Salve, sancta Parens* (*Vultum tuum* occurs only on the closing Saturday morning of Time after Epiphany on 18–19 January when Septuagesima falls on 19–20 January).
- **Latest common year (Easter 25 April, e.g., 2038):** Septuagesima Sunday = 21 February; Sexagesima = 28 February; Quinquagesima = 7 March (omitting St. Thomas Aquinas); Monday = 8 March (St. John of God); Shrove Tuesday = 9 March (**St. Frances of Rome**); Ash Wednesday = 10 March.
- **Rare leap year with Easter 25 April (e.g., 3784):** Septuagesima Sunday = 22 February (commemorating Chair of St. Peter); because 29 February lies inside the season, Shrove Tuesday STILL falls on **9 March** (`22 Feb + 16 days = 9 Mar`). Thus the **52 civil dates 18 January through 9 March** (including leap day 29 February, occurring 7× in 2020–2120: 5× violet feria in 2028, 2044, 2052, 2068, and 2112; 1× Our Lady on Saturday in white on Saturday 29 February 2076; and 1× Quinquagesima Sunday in violet on 29 February 2060) are literally exhaustive across the entire Gregorian calendar!
