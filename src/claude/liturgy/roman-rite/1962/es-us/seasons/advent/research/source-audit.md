# Source audit: Adviento (es-US), 1962 Roman Rite

Each line names a claim or quotation family, the source read, and the check
actually performed. "Read" means the author read the stated locus in the
tracked file. Bindings for every source are in `source-bindings.toml`; every
block quotation has a row in `renderings.toml`.

## Rubrics and calendar

- First Sunday rule, season limits, classes, precedence, commemorations, rose
  vestments, Vigil on Sunday, Sunday Matins of three lessons, ferial Mass of the
  preceding Sunday: AAS 52 (1960) passages for Rubricae generales nn. 11, 15,
  20, 24-25, 30, 71, 108, 109, 111 a, 131; Breviary nn. 220, 222 a; Missal
  n. 299. Read: each passage's context and text. Breviary n. 191 (antiphons
  always whole before and after psalms and canticles) read in the AAS 52 OCR
  layer, p. 631, for the great antiphons in 1962.
- Thomas on 17-23 December ferias: n. 24 (universal II-class feast preferred,
  feria commemorated), n. 109 (Advent ferias privileged commemorations),
  n. 108 (privileged commemorations made at Vespers): hence the O antiphon at
  Vespers of St Thomas. Thomas falls in week III when the first Sunday is
  1-3 December (computed; scope.md).
- 1962 Missal has no Guadalupe Mass: the typical facsimile (sha 902cfa92…)
  read for the December Proprium de Sanctis (PDF pp. 511-522, no 12 December
  entry) and the Masses pro aliquibus locis (PDF p. 945 ff., only 7 December
  for December); its whole text layer searched for «Guadalup», no hit. The
  1962 calendar transcription (propers.yaml) likewise has no 12 December
  entry. No 1962 particular calendar for U.S. dioceses was consulted.
- Date ranges and overlaps: computed by script for 2026-2039 and cross-checked
  for 2026 with `tools/calendar-days` (see scope.md). Advent Sunday prefaces
  (Trinity) and the Ember Saturday's lack of a Mass listing in the extracted
  appointments: `src/sources/calendars/roman-1962/propers.yaml` (finding aid).
- On ferias with the Sunday Mass only the Gradual remains: propers.yaml note,
  read.

## Mass texts

- Sunday, Ember Wednesday, Ember Friday, Vigil and Immaculate Conception
  collects; Ember Saturday collect: editorial-projection passages and
  artifacts (Pustet 1862 antecedent collated with the 1962 facsimile). Read.
- Epistles and Gospels (Rom 13:11-14; Lk 21:25-33; Rom 15:4-13; Mt 11:2-10;
  Phil 4:4-7; Jn 1:19-28; 1 Cor 4:1-5; Lk 3:1-6; Ember lessons; Rom 1:1-6;
  Mt 1:18-21): propers.yaml citations, read. Gradual Ps 79:2-3 (Sunday III),
  Offertory Ps 84:7-8 (Sunday II), Alleluia and Communion Ps 84:8, 13
  (Sunday I): propers.yaml, read; Vulgate wording checked.
- Vigil Alleluia only when 24 December is Sunday: propers.yaml note and text,
  read. Vigil introit Hodie scietis: Pustet 1862 passage, read.

## Breviary (1888 Pustet, winter part)

- Hymns Creator alme siderum, En clara vox, A solis ortus cardine; Alma
  Redemptoris with its season rubric, Advent versicle and Gratiam tuam; first
  Vespers chapter, versicle and Ecce nomen Domini; the seven O antiphons and
  their rubric; O magnum mysterium; O admirabile commercium; Quando natus es;
  Vigil invitatory and Jerome incipit; Christmas Matins lessons iv, vi, vii:
  checked-text artifacts behind the passages, read and transcribed.
- Isaiah chapter for each day's first Matins lesson; Sunday homily authors
  (Gregory hom. 1, 6, 7, 20; Leo on the December fast): Breviary OCR, read at
  the Proprium de Tempore. Pre-1911 witness; its identity with the 1962
  Breviary is stated as probable but unverified in the scope appendix (not in
  the body).
- Jerome's Vigil lesson (Comm. in Matt. I on 1:18), rendered whole: Breviary
  OCR, pp. 174-175, read; OCR slips corrected (seciindo, fiigiens, ^gyptum).
