# Missal reader cold review, 2027–2036

The review covers 1 January 2027 through 31 December 2036 in the **Roman Missal, 1920 typical edition**, the **Roman Missal, 1962 typical edition**, and the **Roman Missal, 2002 third typical edition, 2008 emended reprint**. The 1920 entry follows the state witnessed before the changes of 1955.

## What the earlier gap measured

The initial reader refused an entire selection when a single inherited chant or optional reading required a rule from a different edition. That affected 1,954 dated selections in the 1920 typical edition. Another 40 Holy Week selections lacked their own readings. The 1962 reader could apply its own rules directly. Its zero counted selections refused for these reasons. Text and ceremony coverage require their own counts.

The revised reader applies each source qualification to the affected position. Where a later edition holds independent Scripture or an English prayer, the reader names the edition and keeps the usable text together. Unknown choices are individually identified. Where the earlier book has a different rite or permits a different course, the reader follows its own evidence. The catalogue supplies the edition names to the reader, selectors, terminal, exports and comparison links. The full name is **Roman Missal, 1920 typical edition** and the compact label is **1920 typical edition**. A regression test rejects the old user-facing label and raw routing keys while existing deep links continue to work. [Edition designators](../../../src/sources/inventories/missal-designators-v1.toml) · [Naming regression](../../../tools/tests/test_missal_designators.py)

The ten-year comparison followed each original date, branch, formulary and form. Of the 1,954 selections affected by an inherited condition, **830 now compose without that limitation on the original date** and **1,051 open with only the affected positions qualified**. Another 43 appointments move to their earlier dates. These are the ten occurrences each of Philip and James, Angela Merici, John Vianney and the October martyrs, and the three leap-year occurrences of Matthias. At the corrected dates, 30 compose without the inherited limitation. The ten occurrences of the October martyrs and the three of Matthias retain individual qualifications. The remaining 30 belonged to three feasts added to the universal calendar after the period represented here. All 40 Holy Week selections now open their own Scripture readings. The number of currently offered selections refused in their entirety for either original reason is **zero**. All twenty previously unresolved defaults have a principal appointment, including the seven dates that previously offered no Mass.

On the 1,064 selections with an unresolved inherited condition, spread across 1,033 civil dates, the reader presents 4,800 Scripture positions and 3,242 English positions with their source identified. It marks 4,572 positions whose use needs more evidence. The four dated Holy Week services supply 21 distinct Scripture positions, repeated each year for 210 dated occurrences. The separate Blessing of Palms adds two positions, bringing the total across the five forms to 23. A separate comparison offers the corresponding Latin from 1962 at 446 positions in 187 earlier forms. These lead to 369 distinct text positions. At 59 positions the earlier book's appointment remains an open question, so the link is explicitly for comparison.

<details>
<summary>Initial audit before the recovery</summary>

The initial review offered **18,913 distinct dated selections** across the three editions. **16,919** produced a reading and **1,994** had a source limitation in the 1920 typical edition. A reading can contain a link, a study translation or a prayer whose wording the repository cannot supply locally.

### Initial replay by edition

| Edition and mode | Dates | Readings | Source-limited selections | Browser navigations | Rendered events |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1920 typical edition · Read | 3,653 | 3,705 | 1,994 | 9,362 | 60,775 |
| 1920 typical edition · Missal | 3,653 | 3,705 | 1,994 | 9,362 | 967,917 |
| 1962 typical edition · Read | 3,653 | 7,047 | 0 | 10,700 | 107,073 |
| 1962 typical edition · Missal | 3,653 | 7,047 | 0 | 10,700 | 1,805,610 |
| 2008 emended reprint · Read | 3,653 | 6,167 | 0 | 9,743 | 63,472 |
| 2008 emended reprint · Missal | 3,653 | 6,167 | 0 | 9,743 | 660,556 |

