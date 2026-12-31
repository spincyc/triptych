#!/usr/bin/env python3
"""Focused tests for Make-driven deterministic browser-data staging."""
from __future__ import annotations

import contextlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _browser_data as bd


class BrowserDataRootTests(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / ".scratch/tests/browser-data"
        scratch.mkdir(parents=True, exist_ok=True)
        temp = tempfile.TemporaryDirectory(dir=scratch, prefix="root-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_root_defaults_to_build_browser_data_and_honors_env_override(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("TRIPTYCH_BROWSER_DATA_ROOT", None)
            self.assertEqual(bd.browser_data_root(self.root), self.root / "build/browser-data")
        with mock.patch.dict(os.environ, {"TRIPTYCH_BROWSER_DATA_ROOT": ".scratch/custom-data"}):
            self.assertEqual(bd.browser_data_root(self.root), self.root / ".scratch/custom-data")

    def test_tracked_web_data_tree_and_symlinks_are_refused(self):
        with self.assertRaisesRegex(bd.DataError, "outside tracked src/web/data"):
            bd.browser_data_root(self.root, data_root="src/web/data")
        with self.assertRaisesRegex(bd.DataError, "outside tracked src/web/data"):
            bd.assert_working_output(self.root, self.root / "src/web/data/bibles.json")
        real_dir = self.root / "real"
        real_dir.mkdir()
        link = self.root / "link"
        link.symlink_to(real_dir, target_is_directory=True)
        with self.assertRaisesRegex(bd.DataError, "symlink|unsafe"):
            bd.assert_working_output(self.root, link / "out")

    def test_a_relative_output_starts_from_the_working_directory(self):
        elsewhere = self.root / "elsewhere"
        elsewhere.mkdir()
        with contextlib.chdir(elsewhere):
            self.assertEqual(bd.assert_working_output(self.root, Path("out")),
                             Path(os.path.abspath("out")))
            self.assertNotEqual(bd.assert_working_output(self.root, Path("out")), self.root / "out")
        with contextlib.chdir(self.root), self.assertRaisesRegex(bd.DataError, "outside tracked src/web/data"):
            bd.assert_working_output(self.root, Path("src/web/data/bibles.json"))

    def test_rights_stripping_removes_only_generated_sha_rows(self):
        before = (
            "# Policy\n\nKeep this prose.\n\n"
            "## Exact approved reader-facing site sources\n\n"
            "| Path | SHA-256 |\n| --- | --- |\n"
            f"| `README.md` | `{'a' * 64}` |\n\n"
            "## Operational controls\n\nKeep this too.\n"
        ).encode("utf-8")
        after = before.replace(b"a" * 64, b"b" * 64)
        self.assertEqual(bd._rights(before), bd._rights(after))
        self.assertIn(b"Keep this prose.", bd._rights(before))
        self.assertIn(b"Keep this too.", bd._rights(before))
        self.assertNotIn(b"a" * 64, bd._rights(before))

    def test_canonical_source_paths_binds_only_generator_make_and_lock_files(self):
        (self.root / "Makefile").write_text("all:\n", encoding="utf-8")
        (self.root / "make").mkdir()
        (self.root / "make/browser-data.mk").write_text("# mk\n", encoding="utf-8")
        (self.root / "scripts").mkdir()
        (self.root / "scripts/_browser_data.py").write_text("# py\n", encoding="utf-8")
        (self.root / "scripts/__pycache__").mkdir()
        (self.root / "scripts/__pycache__/x.pyc").write_bytes(b"pyc")
        (self.root / "tools/tests").mkdir(parents=True)
        (self.root / "tools/index-bible").write_text("# tool\n", encoding="utf-8")
        (self.root / "tools/tests/test_fake.py").write_text("# test\n", encoding="utf-8")
        (self.root / "requirements-tools.txt").write_text("PyYAML==6.0\n", encoding="utf-8")
        (self.root / "src/sources/bibles/knox/chapters/Gen").mkdir(parents=True)
        (self.root / "src/sources/bibles/knox/chapters/Gen/1.json").write_text("{}\n", encoding="utf-8")

        paths = bd.canonical_source_paths(self.root)
        self.assertEqual(
            paths,
            {
                "Makefile",
                "make/browser-data.mk",
                "scripts/_browser_data.py",
                "tools/index-bible",
                "requirements-tools.txt",
            },
        )


class BrowserDataStageTests(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / ".scratch/tests/browser-data"
        scratch.mkdir(parents=True, exist_ok=True)
        temp = tempfile.TemporaryDirectory(dir=scratch, prefix="stage-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "src/sources/calendars").mkdir(parents=True)
        (self.root / "src/sources/calendars/spec.yaml").write_text("version: 1\n", encoding="utf-8")
        (self.root / "src/sources/inventories").mkdir(parents=True)
        (self.root / "src/sources/inventories/publications-v1.toml").write_text("n = 1\n", encoding="utf-8")
        (self.root / "tools").mkdir()
        self.log = self.root / "producer.log"
        # Fake calendar-days producer writing one or two JSON files based on spec.yaml.
        tool = self.root / "tools/calendar-days"
        tool.write_text(
            "import json, os, sys\n"
            "from pathlib import Path\n"
            "args = sys.argv[1:]\n"
            "out = Path(args[args.index('--out') + 1])\n"
            "src_root = Path(args[args.index('--root') + 1])\n"
            "spec = (src_root / 'spec.yaml').read_text(encoding='utf-8').strip()\n"
            "with open(os.environ['BD_TEST_LOG'], 'a', encoding='utf-8') as f:\n"
            "    f.write(spec + '\\n')\n"
            "target = out / 'structure/calendar'\n"
            "target.mkdir(parents=True, exist_ok=True)\n"
            "(target / '2026.json').write_text(json.dumps({'spec': spec}) + '\\n', encoding='utf-8')\n"
            "if spec == 'version: 1':\n"
            "    (target / 'orphan.json').write_text('{}\\n', encoding='utf-8')\n",
            encoding="utf-8",
        )
        self.env = mock.patch.dict(os.environ, {"BD_TEST_LOG": str(self.log)})
        self.env.start()
        self.addCleanup(self.env.stop)

    def test_single_pass_build_idempotence_stale_rebuild_and_orphan_removal(self):
        dest = self.root / "build/browser-data"
        first = bd.build_family(self.root, "calendar", data_root=dest)
        self.assertEqual(first["status"], "built")
        self.assertTrue((dest / "structure/calendar/2026.json").is_file())
        self.assertTrue((dest / "structure/calendar/orphan.json").is_file())
        self.assertEqual(self.log.read_text(encoding="utf-8").splitlines(), ["version: 1"])

        # Second invocation with unchanged inputs is a no-op.
        second = bd.build_family(self.root, "calendar", data_root=dest)
        self.assertEqual(second["status"], "current")
        self.assertEqual(second["fingerprint"], first["fingerprint"])
        self.assertEqual(self.log.read_text(encoding="utf-8").splitlines(), ["version: 1"])

        # Editing an excluded review inventory does not stale calendar.
        (self.root / "src/sources/inventories/publications-v1.toml").write_text("n = 2\n", encoding="utf-8")
        third = bd.build_family(self.root, "calendar", data_root=dest)
        self.assertEqual(third["status"], "current")
        self.assertEqual(self.log.read_text(encoding="utf-8").splitlines(), ["version: 1"])

        # Editing an unrelated tool or Make fragment does not stale calendar.
        (self.root / "tools/public-alpha").write_text("#!/usr/bin/env python3\nX = 1\n", encoding="utf-8")
        (self.root / "make").mkdir(exist_ok=True)
        (self.root / "make/pages.mk").write_text("# pages\n", encoding="utf-8")
        unrelated = bd.build_family(self.root, "calendar", data_root=dest)
        self.assertEqual(unrelated["status"], "current")
        self.assertEqual(unrelated["fingerprint"], first["fingerprint"])

        # Editing a locally imported helper module DOES stale calendar.
        (self.root / "scripts").mkdir(exist_ok=True)
        (self.root / "scripts/_cal_helper.py").write_text("VAL = 1\n", encoding="utf-8")
        producer = self.root / "tools/calendar-days"
        producer.write_text(
            "import pathlib, sys\n"
            "sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'scripts'))\n"
            "import _cal_helper\n"
            + producer.read_text(encoding="utf-8"),
            encoding="utf-8",
        )
        imported = bd.build_family(self.root, "calendar", data_root=dest)
        self.assertEqual(imported["status"], "built")
        (self.root / "scripts/_cal_helper.py").write_text("VAL = 2\n", encoding="utf-8")
        imported2 = bd.build_family(self.root, "calendar", data_root=dest)
        self.assertEqual(imported2["status"], "built")
        self.assertNotEqual(imported2["fingerprint"], imported["fingerprint"])

        # Editing canonical calendar source triggers one rebuild and prunes stale orphan.
        (self.root / "src/sources/calendars/spec.yaml").write_text("version: 2\n", encoding="utf-8")
        fourth = bd.build_family(self.root, "calendar", data_root=dest)
        self.assertEqual(fourth["status"], "built")
        self.assertNotEqual(fourth["fingerprint"], first["fingerprint"])
        self.assertEqual(json.loads((dest / "structure/calendar/2026.json").read_text()), {"spec": "version: 2"})
        self.assertFalse((dest / "structure/calendar/orphan.json").exists())
        self.assertEqual(
            self.log.read_text(encoding="utf-8").splitlines(),
            ["version: 1", "version: 1", "version: 1", "version: 2"],
        )

    def test_real_repo_code_closures_exclude_unrelated_tools(self):
        repo = Path(__file__).resolve().parents[2]
        for fam_id, family in bd.FAMILY_BY_ID.items():
            code = bd._family_code_files(repo, family)
            self.assertNotIn("tools/public-alpha", code, fam_id)
            self.assertNotIn("make/pages.mk", code, fam_id)
            self.assertIn("scripts/_browser_data.py", code, fam_id)
            self.assertIn("make/browser-data.mk", code, fam_id)
        self.assertIn("scripts/web-shim.tex", bd._family_code_files(repo, bd.FAMILY_BY_ID["web-editions"]))
        self.assertIn("tools/source-library", bd._family_code_files(repo, bd.FAMILY_BY_ID["sources"]))
        self.assertNotIn("tools/source-library", bd._family_code_files(repo, bd.FAMILY_BY_ID["calendar"]))

    def test_open_browser_data_reads_directly_and_rejects_missing_or_symlinks(self):
        dest = self.root / "build/browser-data"
        with self.assertRaisesRegex(bd.DataError, "make prepare-browser-data"):
            with bd.open_browser_data(self.root, families=("calendar",), data_root=dest):
                pass
        bd.build_family(self.root, "calendar", data_root=dest)
        with bd.open_browser_data(self.root, families=("calendar",), data_root=dest) as held:
            self.assertEqual(held.data_root, dest)
            self.assertIs(bd.require_browser_data(self.root), held)
            self.assertIn("structure/calendar/2026.json", held.files)
            self.assertEqual(held.files["structure/calendar/2026.json"], dest / "structure/calendar/2026.json")
            self.assertEqual(held.delivery_by_path["structure/calendar/2026.json"], "browser-data")
        with self.assertRaisesRegex(bd.DataError, "open_browser_data"):
            bd.require_browser_data(self.root)

        # Symlink member inside browser data is refused.
        outside = self.root / "outside.json"
        outside.write_text("{}\n", encoding="utf-8")
        target = dest / "structure/calendar/2026.json"
        target.unlink()
        target.symlink_to(outside)
        with self.assertRaisesRegex(bd.DataError, "invalid browser data member"):
            bd.load_browser_data(self.root, families=("calendar",), data_root=dest)

    def test_original_input_guard_blocks_historical_papal_originals(self):
        (self.root / "release/papal-documents/inputs").mkdir(parents=True)
        (self.root / "release/papal-documents/inputs/original.html").write_text("<html/>", encoding="utf-8")
        (self.root / "tools/calendar-days").write_text(
            "from pathlib import Path\n"
            "Path('release/papal-documents/inputs/original.html').read_text()\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(bd.DataError, "historical input originals"):
            bd.build_family(self.root, "calendar", data_root=self.root / "build/browser-data")


class MakefileBrowserDataDagTests(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / ".scratch/tests/browser-data"
        scratch.mkdir(parents=True, exist_ok=True)
        temp = tempfile.TemporaryDirectory(dir=scratch, prefix="make-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "make").mkdir()
        shutil.copy2(ROOT / "make/browser-data.mk", self.root / "make/browser-data.mk")
        (self.root / "Makefile").write_text(
            f"PYTHON := {sys.executable}\nPDF_JOBS := 2\ninclude make/browser-data.mk\n",
            encoding="utf-8",
        )
        (self.root / "scripts").mkdir()
        self.log = self.root / "calls.jsonl"
        (self.root / "scripts/_browser_data.py").write_text(
            "import json, os, sys\n"
            "from pathlib import Path\n"
            "args = sys.argv[1:]\n"
            "fam = args[args.index('--family') + 1]\n"
            "out = Path(args[args.index('--out') + 1])\n"
            "stamps = out / '.stamps'\n"
            "stamps.mkdir(parents=True, exist_ok=True)\n"
            "(stamps / f'{fam}.stamp').write_text('ok\\n', encoding='utf-8')\n"
            "with open(os.environ['BD_MAKE_LOG'], 'a', encoding='utf-8') as f:\n"
            "    f.write(json.dumps(args) + '\\n')\n",
            encoding="utf-8",
        )
        self.env = {**os.environ, "BD_MAKE_LOG": str(self.log)}
        for key in ("MAKEFLAGS", "MFLAGS", "MAKELEVEL", "MAKEOVERRIDES", "TRIPTYCH_BROWSER_DATA_ROOT",
                    "TRIPTYCH_BROWSER_DATA_PREPARED"):
            self.env.pop(key, None)

    def run_make(self, *args: str, env_extra: dict[str, str] | None = None, check: bool = True):
        env = {**self.env, **(env_extra or {})}
        result = subprocess.run(
            ["make", "--no-print-directory", *args],
            cwd=self.root,
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )
        if check and result.returncode != 0:
            self.fail(f"make {' '.join(args)} failed:\n{result.stdout}\n{result.stderr}")
        return result

    def calls(self) -> list[list[str]]:
        if not self.log.exists():
            return []
        return [json.loads(line) for line in self.log.read_text(encoding="utf-8").splitlines()]

    def test_single_family_builds_only_that_family(self):
        self.run_make("browser-data-calendar")
        self.assertEqual(
            self.calls(),
            [["build", "--family", "calendar", "--out", "build/browser-data"]],
        )

    def test_sources_alone_does_not_pull_propers_but_combined_orders_propers_first(self):
        self.run_make("browser-data-sources")
        self.assertEqual([c[2] for c in self.calls()], ["sources"])
        self.log.unlink()
        self.run_make("-j4", "browser-data-propers", "browser-data-sources")
        fams = [c[2] for c in self.calls()]
        self.assertEqual(fams, ["propers", "sources"])

    def test_prepare_browser_data_builds_all_thirteen_families_once_and_passes_jobs_to_web_editions(self):
        self.run_make("-j4", "prepare-browser-data")
        calls = self.calls()
        fams = [c[2] for c in calls]
        self.assertEqual(len(fams), len(bd.FAMILY_IDS))
        self.assertEqual(set(fams), set(bd.FAMILY_IDS))
        self.assertLess(fams.index("propers"), fams.index("sources"))
        web_call = next(c for c in calls if c[2] == "web-editions")
        self.assertEqual(web_call, ["build", "--family", "web-editions", "--out", "build/browser-data", "--jobs", "2"])

    def test_prepared_mode_checks_stamp_without_reinvoking_stage_and_clean_removes_dir(self):
        missing = self.run_make("browser-data-calendar", env_extra={"TRIPTYCH_BROWSER_DATA_PREPARED": "1"}, check=False)
        self.assertNotEqual(missing.returncode, 0)
        self.assertEqual(self.calls(), [])
        self.run_make("browser-data-calendar")
        self.log.unlink()
        self.run_make("browser-data-calendar", env_extra={"TRIPTYCH_BROWSER_DATA_PREPARED": "1"})
        self.assertEqual(self.calls(), [])
        self.run_make("clean-browser-data")
        self.assertFalse((self.root / "build/browser-data").exists())


class MakefileSourceLibraryDagTests(unittest.TestCase):
    """The shared library has one producer, ahead of everything that reads it."""

    def setUp(self):
        scratch = ROOT / ".scratch/tests/source-library-make"
        scratch.mkdir(parents=True, exist_ok=True)
        temp = tempfile.TemporaryDirectory(dir=scratch, prefix="make-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "make").mkdir()
        for name in ("browser-data.mk", "source-library.mk"):
            shutil.copy2(ROOT / "make" / name, self.root / "make" / name)
        self.log = self.root / "calls.jsonl"
        recorder = self.root / "record.py"
        recorder.write_text(
            "import json, os, sys\n"
            "with open(os.environ['LIBRARY_MAKE_LOG'], 'a', encoding='utf-8') as log:\n"
            "    log.write(json.dumps([os.environ.get('PYTHON_CPU_COUNT'), *sys.argv[1:]]) + '\\n')\n",
            encoding="utf-8",
        )
        gates = "check-source-graph check-source-family-migration deployment-calendar-masses deployment-propers"
        (self.root / "Makefile").write_text(
            f"PYTHON := {sys.executable} record.py\nPDF_JOBS := 2\n"
            "SOURCE_LIBRARY_TOOL := tools/tpt source-library\n"
            f"gates: {gates}\ngates: export PYTHON_CPU_COUNT := 1\n"
            f"{gates}:\n\t@$(PYTHON) $@\n"
            "include $(sort $(wildcard make/*.mk))\n",
            encoding="utf-8",
        )
        self.env = {**os.environ, "LIBRARY_MAKE_LOG": str(self.log)}
        for key in ("MAKEFLAGS", "MFLAGS", "MAKELEVEL", "MAKEOVERRIDES", "PYTHON_CPU_COUNT",
                    "TRIPTYCH_BROWSER_DATA_ROOT", "TRIPTYCH_BROWSER_DATA_PREPARED"):
            self.env.pop(key, None)

    def calls(self, *goals, **environment):
        self.log.unlink(missing_ok=True)
        subprocess.run(["make", "--no-print-directory", *goals], cwd=self.root, check=True,
                       env={**self.env, **environment}, capture_output=True, text=True)
        return [json.loads(line) for line in self.log.read_text(encoding="utf-8").splitlines()]

    PREPARE = ["tools/tpt", "source-library", "prepare"]

    def test_parallel_gates_and_families_share_one_earlier_producer(self):
        calls = self.calls("-j8", "gates", "browser-data-propers", "browser-data-act-history")
        self.assertEqual(self.PREPARE, calls[0][1:])
        self.assertEqual(1, sum(call[1:] == self.PREPARE for call in calls))
        self.assertEqual(7, len(calls))

    def test_the_producer_keeps_the_callers_cpus_while_gates_reserve_one(self):
        for given, expected in (({}, "default"), ({"PYTHON_CPU_COUNT": "3"}, "3")):
            with self.subTest(given=given):
                calls = self.calls("-j2", "gates", **given)
                self.assertEqual(expected, calls[0][0])
                self.assertEqual({"1"}, {call[0] for call in calls[1:]})

    def test_unrelated_families_and_prepared_data_do_not_load_the_library(self):
        self.assertNotIn(self.PREPARE, [call[1:] for call in self.calls("browser-data-calendar")])
        stamps = self.root / "build/browser-data/.stamps"
        stamps.mkdir(parents=True)
        (stamps / "propers.stamp").write_text("ok\n")
        self.log.write_text("")
        result = subprocess.run(
            ["make", "--no-print-directory", "browser-data-propers"], cwd=self.root, check=True,
            env={**self.env, "TRIPTYCH_BROWSER_DATA_PREPARED": "1"}, capture_output=True, text=True)
        self.assertEqual(("", ""), (self.log.read_text(), result.stderr))


if __name__ == "__main__":
    unittest.main()
