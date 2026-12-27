# Scripture chronology: when the text was written, and when what it tells of happened

This contract governs the Scripture chronology corpus under
`src/sources/chronology/`: what it holds, what a query returns, what may be
authored into it, and what a consumer is forbidden to do when it says nothing.
It supplements `guidance/sources.md`, which owns source identity and
provenance, and `guidance/versification.md`, which owns how a citation reaches
a locus at all. It replaces neither.

## Evidence conventions

**[verified]** — read in this repository's tracked data or derived from it by a
command recorded here. **[sourced]** — read in an inspected external source
whose record is in the source library. Everything else is a proposal.

---

## 1. The problem

A publication that wants to say when something happened has, until now, had to
find out. Each one separately. The repository has three hundred documents and
no place where a biblical date lives, so every document that needed one
researched it, and nothing compared the answers.

That is `the-shape.md` §2 exactly — *two copies of a fact are a prediction that
they will differ* — and this project has already paid the prediction once, in
the neighbouring case. `guidance/sources.md` records it: *De Genesi ad
litteram* carries **no date field at all** in its work record, its Migne
edition carries `date = "1841"`, and the catena renders the work at 415 from
`text_date` in `src/sources/commentary/fragment-loci.yaml`, restated once per
fragment. One work, two dates, in two subsystems, with nothing reconciling
them. **[verified]**

Biblical dates are the same shape of fact with more consumers and worse
failure. A date is a well-formed integer, so a wrong one reads exactly like a
right one, which is `the-shape.md` §1 in its most silent form. And the wrong
answer is not merely a wrong year: it is usually a wrong *question*. Ask when
Psalm 21 belongs and there are at least three defensible answers — when David
composed it, what occasion he composed it on, and the Passion the Church reads
in it — and a corpus with one `date:` field per verse forces the first
consumer to choose one and every later consumer to inherit the choice without
seeing it.

So the corpus does not hold dates. It holds **typed temporal assertions**, and
a locus resolves to as many of them as are true of it.

---

## 2. Where chronology sits

```text
edition / citation
    ↓   guidance/versification.md
citation + versification/projection machinery
    ↓
resolved Scripture locus, in a NAMED system
    ↓   this document
SCRIPTURE CHRONOLOGY CORPUS
    ↓
zero or more typed temporal assertions
    ↓
propers, Catena, studies, web, PDF, whatever comes next
```

Chronology is **downstream of locus resolution and upstream of document
synthesis**. It is not part of a Bible edition, it is not part of a projection,
and it is not part of any publication.

The seam is deliberate in both directions:

- **Downstream of resolution**, because a chronology that had to parse
  citations would be a second citation parser, and this repository already has
  the one it needs. A consumer resolves its citation the way it already does
  and asks about the locus it arrives at.
- **Upstream of synthesis**, because a chronology embedded in a proper is a
  chronology only that proper can read.

`scripts/_chronology.py` is the whole seam. Nothing else reads
`src/sources/chronology/`.

---

## 3. What a chronology key is

```text
system + book token + chapter + verse
```

spelled exactly as `scripts/_projection.py` spells a locus: `Ps.50.3`,
`Matt.27.35`, `3Kings.6.1`. The book tokens are the canon's own, from
`scripts/_canon.py`, which reads them from the canonical edition's tracked book
index — 73 books, 1 334 chapters, 35 809 verses. **[verified]**

The **preferred shared system** is `vulgate`: the same `_projection.CANONICAL`
every tracked projection projects into, because it is the system both tracked
calendars cite in and the system the canonical edition witnesses.
`_chronology.PREFERRED_SYSTEM` names it once and is checked against
`_projection.CANONICAL` at load.

Preferred is not sole. The systems a scope may name are read from the modules
that **own** them — `_projection` owns the canonical name, `_psalms` owns
`hebrew`, `_deuterocanon` owns `greek` and `world-english-catholic` — rather
than restated here, because a list beside theirs is how lists stop agreeing.
They already had: `_commentary.NUMBERING_SYSTEMS` names `septuagint`,
`nova-vulgata` and `nab`, for which no concordance exists, and omits
`world-english-catholic`, for which one does. Chronology admits only names with
machinery behind them, and the check is **(system, book)**: `hebrew` is a
psalter numbering and may not name Matthew.

### 3.0 One fact, one place — and the gate that enforces it

**Where a safe correspondence exists, chronology is authored once at the
preferred locus and reached from elsewhere through the concordance.** Hebrew
Psalm 51 is Vulgate Psalm 50; there is one Miserere and it is dated once.

This is a **load-time gate, not a convention**: a scope naming another system
whose locus the concordance carries safely to the Vulgate is refused. So a
native scope is admissible *precisely when sharing is impossible*, and where
sharing is possible it is mandatory.

**The gate holds over the whole scope, not over its first locus.** It walks every
locus the system's witness prints inside the span. A gate that probed
`span.first` proved something about `span.first`, and admitted any span whose
opening happened to refuse — which is what it did until 2026-08-27, when the cold
audit of `2330d63a5` found it. Where a span's loci do not behave alike, the span
is refused and the author splits it.

**And what it refuses is a duplicated fact, not a safe correspondence.** The two
are not the same thing, and they come apart at exactly one locus in this
repository. The concordance carries greek Ecclus 36:16 safely to vulgate Ecclus
36:18; the fact authored natively there is the date of the *Greek translation*,
which the Vulgate unit does not hold and could not, because it dates the Hebrew
original and the Latin version. Safe correspondence says the two loci carry
corresponding text. It does not say that every fact about one is a fact about the
other.

So the gate asks which kind of other system it is looking at, of the module that
owns the name. A **psalter numbering** — `hebrew`, owned by `_psalms` — is one
psalter under two numbers: §8, one psalm with one chronology, so a native scope
there is the same fact twice whatever value it carries, and two *different* dates
for one psalm is the worse failure rather than the lesser. A **witness to another
text** — `greek` and `world-english-catholic`, owned by `_deuterocanon` — is
§3.2's "two texts, not two numberings", and native authorship there is refused
only where it would restate a claim the preferred locus already holds.

### 3.0.1 A mapping refusal is not a chronology refusal

The corpus used to return a concordance refusal as its own answer. Those are
two questions:

```text
may this locus be asserted equivalent to that one?     mapping status
does this locus have chronology at all?                chronology status
```

They are **separate axes** and an `Answer` carries both. A textually distinct
text can be dated and unmappable at once, and the standing case is the Greek
Ecclesiasticus: 1 355 of its 1 356 printed loci refuse the Vulgate because there
are two texts and not two numberings, and Gigot dates the Greek translation to "not
long after" 132 B.C. in its own right. Both are true. Before the correction the
second was unreachable, and the corpus knew it — `composition.book-of-ecclesiasticus`
carried a note warning that three dates in that article "must not be conflated",
written by an author with nowhere to put the second one.

There is still deliberately **no reverse projection**: `_projection` runs
canonical → edition, and inventing the inverse would manufacture a plausible
locus at exactly the places where the true answer is that two traditions carry
different text. Native chronology is not a reverse projection; it is a fact
authored at the locus it is true of.

### 3.1 Why substantive chronology is not translation-specific

Composition and event chronology are not facts about a translation. When
Matthew was written is the same fact whether it is read in the Douay, the Knox
or the King James, and three copies of it would be three chances to drift.
`the-shape.md` §3: reference, do not copy.

The tracked editions differ in *numbering*, and that difference is already
solved, once, by the projection layer. Substantive chronology keyed to canonical
loci and reached through that layer needs no per-edition copy — and the size of
the thing that would otherwise be duplicated is worth stating: seven editions ×
35 809 verses.

`textual-attestation` is the narrow exception because it asks about the witness
itself: an identified dated manuscript or edition proves only that the text it
prints existed by that date. It is authored once over the witness's real extent
and reached through safe mapping where possible; native authorship is used
where a distinct text cannot map. It never becomes the composition date of the
work, and §4.8 makes it a last resort rather than a second date displayed beside
better evidence.

### 3.2 Why there is no universal verse space

`guidance/versification.md` §4 settles this and this document does not
re-argue it: **a single universal verse space cannot exist, because the
disagreement is about how much text there is.** Sirach settles it — 48 of its
51 chapters differ in verse count between the tracked Douay and the tracked
King James Apocrypha, because the Latin carries expansions the Greek does not.
**[verified]** There are two texts, not two numberings.

A chronology key that resolved anyway would be the defect this apparatus exists
to catch, in its purest form: a query that succeeds, returns a well-formed
date, and has answered about different text than the caller asked about. So the
concordance goes on refusing, and says which of the two kinds of refusal it is.

What changed on 2026-08-27 is what that refusal *means*. It is reported on the
mapping axis and it no longer suppresses the answer: where the corpus holds
chronology authored natively at the asked locus, the query returns it **and**
the refusal. Refusing to equate two texts is not a reason to say the second one
is undated.

**Both axes answer, always, and the chronology axis only ever speaks chronology.**
The first correction separated the axes for the locus that *has* chronology and
left the locus that has none still answering `textually-distinct` to the question
"is this dated?" — a mapping word standing in the chronology axis, on ten native
loci with no route to anything else. A native locus whose mapping refuses now
reaches an authored gap row scoped in its own system, and otherwise the honest
default of §9. Two consequences bind:

- **a native scope is bounded by its own witness, not by the canon.** `EsthGr` is
  a book the Greek witness prints and `scripts/_canon.py` has no row for, and
  while scopes were checked against the canon no locus in it could be given any
  status at all;
- **a mapping word is never a chronology status.** `not-alignable` and
  `textually-distinct` belong to the mapping axis. They may appear in `gaps.yaml`
  only where an author is recording what the concordance says, never as an answer
  to whether a locus is dated.

And a successful mapping does not erase a native fact either: where a locus both
corresponds safely and carries chronology authored in its own system, the query
returns both.

---

## 4. Profiles

A date in this corpus is a date **under a profile**. An **evidence profile** is
the authority and admissibility policy under which claims are authored. A
**cascade profile** owns no claims; it selects among evidence profiles by a
declared rule. `src/sources/chronology/profiles.yaml` holds both kinds, and
every returned assertion still names the evidence profile under which its
claim was authored.

There are two evidence profiles and one cascade:

- **`catholic-traditional-v1`** — the received traditional Catholic apparatus;
- **`catholic-critical-v1`** — source-backed Catholic critical chronology and
  broad textual-history horizons;
- **`catholic-comprehensive-v1`** — the default cascade, traditional first and
  critical second for each relation independently.

The top-level `default_profile` declaration is semantic state. Omitting a
profile resolves through that one declared cascade; it never unions all known
evidence profiles. An explicit `catholic-traditional-v1` query has exactly its
former meaning. Sections 4.1–4.7 specify that traditional evidence profile;
§4.8 specifies the other two.

### 4.1 What it asserts, and what it does not

It asserts the chronology a traditional Catholic apparatus states about
Scripture. It does **not** assert that every traditional calculation has been
dogmatically defined; the Church has defined very few of them, and a profile
that implied otherwise would be making a claim about the Magisterium in order
to make a claim about a year.

It is **not** normalised to modern archaeological, Egyptological,
Assyriological or critical-historical chronology, and a divergence between this
profile and modern scholarship is **a profile boundary, not an error in
either**. Where the two diverge the corpus keeps the traditional figure and
says, in the assertion's own note, that it is a traditional figure. A modern
chronology, if ever wanted, is a **separate profile with its own id** — never a
silent correction of this one, and never an edit of an existing assertion.

The id ends in a version because **a change of authority policy is a new
profile, not an edit**.

### 4.2 The authority hierarchy

Read in order. A lower rank is consulted only where every higher rank is
silent, and a higher rank never yields to a lower one because the lower one is
more precise. **Precision is not authority** — the date model keeps `precision`
apart from the claim's `basis` and its sources for the same reason.

This is an **authoring and review hierarchy**, not a rank guessed by the query
engine from a source id. Source-library records do not presently carry a
chronology authority rank: the researcher applies the hierarchy, records the
reviewed result as `preferred`, `alternate`, or `disputed`, and explains any
non-obvious settlement in the claim note. The loader proves that every source
exists and that the disposition set is structurally coherent; it does not
prove that a human assigned the right rank. Deterministic resolution begins
from that reviewed corpus decision. Automating the earlier judgment would
require a separately reviewed source-to-rank registry, not a filename rule.

| Rank | Authority | What this repository holds |
| --- | --- | --- |
| 1 | Scripture's own chronological and relational statements | `src/sources/bibles/` |
| 2 | Roman liturgical witnesses, where they make a chronological claim | `src/sources/calendars/` |
| 3 | The received Catholic biblical apparatus, edition-identified | Haydock's Douay-Rheims commentary |
| 4 | Patristic and early ecclesiastical chronological testimony | Eusebius, Jerome |
| 5 | Traditional Catholic commentators and chronologists | Cornelius a Lapide |
| 6 | Later traditional Catholic reference works | The 1907–1914 Catholic Encyclopedia |
| 7 | Project derivation from the above | a claim carrying a `derivation`, with its rule and inputs |

Rank 2 is silent far more often than it speaks. **A feast's date is not a
chronological claim.** The Roman books keep the Annunciation on 25 March; they
do not thereby assert the year, and reading a calendar as a chronology would
manufacture dates out of a liturgical arrangement.

### 4.3 What is not an authority

Three, named because they are the ones that would otherwise arrive silently.

- **Ussher.** May be cited as comparison, and may be *reported* where a ranked
  Catholic source itself prints his figures — Haydock does, and that printing
  is Haydock's testimony, recorded as such. Ussher is never the source of
  record, and **no assertion may name him alone**. The reporting is a single
  named exception with a written scope, and it does not generalise: §4.5.1.
- **Modern critical chronology.** Not consulted, not used to adjust a
  traditional date, not treated as a correction. See §4.1.
- **Any model's unsourced recollection.** Never an authority at any rank. A
  date nobody read is `research-pending`, which is a status this corpus can
  hold — and the reason it can hold one is precisely so that this rule can be
  obeyed without leaving a hole.

### 4.4 When sources disagree

**Preserve the disagreement.** Every sourced claim is kept with its own
provenance and a disposition:

| Disposition | Meaning |
| --- | --- |
| `preferred` | the claim the profile displays first; needs a strictly higher authority rank than every alternate, or an explicit note saying what settles it |
| `alternate` | a sourced claim not displayed first, kept queryable with its provenance |
| `disputed` | a sourced claim in unsettled disagreement; **no claim on that subject is preferred while any is disputed** |

The loader enforces the structural consequences of all three: more than one
`preferred` under one profile is a load error, `preferred` beside `disputed` is
a load error, and two claims with neither is a load error, because silence
about which is which is the thing that later reads as a decision nobody made.
The rank judgment itself remains reviewed authored data, as §4.2 states.

