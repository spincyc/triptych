# Production and review record

## Author-study, iteration 0

Authored 30-31 December 2026 in `proper-study` v26, run `1b9f16134e98f6db`,
seeded at commit `aebb0bf7338833ec2d65165dabd62c6e09fc3f53`, by
`claude-opus-5-6` in a fresh Claude Code harness subagent (dispatched reasoning
effort high). The study is the Vigil Mass of Christmas, *Natividad del Señor,
Misa vespertina de la vigilia*, under the *Misal Romano*, tercera edición
(es-US), and *Leccionario* no. 13, for 24 December 2026, written natively in
Spanish for an adult Hispanic parish assembly in the United States. No prior or
carried finding was forwarded. The four advisories of the last research review
were followed. No research record was changed.

### What the study contains

- **Opening** (`sections/00-apertura.tex`): the question of the Mass, the three
  interpretations in brief, and a table of the fourteen appointed texts.
- **Appointed texts** (`sections/05-textos.tex`): the Torres Amat study text at
  each Scripture text and at the biblical sources of the two antiphons, with the
  differences from the text proclaimed; Latin incipit and Spanish description
  for the orations, prefaces, *Communicantes*, acclamation and solemn blessing.
- **Each text in its setting** (`sections/10-cada-texto.tex`).
- **Three interpretations**, each with its four senses: `son-of-david`,
  `joseph-the-just`, `bride-and-dawn`.
- **Comparison** (`sections/50-comparacion.tex`), generated date appendix,
  **liturgical resolution** (`sections/85-resolucion-liturgica.tex`), **scope
  and Referencias** (`sections/90-alcance-y-referencias.tex`).

The opening, sections 10 to 40 and the comparison come to about 8,400 words,
tables and parenthetical citations left out.

### Coverage

Each of the fourteen texts is used in each of the three interpretations; the
line-by-line table was made on the final text.

### Limits

- The printed *Misal Romano* and *Leccionarios* in Spanish were not seen. The
  orations were read in the Latin of 2002; the wording of the readings and the
  order of the psalm strophes come from the bishops' conference readings page.
- Neither the *Misal* nor the *Leccionario* is reproduced. The only six-word
  runs shared with that page are citation numbers, the name of the publishing
  commission and short scriptural names.
- Links between texts without a named author are the study's own, and the
  scope appendix says so.
- No native print, browser-data build or site build was run by this stage.

## Author-study, iteration 1

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh
Claude Code harness subagent (dispatched reasoning effort high), for the seven
blocking and nine advisory findings of study review iteration 0. Only
`sections/`, `generation-metadata.tex` and this record were changed. No other
research record was changed.

### What changed

- **The interpretations no longer report on themselves.** The three openings,
  the brief-Gospel sentence of the first interpretation and the comparison with
  its table now state the claim. The table row on the Spanish text heard at Mass
  was dropped; `sections/05-textos.tex` already gives those differences.
- **Prayers, prefaces and antiphons say what their Latin says.** Each
  description was compared with the *Missale Romanum* of 2002. An inference is
  drawn in the study's own voice.
- **Named authors keep to the cited place.** Sicard, Cyril on Is 62:5, Ambrose
  on Luke III and Chrysostom's homily 4 were corrected.
- **When all flesh sees the glory** (third interpretation) is argued through
  Gregory's reason and Cyril's on Is 40:5, then Augustine, who holds both.
  Jerome and Thomas stand in the citations. Joseph's thoughts are treated in the
  same way, with Justin and Cyril in the citation.
- **The Eucharist** is stated in the words of the *Catecismo*, nn. 1333,
  1366-1367 and 1413, read on the Holy See's Spanish page.
- **One Father is heard at length in each interpretation**: Chrysologus,
  *Sermón* 145; Bernard, *Missus est* II, 14; Gregory, hom. 38, 3. The Spanish
  is that of the published translation, compared by script.
- The opening begins with the list of names. The comparisons of wording in
  `sections/05-textos.tex` keep only differences used later. The four senses of
  the first and third interpretations were completed. Schuster has his title.
  Licence credits stand together under *Derechos y licencias*.

The opening, sections 10 to 40 and the comparison now come to about 9,080
words, tables and parenthetical citations left out; the three quotation blocks
are counted.

### Coverage

Each of the fourteen texts is still used in each of the three interpretations,
checked by line on the final text.

### Limits

- Cyril on Is 40:5 is paraphrased from the Greek and not quoted, because
  `renderings.toml` has no key for it. For the same reason the antiphon *Cum
  ortus fuerit sol* is given only by a few Latin words and a description.
- The page of the *Catecismo* with nn. 1333, 1366-1367 and 1413
  (`https://www.vatican.va/archive/catechism_sp/p2s2c1a3_sp.html`) was read. It
  was already registered in the source library, as
  `artifact.catholic-church.catechism.2026-12-15-spanish-vatican-web.p2s2c1a3-sp-html-276b605c`;
  this guide's binding for those numbers, with its disposition row, is owed.
  (Corrected in iteration 2: this entry first said that the page was not
  registered.)
