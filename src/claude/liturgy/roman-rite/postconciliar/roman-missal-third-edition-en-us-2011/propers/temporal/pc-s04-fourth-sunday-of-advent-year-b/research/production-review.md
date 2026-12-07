# Production and review record

## Author-study, iteration 0

Authored 7 December 2026 in `proper-study` v20, run `4ff8210409c9cb67`, seeded
at commit `c8455fc486d626fae5b10eca6f1fadcd91cf2da6`, by `claude-opus-5-5` in a
fresh Claude Code harness subagent (dispatched reasoning effort high). The study
is *The Fourth Sunday of Advent, Year B*, formula `PC-S04-B`, Lectionary no. 11,
for 20 December 2026. No prior, carried or advisory finding was forwarded to the
stage. No research evidence record was changed.

### What the study contains

- **Opening** (`sections/00-opening.tex`): Nathan's oracle and Gabriel's message,
  the standing notice on the study English, the three difficulties and a map of
  the twelve appointed texts.
- **Appointed texts** (`sections/05-appointed-texts.tex`): Douay–Rheims
  (Challoner) at every Scripture text, with unappointed verses marked; Latin
  incipit and an original description for the Collect, the Prayer over the
  Offerings, Preface II of Advent, the Prayer after Communion and the solemn
  blessing; Latin only for the antiphons and the psalm response. Notes on
  2 Samuel 7:16, Psalm 88:4 and 27, the place of the Romans doxology, Luke 1:28
  and 35, and *vocabitur* against the *Nova Vulgata*'s *vocabit*. One
  `proper-<key>` label stands at each of the twelve keys.
- **Each text in its setting** (`sections/10-texts-in-setting.tex`):
  *Praenotanda* 67, 93 and 123 and the three *Ordo* titles; the antiphons' older
  place on this Sunday and the Advent Ember Wednesday; the Cyrus prophecy and
  Isaiah 7:1–13; the Collect's history (Hadrianum Annunciation *ad complendum*,
  the Advent votive Mass, the 1922 commemoration, 7 October); the omitted verses
  of 2 Samuel 7 and the psalm's lament; Romans 1:2–5; Zechariah's question.
- **Three interpretations**, under the lane keys of `research/interpretations.md`,
  each with its own difficulty, carrying authors and four senses:
  `house-for-ever` (Augustine, Irenaeus, Bede, Bernard), `mystery-made-known`
  (Chrysostom, Aquinas on Romans, Ambrose, Bede, Bernard, Irenaeus) and
  `dew-and-the-opened-earth` (Jerome, Aquinas on Isaiah, Irenaeus, Bernard,
  Augustine).
- **Comparison**, generated date appendix, liturgical resolution with all twelve
  branch identifiers, scope appendix and References.

### Bounds observed

- RES-012: the moral sense of `mystery-made-known` rests on Chrysostom's own
  address to the believers in Rome. Ambrose and Bernard are cited for what they
  say of Mary, not as speaking to the hearer.
- RES-013: Jerome is given as keeping *vocabis*, addressed to the house of David,
  and then allowing the Virgin's naming. The comparison states his order and
  Aquinas's two readings.
- RES-014: Aquinas's *In Isaiam* 45 is used only in `dew-and-the-opened-earth`.
  Aquinas carries `mystery-made-known` through *Super Romanos* c. 16 l. 2 alone.
  The stale tags in `research/scope.md` and binding 58 were left unchanged as
  research records.
- Lapide and Augustine on 2 Samuel 7:14, Aquinas and Chrysostom on the mystery of
  Romans 16:25, Aquinas and Jerome on Isaiah 45:8, and Jerome and Aquinas on the
  verb of Isaiah 7:14 are each stated as the authors hold them. No interpretation
  rests on resolving them.
- Jerome's *Sapientia aedificavit* is said of Isaiah's sign and is reported so;
  its setting beside Nathan's oracle is stated as a juxtaposition.
- Augustine's and Cassiodorus's application of the psalm's lament to the Jewish
  people is set aside, and the scope appendix says so.
- No approved United States English is reproduced. The descriptions of the
  prayers were written from the Latin.
