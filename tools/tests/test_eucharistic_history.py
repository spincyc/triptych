"""History discovery cannot admit text; text commits require exact owner evidence."""
import copy
from contextlib import redirect_stdout
import hashlib
import importlib.machinery
import importlib.util
import io
import json
import os
from pathlib import Path
import runpy
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _eucharistic_history as history


def owning_ventilator():
    loader = importlib.machinery.SourceFileLoader("act_history_corpus_serialization_test", str(ROOT / "tools/act-history"))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module.ventilate


def library_edition(root, identifier):
    """A minimal edition resolved by the real canonical source graph."""
    (root / "src/gpt").mkdir(parents=True, exist_ok=True)
    owner = root / "src/sources/works/test/library-link"
    owner.mkdir(parents=True, exist_ok=True)
    (owner / "work.toml").write_text('schema=1\nrecord_type="work"\nid="work.library-link"\n'
                                     'title="Synthetic source work"\nresponsible="Test fixture"\nwork_type="fixture"\n')
    edition = owner / "editions" / ("1600-" + identifier.removeprefix("edition.")) / "edition.toml"
    edition.parent.mkdir(parents=True, exist_ok=True)
    edition.write_text('schema=1\nrecord_type="edition"\nid=' + json.dumps(identifier) + '\n'
                       'work_id="work.library-link"\ntitle="Synthetic edition"\nlanguage="la"\n'
                       'publication="Synthetic fixture only"\n')
    return edition


class EucharisticHistoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ventilator = staticmethod(owning_ventilator())

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / "routing.toml"
        self.source.write_text('''schema_version=1
record_type="catholic-eucharistic-history"
scope_ref="guidance/scope"
[[catalogues]]
id="research"
path="research.toml"
table="records"
[[text_sets]]
id="first-witness"
adapter="fixture"
[[text_sets]]
id="second-witness"
adapter="fixture"
''')
        (self.root / "research.toml").write_text('''[[sources]]
id="library"
url="https://example.org/catalogue"
inspection="catalogue metadata only"
[[records]]
id="manuscript"
family="test-family"
book_label="A manuscript witness"
date="circa 1200, perhaps later"
kind="manuscript-witness"
source_ids=["library"]
''')
        body = "Oratio prima.\n"
        (self.root / "witness.txt").write_text(body)
        self.payload = {"adapter_id": "fixture", "title": "Constructed fixture, not historical evidence",
                        "target_date": "1861", "witness_date": "1861", "reviewed_on": None,
                        "scope": {"whole_book_complete": False, "status": "partial"},
                        "counts": {"units": 1}, "sources": [],
                        "inputs": [history.fingerprint(self.root, self.root / "witness.txt")],
                        "units": [{"unit_id": "unit.fixture.collect", "text": body,
                                   "text_sha256": hashlib.sha256(body.encode()).hexdigest(),
                                   "division": "ordinary", "element_key": "collect", "source_order": 1,
                                   "publication": {"status": "permitted", "surfaces": ["public-git"]}}]}

    def emit(self, output="corpus"):
        return history.corpus(self.source, self.root, self.root / output,
                              ventilator=self.ventilator,
                              adapter_loader=lambda adapter, root: copy.deepcopy(self.payload),
                              supported_adapters=("fixture",))

    def catalogue(self):
        return history.catalogue(self.source, self.root, act_loader=lambda path: {})

    def test_corpus_cli_counts_reconstruction_and_version_refs_separately(self):
        render = self.ventilator.__globals__["render"]
        payload = {"units": 28, "commits": 6, "branches": {"first": "a", "second": "b"},
                   "version_branches": {"a": "c", "b": "d", "c": "e", "d": "f"}, "out": "fixture-corpus"}
        output = io.StringIO()
        with redirect_stdout(output):
            render(payload, SimpleNamespace(command="corpus", json=False))
        self.assertIn("2 isolated reconstruction branches and 4 native text version branches", output.getvalue())
        self.assertNotIn("6 isolated", output.getvalue())

    def test_text_sets_share_one_library_and_the_last_check_opens_another(self):
        import _eucharistic_texts as texts

        graphs = []
        verify = history.verify_adapter

        def seen(payload, root):
            graphs.append(texts._REPLAY_GRAPH.get())
            return verify(payload, root)

        with mock.patch.object(history, "verify_adapter", seen):
            self.emit()
        self.assertEqual(len(graphs), 4)
        self.assertIsNotNone(graphs[0])
        self.assertIs(graphs[0], graphs[1])
        self.assertIs(graphs[2], graphs[3])
        self.assertIsNot(graphs[0], graphs[2])
        self.assertIsNone(texts._REPLAY_GRAPH.get())

    def test_semantic_file_directory_collision_preserves_prior_corpus(self):
        before = self.emit()["branches"]
        self.payload["units"][0]["native_path"] = ["canon"]
        second = copy.deepcopy(self.payload["units"][0])
        second.update(unit_id="unit.fixture.second", native_path=["canon.txt", "memento"], source_order=2)
        self.payload["units"].append(second)
        with self.assertRaisesRegex(history.HistoryError, "file/directory collision"):
            self.emit()
        marker = json.loads((self.root / "corpus" / history.MARKER).read_text())
        self.assertEqual(before, marker["branches"])

    def test_candidate_has_no_invented_date_or_normative_acceptance(self):
        result = self.catalogue()
        entry = result["entries"][0]
        self.assertIsNone(entry["chronology"])
        self.assertEqual("circa 1200, perhaps later", entry["date_label"])
        self.assertEqual("candidate", entry["evidence_status"])
        self.assertEqual("unestablished", entry["substantive_status"])
        self.assertIsNone(entry["act_ref"])
        self.assertEqual("unestablished", entry["acquisition_status"])
        self.assertEqual("not-acquired", entry["text_status"])
        self.assertIn("Unknown acquisition", " ".join(result["limitations"]))

    def test_acquired_scan_is_not_transcribed_text(self):
        with (self.root / "research.toml").open("a") as output:
            output.write('acquisition_status="scan-acquired"\ntranscription_status="not-transcribed"\n')
        entry = self.catalogue()["entries"][0]
        self.assertEqual("scan-acquired", entry["acquisition_status"])
        self.assertEqual("not-transcribed", entry["text_status"])

    def test_source_library_link_resolves_exact_edition_and_keeps_upstream_access(self):
        import _eucharistic_texts as texts
        identifier = "edition.library-link.1600"
        manifest = library_edition(self.root, identifier)
        research = self.root / "research.toml"
        research.write_text(research.read_text() + '\nsource_library_edition_id=' + json.dumps(identifier) + '\n'
                            'route="https://example.org/book"\n[[records]]\nid="second-copy"\n'
                            'source_library_edition_id=' + json.dumps(identifier) + '\n')
        with mock.patch.object(texts, "_load_library", wraps=texts._load_library) as loader:
            result = self.catalogue()
        self.assertEqual(1, loader.call_count)
        first = next(row for row in result["entries"] if row["id"] == "research:manuscript")
        self.assertEqual(["https://example.org/book", "https://example.org/catalogue"],
                         [link["url"] for link in first["links"] if link["kind"] != "source-library-edition"])
        expected = dict(kind="source-library-edition", edition_id=identifier,
                        label="Open edition in the Source Library", url="../sources/#edition=" + identifier)
        self.assertTrue(all(expected in entry["links"] for entry in result["entries"]))
        self.assertIn(history.fingerprint(self.root, manifest), result["inputs"])
        self.assertTrue(all(entry["evidence_status"] == "candidate" and entry["act_ref"] is None
                            for entry in result["entries"]))
        self.assertIsNone(history.safe_url(expected["url"]))
        pages = runpy.run_path(str(ROOT / "tools/public-alpha"), run_name="_history_library_route_test")["web_browser_pages"]()
        for route in ("history/index.html", "sources/index.html"):
            self.assertEqual(ROOT / "src/web/browser" / route, pages[route])
        for prefix in ("", "triptych/"):
            self.assertEqual("https://example.invalid/" + prefix + "sources/#edition=" + identifier,
                             urljoin("https://example.invalid/" + prefix + "history/?view=catalogue", expected["url"]))

    def test_source_library_link_rejects_missing_non_edition_and_malformed_ids(self):
        library_edition(self.root, "edition.library-link.1600")
        research = self.root / "research.toml"
        baseline = research.read_text()
        for identifier in ("edition.missing", "work.library-link", "artifact.library-link", "",
                           "edition../sources", "edition.x/../../private", "edition.x%2fprivate",
                           "edition.x#edition=other", "edition.x?url=bad", "edition.x\\private",
                           "edition.X", "edition.x\n", ["edition.library-link.1600"]):
            with self.subTest(identifier=identifier):
                research.write_text(baseline + '\nsource_library_edition_id=' + json.dumps(identifier) + '\n')
                with self.assertRaisesRegex(history.HistoryError, "source-library edition"):
                    self.catalogue()

    def test_explicit_bounds_survive_without_changing_date_claim(self):
        with (self.root / "research.toml").open("a") as output:
            output.write('[records.chronology]\nstart=1180\nend=1240\nkind="range"\ncertainty="estimated"\n')
        entry = self.catalogue()["entries"][0]
        self.assertEqual(1180, entry["chronology"]["start"])
        self.assertEqual("circa 1200, perhaps later", entry["date_label"])

    def test_broken_source_reference_is_refused(self):
        path = self.root / "research.toml"
        path.write_text(path.read_text().replace('source_ids=["library"]', 'source_ids=["missing"]'))
        with self.assertRaisesRegex(history.HistoryError, "unresolved source"):
            self.catalogue()

    def test_flat_research_bounds_are_explicit_not_parsed_dates(self):
        with (self.root / "research.toml").open("a") as output:
            output.write('chronology_start=1180\nchronology_end=1240\nchronology_kind="range"\nchronology_certainty="estimated"\n')
        self.assertEqual({"start": 1180, "end": 1240, "kind": "range", "certainty": "estimated"}, self.catalogue()["entries"][0]["chronology"])

    def test_catalogue_check_detects_drift_without_writing(self):
        target = self.root / "catalogue.json"
        history.write_catalogue(self.catalogue(), target)
        history.write_catalogue(self.catalogue(), target, check=True)
        target.write_text("stale")
        with self.assertRaisesRegex(history.HistoryError, "differs"):
            history.write_catalogue(self.catalogue(), target, check=True)
        self.assertEqual("stale", target.read_text())

    def test_write_catalogue_can_omit_stage_history_without_mutating_payload(self):
        from _gzip_packs import read_json_or_gz
        payload = self.catalogue()
        self.assertIn("stage_history", payload)
        expected_stage_history = payload["stage_history"]
        for name in ("catalogue.json", "catalogue.json.gz"):
            with self.subTest(name=name):
                target = self.root / name
                history.write_catalogue(payload, target, include_stage_history=False)
                history.write_catalogue(payload, target, check=True, include_stage_history=False)
                self.assertIn("stage_history", payload)
                self.assertIs(payload["stage_history"], expected_stage_history)
                written = read_json_or_gz(target)
                self.assertNotIn("stage_history", written)
                self.assertEqual(written["entries"], payload["entries"])
                with self.assertRaisesRegex(history.HistoryError, "differs"):
                    history.write_catalogue(payload, target, check=True, include_stage_history=True)

    def test_exact_source_hash_mutation_denies_emission(self):
        (self.root / "witness.txt").write_text("different source")
        with self.assertRaisesRegex(history.HistoryError, "source hash mismatch"):
            self.emit()
        self.assertFalse((self.root / "corpus").exists())

    def test_publication_surface_denial_preserves_previous_output(self):
        before = self.emit()["branches"]
        self.payload["units"][0]["publication"]["surfaces"] = ["print"]
        with self.assertRaisesRegex(history.HistoryError, "not permitted"):
            self.emit()
        self.assertEqual(before["first-witness"], history.git(self.root / "corpus", "rev-parse", "refs/heads/reconstruction/first-witness").decode().strip())

    def test_unknown_adapter_is_not_executable_configuration(self):
        self.source.write_text(self.source.read_text().replace('adapter="fixture"', 'adapter="shell:curl"'))
        with self.assertRaisesRegex(history.HistoryError, "unknown text adapter"):
            self.emit()

    def test_roots_are_isolated_and_dates_truthfully_typed(self):
        result = self.emit()
        repo = self.root / "corpus"
        self.assertEqual(2, result["commits"])
        for commit in result["branches"].values():
            self.assertEqual("", history.git(repo, "show", "-s", "--format=%P", commit).decode().strip())
            message = history.git(repo, "show", "-s", "--format=%B", commit).decode()
            self.assertIn("Target-date: 1861", message)
            self.assertIn("Reconstruction-review-date: unestablished", message)
            self.assertIn("Git-date-role: synthetic-serialization", message)
            self.assertIn("Historical-act-claimed: no", message)
            self.assertEqual(b"946684800\n", history.git(repo, "show", "-s", "--format=%at", commit))
        history.git(repo, "fsck", "--strict")

    def test_deterministic_replay_and_owned_replacement(self):
        first = self.emit()
        second = self.emit("fresh")
        replaced = self.emit()
        self.assertEqual(first["branches"], second["branches"])
        self.assertEqual(first["branches"], replaced["branches"])

    def test_git_template_cannot_introduce_unconfigured_refs_or_hooks(self):
        first = self.emit("template")
        template = self.root / "template"
        history.git(template, "update-ref", "refs/heads/unconfigured", first["branches"]["first-witness"])
        (template / "hooks").mkdir()
        (template / "hooks" / "post-update").write_text("unconfigured hook")
        with mock.patch.dict(os.environ, {"GIT_TEMPLATE_DIR": str(template)}):
            result = self.emit()
        actual = history.git(self.root / "corpus", "for-each-ref", "--format=%(refname)").decode().splitlines()
        self.assertEqual(["refs/heads/reconstruction/first-witness", "refs/heads/reconstruction/second-witness"], actual)
        self.assertFalse((self.root / "corpus/hooks/post-update").exists())
        self.assertEqual(first["branches"], result["branches"])

    def test_unowned_directory_is_never_deleted(self):
        out = self.root / "corpus"
        out.mkdir()
        (out / "precious.txt").write_text("keep")
        with self.assertRaisesRegex(history.HistoryError, "ownership marker"):
            self.emit()
        self.assertEqual("keep", (out / "precious.txt").read_text())

    def test_configured_remote_blocks_replacement(self):
        self.emit()
        history.git(self.root / "corpus", "remote", "add", "origin", "https://example.org/repo.git")
        with self.assertRaisesRegex(history.HistoryError, "remote"):
            self.emit()

    def test_single_unit_edit_changes_only_its_text_and_evidence(self):
        unit = self.payload["units"][0]
        unit["text"] = "Prima oratio, integra; media oratio mutanda: ultima oratio integra. Amen."
        unit["text_sha256"] = history.digest(unit["text"].encode())
        first = self.emit()
        repo = self.root / "corpus"
        original = first["branches"]["first-witness"]
        # Keep both snapshots in one object store only for this synthetic diff;
        # no ancestry is inferred from the fixture's two recorded states.
        unit["text"] = unit["text"].replace("media oratio mutanda:", "media oratio emendata:")
        unit["text_sha256"] = history.digest(unit["text"].encode())
        second = self.emit("edited")
        history.git(repo, "fetch", str(self.root / "edited"), "refs/heads/reconstruction/first-witness")
        changed = history.git(repo, "diff", "--name-only", original, second["branches"]["first-witness"]).decode().splitlines()
        self.assertEqual(["provenance/ordinary/ordinary/collect.json", "text/ordinary/ordinary/collect.txt"], changed)
        text_path = "text/ordinary/ordinary/collect.txt"
        emitted = history.git(repo, "show", second["branches"]["first-witness"] + ":" + text_path)
        self.assertEqual(b"Prima oratio, integra;\nmedia oratio emendata:\nultima oratio integra.\nAmen.\n", emitted)
        self.assertEqual("1\t1\t" + text_path, history.git(repo, "diff", "--numstat", original, second["branches"]["first-witness"], "--", text_path).decode().strip())

    def test_whitespace_rewrap_preserves_serialized_text_and_source_hash_evidence(self):
        unit = self.payload["units"][0]
        unit["text"] = "Prima oratio, integra; media oratio: ultima oratio. Amen."
        unit["text_sha256"] = history.digest(unit["text"].encode())
        original_hash = unit["text_sha256"]
        first = self.emit()
        unit["text"] = "\n Prima\t oratio,  integra;\nmedia  oratio:\tultima\n oratio.\u00a0Amen. \n"
        unit["text_sha256"] = history.digest(unit["text"].encode())
        second = self.emit("rewrapped")
        repo = self.root / "corpus"
        history.git(repo, "fetch", str(self.root / "rewrapped"), "refs/heads/reconstruction/first-witness")
        before, after = first["branches"]["first-witness"], second["branches"]["first-witness"]
        self.assertEqual(b"", history.git(repo, "diff", "--name-only", before, after, "--", "text/"))
        path = "provenance/ordinary/ordinary/collect.json"
        previous = json.loads(history.git(repo, "show", before + ":" + path))
        current = json.loads(history.git(repo, "show", after + ":" + path))
        self.assertEqual(original_hash, previous["text_sha256"])
        self.assertEqual(unit["text_sha256"], current["text_sha256"])
        self.assertNotEqual(previous["text_sha256"], current["text_sha256"])
        self.assertEqual(previous["serialized_text_sha256"], current["serialized_text_sha256"])
        self.assertEqual(history.TEXT_SERIALIZATION, current["text_serialization"])
        body = history.git(repo, "show", after + ":text/ordinary/ordinary/collect.txt")
        self.assertEqual(history.digest(body), current["serialized_text_sha256"])

    def test_serialization_cannot_edit_punctuation_or_words(self):
        with self.assertRaisesRegex(history.HistoryError, "non-whitespace content"):
            history.corpus(self.source, self.root, self.root / "corpus",
                           ventilator=lambda text: [text.replace(".", ";")],
                           adapter_loader=lambda adapter, root: copy.deepcopy(self.payload),
                           supported_adapters=("fixture",))
        self.assertFalse((self.root / "corpus").exists())

    def test_repeated_proper_occurrences_have_distinct_readable_paths(self):
        unit = {"unit_id": "a", "identity": {"mass": "test-mass", "form": "", "course": "", "cycle": "", "proper": "Collect", "occurrence": 1}}
        first = history.text_path(unit)
        unit["identity"]["occurrence"] = 2
        self.assertNotEqual(first, history.text_path(unit))
        self.assertIn("test-mass", first)
        self.assertIn("Collect--1", first)
        unit["identity"]["occurrence"] = 1
        unit["identity"]["form"] = "@none"
        self.assertNotEqual(first, history.text_path(unit))
        self.assertIn("form-%40none", history.text_path(unit))

    def test_reserved_git_segments_are_escaped_without_identity_collisions(self):
        base = self.payload["units"][0]
        units = []
        expected = []
        for kind in ("ordinary", "proper"):
            for raw, encoded in ((".", "%2E"), ("..", "%2E%2E"),
                                 (".git", "%2Egit"), (".GiT", "%2EGiT"),
                                 ("%2E", "%252E"), ("%2Egit", "%252Egit")):
                unit = copy.deepcopy(base)
                unit["unit_id"] = f"unit.fixture.reserved-{len(units)}"
                if kind == "ordinary":
                    unit["division"] = raw
                    path = f"text/ordinary/{encoded}/collect.txt"
                else:
                    unit["identity"] = {"mass": raw, "form": "", "course": "", "cycle": "",
                                        "proper": "Collect", "occurrence": 1}
                    path = f"text/propers/{encoded}/form-@none/course-@none/cycle-@none/Collect--1.txt"
                self.assertEqual(path, history.text_path(unit))
                expected.append(path)
                units.append(unit)
        self.assertEqual(len(expected), len(set(expected)))
        self.payload["units"] = units
        self.payload["counts"]["units"] = len(units)
        result = self.emit()
        repo = self.root / "corpus"
        commit = result["branches"]["first-witness"]
        for path in expected:
            self.assertEqual(b"Oratio prima.\n", history.git(repo, "show", commit + ":" + path))
        history.git(repo, "fsck", "--strict")


