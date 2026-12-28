"""Prepared act-history browser products are exact and orphan-free.

The structure writer used to update one slice in a shared directory.  That
could leave both changed fragments and files whose source row had disappeared,
and no deployment gate compared what the browser served with a fresh
derivation.  These tests exercise the complete projection and, critically, the
three distinct drift shapes against temporary copies so the refusal itself is
proved without changing a committed product or requiring the removed snapshot.
"""

from __future__ import annotations

import json
from functools import lru_cache
import importlib.machinery
import importlib.util
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import tomllib
from types import SimpleNamespace
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from _gzip_packs import bucket_name, is_gzip, read_json_or_gz
from tools.tests._product_data import browser_data_root


TPT = ROOT / "tools" / "tpt"
FAMILY = pathlib.Path("structure/act-history")
SCRATCH = ROOT / ".scratch/act-history-replay/structure-tests"


def temporary_directory(**kwargs):
    SCRATCH.mkdir(parents=True, exist_ok=True)
    return tempfile.TemporaryDirectory(dir=SCRATCH, **kwargs)


def comparison_paths() -> set[str]:
    routing = ROOT / "src/sources/inventories/catholic-eucharistic-history-v1.toml"
    configured = tomllib.loads(routing.read_text())
    return {f"comparisons/{row['id']}.json.gz" for row in configured.get("comparisons", [])}


def expected_file_count() -> int:
    # Each act of the four tracked slices has one state and one station. Beside them
    # stand 80 compacted files (4 spines, 4 units.json.gz, 67 unit-packs, 1 search.json,
    # 4 search shards); coverage adds index.json, catalogue.json.gz, stage-history.json.gz,
    # plain edition-cross-references.json, one gzipped file per comparison with one
    # for the source files they share, and one gzipped file per bound native constituent.
    return 85 + 2 * station_count() + len(comparison_paths()) + len(native_text_paths()) + len(mass_paths())


@lru_cache(maxsize=1)
def station_count() -> int:
    """The acts of the four slices, as the tool reads them from their files: one file may include or extend another."""
    loader = importlib.machinery.SourceFileLoader("act_history_count", str(ROOT / "tools/act-history"))
    tool = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(tool)
    return sum(len(tool.load(ROOT / f"src/sources/inventories/{name}-acts-v1.toml")["acts"])
               for name in ("canon-law", "roman-holy-week", "latin-missal", "eastern-liturgies"))


def mass_paths() -> set[str]:
    """The pages about the parts of the Mass: four files, then one for each use, each shelf of books and each theme."""
    held = tomllib.loads((ROOT / "src/sources/inventories/mass-parts-v1.toml").read_text(encoding="utf-8"))
    return {f"mass-{name}.json.gz" for name in ("parts", "churches", "texts", "links")} | {
        f"mass-parts/{row['id']}.json.gz" for row in held["uses"]} | {
        f"mass-texts/{row['id']}.json.gz" for row in held["shelves"]} | {
        f"mass-themes/{row['id']}.json.gz" for row in held.get("themes", [])}


def native_text_paths() -> set[str]:
    dossiers = ROOT / "src/sources/inventories/eucharistic-stages"
    return {"native-texts/" + binding.removeprefix("native-book:") + ".json.gz"
            for path in dossiers.glob("*.json") for stage in json.loads(path.read_text())["stages"]
            for binding in stage.get("text_bindings", [stage["text_binding"]] if stage.get("text_binding") else [])}


def load_tool(*, captured_projection=True):
    loader = importlib.machinery.SourceFileLoader(
        "test_act_history_structure_tool", str(ROOT / "tools" / "act-history")
    )
    spec = importlib.util.spec_from_loader(loader.name, loader)
    if spec is None:
        raise RuntimeError("could not load tools/act-history")
    module = importlib.util.module_from_spec(spec)
    path = ROOT / "tools/act-history"
    exec(compile(path.read_bytes(), str(path), "exec"), module.__dict__)
    # All adversarial cases exercise the real reader/writer boundary against
    # the same complete prepared source-derived family. Repeating the full
    # semantic corpus replay for every inode race would test the generator
    # dozens of times. The complete real replay remains an integration test
    # below; production code does not use this test-only captured builder.
    if captured_projection:
        _, summary, contents = projection_fixture()
        def captured(sources, out):
            return {**summary, "root": out / FAMILY, "contents": dict(contents)}
        module.build_structure_projection = captured
    module.tempfile = SimpleNamespace(TemporaryDirectory=temporary_directory)
    return module


