# Every cycle the Claude U.S. Spanish First Sunday of Advent, Year B production entered

Run `a376c3d1b764965d`, `proper-study` v22, provider `claude`. The identity is
`liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-b`.
The date is 2026-11-29, language `es-US`, and the audience is "asamblea
parroquial hispana de adultos en los Estados Unidos". The run was seeded at
`5418aa4255` on 2026-12-13T02:27Z and accepted at 2026-12-14T01:36Z.

Terminal disposition **ACCEPTED**, with no escalations: 66 packets, 66
accepted results and 29 recorded interventions. The engine's own record is
archived in the leaf under
`evaluations/proper-study-results/a376c3d1b764965d/` by
`tools/proper-study-run-archive`. This file is the driver's account of why the
run went round, which the run directory does not state.

Sunday, 29 November 2026 is the First Sunday of Advent («I Domingo de
Adviento», the title the bishops' conference's *Títulos litúrgicos* gives),
and it opens Lectionary Year B. The *Leccionario* no. 2 readings are:
- Is 63, 16b-17. 19b; 64, 2b-7;
- Sal 79;
- 1 Cor 1, 3-9;
- the acclamation, Sal 84, 8;
- Mc 13, 33-37.

The edition is written natively in Spanish with the English counterpart's
section architecture. Scripture is quoted in Torres Amat (1884) as the study
text, and the approved U.S. Spanish *Misal* and *Leccionario* are treated by
description and locus only.

The run is an independent Claude production. Every brief closed:
- every other provider's leaf of this identity, in either language;
- every production record of the identity;
- the evaluation, production and web records of the Claude English
  counterpart, and its prose;
- the 1962 Advent Sunday leaves and records;
- the parallel Spanish pc-s02 run.

The English counterpart's research and registry records were open only as
leads to re-verify. Disclosures of incidental exposure are listed under host
interventions below; no worker used what it saw.

## Commits

| Commit | What |
| --- | --- |
| `0a640bc81d` | Source registrations, the es-US edition-registry rows for `PC-S01-B`, the shared *Misal* formulary owner, the Claude publication, classification and source-family inventories, and the Makefile print edge. Committed after artifact-gates 1. |
| `982d84adad` | The leaf: the reviewed source checkpoint. All three editions carry the stamp `2026-12-13T17:54:19Z`. |
| `2f892bc0ff` | Generate-web 0's receipt and the engine's evaluation record, after web-review 0 passed. |
| `37bb68e029` | The installation. |
| this commit | The run archive, this record, the Claude publication inventory refreshed over the archive, and the deliverable and register updates. |

The coordinator cherry-picked seven tool commits onto the run branch while
the run was live, and an eighth (`b377d42244`, the archive tool) after it
was accepted. Each one is named where it entered:
- `513aab6c69`: Spanish quotation and four-senses checks;
- `e5f00026fd`: `spanish-verb-forms` reads own-rendering witness bodies;
- `2f0d24fedd`: the homily's running head in Spanish;
- `63b3e33380`: the site-wide language switch and the Spanish chrome pages;
- `17c0a0e3eb`: Spanish notices in `tools/web-edition`;
- `4d7579c98a`: an inventory refresh admits a later locale's first shared
  root;
- `60f54c3792`: `public-alpha` reads a language catalog's links from two
  levels down;
- `b377d42244`: the run archive keeps an elided repository path.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 3 each | 0 |
| research-review | 3 | 2 |
| author-study | 7 | 0 |
| study-preflight | 7 | 1 |
| study-review | 6 | 3 |
| derive-synthesis, synthesis-preflight | 4 each | 0 |
| synthesis-review | 4 | 2 |
| derive-homily, homily-preflight | 4 each | 0 |
| homily-review | 4 | 2 |
| build-artifacts | 2 | 0 |
| artifact-gates | 2 | 1 |
| every other stage | one | 0 |

Eleven cycles in all, which are the run's non-PASS transitions:
- **Real defects:** nine came from cold reviews, and the 18 cold reviews
  raised 17 blocking findings, all repaired.
- **The Spanish sense labels:** one study-preflight failure enforced the
  labels a coordinator fix had just made the check require.
- **Stale seals:** one artifact-gates failure was the staleness caused by a
  shared template commit, cycle 10.

