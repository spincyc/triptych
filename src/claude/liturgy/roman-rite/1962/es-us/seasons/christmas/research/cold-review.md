# Cold review

One independent reviewer, a fresh Claude reader working under the prefix NAV,
read the draft on 2026-12-16 at commit `22151ae442` (rebased onto main as
`08e3bc69ff`). It had not seen the drafting. It read the series profile, the
editorial standard, the whole publication in `main.tex` order (05 to 99),
`publication.toml`, `format.tex`, `research/source-audit.md` and, for every
patristic key, `research/renderings.toml`. It converted the leaf with
`tools/web-edition` (about 27,800 words, within the 22,000–35,000 floor), ran
`tools/check-content-preflight` read-only (all checks passed or were out of
scope), ran `tools/calendar-days` for 24 December 2026 to 5 January 2027 and
for five comparison dates, and checked twenty samples at their witnesses. It
wrote nothing in the checkout. The author dispositioned every finding and
applied the fixes in one pass, sweeping the whole leaf for each defect class;
the audit, bindings and renderings were then rebuilt from the revised text.

## Lane NAV: daily use, Office, accuracy and voice

**Verdict: fail.**

**Checked as sound:**

- The Chronograph of 354 (birth on VIII kal. Ian.; the consular year, Friday,
  luna XV), Gregory's homily 8, the Telesphorus lesson of 12 February in the
  1888 Roman appendix, the Hadrianum stations and prayers, and Beleth
  LXIX–LXXI.
- Every own rendering sampled (Leo, Sermon 26, 2; Augustine, Sermons 185, 1
  and 191, 1; Leo's first, seventh and ninth Christmas sermons; Fulgentius;
  Jerome on Galatians; Augustine, Tractate 124; the Innocents sermon; Ambrose;
  Bernard) is faithful to its Latin witness; Luis de León matches Onís.
- Torres Amat blocks sampled are exact.
- Twelve general rubrics, five Breviary rubrics, four Missal rubrics and the
  *Variationes* support the calendar table, the commemorations, the Te Deum on
  the Innocents, the Creed, Preface and *Communicantes*, and the 2–5 January
  ferias; Saturday of St Mary on 2 January 2027 rests on RG 26 and 78 and the
  Missal's Saturday Mass II.
- The law of 1917, 1953, 1957 and 1983, the U.S. norms and the 1991 holy-day
  decree are stated correctly.
- *Ustedes* throughout, no *vosotros* outside Torres Amat, no English leakage,
  no Spanish *Misal Romano*, *Leccionario* or *Liturgia de las Horas* text, no
  composed vocal prayer, and architecture parity with the English counterpart.

