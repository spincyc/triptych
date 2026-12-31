"""Versioned publication manifests over canonical, losslessly retained sources.

Discovery never drops a source because its manifest is missing or invalid.
Adapters describe existing ownership, not an inferred interpretation of TeX.
Schema checks, owning genre gates, and rendered review remain separate facts.
"""
from __future__ import annotations

import copy
import fnmatch
import hashlib
import importlib
import importlib.machinery
import importlib.util
import json
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path, PurePosixPath
from types import SimpleNamespace


ROOT = Path(__file__).resolve().parents[1]
REGISTRY = Path("src/common/document-schemas/registry.toml")
MANIFEST = "publication.toml"
PROVIDERS = ("claude", "gemini", "gpt")
KEY = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
MANIFEST_FIELDS = {
    "schema_version", "id", "kind", "profile", "source_format", "entrypoint",
    "outputs", "structure", "content_inputs", "evidence_inputs", "render_inputs",
    "contracts", "canonical_owner", "document",
}
OUTPUT_FIELDS = {"id", "role", "entrypoint", "derivation"}
STRUCTURE_FIELDS = {"role", "source", "data", "key", "outputs", "depends_on"}
CONTRACT_FIELDS = {
    "component_schema", "presentation_contract", "format_contract",
    "authority_contract", "chronology_presentation", "appointed_text_completeness",
}
DERIVED_FIELDS = {
    "provider", "leaf", "source_dir", "manifest_path", "manifest_origin",
    "discovery_error", "profile_definition", "manifest_declared",
}
# What a leaf's path, its registered kind or its other records already state.
# The loader supplies these; a manifest that spells one out must agree
# (guidance/document-schemas.md § Derived fields). `structure` is completed the
# same way: the body, generation and web-declaration records, every required
# research record at its one registered path, and the roles of the sections the
# leaf's [document] regions place.
DERIVED_MANIFEST_FIELDS = ("schema_version", "id", "kind", "profile", "source_format",
                           "entrypoint", "outputs", "contracts", "canonical_owner")
OUTPUT_ROLES = ("canonical", "synthesis", "homily")
TEXT_SUFFIXES = {".tex", ".sty", ".cls", ".md", ".toml", ".yaml", ".yml",
                 ".json", ".txt", ".tsv", ".csv", ".bib", ".html", ".css", ".js"}
AUDIT_DIRS = {"research", "evaluations", "evaluation", "instance", "propers"}
OPERATIONAL_RECORDS = {
    "production-review.md", "production-manifest.md", "web-edition-review.md",
    "web-edition-artifacts.toml", "web-review.md", "pdf-review.md", "render-review.md",
    "installation.md", "source-review.json", "source-review.toml",
    "artifacts.json", "web-artifact.json", "standing-findings.json",
}
_SOURCE_INDEX: dict[Path, dict[str, Path]] = {}
_SOURCE_MODULE = None
_FILE_HASHES: dict[Path, tuple[tuple, bytes]] = {}
_REGISTRIES: dict[Path, tuple[tuple, dict]] = {}
# Digests of texts that parsed as TOML. Content is the key, so an edit is a new text.
_VALIDATED_TOML: set[bytes] = set()
INPUT_RE = re.compile(r"\\(?:input|include)\s*\{([^{}]+)\}")
INHERIT_RE = re.compile(r"\\AIInheritedGenerationMetadata\{([^{}]+)\}")

# Paths name actual record owners. A role declaration cannot substitute main.tex
# for a missing audit record. Content roles outside this map stay declarations
# until their owning validator or reviewer examines them.
ROLE_PATHS = {
    "scope": ["research/scope.md"],
    "source-audit": ["research/source-audit.md"],
    "chronology": ["research/chronology.md"],
    "tradition-audit": ["research/tradition-audit.md"],
    "evidence-map": ["research/evidence-map.md"],
    "pastor-succession": ["sections/*historical-pastors*.tex", "research/pastor-succession.md"],
    "derivation": ["research/derivation.md"],
    "prayer-inventory": ["research/prayer-inventory.md"],
    "daily-prayers": ["prayers/day-*.tex"],
    "edition-manifest": ["research/edition-manifest.md"],
    "instance-manifest": ["instance/manifest.md"],
    "appointed-source": ["propers/verified.md"],
    "retrieved-source": ["propers/retrieved.txt"],
    "chronology-record": ["research/chronology.toml"],
    "chronology-projection": ["research/chronology-annotations.tex"],
    "interpretations": ["research/interpretations.md"],
    "proper-components": ["proper-components.toml"],
    "sequence-inventory": ["research/sequence-inventory.md"],
    "rubric-index": ["research/rubric-index.md"],
    "worked-cases": ["research/worked-cases.md"],
    "calendar-inventory": ["research/calendar-inventory.md"],
    "module-map": ["research/module-map.md"],
    "module-selection": ["module-data.tex"],
    "companion-map": ["research/companion-map.md", "research/module-map.md"],
    "curriculum-map": ["research/curriculum-map.md"],
    "passage-inventory": ["research/passage-inventory.md"],
    "vocabulary-map": ["research/vocabulary-map.md"],
    "answer-key-audit": ["research/answer-key-audit.md"],
    "guide-map": ["research/guide-map.md"],
    "response-inventory": ["research/response-inventory.md"],
    "ceremonial-inventory": ["research/ceremonial-inventory.md"],
    "pronunciation-audit": ["research/pronunciation-audit.md"],
    "flash-card-manifest": ["research/flash-card-manifest.md"],
    "dictionary-schema": ["shared/schema/inventory-schema.toml"],
    "dictionary-selections": ["shared/schema/edition-selections.toml"],
    "object-records": ["shared/objects/**/*.toml"],
    "artwork-manifest": ["research/artwork-manifest.toml", "research/artwork-manifest.md"],
    "plate-manifest": ["research/plate-manifest.md", "research/plate-manifest.toml"],
    "sacrament-matrix": ["fragments/full-matrix.tex"],
    "sacrament-lexicon": ["fragments/lexicon.tex"],
    "sacrament-summaries": ["summaries/*.tex"],
    "initiation-table": ["sections/14-churches-initiation.tex"],
    "virtue-inventory": ["research/virtue-inventory.md"],
    "terminology-audit": ["research/terminology-audit.md"],
    "question-inventory": ["research/question-inventory.md"],
    "order-inventory": ["research/order-inventory.md"],
    "corpus-inventory": ["research/corpus-inventory.md"],
    "timeline-audit": ["research/timeline-audit.md"],
    "prayer-text-audit": ["research/prayer-text-audit.md"],
    "corpus-status": ["research/corpus-status.md"],
}


class SchemaError(ValueError):
    """An unsafe, unknown or inconsistent publication declaration."""


def _strict(data: dict, fields: set[str], label: str) -> None:
    if not isinstance(data, dict):
        raise SchemaError(f"{label} must be a table")
    unknown = set(data) - fields
    if unknown:
        raise SchemaError(f"{label}: unknown fields: {', '.join(sorted(unknown))}")


def _string(value, label: str) -> str:
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise SchemaError(f"{label} must be a nonempty trimmed string")
    return value


def _strings(value, label: str) -> list[str]:
    if not isinstance(value, list):
        raise SchemaError(f"{label} must be an array")
    result = [_string(v, label) for v in value]
    if len(result) != len(set(result)):
        raise SchemaError(f"{label} contains duplicates")
    return result


def _relative(value: str, label: str, *, glob: bool = False) -> str:
    value = _string(value, label)
    parts = PurePosixPath(value).parts
    if ("\\" in value or value.startswith("/") or ":" in value or
            any(p in {".", ".."} for p in value.split("/")) or
            not parts or str(PurePosixPath(value)) != value):
        raise SchemaError(f"{label}: unsafe or noncanonical relative path {value!r}")
    if not glob and any(c in value for c in "*?["):
        raise SchemaError(f"{label}: globs are not allowed here")
    return value


def _id(value: str) -> tuple[str, str]:
    value = _relative(value, "id")
    provider, separator, leaf = value.partition("/")
    if provider not in PROVIDERS or not separator or not leaf:
        raise SchemaError(
            "id must be provider-qualified: "
            + ", ".join(f"{name}/<leaf>" for name in PROVIDERS)
        )
    if any(not KEY.fullmatch(p) for p in leaf.split("/")):
        raise SchemaError(f"id contains a non-kebab-case component: {value}")
    return provider, leaf


_RESOLVED_ROOTS: dict[Path, Path] = {}


def _resolved_root(root: Path) -> Path:
    resolved = _RESOLVED_ROOTS.get(root)
    if resolved is None:
        resolved = root.resolve()
        if len(_RESOLVED_ROOTS) >= 64:
            _RESOLVED_ROOTS.clear()
        _RESOLVED_ROOTS[root] = resolved
    return resolved


def _within(root: Path, path: Path) -> Path:
    resolved = path.resolve()
    if not resolved.is_relative_to(_resolved_root(root)):
        raise SchemaError(f"path escapes repository: {path}")
    return resolved


def _provider_input(root: Path, path: Path, provider: str) -> None:
    resolved = _within(root, path)
    for other in PROVIDERS:
        if other != provider and resolved.is_relative_to((root / "src" / other).resolve()):
            raise SchemaError("publication input imports another provider's authored substance")


def _inheritance_cycle(root: Path, publication_id: str) -> None:
    seen = set()
    current = publication_id
    while current:
        if current in seen:
            raise SchemaError(f"canonical generation inheritance cycle at {current}")
        seen.add(current)
        provider, _ = _id(current)
        metadata = root / "src" / current / "generation-metadata.tex"
        if not metadata.is_file():
            return
        match = INHERIT_RE.search(metadata.read_text(encoding="utf-8"))
        current = f"{provider}/{match.group(1)}" if match else None


def _paths(root: Path, pattern: str, *, must_exist: bool = True) -> list[Path]:
    _relative(pattern, "input path", glob=True)
    matches = sorted(root.glob(pattern)) if any(c in pattern for c in "*?[") else [root / pattern]
    result = []
    for path in matches:
        _within(root, path)
        if path.is_file():
            result.append(path)
        elif path.exists() and not any(c in pattern for c in "*?["):
            raise SchemaError(f"input must name a file, not a directory: {pattern}")
    if must_exist and not result:
        raise SchemaError(f"input has no existing file: {pattern}")
    return result


def _metadata_path(path: Path, root: Path) -> bool:
    relative = path.relative_to(root)
    if relative.parts[:3] != ("src", "sources", "works"):
        return path.suffix in TEXT_SUFFIXES
    # Artifact directories hold metadata next to external or retained payloads.
    # Only their canonical manifest is a metadata input, even for .txt/.toml blobs.
    if "artifacts" in relative.parts:
        return path.name == "artifact.toml"
    return path.suffix == ".toml"


