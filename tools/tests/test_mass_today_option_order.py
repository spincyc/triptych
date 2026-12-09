"""Every mass-today option means the same thing before and after `show`.

`mass-today --date 2027-01-02 --calendar roman-1962 --json show` used to print
today's Mass, in the default calendar, as text: `show` re-declared every option
with an ordinary default, and a verb parser's namespace is copied over the
top-level one, so those defaults overwrote what had been read before the verb.
A single-valued option given on both sides with different values is refused;
a repeatable one keeps every occurrence in argv order.
"""

import argparse
import contextlib
import importlib.machinery
import importlib.util
import io
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
loader = importlib.machinery.SourceFileLoader("mass_today_option_order", str(ROOT / "tools/mass-today"))
spec = importlib.util.spec_from_loader(loader.name, loader)
today = importlib.util.module_from_spec(spec)
loader.exec_module(today)

# Options the shared style layer adds to every parser itself, already with the
# SUPPRESS default this test asks of the rest.
STYLE = {"--plain", "--style"}


class OptionOrder(unittest.TestCase):
    def run_main(self, *argv: str) -> tuple[int, argparse.Namespace | None, str]:
        seen: list[argparse.Namespace] = []

        def run_show(arguments: argparse.Namespace) -> dict:
            seen.append(arguments)
            return {"status": "ok"}

        err = io.StringIO()
        with (patch.object(today, "run_show", run_show),
              patch.object(today, "render", lambda payload, arguments: 0),
              contextlib.redirect_stderr(err),
              contextlib.redirect_stdout(io.StringIO())):
            code = today.main(list(argv))
        return code, (seen[0] if seen else None), err.getvalue()

    def parsers(self) -> tuple[argparse.ArgumentParser, argparse.ArgumentParser]:
        captured = {}

        def spy(**kwargs):
            captured.update(kwargs)
            return 0

        with patch.object(today, "run_verb_cli", spy):
            today.main(["show"])
        parser = captured["parser"]
        verbs = next(
            action for action in parser._actions  # noqa: SLF001 - argparse exposes no public walk
            if isinstance(action, argparse._SubParsersAction)  # noqa: SLF001
        )
        return parser, verbs.choices["show"]

    def test_the_reported_invocation_is_honoured_on_either_side(self):
        for argv in (
            ("--date", "2027-01-02", "--calendar", "roman-1962", "--json", "show"),
            ("show", "--date", "2027-01-02", "--calendar", "roman-1962", "--json"),
            ("--date", "2027-01-02", "--calendar", "roman-1962", "--json"),
        ):
            with self.subTest(argv=argv):
                code, arguments, err = self.run_main(*argv)
                self.assertEqual(code, 0, err)
                self.assertEqual(arguments.date, "2027-01-02")
                self.assertEqual(arguments.calendar, "roman-1962")
                self.assertIs(arguments.json, True)
                self.assertEqual(arguments.format, "text")
                self.assertIs(arguments.rubrics, True)

    def test_every_option_is_honoured_before_and_after_the_verb(self):
        top, show = self.parsers()
        top_flags = {flag for action in top._actions for flag in action.option_strings}  # noqa: SLF001
        options = [
            action for action in show._actions  # noqa: SLF001
            if action.option_strings and not isinstance(action, argparse._HelpAction)  # noqa: SLF001
        ]
        self.assertTrue(options)
        for action in options:
            flag = action.option_strings[0]
            with self.subTest(flag=flag):
                # The defect's mechanism: a verb-side default would overwrite
                # the value read before the verb.
                self.assertIs(action.default, argparse.SUPPRESS)
                self.assertIn(flag, top_flags | STYLE)
                if flag in STYLE:
                    continue
                if action.nargs == 0:
                    given, expected = (flag,), action.const
                else:
                    value = action.choices[-1] if action.choices else "probe-value"
                    given = (flag, value)
                    expected = [value] if flag in ("--ordinary-variant", "--proper-choice") else value
                for argv in (given + ("show",), ("show",) + given):
                    code, arguments, err = self.run_main(*argv)
                    self.assertEqual(code, 0, (argv, err))
                    self.assertEqual(getattr(arguments, action.dest), expected, argv)

    def test_a_different_value_on_both_sides_is_refused(self):
        code, arguments, err = self.run_main("--date", "2027-01-02", "show", "--date", "2027-01-03")
        self.assertEqual(code, 2)
        self.assertIsNone(arguments)
        self.assertIn("--date is given before `show` as '2027-01-02' and after it as '2027-01-03'", err)
        code, arguments, err = self.run_main("--format", "json", "show", "--format", "yaml")
        self.assertEqual(code, 2)
        self.assertIsNone(arguments)
        self.assertIn('"code":"input"', err)

    def test_the_same_value_on_both_sides_is_accepted(self):
        code, arguments, err = self.run_main("--calendar", "roman-1962", "show", "--calendar", "roman-1962")
        self.assertEqual(code, 0, err)
        self.assertEqual(arguments.calendar, "roman-1962")

    def test_a_repeatable_option_keeps_both_sides_in_argv_order(self):
        code, arguments, err = self.run_main(
            "--proper-choice", "a=1", "show", "--proper-choice", "b=2", "--ordinary-variant", "v",
        )
        self.assertEqual(code, 0, err)
        self.assertEqual(arguments.proper_choice, ["a=1", "b=2"])
        self.assertEqual(arguments.ordinary_variant, ["v"])

    def test_defaults_hold_when_nothing_is_given(self):
        for argv in ((), ("show",)):
            with self.subTest(argv=argv):
                code, arguments, err = self.run_main(*argv)
                self.assertEqual(code, 0, err)
                self.assertIsNone(arguments.date)
                self.assertIsNone(arguments.proper_choice)
                self.assertEqual(arguments.format, "text")
                self.assertIs(arguments.rubrics, True)
                self.assertIs(arguments.json, False)


if __name__ == "__main__":
    unittest.main()
