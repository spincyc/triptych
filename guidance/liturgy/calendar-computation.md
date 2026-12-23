# Roman Calendar Computation

This file owns the recurring calendar arithmetic used across the liturgy collections: the movable anchors, the Sunday and weekday Lectionary cycles, postconciliar Ordinary Time numbering, and the 1962 Epiphany-and-Pentecost Sunday mechanism. Under the one-authoritative-source rule in [repository rules](../repository.md), every other profile, registry, publication, and tracked record references these rules rather than restating them; a rule that changes changes here first.

It is not a genre profile. [Roman calendar references](roman-calendar-references.md) governs published calendar histories and inventories; [the 1962 proper-guide profile](roman-1962-propers.md), [the 1962 assembly profile](roman-1962-assembly.md), [the postconciliar proper-guide profile](postconciliar-propers.md), and [the postconciliar proper registry](postconciliar-propers-registry.md) govern their own documents. Each must agree with this file, and a published calendar reference that disagrees is corrected here or there, never left divergent.

Computation is a finding aid, never an authority. The competent General, territorial, diocesan, religious, parish, and church calendar, the approved books, and the competent annual Ordo control an actual celebration. Compute, then verify against a dated official witness, record both in the tracked instance record, and fail closed on disagreement: state the divergence and resolve nothing by preference. Never publish a computed date as its own occurrence witness, and never compute a territorial transfer — Epiphany, Ascension, and the Body and Blood of Christ move only by the competent authority's actual decision.

## Fixed anchors

- The liturgical year turns at the **First Sunday of Advent**. The Universal Norms nowhere say so in one sentence; the boundary is compounded from no. 40, where Advent "begins with Evening Prayer I of the Sunday falling on or closest to 30 November," and no. 44, where Ordinary Time "ends before Evening Prayer I of the First Sunday of Advent." The General Introduction to the Lectionary states it directly at its note to no. 66.2: each cycle "begins with the First Week of Advent, which falls in the preceding year of the civil calendar." That Sunday is the fourth before December 25 and falls November 27 through December 3; the two formulations agree in every year from 1900 to 2100. Every cycle, count, and year label below turns on it, not on January 1.
- Universal Norms 6 permanently assigns four Sundays: the Sunday within the Octave of Christmas to the Holy Family, the Sunday after January 6 to the Baptism of the Lord, the Sunday after Pentecost to the Most Holy Trinity, and the last Sunday in Ordinary Time to Christ the King. Universal Norms 7 assigns the Epiphany, the Ascension, and the Body and Blood of Christ to a Sunday only where they are not observed as holy days of obligation — a decision of the competent authority, never a computation.
- **Easter** is the Sunday after the first ecclesiastical full moon falling on or after March 21, by the Gregorian computus. Do not approximate it, and do not carry an astronomical full moon into the ecclesiastical rule.
- Derive the remaining movable anchors from Easter by fixed offsets in days:

| Day | Offset from Easter | Note |
| --- | ---: | --- |
| Septuagesima | −63 | Sunday; 1962 only |
| Ash Wednesday | −46 | Wednesday |
| Ascension, Thursday form | +39 | The fortieth day of Easter |
| Ascension, transferred Sunday form | +42 | Only where the competent authority actually transfers it |
| Pentecost | +49 | Sunday |
| Trinity Sunday | +56 | Sunday after Pentecost |
| Body and Blood of Christ, Thursday form | +60 | Thursday after Trinity |
| Body and Blood of Christ, transferred Sunday form | +63 | Only where the competent authority actually transfers it, as in the United States |

Worked anchors, checked against the Gregorian computus:

**Scope of the Sunday-transfer alternatives.** Universal Norms 7 governs the
postconciliar calendar; it is not a source for a 1962 Sunday transfer. The held
1962 temporal inventory assigns the Ascension to Easter +39, the Sunday after
the Ascension to +42, and Corpus Christi to +60 (Thursday after Trinity):
`src/gpt/liturgy/roman-rite/1962/reference/liturgical-calendar/sections/40-temporale.tex`,
the temporal-cycle table. The 1962 computation therefore emits those universal
assignments, without a competing Ascension at +42 or Corpus Christi at +63.
No competent 1962 local transfer or external-solemnity decision is established
here; it remains unsupported until its own governing source is recorded.
Neither a postconciliar territorial preference nor arithmetic establishes one.

The structural pre-1955 projection likewise emits no postconciliar Sunday-transfer
alternative. The accepted Bonn 2004 reimpression of a conformed 28th edition of
about 1954, artifact
`artifact.catholic-church.missale-romanum.2004-bonn-palmarum-reimpressio-editio-28-iuxta-typicam-1920.ia-reimpressio-pdf-b676ce5c`,
prints a generic Paschal table at artifact p. 23 / printed p. 23*; all 35 possible
Easter-date rows place the Ascension at Easter +39 and Corpus Christi at +60.
The temporal headings retain a Sunday within each corresponding octave. These
witness-based usual assignments do not establish a local transfer, external
solemnity or an authenticated 1920 typical calendar.

That same witness distinguishes the Friday after the Ascension octave: artifact
p. 486 / printed p. 382 appoints the preceding Sunday's Mass there. Its Ascension
Mass is retained within the octave and on its octave day (artifact pp. 484-486),
but the following Friday, Easter +47, takes the nominal Sunday-after-Ascension
formulary. Keep this older reference separate from the checked 1962 rubric that
retains the Ascension Mass through that Friday. This correction establishes the
formulary reference only; it does not complete the older octave's rank,
commemorations, imposed prayers or local calendar. The Bonn generic table and
these full temporal page images were read on 26 October 2026 against the exact
registered SHA-256 `b676ce5c9598b434ac6b356dd48a49c7e864deb49a45480db1f2a5068738ca1d`.

| Civil year | Easter | Ash Wednesday | Septuagesima | Pentecost | Trinity | First Sunday of Advent | Sunday before Advent |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 2024 | March 31 | February 14 | January 28 | May 19 | May 26 | December 1 | November 24 |
| 2025 | April 20 | March 5 | February 16 | June 8 | June 15 | November 30 | November 23 |
| 2026 | April 5 | February 18 | February 1 | May 24 | May 31 | November 29 | November 22 |
| 2027 | March 28 | February 10 | January 24 | May 16 | May 23 | November 28 | November 21 |
| 2028 | April 16 | March 1 | February 13 | June 4 | June 11 | December 3 | November 26 |

## Placements of the pre-1955 calendar

The pre-1955 calendar takes the 1962 arithmetic and departs from it at these
points. Page numbers are PDF pages of the accepted Bonn witness. Its fixed
octaves, vigils and grades are in
`src/sources/calendars/roman-pre-1955/kalendarium.yaml`.

