"""One `show` command derives each calendar once, and what it prints is the same."""
import contextlib
import importlib.machinery
import importlib.util
from pathlib import Path
import sys
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import _session_derivations as derivations


class CommandDerivations(unittest.TestCase):
    def test_reuse_lasts_for_one_command_and_gives_independent_objects(self):
        runs = []

        def derive():
            runs.append(1)
            return {'text': ['source']}

        for _ in range(2):
            self.assertEqual(derivations.command_derived('key', derive), {'text': ['source']})
        self.assertEqual(len(runs), 2, 'nothing is kept outside a command')
        for command in (3, 4):
            with derivations.command_derivations():
                derivations.command_derived('key', derive)['text'].append('caller mutation')
                with derivations.command_derivations():
                    again = derivations.session_derived('key', derive)
                self.assertEqual(again, {'text': ['source']})
                self.assertEqual(derivations.command_derived('other', lambda: 1), 1)
            self.assertEqual(len(runs), command, 'one derivation for each command')

    def test_a_failure_is_not_kept(self):
        outcomes = iter([ValueError('controlled failure'), 'held'])

        def derive():
            outcome = next(outcomes)
            if isinstance(outcome, Exception):
                raise outcome
            return outcome

        with derivations.command_derivations():
            with self.assertRaisesRegex(ValueError, 'controlled failure'):
                derivations.command_derived('key', derive)
            self.assertEqual(derivations.command_derived('key', derive), 'held')

    def test_an_indexed_reader_still_computes_so_that_it_records_its_inputs(self):
        runs = []
        token = derivations._ACTIVE.set((None, {}, []))
        try:
            with derivations.command_derivations():
                for _ in range(2):
                    derivations.command_derived('key', lambda: runs.append(1))
        finally:
            derivations._ACTIVE.reset(token)
        self.assertEqual(len(runs), 2)

    def test_the_older_missal_reads_the_same_and_loads_its_calendar_once(self):
        loader = importlib.machinery.SourceFileLoader('_command_mass_propers', str(ROOT / 'tools/mass-propers'))
        tool = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
        sys.modules[loader.name] = tool
        self.addCleanup(sys.modules.pop, loader.name)
        loader.exec_module(tool)
        argv = ['show', '--calendar', 'roman-pre-1955', '--mass', 'advent-1', '--lang', 'en', '--json']

        def printed(reuse):
            loads = []
            load = tool._load_calendar

            def counted(root, calendar, effective):
                loads.append((calendar, effective))
                return load(root, calendar, effective)

            shown = []
            context = contextlib.nullcontext() if reuse else mock.patch.object(
                tool, 'command_derivations', contextlib.nullcontext)
            with context, mock.patch.object(tool, '_load_calendar', counted), \
                    mock.patch.object(tool, 'print_json', shown.append):
                self.assertEqual(tool.main(argv), 0)
            self.assertEqual(len(shown), 1)
            return shown[0], loads

        (plain, repeated), (reused, once) = printed(False), printed(True)
        self.assertEqual(reused, plain)
        self.assertEqual(len(once), len(set(once)))
        self.assertGreater(len(repeated), len(set(repeated)))


if __name__ == '__main__':
    unittest.main()
