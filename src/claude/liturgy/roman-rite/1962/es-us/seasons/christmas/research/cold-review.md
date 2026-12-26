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

## Review 2

A second independent reviewer, a fresh Claude reader working under the prefix
NAV2, read the remediated leaf on 2026-12-16 at commit `147576267b`. It had not
seen the drafting or the first review when it began, and it wrote nothing in the
checkout. It read the whole publication in `main.tex` order with
`publication.toml`, `format.tex`, `research/source-audit.md` and the structure of
`research/renderings.toml`, counted about 27,700 words, kept Christmas 2029
(Sunday within the octave on 30 December, the Holy Name on 2 January, Saturday
5 January) and Sunday 27 December 2026 as test days from the book alone, computed
the section 20 decision list for Christmas 2022–2030, and checked thirty-three
samples at their witnesses (AAS 52, *Cum nostra*, the 1913 decree, the 1959
decree, Pustet 1888, PL 38, 54 and 202, the Hadrianum, Onís, Torres Amat).

**Verdict: fail** (one blocking finding). All fifteen findings of review 1 were
VERIFIED at the text and the witness.

| Id | Finding | Disposition |
| --- | --- | --- |
| NAV2-001 | The 1962 vigil was told that its Matins end with the Te Deum, and Lauds were said to follow Matins unconditionally. | Accepted. Section 22 now says that after the last lesson the Te Deum is sung except at the vigil, and that Lauds follow except on Christmas night; its Te Deum paragraph says that the vigil omits it and says the third responsory instead (RGBR 238 a, 239). RGBR 238 a and 239 were transcribed from the AAS 52 microfilm (p. 637) and registered, bound to the Office claims, and cited in the references next to 237. Sweep: the vigil reading in 30 now says that the third responsory follows lesson iii; Christmas Matins (30), the octave days (22, 36), the ferias (39) and the Te Deum in 92 were checked and are correct as they stand. |
| NAV2-002 | 13 January was called the Commemoration of the Baptism unconditionally; when the Epiphany is a Sunday the Holy Family is kept that day and the Baptism is not. | Accepted. The case is added to the section 20 decision list and to the scope sentence in 95; 12 and 39 now name 13 January only as the end of the season. The Missal rubric of 13 January (p. 42) was read on the facsimile and registered as a text-free passage; RG 17 b was already bound. |
| NAV2-003 | Three closing sentences survived the earlier sweep (28, 92, and the Advent clause of 22). | Accepted: all three cut; 22 ends on "Con estas Vísperas comienza el tiempo de la Natividad". |
| NAV2-004 | Bernard: "la lección siguiente" for lesson vi, and *Vide* rendered as a plural. | Accepted: "la lección sexta" and "Mira ahora lo mismo". |
| NAV2-005 | Leo cited in two numbering systems without a key. | Accepted. The section 10 caption reads "sexto sermón sobre la Natividad, 2"; the references give the PL 54 numbers (Sermon 26 for the sixth; 21, 27 and 29 for the Breviary's first, seventh and ninth; the ten sermons are 21–30), read from the sermon headings and incipits in the PL 54 OCR text. |
| NAV2-006 | The season boundary and the crib advice were repeated. | Accepted. The boundary and crib sentences are cut from 24 and 28, and the boundary sentence from the head of 39; the one crib reminder is in 39, which refers to section 20 for the boundary. The definitions in 05 (the reader's first orientation) and 20, the 1960 change in the history of 12, and the scope sentence in 95 remain. |
| NAV2-007 | Residual syllabus narration in 05 and 29. | Accepted. 05 keeps only the reading instructions and the pointers to the appendices; the last sentence of 29's opening paragraph is cut. |
| NAV2-008 | Saturday 5 January did not say what becomes of St Telesphorus. | Accepted. 20 and appendix A now say that on Saturday 5 January the commemoration is made with St Mary on Saturday: it is ordinary (RG 109), and Saturday of St Mary is a IV class day (RG 91, the group heading over row 27, newly registered) admitting two commemorations (RG 111 d), made at Lauds and Mass (RG 108); the Missal's 5 January entry (p. 36) has no exception. No Ordo was consulted. Appendix A leaves the commemoration on Sunday 5 January (the Holy Name) to the Ordo, because RG 17 gives the feast the Sunday's rights and RG 111 b and c then point different ways. |

## Review 3

A third independent verifier, a fresh Claude reader working under the prefix
NAV3, checked the review 2 remediation on 2026-12-16 at commit `593c994ff1`.
It read the diff from `147576267b` in full and the changed chapters in context.
It wrote nothing in the checkout. At the witnesses it checked:

- RGBR 237–239 and RG 91 on the AAS 52 microfilm images (pp. 637 and 612),
  after fetching the PDF whole and matching it to its registered digest;
- RG 16–17, 77–79, 106–114 and RGBR 143–147, 161–163 and 178–180 on the
  microfilm text layer;
- the Missal of 1962, pp. 36 and 42, on the facsimile images;
- the Patrologia Latina 54 sermon headings and incipits in the tracked OCR
  artifact;
- `tools/calendar-days` for five dates.

It also ran `check-content-preflight`, which exited 0.

**Verdict: pass.** All eight NAV2 findings were VERIFIED. None was NOT FIXED,
and none was declined. The remediation introduced no blocking defect.

| Id | Finding | Disposition |
| --- | --- | --- |
| NAV3-001 | Section 22 stated the Christmas-night Lauds exception as 1962 law. The exception is the 1888 rubric. The 1960 rubrics have no such clause: RGBR 145 places Lauds in the morning, and 179 a allows Matins to be separated from Lauds. | Accepted. The 1962 sentence now reads «después vienen las Laudes». The Christmas-night order stays in the past-tense 1888 paragraphs of 22 and 30. Audit row `c22-oficio` no longer claims the exception, and it is no longer bound to the 1888 witness. |
| NAV3-002 | The Telesphorus commemoration on 5 January was stated unconditionally in 39, 20 and 22, while appendix A leaves Sunday 5 January to the Ordo. | Accepted. 39, the section 20 table and the section 22 list now say «si no es domingo». 39 adds that on a Sunday the Ordo says whether the commemoration is made. The audit rows `c20-tabla`, `c22-conmemoraciones` and `c39-epifania` say the same. |
| NAV3-003 | Section 05 gave two reading deadlines that name the same night. | Accepted. The two are merged: «Antes de Nochebuena, lean las dos primeras partes». |

The verifier's audit-hygiene note on `c12-13ene` was also acted on: the row now
records only the RG 72 check it rests on.

## Cambio tipográfico posterior a la revisión

2026-12-16, by the coordinator, after the reviews above. In `sections/12-historia.tex` the
century numeral in one heading, `\subsubsection*{Lo que cambió en el siglo XX}`, is now set in capitals
(`XX`) instead of small capitals (`\textsc{xx}`). The print font, Latin Modern,
has no bold small capitals, so native print, in the browser and in the Pages
gate, refused the heading. No wording changed. Small-capital numerals in the body
text are unchanged; they print correctly.
