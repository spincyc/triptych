# Production and review record

## Author-study, iteration 0

31 December 2026. Run f3b01cd6d389e679 of proper-study v26, seed commit
95a9f5f1a50c17fe10d058924560084694066173. Author: Claude Opus 5.6, in a Claude Code
session. No review has been made of this text.

**What was written.** The expansive study in Spanish (es-US): the opening and map of
the twelve texts; the Latin of the Missal with Torres Amat, and a description of each
oration, of the Preface, of the *Communicantes* and of the words of the Introit that are
not in the Vulgate; each text in its setting; three interpretations of the whole Mass
with their four senses; a comparison; the scope appendix and Referencias. With it,
`publication.toml`, `proper-components.toml` (synthesis and homily components declared,
not written), `format.tex`, `web-edition.toml` and `generation-metadata.tex`. The
entrypoint and the date appendix were generated from the declaration.

**Size.** About 11,200 words in the opening, settings, interpretations and comparison,
of which some 1,400 are block quotations; 1,750 in the section of appointed texts and
1,900 in the apparatus. No PDF was made, so the page count is not known.

**Bounds kept.**

- Bede gives the eighth day to both renewals, the present one and that of the
  resurrection, and the study says so in the text and in the comparison.
- The circumcision is told as the sign of God's covenant with Abraham. What it gave is
  said with Bede's exception, Aquinas's explanation, and the acts of 1201, 1439 and 1442;
  beside the last stands the Catechism (839) on God's gifts to Israel.
- The child of Isaiah 9 is told in his war first. Hezekiah is given as a serious
  explanation, then Aquinas's two reasons.
- The lament that ends Psalm 88 is told in the section on each text, once. The second
  interpretation returns to the broken promise only for what Jerome, Augustine and Lyra say.
- Orations, Preface and *Communicantes* are described, never translated. The Catechism
  is paraphrased.
- Links between texts that no named author makes are named as the study's own in the
  scope appendix.

**Quotations.** Every block quotation names a key of `renderings.toml`. A script compared
each one, and the quotations inside sentences, with the words recorded there; the Torres
Amat passages were compared with the bound chapter text.

**Reread at the source after drafting.** Athanasius I, 55; Cyril on Luke; Aquinas III, 37, 1
and *Super Hebraeos*; Bonaventure and Albert on Lk 2:21; Bernard II, III and Advent III, 4;
Bede, homily and commentary; Leo 22, 4; Bellarmine on Ps 88 and 97; Cassiodorus on Ps 88
and 97; Augustine, *In Iohannis evangelium* 17 and 24, and Ps 88; Chrysostom on John 15,
Philippians 6, Titus 5 and Hebrews 1; Gregory of Nyssa; Jerome on Titus; Cassian; Lyra;
Sicard; Irenaeus.

**Checks.** Run on this leaf alone, after the last change to the prose:
`document-types refresh --check`; the content check of `scripts/_proper_study.py` for the
research edition; the content-preflight checks, `provenance-matches-run` among them;
`check-generation-metadata`; the web conversion; `git diff --check`. All exited 0.
`tools/document-schema check --phase source` exits 2 with one error, that `synthesis.tex`
does not exist; its own stage writes it. The converted page was not inspected in a browser.

**A name left out for a check.** `spanish-verb-forms` takes the surname of the editor of
*De los nombres de Cristo* (Federico de Onís) for a verb in the *vosotros* form. The entry
in Referencias gives the series, volume and pages without him.

## Author-study, iteration 1

31 December 2026. Same run. Author: Claude Opus 5.6, in a new session that had not
written the text. It answers the first study review (four blocking findings, STU-001 to
STU-004, and eight advisory ones, STU-005 to STU-012). The three interpretations and
their order are unchanged. No review has been made of the text as repaired.

**What was changed for the blocking findings.**

- STU-001. The scope appendix says that Remigio Vilariño's Spanish of this Mass and of the
  Preface of the Nativity exists (Bilbao, 1923), is in the public domain in the United
  States, and is not reproduced. Referencias lists it. The sentence that Chrysologus does
  not speak of the circumcision was removed.
- STU-002. Florence's decree of 1442 is reported with its reason and with no limit added;
  God's gifts and call to Israel follow as a second statement (Rm 11, 28-29; Catechism 839).
  The decree of 1439 now has its "only"; Quiercy has its second half; Catechism 527 and
  1041 are reported more fully.
- STU-003. Cyril of Jerusalem quotes Tit 2, 11-13. The verses are also named for
  Augustine (Tit 2, 12-13, Lk 2, 21 and 24, Ps 88, 15), for Chrysologus (Ps 88, 12), and for
  Catechism 1041 and 1404 (Tit 2, 13).
