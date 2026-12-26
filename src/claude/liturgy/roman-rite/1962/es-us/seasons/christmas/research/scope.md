# Scope: U.S. Spanish handbook, Christmas season, 1962 Roman Rite

Leaf: `src/claude/liturgy/roman-rite/1962/es-us/seasons/christmas`
(document `liturgy/roman-rite/1962/es-us/seasons/christmas`, es-US).

## 1. Subject and window

The Christmas season of the 1962 Roman Rite under the 1960 *Codex Rubricarum*,
from I Vespers of the Nativity (24 December) through None of 5 January, which is
where the books end the *tempus Nativitatis* (RG 72 b). The Epiphany and its time are
outside, as are the Holy Family (first Sunday after the Epiphany, RG 17 b) and the
Commemoration of the Baptism on 13 January; the handbook names both as beyond its span.

The body is written by fixed date. The year-variable cases (a Sunday between 26 and
31 December; Christmas on a Sunday; the Holy Name on a Sunday between 2 and 5 January
or on 2 January; a Saturday between 2 and 5 January; 1 January on a Saturday or
Monday) are given as rules in section 20 and at each date of appendix A. The 2026-2027
civil year is worked as an example only in the scope appendix (95).

Terms: *tiempo de Navidad* is RG 72's *tempus natalicium* (to 13 January); *tiempo de
la Natividad* is the *tempus Nativitatis* (to None of 5 January); *tiempo de la
Epifanía* is the *tempus Epiphaniae* (from I Vespers of the Epiphany to 13 January).

Reader: an adult U.S. Hispanic Catholic who attends, or wants to attend, the 1962
Mass. Address is *ustedes* throughout; no *vosotros* outside Torres Amat's own
words.

## 2. Architecture

The English counterpart's architecture is kept: the same three parts (the mystery;
how to keep the twelve days; day by day), the same chapters in the same order and
roles, and the same four apparatus sections (daily readings, prayers, scope,
references). File names, headings and every sentence are the handbook's own
Spanish. No section was added, dropped or reordered.

| Spanish file | role |
|---|---|
| 05-al-lector | to the reader |
| 10-el-nacimiento-de-la-cabeza, 12-historia, 14-los-companeros | part I, the mystery |
| 20-una-regla-para-los-doce-dias … 29-enfermos-dolientes-y-solos | part II, keeping the days |
| 30-la-noche-santa … 39-hacia-la-epifania | part III, day by day |
| 90-lecturas-diarias, 92-oraciones | apparatus: readings, prayers |
| 95-alcance | scope appendix |
| 99-referencias | references |

## 3. Text policy (es-US profile)

- No lawful public-domain Spanish 1962 hand missal is held, so no Spanish Mass text
  is printed. Mass parts are named by Latin incipit; readings by citation.
- Latin prayers printed in full come only from public-domain witnesses (editorial
  projections for the collects; Pustet 1888 for Office texts; the 1889 Baltimore
  manual for the Te Deum), each with a Spanish explanation that is not a text for
  vocal prayer.
- Scripture in Spanish: Torres Amat (Barcelona 1883), with the standing notice that
  it is a study text, not the text proclaimed at Mass (05-al-lector, 90, 95).
- Fathers: own renderings from the Latin, labelled; Luis de León in his own Spanish.
- No *Misal Romano*, *Leccionario* or *Liturgia de las Horas* Spanish text is printed
  or paraphrased. No English translation is rendered into Spanish.

## 4. Calendar verification

Run on 2026-12-16 from the checkout root:
`tools/calendar-days --calendar roman-1962 --date <date> --plain day`, for each date
2026-12-24 to 2027-01-05. Results, with the handbook's reading of them against the
rubrics and the Missal:

| date | tool | handbook | ground |
|---|---|---|---|
| Thu 24 Dec | vigil-nativity-lord | Vigil, I class | RG 30; Missal |
| Fri 25 Dec | nativitate-domini-octave | Nativity, I class with octave | Missal |
| Sat 26 Dec | second-day … s-stephani | St Stephen, II class, comm. octave | RG 68 a; Missal |
| Sun 27 Dec | Sunday within octave + St John, "unranked: more than one candidate" | Sunday within the octave, comm. St John | RG 69; RG 111 b; Missal ("commemoratio occurrentis festi II classis … non vero octavae") |
| Mon 28 Dec | fourth-day … ss-innocentium | Holy Innocents, II class, comm. octave | RG 68 c; Missal |
| Tue 29 Dec | fifth day + comm. St Thomas, unranked | V day, comm. St Thomas | RG 68 d; Variationes 5 h; Missal |
| Wed 30 Dec | sixth-day-within-octave | VI day | Missal |
| Thu 31 Dec | seventh day + comm. St Silvester, unranked | VII day, comm. St Silvester | RG 68 e; Variationes 5 i; Missal |
| Fri 1 Jan | octava-nativitatis-domini | Octave day, I class | RG 67; Variationes 6 a, 12 a |
| Sat 2 Jan | "a feria here takes octava-nativitatis-domini" | St Mary on Saturday (Mass *Vultum tuum*), subject to the local Ordo | RG 26, RG 78; Missal (Saturday Mass II); Variationes 22 |
| Sun 3 Jan | most-holy-name-of-jesus | Holy Name, II class | RG 17 a |
| Mon 4 Jan | feria takes the octave-day Mass | feria; Mass of 1 January without Creed or proper Communicantes | Variationes 22; RGMR 484 |
| Tue 5 Jan | feria + comm. St Telesphorus | feria, comm. St Telesphorus | Missal; Variationes 22 |

The tool's own notice ("Computed, not celebrated … a finding aid only") is reflected
in the handbook: the fixed-date table in 20 and the worked table in 95 send the reader
to the diocesan calendar and the Ordo.

The year-variable rules in section 20 were worked out from RG 17 a, 26, 69, 78 and 111
for each weekday of 25 December, then spot-checked on 2026-12-16 with the same tool
for other years:

| date | tool | rule it confirms |
|---|---|---|
| 2022-12-26 | St Stephen; "25 December is a Sunday" (no Sunday within the octave) | Christmas on a Sunday: no Sunday within the octave |
| 2022-12-31 | VII day + comm. St Silvester | same |
| 2023-01-02 | Holy Name | Christmas on a Sunday: Holy Name on 2 January |
| 2024-12-29 | Sunday within the octave + St Thomas candidate | Sunday on 29 December |
| 2025-01-04 | feria takes the octave-day Mass (a Saturday) | Saturday 2-5 January: St Mary by RG 78, per the Ordo |
| 2025-01-05 | Holy Name + comm. St Telesphorus | Holy Name on a Sunday 2-5 January |
| 2029-12-30 | Sunday within the octave | Christmas on a Tuesday |
| 2030-01-02 | Holy Name | Christmas on a Tuesday: no Sunday 2-5 January |
| 2030-01-05 | feria + comm. St Telesphorus (a Saturday) | Saturday 5 January |
| 2020-12-27 | Sunday within the octave + St John | Sunday on 27 December: St John as commemoration |
| 2021-01-02 | feria takes the octave-day Mass (a Saturday) | 2 January on a Saturday |
| 2021-01-03 | Holy Name | Holy Name on Sunday 3 January |

The 2 January reading differs from the tool's bare "feria": RG 78 makes a Saturday
with a IV class feria the Saturday of St Mary, and RG 26 counts the ferias of
2-5 January as IV class. The handbook prints the Saturday Mass items it verified
(Introit, Collect, Epistle, preface) and adds that the parish's Ordo decides.

## 5. Sources newly registered for this leaf

- Pustet 1888 *Breviarium Romanum*, pars hiemalis: four checked-transcription
  artifacts (`christmas-es-1962-pustet-lessons-checked-530bd1db`,
  `…-epiphany-vigil-checked-ba9a27d1`, `…-matins-close-lauds-checked-fd947350`,
  `…-te-deum-innocents-checked-4d0dc921`) and ten passages (`christmas-es-1962-*`),
  each read on the page images of the registered PDF.
