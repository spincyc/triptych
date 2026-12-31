"""Deterministic gates for the three-document proper-study workflow."""

from __future__ import annotations

import argparse
import datetime
import functools
import hashlib
import importlib.machinery
import importlib.util
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

from _proper_components import (include_graph, lane_source_paths, validate_liturgical_family,
                                presentation_contract, format_contract, authority_contract,
                                coverage_contract, pagination_aux_files, load_manifest)
from _corpus import active_tex, REVISION_RE, CONTRIBUTION_RE, PRODUCTION_RE, INHERITANCE_RE

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = {"research": "", "synthesis": "-synthesis", "homily": "-homily"}
RECEIPT = "research/artifacts.json"
# Schema 2 (2026-09-23) stopped digesting the TeX .log; see artifact_state().
RECEIPT_SCHEMA = 2
WEB_RECEIPT = "research/web-artifact.json"
# A catalog row that only cross-references a publication owned by another row
# (tools/public-alpha CATALOG_PUBLICATION_REFERENCE_RE) is not that row.
CATALOG_REFERENCE_RE = re.compile(
    r"<!--\s*triptych-publication-reference:\s*(?:([a-z0-9-]+):)?([a-z0-9][a-z0-9./-]*[a-z0-9])\s*-->")
# _edition_revision.UNCOMMITTED: a conversion of uncommitted sources stamps
# the current time, so no later conversion can reproduce its bytes.
UNCOMMITTED_STAMP = "(uncommitted sources)"


def require_committed_conversion(path: Path) -> None:
    if UNCOMMITTED_STAMP in path.read_text(encoding="utf-8"):
        raise ValueError(
            f"{path.name} was converted from uncommitted sources: its revision stamp is the "
            "conversion time, which no later conversion reproduces. Commit the leaf's "
            "sources, then convert and snapshot again")
RESEARCH_REVIEW_CONTRACT = "proper-study-v3"
# v4 (selected from proper-study version 8) also seals what v3 names only by
# its code: every file the leaf's chronology computation opens outside the
# leaf, every repository module it compiles, and the source records, ancestry
# and available payloads of every source its answer cites. v3 stays as it was,
# so a review sealed under it verifies as it always did.
CHRONOLOGY_READS_CONTRACT = "proper-study-v4"
# v5 (proper-study version 15) adds the reusable-source handoff. Older seals
# retain their exact shape; neither historical bindings nor verdicts migrate.
SOURCE_DISPOSITIONS_CONTRACT = "proper-study-v5"
# v6 (proper-study version 23) narrows research and web seals to leaf-local
# evidence, cited chronology sources, admitted Catena edge records, and leaf
# content/evidence identities so unrelated global scripts, Makefiles, language
# chrome, or other-book Catena shards never invalidate a completed review.
NARROW_SEAL_CONTRACT = "proper-study-v6"
# v7 (proper-study version 27) seals a registry every guide shares by the rows this
# leaf uses (`REGISTRY_ROWS`), and gives the study, synthesis and homily reviews the
# converted page their reviewer reads, by its stamp-free digest.
USED_ROWS_CONTRACT = "proper-study-v7"
RESEARCH_REVIEW_CONTRACTS = (RESEARCH_REVIEW_CONTRACT, CHRONOLOGY_READS_CONTRACT,
                           SOURCE_DISPOSITIONS_CONTRACT, NARROW_SEAL_CONTRACT,
                           USED_ROWS_CONTRACT)
WEB_REVIEW_CONTRACTS = (NARROW_SEAL_CONTRACT,)
DOCUMENT_REVIEW_CONTRACTS = (USED_ROWS_CONTRACT,)
ALL_REVIEW_CONTRACTS = RESEARCH_REVIEW_CONTRACTS
SOURCE_DISPOSITIONS = "research/source-dispositions.toml"
# The per-leaf record of every quotation's witness, language and voice in a
# second-language edition; the quotation-sources preflight reads it.
RENDERINGS = "research/renderings.toml"
SOURCE_DISPOSITIONS_SCHEMA = "proper-study-source-dispositions-v1"
SOURCE_ADMISSION_INPUTS = (
    "scripts/_proper_study.py", "scripts/_catena.py", "scripts/_canon.py",
    "scripts/_loci.py", "scripts/_projection.py", "scripts/_psalms.py",
    "tools/source-library", "requirements-tools.txt",
)
# Within the leaf the research seal's own rule decides what is evidence: these
# three directories, which it seals whole. The component manifest is opened by
# the postconciliar adapter only to refuse a disagreement; it is authored after
# research, and its bytes are not an input to the answer.
LEAF_EVIDENCE = ("research", "propers", "instance")
LEAF_AGREEMENT_ONLY = ("proper-components.toml",)
# Computation is a separate seal dimension from the source owners declared by
# research. The workflow digest covers recipes/fragments/schemas, not the code
# those commands execute. Keep this bounded adapter/query dependency list here.
CHRONOLOGY_COMPUTATION_INPUTS = (
    "scripts/_proper_chronology.py", "scripts/_proper_chronology_comparisons.py",
    "scripts/_chronology.py", "scripts/_canon.py",
    "scripts/_loci.py", "scripts/_calendars.py", "scripts/_tooling.py",
    "scripts/_psalms.py", "scripts/_deuterocanon.py", "scripts/_projection.py",
    "scripts/_psalter.py", "scripts/_bible_artifacts.py", "scripts/_bible_editions.py",
    # The calendar's book name now comes from the missal designator registry.
    "scripts/_missal_designators.py",
    "tools/proper-chronology", "requirements-tools.txt",
)
POSTCONCILIAR_CHRONOLOGY_INPUTS = (
    "scripts/_proper_chronology_inputs.py", "tools/citations",
    "guidance/liturgy/postconciliar-propers-registry.md",
)
REFERENCE_ONLY_RECORDS = (
    "research/context.md", "research/scope.md", "propers/retrieved.txt", "propers/verified.md",
)
REFERENCE_ONLY_DECLARATION = 'appointed_text_completeness = "reference-only"'


# One check this module runs on a gate's behalf. The gate itself allows a
# command 1800 s (`GATE_TIMEOUT_SECONDS` in `_workflow.py`). The 240 s this limit
# once was predates that budget: on a loaded host a library-loading check such
# as `bindings-valid` now runs past it and fails a gate that would pass. This
# limit sits under the gate's, so a hung check still reports its own name.
CHECK_TIMEOUT_SECONDS = 1500


def run(root: Path, *arguments: str) -> None:
    result = subprocess.run(arguments, cwd=root, capture_output=True, text=True,
                            check=False, timeout=CHECK_TIMEOUT_SECONDS)
    if result.returncode:
        raise ValueError((result.stdout + result.stderr).strip() or
                         f"command failed: {' '.join(arguments)}")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def language(root: Path, document: str) -> str:
    """The publication language of an identity, as `release/site-languages.toml` decides it."""
    import _site_languages

    return _site_languages.publication_language(document, language_root(root))


def language_root(root: Path) -> Path:
    """The checkout whose language table governs `root` (a fixture root may lack one)."""
    import _site_languages

    return root if (root / _site_languages.RECORD).is_file() else ROOT


def catalog_prefix(root: Path, document: str) -> str:
    """The site path of the identity's language: "" for the default, "es/" for es-US.

    A family catalog in another language is the same page under that
    language's prefix (`es/library/novus-ordo-liturgy.md`); the language
    table owns the prefix, and nothing here names a language.
    """
    import _site_languages

    return _site_languages.language(language(root, document), language_root(root)).prefix


def language_seal(root: Path, document: str) -> dict | None:
    """The language a non-default-language review was sealed under.

    What the language table decides for this identity (its tag, that
    language's site prefix, the edition-locale that places it there and its
    default-language counterpart) chooses which language's rules a review
    applies, so for a publication outside the default language that decision
    is a review input: a change to it during a run invalidates the run's
    reviews. The rest of the table (the site's chrome strings, its mirrored
    pages) and the reader's code are not, so a label correction on the site
    never reopens a sealed study. A default-language seal stays exactly as it
    was before languages existed.
    """
    import _site_languages

    table = language_root(root)
    tag = language(root, document)
    default = _site_languages.default_language(table).tag
    if tag == default:
        return None
    return {"tag": tag, "decided": {
        "prefix": _site_languages.language(tag, table).prefix,
        "edition_locale": _site_languages.edition_locale(document, table),
        "counterpart": _site_languages.counterpart(document, default, table),
    }}


def architecture_parity(root: Path, provider: str, document: str) -> None:
    """A second-language edition keeps its counterpart's section architecture.

    The same provider's study of the same identity in the default language is
    the counterpart (`scripts/_site_languages.counterpart`). Where it exists,
    every edition both leaves declare lists the same component keys and kinds
    in the same regions and order, and the interpretations and element keys
    are the same, so the two languages share one layout. Headings, file names
    and every sentence remain the edition's own.
    """
    import _proper_handoff
    import _site_languages

    if language(root, document) == _site_languages.default_language(language_root(root)).tag:
        return
    try:
        _, other, counterpart = _proper_handoff.counterpart_leaf(root, provider, document)
    except ValueError:
        return
    leaf = leaf_path(root, provider, document)
    mine = {(edition, region): keys for edition, region, keys in _proper_handoff.architecture(leaf)}
    theirs = {(edition, region): keys
              for edition, region, keys in _proper_handoff.architecture(counterpart)}
    editions = {edition for edition, _ in mine} & {edition for edition, _ in theirs}
    for edition in sorted(editions):
        left = {region: keys for (name, region), keys in mine.items() if name == edition}
        right = {region: keys for (name, region), keys in theirs.items() if name == edition}
        if left != right:
            raise ValueError(f"{edition} edition does not keep the section architecture of its "
                             f"counterpart {provider}/{other}: {left} != {right}")
    mine_manifest, theirs_manifest = (tomllib.loads((path / "proper-components.toml").read_text())
                                      for path in (leaf, counterpart))
    for key in ("element_keys",):
        if mine_manifest.get(key) != theirs_manifest.get(key):
            raise ValueError(f"{key} differ from the counterpart {provider}/{other}")
    if [lane["key"] for lane in mine_manifest.get("lanes", [])] != \
            [lane["key"] for lane in theirs_manifest.get("lanes", [])]:
        raise ValueError(f"interpretations differ from the counterpart {provider}/{other}")


def identity(root: Path, document: str) -> str:
    import _site_languages

    if any(part in {".", "..", ""} for part in document.split("/")):
        raise ValueError("document must be a canonical relative leaf id")
    if _site_languages.collection_identity(document, language_root(root)).startswith("liturgy/roman-rite/1962/propers/"):
        run(root, sys.executable, str(root / "tools/check-proper-identity"),
            "--document", document)
        return catalog_prefix(root, document) + "library/traditional-latin-mass.md"
    from _proper_chronology_inputs import registered_target

    registered_target(document, root)
    return catalog_prefix(root, document) + "library/novus-ordo-liturgy.md"


def leaf_path(root: Path, provider: str, document: str) -> Path:
    if provider not in {"gpt", "claude", "gemini"}:
        raise ValueError("provider must be gpt, claude, or gemini")
    leaf = root / "src" / provider / document
    if not leaf.resolve().is_relative_to(root / "src" / provider):
        raise ValueError("document resolves outside its provider")
    return leaf