Forbidden in the candidate set: numeric confidence, model scores, and
harmonising two claims into a third nobody asserted. The separately reviewed
reader estimates of §10.3 orient the reader without becoming candidates or
settling their disagreement.

### 4.5 Admissibility, which is not rank, and is decided before it

The hierarchy above answers **which admissible testimony wins**. It cannot
answer **whether a particular printed number belongs in this profile's answers
at all**, and reading it as though it could is how a modern-critical figure
reprinted in a Catholic reference work arrived as traditional chronology: the
work sits at a rank, so everything it printed was treated as ranked testimony.

The governing rule spans reviewed authorship and machine enforcement:

> A chronology value may be returned as a candidate answer under
> `catholic-traditional-v1` only when **both the source and the basis of that
> particular value are admissible under the profile**. The source test asks who
> is speaking. **The basis test asks what the source says the value rests on:**
> the value is refused where the work carrying it *presents* it as resting on a
> method the profile excludes — naming the warrant, adopting another's
> reckoning, or declaring the method of the table it prints.

Source admissibility and rank are reviewed at authoring time and encoded in
`answerability`, `disposition`, and the explanatory note (§4.2). The
machine-enforced portion in `profiles.yaml` and `_chronology.py` validates the
disclosed `basis_class`, answerability state, provenance existence, and
disposition coherence. It does not infer source eligibility from an id.

**It is a disclosure test, and it is not a provenance audit.** Where a ranked
Catholic work prints a conventional year as settled and states no method for it,
the profile answers with that year and does not go behind the work. Reid's
"Samaria … was not taken till 722 B.C." is answered with; Sloet's "722-1" for
the same event is refused, because Sloet says of his own table that it works
"in conjunction with the data of profane history" after "the deciphering of the
Assyro-Babylonian inscriptions". Both numbers descend from the same Assyrian
eponym canon.

That is a **maintainer's decision of 2026-09-02**, and its reasoning is written
out in `profiles.yaml` under `admissibility.decision`, which governs. In short:
the rule was *stated* as a method test — inadmissible if the method behind the
value is excluded, "whoever prints it" — while the corpus *enforced* the
disclosure test, and an independent cold review found the two apart. A method
test applied faithfully would disqualify very nearly every absolute B.C. year in
Old Testament history, 722/721 included, leaving the profile able to state
almost nothing but Scripture's relative sequence. The disclosure test is the
operative policy; the narrowing is deliberate, and reversing it is a new profile
id under §`versioning`, not an edit.

Two clauses do the work at the edges, and both live in `profiles.yaml`:

- `disclosure_is_read_not_inferred` — the disclosure must be **read and quoted**
  in the claim. It is the sentence carrying the value, the declared method of
  the table printing it, or another place in the same work saying in terms whose
  reckoning that same figure is. This project's own knowledge of where a date
  really comes from may never supply it.
