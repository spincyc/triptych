# Winter maintenance checks · 26 December 2026

## Shared sources

The right column on printed p. 242 of part 2 of Neale and Forbes (1858),
scan leaf n262, locates the *Ad Pacem* under *Missale Vesontionense*.
The catalog identifies that book with the Bobbio Missal. This establishes
one constituent of the collection. The containment inventory leaves the
other books and marginal parallels unlisted. The source containment check
accepted the partial entry among 360 containers and 8,382 constituents.

The regenerated Mass commentary worklist covers 1,238 of the 1,239
Masses it enumerates. Its diagnostic totals include 368 unresolved
passages and four refused loci. These are limits of the underlying
coverage. The check here tests faithful regeneration. The harvest and
inheritance suites passed 23 tests.

In the 1962 entries for Epiphany and the commemoration of the Baptism,
the same twenty works remain in each entry. Nine works per entry now
point to Psalm 71, verse 2, where the sung petition begins in the Bible.
The distinction from the Missal's verse number is documented in the
[comparison of the earlier conversions](original-conversions.md).

The Gemini source review classified six Spanish publications, including
the two biographies, the novena, the daily prayers and the two histories
of biblical translation. Its inventory check covered 164 publications,
4,932 source files and 17 owners.

## Reading the two calendars

The Lectern comparison already had both calendars' days. Supplying both
to the comparison view avoids a second request for the other rite's
packed year through the terminal reader. The tests exercise both
entrances, the formulary choices, the borrowed Mass notice and the
links into the indexed reader. The first focused run passed 27 tests
with the previously prepared index.

On October 2, 2026, the Holy Guardian Angels memorial has its own Gospel,
Matthew 18:1–5, 10. The dated postconciliar reading uses the weekday's Job 38 and
Psalm 139, from Friday of week 26, Year II. Reusing the browser's memorial
selection in Lectern puts those readings in Day and in either comparison
order. The undated formulary still offers Exodus 23 and Psalm 91. The
1962 Missal on the other side of the comparison retains Exodus 23 and
Matthew 18:1–10. All fourteen adapter cases passed against a local snapshot.

## Reading wide tables

A table that takes keyboard focus needs a name. The reader keeps an
existing label or caption and otherwise uses the column headings or the
surrounding section. In the English Sexagesima study at 390 CSS pixels,
Chromium exposed names for both tables. Right Arrow moved the first table
40 pixels. The focused conversion tests passed all 29 cases.
A further example from Pandoc has a column group between the opening
tag and the headings. The reader uses the headings in this case too.
The sixteen construct tests including that regression passed.

## Compression comparison

We took the 8,934 existing compressed JSON files from the local site and
recompressed the same input with the pinned encoder at level 10. Each
file expanded to its original bytes. The new output matched across the
two Linux runs with Python 3.13 and 3.14.

| Measurement in bytes | Previous | Revised | Saved |
| --- | ---: | ---: | ---: |
| Files on disk | 350,781,817 | 335,910,506 | 14,871,311 |
| Sum of trial archives by family | 351,509,598 | 336,689,418 | 14,820,180 |

Of these files, 174 grew by a combined 34,793 bytes, included in the
totals. The second row sums separate tar archives compressed at level 6.
The whole-site Pages check measures a different archive, including the
new publications and all other files. Its limits remain 900 MB on disk
and 600 MB compressed.
