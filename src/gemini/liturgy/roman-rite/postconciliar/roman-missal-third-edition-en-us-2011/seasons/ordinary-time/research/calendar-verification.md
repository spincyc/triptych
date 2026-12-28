# 101-Year Programmatic Calendar & Rubric Verification: Postconciliar Ordinary Time (2020–2120)

- **Publication:** `gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/seasons/ordinary-time` (*Walking with the Lord: A Handbook for Ordinary Time in the Postconciliar Roman Rite*)
- **Calendar Scope:** Postconciliar Roman Rite General Roman Calendar with United States territorial transfers (`epiphany-transferred-to-sunday`, `corpus-christi-transferred-to-sunday`) and U.S. Holy Day precept rules, compared against universal non-transferred placements where rules differ.
- **Span Verified:** **101 consecutive liturgical years** (`2020` through `2120`), computed programmatically via `.scratch/lane-pc-ordinary-time-en/verify_ot_calendar.py` (with the 400-year Gregorian invariant checked across `2000–2399`).
- **Verification Date:** 2026-12-28
- **Engine Cross-Check:** **52 representative boundary, seam, extreme-year, and collision dates** spanning `2024–2057` cross-checked directly against `tools/calendar-days day --calendar postconciliar --date <DATE> --json`, plus USCCB official calendars (`2026`, `2027`, `2028`) for week numbering and replacements.
- **Result:** **0 discrepancies / 52 cross-checked dates** (`exit 0`).

---

## 1. Controlling Calendar Rules

1. **Season Boundaries (`NUALC`, nn. 43–44; `OLM`, nn. 103–104):**
   - **Part I (Winter Ordinary Time):** Opens on the Monday after the Sunday following January 6—or, in the United States, on **Tuesday, January 9 or January 10** whenever the Sunday-transferred Epiphany falls on January 7 or 8 so the Baptism of the Lord moves to Monday, January 8 or 9 (`OLM`, n. 104.1). Continues through the **Tuesday before Ash Wednesday** inclusive (Week `L`, suspended after Tuesday, `OLM`, n. 104.2).
   - **Part II (Summer & Autumn Ordinary Time):** Resumes on the **Monday after Pentecost** (obligatory Memorial of the Blessed Virgin Mary, Mother of the Church, *Ecclesia Mater* 2018) at Resumed Week `R = 34 − (Christ the King − Pentecost) ÷ 7` and closes on **Saturday of Week XXXIV** immediately before Evening Prayer I of the First Sunday of Advent (`NUALC`, n. 44).
2. **33-Week vs. 34-Week Years (`OLM`, n. 104.3):**
   - When `R = L + 1`: **34-week year** (no week omitted).
   - When `R = L + 2`: **33-week year** (Week `L + 1` omitted entire—Sunday Mass, weekday Lectionary, and week number—so that the closing eschatological Weeks XXXIII–XXXIV stay fixed before Advent).
3. **Post-Pentecost Solemnities of the Lord (`NUALC`, nn. 6–7; `rubrics.yaml`):**
   - Sunday of Week `R` = Pentecost; Week `R + 1` = Most Holy Trinity; Week `R + 2` = Most Holy Body and Blood of Christ (U.S. Sunday transfer, Easter +63; universal Thursday, Easter +60); Friday Easter +68 = Most Sacred Heart of Jesus; Saturday Easter +69 = Immaculate Heart of Mary; Sunday of Week XXXIV = Christ the King.
   - First numbered Ordinary Time Sunday after Pentecost in the United States is always **Week `R + 3`** (Weeks IX–XIV).
4. **Fixed Sunday Replacements (`NUALC`, nn. 59–60; `PC-R01` through `PC-R09`):**
   - Because Week I's nominal Sunday always falls in Jan 7–13 and Week XXXIV's Sunday always falls in Nov 20–26, each fixed Solemnity (Table no. 3) or Feast of the Lord (Table no. 5) falling on a Sunday in Ordinary Time always maps to one unique Sunday ordinal (with June 24 colliding with U.S. Corpus Christi in 3 late-Easter years).

---

## 2. Aggregate 101-Year Statistics (2020–2120)