An appointment identifies a civil date, territorial branch, formulary and form. Counts include displaced and commemorated formularies available for study. A user who opens one can see its calendar standing. The calendar of the 1920 typical edition offered more than one distinct Mass or form on 1,765 dates. The calendar of the 1962 typical edition did so on 2,727 and the calendar of the 2008 emended reprint on 2,055, including 99 dates with multiple territorial branches. These figures include formularies offered for study. The verifier opens the ordinary dated route and every selectable appointment. A single appointment can therefore contribute events to more than one navigation. Read and Missal modes cover the same appointments. The initial default views for the 1920 typical edition additionally explained nine unresolved calendar appointments and eleven missing principal formularies. Seven civil dates had no selectable formulary at all. These calendar outcomes have no selected Mass identity and are outside the 1,994 source-limited selections.

The browser checks used Chromium against the production Day and Propers entrances. They compared rendered event identities and order with each branch's source-derived reading, checked the selected form and compared source-limited outcomes with the recorded grounds. They also checked horizontal overflow, presence of reading text, and selected local bilingual passages against the stored wording. The terminal replay used the production Node adapter and Textual formatter and compared its displayed appointments with an independently enumerated plan from the same calendar data. A real Textual session exercised the keyboard and compact layouts. These results describe how this revision executes its calendars. The calendar model, edition-specific evidence, future decrees and local observance remain separate sources of uncertainty. [Browser verifier](../missal-reader-decade-2026-11-24/verify_web.py) · [Terminal verifier](../missal-reader-decade-2026-11-24/verify_terminal.py)

| Year | 1920 typical edition selections | 1920 typical edition with source limits | 1962 typical edition selections | 2008 emended reprint selections |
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

The standalone Propers sweep opened all 497 forms in the 1920 typical edition, 499 in the 1962 typical edition and 689 in the 2008 emended reprint. It identified a target-edition applicability gap in 217 forms in the 1920 typical edition and a missing rite in five. The original source-link check matched 62 references across 36 standalone forms, and 605 references at 355 appointments across 343 dates. The postconciliar standalone run also checked 1,144 memorial source choices covering 1,215 occurrences.

The original audit used the twice-built aggregate `a61865e19f06877486a7f4314107b2ad3ec4c492e97ca7c68784bd87632eee3b` (13 products, 31,211 files). Its 1,928-file comparison and 28 Advent captures describe that initial audit.

</details>

## Final ten-year replay

| Year | 1920 typical edition | With inherited conditions open | With earlier Holy Week readings | 1962 typical edition | 2008 emended reprint |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2027 | 572 | 107 | 4 | 703 | 617 |
| 2028 | 568 | 106 | 4 | 706 | 620 |
| 2029 | 576 | 107 | 4 | 704 | 614 |
| 2030 | 572 | 106 | 4 | 704 | 615 |
| 2031 | 567 | 106 | 4 | 706 | 618 |
| 2032 | 571 | 107 | 4 | 704 | 617 |
| 2033 | 566 | 106 | 4 | 704 | 620 |
| 2034 | 573 | 106 | 4 | 704 | 614 |
| 2035 | 580 | 107 | 4 | 705 | 613 |
| 2036 | 568 | 106 | 4 | 707 | 619 |
| **Total** | **5,713** | **1,064** | **40** | **7,047** | **6,167** |

The readers offer **18,927 distinct dated selections** across the three editions. Each selection is counted once per edition, regardless of how often a reader opens it. The two middle columns are subsets of the 1920 total. The calendar offers a Mass across all 3,653 civil dates in that edition. The qualifications describe the evidence available for that selection.

The browser and terminal agreed on every selected Mass and all source-limited outcomes in **120 annual runs** (ten years, three editions, two modes, two readers). The event counts differ because each surface also includes its own navigation or document structure. The final source checks reopened all ten Vigils of Matthias, all ten October 7 Masses and all ten Second Sundays of Advent in the relevant editions.

