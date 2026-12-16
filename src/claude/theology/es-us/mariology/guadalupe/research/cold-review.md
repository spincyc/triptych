# Cold reviews and their remediation — 2026-12-16

Six independent cold reviews were made of this leaf on 16 December 2026;
the sixth was a fresh verification of the fifth review's remediation.

## Review 1

### Reviewer and object

An independent Claude reader with no part in the writing reviewed the leaf
cold on 16 December 2026. The review covered the first complete draft as
committed at `fc3458448d`, which was later rebased onto main as `b3ffb98b9d`
with no content change. The verdict was **FAIL**, with five blocking and
fourteen advisory findings.

### What the reviewer read and checked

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

### Findings and dispositions

The section numbers are the leaf's file prefixes.

#### Blocking

| Id | Finding (one line) | Disposition |
| --- | --- | --- |
| GUA-001 | The authorship and date of the *Nican mopohua* were closed by an apparent consensus behind Valeriano and O'Gorman. | **Fixed.** Named positions with sources are given consistently in §10 «Becerra Tanco y el cuaderno de un indio», §30 (protagonists table and «¿Cuándo se escribió el Nican mopohua…?»), §60 (closing) and §90 (open questions). The positions are Martínez Baracs's state of the question, Sousa–Poole–Lockhart after Gamboa, Laird's 1561 letter and attribution chain, O'Gorman and León-Portilla c. 1556, and von Wobeser after Martínez Baracs. Laird's chain was corrected: Sigüenza said Alva Ixtlilxóchitl owned a Valeriano manuscript, not that he did himself. |
| GUA-002 | The historicity dispute was not stated at strength, and one evidence rule excluded the defenders' documents. | **Fixed.** §30 states one rule for both sides. It covers the annals, the wills of 1537, 1539 and 1559, the 1666 *Informaciones*, the Códice Escalada (with its claims and the open questions), Becerra Tanco's songs «antes de la inundación», and the post-1995 scholarship. §40 covers Schulenburg's 1995 interview and the 1998 historical commission. §10 lays out three strata with both sides' readings. §20 gives the defenders' replies on the silence at strength (González Fernández; Arroyo) and weighs them by the same rule. The leaf's own exclusion of the annals and *Informaciones* was removed. What is known only by report is attributed with «según» and listed once in §90. |
| GUA-003 | The image examinations were promised but omitted. | **Fixed.** §50 «Los exámenes de la imagen» has subsubsections on the painters of 1666 and Florencia, Cabrera 1751/1756, Bartolache 1787 (a new block from García Icazbalceta § 58), Callahan–Smith 1979 (after Arroyo), the conservation work of 1982 (after Cuadriello), and «Lo que los exámenes permiten decir». Each says what was established and what was not. The claims table was restated with the origin of each claim. §90 no longer excludes technical studies. |
| GUA-004 | Depth fell short of parity with the English counterpart. | **Fixed.** The subsubsections in §30 (six), §50 (five plus a summary) and §70 (six) match the English structure. Word counts now meet or exceed the counterpart in every chapter (see the lane report). §90 has seven subsections and §99 five. |
| GUA-005 | The body narrated its own research and referred to itself. | **Fixed.** Consultation narration («no se consultó aquí», «leído en la imagen de página», «se ha localizado») was removed from §00–§80. So were «en estas páginas» and the running-prose cross-references; the only one kept is §90 → the status card. Negative results are stated with the evidence's own verb («No se conoce…»). Limits and how each source was read are stated once, in §90 and in `source-audit.md`. The claims-table headers in `format.tex` were renamed. |

#### Advisory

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

### Further corrections made during remediation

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

### Limits of this record

The reviewer's report is the source of the finding summaries above. Each
fix was checked by the author against the witness named in the disposition.
The edition was not printed here.

## Review 2

### Reviewer and object

