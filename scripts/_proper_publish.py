"""Conversion and publication of a proper-study run (`proper-study` version 27).

`convert` writes one edition's page into the run, `publish` puts three reviewed pages into
the repository's publication records, and `check_publication` holds those records to the
current sources. All three need a page's identity to survive a commit, so `page_digest`
leaves out the one line that Git decides.
"""

from __future__ import annotations

import datetime
import fcntl
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = {"research": "", "synthesis": "-synthesis", "homily": "-homily"}
ROLES = {"research": "canonical", "synthesis": "synthesis", "homily": "homily"}
REVIEWS = {"research": "study-review", "synthesis": "synthesis-review", "homily": "homily-review"}
WEB_RECEIPT = "research/web-artifact.json"
WEB_RECEIPT_SCHEMA = 2
DECLARATION = "web-edition.toml"
LOCK = "build/proper-study-publish.lock"
RUN_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")

# The line `scripts/_edition_revision.py` supplies and the page's revision label introduces.
# A second-language edition puts its own label before the English one.
STAMP_RE = re.compile(
    r"^\*\*(?:[^*\n]+ · )?Last revised \(UTC\):\*\* "
    r"(?P<time>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)(?: \(uncommitted sources\))?[ \t]*$",
    re.MULTILINE)


# --- The page's identity ------------------------------------------------------

def stamp_free(text: str) -> str:
    """The converted page without its revision stamp, which moves with every commit."""
    stamps = STAMP_RE.findall(text)
    if len(stamps) != 1:
        raise ValueError(f"a converted page carries one revision stamp; this one has {len(stamps)}")
    return STAMP_RE.sub("", text)


def page_digest(path: Path) -> str:
    try:
        return hashlib.sha256(stamp_free(path.read_text(encoding="utf-8")).encode("utf-8")).hexdigest()
    except ValueError as error:
        raise ValueError(f"{path.name}: {error}") from error


# --- Conversion ---------------------------------------------------------------

def run_directory(root: Path, run_id: str) -> Path:
    if not RUN_ID_RE.fullmatch(run_id):
        raise ValueError(f"not a run id: {run_id}")
    return root / "build/tpt-runs" / run_id


def run_page(root: Path, run_id: str, provider: str, document: str, edition: str) -> Path:
    return run_directory(root, run_id) / "web" / provider / f"{document}{EDITIONS[edition]}.md"


def declaration(leaf: Path) -> dict:
    """The leaf's web declaration, which its author writes and this program never invents."""
    path = leaf / DECLARATION
    if not path.is_file():
        raise ValueError(f"{DECLARATION} is missing from {leaf.name}: whether the guide may have a web "
                         "reader is its author's decision (guidance/web-editions.md)")
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    if data.get("eligibility") not in {"eligible", "conditional"}:
        raise ValueError(f"{DECLARATION} declares eligibility {data.get('eligibility')!r}: no web reader")
    if data.get("withdrawn"):
        raise ValueError(f"{DECLARATION} records a withdrawal on {data['withdrawn']}: no web reader")
    return data


def convert_pages(root: Path, provider: str, document: str, editions: Iterable[str],
                  out: Path) -> dict[str, Path]:
    """Convert these editions, with every fidelity audit, to `out/<provider>/<output id>.md`.

    The converter forks one process per page and refuses to do so from a process that has
    already read a guide, so it always runs in a new one. A page that was there before stays
    until its successor is whole.
    """
    editions = list(editions)
    pages = {edition: out / provider / f"{document}{EDITIONS[edition]}.md" for edition in editions}
    result = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), str(root), provider, document, str(out), *editions],
        cwd=root, capture_output=True, text=True, check=False)
    if result.returncode:
        raise ValueError((result.stderr + result.stdout).strip() or "conversion failed")
    for page in pages.values():
        page_digest(page)
    return pages


