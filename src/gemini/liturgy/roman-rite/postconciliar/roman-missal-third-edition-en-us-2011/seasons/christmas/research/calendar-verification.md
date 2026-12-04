# 101-Season Programmatic Calendar & Rubric Verification: Postconciliar Christmas Time (2020/2021–2120/2121)

- **Publication:** `gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/seasons/christmas` (*The Word Made Flesh: A Handbook for Christmas Time in the Postconciliar Roman Rite*)
- **Calendar Scope:** Postconciliar Roman Rite General Roman Calendar with United States Proper Calendar and territorial Epiphany transfer (`epiphany-transferred-to-sunday`), compared side by side against the universal January 6 Epiphany calendar (`epiphany-january-6`).
- **Span Verified:** **101 consecutive Christmas seasons** (`2020/2021` through `2120/2121`), generated programmatically via `.scratch/w4-pc-christmas/verify_calendar.py`.
- **Verification Date:** 2026-12-03
- **Engine Cross-Check:** All **7 December-25 weekday shapes** (7 representative seasons × 21 consecutive days Dec 25–Jan 14 = **147 liturgical days**) cross-checked directly against `tools/calendar-days day --calendar postconciliar --date <DATE> --json`, plus 13 critical collision dates cross-checked against `tools/calendar-rubrics day --calendar postconciliar --date <DATE> --json`.
- **Result:** **0 discrepancies / 147 cross-checked days** (`exit 0`).

---

## 1. Controlling Calendar Rules

1. **Boundaries (`Normae Universales de Anno Liturgico et de Calendario` [NUALC], nn. 32–38):**
   - Christmas Time opens with **Evening Prayer I of the Nativity of the Lord** on the evening of **December 24**.
   - Christmas Time closes with **Evening Prayer II of the Feast of the Baptism of the Lord**, falling on the Sunday after January 6—or, in the United States, on **Monday, January 8 or January 9** whenever the transferred Epiphany occupies Sunday, January 7 or January 8.
2. **Feast of the Holy Family (NUALC, nn. 6, 35a, 59):**
   - Celebrated on the **Sunday within the Octave of the Nativity** (December 26–31 inclusive; Table of Liturgical Days no. 5, superseding St. Stephen, St. John, Holy Innocents, or Days 5–7 outright with no commemoration).
   - Whenever **December 25 is a Sunday** (so no Sunday falls inside December 26–31), NUALC 35a appoints the Holy Family on **Friday, December 30** (2 readings instead of 3; Day 6 within the Octave unheld).
3. **Solemnity of Mary, the Holy Mother of God (January 1) and U.S. Precept (1983 CIC c. 1246 §1–2; USCCB 1991/1992 Complementary Norm):**
   - Liturgically always a Solemnity (Table no. 3) closing the Christmas Octave.
   - In the United States, the precept to attend Mass is **abrogated whenever January 1 falls on a Saturday or a Monday** (while remaining a liturgical Solemnity).
4. **Epiphany Transfer vs. Universal January 6 and the Second Sunday after the Nativity (NUALC, nn. 7, 36, 37):**
   - **Universal (`epiphany-january-6`):** Epiphany is fixed on January 6; whenever a Sunday falls inside **January 2–5**, that Sunday is the **Second Sunday after the Nativity** (Table no. 6).
   - **United States (`epiphany-transferred-to-sunday`):** Epiphany is permanently assigned to the **unique Sunday falling between January 2 and January 8 inclusive**. Consequently, the **Second Sunday after the Nativity occurs in 0 of 101 seasons** on the United States Sunday calendar.
5. **Christmas Time Weekdays and Ordinary Time Week I Handoff (`Ordo Lectionum Missae` [OLM] 1981, nn. 104.1, 202–217):**
   - **Octave weekdays (Dec 29–31, OLM nn. 202–204, Table no. 9):** 3 positions; 2 held in 57 seasons (when Holy Family falls on Dec 29, 30, or 31, including Fri Dec 30 fallback) and 3 held in 44 seasons (when Holy Family falls on Sun Dec 26, 27, or 28).
   - **Pre-Epiphany weekdays (Jan 2–5, OLM nn. 205–208; plus transfer-only Jan 6–7, OLM nn. 209–210, Table no. 13):** 0 to 6 weekdays in the U.S. (Jan 6 held in 29 seasons when Epiphany is Jan 7/8; Jan 7 held in 15 seasons when Epiphany is Jan 8).
   - **Post-Epiphany weekdays (Mon–Sat after Epiphany, OLM nn. 212–217, Table no. 13):** In the U.S., **all 6 weekdays** are held in 72 seasons (Epiphany Sun Jan 2–6), and **0 weekdays** are held in 29 seasons (Epiphany Sun Jan 7–8, followed immediately by Monday Baptism).
   - **Ordinary Time Week I (OLM n. 104.1):** Begins on **Monday** (6 weekdays, Mon–Sat) in 72 U.S. seasons; begins on **Tuesday** (5 weekdays, Tue–Sat; Monday unheld) in 29 U.S. seasons.

