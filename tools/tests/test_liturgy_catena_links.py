"""Liturgy -> Catena links always address canonical Clementine Vulgate coordinates.

Tests both `source-choice-controls.js` (`extractMassCitations`) and
`reader-workspace.js` (`VULGATE_BIBLES`, `parseCitationRef`, `catenaHash`, and
DOM fallback) against synthetic edge cases and the generated propers corpus.
"""
from __future__ import annotations

import gzip
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BROWSER = ROOT / "src/web/browser"
NODE = shutil.which("node")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root  # noqa: E402


NODE_PROBE = r"""
const fs = require('fs'), path = require('path'), vm = require('vm');
const root = process.argv[1];
const input = JSON.parse(fs.readFileSync(0, 'utf8'));

globalThis.window = globalThis;
globalThis.document = require(path.join(root, 'scripts/lectern/dom.js')).document;
globalThis.location = { search: '', hash: '', href: 'https://example.test/liturgy/' };
globalThis.addEventListener = () => {};
vm.runInThisContext(fs.readFileSync(path.join(root, 'src/web/browser/shared/browser-core.js'), 'utf8'));

const T = globalThis.Triptych;
const controlsSource = fs.readFileSync(path.join(root, 'src/web/browser/liturgy/source-choice-controls.js'), 'utf8');
const start = controlsSource.indexOf('  function extractMassCitations(');
let depth = 0, end = -1, inFn = false;
for (let i = start; i < controlsSource.length; i += 1) {
  if (controlsSource[i] === '{') { depth += 1; inFn = true; }
  else if (controlsSource[i] === '}') { depth -= 1; if (inFn && depth === 0) { end = i + 1; break; } }
}
const extractMassCitations = vm.runInNewContext('(' + controlsSource.slice(start, end) + ')');
const Workspace = require(path.join(root, 'src/web/browser/liturgy/reader-workspace.js'));

const out = {};

if (input.extractCases) {
  out.extracted = input.extractCases.map(({ mass, bible }) =>
    extractMassCitations(T, mass, {}, bible)
  );
}

if (input.parseCases) {
  out.parsed = input.parseCases.map(([refText, bibleId, options]) =>
    Workspace.parseCitationRef(refText, bibleId, options)
  );
}

if (input.hashCases) {
  out.hashes = input.hashCases.map((citation) => Workspace.catenaHash(citation));
}

if (input.resolveCases) {
  out.resolved = input.resolveCases.map(([rawBook, bibleId]) =>
    Workspace.resolveBookToken(rawBook, bibleId)
  );
}

process.stdout.write(JSON.stringify(out));
"""


def run_probe(payload: dict) -> dict:
    done = subprocess.run(
        [NODE, "-e", NODE_PROBE, str(ROOT)],
        input=json.dumps(payload), capture_output=True, text=True, timeout=60,
    )
    if done.returncode:
        raise AssertionError(done.stderr)
    return json.loads(done.stdout)


