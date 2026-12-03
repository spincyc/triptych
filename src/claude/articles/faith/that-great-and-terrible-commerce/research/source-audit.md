# Source audit: That Great and Terrible Commerce

Every consequential citation is bound in `source-bindings.toml`. This file
records how each class of source was read, the authority classification used in
the body, negative results, substitutions and open weaknesses.

## How the witnesses were read (2026-11-30)

| Witness | Record | Reading |
| --- | --- | --- |
| Breviarium Romanum, Pustet 1888, pars hiemalis, pp. 223, 231, 233 | Pustet antiphon passage record | Page images fetched from the Internet Archive item and read: feast title and I Vespers direction (p. 223), Lauds antiphon 1 (p. 231), II Vespers direction (p. 233). |
| Bute, Roman Breviary 1908, vol. 1, p. 315 | Bute New Year's Day antiphons passage | Page image read; English of antiphon 1 confirmed whole. |
| Missale Romanum, Mame 1922 | whole PDF artifact, SHA-256 matched on download | Page images read at PDF pp. 134, 137, 219, 390, 577, 924, 925. |
| Missale Romanum 1962, CMAA facsimile | facsimile artifact, SHA-256 matched | Page images read for nos. 115, 126, 567/569, 1031, 1194, 1249, 1676. Presence only; no 1962 wording quoted. |
| Lasance and Walsh 1945 | facsimile artifact, SHA-256 matched | Page images read at PDF pp. 140-141, 143-144, 278, 555, 573, 717, 766, 1407-1409. |
| PL 54 (Leo), Garnier 1881 | PDF artifact, SHA-256 matched | Page images read: col. 181 (Sermo 17), col. 317 (Sermo 53), col. 321 (Sermo 54), col. 330 (Sermo 57). |
| PL 38 (Augustine), 1845 | PDF artifact, SHA-256 matched | Page image read: col. 726 (Sermo 130). |
| NPNF and ANF (CCEL transcriptions) | tracked CCEL text artifacts | Read at the loci bound; state recorded as inspected, not verified against printed pages. |
| Athanasius, De Incarnatione 54.3 | existing checked-text artifact | Text read and cross-read against the volume's tracked optical text. |
| Summa theologiae, English Dominican translation | Gutenberg body artifacts | III q. 48 aa. 2, 4 and II-II q. 100 a. 1 read whole. |
| Douay-Rheims; Clementine Vulgate | verse-text artifacts | Each quoted verse read in the TSV. After cold review, 2 Esdras 1:5 (*magne atque terribilis*) and Daniel 9:4 (*magne et terribilis*) re-read separately; Acts 20:28 and Ps 68:5 added. |
| Gregory of Nyssa, Great Catechism, NPNF2-05 | new tracked CCEL whole-volume text (2026-11-30) | Chapters XXII-XXVI with notes 2000-2001 read. Inspected, not page-checked. |
| Augustine, Tractates on John 10.6, NPNF1-07 | existing CCEL text | Section 6 read whole. |
| Trent, Session VI ch. 7 | new remote leaf image (Tauchnitz p. 28); Waterworth OCR (hash-matched) | Latin read on the page image; Waterworth English p. 34 read in OCR; session date read in both. |
| CCC 526, 615-616 | two new restricted artifact records | Holy See pages fetched, hashed and read. |
| Missale Romanum 2002, Ordo Missae no. 24 | existing passage; restricted PDF re-fetched, hash-identical | Text of no. 24 read; cited by incipit only. |
| Mame 1922 pp. 368, 378 | existing PDF artifact | Easter Thursday Postcommunion and Easter IV Secret read on page images after cold review. |
| CIC can. 1; Pascite gregem Dei | existing liber I artifact (hash-identical refetch); new restricted Latin HTML record | Can. 1 read; constitution's date and effective date read. |
| CCC 460; 2118-2122 | two new restricted artifact records | Holy See pages fetched, hashed and read; bytes not retained. |
| CIC Latin Book IV and Book VI; English Book VI | existing restricted artifacts | Re-fetched 2026-11-30; SHA-256 identical to the registered values; cann. 848, 945-947, 1380 read. |
| Missale Romanum 2002, *commercium* prayers (verification round) | existing restricted PDF artifact, hash-identical | Christmas Night super oblata (PDF pp. 104-105), Easter Thursday postcommunion (pp. 228-229; repeated pp. 233, 239, 243, 249, 254), Easter V super oblata (p. 247), Suscipe ... commercia gloriosa (pp. 108, 115, 117, 284) read in the text layer. Cited only by words shared with Mame 1922 or Feltoe; no 2002 English used. |
| Feltoe, Sacramentarium Leonianum 1896, p. 10 | existing verified passage (feltoe-exercemus image); PDF re-fetched, hash-identical | Page image read: April XXIII, *Exercemus Dne gloriosa commercia offerimus quae dedisti ut te ipsum mereamur accipere per.*, note 8 *Edd. exercentes*. |
| Augustine, Confessiones X.43.70, Knöll CSEL 33 (1896), p. 279 | new passage on the registered PDF (re-fetched, hash-identical) | Page image read: *cogito pretium meum et manduco et bibo et erogo*. |
| *Mos iugiter*, AAS 83 (1991) 443-446 | new passage on the registered AAS 83 PDF (re-fetched, hash-identical) | Pp. 443 and 446 read on page images, 444-445 in the text layer: art. 2 §§ 1-2, art. 7 a). |
| Third review (2026-11-30) | 2002 PDF pp. 114-117 and 312-314; Feltoe PDF pp. 186-187; Open Court 1903 PDF pp. 229-231 | Christmastide weekday structure (Monday and Thursday carry *Suscipe*) and the three Nativity preface rubrics read in the 2002 text layer; Feltoe December VI preface read on page images (new passage on the tracked PDF); Anselm I.7 read on page images (new edition, remote artifact and passage; IA SHA-1 matched). |
| Dicastery for the Clergy decree, 13 April 2025 | new work, edition, restricted artifact and passage | Italian PDF fetched from vatican.va, hashed and read whole: preamble, arts. 1-6, approval clause. |