A second independent Claude reader, fresh, with no part in the writing or in
review 1, reviewed the leaf cold on 16 December 2026 at commit `3e2706d82d`
(review 1's remediation). The reader formed an answer to the study's
question before opening review 1 or its dispositions, read no author
scratch and no other provider's leaf, and only word-counted the English
counterpart's sections. Web-search snippets were used as leads only. The
verdict was **FAIL**, with four blocking and ten advisory findings.

### What the reviewer read and checked

- **Prior findings:** all 19 findings of review 1 were checked against
  their witnesses and marked **VERIFIED**; none was found not fixed.
- **Sources checked:** 33 loci in their own witnesses across §00–§80, among
  them the 1785 *Colección*, ASS 25, AAS 2, García Ugarte chs. I–III and
  the introduction, Martínez Baracs 2015 and 2024, Laird, Gamboa Ojeda,
  Cuadriello, Arroyo Martínez Fabre, Florencia, the Basílica pages and
  González Fernández, plus Leo XIII's *Perlibenti quidem* on vatican.va.
- **Gate run:** the content preflight, one check at a time; every check
  passed (bindings-valid 45, quotation-sources 22, references-used 39,
  restricted-not-reproduced 45 bound and 36 restricted, none reproduced).
- **Rule checks:** *ustedes*, English leakage, liturgical text, vocal
  prayer, self-narration, attributions, and the editorial guidance on
  headings and «lectura».

### Findings and dispositions

| Id | Kind | Finding | Disposition |
| --- | --- | --- | --- |
| GUA2-001 | blocking | Words not in Leo XIII's letter of 2 August 1894 («origen sobrenatural de su Santa Imagen») were given as his, and the letter was said to be known only through García Ugarte. | Fixed. §70 now quotes *Perlibenti quidem* in the Latin printed in the 1897 *Historia de la aparición* (vol. II, p. 404, page image), «ut annales referunt vestri», in Zubiría's 1894 Spanish after García Ugarte ch. I, with the vatican.va Italian in the note. The page image shows that the «origen sobrenatural» words are the 1897 Jesuit author's commentary on the letter, not a summary by the bishops as the review supposed; §70 attributes them to him and notes that García Ugarte ch. III quotes that commentary. The weighing in §70 was redone; §00, §30, §90, §99 and the corpus-status record were adjusted. Two source records added (below). |
| GUA2-002 | blocking | The summary of the image examinations contradicted the cited witnesses (fineness, preparation, samples). | Fixed. §50 gives the 1666 painters' «hilos toscos», Florencia's «tan rala la manta» and «ni fue pintada, ni impresa, ni estampada», fineness as Bartolache's claim against 1666, Callahan's «tela sin apresto» (Arroyo p. 165) with its basis in photographs, and the 1982 report as Cuadriello summarizes it, with his «hasta que no se tome una muestra». The closing paragraph and the claims table now state where the examinations agree (colour through to the reverse, retouches and additions, the erased crown, the «ocho») and where they disagree (cloth, preparation), and that none rests on a sample of known provenance. |
| GUA2-003 | blocking | A §30 heading and paragraph narrated the study's evidentiary rule. | Fixed. The subsection «Una sola regla para las dos partes» was deleted; the rule is in §90's method paragraph; §30 gives each document's status beside it. |
| GUA2-004 | blocking | The 1896 censure was softened and its lapse asserted without a witness. | Fixed. §70 says the declaration censures contradiction as more or less rash; §30's practical conclusion names the censure and its scope (provincial, not of faith, graded); §80 says it never bound outside that province and that no act is known to have revoked it within it. |
| GUA2-005 | advisory | The 1894 Office's lessons were unread while the §70 closing ran across them. | Fixed. The Latin of lessons IV–VI was read in the 1897 *Historia de la aparición*, vol. II, pp. 405–406 (page images). They narrate the events in the indicative under «uti antiqua et constanti traditione mandatur». §70 gives lessons IV–V in an own rendering (a narrative lesson, not a prayer) and lesson VI's «prodigiis atque cultu celebrem»; §00 and the §70 closing now include the 1894 clause; §90 records that no official printing of the 1894 Office was seen. |
| GUA2-006 | advisory | Laird's position was stated two ways. | Fixed. §10 now says, with Laird, that Valeriano «no pudo haber escrito» the text. |
| GUA2-007 | advisory | Florencia's locus was off (nn. 170–171) and his reconciliation omitted. | Fixed. Cap. 24, nn. 270–272, fols. 139v–141r (OCR prints n. 272 as «171»), with his reconciliation «puede ser que se deje ver con diferencia en el envés»; binding, edition note and audit corrected. |
| GUA2-008 | advisory | Citation and spelling inconsistencies. | Fixed. Martínez Baracs's chapter is dated 2015 (imprint) throughout, the digital date in the audit; «Prabez» as the 1785 print has it, with Laird's «Praves» noted in §10; Brading's 1660–1680 dating cited to Gamboa p. 548; Arroyo given in full at his first citation in §20. |
| GUA2-009 | advisory | The 1892 dubium was rendered two ways. | Fixed. «aunque sea (fuera) a la manera de orantes» in §00 and §70. |
| GUA2-010 | advisory | The 1998 commission was characterized without a source, and the conclusions misdescribed. | Fixed. §40 gives the president's own description of aim and method (sections II–III and n. 15 of his article) and says that the documentary silence is treated before the conclusions, in the paragraph ending «La cuestión está abierta», while conclusion 8 leaves open Juan Diego's social origin. |
| GUA2-011 | advisory | Residual asymmetries in the evidentiary framing. | Fixed. «cuatro hechos» became «cuatro argumentos»; the burden-of-proof reply is García Icazbalceta's own (§§ 29 and 43, pp. 14 and 23); «Se ha dicho que» was replaced by the 1556 *auto cabeza* after O'Gorman p. 102; «fuera del círculo» gave way, in §10 and §30, to the statement that the reports of Dibble, the Banco de México and the Instituto de Física on the Escalada have not been published; §10 gives the apparitionist pre-1548 dating and Burrus with Martínez Baracs's reason (p. 321); for the 1537 will §30 keeps to the Basílica's own statements, that the original is not found today and that its two clauses were published in photographs in 1921. |
| GUA2-012 | advisory | An unsourced magisterial claim in §20; «lectura» used for interpretive positions. | Fixed. §20 cites Leo XIV's message of 5 February 2026; every listed «lectura» was replaced («interpretación», «apreciaciones», «examen crítico», «aplicación tipológica»). |
| GUA2-013 | advisory | Residual self-narration; a nervous-disclaimer heading. | Fixed. Each listed phrase was removed or rewritten; the card's «Comprobación de vigencia» field was removed (the currentness record stays in §90); «Ni magia ni desconfianza» became «La imagen y el culto que se le debe». |
| GUA2-014 | advisory | Uncited or loosely attributed items. | Fixed. The jubilee is cited to ACI Prensa (10 September 2026), reporting the archbishop's communiqué; the acid-and-bomb row to Arroyo p. 166 and the eye-reflection row to Arroyo p. 163; the 1910 Italian is labelled «traducción propia del italiano»; the «vehemencia» sentence is attributed to González in his section on the sources (the page's opening, signed by the newsroom, repeats it). |