- Fathers read in English translation (Irenaeus, Chrysostom, Augustine's *City of
  God*, Bellarmine, Lapide, the catena on Luke) are reported, not quoted. Aquinas
  on Romans is a restricted web text, and only short phrases are quoted.

### Extent

About 10,300 words of exposition (opening, setting, interpretations, comparison),
of which about 7,350 are in the three interpretations. The printed appointed
texts and the appendices are not counted.

### Source limits

- The 2002 *Missale Romanum* Latin of the orations, Preface and blessing, the
  *Ordo lectionum Missae* titles and the *Nova Vulgata* are not tracked text in
  this checkout; their incipits and the titles were checked against the reviewed
  research only.
- The Latin of Jerome, Augustine, Ambrose, Bede and Bernard was read in the
  research passages from the Migne printings. Aquinas on Isaiah, Rupert and
  Durandus were read in machine text of printed editions (Parma 1863, PL 170,
  Lyon 1612); quoted phrases were matched allowing for OCR noise.
- No *Graduale Romanum* or antiphoner was read; the earliest manuscript use of
  the two antiphons is not established.

### Checks

- Every Douay–Rheims block was compared mechanically, verse by verse, with the
  tracked Challoner text; inline Scripture quotations likewise. Three inexact
  inline quotations (2 Samuel 7:12, Psalm 88:2, Isaiah 7:11) were corrected.
- Every Latin passage quoted from a Father or medieval writer was compared with
  the tracked or research texts. The remaining unmatched Latin is the Missal's
  incipits and the *Ordo* titles.
- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check` (content phase, research edition, source mode,
  all presentation contracts), `check-proper-components`,
  `check-content-preflight` (every check, and `provenance-matches-run`) and
  `check-generation-metadata`: pass.
- `document-schema check` reports one error: the companion `synthesis.tex` does
  not exist yet. A later stage writes it.
- Web probe: converted, with all twelve `proper-<key>` anchors.
- No print proof was made at this stage.

## Author-study, iteration 1

Revised 7 December 2026 in the same run, by `claude-opus-5-5` in a fresh Claude
Code harness subagent (dispatched reasoning effort high), after the study
review. Four blocking findings (STU-001 to STU-004) and four advisories (STU-005
to STU-008) were forwarded. No research evidence record was changed.

### What changed

- **STU-001.** The sentence crediting Bernard with a throne claimed before
  Pilate is gone. Bernard's paragraphs now report *Super Missus est* 4.1 and 4.2
  as he argues them: the Pilate scene is his objection, the throne is given
  *super Sion* (Ps 2:6), and the cry "We have no king but Caesar" is the earthly
  house of Jacob refusing him. The Collect is joined to Bernard's moral
  paragraph by its own two words, *gratiam* and *gloriam*, stated as an
  observation on the words and not as Bernard's.
- **STU-002.** The either/or opening lane 1 is replaced; Luke 1:27 is stated
  with Bede's *de utroque* (checked in the research Bede text) and Irenaeus;
  lane 3's opening credits Irenaeus with the second difficulty only; Jerome's
  *justum sive justitiam* (PL 24, checked) is quoted at its place and the
  summary contrasting both authors with the newer Latin is removed (the
  *Nova Vulgata* reading stays in the Entrance Antiphon note); Schuster's
  little plant is the Messianic kingdom (p. 353, checked).
- **STU-003.** The three closing subsections that walked the remaining texts
  are removed. Their substantive material now stands where the argument uses
  it: in lane 1 a subsection on the sign spoken to the house of David (Aquinas's
  *manente domo David*, Jerome's *vocabis* and Prov 9:1), Augustine's two
  generations in the s. I.5 paragraph, and Bernard's list of those who wait in
  the Bernard section; in lane 2 the Preface and Prayer after Communion beside
  Aquinas's construal of the mystery as the incarnation, the Prayer over the
  Offerings beside Bernard on the hidden manner, Augustine on Ps 88:2 (s. I.2,
  *Obsequantur membra mea*) in the obedience section, and a short closing
  subsection on the doxology's glory; in lane 3 the Collect and the Preface in
  the Aquinas paragraph, the Prayer over the Offerings at Luke 1:35, Augustine's
  heavens (s. I.3, s. I.6) and Schuster beside Bernard's rain on the fleece,
  and Guéranger after the three witnesses on Isaiah 7:14. At iteration 1 six
  texts were left out of a lane's prose; iteration 2 gave each a clause (see
  below). Only the solemn blessing in lane 2 has none. The opening no longer
  promises a pass through the rest of the Mass.
- **STU-004.** Every listed sentence crediting a liturgical text with the
  study's inference is rewritten to say what the text says, with the connection
  given to the writer who makes it or stated as the study's own. The response is
  stated as Ps 88:2a only, with v. 3 and v. 2b placed in the first stanza. The
  same pattern was repaired in `10-texts-in-setting.tex` (the Collect's
  *Angelo nuntiante*, the Alleluia verse, the two antiphons) and in the
  comparison's Mary's-consent row and paragraph.
- **Advisories.** STU-005: the paragraph of hypothetical misreadings in the
  comparison is cut. STU-006: the unsupported sentence on the two prayers is
  removed; the negative sacramentary search stays in the scope appendix.
  STU-007: the "Interpretations set aside" paragraph is removed and the search
  is described as a word search of the printed editions; the anti-Jewish turn
  in *En. in Ps.* 88 s. II.7 is not discussed in the body, which quotes only
  the *distulisti* sentence. STU-008: the Ambrose and Bede phrases are
  identified as Eph 3:9–10 (cf. Col 1:26), and Aquinas's citation of Eph 3:5,
  8–9 on Romans 16:25 is noted.

### Extent

About 10,100 words of exposition (opening, setting, interpretations,
comparison), of which about 7,280 are in the three interpretations. The printed
appointed texts and the appendices are not counted.

### Source limits

As at iteration 0. In addition: Aquinas on Isaiah 45 was checked against the
Parma machine text only, since the corpus thomisticum delivery is not held in
this checkout. Bernard 4.1, 4.2 and 4.8, Augustine *En. in Ps.* 88 s. I.2–4,
I.6 and II.6–7, Jerome on Isaiah 45:8, Bede on Luke 1:27, Aquinas on Romans 16
and Schuster p. 353 were re-read for this revision. The research limit that
says Jerome's and Aquinas's readings rest on the older words is left as a
research record; it overstates Jerome, who writes *justum sive justitiam*.

## Author-study, iteration 2

Revised 7 December 2026 in the same run, by `claude-opus-5-5` in a fresh Claude
Code harness subagent (dispatched reasoning effort high), after the second study
review. One blocking finding (STU-009) and three advisories (STU-010 to STU-012)
were forwarded. No research evidence record was changed.

### What changed

- **STU-009.** Each of the six texts that iteration 1 had left out of a lane now
  has a clause where that lane's argument uses it. No subsection or closing list
  was added. Each clause says what the text says, and a connection the text does
  not make is stated in the study's own voice.
  - Lane 1: the Preface (all the prophets foretold him, the Virgin Mother bore
    him), set after Irenaeus with the remark that the Preface does not name
    David; the solemn blessing beside Bernard's "for ever by glory"; the Prayer
    after Communion's pledge of eternal redemption, compared by the study with
    the promise to David.
  - Lane 2: the Entrance Antiphon, as a prophet's words still sung today, in the
    difficulty the lane opens with.
  - Lane 3: the second reading (Romans 16:26) beside Aquinas's own citation of
    Romans 1:2 for the prophets in the cloud; the Prayer after Communion in the
    anagogical sense, beside Schuster's two comings.
  - In lane 2 the suggested "Isaiah's prayer" was not used. In Isaiah 45:8 the
    words are the Lord's command, not a prayer.
- **Advisories.** STU-010: where the Alleluia verse stands in the Mass is now
  said once, in the setting section. The opening and the three lanes name the
  verse by its words. The repeated sentence on the two antiphons is removed.
  The note at the appointed text still says it too. STU-011: the Bede reference
  now reads "on 1:27 and 1:32--34" (PL 92 cols. 316--318); 1:27 was checked at
  col. 316C--D. STU-012: Bernard 4.11 is introduced as the word the prophets
  received against the Word made flesh in her, checked in the PL 183 passage.
  Ambrose *In Lucam* II.7 (*discamus et mysterium*; Mary, betrothed and a
  virgin, a type of the Church) is now given in the body of lane 2. It was
  checked in the Migne text, and the allegorical sense now only cites it.

### Extent

About 10,300 words of exposition (opening, setting, interpretations,
comparison), of which about 7,500 are in the three interpretations. The printed
appointed texts and the appendices are not counted.

### Source limits

As at iteration 1. Aquinas's citation of Romans 1:2 on Isaiah 45:8 was checked
in the Parma machine text. The solemn blessing and the Prayer after Communion
are described from the study's own notes at the appointed texts. No approved
English is reproduced.

### Checks

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check` (content phase, research edition, source
  mode, all presentation contracts; and the research phase with source
  dispositions), and `check-content-preflight` (every check, and
  `provenance-matches-run`): pass.
