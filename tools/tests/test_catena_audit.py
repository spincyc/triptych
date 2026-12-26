"""Completeness means every manifest; verse coverage means only declared edges."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _catena
import _catena_audit as audit
import _catena_notes
from _commentary import chapter_loci, key_extents, overlapping_keys


class ReferenceExtentTests(unittest.TestCase):
    def test_verse_depth_counts_works_across_languages_and_overlapping_extents(self):
        whole = _catena.Extent("Gen", 1, 8, 2, 4)
        part = _catena.Extent("Gen", 2, 2, 2, 4)
        rows = [
            ("a", [whole, part]),
            ("a", [whole]),
            ("b", [part]),
        ]
        chapter = audit.chapter_coverage(2, [1, 2, 4, 5], rows)
        self.assertEqual(chapter["fragments"], 3)
        self.assertEqual(chapter["verses_with_fragments"], 3)
        self.assertEqual(chapter["works_per_verse"], {"1": 1, "2": 2, "4": 2, "5": 0})

    def test_intermediate_chapters_are_discovered(self):
        self.assertEqual(chapter_loci("Genesis 1:20-4:3"),
                         ["Genesis 1", "Genesis 2", "Genesis 3", "Genesis 4"])

    def test_same_chapter_range_does_not_duplicate_lead(self):
        self.assertEqual(chapter_loci("John 3:1-3:16"), ["John 3"])

    def test_reversed_range_does_not_fabricate_a_first_verse(self):
        self.assertEqual(key_extents("John 3:16-2"), [])
        self.assertEqual(overlapping_keys(["John 3:16-2", "John 3:16"]), [])


class ReportFileTests(unittest.TestCase):
    def test_the_report_written_in_pieces_is_the_whole_report(self):
        payload = {"status": "ok", "passages": [
            {"text": f"Λόγος — “{n}”\n\r", "gates": [], "none": None, "n": n} for n in range(9000)]}
        whole = (json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()
        with tempfile.TemporaryDirectory() as held:
            path = Path(held) / "new/report.json"
            self.assertFalse(audit.is_current(payload, path))
            audit.write(payload, path)
            self.assertEqual(path.read_bytes(), whole)
            self.assertTrue(audit.is_current(payload, path))
            for other in (whole + b"\n", whole[:-1], whole.replace(b'"n": 8999', b'"n": 8998'), b""):
                path.write_bytes(other)
                self.assertFalse(audit.is_current(payload, path))


class HeldCorpusAuditTests(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / ".scratch/retrieval"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        native_catalogue = patch.object(audit._septuagint, "Catalogue")
        self.native_reviews = native_catalogue.start().return_value.native_reviews_by_passage
        self.native_reviews.return_value = {}
        self.addCleanup(native_catalogue.stop)

    def manifest(self, name, kind, body=""):
        path = self.root / "src/sources/works/test/work" / f"{name}.toml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f'id = "{name}"\nrecord_type = "{kind}"\n{body}')
        return path

    def test_artifact_toml_can_be_source_data(self):
        directory = self.root / "src/sources/works/test/work/editions/latin/artifacts/concordance"
        directory.mkdir(parents=True)
        (directory / "artifact.toml").write_text('id = "a"\nrecord_type = "artifact"\n')
        (directory / "concordance.toml").write_text('[[correspondences]]\nlatin_chapter = "1"\n')
        rows, kinds, errors = audit.inventory(self.root)
        records = {name: one for kind in kinds.values() for name, one in kind.items()}
        self.assertEqual(errors, [])
        self.assertEqual(list(records), ["a"])
        self.assertEqual(len(rows), 1)

    def test_inventory_keeps_malformed_and_duplicate_manifests(self):
        self.manifest("w", "work")
        duplicate = self.manifest("dup", "work")
        duplicate.write_text('id = "w"\nrecord_type = "work"\n')
        broken = self.manifest("broken", "passage")
        broken.write_text('id = "unfinished')
        rows, kinds, errors = audit.inventory(self.root)
        records = {name: one for kind in kinds.values() for name, one in kind.items()}
        self.assertEqual(len(rows), 3)
        self.assertEqual(len(records), 1)
        self.assertEqual(len(errors), 2)
        self.assertEqual({row["path"] for row in rows}, {
            path.relative_to(self.root).as_posix()
            for path in self.root.rglob("*.toml")})
        self.assertTrue(all(len(row["sha256"]) == 64 for row in rows))

    def test_stale_or_unknown_review_fails_without_promoting_it(self):
        path = self.root / audit.REVIEW_PATH
        path.parent.mkdir(parents=True)
        path.write_text(f'schema: {audit.REVIEW_SCHEMA}\nreviews:\n'
                        '  - passage_id: p\n    passage_sha256: stale\n'
                        '    disposition: no-scripture-commentary\n    basis: Checked text.\n')
        errors = []
        audit._reviews(self.root, {"p": {"record_type": "passage", "sha256": "fresh"}}, errors)
        self.assertEqual(len(errors), 1)
        self.assertIn("stale passage review", errors[0])

    def test_malformed_review_fields_are_diagnostics_not_exceptions(self):
        path = self.root / audit.REVIEW_PATH
        path.parent.mkdir(parents=True)
        for body in ("reviews: 1", "reviews: [", "reviews:\n  - passage_id: p\n    disposition: []\n    basis: [invented]\n    passage_sha256: abc"):
            with self.subTest(body=body):
                path.write_text(f"schema: {audit.REVIEW_SCHEMA}\n{body}\n")
                errors = []
                audit._reviews(self.root, {}, errors)
                self.assertTrue(errors)

    def test_all_passages_accounted_without_inferred_anchors(self):
        self.manifest("w", "work", 'title = "Work"\nresponsible = "Author"\n')
        self.manifest("container", "work", 'title = "Volume"\nwork_type = "collected-volume"\n')
        self.manifest("e", "edition", 'work_id = "container"\nlanguage = "en"\n')
        self.manifest("a", "artifact", 'edition_id = "e"\nrights_status = "public-domain"\nstorage = "tracked"\n')
        for identifier in ("mapped", "unmapped", "parallel"):
            self.manifest(identifier, "passage", 'edition_id = "e"\nartifact_id = "a"\ntext = "Source words"\nstates = ["verified"]\n')
        extent = {"token": "Gen", "first_chapter": 1, "first_verse": 8,
                  "last_chapter": 3, "last_verse": 2}
        edges = {"fragments": [{"passage_id": "mapped", "work_id": "w", "extent": extent}],
                 "parallels": [{"hung": "mapped", "passage_ids": ["mapped", "parallel"]}]}
        for chapter in range(1, 4):
            path = self.root / _catena.BIBLES_RELATIVE / _catena.CANONICAL_BIBLE / "chapters/Gen" / f"{chapter}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"verses": {str(v): "words" for v in range(1, 11)}}))
        decision = {"status": "eligible", "eligible": True}
        scope = SimpleNamespace(errors=[], work_decision=lambda _: decision,
                                author_decision=lambda _: decision, lead_decision=lambda _: decision)
        with patch.object(audit._catena_scope, "Scope", return_value=scope), \
             patch.object(_catena, "load_edges", return_value=edges), \
             patch.object(_catena, "validate", return_value=[]), \
             patch.object(_catena, "controlling_artifact", side_effect=lambda s, p, **_: s.artifacts["a"]), \
             patch.object(_catena, "_commentary_index", return_value={}), \
             patch.object(_catena, "canon", return_value=[{"token": "Gen", "name": "Genesis", "last_chapter": 3}]):
            first = audit.report(self.root)
            self.assertEqual(first, audit.report(self.root))
            with patch.object(audit, "_reviews", return_value={
                    "unmapped": {"disposition": "direct-commentary"},
                    "parallel": {"disposition": "direct-commentary"}}):
                lost = audit.report(self.root)
                self.assertTrue(any("reviewed direct commentary has no canonical fragment edge" in error for error in lost["errors"]))
                self.assertFalse(any(error.startswith("parallel:") for error in lost["errors"]))
            marks = self.root / _catena_notes.MARKS_RELATIVE
            marks.parent.mkdir(parents=True)
            marks.write_text(f'schema = "{_catena_notes.MARKS_SCHEMA}"\n' + "".join(
                f'[[withdrawn]]\npassage_id = "{one}"\nreplaced_by = "mapped"\nreason = "It reverses the meaning."\n'
                for one in ("unmapped", "nowhere")))
            replaced = audit.report(self.root)
            self.assertEqual(replaced["errors"], [f"{_catena_notes.MARKS_RELATIVE}: no passage nowhere"])
            gone = next(row for row in replaced["passages"] if row["passage_id"] == "unmapped")
            self.assertEqual((gone["index_state"], gone["scripture_applicability"], gone["replaced_by"]),
                             ("unindexed", "withdrawn-translation", "mapped"))
            marks.unlink()
            import hashlib
            source = self.root / "src/sources/works/test/work/unmapped.toml"
            self.native_reviews.return_value = {"unmapped": {
                "passage_id": "unmapped", "work_id": "container", "edition_id": "e",
                "passage_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                "addresses": [{"member": "Greek", "ordinal": 4, "evidence": "apparatus"}],
            }}
            native = audit.report(self.root)
            self.assertEqual(native["status"], "ok", native["errors"])
            self.assertEqual(native["totals"]["native_only_passages"], 1)
            self.assertEqual(native["totals"]["verses_with_fragments"], first["totals"]["verses_with_fragments"])
            self.assertEqual(native["books"], first["books"])
            admitted = next(p for p in native["passages"] if p["passage_id"] == "unmapped")
            self.assertEqual(admitted["index_state"], "native-indexed")
            self.assertEqual(admitted["scripture_applicability"], "direct-commentary")
            self.assertEqual(admitted["native_review"]["addresses"][0]["evidence"], "apparatus")
            self.assertNotIn("extent", admitted)
            edges["fragments"].append({**edges["fragments"][0], "passage_id": "unmapped",
                                       "work_id": "container"})
            mixed = audit.report(self.root)
            self.assertEqual(mixed["status"], "ok", mixed["errors"])
            self.assertEqual(mixed["totals"]["native_only_passages"], 0)
            self.assertEqual(mixed["totals"]["verses_with_fragments"], first["totals"]["verses_with_fragments"])
            dual = next(p for p in mixed["passages"] if p["passage_id"] == "unmapped")
            self.assertEqual(dual["index_state"], "indexed")
            self.assertIn("extent", dual)
            self.assertIn("native_review", dual)
            edges["fragments"].pop()
            self.native_reviews.return_value = {}
            edges["fragments"].append({"broken": "edge"})
            broken = audit.report(self.root)
            self.assertEqual(broken["totals"]["passages"], 3)
            self.assertTrue(any("malformed fragments list" in error for error in broken["errors"]))
        self.assertEqual(first["status"], "invalid")
        self.assertTrue(any("neither a fragment edge nor a reviewed" in error for error in first["errors"]))
        self.assertEqual(first["totals"]["passages"], 3)
        self.assertEqual(first["totals"]["passages_by_index_state"],
                         {"indexed": 1, "parallel": 1, "unindexed": 1})
        self.assertEqual(first["totals"]["verses_with_fragments"], 15)
        self.assertEqual(first["totals"]["verses_by_work_count"], {"0": 15, "1": 15})
        self.assertEqual(first["books"][0]["verses_by_work_count"], {"0": 15, "1": 15})
        mapped = next(row for row in first["passages"] if row["passage_id"] == "mapped")
        self.assertEqual(mapped["owning_work_id"], "container")
        self.assertEqual(mapped["commentator_work_id"], "w")
        self.assertTrue(mapped["owner_is_container"])
        chapters = first["books"][0]["chapters"]
        self.assertEqual([row["verses_with_fragments"] for row in chapters], [3, 10, 2])
        unmapped = next(row for row in first["passages"] if row["passage_id"] == "unmapped")
        self.assertEqual(unmapped["scripture_applicability"], "unestablished")
        self.assertNotIn("extent", unmapped)
        self.assertIn("no-canonical-scripture-edge", unmapped["gates"])

    def test_reviewed_permission_artifact_honored_in_audit_gates(self):
        self.manifest("w", "work", 'title = "Work"\nresponsible = "Author"\n')
        self.manifest("e", "edition", 'work_id = "w"\nlanguage = "en"\n')
        self.manifest(
            "a", "artifact",
            'edition_id = "e"\nrights_status = "permission"\n'
            'license = "LicenseRef-Roger-Pearse-2018-Noncommercial"\nstorage = "tracked"\n',
        )
        self.manifest("p", "passage", 'edition_id = "e"\nartifact_id = "a"\ntext = "Source words"\nstates = ["verified"]\n')
        extent = {"token": "Gen", "first_chapter": 1, "first_verse": 1, "last_chapter": 1, "last_verse": 1}
        edges = {"fragments": [{"passage_id": "p", "work_id": "w", "extent": extent}]}
        path = self.root / _catena.BIBLES_RELATIVE / _catena.CANONICAL_BIBLE / "chapters/Gen/1.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"verses": {"1": "words"}}))
        decision = {"status": "eligible", "eligible": True}
        scope = SimpleNamespace(errors=[], work_decision=lambda _: decision,
                                author_decision=lambda _: decision, lead_decision=lambda _: decision)
        with patch.object(audit._catena_scope, "Scope", return_value=scope), \
             patch.object(_catena, "load_edges", return_value=edges), \
             patch.object(_catena, "validate", return_value=[]), \
             patch.object(_catena, "controlling_artifact", side_effect=lambda s, p, **_: s.artifacts["a"]), \
             patch.object(_catena, "_commentary_index", return_value={}), \
             patch.object(_catena, "canon", return_value=[{"token": "Gen", "name": "Genesis", "last_chapter": 1}]):
            with patch.object(audit._reviewed_permissions, "allowed", return_value=True):
                allowed_report = audit.report(self.root)
            with patch.object(audit._reviewed_permissions, "allowed", return_value=False):
                refused_report = audit.report(self.root)
        self.assertEqual(allowed_report["passages"][0]["gates"], [])
        self.assertIn("publication-rights-not-established", refused_report["passages"][0]["gates"])

    def test_admitted_origen_ezekiel_homilies_satisfy_reviewed_permission_gate(self):
        import tomllib
        import _reviewed_permissions

        edition_dir = ROOT / "src/sources/works/origen/homiliae-in-ezechielem/editions/2014-hooker"
        artifact = tomllib.loads(
            (edition_dir / "artifacts/complete-english-homily-pages-46dfd5c2/artifact.toml").read_text()
        )
        self.assertEqual(artifact["rights_status"], "permission")
        for section in ("homily-1-section-6", "homily-1-section-8", "homily-1-section-9"):
            passage = tomllib.loads((edition_dir / "passages" / f"{section}.toml").read_text())
            with self.subTest(section=section):
                self.assertTrue(_reviewed_permissions.allowed(ROOT, artifact, passage))


if __name__ == "__main__":
    unittest.main()