def _convert_in_this_process(root: Path, provider: str, document: str, out: Path,
                             editions: list[str]) -> None:
    import importlib.machinery
    import importlib.util

    loader = importlib.machinery.SourceFileLoader("web_edition", str(root / "tools/web-edition"))
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    sys.modules[loader.name] = module
    loader.exec_module(module)
    leaf = root / "src" / provider / document
    stated = declaration(leaf)
    # The rows are stated here and not taken from the publication registry, because an edition
    # must convert while the others of the same guide are still unwritten.
    rows = []
    for edition in editions:
        name = "main" if edition == "research" else edition
        entrypoint = leaf / f"{name}.tex"
        if not entrypoint.is_file():
            raise ValueError(f"{provider}/{document} has no {name}.tex")
        rows.append({"id": f"{provider}/{document}{EDITIONS[edition]}", "provider": provider,
                     "document": document + EDITIONS[edition], "canonical": document, "edition": name,
                     "entrypoint": entrypoint.relative_to(root).as_posix(), "kind": "proper",
                     "declaration": stated})
    records = module.convert_rows(rows)
    for edition, record in zip(editions, records):
        page = out / provider / f"{document}{EDITIONS[edition]}.md"
        page.parent.mkdir(parents=True, exist_ok=True)
        partial = page.with_name(page.name + ".partial")
        partial.write_text(record["markdown"], encoding="utf-8")
        partial.replace(page)


def convert(root: Path, provider: str, document: str, edition: str, run_id: str) -> Path:
    """Write one edition's converted page into the run, for its reviewer to read."""
    import _proper_study as study

    leaf = study.leaf_path(root, provider, document)
    declaration(leaf)
    if not run_directory(root, run_id).is_dir():
        raise ValueError(f"no such run: {run_id}")
    study.run(root, sys.executable, str(root / "tools/check-web-edition"),
              "--provider", provider, "--document", document)
    out = run_directory(root, run_id) / "web"
    return convert_pages(root, provider, document, [edition], out)[edition]


# --- The web receipt ----------------------------------------------------------

def receipt(provider: str, document: str, digests: dict[str, str]) -> dict:
    return {"schema": WEB_RECEIPT_SCHEMA, "provider": provider, "document": document,
            "outputs": {ROLES[edition]: {"id": document + suffix, "sha256": digests[edition]}
                        for edition, suffix in EDITIONS.items()}}


def receipt_text(value: dict) -> str:
    return json.dumps(value, indent=2) + "\n"


def renewal(provider: str, document: str) -> str:
    return (f"{WEB_RECEIPT} is receipt schema 1, which digests the page's revision stamp and so "
            "expires with every commit. Renew it with `python3 scripts/_proper_study.py "
            f"renew-web-receipt --provider {provider} --document {document}`, which converts the "
            "three pages and writes schema 2 only if the reviewed page differs in its stamp alone; "
            "otherwise the page needs a new review")


def renew_receipt(root: Path, provider: str, document: str) -> str:
    """Replace a schema 1 receipt when the reviewed page differs from today's in its stamp alone.

    The receipt holds one digest and no page, so the proof is the stamp that restores it: the
    page is hashed with each second of the year before today's stamp, and of the day after it.
    """
    import _proper_study as study

    leaf = study.leaf_path(root, provider, document)
    path = leaf / WEB_RECEIPT
    recorded = json.loads(path.read_text(encoding="utf-8"))
    if recorded.get("schema") == WEB_RECEIPT_SCHEMA:
        return "the receipt is already schema 2"
    if (recorded.get("schema"), recorded.get("provider"), recorded.get("document")) != (1, provider, document):
        raise ValueError(f"{WEB_RECEIPT} is not this guide's schema 1 receipt")
    declaration(leaf)
    pages = convert_pages(root, provider, document, EDITIONS, root / ".scratch/proper-study-web" / provider)
    reviewed = reviewed_stamp(pages["research"].read_text(encoding="utf-8"), recorded["sha256"])
    if reviewed is None:
        raise ValueError(f"the page reviewed as {recorded['sha256']} is not today's conversion with another "
                         "revision stamp: its words, or the converter's output, have changed since. It "
                         "needs a new review; the receipt is unchanged")
    path.write_text(receipt_text(receipt(provider, document, {
        edition: page_digest(page) for edition, page in pages.items()})), encoding="utf-8")
    return f"the reviewed page is today's with the stamp {reviewed}"


