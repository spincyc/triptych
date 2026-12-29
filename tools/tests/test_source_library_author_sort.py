#!/usr/bin/env python3
"""Regression tests for Source Library author sort-key normalization and Python/JS parity."""
from __future__ import annotations

import importlib.machinery
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "tools" / "source-reader"
MODEL = ROOT / "src" / "web" / "browser" / "sources" / "reader-model.js"
NODE = "/usr/bin/node"


def _load_reader():
    name = "source_reader_author_sort_under_test"
    if name in sys.modules:
        return sys.modules[name]
    loader = importlib.machinery.SourceFileLoader(name, str(TOOL))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    loader.exec_module(module)
    return module


reader = _load_reader()


def _work(work_id: str, author: str | None, title: str = "Title") -> dict:
    return {
        "id": work_id,
        "title": title,
        "author": author,
        "category": "historically-attributed-papal-act",
        "languages": ["la"],
        "alternate_titles": [],
        "directory": f"editions/test/{work_id}/",
        "editions": [
            {
                "id": f"edition.{work_id}",
                "title": title,
                "language": "la",
                "date": "1837",
                "year": 1837,
                "file": "1837-first.json",
                "passages": 1,
                "readable": 1,
                "rights": ["public-domain"],
            }
        ],
    }


def _built_spine(works: list[dict]) -> dict:
    return {
        "schema": reader.SCHEMA,
        "advisory": "",
        "counted": {
            "works": len(works),
            "editions": len(works),
            "passages": len(works),
            "readable": len(works),
        },
        "facets": reader.facets(
            [
                {
                    **w,
                    "editions": [
                        {
                            **e,
                            "artifacts": [],
                            "passages": [],
                        }
                        for e in w["editions"]
                    ],
                }
                for w in works
            ]
        ),
        "root": "structure/sources/",
        "texts": "structure/sources/text/",
        "works": works,
    }


def _node_order_and_keys(works: list[dict]) -> dict:
    script = r"""
const fs = require('fs');
const model = require(process.argv[1]);
const works = JSON.parse(fs.readFileSync(0, 'utf8'));
const narrowed = model.narrow(works, model.blank());
const ordered = model.order(narrowed, 'author');
const keys = Object.fromEntries(works.map(w => [w.id, model.authorSortKey(w.author)]));
const exactFilter = {};
for (const w of works) {
  if (w.author) {
    exactFilter[w.author] = model.narrow(works, Object.assign(model.blank(), { author: w.author }))
      .map(r => r.work.id);
  }
}
process.stdout.write(JSON.stringify({
  ordered: ordered.map(r => r.work.id),
  preservedAuthors: ordered.map(r => r.work.author),
  keys,
  exactFilter,
}));
"""
    proc = subprocess.run(
        [NODE, "-e", script, str(MODEL)],
        input=json.dumps(works),
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )
    return json.loads(proc.stdout)


