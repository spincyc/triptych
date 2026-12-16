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
  Luis de León and Teresa of Ávila (poem XI, Silverio 1919) in their own
  Castilian; the *Directorio sobre la piedad popular y la liturgia* in brief
  inline quotations from the Holy See's Spanish page (restricted).
- No Spanish text of the Misal Romano, Leccionario or Liturgia de las Horas;
  no Spanish translation composed for vocal prayer. Latin prayers are printed
  in Latin and explained in Spanish prose; Torres Amat canticles and psalms are
  offered for Spanish vocal prayer.
- No English witness rendered into Spanish. English sources (the Raccolta,
  Guéranger, the 1966 U.S. statement, the 1889 Manual, Zimmerman's 1913
  authenticity list for Teresa) are used for facts, rubrics, attribution or
  the Latin they print. Councils are cited from their Latin (Mansi for
  Saragossa, Maassen for Tours and Mâcon).
- The book does not narrate itself in the body: no "este libro" or chapter
  syllabus in running prose; cross-references only where the reader is sent
  to use something (the daily readings, the prayers, the dates appendix).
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
- Thomas in week III whenever the first Sunday is 1-3 Dec (Ember Saturday,
  Ember Friday, or the Thursday between); in week IV otherwise. In 1962 the
  universal II-class feast is preferred to the II-class feria, which is
  commemorated (n. 24); at his Vespers the feria's commemoration carries the
  great antiphon O Oriens (privileged commemorations at Vespers, nn. 108-109).
- 7 December (vigil of the Immaculate Conception): a day of fast and
  abstinence in 1962 by the decree of 25 July 1957 (AAS 49, 638); no fast
  when it is Sunday (first Sunday 30 Nov; CIC 1917 c. 1252 §4). No liturgical
  vigil since 1 January 1956 (Cum nostra hac aetate, tit. II n. 9).
- 12 December (Our Lady of Guadalupe): no Mass in the 1962 Missal, neither in
  the Proprium de Sanctis nor among the Masses pro aliquibus locis (typical
  facsimile read). Sunday III when the first Sunday is 28 Nov; otherwise a
  feria of week II or III.
- 24 December on Sunday (first Sunday 3 Dec): the Vigil, first class, replaces
  Sunday IV without commemoration (n. 30).
- Week IV always runs from Sunday IV (18-24 Dec) to 23 December: its Saturday
  is always the Vigil, and the Ember days never fall in it.
- O antiphons 17-23 December by date, whatever the weekday.

Worked year 2026 (in 95): I Vespers Sat 28 Nov; Sunday I 29 Nov; Andrew Mon
30 Nov; Sunday II 6 Dec; vigil fast Mon 7 Dec; Immaculate Conception Tue 8 Dec;
12 Dec a Saturday; Sunday III 13 Dec; Ember 16, 18,
19 Dec; Sunday IV 20 Dec (O Clavis David); Thomas Mon 21 Dec; Vigil Thu
24 Dec. Cross-checked with `tools/calendar-days day --calendar roman-1962`
for 29 and 30 Nov, 8, 13, 16, 19, 20, 21 and 24 Dec 2026 (output kept in the
lane scratch, `calendar-days-2026.txt`); each date returned the expected
formulary. The tool marks its output as a finding aid, and the text says the
approved calendar and the Ordo decide.

## Limits

- No 1962 Breviary is held. The 1888 Pustet winter Breviary (pre-1911) is the
  witness for the hymns, O antiphons, Alma Redemptoris, first Vespers of
  Advent, the Isaiah course, the Sunday homily authors and Jerome's Vigil
  lesson; that these are unchanged in 1962 is probable but not verified.
  «Al lector» says so once, the appendix in full, and the body names the 1888
  edition where the Isaiah course, the hymns and the Vigil homily first appear. Its general rubrics and the 7 December note are used
  only as history. The text says when a reading belongs to the pre-1960
  arrangement (Breviary n. 220); the doubling of antiphons in 1962 rests on
  Breviary n. 191.
- U.S. law in 1962: only the universal law is stated as 1962 law (CIC 1917,
  the 1957 and 1959 decrees). Whether the 1889 *Manual*'s Advent-Friday fast or
  other U.S. indults still bound in 1962 is not established by any source held;
  the body gives the 1889 *Manual* as 1889 practice and the appendix states
  the limit.
- Guadalupe: no 1962 Mass (verified in the typical facsimile); no 1962
  particular calendar for U.S. dioceses was consulted, so the text says only
  that a parish following a particular calendar that includes the feast
  follows it. Posadas, Christmas novena and misa de gallo: presented from the
  *Directorio* (nn. 99, 103, 111) without regional forms or dates, which no
  registered source gives.
- Pius V and Trent: stated only from the bull *Quo primum* as the 1962
  typical Missal prints it and from the 1888 Breviary's title page and
  rubrics; no 1570 Missal Advent witness was read, so the text does not say
  what the 1570 Advent Masses contained.
- Teresa of Ávila: poem XI only, from the Silverio 1919 records adopted
  byte-identical from another lane of the wave (no tracked text of the
  *Camino* was used). John of the Cross: not used.
