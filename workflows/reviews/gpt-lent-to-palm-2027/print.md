# Printed handbooks and chronology samples

On 27 December 2026 six independent readers each took a pair of winter
handbooks, one in English and one in U.S. Spanish. A seventh examined
the new Passiontide pair. The last two sections concern the long tables
in the Epiphany Vigil and Palm Sunday syntheses. Page numbers count
**physical pages in PDF order** from the title page. Where a
printed number differs it is given separately.

The samples cover 189 of the 504 pages in the twelve winter books and
27 of the 74 pages in the two Passiontide books. These are first inspections.
The local builds remain generated proofs.
The public readers are web editions. A successful compile alone gives no
assurance about page breaks or the usability of the books on paper.

## Which copies were inspected?

The table links to each TeX entry point. Each PDF came from
`tools/tpt print-document build` for GPT, using the main edition of
each handbook and the synthesis of each Sunday. The input count covers
the files listed in that output's receipt, including the selected
entry point, shared definitions and build tools. The checks compared
those files and the PDF with the SHA-256 values in the receipt.
The fonts, system libraries and TeX packages on another computer can
differ. Use the PDF digest to identify the copy.

The renderer was pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026).
All copies share [the preamble](../../../src/common/preamble.tex)
at `bd253037d6f7c5e8085a922ac5d6ec1d35a8da67a8c87c7f8699c1ac8bbbdb67`.
The [handbook template](../../../src/common/document-types/liturgy-reference-v1/main.template.tex)
was `001d32f4b5128062baaa6bef2030020ea8655a1ef5588cedb46c12b702889066`.
The [synthesis template](../../../src/common/document-types/proper-study-v1/synthesis.template.tex)
was `575d727fd9254e34744b4bf4672125b7d4d77ce7aae427119abbcdb2b9ac2928`.
Individual pages were rendered with `tools/tpt pdf-review`. The
reports distinguish pages examined at full size from checks of the
entire extracted text.