- `corroboration_is_not_the_ground` — a source may name a material or modern
  datum as *corroborating* a value it reaches on other grounds, and that is not
  the shape refused. Where the excluded warrant is the only one offered, the
  value is refused (Souvay's inscription of Nabonidus, at Nahum 2-3). Where the
  source argues from an admissible ground and adds the other as confirmation, it
  stands (Howlett's "from what Josephus says, and the evidence of the coinage",
  at the death of Herod Agrippa, with Prat reaching the same year from Acts and
  Josephus alone). A claim taking the corroborative reading **must show the
  admissible ground it says is primary**, in its own note.

Three consequences, each of which the corpus has actually been got wrong by:

- **Method/basis matters.** Every claim carries a `basis_class` naming the kind
  of ground its source discloses for the value, and the profile says which
  classes it answers with. `scripture`, `liturgical`, `patristic`, `traditional-catholic`,
  `reported-traditional` and `derived` are admissible. `modern-critical`,
  `profane-harmonisation`, `reported-excluded`, `rejected-by-source`,
  `refusal-to-date`, `comparison-only`, `superseded` and `unresolved` are not.
  A class the profile does not declare is a load error, not something to
  interpret.
- **A Catholic author's own voice is not a basis.** Where the source's own
  words show the value explicitly derived from, harmonised to, or adopted from a
  chronology this profile excludes, it is not answerable — whatever the rank of
  the work that prints it, and whatever voice it is printed in. **Catholic
  publication context does not make a modern or secular chronology
  traditional.** Drum's "as Briggs surmises" is such an adoption and Psalm 73 is
  refused on it; the same article's dating of Psalm 82, which names no method and
  rejects Briggs rather than adopting him, is answered with. The difference is in
  the two sentences, not in this corpus's opinion of the two psalms.
- **Admissibility is determined before rank.** Rank governs the reviewed
  disposition of admissible evidence;
  rank never makes an inadmissible methodology admissible. There is no rank at
  which an excluded basis becomes answerable, no rank-6 exception, and no
  rank-6-only rule: the rule reads identically at rank 1 and at rank 6. In code
  `_candidates` gates every claim before `sort_key` orders the already-reviewed
  dispositions; `sort_key` does not compute an authority rank.

`unreviewed` was the transitional class. It is what a claim authored before
this contract carried, and it was admissible while the debt was being worked
off, on the ground that the rule those claims were authored under was that only
ranked traditional sources may be cited — which is a fact about their SOURCES
and settles nothing about their BASES, the very confusion §4.5 exists to end.
**The debt is empty.** The basis-ruling lane of 2026-09-01 emptied it down to
five claims and named them rather than guessing at them; the completion lane of
the same day ruled all five, and
`src/sources/chronology/profile-contract-corrections.tsv` row PCC-08 records
what each was ruled and on which sentence of its source.

**The transitional admission is therefore withdrawn, and the contract is now a
gate rather than a report.** `unreviewed` is `admissible: false`, and the
profile's `unstated` basis class is `unresolved`, which is inadmissible too. A
claim authored with no `basis_class` is a **load error**, so `query`, `build`,
`check`, `coverage` and every other consumer refuses it — not `validate` alone.
Until 2026-09-01 the profile's `unstated` was `unreviewed` and `unreviewed` was
admissible, so a claim authored with neither field was silently a default answer
on a basis nobody had classified, and `validate` reported the count and failed
on nothing. A number nobody has to act on is a dashboard, not a control;
`src/sources/chronology/profile-contract-corrections.tsv` row PCC-18 records the
change and why the loader was chosen over the command. The class stays declared
so that naming it explicitly is refused by name rather than as a typo.

#### 4.5.1 The Ussher reporting exception is narrow, and named

Haydock prints Usher's Anno Mundi figures. That printing is Haydock's
testimony, and it is recorded as such — so the basis is `reported-excluded`,
which is inadmissible, and one **named** exception lifts it:
`ussher-reported-by-a-ranked-catholic-source`, declared in `profiles.yaml`.

Its scope is written down there and is exactly this: the source of record is
the ranked Catholic work that printed the figure, the claim records the
printing as that work's testimony, Ussher is never the source of record, no
assertion may name him alone, and the claim is answerable **at the reporting
work's rank and never higher**.

**This is not a general licence for any chronology printed in a Catholic
work.** It names Ussher and no one else, and does not extend by analogy to
Sayce, Driver, Wellhausen, Sloet, or anyone else. The loader enforces the
narrowness rather than asking a reader to observe it: a claim naming this
exception whose basis class is anything but `reported-excluded` is a load
error, and an exception declared over a class that is *already* admissible is a
load error too, because an exception that lifts nothing reads as though it
lifted everything.

### 4.6 Answerable chronology is not the same thing as preserved evidence

The corpus holds figures it must not answer with. Until this axis existed the
only place to put one was beside the answers with a note asking not to be
believed, and **every default consumer read the answer and none read the note**.

| `answerability` | What it means |
| --- | --- |
| `answerable` | may be returned by a normal query as candidate chronology: explicit Scriptural chronology, admissible traditional Catholic chronology, and admissible traditional alternatives and disagreements |
| `preserved` | retained for provenance, history, comparison, methodology, rejection or audit traceability, and **excluded from the default candidate set** |

Preserved is the state for a modern-critical figure printed by a Catholic
source, secular harmonisation this profile excludes, chronology the source
itself rejects, a source's refusal to assign a date, a comparison-only figure,
and a superseded figure kept so the record can be traced.

This is **a separate axis from `disposition`**. `alternate` and `disputed` are
positions *within* the candidate set and leave a claim answerable; neither was
ever a way to half-exclude one. A preserved claim may not be `preferred`, and
preserved claims take no part in the one-preferred-per-subject arithmetic of
§4.4, because that arithmetic is about what the profile answers with.

The two states cannot contradict the profile. A claim asserting that it is
answerable on a basis its profile excludes is **a load error**, not a claim
with a bad note — it is two statements that cannot both be true.

#### 4.6.1 A refusal to date is not a date

A source statement refusing to assign a date is not a chronology date
assertion. It may support a methodological note, source-specific negative
evidence, an undated state where this corpus permits one, and provenance. It
may **not** be returned as a date candidate, and a locus whose only claim is a
refusal is not dated.

#### 4.6.2 The exclusion is structural, not a note

**A note that says "do not display" is not a control.** If a figure is not
answerable, the query layer excludes it, decided by the profile, in code:
`_chronology._candidates` is the single gate every gathering loop passes
through, so there is no second path by which preserved evidence reaches a
default consumer.

```text
answerable claims
    → returned in the default chronology candidate set

preserved non-answerable evidence
    → inspectable through the provenance/detail/audit surface
      (`chronology(..., evidence=True)`,
       `tools/tpt scripture-chronology query <locus> --evidence`)
    → excluded from the default candidate set
```

**Default consumers receive only answerable chronology.** Comparison and
provenance views may expose preserved non-answerable evidence, and have to ask
for it.

**A surface that returns both must say which is which.** `--evidence` returns
answers and preserved evidence in one list, so a row whose `answerability` is
not `answerable` carries that word beside its disposition — `alternate
(preserved)` — in the human output, exactly as `--json` carries the
`answerability` field. `disposition` alone never says it: a preserved figure
and a live alternative are both `alternate` (§4.6), and a reader who cannot
tell them apart is reading the default's exclusion as a ranking.

### 4.7 Profile policy is production semantic state

A profile edit can change the meaning of hundreds of claims whose files nobody
touched, because it decides which stored claims are candidate answers. So
`profiles.yaml` is **production semantic state and participates in the semantic
diff**, not configuration standing beside the corpus.

`scripts/chronology_review_diff.py` carries two sections for it:

- `profiles` — every leaf of every profile, keyed by path, with prose
  whitespace collapsed so a reflowed block scalar compares equal and a changed
  rule does not. Each row names the facet that moved: `authority-hierarchy`,
  `admissibility`, `reporting-exceptions`, `answerability`, `conflict-policy`,
  `display-rules`.
- `answerability` — every claim whose candidate eligibility changed, including
  the ones that changed **only because the profile changed**. Those rows are
  marked `profile-only`, and they are the semantic impact surface a reviewer
  cannot get from a file diff.

Both are computed by the diff tool from the dumped structure rather than by
either revision's loader, for the reason that tool's docstring already gives:
a base revision that predates the axis has no code to ask.

### 4.8 Critical evidence and comprehensive fallback

`catholic-critical-v1` is a **separate evidence profile**, not a correction to
`catholic-traditional-v1`. It admits Scripture's own statements, direct
historical or textual anchors, current edition-identified Catholic biblical
apparatus, and identified critical scholarship, in that order. Official
Catholic introductions are the stable reader-facing baseline, but their
editorial judgments are not thereby magisterial definitions. More specific
source evidence outranks a broader survey, and every hedge, competing range,
conditional date, and open horizon remains visible.

Its broad coverage claims are still positive, sourced temporal assertions.
Silence, a refusal to date, an author's presumed lifetime, narrative setting,
canon closure, earliest attestation, and a containing anthology do not become
composition dates because a consumer needs one. A source may support
`final-formation` where it dates the editorial assembly or received form of a
work. As a last resort, an identified dated witness may support
`textual-attestation`, saying only that the text is attested by then. Neither
relation may be relabelled `composition`, `narrated-event`, or any other
question.

`catholic-comprehensive-v1` is a **cascade profile**. For each relation
independently, it takes the first evidence profile in
`fallback_profiles` that supplies at least one answerable assertion at the
locus. All answerable alternatives from that selected leaf remain candidates;
the cascade does not choose one claim, combine ranges, or mix evidence profiles
within the same relation. A gap or preserved non-answerable claim in an earlier
profile does not stop fallback. A traditional gap therefore can never be
reinterpreted as a critical event date; the critical profile must supply an
answer under the relation its source actually supports.

After that per-relation selection, `textual-attestation` is a **global last
resort**. If any selected answerable assertion under another relation actually
positions or bounds its subject in time, the query omits every attestation
assertion and its `resolved_profiles` entry. A duration says how long and a
month-day with no year says where in a recurring year; neither suppresses the
fallback because neither locates the subject on a chronology. Attestation
therefore remains beside those useful but non-positional assertions. This
precedence applies to explicit evidence-profile queries as well as cascades; a
preserved claim never suppresses the fallback. It makes the source hierarchy
deterministic without pretending that a late edition date is better evidence
of composition than a sourced composition, formation, or event date.

Every returned assertion retains its leaf `claim.profile`. The answer also
exposes the requested cascade as `requested_profile` and the evidence profile
selected for each returned relation as `resolved_profiles`. A claim naming a
cascade id is invalid: a cascade owns selection policy and no evidence.

Gap rows are **evidence-profile-scoped**. The current traditional gap corpus
belongs to `catholic-traditional-v1`; its silence neither leaks into
`catholic-critical-v1` nor blocks the comprehensive cascade. Adding a critical
gap is negative evidence within the critical profile only, never a substitute
for the positive assertion the comprehensive coverage contract requires.

Every enumerable system must therefore be able to reach an explicit sourced
attestation extent for each of its loci: through safe sharing where the
concordance establishes it, and through a native extent for text the concordance
correctly refuses to identify. The fallback names the dated witness and its
source record. A system name with no enumerable witness remains outside this
promise rather than receiving a fabricated universal scope.

---

## 5. The temporal relations

The vocabulary is closed. `_chronology.RELATIONS` holds it and an unrecognised
relation is a load error.

| Relation | What it answers |
| --- | --- |
| `composition` | when the text was written |
| `final-formation` | when a composite or anthology reached the editorial form the source dates |
| `textual-attestation` | when an identified witness establishes that the text existed, without asserting when it was written |
| `traditional-attribution` | the reference era of the author or figure named by a received attribution, without assigning the text a composition date or historical occasion |
| `narrated-event` | when the event the passage narrates happened |
| `utterance` | when the words the passage quotes were spoken |
| `historical-setting` | the occasion tradition associates with the text |
| `superscription-setting` | the setting the biblical title itself asserts |
| `retrospective-event` | an earlier event the passage explicitly recalls |
| `prophecy-given` | when the oracle was uttered |
| `prophetic-referent` | the later event tradition reads it as prophesying |

The distinctions are the point of the corpus, so they are stated as
prohibitions:

- **`prophetic-referent` is not `narrated-event`.** Psalm 21 is not a report of
  the Passion. A corpus that could not say so would have David narrating
  Calvary as history, and the resulting page would be fluent, confident and
  false.
- **`composition` is not `historical-setting`.** When a text was written and
  what occasion it is about are different events, frequently centuries apart.
- **`traditional-attribution` is neither of those.** A Davidic title can point
  to David's era without naming the crisis behind the poem or establishing
  when its received wording was written. The assertion must name its temporal
  subject: a regnal span is an orientation to the attributed figure, not a
  claim that every attributed poem falls inside that reign.
- **`final-formation` is not `composition`, canon closure, or earliest
  attestation.** A source dating assembly of the received work says when that
  form came together, not when every constituent was written; closure and
  attestation support only the bound their source actually states.
- **`textual-attestation` is not `composition` or `final-formation`.** It is a
  terminus supplied by an identified witness: the text existed by the attested
  date. It does not say when the verse was written, assembled, or first
  circulated, and every display must name this relation explicitly.
- **`superscription-setting` is not `composition`.** A title is *evidence*
  about a setting. It is not proof of a year, and it settles no editorial
  question about authorship.
- **`utterance` is not the quoting passage's `narrated-event`.** When the
  Gospel reports Our Lord quoting Psalm 21, the psalm's utterance and the
  Gospel's narrated event are two assertions on one locus, not one.
- **`retrospective-event` is not `narrated-event`.** A passage that recalls the
  Exodus does not narrate it.
- **`utterance` is not a later recitation.** The words a passage quotes were
  spoken when the passage says they were; a psalm sung again centuries later
  is being received, not uttered. Drum's "Psalms" says Our Lord "recited the
  Hallels at the last Passover", and no Gospel quotes them there ("a hymn
  being said", Matthew 26:30). Binding Psalms 112–117 (Vulgate) to the Last
  Supper as `utterance` would date their eighty-five verses by an act of
  reception, and a page would print it as when they were spoken. The
  corpus therefore holds no such binding (2026-10-01, closing an enrichment
  the population lane of 2026-08-26 left unowned); liturgical reception is
  not a temporal relation of the text.

Additional relations may be added when research proves one semantically
necessary. Synonyms may not.

---

## 6. Events, held once

An **event** is a reusable temporal subject: an id, a title, an optional
parent, and zero or more dated claims (§6.1).
`src/sources/chronology/events.yaml`.

```yaml
- id: life-of-christ.crucifixion
  title: The Crucifixion of Our Lord
  parent: life-of-christ.passion
  dates:
    - profile: catholic-traditional-v1
      disposition: preferred
      date: {precision: year, from: {year: 33, era: ad}}
      sources: [passage....]
```

*(The shape is real; the year is an illustration and asserts nothing.)*

**An event is dated once and bound from every locus that needs it.** If the
four Gospels narrate the Crucifixion, there is one Crucifixion event and four
sets of bindings — not four dates. A **binding carries no date at all**, and the
loader refuses one that tries to, because that is the exact door through which
parallel passages acquire parallel dates that then drift. This is
`the-shape.md` §2 applied to the one fact this corpus exists to hold once.

The same event is bound from an Old Testament prophetic locus under
`prophetic-referent`, without anything implying that the psalm was composed on
Good Friday.

Events may nest (`parent`), for grouping only. The loader refuses a dangling
parent and refuses a cycle. Do not grow an ontology ahead of a consumer that
needs one.

### 6.1 A subject may be named without being dated

**An event may hold zero claims.** Naming a subject and dating it are two acts,
and requiring the second of every event meant the only claim on a subject could
not be withdrawn without deleting the subject — which cannot be done at all
where bindings name it and other claims are measured from it. The live cases
are `israel.monarchy.saul-accession`, whose one claim was a modern
reconstruction §4.3 excludes, and
`israel.exile.ezechiel.death-of-the-prophets-wife`, whose one claim encoded
containment as an offset (§10.0); both claims are withdrawn and both subjects
stand.

Such an event **asserts nothing and returns nothing**. Omit `dates`; an empty
list is refused, here as everywhere. A binding may name it — `bindings.yaml`
asks only that the event is declared — and a `relative` date may be measured
from it, because an anchor is checked for existence and never computed with
(§10.0). A binding to it therefore contributes no assertion, so the loci it
reaches keep whatever else reaches them and nothing moves in coverage: the
accession verses answer `composition-only` from their book's composition unit.
**[verified]** `validate` remarks on such an event exactly as it does on any
event no binding reaches (§16) — a remark, and not an error. A *dated* event no
binding reaches is held for a stated reason — the anchor or derivation input
other claims are measured from, or a subject no passage of Scripture narrates —
and `UnboundEventTests` in `tools/tests/test_chronology.py` declares each one
with its reason, in both directions, so a newly unbound event is dispositioned
rather than remarked on and forgotten.

**A textual unit still requires a claim**, and the loader refuses one without.
A unit exists only to carry a textual-history date over an extent, so a dateless
unit would be a scope asserting nothing about the text it names.

**This is not `research-pending`.** That is a status a *locus* has when no
ranked source has been inspected for it (§9); a claimless event is a *subject*
this corpus holds and dates nowhere. One corpus carries both at once, and a
consumer meets them differently — the subject as silence, the locus as a word
on the verse.

---

## 7. Textual units, and how they inherit

A **textual unit** has an explicit extent and one textual-history relation:
`composition`, `final-formation`, or `textual-attestation`.
`src/sources/chronology/composition.yaml` retains its legacy filename. A scope
may be a whole book, a chapter, a run of chapters, or a verse range.

A unit reaches **every verse inside its scope**, so a book-level claim needs no
row per verse: one unit for the Gospel of St Matthew covers 1 071 verses
without 1 071 rows. **[verified]** That is `the-shape.md` §3 — reference, do
not copy — and it is also the only way this corpus stays reviewable.

**The narrowest answering unit covering a verse wins within one relation and
evidence profile.** Units under different relations may coexist; a cascade
selects profiles only after candidates are gathered. Two units of *equal* width
under the same relation and profile over one verse are a **load error, not a
tie**: nothing here may pick between them, because choosing the first, or the
most recently edited, would be a date resolving successfully and wrongly with
no signal at all. The author says which unit owns the text.

**Inheritance must be semantically honest.** It exists because a textual claim
applies across the extent its source dates — not to make a coverage number look
better. Three consequences are binding:

- **An anthology gets no single composition date.** The Psalter in particular
  is not one book written at one time, and giving it one composition unit in
  order to reach every verse would be exactly the abuse this paragraph forbids.
  A source may date the anthology's editorial assembly as `final-formation`,
  which reaches the extent only under that relation. §8.
- A composite work whose tradition distinguishes its parts gets units at the
  size tradition distinguishes, not at the size that is convenient.
- A formation horizon does not propagate backward into the writing dates of
  the constituent units. If the source does not date the constituents, their
  composition remains unstated.
- An attestation extent is the text an identified dated witness actually
  contains. It establishes “exists by,” not a start date, and does not propagate
  beyond that witness through an unsafe correspondence.

A query reports whether an assertion reached the locus **directly or by
inheritance**, so a consumer can tell a statement about this verse from a
statement about its book.

---

## 8. The Psalter

The psalter is the case every simplification breaks on, and four separate
things are load-bearing here.

**Traditional authorship or attribution ALONE never establishes a
`historical-setting`.** That a psalm is "of David" — or that a ranked source
says David wrote it — supports authorship, and it may support a `composition`
claim to the degree an inspected source actually dates or bounds the writing.
It does not establish the occasion the psalm was written on, or the event it is
historically about. A `historical-setting` needs a source that actually
identifies an occasion, or an explicit deterministic derivation from evidence
that does.

The rule had been applied in both directions at once. Ps 88 refused an
authorship-derived setting and said so in its own note — "this corpus does not
convert an authorship claim into an occasion" — while Ps 21 carried one whose
note conceded the title "names no occasion" and then took the occasion to be
"the reign of David itself", which is the attribution restated. Ps 21's was
withdrawn on 2026-08-27. Removing a `historical-setting` does not disturb a
`prophetic-referent` over the same psalm: they are different relations, and Ps
21 keeps the Passion referent it was authored for.

**An attribution's era must not disappear with the unproved occasion.** Use
`traditional-attribution` when an inspected title or received witness names
the figure and an inspected chronological source dates that figure's era.
The binding cites the attribution; the reusable temporal subject cites the
date. Display the subject and its qualification with the date. In particular,
David's regnal years orient a Davidic psalm without dating a pre-accession
episode to his reign. An anonymous, Sabbath, Korahite or other heading never
acquires a Davidic date merely because the containing book is the Psalter.
Identify the witness and the extent of the extract. At Psalm 94 the Clementine
includes the title in verse 1. The Douay text in Gutenberg 1581 prints the
title on its own line before verse 1, outside the numbered verse extract.

An anonymous heading does not itself settle received attribution. Psalm 118
has no Davidic heading in the tracked Douay, but the inspected Haydock note
reports its general attribution to David while preserving several proposed
occasions. That evidence supports attribution alone. Psalm 136's represented
Babylonian lament likewise has a historical setting after Jerusalem's fall
independent of whether its words were composed prophetically, in captivity,
or at the return. Its explicit recollection of the destruction at verse 7
receives a separate `retrospective-event` binding; that event's absolute dates
do not become dates of every verse or of the writing.

**It is an anthology.** It has no single composition date and this corpus will
not give it one. Composition units are authored per psalm, or per group where
tradition groups them. A profile may assert a `final-formation` horizon over the
collection only where an inspected source actually dates that assembly; a
source saying merely that the psalms span pre-exilic and post-exilic periods
does not supply one.

**Its numbering is already solved and must not be re-solved.** The Miserere is
Psalm 50 in the Vulgate system and Psalm 51 in the Hebrew, and it is **one
psalm with one chronology**. Chronology is authored at `Ps.50` and a query in
Hebrew numbering reaches it through `_psalms.convert_point`, which the psalm
concordance drives. Authoring both would produce two chronologies for one
psalm, and `scripts/_psalms.py` opens by recording what happened the last time
this fact was restated: the copies *"disagreed, and gave Hebrew 10 and 115 the
last verse of the Vulgate psalm hosting them rather than their own."*
**[verified]**

**A title is evidence, not a date.** A biblical superscription is recorded as
`superscription-setting` — what the title itself asserts — and never promoted
to `composition` because it is available. Where tradition reads a further
occasion into a psalm, that is `historical-setting`; where the Church reads the
psalm of Christ, that is `prophetic-referent`. One psalm can carry all four
kinds at once, which is the whole reason the model is many-valued.

---

## 9. Statuses: what a locus has when it has no date

**Absence is data and must have somewhere to live**, or it will be filled —
`the-shape.md` §4. Every locus of the **Vulgate/Clementine primary universe**
reaches exactly one status, and the coverage report refuses to load if the
statuses do not account for all 35 809 of them. That universe is named, not
assumed: it is not the whole of Scripture this layer can address (§9.3).

**Chronology status answers whether a substantive assertion APPLIES, not how it
arrived.** A scoped assertion true of every verse in its scope is true of each
of them; that it was authored at the scope rather than at the verse is
provenance, it rides on every returned assertion as `inherited`, and it decides
nothing. Before 2026-08-27 `dated` was defined as "at least one **direct**
substantive assertion", which said two wrong things: a whole-book
`prophecy-given` over Ezechiel left 271 verses looking undated though the oracle
applies to every one of them, and a directly authored composition unit alone
would have reported event chronology nobody had researched.

| Status | Meaning | Authored? |
| --- | --- | --- |
| `dated` | at least one event, setting, utterance or prophecy assertion applies, direct or inherited; attribution alone does not earn this status | earned |
| `composition-only` | composition and/or final-formation applies without an event assertion; an attribution may accompany it | earned |
| `attestation-only` | textual attestation applies without composition or an event assertion; an attribution may accompany it | earned |
| `attribution-only` | only a traditional attribution's era applies; no textual-history or event date is supplied | earned |
| `research-pending` | nothing has been inspected for it yet | the default |
| `undated-in-tradition` | ranked sources inspected; tradition dates nothing | `gaps.yaml` |
| `not-alignable` | the locus cannot be safely addressed from the asking system | `gaps.yaml`, or returned live by the concordance |
| `textually-distinct` | another tradition carries different text, not a renumbering | `gaps.yaml`, or returned live |

The last two are **mapping** answers, and where they arrive live they belong to
the mapping axis (§3.0.1), not to the chronology axis. Do not read
`not-alignable` as "undated", and do not read `research-pending` as "the
projection refused".

`composition-only` was called `inherited` until 2026-08-27 — a directness word
doing a scope job, and the same word the per-assertion provenance flag uses. It
is now a legacy status name for composition-history-only: it includes
`final-formation` as well as `composition`, without pretending that final
formation is first composition. `attestation-only` is deliberately separate:
it makes the comprehensive profile's exact-witness last resort visible rather
than making a printing date look like textual production. Coverage reports the
provenance split (`substantive_by_provenance`: direct-only, inherited-only,
both) beside the statuses rather than inside them.

`research-pending` is **the honest default and is not authored**. A corpus that
had to write a row for every unresearched verse would be 35 809 rows asserting
nothing, and the rows would then be mistaken for coverage.

These words are deliberately **not** `_projection`'s (`absent`, `unrecorded`,
`displaced`, `split`, `merge`, `renumber`). Those say things about where *text*
is. A verse can be present, aligned and perfectly addressable and still have no
date, and a word that meant both would hide one of them.

### 9.1 A headline percentage is forbidden

`coverage` reports every category and no single number. "100% covered" is true
of a corpus that has researched nothing, if the thing being counted is keys in
a file. A consumer that wants a headline builds it from the categories, in
sight of them.

### 9.3 The universe is named, not assumed

Coverage is reported over three dimensions, because one number over an
unexamined universe is how a corpus claims completeness it has not got.

1. **The Vulgate/Clementine primary universe** — 35 809 loci. Complete
   accounting: every one reaches exactly one chronology status.
