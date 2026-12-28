"""Tests for the unified parallel Mass Git repository emitter and governance."""
from __future__ import annotations

import copy
import hashlib
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest
from unittest import mock

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tools" / "tests"))

import _eucharistic_history as history
import _eucharistic_texts as texts
import _parallel_mass_repo as parallel


def load_act_tool():
    loader = importlib.machinery.SourceFileLoader(
        "act_history_parallel_repo_test", str(ROOT / "tools" / "act-history")
    )
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def _minimal_holy_week_toml(slice_name: str = "roman-holy-week", extra: str = "") -> str:
    return f'''acts_schema = 1
record_type = "liturgical-act-history"
slice = "{slice_name}"
recorded_on = "2026-08-01"

[[lines]]
id = "typica"
label = "Roman typical editions"
note = "Synthetic fixture Roman line."

[[lines]]
id = "exempt-uses"
label = "Uses exempted by Quo primum"
note = "Synthetic fixture exempt-uses line."

[[acts]]
id = "quo-primum-1570"
line = "typica"
kind = "promulgation"
station_kind = "promulgated"
date = "1570-07-14"
title = "Quo primum promulgates the Roman Missal"
authority = "Pius V"
instrument = "Bull Quo primum tempore"
citation = "Fixture citation 1570"
act_citation = "cited-in-corpus"
read_from = "ocr-only"
root_basis = "Fixture root."
effect = "Establishes fixture base."
effect_established = true

[[acts]]
id = "quo-primum-exemption-1570"
line = "exempt-uses"
kind = "exemption"
station_kind = "promulgated"
date = "1570-07-14"
parents = ["quo-primum-1570"]
parent_kind = "act-states-it"
parent_basis = "Same bull, exemption clause."
title = "Quo primum exempts two-hundred-year uses"
authority = "Pius V"
instrument = "Bull Quo primum tempore"
citation = "Fixture citation 1570"
act_citation = "cited-in-corpus"
read_from = "ocr-only"
effect = "Exempts historic uses."
effect_established = true

[[acts]]
id = "editio-typica-1962"
line = "typica"
kind = "revision"
station_kind = "promulgated"
date = "1962-06-23"
parents = ["quo-primum-1570"]
parent_kind = "act-states-it"
parent_basis = "Fixture descent."
title = "The 1962 typical edition"
authority = "John XXIII"
instrument = "Fixture decree"
citation = "Fixture citation 1962"
act_citation = "cited-in-corpus"
read_from = "ocr-only"
effect = "Updates fixture unit."
effect_established = true

[[witnesses]]
id = "rome-1570-fixture"
label = "Rome 1570 fixture printing"
language = "la"
printed = "Rome, 1570"
attests = "quo-primum-1570"
attests_kind = "explicit"
attests_basis = "Fixture witness."
read_from = "ocr-only"
rights = "public-domain"
rights_basis = "Printed 1570, US public domain."

[[masses]]
id = "sabbato-sancto"
title = "Sabbato Sancto"
day = "Saturday of Holy Week"
hour = "in the morning"
at = "quo-primum-1570"

[[units]]
id = "hw.collect"
mass = "sabbato-sancto"
slot = "oratio"
name = "Oratio"
incipit = "Deus, qui hanc sacratissimam noctem"
text = "Deus, qui hanc sacratissimam noctem gloria Dominicae resurrectionis illustras."
order = 1
read_from = "ocr-only"
at = "quo-primum-1570"
{extra}
'''


class AtlasCitationTests(unittest.TestCase):
    def test_upload_url_does_not_hide_local_paths_or_other_forbidden_material(self):
        path = "atlas/stages/example.json"
        url = "https://parish.example.org/home/wp-content/uploads/2018/11/history.pdf"
        scan = parallel._forbidden_global_marker
        self.assertIsNone(scan(path, json.dumps({"url": url})))
        for other in ("/home/wp-content/uploads/2018/", "file:///home/researcher/scan.pdf",
                      "/Users/researcher/scan.pdf", url + "?from=/home/researcher/file"):
            with self.subTest(other=other):
                self.assertEqual("machine-home-path", scan(path, json.dumps([{"url": url}, {"url": other}])))
        self.assertEqual("machine-home-path", scan("text/sample.txt", json.dumps({"url": url})))
        self.assertEqual("machine-home-path", scan(path, json.dumps({"note": url})))
        self.assertEqual("private-key-material", scan(path, json.dumps(
            {"url": url, "note": "-----BEGIN PRIVATE KEY-----"})))


class ChronologicalEpochTests(unittest.TestCase):
    def test_chronological_epoch_shifts_by_10000_years_and_is_strictly_monotone(self):
        dates = [
            (400, 1, 1),
            (800, 1, 1),
            (1481, 9, 22),
            (1570, 7, 14),
            (1600, 2, 29),
            (1604, 7, 7),
            (1962, 6, 23),
            (1970, 3, 26),
            (2023, 2, 20),
        ]
        stamps = [parallel.chronological_epoch(*d) for d in dates]
        for earlier, later in zip(stamps, stamps[1:]):
            self.assertLess(earlier, later)
        for ts in stamps:
            self.assertGreater(ts, 0)
        # Verify exact parity with tools/act-history:stamp() (+10,000 years, noon UTC).
        act_tool = load_act_tool()
        for y, m, d in dates:
            expected_raw = int(act_tool.stamp(f"{y:04d}-{m:02d}-{d:02d}").split()[0])
            self.assertEqual(expected_raw, parallel.chronological_epoch(y, m, d))

    def test_same_day_parent_tiebreak_stays_monotonic(self):
        parent_ts = parallel.chronological_epoch(1570, 7, 14)
        child_ts = parallel.chronological_epoch(1570, 7, 14, min_ts=parent_ts)
        next_day_ts = parallel.chronological_epoch(1570, 7, 15)
        self.assertEqual(parent_ts + 1, child_ts)
        self.assertLess(child_ts, next_day_ts)


