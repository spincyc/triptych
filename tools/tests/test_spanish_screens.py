"""The Spanish (es-US) screens of the content preflight, and their English silence.

Each check is driven over a synthetic schema-2 study leaf whose identity lies
under the es-US edition-locale, so that `scripts/_site_languages.py` -- not
this file -- says it is Spanish. The passing leaf is the shape lane P writes:
its own prose in ustedes, Spanish Mass-part names and citations, its block
quotations in `spanishwitness` with their renderings recorded. Every
negative seeds one defect into that leaf and asserts the refusal names it.
The same leaf under the en-US edition-locale is told every Spanish check does
not apply, and an English leaf's existing screens read nothing Spanish.
"""

import importlib.machinery
import importlib.util
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "tools/check-content-preflight"
LOADER = importlib.machinery.SourceFileLoader("spanish_preflight", str(TOOL))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
PREFLIGHT = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(PREFLIGHT)
sys.path.insert(0, str(ROOT / "scripts"))
import _house_voice  # noqa: E402
import _spanish_screens as ES  # noqa: E402

TAIL = "propers/temporal/pc-s01-first-sunday-of-advent-year-b"
SPANISH_DOC = ("liturgy/roman-rite/postconciliar/"
               "misal-romano-tercera-edicion-es-us-2018/" + TAIL)
ENGLISH_DOC = ("liturgy/roman-rite/postconciliar/"
               "roman-missal-third-edition-en-us-2011/" + TAIL)
REAL_ENGLISH_LEAF = ENGLISH_DOC

SPANISH_CHECKS = ("spanish-verb-forms", "english-leakage", "citation-format",
                  "quotation-sources")

STUDY = r"""\section*{La espera del Señor}
\label{sec:espera}

La Antífona de entrada y la Oración colecta abren la Misa con una súplica.
El profeta pide que Dios rasgue los cielos (Is 63, 16b-17. 19b; 64, 2b-7).
San Jerónimo lee ese grito como la oración de un pueblo que esperaba
(\work{Commentarii in Isaiam} XVII). El Salmo responsorial responde con la
misma súplica (Sal 79 (80), 2-3), y en el Evangelio Jesús pide a sus
discípulos que velen (Mc 13, 33-37). Pablo da gracias por los corintios
(1~Cor 1, 3-9). La Iglesia reza \latin{Ad te levavi animam meam} y lo dice
en su lengua.
% Velad: a note to the author, which no reader sees.

\begin{spanishwitness}{Torres Amat, Isaías 63, 16}{torres-amat-is-63-16}
Pero vos, Señor, sois nuestro padre; y vuestro nombre es desde la eternidad
Redentor nuestro.
\end{spanishwitness}

\begin{spanishwitness}{San Jerónimo, traducción propia del latín}{jeronimo-is-17}
Ojalá rasgaras los cielos y descendieras.
\end{spanishwitness}

El Evangelio de Marcos lo dice así: «Velad, pues no sabéis cuándo vendrá el
dueño de la casa».

\section*{Referencias}
\begin{itemize}
\item San Jerónimo, \work{Commentarii in Isaiam} XVII, PL~24.
\item Biblia Torres Amat, Is 63, 16-17.
\end{itemize}
"""

GENERATED = r"""\section*{Scriptural Date and Location}
The Gospel of Mark was written about A.D. 70 (Is 63:16; Ps 80).
"""


