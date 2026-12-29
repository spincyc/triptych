"""One maintenance gate for thin reader metadata and its canonical derivation.

Each surface proof is two aggregate hashes, never a second file-hash inventory.
Canonical source membership and exact generator code bind the input; complete
metadata membership binds the output. Generic corpus refresh refuses a stale
proof. Reader opening compares the same proof with already-bound root metadata,
without replaying a producer or walking source files. All adapters below are
explicit maintenance operations, never reader startup dependencies.
"""
from __future__ import annotations

from argparse import Namespace
from contextlib import ExitStack, contextmanager
from contextvars import ContextVar
import hashlib
from importlib.machinery import PathFinder, SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
import json
import os
from pathlib import Path
import sys

from _browser_data import (
    _DESIGNATORS,
    _EVALUATION_ARCHIVES,
    _PUBLICATION_SOURCES,
    _REVIEW_RECORDS,
    excluded_root,
)

PROOF = 'src/index/readers.json'
SCHEMA = 'triptych-reader-derivations/v1'
# Source scopes mirror the narrowed producer recipes. Code is deliberately a
# conservative common scope until narrower closures have independent audits.
COMMON = ('scripts', 'tools')
SURFACES = {
    'commentary': ('src/sources/bibles', 'src/sources/commentary', 'src/sources/works',
                   'src/sources/inventories/author-standing-v1.toml',
                   'src/sources/inventories/catena-reader-notes-v1.toml',
                   'src/sources/inventories/catena-text-marks-v1.toml',
                   'src/sources/inventories/catena-work-dates-v1.toml',
                   'src/sources/inventories/noncommercial-permissions-v1.json',
                   'src/web/browser/catena/catena-model.js',
                   'src/web/browser/catena/catena-passages.js'),
    'sources': ('src/sources', 'src/gpt', 'src/claude', 'src/gemini', 'src/common', 'web'),
    'liturgy': ('src/sources', 'src/gpt', 'src/claude', 'src/gemini'),
    'history': ('src/sources', 'src/gpt', 'src/claude', 'src/gemini', 'src/common', 'web',
                'guidance/liturgical-text-publication-policy.md'),
    'documents': (*_PUBLICATION_SOURCES, 'src/web/browser/texts/catalogue-model.js',
                  *_DESIGNATORS, 'web', 'release/publications', 'release/site-languages.toml',
                  'workflows/fragments', 'workflows/pipelines', 'workflows/schema',
                  'guidance/liturgy/postconciliar-propers-registry.md'),
}
AUTHORITY_SURFACES = frozenset(('sources', 'liturgy', 'history'))
SURFACE_EXCLUDES = {
    'commentary': (),
    'sources': (*_REVIEW_RECORDS, *_EVALUATION_ARCHIVES),
    'liturgy': (*_REVIEW_RECORDS, *_EVALUATION_ARCHIVES),
    'history': (*_REVIEW_RECORDS, *_EVALUATION_ARCHIVES),
    'documents': tuple(_EVALUATION_ARCHIVES),
}
ORDER = ('commentary', 'sources', 'liturgy', 'history', 'documents')
OUTPUTS = {
    'commentary': ('src/index/commentary',),
    'sources': ('src/index/sources',),
    'liturgy': ('src/index/propers', 'src/index/reader-manifests.json'),
    'history': ('src/index/history',),
    'documents': ('src/index/documents',),
}
COLD_CACHE_FLAGS = ('TRIPTYCH_LIBRARY_CACHE', 'TRIPTYCH_CORPUS_CACHE',
                    'TRIPTYCH_YAML_CACHE', 'TRIPTYCH_CONTAINMENT_CACHE',
                    'TRIPTYCH_SOURCE_LIBRARY_CACHE')
_SOURCE_REPLAY = ContextVar('reader_source_replay', default=None)


def _under(path, prefix):
    return path == prefix or path.startswith(prefix + '/')


def _is_root_lock(path):
    return '/' not in path and (
        (path.startswith('requirements') and path.endswith('.txt'))
        or path.endswith(('.lock', '-lock.json'))
    )


def surface_for(path):
    return next((surface for surface, prefixes in OUTPUTS.items()
                 if any(_under(path, prefix) for prefix in prefixes)), None)