class SourceLibraryAuthorSortTests(unittest.TestCase):
    """Leading OCR noise must not hijack Page 1 while recorded labels stay verbatim."""

    SAMPLE_WORKS = [
        _work("w.lings", "A. A. Lings", "Our Favorite Novenas"),
        _work("w.clemens.bang", "! Clemens PP. XIII.", "Indultum pro electione"),
        _work("w.clemens.semi", "; Clemens PP. XIII.", "Indulgentia pro missionibus"),
        _work("w.clemens.dash", "- Clemens PP. XIII,", "Archiepiscopo Coloniensi"),
        _work("w.clemens.clean", "Clemens PP. XIII.", "Bulla ordinaria"),
        _work("w.pius.punct", '"*** * Pius PP. vm. ', "Concessio gratiarum"),
        _work("w.acta.num", "14.6 ACTA GREGORII PP. XVI.", "Ci è stato rappresentato"),
        _work("w.greg.quote", "’ GREGORIUS PP. XVI.", "Epistola"),
        _work("w.unicode.latin", "« Éphrem de Nisibe", "Hymni"),
        _work("w.unicode.greek", "— Ἰωάννης Χρυσόστομος", "Homilia"),
        _work("w.unicode.diacritic", "Abbé Alexander Mazzinelli", "Office of Holy Week"),
        _work("w.punct.only", "---", "Punctuation Only Author"),
        _work("w.digits.only", "1234", "Digits Only Author"),
        _work("w.empty", "", "Empty Author"),
        _work("w.none", None, "Missing Author"),
    ]

    def test_leading_ocr_punctuation_and_digits_do_not_precede_a(self) -> None:
        built = _built_spine(self.SAMPLE_WORKS)
        files = reader.discovery_files(built, gzip_shards=False)
        shard = reader.expand_spine(json.loads(files["catalogue/0000.json"]))
        ordered_ids = [w["id"] for w in shard["works"]]

        # Page 1 opens on real 'A...' authors, not '! Clemens PP. XIII.' or digits.
        self.assertEqual(ordered_ids[0], "w.lings")
        self.assertEqual(ordered_ids[1], "w.unicode.diacritic")
        self.assertEqual(ordered_ids[2], "w.acta.num")

        # All Clemens PP. XIII variants group together under 'C', after 'A' and before 'E'/'G'.
        clemens_positions = [
            ordered_ids.index(wid)
            for wid in ("w.clemens.clean", "w.clemens.semi", "w.clemens.bang", "w.clemens.dash")
        ]
        self.assertGreater(min(clemens_positions), ordered_ids.index("w.acta.num"))
        self.assertLess(max(clemens_positions), ordered_ids.index("w.greg.quote"))
        # Within identical normalized key 'clemens pp. xiii.', titles break ties cleanly.
        self.assertLess(ordered_ids.index("w.clemens.clean"), ordered_ids.index("w.clemens.semi"))
        self.assertLess(ordered_ids.index("w.clemens.semi"), ordered_ids.index("w.clemens.bang"))

        # Unicode letters (diacritics and Greek) are recognized as letters, not stripped.
        self.assertEqual(reader.author_sort_key("« Éphrem de Nisibe"), "éphrem de nisibe")
        self.assertEqual(reader.author_sort_key("— Ἰωάννης Χρυσόστομος"), "ἰωάννης χρυσόστομος")
        self.assertGreater(ordered_ids.index("w.unicode.latin"), ordered_ids.index("w.pius.punct"))
        self.assertGreater(ordered_ids.index("w.unicode.greek"), ordered_ids.index("w.unicode.latin"))

        # Punctuation-only and digit-only fallbacks sort after letters, before missing authors.
        self.assertGreater(ordered_ids.index("w.punct.only"), ordered_ids.index("w.unicode.greek"))
        self.assertGreater(ordered_ids.index("w.digits.only"), ordered_ids.index("w.punct.only"))
        self.assertEqual(ordered_ids[-2:], ["w.empty", "w.none"])

    def test_exact_recorded_author_strings_are_preserved_in_display_and_facets(self) -> None:
        built = _built_spine(self.SAMPLE_WORKS)
        files = reader.discovery_files(built, gzip_shards=False)
        index = json.loads(files["index.json"])
        shard = reader.expand_spine(json.loads(files["catalogue/0000.json"]))

        recorded = {w["id"]: w["author"] for w in shard["works"]}
        self.assertEqual(recorded["w.clemens.bang"], "! Clemens PP. XIII.")
        self.assertEqual(recorded["w.clemens.semi"], "; Clemens PP. XIII.")
        self.assertEqual(recorded["w.clemens.dash"], "- Clemens PP. XIII,")

        facet_ids = [row["id"] for row in index["facets"]["authors"]]
        self.assertEqual(facet_ids[0], "A. A. Lings")
        self.assertIn("! Clemens PP. XIII.", facet_ids)
        self.assertIn("; Clemens PP. XIII.", facet_ids)
        self.assertIn("- Clemens PP. XIII,", facet_ids)
        # Facet dropdown also groups OCR-noisy Clemens under C rather than before A.
        self.assertGreater(facet_ids.index("! Clemens PP. XIII."), facet_ids.index("A. A. Lings"))
        self.assertLess(facet_ids.index("! Clemens PP. XIII."), facet_ids.index("’ GREGORIUS PP. XVI."))

    def test_python_and_js_reader_model_order_and_keys_are_in_exact_parity(self) -> None:
        built = _built_spine(self.SAMPLE_WORKS)
        files = reader.discovery_files(built, gzip_shards=False)
        py_ordered = [
            w["id"]
            for w in reader.expand_spine(json.loads(files["catalogue/0000.json"]))["works"]
        ]
        py_keys = {w["id"]: reader.author_sort_key(w["author"]) for w in self.SAMPLE_WORKS}

        js_result = _node_order_and_keys(self.SAMPLE_WORKS)
        self.assertEqual(js_result["ordered"], py_ordered)
        self.assertEqual(js_result["keys"], py_keys)
        # Filtering by the exact recorded OCR author string still selects the record.
        self.assertEqual(js_result["exactFilter"]["! Clemens PP. XIII."], ["w.clemens.bang"])
        self.assertEqual(js_result["exactFilter"]["; Clemens PP. XIII."], ["w.clemens.semi"])
        self.assertEqual(js_result["exactFilter"]["- Clemens PP. XIII,"], ["w.clemens.dash"])


if __name__ == "__main__":
    unittest.main()
