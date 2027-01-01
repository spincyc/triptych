"""Selected Catena, reading-plan and paragraph products from canonical data.

The discovery catalog contains addresses and counts only. The existing owners
still decide author eligibility, text admission, translation voice, Scripture
numbering, snippets and printed versus projected paragraphs.
"""
from __future__ import annotations

from collections import Counter
from collections.abc import Mapping
from contextlib import contextmanager, ExitStack
import csv
import importlib.machinery
import importlib.util
import io
import json
from pathlib import Path
import sys
import subprocess
from unittest.mock import patch

import _canon
import _catena
import _catena_products
import _catena_scope
import _gzip_packs
import _loci
import _paragraphs
import _parsed_cache
import _psalms
import _reader_bibles
from _indexed_source_library import indexed_records

CATALOG_PATH = "src/index/commentary/catalog.json"
SCHEMA = "triptych-reader-commentary-addresses/v1"
DENSITY_SCHEMA = "triptych-catena-density/v1"

_DENSITY_HARNESS = r"""
const fs = require('fs'), path = require('path');
const root = process.argv[1];
const model = require(path.join(root, 'src/web/browser/catena/catena-model.js'));
const derive = require(path.join(root, 'scripts/lectern/adapters/catena.js')).chapterDensity;
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const editions = model.bibleRoot(input.editions);
if (!editions.whole) throw new Error('Unreadable Bible offer for Catena density');
const ids = editions.bibles.map((edition) => edition.id);
async function chapterFile(token, chapter) {
  const where = model.chapterPath(input.index, token, chapter);
  if (!where) return {where, file: where === null ? {unfetched: 'the index record'} : null};
  const file = input.chapters[where] || {unfetched: where};
  return {where, file: model.spineUnreadable(file) ? {unfetched: where} : file};
}
(async () => {
  const out = {};
  for (const book of model.canonRoot(input.index.canon).books) {
    out[book.token] = {schema: input.schema, token: book.token, editions: ids,
                      rows: await derive(model, book, ids, chapterFile)};
  }
  process.stdout.write(JSON.stringify(out));
})().catch((error) => { console.error(error.message); process.exitCode = 1; });
"""


def density_metadata(root, catalog, chapters, editions):
    """Run the live adapter's tally once during explicit metadata maintenance."""
    result = subprocess.run(["node", "-e", _DENSITY_HARNESS, str(root)],
        input=json.dumps({"schema": DENSITY_SCHEMA, "index": catalog,
                          "chapters": chapters, "editions": editions}),
        text=True, capture_output=True, check=False)
    if result.returncode:
        raise _catena.CatenaError(f"Catena density derivation failed: {result.stderr.strip()}")
    return json.loads(result.stdout)


def _json(value) -> bytes:
    return _catena._serialise(value).encode("utf-8")


def build_catalog(root: Path) -> dict:
    """Extract a thin address table from the full authoritative producers."""
    root = Path(root)
    destination = root / ".scratch/commentary-reader/catalog-derivation"
    _catena._SOURCES_CACHE.pop(root, None)
    _catena._INDEX_CACHE.pop(root, None)
    directory, products, _ = _catena._structure_files(root, destination)
    catalog = json.loads(products[directory / "index.json"])
    catalog.pop("absences")  # The source-owned reason is read when requested.
    # This reader asks the sources for one chapter or one passage at a time, so
    # it is told of no shard, no text part and no author index.
    for key in ("chapter_packs", "text_parts", "authors"):
        catalog.pop(key, None)
    chapters, spines = {}, {}
    shards = directory / _catena_products.CHAPTERS_DIRECTORY
    for path, body in products.items():
        if path.parent.parent != shards:
            continue
        chapter = _gzip_packs.loads_json_or_gz(body)
        folder, padded = path.parent.name, path.name.removesuffix(_catena_products.SUFFIX)
        spines[f"structure/catena/{folder}/{padded}.json"] = chapter
        chapters.setdefault(folder, {})[str(chapter["chapter"])] = [
            row["id"] for row in chapter["fragments"]]
    paragraph_directory, paragraph_products, _ = _catena._paragraph_files(root, destination)
    paragraphs_index = json.loads(paragraph_products[paragraph_directory / "index.json"])
    for key in ("pack_mode", "pack_prefix", "pack_suffix"):
        paragraphs_index.pop(key, None)
    absent_works = {work for work, _ in _catena.absences_by_work(root)}
    absence_editions = sorted(identifier for identifier, edition
                              in _catena._sources_cache(root).editions.items()
                              if edition.get("work_id") in absent_works)
    register = _catena._index_bible(root)
    servable = {identifier for identifier in register.EDITIONS
                if (root / _catena.BIBLES_RELATIVE / identifier / "chapters").is_dir()}
    editions = register.manifest_document(servable)["bibles"]
    return {"schema": SCHEMA, "catena": catalog, "chapters": chapters,
            "absence_editions": absence_editions,
            "density": density_metadata(root, catalog, spines, editions),
            "paragraphs": paragraphs_index}