class ReaderBindings:
    """Accumulate input and output identities in canonical path order."""

    def __init__(self):
        from _corpus_index import AUTHORITIES
        self.authorities = frozenset(AUTHORITIES)
        self.common = frozenset(COMMON)
        self.sources = {}
        self.scopes = {}
        self.exact = {}
        self.outputs = {}
        self.counts = {}
        self._excluded_seen = {surface: set() for surface in ORDER}
        for surface in ORDER:
            source = hashlib.sha256()
            source.update(json.dumps(
                [SCHEMA, surface, COMMON, SURFACES[surface], SURFACE_EXCLUDES[surface]],
                separators=(',', ':'),
            ).encode())
            self.sources[surface] = source
            self.scopes[surface] = tuple(prefix + '/' for prefix in (*COMMON, *SURFACES[surface]))
            self.exact[surface] = frozenset(SURFACES[surface])

    def add(self, path, sha256, size):
        encoded = f'{path}\0{sha256}\0{size}\n'.encode()
        if path.startswith('src/index/'):
            surface = surface_for(path)
            if surface is not None:
                if surface not in self.outputs:
                    self.outputs[surface] = hashlib.sha256()
                    self.counts[surface] = 0
                self.outputs[surface].update(encoded)
                self.counts[surface] += 1
            return
        common = path in self.common or _is_root_lock(path)
        is_authority = path in self.authorities
        for surface, prefixes in self.scopes.items():
            if not (common or (is_authority and surface in AUTHORITY_SURFACES)
                    or path.startswith(prefixes) or path in self.exact[surface]):
                continue
            excludes = SURFACE_EXCLUDES[surface]
            marker = excluded_root(path, excludes) if excludes else None
            if marker is not None:
                # Key an excluded review record or evaluation archive by name
                # and kind only (mirroring `_browser_data`), never bytes.
                kind = 'directory' if marker != path else 'file'
                key = (marker, kind)
                if key not in self._excluded_seen[surface]:
                    self._excluded_seen[surface].add(key)
                    self.sources[surface].update(f'{marker}\0excluded:{kind}\n'.encode())
                continue
            self.sources[surface].update(encoded)

    def inputs(self):
        return {surface: source.hexdigest() for surface, source in self.sources.items()}

    def bindings(self, inputs):
        return {surface: {'inputs': inputs[surface], 'outputs': digest.hexdigest(),
                          'files': self.counts[surface]}
                for surface, digest in self.outputs.items()}


def _proof(root):
    from _corpus_index import _safe_read, CorpusIndexError
    try:
        raw, _ = _safe_read(root, PROOF, 16 * 1024)
        value = json.loads(raw)
        if not isinstance(value, dict) or value.get('schema') != SCHEMA or not isinstance(value.get('surfaces'), dict):
            raise ValueError('invalid proof')
        return value['surfaces']
    except (ValueError, TypeError, CorpusIndexError):
        return {}


def validate_bindings(root, expected):
    from _corpus_index import CorpusIndexError
    actual = _proof(root)
    changed = sorted(set(expected) | set(actual))
    changed = [name for name in changed if expected.get(name) != actual.get(name)]
    if changed:
        raise CorpusIndexError('stale reader derivation (' + ', '.join(changed)
                               + '); run tools/corpus-index refresh --readers')


def _tool(root, name):
    loader = SourceFileLoader('_reader_index_' + name.replace('-', '_'), str(root / 'tools' / name))
    spec = spec_from_loader(loader.name, loader)
    module = module_from_spec(spec)
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return module


@contextmanager
def _cold_caches(root):
    values = {key: '0' for key in COLD_CACHE_FLAGS}
    values['TRIPTYCH_LIBRARY_CACHE_DIR'] = str(root / '.scratch/corpus-index/library')
    previous = {key: os.environ.get(key) for key in values}
    os.environ.update(values)
    try:
        yield
    finally:
        for key, value in previous.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def build_surface(surface, root, index, *, check=False):
    """Return exact bytes through the owning producers, with no rendering copies."""
    with _cold_caches(root):
        return _build_surface(surface, root, index, check=check)