---

## 2. Distribution of All Seven December-25 Weekday Shapes (2020/2021–2120/2121)

Because Christmas Time never crosses February 29, the weekday of December 25 uniquely determines the structural shape of the season.

| Dec 25 Weekday | Seasons | Rep. Season | Holy Family | Oct Wkdays Held | Jan 1 (U.S.) | U.S. Epiphany | U.S. Baptism | U.S. Length (Dec 25–Bapt.) | U.S. Jan Wkdays (Pre+Post) | U.S. OT Wk I Opens | Univ. 2nd Sun | Univ. Baptism (Len.) |
|---|---:|---|---|---:|---|---|---|---:|---:|---|---|---|
| **Sunday** | **15** | `2022/2023` | Fri 12-30 | 2 | Sun (Oblig.) | Sun Jan 8 | Mon Jan 9 | **16d** | 6+0=6 | Tue Jan 10 | NONE | Sun Jan 8 (15d) |
| **Monday** | **14** | `2023/2024` | Sun 12-31 | 2 | Mon (abrog.) | Sun Jan 7 | Mon Jan 8 | **15d** | 5+0=5 | Tue Jan 9 | NONE | Sun Jan 7 (14d) |
| **Tuesday** | **14** | `2029/2030` | Sun 12-30 | 2 | Tue (Oblig.) | Sun Jan 6 | Sun Jan 13 | **20d** | 4+6=10 | Mon Jan 14 | NONE | Sun Jan 13 (20d) |
| **Wednesday** | **14** | `2024/2025` | Sun 12-29 | 2 | Wed (Oblig.) | Sun Jan 5 | Sun Jan 12 | **19d** | 3+6=9 | Mon Jan 13 | 01-05 | Sun Jan 12 (19d) |
| **Thursday** | **14** | `2025/2026` | Sun 12-28 | 3 | Thu (Oblig.) | Sun Jan 4 | Sun Jan 11 | **18d** | 2+6=8 | Mon Jan 12 | 01-04 | Sun Jan 11 (18d) |
| **Friday** | **15** | `2020/2021` | Sun 12-27 | 3 | Fri (Oblig.) | Sun Jan 3 | Sun Jan 10 | **17d** | 1+6=7 | Mon Jan 11 | 01-03 | Sun Jan 10 (17d) |
| **Saturday** | **15** | `2021/2022` | Sun 12-26 | 3 | Sat (abrog.) | Sun Jan 2 | Sun Jan 9 | **16d** | 0+6=6 | Mon Jan 10 | 01-02 | Sun Jan 9 (16d) |

### Aggregate Verification Totals (Out of 101 Seasons)

