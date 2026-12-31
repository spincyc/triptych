"""Contract `proper-study-v7`: a shared registry is sealed by the rows a guide uses."""
from __future__ import annotations

import copy
import json
import shutil
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _proper_publish as publish
import _proper_study as study

NATIVITY = "liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord"
DAWN = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/"
        "pc-s05-nativity-of-the-lord-abc-dawn")
ORDINARY = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/"
            "pc-s51-twenty-fifth-sunday-in-ordinary-time-year-a")
IMMACULATE = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/general-calendar/"
              "pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc")
POSTCONCILIAR = "src/sources/calendars/postconciliar/"
CONTRACT = study.USED_ROWS_CONTRACT
SCRATCH = ROOT / ".scratch/authoring-pipeline"
INVENTORIES = "src/sources/inventories/"
COMMENTARY = "src/sources/commentary/"
STAMP = "**Last revised (UTC):** 2026-12-30T23:08:26Z"


def names_of(document: str, provider: str = "claude", **options) -> study.UsedNames:
    leaf = ROOT / "src" / provider / document
    records = [path for directory in study.LEAF_EVIDENCE for path in (leaf / directory).rglob("*")
               if path.is_file() and "evaluations" not in path.parts]
    return study.UsedNames(ROOT, leaf, records, **options)