| Edition | Browser events in Read | Terminal events in Read | Browser events in Missal | Terminal events in Missal |
| --- | ---: | ---: | ---: | ---: |
| 1920 typical edition | 86,540 | 54,604 | 1,232,275 | 757,268 |
| 1962 typical edition | 107,073 | 70,736 | 1,805,610 | 1,194,189 |
| 2008 emended reprint | 63,472 | 39,207 | 660,556 | 434,032 |

In both Read and Missal modes, the standalone Propers reader opened 501 forms in the 1920 typical edition, 499 in the 1962 typical edition and 689 in the 2008 emended reprint. These cover every form offered in each edition. The first group includes 131 forms with an open inherited condition and five forms that provide the earlier rite’s Scripture. A separate check opened all 369 Latin comparison destinations in Chromium and Lectern. It matched each full donor text at the intended position and verified all 446 comparison controls across 187 earlier forms.

The first four formularies with newly sourced English were opened on Day and Propers in English, Latin and bilingual settings. Browser checks compared the displayed prayers and source-page links in 24 combinations. Lectern made 192 position checks across those sixteen Propers, using two entrances, two modes and three language settings. Across the decade, 40 dates carried this first set of sixteen English texts. The Vigil of Matthias and the commemoration of Pope Mark supply six further English orations. Each also has a registered Latin text from Tours. The desktop and phone captures cover seven reading situations in both modes, including the Vigil, Holy Week and Christmas at dawn.

## Choosing a Mass

| Edition | Days with one distinct Mass or form | Days with several | Days needing an explicit choice on at least one branch |
| --- | ---: | ---: | ---: |
| 1920 typical edition | 1,907 | 1,746 | 306 |
| 1962 typical edition | 926 | 2,727 | 9 |
| 2008 emended reprint | 1,598 | 2,055 | 714 |

All three calendars offer a selection on every date. The postconciliar calendar offers territorial branches on 99 dates. On ten of them the branches offer the same Mass or form, so counting each territorial appointment separately would give 2,065 days with several appointments. An offered selection can include another formulary opened for study. A required choice appears at the point where the calendar permits multiple outcomes.

- On Christmas the reader shows the selected form alongside its English and Latin titles, including the Mass at dawn. The chooser stays within the current territorial branch. On All Souls the terminal lists each of the three forms once. The browser preserves the choice in the URL and across Back, and the terminal can reopen it from a shared URL.
- A form open for study retains its standing as principal, commemorated, displaced or optional. On Epiphany, the reader distinguishes the transferred daytime Mass from its preceding-evening Vigil. On Corpus Christi, the Eucharistic Prayer choices follow the territorial branch. On Good Friday the reader opens the service with its own controls.
- The mobile reader places the current choice above the prayers, within reach of the first viewport. The controls were exercised at widths from 320 to 1,440 pixels, with enlarged text, keyboard focus, Back navigation and print. The wide bilingual terminal opens at the feast heading. [Browser choice tests](../../../tools/tests/day_reader_choices_browser.mjs) · [Terminal interaction tests](../../../tools/tests/test_lectern_cold_review_remediation.py)

## Text at the reviewed revision

The counts are represented targets with locally available wording divided by the represented targets reported for that language. Differences between columns include source and translation coverage. A Latin text may come from an earlier witness and English may be a historical or study translation. The complete universe of texts in each printed missal remains only partly inventoried.

| Edition | Propers, English | Propers, Latin | Ordinary, English | Ordinary, Latin |
| --- | ---: | ---: | ---: | ---: |
| 1920 typical edition | 1,431 / 1,431 | 14 / 1,431 | 205 / 208 | 112 / 208 |
| 1962 typical edition | 1,487 / 1,487 | 1,487 / 1,487 | 200 / 203 | 187 / 203 |
| 2008 emended reprint | 630 / 1,799 | 453 / 1,764 | 50 / 83 | 47 / 83 |

