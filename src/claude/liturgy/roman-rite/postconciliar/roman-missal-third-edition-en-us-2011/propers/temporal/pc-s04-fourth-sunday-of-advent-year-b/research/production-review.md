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

## Author-study, iteration 3

Revised 7 December 2026 in the same run, by `claude-opus-5-5` in a fresh Claude
Code harness subagent (dispatched reasoning effort high), after the web review.
One blocking finding (WEB-001) and one advisory (WEB-002, on the converter) were
forwarded. No research evidence record was changed.

### What changed

- **WEB-001.** The proper format sets no section numbers, so a `\ref` to a
  section prints an empty number in print and, on the web page, either the
  label's name or a number that pandoc supplies. The study had four such
  references. In the opening, the sentence that introduces the three
  interpretations now names them in words only: the house God builds for David,
  the mystery spoken at last to Mary, and the dew from above that the opened
  earth receives. In "Each Text in Its Setting", the sentence on the chronology
  now names the Scriptural Date and Location appendix without a number. The
  contents list and the headings lead the reader to each. No `\ref` or
  `\pageref` remains in any section file of the leaf, and the concise study and
  the homily had none.
- **Provenance.** `generation-metadata.tex` now declares the study revisions at
  iterations 1, 2 and 3 beside the iteration-0 declaration, each naming the
  findings it repaired. This also answers the homily-review advisory HOM-009.
- **Not acted on.** WEB-002 asks for a change to the converter, which this stage
  does not edit. The study-review advisories STU-013 (the Preface's
  *sustinuit*) and STU-014 (the Prayer after Communion's conclusion) were not
  forwarded at this iteration and are left as they stand.

### Extent

As at iteration 2: about 10,300 words of exposition. Only the four
parenthetical references were removed.

### Source limits

As at iteration 2. No source was read again for this revision.

### Checks

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check` in source mode, content phase with the run
  date and artifacts phase, for each of the three editions with every
  presentation contract and source dispositions: pass.
- Every `check-content-preflight` check for each edition, including
  `provenance-matches-run`: pass. `check-generation-metadata`,
  `check-proper-components`, `check-web-editions` and `document-schema check
  --phase content --run-gates`: pass.
- Web probe: converted. The study's Markdown has no bracketed label, no link
  named by a number and no empty link. The two repaired sentences read as
  above.
- A print compile of the study (`tools/print-document`, research edition) built
  28 pages. Its text contains no "(section )" and no unresolved reference. The
  section labels still carry an empty number in the auxiliary file, but nothing
  refers to them. This was a check of the references, not a print review.

## Derive-synthesis, iteration 1

Revised 7 December 2026 in the same run, by `claude-opus-5-5` in a fresh Claude
Code harness subagent (dispatched reasoning effort high), from the expansive
study as its fourth cold review accepted it after the web-review repair. No
prior, carried or advisory finding was forwarded. The study's repair changed
only the four section references; nothing the concise study draws on moved. No
study section, research evidence record, shared formulary record,
`publication.toml` or component manifest was changed, and `synthesis.tex` and
the generated page 2 are current without a refresh.

### What changed

- **Section references.** The concise sources contain no `\ref`, `\pageref`
  or "section N"; the full study and its Scriptural Date and Location appendix
  are named in words.
- **Errors of the standing advisories.** The anagogical cell of the four-senses
  table credits Irenaeus only with what *Against Heresies* III.21.6 says, that
  the one who came down is the one who went up (SYN-003, STU-015). The concise
  study already gave *sustinuit* as "awaited" (STU-013), describes the Prayer
  after Communion as asked of God (STU-014) and does not report the Ordo's
  *praesertim* (STU-016).
- **The concise study's own advisories.** The literal overview row gains the
  Gospel (SYN-001). Chrysostom's application of the mystery to the nations,
  and Aquinas's construal of Romans 16:25–26 both ways, nations first, are
  restored in the commentary and the literal cell (SYN-002). Ambrose's
  *discamus et mysterium* and *Concepit nos virgo de Spiritu* (II.7) now give
  the reason his betrothal mystery belongs beside Paul's (SYN-004). The
  sentences that narrated the study's restraint are cut or restated, and
  Ambrose's silence on Mary's resolve is said once (SYN-005). The scope note
  uses ordinary verbs for the authors' connections and states the Aquinas
  transcription's rights once (SYN-006). Bernard's reading of Jacob's name as
  the one who supplants is given (SYN-007).
- **Others.** The References credit George Wilson with *City of God* XVII, in
  the edition of Marcus Dods, as the registered edition and the homily do
  (HOM-006, concise half). Psalm 88:39 is given as a rendering of its Latin,
  beside the Douay–Rheims "thou hast been angry with thy anointed" (homily-review
  observation).
- **To keep twelve pages.** The opening of the first comparison, Mary's
  question and the four-senses table no longer restate what the themes pages
  and the commentary's first paragraph already say; Aquinas's Trinity is
  given once, at Isaiah 45:8; the one-line introduction to the Communion
  section is cut.

### Extent and checks

- Substantive words, counted on the author proof's text with running heads:
  page 1, about 620; Themes and Movement, about 1,580; commentary with its
  table, about 4,700; about 6,900 in all, with about 930 more in the scope note
  and References.
- New quotations were matched against the tracked passage records: Ambrose
  *In Lucam* II.7 (Migne, Corpus Corporum record for Luke 1:26–27) and Bernard
  *Super Missus est* 4.2. Aquinas on Romans is reported from the research
  record, as the study reports it.
- `tools/tpt document-types refresh --check`; `scripts/_proper_study.py check`
  in source mode, content phase (date 2026-12-20, with source dispositions) and
  artifacts phase, for the synthesis, research and homily editions with every
  presentation, format, authority and orientation-v3 contract; every
  `check-content-preflight` check of the synthesis edition and
  `provenance-matches-run`; `check-generation-metadata`;
  `check-proper-components` for each edition and against the proof's auxiliary
  file; `document-schema check --phase content --run-gates` for this leaf:
  pass.
- Author proof, built with `tools/print-document` into scratch with an
  uncommitted revision stamp (not a print review): 12 pages, no overfull or
  underfull boxes and no undefined references; inventory and overview on
  page 1, dates on 2, themes on 3–4, commentary from 5, the four-senses table
  from the foot of page 10, and the colophon on page 12.

## Derive-homily, iteration 2

Rechecked and revised 7 December 2026 in the same run, by `claude-opus-5-5` in a
fresh Claude Code harness subagent (dispatched reasoning effort high), from the
expansive study and the concise study as their fresh reviews accepted them after
the web-review repair. No prior, carried or advisory finding was forwarded. Only
`sections/homily/10-homily.tex`, `sections/homily/90-note.tex`, one contribution
line in `generation-metadata.tex` and this section were changed; `homily.tex` is
current without a refresh. No study or concise section, research evidence
record, `publication.toml` or component manifest was changed.

- **What the study repair changed for the homily.** Nothing it draws on. The
  study's repair named three interpretations and the date appendix in words
  where it had referred to them by section number; the concise study's
  revision restored arguments the homily does not use and corrected the
  translator of *The City of God* XVII, which the homily's References already
  gave as George Wilson in Dods's edition. Lane 1 (`house-for-ever`) and Ambrose
  in lane 2 (`mystery-made-known`) report Augustine, Bede, Ambrose, Jerome and
  Bernard as the speech uses them, so the argument and the response stand.
- **Standing homily advisories.** HOM-007: Augustine's *distulisti* is now
  "delayed" where the speech first gives it and again in his conclusion ("He had
  delayed his coming"), so it cannot be heard as "repelled". One sentence gives
  his *manet omnino, Deus, quod promisisti* (*En. in Ps.* 88 s. II.7, read again
  in the tracked passage record), what God promised still stands. HOM-008:
  Bernard is introduced "in his homilies on this Gospel", as the study does,
  not as preaching them. HOM-009 concerns the generation record, and the study
  revision at iteration 3 answered it. HOM-006 concerns the studies'
  References: the concise study now credits George Wilson, and the expansive
  study's References (`sections/90-apparatus.tex`) still give "trans. Marcus
  Dods". That file is the study's, not this stage's, and is reported for the
  homily review to route.
- **Not inherited.** The homily refers to no section by number and has no
  `\ref`. It does not use the Preface (STU-013), names no addressee of the
  Prayer after Communion (STU-014), does not cite Irenaeus (STU-015, SYN-003),
  does not report the Ordo (STU-016), and quotes no English for Psalm 88:39
  (SYN-008).
- **What changes for the listener.** Unchanged from iteration 0. The decisive
  details are "Shalt thou build me a house?" (2 Sam 7:5) and "the Lord will make
  thee a house" (7:11), with Mary's question answered by the Spirit (Lk 1:34–35).
- **Length.** 1,400 spoken words: an estimated 10.8 to 11.7 minutes at 130 to
  120 words a minute. The text was read through silently for sense and for one
  hearing. It was not spoken aloud or timed. This revision has not been
  reviewed.
- **Checks.** `tools/tpt document-types refresh` (current, nothing written);
  `scripts/_proper_study.py check` in source mode for the homily edition,
  content phase (date 2026-12-20) and artifacts phase, with every
  presentation, format, authority and orientation-v3 contract and source
  dispositions; every `check-content-preflight` check of the homily edition and
  `provenance-matches-run`; `document-schema check --phase content --run-gates`
  (no errors, three outputs); `check-generation-metadata`;
  `check-proper-components`: pass. No print proof was made for this revision.

## Build-artifacts, iteration 1

Validated 7 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude
Code harness subagent (dispatched reasoning effort high), after the web-review
repair of the study and the fresh reviews of all three editions. No prior,
carried or advisory finding was forwarded. No prose, evidence record, manifest,
entrypoint or generation record was changed; only this section was added.

- **Schema and owning gates.** `document-schema check --phase content
  --run-gates`: one document, three outputs, no errors. The
  generation-metadata, proper-components and content-preflight gates pass.
- **Source outputs.** The artifact-gates source-output check (artifacts phase,
  source mode, every presentation, format, authority and orientation-v3
  contract) passes. So do the content and artifacts phases of each edition
  (research, synthesis, homily) in source mode with source dispositions
  required. `tools/tpt document-types refresh --check` reports the leaf
  current. No section file contains `\ref` or `\pageref`.
- **Review closure.** The research (contract proper-study-v5), study, synthesis
  and homily seals, computed again in source mode, equal those of the accepted
  reviews (research-review 2, study-review 3, synthesis-review 1, homily-review
  2).
- **Source identities** (`document-schema identities`, SHA-256):
  - content `654245b9c7aa5c8bf83a1126e81f8ce6b8912ff0537a600560163bd80b333a6e`
    (34 inputs)
  - evidence `c1ffcb9c7a56ef3ec47a46674f09c74aee904cefbe55843669809689c924a41c`
    (1,918 inputs), unchanged since iteration 0
  - render `673f244bd5284339f6c9c384a58d175c973db0f94e6569522e984c5e6be4a826`
  - study output `90573714d5ba45e6358b4de1023565492029b8f2ac3907f093f5c3e1fc8b4b36`
  - synthesis output `a19970ed74aae4e51406cc367e60cacc371658f1c110f2f1f69266c66990845a`
  - homily output `5f73de54b190228e63ce4a4ab14df341e8f0612951cdbc8fe5b14d1a9c8fa0b3`
- **Repository source checks** (provider claude). `check-metadata`,
  `check-web-editions`, `check-proper-components` and `check-web-edition` for
  this leaf pass. In `check-sources` every target passes except
  `check-publication-inventories`: the Claude publication inventory does not yet
  record this leaf, and its hashes for the three edition-registry files this run
  changed are stale. Installation updates it.
- **Standing advisories.** HOM-006 still stands: the study's References
  (`sections/90-apparatus.tex`) credit Marcus Dods with translating *The City of
  God* XVII, where the concise study credits George Wilson in Dods's edition.
  That file is the study's and is sealed by its review, so this stage left it
  unchanged.
- **Print.** No export was requested. No PDF was built or inspected.

## Install-publication, iteration 0 (7 December 2026)

Recorded in the same run by `claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched
reasoning effort high). No prior, carried or advisory finding was forwarded. No prose, evidence
record, component manifest, entrypoint or generation record was changed.

