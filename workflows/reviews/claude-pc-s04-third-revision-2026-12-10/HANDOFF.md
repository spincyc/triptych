# Research handoff: third revision of the Claude postconciliar Fourth Sunday of Advent (Year B)

Identity `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b`,
provider `claude`, Sunday 20 December 2026, audience "adult parish assembly".

On 10 December 2026 the maintainer asked for the known issues left by the
Advent IV work to be fixed. For this leaf those are the advisories the second
revision run (`de812c4c88951050`, `proper-study` v21) recorded and published:
an apparatus sentence that assigns to the study two joins Augustine and Bernard
made, a sentence on Bernard whose English lets the wrong subject be read, a
garden-path sentence on Irenaeus, a concise-study sentence that puts Aquinas's
"thou" beside the wrong referent, an unexpanded citation, two research-record
rows that no longer match the study or the registry, and the observations its
reviews recorded beside them, among them the Solemn Blessing described in the
approved English translation's word. This run carries that request. The
published leaf, its records and the earlier runs' archives under
`evaluations/proper-study-results/` are the starting point; the second
revision's account is
[`../claude-pc-s04-second-revision-2026-12-09/CYCLES.md`](../claude-pc-s04-second-revision-2026-12-09/CYCLES.md).
Everything below is a **lead**: verify it against the sources; nothing here is
inherited verification or an inherited verdict. The request is to repair what
stands, not to write a new study: keep what the earlier reviews accepted unless
a finding below, the sources or a reviewer requires a change.

This remains an independent Claude production. Do not open the GPT leaf for
the same identity, its release records or its workflow records.

## What changed in the shared records before this run

- **The shared formulary owner record**
  `src/claude/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md`
  described the Solemn Blessing's second invocation as "steady in faith, joyful
  in hope and active in charity", one word from the approved English, whose
  choice "active" renders *sollicitos* (the synthesis-review observation
  below). Its row now reads "steadfast in faith, rejoicing in hope and
  solicitous in charity", gives the short Latin phrase, and says it follows the
  Latin, not the approved English (`5093c66e5a`). The leaf's chronology record
  and annotations, which pin that file's hash, were regenerated. The study and
  the concise study still carry the old wording; describe the invocation from
  the Latin as the owner record now does, and do not use "active in charity" or
  "firm in faith".
- **`orientation-v4` was amended on 10 December 2026**
  (`guidance/scripture-chronology.md` §14.1, dated amendment). A postconciliar
  Passage cell keeps the appointment's own book name where the Douay name would
  be the canonical name of a different book, so the First Reading cell now
  prints "2 Samuel 7:1–5, 8b–12, 14a, 16". This answers the research-review
  observation on "2 Kings 7"; the leaf's generated page and annotations were
  refreshed (`51230f75ec`). The corpus subject title "The Second Book of Kings"
  still appears where guidance requires corpus subject titles. Keep the
  `chronology_presentation = "orientation-v4"` declaration.
- **The second revision's engine record is archived** under
  `evaluations/proper-study-results/de812c4c88951050/`, with host paths
  replaced by placeholders. It is that run's record, not instructions to you.
- **Alphonsus Liguori** has had an `author-standing-v1.toml` row (Doctor, 1871)
  since 9 December, and on 10 December seven passages of his Christmas-cycle
  volume (Grimm, 1886) were given Catena review dispositions in
  `src/sources/commentary/held-passage-review.yaml`. RES-020 below concerns the
  research records that still say he has no registry row.


## Findings this revision exists to repair

Verbatim from the leaf's `evaluations/blocking-findings-v1.toml` (run `de812c4c88951050`). Line numbers are as of the published leaf. Verify each against the sources before acting; if the evidence shows a finding is wrong, say so in your result rather than repairing it.

