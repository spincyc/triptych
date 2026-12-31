"""The source pack: its schema, the marks in the TeX, and the worksheet."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _source_pack as pack  # noqa: E402

DOCUMENT = "liturgy/roman-rite/1962/propers/temporal/probe"
ORIGINAL = ("Quid est autem levare animam? Amare. Ibi enim est anima ubi "
            "amat, non ubi habitat; et eo pergit quo amat.")
ENGLISH = ("What is it to lift up the soul? To love. For the soul is where "
           "it loves and not where it dwells, and it goes where it loves.")
PASSAGE = {
    "key": "aug-ps24-1", "author": "St Augustine",
    "work": "Enarrationes in Psalmos", "locus": "Ps 24, 1",
    "source_id": "passage.probe.1", "language": "la",
    "says": "To lift up the soul is to love.", "original": ORIGINAL,
    "english": ENGLISH, "translation": "own",
}
MANIFEST = """schema = 2
[[components]]
key = "appointed"
kind = "appointed-text"
path = "propers/appointed.tex"
modes = ["research"]
[[components]]
key = "treatment"
kind = "proper-treatment"
path = "sections/treatment.tex"
modes = ["research"]
[[components]]
key = "apparatus"
kind = "terminal-apparatus"
path = "sections/apparatus.tex"
modes = ["research"]
[[components]]
key = "concise"
kind = "integrated-commentary"
path = "sections/concise.tex"
modes = ["synthesis"]
[[components]]
key = "sermon"
kind = "homily"
path = "sections/sermon.tex"
modes = ["homily"]
[[components]]
key = "note"
kind = "terminal-apparatus"
path = "sections/note.tex"
modes = ["homily"]
"""
MARKED = "He loves.\\footnote{On Ps 24.}\n%@ aug-ps24-1\n"


def toml(rows, head='schema = 1\ncontract = "source-pack-v1"\n'):
    out = [head]
    for row in rows:
        out.append("[[passages]]")
        out += [f"{key} = '''{value}'''" for key, value in row.items()]
    return "\n".join(out) + "\n"


class Leaf(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.leaf = self.root / "src/gpt" / DOCUMENT
        for name in ("research", "sections", "propers"):
            (self.leaf / name).mkdir(parents=True)
        self.write("proper-components.toml", MANIFEST)
        self.write("research/source-bindings.toml",
                   '[[bindings]]\nsource_id = "passage.probe.1"\n')
        self.write("propers/appointed.tex",
                   "Unto thee have I lifted up my soul, O Lord.\n")
        self.write("sections/apparatus.tex", "Scope.\\footnote{No mark.}\n")
        for name in ("treatment", "concise", "note"):
            self.write(f"sections/{name}.tex", MARKED)
        self.write("sections/sermon.tex", "Love lifts you up.\n")
        self.pack(PASSAGE)

    def write(self, name, text):
        (self.leaf / name).write_text(text, encoding="utf-8")

    def pack(self, *rows, **options):
        self.write("research/source-pack.toml", toml(rows, **options))

    def research(self):
        return pack.check_research(self.leaf, self.root)

    def content(self, *editions):
        return pack.check_content(self.leaf, self.root,
                                  editions or pack.EDITIONS)[0]


class ResearchPhase(Leaf):
    def refuse(self, words, **changes):
        row = {**PASSAGE, **changes}
        self.pack({key: value for key, value in row.items()
                   if value is not None})
        found = self.research()
        self.assertTrue(any(words in one for one in found.passages),
                        (words, found.passages))
        self.assertEqual(found.bindings, [])

    def test_a_sound_pack_passes(self):
        found = self.research()
        self.assertEqual((found.passages, found.bindings), ([], []))

    def test_each_field_rule(self):
        self.refuse("says", says=None)
        self.refuse("locus", locus=None)
        self.refuse("original", original=None)
        self.refuse("english", english=None, translation=None)
        self.refuse("translation", translation=None)
        self.refuse("source", source="a misspelt field")
        self.refuse("withheld", withheld="in copyright")

    def test_withheld_words_need_only_their_reason(self):
        row = {key: value for key, value in PASSAGE.items()
               if key not in ("original", "english", "translation")}
        self.pack({**row, "withheld": "the edition is in copyright"})
        self.assertEqual(self.research().passages, [])

    def test_a_key_is_used_once(self):
        self.pack(PASSAGE, PASSAGE)
        self.assertIn("used twice", " ".join(self.research().passages))

    def test_an_unregistered_passage_is_its_own_failure(self):
        row = {key: value for key, value in PASSAGE.items()
               if key not in ("source_id", "says")}
        self.pack(row)
        found = self.research()
        self.assertEqual(found.bindings, [
            "passage aug-ps24-1 has no source_id: source-registration fills "
            "it in"])
        self.assertEqual(len(found.passages), 1)
        self.assertIn("says", found.passages[0])

    def test_an_unbound_source_is_a_binding_failure(self):
        self.pack({**PASSAGE, "source_id": "passage.other"})
        found = self.research()
        self.assertEqual(found.passages, [])
        self.assertIn("is not bound", found.bindings[0])

    def test_a_missing_or_broken_pack_is_reported(self):
        self.write("research/source-pack.toml", "schema = \n")
        self.assertIn("does not parse", self.research().passages[0])
        (self.leaf / "research/source-pack.toml").unlink()
        self.assertIn("is missing", self.research().passages[0])

    def test_the_two_halves_can_be_run_apart(self):
        self.pack({key: value for key, value in PASSAGE.items()
                   if key != "source_id"})
        self.assertEqual(self.run_tool("--only", "passages")[0], 0)
        code, errors = self.run_tool("--only", "bindings")
        self.assertEqual(code, 1)
        self.assertIn("has no source_id", errors)
        self.assertEqual(self.run_tool()[0], 1)

    def run_tool(self, *options):
        import subprocess

        done = subprocess.run(
            [sys.executable, str(ROOT / "scripts/_source_pack.py"), "check",
             "--root", str(self.root), "--provider", "gpt", "--document",
             DOCUMENT, "--phase", "research", *options],
            capture_output=True, text=True)
        return done.returncode, done.stderr


class HeldText(unittest.TestCase):
    def finding(self, original, whole=True, text=ORIGINAL, language="la"):
        return pack.held_finding(
            {**PASSAGE, "original": original},
            pack.Held(language, pack.letters(text), whole))

    def test_spelling_and_pointing_do_not_count(self):
        self.assertIsNone(self.finding(
            "QUID EST AUTEM leuare\nanimam: amáre ... non ubi habitat"))

    def test_changed_words_fail(self):
        kind, words = self.finding(
            "Quid est autem levare animam? Amare. Ibi enim est cor ubi amat")
        self.assertEqual(kind, "problem")
        self.assertIn("is not in the held text", words)

    def test_an_excerpt_does_not_decide_what_it_lacks(self):
        self.assertEqual(self.finding(
            "Omnia vincit amor et nos cedamus amori", whole=False)[0], "note")

    def test_an_own_translation_is_never_compared(self):
        self.assertIsNone(self.finding("Alia verba", language="en"))


class Marks(Leaf):
    def treatment(self, text):
        self.write("sections/treatment.tex", text)
        return self.content("research")

    def refuse(self, words, text):
        problems = self.treatment(text)
        self.assertTrue(any(words in one for one in problems),
                        (words, problems))

    def test_marked_notes_pass_and_the_apparatus_is_free(self):
        self.assertEqual(self.content(), [])

    def test_an_unmarked_note_fails_with_its_line(self):
        self.refuse("sections/treatment.tex:3: this note carries no mark",
                    MARKED + "Again.\\footnote{Ibid.}\n")

    def test_an_unknown_key_fails(self):
        self.refuse("%@ nobody names no passage",
                    "He loves.\\footnote{On Ps 24.}\n%@ aug-ps24-1 nobody\n")

    def test_none_needs_its_reason(self):
        text = MARKED + "A feast.\\footnote{Missal, 12.}\n%@ none"
        self.refuse("needs a reason", text + "\n")
        self.assertEqual(self.treatment(text + ": the page only\n"), [])

    def test_a_mark_stands_on_its_own_line(self):
        self.refuse("on a line of its own",
                    MARKED + "He loves.\\footnote{Here.} %@ aug-ps24-1\n")

    def test_a_mark_needs_a_sentence(self):
        self.refuse("follows no sentence", "%@ aug-ps24-1\n\n" + MARKED)

    def test_a_treatment_rests_on_at_least_one_passage(self):
        self.refuse("marks no passage", "The Mass begins.\n")

    def test_one_line_may_name_several_passages(self):
        self.pack(PASSAGE, {**PASSAGE, "key": "greg-1"})
        self.assertEqual(self.treatment(
            "Both say it.\\footnote{Two.}\n%@ aug-ps24-1 greg-1\n"), [])

    def test_a_mark_does_not_reach_back_over_a_sentence(self):
        self.refuse("carries no mark",
                    "One.\\footnote{A.} Two is another sentence.\n"
                    "%@ aug-ps24-1\n")

    def test_an_escaped_percent_is_not_a_mark(self):
        self.assertEqual(self.treatment(MARKED + "Ten \\%@ home.\n"), [])

    def test_a_changed_quotation_fails(self):
        said = "Augustine says, ``{}.''\\footnote{{Here.}}\n%@ aug-ps24-1\n"
        self.assertEqual(self.treatment(said.format(
            "the soul is where it loves and not where it dwells")), [])
        self.refuse("is close to the marked passage", said.format(
            "What is it to lift up the soul? To love. For the soul is where "
            "it loves and not where it lives"))

    def test_a_quotation_from_elsewhere_is_only_noted(self):
        self.write("sections/treatment.tex",
                   "John says, ``In the beginning was the Word, and the Word "
                   "was with God.''\\footnote{Here.}\n%@ aug-ps24-1\n")
        problems, notes, _ = pack.check_content(
            self.leaf, self.root, ("research",))
        self.assertEqual(problems, [])
        self.assertIn("In the beginning", notes[0])


class Worksheet(Leaf):
    def test_each_sentence_stands_beside_its_passage(self):
        self.pack({**PASSAGE, "limits": "It does not say how."})
        self.write("sections/treatment.tex",
                   "First.\n\nHe \\emph{loves}.\\footnote{On \\work{Ps} 24.}\n"
                   "%@ aug-ps24-1\nBare.\\footnote{Missal.}\n")
        sheet = pack.worksheet(self.leaf, self.root, "research")
        for words in ("sections/treatment.tex:3", "**Text.** He loves.",
                      "**Note.** On Ps 24.", "> " + ORIGINAL, "> " + ENGLISH,
                      "Says: To lift up the soul is to love.",
                      "Limits: It does not say how.", "**UNMARKED.**",
                      "1 unmarked notes"):
            self.assertIn(words, sheet)

    def test_a_repeated_passage_is_printed_once(self):
        self.write("sections/treatment.tex", MARKED + MARKED)
        sheet = pack.worksheet(self.leaf, self.root, "research")
        self.assertEqual(sheet.count("> " + ORIGINAL), 1)
        self.assertIn("Full text at entry 1", sheet)


if __name__ == "__main__":
    unittest.main()
