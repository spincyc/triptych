# Research scope: the Holy Family (1962)

Research stage (iteration 0) of proper-study run `cc7705b5ed2c972f`, 16 December 2026, revised
in the research stage's iteration 1 after the research review (section 14). This
record says what was searched, what was read, what each witness contributes to which element,
where the witnesses disagree, what was looked for and not found, and how far the evidence
reaches. The appointed text is in propers/verified.md; the celebration context is in
research/context.md, which this stage read and found consistent with the evidence (section 1).
The readings built on this record are in research/interpretations.md.

In this record "read" means read in the bytes named in research/source-bindings.toml; "read on
a page image" is said where it was. A witness quoted in Latin or Greek is quoted from the
registered witness named, never from a secondary citation of it. English translations of
Fathers are the named translator's.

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
- research/context.md was checked against the evidence of this stage. Its inventory, element
  order, references, conditional chants, Gloria, Credo and Preface agree with the 400-dpi
  reading of PDF pp. 120-121. Its statement that Lasance's Epistle (p. 196) closes *per Jesum
  Christum* and "through Jesus Christ our Lord" was confirmed on the page images. Nothing in it
  needed correction. Of the two items it leaves open, the Breviary rule behind RGMR 431 a for
  the Gloria is now bound (section 14.4); whether the *Asperges* is done remains open
  (section 10).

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

`tools/commentary-work-index discover --passage <p> --numbering vulgate --max-results 1000
--plain`, uncapped, was run on 16 December 2026 for each appointed passage said on this date:
Luke 2:42-52, Luke 2:22, Luke 2:51, Colossians 3:12-17, Isaiah 45:15, Proverbs 23:24-25, Psalm
26:4, Psalm 83:2-3 and Psalm 83:5 (lead counts 260, 233, 222, 243, 191, 149, 129, 126 and the
Psalm 83:5 list). `tools/commentary-work-index formulary --calendar roman-1962 --mass
holy-family` compared 40 loci and listed none, so liturgical commentators were searched directly
in the held texts (section 6). The conditional Tract and paschal Alleluia are not said on this
date and were not swept.

### 3.1 Holdings and what was done with them

