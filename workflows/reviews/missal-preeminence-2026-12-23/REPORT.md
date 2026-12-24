# Missal timeline: cold review and rebuild, 23 and 24 December 2026

**State:** commits on `feature/missal-timeline`, rebased on `main` as it stood on 24 December 2026 (`83628fcc23`). This report was written before the push; whether the site has been deployed is not recorded here.
**Readers:** every text, page and record named here was read by AI models. No person has checked them.

## What was asked

Rebase from `main`; review the whole timeline cold; judge the page, its settings and how complete
the texts are across rites, years and histories; research further and find connections; make the
Git diffs show how the Mass changed. Later the same day: use less memory and CPU for each job,
and run no tests, builds or other site-wide tools while research is still under way.

## What the cold review found

1. **The page did not answer its own question.** A visitor met tables of records, not what
   changed in the Mass, and project words stood where plain ones were needed.
2. **The Git history showed almost nothing changing.** Acts were commits, but the words of the
   Mass were not in them.
3. **Many dates and claims rested on notes, not on sources.** Files that the records cited were
   opened again, and about 1,800 fields had to be corrected.
4. **The Roman Order of Mass was held in excerpts.** Its changes between 1570 and 1970 could not
   be compared.
5. **Changes stood at the wrong act.** Psalm 42 and the Last Gospel left with the instruction of
   1964. Most of what was filed under the Missal of 1970 belongs to the Order of Mass of 6 April
   1969: *Notitiae* 6 (1970), pp. 192–193, lists what 1970 itself changed, and the list is short.
   For the priest’s own prayers at Communion this stays less certain; the booklet of 1969 was not read.
6. **Acts of Church government were counted as changes to the Mass.**
7. **A gate was failing on `main`.** `tests/tools/act-history.test` expected 59 acts where the data held 202, and the guidance gave the same old figure.
8. **One lookup in the source library loaded all of it.**

## What the research found

Each point has its sources on the page named in brackets. "First" means the first witness found here.

1. **Burchard's Order of Mass of 1502 stands behind the Missal of 1570.** Forty prayers agree word for word;
   26 small changes were found. About half the words of the four chapters compared in the rules of 1570 are his. [Roman]
2. **Shared words cross Europe.** "Have the bond of peace and love" at the kiss of peace runs from Minden about 1030
   through Mainz, Troyes and Kraków to Trier in 1608. "Hail for ever, most holy flesh" before Communion stands in
   Germany, Hungary and Portugal. The sources do not show who copied whom. [stories]
3. **Eleven small words tell the old Latin Canons apart.** Dominicans (by 1603) and Cistercians (by 1657) took
   Rome's wording in several places and went on praying for the king. [Compare, table of words]
4. **Local prayers over the gifts went out diocese by diocese**: Mainz 1602, Salzburg 1605, Trier 1608. Trier kept its
   own words at the peace. [Germany and the dioceses]
5. **France left Rome's book and came back.** At least 55 dioceses took the Paris Missal of 1738 and at least 21 made
   their own; Orléans was probably the last to take the Roman Missal, in Advent 1875. [France]
6. **Prague changed its Communion rule in three years**: once a month at most in 1388, as often as wished in 1391. [Bohemia]
7. **Rome itself undid Roman customs in the East.** In 1743 Benedict XIV annulled the changes of the Melkite bishop
   Saifi. Yet Rome approved the Ruthenian synod of 1720 and the Maronite synod of 1736, which forbid the hot water
   that it wanted the Melkites to keep. [Melkite, story of the hot water]
8. **Communion for babies ended Church by Church** in the Christian East, by decision of councils. The Ruthenian bishops of 1720
   wrote themselves that the East had always given it. [story on how the people receive]

9. **Most of the Missal of 1474 is far older than print.** Of its 970 prayers, 549 stand in the pope's own book as copied
   about 812, 104 more in its Frankish supplement, 115 more in the Old Gelasian book and 32 more at Saint Gall or Verona.
   For 170 no older book was found. These are lower limits, counted on machine-read printed editions. [How the Roman Missal came to be]
10. **Ambrose left his own Canon** around 1600, and the restored Missal of Milan of 1902 did not bring
    him back. The first eucharistic prayer of 1976 does. [Ambrosian]

11. **Mass was celebrated in Chinese at Beijing.** On 7 January 1755 Rome rebuked a missionary there for allowing it on
    great feasts. The letter names no book, so use of the Chinese Missal of 1670 is still unproved. [Asia, Africa and the Americas]

12. **Rome’s confession of 1969 has an old forerunner.** The new Mass adds sins of omission. Dominican Missals of 1484, 1553,
    1603 and 1604 already have the priest confess “thought, speech, deed and omission”, and York and Italian Benedictines name
    omission too; Roman Missals from 1570 to 1922 do not. No source read here shows that Rome took it from them. [story]
13. **Two tables show which books are alike.** One Salisbury manuscript of about 1250 and the Hereford Missal of 1502 agree in six
    customs; York and the Dominicans agree in eleven small words of the Canon. This shows likeness, not descent. [tables]

