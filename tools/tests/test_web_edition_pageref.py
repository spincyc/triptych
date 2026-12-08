from __future__ import annotations

import importlib.machinery
import importlib.util
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[2]
LOADER = importlib.machinery.SourceFileLoader(
    "triptych_web_pageref", str(ROOT / "tools" / "web-edition")
)
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
DRIVER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = DRIVER
SPEC.loader.exec_module(DRIVER)


class PageReferenceTests(unittest.TestCase):
    def test_comments_escaped_commands_and_print_prefixes(self) -> None:
        source = (
            r"\section{Esther}\label{hist-esther}" "\n"
            r"% p.~\pageref{missing}" "\n"
            r"Literal \\pageref{missing}; 50\% kept. "
            r"Esther, p.~\pageref{hist-esther}; pp. \pageref{hist-esther}; "
            "\\pageref% command comment\n{hist-esther}."
        )
        prepared, references = DRIVER.prepare_page_references(source)
        self.assertEqual([target for _, target in references], ["hist-esther"] * 3)
        self.assertIn(r"% p.~\pageref{missing}", prepared)
        self.assertIn(r"Literal \\pageref{missing}; 50\% kept.", prepared)
        for marker, _ in references:
            self.assertEqual(prepared.count(marker), 1)
        self.assertNotIn("Esther, p.", prepared)
        self.assertNotIn("; pp.", prepared)

    def test_missing_and_duplicate_source_labels_fail(self) -> None:
        for labels, count in (("", 0), (r"\label{x}\label{x}", 2)):
            with self.subTest(count=count), self.assertRaisesRegex(
                DRIVER.ConversionError, f"exactly one source label; found {count}"
            ):
                DRIVER.prepare_page_references(labels + r"p.~\pageref{x}")

    def test_missing_nonheading_and_duplicate_rendered_targets_fail(self) -> None:
        for destination in (
            "No heading.", '<span id="x">Inline target</span>',
            "## First {#x}\n\n## Second {#x}",
        ):
            with self.subTest(destination=destination), self.assertRaisesRegex(
                DRIVER.ConversionError, "one rendered heading target"
            ):
                DRIVER.resolve_page_references(destination + "\n\nMARK", [("MARK", "x")], "# T")

    def test_missing_and_repeated_markers_fail(self) -> None:
        for markers in ("", "MARK MARK"):
            with self.subTest(markers=markers), self.assertRaisesRegex(
                DRIVER.ConversionError, "lost or repeated in conversion"
            ):
                DRIVER.resolve_page_references("## Target {#x}\n\n" + markers, [("MARK", "x")], "# T")

    def test_rendered_link_loss_fails(self) -> None:
        render = DRIVER.render_markdown

        def drop_link(text: str, root: Path) -> str:
            return render(text, root).replace('href="#x"', 'href="#wrong"')

        with mock.patch.object(DRIVER, "render_markdown", side_effect=drop_link):
            with self.assertRaisesRegex(DRIVER.ConversionError, "lost in site rendering"):
                DRIVER.resolve_page_references("## Target {#x}\n\nMARK", [("MARK", "x")], "# T")

    def test_heading_formatting_and_punctuation_are_plain_link_text(self) -> None:
        markdown = (
            "## *Esther* &amp; [Job](https://example.invalid): [text] | &lt;angle&gt; {#x}\n\n"
            "| Source | Reference |\n| --- | --- |\n| Kept | MARK |\n"
        )
        result = DRIVER.resolve_page_references(markdown, [("MARK", "x")], "# T")
        self.assertIn(
            '<a href="#x">Esther &amp; Job: &#91;text&#93; &#124; &lt;angle&gt;</a>', result
        )
        rendered = DRIVER.render_markdown(result, ROOT)
        self.assertIn('<td><a href="#x">Esther &amp; Job: &#91;text&#93; &#124; &lt;angle&gt;</a></td>', rendered)
        self.assertEqual(rendered.count("<td>"), 2)

    def test_literal_markdown_in_a_heading_cannot_become_a_nested_link(self) -> None:
        markdown = "## Code `[click](#wrong) *literal*` {#x}\n\nMARK"
        result = DRIVER.resolve_page_references(markdown, [("MARK", "x")], "# T")
        self.assertIn('Code &#91;click&#93;(#wrong) &#42;literal&#42;</a>', result)
        rendered = DRIVER.render_markdown(result, ROOT)
        self.assertEqual(rendered.count("<a "), 1)
        self.assertNotIn("<em>", rendered)