def refresh_metadata(root: Path) -> list[str]:
    """Explicit maintenance operation, called before the generic index refresh."""
    products = {_reader_bibles.METADATA_PATH: _reader_bibles.build_metadata(root),
                CATALOG_PATH: build_catalog(root)}
    for relative, payload in products.items():
        target = Path(root) / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(_json(payload))
    return list(products)


def check_metadata(root: Path) -> list[str]:
    """Full replay; no repair or adoption of changed counts during a read."""
    expected = {_reader_bibles.METADATA_PATH: _reader_bibles.build_metadata(root),
                CATALOG_PATH: build_catalog(root)}
    return [relative for relative, payload in expected.items()
            if not (Path(root) / relative).is_file()
            or (Path(root) / relative).read_bytes() != _json(payload)]


class _Records(Mapping):
    def __init__(self, index, kind, ids=None):
        self.index, self.kind = index, kind
        self.ids = None if ids is None else tuple(ids)
        self.data = indexed_records(index)

    def __getitem__(self, identifier):
        if self.index.record_kind(identifier) != self.kind:
            raise KeyError(identifier)
        return self.data[identifier]

    def __contains__(self, identifier):
        try:
            return self.index.record_kind(identifier) == self.kind
        except KeyError:
            return False

    def __iter__(self):
        return iter(self.index.records(self.kind) if self.ids is None else self.ids)

    def __len__(self):
        return len(self.index.records(self.kind) if self.ids is None else self.ids)


def _sources(index, *, editions=None):
    return _catena.Sources(*[_Records(index, kind, editions if kind == "edition" else None)
                             for kind in ("work", "edition", "artifact", "segment", "passage")])


def _clear_psalms():
    for name in ("_concordance", "witness_merges", "_english"):
        function = getattr(_psalms, name, None)
        if hasattr(function, "cache_clear"):
            function.cache_clear()


@contextmanager
def _context(root, index, catalog):
    """Keep source reads verified, root-scoped and free of prior process caches."""
    original_books = catalog["catena"]["canon"]
    books = [{key: value for key, value in row.items() if key != "path"}
             for row in original_books]
    import yaml
    root = Path(root)
    reference = root / "src/sources/works/english-college-of-douay/douay-rheims-bible/editions/challoner-gutenberg-1581/artifacts"
    parsed = {}

    def load_yaml(path):
        relative = Path(path).relative_to(root).as_posix()
        if relative not in parsed:
            # The index has verified these bytes; the kept parse is chosen by them.
            parsed[relative] = _parsed_cache.load_yaml(path, root, yaml, body=index.read(relative))
        return parsed[relative]

    def load_book_index(root_arg=root):
        found = [
            path for path in index.paths(prefix="src/sources/works/", suffix="/book-index.tsv")
            if "vulgata-clementina" in path and "/artifacts/book-index-" in path
        ]
        if len(found) != 1:
            raise _canon.CanonError(
                f"expected one Clementine book index under {root_arg}, found {len(found)}"
            )
        return list(csv.DictReader(io.StringIO(index.read(found[0]).decode("utf-8")), delimiter="\t"))

    with _reader_bibles.READ_LOCK, ExitStack() as stack:
        _clear_psalms()
        stack.enter_context(index.verified_reads())
        stack.enter_context(patch.object(_catena, "_load_yaml", load_yaml))
        stack.enter_context(patch.object(_canon, "book_index", load_book_index))
        stack.enter_context(patch.object(_canon, "books", lambda root=root: books))
        stack.enter_context(patch.object(_paragraphs, "PROJECTION_ROOT", reference))
        stack.enter_context(patch.object(_psalms, "CONCORDANCE_ROOT", reference))
        try:
            yield
        finally:
            _clear_psalms()