@unittest.skipUnless(NODE, "node is required")
class ExtractMassCitationsTests(unittest.TestCase):
    def test_vulgate_loci_and_clementine_bounds_govern_catena_links(self) -> None:
        kjv = {"id": "king-james-version", "loci": "hebrew-unnumbered-titles"}
        douay = {"id": "douay-rheims", "loci": "vulgate"}
        mass = {
            "propers": [
                {
                    "name": "Responsorial Psalm",
                    "citations": [
                        # Hebrew Psalm 23 -> Vulgate Psalm 22; must not fall back to KJV chapter 23.
                        {
                            "ref": "Psalm 23:1-6",
                            "token": "Ps",
                            "loci": {
                                "vulgate": [{"chapter": 22, "first": 1, "last": 6}],
                                "hebrew": [{"chapter": 23, "first": 1, "last": 6}],
                                "hebrew-unnumbered-titles": [{"chapter": 23, "first": 1, "last": 6}],
                            },
                        },
                        # KJV deuterocanonical token SgThree must still link to canonical Dan 3.
                        {
                            "ref": "Daniel 3:68-74",
                            "token": "Dan",
                            "loci": {
                                "vulgate": [{"chapter": 3, "first": 68, "last": 74}],
                                "hebrew-unnumbered-titles": [{"chapter": 3, "first": 68, "last": 74}],
                            },
                            "edition_loci": {
                                "king-james-version": [{"book": "SgThree", "chapter": 1, "first": 46, "last": 52}],
                            },
                        },
                        # Psalm 115 uses Clementine 1-10 rather than Douay 10-19.
                        {
                            "ref": "Psalm 116:12-19",
                            "token": "Ps",
                            "loci": {
                                "vulgate": [{"chapter": 115, "first": 12, "last": 19}],
                                "hebrew": [{"chapter": 116, "first": 12, "last": 19}],
                            },
                            "edition_loci": {
                                "clementine-vulgate": [{"chapter": 115, "first": 3, "last": 10}],
                            },
                        },
                        # Open-ended cross-chapter span (last == null) omits verses instead of clamping hi = lo.
                        {
                            "ref": "Isaiah 52:13-53:12",
                            "token": "Is",
                            "loci": {
                                "vulgate": [
                                    {"chapter": 52, "first": 13, "last": None},
                                    {"chapter": 53, "first": None, "last": 12},
                                ],
                            },
                        },
                        # Non-contiguous verse list omits verses instead of widening to 34-43.
                        {
                            "ref": "Luke 1:34, 37-43",
                            "token": "Luke",
                            "loci": {
                                "vulgate": [
                                    {"chapter": 1, "first": 34, "last": 34},
                                    {"chapter": 1, "first": 37, "last": 43},
                                ],
                            },
                        },
                        # Absent canonical Vulgate loci (e.g. 4 Esdras or Hebrew-only refusal) emits no link.
                        {
                            "ref": "4 Esdras 2:34-35",
                            "token": "2Esdras",
                            "loci": {
                                "hebrew-unnumbered-titles": [{"chapter": 2, "first": 34, "last": 35}],
                            },
                            "refused": {"clementine-vulgate": "Not part of the Catholic canon."},
                        },
                        {
                            "ref": "Psalm 56:13-14",
                            "token": "Ps",
                            "loci": {"hebrew": [{"chapter": 56, "first": 13, "last": 14}]},
                        },
                    ],
                }
            ]
        }
        rows_kjv, rows_douay = run_probe({
            "extractCases": [
                {"mass": mass, "bible": kjv},
                {"mass": mass, "bible": douay},
            ]
        })["extracted"]

        self.assertEqual(
            [(r["book"], r["chapter"], r["verses"], r["bibleId"]) for r in rows_kjv],
            [
                ("Ps", 22, "1-6", "king-james-version"),
                ("Dan", 3, "68-74", "king-james-version"),
                ("Ps", 115, "3-10", "king-james-version"),
                ("Is", 52, "", "king-james-version"),
                ("Luke", 1, "", "king-james-version"),
            ],
        )
        self.assertEqual(
            [(r["book"], r["chapter"], r["verses"], r["bibleId"]) for r in rows_douay],
            [
                ("Ps", 22, "1-6", "douay-rheims"),
                ("Dan", 3, "68-74", "douay-rheims"),
                ("Ps", 115, "3-10", "douay-rheims"),
                ("Is", 52, "", "douay-rheims"),
                ("Luke", 1, "", "douay-rheims"),
            ],
        )

    def test_every_emitted_propers_citation_matches_catena_clementine_bounds(self) -> None:
        data = browser_data_root(ROOT)
        catena_bounds: dict[tuple[str, int], tuple[int, int]] = {}
        for path in (data / "structure/catena/scripture").glob("*.json"):
            doc = json.loads(path.read_text(encoding="utf-8"))
            token = doc["token"]
            for ch, entry in doc["chapters"].items():
                bounds = entry.get("canonical_bounds")
                if bounds:
                    catena_bounds[(token, int(ch))] = (bounds["first"], bounds["last"])
                else:
                    locus = entry["loci"]["vulgate"][0]
                    catena_bounds[(token, int(ch))] = (locus["first"], locus["last"])

        # Collect a representative set covering every distinct citation across all mass packs.
        seen_keys = set()
        unique_citations = []
        for pack_path in sorted((data / "structure/propers/mass-packs").rglob("*.json.gz")):
            pack = json.loads(gzip.decompress(pack_path.read_bytes()))
            for entry in pack.values():
                mass = entry.get("mass") if isinstance(entry, dict) else None
                if not isinstance(mass, dict):
                    continue
                for proper in mass.get("propers", []):
                    cits = list(proper.get("citations") or [])
                    for family in ("cycles", "weekday_cycles"):
                        for sub in (proper.get(family) or {}).values():
                            cits.extend(sub.get("citations") or [])
                    for citation in cits:
                        key = json.dumps(citation, sort_keys=True)
                        if key not in seen_keys:
                            seen_keys.add(key)
                            unique_citations.append(citation)

        kjv = {"id": "king-james-version", "loci": "hebrew-unnumbered-titles"}
        rows, = run_probe({
            "extractCases": [
                {"mass": {"propers": [{"name": "All", "citations": unique_citations}]}, "bible": kjv}
            ]
        })["extracted"]

        self.assertGreater(len(rows), 1000)
        for row in rows:
            pair = (row["book"], row["chapter"])
            self.assertIn(pair, catena_bounds, f"Non-canonical Catena link emitted: {row}")
            if row["verses"]:
                lo_b, hi_b = catena_bounds[pair]
                parts = [int(p) for p in row["verses"].split("-")]
                lo, hi = parts[0], parts[-1]
                self.assertGreaterEqual(lo, lo_b, row)
                self.assertLessEqual(hi, hi_b, row)
                self.assertLessEqual(lo, hi, row)