class GitRepositoryMetadataTests(unittest.TestCase):
    def test_lineage_chains_strip_years_and_disambiguate_forks(self):
        versions = [
            {"id": "mozarabic-1500-benedictio-panis", "parents": []},
            {"id": "mozarabic-1755-benedictio-panis", "parents": [{"version_id": "mozarabic-1500-benedictio-panis"}]},
            {"id": "mozarabic-1804-benedictio-panis", "parents": [{"version_id": "mozarabic-1755-benedictio-panis"}]},
            {"id": "roman-1570-canon-missae", "parents": []},
            {"id": "roman-1604-canon-missae", "parents": [{"version_id": "roman-1570-canon-missae"}]},
            {"id": "roman-1635-canon-missae", "parents": [{"version_id": "roman-1570-canon-missae"}]},
            {"id": "paris-1481-canon-missae", "parents": []},
        ]
        chains = history.derive_lineage_chains(
            versions,
            {
                "mozarabic-1804-benedictio-panis": "western-non-roman",
                "roman-1604-canon-missae": "roman-curial",
                "roman-1635-canon-missae": "roman-curial",
            },
        )
        # Single chain collapses year cleanly.
        self.assertIn("mozarabic-benedictio-panis", chains)
        self.assertEqual(
            ["mozarabic-1500-benedictio-panis", "mozarabic-1755-benedictio-panis", "mozarabic-1804-benedictio-panis"],
            chains["mozarabic-benedictio-panis"]["versions"],
        )
        self.assertEqual("lineage/mozarabic-benedictio-panis", chains["mozarabic-benedictio-panis"]["branch"])
        # Forked tips with colliding stripped slug disambiguate to full tip IDs.
        self.assertIn("roman-1604-canon-missae", chains)
        self.assertIn("roman-1635-canon-missae", chains)
        self.assertNotIn("roman-canon-missae", chains)
        # Isolated roots produce no lineage branch.
        self.assertNotIn("paris-1481-canon-missae", chains)
        self.assertNotIn("paris-canon-missae", chains)

    def test_stage_history_projection_propagates_git_repository(self):
        payload = {
            "scope_ref": "fixture",
            "counts": {},
            "stage_history": {"traditions": [], "stages": [], "transitions": [], "gaps": [], "sources": [], "dossiers": [], "inputs": []},
            "comparisons": [],
            "entries": [],
            "git_repository": {
                "slug": "spincyc/acta-missalis",
                "url": "https://github.com/spincyc/acta-missalis",
                "default_branch": "main",
            },
        }
        thin = history.stage_history_projection(payload)
        self.assertEqual(payload["git_repository"], thin["git_repository"])
        del payload["git_repository"]
        thin_without = history.stage_history_projection(payload)
        self.assertNotIn("git_repository", thin_without)

    def test_build_git_repository_metadata_uses_main_and_atlas_branches(self):
        data = {
            "text_sets": [
                {"id": "mozarabic-1500-benedictio-panis", "adapter": "native-book:mozarabic-1500-benedictio-panis"},
            ],
            "text_versions": [
                {"id": "mozarabic-1500-benedictio-panis", "text_set": "mozarabic-1500-benedictio-panis", "parents": []},
            ],
        }
        stage_history = {
            "stages": [
                {
                    "id": "mozarabic-stage-1500",
                    "tradition_id": "mozarabic",
                    "text_binding": "native-book:mozarabic-1500-benedictio-panis",
                }
            ]
        }
        taxonomy = {"traditions": {"mozarabic": {"rite_family": "western-non-roman"}}}
        meta = history.build_git_repository_metadata(data, stage_history, taxonomy, [])
        self.assertEqual("main", meta["default_branch"])
        self.assertEqual("atlas", meta["atlas_branch"])
        self.assertEqual("main", meta["act_branches"]["latin-missal"])
        self.assertEqual("acts/roman-holy-week/typica", meta["act_branches"]["roman-holy-week"])
        self.assertEqual("acts/eastern-liturgies/byzantine-roman-greek", meta["act_branches"]["eastern-liturgies"])
        self.assertEqual(
            "https://github.com/spincyc/acta-missalis/tree/atlas/editions/western-non-roman/mozarabic-1500-benedictio-panis",
            meta["version_branches"]["mozarabic-1500-benedictio-panis"]["browse_url"],
        )

    def test_reconstruction_year_prefers_historical_date_over_non_gregorian_target_text(self):
        payload = {
            "target_date": "Ethiopian year 1907 (1914/15)",
            "historical_date": {"start_year": 1914, "end_year": 1915, "kind": "publication", "label": "1914-1915"},
        }
        self.assertEqual(1914, parallel._reconstruction_year(payload))
        self.assertEqual("1914-1915", parallel._reconstruction_date_prefix(payload))