- History from the same Breviary: title page (ex decreto Concilii Tridentini
  restitutum, S. Pii V jussu editum); general rubrics De Officio Semiduplici
  (Sundays semidouble) and De Commemorationibus 2-3 (feasts on Advent Sundays
  transferred or commemorated; patron, title or dedication kept with
  commemoration of the Sunday except on the first Sunday of Advent); 7
  December note «De Vigilia Immacul. Concept. B. M. V. nihil fit nisi in
  Missa». Read in the OCR.
- Pius V's bull Quo primum as printed in the 1962 typical Missal's front
  matter: read in the facsimile's text layer; paraphrased only.

## Scripture

- Every Torres Amat block (32) compared verse by verse with the registered
  TSV by script; all identical except the Psalm 24 title, omitted and said.
  Inline Torres Amat phrases (Is 1:16; 4:2; 16:1; 30:18; 42:1; 64:1;
  Ps 115:3; Lk 2:12) read in the TSV.
- Vulgate Latin printed (Is 1:3; 45:8; Ps 67:14; 84:8, 13; 115:3): read in
  the Clementine TSV. Ps 67:14 printed «si dormiatis inter medios cleros»,
  the image Bernard takes up in In adventu 5.1 (Torres Amat reads «en medio de
  peligros», so the Latin is given with a gloss, not TA).
- Lk 2:7 and 23:53: the manger and burial parallel is drawn from the action
  only; no verbal claim and no Greek remark (the SBLGNT check made for cold
  review 1 is no longer cited, after cold review 2, ADV2-002).
- Torres Amat inline phrases added: Rom 13:11, Lc 1:38, Lc 2:7 «no hubo lugar
  para ellos en el meson», read in the TSV.

## Fathers and spiritual writers (own renderings unless stated)

- Leo: sermons 12.4, 13, 19.1-2 from the checked PL 54 texts; sermon 21.1 and
  21.3 from the PL 54 OCR, chapter divisions checked (cap. II begins «Verbum
  igitur Dei Deus», so «Virgo regia … prius conciperet mente quam corpore» is
  21.1); the Breviary's lesson vi reads «caritatem» where Migne reads
  «misericordiam»; the rendering follows Migne.
- Gregory: hom. 1.1, 1.5, 8.1 (three pieces), 20 heading from PL 76 checked
  texts; hom. 6, 7 and 20 from the Latin Wikisource text (CC BY-SA 3.0,
  attributed in References). Hom. 6.1 and 7.1 summaries read against the text.
- Bernard: In adventu 1.1 (Latin incipit), 3.4, 4.1, 5.1, 5.2, 5.3; Missus est
  2.7 and 4.8; In vigilia Nativitatis 1.1 and 1.6 from the PL 183 OCR (§6 is
  damaged in the middle; only its legible opening and close are used, and the
  gloss on «Juda sonat confessio» was cut back to what is legible).
- Guigo, Scala claustralium 1-2 and the PL 184 headnote on attribution.
- Ambrose, Expositio in Lucam II, 23, 41, 42 (CSEL 32/4 via the CC BY-SA 4.0
  normalization), read.
- Augustine, sermons 185.1 and 191.1 (PL 38 checked texts), read.
- Bede, In Lucam I on Lk 2:7 (PL 92 checked text), read.
- Cyril of Jerusalem, Catechesis XV, 1, from the Greek (PG 33 JSON).
- Martyrology 1902, 25 December, p. 193: printed whole in its Latin with the
  interposed rubrics, transcribed from the checked text; the Spanish is a
  third-person explanation, not a rendering for recitation (cold review 2,
  ADV2-001).
- Bernard, In adventu 5.1: the closing clause «in isto ut dormiamus inter
  medios cleros» now rendered (it was dropped without a mark).
- Teresa of Ávila, poem XI «¡Ah, pastores que veláis», Silverio 1919 tomo VI
  pp. 92-93: quoted from the registered checked text (lines 1-8, 15-20),
  footnote call omitted; attribution per Zimmerman 1913 p. xviii no. 11
  (autograph fragment at Florence). Records adopted byte-identical from
  another lane of the wave.