@unittest.skipUnless(NODE, "node is required")
class ReaderWorkspaceDomFallbackTests(unittest.TestCase):
    def test_cpdv_uses_vulgate_book_numbering(self) -> None:
        resolved = run_probe({
            "resolveCases": [
                ["1 Kings", "catholic-public-domain-version"],
                ["2 Kings", "catholic-public-domain-version"],
                ["1 Kings", "king-james-version"],
                ["2 Kings", "king-james-version"],
            ]
        })["resolved"]
        self.assertEqual(resolved, ["1Kings", "2Kings", "3Kings", "4Kings"])

    def test_parse_citation_ref_guards_cross_chapter_non_contiguous_and_hebrew_psalms(self) -> None:
        parsed = run_probe({
            "parseCases": [
                # Cross-chapter span must NOT produce bogus verses="13-53".
                ["Isaiah 52:13-53:12", "douay-rheims"],
                # Non-contiguous verse list must NOT silently widen to "34-43".
                ["Luke 1:34, 37-43", "douay-rheims"],
                # Valid single range (with or without part-verse letters) works.
                ["John 14:23-31", "douay-rheims"],
                ["John 14:23a-31b", "douay-rheims"],
                # Raw Hebrew Psalm in non-Vulgate Bible is refused.
                ["Psalm 23:1-6", "king-james-version"],
                ["Psalm 23:1-6", "world-english-bible-catholic"],
                # Explicit (Hebrew) Psalm label is refused even under a Vulgate Bible.
                ["Psalm 23:1-6 (Hebrew)", "douay-rheims"],
                # Postconciliar unmarked Psalm ref in DOM fallback is refused.
                ["Psalm 23:1-6", "douay-rheims", {"calendar": "postconciliar"}],
                # Explicit (Vulgate) Psalm label or 1962 Vulgate Bible works.
                ["Psalm 22:1-6", "douay-rheims"],
                ["Psalm 22:1-6", "catholic-public-domain-version"],
                ["Psalm 118:4-5 (Vulgate)", "douay-rheims", {"calendar": "postconciliar"}],
                # Douay Psalm 115 / 147 omits out-of-Clementine-range verses.
                ["Psalm 115:10-19", "douay-rheims"],
                ["Psalm 147:12-20", "catholic-public-domain-version"],
            ]
        })["parsed"]
        self.assertEqual(parsed, [
            {"book": "Is", "chapter": 52, "verses": "", "bibleId": "douay-rheims"},
            {"book": "Luke", "chapter": 1, "verses": "", "bibleId": "douay-rheims"},
            {"book": "John", "chapter": 14, "verses": "23-31", "bibleId": "douay-rheims"},
            {"book": "John", "chapter": 14, "verses": "23-31", "bibleId": "douay-rheims"},
            None,
            None,
            None,
            None,
            {"book": "Ps", "chapter": 22, "verses": "1-6", "bibleId": "douay-rheims"},
            {"book": "Ps", "chapter": 22, "verses": "1-6", "bibleId": "catholic-public-domain-version"},
            {"book": "Ps", "chapter": 118, "verses": "4-5", "bibleId": "douay-rheims"},
            {"book": "Ps", "chapter": 115, "verses": "", "bibleId": "douay-rheims"},
            {"book": "Ps", "chapter": 147, "verses": "", "bibleId": "catholic-public-domain-version"},
        ])

    def test_catena_hash_omits_malformed_or_non_contiguous_verses(self) -> None:
        hashes = run_probe({
            "hashCases": [
                {"book": "Is", "chapter": 52, "verses": "13-53:12", "bibleId": "douay-rheims"},
                {"book": "Luke", "chapter": 1, "verses": "34, 37-43", "bibleId": "douay-rheims"},
                {"book": "John", "chapter": 14, "verses": "23-31", "bibleId": "douay-rheims"},
            ]
        })["hashes"]
        self.assertEqual(hashes, [
            "book=Is&chapter=52&bible=douay-rheims",
            "book=Luke&chapter=1&bible=douay-rheims",
            "book=John&chapter=14&bible=douay-rheims&verses=23-31",
        ])


if __name__ == "__main__":
    unittest.main()
