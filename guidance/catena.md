# The catena: presenting commentary beside the passage it comments on

A design study for a page that walks the Bible chapter by chapter, shows the
chapter's text in a translation the reader chooses, and beside it shows the
commentary this project holds on that chapter, oldest first.

The name is descriptive. A *catena* is the genre — a chain of excerpted comment
running beside the text — and this is not a reproduction of Aquinas's
*Catena Aurea*, which is one particular thirteenth-century catena on the four
gospels and a work this project may later carry as a source. Where the two could
be confused, the work wins the name and the page takes another.

This began as a design study written before anything was built, so that the
addressing, granularity and storage decisions would be settled *before*
acquisition — those being the decisions that are expensive to revisit once
several thousand fragments have landed under the wrong key. That worked, and the
study has since been overtaken by its own subject: the page is live at `/catena/`
and the edge exists. [Section 7](#the-page-as-it-stands) describes the page as it is
now. Where the study first got a figure or a rule wrong, the correction is
made **in place and marked**, because a design document that quietly agrees with
whatever was built is no longer evidence of anything.

## Evidence conventions

- **[verified]** — measured during this study against this repository's tracked
  artifacts. Reproducible.
- **[sourced]** — reported from an external document, cited, read but not
  independently re-derived.
- **[inferred]** — reasoned from the above. Flagged wherever it matters.

---

## 1. Three layers, and the rule that keeps them apart

The single most important thing this design has to prevent is a lead being
displayed as though it were a text. Three distinct things get confused under the
word "commentary", and the page must render exactly one of them.

| Layer | The claim it makes | Where it lives today | What backs it |
| --- | --- | --- | --- |
| **L1 attribution** | *Chrysostom commented here* | `src/sources/commentary/passage-commentary-index.yaml` | agreement across independent model runs |
| **L2 holding** | *we possess this work, in this edition, under this licence* | the source library | an artifact on disk |
| **L3 fragment** | *these words, by this author, on this locus* | the source library's `passage` records | the text itself |

L1 exists and is large: **562 rows, 61 books, 579 distinct works, 184 authors**,
across 9,083 entries, from 13 harvest runs [verified 2026-08-01]. Re-derive it
from `passage-commentary-index.yaml` rather than quoting this line; it moves
with every run.

L3 also exists, which an earlier draft of this study got wrong and is worth
correcting in place rather than quietly. No field anywhere in
`src/sources/commentary/` can hold the text of a fragment — that much is right
[verified], and it is by design, because the harvest produces an acquisition
list. But the **source library's `passage` record has held third-party prose all
along**: `text`, `transcription_segments`, `physical_line_ranges`, `artifact_id`,
`artifact_sha256`, `states`, `context`, `verified_on`. There are **1,274 such
records**, and four of them are already patristic commentary [verified] — among
them Augustine on John 20:8 and three homilies of Chrysostom on John, each
carrying its text, its transcription segments, a `states` list running
`cataloged → acquired → inspected → verified`, and a verification date. Fifteen
volumes of Schaff's *Nicene and Post-Nicene Fathers* are tracked works.

So the catena does not need a fragment container invented for it. It needs the
container it already has to be pointed at scripture, which is §7.

The gap between L1 and L3 is not a matter of degree. `docs/reading-and-commentary.md`
already states what L1 is: *"The harvest produces an **acquisition list** — which
works to go and obtain — not commentary text and not a citation."* Waiting for L1
to grow will never produce L3. Only acquisition will.

> **Rule 1.** The catena renders L3 and only L3. A chapter with no fragments
> shows no fragments.

L1 may be shown, but only in its own right and under its own label — *works we
believe comment here and have not yet acquired* — never interleaved with
fragments and never carrying the visual weight of one. A row reading
"John Chrysostom — *Homiliae in epistulam i ad Corinthios* (confidence 0.67)"
with no text beneath it is a research note. Rendered in a chain of real excerpts
it reads as a commentary the reader failed to load.

The corollary is worth stating because it saves later work:

> **Rule 2.** Once a work's fragments are held for a locus, that work's L1
> confidence is irrelevant *for presence* at that locus.

We do not need three model runs to agree that Chrysostom commented on
1 Corinthians 1 when his text on 1 Corinthians 1 is on disk. The confidence
figure is a property of the acquisition list and it must not follow the fragment
onto the page, where it would invite a reader to discount a text that is simply
present.

### Catholic author scope — amended 2026-11-07

The active Catena and its acquisition suggestions admit Catholic commentary.
`scripts/_catena_scope.py` applies this rule to the cited person records in
`src/sources/inventories/author-standing-v1.toml`; ecclesial facts have that
single owner. A harvested `role`, a name resembling a saint's, a work's age,
or an edition's public-domain status cannot supply Catholic eligibility.

The policy reports three distinct decisions: `eligible`, `excluded` for an
author recorded outside Catholic communion, and `unreviewed` when identity or
Catholic communion is not established. Only `eligible` enters active fragment
and lead projections. Unreviewed leads remain counted as pending eligibility
review in acquisition accounting. An unknown author is never relabelled
Catholic or non-Catholic merely to complete that accounting. A malformed
standing registry fails the check; each query/build reads a fresh snapshot.

Eligibility follows the **intellectual commentary author**. Its source-library
work's responsible name must agree with the standing registry. A reviewed
work-specific attribution takes precedence over the historical namespace.
This preserves citations to editions printed under a former attribution.
An anthology's editor is not its constituent commentator, and a translator's
confession does not change the author of the translated work. Augustine or
Basil in a Schaff edition therefore remains Augustine or Basil. An
unidentified constituent needs an author/work identity before admission; an
anthology title cannot stand in for one. A Catholic compiler's own continuous
commentary, such as Aquinas's *Catena Aurea*, retains that compiler identity and
its internal attributions; quoted Fathers are not silently rewritten as the
compiler's own words.

Received pre-schism Fathers are admitted through their cited patristic
standing, without imposing modern confessional divisions on them. **Theophylact
of Ohrid is one explicit inherited exception:** the maintainer's
[2026-09-23 standing settlement](liturgy/liturgical-commentators-plan-2026-09-22.md#maintainer-decisions-2026-09-22)
receives him as an ecclesiastical writer on account of his Western reception.
His canonical row retains its Byzantine confession and the contrary Catholic
Encyclopedia evidence; the policy does not rewrite those facts. The present
Catholic-scope request preserves that earlier named settlement. The decision
reports the exception, and a later canonical `non-catholic` standing would
exclude him. This admits no other post-schism Byzantine author automatically.
An author with unresolved communion remains `unreviewed`; antiquity, later
Catholic quotation or the harvest's `ecclesiastical-writer` tag alone cannot
settle that question. Existing censure records and disputed attributions
continue to qualify use of an otherwise eligible author.

This scope governs active use, not historical preservation. Luther's authored
Genesis commentary is excluded from the active chain and acquisition list.
His immutable work, editions, artifacts and passages remain available to
historical research, as do the raw harvest answers. Re-entry of an ineligible
fragment fails validation; generation independently applies the same policy.
Coverage worklists apply it too: a historical work extent may remain stored
without becoming an active acquisition gap. Excluded and unreviewed work
counts are reported separately, and an invalid registry fails the query.
The older measurements below, including the 2026-08-01 account of Luther's
English holdings, describe the corpus before this amendment and remain
historical measurements. They are not present eligibility claims.

Run `python3 -m unittest tools.tests.test_catena_scope` with the ordinary
Catena and commentary checks after changing this policy or its canonical
standing inputs.

---

## 2. The anchor is canonical; the display is projected

A fragment comments on a locus. Which numbering is that locus in?

Chrysostom comments on a Greek text; Cornelius a Lapide on the Vulgate; the
reader may be looking at the Douay-Rheims or the King James. These disagree about
verse numbers throughout and about chapter numbers across the Psalter. A fragment
stored against "Psalm 9:22" with no numbering declared is anchored to nothing,
and will resolve — successfully and wrongly — against whichever edition the page
happens to render.

The apparatus for this already exists. `guidance/versification.md` §8.0 settles
the projection: a set of rules, not a set of verses, where identity writes no row
and each row maps a canonical citation to a locus in an edition's own numbering.
`scripts/_projection.py` derives it. Current sizes: Clementine Vulgate 16 rules,
Douay-Rheims 23, King James 4,313 [verified].

> **Rule 3.** Every fragment anchors to a **canonical** locus — Vulgate
> numbering, the `CANONICAL` constant the projection projects into. The reader's
> chosen edition is reached through that edition's projection, at render time.
> A fragment is never stored twice for two editions.

The chapter's Scripture uses the same projection as a fragment's extent.
`_catena.py structure` emits one lazy Scripture-citation file per canonical
book, covering every chapter independently of held fragments or harvest leads.
The index names its `scripture` directory. Web and terminal readers follow
those citations' native book, chapter, range and order, retaining the edition's
own verse labels. Canonical Psalm 50 therefore reads King James Psalm 51;
a chapter divided across native books follows each projected portion. The
payload contract is governed by `guidance/web-data.md`.

An absent, unreadable or refused chapter projection is a visible refusal.
Neither reader may substitute the same chapter number in the chosen edition.

It also inherits the projection's refusals, and must honour them rather than
route around them. Sixteen psalms are flagged `english_offset_uniform: no` —
their verse numbers correspond while their body boundaries do not — and the
projection deliberately declines to say where the boundary moves, because no
source this project can reach models it.

> **Rule 4.** Where the projection refuses, the page refuses. It shows the
> fragment against its canonical address and states that the boundary in the
> selected edition is not established. It does not fall back to the same verse
> number, which is precisely the wrong answer dressed as the right one.

**Amendment, 2026-12-23: Rule 4 is applied to the chapter and to the verse
separately.** The rule was applied to the whole chapter at once, and it failed
in both directions. One verse without a mapping withheld all of John 6 in the
King James; and a chapter with no recorded problem was linked verse N to verse N,
so that in every English psalm whose title the Vulgate counts as a verse the
commentary stood one verse away from its text. Three statements replace that:

- *The chapter is established* when the canonical chapter's verses are placed in
  the edition by recorded evidence, more than half of them at the least, or when
  the edition's chapters are recorded as corresponding and its verses as not
  (Tobit, Judith and Ecclesiasticus in the King James, the Revised Version and
  the World English Bible). An established chapter is shown whole. Any other is
  refused, in words written for a reader; the recorded reason stays in the data.
- *A verse is established* when `scripts/_catena_alignment.py` gives the
  canonical verse or verses it carries. Links, counts, highlighting and the way
  from a passage to its verses are keyed by the canonical verse, and the page
  prints the edition's own number. A verse that is not established is shown without a link, and one
  sentence says that some verses, or all of them, are not linked.
- *The same number is never evidence by itself.* Identity needs the first verse,
  the last verse and the full set of numbers to agree with the canonical chapter,
  and no recorded title, alias, shift or collation to say otherwise.

Where the count differs, or the numbers agree and the text does not, the evidence
is a collation: the chapter read side by side in the tracked texts and written
into the `COLLATIONS` table of that module. A row that does not account for every
verse on both sides stops the build. The table is a record, like the psalter's
departures. Nothing is aligned by comparing words when the site is
built. A chapter whose numbers agree and whose verses divide at different words
can still be missed; it is corrected by adding its row.

The sixteen psalms flagged above are a fact about the English division of those
psalms. They were applied to every edition, and by their Hebrew numbers. An
edition with Vulgate psalm numbering owes no refusal for them, and the three
English editions are now collated for all sixteen.

---

## 3. Granularity: store the extent, derive the chapter

The page is chapter-shaped. That is a fact about the page and it must not become
a fact about the storage.

**Settled by TASK-101; recorded here because the reasoning outlived the defect.**
The index once carried two granularities that disagreed: of 497 rows, 490 were
chapter-keyed and 7 were verse-or-range survivors of the early pilot runs, all of
them First Sunday of Advent propers. They were not duplicates — `Luke 21:25-21:33`
carried 27 works of which 14 appeared on no chapter row — so the index answered
the same question two ways and the answers differed, both looking complete.

It now holds **490 chapter rows and 7,203 work entries** [verified], and the fold
lost nothing: 7,203 = 7,203, with all 42 works that had sat only on a pilot row
now on their chapter rows.

The ruling corrected a misreading of this very document, which is worth keeping.
Rule 5 below says *store the natural extent* — but Rule 5 governs **fragments**,
and §3 draws that line itself: fragments are not asked for, they are held. The
discovery index is **L1**, an acquisition list built from asking, and its natural
extent *is* the chapter, because "which works comment on Luke 21" is the whole of
what was asked and answered. A verse-range key asserted something the harvest
never learned — that those works address verses 25–33 specifically — which is
this repository's named worst failure wearing a finer address.

So: the index stores the chapter and derives everything finer. Fragments store
their extent. The two layers take opposite defaults, for the same reason.

> **Rule 5.** A fragment is stored at its **natural extent** — the range the
> commentator actually addressed — and the chapter view is **derived**. One
> stored granularity, one derived table, and no hand-keyed restatement beside
> it.

Extent is not a formality. `docs/reading-and-commentary.md` measures why: works
have real limits — Aquinas's *Postilla super Psalmos* stops at Psalm 54, Origen
on Matthew survives only from 13:36 — and the value of the corpus is that it
respects them.

A separate rule already governs the harvest: *"a query never spans two
chapters"*, because grouping across a chapter boundary would silently drop a work
commenting on only one side. That is a rule about **asking**. Fragments are not
asked for; they are held, and a homily on Isaias 63:16–64:7 genuinely spans the
boundary.

> **Rule 6.** A fragment may declare an extent spanning chapters. It then appears
> under every chapter it touches, once, with its full extent shown. It is never
> split at the boundary, because splitting would attribute to one chapter words
> written about another.

When the commentator directly sets two or more separated biblical passages
beside one another, keep one fragment and record each address. The first
is `extent`; the others go in `additional_extents` with the same canonical
coordinates. Name the grounds for each in `basis`. A query in the space
between two ranges acquires no commentary from the comparison. Augustine's
*City of God* XVII.9, for example, reaches two parts of Psalm 88 and Nathan's
promise in 2 Kings 7. His supporting quotation about Saul's persecution
does not make the chapter a commentary on Acts.

---

## 4. Chronological order needs a stated rule, not a sort

"In chronological order" is underdetermined, and each ambiguity has a wrong
answer that looks right.

- **By what date?** The harvest's author-death years are acquisition metadata.
  The Catena reads the work's `composed` date, or a justified fragment override
  where the existing exception applies. A printing, translation, retrieval or
  author-life date never supplies a missing composition date.
- **Pseudonymous works.** A text circulating as Dionysius the Areopagite is not
  first-century. It orders by the date of the *text*, not of the claimed author,
  and the page says whose text it actually is. Getting this wrong would place a
  sixth-century work at the head of the chain, which is not a rendering error but
  a historical claim.
- **Ties and unknowns.** Dated ties sort deterministically. Texts whose
  composition date has not been established form a separate deterministic
  section, with no chronological claim between its members.

> **Rule 7.** Order dated texts by the date of the text. Present texts with an
> explicitly unestablished composition date separately. Where a work's
> attribution is disputed, the page carries the dispute rather than resolving
> it silently.

**Amended 2026-10-23.** A fragment without a numeric composition date may
declare `composition_date_unestablished`, a nonempty plain-text statement of
the evidence actually reviewed and its limit. This records what the project
has not established; it does not assert that scholarship knows no date.
An absent or malformed date alone never creates this class. The declaration
cannot accompany a numeric `text_date` or a numeric year in the work's
`composed`; an old `text_date_basis` still requires its integer override.

**Amended 2026-12-23.** A date found later for a whole work is recorded in
`src/sources/inventories/catena-work-dates-v1.toml`, so that adding one does not
change a work record that reviewed bindings are pinned to. A `composition` row
takes the place of the declaration for every fragment of that work. A
`first-publication` row does not: the year a book was printed is not the year it
was written, so it is shown as a year of printing and the text stays undated. A
row never overrides a year in the work record or a fragment's own `text_date`.

The generator emits `date: null`, `composition_date_status: "unestablished"`
and the trimmed reason as `composition_date_basis`, also retained in the
ordinary lazy `date_basis` payload. Dated rows retain their dates and meaning.
Both readers place these rows after the dated ones and apart from them, in order of
author and work: the page under **Year of writing not established**, the terminal
reader under **Composition date not established**. Their counts include admitted
undated fragments, and the reason stands in the notes of the passage.

This date class changes no other admission rule: checked explicit text,
controller ownership, work and author identity, rights, translation voice and
credits, English-absence records, canonical natural extents, numbering
refusals and disputed parallels remain required. The first three applications
are Chrysostom's Philippians Homilies III-IV and Bede's Mark 10:42-45 block;
their exact evidence and limits are recorded in the
[dated amendment](../workflows/reviews/missal-reader-resume-2026-10-23/CATENA-DATE-AMENDMENT.md).
The earlier 2026-10-22 zero-ready audit remains a record of its original
numeric-date contract, not approval of this amendment.

---

## 5. The label is rendered, so the label must not lie

A catena prints, above each fragment, the author and the title of the work it
came from. That is the first time this project will have rendered a work title
beside a passage, and it converts a currently invisible defect into a visible
one.

**Settled by TASK-100.** This study first reported *two* groups whose canonical
title named fewer books than the group spans — Aquinas and Theophylact, both
labelled *ad Romanos*, against 148 index rows naming the wrong book, 61 at
confidence 1.0. Both figures were low. The check written to enforce Rule 8 found
**four** groups, and the true count of mislabelled rows was **151**, of which 57
sat at confidence 1.0 — all three independent runs agreeing, which does not make
it right, because they share the bias. It is now 0.

    Thomas Aquinas       => Super Epistolas S. Pauli lectura
    Theophylact of Ohrid => In omnes D. Pauli apostoli epistolas enarrationes
    Theophylact of Ohrid => Commentarius in epistulas catholicas
    Albert the Great     => Commentarii in duodecim prophetas minores

The groupings were correct throughout; only the names were wrong, which is why
this was a cataloguing decision and not a data problem — as the four-item list in
`docs/reading-and-commentary.md` predicted when it asked whether a per-book
commentary is named by the whole or by the part.

Two lessons the correction leaves behind. A hand-written detector reported the
smaller number because it recognised only the Latin book-names it had been given;
the landed check derives its vocabulary from the ledger instead — a word counts as
a book name only if every attributed title carrying it landed on one book, at
least two authors use it, and at least three distinct titles do. That yields 45
words and correctly refuses genre words: *explanatio* heads 418 psalm attributions
and still fails, because it also heads titles on the Apocalypse and on John. And
the check is **sound where incomplete**: an unproved word is never read as a book
name, so it under-reports rather than inventing. One of the four was found by
measurement rather than by the check, which is what that trade-off costs.

> **Rule 8.** No fragment renders until its work's canonical title covers the
> work's actual extent. The check is cheap: a group's canonical title must not
> name a book that the group's titles do not all share.

---

## 6. Licence is a property of the fragment, not of the author

Nothing about a father being dead for sixteen centuries makes a text of him free
to republish. The Greek may be public domain while a modern critical edition of
it is not, and a modern translation of it is a new copyrightable work with its
own term.

This project has already paid for learning that lesson once: the Knox bible is
in copyright under US renewals R525394 and R646862 until 2039 and 2043
respectively, and the guard that keeps it off the site is that its retrieval tool
refuses any destination inside the repository.

> **Rule 9.** A fragment record names the **edition** it was taken from, and the
> licence is carried by that edition, exactly as bible editions carry theirs. The
> page filters on it. An unlicensed fragment is not hidden at render time; it
> never enters the published artifact.

The consequence for acquisition is that the licence column decides the corpus.
A source that cannot be redistributed is worth much less here than one that can,
whatever its scholarly superiority — and that ranking should drive the
acquisition round, not be discovered during it.

A publisher's explicit permission can authorize a bounded expression without
making it public domain or giving it a Creative Commons licence. Such an
artifact retains `rights_status = "permission"`. Catena and Sources accept it
only through the shared, reviewed artifact-specific permission record; the
status or a `LicenseRef` identifier alone supplies no publication authority.
The grant's attribution and conditions travel beside the passage in both
readers. The November 2026 Origen acquisition covers only the identified
English homily derivative under Roger Pearse's noncommercial grant. It does
not clear the complete mixed-rights PDF, another artifact, commercial reuse,
or an unreviewed author or passage.

---

## 7. The missing edge, which is the only new thing

A `passage` record already carries the text, the provenance, the rights and the
review state. What it does not carry is **what scripture the text is about**.

Look at the `locus` on the Augustine record [verified]:

```
locus = "Augustine, In Iohannis Evangelium Tractatus CXX.9"
```

That is an address in the *commentary's* own work — tractate 120, section 9 —
not in scripture. `context` says what the passage is about, in prose. So nothing
can answer *"every passage record commenting on Genesis 1"*, and that question is
the entire machinery of a catena.

> **Rule 10.** The new thing is one typed, validated edge from a fragment to a
> **canonical scripture extent**. Not a prose field, not a free-text list. It
> carries the extent in `CANONICAL` numbering (Rule 3) at the fragment's natural
> reach (Rule 5).

Everything else the earlier draft proposed as a schema is already provided:

| Need | Already provided by |
| --- | --- |
| the text | `passage.text`, `passage.transcription_segments` |
| the locator | `passage.locus`, `physical_line_ranges`, `artifact_page_ranges` |
| the edition, and so the licence | `passage.edition_id` → `artifact.toml`'s `rights_status`, `rights_basis`, `rights_jurisdiction` |
| language | `edition.language` |
| provenance and review state | `states`, `verified_on`, `artifact_sha256` |
| **the scripture it comments on** | **nothing — Rule 10** |

One point from the earlier draft survives unchanged and matters: a translation is
**not** a field on a fragment. It is a separate fragment of the same work in
another language, with its own edition and its own licence — which is exactly
what lets a father's Greek be publishable while a modern English rendering of him
is not. The source library already models this, because an edition carries the
language and the artifact carries the rights.

For each non-English admission, apply the [English acquisition rule](sources.md#source-first-acquisition-and-storage).
The original fragment may carry `english_versions` when both witnesses have
been checked against the same unit of the work. Each entry names an admitted
English `passage_id`, states whether it translates the `whole` linked unit or
an `excerpt`, and gives the textual `basis` for the correspondence. Shared
Scripture coordinates alone cannot establish that relationship. Each English
reading retains its own complete record, translator, rights and natural bounds.
Run `python3 scripts/_catena.py linkage --json` to see each admitted passage’s
English coverage. An unlinked passage has no checked counterpart in the Catena.
An English link normally applies to every chapter the original addresses.
When an excerpt stops before the author turns to another biblical book,
give the link a `book` field naming the original’s primary book. The reader
then offers that excerpt only in that book. It must still reach every
chapter the original addresses there. For example, the abridged English
text of Augustine on Psalm 77 ends before his discussion of Paul. The
reader offers the excerpt in Psalms and retains the Latin discussion in
both letters to the Corinthians. A `whole` translation must cover every
range of the original.

When an edition divides the translation between several people and identifies
who translated a particular book, set `passage_translators` on the fragment
to those names and cite the division of labor in its basis. Each name must
already appear in the edition's translator credits. In the Edinburgh 1871
*City of God*, for example, George Wilson translated Book XVII.

### The axis the reader chooses along is not the language code

Settled 2026-08-01, on the maintainer's direction that the commentary control
should read *original / English* rather than *la / grc / en*.

The language code is a true fact about an edition and a **misleading one about
the claim**. Three editions of Basil's *Hexaemeron* stand in this corpus:
Severian's neighbour in the original Greek, Eustathius's fifth-century Latin
version of Basil made for the deaconess Syncletica, and Blomfield Jackson's
1895 English. On a language axis the middle one prints "Latin" —
indistinguishably from Ambrose writing Latin himself. A reader asking for the
father's own words would be handed a translation with nothing on the page
saying so, which is [the shape](the-shape.md) §1 in the selector.

> **Rule 11.** A fragment declares whether it carries the author's **own
> language** or a **translation** of it, and the control runs along that axis.
> The declaration is derived, never typed: `original` where the edition's
> language is one the work was written in, `translation` otherwise.

Three consequences worth stating, because each was a decision:

- **The derivation is cross-checked against a second, independent signal.** An
  edition that translates names translators; an edition in the author's own
  language does not. `catena check` refuses a fragment whose two signals
  disagree, because either alone reads perfectly when it is wrong. It has teeth
  in both directions: a translation naming nobody is one this page would publish
  as the author's own words, and an original naming translators is either
  mislabelled or a version nobody has declared.
- **Two ISO code spaces meet at that comparison.** Work records name a language
  in 639-2/B (`lat`), edition records in 639-1 (`la`). Compared raw, Migne's
  Latin of a Latin father is a *translation* of him — a well-formed answer,
  reached correctly, and wrong. Both sides fold through one closed table first,
  and a code the table does not know is an error rather than a guess: an
  unfoldable code compares unequal to everything, so dropping it would make
  every edition of that work read as a translation.
- **The original is one offer and translations are one per language.** A reader
  asking for the author's own words is asking a single question, so a chapter
  holding Ambrose's Latin beside Severian's Greek offers *the author's own
  language* once. Translations are offered by the language they translate into,
  because English and Latin are different offers.

Where a chapter holds nothing in the language chosen, the page says so, says how many
passages it has in other languages, and offers to show them.

**Who made a translation is a second fact, and it is stated too — 2026-12-23.**
Most of the English here was made by a language model, and a reader weighing a
sentence needs to know that before quoting it. `translation_kind` says `human`,
`machine` or `machine-assisted`, and one function derives it from what the
edition record names. `review: verified` says that the words agree with the
artifact they were taken from; it says nothing about who translated them. A
record that names only a publisher establishes no kind. The page then says that the
record does not tell whether a person or a machine made the translation, and
`catena check` lists the edition. An ancient
translator is `human` even when nobody knows the name.

### Three prerequisites the survey turned up

- ~~**No structure file enumerates the canon.**~~ **Done.** It was true when
  written: every coverage was citation-driven — the bible index covers what the
  calendars cite, the propers structure covers the propers, the readings
  structure covers 454 chapters in 31 books — and a catena over *every* chapter
  needs a whole-canon enumeration that no tool wrote. `scripts/_catena.py canon`
  now prints it and `structure` writes it, so
  `build/browser-data/structure/catena/index.json` (generated outside Git, or
  under `TRIPTYCH_BROWSER_DATA_ROOT`) carries all 73 books with their
  chapter counts, tokens and paths [verified]. The prerequisite is recorded
  rather than deleted because it is why the enumeration is derived in one place
  instead of typed into the browser.
- **Whole-work identity reconciliation is partial.** The initial reviewed
  `review.canonical_work_ids` batch in `work-aliases.yaml` identifies Augustine's
  Psalms and John tractates and Chrysostom's Philippians. Promotion carries
  those source-library IDs into the discovery index and mass corpus without
  changing the model ledger. Other leads still deduplicate by author and title.
  Holdings joins cannot fill this field automatically: they can identify a
  constituent of a broader harvested work. The commentary README owns the
  declaration and its duplicate, stale-name and missing-record refusals.

  A held passage can establish commentary on a verse that the harvest never
  suggested. When its work has no matching harvest group, use
  `no_harvest_alias` on the edge and record which author and work titles were
  checked. Where the group exists, use `work_alias`. Both cases require the
  same eligible author, identified work, lawful text and reviewed extent.
- **Editing an existing `artifact.toml` cascades a review obligation.** Its
  fingerprint feeds every segment, passage and corpus above it, and 101 tracked
  binding files carry pins. This is deliberate policy, not a bug. New records are
  cheap; edits to old ones are not.

### What binds any page built on this data

Two rules from the header of `src/web/browser/shared/browser-core.js` bind the
catena and rule out the obvious shortcut:

- **The cost of a new translation is additive, never multiplicative.** It adds
  that translation's own files and changes nothing else.
- **The join is made in the browser, at read time.** No static pages, no verse
  text inside the structure files, and no cache on disk for each pair.

A catena that rendered chapter × translation × fragment-set in advance would break
both.

---

### The page as it stands

This part describes `/catena/` for whoever changes it. The page is
`src/web/browser/catena/`. `tools/tests/test_catena_production.py` replays it
against the published data and holds most of what follows;
`tools/tests/catena_recovery_focus_gate.mjs` checks focus and reflow in a real
browser. The terminal reader shares `catena-model.js`, so a function there keeps
its name and its answers. Its own layout is described in
[`scripts/lectern/README.md`](../scripts/lectern/README.md).

**What stands where.**

- From `60rem` up, Scripture stands on the left and stays in view while the commentary
  beside it scrolls. Below that Scripture comes first and commentary follows; a bar at
  the foot says which of the two is on the screen and goes to the other where the
  reader left it.
- One bar stands above both: the reference box, book and chapter, Bible, commentary
  language, and **View**. Below `75rem` the Bible and the language move into View. On
  a phone only the book and chapter stay when the page scrolls, because the room is
  for the text.
- Scripture and commentary load and fail separately, so a Bible that does not load
  hides no commentary. A failure offers another try and is never kept as an answer.
- An address with nothing in it opens the start page: the reference box, a few places
  to begin, and every book. It fetches no chapter.

**The commentary column.**

- **A passage is one piece of commentary by one author.** Its original and its
  translations are versions of it and count once, because three languages of one
  homily are not three witnesses. Only a checked `english_versions` link within one
  work joins versions; an unlinked pair stands as two passages. Only a `whole` link
  joins rows into one passage. A version tied by `excerpt` is shown under every
  original it serves, never joins them, and is not counted as a passage of its own
  when at least one of its originals is in the chapter.
- The verses printed beside a passage are the verses it is listed under: those its
  first version is recorded on, widened where another whole version reaches further.
  An excerpt widens nothing.
- **Comment on the chapter, mentions in passing, and passages on the whole book are
  three lists.** The first that has anything is open; the others wait closed with
  their counts. A quotation in a work about something else must not read as comment
  on the verse.
- After them, closed and never counted as commentary: the works with nothing in the
  language chosen and why, the works held that cannot be shown yet, and the works
  only believed to comment here.
- A passage is one entry: its verses and its opening words. Ordered by work, the
  author, the title and the year stand once above its passages. A translation is
  marked as made by a person or a machine, or by a maker unknown.
- A list opens with about 60 entries. Every work shows up to the same number of them,
  and at least one, so that a long work does not hide the short ones; the rest are
  one step away.

**Order and choices.**

- By work, oldest first. Within a work, by verse. Works whose year of writing is not
  established follow under a heading that says so, in order of author. The year of a
  first printing is named as one.
- By verse, under the verse where each passage begins. Within a verse, dated
  passages come before undated ones.
- The list prints the date in the words of its record, cut at the first comma or
  bracket and with its form made uniform (`c.`, an en dash). The whole of it stands
  with the source.
- Commentary language is a choice between everything, English, English with no
  machine translation, the author's own language, and a translation into one other
  language. A passage stays if any of its versions answers. Asked for no machine
  translation, an open passage shows no English that a machine made. Otherwise a
  person's English stands before a machine's.
- One author can be chosen, and stays chosen from chapter to chapter. Where that
  author has nothing, the page says so and links the nearest chapters before and
  after that have something.
- **An empty list says which choice emptied it and offers to undo that choice.**

**Choosing a verse.** A verse number shows the commentary that touches the verse.
Chosen again, it leads back to the whole chapter. Neither side is clipped: the
chapter stays whole and a passage keeps its full extent (Rule 5). The count given
with a number is of comment on the verse, in the present choice; mentions in passing
are left out of it. A verse with no established correspondence is printed without a
link (§2). Opening a passage rules the margin beside its verses, except where it
takes in the whole chapter, since a rule beside everything marks nothing.

**The address is the state.** Every choice writes it and every arrival reads it.

| Key | Names |
| --- | --- |
| `book`, `chapter`, `bible` | the chapter, and the edition it is read in |
| `verses` | one canonical verse, or an ascending range such as `3-5` |
| `voice` | `english`, `english:human`, `original`, or `translation:<language>` |
| `at` | a passage, by the id of any of its versions |
| `only` | an author, by person id |
| `order`, `layout` | `verse`; `scripture` or `commentary`. The usual ones are not written |

- A new chapter, verse, Bible, language or author is a step that Back undoes. Opening
  a passage, the order and the layout change the address in place. Within one visit
  Back opens the same passages and puts the one that was at the top of the screen
  there again. A height in pixels does not last, because what stands above may be
  drawn at another height.
- A link to another chapter carries the present choices, and is written again when one
  of them changes.
- An `at` that names an excerpt of several originals opens the first of them. A link
  made from one of them names that original instead.
- Changing the chapter drops `verses` and `at`, which belong to it, and keeps the
  other choices.
- `#find=` is a search, with `in`, `only`, `language` and `made` to narrow it. A bare
  reference after the `#`, or in `ref=`, is read as if it had been typed.
- **An address that cannot be used is never corrected silently.** An unknown key or
  value, a verse the chapter does not have, or a key given twice leaves the address as
  written, whether the chapter is already open or not.
  The page names what is wrong and links the address without it. Otherwise the reader
  would be told that they had asked for another chapter.
- A passage in `at` that the other choices hide is offered. One that is not in the
  chapter is said not to be, with a link to the Source Library.

**When text loads.**

- Opening a chapter fetches the chapter's record and its Scripture, and no words of
  commentary. A passage's words are fetched when it is opened and kept for the visit.
- Opening every passage at once is offered under View. It says roughly how much it
  will download before it starts, and can be stopped.
- A passage holds a screen's height until its words arrive, so that nothing moves
  under the reader. A late answer writes nothing into a passage that has left the
  page.
- The browser's find-in-page sees only what is open. The page says so and points to
  its own search.

**An open passage** stays where its line was. Above the words stands what a reader
must know before quoting them: a note on the author's standing where there is one,
who or what made the translation, any note on the quality of the text, and any
licence whose terms go with it. Below them stand the other places it comments
on, the notes, the source with its edition and licence, the ways to link, cite and
copy it, and the next passage.

- It opens in the version the address names, unless the reader last asked for both
  languages together; then in the language last chosen; then in the language chosen
  for the chapter; then in English, or failing that in the author's own. **Both** sets
  the original beside the English where there is room.
- **Copy text** gives each version shown and after it that version's own citation, so
  that no translator is credited with another's words. It copies no words that have
  not arrived.
- **The words are the record's own.** Structure adds paragraphs, italics for the
  verse explained and weight for a speaker's name, never a letter, and text is
  never read as markup. Where the structure does not account for every word, the text
  is shown without it. The text face would print *u* as *v* in Latin; that is
  switched off.
- With a verse chosen, the reviewed sections on it come first, as the next part sets
  out.

**Search.** Words that are no reference are offered as a search, and its two files
load with the first search, because most visits never search. Results stand under
their books, and each opens at its passage. Where a phrase has a word too common to
be indexed, the count says "up to" until the passages have been read. The Latin or
Greek behind an English version is not searched, and the page says so.
[Web data](web-data.md#fragmentation-chapter-addressed-spine-content-addressed-payload)
owns the index.

**Printing** prints the chapter and the passages now open. A closed passage in an
open list prints as its line. The copy names the chapter, the Bible, the language and
the author chosen. A passage whose words are not all there stops the print, and so
does a choice changed while it is being prepared, or a Bible still loading; the browser's own print command is
held to the same test. Part of a selection must not pass for the whole.

**Keyboard and focus.**

- The verse numbers are one Tab stop. The arrows, Home and End move among them, so
  that a long psalm does not stand between a reader and the commentary.
- Outside a control, the left and right arrows change the chapter. In the reference
  box, up and down move through what it offers and Enter takes it. Escape closes an
  open menu and returns to what opened it.
- Closing a passage returns to its line. **See the verses** goes to its first verse,
  and is offered once the verses stand and can be matched. A choice made in the
  commentary column keeps the reader on that control, or on the heading of the
  commentary where the control is gone.
  A verse chosen from the commentary, or on a narrow page, leads to the heading of
  the commentary.
- A verse number answers over at least `1.75rem` each way. At 320 pixels with the
  text doubled, no control leaves the page.
- A new chapter is announced in one line, not read out.

**Budgets.** Raise one only with a reason, in the change that needs it.

- Every file of the page has a ceiling after gzip, in `SIZE_GZ` and `SEARCH_GZ` in
  `test_catena_production.py`. A file without one fails.
- The largest chapter is first drawn in at most 1,500 elements, with at most 60
  entries in a list.
- An address that cannot be used costs only the indexes. A chapter costs its own files
  and no commentary text. Opening a passage costs one request at most.
- A link to a passage longer than the screen has a layout shift score below 0.02
  when the words arrive (`test_catena_snippets_reader.py`).
- [Web
  data](web-data.md#fragmentation-chapter-addressed-spine-content-addressed-payload)
  owns the limits on the data files.

### Verse-specific excerpts within a held passage — 2026-11-08

A long admitted fragment can carry reviewed internal Scripture links in
`src/sources/commentary/passage-snippets.yaml`. These links select the source's
own complete argumentative sections; they are not new fragments, translations,
or evidence of another witness. The fragment retains its natural extent and
full text. A Scripture quotation elsewhere in that text is not automatically
commentary on the quoted verse.

`scripts/_catena_snippets.py` owns the closed sidecar contract and validation.
Each parent text is hash-pinned; each selected span has exact offsets, a
canonical extent contained within the parent's, a source locator and a reviewed
basis. Source-side offsets count Unicode code points; the producer emits UTF-16
offsets for both readers' shared model. Neither layer searches for substitute
wording when a pin or boundary fails. The generated `source_record` identifies
the controlling edition, artifact and available physical bounds without moving
or copying the source text.

The readers show overlapping reviewed sections first and offer the entire
natural fragment as context. When no reviewed section matches, they retain the
full fragment; missing internal links do not establish missing commentary.
Source wording, translator identity, rights and edition-numbering refusals
retain their existing owners. `python3 scripts/_catena.py linkage` reports
linkage coverage across the whole admitted corpus and the long passages still
requiring internal-boundary review. Its counts describe that pass, not complete
semantic indexing of every acquired work.

## 8. What must be true before acquisition begins

Most of this list is now discharged. It is kept in order, with what settled each,
because a checklist that only ever grows teaches nothing.

1. ~~**TASK-101** — one locus granularity.~~ **Done.** The index stores the
   chapter and derives everything finer; see §3.
2. ~~**TASK-100** — canonical titles that cover their works' extent.~~ **Done.**
   Four groups renamed, 151 mislabelled rows to 0; see §5.
3. ~~**TASK-95** — the projection consumed by something.~~ **Done.** One parser
   for `verse-aliases.tsv` instead of two, and an edition that will not project
   now fails the build rather than resolving quietly.
4. ~~A licence survey of the candidate text sources.~~ **Done, and it is the
   hardest finding of the pilot.** The first pass covered ten target works on
   Genesis and found two with a public-domain English text. The survey has since
   been widened to all **66 distinct works** the index names on Genesis, from
   1,746 alias queries over 327 catalogue candidates: **34** carry an affirmative
   public rights basis, **57** have reachable text at the upper bound, four have
   candidates but no text layer, and five have no candidate at all [verified,
   `genesis-availability-survey.yaml`]. The finding survived the widening — the
   English translations that exist are 20th- and 21st-century, the earliest
   expiring 2052. This is not a gap more effort closes.

   **It survived a third widening, 2026-08-01, run against the twelve works
   actually held rather than against the acquisition list.** Four reach English
   and all four already did — Basil in NPNF 2-8, Gregory of Nyssa in NPNF 2-5,
   Augustine's *City of God* in Dods, Luther in Lenker. **Eight reach none, and
   the lane authorised to acquire English landed zero**, because for six of the
   eight the only English is in copyright and for two — Angelomus of Luxeuil and
   Remigius of Auxerre — no English translation of any date could be found at
   all. Four of the negatives were settled against the actual tables of contents
   of the series that would have carried them, volume by volume, rather than
   inferred: the *Hexameron* is not in NPNF 2-10, the *Hebrew Questions* are not
   in NPNF 2-6, *De Genesi ad litteram* is in none of Dods's fifteen volumes,
   and Giles's twelve-volume Bede translates the *historical* works only, by its
   own title page.

   Two public-domain partials were found and deliberately not landed: Jerome's
   own preface to the *Hebrew Questions*, which stands among the Prefaces in
   NPNF 2-6 and answers no chapter of Genesis, and an English of Severian's
   first homily made from Bareille's 1865 **French** rather than from the Greek
   — a translation of a translation, which is a third claim again and would have
   to be rendered as one.

   All of it lives in `src/sources/commentary/translation-absences.yaml`, one
   row per work per language, and the check has teeth in both directions: a work
   standing in the catena with no English and no row saying why is a build
   failure, and so is a row claiming a work reaches no English while the library
   holds an English edition of it. The page prints the reason where the reader
   meets the gap, which is the point — an unexplained absence is what invites
   somebody to fill it, and the way this project would fill it is a fluent
   English of a Latin father made here.
5. ~~The scripture edge of Rule 10, with a validator.~~ **Done.** It lives in
   the manifest `src/sources/commentary/fragment-loci.yaml` and its per-book
   shards under `src/sources/commentary/fragment-loci/*.yaml`, *beside* the
   passage records rather than inside them, because a field added to a passage
   would move its `source_fingerprint` and hand a review obligation to every
   pinned binding above it.
6. **`work_id` reconciled** between the harvest's leads and the source library's
   work records. Partial: three complete works have reviewed canonical IDs;
   the remainder needs the same whole-work review, not an inferred holdings join.

Two things the pilot added to this list that the study did not anticipate:

7. **Retrieval must not route source text through a model.** Demonstrated, not
   feared: asked for a verbatim text, one route returned Basil exactly and, from
   the same host under the same instruction, a **paraphrase** of Gregory of
   Nyssa. See `guidance/sources.md`.
8. **The unencumbered Latin is OCR wreckage and the clean Latin is encumbered.**
   Migne PL 34's Internet Archive text layer corrupts roughly one word in eight.
   For every work reachable only in Latin the cost is transcription, not download — which
   is a different project from acquisition and should be planned as one.

## 9. Prior art

Deferred: a survey of CTS/CITE canonical URNs, Biblindex, existing digital
catenae, and the bulk availability and licensing of the patristic text corpora is
in progress and will be folded in here. It is expected to bear chiefly on §2
(addressing) and §6 (licence), and may replace the addressing scheme proposed
here with a standard one, which would be a better outcome than keeping ours.

---

## 10. Coverage: what is held, against what the work reaches

Everything above governs a fragment that exists. Nothing above governs the
fragment that does not, and that is where the apparatus had a hole.

A reader noticed that the excerpts from Augustine stopped at Genesis 3.
At that point `catena check` reported 1,351 fragments without indicating
where commentary was missing. In *De Genesi ad litteram* the continuous
exposition ends with Genesis 3, though Augustine also interprets later
verses, including Genesis 42:38 in XII.33. In *De civitate Dei* the three
excerpts then held over Genesis 1–2 reflected the limits of acquisition.
The original count could not distinguish these cases.

They are indistinguishable *in principle*, not for want of effort. The index
and the fragments together cannot say how far a work goes; only the work can.
So the extent is stored, once, per work and book, with its basis — the
author's preface, the printing's own headings, or a second work written to
supply what the first left undone — exactly as `composed` carries
`composed_basis`.

> **Rule 12.** A work's extent is recorded where it can be sourced, and the
> coverage check subtracts it. Where it is not recorded the difference between
> named and held is reported as **unexamined**, never as a gap. "We have not
> established where this work ends" and "this work is missing" are different
> claims and the record must be able to say which it is making.

Four readings, and they must not collapse into one number:

| Reading | What it means | What to do |
| --- | --- | --- |
| `complete` | the extent is recorded and held entire | nothing |
| `gap` | chapters with no admitted fragments inside a **continuous** work’s extent | inspect held text; acquire a witness if needed |
| `not-established` | chapters unheld inside a **selective** work's extent | read the printing before calling it anything |
| `unexamined` | no extent recorded | establish the extent, and only then ask |

Two consequences worth stating because both were decided against the obvious
alternative.

The extent lives *beside* the work record and not on it, in
`src/sources/commentary/work-extents.yaml`. This is not tidiness. `work.toml`
has a closed field set, and opening it moves that record's
`source_fingerprint` and every fingerprint descending from it — measured at 53
reviewed bindings across 17 tracked files for one Augustine record alone. §7
already states the policy; `fragment-loci.yaml` already obeys it. The cost is
that a work's prose `description` may also state its reach, and the guard
against those two drifting is not discipline but a check: a recorded extent
that a held fragment of the same work already reaches past is a hard failure,
because either the extent is short or the fragment is misplaced and the
subtraction reports a clean corpus either way.

And a gap never fails the build. An unacquired work is not a defect, and a
`check` that stayed red until someone had gone and got the rest of *De
civitate Dei* is a `check` nobody could ship. What fails is the extent record
being unusable. What *prints*, on every run, is the count — because the whole
reason a work sat held on a sliver of itself was that every gate passed and
none of them said anything about absence. `guidance/the-shape.md` §4: absence
is data, and it has to have somewhere to live.

`commentary-work-index coverage` is the verb; `make check-commentary-coverage`
is the one line it prints into the build.

**Amended 2026-11-07.** A fragment’s harvest alias can name a broader collection:
Lapide’s Scripture commentary includes a Pauline work, and Aquinas’s four-Gospel
Catena includes separately registered Gospel works. That relationship does not
make every collection-level chapter lead a claim about each constituent.
Coverage assigns such leads to an owning work only when its canonical or
alternate title equals the canonical alias name, or the reviewed
`work-aliases.yaml` whole-work identity establishes equivalence. Unresolved
collection identities retain their chapter leads in a separate reported list;
they do not inflate constituent gaps. Positive sourced work extents and actual
fragment extents still establish the constituent’s coverage.

Here “held” counts admitted fragments. A complete searchable OCR or electronic
witness may already be acquired while most chapters have no admitted excerpts.
Consult `discover` and the exhaustive `audit` before treating a fragment gap as
an acquisition gap. The original-language and English expression remain
separate holdings, and raw OCR remains discovery text.

---

## 11. Holdings: what is held of a lead, through the records that contain it

§10 subtracts what is held from what a work reaches. Before that there is a
simpler question, and it was being answered wrongly: **is this lead held at
all?** L2 in §1 is "we possess this work", and the library possesses a great
deal of it only *inside another record* — a Migne volume, an Opera omnia tome,
an NPNF or ANF anthology, a periodical, a whole-volume optical layer filed under
whichever constituent a lane happened to be reading. Nothing linked a container
to what it contains. A sweep that checked each lead by its own work record
therefore reported held witnesses as absent, and one proper study did so in
three consecutive review rounds: Aquinas on Matthew, printed entire in the
Venice tomus the library held, has no record of its own, and PL 37 said only in
prose that it carries Augustine on Psalms 80–150.

> **Rule 13.** A sweep checks holdings through containers, via `discover`. A
> lead is not "not held" because its own work record is missing, a title search
> found nothing, or `source-library` has no record by that id. The answer is the
> `holdings` `commentary-work-index discover` attaches to every work it lists:
> the library records that are that work, with their editions and artifacts,
> and every container recorded to hold it, with the constituent's extent there
> and whether the passage asked about is inside it. A sweep runs `discover`
> with `--max-results 0`, so that no lead is cut: the default cap keeps a list
> readable, and a capped list says so (`truncated`, and a "showing N of M" line)
> rather than passing for the passage's whole list.

The containment edge lives in
`src/sources/inventories/source-containment-v1.toml`, beside the records rather
than on them, for the reason §7 gives: a field added to a work or artifact
record moves its `source_fingerprint` and every reviewed binding pinned above
it. Its own header states what each field claims; what matters to a reader of
`discover` is what the answers mean.

| `holdings.status` | Meaning |
| --- | --- |
| `held` | a library record of the work carries artifacts or segments |
| `held-in-container` | the work has no holding of its own; a container prints it |
| `cataloged-only` | a record or container exists, with no artifact registered |
| `none` | nothing joins the lead; see below |

A container row says how far the constituent reaches inside it: a scripture
extent in canonical numbering, tested against the passage (`inside`,
`partial`, `outside`), or `whole-work` where the container prints the whole of
it and the index already attests the reach. `outside` is a result, not a miss:
PL 37 holds Augustine on Psalms 80–150 and says nothing of Psalm 20.

**The harvest answers at the chapter; a held fragment answers at the verse.**
A sweep of Matthew 9:1–8 was told only that Chrysologus's *Sermones* matched on
the chapter, while Sermo 50 on 9:1–7 sat in the library, collated. The lead's
line, *matched on the chapter, not the verses cited*, is the harvest's claim
(§3) and stays as it is. Beside it `discover` prints the fragment's own claim:
every fragment in `fragment-loci.yaml` whose extent overlaps the verses cited,
as *held fragment overlapping the verses cited*, with its passage id, its whole
extent (Rule 6), and whether it covers all the verses cited or some
(`held_fragments`, `passage` `inside` or `partial`). The citation is converted
into the fragment's numbering before the test (Rule 3), and the test is the one
the container rows use.

A fragment stands under every lead shown whose holdings join its work. One that
no lead shown joins is still listed, after the leads
(`fragments_without_lead`). Rule 2 makes the fragment, not the harvest's
confidence, the evidence that a work is present at a locus, and Rule 14 lets
nothing stand in for `discover`, so a held text the harvest never named at a
passage must not be dropped from the one lookup a sweep may use. Each such row
says why no lead carries it: its work is a lead below the cap, or no lead
listed for the passage joins it. The second is an absence from the joins,
bounded as below. The library holds Angelomus, Remigius and *De civitate Dei*
at Genesis 1:1, and the harvest names none of them on Genesis 1
[verified 2026-09-23].

**"None registered" is an absence from the joins**, and as narrow as
`guidance/sources.md` requires every negative claim to be. A lead reaches the
library by an index `work_id`, an `identities` row in the inventory, a
containment constituent, a catena fragment's `work_alias`, or an exact
author-and-title match through the harvest's own alias titles, the library's
author read up to its first comma or through a declared equivalence — nothing
looser,
because a join made by resemblance is how two works become one. A work held
under a name none of those reaches is still reported absent; the remedy is an
`identities` row with its reason, never a fuzzier match. The rows are not the
whole-work `work_id` reconciliation of §8 item 6: they close the holdings misses
a sweep has actually hit, including cases where the held work is a constituent
of a broader lead.

`commentary-work-index containment` validates the inventory, and
`make check-sources` runs it. It refuses a container-shaped record nobody has
entered — a work of a declared container type or whose description calls it a
container, an artifact whose own notes call it a whole volume, and any record
another work's segment or catena fragment already points into — an entry naming
a record the library does not have, a malformed extent, and an entry whose
container record has changed since its `manifest_sha256` was pinned. A record
shaped like a container that holds no other work is entered as such, with the
reason. So a new container cannot be registered silently: registering one is
entering it here, read off its own description and notes, with whatever those
do not establish marked unresolved rather than supplied from what such a volume
usually holds.

---

## 12. Mass-keyed loci: the commentaries on a formulary

§11 answers what is held of a lead that a passage names. A liturgical
commentator is never such a lead. He expounds a Mass rather than a chapter:
Rupert of Deutz, Honorius, Sicard and Durandus walk the year's offices, and
Schuster and *The Liturgical Year* the Missal's. The harvest is keyed by
chapter and cut off at 1900, so it lists none of them. They are keyed to the
Mass, and the key cannot be the commentator's Sunday number, because his
numbering drifts from any calendar's. Rupert's *Dominica decima octava* has the
chants and Epistle of the 1962 Eighteenth Sunday and the Gospel of the chair
of Moses. The 1962 Gospel of that Sunday, the paralytic, is his *nineteenth*.
Filed by heading, his chapter lands on the wrong Mass. Filed by Gospel alone,
the chapter sharing five elements with the Mass is lost.

> **Rule 14.** A sweep of a formulary's reception runs
> `commentary-work-index formulary --calendar C --mass M` for the liturgical
> commentaries keyed to that Mass. It also runs `discover`, uncapped, for each
> passage the Mass cites, and reads holdings through containers by Rule 13. No
> commentator's Sunday number, title search or work record stands in for the
> first, and none stands in for the second.

`src/sources/commentary/formulary-loci.yaml` records each locus as the
commentator gives it. It keeps his heading as data and lists the elements he
names: incipits he quotes, scripture he quotes or cites in Clementine Vulgate
numbering, and his own words where he describes rather than quotes. It names
no calendar's mass. `formulary` compares those elements with the calendar
mass's own, on every run. It lists a locus that shares the Introit, Collect,
Lesson, Epistle or Gospel, or two other elements. A quoted incipit is held to
the fullest opening the calendar holds, the prayer's own words where it has
them, because "Omnipotens sempiterne Deus" opens a dozen Collects. A reading
cited by scripture is the same reading where it overlaps the pericope. A chant
cited by scripture is the same chant only where it reaches the verse the
calendar's chant is taken from, because neighbouring chants are cut from one
psalm: *Inclina, Domine* is Psalm 85:1–3 and *Miserere mihi, Domine* is 85:3.
Each listed row shows:

- what the locus shares and what differs, the differing element beside the
  calendar's;
- his heading, with `LABEL DRIFT` where its season or number is not the
  calendar's (information, never an error);
- `WEAK` where every shared element also matches other masses of that
  calendar.

A structural chapter names no element. It is listed only where its stated
occasion is the mass's place in the calendar's own order, such as the Sunday
after an Ember Saturday. One with no such occasion, such as Amalarius on the
September responsories of the night office, carries a topic and is listed
under no mass. No match is stored, so the same rows answer for any calendar.

Each row joins two records. It takes the author's standing from
`src/sources/inventories/author-standing-v1.toml`, which `guidance/sources.md`
describes; where the file names a work's writer, as Lucien Fromage for the
*Liturgical Year*'s continuation, the standing is the writer's. It takes the
work's holding from the containment join of §11.

`make check-sources` validates the file through `formulary` with no mass. The
check refuses an unquoted string, an unknown key, a role outside the
vocabulary, and a structural locus that names elements. It also refuses a
locus whose heading does not occur in the lines of the tracked layer it names;
that is a chapter filed at the wrong lines. A locus read only in a facsimile
gives pages, which are bounded but not replayed, and the check says how many
such loci there are.

A match is a finding aid. It does not show what the commentator says of the
shared elements, and a study still reads the locus and binds it. This section
governs finding commentators. How a study weighs or uses what it finds is not
decided here.

---

## 13. One text under two names: parallels

A sermon that circulated under several fathers' names can reach this library
twice. Two editors each print it among their own father's works, and each
printing becomes a passage record, correctly. Hung twice, the chain would show
one voice as two witnesses, under two authors and two dates, and a reader would
take a single text for agreement between two fathers.

The case that raised it. Migne's Patrologia Latina 52 prints *De paralytico
curato* as Peter Chrysologus's Sermo 50, and Patrologia Latina 57 prints the
same text as Maximus of Turin's Homilia CVIII. PL 57's admonition on the homily
reports the evidence [sourced]:

- the Roman Breviary reads part of it under Chrysologus's name on the
  Eighteenth Sunday after Pentecost;
- Pauli's Venice edition of 1750 ascribed it to Chrysologus, as Combefis had
  done long before;
- the manuscripts name John Chrysostom (Vatican 6451), Severian (Monte Cassino
  102) and Maximus (Vatican 4222 and Laurentianus 36 Plut. XVII);
- the editor, Bruni, declines to impugn the commonly received ascription, even
  as he prints the homily among Maximus's.

Both passage records carry that evidence in their `notes`. The Breviary lesson
and the manuscripts are not held here.

Decided by the maintainer on 2026-09-23:

> **Rule 15.** When the library holds one text under two or more disputed
> attributions, the catena hangs it **once**, under the attribution the
> liturgical books and the received tradition use. The dispute stays in the
> apparatus of the row that is hung. The other records stay unmapped and
> cross-referenced.

Each clause is made checkable, and each way of doing so was a choice:

- **"The same text" is declared, never guessed.** Records are one text only
  where a `parallels` entry in `src/sources/commentary/fragment-loci.yaml` says
  so. The entry names every record that carries the text, and its
  `identity_basis` cites where the identity is shown: a shared incipit, a
  shared reading, an editor's admonition. No likeness of incipit, locus or
  wording is joined automatically; §11 gives the reason: a join made by
  resemblance is how two works become one. An undeclared duplicate is
  therefore not caught, and hangs twice until someone declares it.
- **The received attribution is chosen in a fixed order.** First come the
  liturgical books: the name under which the Breviary or the Missal reads the
  text. Here that is Chrysologus: PL 57's admonition reports that the Roman
  Breviary reads part of the sermon on the Eighteenth Sunday after Pentecost
  under his name [sourced]. Where the books are silent, the received ascription
  as the editions report it decides. That includes an editor who prints the
  text under another name and reports the received one, as PL 57's does. The
  entry's `received_basis` states the ground. This decides where the text **hangs**, not who wrote it.
  Rule 7 still forbids the page to settle that silently.
- **The dispute is visible on the hung row.** That row's `text_date_basis` or
  `basis` must name every other record of the parallel by its passage id. Both
  fields travel with the fragment's words to the page. A row that stops naming
  the other claimants fails the check rather than falling silent.
- **The other records are unmapped, not removed.** They stay passage records,
  with their editions and their notes. They take no row under `fragments` and
  none under `blocked`, since a blocked row also places a record on the page.
  The `parallels` entry is their cross-reference to the row that is hung. The
  cross-reference lives there, beside the records, and not in a source record,
  for the reason §7 gives: editing a record moves its `source_fingerprint`.

`catena check` refuses four breaches of the rule:

- a record not hung that stands under `fragments` or `blocked`;
- a parallel whose hung record is not a fragment;
- a parallel naming a passage the library does not hold;
- a hung row whose `text_date_basis` and `basis` do not name every other
  record.

It also refuses an entry too malformed to be asked those questions: fewer than
two distinct records, a hung record that is not one of them, an empty basis, or
a record declared in two parallels. The Chrysologus row names
`passage.maximus-of-turin.homiliae.1862-migne-pl-57.homilia-108` in its
`text_date_basis`, and Homilia CVIII has no row.