def registry(root: Path = ROOT) -> dict:
    path = Path(root) / REGISTRY
    if not path.is_file():
        path = ROOT / REGISTRY
    # One operation asks for the registry about ten thousand times. Reuse the
    # validated parse only while the file's identity/stats agree, as
    # `_file_hash` does, and hand every caller its own copy.
    before = path.stat()
    signature = (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns, before.st_ctime_ns)
    held = _REGISTRIES.get(path)
    if held is not None and held[0] == signature:
        return copy.deepcopy(held[1])
    data = _registry_data(path)
    after = path.stat()
    if signature == (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns, after.st_ctime_ns):
        _REGISTRIES[path] = (signature, copy.deepcopy(data))
    return data


def _registry_data(path: Path) -> dict:
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    _strict(data, {"schema_version", "record_type", "manifest_name", "description", "types"}, "registry")
    if data.get("schema_version") != 1 or data.get("record_type") != "document-schema-registry":
        raise SchemaError("unsupported document schema registry")
    seen = set()
    for item in data.get("types", []):
        _strict(item, {"kind", "patterns", "profile", "catalog", "required_roles", "requirements", "gates"}, "type")
        if not KEY.fullmatch(_string(item.get("kind"), "kind")) or item["kind"] in seen:
            raise SchemaError("duplicate or invalid registry kind")
        seen.add(item["kind"])
        for key in ("patterns", "required_roles", "requirements"):
            _strings(item.get(key), key)
        _relative(item["profile"], "profile")
    return data


def _identity(root: Path, leaf_dir: Path) -> tuple[str, str]:
    path = _within(root, leaf_dir)
    try:
        relative = path.relative_to((root / "src").resolve()).as_posix()
    except ValueError as exc:
        raise SchemaError("publication owner must be under src/<provider>/") from exc
    return _id(relative)


def _language_table_root(root: Path) -> Path:
    import _site_languages

    return root if (Path(root) / _site_languages.RECORD).is_file() else _site_languages.ROOT


def classify(root: Path, leaf_dir: Path) -> str:
    import _site_languages

    root = Path(root).resolve()
    _, leaf = _identity(root, Path(leaf_dir))
    try:
        unqualified = _site_languages.collection_identity(leaf, _language_table_root(root))
    except ValueError as exc:
        raise SchemaError(str(exc)) from exc
    for item in registry(root)["types"]:
        if any(fnmatch.fnmatchcase(unqualified, pattern) for pattern in item["patterns"]):
            return item["kind"]
    raise SchemaError(f"no registered document genre for {leaf}")


def _definition(root: Path, kind: str) -> dict:
    for item in registry(root)["types"]:
        if item["kind"] == kind:
            return item
    raise SchemaError(f"unknown publication kind {kind!r}")


def _owner(root: Path, provider: str, leaf: str) -> Path:
    import _site_languages

    unqualified = _site_languages.collection_identity(leaf, _language_table_root(root))
    base = root / "src" / provider
    for boundary in ("curriculums/ecclesiastical-latin", "/altar-server-guides", "/roman-sanctuary-dictionary"):
        position = leaf.find(boundary)
        if position >= 0:
            return base / leaf[:position + len(boundary)]
    if unqualified == "theology/sacraments-at-a-glance":
        return base / leaf.removesuffix("-at-a-glance")
    if unqualified.startswith("devotions/novenas/") and unqualified.endswith("-daily-prayer"):
        return base / leaf.removesuffix("-daily-prayer")
    return base / leaf


def _component_data(leaf_dir: Path) -> dict:
    path = leaf_dir / "proper-components.toml"
    if not path.is_file():
        return {}
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise SchemaError(f"cannot read {path.name}: {exc}") from exc
    if data.get("schema") not in (1, 2):
        raise SchemaError("proper-components.toml has an unsupported schema")
    return data


def _expected_outputs(root: Path, provider: str, leaf: str) -> list[dict]:
    leaf_dir = root / "src" / provider / leaf
    components = _component_data(leaf_dir)
    metadata = leaf_dir / "generation-metadata.tex"
    inherited = bool(metadata.is_file() and INHERIT_RE.search(metadata.read_text(encoding="utf-8")))
    result = [{"id": f"{provider}/{leaf}", "role": "canonical", "entrypoint": "main.tex",
               "derivation": "projection" if inherited else "authored"}]
    if components:
        result.append({"id": f"{provider}/{leaf}-synthesis", "role": "synthesis",
                       "entrypoint": components.get("synthesis_entrypoint", "synthesis.tex"),
                       "derivation": "authored" if components["schema"] == 2 else "projection"})
        if components["schema"] == 2:
            result.append({"id": f"{provider}/{leaf}-homily", "role": "homily",
                           "entrypoint": components.get("homily_entrypoint", "homily.tex"),
                           "derivation": "authored"})
    return result


def _find_role(root: Path, leaf_dir: Path, owner: Path, role: str) -> list[dict]:
    for base in dict.fromkeys((leaf_dir, owner)):
        for candidate in ROLE_PATHS.get(role, []):
            pattern = (base.relative_to(root) / candidate).as_posix()
            if _paths(root, pattern, must_exist=False):
                if base == leaf_dir:
                    return [{"role": role, "source": candidate}]
                return [{"role": role, "data": pattern}]
    return []


def _source_format(kind: str) -> str:
    return "structured" if kind == "pictorial-dictionary" else "latex"


def _contracts(components: dict) -> dict:
    if not components:
        return {}
    result = {"component_schema": components["schema"]}
    for key in sorted(CONTRACT_FIELDS - {"component_schema"}):
        if key in components:
            result[key] = components[key]
    return result


def _canonical_owner(leaf_dir: Path, provider: str) -> str | None:
    metadata = leaf_dir / "generation-metadata.tex"
    inherited = INHERIT_RE.search(metadata.read_text(encoding="utf-8")) if metadata.is_file() else None
    return f"{provider}/{inherited.group(1)}" if inherited else None


def _required_roles(definition: dict, components: dict) -> list[str]:
    required = list(definition["required_roles"])
    if components.get("schema") == 2:
        required += ["proper-components", "interpretations"]
        if components.get("chronology_presentation"):
            required += ["chronology-record", "chronology-projection"]
    return list(dict.fromkeys(required))


def derived_kind_and_outputs(root: Path, leaf_dir: Path, data: dict) -> tuple[str, list[dict]]:
    """The leaf's kind and outputs: its declaration's, or else the derived ones."""
    root = Path(root).resolve()
    leaf_dir = Path(leaf_dir)
    if not leaf_dir.is_absolute():
        leaf_dir = root / leaf_dir
    provider, leaf = _identity(root, leaf_dir)
    try:
        kind = classify(root, leaf_dir)
    except SchemaError:
        # An unregistered path has no derived kind; schema validation refuses
        # it, while a declaration may still be read by itself.
        if not isinstance(data.get("kind"), str):
            raise
        kind = data["kind"]
    if "kind" in data and data["kind"] != kind:
        raise SchemaError("kind disagrees with the registered genre of its owning path")
    outputs = data.get("outputs")
    if outputs is None:
        outputs = _expected_outputs(root, provider, leaf)
    return kind, outputs if isinstance(outputs, list) else []


def _complete(root: Path, data: dict, provider: str, leaf: str, *, assembly=None) -> dict:
    """The manifest as written plus everything derived (DERIVED_MANIFEST_FIELDS).

    Only absent fields are supplied: an explicit value stays, and the checks in
    `_normalise` refuse one that contradicts its derivation.
    """
    leaf_dir = root / "src" / provider / leaf
    result = dict(data)
    kind = classify(root, leaf_dir)
    kind = result.get("kind", kind) if isinstance(result.get("kind"), str) else kind
    try:
        definition = _definition(root, kind)
    except SchemaError:
        definition = {"profile": None, "required_roles": []}
    components = _component_data(leaf_dir)
    derived = {
        "schema_version": 1,
        "id": f"{provider}/{leaf}",
        "kind": kind,
        "profile": definition["profile"],
        "source_format": _source_format(kind),
        "entrypoint": "main.tex",
    }
    for key, value in derived.items():
        result.setdefault(key, value)
    if result.get("source_format") in {"latex", "structured"}:
        result.setdefault("outputs", _expected_outputs(root, provider, leaf))
    if "contracts" not in result and components:
        result["contracts"] = _contracts(components)
    owner = _canonical_owner(leaf_dir, provider)
    if owner is not None:
        result.setdefault("canonical_owner", owner)
    explicit = [item for item in data.get("structure", []) if isinstance(item, dict)] \
        if isinstance(data.get("structure", []), list) else data.get("structure")
    if not isinstance(explicit, list):
        return result
    sections = _section_items(root, leaf_dir, explicit, assembly=assembly)
    declared = {item.get("role") for item in explicit + sections}
    items = []
    if "body" not in declared:
        items.append({"role": "body", "source": result["entrypoint"], "outputs": ["canonical"]})
    for role, name in (("generation", "generation-metadata.tex"), ("web-declaration", "web-edition.toml")):
        if role not in declared and (leaf_dir / name).is_file():
            items.append({"role": role, "source": name})
    owner_dir = _owner(root, provider, leaf)
    for role in _required_roles(definition, components) + (["proper-components"] if components else []):
        if role not in declared and role not in {item["role"] for item in items}:
            items.extend(_find_role(root, leaf_dir, owner_dir, role))
    items.extend(explicit)
    items.extend(sections)
    result["structure"] = items
    return result


def _section_items(root: Path, leaf_dir: Path, explicit: list[dict], *, assembly=None) -> list[dict]:
    """Structure roles of the sections the leaf's [document] regions place."""
    if not (leaf_dir / MANIFEST).is_file():
        return []
    import _document_types  # noqa: PLC0415

    try:
        decl = (assembly.declaration(leaf_dir) if assembly is not None
                else _document_types.declaration(root, leaf_dir))
    except _document_types.DocumentTypeError:
        return []  # `_normalise` reports the declaration's own error
    if decl is None:
        return []
    held = {(item.get("role"), item.get("source")) for item in explicit}
    items = []
    for section in _document_types.sections(decl):
        for role in section.roles:
            if (role, section.source) not in held:
                items.append({"role": role, "source": section.source, "outputs": list(section.outputs)})
    return items


RELEASE_RECORDS = Path("release/publications")
RELEASE_DERIVED = ("schema_version", "id", "catalog")