class SpanishLeaf:
    """A schema-2 study leaf in a scratch tree, with a tiny source library."""

    document = SPANISH_DOC

    def setUp(self):
        scratch = ROOT / ".scratch/spanish-screens"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.leaf = self.root / "src/claude" / self.document
        for directory in ("sections", "research", "generated"):
            (self.leaf / directory).mkdir(parents=True)
        (self.leaf / "proper-components.toml").write_text("schema = 2\n")
        (self.leaf / "main.tex").write_text(
            f"\\input{{{self.document}/sections/research}}\n"
            f"\\input{{{self.document}/generated/scriptural-date-location}}\n")
        for entry, edition in (("synthesis.tex", "synthesis"),
                               ("homily.tex", "homily")):
            (self.leaf / entry).write_text(
                f"\\input{{{self.document}/sections/{edition}}}\n")
            self.write(edition, "\\section*{Misericordia}\n"
                       "San Agustín enseña la misericordia.\n")
        self.write("research", STUDY)
        (self.leaf / "generated/scriptural-date-location.tex").write_text(
            GENERATED)
        self.renderings()
        self.library()
        PREFLIGHT.flag_defined.cache_clear()

    def write(self, edition, text):
        (self.leaf / f"sections/{edition}.tex").write_text(text)

    def replace(self, old, new, edition="research"):
        path = self.leaf / f"sections/{edition}.tex"
        text = path.read_text()
        self.assertIn(old, text)
        path.write_text(text.replace(old, new))

    def renderings(self, own_language="la", own_source=None,
                   witness_source=None, extra=""):
        own_source = own_source or "edition.jerome.commentarii-in-isaiam.pl-24"
        witness_source = witness_source or "edition.torres-amat.biblia.1825"
        (self.leaf / "research/renderings.toml").write_text(
            'schema = 1\n'
            'record_type = "proper-study-renderings"\n'
            f'document = "{self.document}"\n'
            'language = "es-US"\n\n'
            '[[renderings]]\n'
            'key = "torres-amat-is-63-16"\n'
            'voice = "scripture-study-text"\n'
            'language = "es"\n'
            f'source_id = "{witness_source}"\n'
            'locus = "Is 63, 16"\n\n'
            '[[renderings]]\n'
            'key = "jeronimo-is-17"\n'
            'voice = "own-rendering"\n'
            'language = "es"\n'
            f'original_source_id = "{own_source}"\n'
            f'original_language = "{own_language}"\n'
            'original_locus = "XVII, PL 24, col. 645"\n'
            'locus = "Is 64, 1"\n' + extra)

    def library(self):
        works = self.root / "src/sources/works"
        for author, work, edition, language in (
                ("torres-amat", "biblia", "1825", "es"),
                ("jerome", "commentarii-in-isaiam", "pl-24", "la"),
                ("douay", "bible", "challoner-1750", "en")):
            path = works / author / work / "editions" / edition
            path.mkdir(parents=True)
            (path / "edition.toml").write_text(
                'schema = 1\nrecord_type = "edition"\n'
                f'id = "edition.{author}.{work}.{edition}"\n'
                f'work_id = "work.{author}.{work}"\n'
                f'title = "{work}"\nlanguage = "{language}"\n')
            passages = path / "passages"
            passages.mkdir()
            (passages / "one.toml").write_text(
                'schema = 2\nrecord_type = "passage"\n'
                f'id = "passage.{author}.{work}.{edition}.one"\n'
                f'edition_id = "edition.{author}.{work}.{edition}"\n')

    def check(self, name, edition="research"):
        return PREFLIGHT.CHECKS[name](self.leaf, self.root, edition)

    def refused(self, name, *needles, edition="research"):
        problems, _summary = self.check(name, edition)
        text = "\n".join(problems)
        for needle in needles:
            self.assertIn(needle, text, problems)
        return problems


class TheSpanishLeafPasses(SpanishLeaf, unittest.TestCase):
    def test_the_language_is_the_site_record_s_answer(self):
        self.assertEqual(ES.leaf_language(self.leaf, self.root), "es-US")

    def test_every_spanish_check_passes_the_well_formed_leaf(self):
        for name in SPANISH_CHECKS:
            with self.subTest(check=name):
                problems, summary = self.check(name)
                self.assertEqual(problems, [])
                self.assertNotIn("not applicable", summary)

    def test_the_adapted_english_screens_pass_it_in_spanish(self):
        for name in ("references-used", "structural-meta-labels",
                     "house-voice"):
            with self.subTest(check=name):
                problems, summary = self.check(name)
                self.assertEqual(problems, [])
                self.assertIn("es-US", summary)

    def test_the_spanish_loci_are_held_to_the_body(self):
        _problems, summary = self.check("references-used")
        self.assertIn("loci held to it", summary)

    def test_the_synthesis_edition_reads_its_own_prose(self):
        for name in SPANISH_CHECKS:
            with self.subTest(check=name):
                self.assertEqual(self.check(name, "synthesis")[0], [])