**Completed reviews.** The run's recorded results. The SHA-256 is that of the accepting result. Every
recorded result file still has its recorded hash, and the five review seals, recomputed in source mode
with the pipeline's own commands before this stage's edits, equal the inputs the accepting reviews
sealed.

| Review | Iterations and dispositions | Accepting result SHA-256 |
| --- | --- | --- |
| Research review | 0 changes required (6 blocking, 2 advisories, 6 observations); 1 changes required (1 blocking, 2 advisories, 2 observations); 2 pass, 3 advisories, 4 observations | `b053aea3288dede26380dda86295cf152481647c41bad004a7ab10230f389a1e` |
| Study review | 0 changes required (4 blocking, 4 advisories, 8 observations); 1 changes required (1 blocking, 3 advisories, 3 observations); 2 pass, 2 advisories, 7 observations; 3 pass, 4 advisories, 7 observations | `d447fa8b68be7d2324c47f2580abaa01bde7c23a208a0d0ef50c1c82e24c578a` |
| Synthesis review | 0 pass, 7 advisories, 3 observations; 1 pass, 1 advisory, 4 observations | `2ee0bb24e5662730229e471a3891a8e0cd3407b91140dc65b7f982412af849da` |
| Homily review | 0 changes required (2 blocking, 4 advisories, 2 observations); 1 pass, 4 advisories, 4 observations; 2 pass, 3 advisories, 4 observations | `9f9adcdfd04102b8f431349166958d8bfaefd476342fcc1aac3f2a1253bbe059` |
| Artifact gates | 0 pass; 1 pass | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| Web review | 0 changes required (1 blocking, 1 advisory, 2 observations); 1 pass, 1 advisory, 2 observations | `040859383149e2bcf809facf04f336db18d203cb9ee413ad2c49f76b06db1a12` |

Study review 3 judged the WEB-001 repair that web review 0 required, and synthesis review 1 and homily
review 2 judged the companions re-derived after it; web review 1 passed the repaired conversion.

**Web edition.** A fresh conversion of the study is byte-identical to the reviewed one (SHA-256
`ce6eefee6c9fe4a5cfb41e872b5ac29b31666392c901c2861943b1ec59de2453`, as in
`research/web-artifact.json`), and each edition's derived revision stamp is still
2026-12-07T22:08:26Z from committed sources. `web-edition.toml` records web review 1 as the study
reader's inspection. No review of the synthesis and homily conversions ran, so those readers are
converter-verified only.

**Release records and catalog.** `make add-publication` created the three release records (study,
`-synthesis`, `-homily`), each `alpha` under `perpetual-public-repository-2026`. In
`library/novus-ordo-liturgy.md`, the Claude cell of the Fourth Sunday of Advent row, until now
`Planned`, links the three Year B readers, and the page has one `claude:` marker for the leaf, GPT
being the primary provider. The row's other cells are unchanged; no other row or marker changed. No
PDF was built or linked.

**Checks run before the shared records were refreshed.** `tools/tpt web-edition check --leaf`: three
readers convert with every fidelity audit. `scripts/_proper_study.py check`, publication phase, with
the options of the publication gate: passed. `make check-web-editions`: passed.

**Shared records.** The Claude publication inventory, its classification review, the browser-product
descriptor and the release bindings are refreshed after this entry is written, because some of them
bind this file. The stage's result reports their outcomes.