def _catalog(index):
    data = json.loads(index.read(CATALOG_PATH))
    if data.get("schema") != SCHEMA:
        raise ValueError(f"{CATALOG_PATH}: unsupported commentary address index")
    return data


def _scope(root, sources):
    scope = _catena_scope.Scope(root, works=sources.works)
    if scope.errors:
        raise _catena.CatenaError("; ".join(scope.errors))
    return scope


def _text(row, *, edge=None, canon_order=None):
    body = {"id": row["id"],
            **{key: row.get(key, "") for key in _catena.CARRIED_WITH_TEXT},
            **{key: row[key] for key in _catena.OPTIONAL_CARRIED_WITH_TEXT if key in row}}
    if edge is not None and canon_order is not None:
        tokens = sorted(
            {extent.token for extent in _catena.fragment_extents(edge)},
            key=canon_order.__getitem__,
        )
        grounds = []
        for link in (one for token in tokens for one in _catena._english_versions_for_book(edge, token)):
            ground = {"passage_id": link["passage_id"], "basis": link["basis"]}
            if ground not in grounds:
                grounds.append(ground)
        if grounds:
            body["english_versions"] = grounds
    elif row.get("english_versions"):
        grounds = [{"passage_id": link["passage_id"], "basis": link["basis"]}
                   for link in row["english_versions"] if link.get("basis")]
        if grounds:
            body["english_versions"] = grounds
    return body


def _metadata(row):
    carried = {*_catena.CARRIED_WITH_TEXT, *_catena.OPTIONAL_CARRIED_WITH_TEXT}
    meta = {**{key: value for key, value in row.items() if key not in carried},
            "text_words": len(str(row.get("text", "")).split())}
    if _catena_products.carries_opening(meta):
        meta["opening"] = _catena_products.opening_words(row.get("text", ""))
    return meta


def _work_subjects(root, sources, edges, work_ids, canon_order):
    """Derive subject books for only the works standing in this chapter."""
    if not work_ids:
        return {}
    homes: dict[str, Counter] = {}
    for fragment in edges.get("fragments") or ():
        work_id = str(fragment["work_id"])
        if work_id in work_ids:
            homes.setdefault(work_id, Counter())[_catena._home_extent(fragment).token] += 1
    recorded: dict[str, set[str]] = {}
    path = root / _catena.WORK_EXTENTS_RELATIVE
    for row in (_catena._load_yaml(path).get("extents") or ()) if path.is_file() else ():
        work_id = str(row.get("work_id"))
        if row.get("within") == "continuous" and work_id in work_ids:
            recorded.setdefault(work_id, set()).add(str(row.get("token")))
    forms = _catena.book_forms(root)
    subjects = {}
    for work_id in work_ids:
        work = sources.works.get(work_id) or {}
        titles = [str(one) for one in (work.get("title"), *(work.get("alternate_titles") or ())) if one]
        subjects[work_id] = _catena_products.subject_books(
            titles,
            homes.get(work_id, Counter()),
            recorded.get(work_id, ()),
            canon_order,
            lambda title: _catena._books_named(title, forms),
        )
    return subjects


def _validate_selected(root, sources, edges, identifiers):
    """Apply the owning publication gate before materializing selected words."""
    problems = []
    if edges.get("numbering") != _catena._projection.CANONICAL:
        problems.append("Catena edges do not declare canonical Vulgate numbering")
    for fragment in edges.get("fragments", []):
        identifier = fragment.get("passage_id")
        if identifier not in identifiers:
            continue
        if fragment.get("numbering") != _catena._projection.CANONICAL:
            problems.append(f"{identifier}: fragment does not declare canonical numbering")
        problems.extend(_catena._passage_errors(sources, identifier, identifier,
                         fragment["work_id"], fragment, root=root))
    if problems:
        raise _catena.CatenaError("; ".join(problems))


