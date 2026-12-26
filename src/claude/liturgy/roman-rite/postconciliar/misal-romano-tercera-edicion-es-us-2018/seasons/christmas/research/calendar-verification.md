# Calendar verification

Checks performed for this volume between 2026-12-13 and 2026-12-16.

## Rules

- Bounds: I Vespers of the Nativity to the Baptism inclusive (Universal Norms
  1969, nn. 32-38, registered passage; 2002 Missal rubric for the Monday
  Baptism, registered passage `in-baptismate-domini-rubrica`).
- Holy Family: the Sunday within the octave; Friday 30 December when Christmas
  is a Sunday.
- Epiphany (United States): the Sunday from 2 to 8 January (Universal Norms
  n. 7, read on 2026-12-16 in the text layer of the 1969 *Calendarium Romanum*
  PDF, bytes matched to the registered SHA-256 `745b2e78…`). Hence no Second
  Sunday after Christmas ever occurs in the United States: the Sunday from 2
  to 8 January is always the Epiphany (appendix C).
- Baptism: the following Sunday, or the Monday when the Epiphany is on 7 or
  8 January.
- Weekdays: OLM nn. 205-208 for 2-5 January before the Epiphany; n. 209 for
  6 January only when the Epiphany is on 7 or 8 January; n. 210 for 7 January
  only when it is on 8 January; nn. 212-217 for the weekdays after the
  Epiphany up to the eve of the Baptism (registered OLM passage 202-218).
- Sunday cycle: the January civil year modulo 3 (1 = A, 2 = B, 0 = C).

## The seven cases, computed and checked

Computed with a short script from the rules above for Christmas 2026-2033 and
compared with the USCCB calendars where registered.

| Christmas | Example | Holy Family | Epiphany | Baptism | Ordinary Time | Checked against |
|---|---|---|---|---|---|---|
| Monday | 2028 | Sun 31 Dec | Sun 7 Jan | Mon 8 Jan | Tue 9 Jan | USCCB 2024 (2023-2024 season, same case) |
| Tuesday | 2029 | Sun 30 Dec | Sun 6 Jan | Sun 13 Jan | Mon 14 Jan | rules only |
| Wednesday | 2030 | Sun 29 Dec | Sun 5 Jan | Sun 12 Jan | Mon 13 Jan | rules only |
| Thursday | 2031 | Sun 28 Dec | Sun 4 Jan | Sun 11 Jan | Mon 12 Jan | USCCB 2026 (2025-2026 season, same case) |
| Friday | 2026 | Sun 27 Dec | Sun 3 Jan | Sun 10 Jan | Mon 11 Jan | USCCB 2027, day by day |
| Saturday | 2027 | Sun 26 Dec | Sun 2 Jan | Sun 9 Jan | Mon 10 Jan | USCCB 2027 (December 2027 entries) |
| Sunday | 2033 | Fri 30 Dec | Sun 8 Jan | Mon 9 Jan | Tue 10 Jan | USCCB 2023 (2022-2023 season, same case) |

The comparisons with the 2023, 2024 and 2026 calendars and with the December
2027 entries rest on the registered passage contexts; only the 2027 calendar's
2026-2027 entries were read in the PDF itself.

Earliest end of the season: Monday 8 January (Christmas on Monday). Latest:
Sunday 13 January (Christmas on Tuesday).

## 2026-2027, day by day

Read in the USCCB *Liturgical Calendar* for 2027 (PDF fetched whole, SHA-256
`d7997b57de96fdbf6433af917a65597b108c720c930f3c39356bf0f5058074ce`, equal to
the registered artifact): Thursday 24 December, Advent Mass n. 200; Friday 25,
Nativity, holy day (nn. 13-16); Saturday 26, Stephen (696); Sunday 27, Holy
Family, Year B option (17), John not kept; Monday 28, Innocents (698);
Tuesday 29 to Thursday 31, octave days (202-204), Becket and Sylvester
bracketed; Friday 1 January, Mary, Mother of God, holy day (18); Saturday 2,
Basil and Gregory (205); Sunday 3, Epiphany (20); Monday 4, Seton (212);
Tuesday 5, Neumann (213); Wednesday 6, weekday, Bessette bracketed (214);
Thursday 7, weekday, Raymond bracketed (215); Friday 8 and Saturday 9 (216,
217); Sunday 10, Baptism, Year B option (21); Monday 11, first week in
Ordinary Time (305).

