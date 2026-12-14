# Editorial Standard

## Governing priorities

Triptych is a source-first library of Catholic study documents. Apply these priorities in order:

1. identify the work, reader, governing authority, edition, locale, jurisdiction, and applicable profile;
2. verify the evidence needed for each consequential claim and preserve disagreement or uncertainty;
3. write the subject, argument, narrative, prayer, or usable guide before editorial apparatus;
4. move work-wide bounds, methods, and qualifications to terminal appendices while keeping claim-local caveats beside their claims;
5. audit rights, provenance, metadata, and semantic structure before source or web release; review the actual rendering when issuing a print edition.

A genre profile may add stricter requirements but may not weaken this standard. Profiles are delta specifications: do not import another genre's template, repeat universal rules, or substitute layout conventions for source judgment. Define or revise a profile before multiplying a repeatable series for which none fits.

`guidance/document-schemas.md` maps each genre to its source roles and
editions, declared in or derived from `publication.toml`. Those checks establish structure,
not theological fidelity, evidence sufficiency, or visual approval. Source and
evidence review identifies the exact canonical inputs. A print-template review
and an inspection receipt identify separate facts about a particular rendering.
Normal source/web release requires no generated PDF or comparison with old PDF
bytes. A print request retains every exact pagination, duplex, paired-page,
and physical-use rule in its profile.

These publications aid study, prayerful understanding, and responsible research. They are not official liturgical books, critical editions, catechisms, magisterial acts, canonical opinions, or substitutes for competent pastoral or legal advice.

## No side in what is described

The library documents what was and what is. Where the Church has spoken, the act
stands as it stands: this project records it, dates it, cites it, and does not
grade it. It carries no position on whether a reform was an improvement, whether
one recension is preferable to another, or which of two lawful uses a reader
should prefer — and it does not arrive at one by implication, through the order
things are listed in, the adjectives attached to them, or the terms chosen to
name them.

This is a constraint on the writing, not a reticence about the facts. Say plainly
what a revision changed, what it removed, what it left, and what was said about
it at the time, with the sources. A reader who wants to judge is owed the
evidence to judge with; they are not owed our judgement wearing the costume of a
finding.

What the rule constrains is comparison: between rites, recensions, editions,
uses, and reforms, where the library takes no position on which is better. It
is not a posture of neutrality toward the Catholic reading of Scripture, and it
never asks a writer to stand outside the tradition to describe it. The next
section owns that question.

Three practical consequences, each of which has already decided a question here:

- **Naming is where partisanship enters first.** Terms in live polemical use —
  "Novus Ordo", "Traditional Latin Mass", "Extraordinary Form", "Ordinary Form" —
  are not used to label a thing in the apparatus, because a control a reader
  cannot argue with should not take a side. Name a book by its own title and
  date: "1962 Missal", "Postconciliar Missal".

  The rule governs what the apparatus **calls** a thing: headings, titles,
  labels, controls, and prose in our own voice. It does not forbid *reporting*
  that a term is in use — "these books are widely called the *Novus Ordo*" is
  documenting what is, which the paragraph above requires. Two `library/` pages
  carried the polemical terms as their headings while the portal that links them
  already used the neutral names; on 2026-08-01 the headings were corrected to
  match the portal and each page now names the common term once as usage.

  **Their filenames were not changed, and that is the rule's limit.**
  `library/novus-ordo-liturgy.md` and `library/traditional-latin-mass.md` are
  published URLs, bound by hash into the release record and named by some thirty
  publication records. A path already published is a reference other people
  hold, and breaking it to satisfy a naming rule trades a label nobody misreads
  for a 404 — which this repository did to Catena Omnia the same day and had to
  undo. A path is not a claim; a heading is. Rename the heading.
- **A structural choice is not an editorial one.** The pre-1955 book is the base
  of `recensions.md` because it came first and a descendant cannot derive its
  ancestor. That is chronology, and it implies nothing about merit.
- **Where the sources disagree, carry the disagreement.** Preserving it is
  already required above; the point here is that a dispute is not resolved by
  choosing the side the writer finds congenial and omitting the other.

Public-alpha publication has six concerns: source integrity, rights and lawful
distribution, safety, reproducibility and source/reader identity, mechanical
validity, and basic visual usability on the released surface. A publication that satisfies those
concerns may enter the alpha without a specialist, clerical, intended-reader,
physical-use, or ecclesiastical review process. Do not create deferred gates,
pending-review placeholders, or repeated qualifications for reviews that are
not part of the current workflow. Any future external-review system is a
separate project and confers no status until that system is deliberately
defined and a completed event is recorded.

## Speaking from within the tradition

Scripture, liturgy, doctrine, patristic reception, typology, and saintly
interpretation are presented from within the Catholic tradition that produced
them, not from a stance outside it. The governing voice is Catholic,
affirmative, tradition-inhabiting, source-disciplined, and historically
responsible: it explains an inherited reading in the theological grammar that
reading uses, and attributes it to the witness who taught it. Modern
skepticism is not the neutral default that a theological claim must be
translated into before it can be written down.

Write "The Fathers read", "Augustine identifies", "the liturgy presents", "the
Church receives", "the traditional reading sees", "the typology joins", with
source attribution where the claim needs it. Do not write "later Christians
believed", "a devotional reading might see", "the Fathers understandably
interpreted", "although tradition claimed", "the Church came to read this as",
or "from a modern perspective this is problematic" where straightforward
attribution says the same thing. Those forms hold an inherited interpretation
at arm's length by their grammar, whatever the sentence goes on to concede.
Do not apologise for typology, doctrine, sacramental interpretation, or
saintly reception merely because they are theological.

State a teaching at its degree of determination and move on. The verb carries
the degree: "the Church confesses", "the council defines", "Scripture
teaches", "the Fathers commonly hold", "Aquinas determines", "it is piously
believed". A profile's grading apparatus, where it has one, carries the
grade. One compact clause is the most a body paragraph spends on authority.

Do not write sentences about what an act is not or what the Church has not
decided: "not a definition", "defines nothing", "adds no grade", "no
magisterial act addresses", "carries weight only by", "left to theology".
Name an act's kind once, where it is introduced, and then state what it
teaches. Where silence would mislead because the Church has left a question
open, say so once, at that claim, and give the positions the Fathers and
Doctors actually hold.

Let the Fathers, Doctors, and saints speak at length. A major witness receives
its own exposition, covering its argument, exegesis, and images, with focused
quotations at identified loci rather than a citation list. Relate hagiography,
devotional tradition, and approved private revelation as the Church receives
them, without debunking: "tradition relates", "Teresa records". State their
status once, where they are introduced. Do not stage a skeptic's objection
the reader did not bring merely to answer it.

Four subtler habits still pull a draft outside the tradition even when the
obvious hedging verbs are gone:

- **Hostile-seminar and skeptical-prosecution frames.** Do not build a chapter
  around staged modern critics, "intelligent opponents", or "hostile-reader
  tests" the reader did not bring, and do not flatter laboratory instruments or
  modern scientism before confessing God. Answer real difficulties honestly
  from inside the faith, not from a defense dock.
- **External third-person institutional voice.** Do not narrate the Church from
  across the street — "Catholic theology teaches", "Catholic faith refuses",
  "the Thomist holds", "for the Catholic intelligence" — where natural insider
  prose says "the Church teaches", "we confess", "St.\ Thomas shows".
- **Modern scolding of saints and arm's-length hagiography sneers.** State a
  saint's human limits or a legend's late date plainly and respectfully; do not
  lecture Fathers from a modern podium or dismiss pious memory as "dramatic
  embroideries" or "legendary varnish".
- **Defensive profile-guardrail leaks.** Never paste an internal profile
  guardrail verbatim into body prose as a nervous caveat (for example,
  interrupting a meditation to remind the reader that two Gospels use different
  Greek verbs, or opening doctrinal chapters with a roll call of what the dogma
  is *not*).

These rules were first set for the Claude angelology on 30 September 2026.
On 16 October 2026 the maintainer extended them to all faith and theology
work, after a series of essays on the last things had organised itself around
what was not defined
(`src/claude/articles/faith/four-last-things-shared/cold-review-2026-10-16.md`).
On 28 November 2026 a corpus-wide cold review of all twenty-seven Gemini
publications found those four subtler failures recurring across articles,
biographies, handbooks, treatises, propers, and dictionaries despite literal
avoidance of the banned verbs above, and these rules were tightened accordingly.

Three things this rule does not touch, each of them already required by the
evidence standard below:

- **Historical-critical fact.** Modern critical judgement may qualify
  authorship, dating, textual history, historical setting, manuscript
  evidence, and any other factual claim; where a profile requires both a
  traditional attribution and a modern critical horizon, report both
  accurately and tersely. What it may not become is the hermeneutical judge of
  Catholic theological interpretation. A date is a fact about a text, not a
  verdict on how the Church reads it.
- **Genuine disagreement.** Where Catholic or historical sources actually
  disagree, the disagreement is reported and attributed to the sources that
  hold it. Unanimity is never manufactured, and a dispute is not resolved by
  omitting the inconvenient side.
- **Cultural afterlife.** Secular, ironic, political, literary, hostile, or
  contesting reuse of scriptural wording is a historical fact about that
  wording, and belongs wherever a profile provides for it. It is documented
  rather than purged for being secular, and it is not the governing
  interpretive voice of the work.

When a sentence is doubtful, look at its grammatical subject. A qualifying
sentence is legitimate when its subject is a source, a text, a witness, or a
fact: "Augustine's lemma is not the chant's", "the psalm's modern critical
date is later than the traditional one", "Theodoret answers differently".
The same sentence is the defect when its subject is the guide, the reading, or
an evidence class: "this guide does not press the typology", "the reading is
documented reception, not a replacement for the literal sense". The first
tells the reader something about the material; the second tells the reader
something about the writer. A text made the subject still takes only the verbs
of what a text does; [Say what the texts say, plainly](#say-what-the-texts-say-plainly)
owns that boundary.

## Reader-first structure

After a title page and table of contents, if used, begin with substantive content. Do not make readers cross an evidence key, scope statement, chronology, terminology boundary, legal-assumptions block, or review disclaimer to reach the work.

Put work-wide controls in a terminal `Scope and Qualifications` appendix or the profile's equivalent. It owns:

- coverage, corpus, completeness, period, date, geography, language, rite, edition, jurisdiction, and as-of bounds;
- global terminology, evidence classes, method, source hierarchy, legal assumptions, and unresolved questions;
- global translation, rights, currentness, review, and use qualifications; and
- an orientation timeline when its chief purpose is to bound or navigate rather than advance the account.

Keep that appendix concise and linked from the contents. References contain bibliography and source-local role or rights notes, not a second statement of the global method. Generation metadata is the final content block, after references, and no exposition follows it. The common legal notice is a subordinate final-page colophon, not exposition, an appendix, or a separate section.

A work states its present scope, completion limits, review facts, and
non-approval or reliance qualifications directly in that terminal appendix.
Internal release and distribution states such as `alpha`, `hold`, `review`,
and `published` are not reader-facing content: do not print them on title
pages, in running matter, in explanatory prose, in catalogs, or in web-edition
banners. Production review uses the same reader-facing composition intended
for publication, without a temporary status mark that must later be removed.

A thesis or governing question is substantive and may open the body directly as
prose. Its substance does not authorize a reader-facing rhetorical or editorial
wrapper around it. Do not title a heading or box, introduce a run-in label, or
name a table heading `Governing thesis`, `Thesis`, `Key takeaway`, `Argument
map`, `Reading order`, or an equivalent description of the writing's own
rhetorical machinery. Begin with the thesis, argument, or sequence itself.
This is a categorical structural rule: one such meta-label is a defect. It is
not the recurrence test for process narration below. Labels that convey
authority, attribution, safety, contrast, accessibility, or a profile-mandated
stable semantic field remain permitted because they tell the reader what the
material is, not how the editor has packaged the argument.

Operational facts needed at the point of use—such as the selected liturgical
branch, recitation order, or applicable rule—stay there. Safety warnings and
legally necessary notices remain immediately visible wherever delayed notice
could expose a reader to harm or materially misstate the law; this
terminal-apparatus rule never displaces them. A one-line title-page
non-authority warning is permitted only for immediate reliance risk and must
point to the terminal appendix rather than repeat it.

The appendix never absorbs a qualification that changes a particular claim. Keep disputed attribution, material uncertainty, branch dependence, jurisdictional difference, source status, and other local limits beside the affected claim.

## State the finding, not the process that produced it

Reader-facing prose presents conclusions, arguments, interpretations,
evidence, and the qualifications a claim needs in order to be accurate. It
does not narrate the editorial principles behind those conclusions, the
methodological restraint exercised, the reason one emphasis was preferred to
another, the internal decision rules followed, the research process
undertaken, the interpretive policy applied, the boundaries of the production
workflow, or why the writer is entitled to make the claim at all.

Write "The Introit sings the angels' acclamation of the slain Lamb" and
"Augustine reads the psalm as the cry of the pilgrim Church". Do not write "It
is important to distinguish", "The guiding principle here is",
"Methodologically, this section", "We have chosen to emphasize", or "This
interpretation should be approached cautiously because", unless a local
qualification is genuinely required to make the claim accurate.

The carve-out is the paragraph above: a qualification that materially changes
the truth of a local claim stays beside that claim, briefly. Everything else —
method, search bounds, evidence classes, corpora checked, negative results,
and the reasoning that produced an editorial judgement — belongs in the
terminal apparatus and in the profile's audit records. A work whose prose
repeatedly explains its own caution machinery has moved the appendix into the
body.

That recurrence threshold judges process prose: an evaluator distinguishes a
habit of self-narration from a necessary claim-local qualification in context.
It does not soften the categorical structural rule above. A single forbidden
rhetorical meta-label in a heading, box title, run-in label, or table heading
is enough to fail the work even when no process sentence recurs.

Naming the discipline is itself the defect. Prose that says a difference was
retained rather than silently harmonised, that a negative result is bounded
and correctable, that a reading is documented reception rather than a
replacement for the literal sense, or that an observation does not prove a
compiler's intention, is narrating compliance where it should simply be
compliant. Carry the difference and attribute it; state the negative result;
attribute the reception; claim no intention. A constraint on what may be
asserted is satisfied by not asserting it, never by disclaiming it in the
reader's hearing.

The desired movement is research thoroughly, qualify internally, and then
state the resulting conclusion directly. It is never research less and assert
more: this rule governs how a finding is written, and weakens no requirement
about how it was found.

### A screen finds some of this, and judgement is still yours

`tools/tpt check-content-preflight --check house-voice` reads a proper leaf's
reader-facing sections and refuses the forms of this defect that are lexically
marked: retrieval mechanics and checksums in the body, the guide's own pages
and apparatus as a grammatical subject, the source library or this repository
as one, a count labelled rather than stated, and the harmonisation and
evidence-class disclaimers this section names. Since 16 October 2026 it also
refuses the forms the Claude postconciliar Twenty-ninth Sunday study review
found and the screen then passed:
- the editor's synthesis labelled in the body ("the join is the editor's",
  "the editor joins them");