def run(*arguments: str) -> subprocess.CompletedProcess[str]:
    SCRATCH.mkdir(parents=True, exist_ok=True)
    return subprocess.run(
        [str(TPT), "act-history", *arguments],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
             "PYTHONPYCACHEPREFIX": str(SCRATCH / "cli-bytecode"), "TMPDIR": str(SCRATCH)},
    )


def files(root: pathlib.Path) -> dict[str, bytes]:
    if not root.is_dir():
        return {}
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


@lru_cache(maxsize=2)
def _capture_projection(root: pathlib.Path):
    payloads = files(root)
    if len(payloads) != expected_file_count():
        raise RuntimeError("prepared act-history fixture is incomplete; run make browser-data-act-history")
    index = json.loads(payloads["index.json"])
    summary = {"files": len(payloads), "slices": sorted(row["id"] for row in index["slices"]),
               "stations": sum(row["stations"] for row in index["slices"]),
               "lines": sum(row["lines"] for row in index["slices"]), "default": index["default"]}
    return root, summary, {name: ("file", body) for name, body in payloads.items()}


def projection_fixture():
    # The shared helper only locates committed products or an explicitly
    # selected regression fixture. Missing data fails with preparation steps;
    # discovery never generates a corpus or silently skips these checks.
    return _capture_projection(browser_data_root(ROOT) / FAMILY)