2. **Additional native loci per named system** — loci a system prints that the
   concordance refuses to carry to the preferred system, and which are
   therefore additional text rather than the same text renumbered. An alternate
   numbering of a safely corresponding locus is **not** new Scripture and is
   not counted. Neither is a locus already counted under another system: the
   World English Catholic edition re-divides the Greek, and 2 088 of the 2 094
   loci it prints reach it, so counting those again would count one text twice.
3. **Cross-system mapping status** — safely shared, textually-distinct,
   not-alignable — reported as its own axis, never as a chronology status.

At the time of writing the corrected universe is 35 809 + 1 356 (`greek`) + 6
(`world-english-catholic`) + 0 (`hebrew`, whose psalter is wholly shared) =
**37 171**. A system this repository can name but cannot enumerate is reported
as `enumerable: false` and is a reason the coverage requirement stays open, not
a thing to leave out quietly.

The comprehensive profile's exhaustive-resolution contract is restricted to
those **37 171 unique, enumerated loci**: each valid locus must receive at least
one answerable `Date` that positions or bounds its subject in time — a dated
day, year, approximate year, range, interval, relative position, one-sided
boundary, or broad sourced textual-history horizon. `month-day` without a year
and `duration` remain useful temporal assertions but do not satisfy this gate.
`textual-attestation` may satisfy the invariant as a last resort, but its answer
must say that the date is evidence of existence and not the date the verse was
written. The contract makes no completeness claim for named but unenumerable
systems, and an invalid or out-of-canon citation remains `Unresolved`. If an
enumerated witness changes, the count and the invariant's tested universe
change with it; neither is silently extrapolated to “the Bible.”

### 9.2 Every enumerable locus now has a positive temporal answer

Under `catholic-comprehensive-v1`, every locus in the 37 171-locus distinct
content universe has at least one answerable positional date or bound.
**[verified]** That includes 1 356 Greek-native loci and six
World-English-Catholic-native loci outside the 35 809-locus Vulgate primary
universe. The broader address universe likewise resolves all 42 589 supported
printed addresses. `--require-date` enforces both statements from the tracked
witnesses rather than from a presumed dense chapter range.

The result does **not** mean every verse has a known composition or narrated
event date. Where stronger evidence is silent, the final assertion is
`textual-attestation`: an exact tracked witness proves that this text existed
at that witness's date. The `attestation-only` status keeps that modest result
visibly separate. Traditional-only queries also retain their sourced gaps;
the comprehensive cascade does not rewrite them.

Nor does it mean “every Bible” or every numbering system. `nab`,
`nova-vulgata`, and `septuagint` are named but not enumerable from a tracked
witness/concordance here, so both coverage formats disclose them and the
exhaustive contract excludes them. Adding or changing a witness changes the
tested universe.

The guards live in `tools/tests/test_chronology.py`: every gap row names a
source record; exact-witness assertions are checked against loci the witness
actually prints; invalid query addresses cannot inherit a containing scope;
and both universes must pass `--require-date`. A positive count cannot be
manufactured by a duration, recurring month-day, dangling relative/boundary
anchor, or non-answerable preserved evidence.

---

## 10. Dates

A date is structured. A display string is carried beside it and is **never the
machine truth**.

```yaml
basis: >-
  The Catholic Encyclopedia's article on the book states it, and refuses to
  settle between this and the later date it also reports.
sources: [artifact.catholic-encyclopedia.volume-10.new-york-1911....]
date:
  precision: interval
  from: {year: 40, era: ad}
  to:   {year: 45, era: ad}
  label: "between A.D. 40 and 45"
```

*(Structure, not assertion.)*

| Precision | Endpoints |
| --- | --- |
| `day` | one point, with month and day |
| `month-day` | month and day, **year unknown** |
| `year` | one point, exact |
| `approximate-year` | one point, the source's own "about" |
| `range` | the subject **spans** from..to |
| `interval` | the subject **falls somewhere within** from..to |
| `relative` | an **offset**: N units after/before a named anchor event |
| `duration` | a **length**: the subject lasted N units, measured from nothing |
| `boundary` | a one-sided before/after limit, by endpoint or named anchor |

`range` and `interval` are different claims and the corpus keeps them apart: a
Gospel written over five years and a Gospel written at an unknown point in a
five-year window are not the same statement.

A claim may carry optional `context_qualification`: a nonempty source-owned
qualification that must accompany its concise value when exported as another
event's anchor context (§12). This descriptive metadata does not alter the
date, label, answerability, or ordinary assertion. In particular, the 588 B.C.
Petavius/Sloet candidate's retained-transcription check and pending printed-page
verification must travel with the number; hiding that limitation in a corpus
note would make the concise display imply stronger verification than occurred.
Qualification-only additions, changes and removals are semantic review changes:
both manifest and full claim comparisons carry this field, with a historical
loader's missing field equivalent to an empty qualification. Neither source
approval nor an old review acceptance is renewed by regenerating that manifest.

An optional `orientation_qualification` supplies source-owned attribution or
material uncertainty for any orientation claim. Background context falls back
to the full `context_qualification` when the compact field is absent. It may
shorten a bibliographic title or verification description, but must retain a
reporting exception's attribution and any material evidence limit. An
exception-bearing claim without either qualification is refused by orientation
generation. The source owns the attribution: an edition's uninitialled
apparatus must not be credited personally to its named commentator. Both fields
participate in semantic review. This presentation field changes no date, source
status, disposition, or profile; legacy queries and detailed proper annotations
keep their existing wording.

An event or textual unit may also carry `orientation_title`, a nonempty short
name for that same subject. A claim with `precision: relative` may carry
`orientation_label`, a nonempty compact restatement naming its anchor and
preserving its direction, interval and uncertainty. This field is refused for
other precisions; normalized absolute dates cannot be replaced by display
prose. In particular, the Temple's 480th year after the Exodus is an ordinal
year, not 480 completed years. Both optional fields fall back to the full title
or existing date rendering when absent. They participate in semantic review
but change only orientation output, never the detailed legacy annotations or
proper audit record. Neither permits a consumer-authored abbreviation.

### 10.0 A duration is not a relative offset

`relative` says **when** relative to something else. `duration` says **how
long**. "He judged Israel eighteen years" states no point in time and no
anchor; reading it as an offset would put the judgeship eighteen years after
whatever the anchor happened to be. One value meaning both would be a date that
resolves successfully and wrongly.

The distinction is **structural, not conventional**:

- a `duration` may not carry a `relative` anchor, and may not carry endpoints;
- a `relative` must name an anchor that exists, dated or not (§6.1);
- a duration's units are whole and positive — zero is refused, because a span
  of no length is how "the source says nothing about how long" would look if it
  were written down, and that is silence, with `undated-in-tradition` and a gap
  row of its own;
- a duration may say what it sits **within**, validated as a real event, and
  `Date.anchor` deliberately does not return it. **Containment is not offset.**

```yaml
date:
  precision: duration
  duration:
    years: 18
    statement: "And he judged Israel eighteen years"
    within: israel.judges.period
  label: "eighteen years"
```

Before 2026-08-27 the corpus had only `relative`, and 47 claims were using it
for lengths — the whole Judges family among them, each anchored on
`israel.judges.period` as though counted from its start. Nothing computed with
them, which is the only reason no wrong date had yet been produced.

### 10.3 Calendar orientation for readers

On 2026-11-05 the maintainer asked for useful approximate B.C./A.D. orientation
instead of unresolved labels and exhaustive competing dates on the short
date page. `orientation.yaml` now holds `calendar_estimates` alongside its
date-free descriptions. This is a presentation layer over the evidence, not
a new evidence profile or a replacement query answer.

Each estimate names one existing subject, its actual relation and evidence
profile, a structured calendar date, an explicitly approximate label, a
visible qualification, source IDs, a source-grounded basis and existing
temporal subjects as derivation inputs. The loader refuses unknown subjects,
relations not held by that subject, cascade profiles, profiles with no
answerable subject claim, missing inputs, duplicate keys and unqualified exact
labels. Source audit checks the added evidence identities. The estimate is
used only when that subject, relation and leaf profile reach the passage;
sharing a biblical book or liturgical component supplies no inheritance.

An estimate may express a broad source interval in calendar years, with its
rounding or outer-frame rule recorded. It may not invent a specific occasion,
turn a figure's lifetime into composition, date fictional events inside a
parable, or use excluded evidence through presentation metadata. David's
flight from Saul, his regnal reference era, his Jerusalem penitence and
Absalom's rebellion remain distinct temporal subjects and qualified phases.
The source's printed A.C. coordinate may orient an A.M. claim without any
epoch conversion, but the reporting attribution must accompany it.

`kind: anchor-context` dates the named anchor, not the subject. Its `anchor`
must be an event in the subject's answer and in its input list. The label
states the relationship and the event: “After the deportation of c. 598–597
B.C.” remains compatible with composition in the deportation's own year.
Neither that date nor the first scroll's date becomes a completion year for
the received Book of Jeremias.

The compact table may consolidate overlapping absolute estimates for the
same subject, relation, profile, disposition and qualification, or give an
explicitly labelled span of their proposals. A span describes the spread of
proposals, not continuous candidate support for every intervening year. It
may not merge different temporal subjects or silently select a disputed candidate. Full claim
labels, sources, qualifications and disagreements stay in the evidence
appendix and audit output. An explicit sourced estimate takes the short
table's place; it never deletes the underlying candidates. Honest absence
remains when neither evidence nor a reviewed estimate supports orientation.

### 10.2 An interval lands on the endpoint its source names

A source that states an interval states what it runs to. Attach it there, and
nowhere else — not to a neighbouring event whose own figure happens to compute,
and not to the endpoint a section heading names when the arithmetic inside the
section names a different one.

The instance is the cold audit's one critical finding. The Catholic
Encyclopedia's Flood-to-Abraham table totals 367 / 1017 / 1147 under a row it
labels *"Hence, number of years from Flood to Call of Abraham"*, and reaches
those totals from the row above by *"Add for age of Abraham at time of his call:
75"*. The section's heading says "birth"; the arithmetic says "call". The corpus
carried all three on the birth, overstating every one by exactly seventy-five
years, and read perfectly.

**Arithmetic consistency is not an anchor.** The check that catches this is to
compute the interval against what the anchor already holds and see which event it
lands on: the Deluge is held at A.M. 1656, and 1656 + 292 is the traditional year
of Abraham's birth while 1656 + 367 is his call. Where a corpus holds both events
and an interval between them — here Genesis 12:4's seventy-five years — the two
stored statements must be capable of being true together, and these were not.

**`precision` is separate from authority.** Approximate means the *date* is
approximate. It is not a judgement about the source, and a rank-3 source's
"about A.D. 42" outranks a rank-6 source's exact year.

`basis` is a required line of **prose beside every claim, saying what grounds
it** — which work, what it states, and the decisive phrase. It is the same
pairing the source library already enforces on a work record, whose message says
it best: *composed requires composed_basis: say what dates the writing, and
never the printing.* And it is held to the same standard
`src/sources/commentary/work-extents.yaml` states: **a basis that merely
restates this repository's own prose is not a basis.** It is not an enum, and it
is not a confidence.

A claim must also name at least one **source record** — the loader refuses one
that does not, because a date with nothing behind it cannot be checked and is
indistinguishable from an invented one. Records are named by their
source-library id, or, where Scripture is its own witness, as
`bible:<edition>:<locus>`. The audit refuses an id this repository does not
hold.

A claim carrying a **`derivation`** is a derived claim; there is no second word
saying so, because two ways of saying it is one way of disagreeing. A derivation
must name its `rule` and its `inputs`, each input being an event or composition
unit this corpus holds, and is visibly derived wherever it is displayed. A
derivation never overwrites a sourced assertion.

### 10.1 Eras

`bc`, `ad`, `am`.

- **There is no year zero**, in either Christian era, and the loader refuses
  one. An interval computed across a year zero is wrong by one and reads
  perfectly.
- **A year is never negative.** B.C. is an era, not a sign.
- **Anno Mundi is a third axis and is not converted.** Traditional sources
  print A.M. figures — Haydock prints Usher's, giving the first captivity under
  Joakim as A.M. 3398 **[sourced]** — and this corpus records them in the era
  they were printed in. Converting would require fixing an epoch; traditional
  sources use several; no ranked source in this repository has been inspected
  *asserting* one. A conversion is therefore a derivation and needs its own
  rule, inputs and epoch before it may exist. A range may not run between A.M.
  and the Christian era, and the loader refuses one.
- Month and day are validated against the month's real length; `calendar` is
  recorded where it matters and is not defaulted.

---

## 11. Provenance

Chronology is factual corpus data and is source-first. `guidance/sources.md`
governs source identity; nothing here restates it.

Every substantive assertion names source-library records — a passage record and
its exact locus wherever one exists, else an edition or work record. Keep three
things apart, always:

```text
the source says X
the project derives Y from X          a derivation, with its rule and inputs
the profile prefers Y                 disposition: preferred
```

Do not put a raw search result in the corpus as evidence. Do not name a source
loosely: work, edition, artifact and inspected locus are four things and
`sources.md` says so. Do not invent a citation.

Where a source is not lawfully redistributable, store what the source-library
policy allows and keep enough provenance to re-check the claim. The Haydock
commentary is the live instance: `storage = "remote"`, no bytes retained, and
thirteen passage records that name the artifact hash and the exact PDF page
read. **[verified]** That is sufficient provenance and is the pattern.

---

## 12. What a query returns

```python
from _chronology import chronology
answer = chronology("Ps.21.19")
```

An **`Answer`** — the resolved locus, an ordered tuple of assertions, a status
and a note — or an **`Unresolved`**, which is returned, never raised, so a
caller can print the reason.

The caller may request an evidence or cascade profile. If it omits one, the
top-level `default_profile` from `profiles.yaml` is used. The answer records
that choice as `requested_profile`; for a cascade it also records
`resolved_profiles`, mapping each returned relation to the evidence profile
that supplied it. Every assertion retains that leaf profile in
`claim.profile`. No unfiltered union of evidence profiles is a query mode.

What comes back is the **candidate set**, not everything stored: a claim
reaches it only where the profile it was authored under answers with it (§4.5),
and `chronology(..., evidence=True)` is the separate ask that returns preserved
non-answerable evidence beside the answers (§4.6.2).

Each assertion carries its relation, the event or unit it belongs to, that
subject's title, the claim (date, disposition, `answerability`, `basis_class`,
sources, note), whether it was `inherited`, and the authored scope it reached
the locus from.

Its `binding_sources` separately carry the evidence for a locus-to-event link.
Those sources do not become the authors of the event's date: Haydock's received
Davidic attribution of Psalm118 warrants that relationship, while Corbett is
the source for the displayed reign dates. All matching selected routes retain
their warrants, including native-system and broad whole-Psalm routes; shared
and native deduplication retains both routes' evidence. A nonmatching binding
or a suppressed evidence-profile answer contributes no source to the answer.

