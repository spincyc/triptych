"""Cold regeneration, content identity, and hostile cache filesystem contracts."""
from contextlib import ExitStack
import copy
from collections import Counter
import gzip
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import threading
import subprocess
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import _browser_products as products


class BrowserProductsTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[2] / ".scratch")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.cache = self.root / ".scratch/cache"
        for name in ("src/a/input.txt", "src/b/input.txt", "scripts/generator.py", "requirements-tools.txt"):
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("one\n")
        (self.root / "release").mkdir()
        # Both producers import one shared generator; only `a` imports a helper.
        (self.root / "scripts/produce_a.py").write_text("import generator\nimport _helper\n")
        (self.root / "scripts/produce_b.py").write_text("import generator\n")
        (self.root / "scripts/_helper.py").write_text("VALUE = 1\n")
        self.recipes = [{"id": name, "version": 1, "output_prefixes": ["structure/" + name], "argv": [f"scripts/produce_{name}.py"],
                         "input_trees": ["src/" + name], "input_files": [], "exclude_paths": [],
                         "delivery": "browser-data"} for name in ("a", "b")]
        self.generated = []
        stack = self.enterContext(ExitStack())
        stack.enter_context(patch.object(products, "_recipes", side_effect=lambda: copy.deepcopy(self.recipes)))
        stack.enter_context(patch.object(products, "_generate", side_effect=self.generate))
        self.manifest = products.record(self.root, cache_root=self.cache)
        self.generated.clear()

    def generate(self, root, out, product_ids=None, *, record_jobs=None):
        self.generated.append(tuple(product_ids or ("a", "b")))
        self.assertFalse((root / "src/web/data").exists())
        for family in product_ids or ("a", "b"):
            path = out / "structure" / family / "index.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"value": (root / "src" / family / "input.txt").read_text()}, sort_keys=True))

    def family(self, name="a"):
        return next(item for item in self.manifest["products"] if item["id"] == name)

    def payload(self, name="a"):
        return self.cache / self.family(name)["key"] / "data/structure" / name / "index.json"

    def write_manifest(self, value):
        (self.root / products.MANIFEST_RELATIVE).write_text(json.dumps(value))

    def test_record_is_two_independent_cold_builds(self):
        shutil.rmtree(self.cache)
        products.record(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [("a", "b"), ("a", "b")])
        self.assertIs(self.manifest["editorial_approval"], False)

    def test_record_splits_one_cpu_budget_between_independent_passes(self):
        both = threading.Barrier(2, timeout=5)
        calls = {}
        def generate(root, out, ids, *, record_jobs):
            calls[out.name] = (out, record_jobs)
            both.wait()
            self.generate(root, out, ids)

        with patch.object(products.os, "process_cpu_count", create=True, return_value=8), \
             patch.object(products.os, "sched_getaffinity", create=True, return_value=set(range(5))), \
             patch.object(products, "_generate", side_effect=generate):
            shutil.rmtree(self.cache)
            result = products.record(self.root, cache_root=self.cache)
        self.assertEqual(result, self.manifest)
        self.assertEqual(calls["first"][1], 3)
        self.assertEqual(calls["second"][1], 2)
        self.assertNotEqual(calls["first"][0], calls["second"][0])
        self.assertEqual(self.generated, [("a", "b"), ("a", "b")])

    def test_limited_record_runs_passes_in_order_and_preserves_descriptor_on_failure(self):
        descriptor = (self.root / products.MANIFEST_RELATIVE).read_bytes()
        calls = []
        def generate(root, out, ids, *, record_jobs):
            calls.append((out.name, record_jobs, threading.get_ident()))
            if out.name == "second":
                raise products.ProductError("second pass refused")
            self.generate(root, out, ids)

        with patch.object(products.os, "process_cpu_count", create=True, return_value=2), \
             patch.object(products.os, "sched_getaffinity", create=True, return_value=set(range(8))), \
             patch.object(products, "_generate", side_effect=generate), patch.object(products, "_install") as install:
            shutil.rmtree(self.cache)
            with self.assertRaisesRegex(products.ProductError, "second pass refused"):
                products.record(self.root, cache_root=self.cache)
        self.assertEqual(calls, [(name, 2, threading.get_ident()) for name in ("first", "second")])
        self.assertEqual(descriptor, (self.root / products.MANIFEST_RELATIVE).read_bytes())
        install.assert_not_called()

    def test_older_interpreter_preserves_the_original_serial_recipe_schedule(self):
        calls = []
        def generate(root, out, ids, *, record_jobs):
            calls.append((out.name, record_jobs, threading.get_ident()))
            self.generate(root, out, ids)

        with patch.object(products.os, "process_cpu_count", create=True, new=None), \
             patch.object(products, "_generate", side_effect=generate):
            shutil.rmtree(self.cache)
            self.assertEqual(products.record(self.root, cache_root=self.cache), self.manifest)
        self.assertEqual(calls, [(name, None, threading.get_ident()) for name in ("first", "second")])

    def test_concurrent_record_reports_the_first_pass_failure_and_joins_both(self):
        second_failed = threading.Event()
        def fail(root, out, ids, *, record_jobs):
            if out.name == "second":
                second_failed.set()
            else:
                self.assertTrue(second_failed.wait(timeout=5))
            raise products.ProductError(out.name + " failed")

        with patch.object(products.os, "process_cpu_count", create=True, return_value=4), \
             patch.object(products.os, "sched_getaffinity", create=True, return_value=set(range(4))), \
             patch.object(products, "_generate", side_effect=fail), patch.object(products, "_install") as install:
            shutil.rmtree(self.cache)
            with self.assertRaisesRegex(products.ProductError, "first failed"):
                products.record(self.root, cache_root=self.cache)
        install.assert_not_called()

    def test_check_hit_never_generates(self):
        products.check(self.root, cache_root=self.cache)
        products.build(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [])

    def test_selected_build_runs_in_a_temporary_snapshot_and_never_seals_a_partial_aggregate(self):
        shutil.rmtree(self.cache)
        command = [
            sys.executable, "-B", "-c",
            "import os, pathlib, sys\n"
            "data = pathlib.Path(os.environ['TRIPTYCH_SELECTED_BROWSER_OUTPUT'])\n"
            "assert [p.relative_to(data).as_posix() for p in data.rglob('*.json')] == ['structure/a/index.json']\n"
            "pathlib.Path(sys.argv[1]).write_text(str(data))\n"
            "sys.exit(7)",
            str(self.root / "location"),
        ]
        arguments = ["build", "--root", str(self.root), "--cache-root", str(self.cache), "--family", "a", "--run"]
        for _ in range(2):
            self.assertEqual(products.main([*arguments, *command]), 7)
            self.assertFalse(Path((self.root / "location").read_text()).exists())
            self.assertEqual(products._cache_keys(self.cache), {self.family("a")["key"]})
        self.assertEqual(self.generated, [("a",)])

    def test_selected_child_cannot_wait_on_parent_cache_for_a_nested_build(self):
        child = """
import signal, sys
from pathlib import Path
signal.alarm(10)
sys.path.insert(0, sys.argv[1])
import _browser_products as p
root = Path(sys.argv[2])
with p._cache_lock(root):
    pass
try:
    p.build(root)
except p.ProductError as exc:
    assert "cannot write a locked browser cache" in str(exc), str(exc)
else:
    raise AssertionError("parent lock was lost")
"""
        command = [sys.executable, "-B", "-c", child, str(Path(products.__file__).parent), str(self.root)]
        self.assertEqual(products._run_selected(self.root, self.cache, ["a"], command), 0)

    def test_selected_build_checks_inputs_snapshot_and_descriptor_after_command(self):
        for mutation in ("source", "snapshot", "descriptor"):
            with self.subTest(mutation=mutation):
                before = (self.root / products.MANIFEST_RELATIVE).read_bytes()
                def mutate(*args, env, **kwargs):
                    path = {"source": self.root / "src/a/input.txt",
                            "snapshot": Path(env["TRIPTYCH_SELECTED_BROWSER_OUTPUT"]) / "structure/a/index.json",
                            "descriptor": self.root / products.MANIFEST_RELATIVE}[mutation]
                    path.write_bytes(path.read_bytes() + b" ")
                    return subprocess.CompletedProcess(args, 0)
                with patch.object(products.subprocess, "run", side_effect=mutate), self.assertRaises(products.ProductError):
                    products._run_selected(self.root, self.cache, ["a"], ["check"])
                (self.root / "src/a/input.txt").write_text("one\n")
                (self.root / products.MANIFEST_RELATIVE).write_bytes(before)

    def test_selected_check_and_context_only_hash_selected_family_inputs(self):
        real = products.safe_files._file_hash_at
        hashed = []
        def observe(directory, leaf, name):
            hashed.append(name)
            return real(directory, leaf, name)
        with patch.object(products.safe_files, "_file_hash_at", side_effect=observe):
            products.check(self.root, cache_root=self.cache, product_ids=["a"])
            with products.verified_products(self.root, cache_root=self.cache, product_ids=["a"]) as held:
                self.assertEqual(set(held.files), {"structure/a/index.json"})
        self.assertIn("src/a/input.txt", hashed)
        self.assertNotIn("src/b/input.txt", hashed)
        # An edit to an unrelated family does not block a narrow consumer of `a`,
        # while a full check or consumer still rejects it.
        (self.root / "src/b/input.txt").write_text("changed b\n")
        with products.verified_products(self.root, cache_root=self.cache, product_ids=["a"]) as held:
            self.assertEqual(set(held.files), {"structure/a/index.json"})
        with self.assertRaisesRegex(products.ProductError, r"inputs changed \(b\)"):
            products.check(self.root, cache_root=self.cache)

    def test_build_miss_does_not_repeat_full_check_after_assemble(self):
        shutil.rmtree(self.cache / self.family("a")["key"])
        shutil.rmtree(self.cache / products.products_identity(self.manifest))
        with patch.object(products, "check", side_effect=AssertionError("redundant trailing check")):
            built = products.build(self.root, cache_root=self.cache)
        self.assertEqual(built, self.manifest)
        self.assertEqual(self.generated, [("a",)])
        products.check(self.root, cache_root=self.cache)

    def test_inherited_selected_products_reuses_parent_snapshot_and_refuses_forged_env(self):
        child = """
import json, os, sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, sys.argv[1])
import _browser_products as p
root = Path(sys.argv[2])
recipes = json.loads(sys.argv[3])
with patch.object(p, "_recipes", return_value=recipes), \
     patch.object(p, "verified_products", side_effect=AssertionError("unexpected nested snapshot")):
    with p.inherited_selected_products(root, product_ids=["a"]) as held:
        assert held is not None
        assert held.data_root == Path(os.environ["TRIPTYCH_SELECTED_BROWSER_OUTPUT"])
        assert set(held.files) == {"structure/a/index.json"}
        assert held.files["structure/a/index.json"].is_file()
    try:
        with p.inherited_selected_products(root, product_ids=["b"]):
            pass
    except p.ProductError as exc:
        assert "lacks requested families" in str(exc), str(exc)
    else:
        raise AssertionError("unheld family was accepted")
"""
        command = [sys.executable, "-B", "-c", child, str(Path(products.__file__).parent), str(self.root), json.dumps(self.recipes)]
        self.assertEqual(products._run_selected(self.root, self.cache, ["a"], command), 0)
        with patch.dict(os.environ, {"TRIPTYCH_SELECTED_BROWSER_OUTPUT": str(self.root / ".scratch/other/data"),
                                     "TRIPTYCH_SELECTED_BROWSER_NONCE": "0" * 64}):
            with self.assertRaisesRegex(products.ProductError, "escapes private scratch"):
                with products.inherited_selected_products(self.root, cache_root=self.cache, product_ids=["a"]):
                    pass
        with patch.dict(os.environ, {"TRIPTYCH_SELECTED_BROWSER_OUTPUT": "", "TRIPTYCH_SELECTED_BROWSER_NONCE": ""}):
            with products.inherited_selected_products(self.root, cache_root=self.cache, product_ids=["a"]) as held:
                self.assertIsNone(held)

    def test_selected_build_refuses_unknown_families_and_corrupt_current_entries(self):
        self.payload().write_text("changed")
        with patch.object(products.subprocess, "run") as run:
            for names in (["absent"], ["a"]):
                with self.assertRaises(products.ProductError):
                    products._run_selected(self.root, self.cache, names, ["check"])
            run.assert_not_called()
        self.assertEqual(self.generated, [])

    def test_cold_miss_builds_only_missing_family(self):
        shutil.rmtree(self.cache / self.family()["key"])
        products.build(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [("a",)])
        products.check(self.root, cache_root=self.cache)

    def test_check_missing_cache_does_not_build(self):
        shutil.rmtree(self.cache)
        with self.assertRaises(products.ProductError):
            products.check(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [])

    def test_corrupt_entry_fails_closed_without_rebuild(self):
        self.payload().write_text("bad")
        with self.assertRaisesRegex(products.ProductError, "differ"):
            products.build(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [])

    def test_missing_and_extra_outputs(self):
        self.payload().unlink()
        with self.assertRaisesRegex(products.ProductError, "no outputs|missing|empty"):
            products.check(self.root, cache_root=self.cache)
        self.payload().write_text("restored")
        extra = self.payload().parent / "extra.json"
        extra.write_text("{}")
        with self.assertRaises(products.ProductError):
            products.check(self.root, cache_root=self.cache)

    def test_wrong_cold_generation_cannot_adopt_output(self):
        shutil.rmtree(self.cache)
        with patch.object(products, "_generate", side_effect=lambda root, out, ids: self.generate_bad(out)):
            with self.assertRaisesRegex(products.ProductError, "differ"):
                products.build(self.root, cache_root=self.cache)
        self.assertEqual(products.load_manifest(self.root), self.manifest)

    def generate_bad(self, out):
        path = out / "bad.json"
        path.parent.mkdir(parents=True)
        path.write_text("{}")

    def test_same_size_restored_mtime_input_invalidates(self):
        path = self.root / "src/a/input.txt"
        before = path.stat()
        path.write_text("two\n")
        os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
        with self.assertRaisesRegex(products.ProductError, "inputs changed"):
            products.check(self.root, cache_root=self.cache)

    def test_current_unknown_member_invalidates(self):
        (self.root / "src/a/new.txt").write_text("new")
        with self.assertRaisesRegex(products.ProductError, "inputs changed"):
            products.check(self.root, cache_root=self.cache)

    def test_generator_and_lock_change_invalidate(self):
        for name in ("scripts/generator.py", "requirements-tools.txt"):
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_bytes()
                path.write_bytes(original + b"changed")
                with self.assertRaisesRegex(products.ProductError, "inputs changed"):
                    products.check(self.root, cache_root=self.cache)
                path.write_bytes(original)

    def test_hold_withdrawal_and_rights_are_current_inputs(self):
        self.recipes[0]["input_files"] = ["release/publications/a.json"]
        self.manifest = products.record(self.root, cache_root=self.cache)
        for name in ("release/publications/a.json", "src/a/web-edition.toml", "src/a/rights.toml"):
            with self.subTest(name=name):
                path = self.root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("hold")
                with self.assertRaisesRegex(products.ProductError, r"inputs changed \(a\)"):
                    products.check(self.root, cache_root=self.cache)
                path.unlink()

    def test_paths_outside_every_family_key_stale_nothing(self):
        for name in ("guidance/web-data.md", "tools/tests/test_generator.py", "workflows/reviews/r.json",
                     "AGENTS.md", "Makefile", "release/rights/record.md", "release/publications/b.json",
                     "scripts/unimported.py", "tools/unrelated"):
            with self.subTest(name=name):
                path = self.root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("import _helper\n")
                self.assertEqual(products.check(self.root, cache_root=self.cache), self.manifest)
                path.unlink()

    def test_imported_module_stales_only_the_importing_family(self):
        a = set(products.input_identity(self.root, "a")["source_paths"])
        b = set(products.input_identity(self.root, "b")["source_paths"])
        self.assertIn("scripts/_helper.py", a)
        self.assertNotIn("scripts/_helper.py", b)
        self.assertIn("scripts/generator.py", a & b)
        (self.root / "scripts/_helper.py").write_text("VALUE = 2\n")
        with self.assertRaisesRegex(products.ProductError, r"inputs changed \(a\)"):
            products.check(self.root, cache_root=self.cache)
        self.generated.clear()
        refreshed = products.record(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [("a",), ("a",)])
        self.assertEqual(self.family("b")["key"], refreshed["products"][1]["key"])

    def test_aggregate_is_derived_from_family_commitments(self):
        families = {product["id"]: product["inputs"] for product in self.manifest["products"]}
        self.assertEqual(self.manifest["inputs"], products._aggregate(families))
        forged = copy.deepcopy(self.manifest)
        forged["inputs"]["families"]["a"] = "0" * 64
        forged["inputs"]["sha256"] = products._sha(products._json({key: value for key, value in forged["inputs"].items() if key != "sha256"}))
        self.write_manifest(forged)
        with self.assertRaisesRegex(products.ProductError, "aggregate inputs differ"):
            products.load_manifest(self.root)

    def test_family_refresh_reuses_exact_prior_mechanical_proof(self):
        (self.root / "src/a/input.txt").write_text("two")
        refreshed = products.record(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [("a",), ("a",)])
        self.assertEqual(self.family("b")["key"], refreshed["products"][1]["key"])
        self.assertNotEqual(self.family("a")["key"], refreshed["products"][0]["key"])

    def test_one_recipe_change_rebuilds_only_that_family(self):
        self.recipes[0]["input_files"] = ["other/declared.txt"]
        with self.assertRaisesRegex(products.ProductError, "recipes changed"):
            products.check(self.root, cache_root=self.cache)
        refreshed = products.record(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [("a",), ("a",)])
        self.assertEqual(self.family("b"), refreshed["products"][1])
        self.assertEqual(products.check(self.root, cache_root=self.cache), refreshed)

    def test_private_snapshot_is_stable_after_cache_swap(self):
        with products.verified_products(self.root, cache_root=self.cache) as held:
            original = held.files["structure/a/index.json"].read_bytes()
            self.payload().write_text("changed behind the snapshot")
            self.assertEqual(held.files["structure/a/index.json"].read_bytes(), original)
            with products.verified_products(self.root, cache_root=self.cache) as nested:
                self.assertIs(nested, held)
            self.assertEqual(products.require_products(self.root, cache_root=self.cache), held)
        self.assertFalse(held.data_root.exists())
        with self.assertRaises(products.ProductError):
            products.require_products(self.root, cache_root=self.cache)

    def test_selected_context_needs_only_selected_cache(self):
        shutil.rmtree(self.cache / self.family("b")["key"])
        with products.verified_products(self.root, cache_root=self.cache, product_ids=["a"]) as held:
            self.assertEqual(set(held.files), {"structure/a/index.json"})

    def test_input_edit_during_context_rejected(self):
        with self.assertRaisesRegex(products.ProductError, "inputs changed"):
            with products.verified_products(self.root, cache_root=self.cache):
                (self.root / "src/a/input.txt").write_text("changed")

    def test_descriptor_edit_during_context_rejected(self):
        with self.assertRaisesRegex(products.ProductError, "descriptor changed"):
            with products.verified_products(self.root, cache_root=self.cache):
                (self.root / products.MANIFEST_RELATIVE).write_text("{}")

    def test_snapshot_edit_during_context_rejected(self):
        with self.assertRaisesRegex(products.ProductError, "differ"):
            with products.verified_products(self.root, cache_root=self.cache) as held:
                held.files["structure/a/index.json"].write_text("tampered")

    def test_unsafe_paths_and_unknown_descriptor_fields(self):
        for name in ("../bad.json", "/bad.json", "structure/../bad.json", "a\\b.json", "a//b.json"):
            with self.subTest(name=name):
                value = copy.deepcopy(self.manifest)
                value["products"][0]["files"] = {name: {"sha256": "0" * 64, "bytes": 0}}
                self.write_manifest(value)
                with self.assertRaises(products.ProductError):
                    products.load_manifest(self.root)
        value = copy.deepcopy(self.manifest)
        value["unknown"] = "not ignored"
        self.write_manifest(value)
        with self.assertRaises(products.ProductError):
            products.load_manifest(self.root)

    def test_symlink_and_fifo_outputs_rejected_without_blocking(self):
        path = self.payload()
        original = path.read_bytes()
        path.unlink()
        path.symlink_to(self.root / "src/a/input.txt")
        with self.assertRaises(products.ProductError):
            products.check(self.root, cache_root=self.cache)
        path.unlink()
        os.mkfifo(path)
        with self.assertRaises(products.ProductError):
            products.check(self.root, cache_root=self.cache)
        path.unlink()
        path.write_bytes(original)

    def test_symlink_canonical_and_cache_ancestry_rejected(self):
        path = self.root / "src/a/link"
        path.symlink_to(self.root / "requirements-tools.txt")
        with self.assertRaises(products.ProductError):
            products.check(self.root, cache_root=self.cache)
        path.unlink()
        self.cache.rename(self.cache.with_name("real-cache"))
        self.cache.symlink_to("real-cache", target_is_directory=True)
        with self.assertRaises(products.ProductError):
            products.check(self.root, cache_root=self.cache)

    def test_no_descriptor_self_reference(self):
        before = products.input_identity(self.root)
        self.write_manifest({"irrelevant": True})
        self.assertEqual(before, products.input_identity(self.root))

    def test_two_build_disagreement_never_writes_descriptor(self):
        before = (self.root / products.MANIFEST_RELATIVE).read_bytes()
        shutil.rmtree(self.cache)
        def nondeterministic(root, out, ids, *, record_jobs):
            self.generate(root, out, ids)
            (out / "structure/a/index.json").write_text(json.dumps(out.name))
        with patch.object(products, "_generate", side_effect=nondeterministic):
            with self.assertRaises(products.ProductError):
                products.record(self.root, cache_root=self.cache)
        self.assertEqual(before, (self.root / products.MANIFEST_RELATIVE).read_bytes())

    def test_source_paths_are_canonical_minimal_binding(self):
        with products.verified_products(self.root, cache_root=self.cache) as held:
            self.assertIn(products.MANIFEST_RELATIVE, held.source_paths)
            self.assertIn("scripts/generator.py", held.source_paths)
            self.assertNotIn("src/a/input.txt", held.source_paths)
            self.assertFalse(any(".scratch" in name for name in held.source_paths))

    def test_policy_projection_no_cycle_and_no_unknown_fields(self):
        auth = {"basis": "user-attested", "authority_role": "owner", "authority_scope": [], "rights_record": "release/rights/test.md", "rights_record_sha256": "0" * 64,
                "site_sources": {}, "approved_on": "2026-01-01", "duration": "perpetual", "effective_at": "2026-01-01", "expires_at": None, "timezone": "UTC", "conditions": []}
        policy = {"schema_version": 2, "release_id": "alpha", "provider": "gpt", "providers": ["gpt"], "authorizations": {"standing": auth}}
        first = products._policy(json.dumps(policy).encode())
        auth["site_sources"] = {"release/browser-products.json": "1" * 64}
        auth["rights_record_sha256"] = "2" * 64
        self.assertEqual(first, products._policy(json.dumps(policy).encode()))
        auth["unknown"] = True
        with self.assertRaises(products.ProductError):
            products._policy(json.dumps(policy).encode())

    def test_rights_projection_preserves_prose(self):
        first = b"policy\n## Exact approved reader-facing site sources\n\n| Repository path | SHA-256 |\n| --- | --- |\n"
        row = ("| `release/browser-products.json` | `" + "a" * 64 + "` |\n").encode()
        self.assertEqual(products._rights(first), products._rights(first + row))
        self.assertNotEqual(products._rights(first), products._rights(first + row + b"condition changed\n"))

    def test_stable_aggregate_and_cache_writer_guard(self):
        aggregate = products.committed_data_root(self.root, cache_root=self.cache)
        self.assertTrue((aggregate / "structure/a/index.json").is_file())
        with patch.dict(os.environ, {"TRIPTYCH_BROWSER_DATA_ROOT": str(self.root / "different-cache")}):
            with self.assertRaises(products.ProductError):
                products.assert_working_output(self.root, aggregate / "new")
        self.assertEqual(products.assert_working_output(self.root, self.root / ".scratch/work"), self.root / ".scratch/work")

    def test_missing_aggregate_copies_each_declared_file_once(self):
        key = products.products_identity(self.manifest)
        shutil.rmtree(self.cache / key)
        names = {tuple(Path(name).parts): name for product in self.manifest["products"] for name in product["files"]}
        written = []
        open_path = Path.open

        def record_write(path, mode="r", *args, **kwargs):
            if mode in {"wb", "xb"}:
                for parts, name in names.items():
                    if path.parts[-len(parts):] == parts:
                        written.append(name)
            return open_path(path, mode, *args, **kwargs)

        with patch.object(Path, "open", record_write):
            products._assemble(self.root, self.manifest, self.cache)
        self.assertCountEqual(written, names.values())
        products.check(self.root, cache_root=self.cache)

    def test_aggregate_refuses_family_membership_drift_before_promotion(self):
        key = products.products_identity(self.manifest)
        shutil.rmtree(self.cache / key)
        family = self.cache / self.manifest["products"][0]["key"] / "data"
        visit = products._visit_files

        def perturb(source, names, copy_file):
            visit(source, names, copy_file)
            if source == family:
                (source / "raced.json").write_text("{}")

        with patch.object(products, "_visit_files", side_effect=perturb):
            with self.assertRaisesRegex(products.ProductError, "differ"):
                products._assemble(self.root, self.manifest, self.cache)
        self.assertFalse((self.cache / key).exists())

    def test_corrupt_staged_aggregate_is_not_published_and_a_retry_succeeds(self):
        key = products.products_identity(self.manifest)
        shutil.rmtree(self.cache / key)
        copy_verified = products._copy_product_files

        def corrupt(source, files, out):
            copy_verified(source, files, out)
            (out / next(iter(files))).write_text("corrupt staged bytes")

        with patch.object(products, "_copy_product_files", side_effect=corrupt):
            with self.assertRaisesRegex(products.ProductError, "differ"):
                products._assemble(self.root, self.manifest, self.cache)
        self.assertFalse((self.cache / key).exists())
        products._assemble(self.root, self.manifest, self.cache)
        products.check(self.root, cache_root=self.cache)

    def test_corrupt_stable_aggregate_rejected(self):
        aggregate = products.committed_data_root(self.root, cache_root=self.cache)
        (aggregate / "structure/a/index.json").write_text("bad")
        with self.assertRaises(products.ProductError):
            products.check(self.root, cache_root=self.cache)

    def test_hash_each_shared_input_once_per_phase(self):
        real = products.safe_files._file_hash_at
        paths = []
        def hashing(directory, leaf, name):
            paths.append(name)
            return real(directory, leaf, name)
        with patch.object(products.safe_files, "_file_hash_at", side_effect=hashing):
            products._identity_batch(self.root)
        self.assertEqual(paths.count("scripts/generator.py"), 1)
        self.assertEqual(paths.count("requirements-tools.txt"), 1)

    def test_unknown_lock_member_invalidates(self):
        (self.root / "new.lock").write_text("changed")
        with self.assertRaisesRegex(products.ProductError, "inputs changed"):
            products.check(self.root, cache_root=self.cache)

    def test_empty_extra_directory_rejected(self):
        (self.payload().parent / "extra").mkdir()
        with self.assertRaises(products.ProductError):
            products.check(self.root, cache_root=self.cache)

    def test_prune_retains_all_current_keys_and_removes_obsolete(self):
        obsolete = self.cache / ("a" * 64)
        obsolete.mkdir()
        (obsolete / "scratch.txt").write_text("disposable")
        products.prune(self.root, cache_root=self.cache)
        self.assertFalse(obsolete.exists())
        products.check(self.root, cache_root=self.cache)

    def test_build_can_prune_under_the_same_verified_cache_lock(self):
        obsolete = self.cache / ("a" * 64)
        obsolete.mkdir()
        with patch.object(products, "check", wraps=products.check) as validate:
            products.build(self.root, cache_root=self.cache, prune=True)
        self.assertEqual(validate.call_count, 1)
        self.assertFalse(obsolete.exists())
        obsolete.mkdir()
        self.payload().write_text("corrupt")
        with self.assertRaises(products.ProductError):
            products.build(self.root, cache_root=self.cache, prune=True)
        self.assertTrue(obsolete.is_dir())

    def test_prune_refuses_unknown_or_unsafe_entries(self):
        for name, link in (("unknown", False), ("a" * 64, True)):
            path = self.cache / name
            if link:
                path.symlink_to(self.root / "src", target_is_directory=True)
            else:
                path.mkdir()
            with self.assertRaises(products.ProductError):
                products.prune(self.root, cache_root=self.cache)
            if link:
                path.unlink()
            else:
                path.rmdir()

    def test_prune_cannot_remove_anything_when_current_cache_corrupt(self):
        obsolete = self.cache / ("a" * 64)
        obsolete.mkdir()
        self.payload().write_text("bad")
        with self.assertRaises(products.ProductError):
            products.prune(self.root, cache_root=self.cache)
        self.assertTrue(obsolete.exists())

    def test_reader_lock_rejects_nested_mutation(self):
        with products.verified_products(self.root, cache_root=self.cache):
            with self.assertRaisesRegex(products.ProductError, "read-only"):
                products.prune(self.root, cache_root=self.cache)
            with self.assertRaisesRegex(products.ProductError, "read-only"):
                products.build(self.root, cache_root=self.cache)

    def test_cache_lock_blocks_external_writer_and_releases(self):
        script = "import fcntl,os,sys; fd=os.open(sys.argv[1],os.O_RDWR); fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)"
        with products._cache_lock(self.root, self.cache):
            lock_path = self.root / ".scratch/next-product-store" / ("cache-" + products._sha(str(self.cache).encode()) + ".lock")
            blocked = subprocess.run([sys.executable, "-B", "-c", script, str(lock_path)], capture_output=True)
            self.assertNotEqual(blocked.returncode, 0)
        released = subprocess.run([sys.executable, "-B", "-c", script, str(lock_path)], capture_output=True)
        self.assertEqual(released.returncode, 0, released.stderr)

    def test_extra_cache_root_files_and_obsolete_key_links_rejected(self):
        for name, link in (("unexpected.json", False), ("a" * 64, True)):
            path = self.cache / name
            if link:
                path.symlink_to(self.root / "src", target_is_directory=True)
            else:
                path.write_text("{}")
            with self.assertRaises(products.ProductError):
                products.check(self.root, cache_root=self.cache)
            path.unlink()

    def test_check_never_starts_a_producer_network_or_evidence_fetch(self):
        with patch("subprocess.run", side_effect=AssertionError("producer/research command")), \
             patch("urllib.request.urlopen", side_effect=AssertionError("network")), \
             patch.object(products.safe_files._artifact_store, "hydrate", side_effect=AssertionError("evidence fetch")):
            products.check(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [])

    def test_descriptor_change_during_record_is_not_overwritten(self):
        changed = self.root / products.MANIFEST_RELATIVE
        original_generate = self.generate
        def editing(root, out, ids, *, record_jobs):
            original_generate(root, out, ids)
            if out.name == "first":
                changed.write_text("concurrent descriptor edit")
        shutil.rmtree(self.cache)
        with patch.object(products, "_generate", side_effect=editing):
            with self.assertRaisesRegex(products.ProductError, "descriptor changed"):
                products.record(self.root, cache_root=self.cache)
        self.assertEqual(changed.read_text(), "concurrent descriptor edit")

    def test_hardlinked_product_is_rejected(self):
        linked = self.root / ".scratch/linked-product"
        os.link(self.payload(), linked)
        with self.assertRaises(products.ProductError):
            products.check(self.root, cache_root=self.cache)

    def declare_archived_snapshot(self):
        self.recipes[0]["input_trees"].append("release/papal-documents")
        body = b'{"historical":"unchanged"}\n'
        digest = products._sha(body)
        relative = "release/papal-documents/inputs/" + digest + ".json"
        reference = {"path": relative, "sha256": digest, "bytes": len(body)}
        metadata = {
            "release/papal-documents/input-delivery.json": {"schema": "triptych-papal-input-delivery/v1", "artifacts": [reference]},
            "release/papal-documents/input-records.json": {"schema": "fixture-record-attestation/v1", "originals": [reference]},
            "release/papal-documents/input-records/record.json": {"title": "attested source record"},
            "release/papal-documents/reports/report.json": {"status": "recorded"},
        }
        for name, value in metadata.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(value))
        self.manifest = products.record(self.root, cache_root=self.cache)
        return relative, body, metadata

    def test_optional_declared_original_snapshot_does_not_change_any_identity(self):
        relative, body, _ = self.declare_archived_snapshot()
        before = products._identity_batch(self.root)
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body)
        self.assertEqual(before, products._identity_batch(self.root))
        products.check(self.root, cache_root=self.cache)
        path.unlink()
        self.assertEqual(before, products._identity_batch(self.root))
        products.check(self.root, cache_root=self.cache)
        self.assertTrue(all(relative not in identity["source_paths"] for identity in before.values()))

    def test_snapshot_delivery_attestation_records_and_reports_remain_bound(self):
        _, _, metadata = self.declare_archived_snapshot()
        before = products._identity_batch(self.root)
        for name in metadata:
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_bytes()
                path.write_bytes(original + b" ")
                after = products._identity_batch(self.root)
                self.assertNotEqual(before[None]["sha256"], after[None]["sha256"])
                self.assertNotEqual(before["a"]["sha256"], after["a"]["sha256"])
                with self.assertRaisesRegex(products.ProductError, "inputs changed"):
                    products.check(self.root, cache_root=self.cache)
                path.write_bytes(original)
        unknown = self.root / "release/papal-documents/new-canonical-metadata.json"
        unknown.write_text("{}")
        with self.assertRaisesRegex(products.ProductError, "inputs changed"):
            products.check(self.root, cache_root=self.cache)

    def test_only_regular_code_cache_bytecode_is_ignored(self):
        before = products._identity_batch(self.root)
        for scope, suffix in (("scripts", ".pyc"), ("tools", ".pyo")):
            path = self.root / scope / "__pycache__" / ("generated" + suffix)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"disposable bytecode")
        self.assertEqual(before, products._identity_batch(self.root))
        products.check(self.root, cache_root=self.cache)

    def test_nonbytecode_cache_members_remain_governed(self):
        # Code-tree files are inputs only when the producer's code names them.
        (self.root / "scripts/produce_b.py").write_text(
            "import generator\nfrom pathlib import Path\nPath(__file__).with_name('not-a-cache.pyc').read_bytes()\n")
        self.manifest = products.record(self.root, cache_root=self.cache)
        before = products._identity_batch(self.root)
        for name in ("scripts/__pycache__/metadata.json", "tools/__pycache__/notes.txt",
                     "scripts/__pycache__/nested.pyc/source.txt", "scripts/unnamed.txt"):
            with self.subTest(name=name, governed=False):
                path = self.root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("not an input")
                self.assertEqual(before, products._identity_batch(self.root))
                path.unlink()
        for name in ("scripts/not-a-cache.pyc", "src/a/__pycache__/source.pyc"):
            with self.subTest(name=name):
                path = self.root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("governed input")
                after = products._identity_batch(self.root)
                self.assertIn(name, after[None]["source_paths"])
                self.assertNotEqual(before[None]["sha256"], after[None]["sha256"])
                with self.assertRaisesRegex(products.ProductError, "inputs changed"):
                    products.check(self.root, cache_root=self.cache)
                path.unlink()
                self.assertEqual(before, products._identity_batch(self.root))

    def test_bytecode_named_symlinks_and_fifos_are_rejected_before_exclusion(self):
        for scope in ("scripts", "tools"):
            for kind in ("symlink", "fifo"):
                with self.subTest(scope=scope, kind=kind):
                    relative = scope + "/__pycache__/unsafe.pyc"
                    path = self.root / relative
                    path.parent.mkdir(parents=True, exist_ok=True)
                    if kind == "symlink":
                        path.symlink_to(self.root / "requirements-tools.txt")
                    else:
                        os.mkfifo(path)
                    try:
                        with self.assertRaises(products.ProductError):
                            products.check(self.root, cache_root=self.cache)
                        with self.assertRaises(products.ProductError):
                            products._paths(self.root, trees=(), files=(relative,))
                    finally:
                        path.unlink()

    def test_working_root_never_points_at_sealed_cache(self):
        with patch.dict(os.environ, {"TRIPTYCH_BROWSER_DATA_ROOT": ".scratch/browser-data"}):
            self.assertEqual(products.working_data_root(self.root), self.root / ".scratch/browser-data-work")