class SpanishVerbForms(SpanishLeaf, unittest.TestCase):
    def test_a_vosotros_sentence_is_refused(self):
        self.replace("Pablo da gracias", "Vosotros estáis llamados a velar. "
                     "Pablo da gracias")
        problems = self.refused("spanish-verb-forms", "'Vosotros'",
                                "'estáis'", "sections/research.tex:")
        self.assertEqual(len(problems), 2)

    def test_the_possessive_clitic_and_imperative_are_refused(self):
        self.replace("Pablo da gracias",
                     "Os lo digo: velad sobre vuestra casa. Pablo da gracias")
        self.refused("spanish-verb-forms", "'Os'", "'velad'", "'vuestra'")

    def test_a_witness_hosea_and_latin_are_not_the_study_s_words(self):
        self.replace("Pablo da gracias",
                     r"\begin{latinproper}Laudem Domini loquetur os meum.\end{latinproper}"
                     "Oseas lo anuncia (Os 6, 1). Pablo da gracias")
        self.assertEqual(self.check("spanish-verb-forms")[0], [])
        self.replace("Pablo da gracias", "Pablo os da gracias")
        self.refused("spanish-verb-forms", "'os'")

    def test_nouns_in_is_are_not_verbs(self):
        self.replace("Pablo da gracias",
                     "El país espera, como París. En la fiesta de san "
                     "Francisco de Asís, dieciséis de los veintiséis esperan. Pablo da gracias")
        self.assertEqual(self.check("spanish-verb-forms")[0], [])

    def test_asis_as_a_verb_is_still_plural(self):
        self.replace("Pablo da gracias", "Si os asís a la cruz, Pablo da gracias")
        self.refused("spanish-verb-forms", "'asís'")


class EnglishLeakage(SpanishLeaf, unittest.TestCase):
    def test_an_english_mass_part_name_is_refused(self):
        self.replace("La Antífona de entrada", "La Entrance Antiphon")
        self.refused("english-leakage", "'Entrance Antiphon'",
                     "'Antífona de entrada'")

    def test_a_run_of_english_function_words_is_refused(self):
        self.replace("Pablo da gracias",
                     "This is the way he speaks. Pablo da gracias")
        self.refused("english-leakage", "'This is the'")

    def test_an_untranslated_heading_is_refused(self):
        self.replace("\\section*{Referencias}", "\\section*{References}")
        self.refused("english-leakage", "'References'", "references")

    def test_a_cited_english_title_is_not_leakage(self):
        self.replace("(\\work{Commentarii in Isaiam} XVII)",
                     "(\\work{The Gospel of the Kingdom and the Collect})")
        self.assertEqual(self.check("english-leakage")[0], [])

    def test_the_generated_page_is_not_read(self):
        # GENERATED is English and cites `Is 63:16`; it is input by main.tex.
        files = [path.name for path in PREFLIGHT.reader_facing(
            self.leaf, "research")]
        self.assertIn("scriptural-date-location.tex", files)
        self.assertEqual(self.check("english-leakage")[0], [])
        self.assertEqual(self.check("citation-format")[0], [])


class CitationFormat(SpanishLeaf, unittest.TestCase):
    def test_a_colon_citation_is_refused(self):
        self.replace("(Is 63, 16b-17. 19b; 64, 2b-7)", "(Is 63:16)")
        self.refused("citation-format", "'Is 63:16'", "colon")

    def test_an_english_book_name_is_refused(self):
        self.replace("(Mc 13, 33-37)", "(Mark 13:33)")
        self.refused("citation-format", "'Mark'")

    def test_a_psalm_with_one_numbering_is_refused(self):
        self.replace("(Sal 79 (80), 2-3)", "(Sal 79, 2-3)")
        self.refused("citation-format", "'Sal 79'", "both")

    def test_a_psalm_numbering_named_once_suffices(self):
        self.replace("(Sal 79 (80), 2-3)",
                     "(Sal 79, 2-3; los salmos se citan según la numeración "
                     "de la Vulgata)")
        self.assertEqual(self.check("citation-format")[0], [])