- `check-proper-components` for this leaf, and `web-edition check`, report one
  error: the companion `synthesis.tex` does not exist yet. A later stage writes
  it.
- Web probe: converted, with all twelve `proper-<key>` anchors.
- No print proof was made at this stage.

## Derive-synthesis, iteration 0

Written 7 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude
Code harness subagent (dispatched reasoning effort high), from the expansive
study as its third cold review accepted it. No prior, carried or advisory
finding was forwarded. No study section, research evidence record or shared
formulary record was changed. The component manifest gained only a corrected
comment; `publication.toml` gained `[document.synthesis]`, and
`tools/tpt document-types refresh` wrote `synthesis.tex` and the generated
page 2.

### What the concise study contains

- **Page 1**: the twelve appointed texts in order, with the opening Latin words
  of each antiphon, prayer and the psalm response rendered in English, and the
  four overview senses, each author named beside his own clause.
- **Page 2**: the generated Scriptural Date and Location page.
- **Themes and Movement** (pages 3–4): the texts in the order of the Mass, what
  each says, keeps and omits, Jerome's two ways of taking Isaiah 45:8, and the
  three questions.
- **Three Interpretations Compared** (from page 5), always naming the
  interpretations by title: the promise "for ever" (Augustine and Lapide on
  Solomon, Augustine on the psalm's lament, Irenaeus on the fruit of David's
  belly); the throne and the house of Jacob (Augustine, Bede, Bernard); the
  mystery kept silent and made manifest (Chrysostom, Aquinas, Bernard,
  Irenaeus, and Aquinas's cloud); Mary's question (Ambrose, Bede, Bernard);
  the opened earth (Jerome, Aquinas, Rupert, Durandus, Bernard, Augustine,
  Schuster); the sign sung at Communion, with the three interpretations'
  accounts of it; Mary's consent. A table gives each interpretation's own four
  senses.
- A scope note and References for the loci cited.

### Bounds observed

- STU-013: the Preface's *sustinuit* is given as "awaited", with the note that
  the verb can also mean that she carried him, following the 2002 Missal
  locus checked in that review. No argument rests on either sense; the study's
  joining of "bore" to Aquinas's budding earth is not carried over.
- STU-014: the Prayer after Communion is described as addressed to God; its
  conclusion is not discussed.
- The history of the Missal's texts (the older Ember Wednesday Mass, the
  Collect's earlier places) and the liturgical commentators' own Masses are
  left to the study. Rupert and Durandus are cited only for what they say of
  *Rorate* and of Mary's consent; Guéranger, Eusebius, Theodoret,
  Cassiodorus and Bellarmine, all supporting writers in the study, are not
  used.
- Disagreements kept: Augustine and Lapide on 2 Samuel 7:14; Aquinas's two
  meanings of the mystery and Chrysostom's reading; Aquinas and Jerome on
  ranking the senses of Isaiah 45:8; Jerome's *vocabis* and *vocabit* beside
  Aquinas's two readings; Bede and Bernard on Mary's resolve, which Ambrose
  does not mention at II.14–18.
- Links that no author makes are stated in the commentary's own voice. Writers
  read only in English (Irenaeus, Chrysostom, Augustine's *City of God*,
  Lapide, Schuster) are reported without quotation.

### Extent and checks

- Substantive words, counted on the author proof's text: page 1, about 600;
  Themes and Movement, about 1,550; commentary with its table, about 4,560;
  about 6,700 in all, with about 1,170 more in the scope note and References.
- Latin quotations from Augustine (*En. in Ps.* 88), Ambrose (*In Lucam* II),
  Bernard (*Super Missus est*), Jerome (*In Isaiam*) and Rupert were matched
  against the tracked passage records and artifacts; Bede against the research
  stage's retained Wikisource text; Aquinas on Isaiah 7 and 45 against the
  Parma machine text. Durandus is reported without quotation.
- `tools/tpt document-types refresh --check`, the content-phase source check
  of both the synthesis and the research editions with every presentation
  contract, `check-proper-components` for the synthesis edition, every
  `check-content-preflight` check of the synthesis edition including
  `provenance-matches-run`, and `check-generation-metadata`: pass.
- `document-schema check` reports one error: `homily.tex` does not exist yet,
  and `tools/print-document` refuses the leaf for the same reason.
- Author proof, compiled directly with pdflatex in scratch with a placeholder
  uncommitted revision stamp (not a print review): 12 pages, no overfull boxes
  or undefined references; inventory and overview on page 1, dates on 2,
  themes on 3–4, commentary from 5.

## Derive-homily, iteration 0

Written 7 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude
Code harness subagent (dispatched reasoning effort high), from the two accepted
studies. No prior, carried or advisory finding was forwarded. No study or
concise section, research evidence record or component manifest was changed.
The stage wrote `sections/homily/10-homily.tex`, `sections/homily/90-note.tex`,
the `[document.homily]` declaration and one contribution line in
`generation-metadata.tex`; `homily.tex` is generated.

- **Argument.** The first interpretation (`house-for-ever`), for an adult parish
  assembly, with Ambrose on Mary's question (*In Lucam* II.14–16) from the
  second (`mystery-made-known`). David offers to build the Lord a house; the
  Lord promises to build David one, for ever. The psalm's unsung lament and
  Augustine's *distulisti, non abstulisti* face the failure of David's line.
  Gabriel gives Nathan's promise to a son who is also the Son of the Most High
  (Bede), and the Lord builds the house himself by the Spirit (Lk 1:35; Jerome
  on Is 7:14 with Prov 9:1). Mary receives it, claiming nothing (Ambrose II.16).
  The second house is the Church, made of people, built by mercy and not by
  merit (Augustine, *City of God* XVII.8; *En. in Ps.* 88 s. I.5), in which
  Christ reigns against the vices by grace (Bernard, *Super Missus est* 4.2).
  The Collect, the Prayer over the Offerings and the Prayer after Communion are
  described from the Latin.
- **What changes for the listener, and the textual detail that changes it.**
  The question "Shalt thou build me a house?" (2 Sam 7:5) and "the Lord will
  make thee a house" (7:11) reverse who does the work for whom. Mary's "How
  shall this be done, because I know not man?" (Lk 1:34) is answered with the
  Spirit (1:35): no man builds this house. So Advent preparation is not a house
  the listener builds for Christ; it is consent to the house he builds, and the
  struggle against vice is Bernard's "as far as I am helped".
- **Outside the studies' prose.** Bernard 4.2's closing lines (he resists *quantum
  valeo*, pushes back *quantum juvor*, and prays *Veni ergo, Domine, disperge
  illos in virtute tua, et regnabis in me*), Augustine *En. in Ps.* 88 s. I.5's
  *non secundum merita nostra, sed secundum illius misericordiam firma est
  promissio*, and Ambrose II.16's *nullam sibi praerogativam tantae gratiae
  vindicavit* are used at loci the studies already cite, each read again in the
  tracked passage record. 1 Kgs 11:4, 12:16–20, 2 Kgs 25:7, Ps 89 (88):40 and 45,
  Prov 9:1, Rom 6:9 and Jn 19:15 are quoted or told from the tracked
  Douay–Rheims. The gloss on "house", the link from Jerome's Proverbs to
  Nathan's oracle, the sentence on Advent, the reason the kingdom has no end,
  the comparison of the gifts with David's cedar and the response are the
  homily's own. The sentences on baptism and on grave sin and confession state
  the Church's teaching.
- **Not inherited.** STU-013 (*sustinuit*): the Preface is not used. STU-014: the
  Prayer after Communion's addressee is not mentioned. SYN-003: Irenaeus is not
  used. The study's and concise study's rendering of Ps 88:39 as "thou hast put
  off thy anointed" is a translation of the Latin, not the Douay–Rheims (which
  has "thou hast been angry with my anointed"); the homily says that the word
  is in the Latin Bible Augustine read and quotes no English for it.