**Standing findings.** HOM-006 (the study's References credit Marcus Dods with translating *The City
of God* XVII, where the concise study credits George Wilson in Dods's edition) and the converter
advisory WEB-002 stand. They, the other advisories of the passing reviews and the observations are in
`evaluations/blocking-findings-v1.toml`.

**Print.** No export was requested. No PDF was built or inspected.

## Author-study, revision run `03c1de71eac2736a`, iteration 0 (8 December 2026)

Revised 8 December 2026 in `proper-study` v21, run `03c1de71eac2736a`, seeded at
commit `ccfabe4f94ae94f9ace963447914c885be952d7e`, by `claude-opus-5-5` in a
fresh Claude Code harness subagent (dispatched reasoning effort high). The run
repairs what the first run left standing. No prior, carried or advisory finding
was forwarded in the packet; the study-owned items below come from the
revision's research handoff and from the research revised and reviewed in this
run. No research evidence record was changed by this stage.

### What changed

- **STU-014.** The Prayer after Communion's note now says that the prayer ends
  not with "through Christ our Lord" but with "who lives and reigns", said of
  the Son, whose birth its last words name. The prayer is addressed to the
  Father; the study no longer says the conclusion is addressed to the Son.
- **STU-015.** The third interpretation's anagogical sense credits Irenaeus
  only with what *Against Heresies* III.21.6 says ("He who descended was the
  same also who ascended"); "into the Virgin's womb" is gone from the
  attribution. Checked in the ANF text bound to the leaf.
- **HOM-006.** The References give *The City of God* XVII.8–10 as translated by
  George Wilson, in the edition of Marcus Dods (Edinburgh, 1871).
- **STU-016.** "How the texts were chosen" gives the *Ordo*'s *praesertim* as
  "especially from Isaiah" and states that this year's first reading is from
  Second Samuel; the sentence about "most" is gone.
- **STU-013.** Preface II's *sustinuit*: the appointed-text note says once that
  the verb can mean that the Virgin Mother awaited him or carried him, gives the
  Vulgate usage (Is 25:9, Ps 26:14, 32:20 for waiting; Is 1:14 for bearing,
  each checked in the tracked Clementine and Douay–Rheims), and says the title
  and the list of those who looked for him favour "awaited". The map and the
  first interpretation say "awaited". The third interpretation gives "awaited"
  and adds that the verb can also mean that she carried him.
- **The Romans doxology (research limit *Paul's doxology*, RES-016).** The
  appointed-text note says that the manuscripts place the doxology after
  chapter 14, 15 or 16 and some lack it, that the *New American Bible, Revised
  Edition* leaves its authorship open, and that Chrysostom and Aquinas read it
  as Paul's. The opening, the setting section, the second interpretation, its
  literal sense and the comparison no longer speak of it as Paul's in the
  study's own voice. This agrees with the Scriptural Date and Location row,
  which prints "author and date uncertain".
- **First interpretation.** A paragraph on Athanasius, *Expositiones in
  Psalmos*, Ps 88 (argument; v. 4 answered with 2 Sam 7:12–14; v. 27 with
  John 20:17), read in the Greek of PG 27. Bede's homily I.1 on when Christ
  reigns in the house of Jacob. The catena comment on Luke 1:32 attributed to
  Eusebius (scholium 033-2), which the scope appendix already named, is now
  reported in the body and listed in the References, which answers the
  study-review observation on it.
- **Second interpretation.** Augustine, *Quaestiones evangeliorum* II.1, on
  Zechariah's dumbness as the silence of prophecy until it was fulfilled, set
  beside the doxology as the study's own inference. A new subsection on Peter
  Chrysologus, Sermons 141–143: why Mary's question drew no rebuke (Sermon 142,
  *pectorum cognitor non verba, sed corda pervidit*), and the sifting he forbids
  his hearers (141, 143), with Bede's *bene jam credenti* (Hom. I.1). This works
  through the research limit *Asking and prying* in the witnesses' own terms.
  Bede's homily sentence that the prophet left the manner to the angel. The
  moral sense now rests on Chrysostom, Chrysologus and Bede's homily, which turn
  the point to their hearers themselves; Ambrose and Bernard are cited only for
  what they say of Mary (RES-012). Bernard 2.11's *Gabriel tandem exhibuit
  ipsam* is rendered "showed the Virgin herself" (RES-017, advisory).
- **Third interpretation.** Chrysologus, Sermon 143, on the rain poured into the
  fleece and wrung out on the cross, beside Bernard 2.7; neither quotes Isaiah
  45:8 there. Amalarius is not named anywhere in the study.
- **Apparatus and manifest.** The scope appendix reports Athanasius as read in
  Greek and not quoted, adds the joins of Athanasius and Chrysologus, and gives
  the New American Bible note as a witness to the doxology's place. The
  References add Athanasius, Augustine's *Quaestiones evangeliorum* II.1, Bede's
  homily I.1, Chrysologus's Sermons 141–143 and scholium 033-2.
  `proper-components.toml` adds Athanasius of Alexandria to the first lane's
  authors and carrying authors, Peter Chrysologus to the second lane's authors
  and carrying authors and to the third lane's authors, and corrects the lane
  comment on Eusebius.
- **Provenance.** `generation-metadata.tex` now states run `03c1de71eac2736a` of
  `proper-study` v21, and a contribution for this stage is added after the
  first run's.
- **Not acted on.** SYN-008, HOM-010 and HOM-011 belong to the concise study and
  the homily, which this stage does not edit; their files are unchanged and are
  rederived later in the run. The shared owner's `propers/verified.md` still
  summarises Preface II with "bore"; that record is not this leaf's to change.
  (Remark of 9 December 2026, research stage of run `de812c4c88951050`: the
  owner has since revised that summary, which now follows the Latin and no
  longer says "bore"; see `scope.md` section 3.9.)

### Extent

About 11,650 words of exposition (opening, setting, interpretations,
comparison), about 8,760 of them in the three interpretations, counted by the
same method as the published leaf, which gives it about 10,500 and 7,610. The
first run's print compile was 28 pages; no print compile was made at this
iteration.

### Source limits

Witnesses newly reported in the study were read at their loci for this stage:
Chrysologus, Sermons 141–143, in the tracked PL 52 OCR (lines 44588–45630);
Bede, Hom. I.1, in the tracked PL 94 OCR (lines 537–915); Augustine,
*Quaestiones evangeliorum* II.1, in the tracked transcription of PL 35;
scholium 033-2 in Houghton's tracked English; Irenaeus III.21.6 in the tracked
ANF text. Athanasius on Ps 88 was fetched again from the registered remote
artifact for this stage (SHA-256 `969a381f…`, 6,205,972 bytes, matching the
registration), read in uncorrected Greek OCR at lines 29747–29800 and
30183–30190, and kept outside the repository. All the Latin and Greek above is
uncorrected Migne OCR, not a critical edition. Nothing else was read again;
the limits of the first run's author-study entries stand.

### Checks

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition research
  --require-presentation --require-format --require-authority
  --require-orientation --require-orientation-v4 --mode source`: pass.
- Every `check-content-preflight` check of the study-preflight gate, including
  `references-used`, `house-voice`, `section-references` and
  `provenance-matches-run`: pass. `check-generation-metadata` and
  `check-proper-components --phase content --edition research`: pass.
- Web probe (`tools/tpt web-edition`, run artifacts `author-study-0000/web-probe`):
  converted, with the twelve `proper-<key>` anchors.
- No print proof was requested or made.

## Derive-synthesis, revision run `03c1de71eac2736a`, iteration 0 (8 December 2026)

Revised by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), from the expansive study as the author-study
stage of this run revised it and its review accepted it. The standing advisories
STU-017 to STU-020 and the first run's SYN-008 were forwarded as errors not to
carry into the concise study. No study section, research evidence record,
shared formulary record, `publication.toml` or component manifest was changed;
`synthesis.tex` and the generated page 2 are current after
`tools/tpt document-types refresh`.

### What changed

- **The doxology.** The concise study no longer calls Romans 16:25–27 Paul's in
  its own voice. The themes pages say that it closes the letter in the Latin
  Bibles, that the manuscripts place it after chapter 14, 15 or 16 and that
  some lack it; the literal overview row, the commentary and the four-senses
  table say "the doxology". It is read as Paul's only where Chrysostom and
  Aquinas so read it.
- **Preface II.** The inventory row and the themes pages render the Latin:
  *sustinuit* as "awaited", *ineffabili amore* as "with inexpressible love",
  and the hearers kept "keeping watch in prayer and rejoicing as they praise
  him". The approved English clauses named in STU-017 are not quoted, and the
  Preface clause of the study-review observation on the themes pages is not
  reintroduced.
- **Psalm 88:39 (SYN-008).** Only the verb of the Douay–Rheims is quoted,
  "thou hast been angry with"; "thy anointed" no longer appears.
- **New witnesses from the revised study.** Athanasius on Psalm 88 (Nathan's
  oath, and the Son in verse 27); Augustine, *Questions on the Gospels* II.1, on
  Zechariah's silence, said of Zechariah and not of the doxology; Peter
  Chrysologus, Sermon 142 on why Zechariah alone was punished and on her
  believing the word, Sermons 141 and 143 on not sifting the conception; Bede's
  homily on the Annunciation, on the prophet who left the manner for the angel
  to say and on his hearers' prayer with the Mother of God. The homily is cited
  as the homily on the Annunciation, and the References give it as the first of
  Book I in Migne's numbering, PL 94 (STU-019). Chrysologus on the fleece is not
  given, so the third interpretation does not lean on him (STU-020). No sentence
  about the last homily on Romans appears (STU-018).
- **Removed to keep twelve pages.** Irenaeus on Adam and the virgin ground
  (III.21.10), Ambrose II.17, Aquinas's justice and 1 Corinthians 1:30, Bede's
  reign of Christ, a repeated Chrysostom sentence and some Latin. In the
  four-senses table, the moral cell for *The Mystery Spoken to Mary* names
  Chrysostom, Chrysologus and Bede, and the anagogical cell for *The House God
  Builds for David* names Bernard and Augustine.
- **Apparatus.** The References add Athanasius (PG 27), Peter Chrysologus
  (PL 52) and Augustine's *Quaestiones evangeliorum* (PL 35), merge Bede's two
  works into one entry, and cite PL in full once. The scope note names the
  Saturday evening Mass, and its account of the authors' connections adds
  Athanasius.

### Extent and checks

- Substantive words, counted on the author proof's text with running heads:
  page 1, about 610; Themes and Movement, about 1,570; commentary with its
  table, about 4,940; about 7,120 in all, with about 960 more in the scope note
  and References.
- New quotations were matched against the tracked sources: Chrysologus,
  Sermons 141–143, in the PL 52 OCR; Bede's homily in the PL 94 OCR; Augustine,
  *Quaestiones evangeliorum* II.1, in the tracked transcription; Athanasius in
  the registered PG 27 artifact, fetched again outside the repository with a
  matching hash. All of it is uncorrected Migne OCR, not a critical edition.
- `tools/tpt document-types refresh --check`; `scripts/_proper_study.py check`
  in source mode, content phase, synthesis edition (date 2026-12-20) with every
  presentation, format, authority and orientation-v4 contract; every
  `check-content-preflight` check of the synthesis edition and
  `provenance-matches-run`; `check-generation-metadata`;
  `check-proper-components` for the synthesis edition and against the proof's
  auxiliary file, with the leaf in the synthesis selection: pass.
- Author proof, built with `tools/print-document` into scratch with an
  uncommitted revision stamp (not a print review): 12 pages, no overfull or
  underfull boxes and no undefined references; inventory and overview on
  page 1, dates on 2, themes on 3–4, commentary from 5, the four-senses table
  on page 11, and the colophon on page 12.

## Derive-homily, revision run `03c1de71eac2736a`, iteration 0 (8 December 2026)

Revised by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), from the published homily and the two
studies as this run revised them and their reviews accepted them. No prior,
carried or advisory finding was forwarded in the packet; the research handoff's
homily advisories HOM-010 and HOM-011 were taken up as leads. Only
`sections/homily/10-homily.tex`, `sections/homily/90-note.tex`, one
contribution line in `generation-metadata.tex` and this section were changed;
`homily.tex` is current after `tools/tpt document-types refresh`. No study or
concise section, research evidence record, `publication.toml` or component
manifest was changed.

- **Argument.** Unchanged from the first run: the first interpretation, *The
  House God Builds for David*, with Ambrose on Mary's question and on her answer
  (*In Lucam* II.14–16) from the second, *The Mystery Spoken to Mary*. David
  offers to build the Lord a house and the Lord promises to make David one, for
  ever; the psalm's unsung lament and Augustine's *distulisti* face the fall of
  David's line; Gabriel gives Nathan's promise to the Son of the Most High
  (Bede); the Lord builds the house himself by the Spirit in a virgin of
  David's family (Ambrose; Bede on 1:27; Is 7:13–14 with Jerome and Prov 9:1);
  the second house is made of people, firm by mercy (Augustine), in which Christ
  reigns against the vices by grace (Bernard 4.2).
- **What changes for the listener, and the textual detail that changes it.**
  "Shalt thou build me a house to dwell in?" (2 Sam 7:5) against "the Lord will
  make thee a house" (7:11), with Mary's "How shall this be done, because I know
  not man?" answered by the Spirit (Lk 1:34–35): no man builds this house. So
  Advent's preparation is consent to the house the Lord builds, and the fight
  against vice is Bernard's "as far as I am helped" (*renitor quantum juvor*),
  done by one who already belongs to Christ.
- **HOM-010 (handoff lead).** Bernard's reason is now given in his order: a
  house of Jacob that passes away cannot be reigned over for ever, so he looks
  for the house of Jacob in those who share Jacob's faith, and by the meaning
  of Jacob's name, the one who supplants, he finds it in whoever trips up the
  devil in his heart and wrestles with his vices (4.2, *juxta interpretationem
  nominis Jacob, supplantet diabolum de corde suo, luctetur cum vitiis*). The
  note gives Gen 27:36 for the meaning of the name.
- **HOM-011 (handoff lead).** The note now credits "Ambrose on Mary's question
  and on her answer" to the second interpretation.
- **Grace and the fight.** The first run's speech set Augustine's promise made
  firm by mercy, not merit (*En. in Ps.* 88 s. I.5), beside Bernard's
  "whoever fights the vices … is the house of Jacob" without relating them. The
  speech now names the two side by side and says that the fight is not the
  price of the house, from Bernard's own words in 4.2: he calls on the Lord
  Jesus *quia ipsius me juris agnosco*, he resists *quantum valeo* and pushes
  back *quantum juvor*, and he prays *Veni ergo, Domine, disperge illos in
  virtute tua*. The conclusion that the fight is the Lord's work done by his
  grace is the homily's own, and the note says so.
- **Other repairs on a fresh reading.** (1) Augustine's *in hoc tamen verbo
  reficit nos* (s. II.7) is now said of the psalm comforting us, not of
  Augustine taking comfort. (2) Jerome's sign is introduced from Isaiah, given
  to David's house (Is 7:13–14), not as "the verse given for Communion today",
  and the Prayer over the Offerings and the Prayer after Communion are spoken
  as the assembly's prayer, not as what the Church's book does. (3) The
  Collect's *Angelo nuntiante* is now described, which joins it to the Gospel.
  (4) Bernard's use of John 19:15 is given once, as the chief priests' words
  turned round, and the house of Jacob that cannot be reigned over for ever is
  given by his first reason, its passing away. (5) The sentence on grave sin
  now says not to come to Communion until one has confessed. (6) Bernard 4.8
  (David among those who beg Mary's answer) and the one-sentence paragraph on
  Advent's waiting were cut for length; the note and References no longer
  cite 4.8. (7) Mary's descent from David is again stated in the speech
  without naming Bede, whose locus stays in the note.
- **Not inherited.** The homily does not use Preface II (STU-013, STU-017),
  the Romans doxology (STU-018), Bede's homily (STU-019), Chrysologus (STU-020),
  or the concise study's sentences on Ambrose's silence and Augustine on
  Zechariah (SYN-009). It quotes no English for Psalm 88:39 (SYN-008), names
  no section by number, and has no `\ref`.
- **Upstream observation.** The expansive study's Preface note
  (`sections/05-appointed-texts.tex`, the last sentence of the Preface
  subsection) still ends "watchful in prayer and exultant in his praise",
  the approved-English clause of STU-017, which stands as an advisory; the
  concise study has been repaired. Nothing in the homily depends on it.
- **The response beside recent ones in the series.** The First Sunday asks for
  confession, naming "the place where you have been asleep"; the Second asks
  for a word of comfort to someone who grieves over his sins; the Third asks for
  a morning thanksgiving for baptism. This one asks the listener to find the
  rival that claims a seat in him and to ask the Lord, as Bernard did, to
  scatter it and reign; confession is named only for grave sin, before
  Communion. All four end at the altar, each on its own Mass's prayers.
- **Sources read again.** Bernard, *Super Missus est* 4.2 and 4.8 (tracked PL
  183 passage records); Augustine, *En. in Ps.* 88 s. I.5 and s. II.6–7 (tracked
  Latin passage records) and *City of God* XVII.8 (Wilson's English, tracked
  record); Ambrose, *In Lucam* II.14–16 and Jerome, *In Isaiam* III on 7:14
  (tracked passage records); Bede, *In Lucam* I on 1:27 and 1:32, in the
  registered Wikisource text fetched again outside the repository (SHA-256
  matched the registered `116db0ca…`); Bede's homily I.1 in the tracked PL 94
  OCR, read for consistency and not used; the shared owner's descriptions of
  the Collect, Prayer over the Offerings and Prayer after Communion. Every
  Douay–Rheims quotation was compared mechanically with the tracked Challoner
  text (2 Kgs 7:5, 14, 16; Ps 88:5; Lk 1:27, 32–35, 38; Is 7:14; Prov 9:1;
  1 Cor 3:17; Jn 19:15), and the told verses (Is 7:13, 3 Kgs 11:4 and 12:16–20, 4 Kgs 25:7,
  Ps 88:40, 45, Gen 27:36, Rom 6:9) were read there.
- **Length.** 1,441 spoken words: an estimated 11.1 to 12.0 minutes at 130 to
  120 words a minute; 94 sentences, averaging 15 words, the longest the
  44-word Gospel quotation. The text was read through silently for sense and
  for one hearing. It was not spoken aloud or timed. This revision has not
  been reviewed.
- **Checks.** Every check of the homily preflight in source mode:
  `tools/tpt document-types refresh --check`; `scripts/_proper_study.py check`,
  content phase, homily edition (date 2026-12-20) with every presentation,
  format, authority and orientation-v4 contract; every `check-content-preflight`
  check of the homily edition, including `section-references` and
  `provenance-matches-run`; `document-schema check --phase content
  --run-gates` (no errors, three outputs); `check-generation-metadata`;
  `check-proper-components`: pass. Author proof built with
  `tools/print-document` into scratch (not a print review): 4 pages, the speech
  in two columns, no overfull boxes or undefined references.

## Build-artifacts, revision run `03c1de71eac2736a`, iteration 0 (8 December 2026)

Validated by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), in source mode, after the reviews of this
run accepted the revised research, study, concise study and homily. No prior,
carried or advisory finding was forwarded. No prose, evidence record, manifest,
entrypoint or generation record was changed; only this section was added.

- **Schema and owning gates.** `document-schema check --phase content
  --run-gates`: one document, three outputs, no errors. The
  generation-metadata, proper-components and content-preflight gates pass.
- **Source outputs.** The artifact-gates source-output check (artifacts phase,
  source mode, date 2026-12-20, every presentation, format, authority and
  orientation-v4 contract) passes. So do the content and artifacts phases of
  each edition (research, synthesis, homily) in source mode with source
  dispositions required. `tools/tpt document-types refresh --check` reports the
  leaf current. No section file contains `\ref` or `\pageref`.
- **Review closure.** The research (contract proper-study-v5), study, synthesis
  and homily seals, computed again in source mode, equal those of the accepted
  reviews of this run (research-review 1, study-review 0, synthesis-review 0,
  homily-review 0).
- **Source identities** (`document-schema identities`, SHA-256):
  - content `45d71f63bf6cff70710cdd4fa7466e27540beea2af7174fb87ff59107903fa9d`
    (34 inputs)
  - evidence `2d060c3da233d1cbb74f4b624ccf4f610d313ac8c834c5ee73670e471b2a0626`
    (1,948 inputs)
  - render `2e56c0f795c08fe7f3f35460716422b9fdbe23475aa6d2cafb03611967fb888a`
  - study output `48866768ad91f17ef18abda68af5f9b09dafd44b7d5a8cf9f1ebe037233a16a1`
  - synthesis output `47facce6ec20611d2a16427a1db805222fd7de2a8f752e413d369111b67cba5f`
  - homily output `a469f2410def453429d47819f74b6a909fc01a1e75afcb246d22148418322291`
- **Repository source checks** (provider claude). `check-metadata`,
  `check-web-editions` and `check-proper-components` pass.
  In `check-sources` (run with `make -k`) every target passes except
  `check-publication-inventories`: the Claude publication inventory still holds
  the hashes of this leaf as published before this revision, and 27 of its
  files have changed. Installation refreshes it. The source-family migration
  check, run on its own, reports the ledger's pinned catalog snapshot stale
  after this run's new source records; that is settled when the run is
  reconciled.
- **Print.** No export was requested. No PDF was built or inspected.

## Install-publication, revision run `03c1de71eac2736a`, iteration 0 (8 December 2026)

Recorded by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high). No prior, carried or advisory finding was
forwarded. No prose, evidence record, component manifest, entrypoint or
generation record was changed.

**Completed reviews.** The run's recorded results. The SHA-256 is that of the
accepting result. All 23 recorded result files still have their recorded
hashes, and the five review seals (research with contract proper-study-v5,
study, synthesis, homily and web), recomputed in source mode with the
pipeline's own commands before this stage's edits, equal the inputs the
accepting reviews sealed.

| Review | Iterations and dispositions | Accepting result SHA-256 |
| --- | --- | --- |
| Research review | 0 changes required (1 blocking, 1 advisory, 5 observations); 1 pass, 2 advisories, 1 observation | `298694a825d00945529c7ba4e75e0072978b9d127decce88dcedf7d6902e9cd7` |
| Study review | 0 pass, 4 advisories, 1 observation | `40ff1f5bd0fb4e2a83ed0e6c9b9d09a91e2752cb128270ce2c8644531242498b` |
| Synthesis review | 0 pass, 1 advisory, 5 observations | `f56fd9c8bd69b825090484f093d78cf2863e0e4bacdee365630e49b1b7ac5572` |
| Homily review | 0 pass, 1 advisory | `56614dc9920709bec6704a3608f63f09c22d06951ba86a17d337e166ecadf9c5` |
| Artifact gates | 0 pass | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| Web review | 0 pass, no findings | `1258550bfc354de0d3610482293e0225cbb026f71cbad570e06a18223872cf16` |

**Web edition.** A fresh conversion of the study is byte-identical to the
reviewed one (SHA-256
`4079d0cede2aa9a340722036dc493e0a7b803206421f02dd1693d1444a39e6b5`, as in
`research/web-artifact.json`), and each edition's derived revision stamp is
still 2026-12-08T22:40:35Z from committed sources, with no uncommitted input.
`web-edition.toml` now records web review 0 of this run as the study reader's
inspection, replacing the record of the earlier run's review, whose conversion
the revision superseded. No review of the synthesis and homily conversions ran,
so those readers are converter-verified only.

**Release records and catalog.** The three release records (study,
`-synthesis`, `-homily`) from the first installation are correct for the
revision, each `alpha` under `perpetual-public-repository-2026`, and were left
unchanged; the release tooling creates records and refuses to overwrite one.
In `library/novus-ordo-liturgy.md` the Claude cell of the Fourth Sunday of
Advent row already links the three Year B readers and the page already carries
the one `claude:` marker for the leaf, so the catalog was not changed. No PDF
was built or linked.

**Checks run before the shared records were refreshed.** `tools/tpt
web-edition check --leaf`: three readers convert with every fidelity audit.
`scripts/_proper_study.py check`, publication phase, with the options of the
publication gate (orientation-v4 included): passed. `make check-web-editions`:
passed.

**Shared records.** The Claude publication inventory, its classification
review, the browser-product descriptor and the release bindings are refreshed
after this entry is written, because some of them bind this file. The stage's
result reports their outcomes.

**Standing findings.** The advisories of the passing reviews of this run
(RES-017, RES-018, STU-017 to STU-020, SYN-009, HOM-001) and their
observations are in `evaluations/blocking-findings-v1.toml`.

**Print.** No export was requested. No PDF was built or inspected.

## Author-study, revision run `de812c4c88951050`, iteration 0 (9 December 2026)

Revised 9 December 2026 in `proper-study` v21, run `de812c4c88951050`, seeded at
commit `d631329666eda8a665bb50e7212a59ff03623c11`, by `claude-opus-5-5` in a
fresh Claude Code harness subagent (dispatched reasoning effort high). The run
carries the maintainer's request of 9 December 2026 to fix the advisories the
first revision left standing. No prior, carried or advisory finding was
forwarded in the packet; the study-owned items below come from the run's
research handoff and from the research-review advisory RES-019. Each repair
stays in the sentence or record it concerns. No research evidence record was
changed by this stage.

### What changed

- **STU-017.** Preface II is described from its Latin, read again for this
  stage in the 2002 Missal at p. 312 (registered artifact, SHA-256
  `0b458944…`, matched before reading). The appointed-text note says that
  Christ grants his people to go out with joy to meet the mystery of his birth
  (*tribuit nos praevenire gaudentes*), and that he is to find them keeping
  vigil in prayer and rejoicing as they praise him, with the Latin *in oratione
  pervigiles et in suis … laudibus exsultantes*. The map row in the opening
  says the same. *Ineffabili dilectione* is "with ineffable love" in the map
  row, the appointed-text note, the first interpretation and the third, in
  place of the phrase the research record withdrew. The concise study's themes
  page, which STU-017's observation names, belongs to the synthesis stage and
  was not edited here.
- **RES-019 (study side).** The Prayer after Communion is described from its
  Latin (read again at p. 97), not by an English rendering of its opening
  clause. The map row and the appointed-text note say that the prayer calls
  what the people have received a pledge, *pignus*, of eternal redemption, and
  asks that the nearer the day of the saving feast comes, the more devoutly
  they may make their way toward keeping the mystery of the Son's birth
  worthily (*quanto magis … tanto devotius*). The second interpretation's
  sentence on the Missal's word *mysterium* uses the same description and drops
  "watchful in prayer". "Press on" is gone from the study. The concise
  inventory, which prints the old opening in quotation marks, belongs to the
  synthesis stage. The approved English was not read; these descriptions were
  made from the Latin and were not compared with it.
- **STU-018.** The second interpretation now says that Chrysostom explains the
  doxology in the twenty-seventh of his homilies on Romans, where he reads it
  after 14:23, in place of "the last of his homilies". The citation is
  unchanged.
- **STU-019.** The first in-text citation of Bede's homily on this Gospel (first
  interpretation) reads "*Homilies on the Gospels* I.1, in Migne's numbering".
  The References give PL 94, cols. 9 ff., and say that the critical edition
  (*Corpus Christianorum, Series Latina* 122) numbers the homilies
  differently. The critical edition's own number for the homily is not given,
  because research reports it only from secondary pages that were not
  identified or checked (`scope.md` section 10).
- **STU-020.** In `proper-components.toml`, Peter Chrysologus stays among the
  third lane's `authors` and is removed from its `carrying_authors`, and the
  lane comment says so. This agrees with `interpretations.md`, which treats him
  as an analogue for the third reading, and with the study, which sets Sermon
  143 beside Bernard 2.7 and says that neither quotes Isaiah 45:8.
- **RES-017.** Checked, not changed: the study credits Bernard 2.11 only with
  *Gabriel tandem exhibuit ipsam* ("showed the Virgin herself"), credits
  Mary's having read Isaiah 7:14 to Ambrose and Bede, and gives Rupert's
  *in terra cordis nostri* as the earth of our heart in the clause on the
  clouds.
- **Provenance.** `generation-metadata.tex` now states run `de812c4c88951050`
  of `proper-study` v21 and its seed commit, and a contribution for this stage
  is added.
- **Not acted on.** SYN-009 (concise commentary) and HOM-001 (homily) belong to
  the concise study and the homily, which this stage does not edit; they are
  rederived later in the run. RES-020 concerns research records only.

### Extent

About 11,700 words of exposition (opening, setting, interpretations,
comparison), about 8,770 of them in the three interpretations, by the method of
the previous entry; the repairs added some 30 words. No print compile was made
at this iteration.

### Source limits

Read again for this stage: the 2002 *Missale Romanum*, pp. 97 (*Sumpto
pignore*) and 312 (Preface II), in the text layer of the registered artifact,
fetched from its recorded location and matched to its SHA-256 and length; the
fetched copy was kept outside the repository. Chrysostom's Homily 27 and Bede's
homily were not read again for this stage: the placement after 14:23 is the
appointed-text note's, and the PL column and the numbering statement come from
the registered edition record of Bede's homilies and `scope.md` section 10. The
limits of the earlier author-study entries stand.

### Checks

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition research
  --require-presentation --require-format --require-authority
  --require-orientation --require-orientation-v4 --mode source`: pass.
- Every `check-content-preflight` check of the study-preflight gate, including
  `restricted-not-reproduced`, `house-voice`, `section-references` and
  `provenance-matches-run`: pass.
- Web probe (`tools/tpt web-edition`, run artifacts `author-study-0000/web-probe`):
  converted, with the twelve `proper-<key>` anchors.
- No print proof was requested or made.

## Derive-synthesis, revision run `de812c4c88951050`, iteration 0 (9 December 2026)

Revised by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), from the expansive study as the
author-study stage of this run revised it and its review accepted it. No prior,
carried or advisory finding was forwarded in the packet; the items below come
from the run's research handoff (SYN-009 and the concise side of STU-017) and
from the author-study stage's note on the Prayer after Communion. No study
section, research record, shared formulary record, `publication.toml` or
component manifest was changed; `synthesis.tex` and the generated page 2 are
current after `tools/tpt document-types refresh`.

### What changed

- **Preface II.** The inventory row and the themes pages now follow the study's
  description from the Latin: the Virgin Mother awaited him "with ineffable
  love" (*ineffabili dilectione*; the previous entry's *ineffabili amore*
  misnames the Latin word), and Christ grants his people to go out with joy to
  meet the mystery of his birth and is to find them "keeping vigil in prayer and
  rejoicing as they praise him". "Inexpressible" and "keeping watch in prayer"
  are gone. The commentary's sentence on the Missal's word *mysterium* says
  "going out with joy to meet". No approved English was read or quoted.
