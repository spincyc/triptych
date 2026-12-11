# Every cycle the Claude postconciliar Immaculate Conception revision entered

Run `b9ee489b4bb28f17`, `proper-study` v21, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/general-calendar/pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc`,
date 2026-12-08, audience "adult parish assembly", research handoff
`workflows/reviews/claude-pc-g03-revision-2026-12-10/HANDOFF.md`. Seeded at
commit `e34803e6b4` on 2026-12-10T20:49Z and accepted at 2026-12-11T05:34Z.
Terminal disposition **ACCEPTED**, with no escalations: 30 packets, 30
accepted results, 4 interventions. The engine's own record is archived in
the leaf under `evaluations/proper-study-results/b9ee489b4bb28f17/` by
`tools/proper-study-run-archive`. Its receipt records two changes, both the
removal of the current checkout's prefix from result notes and artifact
paths. The archive first refused research 0's
note that the Holy See's English page sits "at the same path under /en/",
reading the URL's language segment as a filesystem path. The tool now reads
a bare two-letter segment between slashes as prose, with tests and an entry
in `workflows/OPERATOR.md`. That exemption was added after the run was
accepted, and the native run is unchanged. This file is the driver's
account of why the run went round, which the run directory does not state.

The run revises the leaf that run `0b5aaace6f7454a3` produced and
published (its account is
`workflows/reviews/claude-pc-g03-production-2026-12-09/CYCLES.md`). It
exists to repair the 15 advisories that run left standing, which the
handoff lists verbatim: RES-021 to RES-023, STU-037 to STU-042, SYN-006,
SYN-009 to SYN-012 and HOM-008. The handoff also records the shared changes
made between the runs: the postconciliar calendar's psalm division
(3cd-4), the `author-standing-v1.toml` rows for Pius IX, John Duns Scotus
and Anselm of Canterbury, the chronology reader's orientation-v4 book
spellings and quotation marks, and the sidebar disclosure-caret fix.

Its workers had the production run's closures: every provider's 1962
leaves for the feast, every GPT and Gemini postconciliar propers leaf,
every provider's article, monograph or study on the Immaculate Conception,
and the Claude Rue du Bac study. This leaf's own published files and the
first run's archive were open, since the run revises them. One worker
disclosed incidental exposure, listed under host interventions below; it
used nothing from it.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research-review | 2 | 0 |
| study-review | 2 | 1 |
| synthesis-review | 1 | 0 |
| homily-review | 1 | 0 |
| web-review | 1 | 0 |
| study-preflight | 3 | 1 |
| every other program gate | one per round | 0 |

Two cycles in all, which are the run's non-PASS transitions. The seven cold
reviews raised one blocking finding, and it concerned the driver's own
correction (cycle 2). No stage approached its iteration budget.

All 15 handed-off advisories were confirmed repaired. Study review 0 found
STU-037 to STU-042 and RES-021 to RES-023 in place. Synthesis review 0
confirmed SYN-006 and SYN-009 to SYN-012, and homily review 0 confirmed
HOM-008.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | study-preflight 0 | research, corrected by the driver | The `restricted-not-reproduced` check refused binding 95, the Holy See's English of John Paul II's *Scripturarum thesaurus*. Research 0 had newly bound it as `translation-control`, but its artifact is registered restricted. The gate routes only to author-study, which may not edit research. As in run `0b5aaace6f7454a3`'s intervention 0011, the driver changed that one role to `bibliographic`, the role the run gives its Latin (binding 94); the study reproduces none of the English. The driver also re-pinned the disposition row's digest, extended its reason, and recorded intervention 0001. The note told the next reviewer with a research repair route that the accepted research review was now stale for that binding. Author-study 1 passed the preflight. |
| 2 | study-review 0 | research, then study | STU-043, the run's one blocking finding: the binding 95 change had not been seen by an independent research review, and the research records did not describe it. Research iteration 1 recorded the correction in `scope.md`. It also took the research side of advisory STU-046, adding John 5:22 to the Douay-Rheims John binding, and updated four other binding contexts with their disposition rows. Source registration 1 checked the re-entry, and research review 1 passed. Author-study 2 repaired advisories STU-044, STU-045 and STU-047 in the study prose. Study review 1 passed. |

Neither cycle was a defect in the revised prose. Cycle 1 repeats the
production run's cycle 3: a gate that routes only to author-study cannot
repair a research binding. The precedent correction worked again, and the
following review checked it independently, as it should.

## Findings that did not gate

The leaf's `evaluations/blocking-findings-v1.toml` records five standing
advisories and seven observations, all from this run. The driver adds no
findings of its own.

- **RES-024 (research-review).** The psalm-division bullet in
  `research/context.md` still says that the leaf audit
  (`propers/verified.md`) copies 3bc-4. The audit was brought up to 3cd-4
  before the run. No stage after research review may write research
  records.
- **STU-048 and STU-049 (study-review 1).** STU-048: the opening paragraph
  credits seven writers as a group with three kinds of statement. STU-049:
  one sentence says the communion antiphon gives the reason for "the city's"
  glory, where the antiphon puts Mary in place of the psalm's city.
- **SYN-013 and SYN-014 (synthesis-review 0).** SYN-013: the overview's
  allegorical row credits Jerome with making the bride the Church. SYN-014:
  the commentary's last sentence restates the themes.
- **Shared generator data (web-review observation).** The book-abbreviation
  mix and the "David, King," quotation glyph noted at the production run are
  resolved. The generated date table still mixes era placements
  ("c. 1055-1015 B.C." beside "B.C. 740-701"), and prints the Responsorial
  Psalm label "Ps. 98:1" twice. Its Communion Antiphon label is
  Vulgate-first where the study is Hebrew-first. The evidence notes spell
  "Douay-Rheims" with a hyphen. These come from the shared generator and
  corpus, outside the leaf.

The Genesis first reading still has only an attestation date in the table.
That is the shared chronology's design for a book with no datable
composition in the corpus, not a leaf defect.

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| — | every agent stage | The dispatch envelope. Every agent stage runs as a fresh Claude Code harness subagent with no inherited conversation, at its packet's declared effort. Each worker gets its packet by exact path and SHA-256, a result path, a worker-owned scratch directory outside the repository, and the pinned environment. Git, seed, `advance` and `intervene`, and browser-product build, record and prune stay with the driver. Results name no absolute path. The independence closures listed above apply. |
| 0000 | source-registration 0 | Host note: research 0 fetched the Latin and English page states of *Scripturarum thesaurus* for registration; they are in research 0's scratch area, which this worker may read, or it may fetch the pages again. |
| 0001 | author-study 1 | The binding 95 role correction described in cycle 1. |
| 0002 | generate-web 0 | The first generate-web worker found no commit checkpoint: the three editions reported uncommitted. It returned BLOCKED without preparing review bytes, as the stage requires, and that result was not advanced. The driver committed the reviewed research, study, concise study, homily and evidence as `6cc6efc4bd`. That commit included the two *Scripturarum thesaurus* artifact records research review had sealed. The same packet went to a fresh worker. |
| 0003 | install-publication 0 | The installer was cleared to run `tools/browser-products record` and `check`. It was to scope the release-binding refresh with `--only` to this run's paths, and to use `--adopt-new-site-sources` only for a newly cited source reported unrecorded. It filled the native TeX runtime from the runtime's declared public route into the checkout's ignored `.scratch/native-tex-runtime`, with the tool's hash check. The `--only` list had one path beyond the leaf, the *Scripturarum thesaurus* work and the browser products: the newly cited Jerome passage on Malachi behind the RES-022 repair, which status reported unrecorded. Afterwards status reported nothing stale. `make check-release-bindings` was not run inside the stage, because it triggers `browser-products build`, which is the driver's. |
| — | source-registration 0 | The worker disclosed that one grep for `role = "bibliographic"` over Claude's `source-bindings.toml` files printed binding lines from several leaves. Among them was a Claude 1962 propers leaf (the Thirteenth Sunday after Pentecost). It printed no Immaculate Conception leaf or study, and the worker used nothing from it. Its later searches excluded the closed trees. |

**Model provenance.** Every agent stage ran as `claude-opus-5-5`, the
driver's model, at its declared effort: `xhigh` for the seven reviews,
`high` for every other agent stage. The leaf's `generation-metadata.tex`
records the authoring contributions. Every web, probe, install and gate
command ran under the pinned environment (Python Markdown 3.10.3 first on
`PATH`, pinned pandoc).
