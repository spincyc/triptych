# Write the homily in Spanish

Write the homily natively in Spanish for `ARGS.audience`, which for this edition
is a U.S. Hispanic adult parish assembly: natural Sunday parish preaching,
addressed consistently to *ustedes* throughout (including any `own-rendering`
of a Father, which `spanish-verb-forms` checks; no *vosotros* outside verbatim
Scripture or published translations, and no abrupt slip into singular *tú*
mid-homily). Preach concretely into ordinary parish life with zero
patristic-lecture citation stacking (`PL`, `CSEL`, `PG`, century lists) and
zero copyright, translation-rights, or Latin-philology talk from the ambo;
every rights notice, collation caveat, and textual citation belongs in the
terminal note, never in the spoken homily.

Name the appointed readings in Spanish as the assembly follows them (from the
*Leccionario* in postconciliar, or the *Epístola* and *Evangelio* alongside the
chants and orations of the 1962 *Missale Romanum* in 1962), and quote Scripture
and witnesses only from the study's own sources (Torres Amat, a registered
Spanish witness, or the study's labelled rendering). For postconciliar, keep a
clear boundary for echoing what the assembly just heard: orient listeners to
the images, themes, or brief familiar cues of the proclaimed *Leccionario*
(verified directly on `bible.usccb.org/es`, never inferred from Latin or Torres
Amat) without reproducing copyrighted *Leccionario* sentences or verses, and
without reciting archaic *vosotros* Torres Amat aloud as if it were the
proclaimed text (note any verbal divergence in the terminal note, not from the
ambo). For 1962, never invent or reproduce a copyrighted Spanish missal text.

Follow `workflows/fragments/proper-study/spanish-authoring-es.md` for prose
register: natural, dignified pulpit Spanish free of directive reader-nudges
(*piensen*, *fíjense*, *miren*, *escuchen*), colloquial filler (*a lo mejor*),
recycled domestic scenarios, or stock time-boxed checklists (*esta semana*).

Do not read or translate the counterpart's homily; the argument is drawn from
the Spanish studies. Keep the counterpart's homily architecture (a spoken
component and its terminal note). The terminal note gives exact sources under
`\section*{Referencias}` (formatted as `\begin{itemize}` with column-0 `\item`
entries), exact spoken word count, natural pace estimate (~130–140 palabras por
minuto; never lower pace to 100–110 wpm to disguise a short homily), lane
attributions, and the Torres Amat / liturgical-rights notice. Pace: a Spanish
homily of 10–12 minutes runs to 1,300–1,700 spoken words; record the actual
count, and preserve prior iteration labels in `generation-metadata.tex` and
word counts in `production-review.md` across revision cycles.