- **Prayer after Communion.** The inventory no longer prints an English opening
  in quotation marks beside *Sumpto pignore*; its row says that the people call
  what they have received a pledge of eternal redemption and ask to keep the
  feast of the Son's birth more devoutly as it nears. The themes pages follow
  the study: the prayer calls what the people have received a pledge of eternal
  redemption and asks that, the nearer the feast comes, the more devoutly they
  may make their way toward keeping the mystery of the Son's birth worthily.
  "Press on" and "celebrate" are gone; the commentary says the prayer "asks to
  keep it worthily".
- **SYN-009.** Both limits are restored in the commentary. Ambrose's silence on
  Mary's resolve is bounded to "the passage read here", as in the study's
  comparison. Augustine's words on Zechariah "show one way in which" a mystery
  written in the prophets could still be kept silent, "it was not understood
  until it was fulfilled", as in the second interpretation.
- **Scope note.** Its account of the links the authors themselves make now
  adds Augustine's, who sets the psalm's clause on the children who forsake the
  law beside Nathan's words on the son's sins (*City of God* XVII.9), and
  Bernard's, who brings Isaiah's prophecy of the Virgin to the Annunciation
  (*Super Missus est* 2.11). Both are already reported in the commentary, and
  without them the closing sentence credited them to the study. The study's own
  relations paragraph has the same gap (study-review advisory STU-021) and was
  not edited here.
