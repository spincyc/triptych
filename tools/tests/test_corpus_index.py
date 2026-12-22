"""Thin-index correctness, incremental work and fail-closed reader regressions."""
from contextlib import contextmanager
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import _corpus_index as corpus
import _reader_index as readers


class CorpusIndexTests(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / '.scratch/corpus-index'
        scratch.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.git('init', '-q')
        self.work = 'src/sources/works/author/a-different-path/work.toml'
        self.payload = 'src/sources/works/author/a-different-path/editions/one/artifacts/text/body.txt'
        self.put(self.work, 'schema=1\nrecord_type="work"\nid="work.permanent-identity"\ntitle="Never duplicate this prose"\n')
        self.put(self.payload, 'Original whole source\n')
        self.put('src/sources/corpora/collection.toml', 'schema=1\nrecord_type="corpus"\nid="corpus.stable"\nmembers=[]\n')
        self.put('scripts/example.py', 'print("example")\n')
        self.put('.gitignore', '.scratch/\n')
        self.git('add', '.')
        self.git('-c', 'user.name=Index Test', '-c', 'user.email=index@example.invalid', 'commit', '-qm', 'fixture')
        corpus.refresh(self.root)

    def git(self, *args):
        return subprocess.run(['git', '-C', str(self.root), *args], check=True, capture_output=True).stdout

    def put(self, path, text):
        destination = self.root / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text, encoding='utf-8')

    def test_ids_come_from_records_and_prose_is_not_copied(self):
        index = corpus.CorpusIndex(self.root)
        self.assertEqual(index.record_path('work.permanent-identity'), self.work)
        self.assertEqual(index.record_id_for_path(self.work), 'work.permanent-identity')
        self.assertEqual(index.record_kind('corpus.stable'), 'corpus')
        self.assertEqual(index.records('corpus'), ('corpus.stable',))
        self.assertEqual(index.record('work.permanent-identity')['title'], 'Never duplicate this prose')
        self.assertEqual(index.read(self.payload), b'Original whole source\n')
        for file in (corpus.index_root(self.root) / 'corpus').rglob('*'):
            if file.is_file():
                self.assertNotIn(b'Never duplicate', file.read_bytes())
                self.assertNotIn(b'Original whole source', file.read_bytes())
        with self.assertRaises(KeyError):
            index.record('work.missing')

    def test_startup_does_not_read_clean_source_bodies(self):
        original = corpus._safe_read
        accessed = []
        def observe(root, relative, limit=None):
            accessed.append(relative)
            return original(root, relative, limit)
        with patch.object(corpus, '_safe_read', side_effect=observe):
            index = corpus.CorpusIndex(self.root)
        self.assertEqual(accessed, [corpus.INDEX + '/index.json'])
        with patch.object(Path, 'rglob', side_effect=AssertionError('walk')):
            self.assertEqual(index.paths(prefix='scripts/', suffix='.py'), ('scripts/example.py',))

    def test_membership_ignores_body_edits_but_binds_paths_ids_and_joins(self):
        before = corpus.CorpusIndex(self.root).membership_identity
        self.put(self.payload, 'Different length and content, same canonical path\n')
        corpus.refresh(self.root)
        self.assertEqual(corpus.CorpusIndex(self.root).membership_identity, before)
        self.put('src/added.txt', 'A new discovery candidate\n')
        corpus.refresh(self.root)
        added = corpus.CorpusIndex(self.root).membership_identity
        self.assertNotEqual(added, before)
        (self.root / 'src/added.txt').unlink()
        corpus.refresh(self.root)
        self.assertEqual(corpus.CorpusIndex(self.root).membership_identity, before)
        self.put(self.work, (self.root / self.work).read_text().replace('work.permanent-identity', 'work.changed-identity'))
        corpus.refresh(self.root)
        changed_id = corpus.CorpusIndex(self.root).membership_identity
        self.assertNotEqual(changed_id, before)
        edition = 'src/sources/works/author/a-different-path/editions/one/edition.toml'
        self.put(edition, 'schema=1\nrecord_type="edition"\nid="edition.stable"\nwork_id="work.changed-identity"\n')
        corpus.refresh(self.root)
        previous_join = corpus.CorpusIndex(self.root).membership_identity
        self.put(edition, (self.root / edition).read_text().replace('work.changed-identity', 'work.other-parent'))
        corpus.refresh(self.root)
        self.assertNotEqual(corpus.CorpusIndex(self.root).membership_identity, previous_join)

    def test_reader_cancellation_stops_before_any_canonical_open(self):
        index = corpus.CorpusIndex(self.root)
        index._reader_cancelled = threading.Event()
        index._reader_cancelled.set()
        with patch.object(corpus, '_safe_read', side_effect=AssertionError('opened after cancellation')):
            for operation in (lambda: index.read(self.payload), lambda: index.metadata(self.payload),
                              lambda: index.paths('src/'), lambda: index.record('work.permanent-identity')):
                with self.assertRaisesRegex(corpus.CorpusIndexError, '^reading was cancelled$'):
                    operation()

    def test_deterministic_refresh_and_independent_full_check(self):
        index_dir = corpus.index_root(self.root) / 'corpus'
        before = {p.relative_to(index_dir): p.read_bytes()
                  for p in index_dir.rglob('*') if p.is_file()}
        report = corpus.refresh(self.root)
        self.assertEqual(report['parsed'], 0)
        self.assertEqual(report['hashed'], 0)
        self.assertEqual(report['reused'], 4)
        corpus.refresh(self.root, check=True)
        self.assertEqual(before, {p.relative_to(index_dir): p.read_bytes()
                                 for p in index_dir.rglob('*') if p.is_file()})
        self.put(self.work, (self.root / self.work).read_text().replace('Never duplicate', 'Changed'))
        report = corpus.refresh(self.root)
        self.assertEqual(report['parsed'], 1)
        self.assertEqual(report['hashed'], 1)
        corpus.refresh(self.root, check=True)
        repeated = corpus.refresh(self.root)
        self.assertEqual(repeated['parsed'], 0)
        self.assertEqual(repeated['reused'], 4)

    def test_dirty_and_committed_change_add_delete_refuse_stale_index(self):
        for operation in ('edit', 'add', 'delete'):
            with self.subTest(operation=operation):
                if operation == 'edit':
                    self.put(self.payload, 'Changed whole source\n')
                elif operation == 'add':
                    self.put('src/new.txt', 'Added\n')
                else:
                    (self.root / self.payload).unlink()
                with self.assertRaisesRegex(corpus.CorpusIndexError, 'stale corpus index'):
                    corpus.CorpusIndex(self.root)
                self.git('add', 'src')
                with self.assertRaisesRegex(corpus.CorpusIndexError, 'stale corpus index'):
                    corpus.CorpusIndex(self.root)
                corpus.refresh(self.root)
                corpus.CorpusIndex(self.root)

    def test_concurrent_git_queries_still_refuse_a_tree_without_git(self):
        (self.root / '.git').rename(self.root / 'not-git')
        # The fixture lives inside this checkout; stop Git from finding it.
        with (patch.dict(os.environ, {'GIT_CEILING_DIRECTORIES': str(self.root.parent)}),
              self.assertRaisesRegex(corpus.CorpusIndexError, 'requires a Git checkout')):
            corpus.CorpusIndex(self.root)

    def test_each_read_checks_same_size_body_even_restored_mtime(self):
        index = corpus.CorpusIndex(self.root)
        path = self.root / self.payload
        prior = path.stat()
        data = path.read_bytes()
        path.write_bytes(b'X' + data[1:])
        os.utime(path, ns=(prior.st_atime_ns, prior.st_mtime_ns))
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'stale corpus input'):
            index.read(self.payload)

    def test_symlink_escape_and_traversal_rejected(self):
        index = corpus.CorpusIndex(self.root)
        for path in ('../outside', '/etc/passwd', 'src/../other', 'src//other'):
            with self.assertRaises(corpus.CorpusIndexError):
                index.read(path)
        (self.root / self.payload).unlink()
        (self.root / self.payload).symlink_to('/etc/passwd')
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'unsafe corpus input'):
            index.read(self.payload)

    def test_verified_opens_and_dependencies(self):
        index = corpus.CorpusIndex(self.root)
        self.put('unindexed.txt', 'not admitted')
        with index.verified_reads() as dependencies:
            self.assertEqual((self.root / self.payload).read_text(), 'Original whole source\n')
            with open(self.root / self.payload, 'rb') as handle:
                self.assertEqual(handle.read(8), b'Original')
        self.assertEqual(dependencies, {self.payload: corpus._sha(b'Original whole source\n')})
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'unindexed'):
            with index.verified_reads():
                with self.assertRaisesRegex(corpus.CorpusIndexError, 'unindexed'):
                    (self.root / 'unindexed.txt').read_text()
        self.assertEqual((self.root / 'unindexed.txt').read_text(), 'not admitted')

    def test_nested_context_metadata_and_read_only_streams(self):
        index = corpus.CorpusIndex(self.root)
        with index.verified_reads() as outer:
            with index.verified_reads() as inner:
                self.assertIs(outer, inner)
                index.metadata(self.work)
                with open(self.root / self.payload, 'rb') as source:
                    self.assertFalse(source.writable())
                    with self.assertRaises(io.UnsupportedOperation):
                        source.write(b'bad')
        self.assertEqual(set(outer), {self.work, self.payload})
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'read-only'):
            with index.verified_reads():
                open(self.root / self.payload, 'r+')

    def test_discovery_uses_index_including_missing_files(self):
        index = corpus.CorpusIndex(self.root)
        (self.root / self.payload).unlink()
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'missing or unsafe'):
            with index.verified_reads():
                self.assertTrue((self.root / self.payload).exists())
                self.assertTrue((self.root / self.payload).is_file())
                self.assertTrue((self.root / self.payload).parent.is_dir())
                self.assertEqual(list((self.root / 'src/sources/works').glob('*/*/work.toml')),
                                 [self.root / self.work])
                self.assertEqual(list((self.root / 'src').rglob('body.txt')), [self.root / self.payload])
                (self.root / self.payload).read_bytes()
        self.assertFalse((self.root / self.payload).exists())

    def test_integrity_failure_cannot_be_swallowed_into_a_projection(self):
        index = corpus.CorpusIndex(self.root)
        self.put(self.payload, 'Changed under an active reader')
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'stale corpus input'):
            with index.verified_reads():
                try:
                    index.read(self.payload)
                except ValueError:
                    pass  # Existing producers sometimes convert validation errors to data.

    def test_nested_integrity_poison_propagates_and_domain_errors_remain_normal(self):
        index = corpus.CorpusIndex(self.root)
        with index.verified_reads():
            try:
                raise ValueError('an ordinary domain refusal')
            except ValueError:
                pass
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'unindexed'):
            with index.verified_reads():
                try:
                    with index.verified_reads():
                        try:
                            index.read('src/unindexed.txt')
                        except ValueError:
                            pass
                except ValueError:
                    pass

    def test_preexisting_shard_failure_is_poisoned_during_metadata_lookup(self):
        index = corpus.CorpusIndex(self.root)
        failure = corpus.CorpusIndexError('corrupt metadata')
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'corrupt metadata'):
            with index.verified_reads():
                with patch.object(corpus, '_safe_read', side_effect=failure):
                    try:
                        index.metadata(self.payload)
                    except ValueError:
                        pass

    def test_corrupt_shard_and_duplicate_id_fail(self):
        index = corpus.CorpusIndex(self.root)
        shard = corpus.index_root(self.root) / 'corpus' / corpus._path_shard(self.payload)
        shard.write_bytes(shard.read_bytes() + b'[]\n')
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'corrupt'):
            index.read(self.payload)
        self.put('src/sources/works/author/second/work.toml', (self.root / self.work).read_text())
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'duplicate'):
            corpus.refresh(self.root, full=True)

    def _surface(self, surface, root, index, *, check=False):
        prefix = readers.OUTPUTS[surface][0]
        return {prefix + '/fixture.json': json.dumps({
            'surface': surface, 'source': corpus._sha((root / self.work).read_bytes())
        }).encode()}

    def test_surface_maintenance_disables_stat_caches_and_restores_environment(self):
        def cold(surface, root, index, *, check=False):
            self.assertTrue(all(os.environ.get(key) == '0' for key in readers.COLD_CACHE_FLAGS))
            self.assertEqual(os.environ['TRIPTYCH_LIBRARY_CACHE_DIR'],
                             str(self.root / '.scratch/corpus-index/library'))
            return {'src/index/sources/fixture.json': b'{}'}
        with patch.dict(os.environ, {'TRIPTYCH_LIBRARY_CACHE': '1', 'TRIPTYCH_LIBRARY_CACHE_DIR': 'old-cache'}):
            with patch.object(readers, '_build_surface', side_effect=cold):
                readers.build_surface('sources', self.root, None, check=True)
            self.assertEqual(os.environ['TRIPTYCH_LIBRARY_CACHE'], '1')
            self.assertEqual(os.environ['TRIPTYCH_LIBRARY_CACHE_DIR'], 'old-cache')

    def test_reader_orchestration_skips_unchanged_and_full_check_replays(self):
        with patch.object(readers, 'build_surface', side_effect=self._surface) as builder:
            initial = corpus.refresh(self.root, readers=True)
            self.assertEqual(initial['reader_surfaces'], list(readers.ORDER))
            self.assertEqual(builder.call_count, len(readers.ORDER))
            index = corpus.CorpusIndex(self.root)
            with index.verified_reads() as dependencies:
                self.assertEqual(json.loads(index.read('src/index/commentary/fixture.json'))['surface'], 'commentary')
            self.assertEqual(set(dependencies), {'src/index/commentary/fixture.json'})
            builder.reset_mock()
            warm = corpus.refresh(self.root, readers=True)
            self.assertEqual(warm['reader_surfaces'], [])
            builder.assert_not_called()
            corpus.refresh(self.root, readers=True, check=True)
            self.assertEqual(builder.call_count, len(readers.ORDER))

    def test_reader_refresh_uses_two_scans_and_exposes_new_membership_to_later_surfaces(self):
        previous = 'src/index/commentary/fixture.json'
        replacement = 'src/index/commentary/other.json'
        with patch.object(readers, 'build_surface', side_effect=self._surface):
            corpus.refresh(self.root, readers=True)

        def staged(surface, root, index, *, check=False):
            if surface == 'commentary':
                return {replacement: b'{"name":"replacement"}'}
            self.assertEqual(index.paths('src/index/commentary/', '.json'), (replacement,))
            self.assertEqual(index.read(replacement), b'{"name":"replacement"}')
            with self.assertRaises(KeyError):
                index.metadata(previous)
            return self._surface(surface, root, index, check=check)

        with (patch.object(readers, 'build_surface', side_effect=staged),
              patch.object(corpus, '_generate', wraps=corpus._generate) as scans):
            corpus.refresh(self.root, readers=True, full=True)
            self.assertEqual(scans.call_count, 2)
            corpus.refresh(self.root, readers=True, check=True)

    def test_reader_refresh_rejects_output_changed_by_a_later_producer(self):
        def racing(surface, root, index, *, check=False):
            if surface == 'documents':
                target = corpus.index_file_path(self.root, 'src/index/commentary/fixture.json')
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text('{"tampered":true}', encoding='utf-8')
            return self._surface(surface, root, index, check=check)
        with (patch.object(readers, 'build_surface', side_effect=racing),
              self.assertRaisesRegex(corpus.CorpusIndexError, 'stale reader derivation')):
            corpus.refresh(self.root, readers=True)

    def test_bounded_parallel_batches_equal_incremental_bytes_with_dirty_inputs(self):
        for number in range(256):
            self.put(f'scripts/extra_{number:03d}.py', f'value = {number}\n')
        self.git('add', 'scripts')
        self.put(self.work, (self.root / self.work).read_text().replace('Never', 'Do not'))
        self.put('src/added.txt', 'untracked input')
        incremental, _ = corpus._generate(self.root)
        with (patch.object(corpus, '_HASH_BATCH', 31),
              patch.object(corpus, '_parallel_hash_and_parse', wraps=corpus._parallel_hash_and_parse) as batches):
            fresh, report = corpus._generate(self.root, full=True)
        self.assertEqual(incremental, fresh)
        self.assertEqual(report['hashed'], report['files'])
        self.assertEqual(report['parsed'], report['records'])
        self.assertGreater(batches.call_count, 1)
        self.assertTrue(all(len(call.args[1]) <= 31 for call in batches.call_args_list))
        self.assertNotIn(self.work, [path for call in batches.call_args_list for path in call.args[1]])

    def test_parallel_check_replays_content_and_membership_in_worker(self):
        self.put('tools/source-reader', """from pathlib import Path
import os
def load(args):
    assert args.strict
    if os.getenv('READER_TEST_WORKER') and hasattr(os, 'process_cpu_count'):
        assert os.process_cpu_count() == os.cpu_count() == 1
def corpus(loaded):
    return []
def reader_index_files(loaded, works):
    trigger = Path(__file__).resolve().parents[1] / '.scratch/injected-result'
    value = trigger.read_text() if trigger.exists() else '{}'
    return {'other.json': '{}'} if value == 'membership' else {'fixture.json': value}
""")
        scratch = self.root / '.scratch' / ('long-workspace-name-' * 6)
        scratch.mkdir(parents=True)
        with (patch.object(readers, 'ORDER', ('sources',)),
              patch.dict(os.environ, TMPDIR=str(scratch)),
              patch.object(tempfile, 'tempdir', str(scratch))):
            corpus.refresh(self.root, readers=True)
            with patch.dict(os.environ, PYTHON_CPU_COUNT='8', READER_TEST_WORKER='1'):
                report = corpus.refresh(self.root, readers=True, check=True, jobs=2)
                self.assertEqual(os.environ['PYTHON_CPU_COUNT'], '8')
            self.assertEqual(report['reader_surfaces'], ['sources'])
            self.assertEqual(report['hashed'], report['files'])
            self.assertEqual(report['parsed'], report['records'])
            for value, message in [('changed', 'stale sources reader index:'),
                                   ('membership', 'stale sources reader index membership')]:
                with self.subTest(value=value):
                    self.put('.scratch/injected-result', value)
                    with self.assertRaisesRegex(corpus.CorpusIndexError, message):
                        corpus.refresh(self.root, readers=True, check=True, jobs=2)

    def test_paired_checks_share_only_the_fresh_graph_and_recheck_history_inputs(self):
        import _eucharistic_texts as texts
        import _reader_history_products as history
        import tomllib
        record = SimpleNamespace(path=self.root / self.work)
        original = record.path.read_bytes()
        record.data = tomllib.loads(original.decode())
        graph = SimpleNamespace(root=self.root, errors=[])
        reader = SimpleNamespace(corpus=lambda library: [], reader_index_files=lambda *_: {'fixture.json': '{}'})
        def load(args):
            self.assertTrue(args.strict)
            self.assertEqual(os.environ['TRIPTYCH_LIBRARY_CACHE'], '0')
            return graph
        reader.load = load
        def history_check(root):
            self.assertIs(texts._load_library(root), graph)
            texts._REPLAY_GRAPH.get().pin(record, original)
            record.path.write_bytes(original.replace(b'Never', b'Later'))
            return {}
        def check(surface, root, index):
            readers.build_surface(surface, root, index, check=True)
        group, = readers._check_groups(('sources', 'history'))
        with (patch.object(readers, '_tool', return_value=reader),
              patch.object(readers, '_check_surface', side_effect=check),
              patch.object(history, 'build_index', side_effect=history_check),
              patch.object(texts, '_library_module') as library):
            with self.assertRaisesRegex(texts.AdapterError, 'manifest changed'):
                readers._check_group(group, self.root, None)
            library.return_value.load_library.assert_not_called()
        self.assertIsNone(texts._REPLAY_GRAPH.get())
        self.assertIsNone(readers._SOURCE_REPLAY.get())

    def test_full_index_check_parses_the_bytes_it_just_hashed(self):
        original = corpus._safe_read
        with patch.object(corpus, '_safe_read', wraps=original) as reads:
            report = corpus.refresh(self.root, check=True)
        self.assertEqual(report['parsed'], 2)
        self.assertEqual(sum(call.args[1] == self.work for call in reads.call_args_list), 1)

    def test_generic_refresh_cannot_bless_stale_reader_derivation(self):
        with patch.object(readers, 'build_surface', side_effect=self._surface):
            corpus.refresh(self.root, readers=True)
            self.put(self.work, (self.root / self.work).read_text().replace('Never duplicate', 'Changed'))
            with self.assertRaisesRegex(corpus.CorpusIndexError, 'stale reader derivation'):
                corpus.refresh(self.root)
            corpus.refresh(self.root, readers=True)
            corpus.CorpusIndex(self.root).read('src/index/sources/fixture.json')
            corpus.index_file_path(self.root, 'src/index/sources/fixture.json').write_text('{}', encoding='utf-8')
            with self.assertRaisesRegex(corpus.CorpusIndexError, 'stale reader derivation'):
                corpus.refresh(self.root)

    def test_generic_refresh_refuses_removal_of_all_reader_metadata(self):
        with patch.object(readers, 'build_surface', side_effect=self._surface):
            corpus.refresh(self.root, readers=True)
        for surface in readers.ORDER:
            for file in corpus.index_file_path(self.root, readers.OUTPUTS[surface][0]).rglob('*.json'):
                file.unlink()
        with self.assertRaisesRegex(corpus.CorpusIndexError, 'stale reader derivation'):
            corpus.refresh(self.root)

    def test_unread_guidance_edit_needs_no_reader_rebuild(self):
        with patch.object(readers, 'build_surface', side_effect=self._surface) as builder:
            corpus.refresh(self.root, readers=True)
            self.put('guidance/unread.md', 'Editorial clarification')
            builder.reset_mock()
            corpus.refresh(self.root)
            corpus.refresh(self.root, readers=True)
            builder.assert_not_called()

    def test_narrowed_reader_scopes_and_exclusions_avoid_false_invalidation(self):
        self.put('LICENSE', 'MIT v1\n')
        self.put('src/sources/inventories/publications-v1.toml', 'v = 1\n')
        self.put('src/gpt/leaf/evaluations/run.json', '{"v":1}\n')
        self.put('src/sources/calendars/roman-1962/propers.yaml', 'v: 1\n')
        self.git('add', 'LICENSE', 'src')
        with patch.object(readers, 'build_surface', side_effect=self._surface) as builder:
            corpus.refresh(self.root, readers=True)
            builder.reset_mock()
            # Root non-lock file, review record bytes, and evaluation archive bytes stale nothing.
            self.put('LICENSE', 'MIT v2\n')
            self.put('src/sources/inventories/publications-v1.toml', 'v = 2\n')
            self.put('src/gpt/leaf/evaluations/run.json', '{"v":2}\n')
            corpus.refresh(self.root)
            result = corpus.refresh(self.root, readers=True)
            self.assertEqual(result['reader_surfaces'], [])
            builder.assert_not_called()
            # Unrelated source work stales commentary/sources/liturgy/history, never documents.
            self.put(self.work, (self.root / self.work).read_text().replace('Never duplicate', 'Revised'))
            result = corpus.refresh(self.root, readers=True)
            self.assertNotIn('documents', result['reader_surfaces'])
            self.assertIn('commentary', result['reader_surfaces'])
            # Calendar edit stales documents/liturgy/sources/history, never commentary.
            builder.reset_mock()
            self.put('src/sources/calendars/roman-1962/propers.yaml', 'v: 2\n')
            result = corpus.refresh(self.root, readers=True)
            self.assertNotIn('commentary', result['reader_surfaces'])
            self.assertIn('documents', result['reader_surfaces'])
            # Root dependency lock still stales all five surfaces.
            builder.reset_mock()
            self.put('requirements-tools.txt', 'PyYAML==6.0.3\n')
            result = corpus.refresh(self.root, readers=True)
            self.assertEqual(set(result['reader_surfaces']), set(readers.ORDER))

    def test_catena_model_change_invalidates_discovery_counts(self):
        model = 'src/web/browser/catena/catena-model.js'
        self.put(model, 'module.exports = {chapterTally: () => 1};')
        with patch.object(readers, 'build_surface', side_effect=self._surface) as builder:
            corpus.refresh(self.root, readers=True)
            self.put(model, 'module.exports = {chapterTally: () => 2};')
            with self.assertRaisesRegex(corpus.CorpusIndexError, 'stale reader derivation'):
                corpus.refresh(self.root)
            builder.reset_mock()
            result = corpus.refresh(self.root, readers=True)
            self.assertIn('commentary', result['reader_surfaces'])
            self.assertIn('commentary', [call.args[0] for call in builder.call_args_list])

    def test_change_during_reader_generation_is_refused(self):
        count = 0
        def racing(surface, root, index, *, check=False):
            nonlocal count
            result = self._surface(surface, root, index, check=check)
            count += 1
            if count == 1:
                self.put(self.work, (self.root / self.work).read_text().replace('Never duplicate', 'Changed'))
            return result
        with patch.object(readers, 'build_surface', side_effect=racing):
            with self.assertRaisesRegex(corpus.CorpusIndexError, 'changed during reader derivation'):
                corpus.refresh(self.root, readers=True)

    def test_session_derivation_reuse_replays_and_reverifies_its_inputs(self):
        index = corpus.CorpusIndex(self.root)
        runs = []

        def derive():
            runs.append(1)
            return {'text': [(self.root / self.payload).read_text()]}

        key = ('test', self.payload)
        with corpus.session_derivations({}):
            with index.verified_reads() as first:
                value = corpus.session_derived(key, derive)
            value['text'].append('caller mutation')
            with index.verified_reads() as second:
                again = corpus.session_derived(key, derive)
            self.assertEqual(runs, [1])
            self.assertEqual(again, {'text': ['Original whole source\n']})
            self.assertIn(self.payload, second)
            self.assertEqual(second, first)
            self.put(self.payload, 'Changed after the first derivation\n')
            with self.assertRaisesRegex(corpus.CorpusIndexError, 'stale corpus input'):
                with index.verified_reads():
                    corpus.session_derived(key, derive)
        self.assertEqual(runs, [1])

    def test_session_derivation_is_inert_outside_a_reader_session_and_keeps_no_failure(self):
        index = corpus.CorpusIndex(self.root)
        runs = []
        with index.verified_reads():
            corpus.session_derived('key', lambda: runs.append(1))
            corpus.session_derived('key', lambda: runs.append(1))
        with corpus.session_derivations({}):
            corpus.session_derived('key', lambda: runs.append(1))
            corpus.session_derived('key', lambda: runs.append(1))
        self.assertEqual(len(runs), 4)

        def fail():
            runs.append(1)
            raise ValueError('controlled failure')

        with corpus.session_derivations({}), index.verified_reads():
            for _ in range(2):
                with self.assertRaisesRegex(ValueError, 'controlled failure'):
                    corpus.session_derived('failing', fail)
        self.assertEqual(len(runs), 6)

    def test_dir_stat_cache_detects_untracked_add_delete_subdir_and_gitignore(self):
        with patch.object(corpus, '_DIR_CACHE_MIN_ENTRIES', 1):
            # Populate the disposable dir-stat cache via a real _git_state call.
            first = corpus._git_state(self.root)
            cache_file = self.root / '.scratch/corpus-index/dir-stat-v1.json'
            self.assertTrue(cache_file.is_file())
            # Advance saved_ns past the racy-git window so fresh fixture dirs
            # exercise the cached directory check deterministically.
            raw = json.loads(cache_file.read_text(encoding='utf-8'))
            raw['saved_ns'] = raw['saved_ns'] + 10_000_000_000
            cache_file.write_text(json.dumps(raw), encoding='utf-8')
            # Warm hit must equal cold state without calling git ls-files --others.
            with patch.object(corpus, '_git', wraps=corpus._git) as git_mock:
                warm = corpus._git_state(self.root)
            self.assertEqual(warm, first)
            self.assertFalse(any('--others' in call.args for call in git_mock.call_args_list))

            # Adding an untracked file in a covered directory must be detected.
            stray = self.root / 'src/sources/stray-untracked.txt'
            stray.write_text('stray\n', encoding='utf-8')
            with_stray = corpus._git_state(self.root)
            self.assertIn('src/sources/stray-untracked.txt', with_stray[1])

            # Removing the stray file must clear it.
            stray.unlink()
            cleared = corpus._git_state(self.root)
            self.assertEqual(cleared, first)

            # Adding a nested subdirectory with a covered file must be detected.
            nested = self.root / 'src/sources/new-sub/nested.txt'
            nested.parent.mkdir(parents=True, exist_ok=True)
            nested.write_text('nested\n', encoding='utf-8')
            with_nested = corpus._git_state(self.root)
            self.assertIn('src/sources/new-sub/nested.txt', with_nested[1])
            nested.unlink()
            nested.parent.rmdir()

            # Modifying .gitignore invalidates the cache and refreshes ignore rules.
            self.put('.gitignore', '.scratch/\nsrc/sources/ignored-by-rule.txt\n')
            ignored_file = self.root / 'src/sources/ignored-by-rule.txt'
            ignored_file.write_text('ignored\n', encoding='utf-8')
            after_ignore = corpus._git_state(self.root)
            self.assertNotIn('src/sources/ignored-by-rule.txt', after_ignore[1])
            ignored_file.unlink()

    def test_adaptive_path_sharding_keeps_small_groups_single_and_splits_large_groups(self):
        for i in range(12):
            self.put(f'scripts/extra_{i:02d}.py', f'x = {i}\n')
        corpus.refresh(self.root)
        small = corpus.CorpusIndex(self.root)
        self.assertEqual(len(small._groups['scripts']), 1)
        self.assertEqual(small.read('scripts/extra_07.py'), b'x = 7\n')
        with patch.object(corpus, '_PATH_SHARD_SPLIT_THRESHOLD', 4):
            corpus.refresh(self.root, full=True)
            split = corpus.CorpusIndex(self.root)
            self.assertGreater(len(split._groups['scripts']), 1)
            self.assertEqual(split.read('scripts/extra_07.py'), b'x = 7\n')
            self.assertEqual(len(split.paths(prefix='scripts/', suffix='.py')), 13)
            corpus.refresh(self.root, check=True)

    def test_reader_check_worker_surfaces_dynamic_tool_exception_cleanly(self):
        # A dynamically loaded tool module (like _reader_index_source_reader)
        # raising a module-local exception inside a spawned worker must reach
        # the parent as CorpusIndexError instead of BrokenProcessPool.
        self.put('tools/source-reader', """from pathlib import Path
class SourceReaderFailure(Exception):
    pass
def load(args):
    trigger = Path(__file__).resolve().parents[1] / '.scratch/fail-load'
    if trigger.exists():
        raise SourceReaderFailure('missing tracked artifact payload')
def corpus(loaded):
    return []
def reader_index_files(loaded, works):
    return {'fixture.json': '{}'}
""")
        with patch.object(readers, 'ORDER', ('sources',)):
            corpus.refresh(self.root, readers=True)
            self.put('.scratch/fail-load', '1')
            with self.assertRaisesRegex(corpus.CorpusIndexError, 'sources reader check failed: missing tracked artifact payload'):
                corpus.refresh(self.root, readers=True, check=True, jobs=2)

    def test_local_index_lives_outside_git_honors_env_override_and_refreshes_lazily(self):
        self.assertFalse((self.root / 'src/index').exists())
        self.assertTrue((self.root / 'build/corpus-index/corpus/index.json').is_file())
        custom = self.root / '.scratch/custom-index'
        with (patch.dict(os.environ, {corpus.INDEX_ENV: str(custom)}),
              patch.object(readers, 'build_surface', side_effect=self._surface) as builder):
            index = corpus.ensure_current(self.root, readers=True)
            self.assertTrue((custom / 'corpus/index.json').is_file())
            self.assertEqual(builder.call_count, len(readers.ORDER))
            self.assertEqual(json.loads(index.read('src/index/commentary/fixture.json'))['surface'], 'commentary')
            builder.reset_mock()
            # Warm ensure_current reuses the current local index without rebuilding.
            corpus.ensure_current(self.root, readers=True)
            builder.assert_not_called()
            # Editing a source causes lazy ensure_current to refresh incrementally.
            self.put(self.payload, 'Lazily refreshed source\n')
            refreshed = corpus.ensure_current(self.root, readers=True)
            self.assertEqual(refreshed.read(self.payload), b'Lazily refreshed source\n')


if __name__ == '__main__':
    unittest.main()