- STU-004. Bellarmine's *fides habitualis* is faith that is held and not exercised. His
  "justice" in Ps 88, 15, a reason of Aquinas (III, 37, 1) and a sentence of Augustine on
  John were also brought closer to the Latin.

**What was changed for the advisory findings.** Aquinas cites Isaiah 9, 2 for the teaching
that came with grace. Lyra's sentence is marked as his. The study's own connections are
stated as its own. Repetitions were removed, Spanish was set beside the Latin, the counsel
on confession and the sentences on the study itself were taken out, and the four small
imprecisions were corrected.

**Size.** The eight section files have 14,741 words by `wc -w`; before the repair they had
14,737.

**Checks.** Run on this leaf after the last change. These exited 0:
`document-types refresh` and `--check`; the content check of `scripts/_proper_study.py`
for the research edition; the content-preflight checks, `provenance-matches-run` among
them; `check-generation-metadata`; the web conversion; `git diff --check`.
`check-proper-components` exits 1 and `tools/document-schema check --phase source` exits 2,
each with one error, that `synthesis.tex` does not exist; its own stage writes it. The
converted page was not inspected in a browser.

## Derive-synthesis, iteration 0

31 December 2026. Same run. Author: Claude Opus 5.6, in a new session that had not
written the expansive study. The concise study was written from the accepted expansive
study, whose sections were not changed. No review has been made of it.

**What was written.** Five components under `sections/sintesis/`: the inventory of the
twelve texts, the overview of the four senses, the themes of the Mass in their order, a
commentary that compares the three interpretations under seven questions, and the appendix
with the references. `[document.synthesis]` was added to `publication.toml`, and
`synthesis.tex` and the date page were generated from it.

**What was left out, whole.** Innocent III and Florence's decree of 1439; Quiercy, Trent and
Bellarmine on "all the ends of the earth"; Athanasius, Irenaeus, Hilary, Cassian,
Theodoret, Theophylact, Bonaventure, Gregory of Nyssa, Luis de León and Sicard; the
explanations of the shoulder in Isaiah 9, 6. Florence's decree of 1442 is reported as the
expansive study reports it, with God's gifts and call to Israel (Rm 11, 28-29).

**Where the wording differs from the expansive study.** Following the notes of its second
review, the concise study names no place for the circumcision, counts the law three times in
Lk 2, 22-24, says that three texts of the Mass name Mary, and reports Augustine's *per
speciem* (Ps 97, 3) by his own gloss, face to face. The Hebrew of Isaiah and the Greek
of Titus, from which it argues, stand in its references.

**Quotations.** Each of the eleven block quotations was compared by script with the same
quotation in the expansive study and is identical. The inline quotations were compared in
the same way. The sources were read in the bound passages for part of the reports only.

**Size.** Words without figures and commands: inventory 298, overview 239, themes 1,263,
commentary 3,428, appendix 1,148.

**Checks.** Run on this leaf. These exited 0: `document-types refresh --check`; the content
check of `scripts/_proper_study.py` for the synthesis edition; the content-preflight checks
for the synthesis edition, `provenance-matches-run` among them;
`check-generation-metadata`; `check-proper-components`; `git diff --check`.
`tools/document-schema check --phase source` exits 2 with one error, that `homily.tex` does
not exist; its own stage writes it.

**Trial print.** Three passes of pdfLaTeX, with a disposable revision stamp, gave 13 pages
and no undefined reference. The generated date table has 19 rows and runs over to a second
page, so the themes stand on pages 4 and 5 and the commentary begins on page 6. The pages were
looked at on a contact sheet of the first twelve. The web page was not converted or inspected.

## Derive-synthesis, iteration 1

31 December 2026. Same run. Author: Claude Opus 5.6, in a new session. Repair of the concise
study after its first review, which had three blocking findings and five advisory points. The
sections of the expansive study were not changed.

**The three blocking findings had one cause:** in shortening, the words on which a sentence
stood had been cut. Every quotation and report in the concise study was therefore set beside
its place in the expansive study and beside the registered passage.

- Ambrose (SYN-001): the reason to which his «por eso» answers, the frailty of flesh and
  soul, stands again before the quotation.
- Bernard in Advent (SYN-002): the text says that he takes the second verse of the
  Offertory, and the appendix lists the relation.
- Augustine on Ps 97, 3 (SYN-003): the text says that he explains the name Israel, in the
  half of the verse that the Mass omits, and gives the extension to «vieron» as the study's.

**Advisory points.** SYN-004: one sentence on the child's shoulder (Leo, Cyril of Alexandria,
Jerome) and one on the comings in Psalm 97 (Theodoret, Bellarmine). Iteration 0 had left both
out. SYN-005: Chrysostom and Cyril of Jerusalem rest on the Epistle. SYN-006: the locus I, 5
and Jerome's Latin edition for *illuxit*. SYN-007: each answer about the salvation seen is
tied to its interpretation. SYN-008: the new names of Genesis 17 and the continuation of
Hb 1, 3 are told once.