class RelationshipTests(unittest.TestCase):
    catalogue = EucharisticHistoryTests.catalogue
    emit = EucharisticHistoryTests.emit

    @classmethod
    def setUpClass(cls):
        cls.ventilator = staticmethod(owning_ventilator())

    def setUp(self):
        EucharisticHistoryTests.setUp(self)
        with (self.root / "research.toml").open("a") as output:
            output.write('''
[[records]]
id="later"
family="test-alias"
book_label="Later constructed witness"
date="1300"
chronology_start=1300
chronology_end=1300
chronology_kind="printed-witness"
chronology_certainty="stated"
''')
        with self.source.open("a") as output:
            output.write('''
[[relationship_sets]]
id="links"
path="relationships.toml"
''')
        self.relations = self.root / "relationships.toml"
        self.relations.write_text('''schema_version=1
record_type="eucharistic-history-relationships"
[[sources]]
id="inspected"
title="Constructed source, not historical evidence"
url="https://example.org/source"
inspection_status="inspected"
inspection="The bounded fixture paragraph was inspected."
[[relationships]]
id="bounded-claim"
kind="shared-text"
from="research:manuscript"
to="research:later"
certainty="sourced"
scope="One bounded fixture prayer."
basis="The constructed source identifies this shared prayer."
limitations="No direct borrowing or introduction date is established."
evidence=[{source_id="inspected",locus="Page 2, paragraph 3"}]
''')

    def test_typed_links_preserve_exact_endpoints_and_never_grant_inheritance(self):
        baseline = self.relations.read_text()
        for kind, directed in history.RELATIONSHIP_KINDS.items():
            with self.subTest(kind=kind):
                self.relations.write_text(baseline.replace('kind="shared-text"', f'kind="{kind}"'))
                payload = self.catalogue()
                relation = payload["relationships"][0]
                self.assertEqual(directed, relation["directed"])
                self.assertEqual("research:manuscript", relation["from"])
                self.assertEqual("research:later", relation["to"])
                self.assertFalse(relation["git_ancestry"])
                self.assertFalse(relation["text_inheritance"])
                self.assertEqual("Page 2, paragraph 3", relation["evidence"][0]["locus"])
                self.assertEqual("inspected", relation["evidence"][0]["source"]["inspection_status"])
                self.assertEqual(2, payload["counts"]["entries"])
                self.assertTrue(all(e["relationship_ids"] == ["links:bounded-claim"] for e in payload["entries"]))
        emitted = self.emit()
        for commit in emitted["branches"].values():
            self.assertEqual(b"\n", history.git(self.root / "corpus", "show", "-s", "--format=%P", commit))

    def test_relationship_date_is_not_inferred_from_witness_dates(self):
        relation = self.catalogue()["relationships"][0]
        self.assertIsNone(relation["chronology"])
        self.assertIsNone(relation["date_label"])
        with self.relations.open("a") as output:
            output.write('date_label="Uncertain interval, independently sourced"\nchronology={start=1200,end=1250,kind="relationship-bound",certainty="approximate"}\n')
        relation = self.catalogue()["relationships"][0]
        self.assertEqual(1250, relation["chronology"]["end"])
        self.assertEqual("Uncertain interval, independently sourced", relation["date_label"])

    def test_unresolved_records_and_unsupported_claims_fail_closed(self):
        baseline = self.relations.read_text()
        changes = [
            ('from="research:manuscript"', 'from="research:missing"'),
            ('to="research:later"', 'to="research:manuscript"'),
            ('kind="shared-text"', 'kind="similar-title"'),
            ('certainty="sourced"', 'certainty="certain-from-dates"'),
            ('source_id="inspected"', 'source_id="missing"'),
            ('locus="Page 2, paragraph 3"', 'locus=" "'),
            ('scope="One bounded fixture prayer."', 'scope=""'),
        ]
        for before, after in changes:
            with self.subTest(after=after):
                self.relations.write_text(baseline.replace(before, after))
                with self.assertRaises(history.HistoryError):
                    self.catalogue()
        for extra in ('git_ancestry=true', 'text_inheritance=true', 'parents=["research:manuscript"]',
                      'comparison_ids=["missing"]', 'chronology={start=1250,end=1200,kind="bound",certainty="approximate"}'):
            with self.subTest(extra=extra):
                self.relations.write_text(baseline + extra + "\n")
                with self.assertRaises(history.HistoryError):
                    self.catalogue()

    def test_url_is_not_source_inspection_and_uncertainty_is_retained(self):
        baseline = self.relations.read_text()
        self.relations.write_text(baseline.replace('inspection_status="inspected"', 'inspection_status="not-inspected"'))
        with self.assertRaisesRegex(history.HistoryError, "requires inspected evidence"):
            self.catalogue()
        self.relations.write_text(self.relations.read_text().replace('certainty="sourced"', 'certainty="unresolved"'))
        self.assertEqual("unresolved", self.catalogue()["relationships"][0]["certainty"])
        self.relations.write_text(baseline.replace('inspection="The bounded fixture paragraph was inspected."', 'inspection=" "'))
        with self.assertRaisesRegex(history.HistoryError, "inspection"):
            self.catalogue()

    def test_evidence_mutation_changes_projection_and_is_fingerprinted(self):
        before = self.catalogue()
        out = self.root / "catalogue.json"
        history.write_catalogue(before, out)
        self.relations.write_text(self.relations.read_text().replace("Page 2, paragraph 3", "Page 3, paragraph 1"))
        after = self.catalogue()
        self.assertNotEqual(before["inputs"], after["inputs"])
        with self.assertRaisesRegex(history.HistoryError, "differs"):
            history.write_catalogue(after, out, check=True)

    def test_alias_groups_preserve_family_and_expose_unmapped_groups(self):
        before = self.catalogue()
        self.assertEqual(2, before["counts"]["unmapped_families"])
        with self.source.open("a") as output:
            output.write('''
[[presentation_groups]]
id="named-tradition"
label="Named tradition"
families=["test-family","test-alias"]
''')
        after = self.catalogue()
        self.assertEqual(1, after["counts"]["presentation_groups"])
        self.assertEqual(0, after["counts"]["unmapped_families"])
        self.assertEqual(2, after["presentation_groups"][0]["count"])
        self.assertEqual({"test-family", "test-alias"}, {entry["family"] for entry in after["entries"]})
        self.assertTrue(all(entry["presentation_group"]["label"] == "Named tradition" for entry in after["entries"]))
        with self.source.open("a") as output:
            output.write('''
[[presentation_groups]]
id="overlapping"
label="Overlapping group"
families=["test-alias"]
''')
        with self.assertRaisesRegex(history.HistoryError, "two presentation groups"):
            self.catalogue()

    def test_contextual_donor_is_cited_undated_and_excluded_from_version_counts(self):
        self.relations.write_text(self.relations.read_text().replace('from="research:manuscript"', 'from="links:entity:donor"') + '''
[[entities]]
id="donor"
label="Named donor textual tradition"
kind="textual-tradition"
family="test-family"
scope="The prayer tradition only."
basis="The source names a tradition but no exact donor edition."
limitations="Exact exemplar unresolved."
evidence=[{source_id="inspected",locus="Page 2, paragraph 3"}]
''')
        payload = self.catalogue()
        self.assertEqual(2, payload["counts"]["entries"])
        self.assertEqual(1, payload["counts"]["relationship_entities"])
        entity = payload["relationship_entities"][0]
        self.assertIsNone(entity["chronology"])
        self.assertEqual(["links:bounded-claim"], entity["relationship_ids"])
        self.assertEqual(2, sum(group["count"] for group in payload["presentation_groups"]))
        self.assertEqual(1, sum(group["entity_count"] for group in payload["presentation_groups"]))
        with self.relations.open("a") as output:
            output.write('chronology={start=1000,end=1000,kind="invented",certainty="invented"}\n')
        with self.assertRaisesRegex(history.HistoryError, "undated textual-tradition"):
            self.catalogue()

    def test_duplicate_relationships_sources_and_aliases_are_refused(self):
        baseline = self.relations.read_text()
        relation = baseline[baseline.index("[[relationships]]"):]
        source = baseline[baseline.index("[[sources]]"):baseline.index("[[relationships]]")]
        for duplicate in (relation, source):
            self.relations.write_text(baseline + duplicate)
            with self.assertRaisesRegex(history.HistoryError, "duplicate"):
                self.catalogue()
        self.relations.write_text(baseline)
        with self.source.open("a") as output:
            output.write('\n[[presentation_groups]]\nid="group"\nlabel="Group"\nfamilies=["test-family","test-family"]\n')
        with self.assertRaisesRegex(history.HistoryError, "distinct nonempty aliases"):
            self.catalogue()

    def test_common_ancestry_reference_requires_separate_existing_record(self):
        with (self.root / "research.toml").open("a") as output:
            output.write('\n[[records]]\nid="earlier"\nbook_label="Earlier identified witness"\n')
        baseline = self.relations.read_text().replace('kind="shared-text"', 'kind="common-ancestry"')
        self.relations.write_text(baseline + 'ancestor_ref="research:earlier"\n')
        relation = self.catalogue()["relationships"][0]
        self.assertEqual("research:earlier", relation["ancestor_ref"])
        self.assertFalse(relation["directed"])
        self.assertFalse(relation["git_ancestry"])
        for ancestor in ("research:missing", "research:later"):
            self.relations.write_text(baseline + f'ancestor_ref="{ancestor}"\n')
            with self.assertRaisesRegex(history.HistoryError, "separate recorded common ancestor"):
                self.catalogue()
        self.relations.write_text(baseline.replace('kind="common-ancestry"', 'kind="borrowing"') + 'ancestor_ref="research:earlier"\n')
        with self.assertRaisesRegex(history.HistoryError, "separate recorded common ancestor"):
            self.catalogue()


class WitnessComparisonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ventilator = staticmethod(owning_ventilator())

    def setUp(self):
        EucharisticHistoryTests.setUp(self)
        self.payload["sources"] = [{"id": "fixture.source", "title": "Constructed fixture source"}]
        second = copy.deepcopy(self.payload["units"][0])
        second.update({"unit_id": "unit.fixture.second", "element_key": "second", "source_order": 3,
                       "text": "Oratio secunda; tertia.\n"})
        second["text_sha256"] = history.digest(second["text"].encode())
        self.payload["units"].append(second)
        self.payload["counts"]["units"] = 2
        with self.source.open("a") as output:
            output.write('''
[[comparisons]]
id="constructed-pair"
kind="same-prayer-witness-comparison"
membership_status="established"
basis="Synthetic test alignment, not historical evidence."
apparatus_caveat="Do not infer an introduction date from this synthetic difference."
source_refs=["fixture.source"]
[comparisons.left]
text_set="first-witness"
unit_ids=["unit.fixture.collect"]
[comparisons.right]
text_set="second-witness"
unit_ids=["unit.fixture.collect","unit.fixture.second"]
''')

    def compare(self, **kwargs):
        loader = kwargs.pop("adapter_loader", lambda adapter, root: copy.deepcopy(self.payload))
        return history.compare(self.source, self.root, "constructed-pair", ventilator=self.ventilator,
                               adapter_loader=loader, supported_adapters=("fixture",), **kwargs)

    def linked_context(self):
        self.source.write_text(self.source.read_text().replace(
            '[comparisons.left]\n', '[comparisons.left]\nrecord_id="research:manuscript"\n'))
        return history.catalogue(self.source, self.root, act_loader=lambda path: {})

    def test_checked_catalogue_context_reuses_identical_comparison_without_rebuilding(self):
        context = self.linked_context()
        original = copy.deepcopy(context)
        expected = history.json_bytes(self.compare())
        with mock.patch.object(history, "catalogue", side_effect=AssertionError("catalogue rebuilt")):
            actual = self.compare(catalogue_context=context)
        self.assertEqual(expected, history.json_bytes(actual))
        self.assertEqual(original, context)

    def test_catalogue_and_compare_share_one_library_and_revalidation_opens_another(self):
        import _eucharistic_texts as texts

        cat_graphs = []
        original_links = history.source_library_links

        def seen_links(entries, root, inputs):
            cat_graphs.append(texts._REPLAY_GRAPH.get())
            return original_links(entries, root, inputs)

        with mock.patch.object(history, "source_library_links", seen_links):
            history.catalogue(self.source, self.root, act_loader=lambda path: {})
        self.assertEqual(len(cat_graphs), 1)
        self.assertIsNotNone(cat_graphs[0])
        self.assertIsNone(texts._REPLAY_GRAPH.get())

        cmp_graphs = []
        verify = history.verify_adapter

        def seen_verify(payload, root):
            cmp_graphs.append(texts._REPLAY_GRAPH.get())
            return verify(payload, root)

        with mock.patch.object(history, "verify_adapter", seen_verify):
            self.compare()
        self.assertEqual(len(cmp_graphs), 2)
        self.assertIsNotNone(cmp_graphs[0])
        self.assertIsNotNone(cmp_graphs[1])
        self.assertIsNot(cmp_graphs[0], cmp_graphs[1])
        self.assertIsNone(texts._REPLAY_GRAPH.get())

    def test_checked_catalogue_context_refuses_another_valid_routing_source(self):
        context = self.linked_context()
        other = self.root / "another-routing.toml"
        other.write_text(self.source.read_text())
        with self.assertRaisesRegex(history.HistoryError, "routing input: another-routing.toml"):
            history.compare(other, self.root, "constructed-pair", ventilator=self.ventilator,
                            adapter_loader=mock.Mock(side_effect=AssertionError("text reached")),
                            supported_adapters=("fixture",), catalogue_context=context)

    def test_checked_catalogue_context_refuses_stale_inputs_before_loading_text(self):
        context = self.linked_context()
        for name in ("research.toml", "routing.toml"):
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_text()
                path.write_text(original + "\n")
                try:
                    with self.assertRaisesRegex(history.HistoryError, name):
                        self.compare(catalogue_context=context,
                                     adapter_loader=mock.Mock(side_effect=AssertionError("text reached")))
                finally:
                    path.write_text(original)

    def test_checked_catalogue_context_rechecks_inputs_after_loading_text(self):
        context = self.linked_context()
        original = history.verify_adapter
        changed = False

        def mutate_after_validation(payload, root):
            nonlocal changed
            original(payload, root)
            if not changed:
                changed = True
                path = self.root / "research.toml"
                path.write_text(path.read_text() + "\n")

        with mock.patch.object(history, "verify_adapter", side_effect=mutate_after_validation):
            with self.assertRaisesRegex(history.HistoryError, "comparison input changed: research.toml"):
                self.compare(catalogue_context=context)

    def test_checked_catalogue_context_preserves_adapter_publication_and_hash_guards(self):
        context = self.linked_context()
        self.payload["units"][0]["publication"]["surfaces"] = []
        with self.assertRaisesRegex(history.HistoryError, "not permitted"):
            self.compare(catalogue_context=context)
        self.payload["units"][0]["publication"]["surfaces"] = ["public-git"]
        self.payload["units"][0]["text_sha256"] = "0" * 64
        with self.assertRaisesRegex(history.HistoryError, "text hash mismatch"):
            self.compare(catalogue_context=context)

    def test_checked_catalogue_context_rechecks_stage_membership_before_and_after_text(self):
        import _eucharistic_stages as stages
        context = self.linked_context()
        directory = self.root / stages.DIRECTORY
        directory.mkdir(parents=True)
        new_path = directory / "unexpected.json"
        new_path.write_text("{}\n")
        with self.assertRaisesRegex(history.HistoryError, "stage dossier membership changed"):
            self.compare(catalogue_context=context,
                         adapter_loader=mock.Mock(side_effect=AssertionError("text reached")))
        new_path.unlink()
        original = history.verify_adapter

        def add_dossier_after_validation(payload, root):
            original(payload, root)
            new_path.write_text("{}\n")

        with mock.patch.object(history, "verify_adapter", side_effect=add_dossier_after_validation):
            with self.assertRaisesRegex(history.HistoryError, "stage dossier membership changed"):
                self.compare(catalogue_context=context)

    def test_ordered_group_preserves_members_hashes_paths_and_explicit_gap(self):
        original = copy.deepcopy(self.payload)
        result = self.compare()
        self.assertEqual(original, self.payload)
        members = result["right"]["members"]
        self.assertEqual([1, 3], [row["source_order"] for row in members])
        self.assertEqual([1, 2], [row["comparison_order"] for row in members])
        self.assertEqual(["unit.fixture.collect", "unit.fixture.second"], [row["unit_id"] for row in members])
        self.assertEqual(["text/ordinary/ordinary/collect.txt", "text/ordinary/ordinary/second.txt"], [row["text_path"] for row in members])
        for row in members:
            self.assertEqual(history.digest(row["source_text"].encode()), row["text_sha256"])
            self.assertEqual(history.digest(row["serialized_text"].encode()), row["serialized_text_sha256"])
        joined = "Oratio prima.\n Oratio secunda; tertia.\n"
        self.assertEqual(joined, result["right"]["joined_source_text"])
        self.assertEqual(history.digest(joined.encode()), result["right"]["joined_source_text_sha256"])
        self.assertEqual("Oratio prima.\nOratio secunda;\ntertia.\n", result["right"]["serialized_text"])
        self.assertIn("+Oratio secunda;\n+tertia.\n", result["unified_diff"])
        self.assertFalse(result["historical_ancestry_claimed"])
        self.assertFalse(result["historical_act_claimed"])
        self.assertFalse(result["introduction_date_inferred"])
        self.assertIn("introduction date", result["apparatus_caveat"])

    def test_comparison_json_is_deterministic(self):
        catalogue = history.catalogue(self.source, self.root, act_loader=lambda path: {})
        declaration = catalogue["comparisons"][0]
        self.assertEqual("comparisons/constructed-pair.json", declaration["projection_path"])
        self.assertEqual("configured-not-generated", declaration["status"])
        first = self.compare()
        self.assertEqual(history.json_bytes(first), history.json_bytes(self.compare()))
        out = self.root / "comparison.json"
        history.write_comparison(first, out)
        self.assertEqual(history.json_bytes(first), out.read_bytes())

    def test_comparison_record_binding_checks_actual_source_edition_not_target(self):
        library_edition(self.root, "edition.claimed")
        research = self.root / "research.toml"
        research.write_text(research.read_text() + '\nsource_library_edition_id="edition.claimed"\n')
        self.source.write_text(self.source.read_text().replace(
            '[comparisons.left]\n', '[comparisons.left]\nrecord_id="research:manuscript"\n'))
        unit = self.payload["units"][0]
        unit.update(text_edition_id="edition.unrelated", target_edition_id="edition.claimed")
        with self.assertRaisesRegex(history.HistoryError, "text edition does not match"):
            self.compare()
        unit["text_edition_id"] = "edition.claimed"
        binding = self.compare()["left"]["record_binding"]
        self.assertEqual("checked-declared-identities", binding["status"])
        self.assertEqual(["source_library_edition_id"], binding["checked_fields"])
        del unit["text_edition_id"]
        with self.assertRaisesRegex(history.HistoryError, "text edition does not match"):
            self.compare()

    def test_same_edition_cannot_substitute_another_explicitly_bound_passage(self):
        library_edition(self.root, "edition.anthology")
        research = self.root / "research.toml"
        research.write_text(research.read_text() + '''
source_library_edition_id="edition.anthology"
source_library_passage_ids=["passage.selected"]
source_library_checked_text_artifact_ids=["artifact.selected"]
''')
        self.source.write_text(self.source.read_text().replace(
            '[comparisons.right]\n', '[comparisons.right]\nrecord_id="research:manuscript"\n'))
        for unit in self.payload["units"]:
            unit.update(text_edition_id="edition.anthology", source_id="passage.selected",
                        source_artifact_id="artifact.selected")
        self.assertEqual(3, len(self.compare()["right"]["record_binding"]["checked_fields"]))
        self.payload["units"][1]["source_id"] = "passage.another-liturgy"
        with self.assertRaisesRegex(history.HistoryError, "member source_id does not match"):
            self.compare()
        self.payload["units"][1]["source_id"] = "passage.selected"
        self.payload["units"][1]["source_artifact_id"] = "artifact.another-liturgy"
        with self.assertRaisesRegex(history.HistoryError, "member source_artifact_id does not match"):
            self.compare()

    def test_unmapped_record_does_not_claim_canonical_witness_binding(self):
        self.source.write_text(self.source.read_text().replace(
            '[comparisons.left]\n', '[comparisons.left]\nrecord_id="research:manuscript"\n'))
        result = self.compare()
        self.assertEqual("unestablished-no-canonical-binding", result["left"]["record_binding"]["status"])
        self.assertEqual([], result["left"]["record_binding"]["checked_fields"])
        self.assertEqual("no-catalogue-record", result["right"]["record_binding"]["status"])

    def test_parallel_function_comparison_does_not_claim_same_composition(self):
        same = self.compare()
        self.assertEqual("same-prayer-witnesses", same["identity_claim"])
        self.source.write_text(self.source.read_text().replace(
            'kind="same-prayer-witness-comparison"', 'kind="parallel-liturgical-unit-comparison"'))
        parallel = self.compare()
        self.assertEqual("parallel-function-not-same-composition", parallel["identity_claim"])
        self.assertEqual(same["left"], parallel["left"])
        self.assertEqual(same["right"], parallel["right"])
        self.assertFalse(parallel["historical_ancestry_claimed"])
        catalogue = history.catalogue(self.source, self.root, act_loader=lambda path: {})
        self.assertEqual(parallel["identity_claim"], catalogue["comparisons"][0]["identity_claim"])
        self.payload["units"][0]["text_sha256"] = "0" * 64
        with self.assertRaisesRegex(history.HistoryError, "hash mismatch"):
            self.compare()

    def test_comparison_relationship_requires_matching_catalogue_members(self):
        with (self.root / "research.toml").open("a") as output:
            output.write('\n[[records]]\nid="second"\nbook_label="Second witness"\n')
        self.source.write_text(self.source.read_text().replace(
            '[comparisons.left]\n', '[comparisons.left]\nrecord_id="research:manuscript"\n').replace(
            '[comparisons.right]\n', '[comparisons.right]\nrecord_id="research:second"\n') + '''
[[relationship_sets]]
id="links"
path="relationships.toml"
''')
        relation_path = self.root / "relationships.toml"
        relation_path.write_text('''schema_version=1
record_type="eucharistic-history-relationships"
[[sources]]
id="source"
title="Constructed source"
inspection_status="inspected"
inspection="The exact fixture comparison was inspected."
[[relationships]]
id="sharing"
kind="shared-text"
from="research:manuscript"
to="research:second"
certainty="sourced"
scope="A bounded prayer."
basis="Constructed test alignment."
limitations="No ancestry or introduction date."
evidence=[{source_id="source",locus="Fixture paragraph"}]
comparison_ids=["constructed-pair"]
''')
        payload = self.compare()
        self.assertEqual(["links:sharing"], payload["relationship_ids"])
        self.assertEqual("research:manuscript", payload["left"]["record_id"])
        self.assertFalse(payload["relationships"][0]["directed"])
        self.assertIn("relationships.toml", {row["path"] for row in payload["inputs"]})
        catalogue = history.catalogue(self.source, self.root, act_loader=lambda path: {})
        self.assertEqual(["links:sharing"], catalogue["comparisons"][0]["relationship_ids"])
        self.assertEqual("comparisons/constructed-pair.json", catalogue["relationships"][0]["comparison_links"][0]["projection_path"])
        compressed_catalogue = history.catalogue(self.source, self.root, act_loader=lambda path: {}, compressed=True)
        self.assertEqual("comparisons/constructed-pair.json.gz", compressed_catalogue["comparisons"][0]["projection_path"])
        self.assertEqual("comparisons/constructed-pair.json.gz",
                         compressed_catalogue["relationships"][0]["comparison_links"][0]["projection_path"])
        gz_cat = self.root / "catalogue.json.gz"
        gz_stage = self.root / "stage-history.json.gz"
        history.write_catalogue(compressed_catalogue, gz_cat)
        history.write_catalogue(compressed_catalogue, gz_cat, check=True)
        history.write_stage_history(history.stage_history_projection(compressed_catalogue), gz_stage)
        history.write_stage_history(history.stage_history_projection(compressed_catalogue), gz_stage, check=True)
        from _gzip_packs import is_gzip, read_json_or_gz
        for target in (gz_cat, gz_stage):
            raw = target.read_bytes()
            self.assertTrue(is_gzip(raw))
            self.assertEqual(raw[4:8], b"\x00\x00\x00\x00")
            self.assertEqual(raw[9], 255)
        self.assertEqual(compressed_catalogue, read_json_or_gz(gz_cat))
        xref_path = self.root / "edition-cross-references.json"
        history.write_edition_cross_references(compressed_catalogue, xref_path, self.root)
        self.assertFalse(is_gzip(xref_path.read_bytes()))
        self.source.write_text(self.source.read_text().replace('record_id="research:second"', 'record_id="research:manuscript"'))
        with self.assertRaisesRegex(history.HistoryError, "endpoints do not match"):
            self.compare()
        self.source.write_text(self.source.read_text().replace('record_id="research:manuscript"', 'record_id="research:absent"'))
        with self.assertRaisesRegex(history.HistoryError, "unresolved .* record_id"):
            self.compare()

    def test_missing_duplicate_or_reversed_membership_is_refused(self):
        original = self.source.read_text()
        for replacement, reason in [
            ('["unit.fixture.missing"]', "missing unit IDs"),
            ('["unit.fixture.collect","unit.fixture.collect"]', "distinct ordered"),
            ('["unit.fixture.second","unit.fixture.collect"]', "uncertain source order"),
        ]:
            with self.subTest(replacement=replacement):
                self.source.write_text(original.replace('["unit.fixture.collect","unit.fixture.second"]', replacement))
                with self.assertRaisesRegex(history.HistoryError, reason):
                    self.compare()

    def test_uncertain_membership_and_unsupported_kind_are_refused(self):
        original = self.source.read_text()
        for old, new, reason in [("membership_status=\"established\"", "membership_status=\"uncertain\"", "explicitly established"),
                                 ("kind=\"same-prayer-witness-comparison\"", "kind=\"historical-revision\"", "unsupported comparison kind")]:
            with self.subTest(new=new):
                self.source.write_text(original.replace(old, new))
                with self.assertRaisesRegex(history.HistoryError, reason):
                    self.compare()

    def test_cross_container_group_is_refused(self):
        self.payload["units"][1]["division"] = "another-prayer"
        with self.assertRaisesRegex(history.HistoryError, "uncertain source order or container"):
            self.compare()

    def test_source_or_text_hash_mutation_prevents_comparison(self):
        self.payload["units"][0]["text"] = "Changed without an updated source decision."
        with self.assertRaisesRegex(history.HistoryError, "text hash mismatch"):
            self.compare()
        self.payload["units"][0]["text"] = "Oratio prima.\n"
        (self.root / "witness.txt").write_text("Mutated source artifact")
        with self.assertRaisesRegex(history.HistoryError, "source hash mismatch"):
            self.compare()

    def test_unresolved_apparatus_source_and_denied_publication_are_refused(self):
        original = self.source.read_text()
        self.source.write_text(original.replace('source_refs=["fixture.source"]', 'source_refs=["not-checked"]'))
        with self.assertRaisesRegex(history.HistoryError, "not in its checked source owners"):
            self.compare()
        self.source.write_text(original)
        self.payload["units"][0]["publication"]["surfaces"] = []
        with self.assertRaisesRegex(history.HistoryError, "not permitted"):
            self.compare()


