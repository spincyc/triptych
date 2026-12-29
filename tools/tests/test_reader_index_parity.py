"""Parity tests for Lectern's commentary reader index, products, and adapter."""
from __future__ import annotations

import gzip
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _browser_data as browser_data  # noqa: E402
import _catena  # noqa: E402
import _catena_notes  # noqa: E402
import _catena_products  # noqa: E402
import _corpus_index as corpus  # noqa: E402
import _gzip_packs  # noqa: E402
import _reader_commentary_products as reader_products  # noqa: E402
import _reader_index as reader_index  # noqa: E402

NODE = shutil.which("node")


class ReaderIndexClosureParityTests(unittest.TestCase):
    def test_commentary_surface_covers_browser_data_catena_closure(self) -> None:
        catena = browser_data.FAMILY_BY_ID["catena"]
        expected = set(catena["input_trees"]) | set(catena["input_files"])
        actual = set(reader_index.SURFACES["commentary"])
        self.assertEqual(expected - actual, set())
        for relative in (
            _catena_notes.NOTES_RELATIVE.as_posix(),
            _catena_notes.DATES_RELATIVE.as_posix(),
            _catena_notes.MARKS_RELATIVE.as_posix(),
            "src/web/browser/catena/catena-model.js",
            "src/web/browser/catena/catena-passages.js",
        ):
            self.assertIn(relative, actual)

    def test_reader_bindings_invalidate_commentary_on_catena_inputs(self) -> None:
        tracked = (
            "src/sources/inventories/catena-reader-notes-v1.toml",
            "src/sources/inventories/catena-text-marks-v1.toml",
            "src/sources/inventories/catena-work-dates-v1.toml",
            "src/web/browser/catena/catena-passages.js",
        )
        base = reader_index.ReaderBindings()
        for path in tracked:
            base.add(path, "0" * 64, 10)
        baseline = base.inputs()["commentary"]
        for changed in tracked:
            with self.subTest(path=changed):
                mutated = reader_index.ReaderBindings()
                for path in tracked:
                    mutated.add(path, ("1" if path == changed else "0") * 64, 10)
                self.assertNotEqual(mutated.inputs()["commentary"], baseline)

    def test_legacy_out_of_scope_catena_fixture_subtree_is_retired(self) -> None:
        self.assertFalse((ROOT / "src/web/browser/fixture/structure/catena").exists())


