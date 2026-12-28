"""Unified, deterministic, publication-safe parallel Git repository emitter.

Builds `spincyc/acta-missalis` as a single bare Git repository combining:
  - `main` (`HEAD`): promulgated Roman Missal act-history DAG (`latin-missal`
    `typica`, 1562-2008, with `acts/latin-missal/typica` as an exact alias),
    carrying the unified scholar's README, LICENSE, and derived THIRD_PARTY.md
    identically on each commit so per-act diffs stay purely liturgical.
  - `atlas`: chronological stage atlas (`atlas/`) and browseable checked native
    editions (`editions/<rite-family>/<id>/`), plus README, LICENSE, and
    THIRD_PARTY.md.
  - `acts/latin-missal/*`, `acts/eastern-liturgies/*`, & `acts/roman-holy-week/*`
    (+ compatibility aliases `typica`, `exempt-uses`) and `act/<slice>/<act-id>` tags.
  - `mass/<use>`: the text of the Mass, one commit for each act that changed its
    words, rubrics or order, and nothing else in the diff (`_act_history_mass`);
    `mass/<use>/<state>` tags each state. `main` is `mass/roman` instead of the
    act DAG if `PUBLISHED_ACT_BRANCHES` names another branch for that DAG.
  - `version/<id>` & `witness/<id>` tags for checked native-book constituents,
    preserving every independently verified `eucharistic-text-parentage` DAG.
  - `lineage/<chain-id>` tips for every verified multi-commit lineage chain.
  - `reconstruction/<id>` isolated-root branches for all bounded text sets.

Every emitted commit uses `year-shift-10000-v1` timestamps (promulgation/event
year + 10,000, i.e., 25 Gregorian 400-year cycles preserving exact month, day,
leap day, and weekday while clearing Git's 1970-01-01 floor; true year =
displayed year - 10,000). Local `gc.writeCommitGraph` is set to `false` because
Git's 34-bit commit-graph date field caps at year 2514, and every README states
that hazard and mitigation explicitly.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

import _act_history_mass as mass_history
import _eucharistic_history as eucharistic_history
import _eucharistic_stages as eucharistic_stages
import _eucharistic_texts as eucharistic_texts

SCHEMA = "triptych-parallel-mass-repo/v1"
MARKER = ".triptych-parallel-mass-repo.json"
OWNER = "tools/act-history publish-repo"
TIMESTAMP_POLICY = "year-shift-10000-v1"
YEAR_SHIFT = 10000

REPO_SLUG = eucharistic_history.PUBLISHED_REPO_SLUG
REPO_URL = eucharistic_history.PUBLISHED_REPO_URL
DEFAULT_BRANCH = eucharistic_history.PUBLISHED_REPO_DEFAULT_BRANCH
ATLAS_BRANCH = eucharistic_history.PUBLISHED_REPO_ATLAS_BRANCH
INTERACTIVE_WEB_URL = "https://spincyc.github.io/triptych/history/"
CANONICAL_SITE_URL = "https://mystago.gy/history/"

# +10,000 years = 25 Gregorian 400-year cycles: preserves exact month, day,
# leap day, and weekday while clearing Git's 1970-01-01 unsigned epoch floor.
NOON_UTC_SECONDS = 12 * 3600

PUBLISHED_ACT_SLICES: tuple[tuple[str, str], ...] = (
    ("roman-holy-week", "src/sources/inventories/roman-holy-week-acts-v1.toml"),
    ("latin-missal", "src/sources/inventories/latin-missal-acts-v1.toml"),
    ("eastern-liturgies", "src/sources/inventories/eastern-liturgies-acts-v1.toml"),
)
EXCLUDED_SLICES = frozenset({"code-of-canon-law"})
DEFAULT_SLICE_IDENTITIES: dict[str, str] = {
    "roman-holy-week": "Roman Holy Week tracer <act-history@triptych.invalid>",
    "latin-missal": "Latin missal act tracer <act-history@triptych.invalid>",
    "eastern-liturgies": "Eastern Catholic liturgies act tracer <act-history@triptych.invalid>",
}
CORPUS_IDENTITY = "Triptych eucharistic corpus <act-history@triptych.invalid>"
ATLAS_IDENTITY = "Triptych Acta Missalis builder <act-history@triptych.invalid>"

# Restricted / forbidden patterns checked across emitted blobs (fail-closed).
FORBIDDEN_TEXT_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("icel-organization-notice", re.compile(r"International Commission on English in the Liturgy", re.IGNORECASE)),
    ("icel-roman-missal-excerpt-notice", re.compile(r"Excerpts from the English translation of The Roman Missal", re.IGNORECASE)),
    ("ccd-copyright-notice", re.compile(r"Confraternity of Christian Doctrine", re.IGNORECASE)),
    ("usccb-copyright-notice", re.compile(r"United States Conference of Catholic Bishops", re.IGNORECASE)),
    ("lt-hist-text-status-frontmatter", re.compile(r"(?m)^text_status\s*:")),
)
FORBIDDEN_GLOBAL_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("lt-hist-text-status-frontmatter", re.compile(r"(?m)^text_status\s*:")),
    ("machine-home-path", re.compile(r"(?:/home/[a-zA-Z0-9._-]+/|/Users/[a-zA-Z0-9._-]+/|C:\\Users\\[a-zA-Z0-9._-]+\\)")),
    ("private-key-material", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("github-token", re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|gho_[A-Za-z0-9]{20,})\b")),
)
FORBIDDEN_PUSH_URL_RE = re.compile(r"(?:^|[/:])spincyc/triptych(?:\.git)?/?$", re.IGNORECASE)

YEAR_RE = re.compile(r"\b([0-9]{4})\b")


class PublishRepoError(ValueError):
    """Refusal at a rights, determinism, integrity, ownership, or push boundary."""


def _days_from_civil(year: int, month: int, day: int) -> int:
    """Proleptic Gregorian days since 1970-01-01 (Howard Hinnant)."""
    year -= month <= 2
    era = (year if year >= 0 else year - 399) // 400
    year_of_era = year - era * 400
    month_prime = month - 3 if month > 2 else month + 9
    day_of_year = (153 * month_prime + 2) // 5 + day - 1
    day_of_era = year_of_era * 365 + year_of_era // 4 - year_of_era // 100 + day_of_year
    return era * 146097 + day_of_era - 719468


def chronological_epoch(year: int, month: int = 1, day: int = 1, *, min_ts: int | None = None) -> int:
    """Shift a historical date by +10,000 years (25 Gregorian 400-year cycles).

    Preserves exact month, day, leap day, and weekday while clearing Git's
    1970-01-01 floor; true year = displayed year - 10,000. Same-day parent
    edges step monotonically by +1 second.
    """
    y = max(1, min(9999, int(year)))
    m = max(1, min(12, int(month)))
    d = max(1, min(31, int(day)))
    ts = _days_from_civil(y + YEAR_SHIFT, m, d) * 86400 + NOON_UTC_SECONDS
    if min_ts is not None and ts <= min_ts:
        ts = min_ts + 1
    if ts <= 0:
        raise PublishRepoError(f"shifted timestamp must be positive: {ts}")
    return ts


def _load_act_tool(root: Path):
    tool_path = root / "tools" / "act-history"
    loader = importlib.machinery.SourceFileLoader("triptych_act_history_tool", str(tool_path))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    if spec is None or spec.loader is None:
        raise PublishRepoError(f"cannot load act-history tool from {tool_path}")
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def _git_env(*, for_push: bool = False) -> dict[str, str]:
    if for_push:
        scrub = {"GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
                 "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_PREFIX"}
        env = {key: value for key, value in os.environ.items() if key not in scrub}
        env.update({"GIT_CONFIG_NOSYSTEM": "1", "LC_ALL": "C", "TZ": "UTC"})
        return env
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update({
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "LC_ALL": "C",
        "TZ": "UTC",
    })
    return env


def _git(repo: Path, *args: str, input: bytes | None = None, for_push: bool = False) -> bytes:
    done = subprocess.run(
        ["git", "-C", str(repo), *args],
        input=input,
        capture_output=True,
        env=_git_env(for_push=for_push),
    )
    if done.returncode != 0:
        stderr = done.stderr.decode(errors="replace").strip()
        stdout = done.stdout.decode(errors="replace").strip()
        detail = stderr or stdout or f"exit {done.returncode}"
        raise PublishRepoError(f"git {args[0]}: {detail}")
    return done.stdout


def _check_owned_output(out: Path) -> None:
    if out.is_symlink():
        raise PublishRepoError("refusing symlink repository output")
    if not out.exists():
        return
    if not out.is_dir():
        raise PublishRepoError(f"refusing non-directory repository output: {out}")
    marker_path = out / MARKER
    try:
        held = json.loads(marker_path.read_text(encoding="utf-8")) if not marker_path.is_symlink() else {}
    except (OSError, ValueError):
        held = {}
    if held.get("schema") != SCHEMA or held.get("owner") != OWNER:
        raise PublishRepoError(
            f"refusing to replace output without {OWNER!r} ownership marker ({MARKER}): {out}"
        )
    if (out / "config").is_symlink() or not (out / "HEAD").is_file():
        raise PublishRepoError(f"owned output is not the expected bare repository: {out}")
    if _git(out, "remote").strip():
        raise PublishRepoError(f"refusing to replace a repository configured with a remote: {out}")


def _assert_act_slice_safe(slice_id: str, data: dict, act_tool) -> tuple[list[str], dict, dict]:
    vocab = act_tool.vocabulary_of(data)
    if slice_id in EXCLUDED_SLICES or data.get("slice") in EXCLUDED_SLICES or vocab.name == "law":
        raise PublishRepoError(
            f"refusing excluded non-liturgical act slice {data.get('slice') or slice_id!r} "
            f"(vocabulary={vocab.name!r})"
        )
    act_tool.check(data)
    problems: list[str] = []
    for table, fields in act_tool.WITHHELD_WORDS.items():
        for index, row in enumerate(data.get(table, [])):
            label = f"{slice_id} {table}[{index}] ({row.get('id') or row.get('unit') or 'row'})"
            problems.extend(act_tool.withheld_and_carried(row, fields, label))
    order, states, kinds_used = act_tool.build(data)
    for act_id in order:
        state = states[act_id]
        for unit_id, unit in sorted(state.units.items()):
            problems.extend(
                act_tool.withheld_and_carried(
                    unit, act_tool.WITHHELD_WORDS["units"], f"{slice_id} {act_id} unit {unit_id}"
                )
            )
    if problems:
        raise PublishRepoError("withheld-words rights gate refused emission:\n" + "\n".join(problems))
    return order, states, kinds_used


def _render_license() -> bytes:
    return (
        "# Licensing — spincyc/acta-missalis\n\n"
        "This repository is a derived build artifact generated from\n"
        "[Triptych](https://github.com/spincyc/triptych) via `tools/act-history publish-repo`.\n"
        "These license statements cover only rights that Triptych contributors hold and can\n"
        "license, and preserve the distinct legal status of historical liturgical texts.\n\n"
        "## 1. Editorial Apparatus, Structure, and Metadata: CC BY 4.0\n\n"
        "Triptych's project-created editorial apparatus — including README guides, branch\n"
        "and tree organization, chronological stage descriptions, JSON schemas, provenance\n"
        "commentary, and research annotations — is licensed under the Creative Commons\n"
        "Attribution 4.0 International License (CC BY 4.0):\n"
        "<https://creativecommons.org/licenses/by/4.0/>.\n\n"
        "Reasonable attribution:\n\n"
        "> Adapted from *Triptych: AI Driven Studies in Catholic Faith, Worship, and Law*\n"
        "> (`spincyc/triptych` / `spincyc/acta-missalis`) by Triptych contributors,\n"
        "> licensed under CC BY 4.0.\n\n"
        "## 2. Historical Liturgical Texts: United States Public Domain (Not Relicensed)\n\n"
        "Historical liturgical texts reproduced under `text/`, `editions/`, and liturgical\n"
        "unit files (`holy-week/`, `ordo-missae/`, etc.) are **not** licensed or relicensed\n"
        "under CC BY 4.0. Every reproduced historical text is recorded as public domain in\n"
        "the United States on the specific witness and rights basis documented in\n"
        "`THIRD_PARTY.md`, per-unit `provenance/` files, and `witnesses/` records.\n\n"
        "Triptych claims no exclusive right in the underlying historical wording, grants\n"
        "no license to third-party or public-domain material, makes no legal warranty, and\n"
        "makes no determination for jurisdictions outside the United States.\n\n"
        "## 3. Withheld and Restricted Material\n\n"
        "Modern restricted liturgical editions and translations — including post-1929 Holy\n"
        "See texts where withheld, ICEL English translations, and USCCB/CCD texts — are\n"
        "excluded from this repository. Where an act-history unit records a withholding\n"
        "banner (`[incipit withheld: ...]`), no protected wording enters any Git object.\n\n"
        "## 4. Project Identity\n\n"
        "No trademark, endorsement, or ecclesiastical-approval rights are granted.\n"
    ).encode("utf-8")


def _render_third_party(
    act_slices: list[tuple[str, dict]],
    accepted_text_sets: list[tuple[dict, dict, dict[str, bytes]]],
) -> bytes:
    lines: list[str] = [
        "# Third-Party Material and Historical Witness Rights",
        "",
        "This derived repository reproduces historical liturgical texts alongside Triptych's",
        "CC BY 4.0 editorial apparatus. None of the historical texts listed below is relicensed",
        "under CC BY 4.0. Every rights recording reflects Triptych's documented conclusion for",
        "its own use under United States law and is not a legal determination for other",
        "jurisdictions or a publication clearance for third parties.",
        "",
        "## 1. Checked Original-Language Text-Set and Native-Book Witnesses",
        "",
        "Every text unit emitted under `version/*`, `lineage/*`, `reconstruction/*`, and",
        "`atlas:editions/` passed `verify_adapter()` (`public-git` surface clearance, United",
        "States public-domain basis).",
        "",
    ]
    sources_by_id: dict[str, dict] = {}
    sets_by_source: dict[str, set[str]] = {}
    for row, payload, _ in accepted_text_sets:
        for src in payload.get("sources", []):
            sid = src.get("id")
            if isinstance(sid, str) and sid:
                sources_by_id.setdefault(sid, src)
                sets_by_source.setdefault(sid, set()).add(row["id"])

    # Separate primary edition/artifact records that carry rights or publication metadata
    edition_or_artifact = [
        sources_by_id[sid]
        for sid in sorted(sources_by_id)
        if sources_by_id[sid].get("record_type") in ("edition", "artifact")
        or sources_by_id[sid].get("rights_status")
    ]
    if edition_or_artifact:
        lines.append("| Source ID | Type | Title / Publication | Rights Status | Jurisdiction | Used By |")
        lines.append("| --- | --- | --- | --- | --- | --- |")
        for src in edition_or_artifact:
            sid = src["id"]
            rtype = str(src.get("record_type") or "source")
            title_parts = [str(src.get("title") or "").strip(), str(src.get("publication") or "").strip()]
            title_text = " — ".join(part for part in title_parts if part) or sid
            title_text = " ".join(title_text.split()).replace("|", "\\|")
            rstatus = str(src.get("rights_status") or "see edition/artifact").replace("|", "\\|")
            juris = str(src.get("rights_jurisdiction") or "United States").replace("|", "\\|")
            used_by = ", ".join(sorted(sets_by_source.get(sid, set())))
            lines.append(f"| `{sid}` | `{rtype}` | {title_text} | `{rstatus}` | {juris} | `{used_by}` |")
        lines.append("")
        lines.append("### Detailed Rights Bases (Checked Text Sources)")
        lines.append("")
        for src in edition_or_artifact:
            basis = str(src.get("rights_basis") or "").strip()
            if not basis:
                continue
            url = str(src.get("source_url") or "").strip()
            clean_basis = " ".join(basis.split())
            suffix = f" ({url})" if url else ""
            lines.append(f"- **`{src['id']}`** (`{src.get('rights_status', 'recorded')}`, "
                         f"{src.get('rights_jurisdiction', 'United States')}): {clean_basis}{suffix}")
        lines.append("")
    else:
        lines.append("No checked text-set witness records were present in this build.")
        lines.append("")

    lines.extend([
        "## 2. Act-History Witnesses (Normative & Printed Stations)",
        "",
        "Rights on act histories are recorded per physical witness under `witnesses/`.",
        "Witnesses recorded as other than `public-domain` (such as `holy-see-post-1929` or",
        "`unresolved`) contribute **no withheld liturgical text** to this repository; affected",
        "unit lines carry an explicit `[incipit withheld: ...]` notice instead.",
        "",
    ])
    for slice_id, data in act_slices:
        witnesses = sorted(data.get("witnesses", []), key=lambda w: str(w.get("id")))
        counts = Counter(str(w.get("rights") or "unstated") for w in witnesses)
        summary = ", ".join(f"`{k}`: {v}" for k, v in sorted(counts.items()))
        lines.append(f"### Slice `{slice_id}` ({len(witnesses)} witnesses — {summary})")
        lines.append("")
        lines.append("| Witness ID | Printed | Attests | Rights | Basis |")
        lines.append("| --- | --- | --- | --- | --- |")
        for w in witnesses:
            wid = str(w.get("id", "")).replace("|", "\\|")
            printed = " ".join(str(w.get("printed", "")).split()).replace("|", "\\|")
            attests = str(w.get("attests", "")).replace("|", "\\|")
            rights = str(w.get("rights", "unstated")).replace("|", "\\|")
            basis = " ".join(str(w.get("rights_basis", "")).split()).replace("|", "\\|")
            lines.append(f"| `{wid}` | {printed} | `{attests}` | `{rights}` | {basis} |")
        lines.append("")

    return ("\n".join(lines).rstrip() + "\n").encode("utf-8")


def _render_published_act_readme(data: dict, line: dict, act_tool) -> str:
    """Honest per-slice README for `spincyc/acta-missalis` act branches."""
    vocab = act_tool.vocabulary_of(data)
    return (
        f"# {data['slice']}: {line['label']}\n\n"
        f"Part of the unified derived repository `{REPO_SLUG}` ({REPO_URL}).\n"
        "It is a replaceable build artifact generated from Triptych's tracked inventories\n"
        "under `src/sources/inventories/`:\n\n"
        + "".join(f"    {name}\n" for name in data.get("extends_chain", []))
        + "\nA commit is normally an ACT -- a promulgation, revision, reform, rubrical code\n"
        "or exemption -- and cites its instrument. A printing is normally NOT an act:\n"
        "printings are witnesses, under `witnesses/`, and hang beneath the history.\n\n"
        "THE ONE EXCEPTION DECLARES ITSELF. Where no act has been located for a missal\n"
        "that survives, the printing stands as a station and its commit subject begins\n"
        "`[printed]`. That is a WEAKER claim than every other commit here.\n\n"
        "READ THE TRUE HISTORICAL DATES FROM THE SUBJECT LINE, TRAILERS, OR STAMP − 10,000.\n"
        "Every commit subject begins with the act's true date (e.g. `1570-07-14`), which\n"
        "also rides in the `Act-date:` trailer and in `acts/`.\n\n"
        f"TIMESTAMP POLICY (`{TIMESTAMP_POLICY}`):\n"
        "Git rejects pre-1970 commit timestamps (`fsck --strict` reports `badDate`, and\n"
        "GitHub refuses negative Unix epochs on push). Every commit timestamp here is\n"
        f"therefore the true promulgation/event date shifted forward by +{YEAR_SHIFT:,} years\n"
        "(exactly 25 Gregorian 400-year cycles, preserving exact month, day, leap day,\n"
        "and weekday: `1570-07-14` -> `11570-07-14`, `1962-06-23` -> `11962-06-23`,\n"
        "`1970-03-26` -> `11970-03-26`), with monotonic `+1s` tie-breaking along same-day\n"
        "parent edges.\n\n"
        + act_tool.readme_commit_graph()
        + "\n"
        + act_tool.readme_withholding(data, vocab)
        + "\n"
        + act_tool.readme_rights(data)
        + "\n"
        + act_tool.readme_no_git_level_movement()
        + f"\n{line['note'].strip()}\n"
    )


def _published_act_commit_message(act: dict, kinds: list[str], acts: dict[str, dict], slice_id: str, act_tool) -> str:
    raw = act_tool.commit_message(act, kinds, acts)
    lines = raw.splitlines()
    lines.extend([
        f"Slice: {slice_id}",
        f"Timestamp-policy: {TIMESTAMP_POLICY}",
        "Git-date-role: historical-date-plus-10000-years",
    ])
    return "\n".join(lines) + "\n"


def _year_prefix_from_text(value: object) -> str:
    if isinstance(value, str):
        found = YEAR_RE.search(value)
        if found:
            return found.group(1)
    return "undated"


def _reconstruction_year(payload: dict) -> int:
    hist = payload.get("historical_date")
    if isinstance(hist, dict) and isinstance(hist.get("start_year"), int):
        return hist["start_year"]
    for key in ("target_date", "witness_date"):
        val = payload.get(key)
        if isinstance(val, str):
            found = YEAR_RE.search(val)
            if found:
                return int(found.group(1))
    return 1


def _reconstruction_date_prefix(payload: dict) -> str:
    hist = payload.get("historical_date")
    if isinstance(hist, dict) and isinstance(hist.get("start_year"), int):
        start_y = hist["start_year"]
        end_y = hist.get("end_year")
        if isinstance(end_y, int) and end_y != start_y:
            return f"{start_y}-{end_y}"
        return str(start_y)
    return _year_prefix_from_text(payload.get("target_date") or payload.get("witness_date"))


def _render_main_readme(
    *,
    catalogue_payload: dict,
    git_repo: dict,
    act_slices: list[tuple[str, dict, dict[str, str], dict[str, str]]],
    versions_info: list[dict],
    reconstructions_info: list[dict],
    diff_pairs: list[dict],
    act_tool,
    skipped_text_sets: list[dict] | None = None,
    mass_plan: mass_history.Plan | None = None,
) -> bytes:
    act_main = eucharistic_history.PUBLISHED_ACT_BRANCHES["latin-missal"] if mass_plan is not None else "main"
    mass_main = act_main != "main"
    taxonomy = catalogue_payload.get("tradition_taxonomy") or {}
    stage_history = catalogue_payload.get("stage_history") or {}
    traditions = stage_history.get("traditions", [])
    stages = stage_history.get("stages", [])
    classified = taxonomy.get("traditions", {})

    # Count traditions, stages, and checked native editions per rite family & region.
    trad_by_rite: Counter[str] = Counter()
    trad_by_region: Counter[str] = Counter()
    for trad in traditions:
        cls = classified.get(trad["id"]) or {}
        if cls.get("rite_family"):
            trad_by_rite[cls["rite_family"]] += 1
        if cls.get("region"):
            trad_by_region[cls["region"]] += 1

    stages_by_rite: Counter[str] = Counter()
    stages_by_region: Counter[str] = Counter()
    for st in stages:
        cls = classified.get(st["tradition_id"]) or {}
        if cls.get("rite_family"):
            stages_by_rite[cls["rite_family"]] += 1
        if cls.get("region"):
            stages_by_region[cls["region"]] += 1

    editions_by_rite: Counter[str] = Counter()
    for v in versions_info:
        editions_by_rite[v["rite_family"]] += 1

    version_ids_present = {v["id"] for v in versions_info}
    lineage_branches = git_repo.get("lineage_branches", {})

    lines: list[str] = [
        "# Acta Missalis — Catholic Eucharistic Liturgical History in Git",
        "",
        f"**Repository:** [`{REPO_SLUG}`]({REPO_URL})  ",
        f"**Interactive Web Reader:** [Triptych Missal Timeline]({INTERACTIVE_WEB_URL}) "
        f"(canonical site: [`mystago.gy/history/`]({CANONICAL_SITE_URL}))  ",
        "**Canonical Source Repository:** [`spincyc/triptych`](https://github.com/spincyc/triptych)",
        "",
        "`spincyc/acta-missalis` is a **derived, replaceable parallel Git repository** built",
        "mechanically by `tools/act-history publish-repo` from Triptych's tracked inventories and",
        "checked original-language witnesses. It brings together the normative act histories of",
        "the Latin Missal and Eastern Catholic liturgies, independently collated public-domain",
        "liturgical texts across Catholic Western and Eastern rites, verified edition-lineage",
        "chains, and the full chronological book-state atlas — in a form natively inspectable",
        "with `git log`, `git diff`, and `git merge-base`.",
        "",
        "> **Replaceable Build Artifact:** Every commit in this repository is regenerated",
        "> deterministically from `spincyc/triptych` (`src/sources/inventories/`). Corrections",
        "> replace this derived repository in full by force-push under written replaceability",
        "> authority recorded in `spincyc/triptych:PROJECT-WORK.md` (2026-12-03). The canonical",
        "> record of work is `spincyc/triptych`, where non-rewrite history discipline applies",
        "> undiminished.",
        "",
        *(mass_plan.guide(main=mass_main) if mass_plan is not None else []),
        "## At a Glance",
        "",
        f"- **Mapped Liturgical Traditions:** {len(traditions)} across {len(taxonomy.get('rite_families', []))} rite families and {len(taxonomy.get('regions', []))} geographic regions",
        f"- **Chronological Book Stages:** {len(stages)} stages in {len(stage_history.get('dossiers', []))} dossiers (`{ATLAS_BRANCH}:atlas/stages/`)",
        f"- **Checked Original-Language Native Editions:** {len(versions_info)} (`version/*`, `witness/*`, and `{ATLAS_BRANCH}:editions/`)",
        f"- **Evidence-Backed Multi-Commit Lineage Chains:** {len(lineage_branches)} (`lineage/*`)",
        f"- **Bounded Reconstructions & Text Sets:** {len(reconstructions_info)} (`reconstruction/*`)",
        f"- **Normative & Printed Act Stations:** {sum(len(d.get('acts', [])) for _, d, _, _ in act_slices)} across {len(act_slices)} liturgical slices (`{act_main}`, "
        + ", ".join(f"`acts/{sid}/*`" for sid, _, _, _ in act_slices)
        + ")",
        f"- **Bounded Witness Comparisons:** {len(catalogue_payload.get('comparisons', []))} (`{ATLAS_BRANCH}:atlas/comparisons.json`)",
        f"- **Cross-Tradition Research Relationships:** {len(catalogue_payload.get('relationships', []))} (`{ATLAS_BRANCH}:atlas/relationships.json`)",
        "",
        "## Rite Families (10)",
        "",
        "| Rite Family | Slug | Mapped Traditions | Documented Stages | Checked Native Editions |",
        "| --- | --- | ---: | ---: | ---: |",
    ]
    for rf in taxonomy.get("rite_families", []):
        rid = rf["id"]
        lines.append(
            f"| {rf['label']} | `{rid}` | {trad_by_rite[rid]} | {stages_by_rite[rid]} | {editions_by_rite[rid]} |"
        )

    lines.extend([
        "",
        "## Geographic Regions (11)",
        "",
        "| Region | Slug | Mapped Traditions | Documented Stages |",
        "| --- | --- | ---: | ---: |",
    ])
    for reg in taxonomy.get("regions", []):
        gid = reg["id"]
        lines.append(
            f"| {reg['label']} | `{gid}` | {trad_by_region[gid]} | {stages_by_region[gid]} |"
        )

    # Derive `main` and slice counts/spans dynamically from `act_slices` so fixtures and future acts never drift.
    slice_by_id = {sid: (sdata, btips) for sid, sdata, btips, _ in act_slices}
    main_act_summary = "promulgated Roman Missal act-history DAG"
    if "latin-missal" in slice_by_id:
        lm_data, lm_tips = slice_by_id["latin-missal"]
        lm_acts_by_id = {a["id"]: a for a in lm_data.get("acts", [])}
        lm_typica = [a for a in lm_data.get("acts", []) if a.get("line") == "typica"]
        # Count commits reachable from the `typica` head (exact `main` history).
        main_reachable: set[str] = set()
        if "typica" in lm_tips:
            stack = [lm_tips["typica"]]
            while stack:
                cur = stack.pop()
                if cur in main_reachable or cur not in lm_acts_by_id:
                    continue
                main_reachable.add(cur)
                stack.extend(lm_acts_by_id[cur].get("parents", []))
        if main_reachable:
            main_dates = sorted(str(lm_acts_by_id[aid]["date"]) for aid in main_reachable)
            side_count = len(lm_typica) - len(main_reachable)
            side_note = f" + {side_count} interim/sibling `typica--*` branch stations" if side_count > 0 else ""
            main_act_summary = (
                f"Promulgated Roman Missal act-history DAG ({len(main_reachable)} individual promulgation commits "
                f"on `{act_main}`, {main_dates[0][:4]}–{main_dates[-1][:4]}{side_note}"
                + ("; exact alias `acts/latin-missal/typica`)" if not mass_main else ")")
            )
        elif lm_typica:
            lm_dates = sorted(str(a["date"]) for a in lm_typica)
            main_act_summary = (
                f"Promulgated Roman Missal act-history DAG ({len(lm_typica)} individual promulgation commits, "
                f"{lm_dates[0][:4]}–{lm_dates[-1][:4]}; exact alias `acts/latin-missal/typica`)"
            )
    lm_slice_desc = "Latin Missal act-history DAG (parallel uses and post-1970 `usus-antiquior` remain parallel per Rule 2)"
    if "latin-missal" in slice_by_id:
        lm_data, _ = slice_by_id["latin-missal"]
        lm_acts = lm_data.get("acts", [])
        lm_lines = lm_data.get("lines", [])
        if lm_acts:
            lm_all_dates = sorted(str(a["date"]) for a in lm_acts)
            lm_slice_desc = (
                f"Latin Missal act-history DAG ({len(lm_acts)} stations across {len(lm_lines)} lines, "
                f"{lm_all_dates[0][:4]}–{lm_all_dates[-1][:4]}; parallel uses and post-1970 `usus-antiquior` remain parallel per Rule 2)"
            )
    el_slice_desc = None
    if "eastern-liturgies" in slice_by_id:
        el_data, _ = slice_by_id["eastern-liturgies"]
        el_acts = el_data.get("acts", [])
        el_lines = el_data.get("lines", [])
        if el_acts:
            el_all_dates = sorted(str(a["date"]) for a in el_acts)
            el_slice_desc = (
                f"Eastern Catholic liturgical act-history DAG ({len(el_acts)} stations across {len(el_lines)} "
                f"Byzantine, Alexandrian, Armenian, West Syriac, and East Syriac lines, "
                f"{el_all_dates[0][:4]}–{el_all_dates[-1][:4]}; canonical unions and erections distinguished from altar-book revisions)"
            )
    hw_slice_desc = "Roman Holy Week act-history tracer"
    if "roman-holy-week" in slice_by_id:
        hw_data, _ = slice_by_id["roman-holy-week"]
        hw_acts = hw_data.get("acts", [])
        hw_lines = hw_data.get("lines", [])
        if hw_acts:
            hw_all_dates = sorted(str(a["date"]) for a in hw_acts)
            hw_slice_desc = (
                f"Roman Holy Week act-history tracer ({len(hw_acts)} stations across {len(hw_lines)} lines, "
                f"{hw_all_dates[0][:4]}–{hw_all_dates[-1][:4]})"
            )

    slice_tag_names = ", ".join(f"`{sid}`" for sid, _, _, _ in act_slices)
    layout_rows = [
        "",
        "## Repository Layout & Branch Guide",
        "",
        "| Ref / Path | Contents |",
        "| --- | --- |",
        *([f"| `main` (default `HEAD`) | {main_act_summary}, carrying this guide (`README.md`), `LICENSE`, and `THIRD_PARTY.md` identically on every commit so diffs stay purely liturgical |"]
          if not mass_main else [
              "| `main` (default `HEAD`) | The text of the Roman Mass from 1570: one commit for each act that changed it. The same commits as `mass/roman` |",
              f"| `acts/latin-missal/typica` | {main_act_summary} |",
          ]),
        *(["| `mass/<use>` & `mass/<use>/<state>` (tags) | The text of the Mass in each use, one commit for each state that changed it, in one comparison form: a line that differs is a word, a rubric or a place that differs |"]
          if mass_plan is not None else []),
        f"| [`{ATLAS_BRANCH}`]({REPO_URL}/tree/{ATLAS_BRANCH}) | Chronological stage atlas (`atlas/`) and browseable checked original-language texts (`editions/<rite-family>/<id>/`) |",
        f"| `acts/latin-missal/<line>` | {lm_slice_desc} |",
    ]
    if el_slice_desc:
        layout_rows.append(f"| `acts/eastern-liturgies/<line>` | {el_slice_desc} |")
    layout_rows.extend([
        f"| `acts/roman-holy-week/<line>` | {hw_slice_desc} |",
        "| `typica`, `exempt-uses` | Compatibility aliases pointing to `acts/roman-holy-week/{typica,exempt-uses}` |",
        f"| `act/<slice>/<act-id>` (tags) | Per-act tags across {slice_tag_names} |",
        "| `lineage/<chain-id>` | Evidence-backed multi-commit lineage chain tips (`git log --stat -p lineage/<chain-id>`) |",
        "| `version/<id>` & `witness/<id>` (tags) | Independently collated native-text witnesses; Git parents exist only where an independently verified `eucharistic-text-parentage` receipt authorizes them |",
        "| `reconstruction/<id>` | Isolated-root branches for every bounded text set and native constituent |",
        "",
    ])
    lines.extend(layout_rows)

    # Evidence-backed lineage chains section
    lines.append("## Evidence-Backed Lineage Chains (`lineage/*`)")
    lines.append("")
    if lineage_branches:
        lines.append(
            "Every Git parent edge below is authorized by an independently reviewed, hash-pinned "
            "`eucharistic-text-parentage` receipt (`text_inheritance: false`; each commit "
            "materializes its own checked witness text)."
        )
        lines.append("")
        lines.append("| Lineage Branch | Rite Family | Verified Chain | Explore History |")
        lines.append("| --- | --- | --- | --- |")
        for cid, info in sorted(lineage_branches.items()):
            chain_str = " → ".join(f"`{vid}`" for vid in info["versions"])
            lines.append(
                f"| [`lineage/{cid}`]({REPO_URL}/tree/lineage/{cid}) | `{info['rite_family']}` | "
                f"{chain_str} | `git log --stat -p lineage/{cid}` |"
            )
    else:
        lines.append("No multi-commit lineage chains are currently configured.")
    lines.append("")

    # Ready-to-run visual git diff examples (only emit pairs whose branches exist!)
    lines.extend([
        "## Ready-to-Run `git diff --word-diff=color` Examples",
        "",
        "Clone this repository and run word-level diffs directly across centuries, rites, and regions:",
        "",
        "```bash",
        f"git clone {REPO_URL}.git",
        "cd acta-missalis",
        "git config gc.writeCommitGraph false  # required before git gc (+10,000-year dates)",
        "```",
        "",
    ])

    curated_candidates: list[tuple[str, str, str]] = [
        ("Roman Canon evolution (Paris 1481 → Rome 1570 → Rome 1604 → Rome 1635)",
         "version/paris-1481-canon-missae", "version/roman-1570-canon-missae"),
        ("Roman Canon post-Tridentine revisions (1570 → 1604)",
         "version/roman-1570-canon-missae", "version/roman-1604-canon-missae"),
        ("Roman Canon Clement VIII to Urban VIII (1604 → 1635)",
         "version/roman-1604-canon-missae", "version/roman-1635-canon-missae"),
        ("Dominican Rite Canon across sixteenth/seventeenth-century revisions (1550 → 1604)",
         "version/dominican-1550-canon", "version/dominican-1604-canon"),
        ("Cistercian Rite Canon comparison (Paris 1606 vs Paris 1657)",
         "version/cistercian-1606-canon", "version/cistercian-1657-canon"),
        ("Hispano-Mozarabic Benedictio panis (Toledo 1500 → Rome 1755, verified lineage)",
         "version/mozarabic-1500-benedictio-panis", "version/mozarabic-1755-benedictio-panis"),
        ("Hispano-Mozarabic Ordo Missae (Toledo 1500 → Rome 1755 → Toledo 1804)",
         "version/mozarabic-1500-ordo-missae", "version/mozarabic-1804-ordo-missae"),
        ("Byzantine Greek Anaphora of St. John Chrysostom (Rome 1754 vs Rome 1873)",
         "version/byzantine-1754-chrysostom-anaphora", "version/byzantine-1873-chrysostom-anaphora"),
        ("Armenian Badarak Anaphora (1642 vs Venice 1823)",
         "version/armenian-1642-badarak-anaphora", "version/armenian-1823-badarak-anaphora"),
        ("East Syriac / Chaldean Anaphora of Addai & Mari (Rome 1767 vs Mosul 1901)",
         "version/chaldean-1767-addai-mari", "version/chaldean-1901-addai-mari"),
        ("East Syriac cross-regional: Chaldean 1901 vs Syro-Malabar Puttenpalli 1906",
         "version/chaldean-1901-addai-mari", "version/syro-malabar-1906-addai-mari"),
        ("Maronite Anaphora (Rome 1594 vs Beirut 1908)",
         "version/maronite-1594-anaphora", "version/maronite-1908-anaphora"),
        ("West Syriac Catholic Anaphora (Rome 1843 vs Sharfeh 1922)",
         "version/syriac-1843-anaphora", "version/syriac-1922-anaphora"),
        ("Early Western Latin Canon: Gregorian Hadrianum vs Stowe Missal",
         "version/gregorian-wilson-1915-canon-missae", "version/stowe-warner-1915-canon-missae"),
        ("Iberian pre-Tridentine Canon: Tarazona 1500 vs Rome 1570",
         "version/tarazona-1500-canon-missae", "version/roman-1570-canon-missae"),
    ]
    lines.append("```bash")
    for label, left_ref, right_ref in curated_candidates:
        left_id = left_ref.removeprefix("version/")
        right_id = right_ref.removeprefix("version/")
        if left_id in version_ids_present and right_id in version_ids_present:
            lines.append(f"# {label}")
            lines.append(f"git diff --word-diff=color {left_ref} {right_ref} -- text/")
            lines.append("")
    lines.extend([
        "# Walk verified multi-commit lineage chains:",
        *(f"git log --stat -p lineage/{cid}" for cid in sorted(lineage_branches)),
        "",
        f"# Inspect promulgated Roman Missal history on `{act_main}`, divergence with `usus-antiquior`, and 1955 Holy Week rename detection:",
        f"git log --oneline --graph {act_main} acts/latin-missal/usus-antiquior",
        "git show -M act/latin-missal/maxima-redemptionis-1955",
        f"git merge-base {act_main} acts/latin-missal/usus-antiquior",
        "```",
        "",
    ])

    # Checked native text editions directory
    lines.extend([
        f"## Checked Original-Language Native Editions (`version/*` & `{ATLAS_BRANCH}:editions/`)",
        "",
        f"| Version ID | Rite Family | Historical Date | Languages | Units | Verified Parents | Browse on `{ATLAS_BRANCH}` |",
        "| --- | --- | --- | --- | ---: | --- | --- |",
    ])
    for v in sorted(versions_info, key=lambda item: (item["rite_family"], item["start_year"], item["id"])):
        langs = ", ".join(sorted(v["languages"]))
        parents_str = ", ".join(f"`{p}`" for p in v["parents"]) if v["parents"] else "_isolated root_"
        lines.append(
            f"| [`{v['id']}`]({REPO_URL}/tree/version/{v['id']}) | `{v['rite_family']}` | "
            f"{v['date_label']} | `{langs}` | {v['unit_count']} | {parents_str} | "
            f"[`{v['browse_path']}`]({REPO_URL}/tree/{ATLAS_BRANCH}/{v['browse_path']}/README.md) |"
        )
    lines.append("")

    # Act-history lines directory
    lines.append("## Act-History Lines (`acts/*`)")
    lines.append("")
    for slice_id, data, branch_tips, _ in act_slices:
        line_labels = {row["id"]: row.get("label", row["id"]) for row in data.get("lines", [])}
        acts_by_id = {row["id"]: row for row in data.get("acts", [])}
        lines.append(f"### Slice `{slice_id}` ({len(data.get('acts', []))} stations, {len(branch_tips)} branch refs)")
        lines.append("")
        lines.append("| Branch | Line | Tip Act | Tip Date |")
        lines.append("| --- | --- | --- | --- |")
        for ref_suffix, tip_act_id in sorted(branch_tips.items()):
            act = acts_by_id[tip_act_id]
            base_line = act["line"]
            label = str(line_labels.get(base_line, base_line)).replace("|", "\\|")
            lines.append(
                f"| `acts/{slice_id}/{ref_suffix}` | {label} | `{tip_act_id}` | `{act['date']}` |"
            )
        lines.append("")

    # Bounded reconstructions directory
    non_native_recons = [r for r in reconstructions_info if r["id"] not in version_ids_present]
    if non_native_recons:
        lines.extend([
            "## Bounded Reconstructions (`reconstruction/*`)",
            "",
            "In addition to isolated-root `reconstruction/<id>` mirrors for every native edition above,",
            "the following bounded reconstructions from checked passages and calendars are emitted as",
            "isolated roots:",
            "",
            "| Branch | Title | Units | Scope Status |",
            "| --- | --- | ---: | --- |",
        ])
        for r in sorted(non_native_recons, key=lambda item: item["id"]):
            title = str(r["title"]).replace("|", "\\|")
            lines.append(
                f"| `reconstruction/{r['id']}` | {title} | {r['unit_count']} | `{r['scope_status']}` |"
            )
        lines.append("")

    if skipped_text_sets:
        lines.extend([
            "### Excluded Non-Native Text Sets (Upstream Provenance Gate)",
            "",
            "Zero bytes and no branch were emitted for the following non-native text set(s)",
            "because the upstream text adapter refused an uncollated editorial-label provenance",
            "entry:",
            "",
        ])
        for item in skipped_text_sets:
            lines.append(
                f"- `{item['id']}` (adapter `{item['adapter']}`): `{item['reason']}`"
            )
        lines.append("")

    # Timestamp policy section
    lines.extend([
        f"## Timestamp Policy (`{TIMESTAMP_POLICY}` — +10,000-Year Shift)",
        "",
        "True historical promulgation and event dates lead every commit subject (`1570-07-14  ...`,",
        "`1481  [witness] ...`) and are recorded verbatim in commit trailers (`Act-date:`,",
        "`Historical-date-label:`, `Historical-date-start:`, `Historical-date-end:`,",
        "`Historical-date-role:`) and inside the tree (`acts/`, `reconstruction.json`).",
        "",
        "Git stores commit timestamps as unsigned Unix seconds since `1970-01-01T00:00:00Z`;",
        "negative pre-1970 timestamps fail `git fsck --strict` (`badDate`), print empty under every",
        "`git log` date format, and are rejected by GitHub on push. Every commit timestamp here is",
        f"therefore shifted forward by **+{YEAR_SHIFT:,} years** (exactly 25 Gregorian 400-year",
        "cycles), preserving exact month, day, leap day, and weekday so the true year is always",
        "the displayed year minus 10,000:",
        "",
        "```text",
        "1570-07-14 -> 11570-07-14 12:00:00 +0000",
        "1962-06-23 -> 11962-06-23 12:00:00 +0000",
        "1970-03-26 -> 11970-03-26 12:00:00 +0000",
        "```",
        "",
        "(with monotonic `+1s` tie-breaking along same-day parent edges).",
        "",
        "### Commit-Graph & `git gc` Warning",
        "",
        act_tool.readme_commit_graph().strip(),
        "",
    ])

    # Rights & withholding accounting section (dynamically counted!)
    lines.extend([
        "## Rights & Withholding Accounting",
        "",
        "See [`LICENSE`](LICENSE) and [`THIRD_PARTY.md`](THIRD_PARTY.md) for the complete license",
        "boundary and witness-by-witness rights ledger.",
        "",
        "- **Code of Canon Law (`code-of-canon-law`) is excluded** from this liturgical repository.",
        f"- **Checked text sets & native editions:** {len(reconstructions_info)} text sets "
        f"({len(versions_info)} native editions), 100% verified `public-git` / US public domain via `verify_adapter()`.",
        "- **Act-history withholding counts (computed from source rows):**",
    ])
    for slice_id, data, _, _ in act_slices:
        vocab = act_tool.vocabulary_of(data)
        tally = [row for row in act_tool.withheld_tally(data) if row[2]]
        parts = ", ".join(f"{held} of {total} {tbl}" for tbl, held, total in tally)
        reasons = act_tool.withheld_reasons(data)
        non_pd = [
            f"`{w['id']}` (`{w.get('rights')}`, attests `{w.get('attests')}`)"
            for w in sorted(data.get("witnesses", []), key=lambda item: str(item.get("id")))
            if str(w.get("rights")) != "public-domain"
        ]
        lines.append(f"  - **`{slice_id}`**: {parts}.")
        if reasons:
            for reason in reasons:
                lines.append(f"    - Stated withholding reason (`[{vocab.withheld_label}: ...]`): _{' '.join(reason.split())}_")
        else:
            lines.append("    - Nothing in this slice's units or departures is withheld.")
        if non_pd:
            lines.append(f"    - Witnesses not recorded `public-domain` (contribute no withheld text): {', '.join(non_pd)}.")

    lines.extend([
        "",
        "## No Git-Level Movement Between Repositories (Bidirectional)",
        "",
        act_tool.readme_no_git_level_movement().strip(),
        "",
    ])

    return ("\n".join(lines).rstrip() + "\n").encode("utf-8")


def _stream_commit(
    stream: bytearray,
    *,
    ref: str,
    mark: int | None,
    identity: str,
    timestamp: int,
    message: bytes,
    parents: list[int],
    files: dict[str, bytes],
) -> None:
    stream.extend(f"commit {ref}\n".encode("utf-8"))
    if mark is not None:
        stream.extend(f"mark :{mark}\n".encode("utf-8"))
    stream.extend(f"author {identity} {timestamp} +0000\n".encode("utf-8"))
    stream.extend(f"committer {identity} {timestamp} +0000\n".encode("utf-8"))
    stream.extend(f"data {len(message)}\n".encode("utf-8"))
    stream.extend(message)
    stream.extend(b"\n")
    for idx, parent_mark in enumerate(parents):
        verb = "from" if idx == 0 else "merge"
        stream.extend(f"{verb} :{parent_mark}\n".encode("utf-8"))
    stream.extend(b"deleteall\n")
    for name, body in sorted(files.items()):
        stream.extend(f"M 100644 inline {name}\n".encode("utf-8"))
        stream.extend(f"data {len(body)}\n".encode("utf-8"))
        stream.extend(body)
        stream.extend(b"\n")
    stream.extend(b"\n")


def _all_blobs(repo: Path) -> dict[str, bytes]:
    """Every blob in one `cat-file` process instead of one process each."""
    listed = _git(repo, "cat-file", "--batch-all-objects", "--batch-check=%(objecttype) %(objectname)").decode().splitlines()
    wanted = [line.split()[1] for line in listed if line.startswith("blob ")]
    raw = _git(repo, "cat-file", "--batch", input=("\n".join(wanted) + "\n").encode()) if wanted else b""
    blobs: dict[str, bytes] = {}
    at = 0
    while at < len(raw):
        end = raw.index(b"\n", at)
        oid, _, size = raw[at:end].decode().split()
        blobs[oid] = raw[end + 1:end + 1 + int(size)]
        at = end + 2 + int(size)
    return blobs


def _forbidden_global_marker(path: str, text: str) -> str | None:
    """Distinguish a WordPress upload URL in a source citation from a home directory."""
    for name, pattern in FORBIDDEN_GLOBAL_PATTERNS:
        if not pattern.search(text):
            continue
        if name == "machine-home-path" and path.startswith("atlas/stages/") and path.endswith(".json"):
            # Only the matched URL prefix is web routing. Keep checking all
            # other paths, including any in the rest of the same URL.
            uploads = {
                match.span(1) for match in re.finditer(
                    r'"url"\s*:\s*"https://(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}(/home/wp-content/)uploads/',
                    text)
            }
            if all(match.span() in uploads for match in pattern.finditer(text)):
                continue
        return name
    return None


def _scan_staged_repository(
    repo: Path,
    allowed_text_hashes: set[str],
    act_tool,
) -> dict:
    """Fail-closed scan of EVERY branch root and reachable blob in the staged repo."""
    refs_raw = _git(repo, "for-each-ref", "--format=%(refname) %(objectname)").decode("utf-8")
    ref_map: dict[str, str] = {}
    for line in refs_raw.splitlines():
        if not line.strip():
            continue
        refname, oid = line.split(" ", 1)
        ref_map[refname] = oid

    branch_refs = sorted(ref for ref in ref_map if ref.startswith("refs/heads/"))
    if "refs/heads/main" not in ref_map:
        raise PublishRepoError("staged repository is missing default branch refs/heads/main")
    if f"refs/heads/{ATLAS_BRANCH}" not in ref_map:
        raise PublishRepoError(f"staged repository is missing atlas branch refs/heads/{ATLAS_BRANCH}")

    # 1. Verify LICENSE and THIRD_PARTY.md exist at root of EVERY branch tip.
    for ref in branch_refs:
        top_entries = {
            row.split("\t", 1)[1]
            for row in _git(repo, "ls-tree", ref).decode("utf-8").splitlines()
            if "\t" in row
        }
        for required in ("LICENSE", "THIRD_PARTY.md"):
            if required not in top_entries:
                raise PublishRepoError(f"branch {ref} is missing required root file {required}")

    # 2. Inspect EVERY distinct (blob_oid, path, ref_kind) across all commits.
    checked_blobs = _all_blobs(repo)
    subjects = dict(
        line.split(" ", 1) for line in _git(repo, "log", "--all", "--format=%H %s").decode("utf-8", errors="replace").splitlines()
        if " " in line
    )
    # `mass/*` text is proved against its own plan by `mass_history.scan`.
    mass_commits = set(_git(
        repo, "rev-list", "--ignore-missing", "--glob=refs/heads/mass/", "--glob=refs/tags/mass/"
    ).decode("utf-8").split()) if any(ref.startswith("refs/heads/mass/") for ref in ref_map) else set()
    text_blobs_checked = 0
    act_unit_blobs_checked = 0
    withheld_banners_verified = 0

    def read_blob(oid: str) -> bytes:
        return checked_blobs[oid]

    seen_commits: set[str] = set()
    commit_list = _git(repo, "rev-list", "--all").decode("utf-8").splitlines()
    for commit_oid in commit_list:
        if not commit_oid or commit_oid in seen_commits:
            continue
        seen_commits.add(commit_oid)
        subject = subjects.get(commit_oid, "").strip()
        is_act_commit = not (
            commit_oid in mass_commits
            or subject.startswith("Atlas:")
            or "[witness]" in subject
            or "[reconstruction]" in subject
        )
        tree_lines = _git(repo, "ls-tree", "-r", commit_oid).decode("utf-8").splitlines()
        for row in tree_lines:
            meta, path = row.split("\t", 1)
            oid = meta.split()[2]
            body = read_blob(oid)
            text = body.decode("utf-8", errors="replace")

            pattern_name = _forbidden_global_marker(path, text)
            if pattern_name:
                raise PublishRepoError(
                    f"zero-leak scan refused {commit_oid[:12]}:{path} (matched {pattern_name})"
                )

            # Text payload blobs under version/*, reconstruction/*, or atlas:editions/*/text/*
            if path.startswith("text/") or (path.startswith("editions/") and "/text/" in path):
                text_blobs_checked += 1
                sha = hashlib.sha256(body).hexdigest()
                if sha not in allowed_text_hashes:
                    raise PublishRepoError(
                        f"zero-leak scan refused unverified text blob {commit_oid[:12]}:{path} ({sha})"
                    )
                for pattern_name, pattern in FORBIDDEN_TEXT_PATTERNS:
                    if pattern.search(text):
                        raise PublishRepoError(
                            f"zero-leak scan refused text blob {commit_oid[:12]}:{path} (matched {pattern_name})"
                        )

            # Act-history liturgical unit files: verify no words appear under a withheld banner
            elif is_act_commit and path not in ("README.md", "LICENSE", "THIRD_PARTY.md") and not path.startswith(act_tool.RECORD_PREFIXES):
                act_unit_blobs_checked += 1
                if "[incipit withheld:" in text or "[text withheld:" in text:
                    withheld_banners_verified += 1
                    lines = text.splitlines()
                    # Line 0: unit name; Line 1: [incipit withheld: ...]; optional line 2: text established by: ...
                    trailing = [
                        ln.strip()
                        for ln in lines[2:]
                        if ln.strip() and not ln.strip().startswith("text established by:")
                    ]
                    if trailing:
                        raise PublishRepoError(
                            f"zero-leak scan found text beneath withheld banner in {commit_oid[:12]}:{path}"
                        )

    return {
        "commits_scanned": len(seen_commits),
        "unique_blobs_scanned": len(checked_blobs),
        "text_blobs_checked": text_blobs_checked,
        "act_unit_blobs_checked": act_unit_blobs_checked,
        "withheld_banners_verified": withheld_banners_verified,
        "branches_verified_license_and_third_party": len(branch_refs),
        "status": "clean",
    }


def verify_gc_and_commit_graph(repo: Path) -> dict:
    """Prove `git fsck --strict`, `gc.writeCommitGraph=false` GC, and chronological `--date-order`."""
    _git(repo, "fsck", "--strict")
    cfg_val = _git(repo, "config", "--get", "gc.writeCommitGraph").decode("utf-8").strip().lower()
    if cfg_val != "false":
        raise PublishRepoError(f"expected gc.writeCommitGraph=false on emitted repo, got {cfg_val!r}")
    _git(repo, "-c", "gc.writeCommitGraph=false", "gc", "--prune=now")
    _git(repo, "fsck", "--strict")

    # Confirm no 34-bit commit-graph file was written (which would wrap +10,000-year dates).
    cg_file = repo / "objects" / "info" / "commit-graph"
    cg_dir = repo / "objects" / "info" / "commit-graphs"
    commit_graph_present = cg_file.is_file() or (cg_dir.is_dir() and any(cg_dir.iterdir()))
    if commit_graph_present:
        raise PublishRepoError("gc verification failed: commit-graph was written despite gc.writeCommitGraph=false")

    def _check_date_order(refname: str) -> str:
        raw = _git(repo, "rev-list", "--date-order", "--format=%ct %s", refname).decode("utf-8").splitlines()
        rows = [line for idx, line in enumerate(raw) if idx % 2 == 1]
        if not rows:
            raise PublishRepoError(f"date-order traversal returned zero commits for {refname}")
        parsed: list[tuple[int, str]] = []
        for row in rows:
            ts_str, subj = row.split(" ", 1)
            parsed.append((int(ts_str), subj))
        for (earlier_ts, earlier_subj), (later_ts, later_subj) in zip(parsed, parsed[1:]):
            if earlier_ts < later_ts:
                raise PublishRepoError(
                    f"date-order traversal out of chronological order on {refname}: "
                    f"{earlier_subj!r} ({earlier_ts}) precedes {later_subj!r} ({later_ts})"
                )
        first_date, last_date = (re.split(r"  |: ", row[1], maxsplit=1)[0] for row in (parsed[0], parsed[-1]))
        return f"verified ({first_date} .. {last_date}, {len(parsed)} commits)"

    refs = _git(repo, "for-each-ref", "--format=%(refname)").decode("utf-8").splitlines()
    main_date_order_check = _check_date_order("refs/heads/main")
    if "refs/heads/acts/latin-missal/typica" in refs:
        _check_date_order("refs/heads/acts/latin-missal/typica")
    date_order_check = "skipped"
    if "refs/heads/acts/roman-holy-week/typica" in refs:
        subjects = _git(
            repo, "rev-list", "--date-order", "--format=%s", "refs/heads/acts/roman-holy-week/typica"
        ).decode("utf-8").splitlines()
        commit_subjects = [line for idx, line in enumerate(subjects) if idx % 2 == 1]
        if not commit_subjects or not commit_subjects[0].startswith("1962") or not commit_subjects[-1].startswith("1570"):
            raise PublishRepoError(
                f"date-order traversal broken after gc: first={commit_subjects[:1]} last={commit_subjects[-1:]}"
            )
        date_order_check = f"verified ({commit_subjects[0][:10]} .. {commit_subjects[-1][:10]})"

    pack_dir = repo / "objects" / "pack"
    pack_bytes = sum(p.stat().st_size for p in pack_dir.glob("*.pack")) if pack_dir.is_dir() else 0
    total_bytes = sum(p.stat().st_size for p in repo.rglob("*") if p.is_file())
    return {
        "fsck_before_gc": "clean",
        "gc_write_commit_graph": False,
        "gc_without_commit_graph": "clean",
        "commit_graph_present": commit_graph_present,
        "fsck_after_gc": "clean",
        "main_date_order_check": main_date_order_check,
        "date_order_check": date_order_check,
        "pack_bytes": pack_bytes,
        "total_bytes": total_bytes,
    }


def _repo_ref_snapshot(repo: Path) -> tuple[str, str]:
    head = _git(repo, "symbolic-ref", "HEAD").decode("utf-8").strip()
    refs = _git(repo, "for-each-ref", "--format=%(refname) %(objectname)").decode("utf-8")
    return head, refs


def _build_into_stage(
    *,
    source: Path,
    root: Path,
    stage: Path,
    act_tool,
    adapter_loader=None,
    supported_adapters=None,
    act_slice_specs: tuple[tuple[str, str], ...] | None = None,
) -> dict:
    root = root.resolve()
    data, routing_inputs = eucharistic_history.route(source, root)
    text_set_rows = data.get("text_sets", [])
    if not text_set_rows:
        raise PublishRepoError("no text_sets configured in routing inventory")

    # 1. Load & fail-closed verify liturgical act slices (excluding canon law).
    slice_specs = act_slice_specs if act_slice_specs is not None else PUBLISHED_ACT_SLICES
    loaded_slices: list[tuple[str, dict, list[str], dict, dict]] = []
    for slice_id, rel_path in slice_specs:
        slice_path = eucharistic_history.inside(root, rel_path)
        slice_data = act_tool.load(slice_path)
        order, states, kinds_used = _assert_act_slice_safe(slice_id, slice_data, act_tool)
        loaded_slices.append((slice_id, slice_data, order, states, kinds_used))

    # 2. Load & fail-closed verify all text sets and native-book versions.
    version_text_set_ids = {
        tv["text_set"]
        for tv in data.get("text_versions", [])
        if isinstance(tv, dict) and isinstance(tv.get("text_set"), str)
    }

    def _load_and_build_corpus() -> tuple[list, list, dict, list[dict]]:
        nonlocal adapter_loader, supported_adapters
        if adapter_loader is None:
            adapter_loader = eucharistic_texts.load_adapter
            supported_adapters = eucharistic_texts.adapter_ids(root)
        accepted = []
        skipped: list[dict] = []
        loaded_by_adapter: dict[str, dict] = {}
        for row in sorted(text_set_rows, key=lambda item: item["id"]):
            adapter = row.get("adapter")
            if adapter not in supported_adapters:
                raise PublishRepoError(f"unknown text adapter: {adapter!r}")
            try:
                payload = adapter_loader(adapter, root)
            except eucharistic_texts.AdapterError as exc:
                is_non_native = (
                    row["id"] not in version_text_set_ids
                    and not str(adapter).startswith(eucharistic_texts.NATIVE_BOOK_PREFIX)
                )
                if is_non_native and str(exc).startswith("Unsupported provenance relationship:"):
                    skipped.append({
                        "id": row["id"],
                        "adapter": str(adapter),
                        "reason": str(exc),
                    })
                    continue
                raise
            eucharistic_history.verify_adapter(payload, root)
            loaded_by_adapter[adapter] = payload
            inputs = {**routing_inputs, **{item["path"]: item for item in payload["inputs"]}}
            tree_files = eucharistic_history.reconstruction_tree(
                payload, row["id"], inputs, ventilator=act_tool.ventilate
            )
            accepted.append((row, payload, tree_files))
        versions = eucharistic_history._text_versions(data, accepted, root)

        def cached_binding_loader(adapter_id: str, _root: Path) -> dict:
            if adapter_id in loaded_by_adapter:
                return loaded_by_adapter[adapter_id]
            return adapter_loader(adapter_id, _root)

        cat = eucharistic_history.catalogue(
            source, root, act_loader=act_tool.load, binding_loader=cached_binding_loader
        )

        # Re-verify routing, adapter, and version inputs (TOCTOU guard).
        for expected in routing_inputs.values():
            if eucharistic_history.fingerprint(root, eucharistic_history.inside(root, expected["path"]))["sha256"] != expected["sha256"]:
                raise PublishRepoError(f"routing input changed during build: {expected['path']}")
        for _, payload, _ in accepted:
            eucharistic_history.verify_adapter(payload, root)
        for _, _, files, _ in versions:
            for expected in json.loads(files["inputs.json"]):
                if eucharistic_history.fingerprint(root, eucharistic_history.inside(root, expected["path"])) != expected:
                    raise PublishRepoError(f"version input changed during build: {expected['path']}")
        return accepted, versions, cat, skipped

    if adapter_loader is None:
        with eucharistic_texts.replay_library(root):
            accepted, versions, catalogue_payload, skipped_text_sets = _load_and_build_corpus()
    else:
        accepted, versions, catalogue_payload, skipped_text_sets = _load_and_build_corpus()

    skipped_ids = {item["id"] for item in skipped_text_sets}
    git_repo = dict(catalogue_payload["git_repository"])
    if skipped_ids:
        git_repo["reconstruction_branches"] = {
            k: v
            for k, v in git_repo.get("reconstruction_branches", {}).items()
            if k not in skipped_ids
        }
    license_bytes = _render_license()
    third_party_bytes = _render_third_party(
        [(sid, sdata) for sid, sdata, _, _, _ in loaded_slices],
        accepted,
    )

    # Track every verified public-git text payload hash for the fail-closed post-import scan.
    allowed_text_hashes: set[str] = set()
    for _, _, files in accepted:
        for path, body in files.items():
            if path.startswith("text/"):
                allowed_text_hashes.add(hashlib.sha256(body).hexdigest())
    for _, _, files, _ in versions:
        for path, body in files.items():
            if path.startswith("text/"):
                allowed_text_hashes.add(hashlib.sha256(body).hexdigest())

    # 3. Precompute unified README metadata and initialize bare repo.
    version_branch_meta = git_repo.get("version_branches", {})
    pre_act_slice_summaries: list[tuple[str, dict, dict[str, str], dict[str, str]]] = []
    main_slice_id: str | None = None
    main_line_id: str = "typica"
    for slice_id, slice_data, order, _, _ in loaded_slices:
        acts = act_tool.indexed(slice_data.get("acts", []), "id", "acts")
        branch_tips: dict[str, str] = {}
        for line_id, heads in sorted(act_tool.line_heads(acts, order).items()):
            for idx, head_act_id in enumerate(heads):
                ref_suffix = line_id if idx == 0 else f"{line_id}--{head_act_id}"
                branch_tips[ref_suffix] = head_act_id
        pre_act_slice_summaries.append((slice_id, slice_data, branch_tips, {}))
        if slice_id == "latin-missal" and "typica" in branch_tips:
            main_slice_id = slice_id
            main_line_id = "typica"
    if main_slice_id is None:
        for slice_id, _, branch_tips, _ in pre_act_slice_summaries:
            if "typica" in branch_tips:
                main_slice_id = slice_id
                main_line_id = "typica"
                break
    if main_slice_id is None and pre_act_slice_summaries:
        main_slice_id, _, first_tips, _ = pre_act_slice_summaries[0]
        main_line_id = sorted(first_tips)[0]
    if main_slice_id is None:
        raise PublishRepoError("no liturgical act slice available to populate refs/heads/main")

    reconstructions_info: list[dict] = []
    for row, payload, _ in accepted:
        reconstructions_info.append({
            "id": row["id"],
            "title": payload.get("title") or row["id"],
            "unit_count": len(payload.get("units", [])),
            "scope_status": (payload.get("scope") or {}).get("status", "bounded"),
        })

    versions_info: list[dict] = []
    for row, payload, _, _ in versions:
        identifier = row["id"]
        event = payload["historical_date"]
        parent_ids = [parent["version_id"] for parent in row["parents"]]
        vmeta = version_branch_meta.get(identifier) or {}
        rite_family = vmeta.get("rite_family") or eucharistic_history._classify_tradition(
            {"id": identifier, "label": payload.get("title", identifier), "family": ""}
        )["rite_family"]
        browse_path = vmeta.get("browse_path") or f"editions/{rite_family}/{identifier}"
        versions_info.append({
            "id": identifier,
            "title": payload.get("title") or identifier,
            "rite_family": rite_family,
            "browse_path": browse_path,
            "start_year": event["start_year"],
            "end_year": event["end_year"],
            "date_label": event["label"],
            "languages": sorted({unit.get("language", "und") for unit in payload.get("units", [])}),
            "unit_count": len(payload.get("units", [])),
            "parents": parent_ids,
        })

    # How the Mass itself changed: planned from the same verified payloads.
    mass_plan: mass_history.Plan | None = None
    if (root / mass_history.INVENTORY).is_file():
        mass_plan = mass_history.make_plan(
            root,
            payloads={row["id"]: payload for row, payload, _, _ in versions},
            receipts={(row["id"], one["version_id"]): one["path"] for row, _, _, found in versions for one in found},
        )
        third_party_bytes += mass_plan.notices  # the act commits may carry the same text

    unified_readme_bytes = _render_main_readme(
        catalogue_payload=catalogue_payload,
        git_repo=git_repo,
        act_slices=pre_act_slice_summaries,
        versions_info=versions_info,
        reconstructions_info=reconstructions_info,
        diff_pairs=[],
        act_tool=act_tool,
        skipped_text_sets=skipped_text_sets,
        mass_plan=mass_plan,
    )
    # The site and this emitter read one constant, so their links cannot disagree.
    mass_main = mass_plan is not None and eucharistic_history.PUBLISHED_ACT_BRANCHES["latin-missal"] != "main"
    if mass_main:
        mass_plan.land(unified_readme_bytes)

    # Pass 1 fast-import: emit `main` (promulgated Roman Missal DAG), all act slices,
    # reconstructions, version branches, lineage chains, and tags.
    _git(stage, "init", "--bare", "--template=", "--object-format=sha1", "--initial-branch=main")
    # Disable local commit-graph writes because +10,000-year timestamps exceed Git's
    # 34-bit commit-graph date ceiling (year 2514); matches `tools/act-history emit`.
    _git(stage, "config", "gc.writeCommitGraph", "false")
    stream = bytearray()
    next_mark = 1
    max_ts = chronological_epoch(1, 1, 1)

    # --- 3a. Act-history slices ---
    act_tags_created: list[str] = []
    act_branches_created: list[str] = []
    compat_branches_created: list[str] = []

    for slice_id, slice_data, order, states, kinds_used in loaded_slices:
        acts = act_tool.indexed(slice_data.get("acts", []), "id", "acts")
        lines_map = act_tool.indexed(slice_data.get("lines", []), "id", "lines")
        identity = str(
            slice_data.get("identity")
            or DEFAULT_SLICE_IDENTITIES.get(slice_id)
            or act_tool.IDENTITY
        )
        act_marks: dict[str, int] = {}
        act_ts: dict[str, int] = {}
        # The checked text of the Mass goes with the act that made it, where the inventory says so.
        mass_text = mass_plan.on_acts(slice_id, {one: list(acts[one].get("parents", [])) for one in order}) if mass_plan else {}

        for act_id in order:
            act = acts[act_id]
            parent_ids = list(act.get("parents", []))
            parent_marks = [act_marks[pid] for pid in parent_ids]
            min_parent_ts = max((act_ts[pid] for pid in parent_ids), default=None)
            year, month, day = act_tool.date_parts(str(act["date"]))
            ts = chronological_epoch(year, month, day, min_ts=min_parent_ts)
            act_ts[act_id] = ts
            max_ts = max(max_ts, ts)

            raw_tree = states[act_id].tree()
            # Keep unified scholar's README byte-identical on every commit of `main`
            # so individual missal promulgations show zero README diff noise.
            if "README.md" in raw_tree:
                if not mass_main and slice_id == main_slice_id and act["line"] == main_line_id:
                    raw_tree["README.md"] = unified_readme_bytes.decode("utf-8")
                else:
                    root_line = lines_map[act["line"]]
                    raw_tree["README.md"] = _render_published_act_readme(slice_data, root_line, act_tool)
            tree_bytes: dict[str, bytes] = {
                path: body.encode("utf-8") for path, body in raw_tree.items()
            }
            tree_bytes["LICENSE"] = license_bytes
            tree_bytes["THIRD_PARTY.md"] = third_party_bytes
            text_files, text_notes = mass_text.get(act_id, ({}, []))
            if tree_bytes.keys() & text_files.keys():
                raise PublishRepoError(f"{act_id}: Mass text would overwrite {sorted(tree_bytes.keys() & text_files.keys())}")
            tree_bytes |= text_files

            mark = next_mark
            next_mark += 1
            act_marks[act_id] = mark
            msg = _published_act_commit_message(act, kinds_used[act_id], acts, slice_id, act_tool)
            msg = (msg + "".join(f"{note}\n" for note in text_notes)).encode("utf-8")
            _stream_commit(
                stream,
                ref=f"refs/tags/act/{slice_id}/{act_id}",
                mark=mark,
                identity=identity,
                timestamp=ts,
                message=msg,
                parents=parent_marks,
                files=tree_bytes,
            )
            act_tags_created.append(f"act/{slice_id}/{act_id}")

        # Emit branch heads for every line (and disconnected heads).
        branch_tips: dict[str, str] = {}
        for line_id, heads in sorted(act_tool.line_heads(acts, order).items()):
            for idx, head_act_id in enumerate(heads):
                ref_suffix = line_id if idx == 0 else f"{line_id}--{head_act_id}"
                branch_tips[ref_suffix] = head_act_id
                stream.extend(f"reset refs/heads/acts/{slice_id}/{ref_suffix}\nfrom :{act_marks[head_act_id]}\n\n".encode("utf-8"))
                act_branches_created.append(f"acts/{slice_id}/{ref_suffix}")

        # Point default branch `refs/heads/main` directly at the promulgated Roman Missal DAG tip.
        if not mass_main and slice_id == main_slice_id and main_line_id in branch_tips:
            main_tip_act_id = branch_tips[main_line_id]
            stream.extend(f"reset refs/heads/main\nfrom :{act_marks[main_tip_act_id]}\n\n".encode("utf-8"))

        # Legacy compatibility aliases for `roman-holy-week`.
        if slice_id == "roman-holy-week":
            for compat_name in ("typica", "exempt-uses"):
                if compat_name in branch_tips:
                    head_act_id = branch_tips[compat_name]
                    stream.extend(f"reset refs/heads/{compat_name}\nfrom :{act_marks[head_act_id]}\n\n".encode("utf-8"))
                    compat_branches_created.append(compat_name)

    # --- 3b. Bounded reconstruction branches (isolated roots for all text_sets) ---
    commit_graph_warning_md = "\n## Commit-Graph & `git gc` Warning\n\n" + act_tool.readme_commit_graph().strip() + "\n"
    for row, payload, files in accepted:
        identifier = row["id"]
        recon_year = _reconstruction_year(payload)
        ts = chronological_epoch(recon_year, 1, 1)
        max_ts = max(max_ts, ts)

        tree_bytes = dict(files)
        meta = json.loads(tree_bytes["reconstruction.json"])
        meta["git_timestamp"] = (
            f"{TIMESTAMP_POLICY}: historical year + {YEAR_SHIFT} (25 Gregorian 400-year cycles; "
            "true year = displayed year - 10,000; set gc.writeCommitGraph=false before git gc)"
        )
        tree_bytes["reconstruction.json"] = eucharistic_history.json_bytes(meta)
        recon_readme = tree_bytes["README.md"].decode("utf-8")
        recon_readme = recon_readme.replace(
            "The Git timestamp is a fixed synthetic value, not the target or extraction date.",
            f"The Git timestamp follows `{TIMESTAMP_POLICY}` (historical year + {YEAR_SHIFT:,}; true year = displayed year - 10,000).",
        ).replace(
            "The Git timestamp is synthetic 2000-01-01, never the historical event date.",
            f"The Git timestamp follows `{TIMESTAMP_POLICY}` (historical year + {YEAR_SHIFT:,}; true year = displayed year - 10,000).",
        )
        if "git config gc.writeCommitGraph false" not in recon_readme:
            recon_readme = recon_readme.rstrip() + "\n" + commit_graph_warning_md
        tree_bytes["README.md"] = recon_readme.encode("utf-8")
        tree_bytes["LICENSE"] = license_bytes
        tree_bytes["THIRD_PARTY.md"] = third_party_bytes

        date_prefix = _reconstruction_date_prefix(payload)
        title = payload.get("title") or identifier
        msg = (
            f"{date_prefix}  [reconstruction] {title}\n\n"
            f"Record-kind: reconstruction\n"
            f"Text-set: {identifier}\n"
            f"Target-date: {payload.get('target_date') or 'unestablished'}\n"
            f"Witness-date: {payload.get('witness_date') or 'not-a-single-witness'}\n"
            f"Reconstruction-review-date: {payload.get('reviewed_on') or 'unestablished'}\n"
            f"Timestamp-policy: {TIMESTAMP_POLICY}\n"
            f"Timestamp-shift: +{YEAR_SHIFT} years; git refuses a pre-1970 date\n"
            "Git-date-role: historical-date-plus-10000-years\n"
            "Historical-act-claimed: no\n"
        ).encode("utf-8")

        mark = next_mark
        next_mark += 1
        _stream_commit(
            stream,
            ref=f"refs/heads/reconstruction/{identifier}",
            mark=mark,
            identity=CORPUS_IDENTITY,
            timestamp=ts,
            message=msg,
            parents=[],
            files=tree_bytes,
        )

    # --- 3c. Native-text version branches, witness tags, and lineage chains ---
    version_marks: dict[str, int] = {}
    version_ts: dict[str, int] = {}
    editions_trees: dict[str, dict[str, bytes]] = {}
    versions_info_by_id = {v["id"]: v for v in versions_info}

    for row, payload, files, receipts in versions:
        identifier = row["id"]
        event = payload["historical_date"]
        parent_ids = [parent["version_id"] for parent in row["parents"]]
        parent_marks = [version_marks[pid] for pid in parent_ids]
        min_parent_ts = max((version_ts[pid] for pid in parent_ids), default=None)
        ts = chronological_epoch(event["start_year"], 1, 1, min_ts=min_parent_ts)
        version_ts[identifier] = ts
        max_ts = max(max_ts, ts)

        vinfo = versions_info_by_id[identifier]
        rite_family = vinfo["rite_family"]
        browse_path = vinfo["browse_path"]

        tree_bytes = dict(files)
        meta = json.loads(tree_bytes["reconstruction.json"])
        meta["git_timestamp"] = (
            f"{TIMESTAMP_POLICY}: historical year + {YEAR_SHIFT} (25 Gregorian 400-year cycles; "
            "true year = displayed year - 10,000; set gc.writeCommitGraph=false before git gc)"
        )
        meta["rite_family"] = rite_family
        tree_bytes["reconstruction.json"] = eucharistic_history.json_bytes(meta)

        readme_text = tree_bytes["README.md"].decode("utf-8")
        readme_text = readme_text.replace(
            "The Git timestamp is synthetic 2000-01-01, never the historical event date.",
            f"The Git timestamp follows `{TIMESTAMP_POLICY}` (historical year + {YEAR_SHIFT:,}; true year = displayed year - 10,000).",
        )
        if "git config gc.writeCommitGraph false" not in readme_text:
            readme_text = readme_text.rstrip() + "\n" + commit_graph_warning_md
        tree_bytes["README.md"] = readme_text.encode("utf-8")
        # Save edition copy for `atlas:editions/<rite-family>/<id>/` BEFORE adding root LICENSE/THIRD_PARTY.md
        editions_trees[browse_path] = dict(tree_bytes)

        tree_bytes["LICENSE"] = license_bytes
        tree_bytes["THIRD_PARTY.md"] = third_party_bytes

        date_tag = (
            f"{event['start_year']}"
            if event["start_year"] == event["end_year"]
            else f"{event['start_year']}-{event['end_year']}"
        )
        title = payload.get("title") or identifier
        parent_trailers = "".join(
            f"Parent-version: {receipt['version_id']} ({receipt['record']['kind']})\n"
            for receipt in receipts
        )
        msg = (
            f"{date_tag}  [witness] {title}\n\n"
            f"Record-kind: text-version\n"
            f"Version-id: {identifier}\n"
            f"Rite-family: {rite_family}\n"
            f"Historical-date-role: {event['kind']}\n"
            f"Historical-date-start: {event['start_year']}\n"
            f"Historical-date-end: {event['end_year']}\n"
            f"Historical-date-label: {event['label']}\n"
            f"{parent_trailers}"
            f"Timestamp-policy: {TIMESTAMP_POLICY}\n"
            f"Timestamp-shift: +{YEAR_SHIFT} years; git refuses a pre-1970 date\n"
            "Git-date-role: historical-date-plus-10000-years\n"
            "Historical-act-claimed: no\n"
            "Text-inheritance: no\n"
        ).encode("utf-8")

        mark = next_mark
        next_mark += 1
        version_marks[identifier] = mark
        _stream_commit(
            stream,
            ref=f"refs/heads/version/{identifier}",
            mark=mark,
            identity=CORPUS_IDENTITY,
            timestamp=ts,
            message=msg,
            parents=parent_marks,
            files=tree_bytes,
        )
        stream.extend(f"reset refs/tags/witness/{identifier}\nfrom :{mark}\n\n".encode("utf-8"))

    # Emit `lineage/<chain-id>` branch tips for every verified multi-commit chain.
    lineage_branches = git_repo.get("lineage_branches", {})
    for chain_id, info in sorted(lineage_branches.items()):
        tip = info["tip"]
        if tip in version_marks:
            stream.extend(f"reset refs/heads/lineage/{chain_id}\nfrom :{version_marks[tip]}\n\n".encode("utf-8"))

    # --- 3d. How the Mass changed: `mass/*`, and `main` as the Roman text ---
    if mass_plan is not None:
        next_mark, latest = mass_plan.emit(
            stream, next_mark, stream_commit=_stream_commit, epoch=chronological_epoch,
            main="refs/heads/main" if mass_main else None)
        max_ts = max(max_ts, latest)

    stream.extend(b"done\n")
    _git(stage, "fast-import", "--quiet", "--date-format=raw", input=bytes(stream))

    # Compute diff_pairs across version branches (matching corpus() semantics).
    diff_pairs: list[dict] = []
    v_paths = [
        (row["id"], {p for p in files if p.startswith("text/")}, {p["version_id"] for p in row["parents"]})
        for row, _, files, _ in versions
    ]
    for idx, (left_id, left_set, left_parents) in enumerate(v_paths):
        for right_id, right_set, right_parents in v_paths[idx + 1:]:
            shared = sorted(left_set & right_set)
            if not shared:
                continue
            is_parent = left_id in right_parents or right_id in left_parents
            a, b = (right_id, left_id) if right_id in left_parents else (left_id, right_id)
            diff_pairs.append({
                "left": f"version/{a}",
                "right": f"version/{b}",
                "shared_paths": len(shared),
                "verified_parent_edge": is_parent,
                "command": f"git diff --word-diff=color version/{a} version/{b} -- text/",
            })

    # Read exact commit SHAs of every branch/tag emitted in Pass 1 (including `main`)
    # so `atlas:atlas/manifest.json` pins them deterministically.
    pass1_refs: dict[str, str] = {}
    for line in _git(stage, "for-each-ref", "--format=%(refname) %(objectname)").decode("utf-8").splitlines():
        if line.strip():
            refname, oid = line.split(" ", 1)
            pass1_refs[refname] = oid

    main_commit_count = len([line for line in _git(stage, "rev-list", "refs/heads/main").decode("utf-8").splitlines() if line.strip()])

    # 4. Build dedicated `atlas` branch tree (README, LICENSE, THIRD_PARTY.md, atlas/*, editions/*).
    atlas_files: dict[str, bytes] = {
        "LICENSE": license_bytes,
        "THIRD_PARTY.md": third_party_bytes,
        "README.md": unified_readme_bytes,
    }

    # `atlas/stages/<dossier>.json`
    stage_dir = root / eucharistic_stages.DIRECTORY
    stage_dossier_files: list[str] = []
    if stage_dir.is_dir():
        for dossier_path in sorted(stage_dir.glob("*.json")):
            if dossier_path.is_file() and not dossier_path.is_symlink():
                doc = json.loads(dossier_path.read_text(encoding="utf-8"))
                rel_dest = f"atlas/stages/{dossier_path.name}"
                atlas_files[rel_dest] = eucharistic_history.json_bytes(doc)
                stage_dossier_files.append(rel_dest)

    # `atlas/taxonomy.json`
    taxonomy_payload = {
        "schema": "triptych-acta-missalis-taxonomy/v1",
        **(catalogue_payload.get("tradition_taxonomy") or {}),
    }
    atlas_files["atlas/taxonomy.json"] = eucharistic_history.json_bytes(taxonomy_payload)

    # `atlas/relationships.json`
    relationships_payload = {
        "schema": "triptych-acta-missalis-relationships/v1",
        "count": len(catalogue_payload.get("relationships", [])),
        "entity_count": len(catalogue_payload.get("relationship_entities", [])),
        "relationships": catalogue_payload.get("relationships", []),
        "entities": catalogue_payload.get("relationship_entities", []),
    }
    atlas_files["atlas/relationships.json"] = eucharistic_history.json_bytes(relationships_payload)

    # `atlas/comparisons.json`
    comparisons_payload = {
        "schema": "triptych-acta-missalis-comparisons/v1",
        "count": len(catalogue_payload.get("comparisons", [])),
        "comparisons": catalogue_payload.get("comparisons", []),
        "git_comparisons": git_repo.get("stage_comparisons", {}),
    }
    atlas_files["atlas/comparisons.json"] = eucharistic_history.json_bytes(comparisons_payload)

    # `atlas/manifest.json`
    stage_history = catalogue_payload.get("stage_history") or {}
    manifest_payload = {
        "schema": SCHEMA,
        "repository": {
            "slug": REPO_SLUG,
            "url": REPO_URL,
            "default_branch": DEFAULT_BRANCH,
            "atlas_branch": ATLAS_BRANCH,
            "interactive_web_url": INTERACTIVE_WEB_URL,
            "canonical_site_url": CANONICAL_SITE_URL,
            "timestamp_policy": TIMESTAMP_POLICY,
            "year_shift": YEAR_SHIFT,
        },
        "counts": {
            "main_commits": main_commit_count,
            "traditions": len(stage_history.get("traditions", [])),
            "stages": len(stage_history.get("stages", [])),
            "stage_dossiers": len(stage_dossier_files),
            "rite_families": len((catalogue_payload.get("tradition_taxonomy") or {}).get("rite_families", [])),
            "regions": len((catalogue_payload.get("tradition_taxonomy") or {}).get("regions", [])),
            "act_slices": len(loaded_slices),
            "act_stations": sum(len(sdata.get("acts", [])) for _, sdata, _, _, _ in loaded_slices),
            "act_branches": len(act_branches_created),
            "compat_branches": len(compat_branches_created),
            "act_tags": len(act_tags_created),
            "version_branches": len(versions_info),
            "witness_tags": len(versions_info),
            "lineage_branches": len(lineage_branches),
            "reconstruction_branches": len(reconstructions_info),
            "comparisons": len(catalogue_payload.get("comparisons", [])),
            "relationships": len(catalogue_payload.get("relationships", [])),
            "diff_pairs": len(diff_pairs),
            "mass_branches": len(mass_plan.branches) if mass_plan else 0,
            "mass_states": len(mass_plan.tags) if mass_plan else 0,
        },
        "mass_text": mass_history.summary(mass_plan) if mass_plan else None,
        "git_repository": git_repo,
        "skipped_text_sets": skipped_text_sets,
        "versions": sorted(versions_info, key=lambda item: item["id"]),
        "diff_pairs": diff_pairs,
        "stage_dossier_paths": stage_dossier_files,
        "refs": dict(sorted(pass1_refs.items())),
        "inputs": catalogue_payload.get("inputs", []),
    }
    atlas_files["atlas/manifest.json"] = eucharistic_history.json_bytes(manifest_payload)

    # `editions/<rite-family>/<version-id>/...`
    for browse_prefix, tree_files in sorted(editions_trees.items()):
        for rel_path, body in sorted(tree_files.items()):
            full_path = f"{browse_prefix}/{rel_path}"
            if full_path in atlas_files:
                raise PublishRepoError(f"path collision on {ATLAS_BRANCH} branch: {full_path}")
            atlas_files[full_path] = body

    # Pass 2 fast-import: commit `refs/heads/atlas` and keep `HEAD` pointed at `refs/heads/main`.
    atlas_ts = max_ts + 60
    atlas_msg = (
        f"Atlas: unified Eucharistic history ({len(versions_info)} native editions, "
        f"{len(stage_history.get('stages', []))} stages, "
        f"{sum(len(sdata.get('acts', [])) for _, sdata, _, _, _ in loaded_slices)} act stations)\n\n"
        f"Record-kind: atlas-index\n"
        f"Repository: {REPO_SLUG}\n"
        f"Timestamp-policy: {TIMESTAMP_POLICY}\n"
        f"Timestamp-shift: +{YEAR_SHIFT} years; git refuses a pre-1970 date\n"
        "Git-date-role: atlas-snapshot-after-latest-station\n"
    ).encode("utf-8")
    atlas_stream = bytearray()
    _stream_commit(
        atlas_stream,
        ref=f"refs/heads/{ATLAS_BRANCH}",
        mark=None,
        identity=ATLAS_IDENTITY,
        timestamp=atlas_ts,
        message=atlas_msg,
        parents=[],
        files=atlas_files,
    )
    atlas_stream.extend(b"done\n")
    _git(stage, "fast-import", "--quiet", "--date-format=raw", input=bytes(atlas_stream))
    _git(stage, "symbolic-ref", "HEAD", "refs/heads/main")

    # 5. Mandatory integrity and zero-leak verification BEFORE installing.
    _git(stage, "fsck", "--strict")
    leak_scan = _scan_staged_repository(stage, allowed_text_hashes, act_tool)
    if mass_plan is not None:
        leak_scan["mass_text"] = mass_history.scan(stage, mass_plan, _git)

    # Collect final ref counts and SHAs.
    final_head, final_refs_text = _repo_ref_snapshot(stage)
    final_refs = {}
    for line in final_refs_text.splitlines():
        if line.strip():
            refname, oid = line.split(" ", 1)
            final_refs[refname] = oid

    branch_count = sum(1 for ref in final_refs if ref.startswith("refs/heads/"))
    tag_count = sum(1 for ref in final_refs if ref.startswith("refs/tags/"))
    commit_count = len([line for line in _git(stage, "rev-list", "--all").decode("utf-8").splitlines() if line.strip()])

    return {
        "schema": SCHEMA,
        "repository": REPO_SLUG,
        "head": final_head,
        "atlas_branch": f"refs/heads/{ATLAS_BRANCH}",
        "timestamp_policy": TIMESTAMP_POLICY,
        "main_commits": main_commit_count,
        "ref_map_sha256": hashlib.sha256(final_refs_text.encode("utf-8")).hexdigest(),
        "branches": branch_count,
        "tags": tag_count,
        "commits": commit_count,
        "act_branches": len(act_branches_created),
        "compat_branches": len(compat_branches_created),
        "act_tags": len(act_tags_created),
        "version_branches": len(versions_info),
        "witness_tags": len(versions_info),
        "lineage_branches": sorted(lineage_branches.keys()),
        "mass_branches": sorted(mass_plan.branches) if mass_plan else [],
        "reconstruction_branches": len(reconstructions_info),
        "skipped_text_sets": skipped_text_sets,
        "editions_on_atlas": len(editions_trees),
        "stage_dossiers_on_atlas": len(stage_dossier_files),
        "leak_scan": leak_scan,
        "refs_text": final_refs_text,
    }


def _verify_determinism(
    *,
    primary_head: str,
    primary_refs_text: str,
    source: Path,
    root: Path,
    act_tool,
    adapter_loader=None,
    supported_adapters=None,
    act_slice_specs: tuple[tuple[str, str], ...] | None = None,
) -> dict:
    """Build twice independently under contrasting environments and prove byte-identical refs."""
    with tempfile.TemporaryDirectory(prefix="acta-missalis-det-") as tmpdir:
        tmp = Path(tmpdir)
        out_a = tmp / "build-a.git"
        out_b = tmp / "build-b.git"

        if adapter_loader is None and act_slice_specs is None:
            tool_script = str(root / "tools" / "act-history")
            specs = [
                ("UTC", "C", "1", out_a),
                ("Pacific/Kiritimati", "C", "42", out_b),
            ]
            procs = []
            for tz, lang, seed, target in specs:
                env = {
                    key: val
                    for key, val in os.environ.items()
                    if not key.startswith("GIT_")
                }
                env.update({
                    "TZ": tz,
                    "LANG": lang,
                    "LC_ALL": "C",
                    "PYTHONHASHSEED": seed,
                    "PYTHONDONTWRITEBYTECODE": "1",
                })
                proc = subprocess.Popen(
                    [
                        sys.executable,
                        tool_script,
                        "publish-repo",
                        "--source",
                        str(source),
                        "--out",
                        str(target),
                        "--json",
                    ],
                    cwd=root,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    env=env,
                )
                procs.append((tz, seed, proc))
            for tz, seed, proc in procs:
                stdout, stderr = proc.communicate()
                if proc.returncode != 0:
                    raise PublishRepoError(
                        f"determinism probe ({tz}, seed={seed}) failed: {stderr or stdout}"
                    )
        else:
            for target in (out_a, out_b):
                target.mkdir(parents=True, exist_ok=True)
                _build_into_stage(
                    source=source,
                    root=root,
                    stage=target,
                    act_tool=act_tool,
                    adapter_loader=adapter_loader,
                    supported_adapters=supported_adapters,
                    act_slice_specs=act_slice_specs,
                )

        head_a, refs_a = _repo_ref_snapshot(out_a)
        head_b, refs_b = _repo_ref_snapshot(out_b)
        if head_a != head_b or head_a != primary_head:
            raise PublishRepoError(f"HEAD nondeterminism: primary={primary_head} a={head_a} b={head_b}")
        if refs_a != refs_b or refs_a != primary_refs_text:
            raise PublishRepoError("ref-map nondeterminism detected across isolated builds")

    return {
        "deterministic": True,
        "builds_compared": 3,
        "head": primary_head,
        "ref_map_sha256": hashlib.sha256(primary_refs_text.encode("utf-8")).hexdigest(),
    }


def _push_derived_repo(
    repo: Path,
    push_url: str,
    *,
    confirm_replace: bool,
    dry_run: bool,
) -> dict:
    if not confirm_replace:
        raise PublishRepoError(
            "refusing to push without --confirm-replace-derived-repo "
            "(derived repositories are force-replaced in full)"
        )
    if not isinstance(push_url, str) or not push_url.strip():
        raise PublishRepoError("--push-url must be a non-empty Git remote URL or path")
    if FORBIDDEN_PUSH_URL_RE.search(push_url):
        raise PublishRepoError(
            f"refusing to force-push derived output to canonical repository target: {push_url}"
        )
    _git(repo, "fsck", "--strict")
    args = [
        "push",
        "--prune",
        "--force",
        *(["--dry-run"] if dry_run else []),
        push_url,
        "refs/heads/*:refs/heads/*",
        "refs/tags/*:refs/tags/*",
    ]
    out = _git(repo, *args, for_push=True).decode("utf-8", errors="replace").strip()
    return {
        "url": push_url,
        "dry_run": dry_run,
        "pruned_and_force_replaced": True,
        "output": out,
    }


def publish_repo(
    source: Path,
    root: Path,
    out: Path,
    *,
    act_tool=None,
    verify_determinism: bool = False,
    verify_gc: bool = False,
    push_url: str | None = None,
    confirm_replace: bool = False,
    dry_run: bool = False,
    adapter_loader=None,
    supported_adapters=None,
    act_slice_specs: tuple[tuple[str, str], ...] | None = None,
) -> dict:
    """Build, verify, atomically install, and optionally publish `spincyc/acta-missalis`."""
    if push_url is not None and not confirm_replace:
        raise PublishRepoError(
            "refusing --push-url without --confirm-replace-derived-repo"
        )
    if dry_run and not push_url:
        raise PublishRepoError("--dry-run requires --push-url")
    if push_url is not None and FORBIDDEN_PUSH_URL_RE.search(push_url):
        raise PublishRepoError(
            f"refusing to force-push derived output to canonical repository target: {push_url}"
        )

    root = Path(root).resolve()
    out = Path(os.path.abspath(os.fspath(out)))
    if act_tool is None:
        act_tool = _load_act_tool(root)

    _check_owned_output(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".acta-missalis-build-", dir=out.parent))
    backup: Path | None = None

    try:
        built = _build_into_stage(
            source=source,
            root=root,
            stage=stage,
            act_tool=act_tool,
            adapter_loader=adapter_loader,
            supported_adapters=supported_adapters,
            act_slice_specs=act_slice_specs,
        )
        refs_text = built.pop("refs_text")

        gc_report = verify_gc_and_commit_graph(stage) if verify_gc else None
        det_report = (
            _verify_determinism(
                primary_head=built["head"],
                primary_refs_text=refs_text,
                source=source,
                root=root,
                act_tool=act_tool,
                adapter_loader=adapter_loader,
                supported_adapters=supported_adapters,
                act_slice_specs=act_slice_specs,
            )
            if verify_determinism
            else None
        )

        marker_payload = {
            "schema": SCHEMA,
            "owner": OWNER,
            "repository": REPO_SLUG,
            "head": built["head"],
            "ref_map_sha256": built["ref_map_sha256"],
            "branches": built["branches"],
            "tags": built["tags"],
            "commits": built["commits"],
        }
        (stage / MARKER).write_bytes(eucharistic_history.json_bytes(marker_payload))

        _check_owned_output(out)
        if out.exists():
            backup = Path(tempfile.mkdtemp(prefix=".acta-missalis-old-", dir=out.parent))
            backup.rmdir()
            out.rename(backup)
        try:
            stage.rename(out)
        except OSError:
            if backup is not None:
                backup.rename(out)
                backup = None
            raise
        if backup is not None:
            shutil.rmtree(backup)

        push_report = (
            _push_derived_repo(
                out,
                push_url,
                confirm_replace=confirm_replace,
                dry_run=dry_run,
            )
            if push_url is not None
            else None
        )

        result = {
            **built,
            "out": str(out),
            "status": "ok",
        }
        if gc_report is not None:
            result["gc_verification"] = gc_report
        if det_report is not None:
            result["determinism_verification"] = det_report
        if push_report is not None:
            result["push"] = push_report
        return result
    finally:
        if stage.exists():
            shutil.rmtree(stage)