def reviewed_stamp(text: str, sha256: str) -> str | None:
    """The revision time that gives this page the recorded digest, if one does."""
    match = STAMP_RE.search(text)
    stamp_free(text)
    head = hashlib.sha256(text[:match.start("time")].encode("utf-8"))
    tail = text[match.end("time"):].encode("utf-8")
    current = datetime.datetime.strptime(match["time"], "%Y-%m-%dT%H:%M:%SZ")
    day = 24 * 60 * 60
    for seconds in range(-day, 366 * day):
        time = (current - datetime.timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")
        tried = head.copy()
        tried.update(time.encode("ascii") + tail)
        if tried.hexdigest() == sha256:
            return time
    return None


# --- What the run's reviewers accepted ----------------------------------------

@dataclass(frozen=True)
class Acceptance:
    """One review's standing PASS, and the page its seal says the reviewer had."""

    stage: str
    iteration: int
    result_sha256: str
    page_sha256: str
    date: str
    reviewer: str


def acceptances(root: Path, run_id: str, provider: str, document: str) -> dict[str, Acceptance]:
    run = run_directory(root, run_id)
    if not (run / "state.json").is_file():
        raise ValueError(f"no such run: {run_id}")
    state = json.loads((run / "state.json").read_text(encoding="utf-8"))
    arguments = state.get("normalized_args", {})
    if (arguments.get("provider"), arguments.get("proper")) != (provider, document):
        raise ValueError(f"run {run_id} is for {arguments.get('provider')}/{arguments.get('proper')}, "
                         f"not {provider}/{document}")
    latest = {record["stage"]: record for record in state.get("result_hashes", [])}
    return {edition: _acceptance(root, run, run_id, provider, document, edition, latest.get(stage))
            for edition, stage in REVIEWS.items()}


def _acceptance(root: Path, run: Path, run_id: str, provider: str, document: str,
                edition: str, record: dict | None) -> Acceptance:
    stage = REVIEWS[edition]
    if record is None or record.get("disposition") != "PASS":
        raise ValueError(f"run {run_id} has no accepted {stage}")
    path = root / record["path"]
    body = path.read_bytes() if path.is_file() else b""
    if hashlib.sha256(body).hexdigest() != record["hash"]:
        raise ValueError(f"run {run_id}: the recorded {stage} result is missing or altered: {record['path']}")
    seal = json.loads(body).get("review_inputs") or {}
    if set(seal) == {"files", "path", "sha256"}:
        stored = root / seal["path"]
        held = stored.read_bytes() if stored.resolve().is_relative_to(run.resolve()) and stored.is_file() else b""
        if hashlib.sha256(held).hexdigest() != seal["sha256"]:
            raise ValueError(f"run {run_id}: the seal of {stage} is missing or altered: {seal['path']}")
        seal = json.loads(held)
    page = run_page(root, run_id, provider, document, edition).relative_to(root).as_posix()
    if page not in (seal.get("pages") or {}):
        raise ValueError(f"run {run_id}: {stage} was not sealed with the converted page {page}, so its "
                         "result says nothing about it")
    said = _result_event(run, stage, record["iteration"])
    date = str(said.get("timestamp", ""))[:10]
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise ValueError(f"run {run_id} does not say when {stage} iteration {record['iteration']} was accepted")
    # The guide's provider is its author's; only the run can say which model reviewed it.
    reviewer = (said.get("usage") or {}).get("model") or "reviewer model not recorded"
    return Acceptance(stage, record["iteration"], record["hash"], seal["pages"][page], date, reviewer)


def _result_event(run: Path, stage: str, iteration: int) -> dict:
    path = run / "events.jsonl"
    found: dict = {}
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        event = json.loads(line)
        if (event.get("event"), event.get("stage"), event.get("iteration")) == ("result", stage, iteration):
            found = event
    return found


# --- The inspection record ----------------------------------------------------

def inspection(run_id: str, accepted: Acceptance) -> dict[str, str]:
    """What the run shows and no more: which page the accepted review had, and its result."""
    return {
        "inspected": accepted.date,
        "inspected_by": f"{accepted.reviewer}: proper-study run {run_id}, independent {accepted.stage} "
                        f"iteration {accepted.iteration}",
        "inspection": "Source and converted Markdown page, both sealed inputs of a review that passed them. "
                      f"Page SHA-256 without its revision stamp {accepted.page_sha256}; result SHA-256 "
                      f"{accepted.result_sha256}. No browser view is recorded.",
    }


def with_inspections(text: str, run_id: str, accepted: dict[str, Acceptance]) -> str:
    """The declaration with this run's inspections; every other line stays.

    `reviewed` among them: it dates the author's decision on eligibility, which no run review makes.
    """
    text = _set_fields(text, None, inspection(run_id, accepted["research"]))
    for edition in ("synthesis", "homily"):
        text = _set_fields(text, f"companions.{edition}", inspection(run_id, accepted[edition]))
    tomllib.loads(text)
    return text


def _set_fields(text: str, table: str | None, fields: dict[str, str]) -> str:
    lines = text.splitlines()
    headers = [index for index, line in enumerate(lines) if re.match(r"\s*\[", line)]
    if table is None:
        start, end = 0, headers[0] if headers else len(lines)
    else:
        own = [index for index in headers if lines[index].strip() == f"[{table}]"]
        if not own:
            lines += ["", f"[{table}]"]
            own, headers = [len(lines) - 1], [*headers, len(lines) - 1]
        start = own[0] + 1
        end = next((index for index in headers if index > own[0]), len(lines))
    block = lines[start:end]
    for key, value in fields.items():
        line = f"{key} = {json.dumps(value, ensure_ascii=False)}"
        at = [index for index, held in enumerate(block) if re.match(rf"{key}\s*=", held)]
        if at:
            if '"""' in block[at[0]] or "'''" in block[at[0]]:
                raise ValueError(f"{DECLARATION} spreads {key} over several lines; write it on one")
            block[at[0]] = line
        else:
            filled = [index for index, held in enumerate(block) if held.strip()]
            block.insert(filled[-1] + 1 if filled else 0, line)
    return "\n".join(lines[:start] + block + lines[end:]) + "\n"


# --- Release records ----------------------------------------------------------

def planned_releases(root: Path, provider: str, document: str) -> dict[Path, str]:
    """The release records still to be written. One that exists is another decision and stays."""
    from _document_schema import release_record

    release = json.loads((root / "release/public-alpha.json").read_text(encoding="utf-8"))
    allowed = release.get("authorizations", {})
    planned = {}
    for edition, suffix in EDITIONS.items():
        path = root / "release/publications" / provider / f"{document}{suffix}.json"
        if path.is_file():
            record = release_record(root, path)
            if record.get("status") != "alpha" or record.get("authorization") not in allowed:
                raise ValueError(f"{path.relative_to(root)} records status {record.get('status')!r} under "
                                 f"{record.get('authorization')!r}: publishing the {edition} edition would "
                                 "overrule it")
            continue
        if len(allowed) != 1:
            raise ValueError("release/public-alpha.json holds " + str(len(allowed)) + " authorizations; which "
                             f"one covers {provider}/{document}{suffix} is not this program's to choose")
        planned[path] = json.dumps({"status": "alpha", "authorization": next(iter(allowed))}, indent=2) + "\n"
    return planned


# --- The catalog --------------------------------------------------------------

@dataclass(frozen=True)
class Words:
    labels: tuple[str, str, str]
    planned: str
    elsewhere: str
    years: dict[str, str]
    all_years: str
    forms: dict[str, str]


WORDS = {
    "en-US": Words(("Study", "Synthesis", "Homily"), "Planned", "in English",
                   {"a": "Year A: ", "b": "Year B: ", "c": "Year C: "}, "Years A, B, and C",
                   {"vigil": "Vigil · ", "night": "Night · ", "dawn": "Dawn · ", "day": "Day · "}),
    "es-US": Words(("Estudio", "Síntesis", "Homilía"), "Previsto", "en inglés",
                   {"a": "Año A: ", "b": "Año B: ", "c": "Año C: "}, "Años A, B y C",
                   {"vigil": "Vigilia · ", "night": "Noche · ", "dawn": "Aurora · ", "day": "Día · "}),
}
LINK_RE = re.compile(r"\[([^\]]*)\]\(((?:\.\./)+(?:web|pdf)/([a-z]+)/([^)\s]*?)\.(?:html|pdf))\)")
TITLE_RE = re.compile(r"\*\*(.+?)\*\*")
FORMULA_RE = re.compile(r"(pc-[a-z]+\d+)-")
CYCLE_RE = re.compile(r"-(?:year-(?P<year>[abc])|abc(?:-(?P<form>[a-z]+))?)$")


@dataclass(frozen=True)
class Row:
    line: int
    table: int
    place: int
    header: tuple[str, ...]
    cells: tuple[str, ...]


def _rows(text: str) -> list[Row]:
    """The rows of every table that has a column for each provider."""
    found, table, header, place = [], -1, None, 0
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not line.startswith("|"):
            header = None
            continue
        cells = tuple(cell.strip() for cell in line.strip().strip("|").split("|"))
        if header is None:
            header, place = cells, 0
            table += 1
            continue
        if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue
        if len(cells) == len(header) and "Claude" in header:
            found.append(Row(index, table, place, header, cells))
        place += 1
    return found


def _own_links(row: Row, line: str, primary: str) -> list[tuple[str, str]]:
    """The guides a row links to, without those it says another row owns."""
    from _proper_study import CATALOG_REFERENCE_RE

    elsewhere = {(named or primary, leaf) for named, leaf in CATALOG_REFERENCE_RE.findall(line)}
    return [(provider, document) for cell in row.cells for _, _, provider, document in LINK_RE.findall(cell)
            if (provider, document) not in elsewhere]


def _only(rows: list[Row], what: str, catalog: str) -> Row:
    if len(rows) != 1:
        raise ValueError(f"{catalog} has {len(rows) or 'no'} rows for {what}; the row must be certain")
    return rows[0]


def find_row(root: Path, catalog: str, document: str, primary: str) -> Row:
    """The one row of this catalog that belongs to the Mass.

    A 1962 table numbers its rows with the id a guide's name begins with. A postconciliar
    table has no such column: the row is the one that already links a guide with this formula,
    or the one that carries the registry's name for it.
    """
    from _proper_study import registry_code

    slug = document.rpartition("/")[2]
    text = (root / catalog).read_text(encoding="utf-8")
    lines = text.splitlines()
    rows = _rows(text)
    formula = FORMULA_RE.match(slug)
    if formula is None:
        code = registry_code(slug)
        row = _only([row for row in rows if row.header[0] == "ID" and row.cells[0].upper() == code],
                    f"id {code}", catalog)
        strangers = {linked for _, linked in _own_links(row, lines[row.line], primary)
                     if registry_code(linked.rpartition("/")[2]) != code}
        if strangers:
            raise ValueError(f"{catalog} row {code} links another Mass: {', '.join(sorted(strangers))}")
        return row
    linked = [row for row in rows if any(
        (match := FORMULA_RE.match(name.rpartition("/")[2])) and match[1] == formula[1]
        for _, name in _own_links(row, lines[row.line], primary))]
    if linked:
        return _only(linked, formula[1], catalog)
    titles = _registry_titles(root, formula[1])
    return _only([row for row in rows if (title := TITLE_RE.search(row.cells[0])) and title[1] in titles],
                 f"{formula[1]} ({' or '.join(sorted(titles)) or 'no name in the registry'})", catalog)


def _registry_titles(root: Path, formula: str) -> set[str]:
    registry = root / "guidance/liturgy/postconciliar-propers-registry.md"
    titles = set()
    for line in registry.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0].lower() != formula or not cells[1].startswith(f"`{formula}-"):
            continue
        if re.fullmatch(r"[A-Z][a-z]+ \d{1,2}", cells[2]) and len(cells) > 3:
            titles.update((cells[3], f"{cells[3]} ({cells[2]})"))
        else:
            titles.add(cells[2])
    return titles


