# Research scope: the Holy Family (1962)

Research record of the leaf, first made on 16 December 2026 (proper-study run
`cc7705b5ed2c972f`) and checked, corrected and extended on 23 December 2026 in the research stage
(iteration 0) of run `a6bf0c92ed8c49e4`; section 16 says what the second stage read and changed. This
record says what was searched, what was read, what each witness contributes to which element, where
the witnesses disagree, what was looked for and not found, and how far the evidence reaches. The
appointed text is in propers/verified.md; the celebration context is in research/context.md. The
readings built on this record are in research/interpretations.md.

In this record "read" means read in the bytes named in research/source-bindings.toml; "read on
a page image" is said where it was. A witness quoted in Latin or Greek is quoted from the
registered witness named, never from a secondary citation of it. English translations of
Fathers are the named translator's. Migne's ligatures *æ* and *œ* are written *ae* and *oe*.

Witness roles in the matrix (section 4): **D** direct exegesis of the appointed words; **J** an
author who himself joins two of this Mass's texts; **L** a commentator on a Mass that shares
an element with this one (section 6); **C** context only. A witness whose standing is censured
in `src/sources/inventories/author-standing-v1.toml` (here: Origen) appears only as **C** and
carries no reading.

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
  Nothing in it needed correction. It leaves neither the Gloria (section 14.4) nor the *Asperges*
  open: the Missal assigns the sprinkling to Sunday (*Die dominico*, printed p. [231]), outside this
  formulary.

## 2. Text control, rights and English

- **Latin.** The 1962 typical edition (CMAA facsimile, matched hash) controls every word; it was
  read in 400-dpi crops (propers/verified.md). The 1922 Mame was collated word for word on the
  page images and carries every element, the two conditional chants included, in the same
  words; it differs only in spelling, pointing, cue length and pre-1955 commemorations. The
  1862 Pustet does not carry the formulary. Under
  `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`, every element's
  Latin is therefore publishable on the Mame. The orations already have collated ledger rows
  (`src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml`); the seven scriptural
  elements do not, and the collation in propers/verified.md is the evidence for the
  source-registration stage to record them.
- **English of the chants and orations.** Lasance 1945, printed pp. 178-182, read on 240-dpi page
  images. The 1945 edition is public domain in the United States by non-renewal
  (`src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`), the excluded ranges being
  the lettered appendix pp. 1298a-n and insert pp. 1302a-d; pp. 178-182 and 196-197 are
  ordinary numbered pages outside them. The three orations have public-domain overlay rows in
  `src/sources/inventories/roman-1962-proper-translations-v1.toml`; the chants have none. The
  artifact record's own `rights_status = "unresolved"` is a scan-level status; the edition-level
  holding and the overlay rows are what govern the text, and the source-registration stage
  records the chants' disposition (section 13.4).
- **English of the Epistle.** Lasance does not print it with this Mass; its p. 196 Epistle closes
  *per Jesum Christum* / "through Jesus Christ our Lord", not this Mass's *per ipsum*. The
  Douay-Rheims (Challoner) Col 3:12-17, which closes "by him", is the route. Its opening
  carries the Vulgate's "therefore" (*ergo*), which the Missal omits.
- **Other discrepancies in Lasance**, disclosed in propers/verified.md: the Introit verse is cited
  "Ps. 82" (misprint); the Offertory says "to the temple" for *in Ierusalem*.
- **Quotations of Fathers.** Every patristic and medieval passage this record or
  research/interpretations.md quotes is in research/source-bindings.toml. Public-domain
  editions (Migne, CSEL 1902, Marietti 1929 as registered, Oxford 1888, NPNF) and the
  library's own registered translations are used. The CCEL web text of Chrysostom on Colossians
  is the 1889 NPNF translation; its web-edition rights are for the source-registration stage
  to confirm before any long quotation (confirmed in section 13.4).

## 3. Search method

`tools/commentary-work-index discover --passage <p>`, uncapped, was run on 16 December 2026 and
again on 23 December 2026 for each appointed passage said on this date. The second run listed
16 leads for Luke 2:42-52, 16 for Luke 2:22, 11 for Colossians 3:12-17, 11 for Isaiah 45:15, 7 for
Proverbs 23:24-25, 13 for Psalm 26:4, 12 for Psalm 83:2-3 and 12 for Psalm 83:5, with the held
fragments that no lead joins; Luke 2:51 lies within the first.
Every held fragment that overlaps an appointed verse was then listed from the library's Scripture
edges and read or triaged (3.1). `tools/commentary-work-index formulary --calendar roman-1962
--mass holy-family` compared 40 loci and listed none, so liturgical commentators were searched
directly in the held texts (section 6). The conditional Tract and paschal Alleluia are not said on
this date and were not swept.

### 3.1 Holdings and what was done with them