class SectionReferenceTests(unittest.TestCase):
    """A \\ref in a format that numbers no section is named by its heading."""

    @staticmethod
    def locate(target: str) -> list[str]:
        return [f"sections/a.tex:{len(target)}"]

    def test_section_sign_goes_and_other_reference_kinds_are_refused(self) -> None:
        markdown = (
            'Appendix\N{NO-BREAK SPACE}[8](#sec:d){reference-type="ref" reference="sec:d"}, '
            '(§\N{SIX-PER-EM SPACE}[\\[sec:h\\]](#sec:h){reference-type="ref" reference="sec:h"}), '
            "[Named](#sec:d)."
        )
        prepared, references = DRIVER.prepare_section_references(markdown, self.locate)
        self.assertEqual([target for _, target in references], ["sec:d", "sec:h"])
        marks = [marker for marker, _ in references]
        self.assertEqual(prepared, f"Appendix\N{NO-BREAK SPACE}{marks[0]}, ({marks[1]}), [Named](#sec:d).")
        with self.assertRaisesRegex(
            DRIVER.ConversionError, r"ref\+label reference to 'sec:d' at sections/a.tex:5 would show"
        ):
            DRIVER.prepare_section_references(
                '[2](#sec:d){reference-type="ref+label" reference="sec:d"}', self.locate)
        with self.assertRaisesRegex(DRIVER.ConversionError, "reserved web section-reference marker"):
            DRIVER.prepare_section_references(DRIVER.WEB_SECTION_REFERENCE_MARK, self.locate)

    def test_heading_and_label_directly_after_a_heading_name_the_link(self) -> None:
        markdown = (
            "See MARK0 and MARK1 and MARK2.\n\n"
            "## Scriptural Date and Location {#sec:d}\n\nDates.\n\n"
            "## The House God Builds {#lane-house}\n\n"
            '<span id="sec:alias" data-label="sec:alias"></span>'
            '<span id="sec:house" data-label="sec:house"></span> Body.\n'
        )
        result = DRIVER.resolve_section_references(
            markdown, [("MARK0", "sec:d"), ("MARK1", "sec:house"), ("MARK2", "sec:alias")],
            "# T", self.locate,
        )
        self.assertIn(
            'See <a href="#sec:d">Scriptural Date and Location</a> and '
            '<a href="#sec:house">The House God Builds</a> and '
            '<a href="#sec:alias">The House God Builds</a>.', result)

    def test_target_without_a_heading_is_refused_with_its_source_lines(self) -> None:
        for case, destination in (
            ("missing", "No target."),
            ("within text", 'Text <span id="x" data-label="x"></span> more.'),
            ("after text", '## H {#h}\n\nText.\n\n<span id="x" data-label="x"></span>'),
            ("in a list", '## H {#h}\n\n1.  <span id="x" data-label="x"></span> One'),
            ("repeated", "## First {#x}\n\n## Second {#x}"),
        ):
            with self.subTest(case=case), self.assertRaisesRegex(
                DRIVER.ConversionError,
                r"section reference 'x' at sections/a.tex:1 has no heading to name it",
            ):
                DRIVER.resolve_section_references(
                    "MARK\n\n" + destination, [("MARK", "x")], "# T", self.locate)

    def test_rendered_link_loss_fails(self) -> None:
        render = DRIVER.render_markdown

        def drop_link(text: str, root: Path) -> str:
            return render(text, root).replace('href="#x"', 'href="#wrong"')

        with mock.patch.object(DRIVER, "render_markdown", side_effect=drop_link):
            with self.assertRaisesRegex(DRIVER.ConversionError, "lost in site rendering"):
                DRIVER.resolve_section_references(
                    "## Target {#x}\n\nMARK", [("MARK", "x")], "# T", self.locate)

    def test_numbered_reference_links_are_found(self) -> None:
        self.assertEqual(
            DRIVER.numbered_reference_links(
                "[8](#a) [1.2](#b) [\\[c\\]](#c) [Named](#d) [8](https://example.invalid)"),
            ["[1.2](#b)", "[8](#a)", "[\\[c\\]](#c)"],
        )

    def test_reference_locations_name_active_lines_only(self) -> None:
        sources = {Path("/nowhere/a.tex"): "x\n% \\ref{t}\nsee \\ref{t} and \\ref*{t}\n\\ref{u}"}
        self.assertEqual(
            DRIVER.reference_locations(sources, "t"), ["/nowhere/a.tex:3", "/nowhere/a.tex:3"])
        self.assertIn("a macro writes it", DRIVER.reference_locations(sources, "v")[0])