class BrowserDeliveryTests(unittest.TestCase):
    family = BrowserProductsTests.family
    payload = BrowserProductsTests.payload
    generate = BrowserProductsTests.generate

    def setUp(self):
        BrowserProductsTests.setUp(self)

    def test_every_full_and_selected_snapshot_has_exact_explicit_deliveries(self):
        self.assertEqual(products.DELIVERIES, {"browser-data", "site-build"})
        with products.verified_products(self.root, cache_root=self.cache) as held:
            self.assertEqual(set(held.delivery_by_path), set(held.files))
            self.assertEqual(set(held.delivery_by_path.values()), {"browser-data"})
        with products.verified_products(self.root, cache_root=self.cache, product_ids=["a"]) as held:
            self.assertEqual(held.delivery_by_path, {"structure/a/index.json": "browser-data"})

    def test_missing_unknown_and_untyped_delivery_are_rejected_without_defaults(self):
        for value in (None, True, "private", "browser-data ", "print-preparation"):
            recipes = copy.deepcopy(self.recipes)
            recipes[0]["delivery"] = value
            with self.subTest(value=value), self.assertRaises(products.ProductError):
                products._validate_recipes(recipes)
        recipes = copy.deepcopy(self.recipes)
        del recipes[0]["delivery"]
        with self.assertRaises(products.ProductError):
            products._validate_recipes(recipes)
        descriptor = copy.deepcopy(self.manifest)
        del descriptor["recipes"][0]["delivery"]
        with self.assertRaises(products.ProductError):
            products._validate_manifest(descriptor)

    def test_ambiguous_prefix_and_unknown_owners_are_rejected(self):
        recipes = copy.deepcopy(self.recipes)
        recipes[0]["output_prefixes"] = ["structure"]
        with self.assertRaisesRegex(products.ProductError, "prefixes overlap"):
            products._validate_recipes(recipes)
        selected = [{"id": "unknown", "files": {"structure/c/unowned.json": {}}}]
        with self.assertRaisesRegex(products.ProductError, "no delivery owner"):
            products._deliveries(self.manifest, selected)
        selected = [{"id": "a", "files": {"structure/b/unowned.json": {}}}]
        with self.assertRaisesRegex(products.ProductError, "delivery ownership"):
            products._deliveries(self.manifest, selected)