class RegistryRows(unittest.TestCase):
    """Real leaves, read in place; only the parsed registry is changed, in memory."""

    @classmethod
    def setUpClass(cls):
        cls.names = {document: names_of(document) for document in (NATIVITY, DAWN, ORDINARY, IMMACULATE)}

    def digest(self, registry: str, document: str, change=None) -> str:
        path = ROOT / registry
        data = study._registry(ROOT, path)
        if change is not None:
            change(data)
        with patch.object(study, "_registry", return_value=data):
            return study.registry_rows_digest(ROOT, path, self.names[document])

    def assert_rows(self, registry: str, document: str, rows, unused, used, change=None):
        """Adding, changing and moving unused rows keeps the digest; a used row's change moves it."""
        change = change or (lambda row: row.__setitem__("note", "changed by the test"))
        before = self.digest(registry, document)

        def only(wanted, edit):
            def apply(data):
                held = rows(data)
                index = next(index for index, row in enumerate(held) if wanted(row))
                edit(held, index)
            return apply

        def added(held, index):
            row = copy.deepcopy(held[index])
            change(row)
            held.insert(0, row)

        with self.subTest(registry=registry):
            self.assertEqual(before, self.digest(registry, document, only(unused, added)))
            self.assertEqual(before, self.digest(
                registry, document, only(unused, lambda held, index: change(held[index]))))
            self.assertEqual(before, self.digest(
                registry, document, only(unused, lambda held, index: held.pop(index))))
            self.assertEqual(before, self.digest(registry, document, lambda data: rows(data).reverse()))
            self.assertNotEqual(before, self.digest(
                registry, document, only(used, lambda held, index: change(held[index]))))
            self.assertNotEqual(before, self.digest(
                registry, document, only(used, lambda held, index: held.pop(index))))

    def test_author_standing_is_sealed_by_the_authors_named(self):
        self.assert_rows(INVENTORIES + "author-standing-v1.toml", NATIVITY, lambda data: data["persons"],
                         lambda row: row["id"] == "john-henry-blunt", lambda row: row["id"] == "augustine")

    def test_an_author_without_a_namespace_is_found_by_name(self):
        names = copy.copy(self.names[NATIVITY])
        self.assertFalse(names.uses("author", ["Hrabanus Fictus"]))
        names.words = " as hrabanus fictus says "
        self.assertTrue(names.uses("author", ["Hrabanus  Fictus"]))
        self.assertFalse(names.uses("author", ["Hrabanus Fict"]))

    def test_mass_keyed_ledgers_are_sealed_by_this_mass(self):
        for registry in ("roman-1962-proper-latin-provenance-v1.toml", "roman-1962-proper-translations-v1.toml"):
            self.assert_rows(INVENTORIES + registry, NATIVITY, lambda data: data["entries"],
                             lambda row: row["mass"] == "advent-1",
                             lambda row: row["mass"] == "nativitate-domini-octave")

    def test_the_calendar_is_sealed_by_this_mass(self):
        self.assert_rows("src/sources/calendars/roman-1962/propers.yaml", NATIVITY,
                         lambda data: data["sections"]["christological"]["masses"],
                         lambda row: row["key"] == "epiphania-domini",
                         lambda row: row["key"] == "nativitate-domini-octave")

    def test_a_formula_key_finds_its_calendar_row(self):
        # This chronology states `PC-S05-ABC-DAWN`, which is no key of the calendar.
        self.assertIn("nativity", self.names[DAWN].masses)
        self.assert_rows("src/sources/calendars/postconciliar/propers.yaml", DAWN,
                         lambda data: data["sections"]["seasonal"]["masses"],
                         lambda row: row["key"] == "ot-20", lambda row: row["key"] == "nativity")

    def test_a_general_calendar_feast_finds_its_row_by_its_date(self):
        # The guide is `PC-G03`; the calendar knows the day as `pc-12-08`.
        own = "immaculate-conception-blessed-virgin-mary"
        self.assertEqual(self.names[IMMACULATE].own_rows, {own})
        self.assert_rows(POSTCONCILIAR + "propers.yaml", IMMACULATE,
                         lambda data: data["sections"]["marian"]["masses"],
                         lambda row: row["key"] == "our-lady-fatima", lambda row: row["key"] == own)
        saints = names_of(IMMACULATE.rpartition("/")[0] + "/pc-r07-all-saints-abc", "gpt")
        self.assertEqual(saints.own_rows, {"all-saints"})

    def test_a_declared_calendar_without_this_mass_is_refused(self):
        path = ROOT / POSTCONCILIAR / "propers.yaml"
        data = study._registry(ROOT, path)
        masses = data["sections"]["marian"]["masses"]
        masses[:] = [row for row in masses if row.get("registry") != "pc-12-08"]
        with patch.object(study, "_registry", return_value=data):
            names = names_of(IMMACULATE)
            with self.assertRaisesRegex(ValueError, f"{IMMACULATE}.*no row for its own Mass, PC-G03"):
                study.registry_rows_digest(ROOT, path, names)

    def test_rubrics_that_assign_by_pattern_or_rank_are_sealed(self):
        rubrics = POSTCONCILIAR + "rubrics.yaml"
        self.assert_rows(rubrics, ORDINARY, lambda data: data["assignment"],
                         lambda row: row.get("key_matches", "").startswith("^holy-"),
                         lambda row: row.get("key_matches") == r"^ot-\d+$")
        self.assertNotEqual(self.digest(rubrics, ORDINARY), self.digest(
            rubrics, ORDINARY, lambda data: next(row for row in data["assignment"] if row.get("dated")
                                                 and row["rank"] == "Memorial").update(basis="changed")))

    def test_a_range_of_chapters_is_used_through_its_last(self):
        names = copy.copy(self.names[NATIVITY])
        names.chapters, names.books = {("Is", 60)}, {"Is"}
        for first, last, used in ((56, 66, True), (60, 61, True), (59, 60, True), (61, 66, False), (40, 59, False)):
            with self.subTest(first=first, last=last):
                self.assertEqual(names.uses("scripture", {"book": "Is", "chapter": first, "through": last}), used)
        self.assertFalse(names.uses("scripture", {"book": "Is", "chapter": 56}))

    def test_a_shared_formulary_brings_the_masses_it_names(self):
        with tempfile.TemporaryDirectory(dir=scratch()) as directory:
            shared = Path(directory) / "verified.md"
            shared.write_text("Its Preface is that of `all-saints`; the ascension is only mentioned.\n")
            names = names_of(DAWN, formularies=[shared])
        self.assertEqual(names.masses, self.names[DAWN].masses | {"all-saints"})
        self.assertEqual(names.ids, self.names[DAWN].ids)

    def test_commentary_loci_are_sealed_by_the_passages_named(self):
        used = self.names[NATIVITY].ids
        self.assert_rows(COMMENTARY + "fragment-loci/Tit.yaml", NATIVITY, lambda data: data["fragments"],
                         lambda row: row["passage_id"] not in used, lambda row: row["passage_id"] in used)

    def test_the_passage_index_is_sealed_by_the_appointed_chapters(self):
        self.assert_rows(COMMENTARY + "passage-commentary-index.yaml", NATIVITY, lambda data: data["passages"],
                         lambda row: row["passage"] == "1 Chronicles 29", lambda row: row["passage"] == "Titus 2")

    def test_containment_keeps_only_the_constituents_used(self):
        registry = INVENTORIES + "source-containment-v1.toml"
        names = self.names[NATIVITY]
        whole = {row["id"]: row for row in study._registry(ROOT, ROOT / registry)["containers"]}
        kept = study.registry_selection(ROOT, ROOT / registry, names)["containers"]
        self.assertTrue(kept)
        for row in kept:
            for constituent in row.get("constituents", []):
                self.assertIn(constituent["work_id"], names.ids)
        partial = next(row for row in kept if len(row.get("constituents", []))
                       < len(whole[row["id"]].get("constituents", [])))
        before = self.digest(registry, NATIVITY)

        def change(wanted):
            def apply(data):
                held = next(row for row in data["containers"] if row["id"] == partial["id"])
                next(row for row in held["constituents"] if wanted(row["work_id"]))["note"] = "changed"
            return apply

        self.assertEqual(before, self.digest(registry, NATIVITY, change(lambda work: work not in names.ids)))
        if partial["constituents"]:
            self.assertNotEqual(before, self.digest(registry, NATIVITY, change(lambda work: work in names.ids)))

    def test_chronology_corpus_is_sealed_by_event_and_chapter(self):
        self.assert_rows("src/sources/chronology/bindings.yaml", DAWN, lambda data: data["bindings"],
                         lambda row: row["scope"] == {"book": "2Kings", "chapter": 7, "first": 1, "last": 17},
                         lambda row: self.names[DAWN].uses("scripture", row["scope"]))

    def test_dates_and_counts_are_not_sealed_but_reading_rules_and_new_tables_are(self):
        registry = COMMENTARY + "fragment-loci/Tit.yaml"
        before = self.digest(registry, NATIVITY)
        self.assertEqual(before, self.digest(registry, NATIVITY, lambda data: data.update(updated="2030-01-01")))
        for change in ({"numbering": "hebrew"}, {"unknown_table": [{"a": 1}]}):
            self.assertNotEqual(before, self.digest(registry, NATIVITY, lambda data: data.update(change)))

    def test_every_listed_registry_can_be_read(self):
        """A table that was renamed would otherwise be sealed whole, or not at all, in silence."""
        for pattern, tables in study.REGISTRY_ROWS.items():
            for path in sorted(ROOT.glob(pattern))[:1]:
                data = study._registry(ROOT, path)
                with self.subTest(registry=pattern):
                    held = [table for table in tables if table.split(".")[0] in data]
                    self.assertTrue(held)
                    study.registry_selection(ROOT, path, self.names[NATIVITY])

    def test_an_edition_registry_is_sealed_by_its_row(self):
        path = ROOT / "src/claude" / DAWN.split("/propers/")[0] / "propers/registry/formula-dispositions.md"
        text = path.read_text()
        self.assertTrue(study.sealed_by_rows(path.relative_to(ROOT).as_posix()))
        with tempfile.TemporaryDirectory(dir=scratch()) as directory:
            page = Path(directory) / path.name

            def digest(changed: str) -> str:
                page.write_text(changed)
                return study._canonical(study._edition_registry_selection(page, self.names[DAWN]))

            before = digest(text)
            own = next(line for line in text.splitlines() if f"`{DAWN.rpartition('/')[2]}`" in line)
            other = next(line for line in text.splitlines() if "`pc-s01-first-sunday-of-advent-year-b`" in line)
            self.assertEqual(before, digest(text.replace(other, other + "\n" + other.replace("-b`", "-c`"))))
            self.assertEqual(before, digest(text.replace("evaluated 2026-09-19;", "evaluated 2026-09-19; `PC-S59-A`, new;")))
            self.assertNotEqual(before, digest(text.replace(own, own.replace("adopted", "refused"))))

    def test_what_no_list_names_stays_whole(self):
        for name in (INVENTORIES + "lasance-new-roman-missal-rights-v1.toml", COMMENTARY + "formulary-loci.yaml",
                     "src/sources/works/augustine/confessiones/work.toml", INVENTORIES + "made-up-v1.toml",
                     f"src/claude/{DAWN.split('/propers/')[0]}/propers/temporal/shared/formularies/"
                     "pc-s05-nativity-of-the-lord/propers/verified.md"):
            self.assertFalse(study.sealed_by_rows(name), name)


