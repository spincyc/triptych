# Research scope: the Holy Family (1962)

Research record of the leaf, first made on 16 December 2026 (proper-study run `cc7705b5ed2c972f`) and checked,
corrected and extended on 23 December 2026 in the research stage (iteration 0) of run `a6bf0c92ed8c49e4`. It was
checked again against its witnesses, corrected and extended on 30 December 2026 in the research stage (iteration
0) of run `a189111654698929`. Section 16 says what the second stage read and changed, and section 17 what the
third did. The source-registration stage of the same run, also on 30 December 2026, is section 18. An
independent review then sent the research back, and the second round of the research stage (iteration 1), on the
same day, is section 19; the second round of source registration, which followed it, is section 20. A second
independent review sent the research back once more, and the third round of the research stage (iteration 2), on
the same day, is section 21; the third round of source registration, which followed it, is section 22. A third
review sent the research back for two false statements that a writer is silent, and the fourth round of the
research stage (iteration 3), on the same day, is section 23; the fourth round of source registration, which
followed it, is section 24. A fourth review sent it back for what it said of Cyril and Basil on Lk 2:52 and of
its own search, and the fifth round of the research stage (iteration 4), on the same day, is section 25; the
fifth round of source registration, which followed it, is section 26. A new run, `3ce678a2dc28bca0`, took up this
record on the same day; its research stage (iteration 0) added what the Church teaches on the points where the
authors differ, and is section 27; its source-registration stage (iteration 0), on 30 and 31 December, is
section 28.
Sections 13 and 15 record the first registration as it was. This record says what was searched, what was read,
what each witness contributes to which element, where the witnesses disagree, what was looked for and not found,
and how far the evidence reaches. The appointed text is in propers/verified.md; the celebration context is in
research/context.md. The readings built on this record are in research/interpretations.md.

In this record "read" means read in the bytes named in research/source-bindings.toml; "read on
a page image" is said where it was. A witness quoted in Latin or Greek is quoted from the
registered witness named, never from a secondary citation of it. English translations of
Fathers are the named translator's. Migne's ligatures *æ* and *œ* are written *ae* and *oe*.

Witness roles in the matrix (section 4): **D** direct exegesis of the appointed words; **J** an author
who himself joins two of this Mass's texts; **L** a commentator on a Mass that shares an element with
this one, or on this Mass itself (section 6); **C** context only. A witness whose standing is censured
in `src/sources/inventories/author-standing-v1.toml` (here: Origen, Didymus, Theodoret, Amalarius) appears only as **C**
and carries no reading.

## 1. Publication mode and identity

- Ordinary appointed-text mode. No reference-only target is authorized (research/context.md).
- Identity `liturgy/roman-rite/1962/propers/temporal/11-holy-family`, provider `claude`; the
  occurrence is Sunday 10 January 2027. The 1962 page (p. 39) itself says that the First
  Sunday after the Epiphany is not kept on its day and that the feast of the Holy Family holds
  its place "cum omnibus iuribus et privilegiis dominicae" (propers/verified.md, rubric). The
  Sunday's own Mass (*In excelso throno*) is said on the ferias of the week and is not
  commemorated (*Et non fit commemoratio dominicae*, after each oration).
- research/context.md was checked against the evidence of this record. Its inventory, element
  order, references, conditional chants, Gloria, Credo and Preface agree with the 400-dpi
  reading of PDF pp. 120-121 in propers/verified.md. Its statement that Lasance's Epistle (p. 196)
  closes *per Jesum Christum* and "through Jesus Christ our Lord" was confirmed on the page images.
  Its entry of 30 December is right that the shared ledgers now have rows for the five chants
  (section 2). It asks for an exact source for the institution of the feast; section 6.2 gives four.
  It leaves neither the Gloria (section 14.4) nor the *Asperges* open: the Missal
  assigns the sprinkling to Sunday (*Die dominico*, printed p. [231]), outside this
  formulary.

## 2. Text control, rights and English

- **Latin.** The 1962 typical edition (CMAA facsimile, matched hash) controls every word; it was read
  in 400-dpi crops (propers/verified.md). The 1922 Mame was collated word for word on the page images
  and carries every element, the two conditional chants included, in the same words; it differs only in
  spelling, pointing, cue length and pre-1955 commemorations. The 1862 Pustet does not carry the
  formulary. Under `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`, every
  element's Latin is therefore publishable on the Mame. The three orations and the five chants have
  collated rows in `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml`, checked on 30
  December 2026: publication permitted, on a public-domain basis, for every surface. The chants' rows,
  dated 23 December, take the Mame (PDF pp. 614-616) as antecedent and
  `passage.catholic-church.missale-romanum.vatican-typica-1962.sung-propers-sundays-and-feasts-of-the-lord`
  as the 1962 control. The Epistle, the Gospel and the two conditional chants have no row; the
  collation in propers/verified.md is their evidence.
