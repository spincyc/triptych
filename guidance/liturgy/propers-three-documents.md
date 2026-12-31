# Three documents from one Sunday's propers

For one Mass, Triptych publishes an expansive study, a concise study and a
homily. All three stand on one body of research and live in one leaf directory.
This file is what everyone who works on them needs to know. After it, read the
file for the work in hand:

| Work | File |
| --- | --- |
| Finding and recording the evidence | [Research](propers/research.md) |
| The expansive study | [Study](propers/study.md) |
| The concise study | [Concise study](propers/concise.md) |
| The homily | [Homily](propers/homily.md) |
| Components, pins and the printed page | [Manifest](propers/manifest.md) |
| Passages to imitate, for writers and reviewers | [Models](propers/models.md) |

The [1962 profile](roman-1962-propers.md) and the
[postconciliar profile](postconciliar-propers.md) own what belongs to one form
of the Mass: identities, editions, occurrence, and which wording may be printed.
The [editorial standard](../editorial.md#say-what-the-texts-say-plainly) governs
the prose, and [sources](../sources.md) the source library.

## What the three documents are for

| | Written for | What it gives | Extent |
| --- | --- | --- | --- |
| Expansive study | A reader with time and an open Missal | Every appointed text explained once, then two to five interpretations argued in full | 6,000–10,000 words of exposition; 20–50 printed pages |
| Concise study | An educated reader at one sitting | The same interpretations, compared where their answers differ | 3,500–4,500 words; 10–12 printed pages |
| Homily | An adult parish, hearing it once | One scene or question worked all the way through, ending in one act | 1,300–1,700 spoken words; 10–12 minutes |

These extents hold in every language, whether or not anyone prints a PDF. Preflight
enforces the concise study's and the homily note's. For the rest, a document outside
its range is a sign and not a fault: report what makes it so, the repetition or the
missing reasoning, and let that decide whether it blocks.

Each document is new writing for its own reader. The concise study and the homily
select from the expansive study and explain again. Neither introduces a claim that
rests on a source the study has not used; a claim they turn out to need goes back
to research and the study.

### The homily

The homily is preaching that a priest or deacon could read aloud as it stands. It
is newly written, so it is never presented as a liturgical text, and any prayer
recited in it is an exact received one. [Homily](propers/homily.md) says how it is
written.

## What an interpretation is

An interpretation is one coherent way of understanding this Mass as a whole. It
begins from a real question in the appointed words, follows how particular
Fathers and saints answered it, and shows what else in the Mass reads differently
once their answer is accepted.

It is argued from the texts that carry it: at least three, one of them a reading.
It is about the whole Mass because its claim is, and because no appointed text
contradicts it. The texts it does not need are explained in the study's
element-by-element section, and it leaves them there.

Every interpretation has:

- a claim that fits in one sentence. Prose names the interpretation by that claim,
  never by a number;
- at least two carrying authors who agree on the claim, each with reasoning of his
  own that the argument needs. A narrower disagreement is stated where it matters;
- the strongest difficulty or alternative, faced openly; and
- its own four senses. The literal is what the texts assert in their setting; the
  allegorical, their fulfilment in Christ and his body; the moral, the life of
  conversion and charity they ask for; the anagogical, their final fulfilment. The
  last three rest on the first.

Two interpretations are distinct when they answer a question about the same words
differently. They may still be compatible, and the study says how they stand to
each other. A dispute, a school or a consensus is reported only where the sources
show one. If the evidence supports only one interpretation, the work returns to
research.

Say "interpretation", since the readings of a Mass are its Epistle and its Gospel.

### The formulary is a compilation

The chants, prayers and readings of a Mass had separate origins and were brought
together over a long history. A Father who comments on a psalm has not seen this
Mass. The connection between his passage and another appointed text is therefore
Triptych's own, unless a liturgical commentator made it.

This is settled for every proper, so research does not prove it again and reviewers
do not ask for proof. `research/interpretations.md` labels cross-element connections
as editorial synthesis. Reader-facing prose does not disclaim a compiler's
intention: it makes the connection in its own voice and gives the reason.

Compilation history is used only where a particular fact, such as a documented
pairing, changes a claim. What early lectionary and sacramentary lists show about
this formulary's own texts may appear in the expansive study alone.

## Authorities and their standing

`src/sources/inventories/author-standing-v1.toml` records each author's standing in
the Church's judgment, which decides what he may carry:

- **The two carrying authors** are Fathers of the Church, canonized saints or
  Blessed, and at least one is a Father or a canonized saint.
- **A Venerable, a Servant of God or another orthodox writer** may support any
  claim his passage makes, and may be the main witness to the Mass as a Mass, but is
  additional to the two.
- **A censured writer, or one outside Catholic communion,** supplies structure and
  context only, and never the point on which he was censured. Record the censure in
  `research/scope.md`.

Attribute words to the person who wrote them. A continuation published under a
founder's name is the continuator's.

### Liturgical commentators

A liturgical commentator expounds a Mass or Office as a whole, as Rupert of Deutz,
Durandus, Schuster and *The Liturgical Year* do, or preaches the Sunday's readings
as a cycle, as Anthony of Padua and Alphonsus Liguori did. He is a witness to the
Mass as his own books gave it, and those books often set a different chant or
Gospel beside the texts this Mass has.

Identify his Mass by its elements, never by its Sunday number. Cite him for what he
says of an element this formulary shares, and never for a link to a text his Mass
did not contain. Where he expounds this Gospel on another Sunday, cite him there
without telling the reader which Sunday it was. Record the differences in
`research/scope.md`; they may take one clause of the expansive study's scope
appendix, and nothing else mentions his other Mass. In particular, a 1962 guide is
not the place for other Masses.

## How a claim is tied to its passage

The commonest serious fault in these documents is a sentence that says more than
its source. A prayer is credited with the study's own inference. A Father is
credited with the interpretation's thesis, or his comment on one verse is moved to
another. An objection he reports is given as his answer.

The passages the documents rely on are therefore kept, in their own words, in
`research/source-pack.toml`, each under a key. Write any sentence that reports a
source with its passage open, and mark it in the TeX with a comment line directly
after the footnote or sentence:

```tex
%@ aug-ps24-3
%@ none: gives the Missal page only
```

A line may name several keys. Every `\footnote` in the study's commentary, the
concise commentary and the homily's note carries one. This command then prints each
sentence beside its passage. A writer runs it before handing over, and a reviewer
begins with it:

```sh
python3 scripts/_source_pack.py worksheet --provider <provider> --document <document> --edition <research|synthesis|homily>
```

Keep three voices distinct:

- **The appointed text** says what its words say, to the person they address.
- **The author** says the clause he states, about the verse he is explaining, with
  his hesitation if he has one. Beside a thesis shared by several authors, credit
  each with his own clause; "these Fathers teach that…" gives each of them the whole.
- **Triptych** makes the connection. Say it once, plainly, with the reason. It needs
  no preface about what the author did not say.

That an author never mentions something is a claim about everything he wrote on the
matter. Leave it out unless the argument needs it and the search supports it.

## Two forms, kept apart

A guide belongs to one form, 1962 or postconciliar. Its appointments, options,
research judgments, interpretations and reviews come from that form's own Missal,
Lectionary, calendar and profile. A shared civil Sunday establishes nothing between
the two Masses. Scripture and the Fathers are common ground, cited independently in
each. The rule covers every prayer, chant and option, and indirect dependencies.

1962 leaves live beneath `src/<provider>/liturgy/roman-rite/1962/propers/`, and
postconciliar ones beneath
`src/<provider>/liturgy/roman-rite/postconciliar/<edition-locale>/propers/`, with
any shared formulary inside the same edition's tree. A Spanish guide has its own
leaf, research and reviews; the profiles say what it may take from its English
counterpart ([1962](roman-1962-propers.md#published-text-in-spanish-es-us),
[postconciliar](postconciliar-propers.md#published-text-in-spanish-es-us)).

Providers also work independently: another provider's guide is not a source.

## Research before interpretation

Study each appointed text in its own setting, and find out how it has been read,
before looking for interpretations. A theme chosen at the start will find support in
any Mass. [Research](propers/research.md) sets out the work and its records.

A date for a passage of Scripture comes from the shared chronology corpus, through
the generated Scriptural Date and Location table. No one writes that table, and no
prose adds a date to it or argues with it.

## Appointed-text publication mode

The manifest's `appointed_text_completeness` states how much of the appointed
wording is printed: `complete`; `rights-limited`, where an actual rights limit
prevents full reproduction; or `reference-only`, where a precise locator for each
element stands in place of the text and the scope appendix says so. The last exists
for the 1962 form alone, under
[the conditions in its profile](roman-1962-propers.md#authorized-reference-only-studies).
The research, depth and review are the same in all three.

## What finished means

A document is finished when someone who had no part in writing it has confirmed two
things: that each sentence says what its passage says, and then, reading as its
intended reader, that it passes the reading test in its own file. The reviewer
gets the document, its evidence and the criteria, without the writer's defence.

A finding names the place, the defect, the result required, and the work that can
repair it: research for missing evidence, the study for an argument that fails, the
concise study for a difference lost in compression, the homily for speech the ear
cannot follow. When something upstream changes, whatever rests on it is reviewed
again. Nobody edits a run's state or writes its verdict for it.

The guide is finished when all three documents are accepted against current
evidence, their web pages are converted and checked, and their release records and
catalog row are in place. A passing program shows that a section exists and declares
its texts; only a reader can say that it is true, clear and worth reading.

Facts about production (iterations, word counts, checks, remaining limits) go in
`research/production-review.md`, where no reader of the guide has to meet them.
