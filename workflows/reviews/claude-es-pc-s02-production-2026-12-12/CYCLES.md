# Every cycle the Claude es-US postconciliar Second Sunday of Advent production entered

Provider `claude`, identity
`liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s02-second-sunday-of-advent-year-b`,
date 2026-12-06 (*Leccionario* no. 5), audience «asamblea parroquial hispana de
adultos en los Estados Unidos», research handoff
`workflows/handoffs/spanish-advent-2026-12-12/pc-s02.md`. Three `proper-study`
v22 runs were seeded over this leaf, all with workflow digest
`26fd63bbfbd4cb9d8f7edf329c000acd8b22a3e6ba13dcfaada20fc5b7349a74`:

| Run | Seeded at | Window (UTC) | Packets / results / interventions | Terminal |
| --- | --- | --- | --- | --- |
| `d021b7e0f3afa090` | `5418aa4255` | 2026-12-13 02:27 to 12:32 | 29 / 29 / 22 | **BLOCKED** at study-review 4 (review did not terminate) |
| `74a8ad11a2301f55` | `346c136b53` | 2026-12-13 12:33 to 12:35 | 2 / 1 / 2 | abandoned after scope-gate 0; no worker dispatched |
| `afcf740e1cc0fab3` | `00bcf8e753` | 2026-12-13 12:35 to 2026-12-14 01:32 | 35 / 35 / 27 | **ACCEPTED**, no escalations, no standing findings |

Every agent stage ran as a fresh Claude Code subagent (`claude-opus-5-5`,
general-purpose) with no inherited conversation, at the packet's declared
effort: authors at high, cold reviews at xhigh. Reviewers received no authoring
history, author results or desired verdict.

The accepted run's engine record is archived in the leaf under
`evaluations/proper-study-results/afcf740e1cc0fab3/` by
`tools/proper-study-run-archive`: 35 results, 35 packets and 27 interventions,
with receipt schema 9. The archive applies these policies:
- `--relativize-artifact-paths`;
- `--redact-worker-scratch`, for the driver's record area outside the
  checkout, applied to interventions as well (`--redact-interventions`);
- `--redact-repository-ancestors`;
- `--redact-elided-home-paths`.

The last policy is needed because the install-publication result's command
list ran the coordinator's seal check by the absolute path the coordinator
supplied, which the worker recorded as `/home/…/…`. That path was the
coordinator's to give, and the coordinator says so. The first archive attempt
refused it, together with four false positives: an elided repository path,
brace-grouped relative paths and an IIIF image-request suffix. The
coordinator's archive fixes `415f8a47d1` and `c21bda7106` admit those forms,
and an `--output` dry run reproduced the leaf archive byte for byte.

## Commits

| Commit | What it is |
| --- | --- |
| `513aab6c69` | Cherry-pick of `c13b33240b` during the first run: the quotation checks read Spanish leaves and the four-senses labels follow the language. |
| `346c136b53` | Checkpoint of the leaf as the first run left it (the standing-findings record included). |
| `00bcf8e753` | Cherry-pick of `5c1e5f0d34`: `spanish-verb-forms` reads own-rendering `spanishwitness` bodies. Seed of the accepted run. |
| `92a5ef5463` | Cherry-pick of `17d01a8a96`: the Spanish homily's running head prints «Homilía». |
| `4f015c69d3` | Reviewed source and evidence checkpoint at artifact-gates: research, source registrations, expansive study, concise study, homily. |
| `b1bff546f6`, `3a2333f8a2`, `e61dcf2071`, `7722884e96` | Coordinator cherry-picks of `e35071eba7`, `a2db595970`, `206cb16f5e`, `c1573b796d`: the site language switch and Spanish chrome pages, Spanish web-edition notices, the inventory refresh's es-US owner row, and `public-alpha` reading `es/library/` edition links. |
| `6c9333fcab` | Publication installation: inspection record, release records, catalog cell, inventories, browser products, release bindings. |
| `415f8a47d1`, `c21bda7106` | Coordinator cherry-picks of `3d51c7e280` and `2a5300fdf4`: the run archive keeps elided and brace-grouped repository paths and IIIF suffixes, and gains `--redact-elided-home-paths`. |