- The limits recorded for iteration 0 still hold.

## Author-study, iteration 2

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh
Claude Code harness subagent (dispatched reasoning effort high), for the one
blocking and ten advisory findings of study review iteration 1. Only
`sections/`, `generation-metadata.tex` and this record were changed.

### What changed

- **Mt 1:16.** The study had said that the original drops the verb «engendró»
  at the last step. The Greek has the active ἐγέννησεν thirty-nine times in
  vv. 2-16 (counted in Nestle 1904) and then the same verb in the passive,
  ἐγεννήθη, with Jesus as subject. The sentence now says so.
- **Every other statement about the wording of an original** was compared with
  the Hebrew, the Greek (Swete, Nestle) and the Clementine Latin of its verse.
  Corrected: Is 54:5 has the husband only in the Hebrew; Is 62:1 has «justicia»
  in Hebrew and Greek and *iustus* only in the Latin; the light and the torch
  of Is 62:1; the speaker of the last psalm strophe; the count of differences
  in Is 62 and the list of texts that agree at the end of v. 5.
- **Paraphrases** were compared again with the original or the published
  Spanish for Augustine (Ps 88; s. 51, 9; *De consensu* II), Ambrose on Luke and
  *De institutione virginis*, Bellarmine, Chrysostom (Matthew 2-5; Acts 29),
  Cyril on Is 40 and 62, Eusebius (question 5; Ps 88), the *Expositions* under
  Athanasius's name, Origen, Theodoret, Cassiodorus, Irenaeus III, Chrysologus,
  Bernard, Bede, Thomas, Sicard, Honorius and Rupert. The other authors were not
  reopened. Corrected: Augustine on oaths and on Ps 88:17,
  Bellarmine's remark on the Psalter, Irenaeus III, 21, 5, and an image added
  to *vegetari*. Ambrose is named for the two names in Matthew's title.
  Bernard's exhortation to run is in sermon II, 8, so the citation is II, 7-8.
- **«Desposada».** The claim that the page uses one word for Mary and for the
  land was taken out: no record of this guide gives the word for both places.
- **Sicard, Honorius and Rupert** stand together before the question of when
  all flesh will see; the third interpretation ends its argument on Irenaeus.
- The sentences named as hard to read aloud were rewritten, and the
  transcription credit stands only in the scope appendix.

The opening, sections 10 to 40 and the comparison come to about 9,060 words,
counted by script, tables and parenthetical citations left out; the same script
gives about 9,060 for the text of iteration 1, recorded above as 9,080.

### Coverage

Each of the fourteen texts is still used in each of the three interpretations.
The passages moved or cut were checked for this.

### Limits

- The binding and the disposition row for the *Catecismo*, nn. 1333, 1366-1367
  and 1413, are owed and are to be added at publication.
- The bishops' conference readings page was not asked again; statements about
  the Spanish heard at Mass rest on `propers/verified.md`.
- The limits recorded for iterations 0 and 1 still hold.

## Author-study, iteration 3

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh
Claude Code harness subagent, for the one blocking and five advisory findings of
study review iteration 2. Only `sections/`, `generation-metadata.tex` and this
record were changed.

### What changed

- **The six findings.** Bernard asks to be counted in the Lord's people, and
  fears for many who claim to be of it (*Missus est* III, 11). Augustine quotes
  Simeon to show that Christ is the salvation of God. Chrysostom praises a soul
  awake and upright in everything (hom. 5). Justin and Cyril are cited only for
  Joseph's suspicion, and the homily alone for his dilemma. Jerusalem had been
  for centuries without a king of David's line. The promise of seeing the glory
  is in both texts of the entrance antiphon.
- **Every report of a named author in sections 00 to 50** was compared with the
  bound passage and the lines around it, this time including Hilary, Leo,
  Nicholas of Lyra, Lapide, Justin and Schuster. Corrected: Schuster on taking
  part in the kingdom; what Augustine explains in *De civitate Dei* XVII, 9;
  Ambrose on Luke III, 43-44, which does not start from v. 27; the link between
  Matthew's title and the promises in Irenaeus III, 16, 2, and the reason he
  gives in III, 9, 1; Jerome on the women of the list, on Is 62:2, on Is 62:5
  and on the sandal; Ambrose, *De institutione virginis* 39, which speaks of
  Mary and does not excuse Joseph; the *Catecismo*, n. 796, on the prophets and
  the Baptist.
- **Hilary** speaks there of the marriage, so the paragraph on the Fathers'
  freedom of speech now names the marriage and the fatherhood.
- **By ear.** The two first strophes of the psalm begin and end with an oath
  «tomadas juntas»; the opinion that Lapide opposes is named; the king whom the
  acclamation announces is named.
- Section 50 was compared with the sections that it sums up; nothing in it was
  changed.

The opening, sections 10 to 40 and the comparison come to about 9,120 words. A
new script, with tables and parenthetical citations left out, gives 9,124, and
gives 9,082 for the text of iteration 2, recorded above as 9,060.

### Coverage

Each of the fourteen texts is still used in each of the three interpretations;
no passage that carried one was cut.

