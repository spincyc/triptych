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
  Lectionary 7, 59-60 is noted in the text, and so are 1 Tes 4, 12-13 (TA) =
  Lectionary 4, 13-14 and Mal 4, 2 (TA) = 3, 20.
- **Own renderings (Latin, Greek).** Made directly from the registered Latin or
  Greek: the checked Pustet 1888 lessons, the checked PL 38 and PL 76 texts,
  and the Sophia Scriptura digital texts of Leo, Ambrose, Augustine's Tractates,
  Gregory Nazianzen and Chrysostom, reading only their original-language
  fields. After cold review 3 three Augustine texts were added in the same
  way: *De Trinitate* IV, 5 (PL 42) and *Confessions* IX, 12, 33 (Knöll, CSEL
  33), each from the site's whole data file fetched with curl on 2026-12-16,
  hashed and registered as a remote artifact (bytes not retained, since the
  pages name no digitizer for their CC BY-SA text); and the first homily on
  1 John, 1, 1, from the tracked PL 35 text already in the library (Open Greek
  and Latin, CC BY-SA 4.0). Nazianzen's Greek is a heavily corrupted OCR; on 2026-12-16 each of
  the four Nazianzen renderings (Or. 38, 1; 39, 15; 39, 16; 43, 63) was
  collated with the printed Greek of Migne, PG 36 (Paris, 1858), on page images
  of the Internet Archive scan fetched with curl, hashed and registered as
  `edition.gregory-of-nazianzus.orationes.1858-migne-pg-36` (four leaf
  artifacts, bytes not tracked). The collation restored an omitted clause of
  39, 15 and corrected readings in 39, 15 and 43, 63; 38, 1 and 39, 16 stood.
  Fulgentius's sermon is numbered Sermo 3 as the Italian Office heads its
  26 December reading. Each own rendering is labelled «traducción propia del
  latín» or «del griego» in the text.
- **Spanish authors.** John of the Cross (1914), Lope de Vega (1872) and Teresa
  of Jesus (1919) were quoted from the tracked checked transcriptions,
  in their editions' spelling. Lope's lullaby omits stanza 3 (marked) and keeps
  the 1872 abbreviation «Que se duerme, etc.» in stanza 2.
- **Restricted Spanish pages.** The Directory on Popular Piety (nn. 99, 109,
  111, 118, 249, 251) and *Admirabile signum* (n. 1) are quoted inline in a few words,
  from bytes fetched whole and matched to the registered SHA-256; no restricted
  text is reproduced at length or registered. The Directory passages are
  registered under main's Spanish edition
  `…directory-on-popular-piety-2001.2026-12-14-vatican-es`, whose artifact has
  the same bytes as the page read.
- **Latin prayers and hymns.** Printed exactly as in the checked transcriptions
  of the 1888 Breviary (hymns, O admirabile commercium, Alma Redemptoris with
  versicle and collect), the 1862 Missal (collect of 1 January) and the 1922
  Missal (Epiphany and Baptism collects). The Breviary's versicle signs are
  printed as V. and R. The Spanish note after each summarizes the text in the
  third person and is not a translation. The collects of St John, the Holy
  Innocents and the Holy Family are named by incipit from the 2002 Missal
  pages of Biblia Clerus (restricted, fetched whole and matched to their
  registered SHA-256) and summarized in one sentence.

## Claims by part