class QuotationSources(SpanishLeaf, unittest.TestCase):
    def test_an_unknown_rendering_key_is_refused(self):
        self.replace("{torres-amat-is-63-16}\nPero", "{torres-amat-is-63-99}\nPero")
        self.refused("quotation-sources", "'torres-amat-is-63-99'",
                     "does not record")

    def test_an_own_rendering_from_english_is_refused(self):
        self.renderings(own_language="en")
        self.refused("quotation-sources", "never from an English translation")

    def test_an_english_witness_is_refused(self):
        self.renderings(witness_source="passage.douay.bible.challoner-1750.one")
        self.refused("quotation-sources", "is an English witness")

    def test_a_latin_edition_is_not_a_spanish_witness(self):
        self.renderings(
            witness_source="edition.jerome.commentarii-in-isaiam.pl-24")
        self.refused("quotation-sources", "registered in la")

    def test_an_unregistered_source_is_refused(self):
        self.renderings(own_source="edition.nobody.nothing.none")
        self.refused("quotation-sources", "registered nowhere")

    def test_a_bare_quote_environment_is_refused(self):
        self.replace("El Evangelio de Marcos lo dice así:",
                     "\\begin{quote}Velen.\\end{quote}\n"
                     "El Evangelio de Marcos lo dice así:")
        self.refused("quotation-sources", "\\begin{quote}")

    def test_an_englishwitness_is_refused(self):
        self.replace("El Evangelio de Marcos lo dice así:",
                     "\\begin{englishwitness}{Douay}Watch ye.\\end{englishwitness}\n"
                     "El Evangelio de Marcos lo dice así:")
        self.refused("quotation-sources", "\\begin{englishwitness}")

    def test_an_own_rendering_must_say_so_in_print(self):
        self.replace("{San Jerónimo, traducción propia del latín}",
                     "{San Jerónimo}")
        self.refused("quotation-sources", "does not say so")

    def test_a_missing_record_is_refused(self):
        (self.leaf / "research/renderings.toml").unlink()
        self.refused("quotation-sources", "records no research/renderings.toml")

    def test_a_record_for_another_document_is_refused(self):
        path = self.leaf / "research/renderings.toml"
        path.write_text(path.read_text().replace(self.document, "elsewhere"))
        self.refused("quotation-sources", "document must be")


class AdaptedEnglishScreens(SpanishLeaf, unittest.TestCase):
    def test_a_spanish_leaf_without_referencias_is_refused(self):
        self.replace("\\section*{Referencias}", "\\section*{Bibliografía}")
        self.refused("references-used", "no Referencias section")
        self.refused("unquoted-not-quoted", "no Referencias section")

    def test_a_spanish_witness_must_agree_with_referencias(self):
        self.assertEqual(self.check("unquoted-not-quoted")[0], [])
        self.replace("XVII, PL~24.", "XVII, PL~24. No se cita textualmente.")
        self.refused("unquoted-not-quoted", "jeronimo")

    def test_an_unused_spanish_entry_is_refused(self):
        self.replace("\\end{itemize}",
                     "\\item Hilario de Poitiers, \\work{De Trinitate}.\n"
                     "\\end{itemize}")
        self.refused("references-used", "Hilario")

    def test_an_uncited_spanish_locus_is_refused(self):
        self.replace("Biblia Torres Amat, Is 63, 16-17.",
                     "Biblia Torres Amat, Is 63, 16-17; 65, 1.")
        self.refused("references-used", "65:1")

    def test_a_spanish_structural_label_is_refused(self):
        self.replace("\\section*{La espera del Señor}",
                     "\\section*{Tesis central}")
        self.refused("structural-meta-labels", "'tesis central'")

    def test_a_spanish_run_in_label_is_refused(self):
        self.replace("La Antífona de entrada y",
                     "Idea clave: la Antífona de entrada y")
        self.refused("structural-meta-labels", "'idea clave'")

    def test_the_study_as_subject_is_refused_in_spanish(self):
        self.replace("Pablo da gracias",
                     "Este estudio sostiene que el profeta espera. Pablo da "
                     "gracias")
        self.refused("house-voice", "the work is the subject",
                     "Este estudio sostiene")

    def test_spanish_exempt_sections_are_not_screened(self):
        text = ("\\section*{Fecha y lugar de los textos bíblicos}\n"
                "Este estudio sostiene la fecha.\n"
                "\\section{Apéndice: fundamento de las fechas bíblicas}\n"
                "Este estudio fecha el texto.\n")
        self.assertEqual(_house_voice.house_voice(text, "es-US"), [])