**Also corrected by the comparison.** Bernard on «llamado» explains what the angel called the
child; «Nada de esto» covers birth, circumcision and passion; Augustine, *In Ioh.* 24, 7,
comments on another sentence of Isaiah; Bernard's monks are to be circumcised in spirit; the
conditional about a prince of Judah is the expansive study's again. The list of relations
made by the authors has every one that the text reports.

**Left out to make room.** Bede on the names of Christian and saved; the promise of many nations
to Abraham (Gn 17, 4-5). The expansive study has both, and no interpretation's answer needs them.

**Size.** Counted with one script, words without figures and commands, before and after:
inventory 298 and 298, overview 239 and 239, themes 1,263 and 1,174, commentary 3,429 and
3,517, appendix 1,066 and 1,165. Before the appendix: 5,229 and 5,228. The appendix grew by the
list of relations and the new references. (The script counts the appendix otherwise than
iteration 0 did.)

**Quotations.** The eleven block quotations and the inline quotations were compared by script
with the expansive study. All are in it; the quotation of Isaiah 9, 6 in the themes is the same
text cut short, with the cut marked.

**Checks.** Run on this leaf. These exited 0: `document-types refresh`, and with `--check`; the
content check of `scripts/_proper_study.py` for the synthesis edition; the seventeen
content-preflight checks for the synthesis edition, `provenance-matches-run` among them;
`check-generation-metadata`; `check-proper-components`; `git diff --check`.
`tools/document-schema check --phase source` exits 2 with the one error that `homily.tex` does
not exist.

**Trial print.** Three passes of pdfLaTeX with a disposable revision stamp: 13 pages, no
undefined reference. The themes stand on pages 4 and 5 and the commentary begins on page 6,
because the generated date table still runs over to a second page. Pages 4 to 13 were looked at
on a small contact sheet, before the last changes of wording. The web page was not converted or
inspected.

## Author-study, iteration 2

31 December 2026. Same run. Author: Claude Opus 5.6, in a new session. The expansive study had
been accepted. A review of the concise study (SYN-009) found in it a wrong report of the Preface,
and the study was reopened for that and for what was left from its own second review. The three
interpretations, their arguments and their authors are unchanged; nothing said of Israel, the law
or the Council of Florence was touched. The concise study was not changed. No review has been
made of the text as repaired.

**The prayers and chants against the Latin.** *Per hunc* in the Preface is through God made
visible; four places said or implied that it is through our knowledge or through what we see.
Then 63 reports of the orations, the Preface, the *Communicantes* and the chants were set beside
`propers/verified.md`, each for who acts, on whom, through whom and for what. Twenty-five were
corrected, the four of *per hunc* among them. The others: God cleanses by the mysteries (Secret);
the communion makes us sharers in the remedy and is not itself called so (Postcommunion); through
Mary, not through the Church, we received the author of life, and the prayer recalls and does not
give thanks (Collect); God founded the world, not the heavens (Offertory); what is shown before
the nations is his justice (Gradual); *per mysterium*; the Saviour, where the study had put its
own thought on the Body of Christ into the *Communicantes*.

**The second review's advisory points.** STU-013: Luis de León's sentence stands before the
titles are explained. STU-014: no place for the circumcision. STU-015: the law is named three
times in Lk 2, 22-24; three of the texts proper to the day name Mary. STU-016: the two openings in
the comparison have their subject. STU-017: *per speciem* is explained by Augustine's own *facie ad
faciem*. STU-018: the editions of the Hebrew and the Greek are in Referencias, and the appendix
says that the New Testament was read in Greek.

**Also.** Bernard, *In Circumcisione* I, 3, is quoted with his limit, in spirit and not by the
letter. Referencias names the Latin of Jerome on Titus, for *illuxit*. Eleven references that were bare
numbers after another author had come between name their work again, and DH is expanded at its first
use. Besides those in the prayers, seven words that could be taken of the wrong noun were replaced.

**Added at the coordinator's request, before submission.** Reports whose work was named only
elsewhere in the section now have the work and the place beside them: Bede, Cyril and Aquinas in the
first interpretation; Bede, Albert, Augustine, Theodoret and Bellarmine in the second; Jerome,
Ambrosiaster, Aquinas, Chrysostom, Theophylact, Bellarmine, Cassiodorus and Theodoret in the third.
The comparison, which repeats what the interpretations have already placed, and the lists of the four
senses were left without places. Bernard's *Nihil horum propter se, sed omnia propter electos*
(*In Circumcisione* II, 3) is told of the birth, the circumcision and the passion, as he says it; the
Latin was read in the publisher's bilingual file, downloaded again on 31 December 2026 (SHA-256
6280f76c…, the third state that the library's record names), which is not in the library.