class ParallelMassRepoFixtureTests(unittest.TestCase):
    """End-to-end fixture tests covering rights, GC, commit-graph, determinism, and push."""

    @classmethod
    def setUpClass(cls):
        cls.act_tool = load_act_tool()

    def setUp(self):
        from test_eucharistic_texts import AdapterBoundaryTests, native_fixture

        AdapterBoundaryTests.setUp(self)
        self.first = native_fixture(self, "mozarabic-1500-benedictio-panis", "Benedictio panis prior.")
        self.first[0]["date"].update(label="1500 Toledo publication", start_year=1500, end_year=1500)
        self.first[0]["stage_ids"] = ["fixture-dossier-stage-1500"]
        self.first[3]()

        self.second = native_fixture(self, "mozarabic-1755-benedictio-panis", "Benedictio panis secunda.")
        self.second[0]["date"].update(label="1755 Rome publication", start_year=1755, end_year=1755)
        self.second[0]["stage_ids"] = ["fixture-dossier-stage-1755"]
        self.second[3]()

        self.parentage = {
            "schema_version": 1,
            "record_type": "eucharistic-text-parentage",
            "id": "mozarabic-1500-1755-fixture",
            "title": "Fixture parentage 1500 to 1755",
            "status": "verified",
            "historical_parentage": "established",
            "git_parent_authorized": True,
            "text_inheritance": False,
            "kind": "republication",
            "parent_binding_sha256": self.first[2]["binding_sha256"],
            "child_binding_sha256": self.second[2]["binding_sha256"],
            "reviewer": "fixture-reviewer",
            "checked_on": "2026-10-20",
            "basis": "Fixture edition-level republication.",
            "scope": "Bounded fixture text.",
            "evidence": self.first[0]["date"]["evidence"],
        }
        parentage_rel = f"{texts.NATIVE_BOOK_DIRECTORY}/support/mozarabic-fixture-parentage.json"
        (self.root / parentage_rel).write_text(json.dumps(self.parentage), encoding="utf-8")

        # Write two liturgical act slices.
        inv_dir = self.root / "src/sources/inventories"
        inv_dir.mkdir(parents=True, exist_ok=True)
        (inv_dir / "roman-holy-week-acts-v1.toml").write_text(_minimal_holy_week_toml("roman-holy-week"), encoding="utf-8")
        latin_extra = '''
[withheld]
holy-see-post-1929 = "a text of the 1970 typical edition, which this project may read and may not publish"

[[acts]]
id = "missale-romanum-1970"
line = "typica"
kind = "promulgation"
station_kind = "promulgated"
date = "1970-03-26"
parents = ["editio-typica-1962"]
parent_kind = "act-states-it"
parent_basis = "Fixture postconciliar act."
title = "The 1970 typical edition"
authority = "Paul VI"
instrument = "Missale Romanum 1970"
citation = "Fixture citation 1970"
act_citation = "cited-in-corpus"
read_from = "ocr-only"
effect = "Revises fixture unit with withheld text."
effect_established = true

[[witnesses]]
id = "typica-1970-fixture"
label = "Missale Romanum 1970 fixture"
language = "la"
printed = "Vatican City, 1970"
attests = "missale-romanum-1970"
attests_kind = "explicit"
attests_basis = "Fixture witness."
read_from = "ocr-only"
rights = "holy-see-post-1929"
rights_basis = "Post-1929 Holy See publication; words withheld."

[[departures]]
act = "missale-romanum-1970"
unit = "hw.collect"
kind = "replaced"
incipit = ""
text = ""
withheld = "holy-see-post-1929"
basis = "Fixture withholding departure."
'''
        (inv_dir / "latin-missal-acts-v1.toml").write_text(
            _minimal_holy_week_toml("latin-missal", extra=latin_extra), encoding="utf-8"
        )
        eastern_toml = '''acts_schema = 1
vocabulary = "eastern-liturgy"
record_type = "liturgical-act-history"
slice = "eastern-liturgies"
identity = "Eastern Catholic liturgies act tracer <act-history@triptych.invalid>"
recorded_on = "2026-12-08"

[[lines]]
id = "byzantine-roman-greek"
label = "Byzantine Greek (Rome)"
note = "Fixture Eastern Catholic liturgical act line."

[[acts]]
id = "greek-ex-quo-primum-1756"
line = "byzantine-roman-greek"
station_kind = "promulgated"
kind = "encyclical"
date = "1756-03-01"
authority = "Benedict XIV"
instrument = "Apostolic Constitution Ex quo primum"
title = "Benedict XIV approves the 1754 Roman Greek Euchologion"
parents = []
root_basis = "Fixture Eastern root."
act_citation = "cited-externally"
citation = "Benedict XIV, Ex quo primum, 1 March 1756."
read_from = "not-read"
effect = "Approves the 1754 Roman Greek Euchologion; no encoded unit departures in this fixture."
effect_established = false
'''
        (inv_dir / "eastern-liturgies-acts-v1.toml").write_text(eastern_toml, encoding="utf-8")

        # Write a bounded non-native witness file & routing inventory.
        self.recon_text = "Oratio prima reconstructionis.\n"
        (self.root / "recon.txt").write_text(self.recon_text, encoding="utf-8")
        self.recon_payload = {
            "adapter_id": "fixture-recon",
            "title": "Fixture bounded reconstruction (1861)",
            "target_date": "1861",
            "witness_date": "1861",
            "reviewed_on": "2026-10-20",
            "scope": {"whole_book_complete": False, "status": "bounded-fixture"},
            "counts": {"units": 1},
            "sources": [
                {
                    "id": "edition.fixture.1861",
                    "record_type": "edition",
                    "title": "Fixture 1861 Missal",
                    "publication": "Philadelphia, 1861",
                    "rights_status": "public-domain",
                    "rights_jurisdiction": "United States",
                    "rights_basis": "Published 1861 in the United States.",
                }
            ],
            "inputs": [history.fingerprint(self.root, self.root / "recon.txt")],
            "units": [
                {
                    "unit_id": "unit.fixture.recon.collect",
                    "text": self.recon_text,
                    "text_sha256": hashlib.sha256(self.recon_text.encode()).hexdigest(),
                    "division": "ordinary",
                    "element_key": "collect",
                    "source_order": 1,
                    "language": "la",
                    "publication": {"status": "permitted", "surfaces": ["public-git"]},
                }
            ],
        }

        self.source = inv_dir / "catholic-eucharistic-history-v1.toml"
        self.source.write_text(
            f'''schema_version = 1
record_type = "catholic-eucharistic-history"
scope_ref = "fixture-scope"

[[act_slices]]
id = "latin-missal"
path = "src/sources/inventories/latin-missal-acts-v1.toml"

[[act_slices]]
id = "eastern-liturgies"
path = "src/sources/inventories/eastern-liturgies-acts-v1.toml"

[[text_sets]]
id = "mozarabic-1500-benedictio-panis"
adapter = "native-book:mozarabic-1500-benedictio-panis"

[[text_sets]]
id = "mozarabic-1755-benedictio-panis"
adapter = "native-book:mozarabic-1755-benedictio-panis"

[[text_sets]]
id = "cummiskey-1861-fixture"
adapter = "fixture-recon"

[[text_versions]]
id = "mozarabic-1500-benedictio-panis"
text_set = "mozarabic-1500-benedictio-panis"
parents = []

[[text_versions]]
id = "mozarabic-1755-benedictio-panis"
text_set = "mozarabic-1755-benedictio-panis"
parents = [{{version_id = "mozarabic-1500-benedictio-panis", evidence_path = "{parentage_rel}"}}]
''',
            encoding="utf-8",
        )

    def record(self, *args, **kwargs):
        from test_eucharistic_texts import AdapterBoundaryTests
        return AdapterBoundaryTests.record(self, *args, **kwargs)

    def artifact(self, *args, **kwargs):
        from test_eucharistic_texts import AdapterBoundaryTests
        return AdapterBoundaryTests.artifact(self, *args, **kwargs)

    def _adapter_loader(self, adapter_id: str, root: Path) -> dict:
        if adapter_id == "fixture-recon":
            return copy.deepcopy(self.recon_payload)
        return texts.load_adapter(adapter_id, root)

    def _publish(self, out_name: str = "acta.git", adapter_loader=None, **kwargs) -> dict:
        supported = set(texts.adapter_ids(self.root)) | {"fixture-recon"}
        with mock.patch.object(texts, "_load_library", return_value=self.library):
            return parallel.publish_repo(
                self.source,
                self.root,
                self.root / out_name,
                act_tool=self.act_tool,
                adapter_loader=adapter_loader or self._adapter_loader,
                supported_adapters=supported,
                **kwargs,
            )

    def test_full_build_structure_gc_commit_graph_and_determinism(self):
        result = self._publish(verify_determinism=True, verify_gc=True)
        repo = self.root / "acta.git"
        self.assertEqual("ok", result["status"])
        self.assertEqual("refs/heads/main", result["head"])
        self.assertEqual("refs/heads/atlas", result["atlas_branch"])
        self.assertEqual("year-shift-10000-v1", result["timestamp_policy"])
        self.assertEqual(3, result["main_commits"])
        self.assertEqual("clean", result["leak_scan"]["status"])
        self.assertEqual(1, result["leak_scan"]["withheld_banners_verified"])
        self.assertTrue(result["determinism_verification"]["deterministic"])
        self.assertFalse(result["gc_verification"]["gc_write_commit_graph"])
        self.assertFalse(result["gc_verification"]["commit_graph_present"])
        self.assertEqual("clean", result["gc_verification"]["fsck_after_gc"])
        self.assertIn("1970-03-26", result["gc_verification"]["main_date_order_check"])
        self.assertIn("1570-07-14", result["gc_verification"]["main_date_order_check"])
        self.assertIn("1962", result["gc_verification"]["date_order_check"])

        refs = set(parallel._git(repo, "for-each-ref", "--format=%(refname)").decode().splitlines())
        for expected in (
            "refs/heads/main",
            "refs/heads/atlas",
            "refs/heads/acts/roman-holy-week/typica",
            "refs/heads/acts/roman-holy-week/exempt-uses",
            "refs/heads/typica",
            "refs/heads/exempt-uses",
            "refs/heads/acts/latin-missal/typica",
            "refs/heads/acts/eastern-liturgies/byzantine-roman-greek",
            "refs/heads/version/mozarabic-1500-benedictio-panis",
            "refs/heads/version/mozarabic-1755-benedictio-panis",
            "refs/heads/lineage/mozarabic-benedictio-panis",
            "refs/heads/reconstruction/cummiskey-1861-fixture",
            "refs/heads/reconstruction/mozarabic-1500-benedictio-panis",
            "refs/tags/act/roman-holy-week/quo-primum-1570",
            "refs/tags/act/latin-missal/missale-romanum-1970",
            "refs/tags/act/eastern-liturgies/greek-ex-quo-primum-1756",
            "refs/tags/witness/mozarabic-1500-benedictio-panis",
            "refs/tags/witness/mozarabic-1755-benedictio-panis",
        ):
            self.assertIn(expected, refs, expected)

        # Default branch `main` points directly to the promulgated Roman Missal `typica` DAG
        # with individual commits carrying +10,000-year shifted promulgation dates.
        self.assertEqual(
            parallel._git(repo, "rev-parse", "refs/heads/main"),
            parallel._git(repo, "rev-parse", "refs/heads/acts/latin-missal/typica"),
        )
        main_log = parallel._git(
            repo, "log", "--format=%ad|%s", "--date=short", "refs/heads/main"
        ).decode().splitlines()
        self.assertEqual(
            [
                "11970-03-26|1970-03-26  The 1970 typical edition",
                "11962-06-23|1962-06-23  The 1962 typical edition",
                "11570-07-14|1570-07-14  Quo primum promulgates the Roman Missal",
            ],
            main_log,
        )
        # README, LICENSE, and THIRD_PARTY.md stay byte-identical across ALL commits on `main`.
        main_oids = parallel._git(repo, "rev-list", "refs/heads/main").decode().splitlines()
        self.assertEqual(3, len(main_oids))
        for required in ("README.md", "LICENSE", "THIRD_PARTY.md"):
            blob_oids = {
                parallel._git(repo, "rev-parse", f"{cid}:{required}").decode().strip()
                for cid in main_oids
            }
            self.assertEqual(1, len(blob_oids), f"{required} changed across commits on main")

        # Every emitted branch README states year-shift-10000-v1 and the commit-graph warning + repair steps.
        for sample_ref in (
            "main",
            "atlas",
            "acts/roman-holy-week/typica",
            "version/mozarabic-1500-benedictio-panis",
            "reconstruction/cummiskey-1861-fixture",
            "reconstruction/mozarabic-1500-benedictio-panis",
        ):
            ref_readme = parallel._git(repo, "show", f"{sample_ref}:README.md").decode()
            self.assertIn("year-shift-10000-v1", ref_readme, sample_ref)
            self.assertIn("git config gc.writeCommitGraph false", ref_readme, sample_ref)
            self.assertIn("objects/info/commit-graph", ref_readme, sample_ref)
            self.assertNotIn("fixed synthetic value", ref_readme, sample_ref)

        # Compatibility branch matches acts/roman-holy-week/typica exactly.
        self.assertEqual(
            parallel._git(repo, "rev-parse", "refs/heads/typica"),
            parallel._git(repo, "rev-parse", "refs/heads/acts/roman-holy-week/typica"),
        )

        # Verified lineage branch is a genuine multi-commit Git parent chain.
        tip_oid = parallel._git(repo, "rev-parse", "refs/heads/lineage/mozarabic-benedictio-panis").decode().strip()
        v1_oid = parallel._git(repo, "rev-parse", "refs/heads/version/mozarabic-1500-benedictio-panis").decode().strip()
        v2_oid = parallel._git(repo, "rev-parse", "refs/heads/version/mozarabic-1755-benedictio-panis").decode().strip()
        self.assertEqual(tip_oid, v2_oid)
        self.assertEqual(v1_oid, parallel._git(repo, "rev-parse", f"{tip_oid}^").decode().strip())

        # Every branch has LICENSE and THIRD_PARTY.md at its root.
        for ref in sorted(r for r in refs if r.startswith("refs/heads/")):
            top = {row.split("\t", 1)[1] for row in parallel._git(repo, "ls-tree", ref).decode().splitlines() if "\t" in row}
            self.assertIn("LICENSE", top, ref)
            self.assertIn("THIRD_PARTY.md", top, ref)

        # Check main branch README/LICENSE/THIRD_PARTY and atlas branch manifest/editions.
        main_readme = parallel._git(repo, "show", "main:README.md").decode()
        self.assertIn("spincyc/acta-missalis", main_readme)
        self.assertIn("year-shift-10000-v1", main_readme)
        self.assertIn("git config gc.writeCommitGraph false", main_readme)
        self.assertIn("NOTHING MOVES BETWEEN THIS REPOSITORY AND ANOTHER", main_readme)
        self.assertIn("lineage/mozarabic-benedictio-panis", main_readme)
        self.assertIn("/tree/atlas/editions/western-non-roman/mozarabic-1500-benedictio-panis/README.md", main_readme)
        self.assertIn("https://spincyc.github.io/triptych/history/", main_readme)

        license_text = parallel._git(repo, "show", "main:LICENSE").decode()
        self.assertIn("CC BY 4.0", license_text)
        self.assertIn("not** licensed or relicensed", license_text)
        self.assertIn("United States Public Domain", license_text)

        third_party_text = parallel._git(repo, "show", "main:THIRD_PARTY.md").decode()
        self.assertIn("typica-1970-fixture", third_party_text)
        self.assertIn("holy-see-post-1929", third_party_text)
        self.assertIn("edition.fixture.1861", third_party_text)

        manifest = json.loads(parallel._git(repo, "show", "atlas:atlas/manifest.json").decode())
        self.assertEqual(parallel.SCHEMA, manifest["schema"])
        self.assertEqual(10000, manifest["repository"]["year_shift"])
        self.assertEqual("atlas", manifest["repository"]["atlas_branch"])
        self.assertEqual(
            parallel._git(repo, "rev-parse", "refs/heads/main").decode().strip(),
            manifest["refs"]["refs/heads/main"],
        )
        self.assertEqual(v2_oid, manifest["refs"]["refs/heads/lineage/mozarabic-benedictio-panis"])

        # Browseable native edition lives on `atlas`.
        browse_readme = parallel._git(
            repo, "show", "atlas:editions/western-non-roman/mozarabic-1500-benedictio-panis/README.md"
        ).decode()
        self.assertIn("Visual Git Diffing", browse_readme)

    def _mass_inventory(self):
        inventory = self.root / parallel.mass_history.INVENTORY
        inventory.write_text('''schema_version = 1
record_type = "mass-text-evolution"
default_use = "mozarabic"

[comparison_form]
id = "mass-comparison-form/v1"

[[uses]]
id = "mozarabic"
title = "The Mozarabic Mass"
about = "A fixture."
section = "blessing-of-bread"

[[uses.states]]
id = "1500"
date = "1500"
texts = ["mozarabic-1500-benedictio-panis"]
change = "The first printing"

[[uses.states]]
id = "1755"
date = "1755"
parent = "1500"
texts = ["mozarabic-1755-benedictio-panis"]
change = "One word gives way to another"
shows = ["-prior", "+secunda"]
''', encoding="utf-8")

    def test_mass_refs_stand_beside_the_act_graph_on_main(self):
        self._mass_inventory()
        result = self._publish()
        read = lambda *args: parallel._git(self.root / "acta.git", *args).decode()
        self.assertEqual("refs/heads/main", result["head"])
        self.assertEqual(["mass/mozarabic"], result["mass_branches"])
        self.assertEqual(read("rev-parse", "main"), read("rev-parse", "acts/latin-missal/typica"))
        self.assertEqual(["1755: One word gives way to another", "1500: The first printing"],
                         read("log", "--format=%s", "mass/mozarabic").splitlines())
        readme = read("show", "main:README.md")
        self.assertLess(readme.index("## See the Mass Change"), readme.index("## At a Glance"))
        self.assertIn("git log -p mass/mozarabic -- ORDO-MISSAE.txt", readme)
        self.assertIn("git log --oneline --graph main acts/latin-missal/usus-antiquior", readme)
        self.assertNotIn("The same commits as `mass/roman`", readme)

    def test_the_act_commits_on_main_may_carry_the_checked_text(self):
        self._mass_inventory()
        inventory = self.root / parallel.mass_history.INVENTORY
        before = self._publish("plain.git")
        inventory.write_text(inventory.read_text(encoding="utf-8")
                             .replace('about = "A fixture."', 'about = "A fixture."\non_act_commits = true')
                             .replace('id = "1500"\ndate = "1500"', 'id = "1500"\ndate = "1500"\nprinted_under = "latin-missal/quo-primum-1570"')
                             .replace('id = "1755"\ndate = "1755"', 'id = "1755"\ndate = "1755"\nprinted_under = "latin-missal/editio-typica-1962"'),
                             encoding="utf-8")
        result = self._publish(verify_determinism=True)
        read = lambda *args, repo="acta.git": parallel._git(self.root / repo, *args).decode()
        self.assertEqual(4, result["leak_scan"]["mass_text"]["act_commits_with_text"])
        self.assertEqual(before["main_commits"], result["main_commits"])
        # The graph is the same graph: subjects, dates and shape.
        shape = ("log", "--topo-order", "--format=%s %at", "main")
        self.assertEqual(read(*shape, repo="plain.git"), read(*shape))
        self.assertEqual("", read("log", "--format=%s", "main", "--", "ORDO-MISSAE.txt", repo="plain.git"))
        self.assertEqual(["1962-06-23  The 1962 typical edition", "1570-07-14  Quo primum"],
                         [line.split(" promulgates")[0] for line in read("log", "--format=%s", "main", "--", "ORDO-MISSAE.txt").splitlines()])
        self.assertEqual(read("show", "mass/mozarabic:ORDO-MISSAE.txt"), read("show", "main:ORDO-MISSAE.txt"))
        self.assertIn("does not mean that nothing changed", read("log", "-1", "--format=%B", "main"))

    @mock.patch.dict(history.PUBLISHED_ACT_BRANCHES, {"latin-missal": "acts/latin-missal/typica"})
    def test_main_is_the_text_of_the_mass_when_the_act_graph_is_published_elsewhere(self):
        self._mass_inventory()
        result = self._publish(verify_determinism=True, verify_gc=True)
        repo = self.root / "acta.git"
        read = lambda *args: parallel._git(repo, *args).decode()
        self.assertEqual("refs/heads/main", result["head"])
        self.assertEqual(["mass/mozarabic"], result["mass_branches"])
        self.assertEqual("clean", result["leak_scan"]["mass_text"]["status"])
        # `main` is the Mass text; the act graph is whole on its own ref.
        self.assertEqual(read("rev-parse", "main"), read("rev-parse", "mass/mozarabic"))
        self.assertEqual(["1755: One word gives way to another", "1500: The first printing"],
                         read("log", "--format=%s", "main").splitlines())
        self.assertIn("1970-03-26  The 1970 typical edition", read("log", "--format=%s", "acts/latin-missal/typica"))
        # `git log -p main` shows the word that changed and no apparatus.
        self.assertNotIn("README.md", read("diff", "--name-only", "main~1", "main"))
        changed = [line for line in read("diff", "-U0", "main~1", "main", "--", "ORDO-MISSAE.txt").splitlines()
                   if line[:1] in "+-" and line[:3] not in ("+++", "---")]
        self.assertEqual(["-    benedictio panis prior", "+    benedictio panis secunda"], changed)
        readme = read("show", "main:README.md")
        self.assertIn("## See the Mass Change", readme)
        self.assertIn("git log --oneline --graph acts/latin-missal/typica acts/latin-missal/usus-antiquior", readme)
        manifest = json.loads(read("show", "atlas:atlas/manifest.json"))
        self.assertEqual((1, 2), (manifest["counts"]["mass_branches"], manifest["counts"]["mass_states"]))
        self.assertEqual(read("rev-parse", "main").strip(), manifest["refs"]["refs/heads/main"])

    def test_canon_law_slice_is_unconditionally_refused(self):
        law_path = self.root / "src/sources/inventories/canon-law-acts-v1.toml"
        law_path.write_text(
            '''acts_schema = 1
vocabulary = "law"
slice = "code-of-canon-law"
[[lines]]
id = "cic-1917"
label = "1917 Code"
note = "Fixture."
[[acts]]
id = "providentissima-1917"
line = "cic-1917"
kind = "promulgation"
station_kind = "promulgated"
date = "1917-05-27"
title = "1917 Code"
authority = "Benedict XV"
instrument = "Providentissima"
citation = "AAS 9"
act_citation = "cited-in-corpus"
read_from = "ocr-only"
root_basis = "Fixture."
effect = "Promulgates 1917 Code."
effect_established = true
''',
            encoding="utf-8",
        )
        with self.assertRaisesRegex(parallel.PublishRepoError, "excluded non-liturgical act slice"):
            self._publish(act_slice_specs=(("code-of-canon-law", "src/sources/inventories/canon-law-acts-v1.toml"),))

    def test_withheld_word_leak_is_refused_and_preserves_prior_repo(self):
        before = self._publish()["ref_map_sha256"]
        missal = self.root / "src/sources/inventories/latin-missal-acts-v1.toml"
        missal.write_text(
            missal.read_text(encoding="utf-8").replace(
                'text = ""\nwithheld = "holy-see-post-1929"',
                'text = "LEAKED PROTECTED TEXT."\nwithheld = "holy-see-post-1929"',
            ),
            encoding="utf-8",
        )
        with self.assertRaises(self.act_tool.Problem):
            self._publish()
        marker = json.loads((self.root / "acta.git" / parallel.MARKER).read_text(encoding="utf-8"))
        self.assertEqual(before, marker["ref_map_sha256"])

    def test_restricted_text_set_and_forbidden_markers_are_refused(self):
        self.recon_payload["units"][0]["publication"]["surfaces"] = ["print"]
        with self.assertRaisesRegex(history.HistoryError, "not permitted"):
            self._publish()

        self.recon_payload["units"][0]["publication"]["surfaces"] = ["public-git"]
        leaked = "Excerpts from the English translation of The Roman Missal © 2010, ICEL.\n"
        (self.root / "recon.txt").write_text(leaked, encoding="utf-8")
        self.recon_payload["inputs"] = [history.fingerprint(self.root, self.root / "recon.txt")]
        self.recon_payload["units"][0]["text"] = leaked
        self.recon_payload["units"][0]["text_sha256"] = hashlib.sha256(leaked.encode()).hexdigest()
        with self.assertRaisesRegex(parallel.PublishRepoError, "zero-leak scan refused"):
            self._publish()

    def test_non_native_provenance_skip_is_transparent_while_native_and_rights_fail_closed(self):
        # 1. Non-native AdapterError on editorial-label provenance mismatch is recorded explicitly
        #    and emits zero bytes / no reconstruction branch for that text set.
        def skip_loader(adapter_id: str, root: Path) -> dict:
            if adapter_id == "fixture-recon":
                raise texts.AdapterError(
                    "Unsupported provenance relationship: mass-of-the-lords-supper/Without the washing of feet#1"
                )
            return self._adapter_loader(adapter_id, root)

        result = self._publish(out_name="skipped.git", adapter_loader=skip_loader)
        self.assertEqual(1, len(result["skipped_text_sets"]))
        self.assertEqual("cummiskey-1861-fixture", result["skipped_text_sets"][0]["id"])
        repo = self.root / "skipped.git"
        refs = set(
            parallel._git(repo, "for-each-ref", "--format=%(refname)").decode("utf-8").splitlines()
        )
        self.assertNotIn("refs/heads/reconstruction/cummiskey-1861-fixture", refs)
        manifest = json.loads(parallel._git(repo, "show", "atlas:atlas/manifest.json").decode("utf-8"))
        self.assertEqual(1, len(manifest["skipped_text_sets"]))
        self.assertNotIn("cummiskey-1861-fixture", manifest["git_repository"]["reconstruction_branches"])
        readme = parallel._git(repo, "show", "main:README.md").decode("utf-8")
        self.assertIn("Excluded Non-Native Text Sets (Upstream Provenance Gate)", readme)
        self.assertIn("cummiskey-1861-fixture", readme)

        # 2. Any rights or other AdapterError on a non-native text set MUST still fail closed.
        def rights_fail_loader(adapter_id: str, root: Path) -> dict:
            if adapter_id == "fixture-recon":
                raise texts.AdapterError("publication to public-git is forbidden")
            return self._adapter_loader(adapter_id, root)

        with self.assertRaisesRegex(texts.AdapterError, "forbidden"):
            self._publish(out_name="rights-fail.git", adapter_loader=rights_fail_loader)

        # 3. Even an Unsupported provenance relationship error on a native-book text_version MUST fail closed.
        def native_fail_loader(adapter_id: str, root: Path) -> dict:
            if adapter_id == "native-book:mozarabic-1500-benedictio-panis":
                raise texts.AdapterError("Unsupported provenance relationship: native-test")
            return self._adapter_loader(adapter_id, root)

        with self.assertRaisesRegex(texts.AdapterError, "Unsupported provenance relationship"):
            self._publish(out_name="native-fail.git", adapter_loader=native_fail_loader)

    def test_ownership_marker_and_remote_guards(self):
        unowned = self.root / "precious"
        unowned.mkdir()
        (unowned / "keep.txt").write_text("do not delete", encoding="utf-8")
        with self.assertRaisesRegex(parallel.PublishRepoError, "ownership marker"):
            self._publish(out_name="precious")
        self.assertEqual("do not delete", (unowned / "keep.txt").read_text(encoding="utf-8"))

        self._publish(out_name="owned.git")
        parallel._git(self.root / "owned.git", "remote", "add", "origin", "https://example.invalid/derived.git")
        with self.assertRaisesRegex(parallel.PublishRepoError, "configured with a remote"):
            self._publish(out_name="owned.git")

    def test_manual_transfer_accepts_only_verified_refs_and_never_rebuilds(self):
        report = self._publish(verify_determinism=True, verify_gc=True)
        summary, output = self.root / "summary.json", self.root / "job-output"
        summary.write_text(json.dumps(report))
        script = ROOT / ".github/scripts/acta-transfer.py"
        spec = importlib.util.spec_from_file_location("acta_transfer", script)
        transfer = importlib.util.module_from_spec(spec)
        with mock.patch.object(sys, "path", list(sys.path)):
            spec.loader.exec_module(transfer)
        repo = self.root / "acta.git"
        env = dict(TARGET_REPO="spincyc/acta-missalis", OUT_REPO=str(repo),
                   SUMMARY_JSON=str(summary), GITHUB_OUTPUT=str(output),
                   GITHUB_EVENT_NAME="workflow_dispatch", GITHUB_REF="refs/heads/main",
                   DO_PUBLISH="true", ACTA_MISSALIS_PUSH_TOKEN="fixture")
        with (mock.patch.dict(os.environ, env), mock.patch.object(transfer, "MIN_MAIN_COMMITS", 3),
              mock.patch.object(parallel, "publish_repo", side_effect=AssertionError("redundant build")),
              mock.patch.object(parallel, "_push_derived_repo", return_value={}) as push):
            with mock.patch.object(sys, "argv", [str(script), "verify"]):
                transfer.main()
            digest = report["ref_map_sha256"]
            self.assertEqual(output.read_text(), f"refs={digest}\n")
            os.environ["VERIFIED_REFS"] = digest
            with mock.patch.object(sys, "argv", [str(script), "publish", "--confirm-replace-derived-repo"]):
                for key, value in (("DO_PUBLISH", "false"), ("GITHUB_REF", "refs/heads/other"),
                                   ("TARGET_REPO", "spincyc/triptych"), ("ACTA_MISSALIS_PUSH_TOKEN", "")):
                    with mock.patch.dict(os.environ, {key: value}), self.assertRaises(SystemExit):
                        transfer.main()
                push.assert_not_called()
                transfer.main()
                push.assert_called_once_with(repo, "https://github.com/spincyc/acta-missalis.git",
                                             confirm_replace=True, dry_run=False)
                parallel._git(repo, "update-ref", "refs/heads/extra", "refs/heads/main")
                with self.assertRaisesRegex(parallel.PublishRepoError, "refs differ"):
                    transfer.main()
                self.assertEqual(push.call_count, 1)

    def test_push_safety_guards_and_mirror_prune(self):
        remote = self.root / "remote-derived.git"
        remote.mkdir()
        parallel._git(remote, "init", "--bare", "--template=", "--object-format=sha1", "--initial-branch=main")
        # Seed a stale branch on the remote that must be pruned on replace.
        seed_stream = (
            b"commit refs/heads/stale-prototype-branch\n"
            b"author Seed <seed@example.invalid> 946684800 +0000\n"
            b"committer Seed <seed@example.invalid> 946684800 +0000\n"
            b"data 5\nseed\n\n"
            b"M 100644 inline README.md\ndata 4\nold\n\n\n"
            b"done\n"
        )
        parallel._git(remote, "fast-import", "--quiet", "--date-format=raw", input=seed_stream)

        # Refuses without --confirm-replace-derived-repo.
        with self.assertRaisesRegex(parallel.PublishRepoError, "confirm-replace-derived-repo"):
            self._publish(push_url=str(remote), confirm_replace=False)

        # Refuses targeting spincyc/triptych even WITH confirmation.
        with self.assertRaisesRegex(parallel.PublishRepoError, "canonical repository"):
            self._publish(
                push_url="https://github.com/spincyc/triptych.git",
                confirm_replace=True,
            )

        # Dry-run leaves stale branch untouched.
        dry = self._publish(push_url=str(remote), confirm_replace=True, dry_run=True)
        self.assertTrue(dry["push"]["dry_run"])
        remote_refs_after_dry = parallel._git(remote, "for-each-ref", "--format=%(refname)").decode().splitlines()
        self.assertIn("refs/heads/stale-prototype-branch", remote_refs_after_dry)

        # Real mirror replace pushes all branches & tags and prunes stale branch.
        pushed = self._publish(push_url=str(remote), confirm_replace=True, dry_run=False)
        self.assertFalse(pushed["push"]["dry_run"])
        remote_refs = set(parallel._git(remote, "for-each-ref", "--format=%(refname)").decode().splitlines())
        self.assertNotIn("refs/heads/stale-prototype-branch", remote_refs)
        self.assertIn("refs/heads/main", remote_refs)
        self.assertIn("refs/heads/lineage/mozarabic-benedictio-panis", remote_refs)
        self.assertIn("refs/tags/witness/mozarabic-1755-benedictio-panis", remote_refs)
        parallel._git(remote, "fsck", "--strict")