class OwnRenderingsSayUstedes(SpanishLeaf, unittest.TestCase):
    """An own rendering is the study's Spanish; Scripture keeps vosotros."""

    def test_vosotros_in_an_own_rendering_is_refused(self):
        self.replace("Ojalá rasgaras los cielos y descendieras.",
                     "Velad, porque no sabéis el día.")
        problems = self.refused("spanish-verb-forms", "jeronimo-is-17",
                                "'sabéis'")
        self.assertIn("own rendering", "\n".join(problems))

    def test_scripture_quoted_verbatim_keeps_its_forms(self):
        self.replace("Redentor nuestro.", "Redentor vuestro, y lo sabéis.")
        self.assertEqual(self.check("spanish-verb-forms")[0], [])

    def test_a_quotation_inside_an_own_rendering_is_not_read(self):
        self.replace("Ojalá rasgaras los cielos y descendieras.",
                     "Ojalá rasgaras los cielos, pues dijiste: «velad».")
        self.assertEqual(self.check("spanish-verb-forms")[0], [])

    def test_a_published_translation_keeps_its_forms(self):
        path = self.leaf / "research/renderings.toml"
        path.write_text(path.read_text().replace(
            'voice = "own-rendering"', 'voice = "published-translation"'))
        self.replace("Ojalá rasgaras los cielos y descendieras.",
                     "Velad, porque no sabéis el día.")
        self.assertEqual(self.check("spanish-verb-forms")[0], [])

    def test_the_line_named_is_the_line_printed(self):
        self.replace("Ojalá rasgaras los cielos y descendieras.",
                     "Velad, porque no sabéis el día.")
        text = (self.leaf / "sections/research.tex").read_text()
        line = text[:text.index("sabéis")].count("\n") + 1
        self.refused("spanish-verb-forms", f"research.tex:{line}:")


class SpanishQuotationAttribution(SpanishLeaf, unittest.TestCase):
    """unquoted-not-quoted and restricted-not-reproduced read a Spanish leaf."""

    def test_unquoted_not_quoted_finds_the_referencias(self):
        problems, summary = self.check("unquoted-not-quoted")
        self.assertEqual(problems, [])
        self.assertIn("declared unquoted", summary)

    def test_a_leaf_without_referencias_is_refused_in_spanish_terms(self):
        self.replace("\\section*{Referencias}", "\\section*{Bibliografía}")
        self.refused("unquoted-not-quoted", "no Referencias section")

    def test_a_source_declared_unquoted_in_spanish_cannot_be_set(self):
        self.replace("\\item San Jerónimo, \\work{Commentarii in Isaiam} XVII, PL~24.",
                     "\\item San Jerónimo, \\work{Commentarii in Isaiam} XVII, PL~24; "
                     "no se cita, solo se resume.")
        problems = self.refused("unquoted-not-quoted", "jeronimo")
        self.assertIn("declare unquoted", "\n".join(problems))

    def test_spanishwitness_blocks_are_attributed_passages(self):
        blocks = PREFLIGHT.attributed_blocks(self.leaf, "research", True)
        self.assertIn("San Jerónimo, traducción propia del latín", blocks)
        self.assertEqual(PREFLIGHT.attributed_blocks(self.leaf, "research"), [])


