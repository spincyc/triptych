# Missal reader cold review, 2027–2036

The review covers 1 January 2027 through 31 December 2036, inclusive, in each of the three general calendars offered by the reader. The calendar model offers **18,913 distinct dated selections** across the three editions. **16,919** produced a reading and **1,994** had a source limitation in the pre-1955 edition. A reading can contain a link, a study translation or a prayer whose wording the repository cannot supply locally. The source census below measures that distinction.

## What appeared on each date

| Edition and mode | Dates | Readings | Source-limited selections | Browser navigations | Rendered events |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pre-1955 Read | 3,653 | 3,705 | 1,994 | 9,362 | 60,775 |
| Pre-1955 Missal | 3,653 | 3,705 | 1,994 | 9,362 | 967,917 |
| 1962 Read | 3,653 | 7,047 | 0 | 10,700 | 107,073 |
| 1962 Missal | 3,653 | 7,047 | 0 | 10,700 | 1,805,610 |
| Postconciliar Read | 3,653 | 6,167 | 0 | 9,743 | 63,472 |
| Postconciliar Missal | 3,653 | 6,167 | 0 | 9,743 | 660,556 |

An appointment identifies a civil date, territorial branch, formulary and form. Counts include displaced and commemorated formularies available for study. A user who opens one can see its calendar standing. The pre-1955 calendar offered more than one distinct Mass or form on 1,765 dates. The 1962 calendar did so on 2,727 and the postconciliar calendar on 2,055, including 99 dates with multiple territorial branches. These figures include formularies offered for study. The verifier opens the ordinary dated route and every selectable appointment. A single appointment can therefore contribute events to more than one navigation. Read and Missal modes cover the same appointments. The pre-1955 default views additionally explain nine unresolved calendar appointments and eleven missing principal formularies. On seven civil dates there is no selectable formulary at all. These calendar outcomes have no selected Mass identity and are outside the 1,994 source-limited selections.

The browser checks used Chromium against the production Day and Propers entrances. They compared rendered event identities and order with each branch's source-derived reading, checked the selected form and compared source-limited outcomes with the recorded grounds. They also checked horizontal overflow, presence of reading text, and selected local bilingual passages against the stored wording. The terminal replay used the production Node adapter and Textual formatter and compared its displayed appointments with an independently enumerated plan from the same calendar data. A real Textual session exercised the keyboard and compact layouts. These results describe how this revision executes its calendars. The calendar model, edition-specific evidence, future decrees and local observance remain separate sources of uncertainty. [Browser verifier](../missal-reader-decade-2026-11-24/verify_web.py) · [Terminal verifier](../missal-reader-decade-2026-11-24/verify_terminal.py)

| Year | Pre-1955 selections | Pre-1955 with source limits | 1962 selections | Postconciliar selections |
| --- | ---: | ---: | ---: | ---: |
| 2027 | 566 | 200 | 703 | 617 |
| 2028 | 567 | 199 | 706 | 620 |
| 2029 | 575 | 200 | 704 | 614 |
| 2030 | 575 | 199 | 704 | 615 |
| 2031 | 567 | 199 | 706 | 618 |
| 2032 | 566 | 200 | 704 | 617 |
| 2033 | 562 | 199 | 704 | 620 |
| 2034 | 571 | 199 | 704 | 614 |
| 2035 | 580 | 200 | 705 | 613 |
| 2036 | 570 | 199 | 707 | 619 |

The terminal produced 20,088 documents in each mode, including the branch and choice screens needed to reach the 18,913 appointments. Read and Missal each contained 142,958 Proper events, 4,170 Proper choices and 330 January prayers. Missal also contained 1,963,826 Ordinary elements. Every expected selection was accounted for in both modes.

The standalone Propers sweep opened all 497 pre-1955, 499 Roman 1962 and 689 postconciliar forms. It identified a target-edition applicability gap in 217 pre-1955 forms and a missing rite in five. The separate source-link check matched 62 references across 36 standalone forms, and 605 references at 355 appointments across 343 dates. The postconciliar standalone run also checked 1,144 memorial source choices covering 1,215 occurrences.

## Choosing a Mass

