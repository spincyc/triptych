# TPT Deterministic Guidance Workflow Engine — Architecture

This note is for someone who changes the workflow engine or a pipeline. It says
what the engine guarantees, and why it is built as it is. To drive a run, read
the [operator manual](OPERATOR.md), which also lists the stages.

The engine is `scripts/_workflow.py`, reached through `tools/tpt`. The pipeline
in use is `proper-study`, defined in `pipelines/proper-study.json`. The programs
its gates call are `scripts/_proper_study.py`, `scripts/_proper_publish.py`,
`scripts/_source_pack.py` and `tools/check-content-preflight`.

## What the engine guarantees

Several AI workers in turn make and judge one document. Left to themselves they
would brief each other, and each briefing would lose something, excuse
something, or add a rule nobody had agreed to. So the engine, and no agent,
decides what each worker is told, who works next, and when the run ends.

> Given the same repository commit, workflow version, arguments, workflow state
> and prior results, `tpt` emits the same next packet, byte for byte.

Four further guarantees rest on that one:

- **A result answers one packet.** It repeats the packet's stage and iteration.
  Anything else, whether stale, repeated or from another stage, is refused.
- **A run belongs to one workflow source.** It records a digest of the
  pipeline, its fragments and its schemas, and will not advance against another.
- **An advance happens whole or not at all.** A refused result leaves no trace.
- **No agent accepts a run.** Only a program gate can reach `ACCEPTED`, and only
  after the engine has audited the run's own record.

## Pipelines, fragments and schemas

| Place | Holds |
| --- | --- |
| `pipelines/` | one JSON definition for each workflow: stages, routes, gates, budgets |
| `fragments/` | the text that packets are made of |
| `schema/` | the form each stage's result must have |
| `handoffs/` | research dossiers a run may be seeded with |
| `reviews/` | drivers' accounts of finished runs |

Fragments are kept out of `guidance/` because an agent browsing the repository
reads guidance as instruction. A fragment is an instruction only inside a
packet, to the worker of that stage.

The digest covers the canonical pipeline JSON and the bytes of every fragment
and schema it names, including those a particular run will not use. It thus also
covers what no packet quotes, such as transitions, limits and gate commands. It
does not cover `guidance/` or the gate programs: those are part of the
repository, and the review seals cover the parts a verdict rests on.

A change to any covered file is a new version, and running work does not move to
it. The engine loads only the definition on disk and has no resolver for old
ones, because a run that changed rules halfway could not say which rules its
verdicts were given under. For the same reason a workflow is retired and not
deleted: a `retired` entry in its definition makes `seed` refuse it, while
`status` and `replay` of its finished runs still have a definition to load. The
definitions and fragments of the retired `proper` and `proper-finish` are
therefore frozen. The `proper` workflow is at version 29, and `proper-finish` is
at version 7.

A stage may add fragments under a condition on the run's arguments
(`fragments_when`). `proper-study` uses this for its Spanish companions, so that
an English worker never reads them.

## A run's state

Everything is under `build/tpt-runs/<run-id>/`:

| Entry | Holds | Changes |
| --- | --- | --- |
| `manifest.json` | the run's identity: workflow, digest, seed commit, arguments | never |
| `bootstrap.json` | the exact answer `seed` gave | never |
| `state.json` | current stage, transitions, counters, and the hash of every packet and result | every advance |
| `packets/`, `results/` | what each worker was told and what it answered | added to |
| `seals/` | what each reviewer was given to read | added to |
| `lookahead/` | a packet compiled early | added to |
| `gate-logs/` | the full output of every check | added to |
| `events.jsonl` | times, sizes and reported costs | added to |
| `interventions/` | what a driver told a worker outside its packet | added to |
| `artifacts/`, `web/` | workers' files and converted pages | freely |

The run id is a digest of the workflow, its version, the seed commit and the
arguments, so the same request at the same commit is the same run. That
is why `seed` can be repeated safely: it verifies the existing run and prints
the stored answer again.

Every load checks the state against the manifest and recomputes the run id. A
packet, result or seal is checked against its recorded hash whenever the engine
relies on it. Events are never evidence for a verdict or a route. They hold clock
times, and a packet that depended on them could not be reproduced. `publish`
takes from them only the date and the model it writes in the inspection record.