No stage reached its iteration bound. Study review came closest, with 3 of its
4 allowed failures before study-review 3 passed. The web review passed on its
first try.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** the research records said Jerome and Aquinas join the Ps 79, 4 refrain to Is 63, 17; neither does. **RES-002:** an invented disagreement between Augustine and Bede on Mc 13, 37; their readings are complementary. **RES-003:** Cyril of Alexandria on Is 63, 16-64, 8 and Athanasius on Pss 79, 84 and 24 were held in verified Greek passages but unrecorded. Research 1 and source-registration 1 repaired them and cleared RES-004 to RES-006. |
| 2 | research-review 1 | research | **RES-007:** the chronology record and annotations fingerprinted an earlier `propers/verified.md`. Only the hash changed; the table did not. **RES-008:** five verified Jerome PL 24 passages the research quoted were unbound. Research 2 regenerated the chronology and added bindings 77-81. Source-registration 2 confirmed the five disposition rows, and research-review 2 passed. |
| 3 | study-preflight 0 | study | **GATE-COMPONENT-CONTRACT.** The four-senses labels must read Literal, Alegórico, Moral, Anagógico. Author-study 0 had printed the English labels because the component check then demanded them. The coordinator's fix `513aab6c69` made the check language-aware, and author-study 1 relabelled the three interpretations. |
| 4 | study-review 0 | study | Five blocking findings. **STU-001:** appointed elements were missing from all three interpretations. **STU-002:** interpretation 3's allegorical row was literal and omitted the verified Christological reading. **STU-003:** the opening credited each thesis to a list of Fathers together, where the verified loci divide them. **STU-004:** the register disclaimed compilers' intent, labelled evidence, narrated searches and referred to itself. **STU-005:** false or contradictory statements about the appointed text: four pieces of Isaiah where there are three, and verse counts that mixed the *Leccionario* and Torres Amat numberings. Author-study 2 repaired them. |
| 5 | study-review 1 | study | **STU-014:** Jerome on Is 64, 8 was reported backwards (the research record had it right). **STU-015:** the STU-001 repair manufactured roles for Mass texts in interpretation 2. Author-study 3 made contained repairs. |
| 6 | study-review 2 | study | **STU-020:** the study said the Clementine Mc 13, 35 reads *vespere*; it reads *sero*, and the production record claimed the check had been made. Author-study 4 rewrote the Passion paragraph against the registered Clementine Mark and corrected the record; study-review 3 passed. |
| 7 | synthesis-review 0 | concise study | **SYN-001:** the commentary followed the expansive study's lane order instead of comparing the interpretations at the texts they share, and copied about 40 per cent of its prose. Derive-synthesis 1 recomposed it by shared text. |
| 8 | synthesis-review 1 | study | **SYN-007:** Sal 79 (80), 19's «invocar su nombre» is the Latin, Hebrew and Torres Amat wording, not what the sung Spanish psalm says, and the expansive study (`30-velar-a-la-puerta.tex`) had the same sentence. Author-study 5 repaired it. It also swept the study against the bishops' conference's Spanish readings page and corrected seven more proclaimed-against-Latin descriptions. Study-review 4 passed, derive-synthesis 2 aligned the concise study, and synthesis-review 2 passed. |
| 9 | homily-review 0 | homily | **HOM-001:** the homily called the first reading the end of Isaiah's long supplication, which runs to 64, 11, and placed the lament for the sanctuary (63, 18) before a passage that contains it; the *Leccionario* omits that verse. Derive-homily 1 repaired the opening and handled HOM-002 to HOM-008; homily-review 1 passed. |
| 10 | artifact-gates 0 | study, then synthesis and homily | **STALE-STUDY-REVIEW** and **STALE-SYNTHESIS-REVIEW.** The coordinator's `2f0d24fedd` changed `src/common/propers-format.tex` and `propers-language-es-us.tex`, which are in the study and synthesis seals; no leaf byte had changed. The engine re-entered the dependent chain: author-study 6 and derive-synthesis 3 made no change, and study-review 5 and synthesis-review 3 passed, both scoped to the changed files. Derive-homily 2 cleared the homily advisories with contained edits. The coordinator recorded that he would land no further shared change during the run. |
| 11 | homily-review 2 | homily | **HOM-010:** the homily note said the final text had been reread whole, «por escrito», which the production record did not support. Derive-homily 3 performed and recorded a silent rereading of the whole text, and made the note claim only that; it cleared HOM-011 to HOM-013. Homily-review 3 passed. |

