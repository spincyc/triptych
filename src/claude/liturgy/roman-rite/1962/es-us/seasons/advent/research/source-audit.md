# Source audit: Adviento (es-US), 1962 Roman Rite

Each line names a claim or quotation family, the source read, and the check
actually performed. "Read" means the author read the stated locus in the
tracked file. Bindings for every source are in `source-bindings.toml`; every
block quotation has a row in `renderings.toml`.

## Rubrics and calendar

- First Sunday rule, season limits, classes, precedence, commemorations, rose
  vestments, Vigil on Sunday, Sunday Matins of three lessons, ferial Mass of the
  preceding Sunday: AAS 52 (1960) passages for Rubricae generales nn. 11, 15,
  20, 24-25, 30, 71, 109, 111 a, 131; Breviary nn. 220, 222 a; Missal n. 299.
  Read: each passage's context and text.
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
  the Proprium de Tempore. Pre-1911 witness; stated in the text.

## Scripture

- Every Torres Amat block (32) compared verse by verse with the registered
  TSV by script; all identical except the Psalm 24 title, omitted and said.
  Inline Torres Amat phrases (Is 1:16; 4:2; 16:1; 30:18; 42:1; 64:1;
  Ps 115:3; Lk 2:12) read in the TSV.
- Vulgate Latin printed (Is 1:3; 45:8; Lk 2:7; 23:53; Ps 84:8, 13; 115:3):
  read in the Clementine TSV.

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
- Martyrology 1902, 25 December, read; numbers checked; rubric on raised voice
  and kneeling read.
- Luis de León, «Pimpollo», Onís 1914 OCR: the quoted passage pp. 76-77; the
  chapter opens on p. 51 with Is 4:2 (page fixed by the following header «52»).

## History and law

- History of Advent (Saragossa c. 4, Perpetuus, Tours 567 c. 18, Mâcon c. 9,
  Gelasian, Hadrianum, Ambrosian, Mozarabic, Amalarius, Honorius, Beleth):
  registered passages, read; Hefele used for dated facts only.
- Fast and abstinence then and now (1917 cc. 1247, 1252; 1959 decree; 1983
  cc. 1246-1253; Paenitemini II, VI; 1966 U.S. statement ¶7, 17, 24-25,
  header date 18 November 1966, effective 27 November 1966; 1889 Manual):
  registered passages, read.
- Baltimore 1846 patronage: cited from the registered record, not read.

## Corrections made during checking

- Inline own renderings replaced by Torres Amat wording where Scripture
  (Ps 115:3; Is 1:16; 4:2; 16:1; 30:18; 42:1; 64:1); the Leo «prius mente quam
  corpore» locus corrected from 21.2 to 21.1; Leo 21.3 «caridad» corrected to
  «misericordia»; Pimpollo page kept at p. 51 after checking the header.
- Removed: Spanish Creed text; an unsourced kneeling rubric; a claim that the
  De profundis is the Church's prayer for the dead; an intent claim about the
  three Christmas Masses; an unsourced gloss on Judah; self-narration in the
  scope appendix.