def _build_surface(surface, root, index, *, check=False):
    if surface == 'commentary':
        import _reader_commentary_products as owner
        import _reader_bibles as bibles
        return {bibles.METADATA_PATH: owner._json(bibles.build_metadata(root)),
                owner.CATALOG_PATH: owner._json(owner.build_catalog(root))}
    if surface == 'sources':
        owner = _tool(root, 'source-reader')
        library = owner.load(Namespace(strict=True))
        files = owner.reader_index_files(library, owner.corpus(library))
        replay = _SOURCE_REPLAY.get()
        if check and replay is not None:
            # History uses the same strict graph without binding fingerprints.
            # Its replay pins every manifest it uses and rechecks those bytes
            # on exit. No graph survives the paired checks or enters a cache.
            from _eucharistic_texts import replay_library
            replay.enter_context(replay_library(root, preloaded=library))
        return {'src/index/sources/' + name: body.encode('utf-8') for name, body in files.items()}
    if surface == 'liturgy':
        from _reader_products import build_reader_indexes
        return build_reader_indexes(root, index=index)
    if surface == 'history':
        import _reader_history_products as owner
        return {owner.INDEX_PATH: owner._json(owner.build_index(root), indent=1)}
    if surface == 'documents':
        import _reader_publication_products as owner
        from _corpus_index import _safe_read
        anchor = None
        if check:
            anchor = json.loads(_safe_read(root, owner.READERS)[0])['generation_commit']
        return owner.build_reader_indexes(root, generation_commit=anchor)
    raise ValueError(f'unknown reader index surface: {surface}')


def _write(root, path, data):
    from _corpus_index import _relative, CorpusIndexError, index_file_path, index_root
    path = _relative(path)
    base = index_root(root)
    target = index_file_path(root, path)
    # Authoring must not follow an index-directory or output symlink either.
    for parent in (target, *target.parents):
        if parent == base:
            break
        if parent.is_symlink():
            raise CorpusIndexError(f'unsafe reader index output: {path}')
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists() or target.read_bytes() != data:
        target.write_bytes(data)


def _surface_files(surface, root, index, *, check):
    from _corpus_index import CorpusIndexError
    files = build_surface(surface, root, index, check=check)
    if not files or any(surface_for(path) != surface or not isinstance(data, bytes)
                        for path, data in files.items()):
        raise CorpusIndexError(f'invalid {surface} reader-index producer membership')
    existing = {path for path in index.paths('src/index/') if surface_for(path) == surface}
    return files, existing


def _check_surface(surface, root, index):
    from _corpus_index import CorpusIndexError, _safe_read
    files, existing = _surface_files(surface, root, index, check=True)
    if existing != set(files):
        raise CorpusIndexError(f'stale {surface} reader index membership')
    for path, data in files.items():
        if _safe_read(root, path)[0] != data:
            raise CorpusIndexError(f'stale {surface} reader index: {path}')


def _has_dynamic_exception(exc):
    seen = set()
    cur = exc
    while cur is not None and id(cur) not in seen:
        seen.add(id(cur))
        mod = type(cur).__module__
        if mod != 'builtins':
            if mod.startswith('_reader_index_') or PathFinder.find_spec(mod) is None:
                return True
        cur = cur.__cause__ if cur.__cause__ is not None else cur.__context__
    return False


def _check_groups(order):
    paired = 'sources' in order and 'history' in order
    return [('sources', 'history') if paired and name == 'sources' else (name,)
            for name in order if not paired or name != 'history']


def _check_group(group, root, index):
    if len(group) == 1:
        return _check_surface(group[0], root, index)
    with ExitStack() as replay:
        token = _SOURCE_REPLAY.set(replay)
        try:
            for surface in group:
                _check_surface(surface, root, index)
        finally:
            _SOURCE_REPLAY.reset(token)


def _check_worker(group, root, identity):
    from _corpus_index import CorpusIndex, CorpusIndexError
    index = CorpusIndex(root, _bind=False)
    if index.identity != identity:
        raise CorpusIndexError('corpus index changed during reader verification')
    try:
        _check_group(group, root, index)
    except CorpusIndexError as exc:
        if _has_dynamic_exception(exc):
            raise CorpusIndexError(str(exc)) from None
        raise
    except Exception as exc:
        # Exceptions defined inside dynamically loaded tools (e.g.
        # _reader_index_source_reader) cannot be unpickled by the parent
        # process across a spawn pool, which otherwise masks the real failure
        # behind BrokenProcessPool / ModuleNotFoundError.
        if _has_dynamic_exception(exc):
            raise CorpusIndexError(f'{"/".join(group)} reader check failed: {exc}') from None
        raise