## Host interventions and events

Most of the 29 interventions are per-stage host notes. Each records the base
state and commits under work, the accepted earlier results given as read-only
context, and defect classes, never content conclusions.

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | **The dispatch envelope.** Every agent stage ran as a fresh Claude Code harness subagent (`claude-opus-5-5`, general-purpose) with no inherited conversation, at its packet's declared effort: `high` for research, registration, author, derive, build, web and install stages, and `xhigh` for the 18 cold reviews. Each worker received its packet by exact path and SHA-256, a result path, a worker-owned scratch directory outside the checkout, the pinned environment, the host memory rule, the reservation of git, `advance` and `intervene` to the driver, no tool, pipeline or shared-calendar edits, and the independence terms. |
| 0001-0006 | research 0-2, source-registration 0-2 | Host notes: base state, sealed products, toolchain, accepted results as read-only context; research 2's note named chronology currentness. |
| 0007-0011, 0014 | author-study 0-5 | Defect classes from the reviews: sweep patterns, overcorrection, witness checks and containment. Author-study 1's note named only the label rule after the coordinator's fix. **Omission:** the notes for author-study 1-5 lacked the reminder to extend the stage's own contribution line. Build-artifacts 0 found the resulting record gap; see 0019. |
| 0012-0013, 0015 | derive-synthesis 0-2 | The accepted reviews and the corrections a compression could undo. Iteration 2's note re-derived the concise study from the study as changed in author-study 5. |
| 0016-0017 | derive-homily 0-1 | The accepted reviews, the settled corrections, earlier homily defect classes, and the restriction of the approved Spanish Mass texts. |
| 0018 | build-artifacts 0 | Provenance must cover every authoring iteration; the checkpoint commit follows the artifact gates. |
| 0019 | build-artifacts | **A record-only repair worker, outside the engine's stages.** Build-artifacts 0 passed but reported three gaps: the author-study and derive-homily contribution lines named only iteration 0, and the production record lacked derive-homily 1 and kept the older word count. The repair extended both lines, added the section, and verified all four review seals byte-identical before and after. Its result is in the driver's record, not the engine's. |
| 0020-0022 | author-study 6, derive-synthesis 3, derive-homily 2 | The re-entry after cycle 10: the stale seals came from a shared template commit, and the leaf bytes were unchanged. |
| 0023 | derive-homily 3 | A note claims only checks actually performed and recorded. |
| 0024 | build-artifacts 1 | Provenance covers derive-homily 2 and 3; build-artifacts 0 given as read-only context. |
| 0025 | generate-web 0 | The checkpoint commits and the coordinator's two web-tooling cherry-picks, with the four seals confirmed unchanged. |
| 0026 | install-publication 0 | The installer was cleared to run `browser-products record` and `check` and to write this publication's records by their owning tools. It was told to stop on any tool defect rather than work around it. |
| 0027 | install-publication 0 | **First re-dispatch.** The first install worker stopped on a tool defect, not on the leaf. `source-inventory refresh` refused the es-US propers owner (`owners[5] does not match explicit ownership rules`), and its BLOCKED result was held unsubmitted and archived in the driver's record. The fix was `4d7579c98a`. |
| 0028 | install-publication 0 | **Second re-dispatch.** The second worker stopped on another tool defect. `public-alpha check` found no catalog link for the three outputs, because its pattern allowed one `../` and the Spanish catalog links `../../web/claude/…`. The fix was `60f54c3792`. The coordinator authorized a full `refresh-release-bindings ADOPT=1` for the 55 site sources his cherry-picks had changed. The third worker completed the installation, and every accepted review seal matched the tree before the result was submitted. |

The constant host note given to every review was not recorded as an
intervention, following the English precedent. It covered:
- the base state;
- the sealed products and the read-only working projections;
- the toolchain;
- the closure of the driver's record.

Host events:
- **Resolve-context 0.** The harness forced a hand-back while the driver waited
  on this worker, and the coordinator resumed the run. A safety-classifier flag
  on the worker gave no reason; the driver reviewed its diffs and downloads
  and found nothing improper. The worker left a shell wait loop matching its own
  pattern; the driver confirmed it was that worker's and stopped it.
