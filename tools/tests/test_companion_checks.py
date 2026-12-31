"""What the companions print: length, overlap, names, production facts."""

import io
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from _house_voice import production_vocabulary  # noqa: E402
from tools.tests.test_content_preflight_study import (  # noqa: E402
    PREFLIGHT, StudyLeaf)

COMPONENTS = (
    ("treatment", "proper-treatment", "research", "research"),
    ("inventory", "front-matter", "synthesis", "inventory"),
    ("overview", "front-matter", "synthesis", "overview"),
    ("themes", "front-matter", "synthesis", "themes"),
    ("commentary", "integrated-commentary", "synthesis", "synthesis"),
    ("speech", "homily", "homily", "homily"),
    ("note", "terminal-apparatus", "homily", "note"),
)


def sentence(seed, count):
    return " ".join(f"w{seed}x{number}" for number in range(count)) + ".\n"


class Companions(StudyLeaf, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.manifest()
        self.write_provenance(version="27")
        for name in ("inventory", "overview", "themes"):
            self.write(name, "")
        self.write("note", "A note.\n")
        for edition, names in (("synthesis", ("overview", "themes", "synthesis")),
                               ("homily", ("homily", "note"))):
            (self.leaf / f"{edition}.tex").write_text("".join(
                f"\\input{{{self.document}/sections/{name}}}\n" for name in names))

    def manifest(self, pin=""):
        rows = "".join(
            f'[[components]]\nkey = "{key}"\nkind = "{kind}"\n'
            f'path = "sections/{path}.tex"\nmodes = ["{mode}"]\n'
            for key, kind, mode, path in COMPONENTS)
        roles = "".join(f'{role} = "{role}"\n' for role in
                        ("inventory", "overview", "themes", "commentary"))
        (self.leaf / "proper-components.toml").write_text(
            f"schema = 2\n{pin}[presentation]\n{roles}{rows}")

    def problems(self, name, edition):
        return self.check(name, edition)[0]


class ScopeTests(Companions):
    NAMES = ("companion-length", "companion-overlap", "interpretation-names",
             "production-vocabulary")

    def faulty(self):
        self.write("synthesis", "The second interpretation counts 1,200 words.\n")
        self.write("research", "Mercy.\n")

    def test_only_version_27_or_the_pin_binds(self):
        self.faulty()
        for version, pin, bound in (("26", "", False), ("27", "", True),
                                    ("26", 'coverage_contract = "argued-elements-v1"\n', True)):
            self.write_provenance(version=version)
            self.manifest(pin)
            for name in self.NAMES:
                if name == "companion-overlap":
                    continue
                with self.subTest(name=name, version=version, pin=pin):
                    problems, summary = self.check(name, "synthesis")
                    self.assertEqual(bool(problems), bound)
                    if not bound:
                        self.assertIn("not in scope", summary)


class LengthTests(Companions):
    def test_the_concise_study_keeps_its_range(self):
        for count, passes in ((3199, False), (3200, True), (5000, True), (5001, False)):
            self.write("synthesis", sentence("c", count))
            with self.subTest(count=count):
                self.assertEqual(not self.problems("companion-length", "synthesis"), passes)

    def test_notes_inventory_comments_and_references_are_not_counted(self):
        self.write("synthesis", sentence("c", 3199) + "\\footnote{" + sentence("n", 900)
                   + "}\n% " + sentence("k", 50) + "\n%@ some-key other-key\n")
        self.write("inventory", sentence("i", 900))
        self.assertIn("3,199 words", self.problems("companion-length", "synthesis")[0])

    def test_the_homily_note_is_counted_without_its_references(self):
        for heading in ("\\section*{References}", "\\section*{Referencias}"):
            self.write("note", sentence("n", 250) + heading + "\n" + sentence("r", 400))
            with self.subTest(heading=heading):
                self.assertEqual(self.problems("companion-length", "homily"), [])
        self.write("note", sentence("n", 251))
        self.assertIn("251 words", self.problems("companion-length", "homily")[0])

    def test_the_counts_can_be_read_at_any_version(self):
        self.write_provenance(version="26")
        self.write("synthesis", sentence("c", 120))
        self.assertIn("concise study: 120 words", PREFLIGHT.measures(self.leaf, "synthesis"))
        self.write("homily", sentence("h", 90))
        self.write("research", sentence("r", 70) + "\\footnote{" + sentence("n", 30) + "}\n")
        self.assertIn("homily: 90 spoken words", PREFLIGHT.measures(self.leaf, "homily"))
        self.assertIn("expansive study: 70 words", PREFLIGHT.measures(self.leaf, "research"))


class OverlapTests(Companions):
    def test_copied_sentences_fail_and_are_shown(self):
        shared = sentence("s", 60)
        self.write("research", shared)
        self.write("synthesis", shared + sentence("c", 200))
        problems = self.problems("companion-overlap", "synthesis")
        self.assertIn("limit is 15%", problems[0])
        self.assertIn("60 words from the study", problems[1])

    def test_new_writing_passes(self):
        self.write("research", sentence("s", 200))
        self.write("synthesis", sentence("s", 12) + sentence("c", 200))
        self.assertEqual(self.problems("companion-overlap", "synthesis"), [])

    def test_quoted_words_do_not_count(self):
        shared = "``" + sentence("s", 60).strip() + "''\n"
        self.write("research", shared)
        self.write("synthesis", shared + sentence("c", 60))
        self.assertEqual(self.problems("companion-overlap", "synthesis"), [])


class NameTests(Companions):
    def hits(self, text, readings=True):
        return PREFLIGHT.interpretations_by_number(text, readings)

    def test_a_number_alone_is_refused(self):
        for text in ("The second interpretation follows Jerome.",
                     "The first and third interpretations agree.",
                     "The first two interpretations agree.",
                     "The third reading hears Israel.",
                     "La segunda interpretaci\u00f3n parte de la tarea.",
                     "This is the study's first interpretation."):
            with self.subTest(text=text):
                self.assertEqual(len(self.hits(text)), 1)

    def test_what_has_its_name_or_is_a_source_s_own_passes(self):
        for text in ("Second interpretation: the servant keeps watch.",
                     "The second interpretation, \\emph{The Servant Keeps Watch}, begins.",
                     "Jerome's second interpretation is milder.",
                     "His second interpretation is milder.",
                     "Augustine gives two interpretations. The first interpretation is moral.",
                     "The second interpretation of Jerome is milder.",
                     "This second interpretation begins with the lamp.",
                     "The first reading from Proverbs is read.",
                     "% The second interpretation\nMercy.",
                     "The second lesson at Matins."):
            with self.subTest(text=text):
                self.assertEqual(self.hits(text), [])

    def test_a_lection_is_not_an_interpretation(self):
        self.assertEqual(self.hits("The first reading is from Isaiah.", False), [])

    def test_the_place_is_named(self):
        self.write("synthesis", "Mercy.\nThe second interpretation follows.\n")
        self.assertIn("sections/synthesis.tex:2:",
                      self.problems("interpretation-names", "synthesis")[0])


class ProductionTests(Companions):
    def test_production_facts_are_refused(self):
        for text in ("The transcription's hash was recomputed and matched.",
                     "The attribution is Class A, with those limits.",
                     "This is the maintainer's own framing.",
                     "With unrelated readings the argument does not survive.",
                     "The speech has about 1,380 words.",
                     "It takes ten minutes at 130 words a minute.",
                     "The Latin was read at the research stage.",
                     "See \\texttt{research/scope.md}.",
                     "La homil\u00eda tiene 1412 palabras.",
                     "Unas 130 palabras por minuto."):
            with self.subTest(text=text):
                self.assertTrue(production_vocabulary(text))

    def test_ordinary_prose_passes(self):
        for text in ("Justinian's Digest was read at the gate.",
                     "Christ commits the keys to Peter.",
                     "He spoke three words to her.",
                     "The hope does not survive the night without grace.",
                     "Class A. Milner printed it.",
                     "Paul speaks of the first commandment with a promise.",
                     "% hash recomputed\nMercy."):
            with self.subTest(text=text):
                self.assertEqual(production_vocabulary(text), [])

    def test_the_terminal_note_is_read(self):
        self.write("note", "Mercy.\nThe hash was recomputed.\n")
        self.assertIn("sections/note.tex:2:",
                      self.problems("production-vocabulary", "homily")[0])


class CheckSetTests(Companions):
    def run_set(self, *options, edition="synthesis"):
        out, err = io.StringIO(), io.StringIO()
        argv = ["check-content-preflight", "--root", str(self.root), "--provider",
                "gpt", "--document", self.document, "--edition", edition, *options]
        with mock.patch.object(sys, "argv", argv), redirect_stdout(out), redirect_stderr(err):
            code = PREFLIGHT.main()
        return code, out.getvalue(), err.getvalue()

    def identity(self):
        return [part for name, key in (
            ("workflow", "workflow_id"), ("workflow-version", "workflow_version"),
            ("workflow-digest", "workflow_digest"), ("run-id", "run_id"),
            ("seed-commit", "seed_commit"))
            for part in (f"--run-{name}" if name != "run-id" else "--run-id",
                         self.run[key])]

    def test_the_set_runs_every_check_and_prints_only_failures(self):
        passed = lambda *_: ([], "fine")  # noqa: E731
        failed = lambda *_: (["one", "two"], "")  # noqa: E731
        checks = {name: passed for name in PREFLIGHT.CHECKS}
        with mock.patch.dict(PREFLIGHT.CHECKS, checks), \
                mock.patch.dict(PREFLIGHT.RUN_CHECKS, {PREFLIGHT.RUN_CHECK: passed}):
            self.assertEqual(self.run_set("--check-set", "content"), (0, "", ""))
            with mock.patch.dict(PREFLIGHT.CHECKS, {"references-used": failed}):
                self.assertEqual(self.run_set("--check-set", "content"), (
                    1, "references-used (synthesis edition)\n  - one\n  - two\n", ""))

    def test_a_check_that_cannot_run_fails_under_its_id(self):
        def broken(*_):
            raise ValueError("no record")

        with mock.patch.dict(PREFLIGHT.CHECKS, {"bindings-valid": broken}):
            code, out, _ = self.run_set("--check-set", "content", *self.identity())
        self.assertEqual(code, 1)
        self.assertIn("bindings-valid (synthesis edition)\n  - no record\n", out)

    def test_the_run_s_identity_is_required(self):
        out = self.run_set("--check-set", "content")[1]
        self.assertIn("provenance-matches-run", out)

    def test_every_check_a_study_can_fail_is_in_the_set(self):
        self.assertEqual(set(PREFLIGHT.ALL_CHECKS) - set(PREFLIGHT.CHECK_SETS["content"]),
                         {"proposal-fields"})


if __name__ == "__main__":
    unittest.main()