14. **A few words divided the Syrian Church.** Priests said “We break the heavenly bread” when they broke the bread. Synods of 794 or 795 and
    of 818 left the words free, but a group near Tagrit was still apart because of them about 1178. The Catholic Missal of 1922 prints them. [story]
15. **The Coptic Confession before Communion grew in two quarrels**, in 1131 and under Patriarch John V (1147–1167). [Coptic, story]
16. **Rome’s Greek book of 1754 follows a Venetian book of 1745** at most places compared, not Rome’s own print of 1526. In 1745 Rome
    refused to forbid the bowing at the entrance with the gifts, and in 1756 Benedict XIV told priests to teach what it means. [Greek]
17. **The people’s book came first.** The Liturgy was printed in Bulgarian (1907) and Slovak (1933) for the people decades before the
    altar books recorded here. [story]

18. **Bread and wine at the edge of the world.** A woman at Birka kept wine for almost three years to have it when she died, until a
    priest came. In 1326 parts of Iceland had no sung Mass for want of wine. In 1492 Rome heard that Greenland had only the cloth of its last Mass. [story]
19. **The old customs reach Sweden and Norway.** The Missal of Strängnäs of 1487 has the arms like a cross, the “bond of peace” and the greeting
    “Hail, most holy flesh”, as at Salisbury and Mainz. [stories]

20. **How Corpus Christi began.** The bishop of Liège ordered the feast in 1246 and forced nobody to receive Communion on it. In 1247 one church
    kept it, and later some of the leading clergy forbade it. Urban IV ordered it for the whole Church in August 1264, not on 8 September as this
    timeline said before. [Low Countries, story]
21. **Neighbours chose differently.** Basel rewrote its Missal after the Roman one in 1586; Chur printed its own again in 1589 and gave it up
    only in the seventeenth century. The Low Countries became Roman diocese by diocese. [stories]

## What changed

| | Before | Now |
| --- | ---: | ---: |
| Dated book states | 837 | 1,736 |
| Traditions | 289 | 370 |
| Links between two books or acts | 415 | 1,534 |
| Latin acts, with Holy Week | 202 | 219 |
| Parts of the Order of Mass and Canon followed act by act | 15 | 84 |
| Changes to those parts, each with its source | 13 | 130 |
| Eastern acts | 181 | 235 |
| Links between rites | 92 | 287 |
| Sentences that say what changed, each tied to its record | 0 | 2,467 |
| Stories told across several rites | 0 | 100 |
| Checked texts | 47 | 71 |
| Book texts of the Mass kept as commits of their own, so that `git diff` shows the change of words | 0 | 66 |
| Commits in the whole generated history | 504 | 690 |

- **The page** opens on one table: each reform across the parts of the Mass, with the words that
  changed. Three more pages set two books side by side, find a Church's books, and follow a prayer
  from rite to rite. The older views stay for closer study.
- **The Git history.** `git log -p main -- ORDO-MISSAE.txt` shows thirteen acts from 1570 to 1970.
  The build stops if a state and the act graph credit different acts.
- **The written history of the rites** (`docs/catholic-rites-history.md`) was compared with the records: 113 passages corrected, 24 of them wrong.
- **The words.** 4,642 notes were rewritten so that a reader needs no knowledge of this project.
- **Memory and CPU.** Opening the source library, now 196,256 records, takes 188 MB and 6 s of CPU; it took 1,612 MB and 17 s
  for 173,000 records when this work began. `main` had meanwhile gained a cache of its own for parsed records. The two were joined:
  records come from that cache, a job reads only those it uses, and after an edit one process rebuilds while the others wait.

## Checks

- **Independent readers** (AI models that had not written the sentences) checked the pages against
  the sources. The second read 542 sentences and followed 186 claims to their source: 55 faults, 14 of them
  wrong. The third followed about 295 claims on the French, German, Polish, Bohemian and Iberian pages: 54 faults,
  15 of them wrong. The fourth read 273 sentences on the Eastern councils, Milan, Italy and the orders: 68 findings, 18 of them wrong. The fifth read about 200 sentences
  on the Missal of 1474, the missions and England: 21 findings, 10 of them wrong. The sixth read 170
  sentences on the small Byzantine and the Oriental pages: 22 findings, one of them wrong. The seventh compared about 170
  on the Low Countries, Switzerland, the North, Hungary and Croatia with their sources: 36 findings, 14 of them wrong, six of these only wrong links.
  All were corrected or reworded. The commonest faults were calling something new when the source
  shows only that it existed, and telling an order as if it had been carried out.
- **A form check** of the new records found 136 faults in records written on the same day, among them
  equal names in two tables and evidence graded too high. All were repaired.

