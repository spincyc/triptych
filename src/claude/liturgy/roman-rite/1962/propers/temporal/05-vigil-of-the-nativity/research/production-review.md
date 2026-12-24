# Production review

Run `0c8ae33eb6a1e55c`, workflow `proper-study` v24, 24 December 2026: stage
`author-study`, iterations 0 to 2, stage `derive-synthesis`, iteration 0, and stage
`derive-homily`, iterations 0 and 1. Written by Claude Opus 5.6 (`claude-opus-5-6`) in the
Claude Code harness, each iteration by a fresh session. The sections from Scope to Limits
concern the expansive study; the next two concern the concise study and the homily. The last
two, Reviews and Publication, were added at stage `install-publication`, iteration 0, by the
same model in another fresh session.

## Scope

- Document: the expansive study of the Mass of the Vigil of the Nativity, 1962
  Missale Romanum, for Thursday 24 December 2026, in English (en-US), for an
  adult parish assembly.
- Appointed texts: all ten, in Latin, each with English. The Alleluia is printed
  as the text for a Sunday and marked as not said in 2026.
- Interpretations: three (`today-and-morning`, `just-man-and-the-name`,
  `son-of-david-king-of-glory`), each covering the whole Mass, with four senses.
- Substantive length: about 8,900 words, counted in the converted web text from
  the opening through the comparison, with the map and the comparison table, and
  without the appointed texts, the notes, the date and location appendix, the scope
  appendix or the References.

## Source limits

- Published English is quoted only from translations bound in
  `source-bindings.toml`: Bernard's Christmas Eve sermons (1921 Dublin
  translation), Augustine *Sermon* 51 (MacMullen) and Psalm 23 (the anonymous
  NPNF translator), Chrysostom, Irenaeus, and Schuster's phrase.
- One clause of Bernard's third Christmas Eve sermon, on the Church's altering of
  scriptural words (III.1), is rendered from the Latin of PL 183 beside the 1921
  translation, which is free there.
- Bernard *Super Missus est* 2.14-2.16 and 3.11, Ambrose *De mysteriis* 36 and 53
  and Augustine on Psalm 79, 1-3, are paraphrased from the bound Latin.
- No published English is bound for the passages quoted from Ambrose on Luke, Jerome, Bede,
  Peter Chrysologus, Rupert, Sicard, Cyril and Gregory of Nyssa *Life of Moses*. These
  are rendered from the Latin or Greek and marked so in the notes and References.
- Gregory of Nyssa *On the Ascension* is rendered from the Greek of PG 46:692-693;
  the held English is a control and is not quoted. His two entrances rest on that
  Greek alone.
- Augustine *On the Predestination of the Saints* 15.30-31 is paraphrased from the
  Latin, because the English held names no translator.
- The meaning given for the Greek word of Rom 1:4 is the ordinary one of its verb. That
  Chrysostom read that word is shown by the Greek text of his homily as bound.
- Honorius III.103 was read by the research in optical text only. He is paraphrased
  within what `scope.md` records of him, and not quoted.
- Cyril, Jerome on Isaias and Athanasius were used in machine-read texts of the
  Migne volumes, which have reading errors outside the words relied on.

## Checks

- Each quotation from published English was compared with the library text of the
  edition cited, by script or by eye. Each rendering, and each statement of what an
  author says, was compared with the Latin or Greek of the bound passage.
- In iteration 2 every contrast between named authors in the treatment of the single
  texts, the three interpretations and the comparison, and every cell of the
  comparison table, was compared with the whole bound passage of each author named.
- Jerome on Isa 40:3-5 was read again on the page image of PL 24:401-402 (Paris 1845),
  whose hash matched the registered one. The other witnesses were read in the library's
  transcriptions, and Honorius and Schuster in optical text.
- Every quotation and every References entry was compared with
  `source-bindings.toml` in iteration 0. The entries changed since then were compared
  with it again.
- The Latin and English of the appointed texts were compared by script with
  `propers/verified.md` and the Douay-Rheims text in iteration 0; they have not changed.
- In iterations 1 and 2 the finished study was read from beginning to end. In every
  iteration the leaf's source-mode checks, content preflight and web conversion probe
  were run at the end.

## Limits

- No PDF was built, no print page was inspected, and the web page was not viewed in a
  browser. The converted text was read.
- The generated date and location appendix was not edited, and it was not reviewed as
  prose.

## Concise study

- Derived from the expansive study. The study, the research records and the propers
  records were not changed in this stage.
- Components: inventory, four-senses overview, themes, commentary, and scope with
  References, in `sections/concise/`; the date and location page is generated. The
  entry point `synthesis.tex` is generated from `publication.toml`.
- Words, without notes and markup: inventory 273, overview 229, themes 1,202,
  commentary 3,707, scope and References 691. The themes have 9 notes and the
  commentary 45.
- The commentary is arranged by seven questions that the texts raise, and a closing
  comparison. The three interpretations are those of `interpretations.md`.
- Source limits are those given above. Augustine on Psalm 23, 9 is also paraphrased from
  the bound Latin. No source was used that the expansive study does not cite.
- Every quotation was compared by script with the text of the expansive study; the one that
  differed only by an inserted attribution was compared by eye. The statements about
  Bernard, Rupert, Sicard, Augustine *Sermon* 51, Bede, Peter Chrysologus, Ambrose and
  Gregory of Nyssa *On the Ascension* were read against the bound passages after the text
  was written. The other authors were compared with their passages before writing.
- The length of the first page and of the themes was estimated by script from the metrics of
  the print fonts: both fit, the themes at about 1.8 pages of two. This is not a print proof.