| Metric | Verified Count / Range | Breakdown |
|---|---|---|
| Earliest / shortest U.S. Christmas Time | **15 days** (Dec 25 – Mon Jan 8) | **14 seasons** (Dec 25 = Monday; e.g., 2023/2024, 2028/2029, 2034/2035) |
| Latest / longest U.S. Christmas Time | **20 days** (Dec 25 – Sun Jan 13) | **14 seasons** (Dec 25 = Tuesday; e.g., 2029/2030, 2035/2036, 2040/2041) |
| U.S. length distribution (inclusive days) | **15–20 days** | 15d: 14; 16d: 30 (15 Sun + 15 Sat); 17d: 15; 18d: 14; 19d: 14; 20d: 14 |
| Universal length distribution (inclusive days) | **14–20 days** | 14d: 14; 15d: 15; 16d: 15; 17d: 15; 18d: 14; 19d: 14; 20d: 14 |
| Holy Family on Sunday within Octave (Dec 26–31) | **86 seasons** | Dec 26: 15; Dec 27: 15; Dec 28: 14; Dec 29: 14; Dec 30: 14; Dec 31: 14 |
| Holy Family on Friday Dec 30 (NUALC 35a fallback) | **15 seasons** | All 15 Sunday-Christmas seasons |
| Octave weekday positions held (Dec 29–31) | **2 or 3 days** | 2 days: 57 seasons; 3 days: 44 seasons |
| Jan 1 precept abrogated in U.S. (Sat or Mon) | **29 seasons** | 15 Saturdays + 14 Mondays (72 seasons obligatory) |
| Second Sunday after Nativity (Universal vs. U.S.) | **58 univ. / 0 U.S.** | Occurs 58× under Jan 6 Epiphany; **0×** on U.S. Sunday calendar |
| U.S. Epiphany Sunday dates (Jan 2–8) | **All 7 dates** | Jan 2: 15; Jan 3: 15; Jan 4: 14; Jan 5: 14; Jan 6: 14; Jan 7: 14; Jan 8: 15 |
| U.S. Baptism of the Lord on **Monday** (Jan 8 or 9) | **29 seasons** | Mon Jan 8: 14 (Epiph. Sun Jan 7); Mon Jan 9: 15 (Epiph. Sun Jan 8) |
| U.S. Baptism of the Lord on **Sunday** (Jan 9–13) | **72 seasons** | All 6 post-Epiphany weekdays (OLM 212–217) held |
| Transfer-only pre-Epiphany weekdays (OLM 209–210) | **Jan 6: 29×; Jan 7: 15×** | Jan 6 held whenever Epiph. is Jan 7 or 8; Jan 7 held when Epiph. is Jan 8 |
| U.S. Ordinary Time Week I opening weekday | **72 Mon / 29 Tue** | 6 weekdays held (72 seasons); 5 weekdays held, Monday unheld (29 seasons) |

### Exact Year Lists by December-25 Weekday (2020–2120)

- **Dec 25 = Sunday (15):** 2022, 2033, 2039, 2044, 2050, 2061, 2067, 2072, 2078, 2089, 2095, 2101, 2107, 2112, 2118.
- **Dec 25 = Monday (14):** 2023, 2028, 2034, 2045, 2051, 2056, 2062, 2073, 2079, 2084, 2090, 2102, 2113, 2119.
- **Dec 25 = Tuesday (14):** 2029, 2035, 2040, 2046, 2057, 2063, 2068, 2074, 2085, 2091, 2096, 2103, 2108, 2114.
- **Dec 25 = Wednesday (14):** 2024, 2030, 2041, 2047, 2052, 2058, 2069, 2075, 2080, 2086, 2097, 2109, 2115, 2120.
- **Dec 25 = Thursday (14):** 2025, 2031, 2036, 2042, 2053, 2059, 2064, 2070, 2081, 2087, 2092, 2098, 2104, 2110.
- **Dec 25 = Friday (15):** 2020, 2026, 2037, 2043, 2048, 2054, 2065, 2071, 2076, 2082, 2093, 2099, 2105, 2111, 2116.
- **Dec 25 = Saturday (15):** 2021, 2027, 2032, 2038, 2049, 2055, 2060, 2066, 2077, 2083, 2088, 2094, 2100, 2106, 2117.

---

## 3. Worked Multi-Season Table (2022/2023–2036/2037)