def _position(root: Path, document: str, words: Words) -> tuple[str | None, str, list[str]]:
    """Where in a cell the guide stands: the cell's heading, the guide's label, and all labels."""
    slug = document.rpartition("/")[2]
    if FORMULA_RE.match(slug) is None:
        return None, "", [""]
    cycle = CYCLE_RE.search(slug)
    if cycle is None:
        raise ValueError(f"{slug} names no lectionary cycle")
    if cycle["year"]:
        return None, words.years[cycle["year"]], list(words.years.values())
    if cycle["form"] and cycle["form"] not in words.forms:
        raise ValueError(f"no catalog label is known for the Mass form {cycle['form']!r}")
    label = words.forms[cycle["form"]] if cycle["form"] else ""
    # A Sunday table says which years a cell serves; a fixed feast has one Mass every year.
    heading = words.all_years if slug.startswith("pc-s") else None
    return heading, label, list(words.forms.values()) if label else [""]


def placed(cell: str, heading: str | None, label: str, labels: list[str], entry: str, words: Words,
           replaces) -> str:
    """The cell with this guide's entry in its place, or an error if the cell says anything else.

    `replaces` answers whether what stands at the place may be replaced by the entry.
    """
    if cell in {words.planned, "—"}:
        return (f"{heading}<br>" if heading else "") + label + entry
    parts = cell.split("<br>")
    if heading is not None:
        if parts[0] != heading:
            raise ValueError(f"the cell does not begin with {heading!r}: {cell[:120]!r}")
        parts = parts[1:]
    held: dict[str, str] = {}
    for part in parts:
        own = next((one for one in labels if one and part.startswith(one)), "" if labels == [""] else None)
        if own is None or own in held:
            raise ValueError(f"the cell has a part that is not one of {labels}: {part[:120]!r}")
        held[own] = part[len(own):]
    if label not in held or replaces(held[label]):
        held[label] = entry
    body = "<br>".join(one + held[one] for one in labels if one in held)
    return (f"{heading}<br>" if heading else "") + body