**The list of relations.** It now has every place in the sections where an author himself joins two
texts of this Mass, or one of them with the birth or the circumcision of Christ. Left out, because
what the author joins to the text is neither: Chrysologus (Ps 88 with Mk 6), Leo on the shoulder and
the cross, Augustine on Ps 97 and Simeon, Irenaeus on Ps 97, and the Catechism on Tit 2, 13 and the
Eucharist. The concise study's own list has Chrysologus and the Catechism.

**Left for the research owner.** `research/interpretations.md`, in the first interpretation, still
says of the Preface "by what is seen we are caught up".

**Size.** The eight section files have 15,334 words by `wc -w`; before the repair they had 14,741.

**Checks.** Run on this leaf after the last change to the sections and to the generation record.
These exited 0: `document-types refresh --check`; the content check of `scripts/_proper_study.py`
and `check-proper-components` for the research edition; the content preflight for the research
edition, and `provenance-matches-run`; `check-generation-metadata`; the web conversion;
`git diff --check`. `tools/document-schema check --phase source` exits 2 with the one error that
`homily.tex` does not exist; its own stage writes it.

**Trial print.** Four passes of pdfLaTeX with a disposable revision stamp: 32 pages, no undefined
reference, no overfull box. The pages were not looked at, and the converted page was not inspected
in a browser.

## Derive-synthesis, iteration 2

31 December 2026. Same run. Author: Claude Opus 5.6, in a new session. Repair of the concise
study after its second review (two blocking findings, SYN-009 and SYN-010, and five advisory
points, SYN-011 to SYN-015), once the expansive study had been corrected and accepted again. The
sections of the expansive study were not changed. No review has been made of the text as repaired.

**Prayers and chants against the Latin (SYN-009).** The Preface is now reported by *per hunc*:
through God, who has let himself be seen. Thirty-eight reports of the orations, the Preface, the
*Communicantes* and the chants were set beside `propers/verified.md` and beside the expansive
study, and thirteen were corrected, the Preface among them. The others: Mary intercedes for us,
and through her, by name, we received the author of life (Collect); the prayer recalls God's gifts
and does not give thanks; what is shown before the nations is God's justice, and what they see is
his salvation (Gradual); the Secret has two petitions; light shone by the mystery of the Word made
flesh; the communion cleanses us and gives us a share in the remedy (Postcommunion).

**Three passages that stopped at a name (SYN-010).** The rule on the shoulder: Leo's reason, the
cross that was to become the sceptre of Christ's power, joined to the passion just spoken of, and
Cyril of Alexandria's preference; Jerome, who leaves the choice open, was left out. Psalm 97: it
ends with the Lord who comes to judge, Bellarmine hears both comings in it, and the Mass sings its
first verses; Theodoret, who hears more of the first, was left out. The throne: the conclusion is
the expansive study's own and is said in the study's voice, after Bellarmine.

**Advisory points.** SYN-011: fourteen references name their work again after another author; DH is
expanded at its first use. SYN-012: the two words, and with them five others that could be
taken of the wrong noun. SYN-013: three of the texts proper to the day name Mary. SYN-014: the two
sentences speak from within. SYN-015: what was listed and not used went first: two of Aquinas's
motives, Albert on *vocatum est*, the naming of children at circumcision, those to whom justice is
owed, and Jerome's *illuxit*.

**From the expansive study's last review.** Cyril of Jerusalem explains the Creed and cites Titus as
a proof. The other four places (Luis de León, Augustine on Ps 97, 3, Bede's *vetustatem*, Cassian's
*ortum*) are not in the concise study, or not in the form criticised.

**The list of relations** follows the rule of the expansive study: an author himself joins two texts
of this Mass, or one of them with the birth or the circumcision of Christ. Added, for what the
commentary reports: Bernard and Leo on the circumcision and the lowliness of the birth, Bernard on
the messenger and the name received in spirit, Cyril of Jerusalem on the Epistle and the birth.
Removed: Chrysologus and the Catechism, by the rule, and Albert, who is no longer cited. Albert and
Theodoret are also out of the references.

**Left untouched.** What is said of Israel, of the law and of the Council of Florence. Five passages
of the commentary (Florence with Rm 11; Lyra on the Jewish teachers; the explanation from Hezekiah;
Augustine on those under the law; Ambrose on the old law) were compared by script with the earlier
text and are the same. One phrase of the themes changed, as a
report of the Gradual: the nations see "the salvation of a God who keeps what he promised to Israel",
as in the expansive study.

