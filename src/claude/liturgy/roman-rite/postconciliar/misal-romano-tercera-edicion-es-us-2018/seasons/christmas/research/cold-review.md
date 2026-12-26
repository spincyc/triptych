# Cold review

One independent reviewer, a fresh Claude reader who had not seen the research
or the drafting, read the draft on 2026-12-16 at commit `be7af33936`. After a
rebase onto the main line, that commit is `fbc7696aa0`. The reviewer read the
leaf read-only, together with the editorial standard, the series profile for
postconciliar seasonal handbooks, the author's brief and the evidence records.

The author dispositioned the findings and applied them in one fix pass on the
same day. Each defect class was swept through the whole leaf, not only at the
cited lines. The audit, the renderings record and the bindings were then
brought into line with the revised text.

**Verdict: fail, with 5 blocking and 13 advisory findings.**

## What the reviewer read and tried

- **Torres Amat.** Every block quotation and sixteen inline quotations were
  compared by script with the registered verse files of the 1883 edition. All
  match, apart from three declared differences.
- **Latin texts.** The four Breviary texts were compared with the checked 1888
  transcriptions: *Jesu, Redemptor omnium*, *A solis ortus cardine*,
  *O admirabile commercium*, and *Alma Redemptoris* with its versicle and
  oration. All are identical.
- **Fathers.**
  - Leo's Latin was compared with the Sophia Scriptura PL 54 text, fetched
    again with matching bytes. The reviewer also checked Chrysostom's
    *Hom. in Mt.* 9, 2 against Field's Greek.
  - The four Nazianzen passages were read against the standard Greek from the
    reviewer's own knowledge. All were found faithful, but the witness chain
    did not show it.
- **Saints.**
  - Neumann and Bessette were checked fact by fact against the Latin decretal
    letters.
  - The Seton paraphrases were checked against the O'Shea passage records.
- **Spanish documents.**
  - Every *Directorio* number cited was read in the Vatican Spanish text, and
    each brief quotation was checked verbatim.
  - The reviewer also checked the *Enchiridion* concession 26 §1,
    *Admirabile signum* 1-2, *Marialis cultus* 5, CCC 2181 and GIRM 355a.
- **Calendar, law and readings.**
  - The calendar was recomputed: the seven-case table, the 2026-27 days, and
    the earliest and latest end of the season.
  - The law chapter was checked against the canons, the 1991 decree, the 1966
    statement and the Hawaii note.
  - The reviewer checked the Lectionary numbers and the one-reading rule for a
    Friday Holy Family or a Monday Baptism.
- **Collects.** The incipits and histories were checked against the
  Hadrianum, 1862, 1922 and 2002 records.
- **Trials.**
  - The reviewer kept 27 December 2026 to 2 January 2027 with the book alone,
    including the day the Holy Family displaces St John.
  - The reviewer also kept the 2033 Sunday-Christmas case through appendix C.
- **Gates.** The content preflight passed. The web edition was converted for
  the word count and a reading of the rendered text. Print was not run.

The reviewer found the calendar, law, readings, Torres Amat, Latin texts,
Leo, Chrysostom, Neumann and Bessette, the *Directorio*, the *Enchiridion*,
the collects and the Seton material accurate.

## Findings and dispositions