| Day | Rule | Locus |
|---|---|---|
| Days within the Octaves of the Epiphany, Ascension, Corpus Christi, Sacred Heart and Solemnity of Joseph | The seven days after the feast, the last being the octave day | Kalendarium, 26-36; *Divino afflatu*, Titulus X |
| Holy Family | The Sunday within the Octave of the Epiphany; Saturday 12 January when 13 January is a Sunday | 161 |
| First Sunday after the Epiphany | Its Mass is resumed on the next feria of the octave; on 19 January when 13 January is a Sunday | 161; Catholic Directory for Scotland 1951 and 1952 |
| Sunday within the Octave of the Nativity | 29, 30 or 31 December when a Sunday; otherwise 30 December | Proprium de Tempore |
| September Ember Days | Wednesday, Friday and Saturday after the Exaltation of the Holy Cross | *De anno et eius partibus* |
| Common vigil on a Sunday | The Saturday before it; the Vigils of the Nativity and of the Epiphany excepted | General Rubrics III.3, 37 |
| Twenty-third Sunday after Pentecost, in a year of 23 | The Saturday before the last Sunday | *De anno et eius partibus* |
| Surplus Sunday after the Epiphany | The Saturday before Septuagesima | *De anno et eius partibus* |
| Solemnity of Joseph | The Wednesday of the second week after the Octave of Easter | 29, 700 |

## Years written

`civil_years` in each calendar's `rubrics.yaml` states the first and last civil
year offered, with the reason. `calendar-days structure` writes those years when
no span is given. `structure/calendar/index.json` and
`structure/rubrics/index.json` publish them on each calendar's row. The `span` of
the calendar index is the range that every calendar has.

## Ember Days, Litanies and the Sacred Heart

These belong to the 1962 calendar, and they get their own tables here because the table of movable anchors above is the wrong shape for most of them. That table is offsets from Easter, and three of these days have no such offset: the Ember Days of Advent follow the Third Sunday of Advent, which is fixed by the Advent boundary; the Ember Days of September follow the third Sunday of September; and the greater Litanies keep a civil date. The interval from Easter to Advent is not constant, so an Easter offset for the Advent Ember Days cannot be written at all, and one written anyway would be arithmetic that only looked like a rule. State each day on the anchor its own source names, and derive nothing further.

### The four Ember weeks

The 1960 code names the Ember Days in four places and never dates them: general rubric 24 b makes the Ember ferias of Advent, of Lent and of September second-class ferias, rubric 109 d makes the September commemoration privileged, and rubrics 127–128 except the September days from green. The Ember Days of Pentecost are named in none of those lists because rubric 66 has already made every day within that octave first class. The tracked rubric registry carries the same rows at `src/sources/calendars/roman-1962/rubrics.yaml` lines 98–99 and 756.

The date rule is not in the code but in the Missal's own front matter, in the note *De anno et eius partibus*. The repository's tracked 1962 calendar reference quotes it at `src/claude/liturgy/roman-rite/1962/reference/liturgical-calendar/sections/30-vigils-octaves-ember-rogation.tex` lines 121–133: "Quatuor Tempora celebrantur quarta et sexta feria ac sabbato post tertiam dominicam Adventus, post primam dominicam Quadragesimae, post dominicam Pentecostes, post dominicam tertiam septembris" — the Ember Days are celebrated on the Wednesday, Friday and Saturday after the Third Sunday of Advent, after the First Sunday of Lent, after Pentecost Sunday, and after the third Sunday of September. The same four positions are given at `src/gpt/liturgy/roman-rite/1962/reference/liturgical-calendar/sections/40-temporale.tex` line 66, which agrees on Advent, Lent and Pentecost and diverges on September; that divergence is recorded below.

One sentence dates all four weeks, and it dates each of them the same way: three fixed offsets from a Sunday, with only the Sunday changing. Write it that way and nothing is restated — the offsets are one row of arithmetic used four times, and no week carries a private copy of them:

| Ember week | The Sunday it follows | Wednesday | Friday | Saturday | Class |
| --- | --- | ---: | ---: | ---: | ---: |
| Advent | Third Sunday of Advent (First Sunday of Advent +14) | +3 | +5 | +6 | II |
| Lent | First Sunday of Lent (Easter −42) | +3 | +5 | +6 | II |
| Pentecost | Pentecost Sunday (Easter +49) | +3 | +5 | +6 | I |
| September | third Sunday of September (September 15–21) | +3 | +5 | +6 | II |

Two of the four anchors are Easter-based, so for those two the row reduces to offsets from Easter — the Lenten Ember Days to Easter −39, −37 and −36, those of Pentecost to Easter +52, +54 and +55. Those reductions are derived from this table and are deliberately not copied into the table of movable anchors above, because a second written copy is what drifts. The Advent and September weeks reduce to no offset from Easter at all, which is the whole reason this section exists.

"The third Sunday of September" is reckoned by general rubric 19, which fixes the first Sunday of a month as the one occurring first in it, that is falling from the first to the seventh day, and repeats the rule for September expressly; it is quoted at `src/claude/liturgy/roman-rite/1962/reference/liturgical-calendar/sections/20-temporal-cycle.tex` lines 150–153. The third Sunday of September therefore falls September 15 through 21 in every year, and the Ember Wednesday September 18 through 24 — the window that reference states independently at line 142 of its Ember section, and which the computus reproduces.

Computed across 2020–2120: Advent Ember Wednesday falls December 14–20, Friday December 16–22, Saturday December 17–23; September Ember Wednesday falls September 18–24, Friday September 20–26, Saturday September 21–27.

**The September divergence, recorded and not resolved by preference.** `40-temporale.tex` line 66 dates the September Ember week from September 14. That is the pre-1955 wording, *post Festum Exaltationis sanctae Crucis*, and the 1962 wording *post dominicam tertiam septembris* is not equivalent to it: the older rule keys the week to a fixed date and puts the Ember Wednesday as early as September 15, the newer keys it to a Sunday. The two disagree in 44 of the 101 years from 2020 to 2120. The rules above follow the 1962 wording because that is the wording of the typical edition this calendar is of, quoted in Latin from the Missal's own front matter with the pre-1955 comparison witness named — a resolution by the governing text, not a choice between two equal readings. The limit is real and is recorded at `src/claude/liturgy/roman-rite/1962/reference/liturgical-calendar/research/calendar-inventory.md` lines 145–147: the change is corroborated as a change by two independent 1960-code books, but the act that made it is not identified and the *Variationes in Calendario* do not mention the Ember Days. The pre-1955 calendar follows the older rule. `40-temporale.tex` line 66 states the superseded rule and is to be corrected there, under the standing rule that a published calendar reference which disagrees is corrected here or there and never left divergent.

### The Litanies and the Sacred Heart

General rubrics 80 and 87 assign the two Litany observances, and rubrics 81 and 88 confine both to the Mass, nothing being done about either in the Office. They are quoted at `30-vigils-octaves-ember-rogation.tex` lines 148–194. One Mass formulary serves both, *in Litaniis maioribus et minoribus*. Because that additional Mass does not constitute the Office of the day, its placement does not suppress the 1962 feria's formulary under RGMR 299; a separately occurring temporal day, such as the vigil of the Ascension, still supplies its own formulary. This distinction was checked in the controlling 1962 Missal's page image at artifact page 14, printed p. XVI, on 26 October 2026 and is not carried into an uncollated pre-1955 recension.

| Observance | Rule | Locus | Window, 2020–2120 |
| --- | --- | --- | --- |
| Greater Litanies | April 25; if Easter Sunday or Easter Monday falls on it, the following Tuesday | general rubric 80 | April 25, and Easter +2 in a transferred year |
| Lesser Litanies, the Rogation days | Monday, Tuesday and Wednesday before the Ascension: Easter +36, +37, +38 | general rubric 87 | April 30 – May 31, May 1 – June 1, May 2 – June 2 |
| Most Sacred Heart of Jesus | Easter +68, the Friday after the second Sunday after Pentecost | 1962 Missal, temporal cycle | June 1 – July 2 |