| Metric | Verified Result (2020–2120) | Exact Breakdown |
|---|---|---|
| Total Weeks (`33` vs. `34`) | **69 × 33 wks / 32 × 34 wks** | Omitted week in 33-week years: Wk 6 (14×), Wk 7 (15×), Wk 8 (19×), Wk 9 (19×), Wk 10 (2×: 2038, 2095) |
| Last Pre-Lenten Week `L` | **Weeks V–IX** | L=5 (21×), L=6 (22×), L=7 (25×), L=8 (26×), L=9 (7×). (Note: L=4 occurs outside 2020–2120 when Easter is Mar 22/23, e.g., 2008, 2160, 2285) |
| Resumed Week `R` after Pentecost | **Weeks VI–XI** | R=6 (7×), R=7 (21×), R=8 (21×), R=9 (26×), R=10 (24×), R=11 (2×: 2038, 2095) |
| U.S. Week I Opening Day | **72 Mon / 29 Tue** | Earliest: Tue Jan 9; Latest: Mon Jan 14. **All 29 Tuesday-start (Mon-Baptism) years are 34-week years** (also 0 exceptions across 2000–2399!) |
| U.S. Weekday Positions Held (of 204) | **194, 199, or 200** | 194 (all 69 33-wk yrs); 199 (all 29 Mon-Baptism 34-wk yrs); 200 (only 3 leap years: **2028, 2056, 2084**) |
| Part I Span (U.S., inclusive days) | **29 to 58 days** | Shortest 29d (6×: 2035, 2046, 2062, 2073, 2103, 2119); Longest 58d (2×: 2038, 2095). Tue before Ash: Feb 6 – Mar 9 |
| Part II Span (inclusive days) | **167 to 202 days** | Shortest 167d (2×: 2038, 2095); Longest 202d (7×: 2035, 2046, 2062, 2073, 2084, 2103, 2119). Mon after Pent: May 14 – Jun 14; Sat Wk 34: Nov 26 – Dec 2 |
| Total Ordinary Time Calendar Days (U.S.) | **225, 231, or 232 days** | 225d (69 yrs), 231d (29 yrs), 232d (3 yrs: 2028, 2056, 2084) |
| Christ the King Sunday Window | **Nov 20 – Nov 26** | Earliest Nov 20 (e.g., 2033); Latest Nov 26 (e.g., 2028, 2034) |
| Aug 15 Assumption U.S. Precept | **71 Oblig. / 30 Abrog.** | Abrogated when Aug 15 falls on Saturday or Monday (USCCB 1991/1992 norm) |
| Nov 1 All Saints U.S. Precept | **72 Oblig. / 29 Abrog.** | Abrogated when Nov 1 falls on Saturday or Monday (USCCB 1991/1992 norm) |

### Fixed Sunday Replacement Distribution (2020–2120)

| Code | Celebration (Date) | Displaced Sunday | Hits (2020–2120) | Notes |
|---|---|---|---:|---|
| `PC-R01` | Presentation of the Lord (Feb 2) | **4th Sunday** | 14 | Feast of the Lord (Table no. 5) |
| `PC-R02` | Nativity of St. John the Baptist (Jun 24) | **12th Sunday** (11×) / Corpus Christi (3×) | 14 | In 2057, 2068, 2114 U.S. Corpus Christi prevails and St. John transfers |
| `PC-R03` | Sts. Peter and Paul (Jun 29) | **13th Sunday** | 14 | Solemnity (Table no. 3) |
| `PC-R04` | Transfiguration of the Lord (Aug 6) | **18th Sunday** | 14 | Feast of the Lord (Table no. 5) |
| `PC-R05` | Assumption of BVM (Aug 15) | **20th Sunday** | 15 | Solemnity (Table no. 3); U.S. Holy Day |
| `PC-R06` | Exaltation of the Holy Cross (Sep 14) | **24th Sunday** | 14 | Feast of the Lord (Table no. 5) |
| `PC-R07` | All Saints (Nov 1) | **31st Sunday** | 15 | Solemnity (Table no. 3); U.S. Holy Day |
| `PC-R08` | All Souls (Nov 2) | **31st Sunday** | 14 | Table no. 3 privilege |
| `PC-R09` | Dedication of Lateran Basilica (Nov 9) | **32nd Sunday** | 14 | Feast of the Lord (Table no. 5) |

### Special June Movable/Fixed Collisions (2020–2120)

- **Sacred Heart = June 24 (St. John the Baptist):** **5 years** (`2022, 2033, 2044, 2101, 2112`) → Sacred Heart prevails; St. John the Baptist anticipated to Thursday, June 23 (CDWDS *Responsa*, 11 May 2020).
- **Sacred Heart = June 29 (Sts. Peter & Paul):** **3 years** (`2057, 2068, 2114`) → Sacred Heart prevails; Sts. Peter & Paul transfers (`NUALC`, n. 60).
- **U.S. Corpus Christi = June 24 (St. John the Baptist):** **3 years** (`2057, 2068, 2114`) → Corpus Christi prevails; St. John the Baptist transfers. (Universal Thursday Corpus Christi = June 24 once: `2038`.)
- **Immaculate Heart = June 24 or June 29:** **6 years** (`2028, 2090` on Jun 24; `2030, 2041, 2052, 2109` on Jun 29) → Solemnity prevails; Immaculate Heart omitted (`NUALC`, n. 60).