- **Not changed.** RES-017 was checked in the concise prose: Bernard 2.11 is
  credited only with Gabriel showing the Virgin herself, Mary's having read
  Isaiah 7:14 is credited to Ambrose and Bede, and Rupert is credited with the
  Virgin's opening by receiving the Word. Bede's homily keeps its title and its
  References entry in Migne's numbering, PL 94, col. 9 onward (STU-019).
  Chrysostom's homily is cited as *Homilies on Romans* 27 with no "last of"
  (STU-018). The map row and the themes sentence on the Prayer over the
  Offerings, accepted in earlier reviews, were not compared with the approved
  English.

### Extent and checks

- Substantive words, counted on the sources without markup: page 1, about 590;
  Themes and Movement, about 1,590; commentary with its table, about 4,950;
  about 7,130 in all, with about 970 more in the scope note and References. The
  revision added about 50 words.
- `tools/tpt document-types refresh --check`; `scripts/_proper_study.py check`
  in source mode, content phase, synthesis edition (date 2026-12-20) with every
  presentation, format, authority and orientation-v4 contract; every
  `check-content-preflight` check of the synthesis preflight gate, including
  `restricted-not-reproduced`, `house-voice`, `section-references` and
  `provenance-matches-run`; `check-generation-metadata`;
  `check-proper-components` for the synthesis edition and against the proof's
  auxiliary file: pass.
- Author proof, built with `tools/print-document` outside the repository with an
  uncommitted revision stamp (not a print review): 12 pages, no overfull or
  underfull boxes and no undefined references; inventory and all four overview
  rows on page 1, dates on 2, themes on 3–4, commentary from 5, and the
  colophon on page 12. A first proof with a longer Prayer after Communion row
  pushed the anagogical row to page 2; the row was shortened to two lines.

## Derive-homily, revision run `de812c4c88951050`, iteration 0 (9 December 2026)

Revised by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), from the published homily and the two
studies as this run revised them and their reviews accepted them. No prior,
carried or advisory finding was forwarded in the packet; the homily-review
advisory HOM-001 came from the run's research handoff. Only
`sections/homily/10-homily.tex`, `sections/homily/90-note.tex`, one
contribution line in `generation-metadata.tex` and this section were changed;
`homily.tex` is current after `tools/tpt document-types refresh`. No study or
concise section, research record, `publication.toml` or component manifest was
changed.

- **Argument.** Unchanged: the first interpretation, *The House God Builds for
  David*, with Ambrose on Mary's question and on her answer (*In Lucam*
  II.14–16) from the second, *The Mystery Spoken to Mary*.
- **What changes for the listener, and the textual detail that changes it.**
  Unchanged: "Shalt thou build me a house to dwell in?" (2 Sam 7:5) against
  "the Lord will make thee a house" (7:11), with Mary's "How shall this be
  done, because I know not man?" answered by the Spirit (Lk 1:34–35): no man
  builds this house, and the fight against vice is Bernard's "as far as I am
  helped" (*renitor quantum juvor*), done by one who already belongs to Christ.
- **HOM-001 (handoff lead).** The speech again names the feast now near. After
  the pledge of the Prayer after Communion it says: "We will also ask to keep
  the feast of Christ's birth, five days away, more devoutly the nearer it
  comes." That describes the prayer's *quanto magis dies salutiferae
  festivitatis accedit, tanto devotius proficiamus ad Filii tui digne
  nativitatis mysterium celebrandum* from the Latin, in the words the study
  and the concise study use for it; no approved English was read or quoted.
  The sentence stands before "David received a promise and died before he saw
  it kept", so the feast near at hand is heard beside the promise David did not
  live to see kept. The note gives the Latin and the date. The 22 words it adds
  were taken out elsewhere, so the length is unchanged: Nathan's return is told
  in one sentence ("but that night the Lord sends Nathan back with a
  question"), Solomon's heart is turned "to other gods", the psalm's accusation
  is one sentence, and two connecting words are cut. No quotation, attribution
  or citation moved.
- **SYN-001 and the Preface.** The homily does not use *Super Missus est* 2.11
  or the prophets' one spirit, so the synthesis-review advisory does not reach
  it. It does not use Preface II, and describes the Collect, the Prayer over the
  Offerings and the Prayer after Communion from their Latin, as before.
- **Not inherited.** The homily does not use the Romans doxology (STU-018),
  Bede's homily (STU-019), Chrysologus (STU-020), the concise sentences of
  SYN-009, or the relations paragraph of STU-021. It names no section by number
  and has no `\ref`.
- **Sources read again.** The shared owner's description of the Prayer after
  Communion, the study's appointed-text note on it and the concise inventory
  row. The edited retellings were read against the tracked Challoner text
  (2 Kgs 7:4–5; 3 Kgs 11:4; Ps 88:40, 45). The quotations and attributions are
  those the previous homily review checked; none was changed.
- **Length.** 1,441 spoken words, as before: an estimated 11.1 to 12.0 minutes
  at 130 to 120 words a minute; 93 sentences, averaging 15.5 words, the longest
  the 44-word Gospel quotation. The text was read through silently for sense
  and for one hearing. It was not spoken aloud or timed. This revision has not
  been reviewed.
- **Checks.** Every check of the homily preflight in source mode:
  `tools/tpt document-types refresh --check`; `scripts/_proper_study.py check`,
  content phase, homily edition (date 2026-12-20) with every presentation,
  format, authority and orientation-v4 contract; every `check-content-preflight`
  check of the homily edition, including `restricted-not-reproduced`,
  `house-voice`, `section-references` and `provenance-matches-run`;
  `check-generation-metadata`; `check-proper-components` for the homily
  edition: pass. No print proof was built.

## Build-artifacts, revision run `de812c4c88951050`, iteration 0 (9 December 2026)

Validated by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), in source mode, after the reviews of this
run accepted the revised research, study, concise study and homily. No prior,
carried or advisory finding was forwarded. No prose, evidence record, manifest,
entrypoint or generation record was changed; only this section was added.

- **Schema and owning gates.** `document-schema check --phase content
  --run-gates`: one document, three outputs (the bare study, `-synthesis` and
  `-homily`), no errors. The generation-metadata, proper-components and
  content-preflight gates pass.
- **Source outputs.** The artifact-gates source-output check (artifacts phase,
  source mode, date 2026-12-20, every presentation, format, authority and
  orientation-v4 contract) passes. So do the research phase with source
  dispositions required, and the content phase of each edition (research,
  synthesis, homily) in source mode with every contract and source
  dispositions required. `tools/tpt document-types refresh --check` reports
  the leaf current. No section file contains `\ref` or `\pageref`.
- **Review closure.** The research (contract proper-study-v5), study, synthesis
  and homily seals, computed again in source mode, equal those of the accepted
  reviews of this run (research-review 0, study-review 0, synthesis-review 0,
  homily-review 0). None of them covers this file.
- **Source identities** (`document-schema identities`, SHA-256):
  - content `757221cf31da4a66d7f30afb0ab25d21848bcf08c308b8733e22db990141f60b`
    (34 inputs)
  - evidence `fd80e2565d3513d3e460187bd456bf40b3c4576b51b15d630e9133d331c32670`
    (1,961 inputs)
  - render `b4e37c50891a9702f28fa0afb2005ccb48655fd13302ee568df74e45e15c9f39`
  - study output `e49efbfe6ca4a9a3c5735d5c742271311e852f43752568f7c5eaa456e5aace29`
  - synthesis output `4b83a39a1cd5a618c2aeddff7b2d22f34939852d6984dc295b800a4c73ea2e5e`
  - homily output `3c71d02ce4d169f4bfcfe07d4d8d7323a4bbf432d1136f1be9df671476595d9b`
- **Repository source checks** (provider claude). `check-metadata`,
  `check-web-editions` and `check-proper-components` pass. In
  `check-sources` (run with `make -k`) three targets fail, none of them on a
  file this run changed. `check-publication-inventories`: the Claude
  publication inventory still holds the hashes of this leaf and its shared
  formulary owner as published before this revision; installation refreshes
  them. `check-commentary-corpus` reports the mass-commentary corpus stale, and
  `check-catena-accounting` reports seven Alphonsus Liguori passages (*The
  Incarnation, Birth and Infancy of Jesus Christ*) with neither a fragment edge
  nor an applicability disposition. This run changed no shared source record,
  so both need an owner outside it.
- **Print.** No export was requested. No PDF was built or inspected.

## Author-study, revision run `de812c4c88951050`, iteration 1 (9 December 2026)

Revised by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), answering web review 0 of this run. One
blocking finding (WEB-001) and two advisories (WEB-002, WEB-003) were
forwarded. Each repair stays in the sentence it concerns. No research record,
manifest, entrypoint or shared source record was changed; the concise study
and the homily were not edited.

### What changed