### Limits

- The restricted pages (Justin, Schuster, the Spanish Cassiodorus, Thomas on
  Is 40, *Redemptoris custos*, *Lumen gentium* and the pages of the *Catecismo*
  with nn. 219, 437, 496-499, 710, 796, 839-840 and 1611-1612) were read once from their
  registered addresses, and each had the registered SHA-256. The other numbers
  of the *Catecismo* and *Nostra aetate* 4 were not read again.
- The binding and the disposition row for the *Catecismo*, nn. 1333, 1366-1367
  and 1413, are still owed at publication.
- The limits recorded for iterations 0, 1 and 2 still hold.

## Derive-synthesis, iteration 0

Claude Opus 5.6, 2026-12-31. The concise study in Spanish (es-US) was written
from the accepted expansive study; none of that study's sections was changed.

### What was written

- `sections/sintesis/`: inventory, overview, themes, commentary and apparatus;
  `[document.synthesis]` in `publication.toml`; one generation line.
  `synthesis.tex` and the date page are generated.
- The commentary compares the three interpretations under six subjects: the
  child, Joseph, Mary, the people, today and the morning, and how to receive
  him. Its first paragraph says once where they agree, where they differ and
  how they complete one another.
- Themes 1,451 words and commentary 3,561, counted raw with their citations;
  1,415 and 3,230 without parenthetical citations, by script. Together 4,645,
  a little above the 4,500 of the profile.

### Comparison with the expansive study

- A script found every quotation in the expansive study, word for word; the
  only cuts are marked in the block from Bernard. No run of six words is shared
  with the USCCB readings page except «hijo de David, hijo de Abraham».
- The wording proposed by study review 3 was used only where the expansive
  study already says as much. Left out, because that study does not have them:
  the reason given from Irenaeus III, 21, 5 about the father who is not named
  (R3-03), the paraphrase of Cyril on the pure virgin (R3-02), and Rupert's
  reason from the manna (R3-06). The sentences at fault were avoided: Irenaeus
  is said only to hear the Virgin's childbearing in the promise, Cyril is only
  quoted, and Rupert is only said to join the two antiphons. R3-01, R3-04 (b)
  and R3-05 concern sentences that the concise study does not have. R3-04 (a)
  adds no fact, and R3-07 is met by explaining «hacedor» once.
- The sentence of Augustine from *De civitate Dei* XVII, 9 stands in the running
  text, as in the expansive study. Set as a block it was refused by
  `restricted-not-reproduced`, which matched «ciudad» in the title of the work
  with the publisher Ciudad Nueva of a restricted Chrysostom. The text is the
  public-domain translation of Díaz de Beyral.

### Checks

Each exited 0 on this text: `document-types refresh` and `refresh --check`;
`check-generation-metadata`; `check-proper-components --phase content` for the
synthesis and research editions; `check-content-preflight` for the synthesis
edition and for the whole leaf.

### Trial print

`tools/print-document` exited 2, because `homily.tex` does not exist yet. A
disposable copy was set with pdfLaTeX and the repository's revision stamp:
twelve pages, no overfull line and no undefined reference. Pages 1 to 6 were
looked at as images.

### Limits

- The generated date table takes pages 2 and 3, because it gives Matthew 1
  seven rows. The themes therefore stand on pages 4 and 5 and the commentary
  begins on page 6, one page later than the profile asks.
- The binding for the *Catecismo*, nn. 1333, 1366-1367 and 1413, is still owed.

## Derive-synthesis, iteration 1

Claude Opus 5.6, 2026-12-31. The concise study was repaired for the one blocking
and four advisory findings of synthesis review iteration 0. Only
`sections/sintesis/`, `generation-metadata.tex` and this record were changed.

### What changed

- **The women in Matthew's list (SYN-01).** That Scripture reproves them is said
  as Jerome's explanation. In the same place stands what Ambrose says: the Church
  need not be ashamed of being gathered from sinners (III, 36), Tamar was just
  (III, 17-29), and Ruth is the Church of the nations (III, 30-35).
- **The advisory findings.** The themes give the order in which the strophes are
  sung. The service asked for in the prayer over the offerings, the wife whom
  Joseph receives, and Chrysologus's merciful man are named without ambiguity.
- **Whose statement it is.** Every sentence of the overview, the themes and the
  commentary was compared with the expansive study. Given back to their authors:
  what human judgment makes of Joseph (Chrysologus), Ruth as the bride
  (Chrysostom, hom. 3), why «all» points to the judgment (Gregory), and the link
  of the angel's words with the acclamation (Sicard). Limits restored:
  Augustine on the habit of swearing; the other psalm, 131 (132), whose words
  Chrysologus uses for the oath; betrothal as marriage before the law. That
  Joseph did not wish to expose Mary is said as Matthew's word, since Ambrose in
  one work says otherwise. Taken out, because the expansive study does not say
  it: that the first interpretation does not depend on Mary's descent.
- **By ear.** Sentences whose words could be taken in another sense were
  rewritten, among them «la tuvo por adúltera», «hace de padre», «heredero
  jurado» and «cuenta la voluntad».