| Passage | Read | Not read, with the reason |
| --- | --- | --- |
| Lk 2:42-52 (Gospel) | Ambrose, *Exp. Luc.* II.63-66 (CSEL); Bede, *In Luc.* I (PL 92:348D-350D, on page images); Cyril of Alexandria, *Comm. in Luc.* (PG 72:505-508, Greek; Payne Smith's English sermon 5 opening); Bernard, *Super Missus est* I.7-8 (PL 183:59-60; Luddy's English I.7); Aquinas, *ST* III q.12 a.2 (English Dominican translation, s.c. and ad 1); Origen, *Hom. in Luc.* 18-20 (Jerome's Latin, PL 26), as context only; the *Catena aurea* in Luke as lead map (3.2) | Augustine, *De consensu evangelistarum* II and *Quaestiones evangeliorum*: held, not read in this stage. Augustine, *Sermo* 51 (on Joseph's fatherhood and Lk 2:48): not held (PL 38 not registered). Gregory, *Hom. in Ev.*: held, no locus on Lk 2:42. Albert, Bonaventure on Luke, Lyra, Denis, Theophylact, the *Glossa*: none registered. Hugh of Saint-Cher: restricted scan only. Cornelius a Lapide on Luke: held, not read in this stage. |
| Lk 2:22 (Offertory) | Ambrose, *Exp. Luc.* II.55-57 (CSEL) | Cyril, *Comm. in Luc.* on 2:22-24 and Origen, *Hom. in Luc.* 14: held, not read in this stage. |
| Lk 2:51 (Communion) | As for the Gospel; also Alphonsus Liguori, *The Incarnation, Birth and Infancy of Jesus Christ* (Grimm, 1886), p. 266 | As for the Gospel. |
| Col 3:12-17 (Epistle) | Chrysostom, *Hom. in Col.* 8 (3:12-15) and 9 (3:16-17), NPNF English; Aquinas, *Super Col.* 3 lect. 3 (Marietti 1929 Latin) | Theodoret (censured) and Ambrosiaster on Col 3: held, not read. Theophylact: held, not read. Lombard, Lyra, Denis: none registered. Cornelius a Lapide on Colossians: held, not read in this stage. |
| Isa 45:15 (Alleluia) | Jerome, *In Is.* XIII on 45:14-17 (PL 24:461C-465C); Cyril of Alexandria, *In Is.* IV.2 on 45:14-15 (PG 70) | Eusebius, *In Is.* and Hesychius: held, not read (Eusebius's standing makes him at most context). Aquinas, *Super Is.*: held, not checked for chapter 45. Theodoret, Albert, Lyra, Denis: none registered. |
| Prov 23:24-25 (Introit) | Bede, *In Prov.* II on 23:25 (PL 91:1007, read on the page image, PDF p. 508); Cornelius a Lapide, *In Prov.* 23:24-25 (lapide.org Latin) | Hugh: restricted. Lyra, Denis, Rabanus, the *Glossa*: none registered. The discover index listed Bede's *In Proverbia* as "none registered"; it is printed among Bede's genuine works in the registered PL 91 scan, which was fetched and read. |
| Ps 83:2-3 (Introit verse) | Augustine, *En. in Ps.* 83.5-6 (Latin, Migne text; Oxford 1888 English 83.5-6); Bellarmine, Ps 83 explanations 1-2 and 3 (O'Sullivan's English) | Cassiodorus: held only in scans not read in this stage. Lombard, Hugh: restricted or not in the held files. Theodoret (censured), the *Expositiones* under Athanasius's name, Eusebius, Origen's *Selecta* (censured): held, not read. |
| Ps 26:4 (Gradual) | Augustine, *En. in Ps.* 26 I.4 and II.7-9 (Latin, Migne text; anonymous 1888 English of I.1-4); Bellarmine, Ps 26 explanation 4 | Cassiodorus, Lombard, Aquinas *Super Ps.* 26 (restricted scans): not read. Ambrose, *De Iacob* I.30 and *De interpellatione* IV.9, which quote Ps 26:4: held, not read. Theodoret, Didymus, Origen (censured), Eusebius: not read. |
| Ps 83:5 (Gradual verse) | Augustine, *En. in Ps.* 83.8 (Latin; Oxford English 83.8); Bellarmine, Ps 83 explanation 4 and Ps 26 explanation 4 | As for Ps 83:2-3. |

### 3.2 The *Catena aurea* on Luke 2:41-52 as a lead map

The Oxford English *Catena* (registered OCR) was read through Lk 2:41-52 as a map only. It
names Cyril, Ambrose, Bede, Origen, the Gloss, the "Greek Expositor", Chrysostom (*Hom. in Io.*
20), Epiphanius, Gregory of Nyssa, Basil and Theophylact. Of these, Cyril, Ambrose, Bede and
Origen were then read at their own loci. Gregory of Nyssa, Basil, Chrysostom, Epiphanius and
Theophylact on these verses were not read at their own loci and support nothing here
(section 10).

## 4. Passage-by-passage reception matrix

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| Introit: Prov 23:25 | Bede, *In Prov.* II, PL 91:1007 | D | Passes from 23:21 to 23:25 and reads it of the regenerate son: *Gaudeat Deus Pater de tua justitia; gaudeat et Ecclesia mater; sed et sacerdos, qui te per gratiam baptismi regeneravit, quique te erudivit a parvulo, de tuis bonis gratuletur operibus.* |
| Introit: Prov 23:24-25 | Cornelius a Lapide, *In Prov.* 23:24-25 | D | Literal sense first: a father rejoices *si videat filium justitiam colere*; 23:25 is the conclusion turned to the son, *ita sapienter et probe vive, ut parentes hoc gaudio ingenti afficias*; then cites Bede *mystice*. His citation of Bede differs slightly from the PL 91 page (*Ecclesia mater tua*; *qui te erudivit*); the page is quoted above. |
| Introit verse: Ps 83:2-3a | Augustine, *En. in Ps.* 83.5-6 | D | His psalter reads *Quam dilectissima*. The singer is *in torcularibus*: *Erat in tabernaculis quibusdam, id est, in torcularibus; sed desiderabat alia tabernacula, ubi nulla pressura est*. On *deficit*: *Defecit uva pressa; sed quo defecit? In vinum ... Hic desideratur, ibi capitur.* |
| | Bellarmine, Ps 83 expl. 1-2 | D | The tabernacles are plural, so not the one tabernacle of Jerusalem but the "many mansions in my Father's house"; the soul "longeth and fainteth" in exile. |
| | Bellarmine, Ps 83 expl. 3 | C | On 83:4 (not appointed): the altar as the pilgrim's nest, "so calculated to give us an idea of the tabernacle above". |
| Gradual: Ps 26:4a | Augustine, *En. in Ps.* 26 I.4 | D | In this life: *ut quamdiu in hac vita sum, nullae adversitates me excludant de numero eorum qui unitatem et veritatem dominicae fidei per orbem terrarum tenent.* |
| | Augustine, *En. in Ps.* 26 II.7-9 | D, J | The one petition is eternal life: the days are *non quasi finiendos, sed aeternos*; *dies vitae aeternae unus dies est sine occasu*; *Haec est illa una, quae debet amari, ut habitemus in domo Domini per omnes dies vitae nostrae*; there we contemplate *delectationem Domini*. He joins the Gradual's verse himself: *Quid autem acturi simus in illa domo, habes evidenter expressisse alium psalmum: Beati qui habitant in domo tua* (II.7). |
| | Bellarmine, Ps 26 expl. 4 | D, J | Rejects the reading "the house where the ark of the covenant lay"; prefers Augustine's heaven as "not only the true, but even the literal meaning", because David lived in his palace, not "in the house of the Lord"; calls the verse "a counterpart of one in Psalm 83, 'Blessed are they that dwell in thy house'", the Gradual's own verse; and denies a dwelling in this life: "while here on earth ... we do not dwell with, but rather walk with God; nor do we rest in his house, but in his tent." |
| Gradual verse: Ps 83:5 | Augustine, *En. in Ps.* 83.8 | D | *Domum tuam si habueris, pauper es: domum Dei si habueris, dives es*; the occupation of that house is praise: *Hoc erit totum negotium nostrum, sine defectu Alleluia*; *noli timere ne non possis semper laudare, quem semper poteris amare.* |
| | Bellarmine, Ps 83 expl. 4 | D | Only those in "that house of yours" are "truly happy". |
| Alleluia: Isa 45:15 | Jerome, *In Is.* XIII | D | Rejects the reading of Cyrus: *Ergo Deus in quo est Deus, Dominus noster Jesus Christus rectius intelligitur*; he is called hidden *propter assumpti corporis sacramentum*, and Saviour of Israel *quod interpretatur Jesus*. Gives the Septuagint *Tu enim Deus es, et nesciebamus* and Theodotion's *fortis absconditus*. |
| | Cyril of Alexandria, *In Is.* IV.2 | D | Reads the Septuagint Σὺ γὰρ εἶ Θεός, καὶ οὐκ ᾔδειμεν as the nations' confession of the incarnate Son; "God is in thee" with John 14 and Col 2:9. |
| | Rupert, *De div. off.* V.18 (PL 170 OCR) | J | Of Christ's early life: hidden *quando ita portatus est ad templum ... quasi non esset omnipotens, quando ita subditus erat parentibus ... quasi non esset auctor parentum. In his et similibus coopertum, latebat.* He joins the Offertory's and the Communion's events under hiddenness. OCR; quoted short. |
| Epistle: Col 3:12-15 | Chrysostom, *Hom. in Col.* 8 (NPNF English) | D | Paul "shows the easiness of virtue, so that they might both possess it continually, and use it as the greatest ornament"; on the lemma "A heart of compassion", the compassion is to be "as fathers towards children"; love is "the bond", without which "all those things fall asunder", as a ship is of no service without its "girding ropes"; the peace of God stands forward "as umpire" between two thoughts. He does not call the virtues the new man's garments. |
| | Aquinas, *Super Col.* 3 lect. 3 | D | The virtues are the new man's garments (*debetis induere novi hominis partes, sc. virtutes*); charity is *vinculum perfectionis* because it binds the virtues and unites lover and loved, and joins to the last end; the peace is *tranquillitas ordinis* (after Augustine), *pax Christi, quam fecit inter Deum et hominem*. |
| Epistle: Col 3:16-17 | Chrysostom, *Hom. in Col.* 9 | D | Addressed to laymen "that have the charge of wife and children"; "ye alone ought to learn from us, and your wives from you, your children from you"; teach children the psalms; 3:17: "If thou eat, if thou drink, if thou marry ... do all in the Name of God." |
| Gospel: Lk 2:42-46 | Bede, *In Luc.* I | D | On 2:42 (348D): *utramque suam reverenter pandere coepit atque aperire substantiam*, what he owes the Father and what the mother; twelve years and the apostles; on 2:42-43 (349A) the boy *in civitate potius ac templo Dei, quasi paterno jure residere delectatur*; the parents travelled in separate companies; he sits *quasi fons sapientiae*, yet asks *quasi exemplar humilitatis* (2:46). |
| | Ambrose, *Exp. Luc.* II.63 | D | Twelve, the number of the apostles; found after three days, a figure of the Resurrection. |
| | Origen, *Hom. in Luc.* 18-19 | C | Jesus is sought and found in the temple among the teachers; his parents' grief. Censured; context only. |
| Gospel: Lk 2:48-50 | Ambrose, *Exp. Luc.* II.63-64 | D | *Duae sunt in Christo generationes: una est paterna, materna altera*; *hic mater arguitur, quia adhuc quae humana sunt exigat*; *uides matrem didicisse de filio*. |
| | Bede, *In Luc.* I | D | Joseph is called father *pro fideli ministerio*; Christ does not deny him as parent but shows *qui sit verus sibi pater*; *Quasi Dei Filius in templo Dei commoratur, et quasi filius hominis cum parentibus quo jubent regreditur.* |
| | Cyril of Alexandria, *Comm. in Luc.* (PG 72:505-508) | D | Mary knew he was not Joseph's son and said "your father" because of the Jews' suspicion; Christ πρώτως τοῦ ἀληθῶς Πατρὸς φανερώτερον μνημονεύει, καὶ παραγυμνοῖ τὴν ἑαυτοῦ θεότητα. |
| | Bernard, *Super Missus est* I.7 | D | Mary calls God "Son": *Fili, quid fecisti nobis sic?* |
| | Rupert, *De div. off.* III.24 (PL 170 OCR) | L | The first Sunday after the Epiphany reads the Gospel *in quo primum testatus est patrem se habere Deum*, because the Sundays after the Epiphany belong to the manifestation of his divinity. |
| | Durandus, *Rationale* VI.18 | L | Mary's words show his humanity, *secundum quam vocat eum filium*; his answer his divinity. |
| | Origen, *Hom. in Luc.* 19-20 | C | *In his quae sunt Patris mei* is read of the temple and the Church; Joseph and Mary are called parents *alter ob partum, alter ob obsequium*. Context only. |
| Gospel and Communion: Lk 2:51 | Ambrose, *Exp. Luc.* II.65-66 | D | *Quid enim magister uirtutis nisi officium pietatis inpleret?*; *non utique infirmitatis, sed pietatis ista est subiectio* (against the Arians); *deferebat ... simulato patri: et miraris, si deo detulit?*; *disce quid parentibus tuis debeas*. |
| | Bede, *In Luc.* I | D | Repeats Ambrose (*Quid enim magister virtutis ...*); *Quantum pietatis simul in Domino et humilitatis exemplum*; Mary kept the words *quasi ruminanda*. |
| | Bernard, *Super Missus est* I.7-8 | D | *Quis, quibus? Deus hominibus ... subditus erat Mariae, nec tantum Mariae, sed etiam Joseph propter Mariam*; *quod Deus feminae obtemperet, humilitas absque exemplo; et quod Deo femina principetur, sublimitas sine socio*; I.8: *Disce, homo, obedire; disce, terra, subdi ... Deus se hominibus subdit*. |
| | Durandus, *Rationale* VI.18 | L | The Gospel teaches humility of mind *Christi exemplo, de quo ibi legitur, quod parentibus subditus erat*. |
| | Alphonsus Liguori, *Incarnation*, p. 266 | D | The Son "made himself also the servant of his creatures; that is to say, of Mary and Joseph: And he was subject to them." |
| | Origen, *Hom. in Luc.* 20 | C | *Discamus, filii, subjecti esse parentibus nostris: major minori subjicitur*; Joseph, *sciens majorem esse subjectum, trepidus moderabatur imperium*. Context only. |
| Gospel: Lk 2:52 | Bede, *In Luc.* I (PL 92:350D) | D | *Hic locus Manichaeos pariter et Apollinaristas expugnat, ostendens Dominum veram carnem, veram habere et animam*; *Nam sicut carnis est aetate, sic est animae sapientia proficere et gratia. Quae tamen in sapientia nullatenus proficeret, si naturalem intelligentiam quae hominibus rationis causa concessa est, non haberet*; *Non quia hoc susceptor Deus eguit, praesertim cum supra plenus sapientia puer fuisse describatur, sed quia hoc pro remedio nostrae salutis effectus piae susceptionis elegit, ut dum caro et anima rationalis a Deo suscipitur, utraque pariter salvaretur.* |
| | Cyril of Alexandria, *Comm. in Luc.* on 2:40 (PG 72:505; passage luke-02-40-47) | D | Said κατὰ τὸ ἀνθρώπινον; he advances in wisdom οὐ προσθήκην σοφίας δεχόμενος, καθ' ὁ νοεῖται Θεὸς, but as the Word extends, in step with the body's age, κατὰ βραχὺ τῆς σοφίας τὴν ἔκφανσιν; Προκόπτει δὲ ἡλικίᾳ μέν σῶμα, σοφίᾳ δὲ ψυχή; Θεότης γὰρ οὐδετέραν ἐπίδοσιν ἐπιδέχεται. Citing 2:52, he advanced διὰ τοῦ γινώσκεσθαι πολλοῖς ὅτι τοιοῦτός ἐστιν. |
| | Cyril of Alexandria, *Comm. in Luc.* on 2:52 (PG 72:507; passage luke-02-48-52) | D | οὐ καθ᾽ ὁ Λόγος ἐστὶ καὶ Θεὸς προκόπτειν εἴρηται; ever more wondered at, and the advance is, ὡς ἔστι μᾶλλον εἰπεῖν ἀληθέστερον, of the wonder (τῆς τῶν θαυμάτων ἕξεως) in the beholders' minds; οὐχ ἡ σοφία προέκοπτεν, ἀλλ᾽ ἐν αὐτῇ τὸ ἀνθρώπινον; Luke wrote "Jesus", not "the Word", advanced. |
| | Aquinas, *ST* III q.12 a.2 s.c., ad 1 (English Dominican) | D | S.c.: he "advanced in human wisdom" (Ambrose), acquired "by the light of the active intellect". Ad 1: infused and beatific knowledge he had "perfectly" "from the beginning" and did not advance in them; by acquired knowledge he "did not know everything from the beginning, but step by step". |
| | Ambrose, *Exp. Luc.* II.63 | D | *qui secundum carnem utique sapientia dei inplebatur et gratia*. |
| Offertory: Lk 2:22 | Ambrose, *Exp. Luc.* II.55-56 | D | *quid sit autem in Hierusalem sisti domino ...*: *circumcisus enim uitiis dominico dignus iudicabatur optutu*; the law's *omne masculum adaperiens uuluam sanctum domino uocabitur* is fulfilled in the one truly holy. |
| Collect, Secret, Postcommunion | (no Scripture) | | No witness read comments on these prayers. Their relation to the readings is the study's synthesis (research/interpretations.md), labelled as such. |

## 5. Witness register

| Author | Standing (author-standing-v1) | Use here |
| --- | --- | --- |
| Ambrose | father | D on Lk 2:22, 2:42-52; carries readings 1 and 2 |
| Augustine | father | D on Ps 26:4 and Ps 83:2-3, 5; J for the Gradual (*En.* 26 II.7); carries reading 4 |
| Bede | father | D on Lk 2:42-52 and Prov 23:25; carries readings 1, 2 and 3; supports the Gospel element of reading 4 |
| Cyril of Alexandria | father | D on Lk 2:48-52 and Isa 45:15; carries readings 2 and 3 |
| Jerome | father | D on Isa 45:15; carries reading 3 |
| John Chrysostom | father | D on Col 3:12-17; supports the Epistle element of readings 1 and 4 |
| Bernard of Clairvaux | doctor | D on Lk 2:48, 2:51; carries reading 1 |
| Thomas Aquinas | doctor | D on Col 3:12-15 and Lk 2:52 |
| Robert Bellarmine | doctor | D on Ps 26:4 and Ps 83; J for the Gradual |
| Alphonsus Liguori | doctor | D on Lk 2:51 |
| Cornelius a Lapide | ecclesiastical writer | D on Prov 23:24-25 (literal sense) |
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

**Agreement.** Cyril and Bede place the advance in the assumed humanity, the body in stature and
the soul in wisdom, and neither puts growth in the Godhead. Cyril, on 2:40 (PG 72:505): Προκόπτει
δὲ ἡλικίᾳ μέν σῶμα, σοφίᾳ δὲ ψυχή; Θεότης γὰρ οὐδετέραν ἐπίδοσιν ἐπιδέχεται; and on 2:52 (PG
72:507), the advance is not said of him καθ᾽ ὁ Λόγος ἐστὶ καὶ Θεὸς but of τὸ ἀνθρώπινον, since
Luke wrote "Jesus", not "the Word". Bede, on 2:52 (PL 92:350D): *sicut carnis est aetate, sic
est animae sapientia proficere et gratia*, and the God who assumed did not need it (*Non quia hoc
susceptor Deus eguit*). Ambrose says only that he was filled *secundum carnem* with the wisdom of
God and with grace (II.63).

**Each author's own clauses.** Cyril: the Word extended the disclosure of his wisdom little by
little, in step with the age of the body (κατὰ βραχὺ τῆς σοφίας τὴν ἔκφανσιν, on 2:40); on 2:52
the advance is "more truly" the growth of wonder in those who saw him. Bede: the soul could not
advance *si naturalem intelligentiam ... non haberet*; the verse proves a true flesh and a true
soul against the Manichaeans and the Apollinarists; the advance was chosen *pro remedio nostrae
salutis*, that flesh and rational soul, both assumed, might both be saved. Aquinas (*ST* III q.12
a.2 s.c., ad 1): a real advance in acquired knowledge, gained step by step by the active
intellect; infused and beatific knowledge, perfect from the beginning, did not grow.

**The difference these texts carry.** A difference of explanation: what the soul's advance in
wisdom consists in. Cyril accounts for it by the Word's gradual disclosure of a wisdom already his
and judges the beholders' wonder the truer account on 2:52; Aquinas affirms that the human mind
acquired, step by step, knowledge it did not have from the beginning. Bede grounds the advance in
the soul's natural intelligence and does not say whether anything was added to what the child
knew. The texts carry no contradiction: Cyril's denials of added wisdom are each qualified "as
God" (καθ' ὁ νοεῖται Θεὸς; ὡς Θεοῦ), and he does not say in terms that the human soul acquired
nothing. No passage read has one of these authors answer another. Reading 3 in
research/interpretations.md presents the three explanations side by side, does not stage Cyril
against Bede, and gives none of them as the Church's single sense.

### 8.2 Who is meant by "thy father" (Lk 2:48)

Cyril: Mary said "your father" because of the Jews' suspicion, knowing the truth. Bede: Joseph is
called father *pro fideli ministerio*, by the Evangelist and by Mary. Origen (context only): one
*ob partum*, the other *ob obsequium*. Augustine's *Sermo* 51, the fullest patristic treatment,
was not read (section 10).

### 8.3 Whether Mary is reproved (Lk 2:48-49)

Ambrose: *hic mater arguitur, quia adhuc quae humana sunt exigat*. Bernard reads the same words
as the sublimity of a creature who commands God, and Bede as Christ raising their minds without
blaming their search. The study states both and does not reconcile them.

### 8.4 The house of the Lord (Ps 26:4)

**Agreement.** The one thing asked is the eternal house: Augustine, *En.* 26 II.7-9 (*dies vitae
aeternae unus dies est sine occasu*) and 83.8 (*possident Jerusalem coelestem*); Bellarmine, Ps 26
expl. 4 (heaven, "not only the true, but even the literal meaning") and Ps 83 expl. 1-2 (the
"many mansions in my Father's house", not "that one of timber").

**Disagreement.** Whether the dwelling is also had in this life. Augustine's first exposition
(I.4) reads *ut inhabitem in domo Domini omnes dies vitae meae* as *ut quamdiu in hac vita sum,
nullae adversitates me excludant de numero eorum qui unitatem et veritatem dominicae fidei per
orbem terrarum tenent*. Bellarmine denies it: "while here on earth ... we do not dwell with, but
rather walk with God; nor do we rest in his house, but in his tent." Reading 4 records this as a
disagreement and not as a combined account. Bellarmine also rejects the reading of the house
"where the ark of the covenant lay", which he attributes to "some" and which no witness read
defends; and he judges heaven to be the literal sense of Ps 26:4 and of the tabernacles of Ps
83:2, which reading 4 sets beside its literal sense.

## 9. Chronology inspected

research/chronology.toml, chronology-annotations.tex and chronology-table.tex were generated on 16
December 2026 with `tools/tpt proper-chronology record --write` and `annotations --presentation
orientation-v4 --write`. Every row was read against its passage:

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

- Augustine, *Sermo* 51 (Joseph's fatherhood, Lk 2:48): not held; not read. A lead for the next
  stage.
- Augustine, *De consensu* II and *Quaestiones evangeliorum*; Cornelius on Luke and Colossians;
  Cyril on Lk 2:22; Origen *Hom.* 14 (context only); Gregory of Nyssa, Basil, Chrysostom,
  Epiphanius and Theophylact named by the *Catena*: held or locatable, not read.
- Cassiodorus on Ps 26 and 83; Aquinas *Super Ps.* 26; Lombard: in restricted or unread scans.
- No witness read comments on the Collect, Secret or Postcommunion, or on *Rex* in the Alleluia.
  This is a statement about the witnesses named in 3.1 and section 6, not about all literature.
- Anthony of Padua: the held Sunday sermons are those after
  Pentecost and a hosted compilation; no sermon for this Sunday was found in them by word
  search. Sicard's reason for the Gospel, promised "inferius", was not read in research; the
  source-registration stage read it in V.10 (section 6).
- The institution or extension of the feast is not stated anywhere in this research. Only the
  books show that the 1862 Pustet lacks the formulary and the 1922 Mame prints it.
- research/context.md leaves open whether the *Asperges* is done; this research did not settle
  it. The Breviary rule behind RGMR 431 a (Gloria), also left open there, is bound in iteration 1
  (section 14.4).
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
- The negative statements of section 10 are bounded by the holdings named in section 3.1, the
  discover runs of 16 December 2026 and the word searches named.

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

## 14. Research iteration 1

Research stage (iteration 1) of the same run, 16 December 2026, answering the research review.
Every witness named here was re-read at the locus given; nothing new was retrieved except the
rubric of 14.4, which is a registered passage.

### 14.1 Lk 2:52 (section 8.1; reading 3)

Cyril's comment on 2:40 (PG 72:505, registered Greek passage luke-02-40-47) and on 2:52 (PG
72:507, luke-02-48-52) were re-read whole. The κατὰ βραχὺ clause and the parallel of body and soul
are in the comment on 2:40, which itself cites 2:52; the earlier record cited the clause "on
2:52" and set Cyril against Bede on a point they share. Bede on 2:52 (PL 92:350D) was re-read on
the research stage's 300-dpi crops of artifact PDF p. 179, including the sentences after *et
gratia* (*Quae tamen ... salvaretur*), which the earlier record did not give. Aquinas is now
credited only with what the bound s.c. and reply 1 say; the earlier words "not only in its
showing" are not in those passages and were removed. Section 8.1 and reading 3 now state the
agreement, each author's own clauses and the one difference the texts carry.

### 14.2 Ps 26:4 (section 8.4; reading 4)

Bellarmine, Ps 26 expl. 4 and Ps 83 expl. 1-2, and Augustine, *En.* 26 I.4, II.7-9 and 83.8, were
re-read in their registered passages. Reading 4's controlling claim now states only what Augustine
and Bellarmine agree on (the eternal house); Augustine I.4's this-life reading and Bellarmine's
denial ("nor do we rest in his house, but in his tent") stand as a disagreement; Bellarmine's
judgment of the literal sense stands beside reading 4's literal sense; Bede and Chrysostom are
moved to support for the Gospel and Epistle elements, since neither expounds the psalms' house.
Augustine's own join of Ps 26:4 to Ps 83:5 (*En.* 26 II.7) is now credited to him beside
Bellarmine's. It is a supporting citation inside a passage on Ps 26:4 and takes no Scripture edge
(section 13.1).

### 14.3 Chrysostom on Col 3:12-15 (section 4; reading 1)

The bound NPNF passage (Hom. 8, physical lines 26655-26769) was re-read. It does not contain "as a
garment" or "bowels of mercy", which the earlier matrix printed as his words; its lemma is "A
heart of compassion". The matrix and reading 1 now quote only its words, and the new man's
garments are credited to Aquinas alone (*debetis induere novi hominis partes, sc. virtutes*).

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

### 14.5 Other corrections

- Bede's *utramque suam reverenter pandere coepit atque aperire substantiam* is on 2:42 (PL
  92:348D), not on 2:48-49, and the earlier quotation dropped *reverenter*; his *quasi paterno
  jure* is on 2:42-43 (349A), not on 2:46. Both were re-read on the crops of PDF pp. 178-179.