def research_handoff(root: Path, value: str, provider: str | None = None,
                     document: str | None = None) -> None:
    """A supplied research dossier is a readable file inside the checkout.

    It carries leads, never verification. A dossier that carries the generated
    block of `scripts/_proper_handoff.py` must carry it as the counterpart's
    records derive it now, so a run is never seeded on pointers, digests or an
    architecture that have since moved; the hand-written rest is not checked.
    """
    if value == "none":
        return
    path = Path(value)
    if path.is_absolute() or any(part in {"..", ""} for part in value.split("/")):
        raise ValueError("research handoff must be a repository-relative path")
    if not (root / path).resolve().is_relative_to(root.resolve()) or not (root / path).is_file():
        raise ValueError(f"research handoff {value} is not a file in this checkout")
    import _proper_handoff

    text = (root / path).read_text(encoding="utf-8")
    if provider is not None and document is not None and _proper_handoff.BEGIN in text:
        _proper_handoff.check(root / path, _proper_handoff.render(root, provider, document))


def scope(root: Path, provider: str, document: str, *, expected_language: str | None = None,
          handoff: str | None = None) -> str:
    catalog = identity(root, document)
    if expected_language is not None and expected_language != language(root, document):
        raise ValueError(f"run language {expected_language} is not this identity's publication "
                         f"language {language(root, document)} (release/site-languages.toml); "
                         "seed a new run")
    if handoff is not None:
        research_handoff(root, handoff, provider, document)
    leaf_path(root, provider, document)
    plan = (root / "guidance/liturgy/propers-production-plan.md").read_text()
    needle = f"provider `{provider}`, identity `{document}`."
    if not any(line.startswith("- Authorized ")
               and not line.startswith("- Authorized reference-only ") and needle in line
               for line in plan.splitlines()):
        raise ValueError("production plan has no authorization for this exact provider and identity")
    if "/postconciliar/" in document:
        registry = root / "src" / provider / document.split("/propers/")[0] / "propers/registry"
        if not registry.is_dir():
            raise ValueError("postconciliar edition-locale has no owning registry")
    return catalog


def manifest(leaf: Path) -> dict:
    data = load_manifest(leaf / "proper-components.toml")
    if data.get("schema") != 2:
        raise ValueError("proper-study requires component schema 2; use legacy proper for schema 1")
    return data


def reference_only_contract(root: Path, provider: str, document: str, *,
                            require_manifest: bool) -> None:
    """Bind an explicitly authorized locator-only production to its audit records."""
    leaf = leaf_path(root, provider, document)
    plan = root / "guidance/liturgy/propers-production-plan.md"
    authorization = re.compile(
        r"- Authorized reference-only \d{4}-\d{2}-\d{2}: provider `"
        + re.escape(provider) + r"`, identity `" + re.escape(document) + r"`\.")
    authorized = plan.is_file() and any(
        authorization.fullmatch(line) for line in plan.read_text().splitlines())
    records = {name: (leaf / name).read_text().splitlines() if (leaf / name).is_file() else []
               for name in REFERENCE_ONLY_RECORDS}
    path = leaf / "proper-components.toml"
    data = tomllib.loads(path.read_text()) if path.is_file() else {}
    requested = data.get("appointed_text_completeness") == "reference-only" or any(
        lines and lines[0] == REFERENCE_ONLY_DECLARATION for lines in records.values())
    if not authorized and not requested:
        return
    if not authorized:
        raise ValueError("reference-only requires production-plan authorization for this exact provider and identity")
    import _site_languages

    if not _site_languages.collection_identity(document, language_root(root)).startswith(
            "liturgy/roman-rite/1962/propers/"):
        raise ValueError("reference-only production requires the 1962 proper profile")
    declaration = re.compile(r"appointed_text_completeness\s*=")
    for name, lines in records.items():
        declarations = [line for line in lines if declaration.match(line)]
        if (not lines or lines[0] != REFERENCE_ONLY_DECLARATION
                or declarations != [REFERENCE_ONLY_DECLARATION]):
            raise ValueError(f"reference-only requires one literal first-line declaration in {name}")
    if require_manifest or path.is_file():
        if data.get("schema") != 2 or data.get("appointed_text_completeness") != "reference-only":
            raise ValueError("reference-only requires a matching schema-2 component manifest")


def components(root: Path, provider: str, document: str, phase: str,
               edition: str | None = None) -> None:
    arguments = [sys.executable, str(root / "tools/check-proper-components"),
                 "--root", str(root), "--provider", provider,
                 "--document", document, "--phase", phase]
    if edition:
        arguments.extend(["--edition", edition])
    run(root, *arguments)


def render_inputs(root: Path, provider: str, document: str) -> dict[str, str]:
    paths: set[Path] = set()
    leaf = leaf_path(root, provider, document)
    paths.update(path for path in leaf.rglob("*") if path.suffix in {".tex", ".sty", ".cls", ".bib"})
    paths.add(leaf / "proper-components.toml")
    formatted = format_contract(manifest(leaf))
    for mode, suffix in EDITIONS.items():
        recorder = root / "build" / provider / f"{document}{suffix}.fls"
        if not recorder.is_file():
            raise ValueError(f"missing build recorder: {recorder.relative_to(root)}")
        cwd = root / "src" / provider
        recorded: set[Path] = set()
        for line in recorder.read_text().splitlines():
            if line.startswith("PWD "):
                cwd = Path(line[4:])
            elif line.startswith("INPUT "):
                path = Path(line[6:])
                path = (cwd / path).resolve() if not path.is_absolute() else path.resolve()
                if path.is_relative_to(root / "src") and path.is_file():
                    paths.add(path)
                    recorded.add(path)
        if formatted:
            entry = leaf / ("main.tex" if mode == "research" else mode + ".tex")
            semantic = include_graph(entry, leaf, root / "src" / provider)
            unexpected = sorted(
                path.relative_to(root).as_posix() for path in recorded - semantic
                if path.suffix in {".tex", ".sty", ".cls", ".bib"}
            )
            missing = sorted(path.relative_to(root).as_posix() for path in semantic - recorded)
            if unexpected or missing:
                details = []
                if unexpected:
                    details.append("recorder-only: " + ", ".join(unexpected))
                if missing:
                    details.append("semantic-only: " + ", ".join(missing))
                raise ValueError(f"{mode} recorder disagrees with the semantic source graph ("
                                 + "; ".join(details) + ")")
    for path in paths:
        validate_liturgical_family(leaf, root / "src" / provider, path)
    return {str(path.relative_to(root)): digest(path)
            for path in sorted(paths) if path.is_file()}


def artifact_state(root: Path, provider: str, document: str) -> dict:
    """The build receipt: what snapshot records and the visual seal binds.

    Under the presentation contract, `pagination_evidence` binds the study's
    and the concise edition's .aux graphs. Their zref labels carry the
    physical-page markers that the component gate checks, so the gate judges
    the same marker evidence that accompanied the reviewed PDFs. The .aux holds
    no path or clock, so identical builds give identical bytes in any checkout.

    The TeX .log is still read by the gate, which refuses unsettled references,
    but it is not digested. Schema 1 digested it. That tied a receipt to one
    pdfTeX run in one checkout: the log records the start minute, the TeX
    version, and absolute build and texmf paths wrapped at 79 columns, and its
    memory statistics count characters of those paths. Normalizing the root
    would not remove these. The only part of the log that bears on pagination is
    the settledness check, and that has one value whenever the gate passes, so a
    digest of it would prove nothing.
    """
    files = {}
    for mode, suffix in EDITIONS.items():
        path = root / "build" / provider / f"{document}{suffix}.pdf"
        if not path.is_file():
            raise ValueError(f"missing {mode} PDF: {path.relative_to(root)}")
        files[str(path.relative_to(root))] = digest(path)
    result = {"schema": RECEIPT_SCHEMA, "provider": provider, "document": document,
              "pdfs": files, "render_inputs": render_inputs(root, provider, document)}
    if presentation_contract(manifest(leaf_path(root, provider, document))):
        evidence = set()
        for mode in ("research", "synthesis"):
            base = root / "build" / provider / f"{document}{EDITIONS[mode]}"
            evidence.update(pagination_aux_files(base.with_suffix(".aux")))
        result["pagination_evidence"] = {
            str(path.relative_to(root)): digest(path) for path in sorted(evidence)}
    return result




def bound_evidence(root: Path, bindings: Path, *, metadata_only: bool = False) -> set[Path]:
    """Follow the source library's exact ancestry, including available payloads."""
    ids = [item["source_id"] for item in tomllib.loads(bindings.read_text()).get("bindings", [])]
    return source_evidence(root, ids, metadata_only=metadata_only)


_SOURCE_LIBRARY_TOOL = None
_HELD_LIBRARY: dict[Path, object] = {}


def _source_library(root: Path, *, metadata_only: bool = False):
    """The owner and its library, held while the exact same tree is asked for.

    One print seal asks several times. The entry name is the tree's identity,
    so a source edited between two questions is loaded again.
    """
    global _SOURCE_LIBRARY_TOOL
    if _SOURCE_LIBRARY_TOOL is None:
        loader = importlib.machinery.SourceFileLoader("proper_study_sources", str(ROOT / "tools/source-library"))
        spec = importlib.util.spec_from_loader(loader.name, loader)
        library_tool = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = library_tool
        spec.loader.exec_module(library_tool)
        _SOURCE_LIBRARY_TOOL = library_tool
    library_tool = _SOURCE_LIBRARY_TOOL
    root = root.resolve()
    if metadata_only:
        # Records are read as the caller names them, not all 170,000 up front.
        return library_tool, library_tool.named_library(root)
    entry = library_tool._library_cache_entry(root, False)
    if entry is not None and entry in _HELD_LIBRARY:
        return library_tool, _HELD_LIBRARY[entry]
    _HELD_LIBRARY.clear()
    library = library_tool.load_library(
        root, check_binding_fingerprints=False, _cache_entry=entry)
    if entry is not None:
        _HELD_LIBRARY[entry] = library
    return library_tool, library


def source_evidence(root: Path, ids, role: str = "bound evidence", *,
                    metadata_only: bool = False) -> set[Path]:
    """Source ancestry, with available payloads only for historical print seals."""
    ids = list(ids)
    if not ids:
        return set()
    if metadata_only:
        from _document_schema import evidence_metadata
        return evidence_metadata(root, [], source_ids=ids)
    library_tool, library = _source_library(root, metadata_only=metadata_only)
    paths, visited = set(), set()
    while ids:
        source_id = ids.pop()
        if source_id in visited:
            continue
        visited.add(source_id)
        if source_id not in library.records:
            raise ValueError(f"unregistered {role}: {source_id}")
        record = library.records[source_id]
        paths.add(record.path)
        ids.extend(library_tool._dependency_ids(record))
        payload = record.data.get("path")
        if payload and not metadata_only:
            path = (root / payload).resolve()
            if not path.is_relative_to(root):
                raise ValueError("source payload escapes repository")
            if path.is_file():
                paths.add(path)
            elif record.data.get("storage") == "tracked":
                raise ValueError(f"missing tracked source payload: {payload}")
    return paths


def binding_digest(binding: dict) -> str:
    """Pin the local use as well as the source: role, loci, states and context."""
    if not isinstance(binding, dict):
        raise ValueError("source-bindings.toml requires binding tables")
    try:
        canonical = json.dumps(binding, sort_keys=True, separators=(",", ":"))
    except TypeError as error:
        raise ValueError("source binding values must follow the source-library schema") from error
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def source_admission_computation_inputs(root: Path) -> dict[str, str]:
    return {name: digest(root / name) for name in SOURCE_ADMISSION_INPUTS}


