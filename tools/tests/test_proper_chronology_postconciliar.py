"""Edition-owned appointments reach neutral chronology without a 1962 import."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _proper_chronology as chronology
import _proper_chronology_inputs as inputs

DOCUMENT = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
            "propers/temporal/pc-s51-twenty-fifth-sunday-in-ordinary-time-year-a")
LEGACY = "liturgy/roman-rite/1962/propers/temporal/57-seventeenth-after-pentecost"


class PostconciliarChronologyTests(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / ".scratch/postconciliar-chronology/tests"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.leaf = self.root / "src/gpt" / DOCUMENT
        self.owner = self.leaf.parent / "shared/ordinary-time/weeks/25/propers/verified.md"
        self.local_owner = self.leaf / "propers/verified.md"
        self.input = self.leaf / inputs.INPUT
        self.registry = self.leaf.parent.parent / "registry"
        self.write(self.root / inputs.REGISTRY, (ROOT / inputs.REGISTRY).read_text())
        self.write(self.owner, "Same-edition Week 25 appointment audit.\n")
        self.write(self.local_owner, "Same-edition cycle A appointment audit.\n")
        self.write(self.registry / "README.md", "Edition registry.\n")
        self.write(self.registry / "formula-dispositions.md",
                   f"| `PC-S51-A` | `{self.leaf.name}` | Adopted. |\n")
        self.rows = [
            ("entrance", self.owner, [("Psalm 37:39-40", "hebrew", "identified-basis")]),
            ("collect", self.owner, []),
            ("first-reading", self.local_owner, [("Isaiah 55:6-9", "vulgate", "appointed")]),
            ("responsorial-psalm", self.local_owner,
             [("Psalm 145:2-3, 8-9, 17-18", "hebrew", "appointed"),
              ("Psalm 145:18a", "hebrew", "response")]),
            ("second-reading", self.local_owner, [("Philippians 1:20c-24, 27a", "vulgate", "appointed")]),
            ("acclamation", self.local_owner, [("Cf. Acts 16:14b", "vulgate", "adaptation")]),
            ("gospel", self.local_owner, [("Matthew 20:1-16a", "vulgate", "appointed")]),
            ("offerings", self.owner, []),
            ("communion-ps119", self.owner, [("Psalm 119:4-5", "hebrew", "appointed")]),
            ("communion-jn10", self.owner, [("John 10:14", "vulgate", "appointed")]),
            ("after-communion", self.owner, []),
        ]
        self.keys = [row[0] for row in self.rows]
        self.write(self.leaf / "proper-components.toml",
                   f'schema = 2\ndocument = "{DOCUMENT}"\ncalendar = "postconciliar"\n'
                   f'element_keys = {json.dumps(self.keys)}\n')
        self.write(self.leaf / "instance/manifest.md", "\n".join(
            f"| {n} | {key} | required or appointed alternative |"
            for n, key in enumerate(self.keys, 1)))
        self.write(self.input, self.input_text())
        corpus = self.root / "src/sources/chronology"
        corpus.parent.mkdir(parents=True, exist_ok=True)
        corpus.symlink_to(ROOT / "src/sources/chronology", target_is_directory=True)

    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value, encoding="utf-8")

    def input_text(self):
        q = json.dumps
        lines = ['schema = 1', 'record_type = "proper-chronology-inputs"',
                 f'document = {q(DOCUMENT)}', 'calendar = "postconciliar"',
                 'formula = "PC-S51-A"',
                 f'shared_owner = {q(self.owner.relative_to(self.root).as_posix())}']
        for key, owner, citations in self.rows:
            lines += ['', '[[elements]]', f'key = {q(key)}', f'name = {q(key)}',
                      f'owner = {q(owner.relative_to(self.root).as_posix())}', 'citations = [']
            for ref, system, kind in citations:
                lines.append('{ ref = ' + q(ref) + ', citation = ' + q(ref.removeprefix('Cf. '))
                             + ', system = ' + q(system) + ', kind = ' + q(kind) + ' },')
            lines.append(']')
            if not citations:
                lines.append('non_scriptural_reason = "Composed oration, no appointed citation."')
        return '\n'.join(lines) + '\n'

    def dossier(self):
        return chronology.dossier(DOCUMENT, root=self.root, provider="gpt")

    def test_comparison_for_one_book_of_a_mixed_appointment(self):
        key, _, citations = next(row for row in self.rows if row[0] == "acclamation")
        citations[:] = [("Isaiah 61:10b", "vulgate", "response"), ("Luke 4:18", "vulgate", "identified-basis")]
        self.write(self.input, self.input_text())
        selection = (f'schema = 1\nrecord_type = "proper-chronology-profile-comparisons"\ndocument = "{DOCUMENT}"\n'
                     '[[comparisons]]\nkey = "lukes-composition"\nelement = "acclamation"\n'
                     'profile = "catholic-critical-v1"\nrelation = "composition"\nsubject = "critical.gospel-of-luke"\n')
        path = self.leaf / chronology.COMPARISONS_INPUT
        unscoped = chronology.annotations(self.dossier(), presentation=chronology.ORIENTATION_V3)
        self.assertTrue(all("10b" not in ref for row in unscoped.orientation_rows
                            for passage in row.passages if passage.element_key == key for ref in passage.refs))
        self.write(path, selection)
        with self.assertRaisesRegex(chronology.ChronologyWiringError, "at every locus"):
            self.dossier()
        self.write(path, selection + 'book = "John"\n')
        with self.assertRaisesRegex(chronology.ChronologyWiringError, "appointed"):
            self.dossier()
        self.write(path, selection + 'book = "Luke"\n')
        found = self.dossier()
        comparison, = found.profile_comparisons
        self.assertEqual({reach.locus for claim in comparison.claims for reach in claim.reaches}, {"Luke.4.18"})
        self.assertFalse(comparison.covers_element(found.element(key)))
        projection = chronology.annotations(found, presentation=chronology.ORIENTATION_V3)
        rows = [row for row in projection.orientation_rows if row.group.requested_profile]
        self.assertEqual([passage.loci for row in rows for passage in row.passages], [("Luke.4.18",)])
        refrain = next(passage for row in projection.orientation_rows for passage in row.passages
                       if passage.element_key == key and passage.loci == ("Is.61.10",))
        self.assertEqual(refrain.refs, ("Isaiah 61:10b",))
        self.assertIn(r"\begin{chronologycomparisontable}", chronology.render_orientation_table(projection))
        element = next(element for element in projection.elements if element.key == key)
        self.assertFalse(any(group.requested_profile for group in element.groups))

    def run_cli(self, command, *args):
        return subprocess.run([sys.executable, str(ROOT / "tools/proper-chronology"),
                               command, "--document", DOCUMENT, "--provider", "gpt",
                               "--root", str(self.root), *args], cwd=ROOT,
                              text=True, capture_output=True, check=False)

    def test_exact_owning_keys_citations_numbering_and_query_boundary(self):
        # There is deliberately no calendar fixture: this adapter must never
        # consult either family's generic calendar for edition appointments.
        with patch.object(chronology, "_calendar_document", side_effect=AssertionError("calendar import")):
            found = self.dossier()
        self.assertEqual((found.calendar, found.mass, found.system),
                         ("postconciliar", "PC-S51-A", "vulgate"))
        self.assertEqual([element.key for element in found.elements], self.keys)
        self.assertEqual(found.element("entrance").loci, ("Ps.36.39", "Ps.36.40"))
        self.assertEqual(found.element("communion-ps119").loci, ("Ps.118.4", "Ps.118.5"))
        self.assertEqual(found.element("communion-jn10").loci, ("John.10.14",))
        self.assertEqual(found.element("responsorial-psalm").loci,
                         tuple(f"Ps.144.{n}" for n in (2, 3, 8, 9, 17, 18)))
        self.assertEqual(found.element("acclamation").refs, ("Cf. Acts 16:14b",))
        self.assertEqual(found.element("second-reading").loci,
                         tuple(f"Phil.1.{n}" for n in (20, 21, 22, 23, 24, 27)))
        self.assertEqual(found.element("gospel").refs, ("Matthew 20:1-16a",))
        self.assertTrue(any("whole-verse query envelope" in note for note in found.appointment_notes))
        self.assertTrue(any("identified-basis" in note for note in found.appointment_notes))
        self.assertEqual(sum(bool(element.loci) for element in found.elements), 8)

    def test_separate_opening_petitions_preserve_the_printed_psalm(self):
        for ref, system, verses in (
            ("Psalm 72:1-2,7-8,10-11,12-13", "hebrew", (2, 7, 8, 10, 11, 12, 13)),
            ("Psalm 71:1,10-11", "vulgate", (2, 10, 11)),
            ("Psalm 71:1-3,7-8,10-12,17ab,17cd,18", "vulgate", (2, 3, 7, 8, 10, 11, 12, 17, 18)),
        ):
            with self.subTest(ref=ref):
                self.rows[3] = ("responsorial-psalm", self.local_owner, [(ref, system, "appointed")])
                row = f'ref = "{ref}"'
                self.write(self.input, self.input_text().replace(row, row + ', division = "separate-petitions"'))
                found = self.dossier()
                psalm = found.element("responsorial-psalm")
                self.assertEqual(psalm.refs, (ref,))
                self.assertEqual(psalm.citations[0].system, system)
                self.assertEqual(psalm.loci, tuple(f"Ps.71.{v}" for v in verses))
                self.assertTrue(any("inscription is excluded" in note for note in found.appointment_notes))
        self.write(self.input, self.input_text())
        self.assertIn("Ps.71.1", self.dossier().element("responsorial-psalm").loci)

    def test_chronicles_captions_follow_the_separate_events_of_the_exile(self):
        self.rows[2][2][:] = [("2 Chronicles 36:14-16,19-23", "vulgate", "appointed")]
        self.write(self.input, self.input_text())
        rows = chronology.orientation_rows(self.dossier(), chronology.ORIENTATION_V4)
        captions = {p.loci: row.context_label for row in rows if row.context_label
                    for p in row.passages if p.element_key == "first-reading"}
        self.assertIn("messengers", captions[("2Par.36.14", "2Par.36.15", "2Par.36.16")])
        self.assertIn("burns", captions[("2Par.36.19",)])
        self.assertIn("Babylon", captions[("2Par.36.20",)])
        self.assertIn("sabbaths", captions[("2Par.36.21",)])
        self.assertIn("Cyrus", captions[("2Par.36.22", "2Par.36.23")])

    def test_davids_anointing_has_a_limit_not_a_regnal_duration(self):
        self.rows[2][2][:] = [("1 Samuel 16:1b,6-7,10-13a", "vulgate", "appointed")]
        self.write(self.input, self.input_text())
        rows = chronology.orientation_rows(self.dossier(), chronology.ORIENTATION_V4)
        event, = [row for row in rows if row.group.relation == "narrated-event"
                  and any(p.element_key == "first-reading" for p in row.passages)]
        self.assertEqual(event.group.claims[0].subject, "israel.monarchy.saul-reign")
        date = chronology.orientation_date(event, compact=True)
        self.assertIn("By David's accession", date)
        self.assertIn("1055", date)
        self.assertIn("Corbett", date)
        self.assertIn("uncertain", date)
        self.assertNotIn("two years", date)

    def test_psalm_121_distinguishes_the_ascent_from_the_prayer_for_peace(self):
        for index, citation in ((0, "Psalm 121:2-9"), (3, "Psalm 121:1,7"), (8, "Psalm 121:3-4")):
            self.rows[index][2][:] = [(citation, "vulgate", "appointed")]
        self.write(self.input, self.input_text())
        rows = chronology.orientation_rows(self.dossier(), chronology.ORIENTATION_V4)
        captions = {p.loci: row.context_label for row in rows if row.context_label
                    for p in row.passages if p.loci[0].startswith("Ps.121.")}
        communion = captions[("Ps.121.3", "Ps.121.4")]
        self.assertIn("tribes", communion)
        self.assertIn("city built as one", communion)
        self.assertNotIn("peace", communion)
        self.assertIn("invitation", captions[("Ps.121.1",)])
        self.assertIn("peace", captions[("Ps.121.7",)])
        self.assertNotIn("tribes", captions[("Ps.121.7",)])
        longer = captions[tuple(f"Ps.121.{verse}" for verse in range(2, 10))]
        self.assertIn("tribes", longer)
        self.assertIn("peace", longer)

    def test_clementine_restart_preserves_printed_verses_and_separate_response(self):
        for system, ref, chapter, verses in (
            ("hebrew", "Psalm 116:10,15,16-17,18-19", 115, (1, 6, 7, 8, 9, 10)),
            ("vulgate", "Psalm 115:10,15-19", 115, (1, 6, 7, 8, 9, 10)),
            ("hebrew", "Psalm 147:12-20", 147, range(1, 10)),
            ("vulgate", "Psalm 147:12-20", 147, range(1, 10)),
        ):
            with self.subTest(ref=ref, system=system):
                citations = [(ref, system, "appointed")]
                expected = tuple(f"Ps.{chapter}.{v}" for v in verses)
                if chapter == 115:
                    response = "Psalm 116:9" if system == "hebrew" else "Psalm 114:9"
                    citations.append((response, system, "response"))
                    expected += ("Ps.114.9",)
                self.rows[3] = ("responsorial-psalm", self.local_owner, citations)
                row = f'ref = "{ref}"'
                self.write(self.input, self.input_text().replace(row, row + ', division = "clementine-restart"'))
                found = self.dossier()
                psalm = found.element("responsorial-psalm")
                self.assertEqual(psalm.refs, tuple(row[0] for row in citations))
                self.assertEqual(psalm.citations[0].system, system)
                self.assertEqual(psalm.loci, expected)
                self.assertIn("Clementine verse numbers", " ".join(found.appointment_notes))
                projection = chronology.annotations(found, presentation=chronology.ORIENTATION_V4)
                chronology.render_orientation_table(projection)
                closed, = chronology._envelope_citations((expected[0],))
                self.assertEqual(closed.ref, "Ps 115:10" if chapter == 115 else "Ps 147:12")
                chronology.psalm_numbering_note(closed)

    def test_vulgate_115_10_needs_explicit_evidence_to_select_the_opening(self):
        ref = "Psalm 115:10"
        self.rows[3] = ("responsorial-psalm", self.local_owner, [(ref, "vulgate", "appointed")])
        self.write(self.input, self.input_text())
        self.assertEqual(self.dossier().element("responsorial-psalm").loci, ("Ps.115.10",))
        row = f'ref = "{ref}"'
        self.write(self.input, self.input_text().replace(row, row + ', division = "clementine-restart"'))
        self.assertEqual(self.dossier().element("responsorial-psalm").loci, ("Ps.115.1",))

    def test_restart_refuses_an_uncollated_address(self):
        for ref, system, kind in (("Psalm 116:9-10", "hebrew", "appointed"),
                                  ("Psalm 115:9-10", "vulgate", "appointed"),
                                  ("Psalm 115:19-20", "vulgate", "appointed"),
                                  ("Psalm 115", "vulgate", "appointed"),
                                  ("Psalm 114:9-115:10", "vulgate", "appointed"),
                                  ("Psalm 147:11", "vulgate", "appointed"),
                                  ("Psalm 147:21", "vulgate", "appointed"),
                                  ("Psalm 115:10", "vulgate", "response"),
                                  ("Isaiah 115:10", "vulgate", "appointed"),
                                  ("Psalm 116:10", "hebrew", "response"),
                                  ("Psalm 147:11", "hebrew", "appointed"),
                                  ("Psalm 115:11", "hebrew", "appointed")):
            with self.subTest(ref=ref), self.assertRaisesRegex(ValueError, "unsupported psalm division"):
                self.rows[3] = ("responsorial-psalm", self.local_owner, [(ref, system, kind)])
                row = f'ref = "{ref}"'
                self.write(self.input, self.input_text().replace(row, row + ', division = "clementine-restart"'))
                self.dossier()

    def test_psalm_division_requires_the_collated_opening(self):
        for ref, division in (("Psalm 71:1", "unknown"), ("Psalm 71:11", "separate-petitions"),
                              ("Psalm 28:1", "separate-petitions")):
            with self.subTest(ref=ref), self.assertRaisesRegex(ValueError, "unsupported psalm division"):
                self.rows[3] = ("responsorial-psalm", self.local_owner, [(ref, "vulgate", "appointed")])
                row = f'ref = "{ref}"'
                self.write(self.input, self.input_text().replace(row, row + f', division = "{division}"'))
                self.dossier()

    def test_corpus_relations_candidates_and_missing_event_survive(self):
        found = self.dossier()
        annotation = chronology.annotations(found)
        for element in annotation.elements:
            claims = [claim for group in element.groups for claim in group.claims]
            expected = found.element(element.key).publication_claims
            fields = lambda claim: (claim.subject, claim.relation, claim.profile,
                                     claim.label, claim.disposition, claim.reaches)
            self.assertCountEqual([fields(claim) for claim in claims],
                                  [fields(claim) for claim in expected])
        gospel = next(element for element in annotation.elements if element.key == "gospel")
        gap = next(group for group in gospel.groups if group.relation == "narrated-event")
        self.assertEqual((gap.status, gap.claims), ("research-pending", ()))
        acclamation = next(element for element in annotation.elements if element.key == "acclamation")
        self.assertEqual({group.relation for group in acclamation.groups},
                         {"narrated-event", "composition"})

    def test_cli_writes_checks_and_detects_each_appointment_dependency_drift(self):
        for command in ("record", "annotations"):
            done = self.run_cli(command, "--write")
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(self.run_cli(command, "--check").returncode, 0)
        data = tomllib.loads((self.leaf / chronology.RECORD).read_text())
        for dependency in data["appointment_dependencies"]:
            path = self.root / dependency["path"]
            original = path.read_text()
            try:
                path.write_text(original + "\n# changed appointment audit\n")
                for command in ("record", "annotations"):
                    done = self.run_cli(command, "--check")
                    self.assertEqual(done.returncode, 1, (dependency, done.stdout, done.stderr))
            finally:
                path.write_text(original)

    def test_research_without_components_then_authoring_preserves_exact_bytes(self):
        component_path = self.leaf / "proper-components.toml"
        manifest = component_path.read_text()
        component_path.unlink()
        before = self.dossier()
        expected = {
            chronology.RECORD: chronology.render(before).encode(),
            chronology.ANNOTATIONS_RECORD: chronology.render_annotations_tex(
                chronology.annotations(before)).encode(),
        }
        for command in ("record", "annotations"):
            done = self.run_cli(command, "--write")
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(self.run_cli(command, "--check").returncode, 0)
        for addition in (
            "",
            '\n[[components]]\nkey = "opening"\npath = "sections/opening.tex"\n'
            'modes = ["research", "synthesis"]\n',
            '\n[[components]]\nkey = "opening"\npath = "sections/revised-opening.tex"\n'
            'modes = ["synthesis"]\n\n[presentation]\npages = [1, 2, 3, 4]\n',
        ):
            with self.subTest(addition=addition):
                component_path.write_text(manifest + addition)
                after = self.dossier()
                self.assertEqual(chronology.render(after).encode(), expected[chronology.RECORD])
                self.assertEqual(chronology.render_annotations_tex(chronology.annotations(after)).encode(),
                                 expected[chronology.ANNOTATIONS_RECORD])
                for command in ("record", "annotations"):
                    done = self.run_cli(command, "--check")
                    self.assertEqual(done.returncode, 0, done.stderr)
                for filename, content in expected.items():
                    self.assertEqual((self.leaf / filename).read_bytes(), content)
        self.assertNotIn(component_path.relative_to(self.root).as_posix(),
                         dict(after.appointment_dependencies))

    def test_existing_component_identity_and_inventory_edits_refuse(self):
        path = self.leaf / "proper-components.toml"
        original = path.read_text()
        for before, after in (
            (DOCUMENT, DOCUMENT.replace("-year-a", "-year-b")),
            ('calendar = "postconciliar"', 'calendar = "roman-1962"'),
            ('"entrance", "collect"', '"collect", "entrance"'),
            ('"acclamation", ', ''),
        ):
            with self.subTest(after=after):
                self.assertIn(before, original)
                path.write_text(original.replace(before, after))
                with self.assertRaisesRegex(ValueError, "component"):
                    self.dossier()
        path.write_text(original)

    def test_corpus_answer_drift_still_invalidates_both_generated_artifacts(self):
        corpus = self.root / "src/sources/chronology"
        corpus.unlink()
        shutil.copytree(ROOT / "src/sources/chronology", corpus)
        for command in ("record", "annotations"):
            done = self.run_cli(command, "--write")
            self.assertEqual(done.returncode, 0, done.stderr)
        composition_path = corpus / "composition.yaml"
        data = yaml.safe_load(composition_path.read_text())
        unit = next(item for item in data["units"] if item["id"] == "composition.gospel-of-matthew")
        claim = next(date for date in unit["dates"] if date.get("answerability", "answerable") == "answerable")
        claim["date"]["label"] += " (fixture correction)"
        composition_path.write_text(yaml.safe_dump(data, sort_keys=False))
        for command, refusal in (("record", "not what the corpus now answers"),
                                 ("annotations", "not the current chronology annotation projection")):
            done = self.run_cli(command, "--check")
            self.assertEqual(done.returncode, 1, done.stderr)
            self.assertIn(refusal, done.stderr)

    def test_wrong_family_provider_formula_and_owner_refuse(self):
        original = self.input.read_text()
        replacements = [
            ('calendar = "postconciliar"', 'calendar = "roman-1962"'),
            ('formula = "PC-S51-A"', 'formula = "PC-S51-B"'),
            ('formula = "PC-S51-A"', 'formula = "PC-S99-A"'),
            ('weeks/25/propers/verified.md', 'weeks/24/propers/verified.md'),
            ('roman-missal-third-edition-en-us-2011/propers/temporal/shared',
             'other-edition/propers/temporal/shared'),
        ]
        for before, after in replacements:
            with self.subTest(after=after):
                self.input.write_text(original.replace(before, after))
                with self.assertRaises(ValueError):
                    self.dossier()
        self.input.write_text(original)
        with self.assertRaises(ValueError):
            chronology.dossier(DOCUMENT, root=self.root, provider="claude")
        for document in (DOCUMENT.replace("postconciliar", "byzantine"),
                         DOCUMENT.replace("/temporal/", "/ritual/"),
                         "liturgy/roman-rite/byzantine/propers/temporal/57-not-a-1962-mass"):
            with self.assertRaises(ValueError):
                chronology.dossier(document, root=self.root, provider="gpt")

    def test_complete_partition_and_explicit_non_scriptural_reason_required(self):
        original = self.input.read_text()
        for before, after in [('key = "acclamation"', 'key = "gospel"'),
                              ('non_scriptural_reason = "Composed oration, no appointed citation."', ''),
                              ('kind = "adaptation"', 'kind = "appointed"'),
                              ('system = "hebrew"', 'system = "nova-vulgata"'),
                              ('Psalm 119:4-5', 'Psalm 119:400-500'),
                              ('kind = "appointed"', 'kind = "appointed", date = "A.D. 50"')]:
            with self.subTest(after=after):
                self.input.write_text(original.replace(before, after))
                with self.assertRaises(ValueError):
                    self.dossier()
        self.input.write_text(original)
        instance = self.leaf / "instance/manifest.md"
        instance.write_text(instance.read_text().replace("| 1 | entrance |", "| 1 | different |"))
        with self.assertRaisesRegex(ValueError, "instance inventory"):
            self.dossier()

    def test_out_of_bounds_cross_chapter_endpoints_refuse_before_expansion(self):
        original = self.input.read_text()
        for citation in ("Matthew 20:100-21:2", "Matthew 20:1-21:0",
                         "Matthew 20:100-21:0", "Matthew 20:100",
                         "Matthew 0:1-1:2", "Matthew 28:20-29:0"):
            with self.subTest(citation=citation):
                self.input.write_text(original.replace("Matthew 20:1-16a", citation))
                with self.assertRaisesRegex(ValueError, "bounds|counts no verses"):
                    self.dossier()
                done = self.run_cli("loci", "--json")
                self.assertEqual(done.returncode, 1, done.stdout)
        self.input.write_text(original)

    def test_valid_cross_chapter_and_whole_chapter_queries_keep_every_verse(self):
        original = self.input.read_text()
        for citation, expected in (
            ("Matthew 20:34-21:2", ("Matt.20.34", "Matt.21.1", "Matt.21.2")),
            ("Matthew 20", tuple(f"Matt.20.{verse}" for verse in range(1, 35))),
        ):
            with self.subTest(citation=citation):
                self.input.write_text(original.replace("Matthew 20:1-16a", citation))
                self.assertEqual(self.dossier().element("gospel").loci, expected)

    def test_owner_symlink_cannot_hide_a_different_family(self):
        foreign = self.root / "src/gpt/liturgy/roman-rite/1962/propers/owner.md"
        self.write(foreign, self.owner.read_text())
        self.owner.unlink()
        self.owner.symlink_to(foreign)
        with self.assertRaisesRegex(ValueError, "different owner"):
            self.dossier()

    def test_epiphany_vigil_supplement_only_enters_vigil_dependencies(self):
        owner = self.leaf.parent / "shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md"
        supplement = owner.with_name("vigil.md")
        self.write(owner, "Shared fixture.\n")
        self.write(supplement, "Vigil fixture.\n")
        for form in ("day", "vigil"):
            slug = f"pc-s09-epiphany-of-the-lord-abc-{form}"
            formula = f"PC-S09-ABC-{form.upper()}"
            document = DOCUMENT.replace(self.leaf.name, slug)
            leaf = self.root / "src/gpt" / document
            shutil.copytree(self.leaf, leaf)
            for suffix in (inputs.INPUT, "proper-components.toml"):
                path = leaf / suffix
                path.write_text(path.read_text().replace(DOCUMENT, document)
                                .replace("PC-S51-A", formula)
                                .replace("ordinary-time/weeks/25", "formularies/pc-s09-epiphany-of-the-lord"))
            self.write(self.registry / "formula-dispositions.md",
                       f"| `{formula}` | `{slug}` | Adopted fixture. |\n")
            found = chronology.dossier(document, root=self.root, provider="gpt")
            paths = dict(found.appointment_dependencies)
            self.assertIn(owner.relative_to(self.root).as_posix(), paths)
            self.assertEqual(supplement.relative_to(self.root).as_posix() in paths, form == "vigil")

    def test_another_registered_formula_uses_only_its_own_explicit_inputs(self):
        # A synthetic fixture proves that identity handling is registry-based,
        # without claiming these fixture citations are that Sunday's appointments.
        document = DOCUMENT.replace("pc-s51-twenty-fifth-sunday-in-ordinary-time-year-a",
                                    "pc-s42-sixteenth-sunday-in-ordinary-time-year-b")
        leaf = self.root / "src/gpt" / document
        shutil.copytree(self.leaf, leaf)
        for suffix in (inputs.INPUT, "proper-components.toml"):
            path = leaf / suffix
            path.write_text(path.read_text().replace(DOCUMENT, document)
                            .replace("PC-S51-A", "PC-S42-B").replace("weeks/25/", "weeks/16/"))
        owner = leaf.parent / "shared/ordinary-time/weeks/16/propers/verified.md"
        self.write(owner, "Synthetic same-family Week 16 appointment fixture.\n")
        self.write(self.registry / "formula-dispositions.md",
                   f"| `PC-S42-B` | `{leaf.name}` | Adopted fixture. |\n")
        found = chronology.dossier(document, root=self.root, provider="gpt")
        self.assertEqual(found.mass, "PC-S42-B")
        self.assertEqual(found.calendar, "postconciliar")
        paths = {path for path, digest in found.appointment_dependencies}
        self.assertIn(owner.relative_to(self.root).as_posix(), paths)
        self.assertNotIn(self.owner.relative_to(self.root).as_posix(), paths)

    def replacement_fixture(self, formula="PC-R07-ABC", slug="pc-r07-all-saints-abc",
                            stem="pc-r07-all-saints"):
        # Reuse synthetic citations only to test the adapter. This fixture is
        # not a claim about the replacement's appointed pericopes or wording.
        document = DOCUMENT.replace("temporal/pc-s51-twenty-fifth-sunday-in-ordinary-time-year-a",
                                    f"general-calendar/{slug}")
        leaf = self.root / "src/gpt" / document
        owner = leaf.parent / f"shared/formularies/{stem}/propers/verified.md"
        shutil.copytree(self.leaf, leaf)
        self.write(owner, "Synthetic same-edition replacement appointment audit.\n")
        for path in leaf.rglob("*"):
            if path.is_file():
                path.write_text(path.read_text().replace(DOCUMENT, document)
                                .replace("PC-S51-A", formula)
                                .replace(self.owner.relative_to(self.root).as_posix(),
                                         owner.relative_to(self.root).as_posix()))
        self.write(self.registry / "formula-dispositions.md",
                   "| Formula key | Full publication slug | Canonical owner | Disposition |\n"
                   "| --- | --- | --- | --- |\n"
                   f"| `{formula}` | `{slug}` | "
                   f"[Owner](../general-calendar/shared/formularies/{stem}/propers/verified.md) | "
                   "Adopted synthetic adapter fixture. |\n")
        return document, leaf, owner

    def all_souls_dispositions(self, coverages):
        stem = "pc-r08-commemoration-of-all-the-faithful-departed"
        lines = ["| Formula key | Full publication slug | Canonical owner | Disposition |",
                 "| --- | --- | --- | --- |"]
        for coverage in coverages:
            suffix = "abc" if coverage == "ABC" else f"year-{coverage.lower()}"
            for number in (1, 2, 3):
                lines.append(f"| `PC-R08-{coverage}-FORMULARY-{number}` | "
                             f"`{stem}-{suffix}-formulary-{number}` | "
                             f"[Owner](../general-calendar/shared/formularies/{stem}/propers/verified.md) | "
                             "Adopted synthetic adapter fixture. |")
        return "\n".join(lines) + "\n"

    def test_all_souls_dossier_requires_one_complete_edition_expansion(self):
        stem = "pc-r08-commemoration-of-all-the-faithful-departed"
        documents = {}
        for coverage, suffix in (("ABC", "abc"), ("A", "year-a")):
            documents[coverage], _, _ = self.replacement_fixture(
                f"PC-R08-{coverage}-FORMULARY-1", f"{stem}-{suffix}-formulary-1", stem)
        disposition = self.registry / "formula-dispositions.md"
        for coverages, chosen in ((("ABC",), "ABC"), (("A", "B", "C"), "A")):
            with self.subTest(selected=coverages):
                disposition.write_text(self.all_souls_dispositions(coverages))
                found = chronology.dossier(documents[chosen], root=self.root, provider="gpt")
                self.assertEqual(found.mass, f"PC-R08-{chosen}-FORMULARY-1")
                self.assertEqual(found.calendar, "postconciliar")
        for coverages in (("ABC", "A", "B", "C"), ("ABC", "A"), ("A",)):
            disposition.write_text(self.all_souls_dispositions(coverages))
            for coverage in ("ABC", "A"):
                with self.subTest(adopted=coverages, target=coverage), self.assertRaises(ValueError):
                    chronology.dossier(documents[coverage], root=self.root, provider="gpt")
        disposition.write_text("PC-R08 unresolved; no approved edition expansion selected.\n")
        for document in documents.values():
            with self.assertRaises(ValueError):
                chronology.dossier(document, root=self.root, provider="gpt")

    def test_all_souls_dossier_rejects_inconsistent_sibling_rows(self):
        stem = "pc-r08-commemoration-of-all-the-faithful-departed"
        document, _, _ = self.replacement_fixture(
            "PC-R08-ABC-FORMULARY-1", f"{stem}-abc-formulary-1", stem)
        original = self.all_souls_dispositions(("ABC",))
        disposition = self.registry / "formula-dispositions.md"
        for content in (
            original + original.splitlines()[-1] + "\n",
            original.replace("`PC-R08-ABC-FORMULARY-3`", "`PC-R08-A-FORMULARY-3`"),
            original.replace(f"`{stem}-abc-formulary-3`", f"`{stem}-year-a-formulary-3`"),
            original.replace(f"`{stem}-abc-formulary-3`", "`an-unregistered-slug`"),
            original.replace(f"`{stem}-abc-formulary-3` | [Owner](../general-calendar/",
                             f"`{stem}-abc-formulary-3` | [Owner](../temporal/"),
        ):
            with self.subTest(content=content):
                disposition.write_text(content)
                with self.assertRaisesRegex(ValueError, "PC-R08"):
                    chronology.dossier(document, root=self.root, provider="gpt")

    def test_replacement_chronology_uses_only_general_calendar_edition_inputs(self):
        document, leaf, owner = self.replacement_fixture()
        with patch.object(chronology, "_calendar_document", side_effect=AssertionError("calendar import")):
            found = chronology.dossier(document, root=self.root, provider="gpt")
        self.assertEqual((found.calendar, found.mass), ("postconciliar", "PC-R07-ABC"))
        self.assertEqual([element.key for element in found.elements], self.keys)
        self.assertEqual(found.element("communion-ps119").loci, ("Ps.118.4", "Ps.118.5"))
        paths = dict(found.appointment_dependencies)
        self.assertIn(owner.relative_to(self.root).as_posix(), paths)
        self.assertIn((leaf / inputs.INPUT).relative_to(self.root).as_posix(), paths)
        self.assertNotIn(self.owner.relative_to(self.root).as_posix(), paths)
        self.assertFalse(any("/1962/" in name for name in paths))
        for command in ("record", "annotations"):
            args = [sys.executable, str(ROOT / "tools/proper-chronology"), command,
                    "--document", document, "--provider", "gpt", "--root", str(self.root)]
            self.assertEqual(subprocess.run(args + ["--write"], capture_output=True).returncode, 0)
            self.assertEqual(subprocess.run(args + ["--check"], capture_output=True).returncode, 0)
        owner.write_text(owner.read_text() + "Changed replacement appointment audit.\n")
        self.assertNotEqual(dict(chronology.dossier(document, root=self.root, provider="gpt")
                                 .appointment_dependencies), paths)

    def test_replacement_wrong_owner_family_formula_and_disposition_refuse(self):
        document, leaf, owner = self.replacement_fixture()
        source = leaf / inputs.INPUT
        original = source.read_text()
        for before, after in (
            ("PC-R07-ABC", "PC-S51-A"),
            ("PC-R07-ABC", "PC-R07-ABC-VIGIL"),
            ("calendar = \"postconciliar\"", "calendar = \"roman-1962\""),
            (owner.relative_to(self.root).as_posix(), self.owner.relative_to(self.root).as_posix()),
        ):
            with self.subTest(after=after):
                source.write_text(original.replace(before, after))
                with self.assertRaises(ValueError):
                    chronology.dossier(document, root=self.root, provider="gpt")
        source.write_text(original)
        disposition = self.registry / "formula-dispositions.md"
        disposition.write_text(disposition.read_text().replace("../general-calendar/", "../temporal/"))
        with self.assertRaisesRegex(ValueError, "different canonical shared owner"):
            chronology.dossier(document, root=self.root, provider="gpt")

    SOLEMNITY = ("PC-G03-ABC", "pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc",
                 "pc-g03-immaculate-conception-of-the-blessed-virgin-mary")

    def test_solemnity_chronology_uses_only_general_calendar_edition_inputs(self):
        document, leaf, owner = self.replacement_fixture(*self.SOLEMNITY)
        with patch.object(chronology, "_calendar_document", side_effect=AssertionError("calendar import")):
            found = chronology.dossier(document, root=self.root, provider="gpt")
        self.assertEqual((found.calendar, found.mass), ("postconciliar", "PC-G03-ABC"))
        self.assertEqual([element.key for element in found.elements], self.keys)
        paths = dict(found.appointment_dependencies)
        self.assertIn(owner.relative_to(self.root).as_posix(), paths)
        self.assertIn((leaf / inputs.INPUT).relative_to(self.root).as_posix(), paths)
        self.assertNotIn(self.owner.relative_to(self.root).as_posix(), paths)
        self.assertFalse(any("/1962/" in name for name in paths))

    def test_solemnity_wrong_formula_owner_and_disposition_refuse(self):
        document, leaf, owner = self.replacement_fixture(*self.SOLEMNITY)
        self.assertEqual(chronology.dossier(document, root=self.root, provider="gpt").mass, "PC-G03-ABC")
        source = leaf / inputs.INPUT
        original = source.read_text()
        for before, after in (
            ("PC-G03-ABC", "PC-G03-A"),
            ("PC-G03-ABC", "PC-G04-ABC"),
            ("PC-G03-ABC", "PC-R07-ABC"),
            (owner.relative_to(self.root).as_posix(), self.owner.relative_to(self.root).as_posix()),
        ):
            with self.subTest(after=after):
                source.write_text(original.replace(before, after))
                with self.assertRaises(ValueError):
                    chronology.dossier(document, root=self.root, provider="gpt")
        source.write_text(original)
        disposition = self.registry / "formula-dispositions.md"
        adopted = disposition.read_text()
        for content, message in (
            (adopted.replace("Adopted synthetic", "Unresolved synthetic"),
             "exact adopted edition registry disposition"),
            (adopted.replace("`PC-G03-ABC`", "`PC-G03-A`"), "exact edition registry disposition"),
            (adopted.replace("formularies/pc-g03-immaculate-conception-of-the-blessed-virgin-mary/",
                             "formularies/pc-g02-annunciation-of-the-lord/"),
             "different canonical shared owner"),
            (adopted.replace("../general-calendar/", "../temporal/"), "different canonical shared owner"),
        ):
            with self.subTest(disposition=content):
                disposition.write_text(content)
                with self.assertRaisesRegex(ValueError, message):
                    chronology.dossier(document, root=self.root, provider="gpt")
        disposition.write_text(adopted)
        temporal = document.replace("/general-calendar/", "/temporal/")
        shutil.copytree(leaf, self.root / "src/gpt" / temporal)
        with self.assertRaises(ValueError):
            chronology.dossier(temporal, root=self.root, provider="gpt")

    def test_legacy_record_schema_and_projection_are_unchanged(self):
        # The production 1962 leaf now opts into an explicit comparison, so
        # isolate the no-comparison path this compatibility assertion owns.
        with patch.object(chronology, "_profile_comparisons", return_value=((), ())):
            found = chronology.dossier(LEGACY)
        self.assertEqual(found.calendar, "roman-1962")
        self.assertEqual(found.appointment_dependencies, ())
        record = chronology.render(found)
        self.assertEqual(tomllib.loads(record)["schema"], 2)
        self.assertNotIn("appointment_dependencies", record)
        self.assertNotIn("appointment_notes", record)
        self.assertNotIn("appointment-dependency", chronology.render_annotations_tex(chronology.annotations(found)))


if __name__ == "__main__":
    unittest.main()