| Id | Finding | Disposition |
| --- | --- | --- |
| PCN-001 | Appendix B gave full Spanish renderings of *A solis ortus cardine* and *O admirabile commercium*, and chapter 31 repeated the hymn's first stanza. | Fixed. Every appendix B note is now a third-person summary headed *Contenido*. Chapter 31 describes the hymn without rendering it, and chapter 10 does the same for the antiphon. Collect descriptions in chapters 30-35, 37, 40 and 44 were shortened to one-sentence summaries. |
| PCN-002 | Quotations followed by maxims that restate them. | Fixed. All fifteen cited sentences were deleted, and the sweep removed others like them in chapters 10, 12, 20, 22, 24, 26, 28, 30-38, 40, 42 and 44. |
| PCN-003 | Contrasts with positions no one holds, and apologetic hedges. | Fixed at every cited place. Chapter 35 now says only that the reading goes on with St Paul's counsels (Col 3, 18-21) and has a shorter form ending at v. 17. Similar contrasts were removed in chapters 20, 26, 28, 33, 34, 36, 38, 40, 42 and 44. |
| PCN-004 | Motives for Church practice given without a witness. | Fixed. Chapter 33 now states the history from the 1888 Breviary lesson and the 1969 calendar. No witness for *comites Christi* was found, so the term is not used. "Por eso" is dropped in chapter 35. Chapter 12 goes straight to Leo. Unwitnessed motives were also removed in chapters 30, 32, 34, 35, 38, 42 and 44. |
| PCN-005 | The book narrated itself, its method and its digitization. | Fixed. The clauses were deleted in chapters 14, 26, 40, 99 (the consultation dates and "OCR") and 95 ("Este libro", "no se consultó"). The omitted stanza in chapter 26 is marked only by [\dots]. |
| PCN-006 | The Nazianzen renderings rested on uncollated, corrupted OCR. | Fixed. All four were collated with Migne, PG 36, on page images registered under `edition.gregory-of-nazianzus.orationes.1858-migne-pg-36`. Or. 39, 15 gained an omitted clause and a corrected reading. Or. 43, 63 was corrected in its middle sentences. Or. 38, 1 and 39, 16 stood. The collation is recorded in `renderings.toml`. |
| PCN-007 | The year-end chapter omitted Christmas on a Monday. | Fixed in chapter 36: Sunday 31 December (2028). |
| PCN-008 | The short rule named Sundays that are not always Sundays. | Fixed in chapter 24: Christmas, 1 January when of precept, every Sunday of the season, and the Holy Family and the Baptism when they fall on weekdays. |
| PCN-009 | Chapters 33-35 lacked the collect promised in chapter 30. | Fixed. The incipits of St John, the Holy Innocents and the Holy Family were taken from the 2002 Missal (Biblia Clerus pages, matched to their registered SHA-256) and explained in the third person. The promise in chapter 30 was removed as plan narration. |
| PCN-010 | The Epiphany transfer was credited to the 1969 commentary. | Fixed. Chapter 40 cites *Normas universales* n. 7, read in the 1969 PDF, and appendix C cites it as well. The commentary's binding context now covers chapters 14, 29 and 37. |
| PCN-011 | *Directorio* n. 110 was missing from the references; the placing of the Child is in n. 111. | Fixed in chapter 99 and chapter 26 ("nn. 109 y 111" in substance, each number at its own clause). |
| PCN-012 | Loci sent the reader to the wrong place or to none. | Fixed. Chapter 40 cites "*Sermón* 32, 4", and the chapter 32 label reads "Sermón 3, sobre san Esteban, 1", following the Italian Office's heading. |
| PCN-013 | Appendix C called ordinary weekdays "Día de Navidad". | Fixed. Those days are now "Feria del tiempo de Navidad, con las lecturas del … después de la Epifanía". |
| PCN-014 | Nothing said that no Second Sunday after Christmas occurs in the United States. | Fixed in appendix C, citing Norms n. 7. |
| PCN-015 | The CC BY-SA note was unclear and did not match the Leo rights record. | Fixed in chapter 99. The note says the Latin was read in the Sophia Scriptura texts (with the work-page URLs), that the renderings translate the public-domain printed Latin, and that the digital text is not reproduced. It also says that the Leo page names no digitizer. Each entry links its work page. |
| PCN-016 | The Torres Amat date was inconsistent. | Fixed: "1883--1884" in chapters 05, 95 and 99. |
| PCN-017 | "Un santo de la tierra de muchos lectores". | Fixed: deleted. |
| PCN-018 | No `web-edition.toml`. | Declined. The brief forbids the author to edit web-edition inspection stamps, so the decision rests with the coordinator. |

## Review 2

