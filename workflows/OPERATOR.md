# TPT Workflow Engine — Operator Manual

This manual is for the driver: the person or agent who starts a `proper-study`
run and keeps it moving. A run makes one guide to one Mass, in three documents:
an expansive study, a concise study and a homily. The engine decides what
happens next and writes every worker's instructions. The driver starts workers,
hands their results back, and deals with the stops.

You need nothing else to drive a run. [ARCHITECTURE.md](ARCHITECTURE.md)
explains why the engine works as it does. [OPERATOR-HISTORY.md](OPERATOR-HISTORY.md)
records how earlier versions worked and how to read their runs.
[The three-document profile](../guidance/liturgy/propers-three-documents.md)
says what a good guide is.

The `proper-study` workflow is at version 27. A run started under an earlier
version finishes on the branch and definition it was seeded with; see
[Runs from an earlier version](#runs-from-an-earlier-version).

## Before you start

**An authorization.** The propers collections are closed except for the targets
the maintainer has opened. Each is one line in
[the production plan](../guidance/liturgy/propers-production-plan.md), for one
provider and one identity:

```text
- Authorized YYYY-MM-DD: provider `claude`, identity `<canonical proper id>`.
```

A registered identity is not an authorization, and neither is a line for
another provider or a neighbouring Mass. Only the maintainer decides one. When
the decision has been given to you, record it and commit before seeding,
because a run is bound to the commit it starts from. A
[reference-only study](../guidance/liturgy/propers-three-documents.md#appointed-text-publication-mode)
needs its own additional line.

**An edition that is ready.** A postconciliar Mass needs its edition's
`propers/registry/` in place, and a `PC-R` or `PC-G` celebration also needs its
row adopted there
([registry](../guidance/liturgy/postconciliar-propers-registry.md)). The 1962
and postconciliar guides to the same Sunday are separate runs that share no
texts, calendar or interpretation.

**An environment that holds for the whole run.** Every gate and every worker
runs with:

- `PYTHONDONTWRITEBYTECODE=1`, because compiled files written under `src/`
  count as browser-data inputs;
- `TRIPTYCH_BROWSER_DATA_ROOT` set to an ignored directory (in a workspace,
  `.scratch/browser-data`);
- a Python with the packages in `requirements-public-alpha.txt` first on
  `PATH`, installed outside the checkout so that they do not become inputs of
  the review seals;
- the Pandoc version pinned in `src/common/web-edition-toolchain.toml`.

A missing or wrongly versioned tool fails a gate as if the document were at
fault, and sends a worker to repair nothing. Check it first.

**A quiet checkout.** Finish and commit tool, guidance and workflow changes
before seeding. While the run is live, let nothing else write the leaf, the
source records it cites, or the code that computes its dates: a review whose
inputs move has to be done again. Unrelated guides may be worked on beside it.
A change to the pipeline, its fragments or its schemas stops the run for good.

## Start a run

```sh
tools/tpt proper-study <proper-id> seed --provider claude --date 2027-01-17
```

`<proper-id>` is the full identity. For a leaf that already exists, any unique
ending of it will do; `tools/tpt proper-study list` prints those.

| Flag | Use |
| --- | --- |
| `--provider` | whose guide this is; the default is `gpt` |
| `--date` | the civil date of the Mass; leave out for a guide to the formulary |
| `--audience` | who will hear the homily; the default is `adult parish assembly` |
| `--research-handoff` | a dossier in the repository from earlier research; its contents are leads, to be checked again |

These choices are fixed for the run. The publication language is derived from
the identity and cannot be passed. For a guide in Spanish whose handoff carries
the generated block of `python3 scripts/_proper_study.py handoff`, regenerate
the block if the English guide has changed since; the
[Spanish rules](../guidance/liturgy/postconciliar-propers.md#published-text-in-spanish-es-us)
say what it is for.

`seed` prints the run id and the first command. Repeating the same `seed`
prints the same answer and changes nothing, so use `status` to see where a run
stands.

## The driving loop

Every command prints JSON whose `instructions` field gives the exact next
command. Follow it until the disposition is `ACCEPTED` or `BLOCKED`.

1. Run the command. The first is the scope gate:

   ```sh
   tools/tpt proper-study <proper-id> advance <run-id> --run-gate --through-gates
   ```

2. When the answer names an AI stage, dispatch one worker with its packet.
3. Submit the worker's result, and return to step 2:

   ```sh
   tools/tpt proper-study <proper-id> advance <run-id> --result <result.json> \
     --through-gates --usage '{"model":"...","input_tokens":0,"output_tokens":0}'
   ```

`--through-gates` runs every program stage that follows, so that each command
ends at the next worker or at the end of the run. `gates_run` in the answer
lists what they decided.

`--usage` records what the worker cost: `model`, `input_tokens`,
`output_tokens`, `cached_tokens` and `seconds`. All are optional and none
changes what happens next; give what your host reports and leave out what it
does not. Give the model for every review at least, because `publish` names it in
the record of who read the page.
The engine adds the elapsed time and packet size itself. `usage <run-id>`
prints a table by stage.

### The stages

| Stage | Done by | Leaves behind |
| --- | --- | --- |
| `scope-gate` | program | |
| `research` | author | the research records and the source pack |
| `source-registration` | author | bindings and new source records |
| `research-preflight` | program | |
| `research-review` | reviewer | |
| `author-study` | author | the expansive study |
| `study-preflight` | program | its converted page |
| `study-review` | reviewer | |
| `derive-synthesis` | author | the concise study |
| `synthesis-preflight` | program | its converted page |
| `synthesis-review` | reviewer | |
| `derive-homily` | author | the homily |
| `homily-preflight` | program | its converted page |
| `homily-review` | reviewer | |
| `source-gates` | program | |
| `library-repair` | worker, only if `source-gates` finds a fault in the library | |
| `publish` | program | receipts, release records, catalog row |
| `install-publication` | worker, only if `publish` or `publication-gates` fails | |
| `publication-gates` | program | `ACCEPTED` |

A run that needs no repair takes nine workers: five authors and four reviewers.

### Dispatch a packet

A packet is a worker's whole instruction. Give the worker three things: the
packet, the path for its result, and the environment above. It is enough to
name the packet file and tell the worker to read all of it and carry it out;
you need not read it yourself. A good place for the result is the worker's own
directory, `build/tpt-runs/<run-id>/artifacts/<stage>-<iteration>/`.

- Start a **fresh worker** for every packet, with no history of the run. A
  reviewer who wrote the work, or who has been told what its author meant,
  is not a reviewer.
- Run it at the **effort the instructions name**. The level belongs to the
  workflow.
- Start **one worker** for one packet, and tell it to start none.
- **Add nothing.** Do not summarize findings, soften them, or pass on advice
  from an earlier stage. If a worker does need something that the packet lacks,
  tell it and [record that](#record-an-intervention).
- Never write a result yourself, and never change a reviewer's verdict.

If a worker dies or loses its way, the run has not moved. Dispatch the same
packet to a new worker.

### Submit a result

The engine checks the result against the stage's form before it moves. A
refused result changes nothing: the error says what is wrong. Send it back to
the same worker to correct the form, and submit it again. Do not correct it
yourself, because which finding was meant is the worker's to say.

If an answer says the run is recorded up to a gate that could not run, the
result was accepted. Correct the cause and continue with `--run-gate`.

### Skipped and reused stages

After a repair the engine passes over work that has nothing to do. An author
stage that has already passed, and to which no finding is addressed, is
*skipped*. A review is *reused* when everything it read is exactly as it was
when it passed. The answer lists both under `via`. This is normal: dispatch
only the stage the instructions name. The next reviewer is told what changed
upstream and judges whether the unchanged work still holds.

### Start the next writer early

The homily can be written at the same time as the concise study, because both
are drawn from the accepted expansive study. At the first `derive-synthesis`
the answer therefore names a second packet under `lookahead`. To save time,
dispatch both, each to its own fresh worker.

- Let both finish before you submit the concise study's result. They write in
  the same leaf, and the next gate reads all of it.
- Keep the homily's result until the run reaches `derive-homily`. The answer
  there says under `early_result` whether the packet is still the one you
  dispatched: `submit` means submit the result you hold, and `discard` means
  throw it away and dispatch the new packet.

This is optional. If the study is reopened in the meantime, the second
worker's effort is lost. To avoid that risk, ignore the lookahead packet.

## When the run stops or turns back

### A review asks for changes

`CHANGES_REQUIRED` needs nothing from you. The engine sends each blocking
finding to the stage that owns the fault and goes to the earliest of them
first. Dispatch what it names. A finding can send the run back to research
from any later review; that is right when a record is wrong, and skipping and
reuse keep the return short.

### A gate fails

The engine turns each failed check into a finding and names the worker who
repairs it. Dispatch that worker. The full output of every check is in
`build/tpt-runs/<run-id>/gate-logs/`.

Look there first if the failure mentions a missing module, a wrong Markdown or
Pandoc version, or a timeout. That is your environment and not the guide.
Correct it, then dispatch the packet with a short note that the cause is
removed, and record the note as an intervention.

### `source-gates` sends the run to `library-repair`

The check behind it builds the whole source library, so the fault is often
outside this guide. The usual one is a source file that Git ignores and this
checkout lacks. Dispatch the worker. If it returns `BLOCKED` because the record
belongs to another guide, have that record's owner repair it, then seed again.

### A review is out of date

Before publication, and again before acceptance, the engine compares what each
review read with what is there now. If something moved, the run returns to that
review, by way of the program checks before it, so that the reviewer reads the
present page. Its packet names what changed. Dispatch it like any other. If it
passes, the run returns to `source-gates`.

The reviews after it rested on what it had accepted, so each of them is then
repeated once in the same way. A change to the research evidence can therefore
cost four reviews. No author is dispatched unless a reviewer asks for changes.

A review whose inputs change *while it is being read* is dispatched again in
the same way. If this happens twice, something outside the run is writing those
files. Find it and stop it, because the engine ends the run if it goes on.

### `publish` fails

`publish` converts the three pages, checks that they are the ones the reviewers
read, and writes the receipts, the release records and the catalog row. It
writes nothing unless all of it can be written. It stops where a decision is
needed, most often about the row. Dispatch `install-publication`: the packet carries the exact
reason, and the worker settles that point and runs `publish` again.

### `BLOCKED`

`BLOCKED` ends the run, and no command reopens it. The final message gives the
reason.

| Reason | What to do |
| --- | --- |
| The scope gate refused | Record the authorization, correct the date or handoff, or adopt the edition; commit; seed again |
| A worker could not do its work | Supply what its summary says is missing, then seed again |
| `failures that did not converge` | A finding came back after its repair. Read it: the author and reviewer may be reading a rule differently, or the evidence may not exist |
| `review did not terminate` | Every round raised something new and every repair held. Decide whether the standing findings are worth another run. This is a question for a person and no verdict on the guide |
| `consecutive failures` | The absolute limit. Read the findings of the last two rounds |
| `the inputs of … moved` | Stop what is writing the files, then seed again |

Archive the blocked run as you would an accepted one. A new run over the same
leaf starts at research. It finds the existing work in place, but no verdict
carries over. Never edit a run's files to get past a stop: they are compared
with their recorded hashes, and an altered run is refused.

### An escalation

A reviewer escalates a real fault that no stage of this run may repair, such as
one in guidance, a tool or another guide. It does not stop the run.
`status` lists escalations, and so does the final message. Act on each, or
record it in `PROJECT-WORK.md`, before the run directory is deleted.

### Record an intervention

```sh
tools/tpt proper-study <proper-id> intervene <run-id> --text "Told the worker that Pandoc had been missing."
```

An intervention records anything you told a worker that its packet did not. It
never reaches a packet. Keep it to a sentence, and name a working directory by
stage and iteration: an absolute path makes the archive refuse the run. `debt`
lists the interventions nobody has yet built into the workflow. If you give the
same one twice, the workflow needs changing.

## Commits

No stage waits for a commit, and a run does not mind commits made while it is
live. Commit when a stage has finished and no worker is writing, as often as
you want your work kept. Commit only what this run made. Workers make no
commits.

`build/` is ignored by Git and removed by `make clean` and `wt tidy`, so a
run's record lasts only until someone cleans up. As soon as the run ends:

1. Write `workflows/reviews/<name>/CYCLES.md`: which rounds failed and why, what
   you told workers, and what the run leaves open. The packets and results hold
   the rest.
2. Archive the run into the leaf:

   ```sh
   tools/proper-study-run-archive <run-id> --cycles workflows/reviews/<name>/CYCLES.md
   ```

   It verifies every file against the run's own record. It refuses private
   paths; its `--help` describes a flag for each kind it can remove. Use the
   narrowest that serves, and never edit the run instead.
3. Commit the leaf and its archive, the source records, the release records and
   the catalog together, in the form
   [the repository rules](../guidance/repository.md) require.
4. Bring `PROJECT-WORK.md` and `promised-deliverables.toml` up to date where
   they speak of this guide.

Do not change the archive tool, or any other tool the run uses, until the run
has ended.

## Once per push

`ACCEPTED` means that this guide is finished. It does not mean that the
repository is ready to publish. The checks below read every guide, so they are
not part of a run: do them once, after the last guide the push will carry.

1. Refresh the source inventories, in
   [the order given there](../guidance/sources.md#migration-and-gates).
2. `make prepare-browser-data`
3. `make check-sources`
4. `tools/tpt public-alpha check`, without naming a document
5. Compile the new print editions, because the deployment typesets every
   edition and waits for it. No stage of a run builds a PDF.

   ```sh
   tools/native-print-compile prepare --only publication:<provider>/<output>
   tools/native-print-compile compile
   ```

   Repeat `--only` for each of the three outputs.
   [Printing](../docs/printing.md) covers building one edition to look at, and
   [reviewing it](../docs/printing.md#reviewing-the-print-edition-of-a-masss-guide).
6. The deployment gates in [AGENTS.md](../AGENTS.md), which also says who may
   push and where.

If one of these finds a fault in an accepted guide, repair it as an ordinary
revision under the profile. When the repair changes what the guide says, seed a
new run.

## Commands

All take the form `tools/tpt proper-study <proper-id> <command>`, and refuse a
run id that belongs to another document.

| Command | What it does |
| --- | --- |
| `seed [flags]` | starts a run, or prints the start of an identical one |
| `advance <run-id> --run-gate` | runs the program stage the run is at |
| `advance <run-id> --result <path>` | submits a worker's result |
| `… --through-gates` | goes on through the program stages that follow |
| `… --usage '<json>'` | records the worker's cost |
| `status <run-id>` | the current stage, the packet awaiting a result, counts, escalations and standing findings |
| `usage <run-id> [--json]` | cost by stage |
| `replay <run-id>` | recompiles the current packet and compares it with the record; writes nothing |
| `intervene <run-id> --text <text>` | records something you told a worker |
| `debt <run-id>` | lists interventions not yet built into the workflow |

Without an identity: `tools/tpt proper-study list`, `tools/tpt proper-study
--help`, `tools/tpt workflow list` and `tools/tpt workflow show proper-study`.

`replay` on a finished run checks only that the last packet is intact, and
reports `"deterministic": null`.

### Result forms

The worker's packet states the form of its result, and the driver need not know
it. To look one up:

- authors: [`result-author.md`](fragments/proper-study/result-author.md);
- reviewers: [`result-review.md`](fragments/proper-study/result-review.md);
- what the engine enforces for each stage: the schema the stage names in
  [`proper-study.json`](pipelines/proper-study.json), under
  [`schema/`](schema/).

### What a run keeps

Everything is under `build/tpt-runs/<run-id>/`. The parts a driver opens are
`packets/`, `results/`, `gate-logs/`, `artifacts/` (the workers' own files) and
`web/` (the converted pages the reviewers read).

What the reviews left standing against the guide is also written to
`evaluations/blocking-findings-v1.toml` in the leaf, which is tracked. No later
run reads it for itself. Look at it before you seed a revision.

## Runs from an earlier version

A run is bound to the exact workflow source it was seeded with. To finish a run
started under version 26 or earlier, stay on the branch and definition it was
seeded with until it ends, and follow the manual on that branch. Do not merge
version 27 into it. The engine refuses to advance a run against any other
definition, and nothing converts one. To use version 27 instead, seed a new run.
The old one supplies evidence and no verdicts.

A guide published under an earlier version keeps a web receipt that expires
with every commit. If a check refuses it for that, its message gives the
command that renews it, `renew-web-receipt`. The command succeeds only when the
reviewed page is unchanged.

The `proper` workflow is at version 29. The `proper-finish` workflow is at
version 7. Both are retired and accept no new run; see
[the history](OPERATOR-HISTORY.md#the-retired-workflows-proper-and-proper-finish).