| Id | Finding | Disposition |
| --- | --- | --- |
| NAV-001 | Seven of thirteen days (24, 29, 30, 31 December; 2, 4, 5 January) had no located patristic or spiritual reading. | Accepted. Every date in appendix A now names its reading of the Fathers or of Luis de León and where it is printed. New printed readings: Jerome on Matthew for the vigil (lessons i and iii, newly transcribed from Pustet pp. 174–175 and registered); the end of Ambrose's lesson viii for 29 December; Leo's ninth sermon, lesson iv, for 30 December; Leo's first sermon, lesson v, for 2 January and lesson iv for 5 January. 31 December, 3 and 4 January are routed to Augustine, Sermons 185 and 191, and Leo's *Agnosce* in section 10. |
| NAV-002 | The 1888 commemoration of St Stephen at II Vespers of Christmas was presented as the reader's Office. | Accepted. Stated in the past tense as the 1888 arrangement, with the 1962 rule (ordinary commemorations only at Lauds and Mass, RG 108; a feast's commemoration is ordinary, RG 109); the closing maxim deleted. Swept: the Christmas-night order of Matins, Mass and Lauds (22, 30), the 1888 Te Deum rubric for the Innocents (34), the 1888 I Vespers of 1 January (36) and the 1888 date of the Holy Name (12) are now past tense; section 22 states the 1962 Matins from RGBR 161–162 and 217–219, newly transcribed from the AAS 52 microfilm and registered, and says that the identity of each 1962 lesson with the 1888 one could not be checked. |
| NAV-003 | No short and fuller form of the rule, and no way back after a missed day. | Accepted. Section 20 adds a short form (a Gospel verse and the Collect before the crib), a full form (Mass, the whole appendix reading with its reading of the Fathers, Vespers or the *Alma Redemptoris Mater*) and what to do after a missed day. |
| NAV-004 | The Sunday Gospel (Lc 2, 33-40) was said to show Simeon holding the Child. | Accepted. Section 29 cites Lc 2, 28-32 and says the Sunday Gospel begins after it; section 35's summary of the Gospel was aligned. |
| NAV-005 | "Véase el capítulo siguiente" in section 33 pointed to the Innocents, not the Sunday. | Accepted. Every "véase el capítulo…" in the leaf is now a numbered `\ref`. |
| NAV-006 | "Ese mismo año" made the U.S. bishops' penance statement read as 1983. | Accepted: "También en 1966"; the Code "recogió después" Paul VI's norm. |
| NAV-007 | The book narrated itself (05, 12, 22). | Accepted. The cited sentences cut or recast; the same sweep removed "Este capítulo explica" (24), "Léanlas en este orden" (05), "Lo que sigue vale para los años…" (33), "como se explicó antes" (30) and "estas páginas" from the title notice. The scope appendix keeps its self-description. |
| NAV-008 | *Horizonte* in a closing maxim (29). | Accepted: sentence deleted. The leaf was searched for every word on the editorial Spanish ban list; none remains, and one characterising "frase paradójica" (34) was also removed. |
| NAV-009 | Paragraphs ended on maxims, and contrasts were drawn against positions nobody holds. | Accepted. The eight cited sentences were cut, and a sweep of every chapter cut several dozen more closing maxims and staged "no X, sino Y" contrasts (among them in 10, 12, 14, 24, 26, 28, 29, 30, 31, 33, 34, 35, 36, 37 and 38). Contrasts that remain are the sources' own (Augustine, the Innocents' Collect, the quoted Fathers). |
| NAV-010 | Holy Family, 13 January and the season's name. | Accepted. "Es el domingo de la familia" replaced by the 1962 placement of the Holy Family (first Sunday after the Epiphany, RG 17 b, newly registered); the Commemoration of the Baptism on 13 January (calendar row, newly registered) named in 12, 39 and 95; *tiempo de Navidad* now means only RG 72's *tempus natalicium*, *tiempo de la Natividad* the time to None of 5 January. |
| NAV-011 | A worked year in the body of a recurring handbook. | Accepted. Section 20 has a fixed-date table and a decision list for the year-variable cases; appendix A is headed by fixed date with the Sunday and Saturday cases at each date; "En 2026/2027…" removed from every chapter; the 2026–2027 table moved to the scope appendix. The rules were spot-checked with `tools/calendar-days` for 2020–2030 (see `scope.md`). |
| NAV-012 | The contents listed no day chapters, and four day titles had no date. | Accepted. `format.tex` sets `tocdepth` 2, and the four titles carry their dates. |
| NAV-013 | Appendix A promised a Spanish Gospel every day; 2 January omitted the Gospel. | Accepted. The introduction now says that a Gospel printed on another date is referenced there; 2 January gives Lc 2, 15-20 for the Saturday Mass (checked on the Missal facsimile, p. [45], and registered). |
| NAV-014 | "El Breviario de 1888 lee…" without saying what the 1962 Office reads; edition and page in captions. | Accepted. Section 22 states the 1962 Matins and the citation policy once; sections 05 and 95 say that "el Breviario" is the 1888 book; the day chapters say where the Breviary places each lesson, and use the past tense where 1962 differs (the Sunday). Captions now give work, locus and office or lesson only; edition and pages are in the references. Leo's sermons keep the Breviary's designation (first, seventh, ninth on the Nativity) rather than the Patrologia numbers. |
| NAV-015 | "Por la ola de su sangre de Cristo"; the Hadrianum's medial point in running text. | Accepted: "de la sangre de Cristo"; the Hadrianum prayer is now quoted as two separate Latin phrases without the medial point. |