- **Bytecode caches.** They appeared under `scripts/` during research 0,
  source-registration 2 and derive-synthesis 3 despite
  `PYTHONDONTWRITEBYTECODE`, probably from a subprocess. The driver removed them
  after every stage and before each advance.
- **Source registration 0-2.** Before `4d7579c98a`, the source-inventory
  refresh refused the es-US owner. Each source-registration worker applied the
  same data-only workaround to `claude-publications-v1.toml`: owner roots in
  rule form and a resealed snapshot. Each reported it.
- **Publication-gates 0.** The first attempt passed all five gate commands but
  refused final acceptance. The research seal took more than its 600-second
  limit while the host's load average stood at 46 on 12 cores, under the other
  Spanish run's cold product builds. The run state did not change. The driver
  waited for the load to fall and re-ran the gate, which passed.
- **Disclosed incidental exposure, none of it used:**
  - research 1 read one line of the driver log;
  - research 2, homily-review 0 and homily-review 1 grep-printed single lines
    of the leaf's production record or findings record;
  - homily-review 0 also printed two Latin-only lines from the English
    counterpart's sections;
  - synthesis-review 0 read subsection headings of the open English pc-s03
    and pc-s55 concise studies;
  - build-artifacts 0 read the derive-homily 1 packet header;
  - web-review 0 read the inspection lines of the English pc-s02 to pc-s04
    `web-edition.toml` files.
- **Refused fetches.** The permission layer refused some fetches and reads:
  `augustinus.it` retries, and one derive-homily 1 read of the sealed study.
  Workers disclosed each and did not retry.
- **Finding-id reuse.** Homily-review 1 reused HOM-001 to HOM-005 for new
  advisories. Synthesis-review 3 numbered from SYN-301 because the harness
  refused its read of the findings record.
- **The driver's own read.** The driver read the English counterpart's
  `generation-metadata.tex`, which is closed to workers, for the format of
  iteration labels only.

## Sources the run settled

- **Latin and the originals.** The *Missale Romanum* and the *Ordo lectionum
  Missae* govern. The run used the Clementine and Nova Vulgata, the Westminster
  Leningrad Codex for Isaiah and the Psalms, and the Fathers in Migne and the
  verified Greek passages.
- **Spanish.** Torres Amat (1884) is the Scripture study text. The approved
  U.S. Spanish *Misal* and *Leccionario* are described by locus only. The
  bishops' conference's Spanish readings page for 29 November 2026 is
  registered and was consulted, not reproduced. Own renderings of the Fathers
  are recorded in `research/renderings.toml`.
- **Registered by the run (`0a640bc81d`):**
  - Augustine's *Enarrationes in Psalmos*, in Migne's Latin and the BAC
    Spanish;
  - his Letter 199 in the BAC Spanish, with augustinus.it's Spanish welcome
    and copyright pages;
  - the Vatican's Spanish *Catecismo* and the USCCB's Spanish U.S. *IGMR*;
  - Cyril of Jerusalem in the ACI Prensa Spanish and the PG 33 Greek;
  - the OSHB Isaiah and Psalms;
  - Bellarmine's 1611 Brescia commentary on the Psalms;
  - the USCCB Spanish readings page;
  - the Advent titles of the 2027 *Títulos litúrgicos*.

## Findings that did not gate

Standing advisories are recorded in the leaf's
`evaluations/blocking-findings-v1.toml` and the review results:
- research: RES-010;
- study: STU-032, STU-034 and STU-035;
- concise: SYN-301 to SYN-304;
- homily: HOM-014;
- web: WEB-001.

Worth a first revision, in this order:
- **Jerome's petition on Is 64, 7 (Vulgate).** Both studies say Jerome puts it
  «en boca del pueblo»: `sections/40-barro-y-alfarero.tex` L103 and
  `sections/concise/10-comentario.tex` L181. He speaks in his own «nos», as the
  block quotation above each sentence prints. The homily was corrected
  (HOM-013). Derive-homily 3 and build-artifacts 1 reported it; neither could
  edit the sealed studies.
- **WEB-001.** Eight study sentences call the U.S. Spanish books «esta
  edición» without naming the *Leccionario* or the *Misal*.
- **STU-034.** The Prayer after Communion is described as a petition to be
  taught, in four places, against the Latin *instituis*. STU-035 and SYN-303:
  «la última parte» / «el final» of Isaiah's prayer, in the opening and in
  `04-temas`.