`anchor_contexts(answer)` and the query CLI's separate `anchor_contexts` field
expose one hop of context for an answerable event relation whose structured
boundary names an event anchor. They retain the parent assertion, anchor
identity, direction, exact candidate indexes, labels, sources, qualifications,
and dispositions. Candidates are answerable evidence in the parent's own leaf
profile, never an unfiltered profile union, and preserved contradictions remain
excluded even in evidence mode. They are not further assertions about the
queried locus and do not change its status. This bounded view performs no
recursion, arithmetic or era conversion; relative offsets, durations' `within`
references, textual-unit anchors, and bare absolute boundaries do not expand.
An event after a destruction dated 586 B.C. may still be in 586 B.C.; the view
does not replace that relationship with the stricter numerical bound “after
586 B.C.” or date the Psalm's utterance or composition. A.M. 3416 and the
586/587/588 B.C. alternatives remain separate qualified candidates, never a
conversion or a synthesized interval; the preserved contradictory 536 B.C.
claim remains outside the answer.

Ordering is stable and defined: relation in the order of §5, then disposition
(`preferred`, `alternate`, `disputed`), then subject id, then the date's
rendering. A diff of two queries is a diff of the answers, not of the sorting.

**The query never picks among claims in the selected evidence profile.** Where
a subject carries alternatives, every alternative is returned. A cascade may
select a leaf by its declared per-relation rule; it may not settle that leaf's
disagreement. `the-shape.md` §5: a tool that always answers is a tool that lies
when it does not know, and silently choosing between two sourced dates is that
lie with better manners.

---

## 13. The generated view

`src/sources/chronology/coverage.tsv` is **derived, tracked, and gated**. It is
not the source of truth; `tools/tpt scripture-chronology check` fails when it
differs from a fresh derivation, exactly as the bible indexes are gated.

It is **run-compressed**: one row per maximal run of consecutive verses that
answer identically. That is the same choice `versification.md` §4 makes for the
psalm concordance — *the psalm table covers 2 528 verses in 220 rows, because a
segment is the natural unit* **[verified]** — and for the same two reasons. A
run is what a reviewer can actually read, and a verse-by-verse file would be an
order of magnitude larger while hiding the structure that makes an error
visible.

A consumer wanting true per-verse rows gets them from `--expand`, which writes
to `build/` and is never tracked.

---

## 14. The consumer contract

**A publication or proper that needs biblical chronology MUST read this corpus.
It MUST NOT independently infer, research, harmonize, or assign a replacement
biblical date.**

A default consumer receives **only answerable chronology** (§4.6). Preserved
non-answerable evidence is not part of what the corpus asserts about a locus,
and a consumer that reaches for it through `evidence=True` is asking a
different question — what a source printed — and must present it as that.

An answer containing only `textual-attestation` still satisfies the
comprehensive profile's “has a date” requirement, but a consumer must render
the relation explicitly and may never summarize it as when the passage was
written. Deterministic presence is not permission to erase the question the
date answers.

Unless it explicitly asks for another profile, a consumer resolves through
the declared `catholic-comprehensive-v1` default cascade. It must retain the
answer's `requested_profile`, each relation's `resolved_profiles` entry, and
each assertion's leaf profile. It may not implement another fallback order or
merge claims from leaf profiles itself. Explicit
`catholic-traditional-v1` queries retain traditional-only semantics.

An explicit second-profile comparison is not permission to merge profiles.
The consumer must declare the comparison before generation, query one named
evidence profile for one named subject and relation, and retain the comparison
as a separate answer beside the default result. It may not add that claim to
the default profile's candidates, replace a default relation, or devise a new
fallback. The generated record must distinguish the requested comparison
profile from the claim's returned leaf profile and carry its source ids.

If the corpus returns no substantive assertion, or a typed unresolved state,
the consumer **preserves that state or omits the date** according to its own
profile. It does not invent one. It does not fall back to a model's
recollection. It does not quietly use a date it found elsewhere.

This is not a style preference. A consumer that re-derives is a second source
of truth for a fact that has one, and every such pair in this repository's
history has already diverged.

Consumers should carry the stable chronology ids — event id, unit id, requested
profile, resolved evidence profile, relation — in their research or audit
payload, so prose can be regenerated without re-researching the fact.

### 14.1 The propers, wired

**The 1962 propers and explicitly bound postconciliar PC-S propers are wired.**
The rule above binds the 1962 production workflow from `proper` v17. The
postconciliar adapter uses the owning edition's reviewed appointment input;
it does not import the 1962 calendar, source owner, or research judgments.

**Compact orientation rows (2026-10-12; v2 2026-10-16; v3 2026-11-03; v4 2026-12-08).** A schema-2 study
opts into a compact presentation in `proper-components.toml`. New runs declare
`chronology_presentation = "orientation-v4"`; `proper-study` v21 requires
that value from study preflight onward (`--require-orientation-v4`; the older
`--require-orientation-v3` now means v3 or later and belongs to earlier versions).
Published `orientation-v1`, `orientation-v2` and `orientation-v3` leaves remain valid and regenerate
their own bytes until explicitly migrated. During research,
before that manifest exists, generate with:

```sh
tools/tpt proper-chronology annotations --document <document> --provider <provider> --presentation orientation-v4 --write
```

The explicit option must agree with a declaration once present. The same
`research/chronology-annotations.tex` retains the detailed element annotations
and adds schema-5 orientation rows. The audit record and legacy output are
unchanged. The command's text and JSON output list each row's stable key,
passages, temporal subject, relation, and concise date alternatives.
Before the manifest exists, currency checking recognizes the generated
presentation header and recomputes the entire orientation artifact from the
corpus. That header grants no authority to its carried dates. Once the manifest
exists its declaration governs; study preflight requires the schema-2 opt-in.

**The complete shared table (v3 and v4).** The same command writes and checks
`research/chronology-table.tex` as well as the sealed annotations. Import that
complete file once in each research and concise chronology component; declare
both generated files among the component's references. On a document type the
generated page below is that component and makes both imports itself. The table
has **Passage**, **Context**, and **Date** columns. When a comparison applies
to just one book of a mixed appointment, the shared print layout widens the
Context column for its additional profile labels at the same type size. All cells, rows and their order
are generated. Identical appointments and evidence selections produce identical
tables across providers; differing appointments or profiles are not harmonized.
For tables with more than 24 relation/date rows, the print edition gives
each passage label the height of its complete group. A long date can use
space beside a short context. Each relation keeps its own date, and the
web reader retains an ordinary three-column row for each one.
Preflight refuses altered, reordered, omitted, additional or provider-authored
rows. `--format table-tex` previews the complete table without writing it.

**The page, generated whole (2026-11-04).** The maintainer decided that the
Scriptural Date and Location page "is meant to be deterministic, not derived by
agents". For a proper on a [document type](document-schemas.md#document-types)
the page is the `scriptural-date-location` projection
(`scripts/_proper_chronology_page.py`), placed by the type's slot and written
by `tools/tpt document-types refresh`. It is built only from the leaf's
chronology record, the orientation metadata above and the source library's
labels for the cited source ids, and it regenerates the record, the sealed
annotations and the shared table with it. No author writes, edits or annotates
it: an authored date page, setting note, date footnote or import of the table
in an authored file is refused by `refresh --check`. Its two variants:

- `section`, the expansive study's terminal appendix: heading, a fixed
  introduction, the complete table, and evidence notes. One note list per
  passage, headed by exactly the Passage cell the table prints; one item per
  row giving the relation, the dated subject's corpus title, each candidate's
  concise date with the source's own label, the evidence profile where it is
  not the cascade's first, and the library labels of its sources; the place and
  its sources; and an absent state stated as research pending, undated in
  tradition, or no single answer across the appointed verses. A row whose
  evidence an earlier passage already gave points back to that passage by name.
- `page`, the concise study's physical page 2: heading, the table between the
  page-two markers, and a fixed legend and pointer to the expansive section.
- `sheet` and `evidence`, for a one- or two-document guide whose page 2 must
  stay one page: the table with its legend alone on page 2, and the same
  evidence notes as a terminal appendix before the guide's other appendices.

A subject whose only dates the corpus admits by a reporting exception, without
the source-owned qualification an orientation row must print beside them, is
shown as a date pending that qualification rather than printed bare or left to
refuse the whole table.

No sentence refers to a row by its position, and a book is named one way: the
table's abbreviation in passage labels (save a postconciliar v4 citation the
Douay name would turn into another book; see v4's first correction below),
the corpus's own subject titles elsewhere (the Apocalypse, never
"Revelation"). A proper with no dossier prints its absent state instead of a
table: a ritual Mass's missing calendar formulary, or a postconciliar leaf
whose reviewed appointment input is not yet written.
Because `refresh --check` holds every byte, the content preflight's scan of
authored prose for dates does not read `generated/`; the rows the page inputs
are still checked. A leaf whose manifest cannot declare a presentation (no
schema-2 manifest) states `orientation-v3` through its generated annotations'
header. Since 2026-11-04 every proper leaf is on a document type and prints
this page; the rules below about author-supplied place phrases, authored
appendices and dossier cells record interfaces no leaf now uses, kept for
reading published history.

Group the table by appointed passage and component, never by a shared date.
Each group prints its passage once, followed by that passage's separate
relation/date rows; rules separate passage groups. A Psalm's occasion gap or
collection-wide composition bound cannot merge it with another Psalm. Split
an appointment only where its complete chronology differs, so its resulting
passage ranges are disjoint. Keep those groups in canonical book and verse
order and identify distinct appointed uses, including long/short alternatives
and a response drawn from the Psalm it accompanies. All comparisons,
dispositions and source alternatives stay beside their own passage.

A composition date never suppresses that passage's unresolved occasion or
narrated event, nor a separate final-formation bound. These answer different
questions. Compacting candidate dates within one subject and relation (§10.3)
does not authorize hiding the other relations in definitions or evidence notes.

On 2026-11-03 the remaining three v1 consumers were explicitly migrated and
all ten orientation consumers received this grouping repair. The former
equal-answer grouping repeated unrelated chants together and could print
Psalm 71 before Psalm 2 or Matthew 11 before Matthew 5. The legacy v1/v2
renderer remains available for historical reproduction; it is not the current
presentation of those ten leaves. Corpus-derived coverage tests hold each
current component/locus and assertion to its one passage group.

The passage display abbreviates book names from canonical tokens and names
each Psalm's own numbering and its counterpart explicitly (`Vg.` / `Heb.`),
with a legend. In v4 a matching psalm number is repeated for the other
system. For example, `Ps. 2:13 (Vg.; Heb. 2)` identifies the Vulgate verse
and the corresponding Hebrew psalm without implying identical verse
divisions. The corpus's `orientation.yaml` owns short subject labels,
sourced descriptions of particular passages, and geographic settings keyed
to one temporal subject and relation. A description must cover every verse
in the row. A narrower `whole_passage: true` description can sit within an
ordinary description. It applies when its scope covers all the verses the
element takes from that book, or from that single psalm in the Psalter.
Thus Isaiah's refrain of rejoicing can carry its own caption, while the
longer reading from Isaiah retains the description of its full appointment.
When a description depends on the full extent, add `exact_passage: true`
to the whole-passage record. It then requires every verse of that scope
in the appointment. For example, the caption for the full procession
psalm at Palm Sunday includes the ascent in Psalm 46:6. An antiphon
taking only 46:2 keeps its own description.
Two whole-passage descriptions may also nest strictly. The narrowest one
covering the appointment takes precedence, regardless of file order.
For instance, the Holy Name Alleluia takes Psalm 144:21 alone. The Fourth
Sunday of Advent takes both 18 and 21. Equal scopes are always ambiguous.
Crossing scopes require an exact caption on at least one side, so they
cannot both apply to the same selection. Thus the Sunday stanzas of
Psalm 18:8–11 and the Offertory at 18:9–12 can have different captions.
Where a new caption would change a published v3 table, give the caption
`since_presentation: orientation-v4`. The v3 table then retains its original
wording. Both versions use the same Scripture addresses and dates.

A description appears with the undated occasion or narrated event. Use
`dated_occasion: true` to distinguish episodes within a dated narrative,
historical setting, utterance or superscription. For instance, Moses speaks
in Moab about what Israel asked at Horeb. When a psalm title names an episode
within a reign, keep the date with the reign and mark any uncertainty
about the year of the episode in the caption.
For example, Luke’s account of the birth and his account of the shepherds’
visit share the proposed years for the Nativity. Each has its own action
and place in the passage description. The event retains its title, dates
and any setting specific to that relation. Where
the group has only a textual date, its opening row can carry the description.
For example, Romans 15 identifies the people in Rome whom Paul asks to
welcome one another. The date on that row belongs to the letter.
Descriptions are not chronology assertions: Jesus telling a parable is the
narrated episode, not a date assigned to its fictional characters. Different
episodes do not merge just because both dates are unresolved. New labels need
source review; they may never supply dates or overwrite the original claim
labels. Its separate calendar estimates follow §10.3. `_chronology.py` alone
reads and validates this metadata. Source seals
include the descriptive sources actually used by a projection.

Retain concise geographic context in the Context cell, with its uncertainty;
the generated page's evidence notes name its sources, and the research
records keep the fuller source discussion. A
`settings` entry has a known subject, an explicit relation, a concise date-free
label, source ids and a basis. The loader and source validator check these
fields, and the projection attaches it only to that subject and relation.
Keep narrative places distinct from writing sites and recipients; qualify
traditional associations, proposed sites and inferences from narrative
continuity. Do not force a guessed place into every row or copy a writer's
location into a narrated-event row.
Migration preserves existing source-owned setting prose beside the research
table; it does not grant that prose a new historical review. Classical eras,
approximation, disputes, A.M. attributions and all alternatives remain visible;
typographic range dashes and nonbreaking era/year spaces change no dates.

**Historical row interface (v1/v2).** Place every generated row once inside `chronologyorientationtable`:
`\chronologyorientationrow{row-key}{short sourced place or context phrase}`.
The generator owns the entire three-column row: **Passage**, **Occurrence and
place**, **Date**. The author supplies only the short place/context phrase,
without an authored date, a replacement subject, or table structure. Name the
place of the subject being dated: an event site, writer's location, recipient
location, or attribution's geographic frame are different facts. Empty or
uncertain geography does not authorize an invented place. Source review still
judges that prose; generated pairing is not geographic verification.