- *Directorio sobre la piedad popular y la liturgia*, Holy See Spanish page:
  bytes fetched 2026-12-16, SHA-256 equal to the registered artifact
  (10811d93…); nn. 96-105 and 109-111 read; quotations from nn. 99, 102 and
  111 and the paraphrase of n. 103 checked against those bytes.
- Luis de León, «Pimpollo», Onís 1914 OCR: the quoted passage pp. 76-77; the
  chapter opens on p. 51 with Is 4:2 (page fixed by the following header «52»).

## History and law

- History of Advent (Perpetuus, Tours 567 c. 18, Gelasian, Hadrianum,
  Ambrosian, Mozarabic, Amalarius, Honorius, Beleth): registered passages,
  read.
- Saragossa c. 4: Mansi III cols. 633-635 checked text, read and rendered
  (zaragoza-c4); date from the heading, aera 418 = A.D. 380. Mâcon c. 9:
  Maassen, MGH Concilia I, p. 157, checked text, read and rendered (macon-c9);
  dated 583 by Maassen's running head (the earlier draft's 581 came from
  Hefele and is withdrawn). Hefele is no longer used.
- Ambrosian Manuale: described from the record (codex saec. XI, for the
  canons of Valtravaglia; Proprium opens at St Martin; six Sundays).
- 1955 simplification: Cum nostra hac aetate, AAS 47 pp. 218-220 checked
  text, tit. II nn. 8-9, read.
- 1957 transfer of the Assumption-vigil fast to 7 December: Sacra
  Congregatio Concilii, decree of 25 July 1957, AAS 49 p. 638, read in the
  registered Vatican OCR PDF (sha 6cfd31d7…) and on the rendered page image.
- Eucharistic fast for the misa de gallo: Sacram Communionem nn. 2-3 (AAS 49
  pp. 177-178, checked text) and 1983 c. 919 (Latin passage), read.
- Fast and abstinence then and now (1917 cc. 1247, 1252; 1959 decree; 1983
  cc. 1246-1253; Paenitemini II, VI; 1966 U.S. statement ¶7, 17, 24-25,
  header date 18 November 1966, effective 27 November 1966; 1889 Manual):
  registered passages, read.
- 1889 Manual: given as 1889 practice only; whether its Advent-Friday fast
  or any U.S. indult still bound in 1962 is not established by a source held,
  and the appendix says so.
- Baltimore 1846 patronage: Decreta Concilii I, printed p. 244 (PDF p. 246),
  read on the page image rendered from the registered bytes (sha 3841a536…).

## Corrections made during checking

- Inline own renderings replaced by Torres Amat wording where Scripture
  (Ps 115:3; Is 1:16; 4:2; 16:1; 30:18; 42:1; 64:1); the Leo «prius mente quam
  corpore» locus corrected from 21.2 to 21.1; Leo 21.3 «caridad» corrected to
  «misericordia»; Pimpollo page kept at p. 51 after checking the header.
- Removed: Spanish Creed text; an unsourced kneeling rubric; a claim that the
  De profundis is the Church's prayer for the dead; an intent claim about the
  three Christmas Masses; an unsourced gloss on Judah; self-narration in the
  scope appendix.
- Cold review 1 (see `cold-review.md`): Ember Days removed from week IV;
  Lukan verbal claim withdrawn; councils cited from Mansi and Maassen; book
  self-narration removed from the body; Jerome's own answer rendered; the
  «nombre divino» contradiction in the O Emmanuel note removed; 1957 vigil
  fast, 1955 decree, Guadalupe, posadas, misa de gallo and Teresa added; daily
  course fixed (week IV Saturday entry removed; 7, 8 and 12 December in a
  dated list); saints lists completed.
- Cold review 2 (see `cold-review.md`): Martyrology given in Latin for
  reading aloud; Greek-verb remark removed; 1983 fasting age corrected to
  «hasta que cumplen cincuenta y nueve años» (c. 1252, «usque ad annum
  inceptum sexagesimum»); 1888 Breviary contents qualified in 05, 20, 22, 30,
  31, 32, 34, 36 and 90; Gregory hom. 1.1, Bernard 3.4 and 4.1 renderings
  corrected; Jerome restatement and Ambrose gloss corrected; Saturninus
  (29 November, 1962 Missal calendar, Comm.) added to week I; Psalm 24 title
  dropped from the introit block, as the record already said.
