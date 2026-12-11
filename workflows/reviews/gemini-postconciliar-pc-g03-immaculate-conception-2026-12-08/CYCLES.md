# Gemini Postconciliar Immaculate Conception (`PC-G03`) Production

Run `01a31f64115ba423`, `proper-study` v21, provider `gemini`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/general-calendar/pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc`,
date `2026-12-08`, audience `adult parish assembly`.

The run is pinned to seed commit
`856b79242ff24b2249c6ef6f7f2aae22632741ec` and workflow digest
`e49c29fd1786b5d6288c0497d85ac0abe0afb96d9508dca1824c68def1bd8eef`.
Its terminal disposition is **ACCEPTED**, returned by the engine on
10 December 2026 (`2026-12-10T02:29:11Z`) across 37 packets and 37 results
with zero standing blocking findings, two standing upstream maintainer
escalations (`RES-005`, `SYN-007` on shared `src/sources/chronology/orientation.yaml`),
one accepted finding (`STU-013`), five advisories recorded in
`evaluations/blocking-findings-v1.toml` (`RES-007`, `HOM-007`, `HOM-008` cleared
during `install-publication`, `WEB-001`, `WEB-002`), and zero manual
interventions. All three source/HTML outputs (expansive study, concise study,
and standalone homily) are installed in `rights-limited` mode with their three
alpha release records and `library/novus-ordo-liturgy.md` General Calendar
solemnities catalog links.

## Transitions

| Stage | Iteration | Result | Evidence |
| --- | ---: | --- | --- |
| scope-gate | 0 | PASS | Exact provider (`gemini`), newly registered non-Sunday General Calendar solemnity identity (`pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc`), and `guidance/liturgy/propers-production-plan.md` authorization passed. |
| resolve-context | 0 | PASS | Verified Tuesday, 8 December 2026 (Liturgical Year 2026–2027, Sunday Cycle B / Weekday Cycle I; invariant annual readings under OLM 1981 n. 689; Solemnity of the Immaculate Conception at NUALC 59 Place 3 outranks Tuesday of the Second Week of Advent, omitted without commemoration under NUALC nn. 5, 16c, 59–60) under `rights-limited` mode; created canonical shared Missal formulary owner (`general-calendar/shared/formularies/pc-g03-immaculate-conception-of-the-blessed-virgin-mary/propers/verified.md`), updated Gemini edition registries, reserved `main.tex`, and wrote `instance/manifest.md` (12 canonical element keys), leaf `propers/verified.md`, and `research/context.md`. |
| research | 0 | PASS | Completed offline primary-source research, uncapped `commentary-work-index discover` sweeps, canonical `orientation-v4` chronology generation, `source-bindings.toml`, `review-dependencies.toml`, `research/scope.md`, and 3 patristically grounded whole-formulary interpretations (`recapitulation-new-eve-fiat`, `prevenient-election-preservative-redemption`, `clothed-bride-healing-adams-wound`). |
| source-registration | 0 | PASS | Reconciled 180 validated bindings and 183 disposition rows against tracked `src/sources/` records without touching `src/sources/`; verified strict source-reader projection (`50,639` files) and `source-dispositions`. |
| research-preflight | 0 | PASS | Engine research contract, source-disposition reconciliation, and chronology checks passed. |
| research-review | 0 | CHANGES_REQUIRED | Cold review returned 4 blocking findings (`RES-001` primary-source quote/attribution defects on core carrying witnesses, `RES-002` five additional Ephrem/witness misquotations and locus/lead errors, `RES-003` carrying-author compatibility in Interpretation 2 for Bernard *Letter 174* and Aquinas *ST* III q. 27 a. 2, `RES-004` unbound `context.md`/`occurrences-2026.md` witnesses and record-currency gaps), 1 advisory (`RES-006`), and 1 standing maintainer escalation (`RES-005` on shared `src/sources/chronology/orientation.yaml:75-79` where `Is.61.10` inherits Advent III Year B's responsorial-refrain caption and `Gen 3:9-15, 20` / `Eph 1:3-6, 11-12` lack context descriptions). |
| research | 1 | PASS | Repaired `RES-001`–`RES-004` and cleared `RES-006` directly against tracked primary witnesses; excluded Bernard and Aquinas from conception-instant carrying agreement and recorded them as the candid historical objection resolved by the Collect and *Ineffabilis Deus*; left shared `orientation.yaml` untouched per `RES-005`. |
| source-registration | 1 | PASS | Independently byte-verified all 182 bindings and 185 reconciled disposition rows (71 Catena-admitted passages, 21 deferred rows across 18 bindings, 0 rejected) and verified strict source-reader projection. |
| research-preflight | 1 | PASS | Engine research preflight passed. |
| research-review | 1 | PASS | Independent cold review passed with 0 blocking findings, 1 advisory (`RES-007` on Chrysostom *Hom. in Eph.* 1 Greek/English clause pairing), and standing maintainer escalation `RES-005`. |
| author-study | 0 | PASS | Authored complete schema-2 expansive study (`sections/10`–`95`, `publication.toml`, `proper-components.toml`, `generation-metadata.tex`, `web-edition.toml`, generated `main.tex` and `generated/scriptural-date-location.tex`). |
| study-preflight | 0 | PASS | All 16 study program checks (including `section-references`, `orientation-v4`, and `study-web-conversion` probe) passed. |
| study-review | 0 | CHANGES_REQUIRED | Cold review returned 9 study-only blocking findings (`STU-001` quotes/loci/transcriptions, `STU-002` patristic/liturgical attributions, `STU-003` verified evidence boundaries, `STU-004` edition metadata and translator credits, `STU-005` formulary-compilation attribution, `STU-006` closing element roll calls and withheld Eucharistic roles, `STU-007` pipeline/offline jargon, `STU-008`–`STU-009` plain Catholic register) and 1 advisory (`STU-010`). |
| author-study | 1 | PASS | Repaired `STU-001`–`STU-009` and cleared `STU-010` strictly within study-owned files while keeping sealed research files untouched. |
| study-preflight | 1 | PASS | All 16 study program checks passed. |
| study-review | 1 | CHANGES_REQUIRED | Cold review verified `STU-001`–`STU-010` cleared and returned 1 surgical study-only blocking finding (`STU-011`: 4 patristic locus/metaphor precisions on Ambrose *De paradiso* vs. Chrysostom *Hom. in Gen.* 17, Jerome *In Isaiam* XVII, Augustine *De Gen. ad litt.* XI.34–35, and Ambrose *In Lucam* II.14–15) plus advisory `STU-012`. |
| author-study | 2 | PASS | Surgically repaired all 4 items in `STU-011` and cleared `STU-012` strictly within study-owned sections (`12,081` substantive / `19,154` total authored words; 36 disposable scratch pages, 0 overfull hboxes; unchanged research seal). |
| study-preflight | 2 | PASS | All 16 study program checks passed. |
| study-review | 2 | PASS | Independent cold review passed with 0 blocking findings, 1 accepted finding (`STU-013` on Augustine *De Gen. ad litt.* XI.34–35 summary nuance in `sections/30-detailed-commentary.tex:20`), and 0 advisories. |
| derive-synthesis | 0 | PASS | Declared `[document.synthesis]` and authored five concise-study components (`sections/synthesis/10`–`90`), generating `synthesis.tex` and `generated/scriptural-date-location-page.tex`. |
| synthesis-preflight | 0 | PASS | All 15 synthesis program checks passed. |
| synthesis-review | 0 | CHANGES_REQUIRED | Cold review returned 5 synthesis-only blocking findings (`SYN-001` cross-proper interleaving in `40-commentary.tex`, `SYN-002` compression fidelity and clause-level attribution, `SYN-003` audit/rights/rubric/unit/guardrail leaks in body prose, `SYN-004` read-aloud sentence cadence, `SYN-005` page-1 ICEL vs. CCD markers and standing Douay–Rheims notice), 1 advisory (`SYN-006`), and 1 standing maintainer escalation (`SYN-007` tracking `RES-005` on generated Page 2). |
| derive-synthesis | 1 | PASS | Repaired `SYN-001`–`SYN-005` and cleared `SYN-006` strictly within `sections/synthesis/*.tex` (`5,664` substantive / `6,809` total words; 12 settled scratch pages with exact `triptych:concise:*` placement on pp. 1, 1, 2, 3–4, 5, 0 overfull hboxes; unchanged upstream seals). |
| synthesis-preflight | 1 | PASS | All 15 synthesis program checks passed. |
| synthesis-review | 1 | PASS | Independent cold review passed with 0 blocking findings, 0 accepted, 0 advisories, and standing maintainer escalation `SYN-007`. |
| derive-homily | 0 | PASS | Declared `[document.homily]`, authored verbatim parish homily (`sections/homily/10-homily.tex`) and terminal apparatus (`sections/homily/90-note.tex`), and generated `homily.tex`. |
| homily-preflight | 0 | PASS | All 15 homily program checks passed. |
| homily-review | 0 | CHANGES_REQUIRED | Cold review returned 5 homily-only blocking findings (`HOM-001` sacramental Confession/Communion discipline and `singulariter praeservasti`, `HOM-002` Bernard/Aquinas candor, Introductory Rites order, and `Isa. 61:10` attribution, `HOM-003` liturgical order of Ps. 98 and oral flow, `HOM-004` plain Catholic register, `HOM-005` `90-note.tex` loci, rubrics, and metrics) and 1 advisory (`HOM-006`). |
| derive-homily | 1 | PASS | Repaired `HOM-001`–`HOM-005` and cleared `HOM-006` strictly within `sections/homily/*.tex` and `research/production-review.md` (`1,481` spoken words across 17 paragraphs / 89 sentences, avg `16.6` words, est. `11.0`–`11.8` min at 125–135 wpm; 7 settled scratch pages with 2-column spoken pp. 1–2, 0 overfull hboxes; unchanged upstream seals). |
| homily-preflight | 1 | PASS | All 15 homily program checks passed. |
| homily-review | 1 | PASS | Independent cold review passed with 0 blocking findings and 2 advisories (`HOM-007` GIRM grouping in `90-note.tex:25`, `HOM-008` 1-word `wc -w` typo in `research/production-review.md:161`). |
| build-artifacts | 0 | PASS | Validated all three declared source outputs under `--mode source`, confirmed all four upstream review seals byte-identical, and recorded source identities in `research/production-review.md`. |
| artifact-gates | 0 | PASS | Source output contract, generated documents check, and all four upstream cold-review seals passed. |
| generate-web | 0 | PASS | Confirmed clean committed checkpoint (`6c98a75383ba56c6b67f267bc0aa40766147ea96`, `2026-12-09T23:24:55Z`, `uncommitted: false` on all 3 outputs), converted canonical study (`571` lines, `21,184` words, `138,307` bytes, SHA-256 `1801c8ebdea254bddb13d045ceeb5c0b7fe643d47b80981b77a5ddce9cacc2d3`) with two-pass byte parity, and recorded `research/web-artifact.json`. |
| web-review | 0 | PASS | Independent cold web review passed on first attempt with 0 blocking findings, 0 accepted, and 2 advisories (`WEB-001` `\bid` monospace shim, `WEB-002` inline gloss for *Per Dominum.*); full parity verified across all 51 headings, 13 internal links, 4 tables, and headless Chromium `1280px`/`390px` viewports. |
| install-publication | 0 | PASS | Recorded `web-review` iter 0 inspection in `web-edition.toml`, created 3 alpha release records under `release/publications/gemini/.../general-calendar/`, wired `library/novus-ordo-liturgy.md` (`### General Calendar solemnities` + canonical marker), cleared advisory `HOM-008` in `research/production-review.md`, recorded/checked browser products (`13` products, `90,350` files), refreshed scoped release bindings (`0` stale), and verified all publication gates and all 5 review seals. |
| publication-gates | 0 | PASS | All terminal publication gates and every upstream review seal matched; terminal disposition **ACCEPTED** with 0 standing blocking findings and 2 standing upstream maintainer escalations (`RES-005`, `SYN-007`). |

## Execution Policy and Provenance

Every agent stage ran in a fresh `invoke_subagent` worker (`self`, `Model: inherit`)
with zero inherited authoring conversation history on `gemini-4-neon` through
Google Antigravity CLI, at the session's `high` / `xhigh` reasoning configuration;
`generation-metadata.tex` records the workflow's exact run headers and provenance.

## Post-Acceptance Archiving, Inventory Refresh, and Native Print Verification

1. **Post-acceptance run archiver support and receipted run archive:** After run
   `01a31f64115ba423` reached terminal **ACCEPTED**, `tools/proper-study-run-archive`
   (with unit tests in `tools/tests/test_proper_study_run_archive.py` and
   documentation in `workflows/OPERATOR.md`) was extended to read numbered
   citation sub-item slashes (`16(c)/59-60` in `NUALC 5/16(c)/59-60`) and
   apostrophe-final transliteration slash glosses (`hu'/autos`, `hu'/autos/Ipse`)
   as prose while continuing to refuse pathlike forms. Archived terminal run
   `01a31f64115ba423` into
   `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/general-calendar/pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc/evaluations/proper-study-results/01a31f64115ba423/`
   with `--redact-worker-scratch`: 37/37 packets and 36/37 result JSONs preserved
   byte-exact, 1/37 result JSON (`research-0000.json`, pointer `/notes/1`,
   1 replacement) redacted with native/archived hashes in `redaction-receipt.json`
   (schema 4), deterministically reproduced via `--output` (`diff -ru` zero
   differences), and verified free of private machine-path or username strings.
2. **Native print compilation (`tools/native-print-compile`):** All three admitted
   outputs compiled cleanly against committed source revision
   `6c98a75383ba56c6b67f267bc0aa40766147ea96` under pinned
   `wasmtex-2026-47ff73bab1a2e548` (`pdftex`, 2 passes each, `failed: []`,
   `problems: []`, `55` pages total):
   - Canonical expansive study (`main.pdf`): `36` pages, `579,269` bytes
     (`pdf_sha256`: `5e9f303964a9f59e1252dc930c780dfa5cd2efab4b8ea3f31d3660dffb1a5e72`)
   - Concise study (`synthesis.pdf`): `12` pages, `443,080` bytes
     (`pdf_sha256`: `f023ee2d63fcebbbd671d800739b0ee93b452e3b94c4d49f4baeb819447aa889`)
   - Standalone homily (`homily.pdf`): `7` pages, `312,055` bytes
     (`pdf_sha256`: `44fb27ba1f0b8d770caccff4f32326cbcb9db70db7fecd03bb92ac41ce1234c3`)
3. **Gemini publication inventory refresh:** Refreshed and classified
   `src/sources/inventories/gemini-publications-v1.toml` and
   `src/sources/inventories/gemini-classification-review-v1.toml` (`72`
   publications, `1,975` source-surface files, `11` owners — adding `PC-G03`
   and classifying the 14 previously omitted Gemini altar-server guides from
   their tracked `research/source-audit.md` and `research/scope.md` records),
   restoring `make check-publication-inventories` to green across all three
   providers.
4. **Rebase onto `origin/main` (`961c6352cd`), resolution of all known issues, and independent blind cold remediation review (2026-12-10):**
   - Rebased the local branch linearly onto `origin/main` (`961c6352cd`; pre-rebase seed commit `856b79242f` corresponds to rebased commit `954ec7d4d1`).
   - Resolved all standing upstream escalations (`RES-005`, `SYN-007`), web-review observations, and leaf advisories (`WEB-001`, `WEB-002`, `STU-013`, `HOM-007`, `RES-007`) across commits `be3f5ec06b`, `823fe5aa13`, and `d4774ccfbf`: added optional `element_keys` specialization and `textual-attestation` caption display in `scripts/_chronology.py`, `scripts/_proper_chronology.py`, `src/sources/chronology/orientation.yaml`, and `guidance/scripture-chronology.md` (`make check-proper-chronology-current`: `18/18` OK across all 92 adopted leaves with zero drift on published `pc-s03` or `1962/56` leaves); mapped `\bid` to `\texttt` in `scripts/web-shim.tex`; normalized ASCII single-quoted encyclopedia `article '...'` titles in `tools/web-edition`; fixed sidebar chapter TOC disclosure-triangle overlap in `src/web/browser/shared/publication-reader.css`; repaired `RES-007`, `WEB-002`, `STU-013`, and `HOM-007` inside the `PC-G03` leaf; and regenerated `PC-G03`'s `orientation-v4` chronology projections.
   - An independent blind cold reviewer returned **PASS** (`0` blocking findings; 3 minor chronology advisories cleared in `d4774ccfbf`), verifying primary-source accuracy, two-pass web conversion parity (`571` lines, `21,320` words, `139,225` bytes; `da148bed06ffd37ec1a4cb8331cf331695a7d1fe63c7c5cacd308be454146d98` at `823fe5aa13`, identical except derived UTC timestamp `2026-12-10T14:22:09Z` to `4497170b87606dfc3e459b72064b844cfa1261311b792f4e645e71942512326b` at `d4774ccfbf`), and headless Chromium desktop (`1280px`) and narrow (`390px`) layouts (`padding-inline-end: 38.4px`, `0px` overlap, `0` horizontal overflow).
   - Updated native-print verification (`tools/native-print-compile`, `wasmtex-2026-47ff73bab1a2e548`, `pdftex`, 2 passes each, `failed: []`, `problems: []`, `55` pages total): expansive study `36` pp. (`580,057` B), concise study `12` pp. (`443,253` B; `check-proper-components --aux`: valid), and standalone homily `7` pp. (`311,861` B).
5. **Canonical `PC-G03` identity alignment over `origin/main` (`c9eb0421a4`, 2026-12-11):**
   - `origin/main` (`0f7fffa893`..`c9eb0421a4`) registered the calendar-ordered `PC-G` family (`PC-G01` Saint Joseph, `PC-G02` Annunciation, **`PC-G03`** Immaculate Conception) and landed `publication-reader.css` TOC caret padding (`7625deb32d`), neutral `Is. 61:10` orientation wording (`17c0d31523`), amended `orientation-v4` reader forms (`bbea4d1bc1`), and `Ps 98:1, 2–3ab, 3cd–4` (`e7af293e96`).
   - Migrated the Gemini leaf, shared Missal owner, registry records, release records, and `library/novus-ordo-liturgy.md` Gemini column cleanly from provisional `PC-G01` (under which governed v21 run `01a31f64115ba423` originally reached terminal `ACCEPTED`, preserved byte-exact under `evaluations/proper-study-results/01a31f64115ba423/`) to canonical `PC-G03`, dropped duplicate CSS and `orientation.yaml` changes so `origin/main`'s published leaves remain untouched, aligned appointed psalm citations to `3cd–4` (retaining the OLM n. 689 `3bc–4` print note), regenerated `orientation-v4` projections, and re-verified all four `check-content-preflight` modes, two-pass web conversion (`571` lines, `21,216` words, `138,579` bytes; `sha256:dbc9ee95d479fb85cbb34ea0191cce651af63f1c814bfa4d1595e6d18ae5c036`), and `tools/native-print-compile`.