A second independent reviewer, also a fresh Claude reader, read the revised
leaf on 2026-12-16 at commit `a4e2f05ff0`, read-only. The reviewer used the
editorial standard, the series profile, the liturgical-text publication policy
and the evidence records, and formed the new findings before opening the first
review. All seventeen first-review findings the reviewer was asked to check
were verified at the text. PCN-018 was left to the coordinator.

**Verdict: fail, with 2 blocking and 7 advisory findings.**

### What the reviewer read and tried

- **Torres Amat.** All 19 block quotations and the inline quotations were
  compared by script with the registered 1883 verse files. All match.
- ***Directorio*.** Every number cited was read in the Vatican Spanish text,
  with the bytes matched to the registered hash. Every quotation is verbatim.
- **Norms and commentary.** *Normae universales* nn. 7, 32-33 and 35 and the
  1969 *Commentarius* were checked.
- **Fathers.**
  - Nazianzen, Or. 38, 1, 39, 15, 39, 16 and 43, 63, against the PG 36 page
    images, with the hashes matched.
  - Thirteen units of Leo, against the PL 54 text.
  - Augustine, *Sermo* 185, 1 and *Tract. in Io.* 8, 1, 8, 3, 14, 5 and
    124, 5.
  - Ambrose, *Exp. Luc.* 2, 55, 58, 59 and 65.
  - Chrysostom, *Hom. in Mt.* 9, 2.
  - Fulgentius, *Sermo* 3, 1.
  - Gregory, *Hom. in Ev.* 8, 1.

  All were found faithful.
- **Saints.** Neumann and Bessette were checked against the Latin decretal
  letters, and Seton against the O'Shea payloads.
- **Collects, calendar and law.** The reviewer checked the collects, the
  seven-case table, the 2026-27 day list, the canons, the 1991 decree, the
  1966 statement and Hawaii.
- **Trials.**
  - Christmas on a Monday, 2028-29, failed at Sunday 24 December and worked
    from Christmas onward.
  - The Epiphany on 8 January, 2033-34, worked throughout.
- **Gates.** The content-preflight checks were run read-only. All passed.

### Findings and dispositions

| Id | Finding | Disposition |
| --- | --- | --- |
| PCN2-001 | When Christmas is a Monday, chapter 30 gave Sunday 24 December a weekday Mass (Lc 1, 67-79), and chapter 29 omitted the Sunday-24/Monday-25 pair. Chapter 29 also gave the Sunday-Christmas case, which is not two days in a row. No dated overlap of the season's start was verified. | Fixed. Chapter 30 gives the weekday Mass of the 24th only for a weekday. When Christmas is a Monday (2028, 2034), it gives the Fourth Sunday of Advent, with its own readings and its own precept. Chapter 29 now names the two real pairs: Christmas on a Saturday with Sunday 26, and Sunday 24 with Christmas on a Monday. For each it gives the Masses that meet each precept, on cann. 1247 and 1248 § 1 only. The Sunday-Christmas sentence is gone. Appendix A states the Office of Readings of the 24th for a weekday only. `calendar-verification.md` now has a dated-overlaps table, with every date resolved by `calendar-days`. |
| PCN2-002 | Seven closing maxims, a restated quotation and a relatable inventory survived the first sweep. | Fixed. The seven sentences were deleted, and in chapter 20 the *Directorio* n. 109 sentence now ends the paragraph. A second sweep of every paragraph's last sentence removed others of the same classes in chapters 10, 14, 20, 22, 24, 26, 28, 30-36, 38 and 40. It also removed customs told twice: the Christmas supper and the gifts for the poor are now told only in chapter 20, the gifts of the Kings only in chapter 40, and the crib customs only in chapter 26. |
| PCN2-003 | Metaphors, generalizations and asserted significance in chapters 12, 26, 30 and 31. | Fixed at each place. Chapter 31 has no "dos movimientos" and no "juntas forman un camino". Chapter 12 drops the hemisphere clause and "Los Padres", and names only Augustine. Chapter 30 drops "que se pasa por alto". Chapter 26 keeps only the ox and the ass with Is 1, 3. |
| PCN2-004 | Seton's Epiphany of 1805 was told twice, and two paraphrases drifted from O'Shea. | Fixed. Chapter 28 ends at her husband's death. Chapter 40 says she read Bourdaloue's sermon for the feast, which, on the Magi's question, concludes that the star of faith, once lost, must be sought where alone it is found; "se preguntó dónde estaba su estrella" is gone. Chapter 32 now reads "una joven que se tenía por miserable en aquella casa, como ella misma se había tenido en Livorno". |
| PCN2-005 | Appendix C cited Norms n. 7 for the Monday Baptism. | Fixed. Appendix C cites n. 7 after the Epiphany Sunday and "rúbrica del *Misal*" after the Monday Baptism. |
| PCN2-006 | The heading "La fiesta y el ayuno" is about Friday penance, and the text cited only can. 1251. | Fixed. The heading is now "La fiesta y el viernes", and chapters 20 and 29 cite cann. 1250-1251. |
| PCN2-007 | "casi todos los años" for the week after the Epiphany. | Fixed. Chapter 42 now says "Cuando la Epifanía cae entre el 2 y el 6 de enero". |
| PCN2-008 | The Or. 39, 15 block stopped mid-period without a mark. | Fixed. The block ends with [\dots], and `renderings.toml` records the cut. |
| PCN2-009 | Sermon 36 was listed in the references but not cited. | Fixed. "y 36" was dropped from chapter 99. The Leo binding still lists 36.3 among the units read for context. |