- **WEB-001.** The appointed-text note on the second reading no longer says
  that Chrysostom read the doxology as Paul's close to the letter. It now says
  that Chrysostom takes it as Paul's own prayer for the weak, the believers
  still anxious about the Law, closing an exhortation before Paul turns to the
  strong, and that Aquinas reads it as Paul's thanksgiving at the end of the
  letter. Checked against the bound passage of Homily 27 (lines 48202–48286:
  "It is always a custom with Paul to conclude his exhortation with prayers and
  doxologies"; "he again clings to those weak brethren"; "he again goes from
  prayer to exhortation, directing his discourse against the stronger") and
  against Aquinas as `interpretations.md` reports him (*Super Rom.* 16, l. 2,
  *finit epistolam cum gratiarum actione*). No other sentence of the study, the
  concise study or the homily credits Chrysostom with reading the doxology as
  the close of the letter: the concise study and the homily were searched for
  it. Where the concise study says that the doxology closes the letter
  (overview and themes), it describes the reading's place in the Latin Bible
  and the Lectionary, not Chrysostom's view.
- **WEB-002.** The first body citation of Augustine on Psalm 88 (first
  interpretation) reads *Enarrationes in Psalmos* 88, sermon I.3; the later
  ones read *Enarrationes* 88 and spell out "sermon", and the bare "s." in the
  short citations that follow is spelled out as well.
- **WEB-003.** Augustine's Latin in the second interpretation keeps
  *inquit*, as the bound Migne text has it (*Enarrationes* 88, sermon I.2):
  *Obsequantur membra, inquit, mea Domino meo: loquor, sed tua loquor*; the
  English gives "he says" in the same place.
- **Provenance.** A contribution for this iteration is added to
  `generation-metadata.tex`.

### Extent

The repairs added about 20 words; the extent of the previous entry otherwise
stands. No print proof was requested or made.

### Source limits

Read again for this stage: Chrysostom's Homily 27 passage and the Migne text
of Augustine's first sermon on Psalm 88, section 2, both in their tracked
passage records. Aquinas on Romans 16 was not read again; his reading is
taken from `interpretations.md` and `scope.md`.

### Checks

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition research
  --require-presentation --require-format --require-authority
  --require-orientation --require-orientation-v4 --mode source`: pass.
- Every `check-content-preflight` check of the study-preflight gate, including
  `restricted-not-reproduced`, `house-voice`, `section-references` and
  `provenance-matches-run`: pass.
- Web probe (`tools/tpt web-edition`, run artifacts `author-study-0001/web-probe`):
  converted, with the twelve `proper-<key>` anchors.

## Derive-synthesis, revision run `de812c4c88951050`, iteration 1 (9 December 2026)

Revised by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), from the expansive study as author-study
iteration 1 repaired it for web review 0 and study review 1 accepted it. No
prior, carried or advisory finding was forwarded in the packet; the run's
driver asked for the web-review repairs to be carried over where the concise
study shares them, and allowed the synthesis-review advisory SYN-001 to be
cleared locally. No study section, research record, shared source record,
`publication.toml` or component manifest was changed; `synthesis.tex` and the
generated page 2 are current after `tools/tpt document-types refresh`.

### What changed

- **WEB-001 (confirmed, no change).** The concise study makes no claim about
  where Chrysostom reads the doxology as falling in the letter. Its commentary
  says only that he reads the doxology as Paul's and hears him speaking to
  believers in Rome still anxious about the Law. Where the overview and the
  themes pages say that the doxology closes the letter, they give its place
  in the Latin Bibles and the Lectionary in the work's own voice. The scope
  note and References cite *Homilies on Romans* 27 alone.
- **WEB-002 (no change needed).** The concise study cites Augustine on
  Psalm 88 by its English title, *Expositions of the Psalms*, with the psalm
  and the sermon spelled out ("Psalm 88, second sermon, 6–7"), and its
  References give the Latin title beside it. It has no "En. in Ps." and no bare
  "s.", so the study's new citation form has nothing to replace here.
- **WEB-003 (not shared).** The concise study does not quote *Obsequantur
  membra, inquit, mea Domino meo*. The Augustine quotations it does share
  with the study (sermon II.6 and II.7, *sed cecidit Salomon* and *Christum
  tuum non abstulisti, sed distulisti*; sermon I.5, *Sedet ergo in nobis* and
  *In aeternum Christus regnabit in sanctis suis*; sermon I.6, *Excipiat
  Ecclesia rorem coelorum*) are unchanged in the study.
- **SYN-001.** In the commentary on what the prophets wrote, Bernard's sentence
  now makes the prophets the ones who foresaw and foretold: "There was one
  spirit of the prophets, *unus nimirum fuit spiritus prophetarum*, and
  different men, in different ways, foresaw and foretold the same thing by no
  different spirit (*Super Missus est* 2.11)". Checked against the bound
  passage record for 2.11 (PL 183): *eamdem rem diversi, non diverso spiritu et
  praeviderunt et praedixerunt*. The expansive study's sentence in the second
  interpretation still attaches "who foresaw and foretold" to the spirit
  (study-review advisory STU-023) and was not edited here; the two now differ
  in this clause until the study is next revised.
- **Provenance.** A contribution for this iteration is added to
  `generation-metadata.tex`.

### Extent and checks

- The revision added about 8 words; the extent of the previous entry
  otherwise stands (about 7,140 substantive words from page 1 to the end of the
  commentary, and about 970 in the scope note and References). No print proof
  was requested or made; the changed sentence gains one line in the
  commentary, which begins on page 5.

## Derive-homily, revision run `de812c4c88951050`, iteration 1 (9 December 2026)

Revised by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), after the expansive study's web-review
repairs (author-study iteration 1, accepted by study review 1) and the concise
study's SYN-001 repair (derive-synthesis iteration 1, accepted by synthesis
review 1). No prior, carried or advisory finding was forwarded in the packet;
the run's driver asked for any shared change to be carried over and allowed
the homily-review advisories HOM-002 and HOM-003 to be cleared where local.
The argument, quotations, attributions and response are unchanged. No study
or concise section, research or source record, `publication.toml` or
component manifest was changed; `homily.tex` is current after
`tools/tpt document-types refresh`.

### What changed

- **Upstream repairs (not shared, no change).** The homily does not use the
  Romans doxology, so WEB-001's correction of Chrysostom does not reach it. It
  cites Augustine on Psalm 88 as *Expositions of the Psalms*, with the psalm
  and the sermon spelled out, and its References give *Enarrationes in
  Psalmos* beside it, so WEB-002's citation form has nothing to replace. It
  does not quote *Obsequantur membra, inquit* (WEB-003), or Bernard's
  *Super Missus est* 2.11 on the one spirit of the prophets (SYN-001).
- **HOM-002.** The passage on the Church built of people now opens "The Lord
  builds one more house." in place of "There is a second house.", so it no
  longer collides with the speech's earlier count of the two meanings of
  "house", both fulfilled in Mary's son. The note's item for that passage is
  headed "The house of people".
- **HOM-003.** The note's "For ever" item now gives the psalm's verse 39 with
  verses 40 and 45 among those not sung. It says that at verse 39 the Latin
  Augustine read has *distulisti Christum tuum*, you have put off your
  anointed, where the Douay–Rheims has "thou hast been angry with my
  anointed". Checked against the Migne passage record for the second sermon,
  section 7 (*«Distulisti Christum tuum.» ... Christum tuum non abstulisti,
  sed «distulisti.»*), and the tracked Challoner text of Psalm 88:39 ("But
  thou hast rejected and despised: thou hast been angry with my anointed").
  The Clementine Vulgate has *distulisti christum tuum* at the same verse.
- **Names of the books.** The note now names each book of Scripture in full
  at its first citation (2 Samuel, 1 and 2 Kings, Psalm, Luke, Romans,
  Isaiah, Proverbs, 1 Corinthians, John, Genesis). Its paragraph on the texts
  quoted says that the Douay–Rheims follows the Latin Bible's names and psalm
  numbers (Second Samuel is Second Kings, First and Second Kings are Third and
  Fourth Kings, the psalm of this Mass is Psalm 88), and that the note gives
  the modern names with the Latin psalm number in brackets. The bibliographic
  "St", "vol." and "trans." of the References are kept, as in both studies.
- **Provenance.** A contribution for this iteration is added to
  `generation-metadata.tex`.

### Length

1,442 spoken words (one more than before): an estimated 11.1 to 12.0 minutes
at 130 to 120 words a minute; 93 sentences, averaging 15.5 words, the longest
the 44-word Gospel quotation. The changed sentence was read through silently
with the paragraphs on either side for sense and for one hearing. Nothing was
spoken aloud or timed. This revision has not been reviewed.

### Checks

Every check of the homily preflight, in source mode, with this run's
provenance values: `tools/tpt document-types refresh --check`;
`scripts/_proper_study.py check`, content phase, homily edition (date
2026-12-20) with every presentation, format, authority and orientation-v4
contract; every `check-content-preflight` check of the homily edition,
including `restricted-not-reproduced`, `house-voice`, `section-references` and
`provenance-matches-run`; `check-generation-metadata`;
`check-proper-components` for the homily edition. No print proof was built.

## Build-artifacts, revision run `de812c4c88951050`, iteration 1 (9 December 2026)

Validated by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), in source mode, after this run's second
round of reviews accepted the web-review repairs to the study and the
follow-on checks of the concise study and homily. No prior, carried or
advisory finding was forwarded. No prose, evidence record, manifest,
entrypoint or generation record was changed; only this section was added.

- **Schema and owning gates.** `document-schema check --phase content
  --run-gates`: one document, three outputs (the bare study, `-synthesis` and
  `-homily`), no errors. The generation-metadata, proper-components and
  content-preflight gates pass.
- **Source outputs.** The artifact-gates source-output check (artifacts phase,
  source mode, date 2026-12-20, every presentation, format, authority and
  orientation-v4 contract) passes. So do the research phase with source
  dispositions required, and the content phase of each edition (research,
  synthesis, homily) in source mode with every contract and source
  dispositions required. `tools/tpt document-types refresh --check` reports
  the leaf current. No section file contains `\ref` or `\pageref`.
- **Review closure.** The research (contract proper-study-v5), study, synthesis
  and homily seals, computed again in source mode, equal those of the reviews
  of this run that accepted them (research-review 0, study-review 1,
  synthesis-review 1, homily-review 1). None of them covers this file.
- **Source identities** (`document-schema identities`, SHA-256):
  - content `bc43aed0a3285b8461cf0d751ef71b782f5c8da5f12deb5cac07affb5b1a946a`
    (34 inputs)
  - evidence `fd80e2565d3513d3e460187bd456bf40b3c4576b51b15d630e9133d331c32670`
    (1,961 inputs; unchanged since iteration 0)
  - render `4b9e34db4e76b3376c97532165020eb6f9b6c4b137711bcaa85213d2e07a1dc4`
  - study output `8ce40bbb9039b8804b32d7d19951e0937c452ecd9bbebef19b5e853bbc4e8ac8`
  - synthesis output `4a005f77591daa65a8dd9f2d35142083d9310f640000d484a19f824a0a483c9b`
  - homily output `e613c0d6fc453af91d87a56863e9afd58dbb165b67250aef453e146f12a83fea`

  Every input that changed since iteration 0 is one of the eight files the
  second round revised and its reviews sealed: `generation-metadata.tex`,
  sections 05, 20, 30 and 40 of the study, the concise commentary, and the
  homily and its note.
- **Repository source checks** (provider claude). `check-metadata`,
  `check-web-editions` and `check-proper-components` pass. In
  `check-sources` (run with `make -k`) the same three targets fail as at
  iteration 0, none on a file this run changed. `check-publication-inventories`
  reports stale hashes for 22 files of this leaf and one of its shared
  formulary owner, as published before this revision; installation refreshes
  them. `check-commentary-corpus` reports the mass-commentary corpus stale, and
  `check-catena-accounting` reports the same seven Alphonsus Liguori passages
  with neither a fragment edge nor an applicability disposition. This run
  changed no shared source record, so both need an owner outside it.
- **Print.** No export was requested. No PDF was built or inspected.

The seals and identities above were computed again after this section was
added, and are unchanged.

## Install-publication, revision run `de812c4c88951050`, iteration 0 (9 December 2026)

Recorded by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high). No prior, carried or advisory finding was
forwarded. No prose, evidence record, component manifest, entrypoint or
generation record was changed.

**Completed reviews.** The run's recorded results. The SHA-256 is that of the
accepting result. All 32 recorded result files still have their recorded
hashes, and the five review seals (research with contract proper-study-v5,
study, synthesis, homily and web), recomputed in source mode with the
pipeline's own commands before this stage's edits, equal the inputs the
accepting reviews sealed. Web review 0 sent one blocking finding (WEB-001, the
doxology reading credited to Chrysostom) back to the study; the study,
concise study and homily were then revised and reviewed again, and web review
1 passed on the new conversion.

| Review | Iterations and dispositions | Accepting result SHA-256 |
| --- | --- | --- |
| Research review | 0 pass, 2 advisories, 4 observations | `6006be48a71d5ac0fd4efaac9f317de37d1a9e86370d5ce593c2e28dcc1c8b4c` |
| Study review | 0 pass, 2 advisories, 5 observations; 1 pass, 3 advisories, 7 observations | `4a6fbb78a6ea425e18739354ce87ebcdb9007bac1f2c51d492354547384998de` |
| Synthesis review | 0 pass, 1 advisory, 1 observation; 1 pass, 1 advisory, 2 observations | `335f072e77e1a2d209d39abdf73b3c20325266181c742bb097f08f461066777e` |
| Homily review | 0 pass, 2 advisories; 1 pass, no findings | `912beb291653b80f67abc8fea30a7359b4a3ebc064ec531b351fc07388e50a49` |
| Artifact gates | 0 pass; 1 pass | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| Web review | 0 changes required (1 blocking, 2 advisories, 6 observations); 1 pass, 1 advisory | `934d6268e20e768588d8a00ca337b9ad49eca65078fa90702772eddffb4c596a` |

**Web edition.** A fresh conversion of the study is byte-identical to the
reviewed one (SHA-256
`d965e033fb5ad79fdaa7468be75c4cc462ea9391ab96c5f11335c5e6816a91af`, as in
`research/web-artifact.json`), and each edition's derived revision stamp
(study, `-synthesis`, `-homily`) is still 2026-12-09T17:10:22Z from committed
sources, with no uncommitted input. `web-edition.toml` now records web review 1
of this run as the study reader's inspection, replacing the record of the
earlier run's review, whose conversion this revision superseded. No review of
the synthesis and homily conversions ran, so those readers are
converter-verified only.

**Release records and catalog.** The three release records (study,
`-synthesis`, `-homily`) from the first installation are correct for the
revision, each `alpha` under `perpetual-public-repository-2026`, and were left
unchanged; the release tooling creates records and refuses to overwrite one.
In `library/novus-ordo-liturgy.md` the Claude cell of the Fourth Sunday of
Advent row already links the three Year B readers and the page already carries
the one `claude:` marker for the leaf, so the catalog was not changed. No PDF
was built or linked.

**Checks run before the shared records were refreshed.** `tools/tpt
web-edition check --leaf`: three readers convert with every fidelity audit.
`scripts/_proper_study.py check`, publication phase, with the options of the
publication gate (orientation-v4 included): passed.

**Shared records.** The Claude publication inventory, its classification
review, the browser-product descriptor and the release bindings are refreshed
after this entry is written, because some of them bind this file. The stage's
result reports their outcomes.

**Standing findings.** The advisories standing from each stage's last review
in this run (RES-019, RES-020, STU-021 to STU-023, SYN-010, WEB-004) and the
recorded observations are in `evaluations/blocking-findings-v1.toml`; homily
review 1 left no homily finding standing.

**Print.** No export was requested. No PDF was built or inspected.

## Author-study, revision run `5b57cb77a7471c9a`, iteration 0 (10 December 2026)

Revised 10 December 2026 in `proper-study` v21, run `5b57cb77a7471c9a`, seeded at
commit `0a520b77f38758572c9008881c4424bec967e9ea`, by `claude-opus-5-5` in a
fresh Claude Code harness subagent (dispatched reasoning effort high). The run
carries the maintainer's request of 10 December 2026 to fix the advisories the
second revision left standing. No prior, carried or advisory finding was
forwarded in the packet; the study-owned items below come from the run's
research handoff, from the owner record as corrected in `719ea2559f`, and from
the advisories of this run's research review where the study states the same
points. Each repair stays in the sentence or paragraph it concerns. No research
evidence record, component manifest or entrypoint was changed by this stage.

### What changed

- **STU-021.** The scope appendix's paragraph on relations among the texts now
  also names Augustine's setting of Psalm 88 beside Nathan's oracle (*City of
  God* XVII.9, checked in the tracked Dods passage: "some things are there
  added similar to those found in the Book of Samuel") and Bernard's Isaiah
  declaring the Virgin and Gabriel showing her by his greeting (*Super Missus
  est* 2.11). The body was searched for other links between two texts of this
  Mass that it credits to an author; none other was found unlisted. The
  closing sentence is also narrowed: where the study links one text of the
  Mass to another without naming an author for the link, the link is the
  study's own.
- **STU-022 and STU-023**, repaired together in the second interpretation's
  paragraph on Bernard 2.11. The English now makes the different prophets the
  ones who foresaw and foretold, as the Latin in the tracked PL 183 text has it
  (*eamdem rem diversi, non diverso spiritu et praeviderunt et praedixerunt*):
  "there was one spirit of the prophets, and different men, in different ways,
  signs and times, foresaw and foretold the same thing by no different spirit".
  The Irenaeus sentence that follows has its relative clause set off by commas,
  so that "announced" reads as the main verb. Neither citation changed.
- **WEB-004.** The body citation of Aquinas on Romans reads "*Super Romanos*,
  chapter 16, lecture 2". The References keep "c. 16, l. 2".
- **Solemn Blessing.** The appointed-text note and the map row in the opening
  describe the second invocation from the Latin of the 2002 Missal, p. 370,
  as the owner record does since `719ea2559f`: steadfast in faith, rejoicing
  in hope and effective in charity, with *in fide stabiles, spe gaudentes, et
  in caritate efficaces* given in the note. "Steady", "active in charity",
  "firm in faith" and "solicitous" are not used. The first and third
  interpretations name only the third invocation, which was already described
  from the Latin, and are unchanged.
- **RES-022 (study side).** The comparison's paragraph on Isaiah 45:8, which
  set Aquinas's ranking of the Cyrus sense against Jerome only, now adds that
  Lapide names Aquinas among those who read the verse literally of Cyrus and
  disagrees: *augustiora hic dicuntur quam ut Cyro conveniant*, so the verse is
  to be taken literally of Christ, as, he says, the Fathers commonly take it.
  Checked in the tracked passage of his commentary on Isaiah 45:8 (`scope.md`
  sections 3.6 and 7; binding 139). Lapide is reported, not added to any
  interpretation. The References and the rights note name the commentary.
- **RES-021 and RES-023 (study side).** Checked, not changed. The study nowhere
  says that Lapide on Isaiah or Kings is not held. The second interpretation
  credits Ambrose, *In Lucam* II.15, with saying that the manner had not been
  revealed even to Isaiah and was to be spoken by an angel, says that Bede
  follows Ambrose closely, and gives Bede's homily as putting the same point in
  one sentence, not as the first to say it.
- **Bede's homily.** Its first citation in the second interpretation now adds
  "in Migne's numbering", as the first interpretation's first citation does
  (study-review observation). The critical number is still not given in the
  body (`scope.md` section 10: reported, not checked).
- **Prayer after Communion.** Checked, not changed. The study describes it from
  the Latin, with "pledge of eternal redemption" rendering *pignore
  redemptionis aeternae*, as the study-review observation records, and does
  not use "Having received" or "press on".
- **Left standing.** The study-review observation that the body never presents
  Aquinas's own reading of the verb of Isaiah 7:14 before the comparison says
  that he gives both, the virgin and Judah: repairing it would add a
  sentence to the first interpretation's settled paragraph on Jerome and
  Aquinas, and the comparison states his reading correctly. SYN-010 and the
  concise inventory's "steady faith, joyful hope and active charity" belong to
  the concise study, which this stage does not edit.
- **Provenance.** `generation-metadata.tex` now states run `5b57cb77a7471c9a`
  of `proper-study` v21 and its seed commit, and a contribution for this stage
  is added.

### Extent

The repairs added about 150 words, most of them in the comparison and the
scope appendix; the exposition remains about 11,800 words, by the method of the
earlier entries. No print proof was requested or made.

### Source limits

Read for this stage in tracked passage records: Bernard, *Super Missus est*
2.11 (PL 183); Augustine, *City of God* XVII.9 (Dods); Lapide on Isaiah 45:8
(lapide.org Latin). The 2002 Missal p. 370 was not read again by this stage;
the blessing's Latin is taken from the owner record as corrected in
`719ea2559f` and from `context.md` and `scope.md`, where this run's
resolve-context, research and research-review stages read it. Irenaeus and
Aquinas on Romans were not read again; the repairs to their sentences change
only punctuation and the form of the citation. The approved English was not
read, and nothing was compared with it. The limits of the earlier author-study
entries stand.

### Checks

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition research
  --require-presentation --require-format --require-authority
  --require-orientation --require-orientation-v4 --mode source`: pass.
- Every `check-content-preflight` check of the study-preflight gate, including
  `restricted-not-reproduced`, `house-voice`, `section-references` and
  `provenance-matches-run`: pass.
- Web probe (`tools/tpt web-edition`, run artifacts `author-study-0000/web-probe`):
  converted, with the twelve `proper-<key>` anchors.

## Derive-synthesis, revision run `5b57cb77a7471c9a`, iteration 0 (10 December 2026)

Revised by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), from the expansive study as the
author-study stage of this run revised it and its review accepted it. No prior,
carried or advisory finding was forwarded in the packet; the items below come
from the run's research handoff (SYN-010), from the owner record as corrected
in `719ea2559f`, and from the study's repairs in this run where the concise
study states the same points. No study section, research record, shared
formulary record, `publication.toml` or component manifest was changed;
`synthesis.tex` and the generated page 2 are current after
`tools/tpt document-types refresh`.

