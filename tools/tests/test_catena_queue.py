"""Acquisition identity is distinct from a holding, and a receipt from a fragment."""
import ast
import hashlib
import inspect
import json
import sys
import tempfile
import tomllib
from unittest.mock import patch
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import _catena_queue as queue


class TestQueueIdentities(unittest.TestCase):
    def test_reviewed_alias_is_author_scoped(self):
        aliases = {"review": {"same_authors": [{"author": "A", "also": "A senior"}],
                              "ambiguous_titles": [{"author": "A", "title": "Sermons", "reason": "Two collections."}],
                              "canonical_work_ids": [{"author": "A", "work": "Psalms", "work_id": "work.a.ps"}]},
                   "groups": [{"author": "A", "work": "Psalms", "titles": ["Psalms", "On Psalms"]}]}
        names = queue.Names(aliases)
        self.assertEqual(names.resolve("A senior", "On Psalms")[0], "work.a.ps")
        self.assertTrue(names.resolve("B", "Psalms")[0].startswith("lead:"))
        self.assertTrue(names.resolve("A", "Sermons")[0].startswith("lead:"))
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            names.identify("A", "On Psalms", "work.a.second")


class TestParagraphConcordance(unittest.TestCase):
    def test_two_english_labels_in_one_passage_remain_distinct(self):
        root = Path(__file__).resolve().parents[2]
        work = root / "src/sources/works/augustine/de-genesi-ad-litteram-imperfectus-liber"
        manifest = next(work.rglob("zycha-image-concordance-*/artifact.toml"))
        concordance = root / queue.read_toml(manifest)["path"]
        catalog = {"editions": {}, "artifacts": {}}
        expressions = {}
        register = queue.read_toml(root / queue.REGISTER)
        for row in register["expressions"]:
            if row["work_id"] != "work.augustine.de-genesi-ad-litteram-imperfectus-liber":
                continue
            eid = row["edition_id"]
            edition = next(p for p in work.glob("editions/*/edition.toml") if queue.read_toml(p)["id"] == eid)
            catalog["editions"][eid] = {"path": edition}
            aid = row["artifact_id"]
            artifact = next(p for p in edition.parent.glob("artifacts/*/artifact.toml") if queue.read_toml(p)["id"] == aid)
            catalog["artifacts"][aid] = {"path": artifact}
            assignments = {}
            for source in edition.parent.glob("passages/*.toml"):
                passage = queue.read_toml(source)
                assignments[passage["locus"]] = [passage["id"]]
            expressions[eid] = dict(row, admitted={**assignments, **row.get("bindings", {})}, non_exegetical={})
        result = queue.paragraph_concordance(root, {"path": manifest}, catalog, expressions)
        self.assertEqual(result["correspondences"], 63)
        data = tomllib.loads(concordance.read_text())
        first, second = [r for r in data["correspondences"] if r["english_locus"] in {"8.30", "9.30"}]
        self.assertEqual(first["english_passage_id"], second["english_passage_id"])
        self.assertNotEqual(first["latin_chapter"], second["latin_chapter"])
        second["english_text_lines"] = first["english_text_lines"]
        original = queue.read_toml
        with patch.object(queue, "read_toml", side_effect=lambda p: data if p == concordance else original(p)):
            with self.assertRaisesRegex(ValueError, "bounds for 9.30"):
                queue.paragraph_concordance(root, {"path": manifest}, catalog, expressions)


class TestCatalogueLeads(unittest.TestCase):
    def test_discovery_preserves_scope_and_requires_a_reproducible_search(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "historical.json").write_text('{"selection": "older acquisition"}')
            search = dict(id="edition", title="Edition catalogue", url="https://example.org/catalogue",
                          checked_on="2026-12-03", query="Genesis sermons", edition="2025")
            lead = dict(author="Disputed author", title="Two homilies", token="Gen", aliases=[],
                        bibliographic_locator="Vol. II", coverage_basis="Creation of humanity",
                        identity_limit="Authorship disputed", rights_limit="Edition requires review",
                        next_action="Compare the attribution in the introduction", source_ids=["edition"])
            audit = dict(schema="triptych-commentary-acquisition/v1", catalogues=[search], catalogue_leads=[lead])
            record = root / "research.json"
            record.write_text(json.dumps(audit))
            [(observed, evidence)] = queue.catalogue_leads(root)
            self.assertEqual(observed, lead)
            self.assertEqual(evidence["searches"], [search])
            self.assertNotIn("book_attributions", evidence)
            lead["source_ids"] = ["absent"]
            record.write_text(json.dumps(audit))
            with self.assertRaisesRegex(ValueError, "no matching search"):
                list(queue.catalogue_leads(root))


