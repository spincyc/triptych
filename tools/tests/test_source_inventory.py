from __future__ import annotations

import hashlib
import json
import os
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import tomllib


ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "tools/source-inventory"


class SourceInventoryTests(unittest.TestCase):
    def test_spanish_shared_sources_do_not_cross_language_boundaries(self) -> None:
        shape = runpy.run_path(str(TOOL))["_document_shape"]
        novena = "devotions/es-us/novenas/00-ascension-to-pentecost"
        for leaf, expected in (
            (novena, ["owner.devotions.es-us.novenas.shared"]),
            (novena + "-daily-prayer", [novena, "owner.devotions.es-us.novenas.shared"]),
            ("theology/es-us/mariology/angelus", ["owner.theology.es-us.mariology.shared"]),
            ("theology/es-us/mariology/rosary", ["owner.devotions.es-us.novenas.shared",
                                                "owner.theology.es-us.mariology.shared"]),
            ("biographies/es-us/saint-peter", ["owner.biographies.es-us.shared"]),
            ("articles/es-us/faith/four-last-things-01-death",
             ["owner.articles.es-us.faith.four-last-things"]),
        ):
            with self.subTest(leaf=leaf):
                self.assertEqual([e["id"] for e in shape(leaf, "gpt")[1]], [leaf, *expected])

    def test_spanish_history_formats_are_owned_by_their_series(self) -> None:
        tool = runpy.run_path(str(TOOL))
        series = ("biblical-translations", "catholic-parish-histories",
                  "traditional-priestly-institutes", "catholic-exorcism")
        for name in series:
            self.write(f"src/gpt/history/es-us/{name}/format.tex", "% shared\n")
            self.write(f"src/gpt/history/es-us/{name}/01-example/main.tex", "% local\n")
        inventory = tool["_bootstrap_data"](self.root, "2026-12-16", "gpt")
        files = {row["path"]: row["owners"] for row in inventory["files"]}
        documents = {row["id"]: row["record_owners"] for row in inventory["documents"]}
        for name in series:
            with self.subTest(series=name):
                owner = f"owner.history.es-us.{name}"
                family = f"history/es-us/{name}"
                leaf = f"{family}/01-example"
                self.assertEqual(files[f"src/gpt/{family}/format.tex"], [owner])
                self.assertEqual(files[f"src/gpt/{leaf}/main.tex"], [leaf])
                self.assertIn({"id": owner, "relationship": "render-import"}, documents[leaf])
                english = tool["_document_shape"](f"history/{name}/01-example", "gpt")[1]
                self.assertNotIn(owner, [edge["id"] for edge in english])

    def test_magnificat_artwork_research_has_a_provider_local_owner(self) -> None:
        tool = runpy.run_path(str(TOOL))
        dossier = "src/gemini/theology/mariology/magnificat-icon"
        note = f"{dossier}/research/iconographic-program-and-audit.md"
        self.write(note, "# Iconographic program\n")
        owner = "owner.theology.mariology.magnificat-icon"

        inventory = tool["_bootstrap_data"](self.root, "2026-12-03", "gemini")
        self.assertEqual(inventory["documents"], [])
        artwork = next(row for row in inventory["owners"] if row["id"] == owner)
        self.assertEqual(artwork["roots"], [dossier])
        research = next(row for row in inventory["files"] if row["path"] == note)
        self.assertEqual(research["owners"], [owner])

        other = tool["_bootstrap_data"](self.root, "2026-12-03", "gpt")
        self.assertNotIn(owner, [row["id"] for row in other["owners"]])

    def test_four_last_things_shared_owner_serves_each_provider(self) -> None:
        # Each provider keeps its own series format under its own tree; the
        # owner is materialized per provider and never crosses providers.
        tool = runpy.run_path(str(TOOL))
        document = "articles/faith/four-last-things-01-death"
        shared = "articles/faith/four-last-things-shared/format.tex"
        owner = "owner.articles.faith.four-last-things"
        for provider in ("gpt", "claude"):
            self.write(f"src/{provider}/{document}/main.tex", "Essay\n")
            self.write(f"src/{provider}/{shared}", "Series format\n")

        for provider in ("gpt", "claude"):
            inventory = tool["_bootstrap_data"](self.root, "2026-10-16", provider)
            self.assertIn(owner, [row["id"] for row in inventory["owners"]])
            shared_row = next(
                row for row in inventory["files"] if row["path"] == f"src/{provider}/{shared}"
            )
            self.assertEqual(shared_row["owners"], [owner])
            owner_row = next(row for row in inventory["owners"] if row["id"] == owner)
            self.assertEqual(
                owner_row["roots"], [f"src/{provider}/articles/faith/four-last-things-shared"]
            )
            row = next(row for row in inventory["documents"] if row["id"] == document)
            self.assertIn({"id": owner, "relationship": "render-import"}, row["record_owners"])

    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self.write("src/gpt/articles/faith/demo/main.tex", "Demo\n")
        self.write(
            "src/gpt/articles/faith/demo/research/source-audit.md",
            "# Legacy audit\n\nA source record.\n",
        )
        self.inventory = Path("src/sources/inventories/publications-v1.toml")
        self.review = Path(
            "src/sources/inventories/classification-review-v1.toml"
        )

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def write(self, relative: str, content: str) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def run_tool(
        self,
        *arguments: str,
        env: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(TOOL), "--root", str(self.root), *arguments],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
            env=env if env is not None else {**os.environ},
        )

    def bootstrap(self) -> None:
        result = self.run_tool(
            "bootstrap", self.inventory.as_posix(), "--audited-on", "2026-07-22"
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def bootstrap_and_classify(
        self,
        categories: list[str] | None = None,
    ) -> None:
        self.bootstrap()
        self.write_review(
            ["articles/faith/demo"],
            {"articles/faith/demo": categories or ["secondary"]},
        )
        result = self.run_tool(
            "classify",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def write_review(
        self,
        documents: list[str],
        categories: dict[str, list[str]] | None = None,
    ) -> None:
        documents = sorted(documents)
        categories = categories or {
            document: ["magisterial", "patristic", "scholastic", "scripture", "secondary"]
            for document in documents
        }
        classifications = [
            {
                "document": document,
                "source_categories": sorted(categories[document]),
            }
            for document in documents
        ]
        snapshot = hashlib.sha256(
            "".join(f"{document}\n" for document in documents).encode("utf-8")
        ).hexdigest()
        classification_snapshot = hashlib.sha256(
            json.dumps(
                classifications,
                ensure_ascii=False,
                sort_keys=True,
                separators=(",", ":"),
            ).encode("utf-8")
        ).hexdigest()
        rows = []
        for classification in classifications:
            quoted_categories = ", ".join(
                f'"{category}"'
                for category in classification["source_categories"]
            )
            rows.extend(
                [
                    "",
                    "[[classifications]]",
                    f'document = "{classification["document"]}"',
                    f"source_categories = [{quoted_categories}]",
                ]
            )
        self.write(
            self.review.as_posix(),
            "\n".join(
                [
                    "classification_schema = 1",
                    'record_type = "publication-source-classification-review"',
                    'audited_on = "2026-07-22"',
                    f'publication_snapshot = "sha256:{snapshot}"',
                    f'classification_snapshot = "sha256:{classification_snapshot}"',
                    *rows,
                    "",
                ]
            ),
        )

    def resnapshot_inventory(self, text: str) -> str:
        data = tomllib.loads(text)
        payload = {
            "documents": data["documents"],
            "owners": data["owners"],
            "files": data["files"],
        }
        snapshot = hashlib.sha256(
            json.dumps(
                payload,
                ensure_ascii=False,
                sort_keys=True,
                separators=(",", ":"),
            ).encode("utf-8")
        ).hexdigest()
        return text.replace(data["snapshot"], f"sha256:{snapshot}", 1)

    def test_bootstrap_and_check_minimal_inventory(self) -> None:
        self.bootstrap()
        first = self.run_tool("check", self.inventory.as_posix())
        second = self.run_tool("check", self.inventory.as_posix())

        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(first.stdout, second.stdout)
        self.assertEqual(
            first.stdout,
            "source-inventory valid: publications=1 source_surface_files=2 owners=0\n",
        )

    def test_classify_records_reviewed_strata_and_replays(self) -> None:
        self.bootstrap()
        self.write_review(
            ["articles/faith/demo"],
            {"articles/faith/demo": ["secondary"]},
        )
        classified = self.run_tool(
            "classify",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )

        self.assertEqual(classified.returncode, 0, classified.stderr)
        text = (self.root / self.inventory).read_text(encoding="utf-8")
        self.assertIn('inventory_state = "sources-categorized"', text)
        self.assertIn('source_categories = ["secondary"]', text)
        self.assertNotIn('"magisterial"', text)
        self.assertEqual(
            self.run_tool("check", self.inventory.as_posix()).returncode,
            0,
        )

    def test_classification_bootstrap_requires_semantic_review(self) -> None:
        generated = self.run_tool(
            "bootstrap-classification-review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-22",
        )
        self.assertEqual(generated.returncode, 0, generated.stderr)
        review = tomllib.loads(
            (self.root / self.review).read_text(encoding="utf-8")
        )
        self.assertEqual(
            review["classifications"],
            [
                {
                    "document": "articles/faith/demo",
                    "source_categories": ["unresolved"],
                }
            ],
        )
        self.bootstrap()
        classified = self.run_tool(
            "classify",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )
        self.assertEqual(classified.returncode, 1)
        self.assertIn("source_categories must be resolved", classified.stderr)

    def test_classification_refresh_preserves_reviewed_rows(self) -> None:
        self.write_review(
            ["articles/faith/demo"],
            {"articles/faith/demo": ["secondary"]},
        )
        self.write("src/gpt/articles/faith/future-study/main.tex", "Future\n")

        refreshed = self.run_tool(
            "bootstrap-classification-review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-23",
        )

        self.assertEqual(refreshed.returncode, 0, refreshed.stderr)
        review = tomllib.loads(
            (self.root / self.review).read_text(encoding="utf-8")
        )
        self.assertEqual(review["audited_on"], "2026-07-23")
        self.assertEqual(
            review["classifications"],
            [
                {
                    "document": "articles/faith/demo",
                    "source_categories": ["secondary"],
                },
                {
                    "document": "articles/faith/future-study",
                    "source_categories": ["unresolved"],
                },
            ],
        )

    def test_refresh_registers_a_new_binding_file(self) -> None:
        self.bootstrap_and_classify()
        binding = self.write(
            "src/gpt/articles/faith/demo/source-bindings.toml",
            "schema = 1\n",
        )

        refreshed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-23",
        )

        self.assertEqual(refreshed.returncode, 0, refreshed.stderr)
        inventory = tomllib.loads(
            (self.root / self.inventory).read_text(encoding="utf-8")
        )
        binding_rows = [
            row for row in inventory["files"] if row["path"].endswith("source-bindings.toml")
        ]
        self.assertEqual(
            binding_rows,
            [
                {
                    "path": "src/gpt/articles/faith/demo/source-bindings.toml",
                    "sha256": hashlib.sha256(binding.read_bytes()).hexdigest(),
                    "kind": "source-binding",
                    "owners": ["articles/faith/demo"],
                }
            ],
        )
        self.assertEqual(
            self.run_tool(
                "check",
                self.inventory.as_posix(),
                "--review",
                self.review.as_posix(),
            ).returncode,
            0,
        )

    def test_refresh_preserves_later_state_and_reviewed_categories(self) -> None:
        categories = ["magisterial", "secondary"]
        self.bootstrap_and_classify(categories)
        inventory_path = self.root / self.inventory
        text = inventory_path.read_text(encoding="utf-8").replace(
            'inventory_state = "sources-categorized"',
            'inventory_state = "partially-migrated"',
            1,
        )
        inventory_path.write_text(self.resnapshot_inventory(text), encoding="utf-8")
        self.write(
            "src/gpt/articles/faith/demo/research/source-audit.md",
            "# Revised legacy audit\n",
        )

        refreshed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-23",
        )

        self.assertEqual(refreshed.returncode, 0, refreshed.stderr)
        inventory = tomllib.loads(inventory_path.read_text(encoding="utf-8"))
        document = inventory["documents"][0]
        self.assertEqual(document["inventory_state"], "partially-migrated")
        self.assertEqual(document["source_categories"], categories)
        review = tomllib.loads(
            (self.root / self.review).read_text(encoding="utf-8")
        )
        self.assertEqual(review["classifications"][0]["source_categories"], categories)

    def test_refresh_preserves_the_semantic_review_audit_date(self) -> None:
        self.bootstrap_and_classify()
        self.write(
            "src/gpt/articles/faith/demo/source-bindings.toml",
            "schema = 1\n",
        )

        refreshed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-23",
        )

        self.assertEqual(refreshed.returncode, 0, refreshed.stderr)
        inventory = tomllib.loads(
            (self.root / self.inventory).read_text(encoding="utf-8")
        )
        review = tomllib.loads(
            (self.root / self.review).read_text(encoding="utf-8")
        )
        self.assertEqual(inventory["audited_on"], "2026-07-23")
        self.assertEqual(review["audited_on"], "2026-07-22")

    def test_refresh_rejects_a_backward_inventory_audit_date(self) -> None:
        self.bootstrap_and_classify()
        self.write(
            "src/gpt/articles/faith/demo/source-bindings.toml",
            "schema = 1\n",
        )
        inventory_path = self.root / self.inventory
        review_path = self.root / self.review
        inventory_before = inventory_path.read_bytes()
        review_before = review_path.read_bytes()

        refreshed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-21",
        )

        self.assertEqual(refreshed.returncode, 1)
        self.assertIn("is earlier than prior inventory audited_on", refreshed.stderr)
        self.assertEqual(inventory_path.read_bytes(), inventory_before)
        self.assertEqual(review_path.read_bytes(), review_before)

    def test_refresh_adds_new_publication_as_unresolved_until_reviewed(self) -> None:
        self.bootstrap_and_classify()
        self.write("src/gpt/theology/new/main.tex", "New\n")
        self.write("src/gpt/theology/new/research/scope.md", "# Scope\n")

        refreshed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-23",
        )

        self.assertEqual(refreshed.returncode, 0, refreshed.stderr)
        inventory = tomllib.loads(
            (self.root / self.inventory).read_text(encoding="utf-8")
        )
        new_document = next(
            document
            for document in inventory["documents"]
            if document["id"] == "theology/new"
        )
        self.assertEqual(new_document["inventory_state"], "records-enumerated")
        self.assertEqual(new_document["source_categories"], ["unresolved"])
        review = tomllib.loads(
            (self.root / self.review).read_text(encoding="utf-8")
        )
        new_review = next(
            row
            for row in review["classifications"]
            if row["document"] == "theology/new"
        )
        self.assertEqual(new_review["source_categories"], ["unresolved"])
        checked = self.run_tool(
            "check",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )
        self.assertEqual(checked.returncode, 1)
        self.assertIn("source_categories must be resolved", checked.stderr)

        replayed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-23",
        )
        self.assertEqual(replayed.returncode, 0, replayed.stderr)
        self.assertEqual(
            self.run_tool(
                "check",
                self.inventory.as_posix(),
                "--review",
                self.review.as_posix(),
            ).returncode,
            1,
        )

        self.write_review(
            ["articles/faith/demo", "theology/new"],
            {
                "articles/faith/demo": ["secondary"],
                "theology/new": ["scripture"],
            },
        )
        classified = self.run_tool(
            "classify",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )
        self.assertEqual(classified.returncode, 0, classified.stderr)
        self.assertEqual(
            self.run_tool(
                "check",
                self.inventory.as_posix(),
                "--review",
                self.review.as_posix(),
            ).returncode,
            0,
        )

    def test_refresh_rejects_a_tampered_prior_snapshot_without_writing(self) -> None:
        self.bootstrap_and_classify()
        inventory_path = self.root / self.inventory
        inventory_path.write_text(
            inventory_path.read_text(encoding="utf-8").replace(
                "sha256:",
                "sha256:0",
                1,
            ),
            encoding="utf-8",
        )
        self.write(
            "src/gpt/articles/faith/demo/source-bindings.toml",
            "schema = 1\n",
        )
        inventory_before = inventory_path.read_bytes()
        review_path = self.root / self.review
        review_before = review_path.read_bytes()

        refreshed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-23",
        )

        self.assertEqual(refreshed.returncode, 1)
        self.assertIn("snapshot is stale", refreshed.stderr)
        self.assertEqual(inventory_path.read_bytes(), inventory_before)
        self.assertEqual(review_path.read_bytes(), review_before)

    def test_refresh_rejects_categories_diverging_from_the_review(self) -> None:
        self.bootstrap_and_classify()
        inventory_path = self.root / self.inventory
        text = inventory_path.read_text(encoding="utf-8").replace(
            'source_categories = ["secondary"]',
            'source_categories = ["scripture"]',
            1,
        )
        inventory_path.write_text(self.resnapshot_inventory(text), encoding="utf-8")
        inventory_before = inventory_path.read_bytes()
        review_path = self.root / self.review
        review_before = review_path.read_bytes()

        refreshed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-23",
        )

        self.assertEqual(refreshed.returncode, 1)
        self.assertIn("inventory categories diverge", refreshed.stderr)
        self.assertEqual(inventory_path.read_bytes(), inventory_before)
        self.assertEqual(review_path.read_bytes(), review_before)

    def test_refresh_repairs_a_review_first_interruption(self) -> None:
        self.bootstrap_and_classify()
        self.write("src/gpt/theology/new/main.tex", "New\n")
        self.write("src/gpt/theology/new/research/scope.md", "# Scope\n")
        self.write_review(
            ["articles/faith/demo", "theology/new"],
            {
                "articles/faith/demo": ["secondary"],
                "theology/new": ["unresolved"],
            },
        )

        refreshed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-23",
        )

        self.assertEqual(refreshed.returncode, 0, refreshed.stderr)
        inventory = tomllib.loads(
            (self.root / self.inventory).read_text(encoding="utf-8")
        )
        self.assertEqual(inventory["publication_count"], 2)
        new_document = next(
            document
            for document in inventory["documents"]
            if document["id"] == "theology/new"
        )
        self.assertEqual(new_document["inventory_state"], "records-enumerated")
        self.assertEqual(new_document["source_categories"], ["unresolved"])

    def test_refresh_rejects_an_audit_date_before_the_review(self) -> None:
        self.bootstrap_and_classify()
        review_path = self.root / self.review
        review_path.write_text(
            review_path.read_text(encoding="utf-8").replace(
                'audited_on = "2026-07-22"',
                'audited_on = "2026-07-24"',
                1,
            ),
            encoding="utf-8",
        )
        inventory_before = (self.root / self.inventory).read_bytes()
        review_before = review_path.read_bytes()

        refreshed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-23",
        )

        self.assertEqual(refreshed.returncode, 1)
        self.assertIn("earlier than classification review audited_on", refreshed.stderr)
        self.assertEqual((self.root / self.inventory).read_bytes(), inventory_before)
        self.assertEqual(review_path.read_bytes(), review_before)

    def test_refresh_pair_rolls_back_when_the_second_replace_fails(self) -> None:
        self.bootstrap_and_classify()
        inventory_path = self.root / self.inventory
        review_path = self.root / self.review
        inventory_before = inventory_path.read_bytes()
        review_before = review_path.read_bytes()
        namespace = runpy.run_path(str(TOOL), run_name="source_inventory_test")
        real_replace = os.replace
        calls = 0

        def fail_second_replace(source: Path, target: Path) -> None:
            nonlocal calls
            calls += 1
            if calls == 2:
                raise OSError("injected second replace failure")
            real_replace(source, target)

        with mock.patch.object(
            namespace["os"],
            "replace",
            side_effect=fail_second_replace,
        ):
            with self.assertRaisesRegex(OSError, "injected second replace failure"):
                namespace["_replace_refresh_pair"](
                    inventory_path,
                    inventory_before.decode("utf-8") + "# new inventory\n",
                    review_path,
                    review_before.decode("utf-8") + "# new review\n",
                )

        self.assertEqual(inventory_path.read_bytes(), inventory_before)
        self.assertEqual(review_path.read_bytes(), review_before)

    def test_classify_fails_closed_for_an_unreviewed_collection(self) -> None:
        self.write("src/gpt/articles/faith/future-study/main.tex", "Demo\n")
        self.bootstrap()
        self.write_review(["articles/faith/demo"])
        before = (self.root / self.inventory).read_bytes()

        classified = self.run_tool(
            "classify",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )

        self.assertEqual(classified.returncode, 1)
        self.assertIn("publications lack classification review", classified.stderr)
        self.assertEqual((self.root / self.inventory).read_bytes(), before)

    def test_classify_rejects_a_stale_category_snapshot(self) -> None:
        self.bootstrap()
        self.write_review(["articles/faith/demo"])
        path = self.root / self.review
        path.write_text(
            path.read_text(encoding="utf-8").replace(
                '"magisterial", ', "", 1
            ),
            encoding="utf-8",
        )
        before = (self.root / self.inventory).read_bytes()

        classified = self.run_tool(
            "classify",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )

        self.assertEqual(classified.returncode, 1)
        self.assertIn("classification_snapshot is stale", classified.stderr)
        self.assertEqual((self.root / self.inventory).read_bytes(), before)

    def test_check_rejects_inventory_categories_diverging_from_review(self) -> None:
        self.bootstrap()
        self.write_review(["articles/faith/demo"])
        classified = self.run_tool(
            "classify",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )
        self.assertEqual(classified.returncode, 0, classified.stderr)
        path = self.root / self.inventory
        text = path.read_text(encoding="utf-8").replace(
            '"magisterial", ', "", 1
        )
        path.write_text(self.resnapshot_inventory(text), encoding="utf-8")

        checked = self.run_tool(
            "check",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )

        self.assertEqual(checked.returncode, 1)
        self.assertIn("inventory categories diverge", checked.stderr)

    def test_classify_preserves_later_migration_state(self) -> None:
        self.bootstrap()
        self.write_review(["articles/faith/demo"])
        first = self.run_tool(
            "classify",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )
        self.assertEqual(first.returncode, 0, first.stderr)
        path = self.root / self.inventory
        text = path.read_text(encoding="utf-8").replace(
            'inventory_state = "sources-categorized"',
            'inventory_state = "partially-migrated"',
            1,
        )
        path.write_text(self.resnapshot_inventory(text), encoding="utf-8")

        second = self.run_tool(
            "classify",
            self.inventory.as_posix(),
            "--review",
            self.review.as_posix(),
        )

        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertIn(
            'inventory_state = "partially-migrated"',
            path.read_text(encoding="utf-8"),
        )

    def test_check_rejects_missing_publication_and_source_file(self) -> None:
        self.bootstrap()
        self.write("src/gpt/theology/new/main.tex", "New\n")
        self.write("src/gpt/theology/new/research/scope.md", "# Scope\n")

        result = self.run_tool("check", self.inventory.as_posix())

        self.assertEqual(result.returncode, 1)
        self.assertIn("publications missing from inventory: theology/new", result.stderr)
        self.assertIn("source-bearing files missing from inventory", result.stderr)

    def test_check_rejects_stale_file_hash(self) -> None:
        self.bootstrap()
        self.write(
            "src/gpt/articles/faith/demo/research/source-audit.md",
            "# Changed legacy audit\n",
        )

        result = self.run_tool("check", self.inventory.as_posix())

        self.assertEqual(result.returncode, 1)
        self.assertIn("sha256 is stale", result.stderr)

    def test_check_rejects_changed_inheritance_rule(self) -> None:
        self.bootstrap()
        path = self.root / self.inventory
        text = path.read_text(encoding="utf-8")
        path.write_text(
            text.replace('source_mode = "local"', 'source_mode = "inherited"', 1),
            encoding="utf-8",
        )

        result = self.run_tool("check", self.inventory.as_posix())

        self.assertEqual(result.returncode, 1)
        self.assertIn("source_mode does not match explicit ownership rules", result.stderr)

    def test_check_reports_native_toml_types_without_crashing(self) -> None:
        self.bootstrap()
        path = self.root / self.inventory
        text = path.read_text(encoding="utf-8")
        path.write_text(
            text.replace('source_mode = "local"', "source_mode = 2026-07-22", 1),
            encoding="utf-8",
        )

        result = self.run_tool("check", self.inventory.as_posix())

        self.assertEqual(result.returncode, 1)
        self.assertIn("source_mode is invalid", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_bootstrap_rejects_source_file_without_explicit_owner(self) -> None:
        self.write("src/gpt/unowned/shared/source-notes.tex", "Notes\n")

        result = self.run_tool(
            "bootstrap", self.inventory.as_posix(), "--audited-on", "2026-07-22"
        )

        self.assertEqual(result.returncode, 1)
        self.assertIn("source-bearing file has no explicit owner", result.stderr)
        self.assertFalse((self.root / self.inventory).exists())

    def test_bootstrap_and_check_support_a_second_provider_tree(self) -> None:
        self.write("src/claude/articles/faith/demo/main.tex", "Demo\n")
        self.write(
            "src/claude/articles/faith/demo/research/source-audit.md",
            "# Legacy audit\n",
        )
        claude_inventory = Path(
            "src/sources/inventories/claude-publications-v1.toml"
        )

        result = self.run_tool(
            "bootstrap",
            claude_inventory.as_posix(),
            "--audited-on",
            "2026-07-22",
            "--provider",
            "claude",
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        inventory = tomllib.loads(
            (self.root / claude_inventory).read_text(encoding="utf-8")
        )
        self.assertEqual(inventory["provider"], "claude")
        self.assertEqual(inventory["discovery_rule"], "src/claude/**/main.tex")
        self.assertEqual(
            inventory["documents"][0]["main"],
            "src/claude/articles/faith/demo/main.tex",
        )
        self.assertEqual(
            [row["path"] for row in inventory["files"]],
            [
                "src/claude/articles/faith/demo/main.tex",
                "src/claude/articles/faith/demo/research/source-audit.md",
            ],
        )
        checked = self.run_tool("check", claude_inventory.as_posix())
        self.assertEqual(checked.returncode, 0, checked.stderr)

    def test_environment_variable_selects_the_bootstrap_provider(self) -> None:
        self.write("src/claude/articles/faith/demo/main.tex", "Demo\n")
        claude_inventory = Path(
            "src/sources/inventories/claude-publications-v1.toml"
        )

        result = self.run_tool(
            "bootstrap",
            claude_inventory.as_posix(),
            "--audited-on",
            "2026-07-22",
            env={**os.environ, "PROVIDER": "claude"},
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        inventory = tomllib.loads(
            (self.root / claude_inventory).read_text(encoding="utf-8")
        )
        self.assertEqual(inventory["provider"], "claude")

    def test_bootstrap_rejects_a_provider_outside_the_allowlist(self) -> None:
        result = self.run_tool(
            "bootstrap",
            self.inventory.as_posix(),
            "--audited-on",
            "2026-07-22",
            "--provider",
            "unknown",
        )

        self.assertEqual(result.returncode, 2)
        self.assertIn("--provider must be one of", result.stderr)
        self.assertFalse((self.root / self.inventory).exists())

    def test_check_rejects_a_provider_outside_the_allowlist(self) -> None:
        self.bootstrap()
        path = self.root / self.inventory
        path.write_text(
            path.read_text(encoding="utf-8").replace(
                'provider = "gpt"', 'provider = "unknown"', 1
            ),
            encoding="utf-8",
        )

        result = self.run_tool("check", self.inventory.as_posix())

        self.assertEqual(result.returncode, 1)
        self.assertIn("provider must be one of: claude, gemini, gpt", result.stderr)

    def test_bootstrap_and_check_support_gemini_and_postconciliar_dictionary_owner(self) -> None:
        family = (
            "liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/"
            "reference/roman-sanctuary-dictionary"
        )
        document = f"{family}/comprehensive"
        self.write(f"src/gemini/{document}/main.tex", "Comprehensive\n")
        shared_obj = self.write(
            f"src/gemini/{family}/shared/objects/01-sanctuary-furnishings/pc-obj-altar.toml",
            'id = "pc-obj-altar"\n',
        )
        manifest = self.write(
            f"src/gemini/{family}/research/artwork-manifest.toml",
            "schema_version = 1\n",
        )
        gemini_inventory = Path("src/sources/inventories/gemini-publications-v1.toml")

        result = self.run_tool(
            "bootstrap",
            gemini_inventory.as_posix(),
            "--audited-on",
            "2026-11-27",
            "--provider",
            "gemini",
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        inventory = tomllib.loads(
            (self.root / gemini_inventory).read_text(encoding="utf-8")
        )
        self.assertEqual(inventory["provider"], "gemini")
        self.assertEqual(inventory["discovery_rule"], "src/gemini/**/main.tex")
        owner_id = (
            "owner.liturgy.roman-rite.postconciliar."
            "2008-latin-2011-us-english.roman-sanctuary-dictionary"
        )
        self.assertIn(owner_id, [owner["id"] for owner in inventory["owners"]])
        for shared_path in (shared_obj, manifest):
            row = next(
                item
                for item in inventory["files"]
                if item["path"] == shared_path.relative_to(self.root).as_posix()
            )
            self.assertEqual(row["owners"], [owner_id])
        document_row = next(
            item for item in inventory["documents"] if item["id"] == document
        )
        self.assertIn(
            {"id": owner_id, "relationship": "source-owner"},
            document_row["record_owners"],
        )
        checked = self.run_tool("check", gemini_inventory.as_posix())
        self.assertEqual(checked.returncode, 0, checked.stderr)

    def test_check_derives_consistency_from_the_declared_provider(self) -> None:
        self.bootstrap()
        path = self.root / self.inventory
        path.write_text(
            path.read_text(encoding="utf-8").replace(
                'provider = "gpt"', 'provider = "claude"', 1
            ),
            encoding="utf-8",
        )

        result = self.run_tool("check", self.inventory.as_posix())

        self.assertEqual(result.returncode, 1)
        self.assertIn("discovery_rule is not canonical", result.stderr)
        self.assertIn("path must be below src/claude", result.stderr)

    def test_bootstrap_declares_the_common_typesetting_owner(self) -> None:
        self.write("src/common/preamble.tex", "% shared preamble\n")

        self.bootstrap()

        inventory = tomllib.loads(
            (self.root / self.inventory).read_text(encoding="utf-8")
        )
        owner = next(
            row
            for row in inventory["owners"]
            if row["id"] == "owner.typesetting.common"
        )
        self.assertEqual(owner["kind"], "shared-typesetting-owner")
        self.assertEqual(owner["roots"], ["src/common"])
        self.assertNotIn(
            "src/common/preamble.tex",
            [row["path"] for row in inventory["files"]],
        )
        checked = self.run_tool("check", self.inventory.as_posix())
        self.assertEqual(checked.returncode, 0, checked.stderr)

    def test_bootstrap_owns_shared_altar_server_training_sources(self) -> None:
        document = (
            "liturgy/roman-rite/1962/reference/altar-server-guides/01-low-mass"
        )
        self.write(f"src/gpt/{document}/main.tex", "Low Mass\n")
        shared = self.write(
            "src/gpt/liturgy/roman-rite/1962/reference/"
            "altar-server-guides/shared/response-reference.tex",
            "Responses\n",
        )

        self.bootstrap()

        inventory = tomllib.loads(
            (self.root / self.inventory).read_text(encoding="utf-8")
        )
        owner_id = "owner.liturgy.roman-rite.1962.altar-server-guides"
        self.assertIn(owner_id, [owner["id"] for owner in inventory["owners"]])
        shared_row = next(
            row
            for row in inventory["files"]
            if row["path"] == shared.relative_to(self.root).as_posix()
        )
        self.assertEqual(shared_row["owners"], [owner_id])
        document_row = next(
            row for row in inventory["documents"] if row["id"] == document
        )
        self.assertIn(
            {"id": owner_id, "relationship": "source-owner"},
            document_row["record_owners"],
        )

    def test_research_only_leaf_status_materializes_owner_and_graduates_on_refresh(self) -> None:
        leaf = "liturgy/roman-rite/1962/propers/temporal/99-draft"
        owner_id = f"owner.research.{leaf.replace('/', '.')}"
        status = self.write(
            f"src/gpt/{leaf}/research/status.toml",
            f'schema = 1\nrecord_type = "leaf-status"\ndocument = "{leaf}"\nstage = "research-only"\n',
        )
        scope = self.write(f"src/gpt/{leaf}/research/scope.md", "# Draft scope\n")
        bindings = self.write(
            f"src/gpt/{leaf}/research/source-bindings.toml",
            f'schema = 1\nrecord_type = "bindings"\ndocument = "{leaf}"\nbindings = []\n',
        )

        self.bootstrap()
        review_boot = self.run_tool(
            "bootstrap-classification-review",
            self.review.as_posix(),
            "--audited-on",
            "2026-07-31",
        )
        self.assertEqual(review_boot.returncode, 0, review_boot.stderr)
        checked = self.run_tool("check", self.inventory.as_posix())
        self.assertEqual(checked.returncode, 0, checked.stderr)

        inventory = tomllib.loads(
            (self.root / self.inventory).read_text(encoding="utf-8")
        )
        self.assertNotIn(leaf, [row["id"] for row in inventory["documents"]])
        owner_row = next(row for row in inventory["owners"] if row["id"] == owner_id)
        self.assertEqual(owner_row["kind"], "research-only-leaf")
        self.assertEqual(owner_row["roots"], [f"src/gpt/{leaf}"])
        file_owners = {row["path"]: row["owners"] for row in inventory["files"]}
        for path in (status, scope, bindings):
            self.assertEqual(file_owners[path.relative_to(self.root).as_posix()], [owner_id])

        # Graduate the leaf to a full publication and verify refresh retires the research-only owner.
        status.unlink()
        self.write(f"src/gpt/{leaf}/main.tex", "% Graduated draft.\n")
        refreshed = self.run_tool(
            "refresh",
            self.inventory.as_posix(),
            "--audited-on",
            "2026-12-22",
        )
        self.assertEqual(refreshed.returncode, 0, refreshed.stderr)
        checked_after = self.run_tool("check", self.inventory.as_posix())
        self.assertEqual(checked_after.returncode, 0, checked_after.stderr)

        after = tomllib.loads(
            (self.root / self.inventory).read_text(encoding="utf-8")
        )
        self.assertNotIn(owner_id, [row["id"] for row in after["owners"]])
        self.assertIn(leaf, [row["id"] for row in after["documents"]])
        after_owners = {row["path"]: row["owners"] for row in after["files"]}
        self.assertEqual(after_owners[scope.relative_to(self.root).as_posix()], [leaf])


if __name__ == "__main__":
    unittest.main()