The transfer of the greater Litanies is computable because rubric 80 states its own condition and its own replacement day, unlike a territorial transfer. It occurs twice in the span, in 2038 and 2095, and in both the replacement day is Easter +2, the Tuesday in the octave of Easter; both are years in which April 25 is Easter Sunday or Easter Monday.

The Rogation days carry a discretion that is not computable and must never be inferred. Rubric 87 gives local Ordinaries the faculty of transferring them "to three other continuous days more suitable according to the diversity, custom or necessity of their regions." That is a genuine transfer of a temporal observance by local authority, and it stands with the territorial transfers of Universal Norms 7: state the universal assignment, and never compute an actual one. Where the Ascension itself is kept on a day other than Easter +39, the Rogation days are not recomputed here either.

The Sacred Heart offset is attested twice and the two agree: `40-temporale.tex` line 42 gives Easter +68 with the gloss "Friday after the second Sunday after Pentecost", and `calendar-inventory.md` line 167 gives +68 as a first-class feast. The gloss and the offset are the same day in every year of the span, Pentecost being Easter +49 and the second Sunday after it Easter +63.

### Two 1962 feasts assigned to a Sunday

General rubric 17 assigns four celebrations to a Sunday outright, and two of them have no ordinal position in the temporal cycle to be reached by, so they need a rule here of their own. Both are quoted from the Missal's own front matter at `src/claude/liturgy/roman-rite/1962/reference/assembling-the-mass/sections/10-the-day.tex` lines 65–80, and named in the calendar reference at `src/claude/liturgy/roman-rite/1962/reference/liturgical-calendar/sections/60-sanctoral.tex` lines 17 and 20.

| Celebration | Rule | Locus | Window, 2020–2120 |
| --- | --- | --- | --- |
| D. N. Iesu Christi Regis | The last Sunday of October | general rubric 17 d | October 25–31, always a Sunday |
| Sanctissimi Nominis Iesu | The Sunday falling January 2–5; where no Sunday falls in that span, January 2 | general rubric 17 a | January 2–5 |

The Holy Name is the only rule in this file whose result is not always the same weekday, and that is the rule and not a defect: in 43 of the 101 years from 2020 to 2120 no Sunday falls between January 2 and January 5, and in those years the feast is kept on January 2 whatever day that is. A rule stated as "the Sunday after the Circumcision" would be wrong in exactly those 43 years.

The **ferias from January 2 through January 5 in the 1962 Missal take the Mass of January 1**. This is the Missal's own date-keyed provision, not an inference from the preceding Sunday: printed p. 34 (artifact page 115) appoints that Mass with the Gloria and the Nativity preface, without the Creed and without the proper *Communicantes*. It governs every weekday in the span whether the Holy Name occupies its Sunday or whether no Sunday fell within the Christmas octave. It does not govern the Holy Name itself, any other feast that wins occurrence, or any pre-1955 recension; apply it as a 1962 ferial formulary reference and never as cross-recension borrowing.

The **ferias of Advent in the 1962 Missal end on December 23**. December 24 is the Vigil of the Nativity, a vigil of the first class that in occurrence takes the place of the Fourth Sunday of Advent and is preferred to any feast (general rubric 30 a, AAS 52 (1960) p. 601, `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-n-30`). It is therefore never a feria, and no ferial formulary reaches it, in any year. December 23 is unaffected: where it is a weekday with no Mass of its own, it is a feria of Advent and takes the Mass of the preceding Sunday. `tools/calendar-days check` holds both edges.

### The three postconciliar movables

The Universal Norms fix no dates; these three are assigned in the Missal's own temporal cycle, and the repository's tracked postconciliar calendar reference carries all three at `src/claude/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/reference/liturgical-calendar/sections/50-movable.tex` lines 56, 63 and 65, corroborated at that publication's `research/calendar-inventory.md` lines 66, 70 and 71.

| Celebration | Rule | Latin | Window, 2020–2120 |
| --- | --- | --- | --- |
| Most Sacred Heart of Jesus | Easter +68 | *Feria VI post dominicam secundam post Pentecosten* | June 1 – July 2, always a Friday |
| Immaculate Heart of the Blessed Virgin Mary | Easter +69 | *Sabbato post dominicam secundam post Pentecosten* | June 2 – July 3, always a Saturday |
| Blessed Virgin Mary, Mother of the Church | Easter +50 | The Monday after Pentecost | May 14 – June 14, always a Monday |

The Sacred Heart carries the same Easter +68 in both calendars, and the two rows are stated separately rather than shared. They are different books assigning the same day, and a single row would make one calendar's rule depend on the other's, so that correcting either would silently move both.

## Sunday Lectionary cycle A, B, C

The three-year cycle and its determination are fixed by the General Introduction to the Lectionary at no. 66.2 and its note: "The letter C designates a year whose number is divisible into three equal parts… Obviously each cycle runs in accord with the plan of the liturgical year, that is, it begins with the First Week of Advent, which falls in the preceding year of the civil calendar."

Let `Y` be the civil year in which the liturgical year **ends** — the year of its January through November, which is the year the Introduction numbers, not the year of its Advent. Then:

`Y mod 3 = 1` is Year A; `Y mod 3 = 2` is Year B; `Y mod 3 = 0` is Year C.

Equivalently, the cycle beginning at the First Sunday of Advent of civil year `y` is fixed by `(y + 1) mod 3`. The cycle changes at that Sunday and nowhere else, so one civil year normally carries the end of one cycle and the beginning of the next. Record both the letter and the exact interval it governs. The Introduction's own worked series — 1980 Year C, 1981 Year A, 1982 Year B, 1983 Year C — satisfies the same arithmetic.

| Liturgical year | Interval | `Y` | `Y mod 3` | Sunday cycle |
| --- | --- | ---: | ---: | --- |
| Advent 2023 – November 2024 | 2023-12-03 – 2024-11-30 | 2024 | 2 | B |
| Advent 2024 – November 2025 | 2024-12-01 – 2025-11-29 | 2025 | 0 | C |
| Advent 2025 – November 2026 | 2025-11-30 – 2026-11-28 | 2026 | 1 | A |
| Advent 2026 – November 2027 | 2026-11-29 – 2027-11-27 | 2027 | 2 | B |

Never infer the letter from civil-year parity, from the weekday cycle, from a January date, or from a neighbouring document. A celebration whose readings are not cycle-governed records `not applicable`, not a letter.

## Weekday Lectionary cycle I and II

The General Introduction to the Lectionary at no. 69.4 fixes it: "For the thirty-four weeks of Ordinary Time, the gospel readings are arranged in a single cycle, repeated each year. But the first reading is arranged in a two-year cycle and is thus read every other year. Year I is used during odd-numbered years; Year II, during even-numbered years." Its independence is equally express at no. 65: "neither series… depends on the other. The Order of Readings for Sundays and the solemnities of the Lord extends over three years; for weekdays, over two. Thus each runs its course independently of the other."

The weekday cycle is therefore keyed to the parity of the same `Y`: odd is Cycle I, even is Cycle II. It turns at the First Sunday of Advent together with the Sunday cycle and is otherwise **independent of it**.

The two cycles have periods 3 and 2, so their pairing repeats only every six years and neither ever determines the other. Year A falls with Cycle II in the year ending 2026 and with Cycle I in the year ending 2029:

| `Y` | 2024 | 2025 | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sunday | B | C | A | B | C | A | B | C | A |
| Weekday | II | I | II | I | II | I | II | I | II |

Never derive `I` or `II` from a Sunday letter, never carry a Sunday letter onto a weekday, and never assign a weekday cycle to a Sunday celebration. The weekday cycle governs the Ordinary Time ferial course alone: under the same Introduction at nos. 69.2 and 69.3, Lent has its own principles and the weekdays of Advent, Christmas Time, and Easter Time repeat the same readings each year. A weekday use of a Sunday or week formulary is a separate liturgical instance with its own independently resolved weekday Lectionary path.

## Postconciliar Ordinary Time numbering

Universal Norms 43 states that "thirty-three or thirty-four weeks remain in the yearly cycle," and Universal Norms 44 fixes the boundaries: Ordinary Time "begins on Monday after the Sunday following 6 January and continues until Tuesday before Ash Wednesday inclusive. It begins again on Monday after Pentecost and ends before Evening Prayer I of the First Sunday of Advent." The Missal and Lectionary nevertheless supply thirty-four formularies and thirty-four weekday weeks, so one week's material goes unused in a thirty-three-week year.

The rule for the unused week is not in the Norms but in the General Introduction to the Lectionary at nos. 103 and 104.3. No. 103 names the displacements: "some Sundays either belong to another season (the Sunday on which the feast of the Baptism of the Lord falls and Pentecost) or else are impeded by a solemnity that coincides with Sunday (for example, Holy Trinity or Christ the King)." No. 104.3 governs the resumption: "When there are thirty-four Sundays in Ordinary Time, the week to be used is the one that immediately follows the last week used before Lent. When there are thirty-three Sundays in Ordinary Time, the first week that would have been used after Pentecost is omitted, in order to reserve for the end of the year the eschatological texts that are assigned to the last two weeks." Its notes give the worked cases: six weeks before Lent puts the seventh week on the Monday after Pentecost, while five weeks before Lent puts the seventh week there and drops the sixth. Cite that locus, not the Norms, for the omission.

Ordinary Time weeks are Sunday-first and anchored at **both** ends, and the rule below is the same rule stated as arithmetic. Do not count forward from one anchor alone.

1. **Week I** is the week in which the Baptism of the Lord falls. Under the Introduction at no. 104.1 the Baptism "replaces the first Sunday in Ordinary Time," whose readings therefore begin on the Monday after the Sunday following January 6; and "when the feast of the Baptism of the Lord is celebrated on Monday because Epiphany has been celebrated on the Sunday, the readings of the First Week begin on Tuesday." Week I therefore never has a numbered Sunday, and there is no First Sunday in Ordinary Time.
2. Under no. 104.2 the Sunday after the Baptism is the Second Sunday and the rest are numbered consecutively to the Sunday before Lent, the week containing Ash Wednesday being "suspended after the Tuesday readings." Call that last pre-Lenten week `L`.
3. **Week XXXIV** is the week whose Sunday is Our Lord Jesus Christ, King of the Universe — the Sunday before the First Sunday of Advent — and it ends on the Saturday before Advent.
4. Ordinary Time resumes on the Monday after Pentecost. The **resumed week** `R` is the week whose Sunday is Pentecost, so that its weekdays are the first to resume:

   `R = 34 − (Sunday before Advent − Pentecost) ÷ 7 weeks`

5. `R = L + 1` gives thirty-four weeks and no omission. `R = L + 2` gives thirty-three: week `L + 1` **never occurs**. Its Missal formulary, its weekday Lectionary passages, and its numbered Sunday are omitted, not transferred, anticipated, or folded into an adjacent week, so that the final eschatological weeks keep their place. Record any permission actually used to join omitted weekday passages; do not assume one.
6. Solemnities occupy the Sunday of a numbered week without erasing it. The Sunday of week `R` is Pentecost; of `R + 1`, the Most Holy Trinity; of `R + 2`, the Most Holy Body and Blood of Christ where the competent authority transfers it to Sunday, and otherwise the numbered Ordinary Time Sunday; of week XXXIV, Christ the King. The weekdays of those weeks keep their numbers and their ferial Lectionary.

| Civil year | Baptism | `L` | Pentecost | `R` | Weeks | Omitted week | First numbered Sunday after Pentecost, U.S. |
| ---: | --- | ---: | --- | ---: | ---: | ---: | --- |
| 2024 | January 8 (Monday) | 6 | May 19 | 7 | 34 | none | June 9, week X |
| 2025 | January 12 | 8 | June 8 | 10 | 33 | 9 | June 29, week XIII |
| 2026 | January 11 | 6 | May 24 | 8 | 33 | 7 | June 14, week XI |
| 2027 | January 10 | 5 | May 16 | 7 | 33 | 6 | June 6, week X |
| 2028 | January 9 | 8 | June 4 | 9 | 34 | none | June 25, week XII |

The 2026 line is corroborated by the edition's own tracked occurrence record, which resolves Trinity to the Ninth and the Body and Blood of Christ to the Tenth Sunday's date and the Eleventh Sunday to 2026-06-14, and by the United States Conference's published calendar for that year.

### Identity mapping

For `PC-S28` through `PC-S59` the Ordinary Time Sunday number and the shared formulary owner are computable and independently checkable:

`Ordinary Time Sunday = parent number − 26`, and the owner directory is `temporal/shared/ordinary-time/weeks/NN` with `NN` that Sunday number written in two digits.

`PC-S26` (Most Holy Trinity) and `PC-S27` (Most Holy Body and Blood of Christ) are Solemnities of the Lord with their own formularies and owners; they consume no `weeks/NN` directory. `PC-S60` (Christ the King) likewise has its own formulary and owner. Weeks 01 and 34 have no numbered Sunday consumer. The parallel Lectionary-number check, target counts, keys, and slugs remain in [the postconciliar proper registry](postconciliar-propers-registry.md).

An identity whose week is omitted in a given year, or whose Sunday is replaced by a higher celebration, keeps its permanent identity and its source work. Absence in one civil year is an occurrence result, never a target disposition and never a renumbering.

## Postconciliar weekday series

Everything above fixes the year's Sundays and its movable anchors. This section fixes the days between them: which civil day each weekday of the Proper of Time falls on, which is what a ferial index has to be placed from and what nothing here stated. It adds no anchor and no new computus. Every run below is expressed as an offset from an anchor this file already fixes — the First Sunday of Advent, 25 December, the Baptism of the Lord, Ash Wednesday, Easter, Pentecost — and where a rule above already governs, it is referenced and not restated.

Three limits hold for the whole section and are stated once rather than repeated per season.

**Placement is not appointment.** The arithmetic here says which civil day a season's *n*th weekday falls on. It does not say which formulary or which readings the books appoint there; that is the Missal's and the *Ordo lectionum Missae*'s own arrangement, read from those books or not carried at all. Where the printed heading a series is keyed by has not been read in a witness held here, this file says so and the key grammar stays open. Placing entries under a grammar nobody has read would be inventing the book's arrangement, which is the same fault as inventing a date.

**Placement is not precedence.** A weekday position is placed on its date whether or not a solemnity, a feast or a memorial occupies it. Which celebration is kept is decided afterwards by the Table of Liturgical Days at Universal Norms 59–60, which this file does not carry and which is transcribed for this calendar at `src/sources/calendars/postconciliar/rubrics.yaml`. The three tiers of weekday the Norms distinguish at no. 16 — Ash Wednesday and Monday to Thursday of Holy Week; 17 to 24 December and every weekday of Lent; every other weekday — are a ranking and not a placement, and are used below only where they band a run's days by date.