Themes 1,459 words and commentary 3,580, counted raw with their citations; one
script gives 1,456 and 3,580 for the text of iteration 0.

### Trial print

`tools/print-document` was not used, because `homily.tex` does not exist yet. A
disposable copy was set with pdfLaTeX and the repository's revision stamp:
twelve pages, no overfull line and no undefined reference. The date table still
takes pages 2 and 3, the themes pages 4 and 5, and the commentary begins on
page 6.

### Limits

- The new or changed reports of Ambrose, Bellarmine, Chrysologus, Chrysostom
  (hom. 3), Rupert and Sicard were compared with the registered passages. The
  others rest on the expansive study.
- The binding for the *Catecismo*, nn. 1333, 1366-1367 and 1413, is still owed.

## Derive-homily, iteration 0

Claude Opus 5.6, 2026-12-31. The homily in Spanish (es-US) was written from the
accepted expansive and concise studies; neither was changed.

### What was written

- `sections/homilia/10-homilia.tex` (the speech) and `90-nota.tex` (the note and
  Referencias); `[document.homily]` in `publication.toml`; one generation line.
  `homily.tex` is generated.
- **Audience and length.** An adult Hispanic parish assembly in the United
  States, on the evening of 24 December 2026. 1,332 spoken words, about ten
  minutes at 135 words a minute: a calculation, not a timed delivery. The text
  was read through sentence by sentence for sense and ease of speaking; nobody
  has spoken it aloud.

### The argument

- It follows the second interpretation, `joseph-the-just`. From the first it
  takes the oath to David and the fatherhood of Joseph; from the third, God's
  joy in Jerusalem as a bridegroom.
- **The decisive detail.** Mt 1:19 calls Joseph just and in the same sentence
  says that he did not wish to expose Mary. A hearer who takes the just man for
  one who exacts what is due hears him called just for a mercy shown before he
  understood. Mt 1:20-21 then gives him, by a word, what he could not find out.
- **Joined texts.** Gospel, Isaiah, psalm, Acts, acclamation, Entrance and
  Communion antiphons, Collect and Prayer over the Offerings. The prefaces, the
  *Communicantes*, the prayer after Communion and the solemn blessing are not
  used.
- **Both forms of the Gospel.** No step of the argument needs the genealogy. The
  one sentence on it says how Matthew's book begins, not what was read.
- **The Lord's death and Resurrection** are said once, from Paul's discourse,
  which goes on in Acts 13:27-30 after the reading ends.
- **One practice**, for the Christmas Eve supper: not to repeat a rumour, and to
  tell God the person's name. The counsel to leave judgment and tell God is
  Chrysologus's; its use at supper is said to be the preacher's. A sentence
  keeps it from covering known abuse.

### Whose thought it is

- Three Fathers are named aloud: Chrysologus, Chrysostom and Bernard. The three
  opinions on Joseph are told without names, with the Church's silence on them;
  the note gives an author for each. Chrysologus holds Mary's innocence known to
  Joseph, and the homily says so before it uses him.
- The preacher makes each call himself; Bernard and Chrysologus are named after
  it as its support.
- The only quotation of a Father is «la justicia sin piedad es crueldad», in the
  published translation. Everything else is report.
- The homily's own links are listed in its note, beside those that Sicard and
  Rupert already make.
- Compared again with the registered passages: Augustine, s. 51, 9; Jerome on
  Mt 1:19; Bernard, *Missus est* II, 14 and Vigil sermon III, 4-5; Chrysologus,
  s. 145; Chrysostom, hom. 4 (Greek). The rest is as the expansive study has it.

### Limits

- The Spanish of the *Misal* was not seen. Each prayer and antiphon is
  described from the Latin, in words meant to hold for a faithful translation.
- A script compared the speech with the USCCB readings page, fetched on 31
  December with the registered SHA-256: no run of six words is shared.
- The binding for the *Catecismo*, nn. 1333, 1366-1367 and 1413, is still owed.

### Trial print

`tools/print-document build --edition homily` gave a disposable PDF of four
pages.

## Derive-homily, iteration 1

Claude Opus 5.6, 2026-12-31. Repair of the homily for homily review iteration 0
(one blocking finding, eight advisories). The argument, the opening and the
practice stay. Neither study was changed.

### What changed

- **HOM-APP-001 (blocking).** The exception to the counsel of silence now has its
  own paragraph. It covers what is known and what is feared with good reason, and
  says that one need not be certain before asking for help. It speaks also to the
  listener who is mistreated at home, says that such a thing is told to God and
  also to someone who can protect, and calls asking for that help just, neither
  gossip nor a lack of compassion. These last clauses keep "do not judge", "tell
  God" and "justice without mercy is cruelty" from closing that person's mouth.
- **HOM-APP-002.** What is true is not to be told without need either. The support
  is Mt 1:19 and Augustine, s. 51, 9, who has Joseph believe the fault and not
  make it known. *Catecismo*, n. 2477, is not bound here and is not cited.