**Size.** One script, words without figures and commands, before and after: inventory 298 and 308,
overview 239 and 239, themes 1,177 and 1,177, commentary 3,554 and 3,542, appendix 1,207 and 1,183.
Before the appendix: 5,268 and 5,266. The script counts a little otherwise than that of iteration 1.

**Quotations.** The eleven block quotations and the inline quotations were compared by script with
the expansive study. All are in it, but for the quotation of Isaiah 9, 6 in the themes, which is the
same text cut short with the cut marked, and the single word «quizá», from the quotation that follows
it. Read again in the registered passages: Leo 59, 4; Cyril of Alexandria on Isaiah 9, 6; Aquinas
III, 37, 1 with ad 1; Theodoret's and Bellarmine's arguments of Psalm 97; Bellarmine on Ps 88, 4-5;
Cyril of Jerusalem XV, 1-2. The other reports were compared with the expansive study only.

**Checks.** Run on this leaf after the last change to the sections and to the generation record. These
exited 0: `document-types refresh --check`; the content check of `scripts/_proper_study.py` for the
synthesis edition; the seventeen content-preflight checks for the synthesis edition,
`provenance-matches-run` among them; `check-generation-metadata`; `check-proper-components`;
`git diff --check`.

**Trial print.** Four passes of pdfLaTeX with a disposable revision stamp: 13 pages, as before, no
undefined reference, no overfull box. The inventory and the senses stand on page 1, the dates on 2-3,
the themes on 4-5 and the commentary from 6. Ten pages of a print made before the last small
corrections were looked at on a contact sheet at low resolution; the themes and the commentary were
read through in the text of a later print, and one sentence, which opened on a psalm not named, was
mended after that reading. The web page was not converted or inspected.

## Derive-homily, iteration 0

31 December 2026. Same run. Author: Claude Opus 5.6, in a new session that had written neither
study. The two accepted studies and the research records, this one apart, were not changed. No
review has been made of the homily.

**What was written.** The spoken homily and its terminal note under `sections/homilia/`, and
`[document.homily]` in `publication.toml`, from which `homily.tex` was generated.

**What it teaches.** Jesus, who had no sin, received circumcision for us, and what that sign
announced we receive in baptism. The question is asked aloud after the sign has been explained
(what need had Jesus of it, if he had no sin?) and answered in the same words in the next
paragraph, once Bernard's reasons for the child's innocence have been given. The matter is that of
the first interpretation. From the second come the name of Jesus and the name of Christian; from
the third, grace as the teacher of a life lived while we wait. The step from the sign to baptism is
reasoned aloud from the Epistle (Tit 2, 14): Christ gave himself to have a people that is clean and
is his own; the sign was a remedy for sin and the mark of the covenant; baptism cleanses and makes
us God's people.

**What the text changes for the listener, and the detail that does it.** The one verse of the
Gospel gives a rite that Bede calls a remedy for sin to the child who in the same sentence is
named Saviour. Someone who hears in it only an old custom learns that it was done for him, and that
he has received what it stood for. With another Gospel the argument would fall.

**Israel and the law.** The sign is told as God's covenant with Abraham, kept by Mary and Joseph.
Bede's remedy is given with his exception in the next sentence. Florence (DH 1348) is reported
with its reason only, and Rm 11, 28-29 follows at once. Bernard III, 4 is not used.

**Prayers and chants against the Latin.** Introit, *nobis*, twice; Collect, *per quam … auctorem
vitae suscipere* and *pro nobis intercedere sentiamus*; Gradual, *omnes fines terrae*; Secret,
*caelestibus nos munda mysteriis*; Preface, *per incarnati Verbi mysterium*, *mentis nostrae oculis*
and *per hunc*; Postcommunion, *purget a crimine* and, with the Virgin's intercession, *caelestis
remedii … consortes*. Each report was set beside `propers/verified.md`. The Alleluia, the Offertory,
the *Communicantes* and the Communion are not named in the speech.

**Sources read again for it.** Bernard, *In Circumcisione* I, 1-5, II, 3 and III, 3-4; Bede,
*Homiliae* I, 10 and the commentary on Lk 2, 21; Cyril of Alexandria on Lk 2, 21. The other authors
in the note are reported from the accepted studies. One quotation, six words of Bernard (I, 1).

**The practice.** To write the day of each person's baptism on the new year's calendar. It rests on
the day on which Jesus received the sign and his name. The endings of the Spanish homilies of the
1962 Vigil, the Night, the Dawn, the Holy Family and Mary in this tree were read: they ask for a
call or an open door, for help with another's burden, for the Gospel told at home, for the names of
the family at the offertory, and for a blessing of the children. None asks for this.

**Places that the last study reviews named.** None of the ten is taken over as it stood.