@dataclass(frozen=True)
class Place:
    """One catalog, and what this guide's cell in it should say."""

    catalog: str
    row: Row
    text: str


def planned_catalogs(root: Path, provider: str, document: str, catalog: str) -> dict[Path, str]:
    """Every catalog page with this guide entered, unchanged pages left out.

    The guide's own catalog gets its three readers. The catalog in each other site language
    says that the guide exists in this one, unless it already has an edition of its own.
    """
    import _site_languages
    from _proper_study import catalog_root_link, language, language_root

    release = json.loads((root / "release/public-alpha.json").read_text(encoding="utf-8"))
    primary = release.get("provider")
    table = language_root(root)
    own = _site_languages.language(language(root, document), table)
    default = _site_languages.default_language(table)
    base = catalog.removeprefix(own.prefix)
    row = _localized_row(root, own.prefix + base, default.prefix + base, document, primary)

    def edited(page: str, row: Row, tag: str, entry_for, replaces) -> str:
        words = WORDS.get(tag)
        if words is None:
            raise ValueError(f"no catalog wording is known for {tag}")
        text = (root / page).read_text(encoding="utf-8")
        column = _provider_column(row, provider, page)
        heading, label, labels = _position(root, document, words)
        cell = row.cells[column]
        try:
            new = placed(cell, heading, label, labels, entry_for(words), words, replaces)
        except ValueError as error:
            raise ValueError(f"{page} line {row.line + 1}: {error}") from error
        if new == cell:
            return text
        lines = text.split("\n")
        parts = lines[row.line].split("|")
        parts[column + 1] = f" {new} "
        lines[row.line] = "|".join(parts)
        return "\n".join(lines)

    up = catalog_root_link(own.prefix + base)
    targets = [f"{up}web/{provider}/{document}{suffix}.html" for suffix in EDITIONS.values()]

    def links(words: Words) -> str:
        return " · ".join(f"[{name}]({target})" for name, target in zip(words.labels, targets))

    counterparts = {_site_languages.counterpart(document, language.tag, table)
                    for language in _site_languages.load(table).languages} | {document}

    def replaceable(said: str) -> bool:
        found = LINK_RE.findall(said)
        rest = LINK_RE.sub("", said).replace("·", " ").split()
        unknown = [name for _, _, owner, name in found if owner != provider or not any(
            name in {f"{one}{suffix}" for suffix in EDITIONS.values()} for one in counterparts if one)]
        if unknown or rest not in ([], [WORDS[own.tag].planned]):
            raise ValueError(f"the place holds something other than this guide: {said[:160]!r}")
        return [target for _, target, _, _ in found] != targets

    pages = {own.prefix + base: _with_marker(
        edited(own.prefix + base, row, own.tag, links, replaceable),
        document if provider == primary else f"{provider}:{document}", own.prefix + base)}
    for other in _site_languages.load(table).languages:
        page = other.prefix + base
        if other.tag == own.tag or not (root / page).is_file() or own.tag != default.tag:
            continue
        up_other = catalog_root_link(page)
        target = f"{up_other}web/{provider}/{document}.html"

        def absent(said: str, target=target) -> bool:
            """An edition in this language, or the pointer itself, already stands here."""
            return not LINK_RE.search(said)

        pages[page] = edited(page, _localized_row(root, page, default.prefix + base, document, primary), other.tag,
                             lambda words, target=target: f"{words.planned} · [{words.elsewhere}]({target})", absent)
    return {root / page: text for page, text in pages.items()
            if text != (root / page).read_text(encoding="utf-8")}