class SpanishSenseLabels(unittest.TestCase):
    def test_each_language_has_its_own_four_labels(self):
        import _proper_components as components
        spanish = ROOT / "src/claude" / SPANISH_DOC
        english = ROOT / "src/claude" / ENGLISH_DOC
        self.assertEqual(components.sense_labels(spanish),
                         ["Literal", "Alegórico", "Moral", "Anagógico"])
        self.assertEqual(components.sense_labels(english),
                         ["Literal", "Allegorical", "Moral", "Anagogical"])


class TheEnglishLeafIsUntouched(SpanishLeaf, unittest.TestCase):
    document = ENGLISH_DOC

    def test_every_spanish_check_is_not_applicable(self):
        # The same Spanish prose, vosotros and English citations seeded, under
        # the en-US edition-locale: nothing Spanish is read into it.
        self.replace("Pablo da gracias",
                     "Vosotros estáis (Is 63:16; Ps 80). Pablo da gracias")
        for name in SPANISH_CHECKS:
            with self.subTest(check=name):
                self.assertEqual(
                    self.check(name),
                    ([], "not applicable: publication language en-US"))

    def test_the_english_screens_read_no_spanish(self):
        self.replace("\\section*{La espera del Señor}",
                     "\\section*{Tesis central}")
        self.assertEqual(self.check("structural-meta-labels")[0], [])
        self.assertEqual(self.check("references-used")[0],
                         ["the leaf prints no References section"])
        self.assertEqual(_house_voice.house_voice(
            "Texto.\n\nEste estudio sostiene algo.\n"), [])

    def test_the_tool_says_so_over_a_published_english_leaf(self):
        for name in SPANISH_CHECKS:
            with self.subTest(check=name):
                result = subprocess.run(
                    [sys.executable, str(TOOL), "--provider", "claude",
                     "--document", REAL_ENGLISH_LEAF, "--edition", "research",
                     "--check", name],
                    capture_output=True, text=True, cwd=ROOT)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(
                    result.stdout,
                    f"{name} (research edition): not applicable: "
                    f"publication language en-US\n")


class TheTermbaseIsTheScreensVocabulary(unittest.TestCase):
    """The termbase and the screens' copies of it say the same thing."""

    @classmethod
    def setUpClass(cls):
        cls.data = tomllib.loads((ROOT / ES.TERMBASE).read_text())

    def test_every_entry_names_a_declared_source(self):
        keys = {source["key"] for source in self.data["sources"]}
        for table in ("mass_parts", "books", "citation_style", "vosotros"):
            for entry in self.data[table]:
                with self.subTest(table=table, entry=entry):
                    self.assertIn(entry["source"], keys)
                    self.assertIn("locus", entry)
                    self.assertIsInstance(entry["verified"], bool)

    def test_the_mass_parts_are_the_leakage_screen_s(self):
        self.assertEqual(
            {entry["english"]: entry["spanish"]
             for entry in self.data["mass_parts"]},
            ES.ENGLISH_MASS_PARTS)

    def test_the_books_are_the_citation_screen_s(self):
        listed = [form for entry in self.data["books"]
                  for form in entry["spanish"]]
        self.assertEqual(len(listed), len(set(listed)))
        self.assertEqual(set(listed), set(ES.SPANISH_BOOKS))

    def test_the_vosotros_forms_are_the_verb_screen_s(self):
        forms = {entry["kind"]: entry["forms"]
                 for entry in self.data["vosotros"]}
        self.assertEqual(tuple(forms["pronoun"]), ES.VOSOTROS_PRONOUNS)
        self.assertEqual(tuple(forms["possessive"]), ES.VOSOTROS_POSSESSIVES)
        self.assertEqual(tuple(forms["clitic"]), ES.VOSOTROS_CLITIC)
        self.assertEqual(tuple(forms["verb ending"]), ES.VOSOTROS_ENDINGS)
        self.assertEqual(tuple(forms["imperative"]), ES.VOSOTROS_IMPERATIVES)

    def test_the_tool_lists_the_four_checks(self):
        listed = subprocess.run([sys.executable, str(TOOL), "--list"],
                                capture_output=True, text=True,
                                cwd=ROOT).stdout.split()
        self.assertLessEqual(set(SPANISH_CHECKS), set(listed))


if __name__ == "__main__":
    unittest.main()