The source owners classify no English target as exact in any edition. They classify 1,485 Latin Proper and 184 Latin Ordinary targets as exact for 1962, and 429 and 39 respectively for the 2008 emended reprint. The 1920 typical edition has no Latin targets classified as exact. Its 1,431 English Proper targets include inherited translations and 22 positions checked directly in the 1925 Lefebvre daily missal. Twelve additional prayers have Latin transcriptions from the 1922 Tours printing. The source count separately identifies the fourteen Latin bodies checked against the conformed Bonn witness. A link takes the reader to a witness without adding that text to the local count. [Source census](../../../tools/complete-missal)

**Dismissal in the 2008 emended reprint.** The 2008 variation to no. 144 provides four options. The reader presents them as a single choice where the ordinary dismissal applies. For the first and fourth, the 1922 Mame and 1946 Lasance printings supply historical Latin and English. For the other two, the reader links to the published wording. A separate decade replay of all 6,167 selections compared 428,005 events outside the ordinary dismissal position. It found 6,027 ordinary dismissal positions and preserved all 90 occurrences of the appointed paschal dismissal. [2008 variation, p. 372](https://www.cultodivino.va/content/dam/cultodivino/rivista-notitiae/2000/notitiae-44-%282008%29/Notitiae-503-504-2008.pdf#page=54) · [Ordinary inventory and source bounds](../../../src/sources/inventories/postconciliar-ordo-missae-v1.toml)

**Holy Week in the 1920 typical edition.** The earlier books appoint the Passion on Palm Sunday beginning within Matthew 26:1 and continuing through Matthew 27:66. Holy Saturday has twelve prophecies followed by the Epistle and Gospel. The reader keeps the disjoint sections of the Flood narrative in order. The 1899 Douay numbers the opening about Noah as Genesis 5:32. In the registered Clementine and Challoner Douay texts this sentence falls within 5:31, and the displayed verse also contains the preceding sentence about Lamech. Other cuts within a verse likewise appear within the selected Bible’s full numbered verse. Across the separate Blessing of Palms, Palm Sunday Mass, Holy Thursday, Good Friday and Holy Saturday there are 23 Scripture appointments. All 23 references resolve in each of the seven indexed Bibles. The blessings, ceremonies, chants, prayers and Ordinary are still incomplete. Page links open each service in the printed missal. [Palm Sunday Mass, PDF p. 282](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=282) · [Flood prophecy, PDF p. 347](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=347) · [Genesis verse correspondence](../../../src/sources/works/catholic-church/vulgata-clementina/editions/ebible-latvuc/artifacts/verse-aliases-721524f2/artifact.toml) · [Holy Saturday Mass, PDF p. 370](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=370)

**Papal formularies.** Twenty-two dated entries in the Bonn witness refer to *Si diligis*, and four print their own openings. Telesphorus refers to *Sacerdotes Dei* and Hyginus to *Statuit*. For these last two, the three verified chant appointments are available. The choice of Epistle remains open under the Common’s rubric and appendix. The two source readings for Pius I genuinely differ. Tours appoints *Statuit*, Benziger appoints *Si diligis me*, and Bonn prints the latter incipit beside the former Common and an unresolved page number. The reader gives the dated sources for comparison. [Common, PDF p. 969](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=969) · [Appendix, PDF p. 975](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=975) · [Tours, PDF p. 768](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=768) · [Inventory of printed entries](../../../src/sources/inventories/roman-pre-1955-missal-witness-links-v1.toml)

**Rogation days.** Both earlier books give James 5:16–20, one Alleluia from Psalm 117:1, and Luke 11:5–13, in that order. The later Mass has four conditional chant rows here. Appointing the earlier Alleluia recovers the sequence on 40 selections in the decade. Bonn includes *quóniam bonus* and Tours omits it. The reader distinguishes the selected Bible’s wording from both printed readings. [Bonn, PDF p. 478](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=478) · [Tours, PDF p. 496](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=496)

**Advent in the 1920 typical edition.** The 1922 Tours and Bonn books identify the Sunday Alleluia and prescribe the Gradual alone when a feria repeats the Sunday Mass. The repair binds the four chant occurrences to that rule. Of the 118 dated selections formerly blocked, 37 principal Sundays retain the Alleluia and 78 ferial repetitions omit it. Three selections open an unappointed Sunday for study and keep the use of its Alleluia unresolved. Ember Masses with a Proper of their own retain their appointments. [Bonn, PDF p. 106](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=106) · [Tours, PDF p. 116](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=116)

**Christmas Eve on Sunday.** In 2028 and 2034 the 1920 typical edition appoints the Nativity Vigil with a commemoration of the Fourth Sunday of Advent. The reader seats its three prayers beneath the Vigil’s Collect, Secret and Postcommunion. It retains the Vigil Gospel (Matthew 1:18–21) and the Johannine Last Gospel. The Vigil has its own Alleluia and Creed and takes the Trinity Preface on those two Sundays. On the other eight Christmas Eves, the Vigil omits its Alleluia and Creed and takes the Common Preface. The comparison of all ten dates also checks the independently selected Advent IV and the standalone lookup. [Bonn, PDF pp. 120–122](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=120) · [Tours, PDF pp. 131–132](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=131)

The Advent IV Secret and Postcommunion now have independently checked Latin wording from the 1922 printing, including their printed short conclusions. The Collect remains a source consultation. Bonn prints *indulgéntiæ tuæ* and the longer *Qui vivis et regnas* cue. Tours prints *indulgéntia tuæ* and *Qui vivis*. The reader shows the two readings with their own page links. [Bonn Collect, PDF p. 119](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=119) · [Tours Collect, PDF p. 130](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=130) · [Comparison receipt](../../../src/sources/inventories/reviews/bonn-advent-iv-two-prayers-source-review-v1.toml)

**Advent prayers and comparisons.** The Collect, Secret and Postcommunion of Advent I, II and III now include Latin checked against the Bonn and Tours printings, with their printed short conclusions. Together with the three Pentecost prayers and two prayers of Advent IV, fourteen Latin bodies are attested to the identified witness state. For other inherited positions the reader offers the corresponding Latin in another edition when an exact, available destination can be identified. The link names the edition and preserves the Proper and any required choice. [Advent I–III collation](../../../src/sources/inventories/reviews/bonn-advent-i-iii-nine-prayers-source-review-v1.toml) · [Advent IV collation](../../../src/sources/inventories/reviews/bonn-advent-iv-two-prayers-source-review-v1.toml)

**January octave days and the Epiphany Vigil.** The three octave Masses omit the Creed. St John takes the Preface of the Apostles. St Stephen and the Holy Innocents take the Preface of the Nativity. On 5 January the Epiphany Vigil has Matthew 2:19–23, the Creed and the Preface of the Nativity. The Collect, Secret and Postcommunion each have two additional prayers in printed order, for St Telesphorus and for the Blessed Virgin Mary. The reader supplies all six in the Latin of the 1922 Tours missal. The Marian Postcommunion is printed on p. 36 despite the Vigil’s referral to p. 37. Tours uses a shorter conclusion for the Telesphorus Postcommunion than Bonn. Each edition’s text and page can be consulted separately. [Bonn, PDF pp. 150–152](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=150) · [Tours, Vigil](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=158) · [Tours, three Marian prayers](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=150)

The 1925 Lefebvre daily missal also supplies all six prayers in English, the St Stephen octave Collect, five Propers for the Finding of the Cross and four for the Apparition of St Michael. Its Vigil names Telesphorus and directs the reader to the Common, which prints the name placeholder *N.* The reader gives the name beside the historical text. For Michael, the May pages supply the Paschal Alleluia and refer the prayers to September 29. The two original page locations are recorded. [Lefebvre, Vigil and Common referrals, PDF p. 472](https://archive.ccwatershed.org/media/pdfs/21/02/16/05-35-23_0.pdf#page=472) · [Finding of the Cross, PDF p. 1399](https://archive.ccwatershed.org/media/pdfs/21/02/16/05-35-23_0.pdf#page=1399) · [Apparition of St Michael, PDF p. 1409](https://archive.ccwatershed.org/media/pdfs/21/02/16/05-35-23_0.pdf#page=1409) · [Verified English transcriptions](../../../src/sources/works/gaspar-lefebvre/daily-missal-with-vespers/editions/saint-andre-lohmann-1925/artifacts/native-january-and-may-sixteen-english-prayers-and-chants-e6f4f0ee/english.tsv)

All 31 ranked bases in the earlier calendar carry their own grades. The Vigil appears as a semidouble vigil and the three January octave days as simple. The historical grade was checked across all 3,653 dates, with all seventeen displayed categories opened separately. A check of the physical Day and Propers screens covers all three dismissal appointments in English, Latin and parallel columns. It found the renderers looking up both alternatives after the calendar had selected one. The same selection now controls the words in the browser and terminal.

**Precedence in Lent and Holy Week.** All ten Palm Sundays lead to the blessing of palms. The Lenten Sunday holds March 19 in 2028 and 2034, and St Joseph moves to March 20. In 2035 Holy Monday holds March 19, the Annunciation moves to April 2 and St Joseph to April 3. The 1951 directory records this same sequence on the same civil dates. The earlier calendar also supplies the printed grades of fourteen February–April feasts. [1913 decree, p. 459](https://www.vatican.va/archive/aas/documents/AAS-05-1913-ocr.pdf#page=459) · [1951 directory, March 19](https://www.scottishcatholicarchives.org.uk/Portals/0/Scottish-Catholic-Directory/1950-1959/1951.pdf#page=34) · [1951 directory, April 2–3](https://www.scottishcatholicarchives.org.uk/Portals/0/Scottish-Catholic-Directory/1950-1959/1951.pdf#page=37) · [Bonn calendar, pp. 27–29](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=27)

**Vigil of St Matthias.** In a leap year the February calendar moves Matthias to the 25th and Gabriel of the Sorrowful Virgin to the 28th. The Vigil falls on February 23 or 24 and moves to Saturday when its date falls on Sunday. Its dated Mass, *Ego autem*, supplies the readings and all three prayers in the historical Latin and English. The reader follows the printed distinctions for a private or conventual Mass in Lent and the exclusion on Ash Wednesday. The Lesson abridges and joins verses of Ecclesiasticus. At the Lesson the reader identifies the adaptation and opens the printed Common. All seven indexed Bibles can supply the whole of 45:2–4. In three editions some clauses elsewhere begin or end inside a numbered verse. The reader marks those unresolved correspondences and preserves the missal’s own reference. All 56 combinations of Bible, mode, entrance and reader displayed the expected native passage and the page-967 consultation. [Bonn, February calendar](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=27) · [Bonn, dated Vigil](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=652) · [Bonn, Common of an Apostle’s Vigil](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=967) · [Tours Latin](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=879) · [Lefebvre English](https://archive.ccwatershed.org/media/pdfs/21/02/16/05-35-23_0.pdf#page=237)

**October 7.** In private Masses of the Rosary the reader seats the prayers for Pope Mark, then those for Sergius, Bacchus, Marcellus and Apuleius, at the Collect, Secret and Postcommunion. When October 7 is a Sunday, the Sunday commemoration comes first. The 1922 Tours and 1925 Lefebvre printings supply all three of Mark’s prayers in Latin and English. Chromium verified 228 groups of commemorative prayers in 32 dated views, including the Sundays in 2029 and 2035. Ten print checks preserved the selected languages and the appointed order. The earlier Latin text of the four martyrs’ three prayers remains a source consultation. On October 8 the earlier calendar gives Birgitta the rank of double. [Tours, printed prayers](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=847) [Bonn, printed commemorations](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=907) · [Lefebvre, October 7](https://archive.ccwatershed.org/media/pdfs/21/02/16/05-35-23_0.pdf#page=1729)

**May feasts and the Rogation Mass.** The dated May 1 Mass of Philip and James appoints its Paschal readings and the Apostles’ Preface. The Invention of the Holy Cross on May 3 takes its own Gospel and the Preface of the Cross. The Apparition of St Michael on May 8 has its own readings and Creed. On an uninscribed Rogation Monday in the universal calendar, the Office itself is ferial. Its Mass, the conventual Mass and the Mass for a procession all use *Exaudivit*. The printed rules qualify the commemorations and the number of Masses when another Office or local observance occurs. The Rogation Mass omits the Gloria and Creed and uses the Paschal Preface. [Philip and James, PDF p. 701](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=701) · [Holy Cross, PDF p. 706](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=706) · [St Michael, PDF p. 712](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=712) · [General rubrics, PDF p. 37](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=37) · [Rogation rules, PDF p. 477](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=477)

**Dated feasts and Commons.** The first collation established 302 chant appointments across 76 feasts in nine Common families. Six further Doctors contribute 24 appointments from the Common *In medio*. The earlier books supply the rule governing each of these 326 positions. The resident Scripture or sung wording retains its own edition and source. In the initial group of 76 feasts, the ten-year replay counted 473 with the regular chants, 112 with the Tract and 153 with the Paschal chants. Two appointments of St Leo I fall within the Triduum, for which the recorded general rule supplies no decision. The January martyr-bishops add 20 selections with confirmed chants and an open Epistle choice. St Angela Merici returns to 31 May, St John Vianney to 9 August and the martyrs Cyriacus and companions to 8 August. When 9 August is Sunday, the book anticipates the Vigil of St Lawrence on Saturday. [Calendar and source pages](../../../src/sources/calendars/roman-pre-1955/propers.yaml) · [Common, PDF p. 992](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=992)

## Dated formularies with unresolved source conditions

In the earlier calendar, 106 fixed-date formularies still contain at least one
appointment whose condition comes from the 1962 book. Each appears once each
civil year from 2027 through 2036, yielding 1,060 candidate selections. The
count includes candidates that are commemorated or impeded on a given date.
Four transferred Annunciations bring the decade total to 1,064 partial selections.
They occur on 5 April 2027, 9 April 2029, 5 April 2032 and 2 April 2035,
in addition to the ten March 25 entries. The two tables describe the
1,060 selections on the nominal dates, first by the affected parts of the
Mass and then by the source formulary in the projection.

| Parts whose appointment remains unresolved | Formularies | Dated selections |
| --- | ---: | ---: |
| Chants only | 48 | 480 |
| Chants and alternative readings | 45 | 450 |
| Alternative readings only | 7 | 70 |
| Chants and other Propers | 4 | 40 |
| Chants, readings and other Propers | 2 | 20 |
| **Total** | **106** | **1,060** |

| Projected formulary or Common family | Formularies | Dated selections |
| --- | ---: | ---: |
| Own dated formulary | 32 | 320 |
| One martyr outside Eastertide | 21 | 210 |
| Several martyrs outside Eastertide | 14 | 140 |
| Martyrs in Eastertide | 5 | 50 |
| Virgins | 13 | 130 |
| Holy women who were not virgins | 9 | 90 |
| Supreme Pontiffs | 5 | 50 |
| Confessor bishops | 2 | 20 |
| Feasts of the Blessed Virgin Mary | 3 | 30 |
| Dedication of a church | 2 | 20 |
| **Total** | **106** | **1,060** |

In fourteen direct formularies, only the Alleluia and Tract require dated collation. The offices of Fabian and Sebastian and of Agnes both
substitute the Tract after Septuagesima. Their verses differ, and Agnes has
a composed opening before the psalm verses. For six Doctors who were not bishops, the earlier calendar appoints the seasonal chants of *In medio*. Five dated entries refer to the Common directly. Anthony of Padua’s entry in the Bonn volume gives the older *Os justi*. The Congregation of Rites changed his Mass to *In medio* with his own three prayers in 1946. The reader preserves the Roman Missal’s separate instructions for the orations and verifies the source of the borrowed Eastertide chant. Lawrence of Brindisi, the seventh apparent parallel, entered the universal calendar in 1959. [Fabian and Sebastian, PDF p. 616](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=616) · [Agnes, PDF p. 618](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=618) · [Peter Canisius, PDF p. 694](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=694) · [Common of Doctors, PDF pp. 990–991](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=990) · [June 1946 decree, p. 291](https://www.vatican.va/archive/aas/documents/AAS-38-1946-ocr.pdf#page=291) · [John XXIII’s apostolic letter, 1959](https://www.vatican.va/content/john-xxiii/la/apost_letters/1959/documents/hf_j-xxiii_apl_19590319_celsitudo-humilitate.html)

Among the 70 selections with only readings unresolved are the 20 January
uses of Telesphorus and Hyginus. The earlier book permits readings from
elsewhere in the same Common, subject to an expressly appointed reading or
a Mass required as printed. Its supplement includes a further Epistle by
reference to June 19. The two Epistles presently modeled by the later corpus
leave this set incomplete. [Telesphorus, PDF p. 152](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=152) · [Hyginus, PDF p. 163](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=163) · [Rule for the Common, PDF p. 969](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=969) · [Additional readings, PDF p. 975](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=975)

After resolving St Joseph’s seasonal chants, the review traced 115 fixed-date entries with an inherited condition to the Bonn sanctoral calendar. The reader now opens all 112 dated entries present there. Seven already had their dated opening and 105 have newly verified links. Gregory Barbarigo, Anthony Mary Claret and Lawrence of Brindisi were later universal appointments. The first two were added by the 1960 calendar changes, the last in 1959. The links preserve dated alternatives and variant readings, including the older Mass for Anthony of Padua and the October 7 commemorations. [Registered witness locations](../../../src/sources/inventories/roman-pre-1955-missal-witness-links-v1.toml) · [1960 calendar additions, p. 707](https://www.vatican.va/archive/aas/documents/AAS-52-1960-ocr.pdf#page=707)

Removing the three later universal appointments also changed the Mass on the freed dates. For example, June 17 falls within the Corpus Christi octave four times and within the Sacred Heart octave once. On those days the Office is of the octave and its Mass is that of the feast. Across all free dates in the decade this rule appoints ten Masses of Corpus Christi and six of the Sacred Heart. On July 21 Praxedes is principal in seven years. The two Marian Saturdays and one Sunday preserve their own standing. [Earlier calendar rules](../../../src/sources/calendars/roman-pre-1955/rubrics.yaml)

The separate Blessing and Procession of Palms precedes the Palm Sunday Mass.
Its Lesson and Gospel belong to that service. The Mass provides a link to the
service on each of the ten Palm Sundays, preserving the annual Mass candidate
count. [Blessing, PDF p. 275](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=275) · [Procession, PDF p. 280](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=280) · [Return to church and Mass, PDF p. 282](https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page=282)

## Reproduction

The registered release contains 13 browser data products and 31,622 files. Its aggregate is `b70c1dbe51eada04fd1b1b399391a79db623892c2c780be93e8ffb8c214c1929`. The product recorder verified two independent cold builds for changed families. A separate comparison matched every reviewed reading file byte for byte against the registered release, including 511 files for the 1920 typical edition, 510 for the 1962 typical edition and 639 for the 2008 emended reprint. The matching navigation indexes were also checked separately in each edition. [Registered browser products](../../../release/browser-products.json)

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

The registered completeness check validates its 15 reporting dimensions and identifies 39 unresolved cells across the three editions. The strict readiness command considers use of the 1962 typical edition and the 2008 emended reprint and exits 1 for incomplete readiness. The full decade browser and terminal runs returned zero unexpected rendering or appointment failures. Source-limited selections are included in the counts above. The calendar applies its recorded universal and territorial rules. An annual or local Ordo can supply further evidence about what a particular church celebrates.