- **HOM-MOV-001.** Chrysologus's own reason is given: he quotes Mt 7:2 in the
  sentence that carries the counsel (registered Spanish, line 1107). The last
  paragraph says of Christ the Judge that justice and compassion are not separated
  in him, and asks for both. Chrysologus says it of God; applying it to the Judge is the
  homily's, and the note says so.
- **HOM-MOV-002.** The acclamation now stands beside the name of Jesus, with the
  reason that joins them (Sicard joins the two). John the Baptist is left out.
- **HOM-REG-001.** No sentence tells the assembly who owns a thought or what an
  author was explaining. The note keeps that record.
- **HOM-LEC-001.** The homily explains the expression of the proclaimed Gospel,
  «poner en evidencia», and no longer Torres Amat's *infamar*.
- **HOM-DOC-001.** Belonging to the people of Jesus is no longer put as a
  condition. The sentence keeps to what the study reports of Chrysostom. Faith and
  Baptism (*Catecismo*, n. 782) are not named: the study does not have them, and
  the binding of that page covers n. 796 only.
- **HOM-ESP-001.** The four phrases were rewritten.
- **HOM-SRC-001** belongs to research and stands as owed.

### Length

1,372 spoken words (1,332 in iteration 0), about ten minutes at 135 words a
minute: a calculation, not a timed delivery. The text was read through sentence
by sentence for sense and ease of speaking; nobody has spoken it aloud.

### Limits

- The USCCB readings page answered 403 on 31 December and was not asked again.
  The expression «poner en evidencia» rests on the reviewer's reading of that
  page and on `propers/verified.md`, which describes the same sense. The script
  comparison of iteration 0 was not repeated for the changed sentences.
- The bindings for the *Catecismo*, nn. 1333, 1366-1367 and 1413, are still owed.

### Trial print

`tools/print-document build --edition homily` gave a disposable PDF of four
pages.

## Generate-web, iteration 0

31 December 2026. Claude Opus 5.6, a fresh worker in run `1b9f16134e98f6db`. The
stage changed no word of the three documents. Before the conversion the revision
command gave `uncommitted: false` for the study, the concise study and the homily.

`tools/tpt web-edition` converted the expansive study twice, and the two files are
identical. SHA-256 of the Markdown:
`b76bb08039578918e0a3b8a5b50f40c69d6d59568149264e4bbc46752b5fce9f`, with the
revision stamp 2026-12-31T08:47:49Z. `research/web-artifact.json` records that
identity and approves nothing. The declaration in `web-edition.toml` stood already,
`eligible` with no blocking construct, and was not changed.

The concise study and the homily were not converted in this stage: installation
converts them.

## Author-study, iteration 4

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh
Claude Code harness subagent (dispatched reasoning effort high), after web review
iteration 0 (one blocking and three advisory findings). Only `sections/` of the
expansive study, `generation-metadata.tex` and this record were changed.

### The older Roman Vigil Mass and this one: the correct statement

Use this table, and not the rows named below it. The 1862 Missal was read on the
page images of printed pp. 14-15 (both matched their registered SHA-256), today's
Mass in the registered copy of the *Missale Romanum* of 2002, PDF pp. 103-104.

| Text | *Missale Romanum* 1862 | Today |
| --- | --- | --- |
| Entrance antiphon | *Hodie scietis*, with Ps 23:1 | the same antiphon, without the psalm verse |
| Collect | … *quem Redemptorem laeti suscipimus, venientem quoque judicem securi videamus* | the same prayer: *quem laeti suscipimus Redemptorem* … *securi videre mereamur* |
| Reading before the Gospel | Rom 1:1-6 | Is 62:1-5; Acts 13:16-17, 22-25 |
| Psalm | Gradual: *Hodie scietis* again, with Ps 79:2-3 | Ps 88 (89) |
| Acclamation | *Crastina die*, only when the Vigil falls on a Sunday | the same words, every year |
| Gospel | Mt 1:18-21 | Mt 1:1-25 or 1:18-25; both contain it |
| Offertory chant | *Tollite portas*, Ps 23:7 | none in the Missal |
| Prayer over the offerings | *Da nobis, quaesumus, omnipotens Deus: ut, sicut adoranda* | another prayer, *Tanto nos* |
| Preface | the common one; on a Sunday, of the Trinity | one of three of the Nativity |
| Communion antiphon | *Revelabitur gloria Domini* | the same |
| Prayer after Communion | *Da nobis … recensita nativitate respirare: cujus caelesti mysterio pascimur et potamur* | the same prayer with *vegetari* for *respirare*, and another conclusion |

**Records that say otherwise.** They are sealed by the research review and are
to be corrected in the next revision of the research (WEB-002, deferred):

- `research/scope.md` section 3.7, the row of the 1862 Missal, and the last row
  of the table in section 5.3, call the Postcommunion another or a different
  prayer. So does `research/interpretations.md`, "Liturgical commentators".
- `research/scope.md` section 3.7, the row of the Gregorian Sacramentary, says
  that its Vigil Mass has another prayer after Communion. Wilson, p. 9, prints
  this one, with *respirare*. The web review did not name this row.