Each row describes one relation and temporal subject. Its evidence carries all answerable
alternatives for exactly the loci printed beside it, with approximation,
derived dates, durations, dispute and named profile comparisons kept visible.
Equal answers may share a row across appointed elements, including Gospel
long/short forms. Different answers within one element receive separate rows;
the Daniel and Psalm portions of an Introit cannot inherit each other's date
or the legacy element-wide “no single date” message. Full appointed references
are preserved for a complete element. In an appointment with a book-scoped comparison, a split row that contains all the
appointed verses from one book retains their printed citation when it names
a partial verse. Other split rows give the canonical whole-verse chronology
query envelope. Partial-verse appointment limits remain
in the appointment record and must not be presented as a claim that the whole
verse is appointed.

**What v2 corrects (2026-10-16).** The Claude postconciliar Twenty-ninth
Sunday run found three v1 defects in the Passage cell and row set. v2 fixes
them; v1 keeps them, because its published leaves must regenerate byte for
byte. Row keys, query loci, the record and the detailed annotations are
computed exactly as in v1; the generated header names the presentation.

1. **A narrated-event row belongs to a Gospel pericope only.** v1 adds an
   unresolved narrated-event row to every element key beginning `gospel`,
   which catches `gospel-acclamation`: an Alleluia verse such as
   Philippians 2:15d, 16a narrates no event, yet printed "Event: Date
   unresolved". v2 adds it only for `gospel`, `gospel-long` and
   `gospel-short` (`GOSPEL_PERICOPE_KEYS` in the wiring). `gospel-acclamation`
   is declared a non-pericope key; any other key beginning `gospel` refuses
   until it is classified there. Element keys stay as their manifests declare
   them; a leaf that keyed its verse `acclamation` to avoid the v1 row may
   keep that key.
2. **Ranges use the en dash.** v1 prints each appointment ref verbatim, so
   `Isaiah 45:1, 4-6` sat beside the en-dash ranges of the rest of the page.
   v2 displays `Isaiah 45:1, 4–6` and `9–10a`. This is display only: the ref
   stored, queried, hashed into a row key and recorded keeps its hyphen.
3. **Every psalm citation names its numbering.** A concise table could print
   an antiphon's `Cf. Psalm 32:18-19` in Vulgate numbering beside a
   responsorial `Psalm 96:1` in Hebrew numbering with nothing to say so, and
   §8 and [versification §5](versification.md#5-the-finding-that-scopes-the-project)
   show how often those two numbers name different psalms. v2 keeps the
   printed citation in its witness's numbering and adds the missing key:
   `Cf. Psalm 32:18–19 (Vulgate numbering; Hebrew 33)`,
   `Psalm 96:1, 3, 4–5 (Hebrew numbering; Vulgate 95)`. The numbering is the
   citation's own declaration: a postconciliar input's `system`, the 1962
   calendar's `psalm_numbering`, or the corpus numbering for a split row's
   canonical envelope. The conversion is `scripts/_psalms`', never a second
   table. When conversion keeps every verse number, only the other psalm is
   named, as the Nova Vulgata prints `PSALMUS 11 (10)`. When it renumbers a
   verse or divides the citation between psalms, the whole converted address
   is given with its part letters, as the Ordo prints `(gr. 15-20)` for
   Sirach: `Psalm 9:22–25 (Vulgate numbering; Hebrew 10:1–4)`. Where the two
   systems coincide the note says `(Vulgate and Hebrew numbering agree)`.
   Consecutive citations with one note carry it once, after the last. The
   note is only as true as the declaration beneath it, so research review
   checks that declaration against the controlling witness.

**What v4 corrects (2026-12-08; amended 2026-12-10).** Cold review of the Claude postconciliar
Fourth Sunday of Advent, Year B (2026-12-07) found the generated page printing
what no author wrote and no reader should read. v4 fixes it; v3 keeps it,
because the leaves published under v3 must regenerate byte for byte. v4 is
based on v3. Its original corrections were to the visible wording. The
subsequent provisions for v4 captions and for overlapping forms below
also govern grouping. Both versions retain the record, detailed
annotations, raw labels, profiles and sources. The generated header and
table comment name the presentation. The Claude Fourth
Sunday of Advent, Year B is its first leaf.

1. **A whole-word book name takes no period.** 2 Samuel declared with
   `system = "vulgate"` prints its Douay name, and v3 abbreviated every
   token that differs from the book's name: "2 Kings. 7:1–5". "Kings" is a
   word of the book's own title, so v4 prints "2 Kings 7:1–5", the rule the
   evidence notes already used (`reader_book_names` in the wiring, read by
   both). *Amended 2026-12-10:* a postconciliar Passage cell keeps the
   appointment's own book name wherever the Douay name would be the
   canonical name of a different book, because the Lectionary's reader
   knows "2 Kings" as another book: Year B's First Reading prints
   "2 Samuel 7:1–5". A 1962 table, and the Douay-Rheims edition's own loci
   in the evidence notes, keep the Douay names, and "3 Kings", which names
   no other book, is not renamed. v4 is amended in place rather than
   succeeded because no leaf published under it must keep the old bytes.
2. **Corpus wording in reader form.** Subject titles, short labels,
   descriptions, settings, concise dates, qualifications and calendar
   estimates pass through `READER_FORMS`: "Petavius via Sloet; transcription
   only" prints "Petavius as reported by Sloet" (the second-hand report stays;
   whether the repository's copy was checked against a printed page is an
   audit state the corpus keeps), NABRE and USCCB are written out, and number
   ranges take the en dash ("Isaiah 40–55"). Where a page must name an
   evidence profile it says where the answer comes from ("modern Catholic
   scholarship", `READER_PROFILE_NAMES`) rather than the profile's own name.
3. **Library labels in bibliographic form.** The evidence notes cite an
   edition by its book and its publisher's website, not the delivery the
   repository holds (`READER_SOURCE_FORMS` in the page module): "The Holy
   Bible, Douay-Rheims (Challoner revision)", not "…, Project Gutenberg eBook
   1581"; "New American Bible, Revised Edition, United States Conference of
   Catholic Bishops website (2026)", not "… USCCB web state (2026)". A passage
   record's dotted locus prints as the page cites Scripture ("Ps. 70:1",
   "1 Kings 21:1–15"), and a file-name slug as words ("responsa I–IX").
   A title a record quotes with straight marks ("article 'David, King,'")
   takes its opening mark, where TeX would print two closing ones
   (amended 2026-12-10; see rule 7 below, which states it in full).
4. **Fixed sentences without production vocabulary.** The evidence
   introduction and the absent-date sentences no longer speak of "the corpus"
   or "research pending".

On 2026-12-10 cold review of the Claude postconciliar Immaculate Conception
found three more. The Claude Fourth Sunday of Advent known-issues work found
the third the same day (WEB-006); the two fixes were reconciled into rule 7.
They amend v4 in place rather than open a v5: rows, keys, the record and
every sealed argument stay v3's, and only visible wording moves. v3 keeps all three, so its published leaves still regenerate byte for
byte. The published v4 leaves regenerate: the Claude postconciliar Immaculate
Conception and Fourth Sunday of Advent, Year B, and the Claude 1962 Fourth
Sunday of Advent.

5. **A book is named one way however its citation spells it.** v3
   abbreviates a book only where the ref spells its name or corpus token, so
   "Isa" and "Lk", aliases the citation parser accepts, printed beside "Gen."
   and "Eph.". v4 respells an alias the parser resolves to the citation's own
   book as that book's name, then abbreviates it as rule 1 does
   (`_book_by_name` in the wiring): "Is. 61:10", "Luke 1:26–38",
   "Cf. Luke 1:28". Display only: the ref stored and queried keeps its
   spelling.
6. **A shared numbering note is carried once again.** v2's rule that
   consecutive citations with one note carry it once, after the last, was
   dropped by v3 without a recorded decision, so a response drawn from its own
   psalm printed "Ps. 98:1 (Heb.; Vg. 97)" twice. v4 restores it:
   "Ps. 98:1, 2–3ab, 3cd–4, Ps. 98:1 (Heb.; Vg. 97)". Distinct notes stay
   beside their own citations.
7. **A quoted title takes typographic marks.** A passage record's locus can
   quote an article's title in straight marks ("article 'David, King,'"), and
   TeX sets a straight ' as a closing mark at both ends. The reader form of a
   library label prints the span as ‘David, King,’ (`_typographic_quotes` in
   the page module); an apostrophe in or after a word ("David's") and a URL
   are printed as written. The record keeps its ASCII, because its
   fingerprint is bound wherever the passage is cited.

**Overlapping Gospel forms (27 December 2026).** In v4 a shorter Gospel
or Passion that falls wholly within the longer one may share its rows
where the answers agree. Check the appointment status, reasons, dates,
alternatives, episodes and background for each locus. A shared reference
appears once under the two names when both take exactly those verses.
Where the two extents differ the reader sees both. The audit retains each
appointment and its own verses. An interruption in a dated episode still
makes a row of its own. Matthew 27:53, for instance, looks ahead to the
appearance of the saints after the Resurrection.

In the 1962 Palm Sunday inventory keep the seven processional antiphons
in printed order across the hymn. Count those without a chapter and verse.
At the distribution, the sung text of Psalm 46 starts at verse 2. The
Gospel of the blessing, the Passion and the Gospel allowed at a second
or third Low Mass have separate entries. State the conditions from
nos. 851 and 856 in the guide. The reuse of the blessing Gospel at the
end of Mass without the blessing calls for no new Scripture search.

`ReaderFormV4Tests` in `tools/tests/test_proper_chronology_page.py` renders
every current leaf as v4 and refuses any of that vocabulary, and any
straight-quoted span, so a new corpus title or library label that needs a
reader form fails there before it reaches a page; extend the table that owns
the string rather than editing the corpus.

Background dates of a named anchor have their own **Historical background**
row. Its subject, relationship to the passage, and same-year possibility remain
explicit; the dates do not become dates of the passage or its composition.
The source-owned compact qualification is used where provided, with the full
qualification retained in the generated detailed annotation and audit record.

The detailed `\chronologyannotation` interface below remains available for the
same-owner research appendix. The concise orientation does not replace the
corpus's evidence or alternatives with a selected date. Preflight compares the
entire generated artifact, rejects redefined dispatchers, unknown, omitted,
duplicated or detached rows, authored replacement cells and dates in the place
phrase. A row key changes with its subject, answer, or passage coverage, so regeneration cannot
silently attach old authored geography to a different row. Web conversion
expands each complete row and checks each cell's visible payload. These rules
supersede the one-element/one-Date-cell requirement below only for this opt-in
orientation table; existing dossiers retain their original interface.

- `scripts/_proper_chronology.py` is the wiring. It resolves a formulary's
  appointed verses through `scripts/_calendars.py`, the machinery every other
  consumer of the calendar already uses, spells them as loci through
  `scripts/_canon.py` — the same book index `_chronology._canon_books` reads,
  so the two cannot come to spell a book differently — and asks
  `chronology()`. It parses no citation and reads no corpus file. The calendar
  declares `psalm_numbering: vulgate` and the corpus prefers `vulgate`; the
  1962 wiring asserts that agreement and refuses rather than converting.
  **[verified]**
- Postconciliar `PC-S` temporal leaves use
  `scripts/_proper_chronology_inputs.py` and their own
  `research/chronology-inputs.toml`. This is an appointment-query input, never
  a chronology source: it contains citations and ownership, no authored dates.
  The CLI's `--provider` identifies the owning leaf. An exact stable formula,
  matching edition disposition, canonical same-edition shared owner, and
  complete ordered partition of the numbered `instance/manifest.md` inventory
  are required. A `proper-components.toml` manifest, when present, must match
  the document, calendar, and ordered element keys; research can generate
  chronology before authoring creates that presentation manifest. Missing
  input, another family, an unsupported identity, owner aliases, and incomplete
  inventories refuse; there is no fallback to another calendar's appointments.
  The generic postconciliar calendar remains a finding aid, not an override
  of this edition's checked citation evidence.
- Either supported proper family may opt into an explicit comparison through
  `research/chronology-profile-comparisons.toml`. This authored file contains
  selections, never dates: `schema = 1`,
  `record_type = "proper-chronology-profile-comparisons"`, the exact `document`,
  and one or more `[[comparisons]]` rows. Each row has a distinct canonical
  `key`, one appointed scriptural `element`, one evidence `profile`, and the
  exact `relation` and `subject` to select. An optional `book` limits the
  comparison to every appointed locus from one canonical book in the element.
  For example, the Advent III Year B response joins Luke's canticle to an
  Isaiah refrain. A comparison scoped to `book = "Luke"` appears with Luke's
  verses in the generated passage table and evidence notes. A date for those
  verses cannot supply a date for the entire response. Cascade profiles, the default
  profile, missing subjects, non-scriptural elements, duplicate selections,
  and claims that do not apply at every selected locus refuse. This file
  never changes the default `profile` or `publication_claims`.