def _localized_row(root: Path, page: str, default_page: str, document: str, primary: str) -> Row:
    """The Mass's row in one language's catalog.

    The catalogs have the same tables and rows in the same order, so a postconciliar row
    that names no guide yet is found by its place in the default language's page.
    """
    slug = document.rpartition("/")[2]
    if page == default_page or FORMULA_RE.match(slug) is None:
        return find_row(root, page, document, primary)
    original = find_row(root, default_page, document, primary)
    here, there = (_rows((root / name).read_text(encoding="utf-8")) for name in (page, default_page))
    if [(row.table, row.place) for row in here] != [(row.table, row.place) for row in there]:
        raise ValueError(f"{page} and {default_page} do not have the same rows, so the row for {slug} "
                         "cannot be found by its place")
    return next(row for row in here if (row.table, row.place) == (original.table, original.place))


def _provider_column(row: Row, provider: str, page: str) -> int:
    from _proper_study import PROVIDER_COLUMNS

    columns = [index for index, name in enumerate(row.header) if PROVIDER_COLUMNS.get(name) == provider]
    if len(columns) != 1:
        raise ValueError(f"{page} line {row.line + 1}: the table has no single column for {provider}")
    return columns[0]


def _with_marker(text: str, publication: str, page: str) -> str:
    """The catalog with this guide's publication marker, placed as the page orders the others."""
    marker = f"<!-- triptych-publication-id: {publication} -->"
    lines = text.split("\n")
    if lines.count(marker) == 1:
        return text
    if marker in lines:
        raise ValueError(f"{page} carries the marker for {publication} more than once")
    held = [(index, match[1]) for index, line in enumerate(lines) if (match := re.fullmatch(
        r"<!-- triptych-publication-id: (\S+/propers/\S+) -->", line))]
    if not held:
        raise ValueError(f"{page} has no list of publication markers to join")

    forms = {f"-abc-{form}": f"-abc-{place}" for place, form in enumerate(WORDS["en-US"].forms)}

    def by_name(name: str) -> str:
        """The Masses of one feast in the order they are said."""
        ending = next((ending for ending in forms if name.endswith(ending)), None)
        return name.removesuffix(ending) + forms[ending] if ending else name

    def by_guide(name: str) -> tuple[str, str]:
        provider, _, leaf = name.rpartition(":")
        return by_name(leaf), provider

    def disorder(key) -> int:
        return sum(key(one) > key(two) for (_, one), (_, two) in zip(held, held[1:]))

    key = min((by_name, by_guide), key=disorder)
    before = [index for index, name in held if key(name) < key(publication)]
    lines.insert(before[-1] + 1 if before else held[0][0], marker)
    return "\n".join(lines)


