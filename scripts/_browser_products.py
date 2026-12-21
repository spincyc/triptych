"""Offline, content-addressed browser products; never source or approval evidence.

The descriptor records a mechanical two-build proof. Ordinary builds may only
reproduce its committed bytes. Readers hold a private verified snapshot for the
whole operation, so changing a cache pathname cannot change bytes being served.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
import hashlib
import hmac
import errno
import fcntl
from functools import wraps
import json
import os
from pathlib import Path, PurePosixPath
import re
import secrets
import shutil
import stat
import subprocess
import sys
import tempfile
from typing import Any, Iterator

import _safe_files as safe_files
from _browser_product_inputs import CODE_TREES, ClosureError, excluded_root, family_code

MANIFEST_RELATIVE = "release/browser-products.json"
SCHEMA = "triptych-browser-products/v1"
INPUT_SCHEMA = "triptych-browser-product-inputs/v1"
AGGREGATE_SCHEMA = "triptych-browser-product-aggregate-inputs/v1"
POLICY_SCHEMA = "triptych-browser-publication-policy/v1"
PROOF = "two-independent-cold-builds-byte-parity"
CANDIDATE_INDEX = ".browser-products-candidates-v1.json"
CANDIDATE_SCHEMA = "triptych-browser-product-candidates/v1"
# browser-data is copied into the published data/ tree; site-build products are
# read while the site is assembled and never published as files of their own.
DELIVERIES = frozenset({"browser-data", "site-build"})
EXCLUDED = frozenset({MANIFEST_RELATIVE})
POLICY_FIELDS = {"schema_version", "release_id", "provider", "providers", "authorizations"}
AUTH_FIELDS = {"basis", "authority_role", "authority_scope", "rights_record", "rights_record_sha256", "site_sources", "approved_on", "duration", "effective_at", "expires_at", "timezone", "conditions"}
_HELD: ContextVar[dict] = ContextVar("browser_products_held", default={})
_LOCKS: ContextVar[dict] = ContextVar("browser_product_locks", default={})
_BUILD_STATS: ContextVar[dict] = ContextVar("browser_product_build_stats", default={})


class ProductError(ValueError):
    """Missing, stale, corrupt, or unsafe mechanical browser products."""


@dataclass(frozen=True)
class VerifiedProducts:
    data_root: Path
    files: dict[str, Path]
    source_paths: set[str]
    products_identity: str
    projected_source_paths: set[str]
    delivery_by_path: dict[str, str]


def _json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def _sha(body: bytes) -> str:
    return hashlib.sha256(body).hexdigest()


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ProductError(f"duplicate JSON field: {key}")
        result[key] = value
    return result


def _decode(body: bytes) -> Any:
    try:
        return json.loads(body, object_pairs_hook=_unique, parse_constant=lambda value: (_ for _ in ()).throw(ProductError(f"invalid JSON constant: {value}")))
    except (UnicodeError, ValueError) as error:
        raise ProductError(f"invalid browser product JSON: {error}") from error


def _relative(value: str) -> str:
    if (not isinstance(value, str) or not value or "\\" in value or "\0" in value or PurePosixPath(value).is_absolute()
            or any(part in {"", ".", ".."} for part in value.split("/"))):
        raise ProductError(f"unsafe browser product path: {value!r}")
    return value


def _keys(value, expected, label):
    if not isinstance(value, dict) or set(value) != set(expected):
        raise ProductError(f"unsupported {label} fields; expected {sorted(expected)}")


def _digest(value):
    if not isinstance(value, str) or re.fullmatch(r"[0-9a-f]{64}", value) is None:
        raise ProductError("expected a lowercase SHA-256 identity")


def _read(root: Path, name: str) -> bytes:
    try:
        return safe_files.read_file(Path("/"), (_absolute(root) / _relative(name)).as_posix().lstrip("/"))
    except (safe_files.SafeFileError, OSError) as error:
        raise ProductError(str(error)) from error


def _absolute(path: Path) -> Path:
    """Lexical absolute path: resolving first would hide an unsafe symlink."""
    return Path(os.path.abspath(path))


def _safe_directory(path: Path, *, create=False):
    path = _absolute(path)
    descriptor = os.open("/", os.O_RDONLY | os.O_DIRECTORY)
    try:
        for part in path.parts[1:]:
            if create:
                try:
                    os.mkdir(part, dir_fd=descriptor)
                except FileExistsError:
                    pass
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=descriptor)
            os.close(descriptor)
            descriptor = child
    except OSError as error:
        raise ProductError(f"missing or unsafe browser product directory: {path}: {error.strerror}") from error
    finally:
        os.close(descriptor)
    return path


def _excluded_namespace(name):
    return (name == "src/web/data" or name.startswith("src/web/data/")
            # Historical originals are optional delivery payloads. Their full
            # delivery, attested record and report metadata remain canonical;
            # snapshot-store independently rejects undeclared original files.
            or name == "release/papal-documents/inputs" or name.startswith("release/papal-documents/inputs/"))


def _regular_bytecode(name):
    # Call only after lstat has proved a regular file. Cache directories and
    # other members remain governed inputs; a .pyc name never excuses a link
    # or special filesystem object.
    return (name.startswith(("scripts/", "tools/")) and "/__pycache__/" in name
            and PurePosixPath(name).suffix in {".pyc", ".pyo"})


def _io_workers() -> int:
    counter = getattr(os, "process_cpu_count", None) or os.cpu_count
    count = (counter() if callable(counter) else None) or 4
    return max(1, min(8, count))


def _input_workers() -> int:
    # The canonical trees contain many small files. On a warm filesystem
    # competing Python threads spend more time synchronizing than reading.
    value = os.environ.get("TRIPTYCH_BROWSER_INPUT_WORKERS", "1")
    if not re.fullmatch("[1-8]", value):
        raise ProductError("TRIPTYCH_BROWSER_INPUT_WORKERS must be an integer from 1 to 8")
    return min(int(value), _io_workers())


def _paths(root: Path, trees, files, excludes=()) -> set[str]:
    """Physical membership includes ignored/new canonical inputs, without Git HEAD."""
    workers = _input_workers()

    def walk(directory: int, prefix: str, out: set[str], allow_parallel: bool) -> None:
        before = os.fstat(directory)
        subdirs = []
        with os.scandir(directory) as listing:
            for entry in listing:
                # scandir supplies a single directory entry; its only possible
                # forbidden character under the product path grammar is backslash.
                if "\\" in entry.name:
                    raise ProductError(f"unsafe browser product path: {prefix + entry.name!r}")
                name = prefix + entry.name
                if _excluded_namespace(name) or (excludes and any(name == path or name.startswith(path + "/") for path in excludes)):
                    continue
                original = entry.stat(follow_symlinks=False)
                if stat.S_ISDIR(original.st_mode):
                    subdirs.append((entry.name, original, name))
                elif stat.S_ISREG(original.st_mode):
                    if name not in EXCLUDED and not _regular_bytecode(name):
                        out.add(name)
                else:
                    raise ProductError(f"canonical input must be a regular file or directory: {name}")

        def walk_child(entry_name: str, original, name: str, target: set[str], child_parallel: bool) -> None:
            child = os.open(entry_name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=directory)
            try:
                if not safe_files._same_inode(original, os.fstat(child)):
                    raise ProductError(f"canonical directory changed: {name}")
                walk(child, name + "/", target, child_parallel)
                safe_files._require_entry(directory, entry_name, child)
            finally:
                os.close(child)

        if allow_parallel and workers > 1 and len(subdirs) >= 16:
            def run_sub(item):
                local: set[str] = set()
                walk_child(item[0], item[1], item[2], local, False)
                return local

            with ThreadPoolExecutor(max_workers=min(workers, len(subdirs))) as pool:
                for local in pool.map(run_sub, subdirs):
                    out.update(local)
        else:
            for entry_name, original, name in subdirs:
                walk_child(entry_name, original, name, out, allow_parallel)

        if safe_files._file_stamp(before) != safe_files._file_stamp(os.fstat(directory)):
            raise ProductError(f"canonical membership changed: {prefix}")

    result: set[str] = set()
    try:
        for tree in trees:
            try:
                with safe_files._open_directory(root, tree) as directory:
                    walk(directory, tree + "/", result, True)
            except FileNotFoundError:
                continue
        for name in files:
            if _excluded_namespace(name) or any(name == path or name.startswith(path + "/") for path in excludes):
                continue
            try:
                with safe_files._open_parent(root, name) as (parent, leaf):
                    mode = os.stat(leaf, dir_fd=parent, follow_symlinks=False).st_mode
                    if not stat.S_ISREG(mode):
                        raise ProductError(f"canonical input must be regular: {name}")
                    if name not in EXCLUDED and not _regular_bytecode(name):
                        result.add(name)
            except FileNotFoundError:
                continue
    except (OSError, safe_files.SafeFileError) as error:
        raise ProductError(f"unsafe canonical inputs: {error}") from error
    for entry in os.scandir(root):
        if entry.name.startswith("requirements") and entry.name.endswith(".txt") or entry.name.endswith((".lock", "-lock.json")):
            if not stat.S_ISREG(entry.stat(follow_symlinks=False).st_mode):
                raise ProductError(f"dependency lock must be regular: {entry.name}")
            result.add(_relative(entry.name))
    return result


def _policy(body: bytes) -> dict:
    policy = _decode(body)
    _keys(policy, POLICY_FIELDS, "publication policy")
    if (type(policy["schema_version"]) is not int or policy["schema_version"] != 2
            or not isinstance(policy["release_id"], str) or not isinstance(policy["provider"], str)
            or not isinstance(policy["providers"], list) or not all(isinstance(p, str) for p in policy["providers"])
            or not isinstance(policy["authorizations"], dict)):
        raise ProductError("unsupported publication policy types/version")
    authors = {}
    for name, auth in policy["authorizations"].items():
        _keys(auth, AUTH_FIELDS, "publication authorization")
        for key in AUTH_FIELDS - {"authority_scope", "conditions", "site_sources", "expires_at"}:
            if not isinstance(auth[key], str):
                raise ProductError(f"invalid publication authorization field: {key}")
        if auth["expires_at"] is not None and not isinstance(auth["expires_at"], str):
            raise ProductError("invalid publication authorization expiry")
        for key in ("authority_scope", "conditions"):
            if not isinstance(auth[key], list) or not all(isinstance(item, str) for item in auth[key]):
                raise ProductError(f"invalid publication authorization list: {key}")
        if not isinstance(auth["site_sources"], dict):
            raise ProductError("invalid derived site sources")
        _relative(auth["rights_record"])
        authors[name] = {key: value for key, value in auth.items() if key not in {"site_sources", "rights_record_sha256"}}
    return {"schema": POLICY_SCHEMA, **{key: value for key, value in policy.items() if key != "authorizations"}, "authorizations": authors}


def _rights(body: bytes) -> bytes:
    """Omit only generated SHA table rows; preserve headings and policy prose."""
    text = body.decode("utf-8")
    header = "## Exact approved reader-facing site sources"
    if header not in text:
        return body
    pattern = re.compile(r"(^" + re.escape(header) + r"\s*$)([\s\S]*?)(?=^## |\Z)", re.MULTILINE)
    matches = list(pattern.finditer(text))
    if len(matches) != 1:
        raise ProductError("rights record must have exactly one generated site-source section")
    def omit(match):
        lines = []
        for line in match[2].splitlines(keepends=True):
            if re.fullmatch(r"\| `[^`]+` \| `[0-9a-f]{64}` \|\s*", line):
                continue
            lines.append(line)
        return match[1] + "".join(lines)
    return pattern.sub(omit, text).encode("utf-8")


def _component(name: str) -> str:
    if name.startswith(("scripts/", "tools/")) or name == "Makefile":
        return "generator"
    if "requirements" in name or name.endswith((".lock", "-lock.json")):
        return "lock"
    if name.startswith(("release/", "guidance/")) or name in {"LICENSE", "THIRD_PARTY.md", "AGENTS.md"} or any(token in name.lower() for token in ("rights", "artifact.toml", "web-edition.toml")):
        return "rights"
    return "content"


def _input_spec(recipe, code=()):
    """A family reads its declared data, its code closure and the harness.

    `code` is the family's computed closure (`_browser_product_inputs`). No
    tree or file outside these, other than root dependency locks, can stale it.
    """
    trees = tuple(dict.fromkeys(recipe["input_trees"]))
    files = tuple(dict.fromkeys((*recipe["input_files"], *sorted(code))))
    return trees, files, tuple(recipe["exclude_paths"])


def _aggregate(families: dict) -> dict:
    """The descriptor-wide commitment is a function of the family commitments.

    A change outside every family's key therefore stales nothing.
    """
    value = {"schema": AGGREGATE_SCHEMA,
             "families": {key: families[key]["sha256"] for key in sorted(families)}}
    value["sha256"] = _sha(_json(value))
    return value


def _visit_files(root: Path, names, visit_file) -> None:
    """Visit validated relative paths while holding every ancestor open once."""
    tree = {}
    for name in sorted(names):
        node = tree
        *directories, leaf = name.split("/")
        for directory in directories:
            node = node.setdefault(directory, {})
            if node is None:
                raise ProductError(f"input path descends through another declared file: {name}")
        node[leaf] = None

    workers = _input_workers() if getattr(visit_file, "_parallel", False) else 1

    def visit_dir(descriptor, leaf, descendants, name, allow_parallel):
        original = os.stat(leaf, dir_fd=descriptor, follow_symlinks=False)
        child = os.open(leaf, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=descriptor)
        try:
            if not safe_files._same_inode(original, os.fstat(child)):
                raise ProductError(f"canonical directory changed: {name}")
            visit(child, descendants, name + "/", allow_parallel)
            safe_files._require_entry(descriptor, leaf, child)
        finally:
            os.close(child)

    def _subtree_size(node) -> int:
        total = 0
        for child in node.values():
            total += 1 if child is None else _subtree_size(child)
        return total

    def visit(descriptor, children, prefix, allow_parallel):
        subdirs = []
        for leaf, descendants in children.items():
            name = prefix + leaf
            if descendants is not None:
                subdirs.append((leaf, descendants, name))
            else:
                visit_file(descriptor, leaf, name)
        if allow_parallel and workers > 1 and len(subdirs) >= 16:
            ordered = sorted(subdirs, key=lambda item: _subtree_size(item[1]), reverse=True)
            with ThreadPoolExecutor(max_workers=min(workers, len(ordered))) as pool:
                futures = [pool.submit(visit_dir, descriptor, leaf, descendants, name, False)
                           for leaf, descendants, name in ordered]
                for future in futures:
                    future.result()
        else:
            for leaf, descendants, name in subdirs:
                visit_dir(descriptor, leaf, descendants, name, allow_parallel)

    try:
        with safe_files._open_directory(Path("/"), root.as_posix().lstrip("/")) as descriptor:
            visit(descriptor, tree, "", workers > 1)
    except (OSError, safe_files.SafeFileError) as error:
        raise ProductError(f"cannot read product input: {error}") from error


def _input_hashes(root: Path, names: set[str]) -> dict:
    values = {}
    def hash_file(descriptor, leaf, name):
        if name == "release/public-alpha.json":
            body = _json(_policy(safe_files._read_file_at(descriptor, leaf, name)))
            digest, size = _sha(body), len(body)
        elif name.startswith("release/rights/"):
            try:
                body = _rights(safe_files._read_file_at(descriptor, leaf, name))
            except UnicodeError as error:
                raise ProductError(f"rights record is not UTF-8: {name}") from error
            digest, size = _sha(body), len(body)
        else:
            digest, size = safe_files._file_hash_at(descriptor, leaf, name)
        values[name] = {"path": name, "sha256": digest, "bytes": size}
    hash_file._parallel = len(names) >= 256
    _visit_files(root, names, hash_file)
    return values


def _array_hash(rows: list[bytes]) -> str:
    """Hash a canonical JSON array without materializing the entire encoding."""
    digest = hashlib.sha256(b"[")
    for start in range(0, len(rows), 4096):
        if start:
            digest.update(b",")
        digest.update(b",".join(rows[start:start + 4096]))
    digest.update(b"]")
    return digest.hexdigest()


def _paths_hash(paths: list[str]) -> str:
    """Identical to SHA-256 over _json(paths), without a corpus-sized string."""
    digest = hashlib.sha256(b"[")
    for start in range(0, len(paths), 4096):
        if start:
            digest.update(b",")
        digest.update(_json(paths[start:start + 4096])[1:-1])
    digest.update(b"]")
    return digest.hexdigest()


def _identity_batch(root: Path, recipes=None, *, capture_files=None) -> dict:
    """One fresh content-hash pass for overlapping family closures per phase."""
    root = _safe_directory(root)
    recipes = _recipes() if recipes is None else recipes
    def discover():
        # The code closure is recomputed with membership, so an import added
        # while hashing is caught by the second discovery like any new file.
        try:
            code = family_code(root, recipes)
        except (ClosureError, OSError) as error:
            raise ProductError(f"cannot compute browser product code closure: {error}") from error
        specs = {recipe["id"]: _input_spec(recipe, code[recipe["id"]]) for recipe in recipes}
        trees = sorted({tree for spec in specs.values() for tree in spec[0]})
        trees = tuple(tree for tree in trees if not any(tree.startswith(parent + "/") for parent in trees if parent != tree))
        files = tuple(sorted({name for spec in specs.values() for name in spec[1]}))
        found = _paths(root, trees, files)
        selected, excluded = {}, {}
        locks = {name for name in found if "/" not in name and
                 (name.startswith("requirements") or name.endswith((".lock", "-lock.json")))}
        trees_by_scope, excluded_by_pattern = {}, {}
        for key, (scopes, exact, excludes) in specs.items():
            if scopes not in trees_by_scope:
                prefixes = tuple(scope + "/" for scope in scopes)
                trees_by_scope[scopes] = locks | {name for name in found if name.startswith(prefixes)}
            scoped = trees_by_scope[scopes] | found.intersection(exact)
            # A present excluded path is keyed by its name and kind only: what
            # a listing of its parent or a probe of the path itself can see.
            if excludes not in excluded_by_pattern:
                excluded_by_pattern[excludes] = {
                    name: path for name in found if (path := excluded_root(name, excludes)) is not None
                } if excludes else {}
            omitted = excluded_by_pattern[excludes]
            marked = {}
            for name in scoped.intersection(omitted):
                path = omitted[name]
                marked[path] = "directory" if path != name else marked.get(path, "file")
            selected[key] = scoped.difference(omitted)
            excluded[key] = marked
        return selected, excluded
    memberships, markers = discover()
    delivery_keys = [key for key, members in memberships.items()
                     if safe_files._artifact_store.INDEX_PATH in members]
    names = set().union(*memberships.values())
    try:
        external = (safe_files._external_identities(
            root, set().union(*(memberships[key] for key in delivery_keys)))
            if delivery_keys else {})
    except (safe_files.SafeFileError, OSError, ValueError) as error:
        raise ProductError(f"invalid external source identities: {error}") from error
    names.update(external)
    for key in delivery_keys:
        memberships[key].update(name for name, value in external.items() if value["manifest"] in memberships[key] or name in memberships[key])
    values = _input_hashes(root, names - external.keys())
    values.update({name: {"path": name, "external": value} for name, value in external.items()})
    after, after_markers = discover()
    for key in after:
        if safe_files._artifact_store.INDEX_PATH in after[key]:
            after[key].update(name for name, value in external.items() if value["manifest"] in after[key] or name in after[key])
    if memberships != after or markers != after_markers:
        raise ProductError("canonical input membership changed while hashing")
    del after, after_markers
    # Supply optional build-only recovery with already hashed canonical bytes.
    # External witnesses and normalized release-policy rows have different
    # identity semantics and cannot stand for a raw input fingerprint.
    for family, records in (capture_files or {}).items():
        records.update((name, values[name]) for name in memberships.get(family, ())
                       if name not in external and name != "release/public-alpha.json"
                       and not name.startswith("release/rights/"))
    # Sort the union once and encode each canonical record once per fresh
    # phase. Exclusions vary by family, even for the same path. A file can
    # be a marker in one family and a hashed input in another.
    ordered = sorted(names.union(*markers.values()))
    categories = {name: _component(name) for name in ordered}
    for name in values:
        values[name] = _json(values[name])
    result = {}
    for key, members in memberships.items():
        components = {category: [] for category in ("content", "rights", "generator", "lock")}
        marked = markers[key]
        keyed = [name for name in ordered if name in members or name in marked]
        for name in keyed:
            row = _json({"path": name, "excluded": marked[name]}) if name in marked else values[name]
            components[categories[name]].append(row)
        identity = {"schema": INPUT_SCHEMA, **{category: _array_hash(items) for category, items in components.items()},
                    "membership": _paths_hash(keyed), "count": len(keyed),
                    "source_paths": [name for name in keyed if name in members] if marked else keyed}
        identity["sha256"] = _sha(_json({name: value for name, value in identity.items() if name != "source_paths"}))
        result[key] = identity
    del values, categories, memberships, markers, external
    # `source_paths` of the aggregate is the union of family keys: what a held
    # publication context binds as browser-product canonical inputs.
    result[None] = {**_aggregate(result), "source_paths": [name for name in ordered if name in names]}
    return result


def input_identity(root: Path, product=None) -> dict:
    """Hash current canonical content/rights/code/locks and exact membership.

    Source membership is independently discovered. No output, descriptor,
    cache path, Git ref or timestamp supplies source identity.
    """
    key = product["id"] if isinstance(product, dict) else product
    if key is None:
        return _identity_batch(root)[None]
    selected = [recipe for recipe in _recipes() if recipe["id"] == key]
    if not selected:
        raise ProductError(f"unknown browser product family: {key}")
    return _identity_batch(root, selected)[key]


def _commitment(identity):
    # Path membership is cryptographically committed once by its sorted-set
    # hash. Repeating tens of thousands of path strings in each family makes a
    # mechanical descriptor approach the size of the disposable products.
    return {name: value for name, value in identity.items() if name != "source_paths"}


def _validate_aggregate(value):
    _keys(value, {"schema", "families", "sha256"}, "aggregate input identity")
    if value["schema"] != AGGREGATE_SCHEMA or not isinstance(value["families"], dict):
        raise ProductError("unsupported browser product aggregate input identity")
    for family in value["families"].values():
        _digest(family)
    if value["sha256"] != _sha(_json({key: item for key, item in value.items() if key != "sha256"})):
        raise ProductError("invalid browser product aggregate input digest")


def _validate_inputs(value):
    _keys(value, {"schema", "sha256", "content", "rights", "generator", "lock", "membership", "count"}, "input identity")
    if value["schema"] != INPUT_SCHEMA or type(value["count"]) is not int or value["count"] < 0:
        raise ProductError("unsupported browser product input identity")
    for key in ("sha256", "content", "rights", "generator", "lock", "membership"):
        _digest(value[key])
    if value["sha256"] != _sha(_json({key: item for key, item in value.items() if key != "sha256"})):
        raise ProductError("invalid browser product input digest")


def _validate_recipes(recipes):
    if not isinstance(recipes, list) or not recipes:
        raise ProductError("browser recipes must be a nonempty list")
    ids = set()
    prefixes = []
    for recipe in recipes:
        _keys(recipe, {"id", "version", "output_prefixes", "argv", "input_trees", "input_files", "exclude_paths", "delivery"}, "browser recipe")
        if not isinstance(recipe["id"], str) or recipe["id"] in ids or not isinstance(recipe["version"], (str, int)):
            raise ProductError("invalid browser recipe identity/version")
        if not isinstance(recipe["delivery"], str) or recipe["delivery"] not in DELIVERIES:
            raise ProductError("unsupported browser recipe delivery")
        ids.add(recipe["id"])
        for field in ("output_prefixes", "input_trees", "input_files", "exclude_paths"):
            if not isinstance(recipe[field], list):
                raise ProductError(f"invalid recipe paths: {field}")
            for name in recipe[field]:
                _relative(name)
        _validate_exclusions(recipe)
        if not recipe["output_prefixes"]:
            raise ProductError("browser recipe has no output ownership")
        for prefix in recipe["output_prefixes"]:
            if any(prefix == prior or prefix.startswith(prior + "/") or prior.startswith(prefix + "/") for prior in prefixes):
                raise ProductError("browser recipe output prefixes overlap")
            prefixes.append(prefix)
        if not isinstance(recipe["argv"], list):
            raise ProductError("recipe argv must be a list")
    return recipes


def _validate_exclusions(recipe):
    """An exclusion narrows one declared data tree; it never reaches code.

    Segments are literal or `**`. Exclusions are distinct and do not nest, so
    each excluded path has one owner (`excluded_root`).
    """
    excludes = recipe["exclude_paths"]
    for name in excludes:
        parts = name.split("/")
        if (parts[-1] == "**" or any(part != "**" and any(mark in part for mark in "*?[]") for part in parts)
                or any(name.startswith(tree + "/") for tree in CODE_TREES)
                or not any(name.startswith(tree + "/") for tree in recipe["input_trees"])):
            raise ProductError(f"browser recipe exclusion must name a path inside a declared data tree: {name}")
        if excludes.count(name) > 1 or any(other != name and name.startswith(other + "/") for other in excludes):
            raise ProductError(f"browser recipe exclusions repeat or nest: {name}")


def _recipes():
    from _browser_product_recipes import RECIPES
    return _validate_recipes(json.loads(_json(RECIPES)))


from _gzip_packs import gunzip_bytes, gzip_bytes, is_gzip


def _is_json_output(name: str) -> bool:
    return name.endswith(".json") or name.endswith(".json.gz")


MANIFEST_BYTES_WARN = 10_000_000
MANIFEST_BYTES_FAIL = 20_000_000
PRODUCT_FILES_FAIL = 15_000


def _check_manifest_size(raw_bytes: bytes) -> None:
    size = len(raw_bytes)
    if size >= MANIFEST_BYTES_FAIL:
        raise ProductError(
            f"{MANIFEST_RELATIVE} ({size / 1_000_000:.2f} MB) "
            f"exceeds limit {MANIFEST_BYTES_FAIL / 1_000_000:.0f} MB"
        )
    if size >= MANIFEST_BYTES_WARN:
        print(
            f"WARNING: {MANIFEST_RELATIVE} ({size / 1_000_000:.2f} MB) "
            f"reached warning threshold {MANIFEST_BYTES_WARN / 1_000_000:.0f} MB",
            file=sys.stderr,
        )


def _validate_manifest(value, *, current_recipes=True, enforce_budgets=True):
    """Validate a descriptor; `current_recipes=False` only for `record` retention."""
    _keys(value, {"schema", "inputs", "recipes", "products", "proof", "editorial_approval"}, "browser product descriptor")
    if value["schema"] != SCHEMA or value["proof"] != PROOF or value["editorial_approval"] is not False:
        raise ProductError("unsupported browser product proof/schema")
    _validate_aggregate(value["inputs"])
    if not isinstance(value["recipes"], list) or not value["recipes"] or not isinstance(value["products"], list) or not value["products"]:
        raise ProductError("browser product descriptor needs recipes and products")
    _validate_recipes(value["recipes"])
    if current_recipes and value["recipes"] != _recipes():
        raise ProductError("browser product recipes changed; run `browser-products record` after reviewing the change")
    seen = set()
    ids = set()
    for product in value["products"]:
        _keys(product, {"id", "inputs", "key", "files", "count", "bytes", "path_set_sha256"}, "browser product family")
        if not isinstance(product["id"], str) or product["id"] in ids:
            raise ProductError("invalid or duplicate product family")
        ids.add(product["id"])
        _validate_inputs(product["inputs"])
        if product["key"] != family_identity(product, value["recipes"]):
            raise ProductError("invalid content-addressed browser family key")
        files = product["files"]
        if not isinstance(files, dict) or not files:
            raise ProductError("product family has no outputs")
        recipe = next((item for item in value["recipes"] if item["id"] == product["id"]), None)
        if recipe is None:
            raise ProductError("unknown browser product family")
        for name, identity in files.items():
            _relative(name)
            if not any(name == prefix or name.startswith(prefix + "/") for prefix in recipe["output_prefixes"]):
                raise ProductError(f"browser product path is outside its owning recipe: {name}")
            if not _is_json_output(name) or name in seen:
                raise ProductError(f"unexpected or overlapping browser product: {name}")
            seen.add(name)
            _keys(identity, {"sha256", "bytes"}, "browser output identity")
            _digest(identity["sha256"])
            if type(identity["bytes"]) is not int or identity["bytes"] < 0:
                raise ProductError("invalid browser output byte count")
        if (type(product["count"]) is not int or product["count"] != len(files)
                or type(product["bytes"]) is not int or product["bytes"] != sum(item["bytes"] for item in files.values())
                or product["path_set_sha256"] != _sha(_json(sorted(files)))):
            raise ProductError("browser product output inventory totals differ")
    recipe_ids = {recipe["id"] for recipe in value["recipes"]}
    if ids != recipe_ids:
        raise ProductError("browser product family membership differs from recipes")
    if value["inputs"] != _aggregate({product["id"]: product["inputs"] for product in value["products"]}):
        raise ProductError("browser product aggregate inputs differ from its family inputs")
    if enforce_budgets and len(seen) >= PRODUCT_FILES_FAIL:
        raise ProductError(
            f"browser products emitted {len(seen):,} files, exceeding limit {PRODUCT_FILES_FAIL:,}"
        )
    return value


def load_manifest(root: Path) -> dict:
    try:
        raw = _read(_safe_directory(root), MANIFEST_RELATIVE)
        _check_manifest_size(raw)
        return _validate_manifest(_decode(raw))
    except ProductError as error:
        raise ProductError(f"browser product descriptor is missing, invalid, or stale: {error}") from error


def _expected(manifest):
    return {name: value for product in manifest["products"] for name, value in product["files"].items()}


def _deliveries(manifest, selected):
    recipes = {recipe["id"]: recipe for recipe in _validate_recipes(manifest["recipes"])}
    result = {}
    for product in selected:
        recipe = recipes.get(product["id"])
        if recipe is None:
            raise ProductError("browser product has no delivery owner")
        for name in product["files"]:
            if name in result or not any(name == prefix or name.startswith(prefix + "/") for prefix in recipe["output_prefixes"]):
                raise ProductError(f"browser product has ambiguous or missing delivery ownership: {name}")
            result[name] = recipe["delivery"]
    return result


def products_identity(manifest: dict) -> str:
    return _sha(_json(manifest))


def working_data_root(root: Path) -> Path:
    cache = cache_directory(_absolute(root))
    return cache.with_name(cache.name + "-work")


# Historical spelling retained for producer adapters.
working_root = working_data_root


def family_identity(product: dict, recipes: list) -> str:
    recipe = next(item for item in recipes if item["id"] == product["id"])
    return _sha(_json({"schema": SCHEMA, "recipe": recipe, "inputs": product["inputs"], "files": product["files"]}))


def cache_directory(root: Path, cache_root=None) -> Path:
    value = cache_root if cache_root is not None else os.environ.get("TRIPTYCH_BROWSER_DATA_ROOT", "build/browser-data")
    path = Path(value)
    return _absolute(path if path.is_absolute() else root / path)


def _inventory(target: Path, *, allow_parallel: bool = True) -> dict:
    """Hash exact JSON membership using descriptor-relative, no-follow opens."""
    target = _safe_directory(target)
    workers = _io_workers() if allow_parallel else 1

    def walk(directory, prefix, out, can_parallel):
        before = os.fstat(directory)
        with os.scandir(directory) as listing:
            entries = sorted(listing, key=lambda value: value.name)
        subdirs = []
        for entry in entries:
            name = _relative(prefix + entry.name)
            original = entry.stat(follow_symlinks=False)
            if stat.S_ISDIR(original.st_mode):
                subdirs.append((entry.name, original, name))
            elif stat.S_ISREG(original.st_mode) and original.st_nlink == 1 and _is_json_output(name):
                digest, size = safe_files._file_hash_at(directory, entry.name, name)
                out[name] = {"sha256": digest, "bytes": size}
            else:
                raise ProductError(f"unexpected or unsafe product output: {name}")

        def walk_child(entry_name, original, name, dest, child_parallel):
            child = os.open(entry_name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=directory)
            try:
                if not safe_files._same_inode(original, os.fstat(child)):
                    raise ProductError(f"product directory changed: {name}")
                count_before = len(dest)
                walk(child, name + "/", dest, child_parallel)
                if len(dest) == count_before:
                    raise ProductError(f"unexpected empty browser product directory: {name}")
                safe_files._require_entry(directory, entry_name, child)
            finally:
                os.close(child)

        if can_parallel and workers > 1 and len(subdirs) >= 8:
            def run_sub(item):
                local = {}
                walk_child(item[0], item[1], item[2], local, False)
                return local

            with ThreadPoolExecutor(max_workers=min(workers, len(subdirs))) as pool:
                for local in pool.map(run_sub, subdirs):
                    out.update(local)
        else:
            for entry_name, original, name in subdirs:
                walk_child(entry_name, original, name, out, can_parallel)

        if safe_files._file_stamp(before) != safe_files._file_stamp(os.fstat(directory)):
            raise ProductError("product membership changed during verification")

    files = {}
    try:
        with safe_files._open_directory(Path("/"), target.as_posix().lstrip("/")) as descriptor:
            walk(descriptor, "", files, workers > 1)
    except (OSError, safe_files.SafeFileError) as error:
        raise ProductError(f"cannot verify product outputs: {error}") from error
    if not files:
        raise ProductError("browser products have no outputs")
    return files


def _compare(actual, expected):
    if actual == expected:
        return
    missing, extra = sorted(expected.keys() - actual.keys()), sorted(actual.keys() - expected.keys())
    changed = sorted(key for key in expected.keys() & actual.keys() if expected[key] != actual[key])
    raise ProductError(f"browser product bytes/membership differ (missing={missing[:4]}, extra={extra[:4]}, changed={changed[:4]}); remove the corrupt exact cache entry and run `browser-products build`, or review inputs and explicitly `browser-products record`")


def _current(root, manifest, *, product_ids=None, capture_files=None):
    if product_ids is None:
        current = _identity_batch(root, capture_files=capture_files)
        stale = sorted(product["id"] for product in manifest["products"] if product["inputs"] != _commitment(current[product["id"]]))
        if stale or manifest["inputs"] != _commitment(current[None]):
            raise ProductError(f"browser product inputs changed ({', '.join(stale) or 'aggregate'}); review source/rights/code changes and run `browser-products record` explicitly")
        return current
    selected = _selected(manifest, product_ids)
    wanted = {product["id"] for product in selected}
    selected_recipes = [recipe for recipe in _recipes() if recipe["id"] in wanted]
    current = _identity_batch(root, selected_recipes, capture_files=capture_files)
    stale = sorted(product["id"] for product in selected if product["inputs"] != _commitment(current[product["id"]]))
    if stale:
        raise ProductError(f"browser product inputs changed ({', '.join(stale)}); review source/rights/code changes and run `browser-products record` explicitly")
    return current


def _validate_candidate_hint(hint):
    _keys(hint, {"files_sha256", "count", "bytes"}, "browser candidate hint")
    _digest(hint["files_sha256"])
    if (type(hint["count"]) is not int or hint["count"] <= 0
            or type(hint["bytes"]) is not int or hint["bytes"] < 0):
        raise ProductError("invalid browser candidate count or byte total")


def candidate_hint(files: dict) -> dict:
    """Canonical inventory selector; it conveys no source or output authority."""
    if not isinstance(files, dict) or not files:
        raise ProductError("browser candidate inventory must contain files")
    for name, identity in files.items():
        _relative(name)
        _keys(identity, {"sha256", "bytes"}, "browser candidate file")
        _digest(identity["sha256"])
        if not _is_json_output(name) or type(identity["bytes"]) is not int or identity["bytes"] < 0:
            raise ProductError("invalid browser candidate file extent or suffix")
    return {"files_sha256": _sha(_json(files)), "count": len(files),
            "bytes": sum(identity["bytes"] for identity in files.values())}


def load_candidate_index(cache_root: Path) -> dict:
    """Read strictly typed hints only; payloads remain entirely untrusted."""
    parent = _absolute(cache_root)
    empty = {"schema": CANDIDATE_SCHEMA, "entries": {}}
    if not os.path.lexists(parent):
        return empty
    _safe_directory(parent)
    if not os.path.lexists(parent / CANDIDATE_INDEX):
        return empty
    value = _decode(_read(parent, CANDIDATE_INDEX))
    _keys(value, {"schema", "entries"}, "browser candidate index")
    if value["schema"] != CANDIDATE_SCHEMA or not isinstance(value["entries"], dict):
        raise ProductError("unsupported browser candidate index schema")
    for key, hint in value["entries"].items():
        _digest(key)
        _validate_candidate_hint(hint)
    return value


def _cache_keys(parent: Path) -> set[str]:
    parent = _safe_directory(parent)
    keys = set()
    with safe_files._open_directory(Path("/"), parent.as_posix().lstrip("/")) as cache_fd:
        before = os.fstat(cache_fd)
        with os.scandir(cache_fd) as entries:
            for entry in entries:
                original = entry.stat(follow_symlinks=False)
                if entry.name in {".browser-products-cache-v1", CANDIDATE_INDEX} and stat.S_ISREG(original.st_mode) and original.st_nlink == 1:
                    continue
                if re.fullmatch(r"[0-9a-f]{64}", entry.name) is None or not stat.S_ISDIR(original.st_mode):
                    raise ProductError(f"unexpected or unsafe browser cache entry: {entry.name}")
                keys.add(entry.name)
        if safe_files._file_stamp(before) != safe_files._file_stamp(os.fstat(cache_fd)):
            raise ProductError("browser cache membership changed during verification")
    load_candidate_index(parent)
    return keys


def _cache_entry_data(parent: Path, key: str, *, _keys_checked: bool = False) -> Path:
    _digest(key)
    parent = _absolute(parent)
    if not _keys_checked:
        _cache_keys(parent)
    target = parent / key
    _safe_directory(target)
    with safe_files._open_directory(Path("/"), target.as_posix().lstrip("/")) as descriptor:
        if set(os.listdir(descriptor)) != {"data"}:
            raise ProductError("unexpected files in sealed browser product cache entry")
    return _safe_directory(target / "data")


def _cache_data(root, product, cache_root=None, *, _keys_checked: bool = False):
    return _cache_entry_data(cache_directory(root, cache_root), product["key"], _keys_checked=_keys_checked)


def validate_candidate_entry(cache_root: Path, key: str, hint: dict) -> dict:
    """Verify a complete entry against a hint, without accepting its old key."""
    _validate_candidate_hint(hint)
    actual = _inventory(_cache_entry_data(cache_root, key))
    if candidate_hint(actual) != hint:
        raise ProductError(f"browser candidate {key} does not match its inventory hint")
    return actual


def _write_candidate_index(root: Path, cache_root: Path, value: dict) -> None:
    # The descriptor's own writer pins both ancestry chains and
    # refuses links. Temporary bytes remain in the repository's ignored scratch.
    body = (json.dumps(value, sort_keys=True, indent=1) + "\n").encode("utf-8")
    try:
        safe_files.atomic_write(Path("/"), (cache_root / CANDIDATE_INDEX).as_posix().lstrip("/"),
                             body, scratch=_scratch(root))
    except (OSError, safe_files.SafeFileError) as error:
        raise ProductError(f"cannot safely update browser candidate index: {error}") from error


def _remember_candidate(root: Path, cache_root: Path, product: dict) -> None:
    value = load_candidate_index(cache_root)
    hint = candidate_hint(product["files"])
    if value["entries"].get(product["key"]) != hint:
        value["entries"][product["key"]] = hint
        _write_candidate_index(root, cache_root, value)


def check(root: Path, *, cache_root=None, product_ids=None) -> dict:
    root = _safe_directory(root)
    before = _read(root, MANIFEST_RELATIVE)
    manifest = _validate_manifest(_decode(before))
    _current(root, manifest, product_ids=product_ids)
    parent = cache_directory(root, cache_root)
    _cache_keys(parent)
    targets = list(_selected(manifest, product_ids))
    if product_ids is None:
        targets.append({"key": products_identity(manifest), "files": _expected(manifest)})
    workers = _io_workers()
    if workers > 1 and len(targets) > 1:
        def check_one(item):
            target = _cache_entry_data(parent, item["key"], _keys_checked=True)
            _compare(_inventory(target, allow_parallel=False), item["files"])

        with ThreadPoolExecutor(max_workers=min(workers, len(targets))) as pool:
            futures = [pool.submit(check_one, item) for item in targets]
            for future in futures:
                future.result()
    else:
        for item in targets:
            target = _cache_entry_data(parent, item["key"], _keys_checked=True)
            _compare(_inventory(target), item["files"])
    _current(root, manifest, product_ids=product_ids)
    if before != _read(root, MANIFEST_RELATIVE):
        raise ProductError("browser product descriptor changed during check")
    return manifest


def _selected(manifest, product_ids=None):
    if product_ids is None:
        return manifest["products"]
    wanted = set(product_ids)
    known = {product["id"] for product in manifest["products"]}
    if not wanted or wanted - known:
        raise ProductError(f"unknown browser product families: {sorted(wanted - known)}")
    return [product for product in manifest["products"] if product["id"] in wanted]


def _held_key(root, cache_root, product_ids=None):
    return (str(_absolute(root)), str(cache_directory(_absolute(root), cache_root)), None if product_ids is None else tuple(sorted(set(product_ids))))


def held_products(root: Path, *, cache_root=None, product_ids=None) -> VerifiedProducts | None:
    # A full held context can safely satisfy a selected consumer.
    return _HELD.get().get(_held_key(root, cache_root)) or _HELD.get().get(_held_key(root, cache_root, product_ids))


def require_products(root: Path, *, cache_root=None) -> VerifiedProducts:
    products = held_products(root, cache_root=cache_root)
    if products is None:
        raise ProductError("browser product paths require a held `verified_products` context for the entire operation")
    return products


def _scratch(root):
    return _safe_directory(root / ".scratch/next-product-store", create=True)


@contextmanager
def verified_products(root: Path, *, cache_root=None, product_ids=None) -> Iterator[VerifiedProducts]:
    root = _safe_directory(root)
    existing = held_products(root, cache_root=cache_root, product_ids=product_ids)
    if existing is not None:
        yield existing
        return
    before = _read(root, MANIFEST_RELATIVE)
    manifest = _validate_manifest(_decode(before))
    selected = _selected(manifest, product_ids)
    # Only generator and policy paths survive into the held context. Release
    # the overlapping family lists before copying or invoking the consumer.
    paths = _current(root, manifest, product_ids=product_ids)[None]["source_paths"]
    generators = {name for name in paths if _component(name) in {"generator", "lock"}}
    policies = {name for name in paths if name == "release/public-alpha.json" or name.startswith("release/rights/")}
    del paths
    expected = {name: value for product in selected for name, value in product["files"].items()}
    with tempfile.TemporaryDirectory(prefix="verified-", dir=_scratch(root)) as temporary:
        snapshot = Path(temporary) / "data"
        snapshot.mkdir()
        parent = cache_directory(root, cache_root)
        _cache_keys(parent)
        def copy_and_verify(product):
            target = _cache_entry_data(parent, product["key"], _keys_checked=True)
            def copy_file(descriptor, leaf, name):
                body = safe_files._read_file_at(descriptor, leaf, name)
                identity = product["files"][name]
                if {"sha256": _sha(body), "bytes": len(body)} != identity:
                    raise ProductError(f"browser product changed before private snapshot: {name}")
                destination = snapshot / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(body)
            _visit_files(target, product["files"], copy_file)
            _compare(_inventory(target, allow_parallel=False), product["files"])
        workers = _io_workers()
        if workers > 1 and len(selected) > 1:
            with ThreadPoolExecutor(max_workers=min(workers, len(selected))) as pool:
                futures = [pool.submit(copy_and_verify, product) for product in selected]
                for future in futures:
                    future.result()
        else:
            for product in selected:
                copy_and_verify(product)
        if before != _read(root, MANIFEST_RELATIVE):
            raise ProductError("browser product descriptor changed before private snapshot")
        result = VerifiedProducts(snapshot, {name: snapshot / name for name in expected},
                                  generators | {MANIFEST_RELATIVE},
                                  products_identity(manifest),
                                  policies,
                                  _deliveries(manifest, selected))
        key = _held_key(root, cache_root, product_ids)
        token = _HELD.set({**_HELD.get(), key: result})
        try:
            yield result
            _compare(_inventory(snapshot), expected)
            _current(root, manifest, product_ids=product_ids)
            if before != _read(root, MANIFEST_RELATIVE):
                raise ProductError("browser product descriptor changed during operation")
        finally:
            _HELD.reset(token)


SELECTED_CONTEXT_SCHEMA = "triptych-selected-browser-context/v1"
SELECTED_CONTEXT_FILE = "verified-context.json"


@contextmanager
def inherited_selected_products(root: Path, *, cache_root=None, product_ids=None) -> Iterator[VerifiedProducts | None]:
    """Reuse a parent `_run_selected` verified snapshot without recopying or rescanning.

    Returns None when not running inside `_run_selected` (or for another root).
    Fails closed when a handoff nonce is present but invalid, forged, or stale.
    """
    output_env = os.environ.get("TRIPTYCH_SELECTED_BROWSER_OUTPUT")
    nonce_env = os.environ.get("TRIPTYCH_SELECTED_BROWSER_NONCE")
    if not output_env or not nonce_env:
        yield None
        return
    root = _safe_directory(root)
    scratch = _scratch(root)
    data_root = _absolute(Path(output_env))
    if data_root.name != "data" or data_root.parent.parent != scratch:
        raise ProductError("inherited selected browser snapshot escapes private scratch")
    data_root = _safe_directory(data_root)
    receipt_parent = _safe_directory(data_root.parent)
    receipt_path = receipt_parent / SELECTED_CONTEXT_FILE
    try:
        with safe_files._open_directory(Path("/"), receipt_parent.as_posix().lstrip("/")) as dir_fd:
            fd = os.open(SELECTED_CONTEXT_FILE, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=dir_fd)
            with os.fdopen(fd, "rb") as stream:
                st = os.fstat(fd)
                if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
                    raise ProductError("selected browser context receipt must be a regular single-link file")
                raw_receipt = stream.read()
    except (OSError, safe_files.SafeFileError) as error:
        raise ProductError(f"missing or unsafe selected browser context receipt: {receipt_path}") from error
    receipt = _decode(raw_receipt)
    _keys(receipt, {"schema", "nonce", "root", "cache_root", "products_identity", "manifest_sha256",
                    "product_ids", "source_paths", "projected_source_paths", "delivery_by_path"},
          "selected browser context")
    if (receipt["schema"] != SELECTED_CONTEXT_SCHEMA
            or not isinstance(receipt["nonce"], str)
            or not hmac.compare_digest(receipt["nonce"], nonce_env)):
        raise ProductError("invalid selected browser context nonce")
    if receipt["root"] != str(root) or receipt["cache_root"] != str(cache_directory(root, cache_root)):
        raise ProductError("selected browser context does not match this repository or cache")
    with _cache_lock(root, cache_root, exclusive=False):
        before = _read(root, MANIFEST_RELATIVE)
        manifest = _validate_manifest(_decode(before))
        if _sha(before) != receipt["manifest_sha256"] or products_identity(manifest) != receipt["products_identity"]:
            raise ProductError("browser product descriptor changed after parent selected snapshot")
        selected = _selected(manifest, product_ids)
        wanted_ids = {product["id"] for product in selected}
        held_ids = set(receipt["product_ids"])
        if not wanted_ids <= held_ids:
            raise ProductError(f"selected browser context lacks requested families: {sorted(wanted_ids - held_ids)}")
        expected = {name: value for product in selected for name, value in product["files"].items()}
        deliveries = _deliveries(manifest, selected)
        if any(receipt["delivery_by_path"].get(name) != delivery for name, delivery in deliveries.items()):
            raise ProductError("selected browser context delivery map disagrees with descriptor")
        result = VerifiedProducts(
            data_root,
            {name: data_root / name for name in expected},
            set(receipt["source_paths"]),
            receipt["products_identity"],
            set(receipt["projected_source_paths"]),
            deliveries,
        )
        key = _held_key(root, cache_root, product_ids)
        token = _HELD.set({**_HELD.get(), key: result})
        try:
            yield result
            if before != _read(root, MANIFEST_RELATIVE):
                raise ProductError("browser product descriptor changed during selected operation")
        finally:
            _HELD.reset(token)


def _generate(root, out, product_ids=None, *, cached_editions=None, cached_source_packs=None, record_jobs=None):
    from _browser_product_recipes import generate
    generate(root, out, product_ids=product_ids, cached_editions=cached_editions,
             cached_source_packs=cached_source_packs, record_jobs=record_jobs)


def _copy_product_files(source: Path, files: dict, destination: Path):
    """Copy declared bytes once from held no-follow source directories."""
    directories = set()

    def copy_file(descriptor, leaf, name):
        body = safe_files._read_file_at(descriptor, leaf, name)
        if {"sha256": _sha(body), "bytes": len(body)} != files[name]:
            raise ProductError(f"product changed before install: {name}")
        target = destination / name
        if target.parent not in directories:
            target.parent.mkdir(parents=True, exist_ok=True)
            directories.add(target.parent)
        with target.open("xb") as output:
            output.write(body)

    _visit_files(_absolute(source), (_relative(name) for name in files), copy_file)


def _install(root, product, cache_root, sources, *, recheck_sources=False):
    parent = _safe_directory(cache_directory(root, cache_root), create=True)
    with safe_files._open_directory(Path("/"), parent.as_posix().lstrip("/")) as cache_fd:
        marker_fd = os.open(".browser-products-cache-v1", os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK, 0o644, dir_fd=cache_fd)
        try:
            if not stat.S_ISREG(os.fstat(marker_fd).st_mode):
                raise ProductError("browser cache marker must be a regular file")
        finally:
            os.close(marker_fd)
    destination = parent / product["key"]
    if destination.exists() or destination.is_symlink():
        _compare(_inventory(_cache_data(root, product, cache_root)), product["files"])
        _remember_candidate(root, parent, product)
        return
    # Cache entries and private build trees share the conventional repository
    # filesystem. Refuse a cross-device promotion instead of partial copying.
    with tempfile.TemporaryDirectory(prefix="install-", dir=_scratch(root)) as temporary:
        staged = Path(temporary) / "entry"
        out = staged / "data"
        out.mkdir(parents=True)
        sources = tuple(sources)
        for source, files in sources:
            _copy_product_files(source, files, out)
        _compare(_inventory(out), product["files"])
        if recheck_sources:
            # Cached inputs must still match in full before publishing the
            # current key, including membership outside the selected paths.
            for source, files in sources:
                entry_data = _cache_entry_data(parent, source.parent.name)
                _compare(_inventory(entry_data), files)
        try:
            with safe_files._open_directory(Path("/"), parent.as_posix().lstrip("/")) as cache_fd:
                with safe_files._open_directory(Path("/"), staged.parent.as_posix().lstrip("/")) as staging_fd:
                    os.rename(staged.name, destination.name, src_dir_fd=staging_fd, dst_dir_fd=cache_fd)
        except OSError as error:
            if error.errno in {errno.EEXIST, errno.ENOTEMPTY}:
                _compare(_inventory(_cache_data(root, product, cache_root)), product["files"])
            else:
                raise ProductError(f"cannot atomically install browser products: {error}") from error
    _remember_candidate(root, parent, product)


def committed_data_root(root: Path, *, cache_root=None) -> Path:
    """Locate the stable aggregate view; callers must run the product gate first.

    This accessor intentionally does not hash inputs or hold an expiring context.
    Reading for publication uses verified_products instead.
    """
    manifest = load_manifest(root)
    return cache_directory(_absolute(root), cache_root) / products_identity(manifest) / "data"


current_data_root = committed_data_root
default_data_root = committed_data_root


def assert_working_output(root: Path, target: Path) -> Path:
    target = _absolute(target if Path(target).is_absolute() else root / target)
    existing = target
    while not existing.exists() and not existing.is_symlink():
        existing = existing.parent
    _safe_directory(existing if existing.is_dir() else existing.parent)
    if existing.is_symlink():
        raise ProductError("ordinary producer output must not follow a symlink")
    known = {cache_directory(_absolute(root)), _absolute(root) / "build/browser-data"}
    known.update(products.data_root for products in _HELD.get().values())
    for ancestor in (target, *target.parents):
        if (ancestor / ".browser-products-cache-v1").exists():
            known.add(ancestor)
    for cache in known:
        if target == cache or target in cache.parents or cache in target.parents:
            raise ProductError("ordinary producer --out must use a working directory outside the sealed browser product cache")
    return target


def _assemble(root, manifest, cache_root):
    combined = {"key": products_identity(manifest), "files": _expected(manifest)}
    parent = cache_directory(root, cache_root)
    entry = parent / combined["key"]
    if entry.exists() or entry.is_symlink():
        _compare(_inventory(_cache_data(root, combined, cache_root)), combined["files"])
        _remember_candidate(root, parent, combined)
        return
    sources = ((_cache_data(root, product, cache_root), product["files"]) for product in manifest["products"])
    _install(root, combined, cache_root, sources, recheck_sources=True)


def _reuse_candidate(root, product, entries, cache_root):
    expected_hint = candidate_hint(product["files"])
    for key, hint in sorted(entries.items()):
        if key == product["key"] or hint != expected_hint:
            continue
        # Matching hinted corruption is an error, not permission to repair or
        # skip an alleged copy of these exact bytes. Unrelated hints are never
        # opened, and never authorize serving an older input identity.
        actual = validate_candidate_entry(cache_directory(root, cache_root), key, hint)
        _compare(actual, product["files"])
        data = _cache_entry_data(cache_directory(root, cache_root), key)
        _install(root, product, cache_root, [(data, product["files"])], recheck_sources=True)
        return True
    return False


def _candidate_family_data(cache_root, key, prefix):
    """Select a single-family directory; matching payloads still require full verification."""
    path = _absolute(cache_root) / key / "data"
    try:
        for part in prefix:
            with safe_files._open_directory(Path("/"), path.as_posix().lstrip("/")) as directory:
                if set(os.listdir(directory)) != {part}:
                    return None
            path = path / part
    except FileNotFoundError:
        return None
    except (OSError, safe_files.SafeFileError) as error:
        raise ProductError(f"unsafe browser candidate directory: {key}") from error
    return _cache_entry_data(cache_root, key)


def _refresh_history_fingerprints(body: bytes, name: str, inputs: dict) -> bytes | None:
    """Propose bytes for a current proof. Candidate paths never select file reads."""
    try:
        compressed = name.endswith(".json.gz") and is_gzip(body)
        payload = _decode(gunzip_bytes(body) if compressed else body)
        if not isinstance(payload, dict):
            return None
        logical = name[:-3] if name.endswith(".json.gz") else name
        if logical.endswith("/stage-history.json"):
            stages = payload.get("stage_history")
            if not isinstance(stages, dict):
                return None
            groups = [stages.get("inputs")]
        else:
            groups = [payload.get("inputs")]
            if logical.endswith("/catalogue.json"):
                stages = payload.get("stage_history")
                if not isinstance(stages, dict):
                    return None
                groups.append(stages.get("inputs"))
            else:
                groups.append(payload.get("tool_inputs"))
        for rows in groups:
            if not isinstance(rows, list):
                return None
            for row in rows:
                if not isinstance(row, dict) or not isinstance(row.get("path"), str):
                    return None
                record = inputs.get(row["path"])
                if record is not None and set(row) == {"path", "sha256", "byte_size"}:
                    row.update(sha256=record["sha256"], byte_size=record["bytes"])
        # The history producer uses compact JSON. Formatting changes are
        # ordinary misses, since the current proof checks the complete bytes.
        raw = (json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()
        return gzip_bytes(raw) if compressed else raw
    except (ProductError, RecursionError, UnicodeError):
        return None


def _recover_history_candidate(root, product, entries, cache_root, inputs):
    """Try complete previous families before running the canonical cold replay."""
    cache = cache_directory(root, cache_root)
    wanted = product["files"]
    for key, hint in sorted(entries.items()):
        if hint["count"] != len(wanted):
            continue
        data = _candidate_family_data(cache, key, ("structure", "act-history"))
        if data is None:
            continue
        previous = validate_candidate_entry(cache, key, hint)
        if previous.keys() != wanted.keys():
            continue
        changed = [name for name in wanted if previous[name] != wanted[name]]
        if any(not re.fullmatch(r"structure/act-history/(?:catalogue|stage-history|comparisons/[a-z0-9-]+)\.json(?:\.gz)?", name)
               or previous[name]["bytes"] > 2 * wanted[name]["bytes"] for name in changed):
            continue
        with tempfile.TemporaryDirectory(prefix="history-", dir=_scratch(root)) as temporary:
            snapshot = Path(temporary)
            for name in changed:
                before = _read(data, name)
                if {"sha256": _sha(before), "bytes": len(before)} != previous[name]:
                    raise ProductError(f"candidate history changed while reading: {name}")
                after = _refresh_history_fingerprints(before, name, inputs)
                if after is None or {"sha256": _sha(after), "bytes": len(after)} != wanted[name]:
                    break
                target = snapshot / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(after)
            else:
                exact = {name: value for name, value in wanted.items() if previous[name] == value}
                _copy_product_files(data, exact, snapshot)
                _compare(_inventory(_cache_entry_data(cache, key)), previous)
                _install(root, product, cache_root, [(snapshot, wanted)])
                return True
    return False


def _reusable_web_editions(product: dict, cache_root: Path, entries: dict) -> dict[str, bytes]:
    """Read only editions whose exact bytes have a current cold-build proof."""
    wanted = dict(product["files"])
    del wanted["web-editions/index.json"]  # Always rebuild membership in admission order.
    cached = {}
    for key in sorted(entries):
        # A family owns only web-editions/. The aggregate and other families
        # are unrelated, as are hints whose entry has already been evicted.
        data = _candidate_family_data(cache_root, key, ("web-editions",))
        if data is None:
            continue
        inventory = validate_candidate_entry(cache_root, key, entries[key])
        for name in wanted.keys() - cached.keys():
            expected = wanted[name]
            if inventory.get(name) != expected:
                continue
            body = _read(data, name)
            if len(body) != expected["bytes"] or _sha(body) != expected["sha256"]:
                raise ProductError(f"candidate edition changed while copying: {name}")
            cached[name] = body
        _compare(_inventory(data), inventory)
        if len(cached) == len(wanted):
            break
    return cached


def _stage_source_packs(product: dict, cache_root: Path, entries: dict, staging: Path) -> dict[str, Path]:
    """Give the strict producer private copies of exact, current packs only."""
    wanted = {name: item for name, item in product["files"].items()
              if re.fullmatch(r"structure/sources/(?:text|edition)-packs/[0-9]+\.json\.gz", name)}
    staged = {}
    for key, hint in sorted(entries.items()):
        if not wanted:
            break
        data = _candidate_family_data(cache_root, key, ("structure", "sources"))
        if data is None:
            continue
        inventory = validate_candidate_entry(cache_root, key, hint)
        matching = {name: item for name, item in wanted.items() if inventory.get(name) == item}
        if matching:
            _copy_product_files(data, matching, staging)
            _compare(_inventory(_cache_entry_data(cache_root, key)), inventory)
            for name in matching:
                staged[name] = staging / name
                del wanted[name]
    return staged


def last_build_stats() -> dict:
    """Noncanonical diagnostics from the current operation only."""
    return {key: list(value) for key, value in _BUILD_STATS.get().items()}


def build(root: Path, *, cache_root=None, prune=False) -> dict:
    root = _safe_directory(root)
    manifest = _build(root, cache_root)
    if prune:
        _prune_verified(root, manifest, cache_root)
    return manifest


def _build(root: Path, cache_root) -> dict:
    stats = {"reused_families": [], "generated_families": []}
    _BUILD_STATS.set(stats)
    before = _read(root, MANIFEST_RELATIVE)
    manifest = _validate_manifest(_decode(before))
    # An intact store needs only the complete read-only check. It hashes the
    # current inputs before and after checking every family and the aggregate.
    parent = cache_directory(root, cache_root)
    aggregate = {"key": products_identity(manifest), "files": _expected(manifest)}
    if all(os.path.lexists(parent / entry["key"]) for entry in (*manifest["products"], aggregate)):
        checked = check(root, cache_root=cache_root)
        if checked != manifest or before != _read(root, MANIFEST_RELATIVE):
            raise ProductError("browser product descriptor changed during build")
        _remember_candidate(root, parent, aggregate)
        return checked
    if os.path.lexists(parent):
        _cache_keys(parent)
    _prepare_families(root, cache_root, before, manifest, manifest["products"], stats, recheck_reuse=False)
    _assemble(root, manifest, cache_root)
    # Every existing, reused and generated family plus the aggregate has been
    # inventory-verified under the exclusive lock; recheck cache membership,
    # canonical inputs and descriptor once without re-hashing every JSON output.
    _cache_keys(parent)
    _current(root, manifest)
    if before != _read(root, MANIFEST_RELATIVE):
        raise ProductError("browser product descriptor changed during build")
    _remember_candidate(root, parent, aggregate)
    return manifest


def _prepare_families(root, cache_root, before, manifest, selected, stats, *, recheck_reuse=True):
    """Install missing families. The caller verifies the complete result."""
    parent = cache_directory(root, cache_root)
    product_ids = None if len(selected) == len(manifest["products"]) else [p["id"] for p in selected]
    history_inputs = {}
    needs_history = any(p["id"] == "act-history" and not os.path.lexists(parent / p["key"])
                        for p in selected)
    _current(root, manifest, product_ids=product_ids,
             capture_files={"act-history": history_inputs} if needs_history else None)
    missing = []
    for product in selected:
        entry = parent / product["key"]
        if entry.exists() or entry.is_symlink():
            _compare(_inventory(_cache_data(root, product, cache_root)), product["files"])
        else:
            missing.append(product)
    entries = load_candidate_index(parent)["entries"]
    cold = []
    for product in missing:
        reused = _reuse_candidate(root, product, entries, cache_root)
        if not reused and product["id"] == "act-history":
            reused = _recover_history_candidate(root, product, entries, cache_root, history_inputs)
        if reused:
            stats["reused_families"].append(product["id"])
        else:
            cold.append(product)
    del history_inputs
    missing = cold
    if missing:
        with tempfile.TemporaryDirectory(prefix="cold-", dir=_scratch(root)) as temporary:
            out = Path(temporary) / "data"
            ids = [product["id"] for product in missing]
            options = {}
            for product in missing:
                if product["id"] == "web-editions":
                    cached = _reusable_web_editions(product, parent, entries)
                    if cached:
                        options["cached_editions"] = cached
                elif product["id"] == "sources":
                    packs = _stage_source_packs(product, parent, entries, Path(temporary) / "packs")
                    if packs:
                        options["cached_source_packs"] = packs
            _generate(root, out, ids, **options)
            stats["generated_families"] = ids
            expected = {name: value for product in missing for name, value in product["files"].items()}
            _compare(_inventory(out), expected)
            _current(root, manifest, product_ids=product_ids)
            if before != _read(root, MANIFEST_RELATIVE):
                raise ProductError("browser product descriptor changed during cold build")
            for product in missing:
                _install(root, product, cache_root, [(out, product["files"])])
    if recheck_reuse and stats["reused_families"] and not missing:
        _current(root, manifest, product_ids=product_ids)
    if before != _read(root, MANIFEST_RELATIVE):
        raise ProductError("browser product descriptor changed during build")


def _run_selected(root: Path, cache_root, product_ids, command) -> int:
    """Run a source check with a private snapshot, never a partial aggregate."""
    root = _safe_directory(root)
    stats = {"reused_families": [], "generated_families": []}
    _BUILD_STATS.set(stats)
    with _cache_lock(root, cache_root, exclusive=True):
        before = _read(root, MANIFEST_RELATIVE)
        manifest = _validate_manifest(_decode(before))
        selected = _selected(manifest, product_ids)
        parent = cache_directory(root, cache_root)
        if any(not os.path.lexists(parent / product["key"]) for product in selected):
            if os.path.lexists(parent):
                _cache_keys(parent)
            _prepare_families(root, cache_root, before, manifest, selected, stats)
    # The child may independently acquire a verified context or reuse this
    # authenticated private snapshot under the shared cache lock.
    with verified_products(root, cache_root=cache_root, product_ids=product_ids) as products:
        if products.products_identity != products_identity(manifest) or before != _read(root, MANIFEST_RELATIVE):
            raise ProductError("browser product descriptor changed before selected checks")
        nonce = secrets.token_hex(32)
        receipt = {
            "schema": SELECTED_CONTEXT_SCHEMA,
            "nonce": nonce,
            "root": str(root),
            "cache_root": str(parent),
            "products_identity": products.products_identity,
            "manifest_sha256": _sha(before),
            "product_ids": sorted(set(product_ids)),
            "source_paths": sorted(products.source_paths),
            "projected_source_paths": sorted(products.projected_source_paths),
            "delivery_by_path": products.delivery_by_path,
        }
        receipt_fd = os.open(
            products.data_root.parent / SELECTED_CONTEXT_FILE,
            os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
            0o600,
        )
        with os.fdopen(receipt_fd, "wb") as stream:
            stream.write(_json(receipt))
        environment = {**os.environ, "TRIPTYCH_SELECTED_BROWSER_OUTPUT": str(products.data_root),
                       "TRIPTYCH_SELECTED_BROWSER_NONCE": nonce,
                       "TRIPTYCH_BROWSER_DATA_ROOT": str(parent)}
        # Recursive Make needs its inherited jobserver descriptors.
        result = subprocess.run(command, env=environment, close_fds=False, check=False)
    return result.returncode if result.returncode >= 0 else 128 - result.returncode


def _family_products(files, recipes, inputs):
    products = []
    assigned = set()
    for recipe in recipes:
        owned = {name: identity for name, identity in files.items() if any(name == prefix or name.startswith(prefix.rstrip("/") + "/") for prefix in recipe["output_prefixes"])}
        if assigned.intersection(owned):
            raise ProductError("recipe output prefixes overlap")
        assigned.update(owned)
        product = {"id": recipe["id"], "inputs": inputs[recipe["id"]], "files": owned, "count": len(owned), "bytes": sum(item["bytes"] for item in owned.values()), "path_set_sha256": _sha(_json(sorted(owned)))}
        product["key"] = family_identity(product, recipes)
        products.append(product)
    if assigned != set(files):
        raise ProductError(f"producer emitted outputs without an owning recipe: {sorted(set(files) - assigned)[:4]}")
    return products


def _record_passes(root, first, second, ids):
    """Generate and inventory each proof separately before adopting either."""
    # Before Python 3.13 a child cannot inherit a CPU-count limit. Keep the
    # original serial passes there. Also respect the real affinity when the
    # caller's PYTHON_CPU_COUNT is larger than the available machine.
    process_count = getattr(os, "process_cpu_count", None)
    available = (process_count() or 1) if process_count else None
    if available is not None and hasattr(os, "sched_getaffinity"):
        available = min(available, len(os.sched_getaffinity(0)))

    def generate(out, jobs):
        _generate(root, out, ids, record_jobs=jobs)
        return _inventory(out)

    if available is None or available < 4:
        outputs = generate(first, available)
        replay = generate(second, available)
    else:
        with ThreadPoolExecutor(max_workers=2) as pool:
            first_run = pool.submit(generate, first, (available + 1) // 2)
            second_run = pool.submit(generate, second, available // 2)
            outputs = first_run.result()
            replay = second_run.result()
    _compare(replay, outputs)
    return outputs


def record(root: Path, *, cache_root=None) -> dict:
    root = _safe_directory(root)
    descriptor_before = _read(root, MANIFEST_RELATIVE) if os.path.lexists(root / MANIFEST_RELATIVE) else None
    recipes = _recipes()
    identities = _identity_batch(root, recipes)
    inputs = _commitment(identities[None])
    family_inputs = {recipe["id"]: _commitment(identities[recipe["id"]]) for recipe in recipes}
    # Each commitment already hashes content, membership, code, locks and
    # rights. Bind the extra transient path lists separately instead of
    # serializing more than a million overlapping paths into one JSON value.
    def snapshot(batch):
        return {key: (_commitment(value), _paths_hash(value["source_paths"]))
                for key, value in batch.items()}
    before = snapshot(identities)
    del identities
    # Reuse only an exact previous two-build proof, current family identity and
    # complete validated cache. A cache miss always receives two new cold builds.
    retained = {}
    try:
        # Another family's recipe change does not invalidate this family's
        # proof: a family is retained only when its own recipe, and so its
        # content-addressed key, is unchanged.
        previous = _validate_manifest(
            _decode(_read(root, MANIFEST_RELATIVE)), current_recipes=False, enforce_budgets=False
        )
    except ProductError:
        previous = None
    if previous:
        current = {recipe["id"]: recipe for recipe in recipes}
        for product in previous["products"]:
            if (product["inputs"] == family_inputs.get(product["id"])
                    and next(item for item in previous["recipes"] if item["id"] == product["id"]) == current.get(product["id"])):
                entry = cache_directory(root, cache_root) / product["key"]
                if entry.exists() or entry.is_symlink():
                    _compare(_inventory(_cache_data(root, product, cache_root)), product["files"])
                    retained[product["id"]] = product
    changed = [recipe for recipe in recipes if recipe["id"] not in retained]
    with tempfile.TemporaryDirectory(prefix="record-", dir=_scratch(root)) as temporary:
        if changed:
            first, second = Path(temporary) / "first", Path(temporary) / "second"
            ids = [recipe["id"] for recipe in changed]
            outputs = _record_passes(root, first, second, ids)
            products = _family_products(outputs, changed, family_inputs)
        else:
            products = []
        if before != snapshot(_identity_batch(root, recipes)) or recipes != _recipes():
            raise ProductError("canonical inputs changed during independent cold builds; descriptor was not written")
        generated = {product["id"]: product for product in products}
        manifest = {"schema": SCHEMA, "inputs": inputs, "recipes": recipes,
                    "products": [retained.get(recipe["id"]) or generated[recipe["id"]] for recipe in recipes],
                    "proof": PROOF, "editorial_approval": False}
        _validate_manifest(manifest)
        for product in products:
            _install(root, product, cache_root, [(first, product["files"])])
        for product in manifest["products"]:
            _remember_candidate(root, cache_directory(root, cache_root), product)
        _assemble(root, manifest, cache_root)
        if inputs != _commitment(input_identity(root)):
            raise ProductError("canonical inputs changed before descriptor write")
        descriptor_after = _read(root, MANIFEST_RELATIVE) if os.path.lexists(root / MANIFEST_RELATIVE) else None
        if descriptor_before != descriptor_after:
            raise ProductError("browser product descriptor changed during recording; no descriptor was written")
        serialized = (json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=1) + "\n").encode("utf-8")
        _check_manifest_size(serialized)
        try:
            safe_files.atomic_write(root, MANIFEST_RELATIVE, serialized, scratch=_scratch(root))
        except (OSError, safe_files.SafeFileError) as error:
            raise ProductError(f"cannot safely write product descriptor: {error}") from error
    return manifest


def prune(root: Path, *, cache_root=None) -> dict:
    """Remove obsolete disposable keys only after proving the current cache."""
    root = _safe_directory(root)
    manifest = check(root, cache_root=cache_root)
    _prune_verified(root, manifest, cache_root)
    return manifest


def _prune_verified(root: Path, manifest: dict, cache_root) -> None:
    """Caller holds the store's exclusive lock across verification and pruning."""
    parent = _safe_directory(cache_directory(root, cache_root))
    keep = {products_identity(manifest), *(product["key"] for product in manifest["products"])}
    try:
        with safe_files._open_directory(Path("/"), parent.as_posix().lstrip("/")) as descriptor:
            marker = os.stat(".browser-products-cache-v1", dir_fd=descriptor, follow_symlinks=False)
            if not stat.S_ISREG(marker.st_mode):
                raise ProductError("refusing to prune a cache without its regular ownership marker")
            obsolete = []
            with os.scandir(descriptor) as entries:
                for entry in entries:
                    if entry.name in {".browser-products-cache-v1", CANDIDATE_INDEX}:
                        continue
                    if re.fullmatch(r"[0-9a-f]{64}", entry.name) is None or not stat.S_ISDIR(entry.stat(follow_symlinks=False).st_mode):
                        raise ProductError(f"refusing to prune an unknown or unsafe cache entry: {entry.name}")
                    if entry.name not in keep:
                        obsolete.append(entry.name)
            if not shutil.rmtree.avoids_symlink_attacks:
                raise ProductError("this platform cannot safely prune cache directories")
            for name in obsolete:
                shutil.rmtree(name, dir_fd=descriptor)
        products = [*manifest["products"], {"key": products_identity(manifest), "files": _expected(manifest)}]
        _write_candidate_index(root, parent, {"schema": CANDIDATE_SCHEMA,
                                            "entries": {product["key"]: candidate_hint(product["files"]) for product in products}})
    except (OSError, safe_files.SafeFileError) as error:
        raise ProductError(f"cannot safely prune browser cache: {error}") from error