- the reading as the subject of its own restraint ("the interpretation does
  not…");
- a negative result told as its search ("No commentary on it was found",
  "consulted for this study");
- a claim disclaimed rather than left unmade ("nothing is claimed here", a
  compiler's intention disclaimed).

A negative stated with the evidence's own verb ("No commentary on the Collect
survives") is the result, and stands. The screen masks what the rule protects —
`References`, `Appendix: Scope and Qualifications`, the page-2 sheet, the
homily's terminal note on sources and delivery, and the exploratory notice and
limit fields of the proposals — because a screen that refuses those would be
enforcing the opposite of the rule.

Two things follow, and the second matters more.

It is partial by construction. A sentence whose subject is the guide without
naming it, an instruction addressed to a future writer, and the hypothetical
guide of "a guide reporting only that would have flattened" all pass it. A
leaf the screen accepts has not been found compliant; it has been found to
carry none of the forms the screen knows.

And what it reports is a sentence to rewrite, never a sentence to delete. Every
difference, negative result, bound and attribution stands after the repair —
this rule is satisfied by changing the grammatical subject, and is never
satisfied by dropping what the sentence was about. A length heuristic tried
against the Latin bodies once ended with a worker deleting `es`, `Da`, `O` and
`qui` from a prayer, which is why `scripts/_latin_body_damage.py` carries its
false positives in its tests and why this screen carries a negative corpus in
`tools/tests/test_house_voice.py`. Add a rule to it only with the prose it must
not refuse.

## Say what the texts say, plainly

Reader prose holds attention with facts, sources and inferences. It does not
borrow the sound of insight. The defect this section names is fluent and often
handsome, and it is the habit AI drafting falls into most readily: paragraphs
built to land on a maxim, contrasts drawn against positions nobody holds,
claims that a text is central or that everything coheres, and the production's
own vocabulary used as if the reader shared it. On 21 October 2026 the
maintainer named it — "unearned profundity, empty significance, jargon,
ham-fisted hokiness, little subtlety" — in the Claude 1962 Christ the King
study, concise study and homily, which every rule, screen and review then in
force had passed
(`workflows/reviews/register-remediation-2026-10-21/RECORD.md`).

The tests below apply to every sentence written in the work's own voice.
Quotation is never the defect, and neither is a source's own paradox or
antithesis reported as the source's.

- **Each sentence adds something.** It gives the reader a fact, a source's
  argument, or a step of inference not already on the page. A paragraph ends
  when its information ends. A closing sentence that restates the paragraph
  as a maxim, paradox, chiasmus or pun is cut, not polished. Delete the last
  sentence of a paragraph: if nothing is lost, it was the defect. "Victorinus
  … it was just that he be appointed heir and possess the human members. The
  Lamb receives an inheritance by dying, and the inheritance is mankind" ends
  one sentence late. So does "That is how a bound prisoner can claim the whole
  earth. There is no Monday outside his kingdom."
- **Show significance; do not assert it.** Do not tell the reader that a text
  is central, that a feast turns on it, that it gives the Mass its order, that
  every text takes its place in one movement, or that a verse is the whole in
  miniature. Where importance is a real claim, its evidence is the sentence:
  say what the text does and who reads it that way. "Then the words on which
  the feast turns:" is "Jesus says to Pilate:".
- **Deny only what someone holds.** A "not X but Y" needs an X that a source,
  the text, or a reader with good reason puts forward; otherwise state Y.
  "The inheritance is not territory. It is the nations baptized and taught"
  is "The inheritance is the nations baptized and taught." The rule under
  [Evidence and claims](#evidence-and-claims) against staging a weak claim
  to reject it governs the same habit at the scale of an argument.
- **A text does what texts do.** A liturgical or biblical text may be the
  subject of what it actually does: say, ask, sing, quote, keep, omit,
  repeat, address. It does not give an interpretation its order, supply a
  moment, carry a reading, hold two ideas together, or name a connection that
  someone else draws. Nor do texts and authors trade moves as if in a
  ledger: a Father or a prayer does not "answer" another text, a Gospel does
  not "name" what it narrates, and the Office does not "give", "set" or
  "bind" a lesson; a Father says, preaches, writes, asks or prays, and the
  Church reads, sings and keeps. "Answer" is for someone answering a question
  actually put. When a link between texts is a Father's, name the
  Father. When it is the study's own inference, state it once as an
  inference — "taken this way, the Secret's offering is the asking of Ps 2:8"
  — rather than crediting it to the Secret, and never by crediting it to a
  Father instead: moving an inference from a text to a named author is the
  same defect, and the fidelity reviews of the Christ the King revision found
  it more than once. "The Preface gives the reading its
  order" is "The Preface puts the events in this order: the Son is anointed,
  offers himself on the cross, and only then hands over the kingdom." A homily
  is the exception to the marker, not to the rule: the preacher draws such a
  link in his own voice and the terminal note records it as the homily's own,
  so "we may take that unity as the healing of the wound" is a footnote spoken
  aloud.
- **Use the reader's words.** The production's working vocabulary is not the
  reader's: "formulary", "element", "lane", "witness" as a term of art,
  "locus", "incipit", "gloss", "binding", "as-of", "counsel" as a label, the
  book or its apparatus as the subject of a sentence ("this primer gives",
  "the book keeps apart"), "carry", "join", "govern", "movement", "grammar"
  as a metaphor, and
  "reading" for one of a study's interpretations, which collides with the
  Mass's own readings. Write "the Mass", "the texts", "the Collect", "this
  interpretation", or the Father's name. Do not treat this list as a regex to
  route around by substring while filling prose with second-wave AI or seminar
  jargon — "load-bearing", "burden-bearing", "horizon", "architecture",
  "seam", "ledger", "guardrail", "luminous distinction", "austere equilibrium",
  "two opposite distortions", "sevenfold organism", "handling boundary",
  "spatial coordination". Keep internal repository, digitization, pipeline, and
  QA vocabulary out of **every** reader-facing surface — body prose, endnotes,
  web alt text, scope appendices, and *References* alike: never print strings
  such as "Prepared with AI assistance", "tracked source library", "repository
  source library", "Cataloged bibliographic reference", "Cataloged metadata
  record", "eBible `latVUC`", "Unicode CSV", "raw OCR", "raw tokens", "schema
  checks", "build checks", "web conversion review", "normalized to 8-bit
  grayscale", or "without baked inscriptions". Cite published editions cleanly
  as a book does. Terms of art the subject needs — Introit, Secret, pericope,
  anagogical, hypostatic union — stay, explained once where they first matter.
  Apparatus may use the precise scholarly term, never repository mechanics.
- **Say it once.** Do not paraphrase a quotation the reader has just read,
  restate a thesis in a lead, a closer and a summary, or carry a phrase from
  section to section as a refrain. A closing comparison compares; it does not
  re-argue each section.
- **Let emphasis come from content.** No emphatic fragments ("From hence."),
  no italics for stress unless the argument is about that word, no "think
  what follows", "listen", or "notice", and no question answered in the next
  breath. A question belongs where the text raises it and the paragraph then
  works it out.
- **Earn the application.** Direct address and a concrete response belong in
  a homily where the text supports them. A relatable inventory of the
  listeners' lives, a recurring tag, a slogan or a stock call does not. The
  [three-document profile](liturgy/propers-three-documents.md#the-homily)
  owns the homily's rule.
- **Plain is not flat.** The cure for ornament is argument, not a stack of
  authorities. The writer still makes the argument in the work's own voice:
  states the difficulty, says what a Father saw in the words and how that
  resolves it, and draws the conclusion. Quote where the reader needs the words
  themselves, no longer than the step needs, and otherwise give the Father's
  point in plain sentences. Translate Latin when it first appears and leave
  none for the reader to construe; keep dates and credentials for the
  apparatus. One idea to a sentence. Keep concrete scenes, a question the
  text itself raises, and an ending that concludes rather than stops. A run of
  names with one-line verdicts, prose that hands every point to an authority,
  and Latin tags strung through a sentence are the opposite failure, and a
  reviewer reports them under the same criterion. A reviser who cuts an
  inflated connecting sentence replaces it with the plain connection it was
  gesturing at — the reason one text or Father bears on another — and does not
  leave the quotations side by side. Mark an inference in ordinary words where
  it is drawn; a fixed formula such as "Taken this way" repeated from paragraph
  to paragraph is a new tic. The first from-scratch
  homily and themes pages written to this section fell into it, and both
  blind judges preferred the ornamented originals.

These are judgements, not a word list. "Not of this world … not from hence" is
the Gospel's own antithesis. One "formulary" in a definition or in the
apparatus is accurate. A homily may open on the question the Gospel itself
asks. A reviewer applies the tests by asking what each sentence tells the
reader and whose inference it states.

No screen refuses these forms, by decision. A lexical screen refuses fixed
phrases and a writer routes around them; the house-voice screen's own repair,
changing a sentence's grammatical subject, is part of how liturgical texts came
to be credited with the study's inferences. The
`proper-study` review fragments carry this section as a criterion from
version 14, and register defects are judged and reported there.

## Write to the reader with gravity and wonder

The section above guards against borrowed profundity. It is not a recipe for
flat prose, and a work that obeys it by stripping itself to attributions,
qualifications and inventories has failed in the other direction. On 19
November 2026 the maintainer judged the first Claude Advent primer "chock full
of ai jargon", with "poor pedagogical flow", "stilted, boring, repetitive",
without gravity or understanding, "a rough draft of ai for ai", and named
"answers" among phrases "inhuman in their artificiality". That draft had
passed the screens and two cold reviews; it labelled every Latin phrase
"(gloss: …)", followed every quotation with an edition-and-page line, closed
each section with the same "Counsel for the week", and missed the strongest
things its own sources said. The record is the primer's
`research/cold-review.md`.

All reader-facing publications — handbooks, studies, homilies, biographies,
articles, textbooks, theological treatises, monographs, and illustrated
reference dictionaries — are held to these tests as well (no genre is exempt
from human, intelligible Catholic prose):

- **Write to a person.** The reader is a believer who wants to understand
  and to pray, not a reviewer checking the production. Every body sentence
  is written to that person, and the vocabulary that exists for the audit
  stays out of reader surfaces ([Use the reader's words](#say-what-the-texts-say-plainly)).
- **Translate in the sentence and expand abbreviations.** Latin and Greek are
  rendered where they stand, as a good book does: the Mass opens *Ad te levavi*,
  "To thee have I lifted up my soul." Never print a label such as "(gloss: …)".
  Expand every unfamiliar abbreviation (`GIRM`, `DS`, `CIC`, `CCEO`, `CCC`,
  `ST`, `OLM`, `EMHC`) on first use inside every independent edition, never
  assuming a reader consulted a companion volume or final page, and never use
  one acronym for two works. Who made a translation is recorded once, in the
  scope appendix or the references.
- **Cite like a book.** In the body a quotation carries its author and work
  with the place, in a short form ("St Leo the Great, Sermon 21 on the
  Nativity"). Edition, translator, page and the status of a text go to the
  references, keyed so a reader can find them; a received prayer's witness
  is named there against the prayer, which satisfies
  [the received-prayer rule](#rights-quotation-and-received-prayer). A
  profile may keep fuller in-line citation where its readers use it
  (a proper study's apparatus); a reading book does not.
- **Lead with the true thing that astonishes.** The Fathers and the liturgy
  are full of connections that stop a reader: Bethlehem is "the house of
  bread", and the Bread that came down from heaven is born there (Gregory the
  Great, Homily 8 on the Gospels); Mary wraps the child and lays him in a
  manger, and Joseph of Arimathea wraps his body and lays it in a tomb
  (Luke 2:7, 23:53). Build each major section of a teaching or
  devotional work around at least one such moment, found in the sources and
  given plainly with its source. This is the opposite of unearned
  profundity: the wonder is in the material and the reader can check it. The
  writer does not announce it, label it, or explain it twice.
- **Read the parallel at its proper level.** When two scenes recall one
  another, name who acts and what happens in each. Check the original before
  making a verbal claim. Luke describes a parallel action with different
  Greek verbs in the manger and tomb scenes. A meditation can draw them
  together without claiming that Luke marked the likeness with a repeated word.
- **Teach in order — concrete before taxonomy.** Lead from what the reader
  knows to what the reader does not: open in concrete Scripture, liturgy,
  history, or lived reality before introducing abstract systems, Latin triples,
  or multi-column taxonomies; introduce a term, a figure or a practice before
  relying on it; let each section prepare the next; and end a part where its
  teaching ends. Do not stamp identical chapter skeletons, recurring "two
  opposite distortions" grids, or copy-pasted closing roll calls across every
  chapter or volume in a series; vary the structure and fold practical counsel
  into the section it belongs to.
- **Weigh the subject.** The coming of God in the flesh, judgment, the
  sacraments and the poor are written of with the seriousness the Church
  gives them. A particular year's dates, calendar arithmetic and legal
  mechanics stay out of passages meant for reflection, and appear where the
  reader will use them: a table, a short note, the appendix.
- **Read it aloud.** A paragraph should read well aloud from a lectern or at
  a family table. Habitual 45-word periodic chains, piled em-dashes, stacked
  inline rubric codes, and verbless fragments fail read-aloud even when
  grammatically valid. If it would not read aloud cleanly, it is not finished.
- **Let the work disappear.** The book does not narrate itself: no "this
  book has followed", "this book's thread", "in these pages", "the next
  chapter is about", and few section-number or syllabus references ("as we saw
  in Lesson 2") in running prose. A link between two places is made by the
  thing itself (the manger, the bread, the verse), not by pointing at the plan.
  Cross-references belong where the reader is sent to use something (a table,
  a prayer, an examination). Other publications are listed in the references,
  not advertised in the body.
- **Let the source have the last word.** Do not follow a quotation with a
  maxim that restates it ("The one who was born by the road is the Way.").
  If the Father has said it, stop; if the point needs saying, say what the
  quotation does not.
- **Pray the Church's words, faithfully rendered.** A prayer the reader is
  asked to say is printed in a received translation that renders the Latin
  printed beside it; when a witness's English is free or borrowed from
  another prayer, use a closer received translation, not one of the book's
  own ([received prayer](#rights-quotation-and-received-prayer)).

These are judgements, like those above, and a reviewer reports a failure as a
register defect under the same criterion. When sections of a longer work are
drafted separately, run a whole-volume harmonization pass before review to give
each major quotation one canonical home (rather than repeating full block
quotations across chapters), unify biblical book-naming conventions and divine
pronoun style, and standardize quotation environments and attributions. Every
new or substantially revised reader-facing publication — across all genres —
also undergoes an independent blind-reader cold review before release: a
reviewer who has not seen the authoring conversation reads the whole work
(body, endnotes, web alt text, scope appendix, and *References*) as its
intended Catholic reader would and reports defects across four mandatory axes:
(1) AI-jargon and internal audit/pipeline leakage, (2) apologizing to a
perceived secular audience or defensive hedging, (3) authentic Catholic voice,
and (4) pedagogy, read-aloud cadence, and missed moments the sources offered,
by exact file and line.
The second Advent draft, written to these tests, cleared the ledger
vocabulary but drew 126 findings from its blind reader, chiefly self-narration,
restating maxims, research voice in history and law, a confession counsel given
four ways, and a Collect whose English did not translate its Latin; the record is
the primer's `research/cold-review.md`. On 28 November 2026 a blind-reader
verification pass after remediating all twenty-seven Gemini publications caught
residual appendix/pipeline leaks, unexpanded acronyms, and an accidental ICEL
quotation that initial authoring passes had missed, confirming why blind review
remains mandatory for every genre.

### Natural, authentically Catholic Spanish prose (es-US)

Every universal voice, plain-prose, pedagogical, and blind-review rule above
applies with full force to Spanish (`es-US`) publications across every genre —
proper studies, concise studies, homilies, seasonal handbooks, theological
treatises, reference works, biographies, and articles. Write natively in warm,
reverent, classic, dignified U.S. Hispanic Catholic Spanish (*ustedes* in both
the study's own prose and its own labelled renderings from Latin, Greek, or
Hebrew — `own-rendering` blocks are checked by `spanish-verb-forms`; only
verbatim published Spanish translations and Scripture such as Torres Amat keep
*vosotros*), never as translated English prose and never in synthetic academic
jargon.

- **Typography, idiom, and received Catholic vocabulary.** Follow RAE
  orthography, angular quotation marks `«...»` with `“...”` nested inside (and
  `‘...’` inside those), and Spanish liturgical Scripture citations (*Is 63,
  16b-17. 19b; 64, 2b-7*; *Sal 79 (80)*). Draw naturally on the received
  Spanish of the *Catecismo de la Iglesia Católica*, the *Misal Romano*, and
  classic Hispanic Catholic prose. Avoid English word order, stacked passive or
  gerund chains, *el hecho de que* calques, and false friends (*realizar* for
  "realize", *eventualmente* for "eventually", *asistir* for "assist",
  *aplicar* for "apply", *soportar* for "support", *actualmente* for
  "actually", *introducir* for "introduce").
- **Ban Spanish AI jargon and synthetic metaphors.** Do not fill body prose,
  headings, tables, or homilies with *arquitectura* (*teológica*, *litúrgica*,
  *del rito*, *de los doce elementos*, *eclesial*, *venerable*), *bisagra*
  (*textos bisagra*), *horizonte* / *doble horizonte* / *horizonte
  hermenéutico*, *matriz* (except where a profile names a literal comparison
  table), *andamiaje*, *entramado*, *en clave de* (*en clave trinitaria /
  misionera / penitencial / mariológica / combativa y relacional*), *tensión
  fecunda*, *diálogo fecundo*, *distinción luminosa*, *espejo teológico*,
  *arco* (*arco litúrgico / pastoral / transparente*, *cierra el arco*, *sella
  el arco*), *articulan con total coherencia*, *columna vertebral* (*columna
  vertebral lírica*), *quicio*, *atalaya*, *pórtico*, *contrapunto*, *eje
  vertebrador*, *itinerario hermenéutico*, *mapa conceptual*, *nudos
  exegéticos*, *esculpir un contraste microscópico*, *tejer / entrelazar /
  hilvanar* clichés, or *anclan*. Never assert unsupported compiler intent
  (*deliberado*, *deliberadamente*, *intención litúrgica deliberada*,
  *paradoja deliberada*) without a cited historical witness establishing that
  intent: state plainly what the text keeps, omits, or sets side by side. Never
  use *lectura* for one of a study's interpretive lanes, where it collides with
  the Mass readings (*las lecturas*): write *interpretación*, *vía*, or the
  Father's name.
- **Ban excessive apologizing to secular audiences and external-observer
  voice.** Write from *inside* the Catholic faith with calm clarity, charity,
  and authority, never from a defense dock. Do not stage modern skepticism or a
  secular reader (*para el lector secular moderno*, *para el lector moderno*,
  *para el oído moderno*, *para la sensibilidad moderna / contemporánea*,
  *sorprende al lector moderno / apresurado*, *puede parecer duro o arcaico*),
  and do not hedge dogma, fasting, penance, judgment, hierarchy, sacraments, or
  1962 rubrics with nervous disclaimers (*sin caer en magia ni fatalismo*, *no
  es superstición ni automatismo*, *no pretende imponer*, *lejos de ser un mero
  rito*). Do not narrate the Church from across the street (*la teología
  católica sostiene/enseña que*, *los católicos creen*, *la fe católica
  guarda*) where natural insider prose says *la Iglesia enseña*, *confesamos*,
  or *santo Tomás muestra*.
- **Keep production, repository, and audit self-narration out of reader
  prose.** Do not repeat *formulario* or *los diez/doce elementos* where *la
  Misa*, *las lecturas*, *los cantos*, or *las oraciones* read naturally. Never
  leak repository paths, collation notes, source-role banners, or defensive
  guardrail recitations (*verificado palabra por palabra*, *sin colación
  local*, *sin reconstrucción*, *expuesto analíticamente*, *consultado en su
  traducción inglesa*, *testigos principales / testigos de apoyo*,
  *estrictamente en las antífonas compartidas*, *glosas*) into body prose,
  concise studies, or homilies; record verification bounds and historical
  censures once, concisely, in the scope appendix or *Referencias*.
- **Primary-source Spanish/original witnesses, URLs, and license
  attributions.** Never quote patristic, conciliar, papal, or saintly witnesses
  through English-mediated translations
  ([Rights, quotation, and received prayer](#rights-quotation-and-received-prayer)),
  and do not omit primary-source quotations in favor of thin paraphrase. Quote
  identified Spanish witnesses first (Holy See Spanish, published Spanish
  translations with translator, edition, and rights) or render directly from
  the registered original language (Latin, Greek, Hebrew, Aramaic, Syriac),
  labelled transparently as *traducción propia del latín/griego* inside
  `spanishwitness` backed by `research/renderings.toml` where a profile uses
  it. Do not send Spanish readers to English URLs or English-language books
  when Spanish or original-language primary sources exist. Preserve every
  required third-party license attribution — including CC BY-SA attributions
  where applicable — in the owning source record, local notice, and
  *Referencias*.
- **Full substantive parity across languages.** A Spanish publication is an
  equal, complete companion to the English corpus, never an abridged outline.
  Every genre's depth, prayer-text, primary-source quotation, and extent
  standards apply unchanged across languages and across web-primary and print
  editions alike.

## Illustration and page composition

When a publication uses illustrations, compose each page or spread as one
designed visual field rather than a sequence of repeated image cards. Vary
scale, crop, placement, grouping, and the relationship of image to text
according to the subject while preserving a clear reading order, accurate
identification, accessible labels, and legibility at the intended print size.
An asymmetric, overlapping, inset, marginal, or other heterodox layout is
welcome when it strengthens discovery or comparison; visual novelty never
excuses ambiguity, clipping, crowding, or decorative padding.

Integrate unframed artwork into the page ground. Use transparency or a
background matched to the publication stock, and remove crop rectangles,
mismatched whites, scanning halos, corner discoloration, and hard tonal edges.
Retain a visible image boundary only as an intentional frame, facsimile, or
full-bleed treatment with a clear editorial purpose. Review illustrated pages
at full size and under enough contrast to expose seams and floating
rectangles.

Non-papal publications using `src/common/preamble.tex` compile with `pdflatex`
via `tools/print-document build` (`xelatex` is reserved for papal editions).
Browser-native print bundles (`tools/native-print-compile`) compile against the
pinned runtime manifest (`src/common/native-tex-runtime.json`), so avoid
unbundled font or TikZ extensions (such as `amssymb`'s `msam10` symbols or
`\usetikzlibrary{patterns}`) and verify new leaves with
`tools/native-print-compile prepare` and `compile`.
Write literal `\includegraphics{...}` paths directly inside print-only branches
(`\ifdefined\TriptychPrintEdition ... \else ... \fi`) without macro-argument
indirection so native print bundles and revision-timestamp closures discover
every raster plate automatically. For Pandoc web-edition fidelity, never place
a braced group immediately after `\noindent` (`\noindent{\footnotesize ...}`,
which Pandoc consumes as an argument of `\noindent` and silently drops), and
never place `\addlinespace[...]` after a `longtable`'s final `\\` before
`\end{longtable}` (which Pandoc reads as an empty row). Avoid defining a
custom macro with `\providecommand` under a name already taken by
`scripts/web-shim.tex` (notably `\term`, which `web-shim.tex` defines as a
one-argument macro — a two-argument `\providecommand{\term}[2]` silently
collapses table rows in Pandoc), guard print-only `\thesection` appendix
prefixes with `\ifdefined\TriptychPrintEdition` so Pandoc does not emit empty
`Appendix :` headings, and begin every `\item` in a `References` section at
column 0 so `tools/check-content-preflight --check references-used` parses
every bibliographic entry.

## Evidence and claims

Keep these states distinct in research and publication:

- **verified source text** — wording checked in an identified primary edition or official witness;
- **checked quotation or paraphrase** — the published claim checked at an exact locus;
- **source-grounded synthesis** — an editorial conclusion demonstrably supported by checked evidence;
- **editorial or AI proposal** — an original application, analogy, extension, or hypothesis, labeled locally; and
- **unverified lead** — research-only material that cannot support a published claim.

Do not invent a fact, quotation, citation, source search, verification event, consensus, doctrine, or law. Do not turn resemblance into exegesis, discipline into doctrine, opinion into settled teaching, or plausible legal analysis into binding law. A global disclaimer never cures false attribution or overstatement.

Prefer primary, official, edition-identified, stable sources. OCR, searchable transcriptions, aggregations, quotation sites, and secondary citations are finding aids until the underlying witness is checked. Matching a string inside a collected-works OCR file or catena does not establish authorship: verify the owning section heading, running title, and editor footnotes before attributing a text to the volume's named author (for example, editor-appended *Raccolta* devotions in collected works, or `non occ.` marginalia in the *Catena Aurea*). Cite enough edition/version and locus information to reproduce the claim; record stable links and access dates where online evidence matters.

When an external source is registered for repository-wide reuse, follow
`guidance/sources.md`, which owns the evidence states and their exact names —
cataloged, acquired, indexable, searched, inspected, verified — and reserves and
rejects `indexed`. Those are machine-readable source-library states; the five
editorial classes above are prose distinctions, and the two vocabularies share
the word "verified" without sharing its meaning. Full-work availability never implies that a
publication examined the whole work, and a reusable source note never replaces
the publication's claim-level judgment.

Research is claim-driven, not quota-driven. Search broadly enough to test the governing claims, serious alternatives, and gaps; stop collecting sources that merely repeat a point. Preserve consequential negative results and disclose unresolved records rather than filling them by inference.

Missing, incomplete, or unbound evidence is a research signal, not by itself a
reason to narrow or remove a material claim. Before materially narrowing,
removing, or recasting a claim because support has not been found, perform and
record a second research pass directed at the expected primary, official,
critical-edition, catalog, and specialist source families for that claim.
Recheck likely variant terminology, languages, edition numbering, and
transmission or jurisdictional boundaries. The audit record must name the
families and loci pursued, distinguish unavailable or unchecked evidence from a
bounded negative result, and state what the second pass changed. Rights,
privacy, safety, relevance, and demonstrated falsity may independently require
removal; record that distinct reason rather than describing it as absent
evidence. After a proportionate second pass, narrow or remove a claim that
remains unsupported rather than preserving it by speculation.

Do not introduce a weak, prejudicial, sensational, conspiratorial, or otherwise extraneous claim merely to reject it. If an argument is not needed to understand the work's subject, a retained source, or a material reception history, omit it from reader-facing prose and audit records instead of creating a corrective callout, disclaimer, or rejected-lead inventory. When an error or harmful reception is materially within scope, explain its evidentiary role and analyze it directly and proportionately.

Liturgical claims identify the rite, use or form, typical edition, calendar, language, translation, territory, and other variables needed to know what is appointed. Canon-law claims identify the body of law, jurisdiction, promulgating authority, effective or as-of date, amendments, authentic interpretations, and material particular law. Mutable discipline is never presented as timeless.

## Rights, quotation, and received prayer

A quotation in the publication's language is either an identified published
translation, cited with its translator and locus, or the work's own rendering
from the original-language witness at its locus, said to be the work's own
where it stands ("in this study's own English of the Latin", "en traducción
propia del latín") and in the references. Never render a translation: a
rendering made from an English, French or other modern version is neither the
author's words nor any published witness, and it is refused even where no
translation into the publication's language exists — quote the original with
the work's own rendering, or paraphrase and cite. Seek the published
translation first where one exists; an own rendering may stand beside it only
where the argument turns on wording the published one does not keep, and says
so. This governs commentary, doctrine and history; a text for vocal prayer
follows the stricter rule at the end of this section.

Quote only what the argument requires. Record the known author, source, attribution, license, permission, public-domain basis, or legal exception at the nearest useful source record. Online availability, age, official status, and citation do not establish permission. Do not place complete scans, bulk OCR, or third-party corpora in publication leaves when a focused record and stable citation suffice. Reusable external evidence enters the provider-neutral source library under `guidance/sources.md`, with exact binary delivery separate from tracked textual sources; acquisition alone does not justify quotation or publication use.

The repository license does not relicense Scripture, official or liturgical text, received prayers or hymns, third-party translations, quotations, images, fonts, or other external material. Put a local notice wherever excluded wording could reasonably be mistaken for project-owned expression.

Render the common reuse-and-rights notice once as a compact, legible colophon on the same physical final page as the terminal content. It must never force a rights-only page. Keep work-specific rights detail in the scope appendix, source record, or beside the affected material rather than enlarging or duplicating the common notice.

Every text offered for vocal prayer or ritual recitation must reproduce an identified historical, approved, liturgical, or otherwise received witness. Neither the project nor an AI contributor may compose, translate, paraphrase, modernize, conflate, or materially adapt such a text. Use an exact identified human translation with recorded status and rights; otherwise omit it. Expand an explicit abbreviation only from the same witness or a governing edition it incorporates, and record both loci. Commentary may explain a prayer but must remain visibly distinct and must not function as a substitute translation.

## Audit records and generation metadata

Keep enough tracked evidence to reproduce editorial judgments without publishing private reasoning or a search diary. The applicable profile defines filenames; collectively the records identify the question and material exclusions, governing editions, source roles and loci, substitutions, disagreements, consequential negative results, material unresolved leads, jurisdiction/currentness, rights, completed review, and outstanding review. Never record credentials, private reasoning, host or user identity, machine paths, network data, or session identifiers.

Every canonical publication keeps `generation-metadata.tex` beside `main.tex` and imports it exactly once at the terminal display point. Its first active declaration is one `\AIGenerationProvenance{workflow-id}{workflow-version}{workflow-digest}{run-id}{seed-commit}{install-commit}`, followed by one or more `\AIModelContribution` declarations. The declarations are the complete tracked audit record. It carries no revision timestamp, which is derived as § Revision timestamp below states. The rendered generation record displays only the derived revision timestamp; model identity, qualifiers, effort, client/runtime, and contribution history are not reader-facing publication content. A profile may permit a prose-free mechanical companion to declare `\AIInheritedGenerationMetadata` from one named canonical source while displaying its own timestamp once.

The generation-provenance record states what produced the document and what the
project state was at that point. Each of its six fields is either a value or the
literal `unknown`, and `unknown` is a record rather than a placeholder: it says
the fact was not recoverable. Never write a digest, a run id, or a commit that
was not read from the run or from the repository's own history, and never carry
a digest, run id, or seed commit without the workflow it belongs to. A run id
here is the engine's deterministic hash of workflow, version, seed commit and
normalized arguments; it identifies a run and never a session, a host, a user,
or a machine path, and nothing that does may enter the record. The seed commit
is the commit a run was pinned to when it was seeded and is never rechecked
against HEAD, so it states the repository the run was bound to; the install
commit states where the produced artifact entered the tree. The two are
different facts and neither is inferred from the other. The record renders
nothing, so adding it to a document leaves that document's PDF byte-identical.
Comparing what a document records against what the project declares now is
advisory display only: it never blocks a build, a check, or a release, it grants
no authority to rebuild, reinstall, or re-review, and it is not the research
staleness ledger, which asks a different question of different inputs under
`guidance/staleness.md`. A document that records no origin makes no such
comparison and is shown none.

### Revision timestamp

Each edition's "Last revised (UTC)" timestamp is derived from Git, never
hand-written or declared in its canonical source. It is the greatest author
time, in whole-second UTC, of the commits that changed a file in the edition's
source closure: the provider-tree files its entrypoint reaches through
`\input`/`\include` (macro-built paths expanded), their literal artwork, and
the publication's declared generator data. An assembled projection contributes
its canonical content and generator dependencies rather than the history of a
saved generated copy; an edition that omits it acquires none of those
dependencies. Shared `src/common/` typesetting,
`generation-metadata.tex`, and the history of a generated document-type
entrypoint are outside it, so a template, preamble, or contribution-log change
revises no edition, while a change to a section, a leaf format file, a
projection's content inputs, or content-bearing provider-shared material does.
`scripts/_edition_revision.py` is the single implementation; its module text
states the closure exactly, and every surface — the PDF's line and `ModDate`,
the native print bundle, the web reader, the document library, and the
metadata gate — takes the value from it. Each edition of a leaf has its own
stamp, so a homily that reads none of a changed chronology page keeps its
date. Author time, unlike committer time, survives cherry-pick and rebase, so
integrating a commit does not move the editions it revised.

The derived document discovery index may retain this value so opening and
sorting the catalogue does not replay every edition's history. This is the
sole tracked timestamp exception, authorized on 2026-11-12: it is reproducible
metadata under `src/index/`, bound to the canonical sources and history that
produced it, and checked by explicit index maintenance. It does not become a
second timestamp authority or permit a tracked declaration in
`generation-metadata.tex`. Selected-edition rendering still obtains its value
from `_edition_revision.py`. [Web data](web-data.md#tracked-discovery-and-ordinary-indexed-reading)
owns the index contract.

A commit that changes closure files without revising any edition's text must
carry the trailer `Edition-Revision: none` in its message; the derivation
then looks past it to the next older commit. That covers mechanical
refactors that move authored text byte for byte between files, and changes
confined to generated skeletons or shared templates. A commit that changes
any edition's wording, or regenerates a page a reader sees from changed data
(a chronology page, for instance), must not carry it, and a commit that
mixes the two is split. `none` is the trailer's only value; any other fails
the derivation. Because such a refactor may move text into files it creates,
the derivation also reads the marked commit's pre-image — the files it changed
in the edition's leaf, as they stood before it — so moved text keeps the date
of its last real revision.

Without usable history the value is never guessed. A shallow clone, or a tree
that is not a Git work tree, fails the build with a request for full history;
CI checks out complete history for the jobs that render stamps. An edition
built while any closure file differs from `HEAD` or is untracked is stamped
with the build's UTC time and every rendering prints
`<time> (uncommitted sources)`; the metadata gate refuses such a PDF once the
sources are committed, and a committed-looking PDF while they are not.

This replaced the tracked `\AIDocumentRevisionTimestamp` declaration on
2026-11-04, at the maintainer's direction, because rewriting that line was
474 of the file's 500 changes in the preceding sixty days, and a leaf-wide
value bumped every edition of a leaf for a change only one of them carried.

### Contribution records, display, and gates

Preserve every exposed model qualifier and client/runtime fact verbatim in the tracked declarations; name unavailable components specifically and never guess them. Every provider's model disclosures meet the same standard: exact model identifiers, exposed qualifiers reproduced verbatim, and specific naming of unexposed components. Separate tracked contributions when model, qualifiers, or material runtime differ, keep contributions using the same model and qualifiers adjacent, and never repeat an exact contribution declaration.

The rendered publication displays the revision timestamp once, without a
standalone `Generation Metadata` or `AI Generation Metadata` wrapper heading.
It does not display model identity, qualifiers, effort, agent instances,
client/runtime records, contribution counts, or other internal production
history. Do not publish prompts, process narration, machine or session data, or
a chronological agent/runtime ledger in a PDF or web edition. Keep audit
detail that is safe and necessary for reproducibility in the tracked
declarations or owning research and production records.

The source metadata gate rejects revision timestamp declarations in canonical
sources and every hand-written revision timestamp; the derived discovery
metadata exception above is outside that declaration rule. It also rejects
missing, duplicated, misplaced, or malformed provenance;
provenance fields carried without their workflow; exact duplicate contributions;
generic family-only model labels; missing exposed qualifiers; invalid
inheritance; and handwritten display substitutes.

The rendered metadata check applies to the surface actually produced. A PDF
needs title/subject metadata and a `ModDate` equal to the derived revision,
without automatic creation dates or trailer IDs. Every reader surface displays
the revision once and omits internal model, qualifier, effort, runtime,
workflow digest, run, seed and install records. The workflow id and version
are not scanned as bare strings: they are an ordinary word and a small
integer, and matching them in extracted text previously rejected every proper
document by accident. These render checks do not make a PDF a prerequisite of
source or web release.

## Alpha publication gate

Generation provenance, source audit, production validation, alpha eligibility,
and deployment are separate states. Use `source-audited` only when the
corresponding source event is recorded. `Alpha` means that the six public-alpha
concerns above pass for the current artifact; it does not mean complete, final,
official, or approved by an external authority. `Published` describes
deployment of a verified alpha artifact, not promotion to a higher editorial or
ecclesiastical state.

Typography serves navigation and meaning. Remove rhetorical or editorial
wrapper labels, including those already supplied by a surrounding heading;
the reader-first rule above forbids its named structural meta-labels even when
they occur only once. Retain labels that convey authority, attribution,
safety, contrast, accessibility, or stable semantic fields. Give repeated
multi-field forms consistent visible field names. Do not use typography to
imply doctrinal or juridical force.

Where a profile separates source-grounded and exploratory synthesis, that
boundary is structural. A relation record names at least two stable
source-element keys and one or more evidence classes. Textual observation,
documented historical orientation, documented reception, and source-grounded
synthesis may support the source-grounded component. Exploratory proposal
belongs only in the expressly exploratory component. “Authoritative
synthesis” must not imply that project-created analysis has magisterial
authority.

Before releasing a source or web edition:

- verify the reader-first order, terminal apparatus, every material claim and citation, source/proposal boundaries, and absence of unused references or padding;
- confirm rights, attribution, edition, jurisdiction, as-of, review, and generation records describe the declared source and actual release surface;
- validate the publication manifest, role coverage, entrypoints, dependency graph, and profile-specific source/content requirements; and
- review an eligible web edition against its canonical source, including all material tables, apparatus, revision, and rights notices.

When producing or revising a reviewed print edition, also compile enough
passes to settle references and contents, inspect logs, and reject fatal
errors, undefined references, overflow, and unresolved layout warnings. Apply
the print-review contract in `guidance/repository.md`: inspect every page when
the profile requires full-page review, check structure, fonts, metadata and
text, and record the exact output and actual inspection extent. Confirm the
final-page colophon is legible and has not created a spill page. Keep the PDF
and review rasters under ignored output paths; no generated PDF enters Git.

Profile-specific gates remain mandatory.