def source_dispositions(root: Path, provider: str, document: str, *,
                        metadata_only: bool = False, narrow: bool = False,
                        admitted_edges_out: list[dict] | None = None) -> set[Path]:
    """Reconcile research bindings with reusable holdings and fragment admission.

    This is a workflow contract, not an extension of the frozen source schemas.
    An inspected artifact is L2 evidence; only the Catena owner's validated
    passage/Scripture edge establishes L3. Deferred rows are the durable queue,
    with stable keys, exact witness pins and the concrete criteria still missing.
    """
    leaf = leaf_path(root, provider, document)
    path = leaf / SOURCE_DISPOSITIONS
    if not path.is_file():
        raise ValueError(f"missing reusable-source handoff: {SOURCE_DISPOSITIONS}")
    data = tomllib.loads(path.read_text())
    if (set(data) != {"schema", "contract", "document", "numbering", "sources"}
            or type(data.get("schema")) is not int or data["schema"] != 1
            or data.get("contract") != SOURCE_DISPOSITIONS_SCHEMA
            or data.get("document") != document or data.get("numbering") != "vulgate"
            or not isinstance(data.get("sources"), list)):
        raise ValueError(f"{SOURCE_DISPOSITIONS} requires schema 1, contract "
                         f"{SOURCE_DISPOSITIONS_SCHEMA}, this document, vulgate numbering and sources[]")
    binding_path = leaf / "research/source-bindings.toml"
    bindings = tomllib.loads(binding_path.read_text()).get("bindings", [])
    if not isinstance(bindings, list):
        raise ValueError("source-bindings.toml requires bindings[]")
    library_tool, library = _source_library(root, metadata_only=metadata_only)
    covered, keys, admitted, paths = set(), set(), set(), set()
    ceilings = None
    evidence_ids = set()
    required = {"id", "binding_index", "binding_sha256", "source_id", "locus", "relationship", "disposition", "reason"}
    allowed = required | {"source_fingerprint", "passage_ids", "scripture_extents", "missing_criteria"}
    commentary = {"direct-exegesis", "analogue", "doctrinal-illumination", "liturgical-commentary"}

    def strings(value) -> bool:
        return isinstance(value, list) and all(isinstance(one, str) and one.strip() for one in value)

    def ancestry(identifier: str) -> set[str]:
        pending, found = [identifier], set()
        while pending:
            current = pending.pop()
            if current not in found:
                if current not in library.records:
                    raise ValueError(f"unregistered reusable-source evidence: {current}")
                found.add(current)
                pending.extend(library_tool._dependency_ids(library.records[current]))
        return found

    vulgata_book_indexes: list[Path] | None = None

    def canonical_evidence(extent) -> None:
        nonlocal vulgata_book_indexes
        if narrow:
            return
        # These exact canonical bytes bound candidate and admitted Scripture
        # endpoints, including analogues outside this leaf's appointments.
        if vulgata_book_indexes is None:
            vulgata_book_indexes = list((root / "src/sources/works").glob(
                "*/*vulgata-clementina*/editions/*/artifacts/book-index-*/book-index.tsv"))
        paths.update(vulgata_book_indexes)
        for chapter in (extent.first_chapter, extent.last_chapter):
            path = root / _catena.BIBLES_RELATIVE / _catena.CANONICAL_BIBLE / "chapters" / extent.token / f"{chapter}.json"
            if path.is_file():
                paths.add(path)

    for ordinal, item in enumerate(data["sources"], 1):
        label = f"{SOURCE_DISPOSITIONS}: sources[{ordinal}]"
        if not isinstance(item, dict) or not required <= set(item) or set(item) - allowed:
            raise ValueError(f"{label} has missing or unknown fields")
        if any(not isinstance(item[name], str) or not item[name].strip()
               for name in required - {"binding_index"}):
            raise ValueError(f"{label} requires nonempty string identity, locus, relationship, disposition and reason")
        key = item["id"]
        if not isinstance(key, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key) or key in keys:
            raise ValueError(f"{label} requires a unique stable kebab-case id")
        keys.add(key)
        index = item["binding_index"]
        if type(index) is not int or not 1 <= index <= len(bindings):
            raise ValueError(f"{label} binding_index must name an existing one-based binding")
        binding = bindings[index - 1]
        if item["binding_sha256"] != binding_digest(binding):
            raise ValueError(f"{label} binding_sha256 disagrees with bindings[{index}]; "
                             "reconcile the changed role, loci, states and context")
        source_id = item["source_id"]
        if source_id != binding.get("source_id"):
            raise ValueError(f"{label} source_id disagrees with bindings[{index}]")
        covered.add(index)
        relationship, disposition = item["relationship"], item["disposition"]
        if relationship not in commentary | {"not-commentary", "lead"}:
            raise ValueError(f"{label} has an unknown Scripture relationship")
        if disposition not in {"admitted", "deferred", "rejected", "not-commentary", "lead"}:
            raise ValueError(f"{label} has an unknown admission disposition")
        if not strings(binding.get("states", [])):
            raise ValueError(f"{label} binding states must be a string list")
        states = set(binding.get("states", []))
        record = library.records.get(source_id)
        if record is None:
            raise ValueError(f"{label} names an unregistered source: {source_id}")
        passages, extents, missing = (item.get(name, []) for name in
                                      ("passage_ids", "scripture_extents", "missing_criteria"))
        if not strings(passages) or not strings(missing) or not isinstance(extents, list):
            raise ValueError(f"{label} passage_ids/missing_criteria must be string lists and scripture_extents an array")
        if disposition == "lead":
            if (relationship != "lead" or binding.get("role") != "lead"
                    or states - {"cataloged"} or item.get("source_fingerprint") is not None
                    or passages or extents or missing):
                raise ValueError(f"{label} lead requires an explicitly uninspected, catalog-only lead binding")
            continue
        if relationship == "lead" or binding.get("role") == "lead":
            raise ValueError(f"{label} cannot turn an uninspected lead into used evidence")
        exact = library_tool._exact_artifacts(library, record)
        if (record.record_type not in {"artifact", "segment", "passage", "corpus"}
                or not exact or any(not re.fullmatch(r"[0-9a-f]{64}", str(one.data.get("sha256", "")))
                                    for one in exact)):
            raise ValueError(f"{label} used evidence requires an exact hashed artifact, segment, passage or corpus; "
                             "catalog-only bibliography is a lead")
        if not states & {"acquired", "searched", "inspected", "verified"}:
            raise ValueError(f"{label} used evidence cannot remain catalog-only")
        if (binding.get("role") in {"direct-witness", "reception"} or relationship in commentary) and not states & {"inspected", "verified"}:
            raise ValueError(f"{label} claim-carrying witness requires actual inspection")
        fingerprint = library_tool.source_fingerprint(library, source_id)
        if binding.get("source_fingerprint") != fingerprint or item.get("source_fingerprint") != fingerprint:
            raise ValueError(f"{label} requires the current reviewed binding source_fingerprint; reread changed evidence")
        evidence_ids.add(source_id)
        if disposition == "not-commentary":
            if relationship != "not-commentary" or passages or extents or missing:
                raise ValueError(f"{label} not-commentary requires that relationship and no fragment claims")
            continue
        if relationship not in commentary:
            raise ValueError(f"{label} commentary admission requires its actual Scripture relationship")
        import _catena
        if disposition in {"deferred", "rejected"}:
            if not missing or passages or not extents and "scripture-extent" not in missing:
                raise ValueError(f"{label} deferred/rejected commentary requires concrete missing_criteria and "
                                 "canonical scripture_extents (or scripture-extent explicitly unresolved)")
            if extents and ceilings is None:
                ceilings = _catena._chapter_ceiling(root)
            for value in extents:
                extent = _catena._extent(value)
                if (extent is None or not isinstance(value["token"], str)
                        or any(type(value[name]) is not int for name in _catena.EXTENT_FIELDS - {"token"})):
                    raise ValueError(f"{label} has a malformed canonical Scripture extent")
                errors = _catena._extent_errors(root, label, extent, ceilings)
                if errors:
                    raise ValueError("\n".join(errors))
                canonical_evidence(extent)
            continue
        if not passages or extents or missing:
            raise ValueError(f"{label} admitted requires passage_ids; Scripture extents derive only from the canonical edge")
        parent_ids = {one.record_id for one in exact} if record.record_type == "corpus" else {source_id}
        for passage_id in passages:
            passage = library.records.get(passage_id)
            if passage is None or passage.record_type != "passage":
                raise ValueError(f"{label} admission requires an existing passage: {passage_id}")
            if not parent_ids & ancestry(passage_id):
                raise ValueError(f"{label} admitted passage is not controlled by its bound witness: {passage_id}")
            if "verified" not in passage.data.get("states", []):
                raise ValueError(f"{label} admitted passage has not been verified: {passage_id}")
            admitted.add(passage_id)
    omitted = sorted(set(range(1, len(bindings) + 1)) - covered)
    if omitted:
        raise ValueError(f"{SOURCE_DISPOSITIONS} omits source bindings: {omitted}")
    paths.update(source_evidence(root, evidence_ids | admitted, "reusable-source evidence",
                                 metadata_only=metadata_only))
    if admitted:
        import _catena
        edges = _catena.edges_naming(root, admitted)
        mapped = {item.get("passage_id") for item in edges.get("fragments", []) if isinstance(item, dict)}
        if admitted - mapped:
            raise ValueError("admitted passages lack a canonical Scripture edge: " + ", ".join(sorted(admitted - mapped)))
        selected = sorted(
            (item for item in edges["fragments"] if item.get("passage_id") in admitted),
            key=lambda item: item["passage_id"],
        )
        if narrow:
            if ceilings is None:
                ceilings = _catena._chapter_ceiling(root)
            for item in selected:
                for extent in _catena.fragment_extents(item):
                    errors = _catena._extent_errors(root, item["passage_id"], extent, ceilings)
                    if errors:
                        raise ValueError("Catena admission failed:\n" + "\n".join(errors))
            if admitted_edges_out is not None:
                admitted_edges_out.extend(selected)
        else:
            # This leaf answers for the rows it admits. The whole register is
            # held by the repository's own Catena check.
            errors = _catena.validate(root, passage_ids=admitted, edges=edges)
            if errors:
                raise ValueError("Catena admission failed:\n" + "\n".join(errors))
        # Anthology passages can name a constituent work outside their source
        # controller's ancestry. Its attribution, language and date also count.
        paths.update(source_evidence(root, {item["work_id"] for item in selected}, "admitted commentary work",
                                     metadata_only=metadata_only))
        if not narrow:
            for item in selected:
                for extent in _catena.fragment_extents(item):
                    canonical_evidence(extent)
            paths.update(root / name for name in (*_catena.edges_paths(root), _catena.ALIASES_RELATIVE,
                                                 _catena.ABSENCES_RELATIVE) if (root / name).is_file())
    if metadata_only:
        # An ancestor reached only through the evidence closure is still held
        # to its own schema, as when every record was loaded.
        for one in sorted(paths):
            if one.suffix == ".toml" and one.is_relative_to(library.source_root):
                library.records.read(one)
    relevant = {str(one.relative_to(root)) + ": " for one in paths | {binding_path}}
    errors = [error for error in library.errors if any(error.startswith(prefix) for prefix in relevant)]
    if errors:
        raise ValueError("invalid reusable-source evidence:\n" + "\n".join(errors))
    return paths


