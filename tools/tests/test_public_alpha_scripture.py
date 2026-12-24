"""Public Catena Scripture dependencies follow the edition the reader selects."""

from __future__ import annotations

from contextlib import ExitStack
import hashlib
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock

try:
    from .test_public_alpha_quarantine import install_test_quarantine
except ImportError:
    from test_public_alpha_quarantine import install_test_quarantine


REPOSITORY = Path(__file__).resolve().parents[2]


class PublicAlphaScriptureTest(unittest.TestCase):
    def setUp(self) -> None:
        scratch = Path(os.environ.get(
            "PUBLIC_ALPHA_SCRIPTURE_TEST_SCRATCH", ".scratch/tests/public-alpha-scripture"
        ))
        if not scratch.is_absolute():
            scratch = REPOSITORY / scratch
        scratch.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        loader = importlib.machinery.SourceFileLoader(
            "test_public_alpha_scripture_tool", str(REPOSITORY / "tools/public-alpha")
        )
        spec = importlib.util.spec_from_loader(loader.name, loader)
        self.assertIsNotNone(spec)
        self.tool = importlib.util.module_from_spec(spec)
        loader.exec_module(self.tool)
        self.tool.ROOT = self.root
        self.quarantined = "PROJECT-CREATED QUARANTINED SCRIPTURE TEST PAYLOAD"
        install_test_quarantine(self.tool, self.root, self.quarantined)
        for directory in self.tool.WEB_BROWSER_DIRECTORIES:
            self.write(f"src/web/browser/{directory}/fixture.css", b"/* fixture */\n")
        self.write_json("src/web/data/bibles.json", {"bibles": [
            {"id": "king-james-version", "numbering": "hebrew",
             "loci": "hebrew-unnumbered-titles"},
            {"id": "vulgate", "numbering": "vulgate"},
        ]})
        self.prefix = "src/web/data/structure/catena/"
        self.write_json(self.prefix + "index.json", {
            "scripture": "structure/catena/scripture/", "canon": [], "held": [], "chapter_digits": 3,
            **{name: {"schema": schema, "prefix": f"structure/catena/{folder}/", "suffix": ".json.gz"}
               for name, schema, folder in (
                   ("chapter_packs", "triptych-catena-chapter-packs/v1", "chapters"),
                   ("text_parts", "triptych-catena-text-parts/v1", "parts"))},
        })
        # The word index has its own tests; this fixture has no commentary to make one from.
        search = mock.patch.object(self.tool, "_verify_catena_search", return_value=[])
        search.start()
        self.addCleanup(search.stop)
        self.daniel = {
            "schema": "triptych-catena-scripture/v1", "token": "Dan",
            "chapters": {"13": {
                "token": "Dan", "numbering": "vulgate", "ref": "Daniel 13",
                "loci": {"vulgate": [{"chapter": 13}],
                         "hebrew-unnumbered-titles": [{"chapter": 13}]},
                "edition_loci": {"king-james-version": [
                    {"book": "Sus", "chapter": 1},
                    {"book": "Bel", "chapter": 1},
                ]},
                "unresolved": None,
            }},
        }
        self.write_json(self.prefix + "scripture/32-dan.json", self.daniel)
        self.write_json(self.prefix + "scripture/21-ps.json", {
            "schema": "triptych-catena-scripture/v1", "token": "Ps",
            "chapters": {"50": {
                "token": "Ps", "numbering": "vulgate", "ref": "Psalm 50",
                "loci": {"vulgate": [{"chapter": 50}],
                         "hebrew": [{"chapter": 50}],
                         "hebrew-unnumbered-titles": [{"chapter": 51}]},
                "unresolved": None,
            }},
        })
        for edition, chapters in {
            "king-james-version": (("Dan", 13), ("Sus", 1), ("Bel", 1), ("Ps", 50), ("Ps", 51)),
            "vulgate": (("Dan", 13), ("Ps", 50)),
        }.items():
            for token, chapter in chapters:
                self.write_json(f"src/sources/bibles/{edition}/chapters/{token}/{chapter}.json", {
                    "book": token, "chapter": chapter, "verses": {"1": "fixture"},
                })

    def write(self, relative: str, data: bytes) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def write_json(self, relative: str, data: object) -> Path:
        return self.write(relative, (json.dumps(data) + "\n").encode())

    def assemble(self) -> Path:
        output = self.root / "assembled"
        with mock.patch.object(self.tool, "web_browser_pages", return_value={}):
            self.tool.assemble_web_data(output, True, {})
        return output

    def test_book_projection_is_copied_bound_and_verified(self) -> None:
        relative = (self.tool.SITE_DATA_ROOT / "structure/catena/scripture/32-dan.json").as_posix()
        source = self.root / (self.prefix + "scripture/32-dan.json")
        self.assertEqual(self.tool.web_data_files()[relative], source)
        with ExitStack() as stack:
            for name, result in {
                "publication_map": {}, "included_publications": {},
                "included_document_pages": {}, "pictorial_gallery_source_paths": set(),
                "web_browser_pages": {},
            }.items():
                stack.enter_context(mock.patch.object(self.tool, name, return_value=result))
            stack.enter_context(mock.patch.object(self.tool, "SITE_SOURCE_PATHS", set()))
            self.assertIn(source.relative_to(self.root).as_posix(), self.tool.site_source_paths({}))
        output = self.assemble()
        self.assertEqual((output / relative).read_bytes(), source.read_bytes())
        self.assertEqual(self.tool.verify_web_data(output), [])

    def drop_packed_chapter(self, output: Path, edition: str, token: str, chapter: int) -> None:
        import gzip
        pack_path = output / self.tool.bible_pack_path(edition, token, chapter)
        payload = json.loads(gzip.decompress(pack_path.read_bytes()).decode("utf-8"))
        payload["chapters"].pop(str(chapter), None)
        if not payload["chapters"]:
            pack_path.unlink()
        else:
            pack_path.write_bytes(gzip.compress(json.dumps(payload).encode("utf-8"), mtime=0))

    def test_a_pack_holds_ten_chapters_and_the_manifest_says_so(self) -> None:
        self.assertEqual(
            [self.tool.bible_pack_path("x", "Ps", chapter).rsplit("/", 1)[1] for chapter in (1, 10, 11, 150)],
            ["1.json.gz", "1.json.gz", "11.json.gz", "141.json.gz"],
        )
        output = self.assemble()
        manifest = output / self.tool.SITE_DATA_ROOT / "bibles.json"
        served = json.loads(manifest.read_text(encoding="utf-8"))
        self.assertEqual((served["chapter_pack_mode"], served["chapter_pack_size"]), ("chapter-group-gzip", 10))
        manifest.write_text(json.dumps({**served, "chapter_pack_size": 5}), encoding="utf-8")
        errors = self.tool.verify_web_data(output)
        self.assertTrue(any("another chapter pack size" in error for error in errors), errors)

    def test_a_changed_pack_is_refused(self) -> None:
        import gzip
        output = self.assemble()
        pack = output / self.tool.bible_pack_path("king-james-version", "Ps", 50)
        payload = json.loads(gzip.decompress(pack.read_bytes()))
        payload["chapters"]["50"]["verses"] = {"1": "changed"}
        pack.write_bytes(gzip.compress(json.dumps(payload).encode("utf-8"), mtime=0))
        errors = self.tool.verify_web_data(output)
        self.assertTrue(any("Ps/41.json.gz" in error and "do not match" in error for error in errors), errors)

    def test_missing_cross_book_native_chapters_are_rejected(self) -> None:
        output = self.assemble()
        for token in ("Sus", "Bel"):
            (output / self.tool.bible_pack_path("king-james-version", token, 1)).unlink()
        errors = self.tool.verify_web_data(output)
        self.assertTrue(any("Sus 1" in error and "Bel 1" in error for error in errors), errors)

    def test_an_edition_departure_does_not_require_its_unused_base_chapter(self) -> None:
        output = self.assemble()
        (output / self.tool.bible_pack_path("king-james-version", "Dan", 13)).unlink()
        self.assertEqual(self.tool.verify_web_data(output), [])

    def test_manifest_addressing_selects_the_untitled_hebrew_chapter(self) -> None:
        output = self.assemble()
        self.drop_packed_chapter(output, "king-james-version", "Ps", 50)
        errors = self.tool.verify_web_data(output)
        self.assertFalse(any("Ps 50" in error for error in errors), errors)
        self.drop_packed_chapter(output, "king-james-version", "Ps", 51)
        errors = self.tool.verify_web_data(output)
        self.assertTrue(any("Ps 51" in error for error in errors), errors)

    def test_refused_edition_does_not_fall_back_to_the_base_or_departure(self) -> None:
        self.daniel["chapters"]["13"]["refused"] = {
            "king-james-version": "The boundary is not established.",
        }
        self.write_json(self.prefix + "scripture/32-dan.json", self.daniel)
        output = self.assemble()
        for token, chapter in (("Dan", 13), ("Sus", 1), ("Bel", 1)):
            (output / self.tool.bible_pack_path("king-james-version", token, chapter)).unlink()
        self.assertEqual(self.tool.verify_web_data(output), [])

    def test_native_book_tokens_remain_safe(self) -> None:
        self.daniel["chapters"]["13"]["edition_loci"]["king-james-version"][0]["book"] = "../Sus"
        self.write_json(self.prefix + "scripture/32-dan.json", self.daniel)
        errors = self.tool.verify_web_data(self.assemble())
        self.assertTrue(any("unsafe book token" in error for error in errors), errors)

    def test_malformed_edition_maps_are_reported_as_invalid_structure(self) -> None:
        for field in ("refused", "edition_loci"):
            with self.subTest(field=field):
                citation = {"token": "Dan", "loci": {}, field: ["invalid"]}
                with self.assertRaisesRegex(self.tool.ReleaseError, "must be objects"):
                    self.tool.structure_loci(citation, {}, {"vulgate": "vulgate"})

    def test_legacy_manifest_and_numbering_collection_remain_supported(self) -> None:
        manifest = self.tool.parse_bible_manifest(
            self.root / "src/web/data/bibles.json", "fixture manifest",
        )
        self.assertEqual(manifest["vulgate"], "vulgate")
        found = {}
        self.tool.structure_loci({"token": "Ps", "loci": {
            "vulgate": [{"chapter": 50}],
        }}, found)
        self.assertEqual(found, {"vulgate": {("Ps", 50)}})

    def test_new_book_schema_does_not_bypass_the_quarantine_scan(self) -> None:
        self.daniel["chapters"]["13"]["ref"] = self.quarantined
        self.write_json(self.prefix + "scripture/32-dan.json", self.daniel)
        with self.assertRaisesRegex(self.tool.ReleaseError, "quarantined English body"):
            self.tool.web_data_files()

    def test_verify_links_validates_scripture_track_state_fragments(self) -> None:
        site = self.root / "site-check"
        (site / "scripture").mkdir(parents=True)
        (site / "reading-plans/narrative-spine-story-douay-rheims").mkdir(parents=True)
        (site / "browse/structure/readings").mkdir(parents=True)
        (site / "scripture/track.html").write_text("<html><body><main id='reading'></main></body></html>", encoding="utf-8")
        (site / "browse/structure/readings/narrative-spine.json").write_text(json.dumps({
            "tiers": {"landmarks": {}, "story": {}, "full-account": {}},
            "periods": [{"key": "early-world", "readings": [{"order": 1}]}],
        }), encoding="utf-8")
        (site / "browse/bibles.json").write_text(json.dumps({
            "bibles": [{"id": "douay-rheims"}],
        }), encoding="utf-8")
        part = site / "reading-plans/narrative-spine-story-douay-rheims/period-early-world.html"
        part.write_text(
            '<html><body>'
            '<a href="../../scripture/track.html#tier=story&amp;period=early-world&amp;bible=douay-rheims">OK</a>'
            '</body></html>',
            encoding="utf-8",
        )
        self.assertEqual(self.tool.verify_links(site), [])
        part.write_text(
            '<html><body>'
            '<a href="../../scripture/track.html#tier=story&amp;period=no-such&amp;bible=douay-rheims">Bad</a>'
            '<a href="../../scripture/track.html#tier=story&amp;period=early-world&amp;bible=nabre">Bad2</a>'
            '</body></html>',
            encoding="utf-8",
        )
        errors = self.tool.verify_links(site)
        self.assertEqual(len(errors), 2)
        self.assertTrue(all("missing fragment target" in err for err in errors))


if __name__ == "__main__":
    unittest.main()