def _catena_product(relative, root, index, catalog):
    suffix = relative.removeprefix("structure/catena/")
    if suffix.startswith("density/") and suffix.endswith(".json"):
        token = suffix[len("density/"):-5]
        if token not in {book["token"] for book in catalog["catena"]["canon"]}:
            return None
        payload = catalog.get("density", {}).get(token)
        if not isinstance(payload, dict) or payload.get("schema") != DENSITY_SCHEMA:
            raise ValueError("Catena density index is missing; run tools/corpus-index refresh --readers")
        return _json(payload)
    if suffix == "index.json":
        edges = _catena.load_edges(root)
        sources = _sources(index, editions=catalog["absence_editions"])
        _scope(root, sources)
        return _json({**catalog["catena"],
                      "absences": _catena.absent_by_work(root, sources=sources, edges=edges)})
    books = {book["path"]: book for book in catalog["catena"]["canon"]}
    if suffix.startswith("scripture/") and suffix.endswith(".json"):
        book = books.get(suffix[len("scripture/"):-5])
        if book is None:
            return None
        with _reader_bibles.bible_context(root, index) as selected:
            offered = {row["id"] for row in _catena.offered_editions(root)}
            editions = [(reader, selected(reader.id)) for reader in _loci.edition_readers()
                        if reader.id in offered]
            return _json(_catena.scripture_for_book(root, book, editions))
    edges = _catena.load_edges(root)
    sources = _sources(index)
    scope = _scope(root, sources)
    notes = _catena.reader_notes(root, scope, sources, edges)
    if suffix.startswith("text/") and suffix.endswith(".json"):
        identifier = suffix[len("text/"):-5]
        if not _catena.SAFE_ID.fullmatch(identifier):
            return None
        edge = next((row for row in edges.get("fragments", [])
                     if row.get("passage_id") == identifier), None)
        if edge is None or not scope.allowed_work(edge["work_id"]):
            return None
        _validate_selected(root, sources, edges, {identifier})
        rows = _catena.fragments_for_book(root, edge["extent"]["token"],
            scope=scope, sources=sources, edges=edges, passage_ids={identifier},
            include_text_structure=True, notes=notes)
        if len(rows) != 1:
            raise ValueError(f"{identifier}: indexed fragment did not resolve uniquely")
        canon_order = {entry["token"]: pos for pos, entry in enumerate(catalog["catena"]["canon"])}
        return _json(_text(rows[0], edge=edge, canon_order=canon_order))
    parts = suffix.split("/")
    if len(parts) != 2 or not parts[1].endswith(".json") or not parts[1][:-5].isdigit():
        return None
    folder, leaf = parts
    book = books.get(folder)
    chapter = int(leaf[:-5])
    if book is None or leaf != _canon.chapter_name(chapter, catalog["catena"]["chapter_digits"]):
        return None
    present = catalog["chapters"].get(folder, {})
    if str(chapter) not in present:
        return None
    identifiers = present[str(chapter)]
    _validate_selected(root, sources, edges, set(identifiers))
    rows = _catena.fragments_for_book(root, book["token"], scope=scope,
        sources=sources, edges=edges, passage_ids=set(identifiers),
        include_text_structure=False, notes=notes)
    here = [_metadata(row) for row in rows]
    last_chapter = int(book["last_chapter"])
    last_verse = _catena._verse_ceiling(root, book["token"], last_chapter)
    canon_tokens = [entry["token"] for entry in catalog["catena"]["canon"]]
    subjects = _work_subjects(root, sources, edges, {row["work_id"] for row in here}, canon_tokens)
    for row in here:
        row["relation"] = _catena_products.relation(
            [extent._asdict() for extent in _catena.fragment_extents(row)],
            book["token"], chapter, subjects[row["work_id"]], last_chapter, last_verse,
        )
    discovery = _catena._load_yaml(root / _catena.INDEX_RELATIVE)
    leads = _catena.leads_for_book(root, book["token"], book["name"], scope=scope, discovery=discovery)
    blocked = _catena.blocked_for_book(root, book["token"], scope=scope, edges=edges)
    selected, standing = _catena._chapters_touched_batch(root, [
        ([{"id": row["id"], **_catena._extent_fields(_catena.fragment_extents(row))}
          for row in here], [chapter]),
        ([{"id": str(number), "extent": row["extent"]} for number, row in enumerate(blocked)], [chapter]),
    ])
    if set(selected[chapter]) != set(identifiers):
        raise ValueError(f"{relative}: commentary membership index is stale")
    refused = {edition: [row for row in entries if row["chapter"] == chapter]
               for edition, entries in _catena.refusals_for_book(root, book["token"]).items()}
    passages = _catena_products.passages_among(here)
    shared, slim = _catena._fold_shared(here)
    withdrawn = notes.replaced({row["id"] for row in here}) if notes.withdrawn else []
    return _json({"token": book["token"], "name": book["name"], "chapter": chapter,
        "chapters": book["last_chapter"], "numbering": _catena._projection.CANONICAL,
        "text_prefix": "structure/catena/text/", "passages": passages,
        "sources": shared, "fragments": slim,
        "leads": leads.get(str(chapter)) or [],
        "refusals": {edition: rows for edition, rows in refused.items() if rows},
        "blocked": [blocked[int(number)] for number in standing[chapter]],
        **({"withdrawn": withdrawn} if withdrawn else {}),
        "languages": sorted({row["language"] for row in here if row.get("language")})})