def research_dependencies(root: Path, provider: str, document: str, *,
                          metadata_only: bool = False,
                          registries_out: set[Path] | None = None) -> set[Path]:
    """The declared evidence outside the leaf.

    With `registries_out`, a registry that is sealed by its used rows goes there
    and is not in the result.
    """
    leaf = leaf_path(root, provider, document)
    record = leaf / "research/review-dependencies.toml"
    declared = tomllib.loads(record.read_text()).get("paths")
    if not isinstance(declared, list) or any(not isinstance(item, str) for item in declared):
        raise ValueError("research/review-dependencies.toml requires paths = [repository-relative evidence paths]")
    canonical_owner = (postconciliar_shared_owner(root, provider, document)
                       if "/postconciliar/" in document else None)
    paths, shared_owner = set(), False
    for name in declared:
        path = root / name
        if Path(name).is_absolute() or ".." in Path(name).parts or (not metadata_only and not path.exists()):
            raise ValueError(f"unsafe or missing evidence dependency: {name}")
        validate_liturgical_family(leaf, root / "src" / provider, path)
        if not path.resolve().is_relative_to(root / "src"):
            raise ValueError("evidence dependencies must name tracked source owners under src/")
        resolved = path.resolve()
        if canonical_owner is not None and (resolved == canonical_owner
                                             or resolved.is_relative_to(canonical_owner)):
            shared_owner = True
        if registries_out is not None and path.is_file() and sealed_by_rows(name):
            registries_out.add(path)
            continue
        if metadata_only:
            from _document_schema import evidence_metadata
            selected = evidence_metadata(root, [path])
        else:
            selected = [path] if path.is_file() else [item for item in path.rglob("*") if item.is_file()]
        if not selected:
            raise ValueError(f"empty evidence dependency: {name}")
        for item in selected:
            validate_liturgical_family(leaf, root / "src" / provider, item)
        if registries_out is not None:
            held = {item for item in selected if sealed_by_rows(item.relative_to(root).as_posix())}
            registries_out.update(held)
            selected = set(selected) - held
        paths.update(selected)
    if "/postconciliar/" in document and not shared_owner:
        raise ValueError("postconciliar research must bind its edition's canonical shared Missal formulary owner")
    return paths


# Registries that every guide shares. A `proper-study-v7` seal binds the rows this leaf uses,
# because the rest of each file changes whenever any other guide is worked on. For each table
# the entry says which fields identify a row, and by what kind of name (`UsedNames`). None marks
# prose and audit counts that no row depends on. A table this list does not name is sealed whole.
_BY_MASS = (("mass", "mass"),)
_MASS_ENTRIES = {"entries": _BY_MASS}
_CHRONOLOGY = "src/sources/chronology/"
_COMMENTARY = "src/sources/commentary/"
_INVENTORIES = "src/sources/inventories/"
_CALENDARS = "src/sources/calendars/"
_CALENDAR_PROPERS = {
    "sections.*.masses": (("mass", "key"),), "sections.*.reader_notes": None,
    "proper_order_exceptions": _BY_MASS, "conventions": None, "open_collation_items": None}
_CALENDAR_RUBRICS = {
    # A day's rank decides which of the rows for dated celebrations is its own, so all are kept.
    "assignment": (("mass", "keys"), ("mass-pattern", "key_matches"), ("stated", "dated")),
    "appointed_across": (("mass", "keys"), ("mass", "prints.mass")),
    "overrides": (("mass", "key"), ("mass", "omitted_when_with")),
    "worked_cases": (("mass", "expect.winner"), ("mass", "expect.commemorated")),
    "mass_choices": (("mass", "among.mass"),), "dedication_anniversary_context": None,
    "known_absences": None, "not_decided_here": None, "unsettled": None, "divergences": None}
# An Ordinary holds locators, not texts. What a guide takes from it is the appointed Preface and
# Communicantes, the rules for Gloria and Creed, and the elements and witnesses it names; the rest
# lays out the reader's page.
_ORDO = {"lesson_frames": _BY_MASS, "special_mass_frames": _BY_MASS,
         "sections.elements": (("id", "key"),), "witnesses": (("id", "id"),),
         "restricted_witnesses": (("id", "id"),), "ordinary_witness_links": (("id", "source_id"),),
         **dict.fromkeys(("not_decided_here", "spanish_absences", "undated", "slots", "moved",
                          "dismissal", "absences", "variants", "proper_rites", "ordinary_usage",
                          "lesson_frame_cues"))}
_SCOPED = (("scripture", "scope"),)
REGISTRY_ROWS: dict[str, dict[str, tuple | None]] = {
    _COMMENTARY + "fragment-loci.yaml": {
        "author_aliases": (("author", "source_library"), ("author", "harvest")),
        "parallels": (("id", "passage_ids"),), "fragments": (("id", "passage_id"),), "shards": None},
    _COMMENTARY + "fragment-loci/*.yaml": {"fragments": (("id", "passage_id"),)},
    _COMMENTARY + "held-passage-review.yaml": {"reviews": (("id", "passage_id"),)},
    _COMMENTARY + "work-extents.yaml": {"extents": (("id", "work_id"),)},
    _COMMENTARY + "translation-absences.yaml": {
        "absences": (("id", "work_id"),), "also_found": (("id", "work_id"),)},
    _COMMENTARY + "work-aliases.yaml": {
        "review.*": (("id", "work_id"), ("titled", "work"), ("titled", "title"),
                     ("titled", "titles"), ("author", "also")),
        "groups": (("titled", "work"), ("titled", "titles"))},
    _COMMENTARY + "passage-commentary-index.yaml": {"passages": (("scripture", "passage"),)},
    _COMMENTARY + "septuagint-native-fragments.yaml": {
        "fragments": (("id", "passage_id"), ("id", "artifact_id"))},
    _COMMENTARY + "mass-commentary-corpus.yaml": {
        "masses": (("mass", "calendar+mass_key"),), "passages": (("mass", "masses"),),
        "refused_loci": _BY_MASS, "corpus": (("id", "work_id"),), "lead_scope_counts": None,
        "chapter_matched_passages": None, "misrouted_citations": None},
    _INVENTORIES + "author-standing-v1.toml": {
        "persons": (("namespace", "namespaces"), ("author", "names")),
        "corporate_authors": (("id", "work_id"),)},
    _INVENTORIES + "source-containment-v1.toml": {
        "identities": (("id", "work_id"),), "not_containers": (("id", "id"),),
        "containers": (("id", "id"), ("within", "constituents", ("id", "work_id")))},
    _INVENTORIES + "catena-whole-work-reviews-v1.toml": {
        "expressions": (("id", "work_id"), ("id", "edition_id"), ("id", "artifact_id"))},
    _INVENTORIES + "missal-expected-targets-v1.toml": {
        "slices": None, "boundaries": None, "targets": (("mass", "calendar_mass_key"),)},
    _INVENTORIES + "missal-designators-v1.toml": {
        "missals": (("id", "key"),), "leads": (("id", "key"),), "not_listed": None},
    _INVENTORIES + "roman-1962-proper-latin-provenance-v1.toml": _MASS_ENTRIES,
    _INVENTORIES + "postconciliar-proper-latin-provenance-v1.toml": _MASS_ENTRIES,
    _INVENTORIES + "roman-1962-missal-witness-links-v1.toml": _MASS_ENTRIES,
    _INVENTORIES + "postconciliar-missal-witness-links-v1.toml": _MASS_ENTRIES,
    _INVENTORIES + "postconciliar-emissal-proper-links-v1.toml": {
        **_MASS_ENTRIES, "unmapped": _BY_MASS},
    _INVENTORIES + "roman-1962-proper-translations-v1.toml": {
        **_MASS_ENTRIES, "execution_sources": (("mass", "target"),),
        "name_execution_sources": (("mass", "target"),)},
    _INVENTORIES + "postconciliar-proper-translations-v1.toml": {
        **_MASS_ENTRIES, "untranslated": _BY_MASS, "english_quarantine.baseline": _BY_MASS},
    _INVENTORIES + "roman-1962-ordo-missae-v1.toml": _ORDO,
    _INVENTORIES + "postconciliar-ordo-missae-v1.toml": _ORDO,
    _CALENDARS + "roman-1962/propers.yaml": _CALENDAR_PROPERS,
    _CALENDARS + "postconciliar/propers.yaml": _CALENDAR_PROPERS,
    _CALENDARS + "roman-1962/rubrics.yaml": _CALENDAR_RUBRICS,
    _CALENDARS + "postconciliar/rubrics.yaml": _CALENDAR_RUBRICS,
    _CALENDARS + "roman-1962/titles.yaml": {"titles": (("mass", "*"),)},
    _CALENDARS + "postconciliar/titles.yaml": {"titles": (("mass", "*"),)},
    _CHRONOLOGY + "events.yaml": {"events": (("id", "id"),)},
    _CHRONOLOGY + "composition.yaml": {"units": (("id", "id"), *_SCOPED)},
    _CHRONOLOGY + "bindings.yaml": {"bindings": (("id", "event"), *_SCOPED)},
    _CHRONOLOGY + "gaps.yaml": {"gaps": _SCOPED},
    _CHRONOLOGY + "orientation.yaml": {
        "subject_labels": (("id", "*"),), "contexts": _SCOPED, "settings": (("id", "*"),),
        "calendar_estimates": (("id", "subject"),)},
}
# Beside these, a provider's edition registry: a table row is this leaf's when it names the
# leaf's slug, a paragraph when it names this formula or none. A paragraph that names several,
# or that lists what the production plan authorizes, grows with every guide.
EDITION_REGISTRY_RE = re.compile(
    r"src/[a-z]+/liturgy/roman-rite/[^/]+/[^/]+/propers/registry/[^/]+\.md")
# The scalars that decide how a row is read. Dates, counts and descriptions are not among them.
REGISTRY_READING_KEYS = ("schema", "numbering", "calendar", "psalm_numbering",
                         "translations_schema", "greek_edition_id", "default_profile")
SOURCE_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._+-]*[A-Za-z0-9]")
FORMULA_KEY_RE = re.compile(r"\bPC-[A-Z]+\d+")


def registry_code(slug: str) -> str:
    """The id a leaf's slug begins with: `06`, `F03`, `PC-S05`."""
    parts = slug.upper().split("-")
    return "-".join(parts[:2]) if parts[0] == "PC" else parts[0]


def calendar_code(root: Path, code: str) -> str | None:
    """The id a calendar gives a General Calendar feast: `PC-G03` is its `pc-12-08`."""
    registry = root / "guidance/liturgy/postconciliar-propers-registry.md"
    if not code.startswith("PC-") or not registry.is_file():
        return None
    row = re.search(rf"^\| {re.escape(code)} \| `[^`]+` \| ([A-Z][a-z]+ \d{{1,2}}) \|",
                    registry.read_text(encoding="utf-8"), re.MULTILINE)
    return row and datetime.datetime.strptime(f"2000 {row[1]}", "%Y %B %d").strftime("pc-%m-%d")


def registry_tables(name: str) -> dict[str, tuple | None] | None:
    """How the shared registry at this repository path is divided, or None for any other file."""
    if name in REGISTRY_ROWS:
        return REGISTRY_ROWS[name]
    parent, _, leaf = name.rpartition("/")
    return REGISTRY_ROWS.get(f"{parent}/*{Path(leaf).suffix}")


