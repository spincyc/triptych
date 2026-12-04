# Source audit: What the Church Asks

Each source is bound in `source-bindings.toml`.

## How the sources were read (2026-12-03)

| Source | Reading |
| --- | --- |
| *Missale Romanum* 1962, Latin | All 893 prayers read in `src/sources/calendars/roman-1962/propers.yaml`. Page and number of each quoted prayer come from `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml`, which records the collation with the facsimile. The facsimile was not opened again. |
| Lasance 1945, English | Text as recorded in `roman-1962-proper-translations-v1.toml`, then compared with the tracked text of the missal at the printed page. Differences found were optical errors only (lost drop capitals, broken columns). |
| Lefebvre 1925 and Cummiskey 1861, English | Text as recorded, then matched word for word with the registered page texts. |
| Second Sunday after Pentecost, Collect | No received English in the translation inventory. Read in Lasance, p. 641. |
| General Rubrics of the Roman Missal (1960), no. 299 | Read in the registered text of *Acta Apostolicae Sedis* 52, p. 648. |
| Collect for rain | Latin and English read in Lasance, p. 1497. The 1962 Missal's occasional prayers are not in the registered text, so this Latin has not been compared with it. |
| *Actiones nostras* | Lasance, p. 262, has "every prayer and wish" for *oratio et operatio*. The closer English of the thanksgiving after Mass, p. 1811, is used. |
| Augustine, Letter 130 | Read whole in the registered CCEL text, with the editor's note on Proba. |
| Augustine, *Confessions* X.29.40; Cyprian, *On the Lord's Prayer* 8; Eusebius V.24.18 | Read in the registered CCEL texts. Not compared with printed pages. |
| Aquinas, I q. 25 a. 3; II-II q. 83 aa. 5, 6, 9, 17; III q. 83 a. 1 | Read in the registered Gutenberg texts of the English Dominican translation. |
| Old Gelasian (Wilson 1894), pp. 224-233 and introduction | Read in the tracked text. The article gives no century. Its "before the days of Charlemagne" follows the opening of Wilson's introduction. Each of the sixteen Masses compared with the Fifth to Twentieth Sundays after Pentecost. The twelfth has another Collect, with the Secret and Postcommunion of the Sixteenth Sunday. |
| Douay-Rheims | Each verse read in the registered verse text. |

Every quotation in the body longer than a word or two was also searched for by
script in the text of its source. The only ones the search missed are three prayers in Lasance whose first
letter is a drop capital; these were read by eye.

## Grades

- Scripture: the word of God.
- Missal prayers: the public prayer of the Church.
- Augustine, Cyprian, Aquinas: the teaching of Fathers and a Doctor.
- Eusebius, Wilson, the notes in Lasance and in the patristic volumes: history.
- The article's own: setting particular prayers beside the petitions of the Our
  Father, the headings of `petitions.tsv`, and the way of praying a Collect.

## Word counts checked by reading

| Statement | Check |
| --- | --- |
| No "I", "me" or "my" | Every first-person singular form searched: none. |
| "Without thee" in six prayers | *Sine te*, *sine quo*: six, all Collects after Pentecost. |
| Reasons with *quia* | Seventeen uses read. Three mean "that" (after *qui conspicis*). The other fourteen plead our need or God's goodness, except Saint Stephen's Collect, which gives his feast as the reason. |
| *Excita* six times | Four in Advent, the last Sunday, Saint Josaphat. |
| "Riches" three times | *Divitiae*: God's grace, God's mercy, the Heart of Christ. |
| Fasting from sin six times | All on Lenten or Ember days. |
| Bodily health or the needs of the present life | All 28 read: each asks also for the soul or for eternity. |
| Protection or deliverance and nothing more | 51 prayers coded D alone or D with S, all read. Nine name sin, the devil or hell as the danger, or name the mind with the body. The other 42 ask for defence or for relief from trouble. |

## Left out

- A canon of an African council on addressing prayer to the Father: not in the
  registered text.
- *Lex orandi, lex credendi*: no registered text at its source.
- The age or author of single prayers, apart from the Old Gelasian Sundays.
- Prayers with no received English that renders the Latin, among them those of
  Saint John Vianney, Saint Joseph the Workman and Saint Bartholomew. They are
  counted and not quoted.

## Weak points

- `petitions.tsv` is one reader's judgment. Where a right will begins, and what
  counts as a request for faith or light, are its softest boundaries.
- The two-word rule for calling two texts one prayer is a choice. Stricter rules
  give 911 and 954.
- Some English is freer than its Latin, for example Lasance's *Excita* ("Bestir",
  "Arouse") beside Lefebvre's "Stir up".
