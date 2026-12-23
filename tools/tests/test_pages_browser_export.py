"""Exercise the optional browser mirror through the real site verifier."""
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import runpy
from types import SimpleNamespace
import unittest
from unittest import mock

try:
    from . import test_public_alpha_browser_products as fixtures
except ImportError:
    import test_public_alpha_browser_products as fixtures


ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / ".github/scripts"


class BrowserDataExportTest(unittest.TestCase):
    def setUp(self):
        self.fixture = fixtures.PublicAlphaBrowserProductsTest(methodName="runTest")
        self.addCleanup(self.fixture.doCleanups)
        scratch = ROOT / os.environ.get("PUBLIC_ALPHA_PACKS_TEST_SCRATCH", ".scratch/tests/browser-export")
        with mock.patch.object(fixtures.source_fixtures, "SCRATCH", scratch):
            self.fixture.setUp()
        self.tool = self.fixture.tool
        self.root = self.fixture.root
        self.budget = SimpleNamespace(**runpy.run_path(str(SCRIPTS / "check-pages-artifact-budget.py")))
        self.exporter = runpy.run_path(str(SCRIPTS / "export-browser-data.py"))
        _, self.site = self.fixture.build()

    def export(self, *, check=False):
        return self.exporter["export"](self.tool, self.budget, check=check)

    def test_mirror_is_exact_served_data_and_site_remains_whole(self):
        before = {p.relative_to(self.site): p.read_bytes() for p in self.site.rglob("*") if p.is_file()}
        result = self.export()
        mirror = self.root / result["directory"]
        raw = (mirror / "browser-data.json").read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), result["manifest_sha256"])
        records = json.loads(raw)["files"]
        served = {p.as_posix() for p in before if p.parts[0] == "browse"}
        self.assertEqual(records.keys(), served)
        self.assertIn("browse/offered/books/Ps/1.json.gz", served)
        self.assertEqual(result["projected_offload_files"], 1)
        self.assertIn("chapter-group-gzip", (mirror / "browse/bibles.json").read_text())
        self.assertEqual(set(mirror.iterdir()), {mirror / "browser-data.json", mirror / "browse"})
        for path in served:
            self.assertEqual((mirror / path).read_bytes(), before[Path(path)])
        self.assertEqual(self.export(check=True)["directory"], result["directory"])
        self.assertEqual(before, {p.relative_to(self.site): p.read_bytes() for p in self.site.rglob("*") if p.is_file()})
        with self.assertRaisesRegex(ValueError, "already exists"):
            self.export()

    def test_archive_projection_keeps_html_preloads(self):
        # A boot-time preload bypasses browser-core's configured data origin.
        path = "browse/offered/books/Ps/1.json.gz"
        preloads = {"sources/index.html": (path,)}
        with mock.patch.dict(self.tool.BROWSER_PAGE_PRELOADS, preloads):
            _, self.site = self.fixture.build()
            result = self.export()
        self.assertEqual(0, result["projected_offload_files"])
        self.assertEqual(result["full_tar_gz_bytes"], result["projected_tar_gz_bytes"])

    def test_existing_export_is_independently_checked(self):
        mirror = self.root / self.export()["directory"]
        path = mirror / "browse/bibles.json"
        data = path.read_bytes()
        path.write_bytes(b"x" * len(data))
        with self.assertRaisesRegex(ValueError, "digest differs"):
            self.export(check=True)
        path.unlink()
        path.symlink_to(self.site / "browse/bibles.json")
        with self.assertRaises(ValueError):
            self.export(check=True)
        path.unlink()
        other = self.root / "copy.json"
        other.write_bytes(data)
        os.link(other, path)
        with self.assertRaisesRegex(ValueError, "unsafe"):
            self.export(check=True)
        path.unlink()
        path.write_bytes(data)
        (mirror / "extra.json").touch()
        with self.assertRaisesRegex(ValueError, "membership"):
            self.export(check=True)
        (mirror / "extra.json").unlink()
        (mirror / "browser-data.json").write_bytes(b"{}")
        with self.assertRaisesRegex(ValueError, "wrong-sized"):
            self.export(check=True)

    def test_rebuilt_checksums_do_not_bless_changed_data(self):
        (self.site / "browse/bibles.json").write_bytes(b"{}")
        self.tool.write_checksums(self.site)
        with self.assertRaisesRegex(self.tool.ReleaseError, "copied browser/data file"):
            self.export()
        self.assertEqual([], list((self.root / ".scratch").glob("browser-origin-*")))

    def test_deployment_target_is_required(self):
        with mock.patch.object(self.tool, "validate_deployment_target",
                               side_effect=self.tool.ReleaseError("target refused")) as validate:
            with self.assertRaisesRegex(self.tool.ReleaseError, "target refused"):
                self.export()
        self.assertEqual(validate.call_args.args[1], "github-pages")
        self.assertIn("browse/bibles.json", validate.call_args.kwargs["topology"])
        self.assertEqual([], list((self.root / ".scratch").glob("browser-origin-*")))

    def test_failed_final_source_check_cannot_install_export(self):
        held = self.tool.held_repository_inputs

        @contextmanager
        def fail_on_exit(**kwargs):
            with held(**kwargs):
                yield
            raise self.tool.ReleaseError("late source failure")

        with mock.patch.object(self.tool, "held_repository_inputs", fail_on_exit):
            with self.assertRaisesRegex(self.tool.ReleaseError, "late source failure"):
                self.export()
        self.assertEqual([], list((self.root / ".scratch").glob("browser-origin-*")))

    def test_projection_does_not_relax_compressed_limit(self):
        measure = self.budget.measure_site
        limit = self.budget.COMPRESSED_TAR_GZ_FAIL
        with mock.patch.dict(measure.__globals__, _tar_gz_size=mock.Mock(side_effect=[limit, 1])):
            with self.assertRaisesRegex(ValueError, "compressed Pages tar.gz"):
                self.export()
        self.assertEqual([], list((self.root / ".scratch").glob("browser-origin-*")))
        metrics = measure(self.site)
        self.assertNotIn("projected_tar_gz_bytes", metrics)
        self.assertEqual(metrics["tar_gz_headroom_bytes"], limit - metrics["tar_gz_bytes"])