None declined.

### Source records added or changed

- Added: `leo-xiii/perlibenti-quidem` (work; edition `2026-12-16-vatican-it`;
  restricted official-html artifact, sha256 d60167df…).
- Added: `anonymous/historia-de-la-aparicion-guadalupe-1897` (work; edition
  `mexico-la-europa-1897-ia`; remote facsimile PDF of the Princeton
  Theological Seminary copy, sha256 c17a5bb6…, rights unresolved).
- Changed: the lane-created Florencia edition record
  `francisco-de-florencia/estrella-del-norte-de-mexico-1688/editions/mexico-1688-jcb-ia`,
  whose note now gives nn. 267–272; only this leaf binds it.
- Cited without a record: the ACI Prensa report of 10 September 2026
  (digest in the source audit).

### Limits of this record

The reviewer's report is the source of the finding summaries above. Each fix
was checked by the author against the witness named in the disposition;
the reattribution in GUA2-001 rests on the 1897 page image. The edition was
not printed here.

## Review 3

### Reviewer and object

A third independent Claude verifier, fresh, with no part in the writing or
in reviews 1 and 2, checked the leaf on 16 December 2026 at commit
`2a904b6bea` (review 2's remediation). It read the whole diff, §00, §30,
§50, §70, §80 and §90 in full, the changed context of §10, §20 and §40, and
the `research/` records and new source records. It read no author scratch,
no English `sections/` and no other provider's leaf. It ran the content
preflight (exit 0) and checked the registered digests of eleven sources
against its own fetches. The verdict was **PASS**, with nine advisory
findings.

### Review 2 findings

All fourteen GUA2 findings were marked **VERIFIED**, including the four
blocking ones (GUA2-001 to 004) and the substantive advisory GUA2-005; none
was found not fixed.

On GUA2-001 the verifier confirmed the reading recorded under review 2: on
the page image of the 1897 *Historia de la aparición*, vol. II, p. 404, the
words «y del origen sobrenatural de su Santa Imagen» are the anonymous
Jesuit author's commentary on *Perlibenti quidem*, printed after the Latin
of the letter. They are neither Leo XIII's words nor a summary by the
bishops, as review 2 had supposed; García Ugarte (ch. III) quotes them as
if they were the letter's.

### Findings and dispositions

| Id | Kind | Finding | Disposition |
| --- | --- | --- | --- |
| GUA3-001 | advisory (treated as blocking at the coordinator's direction) | Lessons IV–V of the 1894 Office were given in the author's own rendering, although the 1897 *Historia* prints a Spanish translation that keeps the decisive clause. | Fixed. §70 now quotes the 1897 author's published Spanish, transcribed from the page images as printed: vol. II, p. 406, body ll. 3–8 («En el año mil quinientos treinta y uno de nuestra redención … le erigiese un templo»), and p. 407, body ll. 7–11 («Obedece Diego este mandato … cerca de la ciudad»), with the clause «según que por una antigua y constante tradición viene trasmitiéndose». The Latin clause stands beside it. Lesson VI is quoted from p. 407, ll. 33–34. §00, §30, §70 and §90 use the 1897 wording of the clause. `renderings.toml` records the block as a published translation; the binding's loci add pp. 406–407. |
| GUA3-002 | advisory | Collation notes in the §70 endnotes. | Fixed. «leído en las imágenes de página», «leída en la imagen de página» and «No se ha visto un impreso oficial del oficio de 1894» are removed from the endnotes; §90 keeps the bounds. |
| GUA3-003 | advisory | The 1896 scope and lapse statements lacked a canonical ground and a recorded search; the Roman review of the council's decrees was unaddressed. | Fixed. The council's authentic Latin–Spanish edition (México, 1900) was found and read on its page images. The Congregation of the Council reviewed the decrees and returned them with corrections (letter of 19 August 1898, citing Sixtus V's *Immensa*). Alarcón promulgated them on 12 October 1898 as «formulados por los Padres … y revisados por la Sede Apostólica», and by edict of 19 January 1899, with his metropolitan authority, put them in force from 19 March 1899 in the dioceses of the province, which the edict names. That edict is now the witness for the territorial scope. The reviewed decrees nn. 438 and 440 say that the apparition «debe sin embargo, admitirse y respetarse» and forbid «hablar, escribir ó enseñar alguna cosa en contrario», while denying that it is dogma of faith. §70 gives them, and §00, §30 and §80 weigh them. «No se conoce acto alguno que la haya revocado» is removed. The relation of the declaration García Ugarte quotes to the reviewed text, and the decrees' force under the 1917 and 1983 Codes, are listed among the open questions in §90. One record was added (below). |
| GUA3-004 | advisory | The ACI Prensa citation had no stable link. | Fixed. §99 gives the aciprensa.com address, the update date (17 November 2026) and the access date. The audit records that the address redirects to the canonical EWTN News page of the same article. |
| GUA3-005 | advisory | O'Gorman part II, ch. IV was cited from an unregistered artifact. | Fixed. The chapter PDF (sha256 3758ea00…, fetched 14 December) is registered as an artifact of the lane's O'Gorman edition and bound. |
| GUA3-006 | advisory | *Perlibenti quidem* was described as thanking the bishops. | Fixed. The §70 table and corpus-status say that it grants the bishops' unanimous request, voices the pope's joy at their concord and exhorts the nation to devotion. |
| GUA3-007 | advisory | A phrase from ZENIT's introduction («un éxito positivo…») was attributed to González. | Fixed. §40 attributes it to ZENIT's presentation; the note says that note 15 repeats it. |
| GUA3-008 | advisory | The §70 closing omitted the 1896 censure. | Fixed. The closing adds that the declaration «censura como temeraria su negación en aquella provincia». |
| GUA3-009 | advisory | §90 suggested that Martínez Baracs examined the Escalada codex. | Fixed. The list item limits Martínez Baracs's critical examination to the annals. |

None declined.

### Source records added or changed

- Added: `fifth-mexican-provincial-council/acta-et-decreta-1896` (work;
  edition `mexico-el-catecismo-1900-ia`; remote facsimile PDF of the
  University of Michigan copy, sha256 fa1155d2…, rights unresolved for the
  scan).
- Added: artifact `parte-segunda-capitulo-cuarto-3758ea00` under the lane's
  O'Gorman edition `unam-iih-digital-2019`. The edition record is unchanged.
- Changed: the lane's 1897 *Historia* edition note, which now gives the
  page images read as pp. 404–407.

### Limits of this record

The verifier's report is the source of the finding summaries above. Each fix
was checked by the author against the witness named in the disposition. The
edition was not printed here.

## Review 4

### Reviewer and object

A fourth independent Claude verifier, fresh, with no part in the writing or
in reviews 1 to 3, checked the leaf on 16 December 2026 at commit
`92b7c8aff2` (review 3's remediation). It read the whole diff from
`2a904b6bea`, §00, §70, §80 and §90 in full, §30 and §40 in context, and the
`research/` records and new source records. It read no author scratch, no
English `sections/` and no other provider's leaf. It ran the content
preflight (exit 0), checked the registered digests of the 1900 council
edition and the 1897 *Historia* against its own fetches, and read the 1900
edition's title page, pp. V–IX and XI–XIII, nn. 434–440 and 480 and its
index on the page images and in the OCR text. The verdict was **FAIL**,
with three blocking and four advisory findings.

### Review 3 findings

All nine GUA3 findings were marked **VERIFIED**; none was found not fixed.
The verifier matched the 1897 Spanish of the 1894 lessons IV–VI against the
page images letter for letter, confirmed the 1898–1899 dates, signatories,
territorial list and quotations on the 1900 page images, and found that the
1896 declaration García Ugarte quotes after *Testimonios históricos
guadalupanos* is not in the 1900 volume, as far as its OCR text and index
can be searched.

### Findings and dispositions

The failure was that the leaf's answer to its central question (what has
competent authority decided about the events of 1531, and what does it
oblige?) differed from section to section after the council's decrees were
found. The answer is now one, stated in §00, on the status card, in §30,
§70 and §80, and in `corpus-status.md`: the Holy See has approved the cult
and has not judged the facts; the Fifth Mexican Provincial Council,
following the council of Antequera, declared the apparition's historical
truth and forbade contradicting it, in provincial decrees reviewed in Rome,
in force from 19 March 1899 in six named dioceses, whose present force is
not established.

| Id | Kind | Finding | Disposition |
| --- | --- | --- | --- |
| GUA4-001 | blocking | The decrees' present force was asserted on the card and in §80, implied lapsed in §70 and left open in §90; §80's counsel («libre», «decirlas con respeto») prejudged it for the dioceses bound. | Fixed. Everywhere the force is stated in the past and dated: put in force on 19 March 1899 in the archdiocese of Mexico and the dioceses of Puebla, Veracruz, Chilapa, Tulancingo and Cuernavaca (card, §00, §30, §70 table and text, §80). Whether they still bind after the Codes of 1917 and 1983 is stated as not established at each place, with the reason (no revoking act found, no canonical study found), and is an open question in §90; no witness settles it. §80's practical paragraph now names the provincial law and its open status where the counsel is given: outside those provinces, a denier may speak, with reasons and respect; in the dioceses named in the 1899 edict, the study does not treat public denial as free while the law's force is unsettled, and advises asking the bishop; the same for Antequera's province. «Bajo la ley universal» limits «que esa ley deja libre». «Para ustedes» adds that the 1899 law was given for a province of Mexico, not for dioceses in the United States. |
| GUA4-002 | blocking | Sentences said «la Iglesia» had approved only the cult, had made no judgment on the facts, or had left the event «en el lugar de la tradición», contradicting the decrees. | Fixed. Limited to the Holy See, with the provincial exception named: §00 («Lo que la Santa Sede ha aprobado es el culto», a new paragraph on the provincial decrees, «La Santa Sede no ha procedido…», and the *Normas* paragraph); the card's «Estado según las Normas» field, which now gives the classification «devoción recibida sin juicio sobre los hechos» only «en lo que toca a la Santa Sede» and says the provincial decrees are legacy acts cited in their own formulas; §70's opening and closing (the Holy See's own texts keep the event in the place of tradition; the provincial council declared its historical truth, ordered it received and venerated, forbade contradicting it and denied it was dogma); §80 («la Santa Sede nunca ha declarado sobrenaturales»). The sweep of the whole leaf found three more, also limited: §40's opening («La Santa Sede no ha juzgado las apariciones»), and §50's «Lo que dice la Iglesia» paragraph and claims table («Ningún acto de la Santa Sede declara…»), which now report that the Mexican decrees call the image «miram Effigiem» without saying how it was formed, and that the summary of Antequera speaks of it as «milagrosamente pintada». |
| GUA4-003 | blocking | What the 1898 review does and does not make of the decrees was asserted without a canonical witness; n. 440's purpose clause was not reported; §30's «ningún acto de la Santa Sede le reprocha» did not account for it. | Fixed with a witness: Franz Xaver Wernz, *Ius Decretalium*, t. II, 3rd ed., Prato, 1915, n. 855, V, pp. 745–746, read on the page images. Papal confirmation of provincial councils was not required and not ordinarily given in specific form; the *recognitio* by the Congregation of the Council was correction and censure, which «sane non efficit, ut decreta Concilii transformentur in decreta pontificia et ad universalem Ecclesiam extendantur», nor approves with supreme authority everything stated in them, but attests that, once corrected, nothing in them deserves censure, so that the decrees «etsi maneant decreta Concilii» are more easily executed. §70 states the answer with this witness, after quoting the edict's «legítimamente confirmados por la Suprema Autoridad de la Iglesia» and the promulgation's «emendationibus ac modificationibus adiectis, supremam perfecerunt illius recognitionem»; §00, the card and §80 give it briefly. «No los hizo ley de la Iglesia universal» is removed from §80. n. 440's Latin purpose clause is quoted in §70 and §30 with the leaf's own Spanish. The clause's source was traced to the Holy Office's note of 9 July 1888, which reproved the bishop of Tamaulipas «summopere» for his «agendi loquendique modum contra miraculum seu apparitiones»; n. 440 repeats those words. §30 now says that no known universal law forbids the historical judgment, reports the 1888 note as a reproof of one bishop's conduct that declares nothing on the event, and weighs n. 440's clause as looking to a possible reproof, not citing a general censure. §70 has a new subsubsection on 1888; §00 and the card report it. The 2006 note of the Pontifical Council for Legislative Texts on *recognitio* was read and agrees, but postdates the act and is not cited. |
| GUA4-004 | advisory | §80 called the declaration the strongest act and rested the practical rule on it; §70 gave it «peso propio». | Fixed. §70 and §80 now rank alike: the reviewed decrees weigh more than the declaration, which is known only by García Ugarte's quotation, is not in the authentic edition, and has no shown force of its own («su peso es el de esa cita, y lo que obligó en la provincia fue el texto revisado»). The practical rule rests on the decrees. The decree's own «temeritatis» is reported as the place where the two texts touch. |
| GUA4-005 | advisory | n. 437 follows the Council of Antequera, which the leaf neither reported nor searched for. | Fixed as far as the sources allow. n. 437's words are quoted where the decrees are introduced (§70) and in §00. The Antequera acts (Rome, Vatican press, 1894) were searched for in Internet Archive metadata and not found; the Google Books API (429) and the HathiTrust catalog (403) refused. Their chapter is reported through the 1897 *Historia*, vol. II, pp. 365–366, read on the page images, which summarizes it (the apparition «dignísima de toda fe», monuments showing «la verdad histórica de este hecho prodigioso», a prohibition with the same purpose clause) and says the Congregation of the Council approved the acts in 1894. The leaf states that reference and its limit (§70 table and text, §80, §90). «Los actos más fuertes» became «entre los actos más fuertes»; «en ninguna otra» and «fuera de ella no obligó nunca» were removed. The Durango, Guadalajara and Michoacán councils of 1896–1897 (García Ugarte, intro., p. 37, n. 9) were not examined; §90 lists them as open. |
| GUA4-006 | advisory | The 1900 Spanish was quoted and weighed as the reviewed text; the promulgated text is the Roman Latin. | Fixed. The Latin of nn. 434, 437, 438 and 440 was read on the page images of the 1899 Mexican second Latin edition (the 1900 scan's Latin column at n. 440 being illegible) and is quoted in §70 and §80 with the leaf's own Spanish; §90 says the promulgated text is the Roman edition of 1898 («in exemplari Romae typis vaticanis edito»), not seen, and that the 1900 Spanish is cited as the province's translation. §70 notes that this Spanish renders «esse recipiendam ac venerandam» as «admitirse y respetarse» and omits «in hac provincia». In the leaf's own voice the verbs are «recibir y venerar». `corpus-status.md` is corrected. |
| GUA4-007 | advisory | §90 listed the declaration twice and put a first-hand reading in the second-hand list; its 1894 open question followed the translation. | Fixed. The duplicate item is removed (the declaration stays in the García Ugarte item; the 1900 and 1899 readings are under «Fuentes y cómo se leyeron»). The 1894 open question now quotes «uti antiqua et constanti traditione mandatur». Two second-hand items were added (the 1888 note; the Antequera chapter). |

None declined.

### Source records added or changed

- Added: edition `mexico-herrero-1899-ia` of the lane's
  `fifth-mexican-provincial-council/acta-et-decreta-1896` (the 1899 Mexican
  second Latin edition, Princeton Theological Seminary copy), with remote
  artifact `ia-pdf-d3d6a57d` (sha256 d3d6a57d…, 368 pages, rights unresolved
  for the scan).
- Added: work `franz-xaver-wernz/ius-decretalium`, edition
  `prati-giachetti-1915-tomus-ii-pars-2-ia` (tome II, part 2, third edition,
  Trent University Library copy), with remote artifact `ia-pdf-da7eb67e`
  (sha256 da7eb67e…, 800 pages, rights unresolved for the scan).
- Changed (lane records only): the council work's description (Latin
  formulas, Antequera, the 1888 echo) and its 1900 edition's notes (n. 434,
  the deferral, the Spanish renderings); the 1897 *Historia* work
  description, edition notes and artifact provenance (pp. 309–311 and
  365–366 added).
- Bindings: two added (51 in all); the 1897 *Historia*, the 1900 council
  edition and García Ugarte bindings updated; every fingerprint recomputed
  with the source library's function.

### Limits of this record

The verifier's report is the source of the finding summaries above. Each fix
was checked by the author against the witness named in the disposition. The
present force of the 1899 decrees, the text of the Antequera decree and the
original of the 1888 note remain open. The edition was not printed here.

## Review 5

### Reviewer and object

A fifth independent Claude verifier, fresh, with no part in the writing or
in reviews 1 to 4, checked the leaf on 16 December 2026 at commit
`ccc48c2e40` (review 4's remediation). It read the whole diff from
`92b7c8aff2`, §00 with the status card, §70, §80 and §90 in full, §30 from
its discussion of authority to the end, §40's opening and §50's changed
passages, the review 4 dispositions and the new and changed source records.
It read no author scratch, no English `sections/` and no other provider's
leaf. It ran the content preflight (exit 0). It fetched the Wernz volume and
the 1899 Latin edition itself and matched both against the registered
digests, checked the 1897 *Historia*, the 1900 djvu text and García Ugarte
against their digests, and read on the page images Wernz pp. 745–746, the
1899 edition's title page, pp. 11 and 15–16 and nn. 434–440, and the
*Historia* pp. 309–311 and 365–367. The verdict was **FAIL**, with two
blocking and four advisory findings.

### Review 4 findings

All seven GUA4 findings were marked **VERIFIED**; none was found not fixed.
The verifier judged the canonical answer consistent from section to section,
found every Latin quotation of nn. 434–440 and of the promulgation matching
the 1899 page images, found the study's account of Wernz faithful, the 1888
note and the Antequera summary reported accurately, and §80's counsel for
the dioceses bound in 1899 sound.

### Findings and dispositions

| Id | Kind | Finding | Disposition |
| --- | --- | --- | --- |
| GUA5-001 | blocking | The *Historia* pages cited for Antequera (vol. II, pp. 365–367) also report the first diocesan synod of Chilapa (1893), whose bishop ordered a «profesión de Fe en la Maravillosa Aparición»; the leaf omitted it, so «dos provincias», «como ley de sus provincias», «las excepciones conocidas» and «ninguno de esos actos impone…» misstated the known particular law. | Fixed. Read on the page images (p. 366, ll. 8–38; p. 367, ll. 1–11). §70 has a table row and a paragraph after Antequera: the clergy's request, the synod's approval, the decree «aprobamos y sancionamos la siguiente profesión de Fe en la Maravillosa Aparición de la Santísima Virgen de Guadalupe», and its four classes (children at First Communion, boarding seminarians on entry, ordinands before any order, parish priests on taking possession), with «esa creencia bendita, perfectamente comprobada»; weighed as diocesan law of a see bound from 1899 by the provincial decrees, known only through the 1897 report, which abbreviates the decree and does not give the profession's text, present force not established; the 1895 synod briefly. The profession's text is not composed. §70's opening now says «dos concilios provinciales y un sínodo diocesano de México», and its closing names Chilapa. §00 («como ley particular de sus provincias y diócesis», a sentence on Chilapa, the *Normas* paragraph), the card (competent authority, acts, status) and §00's closing sentence on the councils include the synod. §80: «leyes particulares mexicanas, de dos provincias y de una diócesis»; the subsection is retitled «El peso de las leyes particulares» and gains a paragraph on Chilapa; the practical counsel treats Chilapa as its own case; the closing now says none of these acts could make the apparition a truth of faith (CCC 67), that the 1896 decrees say so expressly of it, and that the Chilapa decree, whose profession is unknown, calls the belief «perfectamente comprobada». «Para ustedes» speaks of the laws for a province and dioceses of Mexico. §90 adds a second-hand item and an open question (the profession's text and the decree's force). `corpus-status.md` has rows for both synods and a diocesan-law bullet. |
| GUA5-002 | blocking | §80's «Fuera de las provincias de aquellos concilios … puede decirlo» went beyond §90, which lists the Durango, Guadalajara and Michoacán councils as not examined. | Fixed. «Fuera de México, donde no se conoce ley particular sobre la aparición, quien piense que el relato no es histórico puede decirlo…»; inside Mexico the counsel to ask the bishop now covers «las demás provincias y diócesis mexicanas cuyos concilios o sínodos de aquellos años pudieron haber legislado sobre el asunto». §90's open question adds the unexamined diocesan synods. |
| GUA5-003 | advisory | The 1888 note survives as an excerpt in the bishop's circular, with the circular's own dots, printed by the leaf as an editorial «[…]»; statements about what the note does not declare went a degree beyond the excerpt. | Fixed. §70 prints the Latin with the circular's dots and says the circular reproduces the note with an omission; its note says the circular gives an extract and the dots are the circular's. §70, §00, the card and §30 say «lo que la circular reproduce de la nota» (or «lo que de la nota se conoce») declares nothing on the event. `corpus-status.md` records the excerpt. |
| GUA5-004 | advisory | Negatives in the body were stated as searches («no se han podido leer», «no se ha hallado», «no se ha examinado»). | Fixed. §70: «Las actas de Antequera se conocen sólo por ese resumen»; «Esa declaración no figura en la edición auténtica»; «No se conoce acto que la revoque, y no está establecido si sigue obligando en ellas después de los Códigos de 1917 y 1983». §80: «No se conoce acto que los revoque, y si siguen obligando hoy … no está establecido»; Antequera's decree «se conoce sólo por un resumen». A sweep of §00–§80 found no other. §90 keeps the limits. |
| GUA5-005 | advisory | §80's present-tense counsel used the 1899 see names, which no longer designate the same territories. | Fixed without a witness for today's sees, which was not sought: «En los territorios de la arquidiócesis de México y de las diócesis de Puebla, Veracruz, Chilapa, Tulancingo y Cuernavaca tal como eran en 1899 (los nombres son los de 1899, y no designan necesariamente las diócesis de hoy)». No present-day see is named. |
| GUA5-006 | advisory | Wording: (a) §80 said the declaration «nombra la misma censura que el decreto»; (b) §70 dropped «supremam»; (c) §70 rendered «omnino prohibemus» impersonally and «loqui» as «decir». | Fixed. (a) «Su censura es la temeridad, que el decreto nombra sólo entre las causas de una posible reprensión de Roma». (b) «completaron su revisión suprema con enmiendas y cambios». (c) «prohibimos del todo que nadie se atreva a hablar, escribir o enseñar nada en contrario». |

None declined.

### Source records changed

- The 1897 *Historia* work description (chapter 18 now includes the Chilapa
  synods, pp. 365–367), its edition notes (pp. 365–367, PDF pp. 383–385)
  and artifact provenance (PDF pp. 383–385). No record added.
- Bindings: the *Historia* binding's loci («vol. II, pp. 365-367») and
  context (Chilapa; the 1888 excerpt); every fingerprint recomputed with the
  source library's function.

### Limits of this record

The verifier's report is the source of the finding summaries above. Each fix
was checked by the author against the page images named in the disposition.
The text of the Chilapa profession, the synodal acts, the decree's present
force, and the councils and synods not examined remain open. The edition was
not printed here.

## Cambio tipográfico posterior a la revisión

2026-12-16, by the coordinator, after the reviews above. In `sections/10-estratos-documentales.tex` the
century numeral in one heading, `\subsubsection{Los documentos españoles del siglo~XVI}`, is now set in capitals
(`XVI`) instead of small capitals (`\textsc{xvi}`). The print font, Latin Modern,
has no bold small capitals, so native print, in the browser and in the Pages
gate, refused the heading. No wording changed. Small-capital numerals in the body
text are unchanged; they print correctly.

## Review 6

### Reviewer and object

A sixth independent Claude reader with no part in the writing verified the
remediation of review 5 on 16 December 2026: the diff from `ccc48c2e40` to
`b176e751d1`, §00, §70 from the provincial acts on, §80 and §90 in full, and
the typographic change above (`9a91feeed7`). It read the 1897 *Historia*,
vol. II, pp. 310 and 365–367, on the page images of the registered PDF
(SHA-256 `c17a5bb6…`, rechecked). The content preflight exited 0. The
verdict was **PASS**: all six GUA5 findings VERIFIED, the canonical answer
consistent from chapter to chapter, no new blocking finding, two new
advisory findings.

### Findings and dispositions

| Id | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| GUA6-001 | advisory | §80 names «la provincia de Antequera» in its present-tense counsel without the extent it had when its council met, the defect GUA5-005 fixed for the 1899 sees. | Fixed by the coordinator: «…cuyo decreto se conoce sólo por un resumen, en el territorio que la provincia tenía en 1892--1893». No present-day see is named; §70 dates the council 1892–1893. |
| GUA6-002 | advisory | §80's «Fuera de México, donde no se conoce ley particular» does not disclose that the acts of the 1899 Latin American Plenary Council were sought and not examined (`source-audit.md`). | Fixed by the coordinator: §90's open questions gain «Si el concilio plenario de América Latina, celebrado en Roma en 1899, legisló sobre la aparición. Sus actas no se han examinado, y que fuera de México no se conozca ley particular sobre ella no excluye que ese concilio la diera.» |

The two fixes are advisory-only wording within §80 and §90, checked by the
coordinator against the verifier's findings; no source, binding or other
chapter changed.
