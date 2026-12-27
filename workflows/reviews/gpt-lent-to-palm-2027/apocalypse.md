# When was the Apocalypse written?

## Source review, 27 December 2026

The [Vigil review](../gpt-winter-handbooks-2026-12-26/guides/p09es.md)
and the [U.S. Spanish study’s research](../../../src/gpt/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s09-epiphany-of-the-lord-abc-vigil/research/scope.md#L272)
identified a missing qualification. Alfred Durand dates the Johannine
writings to about A.D. 90–100 and adds “except perhaps the Apocalypse.”
He attributes the earlier proposal of about A.D. 68 to modern critics.

I checked [the printed sentence](https://archive.org/download/catholicencyclop14char/page/533.jpg)
in *The Catholic Encyclopedia*, XIV, New York, Robert Appleton Company,
1912, p. 531, second column, III (d). The image service numbers that page
533. The [title](https://archive.org/download/catholicencyclop14char/page/n8.jpg),
[imprint](https://archive.org/download/catholicencyclop14char/page/n9.jpg),
[article heading on p. 530](https://archive.org/download/catholicencyclop14char/page/532.jpg)
and [signature on p. 537](https://archive.org/download/catholicencyclop14char/page/539.jpg)
identify the edition and author. The printed wording agrees with
[New Advent](https://www.newadvent.org/cathen/14530a.htm) and
[the retained text, line 35](../../../src/sources/works/catholic-encyclopedia/volume-14/editions/new-york-1912/artifacts/newadvent-14530a-0a19aa2c-article-text/newadvent-14530a-0a19aa2c-article-text.txt#L35).

Christian Van den Biesen gives Domitian’s reign as A.D. 81–96 and
reports a tradition placing the exile near its end. He explains the
apparent setting under Vespasian as a literary device. I checked
[“Apocalypse,” volume I, 1907](https://www.newadvent.org/cathen/01594b.htm)
against the [retained text, lines 33, 117 and 131](../../../src/sources/works/catholic-encyclopedia/volume-1/editions/new-york-1907/artifacts/newadvent-01594b-7f47696f-article-text/newadvent-01594b-7f47696f-article-text.txt#L131).
Both retained articles matched their recorded SHA-256 values. The print
collation covered Durand only.

The [shared composition record](../../../src/sources/chronology/composition.yaml#L1581)
now quotes Durand’s reservation in the date label and gives the short
table its own qualification on that candidate. The two disputed intervals
now appear separately. The 68 proposal remains in the account of Durand’s
evidence, outside the traditional candidates. The separate critical
profile supplies only an attestation in the 1598 Clementine Vulgate.
Neither interval dates the heavenly Jerusalem.

## Affected studies and syntheses

Resolving the 1962 appointments and the postconciliar studies’ own
citations identified nine leaves. Each has the table in the study and
synthesis, giving 18 readers. None of their homilies uses the table.

| Celebration | Language | Provider | Passage |
| --- | --- | --- | --- |
| 1962 Christ the King | English | Claude and GPT | Introit, Apoc. 5:12 and 1:6 |
| 1962 All Saints | English | Claude and GPT | Lesson, Apoc. 7:2–12 |
| U.S. All Saints | English | GPT | First reading, Apoc. 7:2–4, 9–14 |
| U.S. Epiphany Vigil | English and U.S. Spanish | GPT | Communion, cf. Apoc. 21:23, 24a |
| U.S. Epiphany Vigil | English and U.S. Spanish | Gemini | Communion, Apoc. 21:23 |

I compared the live assemblies before and after the change. In each
leaf the changed files were `research/chronology.toml`,
`research/chronology-annotations.tex`, `research/chronology-table.tex`
and `generated/scriptural-date-location.tex`. Expanding the tables with
the web converter changed only the Apocalypse row in each. Both
presentation versions retain the two dates and the qualification.
The [Spanish edition convention](../../../guidance/liturgy/postconciliar-propers.md#L319)
keeps shared chronology wording in English.

## Rechecking the change

These commands regenerate the current content in memory. The
[assembly contract](../../../guidance/document-schemas.md#L158) makes
saved snapshots optional. Omitting `--check` on the last command
materializes them. This review left all provider files untouched.

```sh
tools/tpt scripture-chronology query Apoc.21.23 --evidence
tools/tpt scripture-chronology query Apoc.21.23 --profile catholic-critical-v1
roman=liturgy/roman-rite
old=$roman/1962/propers/temporal
en=$roman/postconciliar/roman-missal-third-edition-en-us-2011/propers
es=$roman/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers
vigil=temporal/pc-s09-epiphany-of-the-lord-abc-vigil
tools/tpt proper-chronology annotations --provider gpt --document "$es/$vigil" --format text
tools/tpt document-types refresh --check \
  --leaf "claude/$old/f01-christ-the-king" --leaf "gpt/$old/f01-christ-the-king" \
  --leaf "claude/$old/f02-all-saints" --leaf "gpt/$old/f02-all-saints" \
  --leaf "gpt/$en/general-calendar/pc-r07-all-saints-abc" \
  --leaf "gpt/$en/$vigil" --leaf "gpt/$es/$vigil" \
  --leaf "gemini/$en/$vigil" --leaf "gemini/$es/$vigil"
```

All nine assemblies passed. For all 405 verses of the Apocalypse,
the default and traditional profiles returned the same two disputed
composition dates. The critical profile returned attestation only.
Apoc. 1:9 retained its separate event. Checks of John 1:1 and the first
verse of each of his three letters found no new exception.

The [regression test](../../../tools/tests/test_proper_chronology_page.py#L64)
failed on the old combined span, then passed. All 35 tests in
`PageTests` and `CompactOrientationTests` passed, as did five focused
checks on the Patmos event, provider agreement, passage coverage and
epistle dates. This review covered source evidence, live TeX and the
web converter’s table expansion. It did not inspect a finished website
or typeset guide. The two GPT Vigil syntheses have the longest tables
in this set, with 45 rows each.