# --- Publication --------------------------------------------------------------

def publish(root: Path, provider: str, document: str, run_id: str) -> list[str]:
    """Record the run's three reviewed pages as published; return the files that changed.

    Everything is decided and checked first. Nothing is written unless all of it holds. The
    conversion is long, so what other guides share is read again just before it is written.
    """
    import _proper_study as study

    catalog = study.scope(root, provider, document)
    leaf = study.leaf_path(root, provider, document)
    declaration(leaf)
    accepted = acceptances(root, run_id, provider, document)
    planned_releases(root, provider, document)
    planned_catalogs(root, provider, document, catalog)
    pages = convert_pages(root, provider, document, EDITIONS, root / ".scratch/proper-study-web" / run_id)
    digests = {edition: page_digest(page) for edition, page in pages.items()}
    for edition, found in digests.items():
        if found != accepted[edition].page_sha256:
            raise ValueError(
                f"the {edition} page is not the one its reviewer read: {accepted[edition].stage} iteration "
                f"{accepted[edition].iteration} was sealed with {accepted[edition].page_sha256}, and the "
                f"current sources convert to {found}")
    changed = []
    (root / LOCK).parent.mkdir(parents=True, exist_ok=True)
    with (root / LOCK).open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        path = leaf / DECLARATION
        writes = {**planned_releases(root, provider, document),
                  **planned_catalogs(root, provider, document, catalog),
                  leaf / WEB_RECEIPT: receipt_text(receipt(provider, document, digests)),
                  path: with_inspections(path.read_text(encoding="utf-8"), run_id, accepted)}
        for path, text in writes.items():
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
                changed.append(path.relative_to(root).as_posix())
    study.run(root, sys.executable, str(root / "tools/check-web-edition"),
              "--provider", provider, "--document", document)
    return changed