- PL 54 (Paris: Garnier, 1881): artifact `leo-sermo-26-2-checked-db41c346` and
  passage `leo-sermo-26-2-christmas-es` (column 213).
- Luis de León, *De los nombres de Cristo*, ed. Onís (Clásicos Castellanos), under
  the edition already registered: artifact `jesus-pp150-172-173-checked-940e868f`,
  passages
  `jesus-nombre-propio-p150` and `jesus-piedad-y-salud-pp172-173`.

Added on 2026-12-16 in answer to cold review 1 (see `cold-review.md`):

- AAS 52 (1960): checked-transcription artifact
  `christmas-es-1962-rubricae-calendarium-checked-text-ef1fa5df`, read on the microfilm
  page images (printed pp. 599, 625, 634, 686), and passages `christmas-es-1962-rg-17-b`,
  `christmas-es-1962-rgbr-161-162`, `christmas-es-1962-rgbr-217-219` and
  `christmas-es-1962-calendarium-13-ianuarii`.
- Pustet 1888: artifact `christmas-es-1962-pustet-vigil-jerome-checked-217a4626` (printed
  pp. 174-175) and passage `christmas-es-1962-vigil-lessons-1-3-jerome`.
- Missal 1962 (CMAA facsimile): text-free passage `christmas-es-1962-sabbato-ii-gospel`
  (Saturday Mass II, Gospel Lc 2, 15-20, p. [45]).

Added on 2026-12-16 in answer to cold review 2:

- AAS 52 (1960): checked-transcription artifact
  `christmas-es-1962-rubricae-review-2-checked-text-371bd542`, read on the microfilm
  page images (printed pp. 612 and 637), and passages `christmas-es-1962-rgbr-238-a-239`
  (the Te Deum omitted in the Office of the Season to the vigil of the Nativity
  inclusive, the third responsory in its place) and `christmas-es-1962-rg-91-iv-classis`
  (the group heading of the IV class days over row 27, Saturday of St Mary).
- Missal 1962 (CMAA facsimile): text-free passage
  `christmas-es-1962-13-ianuarii-rubric` (p. 42: the Holy Family on 13 January when
  the first Sunday after the Epiphany falls then, with no commemoration of the
  Baptism or of the Sunday).

Saturday 5 January: the commemoration of St Telesphorus is ordinary (RG 109), and a
IV class day such as Saturday of St Mary admits two commemorations (RG 111 d), made
at Lauds and Mass (RG 108); the Missal's entry for 5 January (p. 36) carries no
exception, and `tools/calendar-days` gives the commemoration for Saturday
5 January 2030. Sunday 5 January (the Holy Name) is left to the Ordo: RG 17 gives
the feast the rights of the Sunday it replaces, and RG 111 b admits on a II class
Sunday only the commemoration of a II class feast, while RG 111 c admits one
ordinary commemoration on other II class days; the tool gives the commemoration
for 5 January 2025, but no Ordo was consulted.

The PL 54 numbers of Leo's sermons on the Nativity (I-X = Sermons 21-30; the
Breviary's first, seventh and ninth = 21, 27 and 29) were read from the sermon
headings and incipits in the PL 54 OCR text artifact (`ia-djvu-text-581056f8`),
not on the page images; no Latin is quoted from them.

Before registering these, `src/sources/` on the rebased base was searched for the same
works: no record of the 1888 vigil lessons, of RG 17 b, RGBR 161-162 or 217-219, of the
13 January calendar row or of the Saturday Mass Gospel existed, and no record this leaf
had registered earlier was duplicated by main. The Leo PL 54 edition on main
(`ballerini-pl54-garnier-1881`) holds Sermon 95 only, not Sermon 26.

## 6. Retrieval limits

- augustinus.it answered HTTP 999 to a scripted request on 2026-12-14; no Spanish
  Augustine translation from it is used. Augustine is rendered from PL 38.
- An Internet Archive text file for San Juan de la Cruz answered HTTP 500 on
  2026-12-14; the planned quotation was dropped.
