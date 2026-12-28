# Reading Lent II through Palm Sunday on the web

[The twenty study records](CYCLES.md) cover the source reviews and the
independent reading of each canonical web conversion. Here the question
is whether a reader can reach the corresponding text, follow its notes
and use the tables on a narrow screen. These checks include the shorter
companions. The companion inspections here are functional and sampled
visual checks. The individual study records reserve the declaration of
independent web review for the canonical edition. The [review of the
volume inventory](containment.md) accounts for the later correction
to the evidence used by seventeen studies.

## Scope

The 62 new readers comprise twenty studies, twenty syntheses, twenty
homilies and the two 1962 Passiontide handbooks. The two revised U.S.
Lent handbooks bring the inspection set to 64. At each of the three
widths, the checks covered all 64 in Chromium. Each preview used the
local reader template, the converted Markdown and the language assigned
to that publication.

| Preview width in pixels | Readers | Tables | Tables with horizontal scrolling |
| ---: | ---: | ---: | ---: |
| 320 | 64 | 112 | 82 |
| 390 | 64 | 112 | 82 |
| 1280 | 64 | 112 | 0 |

The checks looked for duplicate identifiers, missing fragment targets,
incorrect language, empty text, missing revision times, page overflow
and tables extending past the viewport. The previews had 5,666 links
to locations on the same page, including 1,700 footnote return links.
Each reader displayed a single revision time.

The first simultaneous test of keyboard scrolling reported ten failures
after a fixed wait. Checking the Lent II syntheses separately showed
movement in both. A second run gave one tab at a time focus and waited
for a change in scroll position after the right arrow key. Each of the
82 wide tables at 390 pixels took focus and scrolled.

## Seeing the alternatives on Palm Sunday

A separate inspection of both U.S. studies at 390 and 1280 pixels checked
the 41 rows of each chronology against the evidence. The Spanish study
alerts readers that some notes are in English. With the fallback fonts
and again with the repository fonts the tables stayed legible. The two
language editions keep their own handling of Mark 15:28, omitted in
English with a notice and retained in Spanish.

In both languages the short Passion ends at Mark 15:39. The Spanish
heading “Final de la forma larga” marks the resumption at the same
level. The English study identifies the burial as part of the long form
alone. Its heading remains subordinate to the short-form heading, as
the independent web reviewer observed.

## Companion sample

The English homilies for U.S. Lent II and Palm Sunday in 1962, and
the Spanish syntheses for Passion Sunday in 1962 and U.S. Palm Sunday,
received an additional visual check at 320 and 1280 pixels. Titles, body
text, notes and references stayed clear of the toolbar. Section and
footnote links landed about 24 pixels below it. At the narrow width
long choices in the selector were shortened but the full titles remained
visible on the page. The two Spanish chronology tables use English
headings and descriptions. At 320 pixels each scrolled 304 pixels
inside a 256-pixel column, bringing the last column into view.

## Assembled site on 28 December

The local site at `4aae214ddb` passed verification for GitHub Pages.
All 64 readers and the four catalogs matched their site checksums. Each
catalog linked to the intended language and edition. Every reader had
a title, one main element and the alternate link for its own language.
All 64 Markdown texts in the site data matched the review copies byte
for byte. For Palm Sunday in 1962 the notices for 827, 838 and 843
appeared next to their texts in both languages.

Chromium opened all 64 installed pages at 320, 390 and 1280 pixels,
192 checks in all. Every reader had a single revision time. All 5,730
links within pages had destinations, including the 1,700 footnote
returns. There were no duplicate identifiers or page overflows. The
112 tables had the same distribution of widths as in the previews.
All 82 wide tables at 390 pixels took focus and scrolled by keyboard.

The corpus refresh and independent check of the reader indexes
agreed on 263,204 files and 208,127 records. No release binding was
stale. The [site measurements](compression.md) and the [native print
comparison](print.md#native-compilation-on-28-december) refer to
the same local revision. Live publication remains with the maintainer.