### What changed

- **Solemn blessing.** The inventory row on page 1 now describes the second
  invocation as the study and the owner record do, from *in fide stabiles, spe
  gaudentes, et in caritate efficaces*: "steadfast in faith, rejoicing in hope
  and effective in charity". "Steady", "active", "firm in faith" and
  "solicitous" are not used anywhere in the concise study. The themes pages
  name only the third invocation, which was already described from the Latin,
  and are unchanged.
- **SYN-010.** In the commentary's paragraph on the sign sung at Communion,
  Aquinas is no longer said to "give both" after Jerome's house of David. He
  now has the Virgin or Judah call the child, as the Parma XIV text reads
  (*Vocabit, scilicet virgo, vel vocabis tu, Juda, in periculis*; OCR line
  73494, read again for this stage).
- **Lapide on Isaiah 45:8 (the study's RES-022 repair).** The commentary's
  paragraph that sets Aquinas's ranking of the senses of Isaiah 45:8 against
  Jerome's now adds that Lapide disagrees: the words are too great for Cyrus
  and speak literally of Christ, as, he says, the Fathers commonly take them.
  This follows the study's comparison and was checked in the tracked Latin
  passage (*augustiora hic dicuntur quam ut Cyro conveniant ... Quare haec de
  Christo ad litteram accipienda sunt ... Ita communiter Patres*; binding 139).
  Lapide is reported without quotation and is not added to any interpretation.
  The References name the commentary, and the scope note says that Lapide on
  Hebrews, not Lapide as a whole, was read in English.
- **Scope note (the study's STU-021 repair).** The closing sentence of the
  note on authors and connections no longer says that every other connection
  is the study's own. As in the study's relations paragraph, a link between two
  texts of the Mass is the study's own only where the commentary names no
  author for it. The concise note already named Augustine's and Bernard's
  links. The commentary was searched for other links between two texts of this
  Mass that it credits to an author, and none other was found unlisted.
- **Checked, not changed.** STU-022 (Irenaeus III.21.4) has no counterpart in
  the concise study. STU-023: Bernard 2.11 already has the different prophets
  foresee and foretell (SYN-001, second revision). WEB-004: the concise
  commentary already cites Aquinas on Romans by chapter and lecture in words.
  Bede's homily keeps its title, with Migne's numbering in the References. The
  Prayer after Communion row and themes sentence already describe the prayer
  from the Latin, as the owner record now does.
- **Print fit.** The additions pushed the rights notice onto a thirteenth page
  in an author proof. The scope note and References were shortened without
  dropping a source or a limit: shorter names for authors already introduced
  in the commentary (Chrysostom, Lapide, Rupert, Durandus), the Romans
  transcription called restricted, Athanasius cited by *Patrologia Graeca*
  volume alone, and the two Lapide entries joined.

### Extent and checks

- Substantive words, counted on the sources without markup: page 1, about 595;
  Themes and Movement, about 1,590; commentary with its table, about 4,990;
  about 7,175 in all, with about 970 more in the scope note and References.
- `tools/tpt document-types refresh --check`; `scripts/_proper_study.py check`
  in source mode, content phase, synthesis edition (date 2026-12-20) with every
  presentation, format, authority and orientation-v4 contract; every
  `check-content-preflight` check of the synthesis preflight gate, including
  `restricted-not-reproduced`, `house-voice`, `section-references` and
  `provenance-matches-run`; `check-generation-metadata`;
  `check-proper-components` for the synthesis edition and against the proof's
  auxiliary file: pass.
- Author proof, built with `tools/print-document` outside the repository with an
  uncommitted revision stamp (not a print review): 12 pages, no overfull or
  underfull boxes and no undefined references; inventory and all four overview
  rows on page 1, dates on 2, themes on 3–4, commentary from 5, and the
  colophon on page 12, which is now full.

## Derive-homily, revision run `5b57cb77a7471c9a`, iteration 0 (10 December 2026)

Checked by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), against the expansive study and the
concise study as this run revised them and their reviews accepted them, and
against the shared owner record as corrected in `719ea2559f`. No prior,
carried or advisory finding was forwarded in the packet, and no homily finding
stands from the second revision. The run asked that the homily change only
where the repaired studies require it. They require nothing, so
`sections/homily/10-homily.tex` and `sections/homily/90-note.tex` are
unchanged; only one contribution line in `generation-metadata.tex` and this
section were added. No study or concise section, research or source record,
shared record, `publication.toml` or component manifest was changed, and
`homily.tex` is current.

- **Argument.** Unchanged: the first interpretation, *The House God Builds for
  David*, with Ambrose on Mary's question and on her answer (*In Lucam*
  II.14–16) from the second, *The Mystery Spoken to Mary*.