## Review 3

A third independent reviewer, again a fresh Claude reader, read the leaf on
2026-12-16 at commit `429b0ce8a8`, read-only. The reviewer used the series
profile, the 1962 handbook profile for history, prayer and depth, the
liturgical-text publication policy and the editorial standard, and checked
the second review's findings before forming new ones.

**Verdict: pass, with 0 blocking and 6 advisory findings.** All nine
second-review findings were verified. The reviewer measured about 23,980
reader-visible words without references (body 19,459), at the low end of the
profile's range, and noted that chapter 28 had been left thin. The author was
asked to fix every finding by replacing rather than deleting, so that the
book gains substance, and to hold the chapter 10 closer to the second
review's class rule.

### What the reviewer read and tried

- **Diff and text.** The whole diff since `a4e2f05ff0`, then every body
  section and appendices A and C.
- **Records and payloads.** The calendar record, the audit and scope diffs,
  the relevant renderings and bindings, the O'Shea Seton payloads (both
  hashes matched), *Sermo* 185, 1, the USCCB 2024 calendar passage and the
  registered Latin of cann. 1247 and 1248.
- **Trials.** Christmas on a Monday (2028), on a Saturday (2027) and on a
  Sunday (2022), with the book alone: all passed.
- **Calendar.** `calendar-days` re-run on 17 dates covering 15 rows of the
  dated-overlaps table: every output matched.
- **Extent.** `pandoc -f latex -t plain` word counts by part and by revision.

### Findings and dispositions