def _check_all(root, jobs):
    from _corpus_index import CorpusIndex, _refresh_unlocked
    identity = CorpusIndex(root).identity
    if jobs == 1:
        for group in _check_groups(ORDER):
            # Drop the group's verified parse and shard caches on return.
            _check_worker(group, root, identity)
        report = _refresh_unlocked(root, check=True, expected_identity=identity)
    else:
        # Submit heaviest surfaces first and overlap the read-only full corpus
        # hash/parse check beside the surface workers, still surfacing any
        # surface mismatch before accepting the report.
        from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
        from multiprocessing import get_context
        priority = {'documents': 0, 'commentary': 1, 'sources': 2, 'history': 3, 'liturgy': 4}
        scheduled = _check_groups(sorted(ORDER, key=lambda name: priority.get(name, 99)))
        # A fresh interpreter needs no fork-server socket in the caller's TMPDIR.
        with (ProcessPoolExecutor(max_workers=min(jobs, len(scheduled)), mp_context=get_context('spawn')) as pool,
              ThreadPoolExecutor(max_workers=1) as full_check):
            # Python 3.13+ reads PYTHON_CPU_COUNT at interpreter startup.
            # Spawn workers before starting the independent full-check thread.
            previous = os.environ.get('PYTHON_CPU_COUNT')
            try:
                os.environ['PYTHON_CPU_COUNT'] = '1'
                checks = [pool.submit(_check_worker, group, root, identity) for group in scheduled]
            finally:
                if previous is None:
                    os.environ.pop('PYTHON_CPU_COUNT', None)
                else:
                    os.environ['PYTHON_CPU_COUNT'] = previous
            refresh_future = full_check.submit(_refresh_unlocked, root, check=True, expected_identity=identity)
            for check in checks:
                check.result()
            report = refresh_future.result()
    return {**report, 'reader_surfaces': list(ORDER), 'reader_reused': []}


def _refresh_surface(surface, root, index, inputs):
    """Expose only the new reader rows to subsequent producers in this pass."""
    from _corpus_index import _sha, index_file_path
    files, existing = _surface_files(surface, root, index, check=False)
    changed = ReaderBindings()
    for path in sorted(files):
        data = files[path]
        _write(root, path, data)
        digest = _sha(data)
        changed.add(path, digest, len(data))
        index._reader_updates[path] = (path, digest, len(data))
    for path in existing - set(files):
        index_file_path(root, path).unlink(missing_ok=True)
        index._reader_updates[path] = None
    return changed.bindings(inputs)[surface]


def maintain(root, *, full=False, check=False, jobs=1, allow_dirty_documents=False):
    """Replay every read-only check, or refresh changed surfaces in dependency order."""
    from _corpus_index import CorpusIndex, _generate, _refresh_unlocked, _json, index_file_path
    if check:
        return _check_all(root, jobs)
    snapshot, _ = _generate(root, full=full, validate_readers=False)
    manifest = json.loads(snapshot['index.json'])
    prior = _proof(root)
    expected = manifest['readers']
    inputs = manifest['reader_inputs']
    selected = [surface for surface in ORDER if full or prior.get(surface) != expected.get(surface)
                or surface not in expected]
    updates = {}
    refreshed = []
    for surface in selected:
        # Only changed addresses cross stages. No parsed publication, calendar
        # or shard cache should survive its producer.
        index = CorpusIndex(root, _bind=False, _snapshot=snapshot)
        index._reader_updates = updates
        try:
            expected[surface] = _refresh_surface(surface, root, index, inputs)
            refreshed.append(surface)
        except ValueError as error:
            if (allow_dirty_documents and surface == 'documents'
                    and 'requires committed runtime inputs' in str(error)):
                # On an uncommitted working tree, keep Lectern's other surfaces
                # available while leaving publication discovery absent until
                # runtime inputs are committed.
                for path in list(index.paths('src/index/')):
                    if surface_for(path) == 'documents':
                        index_file_path(root, path).unlink(missing_ok=True)
                        updates[path] = None
                expected.pop('documents', None)
            else:
                raise
        finally:
            del index
    # Commit to the producer bytes. A final, independent scan must match both
    # the original canonical inputs and these exact reader outputs. No need to
    # rederive the entire corpus between two reader updates.
    del snapshot, updates
    _write(root, PROOF, _json({'schema': SCHEMA, 'surfaces': expected}))
    report = _refresh_unlocked(root, full=full, expected_reader_inputs=inputs)
    return {**report, 'reader_surfaces': refreshed, 'reader_reused': [name for name in ORDER if name not in selected]}