class ActHistoryStructureTests(unittest.TestCase):
    @property
    def projection_root(self):
        return projection_fixture()[0]

    def temporary_projection(self) -> tuple[tempfile.TemporaryDirectory, pathlib.Path]:
        # Adversarial cases receive private copies of authenticated/prepared
        # data. Neither the sealed cache nor another case can be changed.
        held = temporary_directory()
        out = pathlib.Path(held.name)
        shutil.copytree(self.projection_root, out / FAMILY)
        return held, out

    def test_prepared_projection_is_a_fresh_complete_derivation(self) -> None:
        checked = run("structure", "--check", "--out", str(browser_data_root(ROOT)))
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
        self.assertIn(f"current: {expected_file_count()} files for 4 slices", checked.stdout)
        projected = self.projection_root
        manifest = json.loads((projected / "index.json").read_text())
        self.assertEqual(manifest.get("catalogue_path"), "catalogue.json.gz")
        self.assertEqual(manifest.get("stage_history_path"), "stage-history.json.gz")
        self.assertEqual({f"mass_{name}_path": f"mass-{name}.json.gz" for name in ("parts", "churches", "texts", "links")},
                         {key: value for key, value in manifest.items() if key.startswith("mass_")})
        self.assertEqual(mass_paths(), {path.relative_to(projected).as_posix() for path in projected.rglob("mass-*/*")}
                         | {path.name for path in projected.glob("mass-*.json.gz")})
        self.assertTrue((projected / "catalogue.json.gz").is_file())
        self.assertTrue((projected / "stage-history.json.gz").is_file())
        self.assertTrue(is_gzip((projected / "catalogue.json.gz").read_bytes()))
        self.assertTrue(is_gzip((projected / "stage-history.json.gz").read_bytes()))
        stage_history = read_json_or_gz(projected / "stage-history.json.gz")
        self.assertEqual(stage_history["schema"], "triptych-eucharistic-stage-history/v1")
        self.assertIn("tradition_taxonomy", stage_history)
        self.assertIn("by_stage_id", stage_history.get("cross_references", {}))
        self.assertTrue((projected / "edition-cross-references.json").is_file())
        self.assertFalse(is_gzip((projected / "edition-cross-references.json").read_bytes()))
        edition_xrefs = json.loads((projected / "edition-cross-references.json").read_text())
        self.assertEqual(edition_xrefs["schema"], "triptych-eucharistic-edition-cross-references/v1")
        self.assertEqual(edition_xrefs["count"], len(edition_xrefs["editions"]))
        self.assertGreater(edition_xrefs["count"], 0)
        catalogue = read_json_or_gz(projected / "catalogue.json.gz")
        self.assertNotIn("stage_history", catalogue)
        self.assertEqual(comparison_paths(), {path.relative_to(projected).as_posix()
                                             for path in (projected / "comparisons").rglob("*") if path.is_file()})
        self.assertEqual(comparison_paths(), {row["projection_path"] for row in catalogue["comparisons"]})
        self.assertEqual(native_text_paths(), {row["projection_path"] for row in catalogue["native_texts"]})
        self.assertEqual(native_text_paths(), {path.relative_to(projected).as_posix()
                                              for path in (projected / "native-texts").rglob("*.json.gz")})
        for stage in stage_history["stage_history"]["stages"]:
            for binding in stage.get("text_projections", [stage] if stage.get("text_binding") else []):
                native = read_json_or_gz(projected / binding["text_projection_path"])
                self.assertEqual(binding["text_binding"], native["adapter_id"])
                self.assertEqual(binding["text_binding_sha256"], native["binding_sha256"])
                self.assertIn(stage["id"], native["stage_ids"])
                self.assertTrue(native["units"])
        shared = read_json_or_gz(projected / "comparison-inputs.json.gz")
        stamped = [row["path"] for row in shared["files"]]
        self.assertEqual(stamped, sorted(set(stamped)))
        for declaration in catalogue["comparisons"]:
            comparison = read_json_or_gz(projected / declaration["projection_path"])
            place = comparison["input_set"]
            self.assertEqual(place["path"], "comparison-inputs.json.gz")
            self.assertGreater(place["count"], 0)
            self.assertEqual(place["count"], sum(end - first for first, end in shared["sets"][place["set"]]))
            self.assertEqual(comparison["id"], declaration["id"])
            self.assertFalse(comparison["historical_ancestry_claimed"])
            self.assertTrue(comparison["left"]["members"])
            self.assertTrue(comparison["right"]["members"])
        for slice_row in manifest["slices"]:
            slice_id = slice_row["id"]
            spine_path = projected / f"{slice_id}.json"
            self.assertFalse(is_gzip(spine_path.read_bytes()))
            spine = json.loads(spine_path.read_text())
            self.assertEqual(spine["units_path"], f"{slice_id}/units.json.gz")
            self.assertFalse((projected / slice_id / "unit").exists())
            units_doc = read_json_or_gz(projected / spine["units_path"])
            packs = units_doc["unit_packs"]
            self.assertEqual(packs["schema"], "triptych-hash-packs/v1")
            expected_buckets = 64 if slice_id == "code-of-canon-law" else 1
            self.assertEqual(packs["buckets"], expected_buckets)
            pack_files = sorted((projected / slice_id / "unit-packs").glob("*.json.gz"))
            self.assertEqual(len(pack_files), expected_buckets)
            if units_doc["units"]:
                sample = units_doc["units"][0]
                self.assertNotIn("path", sample)
                bucket_file = projected / (packs["prefix"] + bucket_name(sample["unit"], packs["buckets"]) + packs["suffix"])
                self.assertIn(sample["unit"], read_json_or_gz(bucket_file))
            for st in spine["stations"]:
                self.assertTrue(st["station_path"].endswith(".json.gz"))
                self.assertTrue(st["state_path"].endswith(".json.gz"))
        search_manifest = projected / "code-of-canon-law/search.json"
        self.assertFalse(is_gzip(search_manifest.read_bytes()))
        for shard in json.loads(search_manifest.read_text())["shards"]:
            self.assertTrue(shard["path"].endswith(".json.gz"))
            self.assertTrue(is_gzip((projected / shard["path"]).read_bytes()))
        for path in projected.rglob("*.json.gz"):
            raw = path.read_bytes()
            self.assertTrue(is_gzip(raw), path)
            self.assertEqual(raw[4:8], b"\x00\x00\x00\x00", path)
            self.assertEqual(raw[9], 255, path)

    def test_check_refuses_changed_missing_and_orphaned_files_without_writing(self) -> None:
        cases = (
            "changed",
            "missing",
            "changed-comparison",
            "missing-comparison",
            "changed-native-text",
            "missing-native-text",
            "orphan-native-text",
            "orphan",
            "symlink",
            "directory-symlink",
            "special",
        )
        for kind in cases:
            with self.subTest(kind=kind):
                held, out = self.temporary_projection()
                self.addCleanup(held.cleanup)
                projection = out / "structure" / "act-history"
                if kind == "changed":
                    name = "index.json"
                    (projection / name).write_text('{"stale":true}\n', encoding="utf-8")
                elif kind == "missing":
                    name = "roman-holy-week/units.json.gz"
                    (projection / name).unlink()
                elif kind in ("changed-comparison", "missing-comparison"):
                    catalogue = read_json_or_gz(projection / "catalogue.json.gz")
                    name = catalogue["comparisons"][0]["projection_path"]
                    if kind == "missing-comparison":
                        (projection / name).unlink()
                    else:
                        (projection / name).write_text('{"stale":true}\n', encoding="utf-8")
                elif kind == "orphan":
                    name = "latin-missal/unit/retired-prayer.json"
                    orphan = projection / name
                    orphan.parent.mkdir(parents=True, exist_ok=True)
                    orphan.write_text("{}\n", encoding="utf-8")
                elif kind in ("changed-native-text", "missing-native-text", "orphan-native-text"):
                    name = sorted(native_text_paths())[0] if kind != "orphan-native-text" else "native-texts/retired-binding.json.gz"
                    if kind == "missing-native-text":
                        (projection / name).unlink()
                    else:
                        (projection / name).write_text('{"stale":true}\n', encoding="utf-8")
                elif kind == "symlink":
                    name = "linked-projection.json"
                    (projection / name).symlink_to(projection / "index.json")
                elif kind == "directory-symlink":
                    name = "latin-missal/linked-directory"
                    (projection / name).symlink_to(
                        projection / "roman-holy-week", target_is_directory=True
                    )
                else:
                    name = "latin-missal/unexpected-pipe"
                    os.mkfifo(projection / name)

                before = files(projection)
                tool = load_tool()
                with self.assertRaises(tool.Problem) as failure:
                    tool.structure_all(out, check_only=True)
                self.assertIn("has drifted", str(failure.exception))
                self.assertIn(name, str(failure.exception))
                self.assertEqual(before, files(projection), "read-only check changed output")

    def test_descendant_swap_never_opens_or_reads_external_file(self) -> None:
        tool = load_tool()
        held, out = self.temporary_projection()
        self.addCleanup(held.cleanup)
        projection = out / "structure" / "act-history"
        before = files(projection)

        with temporary_directory() as external:
            sentinel = pathlib.Path(external) / "must-not-open.txt"
            sentinel.write_bytes(b"outside sentinel\n")
            sentinel_stat = sentinel.stat()
            original_reader = tool._read_structure_file
            original_open = tool.os.open
            original_read = tool.os.read
            accesses: list[str] = []
            swapped = False

            def is_sentinel(descriptor: int) -> bool:
                found = os.fstat(descriptor)
                return (found.st_dev, found.st_ino) == (
                    sentinel_stat.st_dev,
                    sentinel_stat.st_ino,
                )

            def guarded_open(path, flags, mode=0o777, *, dir_fd=None):
                descriptor = original_open(path, flags, mode, dir_fd=dir_fd)
                if is_sentinel(descriptor):
                    accesses.append("open")
                    os.close(descriptor)
                    raise AssertionError("external sentinel was opened")
                return descriptor

            def guarded_read(descriptor, amount):
                if is_sentinel(descriptor):
                    accesses.append("read")
                    raise AssertionError("external sentinel was read")
                return original_read(descriptor, amount)

            def swap_at_classification(parent_fd, name, expected, label):
                nonlocal swapped
                if not swapped and label == projection / "index.json":
                    swapped = True
                    retained = ".index.json-before-swap"
                    os.rename(
                        name,
                        retained,
                        src_dir_fd=parent_fd,
                        dst_dir_fd=parent_fd,
                    )
                    os.symlink(sentinel, name, dir_fd=parent_fd)
                    try:
                        return original_reader(parent_fd, name, expected, label)
                    finally:
                        os.unlink(name, dir_fd=parent_fd)
                        os.rename(
                            retained,
                            name,
                            src_dir_fd=parent_fd,
                            dst_dir_fd=parent_fd,
                        )
                return original_reader(parent_fd, name, expected, label)

            with mock.patch.object(
                tool, "_read_structure_file", side_effect=swap_at_classification
            ), mock.patch.object(tool.os, "open", side_effect=guarded_open), mock.patch.object(
                tool.os, "read", side_effect=guarded_read
            ):
                with self.assertRaises(tool.Problem) as failure:
                    tool.structure_all(out, check_only=True)

            self.assertTrue(swapped, "the classification/open boundary was not exercised")
            self.assertEqual([], accesses)
            self.assertIn("changed while opening file", str(failure.exception))
            self.assertEqual(b"outside sentinel\n", sentinel.read_bytes())

        self.assertEqual(before, files(projection))
        checked = tool.structure_all(out, check_only=True)
        self.assertEqual(expected_file_count(), checked["files"])

        (projection / "index.json").write_text('{"stale":true}\n', encoding="utf-8")
        refreshed = tool.structure_all(out, check_only=False)
        self.assertIn("index.json", refreshed["updated"])
        self.assertEqual(files(self.projection_root), files(projection))

    def test_descendant_directory_exchange_is_rejected_before_traversal(self) -> None:
        tool = load_tool()
        held, out = self.temporary_projection()
        self.addCleanup(held.cleanup)
        projection = out / "structure" / "act-history"
        original_open_child = tool._open_child_directory
        swapped = False
        retained = projection / ".latin-missal-before-swap"

        def swap_after_classification(parent_fd, parent, name, *, create):
            nonlocal swapped
            if not swapped and parent == projection and name == "latin-missal":
                swapped = True
                os.rename(
                    name,
                    retained.name,
                    src_dir_fd=parent_fd,
                    dst_dir_fd=parent_fd,
                )
                os.mkdir(name, dir_fd=parent_fd)
            return original_open_child(parent_fd, parent, name, create=create)

        try:
            with mock.patch.object(
                tool, "_open_child_directory", side_effect=swap_after_classification
            ):
                with self.assertRaises(tool.Problem) as failure:
                    tool.structure_all(out, check_only=True)
            self.assertTrue(swapped, "the directory classification/open boundary was not exercised")
            self.assertIn("changed while opening directory", str(failure.exception))
        finally:
            replacement = projection / "latin-missal"
            if replacement.is_dir():
                replacement.rmdir()
            if retained.is_dir():
                retained.rename(replacement)

        checked = tool.structure_all(out, check_only=True)
        self.assertEqual(expected_file_count(), checked["files"])

    def test_projection_root_exchange_is_rejected_before_traversal(self) -> None:
        tool = load_tool()
        held, out = self.temporary_projection()
        self.addCleanup(held.cleanup)
        structure = out / "structure"
        projection = structure / "act-history"
        original_open_child = tool._open_child_directory
        swapped = False
        retained = structure / ".act-history-before-swap"

        def swap_after_classification(parent_fd, parent, name, *, create):
            nonlocal swapped
            if not swapped and parent == structure and name == "act-history":
                swapped = True
                os.rename(
                    name,
                    retained.name,
                    src_dir_fd=parent_fd,
                    dst_dir_fd=parent_fd,
                )
                os.mkdir(name, dir_fd=parent_fd)
            return original_open_child(parent_fd, parent, name, create=create)

        try:
            with mock.patch.object(
                tool, "_open_child_directory", side_effect=swap_after_classification
            ):
                with self.assertRaises(tool.Problem) as failure:
                    tool.structure_all(out, check_only=True)
            self.assertTrue(swapped, "the projection-root open boundary was not exercised")
            self.assertIn("changed while opening directory", str(failure.exception))
        finally:
            if projection.is_dir():
                projection.rmdir()
            if retained.is_dir():
                retained.rename(projection)

        checked = tool.structure_all(out, check_only=True)
        self.assertEqual(expected_file_count(), checked["files"])

    def test_scoped_manifest_discovery_refuses_a_symlinked_map(self) -> None:
        tool = load_tool(captured_projection=False)
        with temporary_directory() as held, temporary_directory() as external:
            root = pathlib.Path(held)
            sentinel = pathlib.Path(external) / "outside.json"
            sentinel.write_text(
                '{"schema":"triptych-act-map/v1","slice":"outside"}\n',
                encoding="utf-8",
            )
            linked = root / "outside.json"
            linked.symlink_to(sentinel)
            with mock.patch.object(
                tool,
                "_read_structure_file",
                side_effect=AssertionError("symlink target reader was reached"),
            ):
                with self.assertRaises(tool.Problem) as failure:
                    tool.held(root)

            self.assertIn("non-regular act-history map", str(failure.exception))
            self.assertEqual(
                '{"schema":"triptych-act-map/v1","slice":"outside"}\n',
                sentinel.read_text(encoding="utf-8"),
            )

    def test_full_writer_repairs_drift_and_prunes_only_its_owned_directory(self) -> None:
        held, out = self.temporary_projection()
        self.addCleanup(held.cleanup)
        projection = out / "structure" / "act-history"
        (projection / "index.json").write_text('{"stale":true}\n', encoding="utf-8")
        (projection / "roman-holy-week/units.json.gz").unlink()
        orphan = projection / "latin-missal/unit/retired-prayer.json"
        orphan.parent.mkdir(parents=True, exist_ok=True)
        orphan.write_text("{}\n", encoding="utf-8")
        sibling = out / "structure" / "not-owned-by-act-history.txt"
        sibling.write_text("keep\n", encoding="utf-8")

        tool = load_tool()
        payload = tool.structure_all(out, check_only=False)
        self.assertIn("latin-missal/unit/retired-prayer.json", payload["removed"])
        self.assertIn("index.json", payload["updated"])
        self.assertIn("roman-holy-week/units.json.gz", payload["updated"])
        self.assertEqual(files(self.projection_root), files(projection))
        self.assertEqual("keep\n", sibling.read_text(encoding="utf-8"))

    def test_scoped_check_is_refused_instead_of_masquerading_as_complete(self) -> None:
        checked = run(
            "structure",
            "--check",
            "--source",
            "src/sources/inventories/roman-holy-week-acts-v1.toml",
        )
        self.assertEqual(checked.returncode, 1, checked.stdout + checked.stderr)
        self.assertIn("complete tracked projection", checked.stderr)

    def test_check_does_not_create_repository_build_or_a_missing_output(self) -> None:
        tool = load_tool()
        with temporary_directory() as held:
            sandbox = pathlib.Path(held) / "repository"
            sandbox.mkdir()
            output = sandbox / "data"
            tool.ROOT = sandbox

            with self.assertRaises(tool.Problem):
                tool.structure_all(output, check_only=True)

            self.assertFalse((sandbox / "build").exists())
            self.assertFalse(output.exists())

    def test_writer_and_check_reject_symlinked_and_non_directory_parents(self) -> None:
        tool = load_tool()
        with temporary_directory() as held, temporary_directory() as external:
            root = pathlib.Path(held)
            external_root = pathlib.Path(external)
            sentinel = external_root / "must-survive.txt"
            sentinel.write_text("external\n", encoding="utf-8")
            linked = root / "linked"
            linked.symlink_to(external_root, target_is_directory=True)

            for check_only in (False, True):
                with self.subTest(check_only=check_only):
                    with self.assertRaises(tool.Problem) as failure:
                        tool.structure_all(linked, check_only=check_only)
                    self.assertIn("symlinked structure output component", str(failure.exception))
                    self.assertEqual("external\n", sentinel.read_text(encoding="utf-8"))

            regular = root / "regular-file"
            regular.write_text("not a directory\n", encoding="utf-8")
            with self.assertRaises(tool.Problem) as failure:
                tool.structure_all(regular, check_only=False)
            self.assertIn("not a directory", str(failure.exception))

    def test_cleanup_swap_cannot_redirect_writer_deletion(self) -> None:
        tool = load_tool()
        held, out = self.temporary_projection()
        self.addCleanup(held.cleanup)
        with temporary_directory() as external:
            external_root = pathlib.Path(external)
            sentinel = external_root / "must-survive.txt"
            sentinel.write_text("outside\n", encoding="utf-8")
            original_remove = tool._remove_directory_entry

            def swap_before_cleanup(parent_fd: int, name: str) -> None:
                if "-retired-" not in name:
                    original_remove(parent_fd, name)
                    return
                saved = f"{name}.held"
                os.rename(name, saved, src_dir_fd=parent_fd, dst_dir_fd=parent_fd)
                os.symlink(
                    external_root,
                    name,
                    target_is_directory=True,
                    dir_fd=parent_fd,
                )
                try:
                    original_remove(parent_fd, name)
                finally:
                    try:
                        os.unlink(name, dir_fd=parent_fd)
                    except FileNotFoundError:
                        pass
                    original_remove(parent_fd, saved)

            with mock.patch.object(
                tool,
                "_remove_directory_entry",
                side_effect=swap_before_cleanup,
            ):
                result = tool.structure_all(out, check_only=False)

            self.assertEqual(expected_file_count(), result["files"])
            self.assertEqual("outside\n", sentinel.read_text(encoding="utf-8"))

    def test_staging_swap_cannot_redirect_writer_writes_or_install_symlink(self) -> None:
        tool = load_tool()
        held, out = self.temporary_projection()
        self.addCleanup(held.cleanup)
        projection = out / "structure" / "act-history"
        with temporary_directory() as external:
            external_root = pathlib.Path(external)
            sentinel = external_root / "must-survive.txt"
            sentinel.write_text("outside\n", encoding="utf-8")
            original_copytree = tool._copy_structure_tree
            saved: list[pathlib.Path] = []

            def swap_at_write_boundary(source, staged_fd):
                lexical = tool._descriptor_path(staged_fd).resolve()
                retained = lexical.with_name(lexical.name + ".held")
                lexical.rename(retained)
                lexical.symlink_to(external_root, target_is_directory=True)
                saved.append(retained)
                return original_copytree(source, staged_fd)

            with mock.patch.object(
                tool,
                "_copy_structure_tree",
                side_effect=swap_at_write_boundary,
            ):
                with self.assertRaises(tool.Problem) as failure:
                    tool.structure_all(out, check_only=False)

            self.assertIn("changed during operation", str(failure.exception))
            self.assertEqual(
                ["must-survive.txt"],
                sorted(path.name for path in external_root.iterdir()),
            )
            self.assertEqual("outside\n", sentinel.read_text(encoding="utf-8"))
            self.assertTrue(projection.is_dir())
            self.assertFalse(projection.is_symlink())
            self.assertTrue(saved and saved[0].is_dir())

    def test_writer_rejects_success_if_held_structure_parent_was_detached(self) -> None:
        tool = load_tool()
        held, out = self.temporary_projection()
        self.addCleanup(held.cleanup)
        original_copy = tool._copy_structure_tree
        moved: list[tuple[pathlib.Path, pathlib.Path]] = []

        def detach_structure_parent(source, staged_fd):
            staged = tool._descriptor_path(staged_fd).resolve()
            parent = staged.parent
            retained = parent.with_name(parent.name + ".held")
            parent.rename(retained)
            parent.mkdir()
            moved.append((parent, retained))
            return original_copy(source, staged_fd)

        try:
            with mock.patch.object(
                tool,
                "_copy_structure_tree",
                side_effect=detach_structure_parent,
            ):
                with self.assertRaises(tool.Problem) as failure:
                    tool.structure_all(out, check_only=False)
            self.assertIn("changed during operation", str(failure.exception))
        finally:
            for parent, retained in moved:
                if parent.is_dir():
                    parent.rmdir()
                if retained.exists():
                    retained.rename(parent)