class EmitFixesAndGovernanceTests(unittest.TestCase):
    def test_emit_env_scrubbing_and_latin_missal_identity(self):
        tool = load_act_tool()
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            hw_data = tool.load(ROOT / "src/sources/inventories/roman-holy-week-acts-v1.toml")
            lm_data = tool.load(ROOT / "src/sources/inventories/latin-missal-acts-v1.toml")
            self.assertEqual("Roman Holy Week tracer <act-history@triptych.invalid>", tool.slice_identity(hw_data))
            self.assertEqual("Latin missal act tracer <act-history@triptych.invalid>", tool.slice_identity(lm_data))

            # Hostile GIT_TEMPLATE_DIR must not inject hooks into emit().
            fake_template = tmp / "template"
            (fake_template / "hooks").mkdir(parents=True)
            (fake_template / "hooks/post-update").write_text("#!/bin/sh\necho bad\n", encoding="utf-8")
            out_hw = tmp / "hw.git"
            with mock.patch.dict(os.environ, {"GIT_TEMPLATE_DIR": str(fake_template)}):
                tool.emit(hw_data, out_hw)
            self.assertFalse((out_hw / "hooks/post-update").exists())
            author = subprocess.run(
                ["git", "-C", str(out_hw), "show", "-s", "--format=%an <%ae>", "typica"],
                capture_output=True, text=True, check=True,
            ).stdout.strip()
            self.assertEqual("Roman Holy Week tracer <act-history@triptych.invalid>", author)

            out_lm = tmp / "lm.git"
            tool.emit(lm_data, out_lm)
            lm_author = subprocess.run(
                ["git", "-C", str(out_lm), "show", "-s", "--format=%an <%ae>", "typica"],
                capture_output=True, text=True, check=True,
            ).stdout.strip()
            self.assertEqual("Latin missal act tracer <act-history@triptych.invalid>", lm_author)

    def test_governance_records_and_workflow_are_valid_and_complete(self):
        # Condition 2 in PROJECT-WORK.md
        pw = " ".join((ROOT / "PROJECT-WORK.md").read_text(encoding="utf-8").split())
        for phrase in (
            "spincyc/acta-missalis",
            "2026-12-03",
            "2026-12-06",
            "year-shift-10000-v1",
            "build output",
            "replaced in full on every publication by force-push",
            "no branch of `spincyc/triptych`",
            "docs/acta-missalis-publication.md",
        ):
            self.assertIn(phrase, pw, phrase)

        # Condition 4 runbook in docs/acta-missalis-publication.md
        runbook_lines = [
            line.lstrip().removeprefix(">").strip()
            for line in (ROOT / "docs/acta-missalis-publication.md").read_text(encoding="utf-8").splitlines()
        ]
        runbook = " ".join(part for line in runbook_lines for part in line.split())
        for phrase in (
            "Bidirectional No-Git-Level-Movement Rule",
            "~/git/lt-hist/build/roman-liturgy-history",
            "The generated repository must not be fetched, merged, cherry-picked, submoduled, or subtree-merged.",
            "year-shift-10000-v1",
            "gc.writeCommitGraph",
            "CC BY 4.0",
            "--confirm-replace-derived-repo",
        ):
            self.assertIn(phrase, runbook, phrase)

        # Publication decision record parses cleanly as TOML and records Conditions 2 & 4 met.
        pub_doc = tomllib.loads(
            (ROOT / "src/sources/inventories/act-history-repository-publication-v1.toml").read_text(encoding="utf-8")
        )
        conds = {row["id"]: row for row in pub_doc["conditions"]}
        self.assertIn("2026-12-03", conds["written-replaceability-authority"]["met"])
        self.assertIn("PROJECT-WORK.md", conds["written-replaceability-authority"]["met_how"])
        self.assertIn("docs/acta-missalis-publication.md", conds["the-parallel-repo-workflow-restates-the-lt-hist-ruling"]["what_is_still_not_covered"])

        # GitHub Actions workflow parses cleanly as YAML, is strictly manual workflow_dispatch,
        # disables commit-graph writes for +10,000-year dates, and verifies atlas:atlas/manifest.json.
        wf_text = (ROOT / ".github/workflows/publish-acta-missalis.yml").read_text(encoding="utf-8")
        wf = yaml.safe_load(wf_text)
        triggers = wf.get("on") if "on" in wf else wf.get(True)
        self.assertEqual(["workflow_dispatch"], list(triggers.keys()))
        self.assertFalse(triggers["workflow_dispatch"]["inputs"]["publish"]["default"])
        steps = wf["jobs"]["build-verify-publish"]["steps"]
        recipes = (ROOT / "make/workflows.mk").read_text(encoding="utf-8")
        transfer = (ROOT / ".github/scripts/acta-transfer.py").read_text(encoding="utf-8")
        calls = [step["run"] for step in steps if "run" in step]
        self.assertTrue(all(call.startswith("make -f make/") for call in calls))
        self.assertIn("make -f make/workflows.mk ci-acta-verify", calls)
        self.assertEqual(recipes.count("tools/act-history publish-repo"), 1)
        self.assertIn("--verify-determinism --verify-gc", recipes)
        self.assertIn("fetch.writeCommitGraph=false", transfer)
        self.assertIn("verify_gc_and_commit_graph", transfer)
        self.assertIn("atlas:atlas/manifest.json", transfer)
        self.assertNotIn("commit-graph write", wf_text + transfer + recipes)
        self.assertNotIn("gc.writeCommitGraph=true", wf_text + transfer + recipes)
        privileged = [step for step in steps if "ACTA_MISSALIS_PUSH_TOKEN" in step.get("env", {})]
        self.assertEqual(len(privileged), 1)
        publish = privileged[0]
        self.assertEqual(publish["run"], "make -f make/workflows.mk ci-acta-publish")
        self.assertEqual(publish["env"]["VERIFIED_REFS"], "${{ steps.verified.outputs.refs }}")
        self.assertEqual(publish["if"], "${{ inputs.publish == true && github.ref == 'refs/heads/main' }}")


if __name__ == "__main__":
    unittest.main()
