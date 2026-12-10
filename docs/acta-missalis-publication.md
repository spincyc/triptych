# Publishing `spincyc/acta-missalis` — Derived Parallel Git Repository Runbook

This runbook governs building, verifying, and republishing the derived parallel Git
repository [`spincyc/acta-missalis`](https://github.com/spincyc/acta-missalis) from
Triptych (`spincyc/triptych`) via `tools/act-history publish-repo`. It fulfills Condition 4
of `src/sources/inventories/act-history-repository-publication-v1.toml` and operates under
the written replaceability authority recorded in `PROJECT-WORK.md` (2026-12-03).

---

## 1. Bidirectional No-Git-Level-Movement Rule (Mandatory)

**Nothing moves between `spincyc/triptych`, `~/git/lt-hist`, and `spincyc/acta-missalis`
(or any locally emitted act-history repository) by a Git operation — in either direction.**

- Never `git fetch`, `git pull`, `git merge`, `git rebase`, `git cherry-pick`,
  `git submodule`, or `git subtree` from `spincyc/acta-missalis` (or any local build of it)
  into `spincyc/triptych`, nor from `spincyc/triptych` into `spincyc/acta-missalis`.
- Never `git fetch`, `git pull`, `git merge`, `git rebase`, `git cherry-pick`,
  `git submodule`, or `git subtree` between `~/git/lt-hist` (or
  `~/git/lt-hist/build/roman-liturgy-history`) and either `spincyc/triptych` or
  `spincyc/acta-missalis`.
- **The only admissible movement of content across repository boundaries is deliberate
  extraction of named files from a working tree, one file at a time**, under documented
  source and rights verification.
- `~/git/lt-hist/build/roman-liturgy-history` remains under its existing audit prohibition
  unchanged and is narrowed by nothing in this runbook. As recorded in
  `src/sources/inventories/lt-hist-rights-audit-v1.toml` (covering 25 commits and 78 tracked
  files carrying excluded postconciliar/ICEL editions and forbidden `text_status:` front
  matter), its verbatim ruling governs without exception:

  > "The generated repository must not be fetched, merged, cherry-picked, submoduled, or
  > subtree-merged. Any fold-in extracts named files from the working tree."

Why this prohibition runs in **both** directions: a parallel-repository workflow operates
Git repositories side by side, which turns `git remote add` and `git fetch <path>` into
routine gestures rather than deliberate reviews. Because a Git commit graph is permanent
and deleting a file in a later commit does not remove its object from history, any mistaken
import is irreversible.

---

## 2. Replaceability Authority & Non-Rewrite Boundary

Per the dated written authority in `PROJECT-WORK.md` (**Derived Parallel Repository
Replaceability Authority: `spincyc/acta-missalis`, 2026-12-03**):

1. `spincyc/acta-missalis` is a **derived build output** emitted by
   `tools/act-history publish-repo`, not a canonical record of work.
2. On every publication, `spincyc/acta-missalis` is **replaced in full by force-push**
   (`git push --prune --force <url> refs/heads/*:refs/heads/* refs/tags/*:refs/tags/*`),
   and full replacement is its ordinary operation rather than an exception.
3. The canonical record from which `spincyc/acta-missalis` derives is the tracked source
   and inventory tree under `src/sources/` in `spincyc/triptych`, where the standing
   prohibition on force-pushing and rewriting published history continues to apply
   undiminished.
4. No other repository, and no branch of `spincyc/triptych`, may be force-pushed under this
   authority. `tools/act-history publish-repo` enforces this in code by requiring
   `--confirm-replace-derived-repo` whenever `--push-url` is passed and unconditionally
   refusing any URL targeting `spincyc/triptych`.

---

## 3. Scope, Rights Gate & Zero-Leak Contract

Every build of `spincyc/acta-missalis` runs fail-closed through four independent gates
before touching the target output directory or pushing:

1. **Slice Exclusion Gate:** Only liturgical Eucharistic act slices (`roman-holy-week`,
   `latin-missal`, `eastern-liturgies`) are included. `code-of-canon-law` (`canon-law-acts-v1.toml`) is
   unconditionally excluded (non-liturgical, `vocabulary = "law"`).
2. **Withheld-Words Gate:** `tools/act-history check`, `build`, and an independent
   `withheld_and_carried()` pass over every row (`units`, `departures`, `interpretations`)
   and every resolved act state refuse any row or state carrying words alongside a
   `withheld` marker.
3. **Adapter & Parentage Receipt Gate:** Every `text_set` and native-book `text_version`
   must pass `verify_adapter()` (US public-domain basis, `status == "permitted"`,
   `"public-git"` surface clearance, exact `text_sha256`, exact input fingerprints). Every
   Git parent edge on `version/*` and `lineage/*` requires an independently verified,
   hash-pinned `eucharistic-text-parentage` receipt (`git_parent_authorized: true`,
   `text_inheritance: false`).
4. **Post-Import Emitted-Blob Zero-Leak Scan:** Before staging is installed:
   - `LICENSE` and `THIRD_PARTY.md` must exist at the root of **every** branch tip.
   - Every emitted `text/` blob (across `version/*`, `reconstruction/*`, `lineage/*`, and
     `atlas:editions/`) must match the exact SHA-256 of a `verify_adapter()`-cleared
     public-domain unit and contain zero restricted publisher/ICEL/USCCB/CCD markers.
   - Every act-history liturgical unit carrying `[incipit withheld:` or `[text withheld:`
     must contain zero body text beneath the banner.
   - Zero emitted blobs anywhere in the repository may contain `text_status:` front matter,
     local machine home paths (`/home/<user>/`, `/Users/<user>/`), private keys, or tokens.

### Licensing Boundary on Every Branch

- **`LICENSE`** (root of every branch): explicitly separates Triptych's **CC BY 4.0**
  editorial apparatus, organization, and metadata from the **United States public-domain**
  historical liturgical texts (which are **not** relicensed under CC BY 4.0).
- **`THIRD_PARTY.md`** (root of every branch): dynamically derived from every included
  text-set source and act-history witness, recording rights status, jurisdiction, and basis
  for each witness and flagging non-`public-domain` act-history witnesses (none of which
  contributes withheld text).

---

## 4. Timestamp & `git gc` / `commit-graph` Contract

Git and GitHub impose two constraints on historical commit timestamps:

1. Raw pre-1970 timestamps fail `git fsck --strict` (`badDate`), print empty in every
   `git log` date format, and are rejected by GitHub's `receive.fsckObjects` checks.
2. Shifted `+10,000`-year timestamps exceed Git's 34-bit commit-graph date ceiling
   (year `2514`), causing a default `git gc` (which writes a commit-graph unless
   `gc.writeCommitGraph=false`) to wrap timestamps in the commit-graph cache, fail
   `git fsck --strict` with exit 16, and corrupt `git rev-list --date-order`.

Per the maintainer's dated decision recorded in `PROJECT-WORK.md` (2026-12-06),
`spincyc/acta-missalis` uses **`year-shift-10000-v1`** (matching `guidance/time-machine.md`
Rule 8 and local `tools/act-history emit`) rather than compressing dates into 2000–2006:

```text
unix_seconds = days_from_civil(year + 10000, month, day) * 86400 + 43200
```

with monotonic `+1s` tie-breaking along same-day parent edges, and `atlas` stamped at
`max_commit_ts + 60`.

- Because `10,000 = 25 × 400` Gregorian cycles, every commit timestamp preserves exact
  **month, day, leap day, and weekday**, and the true year is always `displayed_year - 10000`
  (`1570-07-14` → `11570-07-14`, `1962-06-23` → `11962-06-23`, `1970-03-26` → `11970-03-26`).
- Every commit subject also begins with the **exact true historical date**
  (`1570-07-14  ...`, `1481  [witness] ...`), backed by structured trailers (`Act-date:` /
  `Historical-date-*:` / `Timestamp-policy: year-shift-10000-v1` /
  `Timestamp-shift: +10000 years; git refuses a pre-1970 date`).
- Because `+10,000`-year timestamps exceed the 34-bit commit-graph ceiling (year `2514`),
  `tools/act-history publish-repo` writes `gc.writeCommitGraph = false` into the emitted
  bare repository config and embeds the full commit-graph warning and repair instructions
  (`git config gc.writeCommitGraph false`; delete `objects/info/commit-graph*` if written)
  in every emitted `README.md`.
- `--verify-gc` proves on every build that `gc.writeCommitGraph` is `false`,
  `git fsck --strict`, `git -c gc.writeCommitGraph=false gc --prune=now`, a second
  `git fsck --strict` (confirming no commit-graph was written), and strict descending
  chronological `git rev-list --date-order` on `main` and `acts/roman-holy-week/typica`
  all succeed with exit 0.

---

## 5. Ref & Tree Architecture

- **`refs/heads/main`** (`HEAD`): Promulgated Roman Missal act-history DAG (`latin-missal`
  `typica` — 20 individual promulgated commits from `1562-09-17` Trent Session XXII through
  `2008`, including the documented 1962 merge; exact alias `acts/latin-missal/typica`).
  Carries the unified scholar's `README.md`, `LICENSE`, and `THIRD_PARTY.md` byte-identically
  on every commit so per-act diffs stay purely liturgical.
- **`refs/heads/atlas`**: Unified `README.md`, `LICENSE`, `THIRD_PARTY.md`, chronological
  stage atlas (`atlas/manifest.json`, `atlas/taxonomy.json`, `atlas/relationships.json`,
  `atlas/comparisons.json`, `atlas/stages/*.json`), and browseable
  `editions/<rite-family>/<version-id>/` copies of every checked native edition.
- **`refs/heads/acts/latin-missal/*`** & **`refs/heads/acts/roman-holy-week/*`**: full
  normative/printed act DAGs plus `refs/tags/act/<slice>/<act-id>`. Parallel traditions
  (`usus-antiquior`, `exempt-uses`, `romana-curia`, local uses, order rites) stay on
  parallel branches per `guidance/time-machine.md` Rule 2.
- **`refs/heads/typica`** & **`refs/heads/exempt-uses`**: compatibility aliases pointing to
  `acts/roman-holy-week/{typica,exempt-uses}` so pre-existing links remain valid.
- **`refs/heads/version/<id>`** & **`refs/tags/witness/<id>`**: independently collated
  native-text witnesses carrying verified parentage DAGs.
- **`refs/heads/lineage/<chain-id>`**: terminal tips of every verified multi-commit lineage
  chain (`len >= 2`), enabling single-command `git log --stat -p lineage/<chain-id>`.
- **`refs/heads/reconstruction/<id>`**: isolated-root branches for every bounded text set
  and native constituent.

---

## 6. Operator Publishing Procedure

### Local Build & Full Verification (No External Mutation)

From the `spincyc/triptych` repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 tools/act-history publish-repo \
  --out build/acta-missalis.git \
  --verify-determinism \
  --verify-gc \
  --json > build/acta-missalis-summary.json
```

Inspect the verified output before any push:

```bash
git -C build/acta-missalis.git symbolic-ref HEAD
git -C build/acta-missalis.git fsck --strict
git -C build/acta-missalis.git show main:README.md | head -n 60
git -C build/acta-missalis.git show main:LICENSE
git -C build/acta-missalis.git for-each-ref --format='%(refname)' | wc -l
```

### Dry-Run & Authorized Force-Replace Publication

Preview without mutating the remote:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 tools/act-history publish-repo \
  --out build/acta-missalis.git \
  --verify-gc \
  --push-url https://github.com/spincyc/acta-missalis.git \
  --confirm-replace-derived-repo \
  --dry-run
```

Publish (only when explicitly authorized by the maintainer):

```bash
PYTHONDONTWRITEBYTECODE=1 python3 tools/act-history publish-repo \
  --out build/acta-missalis.git \
  --verify-determinism \
  --verify-gc \
  --push-url https://github.com/spincyc/acta-missalis.git \
  --confirm-replace-derived-repo
```

### Post-Push Verification

Fetch the published repository back into a fresh temporary bare clone (never into
`spincyc/triptych`!) and confirm integrity and commit ordering:

```bash
tmp="$(mktemp -d)"
git -c fetch.writeCommitGraph=false clone --bare https://github.com/spincyc/acta-missalis.git "$tmp/verify.git"
git -C "$tmp/verify.git" config gc.writeCommitGraph false
git -C "$tmp/verify.git" fsck --strict
git -C "$tmp/verify.git" -c gc.writeCommitGraph=false gc --prune=now
git -C "$tmp/verify.git" fsck --strict
git -C "$tmp/verify.git" rev-list --date-order --max-count=6 --format="%ai %s" main
rm -rf "$tmp"
```

### Automated Manual Workflow

`.github/workflows/publish-acta-missalis.yml` runs on manual `workflow_dispatch` only.
With `publish=false` (the default), it performs the complete build, double-build
determinism check, `git gc` (`gc.writeCommitGraph=false`) + `fsck --strict` verification,
and uploads the summary artifact without touching GitHub. Setting `publish=true` on `main`
(with repository secret `ACTA_MISSALIS_PUSH_TOKEN` scoped strictly to
`spincyc/acta-missalis`) force-replaces `spincyc/acta-missalis` and immediately verifies a
fresh fetch-back clone.