**Size.** 1,422 spoken words by whitespace count; 10.5 minutes at 135 words a minute, by reckoning
and not by a timed reading. It was read through silently for sense, not aloud.

**Checks.** Run on this leaf after the last change to the homily, its note, `publication.toml` and the
generation record. These exited 0: `document-types refresh --check`; the content check of
`scripts/_proper_study.py` for the homily edition; the seventeen content-preflight checks for the
homily edition, `provenance-matches-run` among them; `check-generation-metadata`;
`check-proper-components` for the homily edition; `tools/document-schema check --phase source`, with
this leaf as its scope; `git diff --check`.

**Trial print.** Four passes of pdfLaTeX with a disposable revision stamp: 4 pages, no undefined
reference, no overfull box. The pages of an earlier print, before the last changes of wording, were
looked at on a contact sheet at low resolution. The web page was not converted or inspected.

## Derive-homily, iteration 1

31 December 2026. Same run. Author: Claude Opus 5.6, in a new session. Repair of the homily after
its first review (four blocking findings, HOM-001 to HOM-004, and three advisory points, HOM-005 to
HOM-007). The two studies and the other research records were not changed. No review has been made of
the text as repaired.

**What Bernard says (HOM-001, HOM-002).** He is now reported with his own verb and reason: rightly is
the child called Saviour when he is circumcised, because from then on he began to work our salvation
by shedding his blood for us (*In Circumcisione* II, 3). He does not say that the name was given then,
and the speech no longer says that he does. His two proofs of the child's innocence are told as his
and as proofs: the age shows that he had committed no sin; the Father, who is God, and the mother, who
is a virgin, that he had inherited none (I, 1). His question about the physician is a question in the
speech too, in indirect speech, so that the speech holds no quotation that depends on marks nobody
hears. In the comparison of the head and the arm the order is his: the body was sick, and the head was
treated (III, 3).

**The old remedy (HOM-004).** Beside the remedy the speech now says that the healing came already from
Christ, not yet born, and was received through faith in him; that heaven was still closed follows at
once. The sentence on faith is in the preacher's voice. Its places are in the note: Bede's commentary
on Lk 2, 21, not his homily; Aquinas III, 70, 4; Florence, DH 1310. What is said of Israel, of the law
and of the decree of 1442 is as it was.

**Baptism and the Preface (HOM-003).** The passage opens on what people do see, the water, the white
garment, the candle and much else, and says of the eighth day that a child and his naming could be
seen, and not that he was the Son of God. The thought from the Preface stands.

**The chants and prayers (HOM-006).** Introit, Gradual, Preface, Secret and Postcommunion are named
and not explained.

**The last third (HOM-007).** The order is now: the grace of baptism, the new year, sin after baptism
and confession, the altar and Communion, the day of baptism and the calendar, the day without end.
Each part begins from what was said before it. Confession is no longer a second errand with its
instructions: it stands between sin after baptism and Communion. The one thing to do is the calendar.
The unbaptized are addressed where the call of all peoples is spoken of, and no longer between the
practice and the end. The flesh taken from Mary and the Collect left the passage on the first blood,
which now goes straight to the cross; the Collect is no longer used in the speech, and Mary is named in
the Gospel, in Bernard's proof and in the Postcommunion.

**References (HOM-005).** *For us* is in II, 3 and III, 4; the entry for Bernard has III, 3-4. Aquinas
III, 70, 4 and the decree of 1439 were added. Of I, 5 the note now says that Bernard speaks of the
monk who confesses his faults to his superiors, which is what he does there.

**Sources read again for it.** Bernard, *In Circumcisione* I and II whole and III, 1-5 in the Spanish
text, with the Latin of II, 2-3 and III, 3; Bede, *Homiliae* I, 10 and the commentary on Lk 2, 21 up to
the sentence on faith; Cyril of Alexandria on Lk 2, 21 in Greek; Aquinas III, 37, 1 ad 1, III, 37, 2 ad
3 and III, 70, 4; Aquinas on Tit 2, 11-13; Florence, DH 1310 and 1348; Leo 22, 4; Augustine, *In
Iohannis evangelium* 30, on the rite. Every sentence of the speech that reports an author, and every
report of a prayer or chant, was set beside its source. The Catechism was not read again.

**Size.** 1,422 spoken words by whitespace count, the same number as before by chance; 10.5 minutes at
135 words a minute, by reckoning and not by a timed reading. It was read through silently from
beginning to end, not aloud.

**Checks.** Run on this leaf after the last change to the homily, its note and the generation record.
These exited 0: `document-types refresh --check`; the content check of `scripts/_proper_study.py` for the
homily edition; the seventeen content-preflight checks for the homily edition, `provenance-matches-run`
among them; `check-generation-metadata`; `check-proper-components` for the homily edition;
`tools/document-schema check --phase source`, with this leaf as its scope; `git diff --check`.