| Passage | Read | Not read, with the reason |
| --- | --- | --- |
| Lk 2:42-52 (Gospel) | Ambrose, *Exp. Luc.* II.63-66 (CSEL); Augustine, *Sermo* 51.16-21 and 30 (PL 38, OCR and page images; MacMullen's English), and *De consensu* II.14-17; Bede, *Hom.* I.12 *In dominica prima post Epiphaniam* (PL 94:63-68, OCR and page images) and *In Luc.* I (PL 92:348D-350D, page images); Cyril of Alexandria, *Comm. in Luc.* (PG 72:505-508, Greek; Payne Smith's English sermon 5 opening); Athanasius, *Or. c. Arianos* III.51-53 (NPNF English); John of Damascus, *De fide* III.22 (NPNF English); Chrysostom, *Hom. in Matt.* 3 (Greek), which cites Lk 2:48; Bernard, *Super Missus est* I.7-8 and II.10 (PL 183; Luddy's English I.7 and II.10); Aquinas, *ST* III q.12 a.2 (Latin corpus, s.c., ad 1-2; English s.c. and ad 1); Bellarmine, Ps 88 expl. 26, which cites Lk 2:49; Cornelius a Lapide on Lk 2:42, 43, 46, 48-52; Origen, *Hom. in Luc.* 18-20 (Jerome's Latin, PL 26), as context only; the *Catena aurea* in Luke as lead map (3.2) | Augustine, *De consensu* II.18-24: only its opening read, where Lk 2:52 is the point from which Luke passes to John. Augustine, *Quaestiones evangeliorum*, and Gregory, *Hom. in Ev.*: held, no locus on these verses known. Albert, Bonaventure on Luke, Lyra, Denis, the *Glossa*: none registered. Hugh of Saint-Cher: restricted scan only. Gregory Nazianzen, Theophylact, Basil and Bernard's *Serm. in Cant.* 19, cited by Cornelius on 2:51-52: leads, not read. |
| Lk 2:22 (Offertory) | Ambrose, *Exp. Luc.* II.55-57 (CSEL); Cyril, *Comm. in Luc.* on 2:21-24 (PG 72, Greek); Aquinas, *ST* III q.37 a.3 corpus and ad 2; Cornelius on Lk 2:22 | Origen, *Hom. in Luc.* 14 (context at most), Hippolytus's fragment and Augustine, *Quaest. in Hept.* III.40, which cite the verse: held, not read. Bede, *In Luc.* I on 2:22 (PL 92:341A) opens after the held passage and was not read. |
| Lk 2:51 (Communion) | As for the Gospel; also Alphonsus Liguori, *The Incarnation, Birth and Infancy of Jesus Christ* (Grimm, 1886), p. 266 | As for the Gospel. |
| Col 3:12-17 (Epistle) | Chrysostom, *Hom. in Col.* 8 (3:12-15) and 9 (3:16-17), NPNF English; Aquinas, *Super Col.* 3 lect. 3 (Marietti 1929 Latin); Ambrosiaster on Col 3:8-17 (PL 17 text); Cornelius a Lapide on Col 3:12, 14-17 | Theodoret (censured): held, not read. Theophylact: held, not read. Lombard, Lyra, Denis: none registered. |
| Isa 45:15 (Alleluia) | Jerome, *In Is.* XIII on 45:14-17 (PL 24:461C-465C); Cyril of Alexandria, *In Is.* IV.2 on 45:14-15 (PG 70); Cornelius a Lapide on Isa 45:15 | Eusebius, *In Is.* and *Eclogae*, and Hesychius: held, not read (Eusebius's standing makes him at most context). Aquinas, *Super Is.*: held, not checked for chapter 45. Theodoret, Albert, Lyra, Denis: none registered. |
| Prov 23:24-25 (Introit) | Bede, *In Prov.* II on 23:25 (PL 91:1007, read on the page image, PDF p. 508); Cornelius a Lapide, *In Prov.* 23:24-25 (lapide.org Latin) | Hugh: restricted. Lyra, Denis, Rabanus, the *Glossa*: none registered. The discover index lists Bede's *In Proverbia* as "none registered"; it is printed among Bede's genuine works in the registered PL 91 scan, which was fetched and read. |
| Ps 83:2-3 (Introit verse) | Augustine, *En. in Ps.* 83.5-6 (Latin, Migne text; Oxford 1888 English 83.5-6); Bellarmine, Ps 83 explanations 1-2 and 3 (O'Sullivan's English; explanation 1 also in the Vivès Latin); the *Expositiones* printed under Athanasius's name (PG 27, Ps 83); Cassiodorus on Ps 83 (monumenta.ch text; registration pending, section 16.2) | Lombard, Hugh: restricted or not in the held files. Theodoret (censured), Eusebius, Origen's *Selecta* (censured), Gregory of Nyssa, *De hom. opif.* 22, and Bede on 2 Peter, which cite or treat the psalm: held, not read. |
| Ps 26:4 (Gradual) | Augustine, *En. in Ps.* 26 I.4 and II.7-9 (Latin, Migne text; anonymous 1888 English of I.1-4) and *In Io. tract.* 3; Ambrose, *De interpellatione Iob et David* 4.9 and *De Iacob* 1.30 (CSEL); Bede, *Hom.* I.12, which cites the verse; Bellarmine, Ps 26 explanation 4; the *Expositiones* under Athanasius's name (PG 27, Ps 26); Cassiodorus on Ps 26 (registration pending, section 16.2) | Lombard, Aquinas *Super Ps.* 26 (restricted scans): not read. Theodoret, Didymus, Origen (censured), Eusebius: not read. Athanasius, *Ad Marcellinum*, Gregory of Nyssa on the psalm titles and Hilary's *Instructio* treat the Psalter as a whole: held, not read. |
| Ps 83:5 (Gradual verse) | Augustine, *En. in Ps.* 83.8 (Latin; Oxford English 83.8); Bellarmine, Ps 83 explanation 4 (the Vivès Latin's 5) and Ps 26 explanation 4; the *Expositiones* and Cassiodorus on Ps 83 | As for Ps 83:2-3. |

### 3.2 The *Catena aurea* on Luke 2:41-52 as a lead map

The Oxford English *Catena* (registered OCR) was read through Lk 2:41-52 as a map only. It
names Cyril, Ambrose, Bede, Origen, the Gloss, the "Greek Expositor", Chrysostom (*Hom. in Io.*
20), Epiphanius, Gregory of Nyssa, Basil and Theophylact. Of these, Cyril, Ambrose, Bede and
Origen were then read at their own loci. Gregory of Nyssa, Basil, Chrysostom's *Hom. in Io.* 20,
Epiphanius and Theophylact on these verses were not read at their own loci and support nothing here
(section 10).

## 4. Passage-by-passage reception matrix

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| Introit: Prov 23:25 | Bede, *In Prov.* II, PL 91:1007 | D | Passes from 23:21 to 23:25 and reads it of the regenerate son: *Gaudeat Deus Pater de tua justitia; gaudeat et Ecclesia mater; sed et sacerdos, qui te per gratiam baptismi regeneravit, quique te erudivit a parvulo, de tuis bonis gratuletur operibus.* |
| Introit: Prov 23:24-25 | Cornelius a Lapide, *In Prov.* 23:24-25 | D | Literal sense first: a father rejoices *si videat filium justitiam colere*; 23:25 is the conclusion turned to the son, *ita sapienter et probe vive, ut parentes hoc gaudio ingenti afficias*; then cites Bede *mystice*. His citation of Bede differs slightly from the PL 91 page (*Ecclesia mater tua*; *qui te erudivit*); the page is quoted above. |
| Introit verse: Ps 83:2-3a | Augustine, *En. in Ps.* 83.5-6 | D | His psalter reads *Quam dilectissima*. The singer is *in torcularibus*: *Erat in tabernaculis quibusdam, id est, in torcularibus; sed desiderabat alia tabernacula, ubi nulla pressura est*. On *deficit*: *Defecit uva pressa; sed quo defecit? In vinum ... Hic desideratur, ibi capitur.* |
| | Bellarmine, Ps 83 expl. 1-2 | D | The tabernacles are plural, so not the one tabernacle of Jerusalem but the "many mansions in my Father's house"; the soul "longeth and fainteth" in exile. |
| | Bellarmine, Ps 83 expl. 3 | C | On 83:4 (not appointed): the altar as the pilgrim's nest, "so calculated to give us an idea of the tabernacle above". |
| | *Expositiones in Psalmos*, printed under Athanasius's name (PG 27) | D | The tabernacles of 83:2 are the local churches: Σκηνώματά φησι τὰς κατὰ τόπον ἱδρυνθείσας ἁγίας ἐκκλησίας τοῦ Θεοῦ. The attribution is not asserted here. |
| | Cassiodorus on Ps 83 (registration pending) | D | The singer, a son of Core pressed in the winepress of the Church, *ad futuram Ierusalem desiderat pervenire*. |
| Gradual: Ps 26:4a | Augustine, *En. in Ps.* 26 I.4 | D | In this life: *ut quamdiu in hac vita sum, nullae adversitates me excludant de numero eorum qui unitatem et veritatem dominicae fidei per orbem terrarum tenent.* |
| | Augustine, *En. in Ps.* 26 II.7-9 | D, J | The one petition is eternal life: the days are *non quasi finiendos, sed aeternos*; *dies vitae aeternae unus dies est sine occasu*; *Haec est illa una, quae debet amari, ut habitemus in domo Domini per omnes dies vitae nostrae*; there we contemplate *delectationem Domini*. He joins the Gradual's verse himself: *Quid autem acturi simus in illa domo, habes evidenter expressisse alium psalmum: Beati qui habitant in domo tua* (II.7). |
| | Bellarmine, Ps 26 expl. 4 | D, J | Rejects the reading "the house where the ark of the covenant lay"; prefers Augustine's heaven as "not only the true, but even the literal meaning", because David lived in his palace, not "in the house of the Lord"; calls the verse "a counterpart of one in Psalm 83, 'Blessed are they that dwell in thy house'", the Gradual's own verse; and denies a dwelling in this life: "while here on earth ... we do not dwell with, but rather walk with God; nor do we rest in his house, but in his tent." |
| | Augustine, *In Io. tract.* 3 | D | The one thing asked is not land, nor victory, nor riches, but to dwell and to gaze: *Noli ad praemium diligere Deum; ipse sit praemium tuum.* |
| | Ambrose, *De interpellatione* 4.9 | D | David wept *quoniam uersaretur in terris, cui caelestia tabernacula deberentur*; yet of the psalm's "delight of the Lord": *delectatio domini in ecclesia est. ecclesia est imago caelestium*. |
| | Ambrose, *De Iacob* 1.30 | D | The perfect man says it: *nihil itaque aliud quaerit perfectus ille nisi solum et praeclarum bonum*. |
| | Bede, *Hom.* I.12, PL 94:64 and 67-68 | J | Of the Boy in the temple and the psalm together: *Sequamur igitur iter humanae conversationis ejus ... si optamus habitare in domo ejus aeterna, in coelis omnibus diebus vitae nostrae, si juvat videre voluptatem Domini*; therefore *meminerimus praesentis Ecclesiae domum necessariis precum mundarum frequentare muneribus*. Again: *Si enim ... in futuri beatitudine saeculi habitare in domo Domini ... desideramus, oportet nimirum et in hoc saeculo, quod in futuro quaeramus, sollicite praemonstremus, frequentando videlicet Ecclesiae limina*. |
| | Cassiodorus on Ps 26 (registration pending) | D | The house is a safe dwelling *non parvo tempore, sed omnibus diebus vitae suae*; the psalm teaches *ut inhabitare Christi Ecclesiam modis omnibus appetamus*. |
| Gradual verse: Ps 83:5 | Augustine, *En. in Ps.* 83.8 | D | *Domum tuam si habueris, pauper es: domum Dei si habueris, dives es*; the occupation of that house is praise: *Hoc erit totum negotium nostrum, sine defectu Alleluia*; *noli timere ne non possis semper laudare, quem semper poteris amare.* |
| | Bellarmine, Ps 83 expl. 4 | D | Only those in "that house of yours" are "truly happy". |
| | *Expositiones* under Athanasius's name (PG 27, Ps 83) | D | The house of this verse is the heavenly one: τῷ ἐπουρανίῳ δηλονότι. |
| Alleluia: Isa 45:15 | Jerome, *In Is.* XIII | D | Rejects the reading of Cyrus: *Ergo Deus in quo est Deus, Dominus noster Jesus Christus rectius intelligitur*; he is called hidden *propter assumpti corporis sacramentum*, and Saviour of Israel *quod interpretatur Jesus*. Gives the Septuagint *Tu enim Deus es, et nesciebamus* and Theodotion's *fortis absconditus*. |
| | Cyril of Alexandria, *In Is.* IV.2 | D | Reads the Septuagint Σὺ γὰρ εἶ Θεός, καὶ οὐκ ᾔδειμεν as the nations' confession of the incarnate Son; "God is in thee" with John 14 and Col 2:9. |
| | Cornelius a Lapide, *In Is.* 45:15 | D | Names Alvarez, Pintus and Sanchez for the reading of Cyrus, in whom God worked unseen; prefers Christ, "hidden" *propter assumpti corporis arcanum sacramentum* (his citation of Jerome); adds *mystice* that the words suit the Eucharist, where *non tantum deitas, sed et humanitas Christi absconditur sub specie panis et vini*. |
| | Rupert, *De div. off.* V.18 (PL 170 OCR) | J | Of Christ's early life: hidden *quando ita portatus est ad templum ... quasi non esset omnipotens, quando ita subditus erat parentibus ... quasi non esset auctor parentum. In his et similibus coopertum, latebat.* He joins the Offertory's and the Communion's events under hiddenness. OCR; quoted short. |
| Epistle: Col 3:12-15 | Chrysostom, *Hom. in Col.* 8 (NPNF English) | D | Paul "shows the easiness of virtue, so that they might both possess it continually, and use it as the greatest ornament"; on the lemma "A heart of compassion", the compassion is to be "as fathers towards children"; love is "the bond", without which "all those things fall asunder", as a ship is of no service without its "girding ropes"; the peace of God stands forward "as umpire" between two thoughts. He does not call the virtues the new man's garments. |
| | Aquinas, *Super Col.* 3 lect. 3 | D | The virtues are the new man's garments (*debetis induere novi hominis partes, sc. virtutes*); charity is *vinculum perfectionis* because it binds the virtues and unites lover and loved, and joins to the last end; the peace is *tranquillitas ordinis* (after Augustine), and it is not the world's peace but Christ's, *quam fecit inter Deum et hominem*. |
| Epistle: Col 3:16-17 | Chrysostom, *Hom. in Col.* 9 | D | Addressed to the "worldly" who "have the charge of wife and children"; "Ye alone ought to learn from us, and your wives from you, your children from you"; teach children the psalms; 3:17: "If thou eat, if thou drink, if thou marry ... do all in the Name of God." |
| | Cornelius a Lapide on Col 3:14 and 3:17 | D | Charity holds the virtues as its bonds hold a house: *sicut domus connectitur et consistit per suas colligationes et vincula*. Simple workers who referred their labour to God's praise would lose no earthly gain and win a great one before God. |
| | Ambrosiaster on Col 3:14-15 | C | *Haec est enim dilectio quae complectitur unitatem*; *charitas enim semper secum habet pacem*. |
| Gospel: Lk 2:42-46 | Bede, *Hom.* I.12, PL 94:64-65 | D, J | Every year he went up with his parents, *humanae nimirum est humilitatis indicium*; he sat among the doctors, *humanae est humilitatis indicium, imo etiam eximium discendae humilitatis exemplum*. Bede joins Prov 1:8-9 to it: *Audi, fili mi, disciplinam patris tui, et ne dimittas legem matris tuae*, the mother being the Church (*in unitate matris Ecclesiae*). |
| | Bede, *In Luc.* I | D | On 2:42 (348D): *utramque suam reverenter pandere coepit atque aperire substantiam*, what he owes the Father and what the mother; twelve years and the apostles; on 2:42-43 (349A) the boy *in civitate potius ac templo Dei, quasi paterno jure residere delectatur*; the parents travelled in separate companies; he sits *quasi fons sapientiae*, yet asks *quasi exemplar humilitatis* (2:46). |
| | Ambrose, *Exp. Luc.* II.63 | D | Twelve, the number of the apostles; found after three days, a figure of the Resurrection. |
| | Origen, *Hom. in Luc.* 18-19 | C | Jesus is sought and found in the temple among the teachers; his parents' grief. Censured; context only. |
| Gospel: Lk 2:48-50 | Ambrose, *Exp. Luc.* II.63-64 | D | *Duae sunt in Christo generationes: una est paterna, materna altera*; *hic mater arguitur, quia adhuc quae humana sunt exigat*; *uides matrem didicisse de filio*. |
| | Bede, *In Luc.* I | D | Joseph is called father *pro fideli ministerio*; Christ does not deny him as parent but shows *qui sit verus sibi pater*; *Quasi Dei Filius in templo Dei commoratur, et quasi filius hominis cum parentibus quo jubent regreditur.* |
| | Cyril of Alexandria, *Comm. in Luc.* (PG 72:505-508) | D | Mary knew he was not Joseph's son and said "your father" because of the Jews' suspicion; Christ πρώτως τοῦ ἀληθῶς Πατρὸς φανερώτερον μνημονεύει, καὶ παραγυμνοῖ τὴν ἑαυτοῦ θεότητα. |
| | Augustine, *Sermo* 51.17-21, 30, PL 38:342-344, 350-351 | D | The answer does not deny Joseph: *non sic indicat Patrem Deum, ut neget patrem Joseph*; *Sed parentes illi temporaliter, Pater ille sempiterne*. Joseph is a father truly, by charity: *Major puritas confirmet paternitatem*; *pater non carne, sed charitate firmatur*. Mary put him first: *Non attendit sui uteri dignitatem: sed attendit ordinem conjugalem.* |
| | Bede, *Hom.* I.12, PL 94:65-66 | D | The answer is *divinae majestatis indicium*; the temple belongs to him no less than to the Father, *quorum una est majestas et gloria, horum etiam una sedes ac domus est*. Joseph was *carnali administratione pater* in men's judgment, before the Gospel's light was given. |
| | Chrysostom, *Hom. in Matt.* 3 | D | The virgin birth was at first kept in shadow, to save the Virgin from an evil suspicion; not even the mother dared to tell it, and so she says to him "Behold, I and thy father sought thee". |
| | Cornelius a Lapide on Lk 2:49-50 | D | Against Ambrose: *Haec ergo verba Christi sunt instruentis, consolantis et se excusantis*. Mary and Joseph knew him for the Son of God but not yet *qua ratione illud munus obiturus esset*. |
| | Bernard, *Super Missus est* I.7 | D | Mary calls God "Son": *Fili, quid fecisti nobis sic?* |
| | Rupert, *De div. off.* III.24 (PL 170 OCR) | L | The first Sunday after the Epiphany reads the Gospel *in quo primum testatus est patrem se habere Deum*, because the Sundays after the Epiphany belong to the manifestation of his divinity. |
| | Durandus, *Rationale* VI.18 | L | Mary's words show his humanity, *secundum quam vocat eum filium*; his answer his divinity. |
| | Origen, *Hom. in Luc.* 19-20 | C | *In his quae sunt Patris mei* is read of the temple and the Church; Joseph and Mary are called parents *alter ob partum, alter ob obsequium*. Context only. |
| Gospel and Communion: Lk 2:51 | Ambrose, *Exp. Luc.* II.65-66 | D | *Quid enim magister uirtutis nisi officium pietatis inpleret?*; *non utique infirmitatis, sed pietatis ista est subiectio* (against the Arians); *deferebat ... simulato patri: et miraris, si deo detulit?*; *disce quid parentibus tuis debeas*. |
| | Bede, *In Luc.* I | D | Repeats Ambrose (*Quid enim magister virtutis ...*); *Quantum pietatis simul in Domino et humilitatis exemplum*; Mary kept the words *quasi ruminanda*. |
| | Augustine, *Sermo* 51.19, PL 38:343 | D | *Non dixit, Erat subditus matri ... Ambo parentes erant, quibus ille subditus erat, ea dignatione qua filius hominis erat.* To children: *nunc pueri accipiant, ut obsequantur parentibus, eisque sint subditi. Christo mundus subditus, Christus parentibus subditus.* |
| | Bede, *Hom.* I.12, PL 94:66-67 | D | *humanae est veritatis indicium, simulque humilitatis exemplum*. A reason of his own: seeing that his parents could not yet grasp the mystery of his majesty, *exhibuit eis humanae subjectionem humilitatis, ut per hanc eos paulatim ad agnitionem divinitatis institueret*. |
| | Cornelius a Lapide on Lk 2:51 | D | *ultro et sponte sua se subdidit matri, imo et Josepho*. |
| | Bernard, *Super Missus est* I.7-8 | D | *Quis, quibus? Deus hominibus ... subditus erat Mariae, nec tantum Mariae, sed etiam Joseph propter Mariam*; *quod Deus feminae obtemperet, humilitas absque exemplo; et quod Deo femina principetur, sublimitas sine socio*; I.8: *Disce, homo, obedire; disce, terra, subdi ... Deus se hominibus subdit*. |
| | Durandus, *Rationale* VI.18 | L | The Gospel teaches humility of mind *Christi exemplo, de quo ibi legitur, quod parentibus subditus erat*. |
| | Alphonsus Liguori, *Incarnation*, p. 266 | D | The Son "made himself also the servant of his creatures; that is to say, of Mary and Joseph: And he was subject to them." |
| | Origen, *Hom. in Luc.* 20 | C | *Discamus, filii, subjecti esse parentibus nostris: major minori subjicitur*; Joseph, *sciens majorem esse subjectum, trepidus moderabatur imperium*. Context only. |
| Gospel: Lk 2:52 | Bede, *In Luc.* I (PL 92:350D) | D | *Hic locus Manichaeos pariter et Apollinaristas expugnat, ostendens Dominum veram carnem, veram habere et animam*; *Nam sicut carnis est aetate, sic est animae sapientia proficere et gratia. Quae tamen in sapientia nullatenus proficeret, si naturalem intelligentiam quae hominibus rationis causa concessa est, non haberet*; *Non quia hoc susceptor Deus eguit, praesertim cum supra plenus sapientia puer fuisse describatur, sed quia hoc pro remedio nostrae salutis effectus piae susceptionis elegit, ut dum caro et anima rationalis a Deo suscipitur, utraque pariter salvaretur.* |
| | Cyril of Alexandria, *Comm. in Luc.* on 2:40 (PG 72:505; passage luke-02-40-47) | D | Said κατὰ τὸ ἀνθρώπινον; he advances in wisdom οὐ προσθήκην σοφίας δεχόμενος, καθ' ὁ νοεῖται Θεὸς, but as the Word extends, in step with the body's age, κατὰ βραχὺ τῆς σοφίας τὴν ἔκφανσιν; Προκόπτει δὲ ἡλικίᾳ μέν σῶμα, σοφίᾳ δὲ ψυχή; Θεότης γὰρ οὐδετέραν ἐπίδοσιν ἐπιδέχεται. Citing 2:52, he advanced διὰ τοῦ γινώσκεσθαι πολλοῖς ὅτι τοιοῦτός ἐστιν. |
| | Cyril of Alexandria, *Comm. in Luc.* on 2:52 (PG 72:507; passage luke-02-48-52) | D | οὐ καθ᾽ ὁ Λόγος ἐστὶ καὶ Θεὸς προκόπτειν εἴρηται; ever more wondered at, and the advance is, ὡς ἔστι μᾶλλον εἰπεῖν ἀληθέστερον, of the wonder (τῆς τῶν θαυμάτων ἕξεως) in the beholders' minds; οὐχ ἡ σοφία προέκοπτεν, ἀλλ᾽ ἐν αὐτῇ τὸ ἀνθρώπινον; Luke wrote "Jesus", not "the Word", advanced. |
| | Bede, *Hom.* I.12, PL 94:67 | D | *non quidem ipse sapientior ex tempore existendo, qui a prima conceptionis hora spiritu sapientiae plenus permanebat, sed eamdem qua plenus erat sapientiam caeteris ex tempore paulatim demonstrando*; in grace, *non ipse per accessum temporis accipiendo quod non habebat, sed pandendo donum gratiae quod habebat*. |
| | Athanasius, *Or. c. Arianos* III.51-53 (NPNF English) | D | "It was not then the Word, considered as the Word, who advanced"; "Of the body then is the advance; for, it advancing, in it advanced also the manifestation of the Godhead"; "not Wisdom, as Wisdom, advanced in respect of Itself; but the manhood advanced in Wisdom". |
| | John of Damascus, *De fide* III.22 (NPNF English) | D | He grew "increasing in age indeed and through the increase in age manifesting the wisdom that is in Him", and made men's progress his own. Those who say that he received "some addition" of wisdom or grace do not hold that the union took place "at the first origin of the flesh". |
| | Bernard, *Super Missus est* II.10, PL 183:65-66 | D | *non secundum quod erat, sed secundum quod apparebat, intelligendum est: non quia videlicet aliquid ei novum accederet, quod ante non haberet*. |
| | Aquinas, *ST* III q.12 a.2 corpus, ad 1-2 (Latin) | D | Growth in effect, showing greater works with age, is manifest; infused and beatific knowledge did not grow; if Christ had no acquired knowledge, *ut quibusdam videtur, et mihi aliquando visum est*, nothing grew but experience; but because it is unfitting that a natural act of the mind be lacking to him, he had acquired knowledge, and it could grow. By it *Christus non a principio scivit omnia, sed paulatim et post aliquod tempus*. |
| | Cornelius a Lapide on Lk 2:52 | D | Says that Athanasius and Cyril seem (*videntur*) to teach that the humanity drew greater wisdom from the Word by degrees and that the other Fathers teach the contrary; then reads those two of manifestation. Christ grew in men's opinion, in the wisdom of experience, and in act. |
| | Aquinas, *ST* III q.12 a.2 s.c., ad 1 (English Dominican) | D | S.c.: he "advanced in human wisdom" (Ambrose), acquired "by the light of the active intellect". Ad 1: infused and beatific knowledge he had "perfectly" "from the beginning" and did not advance in them; by acquired knowledge he "did not know everything from the beginning, but step by step". |
| | Ambrose, *Exp. Luc.* II.63 | D | *qui secundum carnem utique sapientia dei inplebatur et gratia*. |
| Offertory: Lk 2:22 | Ambrose, *Exp. Luc.* II.55-56 | D | *quid sit autem in Hierusalem sisti domino ...*: *circumcisus enim uitiis dominico dignus iudicabatur optutu*; the law's *omne masculum adaperiens uuluam sanctum domino uocabitur* is fulfilled in the one truly holy. |
| | Cyril of Alexandria, *Comm. in Luc.* on 2:21-24 (PG 72) | D | He who sits with the Father is brought into the Father's sight as a man (εἰς ὄψιν ἄγεται τοῦ Πατρὸς, ὡς ἄνθρωπος καθ' ἡμᾶς); lawgiver as God, under the law as man. |
| | Aquinas, *ST* III q.37 a.3 ad 2 | D | *propter nos sistitur domino, ut discamus Deo praesentare nosipsos*. |
| Collect, Secret, Postcommunion | (no Scripture) | | No witness read comments on these prayers. Their relation to the readings is the study's synthesis (research/interpretations.md), labelled as such. |

## 5. Witness register

| Author | Standing (author-standing-v1) | Use here |
| --- | --- | --- |
| Ambrose | father | D on Lk 2:22, 2:42-52 and Ps 26:4; carries readings 1, 2 and 4 |
| Athanasius | father | D on Lk 2:52; in reading 3's difficulty. The *Expositiones* printed under his name are cited by that title only |
| Augustine | father | D on Lk 2:48-51, Ps 26:4 and Ps 83:2-3, 5; J for the Gradual (*En.* 26 II.7); carries readings 1, 2 and 4 |
| Bede | father | D on Lk 2:42-52 and Prov 23:25; J of the Gospel with Ps 26:4 and Prov 1:8-9; carries all four readings |
| Cyril of Alexandria | father | D on Lk 2:48-52 and Isa 45:15; carries readings 2 and 3 |
| Jerome | father | D on Isa 45:15; carries reading 3 |
| John Chrysostom | father | D on Col 3:12-17, supporting the Epistle element of readings 1 and 4; on Lk 2:48, supporting readings 2 and 3 |
| John of Damascus | no row in the inventory (reported, 16.3) | D on Lk 2:52; in reading 3's difficulty; carries no reading |
| Bernard of Clairvaux | doctor | D on Lk 2:48, 2:51 and 2:52; carries readings 1, 2 and 3 |
| Thomas Aquinas | doctor | D on Col 3:12-15, Lk 2:22 and Lk 2:52; in reading 3's difficulty |
| Robert Bellarmine | doctor | D on Ps 26:4 and Ps 83; J for the Gradual |
| Alphonsus Liguori | doctor | D on Lk 2:51 |
| Cornelius a Lapide | ecclesiastical writer | D on Prov 23:24-25 (literal sense), Isa 45:15, Lk 2:49-52, Col 3:14 and 3:17; supports only |
| Cassiodorus | ecclesiastical writer | D on Ps 26:4 and Ps 83; supports reading 4 once registered |
| Ambrosiaster | ecclesiastical writer | C on Col 3:14-15 |
| Rupert of Deutz | ecclesiastical writer | L on the Gospel's place after the Epiphany; J on hiddenness |
| Honorius Augustodunensis | ecclesiastical writer | L (section 6) |
| Sicard of Cremona | ecclesiastical writer | L (section 6) |
| William Durandus | ecclesiastical writer | L (section 6); on Lk 2:51 and 2:48-49 |
| Prosper Guéranger | servant of God | L (section 6) |
| Ildefonso Schuster | blessed | L (section 6) |
| Origen | ecclesiastical writer, censured | C only; carries no reading |

## 6. Commentators on this Mass

No commentator read here comments on this formulary as a whole. The medieval and modern
liturgical commentators held in the library describe the Mass of the Sunday within the Octave
of the Epiphany, whose elements were *In excelso throno*, the Epistle Rom 12:1-5 and the Gospel
*Cum factus esset Iesus*. The only element shared with this Mass is the Gospel (and, in
Guéranger, a Communion drawn from the same Gospel, Lk 2:48-49, which is not this Mass's Lk 2:51).

| Commentator, locus | His Mass, by its elements | Shared with this Mass | What he says of the shared element |
| --- | --- | --- | --- |
| Honorius, *Gemma animae* III.22 (PL 172 OCR, col. c. 648) | "Dominica post Epiphaniae festum": Gospel *Cum factus esset Jesus annorum duodecim* | Gospel | Read *quia sicut post duodecim dies, ita nunc post duodecim annos factum commemoramus*. |
| Sicard of Cremona, *Mitrale* V.9-10 (PL 213 OCR, col. c. 940-941) | *introitus In excelso, epistola Obsecro, evangelium Cum esset, oratio Vota* | Gospel | V.9 names the Gospel. The reason it promises is in V.10, read at source registration (section 13): in the first Sunday's Gospel, *Cum factus esset Jesus annorum duodecim*, by *Nesciebatis quia in his quae Patris mei sunt, oportet me esse* he *manifeste declarat se esse Deum*; *Communio consonat evangelio*. |
| Rupert, *De div. off.* III.24 (PL 170 OCR, col. c. 86) | First Sunday after the Epiphany | Gospel | The Gospel in which *primum testatus est patrem se habere Deum*. |
| Durandus, *Rationale* VI.18 (1568 printing, OCR) | *De prima dominica post Epiphaniam, scilicet infra octavas*: Introit *In excelso throno*, Epistle *Obsecro vos* (Rom 12), Gospel *Cum factus est Iesus annorum XII* (so the OCR), Gradual *Benedictus*, Alleluia and Offertory *Iubilate*, Communion *Fili, quid fecisti* | Gospel | The Mass teaches three things, of which humility of mind is taught *in euangelio Christi exemplo, de quo ibi legitur, quod parentibus subditus erat*; in the Communion *notatur Christi humanitas, secundum quam vocat eum filium ... et deitas, secundum quam ipse dicit: Nesciebatis*. Spelling normalized from the OCR's long s. |
| Guéranger, *The Liturgical Year*, Christmas II (Duffy 1868), pp. 159-162 | Sunday within the Octave: Gradual *Benedictus Dominus*, Alleluia *Jubilate*, Gospel Lk 2:42-52, Offertory *Jubilate*, Secret *Oblatum*, Communion *Fili, quid fecisti* | Gospel | Christ teaches the doctors; "in order to fulfil the commands of thy heavenly Father, thou dost not hesitate to occasion sorrow to the heart of thy Mother"; at the Communion, "he must needs do the will of his Father". |
| Schuster, *The Sacramentary* I (1924), pp. 405-407 | Sunday within the Octave: Introit *In excelso*, Epistle Rom 12, Gradual Ps 71, Alleluia Ps 99, Gospel Lk 2:41-52, Offertory Ps 99, Communion Lk 2:49 | Gospel | *Et erat subditus illis*: "What depth of wisdom lies in that one sentence!"; Mary's question "causes us to realize to the full the truth of his human nature"; on the Epistle, "Just as Jesus, in the obscurity of the home at Nazareth ... becoming a little child obedient to Mary and Joseph, so must the Christian reform himself". |

Element comparison: the Holy Family's Introit, Collect, Epistle, Gradual, Alleluia, Offertory,
Secret, Communion and Postcommunion have no commentator among these; their Gospel alone is
shared. Anthony of Padua's Sunday
sermons (the held passages do not include this Sunday) and the held Alphonsus texts other than
the one cited were searched by word and gave nothing on this Sunday (section 10).

## 7. Textual difficulties

- **Introit capitals.** The 1962 page prints *pater Iusti* with a small *p* and *Pater tuus et
  Mater tua* with capitals; the 1922 Mame does the same, so the typography predates 1962. The
  capitals do not decide whom the Missal means. Bede reads the father of 23:25 as God the
  Father and the mother as the Church; Cornelius reads both verses literally of any parents.
  No witness read applies the verse to Joseph and Mary, and the study must not say that one
  does (research/interpretations.md, reading 2).
- **Introit join.** Prov 23:24b (*qui sapientem genuit, laetabitur in eo*) is left out, so the
  antiphon passes from the father of the Just to "thy father and thy mother". Bede comments on
  23:25 only.
- **Alleluia.** *Rex absconditus* for the Vulgate's *Deus absconditus*; Mame 1922 and Lasance
  agree with the 1962. Jerome reports Theodotion's *fortis absconditus* and reads the verse of
  Christ hidden in the body; no witness read comments on the word *Rex*.
- **Augustine's psalter.** His Ps 83:2 reads *Quam dilectissima*; the Missal has *Quam dilecta*.
  Quotations of Augustine keep his words.
- **Epistle English.** See section 2.

## 8. Material disagreements

### 8.1 What "advanced in wisdom" means (Lk 2:52) — consequential

**The question.** Whether the Child came to know anything that he had not known, or only showed more
of what he had.

**Common ground.** No witness read puts growth in the Godhead, and all grant that what he showed
increased as he grew. Cyril (PG 72:505): Θεότης γὰρ οὐδετέραν ἐπίδοσιν ἐπιδέχεται. Athanasius
(III.52): "It was not then the Word, considered as the Word, who advanced". Aquinas calls this kind
of growth *manifestum*.

**That he only showed more.** Bede's homily on this Gospel (PL 94:67): *non quidem ipse sapientior ex
tempore existendo ... sed eamdem qua plenus erat sapientiam caeteris ex tempore paulatim
demonstrando*. Bernard (II.10): *non secundum quod erat, sed secundum quod apparebat ... non quia
videlicet aliquid ei novum accederet, quod ante non haberet*. John of Damascus (III.22) argues from
the union: if the flesh was united with the Word from its first origin, it was endowed completely
with all wisdom and grace, and those who speak of an "addition" follow Nestorius.

**That the humanity advanced, in the Word who did not.** Athanasius (III.52-53) says both that with
the body the manifestation of the Godhead advanced and that "the manhood advanced in Wisdom, transcending
by degrees human nature". Cyril says that the soul advances in wisdom as the body in stature
(Προκόπτει δὲ ἡλικίᾳ μέν σῶμα, σοφίᾳ δὲ ψυχή, on 2:40), that the Word extended the disclosure of
his wisdom little by little (κατὰ βραχὺ τῆς σοφίας τὴν ἔκφανσιν), and on 2:52 that the advance is
"more truly" the growth of wonder in those who saw him. Bede's commentary (PL 92:350D) argues from
the verse to a true soul: it could not advance in wisdom *si naturalem intelligentiam ... non
haberet*, against the Manichaeans and the Apollinarists; his homily, just quoted, says in what sense
he takes the advance.

**That his mind truly acquired knowledge.** Aquinas (*ST* III q.12 a.2): infused and beatific
knowledge were perfect from the beginning and did not grow. But it would be unfitting that a natural
act of the human mind, the drawing of ideas from what the senses give, should be lacking to Christ;
so he had acquired knowledge, and it grew: *secundum hanc scientiam Christus non a principio scivit
omnia, sed paulatim et post aliquod tempus*. It was *semper perfecta secundum tempus*, always perfect
for its time (ad 2). He records the other opinion, by which only experience grew, as one held by some
and once by himself: *ut quibusdam videtur, et mihi aliquando visum est*.

**Where they part.** Bede and Bernard deny that anything was added to him; Aquinas affirms that there
was knowledge he did not have from the beginning. The words conflict, and the difference is one of
substance, though not about the Godhead or the fullness of grace. Each side has its inference: from
the union to a fullness that admits no addition (John of Damascus); from the integrity of the human
mind to an act of learning (Aquinas). In the passages read no author names another; Aquinas answers
only *quibusdam*. **Editorial:** Aquinas's distinction lets him keep the first inference for infused
knowledge and add a second knowledge of which the others do not speak; that is his answer, not theirs,
and may not be lent to Bede, Bernard or John of Damascus.

**Later judgment.** Cornelius a Lapide says that Athanasius and Cyril *videntur* to teach that the
humanity drew greater wisdom from the Word by degrees, sets the other Fathers against that, and then
reads Athanasius and Cyril of manifestation. He himself allows growth in men's opinion, in the wisdom
of experience, and in act. He is an ecclesiastical writer and his citations are leads, not the
Fathers' words. The study presents the disagreement and gives neither side as the Church's one sense.

### 8.2 Why Joseph is called "thy father" (Lk 2:48)

Cyril: Mary said it because of the Jews' suspicion, knowing the truth. Chrysostom (*Hom. in Matt.* 3)
likewise: the virgin birth was kept in shadow, and not even the mother dared to tell it. Bede: he
is called father *pro fideli ministerio* (commentary), and was so thought in men's judgment (homily).
Augustine goes further: the fatherhood is real. He is a father *non carne, sed charitate*, the more
firmly as the more chastely, and Christ's answer does not disown him, since the Gospel at once adds
that he was subject to them both (*Sermo* 51.19-21, 30). All deny natural fatherhood. They differ on
whether the name conceals the truth (Cyril, Chrysostom), honours a service (Bede) or states a truth
(Augustine). Origen (context only): one *ob partum*, the other *ob obsequium*.

### 8.3 Whether Mary is reproved (Lk 2:48-49)

Ambrose: *hic mater arguitur, quia adhuc quae humana sunt exigat*. Bede's commentary: Christ does not
blame their seeking him as a son but makes them lift the eyes of the mind. Cornelius reports
Ambrose's judgment and denies it: there was no fault in the mother, and the words are *instruentis,
consolantis et se excusantis*. Augustine praises her modesty in putting Joseph first; Bernard reads
the same words as the sublimity of a creature who commands God. This is a disagreement between
Ambrose and Cornelius; the study states it and does not decide it.

### 8.4 The house of the Lord (Ps 26:4)

**Agreement.** The one thing asked reaches its end in the eternal house: Augustine, *En.* 26 II.7-9
(*dies vitae aeternae unus dies est sine occasu*) and 83.8 (*possident Jerusalem coelestem*); Bede,
*Hom.* I.12 (*in domo ejus aeterna, in coelis*); Bellarmine, Ps 26 expl. 4 (heaven, "not only the true,
but even the literal meaning") and Ps 83 expl. 1-2 (the "many mansions in my Father's house", not
"that one of timber").

**Disagreement.** Whether the dwelling is also had in this life. Augustine's first exposition (I.4)
reads it as remaining, while in this life, among those who hold the unity of the faith; Cassiodorus
reads the house as Christ's Church, to be dwelt in all the days of one's life; Ambrose sets the
psalm's delight in the Church, *imago caelestium*, though the psalmist weeps that he is still on
earth. The exposition printed under Athanasius's name divides the two verses the Mass joins to it:
the tabernacles of 83:2 are the churches in each place, the house of 83:5 is the heavenly one.
Bellarmine denies a dwelling in this life: "while here on earth ... we do not dwell with, but rather
walk with God; nor do we rest in his house, but in his tent."

**Bede's relation of the two.** Bede asks for the eternal house and makes the Church's house the
practice of that desire: whoever wishes to dwell there must show it beforehand here, *frequentando
videlicet Ecclesiae limina*. He does not say that the Church on earth is the house asked for. This is
a Father's own account and may be credited to him; it does not remove Bellarmine's denial. Bellarmine
also rejects the reading of the house "where the ark of the covenant lay", which he attributes to
"some" and which no witness read defends.

### 8.5 Of whom Isaiah speaks (Isa 45:15)

Jerome rejects the reading of Cyrus and reads Christ; Cyril reads the nations' confession of the
incarnate Son. Cornelius names later commentators (Alvarez, Pintus, Sanchez) who read the words of God
working unseen through Cyrus, gives that reading its place as the image, and prefers Christ as the
proper sense. A question of the letter; reading 3 follows Jerome and says so.

## 9. Chronology inspected

research/chronology.toml was generated on 16 December 2026 and is current with the corpus on 23
December 2026 (`tools/tpt proper-chronology record --check`). chronology-annotations.tex was
regenerated on 23 December 2026 (`annotations --presentation orientation-v4 --write`): the
composition rows for Luke now name Achaia, "according to an ancient preface", with the place
uncertain. Every row was read against its passage:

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

- Read as leads only through Cornelius, and not at their own loci: Gregory Nazianzen on Basil (Lk
  2:52), Theophylact (Lk 2:52), Basil, *Const. monast.* 4, and Bernard, *Serm. in Cant.* 19 (Lk
  2:51). They support nothing here.
- Augustine, *Quaestiones evangeliorum* and *Quaest. in Hept.* III.40; Origen, *Hom.* 14 (context
  only); Gregory of Nyssa, Basil, Chrysostom's *Hom. in Io.* 20, Epiphanius and Theophylact named by
  the *Catena*; Theophylact on Colossians: held or locatable, not read.
- Aquinas *Super Ps.* 26; Lombard: in restricted scans, not read.
- No witness read comments on the Collect, Secret or Postcommunion, or on *Rex* in the Alleluia.
  This is a statement about the witnesses named in 3.1 and section 6, not about all literature.
- Anthony of Padua: the held Sunday sermons are those after
  Pentecost and a hosted compilation; no sermon for this Sunday was found in them by word
  search. Sicard's reason for the Gospel, promised "inferius", was not read in research; the
  source-registration stage read it in V.10 (section 6).
- The institution or extension of the feast is not stated anywhere in this research. Only the
  books show that the 1862 Pustet lacks the formulary and the 1922 Mame prints it.
- The Gospel's Lk 2:52 has no dated event in the chronology corpus.

## 11. Shared-record defects, reported and not repaired

- The discover index reports Bede's *In Proverbia* as "none registered", while PL 91 (registered,
  `artifact.jacques-paul-migne.patrologia-latina-volume-91.1862-paris.ia-pdf-ed4485d6`)
  prints it among Bede's genuine works (*Super Parabolas Salomonis allegorica expositio*); no
  work record joins the two.
- Lasance 1945: the registered scan lacks printed p. 191, so its PDF offset is +1 at pp. 178-182
  and 0 from p. 192.
- The observations in research/context.md about the Latin ledger's boilerplate, the finding aid's
  "registry 44" and "coelestibus", and its lack of the conditional chants stand.

## 12. Evidence bounds

- Every quotation of the Missal is from the 1962 page images; Mame and Lasance were read on page
  images. The Bede passages (PL 92 and PL 91) were read on page images. Rupert, Honorius,
  Sicard, Durandus, Schuster and Guéranger were read in OCR or machine text only and are quoted
  short.
- Library passages marked verified in their own records (Ambrose, Cyril, Origen, Bernard,
  Jerome, Chrysostom, Aquinas, Bellarmine, Cornelius) were read in their registered text; this
  stage did not re-collate them against page images.
- The Augustine Latin is the Migne text in registered Wikisource artifacts (Ps 26 in part 3, Ps
  83 in part 9). The source-registration stage cut En. 26 I.4, II.7-9 and 83.5, 83.6, 83.7 and
  83.8 from those bytes as verified passages (section 13); they are digital transcriptions, not
  collated with page images of Migne.
- Bede's homily and Augustine's *Sermo* 51 were read in the registered OCR of PL 94 and PL 38, and
  every phrase quoted from them was corrected against page images of the same scans (section 16.2).
  Athanasius and John of Damascus were read in the NPNF English only, Athanasius's in OCR; the
  page-break notes there were not used. Cassiodorus was read in a web transcription that names no
  printed edition.
- The Greek of Chrysostom, Cyril and the *Expositiones* is the library's registered text, which has
  OCR faults; what is reported in English from them is this record's own reading of the Greek.
- The negative statements of section 10 are bounded by the holdings named in section 3.1, the
  discover runs of 16 and 23 December 2026 and the word searches named.

## 13. Source registration

Source-registration stage (iteration 0) of the same run, 16 December 2026. research/source-dispositions.toml
says what became of every binding in 57 rows over 53 bindings: 32 rows (29 bindings) admitted to
the commentary library, 11 rows (10 bindings) deferred with their missing criteria, and 14 not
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
| *Catena aurea* in Luke (Oxford English OCR) | Luke 2:41-52 | page-image collation, passage records |
| Alphonsus, Meditation XII of the Octave (p. 266) | not established | Scripture extent |
| Rupert, *De div. off.* III.24 | Luke 2:49 | checked transcription, passage record |
| Rupert, *De div. off.* V.18 | not established | Scripture extent, checked transcription, passage record |
| Honorius, *Gemma animae* III.22 | Luke 2:42 | checked transcription, passage record |
| Sicard, *Mitrale* V.9-10 | Luke 2:42; 2:49 | checked transcription, passage record |
| Durandus, *Rationale* VI.18 | Luke 2:40; 2:48-49; 2:51 | checked transcription, passage record |
| Guéranger, *The Liturgical Year*, pp. 159-162 | Luke 2:42-52 | checked transcription, passage record |
| Schuster, *The Sacramentary* I, pp. 405-407 | Luke 2:41-52 | checked transcription, passage record |

Bede on Prov 23:25 was re-read on the research crop of PL 91 col. 1007: the comment stands under
the lemma *Gaudeat pater tuus, et mater tua, etc.* and is followed by *Cui vae?* (23:29). Rupert
V.18 is an allegory of the chrism ampulla that names the flight into Egypt, the carrying to the
temple and the subjection to the parents as instances; it expounds no pericope. Alphonsus's
meditation is already a verified passage of its artifact, without an edge; its page-266 sentence is
footnoted to Luke 2:51 beside Phil 2:7. Neither extent is inferred from this Mass.

### 13.4 Rights and text control

- **Chrysostom on Colossians.** The bound passages are cut from the tracked CCEL text of NPNF
  I.13, which CCEL labels "Rights: Public Domain" and whose header names T. & T. Clark as its
  print basis. It is the CCEL text of the printing, not a New Advent revision, so its English may
  be quoted at length.
- **The chants' English** is Lasance 1945, pp. 178-182, ordinary numbered pages outside the
  excluded ranges of `lasance-new-roman-missal-rights-v1.toml`. The chants have no rows in
  `roman-1962-proper-translations-v1.toml`, and the seven scriptural elements have no rows in
  `roman-1962-proper-latin-provenance-v1.toml`. Both ledgers are shared records kept by
  maintainer campaigns; this stage did not add rows to them. Their evidence for this Mass is
  propers/verified.md (the Mame collation and the Lasance pages). Reported, not repaired.

### 13.5 Reported, not repaired

- No work record exists for Bede's *In Proverbia*, and the PL 91 containment entry is declared
  partial, so `discover` reports the work as none registered (section 11).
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

The earlier record was read whole against its bindings. Two things in it were wrong. Section 8.1 had
found no contradiction on Lk 2:52; Bede's homily, Bernard II.10 and the corpus of Aquinas's article,
none of which it had read, show one. It also said that no author joins the Gospel's temple to the
psalms' house; Bede's homily does. One quotation of Chrysostom (*Hom. in Col.* 9) had a word his
translator does not print and was corrected. Augustine's *Sermo* 51, listed before as not held, is in
the PL 38 volume that the library holds, and is now read. Most of the witnesses that the earlier record
listed as held and unread were read; section 3.1 names those that still are not. Forty-four bindings were added (55-98) and binding 16 re-pinned.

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
- **Augustine.** Register the four leaves under `work.augustine.sermo-51`, whose only Latin artifact
  is a restricted web page that refused automated access on 23 December and was not read. Cut 51.17-21
  and 51.30, with an edge to Lk 2:48-51, and bind them as direct witnesses; binding 56 can only be
  context, since its record belongs to *Sermo* 185.
- **Cassiodorus.** The pages are the host's delivery of a Latin text by the route already registered
  for other psalms of this work; its name for a printed edition is not given. Until a passage is
  bound, the study may not quote him, and reading 4 stands without him.
- **Athanasius III.51-53 and John of Damascus III.22** are bound at their volumes' artifacts
  (bindings 58 and 59); checked passages with an edge to Lk 2:52 are wanted.

### 16.3 Reported, not repaired

- `src/sources/inventories/author-standing-v1.toml` has no row for John of Damascus. He therefore
  carries no reading here.
- The items of 13.4 and 13.5 stand.
- Bede on Lk 2:22 (PL 92:341A) and the leads of section 10 remain unread.