def release_kind(root: Path, provider: str, output: str) -> str | None:
    """The kind of the leaf that owns a release record's output, if any."""
    for leaf in dict.fromkeys((output, output.removesuffix("-synthesis"), output.removesuffix("-homily"))):
        leaf_dir = Path(root) / "src" / provider / leaf
        if (leaf_dir / "main.tex").is_file() or (leaf_dir / MANIFEST).is_file():
            try:
                return classify(root, leaf_dir)
            except SchemaError:
                return None
    return None


def release_record(root: Path, path: Path) -> dict:
    """One release/publications record, completed with what its path derives.

    `schema_version` is 1, `id` is the path below the provider, and `catalog`
    is the owning kind's registered catalog where the registry names one (a
    kind whose leaves live in more than one catalog states it in each record).
    `status` and `authorization` are the record's own and never derived. An
    explicit derived value must agree; this refuses one that does not.
    """
    root = Path(root).resolve()
    path = Path(path)
    if not path.is_absolute():
        path = root / path
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SchemaError(f"{path.relative_to(root)} must be an object")
    relative = path.relative_to(root / RELEASE_RECORDS)
    provider = relative.parts[0]
    output = relative.relative_to(provider).with_suffix("").as_posix()
    derived = {"schema_version": 1, "id": output}
    catalog = release_catalog(root, provider, output)
    if catalog:
        derived["catalog"] = catalog
    result = dict(data)
    for key, value in derived.items():
        if key in result and result[key] != value:
            raise SchemaError(f"release record {path.relative_to(root)}: {key} {result[key]!r} "
                              f"contradicts its derivation {value!r}")
        result.setdefault(key, value)
    return result


def release_catalog(root: Path, provider: str, output: str) -> str | None:
    """The catalog a release record's owning kind registers, if it has one.

    The kind registers its default-language catalog. An output whose
    edition-locale publishes in another site language is catalogued in that
    language's copy, beneath its prefix (`es/library/...`), as
    `release/site-languages.toml` decides from the identity.
    """
    kind = release_kind(root, provider, output)
    catalog = _definition(root, kind).get("catalog") if kind else None
    if not catalog:
        return catalog
    import _site_languages

    table = _language_table_root(root)
    tag = _site_languages.publication_language(output, table)
    return _site_languages.language(tag, table).prefix + catalog


def minimal_release_record(root: Path, provider: str, output: str, record: dict) -> dict:
    """The record without the fields `release_record` derives."""
    catalog = release_catalog(root, provider, output)
    if catalog and record.get("catalog") not in (None, catalog):
        raise SchemaError(f"{provider}/{output} is catalogued in {catalog} by its kind, "
                          f"not {record['catalog']}")
    derived = {"schema_version": 1, "id": output, "catalog": catalog}
    return {key: value for key, value in record.items()
            if not (key in RELEASE_DERIVED and derived.get(key) == value)}


def adapter_manifest(root: Path, leaf_dir: Path) -> dict:
    """Propose declarations of existing files; never fabricate missing research."""
    root = Path(root).resolve()
    leaf_dir = Path(leaf_dir)
    if not leaf_dir.is_absolute():
        leaf_dir = root / leaf_dir
    provider, leaf = _identity(root, leaf_dir)
    kind = classify(root, leaf_dir)
    definition = _definition(root, kind)
    owner = _owner(root, provider, leaf)
    data = {"schema_version": 1, "id": f"{provider}/{leaf}", "kind": kind,
            "profile": definition["profile"],
            "source_format": "structured" if kind == "pictorial-dictionary" else "latex",
            "entrypoint": "main.tex", "outputs": _expected_outputs(root, provider, leaf),
            "structure": [{"role": "body", "source": "main.tex", "outputs": ["canonical"]}]}
    for role, name in (("generation", "generation-metadata.tex"), ("web-declaration", "web-edition.toml")):
        if (leaf_dir / name).is_file():
            data["structure"].append({"role": role, "source": name})
    roles = list(dict.fromkeys(definition["required_roles"] + ["proper-components", "chronology-record", "chronology-projection", "interpretations"]))
    for role in roles:
        data["structure"].extend(_find_role(root, leaf_dir, owner, role))
    metadata = leaf_dir / "generation-metadata.tex"
    inherited = INHERIT_RE.search(metadata.read_text(encoding="utf-8")) if metadata.is_file() else None
    if inherited:
        data["canonical_owner"] = f"{provider}/{inherited.group(1)}"
    component_data = _component_data(leaf_dir)
    if component_data:
        data["contracts"] = {"component_schema": component_data["schema"]}
        for key in CONTRACT_FIELDS - {"component_schema"}:
            if key in component_data:
                data["contracts"][key] = component_data[key]
    return data


def _structure_paths(root: Path, record: dict, item: dict, *, must_exist: bool = True) -> list[Path]:
    if "source" in item:
        pattern = f"{record['source_dir']}/{item['source']}"
    else:
        pattern = item["data"]
    paths = _paths(root, pattern, must_exist=must_exist)
    leaf_dir = (root / record["source_dir"]).resolve()
    other = {p for p in PROVIDERS if p != record["provider"]}
    for path in paths:
        resolved = _within(root, path)
        if "source" in item and not resolved.is_relative_to(leaf_dir):
            raise SchemaError("structure source escapes its owning leaf through a symlink")
        for provider in other:
            if resolved.is_relative_to((root / "src" / provider).resolve()):
                raise SchemaError("structure cannot import another provider through a symlink")
    return paths


def _normalise(root: Path, data: dict, manifest_path: Path | None, *,
               output_entrypoint: str | None = None, assembly=None) -> dict:
    if assembly is not None and assembly.root != root:
        raise SchemaError("document assembly belongs to another repository")
    _strict(data, MANIFEST_FIELDS, "publication")
    declared = data
    if manifest_path is not None:
        provider, leaf = _identity(root, manifest_path.parent)
        data = _complete(root, data, provider, leaf, assembly=assembly)
    if type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        raise SchemaError("schema_version must be 1")
    provider, leaf = _id(data.get("id"))
    leaf_dir = root / "src" / provider / leaf
    if manifest_path is not None and manifest_path.resolve().parent != leaf_dir.resolve():
        raise SchemaError("manifest id must match its canonical owning directory")
    kind = _string(data.get("kind"), "kind")
    definition = _definition(root, kind)
    if classify(root, leaf_dir) != kind:
        raise SchemaError("kind disagrees with the registered genre of its owning path")
    if data.get("profile") != definition["profile"]:
        raise SchemaError("profile must be the registered owning profile")
    source_format = data.get("source_format")
    if source_format not in {"latex", "structured", "markdown"}:
        raise SchemaError("source_format must be latex, structured or markdown")
    if source_format != "markdown" and source_format != _source_format(kind):
        raise SchemaError(f"source_format of a {kind} is {_source_format(kind)}")
    entrypoint = _relative(data.get("entrypoint"), "entrypoint")
    if source_format == "markdown" and not entrypoint.endswith(".md"):
        raise SchemaError("markdown entrypoint must have .md extension")
    if source_format == "latex" and not entrypoint.endswith(".tex"):
        raise SchemaError("latex entrypoint must have .tex extension")
    result = dict(data, provider=provider, leaf=leaf, source_dir=f"src/{provider}/{leaf}",
                  manifest_path=manifest_path.relative_to(root).as_posix() if manifest_path else None,
                  manifest_origin="declared" if manifest_path else "adapter",
                  profile_definition=definition, manifest_declared=declared)
    if "document" in data:
        # A [document] table opts the leaf into a document type; its own
        # module owns the declaration's rules (guidance/document-schemas.md).
        import _document_types  # noqa: PLC0415

        try:
            if assembly is None:
                _document_types.declaration(root, leaf_dir)
            else:
                assembly.declaration(leaf_dir)
        except _document_types.DocumentTypeError as exc:
            raise SchemaError(f"document type: {exc}") from exc
    if not isinstance(data.get("outputs"), list) or not data["outputs"]:
        raise SchemaError("outputs must be a nonempty array of tables")
    result["outputs"] = []
    roles = set()
    ids = set()
    for output in data["outputs"]:
        _strict(output, OUTPUT_FIELDS, "output")
        _id(output.get("id"))
        role = output.get("role")
        if role not in OUTPUT_ROLES or role in roles or output["id"] in ids:
            raise SchemaError("output roles and ids must be known and unique")
        roles.add(role)
        ids.add(output["id"])
        expected_id = data["id"] + ("" if role == "canonical" else f"-{role}")
        if output["id"] != expected_id:
            raise SchemaError(f"{role} output id must be {expected_id}")
        path = _relative(output.get("entrypoint"), "output entrypoint")
        if output.get("derivation") not in {"authored", "projection"}:
            raise SchemaError("output derivation must be authored or projection")
        result["outputs"].append(dict(output, source_path=f"{result['source_dir']}/{path}"))
    canonical = next((o for o in result["outputs"] if o["role"] == "canonical"), None)
    if canonical is None or canonical["entrypoint"] != entrypoint:
        raise SchemaError("exactly one canonical output must use the declared entrypoint")
    selected_role = None
    if output_entrypoint is not None:
        _relative(output_entrypoint, "selected output entrypoint")
        selected = [o for o in result["outputs"] if o["entrypoint"] == output_entrypoint]
        if len(selected) != 1:
            raise SchemaError(f"selected output entrypoint must name one declared output: {output_entrypoint}")
        selected_role = selected[0]["role"]
    if source_format in {"latex", "structured"}:
        expected = _expected_outputs(root, provider, leaf)
        if [{k: o[k] for k in OUTPUT_FIELDS} for o in result["outputs"]] != expected:
            raise SchemaError("outputs or authored/projection distinctions disagree with the canonical source contracts")
    structure = data.get("structure")
    if not isinstance(structure, list) or not structure:
        raise SchemaError("structure must be a nonempty array of tables")
    body = [item for item in structure if isinstance(item, dict) and item.get("role") == "body"]
    if len(body) != 1 or body[0].get("source") != entrypoint:
        raise SchemaError("structure must declare one canonical body at its exact entrypoint")
    if "document" in data:
        # A generated entrypoint holds no section of its own: a role naming one
        # describes text that now lives in the regions' section files.
        generated = {output.get("entrypoint") for output in data.get("outputs", []) if isinstance(output, dict)}
        stale = sorted({item.get("role") for item in structure if isinstance(item, dict)
                        and item.get("role") != "body" and item.get("source") in generated})
        if stale:
            raise SchemaError("a role cannot name a generated entrypoint; place its section "
                              "in a [document] region instead: " + ", ".join(stale))
    nodes = {}
    for index, item in enumerate(structure):
        _strict(item, STRUCTURE_FIELDS, "structure")
        role = _string(item.get("role"), "structure role")
        if not KEY.fullmatch(role):
            raise SchemaError("structure role must be lowercase kebab-case")
        if ("source" in item) == ("data" in item):
            raise SchemaError("structure requires exactly one source or data path")
        if "source" in item:
            _relative(item["source"], "structure source", glob=True)
        if "data" in item:
            _relative(item["data"], "structure data", glob=True)
            if not item["data"].startswith("src/"):
                raise SchemaError("structure data must belong beneath src/")
            if item["data"].startswith(tuple(f"src/{p}/" for p in PROVIDERS if p != provider)):
                raise SchemaError("structure cannot import another provider's authored substance")
        key = item.get("key", f"{role}-{index + 1}")
        if not KEY.fullmatch(_string(key, "structure key")) or key in nodes:
            raise SchemaError("structure keys must be kebab-case and unique")
        selected = _strings(item.get("outputs", list(roles)), "structure outputs")
        if not selected or set(selected) - roles:
            raise SchemaError("structure outputs must name existing output roles")
        nodes[key] = _strings(item.get("depends_on", []), "structure depends_on")
        _structure_paths(root, result, item,
                         must_exist=selected_role is None or selected_role in selected)
    _acyclic(nodes, "structure")
    for field in ("content_inputs", "evidence_inputs", "render_inputs"):
        for pattern in _strings(data.get(field, []), field):
            _relative(pattern, field, glob=True)
            if pattern.split("/", 1)[0] in {".git", ".scratch", "build", "pdf", "web"}:
                raise SchemaError(f"{field} must name canonical repository inputs")
            for path in _paths(root, pattern):
                if field != "evidence_inputs":
                    _provider_input(root, path, provider)
                if field == "evidence_inputs" and not _metadata_path(path, root):
                    raise SchemaError("evidence_inputs name metadata, never external witness payloads")
    contracts = data.get("contracts", {})
    _strict(contracts, CONTRACT_FIELDS, "contracts")
    components = _component_data(leaf_dir)
    for key, value in contracts.items():
        if key == "component_schema":
            if type(value) is not int or value not in (1, 2):
                raise SchemaError("component_schema must be integer 1 or 2")
        else:
            _string(value, f"contract {key}")
        actual = components.get("schema" if key == "component_schema" else key)
        if actual != value:
            raise SchemaError(f"contract {key} disagrees with proper-components.toml")
    if components and contracts.get("component_schema") != components["schema"]:
        raise SchemaError("contracts must preserve the existing component schema")
    if components:
        for key in CONTRACT_FIELDS - {"component_schema"}:
            if key in components and contracts.get(key) != components[key]:
                raise SchemaError(f"contracts must preserve the existing {key}")
    if "canonical_owner" in data:
        owner_provider, _ = _id(data["canonical_owner"])
        if owner_provider != provider or data["canonical_owner"] == data["id"]:
            raise SchemaError("canonical_owner must name another same-provider publication")
        _paths(root, f"src/{data['canonical_owner']}/main.tex")
    metadata = leaf_dir / "generation-metadata.tex"
    inherited = INHERIT_RE.search(metadata.read_text(encoding="utf-8")) if metadata.is_file() else None
    expected_owner = f"{provider}/{inherited.group(1)}" if inherited else None
    if data.get("canonical_owner") != expected_owner:
        raise SchemaError("canonical_owner must preserve the exact existing generation inheritance")
    _inheritance_cycle(root, data["id"])
    for output in result["outputs"]:
        for path in _paths(root, output["source_path"],
                           must_exist=selected_role is None or output["role"] == selected_role):
            if not path.resolve().is_relative_to(leaf_dir.resolve()):
                raise SchemaError("output entrypoint escapes its owning leaf through a symlink")
    return result