**Trial print.** Four passes of pdfLaTeX with a disposable revision stamp: 4 pages, no undefined
reference, no overfull box. The pages were looked at on a contact sheet at low resolution. The web page
was not converted or inspected.

## Author-study, iteration 3

31 December 2026. Same run. Author: Claude Opus 5.6, in a session that had already worked on both
studies. After the homily was accepted, an independent reader set the two studies beside their
sources and listed nineteen points. They were tested at the source before anything was changed, with
the advisory points of the last two reviews (STU-019 to STU-023, SYN-016 to SYN-020). The corrections to
both studies were committed (3db558795e) before this stage opened; the change made the study's accepted
review out of date (STALE-STUDY-REVIEW), and the study returned here. The reader then read the
changed sentences, found nothing false in them, and left five more points; those on the expansive study are
settled below. The three interpretations, their order and their authors are unchanged. What is said of
Israel is unchanged. The new formal review has not been made.

**Who says what, and of which words.** Cyril of Jerusalem explains the Creed, Chrysostom the
Epistle. The sentence in Luis de León's Spanish is Bernard's (*In Circumcisione* II, 5), and is so
labelled; the appendix names Luis only as its translator. Gregory of Nyssa explains why Moses calls
"angel" the one who says "I am", then speaks of Isaiah, and draws the conclusion himself. Chrysostom
answers those who made the Son a lesser God, first from Titus and then from Isaiah. Aquinas says that
"Saviour" is what the name of Jesus means at Tit 2, 13, not at 2, 11. Augustine finds two times in Ps 88,
15, now and the last day, and not two comings. Bernard says that the child is rightly called Saviour
when he is circumcised, because he then begins to shed his blood for us.

**Other corrections.** Circumcision is introduced as the sign of the covenant with Abraham, and, for
Bede, also a remedy. The comparison names the real dispute on Psalm 97, who "all the ends of the earth"
are. Jerome gives two explanations of the shoulder and leaves the choice open. The Collect asks that we may feel
Mary's intercession (*sentiamus*). Florence's words on the sacraments are placed in the decree of 1439.
Three of the study's own renderings were brought closer to the Latin: Bede on Lk 2, 21, Cassian on
*apparuit*, the homily on Psalm 97. The four senses are explained in one sentence before their first
list. Small imprecisions and unclear nouns were mended.

**Added.** Aquinas, III, 37, 2, ad 1 and ad 2: why Isaiah's Emmanuel does not contradict the name of
Jesus, and in what sense a name that others had borne is new.

**Not changed.** The table of dates, which is generated from the shared record. SYN-019, which would
lengthen the concise study.

**Left for the research owner.** In `renderings.toml` the notes of `beda-lc-2-21-renovar`,
`casiano-apparuit` and `jeronimo-sal-97-jesus` still give the earlier Spanish.

**Size.** The eight section files have 15,619 words by `wc -w`; before these corrections they had
15,334.

**Checks.** Run on this leaf after the last change to the sections and to the generation record. These
exited 0: `document-types refresh --check`; the content check of `scripts/_proper_study.py` and
`check-proper-components` for the research edition; the content preflight for the research edition, and
`provenance-matches-run`; `check-generation-metadata`; `tools/document-schema check --phase source`;
the web conversion; `git diff --check`.

**Trial print.** Four passes of pdfLaTeX with a disposable revision stamp: 32 pages, no undefined
reference, no overfull box. The pages were not looked at, and the converted page was not inspected in a
browser.

## Research, iteration 0 (proper-study v27)

1 January 2027. Run b3a8d52bffb223d5, seed commit 014e4355746ed22a6ec6316eb5a62392d1f036ac. Author: Claude Opus
5.6 (`claude-opus-5-6`), reasoning effort high, in a Claude Code harness subagent whose session was continued once from
a summary. No review has been made of these records.

**Written new.** `research/source-pack.toml`: 106 passages, 96 with their words and ten of the Catechism withheld. A
script cut the words out of the library's texts; the Septuagint, the Hebrew and the Greek of Titus were set by hand
from the verse texts. The Spanish of the Latin, Greek and Hebrew was made here from those words.

**Rewritten, shorter.** By `wc -w`: `context.md`, 5,245 words to 997; `scope.md`, 11,388 to 2,123; `interpretations.md`,
12,884 to 2,495. The three interpretations and their keys are unchanged. In the second, Albert carries, and Leo, Bede,
Cyril and Bellarmine support.