def sealed_by_rows(name: str) -> bool:
    return registry_tables(name) is not None or EDITION_REGISTRY_RE.fullmatch(name) is not None


def _registry(root: Path, path: Path) -> dict:
    """One registry, parsed; the parsed form is kept by content, because the largest hold 11 MB."""
    import _parsed_cache

    if path.suffix == ".toml":
        cache = _parsed_cache.Records(root)
        try:
            data, _ = cache.load(str(path))
        finally:
            cache.close()
    else:
        import yaml

        data = _parsed_cache.load_yaml(path, root, yaml)
    if not isinstance(data, dict):
        raise ValueError(f"shared registry is not a table: {path.relative_to(root)}")
    return data


class UsedNames:
    """What this leaf's own research records name, by the kinds registries identify rows with.

    A source brings its edition and work with it, because a registry may describe either: a
    bound or cited source by its declared ancestry, any other by the parts of its id. A Mass
    brings the Masses whose formularies it takes texts from, and those that the formulary it
    shares with its sister Masses (`formularies`) names.
    """

    SOURCE_KINDS = frozenset({"work", "edition", "artifact", "segment", "passage", "corpus"})

    def __init__(self, root: Path, leaf: Path, records, formularies=()) -> None:
        self.root = root
        self.leaf = leaf
        self.slug = leaf.name
        self.text = self._read(records)
        self.ids = set(SOURCE_ID_RE.findall(self.text))
        self.ids.update(f"work.{author}.{work}" for author, work in
                        re.findall(r"src/sources/works/([a-z0-9-]+)/([a-z0-9-]+)", self.text))
        sources = [name.split(".") for name in self.ids
                   if name.split(".")[0] in self.SOURCE_KINDS and name.count(".") > 1]
        self.ids.update(f"work.{parts[1]}.{parts[2]}" for parts in sources)
        self.ids.update(f"edition.{'.'.join(parts[1:4])}" for parts in sources if len(parts) > 3)
        self._ancestry(leaf)
        self.namespaces = {parts[1] for parts in (name.split(".") for name in self.ids)
                           if len(parts) > 2 and parts[0] in self.SOURCE_KINDS}
        self.words = f" {self._folded(self.text)} "
        chronology = tomllib.loads((leaf / "research/chronology.toml").read_text(encoding="utf-8"))
        self.calendar = chronology.get("calendar")
        self.chapters = {(token, int(chapter)) for item in chronology.get("elements", [])
                         for token, chapter in (locus.split(".")[:2] for locus in item.get("loci", []))
                         if chapter.isdigit()}
        self.books = {token for token, _ in self.chapters}
        self.own_rows: set[str] = set()
        self.masses = self._masses(chronology.get("mass"), f"{self.text}\n{self._read(formularies)}")

    @staticmethod
    def _read(records) -> str:
        return "\n".join(path.read_text(encoding="utf-8", errors="replace") for path in sorted(records)
                         if path.suffix in {".toml", ".md", ".tex", ".txt", ".yaml", ".json"})

    def _ancestry(self, leaf: Path) -> None:
        library_tool, library = _source_library(self.root, metadata_only=True)
        bindings = tomllib.loads((leaf / "research/source-bindings.toml").read_text(encoding="utf-8"))
        pending = [item["source_id"] for item in bindings.get("bindings", [])]
        pending.extend(_chronology_cited_sources(leaf / "research/chronology.toml"))
        seen = set()
        while pending:
            name = pending.pop()
            if name in seen:
                continue
            seen.add(name)
            record = library.records.get(name)
            if record is None:
                raise ValueError(f"unregistered source named by the research: {name}")
            pending.extend(library_tool._dependency_ids(record))
        self.ids.update(seen)

    def _masses(self, own: str | None, text: str) -> set[str]:
        calendar = self.root / _CALENDARS / str(self.calendar) / "propers.yaml"
        if not calendar.is_file():
            return {own} if own else set()
        rows = {row["key"]: row for section in _registry(self.root, calendar).get("sections", {}).values()
                for row in section.get("masses", [])}
        # A bare word such as "ascension" is prose; a quoted key is a reference.
        quoted = set(re.findall(r"[`\"']([a-z0-9]+(?:-[a-z0-9]+)*)[`\"']", text))
        # The chronology may state the formula ("PC-S03-A"); the calendar row states its registry id.
        code = registry_code(self.slug)
        codes = {code.casefold(), calendar_code(self.root, code)}
        self.own_rows = {key for key, row in rows.items()
                         if key == own or str(row.get("registry", "")).casefold() in codes}
        named = quoted & rows.keys() | self.own_rows | ({own} if own else set())
        pending, found = list(named), set()

        def sources(node):
            if isinstance(node, dict):
                taken = node.get("takes_from")
                if isinstance(taken, dict) and isinstance(taken.get("mass"), str):
                    yield taken["mass"]
                for value in node.values():
                    yield from sources(value)
            elif isinstance(node, list):
                for value in node:
                    yield from sources(value)

        while pending:
            key = pending.pop()
            if key not in found:
                found.add(key)
                pending.extend(sources(rows.get(key)))
        return found

    @functools.cached_property
    def _book_tokens(self) -> dict[str, str]:
        import _canon

        return {book["name"]: book["token"] for book in _canon.books(self.root)}

    @staticmethod
    def _folded(text: str) -> str:
        return " ".join(re.findall(r"\w+", text.casefold()))

    def uses(self, kind: str, value) -> bool:
        """Whether a registry field of this kind names something the leaf uses."""
        if isinstance(value, list):
            return any(self.uses(kind, one) for one in value)
        if kind == "scripture" and isinstance(value, dict):
            chapter = value.get("chapter")
            return value.get("book") in self.books if chapter is None else any(
                book == value.get("book") and chapter <= used <= value.get("through", chapter)
                for book, used in self.chapters)
        if kind == "stated":
            return bool(value)
        if not isinstance(value, str) or not value:
            return False
        if kind == "id":
            return value in self.ids
        if kind == "namespace":
            return value in self.namespaces
        if kind == "author":
            return f" {self._folded(value)} " in self.words
        if kind == "mass":
            calendar, separator, key = value.rpartition("::")
            return (not separator or calendar == self.calendar) and key.split(":")[0] in self.masses
        if kind == "mass-pattern":
            return any(re.search(value, key) for key in self.masses)
        if kind == "scripture":
            book, _, chapter = value.rpartition(" ")
            return chapter.isdigit() and (self._book_tokens.get(book), int(chapter)) in self.chapters
        raise ValueError(f"unknown registry name kind: {kind}")


def _selected_rows(names: UsedNames, rows, fields: tuple) -> list:
    """The rows a leaf uses, in an order that does not depend on where the registry keeps them."""
    def held(row, field: str):
        if "+" in field:
            return "::".join(str(row.get(part)) for part in field.split("+"))
        for part in field.split("."):
            row = [one.get(part) for one in row if isinstance(one, dict)] if isinstance(row, list) \
                else row.get(part) if isinstance(row, dict) else None
        return row

    selected = []
    if isinstance(rows, dict):  # a table keyed by the name itself
        selected = [{key: value} for key, value in rows.items()
                    if any(names.uses(kind, key) for kind, _ in fields)]
        rows = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("a shared registry table holds something other than rows")
        used = False
        for kind, field, *inner in fields:
            if kind == "within":
                kept = _selected_rows(names, row.get(field, []), tuple(inner))
                row = {**row, field: kept}
                used = used or bool(kept)
            elif kind == "titled":  # a title is a work's only beside its author
                used = used or (names.uses("author", row.get("author"))
                                and names.uses("author", held(row, field)))
            else:
                used = used or names.uses(kind, held(row, field))
        if used:
            selected.append(row)
    return sorted(selected, key=_canonical)


def _canonical(value) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str)


def registry_selection(root: Path, path: Path, names: UsedNames) -> dict:
    """The part of one shared registry that this leaf's research uses."""
    name = path.relative_to(root).as_posix()
    if registry_tables(name) is None:
        return _edition_registry_selection(path, names)
    if name == f"{_CALENDARS}{names.calendar}/propers.yaml" and not names.own_rows:
        raise ValueError(f"{names.leaf.relative_to(root)} declares {name}, which has no row for its own "
                         f"Mass, {registry_code(names.slug)}")
    data = dict(_registry(root, path))
    selection: dict = {}
    for table, fields in registry_tables(name).items():
        *outer, last = table.split(".")
        holders = [data]
        for part in outer:
            holders = [value for holder in holders if isinstance(holder, dict)
                       for value in (holder.values() if part == "*" else [holder.get(part)])]
            holders = [one for holder in holders for one in
                       (holder if isinstance(holder, list) else [holder])]
        rows = []
        for holder in holders:
            if isinstance(holder, dict):
                for key in list(holder) if last == "*" else [last]:
                    value = holder.get(key)
                    if fields is not None and value:
                        rows.extend(_selected_rows(names, value, fields))
        if fields is not None:
            selection[table] = sorted(rows, key=_canonical)
        if not outer:
            data.pop(last, None)
        else:
            data.pop(outer[0], None)
    for key, value in data.items():
        if key in REGISTRY_READING_KEYS or isinstance(value, (dict, list)):
            selection[key] = value
    return selection


def _edition_registry_selection(path: Path, names: UsedNames) -> dict:
    formula = registry_code(names.slug)
    rows, paragraphs = [], []
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8")):
        lines = [line.strip() for line in block.splitlines()]
        table = [line for line in lines if line.startswith("|")]
        rows.extend(line for line in table if f"`{names.slug}`" in line)
        prose = "\n".join(line for line in lines if not line.startswith("|"))
        if (prose and set(FORMULA_KEY_RE.findall(prose)) <= {formula}
                and "propers-production-plan.md" not in prose):
            paragraphs.append(prose)
    return {"rows": sorted(rows), "paragraphs": sorted(paragraphs)}


def registry_rows_digest(root: Path, path: Path, names: UsedNames) -> str:
    return hashlib.sha256(_canonical(registry_selection(root, path, names)).encode("utf-8")).hexdigest()


