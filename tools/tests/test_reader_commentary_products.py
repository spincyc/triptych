"""Indexed reads retain the full producers' exact bytes and refusal semantics."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import subprocess
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _catena
from _corpus_index import CorpusIndex
import _reader_bibles
import _reader_commentary_products as reader

_DENSITY_ADAPTER = r"""
const fs = require('fs'), path = require('path');
const root = process.argv[1], input = JSON.parse(fs.readFileSync(0, 'utf8'));
globalThis.CatenaModel = require(path.join(root, 'src/web/browser/catena/catena-model.js'));
const loads = [];
class NotFound extends Error {}
globalThis.Triptych = {
  NotFound, languageName: (code) => code,
  loadBibles: async () => ({ok: true, bibles: input.editions}),
  loadJSON: async (where) => {
    loads.push(where);
    if (where === 'structure/catena/index.json') return input.index;
    if (where === 'structure/paragraphs/index.json') return {};
    if (Object.hasOwn(input.chapters, where)) return input.chapters[where];
    throw new NotFound(where);
  },
};
const adapter = require(path.join(root, 'scripts/lectern/adapters/catena.js'))({
  script() {}, read(where) {
    const token = where.slice('structure/catena/density/'.length, -5);
    return input.density ? input.density[token] : undefined;
  },
});
(async () => {
  const rows = {};
  for (const book of input.index.canon) rows[book.token] = await adapter.density(book.token);
  process.stdout.write(JSON.stringify({rows, loads}));
})().catch((error) => { console.error(error.message); process.exitCode = 1; });
"""


class CommentaryReaderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Currency is independently exercised by test_corpus_index. This suite
        # checks selected canonical byte reads against a local untracked index.
        from _corpus_index import ensure_current, index_root
        if (index_root(ROOT) / "corpus/index.json").is_file():
            cls.index = CorpusIndex(ROOT, _bind=False)
        else:
            cls.index = ensure_current(ROOT, readers=True, allow_dirty_documents=True)
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        try:
            import _product_data as fixtures
            cls.data_root = fixtures.browser_data_root(ROOT)
        except RuntimeError:
            cls.data_root = None

    def resolve(self, path):
        with patch.object(_catena, "load_sources", side_effect=AssertionError("whole source graph")), \
             patch.object(_catena, "_structure_files", side_effect=AssertionError("whole Catena")), \
             patch.object(_catena, "_paragraph_files", side_effect=AssertionError("all paragraphs")):
            return reader.resolve(path, ROOT, self.index)

    def assert_product(self, path, unaddressed=()):
        """The reader's answer is the published file, less the `unaddressed` keys.

        Those say where the site keeps its packed files; this reader opens none.
        """
        body = self.resolve(path)
        self.assertIsInstance(body, bytes, path)
        if self.data_root is not None:
            built = self.data_root / path
            if built.is_file():
                expected = built.read_bytes()
                if unaddressed:
                    published = json.loads(expected)
                    for key in unaddressed:
                        published.pop(key)  # a key that is no longer published fails here
                    expected = _catena._serialise(published).encode("utf-8")
                self.assertEqual(len(body), len(expected), path)
                self.assertEqual(hashlib.sha256(body).hexdigest(), hashlib.sha256(expected).hexdigest(), path)
        return json.loads(body)

    def _sample_passage_path(self, needle: str = "") -> str:
        edges = _catena.load_edges(ROOT)
        for row in edges["fragments"]:
            pid = row["passage_id"]
            if needle in pid:
                return f"structure/catena/text/{pid}.json"
        raise AssertionError(f"no catena fragment matching {needle!r}")

    def test_metadata_contains_addresses_and_counts_without_bodies(self):
        catalog = json.loads(self.index.read(reader.CATALOG_PATH))
        self.assertNotIn("absences", catalog["catena"])
        self.assertNotIn('"text"', json.dumps(catalog))
        self.assertNotIn('"basis"', json.dumps(catalog))
        bibles = _reader_bibles.metadata(self.index)
        for books in bibles["editions"].values():
            for chapters in books.values():
                for bounds in chapters.values():
                    self.assertTrue(all(type(value) is int for value in bounds))

    def test_catena_catalog_and_selected_chapters_match_published_bytes(self):
        self.assert_product("structure/catena/index.json", ("chapter_packs", "text_parts", "authors"))
        for folder, chapter in (("01-gen", 1), ("47-matt", 9), ("48-mark", 10), ("21-ps", 50)):
            path = f"structure/catena/{folder}/{chapter:03}.json"
            with self.subTest(path=path):
                self.assert_product(path)

    def test_disjoint_psalm_exposition_and_royal_promise_resolve_one_source(self):
        identifier = "passage.augustine.de-civitate-dei.dods-1871.17.9"
        expected = {("Ps", 88, 4, 88, 5), ("Ps", 88, 20, 88, 38), ("2Kings", 7, 14, 7, 15)}
        for path, token in [("21-ps/088", "Ps"), ("10-kings-2/007", "2Kings")]:
            spine = self.assert_product("structure/catena/" + path + ".json")
            row, = (row for row in spine["fragments"] if row["id"] == identifier)
            self.assertEqual(row["extent"]["token"], token)
            self.assertEqual(set(_catena.fragment_extents(row)), expected)
        body = self.assert_product(f"structure/catena/text/{identifier}.json")
        passage = self.index.record(identifier)
        source = body["source_record"]
        self.assertEqual(body["text"], passage["text"])
        self.assertEqual(source["edition_id"], passage["edition_id"])
        self.assertEqual(source["artifact_sha256"], passage["artifact_sha256"])
        self.assertEqual(source["physical_line_ranges"], passage["physical_line_ranges"])

    def test_selected_text_does_not_load_other_passage_bodies(self):
        path = self._sample_passage_path("origen")
        identifier = Path(path).stem
        selected_path = self.index.record_path(identifier)
        # A linked English version is opened to see that it is in English.
        linked = {self.index.record_path(link["passage_id"])
                  for row in _catena.load_edges(ROOT)["fragments"] if row["passage_id"] == identifier
                  for link in row.get("english_versions") or ()}
        reads = []
        original = self.index.read

        def selected(relative):
            reads.append(relative)
            if "/passages/" in relative and relative != selected_path and relative not in linked:
                raise AssertionError(f"unselected passage read: {relative}")
            return original(relative)

        with patch.object(self.index, "read", side_effect=selected):
            payload = self.assert_product(path)
        self.assertIn(selected_path, reads)
        self.assertEqual(payload["id"], identifier)
        self.assertIn("acknowledgement", payload)

    def test_source_failure_is_not_an_empty_text(self):
        path = self._sample_passage_path()
        selected_path = self.index.record_path(Path(path).stem)
        original = self.index.read

        def broken(relative):
            if relative == selected_path:
                raise ValueError("selected canonical source is corrupt")
            return original(relative)

        with patch.object(self.index, "read", side_effect=broken):
            with self.assertRaisesRegex(ValueError, "invalid source record|canonical source is corrupt"):
                self.resolve(path)

    def test_selected_text_retains_the_owning_rights_gate(self):
        path = self._sample_passage_path()
        original = self.index.record

        def restricted(identifier):
            row = original(identifier)
            if self.index.record_kind(identifier) == "artifact":
                return {**row, "rights_status": "restricted", "license": ""}
            return row

        with patch.object(self.index, "record", side_effect=restricted):
            with self.assertRaisesRegex(_catena.CatenaError, "may not be published"):
                self.resolve(path)

    def test_selected_scripture_retains_numbering_and_refusals(self):
        psalms = self.assert_product("structure/catena/scripture/21-ps.json")
        self.assertEqual(psalms["chapters"]["50"]["loci"]["hebrew-unnumbered-titles"][0]["chapter"], 51)
        self.assert_product("structure/catena/scripture/32-dan.json")

    def test_paragraphs_retain_printed_and_projected_distinction(self):
        self.assert_product("structure/paragraphs/index.json", ("pack_mode", "pack_prefix", "pack_suffix"))
        kjv = self.assert_product("structure/paragraphs/king-james-version/01-gen/001.json")
        self.assertIn("printed", kjv["breaks"].values())
        self.assertIn("projected", kjv["breaks"].values())
        self.assert_product("structure/paragraphs/clementine-vulgate/01-gen/001.json")

    def test_reading_plan_matches_the_existing_producer(self):
        self.assert_product("structure/readings/narrative-spine.json")

    def test_unowned_and_absent_products_are_absent(self):
        for path in ("structure/catena/text/not-held.json", "structure/catena/01-gen/999.json",
                     "structure/catena/scripture/not-a-book.json",
                     "structure/readings/not-a-plan.json",
                     "structure/paragraphs/not-an-edition/01-gen/001.json",
                     "structure/paragraphs/clementine-vulgate/01-gen/999.json"):
            with self.subTest(path=path):
                self.assertIsNone(self.resolve(path))

    def test_lazy_bible_uses_the_owners_open_bounds(self):
        with self.index.verified_reads(), _reader_bibles.bible_context(ROOT, self.index) as selected:
            bible = selected("clementine-vulgate")
            self.assertEqual(bible.open_bounds[("Ps", 147)], (12, 20))
            text, problem = bible.passage("Ps", [{"begin": {"chapter": 147}, "end": {"chapter": 147}}])
            self.assertFalse(problem)
            self.assertIn("Lauda", text)
            self.assertEqual(set(bible.verses.loaded), {("Ps", 147)})

    def density_fixture(self):
        catalog = json.loads(self.index.read(reader.CATALOG_PATH))["catena"]
        catalog["canon"] = [book for book in catalog["canon"] if book["token"] in {"Gen", "Ex", "Ps"}]
        paths = ("structure/catena/01-gen/001.json", "structure/catena/01-gen/002.json",
                 "structure/catena/02-ex/003.json", "structure/catena/21-ps/002.json")
        chapters = {path: json.loads(self.resolve(path)) for path in paths}
        from _reader_products import MANIFESTS
        editions = json.loads(self.index.read(MANIFESTS))["bibles.json"]["bibles"]
        # No chapter is left without a record or with leads alone, and none that
        # an edition cannot place. The adapter still tells all three apart, so
        # three chapters stand for them.
        exodus = next(row for row in catalog["held"] if row["token"] == "Ex")
        exodus["present"].remove(40)
        chapters["structure/catena/02-ex/003.json"]["fragments"] = []
        chapters["structure/catena/21-ps/002.json"]["refusals"] = {editions[0]["id"]: [
            {"chapter": 2, "verse": None, "kind": "displaced", "note": "The verses are divided differently."}]}
        return {"index": catalog, "chapters": chapters, "editions": editions}

    def adapter_density(self, fixture):
        result = subprocess.run(["node", "-e", _DENSITY_ADAPTER, str(ROOT)],
                                input=json.dumps(fixture), text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_density_keeps_model_counts_without_loading_chapters(self):
        fixture = self.density_fixture()
        expected = self.adapter_density(fixture)
        fixture["density"] = reader.density_metadata(ROOT, fixture["index"], fixture["chapters"], fixture["editions"])
        actual = self.adapter_density(fixture)
        self.assertEqual(actual["rows"], expected["rows"])
        self.assertEqual(actual["loads"], ["structure/catena/index.json", "structure/paragraphs/index.json"])
        self.assertGreater(expected["rows"]["Gen"][0]["fragments"], 0)
        self.assertGreater(expected["rows"]["Ex"][2]["leads"], 0)
        self.assertEqual(expected["rows"]["Ex"][2]["fragments"], 0)
        self.assertTrue(any(row["refused"] for row in expected["rows"]["Ps"]))
        self.assertTrue(any(row["unreadable"] for row in expected["rows"]["Gen"]))
        self.assertTrue(any(not row["held"] for row in expected["rows"]["Ex"]))

        catalog = json.loads(self.index.read(reader.CATALOG_PATH))
        catalog["density"] = fixture["density"]
        reads = []
        def only_metadata(relative):
            reads.append(relative)
            if relative != reader.CATALOG_PATH:
                raise AssertionError(f"density read a body: {relative}")
            return reader._json(catalog)

        with patch.object(self.index, "read", side_effect=only_metadata):
            payload = json.loads(self.resolve("structure/catena/density/Gen.json"))
        self.assertEqual(payload["rows"], expected["rows"]["Gen"])
        self.assertEqual(reads, [reader.CATALOG_PATH])

    def test_density_refuses_missing_metadata_and_different_editions(self):
        catalog = json.loads(self.index.read(reader.CATALOG_PATH))
        catalog.pop("density", None)
        with patch.object(reader, "_catalog", return_value=catalog):
            with self.assertRaisesRegex(ValueError, "density index is missing"):
                self.resolve("structure/catena/density/Gen.json")
        fixture = self.density_fixture()
        fixture["density"] = reader.density_metadata(ROOT, fixture["index"], fixture["chapters"], fixture["editions"])
        fixture["density"]["Gen"]["editions"] = []
        result = subprocess.run(["node", "-e", _DENSITY_ADAPTER, str(ROOT)],
                                input=json.dumps(fixture), text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not describe this book and its editions", result.stderr)

    def test_text_structure_parity_between_static_and_indexed_producers(self):
        """Static `_catena` and indexed `_reader_commentary_products` share one
        `text_structure_for_passage` derivation and emit byte-identical JSON."""
        for identifier in (
            "passage.thomas-aquinas.catena-aurea-in-marcum.1842-english-oxford-ccel.01-02-03",
            "passage.nicene-and-post-nicene-fathers.series-2-volume-5.new-york-1893.gregory-de-hominis-opificio",
            "passage.augustine.de-civitate-dei.dods-1871.11.7",
            "passage.peter-chrysologus.sermones.1894-garnier-migne-pl-52.sermo-50",
        ):
            with self.subTest(passage=identifier):
                indexed_bytes = self.resolve(f"structure/catena/text/{identifier}.json")
                self.assertIsInstance(indexed_bytes, bytes)
                indexed_payload = json.loads(indexed_bytes)
                edges = _catena.load_edges(ROOT)
                edge = next(r for r in edges["fragments"] if r["passage_id"] == identifier)
                with self.index.verified_reads():
                    sources = reader._sources(self.index)
                    rows = _catena.fragments_for_book(
                        ROOT, edge["extent"]["token"], sources=sources, edges=edges,
                        passage_ids={identifier},
                    )
                static_carried = {name: rows[0].get(name, "") for name in _catena.CARRIED_WITH_TEXT}
                static_carried.update({
                    name: rows[0][name] for name in _catena.OPTIONAL_CARRIED_WITH_TEXT
                    if name in rows[0]
                })
                # Both carry the ground of each authored link to an English version.
                grounds = []
                for extent in _catena.fragment_extents(edge):
                    for link in _catena._english_versions_for_book(edge, extent.token):
                        ground = {"passage_id": link["passage_id"], "basis": link["basis"]}
                        if ground not in grounds:
                            grounds.append(ground)
                if grounds:
                    static_carried["english_versions"] = grounds
                static_bytes = _catena._serialise({"id": identifier, **static_carried}).encode("utf-8")
                self.assertEqual(indexed_bytes, static_bytes)
                if "sermo-50" in identifier:
                    self.assertTrue(indexed_payload["english_versions"])
                if "dods-1871" in identifier or "sermo-50" in identifier:
                    self.assertNotIn("text_structure", indexed_payload)
                else:
                    self.assertIn("text_structure", indexed_payload)
                    self.assertEqual(indexed_payload["text_structure"]["version"], 1)

    def test_paragraph_index_chapters_map_short_circuits_absent_chapters(self):
        catalog = json.loads(self.index.read(reader.CATALOG_PATH))
        ed_entry = catalog["paragraphs"]["editions"]["clementine-vulgate"]
        ed_entry["chapters"] = {"Gen": [1]}
        with patch.object(reader, "_catalog", return_value=catalog), \
             patch.object(_reader_bibles, "bible", side_effect=AssertionError("should short-circuit")):
            self.assertIsNone(
                self.resolve("structure/paragraphs/clementine-vulgate/01-gen/002.json")
            )


if __name__ == "__main__":
    unittest.main()