class CatalogueDeduplicationProjectionTests(unittest.TestCase):
    def test_build_structure_projection_omits_stage_history_from_catalogue_and_preserves_enrichment(self) -> None:
        from contextlib import nullcontext
        from _gzip_packs import gzip_bytes
        import _eucharistic_texts as eucharistic_texts

        tool = load_tool(captured_projection=False)
        with temporary_directory() as held:
            tmp = pathlib.Path(held)
            fake_root = tmp / "repo"
            out = tmp / "out"
            routing = fake_root / tool.eucharistic_history.DEFAULT_SOURCE
            routing.parent.mkdir(parents=True, exist_ok=True)
            routing.write_text("# fixture\n", encoding="utf-8")
            mass_inv = fake_root / tool.mass_parts.INVENTORY
            mass_inv.parent.mkdir(parents=True, exist_ok=True)
            mass_inv.write_text("# fixture\n", encoding="utf-8")

            sample_catalogue = {
                "schema": tool.eucharistic_history.SCHEMA,
                "scope_ref": "fixture-scope",
                "counts": {"entries": 1},
                "entries": [{
                    "id": "rec-1",
                    "family": "roman",
                    "title": "Missale 1570",
                    "date_label": "1570",
                    "act_ref": None,
                    "presentation_group": {"id": "roman", "label": "Roman"},
                    "source_record": {"source_library_edition_id": "edition.fixture.1570"},
                }],
                "native_texts": [],
                "comparisons": [{
                    "id": "pair-1",
                    "label": "pair-1",
                    "projection_path": "comparisons/pair-1.json.gz",
                    "left": {"record_id": "rec-1"},
                    "right": {"record_id": "rec-2"},
                }],
                "cross_references": {"by_record_id": {}, "by_stage_id": {}},
                "stage_history": {
                    "schema": "triptych-eucharistic-stages/v1",
                    "traditions": [{"id": "roman", "label": "Roman", "scope": "Scope."}],
                    "sources": [],
                    "stages": [{
                        "id": "st-1",
                        "tradition_id": "roman",
                        "label": "Stage 1570",
                        "date_label": "1570",
                        "text_coverage": "not-transcribed",
                        "witness_ids": ["rec-1"],
                    }],
                    "transitions": [],
                    "gaps": [],
                    "inputs": [{"path": "fixture.json", "sha256": "0" * 64, "byte_size": 2}],
                },
            }

            def fake_structure(_data, target_out):
                (target_out / FAMILY).mkdir(parents=True, exist_ok=True)
                return {"stations": 0, "lines": 0, "default": "latin-missal"}

            def fake_mass_parts_write(built_root, _repo_root):
                on_disk = read_json_or_gz(built_root / "catalogue.json.gz")
                self.assertNotIn("stage_history", on_disk)
                on_disk["comparisons"][0]["title"] = "Enriched Reader Comparison Title"
                (built_root / "catalogue.json.gz").write_bytes(
                    gzip_bytes(tool.eucharistic_history.json_bytes(on_disk))
                )

            with (
                mock.patch.object(tool, "ROOT", fake_root),
                mock.patch.object(tool, "load", return_value={"slice": "latin-missal"}),
                mock.patch.object(tool, "check"),
                mock.patch.object(tool, "structure", side_effect=fake_structure),
                mock.patch.object(eucharistic_texts, "replay_library", lambda _root: nullcontext()),
                mock.patch.object(tool.eucharistic_history, "catalogue", return_value=sample_catalogue),
                mock.patch.object(tool.eucharistic_history, "compare", return_value={"id": "pair-1"}),
                mock.patch.object(tool.eucharistic_history, "write_comparison"),
                mock.patch.object(tool.eucharistic_history, "verify_comparison_batch"),
                mock.patch.object(tool.mass_parts, "write_products", side_effect=fake_mass_parts_write),
                mock.patch.object(tool, "write_manifest"),
            ):
                result = tool.build_structure_projection((fake_root / "dummy.toml",), out)

            built = result["root"]
            disk_cat = read_json_or_gz(built / "catalogue.json.gz")
            self.assertNotIn("stage_history", disk_cat)
            self.assertEqual(disk_cat["comparisons"][0]["title"], "Enriched Reader Comparison Title")

            disk_stage = read_json_or_gz(built / "stage-history.json.gz")
            self.assertEqual(disk_stage["schema"], "triptych-eucharistic-stage-history/v1")
            self.assertEqual(disk_stage["stage_history"]["stages"][0]["id"], "st-1")
            self.assertNotIn("inputs", disk_stage["stage_history"])
            self.assertEqual(disk_stage["comparisons"][0]["title"], "Enriched Reader Comparison Title")

            xrefs = json.loads((built / "edition-cross-references.json").read_text(encoding="utf-8"))
            ed = xrefs["editions"]["edition.fixture.1570"]
            self.assertEqual([s["id"] for s in ed["stages"]], ["st-1"])
            self.assertEqual([c["title"] for c in ed["comparisons"]], ["Enriched Reader Comparison Title"])


if __name__ == "__main__":
    unittest.main()