## Dated overlaps

Every distinct overlap the seven cases produce between a fixed date and a
Sunday, a Friday or another day of precept, added after cold review 2
(PCN2-001). Ordinary Fridays in the octave or with a January memorial are not
listed one by one: the book treats them as any other Friday. Each
date was resolved on 2026-12-16 with `tools/calendar-days day --calendar
postconciliar --date <date>`. The tool is a computed finding aid, not an
occurrence witness: it emits the Epiphany under both options (6 January and the
transferred Sunday), leaves coinciding days unranked, and does not carry the
U.S. proper memorials. The last column names where the book treats each case.

| Date | Day | What coincides | `calendar-days` | In the book |
|---|---|---|---|---|
| 24 Dec 2028 (also 2034, and 2023) | Sunday | Fourth Sunday of Advent in the morning, Christmas vigil Mass in the evening; two precepts on consecutive days | `advent-4`, Lectionary A in 2028 and 2034, B in 2023 | ch. 30 (morning of the 24th), ch. 29 (two days in a row), appendix A (the Office of Readings of the 24th stated for a weekday only). The registered USCCB 2024 passage records 24 December 2023 as the Fourth Sunday of Advent (n. 11). |
| 25 Dec 2028 | Monday | Christmas, of precept | `nativity` | ch. 29 |
| 31 Dec 2028 | Sunday | Holy Family; St Sylvester not kept | `holy-family`, `saint-sylvester-i-pope` | ch. 36, appendix C |
| 1 Jan 2029 | Monday | Mary, Mother of God; precept abrogated | `mary-mother-of-god` | ch. 29 (1991 decree) |
| 7 Jan 2029 | Sunday | Epiphany; St Raymond not kept | `epiphany` (transferred), `saint-raymond-penyafort-priest` | ch. 38, ch. 40 |
| 8 Jan 2029 | Monday | Baptism, not of precept, one reading before the Gospel | `baptism-of-the-lord` (transferred) | ch. 29, ch. 44, appendices A and C |
| 9 Jan 2029 | Tuesday | Ordinary Time | `ot-1-tuesday` | appendix C |
| 24 Dec 2027 | Friday | Advent morning Mass on an ordinary Friday | `advent-december-24` | ch. 29 (Fridays), ch. 30 |
| 25-26 Dec 2027 | Saturday-Sunday | Christmas, then the Holy Family; St Stephen not kept; two precepts on consecutive days | `nativity`; `holy-family`, `saint-stephen-first-martyr` | ch. 29 (two days in a row), ch. 32 |
| 1 Jan 2028 | Saturday | Mary, Mother of God; precept abrogated | `mary-mother-of-god` | ch. 29 |
| 2 Jan 2028 | Sunday | Epiphany; Sts Basil and Gregory not kept | `epiphany` (transferred), `saints-basil-great-gregory-nazianzen-bishops` | ch. 38 |
| 24 Dec 2033 | Saturday | Advent morning Mass; the evening vigil Mass is already of Christmas, which is the Sunday: one precept | `advent-december-24` | ch. 30 |
| 30 Dec 2033 | Friday | Holy Family, not of precept, one reading before the Gospel; a feast, not a solemnity, so the Friday is an ordinary Friday | `holy-family` | ch. 29, ch. 35, ch. 36 |
| 1 Jan 2034 | Sunday | Mary, Mother of God on a Sunday: one precept | `mary-mother-of-god` | ch. 29 |
| 7 Jan 2034 | Saturday | Weekday of 7 January (Cana); St Raymond optional | `christmas-january-7-transferred-epiphany`, `saint-raymond-penyafort-priest` | ch. 38, appendix A |
| 8-9 Jan 2034 | Sunday-Monday | Epiphany, then the Baptism on Monday | `epiphany` (transferred); `baptism-of-the-lord` (transferred) | ch. 40, ch. 44, appendix C |
| 25 Dec 2026 and 1 Jan 2027 | Friday | Solemnities on a Friday: no Friday penance | `nativity`; `mary-mother-of-god` | ch. 20, ch. 29, appendix C |
| 27 Dec 2026 | Sunday | Holy Family; St John not kept | `holy-family`, `saint-john-apostle-evangelist` | ch. 33, appendix C |
| 3 Jan 2027 | Sunday | Epiphany; the Holy Name not kept | `epiphany` (transferred), `most-holy-name-jesus` | appendix C |
| 26 Dec 2031 | Friday | St Stephen on a Friday: Friday penance still asked | `saint-stephen-first-martyr` | ch. 29 |
| 28 Dec 2031 | Sunday | Holy Family; Holy Innocents not kept | `holy-family`, `holy-innocents-martyrs` | ch. 34 |
| 4 Jan 2032 | Sunday | Epiphany; St Elizabeth Ann Seton not kept | `epiphany` (transferred) | ch. 38 |
| 27 Dec 2030 | Friday | St John on a Friday: Friday penance still asked | `saint-john-apostle-evangelist` | ch. 29 |
| 29 Dec 2030 | Sunday | Holy Family; St Thomas Becket not kept | `holy-family`, `saint-thomas-becket-bishop-martyr` | ch. 36 |
| 5 Jan 2031 | Sunday | Epiphany; St John Neumann not kept | `epiphany` (transferred) | ch. 38 |
| 28 Dec 2029 | Friday | Holy Innocents on a Friday: Friday penance still asked | `holy-innocents-martyrs` | ch. 29 |
| 30 Dec 2029 | Sunday | Holy Family | `holy-family` | ch. 35, ch. 36 |
| 6 Jan 2030 | Sunday | Epiphany on 6 January under both options; St André Bessette not kept | `epiphany` (both options) | ch. 38, ch. 40 |