**A position the year never reaches is unplaced, never renumbered.** Every season below has more weekday positions in the books than some years have days to hold them, and each surplus resolves the same way as the omitted Ordinary Time week at no. 5 above: the position simply does not occur that year. It is not anticipated onto an earlier day, folded into a neighbouring week, or renumbered. Where a position is lost the loss is recorded as an occurrence result.

Every count and window below was recomputed from the Gregorian computus across 2020–2120 before being written down, on the same footing as the Ember and Litany windows.

### Advent

Advent's weekdays run from the Monday after the First Sunday of Advent to 24 December, the season ending before Evening Prayer I of the Nativity (Universal Norms 39–42). They fall in two runs, and the season's own articles divide them: the weekdays from 17 to 24 December inclusive are ordered in a more direct way to preparing for the Nativity of the Lord. The same date band is the operative one in the Norms' own ranking: no. 16 b bands *feriae Adventus, a die 17 ad diem 24 decembris inclusive* with the weekdays of Lent above every obligatory memorial, and the table at no. 59 keeps that band at place 9 while Advent's weekdays to 16 December inclusive stand at place 13. So 17 December is the boundary in the season's own articles and in the table alike, and it is a fixed civil date in every year.

| Run | Days it covers | Positions | Held, 2020–2120 | Locus |
| --- | --- | ---: | --- | --- |
| Week-keyed | the Monday after the First Sunday of Advent (28 November – 4 December) to 16 December | 17 | 12 to 17 | Universal Norms 39–42; 59 table 13; *Ordo lectionum Missae* nn. 175–191 |
| Date-keyed | 17 to 24 December | 8 | 6 or 7 | Universal Norms 39–42; 16 b; 59 table 9; *Ordo lectionum Missae* nn. 193–200 |

The week-keyed run holds the Monday through Saturday of the first and second weeks of Advent and the Monday through **Friday** of the third: seventeen positions, not eighteen. The Order of Readings prints no Saturday in its third week of Advent, the week's series ending at its Friday, and each of that week's five days carries a printed rubric sending the day to the 17 or 18 December formulary where it falls on one of those dates and omitting the rest of the week's numbers with it. A count of six weekdays a week would invent a day the book does not print.

It has no fourth week either: the Fourth Sunday of Advent falls 18 to 24 December, so its weekdays lie wholly inside the date-keyed run, and in no year of the span does a weekday of the fourth week fall on or before 16 December. Every position the week-keyed run loses is one of the third week's — the second week's Saturday falls 10 to 16 December and is always held, while the third week's Monday falls 12 to 18 December and is not. The third week loses no position in 15 years of the span, one in 15, two in 15, three in 14, four in 14, and all five in 28, the last being the years in which the Third Sunday of Advent falls on 16 or 17 December. The date-keyed run loses at least one of its eight positions to a Sunday in every year, the Fourth Sunday of Advent always falling inside it; in the 14 years of the span in which 17 December is itself a Sunday the Third Sunday falls inside it as well and only six positions are held.

**Read in the Order of Readings; still unread in the Missal.** The two runs' *key grammar* — the first run keyed by week and weekday, the second by civil date — was read on 20 August 2026 in the *Ordo lectionum Missae*, editio typica altera 1981, in rendered page images at 200 dpi of the artifact `internet-archive-scan-pdf-ed4bc14e`, in the Advent weekday block at artifact pages 155–167, printed pages 101–113, marginal nn. 175–201, of which the pages actually opened are listed in *Sources and open points* below. The book heads its first three Advent weekday series by the week and the weekday within it and its next eight by the civil date under a heading naming the band 17 to 24 December, the last of them the morning Mass of 24 December; and its own acclamation formulary for the earlier run is headed for the weekdays of Advent as far as 16 December, which is the same boundary the Norms band at nos. 16 b and 59. The 16 December boundary and the two grammars are therefore the book's own and not an inference from the Norms, which band the days and do not head a formulary.

What that settles is the arrangement of the **Order of Readings**, which is exactly what the entries keyed to these runs carry: Lectionary citations, and no oration, antiphon or printed heading. It settles nothing about the **Missal's Proper of Time**, which this repository holds in no witness and which no lane has read: how the Missal heads these same days, and whether its third week of Advent prints a Saturday formulary at all, is unknown here, and the two books are not to be assumed to agree. A day's orations and antiphons are absent from these entries for the same reason.

The standing rule is unchanged and still governs every series whose headings have not been read: placing entries under a grammar nobody has read would be inventing the book's arrangement, which is the same fault as inventing a date.

### Christmas Time