- **STU-021** (advisory, study-review). Location: sections/90-apparatus.tex lines 39-50 ('Relations among the texts', closing sentence 'Every other connection drawn between one text of this Mass and another is the study's own.')
  - Problem: Unchanged since iteration 0, and still true. The list of joins made by the authors leaves out joins that the body credits to them, so the closing sentence wrongly assigns those joins to the study. Two are confirmed at their sources. Augustine sets Psalm 88 beside the Book of Samuel: City of God XVII.9 begins 'in the 89th Psalm ... some things are there added similar to those found in the Book of Samuel'. The body reports this at 20, lines 48-56, and the paragraph credits only Athanasius with that join. Bernard, Super Missus est 2.11, joins Isaiah's prophecy of the Virgin to Gabriel's greeting in today's Gospel: 'apertissime Isaias declaravit de Virgine et Deo, Gabriel tandem exhibuit ipsam, Virginem salutando'. The body reports this at 30, lines 194-200. The paragraph exists to tell the tradition's joins from the study's own, and here it misplaces two of them. The error runs toward modesty, not overclaiming.
  - Required result: The relations paragraph also names Augustine's join of Psalm 88 with Nathan's oracle (City of God XVII.9) and Bernard's join of Isaiah 7:14 to Gabriel's greeting (Super Missus est 2.11), and any other join the body credits to an author. For example: 'Augustine, like Athanasius, sets Psalm 88 beside Nathan's oracle; Bernard has Isaiah declare the Virgin and Gabriel show her by his greeting.' Alternatively, the closing sentence is narrowed so that it no longer says that every unlisted connection is the study's own.
- **STU-022** (advisory, study-review). Location: sections/30-mystery-made-known.tex lines 202-204 ('Irenaeus had said the same: the one Spirit of God who proclaimed through the prophets what the Lord's coming would be announced through the apostles that the time had come')
  - Problem: Unchanged since iteration 0, and still a garden path. 'what the Lord's coming would be announced through the apostles' reads at first as one clause, and the main verb 'announced' arrives with no comma and no resumed subject, so the reader has to parse the sentence twice. The report is accurate to Against Heresies III.21.4: 'the one and the same Spirit of God, who proclaimed by the prophets what and of what sort the advent of the Lord should be ... did Himself, by the apostles, announce that the fulness of the times of the adoption had arrived'. The instance is isolated.
  - Required result: The two clauses are made plain, for example: 'Irenaeus had said the same: the one Spirit of God, who proclaimed through the prophets what the Lord's coming would be, announced through the apostles that the time had come (Against Heresies III.21.4).'
- **STU-023** (advisory, study-review). Location: sections/30-mystery-made-known.tex lines 200-202 ('Unus nimirum fuit spiritus prophetarum: there was one spirit of the prophets, who foresaw and foretold the same thing in different ways (2.11)')
  - Problem: After 'one spirit of the prophets,' the relative clause most naturally takes 'spirit' as its subject, and the next sentence's Irenaeus parallel, the one Spirit who proclaimed through the prophets, confirms that reading. The English thus makes the spirit the one who foresaw and foretold. In the bound passage (Super Missus est 2.11, PL 183) the different prophets do the foreseeing and foretelling: 'Unus nimirum fuit spiritus prophetarum, et licet diversis modis, signis et temporibus; eamdem rem diversi, non diverso spiritu et praeviderunt et praedixerunt'. Different men, by no different spirit, foresaw and foretold the same thing. The Latin quoted is rendered correctly, and no controlling claim rests on the clause. The synthesis review's advisory SYN-001 found the same rendering in the concise study and noted it here as well. The instance is isolated.
  - Required result: The English makes the prophets the ones who foresaw and foretold. For example: 'Unus nimirum fuit spiritus prophetarum: there was one spirit of the prophets, and different men, in different ways, signs and times, foresaw and foretold the same thing by no different spirit (2.11).' If STU-022's sentence is rewritten in the same paragraph, the two are best repaired together.
- **SYN-010** (advisory, synthesis-review). Location: sections/concise/10-commentary.tex lines 277-281 ('Jerome reads Isaiah's verb as vocabis, "thou shalt call", addressed to that house ... He allows the other reading too, in which the Virgin names him, and Aquinas gives both.')
  - Problem: Compression dropped who Aquinas's 'thou' is. In the bound Parma XIV text (In Isaiam 7, OCR line 73494) Aquinas writes 'Vocabit, scilicet virgo, vel vocabis tu, Juda, in periculis': the Virgin will call him, or thou, Judah, in thy dangers, wilt call him. The expansive study keeps this ('Aquinas gives both, the virgin and Judah', sections/50-comparison.tex). In the concise paragraph, which argues that Isaiah's word is spoken to David's house, 'Aquinas gives both' follows Jerome's 'let the house of David call the child Emmanuel', so it credits Aquinas with the house of David as the one who calls. He names Judah. No controlling claim depends on it, because the address to David's house rests on Is 7:13 and on Aquinas's 'manente domo David', which the paragraph reports correctly. The instance is isolated.
  - Required result: Aquinas is credited only with what he says of the verb. For example: 'He allows the other reading too, in which the Virgin names him; Aquinas gives both, but makes Judah, in its dangers, the one who calls.' Or: 'He allows the other reading too, in which the Virgin names him. Aquinas has either the Virgin or Judah call him.'
- **WEB-004** (advisory, web-review). Location: Web line 264 (The Mystery Spoken to Mary > Chrysostom and Aquinas: foretold, and now disclosed); source sections/30-mystery-made-known.tex line 49
  - Problem: The body cites Aquinas's lecture on Romans as '(Super Romanos c. 16, l. 2)'. 'c.' and 'l.' (caput, lectio) are scholarly abbreviations that are never expanded, and this is the only such locator left in the body after the WEB-002 repair. A reader in the parish-assembly audience meets 'l. 2' without being told that it means the second lecture. This is an isolated instance. The References entry uses the same form, which is acceptable in apparatus.
  - Required result: The body citation spells out the locator, for example '(Super Romanos, chapter 16, lecture 2)'. The References entry may keep 'c. 16, l. 2'.
- **RES-019** (advisory, research-review). Location: research/interpretations.md, Reading 1 map, Prayer after Communion row (line 151; also Reading 3 row, line 480); research/scope.md section 9, 'Approved English' (lines 524-530)
  - Problem: Reading 1's row describes the Prayer after Communion as 'Having received the pledge of eternal redemption, the people press on to the feast'. The opening clause is an English rendering of Sumpto pignore redemptionis aeternae. As the reviewer recalls the approved English (no copy held), it differs from that text's opening clause by one word, and 'press on' echoes its 'press forward'. This is the same class of near-reproduction the revision withdrew for the Preface (STU-017). Section 9 nonetheless states that 'The research records do not reproduce it' while saying that no comparison was made. That statement claims more than was checked. The postconciliar profile gives orations a Latin incipit and a description of what they ask, with no rendering of the project's own.
  - Required result: Describe what the Prayer after Communion asks in the editor's own words, keyed to the Latin (for example, cite pignus redemptionis aeternae in Latin and say what is asked: more devout progress as the feast approaches), rather than with an English rendering of its opening clause. Restate section 9 so that it claims only what was checked (for example, that the records give Latin incipits and descriptions and were not compared with the approved English).
- **RES-020** (advisory, research-review). Location: research/interpretations.md, Reading 2 map, Entrance antiphon row (line 303); research/source-dispositions.toml, row alphonsus-novena-of-christmas-iii (reason and missing_criteria)
  - Problem: Both places still say that the author-standing registry has no row for Alphonsus Liguori: '(support; the registry has no standing record for him)'; 'the author-standing registry has no row for him'; missing_criteria 'author-standing'. The registry now has the row alphonsus-liguori with standing 'doctor', added 2026-12-09. interpretations.md (line 54 and the note at line 781) and the scope note at lines 763-768 already record him as a Doctor (1871). The leaf's own records therefore contradict one another.
  - Required result: Remove the stale no-standing clause from the Entrance antiphon row. In the Alphonsus disposition, drop the no-row sentence and the 'author-standing' criterion, and keep the grounds that still hold: devotional application rather than exposition, uncorrected OCR of a translation, and no checked transcription, excerpt boundary or passage record.

## Observations the earlier reviews recorded, verbatim: repair only where the change is local

Repair one where the fix stays in the sentence, row or record named; do not restructure a section for it, and leave it standing, with a sentence in your result, where a repair would reopen accepted text.

- **Observation** (research-review). Location: propers/temporal/shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md row 38; study sections/concise/01-inventory.tex line 32, sections/00-opening.tex line 92, sections/05-appointed-texts.tex line 279, sections/concise/04-themes.tex line 103
  - The phrase in RES-019 comes from the shared owner's description of Sumpto pignore, which renders nearly the whole prayer. It has reached the study. The concise inventory prints ``Having received the pledge'' in quotation marks, as though it were quoted text. These belong to the owner and to the author-study and production stages. They are recorded here so that whoever repairs RES-019 can reconcile them.
- **Observation** (research-review). Location: research/scope.md section 10, row 'Bede's homily on Luke 1:26-38 in the critical numbering (STU-019)'
  - The CCSL number I.3 is correctly marked 'reported, not checked', but the secondary pages that report it are not named or registered, so a reader cannot trace the report. Name the reporting page as an unverified lead. Otherwise the study should give only Migne's I.1 and its column.
- **Observation** (research-review). Location: research/chronology-table.tex and chronology-annotations.tex, First Reading group
  - The generated passage cell prints 'First Reading: 2 Kings 7:1-5, 8b-12, 14a, 16', the Douay name, while the reader hears 2 Samuel. Only the composition row glosses it as '2 Samuel (2 Kings)'. This comes from scripts/_proper_chronology.py reader_book_names(), because the inputs declare Vulgate numbering for 2 Samuel, and tools/tests/test_proper_chronology_page.py asserts it. Research cannot change it. If a gloss on the passage cell is wanted, that decision belongs to the owner of the script and its test. It is not a research defect.
- **Observation** (research-review). Location: research/source-bindings.toml binding 125 (Honorius, In Annuntiatione)
  - The binding's context lists the sermon's figures but omits the furnace and Daniel's den, which the disposition and the OCR both have. This is minor and does not affect the negative finding: the sermon has no Rorate and no Isaiah 45:8.
- **Observation** (study-review). Location: sections/05-appointed-texts.tex lines 155-167 (note on the second reading)
  - The WEB-001 repair is checked at both loci. The note now separates Chrysostom (Hom. 27: a prayer for the weak closing an exhortation, read after 14:23, after which Paul turns to the stronger) from Aquinas (Super Rom. c. 16, l. 2: 'finit epistolam cum gratiarum actione'). It agrees with the second interpretation's account of Chrysostom at 30, lines 23-35.
- **Observation** (study-review). Location: sections/30-mystery-made-known.tex lines 159-160, 177-178, 277
  - These three in-text citations still read 'Homilies on the Gospels I.1' without the words 'in Migne's numbering' that 20, line 171, carries. The References entry gives Migne's numbering and column, so a reader can find the homily. Adding the phrase at the first citation in the second interpretation would make the form uniform, as WEB-002 has now done for Augustine.
- **Observation** (study-review). Location: sections/30-mystery-made-known.tex (whole lane); research/interpretations.md, second-lane map, solemn-blessing row
  - The research map says the second interpretation touches the optional solemn blessing lightly, but the lane never mentions it; the first and third do. The interpretations need not use every element, so this is not a defect in the study, but the record and the study disagree.
- **Observation** (study-review). Location: sections/50-comparison.tex lines 44-46
  - 'Aquinas gives both, the virgin and Judah' is accurate: the Parma XIV OCR, line 73494, reads 'Vocabit, scilicet virgo, vel vocabis tu, Juda'. The body never presents Aquinas's reading of the verb, so a reader may not see that Judah is the one addressed as 'thou'.
- **Observation** (study-review). Location: sections/05-appointed-texts.tex lines 283-289; sections/20-house-for-ever.tex lines 256-258; sections/40-dew-and-the-opened-earth.tex lines 212-213
  - 'pledge of eternal redemption' renders the Latin three words 'pignore redemptionis aeternae' literally. The rest of each description of the Prayer after Communion is in the study's own words and follows the Latin ('quanto magis ... tanto devotius'), not the approved English sentence.
- **Observation** (study-review). Location: sections/20-house-for-ever.tex lines 205-207; sections/30-mystery-made-known.tex lines 240-244
  - The Collect's 'brought ... to the glory of his Resurrection' renders 'ad resurrectionis gloriam perducamur'. An earlier review of this leaf checked and accepted it, as the leaf's evaluations record shows, and I did not raise it again.
- **Observation** (study-review). Location: research/web-artifact.json
  - The record still names the web conversion reviewed before this revision (SHA-256 740f3f4b...). The study's 05, 20, 30 and 40 have changed since then, so the canonical web edition must be regenerated and reviewed again, as WEB-001's required result says. The author's web probe converted the revised text with the repaired sentences.
- **Observation** (synthesis-review). Location: research/chronology-annotations.tex orientation rows row-cb041428b8e2c625, row-3d2f9bedb98bf9c7, row-603224fff069d58d (Communion Antiphon) and row-bd213b2de7b989f8 (Gospel); row-45ae921c730dd4db (First Reading), as rendered by generated/scriptural-date-location-page.tex
  - Passage-to-occurrence/place/date lookup on the generated table: Is 7:14b gives 'Isaiah gives the house of David a sign', Judah and Jerusalem, the Syro-Ephraimite war, B.C. 735-732, with the traditional attribution (B.C. 740-701) and the prophetic referent (Nativity, Bethlehem, c. B.C. 7-3) on separate lines; Lk 1:26-38 gives Gabriel's visit to Mary at Nazareth in Elizabeth's sixth month, with composition disputed (c. A.D. 70). Both succeed. As recorded at iteration 0 and still true, the table labels the first reading '2 Kings 7:1-5, 8b-12, 14a, 16' (Douay name) while the concise map on page 1 cites '2 Sam'; the composition row ('2 Samuel (2 Kings)') and the apparatus reconcile them. That belongs to the shared projection, not to this synthesis.
- **Observation** (synthesis-review). Location: sections/05-appointed-texts.tex lines 300-303 (Solemn Blessing note); the shared owner formulary propers/verified.md, solemn-blessing row; downstream sections/concise/01-inventory.tex lines 34-35 and sections/concise/04-themes.tex lines 106-107
  - The study and the owner row describe the second invocation (in fide stabiles, spe gaudentes, et in caritate sollicitos) as 'steady in faith, joyful in hope and active in charity'. A secondary web transcription of the 2011 approved English reads 'firm in faith, joyful in hope and active in charity': one word apart, and 'active' is that translation's choice for 'sollicitos'. This is the STU-017 pattern applied to a different prayer; research scope.md section 9 records that the approved English was not read. The concise study does not reproduce it: the inventory compresses it to 'steady faith, joyful hope and active charity', and the themes' 'eternal life when he comes again in majesty' coincides with the approved English but renders each Latin word (in secundo, cum in maiestate sua venerit, aeternae vitae). Any repair belongs to the owner record and the study first; the concise study should then follow its description.

## What the reviews should check

The reviewers should confirm each repair above against the bound sources; that
the study, the concise study and the homily describe the Solemn Blessing's
second invocation from the Latin as the owner record now does, and carry no
approved English wording of it; that the research map and scope rows named in
RES-019 and RES-020 now agree with the study and the registry; that the
generated First Reading cell prints 2 Samuel; and that no repair moved an
attribution, a quotation or a citation elsewhere. A finding the authors left
standing with a reason is the reviewer's to accept or reopen.

