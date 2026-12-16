# Scope: U.S. Spanish handbook, Christmas season, 1962 Roman Rite

Leaf: `src/claude/liturgy/roman-rite/1962/es-us/seasons/christmas`
(document `liturgy/roman-rite/1962/es-us/seasons/christmas`, es-US).

## 1. Subject and window

The Christmas season of the 1962 Roman Rite under the 1960 *Codex Rubricarum*,
from I Vespers of the Nativity (24 December) through None of 5 January, which is
where the books end the *tempus Nativitatis* (RG 72 b). The Epiphany and its time are
outside. The 2026-2027 civil year is used for the day-by-day course.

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
in the handbook: the table in 20 and the scope appendix send the reader to the
diocesan calendar and the Ordo.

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

## 6. Retrieval limits

- augustinus.it answered HTTP 999 to a scripted request on 2026-12-14; no Spanish
  Augustine translation from it is used. Augustine is rendered from PL 38.
- An Internet Archive text file for San Juan de la Cruz answered HTTP 500 on
  2026-12-14; the planned quotation was dropped.
