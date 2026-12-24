"""Source-owned, form-qualified Proper discovery projection and public gate."""
from __future__ import annotations

import copy
import importlib.machinery
import importlib.util
import json
import os
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path


import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root, read_json

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _everyday_names  # noqa: E402
import _gzip_packs  # noqa: E402

DATA = browser_data_root(ROOT) / 'structure/propers'
CALENDARS = ROOT / "src/sources/calendars"


def load_tool(path: Path, name: str):
    loader = importlib.machinery.SourceFileLoader(name, str(path))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


class ProperSearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.generator = load_tool(ROOT / "tools/mass-propers", "proper_search_generator_test")
        cls.release = load_tool(ROOT / "tools/public-alpha", "proper_search_release_test")
        cls.structures = {
            calendar: read_json(f"structure/propers/{calendar}.json", ROOT)
            for calendar in ("roman-1962", "postconciliar", "roman-pre-1955")
        }
        known = list(cls.structures)
        cls.search = {
            calendar: cls.generator.search_structure(
                structure, _everyday_names.names_of(CALENDARS, structure, known))
            for calendar, structure in cls.structures.items()
        }

    def test_forms_are_distinct_and_match_the_served_proper_scope(self) -> None:
        rows = [row for row in self.search["roman-1962"]["rows"] if row["key"] ==
                "commemoratione-omnium-fidelium-defunctorum"]
        self.assertEqual([row["form_id"] for row in rows], ["first", "second", "third"])
        self.assertEqual([row["coverage"]["languages"][1]["occurrences"] for row in rows],
                         [6, 6, 6])
        self.assertTrue(all(row["fixed_date"] == "11-02" for row in rows))
        self.assertTrue(all(row["form_name"] for row in rows))
        self.assertEqual(len({(row["key"], row["form_id"]) for row in
                              self.search["roman-1962"]["rows"]}),
                         len(self.search["roman-1962"]["rows"]))

    def test_index_keeps_citations_and_cycle_context_without_body_text(self) -> None:
        pentecost = next(row for row in self.search["roman-1962"]["rows"]
                         if row["key"] == "pentecost")
        self.assertIn("Spiritus Domini", {row["text"] for row in pentecost["incipits"]})
        self.assertTrue(any(row["ref"] == "Wisdom 1:7" and row["slot"] == "Introit"
                            for row in pentecost["citations"]))
        transfiguration = next(row for row in self.search["postconciliar"]["rows"]
                               if row["key"] == "transfiguration-lord")
        gospel_cycles = {row["cycle"] for row in transfiguration["citations"]
                         if row["slot"] == "Gospel" and row["cycle_family"] == "cycles"}
        self.assertEqual(gospel_cycles, {"A", "B", "C"})
        forbidden = {"text", "latin", "provenance", "caution", "source_refs", "loci",
                     "rights", "source_id", "artifact_id", "locator"}
        for index in self.search.values():
            def walk(value):
                if isinstance(value, dict):
                    self.assertFalse(forbidden.intersection(value))
                    for item in value.values():
                        walk(item)
                elif isinstance(value, list):
                    for item in value:
                        walk(item)
            # The only `text` field is a short incipit, with an exact schema
            # and a public-alpha length/rights guard.
            for row in index["rows"]:
                for incipit in row["incipits"]:
                    self.assertLessEqual(len(incipit["text"]), 160)
            walk({**index, "rows": [{**row, "incipits": []} for row in index["rows"]]})

    def test_everyday_words_lead_to_masses_each_missal_has(self) -> None:
        # Building the names already stops at a Mass that is not there.
        said = {calendar: {word: name for name in index["names"] for word in name["words"]}
                for calendar, index in self.search.items()}
        for calendar in ("roman-1962", "roman-pre-1955"):
            for word, key in {"wedding": "votive-spouses", "marriage": "votive-spouses", "nuptial": "votive-spouses",
                              "funeral": "requiem-burial", "burial": "requiem-burial",
                              "ordination": "prayers-ordination"}.items():
                self.assertEqual(said[calendar][word]["masses"][0], key, (calendar, word))
                self.assertIsNone(said[calendar][word]["not_here"])
        for word in ("wedding", "funeral"):
            name = said["postconciliar"][word]
            self.assertEqual((name["masses"], name["not_here"]),
                             ([], "The present Missal’s wedding and funeral Masses are not here yet."))

    def test_a_mass_that_is_not_here_is_not_called_missing_once_it_is(self) -> None:
        # When these Masses come into the present missal, the table must follow.
        for calendar, structure in self.structures.items():
            absent = {name["words"][0] for name in self.search[calendar]["names"] if name["not_here"]}
            keys = " ".join(mass["key"] for mass in structure["masses"])
            kinds = {mass["kind"] for mass in structure["masses"]}
            here = {"wedding": "spouses" in keys or "marriage" in keys, "funeral": "requiem" in kinds,
                    "Holy Spirit": "votive-holy-spirit" in keys}
            for word, held in here.items():
                with self.subTest(calendar=calendar, word=word):
                    self.assertEqual(word in absent, not held)

    def test_the_table_of_names_refuses_a_mass_or_missal_it_does_not_know(self) -> None:
        table = _everyday_names.read_everyday_names(CALENDARS)
        structure, known = self.structures["roman-1962"], list(self.structures)
        for name, change in (
            ("absent Mass", {"roman-1962": ["votive-wedding"]}),
            ("absent kind", {"roman-1962": [{"kind": "weddings"}]}),
            ("unknown missal", {"roman-1570": ["votive-spouses"]}),
            ("unknown sentence", {"not_here": {"roman-1962": "weddings"}}),
            ("word twice", {"words": ["Funeral"]}),
        ):
            changed = copy.deepcopy(table)
            changed["names"][0].update(change)
            with self.subTest(name=name), self.assertRaises(ValueError):
                _everyday_names.rows_of(changed, structure, known)

    def test_public_gate_rejects_body_and_private_metadata(self) -> None:
        valid = copy.deepcopy(self.search["roman-1962"])
        valid["names"] = [{"words": ["Whitsun"], "masses": ["pentecost"], "not_here": None}]
        valid["rows"] = [next(row for row in valid["rows"] if row["key"] == key)
                         for key in ("pentecost", "resumed-epiphany-3")]
        self.assertIsNone(valid["rows"][0]["listing"])
        self.assertEqual(valid["rows"][1]["listing"]["season"], "resumed-sundays")
        self.release.validate_proper_search_payload(valid, "search fixture", "roman-1962")
        mutations = (
            ("row body", lambda doc: doc["rows"][0].update(text="protected text")),
            ("witness audit", lambda doc: doc["rows"][0]["witnesses"][0].update(
                source_id="artifact.private")),
            ("incipit body", lambda doc: doc["rows"][0]["incipits"][0].update(
                text="a" * 161)),
            ("wrong calendar", lambda doc: doc.update(calendar="postconciliar")),
            ("listing extra field", lambda doc: doc["rows"][1]["listing"].update(
                registry="64")),
            ("listing unsafe season", lambda doc: doc["rows"][1]["listing"].update(
                season="Epiphany Time")),
            ("titles extra field", lambda doc: doc["rows"][0]["titles"].update(
                es="Pentecostés")),
            ("titles missing", lambda doc: doc["rows"][0].pop("titles")),
            ("names missing", lambda doc: doc.pop("names")),
            ("name for no Mass", lambda doc: doc["names"][0].update(masses=["wedding"])),
            ("name extra field", lambda doc: doc["names"][0].update(locus="p. 1")),
        )
        for name, mutate in mutations:
            changed = copy.deepcopy(valid)
            mutate(changed)
            with self.subTest(name=name), self.assertRaises(self.release.ReleaseError):
                self.release.validate_proper_search_payload(
                    changed, "search fixture", "roman-1962")

    def test_tracked_indexes_rederive_exactly(self) -> None:
        for calendar, index in self.search.items():
            with self.subTest(calendar=calendar):
                path = DATA / "search" / f"{calendar}.json.gz"
                self.assertEqual(
                    path.read_bytes(),
                    _gzip_packs.gzip_bytes(_gzip_packs.canonical_json_bytes(index)),
                )

    def test_scoped_check_preserves_siblings_and_unscoped_check_sees_orphans(self) -> None:
        scratch = Path(os.environ.get("TRIPTYCH_SEARCH_TEST_SCRATCH",
                                      ROOT / ".scratch/proper-search-tests"))
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as temporary:
            output = Path(temporary)
            args = Namespace(root=str(ROOT / "src/sources/calendars"), out=str(output),
                             calendar="roman-1962", check=False, verbose=False)
            self.generator.run_structure(args)
            foreign = output / "structure/propers/search/foreign.json"
            foreign.write_text("{}\n", encoding="utf-8")
            nested = output / "structure/propers/search/extra/hidden.json"
            nested.parent.mkdir()
            nested.write_text("{}\n", encoding="utf-8")
            args.check = True
            scoped = self.generator.run_structure(args)
            self.assertEqual(scoped["status"], "ok")
            self.assertTrue(foreign.is_file() and nested.is_file())
            args.calendar = None
            full = self.generator.run_structure(args)
            self.assertEqual(full["status"], "stale")
            self.assertIn(str(foreign), full["drifted"])
            self.assertIn(str(nested), full["drifted"])


if __name__ == "__main__":
    unittest.main()
