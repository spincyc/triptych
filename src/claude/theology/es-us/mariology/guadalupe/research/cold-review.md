# Cold review 1 and its remediation — 2026-12-16

## Reviewer and object

An independent Claude reader with no part in the writing reviewed the leaf
cold on 16 December 2026. The review covered the first complete draft as
committed at `fc3458448d`, which was later rebased onto main as `b3ffb98b9d`
with no content change. The verdict was **FAIL**, with five blocking and
fourteen advisory findings.

## What the reviewer read and checked

- **Read:** every body section, the references, `format.tex`, the
  `research/` records and the profile `guidance/theology/mariology.md`,
  against `guidance/editorial.md`.
- **Sources checked:** 28 loci in their own witnesses.
  - ASS 25 (1892) and AAS 2 (1910), 68 (1976), 82 (1990) and 94 (2002).
  - *Notitiae* 35 (1999) and 44 (2008).
  - The 1785 *Colección*: the 1754 brief, petition and decree, lesson VI of
    the Office, Becerra Tanco and its Advertencia, and Cabrera.
  - Pius XII 1945, John Paul II 1979 and 1990, *Ecclesia in America*,
    Benedict XVI 2011, Francis 2016, and Leo XIV 2025 and 2026.
  - The DDF *Normas*, *Mater Populi fidelis*, the Catecismo and *Lumen
    gentium*.
  - Torres Amat; García Icazbalceta's *Carta*; O'Gorman's *Destierro de
    sombras*; Sánchez 1648 and Laso de la Vega 1649 (OCR level).
- **Gate run:** the content preflight. It exited 0.
- **Rule checks:** register (*ustedes*), English leakage, liturgical text,
  vocal prayer, restricted-text reproduction, and Nahuatl handling.

## Findings and dispositions

The section numbers are the leaf's file prefixes.

### Blocking

| Id | Finding (one line) | Disposition |
| --- | --- | --- |
| GUA-001 | The authorship and date of the *Nican mopohua* were closed by an apparent consensus behind Valeriano and O'Gorman. | **Fixed.** Named positions with sources are given consistently in §10 «Becerra Tanco y el cuaderno de un indio», §30 (protagonists table and «¿Cuándo se escribió el Nican mopohua…?»), §60 (closing) and §90 (open questions). The positions are Martínez Baracs's state of the question, Sousa–Poole–Lockhart after Gamboa, Laird's 1561 letter and attribution chain, O'Gorman and León-Portilla c. 1556, and von Wobeser after Martínez Baracs. Laird's chain was corrected: Sigüenza said Alva Ixtlilxóchitl owned a Valeriano manuscript, not that he did himself. |
| GUA-002 | The historicity dispute was not stated at strength, and one evidence rule excluded the defenders' documents. | **Fixed.** §30 states one rule for both sides. It covers the annals, the wills of 1537, 1539 and 1559, the 1666 *Informaciones*, the Códice Escalada (with its claims and the open questions), Becerra Tanco's songs «antes de la inundación», and the post-1995 scholarship. §40 covers Schulenburg's 1995 interview and the 1998 historical commission. §10 lays out three strata with both sides' readings. §20 gives the defenders' replies on the silence at strength (González Fernández; Arroyo) and weighs them by the same rule. The leaf's own exclusion of the annals and *Informaciones* was removed. What is known only by report is attributed with «según» and listed once in §90. |
| GUA-003 | The image examinations were promised but omitted. | **Fixed.** §50 «Los exámenes de la imagen» has subsubsections on the painters of 1666 and Florencia, Cabrera 1751/1756, Bartolache 1787 (a new block from García Icazbalceta § 58), Callahan–Smith 1979 (after Arroyo), the conservation work of 1982 (after Cuadriello), and «Lo que los exámenes permiten decir». Each says what was established and what was not. The claims table was restated with the origin of each claim. §90 no longer excludes technical studies. |
| GUA-004 | Depth fell short of parity with the English counterpart. | **Fixed.** The subsubsections in §30 (six), §50 (five plus a summary) and §70 (six) match the English structure. Word counts now meet or exceed the counterpart in every chapter (see the lane report). §90 has seven subsections and §99 five. |
| GUA-005 | The body narrated its own research and referred to itself. | **Fixed.** Consultation narration («no se consultó aquí», «leído en la imagen de página», «se ha localizado») was removed from §00–§80. So were «en estas páginas» and the running-prose cross-references; the only one kept is §90 → the status card. Negative results are stated with the evidence's own verb («No se conoce…»). Limits and how each source was read are stated once, in §90 and in `source-audit.md`. The claims-table headers in `format.tex` were renamed. |

### Advisory

