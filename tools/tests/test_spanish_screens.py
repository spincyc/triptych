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
                     "Heraís nació en el país. En París, en la fiesta de san "
                     "Francisco de Asís, dieciséis de los veintiséis esperan. Pablo da gracias")
        self.assertEqual(self.check("spanish-verb-forms")[0], [])

    def test_asis_as_a_verb_is_still_plural(self):
        self.replace("Pablo da gracias", "Si os asís a la cruz, Pablo da gracias")
        self.refused("spanish-verb-forms", "'asís'")

    def test_adis_only_in_the_city_name(self):
        self.replace("Pablo da gracias", "En Adís Abeba, Pablo da gracias")
        self.assertEqual(self.check("spanish-verb-forms")[0], [])
        self.replace("Pablo da gracias", "Adís la herencia. Pablo da gracias")
        self.refused("spanish-verb-forms", "'Adís'")

    def test_numerals_and_plurals_in_eis_and_is_are_not_verbs(self):
        self.replace(
            "Pablo da gracias",
            "Dieciséis y veintiséis rabís, israelís, rubís, esquís, maniquís, "
            "jabalís, bisturís, marroquís, parchís y San Francisco de "
            "Asís no son verbos. Pablo da gracias",
        )
        self.assertEqual(self.check("spanish-verb-forms")[0], [])

    def test_preterite_irregular_enclitic_and_reflexive_vosotros_are_refused(self):
        sample = (
            "Amasteis, dijisteis, fuisteis, visteis, oísteis, hicisteis, "
            "sois, vais, dais, veis, erais, ibais, "
            "miradlo, hacedlo, escuchadme, dadnos, decidnos, oídlo, "
            "alzaos, poneos, arrepentíos, revestíos."
        )
        problems = ES.verb_form_problems("test.tex", sample)
        for token in (
            "Amasteis", "dijisteis", "fuisteis", "visteis", "oísteis", "hicisteis",
            "sois", "vais", "dais", "veis", "erais", "ibais",
            "miradlo", "hacedlo", "escuchadme", "dadnos", "decidnos", "oídlo",
            "alzaos", "poneos", "arrepentíos", "revestíos",
        ):
            self.assertIn(repr(token), "\n".join(problems))
        self.assertEqual(len(problems), 22)

    def test_non_verb_aos_eos_ios_nouns_and_adjectives_pass(self):
        self.replace(
            "Pablo da gracias",
            "Ante el caos, baos, naos, laos, taos y paos, los hebreos, "
            "fariseos, caldeos y judíos contemporáneos, con deseos rectos, "
            "cruzan ríos sin desvíos impíos ni vacíos. Pablo da gracias",
        )
        self.assertEqual(self.check("spanish-verb-forms")[0], [])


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

    def test_1962_english_mass_parts_are_refused_with_calendar_aware_collect(self):
        sample = (
            "El Introit abre la Misa, seguido por el Collect, la Epistle, "
            "el Gradual, el Tract, el Offertory, el Secret, el Postcommunion "
            "y el Last Gospel."
        )
        pc_problems = "\n".join(ES.leakage_problems("test.tex", sample, is_1962=False))
        tlm_problems = "\n".join(ES.leakage_problems("test.tex", sample, is_1962=True))
        for term, replacement in (
            ("Introit", "Introito"),
            ("Epistle", "Epístola"),
            ("Tract", "Tracto"),
            ("Offertory", "Ofertorio"),
            ("Secret", "Secreta"),
            ("Postcommunion", "Poscomunión"),
            ("Last Gospel", "Último Evangelio"),
        ):
            self.assertIn(repr(term), pc_problems)
            self.assertIn(repr(replacement), pc_problems)
            self.assertIn(repr(term), tlm_problems)
            self.assertIn(repr(replacement), tlm_problems)
        self.assertNotIn("Gradual", pc_problems)
        self.assertNotIn("Gradual", tlm_problems)
        self.assertIn("'Oración colecta'", pc_problems)
        self.assertIn("'Colecta'", tlm_problems)
        self.assertNotIn("'Oración colecta'", tlm_problems)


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

    def test_full_spanish_book_names_with_colons_are_refused(self):
        for bad, expected in (
            ("Isaías 63:16-17", "'Isaías 63:16-17'"),
            ("Marcos 13:33-37", "'Marcos 13:33-37'"),
            ("Salmo 79:2", "'Salmo 79:2'"),
            ("1 Corintios 1:3-9", "'1 Corintios 1:3-9'"),
            ("Daniel 7:13", "'Daniel 7:13'"),
        ):
            with self.subTest(citation=bad):
                self.write("research", STUDY.replace("Is 63, 16b-17. 19b; 64, 2b-7", bad))
                self.refused("citation-format", expected, "colon")

    def test_full_spanish_book_names_with_spanish_punctuation_pass_and_map_loci(self):
        self.replace("(Is 63, 16b-17. 19b; 64, 2b-7)",
                     "(Isaías 63, 16b-17. 19b; 64, 2b-7)")
        self.replace("(Mc 13, 33-37)", "(Marcos 13, 33-37)")
        self.replace("(Sal 79 (80), 2-3)", "(Salmo 79 (80), 2-3)")
        self.replace("Biblia Torres Amat, Is 63, 16-17.",
                     "Biblia Torres Amat, Isaías 63, 16-17.")
        self.assertEqual(self.check("citation-format")[0], [])
        self.assertEqual(self.check("references-used")[0], [])
        self.assertIn("Is 63:16-17", ES.english_loci("Isaías 63, 16-17"))
        self.assertIn("Mk 13:33-37", ES.english_loci("Marcos 13, 33-37"))
        self.assertIn("Ps 79:2 (80)", ES.english_loci("Salmo 79 (80), 2"))

    def test_expanded_english_usccb_book_names_are_refused_without_spanish_false_positives(self):
        bad = (
            "Véase 2 Pt 3:8, 1 Sm 16:1, Baruch 5:1, Sirach 24:1, Proverbs 8:22, "
            "Prv 8:22, 1 Chr 17:1, Tobit 13:1, Judith 13:18, Malachi 3:1, "
            "Jude 1:14, 1 Macc 4:52, 2 Maccabees 7:9, Ruth 1:16, Jonah 3:4, "
            "Ezra 1:1, Nehemiah 8:1, Obadiah 1:15, Sg 2:1, 2 Ti 3:16, Qoh 1:2, "
            "Jb 19:25."
        )
        problems = ES.citation_problems("test.tex", bad, True)
        self.assertEqual(len(problems), 22, problems)
        good = (
            "Véase 2 Pe 3, 8; 1 Sam 16, 1; Bar 5, 1; Eclo 24, 1; Prov 8, 22; "
            "Sab 7, 26; 1 Cr 17, 1; Tob 13, 1; Judit 13, 18; Rut 1, 16; "
            "1 Mac 4, 52; Tit 2, 11; Jds 1, 14; Jb 19, 25; Sal 79 (80), 2."
        )
        self.assertEqual(ES.citation_problems("test.tex", good, True), [])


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

    def test_bcp47_tags_and_bilingual_strings_parse_accurately(self):
        self.assertEqual(ES.language_codes("en-US"), frozenset({"en"}))
        self.assertEqual(ES.language_codes("en-GB"), frozenset({"en"}))
        self.assertEqual(ES.language_codes("es-419"), frozenset({"es"}))
        self.assertEqual(ES.language_codes("es-US"), frozenset({"es"}))
        self.assertEqual(ES.language_codes(["en-US"]), frozenset({"en"}))
        self.assertEqual(ES.language_codes(["es-419"]), frozenset({"es"}))
        self.assertEqual(ES.language_codes("la-en"), frozenset({"la", "en"}))
        self.assertEqual(ES.language_codes("grc-la"), frozenset({"grc", "la"}))
        self.assertEqual(ES.language_codes("grc-Latn"), frozenset({"grc"}))
        self.assertEqual(ES.language_codes("zh_cn"), frozenset({"zh"}))

    def test_en_us_witness_and_es_419_witness_are_classified_correctly(self):
        works = self.root / "src/sources/works"
        for author, work, edition, lang in (
            ("usccb", "nabre", "2011", "en-US"),
            ("celam", "biblia", "latam", "es-419"),
        ):
            path = works / author / work / "editions" / edition
            path.mkdir(parents=True)
            (path / "edition.toml").write_text(
                'schema = 1\nrecord_type = "edition"\n'
                f'id = "edition.{author}.{work}.{edition}"\n'
                f'work_id = "work.{author}.{work}"\n'
                f'language = "{lang}"\n',
                encoding="utf-8",
            )
        self.renderings(witness_source="edition.usccb.nabre.2011")
        self.refused("quotation-sources", "is an English witness")
        self.renderings(witness_source="edition.celam.biblia.latam")
        self.assertEqual(self.check("quotation-sources")[0], [])

    def test_language_field_after_line_60_is_not_missed(self):
        path = (self.root / "src/sources/works/late-author/late-work/editions/e1")
        path.mkdir(parents=True)
        padding = "".join(f"# comment line {i}\n" for i in range(70))
        (path / "edition.toml").write_text(
            'schema = 1\nrecord_type = "edition"\n'
            'id = "edition.late-author.late-work.e1"\n'
            'work_id = "work.late-author.late-work"\n'
            + padding
            + 'language = "en"\n',
            encoding="utf-8",
        )
        self.renderings(witness_source="edition.late-author.late-work.e1")
        self.refused("quotation-sources", "is an English witness")

    def test_schema_2_passage_walks_segment_artifact_edition_work(self):
        base = self.root / "src/sources/works/augustine/sermons"
        ed = base / "editions/en-1990"
        art = ed / "artifacts/pdf"
        seg = art / "segments/s1"
        pas = ed / "passages"
        for d in (base, ed, art, seg, pas):
            d.mkdir(parents=True, exist_ok=True)
        (base / "work.toml").write_text(
            'schema = 2\nrecord_type = "work"\n'
            'id = "work.augustine.sermons"\nlanguage = "la"\n',
            encoding="utf-8",
        )
        (ed / "edition.toml").write_text(
            'schema = 2\nrecord_type = "edition"\n'
            'id = "edition.augustine.sermons.en-1990"\n'
            'work_id = "work.augustine.sermons"\nlanguage = "en-GB"\n',
            encoding="utf-8",
        )
        (art / "artifact.toml").write_text(
            'schema = 2\nrecord_type = "artifact"\n'
            'id = "artifact.augustine.sermons.en-1990.pdf"\n'
            'edition_id = "edition.augustine.sermons.en-1990"\n',
            encoding="utf-8",
        )
        (seg / "segment.toml").write_text(
            'schema = 2\nrecord_type = "segment"\n'
            'id = "segment.augustine.sermons.en-1990.pdf.s1"\n'
            'artifact_id = "artifact.augustine.sermons.en-1990.pdf"\n',
            encoding="utf-8",
        )
        (pas / "p1.toml").write_text(
            'schema = 2\nrecord_type = "passage"\n'
            'id = "passage.augustine.sermons.en-1990.p1"\n'
            'segment_id = "segment.augustine.sermons.en-1990.pdf.s1"\n',
            encoding="utf-8",
        )
        self.renderings(witness_source="passage.augustine.sermons.en-1990.p1")
        self.refused("quotation-sources", "is an English witness")

        # When an edition omits language, walk further to work_id.
        ed_la = base / "editions/la-plain"
        art_la = ed_la / "artifacts/pdf"
        seg_la = art_la / "segments/s1"
        pas_la = ed_la / "passages"
        for d in (ed_la, art_la, seg_la, pas_la):
            d.mkdir(parents=True, exist_ok=True)
        (ed_la / "edition.toml").write_text(
            'schema = 2\nrecord_type = "edition"\n'
            'id = "edition.augustine.sermons.la-plain"\n'
            'work_id = "work.augustine.sermons"\n',
            encoding="utf-8",
        )
        (art_la / "artifact.toml").write_text(
            'schema = 2\nrecord_type = "artifact"\n'
            'id = "artifact.augustine.sermons.la-plain.pdf"\n'
            'edition_id = "edition.augustine.sermons.la-plain"\n',
            encoding="utf-8",
        )
        (seg_la / "segment.toml").write_text(
            'schema = 2\nrecord_type = "segment"\n'
            'id = "segment.augustine.sermons.la-plain.pdf.s1"\n'
            'artifact_id = "artifact.augustine.sermons.la-plain.pdf"\n',
            encoding="utf-8",
        )
        (pas_la / "p1.toml").write_text(
            'schema = 2\nrecord_type = "passage"\n'
            'id = "passage.augustine.sermons.la-plain.p1"\n'
            'segment_id = "segment.augustine.sermons.la-plain.pdf.s1"\n',
            encoding="utf-8",
        )
        self.renderings(own_source="passage.augustine.sermons.la-plain.p1")
        self.assertEqual(self.check("quotation-sources")[0], [])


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

    def test_spanish_sentence_after_guillemets_is_screened(self):
        text = "«Velad.» Este estudio sostiene que el profeta espera.\n"
        found = _house_voice.house_voice(text, "es-US")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0][1], "the work is the subject")
        self.assertIn("Este estudio sostiene", found[0][2])

    def test_spanish_interpretive_section_and_limit_fields_are_exempt(self):
        text = (
            "\\section*{Los propios: posibilidades interpretativas}\n"
            "Este estudio propone una lectura exploratoria.\n"
            "\\begin{proposal}{Una lectura}\n"
            "\\pfield{Anclajes}{La colecta y el evangelio.}\n"
            "\\pfield{Límite más fuerte}{Hay un límite. Este estudio reconoce ese límite.}\n"
            "\\pfield{Propuesta editorial}{Es un enlace. Esta publicación propone ese enlace.}\n"
            "\\end{proposal}\n"
        )
        self.assertEqual(_house_voice.house_voice(text, "es-US"), [])
        self.assertEqual(_house_voice.unscreened(text, "es-US"), [])
        # Outside the limit/editorial fields, work-as-subject still fires.
        bad = text.replace(
            "La colecta y el evangelio.",
            "La colecta y el evangelio. Este estudio sostiene el vínculo.",
        )
        found = _house_voice.house_voice(bad, "es-US")
        self.assertEqual(len(found), 1)
        self.assertIn("Este estudio sostiene", found[0][2])
        # Unmarked Spanish interpretive section is honestly reported unread.
        unmarked = (
            "\\section*{Propuesta editorial}\n"
            "Este estudio propone una lectura sin marcas.\n"
        )
        self.assertEqual(_house_voice.house_voice(unmarked, "es-US"), [])
        self.assertEqual(_house_voice.unscreened(unmarked, "es-US"),
                         [(1, "Propuesta editorial")])

    def test_unquoted_not_quoted_reads_referencias_and_spanish_declarations(self):
        self.assertEqual(self.check("unquoted-not-quoted")[0], [])
        for phrase in ("no se cita; sólo se resume", "no se transcribe", "sin reproducir"):
            with self.subTest(phrase=phrase):
                self.write(
                    "research",
                    STUDY.replace(
                        "\\item San Jerónimo, \\work{Commentarii in Isaiam} XVII, PL~24.",
                        f"\\item San Jerónimo, \\work{{Commentarii in Isaiam}} XVII, PL~24 ({phrase}).",
                    ),
                )
                self.refused("unquoted-not-quoted", "jeronimo")

    def test_restricted_not_reproduced_inspects_spanishwitness_and_englishwitness(self):
        art_dir = (self.root / "src/sources/works/usccb/misal-romano/"
                   "editions/tercera-2018/artifacts/restricted")
        art_dir.mkdir(parents=True)
        (art_dir / "artifact.toml").write_text(
            'schema = 1\nrecord_type = "artifact"\n'
            'id = "artifact.usccb.misal-romano.tercera-2018.restricted"\n'
            'edition_id = "edition.usccb.misal-romano.tercera-2018"\n'
            'storage = "restricted"\nrights_status = "restricted"\n',
            encoding="utf-8",
        )
        (self.leaf / "research/source-bindings.toml").write_text(
            'schema = 1\nrecord_type = "publication-source-bindings"\n'
            '[[bindings]]\n'
            'source_id = "artifact.usccb.misal-romano.tercera-2018.restricted"\n'
            'role = "official-control"\n',
            encoding="utf-8",
        )
        self.assertEqual(self.check("restricted-not-reproduced")[0], [])
        self.replace(
            "\\begin{spanishwitness}{Torres Amat, Isaías 63, 16}{torres-amat-is-63-16}",
            "\\begin{spanishwitness}{Misal Romano, tercera edición}{torres-amat-is-63-16}",
        )
        self.refused(
            "restricted-not-reproduced",
            "artifact.usccb.misal-romano.tercera-2018.restricted",
            "restricted",
        )
        self.write(
            "research",
            STUDY + "\n\\begin{englishwitness}{Misal Romano, tercera}\nText.\n\\end{englishwitness}\n",
        )
        self.refused(
            "restricted-not-reproduced",
            "artifact.usccb.misal-romano.tercera-2018.restricted",
        )

    def test_restricted_not_reproduced_resolves_spanishwitness_key_through_renderings(self):
        art_dir = (self.root / "src/sources/works/augustine/enarrationes-in-psalmos/"
                   "editions/bac-spanish/artifacts/ps24")
        art_dir.mkdir(parents=True)
        (art_dir / "artifact.toml").write_text(
            'schema = 1\nrecord_type = "artifact"\n'
            'id = "artifact.augustine.enarrationes-in-psalmos.bac-spanish.ps24"\n'
            'edition_id = "edition.augustine.enarrationes-in-psalmos.bac-spanish"\n'
            'storage = "restricted"\nrights_status = "restricted"\n',
            encoding="utf-8",
        )
        (self.leaf / "research/source-bindings.toml").write_text(
            'schema = 1\nrecord_type = "publication-source-bindings"\n'
            '[[bindings]]\n'
            'source_id = "artifact.augustine.enarrationes-in-psalmos.bac-spanish.ps24"\n'
            'role = "direct-witness"\n',
            encoding="utf-8",
        )
        # Unused restricted published-translation entry in renderings.toml passes.
        self.renderings(extra=(
            '\n[[renderings]]\n'
            'key = "agustin-bac-sal-24"\n'
            'voice = "published-translation"\n'
            'language = "es"\n'
            'source_id = "artifact.augustine.enarrationes-in-psalmos.bac-spanish.ps24"\n'
            'translator = "Balbino Martín Pérez"\n'
            'locus = "Sal 24, 1"\n'
        ))
        self.assertEqual(self.check("restricted-not-reproduced")[0], [])
        # Rendering it in spanishwitness with a Spanish display label sharing no
        # English/Latin slug tokens is still caught via renderings.toml.
        self.replace(
            "\\section*{Referencias}",
            "\\begin{spanishwitness}{San Agustín, Exposición del Salmo 24}{agustin-bac-sal-24}\n"
            "Texto protegido de prueba.\n"
            "\\end{spanishwitness}\n\n\\section*{Referencias}",
        )
        self.refused(
            "restricted-not-reproduced",
            "agustin-bac-sal-24",
            "artifact.augustine.enarrationes-in-psalmos.bac-spanish.ps24",
            "restricted",
        )

    def test_spanish_chronology_prose_date_scanners_and_english_silence(self):
        self.assertEqual(
            PREFLIGHT._date_signature("después del 70 d. C.", spanish=True),
            ("AD", "after", (70,)),
        )
        self.assertEqual(
            PREFLIGHT._date_signature("antes del 165 a. C.", spanish=True),
            ("BC", "before", (165,)),
        )
        self.assertEqual(
            PREFLIGHT._date_signature("hacia el 70 d. C.", spanish=True),
            ("AD", "approximate", (70,)),
        )
        self.assertEqual(
            PREFLIGHT._date_signature("entre 70 y 80 d. C.", spanish=True),
            ("AD", "exact", (70, 80)),
        )
        sample = (
            "Compuesto hacia el 70 d. C., después del año 70 d. C., "
            "antes del 165 a. C., y entre 570 y 536 a. C. "
            "Edición de C. Feltoe, ed. C. Schenkl (Washington, D.C. 2018)."
        )
        matches = [m.group(0) for m in PREFLIGHT.SPANISH_MANUAL_CHRONOLOGY_DATE.finditer(sample)]
        self.assertEqual(
            matches,
            ["hacia el 70 d. C.", "después del año 70 d. C.",
             "antes del 165 a. C.", "entre 570 y 536 a. C."],
        )
        # English scanner does not match Spanish era markers or qualifiers.
        self.assertEqual(
            [m.group(0) for m in PREFLIGHT.MANUAL_CHRONOLOGY_DATE.finditer(sample)],
            [],
        )
        dossier = "hacia el 70, después del 70, antes del 165, entre 70 y 80"
        self.assertTrue(PREFLIGHT.SPANISH_QUALIFIED_ERALESS_DATE.search(dossier))
        self.assertTrue(PREFLIGHT.SPANISH_BETWEEN_ERALESS_SPAN.search(dossier))
        self.assertIsNone(PREFLIGHT.QUALIFIED_ERALESS_DATE.search(dossier))
        self.assertIsNone(PREFLIGHT.BETWEEN_ERALESS_SPAN.search(dossier))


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

    def test_outer_guillemets_around_an_own_rendering_do_not_bypass_verb_forms(self):
        self.replace(
            "Ojalá rasgaras los cielos y descendieras.",
            "«Vosotros tenéis que mirar esto y decidnos qué hicisteis.»",
        )
        problems = self.refused(
            "spanish-verb-forms", "jeronimo-is-17",
            "'Vosotros'", "'tenéis'", "'decidnos'", "'hicisteis'",
        )
        self.assertEqual(len(problems), 4)

    def test_outer_guillemets_around_own_rendering_still_preserve_inner_quote(self):
        self.replace(
            "Ojalá rasgaras los cielos y descendieras.",
            "«Ojalá rasgaras los cielos, pues dijiste: «velad».»",
        )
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
        spanish_1962 = (ROOT / "src/gemini/liturgy/roman-rite/1962/es-us/"
                        "propers/temporal/01-first-sunday-of-advent")
        english_1962 = (ROOT / "src/gemini/liturgy/roman-rite/1962/"
                        "propers/temporal/01-first-sunday-of-advent")
        self.assertEqual(components.sense_labels(spanish),
                         ["Literal", "Alegórico", "Moral", "Anagógico"])
        self.assertEqual(components.sense_labels(spanish_1962),
                         ["Literal", "Alegórico", "Moral", "Anagógico"])
        self.assertEqual(components.sense_labels(english),
                         ["Literal", "Allegorical", "Moral", "Anagogical"])
        self.assertEqual(components.sense_labels(english_1962),
                         ["Literal", "Allegorical", "Moral", "Anagogical"])

    def test_1962_cross_locale_include_boundary_is_enforced(self):
        import _proper_components as components
        provider = ROOT / "src/gemini"
        leaf_es = provider / "liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent"
        leaf_en = provider / "liturgy/roman-rite/1962/propers/temporal/01-first-sunday-of-advent"
        components.validate_liturgical_family(leaf_es, provider, leaf_es / "sections/01-opening.tex")
        with self.assertRaisesRegex(ValueError, "roman-1962 edition/locale boundary"):
            components.validate_liturgical_family(leaf_es, provider, leaf_en / "sections/01-opening.tex")
        with self.assertRaisesRegex(ValueError, "roman-1962 edition/locale boundary"):
            components.validate_liturgical_family(leaf_en, provider, leaf_es / "sections/01-opening.tex")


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
        terms_1962 = {entry["english"]: entry["spanish"]
                      for entry in self.data["mass_parts_1962"]}
        for english, spanish in ES.ENGLISH_MASS_PARTS_1962_EXTRA.items():
            self.assertEqual(terms_1962.get(english), spanish)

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
        self.assertEqual(tuple(forms["irregular"]), ES.VOSOTROS_IRREGULARS)
        self.assertEqual(tuple(forms["imperative"]), ES.VOSOTROS_IMPERATIVES)

    def test_the_tool_lists_the_four_checks(self):
        listed = subprocess.run([sys.executable, str(TOOL), "--list"],
                                capture_output=True, text=True,
                                cwd=ROOT).stdout.split()
        self.assertLessEqual(set(SPANISH_CHECKS), set(listed))


if __name__ == "__main__":
    unittest.main()
