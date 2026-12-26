# The sixteen study conversions of 22 December

## What changed before the winter corrections

The [earlier review](../gpt-epiphany-to-lent-2027/CYCLES.md) covers
sixteen studies accepted on 22 December and six accepted on 26 December.
The six later study files matched their receipts. All sixteen earlier
ones differed. This comparison uses the local browser data produced
before the winter corrections. The site's native print manifest names
`2375cf1047`. The move to `4c427b8ee1` changed the Pages budget and
left these study sources alone.

Each date in the table is a Git author time in UTC. In thirteen studies
the only difference was the revision stamp. The U.S. studies had taken
the date of the calendar change at `270e892437`. The 1962 studies had
taken the date of `e994f4279f`. These dates arrived through the shared
inputs to the Scripture chronology.

For each study I took the UTF-8 Markdown from the web edition product,
verified its SHA-256 against the product record and restored the earlier
timestamp in a comparison copy. In three cases I also restored the four
Introit references listed below. Every copy then matched its linked
`research/web-artifact.json` byte for byte by SHA-256. The receipts and
the accepted runs remain as they were. Neither an earlier date nor an
earlier reading was installed in the current text.

| Study and receipt | Earlier source | UTC on 22 Dec | UTC on 24 Dec | Difference |
| --- | --- | --- | --- | --- |
| [U.S. Epiphany Vigil EN](../../../src/gpt/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s09-epiphany-of-the-lord-abc-vigil/research/web-artifact.json) | `162d9ddbd6` | 10:08:24 | 12:44:57 | Stamp |
| [U.S. Epiphany Vigil ES](../../../src/gpt/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s09-epiphany-of-the-lord-abc-vigil/research/web-artifact.json) | `388a013729` | 10:12:02 | 12:44:57 | Stamp |
| [1962 Epiphany EN](../../../src/gpt/liturgy/roman-rite/1962/propers/temporal/10-epiphany-of-the-lord/research/web-artifact.json) | `dbcc13cac6` | 09:16:57 | 15:09:25 | Stamp and Ps 71 |
| [1962 Epiphany ES](../../../src/gpt/liturgy/roman-rite/1962/es-us/propers/temporal/10-epiphany-of-the-lord/research/web-artifact.json) | `82fa5b52dd` | 10:48:08 | 15:09:25 | Stamp and Ps 71 |
| [1962 Baptism EN](../../../src/gpt/liturgy/roman-rite/1962/propers/temporal/12-baptism-of-the-lord/research/web-artifact.json) | `b9f0c044af` | 08:36:05 | 15:09:25 | Stamp and Ps 71 |
| [1962 Septuagesima EN](../../../src/gpt/liturgy/roman-rite/1962/propers/temporal/18-septuagesima/research/web-artifact.json) | `e770cddb7a` | 08:44:59 | 15:09:25 | Stamp |
| [1962 Septuagesima ES](../../../src/gpt/liturgy/roman-rite/1962/es-us/propers/temporal/18-septuagesima/research/web-artifact.json) | `e67855264e` | 10:02:03 | 15:09:25 | Stamp |
| [U.S. Ordinary Time III EN](../../../src/gpt/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s29-third-sunday-in-ordinary-time-year-b/research/web-artifact.json) | `c84b7f2ce6` | 10:01:43 | 12:44:57 | Stamp |
| [U.S. Ordinary Time III ES](../../../src/gpt/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s29-third-sunday-in-ordinary-time-year-b/research/web-artifact.json) | `4f96130663` | 10:04:57 | 12:44:57 | Stamp |
| [1962 Sexagesima EN](../../../src/gpt/liturgy/roman-rite/1962/propers/temporal/19-sexagesima/research/web-artifact.json) | `a2cec0d1e1` | 09:51:06 | 15:09:25 | Stamp |
| [U.S. Ordinary Time IV EN](../../../src/gpt/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s30-fourth-sunday-in-ordinary-time-year-b/research/web-artifact.json) | `395d20b5f1` | 10:13:51 | 12:44:57 | Stamp |
| [U.S. Ordinary Time IV ES](../../../src/gpt/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s30-fourth-sunday-in-ordinary-time-year-b/research/web-artifact.json) | `eddf0adbc0` | 10:35:03 | 12:44:57 | Stamp |
| [1962 Quinquagesima EN](../../../src/gpt/liturgy/roman-rite/1962/propers/temporal/20-quinquagesima/research/web-artifact.json) | `f23afb7e85` | 10:16:00 | 15:09:25 | Stamp |
| [1962 Quinquagesima ES](../../../src/gpt/liturgy/roman-rite/1962/es-us/propers/temporal/20-quinquagesima/research/web-artifact.json) | `dfbdfbc85c` | 10:02:32 | 15:09:25 | Stamp |
| [U.S. Ordinary Time V EN](../../../src/gpt/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s31-fifth-sunday-in-ordinary-time-year-b/research/web-artifact.json) | `268baad4b8` | 10:14:39 | 12:44:57 | Stamp |
| [U.S. Ordinary Time V ES](../../../src/gpt/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s31-fifth-sunday-in-ordinary-time-year-b/research/web-artifact.json) | `0c9b3bc8a9` | 10:39:43 | 12:44:57 | Stamp |

## Where the petition begins

The Epiphany Introit in both languages and the English Baptism Introit
sing *Deus, judicium tuum regi da* through *filio regis*. The Missal
calls this Psalm 71, verse 1. Both the [Clementine text](../../../src/sources/bibles/clementine-vulgate/chapters/Ps/71.json)
and [Challoner](../../../src/sources/bibles/douay-rheims/chapters/Ps/71.json)
count the superscription about Solomon as verse 1. The sung words are the
first part of verse 2 in those witnesses. The calendar at `8c8103a230`
identifies the Bible verse that supplies the words. Each current study
uses that number in the table, the evidence heading and two references
back to it. Its account of the words sung at Mass keeps the distinction
between the Missal and the Bible.

To check the four places independently I converted the three studies
with their saved chronology pages, annotations and tables. The resulting
Markdown differed from the assembled reader only at those four references.
The English U.S. Vigil also had an old digest of `propers/verified.md`
in its two saved research files. The digest affects provenance alone.
