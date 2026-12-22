"""Tests for the mechanical release-binding bookkeeping tool."""

import contextlib
import hashlib
import importlib.machinery
import importlib.util
import io
import json
import pathlib
import sys
import tempfile
import unittest

REPO = pathlib.Path(__file__).resolve().parents[2]
TOOL_PATH = REPO / "tools" / "release-bindings"


def load_tool():
    loader = importlib.machinery.SourceFileLoader(
        "test_release_bindings_tool", str(TOOL_PATH)
    )
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


RIGHTS_TEMPLATE = """# Rights record

## Basis and authority

Recorded basis.

## Exact approved snapshots

| Publication ID | SHA-256 |
| --- | --- |
| `articles/example` | `{gpt_hash}` |
| `claude:articles/example` | `{claude_hash}` |

## Exact approved reader-facing site sources

| Repository path | SHA-256 |
| --- | --- |
| `README.md` | `{readme_hash}` |

## Operational controls

Controls text.
"""


class ReleaseBindingsTests(unittest.TestCase):
    def setUp(self):
        self.tool = load_tool()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = pathlib.Path(self.tmp.name)
        (self.root / "pdf/gpt/articles").mkdir(parents=True)
        (self.root / "pdf/claude/articles").mkdir(parents=True)
        (self.root / "release/rights").mkdir(parents=True)
        self.gpt_pdf = self.root / "pdf/gpt/articles/example.pdf"
        self.claude_pdf = self.root / "pdf/claude/articles/example.pdf"
        self.readme = self.root / "README.md"
        self.gpt_pdf.write_bytes(b"gpt pdf v1")
        self.claude_pdf.write_bytes(b"claude pdf v1")
        self.readme.write_bytes(b"readme v1")
        self.record = self.root / "release/rights/record.md"
        self.record.write_text(
            RIGHTS_TEMPLATE.format(
                gpt_hash=sha(b"gpt pdf v1"),
                claude_hash=sha(b"claude pdf v1"),
                readme_hash=sha(b"readme v1"),
            )
        )
        manifest = {
            "schema_version": 2,
            "release_id": "public-alpha",
            "provider": "gpt",
            "providers": ["gpt", "claude"],
            "authorizations": {
                "auth-1": {
                    "rights_record": "release/rights/record.md",
                    "rights_record_sha256": "0" * 64,
                    "approved_on": "2026-07-24",
                    "effective_at": "2026-07-24T00:00:00-05:00",
                }
            },
            "publications": [
                {
                    "id": "articles/example",
                    "catalog": "library/faith.md",
                    "status": "release",
                    "gates": [],
                    "approval": {
                        "authorization": "auth-1",
                        "pdf_sha256": sha(b"gpt pdf v1"),
                    },
                },
                {
                    "id": "claude:articles/example",
                    "catalog": "library/faith.md",
                    "status": "release",
                    "gates": [],
                    "approval": {
                        "authorization": "auth-1",
                        "pdf_sha256": sha(b"claude pdf v1"),
                    },
                },
            ],
        }
        self.manifest_path = self.root / "release/public-alpha.json"
        self.manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
        self.tool.ROOT = self.root
        self.tool.MANIFEST = self.manifest_path

    def read_manifest(self):
        return json.loads(self.manifest_path.read_text())

    def capture_status(self):
        """(exit code, printed lines) for a read-only status run."""
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            code = self.tool.report_status(self.tool.load_manifest())
        return code, stream.getvalue().splitlines()

    def test_refresh_retires_legacy_hashes_and_status_reports_exact(self):
        manifest = self.read_manifest()
        manifest["authorizations"]["auth-1"]["site_sources"] = {
            "README.md": sha(b"readme v1")
        }
        self.manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

        code, lines = self.capture_status()
        self.assertEqual(1, code)
        self.assertTrue(any("stale legacy site_sources" in line for line in lines), lines)
        self.assertTrue(any("stale site-source digest" in line for line in lines), lines)
        self.assertTrue(any("stale rights_record_sha256" in line for line in lines), lines)

        changes = self.tool.refresh(self.tool.load_manifest())
        self.assertIn("retired legacy site_sources", changes)
        self.assertIn("rights_record_sha256", changes)
        self.assertNotIn("site_sources", self.read_manifest()["authorizations"]["auth-1"])
        self.assertNotIn("`README.md`", self.record.read_text())
        self.assertEqual([], self.tool.refresh(self.tool.load_manifest()))
        code, lines = self.capture_status()
        self.assertEqual(0, code)
        self.assertEqual(["exact: 0 stale binding(s)"], lines)

    def test_ordinary_source_and_pdf_edits_do_not_stale_release_bindings(self):
        self.tool.refresh(self.tool.load_manifest())
        self.readme.write_bytes(b"readme v2")
        self.claude_pdf.write_bytes(b"claude pdf v2")
        self.assertEqual(0, self.tool.report_status(self.tool.load_manifest()))
        self.assertEqual([], self.tool.refresh(self.tool.load_manifest()))

    def test_status_fails_when_rights_record_changes_without_refresh(self):
        self.tool.refresh(self.tool.load_manifest())
        self.assertEqual(0, self.capture_status()[0])

        self.record.write_text(self.record.read_text() + "\nExtra note.\n")
        code, lines = self.capture_status()
        self.assertEqual(1, code)
        self.assertEqual(["stale rights_record_sha256", "stale: 1 stale binding(s)"], lines)

        changes = self.tool.refresh(self.tool.load_manifest())
        self.assertEqual(["rights_record_sha256"], changes)
        self.assertEqual(0, self.capture_status()[0])

    def test_status_fails_when_legacy_site_digest_row_is_present(self):
        self.tool.refresh(self.tool.load_manifest())
        text = self.record.read_text().replace(
            "## Operational controls",
            "| `release/public-alpha.json:site_sources` | `" + "a" * 64 + "` |\n\n## Operational controls",
        )
        self.record.write_text(text)
        manifest = self.read_manifest()
        manifest["authorizations"]["auth-1"]["rights_record_sha256"] = sha(
            self.record.read_bytes()
        )
        self.manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

        code, lines = self.capture_status()
        self.assertEqual(1, code)
        self.assertIn("stale site-source digest", lines[0])

    def test_refresh_leaves_legacy_expected_counts_untouched(self):
        manifest = self.read_manifest()
        manifest["expected_counts"] = {"publications": 99}
        self.manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
        changes = self.tool.refresh(self.tool.load_manifest())
        self.assertNotIn("expected_counts", changes)
        expected = self.read_manifest()["expected_counts"]
        self.assertEqual(99, expected["publications"])

    def test_deprecated_refresh_flags_remain_no_ops(self):
        self.tool.refresh(self.tool.load_manifest())
        self.assertEqual(
            [],
            self.tool.refresh(self.tool.load_manifest(), adopt=True, only=["README.md"]),
        )

    def test_add_publication_qualifies_and_rejects_duplicates(self):
        publication_id = self.tool.add_publication(
            self.tool.load_manifest(),
            "claude",
            "articles/second",
            "library/faith.md",
            "hold",
        )
        self.assertEqual("claude:articles/second", publication_id)
        record_path = (
            self.root / "release/publications/claude/articles/second.json"
        )
        entry = json.loads(record_path.read_text())
        self.assertEqual("hold", entry["status"])
        self.assertIsNone(entry["authorization"])
        self.assertNotIn("pdf_sha256", entry)
        with self.assertRaises(self.tool.BindingError):
            self.tool.add_publication(
                self.tool.load_manifest(),
                "claude",
                "articles/second",
                "library/faith.md",
                "hold",
            )

    def test_add_alpha_needs_no_installed_pdf_but_a_known_provider(self):
        self.tool.add_publication(
            self.tool.load_manifest(),
            "claude",
            "articles/unprinted",
            "library/faith.md",
            "alpha",
        )
        self.assertFalse((self.root / "pdf/claude/articles/unprinted.pdf").exists())
        record = json.loads(
            (self.root / "release/publications/claude/articles/unprinted.json").read_text()
        )
        self.assertEqual("alpha", record["status"])
        with self.assertRaises(self.tool.BindingError):
            self.tool.add_publication(
                self.tool.load_manifest(),
                "mistral",
                "articles/example",
                "library/faith.md",
                "hold",
            )

    def test_migrate_publications_creates_local_records_and_prunes_aggregates(self):
        manifest = self.read_manifest()
        manifest["expected_counts"] = {"publications": 2}
        self.manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
        migrated = self.tool.migrate_publications(self.tool.load_manifest())

        self.assertEqual(2, migrated)
        manifest = self.read_manifest()
        self.assertNotIn("publications", manifest)
        self.assertNotIn("expected_counts", manifest)
        gpt_record = json.loads(
            (
                self.root
                / "release/publications/gpt/articles/example.json"
            ).read_text()
        )
        self.assertEqual("alpha", gpt_record["status"])
        self.assertEqual("auth-1", gpt_record["authorization"])
        self.assertNotIn("pdf_sha256", gpt_record)

    def test_migrated_inventory_summary_needs_no_installed_pdfs(self):
        self.tool.migrate_publications(self.tool.load_manifest())

        schema, counts = self.tool.publication_status_counts(
            self.tool.load_manifest()
        )

        self.assertEqual("records", schema)
        self.assertEqual({"alpha": 2, "hold": 0}, counts)
        summary = self.tool.publication_clearance_summary(schema, counts)
        self.assertIn("covers all 2 public-alpha publications", summary)

        self.claude_pdf.unlink()
        self.assertEqual(
            (schema, counts),
            self.tool.publication_status_counts(self.tool.load_manifest()),
        )

    def test_approve_records_note_and_refreshes(self):
        self.tool.refresh(self.tool.load_manifest())
        with self.assertRaises(self.tool.BindingError):
            self.tool.approve(self.tool.load_manifest(), "   ", "America/Chicago")
        self.tool.approve(
            self.tool.load_manifest(),
            "Approve the exact current snapshot.",
            "America/Chicago",
        )
        record_text = self.record.read_text()
        self.assertIn("Approve the exact current snapshot.", record_text)
        self.assertIn("Supplemental exact-current-snapshot clearance", record_text)
        self.assertIn("verified directly from canonical repository", record_text)
        self.assertEqual(0, self.tool.report_status(self.tool.load_manifest()))

    def test_approve_refuses_stale_rights_record_or_legacy_site_sources(self):
        with self.assertRaises(self.tool.BindingError) as failure:
            self.tool.approve(
                self.tool.load_manifest(), "Approve the snapshot.", "America/Chicago"
            )
        self.assertIn("refresh-release-bindings", str(failure.exception))

        self.tool.refresh(self.tool.load_manifest())
        manifest = self.read_manifest()
        manifest["authorizations"]["auth-1"]["site_sources"] = {"README.md": "a" * 64}
        self.manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
        with self.assertRaises(self.tool.BindingError) as failure:
            self.tool.approve(
                self.tool.load_manifest(), "Approve the snapshot.", "America/Chicago"
            )
        self.assertIn("legacy site_sources", str(failure.exception))

    def test_other_sections_survive_retirement_byte_for_byte(self):
        original = self.record.read_text()
        self.tool.refresh(self.tool.load_manifest())
        record_text = self.record.read_text()
        header = self.tool.SITE_HEADER
        self.assertEqual(
            original[: original.index(header)], record_text[: record_text.index(header)]
        )
        self.assertTrue(record_text.endswith("## Operational controls\n\nControls text.\n"))

    def test_browser_rights_helper_remains_compatible(self):
        sys.path.insert(0, str(REPO / "scripts"))
        try:
            import _browser_data as products
        finally:
            sys.path.remove(str(REPO / "scripts"))
        self.tool.refresh(self.tool.load_manifest())
        self.assertTrue(products._rights(self.record.read_bytes()))


if __name__ == "__main__":
    unittest.main()
