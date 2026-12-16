# Scope: Adviento (es-US), 1962 Roman Rite

## The work

A U.S. Spanish handbook for Advent in the 1962 Roman Rite, from I Vespers of
the First Sunday of Advent to None of the Vigil of the Nativity and the holy
night, under the 1960 *Rubricae Breviarii et Missalis Romani* (AAS 52). Readers:
U.S. Hispanic Catholics who attend the 1962 Mass or want to know it. A
recurring volume: no year-bound dates in the body; the scope appendix gives the
full range of possible dates and one worked year.

Profile: `guidance/liturgy/roman-1962-seasonal-handbooks.md` (including its
Spanish paragraph) and `guidance/liturgy/roman-1962-propers.md`, "Published
text in Spanish (es-US)".

## Architecture

Same parts, roles and order as the English counterpart
(`src/claude/liturgy/roman-rite/1962/seasons/advent`, publication.toml only;
its sections were not opened): twenty body sections and four apparatus
sections (daily readings, prayers, scope appendix, references). File names
and headings are Spanish and the prose is written in Spanish from the sources,
not from the English leaf.

| English role | Spanish file |
| --- | --- |
| reader orientation | 05-al-lector |
| the ox and the ass | 10-conoce-el-buey-a-su-dueno |
| the three comings | 12-las-tres-venidas |
| how the Church learned Advent | 14-como-aprendio-la-iglesia |
| watching | 20-velar |
| daily prayer | 22-la-oracion |
| fasting and almsgiving | 24-ayuno-y-limosna |
| a rule for Advent | 26-una-regla-para-el-adviento |
| confession | 28-la-confesion |
| weeks I-IV, Ember days, O antiphons, Vigil | 30-36 |
| Bethlehem, swaddling, exchange, holy night | 40-48 |
| apparatus | 90, 92, 95, 99 |

## Text policy applied

- Scripture in Spanish: Torres Amat (Barcelona 1883-1884, Emendatio CC0
  transcription) as a labelled study text with the standing notice in 05 and
  95. Every block was compared with the verse TSV by a script
  (`tools/check_ta.py` in the lane scratch): all match except the deliberate
  omission of the Psalm 24 title, which the label states.
- Fathers: own renderings from the registered Latin or Greek, labelled
  «traducción propia del latín/griego»; recorded in `renderings.toml`.
  Luis de León in his own Castilian.
- No Spanish text of the Misal Romano, Leccionario or Liturgia de las Horas;
  no Spanish translation composed for vocal prayer. Latin prayers are printed
  in Latin and explained in Spanish prose; Torres Amat canticles and psalms are
  offered for Spanish vocal prayer.
- No English witness rendered into Spanish. English sources (Hefele, the
  Raccolta, Guéranger, the 1966 U.S. statement, the 1889 Manual) are used for
  facts, rubrics, or the Latin they print.
- Chant texts: quoted in full only where the text was read (propers.yaml text
  fields, the Breviary, the Vulgate); otherwise named by incipit.

## Calendar verification

Rule: First Sunday is the Sunday on or nearest 30 November (Rubricae generales
n. 20); Advent runs from its I Vespers to None of 24 December (n. 71).

Computed for 2026-2039 with a script (output kept in the lane scratch,
`calendar-matrix.txt`); every first-Sunday date from 27 November to 3 December
occurs in that span, so the table covers every possible configuration:

| First Sunday | Length (days to 24 Dec incl.) | 8 Dec | Ember Wed/Fri/Sat | 21 Dec | 24 Dec | e.g. |
| --- | --- | --- | --- | --- | --- | --- |
| 27 Nov | 28 | Thu, week 2 | 14/16/17 | Wed | Sat | 2033, 2039 |
| 28 Nov | 27 | Wed, week 2 | 15/17/18 | Tue | Fri | 2027, 2032 |
| 29 Nov | 26 | Tue, week 2 | 16/18/19 | Mon | Thu | 2026, 2037 |
| 30 Nov | 25 | Mon, week 2 | 17/19/20 | Sun IV | Wed | 2031, 2036 |
| 1 Dec | 24 | Sun II | 18/20/21 | Ember Sat | Tue | 2030 |
| 2 Dec | 23 | Sat, week 1 | 19/21/22 | Ember Fri | Mon | 2029, 2035 |
| 3 Dec | 22 | Fri, week 1 | 20/22/23 | Thu | Sun IV | 2028, 2034 |

Overlaps and the rules applied in the text:

- Andrew on the First Sunday (first Sunday 30 Nov): the Sunday is celebrated,
  Andrew yields (n. 15) and is not commemorated (n. 111 a, one privileged
  commemoration on first-class days).
- Immaculate Conception on Sunday II (first Sunday 1 Dec): the feast is
  celebrated, the Sunday commemorated, the commemoration privileged
  (nn. 15, 109, 111 a).
- Ember days always follow the Third Sunday: Wednesday 14-20, Friday 16-22,
  Saturday 17-23 December; proper Masses (Missal n. 299).
- Thomas (21 Dec) on Ember Friday (first Sunday 2 Dec) or Ember Saturday
  (1 Dec): the feast's Mass with commemoration of the Ember day, under the
  particular-only preference of n. 24 as stated in 33; on Sunday IV (30 Nov):
  the Sunday, Thomas not commemorated (nn. 15, 111).
- 24 December on Sunday (first Sunday 3 Dec): the Vigil, first class, replaces
  Sunday IV without commemoration (n. 30).
- O antiphons 17-23 December by date, whatever the weekday.

Worked year 2026 (in 95): I Vespers Sat 28 Nov; Sunday I 29 Nov; Andrew Mon
30 Nov; Immaculate Conception Tue 8 Dec; Sunday III 13 Dec; Ember 16, 18,
19 Dec; Sunday IV 20 Dec (O Clavis David); Thomas Mon 21 Dec; Vigil Thu
24 Dec. Cross-checked with `tools/calendar-days day --calendar roman-1962`
for 29 and 30 Nov, 8, 13, 16, 19, 20, 21 and 24 Dec 2026 (output kept in the
lane scratch, `calendar-days-2026.txt`); each date returned the expected
formulary. The tool marks its output as a finding aid, and the text says the
approved calendar and the Ordo decide.

## Limits

- No 1962 Breviary is held. The 1888 Pustet winter Breviary (pre-1911) is used
  only for texts the later reforms did not change in the points used (hymns,
  O antiphons, Alma Redemptoris, first Vespers of Advent, the Isaiah course,
  the Sunday homily authors), and the text says when a reading belongs to the
  pre-1960 arrangement (Breviary n. 220).
- The 1846 Baltimore patronage is cited from its registered record (p. 244);
  the page was not read for this leaf.
- Guadalupe: not in the 1962 universal calendar; the text sends readers to the
  approved diocesan calendar. Posadas and Misa de gallo customs: no registered
  source; not described.
- Teresa of Ávila and John of the Cross: no tracked Spanish text used.
  Spanish translations on vatican.va are restricted and were not quoted.