- On Christmas the reader shows the selected form alongside its English and Latin titles, including the Mass at dawn. The chooser stays within the current territorial branch. On All Souls the terminal lists each of the three forms once. The browser preserves the choice in the URL and across Back, and the terminal can reopen it from a shared URL.
- A form open for study retains its standing as principal, commemorated, displaced or optional. On Epiphany, the reader distinguishes the transferred daytime Mass from its preceding-evening Vigil. On Corpus Christi, the Eucharistic Prayer choices follow the territorial branch. On Good Friday the reader opens the service with its own controls.
- The mobile reader places the current choice above the prayers, within reach of the first viewport. The controls were exercised at widths from 320 to 1,440 pixels, with enlarged text, keyboard focus, Back navigation and print. The wide bilingual terminal opens at the feast heading. [Browser choice tests](../../../tools/tests/day_reader_choices_browser.mjs) · [Terminal interaction tests](../../../tools/tests/test_lectern_cold_review_remediation.py)

## Text at the reviewed revision

The counts are represented targets with locally available wording divided by the represented targets reported for that language. Differences between columns include source and translation coverage. A Latin text may come from an earlier witness and English may be a historical or study translation. The complete universe of texts in each printed missal remains only partly inventoried.

| Edition | Propers, English | Propers, Latin | Ordinary, English | Ordinary, Latin |
| --- | ---: | ---: | ---: | ---: |
| Pre-1955 | 1,413 / 1,413 | 5 / 1,413 | 205 / 208 | 112 / 208 |
| 1962 | 1,487 / 1,487 | 1,487 / 1,487 | 200 / 203 | 187 / 203 |
| Postconciliar | 630 / 1,799 | 453 / 1,764 | 50 / 83 | 47 / 83 |

The source owners classify no English target as exact in any edition. They classify 1,485 Latin Proper and 184 Latin Ordinary targets as exact for 1962, and 429 and 39 respectively for the postconciliar edition. The pre-1955 edition has no Latin targets classified as exact. Its 1,413 English Proper targets generally depend on inherited wording. A link takes the reader to a witness without adding that text to the local count. [Source census](../../../tools/complete-missal)