def postconciliar_shared_owner(root: Path, provider: str, document: str) -> Path:
    """Resolve one exact edition owner from the target's edition registry row."""
    parts = Path(document).parts
    if (len(parts) != 7 or parts[:3] != ("liturgy", "roman-rite", "postconciliar")
            or parts[4] != "propers" or parts[5] not in {"temporal", "general-calendar"}):
        raise ValueError("postconciliar document must identify one edition and formulary family")
    edition_root = root / "src" / provider / Path(*parts[:5])
    registry = edition_root / "registry/formula-dispositions.md"
    if not registry.is_file():
        raise ValueError("postconciliar edition has no formula-dispositions registry")
    slug = parts[6]
    lines = registry.read_text().splitlines()

    def cells(line: str) -> list[str]:
        stripped = line.strip()
        if not stripped.startswith("|") or not stripped.endswith("|"):
            return []
        return [cell.strip() for cell in stripped[1:-1].split("|")]

    rows = []
    for index, line in enumerate(lines[:-1]):
        header = cells(line)
        normalized = [re.sub(r"[*_`]", "", cell).strip().casefold()
                      for cell in header]
        if normalized.count("full publication slug") != 1:
            continue
        separator = cells(lines[index + 1])
        if (len(separator) != len(header)
                or any(re.fullmatch(r":?-{3,}:?", cell) is None for cell in separator)):
            continue
        slug_column = normalized.index("full publication slug")
        for row_line in lines[index + 2:]:
            row = cells(row_line)
            if not row:
                break
            if len(row) == len(header) and row[slug_column] == f"`{slug}`":
                rows.append(row_line)
    if len(rows) != 1:
        raise ValueError(
            "postconciliar formula-dispositions registry must contain one exact target slug row")
    candidates = set()
    for row in rows:
        for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", row):
            resolved = (registry.parent / target).resolve()
            if "/shared/" in resolved.as_posix() and resolved.name == "verified.md":
                candidates.add(resolved)
    if len(candidates) != 1:
        raise ValueError(
            "postconciliar formula-dispositions registry must name one exact canonical shared owner")
    record = candidates.pop()
    if record.parent.name != "propers":
        raise ValueError("canonical shared owner must end in propers/verified.md")
    owner = record.parent.parent
    family_root = (edition_root / parts[5] / "shared").resolve()
    if not owner.is_relative_to(family_root):
        raise ValueError("canonical shared owner is outside the target formulary family")
    relative = owner.relative_to(family_root).parts
    if parts[5] == "general-calendar":
        valid = len(relative) == 2 and relative[0] == "formularies"
    else:
        valid = ((len(relative) == 2 and relative[0] == "formularies")
                 or (len(relative) == 3 and relative[:2] == ("ordinary-time", "weeks")
                     and re.fullmatch(r"\d{2}", relative[2]) is not None))
    if not valid:
        raise ValueError("canonical shared owner has no registry-authorized layout")
    if not record.is_file():
        raise ValueError(f"missing canonical shared owner: {record.relative_to(root)}")
    return owner


def chronology_computation_inputs(root: Path, provider: str, document: str) -> dict[str, str]:
    """Computation inputs for explicitly requested v3 research review.

    The corpus, concordance data, appointment witnesses and rights records are
    still research evidence and must be declared by their source owners. This
    catches changed query/adapter logic and the stable PC identity registry even
    when regeneration happens to produce the same numerical dates.
    """
    leaf_path(root, provider, document)
    names = CHRONOLOGY_COMPUTATION_INPUTS
    if "/postconciliar/" in document:
        names += POSTCONCILIAR_CHRONOLOGY_INPUTS
    return {name: digest(root / name) for name in sorted(names)}


def chronology_reads(root: Path, provider: str, document: str) -> tuple[set[Path], dict[str, str], list[str]]:
    """What the leaf's chronology computation reads, compiles and cites, for a v4 seal.

    The files are read off the computation itself by
    `_proper_chronology.computation_reads`, never listed here. A file it opens
    inside the leaf is left to the leaf's own seal rule, and one outside that
    rule's directories is refused rather than silently sealed or dropped.
    """
    import _proper_chronology

    leaf = leaf_path(root, provider, document).resolve()
    traced = _proper_chronology.computation_reads(document, root, provider)
    paths = {root / name for name in traced["source_files"]}
    for name in traced["reads"]:
        path = root / name
        if path.resolve().is_relative_to(leaf):
            parts = path.resolve().relative_to(leaf).parts
            if parts[:1] and parts[0] in LEAF_EVIDENCE or parts == LEAF_AGREEMENT_ONLY:
                continue
            raise ValueError("the chronology computation reads a leaf file the research seal "
                             f"does not cover: {name}")
        paths.add(path)
    modules = {name: digest(root / name) for name in traced["modules"]}
    return paths, modules, traced["sources"]


def _chronology_cited_sources(chronology_path: Path) -> list[str]:
    """Extract sorted non-Bible source-library IDs cited in research/chronology.toml."""
    try:
        data = tomllib.loads(chronology_path.read_text(encoding="utf-8"))
    except ValueError:
        return []
    cited: set[str] = set()

    def walk(node) -> None:
        if isinstance(node, dict):
            sources = node.get("sources")
            if isinstance(sources, list):
                for source in sources:
                    if isinstance(source, str) and source and not source.startswith("bible:"):
                        cited.add(source)
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(data)
    return sorted(cited)


def review_inputs(root: Path, provider: str, document: str, review: str, *,
                  review_contract: str | None = None, mode: str = "print",
                  run_id: str | None = None) -> dict:
    """Stable evidence scope for each independent review, sealed by the engine.

    Later editions are absent from earlier content scopes. Final metadata and
    the complete publication closure are bound by source-mode web review;
    historical print mode keeps its exact visual seal. Research is sealed first.
    """
    leaf = leaf_path(root, provider, document)
    if mode not in {"source", "print"}:
        raise ValueError("publication mode must be source or print")
    metadata_only = mode == "source"
    if review_contract is not None:
        if review == "research" and review_contract in RESEARCH_REVIEW_CONTRACTS:
            pass
        elif review == "web" and review_contract in WEB_REVIEW_CONTRACTS:
            pass
        elif (review in {"study", "synthesis", "homily"}
              and review_contract in DOCUMENT_REVIEW_CONTRACTS):
            pass
        else:
            applies = ("research, study, synthesis and homily" if review_contract in DOCUMENT_REVIEW_CONTRACTS
                       else "research")
            raise ValueError(f"review-contract {review_contract} applies only to {applies} review")
    used_rows = review_contract == USED_ROWS_CONTRACT
    if used_rows and not metadata_only:
        raise ValueError(f"{review_contract} seals source publication; use --mode source")
    registries: set[Path] = set()
    formularies: list[Path] = []
    paths: set[Path] = set()
    value = {"schema": 1, "provider": provider, "document": document, "review": review}
    if review == "research":
        ignored = {"production-review.md", "artifacts.json", "web-artifact.json",
                   "standing-findings.json"}
        paths.update(path for path in (leaf / "research").rglob("*")
                     if path.is_file() and path.name not in ignored)
        for name in ("context.md", "scope.md", "interpretations.md", "source-bindings.toml"):
            if not (leaf / "research" / name).is_file():
                raise ValueError(f"missing research review input: {name}")
        for directory in ("propers", "instance"):
            paths.update(path for path in (leaf / directory).rglob("*") if path.is_file())
        records = {path for path in paths if "evaluations" not in path.parts}
        dependencies = research_dependencies(root, provider, document, metadata_only=metadata_only,
                                             registries_out=registries if used_rows else None)
        formularies = [path for path in dependencies if "shared" in path.relative_to(root).parts]
        paths.update(dependencies)
        paths.update(bound_evidence(root, leaf / "research/source-bindings.toml", metadata_only=metadata_only))
        if review_contract in RESEARCH_REVIEW_CONTRACTS:
            for name in ("research/chronology.toml", "research/chronology-annotations.tex"):
                path = leaf / name
                if not path.is_file() or not path.read_text().strip():
                    raise ValueError(f"{review_contract} research review requires canonical "
                                     f"chronology input: {name}")
            value["review_contract"] = review_contract
            if review_contract in {NARROW_SEAL_CONTRACT, USED_ROWS_CONTRACT}:
                cited = _chronology_cited_sources(leaf / "research/chronology.toml")
                paths.update(source_evidence(root, cited, "chronology source", metadata_only=metadata_only))
                value["chronology_cited_sources"] = cited
                admitted_edges: list[dict] = []
                paths.update(source_dispositions(
                    root, provider, document, metadata_only=metadata_only,
                    narrow=True, admitted_edges_out=admitted_edges,
                ))
                if admitted_edges:
                    value["admitted_catena_edges"] = admitted_edges
            else:
                computation = chronology_computation_inputs(root, provider, document)
                if review_contract in {CHRONOLOGY_READS_CONTRACT, SOURCE_DISPOSITIONS_CONTRACT}:
                    reads, modules, cited = chronology_reads(root, provider, document)
                    # The named list stays; anything else the computation compiled joins it.
                    computation.update(modules)
                    paths.update(reads)
                    paths.update(source_evidence(root, cited, "chronology source", metadata_only=metadata_only))
                    value["chronology_cited_sources"] = cited
                value["chronology_computation_inputs"] = computation
                if review_contract == SOURCE_DISPOSITIONS_CONTRACT:
                    paths.update(source_dispositions(root, provider, document, metadata_only=metadata_only))
                    value["source_admission_computation_inputs"] = source_admission_computation_inputs(root)
        if metadata_only:
            from _document_schema import evidence_metadata
            # The declared dependencies are already resolved. Followed again from
            # their record, every registry in it would be read and sealed whole.
            declared = {leaf / "research/review-dependencies.toml"} if used_rows else set()
            paths = evidence_metadata(root, paths - declared) | declared
            value["publication_mode"] = "source"
        if used_rows:
            names = UsedNames(root, leaf, records, formularies=formularies)
            for path in registries:
                validate_liturgical_family(leaf, root / "src" / provider, path)
            value["registry_rows"] = {path.relative_to(root).as_posix(): registry_rows_digest(root, path, names)
                                      for path in sorted(registries)}
            paths -= registries
    elif review in {"study", "synthesis", "homily"}:
        data = manifest(leaf)
        mode = "research" if review == "study" else review
        entry = leaf / ("main.tex" if mode == "research" else mode + ".tex")
        paths.update(include_graph(entry, leaf, root / "src" / provider))
        selected = [item for item in data["components"] if mode in item["modes"]]
        value["component_contract"] = {
            key: data[key] for key in ("schema", "document", "calendar", "element_keys", "lanes")}
        if used_rows:
            value["review_contract"] = review_contract
            # Every pin the manifest states (`..._contract` and its like) decides what a
            # reviewer checks. The page roles are the concise study's alone, and an
            # entrypoint belongs to its own edition, whose source is sealed by its bytes.
            value["component_contract"].update(
                (key, stated) for key, stated in data.items()
                if isinstance(stated, (str, int)) and not key.endswith("entrypoint"))
            if review == "synthesis" and presentation_contract(data):
                value["component_contract"]["presentation"] = data["presentation"]
            value["pages"] = sealed_page(root, provider, document, mode, run_id)
        elif presentation_contract(data):
            value["component_contract"]["presentation_contract"] = data["presentation_contract"]
            value["component_contract"]["presentation"] = data["presentation"]
        value["component_contract"]["components"] = [
            {key: item[key] for key in sorted(item) if key != "modes"} for item in selected]
        # References can be declared separately from the literal input graph.
        for item in selected:
            paths.add(leaf / item["path"])
            paths.update(leaf / name for name in item.get("references", []))
        # Lane evidence is research-owned, but a study acceptance also binds the
        # exact evidence map it reviewed.
        if mode == "research":
            paths.update(lane_source_paths(data, leaf))
        # References can own further literal TeX dependencies. Use the same
        # parser as the component gate and web converter for their closure.
        for path in list(paths):
            if path.suffix == ".tex":
                paths.update(include_graph(path, leaf, root / "src" / provider))
        for path in list(paths):
            if path.name != "generation-metadata.tex":
                continue
            text = active_tex(path.read_text())
            residue = text
            for pattern in (REVISION_RE, CONTRIBUTION_RE, PRODUCTION_RE, INHERITANCE_RE):
                residue = pattern.sub("", residue)
            if residue.strip():
                raise ValueError("generation-metadata.tex contains meaning-bearing material outside pure generation declarations")
            value.setdefault("generation_provenance", {})[str(path.relative_to(root))] = {
                "production": PRODUCTION_RE.findall(text), "inheritance": INHERITANCE_RE.findall(text)}
            paths.remove(path)
    elif review == "visual":
        if metadata_only:
            raise ValueError("visual review requires an explicit print export, not source mode")
        value["artifacts"] = artifact_state(root, provider, document)
    elif review == "web":
        path = root / "build/web" / provider / f"{document}.md"
        value["web"] = {str(path.relative_to(root)): digest(path)}
        if review_contract == NARROW_SEAL_CONTRACT:
            value["review_contract"] = review_contract
        if mode == "source":
            value["source_publication"] = source_state(
                root, provider, document, run_gates=False,
                narrow=review_contract == NARROW_SEAL_CONTRACT,
            )
    else:
        raise ValueError("unknown review scope")
    for path in paths:
        validate_liturgical_family(leaf, root / "src" / provider, path)
    value["files"] = {str(path.relative_to(root)): digest(path) for path in sorted(paths)}
    sealed_language = language_seal(root, document)
    if sealed_language is not None:
        value["language"] = sealed_language
    return value


