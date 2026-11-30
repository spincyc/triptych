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
| Douay-Rheims; Clementine Vulgate | verse-text artifacts | Each quoted verse read in the TSV. |
| CCC 460; 2118-2122 | two new restricted artifact records | Holy See pages fetched, hashed and read; bytes not retained. |
| CIC Latin Book IV and Book VI; English Book VI | existing restricted artifacts | Re-fetched 2026-11-30; SHA-256 identical to the registered values; cann. 848, 945-947, 1380 read. |

## Authority classification used in the body

- Sacred Scripture: quoted as the word of God, Douay-Rheims with Vulgate Latin
  where a word is discussed.
- Liturgy: the Missal and Breviary as the Church's prayer, in the editions
  named; prayers quoted in Latin with published English only.
- Fathers: witnesses to faith and preaching; their images (merchant, mousetrap)
  are presented as images; Nazianzen's question is a theologian's question.
- St. Thomas: theological ordering, explicitly not a definition of faith.
- CCC: authoritative teaching in catechetical form.
- CIC: current law; Latin authoritative.
- Editorial proposals, labeled in place: the title's reading; the double
  hearing of the pearl parable (Matt 13:45-46); the pairing of the Lent II
  Gospel and Secret as one commerce; the link between Thomas's first reason
  against simony and the Dedication Gradual.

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
excluded) found only the catalog row and the promise. Disposition: the title is
presented as the article's own, with its scriptural basis.

### Other bounded negatives

- NPNF 2nd series vol. 12 does not translate Leo's Sermons 53 and 57; the
  article renders the two Latin sentences itself.
- The PL 54 printing at col. 317 shows the name of Judas damaged ("Julae");
  the article quotes around it.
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

- Gregory of Nyssa, Catechetical Oration 24 (fishhook): no tracked text.
- Chrysostom, On the Priesthood III.4: no tracked text.
- Rupert of Deutz and Durandus on *O admirabile commercium*: OCR hits only.
- CCC 517, 613-617 on redemption: not fetched.

## Weaknesses

- NPNF texts are CCEL transcriptions, not page-checked.
- The pearl-parable meditation and the reading of the title are editorial.
- The Breviary claims are tied to the 1888/1908 books; whether the 1962
  Breviary keeps identical arrangements was not checked.