- `propers/verified.md`, finding 2, says that the older Mass's readings and other
  prayers differ. The Gospel and the prayer after Communion are shared.
- All of them call the Collect the same without the difference shown above. The
  Gelasian and Gregorian Sacramentaries have *securi videamus*, as in 1862.

### What changed

- **WEB-001.** The scope appendix states what the two Masses share. The third
  interpretation says of Sicard's Mass that it had almost the same Collect, and
  the words of the acclamation when the Vigil fell on a Sunday. "Each text in its
  setting" says that the Gelasian and Gregorian books have the Collect in almost
  the same words. Every other use of Honorius, Rupert, Sicard and Schuster was
  read again: each rests on a text that the two Masses share.
- **WEB-003.** On Mt 1:25 the note says what is heard, that there was no marital
  union before the birth, and that the sentence does not speak of what came after.
- **WEB-004.** Written out at first appearance: R. (the psalm response), USCCB,
  IGMR, CEM, the protocol number, CC BY-SA and CSEL.
- The two Torres Amat quotations that stop within a sentence (Ps 88:27 and Acts
  13:17) now carry the omission mark.

The opening, sections 10 to 40 and the comparison come to about 9,090 words: a
new script gives 9,087, and 9,077 for the text of iteration 3, recorded above as
9,120. Tables and parenthetical citations are left out.

### Coverage

No passage that carried one of the fourteen texts was cut.

### Limits

- The bishops' conference readings page was fetched once and had the registered
  SHA-256; Mt 1:25 was read there. By script, the study's own prose shares runs of
  six words with it only in the name of the publishing commission, the title of the
  Lectionaries and «hijo de David, hijo de Abraham».
- The 2002 text was read in the text layer of a secondary digital copy.
- The Gelasian and Gregorian prayers were read in uncorrected scanned text.
- `research/web-artifact.json` records the web page made before this repair; the
  page is to be made and reviewed again.
- The binding for the *Catecismo*, nn. 1333, 1366-1367 and 1413, is still owed.

## Derive-synthesis, iteration 2

Claude Opus 5.6, 2026-12-31. The concise study was brought into agreement with
iteration 4 of the expansive study. Only `sections/sintesis/` (inventory,
commentary, apparatus), `generation-metadata.tex` and this record were changed.

### What changed

- **The older Vigil Mass.** The paragraph on the authors says what the Missal of
  1862 has in common with this Mass: the two antiphons; the Collect and the
  prayer after Communion, with small changes of wording; a Gospel that opens
  today's shorter form; and the words of the acclamation when the Vigil fell on
  a Sunday. The 1862 Missal stands in the Referencias. The three sentences of
  the themes and the commentary that report Schuster, Sicard and Rupert were
  read again, and each rests on a text that the two Masses share. Honorius is
  not cited in the concise study.
- **Mt 1:25.** The concise study says nothing of this verse as heard at Mass.
- **Abbreviations** are written out where they first appear: R., CC BY-SA, CEM
  and CSEL; the CC0 and CC BY notices also say in words what they are.
- **Quotations.** Psalm 88:27 carries the omission mark, because the king's
  sentence goes on after «mi Dios». In Bellarmine the quotation now begins after
  *nisi, ut diximus*: it used to begin at *nisi* and dropped *ut diximus*
  without a sign.

### Every quotation compared with its source

- Published translations (Sabbatismus, Díaz de Beyral): a script and `grep`
  found each quotation unbroken in the registered text, but for biblical
  references left out, and the words before and after it were read. The two blocks agree with it; in Bernard's the cuts are marked.
- The study's own renderings were read beside the registered Latin or Greek of
  Augustine, Ambrose, Bellarmine, Thomas, Rupert, Cyril and Chrysostom, and the
  Torres Amat verses beside the registered verse file.
- Some quotations worked into a sentence stop at a comma or a semicolon of the
  source. They break off no thought and are left as in the expansive study.

### Left as they are