def sealed_page(root: Path, provider: str, document: str, edition: str,
                run_id: str | None) -> dict[str, str]:
    """The run's converted page of one edition, by the digest that ignores its revision stamp."""
    import _proper_publish

    if run_id is None:
        raise ValueError(f"a {USED_ROWS_CONTRACT} review of a document needs --run-id: "
                         "it seals that run's converted page")
    page = _proper_publish.run_page(root, run_id, provider, document, edition)
    if not page.is_file():
        raise ValueError(f"the run has no converted {edition} page: {page.relative_to(root)}; run "
                         f"`python3 scripts/_proper_study.py convert --provider {provider} "
                         f"--document {document} --edition {edition} --run-id {run_id}`")
    return {page.relative_to(root).as_posix(): _proper_publish.page_digest(page)}


def snapshot(root: Path, provider: str, document: str, *, web: bool = False) -> None:
    leaf = leaf_path(root, provider, document)
    if web:
        path = root / "build/web" / provider / f"{document}.md"
        require_committed_conversion(path)
        data = {"schema": 1, "provider": provider, "document": document,
                "web": str(path.relative_to(root)), "sha256": digest(path)}
        target = leaf / WEB_RECEIPT
    else:
        data, target = artifact_state(root, provider, document), leaf / RECEIPT
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def artifacts(root: Path, provider: str, document: str) -> None:
    leaf = leaf_path(root, provider, document)
    components(root, provider, document, "artifacts")
    recorded = json.loads((leaf / RECEIPT).read_text())
    schema = recorded.get("schema") if isinstance(recorded, dict) else None
    if schema != RECEIPT_SCHEMA:
        reason = ("schema 1 digested the TeX .log, which carries the build's time and "
                  "absolute checkout paths, so it verifies only where it was built"
                  if schema == 1 else f"schema {RECEIPT_SCHEMA} is required")
        raise ValueError(
            f"{RECEIPT} is receipt schema {schema!r}: {reason}. Rebuild all three PDFs, then "
            f"re-snapshot with `python3 scripts/_proper_study.py snapshot --provider {provider} "
            f"--document {document}`. A new receipt records bytes; it does not renew a review")
    current = artifact_state(root, provider, document)
    if recorded != current:
        differing = sorted(key for key in recorded.keys() | current.keys()
                           if recorded.get(key) != current.get(key))
        raise ValueError("built PDFs or render inputs differ from the snapshot prepared for "
                         "visual review (" + ", ".join(differing) + ")")
    for suffix in EDITIONS.values():
        output = f"{document}{suffix}"
        run(root, sys.executable, str(root / "tools/check-generation-metadata"),
            "--provider", provider, "--pdf", output,
            str(root / "build" / provider / f"{output}.pdf"))


def source_state(root: Path, provider: str, document: str, *, run_gates: bool = True,
                 narrow: bool = False) -> dict:
    """Validate declared source outputs without opening a print artifact.

    This identity is sealed by the independent web review after all three
    source reviews. It records inputs, never an editorial or print approval.
    When ``narrow`` is True (``proper-study-v6``), global render inputs such as
    ``scripts/*.py``, ``Makefile``, and ``release/site-languages.toml`` are
    omitted so unrelated toolchain or language-chrome edits do not invalidate a
    completed web review.
    """
    import _document_schema

    leaf = leaf_path(root, provider, document)
    record = _document_schema.load_manifest(root, leaf / "publication.toml")
    report = _document_schema.validate(root, record, phase="content", run_gates=run_gates)
    if not report["ok"]:
        raise ValueError("publication source contract failed: " + "; ".join(report["errors"]))
    expected = [("canonical" if mode == "research" else mode, f"{provider}/{document}{suffix}")
                for mode, suffix in EDITIONS.items()]
    if [(item["role"], item["id"]) for item in record["outputs"]] != expected:
        raise ValueError("publication must declare the ordered canonical, synthesis and homily source outputs")
    full = _document_schema.identities(root, record)
    if narrow:
        identities = {
            "content": full["content"],
            "evidence": full["evidence"],
            "outputs": {
                item["role"]: hashlib.sha256(
                    json.dumps(
                        {
                            "output": {k: v for k, v in item.items() if k in _document_schema.OUTPUT_FIELDS},
                            "content": full["content"]["sha256"],
                            "evidence": full["evidence"]["sha256"],
                        },
                        sort_keys=True,
                        separators=(",", ":"),
                    ).encode("utf-8")
                ).hexdigest()
                for item in record["outputs"]
            },
        }
        return {"schema": 2, "publication_mode": "source", "provider": provider,
                "document": document, "identities": identities}
    return {"schema": 1, "publication_mode": "source", "provider": provider,
            "document": document, "identities": full}


def edition_faults(root: Path, provider: str, document: str, edition: str) -> list[str]:
    """What is wrong in one edition's own source output, for its author to repair."""
    import _document_schema

    record = _document_schema.load_manifest(root, leaf_path(root, provider, document) / "publication.toml")

    def hygiene(name: str) -> list[str]:
        role = "canonical" if name == "research" else name
        return _document_schema.reader_surface_hygiene(
            root, {**record, "outputs": [item for item in record["outputs"] if item["role"] == role]})

    # A section a companion shares with the study is the study's.
    shared = [] if edition == "research" else hygiene("research")
    faults = [fault for fault in hygiene(edition) if fault not in shared]
    for tool, *options in (("check-proper-components", "--phase", "content"), ("check-content-preflight",)):
        result = subprocess.run(
            [sys.executable, str(root / "tools" / tool), "--root", str(root), "--provider", provider,
             "--document", document, "--edition", edition, *options],
            cwd=root, capture_output=True, text=True, check=False)
        if result.returncode:
            faults.append(result.stderr.strip() or result.stdout.strip() or f"{tool} failed")
    return faults


def source_contract(root: Path, provider: str, document: str, edition: str | None) -> None:
    """The whole source contract, or the part of it that one edition's author can repair.

    `research` also answers for whatever no companion alone explains.
    """
    if edition is not None:
        faults = edition_faults(root, provider, document, edition)
        if faults:
            raise ValueError(f"{edition} source output: " + "\n".join(faults))
        if edition != "research" or any(edition_faults(root, provider, document, companion)
                                        for companion in ("synthesis", "homily")):
            return
    source_state(root, provider, document)


PROVIDER_LABELS = {"gpt": "GPT", "claude": "Claude", "gemini": "Gemini"}
PROVIDER_COLUMNS = {"ChatGPT": "gpt", "Claude": "claude", "Gemini": "gemini"}
# A catalog links its readers relative to its own directory: `../web/...` from
# `library/`, `../../web/...` from a language's `es/library/`.
CATALOG_LINK = re.compile(r"\[([^\]]*)\]\((?:\.\./)+(?:pdf|web)/([a-z]+)/[^)]*\)")


def catalog_root_link(catalog: str) -> str:
    """The relative path from a catalog page back to the site root."""
    return "../" * (len(Path(catalog).parts) - 1)


def catalog_cell_providers(text: str, row: str, row_links: list[str], primary: str | None) -> None:
    """Each catalog link must be recognizably its provider's.

    A cell in a named provider column links that provider's editions only.
    A cell whose column names no provider must say whose each link is: the
    postconciliar calendar's cycle columns hold every provider's edition in
    one cell. A bare label there reads as the primary provider's, so once a
    second provider's links enter the cell, or a non-primary provider's links
    stand alone in it, every label names its provider. On 2026-09-19 the Claude
    Twenty-fifth Sunday links followed the ChatGPT edition's bare ones and read
    as the same edition's.
    """
    lines = text.splitlines()
    index = lines.index(row)
    header = None
    for above in range(index - 1, 0, -1):
        if not lines[above].startswith("|"):
            break
        if re.fullmatch(r"\|(?:\s*:?-{3,}:?\s*\|)+", lines[above].strip()):
            header = [part.strip() for part in lines[above - 1].strip().strip("|").split("|")]
            break
    cells = [part.strip() for part in row.strip().strip("|").split(" | ")]
    for number, value in enumerate(cells):
        if not any(link in value for link in row_links):
            continue
        column = header[number] if header and number < len(header) else None
        links = CATALOG_LINK.findall(value)
        if column in PROVIDER_COLUMNS:
            for label, owner in links:
                if owner != PROVIDER_COLUMNS[column]:
                    raise ValueError(f"catalog column {column} links '{label}', "
                                     f"another provider's edition")
            return
        providers = {owner for _, owner in links}
        if providers <= {primary}:
            return
        for label, owner in links:
            name = PROVIDER_LABELS.get(owner, owner)
            if not re.search(rf"\b{re.escape(name)}\b", label):
                raise ValueError(
                    f"catalog cell under a cycle column links '{label}' without naming "
                    f"{name}; qualify every label in the cell by its provider, as "
                    "guidance/repository.md requires")
        return


