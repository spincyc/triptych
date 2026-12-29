"""mass-parts-v1.toml classifies records; it may not state what they do not bear out."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _act_history_mass as mass
import _mass_parts as parts

FORM = mass.Form.from_record(mass.load_inventory(ROOT / mass.INVENTORY)["comparison_form"])
HEAD = """schema_version = 1
record_type = "mass-parts"
default_use = "test"
[[states]]
id = "added"
[[states]]
id = "removed"
[[states]]
id = "reworded"
[[states]]
id = "rubric"
[[states]]
id = "unchanged"
[[uses]]
id = "test"
[[uses.parts]]
id = "canon"
[[uses.parts]]
id = "creed"
"""


def constructed_records() -> parts.Records:
    """Constructed records test the rules, never history."""
    records = parts.Records.__new__(parts.Records)
    records.root = ROOT
    transition = {
        "id": "t1", "status": "documented", "evidence_level": "text-collated", "to_stage": "s2", "limitations": ["One copy."],
        "evidence": [{"source_id": "book", "locus": "p. 1"}],
        "changes": [{"component": "canon", "before": "Old words.", "after": "New words. The Creed is said."}]}
    records.transitions = {"t1": transition, "t2": {**transition, "id": "t2", "status": "provisional"},
                           "t3": {**transition, "id": "t3", "evidence_level": "bibliographic-only"}}
    records.sources = {"book": {"id": "book", "title": "A constructed book", "url": "https://example.org/book"}}
    records.stages = {}
    records.traditions = {"kyiv": {"id": "kyiv", "label": "Kyivan Church (Ukrainian)"}}
    act = {"title": "A decree", "effect": "The Creed is said on one day.", "effect_established": True}
    records.acts = SimpleNamespace(rows={"slice/act": act, "slice/unproved": {**act, "effect_established": False}})
    records.departures = {"slice/act": [{"act": "act", "kind": "absent", "unit": "prayer"},
                                        {"act": "act", "kind": "unrecorded", "unit": "unread"}]}
    records.units = {"slice/prayer": {"name": "A prayer"}, "slice/unread": {"name": "Another"}}
    return records


class Inventory(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="mass-parts-")
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "mass-parts-v1.toml"
        self.records = constructed_records()

    def rows(self, *rows: str, pin: bool = True, tail: str = "", strict: bool = True):
        text = HEAD + "".join(f'\n[[changes]]\nuse = "test"\n{row}\n' for row in rows) + tail
        self.path.write_text(parts.pinned(text, self.records) if pin else text, encoding="utf-8")
        return parts.check_rows(parts.load(self.path), self.records, strict=strict)

    def refused(self, words: str, *rows: str, **options):
        with self.assertRaisesRegex(parts.MassPartsError, words):
            self.rows(*rows, **options)

    def test_a_row_takes_its_facts_from_the_record(self):
        found = self.rows('part = "canon"\nstate = "reworded"\nsays = "Some words are new."\ntransition = "t1"')[0]["found"]
        self.assertEqual((found["before"], found["after"], found["limits"]), ("Old words.", "New words. The Creed is said.", "One copy."))
        self.assertEqual(found["sources"], [{"title": "A constructed book", "url": "https://example.org/book", "at": "p. 1"}])

    def test_unsafe_source_urls_are_stripped_across_records_and_links(self):
        for bad_url in ("javascript:alert(1)", "data:text/html,<script>1</script>", "https://user:pass@example.org/x", "https://example.org/\nbad"):
            with self.subTest(bad_url=bad_url):
                self.records.sources["book"]["url"] = bad_url
                found = self.rows('part = "canon"\nstate = "reworded"\nsays = "Some words are new."\ntransition = "t1"')[0]["found"]
                self.assertEqual(found["sources"][0]["url"], "")
                self.records.acts.rows["slice/act"]["source_url"] = bad_url
                act_found = self.records.act("slice/act")
                self.assertEqual(act_found["sources"][0]["url"], "")
                rel_tables = (
                    {"r1": {"id": "r1", "kind": "shared-text", "label": "Shared", "certainty": "sourced",
                            "from": "a", "to": "b", "scope": "S", "basis": "B", "limitations": "L",
                            "evidence": [{"source_id": "s1", "locus": "p. 1"}]}},
                    {},
                    {"s1": {"id": "s1", "title": "Source", "url": bad_url}},
                )
                conns = {
                    "chains": [],
                    "families": [],
                    "parallels": [{"id": "p1", "title": "Parallel", "relationship_ids": ["r1"],
                                   "witnesses": [{"key": "a", "label": "A", "language": "la", "source_id": "s1", "locus": "p. 1"}],
                                   "rows": [{"english": "Amen.", "text": {"a": "Amen."}}]}],
                }
                built = parts.links({"uses": []}, conns, rel_tables, {"a": "Book A", "b": "Book B"}, {}, FORM)
                self.assertEqual(built["links"]["r1"]["sources"][0]["url"], "")
                self.assertEqual(built["texts"][0]["books"][0]["source"]["url"], "")

    def test_unknown_names_are_refused(self):
        self.refused("no change 0 in transition 'none'", 'part = "canon"\nstate = "added"\ntransition = "none"')
        self.refused("no change 1", 'part = "canon"\nstate = "added"\ntransition = "t1"\nchange = 1')
        self.refused("no act", 'part = "canon"\nstate = "added"\nact = "slice/none"')
        self.refused("unknown part", 'part = "gospel"\nstate = "added"\ntransition = "t1"')
        self.refused("unknown state", 'part = "canon"\nstate = "improved"\ntransition = "t1"')
        self.refused("exactly one record", 'part = "canon"\nstate = "added"')
        self.refused("exactly one record", 'part = "canon"\nstate = "added"\ntransition = "t1"\nact = "slice/act"')

    def test_unchanged_needs_a_compared_text(self):
        self.refused("compared text on both sides", 'part = "canon"\nstate = "unchanged"\ntransition = "t1"')
        self.rows('part = "canon"\nstate = "unchanged"\ntext = "book-1604"')

    def test_no_sentence_for_a_change_that_is_not_established(self):
        for record in ('transition = "t2"', 'transition = "t3"', 'act = "slice/unproved"', 'act = "slice/act"\nunits = ["unread"]'):
            with self.subTest(record=record):
                self.refused("not established", f'part = "creed"\nstate = "removed"\nsays = "It went."\n{record}')
                self.assertFalse(self.rows(f'part = "creed"\nstate = "removed"\n{record}')[0]["found"]["established"])

    def test_one_before_and_after_describes_one_part(self):
        self.refused("describes one part", 'part = "canon"\nstate = "reworded"\nsays = "Canon changes."\ntransition = "t1"',
                     'part = "creed"\nstate = "reworded"\nsays = "Creed changes."\ntransition = "t1"')
        # A record that speaks of several parts is quoted for each, without its before and after.
        rows = self.rows('part = "canon"\nstate = "reworded"\nsays = "Canon changes."\ntransition = "t1"\nnames = "New words."',
                         'part = "creed"\nstate = "added"\nsays = "The Creed is added."\ntransition = "t1"\nnames = "The Creed is said."')
        self.assertTrue(all("before" not in row["found"] and "after" not in row["found"] for row in rows))
        self.refused("does not say", 'part = "creed"\nstate = "added"\nsays = "The Creed is sung."\ntransition = "t1"\nnames = "The Creed is sung."')

    def test_the_state_agrees_with_the_departure(self):
        row = 'part = "canon"\nact = "slice/act"\nunits = ["prayer"]\nsays = "The prayer changes."\nstate = '
        self.rows(row + '"removed"')
        self.refused("the record says 'absent'", row + '"added"')
        # One prayer both moved and reworded may be shown as either, and as nothing else.
        self.records.departures["slice/act"] += [{"act": "act", "kind": kind, "unit": "both"} for kind in ("reslotted", "replaced")]
        row = 'part = "canon"\nact = "slice/act"\nunits = ["both"]\nsays = "The prayer moves and changes."\nstate = '
        self.assertEqual(len(self.rows(row + '"reworded"')[0]["found"]["items"]), 2)
        self.refused("replaced/reslotted", row + '"removed"')

    def test_established_non_text_row_requires_says_in_strict_mode(self):
        for record in ('transition = "t1"', 'act = "slice/act"\nunits = ["prayer"]'):
            with self.subTest(record=record):
                self.refused("plain sentence", f'part = "canon"\nstate = "removed"\n{record}')
                # Build mode (`strict=False`) stays soft, while `problems()` reports it.
                self.assertEqual(len(self.rows(f'part = "canon"\nstate = "removed"\n{record}', strict=False)), 1)
                self.assertEqual(len(parts.problems(parts.load(self.path), self.records)), 1)
        # Compared-text rows and unestablished rows do not require an authored `says`.
        self.rows('part = "canon"\nstate = "unchanged"\ntext = "book-1604"')
        self.rows('part = "creed"\nstate = "removed"\ntransition = "t2"')

    def test_spare_non_text_event_is_refused_without_shelves(self):
        self.records.stages = {
            "s1": {"id": "s1", "tradition_id": "kyiv", "status": "documented", "start_year": 1500, "end_year": 1500,
                   "date_label": "1500", "label": "A book", "summary": "S.", "components": ["canon"], "witness_ids": []},
            "s2": {"id": "s2", "tradition_id": "kyiv", "status": "documented", "start_year": 1550, "end_year": 1550,
                   "date_label": "1550", "label": "Later book", "summary": "S.", "components": ["canon"], "witness_ids": []},
        }
        self.records.gaps = []
        base = (
            'schema_version = 1\nrecord_type = "mass-parts"\ndefault_use = "test"\n'
            '[[states]]\nid = "reworded"\nlabel = "Reworded"\n'
            '[[uses]]\nid = "test"\ntitle = "Test"\ntraditions = ["kyiv"]\n'
            '[[uses.parts]]\nid = "canon"\nname = "Canon"\n'
            '[[changes]]\nuse = "test"\npart = "canon"\nstate = "reworded"\nsays = "Changed."\ntransition = "t1"\n'
        )
        spare_stage = base + '\n[[events]]\nuse = "test"\nid = "orphan-event"\ntitle = "Unused"\nstages = ["s1"]\n'
        self.path.write_text(parts.pinned(spare_stage, self.records), encoding="utf-8")
        with self.assertRaisesRegex(parts.MassPartsError, "hold no change.*orphan-event"):
            parts.project(parts.load(self.path), self.records)
        # An event naming compared `texts` may wait for `shelves_` during `check`.
        text_event = base + '\n[[events]]\nuse = "test"\nid = "text-only"\ntitle = "Read book"\ntexts = ["test/1500"]\n'
        self.path.write_text(parts.pinned(text_event, self.records), encoding="utf-8")
        self.assertTrue(parts.project(parts.load(self.path), self.records)["uses"])

    def test_an_act_is_told_whole(self):
        """A difference the act lists and no row shows is a gap the page must name."""
        self.records.acts.rows["slice/act"]["date"] = "1604-07-07"
        self.records.departures["slice/act"] = [
            {"act": "act", "kind": "absent", "unit": "prayer"},
            {"act": "act", "kind": "replaced", "unit": "unread", "note": "One word is new."}]
        use = {"traditions": []}
        told = lambda *cited: [(one["unit"], one["component"], one["after"]) for one in parts.unplaced(use, self.records, set(cited))]
        self.assertEqual(told("slice/act#prayer"), [("unread", "Another", "One word is new.")])
        self.assertEqual(told("slice/act#prayer", "slice/act#replaced:unread"), [])
        self.assertEqual(told(), [])  # an act with no line in this use belongs to another page

    def test_church_government_is_no_change_to_the_mass(self):
        stage = {"id": "s", "tradition_id": "kyiv", "status": "documented", "start_year": 1596, "end_year": 1596,
                 "date_label": "1596", "label": "A union", "summary": "Bishops are received."}
        self.records.stages = {
            "book": {**stage, "id": "book", "components": ["ordinary"]},
            "union": {**stage, "id": "union", "components": ["governance"]},
            "undated": {**stage, "id": "undated", "components": ["governance"], "start_year": None, "end_year": None},
            "reported": {**stage, "id": "reported", "components": ["governance"], "status": "provisional"}}
        self.assertEqual([one["stage"] for one in parts.life({"traditions": ["kyiv"]}, self.records)], ["union"])
        self.assertEqual(parts.life({"traditions": ["roman"]}, self.records), [])

    def test_a_changed_record_calls_its_sentence_back(self):
        row = 'part = "canon"\nstate = "reworded"\nsays = "Some words are new."\ntransition = "t1"'
        self.assertFalse(self.rows(row)[0]["stale"])
        self.records.transitions["t1"]["changes"][0]["after"] = "Other words."
        data = parts.load(self.path)
        with self.assertRaisesRegex(parts.MassPartsError, "record has changed"):
            parts.check_rows(data, self.records)
        self.assertTrue(parts.check_rows(data, self.records, strict=False)[0]["stale"])
        # `check` names every such row and quotes the record as it stands now.
        told = parts.problems(data, self.records)
        self.assertEqual(len(told), 1)
        self.assertIn("Some words are new.", told[0])
        self.assertIn("Other words.", told[0])

    def test_a_name_must_stand_in_the_record(self):
        name = '\n[[names]]\ntradition = "{}"\nnames = ["{}"]\nbasis = "Kyivan Church (Ukrainian)"\n'
        self.rows(tail=name.format("kyiv", "Ukrainian"))
        with self.assertRaises(parts.MassPartsError):
            self.rows(tail=name.format("kyiv", "Belarusian"))
        self.refused("no tradition", tail=name.format("lviv", "Ukrainian"))


class Connections(unittest.TestCase):
    def check(self, change=None):
        data = {"schema_version": 1, "record_type": "eucharistic-connections", "title": "What is shared",
                "chains": [{"id": "c", "title": "T", "one_sentence": "S.", "links": ["one", "two"], "certainty": "disputed",
                            "what_would_change_our_mind": "A book."}],
                "parallels": [{"id": "p", "relationship_ids": ["one"], "witnesses": [{"key": "a"}, {"key": "b"}],
                               "rows": [{"text": {"a": "x", "b": None}}]}]}
        if change:
            change(data)
        with tempfile.TemporaryDirectory(prefix="mass-links-") as folder:
            path = Path(folder) / "connections.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            return parts.load_connections(path, {"one": {}, "two": {}})

    def test_every_relationship_resolves(self):
        self.assertEqual(len(self.check()["chains"]), 1)
        with self.assertRaisesRegex(parts.MassPartsError, "title is required"):
            self.check(lambda data: data.pop("title"))
        for table, key in (("chains", "links"), ("parallels", "relationship_ids")):
            for value in (["one", "none"], []):
                with self.subTest(table=table, value=value), self.assertRaisesRegex(parts.MassPartsError, "no relationship"):
                    self.check(lambda data: data[table][0].update({key: value}))

    def test_certainty_is_required_and_rows_name_listed_books(self):
        with self.assertRaisesRegex(parts.MassPartsError, "certainty is required"):
            self.check(lambda data: data["chains"][0].update(certainty=" "))
        with self.assertRaisesRegex(parts.MassPartsError, "not listed"):
            self.check(lambda data: data["parallels"][0]["rows"][0]["text"].update(c="x"))


class Words(unittest.TestCase):
    """Git finds the differing words; the page only draws what it is given."""

    def compared(self, left: list[tuple[str, str]], right: list[tuple[str, str]]):
        a, b = parts.pieces(FORM, left), parts.pieces(FORM, right)
        old = mass.own_layout([mass.Token(word) for _, _, words in a for word in words])
        new = mass.carried_layout(old, [mass.Token(word) for _, _, words in b for word in words])
        shown = tuple("".join(mass._shown(line) + "\n" for line in lines) for lines in (old, new))
        with tempfile.TemporaryDirectory(prefix="mass-words-") as folder:
            runs = parts.git_words(Path(folder), [shown])[0]
        return parts.segments(runs, a, b), parts.tally(runs, parts._kinds(a), parts._kinds(b))

    def test_spelling_wording_and_directions_are_three_things(self):
        runs, counted = self.compared([("p", "seruitutis nostræ, placatus accipias"), ("d", "Iungit manus.")],
                                      [("p", "servitutis nostrae placatus suscipias"), ("d", "Extendit manus.")])
        self.assertEqual(counted, (1, 1))
        self.assertEqual({run[0] for run in runs}, {"s", "=", "w", "d", "=d"})
        self.assertIn(["w", "accipias", "suscipias"], runs)

    def test_a_cross_is_a_gesture_and_not_a_word_of_the_prayer(self):
        _, counted = self.compared([("p", "haec dona")], [("p", "haec ✠ dona")])
        self.assertEqual(counted, (0, 1))

    def test_nothing_printed_is_lost(self):
        left, right = "Te ígitur, clementíssime Pater : per Iesum.", "TE igitur clementissime Pater, per Jesum Christum"
        runs, _ = self.compared([("p", left)], [("p", right)])
        self.assertEqual(" ".join(run[1] for run in runs if run[1]), left)
        self.assertEqual(" ".join(run[2] for run in runs if run[2]), right)


@unittest.skipIf(shutil.which("node") is None, "node is not installed")
class Compared(unittest.TestCase):
    """What a page may say of two printed books. The books here are constructed."""

    def shelf(self, old: dict, new: dict) -> dict:
        made = {name: {path: parts.pieces(FORM, lines) for path, lines in book.items()} for name, book in (("x/1", old), ("x/2", new))}
        both = [path for path in old if path in new]
        with tempfile.TemporaryDirectory() as held:
            found = parts.git_words(Path(held), [tuple("".join(f"{w}\n" for _, _, ws in made[name][path] for w in ws) for name in ("x/1", "x/2")) for path in both])
        pairs = {}
        for path, runs in zip(both, found):
            flat, i, j = [], 0, 0
            for kind, a, b in runs:
                flat += [i, a, j, b] if kind == "~" else []
                i, j = i + a, j + b
            pairs[path] = [*parts.tally(runs, *(parts._kinds(made[name][path]) for name in ("x/1", "x/2"))), *flat]
        return {"id": "x", "books": [{"id": name, "use": "x", "name": name} for name in made], "pairs": {"x/1|x/2": pairs}, "_printed": made,
                "_states": {name: SimpleNamespace(units={path: None for path in book}) for name, book in made.items()}}

    def cell(self, old: dict, new: dict, units=("end/*",)) -> dict | None:
        use = {"parts": [{"id": "end", "units": list(units)}]}
        return parts.text_cells(use, "x", self.shelf(old, new))["x/2"].get("end")

    def test_a_word_changed_within_a_prayer_adds_and_removes_no_prayer(self):
        cell = self.cell({"end/placeat": [("p", "Placeat tibi.")]}, {"end/placeat": [("p", "Placeat tibi. Amen.")]})
        self.assertEqual((cell["state"], cell["words"]), ("reworded", 1))
        self.assertIn("“Amen” is added", cell["says"])

    def test_a_whole_prayer_gained_is_added(self):
        cell = self.cell({"end/a": [("p", "Placeat tibi.")]}, {"end/a": [("p", "Placeat tibi.")], "end/b": [("p", "Deo gratias.")]})
        self.assertEqual((cell["state"], cell["words"]), ("added", 2))

    def test_a_direction_that_changes_or_moves_is_no_change_of_words(self):
        old = {"end/r": [("d", "Hic genuflectit.")], "end/a": [("p", "Placeat tibi.")], "end/b": [("p", "Deo gratias.")]}
        new = {"end/a": [("p", "Placeat tibi.")], "end/b": [("p", "Deo gratias.")], "end/r": [("d", "Hic stat.")]}
        self.assertEqual((self.cell(old, new)["state"], self.cell(old, new)["words"]), ("rubric", 0))

    def test_a_section_nobody_read_in_a_book_gives_no_statement(self):
        self.assertIsNone(self.cell({"end/a": [("p", "Placeat tibi.")]}, {"start/a": [("p", "Introibo.")]}))

    def test_supplied_words_leave_the_printed_ones_as_they_are(self):
        made = parts.pieces(FORM, [("d", "Legit:"), ("p", "In principio")])
        whole = [*(word for piece in made for word in piece[2]), "erat", "verbum"]
        out = parts.filled(made, whole)
        self.assertEqual([one[:2] for one in out], [("d", "Legit:"), ("p", "In"), ("p", "principio"), ("p", "erat"), ("p", "verbum")])
        self.assertEqual([word for piece in out for word in piece[2]], whole)


class Page(unittest.TestCase):
    """The page draws the build's word runs; these are the few sums it does itself."""

    def ask(self, expression: str):
        page = (ROOT / "src/web/browser/history/mass.js").read_text(encoding="utf-8")
        script = "const window = globalThis; window.Triptych = {};" + page + (
            f"\nconst model = window.MassPages.model; process.stdout.write(JSON.stringify({expression}));")
        run = subprocess.run(["node", "-e", script], capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_two_texts_are_merged_in_either_order(self):
        shelf = {"texts": {"a": {"p": [["p", "Hanc", "seruitutis", "tibi"]]}, "b": {"p": [["p", "Hanc", "servitutis", "tibique", "amen"]]}},
                 "pairs": {"a|b": {"p": [2, 0, 2, 1, 2, 2]}}}
        words = lambda left, right: self.ask(
            f"model.merged({json.dumps(shelf)}, '{left}', '{right}', 'p').pieces.map(one => [one.side, one.word, one.was || ''])")
        self.assertEqual(words("a", "b"), [["=", "Hanc", ""], ["=", "servitutis", "seruitutis"], ["-", "tibi", ""],
                                           ["+", "tibique", ""], ["+", "amen", ""]])
        self.assertEqual(words("b", "a"), [["=", "Hanc", ""], ["=", "seruitutis", "servitutis"], ["-", "tibique", ""],
                                           ["-", "amen", ""], ["+", "tibi", ""]])

    def test_an_uncompared_pair_is_not_drawn_as_the_same(self):
        shelf = {"texts": {"a": {"p": [["p", "Hanc"]]}, "b": {"p": [["p", "Hanc"]]}}, "pairs": {}}
        self.assertIsNone(self.ask(f"model.merged({json.dumps(shelf)}, 'a', 'b', 'p')"))

    def test_years_gaps_and_order(self):
        self.assertEqual(self.ask("[model.years({from: '2000', to: '1500'}), model.years({from: '1500', to: ''}), model.years({from: 'x', to: ''})]"),
                         [[1500, 2000], [1500, None], [None, None]])
        self.assertEqual(self.ask("[model.gapBefore({date: '1634'}, {date: '1714'}), model.gapBefore({date: '1604'}, {date: '1634'}), model.gapBefore(undefined, {date: '1634'})]"),
                         ["80 years with no change recorded", "", ""])
        self.assertEqual(self.ask("Array.from(model.strays(['a', 'b', 'c', 'd'], [['a', 'c', 'd', 'b'], ['a', 'b', 'c', 'd']]))"), ["b"])

    def test_mass_js_kind_and_basis_cover_backend_contracts(self):
        import _eucharistic_history as history
        maps = self.ask("{kind: Object.keys(model.KIND), basis: Object.keys(model.BASIS)}")
        self.assertTrue(set(history.RELATIONSHIP_KINDS).issubset(set(maps["kind"])),
                        f"mass.js KIND missing: {set(history.RELATIONSHIP_KINDS) - set(maps['kind'])}")
        expected_basis = set(parts.LEVELS.values()) | {"act", "unread-act", "books"}
        self.assertTrue(expected_basis.issubset(set(maps["basis"])),
                        f"mass.js BASIS missing: {expected_basis - set(maps['basis'])}")
        labels = self.ask("[model.kindOf({kind: 'edition-succession', certainty: 'sourced'}), "
                          "model.kindOf({kind: 'edition-succession', certainty: 'disputed'}), "
                          "model.kindOf({kind: 'unseen-future-kind', certainty: 'sourced'})]")
        self.assertEqual(labels[0], "Later edition of the same book")
        self.assertTrue(labels[1].startswith("Perhaps:"))
        self.assertEqual(labels[2], "Unseen future kind")

    def test_multi_change_tooltip_is_capped(self):
        many = [{"says": f"Change sentence number {i} describes a liturgical detail in the missal."} for i in range(18)]
        tip = self.ask(f"model.tipText('Collect', {json.dumps(many)})")
        self.assertLessEqual(len(tip), 320)
        self.assertIn("(+16 more — open to read)", tip)
        self.assertTrue(tip.startswith("Collect. "))


class Dates(unittest.TestCase):
    def test_a_short_date_keeps_the_doubt_of_the_record(self):
        for start, end, said, short in (
                (1604, None, "1604", "1604"), (1762, 1763, "1762-1763", "1762–1763"), (None, None, "undated", "Date not known"),
                (1, 100, "first century", "1st century"), (101, 200, "second century", "2nd century"),
                (201, 300, "third century", "3rd century"), (1101, 1200, "twelfth century", "12th century"),
                (1701, 1800, "eighteenth century, from about 1729", "18th century"),
                (2001, 2100, "twenty-first century", "21st century"),
                (1901, 2100, "twentieth and twenty-first centuries", "20th–21st century"),
                (780, 800, "about 780-800", "about 780–800"),
                (1244, 1300, "after 1244", "after 1244")):
            with self.subTest(said=said):
                self.assertEqual(parts._years({"start_year": start, "end_year": end, "date_label": said}), short)


def constructed_page(use: str, *cells: dict) -> dict:
    """One use with one event for each cell: (year, part, state, sentence)."""
    return {"id": use, "parts": [{"id": "creed", "name": "Creed"}, {"id": "canon", "name": "Canon"}],
            "events": [{"id": str(year), "date": f"{year:04d}", "when": str(year), "title": f"The book of {year}",
                        "changes": [{"part": part, "state": state, "says": says}]} for year, part, state, says in cells]}


class Chooser(unittest.TestCase):
    """The list of pages, and the list of Churches."""
    def test_pages_stand_by_group_and_title(self):
        uses = [{"id": one, "group": group, "title": title} for one, group, title in
                (("lyon", "Places", "Lyon"), ("books", "Roman", "First books"), ("roman", "Roman", "Roman"), ("north", "Places", "The North"), ("cologne", "Places", "Cologne"))]
        data = {"default_use": "roman", "groups": ["Roman", "Places"]}
        self.assertEqual([use["id"] for use in parts.in_groups(data, uses)], ["roman", "books", "cologne", "lyon", "north"])
        with self.assertRaisesRegex(parts.MassPartsError, "its group is not in `groups`"):
            parts.in_groups({**data, "groups": ["Roman"]}, uses)

    def test_a_church_of_today_rests_on_an_event(self):
        uses = [constructed_page("east", (512, "creed", "added", "The Creed is said."))]
        row = {"name": "Eastern Church", "group": "Roman", "at": "east/512", "today": "The book of 512."}
        made, = parts.in_communion({"churches": [row]}, uses)
        self.assertEqual((made["use"], made["at"]), ("east", "512.creed"))
        for rows, words in (([{**row, "at": "east/600"}], "no event"), ([row, row], "stands twice"), ([{**row, "today": ""}], "today is required")):
            with self.subTest(words=words), self.assertRaisesRegex(parts.MassPartsError, words):
                parts.in_communion({"churches": rows}, uses)


class Threads(unittest.TestCase):
    """Stories and themes are told in the sentences of the rows, and add none."""
    THEMES = [{"id": "creed", "title": "The Creed", "about": "Said.", "parts": ["creed"]},
              {"id": "prayer", "title": "The great prayer", "about": "Said.", "parts": ["canon"]}]

    def setUp(self):
        self.uses = [constructed_page("east", (512, "creed", "added", "The Creed is said."), (900, "canon", "base", "Read in full.")),
                     constructed_page("west", (589, "creed", "added", "The people say it."), (512, "creed", "added", "The Creed is said."),
                                      (1014, "canon", "rubric", "It is said aloud."))]

    def story(self, *steps, **row):
        return {"stories": [{"id": "s", "title": "T", "one_sentence": "One.", "certainty": "Sure.", "steps": list(steps), **row}],
                "themes": self.THEMES}

    def test_a_story_takes_the_sentence_and_the_theme_of_its_rows(self):
        # The steps are given out of order and told by year.
        made, = parts.stories(self.story({"at": "west/1014.canon"}, {"at": "east/512.creed"}, {"at": "west/589.creed"}), self.uses)
        self.assertEqual([step["says"] for step in made["steps"]], ["The Creed is said.", "The people say it.", "It is said aloud."])
        self.assertEqual(made["theme"], "creed")
        made, = parts.stories(self.story({"at": "east/512.creed"}, theme="prayer"), self.uses)
        self.assertEqual(made["theme"], "prayer")

    def test_a_step_names_one_sentence(self):
        for step in ({"at": "east/600.creed"}, {"at": "east/512.creed", "says": "Another"}):
            with self.subTest(step=step), self.assertRaisesRegex(parts.MassPartsError, "one with a sentence is needed"):
                parts.stories(self.story(step), self.uses)

    def test_one_decision_on_two_pages_is_one_line_by_year(self):
        creed, prayer = parts.themes({"themes": self.THEMES}, self.uses)
        self.assertEqual([(row["when"], [seat[0] for seat in row["seats"]]) for row in creed["rows"]],
                         [("512", ["east", "west"]), ("589", ["west"])])
        self.assertEqual([row["says"] for row in prayer["rows"]], ["It is said aloud."])  # a book read in full is no change

    def test_a_theme_may_add_a_row_of_another_part(self):
        extra = [{**self.THEMES[0], "also": [{"at": "west/1014.canon", "says": "It is"}]}, self.THEMES[1]]
        self.assertEqual([row["when"] for row in parts.themes({"themes": extra}, self.uses)[0]["rows"]], ["512", "589", "1014"])
        with self.assertRaisesRegex(parts.MassPartsError, "one with a sentence is needed"):
            parts.themes({"themes": [{**extra[0], "also": [{"at": "west/1015.canon"}]}, extra[1]]}, self.uses)

    def test_every_part_has_one_theme(self):
        for themes, words in (([self.THEMES[0]], "is in no theme"), ([*self.THEMES, {**self.THEMES[0], "id": "x"}], "is in two themes"),
                              ([{**self.THEMES[0], "parts": ["creed", "peace"]}, self.THEMES[1]], "no page has the part")):
            with self.subTest(words=words), self.assertRaisesRegex(parts.MassPartsError, words):
                parts.themes({"themes": themes}, self.uses)
        wins = [{**self.THEMES[0]}, {**self.THEMES[1], "parts": ["canon", "west/creed"]}]
        self.assertEqual(parts.theme_of({"themes": wins}, "west", "creed"), "prayer")
        self.assertEqual(parts.theme_of({"themes": wins}, "east", "creed"), "creed")


class SharedInputs(unittest.TestCase):
    ROWS = [{"path": f"src/{name}.toml", "sha256": name * 64, "byte_size": 1} for name in "abcdef"]

    def test_every_comparison_finds_its_own_list_again(self):
        a, b, c, d, e, f = self.ROWS
        lists = [[a, b, c, f], [b, d, e], [a, b, c, f], [f, a], []]
        payloads = [{"id": str(at), "inputs": list(rows)} for at, rows in enumerate(lists)]
        shared = parts.share_inputs(payloads, "comparison-inputs.json.gz")
        self.assertEqual(shared["files"], self.ROWS)
        self.assertEqual(len(shared["sets"]), 4)
        for payload, rows in zip(payloads, lists):
            self.assertNotIn("inputs", payload)
            place = payload["input_set"]
            self.assertEqual((place["path"], place["count"]), ("comparison-inputs.json.gz", len(rows)))
            self.assertEqual([row for first, end in shared["sets"][place["set"]] for row in shared["files"][first:end]], rows)

    def test_two_stamps_of_one_file_are_refused(self):
        with self.assertRaisesRegex(parts.MassPartsError, "disagree about the source file src/a.toml"):
            parts.share_inputs([{"inputs": [self.ROWS[0]]}, {"inputs": [self.ROWS[0] | {"byte_size": 2}]}], "x.json")


@unittest.skipUnless((ROOT / parts.INVENTORY).is_file(), "the inventory is not in the repository yet")
class TrackedInventory(unittest.TestCase):
    def test_every_row_agrees_with_its_record(self):
        self.assertTrue(parts.check_rows(parts.load(ROOT / parts.INVENTORY), parts.Records(ROOT)))

    def test_every_connection_resolves(self):
        path = ROOT / parts.CONNECTIONS
        if not path.is_file():
            self.skipTest("the connections are not in the repository yet")
        parts.load_connections(path, parts.relationship_table(ROOT / parts.RELATIONSHIPS)[0])


if __name__ == "__main__":
    unittest.main()