def check_conversion(root: Path, provider: str, document: str) -> None:
    """The receipt names the pages that today's sources convert to."""
    import _proper_study as study

    leaf = study.leaf_path(root, provider, document)
    declaration(leaf)
    study.run(root, sys.executable, str(root / "tools/check-web-edition"),
              "--provider", provider, "--document", document)
    path = leaf / WEB_RECEIPT
    if not path.is_file():
        raise ValueError(f"{WEB_RECEIPT} is missing: `publish` writes it from the reviewed pages")
    recorded = json.loads(path.read_text(encoding="utf-8"))
    if recorded.get("schema") == 1:
        raise ValueError(renewal(provider, document))
    pages = convert_pages(root, provider, document, EDITIONS, root / ".scratch/proper-study-web" / provider)
    current = receipt(provider, document, {edition: page_digest(page) for edition, page in pages.items()})
    if recorded != current:
        moved = [role for role, output in current["outputs"].items()
                 if (recorded.get("outputs") or {}).get(role) != output]
        raise ValueError(f"{WEB_RECEIPT} does not describe what current sources convert to"
                         + (f" ({', '.join(moved)})" if moved else ""))


if __name__ == "__main__":
    sys.path.insert(0, str(Path(sys.argv[1]) / "scripts"))
    try:
        _convert_in_this_process(Path(sys.argv[1]), sys.argv[2], sys.argv[3], Path(sys.argv[4]), sys.argv[5:])
    except Exception as error:  # noqa: BLE001 - the caller reports the message
        print(error, file=sys.stderr)
        raise SystemExit(1)