| Book | Pages | Pages inspected individually | Inputs | PDF SHA-256 |
| --- | ---: | --- | ---: | --- |
| [Epiphany, 1962 EN](../../../src/gpt/liturgy/roman-rite/1962/seasons/epiphany/main.tex) | 35 | 1–4, 13, 27–35 | 192 | `008184794e7d79afa3e5d0d6fb1ce5e040f2d9afe69c839ffec99334abb384db` |
| [Epiphany, 1962 ES](../../../src/gpt/liturgy/roman-rite/1962/es-us/seasons/epiphany/main.tex) | 37 | 1–4, 13–14, 27–37 | 192 | `d94d756d94290e72f9444e90894d20213b50eaa7b7d3b90f9aba64a710bd70d3` |
| [Time after Epiphany, 1962 EN](../../../src/gpt/liturgy/roman-rite/1962/seasons/time-after-epiphany/main.tex) | 35 | 1–3, 26–32, 34–35 | 194 | `c0deaf3e2750763db7bc3bd12abee1fcc5f4d16b2cc32851f3318c2d61fb0b31` |
| [Time after Epiphany, 1962 ES](../../../src/gpt/liturgy/roman-rite/1962/es-us/seasons/time-after-epiphany/main.tex) | 36 | 1–3, 24–32, 35–36 | 194 | `2c0f206e0b3c95a9d4fc41e9e69c16ff2bab4311914b5d03241c6f1578cfcab9` |
| [Septuagesima, 1962 EN](../../../src/gpt/liturgy/roman-rite/1962/seasons/septuagesima/main.tex) | 34 | 1–4, 19, 24–31, 33–34 | 191 | `1d0264537e5b36579cf305f21200d2075ecd466aa01852dd44e5b257b3a6e64c` |
| [Septuagesima, 1962 ES](../../../src/gpt/liturgy/roman-rite/1962/es-us/seasons/septuagesima/main.tex) | 37 | 1–4, 9–10, 23–32, 34, 36–37 | 191 | `a4facf504278e94a97c4900bcbfe147b732f0ceae53ac394a0311fe834f62007` |
| [Ordinary Time, U.S. EN](../../../src/gpt/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/seasons/ordinary-time/main.tex) | 52 | 1–4, 11–13, 15, 17, 30–31, 49–52 | 220 | `2e2f7d7e225a05a056496591144ef7035a76cbf0f356758785d99ba91537d0a5` |
| [Ordinary Time, U.S. ES](../../../src/gpt/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/seasons/ordinary-time/main.tex) | 81 | 1–3, 5, 8–9, 14, 19–20, 24, 30–31, 55, 77–78, 80–81 | 220 | `6fcd502a4a74edf585cc2c372f99ddeac5aeb2f58e8d8c4763dcb2ec519073de` |
| [Lent, 1962 EN](../../../src/gpt/liturgy/roman-rite/1962/seasons/lent/main.tex) | 37 | 1–3, 10, 12–13, 27–34, 36–37 | 191 | `c6af3b3ce13795ca80a968f895178fbbbac77d888bd3740567b43eee844cca8c` |
| [Lent, 1962 ES](../../../src/gpt/liturgy/roman-rite/1962/es-us/seasons/lent/main.tex) | 39 | 1–4, 12–13, 27–36, 38–39 | 191 | `d5c5563d1fd9c154e1af5d2dc9043f3190bd31f4429466e241431e9306fe113d` |
| [Lent, U.S. EN](../../../src/gpt/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/seasons/lent/main.tex) | 38 | 1–4, 10–12, 23–24, 30–31, 33–34, 37–38 | 190 | `e112780a61b9ffff1153d91e2a2cfccc868eb1261381cf7fd39eb6412af87920` |
| [Lent, U.S. ES](../../../src/gpt/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/seasons/lent/main.tex) | 43 | 1–5, 11, 21–24, 33–34, 37–38, 41–43 | 191 | `3dd37d3fea49589144156d9a4345caf5a281e290d69ab103da6f10ab194a3834` |
| [Passiontide, 1962 EN](../../../src/gpt/liturgy/roman-rite/1962/seasons/passiontide/main.tex) | 37 | 1–4, 29–33, 35–37 | 194 | `1511a36a780b311d5b8164ee3d8fe7d939d60987189c70ec04f040844dd26ab0` |
| [Passiontide, 1962 ES](../../../src/gpt/liturgy/roman-rite/1962/es-us/seasons/passiontide/main.tex) | 37 | 1–4, 27–37 | 193 | `096c4fb6f44dc834b7f01aff3ebccba7cd2f1fec6385761436c4fb156e73bf43` |
| [Epiphany Vigil, U.S. EN](../../../src/gpt/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s09-epiphany-of-the-lord-abc-vigil/synthesis.tex) | 11 | 2–3 | 1880 | `35022e2e15d82d5a33cfce9ddd23dbdee1d645350099d874c160a7783b8ead52` |
| [Epiphany Vigil, U.S. ES](../../../src/gpt/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s09-epiphany-of-the-lord-abc-vigil/synthesis.tex) | 12 | 2–3 | 1880 | `4abc12b27f9258a8016131fca62eeacc6e14de71551bb98ad135403465660911` |
| [Palm Sunday, U.S. EN](../../../src/gpt/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s16-palm-sunday-of-the-passion-of-the-lord-year-b/synthesis.tex) | 12 | 1–12 | 1890 | `8472bd6e903ae6740b656a4424830d0b81a03e9df9175da64f85f6541a9f44da` |
| [Palm Sunday, U.S. ES](../../../src/gpt/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s16-palm-sunday-of-the-passion-of-the-lord-year-b/synthesis.tex) | 12 | 1–12 | 1890 | `870b3726703efe52a48e5ca3104a84142637fa46f501706c963be22ad8d9f791` |

## Finding the right text on paper