def _acyclic(nodes: dict[str, list[str]], label: str) -> None:
    visited, active = set(), set()

    def visit(key):
        if key not in nodes:
            raise SchemaError(f"{label} dependency names unknown key {key}")
        if key in active:
            raise SchemaError(f"{label} dependency cycle at {key}")
        if key in visited:
            return
        active.add(key)
        for dependency in nodes[key]:
            visit(dependency)
        active.remove(key)
        visited.add(key)
    for key in nodes:
        visit(key)


def load_manifest(root: Path, path: Path, *, output_entrypoint: str | None = None,
                  assembly=None) -> dict:
    """Validate a declaration, requiring all outputs unless one edition is selected.

    Staged edition consumers require their own and shared input files. All
    declarations and existing paths retain their shape and ownership checks.
    Ordinary publication validation requires the complete declared family.
    """
    root = Path(root).resolve()
    path = Path(path)
    if not path.is_absolute():
        path = root / path
    _within(root, path)
    if path.name != MANIFEST:
        raise SchemaError(f"publication manifest must be named {MANIFEST}")
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise SchemaError(f"cannot read {path.relative_to(root)}: {exc}") from exc
    return _normalise(root, data, path, output_entrypoint=output_entrypoint, assembly=assembly)


def _provider_named_files(base: Path, names: tuple[str, ...]) -> dict[str, list[Path]]:
    """Find named files beneath one provider root without descending into evaluations/."""
    found: dict[str, list[Path]] = {name: [] for name in names}
    if not base.is_dir():
        return found
    wanted = set(names)
    stack = [str(base)]
    while stack:
        current = stack.pop()
        try:
            listing = os.scandir(current)
        except OSError:
            continue
        with listing:
            for entry in listing:
                name = entry.name
                if name == "evaluations":
                    continue
                if entry.is_dir(follow_symlinks=False):
                    stack.append(entry.path)
                elif name in wanted and entry.is_file(follow_symlinks=True):
                    found[name].append(Path(entry.path))
    for paths in found.values():
        paths.sort()
    return found


def publication_owners(root: Path) -> set[str]:
    """Every owner discovery must validate, including orphan manifests."""
    source = root / "src"
    found: set[str] = set()
    for provider in PROVIDERS:
        by_name = _provider_named_files(source / provider, ("main.tex", MANIFEST))
        for paths in by_name.values():
            for path in paths:
                found.add(path.parent.relative_to(source).as_posix())
    return found


def discover(root: Path = ROOT, *, assembly=None, owners=None) -> list[dict]:
    """All main.tex leaves, including invalid/missing declarations as records."""
    from _document_types import Assembly

    root = Path(root).resolve()
    assembly = Assembly(root) if assembly is None else assembly
    records = []
    discovered_by_provider = {
        provider: _provider_named_files(root / "src" / provider, ("main.tex", MANIFEST))
        for provider in PROVIDERS
    }
    for provider in PROVIDERS:
        for main in discovered_by_provider[provider]["main.tex"]:
            if owners is not None and main.parent.relative_to(root / "src").as_posix() not in owners:
                continue
            manifest = main.parent / MANIFEST
            try:
                record = load_manifest(root, manifest, assembly=assembly) if manifest.is_file() else _normalise(
                    root, adapter_manifest(root, main.parent), None, assembly=assembly)
            except (SchemaError, OSError, UnicodeError) as exc:
                leaf = main.parent.relative_to(root / "src" / provider).as_posix()
                record = {"id": f"{provider}/{leaf}", "provider": provider, "leaf": leaf,
                          "source_dir": main.parent.relative_to(root).as_posix(),
                          "manifest_path": manifest.relative_to(root).as_posix() if manifest.exists() else None,
                          "manifest_origin": "declared" if manifest.exists() else "adapter",
                          "outputs": [], "discovery_error": str(exc)}
            records.append(record)
    # Orphan manifests are findings, never an excuse to change the source census.
    known = {r["manifest_path"] for r in records}
    for provider in PROVIDERS:
        for manifest in discovered_by_provider[provider][MANIFEST]:
            if owners is not None and manifest.parent.relative_to(root / "src").as_posix() not in owners:
                continue
            relative = manifest.relative_to(root).as_posix()
            if relative not in known:
                leaf = manifest.parent.relative_to(root / "src" / provider).as_posix()
                try:
                    future = load_manifest(root, manifest, assembly=assembly)
                    if future["source_format"] != "markdown":
                        raise SchemaError("orphan manifest has no canonical main.tex source")
                    records.append(future)
                except (SchemaError, OSError, UnicodeError) as exc:
                    records.append({"id": f"{provider}/{leaf}", "provider": provider, "leaf": leaf,
                                    "source_dir": manifest.parent.relative_to(root).as_posix(),
                                    "manifest_path": relative, "manifest_origin": "declared", "outputs": [],
                                    "discovery_error": f"orphan or invalid manifest: {exc}"})
    return sorted(records, key=lambda r: r["id"])


def _raw_manifest(data: dict) -> dict:
    raw = {k: v for k, v in data.items() if k not in DERIVED_FIELDS}
    if isinstance(raw.get("outputs"), list):
        raw["outputs"] = [{k: v for k, v in item.items() if k != "source_path"}
                          if isinstance(item, dict) else item for item in raw["outputs"]]
    return raw


def minimal_manifest(root: Path, data: dict) -> dict:
    """The declaration without anything its path, kind or records derive."""
    root = Path(root).resolve()
    provider, leaf = _id(data["id"])
    completed = _complete(root, {k: v for k, v in data.items() if k not in DERIVED_MANIFEST_FIELDS
                                 and k != "structure"} | {"structure": []}, provider, leaf)
    derived = {json.dumps(item, sort_keys=True) for item in completed["structure"]}
    raw = {k: v for k, v in _raw_manifest(data).items() if k not in DERIVED_MANIFEST_FIELDS}
    raw["structure"] = [item for item in data.get("structure", [])
                        if json.dumps(item, sort_keys=True) not in derived]
    return raw


def dumps_manifest(data: dict) -> str:
    """Serialize only canonical manifest fields, with deterministic ordering."""
    raw = _raw_manifest(data)
    _strict(raw, MANIFEST_FIELDS, "publication")
    lines = []
    scalar_keys = ("schema_version", "id", "kind", "profile", "source_format", "entrypoint", "canonical_owner")
    for key in scalar_keys + ("content_inputs", "evidence_inputs", "render_inputs"):
        if key in raw:
            lines.append(f"{key} = {json.dumps(raw[key], ensure_ascii=False)}")
    if raw.get("contracts"):
        lines += ["", "[contracts]"]
        lines += [f"{k} = {json.dumps(v, ensure_ascii=False)}" for k, v in sorted(raw["contracts"].items())]
    for table, fields in (("outputs", OUTPUT_FIELDS), ("structure", STRUCTURE_FIELDS)):
        for item in raw.get(table, []):
            _strict(item, fields, table)
            lines += ["", f"[[{table}]]"]
            for key, value in item.items():
                if key in fields:
                    lines.append(f"{key} = {json.dumps(value, ensure_ascii=False)}")
    return "\n".join(lines) + "\n"