- The expansive study has the same two places (Psalm 88:27 in the running text
  of the first interpretation, and Bellarmine's *ut diximus*). It is accepted
  and was not changed.
- Advisories SYN-06 to SYN-11 of synthesis review iteration 1 concern passages
  that the changes to the expansive study do not reach.
- The homily note still has CC BY-SA and CEM unexplained.

The running text keeps its length: themes 1,459 words and commentary 3,580, as
counted in iteration 1.

### Trial print

`tools/print-document build --edition synthesis` gave a disposable PDF of twelve
pages, with no overfull line and no undefined reference. Pages 1, 11 and 12 were
looked at as images; the pages begin where they did in iteration 1.

### Limits

- Schuster's Italian is a restricted facsimile that is not held here. What is
  reported of him rests on the research record.
- The binding for the *Catecismo*, nn. 1333, 1366-1367 and 1413, is still owed.

## Derive-synthesis, iteration 3

Claude Opus 5.6, 2026-12-31. The concise study was repaired for the one blocking
and three of the five advisory findings of synthesis review iteration 2. Only
`sections/sintesis/` (inventory, themes, commentary, apparatus),
`generation-metadata.tex` and this record were changed.

### What changed

- **SYN-201 (blocking).** The paragraph on the authors no longer describes the
  older Vigil Mass or its Missal. It says that from Rupert, Sicard and Schuster
  only what they say of texts that are also in this Mass is taken. The 1862
  Missal has left the Referencias. The comparison of the two Masses stays in the
  table under "Author-study, iteration 4". The other sentences of the concise
  study that name these three were read again: Schuster speaks of the Collect,
  Sicard joins Mt 1:21 with the acclamation, Rupert joins the two antiphons.
  None mentions the Mass that he explained, and none was changed.
- **SYN-202.** The inventory rows of the two antiphons, and the sentences of the
  themes on the acclamation and on the Communion antiphon, now say what each
  chant announces and no longer follow its Latin clause by clause. The row of the
  entrance antiphon was not named in the finding; it had the same fault. The
  notice on the texts says that a word or short phrase is translated where the
  explanation depends on it («hoy», «sabrán», «toda carne verá la salvación de
  Dios»), and the rights notice says the same of the liturgical books.
- **SYN-203.** The answers of the three interpretations have the interpretations
  as their subject. The wording proposed for the second was not used: Joseph
  received Mary after the angel had spoken, not while he did not yet understand.
  The third opinion on Joseph stands in two sentences.
- **SYN-204.** The commentary ends with Bernard's words on fear and joy. The three
  sentences after them, which repeated the overview and the themes, are gone.

### Deferred

- **SYN-205** concerns the expansive study, which is accepted: its scope appendix
  should keep one clause on the older Mass, and the third interpretation should
  introduce Sicard without describing it.
- **SYN-206** concerns the research: the binding for the *Catecismo*, nn. 1333,
  1366-1367 and 1413, is still owed.

A new script counts 1,470 words in the themes, before and after, and 3,555 in the
commentary (3,591 for the text of iteration 2, recorded above as 3,580), raw and
with their citations.

### Trial print

`tools/print-document build --edition synthesis` gave a disposable PDF of twelve
pages, with no overfull line and no undefined reference. Page 1 was looked at as
an image. The pages begin where they did in iteration 1.

## Derive-homily, iteration 2

Claude Opus 5.6, 2026-12-31. The homily and its note were brought into agreement
with iteration 4 of the expansive study and iteration 3 of the concise study. Only
`sections/homilia/`, `generation-metadata.tex` and this record were changed.

### What changed

- **The older Vigil Mass.** Neither the speech nor the note named it. The note said
  of Sicard and Rupert that they join two texts "of this Mass"; it now says, as the
  concise study does, that only what they say of texts that are also in this Mass
  is taken. Sicard joins the acclamation with the words that explain the name of
  Jesus (Mt 1:21), and the note says so.
- **Abbreviations and licences.** CC BY-SA and CEM are written out. The note says
  that the other translations of Sabbatismus in the Referencias have the same
  licence as the one quoted.
- **HOM-ATT-001.** Bernard speaks of the coming to judge (Vigil sermon III, 3), and
  the three steps follow in III, 4. The speech now says that the Lord will return
  to judge, and puts Bernard's words after that. The note gives III, 3-4.
- **HOM-ATT-002.** Chrysostom's sentence is reported to its end: the people of Jesus
  are also all who come to him and receive the knowledge that comes from him. The
  expansive study reports only the first half (`sections/30-jose-el-justo.tex`,
  "Testigo y custodio"); it is accepted and was not changed.
- **HOM-TXT-001.** Three phrases of the speech have again the word that the studies
  give: *tomorrow* for the acclamation, *promptness* for the Prayer over the
  Offerings, *to look at him without fear* for the Collect. The proposed wording
  for the acclamation was not used, since it seemed near to the proclaimed verse.
- **HOM-ESP-002.** The two stiff sentences were rewritten.
- **HOM-NOTE-001, in part.** The reserve on the psalm now covers the acclamation,
  because the speech now leans on its *tomorrow*.
- **One phrase on abuse.** «que están maltratando a un niño» could be heard as said
  of the listeners, since *ustedes* takes the same verb; it is now «que alguien está
  maltratando a un niño». No finding named it.

### Left as they are

- **HOM-MOV-003.** Isaiah's just one, with Jerome, would need new sentences and
  another author, not a changed phrase.
- **HOM-NOTE-001, the rest.** The places for the manna and for kneeling at the Creed
  concern the note alone; no listener would miss them.
- **HOM-SRC-001** is deferred. It concerns the research, which is sealed: the binding
  for the *Catecismo*, nn. 1333, 1366-1367 and 1413, is still owed.

### Compared with the sources

- The one quotation (Chrysologus, s. 145) is a whole clause and is unbroken in the
  registered Spanish. No other words of an author are quoted.
- Every report of an author in the speech and the note was read beside the
  registered passage: Chrysologus, Bernard (*Missus est* II, 14; Vigil sermon III,
  3-5), Jerome and Gregory in Spanish; Augustine, Sicard and Rupert in Latin;
  Chrysostom and Cyril in Greek.
- *Redemptoris custos* 7, 18 and 21 and *Catecismo* 219, 437 and 496-497 were read
  on the Holy See's Spanish pages, which matched their registered SHA-256; nn. 1333,
  1366-1367 and 1413 on a page that has no binding here.

### Length

1,387 spoken words (1,372 in iteration 1), about ten minutes at 135 words a minute:
a calculation, not a timed delivery. The text was read through sentence by sentence
for sense and ease of speaking; nobody has spoken it aloud.

### Limits

- The USCCB readings page was not asked for again, because it had refused an earlier
  worker of this stage. The changed phrase on the acclamation was written from the
  Latin and was not compared with that page.

### Trial print

`tools/print-document build --edition homily` gave a disposable PDF of four pages,
with no overfull line and no undefined reference. Pages 3 and 4, the note and the
Referencias, were looked at as images.

## Generate-web, iteration 1

31 December 2026. Claude Opus 5.6, a fresh worker in run `1b9f16134e98f6db`. The
stage changed no word of the three documents. Before the conversion the revision
command gave `uncommitted: false` for the study, the concise study and the homily.

`tools/tpt web-edition` converted the expansive study three times, as it stands
after its iteration 4, and the three files are identical. SHA-256 of the Markdown:
`d58a668cbea2fba523569d9c2d0a76424e115330d45d97500654eb9faff8c951`, with the
revision stamp 2026-12-31T13:52:03Z. `research/web-artifact.json` records that
identity in place of the one of iteration 0 and approves nothing. The declaration in
`web-edition.toml` was not changed: `eligible`, no blocking construct,
`reviewed = "2026-12-31"`.

A script compared the words of the nine section files with the converted text, and
the words set in italics with the page as the site's renderer makes it. Apart from
table heads that the shared format supplies, nothing was missing or added.

The concise study and the homily were not converted in this stage: installation
converts them.

## Publication

31 December 2026. Install-publication, iteration 0, run `1b9f16134e98f6db` of
proper-study v26, by Claude Opus 5.6 in a fresh Claude Code session. No finding was
handed to it. It changed no sentence of the study, the concise study or the homily, and
no research record but this one.

**Reviews.** The dispositions are those in the run's own record. The hash is the start of
the SHA-256 that the run records for the last result.

| Review | Iterations | Last result |
| --- | --- | --- |
| Research | 0, 1, 2 and 3 changes required; 4 pass | `5390e710a7ed02c8` |
| Expansive study | 0, 1 and 2 changes required; 3 and 4 pass | `253ac91df9254f33` |
| Concise study | 0 changes required; 1 pass; 2 changes required; 3 pass | `c0b4f8f08ca4ab81` |
| Homily | 0 changes required; 1 and 2 pass | `29bd1cdbb0e8a2cc` |
| Source checks before the web page | 0 and 1 pass | `8d6a7c139b783c84` |
| Web page of the expansive study | 0 changes required; 1 pass | `cb0cc7bef95ab52a` |

The inputs of the five reviews were computed before the first edit of this stage and again
with the catalog, the release records and the inspection in place. Each of the five sets was
the same both times.

**Web page.** The expansive study was converted again from its committed sources before
anything was edited. The result is the reviewed page byte for byte, SHA-256
`d58a668cbea2fba523569d9c2d0a76424e115330d45d97500654eb9faff8c951`, as in
`research/web-artifact.json`. `web-edition.toml` records the passed web review as the
inspection of that page, with its limits. The web pages of the concise study and the homily
have had no web review; only the converter's checks cover them.

**Release records.** The study, the concise study and the homily each have one, made with
`tools/tpt release-bindings add-publication`, with the status `alpha` under the standing
authorization `perpetual-public-repository-2026`.

**Catalog.** In `es/library/novus-ordo-liturgy.md`, in the row «La Natividad del Señor», the
line *Vigilia* of the Claude cell, until now `Previsto` with a link to the English study, links
the three Spanish web pages. The catalog has one publication marker for this guide, in
Claude's name because ChatGPT is the primary provider. No other line, cell, row or marker was
changed, and the English catalog was not touched.

**Advisories.** Eighteen stand, none of them blocking: four on the research, seven on the
study, two on the concise study, three on the homily and two on the web page.
`evaluations/blocking-findings-v1.toml` has them all. They are left as they are, because this
stage may not change a reviewed text.

**Print.** No print export was asked for, and none was made.

**Checks.** With these edits in place and before this section was written, the following
exited 0 for this guide: the publication-phase check of `scripts/_proper_study.py`,
`tools/tpt web-edition check --leaf` for all three web pages, `check-web-edition`,
`document-library check`, `document-schema check --phase content`,
`document-types refresh --check`, `check-generation-metadata` on each of the three outputs
and, for the whole repository, `release-bindings status`. `tools/tpt public-alpha check`
exited 1 in this checkout, because the browser data have not been built here. With the
browser data of another checkout of this repository it exited 0. The checks of the whole
site and the deployment have not been run.