@contextmanager
def _cache_lock(root: Path, cache_root=None, *, exclusive=False):
    root = _safe_directory(root)
    key = str(cache_directory(root, cache_root))
    held = _LOCKS.get()
    if key in held:
        if exclusive and not held[key]:
            raise ProductError("cannot build, record or prune while holding a read-only browser product context")
        yield
        return
    # Advisory coordination is transient, never a cached success stamp or an
    # input identity. It also works before the cache itself has been created.
    lock_path = _scratch(root) / ("cache-" + _sha(key.encode()) + ".lock")
    descriptor = os.open(lock_path, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
    try:
        if not stat.S_ISREG(os.fstat(descriptor).st_mode):
            raise ProductError("browser cache lock must be a regular file")
        mode = fcntl.LOCK_EX if exclusive else fcntl.LOCK_SH
        # A --run child cannot wait for its parent's shared lock to clear.
        if exclusive and os.environ.get("TRIPTYCH_SELECTED_BROWSER_OUTPUT"):
            mode |= fcntl.LOCK_NB
        try:
            fcntl.flock(descriptor, mode)
        except BlockingIOError as error:
            raise ProductError("cannot write a locked browser cache from a selected check") from error
        token = _LOCKS.set({**held, key: exclusive})
        try:
            yield
        finally:
            _LOCKS.reset(token)
            fcntl.flock(descriptor, fcntl.LOCK_UN)
    finally:
        os.close(descriptor)


def _locked(function, *, exclusive):
    @wraps(function)
    def call(root, *, cache_root=None, **kwargs):
        with _cache_lock(root, cache_root, exclusive=exclusive):
            return function(root, cache_root=cache_root, **kwargs)
    return call


check = _locked(check, exclusive=False)
build = _locked(build, exclusive=True)
record = _locked(record, exclusive=True)
prune = _locked(prune, exclusive=True)
_verified_products_unlocked = verified_products


@contextmanager
def verified_products(root: Path, *, cache_root=None, product_ids=None):
    with _cache_lock(root, cache_root):
        with _verified_products_unlocked(root, cache_root=cache_root, product_ids=product_ids) as products:
            yield products


def _audit_main(args) -> int:
    """Report each family's reads outside its key; mutates neither cache nor descriptor."""
    from _browser_product_inputs import audit
    try:
        report = audit(_safe_directory(args.root), args.families, log=None if args.json else sys.stderr)
    except (ProductError, ClosureError, OSError) as error:
        print(json.dumps({"status": "error", "error": str(error)}, sort_keys=True) if args.json else f"browser-products: {error}",
              file=sys.stdout if args.json else sys.stderr)
        return 1
    failed = sorted(family for family, result in report.items() if not result["ok"])
    if args.json:
        print(json.dumps({"status": "error" if failed else "ok", "families": report}, sort_keys=True))
    else:
        for family, result in report.items():
            print(f"browser-products audit: {family}: {'ok' if result['ok'] else 'FAIL'}; "
                  f"{result['opened']} files opened, {result['probed']} probed, {result['listed']} directories listed; {result['members']} key members")
            for field in ("outside", "listed_outside", "non_canonical", "unaudited_children", "excluded_reads", "children"):
                for item in result[field][:40]:
                    origin = result["where"].get(item) if isinstance(item, str) else None
                    print(f"  {field}: {item}" + (f" <- {origin}" if origin else ""))
                if len(result[field]) > 40:
                    print(f"  {field}: ... {len(result[field]) - 40} more")
    return 1 if failed else 0


def main(argv=None, *, examples=None):
    parser = argparse.ArgumentParser(description=__doc__)
    if examples is not None:
        from _tooling import examples_live_on_the_verbs, with_examples
        examples_live_on_the_verbs(parser, "browser-products")
    sub = parser.add_subparsers(dest="verb", required=True)
    for verb in ("check", "build", "record", "key", "prune", "audit"):
        child = sub.add_parser(verb, help={"check": "Verify current inputs and every exact cached output, offline.", "build": "Reproduce committed products offline on an exact cache miss.", "record": "Explicitly record byte parity from two independent cold builds.", "key": "Print the exact current descriptor/cache identity without generating.", "prune": "Verify current products, then remove obsolete disposable cache keys.", "audit": "Run producers cold under an open-audit hook; fail if one reads outside its family key."}[verb])
        if examples is not None:
            with_examples(child, examples.get(verb, ()))
        child.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
        child.add_argument("--cache-root", type=Path)
        child.add_argument("--json", action="store_true")
        if verb == "build":
            child.add_argument("--prune", action="store_true", help="remove obsolete cache keys after this build verifies the current store")
            child.add_argument("--family", action="append", dest="families", metavar="ID",
                               help="Prepare only this family for --run (repeatable).")
            child.add_argument("--run", nargs=argparse.REMAINDER, metavar="COMMAND",
                               help="Run a check with selected products in TRIPTYCH_SELECTED_BROWSER_OUTPUT.")
        if verb == "audit":
            child.add_argument("--family", action="append", dest="families", metavar="ID",
                               help="Audit only this family (repeatable); default every family.")
    args = parser.parse_args(argv)
    if args.verb == "audit":
        return _audit_main(args)
    try:
        if args.verb == "key":
            manifest = load_manifest(args.root)
            _current(args.root, manifest)
        elif args.verb == "build":
            if args.families or args.run is not None:
                if not args.families or not args.run or args.prune or args.json:
                    raise ProductError("selected builds require --family and --run COMMAND without --prune or --json")
                return _run_selected(args.root, args.cache_root, args.families, args.run)
            manifest = build(args.root, cache_root=args.cache_root, prune=args.prune)
        else:
            manifest = globals()[args.verb](args.root, cache_root=args.cache_root)
        result = {"status": "ok", "products_identity": products_identity(manifest), "family_keys": {product["id"]: product["key"] for product in manifest["products"]}, "products": len(manifest["products"]), "files": len(_expected(manifest)), "bytes": sum(value["bytes"] for value in _expected(manifest).values())}
        if args.verb == "build":
            result.update({key: len(value) for key, value in last_build_stats().items()})
        print(json.dumps(result, sort_keys=True) if args.json else products_identity(manifest) if args.verb == "key" else f"browser-products: {result['products']} products, {result['files']} files; ok")
        return 0
    except (ProductError, OSError) as error:
        print(json.dumps({"status": "error", "error": str(error)}, sort_keys=True) if args.json else f"browser-products: {error}", file=sys.stdout if args.json else sys.stderr)
        return 1