| Id | Finding (one line) | Disposition |
| --- | --- | --- |
| GUA-006 | The status card presented the study's classification under the *Normas* as status. | **Fixed** in §00, card and body: the *Normas* name no shrine; the fit is marked as this study's reading. |
| GUA-007 | The papal «oscilación» was drawn between documents but runs inside them. | **Fixed** in §00. Both registers are shown within Pius XII 1945 («floreció el milagro»; «desde aquel momento histórico…») and John Paul II 1990 n. 5 («inseparable del hecho guadalupano…»; «cual es la aparición guadalupana»). |
| GUA-008 | The 1754 Office's own formula was missed. | **Fixed** in §00 and §70. Lesson VI is quoted from the page images (Colección pp. 25–26) with an own rendering: *apparuisse fertur … aedem sibi sacram prodigio dicitur designasse*. The reviewer's «sedem» reads «aedem» on the page. |
| GUA-009 | The 1895 coronation lacked its competent act. | **Fixed** in §70. Leo XIII's brief of 8 February 1887 is given with dates and its Spanish dispositive after García Ugarte (2025), who quotes the archbishops' pastoral. The coronation of 12 October 1895 under Archbishop Alarcón is given after the same source. The Latin text is not in ASS 19–20 or 26–27; this is recorded in §90 and in corpus-status. |
| GUA-010 | Becerra Tanco's printing history was misdated, and a word was duplicated. | **Fixed** in §10 and §99: first edition by the author in 1666 (Martínez Baracs 2024, p. 1871; Colección Advertencia pp. 496–497); posthumous second edition of 1675 by Antonio de Gama; duplicated «Becerra» removed. |
| GUA-011 | Cabrera's conclusion was softened. | **Fixed** in §50: «me persuado á que es sobrenatural» is reported as he states it, followed by what a painter's judgment can establish. |
| GUA-012 | Benedict XVI's formula was misreported. | **Fixed** in §60: «Madre del verdadero Dios por quien se vive». |
| GUA-013 | The years in *Mater Populi fidelis* note 96 were wrong. | **Fixed** in §70: Francis, 12 Dec 2022 (AAS 115 (2023) 53) and 12 Dec 2023 (AAS 116 (2024) 12). |
| GUA-014 | A paraphrase of the reported message was unsourced. | **Fixed** in §80. Both parts are attributed: Leo XIV 2026 for «verdaderísimo Dios por quien se vive», and Leo XIV 2025's summary of NM 26–27 for «casita sagrada». Leo XIV 2025's use of Jn 2,5 is noted. |
| GUA-015 | Intent was imputed to the 1990 letter. | **Fixed** in §40: the clause carries no mark and presupposes the narrative. |
| GUA-016 | A hedge was dropped from the 2001 decree. | **Fixed** in §40: «según parece (*explicari nequit, ut videtur*)». |
| GUA-017 | The canonization date was carried as an open question. | **Fixed** in §40 and §90: 31 July 2002 is stated; the consistory acta's inversion is an erratum in a note; the item is removed from the open questions. |
| GUA-018 | The witness labels for García Icazbalceta were inaccurate. | **Fixed** in §20 (caption «citado en García Icazbalceta, *Carta*, 1896, § 17»), §50 («remanecer») and §90. |
| GUA-019 | The Torres Amat notice was said three times. | **Fixed:** the standing notice stays once in §10 and in §90's translations paragraph; the §80 repetition was removed. |

None declined.

## Further corrections made during remediation

- **Arroyo page:** Arroyo's note on the lost documentation is on p. 159, not
  p. 162; corrected in §30.
- **Martínez Baracs pages:** the Montúfar «refundación» is on p. 1873 of
  the 2024 review. The 1555 council constitutions are on p. 325 and n. 35 of
  the 2016 chapter.
- **Unsourced Escalada sentence:** a sentence in §30 that described the
  critics' view of the Códice Escalada without a source was replaced. The
  replacement is a statement of what is known: no independent published
  examination of its reports.
- **The 1894 decree:** García Ugarte reproduces the Spanish version of the
  6 March 1894 decree, as printed in Archbishop Alarcón's pastoral. The
  decree grounds the new Office in the cult and does not mention the
  apparition. The pastoral, by contrast, reads it as an «explicit»
  authorization. §70 now weighs the two, and §00 names the 1894 pastoral
  and the 1896 council as the closest any ecclesiastical authority has come
  to a judgment on the event. Neither is an act of the Holy See.
- **Source-library duplicates:** the lane's duplicate Holy See source
  records were removed in favour of main's records, as recorded in
  `source-audit.md`.

## Limits of this record

The reviewer's report is the source of the finding summaries above. Each
fix was checked by the author against the witness named in the disposition.
The edition was not printed here.