- No PDF was built. The print proof is owed: the first page, the themes on exactly two pages,
  the commentary from the fifth page, and a total of 10 to 12 pages.

## Homily

- Derived from the two studies. The studies, the research records and the propers records
  were not changed in this stage.
- Components: the spoken text and a terminal note with References, in `sections/homily/`.
  The entry point `homily.tex` is generated from `publication.toml`.
- Audience: an adult parish assembly, at the Vigil Mass of Thursday 24 December 2026, before
  Christmas Mass. The Alleluia is not mentioned, since it is not said in 2026.
- Spoken words: 1,476. At 120 to 130 words a minute that is an estimate of between 11 and 12.5
  minutes. No timed or audible delivery took place.
- Argument: from the second interpretation (`just-man-and-the-name`), with the comparison of
  Joseph's door and the psalm's gates, which both studies make.
- Decisive textual detail: the angel's "for" in Matt 1:20. The child over whom Joseph meant to
  part from Mary is the reason the angel gives for taking her home, whichever account of Joseph's
  mind is followed. On Bernard's account what made Joseph draw back was the nearness of God. The
  second "for" (1:21) explains the name: he will save his people from their sins. What this
  changes for the listener is the inference from unworthiness to keeping away.
- Difference kept: Augustine (suspicion and mercy), Jerome (known chastity and silence) and
  Bernard (unworthiness) are each given his own account. The homily follows Bernard, says what
  the angel's words mean on the other two, and says that Matthew leaves Joseph's thoughts
  unstated.
- What each says of the just man: Augustine, that he would neither keep an adulteress nor punish
  her (51.9); Jerome, that he kept silent about what he did not understand (on 1:19); Bernard, that
  he would not condemn a woman proved innocent (2.13), and meant to part from her quietly so as
  neither to lie nor to defame her (2.14). Bernard's reason for the parting itself is that Joseph
  thought himself a sinner and unworthy. That Joseph, a just man, was doing the best he could think
  of, and would have been taken away by it from Mary and her son, is said in the preacher's own
  voice.
- Elements used: Gospel, Introit antiphon, Collect, Epistle, Offertory, Postcommunion. The
  Gradual, Secret and Communion are not mentioned.
- Response: sacramental confession before Christmas Mass, said once.
- Source limits: Bernard *Super Missus est* 2.13-14 and Jerome are paraphrased from the bound Latin,
  Augustine *Sermon* 51 and the angel's speech in Chrysostom from the bound English. Quoted English
  is Douay-Rheims, Lasance (Introit, Collect), Chrysostom (Prevost and Riddle) and Bernard's third
  Christmas Eve sermon (1921).
- Chrysostom, *Homily* 4.12 on Matt 1:20, says that what had made Joseph afraid was a just cause for
  him to take Mary, on the view that Joseph suspected her. Neither study quotes this. The terminal
  note credits it to him and records its application to the fear that Bernard describes as the
  homily's own; the speech does not name him for it.
- *Respirare* in the Postcommunion is explained from the Latin of `propers/verified.md`. Lasance has
  "begin a new life" there.
- Checked by eye against the bound passages: each statement about Augustine, Jerome, Bernard and
  Chrysostom. Quotations were compared by script with the studies.
- No PDF was built. The two-column print page and the web page were not viewed.

## Reviews

Each review of this run was made by a fresh session that had not written the text under
review. The hash is the SHA-256 of the result that the workflow engine accepted.

| Review | Iteration and verdict | Result SHA-256 |
| --- | --- | --- |
| Research | 3, PASS, after changes were required at 0, 1 and 2 | `365d90ba1447cfc56f0ef86cfe01aa274365915d8f62f2f2cb986de5ae3268d5` |
| Expansive study | 2, PASS, after changes were required at 0 and 1 | `b87fa080eea1613ae76a8825ab39b15cd6ad92ad94d3eb33e0d1487d343fd17e` |
| Concise study | 0, PASS | `f0ba6c35bf12da1e8efab8cb08d411428539a0322d0c3a80af4b7bca607877d3` |
| Homily | 1, PASS, after changes were required at 0 | `a6a67325687aba190b960aacdb370a7464cdcc7f4eea3b2418f0b905e65b2fa8` |
| Web page of the expansive study | 0, PASS | `6059766b20825f1d623e78faf09938b1c0e23bdba59af9e64fa703e5b22c8d4e` |

- The accepted reviews left advisory findings, none of them blocking: three on the research,
  three on the expansive study, two on the concise study, two on the homily and one on the web
  page. They were not acted on at `install-publication`, which changes no reviewed text.
- The web review read the converted Markdown page, SHA-256
  `b5999599c40f121dc3385c3ef0b9a83ef5e0092e4debf6aa2b8eba8dd7ffb2f6`, against its source, and
  converted it again to the same bytes. It did not view the page in a browser.
- The web readers of the concise study and the homily have not been reviewed. They are checked
  by the converter only.
- These are reviews by the same model as the author. No person's review is recorded here.

## Publication

- `web-edition.toml` records the web review as the inspection of the expansive study's page.
- The three outputs have release records under `release/publications/claude/`, each `alpha`
  under the standing authorization `perpetual-public-repository-2026`.
- `library/traditional-latin-mass.md` links the three readers in the Claude cell of row 05 and
  carries one publication marker for this study.
- When this section was written the run's publication gates had not run. The browser products,
  the source inventories, the site build and the deployment checks were still owed.
- No PDF was built. The print proof of all three outputs is owed.