- The input has `schema = 1`, `record_type = "proper-chronology-inputs"`,
  `document`, `calendar = "postconciliar"`, exact `formula`, repository-relative
  `shared_owner` ending in `propers/verified.md`, and ordered `[[elements]]`.
  Each element has `key`, `name`, `owner` (this leaf's or that canonical shared
  owner's `propers/verified.md`), and explicit `citations`. Each citation has
  `ref` (printed citation, optionally prefixed `Cf. `), `citation` (the same
  address without that prefix), `system`, and `kind`: `appointed`, `adaptation`,
  `identified-basis`, or `response`. `Cf.` requires `adaptation`. A composed
  element has `citations = []` and a substantive `non_scriptural_reason`.
  Separate element keys retain separately appointed alternatives. An identified
  scriptural basis does not become verbatim appointed wording.
- An appointed citation that numbers the opening petitions of Vulgate
  Psalm 71 (Hebrew 72) separately may declare `division = "separate-petitions"`
  when the collation establishes this usage. The U.S. Epiphany strophes
  have both petitions. The Roman Gradual's Entrance has the first.
  Both the Clementine and Challoner put the title at 71:1 and the two
  petitions together at 71:2. The reader keeps the printed citation and
  numbering. The chronology queries 71:2 once for either or both petitions
  and records that it excluded the inscription. This applies only to
  citations confined to that psalm and including its first verse.
- For appointed verses with continuous numbering wholly within Hebrew
  Psalm 116:10–19 (Vulgate 115:10–19) or Psalm 147:12–20 in either
  system, use `division = "clementine-restart"` after collation. Keep
  the psalm number and verse numbers of the printed appointment.
  Challoner and Torres Amat (Barcelona, 1884, vol. III, cols. 84–85,
  104–105) retain these verse numbers in Psalms 115 and 147. The
  tracked Clementine and the Emendatio transcription of Torres Amat
  number the same lines 1–10 and 1–9. Only the chronology query uses
  the restarted numbers. Give the response at Hebrew 116:9 or Vulgate
  114:9 its own citation without this field. The ordinary concordance
  still applies.
  Where a refrain crosses the division or needs a separate address,
  distinguishing it as an element in the instance and inputs keeps the
  printed verse and its function visible beside the stanzas.
- Citation encoding belongs to `tools/citations`; the adapter calls that parser
  rather than inventing another. Each citation declares `vulgate`, or `hebrew`
  for a closed Psalm range converted through the canonical chronology
  concordance. Other systems are unsupported and refuse. For non-Psalms,
  `vulgate` is a reviewed declaration about these query addresses, not an
  assertion that the entire Lectionary uses Vulgate numbering. Partial-verse
  letters and `Cf.` survive in the generated references; an explicit audit
  note identifies whole-verse query envelopes, which claim no subverse
  chronology or appointed wording. Review still has to establish that each
  citation and relationship agrees with the controlling witness: parsing,
  matching keys, and hashing prose do not verify its meaning.
- Postconciliar records and generated annotation TeX retain SHA-256 fingerprints
  of the appointment input, both owners, instance inventory, stable registry,
  and edition registry/dispositions. Presentation-only component additions or
  layout changes preserve the exact chronology bytes; meaningful component
  identity or element-inventory changes refuse. Thus rewriting
  an owner or appointment invalidates both currency checks even if the neutral
  corpus answer happens to remain unchanged. Those inputs and both chronology
  adapter modules are research dependencies for a sealed production run.
  A profile-comparison input is fingerprinted independently for either family;
  changing its selection makes both generated chronology artifacts stale.
- `tools/tpt proper-chronology` is the command. `loci` prints the appointed
  loci and their statuses; `record` renders the answer as the leaf's
  `research/chronology.toml` and writes or verifies it; `annotations` projects
  that record into compact text, JSON, or the generated
  `research/chronology-annotations.tex` publication interface.
- **The records stay in each leaf (examined 2026-11-04).** The maintainer asked
  for provider-independent records to be stored once per Mass. They are not
  yet, for three reasons a move would have to answer first. Seven of the
  seventeen Masses both providers carry produce different records, because a
  record fingerprints its provider's own research input (a profile-comparison
  selection or a postconciliar appointment input) by path. A proper-study
  research review seals the records at the leaf's `research/` path, and
  contracts `proper-study-v3` to `v5` keep that seal shape; a shared location
  needs a new contract and workflow version, adopted when no run is live, and
  leaves the archived seals verifiable only at their own commit. And the
  reviewed prose of several guides (both 1962 Fourteenth Sundays, Claude's
  Fifteenth and Sixteenth) names "this leaf's `research/chronology.toml`". A move
  that left some records in leaves and others in a shared store would give the
  record two homes, so none was made.
- The record is where the stable ids are carried, as §14 asks. It holds, per
  appointed element, every locus-specific answer for audit and a separate
  `publication_claims` intersection containing only assertions true at every
  cited locus. Each assertion records every reach (`locus`, `scope`, and
  inherited/direct provenance) plus its `subject`, `relation`, `profile`,
  `disposition`, `answerability`, `basis_class`, `sources`, normalized `date`,
  and source `label`. A nonuniform element therefore loses no audit evidence
  while the page is forbidden to present a partial-locus date as common to the
  whole cell. The record carries no `basis` and no `note`: those are the
  corpus's prose, they run to thousands of characters, and a copy in a leaf
  would be a second place they could be edited. A reader who wants them runs
  `scripture-chronology query <locus> --evidence`.
  Schema 3 also carries `profile_comparisons` separately from `elements`.
  Each comparison records its element, requested evidence profile, relation,
  subject, status, returned claims, leaf profiles, sources, and full locus
  reach. A reviewer can therefore see that a critical comparison is present
  without mistaking it for the default cascade's answer.
- Schema 4 is used only when a record carries typed `anchor_contexts`.
  Schemas 2 and 3 remain readable and unchanged for records without contexts.
  Each context identifies the element and its full shared boundary assertion,
  named event anchor and direction, then the anchor candidates with their
  profile, disposition, source ids, basis, note, and contextual qualification.
  This separately generated audit context does not enter `claims` or
  `publication_claims`, and it cannot license manual dates in prose or Date
  cells. A boundary must apply across every appointed locus to contribute
  context; a mixed-locus row cannot borrow an anchor from one part. Schema 4's
  generated annotation group names the anchor and relationship, says the dates
  belong to that anchor rather than the passage or its composition, and keeps
  the same-year caution. The reader heading is “Historical background”, and the
  prose names the historical event and says both events could occur in the same
  year; internal anchor/boundary vocabulary belongs to the typed audit record.
  Its own sealed claim/group macros preserve parent and
  anchor identities, exact raw labels, profile, disposition, source ids, and
  visible qualification. Preflight compares both artifacts with the current
  projection and rejects altered context or calls to the internal context
  macros outside the generated artifact. Web conversion preserves the complete
  visible payload. The computation-read seal includes the anchor candidates'
  source records and their ancestry through the existing source resolver.
- The research computation trace seals binding warrants as well as date-claim
  sources. Proper aggregation unions that internal evidence across retained
  routes without changing date identity or the across-all-loci intersection.
  An audit-only assertion still needs its evidence sealed even when it cannot
  be printed as a common Date cell. This metadata does not change the existing
  chronology record or annotation schema; it travels separately to the source
  resolver and into `chronology_cited_sources` and the research-input file
  fingerprints. Sealing `bindings.yaml` alone does not seal the referenced
  passage record or its ancestry. A change confined to that warrant therefore
  invalidates the research seal without inventing a change to the event date.
- Manual consumers may display only the source's raw `label`; they may not
  mint, shorten, or edit a normalized date label. The sole exception is the
  deterministic `annotations` projection: its generated TeX may render the
  tool's concise `display_label` because the same sealed macro invocation also
  retains the subject, relation, leaf profile, disposition, and raw label for
  audit. That display is regenerated from the corpus, never hand-authored.
  Schema 3 gives comparison groups their own sealed macros; those macros carry
  the requested profile and source ids as well as the ordinary claim metadata.