- **What changes for the listener, and the textual detail that changes it.**
  Unchanged: "Shalt thou build me a house to dwell in?" (2 Sam 7:5) against
  "the Lord will make thee a house" (7:11), with Mary's "How shall this be
  done, because I know not man?" answered by the Spirit (Lk 1:34–35): no man
  builds this house, and the fight against vice is Bernard's "as far as I am
  helped" (*renitor quantum juvor*), done by one who already belongs to Christ.
- **Solemn blessing.** The homily does not mention it, so the correction of
  its second invocation to *in caritate efficaces* has nothing to reach. The
  speech and note were searched for "solicitous", "active", "firm in faith",
  "steady" and "effective": none occurs.
- **Prayer after Communion.** The speech calls what is received "a pledge, a
  thing given in advance of what is promised", and says the assembly will ask
  to keep the feast "more devoutly the nearer it comes". That agrees with the
  owner record's corrected row (*pignore redemptionis aeternae*; devotion
  growing as the saving feast draws near) and with the study's appointed-text
  note and the concise map and themes, which gloss *pignus* the same way and
  give *quanto magis ... tanto devotius*. It does not use "Having received",
  "press on" or "eagerly". The Prayer over the Offerings and the Collect are
  described as the owner record's rows describe them. No approved English was
  read or quoted.
- **The study's repairs, not shared.** The homily does not use Bernard's
  *Super Missus est* 2.11 or Irenaeus III.21.4 (STU-022, STU-023), Aquinas on
  Romans (WEB-004), Aquinas's or Lapide's reading of Isaiah 7:14 or 45:8
  (SYN-010, the comparison's Lapide sentence), or Bede's homily. STU-021
  narrowed the study's claim on links between texts to those for which it
  names no author. The note claims as the homily's own two links: God as the
  child's Father, joining 2 Sam 7:14 to Lk 1:35, and Jerome's saying on
  Isaiah's sign set beside Nathan's oracle. The study's relations paragraph,
  as repaired, credits no author with either. It has Aquinas join Isaiah's
  sign to the promise to David, a sentence this run did not change, but not
  Jerome's saying to Nathan's oracle; the note already names that link the
  first interpretation's as well. Both claims stand. The paragraph
  credits Augustine (*City of God* XVII.9) with setting Psalm 88 beside
  Nathan's oracle and Bernard (2.11) with joining Isaiah's Virgin to Gabriel's
  greeting. The note claims neither of those as the homily's own.
- **Length.** 1,442 spoken words, as before, counted again on the source
  without comments or markup: an estimated 11.1 to 12.0 minutes at 130 to 120
  words a minute; 93 sentences. The speech was read through silently for
  sense and for one hearing. It was not spoken aloud or timed. This revision
  has not been reviewed.
- **Checks.** Every check of the homily preflight, in source mode, with this run's
  provenance values: `tools/tpt document-types refresh --check`;
  `scripts/_proper_study.py check`, content phase, homily edition (date
  2026-12-20) with every presentation, format, authority and orientation-v4
  contract; and every `check-content-preflight` check of the homily edition,
  including `restricted-not-reproduced`, `house-voice`, `section-references`
  and `provenance-matches-run`: pass. No print proof was built.

## Build-artifacts, revision run `5b57cb77a7471c9a`, iteration 0 (10 December 2026)

Validated by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high), in source mode, after this run's reviews
accepted the revised research, study, concise study and homily. No prior,
carried or advisory finding was forwarded. No prose, evidence record, manifest,
entrypoint or generation record was changed; only this section was added.

- **Schema and owning gates.** `document-schema check --phase content
  --run-gates`: one document, three outputs (the bare study, `-synthesis` and
  `-homily`), no errors. The generation-metadata, proper-components and
  content-preflight gates pass.
- **Source outputs.** The artifact-gates source-output check (artifacts phase,
  source mode, date 2026-12-20, every presentation, format, authority and
  orientation-v4 contract) passes. So do the research phase with source
  dispositions required, the content phase of each edition (research,
  synthesis, homily) in source mode with every contract, and
  `provenance-matches-run` for each edition against this run's workflow,
  version, digest, id and seed commit. `tools/tpt document-types refresh
  --check` reports the leaf current. No section file or entrypoint contains
  `\ref` or `\pageref`.
- **Review closure.** The research (contract proper-study-v5), study, synthesis
  and homily seals, computed again in source mode, equal those of the reviews
  of this run that accepted them (research-review 0, study-review 0,
  synthesis-review 0, homily-review 0). None of them covers this file.
- **Source identities** (`document-schema identities`, SHA-256):
  - content `1852d68b05141e6893f6ce9b2386574a79046cdbbd1a4da4e6c3e43d741eaa4a`
    (34 inputs)
  - evidence `f45ad622e92eba80f759674e16abdb0fce3695db4a288a3ded335a2424ddc0d9`
    (2,006 inputs, among them the two source records this run registered: the
    USCCB readings page state of 10 December 2026 and the archived Saint Louis
    University page)
  - render `bd05c2da3551cda5cf9266a821cce565094acb5c620b1a2e814539e88f47694a`
  - study output `62418089eb8cc99f21d02c32135a2df3374cc93b2f36d3cc0fbf518219f263da`
  - synthesis output `a5728fd6f1c02b40cb9b4b167138ebc235fe59e78b0fe581c8db217d7d80488f`
  - homily output `7ebf289d187c864af818d90ace93a6e2105a5ed2a5976672275f62364893ee6d`
- **Repository source checks** (provider claude). `check-metadata`,
  `check-web-editions` and `check-proper-components` pass. In
  `check-sources` (run with `make -k`) only `check-publication-inventories`
  fails: the Claude publication inventory holds the hashes of 18 files of this
  leaf and of the shared formulary owner's `propers/verified.md` as published
  before this revision; installation refreshes them. The same check also
  reports stale entries for files of another leaf that is being revised in
  this checkout at the same time; they are not this run's. Every other
  `check-sources` target passes, `check-commentary-corpus` and
  `check-catena-accounting` among them.
- **Print.** No export was requested. No PDF was built or inspected.

The seals and identities above were computed again after this section was
added, and are unchanged.

## Install-publication, revision run `5b57cb77a7471c9a`, iteration 0 (10 December 2026)

Recorded by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high). No prior, carried or advisory finding was
forwarded. No prose, evidence record, component manifest, entrypoint or
generation record was changed.

**Completed reviews.** The run's recorded results. The SHA-256 is that of the
accepting result. All 19 recorded result files still have their recorded
hashes, and the five review seals (research with contract proper-study-v5,
study, synthesis, homily and web), recomputed in source mode with the
pipeline's own commands, equal the inputs the accepting reviews sealed. Every
review of this run passed at its first iteration.

| Review | Iterations and dispositions | Accepting result SHA-256 |
| --- | --- | --- |
| Research review | 0 pass, 3 advisories, 3 observations | `de1313858386b96f3040ca8ff2fffad7d41c6a147a6c6fc457184e15c08a0f00` |
| Study review | 0 pass, 1 accepted, 1 advisory, 9 observations | `c013d24f3b5b0b18fe3104c8745960eeaf40a667e7d844a6de9abaacb7c3451d` |
| Synthesis review | 0 pass, 1 advisory, 3 observations | `b650c4866d7f9b5e5dfb29de2fec638d48dfe6174b4cd2606a9d78378e20b173` |
| Homily review | 0 pass, no findings | `bd32d1266d6b48bd1650d4450d89d22f13f118172686cb18db06df62fab74686` |
| Artifact gates | 0 pass | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| Web review | 0 pass, no findings, 1 observation | `a23c3d44a4c38cc6030df4b52c1bb1c7b0328e257cc0441d41f0c318ba649d35` |

**Web edition.** A fresh conversion of the study is byte-identical to the
reviewed one (SHA-256
`d82179190dd11b744e398ef86740b74eb3d1ee0eeefc330522dd405b169058fa`, as in
`research/web-artifact.json`). The derived revision stamps are 2026-12-10T19:07:43Z
for the study and `-synthesis` and 2026-12-09T17:10:22Z for `-homily`, each from
committed sources with no uncommitted input. `web-edition.toml` now records web
review 0 of this run as the study reader's inspection, replacing the record of
the previous run's review, whose conversion this revision superseded. No review
of the synthesis and homily conversions ran, so those readers are
converter-verified only.

**Release records and catalog.** The three release records (study,
`-synthesis`, `-homily`) from the first installation are correct for the
revision, each `alpha` under `perpetual-public-repository-2026`, and were left
unchanged; the release tooling creates records and refuses to overwrite one.
In `library/novus-ordo-liturgy.md` the Claude cell of the Fourth Sunday of
Advent row already links the three Year B readers and the page already carries
the one `claude:` marker for the leaf, so the catalog was not changed. No PDF
was built or linked.

**Checks run before the shared records were refreshed.** `tools/tpt
web-edition check --leaf`: three readers convert with every fidelity audit.
`make check-web-editions` (Claude): declarations valid.
`scripts/_proper_study.py check`, publication phase, with the options of the
publication gate (orientation-v4 included): passed.

**Shared records.** The Claude publication inventory, the browser-product
descriptor and the release bindings are refreshed after this entry is written,
because some of them bind this file. The stage's result reports their outcomes.

**Standing findings.** The findings standing from each stage's last review in
this run (STU-025 accepted; advisories RES-021 to RES-023, STU-024 and
SYN-011) and the 16 recorded observations are in
`evaluations/blocking-findings-v1.toml`; the homily and web reviews left no
finding standing.

**Print.** No export was requested. No PDF was built or inspected.