@unittest.skipUnless(NODE, "Node is required for catena chapter derivation")
class ReaderCommentaryProductsParityTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory(prefix="triptych-catena-parity-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self._git("init", "-q")
        self._build_fixture()
        self._git("add", ".")
        self._git(
            "-c", "user.name=Parity Test",
            "-c", "user.email=parity@example.invalid",
            "commit", "-qm", "catena parity fixture",
        )

    def _git(self, *args: str) -> bytes:
        return subprocess.run(
            ["git", "-C", str(self.root), *args], check=True, capture_output=True
        ).stdout

    def _write(self, relative: str, content: str) -> None:
        target = self.root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def _build_fixture(self) -> None:
        self._write(".gitignore", ".scratch/\nbuild/\n")
        self._write(
            "src/web/browser/catena/catena-model.js",
            (ROOT / "src/web/browser/catena/catena-model.js").read_text(encoding="utf-8"),
        )
        self._write(
            "src/web/browser/catena/catena-passages.js",
            (ROOT / "src/web/browser/catena/catena-passages.js").read_text(encoding="utf-8"),
        )
        self._write(
            "src/sources/works/catholic-church/vulgata-clementina/editions/ebible-latvuc/"
            "artifacts/book-index-fixture/book-index.tsv",
            "position\ttoken\tmodern_name\tdouay_title\talternate_names\ttestament\n"
            "1\tGen\tGenesis\tGenesis\t\told\n",
        )
        for ch in range(1, 5):
            self._write(
                f"src/sources/bibles/clementine-vulgate/chapters/Gen/{ch}.json",
                json.dumps({"book": "Gen", "chapter": ch, "verses": {"1": "In principio.", "2": "Terra autem."}}) + "\n",
            )
        from tools.tests.test_catena import write_standing_fixture
        write_standing_fixture(self._write)
        # Work 1: direct commentary on Genesis (has Latin original + linked human English + withdrawn replacement)
        self._write(
            "src/sources/works/augustine/de-genesi/work.toml",
            'schema = 1\nrecord_type = "work"\nid = "work.augustine.de-genesi"\n'
            'title = "De Genesi ad litteram"\nresponsible = "Augustine of Hippo"\n'
            'languages = ["lat"]\nwork_type = "commentary"\n',
        )
        self._write(
            "src/sources/works/augustine/de-genesi/editions/latin-ed/edition.toml",
            'schema = 1\nrecord_type = "edition"\nid = "edition.augustine.de-genesi.latin-ed"\n'
            'work_id = "work.augustine.de-genesi"\ntitle = "Latin Witness"\n'
            'publication = "1845"\nlanguage = "la"\ntranslators = []\n',
        )
        self._write(
            "src/sources/works/augustine/de-genesi/editions/latin-ed/artifacts/body/artifact.toml",
            'schema = 2\nrecord_type = "artifact"\nid = "artifact.augustine.de-genesi.latin-ed.body"\n'
            'edition_id = "edition.augustine.de-genesi.latin-ed"\nrights_status = "public-domain"\n'
            'rights_basis = "Pre-1900 printing."\n',
        )
        self._write(
            "src/sources/works/augustine/de-genesi/editions/latin-ed/passages/p1.toml",
            'schema = 1\nrecord_type = "passage"\nid = "passage.augustine.de-genesi.latin-ed.p1"\n'
            'edition_id = "edition.augustine.de-genesi.latin-ed"\n'
            'artifact_id = "artifact.augustine.de-genesi.latin-ed.body"\n'
            'locus = "Book I, c. 1"\nstates = ["verified"]\n'
            'text = "In principio fecit Deus caelum et terram expositio."\n',
        )
        self._write(
            "src/sources/works/augustine/de-genesi/editions/latin-ed/passages/p-wide.toml",
            'schema = 1\nrecord_type = "passage"\nid = "passage.augustine.de-genesi.latin-ed.p-wide"\n'
            'edition_id = "edition.augustine.de-genesi.latin-ed"\n'
            'artifact_id = "artifact.augustine.de-genesi.latin-ed.body"\n'
            'locus = "Prologue"\nstates = ["verified"]\n'
            'text = "Omnis divina scriptura bipartita est in libris Geneseos."\n',
        )
        self._write(
            "src/sources/works/augustine/de-genesi/editions/en-ed/edition.toml",
            'schema = 1\nrecord_type = "edition"\nid = "edition.augustine.de-genesi.en-ed"\n'
            'work_id = "work.augustine.de-genesi"\ntitle = "English Witness"\n'
            'publication = "1880"\nlanguage = "en"\ntranslators = ["Marcus Dods"]\n',
        )
        self._write(
            "src/sources/works/augustine/de-genesi/editions/en-ed/artifacts/body/artifact.toml",
            'schema = 2\nrecord_type = "artifact"\nid = "artifact.augustine.de-genesi.en-ed.body"\n'
            'edition_id = "edition.augustine.de-genesi.en-ed"\nrights_status = "public-domain"\n'
            'rights_basis = "Pre-1900 translation."\n',
        )
        self._write(
            "src/sources/works/augustine/de-genesi/editions/en-ed/passages/p1.toml",
            'schema = 1\nrecord_type = "passage"\nid = "passage.augustine.de-genesi.en-ed.p1"\n'
            'edition_id = "edition.augustine.de-genesi.en-ed"\n'
            'artifact_id = "artifact.augustine.de-genesi.en-ed.body"\n'
            'locus = "Book I, c. 1"\nstates = ["verified"]\n'
            'text = "CAPUT I. In the beginning God made heaven and earth clearly explained."\n'
            '[[transcription_segments]]\ntext = "CAPUT I."\n'
            '[[transcription_segments]]\ntext = "In the beginning God made heaven and earth clearly explained."\n',
        )
        # Work 2: passing mention (De civitate Dei — not a Genesis commentary)
        self._write(
            "src/sources/works/augustine/de-civitate-dei/work.toml",
            'schema = 1\nrecord_type = "work"\nid = "work.augustine.de-civitate-dei"\n'
            'title = "De civitate Dei"\nresponsible = "Augustine of Hippo"\n'
            'composed = "413-426"\ncomposed_basis = "Retractationes."\n'
            'languages = ["lat"]\nwork_type = "treatise"\n',
        )
        self._write(
            "src/sources/works/augustine/de-civitate-dei/editions/en-ed/edition.toml",
            'schema = 1\nrecord_type = "edition"\nid = "edition.augustine.de-civitate-dei.en-ed"\n'
            'work_id = "work.augustine.de-civitate-dei"\ntitle = "City of God English"\n'
            'publication = "1871"\nlanguage = "en"\ntranslators = ["Marcus Dods"]\n',
        )
        self._write(
            "src/sources/works/augustine/de-civitate-dei/editions/en-ed/artifacts/body/artifact.toml",
            'schema = 2\nrecord_type = "artifact"\nid = "artifact.augustine.de-civitate-dei.en-ed.body"\n'
            'edition_id = "edition.augustine.de-civitate-dei.en-ed"\nrights_status = "public-domain"\n'
            'rights_basis = "1871 translation."\n',
        )
        self._write(
            "src/sources/works/augustine/de-civitate-dei/editions/en-ed/passages/p1.toml",
            'schema = 1\nrecord_type = "passage"\nid = "passage.augustine.de-civitate-dei.en-ed.p1"\n'
            'edition_id = "edition.augustine.de-civitate-dei.en-ed"\n'
            'artifact_id = "artifact.augustine.de-civitate-dei.en-ed.body"\n'
            'locus = "XI.7"\nstates = ["verified"]\n'
            'text = "Light was first made by the word of God in the beginning."\n',
        )
        # Inventories consumed by _catena_notes.reader_notes
        self._write(
            "src/sources/inventories/catena-reader-notes-v1.toml",
            'schema = "triptych-catena-reader-notes/v1"\n\n'
            '[[authors]]\nperson_id = "augustine"\nworks = []\nnote = "Bishop of Hippo."\n\n'
            '[[editions]]\nedition_id = "edition.augustine.de-genesi.en-ed"\n'
            'note = "Checked against the 1880 print."\n',
        )
        self._write(
            "src/sources/inventories/catena-work-dates-v1.toml",
            'schema = "triptych-catena-work-dates/v1"\n\n'
            '[[works]]\nwork_id = "work.augustine.de-genesi"\nkind = "composition"\n'
            'display = "ca. 401-415"\nsort_year = 401\n'
            'basis = "Retractationes II.24."\nsource = "Retractationes"\n',
        )
        self._write(
            "src/sources/inventories/catena-text-marks-v1.toml",
            'schema = "triptych-catena-text-marks/v1"\n\n'
            '[headings]\n'
            '"passage.augustine.de-genesi.en-ed.p1" = "CAPUT I."\n\n'
            '[[withdrawn]]\n'
            'passage_id = "passage.augustine.de-genesi.old-bad.p1"\n'
            'replaced_by = "passage.augustine.de-genesi.en-ed.p1"\n'
            'reason = "Withdrawn because it skipped the second clause."\n',
        )
        # Commentary YAML files
        self._write(
            "src/sources/commentary/work-aliases.yaml",
            "groups: []\n",
        )
        self._write(
            "src/sources/commentary/passage-commentary-index.yaml",
            "passages: []\n",
        )
        self._write(
            "src/sources/commentary/translation-absences.yaml",
            "schema: triptych-commentary-translation-absences/v1\nworks: []\n",
        )
        self._write(
            "src/sources/commentary/work-extents.yaml",
            "extents:\n"
            "- work_id: work.augustine.de-genesi\n"
            "  token: Gen\n"
            "  within: continuous\n",
        )
        self._write(
            "src/sources/commentary/fragment-loci.yaml",
            "schema: triptych-commentary-fragment-loci/v1\n"
            "updated: '2026-12-28'\n"
            "numbering: vulgate\n"
            "fragments:\n"
            "- passage_id: passage.augustine.de-genesi.latin-ed.p1\n"
            "  work_id: work.augustine.de-genesi\n"
            "  no_harvest_alias: Synthetic fixture.\n"
            "  numbering: vulgate\n"
            "  composition_date_unestablished: Dated by work-dates inventory.\n"
            "  extent: {token: Gen, first_chapter: 1, first_verse: 1, last_chapter: 1, last_verse: 2}\n"
            "  basis: Direct comment on Genesis 1:1-2.\n"
            "  english_versions:\n"
            "  - passage_id: passage.augustine.de-genesi.en-ed.p1\n"
            "    coverage: whole\n"
            "    basis: Complete rendering of Book I, chapter 1.\n"
            "- passage_id: passage.augustine.de-genesi.en-ed.p1\n"
            "  work_id: work.augustine.de-genesi\n"
            "  no_harvest_alias: Synthetic fixture.\n"
            "  numbering: vulgate\n"
            "  composition_date_unestablished: Dated by work-dates inventory.\n"
            "  extent: {token: Gen, first_chapter: 1, first_verse: 1, last_chapter: 1, last_verse: 2}\n"
            "  basis: English witness of Book I, chapter 1.\n"
            "- passage_id: passage.augustine.de-genesi.latin-ed.p-wide\n"
            "  work_id: work.augustine.de-genesi\n"
            "  no_harvest_alias: Synthetic fixture.\n"
            "  numbering: vulgate\n"
            "  composition_date_unestablished: Dated by work-dates inventory.\n"
            "  extent: {token: Gen, first_chapter: 1, first_verse: 1, last_chapter: 4, last_verse: 2}\n"
            "  basis: Spans the entire fixture book.\n"
            "- passage_id: passage.augustine.de-civitate-dei.en-ed.p1\n"
            "  work_id: work.augustine.de-civitate-dei\n"
            "  no_harvest_alias: Synthetic fixture.\n"
            "  numbering: vulgate\n"
            "  extent: {token: Gen, first_chapter: 1, first_verse: 1, last_chapter: 1, last_verse: 1}\n"
            "  basis: Passing remark on Genesis 1:1.\n",
        )

    def _make_index(self) -> tuple[corpus.CorpusIndex, Path, object]:
        corpus.refresh(self.root)
        # Write thin commentary catalog matching build_catalog output shape.
        if importlib.util.find_spec("deflate") is None:
            gz = patch.object(
                _gzip_packs, "gzip_bytes",
                side_effect=lambda raw, *, compresslevel=6: gzip.compress(raw, mtime=0),
            )
            gz.start()
            self.addCleanup(gz.stop)
        directory, products, _ = _catena._structure_files(self.root, self.root / ".scratch/static-out")
        if hasattr(products, "_kept"):
            self.addCleanup(products._kept.close)
        catalog_catena = json.loads(products[directory / "index.json"])
        catalog_catena.pop("absences", None)
        for key in ("chapter_packs", "text_parts", "authors"):
            catalog_catena.pop(key, None)
        chapters = {}
        shards = directory / _catena_products.CHAPTERS_DIRECTORY
        for path, body in products.items():
            if path.parent.parent == shards:
                chapter = _gzip_packs.loads_json_or_gz(body)
                chapters.setdefault(path.parent.name, {})[str(chapter["chapter"])] = [
                    row["id"] for row in chapter["fragments"]
                ]
        catalog = {
            "schema": reader_products.SCHEMA,
            "catena": catalog_catena,
            "chapters": chapters,
            "absence_editions": [],
            "density": {},
            "paragraphs": {"editions": {}},
        }
        target = corpus.index_file_path(self.root, reader_products.CATALOG_PATH)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(reader_products._json(catalog))
        self._refresh_reader_proof()
        return corpus.CorpusIndex(self.root), directory, products

    def _refresh_reader_proof(self) -> None:
        snapshot, _ = corpus._generate(self.root, full=True, validate_readers=False)
        manifest = json.loads(snapshot["index.json"])
        reader_index._write(
            self.root,
            reader_index.PROOF,
            corpus._json({"schema": reader_index.SCHEMA, "surfaces": manifest["readers"]}),
        )
        corpus.refresh(self.root)

    def test_indexed_chapter_and_text_match_static_producer_parity(self) -> None:
        index, directory, products = self._make_index()
        static_spine = _gzip_packs.loads_json_or_gz(
            products[directory / "chapters/01-gen/1.json.gz"]
        )
        indexed_raw = reader_products.resolve("structure/catena/01-gen/1.json", self.root, index)
        self.assertIsNotNone(indexed_raw)
        indexed_spine = json.loads(indexed_raw)

        # Chapter-level parity: passages count and withdrawn replacements.
        self.assertEqual(indexed_spine["passages"], static_spine["passages"])
        self.assertEqual(indexed_spine["passages"], 3)  # 4 rows, 1 whole-linked pair -> 3 passages
        self.assertEqual(indexed_spine["withdrawn"], static_spine["withdrawn"])
        self.assertEqual(
            indexed_spine["withdrawn"][0]["passage_id"],
            "passage.augustine.de-genesi.old-bad.p1",
        )

        # Per-fragment parity: relation, opening (with stripped heading), and reader_notes fields.
        static_by_id = {row["id"]: row for row in static_spine["fragments"]}
        indexed_by_id = {row["id"]: row for row in indexed_spine["fragments"]}
        self.assertEqual(set(indexed_by_id), set(static_by_id))
        self.assertEqual(indexed_by_id["passage.augustine.de-genesi.en-ed.p1"]["relation"], "direct")
        self.assertEqual(indexed_by_id["passage.augustine.de-genesi.latin-ed.p-wide"]["relation"], "bookwide")
        self.assertEqual(indexed_by_id["passage.augustine.de-civitate-dei.en-ed.p1"]["relation"], "passing")
        for ident, static_row in static_by_id.items():
            indexed_row = indexed_by_id[ident]
            self.assertEqual(indexed_row["relation"], static_row["relation"], ident)
            self.assertEqual(indexed_row.get("opening"), static_row.get("opening"), ident)
            static_source = static_spine["sources"][static_row["source"]]
            indexed_source = indexed_spine["sources"][indexed_row["source"]]
            for field in ("standing_note", "quality_note", "date", "date_text", "translation_kind"):
                self.assertEqual(indexed_source.get(field), static_source.get(field), (ident, field))
        # Publisher heading "CAPUT I." stripped before opening and words.
        self.assertTrue(
            indexed_by_id["passage.augustine.de-genesi.en-ed.p1"]["opening"].startswith("In the beginning")
        )

        # Text payload parity: english_versions grounds carried with text.
        orig_id = "passage.augustine.de-genesi.latin-ed.p1"
        static_part_name = static_by_id[orig_id]["part"]
        static_body = _gzip_packs.loads_json_or_gz(
            products[directory / "parts" / f"{static_part_name}.json.gz"]
        )[orig_id]
        indexed_body = json.loads(
            reader_products.resolve(f"structure/catena/text/{orig_id}.json", self.root, index)
        )
        self.assertEqual(indexed_body["english_versions"], static_body["english_versions"])
        self.assertEqual(
            indexed_body["english_versions"],
            [{
                "passage_id": "passage.augustine.de-genesi.en-ed.p1",
                "basis": "Complete rendering of Book I, chapter 1.",
            }],
        )

    def test_invalid_reader_notes_fails_closed_in_indexed_product(self) -> None:
        self._make_index()
        # Editing catena-text-marks-v1.toml invalidates the commentary reader proof!
        self._write(
            "src/sources/inventories/catena-text-marks-v1.toml",
            'schema = "triptych-catena-text-marks/v1"\n\n'
            '[[misprints]]\n'
            'passage_id = "passage.no.such.passage"\n'
            'note = "Typo."\n'
            'basis = "Fixture."\n',
        )
        with self.assertRaisesRegex(corpus.CorpusIndexError, r"stale reader derivation \(commentary\)"):
            corpus.refresh(self.root)
        self._refresh_reader_proof()
        fresh = corpus.CorpusIndex(self.root)
        with self.assertRaisesRegex(_catena.CatenaError, "is not published"):
            reader_products.resolve("structure/catena/01-gen/1.json", self.root, fresh)


@unittest.skipUnless(NODE, "Node is required for the Catena adapter")
class CatenaAdapterPackedAndVoiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory(prefix="triptych-catena-adapter-")
        self.addCleanup(self.temporary.cleanup)
        self.data = Path(self.temporary.name)
        self._build_packed_fixture()

    def _write_json(self, relative: str, payload: object, *, gz: bool = False) -> None:
        target = self.data / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8") + b"\n"
        target.write_bytes(gzip.compress(raw) if gz else raw)

    def _build_packed_fixture(self) -> None:
        self._write_json("bibles.json", {
            "bibles": [{
                "id": "douay-rheims",
                "label": "Douay-Rheims",
                "language": "en",
                "numbering": "vulgate",
                "loci": "vulgate",
                "psalter": "gallican",
                "psalm_titles": "numbered",
            }]
        })
        self._write_json("structure/catena/scripture/01-gen.json", {
            "schema": "triptych-catena-scripture/v1",
            "token": "Gen",
            "chapters": {
                "1": {
                    "ref": "Genesis 1",
                    "book": "Genesis",
                    "token": "Gen",
                    "numbering": "vulgate",
                    "loci": {"vulgate": [{"book": "Gen", "chapter": 1, "first": 1, "last": 2}]},
                    "links": {"*": "identity"},
                    "unresolved": None,
                }
            },
        })
        self._write_json("structure/catena/index.json", {
            "numbering": "vulgate",
            "chapter_digits": 3,
            "canon": [{
                "token": "Gen", "name": "Genesis", "chapters": 50,
                "last_chapter": 50, "testament": "old", "path": "01-gen",
            }],
            "held": [{
                "token": "Gen", "name": "Genesis", "chapters": 50,
                "fragments": 4, "passages": 2, "path": "structure/catena/01-gen/",
                "present": [1],
                "commentary_chapters": [{"chapter": 1, "fragments": 4, "passages": 2, "english": 2}],
                "languages": ["en", "la"],
            }],
            "voices": ["original", "translation:en"],
            "texts": "structure/catena/text/",
            "scripture": "structure/catena/scripture/",
            "chapter_packs": {
                "schema": "triptych-catena-chapter-packs/v1",
                "prefix": "structure/catena/chapters/",
                "suffix": ".json.gz",
            },
            "text_parts": {
                "schema": "triptych-catena-text-parts/v1",
                "prefix": "structure/catena/parts/",
                "suffix": ".json.gz",
            },
            "absences": {
                "work.fixture.latin-only": [{
                    "language": "en",
                    "finding": "in-copyright",
                    "reason": "The only English translation remains in copyright.",
                }],
            },
        })
        # Packed chapter shard deliberately omits `basis` inside `english_versions`
        # (matching `_catena._structure_files`), placing it in the text part instead.
        self._write_json("structure/catena/chapters/01-gen/001.json.gz", {
            "token": "Gen",
            "name": "Genesis",
            "chapter": 1,
            "chapters": 50,
            "numbering": "vulgate",
            "text_prefix": "structure/catena/text/",
            "passages": 2,
            "sources": {
                "0": {
                    "work_id": "work.fixture.commentary",
                    "author": "Augustine of Hippo",
                    "person": "augustine",
                    "work": "De Genesi",
                    "date": 401,
                    "language": "la",
                    "voice": "original",
                    "edition": "Latin Edition",
                    "edition_published": "1845",
                    "translators": [],
                    "container": "",
                    "rights": "public-domain",
                },
                "1": {
                    "work_id": "work.fixture.commentary",
                    "author": "Augustine of Hippo",
                    "person": "augustine",
                    "work": "De Genesi",
                    "date": 401,
                    "language": "en",
                    "voice": "translation",
                    "translation_kind": "human",
                    "edition": "Human English Edition",
                    "edition_published": "1880",
                    "translators": ["Marcus Dods"],
                    "container": "",
                    "rights": "public-domain",
                },
                "2": {
                    "work_id": "work.fixture.commentary",
                    "author": "Augustine of Hippo",
                    "person": "augustine",
                    "work": "De Genesi",
                    "date": 401,
                    "language": "en",
                    "voice": "translation",
                    "translation_kind": "machine",
                    "edition": "Machine English Edition",
                    "edition_published": "2026",
                    "translators": ["Claude (Anthropic)"],
                    "container": "",
                    "rights": "public-domain",
                },
                "3": {
                    "work_id": "work.fixture.latin-only",
                    "author": "Ambrose of Milan",
                    "person": "ambrose",
                    "work": "Hexameron",
                    "date": 387,
                    "language": "la",
                    "voice": "original",
                    "edition": "Migne PL 14",
                    "edition_published": "1845",
                    "translators": [],
                    "container": "",
                    "rights": "public-domain",
                },
            },
            "fragments": [
                {
                    "id": "passage.fixture.latin",
                    "source": "0",
                    "locator": "I.1",
                    "part": "01-gen/001-1",
                    "relation": "direct",
                    "review": "verified",
                    "text_words": 8,
                    "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 1, "last_chapter": 1, "last_verse": 2},
                    "english_versions": [
                        {"passage_id": "passage.fixture.en-human", "coverage": "whole"},
                        {"passage_id": "passage.fixture.en-machine", "coverage": "whole"},
                    ],
                },
                {
                    "id": "passage.fixture.en-human",
                    "source": "1",
                    "locator": "I.1",
                    "part": "01-gen/001-1",
                    "relation": "direct",
                    "opening": "In the beginning God created heaven and earth.",
                    "review": "verified",
                    "text_words": 8,
                    "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 1, "last_chapter": 1, "last_verse": 2},
                },
                {
                    "id": "passage.fixture.en-machine",
                    "source": "2",
                    "locator": "I.1",
                    "part": "01-gen/001-1",
                    "relation": "direct",
                    "opening": "At the start God made the sky and earth.",
                    "review": "verified",
                    "text_words": 9,
                    "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 1, "last_chapter": 1, "last_verse": 2},
                },
                {
                    "id": "passage.fixture.ambrose-la",
                    "source": "3",
                    "locator": "I.1",
                    "part": "01-gen/001-1",
                    "relation": "direct",
                    "opening": "Tantumne opinionis assumpsisse homines.",
                    "review": "verified",
                    "text_words": 5,
                    "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 1, "last_chapter": 1, "last_verse": 1},
                },
            ],
            "leads": [],
            "refusals": {},
            "blocked": [],
            "languages": ["en", "la"],
        }, gz=True)
        self._write_json("structure/catena/parts/01-gen/001-1.json.gz", {
            "passage.fixture.latin": {
                "id": "passage.fixture.latin",
                "text": "In principio creavit Deus caelum et terram.",
                "basis": "Direct Latin witness.",
                "date_basis": "Composed ca. 401.",
                "english_versions": [
                    {
                        "passage_id": "passage.fixture.en-human",
                        "basis": "Human 1880 rendering of Book I, chapter 1.",
                    },
                    {
                        "passage_id": "passage.fixture.en-machine",
                        "basis": "Machine rendering of Book I, chapter 1.",
                    },
                ],
            },
            "passage.fixture.en-human": {
                "id": "passage.fixture.en-human",
                "text": "In the beginning God created heaven and earth.",
                "basis": "Human English extent.",
                "date_basis": "Composed ca. 401.",
            },
            "passage.fixture.en-machine": {
                "id": "passage.fixture.en-machine",
                "text": "At the start God made the sky and earth.",
                "basis": "Machine English extent.",
                "date_basis": "Composed ca. 401.",
            },
            "passage.fixture.ambrose-la": {
                "id": "passage.fixture.ambrose-la",
                "text": "Tantumne opinionis assumpsisse homines.",
                "basis": "Ambrose opening.",
                "date_basis": "Preached in 387.",
            },
        }, gz=True)

    def _call(self, data_root: Path, *calls: tuple) -> list[dict]:
        payload = "".join(
            json.dumps({"id": i, "adapter": "catena", "fn": call[0], "args": list(call[1:])}) + "\n"
            for i, call in enumerate(calls)
        )
        done = subprocess.run(
            [NODE, str(ROOT / "scripts/lectern/bridge.js"), str(data_root)],
            input=payload, capture_output=True, text=True, check=True, timeout=60,
        )
        replies = [json.loads(line) for line in done.stdout.splitlines() if line.strip()]
        for reply in replies:
            self.assertTrue(reply.get("ok"), reply)
        return [reply["value"] for reply in replies]

    def test_packed_mode_body_populates_version_basis_and_voice_options_support_english_human(self) -> None:
        all_view, en_view, human_view, legacy_en_view, orig_body, en_body = self._call(
            self.data,
            ("view", "Gen", 1, "douay-rheims", ""),
            ("view", "Gen", 1, "douay-rheims", "english"),
            ("view", "Gen", 1, "douay-rheims", "english:human"),
            ("view", "Gen", 1, "douay-rheims", "translation:en"),
            ("body", "Gen", 1, "", "passage.fixture.latin"),
            ("body", "Gen", 1, "", "passage.fixture.en-human"),
        )
        # Voice options offer english and english:human alongside original.
        self.assertEqual(
            [row["value"] for row in all_view["voices"]],
            ["", "english", "english:human", "original"],
        )
        # Fragment descriptors surface relation and opening.
        by_id = {row["id"]: row for row in all_view["chain"]["fragments"]}
        self.assertEqual(by_id["passage.fixture.en-human"]["relation"], "direct")
        self.assertEqual(
            by_id["passage.fixture.en-human"]["opening"],
            "In the beginning God created heaven and earth.",
        )

        # `english` selects both English translations, shows English absences, and does not contradict itself.
        self.assertEqual(
            [row["id"] for row in en_view["chain"]["fragments"]],
            ["passage.fixture.en-human", "passage.fixture.en-machine"],
        )
        self.assertNotIn("none here", next(v["label"] for v in en_view["voices"] if v["value"] == "english"))
        self.assertTrue(en_view["chain"]["absences"]["rows"])
        self.assertEqual(en_view["chain"]["absences"]["rows"][0]["author"], "Ambrose of Milan")
        self.assertNotIn("English translation", " ".join(en_view["chain"]["notes"]))
        self.assertIn("author’s own language", " ".join(en_view["chain"]["notes"]))

        # `english:human` excludes machine English and keeps English absences.
        self.assertEqual(
            [row["id"] for row in human_view["chain"]["fragments"]],
            ["passage.fixture.en-human"],
        )
        self.assertNotIn("none here", next(v["label"] for v in human_view["voices"] if v["value"] == "english:human"))
        self.assertTrue(human_view["chain"]["absences"]["rows"])

        # Legacy `translation:en` continues to work without a false "none here" label.
        self.assertEqual(
            [row["id"] for row in legacy_en_view["chain"]["fragments"]],
            ["passage.fixture.en-human", "passage.fixture.en-machine"],
        )
        self.assertNotIn("none here", next(v["label"] for v in legacy_en_view["voices"] if v["value"] == "translation:en"))

        # Packed-mode body() populates englishVersions[].basis via M.versionBasis(content, id),
        # even though the packed chapter shard omits basis.
        self.assertFalse(orig_body["missing"])
        bases = {item["passage_id"]: item["basis"] for item in orig_body["englishVersions"]}
        self.assertEqual(
            bases,
            {
                "passage.fixture.en-human": "Human 1880 rendering of Book I, chapter 1.",
                "passage.fixture.en-machine": "Machine rendering of Book I, chapter 1.",
            },
        )
        # Duplicate-locator English versions are disambiguated using the resolved basis.
        labels = {item["passage_id"]: item["label"] for item in orig_body["englishVersions"]}
        self.assertIn("Human 1880 rendering", labels["passage.fixture.en-human"])
        self.assertIn("Machine rendering", labels["passage.fixture.en-machine"])
        self.assertIn("Human 1880 rendering of Book I, chapter 1.", orig_body["notes"])

        # Reverse direction (English passage -> sourceVersions[].basis) also resolves from the same part.
        self.assertFalse(en_body["missing"])
        self.assertEqual(len(en_body["sourceVersions"]), 1)
        self.assertEqual(
            en_body["sourceVersions"][0]["basis"],
            "Human 1880 rendering of Book I, chapter 1.",
        )

    def test_real_packed_browser_data_body_and_english_human_voice(self) -> None:
        from tools.tests._product_data import browser_data_root
        try:
            data_root = browser_data_root(ROOT)
        except RuntimeError as error:
            self.skipTest(str(error))
        spine_path = data_root / "structure/catena/chapters/01-gen/001.json.gz"
        if not spine_path.is_file():
            self.skipTest("packed Genesis 1 chapter shard is not prepared")
        spine = _gzip_packs.read_json_or_gz(spine_path)
        linked = next((row for row in spine["fragments"] if row.get("english_versions")), None)
        self.assertIsNotNone(linked)
        part = _gzip_packs.read_json_or_gz(data_root / "structure/catena/parts" / f"{linked['part']}.json.gz")
        expected_basis = part[linked["id"]]["english_versions"][0]["basis"]

        human_view, orig_body = self._call(
            data_root,
            ("view", "Gen", 1, "douay-rheims", "english:human"),
            ("body", "Gen", 1, "", linked["id"]),
        )
        self.assertTrue(human_view["chain"]["fragments"])
        for row in human_view["chain"]["fragments"]:
            self.assertEqual(row["language"], "en")
            self.assertNotIn(row["translation_kind"], ("machine", "machine-assisted"))
        self.assertTrue(human_view["chain"]["absences"]["rows"])
        self.assertTrue(orig_body["englishVersions"])
        self.assertEqual(orig_body["englishVersions"][0]["basis"], expected_basis)


if __name__ == "__main__":
    unittest.main()