class NativeVersionTests(unittest.TestCase):
    """Real source adapter with synthetic evidence; no historical parent is invented."""
    def setUp(self):
        from test_eucharistic_texts import AdapterBoundaryTests, native_fixture
        import _eucharistic_texts as texts
        AdapterBoundaryTests.setUp(self)
        self.texts = texts
        self.first = native_fixture(self, "first-book")
        self.second = native_fixture(self, "second-book", "Changed native fixture.")
        self.second[0]["date"].update(label="1250", start_year=1250, end_year=1250)
        self.second[3]()
        self.source = self.root / "routing.toml"
        self.source.write_text('''schema_version=1
record_type="catholic-eucharistic-history"
scope_ref="test-only"
[[text_sets]]
id="first"
adapter="native-book:first-book"
[[text_sets]]
id="second"
adapter="native-book:second-book"
[[text_versions]]
id="earlier"
text_set="first"
parents=[]
[[text_versions]]
id="later"
text_set="second"
parents=[{version_id="earlier", evidence_path="src/sources/inventories/eucharistic-books/support/fixture-parentage.json"}]
''')
        self.receipt = {"schema_version": 1, "record_type": "eucharistic-text-parentage", "id": "fixture-parentage",
                        "title": "Synthetic parentage", "status": "verified", "historical_parentage": "established",
                        "git_parent_authorized": True, "text_inheritance": False, "kind": "revision",
                        "reviewer": "fixture-reviewer", "checked_on": "2026-10-17", "basis": "Synthetic test only",
                        "scope": "Two-page synthetic book", "evidence": self.first[0]["date"]["evidence"]}
        self.save_receipt()

    def record(self, *args, **kwargs):
        from test_eucharistic_texts import AdapterBoundaryTests
        return AdapterBoundaryTests.record(self, *args, **kwargs)

    def artifact(self, *args, **kwargs):
        from test_eucharistic_texts import AdapterBoundaryTests
        return AdapterBoundaryTests.artifact(self, *args, **kwargs)

    def save_receipt(self):
        self.receipt["parent_binding_sha256"] = self.first[2]["binding_sha256"]
        self.receipt["child_binding_sha256"] = self.second[2]["binding_sha256"]
        (self.root / self.texts.NATIVE_BOOK_DIRECTORY / "support/fixture-parentage.json").write_text(json.dumps(self.receipt))

    def emit(self, name="corpus"):
        with mock.patch.object(self.texts, "_load_library", return_value=self.library):
            return history.corpus(self.source, self.root, self.root / name, ventilator=owning_ventilator())

    def test_reviewed_versions_form_deterministic_git_diff_without_inherited_text(self):
        result = self.emit()
        repeated = self.emit("repeated")
        self.assertEqual(result["version_branches"], repeated["version_branches"])
        self.assertTrue(result["historical_ancestry_claimed"])
        repo = self.root / "corpus"
        earlier, later = (result["version_branches"][key] for key in ("earlier", "later"))
        self.assertEqual(earlier, history.git(repo, "rev-parse", later + "^").decode().strip())
        changed = history.git(repo, "diff", "--name-only", earlier, later, "--", "text/").decode().splitlines()
        self.assertEqual(["text/native/native-division/unit-1.txt"], changed)
        self.assertEqual(b"Second native fixture.\n", history.git(repo, "show", later + ":text/native/native-division/unit-2.txt"))
        self.assertEqual("946684800", history.git(repo, "show", "-s", "--format=%ct", later).decode().strip())
        metadata = json.loads(history.git(repo, "show", later + ":reconstruction.json"))
        self.assertEqual(1250, metadata["historical_date"]["start_year"])
        self.assertFalse(metadata["text_inheritance"])
        self.assertFalse(metadata["historical_act_claimed"])
        self.assertEqual("explicit-evidence-authorized", metadata["text_ancestry"])
        self.assertIn(history.fingerprint(ROOT, ROOT / "scripts/_eucharistic_stages.py"), metadata["tool_inputs"])
        readme = history.git(repo, "show", later + ":README.md").decode()
        self.assertIn("## Visual Git Diffing", readme)
        self.assertIn("git diff --word-diff=color version/earlier version/later -- text/", readme)
        self.assertTrue(result.get("diff_pairs"))
        self.assertEqual(result["diff_pairs"][0]["verified_parent_edge"], True)
        self.assertEqual(result["diff_pairs"][0]["shared_paths"], 2)

    def test_missing_or_stale_parent_authorization_preserves_prior_artifact(self):
        before = self.emit()["version_branches"]
        self.receipt["git_parent_authorized"] = False
        self.save_receipt()
        with self.assertRaisesRegex(history.HistoryError, "exact reviewed authorization"):
            self.emit()
        held = json.loads((self.root / "corpus" / history.MARKER).read_text())
        self.assertEqual(before, held["version_branches"])
        self.receipt["git_parent_authorized"] = True
        self.save_receipt()
        (self.root / self.texts.NATIVE_BOOK_DIRECTORY / "support/fixture-parentage.json").write_text(json.dumps({**self.receipt, "parent_binding_sha256": "0" * 64}))
        with self.assertRaisesRegex(history.HistoryError, "exact reviewed authorization"):
            self.emit()

    def test_republication_keeps_its_kind_and_materializes_the_child_text(self):
        self.receipt["kind"] = "republication"
        self.save_receipt()
        result = self.emit()
        repo = self.root / "corpus"
        earlier, later = (result["version_branches"][key] for key in ("earlier", "later"))
        self.assertEqual(earlier, history.git(repo, "rev-parse", later + "^").decode().strip())
        metadata = json.loads(history.git(repo, "show", later + ":reconstruction.json"))
        self.assertEqual("republication", metadata["parents"][0]["record"]["kind"])
        self.assertFalse(metadata["text_inheritance"])
        self.assertEqual(b"Changed native fixture.\n", history.git(
            repo, "show", later + ":text/native/native-division/unit-1.txt"))

    def test_descriptive_or_malformed_relationship_kind_cannot_authorize_a_parent(self):
        before = self.emit()["version_branches"]
        for kind in ("edition-succession", "shared-text", "", None, True, ["republication"]):
            with self.subTest(kind=kind):
                self.receipt["kind"] = kind
                self.save_receipt()
                with self.assertRaisesRegex(history.HistoryError, "exact reviewed authorization"):
                    self.emit()
                held = json.loads((self.root / "corpus" / history.MARKER).read_text())
                self.assertEqual(before, held["version_branches"])

    def test_scratch_parentage_receipt_is_not_a_canonical_authorization(self):
        path = self.root / ".scratch/fixture-parentage.json"
        path.parent.mkdir()
        path.write_text(json.dumps(self.receipt))
        self.source.write_text(self.source.read_text().replace(
            "src/sources/inventories/eucharistic-books/support/fixture-parentage.json", ".scratch/fixture-parentage.json"))
        with self.assertRaisesRegex(history.HistoryError, "canonical inventory ownership"):
            self.emit()

    def test_temporal_bounds_are_real_roles_not_git_dates(self):
        self.second[0]["date"].update(label="1100", start_year=1100, end_year=1100)
        self.second[3]()
        self.save_receipt()
        with self.assertRaisesRegex(history.HistoryError, "reverses disjoint"):
            self.emit()
        self.second[0]["date"]["kind"] = "approval"
        self.second[3]()
        self.save_receipt()
        self.assertEqual(2, self.emit()["version_commits"])

    def test_partial_or_forged_complete_adapter_cannot_create_temporal_version(self):
        self.second[1]["unresolved"] = ["missing rubric"]
        self.second[3]()
        with self.assertRaisesRegex(self.texts.AdapterError, "complete extent"):
            self.emit()
        with mock.patch.object(self.texts, "_load_library", return_value=self.library):
            payload = self.texts.load_adapter("native-book:first-book", self.root)
            payload["units"][0]["text"] = "Fabricated text."
            payload["units"][0]["text_sha256"] = history.digest(b"Fabricated text.")
            with self.assertRaisesRegex(history.HistoryError, "differs from its checked source"):
                history.verify_adapter(payload, self.root)

    def test_parent_cycles_are_rejected_even_with_explicit_receipts(self):
        reversed_receipt = {**self.receipt, "parent_binding_sha256": self.second[2]["binding_sha256"],
                            "child_binding_sha256": self.first[2]["binding_sha256"]}
        (self.root / self.texts.NATIVE_BOOK_DIRECTORY / "support/reverse-parentage.json").write_text(json.dumps(reversed_receipt))
        self.source.write_text(self.source.read_text().replace('parents=[]', 'parents=[{version_id="later", evidence_path="src/sources/inventories/eucharistic-books/support/reverse-parentage.json"}]'))
        self.second[0]["date"] = self.first[0]["date"]
        self.second[3]()
        self.save_receipt()
        reversed_receipt["parent_binding_sha256"] = self.second[2]["binding_sha256"]
        (self.root / self.texts.NATIVE_BOOK_DIRECTORY / "support/reverse-parentage.json").write_text(json.dumps(reversed_receipt))
        with self.assertRaisesRegex(history.HistoryError, "cycle"):
            self.emit()