- **The last look at every page in a browser**, after the research had closed, still found faults, and all of these were put right:
  - The table that sets books side by side had 76 narrow columns and could not be read. It now shows one part of the Mass at a time.
  - The Canon of the Missal of 1922 was shown as read in that book. It had been carried over from 1634, and the page now says nothing about it.
  - Directions to the priest were counted as words of the prayers. Now 745 more lines in 14 Latin books are marked as directions, found by rule and then read through.
    In the Church Slavonic, Syriac, Maronite and Chaldean books they are not marked, or not fully, and the page says so.
  - Where a book prints only the first words of a prayer, the rest was shown as if printed there. The page now names what was supplied.
  - The Good Friday prayer of 1959 was missing from the states that follow it.
- **The build.** The history data were rebuilt at the end: 1,523 files, the number that the sources call for. The coverage check
  agrees with the records; it does not show that the history is complete.
- **Tests.** The tests of the acts, the text history, the catalogue, the parts of the Mass, the comparisons, the addresses of the pages and the emitted
  Git repositories pass on this state. The pages were opened at three widths, 39 views in all, without errors or sideways scrolling.
- **After the rebase.** The only conflict was in the source-library tool; its 79 tests pass. The source gate then found one document,
  the comparison of the two Missals, that cites the first reading of the Canon of 1570, now marked as superseded. Its two excerpts were
  compared with the checked reading and agree with it word for word. The calendar gate refused a second “replaced” claim for Good Friday;
  the changes of 1955 and 1959 now stand in one claim that names both acts. With these put right, every deployment gate that can be run
  here passes, and so does the full verification of the built site. The tests of the
  acts, the text history, the catalogue, the parts of the Mass, the comparisons, the page addresses, the record caches, the calendars’ departures
  and the emitted Git repositories were run again on the rebased state and pass.
- **Size of the site.** With this work the site measured 885 MB, over the limit of 850 MB that the deployment enforces. Each of the 218 comparison
  files repeated the same long list of source files; the list now stands once, which saves 39 MB, and every
  list was restored exactly from it. The site now measures 846.4 MB, and 563.7 MB compressed against a limit of 600 MB. Only 3.6 MB are left
  below the first limit (see decision 6).
- **Tests that fail and failed before.** Run again after the rebase and compared case by case with the version this work started from:
  `test_missal_coverage` has 31 failing cases against 32, all of them among the 32, and `test_source_locus_patterns` fails as before.
  `test_liturgical_rights_surfaces` has 24 failures and 8 errors against 27 and 9. One of its cases is new: it reads site data on the Ordinary that had not
  been built here before, and finds protected identities named there. No restricted record is named in the data of this timeline.
- **Not run here.** `test_source_discovery` needs a Python package that is not installed. The print checks of the deployment workflow were not run; this work changes no
  print document.
- **One command that stops, on `main` as well.** `tools/act-history corpus` refuses a calendar entry of November 2026 (Maundy Thursday,
  “Without the washing of feet”), so its documented example is out of date.

## What is still open

- On the page about Asia, Africa and the Americas, 13 of the 24 new sources were read wholly or partly in the machine text of a scan, not on the page image.
- **No Missal stands here as a whole text.** The checked texts are Orders of Mass, Canons and chosen parts. The records name 551 gaps:
  books not found, not opened, or closed to us.
- **Milan 1475**, the first printed Missal of Milan, stands in the source library with its words and the addresses of its photographs, but it is not yet compared with the other books (see decision 4).
- **Not settled by the sources read:** when the Paris Missal was last used after 1873; in which year Chur gave up its Missal; how much of the
  Lyon Mass has been allowed since July 2021; whether Armenian Catholics mix water with the wine today; whether the decree of 1890 for a Latin
  Mass in Ge'ez was taken back; whether the Chaldean Missal of 1936 was printed at Rome or at Mosul; whether Pius V took the cup back from the
  people of Hungary soon after 1564, as one collection of councils says.
- **Checked less closely:** about 40 of the 91 sentences on the North, Hungary, Croatia and their neighbours were read, but their sources
  were not opened a second time.
- **Small repairs in the records:** some books of early Rome are recorded twice under two names, and a homily of Narsai has a record but no place on a page.

## Decisions for the maintainer

1. **The old remote branch.** `feature/missal-timeline` on the remote holds 36 older commits that this work replaces.
   They are not in `main`. Keep them under an archive tag or delete the branch.
2. **Rights.** Words of 1955–1969 are withheld where the rights record has no basis for them:
   the rubrics of 1955, 1960, 1964 and 1967, Eucharistic Prayers II–IV, and the words of
   consecration of 1969. The Missals of 1970 and 1975 stay excluded.
3. **Archive.** Five packages of new page images (0030 to 0034) lie only in the workspace. They must be
   uploaded before it is removed.
4. **Milan 1475.** The owner does not allow the photographs of the first printed Missal of Milan to be reprinted, so no picture is kept.
   Its words can be compared with the other books only if a list of the addresses and checksums may stand as evidence.
5. **A person's reading.** At least one person should read the Order of Mass of 1570 and 1604
   against the images.
6. **The size limit.** With 3.6 MB left, the next large addition to any part of the site will stop the deployment. Either the limit in
   `release/pages-budget.toml` is raised again or something large is made smaller.
