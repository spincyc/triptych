# Research scope: Octave Day of the Nativity (1962)

Research record for `liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity`,
written on 16 December 2026 in the research stage (iteration 0) of proper-study run
`1a232bf78b476838` by a Claude Code harness subagent (model `claude-opus-5-5`, provider `claude`).
The readings are in research/interpretations.md, the verified text in propers/verified.md, the
machine pulls in propers/retrieved.txt, the library bindings in research/source-bindings.toml and
the chronology in research/chronology.toml, research/chronology-annotations.tex and
research/chronology-table.tex. Revised on the same day in the research stage (iteration 1) of the
same run, by a fresh Claude Code harness subagent (model `claude-opus-5-5`), in answer to the
research review's findings; section 16 lists what changed and why. Checked again at its witnesses, corrected
and added to on 23 December 2026 in the research stage (iteration 0) of run `6ecfa939b7ba9a13`, by a
fresh Claude Code harness subagent (model `claude-opus-5-6`); section 17 lists what changed. Where
sections 13, 15 and 16 describe the earlier run, they stand as its history.

## 1. Publication mode and identity

- **Mode.** Complete, in the ordinary appointed-text mode. research/context.md records that no
  reference-only target is authorized, and nothing found here calls for one: every element's Latin
  has a public-domain antecedent read on page images (section 2).
- **Identity.** *In octava Nativitatis Domini*, 1 January, I classis, white, *Statio ad S. Mariam
  trans Tiberim*, in the 1962 *Missale Romanum* (printed pp. 33-34, nos. 226-235), with the
  Preface of the Nativity (no. 1073) and the *Communicantes* of the Nativity *et per octavam* (no.
  1093). Calendar key `octava-nativitatis-domini` in `src/sources/calendars/roman-1962/propers.yaml`.
- **The 1960 decree behind the title and rank.** The *Calendarium Breviarii et Missalis Romani* and
  the *Variationes in Breviario et Missali Romano* (AAS 52, 1960), read in the registered checked
  transcription (bound; section 16): the *Calendarium* lists *1 OCTAVA NATIVITATIS DOMINI I cl.* (p.
  686); *Variationes* caput I, n. 6 a, makes *Dies octavus Nativitatis Domini (1 ianuarii)* a
  first-class liturgical day (p. 706), and n. 12 a changes the name *festi Circumcisionis Domini, in
  « Octava Nativitatis Domini »* (p. 707); caput IV, n. 22, makes 2-5 January ferias of Christmastide
  whose Mass *dicitur ut die 1 ianuarii, cum Gloria et praefatione de Nativitate, sine Credo et
  Communicantes proprio* (p. 709). research/context.md reported the first three correctly; they were
  not bound until this iteration.
- **Occurrence.** Friday 1 January 2027, with Gloria and Credo, no commemoration, last Gospel Jn
  1:1-14 (research/context.md, which gives every locus). Nothing competes with the day: RG 91 puts it
  in row 5, among the first-class days. It is also the first Friday of the month, which adds
  nothing: the votive Masses of the Sacred Heart are of the third class (RGMR 385 b), can be said only
  on days of the third and fourth class (RGMR 384) and are not commemorated when forbidden (RGMR 386
  d). The registered ICRSP Ordo entry for the date (bound; a corroborating witness of one institute,
  not an authority over the rubrics) gives the same title, class, colour, Gloria, Creed, Preface and
  *Communicantes*. The page itself (p. 34) prints *Credo.* after the Gospel and directs *Præfatio et
  Communicántes de Nativitate*; its rubric for 2-5 January confirms that the Credo and proper
  *Communicantes* belong to 1 January and not to the ferias after it, as AAS 52 n. 22 says. The
  Missal's *Calendarium* for January (PDF p. 47) and *Rubricae generales* p. XV (PDF p. 13: RG 67, the
  octave of the Nativity as an octave of the second class whose eighth day is of the first class; RG
  72 a, Christmastide to None of 5 January) were re-read on page images in iteration 1. The other
  rubric pages that research/context.md cites (PDF pp. 15-17, 26, 29-33) were read on page images in
  the resolve-context stage of run `6ecfa939b7ba9a13`; this stage re-read RGMR 384-386 and 444-461 on
  the text layer of PDF pp. 26, 30 and 31. They are named in binding 1's loci.
- **Elements.** Twelve, with the keys proposed in research/context.md: `introit`, `collect`,
  `epistle`, `gradual`, `alleluia`, `gospel`, `offertory`, `secret`, `preface`, `communicantes`,
  `communion`, `postcommunion`. No Sequence, Tract or alternative reading is printed. The Canon page
  with the *Hanc igitur* (printed p. 305, PDF p. 386, read on the image) has a proper form only for
  the Easter Vigil and Pentecost and their weeks, so the ordinary form is said. All are verified on
  the page images.
- **The older titles.** Mame 1922 and Pustet 1862 head the Mass *In Circumcisione Domini et Octava
  Nativitatis*, Lasance "The Circumcision of Our Lord Jesus Christ", Guéranger "The Circumcision of
  our Lord, and Octave of Christmas Day", Schuster "Octave of our Lord" (with a note that the
  present designation is "The Circumcision of our Lord and Octave of the Nativity"), Durandus *De
  festo Circumcisionis*. The 1962 title names the octave only; the Gospel is the Circumcision's.
  The study uses the 1962 title and may name the older one as history.

## 2. Text control, rights and English

- **Textual control.** The 1962 CMAA facsimile, read on page images (propers/verified.md,
  *Provenance*). All twelve elements agree with research/context.md's transcription word for word,
  with conclusions, accents and pointing.
- **Latin publication basis.** Mame 1922 for all ten formulary elements and for the Preface and
  *Communicantes*; Pustet 1862 as the earlier witness and as the control for the Mame misprint
  *prætitísti* (propers/verified.md, *The publication basis of the Latin*). The three orations'
  ledger rows already rest on the Pustet (`roman-1962-proper-latin-provenance-v1.toml`); the seven
  scriptural elements have no ledger rows (section 11).
- **English.** Lasance 1945 prints English for every formulary element of this Mass on its own
  pages, printed pp. 167-169, read on 300-dpi page images. Its Latin column has a misprint in the
  Collect (*ipsum … quem*), which is why the ledger refused the own-day source; its English is
  sound and is the same English as the Saturday Mass of Our Lady (p. 1403), which the ledger uses.
  For the Secret, Lasance prints its own English on p. 169, different from the Septuagesima English
  the ledger uses (section 11). The Douay-Rheims carries the Gospel, the Introit verse, the Gradual,
  Offertory and Communion (with the cuts disclosed) and the Epistle's body; it cannot carry the
  Introit antiphon or the Alleluia verse's wording (propers/verified.md, *Recommended display*).
  Cummiskey 1861 is a second English for the orations (tracked transcription inspected; page images
  not read). For the Preface and the *Communicantes* Lasance's English at pp. 798-800 is now read and
  bound (propers/verified.md, *English*): the Preface through its verified passage and on the page
  image, the head of the *Communicantes* in its tracked transcription and on the images of pp.
  799-800. Lasance's Preface renders *cum Thronis et Dominationibus* as "with the
  dominions and powers", which the study should not silently correct.
- **Rights.** The Lasance edition's rights holding is
  `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`; the facsimile rule is
  `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`. Patristic and
  commentator witnesses are quoted from registered artifacts whose `rights_status` is
  `public-domain`, except the licensed Jerome on Isaiah (Wikisource text), Jerome on Titus
  (Sabbatismus), Ambrosiaster on Titus and Cyril on Isaiah (Sophia Scriptura), which the study
  quotes briefly and attributes. Added in iteration 1: the Athanasian *Expositiones* Greek and the
  Marietti 1929 Aquinas and 1866 Bellarmine printings are public domain; the Sophia Scriptura
  English of the *Expositiones* and Cornelius's lapide.org Latin are licensed (brief quotation,
  attributed); the Corpus Thomisticum edition of *Super Hebr.* is restricted, so the study quotes
  Aquinas on Hebrews from the Marietti page and only briefly; the AAS 52 transcription is admitted
  on the qualified public-domain basis its record states. Added in run `6ecfa939b7ba9a13`: Swete's
  Greek of Isaiah is quoted from the registered CC BY-SA 4.0 verse text (attributed) and controlled by
  the 1905 page; the Corpus Thomisticum *Super Isaiam* is restricted (brief quotation only); Leo's
  sermons are paraphrased from the registered Spanish (CC BY-SA 4.0); Bede *In Lucam* is public domain.

## 3. Search method

`tools/commentary-work-index discover --numbering vulgate --max-results 1000`, uncapped, on
2026-12-16 for Isa 9:6, Ps 97:1, Ps 97:2-4, Ps 97:3, Tit 2:11-15, Heb 1:1-2, Lk 2:21, Ps 88:12 and Ps
88:15. `tools/commentary-work-index formulary --calendar roman-1962 --mass
octava-nativitatis-domini`: "40 loci compared on their elements; 0 listed, 0 structural". The
liturgical commentators were therefore found by direct search of the held texts (section 6). In
iteration 1, `discover` was run again, uncapped, for Ps 97:1-4, Ps 88:12, Ps 88:15, Tit 2:11-15 and
Heb 1:1-2, after the source-registration stage had added edges; the rows of section 3.1 for those
passages give what it listed and what was done with each holding.

In run `6ecfa939b7ba9a13` (23 December 2026) the library's passage-to-verse index
(`src/sources/commentary/fragment-loci/`, the files for Isaiah, Psalms, Titus, Hebrews and Luke) was
read directly for every registered passage whose extent touches an appointed verse. It showed holdings
that the first list lacked or had left unread; those read are entered in section 3.1 with the run's name.
`discover` and `formulary` themselves were not run again in that run, so the list of works that the
library does not hold is that of 16 December.

The biblical contexts were read in the Douay, with the Clementine for the appointed verses: Isa
9:1-7; Ps 97 whole; Ps 88:1-5, 12-21, 27-30 (the oath to David and the throne); Tit 2:1-15 and
3:4-7; Heb 1:1-14; Lk 1:31-35 and 2:1-21; Gen 17:9-14; Lev 12:2-4; Col 2:11-12. The Septuagint
form of Isa 9:6 was read in the registered Brenton English (its 9:5) and in Swete's Greek (its 9:6),
in the registered verse text and on the 1905 page (vol. III, printed p. 116).

### 3.1 Holdings and what was done with them