**Corrected.** In `renderings.toml`, the notes of `beda-lc-2-21-renovar`, `casiano-apparuit`, `jeronimo-sal-97-jesus`,
`luis-de-leon-jesus-todos`, `belarmino-sal-88-15`, `agustin-sal-97-todos` and `agustin-sal-97-fe-y-vision`. The readers'
points in the handoff were tested at their sources; `scope.md` 4 says what became of each. `review-dependencies.toml` was
trimmed from 33 files to 11, and its statement on the chronology corrected.

**Left as it was.** `propers/verified.md`, `main.tex`, the sections, and the two records of bindings and dispositions.
Many bindings are of passages that the pack does not use; `scope.md` 8 names them by author and work. Some reasons in the
dispositions still name sections of the longer records.

**Limits.** The orations, the Preface and the rubrics were not read again on page images in this stage: that reading is
of 31 December 2026. Nor were the searches of the library repeated. The translations have had no second reader.

## Source-registration, iteration 0 (proper-study v27)

1 January 2027. Run b3a8d52bffb223d5. Author: Claude Opus 5.6 (`claude-opus-5-6`), reasoning effort high, in a Claude
Code harness subagent.

**Nothing new was registered.** Every source of the 106 passages, of `renderings.toml` and of the appointed texts already
had a record and a binding. The credits that the licensed texts need are in `THIRD_PARTY.md`.

**The pack against the sources.** A script looked for each quoted clause, accents included, in the text of the passage
record that its `source_id` names, and found all of them there; the tracked files have their registered hashes. The
Septuagint, the Hebrew (without its accents) and the Greek of Titus were compared with the verse texts, and the twelve
Catechism numbers were found in the Holy See's pages fetched by the research stage. No `source_id`, locus or word of the
pack was changed. This compares the pack with the library's texts, not with page images.

**Bindings.** Still 294, in the same order. Roles now follow the pack: 57 authors who were read and are not in it went
from `direct-witness` to `context`, and three who are in it (Bernard on *Missus est*, Cassian II.4, Cassiodorus on Ps
97:3) the other way. The Missal and its passages are `official-control`. Catechism 1385 was missing from the loci of its
page. Contexts that named sections of the longer scope record, or called an unused passage a support, were corrected. The
two headers were rewritten shorter.

**Dispositions.** One row for each binding: 210 admitted, 20 deferred, 64 not commentary, as before. Digests were brought
up to date. No commentary passage was newly admitted.

**Limits.** The unused bindings were not read again. Whether the pack's Spanish is a true translation was not judged
here.

## Research, iteration 1 (proper-study v27)

1 January 2027. Run b3a8d52bffb223d5. Author: Claude Opus 5.6 (`claude-opus-5-6`), reasoning effort high, in a Claude
Code harness subagent. It repairs the five blocking findings of the first research review, and its four advisories.

**The name (RES-01).** Albert says that the Father gave it from eternity; Bernard, that it is the Son's from eternity and
by nature, set on him by no creature. `interpretations.md` gives each his own clause in both places, and the pack now
has Albert's sentence on eternity.

**Aquinas on Titus (RES-02).** The pack and the plan say only that he quotes Is 52:10, whose words are nearly those of
Ps 97:3. No dependence is named.

**Chrysostom on John 1:18 (RES-03).** His two sentences are given whole, with their Spanish. The reason for the title is
the clearer teaching; the words of Heb 1 belong to the exhortation that follows.

**The Church's teaching in Spanish (RES-04).** `scope.md` 3 says which texts have the Holy See's Spanish and where it was
looked for. *Quas primas* is now cited from it and paraphrased, since its page is restricted; Quiercy's first clause and
the clauses of Chalcedon have the Catechism's words. Innocent III, Florence and Trent keep a translation made here. The
clauses of Chalcedon were cut to those needed, and the one on the single person was added.

**Bernard's use of the title (RES-05).** The false limit is struck. The two other places were read in the Spanish text and
are named.

**Advisories.** Augustine's words on the vision to come, and Bede's sentence on the day of the circumcision, are now in
the pack; Ambrose's restriction is in its limits. In `renderings.toml` five places were corrected: a reference in the
header, and the notes of `tomas-is-9-6-ezequias`, `agustin-sal-97-fe-y-vision`, `crisostomo-jn-15-mensajero` and the row
on Ambrose, *De fide* III.8. `context.md` gives the calendar's own words.

**Bindings.** The review asked for the encyclical's Spanish to be bound, and the registration stage is not run when no
finding is addressed to it. So this stage added that binding and its disposition (now 295), put n. 467 among the loci of
its page, and adjusted the contexts of the two pages of the Catechism that the pack quotes.

**Length,** by `wc -w`: `interpretations.md` 2,499, `scope.md` 2,441, `context.md` 1,000.

**Limits.** "Not found" is said of the Holy See's pages named in `scope.md` 3 and of a web search, not of its whole site.
The new Spanish has had no second reader. The sections were not touched: they are older than this pack.