| Id | Finding | Disposition |
| --- | --- | --- |
| PCN3-001 | A closing application of Leo in chapter 10, and restatements in chapters 28, 33 and 37; a Leo clause in chapter 24 repeating chapter 20. | Fixed. The chapter 10 paragraph «Lo que esto pide de nosotros» is deleted, under the second review's class rule. Chapter 33 replaces the paraphrase of the 1 Jn 1 block with Augustine's commentary on that passage (*In ep. Io.* 1, 1, rendered from the Latin), and the sentence on the epistle's weekday reading is gone. Chapter 37 replaces the pointer to Leo with Mt 5, 9 and a concrete counsel. The Leo clause in chapter 24 is dropped. The chapter 28 sentence on the Holy Family in Egypt is replaced in the rebuild (PCN3-003). |
| PCN3-002 | The crib at Candlemas told six times, *Directorio* n. 120 twice, the Rosca and tamales twice, the carols twice and the laying of the Child twice. | Fixed. The Candlemas custom, with the godparents, the Rosca's tamales, the taking down of the crib and n. 120, is told once, in chapter 26. Chapters 20, 40, 42 and 44 point to it with `cap.~\ref{sec:hogar}`. The carols stay in chapter 20; the chapter 26 sentence is gone. The laying of the Child is told in chapter 26, which now also says who usually lays it, and chapter 30 keeps a one-line pointer. |
| PCN3-003 | Chapter 28 left thin by the cuts, and one-sentence stubs in chapters 20 and 34. | Fixed by rebuilding chapter 28 (649 to 1,891 words, measured as the reviewer did) with concrete counsel for each situation. Bereaved: 1 Tes 4, 12-13 (Torres Amat); Augustine's weeping for Monica, *Confessions* IX, 12, 31-33, rendered from the Latin; suffrages and the Mass for the dead, *Directorio* nn. 251 and 249; Rom 12, 15. Seton at Pisa, retold more fully. Sick: CCC 2181 and 2447, cann. 919 §3, 921-922, 1001 and 1004, Sant 5, 14-15, Mt 25, 36. Far away: the Midnight Mass in the parish of residence, *Directorio* n. 111 on the universal prayer, Mt 25, 35 and Heb 13, 2 for hosts. Alone: counsel for those alone and Lc 14, 12-14 for hosts. Inner suffering: Sant 5, 13. The chapter 20 generosity stub now quotes *Directorio* nn. 109 and 111 and gives household practices. The chapter 34 stub is folded into the opening paragraph. |
| PCN3-004 | «Si es día de semana» on a Saturday; «el precepto del día»; the precept bullets omitted the Night Mass. | Fixed. Chapter 30 reads «Si no es domingo» and «cumple el precepto de la Navidad». Both bullets in chapter 29 now give «la misa de la vigilia o la de la noche, la tarde o la noche del» 24th. |
| PCN3-005 | Three Seton paraphrases drift from O'Shea. | Fixed against the payloads. Chapter 28: she told William at midnight that Christmas day had begun (vol. I, p. 130). Chapter 32: a note written on a St Stephen's day, in which she hoped God would put the right words in her mouth (vol. II, pp. 174-175). Chapter 40: a note of the Epiphany of 1815 remembering 1805, with its content (vol. II, p. 176), and no longer "after Communion". |
| PCN3-006 | The history gives no account of why 25 December. | Fixed. Chapter 14 adds an account of the date question, presented as disputed: the disagreement of the ancients; the computation from the Passion and conception, with Augustine, *De Trinitate* IV, 5, rendered from the Latin, and Duchesne's theory and its objection; the *Natalis Invicti* explanation at its strength, with the Christians' own solar language and Mal 4, 2; and the article's author's own view. Modern scholarship is reported only through C. C. Martindale's article «Christmas» in *The Catholic Encyclopedia* (1908), read in the registered text and named in the chapter. A new paragraph carries the history from *Sacrosanctum Concilium* 107 and *Mysterii paschalis* to the Missal of 1970, the third typical edition and the U.S. Spanish edition of 2018. |

The reviewer's note on `calendar-verification.md` (its lead sentence claimed
every overlap with a Friday) is met by limiting the sentence to the distinct
overlaps.

## Review 4

A fourth independent reviewer, again a fresh Claude reader, read the leaf on
2026-12-16 at commit `bf7967acd8`, read-only, to verify the third review's
dispositions. The reviewer used the series profile, the 1962 handbook profile
for history, prayer and depth, and the editorial standard.

**Verdict: fail, with 1 blocking and 3 advisory findings.** All six
third-review findings were verified. The reviewer measured 21,693 body words
and 26,217 reader-visible words without references, inside the profile's
range, and found chapter 28 no longer thin.

### What the reviewer read and tried

- **Diff and text.** The whole diff since `429b0ce8a8`; chapters 14, 20, 26,
  28, 29, 30, 33 and 37 in full, and the changed passages of 10, 24, 32, 34,
  40, 42 and 44.