def scratch() -> Path:
    SCRATCH.mkdir(parents=True, exist_ok=True)
    return SCRATCH


class ResearchSeal(unittest.TestCase):
    """One whole v7 research seal of a real leaf, and the same after a registry has grown."""

    def seal(self) -> dict:
        return study.review_inputs(ROOT, "claude", DAWN, "research", review_contract=CONTRACT, mode="source")

    def test_an_unrelated_guide_leaves_the_seal_equal(self):
        before = self.seal()
        self.assertEqual(before["review_contract"], CONTRACT)
        declared = tomllib.loads((ROOT / "src/claude" / DAWN / "research/review-dependencies.toml").read_text())["paths"]
        registries = {name for name in declared if study.sealed_by_rows(name)}
        self.assertTrue(registries)
        self.assertLessEqual(registries, set(before["registry_rows"]))
        self.assertFalse(set(before["registry_rows"]) & set(before["files"]))
        for name in before["registry_rows"]:
            self.assertRegex(before["registry_rows"][name], r"\A[0-9a-f]{64}\Z")
        # The formulary this Mass shares with its sister Masses is its own evidence: whole.
        self.assertTrue(any("/temporal/shared/formularies/pc-s05-" in name for name in before["files"]))

        real = study._registry
        standing = ROOT / INVENTORIES / "author-standing-v1.toml"

        def with_person(edit):
            def read(root, path):
                data = real(root, path)
                if path == standing:
                    edit(data["persons"])
                return data
            return patch.object(study, "_registry", side_effect=read)

        with with_person(lambda persons: persons.append(
                {"id": "nobody", "namespaces": ["nobody"], "name": "Nemo Ignotus", "names": ["Nemo Ignotus"]})):
            self.assertEqual(before, self.seal())
        with with_person(lambda persons: next(
                row for row in persons if row["id"] == "augustine").update(standing="changed")):
            after = self.seal()
        self.assertEqual({name for name in after["registry_rows"]
                          if after["registry_rows"][name] != before["registry_rows"][name]},
                         {standing.relative_to(ROOT).as_posix()})
        self.assertEqual({**after, "registry_rows": None}, {**before, "registry_rows": None})

    def test_the_shared_formulary_is_read_for_the_masses_it_names(self):
        with patch.object(study, "UsedNames", wraps=study.UsedNames) as names:
            self.seal()
        shared = {path.name for path in names.call_args.kwargs["formularies"]
                  if "/shared/formularies/pc-s05-" in path.as_posix()}
        self.assertIn("verified.md", shared)

    def test_the_contract_is_for_source_publication(self):
        with self.assertRaisesRegex(ValueError, "--mode source"):
            study.review_inputs(ROOT, "claude", DAWN, "research", review_contract=CONTRACT)
        with self.assertRaisesRegex(ValueError, "applies only to research, study, synthesis and homily"):
            study.review_inputs(ROOT, "claude", DAWN, "web", review_contract=CONTRACT, mode="source")