def _c7_identity_reference(root, recipes):
    """Frozen per-family membership/classification algorithm, sharing unchanged IO.

    Each family is its declared scope plus its computed code closure; the
    aggregate is derived from the family commitments, never a wider walk. An
    excluded path that is present is keyed by its name and kind (a file, or a
    directory with files beneath it), never by its bytes or descendants.
    """
    code = products.family_code(root, recipes)
    specs = {recipe["id"]: products._input_spec(recipe, code[recipe["id"]]) for recipe in recipes}
    trees = sorted({tree for spec in specs.values() for tree in spec[0]})
    trees = tuple(tree for tree in trees if not any(tree.startswith(parent + "/") for parent in trees if parent != tree))
    files = tuple(sorted({name for spec in specs.values() for name in spec[1]}))
    markers = {}
    def discover():
        found = products._paths(root, trees, files)
        selected = {}
        for key, (scopes, exact, excludes) in specs.items():
            scoped = {name for name in found
                      if name in exact or any(name.startswith(tree + "/") for tree in scopes)
                      or "/" not in name and (name.startswith("requirements") or name.endswith((".lock", "-lock.json")))}
            selected[key] = {name for name in scoped
                             if not any(name == excluded or name.startswith(excluded + "/") for excluded in excludes)}
            markers[key] = {excluded: "directory" if any(name.startswith(excluded + "/") for name in scoped) else "file"
                            for excluded in excludes
                            if any(name == excluded or name.startswith(excluded + "/") for name in scoped)}
        return selected
    memberships = discover()
    before_markers = copy.deepcopy(markers)
    delivery_keys = [key for key, members in memberships.items()
                     if products.safe_files._artifact_store.INDEX_PATH in members]
    union = set().union(*memberships.values())
    external = (products.safe_files._external_identities(
        root, set().union(*(memberships[key] for key in delivery_keys)))
        if delivery_keys else {})
    union.update(external)
    for key in delivery_keys:
        memberships[key].update(name for name, value in external.items() if value["manifest"] in memberships[key] or name in memberships[key])
    values = {}
    for name in sorted(union):
        if name in external:
            value = {"path": name, "external": external[name]}
        else:
            body = products._read(root, name)
            if name == "release/public-alpha.json":
                body = products._json(products._policy(body))
            elif name.startswith("release/rights/"):
                body = products._rights(body)
            value = {"path": name, "sha256": products._sha(body), "bytes": len(body)}
        values[name] = value
    after = discover()
    for key in after:
        if products.safe_files._artifact_store.INDEX_PATH in after[key]:
            after[key].update(name for name, value in external.items() if value["manifest"] in after[key] or name in after[key])
    if memberships != after or markers != before_markers:
        raise products.ProductError("canonical input membership changed while hashing")
    result = {}
    for key, members in memberships.items():
        components = {category: [] for category in ("content", "rights", "generator", "lock")}
        names = sorted(members | set(markers[key]))
        for name in names:
            components[products._component(name)].append(
                values[name] if name in members else {"path": name, "excluded": markers[key][name]})
        identity = {"schema": products.INPUT_SCHEMA,
                    **{category: products._sha(products._json(items)) for category, items in components.items()},
                    "membership": products._sha(products._json(names)), "count": len(names), "source_paths": sorted(members)}
        identity["sha256"] = products._sha(products._json({name: value for name, value in identity.items() if name != "source_paths"}))
        result[key] = identity
    aggregate = {"schema": products.AGGREGATE_SCHEMA, "families": {key: result[key]["sha256"] for key in sorted(result)}}
    aggregate["sha256"] = products._sha(products._json(aggregate))
    result[None] = {**aggregate, "source_paths": sorted(union)}
    return result