- **Upstream observations for the homily review to route.** (1) The concise
  themes and both studies print "thou hast put off thy anointed" in quotation
  marks at Ps 88:39 beside a statement that Scripture is quoted in the
  Douay–Rheims; the Douay–Rheims reads otherwise. (2) The References of both
  studies give *The City of God* as translated by Marcus Dods; the passage
  record states that Book XVII's English is George Wilson's, in Dods's edition.
  The homily's References say so.
- **The response beside recent ones in the series.** The First Sunday of Advent
  asks for confession, the Second for a word of comfort to someone else, and the
  Third for a morning thanksgiving for baptism. This one asks the listener to
  name to the Lord the vice that claims the throne and to say Bernard's "I have
  no king but the Lord Jesus", asking Christ to scatter it; confession is named
  only for grave sin, before Communion.
- **Sources read again.** Augustine, *City of God* XVII.8 (Dods edition) and
  *En. in Ps.* 88 s. I.5 and s. II.6–7 (Latin); Ambrose, *In Lucam* II.14–16;
  Jerome, *In Isaiam* III on 7:14; Bede, *In Lucam* I on 1:32 (the research
  stage's retained Wikisource text, whose hash equals the registered artifact);
  Bernard, *Super Missus est* 4.1, 4.2 and 4.8; the Douay–Rheims of 2 Kings 7,
  3 Kings 11–12, 4 Kings 25, Psalm 88, Proverbs 9, Isaias 7, Luke 1, John 18–19,
  Romans 6 and 1 Corinthians 3. Every Scripture quotation was compared
  mechanically with the tracked Douay–Rheims.
- **Length.** 1,427 spoken words: an estimated 11 to 12 minutes at 130 to 120
  words a minute. The text was read through silently for sense and for one
  hearing. It was not spoken aloud or timed.
- **Checks.** `tools/tpt document-types refresh --check`; the content-phase
  source and component check of the homily edition with every presentation
  contract; every `check-content-preflight` check of the homily preflight,
  including `provenance-matches-run`; `document-schema check` (no errors, three
  outputs); `check-generation-metadata`: pass. Author proof, compiled directly
  with pdflatex in scratch with a placeholder uncommitted revision stamp (not a
  print review): 4 pages, the homily in two columns on pages 1–2, the note and
  References on 3–4 with the rights notice; no overfull boxes or undefined
  references.

## Derive-homily, iteration 1

Revised 7 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude
Code harness subagent (dispatched reasoning effort high), against the first cold
homily review: two blocking findings and four advisories. Only
`sections/homily/10-homily.tex`, `sections/homily/90-note.tex`, one contribution
line in `generation-metadata.tex` and this section were changed; `homily.tex` was
regenerated. No study or concise section, research evidence record or component
manifest was changed.

- **HOM-001.** The speech no longer gives the assembly Bernard's sentence to
  say. The response is in the preacher's own words: find the rival that claims a
  seat in you, and ask the Lord, as Bernard did, to come and scatter it by his
  power and to reign in you. The note's item on the response now says what the
  speech asks and that it gives no text to be said. "I have no king but the Lord
  Jesus" and "I shall reign" remain in the speech only as Bernard's words
  reported, translated from the Latin of 4.2; Luddy's English (1921) reads the
  first the same way and the second as "I will reign".
- **HOM-002.** The reversal is stated where 2 Samuel 7 supplies it and the first
  paragraph now ends on "thy throne shall be firm for ever". The antithesis after
  it, the cedar at the hinge, the tag on David in the paragraph on Mary's consent
  and the cedar at the offertory are gone. The one later return to David's wish
  is at the hinge, after Jerome, where it adds the step that the body of Mary's
  son is the house built for the Lord to dwell in. The offertory sentence was cut
  rather than reworded, since the sentence before it already says that the
  Spirit makes the gifts holy.
- **Advisories.** HOM-003: the response now grows from Bernard's "claims a seat"
  and no longer uses the series' opener. The First Sunday of Advent had "So
  before Christmas … name to God the place where you have been asleep", and the
  Third had "Between now and Christmas … Say what the Church says … Say it to
  God". This homily now has none of "before Christmas", "name it to God" or "say
  what he said". The confession sentence stays: it is limited to grave sin before
  Communion, and the First and Second Sundays also name the sacrament. HOM-004:
  the Jerome sentence is split, and a short paragraph says, as the homily's own
  conclusion, that both meanings of "house" come true in Mary's son. HOM-005: the
  note gives Bede on 1:27 (*de utroque potest intelligi quod dicitur de domo
  David*, read again in the research stage's retained Wikisource text) for Mary's
  descent from David. The Bede entry in the References now reads "on 1:27 and
  1:32", and Bernard 4.2 is placed on Luke 1:33. HOM-006 concerns the two studies'
  References, which this stage does not edit; the homily's References already
  name George Wilson.
- **What changes for the listener.** Unchanged from iteration 0. The decisive
  details are "Shalt thou build me a house?" (2 Sam 7:5) and "the Lord will make
  thee a house" (7:11), with Mary's question answered by the Spirit (Lk 1:34–35).
- **Sources read again.** Bernard, *Super Missus est* 4.2 (Migne and Luddy
  passage records) and 4.8 (Migne); Bede, *In Lucam* I on 1:27.
- **Length.** 1,392 spoken words: an estimated 10.7 to 11.6 minutes at 130 to 120
  words a minute. The text was read through silently for sense and for one
  hearing. It was not spoken aloud or timed. This revision has not been
  reviewed.
- **Checks.** `tools/tpt document-types refresh --check`; the content-phase
  source check of the homily edition with every presentation contract; every
  `check-content-preflight` check of the homily preflight, including
  `provenance-matches-run`; `document-schema check` (no errors, three outputs);
  `check-generation-metadata`: pass. No print proof was made for this revision.

## Build-artifacts, iteration 0

Validated 7 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude
Code harness subagent (dispatched reasoning effort high). No prior, carried or
advisory finding was forwarded. No prose, evidence record, manifest, entrypoint
or generation record was changed; only this section was added.

- **Schema and owning gates.** `document-schema check --phase content
  --run-gates`: one document, three outputs, no errors. The
  generation-metadata, proper-components and content-preflight gates pass.
- **Source outputs.** The artifacts-phase source check (`--mode source`, every
  presentation, format, authority and orientation-v3 contract) passes. So does
  the content-phase check of each edition (research, synthesis, homily) with
  source dispositions required. `tools/tpt document-types refresh --check`
  reports the three entrypoints and both date pages current.
- **Review closure.** The research (contract proper-study-v5), study, synthesis
  and homily seals, computed again in source mode, equal those of the accepted
  reviews (research-review 2, study-review 2, synthesis-review 0, homily-review
  1).
- **Source identities** (`document-schema identities`, SHA-256):
  - content `71c94b83c26760e8fa07ec83222c5c96066d4e87d36e83fa928fed47815d9385`
    (34 inputs)
  - evidence `c1ffcb9c7a56ef3ec47a46674f09c74aee904cefbe55843669809689c924a41c`
    (1,918 inputs)
  - study output `06387c2d4dfe66542355ea6bee2cc23bd85a61f7e6c1d6cb78fb9356847ed80b`
  - synthesis output `f3741c46de736fdcd2c5a0e74f2b8626801ad06da99b766bbc0c68ddfbcb5bf4`
  - homily output `167c4bfb22acb1fa6397f2f51251291b2935a81ac2e77261d8edc0f59f31049b`
- **Repository source checks** (provider claude). `check-metadata`,
  `check-web-editions` and `check-proper-components` pass. In `check-sources`
  every target passes except `check-publication-inventories`: the Claude
  publication inventory does not yet record this leaf, and its hashes for the
  three edition-registry files this run changed are stale. Installation updates
  it. `check-web-edition-conversions` stops on this leaf because it has no
  alpha or hold disposition in the release record yet. That is also set at
  installation.
- **Not acted on.** The standing homily-review advisory HOM-009 notes that
  `generation-metadata.tex` declares only the iteration-0 authoring of the
  study, not its revisions at iterations 1 and 2. The study, synthesis and
  homily reviews all seal that file, so this stage left it unchanged.
- **Print.** No export was requested. No PDF was built or inspected.