The directory is ignored by Git and lasts until someone cleans up. Two things
outlive it: the standing findings in the leaf, and the archive the driver makes
with `tools/proper-study-run-archive`.

### The advance transaction

An advance validates the result, chooses the transition on a copy of the state,
and compiles the next packet, all before it writes anything. It then writes the
new packet and its seal, the accepted result, and last the state, which replaces
the old file in one step. If the next packet cannot be compiled, the run has not
moved, and the same result can be submitted again. A file the state does not
name is ignored.

## Compiling a packet

A packet is a header of facts followed by the stage's fragments in their
declared order. Placeholders in the fragments are filled from the arguments.

The header states whatever a worker would otherwise have to infer. The leaf's
path is there because two providers may have leaves of the same name, and a
worker left to assemble it can pick the wrong one. The effort is there because
the level a stage runs at is part of how its result came about.
`REPAIR_TARGETS` lists the owners this stage may name, because a shared fragment
cannot know them.

Findings reach a worker verbatim, in one of four lines. They stay apart because a
worker does something different with each:

| Header | What it carries | What is owed |
| --- | --- | --- |
| `PRIOR_FINDINGS` | the blocking findings that sent the run here | a repair and a report for each |
| `CARRIED_FINDINGS` | blocking findings raised earlier for this stage, when another owner was repaired first | a repair for each |
| `ADVISORY_FINDINGS` | findings a reviewer chose not to block on | nothing |
| `EARLIER_FINDINGS` | a review's own earlier findings | an answer to each |

No timestamp and no machine path enters a packet. A failing check's output does,
because it is quoted in a finding, so the engine first replaces the repository
root and home directory with fixed tokens and shortens long output. A gate
command should not print times or random paths.

`replay` compiles the current packet again from the record and compares hashes.
Whatever is forwarded is therefore *derived* from recorded results by the same
functions that `advance` uses, and nothing is marked as delivered or used up. A
queue that emptied as packets were compiled could never be replayed.

## Reviews and what they rest on

### Seals by reference

A review is sealed when its stage declares a `review_input_command`. When the
engine compiles the review's packet it runs that command, which lists every file
the verdict will rest on with its digest, and stores the list as
`seals/<stage>-<iteration>.json`. The packet, its record and the stored result
carry only the file count, the path and the SHA-256 of that list. The full list
is long and no reviewer reads it, and its digest binds just as firmly.

Only the engine makes a seal. A reviewer who could state what was reviewed could
also restate it after the fact.

What a seal covers is decided under a named contract, currently
`proper-study-v7`, so that the meaning of an old seal never changes. Two of its
choices matter most:

- **Shared registries are sealed by the rows this leaf uses.** Every guide
  registers sources in the same files. Sealing those files whole made work on
  any other Mass expire the research review of this one.
- **The converted page is sealed without its revision stamp.** The reviewers of
  the three documents read the page, so their verdicts cover it. The "last
  revised" line comes from Git and changes with a commit, and leaving it out of
  the digest is what allows a driver to commit at any time.

### Review scope and earlier findings

A fresh reviewer of a dense document will always find something more to say. If
each round were a full cold reading, a sound document might never pass. So from
its second round a sealed review is told two things.

`REVIEW_SCOPE` names the files that differ between what this review last judged
and what it is given now. Each side is made of the review's own seal and the
seals of the earlier reviews that stood at the time. The comparison is between
two *dispatched* seals and never the tree at the moment of submission, so an
edit made while a reviewer was reading is still reported to the next one. A new
blocking finding outside the scope must say why it was not raised before.

`EARLIER_FINDINGS` gives the stage's last blocking findings, each with the
outcome its author reported, together with its last advisories and everything it
has accepted. The next reviewer can thus check each repair and give the same
defect the same id, and may not turn a settled judgement around.

### Severity

A finding is `blocking`, `advisory`, `accepted` or `escalation`. The last two
exist because the first two would be untrue of some real defects. An *accepted*
defect is real and not worth a round of repair; naming it, with the reason,
binds later rounds, so that the next cold reader does not reopen it. An
*escalation* lies in something no stage of the run may write, such as guidance
or a tool. Blocking on it would send a document back for a fault it does not
have. It costs no budget and does not prevent acceptance, and the run reports it
at the end.

### Standing findings