class BrowserIdentityLoopTests(unittest.TestCase):
    def setUp(self):
        scratch = Path(__file__).resolve().parents[2] / ".scratch/browser-product-store-performance/tests"
        scratch.mkdir(parents=True, exist_ok=True)
        temporary = self.enterContext(tempfile.TemporaryDirectory(dir=scratch))
        self.root = Path(temporary)
        for name in ("src/a/live.txt", "src/a/excluded/omit.txt", "src/a/excluded-neighbor/keep.txt",
                     "src/a/omit.json", "src/a/omit.json-neighbor", "src/a-neighbor/keep.txt",
                     "src/a/rights-record.json", "scripts/requirements-tool.txt", "guidance/policy.md",
                     "other/exact.txt", "other/exact.txt-neighbor", "other/nested/package-lock.json",
                     "requirements-tools.txt", "requirements-custom.txt", "requirements-doc.md",
                     "requirements-dir/one.txt", "package-lock.json", "Gemfile.lock",
                     "src/sources/artifact-delivery.json",
                     "src/sources/external/artifact.toml"):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("one\n")
        self.recipes = [
            self.recipe("a", ["src/a"], ["other/exact.txt", "requirements-doc.md"], ["src/a/excluded", "src/a/omit.json"]),
            self.recipe("neighbor", ["src/a-neighbor", "src/sources/external"], ["src/sources/artifact-delivery.json"], ["requirements-custom.txt"]),
            self.recipe("empty", [], [], []),
            self.recipe("other", ["other", "requirements-dir"], [], []),
        ]
        self.external = {
            "src/sources/external/absent.pdf": {"manifest": "src/sources/external/artifact.toml", "sha256": "a" * 64, "bytes": 12},
            "src/sources/external/rights-original.pdf": {"manifest": "src/sources/external/artifact.toml", "sha256": "b" * 64, "bytes": 13},
        }

    @staticmethod
    def recipe(identifier, trees, files, excludes):
        return {"id": identifier, "input_trees": trees, "input_files": files, "exclude_paths": excludes}

    def test_complete_identity_matches_c7_on_scopes_exclusions_locks_and_externals(self):
        with patch.object(products.safe_files, "_external_identities", return_value=self.external):
            actual = products._identity_batch(self.root, self.recipes)
            self.assertEqual(actual, _c7_identity_reference(self.root, self.recipes))
        a = set(actual["a"]["source_paths"])
        self.assertIn("src/a/excluded-neighbor/keep.txt", a)
        self.assertIn("src/a/omit.json-neighbor", a)
        self.assertNotIn("src/a/excluded/omit.txt", a)
        self.assertNotIn("src/a/omit.json", a)
        self.assertNotIn("src/a-neighbor/keep.txt", a)
        self.assertIn("other/exact.txt", a)
        self.assertNotIn("other/exact.txt-neighbor", a)
        self.assertNotIn("other/nested/package-lock.json", a)
        self.assertIn("requirements-doc.md", actual["empty"]["source_paths"])
        self.assertNotIn("requirements-dir/one.txt", actual["empty"]["source_paths"])
        self.assertNotIn("requirements-custom.txt", actual["neighbor"]["source_paths"])
        self.assertIn("src/sources/external/absent.pdf", actual["neighbor"]["source_paths"])
        self.assertNotIn("src/sources/external/absent.pdf", a)
        # Nothing outside a family's own scope enters the aggregate.
        self.assertNotIn("guidance/policy.md", actual[None]["source_paths"])
        self.assertNotIn("scripts/requirements-tool.txt", actual[None]["source_paths"])

    def test_chunked_array_matches_canonical_json_including_unicode_and_escaped_paths(self):
        rows = [{"path": f'é/α/"file-{index}\n', "bytes": index} for index in range(8193)]
        encoded = [products._json(row) for row in rows]
        for size in (0, 1, 4095, 4096, 4097, 8193):
            self.assertEqual(products._array_hash(encoded[:size]), products._sha(products._json(rows[:size])))

    def test_shared_path_can_be_a_marker_in_one_family_and_hashed_in_another(self):
        self.recipes.append(self.recipe("unfiltered", ["src/a"], [], []))
        with patch.object(products.safe_files, "_external_identities", return_value=self.external):
            expected = _c7_identity_reference(self.root, self.recipes)
            self.assertEqual(products._identity_batch(self.root, self.recipes), expected)
            with patch.dict(os.environ, {"TRIPTYCH_BROWSER_INPUT_WORKERS": "2"}):
                self.assertEqual(products._identity_batch(self.root, self.recipes), expected)

    def test_input_worker_override_respects_processor_budget(self):
        with patch.dict(os.environ), patch.object(products, "_io_workers", return_value=3):
            os.environ.pop("TRIPTYCH_BROWSER_INPUT_WORKERS", None)
            self.assertEqual(products._input_workers(), 1)
            os.environ["TRIPTYCH_BROWSER_INPUT_WORKERS"] = "8"
            self.assertEqual(products._input_workers(), 3)
            for invalid in ("", "0", "9", "12", "-1"):
                os.environ["TRIPTYCH_BROWSER_INPUT_WORKERS"] = invalid
                with self.assertRaises(products.ProductError):
                    products._input_workers()

    def test_literal_scope_is_not_a_descendant_or_an_exact_file_prefix(self):
        found = {"scope", "scope/child", "scope/drop", "scope/drop/child", "scope/drop-neighbor/child",
                 "scope-neighbor/child", "exact", "exact/child", "requirements-note", "project.lock"}
        recipes = [self.recipe("a", ["scope"], ["exact"], ["scope/drop"]),
                   self.recipe("b", ["scope-neighbor", "exact"], ["scope"], [])]
        with patch.object(products, "_paths", return_value=found), \
             patch.object(products, "_read", side_effect=lambda root, name: name.encode()), \
             patch.object(products, "_input_hashes", side_effect=lambda root, names: {
                 name: {"path": name, "sha256": products._sha(name.encode()), "bytes": len(name)}
                 for name in names}), \
             patch.object(products.safe_files, "_external_identities", return_value={}):
            actual = products._identity_batch(self.root, recipes)
            self.assertEqual(actual, _c7_identity_reference(self.root, recipes))
        self.assertEqual(set(actual["a"]["source_paths"]), {"scope/child", "scope/drop-neighbor/child", "exact", "requirements-note", "project.lock"})
        self.assertEqual(set(actual["b"]["source_paths"]), {"scope", "scope-neighbor/child", "exact/child", "requirements-note", "project.lock"})

    def test_classification_runs_once_per_union_member_including_external_inputs(self):
        with patch.object(products.safe_files, "_external_identities", return_value=self.external), \
             patch.object(products, "_component", wraps=products._component) as component:
            actual = products._identity_batch(self.root, self.recipes)
        # Each present excluded path is classified once too, by its name.
        self.assertEqual(Counter(call.args[0] for call in component.call_args_list),
                         Counter(actual[None]["source_paths"]) + Counter(["src/a/excluded", "src/a/omit.json"]))

    def test_an_excluded_path_is_keyed_by_name_and_kind_never_by_bytes_or_descendants(self):
        def identity():
            with patch.object(products.safe_files, "_external_identities", return_value={}):
                actual = products._identity_batch(self.root, self.recipes)
                self.assertEqual(actual, _c7_identity_reference(self.root, self.recipes))
            return actual["a"]
        before = identity()
        self.assertNotIn("src/a/omit.json", before["source_paths"])
        (self.root / "src/a/omit.json").write_text("revised review record\n")
        (self.root / "src/a/excluded/run").mkdir()
        (self.root / "src/a/excluded/run/record.json").write_text("{}\n")
        (self.root / "src/a/excluded/omit.txt").write_text("revised\n")
        self.assertEqual(identity(), before)
        # Appearance and disappearance are what a listing or probe can see.
        (self.root / "src/a/omit.json").unlink()
        removed = identity()
        self.assertNotEqual(removed["sha256"], before["sha256"])
        self.assertNotEqual(removed["membership"], before["membership"])
        shutil.rmtree(self.root / "src/a/excluded")
        self.assertNotEqual(identity()["membership"], removed["membership"])
        # The same name as a file instead of a directory is a different kind.
        (self.root / "src/a/excluded").write_text("now a file\n")
        replaced = identity()
        self.assertEqual(replaced["membership"], removed["membership"])
        self.assertNotEqual(replaced["content"], removed["content"])

    def test_both_discoveries_remain_fresh_and_reject_membership_mutation(self):
        hashing = products.safe_files._file_hash_at
        paths = products._paths
        def mutate(directory, leaf, name):
            identity = hashing(directory, leaf, name)
            if name == "src/a/live.txt":
                (self.root / "src/a/new.txt").write_text("new member")
            return identity
        with patch.object(products.safe_files, "_external_identities", return_value={}), \
             patch.object(products, "_paths", wraps=paths) as discoveries, \
             patch.object(products.safe_files, "_file_hash_at", side_effect=mutate):
            with self.assertRaisesRegex(products.ProductError, "membership changed"):
                products._identity_batch(self.root, self.recipes)
        self.assertEqual(discoveries.call_count, 2)

    def test_separate_phases_rehash_same_size_restored_mtime_input(self):
        with patch.object(products.safe_files, "_external_identities", return_value={}):
            before = products._identity_batch(self.root, self.recipes)
            path = self.root / "src/a/live.txt"
            stamp = path.stat()
            path.write_text("two\n")
            os.utime(path, ns=(stamp.st_atime_ns, stamp.st_mtime_ns))
            after = products._identity_batch(self.root, self.recipes)
            self.assertEqual(after, _c7_identity_reference(self.root, self.recipes))
        self.assertNotEqual(before[None]["sha256"], after[None]["sha256"])
        self.assertNotEqual(before["a"]["sha256"], after["a"]["sha256"])
        self.assertEqual(before["neighbor"], after["neighbor"])

    def test_single_family_identity_matches_full_batch_with_external_delivery(self):
        name = "src/sources/works/example/work/editions/1900/artifacts/scan/witness.pdf"
        digest = products._sha(b"exact retained witness")
        manifest_name = str(Path(name).parent / "artifact.toml")
        manifest = {"schema": 1, "record_type": "artifact", "id": "artifact.example.scan",
                    "storage": "tracked", "rights_status": "public-domain",
                    "media_type": "application/pdf", "path": name,
                    "sha256": digest, "byte_size": 22}
        manifest_path = self.root / manifest_name
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text("\n".join(f"{k} = {json.dumps(v)}" for k, v in manifest.items()) + "\n")
        archive_hash = "a" * 64
        sidecar = {"schema": "triptych-artifact-delivery/v1",
                   "archives": [{"id": archive_hash, "name": "witnesses.tar", "sha256": archive_hash,
                                 "bytes": 10240, "urls": ["https://example.org/witnesses.tar"]}],
                   "artifacts": [{"path": name, "member": name, "sha256": digest,
                                  "bytes": 22, "kind": "source-evidence",
                                  "media_type": "application/pdf", "archive": archive_hash}]}
        (self.root / "src/sources/artifact-delivery.json").write_text(json.dumps(sidecar))
        recipes = [
            self.recipe("full-sources", ["src/sources"], [], []),
            self.recipe("narrow-work", ["src/sources/works/example/work"], [], []),
        ]
        batch = products._identity_batch(self.root, recipes)
        for recipe in recipes:
            single = products._identity_batch(self.root, [recipe])[recipe["id"]]
            self.assertEqual(batch[recipe["id"]], single)
        self.assertIn(name, batch["full-sources"]["source_paths"])
        self.assertNotIn(name, batch["narrow-work"]["source_paths"])