| Season | Sun/Wk Cycle | Dec 25 | Holy Family | Jan 1 (U.S.) | U.S. Epiphany | U.S. Baptism | Len. | OT Wk I Opens | Univ. 2nd Sun |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---:|:---:|:---:|
| 2022/2023 | A/I | Sun | Fri 12-30 | Sun (Oblig.) | Sun Jan 8 | Mon Jan 9 | 16d | Tue Jan 10 | NONE |
| 2023/2024 | B/II | Mon | Sun 12-31 | Mon (abrog.) | Sun Jan 7 | Mon Jan 8 | 15d | Tue Jan 9 | NONE |
| 2024/2025 | C/I | Wed | Sun 12-29 | Wed (Oblig.) | Sun Jan 5 | Sun Jan 12 | 19d | Mon Jan 13 | 01-05 |
| 2025/2026 | A/II | Thu | Sun 12-28 | Thu (Oblig.) | Sun Jan 4 | Sun Jan 11 | 18d | Mon Jan 12 | 01-04 |
| 2026/2027 | B/I | Fri | Sun 12-27 | Fri (Oblig.) | Sun Jan 3 | Sun Jan 10 | 17d | Mon Jan 11 | 01-03 |
| 2027/2028 | C/II | Sat | Sun 12-26 | Sat (abrog.) | Sun Jan 2 | Sun Jan 9 | 16d | Mon Jan 10 | 01-02 |
| 2028/2029 | A/I | Mon | Sun 12-31 | Mon (abrog.) | Sun Jan 7 | Mon Jan 8 | 15d | Tue Jan 9 | NONE |
| 2029/2030 | B/II | Tue | Sun 12-30 | Tue (Oblig.) | Sun Jan 6 | Sun Jan 13 | 20d | Mon Jan 14 | NONE |
| 2030/2031 | C/I | Wed | Sun 12-29 | Wed (Oblig.) | Sun Jan 5 | Sun Jan 12 | 19d | Mon Jan 13 | 01-05 |
| 2031/2032 | A/II | Thu | Sun 12-28 | Thu (Oblig.) | Sun Jan 4 | Sun Jan 11 | 18d | Mon Jan 12 | 01-04 |
| 2032/2033 | B/I | Sat | Sun 12-26 | Sat (abrog.) | Sun Jan 2 | Sun Jan 9 | 16d | Mon Jan 10 | 01-02 |
| 2033/2034 | C/II | Sun | Fri 12-30 | Sun (Oblig.) | Sun Jan 8 | Mon Jan 9 | 16d | Tue Jan 10 | NONE |
| 2034/2035 | A/I | Mon | Sun 12-31 | Mon (abrog.) | Sun Jan 7 | Mon Jan 8 | 15d | Tue Jan 9 | NONE |
| 2035/2036 | B/II | Tue | Sun 12-30 | Tue (Oblig.) | Sun Jan 6 | Sun Jan 13 | 20d | Mon Jan 14 | NONE |
| 2036/2037 | C/I | Thu | Sun 12-28 | Thu (Oblig.) | Sun Jan 4 | Sun Jan 11 | 18d | Mon Jan 12 | 01-04 |

---

## 4. Cross-Check Against `tools/calendar-days` and `tools/calendar-rubrics`

- **All 7 December-25 weekday shapes** (`2022/2023`, `2023/2024`, `2024/2025`, `2025/2026`, `2026/2027`, `2027/2028`, `2029/2030`) were stepped day by day from December 25 through January 14 (**147 civil dates**) via `tools/calendar-days day --calendar postconciliar --date <DATE> --json`: **0 mismatches** across Holy Family, Epiphany (both branches), Baptism of the Lord (both branches), Second Sunday after Nativity (universal branch), and Ordinary Time Week I Monday/Tuesday handoffs.
- **Key rubric collisions verified via `tools/calendar-rubrics`:**
  - `2022-12-30` (Dec 25 = Sun): `holy-family` wins (NUALC 35a, row 5); Day 6 Octave weekday unheld.
  - `2023-01-08` & `2023-01-09` (Dec 25 = Sun): under `epiphany-transferred-to-sunday`, `epiphany` wins Sunday Jan 8 (row 2) and `baptism-of-the-lord` wins Monday Jan 9 (row 5); under `epiphany-january-6`, `baptism-of-the-lord` wins Sunday Jan 8 and `ot-1-monday` occupies Jan 9.
  - `2024-01-07` & `2024-01-08` (Dec 25 = Mon): under `epiphany-transferred-to-sunday`, `epiphany` wins Sunday Jan 7 (displacing St. Raymond of Penyafort, row 12) and `baptism-of-the-lord` wins Monday Jan 8 (shortest 15-day U.S. Christmas Time).
  - `2025-12-28`, `2026-12-27`, `2027-12-26`: `holy-family` (row 5) wins over Holy Innocents, St. John, and St. Stephen (row 7) outright with no commemoration (`disposition: omitted`, NUALC 60).
  - `2026-01-04`: dual branch cleanly emitted—`epiphany` under `epiphany-transferred-to-sunday` vs. `second-sunday-after-nativity` under `epiphany-january-6`.
  - `2030-01-13` (Dec 25 = Tue): `baptism-of-the-lord` (row 5) wins on the latest possible date (20-day season) and omits `saint-hilary-bishop-doctor-church` (row 12, NUALC 60).