A review stage that declares `records_standing_findings` writes what still
stands against the guide to `evaluations/blocking-findings-v1.toml` in the leaf.
Each stage replaces only its own entries. A pass writes an empty entry, since
"reviewed, and nothing stands" is a different fact from "nobody has looked". The
record is written before the advance commits, and on a blocked run too, whose
findings have nowhere else to go.

No packet reads this file. It is a working-tree file that neither the seed
commit nor the digest covers, so reading it would make one run id stand for
different instructions. To carry findings from one run into the next, they would
first have to become part of the run's identity, for example as a committed
handoff.

## Moving through the stages

### Who repairs what

Every blocking finding names a `repair_target`, and the pipeline maps each
target to the stage that owns it. The engine reads that field and nothing else:
not the prose, the file name or the id. A route inferred from any of those would
be one the engine could not defend. The loader refuses a pipeline whose schemas,
routes and declared owners disagree.

Each artifact has one owning stage, and every other stage treats it as given. An
author who finds an upstream record wrong says so in its notes, for the next
reviewer to send back. Were it to mend the record itself, a verdict already
given would rest on something else, and no record would show it.

When findings name several owners, the run goes to the earliest in the declared
order, because work built on a wrong record cannot be trusted until the record
is right. The others' findings are carried to their owners and are not lost.

A gate can route in the same way, check by check. A refusal of the whole-library
projection goes to `library-repair` and not to research, because its cause
usually lies outside the guide, and reopening research would reopen every review
after it.

### Skipping, reuse and lookahead

A repair high in the pipeline would, taken plainly, repeat every stage below it.
Two rules prevent that without weakening a verdict.

- **An author stage is skipped** (`skip_when_unaddressed`) when it has already
  passed in this run and no finding is addressed to it. Its work stands
  unchanged. Whether it *still holds* after the change upstream is a judgement,
  and it goes to the reviewer who follows, whose scope names what moved.
- **A review is reused** when its present seal, and those of the earlier reviews
  it depends on, equal the ones it passed on. The same evidence would be put
  before a new reader for no reason. If anything differs, the review is done
  again.

Both are recorded on the transition with their reason, so that the record never
shows a stage as done when it was passed over.

**Lookahead** saves time and not work. A stage may name a later author stage
whose packet can already be compiled; `derive-synthesis` names `derive-homily`,
since both draw on the accepted study and neither reads the other. If the packet
compiled on arrival has the same hash, the early result answers it exactly, and
otherwise it is discarded. The packet carries `ACCEPTED_REVIEWS` so that a study
accepted anew changes the hash even if no other line would.

### A review that goes out of date

`source-gates` and `publication-gates` first compare each review's seal with the
tree. A review is also stale when an earlier review has since accepted other
evidence than it had when this one passed. The companions were judged against
the study as it then stood, so a study accepted anew puts both of their reviews
out of date.

A stale review is not a defect in the document, so there is nothing to repair
and no author is dispatched. The gate sends the run to that review by way of its
preflight, which converts the page again. Its pass returns the run to
`source-gates`, whichever gate found it, so that the source checks and `publish`
work on what was accepted last. Only if the new review asks for changes does the
ordinary repair route begin. The gate reports one stale review at a time, in
order, because the outcome of the first can change whether the others are stale.

A pass is likewise withdrawn when the inputs moved while the reviewer was
reading, and the review is dispatched again. Requests for changes stand whatever
moved, because the reviewer did see those defects.

These returns have a small budget of their own. Nothing was judged, so nothing
failed to converge; what the limit catches is some other process writing the
files.

### Budgets

Three limits stop a review or gate that keeps failing. Each says something
different, and the final message names the one that was reached.

| Limit | Counts | Means |
| --- | --- | --- |
| `max_iterations` | the first failure, and each later one where a defect survived its repair | the repair does not work |
| `max_novel_iterations` | successive failures that raised only new defects | the review does not end; a person should decide |
| `max_total_iterations` | all successive failures | the absolute bound |

A pass clears them. Visits are not counted, since a stage that keeps passing on
the way round someone else's loop has failed at nothing.

What shows that a defect survived is the author's own report
(`finding_dispositions`), which every repairing stage must give, or the same id
raised again. A repeated id is evidence only because a sealed reviewer is shown
its earlier ids, and because a gate's ids are its checks' names. Reviewers in
the retired workflows could not see theirs, so for those the engine relies on
the report alone where there is one. `not-repaired` costs its author nothing. It
is the only early sign of a repair that fails, and a rule that punished it would
get optimistic reports instead.