class RecipeExclusionValidationTests(unittest.TestCase):
    """An exclusion narrows one declared data tree and never reaches code."""

    @staticmethod
    def recipe(excludes, trees=("src/a",)):
        return [{"id": "a", "version": 1, "output_prefixes": ["structure/a"], "argv": ["scripts/produce_a.py"],
                 "input_trees": list(trees), "input_files": [], "exclude_paths": list(excludes),
                 "delivery": "browser-data"}]

    def test_paths_and_double_star_segments_inside_a_declared_tree_are_accepted(self):
        for excludes in ([], ["src/a/review.toml"], ["src/a/**/evaluations", "src/a/b/notes"]):
            with self.subTest(excludes=excludes):
                products._validate_recipes(self.recipe(excludes))

    def test_outside_code_nested_repeated_and_wildcard_exclusions_are_refused(self):
        cases = {
            "outside": (["src/b/x"], ("src/a",)),
            "the tree itself": (["src/a"], ("src/a",)),
            "code": (["scripts/_helper.py"], ("src/a", "scripts")),
            "nested": (["src/a/x", "src/a/x/y"], ("src/a",)),
            "repeated": (["src/a/x", "src/a/x"], ("src/a",)),
            "partial wildcard": (["src/a/*-review.toml"], ("src/a",)),
            "trailing double star": (["src/a/**"], ("src/a",)),
            "unsafe": (["src/a/../b"], ("src/a",)),
        }
        for label, (excludes, trees) in cases.items():
            with self.subTest(label), self.assertRaises(products.ProductError):
                products._validate_recipes(self.recipe(excludes, trees))