class TestCollectionRegister(unittest.TestCase):
    def test_zero_new_leads_multiple_editions_and_incomplete_queue_roster(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            directory = root / queue.BASE / "acquisitions"
            directory.mkdir(parents=True)
            path = directory / "book-search.json"
            audit = {"audited_on": "2026-12-03", "catalogues": [{"id": "edition"}],
                     "catalogue_leads": [], "bound": "The complete printed catalogue.",
                     "queue_review": {"command": "tools/tpt commentary-work-index queue --book Gen --json",
                                      "totals": {"queue_entries": 2}, "rows": [{"key": "one"}, {"key": "two"}]}}
            path.write_text(json.dumps(audit))
            verified = {"state": "all-units-and-edges-verified", "role": "original-english"}
            books = [{"token": t, "testament": "old", "name": name, "queue_entries": 2,
                      "scope": {"eligible": 1, "unreviewed": 1}, "admitted_passages": 3,
                      "verses_by_work_count": {"1": 1, "2": 2, "4": 3} if t == "Gen" else {"0": 2, "1": 4}}
                     for t, name in (("Gen", "Genesis"), ("Ex", "Exodus"))]
            payload = {"books": books, "works": [{"books": {"Gen": {}, "Ex": {}}, "expressions": [
                verified, dict(verified, role="english-translation"), dict(verified, state="pending")]}]}
            output = root / "docs" / "catena-collection.md"
            rendered = queue.collection_register(root, payload, output)
            self.assertIn("cover 1 of 2 books", rendered)
            self.assertIn("| **All books** | 12 | 2 | 5 | 2 | 3 |", rendered)
            self.assertLess(rendered.index("| Exodus | 6 | 2 | 4 | 0 | 0 |"),
                            rendered.index("| Genesis | 6 | 0 | 1 | 2 | 3 |"))
            self.assertIn("[2026-12-03](../src/sources/commentary/acquisitions/book-search.json)", rendered)
            self.assertIn("| Exodus (`Ex`) | Pending | 2 | 1 | 1 | 0 | 1 | 1 | 3 |", rendered)
            audit["queue_review"]["rows"] = [{"key": "one"}, {"key": "one"}]
            path.write_text(json.dumps(audit))
            with self.assertRaisesRegex(ValueError, "complete queue roster"):
                queue.collection_register(root, payload, output)


class TestExpression(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.body = self.root / "full.txt"
        self.body.write_text("Introduction. Full first question.")
        sha = hashlib.sha256(self.body.read_bytes()).hexdigest()
        (self.root / "artifact.toml").write_text(
            f'edition_id="edition.a"\nstorage="tracked"\nsha256="{sha}"\npath="full.txt"\n')
        self.library = {"editions": {"edition.a": {"work_id": "work.a", "language": "en", "path": "edition.toml"}},
                        "artifacts": {"artifact.a": {"path": "artifact.toml"}}, "segments": {}}
        (self.root / "passages").mkdir()
        self.passage, self.preface = "passage.a.question", "passage.a.intro"
        self.edge = {self.passage: {"work_id": "work.a", "extent": {"token": "Gen", "first_verse": 1}}}
        self.sha = {}
        for pid, unit in [(self.passage, "1"), (self.preface, "preface")]:
            path = self.root / "passages" / (unit + ".toml")
            path.write_text(f'id="{pid}"\nedition_id="edition.a"\nlocus="{unit}"\n'
                            'states=["inspected","verified"]\ntext="Retained words."\n')
            self.sha[pid] = hashlib.sha256(path.read_bytes()).hexdigest()
        self.non = {self.preface: {"passage_id": self.preface, "passage_sha256": self.sha[self.preface],
                                    "disposition": "no-scripture-commentary", "basis": "The author introduces the questions."}}
        self.row = {"work_id": "work.a", "edition_id": "edition.a", "artifact_id": "artifact.a", "sha256": sha,
                    "basis": "From the letter through the end of question 1.", "role": "english-translation",
                    "units": ["preface", "1"], "unit_basis": "Complete source order."}

    def evaluate(self):
        return queue.expression_progress(self.root, self.row, self.library, self.edge, self.non)

    def sign(self):
        units = self.row["reviewed"] = ["preface", "1"]
        by_unit = {"1": [(self.passage, self.sha[self.passage])], "preface": [(self.preface, self.sha[self.preface])]}
        self.row["review_sha256"] = queue.review_digest(units, by_unit, {**self.edge, **self.non}, self.row["sha256"])

    def test_multi_volume_receipt_checks_bytes_unit_partition_and_passage_ownership(self):
        other = self.root / "second.txt"
        other.write_text("The second volume.")
        second_sha = hashlib.sha256(other.read_bytes()).hexdigest()
        (self.root / "second.toml").write_text(
            f'edition_id="edition.a"\nstorage="tracked"\nsha256="{second_sha}"\npath="second.txt"\n')
        self.library["artifacts"]["artifact.b"] = {"path": "second.toml"}
        for unit, aid, pid in [("1", "artifact.a", self.passage), ("preface", "artifact.b", self.preface)]:
            name = self.root / "passages" / (unit + ".toml")
            name.write_text(name.read_text() + f'artifact_id="{aid}"\n')
            self.sha[pid] = hashlib.sha256(name.read_bytes()).hexdigest()
        self.non[self.preface]["passage_sha256"] = self.sha[self.preface]
        self.row["units"] = self.row["reviewed"] = ["1", "preface"]
        self.row["volumes"] = [
            {"artifact_id": "artifact.a", "sha256": self.row["sha256"], "units": ["1"]},
            {"artifact_id": "artifact.b", "sha256": second_sha, "units": ["preface"]}]
        by_unit = {"1": [(self.passage, self.sha[self.passage])], "preface": [(self.preface, self.sha[self.preface])]}
        self.row["review_sha256"] = queue.review_digest(
            self.row["reviewed"], by_unit, {**self.edge, **self.non}, self.row["volumes"])
        def read():
            return queue.expression_progress(self.root, self.row, self.library, self.edge, self.non)
        self.assertEqual(read()["volumes"], self.row["volumes"])
        self.row["volumes"][1]["units"] = ["1"]
        with self.assertRaisesRegex(ValueError, "overlapping"):
            read()
        self.row["volumes"][1]["units"] = ["preface"]
        self.row["bindings"] = {"1": [self.preface]}
        with self.assertRaisesRegex(ValueError, "outside its declared source volume"):
            read()
        self.row.pop("bindings")
        other.write_text("Changed second volume.")
        with self.assertRaisesRegex(ValueError, "volume bytes differ"):
            read()

    def test_anthology_credits_the_constituent_and_separates_unresolved_authorship(self):
        container = self.root / "work.toml"
        container.write_text('id="work.a"')
        self.library["works"] = {"work.a": {"path": "work.toml"},
                                 "work.b": {"responsible": "B", "title": "Homilies"}}
        part = {"work_id": "work.b", "author": "B", "title": "Homilies", "locator": "Scholium 1"}
        record = {"id": "work.a", "status": "partial", "manifest_sha256": hashlib.sha256(container.read_bytes()).hexdigest(),
                  "constituents": [part]}
        self.edge[self.passage].update(work_id="work.b", constituent_of="edition.a")
        hold = dict(self.non[self.preface], disposition="unresolved-author-or-work")
        scope = unittest.mock.Mock()
        scope.allowed_work.side_effect = lambda work_id: work_id == "work.b"
        self.row.update(review_constituents=True, reviewed=["preface", "1"])
        evidence = {self.preface: hold, self.passage: {"canonical": self.edge[self.passage], "containment": part}}
        by_unit = {"1": [(self.passage, self.sha[self.passage])], "preface": [(self.preface, self.sha[self.preface])]}
        self.row["review_sha256"] = queue.review_digest(self.row["reviewed"], by_unit, evidence, self.row["sha256"])

        def evaluate():
            return queue.expression_progress(self.root, self.row, self.library, self.edge, {},
                                             containers=[record], scope=scope, attribution_holds={self.preface: hold})
        result = evaluate()
        self.assertEqual(result["state"], "all-source-units-reviewed-with-attribution-holds")
        self.assertEqual(result["non_exegetical"], {})
        self.assertEqual(result["attribution_held"], {"preface": [self.preface]})
        self.assertEqual(result["admitted"], {"1": [self.passage]})
        for target, key, value in ((self.edge[self.passage], "constituent_of", "edition.other"),
                                   (record, "constituents", []), (record, "manifest_sha256", "0" * 64),
                                   (part, "author", "Unrelated"), (hold, "passage_sha256", "0" * 64)):
            with self.subTest(field=key), patch.dict(target, {key: value}), self.assertRaises(ValueError):
                evaluate()
        with patch.dict(self.row, {"review_constituents": False}), self.assertRaises(ValueError):
            evaluate()
        scope.allowed_work.side_effect = lambda _: False
        with self.assertRaises(ValueError):
            evaluate()

    def test_whole_source_and_published_fragments_do_not_close_unit_review(self):
        result = self.evaluate()
        self.assertEqual(result["pending"], ["preface", "1"])
        self.assertEqual(result["admitted"], {"1": [self.passage]})
        self.assertEqual(result["non_exegetical"], {"preface": [self.preface]})
        self.assertEqual(result["state"], "whole-source-acquired")
        self.sign()
        self.assertEqual(self.evaluate()["state"], "all-units-and-edges-verified")
        self.edge[self.passage]["extent"]["first_verse"] = 2
        with self.assertRaisesRegex(ValueError, "stale unit review"):
            self.evaluate()

    def test_a_withdrawn_translation_keeps_its_unit_and_changes_the_signature(self):
        self.sign()
        self.edge = {}
        def evaluate():
            return queue.expression_progress(self.root, self.row, self.library, self.edge, self.non, withdrawn=gone)
        gone = {}
        with self.assertRaisesRegex(ValueError, "binds a passage without|lacks inspected text"):
            evaluate()
        gone = {self.passage: {"replaced_by": "passage.b.question", "reason": "It reverses the meaning."}}
        with self.assertRaisesRegex(ValueError, "stale unit review checksum") as stale:
            evaluate()
        self.row["review_sha256"] = str(stale.exception)[-64:]
        result = evaluate()
        self.assertEqual(result["withdrawn"], {"1": [self.passage]})
        self.assertEqual((result["admitted"], result["state"]), ({}, "all-units-and-edges-verified"))

    def test_a_chapter_cut_finer_keeps_its_old_passage_and_its_whole_roster(self):
        self.sign()
        old = "passage.a.chapter"
        path = self.root / "passages/chapter.toml"
        path.write_text(f'id="{old}"\nedition_id="edition.a"\nlocus="1"\nstates=["inspected","verified"]\ntext="Retained words."\n')
        with self.assertRaisesRegex(ValueError, "omits edition passage"):
            self.evaluate()
        review = {"passage_id": old, "passage_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                  "disposition": "redundant-container", "basis": "The finer passage carries the words."}
        self.assertIn(review["disposition"], queue.SETTLED)
        self.non[old] = review
        with self.assertRaisesRegex(ValueError, "stale unit review checksum") as stale:
            self.evaluate()
        self.row["review_sha256"] = str(stale.exception)[-64:]
        result = self.evaluate()
        self.assertEqual((result["admitted"], result["state"]), ({"1": [self.passage]}, "all-units-and-edges-verified"))

    def test_native_review_signs_distinct_evidence_and_preserves_canonical_summary(self):
        finding = {"passage_id": self.passage, "passage_sha256": self.sha[self.passage],
                   "work_id": "work.a", "edition_id": "edition.a", "locus": "1",
                   "kind": "septuagint-native", "source_extent": {"physical_line_ranges": [[2, 2]]},
                   "addresses": [{"member": "Greek", "ordinal": 7, "evidence": "apparatus"}]}
        native = {self.passage: finding}
        self.row["reviewed"] = ["preface", "1"]
        assignments = {"preface": [(self.preface, self.sha[self.preface])], "1": [(self.passage, self.sha[self.passage])]}
        combined = {"canonical": self.edge[self.passage], "native": finding}
        self.row["review_sha256"] = queue.review_digest(
            self.row["reviewed"], assignments, {self.passage: combined, **self.non}, self.row["sha256"])
        both = queue.expression_progress(self.root, self.row, self.library, self.edge, self.non, native)
        self.assertEqual(both["admitted"], {"1": [self.passage]})
        self.assertEqual(both["native_admitted"], {"1": [finding]})
        with self.assertRaisesRegex(ValueError, "conflicting dispositions"):
            queue.expression_progress(self.root, self.row, self.library, self.edge,
                                      {**self.non, self.passage: self.non[self.preface]}, native)
        with self.assertRaisesRegex(ValueError, "stale unit review"):
            queue.expression_progress(self.root, self.row, self.library, {}, self.non, native)
        self.edge = {}
        self.row["review_sha256"] = queue.review_digest(
            self.row["reviewed"], assignments, {**native, **self.non}, self.row["sha256"])
        def evaluate():
            return queue.expression_progress(self.root, self.row, self.library, self.edge, self.non, native)
        result = evaluate()
        self.assertEqual(result["state"], "all-units-and-edges-verified")
        self.assertEqual(result["admitted"], {})
        self.assertEqual(result["non_exegetical"], {"preface": [self.preface]})
        self.assertEqual(result["native_admitted"], {"1": [finding]})
        finding["addresses"][0]["evidence"] = "running-text"
        with self.assertRaisesRegex(ValueError, "stale unit review checksum"):
            evaluate()
        finding["passage_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "stale or foreign"):
            evaluate()

    def test_signed_units_cannot_hide_a_registered_unreviewed_text(self):
        self.sign()
        (self.root / "passages" / "uncounted.toml").write_text(
            'id="passage.a.uncounted"\nedition_id="edition.a"\nlocus="2"\nstates=["inspected"]\ntext="Another question."\n')
        with self.assertRaisesRegex(ValueError, "omits edition passage"):
            self.evaluate()

    def test_gap_stays_open_and_can_be_resumed(self):
        self.row["gaps"] = {"preface": "Awaiting independent reading."}
        self.assertEqual(self.evaluate()["gaps"], self.row["gaps"])
        self.sign()
        with self.assertRaisesRegex(ValueError, "invalid unit roster"):
            self.evaluate()

    def test_external_whole_source_distinguishes_verified_bytes_from_cold_delivery(self):
        payload = self.body.read_bytes()
        self.body.unlink()
        entry = {"path": "full.txt", "sha256": self.row["sha256"], "bytes": len(payload),
                 "kind": "source-evidence", "media_type": "application/pdf"}
        with (self.root / "artifact.toml").open("a") as manifest:
            manifest.write(f'byte_size={len(payload)}\nmedia_type="application/pdf"\n')
        with patch.object(queue._artifact_store, "known_external", return_value=entry):
            cached = queue._artifact_store.cache_path(self.root, entry)
            self.assertEqual(self.evaluate()["delivery_state"], "declared-unhydrated")
            self.assertFalse(cached.exists())
            cached.parent.mkdir(parents=True)
            cached.write_bytes(payload)
            self.assertEqual(self.evaluate()["delivery_state"], "local-bytes-verified")
            cached.write_bytes(b"corrupt")
            with self.assertRaises(ValueError):
                self.evaluate()
            cached.unlink()
            entry["bytes"] += 1
            with self.assertRaisesRegex(ValueError, "delivery differs"):
                self.evaluate()
        with self.assertRaises(FileNotFoundError):
            self.evaluate()

    def test_stale_or_foreign_bytes_and_binding_fail_closed(self):
        self.non[self.preface]["passage_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "stale"):
            self.evaluate()
        self.non = {}
        self.row["bindings"] = {"preface": [self.preface]}
        with self.assertRaisesRegex(ValueError, "without reviewed text"):
            self.evaluate()
        self.body.write_text("New printing.")
        with self.assertRaisesRegex(ValueError, "bytes differ"):
            self.evaluate()

    def test_original_and_english_receipts_are_independent(self):
        self.row["role"] = "original"
        with self.assertRaisesRegex(ValueError, "role disagrees"):
            self.evaluate()
        self.row["role"] = "english-translation"
        self.library["editions"]["edition.a"]["work_id"] = "work.another"
        with self.assertRaisesRegex(ValueError, "unknown or foreign"):
            self.evaluate()


class TestQueueActions(unittest.TestCase):
    def test_every_action_branch_exists_in_priorities(self):
        tree = ast.parse(inspect.getsource(queue.action))
        returned = {
            node.value.value
            for node in ast.walk(tree)
            if isinstance(node, ast.Return)
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
        }
        self.assertGreaterEqual(len(returned), 13)
        self.assertEqual(returned - set(queue.PRIORITIES), set())

    def test_action_returns_review_constituent_attributions_for_attribution_held_work(self):
        base = {
            "scope": "eligible", "expressions": [], "work_id": None,
            "artifact_storage": {}, "segment_count": 0, "registered_passages": 0,
            "holding_candidates": {}, "books": {}, "containers": [],
        }
        held_row = {
            **base,
            "expressions": [{"pending": [], "units": ["1"], "gaps": {}, "role": "english-translation",
                             "attribution_held": {"1": ["passage.a.1"]}}],
        }
        result = queue.action(held_row)
        self.assertEqual(result, "review-constituent-attributions")
        self.assertIn(result, queue.PRIORITIES)

    def test_report_sorts_eligible_attribution_held_work_without_crashing(self):
        works = {
            "work.a": {"responsible": "Author A", "title": "Anthology", "work_type": "patristic-catena", "path": "w.toml"},
            "work.b": {"responsible": "Author B", "title": "Homilies", "work_type": "patristic-commentary", "path": "w2.toml"},
        }
        library = {
            "works": works,
            "editions": {"edition.a": {"work_id": "work.a", "language": "en", "path": "e.toml", "passages": 1}},
            "artifacts": {}, "segments": {},
        }
        holdings = unittest.mock.Mock(library=library, containers=[])
        holdings.library_works.return_value = {}
        scope = unittest.mock.Mock(errors=[])
        scope.work_decision.return_value = {"status": "eligible"}
        scope.author_decision.return_value = {"status": "eligible"}
        yaml_payloads = {
            "work-aliases.yaml": {"review": {"same_authors": [], "canonical_work_ids": [], "ambiguous_titles": []}, "groups": []},
            "passage-commentary-index.yaml": {"passages": []},
            "genesis-work-aliases.yaml": {"groups": []},
            "septuagint-book-witnesses.yaml": {"books": {}, "witnesses": {}},
            "book-commentary-audit.yaml": {"books": []},
            "genesis-availability-survey.yaml": {"works": []},
            "passage-reviews.yaml": {"reviews": []},
        }
        expression = {
            "work_id": "work.a", "edition_id": "edition.a", "role": "english-translation",
            "units": ["1"], "pending": [], "gaps": {}, "attribution_held": {"1": ["passage.a.1"]},
            "state": "all-source-units-reviewed-with-attribution-holds",
        }
        with (
            patch.object(queue._canon, "books", return_value=[{"token": "Gen", "name": "Genesis", "testament": "old", "last_chapter": 1}]),
            patch.object(queue._containment, "Holdings", return_value=holdings),
            patch.object(queue._catena_scope, "Scope", return_value=scope),
            patch.object(queue._catena, "_load_yaml", side_effect=lambda p: yaml_payloads.get(Path(p).name, {"reviews": []})),
            patch.object(queue._catena, "load_edges", return_value={"fragments": []}),
            patch.object(queue._catena, "load_absences", return_value={"absences": [], "also_found": []}),
            patch.object(queue._coverage, "extents", return_value={}),
            patch.object(queue._septuagint, "Catalogue", return_value=unittest.mock.Mock(native_reviews_by_passage=lambda: {})),
            patch.object(queue._catena_notes, "load", return_value=unittest.mock.Mock(withdrawn={})),
            patch.object(queue, "catalogue_leads", return_value=[]),
            patch.object(queue, "read_toml", return_value={"schema": 1, "expressions": [{"work_id": "work.a", "edition_id": "edition.a"}]}),
            patch.object(queue, "expression_progress", return_value=expression),
            patch.object(queue._catena_audit, "book_coverage", return_value=(None, {"0": 1})),
        ):
            payload = queue.report(Path("."))
        by_key = {row["key"]: row for row in payload["works"]}
        self.assertEqual(by_key["work.a"]["next_action"], "review-constituent-attributions")
        self.assertEqual(by_key["work.b"]["next_action"], "locate-complete-edition")
        self.assertEqual([row["key"] for row in payload["works"]], ["work.a", "work.b"])
