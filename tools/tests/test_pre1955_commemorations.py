"""The commemorations of the older Missal, in the Mass and in the page."""
from __future__ import annotations

from copy import deepcopy
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
import subprocess
import unittest

import yaml

from tools.tests._product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]
CALENDAR = ROOT / "src/sources/calendars/roman-pre-1955"


def tool(name: str):
    loader = SourceFileLoader(f"_{name.replace('-', '_')}_commemorations", str(ROOT / "tools" / name))
    module = module_from_spec(spec_from_loader(loader.name, loader))
    loader.exec_module(module)
    return module


class OlderCommemorations(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tool = tool("calendar-rubrics")
        cls.document = yaml.safe_load((CALENDAR / "rubrics.yaml").read_text(encoding="utf-8"))
        rule = cls.document["commemoration"]
        named = {key for entry in rule["restricted"]["rules"] for key in entry.get("keys") or []}
        for pair in rule["order"]["companions"]["pairs"]:
            named |= {pair["host"], pair["companion"]}
        cls.masses = {key: {} for key in named}
        cls.bases = {basis["id"]: index for index, basis in enumerate(cls.document["bases"])}

    def problems(self, document: dict) -> list[str]:
        return self.tool.check_commemoration_rules(document, self.masses, self.bases, "fixture")

    def test_the_book_states_its_rules(self) -> None:
        self.assertEqual(self.problems(self.document), [])

    def test_a_faulty_rule_is_refused(self) -> None:
        def restricted(document):
            document["commemoration"]["restricted"]["rules"][1]["private"].append("no-such-basis")

        def both(document):
            document["commemoration"]["restricted"]["rules"][1]["keys"] = []

        def order(document):
            document["commemoration"]["order"]["rows"].append(2)

        def companion(document):
            document["commemoration"]["order"]["companions"]["pairs"].pop()

        def ending(document):
            document["orations"]["placed_commemorations"]["ending"] = {}

        for change, words in ((restricted, "unknown one"), (both, "either rows or keys"), (order, "names a row twice"),
                              (companion, "do not match"), (ending, "placed in the Mass")):
            with self.subTest(change=change.__name__):
                document = deepcopy(self.document)
                change(document)
                found = self.problems(document)
                self.assertEqual(len(found), 1, found)
                self.assertIn(words, found[0])

    def test_each_commemoration_stands_in_the_mass(self) -> None:
        ran = subprocess.run(["node", str(ROOT / "tools/tests/pre1955_commemorations.cjs"), str(browser_data_root())],
                             cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(ran.returncode, 0, ran.stderr)


if __name__ == "__main__":
    unittest.main()