- **English of the chants and orations.** Lasance 1945, printed pp. 178-182, read on 240-dpi page images. The scan is
  of a printing of about 1955-56 of the 1945 revision, by its artifact record (propers/verified.md); "Lasance 1945" in
  this record names the revision. The 1945 edition is public domain in the United States by non-renewal
  (`src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`), the excluded ranges being the lettered appendix
  pp. 1298a-n and insert pp. 1302a-d; pp. 178-182 and 196-197 are ordinary numbered pages outside them. The three
  orations have public-domain overlay rows in `src/sources/inventories/roman-1962-proper-translations-v1.toml`, from
  the 1945 scan. The five chants now have rows there too, from the 1946 printing of the same revised edition (printed
  pp. 178-179 and 181), read on its page images on 23 December 2026. The artifact record's own `rights_status =
  "unresolved"` is a scan-level status; the edition-level holding and the overlay rows are what govern the text.
- **English of the Epistle.** Lasance does not print it with this Mass; its p. 196 Epistle closes
  *per Jesum Christum* / "through Jesus Christ our Lord", not this Mass's *per ipsum*. The
  Douay-Rheims (Challoner) Col 3:12-17, which closes "by him", is the route. Its opening
  carries the Vulgate's "therefore" (*ergo*), which the Missal omits.
- **Other discrepancies in Lasance**, disclosed in propers/verified.md: the Introit verse is cited
  "Ps. 82" (misprint); the Offertory says "to the temple" for *in Ierusalem*.
- **Quotations of Fathers.** Every patristic and medieval passage that this record or
  research/interpretations.md quotes is in research/source-bindings.toml. Public-domain
  editions (Migne, CSEL 1902, Marietti 1929 as registered, Oxford 1888, NPNF) and the
  library's own registered translations are used. The CCEL web text of Chrysostom on Colossians
  is the 1889 NPNF translation; its web-edition rights are for the source-registration stage
  to confirm before any long quotation (confirmed in section 13.4).

## 3. Search method

`tools/commentary-work-index discover --passage <p>`, uncapped, was run on 16 December 2026 and
again on 23 and 30 December 2026 for each appointed passage said on this date. The run of 23 December listed
16 leads for Luke 2:42-52, 16 for Luke 2:22, 11 for Colossians 3:12-17, 11 for Isaiah 45:15, 7 for Proverbs
23:24-25, 13 for Psalm 26:4, 12 for Psalm 83:2-3 and 12 for Psalm 83:5, with the held fragments that no lead
joins; Luke 2:51 lies within the first. The run of 30 December (`--numbering vulgate --max-results 0`, every
one at exit 0) listed, as leads / held fragments / held fragments that no one has reviewed: Luke 2:42-52,
16/74/2; Luke 2:22, 16/42/2; Luke 2:51, 16/28/2; Isaiah 45:15, 11/32/3; Proverbs 23:24-25, 7/14/0;
Colossians 3:12-17, 11/40/4; Psalm 26:4, 13/66/2; Psalm 83:2-3, 12/70/1; Psalm 83:5, 12/63/1. The numbers of
leads are those of 23 December; the fragments are what grew. The three psalm passages were searched again in
the second round, after source registration had added passages (every one at exit 0): Psalm 26:4, 13 leads
and 69 fragments; Psalm 83:2-3, 12 and 75; Psalm 83:5, 12 and 68. An entry that the tool calls "none
registered" means only that its joins found none, so the collected volumes were searched as well. Every held
fragment that overlaps an appointed verse was then listed from the library's Scripture edges and read or
triaged (3.1). `tools/commentary-work-index formulary --calendar roman-1962 --mass holy-family` compared 40
loci and listed none, on 30 December as before, so liturgical commentators were searched directly in the
held texts. That search had missed one: Schuster's third volume comments on this very Mass (section 6.1).
The conditional Tract and paschal Alleluia are not said on this date and were not swept.

### 3.1 Holdings and what was done with them

| Passage | Read | Not read, with the reason |
| --- | --- | --- |
| Lk 2:42-52 (Gospel) | Ambrose, *Exp. Luc.* II.63-66 (CSEL); Augustine, *Sermo* 51.16-21 and 30 (PL 38, OCR and page images; MacMullen's English), and *De consensu* II.14-17; Bede, *Hom.* I.12 *In dominica prima post Epiphaniam* (PL 94:63-68, OCR and page images) and *In Luc.* I (PL 92:348D-350D, page images); Cyril of Alexandria, *Comm. in Luc.* (PG 72:505-508, Greek; Payne Smith's English sermon 5 opening); Athanasius, *Or. c. Arianos* III.51-53 (NPNF English); John of Damascus, *De fide* III.22 (NPNF English); Chrysostom, *Hom. in Matt.* 3 (Greek), which cites Lk 2:48; Bernard, *Super Missus est* I.7-8 and II.10 (PL 183; Luddy's English I.7 and II.10); Aquinas, *ST* III q.12 a.2 (Latin corpus, s.c., ad 1-2; English s.c. and ad 1); Bellarmine, Ps 88 expl. 26, which cites Lk 2:49; Cornelius a Lapide on Lk 2:42, 43, 46, 48-52; Origen, *Hom. in Luc.* 18-20 (Jerome's Latin, PL 26), as context only; the *Catena aurea* in Luke as lead map (3.2). Added on 30 December: Augustine, *De nuptiis et concupiscentia* I.12 (NPNF English); Ambrose, *De fide* V.14.172-173 (NPNF English); Gregory of Nazianzus, *Or.* 43.38 (NPNF English); Jerome, *Adv. Helvidium* 4 (NPNF English); Bernard, *In Circumcisione* III.7 and *In Cantica* XIX.7 (PL 183, OCR and page images; Mount Melleray English); Aquinas, *ST* III q.7 a.12 ad 3, q.12 a.2 obj. 3 and ad 3, and q.12 a.3 ad 1 and ad 3 (Latin); Schuster, *The Sacramentary* III, pp. 330-336 (page images). Bede's *In Luc.* on these verses was also compared with the library's AI-assisted English (section 18.2). Added in the third round: Ambrose, *De incarnationis dominicae sacramento* 7.62-78 (Migne's text and page images; 71-76 are registered, section 22), *De fide* V.18 (NPNF English and Migne's Latin), *Exp. Luc.* X.32 and *Ep.* 81.11 (Migne's page image), which cites the verse in passing; Jerome, *In Is.* III on 7:15 and *In Ier.* VI.22 on 31:22; Augustine, *De peccatorum meritis* II.48 (NPNF English); Gregory of Nyssa, *C. Eunomium* VI.4 (NPNF English); Gregory of Nazianzus, *Ep.* 101 (NPNF English); Aquinas, *ST* III q.9 a.1 s.c. and a.4, and q.15 a.3 (Latin); Gregory the Great, *In Hiez.* I.2.3 (PL 76 text), on 2:46; Cornelius on Isa 7:15; and the two registered passages of the *Catena aurea*. Added in the fourth round, from a word search of the whole library (section 23): Chrysostom, *Hom. in Io.* 21 (Greek and NPNF English); Augustine, *In Io. tract.* 82.4 and *De Genesi ad litteram* X.18; Ambrose, *Exp. Luc.* VIII.73-75, *In Ps.* 61.1-5 and 36.7-11, *De fide* II.10.88; Gregory the Great, *Hom. in Ev.* 25.6; Leo the Great, *Ep.* 16.3 and 120.3; Jerome, *In Tit.* 2:9, *Ep.* 117.2 and *In Eccl.* 2 and 4; Gregory of Nyssa, *Ep.* 17 and *In Cant.* 3; Basil, *Hom. in Ps.* 44.4-5; Cyril, *In Io.* on 1:14; Bernard, *Dominica I post octavam Epiphaniae* II.5 and *In tempore Resurrectionis* III.4-5 (PL 183); Alphonsus, *Incarnation*, Meditations VI-VIII for the Octave of the Epiphany (OCR); Augustine, *De consensu* II.18-24, whole; Cornelius on 2:44, 45 and 47; and, as context only, Aelred, *De Iesu puero duodenni*, Amalarius, *De eccl. officiis* I.12, and Origen, *Hom. in Lev.* 12.2 and 12.4 and the fragments on Luke, units 325 and 329. Added in the fifth round, on 2:40 and 2:52, from a search of every text file in the library (section 25): Cyril, five extracts in an editor's notes (NPNF II.14); Basil, *Ep.* 236.1-2 (NPNF English); John of Damascus, *De fide* IV.18, and Gregory of Nazianzus, *Or.* 29.18 (NPNF English); Bernard, *In Cantica* LVI.1, Bonaventure on Jn 3:30 and Bede on 2:40 (OCR); and, as context, the places listed in 25.3, Theodoret and Origen among them. Added in run `3ce678a2dc28bca0`: the acts of the Church on Christ's human knowledge, on Joseph, on Mary and on the obedience at Nazareth (8.1-8.3 and 8.6); and, on Mk 13:32, Gregory the Great, *Ep.* X.39, Athanasius, *Or. c. Arianos* III.43 and 45-46, and Gregory of Nazianzus, *Or.* 30.15-16 (NPNF English) | The other places that cite the verses in passing were opened at the words in the search only; they are in sections 23.2 and 25.3. Augustine, *Quaestiones evangeliorum* (both books in Latin): searched by word for these verses, with no hit. Albert, Bonaventure, Lyra, Denis and the *Glossa*: no commentary of theirs on Luke is held. Hugh of Saint-Cher on Luke: no passage held. Theophylact on Luke and Basil, *Const. monast.* 4, cited by Cornelius on 2:51-52: held only as extracts in the *Catena* and in Cornelius; leads. |
| Lk 2:22 (Offertory) | Ambrose, *Exp. Luc.* II.55-57 (CSEL); Cyril, *Comm. in Luc.* on 2:21-24 (PG 72, Greek); Aquinas, *ST* III q.37 a.3 corpus and ad 2; Cornelius on Lk 2:22. Added on 30 December: Bede, *In Luc.* I on 2:22 (PL 92:341, OCR and page image); Cyril's sermon 3, its close (Payne Smith's English); Schuster III, p. 335 | Read in the fourth round, and nothing rests on them. On the purification, the days or the birds only: Aquinas, *ST* III q.37 a.4 corpus and ad 2, where the Mother gives an example of humility and obedience; Ambrose, *De Abraham* II.53 and *Hexameron* V.62; Eusebius, *Ad Stephanum* 16; the two scholia of Codex Zacynthius; Bede on Lk 2:21. On the Child too, and in support of Cyril and Bede: Hippolytus's fragment, in which he comes under the law without needing its rites, to redeem those under it; Augustine, *Quaest. in Hept.* III.40 and *In Gal.* 30, on the lawful offering made for him. Origen, *Hom. in Luc.* 14: context only. The *Catena* on 2:22-25, read in part (3.2). |
| Lk 2:51 (Communion) | As for the Gospel; also Alphonsus Liguori, *The Incarnation, Birth and Infancy of Jesus Christ* (Grimm, 1886), p. 266, and since the fourth round pp. 279-285 | As for the Gospel. |
| Col 3:12-17 (Epistle) | Chrysostom, *Hom. in Col.* 8 (3:12-15) and 9 (3:16-17), NPNF English; Aquinas, *Super Col.* 3 lect. 3 (Marietti 1929 Latin); Ambrosiaster on Col 3:8-17 (PL 17 text); Cornelius a Lapide on Col 3:12, 14-17 | Schuster III, p. 332, was added on 30 December. Theodoret on 3:11-18 (PG 82, Greek, with the library's English): read in the fourth round; censured, so context only. He likens love to tie-beams (3:14) and calls peace the umpire (3:15). The Greek of Chrysostom's two homilies is held (PG 62) and was searched by word (23.3). Theophylact on Colossians: only in the remote scan of PG 124; not read. Lombard, Lyra, Denis: no commentary of theirs on Colossians is held. |
| Isa 45:15 (Alleluia) | Jerome, *In Is.* XIII on 45:14-17 (PL 24:461C-465C); Cyril of Alexandria, *In Is.* IV.2 on 45:14-15 (PG 70); Cornelius a Lapide on Isa 45:15. Added on 30 December: Hilary, *De Trinitate* IV.38-41 and V.38 (NPNF English); Aquinas, *Super Isaiam* 45 (Latin); Schuster III, p. 333 | Added in the third round, as context: Eusebius, *In Is.* 45.3 on 45:12-16 (PG 24, Greek, with the library's English), and Ambrosiaster on Rom 2:22, which cites the verse; and, as a witness, Ambrose, *De fide* I.3.20-27 (NPNF English). Read in the fourth round, in support at most: Eusebius, *Eclogae* IV.22, of Christ, in the words of those who have come to know him, against Jews, Ebionites, Artemon and Paul of Samosata; John Cassian, *De incarnatione* IV.11-13 (NPNF English), the confession of Jews and Gentiles who believe; Aquinas, *ST* III q.36 a.1, whose sed contra takes *tu es Deus absconditus* for the hiding of Christ's birth. Hesychius on Isaiah: a heading of a few words. Seen in the search only, at the words, and not used, because they cite the verse for the Son's Godhead or in passing: Cyril of Jerusalem, *Cat.* 11; Hippolytus; Tertullian, *Adv. Praxean* 13; Cyprian; Lactantius; Gregory of Nazianzus; Aquinas on Colossians 2 and on John; John of the Cross, *Cántico* 1, of God hidden from the soul; Guéranger. Theodoret, Albert, Lyra, Denis: no commentary of theirs on Isaiah is held. |
| Prov 23:24-25 (Introit) | Bede, *In Prov.* II on 23:25 (PL 91:1007, read on the page image, PDF p. 508); Cornelius a Lapide, *In Prov.* 23:24-25 (lapide.org Latin) | Bede's comment is now also a verified passage of the library, cut from the Wikisource text of PL 91; its words agree with the page. Schuster III, pp. 331-332, was added on 30 December. Hugh's volume on Proverbs is held as a scan with no passage at 23:24-25; Lyra's second volume is a remote scan of 113 MB with no text, not fetched; the held volumes of Denis stop before Proverbs; the *Glossa*: none registered. Rabanus borrows the verse's words of the wise son (*In Eccli.*) and does not expound it; the longer, spurious letter of Ignatius to the Philadelphians cites 23:24 to fathers. Origen's fragments on Proverbs (unit 223, read in the fourth round) have nothing on 23:24-25. |
| Ps 83:2-3 (Introit verse) | Augustine, *En. in Ps.* 83.5-6 (Latin, Migne text; Oxford 1888 English 83.5-6); Bellarmine, Ps 83 explanations 1-2 and 3 (O'Sullivan's English; explanation 1 also in the Vivès Latin); the *Expositiones* printed under Athanasius's name (PG 27, Ps 83); Cassiodorus on Ps 83:2-3 (monumenta.ch text; section 18.1). Added on 30 December: Bernard, *In Dedicatione* I.6-7 and IV.4 (PL 183, OCR and page images; Mount Melleray English); Theodoret on Ps 83 (PG 80, Greek), as context; Bede on 2 Peter 1:4, which cites 83:3. Added in the second round: Athanasius, *Ad Marcellinum* 16 and 22 (PG 27, Greek, with the library's English), on Psalm 83 as a whole. Added in the fourth round: Jerome, *In Is.* XV on 54:1-3 and *In Zach.* III on 14:16, which join 83:2-3 and 83:5 with Ps 26:4; Bellarmine on the title of Ps 83 (Vivès Latin); Eusebius on Ps 83:1-7 (PG 23, Greek, with the library's English), in support | Read, and nothing rests on it: Hugh of Saint-Cher on Ps 83 (restricted web text; section 18.3), who gives both the religious life and heaven. Origen's *Selecta* (censured), units 1061 and 1541, read in the fourth round: context only. Hesychius: a gloss of one line on 83:5. Lombard: no page on this psalm held. Gregory of Nyssa, *De hom. opif.* 22, cites the psalm only; it was opened at the words and is not bound. |
| Ps 26:4 (Gradual) | Augustine, *En. in Ps.* 26, the first exposition whole and II.1-17 (Latin, Migne text; anonymous Oxford English: I.1-4 in the 1888 reprint, II.6-13 in the volume of 1847), used at I.4 and II.6-13; *En.* 41.9 and 42.4, on the tent and the house (Latin; Oxford English of both, section 20.2); and *In Io. tract.* 3; Ambrose, *De interpellatione Iob et David* 4.9 and *De Iacob* 1.30 (CSEL); Bede, *Hom.* I.12, which cites the verse; Bellarmine, Ps 26 explanation 4; the *Expositiones* under Athanasius's name (PG 27, Ps 26); Cassiodorus on Ps 26:4 (section 18.1). Added on 30 December: Aquinas, *Super Ps.* 26 n. 3 (restricted web text, fetched and matched); Bernard, *In Dedicatione* I.7; Theodoret on Ps 26 (PG 80, Greek), as context. Added in the second round: Hilary, *Tract. in Ps.* 121.2-4 (CSEL 22 Latin, with the library's English), which cites the verse; Aquinas, *Super Ps.* 29 n. 1, on tent and house; Bernard, *In Dedicatione* II.4 (PL 183:523, page image); Athanasius, *Ad Marcellinum* 17 | Read, and nothing rests on it: Hugh of Saint-Cher on Ps 26 (restricted web text; section 18.3). Read in the fourth round: Jerome, *In Is.* XV on 54:1-3, *In Zach.* III on 14:16 and *In Is.* I on 2:2, as witnesses (section 4); Eusebius on Ps 26, in support; Didymus on Ps 26 and Origen's *Selecta*, units 1277 and 1279, both censured and so context only. Lombard: no page on this psalm held. Other places cite the verse in passing and were seen in the search only: Augustine, *Ep.* 130 and *En.* 38, 41.5, 67, 85 and 110, and Cyril on Zechariah; others are in section 23.2. Read for the psalms' titles, and nothing rests on them: Hilary, *Instructio* 13, takes the title *pro torcularibus* of Pss 8, 80 and 83 by the symbolism of their numbers; Gregory of Nyssa, *In inscriptiones Psalmorum* II.5, takes "for the winepresses" of the soul's conscience. Neither expounds Ps 26:4 or Ps 83:2-5 there; the rest of both works was searched by word only. The other sections that the passage index gives to the whole Psalter are in section 23.4 |
| Ps 83:5 (Gradual verse) | Augustine, *En. in Ps.* 83.8 (Latin; Oxford English 83.8); Bellarmine, Ps 83 explanation 4 (the Vivès Latin's 5) and Ps 26 explanation 4; the *Expositiones* and Cassiodorus on Ps 83; since 30 December Aquinas, *Super Ps.* 26 n. 3, Bernard, *In Dedicatione* I.6 and IV.4, and Theodoret; since the second round Augustine, *En.* 26 II.7 and 42.4, which cite it, and Athanasius, *Ad Marcellinum* 22, on the psalm; since the fourth round Jerome, *In Is.* XV and *In Zach.* III | As for Ps 83:2-3. |

### 3.2 The *Catena aurea* on Luke 2:41-52 as a lead map

The Oxford English *Catena* (registered OCR) was read through Lk 2:41-52 as a map only. The library now holds
2:42-50 and 2:51-52 as two passages from another text of the same printing (bindings 196 and 197), and both
were read whole on 30 December. Their records say that the wording was corrected against other copies and in
places against the page, but that the whole was not compared with the scan. The *Catena* names Cyril,
Ambrose, Bede, Origen, the Gloss, the "Greek Expositor", Chrysostom (*Hom. in Io.* 20), Epiphanius, Gregory
of Nyssa, Basil, Theophylact and, on 2:52, Amphilochius. On 2:40, in a third passage (binding 301), it names
Athanasius, Cyril, Theophylact and Bede. Of these, Cyril, Ambrose, Bede, Origen, Chrysostom
and Gregory of Nyssa were then read at their own loci.

- **Chrysostom.** An earlier round wrote here that *Hom. in Io.* 20 and 21 had been searched for the words of
  Lk 2:51 and gave nothing. That was false. Homily 21, on Jn 2:4, cites Lk 2:51 and builds a rule on it
  (section 4; reading 1). The *Catena*'s extract under his name on Lk 2:47, which it refers to Homily 20, is
  the sentence of Homily 21 on the boy of twelve "hearing the doctors". Homily 20 has none of the words
  searched (*Luke*, *subject*, *temple*, *twelve*).
- **Gregory of Nyssa.** The *Catena*'s extract on 2:52 is from *In Canticum*, homily 3 (PG 44): "the child
  Jesus, born to us", ὁ ἐν τοῖς δεξαμένοις αὐτὸν διαφόρως προκόπτων, advances differently in those who receive
  him, πρὸς τὸ μέτρον τοῦ ἐν ᾧ γίνεται. He speaks there of Christ in the soul. What he says of Christ's own
  advance was read at *C. Eunomium* VI.4 and *Ep.* 17 (8.1).
- **Cyril.** The extract on 2:52 has the margin *l. x. c. 7*, the place that Cornelius cites as *Thesaurus* X.7:
  "not as if that nature which was perfect from the beginning received increase, but that by degrees it was
  manifested". Payne Smith traces the like words in Mai's extracts to the *Thesaurus* too, and to Cyril on Jn
  1:14 (binding 295). The *Thesaurus* itself is not held, but A. B. Bruce prints an extract of its 28th assertion
  in Greek (binding 320), and it says the same: κατὰ βραχὺ πρὸς αὔξην ἰόντος τοῦ σώματος, ἀπεκάλυπτεν ἑαυτὸν, as the
  body grew little by little he revealed himself; he is said to advance because he was ever wiser in the eyes of
  those who saw him, so that it was their admiration that advanced. Bruce's English has "concealed" for ἀπεκάλυπτεν,
  "revealed", and may not be quoted.
- **Not found at their own loci:** the extracts of Basil, Epiphanius, Amphilochius, Theophylact and the unnamed
  Greeks. They support nothing here (section 10). Three bear on this Mass's difficulties, and are reported only
  as what the *Catena* prints. Theophylact on 2:52: "Not that He became wise by making progress, but that by
  degrees He revealed His wisdom". An unnamed Greek on 2:49: "the Lord reproves Mary seeking Him among His
  relations". An unnamed Greek on 2:51 names "the love of God, honour to parents, but the preferring God also to
  our parents", and draws them from the two verses together: blamed by his parents, he counts all else of less
  moment than what belongs to God; "again, He gives His obedience also to His parents".
- **On 2:22-25** (binding 252, read in part) the *Catena* prints under Athanasius's name that he is presented
  for our sakes, "that we also might learn to present ourselves". Aquinas says the same in *ST* III q.37 a.3 ad
  2, *ut discamus Deo praesentare nosipsos*. His Latin names no one there; the English Dominicans add
  "(Athanasius, on Luke 2:23)". The words were not found in a work of Athanasius, and the study credits Aquinas.

## 4. Passage-by-passage reception matrix

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| Introit: Prov 23:25 | Bede, *In Prov.* II, PL 91:1007 | D | Passes from 23:21 to 23:25 and reads it of the regenerate son: *Gaudeat Deus Pater de tua justitia; gaudeat et Ecclesia mater; sed et sacerdos, qui te per gratiam baptismi regeneravit, quique te erudivit a parvulo, de tuis bonis gratuletur operibus.* |
| Introit: Prov 23:24-25 | Cornelius a Lapide, *In Prov.* 23:24-25 | D | Literal sense first: a father rejoices *si videat filium justitiam colere*; 23:25 is the conclusion turned to the son, *ita sapienter et probe vive, ut parentes hoc gaudio ingenti afficias*; then cites Bede *mystice*. His citation of Bede differs slightly from the PL 91 page (*Ecclesia mater tua*; *qui te erudivit*); the page is quoted above. |
| | Schuster, *Sacramentary* III, pp. 331-332 | L | On this Introit in this Mass: "This joy and exultation are caused by the sublime glory and dignity to which Mary and Joseph were raised", to whom it was granted "even to exercise parental authority and *patria potestas* over him". He is the one witness read who applies the verse to Mary and Joseph. |
| Introit verse: Ps 83:2-3a | Augustine, *En. in Ps.* 83.5-6 | D | His psalter reads *Quam dilectissima*. The singer is *in torcularibus*: *Erat in tabernaculis quibusdam, id est, in torcularibus; sed desiderabat alia tabernacula, ubi nulla pressura est*. On *deficit*: *Defecit uva pressa; sed quo defecit? In vinum ... Hic desideratur, ibi capitur.* |
| | Bellarmine, Ps 83 expl. 1-2 | D | The tabernacles are plural, so not the one tabernacle of Jerusalem but the "many mansions in my Father's house"; the soul "longeth and fainteth" in exile. |
| | Bellarmine, Ps 83 expl. 3 | C | On 83:4 (not appointed): the altar as the pilgrim's nest, "so calculated to give us an idea of the tabernacle above". |
| | *Expositiones in Psalmos*, printed under Athanasius's name (PG 27) | D | The tabernacles of 83:2 are the local churches: Σκηνώματά φησι τὰς κατὰ τόπον ἱδρυνθείσας ἁγίας ἐκκλησίας τοῦ Θεοῦ. The attribution is not asserted here. |
| | Athanasius, *Ad Marcellinum* 22 (PG 27) | D | On when to say the psalm: Καὶ ἐὰν, βλέπων τὸν οἶκον τοῦ Θεοῦ καὶ τὰ αἰώνια αὐτοῦ σκηνώματα, τὸν πόθον ἔχῃς εἰς αὐτά, as the Apostle had, λέγε καὶ σὺ τὸν πγ΄ ψαλμόν: whoever longs for God's house and his eternal tabernacles is to say Psalm 83. Of the whole psalm, not of single verses. A letter of his own, distinct from the *Expositiones*, which read the tabernacles otherwise. In section 16 he gives Psalms 8 and 83 to those who sing in thanksgiving a song of the winepress. |
| | Cassiodorus on Ps 83:2-3 (83.6-7) | D | The singer, a son of Core pressed in the winepress of the Church, *ad futuram Ierusalem desiderat pervenire*. |
| | Bernard, *In Dedicatione* I.6-7 (PL 183:521) | J | Of the house not made with hands, built of angels and men: *Ad hanc domum si pervenire desideras, sic concupiscat et deficiat anima tua in atria Domini, sicut Propheta clamat: Unam petii a Domino*. He joins the Introit's Ps 83:3 to the Gradual's Ps 26:4, and just before (I.6) cites Ps 83:5 of the same house. |
| | Bernard, *In Dedicatione* IV.4 (PL 183:528) | J | Sets Ps 83:2-3 beside 83:5 as degrees: *In tabernaculis enim gemitus est poenitentiae, in atriis gustus laetitiae, in te satietas gloriae*, the last being the house. The editors warn (note 80) against his account of the "courts" as a waiting-place of the just after death; that part may not be used. |
| | Theodoret on Ps 83 (PG 80, Greek) | C | Said in Babylon out of longing for the return, but belonging more to us, whose many churches the plural foretells; the body shares the soul's joy in hope of the resurrection. On 83:4 (not appointed): we rear our own nestlings beside the altars, μετὰ τῶν ἡμετέρων σοι προσεδρεύοντες παίδων, attending on thee with our children. |
| | Jerome, *In Is.* XV on 54:1-3 (PL 24:536 in the printing of 1865, page image) | J | Of tent and house: *Qui in tabernaculo est*, has no firm dwelling but hastens to what lies ahead. He quotes Ps 83:2-3, then 83:5: *Finis enim tabernaculorum, aeternae domus possessio est, quae fundamenta non mutat*; and the holy man, hastening past the tents, has one wish, never to leave God's house: Ps 26:4. He joins the three psalm verses of this Mass. |
| | Jerome, *In Zach.* III on 14:16 (PL 25:1536-1537 in the printing of 1845, page images) | J | The same three places again. *Quamdiu in profectu sumus et in cursu atque certamine, habitamus in tabernaculis*, striving to pass from them *ad firmam et stabilem sedem ... id est, domum Dei*. |
| | Bellarmine on the title of Ps 83 (Vivès Latin) | D | Against those who read the psalm of a return to the earthly Jerusalem: *Nos cum Patribus existimamus tam ardens desiderium ... etiam ad litteram, ad coelestia tabernacula pertinere*. For the plural he names Theodoret. |
| | Eusebius on Ps 83:1-7 (PG 23) | C | The tents, courts and altars are the churches; those who dwell there always gain eternal life. On 83:4, parents are to offer their young to God. |
| | Bede on 2 Peter 1:4 | C | Cites 83:3 as an instance of *incorruptibilis concupiscentia*, a desire that does not corrupt. |
| Gradual: Ps 26:4a | Augustine, *En. in Ps.* 26 I.4 | D | In this life: *ut quamdiu in hac vita sum, nullae adversitates me excludant de numero eorum qui unitatem et veritatem dominicae fidei per orbem terrarum tenent.* The end of it is to see *facie ad faciem*. |
| | Augustine, *En. in Ps.* 26 II.6 | D | The second exposition opens the verse by saying what a house is: *domus enim ea dicitur ubi semper manebimus. In ista peregrinatione dicitur domus, sed proprie tabernaculum appellatur: tabernaculum peregrinantium, et quodammodo militantium, et adversus hostem pugnantium est*; *Ergo hic tabernaculum, ibi domus*. The tent is sometimes called house *per abusionem vicinitatis*, and the house tent: *proprie tamen illa domus, hoc tabernaculum*. |
| | Augustine, *En. in Ps.* 26 II.10-13 | D | On 26:5: the dwelling *per omnes dies vitae meae* is still to come (*Erit ergo mihi*); meanwhile he hides us in his tent, and *Qui tantum pignus dedit peregrinanti, deseret pervenientem?* The tent is *sancta Ecclesia* (II.12), *Ecclesia toto orbe diffusa* (II.13). |
| | Augustine, *En. in Ps.* 42.4 and 41.9 | C | The same distinction on other psalms. 42.4: *Tabernaculum peregrinantium est, domus cohabitantium*, and for the house he cites Ps 83:5. 41.9: *in tabernaculo invenitur via, per quam venitur ad domum*. |
| | Augustine, *En. in Ps.* 26 II.7-9 | D, J | The one petition is eternal life: the days are *non quasi finiendos, sed aeternos*; *dies vitae aeternae unus dies est sine occasu*; *Haec est illa una, quae debet amari, ut habitemus in domo Domini per omnes dies vitae nostrae*; there we contemplate *delectationem Domini*. He joins the Gradual's verse himself: *Quid autem acturi simus in illa domo, habes evidenter expressisse alium psalmum: Beati qui habitant in domo tua* (II.7). |
| | Bellarmine, Ps 26 expl. 4 | D, J | Rejects the reading "the house where the ark of the covenant lay"; prefers Augustine's heaven as "not only the true, but even the literal meaning", because David lived in his palace, not "in the house of the Lord"; calls the verse "a counterpart of one in Psalm 83, 'Blessed are they that dwell in thy house'", the Gradual's own verse; and denies a dwelling in this life: "while here on earth ... we do not dwell with, but rather walk with God; nor do we rest in his house, but in his tent." This agrees with Augustine's second exposition (II.6), against the first (I.4). He names Augustine for the heavenly house; he does not say in this abridged English that the words on the tent are his. |
| | Hilary, *Tract. in Ps.* 121.2-4 (CSEL 22) | D | On *In domum Domini ibimus*: the house is *illam liberam et caelestem Hierusalem*; and *hanc domum desiderabilem et dilectam a multis agnouimus. nam scriptura ait: unam petii a domino*. He takes the Gradual's house as the heavenly city. |
| | Augustine, *In Io. tract.* 3 | D | The one thing asked is not land, nor victory, nor riches, but to dwell and to gaze: *Noli ad praemium diligere Deum; ipse sit praemium tuum.* |
| | Ambrose, *De interpellatione* 4.9 | D | David wept *quoniam uersaretur in terris, cui caelestia tabernacula deberentur*; yet of the psalm's "delight of the Lord": *delectatio domini in ecclesia est. ecclesia est imago caelestium*. |
| | Ambrose, *De Iacob* 1.30 | D | The perfect man says it: *nihil itaque aliud quaerit perfectus ille nisi solum et praeclarum bonum*. |
| | Bede, *Hom.* I.12, PL 94:64 and 67 | J | Of the Boy in the temple and the psalm together: *Sequamur igitur iter humanae conversationis ejus ... si optamus habitare in domo ejus aeterna, in coelis omnibus diebus vitae nostrae, si juvat videre voluptatem Domini*; therefore *meminerimus praesentis Ecclesiae domum necessariis precum mundarum frequentare muneribus*. Again: *Si enim ... in futuri beatitudine saeculi habitare in domo Domini ... desideramus, oportet nimirum et in hoc saeculo, quod in futuro quaeramus, sollicite praemonstremus, frequentando videlicet Ecclesiae limina*. |
| | Cassiodorus on Ps 26:4 (26.11-12 and 26.26) | D | The house is a safe dwelling *non parvo tempore, sed omnibus diebus vitae suae*; the psalm teaches *ut inhabitare Christi Ecclesiam modis omnibus appetamus*. |
| | Aquinas, *Super Ps.* 26 n. 3 | D, J | The spiritual house is twofold, the Church militant and the Church triumphant, *quia haec domus via est ad illam et porta ejus*. One dwells here by faith, charity and the likeness of good works; and whoever dwells in this Church to the end will dwell in that one for ever, *beati qui habitant in domo tua*. He joins the Gradual's two verses. |
| | Jerome, *In Is.* I on 2:2 (PL 24, machine text) | D | The house for which the prophet sighs, *Unum petivi a Domino*, is the one of which Paul writes to Timothy, *quae est Ecclesia Dei viventis*. Here he takes the psalm's house as the Church. |
| | Eusebius on Ps 26 (PG 23) | C | The Lord's beauty is seen in the house of God, that is, in his Church; the tent of 26:5 is David's hiding in the deserts, when he had no temple. |
| | Didymus on Ps 26 (PG 39) | C | He asks to dwell in the Church; the tent signifies progress and the house perfection. Censured; context only. |
| | Aquinas, *Super Ps.* 29 n. 1 | C | On that psalm's title he uses the distinction himself: *Tabernaculum est militantium*, and so the present Church is called a tent; *Domus est quiescentium*. |
| | Bernard, *In Dedicatione* II.4 (PL 183:523) | C | Of the community on earth and the heavenly house: that one holds together more firmly, *tanquam in aeternum mansura*; this one, *tanquam tabernaculum bellatorum*, less perfectly. *Illa nimirum domus laetitiae, ista militiae est.* He calls both a house. |
| | Theodoret on Ps 26 (PG 80, Greek) | C | The letter: David asks τὸ διηνεκῶς τῷ θείῳ προσεδρεύειν ναῷ, to attend the divine temple always, and received it, for he brought back the ark and pitched a tabernacle. "One" is one favour. |
| | Schuster III, pp. 332-333 | L | On this Gradual: judges the joining of two psalms a departure "from the classical rules of responsorial psalmody", then passes to the house at Nazareth, "so to speak, the mother house of all other religious families". He does not say that the psalm's house is that one. |
| Gradual verse: Ps 83:5 | Augustine, *En. in Ps.* 83.8 | D | *Domum tuam si habueris, pauper es: domum Dei si habueris, dives es*; the occupation of that house is praise: *Hoc erit totum negotium nostrum, sine defectu Alleluia*; *noli timere ne non possis semper laudare, quem semper poteris amare.* |
| | Bellarmine, Ps 83 expl. 4 | D | Only those in "that house of yours" are "truly happy". |
| | *Expositiones* under Athanasius's name (PG 27, Ps 83) | D | The house of this verse is the heavenly one: τῷ ἐπουρανίῳ δηλονότι. |
| | Cassiodorus on Ps 83:5 (83.10) | D | If a man is called happy whose affairs go well for a time, *quid de illa beatitudine sentiamus, cui nec in qualitate, nec in perennitate quidquam simile reperitur?* Its source is God's praise. |
| | Bernard, *In Dedicatione* I.6 (PL 183:521) | D | Of the living stones of the heavenly court: *Quanto enim plus vident, plus intelligunt, plus agnoscunt; tanto plus diligunt, tanto magis laudant*. |
| Alleluia: Isa 45:15 | Jerome, *In Is.* XIII | D | Rejects the reading of Cyrus: *Ergo Deus in quo est Deus, Dominus noster Jesus Christus rectius intelligitur*; he is called hidden *propter assumpti corporis sacramentum*, and Saviour of Israel *quod interpretatur Jesus*. Gives the Septuagint *Tu enim Deus es, et nesciebamus* and Theodotion's *fortis absconditus*. |
| | Cyril of Alexandria, *In Is.* IV.2 | D | Reads the Septuagint Σὺ γὰρ εἶ Θεός, καὶ οὐκ ᾔδειμεν as the nations' confession of the incarnate Son; "God is in thee" with John 14 and Col 2:9. |
| | Cornelius a Lapide, *In Is.* 45:15 | D | Names Alvarez, Pintus and Sanchez for the reading of Cyrus, in whom God worked unseen; prefers Christ, "hidden" *propter assumpti corporis arcanum sacramentum* (his citation of Jerome), and names Eusebius, Hilary, Cyril and "Ambrose on Rom 2", who is Ambrosiaster; adds *mystice* that the words suit the Eucharist, where *non tantum deitas, sed et humanitas Christi absconditur sub specie panis et vini*. |
| | Rupert, *De div. off.* V.18 (PL 170 OCR) | J | Of Christ's early life: hidden *quando ita portatus est ad templum ... quasi non esset omnipotens, quando ita subditus erat parentibus ... quasi non esset auctor parentum. In his et similibus coopertum, latebat.* He joins the Offertory's and the Communion's events under hiddenness. OCR; quoted short. The list is older than he is: Amalarius of Metz, *De eccl. officiis* I.12 (PL 105 OCR), on the covering of the chrism, has it nearly word for word, with the finding among the doctors besides, *quasi non esset fons sapientiae*. Amalarius is censured, and is named for this only. |
| | Hilary, *De Trinitate* IV.38-41 and V.38 (NPNF English) | D | Reads "Thou art God, and we knew it not" of God the Son: a confession that the devout soul must make "when it has learnt the mysteries of the Divine birth, and the name Emmanuel which the angel announced to Joseph" (V.38). |
| | Aquinas, *Super Isaiam* 45 | D | Says it of the God confessed by those who come over to Christ, or to Cyrus's people: hidden, *non visibilis sicut dii nostri*. |
| | Ambrose, *De fide* I.3.20-27 (NPNF English) | D | Of the Son: "In Thee is God, and there is no God beside Thee", "forasmuch as the Father is in the Son". Against the Arians; he does not comment on "we knew it not". |
| | Eusebius, *In Is.* 45.3 (PG 24) | C | On 45:12-16. The king who builds the city is Cyrus, or as another might say Zerubbabel, in the history; Christ alone turned back the captivity of souls, and the nations that come over will serve him. |
| | Ambrosiaster on Rom 2:22 (PL 17) | C | Not said of the Father: *Filius Dei semper quidem apparuit, latebat autem quis esset*; when he is known after the resurrection it is confessed to him, *Tu enim es Deus, et nesciebamus*. |
| | Schuster III, p. 333 | L | On this Alleluia: the verse "has been applied to the humble and hidden life of Jesus, under his parents' roof", when the Creator "was subject to two of his creatures"; "What concealment could be found more impenetrable to our reason, and accessible only to our faith?" He translates "a hidden king" and does not remark on the change from *Deus*. |
| | Aquinas, *ST* III q.36 a.1 (Latin) | C | That Christ's birth was not to be made known to all: the sed contra is Isa 45:15, *tu es Deus absconditus*. |
| Epistle: Col 3:12-15 | Chrysostom, *Hom. in Col.* 8 (NPNF English) | D | Paul "shows the easiness of virtue, so that they might both possess it continually, and use it as the greatest ornament"; on the lemma "A heart of compassion", the compassion is to be "as fathers towards children"; love is "the bond", without which "all those things fall asunder", as a ship is of no service without its "girding ropes" nor a house without "tie beams"; the peace of God stands forward "as umpire" between two thoughts. He does not call the virtues the new man's garments. |
| | Aquinas, *Super Col.* 3 lect. 3 | D | The virtues are the new man's garments (*debetis induere novi hominis partes, sc. virtutes*); charity is *vinculum perfectionis* because it binds the virtues and unites lover and loved, and joins to the last end; the peace is *tranquillitas ordinis* (after Augustine), and it is not the world's peace but Christ's, *quam fecit inter Deum et hominem*. |
| | Schuster III, p. 332 | L | On this Epistle: "we are called to form one single mystical body, one single family"; the condition of "true social and domestic peace" is "reciprocal patience in bearing with one another, even as God has patience with us". |
| Epistle: Col 3:16-17 | Chrysostom, *Hom. in Col.* 9 | D | Addressed to the "worldly" who "have the charge of wife and children"; "Ye alone ought to learn from us, and your wives from you, your children from you"; teach children the psalms; 3:17: "If thou eat, if thou drink, if thou marry ... do all in the Name of God." |
| | Cornelius a Lapide on Col 3:14 and 3:17 | D | Charity holds the virtues as its bonds hold a house: *sicut domus connectitur et consistit per suas colligationes et vincula*. Simple workers who referred their labour to God's praise would lose no earthly gain and win a great one before God. |
| | Ambrosiaster on Col 3:14-15 | C | *Haec est enim dilectio quae complectitur unitatem*; *charitas enim semper secum habet pacem*. |
| Gospel: Lk 2:42-46 | Bede, *Hom.* I.12, PL 94:64-65 | D, J | Every year he went up with his parents, *humanae nimirum est humilitatis indicium*; he sat among the doctors, *humanae est humilitatis indicium, imo etiam eximium discendae humilitatis exemplum*. Bede joins Prov 1:8-9 to it: *Audi, fili mi, disciplinam patris tui, et ne dimittas legem matris tuae*, the mother being the Church (*in unitate matris Ecclesiae*). |
| | Bede, *In Luc.* I | D | On 2:42 (348D): *utramque suam reverenter pandere coepit atque aperire substantiam*, what he owes the Father and what the mother; twelve years and the apostles; on 2:42-43 (349A) the boy *in civitate potius ac templo Dei, quasi paterno jure residere delectatur*; the parents travelled in separate companies; he sits *quasi fons sapientiae*, yet asks *quasi exemplar humilitatis* (2:46). |
| | Aquinas, *ST* III q.12 a.3 ad 1 and ad 3 (Latin) | D | On the questions in the temple, after Origen: *dominus interrogabat, non ut aliquid disceret, sed ut interrogatus erudiret*. He heard the doctors only at an age when he could have reached the same knowledge by experience. |
| | Gregory the Great, *In Hiez.* I.2.3 (PL 76) | C | Cited by Aquinas there. At twelve he chose to be found *non docens, sed interrogans*, so that men should not dare to preach *in infirma aetate*, he who *per divinitatem suam semper angelos docet in coelo*. |
| | Ambrose, *Exp. Luc.* II.63 | D | Twelve, the number of the apostles; found after three days, a figure of the Resurrection. |
| | Origen, *Hom. in Luc.* 18-19 | C | Jesus is sought and found in the temple among the teachers; his parents' grief. Censured; context only. |
| Gospel: Lk 2:48-50 | Ambrose, *Exp. Luc.* II.63-64 | D | *Duae sunt in Christo generationes: una est paterna, materna altera*; *hic mater arguitur, quia adhuc quae humana sunt exigat*; *uides matrem didicisse de filio*. |
| | Bede, *In Luc.* I | D | Joseph is called father *pro fideli ministerio*; Christ does not deny him as parent but shows *qui sit verus sibi pater*; *Quasi Dei Filius in templo Dei commoratur, et quasi filius hominis cum parentibus quo jubent regreditur.* |
| | Cyril of Alexandria, *Comm. in Luc.* (PG 72:505-508) | D | Mary knew he was not Joseph's son and said "your father" because of the Jews' suspicion; Christ πρώτως τοῦ ἀληθῶς Πατρὸς φανερώτερον μνημονεύει, καὶ παραγυμνοῖ τὴν ἑαυτοῦ θεότητα. |
| | Augustine, *Sermo* 51.17-21, 30, PL 38:342-344, 350-351 | D | The answer does not deny Joseph: *non sic indicat Patrem Deum, ut neget patrem Joseph*; *Sed parentes illi temporaliter, Pater ille sempiterne*. Joseph is a father truly, by charity: *Major puritas confirmet paternitatem*; *pater non carne, sed charitate firmatur*. Mary put him first: *Non attendit sui uteri dignitatem: sed attendit ordinem conjugalem.* |
| | Augustine, *De nuptiis et concupiscentia* I.12 (NPNF English) | D | They were both "only the parents of His humility, not of His sublimity". He answered as he did "that He might show them that He had a Father besides them"; and "lest He should be thought to have repudiated them as His parents", the Evangelist "at once added" that he was subject to them: "Subject to whom but His parents?" |
| | Jerome, *Adv. Helvidium* 4 (NPNF English) | D | The Evangelists call Joseph father, "expressing the prevailing opinion"; not that he was, but that, "to preserve the reputation of Mary, he was regarded by all as his father". |
| | Schuster III, pp. 334-335 | L | On this Gospel: Joseph is acknowledged as father "because the eternal Father had willed that St Joseph should represent him in the holy Family, and in his name should exercise as the true spouse of the Virgin Mother the *patria potestas*". The answer is "a second *Theophania*, that of his Godhead"; the parents did not understand, because "the light of the intellectual vision" was "too strong". He says that Jesus went up "for the first time"; Bede says that he went every year. |
| | Leo the Great, *Ep.* 16.3 (NPNF English) | D | Among the days hallowed by Christ's childhood: he answers in the temple, "signifying that He was the Son of Him whose temple He was in". |
| | Bernard, *In tempore Resurrectionis* III.4-5 (PL 183:290-292) | D | On the order of 2:49 and 2:51. *Quis jam non erubescat obstinatus esse in consilio suo, quando suum Sapientia ipsa deseruit?* His counsel was good, *Sed quia illi non intellexerunt, mutavit illud consilium*, and he set it aside until his thirtieth year. |
| | Alphonsus Liguori, *Incarnation*, pp. 283-284 | D | On the loss in the temple, two lessons: "the first, that we must leave all our friends and relatives when the glory of God is in question. The second, that God easily makes himself found by those who seek him". |
| | Origen, *Hom. in Lev.* 12.4 | C | Joseph gave nothing to the birth but *ministerium* and *affectum*, and for his faithful service Scripture gives him the name of father. Bede has these words from him. Censured; context only. |
| | Bede, *Hom.* I.12, PL 94:65-66 | D | The answer is *divinae majestatis indicium*; the temple belongs to him no less than to the Father, *quorum una est majestas et gloria, horum etiam una sedes ac domus est*. Joseph was *carnali administratione pater* in men's judgment, before the Gospel's light was given. |
| | Chrysostom, *Hom. in Matt.* 3 | D | The virgin birth was at first kept in shadow, to save the Virgin from an evil suspicion; not even the mother dared to tell it, and so she says to him "Behold, I and thy father sought thee". |
| | Cornelius a Lapide on Lk 2:49-50 | D | Against Ambrose: no fault was in the mother, *ergo nec in Christo ulla ejus fuit reprehensio*; yet the words have *interrogationem quamdam acriorem, reprehensioni similem, ut per eam parentes doceat*. *Haec ergo verba Christi sunt instruentis, consolantis et se excusantis*. Mary and Joseph knew him for the Son of God but not yet *qua ratione illud munus obiturus esset*. |
| | Bernard, *Super Missus est* I.7 | D | Mary calls God "Son": *Fili, quid fecisti nobis sic?* |
| | Rupert, *De div. off.* III.24 (PL 170 OCR) | L | The first Sunday after the Epiphany reads the Gospel *in quo primum testatus est patrem se habere Deum*, because the Sundays after the Epiphany belong to the manifestation of his divinity. |
| | Durandus, *Rationale* VI.18 | L | Mary's words show his humanity, *secundum quam vocat eum filium*; his answer his divinity. |
| | Origen, *Hom. in Luc.* 19-20 | C | *In his quae sunt Patris mei* is read of the temple and the Church; Joseph and Mary are called parents *alter ob partum, alter ob obsequium*. Context only. |
| Gospel and Communion: Lk 2:51 | Ambrose, *Exp. Luc.* II.65-66 | D | *Quid enim magister uirtutis nisi officium pietatis inpleret?*; *non utique infirmitatis, sed pietatis ista est subiectio* (against the Arians); *deferebat ... simulato patri: et miraris, si deo detulit?*; *disce quid parentibus tuis debeas*. |
| | Chrysostom, *Hom. in Io.* 21 (PG 59:130, page image; NPNF English) | D | On Jn 2:4. "To prove that He greatly respected His mother, hear Luke relate how He was 'subject to' His parents". Then a rule: "where parents cause no impediment or hindrance in things belonging to God, it is our bounden duty to give way to them, and there is great danger in not doing so; but when they require anything unseasonably, and cause hindrance in any spiritual matter, it is unsafe to obey." He applies it to Jn 2:4 and Mt 12:48. He does not mention Lk 2:49. |
| | Ambrose, *Exp. Luc.* VIII.74-75 (CSEL) | D | On the commandment: *honora tuos, quia suos dei filius honorauit*; *honorabat igitur Ioseph et Mariam Christus non naturae debito, sed pietatis officio*. Honour includes support: *pasce patrem tuum, pasce matrem*. |
| | Ambrose, *In Ps.* 61.1-5; *In Ps.* 36.7-11; *De fide* II.10.88 | D | The argument against the Arians again: *Subiectio ergo magisterium uirtutis humanae, non diuinae imminutio potestatis est*, for if he is less than the Father because he was subject, is he less than his mother? *Pro pietate erat, non pro infirmitate Ioseph et Mariae parentibus subditus.* |
| | Gregory the Great, *Hom. in Ev.* 25.6 | D | On Jn 20:17: *Quid ergo mirum si ex humanitate sua minorem se Patre asserit in coelo, ex qua subjectus erat etiam parentibus in terra?* Bede's sentence on Lk 2:51 comes from here. |
| | Jerome, *In Tit.* 2:9 | D | To servants: *Erat et Salvator subjectus parentibus suis*, while he was twelve *et nihil differret a servo, Dominus omnium* (Gal 4:1). In *Ep.* 117.2 (NPNF English): he "reverenced that mother of whom He was Himself the parent", and respected his foster-father. |
| | Bernard, *Dominica I post octavam Epiphaniae* II.5 (PL 183:160) | D | On Jn 2:4, with Lk 2:51. The hard word to his mother is for us, *ut conversos ad Dominum jam non sollicitet carnalium cura parentum*. *Quandiu enim de mundo sumus, debitores nos constat esse parentibus*; those who have left themselves are free of that care. Said of religious. |
| | Bede, *In Luc.* I | D | Repeats Ambrose (*Quid enim magister virtutis ...*); *Quantum pietatis simul in Domino et humilitatis exemplum*; Mary kept the words *quasi ruminanda*. |
| | Augustine, *Sermo* 51.19, PL 38:343 | D | *Non dixit, Erat subditus matri ... Ambo parentes erant, quibus ille subditus erat, ea dignatione qua filius hominis erat.* To children: *nunc pueri accipiant, ut obsequantur parentibus, eisque sint subditi. Christo mundus subditus, Christus parentibus subditus.* |
| | Bede, *Hom.* I.12, PL 94:66-67 | D | *humanae est veritatis indicium, simulque humilitatis exemplum*. A reason of his own: seeing that his parents could not yet grasp the mystery of his majesty, *exhibuit eis humanae subjectionem humilitatis, ut per hanc eos paulatim ad agnitionem divinitatis institueret*. |
| | Cornelius a Lapide on Lk 2:51 | D | *ultro et sponte sua se subdidit matri, imo et Josepho*. |
| | Bernard, *Super Missus est* I.7-8 | D | *Quis, quibus? Deus hominibus ... subditus erat Mariae, nec tantum Mariae, sed etiam Joseph propter Mariam*; *quod Deus feminae obtemperet, humilitas absque exemplo; et quod Deo femina principetur, sublimitas sine socio*; I.8: *Disce, homo, obedire; disce, terra, subdi ... Deus se hominibus subdit*. |
| | Bernard, *In Circumcisione* III.7 (PL 183:140) | D | To one who would be a master before he is a disciple: Jesus, found in the midst of the doctors, *tamen descendit cum illis, et erat subditus illis. Et tu ergo subditus esto propter illum.* |
| | Bernard, *In Cantica* XIX.7 (PL 183:866) | D | To monks who keep their own will: the parents not agreeing to his staying, *sequi illos in Nazareth non despexit, Magister discipulos, Deus homines, Verbum et Sapientia fabrum et feminam*; *Deus se mortalibus credit et subdit et vos in viis vestris adhuc ambulatis?* |
| | Ambrose, *De fide* V.14.172-173 (NPNF English) | D | Against the Arians: "I say He was subject to Mary His Mother. For it is written of Joseph and Mary: 'He was subject unto them.'" And "when He was made subject He was reigning". |
| | Schuster III, p. 335 | L | On this Communion: Paul wrote that Jesus was obedient to the Father unto death; Luke tells us "that this obedience was extended, not only to God, but also to man", so that "he who is King of kings and Lord of lords, receives ... the title of *subditus*". |
| | Leo XIII, Brief *Neminem fugit*, 14 June 1892 (ASS 25:8) | C | Of the family in which *Sol iustitiae erat absconditus*: fathers have in Joseph a rule of care, mothers in Mary a pattern of love and faith, and children *in Iesu, qui erat subditus illis, habent divinum obedientiae exemplar quod admirentur, colant, imitentur*. |
| | Durandus, *Rationale* VI.18 | L | The Gospel teaches humility of mind *Christi exemplo, de quo ibi legitur, quod parentibus subditus erat*. |
| | Alphonsus Liguori, *Incarnation*, p. 266 | D | The Son "made himself also the servant of his creatures; that is to say, of Mary and Joseph: And he was subject to them." In Meditation VI (pp. 279-280), on the house at Nazareth: "obeying Joseph and Mary: and He was subject to them"; he lived there hidden, to teach the love of a humble and hidden life. |
| | Origen, *Hom. in Luc.* 20 | C | *Discamus, filii, subjecti esse parentibus nostris: major minori subjicitur*; Joseph, *sciens majorem esse subjectum, trepidus moderabatur imperium*. Context only. |
| Gospel: Lk 2:52 | Bede, *In Luc.* I (PL 92:350D) | D | *Hic locus Manichaeos pariter et Apollinaristas expugnat, ostendens Dominum veram carnem, veram habere et animam*; *Nam sicut carnis est aetate, sic est animae sapientia proficere et gratia. Quae tamen in sapientia nullatenus proficeret, si naturalem intelligentiam quae hominibus rationis causa concessa est, non haberet*; *Non quia hoc susceptor Deus eguit, praesertim cum supra plenus sapientia puer fuisse describatur, sed quia hoc pro remedio nostrae salutis effectus piae susceptionis elegit, ut dum caro et anima rationalis a Deo suscipitur, utraque pariter salvaretur.* |
| | Cyril of Alexandria, *Comm. in Luc.* on 2:40 (PG 72:505; passage luke-02-40-47) | D | Said κατὰ τὸ ἀνθρώπινον; he advances in wisdom οὐ προσθήκην σοφίας δεχόμενος, καθ' ὁ νοεῖται Θεὸς, but as the Word extends, in step with the body's age, κατὰ βραχὺ τῆς σοφίας τὴν ἔκφανσιν; Προκόπτει δὲ ἡλικίᾳ μέν σῶμα, σοφίᾳ δὲ ψυχή; Θεότης γὰρ οὐδετέραν ἐπίδοσιν ἐπιδέχεται. Citing 2:52, he advanced διὰ τοῦ γινώσκεσθαι πολλοῖς ὅτι τοιοῦτός ἐστιν. |
| | Cyril of Alexandria, *Comm. in Luc.* on 2:52 (PG 72:507; passage luke-02-48-52) | D | οὐ καθ᾽ ὁ Λόγος ἐστὶ καὶ Θεὸς προκόπτειν εἴρηται; ever more wondered at, and the advance is, ὡς ἔστι μᾶλλον εἰπεῖν ἀληθέστερον, of the wonder (τῆς τῶν θαυμάτων ἕξεως) in the beholders' minds; οὐχ ἡ σοφία προέκοπτεν, ἀλλ᾽ ἐν αὐτῇ τὸ ἀνθρώπινον; Luke wrote "Jesus", not "the Word", advanced. |
| | Bede, *Hom.* I.12, PL 94:67 | D | *non quidem ipse sapientior ex tempore existendo, qui a prima conceptionis hora spiritu sapientiae plenus permanebat, sed eamdem qua plenus erat sapientiam caeteris ex tempore paulatim demonstrando*; in grace, *non ipse per accessum temporis accipiendo quod non habebat, sed pandendo donum gratiae quod habebat*. |
| | Gregory of Nazianzus, *Or.* 43.38 (NPNF English) | D | "not that these qualities in Him were capable of growth: for how could that which was perfect from the first become more perfect, but that they were gradually disclosed and displayed". |
| | Athanasius, *Or. c. Arianos* III.51-53 (NPNF English) | D | "It was not then the Word, considered as the Word, who advanced"; "Of the body then is the advance; for, it advancing, in it advanced also the manifestation of the Godhead"; "not Wisdom, as Wisdom, advanced in respect of Itself; but the manhood advanced in Wisdom". |
| | Cyril of Alexandria, five extracts in the notes to the fourth anathema (NPNF II.14, in A. B. Bruce's English, read beside his Greek; bindings 289 and 317-322): *Apol. contra Orientales*; *Quod unus est Christus*; *Adversus Nestorium*; *Ad Reginas* II.16; *Apol. contra Theodoretum* | D | "it belongs to humanity to increase in stature and in wisdom, and, I might add, in grace, intelligence keeping pace with the measure of the body, and differing according to age"; "in the babe a wonderful wisdom might easily have appeared", but he "economically allowed the measures of humanity to have power over himself". He "might be said to increase (in wisdom)" by "expanding it gradually and in proportion to the age of the body"; "he should seem to be filled with wisdom, in so far as the manifestation of the wisdom dwelling within him proceeded". To him belong "both to know and to seem not to know", "being ignorant of nothing". |
| | Basil, *Ep.* 236.1-2 (NPNF English) | D | On Mt 24:36 and Mk 13:32. No one goes beyond "the interpretation of true religion, who understands the ignorance of him who had received all things according to the oeconomy, and was advancing with God and man in favour and wisdom". His own opinion: "the Son is not included with His own servants in ignorance"; "the knowledge naturally His was given by the Father". |
| | Athanasius, *Or. c. Arianos* III.43 and 45-46 (NPNF English, page images pp. 417-419; bindings 348 and 349) | C | On Mk 13:32, without Lk 2:52 in these sections. He spoke so "as man by reason of the flesh"; this is not the Word's deficiency, "but of that human nature whose property it is to be ignorant"; "as man He knows not; though divinely, being in the Father Word and Wisdom, He knows". |
| | Gregory of Nazianzus, *Or.* 30.15-16 (NPNF English) | C | On the same verse, without Lk 2:52. He "knows as God, and knows not as Man"; the ignorance is to be understood "in the most reverent sense, by attributing it to the Manhood, and not to the Godhead". If that is not enough, he has a second answer: the Son knows the day not "otherwise than as the Father does". |
| | Gregory the Great, *Ep.* X.39, to Eulogius of Alexandria (NPNF English) | C | On Mk 13:32, against the Agnoetae, without Lk 2:52. The words are to be referred to his body, "which we are"; and he "knew indeed in the nature of His humanity the day and hour of the judgment, but still it was not from the nature of His humanity that He knew it"; "whoso is not a Nestorian cannot in any wise be an Agnoite". |
| | John of Damascus, *De fide* III.22 (NPNF English) | D | He grew "increasing in age indeed and through the increase in age manifesting the wisdom that is in Him", and made men's progress his own. Those who say that he received "some addition" of wisdom or grace do not hold that the union took place "at the first origin of the flesh". |
| | Bernard, *Super Missus est* II.10, PL 183:65-66 | D | *non secundum quod erat, sed secundum quod apparebat, intelligendum est: non quia videlicet aliquid ei novum accederet, quod ante non haberet*. In *In Cantica* LVI.1 (PL 183:1047, OCR), without this verse: he took on our senses *ut miserias hominum homo factus experimento sciret*; *Sciebat et ante, sed aliter*; he learned what he had known (*quod noverat didicisse*). |
| | Bonaventure on Jn 3:30 (Quaracchi VI, OCR) | D | Christ grew in spiritual goods *quantum ad evidentiam magis quam quantum ad existentiam*; Lk 2:40 is his instance of a growth *quantum ad ostensionem veritatis*. |
| | John of Damascus, *De fide* IV.18; Gregory of Nazianzus, *Or.* 29.18 (NPNF English) | D | How such sayings are taken. John puts "The Child grew in wisdom and grace" among those said "for the purpose of revealing Him to us". Gregory refers "all that is lowly", his "increase" among the rest, "to the composite condition of Him who for your sakes made Himself of no reputation". |
| | Ambrosiaster on Rom 1:1; Eusebius on Ps 70:17; Gaudentius, tract. 19; Jerome on Isa 52:13; Augustine, *In Io. tract.* 74.3 (on 2:40) | C | One clause each: the advance is the man's, by divine power, for our sake, or by grace. None says in what the advance in wisdom consisted. |
| | Theodoret (Letter 151; *Eranistes* II; on Ps 15:7; a Greek extract); Origen (on Mt 18:10 and 24:36; *Hom. in Ier.* 1.7 and 14.10) | C | Theodoret: the human mind advanced with the years. Origen: the soul that he took advanced by its own free will; no one advances who is already perfect. Both censured; context only. |
| | Alphonsus Liguori, *Incarnation*, pp. 281-282 | D | "not that he went on every year acquiring a greater knowledge of things, as is the case with us; for, from the first moment of his life, Jesus was full of all divine knowledge and wisdom"; "it is said that he advanced, because every day as he advanced in age he manifested more and more his sublime wisdom". |
| | Jerome, *In Eccl.* 2 (on 2:9) and 4 (on 4:13) | D | The words of Eccl 2:9 suit the Lord only if one fits to them *Proficiebat sapientia, et aetate, et gratia*. Wisdom stood with him in the flesh: *Qui profectum habet in sapientia, non ei stat sapientia*; it stands with him who *non recipit profectum ... sed semper in plenitudine est*. On 4:13 he reports those who read the boy as Christ, *sapientem, quia proficiebat aetate et sapientia*. |
| | Augustine, *In Io. tract.* 82.4 (PL 35) | D | On Jn 15:10. Christ is mediator *non in quantum Deus, sed in quantum homo est*. *Et profecto secundum id quod homo est, de illo legitur, Et Jesus proficiebat sapientia et aetate, et gratia apud Deum et homines.* From this he passes to the grace by which human nature belongs to the person of the Son. Of whom the verse is read he says; whether the wisdom grew or was shown he does not. |
| | Augustine, *De Genesi ad litt.* X.18 (CSEL 28.1) | C | On Wis 8:19-20. *Puer proficiebat aetate et sapientia* stands among the words said of the Lord *propter humilem formam serui et unitatem corporis ecclesiae cum capite suo*. He does not say how he advanced. |
| | Leo the Great, *Ep.* 120.3 (NPNF English) | D | Of those who deny the human nature: "as if ... the Unchangeable could grow from infancy to manhood, or the eternal Wisdom could progress in wisdom". |
| | Aquinas, *ST* III q.12 a.2 corpus, ad 1-2 (Latin) | D | Growth in effect, showing greater works with age, is manifest; infused and beatific knowledge did not grow; if Christ had no acquired knowledge, *ut quibusdam videtur, et mihi aliquando visum est*, nothing grew but experience; but because it is unfitting that a natural act of the mind be lacking to him, he had acquired knowledge, and it could grow. By it *Christus non a principio scivit omnia, sed paulatim et post aliquod tempus*. |
| | Aquinas, *ST* III q.12 a.2 obj. 3 and ad 3; q.7 a.12 ad 3 (Latin) | D | The objection is John of Damascus by name; the answer is that his word is meant of those who say that an addition was made to Christ's knowledge *simpliciter*, of whatever kind, and above all to the infused; *Non autem intelligitur de augmento scientiae quae ex naturali agente causatur*. On grace and wisdom as habits he says that Christ did not advance in them, but did greater works with age, *ut se verum hominem demonstraret*. |
| | Cornelius a Lapide on Lk 2:52 | D | Says that Athanasius and Cyril seem (*videntur*) to teach that the humanity drew greater wisdom from the Word by degrees and that the other Fathers teach the contrary; then reads those two of manifestation. Christ grew in men's opinion, in the wisdom of experience, and in act. |
| | Aquinas, *ST* III q.12 a.2 s.c., ad 1 (English Dominican) | D | S.c.: he "advanced in human wisdom", which "Ambrose says (De Incar. Dom. vii)", acquired "by the light of the active intellect". Ad 1: infused and beatific knowledge he had "perfectly" "from the beginning" and did not advance in them; by acquired knowledge he "did not know everything from the beginning, but step by step". |
| | Ambrose, *Exp. Luc.* II.63 | D | *qui secundum carnem utique sapientia dei inplebatur et gratia*. |
| | Ambrose, *De incarnationis dominicae sacramento* 7.71-76 (PL 16:836-838) | D | Against those who deny Christ a human mind. Christ speaks: *sensu hominis profeci* (71). *Profectus est aetatis, et profectus sapientiae, sed humanae est*; his text has age first, *ut secundum hominem crederes dictum, aetas enim non divinitatis, sed corporis est. Ergo si proficiebat aetate hominis, proficiebat sapientia hominis*; *Quod enim proficit, utique mutatur in melius: sed quod divinum est, non mutatur*; *Sensus igitur proficiebat humanus; sensum ergo suscepit humanum* (72). On 2:40: *Quae igitur implebatur, erat non Dei, sed nostra sapientia* (73). On Isa 8:4: *Sapientiam enim Dei futura et occulta non fallunt: expers autem agnitionis infantia, per humanam utique imprudentiam, quod adhuc non didicit, ignorat* (74). This does not divide Christ (75), who took *animam rationabilem et intellectus capacem* (76). *Sensus* is the mind, not the senses: 75 speaks of *duos principales sensus*. |
| | Ambrose, *De fide* V.18.219-223 (NPNF English; Migne 220-224, PL 16:694-695) | D | On Mk 13:32. Some, resting on Lk 2:52, "boldly say" that by his Godhead he could not be ignorant of what is to come, but that as Son of Man he said that he was. *Haec tamen alii dicant: ego autem ...*: "I would rather fear the deep things of God, than be wise". He took our feelings, *ut nostra ignoratione nescire se diceret, non quia aliquid ipse nesciret*. |
| | Ambrose, *Exp. Luc.* X.32 | C | Moral use: *itaque et tibi tamquam Mariae uerbum dei crescat, sapientia et aetate proficiat*. |
| | Ambrose, *Ep.* 81.11 (PL 16:1275) | C | On the poor and wise boy of Eccl 4:13: *Sapiens quoque, ut Evangelium docet; quia proficiebat aetate et sapientia*. He does not say how. |
| | Jerome, *In Is.* III on 7:15 | D | The Evangelist's words were said *ut veritas humani corporis approbetur*; yet *adhuc pannis involutus, et butyro pastus ac melle, habebit boni malique judicium*, that we may know *infantiam humani corporis divinae non praejudicasse sapientiae*. |
| | Jerome, *In Ier.* VI.22 on 31:22 (CSEL 59, pp. 397-398, page images) | D | The child *iuxta incrementa quidem aetatis per uagitus et infantiam proficere uidebitur sapientia et aetate, sed perfectus uir in uentre femineo solitis mensibus continebitur*. |
| | Augustine, *De peccatorum meritis* II.48 (NPNF English) | C | Not on this verse. "Now that such entire ignorance existed, I cannot suppose in the infant in whom the Word was made flesh"; nor the "weakness of the mental faculty" of other infants. |
| | Gregory of Nyssa, *C. Eunomium* VI.4 (NPNF English) | D | That the Divinity should be perfected by addition is childish; of the human nature the supposition "is not unreasonable, seeing that the words of the Gospel clearly ascribe to our Lord increase in respect of His Humanity". *Ep.* 17 (NPNF English) limits this: the human nature in Christ was not made more divine "by any gradations and advance"; the increase "is recorded in Holy Writ only to prove that Christ really was present in the human compound". |
| | Gregory of Nyssa, *In Cant.* 3; Basil, *Hom. in Ps.* 44.4-5; Cyril, *In Io.* on 1:14 | C | Gregory: Christ grows in each soul by its measure. Basil: grace poured on his lips is said of the human nature, καθὰ προκόπτει σοφίᾳ καὶ ἡλικίᾳ καὶ χάριτι. Cyril: the full admits no addition, and the increase was in those who admired him. |
| | Cornelius a Lapide on Lk 2:45 | D | He reports Euthymius and Franciscus Lucas, that the Child by experimental knowledge did not know the roads, and adds: *Quod an recte dicatur, viderint Theologi*. |
| | Aquinas, *ST* III q.9 a.1 s.c., a.4; q.15 a.3 and ad 3 (Latin) | D | q.9 a.1 cites Ambrose, *in libro de incarnatione* (71), for a created knowledge in Christ. q.9 a.4 gives the ground of an acquired knowledge, *quamvis aliter alibi scripserim*. q.15 a.3: *non fuit in eo ignorantia*; and of Isa 8:4, *non est sic intelligendum quasi aliquando fuerit homo et hoc nesciverit*. |
| | Cornelius a Lapide on Isa 7:15 | D | Against Calvin, who proved from Lk 2:52 that the infant's soul lacked understanding for a time. He cites Jerome on the same verse. By a third, acquired knowledge Christ learned by experience *eadem, quae jam sciebat per scientiam infusam*. |
| Offertory: Lk 2:22 | Ambrose, *Exp. Luc.* II.55-56 | D | *quid sit autem in Hierusalem sisti domino ...*: *circumcisus enim uitiis dominico dignus iudicabatur optutu*; the law's *omne masculum adaperiens uuluam sanctum domino uocabitur* is fulfilled in the one truly holy. |
| | Cyril of Alexandria, *Comm. in Luc.* on 2:21-24 (PG 72) | D | He who sits with the Father is brought into the Father's sight as a man (εἰς ὄψιν ἄγεται τοῦ Πατρὸς, ὡς ἄνθρωπος καθ' ἡμᾶς); lawgiver as God, under the law as man. |
| | Aquinas, *ST* III q.37 a.3 ad 2 | D | *propter nos sistitur domino, ut discamus Deo praesentare nosipsos*. |
| | Bede, *In Luc.* I on 2:22 (PL 92:341) | D | Neither the Son nor the Mother needed the law's cleansing, *sed ut nos a legis vinculo solveremur, sicut Dominus Christus, ita et beata semper virgo Maria legi est sponte subjecta*. *Mystice*, none but the one circumcised of vices is worthy of the Lord's sight. |
| | Cyril of Alexandria, sermon 3 on Luke (Payne Smith's English) | D | Presenting himself to the Lord, "Christ offered Himself for a savour of a sweet smell, that He might offer us by and in Himself unto God the Father"; there "the truth and the types" met. |
| | Schuster III, p. 335 | L | On this Offertory: "This oblation, by which the future victim of Calvary was dedicated and accepted, was like the Offertory of a blood-stained Mass"; "Mary and Joseph act as ministers of this first rite". |
| Collect | Schuster III, p. 332 | L | The prayer expresses "the nature, the scope, and the fruit of the mystery which surrounds the home life of the child Jesus"; it does not keep the traditional *cursus*. |
| Secret | Schuster III, p. 335 | L | The oblation is offered "enveloped in the incense of the prayers of Mary and Joseph". The peace asked for "is he himself, who by his own blood has reconciled us"; it is called grace because it is a free gift. |
| Postcommunion | Schuster III, pp. 335-336 | L | We ask to imitate the Family, "so that, at the hour of our death, Mary and Joseph may come to meet us and bring us into the bosom of that greater family which dwells with God in heaven". "The life of the Catholic Church is the continuation of that of the holy Family of Nazareth." |

## 5. Witness register

| Author | Standing (author-standing-v1) | Use here |
| --- | --- | --- |
| Ambrose | father | D on Lk 2:22, 2:42-52 (2:51 also in *Exp. Luc.* VIII, on two psalms and in *De fide* II) and Ps 26:4; carries readings 1, 2 and 4, and in reading 3 the King who reigned while subject; on Lk 2:52 (*De incarnationis dominicae sacramento* 7), in reading 3's difficulty, for the advance of the human mind |
| Athanasius | father | D on Lk 2:52; on Mk 13:32 (*Or. c. Arianos* III.43-46), C; both in reading 3's difficulty. D on Ps 83 as a whole (*Ad Marcellinum* 22), in reading 4. The *Expositiones* printed under his name are cited by that title only |
| Augustine | father | D on Lk 2:48-51, Ps 26:4 and Ps 83:2-3, 5; J for the Gradual (*En.* 26 II.7); on house and tent (*En.* 26 II.6); carries readings 1, 2 and 4. On Lk 2:52 (*In Io. tract.* 82.4), of Christ as man, and on the infant Christ's knowledge (*De peccatorum meritis* II.48), in reading 3's difficulty |
| Basil | father | D on Lk 2:52, used in an answer on Mt 24:36 (*Ep.* 236); C on it at Ps 44; in reading 3's difficulty |
| Gregory of Nazianzus | father | D on Lk 2:52; on Mk 13:32 (*Or.* 30.15-16), C; both in reading 3's difficulty |
| Gregory of Nyssa | father | D on Lk 2:52, cited in an argument; in reading 3's difficulty |
| Gregory the Great | father, and pope | C on Lk 2:46; D on Lk 2:51, supporting reading 1; on Mk 13:32 (*Ep.* X.39), C, in reading 3's difficulty |
| Leo the Great | father | D on Lk 2:49, supporting reading 2; on Lk 2:52, in the common ground of reading 3's difficulty |
| Hilary of Poitiers | father | D on Isa 45:15; carries reading 3. On the house of Ps 26:4 (*Tract. in Ps.* 121), in reading 4 |
| Bede | father | D on Lk 2:22, 2:42-52 and Prov 23:25; J of the Gospel with Ps 26:4 and Prov 1:8-9; carries all four readings |
| Cyril of Alexandria | father | D on Lk 2:48-52 and Isa 45:15; carries readings 2 and 3; on how the advance is meant (also five extracts, section 4), in reading 3's difficulty |
| Bonaventure | doctor | D on Lk 2:40, cited on Jn 3:30; in reading 3's difficulty |
| Jerome | father | D on Isa 45:15; carries reading 3. On Lk 2:48, in reading 2's difficulty. On Lk 2:51, supporting reading 1. On Lk 2:52, from Isa 7:15, Jer 31:22 and Eccl 2:9, in reading 3's difficulty. J of Ps 83:2-3 and 83:5 with Ps 26:4 (Isa 54; Zech 14), on tent and house, in reading 4 |
| John Chrysostom | father | D on Col 3:12-17, supporting the Epistle element of readings 1 and 4; on Lk 2:48, supporting readings 2 and 3; on Lk 2:51 (*Hom. in Io.* 21), in reading 1, its difficulty and its moral sense |
| John of Damascus | no row in the inventory (reported, 16.3) | D on Lk 2:52; in reading 3's difficulty; carries no reading |
| Bernard of Clairvaux | doctor | D on Lk 2:48, 2:51 and 2:52; J of Ps 83:2-3 and 83:5 with Ps 26:4; carries all four readings |
| Thomas Aquinas | doctor | D on Col 3:12-15, Lk 2:22, Lk 2:52, Isa 45:15 and Ps 26:4; J for the Gradual; carries reading 4; in reading 3's difficulty |
| Robert Bellarmine | doctor | D on Ps 26:4 and Ps 83; J for the Gradual |
| Alphonsus Liguori | doctor | D on Lk 2:49, 2:51 and 2:52; carries reading 1; in reading 3's difficulty |
| Cornelius a Lapide | ecclesiastical writer | D on Prov 23:24-25 (literal sense), Isa 45:15, Lk 2:49-52, Col 3:14 and 3:17; supports only |
| Cassiodorus | ecclesiastical writer | D on Ps 26:4 and Ps 83; may support reading 4; registered and bound (section 18.1) |
| Theodoret of Cyrus | ecclesiastical writer, censured | C on Ps 26:4 and Ps 83, and on Lk 2:52; named for the literal temple, carries nothing |
| Didymus the Blind | ecclesiastical writer, censured | C on Ps 26:4 |
| Amalarius of Metz | ecclesiastical writer, censured | C; the source of Rupert's list of hidings; carries nothing |
| Aelred of Rievaulx | no row in the inventory (reported, 23.6) | C on Lk 2:42-52; carries nothing |
| John Cassian | no row in the inventory (reported, 23.6) | C on Isa 45:14-15; carries nothing |
| Leo XIII | no row in the inventory (reported, 17.4) | C on Lk 2:51; in support of reading 1; carries nothing |
| Ambrosiaster | ecclesiastical writer | C on Col 3:14-15, Isa 45:15 and Lk 2:52 |
| Eusebius of Caesarea | ecclesiastical writer | C on Isa 45:15, Ps 26:4, Ps 83 and Lk 2:52 |
| Rupert of Deutz | ecclesiastical writer | L on the Gospel's place after the Epiphany; J on hiddenness |
| Honorius Augustodunensis | ecclesiastical writer | L (section 6); on Lk 2:51 and 2:48-49, supporting readings 1 and 2 |
| Sicard of Cremona | ecclesiastical writer | L (section 6) |
| William Durandus | ecclesiastical writer | L (section 6); on Lk 2:51 and 2:48-49 |
| Prosper Guéranger | servant of God | L (section 6) |
| Ildefonso Schuster | blessed | L on this Mass itself, every element (section 6.1), and on the older Sunday; carries with the Fathers in readings 1, 2 and 3 |
| Origen | ecclesiastical writer, censured | C only; carries no reading |

## 6. Commentators on this Mass

### 6.1 Schuster on this formulary

Ildefonso Schuster, *The Sacramentary* III (Burns Oates and Washbourne, 1927), pp. 330-336, "Feast
of the Holy Family of Nazareth, Jesus, Mary, and Joseph", comments on this Mass. The match is by the
elements, not by the day: Introit Prov 23:24-25; the Collect, which he translates; Epistle Col 3:12-17;
Gradual Ps 26:4 with Ps 83:5; Alleluia Isa 45:15, "a hidden king"; Gospel Lk 2:42-52; Offertory Lk 2:22;
Secret; Communion Lk 2:51; Postcommunion. He also gives the Tract and the paschal verses. The pages were
read on the images of the registered scan (artifact PDF pp. 346-352) on 30 December 2026, after the file
was fetched and its hash matched. The earlier records said that no commentator comments on this Mass;
that was wrong, and section 4 now carries what he says of each element.

His leading thought is that the family at Nazareth is the Church's beginning: of "the family union of
Jesus, Mary, and Joseph ... our Church is merely the continuation" (p. 330), since "Jesus did not found two
societies on earth, but only one, of which he was the head, and Mary and Joseph the first members" (p. 336).

Two cautions. He writes that "the compiler has desired" this in the Collect, and that "the modern
composer ... has been satisfied with consulting a volume of scriptural concordances" for the Gradual.
Those are his judgments of a compiler's mind; he gives no evidence for them, and the study does not
repeat them as facts. And his history of the feast is to be read with the acts in 6.2.

### 6.2 When the feast was instituted and extended

- **Leo XIII, Brief *Neminem fugit*, 14 June 1892** (ASS 25, 1892-93, pp. 8-15) sets up one
  Association of the Holy Family. It gives the family of Nazareth as the pattern of households (section 4).
- **Sacred Congregation of Rites, 14 June 1893**, *De novo officio et Missa s. Familiae* (ASS 26,
  1893-94, pp. 52-53). Leo XIII approved a new Office and Mass, to be kept on the Third Sunday after the
  Epiphany as a greater double by the dioceses and congregations that asked for it, and to replace the
  older Office where one was in use. The notes printed with it say of the Office: *non est
  praeceptivum*, and *non universale*.
- **Sacred Congregation of Rites, 28 April 1914** (AAS 6, 1914, pp. 196-197). After its decree of 28
  October 1913, the places that must still keep the feast keep it on 19 January.
- **Sacred Congregation of Rites, *Urbis et orbis*, 26 October 1921** (AAS 13, 1921, pp. 543-544).
  Benedict XV extended it to the whole Church: *Dominica infra Octavam Epiphaniae, Sanctae Familiae Iesu,
  Mariae, Ioseph, duplex maius*, with the Sunday's privileges and rights and with commemorations of the
  Sunday and the Octave, binding from 1922, or from 1923 where the Ordinary put it off.

The four were read in the library's text layers of the *Acta*, not on page images. None of the decrees as
read prints the text of the Mass, so this record does not say that the Mass approved in 1893 is word for
word the one of 1962. The first witness to the words that this record holds is the Mame of 1922. Schuster
says that Leo XIII "instituted the feast"; the decree says more exactly that he approved an Office and Mass
and granted them on request.

### 6.3 Commentators on the older Mass of this Sunday

The other liturgical commentators held in the library, medieval and modern, describe the Mass of the
Sunday within the Octave of the Epiphany, whose elements were *In excelso throno*, the Epistle Rom
12:1-5 and the Gospel *Cum factus esset Iesus*. The only element shared with this Mass is the Gospel
(and, in Guéranger, a Communion drawn from the same Gospel, Lk 2:48-49, which is not this Mass's Lk
2:51).

| Commentator, locus | His Mass, by its elements | Shared with this Mass | What he says of the shared element |
| --- | --- | --- | --- |
| Honorius, *Gemma animae* III.22 (PL 172:648, page image) | "Dominica post Epiphaniae festum": Gospel *Cum factus esset Jesus annorum duodecim* | Gospel | *Quia sicut post duodecim dies, ita nunc post duodecim annos factum commemoramus* (the page prints *quira*). |
| Honorius, *Gemma animae* IV.110 (PL 172:731, page image) | "Dominica « In excelso throno »": Introit *In excelso throno*, Epistle Rom 12, Gradual (*qui solus mirabilia facit*), Alleluia of jubilation, Gospel Lk 2, Offertory *Omnis terra*, and a Communion in which the mother chides and the Son answers | Gospel | Element by element, as of the first of three Sunday offices that seem to stand for the three years of Christ's preaching. The Church jubilates to him *de quo in Evangelio legitur, quod parentibus sui causa subditus erat*. In the Communion *ejus humanitas et divinitas praedicatur, in qua a matre, ut homo increpatur, et Patris Filius, ut Deus affirmatur*. |
| Sicard of Cremona, *Mitrale* V.9-10 (PL 213 OCR, col. c. 940-941) | *introitus In excelso, epistola Obsecro, evangelium Cum esset, oratio Vota* | Gospel | V.9 names the Gospel. The reason it promises is in V.10, read at source registration (section 13): in the first Sunday's Gospel, *Cum factus esset Jesus annorum duodecim*, by *Nesciebatis quia in his quae Patris mei sunt, oportet me esse* he *manifeste declarat se esse Deum*; *Communio consonat evangelio*. Later in V.10 he gives Honorius's reason of the twelve days and the twelve years. |
| Rupert, *De div. off.* III.24 (PL 170 OCR, col. c. 86) | First Sunday after the Epiphany | Gospel | The Gospel in which *primum testatus est patrem se habere Deum*. |
| Durandus, *Rationale* VI.18 (1568 printing, OCR) | *De prima dominica post Epiphaniam, scilicet infra octavas*: Introit *In excelso throno*, Epistle *Obsecro vos* (Rom 12), Gospel *Cum factus est Iesus annorum XII* (so the OCR), Gradual *Benedictus*, Alleluia and Offertory *Iubilate*, Communion *Fili, quid fecisti* | Gospel | The Mass teaches three things, of which humility of mind is taught *in euangelio Christi exemplo, de quo ibi legitur, quod parentibus subditus erat*; in the Communion *notatur Christi humanitas, secundum quam vocat eum filium ... et deitas, secundum quam ipse dicit: Nesciebatis*. Spelling normalized from the OCR's long s. |
| Guéranger, *The Liturgical Year*, Christmas II (Duffy 1868), pp. 159-162 | Sunday within the Octave: Gradual *Benedictus Dominus*, Alleluia *Jubilate*, Gospel Lk 2:42-52, Offertory *Jubilate*, Secret *Oblatum*, Communion *Fili, quid fecisti* | Gospel | Christ teaches the doctors; "in order to fulfil the commands of thy heavenly Father, thou dost not hesitate to occasion sorrow to the heart of thy Mother"; at the Communion, "he must needs do the will of his Father". |
| Schuster, *The Sacramentary* I (1924), pp. 405-407 | Sunday within the Octave: Introit *In excelso*, Epistle Rom 12, Gradual Ps 71, Alleluia Ps 99, Gospel Lk 2:41-52, Offertory Ps 99, Communion Lk 2:49 | Gospel | *Et erat subditus illis*: "What depth of wisdom lies in that one sentence!"; Mary's question "causes us to realize to the full the truth of his human nature"; on the Epistle, "Just as Jesus, in the obscurity of the home at Nazareth ... becoming a little child obedient to Mary and Joseph, so must the Christian reform himself". |

Element comparison: in 6.3 the Gospel alone is shared. The Holy Family's Introit, Collect, Epistle,
Gradual, Alleluia, Offertory, Secret, Communion and Postcommunion have one commentator read here,
Schuster in his third volume (6.1). The held passages of Anthony of Padua's sermons do not include this Sunday
(section 10). An earlier round wrote that the held Alphonsus texts, other than the one cited, had been searched
by word and gave nothing. That was false: his *Incarnation* has three meditations on this Gospel (section 4). They
belong to the days of the Octave and do not comment on the Mass. The held English of his *Preparation for
Death* has nothing on the Gospel. His *Sermoni compendiati* for all the Sundays of the year is registered as a
title only; no text of it is held, and it was not searched.

## 7. Textual difficulties

- **Introit capitals.** The 1962 page prints *pater Iusti* with a small *p* and *Pater tuus et
  Mater tua* with capitals; the 1922 Mame does the same, so the typography predates 1962. The
  capitals do not decide whom the Missal means. Bede reads the father of 23:25 as God the
  Father and the mother as the Church; Cornelius reads both verses literally of any parents.
  Schuster, commenting on this Introit, applies the joy to Mary and Joseph and prints "thy Father and
  thy Mother" with capitals. The application may be credited to him, and to no Father
  (research/interpretations.md, reading 2).
- **Introit join.** Prov 23:24b (*qui sapientem genuit, laetabitur in eo*) is left out, so the
  antiphon passes from the father of the Just to "thy father and thy mother". Bede comments on
  23:25 only.
- **Alleluia.** *Rex absconditus* for the Vulgate's *Deus absconditus*; Mame 1922 and Lasance
  agree with the 1962. Jerome reports Theodotion's *fortis absconditus* and reads the verse of
  Christ hidden in the body. No biblical witness compared here has "king" at this place (7.1). Schuster
  translates "a hidden king" and comments on the hiddenness, and at the Communion calls the subject one
  "King of kings"; no witness read remarks on the change of word itself.
- **Augustine's psalter.** His Ps 83:2 reads *Quam dilectissima*; the Missal has *Quam dilecta*.
  Quotations of Augustine keep his words.
- **Epistle English.** See section 2.

### 7.1 The Latin beside the Greek, the Hebrew and the Douay

Compared on 30 December 2026 with the SBL Greek New Testament (Luke, registered; Colossians, fetched at the
same commit), the Westminster Leningrad Codex text (Psalms and Isaiah, registered; Proverbs, fetched at the
same commit), the Septuagint of the registered CATSS text, and the Challoner Douay. The English of the
Greek and Hebrew here is this record's own.

| Passage | Difference that touches the sense | What it means for the study |
| --- | --- | --- |
| Prov 23:24-25 | The Hebrew agrees with the Latin. The Septuagint makes the *father* just: καλῶς ἐκτρέφει πατὴρ δίκαιος, "a just father brings up well"; and 23:25 has "over thee" (ἐπὶ σοί), with no "thy" before father or mother. | *Pater Iusti*, the father of a just son, is the Latin's and the Hebrew's reading, not the Greek's. |
| Ps 26:4 (Hebrew 27:4) | None in the appointed words. | Only the number differs: Ps 26 in the Vulgate and the Douay, 27 in Hebrew numbering. |
| Ps 83:2-3 (Hebrew 84:2-3) | None of weight. All have the plural, "tabernacles". | The arguments from the plural (Theodoret, of the churches; Bellarmine, of the mansions in heaven) stand in every text. |
| Ps 83:5 (Hebrew 84:5) | The Hebrew says that they "still" (עוד) praise thee; the Septuagint and the Vulgate say "for ages of ages". The Vulgate alone has *Domine* here. | An argument from endless praise rests on the Greek and Latin wording. |
| Isa 45:15 | Hebrew: a God "who hides himself" (מסתתר). Septuagint: "for thou art God, and we knew it not". Vulgate: *Deus absconditus*. Missal: *Rex absconditus*. | Cyril and Hilary expound the Septuagint, Jerome the hidden God. Neither Cyril's nor Hilary's comment may be quoted as if his text had said "hidden". |
| Lk 2:22 | Greek "of *their* purification" (αὐτῶν); Vulgate *ejus*; Douay "her". | The antiphon omits the clause; the difference touches only the context. |
| Lk 2:42-51 | At 2:49 the Greek ἐν τοῖς τοῦ πατρός μου, "in the things of my Father", like *in his quae Patris mei sunt*, can mean his house or his affairs. The Douay and Lasance say "about my father's business". At 2:47 συνέσει is *prudentia* in Latin and "wisdom" in the Douay. | Cyril argues from the temple: it was God's, and Christ was there "in his own" (ἐν ἰδίοις). Augustine says likewise that the temple was not Joseph's but God's. The English hides this; the study should say so where it uses the point. |
| Lk 2:52 | ἡλικία is either age or stature; Latin *aetate*, Douay "age". | Cyril takes it of the body. |
| Col 3:12-17 | At 3:15 the Greek has βραβευέτω, "let the peace of Christ be umpire"; the Latin has *exsultet* and the Douay "rejoice". At 3:17 the Greek has "of the Lord Jesus" and "to God the Father"; the Latin *Domini Iesu Christi* and *Deo et Patri*. | Chrysostom's peace that stands "as umpire" is a comment on the Greek word, not on *exsultet*. |

## 8. Material disagreements

### 8.1 What "advanced in wisdom" means (Lk 2:52) — consequential

**The question.** Whether the Child came to know anything that he had not known, or only showed more
of what he had.

**Common ground.** No Father or Doctor read puts growth in the Godhead, and none denies that what he showed
increased as he grew. Cyril (PG 72:505): Θεότης γὰρ οὐδετέραν ἐπίδοσιν ἐπιδέχεται. Leo (*Ep.* 120.3) counts it
among absurdities that "the eternal Wisdom could progress in wisdom". Athanasius
(III.52): "It was not then the Word, considered as the Word, who advanced". Aquinas calls this kind
of growth *manifestum*.

**That he only showed more.** Gregory of Nazianzus (*Or.* 43.38): the qualities were not "capable of
growth", for what was perfect from the first could not become more perfect, but "were gradually disclosed
and displayed". Bede's homily on this Gospel (PL 94:67): *non quidem ipse sapientior ex
tempore existendo ... sed eamdem qua plenus erat sapientiam caeteris ex tempore paulatim
demonstrando*. Bernard (II.10): *non secundum quod erat, sed secundum quod apparebat ... non quia
videlicet aliquid ei novum accederet, quod ante non haberet*. Elsewhere, without this verse, he says that Christ
came to know by experience what he had known already in another way (*In Cantica* LVI.1). Bonaventure, on Jn 3:30,
says that he grew more in what was seen than in what was (*quantum ad evidentiam magis quam quantum ad
existentiam*). John of Damascus (III.22) argues from
the union: if the flesh was united with the Word from its first origin, it was endowed completely
with all wisdom and grace, and those who speak of an "addition" follow Nestorius. Jerome is near them. On
Jer 31:22 he says that the child will seem to advance (*proficere uidebitur*), though a perfect man was in
the womb. On Isa 7:15 he says that Lk 2:52 was written to prove the truth of the human body, and that the
infant in swaddling clothes had judgment of good and evil; what he guards there is the divine wisdom. On Eccl
2:9 he says that wisdom stood with the Lord in the flesh, and that it stands with him who receives no advance and
is always in its fullness. Alphonsus (*Incarnation*, pp. 281-282), a Doctor of the eighteenth century, says it
outright: "not that he went on every year acquiring a greater knowledge of things", but that "every day as he
advanced in age he manifested more and more his sublime wisdom".

**Augustine: of whom the verse is read.** An earlier round wrote that he does not speak of Lk 2:52. He does. In
*In Io. tract.* 82.4 he says that it is read of Christ *secundum id quod homo est*, and goes on at once to the
grace by which human nature belongs to the person of the Son, a grace that no merits went before. In *De Genesi
ad litteram* X.18 the words are among those said of the Lord because of the form of a servant, or because head
and body are one. Neither place says whether the wisdom grew or was only shown. *De peccatorum meritis* II.48,
which denies to the infant Christ the ignorance of other infants, does not cite the verse; Cornelius brings it
there. It bears on the infant's knowledge, and it is not Augustine's exposition of the advance. The study puts him
on neither side.

**That the humanity advanced, in the Word who did not.** Athanasius (III.52-53) says both that with
the body the manifestation of the Godhead advanced and that "the manhood advanced in Wisdom, transcending
by degrees human nature". Gregory of Nyssa (*C. Eunomium* VI.4) says that the Gospel ascribes increase to the Lord
"in respect of His Humanity". In *Ep.* 17 he sets a limit: the human nature was not made more divine by degrees,
and the increase is written to prove that Christ was truly in our human compound. So he refers the verse to the
manhood and does not say in what the advance in wisdom consisted. Bede's commentary (PL 92:350D) argues from
the verse to a true soul: it could not advance in wisdom *si naturalem intelligentiam ... non
haberet*, against the Manichaeans and the Apollinarists; his homily, just quoted, says in what sense
he takes the advance.

**Cyril: the manhood's advance, and a disclosure.** On whose the advance is, he stands with Athanasius. The soul
advances in wisdom as the body in stature (Προκόπτει δὲ ἡλικίᾳ μέν σῶμα, σοφίᾳ δὲ ψυχή, on 2:40), and "it belongs
to humanity to increase in stature and in wisdom, and, I might add, in grace, intelligence keeping pace with the
measure of the body, and differing according to age" (*Quod unus est Christus*). The last words speak of an
intelligence that differs with age, and the sentence must be quoted to its end. He says it of the law of human nature,
to which the Word submitted when he went "through the laws of his own nature"; what follows at once says how he
submitted, for a wonderful wisdom could have appeared in the infant, and he let the measures of humanity rule him. On
what the advance in wisdom was, he
speaks like those who say that he only showed more. The Word extended the disclosure of his wisdom little by
little (κατὰ βραχὺ τῆς σοφίας τὴν ἔκφανσιν); the advance is "more truly" the growth of wonder in those who saw him
(on 2:52, and on Jn 1:14). The infant could have shown a wonderful wisdom at once, but he let "the measures of
humanity" rule him, and brought it out in step with the body's age. To him belonged both "to know and to seem not
to know", for he was "ignorant of nothing" (against Theodoret). So he stands close to Athanasius, who also says both
things, and the study does not count him for a mind that came to know. The works against the Orientals, Nestorius
and Theodoret, and *Quod unus est Christus*, are read only in extracts: five in English in an editor's notes
(binding 289), with their Greek in the book from which the notes took them (bindings 317-322). Of the work to
the Empresses the whole of chapter 16 was read (binding 323). The Greek bears the English out: he is said τὸ
δοκεῖν πληροῦσθαι σοφίας, to *seem* to be filled with wisdom, because the disclosure of the wisdom within him went
forward with the body's age; to the nature of the Word it belongs always to be perfect and to be wisdom.

**That his human mind advanced: Ambrose.** *De incarnationis dominicae sacramento* 7.71-76 (PL 16:836-838),
read with chapters 4-9. From 62 to 78 he argues against those who say that the Word stood in the place of a
human mind. His inference has these steps (72). The order of the words teaches how to take them: age is put
first (*aetate et sapientia*, in his text), and age is of the body, not of the Godhead; so if he advanced in
a man's age he advanced in a man's wisdom. Wisdom comes from the mind (*a sensu sapientia*). What advances
is changed for the better, and what is divine is not changed. So the mind that advanced was human, and he
took a human mind. He confirms it from Lk 2:40, where what was filled was *nostra sapientia* (73), and from
Isa 8:4, on an infancy that does not know what it has not yet learned (74). He answers that to give Christ
two minds or a twofold wisdom does not divide him (75). He states the advance as real, and he does not say
here that it was only shown. What follows for him is that Christ had a rational soul like ours, without
sin (76). He draws nothing about kinds of knowledge.

He must not be made simpler than he is. In *De fide* V.18, on Mk 13:32, he knows the view that relies on Lk
2:52 to say that Christ as man did not know the day. He gives it as that of others, bolder than himself, and
does not condemn it; his own answer is that Christ said in our person that he did not know, and that there
was nothing of which the Son of God was ignorant. That place is about the last day, not about growing up. In
*Exp. Luc.* II.63 he says that Christ according to the flesh was filled with the wisdom and grace of God.
The study sets these beside one another and does not say that he changed his mind.

**Basil: what he allows and what he holds.** *Ep.* 236.1-2 answers the same question of the last day. Christ says
many things "in the character of man", and no one leaves the bounds of true religion who understands the ignorance
of him who had received all things by the economy "and was advancing with God and man in favour and wisdom". So he
allows an ignorance to be understood of Christ as man, and uses the words of Lk 2:52 to say so. That is not his own
answer. His own is that the Son is not counted with the servants in ignorance, and that in Mark he means
that he has his knowledge from the Father. He does not say that the child came to know what he had not known. On Ps
44:3 he refers the advance to the human nature in one clause (*Hom. in Ps.* 44.4-5).

**Athanasius and Gregory of Nazianzus on the last day.** Basil is not alone. The earlier rounds did not record that
both of these refer the ignorance of Mk 13:32 to the manhood: Athanasius (III.43, 45-46), since to be ignorant is the
property of human nature, and Gregory (*Or.* 30.15), who says that he "knows as God, and knows not as Man". Gregory
adds the same second answer as Basil, that the Son has the knowledge from the Father (30.16). Neither cites Lk 2:52
there. Gregory therefore stands among those who say that the wisdom was only shown, and also refers an ignorance to
the manhood; the study may not use the one place to hide the other. Newman discusses this in two notes. Note 8 on
III.43 (p. 417) says that Christ was not ignorant even in his human nature, a view that the Church received only after
Athanasius's day; it quotes Gregory the Great, *Ep.* X.39, and observes that other eminent Fathers "seem to impute
ignorance to our Lord as man", as Athanasius does here. Note 2 on III.45 (p. 418) asks whether an ignorance in fact is meant or only
what belongs to human nature in itself, and finds that Athanasius's expressions favour an ignorance professed and not
real. That is an editor's judgment.

**What his editors say.** The Maurists' note on 7.71 (PL 16:835-836) reports three judgments: Peter Lombard,
who thought the doctrine foreign to the other Fathers unless it be taken of an outward progress; Estius and
others, whom that did not satisfy; and Petavius (*De incarnatione* XI.2), who holds that the Fathers are not
of one mind and that Ambrose seems more than all the rest to affirm a real advance. The editors decline to
follow Petavius because of *De fide* V.18; they suggest that Ambrose may argue here on an opinion not his
own, or may mean an experimental knowledge that no ignorance went before; and they add that he and other
Fathers thought it enough, to prove the human soul, to show some advance in it from Scripture. These are the
editors' judgments. Lombard and Estius were not read, and Petavius only where editors quote him (section 10).

**Beside Bede.** Bede's commentary, above, takes the same step from the advance to a true soul, against the
Apollinarists among others. The likeness is in the argument. Bede's homily adds that Christ was made no
wiser by time; nothing of the kind stands in Ambrose's chapter.

**That his mind truly acquired knowledge: Aquinas.** Aquinas (*ST* III q.12 a.2): infused and beatific
knowledge were perfect from the beginning and did not grow. But it would be unfitting that a natural
act of the human mind, the drawing of ideas from what the senses give, should be lacking to Christ;
so he had acquired knowledge, and it grew: *secundum hanc scientiam Christus non a principio scivit
omnia, sed paulatim et post aliquod tempus*. It was *semper perfecta secundum tempus*, always perfect
for its time (ad 2). He records the other opinion, by which only experience grew, as one held by some
and once by himself: *ut quibusdam videtur, et mihi aliquando visum est*. His sed contra rests this side on
Ambrose: *Et Ambrosius dicit quod proficiebat secundum sapientiam humanam*. That sums up 7.72 and is not a
sentence of it; the English Dominicans give the place, *De Incar. Dom.* vii. The next sentence, that human
wisdom is acquired by the light of the agent intellect, is Aquinas's own.

What he takes and what he leaves can be told apart. In q.9 a.1 he quotes the same chapter (71) for a created
knowledge in Christ. But of Isa 8:4, on which Ambrose says that infancy *quod adhuc non didicit, ignorat*,
Aquinas says that it is not to be understood as if Christ had ever been man and had not known (q.15 a.3 ad
3), and he denies all ignorance in him (q.15 a.3). He does not name Ambrose there.

He also takes up the opposite argument by name. The article's third objection is John of Damascus: those
who say that Christ received an addition of wisdom do not honour the union. Aquinas answers (ad 3) that
this is said against an addition to his knowledge *simpliciter*, of any kind whatever, and above all to the
infused, which comes from the union; it does not touch the growth of a knowledge that comes from a natural
cause. Of wisdom and grace as habits he had already said that Christ did not advance in them but did more
perfect works with age, *ut se verum hominem demonstraret* (q.7 a.12 ad 3).

**Where they part.** Gregory of Nazianzus, Bede in his homily and Bernard deny that anything was added to him.
Ambrose affirms that a human mind advanced in him, and Aquinas that there was knowledge he did not have from the
beginning. Cyril and Basil cannot be set wholly on either side, as said above. So there are Fathers on both
sides, and the second side does not begin with Aquinas. The words conflict, and the difference is one of
substance, though not about the Godhead or the fullness of grace. The inferences are three: from the union to a
fullness that admits no addition (John of Damascus); from the advance itself to a human mind, since the divine
cannot change (Ambrose); from the integrity of the human mind to an act of learning (Aquinas). In q.12 a.2
Aquinas replies to John of Damascus and appeals to Ambrose; he names neither Gregory, Bede nor Bernard there.
Cornelius names and sorts the Fathers himself (below). **Editorial:** Aquinas's distinction lets him keep the
first inference for infused knowledge and add a second knowledge of which the others do not speak; that is his
answer, not theirs, and may not be lent to Gregory, Bede, Bernard or John of Damascus, nor to Ambrose, who has
the advance but not the distinction. That Damascene's words leave room for it is Aquinas's judgment.

**Later judgment.** Cornelius a Lapide on Lk 2:52 says that Athanasius and Cyril *videntur* to teach that the
humanity drew greater wisdom from the Word by degrees, says *Verum contrarium docent caeteri Patres*, and then
reads Athanasius and Cyril of manifestation. "The other Fathers" cannot stand as he wrote it. He does not
mention Ambrose on this verse until his last line, which sends the reader to him for moral matter, and
Ambrose's chapter says that the human mind advanced. The Fathers he quotes for the contrary are Gregory of
Nazianzus, Theophylact and Bede, and of these Theophylact was not read at his own locus; he names more, Jerome
and Augustine among them, for a wisdom and grace full from the conception. He himself allows
growth in men's opinion, in the wisdom of experience, and in act. On Isa 7:15 he answers Calvin, who took Lk
2:52 to prove that the infant's soul was for a time without understanding, and says that by experience Christ
learned what he already knew by infused knowledge. On Lk 2:45 he reports two later writers, Euthymius and
Franciscus Lucas, who thought that by experience the Child did not know all the roads, and he leaves it to the
theologians. He is an ecclesiastical writer and his citations are
leads, not the Fathers' words.

**What the Church teaches.** The earlier rounds stopped at the disagreement, as though the Church had not spoken on
it. She has, and two of the texts quote this verse. All were read on 30 December 2026. "Ours" in the last column means
that the study says it in its own words.

| Act | Kind and date | What it teaches here | Rights |
| --- | --- | --- | --- |
| Vigilius, *Inter innumeras sollicitudines*, anathema 4 (DS 419; binding 330) | constitution of a pope, 14 May 553 | It condemns whoever says that the one Jesus Christ, true Son of God and true Son of man, had *futurorum ignorantiam aut diei ultimi iudicii*, and could know only as much as the Godhead, dwelling in him as in another, revealed. | The old Latin is public domain; the web page is restricted and is not copied |
| Gregory the Great, *Ep.* X.39 (binding 329) | letter of a pope and Father, August 600 | Against the Agnoetae: Christ knew the day of judgment *in* the nature of his humanity, though not *from* it. | English of NPNF, public domain; cut as a passage, which may be quoted (28.1) |
| *Lamentabili*, propositions 32-35 (ASS 40:474; bindings 326 and 347) | decree of the Holy Office, 3 July 1907, confirmed by Pius X | It reproves the claims that the Gospels cannot be reconciled with what theologians teach of Christ's consciousness and infallible knowledge (32), that a critic cannot grant him a knowledge without limit (34), and that he was not always conscious of being the Messiah (35). | public domain; read on the page image; quote the Latin from the passage |
| Decree on the knowledge of Christ's soul (AAS 10:282; bindings 325 and 346) | decree of the Holy Office, 5 June 1918, approved by Benedict XV | Three propositions cannot be safely taught: that it is not certain that Christ's soul, while he lived among men, had the knowledge of the blessed; that it cannot be called certain that his soul was ignorant of nothing, but from the beginning knew in the Word all things past, present and future; and that the recent opinion of a limited knowledge is to be received in Catholic schools no less than the older one of a universal knowledge. It does not name Lk 2:52 or an acquired knowledge. | public domain; read on the page image; quote the Latin from the passage |
| Pius XII, *Mystici Corporis* 75 (AAS 35:230; bindings 327 and, in English, 344) | encyclical, 29 June 1943 | From the moment of his conception he had the beatific vision, and in it had all the members of his mystical body present to him. | restricted: cite, ours |
| Pius XII, *Haurietis aquas* 56 (AAS 48:327-328; bindings 328 and, in English, 345) | encyclical, 15 May 1956 | The acts of his human will are lit and guided by a twofold most perfect knowledge, the beatific and the infused. Its note cites *ST* III q.9 aa.1-3; it does not speak of the acquired. | restricted: cite, ours |
| *Catechism* 472-474 (binding 324) | Catechism promulgated by John Paul II, 1992; Latin typical edition 1997 | 472, quoting Lk 2:52: the soul that the Son assumed has a true human knowledge, which could not in itself be unlimited and was exercised in history; for this reason he could increase in wisdom, and would have to inquire about what a man learns only by experience. 473-474: that human knowledge, by its union with the Word and not of itself, knew all that belongs to God, first his Father, and had in full the understanding of the plans that he came to reveal; what he said in this matter that he did not know, he elsewhere said that he was not sent to reveal. For the first of these it cites Gregory the Great's letter, the row above (note 104), and quotes Maximus. | restricted: cite, ours; a brief phrase at most |
| John Paul II, *Novo millennio ineunte* 24 (binding 342) | apostolic letter, 6 January 2001 | Quoting Lk 2:49 and 2:52: at twelve he already shows that he knows a relation to God that is proper to a son. However rightly it may be held that, because of the human condition in which he grew, his human awareness of his own mystery also progressed, there is no doubt that already in his life on earth he knew himself to be the Son of God. | restricted: cite, ours |
| Notification on works of Jon Sobrino, V, no. 8 (binding 343) | Congregation for the Doctrine of the Faith, 26 November 2006 | The incarnate Son has an intimate and immediate knowledge of the Father, a vision that goes beyond the vision of faith; the union and his mission require it. It cites *Mystici Corporis* 75, *Novo millennio ineunte* 26 and *Catechism* 473-474; it does not cite Lk 2:52. | restricted: cite, ours |

*On the fullness* that Gregory of Nazianzus, Bede, Bernard and John of Damascus defend. The decree of 1918, the two
encyclicals and the Notification uphold it: his soul saw the Father from the beginning. The study says this as the
Church's teaching. None of these acts quotes the four on Lk 2:52, and none says that the advance was only a showing.

*On the human mind* that advanced (Ambrose) and learned (Aquinas). The Catechism takes the increase in wisdom of his
true human knowledge, and gives the reason: that knowledge could not in itself be unlimited. So the Church teaches
that there was in him a human knowing that could grow and that asked and learned by experience. That agrees with what
Ambrose concludes, a human mind, and with what Aquinas defends, an act of learning. The Catechism does not name either
for it, and does not use Aquinas's words, "acquired knowledge". Bernard too, elsewhere, grants a knowledge by
experience (*In Cantica* LVI.1). So the study may tell the showing as what those Fathers and Doctors saw in the verse,
and does not offer it as shutting out the growth of which the Catechism speaks. **Editorial:** "in itself" and "by its
union with the Word" in the Catechism, and "in" and "from" the humanity in Gregory the Great, let the fullness and the
growth both stand.

*On the ignorance* that Basil allows, that Athanasius and Gregory of Nazianzus refer to the manhood on Mk 13:32, and
that Ambrose names on Isa 8:4 (*ignorat*). Vigilius and Gregory the Great exclude that Christ was in fact ignorant of
the day; the decree of 1918 does not let it be taught as uncertain that his soul was ignorant of nothing; the
Catechism explains the saying of Mark by what he was not sent to reveal. The study may report the Fathers' words as
theirs, on the question that each answers, and says in the same place what the Church teaches. It may not use them to
teach that Christ was ignorant. Basil's own answer and Ambrose's own answer in *De fide* V.18 agree with the Church's
teaching. **Editorial:** Gregory the Great's distinction shows how the older words can be taken, of what human nature
has of itself. Athanasius comes near it when he calls ignorance a property of human nature; he does not draw the
distinction.

**What the study says.** The Church holds two things together: from the first moment his human soul saw the Father and
had in full the knowledge that his mission required; and his human knowledge was a true one, which could grow and
learn by experience. The Fathers and Doctors differ on how Luke's "advanced in wisdom" is to be explained: as a
showing only, by those who start from the fullness (Gregory of Nazianzus, Bede's homily, Bernard, Alphonsus); as an
advance of the human mind (Ambrose), or as its learning (Aquinas), by those who start from the true human mind. That
is the one point left between them, and none of the acts read decides it by name. The study says once that the
explanation is theirs and gives both. It never puts the words of the Catechism or of a pope into a Father's mouth, nor
a Father's into theirs.

### 8.2 Why Joseph is called "thy father" (Lk 2:48)

Cyril: Mary said it because of the Jews' suspicion, knowing the truth. Chrysostom (*Hom. in Matt.* 3)
likewise: the virgin birth was kept in shadow, and not even the mother dared to tell it. Jerome (*Adv.
Helvidium* 4): the Evangelists follow the common opinion, which guarded Mary's good name. Bede: he is
called father *pro fideli ministerio* (commentary), and was so thought in men's judgment (homily).
Augustine goes further: the fatherhood is real. He is a father *non carne, sed charitate*, the more
firmly as the more chastely, and Christ's answer does not disown him, since the Gospel at once adds
that he was subject to them both (*Sermo* 51.19-21, 30). In *De nuptiis* I.12 he makes the same
argument from the order of the verses, and says that both were parents "of His humility, not of His
sublimity". Schuster, on this Mass, gives a further ground: the eternal Father willed that Joseph
should represent him and exercise a father's authority in his name. All deny natural fatherhood. They
differ on whether the name conceals the truth (Cyril, Chrysostom, Jerome), honours a service (Bede),
states a truth (Augustine) or marks an office held for the Father (Schuster). Origen (context only):
one *ob partum*, the other *ob obsequium*. Bede's words on the service come from Origen, *Hom. in Lev.* 12.4; the
study credits Bede, who made them his own.

**What the Church teaches.** Jesus was conceived of the Virgin by the Holy Spirit, and God alone is his Father
(*Catechism* 496-503; binding 331). Joseph is his "legal father" (*Catechism* 532; binding 332). John Paul II, in the
apostolic exhortation *Redemptoris custos* (15 August 1989; binding 333), teaches that Joseph's fatherhood comes
through his true marriage with Mary (7, where he cites Augustine), that he used a father's lawful authority in the
service of the Child (8), and that in this family "Joseph is the father": not by begetting, yet neither in appearance
only nor as a mere substitute (21). He also calls him the "presumed father" (22), as men thought. So the Church
teaches the true fatherhood that Augustine defends, and what Bede and Schuster say of service and office agrees with
it. What Cyril, Chrysostom and Jerome say of the common opinion explains why the Evangelists and Mary could speak so
before others; the study may not draw from them that the name is empty. The four answers can be given together. The
texts are restricted: cite, and say it in our own words.

### 8.3 Whether Mary is reproved (Lk 2:48-49)

Ambrose: *hic mater arguitur, quia adhuc quae humana sunt exigat*. Bede's commentary: Christ does not
blame their seeking him as a son but makes them lift the eyes of the mind. Cornelius reports
Ambrose's judgment and denies that there was a fault in the mother, and so any true reproof; the words are
*instruentis, consolantis et se excusantis*. But he grants that they have *interrogationem quamdam acriorem,
reprehensioni similem, ut per eam parentes doceat*, as fathers and masters use sharper words to rouse their
children and pupils. Augustine praises her modesty in putting Joseph first; Bernard reads
the same words as the sublimity of a creature who commands God. So Ambrose
and Cornelius differ on how far the words are a reproof. The *Catena* prints an unnamed Greek who also says that the
Lord "reproves Mary" (3.2).

**What the Church teaches.** By the grace of God Mary was free of every personal sin her whole life long (*Catechism*
493; binding 331); the Council of Trent had said that the Church holds this of her by a special privilege (Session VI,
13 January 1547, canon 23; binding 334, Waterworth's English, public domain). Of this scene the *Catechism* says that
Mary and Joseph did not understand the words but accepted them in faith (534; binding 332). So the question whether
there was a sin in her is closed, and Cornelius is right that there was no fault. Ambrose does not say that there was:
his reason is *quia adhuc quae humana sunt exigat*. The study gives his *arguitur* with that reason and does not take
it of a sin. The same holds of Chrysostom's severity at Cana, which the study does not use.

### 8.4 The house of the Lord (Ps 26:4)

**Agreement.** The one thing asked reaches its end in the eternal house: Hilary, *Tract. in Ps.* 121.2-4
(*illam liberam et caelestem Hierusalem*, with Ps 26:4 cited for it); Augustine, *En.* 26 II.6-9 (*ubi
semper manebimus*; *dies vitae aeternae unus dies est sine occasu*) and 83.8 (*possident Jerusalem
coelestem*); Jerome, *In Is.* XV on 54:2 (*Finis enim tabernaculorum, aeternae domus possessio est*, with all
three psalm verses) and *In Zach.* III on 14:16; Bede, *Hom.* I.12 (*in domo ejus aeterna, in coelis*); Bernard, *In Dedicatione* I.6-7 (*domum
... aeternam in coelis*); Aquinas, *Super Ps.* 26 n. 3 (*habitabit in illa in perpetuum*); Bellarmine, Ps 26
expl. 4 (heaven, "not only the true, but even the literal meaning") and Ps 83, title (*cum Patribus*) and
expl. 1-2 (the "many mansions in my Father's house", not "that one of timber"). Athanasius, *Ad Marcellinum* 22, gives the whole of Psalm
83 to those who long for God's house and his eternal tabernacles.

**Disagreement.** Whether one also dwells in the Lord's house in this life.

- One does: Aquinas (below); Cassiodorus, who reads the house as Christ's Church, to be dwelt in all the days of
  one's life; Augustine's first exposition (I.4), which reads the verse as remaining, while in this life,
  among those who hold the unity of the faith. Ambrose sets the psalm's delight in the Church, *imago
  caelestium*, though the psalmist weeps that he is still on earth. Jerome, on Isa 2:2, takes the house of Ps
  26:4 as the Church of the living God. Eusebius (in support) reads it so too.
- Properly, one does not: Augustine's second exposition (II.6) and Bellarmine. Augustine: *Ergo hic
  tabernaculum, ibi domus*; the tent of this pilgrimage is called a house only loosely, *per abusionem
  vicinitatis*. The tent is holy Church (II.12-13). Bellarmine: "while here on earth ... we do not dwell with,
  but rather walk with God; nor do we rest in his house, but in his tent." Jerome, on Isa 54 and Zech 14, has the
  same two words: here we live in tents and hasten to the house.

**Augustine's two expositions.** They differ, and neither may be given as his whole mind on the verse. The
second is the fuller on this question, and he makes its distinction again at *En.* 42.4 (*Tabernaculum
peregrinantium est, domus cohabitantium*) and 41.9 (in the tent is found the way to the house). So
Bellarmine, in denying a dwelling here, does not part from Augustine but agrees with his second exposition.
In the passage read he names Augustine for the heavenly house only, and that is all that may be said of his
debt.

**Jerome's places.** They too stand on both sides, and he may not be cited for one alone. In none of them does he
comment on the psalm itself; he quotes it on Isaiah and Zechariah. He distinguishes tent and house as Augustine
does, and neither names the other there. The texts are machine-read.

**The *Expositiones*.** The exposition printed under Athanasius's name divides the two verses of Psalm 83
that this Mass uses: the tabernacles of 83:2 are the churches in each place, the house of 83:5 is the
heavenly one. The letter to Marcellinus calls the tabernacles eternal. The two works must not be cited as
one witness.

**Aquinas's answer.** He holds both. The words can be understood of the Church militant and of the Church
triumphant, *quia haec domus via est ad illam et porta ejus*. One dwells in God's house now by faith,
charity and the likeness of good works, and leaves it by sin, schism or heresy; whoever dwells in it to the
end will dwell in the other for ever. Bellarmine, who wrote later, denies the first half and does not name
him in the passage read. The two Doctors differ, and the study says so. The difference is partly in the use
of a word: on Ps 29 (n. 1) Aquinas himself calls the present Church the tent of those who fight and gives
the name of house to those at rest, and Augustine allows the looser use. That observation is the editor's.
None of the three says it of the others.

**Bede's relation of the two.** Bede asks for the eternal house and makes the Church's house the
practice of that desire: whoever wishes to dwell there must show it beforehand here, *frequentando
videlicet Ecclesiae limina*. He does not say that the Church on earth is the house asked for. This is a
Father's own account and may be credited to him; it does not remove Bellarmine's denial. Bellarmine
also rejects the reading of the house "where the ark of the covenant lay", which he attributes to
"some". Theodoret holds something close to it: David asks to attend the divine temple always, and was
heard, for he brought back the ark and pitched a tabernacle. On Ps 83:5 he says that the exiles in
Babylon, as a type, called those near the temple blessed, and that we in truth envy those who
constantly attend on God. He is an ecclesiastical writer, censured for other writings, and is named
here only so that the literal reading has its defender.

**What the Church teaches.** The Second Vatican Council, in the dogmatic constitution *Lumen gentium* 6 (21 November
1964; binding 338), which the *Catechism* repeats (756; binding 340), lists "the house of God", in which his
family dwells, among the names of the Church on earth, with the dwelling-place of God among men and the holy temple,
and says that this temple is compared with the New Jerusalem. So the Church now is rightly called God's house, as
Aquinas, Cassiodorus, Jerome on Isa 2:2 and Augustine's first exposition say. Augustine's second exposition and
Bellarmine keep the word for the house where we shall remain always; that is a distinction in the use of the word, for
Augustine himself allows the looser use. Neither text expounds Ps 26:4, and the study does not say that the Council
judged between them.

### 8.5 Of whom Isaiah speaks (Isa 45:15)

Jerome rejects the reading of Cyrus and reads Christ; Cyril reads the nations' confession of the
incarnate Son. Cornelius names later commentators (Alvarez, Pintus, Sanchez) who read the words of God
working unseen through Cyrus, gives that reading its place as the image, and prefers Christ as the
proper sense. Hilary, against the Arians, reads the verse of God the Son. Aquinas's literal commentary
leaves open whether those who come over are Cyrus's subjects or Christ's. Eusebius keeps Cyrus, or Zerubbabel,
for the history of 45:13 and gives the nations of 45:14 to Christ. Ambrose (*De fide* I.3) reads "In Thee is
God" of the Father's being in the Son. Ambrosiaster takes the confession of the
Son, who always appeared while who he was lay hidden. Schuster, on this Mass,
applies it to the hidden life at Nazareth. A question of the letter; reading 3 follows Jerome and says
so. All of them confess the Godhead of the Son. The Denzinger page at binding 330 was searched for *absconditus* and
for Is 45, and has no use of 45:15; the acts of the Church need not be brought in here.

### 8.6 Other points of doctrine that the texts touch

- **How far a child's obedience goes (Lk 2:51).** The *Catechism* teaches that Jesus' obedience to his mother and his
  legal father fulfilled the fourth commandment, was the image in time of his obedience as Son to his Father,
  announced the obedience of Holy Thursday, and began to restore what Adam's disobedience had destroyed (532; binding
  332). A child living at home obeys in what is for his good or the family's; he must not obey what he is convinced in
  conscience is morally wrong; obedience ceases with his emancipation, and respect never does (2217; binding 336). The
  ties of family are important but not absolute: the first calling of a Christian is to follow Jesus (2232-2233;
  binding 341). So Chrysostom's rule and Bernard's remark on religious, in reading 1, agree with what the Church
  teaches, and so does Ambrose, that the subjection was no weakness. The study may say so in one sentence.
- **Mary's perpetual virginity, and "his brethren".** The Church confesses Mary ever virgin, and has always understood
  the "brothers" of Jesus as near relations and not as other children of hers (*Catechism* 499-501; binding 331). No
  witness of this record disputes it, and Bede says *semper virgo* on Lk 2:22. The appointed texts do not name the
  brethren. Mt 12:48, which Chrysostom sets beside Lk 2:51, belongs to the scene where his mother and his brethren
  stand outside; if the study tells that scene, it says this.
- **Marriage and the husband's headship.** The Epistle ends at Col 3:17, before the verse on wives and husbands
  (3:18). The one place in the readings that touches it is Augustine's praise of Mary for naming her husband first
  (reading 2). Pius XI teaches an order of love in the household, in which the husband is the head and the wife the
  heart; it takes nothing from her freedom and dignity as a person and does not bind her to every request, and its
  degree and manner vary with persons, places and times (encyclical *Casti connubii* 26-29, 31 December 1930; binding
  339). The *Catechism* says that the members of the family are equal in dignity (2203; binding 335) and that husband
  and wife are subject to one another out of reverence for Christ (1642; binding 337). The study gives Augustine's
  words as praise of Mary's modesty, and draws no rule of rank from them.
- **The household as a church.** Reading 1 and the Collect speak of the family formed by these examples. The Church
  calls the Christian family a "domestic church" (*Catechism* 2204; binding 335). It may be cited; no author of the
  record says it of this Mass.
- **The Church as Christ's body (Col 3:15).** Schuster's "one single mystical body" is the only use made of it, and no
  authors differ on it. Nothing further is needed.

## 9. Chronology inspected

research/chronology.toml was generated on 16 December 2026 and is current with the corpus on 30
December 2026 (`tools/tpt proper-chronology record --check`, exit 0; `annotations --presentation
orientation-v4 --check`, exit 0). chronology-annotations.tex was regenerated on 23 December 2026
(`annotations --presentation orientation-v4 --write`): the composition rows for Luke now name Achaia,
"according to an ancient preface", with the place uncertain. Every row was read against its passage:

- **Introit**, Prov 23:24-25: the final formation of Proverbs after the Exile; no Solomonic
  attribution is given for these verses, which belong to the "words of the wise" (22:17-24:22).
- **Introit verse and Gradual verse**, Ps 83:2-3 and 83:5: the Korahite collection (the title is
  *pro torcularibus filiis Core*), with the corpus's range; the historical setting is unresolved.
- **Gradual**, Ps 26:4: traditional attribution to David's reign (the title *Psalmus David,
  priusquam liniretur*), a critical composition bound before c. 165 B.C., and an unresolved
  setting.
- **Alleluia**, Isa 45:15: Isaiah's traditional era and the critical exile-period oracle.
- **Epistle**, Col 3:12-17: composition, Rome traditionally.
- **Gospel**, Lk 2:42-51: the Finding in the Temple; Lk 2:52 is a separate row, "Date
  unresolved".
- **Offertory**, Lk 2:22: the Presentation, forty days after the birth.
- **Communion**, Lk 2:51: the Finding, with the return to Nazareth.
- No row exists for the Tract or the paschal Alleluia, which are not said on this date. Every
  verse said on this date has a row, including each verse that a chant joins (Prov 23:24 with
  23:25; Ps 26:4 with Ps 83:5).

## 10. Negative results and unresolved leads

- Theophylact (Lk 2:40 and 2:52) and Basil, *Const. monast.* 4 (Lk 2:51): held only as extracts in the *Catena
  aurea* (bindings 197 and 301) and in Cornelius, not at their own loci. Theophylact's commentary on Luke and Basil's
  *Constitutiones* are not in the library. They support nothing here. Gregory of Nyssa's extract is from *In
  Cant.* 3 and has been read there (3.2). Gregory of Nazianzus and Bernard, *In
  Cantica* XIX, once in this list, are now read at their own loci.
- Theophylact on Colossians: not read. Augustine's *Quaestiones evangeliorum* were searched by word for these
  verses, both books in Latin, with no hit. Origen's *Hom.* 14, once in this list, is now read.
- **What the bound texts cite on the consequential difficulties.** In the third round the authorities named on
  these difficulties by Aquinas, Cornelius, Bellarmine and the *Catena* were gone through one by one. Those
  that the library holds, or that Migne gave, were read (21.2). The works listed here are not held, and no page of
  them was fetched. The fourth round wrote that the library has no text of them at all; that was false of the first
  group. The fifth round of source registration did fetch pages: those of Bruce's book with Cyril's extracts, and
  the text of Cyril to the Empresses (section 26). Nothing here rests on any of them but Cyril's extracts, and the
  study names the rest only as the text that quotes or names them does.
  - *On Lk 2:52, held as extracts in other books:* Cyril, *Thesaurus* X.7 (the *Catena*, 3.2) and its 28th assertion
    (Bruce's Greek, read on the page image and not kept here; 3.2), and his answer to the
    Orientals on the fourth anathema (NPNF II.14; 8.1); Theophylact (the *Catena*, on 2:40 and 2:52); Petavius, *De
    incarnatione* XI.2, on Amphilochius (the note in PL 57 to a homily printed as Maximus of Turin's), and XI.3
    (Newman's note on Athanasius III.52), both a few lines.
  - *On Lk 2:52, only named or reported:* from Cornelius, Euthymius, Suarez and Vasquez on *ST* III q.7 a.12, and
    Toletus. From Ambrose's editors, Peter Lombard, *Sent.* III (the edition of 1981, Books III and IV, is
    registered, but its scan is restricted and not here; two passages of Book IV are held); Estius; Epiphanius, *Haer.*
    77.26, who by Newman's note "speaks of Him as growing in wisdom as man"; Theodoret, *Haer. fab.* V.13 (context at
    most). From Aquinas's own words *mihi aliquando visum est*: his earlier opinion, for which he gives no place
    (his *Scriptum* on *Sent.* III is not held).
  - On Lk 2:48-49: Jansenius and Maldonatus, from Cornelius; the unnamed Greek expositor, from the *Catena*.
  - On Isa 45:15, from Cornelius: Procopius; Theodoret on Isaiah (context at most); Eusebius, *Dem. ev.* V.4;
    Epiphanius, *Haer.* 57; Athanasius, *De assumptione hominis*, so called; Alvarez, Pintus, Sanchez,
    Vatablus and Forerius. He cites also Cyril on John V.2, and warns that the book as he had it was
    Clichtove's restoration. The Greek held for Jn 7:25-29 was searched for Isaiah's name and for the
    words of 45:15: it names Isaiah for 53:8, and the words of 45:15 were not found.
  - On Ps 26:4 and Ps 83, Bellarmine names Augustine, who is read, and "some"; and on the title and opening of Ps
    83 he appeals to the Fathers together, *cum Patribus*, and for the plural "tabernacles" to Theodoret, who is
    read. An earlier round wrote that he names only Augustine. Aquinas names Augustine and Gregory for the soul's
    desire, not for what the house is.
- Schuster is the one witness read who comments on the Collect, the Secret and the Postcommunion, and
  the one commentator read on this Mass. None read remarks on the change from *Deus* to *Rex* in the
  Alleluia. These are statements about the witnesses named in 3.1 and section 6, not about all literature.
- John Paul II's exhortation *Redemptoris custos* on Saint Joseph, once in this list as not fetched, was read in run
  `3ce678a2dc28bca0` and is used in 8.2.
- Acts of the Church on Christ's human knowledge: 8.1 lists those read. The Denzinger page at binding 330 was searched
  by word for ignorance, the last day, the Agnoetae and the knowledge of Christ's soul. It names Themistius, from whom
  the Agnoetae were also called (the note at *Ep.* X.35 in NPNF II.13), among the heretics condemned by the Lateran
  synod of 649 (canon 18, DS 519), without saying for what; nothing is rested on that. The reply that Gregory the
  Great promised to the deacon Anatolius, who had asked whether Wisdom took our ignorance on himself, was not looked
  for.
- Anthony of Padua: the passages held are from sermons for the Sundays after Pentecost, and none of the words of
  this Gospel was found in them. The hosted text of his other sermons, and Spilsbury's English, are registered
  without their bytes and were not searched; nothing is claimed of them. The same holds of Alphonsus's *Sermoni
  compendiati* (6.3). Sicard's reason for the Gospel, promised "inferius", was
  not read in research; the source-registration stage read it in V.10 (section 6).
- The text of the Mass approved in 1893 was not found in the held *Acta*: its opening words were searched
  for in ASS 25 and 26 and AAS 13. The acts that instituted and extended the feast are in section 6.2.
- The Gospel's Lk 2:52 has no dated event in the chronology corpus.

## 11. Shared-record defects, reported and not repaired

- Bede's *In Proverbia*, reported here before as having no work record, now has one
  (`work.bede.in-proverbia-salomonis-libri-iii`), with a verified passage at 23:25. The defect is gone.
- Lasance 1945: the registered scan, of a printing of about 1955-56, lacks printed p. 191, so its PDF offset is +1 at
  pp. 178-182 and 0 from p. 192. The registered 1946 printing is a second witness to the same edition.
- `src/sources/commentary/formulary-loci.yaml` has no locus for Schuster III, pp. 330-336, so the
  `formulary` query lists none for this Mass. That locus is wanted.
- The observations in research/context.md about the Latin ledger's boilerplate, the finding aid's
  "registry 44" and "coelestibus", and its lack of the conditional chants stand.

## 12. Evidence bounds

- Every quotation of the Missal is from the 1962 page images; Mame and Lasance were read on page images. The
  Bede passages (PL 92 and PL 91) were read on page images, and so were Schuster's third volume, pp.
  330-336, the four places of Bernard's sermons in PL 183 that section 17 adds, and Bernard, *In
  Dedicatione* II.4, and Honorius's two chapters, which section 19 adds, and the places of Bernard, Alphonsus,
  Chrysostom, Gregory, Ambrose and Jerome that section 24 names. Rupert, Sicard, Durandus,
  Schuster's first volume and Guéranger were read in OCR or machine text only and are quoted short.
- Library passages marked verified in their own records (Ambrose, Cyril, Origen, Bernard,
  Jerome, Chrysostom, Aquinas, Bellarmine, Cornelius) were read in their registered text; this
  stage did not re-collate them against page images.
- The Augustine Latin is the Migne text in registered Wikisource artifacts (Ps 26 in part 3, Ps 83 in part
  9, Ps 41 and 42 in part 5). The source-registration stage cut En. 26 I.4, II.7-9 and 83.5, 83.6, 83.7 and
  83.8 from those bytes as verified passages (section 13); they are digital transcriptions, not collated
  with page images of Migne. En. 26 II.6 and II.10-13 and En. 41.9 were read in the same way in the second
  round and are now cut too (section 20.1).
- Bede's homily and Augustine's *Sermo* 51 were read in the registered OCR of PL 94 and PL 38, and every phrase quoted
  from them was corrected against page images of the same scans (section 16.2). The homily and *Sermo* 51.16-21 and 30
  are now transcribed whole from those images (section 18.1). Athanasius and John of Damascus were read in the NPNF
  English only. Athanasius III.51-53 is now transcribed from the page images; the page-break notes there were not
  used. Hilary, Gregory of Nazianzus, Jerome against Helvidius, Ambrose *De fide* and Augustine *De nuptiis* were
  likewise read in the NPNF English only, and so were Basil's Letter 236 and Cyril's extracts on the fourth anathema.
  Cassiodorus was read in a web transcription that names no printed edition. So also Gregory of
  Nazianzus, *Or.* 30, in the NPNF English only. Athanasius III.43 and 45-46 are now transcribed from the page images.
  Gregory the Great, *Ep.* X.39, was read in the NPNF English and beside the Latin extracts of DS 474-476.
- Acts of the Church: the decrees of 1907 and 1918 were read on page images of the *Acta* (28.2); the two encyclicals of
  Pius XII in the Latin of the *Acta* (text of the PDF) and in the Vatican's English, whose paragraph numbers the
  *Acta* do not have; the Catechism, *Redemptoris custos*, *Lumen gentium* and *Casti connubii* in the Vatican's English only; Trent
  in Waterworth's English; Vigilius in the Latin of a web Denzinger, not in a printed edition.
- The Greek of Chrysostom, Cyril and the *Expositiones* is the library's registered text, which has
  OCR faults; what is reported in English from them is this record's own reading of the Greek.
- The negative statements of section 10 are bounded by the holdings named in section 3.1, the
  discover runs of 16, 23 and 30 December 2026 and the word searches named.

## 13. Source registration

Source-registration stage (iteration 0) of the first run, `cc7705b5ed2c972f`, 16 December 2026. The counts in this
section are those of that day and are kept as history; the file has grown since (section 27.5).
research/source-dispositions.toml then said what became of every binding in 57 rows over 53 bindings: 32 rows (29
bindings) admitted to the commentary library, 11 rows (10 bindings) deferred with their missing criteria, and 14 not
commentary (the Missals, Lasance, the Douay text and the numbering table).

### 13.1 Registered at this stage

- **Augustine's Latin.** Six passages were cut from the two tracked Wikisource transcriptions of
  Migne that research read, after their SHA-256 was recomputed and matched, each an exact copy of
  the transcription's words and marked verified against those bytes (not against page images):

  | Passage (edition) | Locus | Canonical extent | English linked |
  | --- | --- | --- | --- |
  | 83-5 (part 9, PL 37) | 83.5 | Ps 83:2 | Oxford 83.5-6, excerpt |
  | 83-6 (part 9) | 83.6 | Ps 83:3 | Oxford 83.5-6, excerpt |
  | 83-7 (part 9) | 83.7 | Ps 83:3-4 | Oxford 83.7, excerpt |
  | 83-8 (part 9) | 83.8 | Ps 83:5 | Oxford 83.8, excerpt |
  | 26-enarratio-i-4 (part 3, PL 36) | 26.4 | Ps 26:4 | NPNF English 26.1-4, whole |
  | 26-enarratio-ii-7-9 (part 3) | 26.7-9 | Ps 26:4 | none: the NPNF English carries Enarratio I only |

  [30 December 2026: the Oxford volume of 1847 prints Enarratio II in English, and its sections 7-9 are now
  linked (section 20.2).]

  Each has its Scripture edge in `src/sources/commentary/fragment-loci/Ps.yaml`, the extent taken
  from the printing's verse heading and lemma (section 6 is headed *vers. 3, 4* but expounds only
  the first half of 83:3; section 7 continues that block). Supporting citations, Ps 83:5 in En.
  26 II.7 among them, take no edge. No composition year is established for either enarratio.
- **Bindings.** Binding 45 (the *Catena aurea*) was a lead in role but read in OCR; its role is
  now context. Binding 49 adds Sicard's *Mitrale* V.10 (section 6). Bindings 35 and 36 now say
  which passages were cut. Binding 53 is new: Bellarmine's Ps 83 explanation 3, which section 4
  lists as context and research had not bound.

### 13.2 Already in the library

Every passage record that research bound (Ambrose, Cyril on Luke and Isaiah, Origen, Aquinas,
Bernard, Jerome, Chrysostom, Augustine in English, Bellarmine and Cornelius) is verified and
already has its Scripture edge; the disposition rows name them. Origen's rows are admitted to the
library without changing his role here, which is context only.

### 13.3 Deferred

| Witness | Extent held as candidate | Missing |
| --- | --- | --- |
| Bede, *In Luc.* I (PL 92 scan, cols. 348D-350D) | Luke 2:42-52 | checked transcription, passage records |
| Bede, *In Prov.* II (PL 91 scan, col. 1007) | Prov 23:25 | work record, container entry, checked transcription, passage record |
| *Catena aurea* in Luke (Oxford English OCR) | Luke 2:41-52 | page-image collation [30 December 2026: passages 02-42-50 and 02-51-52 are now held, bindings 196 and 197; the whole is still not compared with the scan] |
| Alphonsus, Meditation XII of the Octave (p. 266) | not established | Scripture extent |
| Rupert, *De div. off.* III.24 | Luke 2:49 | checked transcription, passage record |
| Rupert, *De div. off.* V.18 | not established | Scripture extent, checked transcription, passage record |
| Honorius, *Gemma animae* III.22 | Luke 2:42 | checked transcription, passage record |
| Sicard, *Mitrale* V.9-10 | Luke 2:42; 2:49 | checked transcription, passage record |
| Durandus, *Rationale* VI.18 | Luke 2:40; 2:48-49; 2:51 | checked transcription, passage record |
| Guéranger, *The Liturgical Year*, pp. 159-162 | Luke 2:42-52 | checked transcription, passage record |
| Schuster, *The Sacramentary* I, pp. 405-407 | Luke 2:41-52 | checked transcription, passage record |

Bede on Prov 23:25 was re-read on the research crop of PL 91 col. 1007: the comment stands under the
lemma *Gaudeat pater tuus, et mater tua, etc.* and is followed by *Cui vae?* (23:29). It has since been
registered from another text (section 11). Rupert V.18 is an allegory of the chrism ampulla that names
the flight into Egypt, the carrying to the temple and the subjection to the parents as instances; it
expounds no pericope. Alphonsus's meditation is already a verified passage of its artifact, without an
edge; its page-266 sentence is footnoted to Luke 2:51 beside Phil 2:7. Neither extent is inferred from
this Mass.

### 13.4 Rights and text control

- **Chrysostom on Colossians.** The bound passages are cut from the tracked CCEL text of NPNF
  I.13, which CCEL labels "Rights: Public Domain" and whose header names T. & T. Clark as its
  print basis. It is the CCEL text of the printing, not a New Advent revision, so its English may
  be quoted at length.
- **The chants' English** is Lasance 1945 (the scan of about 1955-56, section 2), pp. 178-182, ordinary numbered pages
  outside the excluded ranges of `lasance-new-roman-missal-rights-v1.toml`. When this section was written the chants
  had no rows in `roman-1962-proper-translations-v1.toml` or in `roman-1962-proper-latin-provenance-v1.toml`. Since 23
  December 2026 both ledgers have a row for each of the five chants (section 2). The Epistle, the Gospel and the
  conditional chants still have none in either; their evidence is propers/verified.md.

### 13.5 Reported, not repaired

- Bede's *In Proverbia* then had no work record; it has one now (section 11).
- The 1962 facsimile and the Lasance scan carry `rights_status = "unresolved"` at artifact level;
  the Bede PL 92 and PL 91 scans are remote. Their storage was set at registration and is not
  changed here, since editing an artifact moves every binding pinned above it.

## 14. The rubric behind the Gloria

### 14.4 The Breviary rule behind the Gloria

research/context.md asked research to cite, from the 1960 *Acta*, the Breviary rule behind RGMR
431 a. It is *Rubricae generales Breviarii* n. 237 c (AAS 52, 1960, p. 637): *Hymnus Te Deum
dicitur ad Matutinum, post ultimam lectionem, loco noni vel tertii responsorii: ... c) in omnibus
festis*. It was read in the registered verified passage
`passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rgbr-237`, cut from
a checked transcription and verified on the microfilm page images; this stage did not re-read the
page image. It is bound as binding 54 (textual control). With RGMR 431 a as recorded in
research/context.md, the study may say that the Gloria is said because this is a feast, whose
Office has the *Te Deum* at Matins. RGMR 431 a itself was confirmed in the 1962 Missal's text by
the resolve-context stage, not re-read here.

## 15. Dispositions carried from 16 December 2026

research/source-dispositions.toml then had 58 rows over 54 bindings: 32 rows (29 bindings) admitted,
11 rows (10 bindings) deferred, and 15 not commentary (the Missals, Lasance, the Douay text, the
numbering table and the Breviary rubric of 14.4). Bede's *In Luc.* loci (348D on 2:42; 349A on
2:42-43; 350D on 2:52) lie within the deferred row's columns.

## 16. Research of 23 December 2026

### 16.1 What was read and changed

The earlier record was read whole against its bindings. Two things in it were wrong. Section 8.1 had found
no contradiction on Lk 2:52; Bede's homily, Bernard II.10 and the corpus of Aquinas's article, none of which
it had read, show one. It also said that no author joins the Gospel's temple to the psalms' house; Bede's
homily does. One quotation of Chrysostom (*Hom. in Col.* 9) had a word his translator does not print and was
corrected. Augustine's *Sermo* 51, listed before as not held, is in the PL 38 volume that the library holds,
and is now read. Most of the witnesses that the earlier record listed as held and unread were read; section
3.1 names those that still are not. Forty-four bindings were added (55-98) and binding 16 re-pinned.

### 16.2 For source registration

Each file below was fetched on 23 December 2026 and hashed; the bytes are kept outside the
repository for registration. All are public-domain printings except as noted.

| Witness | URL | Leaf and columns | Bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| Bede, *Hom.* I.12 | https://archive.org/download/patrologiaecursu0094mign/page/n37_w1800.jpg | n37, PL 94:63-64 | 1,205,902 | bcdd84db4a2ddc1e5edf4b75e54e59fe7a25596f48d132fc6841f5bac6373352 |
| | https://archive.org/download/patrologiaecursu0094mign/page/n38_w1800.jpg | n38, PL 94:65-66 | 1,172,205 | fdeae8ca5966b803f50b894748f4c9c38e24cd36fd3dd1b5fca00197e9a6b68c |
| | https://archive.org/download/patrologiaecursu0094mign/page/n39_w1800.jpg | n39, PL 94:67-68 | 1,164,213 | d41fe8c272cdffaebf02377262b21867bdc5f07f9dd43374b3af0e8ddc688b2c |
| Augustine, *Sermo* 51.16-17 | https://archive.org/download/patrologiae_cursus_completus_lat_vol_038/page/n177_w1800.jpg | n177, PL 38:341-342 | 1,243,420 | 2ec3f464c6f02c6d40374ccfba3202d5b4bf2cb57a5a1cfbdf39bb6183504534 |
| 51.17-21 | https://archive.org/download/patrologiae_cursus_completus_lat_vol_038/page/n178_w1800.jpg | n178, PL 38:343-344 | 1,194,453 | 7624ac9bab6081da395be0345de5495486a7cccdce043cd53ceb27e1a7249e7f |
| 51.30 | https://archive.org/download/patrologiae_cursus_completus_lat_vol_038/page/n181_w1800.jpg | n181, PL 38:349-350 | 1,220,215 | 8396a64636ef292e320e5a92eccfb973cdb8933954530ff088f984e3ce528610 |
| | https://archive.org/download/patrologiae_cursus_completus_lat_vol_038/page/n182_w1800.jpg | n182, PL 38:351-352 | 1,211,007 | b6f5a7b18443e77a5bf4ddadf4b6b3cf47fae50a6ff95a488724a34d6d84cd63 |
| Cassiodorus on Ps 26 | https://www.monumenta.ch/latein/text.php?domain=&hide_apparatus=0&inframe=1&lang=0&level=4&links=1&rumpfid=Cassiodorus%2C+Expositio+in+Psalterium%2C+1%2C+++26&tabelle=Cassiodorus&translation_links=1 | whole psalm | 65,675 | 4a1f38aa458652a2234cd390df28e1ee03f2a2f3f5158dbf77b69d7b2994d329 |
| Cassiodorus on Ps 83 | https://www.monumenta.ch/latein/text.php?domain=&hide_apparatus=0&inframe=1&lang=0&level=4&links=1&rumpfid=Cassiodorus%2C+Expositio+in+Psalterium%2C+2%2C+++83&tabelle=Cassiodorus&translation_links=1 | whole psalm | 55,613 | 2487cec736fa8e2788e380840d344374e7152f38ac4da3e743f0724c16a4ed84 |

- **Bede.** Register the three leaves under the edition of the held PL 94 OCR, cut the homily (or its
  quoted sections) as checked passages with an edge to Lk 2:42-52, and bind them beside binding 55.
- **Augustine.** Register the four leaves under `edition.augustine.sermo-51.1845-migne-pl38`, which now
  exists with leaves n175 and n176 and a checked text of 51.9-10. Cut 51.16-21 and 51.30, with an edge
  to Lk 2:48-51, and bind them as direct witnesses; binding 56 can only be context, since its record
  belongs to *Sermo* 185. The English of 51.16-21 and 51.26-30 is already cut (section 17.3).
- **Cassiodorus. Decision of 30 December 2026: register him, do not drop him.** He expounds all three
  psalm verses of this Mass, and the pages are the host's delivery of a Latin text by the route already
  registered for other psalms of the same work, so the same terms can be used: the HTML remote, with
  metadata only, and a derivative of the Latin alone. Cut Ps 26:4, Ps 83:2-3 and Ps 83:5. The host names no
  printed edition, which the record should say. He is an ecclesiastical writer and supports reading 4 only.
  Until a passage is bound the study may not quote him, and reading 4 stands without him.
- **Athanasius III.51-53 and John of Damascus III.22** are bound at their volumes' artifacts
  (bindings 58 and 59); checked passages with an edge to Lk 2:52 are wanted.

### 16.3 Reported, not repaired

- `src/sources/inventories/author-standing-v1.toml` has no row for John of Damascus (checked again on 30
  December 2026). He therefore carries no reading here.
- Of 13.5, the scan-level rights statuses stand.

The registrations asked for in 16.2 were made on 30 December 2026, except that of John of Damascus (section 18).

The nine files of 16.2 were fetched again on 30 December 2026 (HTTP 200 each); every size and SHA-256 is the
one in the table.

## 17. Research of 30 December 2026

### 17.1 What was wrong in the record and is corrected

- That no commentator comments on this Mass, or on its Collect, Secret and Postcommunion, and that no
  witness applies the Introit to Mary and Joseph. Schuster's third volume does all of these (6.1,
  section 4).
- That nothing states when the feast was instituted or extended. Four acts do (6.2).
- That no author on Lk 2:52 names another. Aquinas names John of Damascus and answers him, and Cornelius
  names and sorts the Fathers (8.1).
- That no witness read defends the literal, earthly house of Ps 26:4. Theodoret does (8.4).
- That the chants have no rows in the two shared ledgers, and that Bede's *In Proverbia* has no work record
  (sections 2, 11, 13).

The six findings of the review recorded in evaluations/blocking-findings-v1.toml were checked at the bound
passages: Cyril on Lk 2:40 and 2:52 with Bede (8.1), Bellarmine and Augustine on the house (8.4),
Chrysostom on Col 3:12-15, the credits for the first showing and for *humilitas absque exemplo*, Bede on
Prov 23:25, and the rule of the *Te Deum* (14.4). All six stand repaired. [Corrected in the second round: the
one on Augustine and the house did not. It gave the second exposition without section 6 (19.1).]

### 17.2 What was added

New witnesses: Augustine, *De nuptiis* I.12; Ambrose, *De fide* V.14; Hilary, *De Trinitate* IV-V;
Gregory of Nazianzus, *Or.* 43.38; Jerome, *Adv. Helvidium* 4; Bede on Lk 2:22; Cyril's sermon 3;
Bernard's sermons *In Circumcisione* III, *In Cantica* XIX and *In Dedicatione* I and IV; Aquinas on Ps
26 and Isa 45 and two more places of the *Summa*; Theodoret on Ps 26 and 83 (context); Leo XIII
(context); and Schuster on this Mass. Section 7.1 compares the Latin with the Greek, the Hebrew and the
Douay. Bindings 99-129 were added at the end of research/source-bindings.toml. Of those before them
only the context note of binding 18 was changed, because it denied a work record that now exists; no
text or fingerprint had moved.

### 17.3 For source registration

Files fetched on 30 December 2026 (HTTP 200), kept outside the repository. All are public-domain
printings or openly licensed texts. Leaves of PL 183 and PL 92 are renditions of scans whose text
layers are registered.

| Witness | URL | Leaf and columns | Bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| Bernard, *In Circumcisione* III.7 | https://archive.org/download/patrologiaecursu0183mign/page/n75_w1800.jpg | n75, PL 183:139-140 | 1,151,145 | ec0f459662aac2f45378f0fb8a0463cfff29d1014c124ce94368e869b3413c21 |
| *In Dedicatione* I.6-7 | https://archive.org/download/patrologiaecursu0183mign/page/n266_w1800.jpg | n266, PL 183:521-522 | 1,099,966 | c844ed4978c0171194c7a66b9b96b787923377cacf5eeec31de60a3898461105 |
| *In Dedicatione* IV.4 | https://archive.org/download/patrologiaecursu0183mign/page/n269_w1800.jpg | n269, PL 183:527-528 | 1,116,133 | 0a194e58a8e00d6d27cf9c16182554776437e21639e85be94f123dd0d5ebf2f1 |
| *In Cantica* XIX.7 | https://archive.org/download/patrologiaecursu0183mign/page/n438_w1800.jpg | n438, PL 183:865-866 | 1,121,628 | 84caee5be01037dcf1c0bb8b23aae499de37d2d87252b895644e36900264fe53 |
| Bede, *In Luc.* I on 2:22 | https://archive.org/download/patrologiaecur92mign/page/n174_w1800.jpg | n174, PL 92:341-342 | 873,801 | 691ed03f77ee0b02d58b110635d4e04e5c251bdbbfa119ab40c662eb1e172134 |
| Hebrew of Proverbs (Westminster Leningrad Codex) | https://raw.githubusercontent.com/openscriptures/morphhb/db6c5c9b46b8f39346f10915ddb1a70dcd429901/wlc/Prov.xml | whole book | 678,669 | 964f99c00239b53b854c4686c99490c8d1ac7664784a30afdfc23781a3abb161 |
| Greek of Colossians (SBL Greek New Testament) | https://raw.githubusercontent.com/Faithlife/SBLGNT/c4d241a9c1c479a55b989ba35a4976c1d0b8052c/data/sblgnt/text/Col.txt | whole letter | 20,334 | 665ef40dbc19bacf2b2642aa0bfc265e3cfab3f37b5757ea1ff69bdaf968bd08 |

- **Schuster III.** The scan is registered (`…ia-scan-volume-3-410f6d11`; 158,333,284 bytes, hash
  matched). Cut pp. 330-336 by element, with edges to Prov 23:24-25, Ps 26:4, Ps 83:5, Isa 45:15, Lk 2:22,
  Lk 2:42-52, Lk 2:51 and Col 3:12-17.
- **Bernard.** Cut *In Circumcisione* III.7 and *In Cantica* XIX.7 (Lk 2:51), and *In Dedicatione* I.6-7 and
  IV.4 (Ps 26:4; Ps 83:2-3, 5) as checked passages. For IV.4 keep the editors' note 80 with the text.
- **Bede on Lk 2:22.** Cut the first paragraph of PL 92:341 with an edge to Lk 2:22.
- **English already cut.** `passage.augustine.sermo-51.ccel-web-2026-09-17.51.16-21` and `….51.26-30` are
  bound. The first already has an edge to Lk 2:42-51; the second is joined to Matthew 1 and Luke 3:23.
- **NPNF volumes.** *De nuptiis* I.12, *De fide* V.14.172-173, *De Trinitate* V.38, *Or.* 43.38 and *Adv.
  Helvidium* 4 are bound at their volumes; passages with edges to Lk 2 and Isa 45:15 are wanted.
- **Aquinas.** *Super Ps.* 26 and *Super Is.* 45 are bound at web artifacts whose rights are restricted, so
  they are reported in English with a few words of Latin. The *Summa* places are in a registered text and
  can be cut.
- **Hugh of Saint-Cher.** Two restricted pages of the gloss-e edition were read. Register them with
  metadata only, or record them as leads; nothing here rests on them. Ps 26:
  <https://gloss-e.irht.cnrs.fr/php/editions_chapitre.php?chapitre=26_26&id=hug&numLivre=26>, 210,683
  bytes, SHA-256 `2df53e08dd6c53408c5cfcd023f292bc47475f75f3da0e843e1cfbda8d2a6fc3`, not registered.
  Ps 83: the same address with `chapitre=26_83`, 185,019 bytes, SHA-256
  `c793529db4adad62e0d5005490c8711ca0711b92eba0610c45f1244864747504`; the registered page had other bytes.

Section 18 says what was done with each of these.

### 17.4 Reported, not repaired

- No row in `author-standing-v1.toml` for John of Damascus or for Leo XIII.
- `formulary-loci.yaml` lacks Schuster III for this Mass (section 11).
- The host's page of Hugh of Saint-Cher on Ps 83 has changed since it was registered: 185,019 bytes now,
  188,350 then. Nothing here rests on it.

## 18. Source registration of 30 December 2026

Source-registration stage (iteration 0) of run `a189111654698929`. It was begun by one worker, which was
cut off after writing most of the records, and finished by a second, which checked them before
keeping them (18.4). research/source-bindings.toml now has 167 bindings; 130-167 are new, and the notes of 17,
55, 56, 106 and 114-116 say where the words they hold are now cut. research/source-dispositions.toml
has 171 rows: 118 admitted, 18 deferred, 7 rejected and 28 not commentary. A rejected row is one whose
record controls no passage because the same words are cut from another record; its reason names that one.

### 18.1 Passages registered

| Witness | Bindings | Text control |
| --- | --- | --- |
| Bede, *Hom.* I.12, whole | 130 | page images of PL 94:63-68 |
| Augustine, *Sermo* 51.16-21 and 51.30 | 131-132 | page images of PL 38:342-345 and 350-351 |
| Cassiodorus on Ps 26:4, Ps 83:2-3 and Ps 83:5 | 133-135 | web text of monumenta.ch, which names no printed edition; the Latin alone is held |
| Bernard, *In Circumcisione* III.7, *In Dedicatione* I.6-7 and IV.4, *In Cantica* XIX.7 | 136-139 | page images of PL 183; the editors' note 80 stands with IV.4 |
| Bede, *In Luc.* I on 2:22 and 2:42-52, nine passages | 141-149 | page images of PL 92:341 and 348-350 |
| Athanasius, *Or. c. Arianos* III.51-53 | 150 | page images of NPNF II.4, pp. 421-422; Newman's translation |
| Schuster III, pp. 330-336, whole, with twelve passages by element | 151 | page images; no edge yet (18.3) |
| Augustine, *De nuptiis* I.12; Ambrose, *De fide* V.14.171-173; Gregory of Nazianzus, *Or.* 43.38; Jerome, *Adv. Helvidium* 4; Hilary, *De Trin.* IV.38-41 and V.38 | rows of their volumes' bindings | CCEL text of the NPNF volumes |
| Aquinas, *ST* III q.7 a.12, q.12 a.2 and a.3 | 116 | the registered Corpus Thomisticum text. The replies have edges. The objections have none, since an objection is not the author's position |
| The Hebrew of Proverbs and the Greek of Colossians | 152-153 | openly licensed texts, for section 7.1 |

Every admitted passage has a Scripture edge in `src/sources/commentary/fragment-loci/`. Five works had no
record and have one now: Bernard's sermons for the dedication of a church, Augustine's *De nuptiis*,
Gregory's Oration 43, Hilary's *De Trinitate* and Jerome's *Adversus Helvidium*.

### 18.2 English found

| Latin | English | Bindings | What may be said of it |
| --- | --- | --- | --- |
| Bernard, *In Circumcisione* III.7 | A priest of Mount Melleray, *Seasons* I (1921), pp. 442-443 | 140 | public domain; free in places |
| Bernard, *In Dedicatione* I.6-7 and IV.4 | the same translator, *Seasons* II (1923), pp. 390-394 and 410-412 | 156-157 | public domain; free in places |
| Bernard, *In Cantica* XIX.7 | the same translator, *Canticle* I (1920), pp. 191-193 | 158 | public domain; free in places |
| Bede, *In Luc.* I on 2:22 and 2:42-52 | SermonIndex, 2026, AI-assisted, CC BY-SA 4.0; already held by the library | 159-167 | usable with its credit, but wrong in the places below |

The two later Mount Melleray volumes were found, fetched and registered at this stage. In the sermon on
the tabernacles and courts, the English is fuller than Bernard's Latin; quote the Latin where a claim turns
on a word.

The English of Bede must not be quoted at these places:

- 2:48-49. "What is owed to him who is the eternal Son" reverses *quid ei potius cui aeternus est filius
  debeat*: what the Son owes to him whose eternal Son he is.
- 2:50-51. "Preserved his mother, born of a virgin, as a virgin" misreads *matrem natus virginem
  conservarat*: in being born he had kept his mother a virgin.
- 2:42-43. "Belonged to the Father" and "belonged to the mother" lose *debeat*, what he owes to each.
- 2:22. "More precisely" does not render *ob hoc magis*.

No free English of Bede's homily I.12 was found. The library's English of his homilies is of I.4 only, and two
web searches on 30 December 2026 showed only Lawrence Martin's modern translation (Cistercian
Publications), which was not opened. The English of Cassiodorus is P. G. Walsh's, in copyright
(`src/sources/commentary/translation-absences.yaml`). Neither may be quoted here.

### 18.3 Deferred at this stage

| Witness | Binding | Missing |
| --- | --- | --- |
| Schuster III, pp. 330-336 | 99, 151 | The work record lists English among the languages the work was written in, so the Catena refuses an edge for a translated passage. That shared record must be corrected first. The checked text may be bound and quoted now |
| John of Damascus, *De fide* III.22 | 59 | a row in `author-standing-v1.toml`; a passage record |
| Leo XIII, *Neminem fugit* | 100 | a row in `author-standing-v1.toml`; a checked transcription; a passage record |
| Aquinas, *Super Ps.* 26 n. 3 and *Super Isaiam* 45 | 117-118 | redistribution rights; a passage record |
| Hugh of Saint-Cher on Ps 26 and Ps 83 | 154-155 | redistribution rights; a passage record. Only metadata is held |

The other deferred rows are those of section 13.3 that no later stage has resolved.

### 18.4 What was checked

- The SHA-256 and size of every new file, tracked or remote, against the bytes fetched.
- Each new page-image transcription against the machine text of its page, word by word. The differences are
  recognition errors, inline references and page furniture. The machine text of PL 92 is too poor for
  this, so the nine passages of Bede on Luke were read again whole against the page images.
- Each English passage of 18.2 against its Latin.
- The bindings, the dispositions, the new Scripture edges and the new container entries, with the
  repository's own validators.

### 18.5 Reported, not repaired

- `work.ildefonso-schuster.the-sacramentary` lists English as a language of composition (18.3).
- No row in `author-standing-v1.toml` for John of Damascus or for Leo XIII; `formulary-loci.yaml` lacks
  Schuster III for this Mass (17.4, 11).
- The Mount Melleray *Seasons* III and *Canticle* II are not registered. No passage of this Mass is known
  to need them.

## 19. Research of 30 December 2026, second round (iteration 1)

The independent review of the record as sections 17 and 18 left it returned one blocking finding and five
advisories. Each was settled at the witness.

### 19.1 What was wrong in the record and is corrected

- **Augustine on Ps 26:4 (blocking).** The record began his second exposition at II.7 and so left out II.6,
  where he says that the house is properly the eternal one and that here we have the tent. It then set his
  first exposition against Bellarmine, as though Augustine held a dwelling in this life and Bellarmine alone
  the tent. Corrected in 3.1, 4, 5 and 8.4, and in reading 4 of research/interpretations.md (the table, the
  claim, Augustine, Bellarmine, Aquinas, the Epistle, the difficulty and the allegorical sense).
- **The same fault elsewhere.** Aquinas was given for the dwelling in this life without his own use of
  "tent" for the present Church (*Super Ps.* 29 n. 1). Bernard's second dedication sermon, which says of the
  community on earth both "house" and "tent", was not in the record. Hilary on Ps 121 was set aside as not
  needed, though he takes the Gradual's house as the heavenly Jerusalem.
- **Works set aside with a wrong reason.** *Ad Marcellinum*, Gregory of Nyssa on the titles and Hilary's
  *Instructio* were called works on the Psalter as a whole. *Ad Marcellinum* goes through the psalms one by
  one and says when to use Psalms 26 and 83. The other two treat only the title that Psalm 83 shares with
  Psalms 8 and 80 (3.1).
- **Honorius.** Only III.22 was recorded. IV.110 goes through the older Mass of this Sunday element by element
  and names the subjection and the two natures (6.3).
- **Ambrose and Bede on Lk 2:51.** Reading 1 gave Bede the denial of weakness. The words are Ambrose's (*non
  utique infirmitatis, sed pietatis*); Bede speaks of the human nature that the Son took (*ex humana
  susceptione*).
- **A column.** Bede's sentence *Si enim, fratres charissimi* stands in PL 94:67, not 67-68.
- **research/context.md** still listed as open some matters that sections 17 and 18 had closed.

### 19.2 What was read

Augustine, *En.* 26, the first exposition whole and II.1-17, with *En.* 41.9 and 42.4; Hilary, *Tract. in
Ps.* 121.2-4 and *Instructio* 13; Athanasius, *Ad Marcellinum* 14, 16, 17 and 22; Gregory of Nyssa, *In
inscriptiones* II.5; Aquinas, *Super Ps.* 26 n. 3-4 and 29 n. 1; Bernard, *In Dedicatione* II.4; Honorius,
*Gemma animae* III.22 and IV.110. In *Ad Marcellinum* 14 Psalm 26 is in the list of those that boast in the
Lord; in 17 it is to be sung when enemies press hard. Neither comments on Ps 26:4. The search of *Gemma
animae*, of Sicard and of Rupert for this Gospel and for *In excelso throno* found no further chapter that
comments on this Sunday; *Gemma animae* IV has also a rubric that *In excelso throno* is sung every year
within the octave, which adds nothing. It was a word search of uncorrected machine text.

Bindings 168-179 were added at the end of research/source-bindings.toml, and the loci of bindings 35, 48,
114 and 117 were extended. research/source-dispositions.toml now has 188
rows: 129 admitted, 24 deferred, 7 rejected and 28 not commentary. The new rows are provisional
until source registration confirms them.

### 19.3 For source registration

[Done on 30 December 2026, section 20. Two statements below were wrong. Hilary cites Ps 26:4 in 121.3, not
121.4. An English of Augustine's second exposition exists in the public domain; it was not yet held.]

Files fetched on 30 December 2026 (HTTP 200), kept outside the repository; renditions of public-domain scans
whose text layers are registered.

| Witness | URL | Leaf and columns | Bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| Honorius, *Gemma animae* III.22 | https://archive.org/download/patrologiaecursu0172mign/page/n323_w1800.jpg | n323, PL 172:647-648 | 1,172,116 | b84d5a97e12caeab796ff4c70507b425554dea3da52b65c168e835446b74b10b |
| *Gemma animae* IV.110 | https://archive.org/download/patrologiaecursu0172mign/page/n365_w1800.jpg | n365, PL 172:731-732 | 1,091,447 | 70c6994a41544a64b78c8a2e1c1c98ac28657a9d035b2afbbf38aa6bd382f351 |
| Bernard, *In Dedicatione* II.4 | https://archive.org/download/patrologiaecursu0183mign/page/n267_w1800.jpg | n267, PL 183:523-524 | 1,086,295 | 8865be0871d37ba0a3dfa2826017ee501f89ec0b3e21d4ce8de607bd5329b29f |

- **Augustine, *En.* 26 II.6.** Cut it from line 129 of the artifact of binding 35, with an edge to Ps 26:4,
  so that it can be quoted with II.7-9: either a passage II.6-9 or a passage of its own. The record of
  `26-enarratio-ii-7-9` already says that section 6 begins the exposition. II.10-13 (Ps 26:5) are wanted
  too, for the tent as holy Church. No English of the second exposition is held.
- **Augustine, *En.* 41.9.** Cut the section from the artifact of binding 170. *En.* 42.4 is in verified
  passages in Latin and English (168, 169); they cite Ps 83:5.
- **Hilary, *Tract. in Ps.* 121.** The passages are held whole (171, 172). Decide whether 121.4, which cites
  Ps 26:4, earns an edge there.
- **Athanasius, *Ad Marcellinum*.** Section 22 has its edge to Psalm 83. The Greek is machine-read; compare
  the sentence with a page of PG 27 before it is quoted in Greek.
- **Honorius.** Transcribe III.22 and IV.110 from the leaves, with edges to Lk 2:42 and to Lk 2:48-51.
- **Bernard, *In Dedicatione* II.4.** Transcribe it from the leaf, and its English from *Seasons* II, only
  if the study is to quote it.
- **Aquinas, *Super Ps.* 29 n. 1.** The same restricted page as 26 n. 3: a few words of Latin only, no passage.

## 20. Source registration of 30 December 2026, second round (iteration 1)

Source-registration stage (iteration 1) of run `a189111654698929`. It did what section 19.3 asked.
research/source-bindings.toml now has 191 bindings; 180-191 are new, and the notes of 35, 48, 114, 169, 170,
171 and 173 are up to date. research/source-dispositions.toml has 200 rows: 141 admitted, 18 deferred, 13
rejected and 28 not commentary. None is provisional.

### 20.1 Passages registered

| Witness | Bindings | Text control | Scripture edge |
| --- | --- | --- | --- |
| Augustine, *En.* 26 II.6 | 180 | Migne text, digital transcription | Ps 26:4 |
| Augustine, *En.* 26 II.10-13 | 181 | the same | Ps 26:5-6 |
| Augustine, *En.* 41.9 | 182 | the same | Ps 41:5 |
| Honorius, *Gemma animae* III.22, its first two sentences | 187 | page image, PL 172:648 | Lk 2:42; Jn 2:1 |
| Honorius, *Gemma animae* IV.110, whole | 188 | page image, PL 172:731 | Lk 2:48-49; 2:51 |
| Bernard, *In Dedicatione* II.4, whole | 189 | page image, PL 183:523 | none |

- **Honorius.** III.22 goes on to three weddings in the Gospel; that part is not transcribed. The page prints
  *quira* for *quia*. The only English found is Zachary Thomas and Gerhard Eger's *Jewel of the Soul*
  (Harvard, 2023), in copyright and not opened. Report Honorius in English of our own or quote his Latin.
- **Bernard, *In Dedicatione* II.4.** Reading 4 quotes it, so it was transcribed. It expounds no verse and does
  not cite Ps 26:4, so it has no edge and its rows are rejected from the commentary library; the study may
  still quote it. One thing the readings do not yet use: Bernard says there that the brethren are joined into
  one house by charity, *quæ est vinculum perfectionis*, the words of this Mass's Epistle (Col 3:14).

### 20.2 English found

| Latin | English | Bindings | What may be said of it |
| --- | --- | --- | --- |
| Augustine, *En.* 26 II.6, II.7-9 and II.10-13 | *Expositions on the Book of Psalms* I (Oxford, 1847), pp. 194-201 | 183-185 | public domain; whole. The translator of Psalms 1-30 concealed his name |
| Augustine, *En.* 41.9 | the same work, II (Oxford, 1848), pp. 187-189 | 186 | public domain; whole. No translator is named in the volume |
| Bernard, *In Dedicatione* II.4 | a priest of Mount Melleray, *Seasons* II (1923), pp. 398-399 | 190 | public domain; free, and not whole |

- The sentence on which reading 4 turns, *proprie tamen illa domus, hoc tabernaculum*, is in the Oxford
  English "yet properly the latter is the house, the former the tent" (II.6). "Tent" there and "tabernacle"
  in II.10-13 and 41.9 are both *tabernaculum*; say so where the two are quoted together.
- For *En.* 41.9 quote the volume of 1848. Coxe's abridgement (NPNF I.8, Psalm XLII, section 8) leaves out the
  opening, with the way found in the tent.
- The English of Bernard II.4 leaves out *Illa nimirum domus lætitiæ, ista militiæ est; illa domus laudis, ista
  orationis*, which reading 4 quotes. Quote that in Latin, or translate it and say so.

### 20.3 Decided

- **Hilary, *Tract. in Ps.* 121.** No edge to Ps 26:4. He expounds Ps 121:1-2. In 121.3 he cites Ps 26:4, with
  Ps 25:8, to show that many have longed for the house, and says nothing further on the verse. Citing a verse
  in support is not commentary on it. The study may use him as reading 4 does: he applies the Gradual's words
  to the heavenly Jerusalem.
- **Athanasius, *Ad Marcellinum* 22.** The Greek sentence on Psalm 83 was compared with the printed page (PG
  27:36, binding 191) and agrees. It may be quoted in Greek. The rest of the machine-read section was not
  compared.
- **The seventeen provisional rows.** Eleven were confirmed as admitted, each against its record and its edge.
  Three on Augustine are now admitted. Honorius IV.110 and Bernard II.4 are rejected in the rows of the optical
  texts, because the words stand in new records. Aquinas, *Super Ps.* 29 n. 1, stays deferred: the page is
  restricted. The older deferred row of *Gemma animae* III.22 is resolved like IV.110.

### 20.4 What was checked

- The SHA-256 of the three leaves that research fetched, against section 19.3, and of the two artifacts of
  Augustine, against their records.
- Each new transcription against its page image and then, word by word, against the machine text of the page.
  The differences are recognition errors, running heads and marginal notes. For Bernard's Latin the machine text
  separates the first line and the closing clause from the rest; those were read on the image only.
- Each English passage against its Latin.
- The bindings, the dispositions and the new edges, with the repository's own validators.

## 21. Research of 30 December 2026, third round (iteration 2)

The second independent review, of the record as sections 19 and 20 left it, returned one blocking finding and
four advisories. The four readings held. Each finding was settled at the witness.

### 21.1 What was wrong in the record and is corrected

- **Ambrose on Lk 2:52 (blocking).** The record gave the advance of Christ's human mind to Aquinas alone. It
  said that Aquinas "cites Ambrose for his own side" and did not say where, though the English of the sed
  contra, bound since the first day, prints "De Incar. Dom. vii"; and it did not say that the place was unread.
  Ambrose argues there that a human mind advanced in Christ. Corrected in 3.1, 4, 5, 8.1 and 10, and in reading
  3 of research/interpretations.md (the table, the claim, the difficulty, the limits and the comparison).
- **Its cause.** A source that a bound text itself cites on the central difficulty was neither read nor listed
  as unread. What the bound texts cite on the consequential difficulties was gone through in the same way. What
  is held was read (21.2); the rest is listed in section 10.
- **Cornelius's "other Fathers" (8.1).** Reported before without correction; now qualified.
- **Cornelius on Lk 2:49.** The record made him deny Ambrose's reading outright. He denies a fault and a true
  reproof, and grants a sharper question, like a reproof. Corrected in 4, 8.3 and reading 2.
- **The *Catena*.** Two passages on this Gospel are held; the record said that none was cut (3.2, 10, 13.3).
- **The table in 13.1** had been run together into a paragraph. It is again one row to a line.
- **research/context.md** pointed to a section of this record that no longer exists, did not say that the dated
  Ordos may not be cited, and asked for a binding (the holy-water rite) that had not been made. Binding 1 now
  names the rubric pages that the context rests on.

### 21.2 What was read

- **Ambrose, *De incarnationis dominicae sacramento*.** Chapters 4-9 in the text of Latin Wikisource, whose
  page says that it follows Migne, PL 16, 1845, through the *Corpus Corporum*. Sections 71-78 were compared with
  page images of that printing (columns 836-838): the words agree. The bold numbers in that text are
  the pages of the Maurist edition as Migne prints them, not Migne's columns. The editors' note on 71 (columns
  835-836) was read on the page image.
- **Ambrose elsewhere.** *De fide* V.18 in English and in Latin (columns 694-695, page images) with its editors'
  note, and I.3.20-27 in English; *Exp. Luc.* X.22-35, where the sentence is in the eleventh section, X.32;
  *Ep.* 81.11 (column 1275, page image; binding 315). NPNF numbers the
  sections of *De fide* V.18 one lower than Migne.
- **An English of *De incarnationis*.** NPNF II.10 leaves it out. One was found: Roy J. Deferrari, *Saint
  Ambrose: Theological and Dogmatic Works* (Fathers of the Church 44, Catholic University of America Press,
  1963), pp. 246-248. The Copyright Office's online records were searched on 30 December by title, translator
  and series; no renewal was found, while renewals of other volumes of the series were. That does not settle its
  rights, and nothing is quoted from it. It has "senses" for *sensus* throughout and prints the verse as
  "wisdom, and age", which reverses the order from which Ambrose argues.
- **Cited by Cornelius on Lk 2:52.** Jerome on Jer 31:22; Augustine, *De peccatorum meritis* II.29.48,
  which Cornelius prints as *lib.* III, *cap.* xxix; the third book has no such chapter, and the matter is that of
  II.29; Gregory of Nazianzus, *Ep.* 101. Athanasius, John of Damascus, Bernard, Bede,
  Origen and Aquinas were already read.
- **Cited by Aquinas.** *ST* III q.9 a.1 and a.4 and q.15 a.3, for his other uses of Ambrose and his denial of
  ignorance; Gregory the Great, *In Hiez.* I.2.3.
- **Found by a word search of the registered passages for Lk 2:52.** Jerome on Isa 7:15, which Cornelius quotes
  on that verse, and Cornelius there. Gregory of Nyssa, *C. Eunomium* VI.4, seen before, was read with its
  context. The search had other hits, which this round did not read through and wrongly passed over as citing the
  verse in passing. The fourth round read them (23.2). Augustine, *In Io. tract.* 82.4 and *De Genesi ad litteram*
  X.18, reads the verse of Christ as man. Basil, *Hom. in Ps.* 44.4-5, refers the advance to the human nature.
  Cyril, *In Io.* on 1:14, puts it in the growing wonder of those who saw him. Jerome on Eccl 2:9 denies an
  advance to him with whom wisdom stood; on Eccl 4:13 he reports others; on Eph 1:22 and Gal 4:15 he speaks of
  Christ growing in believers.
- **On Isa 45:15.** Eusebius, *In Is.* 45.3; Ambrosiaster on Rom 2:22, whom Cornelius cites as Ambrose. Cyril
  on Jn 7:25-29 was searched only (section 10).
- **On Ps 26:4.** Aquinas, *Super Ps.* 26 n. 3, was fetched again (HTTP 200; the same SHA-256 as the artifact
  of binding 117) for the authors he names.

Bindings 192-202 are new, and the loci of bindings 1, 109, 110, 111 and 116 were extended.
research/source-dispositions.toml now has 216 rows over 202 bindings: 147 admitted, 27 deferred, 13 rejected and
29 not commentary. The sixteen new rows are provisional, but for that of the holy-water rite, until source
registration confirms them.

### 21.3 For source registration

[Done on 30 December 2026, section 22. One statement of section 21.2 was wrong: the volume of 1963 is not the
only English of *De incarnationis*. There is a machine translation, dedicated CC0.]

Files fetched on 30 December 2026 (HTTP 200), kept outside the repository.

| Witness | URL | Leaf and columns | Bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| Ambrose, *De incarnationis dominicae sacramento*, whole | https://la.wikisource.org/w/index.php?title=De_incarnationis_Dominicae_sacramento&action=raw | revision 170547 | 66,176 | 1307f9ed350a74d1335a339b7a35aa5a3575cada8a7f27ffb6b988245c0c1b1e |
| PL 16 (1845), title page | https://archive.org/download/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_16/page/n2_w1800.jpg | n2 | 919,352 | 237a246b4cc12a1ce4db2478926f2cda9b3da90952ad59df1ddde94dbcac0d4e |
| *De incarnationis* 7, to 71, with the editors' note | the same, page/n419_w1800.jpg | n419, PL 16:835-836 | 1,211,109 | 360f7741d29855b0e08917a82461d7b3ca991ec8fbe5bafd281191ac9c1f0ad6 |
| *De incarnationis* 7.71-78 and 8.79-81 | the same, page/n420_w1800.jpg | n420, PL 16:837-838 | 1,122,425 | 12cfcdf8f3170307c32d26b4dccfa63e1dff2fd5990fe7aae67e8aa992576632 |
| *De fide* V.18, Migne 220-222, with the editors' note | the same, page/n348_w1800.jpg | n348, PL 16:693-694 | 1,126,756 | 49a19975800f01d9f284b3b77327dd0405449b335abc6f7e5945e58a5b23ff3b |
| *De fide* V.18, Migne 222-227 | the same, page/n349_w1800.jpg | n349, PL 16:695-696 | 1,154,415 | 4b98b86dcda43f9840235faf393f262bbf1f6a2f1fe143cf6927ff836a3de46b |
| *Ep.* 81.11 | the same, page/n639_w1800.jpg | n639, PL 16:1275-1276 | 1,165,569 | 1a9fd8e0a9320686c086ac2effb533ba632b80073cecafcea6d2c2f586f99463 |
| *De fide*, whole (Migne's text) | https://la.wikisource.org/w/index.php?title=De_fide_ad_Gratianum&action=raw | not split | 399,060 | 4590cdb78a9e9f67a7e30f84fd54802263b06aad9d73e6142211a78bb532bed9 |

- **Ambrose, *De incarnationis dominicae sacramento*.** Reading 3 rests on it, so this comes first. The library
  has no work record for it. Register the work, an edition of Migne's text and the wikitext, on the pattern of
  `de-institutione-virginis`; cut 7.71-76, with edges to Lk 2:52 and 2:40; check it on n419 and n420; bind it and
  give it a disposition. Section 71 begins on column 836. The leaves are public domain.
- **Its English.** Decide the rights of the volume of 1963. Until then the study translates for itself.
- **Ambrose, *De fide* V.18.** Cut 219-223 from the artifact of binding 111, with an edge to Lk 2:52 if 220-221
  earn one; and the Latin (Migne 220-224) if the study is to quote it. Cut I.3.20-27, with an edge to Isa 45:14-15.
- **Augustine, *De peccatorum meritis* II.48,** from the artifact of binding 109, and **Gregory of Nyssa, *C.
  Eunomium* VI.4,** from that of binding 195: reading 3 quotes or reports both. Decide whether either earns an
  edge.
- **Aquinas, *ST* III q.15 a.3 ad 3 and q.9 a.4,** from the artifact of binding 116.
- **Jerome on Jer 31:22** (binding 194) is machine-read. Reading 3 quotes a few words of it; compare them with
  a page.
- **Confirm the provisional rows** for the new loci of bindings 109, 110, 111 and 116 and for bindings 192-201.
- *Ep.* 81.11, *Ep.* 101 of Gregory, Gregory the Great and the *Catena* need nothing more unless the study is to
  quote them. [Wrong of *Ep.* 81.11: section 4 quotes it, so its leaf had to be registered (25.5); it is binding 315.]

### 21.4 What was checked

The quoted sentences of *De incarnationis* 7.71-76, *De fide* V.18 and *Ep.* 81.11 on page images of PL 16. The
quotations from registered texts against their records. The fingerprint of each new binding and the digest of
each changed one, with the repository's own tools. No page was seen of Jerome on Jeremiah, Ambrosiaster or
Eusebius.

## 22. Source registration of 30 December 2026, third round (iteration 2)

Source-registration stage (iteration 2) of run `a189111654698929`. It did what section 21.3 asked.
research/source-bindings.toml now has 212 bindings; 203-212 are new, and the notes of 109, 111, 116, 194 and
195 are up to date. research/source-dispositions.toml has 227 rows: 156 admitted, 22 deferred, 20 rejected and
29 not commentary. None is provisional.

### 22.1 Passages registered

| Witness | Bindings | Text control | Scripture edge |
| --- | --- | --- | --- |
| Ambrose, *De incarnationis dominicae sacramento* 7.71-76 | 203; pages 204, 205 | Migne's text, compared word by word with page images, PL 16:836-838 | Lk 2:52; 2:40; Isa 8:4 |
| the same in English, by Claude | 206 | compared with the Latin | the same |
| Ambrose, *De fide* V.18.220-224, Latin | 207; pages 208, 209 | Migne's text, compared word by word with page images, PL 16:694-695 | Mk 13:32; Lk 2:52 |
| Ambrose, *De fide* V.18.219-223, English | cut from 111 | NPNF II.10, digital text; compared with the Latin | Mk 13:32; Lk 2:52 |
| Ambrose, *De fide* I.3.20-27, English | cut from 111 | the same volume | Isa 45:14-15; Ps 44:7-8; 1 Cor 8:6 |
| Augustine, *De peccatorum meritis* II.48, English | cut from 109 | NPNF I.5, digital text | Mt 1:21 |
| Gregory of Nyssa, *C. Eunomium* VI.4, last paragraph, English | cut from 195 | NPNF II.5, digital text | Acts 2:36 |
| Aquinas, *ST* III q.15 a.3 ad 3, Latin and English | cut from 116; English 212 | *Corpus Thomisticum* and Gutenberg texts, compared | Isa 8:4 |
| Aquinas, *ST* III q.9 a.1 s.c., q.9 a.4 and q.15 a.3, Latin | cut from 116 | *Corpus Thomisticum* text | none |

- **The date of *De incarnationis*.** The Maurists put it about 382 (PL 16:817-818, note a, page image). It is
  later than *De fide*, which it presupposes (62), and Paulinus sets it in the lifetime of Gratian, who died in
  383.

### 22.2 The English of Ambrose, *De incarnationis*

- **The volume of 1963 may not be reproduced.** Roy J. Deferrari, *Saint Ambrose: Theological and Dogmatic
  Works* (Fathers of the Church 44), prints a copyright notice of 1963. A renewal was due in the twenty-eighth
  year. The Copyright Office's online records were searched on 30 December by series, translator, author and
  title. They show renewals of other volumes of the series, some of them Deferrari's, and none of this one; but
  they do not show the volume at all, not even its first registration. Stanford's renewal database answered with
  a robot check and was not searched. A record that was not found does not prove that none exists. The question
  stays open, and until it is closed the text is treated as in copyright: it may be cited and not quoted. Its
  record, without its text, is binding 316.
- **Another English may be used.** Sophia Scriptura publishes the whole work in a translation by Claude
  (claude-opus-5-5) from Migne's Latin and dedicates it CC0. Its chapter 7 was compared with the Latin of 71-76.
  It is whole there, has "mind" for *sensus* and keeps age before wisdom. The site says that the translation was
  compared with the volume of 1963 to find errors. If the study quotes it, it must call it a machine
  translation.

### 22.3 Decided

- **Augustine, *De peccatorum meritis* II.48.** He argues from the name of Jesus (Mt 1:21), and has an edge
  there. He does not cite Lk 2:52 and has none to it.
- **Gregory of Nyssa, *C. Eunomium* VI.4.** He expounds Acts 2:36. He quotes Lk 2:52 in one sentence as proof,
  so it has no edge. The study may still quote that sentence.
- **Ambrose, *De fide* V.18.** The verse expounded is Mk 13:32. Lk 2:52 has an edge too, because he reports at
  length how others use it and sets his own answer against theirs. The edge says that the reading is theirs.
- **Jerome on Jer 31:22.** The words that reading 3 quotes agree with the print (CSEL 59, p. 397). Of
  *sapientia et aetate* the apparatus reports only *sapientiae* in one manuscript. The machine text stays as it
  is; quote the print.
- **The provisional rows.** Those of bindings 109, 111, 116 and 195 are now admitted. For 116 a second row
  covers the three divisions that cite no verse. The registered passages at 192-194 and 198-200 are confirmed as
  admitted. *Ep.* 101 of Gregory of Nazianzus, the two passages of the *Catena* and Gregory the Great stay
  deferred, since the study does not quote them.
- **Fourteen passages of the earlier rounds** had neither an edge nor a review. Each was read, and each now has
  an entry in the review of held passages. Eight of Schuster's expound appointed words and would have edges; the
  Catena refuses them because the work record gives Italian and English as the languages of the work, though he
  wrote in Italian and the English is a translation. Four do not expound a verse. The two objections of Aquinas
  are recorded as objections, which he answers, and not as his exposition.

### 22.4 What was checked

- The SHA-256 of each file that research fetched, against section 21.3, and of each artifact cut from.
- *De incarnationis* 7.71-76 and *De fide* V.18.220-224, word by word against page images. The editors' note on
  the date, the head of the work and its end, on page images.
- Jerome's sentence against pp. 397-398 of CSEL 59; the rest of the machine-read section was not corrected.
- Each English passage against its Latin, except those of Augustine and Gregory of Nyssa, whose Latin and Greek
  were not read, and *De fide* I.3, whose Latin was read in Migne's digital text only.
- The bindings, the dispositions, the new edges and the review entries, with the repository's own validators.

## 23. Research of 30 December 2026, fourth round (iteration 3)

Research stage (iteration 3) of run `a189111654698929`, after the third independent review. The four readings
stand. This round corrects the record and gives a place to each held passage on an appointed verse.

### 23.1 What was wrong

- **Chrysostom (blocking).** Section 3.2 said that *Hom. in Io.* 20 and 21 gave nothing on Lk 2:51. Homily 21
  cites the verse and draws a rule from it.
- **Augustine (blocking).** Section 8.1 and reading 3 said that he does not speak of Lk 2:52. *In Io. tract.*
  82.4 cites it, and *De Genesi ad litteram* X.18 uses it.
- **Alphonsus.** Section 6.3 said that his held texts, other than one page, gave nothing on this Sunday's Gospel.
  Three meditations of the same volume are on it. The review had not reported this.
- **Gregory the Great.** Section 3.1 said that no place of the *Homiliae in evangelia* on these verses was known.
  *Hom.* 25.6 cites Lk 2:51, and Bede copies it.
- **Bellarmine.** Section 10 said that he names only Augustine on the two psalms. On Ps 83 he appeals to the
  Fathers.
- **Hippolytus.** Section 3.1 said that he does not speak of the Child's being presented. He does.
- **Two smaller faults.** Section 4 left a word out of Theodoret's Greek on Ps 83 without a mark. Reading 4 said that
  Augustine's first exposition of Ps 26 does not discuss the tent. It does not set tent against house, but it reads
  the tent of 26:5 as the dispensation of the
  Word made flesh (*in dispensatione incarnati Verbi sui*, I.5).

The cause was the same in most of them. A narrow look, by one phrase or in one language, was written down as a
silence. The rule now followed is this: a writer is called silent only of a text that was held whole and
searched in its own language; otherwise the record names the places read.

### 23.2 The word search and what became of its hits

[For Lk 2:52 this search was too narrow and its account too wide; section 25 replaces it. For the other verses
the statements of absence were tested again (25.4).] Every text under src/sources/works that is held as a
passage record, or as plain text, wikitext, HTML or XML, was searched by script, except the papal, curial,
conciliar and civil collections and the works of modern popes. Case, accents, *i/j*, *u/v* and the ligatures
were levelled first. OCR errors can still hide a place. For each verse the script looked for its words in Latin,
Greek and English, for a few Spanish forms of 2:51-52, and for printed references to it. The words, shortened:

| Verse | Words searched |
| --- | --- |
| Lk 2:42-50 | *duodecim annorum*, *duodennis*, *in medio doctorum*, *quod me quaerebatis*, *pater tuus et ego*, *in his quae Patris mei*; twelve years old, thy father and I, my Father's business (house, affairs), wist ye not; ἐτῶν δώδεκα, ὁ πατήρ σου κἀγώ, ἐν τοῖς τοῦ πατρός μου |
| Lk 2:51 | *subditus* with *erat*, *fuit*, *illis*, *parentibus*, *Mariae*, *Ioseph*; *subiectus*, *obediens* and *obtemperare* with *parentibus*; *descendit cum illis*; subject, submitted, obedient to them, his parents, his mother, Joseph, Mary; ὑποτάσσω with αὐτοῖς, γονεῦσι, μητρί, κατέβη μετ' αὐτῶν |
| Lk 2:52 | *proficere*, *profectus*, *crescere* near *sapientia* or *aetate*; increase, advance, grow, progress in wisdom or stature; προκόπτω near σοφία or ἡλικία |
| Lk 2:22 | *sisterent eum*, *sisti Domino*, *sisteretur*; present him to the Lord; παραστῆσαι τῷ Κυρίῳ |
| Isa 45:15 | *Deus*, *rex* or *fortis absconditus*, *vere tu es Deus*, *et nesciebamus*; hidden God or king, we knew it (thee) not; σὺ γὰρ εἶ Θεός, οὐκ ᾔδειμεν |
| Prov 23:24-25 | *exsultat gaudio*, *gaudeat pater*, *gaudeat mater tua*, *exsultet quae genuit*; let thy father and thy mother be glad; καλῶς ἐκτρέφει, εὐφραινέσθω ὁ πατήρ |
| Ps 26:4 | *unam (unum) petii*; one thing I have asked (desired, sought); μίαν ᾐτησάμην |
| Ps 83:2-5 | *quam dilecta (amabilia) tabernacula*, *concupiscit et deficit*, *beati qui habitant in domo*; how lovely (amiable) are thy, blessed are they that dwell in thy house; ὡς ἀγαπητὰ τὰ σκηνώματα, μακάριοι οἱ κατοικοῦντες |

**Lk 2:51.**

- *Used.* Chrysostom; Ambrose, *Exp. Luc.* II and *De fide* V.14; Bede; Augustine, *Sermo* 51 and *De nuptiis*;
  Bernard, *Missus est* I, *In Circumcisione* III, *In Cantica* XIX and *In tempore Resurrectionis* III;
  Alphonsus.
- *In support, saying what the carrying authors say:* Ambrose, *Exp. Luc.* VIII.73-75, *In Ps.* 61.1-5 and
  36.7-11, and *De fide* II.10.88, which repeat his argument against the Arians or apply the example to the
  commandment; Gregory the Great, *Hom. in Ev.* 25.6; Jerome, *In Tit.* 2:9 and *Ep.* 117.2; Bernard, *Dominica I
  post octavam Epiphaniae* II.5, of religious.
- *Context:* Origen; Amalarius; Aelred; the *Catena*'s unnamed Greek (3.2).
- *Not needed, because they cite the verse in passing for what is already said* (opened at the words in the search; only
  Jerome's letter is bound, 112, and nothing is claimed of the rest): Jerome, *Ep.* 22; Augustine, *Ep.*
  170.9 (seen in Spanish); Pope Agatho's letter (NPNF II.14); Theodoret, *Eranistes* II; the *Apostolic
  Constitutions* VI.23 and other pieces in ANF VI-IX; the commentary under Jerome's name in PL 30; Bernard, *In
  Cantica* elsewhere; the pieces under Bernard's name in PL 184; Bonaventure on Jn 2.

**Lk 2:52.**

Replaced by 25.3. This list had set aside as passing two places that speak to the difficulty, Basil, *Ep.* 236.1, and
Tertullian, *De pudicitia* 1, and it named two authors wrongly (25.1).

**Lk 2:42-50.**

- *Used in support:* Leo, *Ep.* 16.3.
- *Not needed* (opened at the words in the search, and not bound for them): Gregory the Great, *Reg. past.*
  III.25, which repeats *In Hiez.* I.2.3; Jerome on Jer 28, that Joseph was called father by the opinion of the
  time; Chrysostom, *Hom. in Act.* 3; Bede on Habakkuk and on 1 Samuel; Gaudentius; Ambrosiaster on Romans;
  Tertullian, *Adv. Praxean* 26; Irenaeus I.20, on a heretical use; Honorius and Rabanus. The places first
  listed as John Beleth's and Berno's are Peter of Celle's, *De disciplina claustrali* (PL 202), and, in PL 142,
  a sermon of Odilo of Cluny and the acts of the synod of Arras.

**Lk 2:22, Isa 45:15, Prov 23:24-25.** The outcomes are in 3.1. No Father applies Prov 23:24-25 to Mary and Joseph,
or to the Father's joy in Christ. *Rex absconditus* was found only in Missals and in Schuster, and once in a
devotional piece in PL 184, which has *Deus absconditus, rex Israel*. No one remarks on the change.

**Ps 26:4 and Ps 83:2-5.**

- *Used:* Jerome on Isa 54 and Zech 14 joins all three psalm verses of this Mass. That was missed until now.
- *In support or context:* Jerome on Isa 2:2; Eusebius; Didymus; Origen.
- *Not needed, because they cite one verse in passing* (opened at the words in the search, and not bound for them):
  Jerome on Ezek 43 and in the prologue on Zechariah;
  Augustine, *De Trinitate* I, *De civitate Dei* XXII.30 and *In Io.* 67; Ambrose on Ps 118; Basil on Ps 14 and
  44; Cyril on Zechariah; Gregory the Great, *Hom. in Ev.* 29 (83:4, of Christ's ascension) and *In Hiez.*;
  Hesychius, *In Lev.*; Bede, *De tabernaculo* and on Samuel; Bernard's letters; Aquinas, *ST* II-II q.83 and on
  Col 3:1; Bonaventure on John; Alphonsus, *Preparation for Death*; the liturgists.
- *Joined with this Gospel:* the places where the words of a psalm verse and of this Gospel stand within 2,500
  letters of each other were listed by script. Bede joins Ps 26:4 with it. No one joins Ps 83 with it; the only
  "Father's house" found beside Ps 83 is that of Jn 14:2.

### 23.3 The statements of silence, tested

Every sentence of this record and of research/interpretations.md that says that a witness does not say a thing, that
only one says it, or that a search gave nothing, was listed by script and tested. Those that failed are in 23.1.
These stand:

| Statement | Tested by |
| --- | --- |
| Schuster alone comments on this Mass, its prayers and its Alleluia | the search above; no other commentator met has these elements |
| No Father or Doctor applies the Introit to Mary and Joseph; none remarks on *Rex* for *Deus* | the searches for Prov 23 and Isa 45 |
| No Father or Doctor puts growth in the Godhead | every hit for Lk 2:52 opened at its place, in the fifth round (25.2) |
| Chrysostom does not call the virtues garments (Col 3:12) | *Hom. in Col.* 8 in English and Greek, for garment, clothe, put on; ἱμάτιον, ἔνδυμα, ἐνδύω, στολή: only the lemma, and "ornament" (κόσμῳ) |
| Chrysostom is no witness to the psalms' house | his held texts have no hit for Ps 26:4; Ps 83:3 is cited once, on Gal 5, to show that lust is of the soul |
| Ambrose, *De fide* I.3, does not comment on "we knew it not" | sections 20-27 read again |
| Aquinas does not name Gregory, Bede or Bernard in *ST* III q.12 a.2 | the whole article |
| No author joins Ps 83 with this Gospel | the script by nearness (23.2) |
| Bellarmine does not say that the words on the tent are Augustine's; he names neither Aquinas nor Bede there | the held English on Ps 26:4, which is abridged; the Latin on that psalm is not held as text |
| The works listed in section 10 are not held | the work, edition, passage and artifact records, by name, and in the fifth round the texts too, for extracts (25.4) |

Statements about what a named passage says were tested against that passage. The rest of an author's works is not
meant by them.

### 23.4 The passage index and the appointed verses

The counts here are those of the fourth round; section 27.6 gives those of the present run. The library's index of
Scripture edges was compared by script with the eight passages said on this date. It then had 350 entries that touch
them. Of these, 156 are bound in research/source-bindings.toml. A further 90 are another edition or translation of a
passage that is bound. The remaining 104 are in the groups below.

| Verses | Entries | Bound | Another version of a bound passage | In a group below |
| --- | --- | --- | --- | --- |
| Lk 2:42-52 | 111 | 68 | 26 | 17 |
| Lk 2:22 | 44 | 23 | 16 | 5 |
| Isa 45:15 | 35 | 6 | 7 | 22 |
| Prov 23:24-25 | 14 | 4 | 4 | 6 |
| Col 3:12-17 | 40 | 16 | 14 | 10 |
| Ps 26:4 | 72 | 20 | 15 | 37 |
| Ps 83:2-3 | 75 | 19 | 10 | 46 |
| Ps 83:5 | 68 | 20 | 11 | 37 |

An entry that touches two or three of the psalm verses is counted once in each row.

| Group | Entries | Disposition |
| --- | --- | --- |
| Passages cut from a volume that is bound by its place: Hilary, *De Trinitate* IV and V; Ambrose, *De fide* I.3, V.14 and V.18; Augustine, *De nuptiis* I.12; Gregory of Nazianzus, *Or.* 43.38; Jerome, *Adv. Helvidium* 4; four divisions of *ST* III | 12 | Read; in section 4. |
| Chrysostom on Colossians, homilies 8 and 9, by whole homilies, in three editions, the Greek among them | 6 | The portions on the appointed verses are bound; in section 4. |
| The same words divided or edited otherwise: Augustine, *En.* 83, and Ambrose, *Exp. Luc.* II, in Migne | 12 | Bound in the edition quoted. *En.* 83.7 reaches to 83:4, which is not appointed. |
| Cornelius a Lapide: prefaces, summaries of chapters and tables of the books on Luke, Isaiah, Proverbs and Colossians | 33 | Not on a verse. Not read. |
| Gregory of Nyssa, *De hominis opificio* 22 | 5 | Cites Ps 83:3 only. |
| Pieces on the Psalter as a whole: Athanasius, *Ad Marcellinum* 2, 9-11, 13, 27-30 and 32; Gregory of Nyssa, *In inscriptiones* I.3, I.5, II.1-3 and II.7; Theodoret's prologue; Origen, *Selecta*, unit 1055; each in Greek and English | 36 | Searched in English for house, tabernacle, dwell and "one thing": no hit. Not read for a claim. |

### 23.5 What the new witnesses change

- **Reading 1.** Its difficulty has a further answer, a rule about parents and the things of God (Chrysostom), and
  its moral sense has a limit. Applying his rule to Lk 2:49 and 2:51 is the study's step. Bernard and Alphonsus
  speak of 2:49 and 2:51 themselves, and differently.
- **Reading 3.** Augustine is reported for what he says and stands on neither side. Gregory of Nyssa is reported with
  his own limit. Alphonsus and Jerome on Ecclesiastes stand with those who say that he only showed more.
- **Reading 4.** Jerome is a second Father who distinguishes tent and house, and he joins the three psalm verses.
- **Reading 2.** One supporting witness, Leo.

### 23.6 For source registration

- **Confirm the provisional rows:** those for the new loci of bindings 111, 112, 114 and 195, and those for bindings
  213-274.
- **Decide edges.** Lk 2:51 for Chrysostom, *Hom. in Io.* 21; Lk 2:52 for Augustine, *In Io. tract.* 82; Ps 26:4 and
  Ps 83:2-3 and 83:5 for Jerome on Isa 54 and Zech 14. The other passages are on other verses, and use the
  appointed one as proof.
- **Cut, first, what the study will quote.** Bernard, *In tempore Resurrectionis* III.4-5 (PL 183:290-292) and
  *Dominica I post octavam Epiphaniae* II.5 (PL 183:160), from page images; Alphonsus, *Incarnation*, pp.
  279-285, with the pages of the scan. Both were read in OCR only.
- **Then:** Gregory the Great, *Hom. in Ev.* 25.6; Leo, *Ep.* 16.3 and 120.3; Gregory of Nyssa, *Ep.* 17; Ambrose, *De
  fide* II.10.88; Jerome, *Ep.* 117.2; Aquinas, *ST* III q.36 a.1. Cassian, Aelred and Amalarius need no passage
  unless the study is to quote them.
- **Compare with a page before quoting:** the Greek of Chrysostom, *Hom. in Io.* 21 (PG 59); Jerome on Isa 54 (PL 24)
  and Zech 14 (PL 25). All three are machine-read, and the text on Isaiah has many errors.
- **Author standing.** Aelred of Rievaulx and John Cassian have no row in the inventory.
- **Nothing was fetched** in this round, so there are no receipts.

### 23.7 What was checked

The quotations added in this round, against the registered texts named. The fingerprint of each new binding and the
digest of each changed one, with the repository's own functions. The counts in 23.4, by script. No page image was
seen in this round.

## 24. Source registration of 30 December 2026, fourth round (iteration 3)

The source-registration stage of run `a189111654698929` did what 23.6 asks. Every provisional row is now final,
and bindings 275-288 were added. The four readings stand. This section corrects the record where a page or a
passage did not bear it out.

### 24.1 What was registered

| Witness | Binding | Checked against | Canonical edges |
| --- | --- | --- | --- |
| Bernard, *In tempore Resurrectionis* III.4-5 (PL 183:290-292), whole | 275 | read on page images, leaves n150 and n151 | Lk 2:46-51; Mt 26:39; Lk 22:42; Jas 3:17 |
| Its English, Mount Melleray II, pp. 203-206 | 277 | read on page images; compared with the Latin | the same |
| Bernard, *Dominica I post octavam Epiphaniae* II.5 (PL 183:160), whole | 276 | read on the page image, leaf n85 | Jn 2:4 |
| Its English, Mount Melleray II, pp. 47-49 | 278 | read on page images; compared with the Latin | the same |
| Alphonsus, *Incarnation*, Octave of the Epiphany, Meditations VI, VII and VIII (pp. 279-284), without the prayers | 279-281 | read on page images, leaves n282-n288 | none yet (24.2) |
| Chrysostom, *Hom. in Io.* 21, the rule on parents, Greek (PG 59:130) | 282 | read on the page image, leaf n129 | Jn 2:4 |
| The English of that paragraph (NPNF I.14) | cut from 214 | digital text; its opening compared with the Greek | Jn 2:4; Mt 12:48 |
| Ambrose, *De fide* II.10.88, Latin (PL 16:579) | 283 | compared word by word with the page image, at 284 | Lk 2:51 |
| The same, English (NPNF II.10) | cut from 111 | digital text; compared with the Latin | Lk 2:51 |
| Gregory the Great, *Hom. in Ev.* 25.6, on Jn 20:17 (PL 76:1193-1194) | 285 | read on the page image, leaf n596 | Jn 20:17; Jn 14:28 |
| Leo, *Ep.* 16, chapter III, English (NPNF II.12) | cut from 226 | digital text | Lk 2:49 |
| Leo, *Ep.* 120, chapter III, its first sentence, English | cut from 226 | digital text | none; cites no verse |
| Aquinas, *ST* III q.36 a.1 s.c., Latin | cut from 249 | digital text | none; quotes Isa 45:15 and 53:3 as authorities |

Jerome's pages are at 286-288. The images are recorded with their address, size and SHA-256, and the bytes are
not kept. Every request was answered with HTTP 200. New in the library are PG 59 (Paris, 1862), an edition of
Jerome on Zechariah for the pages of PL 25 (Paris, 1845), and Leo's Letters 16 and 120.

### 24.2 What was decided

- **Chrysostom, *Hom. in Io.* 21: no edge on Lk 2:51.** He cites the verse to prove that Christ revered his mother.
  What he explains is Jn 2:4 and Mt 12:48, and the rule belongs there. The study may report both.
- **Augustine, *In Io. tract.* 82.4: no edge on Lk 2:52.** One clause uses it to show that the mediator is Christ as
  man. He does not ask how the wisdom grew.
- **Jerome on Isa 54:1-3 and Zech 14:16: edges on the psalms.** He explains the tent and the house from Ps 83:2-3,
  83:5 and 26:4, on Zechariah from Ps 41:5 too, and builds his spiritual sense on them. The Latin and the English
  passage have the edges. On Isa 2:2 he names Ps 26:4 in one clause, and it has none.
- **Leo, *Ep.* 16: an edge on Lk 2:49,** because he says what the answer meant. The growth of Lk 2:52 is only named.
- **Alphonsus.** The three meditations expound Lk 2:51, 2:52 and 2:41-49 and would have edges. The Catena refuses
  them because the volume is a translation that names no translator. The review of held passages says so. The study
  may quote them as Grimm's edition prints them.
- **Left deferred, and why.** *Paraphrased or named in support, page not compared:* Gregory of Nyssa, *Ep.* 17;
  Jerome, *Epp.* 22, 107 and 117; the English of Augustine's tract. 82. *Named only as a source:* Amalarius. *Nothing
  rests on them:* Aelred, John Cassian and the Oxford *Catena* on Lk 2:22-25; no standing row was asked for.
- **The passages at 213, 215, 217-220, 222, 227-247, 250, 251 and 253-274** are confirmed as admitted. Each was read
  at the place that bears on this Mass, and each has a canonical edge on the verse that it expounds.

### 24.3 What was corrected

- **Bernard's sections.** The place in *In tempore Resurrectionis* III is sections 4 and 5, not 7 and 8, and runs from
  col. 290 to col. 292. The place in *Dominica I post octavam* II stands whole in col. 160.
- **Leo's chapter.** The words of *Ep.* 16 stand in chapter III of the English that is bound. This record had 16.2.
  The Latin was not read, so its own numbering was not checked.
- **Jerome on Zechariah.** The page prints *Quamdiu in profectu sumus*; the machine text has *Quandiu*. The other
  words quoted agree, and so do those on Isaiah, where the machine text has recognition errors. The library's record
  of the passage on Zechariah names cols. 1610-1612, which are not those of the 1845 printing.
- **Eusebius, *Ad Stephanum* 16** puts the bringing of the child to Jerusalem on the eighth day and does not name the
  forty days. **Augustine, *Quaest. in Hept.* III.40** says that the offering shows how poor the Lord willed to be
  born. The notes of bindings 257 and 258 said otherwise.
- **The English of Bernard is free.** In the Easter sermon "in obedience to His parents" and "Wisdom incarnate" are the
  translator's. Quote the Latin where the wording matters.

### 24.4 What was checked

- Each quotation from Jerome's two passages, Bernard and Alphonsus in the readings and in section 4, against the page,
  and Chrysostom's rule in English against the Greek of the page. They agree, but for the word named in 24.3.
- *Not compared with a page:* the NPNF passages of Chrysostom, Ambrose and Leo, and the text of Aquinas. The rest of
  Chrysostom's homily and of Jerome's two passages was not corrected.
- The bindings, the dispositions, the new edges, the review entries and the source library, with the repository's own
  validators.

## 25. Research of 30 December 2026, fifth round (iteration 4)

Research stage (iteration 4) of run `a189111654698929`, after the fourth independent review. The four readings
stand. This round corrects what the record says of Lk 2:52 and of its own search.

### 25.1 What was wrong

- **Cyril and the search (blocking).** Section 10 said that the library holds no text of the authorities it lists. Of
  Cyril it holds five extracts on the fourth anathema (NPNF II.14) and one from the *Thesaurus* (the *Catena*). It
  also holds a few lines of Petavius, in two editors' notes, and Theophylact's extracts. The word search had been
  read by author and work, so that a text printed inside another man's book was not noticed.
- **Basil (blocking).** *Ep.* 236.1 was set aside as passing. It answers the question of Christ's knowledge with the
  words of this verse.
- **What is bound (blocking).** Section 2 said that every passage quoted is bound. Ambrose, *Ep.* 81.11, was not, and
  section 23.2 called places read that had been seen only in the search.
- **Tertullian.** *De pudicitia* 1, set aside with Basil, says that even in Christ knowledge had its stages of growth.
- **Two false names.** Two volumes of Migne are catalogued under one author and print several. The place given to John
  Beleth on Lk 2:52 is Hugo Eterianus's (PL 202), and that given to Berno of Reichenau is Bruno of Würzburg's (PL
  142). On Lk 2:42-50 the places are named in 23.2.
- **Gaudentius** speaks of the advance in tract. 19, on Lk 2:40; section 23.2 had him only under Lk 2:42-50.

### 25.2 The search for Lk 2:52

All 167,958 text files under src/sources were read by script: every .txt, .wiki, .html, .xhtml, .xml, .md, .tsv,
.usfm and .json file and every passage record, no collection left out. Case, accents, ligatures, *i/j* and *u/v*
were levelled and hyphens at line ends removed. The first pass looked for:

- *increase, advance, grow, progress, wax, proceed, develop* near *wisdom* and *stature, age, favour, grace* or
  *years*; *proficere, profectus, crescere, augeri, augmentum* near *sapientia* and *aetas, gratia* or *statura*;
  προκόπτω, προκοπή, αὐξάνω, ἐπίδοσις near σοφία; the like verbs in Spanish, French, Italian and German;
- growth or addition of wisdom or knowledge, in English and Latin, near a name of Christ;
- printed references to Luke 2:52.

A second pass took the words with common misreadings of OCR, *crescere* with *sapientia* alone, *stature* or *age* alone
near a name of Christ, and ἡλικία. A third looked near the two difficulties for the names of the authorities listed in
section 10.

The hits, with repeated copies of one text joined, are 1,030 places. Each was opened at its words with the lines round
them, and each has a line in a working table (file, line, author, work, outcome) kept outside the repository:

| Outcome | Places |
| --- | --- |
| Already bound | 241 |
| Bound in this round, in this text or in another text of the same place | 64 |
| Uses or reports the verse in passing; not bound for it | 184 |
| The text of the verse itself, in a Bible | 14 |
| Not about the verse | 527 |

**Limits.** Page images and PDFs without text were not searched. A misreading of a kind not foreseen hides a place. A
place that speaks of the growth without these words is missed: the homily under Maximus's name was found only by the
names in its editor's note, and Bernard's *In Cantica* LVI only by a translator's reference.

### 25.3 What became of the hits

- **In the difficulty (8.1; section 4):** those of the earlier rounds, and now Cyril's extracts (289), Basil, *Ep.* 236
  (290), Bonaventure on Jn 3:30 (314), Bernard, *In Cantica* LVI.1 (114), John of Damascus, *De fide* IV.18 (59) and
  Gregory of Nazianzus, *Or.* 29.18 (110).
- **Context; read at the place, and nothing rests on them.** *Fathers and early writers:* Bede on 2:40 (55), Ambrosiaster
  (302), Eusebius (303), Gaudentius (304), Jerome on Isa 52:13 (305), Augustine, *In Io. tract.* 74.3 (306); Jerome on
  Eph 1:22 and Gal 4:15, of Christ growing in believers (311, 312); a homily printed as Maximus of Turin's, of Christ
  growing for us (296); an *Explanatio fidei* printed under Jerome's name (299); Tertullian, in a work of his Montanist
  years (294). *Censured:* Theodoret (291-293), Origen (307-310). *Later:* Bruno of Würzburg (297); Hugo
  Eterianus, who reports Greeks for whom "advanced" is said truly of age and otherwise of wisdom, and Peter of Celle
  (298); Sicard, for whom Christ's soul could advance in nothing and the verse is to be understood for us (49);
  Guéranger on Corpus Christi (300); Cornelius on Mt 24:36, that Christ could grow in neither wisdom nor grace (313).
  *Editors:* Payne Smith (295), Newman and the later editor of his Athanasius (58), the translator of Bernard (115), and
  the *Catena* on 2:39-41 (301).
- **In passing; seen in the search only, and nothing is claimed of them.** The verse quoted among others in a
  narrative or a harmony (Augustine, *De consensu* II.5-6; Tatian; the apocryphal infancy gospels); applied to
  the growth of Christians or of a child (Origen on the Song and Ps 36; Jerome's letters, of which *Ep.* 107 is
  bound at 112; Bede on Jn 1:43; Rabanus on Numbers; Cornelius on other books; Newman's sermons); cited for
  another point (Augustine, *De Trinitate* XV.26, whose editors refer it to the verse; Aquinas, *ST* III q.33
  a.1 obj. 4; Albert on Matthew); service books, prayers and works of reference; and the remarks of modern
  editors.

### 25.4 The other statements of absence, and what is said to be read

- **Absences claimed of the whole library.** The sentences of both files that say that nothing is held, that no one says
  a thing or that one alone says it were listed by script (177), and those that speak of the library were tested over
  the same 167,958 files, the papal, curial and civil collections included, which the fourth round had left out.
  - *Failed:* the sentence of section 10 on the authorities, and those that said the same of Theophylact.
  - *Stand:* no hit for *rex absconditus* outside service books, Schuster and the piece in PL 184; no comment but
    Schuster's on the words of the three prayers searched for, though a prayer in the *Raccolta* shares the
    Postcommunion's; none but his that applies Prov 23:24-25 to Mary and Joseph or to Christ; no text that sets the
    words of Ps 83 within 2,500 letters of this Gospel's, the "Father's house" beside them being that of Jn 14:2; no hit
    for Ps 26:4 in the texts of Chrysostom.
  - *Holdings,* by the names of the works in the records and, near the two difficulties, by the names of their authors
    in the texts: Euthymius, Suarez and Vasquez on *ST* III, Toletus, Estius, Procopius, Jansenius, Maldonatus,
    Alvarez, Pintus, Sanchez on Isaiah, Vatablus and Forerius are not held. *Panarion*, *Demonstratio evangelica*
    and a few others are titles only.
- **What is quoted or said to be read.** Every quotation of the two files, and 125 works or places that they say were
  read, were compared by script with the bindings. Without a binding were Ambrose, *Ep.* 81.11, and Gregory of Nyssa,
  *De hominis opificio* 22, which was opened at the words only. Every binding has a disposition.

### 25.5 For source registration

- **PL 16, leaf n639** (columns 1275-1276), for Ambrose, *Ep.* 81.11, quoted in section 4. The address, size and SHA-256
  are in 21.3. Register the leaf as its siblings at n419, n420, n348 and n349 are, bind it, and give it a disposition
  for Lk 2:52: context, one clause.
- **The volume of 1963:** Roy J. Deferrari, *Saint Ambrose: Theological and Dogmatic Works*, Fathers of the Church 44
  (Catholic University of America Press, 1963), pp. 246-248. It was read and is not quoted. Make a record of metadata
  only, with the rights left open as section 22.2 leaves them, bind it as context and give it a disposition.
- **Passages, for what reading 3 now quotes:** Cyril's extracts from the *Quod unus est Christus* and the *Adversus
  Nestorium*, first, and the other three with them, from the artifact of binding 289, each recorded as an extract in
  an editor's notes; Basil, *Ep.* 236.1-2, from that of binding 290. Decide whether Lk 2:52 earns an edge for either.
- **If the study is to quote them:** Bernard, *In Cantica* LVI.1, and Bonaventure on Jn 3:30, from page images; John of
  Damascus, *De fide* IV.18; Gregory of Nazianzus, *Or.* 29.18. The other new places need no passage.
- **Confirm the provisional rows** for the new loci of bindings 49, 55, 58, 59, 110, 114 and 115 and for
  bindings 289-314.
- **For the catalogue:** the artifacts of PL 142 and PL 202 stand under Berno and John Beleth, and hold whole volumes.
- **Nothing was fetched** in this round, so there are no new receipts.

### 25.6 What was checked

The quotations added in this round, against the texts named. In those from texts marked OCR, plain misreadings of a
letter were corrected (*ante*, *veritatis*, "speaks"). The fingerprint of each new binding and the digest of each
changed one, with the repository's own functions. No page image was seen. Cyril's extracts, Basil's letter, *De fide*
IV.18 and *Or.* 29.18 were read in English only; the texts marked OCR were not corrected.

## 26. Source registration of 30 December 2026, fifth round (iteration 4)

Source-registration stage (iteration 4) of run `a189111654698929`. It does what section 25.5 asks. The four readings
stand.

### 26.1 Registered

- **Ambrose, *Ep.* 81.11** (binding 315): the leaf of PL 16. He expounds the poor and wise boy of Eccl 4:13-14, and
  cites Lk 2:52 in one clause. Context only. With it every quotation of this record is bound, and the exception in
  section 2 is gone.
- **The volume of 1963** (binding 316): a record of Deferrari's *Saint Ambrose: Theological and Dogmatic Works* without
  its text, with the rights left open (22.2). It may be cited and not quoted.
- **Cyril's five extracts,** each as a passage of its own work, cut from the text of binding 289. Links to Lk 2:52:
  *Quod unus est Christus* and *Adversus Nestorium*. To Lk 2:40 and 2:52: the work to the Empresses, chapter 16, which
  quotes both. The two answers on the fourth anathema cite no verse and have no link; the review of held passages says
  so. The study may quote all five.
- **Basil, *Ep.* 236.1-2,** a passage cut from the text of binding 290, linked to Mt 24:36 and Mk 13:32, which it
  explains. Lk 2:52 stands in one clause at the end of section 1 and is not explained, so it has no link. The study may
  quote the clause.
- **Taken over from the guide for 1 January** (Mary, Mother of God), unchanged: the records of Cyril's *De recta fide ad
  augustas* and of the web page of its Greek (binding 323). The page was fetched again and its hash matched.

### 26.2 Whose English the extracts are

The volume names no translator for Cyril's extracts. They come from A. B. Bruce, *The Humiliation of Christ* (second
edition, 1881), pp. 367-372, which prints the Greek beside his own English; Percival names the book in the same note.
The volume changes a few words ("teach the division" for "affirm as a dogma the division"). The English is therefore Bruce's,
and it was compared with the Greek on the pages (bindings 317-322).

- It is sound where the study uses it. In *Adversus Nestorium* it leaves out καὶ περιεργίας ἄξιον after "strange".
- Bruce says that in the *Adversus Nestorium* Cyril answers what Nestorius made of Lk 2:52, and that the two answers on
  the fourth anathema speak of that verse and of the day and the hour. The extracts themselves do not say so.
- The heading of the third extract names no book. The binding called it *Adversus Nestorium* III; the number is taken
  out.
- Bruce has two extracts more, from the *Thesaurus*. The one on Lk 2:52 is used at 3.2 and is not to be quoted in his
  English.

### 26.3 The rows that were provisional

All 33 are final; each place was read again. The eight bindings that were pinned again are confirmed. What changed:

- **Admitted:** Cyril (289; a second row holds the two extracts without a verse), Basil (290), and the thirteen passages
  that were in the library already (293, 302-313). None of the thirteen has a link on Lk 2:40 or 2:52, for each
  explains another text.
- **The verse was wrongly proposed** for a link in Bernard, *In Cantica* LVI.1, which is on Song 2:9 and does not cite
  it; and in Gregory of Nazianzus, *Or.* 29.18, Tertullian, the homily under Maximus's name, Bruno of Würzburg, Hugo
  Eterianus, Peter of Celle, the *Explanatio fidei* and Guéranger, which use it for something else.
- **Deferred,** with what is missing: the places read in OCR or digital text only. Before the study quotes Bernard,
  *In Cantica* LVI.1, or Bonaventure on Jn 3:30, their pages must be compared. John of Damascus has no row in the
  inventory of authors' standing, so nothing of his can be admitted.

### 26.4 The catalogue of PL 142 and PL 202

The records themselves were left as they are, because other guides pin them. The library's list of what its volumes
contain (`src/sources/inventories/source-containment-v1.toml`) now says that both hold several authors. It names those
of the title pages and lists the works read here: Bruno of Würzburg on the Creed; Hugo Eterianus, *De haeresibus
Graecorum*; Peter of Celle's sermons. No fingerprint moved.

### 26.5 Receipts

All were fetched on 30 December 2026. No image and no text of these is kept.

| What | Address | Bytes | SHA-256 |
| --- | --- | --- | --- |
| PL 16, cols. 1275-1276 | https://archive.org/download/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_16/page/n639_w1800.jpg | 1,165,569 | 1a9fd8e0a9320686c086ac2effb533ba632b80073cecafcea6d2c2f586f99463 |
| Fathers of the Church 44, optical text | https://archive.org/download/fathersofthechur012918mbp/fathersofthechur012918mbp_djvu.txt | 666,140 | aa5ee7efb8374a6a3abda15e28a93ecbeccf9a7231aea7c646e3f8d1e0074cd6 |
| Bruce, title leaf | https://archive.org/download/humiliationofchr00bruc_1/page/n8_w1800.jpg | 406,231 | 1d42080708a2577959524a9a28ee2bfbca23d38575d93cedee3099e694e4ccbb |
| Bruce, p. 367 | https://archive.org/download/humiliationofchr00bruc_1/page/n384_w1800.jpg | 862,510 | fe82c2bfaf0096aa20a7895b1b3c3b365f42d27bf804a1bb5080b3e5c166cc28 |
| Bruce, p. 368 | https://archive.org/download/humiliationofchr00bruc_1/page/n385_w1800.jpg | 930,636 | 769dfc132e53d142fb03054e84986156fa121223463a384a35ea1c75c6f55a7c |
| Bruce, p. 369 | https://archive.org/download/humiliationofchr00bruc_1/page/n386_w1800.jpg | 940,590 | d2ae776e285a31ab0eaea1eae9ff79335871ab35c6ceaf403a2c4e62903d04f7 |
| Bruce, p. 370 | https://archive.org/download/humiliationofchr00bruc_1/page/n387_w1800.jpg | 943,152 | b18e8e72a66ac2f024dfb4634d29708ee010cba1fe819aac8262f9c47022c67a |
| Bruce, p. 371 | https://archive.org/download/humiliationofchr00bruc_1/page/n388_w1800.jpg | 843,938 | 5b772f33da6afeab0916e121867d69efad028cd18fb561aeb6e44fd1d3b85142 |
| Bruce, p. 372 | https://archive.org/download/humiliationofchr00bruc_1/page/n389_w1800.jpg | 695,046 | 86020a54929bb92a8d559fa3547152c9adbbb2b9671408d1b9fde9dcf8602188 |
| Cyril, *De recta fide ad augustas*, web page | https://sophiascriptura.com/fathers/cyril-alexandria-recta-fide-augustas/read/ | 508,344 | e745fdf9c792737f294fcdebef5bf1ef2bfcea25b514d33bad8b88a93594ed4a |

### 26.6 What was checked, and what was not

- *Ep.* 81.11 and the Greek and English of Bruce's pages, on the page images. The English of NPNF II.14 and II.8 was
  read in the electronic text and not on the printed page.
- Basil's Greek was not read, nor the printed columns of Migne for Cyril. The Greek of the chapter to the Empresses
  is machine-read, and agrees with Bruce's.
- That Bruce made the English was read in his preface, in the optical text of the book.
- The bindings, the dispositions, the new links, the review entries, the list of contents and the source library, with
  the repository's own validators.

## 27. Research of 30 December 2026, run `3ce678a2dc28bca0` (iteration 0)

Research stage of a new run over the whole record. It took up the three findings of the fifth review of the run
before, went through the record for the same faults elsewhere, and read again what that run had written.

### 27.1 What was wrong and is corrected

- **The Church's teaching was missing.** On Lk 2:52 the record set Fathers and Doctors against each other and ended
  with "neither side as the Church's one sense". It did not say that the Church has taught on the matter. Section 8.1
  now gives the acts, their kind and date, and their bearing on each side; reading 3 says it briefly.
- **The same fault elsewhere.** 8.2 (Joseph), 8.3 (Mary) and 8.4 (the house) now say what the Church teaches. 8.5
  (Isaiah) says why nothing is needed. 8.6 treats obedience to parents, Mary's virginity, marriage, the household as a
  church and the Church as Christ's body.
- **Cyril's sentence was cut short.** "Intelligence keeping pace with the measure of the body, and differing according
  to age" is now quoted (4, 8.1, reading 3).
- **Basil was made to stand alone.** Athanasius and Gregory of Nazianzus also refer the ignorance of Mk 13:32 to the
  manhood. Both texts were in volumes that the record had bound for other places (8.1).
- **A binding was misnamed.** The introduction of research/interpretations.md passed over binding 316, which is the
  record, without its text, of the English of 1963 of Ambrose's *De incarnationis* 7.71-76.
- **Small faults.** Binding 1 lacked two loci on which research/context.md rests, PDF 11 (RG 26) and RGMR 341. This
  file did not say that the Lasance scan is of a printing of about 1955-56. The counts of section 13 stood as if
  current. Section 3.1 gave Bernard's *In tempore Resurrectionis* as III.7-8 for III.4-5. The Introit's psalm verse
  had no place in readings 1 and 2.

### 27.2 What was read

| Text | Binding | Where it is used |
| --- | --- | --- |
| *Catechism* 470-474; 493 and 496-503; 517 and 531-534; 2203-2204; 2214-2217; 1642 | 324; 331; 332; 335; 336; 337 | 8.1; 8.2, 8.3, 8.6 |
| Holy Office, 5 June 1918; *Lamentabili* 32-35 | 325; 326 | 8.1 |
| Pius XII, *Mystici Corporis*, AAS 35:230; *Haurietis aquas*, AAS 48:327-328 | 327; 328 | 8.1 |
| Gregory the Great, *Ep.* X.35 and X.39 | 329 | 8.1 |
| Vigilius, *Inter innumeras sollicitudines*, DS 416-420 | 330 | 8.1 |
| John Paul II, *Redemptoris custos* 7, 8, 15, 16, 21, 22 | 333 | 8.2 |
| Trent, Session VI, canon 23 | 334 | 8.3 |
| *Lumen gentium* 6 | 338 | 8.4 |
| Pius XI, *Casti connubii* 26-29 | 339 | 8.6 |
| Athanasius, *Or. c. Arianos* III.43 and 45-46, with Newman's notes; Gregory of Nazianzus, *Or.* 30.15-16 | 58; 110, loci added | 8.1 |
| *Catechism* 756 and 2232-2233; *Novo millennio ineunte* 24; the Notification of 2006, V | not registered (27.4) | 8.1, 8.4, 8.6 |

### 27.3 For source registration

[31 December 2026: all of this is done, and the rows are final; section 28.]

- **A passage of Gregory the Great, *Ep.* X.39,** from the text of binding 329, from "But concerning what is written,
  That the day and hour" to the end of the paragraph, "the Son received into His hands what He knows not?". Its verse
  is Mk 13:32; it does not cite Lk 2:52. The text prints "Job xxii. 3" for John 13:3; keep it as printed and say so.
  Until it is cut, the study reports the letter and does not quote it.
- **Passages of Athanasius, *Or. c. Arianos* III.43 and 45-46, and Gregory of Nazianzus, *Or.* 30.15-16,** if the
  study is to quote them. Their verse is Mk 13:32. Athanasius must be compared with the printed pages 417-419, for the
  text is OCR.
- **Four texts with no record:** the two pages of the Catechism, *Novo millennio ineunte* and the Notification of 2006
  (27.4). Register them by their data only; the texts are restricted. Then bind them.
- **The decrees of 1907 and 1918:** if the study quotes their Latin, compare AAS 10:282 and ASS 40:474 with page
  images.
- **The English pages of *Mystici Corporis* and *Haurietis aquas*** are registered without a hash. The paragraph
  numbers 75 and 56 come from them; 27.4 gives the hashes of the pages read. The bindings here rest on the *Acta*.
- **The note of the Catechism page at binding 324** names only no. 460; it should name 470-474 too.
- **The rows of bindings 324-339** and the two new rows for bindings 58 and 110 are provisional.

### 27.4 Receipts for texts that have no exact record

All were fetched on 30 December 2026, each with the answer 200. No text of them is kept in this record. The page of
*Haurietis aquas* was served in another state earlier the same day (130,158 bytes); no. 56 was read in both. [31
December 2026: the page of *Mystici Corporis* also has two states, and 28.4 says what differs. All six now have an
exact record.]

| What | Address | Bytes | SHA-256 |
| --- | --- | --- | --- |
| *Catechism* 751-780 (756) | https://www.vatican.va/archive/ENG0015/__P27.HTM | 34,426 | 60f073b542ed00b41296ed5cbbd6dad7b4b231baeb976e07dc6e9aed675b5715 |
| *Catechism* 2232-2233 | https://www.vatican.va/archive/ENG0015/__P7V.HTM | 4,769 | 47df41395af83710af394df8d1bd7b9fe57c3ed37ef8f5d8c7511c7fa9d61fd6 |
| *Novo millennio ineunte*, English | https://www.vatican.va/content/john-paul-ii/en/apost_letters/2001/documents/hf_jp-ii_apl_20010106_novo-millennio-ineunte.html | 159,703 | a4a8a9c71ec4d79bdf9dd47436182b92ba5ab676b532e3b5d9208a4e941dae81 |
| Notification on works of Jon Sobrino, English | https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_con_cfaith_doc_20061126_notification-sobrino_en.html | 51,387 | c87036108e99eac2a107a22b17820ee1eec41ee48c0b79ece418e5590eeed2cc |
| *Mystici Corporis*, English | https://www.vatican.va/content/pius-xii/en/encyclicals/documents/hf_p-xii_enc_29061943_mystici-corporis-christi.html | 158,382 | 7c65bb23d7872012e97887e164bde38c643d1e075cef34e542050e451c8bdcc0 |
| *Haurietis aquas*, English | https://www.vatican.va/content/pius-xii/en/encyclicals/documents/hf_p-xii_enc_15051956_haurietis-aquas.html | 129,739 | 76bebb4aec6048e0ad3fbcaef522927db09f9a3b11dd32d1065554ad602d9b82 |

### 27.5 The bindings

Loci were added to bindings 1, 58 and 110, and bindings 324-339 are new. None is a commentary on the appointed verses
but 329, 58 and 110, whose verse is Mk 13:32. The acts of the Church carry no reading and have no row in section 5;
they say what the Church teaches, beside the readings.

### 27.6 The index of Scripture edges, counted again

The index now has 364 entries that touch the eight passages, 14 more than in the fourth round. The only changes to it
since then are this guide's own registrations. Of the 364, 164 are bound here by their own name and 23 more are
admitted through the volume that is bound. The other 177 belong to the groups of 23.4 or are another version of a
bound passage.

### 27.7 What was tested, and what was not

- Every fingerprint in research/source-bindings.toml, against the library: all current before the changes.
- The statements that a writer or a text is silent, and that no one does something, were read again in both files
  against the new witnesses. "No Father or Doctor puts growth in the Godhead" stands. That Basil alone allows an
  ignorance was never said outright, but the record let it appear, and is corrected.
- Every quotation added in this round was compared by script with the text from which it is taken.
- Not read: the Greek of Athanasius and Gregory of Nazianzus, and the Latin of Gregory the Great's letter [since read in
  the extracts of DS 474-476, section 28.3]; page images
  of any text in 27.2; the reply of Gregory to Anatolius (section 10).

## 28. Source registration of 30 and 31 December 2026, run `3ce678a2dc28bca0` (iteration 0)

This stage registered what section 27.3 asked for and made every row of research/source-dispositions.toml final. The
other checkouts of the Christmas guides were searched first. None holds any of these texts, so nothing was taken over
from them.

### 28.1 Passages of the Fathers

| Passage | Admitted at binding | Text | Scripture link |
| --- | --- | --- | --- |
| Athanasius, *Or. c. Arianos* III.43 | 348 | Newman's English, transcribed from the page image, p. 417 | Mk 13:32 |
| Athanasius, the same, III.45-46 | 349 | the same, pp. 418-419 | Mk 13:32 |
| Gregory of Nazianzus, *Or.* 30.15-16 | 110 | CCEL text of NPNF II.7, not compared with the printed page | Mk 13:32 |
| Gregory the Great, *Ep.* X.39, on the day and the hour | 329 | CCEL text of NPNF II.13, not compared with the printed page | Mk 13:32; Jn 2:4 |

- None of the four cites Lk 2:52, and none is linked to it. Verses that they bring in proof have no link.
- Gregory the Great expounds Jn 2:4 at length, as a likeness: at Cana the miracle was not from the nature that he had
  of his mother. That is a second link, which 27.3 did not foresee.
- His English prints "Job xxii. 3" after "Jesus knowing that the Father had given all things into his hands". The
  words are Jn 13:3, and the Latin at DS 476 says so. The misprint stays in the text of the passage. The study does
  not hand the reference on.
- *Or.* 30.16 goes on to other sayings (his receiving commandment, his being made perfect). The passage stops where the
  last day is left.
- The optical text of Athanasius differs from the page in six misread words.

### 28.2 The decrees of 1918 and 1907

Both were read on page images and are held as passages, so that the Latin can be quoted: the decree of 1918 whole
(binding 346), and of *Lamentabili* the propositions 32-35 with the sentence of condemnation and the approval of Pius X
(binding 347). They expound no verse and have no Scripture link.

- **An error of the optical text.** In the second proposition of 1918 the page has *Nec certa dici potest sententia*,
  with *certa* in italic. The optical text at binding 325 has *certo*. What section 8.1 says in English agrees with the
  page and stands.
- The propositions of both decrees are the ones refused or condemned. A quotation must say so.

### 28.3 The Catechism page at binding 324, and Gregory's Latin

- The page carries nos. 456-483. The note in its library record names only no. 460. Other guides pin that record, and
  any change of its note would move their fingerprints; so the fuller note stands in binding 324 and in its row here.
  The page was fetched again, and its hash is the registered one.
- The web Denzinger at binding 330 has Latin extracts of Gregory's letter (DS 474-476, dated August 600), which this
  record had not used. They bear the English out: *in natura quidem humanitatis novit diem et horam iudicii, sed tamen
  hunc non ex natura humanitatis novit* (475). They leave out the part on Cana. The place is added to binding 330.

### 28.4 Restricted pages, recorded by their data only

*Catechism* 756 (binding 340) and 2232-2233 (341), *Novo millennio ineunte* (342), the Notification of 2006 (343), and
the English pages of *Mystici Corporis* (344) and *Haurietis aquas* (345). The first four were fetched again twice and
gave the hashes of 27.4.

The Vatican's address serves each of the two encyclicals in two states. The research stage saved the shorter; this
stage twice got the longer. Compared line by line, the two differ only by a block of tag-manager script, 419 bytes, in
the head of the page. No word of the text differs. The shorter state, which research read, is the one registered, and
no registered hash was changed. A later fetch that brings the longer state is no sign that the text has moved.

| Page | Registered state | Other state |
| --- | --- | --- |
| *Mystici Corporis*, English | 158,382 bytes, 7c65bb23d7872012e97887e164bde38c643d1e075cef34e542050e451c8bdcc0 | 158,801 bytes, 381803a218cda0260979f3fe9c18c70057b1ab91ba92a7584ee8bc0f1e27a516 |
| *Haurietis aquas*, English | 129,739 bytes, 76bebb4aec6048e0ad3fbcaef522927db09f9a3b11dd32d1065554ad602d9b82 | 130,158 bytes, 9dfd7417eb8cefc5d84a2468115d00b133816929077cc0f4e6322a6725b74b97 |

### 28.5 What was wrong in this record and is corrected

- **Newman's notes.** Section 8.1 gave to his note on III.43 a question that stands in his note on III.45. Both are now
  described from the page images.
- **The Notification of 2006** was said to rest on *Mystici Corporis* 75. It cites also *Novo millennio ineunte* 26 and
  *Catechism* 473-474.

### 28.6 Receipts for page images

All were fetched on 30 December 2026. No image is kept.

| What | Address | Bytes | SHA-256 |
| --- | --- | --- | --- |
| AAS 10, p. 282 | https://archive.org/download/sim_acta-apostolicae-sedis_acta-apostolicae-sedis_1918-07-01_10_7/page/n9_w1800.jpg | 927,798 | efdcfcddc9641fdcfa39985e747c22482ed21d192b1e8197d3a23df30db53c85 |
| ASS 40, p. 470 | https://archive.org/download/sim_acta-sanctae-sedis-ephemerides-romanae_1907_40/page/n471_w1800.jpg | 538,852 | fd6de28b0b231bafa8df484a7e9c56bd2bd8d4cd9dfccfef642ddbb93816320a |
| ASS 40, p. 474 | the same, page/n475_w1800.jpg | 548,467 | 1ccfe2895e6653c263471a00568ebedec5e549949f38a7aaf643796bcea70ba7 |
| ASS 40, p. 478 | the same, page/n479_w1800.jpg | 542,336 | 1cef6cda970b8943257a4d5bbf83e1629b05510e2f9b149b1f82a656d07b7135 |
| NPNF II.4, p. 417 | https://archive.org/download/selectlibraryofn04schauoft/page/n512_w1800.jpg | 808,016 | 37a1357a262a6a5603d76da805ffe6f1532efdbabce4ba6fd60246934f6abdb6 |
| NPNF II.4, p. 418 | the same, page/n513_w1800.jpg | 891,120 | 7c47e00c3d7df5ba2938cc09c11489c1e6a88f8b8309d77a40d7bfbaf6a8c028 |
| NPNF II.4, p. 419 | the same, page/n514_w1800.jpg | 791,933 | 9cebb47a773f13a65519d0c0f64351ed46171c13a57016a2f6fca15cec9e2e5f |

### 28.7 What was not read

The Greek of Athanasius and Gregory of Nazianzus; the Latin of Gregory the Great's letter outside the extracts; the
printed pages of NPNF II.7 and II.13; and the whole of the restricted pages, of which only the bound places and their
notes were read.