## Authority classification used in the body

- Sacred Scripture: quoted as the word of God, Douay-Rheims with Vulgate Latin
  where a word is discussed.
- Liturgy: the Missal and Breviary as the Church's prayer, in the editions
  named; prayers quoted in Latin with published English only.
- Fathers: witnesses to faith and preaching; their images (merchant, mousetrap)
  are presented as images; Nazianzen's question is a theologian's question.
- Council of Trent, Session VI ch. 7: conciliar teaching that Christ merited
  justification and made satisfaction to the Father, received in CCC 615.
- St. Thomas: a Doctor writing three centuries before Trent, whose account the
  Council's teaching can be read with and which is weighed beneath it; II-II q. 100
  a. 1 ad 3 kept to the human side (merit).
- CCC: authoritative teaching in catechetical form.
- CIC: universal law of the Latin Church (can. 1); Book VI as revised in 2021;
  Latin authoritative; stated as of 30 November 2026; CCEO named only.
- *Mos iugiter* (1991) and the 2025 Dicastery for the Clergy decree:
  complementary norms on Mass offerings, Latin and Italian controlling, with
  the article's own English of the phrases quoted.
- Editorial proposals, labeled in place: the title's reading; the double
  hearing of the pearl parable in reverse (Matt 13:45-46); the pairing of the
  Lent II Gospel and Secret as one commerce; the comparison of Thomas's first
  reason against simony (his warrant is Prov 3:15) with the Dedication
  Gradual.

## Negative results

### Source of the title phrase

First pass (web discovery only; no page text routed through a model):
"great and terrible commerce"; "terrible commerce" with Christ/Eucharist;
"terrible commerce of the saints"; Latin "tremendum commercium",
"terribile commercium", "horrendum commercium"; French "grand et terrible
commerce" with Bossuet, Bérulle, Olier; "great and terrible" with
"admirabile commercium"; Internet Archive advanced search for "terrible
commerce" (metadata, 0 results). The Google Books API was unavailable (quota
exhausted). The only near hit is a 2017 essay titled "Bold and Terrible
Commerce" quoting an unnamed monk; it is not a source for this title and is not
cited.

Second pass: "awful commerce" with Incarnation/Eucharist/redemption; "great and
terrible" with "exchange" and "admirable exchange"; "that great and terrible"
with "commerce". No source found. Repository search (other providers' trees
excluded) found only the catalog row and the promise. No registered corpus
search was bound, so no originality claim is made: the body no longer
discusses the title, and the appendix states the negative result bounded by
the surfaces searched.

### Other bounded negatives

- NPNF 2nd series vol. 12 does not translate Leo's Sermons 53 and 57; the
  article renders the two Latin sentences itself.
- The PL 54 printing at col. 317 misprints the name of Judas ("Julae"); the
  article prints *[Judae]* and records the misprint in the note.
- The Vatican English of can. 947 reads "tracking" where the Latin has
  *negotiationis*; the English page was not registered and is not quoted; the
  article renders the Latin itself.
- The 1962 Missal was searched by its text layer for *commerci-*; five prayers
  were found and each was read on the page image. A text-layer search can miss
  occurrences, so the body says "at least".

## Substitutions

- Latin of Missal prayers from Mame 1922 (public domain) rather than the 1962
  typical edition, per the 1962 facsimile rights records.
- Can. 1380 is quoted in Latin with the article's own English; the Holy See's
  English is a restricted artifact, read as a control only.
- Gregory the Great's "the kingdom of heaven is worth as much as you possess"
  is given through St. Thomas's quotation, not from a Gregory witness.

## Unresolved leads (not used)

- Chrysostom, On the Priesthood III.4: no tracked text.
- Origen on the ransom: reported only through the NPNF2-05 translators' note.
- The 1983 wording of can. 1380 before the 2021 revision: no registered
  witness; not stated.
- Rupert of Deutz and Durandus on *O admirabile commercium*: OCR hits only.
- CCC 517 and 613-614: not fetched.

## Weaknesses

- NPNF texts are CCEL transcriptions, not page-checked.
- The pearl-parable meditation and the reading of the title are editorial.
- The Breviary claims are tied to the 1888/1908 books; whether the 1962
  Breviary keeps identical arrangements was not checked.
- The present Liturgy of the Hours is cited only through CCC 526 and its note.
  The ICEL antiphon itself was not consulted; the CCC 526 English antiphon was
  removed on the reviewer's identification (CR2-001) and the policy's §3.4,
  without needing that comparison.
- The 2002 Missal prayers were read in the PDF text layer, not on page images.
- Preface III of the Nativity is cited by its 2002 heading and opening words
  (Per quem hodie ...) only, as an identifying citation like Ordo Missae no.
  24 (policy §8.2: no further 2002 Latin or apparatus reproduced); its other
  quoted Latin is Feltoe's.
- The 2025 decree was read in Italian only; no Holy See English was located.
- Anselm is read in Vose's English only (Open Court 1903; the volume's Introduction, p. iii,
  names Vose as translator of Cur Deus Homo, Deane of the other works); the
  quoted words are Boso's, in chapter VII; the Latin of Cur Deus homo was not
  consulted.
- "Thy money be with thee unto perdition" (Acts 8:20) is the article's own
  literal rendering of the Vulgate; the same words occur in NPNF2-13, which is
  not cited for them.
- The Waterworth English of Trent is read in OCR, not on the page image.