- **HOM-014.** The homily note's list of uncited texts omits the prayer over
  the offerings and the acclamation verse.
- **The Prayer after Communion.** Homily-review 3 could not obtain the U.S.
  Spanish *Misal* wording to confirm that the homily's description stays clear
  of it.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The study's print edition fails `native-print-compile`: `Font shape 'T1/lmr/m/scit' undefined`. The shared `spanishwitness` environment sets its label in `\textsc` (`src/common/propers-format.tex:84`). Three labels in `sections/05-textos.tex` (L55, L60, L66) name the *Leccionario* in italics, which is ordinary typesetting, and Latin Modern has no italic small caps. LaTeX already substitutes slanted small caps; the compile fails closed on the warning. | print compile after acceptance | The shared font setup. The coordinator is making it fall back to upright small caps without a warning, to be cherry-picked after this commit. The leaf is not edited. |
| The Scriptural Date and Location table prints English heads, cells and the psalm-numbering note inside the Spanish page. It also prints Isaiah in Vulgate numbering without a key and gives 1 Cor 1, 3-9 no place. | generate-web 0; synthesis-review 0-3; web-review 0; `guidance/liturgy/postconciliar-propers.md` | A recorded limitation of the shared chronology corpus, which has no Spanish labels yet. |
| The shared `Is.yaml` fragment-loci edge splits Jerome's passage at Vulgate 64, 5. | research-review 2; source-registration 2 | Shared source library. |
| The homily criteria do not say whether a spoken homily may quote a short *Leccionario* phrase. | homily-review 1 | Workflow guidance. |
| `propers/verified.md` (context-owned) still calls the readings page unregistered. | source-registration 0 | Context record, sealed after research review. |

## After acceptance

The first archive dry run was refused. Resolve-context 0's result notes give
two repository paths shortened with an ellipsis (`…/pc-s01-…/main.tex`), and
the archive tool read them as absolute paths. The coordinator's fix
`b377d42244` treats an ellipsis before a slash as a shortened repository path.
An ellipsis followed by a system root still refuses.

The archive was then written with two options:
- `--redact-worker-scratch`, because research 0-2 named the driver's worker
  scratch directory;
- `--relativize-artifact-paths`.

A dry run to scratch came first, and the leaf copy is identical to it. It
needed no other option. The Claude publication inventory was refreshed to
cover the archive.

Native print compile used the
`wasmtex-2026-47ff73bab1a2e548` runtime at source revision `37bb68e029`. It
prepared three pdfTeX editions and compiled them one at a time:

| Edition | Result |
| --- | --- |
| concise study | pass, 13 pages |
| homily | pass, 4 pages |
| study | **fail**, the font-shape problem above |

Integration with `feature/spanish` and `main`, and publication, are outside
this run's authority.

## Addendum: the study's print compile after the small-caps rule

The study's first compile failed on `Font shape 'T1/lmr/m/scit' undefined`:
- The shared `spanishwitness` label is set in `\textsc`.
- Three labels in `sections/05-textos.tex` name the *Leccionario* in italics.
- Latin Modern has no italic small caps.

The coordinator's `08d3c5e8ba` (from `6bf8d15f9f`) changes only
`src/common/preamble.tex`. It adds a shape-change rule that sets
small caps with italic as slanted small caps (`scsl`), which is what LaTeX
had been substituting. The printed result is therefore unchanged, and there
is no warning. The leaf was not edited.

The preamble is outside the editions' revision closure. All three editions
still carry the stamp `2026-12-13T17:54:19Z` (`982d84adad`), with
`uncommitted: false`, before and after the change.

The study was then re-run on its own: `native-print-compile prepare --only`,
then `compile --jobs 1`, with the same private TeX configuration, runtime
`wasmtex-2026-47ff73bab1a2e548` and source revision `08d3c5e8ba`. It
**passed** in two passes:
- 30 pages;
- PDF SHA-256 `3825d098da0ae417ccf54ffd1de5da23aebe48a087d327f8c55933d5a7e44628`
  (536,151 bytes);
- no problems and no font warnings in the log.

With the concise study (13 pages) and the homily (4 pages), all three
print editions now compile. The open item for the study's print edition
above is closed by this change.