def _source_files(root: Path, base: Path, *, evidence: bool) -> set[Path]:
    result = set()
    if not base.exists():
        return result
    for path in base.rglob("*"):
        if not path.is_file() or any(p in {".scratch", "__pycache__"} for p in path.relative_to(base).parts):
            continue
        parts = set(path.relative_to(base).parts[:-1])
        if parts & {"evaluations", "evaluation"}:
            continue  # Historical run archives do not define the current work.
        if evidence and path.name in OPERATIONAL_RECORDS:
            continue  # Acceptance/install bookkeeping cannot change its own seal.
        audit = bool(parts & AUDIT_DIRS)
        if audit != evidence:
            continue
        if evidence and (path.suffix not in TEXT_SUFFIXES or "artifacts" in path.parts):
            continue
        _within(root, path)
        if path.name != MANIFEST:
            result.add(path)
    return result


def _literal_closure(root: Path, record: dict, *, assembly=None) -> tuple[set[Path], list[str]]:
    """Conservative literal edges only; computed TeX is explicitly unproven."""
    if assembly is None:
        from _document_types import Assembly
        assembly = Assembly(root)
    files, pending, graph, unresolved = set(), [], {}, []
    for output in record["outputs"]:
        pending.append(root / output["source_path"])
    bases = (root / "src" / record["provider"], root / "src")
    while pending:
        path = pending.pop()
        if path in files:
            continue
        _within(root, path)
        _provider_input(root, path, record["provider"])
        files.add(path)
        graph[path.as_posix()] = []
        if path.suffix not in {".tex", ".sty", ".cls"}:
            continue
        text = re.sub(r"(?<!\\)%[^\n]*", "", assembly.read_text(path))
        for argument in INPUT_RE.findall(text):
            if "\\" in argument or "#" in argument:
                unresolved.append(f"{path.relative_to(root)}: computed input {argument}")
                continue
            _relative(argument.strip(), "literal TeX input")
            target = None
            for base in (path.parent,) + bases:
                for candidate in (base / argument, base / f"{argument}.tex"):
                    if assembly.is_file(candidate):
                        target = _within(root, candidate)
                        break
                if target:
                    break
            if target:
                graph[path.as_posix()].append(target.as_posix())
                pending.append(target)
            else:
                raise SchemaError(f"{path.relative_to(root)}: unresolved literal input {argument}")
    _acyclic(graph, "literal TeX source")
    return files, sorted(set(unresolved))


def _file_hash(path: Path) -> bytes:
    # One publication operation may consume the same artwork or preamble in
    # hundreds of outputs. Reuse only while the file's identity/stats agree;
    # a concurrent write invalidates the cache and cannot create a mixed seal.
    for _ in range(3):
        before = path.stat()
        signature = (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns, before.st_ctime_ns)
        held = _FILE_HASHES.get(path)
        if held and held[0] == signature:
            return held[1]
        digest = hashlib.sha256(path.read_bytes()).digest()
        after = path.stat()
        if signature == (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns, after.st_ctime_ns):
            _FILE_HASHES[path] = (signature, digest)
            return digest
    raise SchemaError(f"source changed while its identity was being read: {path.name}")


def _web_declaration_identity(path: Path) -> bytes:
    """Seal reader decisions without the inspection this seal lets us record.

    `reviewed` dates the eligibility declaration and remains part of identity.
    Only the three inspection fields at their admitted locations are receipts;
    same-named fields elsewhere, and all reader-affecting values, remain sealed.
    The owning web-declaration gate still validates the complete original record.
    """
    raw = path.read_bytes()
    if hashlib.sha256(raw).digest() != _file_hash(path):
        raise SchemaError(f"source changed while its identity was being read: {path.name}")
    try:
        data = tomllib.loads(raw.decode("utf-8"))
        fields = ("inspected", "inspected_by", "inspection")
        for key in fields:
            data.pop(key, None)
        companions = data.get("companions")
        if isinstance(companions, dict):
            for edition in ("synthesis", "homily"):
                table = companions.get(edition)
                if isinstance(table, dict):
                    for key in fields:
                        table.pop(key, None)
                    if not table:
                        companions.pop(edition)
            if not companions:
                data.pop("companions")
        payload = json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
    except (UnicodeError, tomllib.TOMLDecodeError, TypeError) as error:
        raise SchemaError(f"invalid web declaration identity: {error}") from error
    return hashlib.sha256(payload).digest()


def _digest(root: Path, paths: set[Path], declaration=None, *, projections=None, virtual=None) -> dict:
    digest = hashlib.sha256()
    if declaration is not None:
        digest.update(json.dumps(declaration, sort_keys=True, separators=(",", ":")).encode())
        digest.update(b"\0")
    names = []
    for path in sorted(paths, key=lambda p: p.relative_to(root).as_posix()):
        name = path.relative_to(root).as_posix()
        names.append(name)
        digest.update(name.encode())
        digest.update(b"\0")
        if projections and path in projections:
            digest.update(projections[path])
        else:
            text = virtual.get(path) if virtual is not None else None
            digest.update(hashlib.sha256(text.encode("utf-8")).digest()
                          if text is not None else _file_hash(path))
    return {"sha256": digest.hexdigest(), "inputs": names}


def _source_module():
    global _SOURCE_MODULE
    if _SOURCE_MODULE is None:
        loader = importlib.machinery.SourceFileLoader("_document_schema_source_library", str(ROOT / "tools/source-library"))
        spec = importlib.util.spec_from_loader(loader.name, loader)
        module = importlib.util.module_from_spec(spec)
        sys.modules[loader.name] = module
        loader.exec_module(module)
        _SOURCE_MODULE = module
    return _SOURCE_MODULE


_FAST_ID_RE = re.compile(rb'^\s*id\s*=\s*"([^"\\\r\n]+)"\s*(?:#[^\r\n]*)?$', re.M)


def _extract_toml_id(path_str: str) -> str | None:
    try:
        with open(path_str, "rb") as handle:
            head = handle.read(1024)
        match = _FAST_ID_RE.search(head)
        if match is not None:
            return match.group(1).decode("utf-8")
        with open(path_str, "rb") as handle:
            data = tomllib.loads(handle.read().decode("utf-8"))
        identifier = data.get("id")
        return identifier if isinstance(identifier, str) else None
    except (OSError, UnicodeError, tomllib.TOMLDecodeError):
        return None


def _scan_source_index(root: Path) -> dict[str, Path]:
    """Scan canonical source-library manifests to map ``id -> Path`` quickly."""
    sources = root / "src/sources"
    if not sources.is_dir():
        return {}

    def scan_author(author_path: str) -> list[tuple[str, str]]:
        found: list[tuple[str, str]] = []
        try:
            works_it = os.scandir(author_path)
        except OSError:
            return found
        with works_it:
            for work in works_it:
                if not work.is_dir(follow_symlinks=False):
                    continue
                work_toml = os.path.join(work.path, "work.toml")
                if os.path.isfile(work_toml) and not os.path.islink(work_toml):
                    ident = _extract_toml_id(work_toml)
                    if ident is not None:
                        found.append((work_toml, ident))
                editions_dir = os.path.join(work.path, "editions")
                try:
                    ed_it = os.scandir(editions_dir)
                except OSError:
                    continue
                with ed_it:
                    for ed in ed_it:
                        if not ed.is_dir(follow_symlinks=False):
                            continue
                        ed_toml = os.path.join(ed.path, "edition.toml")
                        if os.path.isfile(ed_toml) and not os.path.islink(ed_toml):
                            ident = _extract_toml_id(ed_toml)
                            if ident is not None:
                                found.append((ed_toml, ident))
                        arts_dir = os.path.join(ed.path, "artifacts")
                        try:
                            art_it = os.scandir(arts_dir)
                        except OSError:
                            art_it = None
                        if art_it is not None:
                            with art_it:
                                for art in art_it:
                                    if not art.is_dir(follow_symlinks=False):
                                        continue
                                    art_toml = os.path.join(art.path, "artifact.toml")
                                    if os.path.isfile(art_toml) and not os.path.islink(art_toml):
                                        ident = _extract_toml_id(art_toml)
                                        if ident is not None:
                                            found.append((art_toml, ident))
                        for sub in ("segments", "passages"):
                            sub_dir = os.path.join(ed.path, sub)
                            try:
                                sub_it = os.scandir(sub_dir)
                            except OSError:
                                continue
                            with sub_it:
                                for item in sub_it:
                                    if item.name.endswith(".toml") and item.is_file(follow_symlinks=False):
                                        ident = _extract_toml_id(item.path)
                                        if ident is not None:
                                            found.append((item.path, ident))
        return found

    pairs: list[tuple[str, str]] = []
    corpora_dir = sources / "corpora"
    if corpora_dir.is_dir() and not corpora_dir.is_symlink():
        with os.scandir(corpora_dir) as listing:
            for entry in listing:
                if entry.name.endswith(".toml") and entry.is_file(follow_symlinks=False):
                    ident = _extract_toml_id(entry.path)
                    if ident is not None:
                        pairs.append((entry.path, ident))
    works_dir = sources / "works"
    if works_dir.is_dir() and not works_dir.is_symlink():
        authors = [e.path for e in os.scandir(works_dir) if e.is_dir(follow_symlinks=False)]
        counter = getattr(os, "process_cpu_count", None) or os.cpu_count
        workers = min(8, (counter() if callable(counter) else None) or 4)
        if workers > 1 and len(authors) >= 8:
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max_workers=workers) as pool:
                for batch in pool.map(scan_author, authors):
                    pairs.extend(batch)
        else:
            for author in authors:
                pairs.extend(scan_author(author))
    pairs.sort(key=lambda row: row[0])
    index: dict[str, Path] = {}
    for path_str, ident in pairs:
        if ident in index:
            raise SchemaError("source metadata has duplicate identities")
        index[ident] = Path(path_str)
    return index


class _LazySourceIndex(dict):
    """Source-id -> manifest-path index resolved directly before any full walk.

    Direct resolution checks canonical and work-scoped manifest paths first and
    verifies the manifest's declared `id` before caching. A genuine miss (or
    whole-index iteration) falls back to `_scan_source_index(root)` once.
    """

    def __init__(self, root: Path):
        super().__init__()
        self._root = root
        self._complete = False

    def _materialize(self) -> None:
        if not self._complete:
            super().update(_scan_source_index(self._root))
            self._complete = True

    def _resolve(self, key: str) -> Path | None:
        if super().__contains__(key):
            return super().__getitem__(key)
        if self._complete:
            return None
        candidate = _canonical_source_path(self._root, key)
        if candidate is not None and _extract_toml_id(str(candidate)) == key:
            super().__setitem__(key, candidate)
            return candidate
        self._materialize()
        return super().get(key)

    def __contains__(self, key: object) -> bool:
        if not isinstance(key, str):
            return False
        if super().__contains__(key):
            return True
        return self._resolve(key) is not None

    def __getitem__(self, key: str) -> Path:
        found = self._resolve(key)
        if found is None:
            raise KeyError(key)
        return found

    def get(self, key: str, default=None):
        if not isinstance(key, str):
            return default
        found = self._resolve(key)
        return default if found is None else found

    def __len__(self) -> int:
        self._materialize()
        return super().__len__()

    def __iter__(self):
        self._materialize()
        return super().__iter__()

    def keys(self):
        self._materialize()
        return super().keys()

    def values(self):
        self._materialize()
        return super().values()

    def items(self):
        self._materialize()
        return super().items()