**Postconciliar dismissal.** The 2008 variation to no. 144 provides four options. The reader presents them as a single choice where the ordinary dismissal applies. For the first and fourth, the 1922 Mame and 1946 Lasance printings supply historical Latin and English. For the other two, the reader links to the published wording. A separate decade replay of all 6,167 selections compared 428,005 events outside the ordinary dismissal position. It found 6,027 ordinary dismissal positions and preserved all 90 occurrences of the appointed paschal dismissal. [2008 variation, p. 372](https://www.cultodivino.va/content/dam/cultodivino/rivista-notitiae/2000/notitiae-44-%282008%29/Notitiae-503-504-2008.pdf#page=54) · [Ordinary inventory and source bounds](../../../src/sources/inventories/postconciliar-ordo-missae-v1.toml)

**Pre-1955 Holy Week.** Forty appointments in the decade cover Palm Sunday, Holy Thursday, Good Friday and the Easter Vigil. The reader explains the absence of a local rite and opens its verified beginning in the Bonn reprint on PDF pages 275, 307, 315 and 335 respectively. Palm Sunday has a second reference at page 282 for the beginning of Mass after the procession. Holy Thursday also links to the 1922 Tours printing. [Pre-reform missal page inventory](../../../src/sources/inventories/roman-pre-1955-missal-witness-links-v1.toml)

**Pre-1955 papal formularies.** The 55 newly verified page references cover the Common of Supreme Pontiffs and 29 dated formularies. These 29 formularies occur in 290 selections across 280 dates. Twenty-two dated entries refer to *Si diligis*. Four print their own openings. The commemoration of Telesphorus on 5 January refers to *Sacerdotes Dei* and that of Hyginus on 11 January refers to *Statuit*. The Pius I entry contains conflicting directions and links to the dated page. A dated referral identifies a book and passage. Appointing a particular chant also requires its occurrence, seasonal use and any exception to be established in the target edition. [Telesphorus, PDF p. 152](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=152) · [Hyginus, PDF p. 163](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=163) · [Pius I, PDF p. 791](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=791)

**Pre-1955 Advent.** The 1922 Tours and Bonn books identify the Sunday Alleluia and prescribe the Gradual alone when a feria repeats the Sunday Mass. The repair binds the four chant occurrences to that rule. Of the 118 dated selections formerly blocked, 37 principal Sundays retain the Alleluia and 78 ferial repetitions omit it. Three selections open an unappointed Sunday for study and keep the use of its Alleluia unresolved. Ember Masses with a Proper of their own retain their appointments. [Bonn, PDF p. 106](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=106) · [Tours, PDF p. 116](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=116)

**Christmas Eve on Sunday.** In 2028 and 2034 the pre-1955 missal appoints the Nativity Vigil with a commemoration of the Fourth Sunday of Advent. The reader seats its three prayers beneath the Vigil’s Collect, Secret and Postcommunion. It retains the Vigil Gospel (Matthew 1:18–21) and the Johannine Last Gospel. The Vigil has its own Alleluia and Creed and takes the Trinity Preface on those two Sundays. On the other eight Christmas Eves, the Vigil omits its Alleluia and Creed and takes the Common Preface. The comparison of all ten dates also checks the independently selected Advent IV and the standalone lookup. [Bonn, PDF pp. 120–122](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=120) · [Tours, PDF pp. 131–132](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=131)

The Advent IV Secret and Postcommunion now have independently checked Latin wording from the 1922 printing, including their printed short conclusions. The Collect remains a source consultation. Bonn prints *indulgéntiæ tuæ* and the longer *Qui vivis et regnas* cue. Tours prints *indulgéntia tuæ* and *Qui vivis*. The reader shows the two readings with their own page links. [Bonn Collect, PDF p. 119](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=119) · [Tours Collect, PDF p. 130](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=130) · [Comparison receipt](../../../src/sources/inventories/reviews/bonn-advent-iv-two-prayers-source-review-v1.toml)

The remaining 1,954 source-applicability gaps concern 192 distinct pre-1955 formularies. The 29 papal formulary references above account for 290 of them. Among the other 163 formularies, 103 have affected chant rows only (1,064 selections) and 60 also involve prayers, readings or other roles (600 selections). The first Common for a confessor who was not a bishop illustrates the work ahead. It covers 14 formulary identities and 140 selections. Its dated entries, seasonal chant variants and inherited words need separate collation. [Raymond of Peñafort, PDF p. 620](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=620) · [Common, PDF p. 992](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=992)

## Reproduction

Build the registered data with `tools/browser-products build` and verify it with `tools/browser-products check`. Build the private site with `make public-preview`. In a separate shell run `python -m http.server --bind 127.0.0.1 --directory build/public-alpha/preview 8000` from the repository root. The browser needs Selenium 4 and Chromium. The terminal verifier uses the Lectern dependencies. The verification scripts accept inclusive date bounds and can be run in annual or quarterly shards.

```sh
DAY_URL=http://127.0.0.1:8000/liturgy/day.html
PROPERS_URL=http://127.0.0.1:8000/liturgy/index.html
DATA_URL=/browse
BROWSER_DATA=build/public-alpha/preview/browse
review=workflows/reviews/missal-reader-decade-2026-11-24
for edition in roman-pre-1955 roman-1962 postconciliar
do
  for mode in read missal
  do
    python "$review/verify_web.py" "$DAY_URL" "$DATA_URL" "$edition" \
      --first 2027-01-01 --last 2036-12-31 --mode "$mode" --propers-url "$PROPERS_URL"
  done
  for mode in read missal
  do
    python "$review/verify_terminal.py" "$BROWSER_DATA" --calendar "$edition" \
      --first 2027-01-01 --last 2036-12-31 --mode "$mode"
  done
done
tools/complete-missal --check --json
# Exit 1 reports unresolved source or inventory requirements.
tools/complete-missal --readiness --require-resolved --json
```

The registered completeness check validates its 15 reporting dimensions and identifies 39 unresolved cells across the three editions. The strict readiness command considers 1962 and postconciliar use and exits 1 for incomplete readiness. The full decade browser and terminal runs returned zero unexpected rendering or appointment failures. Source-limited selections are included in the counts above. Independent review of the visual presentation and completeness of the three printed missals remains open.

The registered build reproduced 13 browser products and 31,211 files twice. Its aggregate identity is `a61865e19f06877486a7f4314107b2ad3ec4c492e97ca7c68784bd87632eee3b`. A comparison of 1,928 reader files confirmed every audited word and appointment. The final attribution names OpenAI Codex as the independent page-image reviewer for the two Advent IV prayers. The affected dated selections were replayed on the registered build in each year and mode. All 28 focused phone and desktop comparisons retained the same visible text and prayer order.