class BrowserCandidateReuseTests(unittest.TestCase):
    """New input keys may reuse bytes, never another input proof."""

    generate = BrowserProductsTests.generate
    family = BrowserProductsTests.family
    payload = BrowserProductsTests.payload

    def setUp(self):
        BrowserProductsTests.setUp(self)
        self.old_manifest = copy.deepcopy(self.manifest)
        self.old_family = next(item for item in self.old_manifest["products"] if item["id"] == "a")
        self.old_data = self.cache / self.old_family["key"] / "data"
        self.index_path = self.cache / products.CANDIDATE_INDEX

    def new_input_epoch(self, *, changed_bytes=False):
        path = self.root / ("src/a/input.txt" if changed_bytes else "scripts/_helper.py")
        path.write_text("new source bytes\n" if changed_bytes else "# changed generator; same output bytes\n")
        self.generated.clear()
        self.manifest = products.record(self.root, cache_root=self.cache)
        self.generated.clear()
        current_a = self.family()
        self.assertNotEqual(current_a["key"], self.old_family["key"])
        shutil.rmtree(self.cache / current_a["key"])
        shutil.rmtree(self.cache / products.products_identity(self.manifest))
        return current_a

    def write_index(self, value):
        self.index_path.write_text(json.dumps(value))

    def test_new_input_key_reuses_only_current_committed_identical_bytes(self):
        current = self.new_input_epoch()
        before = (self.root / products.MANIFEST_RELATIVE).read_bytes()
        products.build(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [])
        self.assertEqual(products.last_build_stats(), {"reused_families": ["a"], "generated_families": []})
        self.assertEqual(before, (self.root / products.MANIFEST_RELATIVE).read_bytes())
        self.assertEqual(products.validate_candidate_entry(self.cache, current["key"], products.candidate_hint(current["files"])), current["files"])

    def test_changed_expected_bytes_generate_only_the_changed_family(self):
        self.new_input_epoch(changed_bytes=True)
        products.build(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [("a",)])
        self.assertEqual(products.last_build_stats(), {"reused_families": [], "generated_families": ["a"]})

    def test_unhinted_bytes_and_unrelated_hints_are_not_opened(self):
        self.new_input_epoch()
        index = products.load_candidate_index(self.cache)
        index["entries"][self.old_family["key"]]["files_sha256"] = "0" * 64
        self.write_index(index)
        with patch.object(products, "validate_candidate_entry", side_effect=AssertionError("unrelated candidate opened")):
            products.build(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [("a",)])

    def test_current_corruption_is_fatal_with_a_matching_alternate(self):
        current = self.new_input_epoch()
        shutil.copytree(self.old_data.parent, self.cache / current["key"])
        self.payload().write_text("bad current bytes")
        with self.assertRaisesRegex(products.ProductError, "differ"):
            products.build(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [])

    def test_matching_candidate_missing_extra_or_changed_bytes_are_fatal(self):
        for kind in ("missing", "extra", "hash", "size", "envelope"):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory(dir=self.root / ".scratch") as backup:
                saved = Path(backup) / "entry"
                shutil.copytree(self.old_data.parent, saved)
                current = self.new_input_epoch() if kind == "missing" else self.family()
                target = self.old_data / "structure/a/index.json"
                original = target.read_bytes()
                if kind == "missing": target.unlink()
                elif kind == "extra": (self.old_data / "extra.json").write_text("{}")
                elif kind == "hash":
                    stamp = target.stat()
                    target.write_bytes(b"x" * len(original))
                    os.utime(target, ns=(stamp.st_atime_ns, stamp.st_mtime_ns))
                elif kind == "size": target.write_bytes(original + b" ")
                else: (self.old_data.parent / "receipt.json").write_text("{}")
                with self.assertRaises(products.ProductError):
                    products.build(self.root, cache_root=self.cache)
                self.assertFalse((self.cache / current["key"]).exists())
                self.assertEqual(self.generated, [])
                shutil.rmtree(self.old_data.parent)
                shutil.copytree(saved, self.old_data.parent)

    def test_matching_candidate_links_and_special_files_are_never_followed(self):
        current = self.new_input_epoch()
        target = self.old_data / "structure/a/index.json"
        original = target.read_bytes()
        outside = self.root / ".scratch/outside.json"
        outside.write_bytes(original)
        for kind in ("symlink", "hardlink", "fifo"):
            with self.subTest(kind=kind):
                target.unlink()
                if kind == "symlink": target.symlink_to(outside)
                elif kind == "hardlink": os.link(outside, target)
                else: os.mkfifo(target)
                try:
                    with self.assertRaises(products.ProductError):
                        products.build(self.root, cache_root=self.cache)
                    self.assertFalse((self.cache / current["key"]).exists())
                    self.assertEqual(outside.read_bytes(), original)
                    self.assertEqual(self.generated, [])
                finally:
                    target.unlink()
                    target.write_bytes(original)

    def test_matching_missing_entry_hint_is_fatal(self):
        current = self.new_input_epoch()
        shutil.rmtree(self.old_data.parent)
        with self.assertRaises(products.ProductError):
            products.build(self.root, cache_root=self.cache)
        self.assertFalse((self.cache / current["key"]).exists())
        self.assertEqual(self.generated, [])

    def test_candidate_membership_race_cannot_promote_a_current_key(self):
        current = self.new_input_epoch()
        before = self.index_path.read_bytes()
        visit = products._visit_files
        def mutate(root, names, copy_file):
            visit(root, names, copy_file)
            if root == self.old_data:
                (self.old_data / "raced.json").write_text("{}")
        with patch.object(products, "_visit_files", side_effect=mutate):
            with self.assertRaisesRegex(products.ProductError, "differ"):
                products.build(self.root, cache_root=self.cache)
        self.assertFalse((self.cache / current["key"]).exists())
        self.assertEqual(self.index_path.read_bytes(), before)
        self.assertEqual(self.generated, [])

    def test_candidate_reuse_still_brackets_current_inputs_and_descriptor(self):
        self.new_input_epoch()
        visit = products._visit_files
        def mutate(root, names, copy_file):
            visit(root, names, copy_file)
            if root == self.old_data:
                (self.root / "src/a/input.txt").write_text("concurrent source edit")
        with patch.object(products, "_visit_files", side_effect=mutate):
            with self.assertRaisesRegex(products.ProductError, "inputs changed"):
                products.build(self.root, cache_root=self.cache)

    def test_hint_schema_rejects_unknown_fields_types_and_duplicate_keys(self):
        self.new_input_epoch()
        good = products.load_candidate_index(self.cache)
        for field, value in (("count", True), ("bytes", True), ("files_sha256", "bad"), ("unknown", "ignored")):
            index = copy.deepcopy(good)
            index["entries"][self.old_family["key"]][field] = value
            self.write_index(index)
            with self.subTest(field=field), self.assertRaises(products.ProductError):
                products.build(self.root, cache_root=self.cache)
        self.index_path.write_text('{"schema":"triptych-browser-product-candidates/v1","entries":{},"entries":{}}')
        with self.assertRaisesRegex(products.ProductError, "duplicate"):
            products.load_candidate_index(self.cache)

    def test_record_with_changed_inputs_still_runs_two_fresh_producers(self):
        (self.root / "scripts/generator.py").write_text("new input, unchanged bytes")
        with patch.object(products, "_reuse_candidate", side_effect=AssertionError("record reused candidate bytes")):
            products.record(self.root, cache_root=self.cache)
        self.assertEqual(self.generated, [("a", "b"), ("a", "b")])

    def history_epochs(self, *, update_body=False):
        from _eucharistic_history import fingerprint, json_bytes
        self.recipes[0].update(id="act-history", output_prefixes=["structure/act-history"])
        calls = []

        def generate(root, out, ids, *, record_jobs=None):
            calls.append(tuple(ids))
            target = out / "structure/act-history"
            (target / "comparisons").mkdir(parents=True)
            content = root / "src/a/input.txt"
            inputs = [fingerprint(root, content)]
            tools = [fingerprint(root, root / "scripts/_helper.py")]
            (target / "catalogue.json").write_bytes(json_bytes({"inputs": inputs, "stage_history": {"inputs": inputs}}))
            (target / "comparisons/test.json").write_bytes(json_bytes({
                "inputs": inputs, "tool_inputs": tools, "passage": content.read_text() if update_body else "fixed",
            }))
            (target / "index.json").write_bytes(b"{}\n")

        self.enterContext(patch.object(products, "_generate", side_effect=generate))
        with patch.object(products, "_recover_history_candidate", side_effect=AssertionError("record used a candidate")):
            old = products.record(self.root, cache_root=self.cache)
            (self.root / "src/a/input.txt").write_text("new authority\n")
            (self.root / "scripts/_helper.py").write_text("# new producer\n")
            self.manifest = products.record(self.root, cache_root=self.cache)
        self.assertEqual(calls, [("act-history",)] * 4)
        shutil.rmtree(self.cache / self.family("act-history")["key"])
        shutil.rmtree(self.cache / products.products_identity(self.manifest))
        return next(p for p in old["products"] if p["id"] == "act-history"), calls

    def test_history_reuses_current_proven_bytes_after_refreshing_source_and_producer_fingerprints(self):
        old, calls = self.history_epochs()
        # A valid, unrelated prior version is tried before the matching family.
        wrong = "0" * 64
        data = self.cache / wrong / "data"
        shutil.copytree(self.cache / old["key"] / "data", data)
        (data / "structure/act-history/comparisons/test.json").write_bytes(b'{"inputs":42}')
        index = products.load_candidate_index(self.cache)
        index["entries"][wrong] = products.candidate_hint(products._inventory(data))
        self.write_index(index)
        products.build(self.root, cache_root=self.cache)
        self.assertEqual(calls, [("act-history",)] * 4)
        self.assertIn("act-history", products.last_build_stats()["reused_families"])
        products.check(self.root, cache_root=self.cache)

    def test_history_changed_passage_runs_the_canonical_producer(self):
        _, calls = self.history_epochs(update_body=True)
        products.build(self.root, cache_root=self.cache)
        self.assertEqual(calls, [("act-history",)] * 5)
        self.assertEqual(["act-history"], products.last_build_stats()["generated_families"])

    def test_history_candidate_corruption_is_fatal(self):
        old, calls = self.history_epochs()
        (self.cache / old["key"] / "data/structure/act-history/index.json").write_text("corrupt")
        with self.assertRaisesRegex(products.ProductError, "inventory hint"):
            products.build(self.root, cache_root=self.cache)
        self.assertEqual(calls, [("act-history",)] * 4)

    def test_web_editions_build_reuses_one_record_but_record_always_runs_cold(self):
        self.recipes[0].update(id="web-editions", output_prefixes=["web-editions"], delivery="site-build")
        calls = []
        fixed = "web-editions/gpt/fixed.json"
        def generate(root, out, ids, *, cached_editions=None, record_jobs=None):
            calls.append(cached_editions)
            self.assertEqual(ids, ["web-editions"])
            (out / "web-editions/gpt").mkdir(parents=True)
            (out / fixed).write_bytes((cached_editions or {}).get(fixed, b'{"fixed":true}'))
            (out / "web-editions/gpt/new.json").write_text(json.dumps((root / "src/a/input.txt").read_text()))
            (out / "web-editions/index.json").write_text("{}")
        with patch.object(products, "_generate", side_effect=generate):
            products.record(self.root, cache_root=self.cache)
            (self.root / "src/a/input.txt").write_text("edited")
            self.manifest = products.record(self.root, cache_root=self.cache)
            self.assertEqual(calls, [None] * 4)
            shutil.rmtree(self.cache / self.family("web-editions")["key"])
            shutil.rmtree(self.cache / products.products_identity(self.manifest))
            products.build(self.root, cache_root=self.cache)
            self.assertEqual(calls[4:], [{fixed: b'{"fixed":true}'}])
            products.check(self.root, cache_root=self.cache)

    def test_source_pack_reuse_is_private_build_only_and_rejects_damaged_candidates(self):
        self.recipes[0].update(id="sources", output_prefixes=["structure/sources"])
        fixed = "structure/sources/text-packs/000.json.gz"
        changed = "structure/sources/edition-packs/011.json.gz"
        calls = []
        def generate(root, out, ids, *, cached_source_packs=None, record_jobs=None):
            calls.append(cached_source_packs)
            packed = gzip.compress(b'{"fixed":true}', mtime=0)
            if cached_source_packs:
                self.assertEqual(set(cached_source_packs), {fixed})
                self.assertNotIn(self.cache, cached_source_packs[fixed].parents)
                self.assertEqual(cached_source_packs[fixed].read_bytes(), packed)
            for name, body in ((fixed, packed), (changed, gzip.compress(
                    json.dumps((root / "src/a/input.txt").read_text()).encode(), mtime=0))):
                (out / name).parent.mkdir(parents=True, exist_ok=True)
                (out / name).write_bytes(body)
            (out / "structure/sources/index.json").write_text("{}")
        with patch.object(products, "_generate", side_effect=generate):
            self.manifest = products.record(self.root, cache_root=self.cache)
            previous = self.cache / self.family("sources")["key"]
            (self.root / "src/a/input.txt").write_text("edited")
            self.manifest = products.record(self.root, cache_root=self.cache)
            self.assertEqual(calls, [None] * 4)
            family = self.cache / self.family("sources")["key"]
            aggregate = self.cache / products.products_identity(self.manifest)
            shutil.rmtree(family)
            shutil.rmtree(aggregate)
            products.build(self.root, cache_root=self.cache)
            self.assertFalse(calls[-1][fixed].exists())
            shutil.rmtree(family)
            shutil.rmtree(aggregate)
            (previous / "data" / fixed).write_bytes(b"corrupt")
            with self.assertRaisesRegex(products.ProductError, "inventory hint"):
                products.build(self.root, cache_root=self.cache)
            self.assertEqual(len(calls), 5)

    def test_prune_keeps_only_current_hints_and_still_rejects_arbitrary_files(self):
        self.new_input_epoch()
        products.build(self.root, cache_root=self.cache)
        products.prune(self.root, cache_root=self.cache)
        expected = {products.products_identity(self.manifest), *(item["key"] for item in self.manifest["products"])}
        self.assertEqual(set(products.load_candidate_index(self.cache)["entries"]), expected)
        self.assertTrue(self.index_path.is_file())
        (self.cache / "arbitrary.json").write_text("{}")
        with self.assertRaises(products.ProductError):
            products.prune(self.root, cache_root=self.cache)


if __name__ == "__main__":
    unittest.main()