def _reading_plan(root):
    name = "_reader_reading_plan"
    loader = importlib.machinery.SourceFileLoader(name, str(root / "tools/reading-plan"))
    spec = importlib.util.spec_from_loader(name, loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    loader.exec_module(module)
    return module


def _reading_product(relative, root, index):
    slug = relative.removeprefix("structure/readings/").removesuffix(".json")
    if not _catena.SAFE_ID.fullmatch(slug):
        return None
    source = f"src/sources/reading-plans/{slug}.yaml"
    if source not in index.paths(prefix="src/sources/reading-plans/", suffix=".yaml"):
        return None
    module = _reading_plan(root)
    document = module.load_plan(root / source)
    book_paths = index.paths(prefix="src/sources/works/english-college-of-douay/douay-rheims-bible/editions/challoner-gutenberg-1581/artifacts/", suffix="/book-index.tsv")
    if len(book_paths) != 1:
        raise ValueError("reading plan requires exactly one Douay book index")
    tokens = {row["modern_name"]: row["token"] for row in
              csv.DictReader(io.StringIO(index.read(book_paths[0]).decode()), delimiter="\t")}
    with _reader_bibles.bible_context(root, index) as selected:
        problems = module.check_plan(root / source, document, tokens,
                                     selected("douay-rheims").chapters)
        if problems:
            raise ValueError("; ".join(problems))
        return _json(module.plan_structure(document, tokens))


def _paragraph_product(relative, root, index, catalog):
    suffix = relative.removeprefix("structure/paragraphs/")
    if suffix == "index.json":
        return _json(catalog["paragraphs"])
    parts = suffix.split("/")
    if len(parts) != 3 or not parts[-1].endswith(".json") or not parts[-1][:-5].isdigit():
        return None
    edition, folder, leaf = parts
    edition_entry = catalog["paragraphs"]["editions"].get(edition)
    if edition_entry is None:
        return None
    book = next((row for row in catalog["catena"]["canon"] if row["path"] == folder), None)
    chapter = int(leaf[:-5])
    if book is None or leaf != _canon.chapter_name(chapter, catalog["catena"]["chapter_digits"]):
        return None
    edition_chapters = edition_entry.get("chapters")
    if isinstance(edition_chapters, dict) and chapter not in (edition_chapters.get(book["token"]) or ()):
        return None
    register = _loci._bible_register()
    artifacts = root / "src/sources/works" / register.EDITIONS[edition]["artifacts"]
    selected = _reader_bibles.bible(root, index, edition)
    target = book["token"], chapter
    carrier = selected.carrier

    def scoped_carrier(token, at, verse):
        point = token, at, verse
        native = selected.aliases.get(point, point)
        return carrier(token, at, verse) if native is not None and native[:2] == target else None

    selected.carrier = scoped_carrier
    found = _paragraphs.breaks(artifacts, selected)
    marks = {str(verse): kind for (token, at, verse), kind in found.items()
             if (token, at) == target}
    if not marks:
        return None
    return _json({"edition": edition, "token": book["token"], "chapter": chapter,
                  "breaks": dict(sorted(marks.items(), key=lambda row: int(row[0])))})


def resolve(relative: str, root: Path, index) -> bytes | None:
    """Return one logical product; absence is None, source failure is an error."""
    if not any(relative.startswith(prefix) for prefix in
               ("structure/catena/", "structure/readings/", "structure/paragraphs/")):
        return None
    if not relative.endswith(".json") or any(part in {"", ".", ".."} for part in relative.split("/")):
        return None
    root = Path(root)
    catalog = _catalog(index)
    with _context(root, index, catalog):
        if relative.startswith("structure/catena/"):
            return _catena_product(relative, root, index, catalog)
        if relative.startswith("structure/readings/"):
            return _reading_product(relative, root, index)
        return _paragraph_product(relative, root, index, catalog)