The commit that adds this record also adds the run archive and the deliverable
updates.

## Where the rounds went

The first run passed its research at the third review and then spent five
study reviews without terminating. Each round confirmed the previous blocking
finding repaired and raised one new one (STU-001 to 006, then STU-014, STU-018,
STU-023, STU-027). The fifth round made four consecutive novel-only failures
and the engine stopped the run with its repeat budget at 1/4 and its absolute
ceiling at 5/10. The coordinator had the result submitted unaltered,
the leaf checkpointed and a fresh run seeded over it, with the prior results
carried forward as evidence to verify.

The accepted run spent three research reviews on one finding. RES-010 was
raised at round 0 (Jerome's *Tractatus in Marci* I quoted selectively, and a
disagreement with Gregory denied). Research repaired part of it. The finding
stood at round 1 because the research still had not read the whole homily.
Research then read it whole (Morin pp. 319-328), registration added the
missing page images, and round 2 passed. Study review took two rounds,
synthesis review two, and the homily and web reviews one each. Every gate
passed at its first run.

## The cycles, in order

### Run `d021b7e0f3afa090` (BLOCKED)

| Stage | Disposition | Blocking | Advisory |
| --- | --- | --- | --- |
| scope-gate 0, resolve-context 0, research 0, source-registration 0, research-preflight 0 | PASS | | |
| research-review 0 | CHANGES_REQUIRED | RES-001 (sealed chronology no longer matched the sealed `verified.md`), RES-002 (Rupert cited for elements this Mass lacks) | RES-003 to RES-006 |
| research 1, source-registration 1, research-preflight 1 | PASS | | |
| research-review 1 | CHANGES_REQUIRED | RES-007 (Torres Amat italic-addition inventory wrong or incomplete in seven renderings) | |
| research 2, source-registration 2, research-preflight 2 | PASS | | |
| research-review 2 | PASS | | RES-008 (Is 40, 10 transcription omits «que»), RES-009 |
| author-study 0, study-preflight 0 | PASS | | |
| study-review 0 | CHANGES_REQUIRED | STU-001 (process narration), STU-002 (roll-call endings), STU-003 (Jerome on the «double» of Is 40, 2 misreported), STU-004 («lectura» for an interpretation), STU-005 (texts made to confirm each other), STU-006 (USCCB readings link missing) | STU-007 to STU-013 |
| author-study 1, study-preflight 1 | PASS | | |
| study-review 1 | CHANGES_REQUIRED | STU-014 (the *Leccionario* said to translate the Nova Vulgata) | STU-015 to STU-017 |
| author-study 2, study-preflight 2 | PASS | | |
| study-review 2 | CHANGES_REQUIRED | STU-018 (second interpretation never uses the acclamation or the Preface) | STU-015, STU-017, STU-019 to STU-022 |
| author-study 3, study-preflight 3 | PASS | | |
| study-review 3 | CHANGES_REQUIRED | STU-023 (Theodoret on Bar 5, 7 misreported) | STU-021, STU-024 to STU-026 |
| author-study 4, study-preflight 4 | PASS | | |
| study-review 4 | CHANGES_REQUIRED, run BLOCKED | STU-027 (Fathers made to answer the study's own questions) | STU-028 to STU-030 |

### Run `74a8ad11a2301f55` (abandoned)

It was seeded at `346c136b53` and passed scope-gate 0. Before any worker was
dispatched, the coordinator's instruction arrived to cherry-pick the
own-rendering screen before seeding. The driver recorded the abandonment as
intervention 0001 and seeded the accepted run after the cherry-pick.

### Run `afcf740e1cc0fab3` (ACCEPTED)

| Stage | Disposition | Blocking | Advisory |
| --- | --- | --- | --- |
| scope-gate 0, resolve-context 0, research 0, source-registration 0, research-preflight 0 | PASS | | |
| research-review 0 | CHANGES_REQUIRED | RES-010 (Jerome *Tractatus* I: «Ibi paenitentia tribuitur, ibi venia: hic victoria» omitted; disagreement with Gregory denied) | RES-011, RES-012 |
| research 1, source-registration 1, research-preflight 1 | PASS | | |
| research-review 1 | CHANGES_REQUIRED | RES-010 standing (the homily not read whole; p. 325 «In baptisma Domini omnia peccata dimittuntur…» unread) | |
| research 2, source-registration 2, research-preflight 2 | PASS | | |
| research-review 2 | PASS | | RES-013 to RES-015 |
| author-study 0, study-preflight 0 | PASS | | |
| study-review 0 | CHANGES_REQUIRED | STU-031 (Jerome p. 325 reported selectively), STU-032 (Communion antiphon absent from the first interpretation), STU-033 (paragraphs ending one sentence late), STU-034 (one linking formula thirteen times) | STU-035 to STU-039 |
| author-study 1, study-preflight 1 | PASS | | |
| study-review 1 | PASS | | STU-036, STU-039 to STU-042 |
| derive-synthesis 0, synthesis-preflight 0 | PASS | | |
| synthesis-review 0 | CHANGES_REQUIRED | SYN-001 (the commentators' pre-reform Mass described in the concise study), SYN-002 (Gregory credited with «será alzado») | SYN-003 to SYN-009 |
| derive-synthesis 1, synthesis-preflight 1 | PASS | | |
| synthesis-review 1 | PASS | | SYN-003, SYN-010 |
| derive-homily 0, homily-preflight 0 | PASS | | |
| homily-review 0 | PASS | | HOM-001 to HOM-006 |
| build-artifacts 0, artifact-gates 0, generate-web 0 | PASS | | |
| web-review 0 | PASS | | WEB-001 |
| install-publication 0, publication-gates 0 | PASS, ACCEPTED | | |

The homily runs to 1,382 spoken words, about 10½ to 11½ minutes by
word count; it was not timed aloud. The canonical web conversion that web
review 0 passed has SHA-256
`6598c8d5863483bb4bedc8b8a41bd000af00fc34e97178bee3c3a3c0921552f0`.

## Host interventions and events

- **Dispatch envelope and carry-forward.** Intervention 0000 of each run
  records the envelope. In the accepted run, interventions 0002, 0005, 0008
  and 0011 carry the first run forward. Its results are evidence to verify,
  never inherited acceptance. Its standing STU-027 was named as blocking and
  STU-028 to 030 as advisory, and the author decided each on the evidence.
  The observations were named by location only.
- **Tool defects reported, fixed outside the leaf.** In the first run,
  source registration 0 met a refused inventory refresh («owners[5] does not
  match explicit ownership rules»). It was fixed on `feature/spanish` as
  `206cb16f5e`, which arrived here as `e61dcf2071`. Author-study 0 met two
  further defects:
  - `unquoted-not-quoted` looked for the English references heading;
  - the component check required English four-senses labels.

  Both were fixed as `513aab6c69`, and intervention 0012 told the resumed
  author of the rule change. Study review 2 observed that `spanish-verb-forms`
  skipped `spanishwitness` blocks, which was fixed as `00bcf8e753`. The
  coordinator's rule holds own renderings to *ustedes*, while published
  translations and verbatim Scripture keep their own forms.
- **Coordinator decisions recorded as host notes.**
  - The USCCB Spanish readings page for the date refused automated requests
    during research (HTTP 403). The readings are therefore cited by
    *Leccionario* number and Latin *Ordo* boundaries, and the Spanish psalm
    division and acclamation are recorded as unverified.
  - The leaf quotes Is 40, 10 from the Torres Amat scan («Hé aquí que
    viene»), never from the defective transcription.
  - No sentence of the Cyril catena passage that comes from Athanasius,
    *Vita Antonii* 20, is attributed to Cyril.
  - At homily review 0 the page answered HTTP 200, and the reviewer compared
    the homily with it, keeping no copy. Intervention 0022 records the
    coordinator's ruling that this was ordinary verification, and that the
    three short phrases HOM-005 quotes to locate departures from the
    proclaimed wording do not reproduce the *Leccionario*.
- **Installation.** Intervention 0026 records the coordinator's order of work:
  inventory refresh, classification and check; `browser-products record` and
  then `check`, one at a time; the scoped release-binding refresh; then a full
  `make -j1 refresh-release-bindings ADOPT=1` for the site sources the
  cherry-picks left unbound. The accepting reviews' seals were compared before
  and after the cherry-picks, at the end of installation, and again before the
  install submission and before the publication gates. They matched every
  time.
- **Host events.**
  - The driver's own `timeout` wrapper killed one advance in the first run
    (exit 124). The engine record was reconciled: there was no partial
    result, and the replay was clean. Advances were run untimed thereafter.
  - The harness forced hand-backs while workers ran, and the coordinator
    resumed the run each time.
  - The harness moved the session's working directory into another lane's
    worktree. Every command was run from this worktree by absolute path.
  - Two first-run workers briefly wrote to a harness session scratchpad and
    then moved or deleted the files. The driver's own early dispatch briefs
    were moved out of it as well. From then on every brief forbade the
    scratchpad.
  - Stray `scripts/__pycache__` directories were removed after stages and
    logged.

## Sources settled

- Jerome, *Tractatus in Marci evangelium* I (Morin, *Anecdota Maredsolana*
  III.2, 1897): a new work and edition, read whole at pp. 319-328 (leaves
  0331-0340, all registered).
- Theodoret, *Commentarius in Baruch* (Migne, PG 81): leaves 0399-0400 were
  registered. Bar 5, 7 was corrected from the page images: the mountains are
  the Babylonians and the valleys their subjects.
- Athanasius, *Vita Antonii* (Migne, PG 26): leaf 0453, col. 873B, was
  registered as the source of four sentences in the Cyril catena passage on
  Lc 3, 4-6.
- Torres Amat (1884): nine leaves were re-read and the italic additions
  inventoried for every quotation. At Is 40, 10 the scan (leaf AI158 0196)
  reads «Hé aquí que viene».
- The first run registered *De civitate Dei* in Spanish (Wikisource), a
  restricted 1989 U.S. transcription of *De benedictionibus*, and the
  *Títulos litúrgicos* Advent passage of the 2027 U.S. calendar.

## Findings that did not gate

All are advisory. They are recorded in the leaf's standing-findings record or
in the results.

- Research: RES-013 (the homily's own parallel at p. 321, ll. 6-7 is quoted
  only behind an ellipsis), RES-014 (witness χ identified as Erasmus 1549 with
  no source), RES-015 (the Comparison understates which authors the readings
  share).
- Study: STU-036 (the first interpretation's anagogical sense rests on Gregory,
  *Hom.* 7, 1), STU-039 (inline Latin renderings not keyed in
  `renderings.toml`), STU-040 (Honorius's Mass named by Sunday number),
  STU-041 (three restatements), STU-042 (three wording defects).
- Concise study: SYN-003 (its anagogical row for the first interpretation
  differs from the study's), SYN-010 (Gregory, *Hom.* 20, 4 listed but not
  cited).
- Homily: HOM-001 (the Ambrose sentence is hard to follow on one hearing),
  HOM-002 (Augustine on Ps 84, 9 understated: the daily bread is Christ),
  HOM-003 (four phrases ambiguous to a listener), HOM-004 («indulgencia»),
  HOM-005 (the wording departs from the proclaimed *Leccionario*: the psalm
  response «el Salvador»; *arrepentimiento* in Mc 1, 4 and 2 Pe 3, 9),
  HOM-006 (Latin variants in the note untranslated).
- Web: WEB-001 (the same untranslated variants in the study's scope
  appendix).
- Observations outside the leaf:
  - Shared Theodoret PG 81 transcription unit 105-3 drops lines at Bar 5, 5-9.
  - The shared Cyril passage on Lc 3, 4-6 carries four sentences of *Vita
    Antonii* 20.
  - The shared Augustine passage 84-11 reads «coepit pit».
  - The Torres Amat collation row for Is 40, 10 needs correcting.
  - The 2 Peter chronology row shows only its preferred date, a gap in the
    corpus profile.
  - The chronology page rows are still in English.
  - The handoff places Jerome's «in humilitate contempsimus» at Is 30, 18; it
    is at 30, 27.
  - The recorded IIIF addresses for Morin leaves 0333 and 0337 returned 404
    at homily review.
- Recorded by the concise study's authors and reviewers:
  `sections/10-cada-texto.tex` ll. 158-160 overstates what the Latin of
  Is 40, 5 lacks (only *salutare Dei* is missing). The study and the concise
  study also carry the same Augustine «compara» sentence as HOM-002
  (`sections/30-el-consuelo.tex` ll. 182-183,
  `sections/sintesis/10-comentario.tex` ll. 292-293).

## Worth a first revision

- The USCCB Spanish readings page now answers. A revision can verify the
  psalm division and the acclamation against it. It can also bring the
  homily's wording into line with what is proclaimed (HOM-005), quoting no
  *Leccionario* sentence.
- Translate Morin's variants *praelium* and *et* for *est* where the study and
  the homily note print them (WEB-001, HOM-006).
- Give Augustine on Ps 84, 9 his own step, that the daily bread is Christ.
  This applies to all three documents (HOM-002).
- Correct the Is 40, 5 sentence in `sections/10-cada-texto.tex`. Bring the
  study's and the concise study's four senses into one statement (STU-036,
  SYN-003).
- Key the inline Latin renderings (STU-039). Clear STU-040 to STU-042,
  SYN-010, and the homily's points of oral clarity (HOM-001, HOM-003,
  HOM-004).

## Addendum: native print compile after acceptance

`tools/native-print-compile prepare --only publication:claude/<output>` and
`compile --jobs 1` were run one output at a time for the study, the concise
study and the homily.

1. **First attempt: all three failed for a host reason.** The host TeX has no
   generated `pdftex.map`, so pdfTeX reported «cannot open font map file» and
   then «auto expansion is only possible with scalable fonts». A control
   publication from another provider failed the same way, so this was a gap
   in the host, not in the leaf.
2. **Second attempt.** It ran after commit `c72ed054ea` (cherry-pick of
   `6bf8d15f9f`, which sets an italic title inside small caps as slanted small
   caps by rule in `src/common/preamble.tex`). It used a private
   `TEXMFVAR`/`TEXMFCONFIG` tree that has the generated map; the system TeX
   was left alone. The three editions' revision stamps stayed
   2026-12-13T21:34:25Z after the cherry-pick, as the closure rule expects for
   a preamble change.
   - The concise study compiled: 12 pages, passing.
   - The homily compiled: 4 pages, passing.
   - The expansive study failed at `sections/05-textos.tex:87` with «Missing
     number, treated as zero».
3. **Why the study failed.** The shared `spanishwitness` environment
   (`src/common/propers-format.tex`, line 84) ends its opening with
   `\nopagebreak`, which takes an optional argument. The Torres Amat block for
   Is 40, 9-11 begins with `[\dots]`, so TeX reads it as
   `\nopagebreak[\dots]`. A minimal document reproduces the failure, and the
   same environment ending in `\nopagebreak\relax` compiles. The defect is in
   the shared template, so it is reported here and not repaired in the leaf.
4. **After the witness fix.** The coordinator's commit `d321ca619c`
   (cherry-pick of `ce01c740ab`) ends the `spanishwitness` opening with
   `\nopagebreak{}`. The study was then prepared alone and compiled again with
   `--jobs 1`, using the same private TeX tree and runtime
   (`wasmtex-2026-47ff73bab1a2e548`). It passed:
   - 32 letter pages in two passes, 527,956 bytes, PDF SHA-256
     `32c7f05578538a10f859698a81d0be7ba0eae519098d10606a5c8ab4e126a61e`;
   - all 17 fonts embedded, with no font warnings, LaTeX warnings, overfull or
     underfull boxes in the log.

   The fix does not change the site conversion. A fresh `tools/tpt
   web-edition` run of the study into scratch is byte-identical to the
   installed conversion (SHA-256
   `6598c8d5863483bb4bedc8b8a41bd000af00fc34e97178bee3c3a3c0921552f0`, as
   `research/web-artifact.json` records), and its Is 40, 9-11 block still
   opens «[…] Súbete». The three editions still read 2026-12-13T21:34:25Z
   with `uncommitted: false`.