def _warm_source_index(root: Path) -> dict[str, Path]:
    """Install a lazy source-id resolver for forked batch conversions."""
    if root not in _SOURCE_INDEX:
        _SOURCE_INDEX[root] = _LazySourceIndex(root)
    return _SOURCE_INDEX[root]


def _source_index(root: Path, *, refresh: bool = False) -> dict[str, Path]:
    if root not in _SOURCE_INDEX or refresh:
        _SOURCE_INDEX[root] = _scan_source_index(root)
    return _SOURCE_INDEX[root]


_SOURCE_ID_PART = re.compile(r"[a-z0-9][a-z0-9-]*\Z")


def _match_toml_id(path_str: str, source_id: str) -> Path | None:
    if os.path.isfile(path_str) and _extract_toml_id(path_str) == source_id:
        return Path(path_str)
    return None


def _search_edition_dirs(editions_dir: str, kind: str, tail_parts: list[str], source_id: str) -> Path | None:
    """Resolve an edition, artifact, segment, or passage within one work's editions/."""
    try:
        ed_entries = [e.path for e in os.scandir(editions_dir) if e.is_dir(follow_symlinks=False)]
    except OSError:
        return None
    if kind == "edition":
        for ed_path in ed_entries:
            hit = _match_toml_id(os.path.join(ed_path, "edition.toml"), source_id)
            if hit is not None:
                return hit
        return None
    # An id that stops at its edition names nothing within one.
    if not tail_parts:
        return None
    if kind == "artifact":
        slugs = [tail_parts[-1]]
        joined_dash = "-".join(tail_parts)
        if joined_dash != slugs[0]:
            slugs.append(joined_dash)
        for ed_path in ed_entries:
            art_root = os.path.join(ed_path, "artifacts")
            for slug in slugs:
                hit = _match_toml_id(os.path.join(art_root, slug, "artifact.toml"), source_id)
                if hit is not None:
                    return hit
        # Fall back to checking every artifact directory under this one work (typically 1-20).
        for ed_path in ed_entries:
            art_root = os.path.join(ed_path, "artifacts")
            try:
                art_entries = list(os.scandir(art_root))
            except OSError:
                continue
            for art in art_entries:
                if art.is_dir(follow_symlinks=False):
                    hit = _match_toml_id(os.path.join(art.path, "artifact.toml"), source_id)
                    if hit is not None:
                        return hit
        return None
    if kind in {"segment", "passage"}:
        sub_name = kind + "s"
        file_names = []
        for sep in ("-", ".", "--"):
            fname = sep.join(tail_parts) + ".toml"
            if fname not in file_names:
                file_names.append(fname)
        if tail_parts:
            last_fname = tail_parts[-1] + ".toml"
            if last_fname not in file_names:
                file_names.append(last_fname)
            joined = "-".join(tail_parts)
            if joined.startswith(("publish-", "verify-")):
                doubled = joined.replace("-", "--", 1) + ".toml"
                if doubled not in file_names:
                    file_names.append(doubled)
        for ed_path in ed_entries:
            sub_dir = os.path.join(ed_path, sub_name)
            for fname in file_names:
                hit = _match_toml_id(os.path.join(sub_dir, fname), source_id)
                if hit is not None:
                    return hit
        # Small segment/passage directories (e.g., renamed segment slugs): scan only this work.
        for ed_path in ed_entries:
            sub_dir = os.path.join(ed_path, sub_name)
            try:
                entries = [e.path for e in os.scandir(sub_dir) if e.name.endswith(".toml") and e.is_file(follow_symlinks=False)]
            except OSError:
                continue
            if len(entries) <= 64:
                for entry_path in entries:
                    if _extract_toml_id(entry_path) == source_id:
                        return Path(entry_path)
    return None


def _canonical_source_path(root: Path, source_id: str) -> Path | None:
    """Resolve a canonical source-library manifest path without a full tree scan."""
    parts = source_id.split(".")
    if len(parts) < 2 or not all(_SOURCE_ID_PART.fullmatch(part) for part in parts):
        return None
    kind = parts[0]
    sources = root / "src/sources"
    if kind == "corpus":
        for candidate_name in ("-".join(parts[1:]) + ".toml", parts[-1] + ".toml"):
            candidate = sources / "corpora" / candidate_name
            if candidate.is_file():
                return candidate
        corpora_dir = sources / "corpora"
        if corpora_dir.is_dir():
            try:
                for entry in os.scandir(corpora_dir):
                    if entry.name.endswith(".toml") and entry.is_file(follow_symlinks=False):
                        if _extract_toml_id(entry.path) == source_id:
                            return Path(entry.path)
            except OSError:
                pass
        return None
    works = sources / "works"
    if kind == "work":
        if len(parts) == 3:
            candidate = works / parts[1] / parts[2] / "work.toml"
            if candidate.is_file():
                return candidate
        elif len(parts) == 2:
            candidate = works / "anonymous" / parts[1] / "work.toml"
            if candidate.is_file():
                return candidate
        if parts[1] == "papal" and len(parts) >= 4:
            papal_dir = works / "papal-documents"
            if papal_dir.is_dir():
                needle = parts[3]
                try:
                    for entry in os.scandir(papal_dir):
                        if needle in entry.name and entry.is_dir(follow_symlinks=False):
                            hit = _match_toml_id(os.path.join(entry.path, "work.toml"), source_id)
                            if hit is not None:
                                return hit
                except OSError:
                    pass
        return None
    if kind == "edition" and len(parts) == 3:
        return _search_edition_dirs(os.path.join(works, "anonymous", parts[1], "editions"), kind, [], source_id)
    if len(parts) < 4:
        return None
    # The canonical place first. One edition can hold both `97-1.toml` and
    # `97.1.toml`, so the declared id decides; a namesake is passed over.
    edition_dir = works / parts[1] / parts[2] / "editions" / parts[3]
    places = []
    if kind == "edition" and len(parts) == 4:
        places = [edition_dir / "edition.toml"]
    elif kind == "artifact" and len(parts) >= 5:
        places = [edition_dir / "artifacts" / parts[-1] / "artifact.toml"]
    elif kind in {"segment", "passage"} and len(parts) >= 5:
        places = [edition_dir / (kind + "s") / (sep.join(parts[4:]) + ".toml") for sep in ("-", ".")]
    for candidate in places:
        hit = _match_toml_id(str(candidate), source_id)
        if hit is not None:
            return hit
    # Work-scoped fallback for date-prefixed edition dirs, papal works, and renamed slugs.
    tail_parts = parts[4:] if len(parts) >= 5 else []
    if parts[1] == "papal" and len(parts) >= 5:
        papal_dir = works / "papal-documents"
        if papal_dir.is_dir():
            needle = parts[3]
            papal_tail = parts[5:] if len(parts) >= 6 else []
            try:
                for entry in os.scandir(papal_dir):
                    if needle in entry.name and entry.is_dir(follow_symlinks=False):
                        hit = _search_edition_dirs(os.path.join(entry.path, "editions"), kind, papal_tail, source_id)
                        if hit is not None:
                            return hit
            except OSError:
                pass
        return None
    work_editions = os.path.join(works, parts[1], parts[2], "editions")
    if os.path.isdir(work_editions):
        hit = _search_edition_dirs(work_editions, kind, tail_parts, source_id)
        if hit is not None:
            return hit
    # The id names its edition directory exactly but not the file, as where
    # `…2.82` is kept in `2-082.toml`. That one directory is worth reading
    # whatever its size; the alternative is every manifest in the library.
    if kind in {"segment", "passage"} and len(parts) >= 5:
        try:
            with os.scandir(os.path.join(work_editions, parts[3], kind + "s")) as listing:
                for entry in listing:
                    if (entry.name.endswith(".toml") and entry.is_file(follow_symlinks=False)
                            and _extract_toml_id(entry.path) == source_id):
                        return Path(entry.path)
        except OSError:
            pass
    # Anonymous works omit "anonymous" from their id (e.g. passage.book-of-jubilees.<ed>.<slug>).
    anon_editions = os.path.join(works, "anonymous", parts[1], "editions")
    if os.path.isdir(anon_editions):
        hit = _search_edition_dirs(anon_editions, kind, parts[3:], source_id)
        if hit is not None:
            return hit
    # The Acta are kept under the Holy See, one edition directory to a volume
    # (e.g. `artifact.acta-papal-archives.aas.050.<slug>` beneath `1958-acta-aas-050`).
    acta = {"aas": "acta-apostolicae-sedis", "ass": "acta-sanctae-sedis"}.get(parts[2])
    if parts[1] == "acta-papal-archives" and acta and len(parts) >= 5:
        acta_editions = os.path.join(works, "holy-see", acta, "editions")
        hit = _search_edition_dirs(acta_editions, kind, parts[5:] or parts[4:], source_id)
        if hit is not None:
            return hit
        if kind == "artifact":
            volume = f"*-{parts[2]}-{parts[3]}/artifacts/*/artifact.toml"
            for path in sorted(Path(acta_editions).glob(volume)):
                if _extract_toml_id(str(path)) == source_id:
                    return path
    # Author-scoped fallback when the work directory slug differs from the id segment.
    author_dir = os.path.join(works, parts[1])
    if os.path.isdir(author_dir):
        try:
            work_dirs = [e.path for e in os.scandir(author_dir) if e.is_dir(follow_symlinks=False) and e.name != parts[2]]
        except OSError:
            work_dirs = []
        if len(work_dirs) <= 40:
            for wdir in work_dirs:
                ed_dir = os.path.join(wdir, "editions")
                if os.path.isdir(ed_dir):
                    hit = _search_edition_dirs(ed_dir, kind, tail_parts, source_id)
                    if hit is not None:
                        return hit
    return None


_EVIDENCE_TOML_EDGES: dict[Path, tuple[tuple[int, int, int, int, int], tuple[str, ...], tuple[str, ...]]] = {}
_SOURCE_METADATA_EDGES: dict[Path, tuple[tuple[int, int, int, int, int], str | None, tuple[str, ...]]] = {}


def _stat_signature(path: Path) -> tuple[int, int, int, int, int]:
    st = path.stat()
    return (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)