The calendars and the courses of daily prayer could be followed. The
most frequent difficulty came when a link in the PDF was the only
way to identify a prayer or a longer reading. A section number would
also work on paper. A page reference to the last sheet needs care,
since the [colophon](../../../src/common/preamble.tex#L271-L275)
suppresses the printed number there. The section heading is still
visible. No clipping or overlapping type was reported on the handbook
pages sampled.

### Epiphany, 1962

Both January 13 routes lead back to A.12. On a Sunday the reader
takes A.10 first, on a Saturday A.11. The table fits on one page in
each language (33 and 34). The two references to “the prayer of the
star” on English p. 29 point to the collect B.3, whereas the heading
“The star” in B.2 names an antiphon. The Spanish “oración de la
estrella” on p. 28 leads to B.1.1 on p. 30. Only B.1 appears in the
contents. In `90-the-daily-course.tex`, give the numbers and call
the prayer a collect. The January 5 direction to Gregory in English
needs §5.4, p. 13. Check the split of the English verses in B.6 and
of Spanish B.2.2 across pp. 31–32.

### Time after Epiphany, 1962

The 88 English and 75 Spanish contents entries led to the right pages.
A.6 handles the February 2 substitution and the return to the weekly
course. In `90-the-daily-course.tex`, English p. 27 needs locators for
the authors. The second Wednesday prayer title splits across pp. 27–28.
Spanish pp. 24 and 28 also presume live links, and p. 27 leaves the
second number of Psalm 106 (107) alone. Six collects on pp. 31–32
direct the reader to the shared ending. Give B.3, p. 30, in
`92-prayers.tex`. The feast's own collect includes its ending.

### Septuagesima, 1962

Both books give 18 entries. All 72 English and 77 Spanish contents
headings were found on the pages indicated. On English p. 26, A.2.1,
the optional reading about Servulus is §7.7, “Keeping the seed”, p. 19.
The Spanish instructions on pp. 4, 9 and 23 refer to a link or an
indicated page. For example, the comparison of occupations in the
first entry leads to §4.4, “La mesa y el trabajo”, p. 10. Give those
destinations in the daily course (`90-daily-course.tex`). Keep the
final 6 with its Torres Amat reference on Spanish p. 36.

### Lent, 1962

All 90 English and 83 Spanish contents entries matched, including the
last page with no visible folio. The 36 entries per book lead to
identifiable prayers. On English p. 10 and in both books on p. 27
the authors' names serve as links. Augustine on Ash Wednesday is a
case where the link leads to §5.1 on p. 12 and the passage itself
comes in §5.2 on p. 13. Give the second location as well. On Spanish
p. 3, index the twelve psalms and canticles in B.7. A reader following
the final Saturday on p. 29 must otherwise search for “El Señor me
pastorea” on p. 34. English B.2 and Spanish B.3 place a heading on
p. 30 with the collect overleaf. Spanish pp. 31–32 also separate the
short Vespers antiphon from its directions. Check the Wednesday
entries across English pp. 28–30 for single lines left behind.

### Ordinary Time in the United States

Both editions give the 34 weeks in order, all 99 Sunday numbers from
64 through 162 and all 204 weekdays from 305 through 508. In English
the Trinity heading on p. 11 needs the first reading row from p. 12.
The Week 15 prayer on pp. 30–31 separates a one-line verse from its
label (`23-feasts.tex` and `45-week-15.tex`). Give §A.2 on p. 50 as
the destination of the note on canon 916 from p. 17. On Spanish p. 9,
§1.2 needs a reference to the index at ii–vii beside the week
numbers. In `30-fiestas.tex` the last line of the St Andrew entry
falls on p. 20 above the next chapter.

### Lent in the United States

Both books contain the 44 days from Ash Wednesday to Holy Thursday.
All 86 English and 81 Spanish contents entries led to the expected
pages. In English “Pray Thirst” on p. 4 needs §3.5.4, p. 11
(`05-finding-today.tex`). On p. 31 keep the response marker with
“Gloria, laus.” A final “Triduum.” stands alone on p. 34. In Spanish
the Tuesday Mass and Office references break across pp. 21–22.
The number IV stands alone after “Salterio” on p. 23. Holy Wednesday's
exercise opens p. 34 just before Holy Thursday.

### Passiontide, 1962

Both daily courses contain 17 entries. All 86 English and 92 Spanish
contents entries matched their destinations. The examples lead to
St Joseph on March 19 and Holy Thursday on March 25. English p. 4
calls the Holy Thursday chapter “The supper of the Lord”. Give the
indexed title. A line of Augustine falls overleaf from its introduction
on pp. 29–30 (`60-the-vigil.tex`). The instructions for readings on
English p. 30 and Spanish p. 27 rely on links. On Spanish p. 28 the
“salmo del cáliz” is B.10 on p. 31. Its title in the contents is
“Al dar gracias por la Eucaristía”.

### Epiphany Vigil in the United States

Both concise studies retain all 45 pairs of dates and contexts.
The Communion row on p. 3 cites Apocalypse 21:23 and 21:24a and keeps
Durand’s exception beside the second proposed date. Both tables
repeat the headings without splitting a passage group. In English the
second sheet of the table starts at Isaiah 60. In Spanish it starts at
Psalm 95 in Vulgate numbering. The table occupies pp. 2–3 in both
files. Themes move to pp. 4–5 and commentary to p. 6. Both proofs
therefore fail the [print pagination requirement](../../../guidance/liturgy/postconciliar-propers.md#L558).
A print correction needs to preserve every appointment and date
qualification in the shared chronology table.

### Palm Sunday in the United States

On 28 December two further independent readers each inspected all
twelve pages of one synthesis. The two receipts include the web
declarations as they stood at `7093fdaccb`. The subsequent inspection
entries in `b81c468046` are the only differences in the 1,890 inputs
for each proof. The PDF checksums above identify the copies inspected.

Both proofs fit the twelve-page limit. The inventory and the four
senses fit on p. 1. The table of dates and settings breaks after
Mark 14:17–25 on p. 2. It resumes with Mark 14:26–72 on p. 3. Both
proofs therefore fail the same pagination requirement as the Epiphany
Vigil pair. Themes occupy pp. 4–5 and commentary pp. 6–10. The scope
and references occupy the remainder, with little text on p. 12.

The Spanish table repeats the disputed dates of the Crucifixion four
times. Neither reader found clipped text or overlapping lines. In
both languages pp. 1, 3 and 5 identify the centurion’s confession at
Mark 15:39 as the end of the short Passion. Only the long reading
continues to the burial at 15:47.

## Native compilation on 28 December

At `c294405406` eight local partitions of `tools/tpt native-print-compile`
covered 1,398 different outputs and 31,036 pages. The first six
partitions had 175 outputs each and the last two had 174 each. All
1,048 pdfTeX and 350 XeTeX compilations passed. Each interrupted
partition ran again to completion.

The host lacked Latin hyphenation patterns. A private TeX tree used
the Latin language definition from the runtime and the TeX Live
[Latin patterns](https://ctan.math.illinois.edu/systems/texlive/tlnet/archive/hyphen-latin.tar.xz)
(SHA-256 `86a7c4156d7ff06791c841bbc794732536d445eacb783742e6728eed5d16f04c`).
The host rebuilt its XeLaTeX format there. A trial opened the host’s
optional `texfonts.map` outside the declared files. The private
configuration restricted font map lookup to the pdftex, dvips,
dvipdfmx and xetex directories and the working directory. The
check on files opened remained in force. All partitions reported
different host bytes for `kanjix.map` and `pdftex.map` and located all
29 runtime fonts.

After the source corrections all eight partitions ran again at
`4aae214ddb`, the revision of the local Pages build. The repository’s
[print verifier](../../../.github/scripts/verify-native-print.py)
matched the 1,398 receipts to the complete set of outputs and their
render identities in the assembled site. The site key was
`cf0034e68264c0a0e0025ddfa66b761c0d182aca14a40acedf0640ba4500aeb7`.
There were 1,323 two-pass and 75 three-pass compilations.

The two builds have different source dates. Every render identity
and page count agreed. The 1,048 pdfTeX PDFs matched byte for byte.
The 350 XeTeX PDFs differed in their file digests. Their extracted
text with layout and the 96 dpi color renderings of all 1,912 pages
agreed exactly. These comparisons leave the four pagination findings
above open.
