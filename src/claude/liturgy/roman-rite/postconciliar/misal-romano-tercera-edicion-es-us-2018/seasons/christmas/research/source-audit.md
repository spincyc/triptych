# Source audit

What each part of the volume rests on, how each quotation was checked, and
the limits of the checks. Source ids are bound in `source-bindings.toml`;
every Spanish block quotation and every inline quotation from a restricted
Spanish page is recorded in `renderings.toml`.

## Quotation checks

- **Torres Amat.** Every block and inline Scripture quotation was compared
  character by character with the tracked verse files of the 1883 Barcelona
  edition (Emendatio transcription, CC0). One inline phrase that did not match
  (1 Jn 1, 1, «lo que palparon nuestras manos») was corrected to the
  transcription's words. Lc 1, 55 is printed with a closing period the
  transcription lacks. Verse numbers follow the Vulgate; Hch 7, 58-59 (TA) =
  Lectionary 7, 59-60 is noted in the text.
- **Own renderings (Latin, Greek).** Made directly from the registered Latin or
  Greek: the checked Pustet 1888 lessons, the checked PL 38 and PL 76 texts,
  and the Sophia Scriptura digital texts of Leo, Ambrose, Augustine's Tractates,
  Gregory Nazianzen and Chrysostom, reading only their original-language
  fields. Nazianzen's Greek is a heavily corrupted OCR; readings were restored
  by sense and are not collated against PG page images. Each own rendering is
  labelled «traducción propia del latín» or «del griego» in the text.
- **Spanish authors.** John of the Cross (1914), Lope de Vega (1872) and Teresa
  of Jesus (1919) were quoted from the tracked checked transcriptions,
  in their editions' spelling. Lope's lullaby omits stanza 3 (marked) and keeps
  the 1872 abbreviation «Que se duerme, etc.» in stanza 2.
- **Restricted Spanish pages.** The Directory on Popular Piety (nn. 99, 109,
  111) and *Admirabile signum* (n. 1) are quoted inline in a few words, from
  bytes fetched whole and matched to the registered SHA-256; no restricted text
  is reproduced at length or registered.
- **Latin prayers and hymns.** Printed exactly as in the checked transcriptions
  of the 1888 Breviary (hymns, O admirabile commercium, Alma Redemptoris with
  versicle and collect), the 1862 Missal (collect of 1 January) and the 1922
  Missal (Epiphany and Baptism collects). The Breviary's versicle signs are
  printed as V. and R. The Spanish explanations after each are not
  translations offered for prayer.

## Claims by part

- **Theology and history (10, 12, 14).** Stations and octave headings from the
  Hadrianum (Wilson 1915, registered passages; the octave heading read in the
  checked text). 1 January's history: AAS 1960 calendar (registered context),
  1969 calendar and commentary (registered contexts), *Marialis cultus* 5 (read
  in the Spanish page fetched 2026-12-16, SHA-256 `d57276f9…`; the registered
  artifact carries no hash). Holy Name 1721 / 1969 / 2002 and Holy Family 1921 /
  1969: commentary (registered context) and the 2002 Missal. Greccio: *Admirabile
  signum* 2 (Spanish), which reports Celano.
- **Practice (20-29).** Customs are described as customs, by place, without
  dates not found in a source. The Directory (Spanish) nn. 99, 103-104, 106, 108,
  109, 111, 112, 118-120 read in the Spanish page. CCC 2181 read in the Spanish
  page. Law: Latin canons (registered passages), the U.S. decree of 1991 and the
  1966 statement (English, registered, paraphrased in Spanish), Hawaii
  (USCCB calendar note), GIRM 355a (registered), Enchiridion concession 26 §1
  (Latin page fetched and matched).
- **The days (30-44).** Readings and Lectionary numbers: see
  `calendar-verification.md`. Collects named by Latin incipit; the three printed
  in appendix B agree with the 2002 Missal by the registered comparisons. Saints:
  Seton from her own English (O'Shea 1869, registered passages), paraphrased;
  Neumann and Bessette from the Latin decretal letters *Regni caelorum* and
  *Quae stulta* (re-fetched; the registered artifacts carry no hash); Raymond and
  Becket from the 1888 Breviary OCR lessons, paraphrased; Basil and Gregory from
  Nazianzen's Or. 43. Office of Readings authors from the French and Italian
  presentations of the same Latin Office.
- **Appendices.** A: every number and citation per `calendar-verification.md`.
  B: as above. C: the seven cases computed and compared; law entries as above.

## Removed or softened during writing

Claims for which no registered or fetched witness was found were taken out:
the authorship of *A solis ortus cardine* and *Salvete flores martyrum* (now
"un canto antiguo" and "el himno del antiguo Breviario"); details of Seton's and
Bessette's lives not in the sources read; a claim that the Baptism collect
stood in the old octave of the Epiphany; a legend about the name of the
Midnight Mass; the edition number of the *Enchiridion*. The Greccio account
now rests on *Admirabile signum* 2, since only an English edition of Celano
is registered.

## Limits

- Torres Amat is checked against the digital transcription, not against page
  images of the 1883 printing.
- The Becket, Raymond and *Salvete flores* material rests on the 1888 Breviary's
  OCR layer, not collated with page images; nothing from it is quoted.
- Nazianzen's Greek rests on corrupted OCR, restored by sense.
- The 1969 commentary and calendar, the AAS 1960 calendar, the OLM block, the
  CIC canons, GIRM 355 and the Hadrianum prayers other than the octave heading
  are relied on through their registered contexts.
- The Spanish *Liturgia de las Horas* and the Spanish Lectionary pages were not
  read: the USCCB Spanish readings pages answered with a bot challenge.
- A Wayback Machine query was refused by the environment and not retried.
- Several Holy See pages returned 404 or empty shells (a Spanish homily of the
  2010 canonization; Spanish, Italian and Latin pages of the 1977 canonization
  homily); none is used.