class DocumentSeals(unittest.TestCase):
    """The study, synthesis and homily seals of a real leaf, copied so that it can be edited."""

    RUN = "0123456789abcdef"

    def setUp(self):
        temporary = tempfile.TemporaryDirectory(dir=scratch())
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.leaf = self.root / "src/claude" / NATIVITY
        shutil.copytree(ROOT / "src/claude" / NATIVITY, self.leaf,
                        ignore=shutil.ignore_patterns("evaluations"))
        shutil.copytree(ROOT / "src/common", self.root / "src/common")
        for edition in study.EDITIONS:
            page = publish.run_page(self.root, self.RUN, "claude", NATIVITY, edition)
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(f"# The {edition} page\n\n{STAMP}\n\nRights.\n")

    def seal(self, review: str, **options) -> dict:
        options = {"review_contract": CONTRACT, "mode": "source", "run_id": self.RUN, **options}
        return study.review_inputs(self.root, "claude", NATIVITY, review, **options)

    def seals(self) -> dict[str, dict]:
        return {review: self.seal(review) for review in ("study", "synthesis", "homily")}

    def moved(self, before: dict[str, dict]) -> set[str]:
        after = self.seals()
        return {review for review in before if before[review] != after[review]}

    def test_each_seal_holds_its_own_page_without_the_stamp(self):
        before = self.seals()
        for review, edition in (("study", "research"), ("synthesis", "synthesis"), ("homily", "homily")):
            page = publish.run_page(self.root, self.RUN, "claude", NATIVITY, edition)
            self.assertEqual(before[review]["pages"],
                             {page.relative_to(self.root).as_posix(): publish.page_digest(page)})
            page.write_text(page.read_text().replace("23:08:26Z", "16:23:53Z (uncommitted sources)"))
        self.assertEqual(self.moved(before), set())
        page = publish.run_page(self.root, self.RUN, "claude", NATIVITY, "synthesis")
        page.write_text(page.read_text().replace("Rights.", "Rights and more."))
        self.assertEqual(self.moved(before), {"synthesis"})

    def test_a_missing_run_or_page_is_refused_with_the_command_that_supplies_it(self):
        with self.assertRaisesRegex(ValueError, "--run-id"):
            self.seal("study", run_id=None)
        publish.run_page(self.root, self.RUN, "claude", NATIVITY, "homily").unlink()
        with self.assertRaisesRegex(ValueError, "convert --provider claude .* --edition homily"):
            self.seal("homily")
        self.seal("study")

    def test_without_the_contract_the_seal_keeps_its_shape(self):
        value = self.seal("study", review_contract=None, run_id=None)
        self.assertNotIn("pages", value)
        self.assertNotIn("review_contract", value)
        self.assertIn("presentation", value["component_contract"])

    def test_writing_one_edition_leaves_the_other_seals_unchanged(self):
        """The concise study and the homily are written at the same time, in shared files."""
        manifest = self.leaf / "proper-components.toml"
        publication = self.leaf / "publication.toml"
        metadata = self.leaf / "generation-metadata.tex"
        review = self.leaf / "research/production-review.md"
        whole = manifest.read_text()
        rows = whole.split("[[components]]")
        homily = [row for row in rows[1:] if 'modes = ["homily"]' in row]
        self.assertTrue(homily)
        lanes = homily[-1].partition("\n[[lanes]]")[1] + homily[-1].partition("\n[[lanes]]")[2]
        manifest.write_text("[[components]]".join(row for row in rows if row not in homily) + lanes)
        self.assertEqual(tomllib.loads(manifest.read_text())["lanes"], tomllib.loads(whole)["lanes"])
        declared = publication.read_text()
        head, marker, tail = declared.partition("[document.homily]")
        self.assertTrue(marker)
        publication.write_text(head)
        before = {name: self.seal(name) for name in ("study", "synthesis")}

        manifest.write_text(whole)
        publication.write_text(head + marker + tail)
        metadata.write_text(metadata.read_text() + "\\AIModelContribution{test-model}{effort=high}"
                            "{fixture (derive-homily)}\n")
        review.write_text(review.read_text() + "\nThe homily was written.\n")
        self.assertEqual(before, {name: self.seal(name) for name in before})

        homily_before = self.seal("homily")
        text = manifest.read_text()
        concise = next(row for row in text.split("[[components]]")[1:] if 'modes = ["synthesis"]' in row)
        manifest.write_text(text.replace(concise, concise.replace("depends_on = [", "depends_on = [ ")
                                         .replace('kind = "', 'kind = "changed-', 1)))
        publication.write_text(publication.read_text().replace("[document.synthesis]\n",
                                                               "[document.synthesis]\n# the concise study's own\n"))
        self.assertEqual(before["study"], self.seal("study"))
        self.assertNotEqual(before["synthesis"], self.seal("synthesis"))
        self.assertEqual(homily_before, self.seal("homily"))

    def test_a_pin_the_manifest_states_is_part_of_what_was_reviewed(self):
        before = self.seals()
        manifest = self.leaf / "proper-components.toml"
        manifest.write_text('future_contract = "stricter-v1"\n' + manifest.read_text())
        self.assertEqual(self.moved(before), {"study", "synthesis", "homily"})
        self.assertEqual(self.seal("study")["component_contract"]["future_contract"], "stricter-v1")


if __name__ == "__main__":
    unittest.main()
