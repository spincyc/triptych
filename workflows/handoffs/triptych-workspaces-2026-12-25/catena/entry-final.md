## Catena Omnia: reading page, whole-book commentaries and cost, 23–24 December 2026

<!-- promised-deliverable: catena-reader-and-data-2026-12-23 -->

The request was to rebase on `main`, review the whole of Catena Omnia afresh,
judge its page for elegance, completeness and speed, and make it the best
resource for studying commentary on every book. A second request asked for
less memory and processor time in each job. The work is on `feature/catena`
from `fa82dc30d0`. On 24 December the maintainer asked for it to be published
to `main`.

**New texts in English.** Each passage is linked to its Vulgate verses.

| Work | Passages | Commit |
| --- | --- | --- |
| Gregory the Great, *Moralia* on the whole of Job | 1,489 | `33fb59d03b` |
| Robert Bellarmine on the Psalms | 1,613 | `072684c223` |
| Augustine, *Enarrationes in Psalmos*, Oxford translation | 2,203 | `072684c223` |
| Thomas Aquinas, *Catena Aurea* on Luke and on John | 436 | `573739d3b3` |

**A second voice for the books that had one.** Nineteen commentaries of Bede and
Rabanus Maurus add 6,800 comments in Latin and English. The Latin follows the
Latin Wikisource transcription of Migne.

| Work | Comments | English made for Triptych |
| --- | --- | --- |
| Rabanus Maurus on Numbers | 505 | 505 |
| Rabanus Maurus on Deuteronomy | 293 | 293 |
| Rabanus Maurus on Josue | 173 | 173 |
| Rabanus Maurus on Judges and Ruth | 247 | 247 |
| Rabanus Maurus on the four books of Kings | 645 | 645 |
| Rabanus Maurus on Paralipomenon | 556 | 556 |
| Rabanus Maurus on Judith | 100 | 100 |
| Rabanus Maurus on Wisdom | 218 | 218 |
| Rabanus Maurus on Ecclesiasticus | 1,036 | 1,036 |
| Rabanus Maurus on Machabees | 359 | 359 |
| Bede on 1 Kings (Samuel) | 708 | 387 |
| Bede on Proverbs | 674 | 188 |
| Bede on Ezra and Nehemias | 278 | 118 |
| Bede on Tobias and the canticle of Habacuc | 104 | 39 |
| Bede on Acts, with the *Retractatio* | 519 | 176 |
| Bede on the Apocalypse, in Marshall's English of 1878 | 385 | 3 |

The rest of Bede's English is that of Historical Christian Faith. Rabanus on
Esther was held already; it is now cut by verse and has English.

**Machine English that was wrong.** The English of Ambrose, Jerome and Bede
that Historical Christian Faith made by machine was read against the Latin:
1,719 passages that the page showed, and 65 sections of the *Hexameron* that
it did not show singly. 1,149 passages said something the author does not
say. They are withdrawn, each with its reason, and each has a new English
text. A saved link to one of them opens the new text and says why.

**How this English was made.** Claude (claude-opus-5-6) translated it. A second
agent of the same model read every new translation against the Latin. No person
has reviewed it. The page labels it as machine translation, and it is offered
under CC BY 4.0. Where the verse, the author's own argument or the source he
copies proves a misprint in Migne, the English follows the right word and a
note says so.

**Withdrawn.** 625 Latin fragments of Cornelius a Lapide are held at
`0414b1ba5e`. Their wording differs from the printed editions. Of 45 chosen
at random, 33 had a stretch in which at least 80 per cent of the wording was
not in the 1866 print. The other Latin of the same source was sampled too and stays;
about 115 of those fragments may still contain a reworded clause. The two
Gemini studies of the Holy Family for Year B quote Latin of this kind and
need their own correction.

**Attributions.** Works of Origen, Didymus, Hesychius and Clement that
survive only in an ancient translation now say so and name the translator.
Eight study bindings were read and renewed with their dispositions.

**Locus patterns.** `33fb59d03b` widened the pattern on the record of the
*Moralia*, which made 14 reviewed bindings stale. `aeda8c5357` restores the
record and puts the further loci in
`src/sources/inventories/source-locus-patterns-v1.toml`, where they move no
fingerprint. The same file serves Augustine on the Psalms, whose record has
621 reviewed bindings.

**Collection.** The register counts 113,789 distinct passages, against 94,280
on `fa82dc30d0`. Every canonical book and chapter that had commentary still
has it. Of 35,804 verses, 88.5 per cent now have at least two commentators and
60.9 per cent at least three. Before the texts of Bede and Rabanus these
figures were 74.1 and 51.5 per cent. Ecclesiasticus rose from 3 to 99 per
cent, Wisdom from 5 to 99, Ezra from 2 to 80 and Judith from 6 to 70. The
books that still have least are 2 Machabees (16 per cent), Nehemias (43),
2 Paralipomenon (51), Esther (52) and Baruch (64).

**Size.** The assembled site is 839.6 MB in 11,754 files. The limit is
850 MB, and a warning is given at 12,000 files.

**The page.** One reference box opens any chapter, verse or range, or
searches the words of the commentary. The list gives each work once with its
author and date, orders by work or by verse, and keeps passages mentioned in
passing apart from comment on the chapter. A text loads when it is opened.
[`guidance/catena.md`](guidance/catena.md#the-page-as-it-stands) describes
the page. On John 3 the data for a chapter fell from 418 to 88 KB and the
elements on the page from 7,659 to 809.

**Memory and processor time.** Each result was compared with the old one and
agreed. The figures are for one job on a busy host.

| Job | Before | After |
| --- | --- | --- |
| Source validation | 2,169 MB and four helpers of up to 617 MB; 286 s CPU | 928 MB, no helpers; 149 s |
| One tool loading the library | 1,694 MB; 17 s | 646 MB; 9 s |
| Held-corpus audit | over 3,200 MB, stopped unfinished after an hour | 1,131 MB; 247 s |
| Collection check | over 2,000 MB, stopped unfinished after an hour | 588 MB; 218 s |

The passage texts now stay in `build/parsed-cache` until a tool reads them.
That store answers only for the exact bytes of the source file. It serves a
single processor too, which is how the release gates run: there, validation
of the enlarged library took 963 MB and 149 s without the library cache. With
an empty store the first run still parses every record and needs about 2,200 MB.

**Checks.** The whole site was assembled from `83628fcc23` and is within its size
limits. The local verification of the assembled site was still running when the
work stopped, and only four of the 18 deployment source checks had finished (all
four passed). Source
validation, the collection check, the audit and the registers pass, and so do
the Catena's own tests. The browser gate over the assembled site passes 1,972
assertions and fails 90. All 90 are touch targets on a phone: the shared site
header is 34 pixels wide where 44 are asked, on all nineteen pages, and the
Catena's heading link was one pixel low; the correction has not been looked at in
a browser. Inherited and
unchanged on `main`: nine tests of the Mass propers in `test_public_alpha`,
three of the terminal reader on the reading plan and church law, and one in
`test_browser_collisions`.

**Open.** The maintainer has not yet decided whether to publish Haydock's
notes on 27 Old Testament books, which are prepared but not installed.