Christmas Time runs from Evening Prayer I of the Nativity to the Baptism of the Lord inclusive (Universal Norms 32–38, with the transferred-Epiphany case governed by the Missal's own rubric at the Baptism and by the General Introduction at no. 104.1, both already carried above). Its weekdays fall in two runs with the Epiphany between them, and the second run's own terminus is stated by the Missal rather than by a date.

| Run | Days it covers | Positions | Held, 2020–2120 | Locus |
| --- | --- | ---: | --- | --- |
| Days within the Octave of the Nativity | 29, 30 and 31 December | 3 | 2 or 3 | Universal Norms 35; 59 table 9; *Ordo lectionum Missae* nn. 202–204 |
| Weekdays of Christmas Time | 2 January to the Saturday before the Baptism of the Lord | the year's own: 4 to 10 | — | Universal Norms 32–38; 59 table 13; the Missal's heading *In feriis temporis Nativitatis a die 2 ianuarii usque ad sabbatum ante festum Baptismatis Domini*; *Ordo lectionum Missae* nn. 205–217 |

The octave's other days are not weekday positions and are placed elsewhere: 26, 27 and 28 December carry the three feasts the General Roman Calendar inscribes on them, 1 January is the octave day, and the Sunday within the octave is the Holy Family under Universal Norms 6, already fixed above. So the octave contributes exactly three weekday positions, and each of 29, 30 and 31 December is a Sunday — and therefore unheld — in 14 of the 101 years. The 30 December position is also omitted in the 15 years in which the Holy Family occupies that date under Universal Norms 35 a.

The second run's window is the Missal's own, not a date range: *from 2 January to the Saturday before the feast of the Baptism of the Lord*. That Saturday falls 6 to 12 January where the Epiphany keeps 6 January, and 7 to 12 January where it is transferred. Under the 6 January form the run holds four to ten positions and the Epiphany itself divides it, leaving nought to six weekdays between the Epiphany and the Baptism; under the transferred form it holds five to ten, and the days between the Epiphany and the Baptism are six or none — none in the 29 years of the span in which the Epiphany Sunday falls on 7 or 8 January and the Baptism is the following Monday.

**The same reading, and the same limit.** The reading of 20 August 2026 recorded in the Advent section covered this season too, in the Christmas Time weekday block at artifact pages 169–177, printed pages 115–123, marginal nn. 202–218 of the same artifact, with the same list of pages opened below. The book heads the three days within the octave by their civil date and by their place in the octave; heads 2 to 5 January by civil date; heads a further six series both by the civil dates 7 to 12 January and as the weekdays after the Epiphany; and prints between them two more date-headed days, 6 and 7 January, each restricted by its own rubric to the regions in which the Epiphany is kept on the Sunday falling on 7 or 8 January. Its acclamation formularies divide the season at the Epiphany in the same way. As in Advent, this settles the arrangement of the Order of Readings and nothing about the Missal's Proper of Time, which is held in no witness here.

**Choose no territorial branch; apply the Norms' own fallback.** The Order of Readings determines the transferred-Epiphany run. Universal Norms 35 a independently determines the Holy Family's date when no Sunday falls within the Christmas octave.

*The transferred Epiphany.* Universal Norms 7 makes the transfer a decision of the competent authority and never a computation, the rule at the head of this file already forbids computing one, and nothing below chooses a branch: both are emitted tagged with the option they hold under, exactly as the Epiphany and the Baptism themselves are emitted. What the books do with these weekdays when the transfer has been made was the open point, and the Order of Readings answers it in two printed rubrics read in the same page images. At 2 January it directs that where the Epiphany is kept on the Sunday falling 2 to 8 January, the readings proposed for the days 7 to 12 January are taken after the Epiphany and the date-headed days that would have followed are omitted. At the head of the 7 to 12 January run it directs that those readings serve the days following the Epiphany even where it has been transferred to a Sunday, as far as the following Saturday, and that from the Monday after the Sunday on which the Baptism of the Lord is kept the readings of Ordinary Time begin, whatever remains of the run being omitted.

So under the transferred form that run hangs from the Epiphany Sunday and not from the civil date. Where that Sunday falls 2 to 6 January, the six days after it take the six entries in order and end on the Saturday before the Baptism, which is the Sunday after 6 January; where it falls on 7 or 8 January the Baptism is the next day, and the run is not reached at all — which is why the transferred form holds five to ten positions and the fixed form four to ten. The two date-headed days restricted to the transferred regions fill 6 January where the Epiphany Sunday is 7 or 8 January, in 29 years of the span, and 7 January where it is 8 January, in 15. This is still the Lectionary's arrangement only: what the Missal appoints on these days under either branch is stated by no witness held here, and a rule for the orations may not be read out of the readings.

*Where no Sunday falls within the octave.* In 15 of the 101 years 25 December is itself a Sunday, so no Sunday falls within the octave. Universal Norms 35 a appoints the Holy Family on 30 December in that case. The approved English Norms were read in the Bishops' Conference of England and Wales Liturgy Office PDF, artifact and printed page 9, on 26 October 2026; its 16-page bytes have SHA-256 `fb8496d841797d11f886bf50fc1b3b16f744695f2a11c030b2de6bb08afb35a6`. The Holy Family is therefore placed on that date, and the 30 December weekday position is not placed there. This is the postconciliar Norms' own fallback, not a rule for the 1962 or pre-1955 calendar.

### Lent and Holy Week

Lent runs from Ash Wednesday to the Mass of the Lord's Supper exclusive, its Sundays are the First to the Fifth, and the sixth Sunday is Palm Sunday of the Passion of the Lord, which opens Holy Week (Universal Norms 27–31). Ash Wednesday and the First Sunday of Lent are already fixed above — Ash Wednesday in the table of movable anchors, the First Sunday of Lent in the Ember table — and every position below is an offset from one of them or from Easter.

| Run | Days it covers | Positions | Held, 2020–2120 | Locus |
| --- | --- | ---: | --- | --- |
| Ash Wednesday and the days after it | Ash Wednesday and the three days following, Easter −46 to −43 | 4 | all | Universal Norms 27–31; 59 tables 2 and 9 |
| Weeks 1 to 5 | the Monday to the Saturday of each week, the week's Sunday +1 to +6 | 30 | all | Universal Norms 27–31; 59 table 9 |
| Holy Week | Monday, Tuesday and Wednesday, Easter −6, −5 and −4 | 3 | all | Universal Norms 27–31; 59 table 2 |

The Sunday of Lent week *N* is the First Sunday of Lent + 7(*N* − 1), so the weekday positions of week *N* are that Sunday + 1 through + 6, and the fifth week's Saturday is Easter −8, the day before Palm Sunday. Nothing is ever lost here: the three runs tile the season's weekdays exactly, and no weekday of Lent or Holy Week can fall on a Sunday.

Thursday of Holy Week is not a weekday position of this series. Universal Norms 19 begins the Paschal Triduum at the evening Mass of the Lord's Supper, so the day carries two Masses of its own — the Chrism Mass in the morning and the Mass of the Lord's Supper in the evening — each keyed in the calendar index and classified in that calendar's rubrics, and a ferial position placed on it would invent a third. Good Friday and Holy Saturday are Triduum days and are likewise not weekday positions.

### Easter Time

Easter Time is the fifty days from Easter Sunday to Pentecost; its Sundays are the Second to the Seventh of Easter, and its first eight days are the Octave of Easter, celebrated as solemnities of the Lord (Universal Norms 22–26). The Sunday of Easter week *N* is Easter + 7(*N* − 1), the Second Sunday of Easter being the octave day at Easter +7.

| Run | Days it covers | Positions | Held, 2020–2120 | Locus |
| --- | --- | ---: | --- | --- |
| Octave of Easter | Monday to Saturday, Easter +1 to +6 | 6 | all | Universal Norms 22–26; 59 table 2 |
| Weeks 2 to 7 | the Monday to the Saturday of each week, Easter +7(*N* − 1) +1 to +6 | 36 | all | Universal Norms 22–26; 59 table 13 |

The second run therefore covers Easter +8 to Easter +48, and those are exactly the two ends the Norms' table states independently for the ordinary weekdays of Easter Time — "from the Monday after the Octave of Easter to the Saturday before Pentecost inclusive" — Pentecost being Easter +49. The agreement of the arithmetic with the table's own words is the check on this run; neither is derived from the other.

The Ascension is Easter +39, the Thursday of the sixth week, in its Thursday form, and Easter +42, the Seventh Sunday of Easter, where the competent authority has actually transferred it. That fork is never computed. The Thursday position of week 6 exists under both branches and is occupied by the Ascension under one of them; the Seventh Sunday is not a weekday position under either. Emit both tagged, as the anchors above require, and never choose.

### Ordinary Time

The Sunday numbering, the two anchors, the resumed week `R`, the last week before Lent `L`, and the omission of week `L + 1` in a thirty-three-week year are stated above and are not restated. What follows is only where those weeks' weekdays fall and which positions a year does not reach.

Ordinary Time's weeks are Sunday-first, so the weekday positions of week *N* are that week's Sunday + 1 through + 6, with three consequences the numbering above already fixes:

1. **Week I has no Sunday**, and its weekdays begin on the Monday after the Sunday following 6 January, or on the Tuesday where the Baptism of the Lord is celebrated on that Monday. Under no. 104.1 of the General Introduction, quoted above, week I therefore holds six weekday positions, and five where the Baptism is that Monday — which is possible only where the Epiphany has actually been transferred to a Sunday and that Sunday falls on 7 or 8 January, in 29 of the 101 years of the span. Whether it has been transferred is never computed, so week I's opening day is emitted under both branches and chosen under neither.
2. **Week `L` is cut short by Ash Wednesday.** Under no. 104.2 its readings are suspended after the Tuesday, so week `L` holds its Monday and Tuesday positions and its Wednesday to Saturday positions are never reached — four positions lost in every year, whatever the week count.
3. **Week `L + 1` in a thirty-three-week year is omitted entire**, its six weekday positions with it, under no. 104.3.

So a thirty-three-week year never reaches ten of the season's 204 weekday positions and a thirty-four-week year never reaches four; 69 of the 101 years of the span are thirty-three-week years. The repository's own tracked postconciliar calendar reference states the same two figures at `src/claude/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/reference/liturgical-calendar/sections/60-ordinary-time.tex`, arrived at from the Lectionary's side rather than from the computus, and the two agree. The four lost to week `L` are regularly forgotten; a count that reports six lost in a short year has counted the omitted week alone.

The second run's weeks `R` through XXXIV keep six positions each, and week XXXIV's Saturday is the Saturday before the First Sunday of Advent, which is where Ordinary Time and the liturgical year end. The weekdays of the weeks whose Sundays are Pentecost, the Most Holy Trinity, the Body and Blood of Christ where it is transferred to Sunday, and Christ the King keep their own numbers and their ferial Lectionary, as no. 6 of the numbering above already states.

Two things this section does not decide for Ordinary Time. The weekday cycle numeral I or II is fixed above and is confined to this season's ferial course; it is never carried onto a weekday of any other season, where the General Introduction at nos. 69.2 and 69.3 makes the readings annual. And which formulary or which orations a weekday of Ordinary Time takes is not a placement question at all: the Missal prints no formulary for the day, the Instruction at no. 363 gives the orations of the preceding Sunday beside alternatives that may be taken, and that is an ordered permission recorded in this calendar's `rubrics.yaml`, never an appointment derived here.

## 1962 Sunday computation

The 1962 temporal Sundays are likewise anchored at both ends of the after-Pentecost run.

- **Sundays after Epiphany** run from the Sunday following January 6 to the Sunday before Septuagesima. Their count `E` ranges from one to six. The first always occurs and carries the Feast of the Holy Family, because January 7 through 13 always contains exactly one Sunday.
- **Sundays after Pentecost** run from Trinity Sunday, which is the first, to the Sunday before the First Sunday of Advent, which is the last. Their count `P` ranges from twenty-three to twenty-eight by computation; the rubric quoted below enumerates only the twenty-five through twenty-eight cases expressly.
- The Missal prints twenty-four formularies after Pentecost, and the **last Sunday after Pentecost always uses the twenty-fourth formulary**. Where `P` exceeds twenty-four, `P − 24` formularies of the unused Sundays after Epiphany are resumed between the twenty-third and that last Sunday, as the Missal directs.
- Because `P − 24` never exceeds four, only the Third through Sixth Sundays after Epiphany are ever resumed. These are the `64` through `67` catalog identities in the 1962 proper-guide profile, each a complete, separately sourced formulary that joins the Epiphany orations, Epistle, and Gospel to the chants appointed for resumed use.
- The 1960 general rubrics enumerate the arrangement directly: with twenty-five Sundays the twenty-fourth place takes the Sixth after Epiphany; with twenty-six, the Fifth then the Sixth; with twenty-seven, the Fourth, Fifth, and Sixth; with twenty-eight, the Third through the Sixth. The formulary numbered twenty-fourth after Pentecost is always kept for the last place, and any Mass for which no place is found is omitted. The resumed Masses are therefore taken from the highest unused ordinal downward, and it is the lowest unused ordinal that is dropped.
- This enumeration is a **nominal fixed-slot map**. Resolve it before occurrence: n. 18 states which inscribed formulary the twenty-fourth, twenty-fifth, twenty-sixth, and twenty-seventh Sunday *will be*. A feast that wins occurrence in one of those slots displaces that slot's nominal Sunday under nn. 14 and 16; it does not compress the later resumed formularies into earlier available Sundays. Thus in 2008 the nominal map is Third, Fourth, Fifth, Sixth after Epiphany on October 26, November 2, 9, and 16. Christ the King displaces the Third on October 26, and the Lateran dedication displaces the Fifth on November 9; the Fourth and Sixth remain in their own slots. The 1962 Missal's alphabetical index expressly places the Lateran dedication under *Festa Domini*, resolving its line-14 precedence over a II-class Sunday.
- Keep computation and occurrence as separate recorded layers: `slot`, `nominal_formulary`, `winner`, `displaced`, `commemorated`, and `verification`. A nominal result is not a dated occurrence witness. Apply the competent universal and proper calendar after the slot map, preserve unresolved local overlays, and do not claim dated-Ordo verification unless a competent dated Ordo was actually checked.
- Over 1900–2100 the unused Epiphany surplus `(6 − E) − max(P − 24, 0)` is always zero or one, so at most one unused Epiphany formulary is dropped and the resumable set is exactly the Third through Sixth. The unplaced Twenty-third after Pentecost in a `P = 23` year is a separate matter, not an unused Epiphany formulary. Read the rubric in the identified 1962 Missal or the Latin *Rubricae generales* and cite that locus in the leaf; the English witness used here is a specialist transcription, not an official edition, and it carries at least one demonstrable error elsewhere in the same text.
- When `P = 23`, the last nominal slot takes the Twenty-fourth-and-last formulary and the Twenty-third has no separate Sunday slot. The final sentence of general rubric 18 requires the formulary numbered XXIV to occupy the last place always; its wording is not conditional on the preceding enumeration of surplus Epiphany insertions. Do not anticipate or resume XXIII elsewhere. This source-grounded interpretation supersedes the former `P = 23` hold following a fresh page-image reading and independent review on 12 November 2026; it is a nominal assignment, not dated-Ordo verification or a ruling about a particular calendar.

| Civil year | `E` | `P` | Unused after Epiphany | Resumption slots |
| ---: | ---: | ---: | ---: | ---: |
| 2024 | 3 | 27 | 3 | 3 |
| 2025 | 5 | 24 | 1 | 0 |
| 2026 | 3 | 26 | 3 | 2 |
| 2027 | 2 | 27 | 4 | 3 |
| 2028 | 5 | 25 | 1 | 1 |

The 1962 system has no Lectionary cycle: formulary and readings are appointed together and repeat annually. Never import an A/B/C or I/II label into a 1962 record, and never project a postconciliar week number, season boundary, or Ordinary Time term onto the 1962 calendar or the reverse.

## Recording and gates

Every dated instance record states the computed anchors it used, the dated official witness that confirmed them, the resolved Sunday cycle with its exact interval, the independently resolved weekday cycle where applicable, and any unresolved territorial or proper-calendar overlay. Before publishing a dated occurrence, verify that:

- the liturgical-year boundary, not a civil-year boundary, fixed the cycle letter, and the weekday numeral was resolved independently;
- the Ordinary Time week number agrees with both anchors and any omitted week is recorded as omitted rather than shifted;
- a weekday position the year's arithmetic never reaches was recorded as unplaced rather than anticipated, folded into a neighbouring week, or renumbered; a weekday series whose printed key grammar has not been read in a witness was left unkeyed rather than keyed by inference; and a grammar read in one book was recorded as that book's and not carried over to another's, the Order of Readings and the Missal's Proper of Time being separately read or separately open;
- a territorial transfer is carried by an actual competent decision, not by arithmetic;
- the computed result agrees with the competent calendar or Ordo, or the disagreement is recorded and publication fails closed; and
- no other guidance file, registry, or publication restates these rules in a form that can drift from this one;
- any feast collision was applied after, and without rewriting, the nominal fixed-slot map;
- a `P = 23` year assigned XXIV to its last nominal Sunday before occurrence, without a competing or anticipated XXIII, while an unresolved proper-calendar overlay remained unresolved; and
- a Rogation day was published on its universal assignment only, with any actual transfer under general rubric 87 carried by the Ordinary's decision rather than by arithmetic.

## Sources and open points

These rules were checked on 25 July 2026 against the bishops' approved English [Universal Norms on the Liturgical Year and the Calendar](https://www.liturgyoffice.org.uk/Resources/GIRM/Documents/GNLY.pdf), especially nos. 6, 7, 37, 38, 40, 43, and 44; the approved [General Introduction to the Lectionary](https://www.liturgyoffice.org.uk/Resources/GIRM/Documents/Lectionary.pdf), especially nos. 65, 66, 67, 69, 103, and 104 with their notes; the Holy See's [General Instruction of the Roman Missal](https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20030317_ordinamento-messale_en.html); and Paul VI's [*Mysterii Paschalis*](https://www.vatican.va/content/paul-vi/la/motu_proprio/documents/hf_p-vi_motu-proprio_19690214_mysterii-paschalis.html). Every worked table was recomputed from the Gregorian computus and cross-checked against the United States Conference's published annual calendars, the Bishops' Conference of England and Wales [table of movable feasts](https://www.liturgyoffice.org.uk/Calendar/Info/moveable.shtml), and the repository's own tracked calendar references and dated occurrence records. The 1962 arrangement was checked against *Rubricae generales* n. 18 in the [1962 typical Missal](https://media.churchmusicassociation.org/pdf/missale62.pdf) and in [*Acta Apostolicae Sedis* 52 (1960)](https://www.vatican.va/archive/aas/documents/AAS-52-1960-ocr.pdf), pp. 599–600; the Missal's corrected `XXVII` controls over the Acta's facial `XVII` misprint.

The Ember Days, the two Litanies and the Sacred Heart were established on 31 July 2026 from the repository's own tracked 1962 calendar references rather than from any general knowledge of the liturgical year: the Missal's front-matter note *De anno et eius partibus* and general rubrics 19, 24 b, 80 and 87 as quoted in `src/claude/liturgy/roman-rite/1962/reference/liturgical-calendar/sections/30-vigils-octaves-ember-rogation.tex` and `.../20-temporal-cycle.tex`, the offsets tabulated in `.../research/calendar-inventory.md`, and the temporal table at `src/gpt/liturgy/roman-rite/1962/reference/liturgical-calendar/sections/40-temporale.tex`. Every window above was recomputed from the Gregorian computus across 2020–2120 before being written down.

The January 2–5 ferial provision above was established on 20 August 2026 from the page image of printed p. 34, artifact page 115, in `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`. The inspected 82,815,941-byte artifact matched its registered SHA-256 `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`; the image, rather than its optical text layer, controlled the reading.

The postconciliar weekday series were established on 20 August 2026 from the Universal Norms as transcribed in this repository's own tracked postconciliar calendar reference and calendar rubrics rather than from any general knowledge of the Proper of Time: nos. 16, 22–26, 27–31, 32–38, 39–42 and the table at no. 59 as quoted in `src/claude/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/reference/liturgical-calendar/sections/10-year.tex`, `.../20-ranks.tex` and `.../30-table.tex`, and as carried row by row at `src/sources/calendars/postconciliar/rubrics.yaml`; the Missal's heading *In feriis temporis Nativitatis a die 2 ianuarii usque ad sabbatum ante festum Baptismatis Domini* and its rubric at the Baptism, both quoted from the *editio typica tertia* in `.../10-year.tex`; and the General Introduction at nos. 69.2, 69.3, 103 and 104, already cited above. The Norms behind all of this were inspected complete for that reference and are registered at `passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`, artifact pages 64–71, verified 23 July 2026. Every count and window in that section was recomputed from the Gregorian computus across 2020–2120 before being written down.

Four open points belonged to it when it was written. Three of them concerned the key grammar of the Advent and Christmas Time runs and the disposition of the second Christmas Time run where the Epiphany has been transferred, and they are closed **for the Order of Readings and for it alone**, by a reading made on 20 August 2026 in rendered page images at 200 dpi — never in the optical text layer — of the *Ordo lectionum Missae*, editio typica altera 1981, artifact `artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`. The artifact pages opened and read were 155, 157, 158, 160, 161, 162, 163, 164, 166 for Advent and 169, 171, 172, 173, 174, 175, 176 for Christmas Time, covering marginal nn. 175–201 and 202–218; the book's arabic pagination runs 54 behind its artifact pages. Nothing of the book's expression was taken: what was read is how it heads and orders these days, and the headings, rubrics and readings themselves stay in the restricted artifact. No passage record was minted for these loci, and minting them is outstanding work that belongs to the sources tree rather than to this file.

What is closed is closed narrowly. The Order of Readings' own arrangement is established: the Advent weekday series keyed by week and weekday to 16 December and by civil date from 17 to 24 December, with five weekdays and not six in the third week; the Christmas Time series keyed by civil date, 29 to 31 December and 2 January onward; and, where the Epiphany is transferred, the run of six after it hanging from that Sunday, with the two date-headed days restricted by rubric to 6 and 7 January. The **Missal's Proper of Time** was not read, is held in no witness here, and remains open on every one of those points: how it heads these days, what it appoints on them, and whether its own third week of Advent prints a Saturday. Universal Norms 7 still forbids computing a transfer, and both Epiphany branches are emitted tagged and neither chosen. The fourth point was closed on 26 October 2026 by the page-image reading of Universal Norms 35 a recorded in the Christmas Time section: the Holy Family occupies 30 December when no Sunday falls within the octave, and that date has no weekday position.

Record these limits in any leaf that relies on them. Two open points belong to the section just cited: the act that moved the September Ember week from the Exaltation of the Holy Cross to the third Sunday of September is not identified in any witness tracked here, so that rule rests on the 1962 typical edition's wording alone; and a transfer of the Rogation days under general rubric 87 is a local decision that is never computed, so a published Rogation date is the universal assignment and nothing more. No official ecclesiastical statement of the Easter computus was located; the rule above follows the [United States Naval Observatory](https://aa.usno.navy.mil/faq/easter) account of the ecclesiastical equinox and tabular full moon, which is authoritative for the computation but not a Church text. No quotable locus was found for the universal Thursday placement of the Body and Blood of Christ, which comes from the General Roman Calendar itself rather than from an article of the Norms. The 1962 occurrence layer uses general rubrics nn. 14, 16, 17(d), and the table at n. 91; the typical Missal's final alphabetical index expressly includes *Dedicatio Archibasilicae Ssmi Salvatoris, 9 novembris* under *Festa Domini*. The former `P = 23` hold is superseded by the 12 November 2026 interpretation above. Its controlling evidence is RG 18 on artifact page 10 of the hash-bound 1962 facsimile, whose final always-last direction was independently read with the temporal note on printed p. 417 and the XXIV-and-last heading on p. 422. The separate [St John's Bulletin for November 2011](https://fsspx.ie/sites/default/files/documents/sjb_2011_november.pdf), printed p. 4, corroborates the short sequence XXII, Last Sunday, Advent on 13, 20 and 27 November; it does not expressly name XXIV or supply universal legislative authority. The changed ruling is an interpretation of the controlling Missal, not a claim to have found an expressly enumerated twenty-three-Sunday enactment.