def publication(root: Path, provider: str, document: str, *, mode: str = "print") -> None:
    """The release records, the catalog and the web receipt.

    In source mode nothing here judges the documents: `check --phase artifacts` holds
    their source contract, so a mistake in a record never reaches the study's author.
    """
    catalog = scope(root, provider, document)
    if mode == "source":
        pass
    elif mode == "print":
        artifacts(root, provider, document)
    else:
        raise ValueError("publication mode must be source or print")
    leaf = leaf_path(root, provider, document)
    text = (root / catalog).read_text()
    release = json.loads((root / "release/public-alpha.json").read_text())
    up = catalog_root_link(catalog)
    row_links = []
    for output_mode, suffix in EDITIONS.items():
        output = document + suffix
        if mode == "print":
            if manifest(leaf)["outputs"].get(output_mode) != output:
                raise ValueError(f"incorrect {output_mode} output id")
            installed = root / "pdf" / provider / f"{output}.pdf"
            if digest(installed) != digest(root / "build" / provider / f"{output}.pdf"):
                raise ValueError(f"installed {output_mode} differs from reviewed build")
        from _document_schema import release_record
        path = root / "release/publications" / provider / f"{output}.json"
        if not path.is_file():
            raise ValueError(f"missing release record for {output_mode}: {path.relative_to(root)}")
        record = release_record(root, path)
        if (record.get("schema_version"), record.get("id"), record.get("catalog"),
            record.get("status")) != (1, output, catalog, "alpha") or record.get("authorization") not in release.get("authorizations", {}):
            raise ValueError(f"release record does not authorize {output_mode} for this catalog")
        if mode == "print":
            row_links.append(f"]({up}pdf/{provider}/{output}.pdf)")
    row_links.append(f"]({up}web/{provider}/{document}.html)")
    primary = release.get("provider")
    rows = [line for line in text.splitlines() if all(link in line for link in row_links)
            and (provider, document) not in {(named or primary, leaf_id)
                                             for named, leaf_id in CATALOG_REFERENCE_RE.findall(line)}]
    if len(rows) != 1:
        raise ValueError("one catalog row must link " + (
            "all three PDFs and canonical web edition" if mode == "print" else "the canonical web edition"))
    if mode == "source" and any(
            f"]({up}pdf/{provider}/{document}{suffix}.pdf)" in rows[0]
            for suffix in EDITIONS.values()):
        raise ValueError("source publication catalog must not link absent site PDFs")
    catalog_cell_providers(text, rows[0], row_links, release.get("provider"))
    publication_id = document if release.get("provider") == provider else f"{provider}:{document}"
    marker = f"<!-- triptych-publication-id: {publication_id} -->"
    if text.splitlines().count(marker) != 1:
        raise ValueError("catalog must carry exactly one canonical publication marker")
    if mode == "source":
        import _proper_publish

        _proper_publish.check_conversion(root, provider, document)
        return
    # No copy of a web edition is tracked: the site converts it from the TeX
    # when it is built (guidance/web-editions.md). The reviewed conversion is
    # current only while a fresh conversion of today's sources is the same
    # bytes, and every reader output of the leaf, companions included, must
    # convert with its fidelity audits.
    receipt = json.loads((leaf / WEB_RECEIPT).read_text())
    generated = root / "build/web" / provider / f"{document}.md"
    if receipt != {"schema": 1, "provider": provider, "document": document,
                   "web": str(generated.relative_to(root)), "sha256": digest(generated)}:
        raise ValueError("web edition differs from the snapshot prepared for web review")
    require_committed_conversion(generated)
    fresh_root = root / ".scratch/proper-study-web" / provider
    fresh = fresh_root / provider / f"{document}.md"
    fresh.unlink(missing_ok=True)
    run(root, sys.executable, str(root / "tools/web-edition"), "--provider", provider,
        "--output", str(fresh_root), document)
    if digest(fresh) != digest(generated):
        raise ValueError("the reviewed web conversion is not what current sources convert to")
    run(root, sys.executable, str(root / "tools/web-edition"), "check",
        "--leaf", f"{provider}/{document}")
    run(root, sys.executable, str(root / "tools/check-web-edition"),
        "--provider", provider, "--document", document)


def check(root: Path, provider: str, document: str, phase: str,
          edition: str | None, *, require_presentation: bool = False,
          require_format: bool = False, require_authority: bool = False,
          require_orientation: bool = False, require_orientation_v2: bool = False,
          require_orientation_v3: bool = False, require_orientation_v4: bool = False,
          require_source_dispositions: bool = False, require_coverage: bool = False,
          mode: str = "print", expected_language: str | None = None, handoff: str | None = None) -> None:
    if mode not in {"source", "print"}:
        raise ValueError("publication mode must be source or print")
    scope(root, provider, document, expected_language=expected_language, handoff=handoff)
    leaf = leaf_path(root, provider, document)
    if phase == "scope":
        return
    if phase == "publication" and mode == "source":
        publication(root, provider, document, mode=mode)
        return
    reference_only_contract(root, provider, document, require_manifest=phase != "research")
    if phase == "research":
        required = ["research/context.md", "research/scope.md", "research/interpretations.md",
                    "research/source-bindings.toml"]
        # A second-language edition records the source and voice of every
        # quotation before prose exists (proper-study v22).
        sealed_language = language_seal(root, document)
        if sealed_language is not None:
            required.append(RENDERINGS)
        for name in required:
            if not (leaf / name).is_file() or not (leaf / name).read_text().strip():
                raise ValueError(f"missing nonempty research artifact: {name}")
        if sealed_language is not None and sealed_language["tag"] == "es-US":
            import _spanish_screens as es

            problems, _records = es.rendering_problems(leaf, root, set())
            if problems:
                raise ValueError("invalid research/renderings.toml:\n" + "\n".join(problems))
        run(root, sys.executable, str(root / "tools/check-content-preflight"),
            "--root", str(root), "--provider", provider, "--document", document,
            "--check", "bindings-valid")
        if require_source_dispositions:
            if mode == "source":
                source_dispositions(root, provider, document, metadata_only=True)
            else:
                source_dispositions(root, provider, document)
        review_inputs(root, provider, document, "research", mode=mode)
        return
    presentation_contract(manifest(leaf), required=require_presentation)
    format_contract(manifest(leaf), required=require_format)
    # Declaration only: the component checker below tests each lane's carrying
    # authors wherever the manifest declares the contract.
    authority_contract(manifest(leaf), required=require_authority)
    coverage_contract(manifest(leaf), required=require_coverage)
    from _proper_chronology import presentation_contract as chronology_presentation
    declared = chronology_presentation(
        leaf, required=require_orientation or require_orientation_v2 or require_orientation_v3,
        current=require_orientation_v4)
    if require_orientation_v2 and declared == "orientation-v1":
        raise ValueError("orientation-v2 or later is required")
    if require_orientation_v3 and declared in ("orientation-v1", "orientation-v2"):
        raise ValueError("orientation-v3 or later is required")
    if phase in {"content", "artifacts", "publication"}:
        architecture_parity(root, provider, document)
    if phase == "content":
        components(root, provider, document, "content", edition)
    elif phase == "artifacts":
        if mode == "source":
            source_contract(root, provider, document, edition)
        else:
            artifacts(root, provider, document)
    elif phase == "publication":
        publication(root, provider, document, mode=mode)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("identity", "language", "check", "snapshot", "snapshot-web",
                                          "seal", "source-dispositions", "binding-digests",
                                          "handoff", "convert", "publish", "renew-web-receipt"))
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--provider", choices=("gpt", "claude", "gemini"), default="gpt")
    parser.add_argument("--document", required=True)
    parser.add_argument("--phase", choices=("scope", "research", "content", "artifacts", "publication"))
    parser.add_argument("--edition", choices=tuple(EDITIONS))
    parser.add_argument("--mode", choices=("source", "print"), default="print",
                        help="source validates source/HTML publication; print preserves historical exact-PDF gates")
    parser.add_argument("--require-presentation", action="store_true",
                        help="require the current physical pagination contract (proper-study v3)")
    parser.add_argument("--require-format", action="store_true",
                        help="require the shared proper typography contract (proper-study v6)")
    parser.add_argument("--require-authority", action="store_true",
                        help="require the author-standing contract (proper-study v7)")
    parser.add_argument("--require-coverage", action="store_true",
                        help="require lanes and companions to declare what they argue from (proper-study v27)")
    parser.add_argument("--require-orientation", action="store_true",
                        help="require generated passage/subject/date rows (proper-study v10)")
    parser.add_argument("--require-orientation-v2", action="store_true",
                        help="require orientation-v2 or later (historical proper-study v12 gate)")
    parser.add_argument("--require-orientation-v3", action="store_true",
                        help="require orientation-v3 or later, the complete provider-neutral "
                             "chronology table (historical gate before proper-study v21)")
    parser.add_argument("--require-orientation-v4", action="store_true",
                        help="require the current chronology presentation, orientation-v4 (proper-study v21)")
    parser.add_argument("--require-source-dispositions", action="store_true",
                        help="require exact source registration and explicit fragment admission dispositions (proper-study v15)")
    parser.add_argument("--date", default="undated")
    parser.add_argument("--language",
                        help="the run's derived publication language; the scope gate refuses a "
                             "run whose language is no longer the identity's (proper-study v22)")
    parser.add_argument("--research-handoff",
                        help="the run's research dossier path, or none; must be a file in this "
                             "checkout (proper-study v22)")
    parser.add_argument("--counterpart-language", default=None,
                        help="[handoff] the language of the leaf whose research supplies the "
                             "leads (default: the site's default language)")
    parser.add_argument("--handoff-check", type=Path,
                        help="[handoff] verify that this dossier's generated part is current "
                             "instead of printing it")
    parser.add_argument("--review", choices=("research", "study", "synthesis", "homily", "visual", "web"))
    parser.add_argument("--review-contract", choices=ALL_REVIEW_CONTRACTS,
                        help="explicit versioned review seal; omitted for historical review receipts")
    parser.add_argument("--run-id",
                        help="[convert, publish, seal --review-contract proper-study-v7] the workflow "
                             "run that holds the converted pages")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.date != "undated":
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date):
                raise ValueError("date must be YYYY-MM-DD or undated")
            datetime.date.fromisoformat(args.date)
        if args.action == "seal":
            print(json.dumps(review_inputs(root, args.provider, args.document, args.review,
                                           review_contract=args.review_contract, mode=args.mode,
                                           run_id=args.run_id),
                             sort_keys=True, separators=(",", ":")))
            return 0
        if args.action in {"convert", "publish", "renew-web-receipt"}:
            import _proper_publish

            if args.action == "renew-web-receipt":
                print(_proper_publish.renew_receipt(root, args.provider, args.document))
            elif args.run_id is None:
                raise ValueError(f"{args.action} requires --run-id")
            elif args.action == "publish":
                changed = _proper_publish.publish(root, args.provider, args.document, args.run_id)
                print("\n".join(f"wrote {name}" for name in changed) or "nothing to change")
            elif args.edition is None:
                raise ValueError("convert requires --edition")
            else:
                page = _proper_publish.convert(root, args.provider, args.document, args.edition, args.run_id)
                print(page.relative_to(root))
            return 0
        if args.action == "binding-digests":
            path = leaf_path(root, args.provider, args.document) / "research/source-bindings.toml"
            bindings = tomllib.loads(path.read_text()).get("bindings", [])
            print(json.dumps({"bindings": [{"binding_index": index, "source_id": binding["source_id"],
                                           "binding_sha256": binding_digest(binding)}
                                          for index, binding in enumerate(bindings, 1)]}, sort_keys=True))
            return 0
        if args.action == "language":
            identity(root, args.document)
            print(language(root, args.document))
            return 0
        if args.action == "handoff":
            import _proper_handoff

            text = _proper_handoff.render(root, args.provider, args.document,
                                          counterpart_language=args.counterpart_language)
            if args.handoff_check is None:
                sys.stdout.write(text)
                return 0
            _proper_handoff.check(root / args.handoff_check, text)
        elif args.action == "identity":
            identity(root, args.document)
        elif args.action == "source-dispositions":
            if args.mode == "source":
                source_dispositions(root, args.provider, args.document, metadata_only=True)
            else:
                source_dispositions(root, args.provider, args.document)
        elif args.action.startswith("snapshot"):
            if args.mode == "source" and args.action == "snapshot":
                raise ValueError("source publication uses document-schema identities, not a print snapshot")
            snapshot(root, args.provider, args.document, web=args.action == "snapshot-web")
        elif not args.phase:
            raise ValueError("check requires --phase")
        else:
            check(root, args.provider, args.document, args.phase, args.edition,
                  require_presentation=args.require_presentation, require_format=args.require_format,
                  require_authority=args.require_authority, require_coverage=args.require_coverage,
                  require_orientation=args.require_orientation,
                  require_orientation_v2=args.require_orientation_v2,
                  require_orientation_v3=args.require_orientation_v3,
                  require_orientation_v4=args.require_orientation_v4,
                  require_source_dispositions=args.require_source_dispositions, mode=args.mode,
                  expected_language=args.language, handoff=args.research_handoff)
    except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
        print(f"proper-study: {error}", file=sys.stderr)
        return 1
    print(f"proper-study {args.action} {args.phase or ''}: {args.document}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