| Passage | Read | Not read, with the reason |
| --- | --- | --- |
| Lk 2:21 | Ambrose, *Exp. in Lc.* II.55-57 (Migne Latin, Wikisource); Bede, *Hom.* I.11 (PL 94, Hom. X, cols. 53-58), in the tracked OCR and, for every sentence quoted, on the page images of PL 94 (Internet Archive leaves n32-n34, fetched 2026-12-16; registered by the source-registration stage, section 13); Cyril of Alexandria, *Comm. in Lc.*, Payne Smith's Sermon III on 2:21-24 (English); Bernard, first and second sermons *In Circumcisione* (1921 Dublin English, printed pp. 423-433), with the third, on the eighth day, which that edition heads "for the Octave of the Feast of Circumcision" (pp. 435-446), read in run `6ecfa939b7ba9a13`, and the translator's note on the efficacy of circumcision at p. 419 (in the preceding sermon, on the martyrs of Christmas week); Bede, *In Lc.* I on 2:21 (PL 92, the registered verified passage), read in the same run; also in that run Cyril's Greek (PG 72, registered and OCR-damaged; the Codex Zacynthius scholium 081-4 has part of it), Ambrosiaster, *Quaest.* 50 (CSEL 50), Aquinas, *ST* III q. 37 a. 3 *ad 2*, and Cornelius a Lapide on 2:21 (Latin, for context); Aquinas, *ST* III q. 37 aa. 1-2 (Corpus Thomisticum Leonine text) and q. 70 a. 4 (Gutenberg English Dominican text); the *Catena aurea* on Lk 2:21 (Oxford English, uncorrected OCR, printed pp. 76-79); Origen, *Hom. in Lc.* XIV (Jerome's Latin; context only) | Chrysostom: no held homily on Lk 2:21. Cornelius's synopsis of Luke 2, and the Spanish of Bernard's sermons: held, not read. Bernard's sermons in the 1909 Washbourne English (p. 135ff.): held, not read; the 1921 English was read. Bernard's Latin: held only as the facing text of a registered remote bilingual EPUB, whose publisher now serves different bytes, so it could not be read at its registered hash; no Latin of Bernard is quoted (section 13). |
| Isa 9:6 | Jerome, *In Is.* III on 9:6 (Wikisource Migne text, Vallarsi markers 133-134); Cyril of Alexandria, *In Is.* on 9:6, in the registered PG 70 Greek (OCR-damaged) and the registered English; Brenton's English of the Septuagint (Isa 9:5 there); Swete's Greek (Isa 9:6 there), with his apparatus on the 1905 page; Aquinas, *Super Is.* c. 9 lect. 1 on 9:6-7 (Corpus Thomisticum HTML, restricted; re-fetched and hash-matched), read in run `6ecfa939b7ba9a13`; Cornelius a Lapide on Isa 9:6 (registered verified Latin passage), Eusebius, *Comm. in Is.* 9.2 and *Eclogae* IV.7, and Hesychius's one-sentence heading on 9:1-7 (registered English), read in the same run for context; Bernard, *Hom. super Missus est* III.14 (PL 183, registered Latin), read in the same run | Basil, Theodoret (censured; section 5), Lyra, Denis, Hugh, Albert: located by discover, not read: the verse is carried by two Fathers and a Doctor who expound the title itself. |
| Ps 97:1-4 | Augustine, *En. in Ps.* 97.1-4 (Migne Latin, Wikisource part 10, lines 149-155); Cassiodorus, *Exp. Ps.* 97 (Monumenta Latin, whole); the *Expositiones in Psalmos* printed under Athanasius's name, Ps 97 whole (registered PG 27 Greek, PG 27:419-420, with the registered English beside it), read in iteration 1; Bellarmine, *Explanatio in Psalmos* 97, explanations 1-4 (O'Sullivan's abridged English, Duffy 1866), read in iteration 1 in the registered web text and, for explanations 2-4, on the 1866 page image (printed p. 307); Athanasius, *Ep. ad Marcellinum* 25-26 (PG 27, registered Greek and English), read in run `6ecfa939b7ba9a13` | Theodoret, *Interpretatio* on Ps 97 (registered PG 80 Greek and English): located, not read; he is censured (section 5) and could supply context only. Eusebius, *Commentaria in Psalmos* on Ps 97, and Hesychius's fragments on Ps 97 (registered Greek and English): located, not read; ecclesiastical writers, and the Greek tradition is sampled here through the Athanasian *Expositiones*. Didymus's fragments and Origen's *Selecta* on Ps 97: located, not read; both writers are censured. Peter Lombard: the only held chapter of his gloss is Ps 84, so nothing on Ps 97 is held. Hugh of Saint-Cher: the held chapters are Pss 83, 94 and 117, so nothing on Ps 97 is held. Lyra, Albert, Denis, Jerome's *Commentarioli* and *Tractatus*: `discover` lists no holding. Hilary: his *Tractatus* is held only in its *instructio*; `discover` lists no Hilary treatment of Ps 97. |
| Ps 88:12, 15 | Augustine, *En. in Ps.* 88, s. 1, 12-15 (Migne Latin, Wikisource part 9, lines 160-163); Cassiodorus, *Exp. Ps.* 88 (his vv. 11 and 14); the Athanasian *Expositiones* on Ps 88 (registered PG 27 Greek, PG 27:383-396, with the English), read in iteration 1 at vv. 10-16: it comments on 88:12-13 and passes from 88:14 to 88:16 without a word on 88:15; Bellarmine on Ps 88, explanations 11-14 (his numbering omits the title, so his 11 and 14 are the Vulgate's 88:12 and 88:15), read in iteration 1 in the registered web text and on the 1866 page image (printed p. 272) | Theodoret on Ps 88: located, not read (censured). Eusebius on Ps 88: read at 88:15 only, for context, in run `6ecfa939b7ba9a13`. Hesychius on Ps 88: located, not read (ecclesiastical writer; the Greek tradition is sampled through the *Expositiones*). Didymus and Origen's *Selecta* on Ps 88: located, not read (censured). Peter Lombard and Hugh of Saint-Cher: no chapter of Ps 88 is held (as for Ps 97). Lyra, Albert, Denis: no holding listed. Hilary: no treatment of Ps 88 listed. |
| Tit 2:11-15 | Chrysostom, *Hom. in Tit.* 5 (PG 62 Greek, line 5 of the artifact; the registered English reading compared); Jerome, *In Tit.* on 2:11-14 and, in run `6ecfa939b7ba9a13`, on 2:15 (Latin); Ambrosiaster, *In Tit.* on 2:11-15 (PL 17 Latin, OCR-damaged); Aquinas, *Super Tit.* c. 2 lect. 3 on 2:11-15, read in iteration 1 on the page images of the registered public-domain Marietti 1929 vol. II (printed pp. 272-274, PDF pp. 280-282; re-fetched and hash-matched); Cornelius a Lapide on Tit 2:11-13 (registered verified Latin passage), read in iteration 1 for 2:13 only | Theodoret on Titus (registered Greek and English): located, not read (censured). Theophylact on Titus: located, not read (ecclesiastical writer; held only inside a container). Hugh of Saint-Cher: no chapter of Titus is held (the held chapters are Pss 83, 94, 117). Lyra, Peter Lombard's *Collectanea*, Denis, Rabanus: `discover` lists no holding. Cornelius on Tit 2:14-15: held, not read. |
| Heb 1:1-2 | Chrysostom, *Hom. in Hebr.* 1.1-2 (PG 63 Greek, line 2 of the artifact; the registered English compared); Aquinas, *Super Hebr.* c. 1 lect. 1 on 1:1-2, read in iteration 1 whole in the registered Corpus Thomisticum HTML (restricted; re-fetched and hash-matched) and, for printed p. 290, on the page image of the same Marietti 1929 vol. II (PDF p. 298); Cornelius a Lapide on Heb 1:1 (registered verified Latin passage), read in run `6ecfa939b7ba9a13` | Chrysostom, *Hom. in Hebr.* 2-3, which return to 1:2 (*heir of all things*, *by whom also he made the worlds*, words the Alleluia does not sing): searched for the appointed words in the registered English, not read whole. Theodoret on Hebrews: located, not read (censured). Theophylact: located, not read (ecclesiastical writer; held in a container). Hugh of Saint-Cher: no chapter of Hebrews is held. Lyra, Peter Lombard, Denis: no holding listed. Bernard, *Super Missus est* 4.11, and Clement of Alexandria, *Adumbrationes* on 1 Pet 4: located as passages that cite Heb 1:1 while expounding Lk 1:38 and 1 Pet 4; not read, and they would be analogues, not exegesis of Heb 1:1-2. |
| Orations, Preface, *Communicantes* | No Father expounds them. Ambrose II.56-57 on the virginal birth is used as illumination (reading 1). Leo, *Sermones* 22.2, 22.4 and 24.1 (the second and fourth on the Nativity), read in run `6ecfa939b7ba9a13` in the registered tracked Spanish: he expounds the mystery these prayers name, not the prayers, and is used as illumination only | The rest of Leo's Christmas sermons: the paragraphs of *Serm.* 21-24 were read through in part to find these three; *Serm.* 25-30 were not read. Ephrem, *Hymni de nativitate*: not sought. |

## 4. Passage-by-passage reception matrix

Roles: **D** direct exegesis of the appointed words; **J** an author who himself joins two of
this Mass's texts; **L** a commentator on this Mass (section 6); **C** context. English of Payne
Smith, the 1921 Bernard, the Oxford *Catena*, Guéranger and Schuster is the translator's; other
English is this stage's paraphrase. A censured writer (section 5) supplies context only.

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| Introit: Isa 9:6 | Jerome, *In Is.* III on 9:6 | D | Gives the Hebrew's six names and the Septuagint's Latin *magni consilii nuntius*; the Seventy, in awe of calling a child God, put *magni consilii Angelum*, *quod in Hebraico non habetur*, for the six names. *Magni consilii Angelus est, qui nuntiavit nobis abjiciendum pro tempore Israel, et gentes esse salvandas.* On 9:7 he says that the one Hebrew word he had rendered *principatum* in 9:6 he renders *imperium* there: *Pro quo nos supra principatum, hic imperium vertimus*. The shoulder: *vel quod crucem suam ipse portaverit: vel per humerum ostendens brachii fortitudinem* (Isa 52:10; 53:1). The six names are to be read separately, not in pairs. |
| | Cyril of Alexandria, *In Is.* on 9:6 | D | "A child was born to us" refutes the Manichaeans' birth in appearance; the Son is given not for himself but to renew us. The shoulder: some read the cross, *ἔχει δὲ τὸ πιθανὸν ὁ λόγος, καὶ οὐκ ἀτιμαστέον*, but the prophet seems to mean strength. *Κέκληται δὲ καὶ μεγάλης βουλῆς Ἄγγελος, δῆλον δὲ ὅτι τοῦ Θεοῦ καὶ Πατρός* (Jn 3:33-34; 15:15). |
| | Aquinas, *Super Is.* c. 9 lect. 1 (Corpus Thomisticum [84968]) | D | We received him in our nature at the birth, in our knowledge at the Father's witness (Matt 17), and in divine reverence through the passion (Phil 2). *Et factus est principatus, idest crux, per quam in principatum exaltatus est* (Jn 19:17). The names are read in pairs of divine and human: wisdom, power, abounding goodness. The Jews expound the verse of Ezechias, but his kingdom was not made firm for ever and the names mean divine eminence: *Propter quod Septuaginta subticuerunt, et posuerunt loco illorum, magni consilii Angelus*. A closing note gives nine ways he is given to us, among them as teacher, shepherd, food and price. |
| | Bernard, *Hom. super Missus est* III.14 (PL 183:78, Latin) | D | Applies *natus* and *datus* to the hearers: *Jam de nobis nato et dato faciamus ad quod natus est et datus. Utamur nostro in nostram utilitatem, de Salvatore salutem operemur*. The child is set in the midst: we are to become children like him, meek and humble of heart, so that God be not made a small man for nothing. We are to offer him to the Father for our sins, *quoniam ad hoc ipse natus et datus est nobis*. A homily on Lk 1, not on this feast. |
| | Eusebius of Caesarea, *Comm. in Is.* 9.2 and *Eclogae propheticae* IV.7 (registered English) | C | The *Eclogae* sets the Seventy's *Angel of Great Counsel* beside the names in Aquila and Symmachus, says the child is the one to be born of the virgin, and asks of what other child such things could be said. The commentary reads the government as Christ's rule in the Church through the world. Ecclesiastical writer; support for the textual point of section 7.1 only. |
| | Cornelius a Lapide on Isa 9:6 (Latin) | C | "Natus" and "datus" are nearly the same, repeated from love; he reports a sermon ascribed to Eusebius of Emesa that distinguishes them (given of the godhead, born of the Virgin). Ecclesiastical writer; his citations were not checked and nothing rests on him. |
| Introit with Lk 2:21 | Ambrose, *Exp. in Lc.* II.55 | J | *Quis ille puer, nisi ille de quo dictum est: Puer natus est nobis, Filius datus est nobis (Esai. IX, 6)?* |
| | Bede, *Hom.* I.11 (col. 56) | J | *Quare autem puer qui natus est nobis, et filius qui datus est nobis, Jesu, id est, Salvatoris nomen acceperit, non expositione ut a nobis possit intelligi, sed sollicita ac vigili eget intentione, ut etiam nos possimus ejusdem nominis participatione salvari* (verified on the page image, leaf n33): why the child born and given to us received the name Jesus, Saviour, is not grasped by explanation but needs careful and watchful attention, so that we too may be saved by sharing the name. His answer follows at once: the angel's Matt 1:21, he saves his people from their sins, and he who saves from sins does not fail to save also from the corruptions that came through sin and from death itself (Ps 102:3). |
| | Durandus, *Rationale* VI.15 | L | Gives *Puer natus est nobis* as the Introit of the second of the day's two Masses, or in other churches *Dum medium silentium* (section 6). |
| | Bernard, second sermon *In Circumcisione* (pp. 432-433) | J | Joins Lk 2:21 to Isa 9:6-7 (the Vulgate's names, at the head of the sermon): the name Jesus is "poured out" in Isaiah's names, each needed for him to be Saviour. |
| Introit verse: Ps 97:1 | Cassiodorus, *Exp. Ps.* 97.1 | D | The faithful, receiving *novae regenerationis sacramenta*, sing the new song of the Lord's incarnation; *Novus enim homo cantare debet canticum novum*. The psalm speaks *de cuius incarnationis gloria et secundo adventu*. |
| | *Expositiones in Psalmos* under Athanasius's name, Ps 97 (PG 27:419-420, Greek) | D | The argument: the psalm *τὴν προτέραν παρουσίαν τοῦ Κυρίου σημαίνει*, and the faith of all the nations in him, according to the promises to the fathers. The new song because *Θαυμαστὸν γὰρ ἀληθῶς τὸ καταργηθῆναι θάνατον, καὶ ἀναβιῶναι πάλιν τὸ ἀνθρώπινον γένος*. *Ἔσωσεν αὐτῷ ἡ δεξιὰ αὐτοῦ*: Christ, *ὅς ἐστι δεξιὰ τοῦ Πατρός*, brought all under heaven to his Father, needing no human help. |
| | Bellarmine, *Explanatio* 97, expl. 1 (O'Sullivan's English) | D | The "wonderful things" are that he was "conceived of the Holy Ghost, born of a virgin", worked the signs and rose; the right hand and holy arm mean that "Christ did not overcome his enemy by the force of arms or by bodily strength, but by love and patience, by humility and obedience … by his most precious blood". The verse may be referred to the Son, who saved the world, or to the Father, who saved it through Christ his right hand. |
| | Athanasius, *Ep. ad Marcellinum* 26 (PG 27, registered Greek and English) | C | Among the psalms in which the things of the Saviour may be sung, he lists four in which one can behold *τὰς εἰς ἡμᾶς τοῦ Σωτῆρος διὰ τῶν παθημάτων αὐτοῦ γενομένας εὐεργεσίας*. The registered English gives Ps 97 as one of the four, in brackets, because the Greek numerals are damaged in the OCR (*ὑζʼ*). He names the psalm whole and expounds no verse; use only with that limit. |
| Collect | Guéranger, pp. 420-421 | L | The Collect celebrates the fruitful virginity of the Mother of God and shows Mary as the source of the blessing of the Incarnation. |
| | Schuster, pp. 396-397 | L | A Marian commemoration was inserted because of the station at St Mary's. Quotes the Collect. No Father expounds the Collect. |
| | Leo, *Serm.* 22.2 (registered Spanish) | C | On the birth, not the prayer: a virgin conceived, bore and remained a virgin, because it befitted the future Saviour of men to have our nature and not know its stains; he came to take away our contagion and not to suffer it, to heal vices and not to yield to them; and the virginity that others could not keep in bearing they may imitate in being reborn. Illumination for *virginitáte fecúnda*, marked **Editorial** where used. |
| Epistle: Tit 2:11-13 | Chrysostom, *Hom. in Tit.* 5 | D | Two epiphanies, *ἡ μὲν προτέρα χάριτος, ἡ δὲ δευτέρα ἀνταποδόσεως καὶ τοῦ δικαίου*. "Denying" shows hatred and turning away. On 2:13, against those who make the Son less than the Father, *Τοῦ μεγάλου … Θεοῦ καὶ Σωτῆρος*: great absolutely, not by comparison. |
| | Jerome, *In Tit.* on 2:11-13 | D | Grace shone on all, slave and free, Greek and barbarian; it is either Christ himself, *Dei Patris vivens et subsistens gratia*, or Christ's grace that saves without our merit. *Sicut enim impietas magni Dei reformidat adventum, ita … pietas praestolatur. Ubi est serpens Arius?* *Magnus Deus Jesus Christus, Salvator dicitur*; the same before the ages *et post Mariam: immo ex Maria*. |
| | Ambrosiaster, *In Tit.* on 2:11-14 | D | The gift of God shone through Christ, the truth of the one God manifested in him. The blessed hope is the coming of the glory *magni Dei, quod revelari habet, judice Christo, in quo Dei Patris videbitur potestas et gloria* (normalized from OCR damage: *I'atris ridebitur*). The other position on 2:13 (section 8.4). |
| | Aquinas, *Super Tit.* c. 2 lect. 3 (Marietti 1929, printed pp. 272-273) | D | On 2:11: grace is mercy freely given, always in God but hidden; *Christo filio Dei carnem assumente, apparuit gratia*; it is offered not to the one people of the Jews, as once, *sed omnibus hominibus*, with Isa 40:5 and Isa 52:10 (*Et videbunt omnes fines terrae salutare Dei nostri*, the words the Gradual and Communion sing from Ps 97:3); *in nativitate Christi apparuit haec gratia dupliciter*: he was given to us by the greatest grace, and from it followed the instruction of mankind. On 2:12: *sobrie* towards oneself, *juste* towards the neighbour, *pie* towards God. On 2:13: the end lies in two things, the glory of the soul at death and the glory of the body *in adventu Christi*; *Adventum gloriae, quia primus adventus fuit humilitatis … Et ille erit gloriae, quia sua divinitas omnibus innotescet*; *Magni Dei, contra Arrium, qui dixit Filium non aequalem Patri* (Rom 9:5; 1 Jn 5:20); *Christi*, the anointed, *in quo intelligitur unio divinitatis ad humanitatem*. On *salvatoris* he recalls the name: *Quia ad hoc venit, et hoc importat nomen ejus. Ipse enim salvum faciet populum suum a peccatis eorum* (Matt 1:21), the verse from which Bede explains the name of the Gospel; and for the mankind instructed at 2:12 he quotes Isa 9:2, *Populus qui ambulabat in tenebris, vidit lucem magnam*, four verses before the Introit's. Read on the page images. |
| | Cornelius a Lapide on Tit 2:11-13 (Latin) | C | On 2:13 only: Erasmus takes *magnum Deum* of the Father and *Salvatorem* of the Son; Cornelius answers that the Son is meant in both, because it is the Son who will come in glory to judge, and because one Greek article governs both names, *τοῦ μεγάλου Θεοῦ καὶ Σωτῆρος*. He names Jerome, Theodoret, Chrysostom and Theophylact for this reading (his list; only Jerome and Chrysostom were read here). Ecclesiastical writer: support only (section 8.4). |
| | Guéranger, p. 422 | L | Fitting to the new civil year; the great God and Saviour who shows himself now "in these days of his mercy" "will come to us, in a second coming, in order to give us our reward". |
| Epistle: Tit 2:14 | Chrysostom, *Hom. in Tit.* 5 | D | *ἵνα λυτρώσηται … καὶ καθαρίσῃ ἑαυτῷ λαὸν περιούσιον, τουτέστιν* … (his gloss on *peculiar*). |
| | Jerome, *In Tit.* on 2:14 | D | *ut pretioso sanguine suo nos redimeret*; on *περιούσιον* he goes to Deuteronomy. |
| | Aquinas, *Super Tit.* c. 2 lect. 3 (printed pp. 273-274) | D | The work of grace: the benefit of his passion (*dedit semetipsum*) and its fruit, liberation and sanctification; *Ut mundaret sibi populum, id est, ut sanctificaret populum, sic sc. ut essemus populus ejus, id est, ei consecratus*; *acceptabilem* to God by right faith and intention, or *peculiarem* (Deut 7:6). |
| Epistle: Tit 2:15 | Jerome, *In Tit.* on 2:15 | D | *Loquere* belongs to teaching. *Exhortare* is *παρακάλει*, which means something else in Greek than in Latin: *παράκλησις quippe magis consolationem quam exhortationem sonat*. The command *cum omni imperio*, which the Missal omits, he joins to *increpa* alone. |
| Gradual: Ps 97:3b, 4a, 2 | Augustine, *En. in Ps.* 97.2-4 | D | *Ipsa dextera, ipsum brachium, ipsum salutare Dominus noster Jesus Christus* (with Lk 3:6 and Simeon, Lk 2:30); *Dextera Dei, brachium Dei, salutare Dei, et justitia Dei, Dominus est salvator noster Jesus Christus*. *Omnes fines terrae*: *a termino usque ad terminum*; *Totum emit, qui tantum pretium dedit*. On 4, *Jubilate*: joy beyond words. Augustine's own Psalter reads *fines*, *Ante conspectum gentium* and *universa terra*. |
| | Cassiodorus, *Exp. Ps.* 97.2-4 (his vv. 3-4) | D | *salutare suum, id est Dominum Salvatorem* (Simeon, Lk 2:29-30); *ante conspectum gentium*, as Baruch 3:38; Christ is *dextera*, *brachium*, *salutare* and the Father's *iustitia*. On v. 3: the promise of Isa 52:10, *Videbit omnis caro salutare Dei*. On 97:2: he was first preached by the prophets under a veil, *quo subducto in adventu eius ipsa facies veritatis apparuit*. On 97:3: *Viderunt, dicit, mente conspexerunt*; few saw him with bodily eyes in Judea, so *dubium non est ad fidem esse referendum*, and the words exclude those who would confine the Saviour's worship to one region. On 97:4a, the Gradual's *iubiláte Deo, omnis terra* (his v. 5): *ad iudicium Domini competenter ista referuntur*; *Omnis terra, universalem designat Ecclesiam, quae in adventu Domini spem suam integra devotione reposuit*. |
| | *Expositiones* under Athanasius's name, Ps 97 | D | *Ἐγνώρισε Κύριος τὸ σωτήριον αὐτοῦ*: the salvation is *τὴν ἔνσαρκον αὐτοῦ παρουσίαν*, as Simeon said, *εἶδον οἱ ὀφθαλμοί μου τὸ σωτήριόν σου*. He revealed his justice before the nations *ἐκβαλὼν μὲν τὸν ἄρχοντα τοῦ αἰῶνος τούτου, δικαιώσας δὲ τοὺς πάλαι τυραννηθέντας ἡμᾶς*. He remembered his mercy to Jacob, in whose seed all nations were to be blessed. *Εἴδοσαν πάντα τὰ πέρατα τῆς γῆς*: *Οὐδεὶς γὰρ τόπος ἀμέτοχος τῆς βασιλείας τοῦ Χριστοῦ*. No separate comment on 97:4a; the argument already calls all nations to shout the victory song. |
| | Bellarmine, *Explanatio* 97, expl. 2-4 (1866 printing, p. 307) | D | 97:2 may be referred to the Father, who made known "the Saviour he sent", or to the Son, who made his salvation known by his own preaching and then "in the sight of the gentiles" through the apostles; the justice revealed is "the fulfilment of that promise … made to the fathers", or, if one prefers, the satisfaction Christ offered "in the rigour of justice". 97:3: "the promise was made to them, and not to the gentiles", though God had announced mercy to the gentiles too; "have seen" "implies actual faith, united with knowledge, that moves the will to love and to desire"; and "The expression, 'all the ends of the earth,' is not to be read literally, for it does not mean each and every individual, but a great many from every nation and people." 97:4: joy and song are a sign of faith. |
| | Guéranger, p. 423 | L | The Gradual proclaims the birth and invites all nations to praise him. |
| Alleluia: Heb 1:1-2 | Chrysostom, *Hom. in Hebr.* 1.1-2 | D | *Πολυμερῶς καὶ πολυτρόπως, τουτέστι, διαφόρως*; the prophets did not see God, the Son saw. Angels too spoke to the Jews, but *ἡμῖν μὲν Δεσπότης, ἐκείνοις δὲ δοῦλοι· καὶ ἄγγελοι γὰρ καὶ προφῆται ὁμόδουλοι*. *Ἐν Υἱῷ* is *διὰ τοῦ Υἱοῦ*. "The last days" relieve those worn out in the contest; when no hope of salvation was left, then we received more. |
| | Aquinas, *Super Hebr.* c. 1 lect. 1 (Corpus Thomisticum [87928]; Marietti 1929 p. 290 on the image) | D | *Multifarie* as to persons, times and the things shown; *multisque modis* as to the kinds of vision and of speech; *olim* because the things said of Christ were too great to be believed except as time went on. God's one Word, conceived from eternal generation, is expressed in creation, in notions given to angels and saints, and *per carnis assumptionem*, which alone is ordered to being, to knowledge and to express manifestation (Bar 3:38): *licet Deus loquatur in novo et veteri testamento, perfectius tamen nobis loquitur, quia ibi per revelationes in mentibus hominum, hic per incarnationem Filii* (Marietti; the Corpus Thomisticum adds *in novo*). The old speech was a promise (*promissio*), this is its showing (*exhibitio*; the Corpus Thomisticum reads *promissoria* and *exhibitoria*), Jn 1:17; the prophets spoke, the Son *qui est Dominus prophetarum* (Jn 1:18). *In diebus istis, id est, tempore gratiae.* *In prophetis* rather than *per prophetas*, against those who made prophecy feigned, natural, habitual or uncomprehended. |
| | Cornelius a Lapide on Heb 1:1 (Latin) | C | Three antitheses: many parts and forms, and all at once in one; the fathers of one people, and us, all the world; prophets who foresaw obscurely, and the Son who sees all. Ecclesiastical writer; support only. |
| | Leo, *Serm.* 24.1 (registered Spanish) | C | God's goodness always provided for mankind in various ways and measures, but in the last times surpassed itself when in Christ mercy itself came down to sinners, truth to the straying, life to the dead; what had been promised and prophesied in figures is now adored as done. The opening recalls Heb 1:1-2 without citing it (**Editorial**); he is preaching the Nativity, not expounding the verse. |
| | Schuster, p. 397 | L | The verse "corresponds with the beginning of the Epistle of that Mass, being probably out of its proper place"; the New Testament is the Sun of Justice himself, not scattered rays. |
| | Durandus, *Rationale* VI.15 | L | Names *Alleluia. Multifarie*, Heb 1, after the day's Epistle and Gospel, without assigning these to either of his two Masses (section 6). |
| Gospel: Lk 2:21 (circumcision) | Ambrose, *Exp. in Lc.* II.55-56 | D | *Factus est enim sub Lege; ut eos qui sub Lege essent, lucrifaceret* (II.55); *circumcisio purgationem significat delictorum*; the eighth day prefigures *culpae totius futura purgatio resurrectionis* (II.56, first part). |
| | Bede, *Hom.* I.11 (cols. 53-57) | D | The Father sent *non angelum, non archangelum, sed Filium*; the sinless one *remedium quo caro peccati consueverat mundari non respuit*, as he took baptism *non necessitatis, sed exempli causa*; circumcision did in the law against the wound of original sin what baptism now does; the eighth age is the resurrection, our full circumcision; meanwhile the daily circumcision of the heart and senses. |
| | Bede, *In Lc.* I on 2:21 (PL 92, 336-340) | D | Circumcision was a seal of faith, a sign to live clean from every stain of flesh and spirit, and a prophecy of the Saviour who cleanses now by baptism and at last by resurrection. Christ *circumcisione quam suscepit, non sua quae nulla erant admissa purgavit, sed nostrae in se naturae vetustatem docuit innovandam*. The eighth day is the resurrection's. *Moyses circumcisionem praedicat, sed Josue perficit, quia lex per Moysen data est, gratia autem et veritas per Jesum Christum facta est*. Circumcision is not of one member: the ears, eyes, tongue, hands and feet are to be circumcised, and good deeds from vainglory. |
| | Cyril, *Comm. in Lc.*, Sermon III | D | He is subject with us to the law of which he is the legislator; circumcised "to prove His descent from their stock"; circumcision, "as far as regards the nature of the thing … is absolutely nothing, but it is pregnant with the graceful type of a mystery": on the eighth day Christ arose and gave the spiritual circumcision of baptism; Joshua's stone knives after the Jordan are a type; "His death, therefore, was for our sakes, as were also His resurrection and His circumcision" (Col 2:11-12). |
| | Bernard, first and second sermons (pp. 423-433) | D | He needed it not and did not decline the remedy; circumcised for the same reason he was born and died, "all for the sake of the elect"; the first instalment of his blood; the eighth day holds out the crown of the kingdom; why circumcision and the name are joined. |
| | Bernard, third sermon, on the eighth day (pp. 435-446) | D | At his birth he was made a little less than the angels; "to-day I hear of something still more marvellous", that he takes "not only the form of a man, but even the form of a sinner". What can be superfluous in him? "The Head receives for the members the medicine which It does not need for Itself." On this day "He Who 'did no sin' put His own Hands in manacles in order to deliver the guilty". The eighth day in us comes after justice, prudence, fortitude, temperance, patience, humility and devotion: it is discretion, which circumcises between too much and too little, and in it the name of salvation is given. |
| | Aquinas, *ST* III q. 37 a. 1 | D | Seven reasons (the truth of his flesh; approving the rite; Abraham's line; removing the Jews' excuse; obedience; *remedium … non respueret*, Bede's words; to free others from the law, Gal 4:4-5). *Ad 1*: the figure is fulfilled in the passion. *Ad 2*: quotes Origen that we are circumcised spiritually with him. *Ad 3*: *suscipiendo figuram, impleret veritatem*. |
| | Aquinas, *ST* III q. 37 a. 3 *ad 2* | D | The Son of God was made man and circumcised not for himself, *sed ut nos per gratiam faceret deos, et ut spiritualiter circumcidamur*; he is presented after the circumcision to show that none but one circumcised from vices is worthy of God's sight. |
| | Ambrosiaster, *Quaest. V. et N. T.* 50 (CSEL 50, registered Latin) | D | Circumcision was the sign of the son promised to Abraham, that is Christ, *quo nato cessare oportuit signum promissionis*; yet the promised one took his father's sign on coming, that he might be known as the one promised. For those born spiritually, *spiritale signum est circumcisio cordis*. Ecclesiastical writer; support. |
| | Cornelius a Lapide on Lk 2:21 (Latin) | C | Repeats Aquinas's seven reasons and adds two, from Leo (hidden from the devil) and Augustine (the shadow taken to give the light). In the circumcision Christ humbled himself more than at the birth: there he took the form of man, here that of a sinner; and at once the name Jesus wipes that appearance away. Ecclesiastical writer; his citations were not checked. |
| | Aquinas, *ST* III q. 70 a. 4 (English Dominican text) | D | Whether circumcision bestowed sanctifying grace: all agree it remitted original sin. He rejects the Master's view (remission without grace) and the view that it gave grace only for the remission of guilt, and his own earlier view; *grace was bestowed in circumcision as to all the effects of grace, but not as in Baptism*, because baptism works by the power of the Passion already consummated, circumcision *inasmuch as it was a sign of faith in Christ's future Passion*. |
| | *Catena aurea* on Lk 2:21 (printed pp. 76-79) | C | Gathers Bede, Ambrose, Epiphanius, Origen, Athanasius (a fragment that the translator says is not among his works), Cyril. Used only to compare the extracts with the works read and for the Athanasius fragment (reading 1, support). Epiphanius has no row in the standing file and is not used. |
| | Origen, *Hom. in Lc.* XIV | C | *Et mors igitur, et resurrectio, et circumcisio ejus, pro nobis factae sunt*; the name *ab excellentiori quadam majorique natura*. Context only (section 5). |
| | Durandus, *Rationale* VI.15 | L | Names *Postquam consummati sunt*, Lk 2, as the day's Gospel; the circumcision and the imposition of the saving name are two of his five reasons for the day's solemnity (section 6). |
| | Guéranger, pp. 423-424; Schuster, p. 397 | L | Guéranger: made a member of God's people, he receives the name Saviour and begins the sacrifice with his first blood. Schuster: the Gospel once ran on to the Presentation (Lk 2:22-32); the first drops of blood inaugurate the sacrifice. |
| Gospel's sequel: Lk 2:23 (Exod 13:2), not appointed | Ambrose, *Exp. in Lc.* II.56-57 | C | Expounding *omne masculinum adaperiens vulvam*, not Lk 2:21: the Lord alone of those born of woman did not know earthly corruption, *immaculati partus novitate*; he alone was to open (*aperiret*) the hidden womb *sanctae Ecclesiae virginis ad generandos populos Dei immaculatae fecunditatis*. Illumination for reading 1 (Collect, *Communicantes*), marked **Editorial** there. |
| Gospel: Lk 2:21 (the name) | Bede, *Hom.* I.11 (col. 56) | D | As above; the name given at circumcision follows Abraham's renaming. |
| | Bede, *In Lc.* I on 2:21 | D | *Jesus Salvator interpretatur*; the faithful share the name in both circumcisions: *ut sicut a Christo Christiani, ita etiam a Salvatore salvati nuncupentur, nunc quidem spe salvi facti per fidem, tunc autem re ipsa per visionem gloriae*. The six Greek letters make 888, a figure of the resurrection. |
| | Cyril, *Comm. in Lc.*, Sermon III | D | Jesus means "the Salvation of the people … not of one only, but of many, or rather of every nation, and of the whole world". |
| | Bernard, second sermon (p. 432) | D | The name "was called, but not given. For Jesus has been His name from everlasting". |
| | Aquinas, *ST* III q. 37 a. 2 | D | Names given by God signify a gift of grace; *ut per ipsum omnes salvarentur*; the Isaiah names signify the name Jesus (*ad 1*: *admirabili divinitatis consilio et virtute*); the name new as the name of spiritual and universal salvation (*ad 2*); given on the day of circumcision after Abraham (*ad 3*). |
| Offertory: Ps 88:12 | Augustine, *En. in Ps.* 88, s. 1, 12 | D | *Tui sunt coeli, per quos praedicata est veritas … tua est terra, quae excepit veritatem*; his Psalter reads *Orbem terrarum*, as the Missal does. |
| | Cassiodorus, *Exp. Ps.* 88 (his v. 11) | D | The verse confirms the two triumphs, over the proud devil in heaven and over the faithless Jew on earth, because heaven and earth are his; *cuius tu, Christe, fundator es*. |
| | *Expositiones* under Athanasius's name, Ps 88 (PG 27:383-396) | D | *Σοί εἰσιν οἱ οὐρανοί, καὶ σή ἐστιν ἡ γῆ*: *Ὥσπερ τῆς θαλάσσης Δεσπότης ἐστὶν, οὕτω καὶ τῶν οὐρανῶν ποιητὴς καὶ γῆς ἁπάσης* (breathings and accents normalized from the OCR's *Σοἱ … οὐρανοὶ* and *"Ωσπερ*); read, as the whole psalm is, of Christ, who in the verses before calms the sea when he sailed with the disciples and *ὁ δήσας τὸν ἰσχυρὸν καὶ τὸν ὑπερήφανον*. 88:13: the north, the sea, Tabor and Hermon are the four parts of the world. |
| | Bellarmine, *Explanatio* 88, expl. 11 (1866 printing, p. 272) | D | "He is the Lord of all, and that by reason of his having created everything … you are the absolute owner of the world and everything in it, because it is your creation, without the help or assistance of any other person." A reading from creation, of God, not applied to Christ at this verse. |
| Offertory: Ps 88:15a | Augustine, *En. in Ps.* 88, s. 1, 15 | D | *Apparebit in fine justitia tua et judicium tuum: nunc occulta sunt ista*; *utique in die judicii*; he would fear the throne *nisi antecederet te misericordia et veritas tua*, the half-verse the Offertory omits. |
| | Cassiodorus, *Exp. Ps.* 88 (his v. 14) | D | The throne is eternal, *sed tunc nobis apparebit praeparata, quando ipsum cernemus iudicare iustitiam*, at the general resurrection; mercy and truth go before in this world. |
| | Bellarmine, *Explanatio* 88, expl. 14 (1866 printing, p. 272) | D | "Let your throne be prepared, decorated, and founded on mercy and justice. I consider that justice means here goodness and mercy" (Matt 5:20; 6:1, almsgiving); a metaphor from the king's servants who make ready the throne before he sits in judgment: "Mercy and justice are supposed here to do the same, for they cause God's decisions to be most just"; God first shows mercy to all, by his laws, grace, promises and threats, "and afterwards proves his justice by rewarding the good, and punishing the wicked; for, had not his mercy preceded his justice, we would have been all lost." He reads 15b with 15a. Section 8.5. |
| | Eusebius of Caesarea, *Comm. in Ps.* on 88:15 (registered English) | C | Reports Aquila (righteousness and judgment are the establishment of the throne) and Symmachus (its base) beside the Seventy's *preparation*; God mingles mercy with justice, since no one could bear his justice unmixed. Ecclesiastical writer; context for *præparátio*. |
| | *Expositiones* under Athanasius's name, Ps 88 | — | No comment on 88:15: the exposition passes from 88:14 (*Κραταιωθήτω ἡ χείρ σου*) to 88:16 (*Μακάριος ὁ λαὸς ὁ γινώσκων ἀλαλαγμόν*). A negative result, recorded. |
| | Guéranger, p. 424 | L | "The Offertory extols the power of our Emmanuel", now humbled by the wound of the Circumcision. |
| Secret | Guéranger, p. 424; Schuster, p. 397 | L | Both only paraphrase it. No Father expounds it. |
| Preface; *Communicantes* | — | — | No author read expounds them. Ambrose II.56-57 on the virginal birth is used as illumination (reading 1, **Editorial**). |
| | Leo, *Serm.* 22.2 (registered Spanish) | C | A new order of birth: he who is invisible in what is his became visible in what is ours, the incomprehensible willed to be comprehended. Said of the Incarnation, not of the Preface; illumination for *dum visibíliter Deum cognóscimus* (**Editorial**). |
| | Leo, *Serm.* 22.4 (registered Spanish) | C | The devil saw the child crying, wrapped in bands, subjected to circumcision and to the offering of the law, and was deceived, taking him for one bound like the rest. The sermon is on the Nativity. |
| Communion: Ps 97:3b | Augustine, as for the Gradual | D | As above. |
| | The Athanasian *Expositiones*; Bellarmine, expl. 3 | D | As for the Gradual: no place without a share in Christ's kingdom; "not to be read literally … but a great many from every nation and people" (section 8.6). |
| | Aquinas, *Super Tit.* c. 2 lect. 3 | C | Quotes the same words from Isa 52:10 for the grace of Tit 2:11 offered to all men. He is quoting Isaiah, not expounding the psalm; the coincidence with the chant is the editor's observation (**Editorial**). |
| | Guéranger, pp. 424-425 | L | The Church rejoices in Jesus, who acts up to his name "by redeeming the inhabitants of the whole earth". |
| Postcommunion | Guéranger, p. 425 | L | That by Mary's intercession the communion may cure our hearts of sin, "that thus we may offer to God the homage of that spiritual circumcision, of which the Apostle so often speaks". |
| | Schuster, p. 398 | L | Implores through Mary's prayers our purification from sin and our attainment of celestial bliss. |

## 5. Witness register (standing)

Standing is from `src/sources/inventories/author-standing-v1.toml`. Only a Father, Doctor or
saint with a row there carries a reading. A censured writer supplies structural and contextual
evidence only and is never cited for the point on which he was censured. The same file was
searched for censures against every author below: of the authors read, only Origen has any;
Theodoret and Didymus, located and not read, are censured too.

| Author | Standing | Use |
| --- | --- | --- |
| Ambrose, Augustine, Bede, Cyril of Alexandria, Jerome, John Chrysostom | Father | Carry |
| Leo the Great | Father | Support: he preaches the Nativity, not an appointed passage; illumination for the Collect, the Preface and the Alleluia, read in the registered Spanish |
| Bernard of Clairvaux, Thomas Aquinas, Robert Bellarmine | Doctor | Carry. Aquinas also as compiler of the *Catena aurea*: context only, extracts checked at their own places. Bellarmine is read in O'Sullivan's abridged English (1866), checked on the printed pages for every sentence used |
| Athanasius | Father | Three uses, kept apart. (1) The *Expositiones in Psalmos* printed under his name in PG 27 (the library records the attribution as the printing's): support for Ps 97 and Ps 88:12, the Greek tradition's witness on those verses. (2) A *Catena* fragment on Lk 2:21 that the Oxford translator says is not among his works and that was not checked at a place of its own: support only. (3) The *Epistle to Marcellinus* 26, his own work, on the use of Ps 97 as a whole: context, because the psalm's number is restored from damaged OCR |
| Cornelius a Lapide | Ecclesiastical writer | Support, on Tit 2:13 (section 8.4); on Isa 9:6, Lk 2:21 and Heb 1:1 read for context |
| Ambrosiaster | Ecclesiastical writer | Support; supplies the other position on Tit 2:13 (section 8.4) and a view of the rite as the sign of the promised son (8.1). The standing file records no censure; its basis notes orthodoxy "with the sole reservation of a belief in the millennium", which does not touch Tit 2:13 |
| Cassiodorus, Durandus | Ecclesiastical writer | Support |
| Schuster; Guéranger | Blessed; Servant of God | Support |
| Origen | Ecclesiastical writer, censured | Structural and contextual evidence only; never cited for the censured points. Censures recorded in the standing file: the Alexandrian synods under Demetrius, 231-232; the Council of Alexandria under Theophilus, 400; the local synod of Constantinople under Mennas, 543. His *Hom. in Lc.* XIV was read (section 4) and is context. No reading rests on him; Aquinas's quotation of him (*ST* III q. 37 a. 1 *ad 2*) is Aquinas's and is not used. |
| Epiphanius | No row | Not used (appears only in the *Catena*) |
| Theodoret | Censured (553, for his writings against Cyril and Ephesus) | Located on Isa 9:6, Pss 97 and 88, Titus and Hebrews by discover; not read and not used |
| Didymus the Blind | Censured (553 and later councils) | Located on Pss 97 and 88; not read and not used |
| Eusebius of Caesarea | Ecclesiastical writer | Context: read on Isa 9:6 and Ps 88:15 for the Greek versions; on Ps 97 not read |
| Hesychius of Jerusalem, Theophylact | Ecclesiastical writer | Located (section 3.1); of Hesychius only the heading on Isa 9:1-7 was read; not used |

## 6. Commentators on this Mass

`tools/commentary-work-index formulary` lists none (section 3). The held commentators were searched
for the 1 January Mass by the words *Circumcisione*, *Circumcision*, *octava Nativitatis* and
*Puer natus*: Guéranger and Schuster by their January chapters; Durandus in the 1612 Lyon OCR
(found under *De festo Circumcisionis*, VI.15, by the OCR's *circucifio* forms) and in the 1568
composite (where the same chapter exists but was not read); Rupert's PL 170 OCR (twenty hits for
*circumcis-*; the sampled hits are in other works or other chapters, and no chapter on this Mass
was found within the bound). Honorius, Sicard, Beleth and Amalarius were not searched (section
10).

| Commentator and heading | Shares | Differs | What he says |
| --- | --- | --- | --- |
| Guéranger, *Liturgical Year* vol. 2 (1868 English), "The Circumcision of our Lord, and Octave of Christmas Day", Mass at printed pp. 420-425 (OCR lines 31318-32600) | All ten formulary elements, printed in Latin and English | None of substance; the uncorrected OCR has forms such as *acceptibilem* (Tit 2:14) that were not checked on a page image, and his Epistle citation "Cap. XI" (English "Ch. XL") is a misprint or misreading for II | Section 4. The station at St Mary's beyond the Tiber, the oldest Marian church, *Fons Olei*. The Introit is the third Christmas Mass's, as are most of the chants. The Epistle's two comings; the Gospel's first blood; the Postcommunion's spiritual circumcision. |
| Schuster, *The Sacramentary* vol. 1 (1924 English), "January 1. Octave of Our Lord", "Station at St Mary in Trastevere", printed pp. 395-398 (machine text lines 22016-22145) | All ten formulary elements, named in order | None in words | The original Roman designation was the Octave of the Lord; the Circumcision came by Gallican influence; the Mass is "of no great originality", with a Marian commemoration for the station; the Alleluia verse is "probably out of its proper place"; the Gospel once included the Presentation; the name given by Joseph and Mary, each acting independently (his opinion; not used). |
| Durandus, *Rationale* VI.15, *De festo Circumcisionis* (Lyon 1612, OCR lines 2875-3075, running heads at about printed pp. 179-180; the Mass at lines 3032-3046) | The Introit *Puer natus est nobis*, the Alleluia *Multifarie* (Heb 1) and the Gospel *Postquam consummati sunt* (Lk 2) | Two Masses are said that day, he writes: the first of the Virgin, *de pariente*, with the Introit *Vultum tuum* and the Communion *Simile est regnum caelorum homini negotiatori*; the second of the Son, *de partu*, with the Introit *Puer natus est nobis*, or in other churches *Dum medium silentium*; some graduals title both offices. His Epistle is *Apparuit benignitas*, *ad Tit. 3*, not Tit 2:11-15. The Epistle, Gospel and Alleluia are named after the two Masses without being assigned to either. The station is at St Mary's beyond the Tiber, because the feast is of the Virgin, though some write that it is at the *Sancta Sanctorum* at the Lateran, where the flesh of the Lord's circumcision is said to be kept. He names no Gradual, Offertory, Secret or Postcommunion for either Mass | Five reasons for the institution of circumcision; why it was done in the eighth day (the octave of the resurrection); Christ did not need it; it remitted sin in its time as baptism now, but gave no grace for good works; six reasons Christ willed it; carnal circumcision figures the spiritual, of grace now and glory to come (*secundum Bernardum*, outward and inward). On the feast's title he raises the objection that the Apostle says circumcision profits nothing and that the Church keeps no feast of the Passion, which begins in the circumcision's first blood; *Ad hoc dicitur, quod festum non sit de circumcisione: sed de octava natalis Domini*; *Sed non aliquid impedit nos dicere quod fiat festum de circumcisione*, which will be done in the octave of the resurrection, from guilt and from punishment, and of which Christ's circumcision is the meritorious cause, and for that joy the Church keeps the feast. Five things make the day solemn: two feasts concur, of the one bearing and the one born; the octave; the imposition of the new and saving name; the first shedding of his blood; the sign of circumcision received for us. The double *adventus*, of Christ to men and of men to Christ, in the Office antiphons (*O admirabile commercium*, *Dei genitrix intercede*). OCR only, normalized in paraphrase and in the Latin quoted (the OCR reads *fcftum nonfit dccircu-Cifione*, *impcdit no$*). His use in the readings is kept to the elements his Mass shares with this one (the Introit, Alleluia and Gospel) and to the circumcision itself. |

**The compilation.** The 1962 Missal's own pages show that the Introit, Gradual, Offertory and
Communion are the third Christmas Mass's, the Epistle the first Mass's, and the Alleluia verse the
opening of the third Mass's Epistle (propers/verified.md, *Provenance*). Schuster and Guéranger say
the same of the chants. This is a fact about the book. Why the Mass was so compiled is Schuster's
history and is not used as any reading's claim.

## 7. Textual difficulties

### 7.1 *magni consílii Angelus* (Introit)

The antiphon is not the Vulgate's Isa 9:6 (propers/verified.md, *The chants and lessons against the
Clementine Vulgate*). The antiphon agrees with the Septuagint, as Jerome renders it (*Quia parvulus
natus est nobis … cujus principatus factus est super humerum ejus: et vocatur nomen ejus magni
consilii nuntius*) and as Brenton's English gives it at its 9:5 ("whose government is upon his
shoulder: and his name is called the Messenger of great counsel"), in structure and in giving one
title for the six names. It does not agree with Jerome's Latin of the Septuagint in wording: where the
antiphon has *Puer*, *imperium* and *Angelus*, that Latin has *parvulus*, *principatus* and *nuntius*.
Jerome says the title is not in the Hebrew and stands in the Greek for the six names. *Nuntius* is his
Latin of the Greek verse; when he comments on it he writes *magni consilii Angelum* and *Magni
consilii Angelus*, the Introit's very title. And *imperium* is his own second rendering of the same
Hebrew word, in the next verse (*Pro quo nos supra principatum, hic imperium vertimus*), so the
antiphon's *impérium* is not foreign to the verse, though it is not his word at 9:6. The Missal's
*vocábitur* is future, as the Vulgate; Jerome's Septuagint Latin has *vocatur*.
No registered Old Latin or Roman Psalter-type witness of this antiphon's wording was found, so no
origin is claimed for it.

The Greek is read in Swete (vol. III, 3rd ed., 1905, printed p. 116, on the page image, and the
registered verse text, which agrees): *ὅτι παιδίον ἐγεννήθη ἡμῖν, υἱὸς ἐδόθη ἡμῖν, οὗ ἡ ἀρχὴ ἐγενήθη
ἐπὶ τοῦ ὤμου αὐτοῦ, καὶ καλεῖται τὸ ὄνομα αὐτοῦ Μεγάλης βουλῆς ἄγγελος*. That is the text of the
Vatican codex, which Swete prints, and it has the one title for the six names. His apparatus (printed
pp. 116-117) shows that the Greek copies are not of one form: a corrector of the Sinaitic codex and
the Alexandrine codex go on after *ἄγγελος* with *θαυμαστὸς σύμβουλος … ἰσχυρὸς ἐξουσιαστὴς ἄρχων
εἰρήνης πατὴρ τοῦ μέλλοντος αἰῶνος* (accents supplied; the corrector's text has also *θεός*), and the margin of the
Marchalian codex records Aquila, Symmachus and Theodotion with the names. So Jerome's statement holds
of the shorter Greek, which is the form the antiphon follows, and the study should say "the
Septuagint, in the form Jerome knew" and not "the Greek" without qualification. Cyril's commentary
witnesses the title too. Numbering: the Missal's *Isai. 9, 6* is Isa 9:6 in the Vulgate, the Douay
and Swete, and Isa 9:5 in the Hebrew and in Brenton's Septuagint (Swete's margin gives that number
beside his own).

### 7.2 The Epistle's close

The Missal ends Tit 2:15 at *exhortáre* and adds *in Christo Iesu Dómino nostro*; it omits *et
argue cum omni imperio. Nemo te contemnat.* (research/context.md; confirmed on the page). The
calendar encodes Tit 2:11-15 entire (section 11).

### 7.3 Ps 88:15b omitted (Offertory)

The Offertory joins 88:12 to 88:15a and stops before *misericordia et veritas præcedent faciem
tuam*. Augustine's comment on 15a depends on 15b; Cassiodorus reads 15b of this world before the
judgment. The study may say what the verse goes on to say; no reason for the cut is claimed.

### 7.4 Other wording

*fines* for *termini* (Ps 97:3; Gradual and Communion), *ante conspéctum* for *in conspectu* (Ps
97:2), *orbem terrárum* for *orbem terræ* (Ps 88:12): Augustine's own Psalter has *fines*, *Ante
conspectum* and *Orbem terrarum* in these places (section 4). That is an observation about his
text, not a claim about the Missal's source. *Multifárie* for *Multifariam, multisque modis* (Heb
1:1). The Gospel's *In illo témpore* for *Et*. The 1962 page prints *magni Dei et Salvatóris*
without the Pustet's and the Clementine's comma (section 8.4).

### 7.5 Lasance's Latin Collect

Lasance's own 1 January Latin reads *ut ipsum pro nobis intercédere sentiámus, per quem*; the
English beside it reads "her through whom". This is a misprint of Lasance's Latin column, not a
variant of the Missal (propers/verified.md, *English*).

## 8. Material disagreements

### 8.1 What the law's circumcision did

Bede: *idem salutiferae curationis auxilium circumcisio in lege contra originalis peccati vulnus
agebat, quod nunc baptismus agere revelatae gratiae tempore consuevit* (col. 54), and he
sets the limit himself in the same sentence: *excepto quod regni coelestis januam necdum intrare
poterant, donec adveniens benedictionem daret, qui legem dedit*; after death they waited in
Abraham's bosom (verified on leaf n32; the *Catena* carries the same limit). His *In Lucam* adds that the
just of the law were justified not by its works but by faith in the grace of Christ to come. Cyril:
"as far as regards the nature of the thing … it is absolutely nothing", but a type. The *Catena*'s
Athanasius fragment: it expressed only the stripping off of the old birth, a sign of baptism, and
ceased when baptism came. Ambrosiaster: it was the sign of the son promised to Abraham, and had to cease once
that son was born, though he took it himself so as to be known (*Quaest.* 50). Durandus: it remitted sin but gave no grace for good works. Aquinas, *ST* III q. 70 a. 4, records
three earlier views (remission without grace, the Master's; grace for the remission only, which is
Durandus's; and his own earlier one) and holds that grace was given *as to all the effects of
grace, but not as in Baptism*, because circumcision gave it as a sign of faith in the Passion to
come and not by the power of the Passion accomplished. The 1921 Dublin translator's note (p. 419)
says that Augustine, Bernard, Bonaventure and Suarez held that it conferred grace *ex opere
operato*, and that Thomas, Bellarmine and Vasquez deny it that infallible efficacy; on q. 70 a. 4 as
read, the denial is of efficacy by the rite's own power, not of grace. The note's other attributions
were not checked and are a lead only (section 10). Reading 1 represents the disagreement and does
not rest on any one side.

### 8.2 What "Angel" and "counsel" mean

Cyril: the messenger of God the Father's counsel, the one sent who speaks God's words. Chrysostom on
Heb 1: angels and prophets are fellow-servants, the Son is Master (said of Heb 1, and Heb 1:4-14 goes
on to set the Son above the angels; its application to the Introit's *Angelus* is the editor's). Hebrews itself, two verses after the
Alleluia stops, sets the Son above the angels by a name: he is "made so much better than the angels
as he hath inherited a more excellent name than they" (Heb 1:4, Douay). That the Alleluia's own
chapter so answers the Introit's *Angelus* and the Gospel's name is the editor's observation from the
text (**Editorial**); no author read makes it.
Jerome: the counsel is that Israel is cast off for a time and the Gentiles saved. Aquinas, *Super Is.* c. 9:
the Seventy were silent about names that mean divine eminence and put the title in their place.
Aquinas (*ST* III q.
37 a. 2 *ad 1*): the admirable counsel by which we are led to the inheritance. These are
complementary; reading 2 gives them as several. Bede's *Deus Pater non angelum, non archangelum, sed
Filium suum unigenitum mittere dignatus est* (col. 53) is not among them: Bede says it glossing Gal
4:4 (*misit Deus Filium suum factum ex muliere*) on the redemption, not of Isa 9:6 or the title
*magni consilii Angelus*, and the study does not use it as an answer to this question.

### 8.3 The shoulder (Isa 9:6)

Jerome gives two readings, the cross carried on the shoulder and the strength of the arm, without
choosing. Cyril gives the cross as some others' reading, calls it persuasive and not to be
dishonoured, and prefers strength. Aquinas, *Super Is.* c. 9, takes the cross in his exposition
(*idest crux*), and in the note that closes the lecture lists four things God laid on Christ's shoulder,
sins, the key, the rule and glory (Isa 53; 22; 9; 22). Both readings are represented in reading 2.

### 8.4 Tit 2:13: one person or two

Chrysostom and Jerome read "the great God and our Saviour Jesus Christ" of Christ alone, both
against Arian readings. Aquinas, *Super Tit.* c. 2 lect. 3, reads it the same way and gives his
reasons in three steps: *Adventum gloriae, quia primus adventus fuit humilitatis … Et ille erit
gloriae, quia sua divinitas omnibus innotescet*; *Magni Dei, contra Arrium, qui dixit Filium non
aequalem Patri*, with Rom 9:5 and 1 Jn 5:20; and *Salvatoris* and *Christi* of the same one, the
anointed *in quo intelligitur unio divinitatis ad humanitatem*. For him the coming of glory is the
second coming, in which the Son's divinity will be known to all. Ambrosiaster reads the glory of the
great God as the Father's, revealed in Christ the judge. Cornelius a Lapide (support) reports a
reading of the two names as Father and Son from Erasmus and answers it from the Son's coming to
judge and from the single Greek article, *τοῦ μεγάλου Θεοῦ καὶ Σωτῆρος*; the Fathers he lists
for his side beyond Jerome and Chrysostom were not checked. Reading 3 follows the two Fathers and
the Doctor and names Ambrosiaster's reading as the other one. No other Father was read on the
verse (section 10).

### 8.5 Ps 88:15: what prepares the throne (Offertory)

Augustine: *Apparebit in fine justitia tua et judicium tuum: nunc occulta sunt ista*; justice and
judgment, the throne's preparation, are hidden now and appear at the judgment, and he would fear
them but that mercy and truth go before (15b). Cassiodorus: the throne *tunc nobis apparebit
praeparata*, at the general resurrection. Bellarmine: justice "means here goodness and mercy"; mercy
and justice make the throne ready as servants make ready a king's seat before he judges, so that
God's judgments are most just; God first shows mercy to all and afterwards proves his justice, "for,
had not his mercy preceded his justice, we would have been all lost". The first two place the
throne's appearing at the end and read *iustitia et iudicium* as what will then be seen; Bellarmine
reads *iustitia* as mercy and the preparation as God's present dealing that precedes the judgment.
All three read 15a with 15b, which the Offertory does not sing (section 7.3). The Athanasian
*Expositiones* do not comment on the verse. Reading 3 gives the difference and does not settle it.

### 8.6 Ps 97:3: "all the ends of the earth" (Gradual, Communion)

Augustine, against those who cut themselves off from the communion of the whole world: not "all the
earth" but *omnes fines terrae*, *a termino usque ad terminum*; *Nemo
concidat, nemo dissipet; fortis est unitas Christi. Totum emit, qui tantum pretium dedit*. The Athanasian *Expositiones*: *Οὐδεὶς γὰρ τόπος ἀμέτοχος τῆς βασιλείας τοῦ Χριστοῦ*.
Bellarmine: "not to be read literally, for it does not mean each and every individual, but a great
many from every nation and people", and "have seen" means actual faith that moves the will, not a
habitual faith that never thinks of the Saviour. Cassiodorus (support) also makes the seeing one of
faith, *mente conspexerunt … ad fidem esse referendum*, and like Augustine turns the verse against
those who would keep the Saviour's worship to one place. Augustine and the *Expositiones* speak of the reach of the redemption
and of the kingdom over every place; Bellarmine speaks of the persons who in fact see, and limits the
phrase there. They do not contradict one another, but they answer different questions, and the study
should not set one against the other or let Augustine's *totum* be read as a claim about every
individual. Reading 2 gives all three.

## 9. Chronology: the generated record inspected

`tools/tpt proper-chronology record --document … --provider claude --write` wrote
research/chronology.toml (profile `catholic-comprehensive-v1`, system `vulgate`); `tools/tpt
proper-chronology annotations --provider claude --document … --presentation orientation-v4
--write` wrote research/chronology-annotations.tex and research/chronology-table.tex. All three were
regenerated on 23 December 2026 with the current tool and corpus: no appointed locus changed, Titus
and Hebrews gained dated proposals, and the psalm rows now name the psalm's own words. Every
appointed verse has a row:

| Element | Loci | Status | Rows inspected |
| --- | --- | --- | --- |
| Introit | Is.9.6, Ps.97.1 | dated; publication `nonuniform` | Isa 9:6: traditional attribution to Isaias's ministry (740-701 B.C., Souvay). Ps 97:1: the Psalms' latest composition boundary; traditional attribution to David, disputed; the Nativity as prophetic referent, disputed (two dates). The Davidic attribution rests on the psalm's title *Psalmus ipsi David*, which Ps 97:1 includes in the Vulgate's verse and the Introit does not sing. |
| Epistle | Tit.2.11-15 | composition-only | Composition of Titus: about thirty-three years after the Ascension (preferred; Challoner's introduction in Haydock); 58, about 64 and 66 A.D. (alternates). |
| Gradual | Ps.97.2, 97.3, 97.4 | dated | As for Ps 97:1, at all three loci, including 97:4, whose first half the respond joins to 97:3b. |
| Alleluia | Heb.1.1-2 | composition-only | Composition of Hebrews: about 63 A.D. (preferred; Witham's introduction in Haydock); 60, 62, about 63 and 63-64 A.D. (alternates). |
| Gospel | Luke.2.21 | dated | The Circumcision as narrated event: "after eight days from the Nativity" (preferred), "on the eighth day" (alternate); composition of Luke, disputed (about 70 A.D.; or before the Acts and the end of Paul's Roman imprisonment). |
| Offertory | Ps.88.12, 88.15 | dated | Historical setting: the fall of Jerusalem under Sedecias (one preferred date, three alternates), with the setting row's own note that the occasion is unknown and that David may speak as Ethan the Ezrahite (the psalm's title, 88:1, which the Offertory does not sing); composition boundary of the Psalms. |
| Communion | Ps.97.3 | dated | As for the Gradual. |
| Collect, Secret, Postcommunion | — | no Scripture | — |

The library records behind the new Titus and Hebrews rows were read on 23 December 2026 (Cornelius's
*Nota septimo* of 1614 and five Haydock passages): each supports the date its row prints. The psalm
rows also state that the occasion of Ps 97 is undated.

The record does not carry the Preface and *Communicantes*, which cite no Scripture. Attribution and
occasion are kept apart from composition in every row: the Psalms' composition boundary is a
separate claim from David's or Ethan's attribution and from the historical setting. Ps 88 has no
traditional-attribution claim of its own; its attribution appears only inside the setting row.
That is an observation, not a defect this stage can establish; it is reported to the record's owner
in section 11, item 7.

## 10. Negative results and unresolved leads

- **Commentators on this Mass.** `formulary` lists none. Of the held commentators searched (section
  6), Guéranger and Schuster treat all ten formulary elements; Durandus treats the feast. Rupert's
  PL 170 OCR was searched for *circumcis-* and no chapter on this Mass was found among the hits
  sampled; the search did not read every hit. Honorius (*Gemma animae*), Sicard (*Mitrale*), Beleth
  and Amalarius were not searched in this stage. The claim is therefore no wider than: among
  Guéranger, Schuster, Durandus VI.15 and the sampled Rupert hits, only the first two compare the
  Mass element by element. Durandus names the Introit, Epistle, Alleluia and Gospel of a two-Mass
  usage whose Epistle (Tit 3) and Marian first Mass differ from this formulary (section 6).
- **Fathers on Isa 9:6.** Read: Jerome and Cyril, with Aquinas and Bernard (Doctors) and Eusebius for
  context; Ambrose and Bede cite the verse. Located and not read: Basil, Theodoret (censured), and the later commentators named in section 3.1.
  No claim is made about what they say.
- **Tit 2:13.** Read: Chrysostom, Jerome, Ambrosiaster, Aquinas (*Super Tit.*) and, for the
  verse only, Cornelius a Lapide. Not read: Theodoret (censured), Theophylact, Theodore of
  Mopsuestia (no holding sought), the Greek catenae (none sought). The disagreement of section 8.4
  is stated as among those read; Cornelius's list of further Fathers is his and was not checked.
- **Ps 97 and Ps 88.** Read: Augustine, Cassiodorus, the Athanasian *Expositiones*, Bellarmine. The
  other holdings `discover` lists, and why each was not read, are in section 3.1.
- **Heb 1:1-2.** Read: Chrysostom and Aquinas (*Super Hebr.* c. 1 lect. 1), with Cornelius on 1:1 for
  context. Not read: Theodoret, Theophylact (section 3.1).
- **Fathers on Lk 2:21.** Read: Ambrose, Bede (homily and *In Lucam*), Cyril, with the *Catena*;
  Ambrosiaster as support; Origen as context. No held Chrysostom on the verse was found.
- **Collect, Postcommunion, Preface, *Communicantes*.** No Father's exposition of them was found
  in the held texts searched. Leo's Christmas sermons, a lead in research/context.md, do not expound
  them either; three passages that speak of the same mysteries were read in the registered Spanish
  and are used as illumination (section 4).
- **The scholastic dispute on circumcision's efficacy.** The 1921 translator's note (Bernard,
  p. 419) is a lead for Augustine, Bonaventure, Suarez, Bellarmine, Vasquez and de Lugo, none read
  here. *ST* III q. 70 a. 4 was read in the registered English; *ST* III q. 62 a. 6, which the note
  cites, was not read.
- **Ordo witnesses.** The library now holds the ICRSP Ordo's entry for 1 January 2027 as a passage,
  read and bound as corroboration (section 1), and an FSSPX response, described in
  research/context.md and not bound. The occurrence rests on the Missal and its rubrics; the study
  need not cite an Ordo.
- **Cummiskey 1861.** The tracked transcription was inspected; its page images (registered remote)
  were not read.
- **Antiphon witnesses.** No held Father comments on the Introit's antiphon as an antiphon, and no
  registered Old Latin text of Isa 9:6 with *Puer* and *imperium* was found; none was sought outside
  the library.

## 11. Shared-record defects

Reported, not repaired; this stage owns none of these records.

1. `src/sources/works/catholic-church/missale-romanum/editions/vatican-typica-1962/passages/temporal-octava-nativitatis-domini-orations.toml`:
   `locus` names only the Secret (p. 34, no. 233), while its `context` speaks of "the proper
   orations" and the Latin provenance ledger's Collect row uses it as `verification_source_id` with
   the locator "printed p. 33, no. 227; artifact PDF p. 114". The Collect's words agree with the page
   image; the record's locus is narrower than its use.
2. `src/sources/inventories/roman-1962-proper-translations-v1.toml`, Secret row for
   `octava-nativitatis-domini`: the English is Septuagesima's ("With our gifts and prayers accepted
   …", p. 205), while Lasance prints its own English for this formulary on p. 169 ("ACCEPT our
   offerings and prayers …"). Both are Lasance's; the own-day English exists and was not used.
3. The same ledger, Collect row: the donor's pointing ("Christ; Thy Son. Who with Thee.") is
   carried; the 1 January page points "Christ, Thy Son, Who with Thee." Same words.
4. `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml`: rows exist only for the
   three orations; the seven scriptural elements have none (as research/context.md reported). The
   orations' rows say that the Pustet page images "were not available to this lane"; they are now
   read (propers/verified.md), which the owner may record.
5. `src/sources/calendars/roman-1962/propers.yaml`: the Epistle is encoded as Tit 2:11-15 entire,
   where the Missal ends verse 15 at *exhortáre* (as research/context.md reported).
6. **Withdrawn.** The earlier run reported here that the registered Swete set does not hold Isaiah.
   That was wrong: vol. III (1905) and its verse text hold it, and they are now read and bound
   (section 7.1). research/context.md has since been rewritten and is right on this.
7. **The Offertory's historical-setting row** (chronology-annotations.tex, row for Ps 88:12, 15),
   generated from `src/sources/chronology/orientation.yaml`, `israel.exile.third-captivity`, whose
   label reads: "a captive may lament the fall, or David may speak as Ethan the Ezrahite. The
   occasion is unknown. The dates are for the fall." The psalm's title, which the row's sources
   include (Douay Ps 88:1), ascribes the psalm to Ethan directly (*Intellectus Ethan Ezrahitae*).
   The bound Haydock passage
   (`passage.george-leo-haydock.douay-rheims-with-haydock-commentary.2014-loreto-feeney-memorial.psalm-88-ethan-attribution-and-reproach`)
   leaves three options open, as its own record says: "direct Ethan authorship, Davidic composition
   in another's person, or the Babylonian-captive setting". The label omits the first, the title's
   own ascription. The owner of the orientation record may add it; this leaf does not own the
   record, and the row is generated, so it is reported and not repaired here. No Ps 88 attribution
   claim of its own is in the record (section 9).

## 12. Evidence bounds

- Every Latin form of the twelve elements was read on page images of the controlling facsimile
  and of both antecedents (propers/verified.md). The English of Lasance was read on page images.
- Bede was read in the tracked OCR and, for the sentences quoted, on Internet Archive page images
  of PL 94, registered since as remote artifacts (section 13). The other patristic witnesses were read in
  the registered transcriptions named in section 4; none of those was compared with a page image in
  this stage. Ambrosiaster's and Cyril's (Isaiah) texts are OCR-damaged; sentences quoted from them
  were read in context and normalized only where the damage is obvious, as marked.
- Guéranger, Schuster, Durandus and the *Catena* were read in uncorrected OCR or machine text.
  Their page numbers are from the OCR's running heads.
- Cyril on Luke was read in Payne Smith's English and compared with the registered PG 72 Greek, which
  agrees at the sentences used (*οὐδέν ἐστιν παντελῶς· ὠδίνει δὲ μυστηρίου τύπον*). The Codex
  Zacynthius has *ἐν ἡμῖν* where PG 72 has *Ἐν ὀγδόῃ τοιγαροῦν περιτέμνεται Χριστὸς*; nothing rests
  on that sentence. Bernard's sermons on the Circumcision were read in English only; his homily on
  *Missus est* III.14 in the registered Latin. Leo was read in the registered Spanish; the
  sermon numbers were confirmed against the publisher's current bilingual file, whose Latin agrees in
  sense but whose bytes are not the registered ones, so no Latin of Leo is quoted.
- Iteration 1. Bellarmine was read in O'Sullivan's abridged English only (no Latin of the
  *Explanatio* was read); every sentence used was read on the 1866 printed page (pp. 272, 306-307,
  PDF pp. 282, 316-317 of the registered facsimile, re-fetched and hash-matched; read again on 23
  December 2026). Aquinas on Titus
  was read on the page images of the Marietti 1929 vol. II (PDF pp. 280-282); on Hebrews, the whole
  of c. 1 lect. 1 in the registered Corpus Thomisticum HTML (restricted; brief quotation only) and
  printed p. 290 on the Marietti page image; where the two differ in a word quoted, both are given.
  The Athanasian *Expositiones* were read in the registered PG 27 Greek (an OCR transcription;
  accents normalized where marked), with the registered English beside it; no page image of PG 27
  was read. The AAS 52 decree was read in the registered checked transcription, not on the
  microfilm. Cornelius on Tit 2:13 was read in the registered verified Latin passage.
- Run `6ecfa939b7ba9a13`. Read again on the images, from files re-fetched and matched to their
  registered hashes: the Marietti pages for Titus 2 (pp. 272-274) and Heb 1 (p. 290), Bellarmine,
  Bede's leaves n32 and n33, and the 1962 Preface and *Hanc igitur* pages. Swete's Isa 9:6 was read on
  the 1905 page and Aquinas on Isaiah in the hash-matched HTML (restricted). The other witnesses were
  read again at the loci cited in their registered transcriptions.
- "No Father expounds the orations" is bounded by the holdings and searches of sections 3.1 and 10.

## 13. Source registration handoff

Sources read here that the library does not yet hold. Their receipt locations are given in the
stage result's `notes`, not here.

1. **Bede, PL 94, Internet Archive item `patrologiaecursu0094mign`, page images** n32, n33 and n34
   (cols. 53-54, 55-56, 57-58), fetched 2026-12-16 from
   `https://archive.org/download/patrologiaecursu0094mign/page/nNN_w1800.jpg`, with n35 and n36
   fetched alongside and not used. SHA-256: n32 `915528d0ba97be88258341c68a58852ac9a567b1f74481ddbb4091a4e0fd2ef4`
   (1,142,627 bytes); n33 `0b81f822fd0cea4ecf49755226b03bae2030a794248ad46d2f674cf29afb8179`
   (1,215,456 bytes); n34 `f99659a9c7bc9ae52f64b74f7d929b0d9a62d207708b4866bf65adf201fac9d2`
   (1,214,670 bytes). They control
   the Bede sentences quoted in sections 4 and 8 and in research/interpretations.md (readings 1-3).
   They belong to `work.bede.homiliae-evangelii`, edition `…1862-migne-pl-94`, as remote page-image
   artifacts beside the tracked OCR `…ia-djvu-ocr-518df376`. A passage record for *Hom.* I.11 (PL 94
   Hom. X, cols. 53-58) would let the binding name the verified locus.
2. **The dated Ordo responses** named in research/context.md (ICRSP France, FSSP France and the
   FSSPX texts API, fetched 2026-12-16 with their SHA-256 values recorded there) were not re-fetched
   or read in this stage and are not held by it. If the study cites any of them for the occurrence,
   they need registration first; otherwise the study rests the occurrence on the Missal and
   rubrics alone.
3. Nothing else read here is unregistered. The four whole PDFs (1962, Mame 1922, Pustet 1862,
   Lasance 1945) were fetched and matched to their registered hashes; they need no registration.
   The Corpus Thomisticum page for *ST* III qq. 27-39 was re-fetched and matched the registered
   restricted HTML (`…sth4027-html-5194d64c`, SHA-256 `5194d64c…`); the tracked text artifact
   was read.

4. **Iteration 1.** Nothing newly read is unregistered. Three registered files were re-fetched on
   2026-12-16 and matched their registered SHA-256 and length before use: the Marietti 1929 vol. II
   facsimile (`…1929-marietti-volume-2.ia-facsimile-cf159807`), the 1866 Bellarmine facsimile
   (`…osullivan-duffy-1866.commons-ia-facsimile-78b290d4`) and the Corpus Thomisticum page for
   *Super Hebr.* cc. 1-6 (`…super-hebraeos.2026-12-14-corpus-thomisticum.che01-html-fe64bbf3`,
   restricted). Bede's leaf n33 was re-read from the research stage's copy, whose hash matches the
   registered leaf. The new bindings (section 16) need disposition rows. Passage records that would
   let them be admitted: Bellarmine, Ps 88 explanations 11 and 14 and Ps 97 explanation 4 (printed
   pp. 272 and 307); Aquinas, *Super Tit.* c. 2 lect. 3 (Marietti printed pp. 272-274) and *Super
   Hebr.* c. 1 lect. 1 (printed pp. 288-290, of which p. 290 was read on the image).

5. **Run `6ecfa939b7ba9a13`, 23 December 2026.** Everything newly read and used is registered; the
   new and amended bindings (section 17) need disposition rows. Two publisher files no longer match
   their registered bytes and were used only to confirm numbering and sense: the Sabbatismus bilingual
   EPUBs of Leo's *Sermones* (now 888,795 bytes, SHA-256
   `199d317157276a5c8bf06db00659fdbc4261fd387b22ec7a4e4c570a4cb62d2d`) and of Bernard's *Sermones de
   tempore* (now 1,076,535 bytes, SHA-256
   `80e8c6867ee0da266fdb8607e61ce589b35802c86b0891be930e4ae3e4ef90f8`). Registering their current
   bytes would let the study quote Leo's and Bernard's Latin; nothing in the records needs it.

The registration stage may also wish to add passage records for the loci read in registered
artifacts that have none (Jerome *In Is.* III on 9:6; Cyril *In Is.* on 9:6; Augustine *En.* 97 and
88; Chrysostom *Hom. in Tit.* 5 and *Hom. in Hebr.* 1; Jerome and Ambrosiaster on Tit 2; Bernard's
sermons; Guéranger and Schuster on 1 January; Durandus VI.15). That is optional.

## 14. Binding notes

research/source-bindings.toml binds every source read here by its registered ID, with the loci
read, the role (textual-control, rights-control, translation-control, direct-witness, reception,
context or lead) and the states reached. "Inspected" means the bound locus was read in the bytes
named; "verified" means it was read on a page image. Fingerprints are from `tools/source-library
fingerprint`, computed on 2026-12-16 against the checkout's library. The Bede page images
(section 13) were not bound by the research stage; the source-registration stage bound them
(section 15). research/review-dependencies.toml declares the records outside
the leaf that the research relies on and that the bindings do not seal. Iteration 1 added bindings
69-77, used the role `official-control` for the AAS 52 decree, and amended bindings 1, 60 and 64
(section 16); their fingerprints were computed on 2026-12-16 in the same way. Run
`6ecfa939b7ba9a13` amended and added the bindings named in section 17.

## 15. Source registration outcome

Written on 2026-12-16 by the source-registration stage (iteration 0) of the same run. It changes
no reading above; it records what the library now holds and how the bindings were reconciled.
research/source-dispositions.toml gives the disposition of every binding.

- **Bede page images (13.1).** Re-fetched by the same route on 2026-12-16 and found byte-identical
  to the research copies (same SHA-256 and length). Registered as remote page-scan-image artifacts
  of `edition.bede.homiliae-evangelii.1862-migne-pl-94`: `…ia-leaf-n32-915528d0` (cols. 53-54),
  `…ia-leaf-n33-0b81f822` (cols. 55-56) and `…ia-leaf-n34-f99659a9` (cols. 57-58). The bytes are
  not retained, for the reason each record states; the OCR is retained. Bound as bindings 66-68
  (textual-control, verified). Leaves n35 and n36 were not used and are not registered. Reading the
  images showed that the tracked OCR lacks the first printed line of col. 58 ("sabbati, facta est,
  sanctificare consuevit, ut quo-"); this is recorded on the n34 record. No passage of the homily
  was cut: the OCR does not establish its wording, and the images have not been transcribed.
- **Ordo responses (13.2).** Not registered; this stage did not read them.
- **Passages cut and joined to canonical edges (13, last paragraph).** Augustine, *En. in Ps.*
  97.1-4 and 88 s. 1, 12 and 15; Cassiodorus, *Exp. Ps.* 97, sectiones 6-9 (Ps 97:1-3), and 88,
  sectiones 16 and 19 (Ps 88:12, 15); Jerome, *In Is.* III on 9:6-7, through a derived artifact of
  the Wikisource revision that removes the pagination markers 133 and 134; Aquinas, *ST* III q. 37
  aa. 1-2, the bodies of the articles. The other loci named there were already held as passages
  (Cyril *In Is.* 1.5.21-22, Chrysostom on Titus 5 and Hebrews 1, Jerome and Ambrosiaster on Tit 2)
  and are admitted from them; Bernard, Guéranger, Schuster and Durandus remain deferred.
- **Binding corrections.** Rupert's PL 170 search (binding 61) is bound as `context`, not `lead`:
  its hits were inspected and set aside, and a lead must be uninspected. The 1909 Bernard
  (binding 62) is bound as a catalog-only lead: it was located, not read.
- **Matrix (3.1).** No change of reading. For Lk 2:21 the Bede page images are now registered; for
  Isa 9:6, Ps 97:1-4, Ps 88:12, 15, Tit 2:11-15 and Heb 1:1-2 every patristic witness read is now
  admitted at the verses read, except where a row of research/source-dispositions.toml says
  otherwise.
- **Shared-record defects (section 11).** Not repaired; reported again in the stage result.

Iteration 1, written on 2026-12-16 by the source-registration stage (iteration 1) of the same run,
after research iteration 1 (section 16). It changes no reading above.

- **Bellarmine (bindings 70-72).** Explanations 11 and 14 on Ps 88 (Vulgate 88:12 and 88:15) and
  explanation 4 on Ps 97 were collated with the 1866 printed pages (pp. 272 and 307) and cut as
  passages. The two on Ps 88 differ from the print only in spelling and in Arabic chapter numbers
  and are cut from the registered web text. In explanation 4 the web text reads "glorious joy"
  where the print reads "glorified joy" (1 Pet 1:8); a checked derivative of that one line,
  now `…2026-09-05-osullivan-ecatholic2000.checked-psalms-a2d57f3a`, carries the printed word and
  controls the passage. All three are joined to canonical edges. With the passages already held on
  Ps 97:1-3, every Bellarmine explanation read here is admitted.
- **The Athanasian *Expositiones* (bindings 73-74) and Cornelius on Tit 2:11-13 (binding 77).**
  Already held as verified passages with canonical edges; admitted from them.
- **Aquinas on Tit 2 and Heb 1 (bindings 75-76).** Deferred. No checked text of either Marietti
  lecture exists, and the Corpus Thomisticum text is restricted and cannot be retained, so its row
  is rejected for corpus admission. A transcription of *Super Tit.* c. 2 lect. 3 (printed
  pp. 272-274) and *Super Hebr.* c. 1 lect. 1 (printed pp. 288-290) from the Marietti page images
  would let both be admitted.
- **The 1960 decree (binding 69).** Not commentary.
- **Pins.** The binding digests of bindings 1, 60 and 64, whose loci and context research changed,
  were renewed after the changed loci were reread; their fingerprints did not change.

## 16. Research iteration 1: what changed

Written on 2026-12-16 by the research stage (iteration 1) of the same run, in answer to the research
review's blocking findings RES-001 to RES-004, with the advisories RES-005 to RES-008 cleared where
they fell in the files being revised. Nothing above that is not named here was changed.

- **The 1960 decree (RES-001).** The AAS 52 checked transcription is bound (binding 69, role
  `official-control`, state inspected) at its loci p. 686 (1 ian.), p. 706 n. 6 a, p. 707 n. 12 a and
  p. 709 n. 22, the last because section 1 relies on the 2-5 January rubric. Section 1 states what
  each locus says. The binding needs a disposition row (not commentary) from the source-registration
  stage, which owns research/source-dispositions.toml.
- **The reception of the psalms, the Epistle and the Alleluia (RES-002).** Read and bound: Bellarmine
  on Ps 97, explanations 1-4, and Ps 88, explanations 11 and 14 (the Vulgate's 88:12 and 88:15), in
  the registered web text and on the 1866 printed pages (bindings 70-72); the *Expositiones* under
  Athanasius's name on Ps 97 and Ps 88 in the registered PG 27 Greek, with the English (bindings
  73-74), which say nothing on 88:15; Aquinas, *Super Tit.* c. 2 lect. 3, on the Marietti 1929 page
  images, and *Super Hebr.* c. 1 lect. 1, in the Corpus Thomisticum HTML and, for p. 290, on the
  Marietti page image (bindings 75-76). Cornelius a Lapide on Tit 2:11-13 was read for 2:13 and is
  bound (binding 77); the lead binding 64 is narrowed to Cornelius on Hebrews, which was not read.
  Sections 3.1, 4, 5, 8.4, 10 and 12 carry them; two disagreements they bring out are new (8.5 on Ps
  88:15, 8.6 on Ps 97:3). Aquinas's reading of Tit 2:13 is in 8.4 and in reading 3's Difficulty. The
  "not held as text" and "not read within the bound" entries are replaced by what `discover` listed
  and the concrete reason each other holding was not read.
- **Bede (RES-003).** The col. 56 sentence is now quoted with its governing clause (*non expositione
  … sed sollicita ac vigili eget intentione*), read again on the page image of leaf n33, with Bede's
  own answer (Matt 1:21; saved from sins, from corruption and from death). Section 4's row, reading
  2's carrying-author entry and its Moral sense are restated to match. Bede's *non angelum, non
  archangelum, sed Filium* (col. 53) glosses Gal 4:4, not Isa 9:6; it is dropped as an answer to the
  "Angel" question in section 8.2 and in reading 2's Difficulty, and both say why.
- **Durandus (RES-004).** Section 6's row is corrected from the OCR at lines 3032-3046: his day has
  two Masses, the first of the Virgin (*Vultum tuum*; Communion *Simile est regnum caelorum*), the
  second of the Son (*Puer natus est nobis*, or elsewhere *Dum medium silentium*); the Epistle he
  names is *Apparuit benignitas*, Tit 3, with the Gospel *Postquam consummati sunt* and the Alleluia
  *Multifarie*. He thus shares the Introit, the Alleluia and the Gospel with this formulary and
  differs in the Epistle and in the Marian Mass. His answer on the title is given as he gives it: it
  is said that the feast is of the octave of the Nativity, but nothing prevents calling it a feast of
  the circumcision. The finding called the Marian Mass the second; Durandus calls it the first
  (*Prima, de pariente*). Binding 60's loci and context name the Mass lines.
- **Advisories.** RES-005: the Ambrose matrix row is split; II.55 and the first part of II.56 stay
  direct exegesis of Lk 2:21, and the virginal-birth sentences of II.56-57 are entered as Ambrose on
  Lk 2:23 (Exod 13:2), context. RES-006: section 7.1 now says the antiphon agrees with the Septuagint
  in structure and in one title for the six names, and differs from Jerome's Latin of it in *Puer*,
  *imperium* and *Angelus* (*parvulus*, *principatus*, *nuntius*). RES-007: binding 1's loci now name
  the *Calendarium* (PDF p. 47) and *Rubricae generales* p. XV (PDF p. 13), re-read on page images
  in this iteration, and the rubric pages located on the text layer (PDF pp. 15-17, 29-33). RES-008:
  section 11, item 7, reports the Offertory's setting label to the orientation record's owner.
- **Not changed.** The chronology record and its annotations were not regenerated: no appointed
  locus changed. research/review-dependencies.toml is unchanged: every new witness is bound.

## 17. Run `6ecfa939b7ba9a13`: what this research stage changed

Written on 23 December 2026 (iteration 0, model `claude-opus-5-6`). The records of run
`1a232bf78b476838` were checked at their witnesses; every quotation was compared with its bound text
or page image. What is not named here stands as it was.

- **Corrected.** Swete does hold Isaiah: the Greek of Isa 9:6 is read on the 1905 page and quoted, and
  section 7.1 now says that the single title is the shorter Greek's (sections 3.1, 7.1, 11.6;
  propers/verified.md; reading 2's Limits). Ambrose's sentence in the matrix had lost its verb;
  *aperiret* is restored, and the row now follows the rows on Lk 2:21, which had come to stand under
  its heading. Bede's limit on the law's circumcision is cited from Bede and not from the *Catena*
  (8.1). The editorial synthesis said that three orations name the Virgin; only the Collect and
  the Postcommunion do. A dated Ordo and Lasance's English for the Preface and *Communicantes* are
  registered, and the statements that they were not, or were not read, are replaced. The name of
  Bellarmine's checked artifact is corrected (15).
- **Read and added.** Bernard's third sermon, on the eighth day, in the 1921 English already bound:
  the Head takes the medicine for the members (reading 1), and the eighth day as discretion (its
  Moral sense). Bede, *In Lucam* I on 2:21 (readings 1 and 2). Aquinas, *Super Isaiam* c. 9 (reading
  2; 8.2, 8.3). Three passages of Leo as illumination for the Collect, the Preface and the Alleluia.
  Aquinas on Titus 2:13 explains *salvatoris* from the name (reading 2). Cassiodorus refers the
  Gradual's *iubiláte* to the judgment (reading 3) and makes the seeing of Ps 97:3 one of faith (8.6).
  Hebrews 1:4 is noted beside the Introit's *Angelus* (8.2, **Editorial**). Bernard, *Super Missus
  est* III.14, on *natus* and *datus* (reading 2, moral sense); Aquinas, *ST* III q. 37 a. 3 *ad 2* (reading 1); Jerome
  on Tit 2:15; Ambrosiaster's *Quaestio* 50 (8.1, support); Cyril's Greek on Luke, as a control of
  Payne Smith. Cornelius on Isa 9:6, Lk 2:21 and Heb 1:1, Eusebius, and Athanasius to Marcellinus were
  read for context and carry nothing.
- **Occurrence.** The First Friday and the rubric pages read on images are entered (1).
- **Chronology.** Regenerated and inspected (9).
- **Bindings.** Amended: 1 (loci), 45 (Cassiodorus, 97.1-10), 49 (Jerome, 2.15), 53 (*ST* III q. 37
  a. 3 *ad 2*), 56 (Bernard's third sermon), 72 and 75 (the pages read again; date only), 63 (Bede *In
  Lucam*, from lead to read passage), 64 (Cornelius on Heb 1:1, from lead to read passage) and 65
  (Leo, from lead to the tracked Spanish). New: 78 and 79 (Swete, verse text and 1905 page), 80 (Aquinas
  on Isaiah), 81-83 (Lasance's English of the Preface and *Communicantes*), 84 (the ICRSP Ordo entry),
  85 (Cornelius on Isa 9:6), 86 (Bernard, *Super Missus est* III.14), 87 (Cyril's Greek on Luke), 88
  (Ambrosiaster, *Quaestio* 50), 89-91 (Eusebius), 92 (Cornelius on Lk 2:21), 93 and 94 (Athanasius to
  Marcellinus, Greek and English) and 95 (Codex Zacynthius, scholium 081-4). These need new or
  renewed rows in research/source-dispositions.toml, which the source-registration stage owns.