@unittest.skipUnless(shutil.which("pandoc"), "pandoc is not installed")
class PageReferenceConversionTests(unittest.TestCase):
    def convert(
        self, *, schema: int = 2, orientation: bool = True,
        preamble: str = "", extra_body: str = "", presentation: str = "orientation-v1",
    ) -> str:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            leaf = root / "src" / "test" / "doc"
            leaf.mkdir(parents=True)
            (leaf / "proper-components.toml").write_text(
                f'schema = {schema}\nelement_keys = ["introit"]\n'
                + (f'chronology_presentation = "{presentation}"\n' if orientation else "")
            )
            (leaf / "main.tex").write_text(
                r"\input{common/preamble}" "\n"
                r"\hypersetup{pdftitle={Page references}}" "\n"
                + preamble + "\n"
                + r"\begin{document}" "\n"
                r"\section{Introit}\label{proper-introit}" "\n"
                "Preserved appointed text.\n\n"
                r"Sources: Esther, p.~\pageref{hist-esther}; "
                r"Job, pp.~\pageref{hist-job}. "
                r"See also \pageref{hist-esther}." "\n\n"
                r"\subsection{Esther: a threatened people}\label{hist-esther}" "\n"
                "Esther's source qualification.\n\n"
                r"\subsection{Job: the land of the story}\label{hist-job}" "\n"
                "Job's source qualification.\n\n"
                + extra_body + "\n"
                r"\end{document}" "\n"
            )
            with mock.patch.object(DRIVER, "SRC", root / "src"), mock.patch.object(
                    DRIVER, "edition_revision", return_value="2026-10-13T00:00:00Z"):
                output = DRIVER.convert("test", "doc", root / "output")
            return output.read_text()

    def test_orientation_conversion_retains_each_reference_and_passage(self) -> None:
        markdown = self.convert()
        self.assertIn('Sources: Esther, <a href="#hist-esther">Esther: a threatened people</a>;', markdown)
        self.assertIn('Job, <a href="#hist-job">Job: the land of the story</a>.', markdown)
        self.assertIn('See also <a href="#hist-esther">Esther: a threatened people</a>.', markdown)
        self.assertIn("Preserved appointed text.", markdown)
        self.assertIn("Esther’s source qualification.", markdown)
        self.assertIn("Job’s source qualification.", markdown)
        self.assertNotIn(DRIVER.WEB_PAGE_REFERENCE_MARK, markdown)
        self.assertNotIn("p.", markdown)
        self.assertIn("hist-esther", DRIVER.rendered_markdown_anchors(markdown))

    def test_orientation_v2_leaves_take_the_same_page_reference_path(self) -> None:
        markdown = self.convert(presentation="orientation-v2")
        self.assertIn('Sources: Esther, <a href="#hist-esther">Esther: a threatened people</a>;', markdown)
        self.assertNotIn(DRIVER.WEB_PAGE_REFERENCE_MARK, markdown)

    def test_legacy_and_nonorientation_schema_two_do_not_enter_new_path(self) -> None:
        for schema, orientation in ((1, True), (2, False)):
            with self.subTest(schema=schema, orientation=orientation):
                with mock.patch.object(DRIVER, "prepare_page_references", side_effect=AssertionError("legacy changed")):
                    markdown = self.convert(schema=schema, orientation=orientation)
                self.assertIn("Sources: Esther, p.", markdown)
                self.assertNotIn('<a href="#hist-esther">', markdown)

    def test_macro_hidden_references_fail_closed(self) -> None:
        for definition, call in (
            (r"\newcommand{\where}[1]{p.~\pageref{#1}}", r"\where{hist-esther}"),
            (r"\newcommand{\where}{p.~\pageref{hist-esther}}", r"\where{}"),
            (r"\let\where\pageref", r"\where{hist-esther}"),
        ):
            for location in ("preamble", "body"):
                with self.subTest(definition=definition, location=location):
                    with self.assertRaisesRegex(DRIVER.ConversionError, "page references in macro definitions are unsupported"):
                        self.convert(
                            preamble=definition if location == "preamble" else "",
                            extra_body=(definition if location == "body" else "") + "\nSee " + call + ".",
                        )

    def test_commented_macro_reference_is_not_refused(self) -> None:
        markdown = self.convert(preamble="% " + r"\newcommand{\where}[1]{p.~\pageref{#1}}")
        self.assertIn('<a href="#hist-esther">', markdown)

    def test_a_generated_date_page_leaves_nothing_for_page_references(self) -> None:
        """GPT 61's five print references pointed into its authored date page.

        Since 2026-11-04 that page is generated (no page references), so the
        real leaf converts identically with or without the preparation; the
        fixtures above keep the conversion itself covered.
        """
        leaf = "liturgy/roman-rite/1962/propers/temporal/61-twenty-first-after-pentecost"
        with tempfile.TemporaryDirectory() as temporary, mock.patch.object(
                DRIVER, "edition_revision", return_value="2026-11-05T00:00:00Z"):
            output = Path(temporary)
            current = DRIVER.convert("gpt", leaf, output / "current").read_text()
            with mock.patch.object(DRIVER, "prepare_page_references", side_effect=lambda body: (body, [])):
                previous = DRIVER.convert("gpt", leaf, output / "previous").read_text()
        self.assertNotIn('<a href="#hist-', current)
        self.assertEqual(current, previous)

if __name__ == "__main__":
    unittest.main()