## Gates and programs

Whatever a program can decide, a program decides, before a reviewer is asked. A
gate's checks run one after another, because some share output directories and
because a time limit means little when checks compete for the machine. A check is
one command judged by its exit code. It may name the run's arguments and, under
`run.`, the run's own identity, which is how a check holds a leaf's stated
provenance to the run that made it.

Where a check sits follows from what it reads:

- Up to the homily's acceptance, checks read this leaf and the records it names.
- `source-gates` reads the whole source library once, when the writing is
  settled.
- Checks on every guide belong to the push, and the
  [operator manual](OPERATOR.md#once-per-push) lists them. A run must not fail,
  or wait, because of another guide.

Conversion to the web page is a preflight check for two reasons. A document the
converter refuses would otherwise pass its review first; and the reviewer should
read what the reader will read, since a heading in the wrong place or a lost cue
shows only on the page. This is why no separate web review exists.

### The publish program

Converting pages and writing receipts, release records and a catalog row takes
no judgement when the leaf is sound, so a program does it. `publish` first
requires that each page it converts is the one its reviewer's seal names. It
decides everything before it writes anything, and run again on unchanged sources
it changes nothing. Where something cannot be determined, such as the catalog
row, it stops with the exact reason, and only then does a worker,
`install-publication`, settle that point.

`publish` is a gate that acts and does not judge. It is declared
`required_for_acceptance: false`, because after a worker has finished its job
the run goes on to `publication-gates` and not back to `publish`. The accepting
gate checks what is actually there, whoever wrote it.

The web receipt, `research/web-artifact.json`, binds each output's page by a
digest taken without the revision stamp. It records what was converted, and the
inspection record in `web-edition.toml` says who read it. Neither is an approval.

## Acceptance

A stage that an agent answers may not lead to `ACCEPTED`; the loader refuses
such a pipeline. When the last gate's checks pass, the engine still refuses
unless:

- every review and gate that acceptance requires last recorded `PASS`;
- every review's inputs are still what it read;
- no stage's latest result has a blocking finding; and
- every recorded packet and result is present and unaltered.

The gate's checks speak for the files they read. The audit makes acceptance
speak for the whole run. It follows that the accepting gate must come last: a
stage added after it would leave the audit without a result, so a pipeline that
grows at the end moves acceptance to its new end.

### The replay audit

When a run is reopened by `seed`, the engine walks its record from the first
packet. It repeats every routing decision, skip, reuse, counter and forwarded
finding from the stored results and seals, and compares them with the state. It
calls the same functions that made the decisions. Two implementations of one
rule would sooner or later disagree, and the audit would then report its own
error as the run's.

## Fan-out

A stage may instead be split into *lanes*, each with a packet of its own and a
fresh worker, and joined by the engine. `proper-study` has no such stage. The
retired workflows used it for research and review, and the engine keeps it. Its
rules are that only read-only work may be split, that every declared lane must
answer, and that the engine joins the results in declared order, so that neither
the host's capacity nor the order of finishing can affect the next packet. The
driver never merges or summarizes lanes. Details of use are in
[the history](OPERATOR-HISTORY.md#fanout--host-max).

## Workflow debt

An intervention is something a driver had to tell a worker because the packet
did not. The engine stores it, lists it under `debt` while it is marked
`"encoded": false`, and never puts it in a packet: guidance that arrived by that
road would be part of no digest, and the next run would lack it. To pay the debt,
put the instruction where it belongs, in a fragment, a criterion, a check or a
profile, and mark the record `"encoded": true`. That is a new workflow version
if a covered file changed.

## Changing the pipeline

1. Decide what kind of rule it is. A program check is better than a criterion,
   and a criterion in one fragment is better than the same words in several.
2. Change the pipeline, fragments and schemas together, and raise `version`.
   State the new version in the operator manual.
3. Let a new content rule bind only leaves that state the new version or carry
   its pin in `proper-components.toml`. Published guides must keep passing
   under the rules they were accepted by.
4. Do it when no run is live, or accept that live runs finish on their own
   branch.

Workflow ids share the command line with tool ids. `tpt` refuses to run if one
name is both, because the workflow would silently be out of reach.
