# Research the Mass

Give the authors what they need to write truthfully: which Mass this is, what its
texts are, the passages worth building on in their authors' own words, and two to five
interpretations those passages support. A short record of well-chosen passages, each
read in its setting, serves them better than a survey.

Read `guidance/liturgy/propers-three-documents.md`,
`guidance/liturgy/propers/research.md`, `guidance/editorial/research-records.md`, and the
profile of this leaf's rite: `guidance/liturgy/roman-1962-propers.md` or
`guidance/liturgy/postconciliar-propers.md`. The second of these says what each record
holds, how long it may be, and the order of the work. This packet adds what the run needs.

## The Mass

Settle a requested date by this edition's own calendar and an official source for that
year. For `undated`, study the formulary without a civil date. If the cycle requested
is not the one appointed on that date, say so in `research/context.md` and give both.
Where the books leave a local choice open, leave it open. In `research/scope.md`, give
for each text the wording the documents may print and the notice it needs.

If `ARGS.research_handoff` names a file, it holds leads from earlier work. Check at its
source whatever you keep.

A new leaf needs a `main.tex` holding only this line, which author-study replaces:

```tex
% Proper-study source owner reserved; author-study supplies the document.
```

## Finding the passages

```sh
tools/commentary-work-index discover --passage '<Book chapter:verses>' --numbering <vulgate or hebrew> --max-results 0
tools/commentary-work-index formulary --calendar <directory under src/sources/calendars> --mass <mass key>
tools/source-library search <source_id> '<words>'
```

Keep each file you download in your working directory, with a `retrievals.md` giving its
name, URL, date, edition and SHA-256. The next stage registers sources from it.

## The source pack

One entry for each passage a document may rest on. The authors write from this file and
the reviewers check against it, so copy the words exactly and include enough of them to
show the author's reasoning.

```toml
schema = 1
contract = "source-pack-v1"

[[passages]]
key = "aug-ps24-3"                 # kebab-case, unique
author = "Augustine"
work = "Enarrationes in Psalmos"
locus = "In Ps. 24, 3"
source_id = "passage...."          # the registered source; leave out until it has one
language = "la"
original = """the exact words read, with ... where cut"""
english = """a translation; leave out when language is en"""
translation = "own"                # or the translator and edition
says = "One sentence: what the passage claims."
limits = "Optional: what it does not say that a reader might assume."
```

For a text whose rights forbid quotation, leave out `original` and `english` and give
`withheld = "<reason>"`.

## The plan

In `research/interpretations.md`, give for each carrying author the words he noticed and
what he concluded from them, in his order. Say which connections between texts are the
study's own. If fewer than two interpretations hold, read further; if there are still
fewer, return `BLOCKED`.

## What else decided something

`research/review-dependencies.toml` holds `paths = [...]`: the files under `src/` that
settled a date, a choice or a right here and are not registered sources, such as a
rights inventory or a calendar registry. A postconciliar leaf always names its
edition's shared Missal owner. The list may be empty.

## The dates

A postconciliar leaf first writes `research/chronology-inputs.toml`, in the form given
in section 14.1 of `guidance/scripture-chronology.md`. Then, for either rite:

```sh
tools/tpt proper-chronology record --provider {provider} --document {proper} --write
tools/tpt proper-chronology annotations --provider {provider} --document {proper} --presentation orientation-v4 --write
```

Both studies print the resulting `research/chronology-table.tex` as it stands. Read each
row against its verses: is this the event they narrate or recall, the right place, and a
date the cited source gives for that event and not for the author or the whole book? An
open question may stay open. Correct a wrong row in `src/sources/chronology/`, and run
both commands again.
