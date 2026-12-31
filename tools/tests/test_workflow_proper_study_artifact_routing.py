"""Which reviews a gate verifies, on real engine transitions and fixture verdicts."""
from __future__ import annotations

import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
from _workflow import WorkflowEngine, WorkflowError

DOCUMENT = 'liturgy/roman-rite/1962/propers/temporal/57-seventeenth-after-pentecost'
REVIEWS = ['research-review', 'study-review', 'synthesis-review', 'homily-review']
SCRATCH = ROOT / '.scratch/authoring-pipeline'
SCRATCH.mkdir(parents=True, exist_ok=True)


def source_gate(workflow):
    return next(stage for stage in workflow['stages'] if stage['id'] == 'source-gates')


class EngineFixture:
    """No production content, compilation, review, or acceptance is asserted.

    Each review seals one file, `inputs[review]`. A check of `source-gates`
    fails while `source-check-fails` names it, or is empty.
    """
    def __init__(self, case, mutate=None):
        temporary = tempfile.TemporaryDirectory(prefix='source-routing-', dir=SCRATCH)
        case.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shutil.copytree(ROOT / 'workflows', self.root / 'workflows')
        path = self.root / 'workflows/pipelines/proper-study.json'
        self.workflow = json.loads(path.read_text())
        self.workflow['document_discovery'].pop('validator')
        # A repository command derives the language; a fixture answers for it.
        self.workflow['argument_schema']['language']['derived'] = 'echo en-US'
        (self.root / 'seal.py').write_text(
            'import hashlib,json,pathlib,sys\n'
            'name = sys.argv[1]\n'
            'print(json.dumps({"files": {"leaf/" + name:'
            'hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest()}}))\n')
        (self.root / 'check.py').write_text(
            'import pathlib,sys\n'
            'pathlib.Path("source-check-ran").write_text("checked")\n'
            'fails = pathlib.Path("source-check-fails")\n'
            'named = fails.read_text().split() if fails.exists() else None\n'
            'sys.exit(int(named is not None and (not named or sys.argv[1] in named)))\n')
        self.inputs = {}
        for stage in self.workflow['stages']:
            if 'review_input_command' in stage:
                name = stage['id'].removesuffix('-review') + '.tex'
                self.inputs[stage['id']] = self.root / name
                self.inputs[stage['id']].write_text('original reviewed fixture bytes\n')
                stage['review_input_command'] = f'python3 seal.py {name}'
            for check in stage.get('checks', []):
                check['command'] = (f"python3 check.py {check['id']}"
                                    if stage['id'] == 'source-gates' else 'true')
        if mutate:
            mutate(self.workflow)
        path.write_text(json.dumps(self.workflow))
        self.engine = WorkflowEngine(self.root, self.root / 'workflows')
        self.engine.standing_findings_root = None
        self.stages = {stage['id']: stage for stage in self.workflow['stages']}
        with patch.object(self.engine, 'get_repo_commit', return_value='a' * 40):
            self.run_id = self.engine.seed('proper-study', {'proper': DOCUMENT})['run_id']
        self.visited = []

    def state(self):
        return self.engine.load_state(self.run_id)

    def advance(self):
        state = self.state()
        sid = state['current_stage']
        self.visited.append(sid)
        if self.stages[sid]['type'] == 'gate':
            return self.engine.advance(self.run_id, run_gate=True)
        body = {'stage': sid, 'iteration': state['packet_hashes'][-1]['iteration'],
                'disposition': 'PASS', 'summary': 'Isolated fixture verdict only.'}
        if self.stages[sid]['type'] == 'evaluator':
            body['findings'] = []
        forwarded = state.get('findings_forwarded_ids', {}).get(sid, [])
        if forwarded:
            body['finding_dispositions'] = [{'id': value, 'outcome': 'repaired'} for value in forwarded]
        path = self.root / 'result.json'
        path.write_text(json.dumps(body))
        return self.engine.advance(self.run_id, result_path=str(path))

    def drive_to(self, target):
        for _ in range(100):
            current = self.state()['current_stage']
            if current == target:
                return
            if current in ('ACCEPTED', 'BLOCKED'):
                raise AssertionError(f'reached {current} before {target}')
            self.advance()
        raise AssertionError(f'did not reach {target}')

    def last_result(self):
        return json.loads((self.root / self.state()['result_hashes'][-1]['path']).read_text())


class ScopeValidationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(dir=SCRATCH)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shutil.copytree(ROOT / 'workflows', self.root / 'workflows')
        self.path = self.root / 'workflows/pipelines/proper-study.json'
        self.workflow = json.loads(self.path.read_text())
        self.engine = WorkflowEngine(self.root, self.root / 'workflows')

    def load(self, workflow):
        self.path.write_text(json.dumps(workflow))
        return self.engine.load_workflow('proper-study')

    def test_explicit_scope_requires_unique_nonempty_string_list(self):
        for invalid in (None, [], '', 'study-review', True, [None], [[]], [''],
                        ['study-review', 'study-review']):
            with self.subTest(invalid=invalid):
                workflow = copy.deepcopy(self.workflow)
                source_gate(workflow)['review_input_stages'] = invalid
                with self.assertRaisesRegex(WorkflowError, 'review_input_stages'):
                    self.load(workflow)

    def test_scope_rejects_unknown_nonreview_and_unsealed_evaluator(self):
        for invalid in ('absent-review', 'author-study', 'source-gates', 'study-review'):
            with self.subTest(invalid=invalid):
                workflow = copy.deepcopy(self.workflow)
                source_gate(workflow)['review_input_stages'] = [invalid]
                if invalid == 'study-review':
                    next(s for s in workflow['stages'] if s['id'] == invalid).pop('review_input_command')
                with self.assertRaisesRegex(WorkflowError, 'review_input_stages'):
                    self.load(workflow)

    def test_scope_only_allowed_on_verifying_gate(self):
        for sid in ('source-gates', 'author-study', 'study-review'):
            with self.subTest(stage=sid):
                workflow = copy.deepcopy(self.workflow)
                stage = next(s for s in workflow['stages'] if s['id'] == sid)
                stage.pop('verify_review_inputs', None)
                stage['review_input_stages'] = ['research-review']
                with self.assertRaisesRegex(WorkflowError, 'review_input_stages'):
                    self.load(workflow)

    def test_an_unknown_owner_of_a_check_is_refused(self):
        source_gate(self.workflow)['checks'][0]['repair_target'] = 'unowned'
        with self.assertRaisesRegex(WorkflowError, 'check repair_target'):
            self.load(self.workflow)

    def test_both_gates_verify_every_review(self):
        workflow = self.load(self.workflow)
        self.assertEqual(source_gate(workflow)['review_input_stages'], REVIEWS)
        publication = next(s for s in workflow['stages'] if s['id'] == 'publication-gates')
        self.assertTrue(publication['verify_review_inputs'])
        self.assertNotIn('review_input_stages', publication)


class SourceRoutingTests(unittest.TestCase):
    def test_each_stale_review_is_repeated_alone_before_any_check_runs(self):
        for index, reviewer in enumerate(REVIEWS):
            with self.subTest(reviewer=reviewer):
                fixture = EngineFixture(self)
                fixture.drive_to('source-gates')
                for changed in REVIEWS[index:]:
                    fixture.inputs[changed].write_text('changed after its review\n')
                fixture.visited.clear()
                fixture.advance()
                self.assertEqual(fixture.stages[fixture.state()['current_stage']]['pass_transition'],
                                 reviewer)
                self.assertFalse((fixture.root / 'source-check-ran').exists())
                self.assertEqual([f['location'] for f in fixture.last_result()['findings']], [reviewer])
                fixture.drive_to('ACCEPTED')
                self.assertEqual([sid for sid in fixture.visited
                                  if fixture.stages[sid]['type'] != 'gate'], REVIEWS[index:])

    def test_the_scope_sets_the_order_in_which_stale_reviews_are_taken(self):
        def reverse(workflow):
            source_gate(workflow)['review_input_stages'] = list(reversed(REVIEWS))
        fixture = EngineFixture(self, reverse)
        fixture.drive_to('source-gates')
        for reviewer in REVIEWS:
            fixture.inputs[reviewer].write_text('changed')
        fixture.advance()
        self.assertEqual(fixture.state()['current_stage'], 'homily-preflight')

    def test_a_failed_source_check_goes_to_its_owner(self):
        for check, owner in (('source-output-contract', 'author-study'),
                             ('source-projection-strict', 'library-repair')):
            with self.subTest(check=check):
                fixture = EngineFixture(self)
                fixture.drive_to('source-gates')
                (fixture.root / 'source-check-fails').write_text(check)
                fixture.advance()
                self.assertEqual(fixture.state()['current_stage'], owner)
                self.assertEqual(fixture.last_result()['findings'][0]['check'], check)
                (fixture.root / 'source-check-fails').unlink()
                fixture.drive_to('ACCEPTED')
                # A fault in the library reopens no accepted review.
                self.assertEqual(fixture.visited.count('study-review'), 1)

    def test_a_library_repair_that_changes_sealed_evidence_repeats_that_review(self):
        fixture = EngineFixture(self)
        fixture.drive_to('source-gates')
        (fixture.root / 'source-check-fails').write_text('source-projection-strict')
        fixture.advance()
        fixture.inputs['research-review'].write_text('Evidence changed to satisfy the projection.\n')
        (fixture.root / 'source-check-fails').unlink()
        fixture.drive_to('ACCEPTED')
        self.assertEqual(fixture.visited.count('research-review'), 2)
        self.assertEqual(fixture.visited.count('research'), 1)

    def test_a_scoped_terminal_gate_cannot_weaken_the_final_audit(self):
        def scope_terminal(workflow):
            next(s for s in workflow['stages'] if s['id'] == 'publication-gates')[
                'review_input_stages'] = REVIEWS[:-1]
        fixture = EngineFixture(self, scope_terminal)
        fixture.drive_to('publication-gates')
        fixture.inputs['homily-review'].write_text('changed after its accepted review')
        with self.assertRaisesRegex(WorkflowError, 'STALE-HOMILY-REVIEW'):
            fixture.advance()
        self.assertNotEqual(fixture.state()['disposition'], 'ACCEPTED')


if __name__ == '__main__':
    unittest.main()