Before cold review 2, chapter 30 described the morning of 24 December only as a
weekday, and chapter 29 gave the Sunday-Christmas case, which is not two days
in a row, in place of the Monday-Christmas pair. Both were corrected.

## Lectionary numbers and readings

- Numbers 13-18, 20, 21, 202-205, 212-217 and 696, 698: USCCB 2027.
- 206 (3 January): USCCB 2026. 207-208: USCCB 2023 and 2024. 209 with its
  alternative Gospel Lk 3:23-38 or 3:23, 31-34, 36, 38, and 210: USCCB 2023.
  697 (John): USCCB 2026.
- One reading before the Gospel when the Holy Family falls on a Friday or the
  Baptism on a Monday: USCCB 2023 (the calendar gives the two readings joined
  by "or").
- Weekday readings and psalms: the repository's postconciliar propers data.
- Appendix C names 6-9 January 2027 as weekdays of Christmas Time with the
  readings of the Wednesday to Saturday after the Epiphany (nn. 214-217), not
  as "Día de Navidad" (cold review 1, PCN-013).
- Holy Family in the year-end chapter: Sunday 31 December when Christmas is a
  Monday (2028), added after cold review 1 (PCN-007).
- Baptism of the Lord, Year B: Psalm 29, the Year B alternatives Isaiah 55:1-11,
  Isaiah 12 and 1 John 5:1-9, and Mark 1:7-11, read on the USCCB English
  readings page for 10 January 2027 (fetched 2026-12-16, HTTP 200, SHA-256
  `bf48bc75c50db371…`; the same bytes are registered on main as
  `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-14-page-for-2027-01-10.lectionary-21-bf48bc75`,
  now bound; citations only, no text used).

## Holy days

- 25 December always; 1 January except on Saturday or Monday (U.S. decree of
  13 December 1991, registered passage) and never in Hawaii (USCCB calendar,
  Miscellaneous Note 4). 1 January 2027 is a Friday: a holy day outside Hawaii.
- 2024 calendar marks 1 January 2024 (Monday) "not a Holyday of Obligation
  this year", consistent with the decree.

## Office of Readings authors

Taken from the registered French (AELF) and Italian (CEI) presentations of the
Office for the same civil dates. Where the two differ after 2 January in 2027,
the French follows the Sunday Epiphany (as in the United States) and is used;
the Italian keeps 6 January. The Spanish *Liturgia de las Horas* used in the
United States was not consulted.