def _evidence_toml_edges(path: Path) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Stat-cached binding source_ids and review-dependency patterns for one TOML."""
    sig = _stat_signature(path)
    cached = _EVIDENCE_TOML_EDGES.get(path)
    if cached is not None and cached[0] == sig:
        return cached[1], cached[2]
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    sids: list[str] = []
    patterns: list[str] = []
    if path.name == "source-bindings.toml":
        for binding in data.get("bindings", []):
            if isinstance(binding, dict) and isinstance(binding.get("source_id"), str):
                sids.append(binding["source_id"])
    if path.name == "review-dependencies.toml":
        patterns.extend(_strings(data.get("paths", []), "review dependencies paths"))
    result = (tuple(sids), tuple(patterns))
    if _stat_signature(path) == sig:
        _EVIDENCE_TOML_EDGES[path] = (sig, result[0], result[1])
    return result


def _source_metadata_edges(path: Path, module) -> tuple[str | None, tuple[str, ...]]:
    """Stat-cached (id, dependency_ids) for one source-library metadata TOML."""
    sig = _stat_signature(path)
    cached = _SOURCE_METADATA_EDGES.get(path)
    if cached is not None and cached[0] == sig:
        return cached[1], cached[2]
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    ident = data.get("id")
    record = SimpleNamespace(record_type=data.get("record_type"), data=data)
    deps = tuple(module._dependency_ids(record))
    if _stat_signature(path) == sig:
        _SOURCE_METADATA_EDGES[path] = (sig, ident, deps)
    return ident, deps


def _evidence_ancestry(root: Path, evidence: set[Path], *, source_ids=(),
                       validated_toml: set[bytes] | None = None) -> set[Path]:
    """Follow declared owners and source-library ancestry, without payload IO."""
    if validated_toml is None:
        validated_toml = _VALIDATED_TOML
    evidence = {p for p in evidence if p.name not in OPERATIONAL_RECORDS}
    result = set(evidence)
    source_ids = set(source_ids)
    pending = list(evidence)
    seen = set()
    while pending:
        path = pending.pop()
        if path in seen:
            continue
        seen.add(path)
        if path.suffix != ".toml":
            continue
        if path.name in {"source-bindings.toml", "review-dependencies.toml"}:
            sids, patterns = _evidence_toml_edges(path)
            source_ids.update(sids)
            for pattern in patterns:
                if not pattern.startswith("src/"):
                    raise SchemaError("review dependencies must remain beneath src/")
                for dependency in _review_dependency_paths(root, pattern):
                    if dependency.name in OPERATIONAL_RECORDS:
                        continue
                    result.add(dependency)
                    pending.append(dependency)
            continue
        # Other TOMLs contribute their bytes, but have no edges to follow.
        # Validate every distinct text once, retaining only its digest.
        text = path.read_text(encoding="utf-8")
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        if digest not in validated_toml:
            tomllib.loads(text)
            validated_toml.add(digest)
    if not source_ids:
        return result
    module = _source_module()
    index = _SOURCE_INDEX.get(root)
    visited = set()
    active = set()

    def visit(source_id):
        nonlocal index
        if source_id in active:
            raise SchemaError(f"source metadata dependency cycle: {source_id}")
        if source_id in visited:
            return
        path = None
        ident = None
        deps = None
        if index is not None and source_id in index:
            path = index[source_id]
        else:
            candidate = _canonical_source_path(root, source_id)
            if candidate is not None:
                _within(root, candidate)
                cand_id, cand_deps = _source_metadata_edges(candidate, module)
                if cand_id == source_id:
                    path = candidate
                    ident = cand_id
                    deps = cand_deps
        if path is None:
            if index is None:
                walked = root not in _SOURCE_INDEX
                index = _source_index(root)
            else:
                walked = False
            if source_id not in index and not walked:
                index = _source_index(root, refresh=True)
            if source_id not in index:
                raise SchemaError(f"bound source has no canonical metadata record: {source_id}")
            path = index[source_id]
        _within(root, path)
        if deps is None:
            ident, deps = _source_metadata_edges(path, module)
        if ident != source_id:
            raise SchemaError(f"bound source metadata identity changed: {source_id}")
        active.add(source_id)
        result.add(path)
        for dependency in deps:
            visit(dependency)
        active.remove(source_id)
        visited.add(source_id)
    for source_id in sorted(source_ids):
        visit(source_id)
    return result


def _review_dependency_paths(root: Path, pattern: str) -> set[Path]:
    """Directory declarations expand to metadata; payload declarations to owners."""
    _relative(pattern, "review dependency", glob=True)
    matches = list(root.glob(pattern)) if any(c in pattern for c in "*?[") else [root / pattern]
    result = set()

    def artifact_owner(path):
        return next((parent / "artifact.toml" for parent in path.parents
                     if parent.is_relative_to(root) and (parent / "artifact.toml").is_file()), None)

    for match in matches:
        _within(root, match)
        if not match.exists():
            owner = artifact_owner(match)
            if owner is not None and match.name not in {"artifact.toml", "edition.toml", "work.toml"}:
                result.add(owner)
                continue
            raise SchemaError(f"review dependency does not exist: {pattern}")
        paths = match.rglob("*") if match.is_dir() else [match]
        for path in paths:
            _within(root, path)
            if not path.is_file():
                continue
            if _metadata_path(path, root):
                result.add(path)
            else:
                # A legacy seal may name an exact lawful text or scan.  Its
                # owner's artifact.toml carries hash/rights identity here;
                # exhaustive byte verification still belongs to its gate.
                owner = artifact_owner(path)
                if owner is not None:
                    result.add(owner)
                elif not match.is_dir():
                    raise SchemaError(f"review payload has no controlling metadata owner: {pattern}")
    if not result:
        raise SchemaError(f"review dependency has no metadata files: {pattern}")
    return result


def evidence_metadata(root: Path, paths, *, source_ids=()) -> set[Path]:
    """Public metadata-only evidence closure, usable before a manifest exists.

    File/directory paths may be repository-relative or absolute beneath root.
    Current source/binding metadata is included; operational review/install
    receipts and external witness payloads are not read or added.
    """
    root = Path(root).resolve()
    initial = set()
    for value in paths:
        path = Path(value)
        relative = _within(root, path if path.is_absolute() else root / path).relative_to(root).as_posix()
        initial.update(p for p in _review_dependency_paths(root, relative)
                       if p.name not in OPERATIONAL_RECORDS and "evaluations" not in p.parts)
    return _evidence_ancestry(root, initial, source_ids=source_ids)


def identities(root: Path, record: dict, *, output: str | None = None, assembly=None) -> dict:
    """Source identities, not a rendered-artifact or witness-byte approval.

    `assembly` is the caller's operation-scoped `_document_types.Assembly`,
    shared so many records need not each re-prepare the same projections.
    """
    root = Path(root).resolve()
    if record.get("discovery_error"):
        raise SchemaError(record["discovery_error"])
    leaf_dir = root / record["source_dir"]
    if assembly is None:
        from _document_types import Assembly
        assembly = Assembly(root)
    elif assembly.root != root:
        raise SchemaError("document assembly belongs to another repository")
    virtual = assembly.files(leaf_dir)
    owner = _owner(root, record["provider"], record["leaf"])
    content = _source_files(root, leaf_dir, evidence=False)
    evidence = _source_files(root, leaf_dir, evidence=True)
    for path in virtual:
        target = evidence if set(path.relative_to(leaf_dir).parts[:-1]) & AUDIT_DIRS else content
        target.add(path)
    profile = root / record["profile"]
    if profile.is_file():
        evidence.add(profile)
    for base in (owner / "shared", owner / "research"):
        if base.name == "research":
            evidence.update(p for p in base.rglob("*") if p.is_file() and p.suffix in TEXT_SUFFIXES
                            and p.name not in OPERATIONAL_RECORDS and "evaluations" not in p.parts)
        else:
            content.update(_source_files(root, base, evidence=False))
            evidence.update(_source_files(root, base, evidence=True))
    closure, unresolved = _literal_closure(root, record, assembly=assembly)
    content.update(closure)
    for item in record["structure"]:
        paths = _structure_paths(root, record, item)
        if item["role"] in ROLE_PATHS and item["role"] not in {"daily-prayers", "sacrament-matrix", "sacrament-lexicon", "sacrament-summaries", "initiation-table", "object-records", "dictionary-selections", "module-selection", "chronology-projection"}:
            evidence.update(paths)
        else:
            content.update(paths)
    render = set(content)
    render.update(assembly.dependencies(leaf_dir))
    render_cache = getattr(assembly, "_static_render_paths", None)
    if render_cache is None:
        render_cache = {}
        assembly._static_render_paths = render_cache
    is_pictorial = record["kind"] == "pictorial-dictionary"
    static_render = render_cache.get(is_pictorial)
    if static_render is None:
        render_patterns = ["src/common/*.tex", "src/common/*.sty", "scripts/*.py",
                           "scripts/document_schema_checks/*.py",
                           "tools/web-edition", str(REGISTRY), "Makefile"]
        if is_pictorial:
            render_patterns.append("tools/render-sanctuary-dictionary")
        gathered: set[Path] = set()
        for pattern in render_patterns:
            gathered.update(_paths(root, pattern, must_exist=False))
        static_render = frozenset(gathered)
        render_cache[is_pictorial] = static_render
    render.update(static_render)
    for field, target in (("content_inputs", content), ("evidence_inputs", evidence), ("render_inputs", render)):
        for pattern in record.get(field, []):
            target.update(_paths(root, pattern))
    # Metadata asserts witness hashes; identity never hydrates or reads external
    # witness blobs. Exhaustive source-byte validation remains an owning gate.
    generated_evidence = evidence.intersection(virtual)
    evidence = _evidence_ancestry(root, {p for p in evidence
                                      if p not in virtual and _metadata_path(p, root)},
                                  validated_toml=assembly.validated_evidence_toml)
    evidence.update(generated_evidence)
    declaration = _raw_manifest(record)
    web_declaration = leaf_dir / "web-edition.toml"
    projections = ({web_declaration: _web_declaration_identity(web_declaration)}
                   if web_declaration.is_file() else {})
    result = {"content": _digest(root, content, declaration, projections=projections, virtual=virtual),
              "evidence": _digest(root, evidence, projections=projections, virtual=virtual),
              "render": _digest(root, render, projections=projections, virtual=virtual),
              "outputs": {}, "limitations": [
                  "Source identity does not establish semantic or rendered review acceptance.",
                  "Evidence identity covers audit/binding metadata and controlling source-record ancestry, not external witness payload verification.",
              ] + unresolved}
    for item in record["outputs"]:
        if output is not None and item["role"] != output and item["id"] != output:
            continue
        result["outputs"][item["role"]] = _digest(root, set(), {
            "output": {k: v for k, v in item.items() if k in OUTPUT_FIELDS},
            "content": result["content"]["sha256"], "evidence": result["evidence"]["sha256"],
            "render": result["render"]["sha256"],
        })
        result["outputs"][item["role"]]["inputs"] = sorted(set(
            result["content"]["inputs"] + result["evidence"]["inputs"] + result["render"]["inputs"]))
    if output is not None and not result["outputs"]:
        raise SchemaError(f"unknown output {output}")
    return result


def _nonempty(path: Path) -> bool:
    if path.suffix not in TEXT_SUFFIXES:
        return path.stat().st_size > 0
    text = path.read_text(encoding="utf-8")
    if path.suffix in {".tex", ".sty", ".cls"}:
        text = re.sub(r"(?<!\\)%[^\n]*", "", text)
    else:
        text = re.sub(r"(?m)^\s*#.*$", "", text)
    return bool(text.strip())


READER_HYGIENE_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("reader-facing gloss label \"(gloss: …)\"; translate in the sentence",
     re.compile(r"\(\s*gloss\s*:", re.I)),
    ("internal AI/pipeline leakage in reader-facing TeX",
     re.compile(
         r"\bPrepared with AI assistance\b"
         r"|\bwithout baked inscriptions\b"
         r"|\btext-free monochrome PNG\b"
         r"|\bPNG bases?\b"
         r"|\bnormalized to 8-bit grayscale\b"
         r"|\b(?:schema|build) checks?\b"
         r"|\bweb conversion review\b"
         r"|\bweb-edition(?:,\s*and)?\s+print checks?\b"
         r"|\bCataloged (?:bibliographic reference|metadata records?)\b"
         r"|\braw (?:whitespace |source )?tokens\b"
         r"|\b(?:Unchecked leads|Unverified loci|unextracted GIRM)\b",
         re.I,
     )),
)


def reader_surface_hygiene(root: Path, record: dict) -> list[str]:
    """Refuse unmistakable pipeline/audit leaks and `(gloss: ...)` labels in any genre.

    Applied across every publication kind during content checks (`editorial.md`,
    "Use the reader's words" & "Write to the reader with gravity and wonder").
    Only patterns verified to have zero false positives across all providers
    belong here; prose judgment remains with independent blind review.
    """
    if record.get("source_format") not in {"latex", "structured"}:
        return []
    root = Path(root).resolve()
    closure, _ = _literal_closure(root, record)
    common = (root / "src" / "common").resolve()
    leaf_dir = (root / record["source_dir"]).resolve()
    errors: list[str] = []
    for path in sorted(closure):
        resolved = path.resolve()
        if resolved.suffix != ".tex" or resolved.is_relative_to(common):
            continue
        # Every Mass guide stands under a directory named `propers`; only the
        # leaf's own audit directories are left out.
        inside = resolved.relative_to(leaf_dir) if resolved.is_relative_to(leaf_dir) else resolved
        if resolved.name in {"format.tex", "generation-metadata.tex"} or set(inside.parts) & AUDIT_DIRS:
            continue
        if not resolved.is_file():
            continue
        text = resolved.read_text(encoding="utf-8", errors="ignore")
        rel = resolved.relative_to(root).as_posix()
        for line_number, line in enumerate(text.splitlines(), 1):
            clean = re.sub(r"(?<!\\)((?:\\\\)*)%[^\n]*", r"\1", line)
            for label, pattern in READER_HYGIENE_PATTERNS:
                hit = pattern.search(clean)
                if hit:
                    errors.append(f"{label} ({hit.group(0)!r}) at {rel}:{line_number}")
                    break
    return list(dict.fromkeys(errors))


def _content_checks(root: Path, record: dict) -> list[str]:
    errors = []
    roles = {}
    owner = _owner(root, record["provider"], record["leaf"])
    for item in record["structure"]:
        paths = _structure_paths(root, record, item)
        roles.setdefault(item["role"], set()).update(paths)
        if any(not _nonempty(p) for p in paths):
            errors.append(f"empty content for role {item['role']}")
        if item["role"] in ROLE_PATHS:
            allowed = set()
            for base in dict.fromkeys((root / record["source_dir"], owner)):
                for pattern in ROLE_PATHS[item["role"]]:
                    allowed.update(_paths(root, (base.relative_to(root) / pattern).as_posix(), must_exist=False))
            if not set(paths) <= allowed:
                errors.append(f"role {item['role']} does not reference its actual bounded canonical record")
    required = list(record["profile_definition"]["required_roles"])
    if record.get("contracts", {}).get("component_schema") == 2:
        required += ["proper-components", "interpretations"]
        if record.get("contracts", {}).get("chronology_presentation"):
            required += ["chronology-record", "chronology-projection"]
    counts = {role: sum(item["role"] == role for item in record["structure"]) for role in required}
    for role in required:
        if role not in roles:
            errors.append(f"missing required role: {role}")
        elif counts[role] != 1:
            errors.append(f"required role must have one canonical declaration: {role}")
    if record["kind"] == "novena" and len(roles.get("daily-prayers", set())) != 9:
        errors.append("novena requires exactly nine distinct nonempty canonical day sources")
    if record["kind"] in {"sacraments", "sacraments-summary"}:
        expected = {"baptism", "confirmation", "eucharist", "penance", "anointing", "orders", "matrimony"}
        actual = {p.stem for p in roles.get("sacrament-summaries", set())}
        if actual != expected:
            errors.append("sacramental summaries must name exactly the seven canonical sacraments")
    if record["kind"] == "curriculum-packet":
        paths = roles.get("module-selection", set())
        if paths:
            text = "\n".join(p.read_text(encoding="utf-8") for p in paths)
            match = re.search(r"\\newcommand\{\\ModuleWorksheetVariants\}\{([^{}]+)\}", text)
            if not match or {v.strip() for v in match.group(1).split(",")} != {"A", "B", "C", "D"}:
                errors.append("trunk packet must select all four canonical worksheet variants A,B,C,D")
    kind = record["kind"]
    if kind.startswith("curriculum-"):
        module_name = "curriculum"
    elif kind.startswith(("proper-", "mass-", "server-")) or kind in {"assembly-reference", "calendar-reference", "pictorial-dictionary"}:
        module_name = "liturgy"
    elif kind.startswith("marian-") or kind in {"sacraments", "sacraments-summary", "virtues", "angelology", "heresies"}:
        module_name = "reference"
    else:
        module_name = "prose"
    try:
        checker = importlib.import_module(f"document_schema_checks.{module_name}")
        errors.extend(checker.check(root, record))
    except ModuleNotFoundError as exc:
        errors.append(f"owning source-structure validator is unavailable: {module_name}: {exc}")
    errors.extend(reader_surface_hygiene(root, record))
    return errors


def gates(root: Path, record: dict, phase: str) -> list[dict]:
    provider, leaf = record["provider"], record["leaf"]
    if phase == "render":
        selected = [(f"generation-{output['role']}", ["tools/check-generation-metadata", "--provider", provider,
                     "--pdf", output["id"].split("/", 1)[1], f"pdf/{output['id']}.pdf"])
                    for output in record["outputs"]]
    else:
        selected = [("generation", ["tools/check-generation-metadata", "--provider", provider, "--document", leaf])]
    if phase != "source":
        for gate in record["profile_definition"].get("gates", []):
            commands = {
                "proper-components": ["tools/check-proper-components", "--root", str(root), "--provider", provider, "--document", leaf, "--phase", "artifacts" if phase == "render" else "content"],
                "proper-content": ["tools/check-content-preflight", "--provider", provider, "--document", leaf],
                "curriculum": ["tools/check-curriculum-structure", "--curriculum-root", f"src/{provider}/curriculums/ecclesiastical-latin", "--sources-only"],
                "dictionary-artwork": ["tools/check-roman-sanctuary-artwork", "--root", f"src/{provider}/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary"],
            }
            if gate == "curriculum" and phase == "render":
                stem = f"build/{provider}/{leaf}"
                commands[gate] = ["tools/check-curriculum-structure", "--curriculum-root",
                                  f"src/{provider}/curriculums/ecclesiastical-latin", "--document", leaf,
                                  "--toc", stem + ".toc", "--out", stem + ".out", "--pdf", f"pdf/{provider}/{leaf}.pdf"]
            selected.append((gate, commands[gate]))
    return [{"id": key, "phase": phase, "command": command, "status": "not-run"} for key, command in selected]


def validate(root: Path, record: dict, *, phase: str = "source", run_gates: bool = False,
             require_manifest: bool = True, assembly=None) -> dict:
    root = Path(root).resolve()
    report = {"id": record.get("id"), "phase": phase, "ok": False, "errors": [], "warnings": [], "external_gates": []}
    if phase not in {"source", "content", "render"}:
        raise SchemaError("phase must be source, content or render")
    try:
        if assembly is not None and assembly.root != root:
            raise SchemaError("document assembly belongs to another repository")
        if record.get("discovery_error"):
            raise SchemaError(record["discovery_error"])
        path = root / record["manifest_path"] if record.get("manifest_path") else None
        raw = record["manifest_declared"] if path is not None and "manifest_declared" in record \
            else _raw_manifest(record)
        checked = _normalise(root, raw, path, assembly=assembly)
        if require_manifest and checked["manifest_origin"] != "declared":
            report["errors"].append("missing publication.toml; adapter discovery is not a manifest")
        _literal_closure(root, checked, assembly=assembly)
        if phase in {"content", "render"}:
            report["errors"].extend(_content_checks(root, checked))
        report["external_gates"] = gates(root, checked, phase)
        if run_gates:
            for gate in report["external_gates"]:
                command = [str(root / gate["command"][0]), *gate["command"][1:]]
                try:
                    completed = subprocess.run(command, cwd=root, text=True, capture_output=True, check=False)
                    gate.update(status="pass" if completed.returncode == 0 else "fail", exit_code=completed.returncode,
                                output=(completed.stdout + completed.stderr)[-8000:])
                except OSError as exc:
                    gate.update(status="unavailable", output=str(exc))
                if gate["status"] != "pass":
                    report["errors"].append(f"owning gate did not pass: {gate['id']}")
        report["warnings"] += ["Declared semantic roles and machine source checks do not establish source fidelity or specialist/visual acceptance."]
        if any(g["status"] == "not-run" for g in report["external_gates"]):
            report["warnings"].append("Existing owning gates were not run; their acceptance is not implied.")
        report["requirements"] = checked["profile_definition"]["requirements"]
    except (ValueError, OSError, UnicodeError) as exc:
        report["errors"].append(str(exc))
    report["ok"] = not report["errors"]
    return report