class NativeReadingProjectionTests(unittest.TestCase):
    def setUp(self):
        from test_eucharistic_texts import AdapterBoundaryTests, native_fixture, texts
        self.texts = texts
        AdapterBoundaryTests.setUp(self)
        self.record = lambda *args, **kwargs: AdapterBoundaryTests.record(self, *args, **kwargs)
        self.artifact = lambda *args, **kwargs: AdapterBoundaryTests.artifact(self, *args, **kwargs)
        self.book, self.extent, self.review, self.save = native_fixture(self, wording="ألف باء")
        self.book["languages"] = ["ar"]
        for unit in self.book["units"]:
            unit["language"] = "ar"
        self.save()
        patched = mock.patch.object(texts, "_load_library", return_value=self.library)
        patched.start()
        self.addCleanup(patched.stop)

    def project(self):
        return history.native_text("native-book:fixture-book", self.root)

    def test_literal_units_extent_and_citation_survive_without_storage_paths(self):
        result = self.project()
        self.assertEqual(result, self.project())
        self.assertEqual(result["schema"], history.NATIVE_TEXT_SCHEMA)
        self.assertEqual(result["units"][0]["text"], "ألف باء")
        self.assertEqual(result["units"][0]["direction"], "rtl")
        self.assertEqual(result["units"][0]["source_locator"], "Synthetic page 1")
        self.assertEqual(result["units"][0]["native_path"], ["native-division", "unit-1"])
        self.assertTrue(result["scope"]["complete_declared_extent"])
        self.assertTrue(result["scope"]["whole_book_complete"])
        self.assertEqual(result["witnesses"][0]["scope_pages"], [[1, 2]])
        self.assertNotIn(str(self.root), json.dumps(result))
        self.assertNotIn("path", {key for source in result["sources"] for key in source})
        self.assertTrue(any(source.get("rights_basis") == "Test only" for source in result["sources"]))

    def test_reading_projection_refuses_unreviewed_or_stale_text(self):
        self.review["complete_extent_verified"] = False
        self.save()
        with self.assertRaisesRegex(history.HistoryError, "independent collation"):
            self.project()
        self.review["complete_extent_verified"] = True
        self.save()
        path = self.root / self.texts.NATIVE_BOOK_DIRECTORY / "fixture-book.json"
        changed = json.loads(path.read_text())
        changed["scope"] = "An unreviewed extent change"
        path.write_text(json.dumps(changed))
        with self.assertRaisesRegex(history.HistoryError, "collation is stale"):
            self.project()

    def test_reading_projection_refuses_rights_ineligible_or_changed_literal_body(self):
        record = self.records["artifact.fixture-book.unit1"].data
        record["rights_status"] = "unresolved"
        with self.assertRaisesRegex(history.HistoryError, "publication basis"):
            self.project()
        record["rights_status"] = "public-domain"
        (self.root / record["path"]).write_text("Changed unreviewed text.\n")
        with self.assertRaisesRegex(history.HistoryError, "hash mismatch"):
            self.project()


if __name__ == "__main__":
    unittest.main()