- "First" showing is credited to Bede, Cyril and (in support) Rupert, not to Ambrose, who names
  only the two generations; "humility without example" to Bernard; Alphonsus has his own clause.
- Bede on Prov 23:25 (PL 91:1007, re-read on the research crop of PDF p. 508) is the believer
  regenerated in baptism, with the priest's clause; any application of the verse to Christ's
  Father and Mother is marked editorial.

### 14.6 Records written

research/interpretations.md and this record (sections 1, 4, 5, 8.1, 8.4, 10 and 14);
research/source-bindings.toml (binding 33's context restated; binding 54 added);
research/source-dispositions.toml (binding 33 re-pinned; a not-commentary row for binding 54, so
58 rows over 54 bindings). No appointment, chronology record or review dependency changed.

## 15. Source registration, iteration 1

Source-registration stage (iteration 1) of the same run, 16 December 2026, after research
iteration 1. research/source-dispositions.toml now has 58 rows over 54 bindings: 32 rows (29
bindings) admitted, 11 rows (10 bindings) deferred, and 15 not commentary (the Missals, Lasance,
the Douay text, the numbering table and the Breviary rubric of 14.4). Every row's binding digest,
source and fingerprint agree with research/source-bindings.toml.

- **Witnesses read in research iteration 1.** Every witness that section 14 names as re-read is
  already bound: Cyril on Luke (bindings 19 and 20), Bede on Luke and on Proverbs (17 and 18, on
  the research stage's page crops), Aquinas (25 and 26), Augustine's Latin (35 and 36),
  Bellarmine (40 and 41), Chrysostom, *Hom.* 8 (32), and the rubric (54). No new bytes were
  retrieved and no witness is unbound, so no passage or Scripture edge was added at this stage.
- **The rubric.** Binding 54 is the registered verified passage of *Rubricae generales
  Breviarii* n. 237, whose text gives the Te Deum *in omnibus festis* (c). It is rubrical text,
  not commentary, and takes no Scripture edge.
- **Bede, *In Luc.*.** The corrected loci of 14.5 (348D on 2:42; 349A on 2:42-43; 350D on 2:52)
  lie within the deferred row's columns (348D-350D) and its candidate extent, Luke 2:42-52. The
  row and its missing criteria are unchanged.
- **Bindings restated.** Binding 17 (Bede, *In Luc.*) said that it carries reading 4; after
  research iteration 1 it supports only that reading's Gospel element. Binding 32 (Chrysostom,
  *Hom.* 8) named readings 1 and 4; reading 4 cites *Hom.* 9 (binding 33), so binding 32 now
  names reading 1 alone. Both rows were re-pinned to the new digests. Their dispositions did not
  change.
- **Still reported, not repaired.** The items of 13.4 and 13.5 stand: there is no work record for
  Bede's *In Proverbia*, and the Latin and English ledgers have no rows for the chants.