- **What the concise display may print** (2026-10-01, after three published
  defects). It respells and never weakens: a span whose source label hedges
  its year ("about", "around" or "circa" before a year, an era or "the
  year"; a printed "c." or "ca." before a year or era; "approximately")
  prints "c.", because a span's endpoints cannot say the source hedged them
  and "around A.D. 80–100" had printed as an exact span. A hedge on
  something else does not reach the year: "about Easter A.D. 57" states the
  year and hedges the season, and prints "A.D. 57". The rule is written once,
  as `hedges_the_year` in `scripts/_proper_chronology.py`, and the content
  preflight reads printed prose by it, so prose may neither drop a hedge the
  source put on a year nor move one onto a year the source states. The prose
  scan retains qualifications in either era order, including "about the year"
  and parenthesized "approximately"; a boundary keeps both its direction and
  its approximation, so "before c. 165 B.C." never licenses "before 165 B.C."
  A `duration` says how long and never when (§10.0), so it prints the source's
  own words for the
  length in quotation marks, then "(duration)" — "Historical setting:
  “seventy years” (duration)" — and never a second label after the
  relation's ("Prophecy given: Duration: …"), nor the duration's longer
  source sentence as though it were the page's own words; that sentence stays
  in the record. A claim carrying a `derivation` is marked "(derived)" after
  its value, "Event: A.D. 27 (derived).", because §10 requires it to be
  visibly derived wherever it is displayed; until 2026-10-01 the derived
  years printed bare, and only the sealed source label said "derived". The
  record does not carry the mark: its `basis_class = "derived"` already says
  it, and a test holds that class to the derivation across the corpus.
  Source wording that continues a sentence, after a subject
  title and comma, keeps its own case ("…, post-A.D. 70 date"). A candidate
  whose display repeats, ignoring case, one already shown in its group is
  shown once, under the strongest disposition stating it: Luke 2:42 and the
  Catholic Encyclopedia repeating it are one value, and the Holy Family's
  Communion had printed "Preferred: When he was twelve years old;
  alternative: When he was twelve years old". The repeating claim's sealed
  macro stays in the TeX with an empty display, so no assertion leaves the
  artifact. A declared comparison is headed by its relation and then, in
  parentheses, the requested evidence profile's reader-facing name and "for
  comparison":
  "Composition (Catholic critical chronology, for comparison): The Greek
  Gospel of Matthew in the NABRE introduction, post-A.D. 70 date." The name
  is the profile's own `display.reader_name` in `profiles.yaml`, read rather
  than restated; a profile declaring none cannot be compared on a page, and
  the projection refuses it. The visible disposition word of a comparison is
  computed from its claims. No internal key is visible: the profile id, the
  chronology status (`composition-only`) and the source ids stay in the
  sealed macro arguments, which is how a displayed critical assertion still
  identifies its profile. A source is named only as the corpus subject's own
  title names it, and an official Catholic introduction so named is
  editorial scholarship (§4.8), never a definition. `ReaderFacingDisplayTests`
  in `tools/tests/test_proper_chronology_annotations.py` holds each rule.
- The publication projection leads with traditional attribution and the
  passage's identified setting, event or retrospect, then textual history,
  then the distinct prophetic referent. This is presentation order, not a
  change to source authority or the query's stable relation order. Every
  applicable assertion survives. Traditional attribution includes its subject
  title; composition bounds remain explicitly composition bounds. These
  distinctions apply to Old Testament readings as well as Gospel episodes.
  Every event, setting, utterance, attribution, or prophetic claim also names
  its temporal subject in the visible annotation, even when it is the sole
  subject in its group. A number or duration without its subject loses the
  historical context the date is meant to supply.
  A project-derived claim also carries `(derived)` in that visible annotation;
  its source label and typed date remain unchanged in the audit fields.
  An element containing a Psalm also shows an explicit historical-occasion
  gap when no setting, event, retrospect, or utterance applies across the
  whole appointment. `Occasion date unresolved` reports the selected corpus's
  absence, not a claim that all traditional sources are silent. A partial
  answer instead reports that no single occasion date applies across every
  cited locus. Attribution and prophetic fulfilment do not fill this gap.
- `content-preflight` enforces it. `chronology-record-current` regenerates the
  record and refuses a leaf whose copy has drifted — it is generated, so it is
  rewritten from the corpus and never reconciled toward the guide.
  `chronology-annotations-current` checks the generated TeX byte for byte.
  `chronology-claims-supported` refuses a claim the corpus does not assert at
  the verses that element appoints, and refuses a Date cell that bypasses its
  matching `\chronologyannotation{element-key}`, prints any figure with no
  claim behind it, or omits an appointed Scripture. It also scans reader-facing
  prose for era-qualified forms such as `post-A.D. 70`, `A.D.~70`, and quoted
  date labels. In explanatory dossier prose it also refuses a qualified date
  or a two- or three-digit span that omits its era; every manually repeated
  biblical date must say A.D., B.C., or A.M. so the checker can compare it to
  the generated record. A form whose relation, era, and years are absent from
  the generated default answer and every declared comparison refuses even when
  it sits outside a Date cell. Prefer referring to “the displayed range” over
  repeating a generated date when the number adds no explanatory value.
- **A per-passage date** is the one route by which a locus-specific answer
  reaches the page (maintainer decision, 2026-09-23, escalation STU-005). An
  element whose appointed passages answer differently has no element-wide
  date, and the explanatory row of its dossier — the `\dossierprose` after its
  `\chronodate` cell — may date each passage as `<citation>: <date>`:
  `Ecclus~36:18: 190--170~B.C. or c.~280~B.C.; Ps~121:1: before c.~165~B.C.`
  The citation stands immediately before the colon and the date immediately
  after it; further answers for the same passage follow as `or <date>`, and
  each date keeps its relation word (`before`, `after`, `c.`). The book is
  spelled as `tools/citations` reads it or as the corpus's locus token
  (`Ecclus`, `1Cor`); a spelling the two read as different books (`1 Kings`)
  names neither. Psalms take the record's Vulgate numbering.
  `chronology-claims-supported` accepts the date only when the generated
  record gives it — by source label or generated display, with the same era,
  relation and years — at every verse the label names, and those verses are
  the row's own. It refuses a date the record does not give there, one it
  gives only at another of the row's passages, a label that names no passage
  or a verse outside its row, and, in a row whose passages answer
  differently, an unlabelled date true of only some of them. Outside a
  dossier row the form has no standing and meets the era-qualified scan
  above. The Date cell is unchanged and still carries only its generated
  annotation. The 1962
  [page-2 rule](liturgy/roman-1962-propers.md#page-2-scriptural-date-and-location)
  says when a dossier uses the form.

The second refusal is the one that answers "it does not invent one". A date is
a well-formed integer, so a wrong one reads exactly like a right one, and no
check can tell a remembered figure from a sourced one by looking at it. So the
guide states which assertion each figure rests on, by its subject and
relation, and the check resolves that assertion against this corpus. Where the
corpus answers `undated-in-tradition` or `research-pending` there is no
assertion to name, the cell carries no figure, and the guide states the
absence — which is this section's own rule, made mechanical.

`workflows/OPERATOR.md` and `workflows/ARCHITECTURE.md` carry the workflow
side of it. Other consumers remain bound by §14; a consumer outside the
1962 and explicitly bound postconciliar PC-S adapters has no proper-specific
wiring yet. The source-neutral chronology corpus remains independently
queryable without acquiring any liturgical family's ownership or judgments.

---

## 15. Adding or correcting chronology

1. **Find the reusable subject first.** One researched event bound from fifty
   loci beats fifty researched verse dates, and one composition unit inherited
   by a thousand verses beats a thousand rows. If what you are about to author
   is already an event, bind to it.
2. **Read a ranked source and quote it.** §4.2. Register what you read under
   `guidance/sources.md` — work, edition, artifact, passage — before the claim
   names it.
3. **Choose the relation deliberately.** §5. If two of them apply, author two
   assertions; that is what the model is for.
4. **Author the date structurally**, with the source's own words in `label`
   and its own hedges preserved. Do not resolve an ambiguity the source left.
5. **If a source disagrees with one already held, add it** with a disposition.
   Do not overwrite, and do not harmonize.
6. **If nothing dates it, author nothing.** `research-pending` is correct. Only
   author a `gaps.yaml` row when the status is *known* to be something else.
7. **Run the checks** (§16), and rebuild the generated view in the same commit.

Never fabricate to close a gap. Never promote a superscription to a composition
date because the composition date is missing. Never let a book-level date be
authored solely to move a coverage number.

### 15.1 The ways this corpus has actually been got wrong

Not hypotheticals. Each of these passed a lane's own review, loaded clean,
audited clean, and was caught only when a second reader went back to the
source. Check for them by name.

1. **A quotation from memory.** A note quoted Genesis 18:10 as "at this set
   time I will return to thee". The tracked Douay reads "I will return and come
   to thee at this time" — the remembered string is the Authorised Version's.
   The claim was true; the evidence for it was not. **Read every verse you
   quote out of the tracked text**, and never from recollection, however
   familiar. `.scratch`-style helpers exist for this; `_bible` is the source.

2. **A relative anchor that exists but is the wrong one.** Jacob's twenty years
   of service were anchored on the birth of Joseph, which Genesis places
   *fourteen years into* the term. The loader cannot catch this: it checks that
   the anchor exists, not that the interval is measured from it. **Say what is
   measured, from what, and check the text puts the anchor at the interval's
   start.**

3. **A figure the source reports rather than asserts.** Both books of Esdras
   were dated to 300 B.C. on a clause reading "as most critics think". §4.3
   excludes exactly that, and the same lane had correctly refused a different
   figure on the same ground an hour earlier. **A year inside "most critics
   hold", "some writers say", or a named third party's voice is that party's
   claim, not the source's** — and under this profile usually not a claim at
   all. The units were withdrawn and the books now carry typed silence.

4. **A claim about a source with no retained retrieval.** A gap row asserted
   that four encyclopedia articles "carry no chronological statement of any
   kind". Nothing of those four was retained, so the claim could not be
   checked — and when it finally was, it was false for two of them: "Adam"
   quotes the years of Genesis 5 and "Sara" gives three ages. **Register and
   retain what you read before you characterise it**, including when what you
   are recording is a silence.

5. **A refusal that goes stale in the same wave.** A binding refused to name an
   event "because this corpus holds no event for that episode" while a parallel
   lane was authoring precisely that event; two psalms with one superscription
   ended up with two answers. **When lanes run in parallel, re-read the merged
   corpus before trusting any refusal whose ground is "the corpus does not hold
   it".**

6. **A duration encoded as an offset.** Forty-seven claims used `relative` —
   "N units after an anchor" — to say "lasted N units". Nothing computed with
   them, which is the only reason no wrong date had been produced yet. The two
   are now different precisions and the loader keeps them apart structurally
   (§10.0).

7. **Authorship promoted to a historical occasion.** Ps 21 carried a
   `historical-setting` inferred from "of David" plus the years David reigned,
   while Ps 88 had refused exactly that inference. §8 now states the rule once
   and both stand under it.

8. **Directness confused with applicability.** `dated` required a *direct*
   assertion, so 271 verses of Ezechiel reached by a whole-book
   `prophecy-given` looked undated though the oracle applies to every one of
   them. Status now asks what applies; `inherited` is provenance and decides
   nothing (§9).

9. **A textually distinct locus treated as chronologically nonexistent because
   the projection refused.** The Greek Ecclesiasticus had a date in an
   inspected source and no way to hold it. Mapping status and chronology status
   are separate axes (§3.0.1).

10. **A refusal produced by taking the wrong route, then enshrined in a test.**
    The World English Catholic edition is two hops from the Vulgate; chronology
    asked for a direct row, the direct index is empty, and all 2 094 of the loci
    it prints came back `textually-distinct`. A test asserted that refusal as
    correct. 730 of those loci are the Vulgate's own text, and under the
    corrected coverage rules every one of the 2 094 would have been counted as
    new Scripture.
    **A refusal is evidence about a route until you have checked the route.**

11. **A key stated twice in one mapping.** An edit applied by string
    replacement left a second `sources:` in one claim and a second `label:` in
    two `date:` mappings. Every duplicated pair was identical, so no answer
    moved, and `validate`, the coverage rebuild and 92 tests all passed over a
    corpus that is not valid YAML.
    **The loader now refuses a repeated key by file, line and name (§16).**

12. **A prophet's ministry returned as a book's composition date.** The
    Isaiah unit assigned the ministry's reference era to every verse as
    `composition`, even while its note acknowledged the distinction.
    A note cannot repair a wrong relation. A sourced ministry era may
    orient a received `traditional-attribution`; a source dating prophetic
    activity supports `prophecy-given` only over the extent it identifies.
    A tentative collection hypothesis for one part does not date another
    part or the whole book.

---

## 16. Commands and checks

| Command | Question |
| --- | --- |
| `tools/tpt scripture-chronology validate` | is the authored corpus well-formed and internally consistent? |
| `tools/tpt scripture-chronology query <locus> [--profile <id>]` | what does the selected profile (or declared default) answer with about this verse? |
| `tools/tpt scripture-chronology query <locus> --evidence` | …and what does it preserve about it without answering with it? (§4.6.2) |
| `tools/tpt scripture-chronology coverage [--profile <id>] [--universe distinct-content\|addresses]` | what is covered, by category, in the selected profile and universe? |
| `tools/tpt scripture-chronology coverage --profile catholic-comprehensive-v1 --universe distinct-content --require-date` | does every distinct enumerated textual locus have an answerable positional date or bound? |
| `tools/tpt scripture-chronology coverage --profile catholic-comprehensive-v1 --universe addresses --require-date` | does every supported printed address resolve to a positional date or bound? |
| `tools/tpt scripture-chronology build` | rewrite the generated view |
| `tools/tpt scripture-chronology check` | is the generated view current? |
| `tools/tpt proper-chronology annotations --document <id> --provider <provider> --profile <id> --format text\|json\|tex` | project one proper's relation-aware chronology deterministically? |
| `tools/tpt proper-chronology annotations --document <id> --provider <provider> [--profile <default-id>] --write\|--check` | write or verify that proper's generated TeX annotations under the declared publication profile? |

### 16.1 Complete operational examples

The proper projection is one full command, not an editorial reconstruction.
For Proper 55 its complete plain-text output is:

```console
$ ./tools/tpt proper-chronology annotations --document liturgy/roman-rite/1962/propers/temporal/55-fifteenth-after-pentecost --provider gpt --profile catholic-comprehensive-v1 --format text --plain
row-e3354f50c20b9eae
  Offertory: Ps. 39:2-4 (Vg.; Heb. 40)
  Traditional attribution: David's reign in the usual chronology; Hebron, then Jerusalem
  c. 1055-1015 B.C. (usual chronology; Corbett also reports dates 30-50 years later)
row-a20f93fbcedc6129
  Offertory: Ps. 39:2-4 (Vg.; Heb. 40)
  Historical setting
  Occasion date unresolved
row-9cbdb648dbb1fa0a
  Offertory: Ps. 39:2-4 (Vg.; Heb. 40)
  Composition: Psalms
  Before c. 165 B.C.
row-d1f2ae1c4a38f8b8
  Introit: Ps. 85:1-3 (Vg.; Heb. 86), Ps. 85:4 (Vg.; Heb. 86)
  Traditional attribution: David's reign in the usual chronology; Hebron, then Jerusalem
  c. 1055-1015 B.C. (usual chronology; Corbett also reports dates 30-50 years later)
row-b70e74b8415fb61f
  Introit: Ps. 85:1-3 (Vg.; Heb. 86), Ps. 85:4 (Vg.; Heb. 86)
  Historical setting
  Occasion date unresolved
row-b50c84dfd3d6ffd1
  Introit: Ps. 85:1-3 (Vg.; Heb. 86), Ps. 85:4 (Vg.; Heb. 86)
  Composition: Psalms
  Before c. 165 B.C.
row-62ac1a9c924db98d
  Gradual: Ps. 91:2-3 (Vg.; Heb. 92)
  Historical setting
  Occasion date unresolved
row-a6568ca22a4d96c3
  Gradual: Ps. 91:2-3 (Vg.; Heb. 92)
  Composition: Psalms
  Before c. 165 B.C.
row-7ac588732aa971f7
  Alleluia: Ps. 94:3 (Vg.; Heb. 95)
  Traditional attribution: David's reign in the usual chronology; Hebron, then Jerusalem
  c. 1055-1015 B.C. (usual chronology; Corbett also reports dates 30-50 years later)
row-0e30103c894494f5
  Alleluia: Ps. 94:3 (Vg.; Heb. 95)
  Historical setting
  Occasion date unresolved
row-ffada1eca9c6b49a
  Alleluia: Ps. 94:3 (Vg.; Heb. 95)
  Composition: Psalms
  Before c. 165 B.C.
row-2e2e18552b6ca266
  Gospel: Luke 7:11-16
  Narrated event: The raising of the widow's son at Naim
  A.D. 27 (derived)
row-4cf0e38658626361
  Gospel: Luke 7:11-16
  Composition: Luke; Achaia according to an ancient preface. The place is uncertain
  Disputed: c. A.D. 70; Before Acts and the end of Paul's Roman imprisonment
row-dd010acd9c7be9c5
  Communion: John 6:52
  Narrated event: The Bread of Life discourse at Capharnaum
  A.D. 28 (derived)
row-342694e4e65b2328
  Communion: John 6:52
  Composition: John; Ephesus traditionally
  Proposals span c. A.D. 90-100
row-ef5b00431af4d27f
  Communion: John 6:52
  Final formation: John
  A.D. 90-100 (probable date)
row-9723a3f039f88291
  Epistle: Gal. 5:25-6:10
  Composition: The Epistle to the Galatians; Ephesus, Rome, another Greek city or Antioch proposed. The place is uncertain
  Proposals span c. A.D. 49-58; About 23 years after the Ascension; Four years after the council of Jerusalem
```

The strict distinct-content gate proves that every textual locus the tracked
witnesses and concordances can enumerate has a positional date or bound. This
is the complete output; the named unenumerable systems are part of the result,
not a footnote hidden by the tool. In both coverage blocks the tab-delimited
fields are shown with tabs expanded to spaces for readability:

```console
$ ./tools/tpt scripture-chronology coverage --profile catholic-comprehensive-v1 --universe distinct-content --require-date --plain
profile catholic-comprehensive-v1
universe distinct-scripture-content
verses 37171
runs 1969
status attestation-only 1792
status attribution-only 898
status composition-only 21454
status dated 13027
status not-alignable 0
status research-pending 0
status textually-distinct 0
status undated-in-tradition 0
relation composition 26400
relation final-formation 1249
relation historical-setting 2934
relation narrated-event 7999
relation prophecy-given 2134
relation prophetic-referent 297
relation retrospective-event 414
relation superscription-setting 277
relation textual-attestation 2489
relation traditional-attribution 1645
relation utterance 1476
system greek 1356
system vulgate 35809
system world-english-catholic 6
missing-dates 0
universe-limitation date_completeness_scope enumerated-loci-only
universe-limitation note missing_dates and --require-date apply only to loci enumerated by tracked witnesses and concordances
unenumerable-system nab this repository holds no concordance that enumerates this system's loci, so its native universe cannot be honestly accounted for; chronology may not be authored in it
unenumerable-system nova-vulgata this repository holds no concordance that enumerates this system's loci, so its native universe cannot be honestly accounted for; chronology may not be authored in it
unenumerable-system septuagint this repository holds no concordance that enumerates this system's loci, so its native universe cannot be honestly accounted for; chronology may not be authored in it
multiple-relations 9475
event-assertions 13027
alternatives 14630
```

The address-universe companion checks alternate printed numberings as separate
addresses. Its complete output is:

```console
$ ./tools/tpt scripture-chronology coverage --profile catholic-comprehensive-v1 --universe addresses --require-date --plain
profile catholic-comprehensive-v1
universe supported-scripture-addresses
verses 42589
runs 2315
status attestation-only 1796
status attribution-only 898
status composition-only 25182
status dated 14713
status not-alignable 0
status research-pending 0
status textually-distinct 0
status undated-in-tradition 0
relation composition 31814
relation final-formation 1249
relation historical-setting 4191
relation narrated-event 8013
relation prophecy-given 2134
relation prophetic-referent 532
relation retrospective-event 490
relation superscription-setting 553
relation textual-attestation 2493
relation traditional-attribution 1998
relation utterance 1528
system greek 2156
system hebrew 2530
system vulgate 35809
system world-english-catholic 2094
missing-dates 0
universe-limitation date_completeness_scope enumerated-loci-only
universe-limitation note missing_dates and --require-date apply only to loci enumerated by tracked witnesses and concordances
unenumerable-system nab this repository holds no concordance that enumerates this system's loci, so its native universe cannot be honestly accounted for; chronology may not be authored in it
unenumerable-system nova-vulgata this repository holds no concordance that enumerates this system's loci, so its native universe cannot be honestly accounted for; chronology may not be authored in it
unenumerable-system septuagint this repository holds no concordance that enumerates this system's loci, so its native universe cannot be honestly accounted for; chronology may not be authored in it
multiple-relations 11455
event-assertions 14713
alternatives 15338
```

`make check-scripture-chronology` runs `validate` and `check`, and is part of
`make check`. The focused tests are `tools/tests/test_chronology.py`.

`validate --json` reports `answerability` beside its counts: how many claims
the profiles answer with, how many are preserved, and the population by basis
class, including the `unreviewed` and `unresolved` classes a claim can no longer
be answerable on (§4.5). The report is a description; the gate is the loader. `python3
scripts/chronology_review_diff.py BASE HEAD` compares two revisions as objects,
including the `profiles` and `answerability` sections §4.7 describes.

The loader refuses a mapping key stated twice, at any depth, before it reads
anything in the file as a fact, and names the file, the line and the key.
PyYAML keeps the last of a repeated key silently, so a corpus invalid under
YAML 1.2 loaded clean and every gate behind the loader called it healthy: that
is how three duplicated keys survived a `validate`, a coverage rebuild and the
whole test suite in August 2026.

Because chronology reads `_canon`, `_psalms` and `_deuterocanon`, a change to
the canonical edition's book index, the psalm concordance or the deuterocanon
concordance can change chronology's answers. Run the chronology check after
touching any of them.

`proper-chronology record` and `proper-chronology annotations` permit
nondefault profiles for stdout inspection, but `--write` and `--check` accept
only the corpus's declared default publication profile (whether omitted or
named explicitly). That keeps one tracked artifact from changing meaning with
an unrecorded command-line choice.

---

## 17. What this corpus is not

- Not a general chronology of the world. It dates Scripture and what Scripture
  tells of.
- Not the composition date of an *edition*. `guidance/sources.md` owns that
  distinction and states it: a work's date is when it was written, an
  edition's is when it was printed, and **a composition date is never inferred
  from a printing date.**
- Not a claim of doctrinal certainty. §4.1.
- Not one chronology that silently flattens traditional and critical systems.
  Evidence profiles keep their authority boundaries, and the default cascade
  exposes which one supplied each relation. §4.8.
- Not a claim of completeness beyond the unique loci the repository can
  enumerate. Named but unenumerable witnesses remain outside the exhaustive
  contract. §9.3.