---

## 3. Worked Multi-Year Table (2026–2036)

| Year | Cyc | U.S. Part I Start | Tue Bef. Ash | `L` | Mon Aft. Pent. | `R` | Wks | Omit | 1st U.S. OT Sun | Christ King | Sat Wk 34 | Fixed Sunday Replacements |
|---|:---:|:---:|:---:|---:|:---:|---:|---:|:---:|:---:|:---:|:---:|---|
| **2026** | A/II | Mon Jan 12 | Feb 17 | 6 | May 25 | 8 | 33 | 7 | Wk 11 (Jun 14) | Nov 22 | Nov 28 | Nov 1 All Saints (31st) |
| **2027** | B/I | Mon Jan 11 | Feb 9 | 5 | May 17 | 7 | 33 | 6 | Wk 10 (Jun 6) | Nov 21 | Nov 27 | Aug 15 Assumption (20th) |
| **2028** | C/II | Mon Jan 10 | Feb 29 | 8 | Jun 5 | 9 | 34 | none | Wk 12 (Jun 25) | Nov 26 | Dec 2 | Aug 6 Transfiguration (18th) |
| **2029** | A/I | **Tue Jan 9** | Feb 13 | 6 | May 21 | 7 | 34 | none | Wk 10 (Jun 10) | Nov 25 | Dec 1 | Jun 24 St. John Bapt. (12th) |
| **2030** | B/II | Mon Jan 14 | Mar 5 | 8 | Jun 10 | 10 | 33 | 9 | Wk 13 (Jun 30) | Nov 24 | Nov 30 | none |
| **2031** | C/I | Mon Jan 13 | Feb 25 | 7 | Jun 2 | 9 | 33 | 8 | Wk 12 (Jun 22) | Nov 23 | Nov 29 | Feb 2, Jun 29, Sep 14, Nov 2, Nov 9 |
| **2032** | A/II | Mon Jan 12 | Feb 10 | 5 | May 17 | 7 | 33 | 6 | Wk 10 (Jun 6) | Nov 21 | Nov 27 | Aug 15 Assumption (20th) |
| **2033** | B/I | Mon Jan 10 | Mar 1 | 8 | Jun 6 | 10 | 33 | 9 | Wk 13 (Jun 26) | Nov 20 | Nov 26 | none (Sacred Heart = Jun 24) |
| **2034** | C/II | **Tue Jan 10** | Feb 21 | 7 | May 29 | 8 | 34 | none | Wk 11 (Jun 18) | Nov 26 | Dec 2 | Aug 6 Transfiguration (18th) |
| **2035** | A/I | **Tue Jan 9** | Feb 6 | 5 | May 14 | 6 | 34 | none | Wk 9 (Jun 3) | Nov 25 | Dec 1 | Jun 24 St. John Bapt. (12th) |
| **2036** | B/II | Mon Jan 14 | Feb 26 | 7 | Jun 2 | 9 | 33 | 8 | Wk 12 (Jun 22) | Nov 23 | Nov 29 | Jun 29, Sep 14, Nov 2, Nov 9 |

---

## 4. Cross-Check Against `tools/calendar-days` and Official USCCB Calendars

- **52 critical dates** across `2024, 2025, 2026, 2027, 2028, 2029, 2033, 2035, 2038, and 2057` (covering Monday-Baptism Tuesday openings, 33-week omissions, 34-week continuous transitions, shortest Part I [2035], longest Part I / shortest Part II [2038], 200-weekday leap year [2028], all 9 fixed replacements, and June 24/29 collisions in 2033, 2038, and 2057) were verified directly via `tools/calendar-days day --calendar postconciliar --date <DATE> --json`: **0 discrepancies**.
- **2026, 2027, and 2028** Ordinary Time week numbering, cycles, and U.S. replacements agree 100% with the registered USCCB *Liturgical Calendar* passages (`ordinary-time-week-numbering` for 2026, 2027, 2028; `all-saints-2026`; `miscellaneous-notes` for 2026).
- **Note on `tools/calendar-rubrics`:** Generating gzip calendar packs locally via `calendar-days structure` requires the optional Python `deflate` wheel (not installed in the base sandbox environment); therefore precedence rules were verified directly against the canonical tracked `src/sources/calendars/postconciliar/rubrics.yaml` alongside `tools/calendar-days day`.
