# Research for a Mass's guide

Research gives the three writers who follow it a settled Mass, the passages in their
own words, and questions worth arguing. Read
[the shared core](../propers-three-documents.md) first. The
[1962](../roman-1962-propers.md#what-a-1962-mass-asks-of-the-research) or
[postconciliar](../postconciliar-propers.md#research-and-claim-discipline) profile
adds what its form requires.

## The records

| File in `research/` | Holds | At most |
| --- | --- | --- |
| `context.md` | Which Mass, edition, territory, date and options, and what settles each | 1,000 words |
| `scope.md` | The appointed texts in order with their roles; what was searched for each passage and what was not found; rights; the list "Read but not used" | 2,500 words |
| `source-pack.toml` | Every passage the documents rely on | |
| `interpretations.md` | Each interpretation's question, claim, carrying authors with their source-pack keys, reasoning, difficulty and four senses; how the interpretations differ | 2,500 words |
| `source-bindings.toml`, `source-dispositions.toml` | The registered source behind each passage, and what each offers the shared commentary | |
| `review-dependencies.toml` | Other records beneath `src/` whose content decides something here, such as a calendar, rubric or rights record | |
| `chronology.toml` and the tables made from it | The dates of the appointed Scripture, generated | |

## Order of work

**Settle the Mass.** Establish the edition, territory, date and options from the books
that govern them. An error here is carried into everything after it.

**Read the appointed texts.** For each, establish who speaks, to whom and in
what situation, and what stands just before and after. Note what the Mass keeps,
changes and leaves out. A chant or prayer that adapts Scripture has a passage of its
own to study.

**Find their readers.** Look for direct exegesis of each passage, then for later
reception by the saints. `tools/tpt commentary-work-index discover` lists works by
passage, and `formulary` finds liturgical commentaries by the elements of the Mass.
A catena, an index or a search result is a lead: open the work, and read far enough
around the passage to know whether the voice is the author's or an objector's. When
a promising witness is out of reach, try the other lawful editions of the same work
before recording the limit.

**Look for the difficulty.** An interpretation needs a place where the words raise a
real question and a good reader has reasoned his way through it. Group authors by
what they argue; a shared word or theme is not yet an argument. One author may serve
several interpretations through different passages.

**Fill the source pack as you read.** `original` is the exact wording. `says` is what
the passage claims, in one sentence. `limits` is what a hurried writer might
wrongly take it to say: that this is an objection he answers, that he is explaining
another verse, that the link to today's Gospel is not his. Where rights forbid keeping
the words, `withheld` gives the reason.

**Leave registration to the next stage.** It registers and binds what the source pack
relies on, from the pack and your retrieval notes. Anything else you read goes under "Read
but not used" with its author, work, locus, where it was found and its hash if you
retrieved it, so that a later library pass can pick it up.

**Check the dates.** Generate the tables from the
[chronology corpus](../../scripture-chronology.md#141-the-propers-wired). Confirm
that every appointed passage is covered and that the writer's time, the setting and
the event described are kept distinct. A wrong date is corrected in the corpus. The
dates are judged here; later reviewers only confirm that no prose contradicts them.

A reviewer of research blocks on a wrong or unsupported claim, a missing or misread
passage, or a wrong appointment, date or right. Bookkeeping that no document depends
on is an advisory.

## Reading test

Using only the source pack and `interpretations.md`, take each interpretation in
turn and answer:

- Which appointed words raise its question?
- How does each carrying author get from those words to his answer?
- What in this Mass reads differently if he is right?

An answer you have to supply from memory marks evidence still missing. Then set the
interpretations side by side: if two end in the same general application, they are one.
Last, find the hardest or weightiest thing these texts say, and check that it was not
passed over for a more familiar theme.