- **Sources.** Twenty-seven checks, every hash matched where one is
  registered. Among them: *De Trinitate* IV, 5 and *Confessions* IX, 12 in
  the Sophia Scriptura Latin; every Martindale statement in chapter 14 in the
  tracked article text; SC 107, *Mysterii paschalis* and the 2002 Missal
  decrees; the *Directorio*, CCC 2181 and 2447 and the canons for the sick;
  every Torres Amat quotation in chapter 28; the three Seton passages in
  O'Shea; *In ep. Io.* 1, 1 in PL 35.
- **Class sweeps.** Maxims, restated quotations, moral applications,
  unwitnessed significance, self-narration, contrasts with positions nobody
  holds, English leakage, *vosotros*, liturgical texts, cross-references,
  rights notices: nothing new apart from the findings below.
- **Preflight.** Exit 0, with every check passing.

### Findings and dispositions

| Id | Finding | Disposition |
| --- | --- | --- |
| PCN4-001 | The account of the date leaves out Hippolytus's commentary on Daniel, the earliest claimed witness to 25 December, which Martindale rejects as interpolated and Benedict XVI, general audience of 23 December 2009, accepts. | Fixed. Chapter 14 now gives the passage and both positions, each attributed and set out as a disagreement: Martindale's judgement that the words are a certain interpolation, with his reasons and with Funk and Bonwetsch; and Benedict XVI's «El primero que afirmó con claridad que Jesús nació el 25 de diciembre fue Hipólito de Roma», quoted briefly. Hippolytus is not quoted. The audience also stands beside Martindale in «El sol invicto», paraphrased: the feast took the place of the Roman Sol invictus. The opening now reads «El testimonio seguro más antiguo de la fiesta». The audience is registered as a new restricted Holy See Spanish source (main held no record of it): `work.benedict-xvi.general-audience-2009-12-23`, with its page artifact (SHA-256 `16b9ff3c…`, the same bytes the reviewer fetched) and passages 4 and 5, bound and listed in the references. |
| PCN4-002 | Attribution slips: (a) Augustine credited with the computation; (b) the Aurelian clause in the book's own voice; (c) Martindale's support credited to Duchesne; (d) the audit's claim that every modern statement comes from Martindale. | Fixed. (a) «San Agustín recoge la creencia de que fue concebido el mismo día en que padeció… y la fecha que la tradición daba a su nacimiento». (b) «cuya fiesta, según el mismo artículo, había llegado…». (c) «El artículo añade que el gusto de la época…», with the Montanist point. (d) The audit now records the basis of «que corría con el nombre de san Juan Crisóstomo» and of the Malachi clause, which are not Martindale's. |
| PCN4-003 | Two Mt 25 sentences address the healthy and the settled. | Fixed: «A quienes visiten a los enfermos, el Señor les dirá…» and «A quienes reciban al forastero, les dirá también…». |
| PCN4-004 | A verse-numbering note inside the bereavement passage. | Fixed. The concordance is in the witness label («Torres Amat, 1 Tes 4, 12-13; en el *Leccionario*, 4, 13-14»), and the paragraph begins «El Señor lloró…». |

## Review 5

A fifth independent Claude reader with no part in the writing verified the
remediation of review 4 on 16 December 2026 at `17c40782a5`: the diff from
`bf7967acd8`, chapters 14 and 28 in full, and the reference changes. It
checked Martindale's position against the registered *Catholic
Encyclopedia* article text, and fetched the general audience of 23 December
2009 from vatican.va, whose bytes match the registered artifact
(SHA-256 `16b9ff3c…`, 43,488 bytes). It also checked the Augustine wording
against the registered *De Trinitate* text, and the new source record's
restricted rights, which the book's 19-word quotation and one attributed
paraphrase respect. The content preflight exited 0.

The verdict was **PASS**: PCN4-001 to PCN4-004 VERIFIED, with no new blocking
or advisory finding. Nothing was changed after this review.
