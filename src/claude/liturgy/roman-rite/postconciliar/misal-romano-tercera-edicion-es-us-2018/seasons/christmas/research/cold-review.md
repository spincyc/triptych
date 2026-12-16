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