- **Theology and history (10, 12, 14).** The 25 December entry of the
  *Depositio martyrum* in the Chronograph of 354 from the registered passage and
  its tracked primary text, compared with the page image of Mommsen's MGH
  edition (p. 71; viewed, not registered). Stations, the Stephen and Innocents
  feasts and octave headings from the Hadrianum (Wilson 1915, registered
  passages; the octave heading read in the checked text). The three Masses
  attributed to Telesphorus from lesson v of his feast in the 1888 Breviary
  OCR (appendix pp. 22*-23*). Augustine on the lengthening days from
  *Tractatus* 14, 5 in the tracked PL 35 text. The Maurist dating of Or. 38 to
  Christmas 380 at Constantinople from the PG 36 preface (leaf 0169). 1 January's history: AAS 1960 calendar (registered context),
  1969 calendar and commentary (registered contexts), *Marialis cultus* 5 (read
  in the Spanish page fetched 2026-12-16, SHA-256 `d57276f9…`; the registered
  artifact carries no hash). Holy Name 1721 / 1969 / 2002 and Holy Family 1921 /
  1969: commentary (registered context) and the 2002 Missal (the 3 January
  proper on the Biblia Clerus page, matched to its registered SHA-256).
  Greccio: *Admirabile signum* 2 (Spanish), which reports Celano, and the
  Directory n. 104. The origin of the 25 December date (added after cold
  review 3, completed after cold review 4): Augustine, *De Trinitate* IV, 5,
  in Latin, for the belief that Christ was conceived and died on 25 March.
  The statements of modern scholarship (Clement of Alexandria and the
  pseudo-Cyprianic *De pascha computus* on other dates; the 25 December words
  in a manuscript of Hippolytus's commentary on Daniel and the judgement that
  they are a certain interpolation, with Funk and Bonwetsch, and the reasons
  given; Tertullian and the 25 March tradition; Duchesne's computation theory,
  the article's own support for it and its objection; the civil calendar's
  *Natalis Invicti* and Aurelian; the words of the sermon on the solstices;
  the author's own view) come from C. C. Martindale's article «Christmas» in
  *The Catholic Encyclopedia* (1908), read in the tracked article text and
  attributed to the article in the text. Benedict XVI's general audience of
  23 December 2009, paragraphs 4 and 5 counting the salutation as 1, was read
  in the Spanish page fetched whole with curl on 2026-12-16 and newly
  registered (SHA-256 `16b9ff3c…`, the same bytes cold review 4 fetched): it
  names Hippolytus as the first to state the date clearly (quoted briefly)
  and says the feast took the place of the Roman *Sol invictus*
  (paraphrased). The two sides on Hippolytus are set side by side, each
  attributed; Hippolytus himself is not quoted, and the registered Greek of
  the commentary was not read. Two details of the solstice sermon are not
  Martindale's, who quotes its Latin as Chrysostom's from an edition of 1588.
  That it «corría con el nombre de san Juan Crisóstomo» rests on its being a
  Latin sermon printed among Chrysostom's works, while Chrysostom preached in
  Greek; cold review 4 identified it as *De solstitiis et aequinoctiis*, CPL
  2277, among the Latin sermons transmitted under his name. That its *Sol
  iustitiae* is Malachi's rests on the words of Mal 4, 2 and on the sermon's
  own «de quo Malachias propheta dixit», which cold review 4 read in R.
  Pearse's online transcription; that transcription was not read for the
  book. The Chronograph's civil calendar was not read in a primary witness. The reform from the Council to the U.S. Spanish
  Missal: *Sacrosanctum Concilium* 107 in the Latin page and *Mysterii
  paschalis* and the 1970 and 2000 decrees in the 2002 Missal PDF, both
  fetched whole on 2026-12-16 and matched to their registered SHA-256; the
  2018 date as in appendix C.
- **Practice (20-29).** Customs are described as customs, by place, without
  dates not found in a source. The Directory (Spanish) nn. 99, 103-104, 106,
  108-112, 118-120, 249 and 251 read in the Spanish page. CCC 2181 and 2447
  read in the Spanish pages (2447 fetched on 2026-12-16 and matched). Chapter
  28 (rebuilt after cold review 3): Torres Amat (1 Tes, Sant, Lc 14, Mt 25,
  Rom 12, Heb 13), Augustine's *Confessions* IX, 12, the Directory nn. 111,
  249 and 251, CCC 2181 and 2447, cann. 919 §3, 921-922, 1001 and 1004 (Book
  IV page re-fetched on 2026-12-16 with an identical SHA-256; new canon
  passages registered under main's Latin edition), and Seton's Pisa journal
  (O'Shea vol. I, pp. 130-131). Law: Latin canons (registered passages), the U.S. decree of 1991 and the
  1966 statement (English, registered, paraphrased in Spanish), Hawaii
  (USCCB calendar note), GIRM 355a (registered), Enchiridion concession 26 §1
  (Latin page fetched and matched). The rule for two consecutive days of
  precept rests on cann. 1247 and 1248 §1 alone; no U.S. or Holy See statement
  on the question is registered, and none is used.
- **The days (30-44).** Readings and Lectionary numbers: see
  `calendar-verification.md`. Collects named by Latin incipit; the three printed
  in appendix B agree with the 2002 Missal by the registered comparisons. Saints:
  Seton from her own English (O'Shea 1869, registered passages), paraphrased;
  Neumann and Bessette from the Latin decretal letters *Regni caelorum* and
  *Quae stulta* (re-fetched; the registered artifacts carry no hash); Raymond and
  Becket from the 1888 Breviary OCR lessons, paraphrased; Basil and Gregory from
  Nazianzen's Or. 43. Office of Readings authors from the French and Italian
  presentations of the same Latin Office. The Epiphany transfer from Universal
  Norms n. 7, read in the 1969 *Calendarium Romanum* PDF (bytes matched).
- **Appendices.** A: every number and citation per `calendar-verification.md`.
  B: as above. C: the seven cases computed and compared; law entries as above.

## Removed or softened during writing and review

Claims for which no registered or fetched witness was found were taken out:
the authorship of *A solis ortus cardine* and *Salvete flores martyrum* (now
"un canto antiguo" and "el himno del antiguo Breviario"); details of Seton's and
Bessette's lives not in the sources read; a claim that the Baptism collect
stood in the old octave of the Epiphany; a legend about the name of the
Midnight Mass; the edition number of the *Enchiridion*. The Greccio account
now rests on *Admirabile signum* 2, since only an English edition of Celano
is registered. After cold review 1 (see `cold-review.md`): the maxims that
restated quotations, the contrasts with positions no one holds, the motives
given for Church practice without a witness, and the book's references to
itself; the term *comites Christi*, for which no witness was found; the claim
that the image of the flowers passed from the sermon to the hymn; the
announcement of Easter placed "after the Gospel"; and unwitnessed claims about
what many parishes do. After cold review 2: the closing maxims, applications
and inventories of the reader's life that remained (chapters 10, 14, 20, 22,
24, 26, 28, 30-36, 38 and 40); the Christmas supper, the gifts for the poor
and the gifts of the Kings, each now told once, and the crib customs no longer
repeated in chapter 24; Seton's Epiphany of 1805, now told once (chapter 40)
and only as her January 1805 letter and 1815 note tell it; the claim that the
Office of the octave days has "sus salmos propios"; and the Office of Readings
on the morning of 24 December, now stated only for a weekday. After cold
review 3: the closing paragraph of chapter 10 that restated Leo, the
restatements in chapters 28, 33 and 37 and the Leo clause in chapter 24; the
crib at Candlemas, the Directory n. 120, the Rosca and tamales, the carols
and the laying of the Child, now each told once (chapter 26, or chapter 20
for the carols) and pointed to elsewhere by chapter number; and three Seton
paraphrases corrected against O'Shea (her words to William at Pisa, the
St Stephen note as a note and not a prayer, and the 1815 note as an Epiphany
note and not one written after Communion). After cold review 4: the
sentence that credited Augustine with deriving the birth from the Passion
(he records a belief and a tradition), and the Aurelian and «gusto de la
época» clauses, now marked as the article's; the two Mt 25 sentences that
made the healthy and the settled the Lord's addressees, now addressed to
those who visit and welcome; and the verse-numbering note inside the
bereavement passage, moved into the witness label.

## Limits

- Torres Amat is checked against the digital transcription, not against page
  images of the 1883 printing.
- The Becket, Raymond and *Salvete flores* material rests on the 1888 Breviary's
  OCR layer, not collated with page images; nothing from it is quoted.
- Nazianzen's Or. 43, 19 and 43, 24, read for context only, rest on the OCR
  and were not collated.
- The Telesphorus lesson and the antiphon *Hodie caelesti sponso* rest on the
  1888 Breviary's OCR layer; only the antiphon's incipit is printed.
- Fulgentius's sermon number rests on the Italian Office's heading alone.
- The *De Trinitate* and *Confessions* renderings rest on the Sophia
  Scriptura digital Latin, which the site marks as not yet checked; neither
  was collated with page images of PL 42 or CSEL 33.
- Modern scholarship on the origin of the date is reported as one article
  of 1908 states it, with Benedict XVI's catechesis of 2009 on Hippolytus
  and the *Sol invictus*; no later study was read, and the Hippolytus
  passage was not read in a witness of the commentary.
- The 1969 calendar, the AAS 1960 calendar, the OLM block, the CIC canons,
  GIRM 355 and the Hadrianum prayers other than the octave heading are relied
  on through their registered contexts; the 1969 commentary through its
  registered passages, whose PDF was fetched for Norms n. 7.
- The Spanish *Liturgia de las Horas* and the Spanish Lectionary pages were not
  read: the USCCB Spanish readings pages answered with a bot challenge.
- A Wayback Machine query was refused by the environment and not retried.
- Several Holy See pages returned 404 or empty shells (a Spanish homily of the
  2010 canonization; Spanish, Italian and Latin pages of the 1977 canonization
  homily); none is used.
